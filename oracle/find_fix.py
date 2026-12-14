#!/usr/bin/env python3
"""Find the first master commit at which an invariant stops being violated.

  bisect.py <invariant.py> <good_after_rev> <bad_rev>
    bad_rev: a commit where the invariant is violated (earlier)
    good_after_rev: a commit where it passes (later)

Walks master's first-parent line, so the answer is the merge that fixed it.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = Path.home() / "research/PharmaPy"
PYTHON = Path.home() / "research/PharmaPy/.pixi/envs/assimulo/bin/python"


def git(*a):
    return subprocess.run(["git", "-C", str(REPO), *a], check=True, capture_output=True, text=True).stdout


def status(wt, inv, rev):
    subprocess.run(["git", "-C", str(wt), "checkout", "-q", "--detach", rev], check=True)
    out = subprocess.run([str(PYTHON), str(ROOT / "harness/_child.py"), str(wt), str(inv)],
                         cwd=wt, capture_output=True, text=True, timeout=300).stdout
    line = next(l for l in reversed(out.splitlines()) if l.startswith("RESULT:"))
    return json.loads(line[7:])


def main():
    inv, good, bad = Path(sys.argv[1]).resolve(), sys.argv[2], sys.argv[3]
    revs = git("rev-list", "--first-parent", "--reverse", f"{bad}..{good}").split()
    with tempfile.TemporaryDirectory() as tmp:
        wt = Path(tmp) / "wt"
        git("worktree", "add", "-q", "--detach", str(wt), bad)
        try:
            lo, hi = -1, len(revs) - 1      # revs[lo] violated (bad), revs[hi] passes
            while hi - lo > 1:
                mid = (lo + hi) // 2
                r = status(wt, inv, revs[mid])
                print(f"  {revs[mid][:10]} {r['status']}", flush=True)
                if r["status"] == "pass":
                    hi = mid
                else:
                    lo = mid
        finally:
            git("worktree", "remove", "--force", str(wt))
    print("first passing commit:")
    print(git("log", "-1", "--format=%h %ci %s", revs[hi]))
    print(git("show", "--stat", "--format=", revs[hi]))


if __name__ == "__main__":
    main()
