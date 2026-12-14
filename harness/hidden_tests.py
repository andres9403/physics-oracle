#!/usr/bin/env python3
"""Run each fix PR's own tests (hidden from the patch author) on pre, post and patched trees.

For issue N and side S, a temporary worktree is made at the commit of
pharmapy-wt/i<N>-<S>; the test files that the fix PR added or modified under
tests/ are checked out from the merge commit on top of it, and pytest runs only
those files. Per-test outcomes go to results/hidden_tests.jsonl.

Classification (SWE-bench style), from the pre and post sides:
  F2P  fails on pre, passes on post: the regression tests for this bug
  P2P  passes on both: must not break
A patch "passes the hidden tests" if every F2P and P2P test passes on it.

  hidden_tests.py 18 50 --side pre post p1 p2 p3
  hidden_tests.py --selected --side pre post
  hidden_tests.py --summary
"""
import argparse
import csv
import datetime as dt
import json
import os
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = Path(os.environ.get("PHARMAPY_REPO", Path.home() / "research/PharmaPy"))
WT = Path(os.environ.get("PHARMAPY_WT", Path.home() / "research/pharmapy-wt"))
PYTHON = str(Path.home() / "research/PharmaPy/.pixi/envs/assimulo/bin/python")
LOG = ROOT / "results/hidden_tests.jsonl"


def git(*args, cwd=REPO):
    return subprocess.run(["git", "-C", str(cwd), *args], capture_output=True, text=True)


def rows():
    return {int(r["issue"]): r for r in csv.DictReader(open(ROOT / "benchmark/instances.csv"))}


def hidden_files(row):
    out = git("diff", "--name-status", "--no-renames", row["pre"], row["merge"], "--", "tests/").stdout
    return [line.split("\t")[1] for line in out.splitlines() if line and line[0] in "AM"]


def run(n, row, side, timeout):
    tree = WT / f"i{n}-{side}"
    if not tree.is_dir():
        return {"issue": n, "side": side, "error": f"missing worktree {tree.name}"}
    commit = git("rev-parse", "HEAD", cwd=tree).stdout.strip()
    files = hidden_files(row)
    tests = [f for f in files if f.endswith(".py") and Path(f).name.startswith("test_")]
    with tempfile.TemporaryDirectory(prefix=f"hidden-i{n}-{side}-") as tmp:
        work = Path(tmp) / "tree"
        git("worktree", "add", "--detach", "-q", str(work), commit)
        try:
            git("checkout", row["merge"], "--", *files, cwd=work)
            env = {**os.environ, "PYTHONPATH": str(work), "MPLBACKEND": "Agg"}
            where = subprocess.run([PYTHON, "-c", "import PharmaPy; print(PharmaPy.__file__)"],
                                   capture_output=True, text=True, env=env, cwd=work).stdout.strip()
            if not where.startswith(str(work)):
                return {"issue": n, "side": side, "error": f"PharmaPy imported from {where}"}
            xml = Path(tmp) / "junit.xml"
            try:
                proc = subprocess.run([PYTHON, "-m", "pytest", *tests, "-q", "-p", "no:cacheprovider",
                                       f"--junitxml={xml}"], capture_output=True, text=True,
                                      env=env, cwd=work, timeout=timeout)
                tail = proc.stdout[-1500:]
            except subprocess.TimeoutExpired:
                return {"issue": n, "side": side, "commit": commit, "error": f"timeout after {timeout}s"}
            results, messages = {}, {}
            if xml.exists():
                for tc in ET.parse(xml).getroot().iter("testcase"):
                    tid = f"{tc.get('classname')}::{tc.get('name')}"
                    kinds = {c.tag for c in tc}
                    results[tid] = ("failed" if "failure" in kinds else "error" if "error" in kinds
                                    else "skipped" if "skipped" in kinds else "passed")
                    for c in tc:
                        if c.tag in ("failure", "error"):
                            messages[tid] = (c.get("message") or "")[:300]
        finally:
            git("worktree", "remove", "--force", str(work))
    return {"time": dt.datetime.now().isoformat(timespec="seconds"), "issue": n, "side": side,
            "commit": commit[:10], "test_files": tests, "results": results, "messages": messages,
            "error": None if results else f"no junit results: {tail[-400:]}"}


def latest():
    out = {}
    if LOG.exists():
        for line in LOG.read_text().splitlines():
            r = json.loads(line)
            out[(r["issue"], r["side"])] = r
    return out


def classify(n, lat):
    pre, post = lat.get((n, "pre")), lat.get((n, "post"))
    if not (pre and post) or pre.get("error") or post.get("error"):
        return None
    f2p = [t for t, o in post["results"].items() if o == "passed" and pre["results"].get(t) != "passed"]
    p2p = [t for t, o in post["results"].items() if o == "passed" and pre["results"].get(t) == "passed"]
    return {"F2P": f2p, "P2P": p2p}


def verdict(n, side, lat):
    cls, r = classify(n, lat), lat.get((n, side))
    if cls is None or r is None or r.get("error"):
        return None
    need = cls["F2P"] + cls["P2P"]
    failed = [t for t in need if r["results"].get(t) != "passed"]
    return {"pass": not failed, "failed_F2P": [t for t in failed if t in cls["F2P"]],
            "failed_P2P": [t for t in failed if t in cls["P2P"]]}


def summary():
    lat = latest()
    by = defaultdict(dict)
    for (n, side) in lat:
        by[n][side] = verdict(n, side, lat)
    print("| Issue | F2P | P2P | " + " | ".join(["pre", "post", "p1", "p2", "p3"]) + " |")
    print("|---|---|---|---|---|---|---|---|")
    for n in sorted(by):
        cls = classify(n, lat)
        cells = []
        for s in ["pre", "post", "p1", "p2", "p3"]:
            v = by[n].get(s)
            cells.append("—" if v is None else "pass" if v["pass"] else
                         f"FAIL {len(v['failed_F2P'])}F/{len(v['failed_P2P'])}P")
        f2p = len(cls["F2P"]) if cls else "?"
        p2p = len(cls["P2P"]) if cls else "?"
        print(f"| #{n} | {f2p} | {p2p} | " + " | ".join(cells) + " |")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("issues", nargs="*", type=int)
    ap.add_argument("--selected", action="store_true")
    ap.add_argument("--side", nargs="+", default=["pre", "post"])
    ap.add_argument("--timeout", type=int, default=1200)
    ap.add_argument("--summary", action="store_true")
    args = ap.parse_args()
    if args.summary:
        return summary()
    rs = rows()
    issues = args.issues or ([n for n, r in rs.items() if r["selected"].strip().lower() == "yes"]
                             if args.selected else [])
    if not issues:
        ap.error("give issue numbers or --selected")
    for n in issues:
        for side in args.side:
            r = run(n, rs[n], side, args.timeout)
            with open(LOG, "a") as f:
                f.write(json.dumps(r) + "\n")
            res = r.get("results") or {}
            counts = {k: sum(v == k for v in res.values()) for k in ("passed", "failed", "error", "skipped")}
            print(f"#{n:<4} {side:4} {counts}" + (f"  ERROR {r['error'][:150]}" if r.get("error") else ""),
                  flush=True)


if __name__ == "__main__":
    sys.exit(main())
