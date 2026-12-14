#!/usr/bin/env python3
"""Materialize generated patches as worktrees: i<N>-p<k> = pre-fix commit + patch, committed.

Each patch becomes one detached commit on top of the issue's pre-fix commit, so
every harness (run_invariant.py --side p<k>, hidden_tests.py) can address it like
pre/post. Contaminated or empty patches are skipped. Status goes to
patches/<run>/worktrees.json.

  make_patch_worktrees.py bench-luna [ISSUE ...]
  make_patch_worktrees.py bench-luna --remove
"""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = Path(os.environ.get("PHARMAPY_REPO", Path.home() / "research/PharmaPy"))
WT = Path(os.environ.get("PHARMAPY_WT", Path.home() / "research/pharmapy-wt"))
GIT_ID = {"GIT_AUTHOR_NAME": "patch-agent", "GIT_AUTHOR_EMAIL": "patch-agent@local",
          "GIT_COMMITTER_NAME": "patch-agent", "GIT_COMMITTER_EMAIL": "patch-agent@local"}


def git(*args, cwd=REPO, check=False):
    return subprocess.run(["git", "-C", str(cwd), *args], capture_output=True, text=True,
                          env={**os.environ, **GIT_ID}, check=check)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run")
    ap.add_argument("issues", nargs="*", type=int)
    ap.add_argument("--remove", action="store_true")
    args = ap.parse_args()

    pdir = ROOT / "patches" / args.run
    recs = sorted((json.loads(p.read_text()) for p in pdir.glob("i*_p*.json")
                   if p.name.count(".") == 1),          # i<N>_p<k>.json only, not .review.json
                  key=lambda r: (r["issue"], r["patch"]))
    if args.issues:
        recs = [r for r in recs if r["issue"] in args.issues]
    status_path = pdir / "worktrees.json"
    status = json.loads(status_path.read_text()) if status_path.exists() else {}

    for r in recs:
        side = r["patch"].split("_")[1]               # p<k>
        dest = WT / f"i{r['issue']}-{side}"
        if args.remove:
            git("worktree", "remove", "--force", str(dest))
            status.pop(r["patch"], None)
            print(f"removed {dest.name}")
            continue
        if r["contaminated"] or r["empty"] or r["error"]:
            status[r["patch"]] = {"state": "skipped",
                                  "why": "contaminated" if r["contaminated"] else "empty" if r["empty"] else "error"}
            print(f"skip    {r['patch']} ({status[r['patch']]['why']})")
            continue
        if dest.is_dir():
            head = git("rev-parse", "--short=10", "HEAD", cwd=dest).stdout.strip()
            print(f"exists  {dest.name} ({head})")
            continue
        git("worktree", "add", "--detach", "-q", str(dest), r["pre"], check=True)
        diff = pdir / f"{r['patch']}.diff"
        ap_ = git("apply", "--index", "--whitespace=nowarn", str(diff), cwd=dest)
        how = "exact"
        if ap_.returncode:
            # Diffs from the first bench-luna run lost their CRs (read in text mode); the
            # change is otherwise intact, so match context ignoring line-end whitespace.
            ap_ = git("apply", "--index", "--whitespace=nowarn", "--ignore-whitespace", str(diff), cwd=dest)
            how = "ignore-whitespace"
        if ap_.returncode:
            git("worktree", "remove", "--force", str(dest))
            status[r["patch"]] = {"state": "apply-failed", "why": ap_.stderr[-500:]}
            print(f"FAILED  {r['patch']}: {ap_.stderr.strip()[:200]}")
            continue
        git("commit", "-q", "-m", f"{r['patch']} ({r['author']}, run {args.run})", cwd=dest, check=True)
        head = git("rev-parse", "--short=10", "HEAD", cwd=dest).stdout.strip()
        status[r["patch"]] = {"state": "ok", "worktree": dest.name, "commit": head, "pre": r["pre"],
                              "applied": how}
        print(f"created {dest.name} at {head} (pre {r['pre']}, {how})")

    status_path.write_text(json.dumps(status, indent=2, sort_keys=True))


if __name__ == "__main__":
    sys.exit(main())
