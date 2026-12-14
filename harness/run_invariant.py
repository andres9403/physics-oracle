#!/usr/bin/env python3
"""Run invariants on pre/post worktrees and log residuals (plan Section 4.7).

  run_invariant.py invariants/i156.py            # pre and post
  run_invariant.py invariants/i156.py --side pre
  run_invariant.py --all                         # every invariants/i*.py
  run_invariant.py --table                       # pilot results table (markdown)

Each run appends one JSON line to results/residuals.jsonl, recording the
commit, the PharmaPy import path, the residual, and a hash of the invariant
file (so later edits to an invariant are visible in the log).
"""
import argparse
import csv
import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WT = Path(os.environ.get("PHARMAPY_WT", Path.home() / "research/pharmapy-wt"))
PYTHON = os.environ.get(
    "PHARMAPY_PYTHON",
    str(Path.home() / "research/PharmaPy/.pixi/envs/assimulo/bin/python"))
LOG = Path(os.environ.get("PHARMAPY_LOG", ROOT / "results/residuals.jsonl"))


def issue_of(inv_path):
    m = re.match(r"i(\d+)", Path(inv_path).stem)
    if not m:
        sys.exit(f"{inv_path}: invariant files must be named i<issue>[_suffix].py")
    return int(m[1])


def run_one(inv_path, side, timeout, target=None):
    """Run on the worktrees of the invariant's own issue, or of `target` if given."""
    inv_path = Path(inv_path).resolve()
    issue = target or issue_of(inv_path)
    worktree = WT / f"i{issue}-{side}"
    if not worktree.is_dir():
        sys.exit(f"missing worktree {worktree}; run harness/make_worktrees.sh {issue}")
    env = {**os.environ, "PYTHONPATH": str(worktree), "MPLBACKEND": "Agg"}
    try:
        proc = subprocess.run([PYTHON, str(ROOT / "harness/_child.py"), str(worktree), str(inv_path)],
                              capture_output=True, text=True, env=env, cwd=worktree, timeout=timeout)
        line = next((l for l in reversed(proc.stdout.splitlines()) if l.startswith("RESULT:")), None)
        result = json.loads(line[7:]) if line else {
            "status": "error", "error": f"no result (exit {proc.returncode})", "stderr": proc.stderr[-2000:]}
    except subprocess.TimeoutExpired:
        result = {"status": "error", "error": f"timeout after {timeout}s"}

    commit = subprocess.run(["git", "-C", str(worktree), "rev-parse", "--short=10", "HEAD"],
                            capture_output=True, text=True).stdout.strip()
    record = {
        "time": dt.datetime.now().isoformat(timespec="seconds"),
        "issue": issue, "source_issue": issue_of(inv_path), "invariant": inv_path.name,
        "side": side, "commit": commit,
        "invariant_sha256": hashlib.sha256(inv_path.read_bytes()).hexdigest()[:12],
        **result,
    }
    LOG.parent.mkdir(exist_ok=True)
    with open(LOG, "a") as f:
        f.write(json.dumps(record) + "\n")
    return record


def table():
    """Latest record per (invariant, side) -> markdown pilot table."""
    latest = {}
    for line in LOG.read_text().splitlines():
        r = json.loads(line)
        latest[(r["invariant"], r["side"])] = r
    reviews = {}
    csv_path = ROOT / "benchmark/instances.csv"
    if csv_path.exists():
        reviews = {int(r["issue"]): r["reviews"] for r in csv.DictReader(open(csv_path))}

    def cell(r):
        if r is None:
            return "—"
        if r["status"] == "error":
            return f"error ({r['error'][:40]})"
        return f"{r['residual']:.3g} ({r['status']})"

    print("| Bug | Invariant | Residual pre | Residual post | Tol | Reviews on fix PR |")
    print("|---|---|---|---|---|---|")
    for inv in sorted({k[0] for k in latest}):
        pre, post = latest.get((inv, "pre")), latest.get((inv, "post"))
        any_r = pre or post
        tol = any_r.get("tolerance", "")
        print(f"| #{any_r['issue']} | {inv} | {cell(pre)} | {cell(post)} | {tol} | "
              f"{reviews.get(any_r['issue'], '')} |")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("invariants", nargs="*")
    ap.add_argument("--side", nargs="+", default=["pre", "post"],
                    help="pre, post, or p<k> for a patched worktree i<N>-p<k> (make_patch_worktrees.py)")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--table", action="store_true")
    ap.add_argument("--timeout", type=int, default=600)
    ap.add_argument("--target", type=int, default=None, help="run on another issue's worktrees")
    args = ap.parse_args()

    if args.table:
        return table()
    bad = [s for s in args.side if not re.fullmatch(r"pre|post|p\d+", s)]
    if bad:
        ap.error(f"bad --side {bad}: use pre, post or p<k>")
    invs = args.invariants or (sorted(map(str, (ROOT / "invariants").glob("i*.py"))) if args.all else [])
    if not invs:
        ap.error("give invariant files, --all, or --table")
    for inv in invs:
        for side in args.side:
            r = run_one(inv, side, args.timeout, args.target)
            detail = r.get("error") or f"residual={r['residual']:.3g} tol={r['tolerance']:g}"
            print(f"#{r['issue']:<4} {r['side']:4} {r['commit']} {r['status']:9} {detail}")
            if r["status"] == "error" and "traceback" in r:
                print("      " + r["traceback"].strip().splitlines()[-1])


if __name__ == "__main__":
    main()
