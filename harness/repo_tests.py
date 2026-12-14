#!/usr/bin/env python3
"""Condition C1: the repository's own test suite on pre and patched trees.

Runs the whole suite of the tree under test (for a patch, the pre-fix tests plus
any tests the patch adds or edits) on pharmapy-wt/i<N>-<side>. C1 accepts a patch
if no test fails on it that passed on the pre-fix tree, and every test the patch
added passes. Results go to results/repo_tests.jsonl.

  repo_tests.py 18 50 --side pre p1 p2 p3
  repo_tests.py --summary
"""
import argparse
import datetime as dt
import json
import os
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WT = Path(os.environ.get("PHARMAPY_WT", Path.home() / "research/pharmapy-wt"))
PYTHON = str(Path.home() / "research/PharmaPy/.pixi/envs/assimulo/bin/python")
LOG = ROOT / "results/repo_tests.jsonl"


def run(n, side, timeout):
    tree = WT / f"i{n}-{side}"
    if not tree.is_dir():
        return {"issue": n, "side": side, "error": f"missing worktree {tree.name}"}
    commit = subprocess.run(["git", "-C", str(tree), "rev-parse", "--short=10", "HEAD"],
                            capture_output=True, text=True).stdout.strip()
    env = {**os.environ, "PYTHONPATH": str(tree), "MPLBACKEND": "Agg"}
    with tempfile.TemporaryDirectory(prefix=f"repo-i{n}-{side}-") as tmp:
        xml = Path(tmp) / "junit.xml"
        try:
            proc = subprocess.run([PYTHON, "-m", "pytest", "tests", "-q", "-p", "no:cacheprovider",
                                   f"--junitxml={xml}"], capture_output=True, text=True,
                                  env=env, cwd=tree, timeout=timeout)
            tail = proc.stdout[-600:]
        except subprocess.TimeoutExpired:
            return {"issue": n, "side": side, "commit": commit, "error": f"timeout after {timeout}s"}
        results = {}
        if xml.exists():
            for tc in ET.parse(xml).getroot().iter("testcase"):
                kinds = {c.tag for c in tc}
                o = ("failed" if "failure" in kinds else "error" if "error" in kinds
                     else "skipped" if "skipped" in kinds else "passed")
                results[f"{tc.get('classname')}::{tc.get('name')}"] = o
    # Keep the log small: record only non-passing tests and the passing count.
    bad = {t: o for t, o in results.items() if o not in ("passed", "skipped")}
    return {"time": dt.datetime.now().isoformat(timespec="seconds"), "issue": n, "side": side,
            "commit": commit, "n_tests": len(results),
            "n_passed": sum(o == "passed" for o in results.values()), "not_passed": bad,
            "test_ids": sorted(results), "error": None if results else f"no junit: {tail}"}


def latest():
    out = {}
    if LOG.exists():
        for line in LOG.read_text().splitlines():
            r = json.loads(line)
            out[(r["issue"], r["side"])] = r
    return out


def verdict(n, side, lat=None):
    """C1 on a patched side: accept iff no regression vs pre and the patch's new tests pass."""
    lat = lat or latest()
    pre, r = lat.get((n, "pre")), lat.get((n, side))
    if not pre or not r or pre.get("error") or r.get("error"):
        return None
    pre_ok = set(pre["test_ids"]) - set(pre["not_passed"])
    regressions = sorted(t for t in r["not_passed"] if t in pre_ok)
    new_failing = sorted(t for t in r["not_passed"] if t not in pre["test_ids"])
    return {"accept": not regressions and not new_failing,
            "regressions": regressions, "new_failing": new_failing}


def summary():
    lat = latest()
    for (n, side) in sorted(lat):
        r = lat[(n, side)]
        v = verdict(n, side, lat) if side != "pre" else None
        status = r.get("error") or f"{r['n_passed']}/{r['n_tests']} passed"
        print(f"#{n:<4} {side:4} {status}" + (f"  C1={'accept' if v['accept'] else 'reject'}"
                                               f" regr={len(v['regressions'])} newfail={len(v['new_failing'])}"
                                               if v else ""))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("issues", nargs="*", type=int)
    ap.add_argument("--side", nargs="+", default=["pre"])
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--timeout", type=int, default=1800)
    ap.add_argument("--summary", action="store_true")
    args = ap.parse_args()
    if args.summary:
        return summary()
    jobs = [(n, s) for n in args.issues for s in args.side if (WT / f"i{n}-{s}").is_dir()]
    with ThreadPoolExecutor(args.jobs) as pool:
        for r in pool.map(lambda j: run(j[0], j[1], args.timeout), jobs):
            with open(LOG, "a") as f:
                f.write(json.dumps(r) + "\n")
            print(f"#{r['issue']:<4} {r['side']:4} " + (r.get("error") or
                  f"{r['n_passed']}/{r['n_tests']} passed, {len(r['not_passed'])} not passed"), flush=True)


if __name__ == "__main__":
    sys.exit(main())
