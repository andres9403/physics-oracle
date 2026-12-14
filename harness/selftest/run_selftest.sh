#!/usr/bin/env bash
# Run the import/solver self-test on every existing worktree pair; does not log to results/.
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
WT=${PHARMAPY_WT:-$HOME/research/pharmapy-wt}
tmp=$(mktemp -d)
for d in "$WT"/i*-pre; do
  n=$(basename "$d" | sed 's/^i\([0-9]*\)-pre$/\1/')
  sed "s/^ISSUE = .*/ISSUE = $n/" "$ROOT/harness/selftest/i18_selftest.py" > "$tmp/i${n}_selftest.py"
done
PHARMAPY_LOG=$tmp/log.jsonl python3 "$ROOT/harness/run_invariant.py" "$tmp"/i*_selftest.py
rm -rf "$tmp"
