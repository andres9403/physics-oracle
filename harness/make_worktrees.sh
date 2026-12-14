#!/usr/bin/env bash
# Create a pre/post worktree pair per benchmark instance (plan Section 4.5).
#
#   make_worktrees.sh 156 50 18     # specific issues
#   make_worktrees.sh --selected    # rows with selected=yes in instances.csv
#   make_worktrees.sh --remove 156  # remove a pair
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd)
REPO=${PHARMAPY_REPO:-$HOME/research/PharmaPy}
WT=${PHARMAPY_WT:-$HOME/research/pharmapy-wt}
CSV=$ROOT/benchmark/instances.csv

lookup() {  # issue -> "pre merge"
  python3 - "$CSV" "$1" <<'EOF'
import csv, sys
for r in csv.DictReader(open(sys.argv[1])):
    if r["issue"] == sys.argv[2]:
        print(r["pre"], r["merge"]); break
else:
    sys.exit(f"issue {sys.argv[2]} not in instances.csv")
EOF
}

selected() {
  python3 - "$CSV" <<'EOF'
import csv, sys
print(" ".join(r["issue"] for r in csv.DictReader(open(sys.argv[1]))
               if r["selected"].strip().lower() in ("yes", "y", "1", "x")))
EOF
}

if [[ ${1:-} == --remove ]]; then
  shift
  for n in "$@"; do
    for side in pre post; do
      git -C "$REPO" worktree remove --force "$WT/i$n-$side" 2>/dev/null && echo "removed i$n-$side" || true
    done
  done
  exit 0
fi

[[ ${1:-} == --selected ]] && set -- $(selected)
[[ $# -eq 0 ]] && { echo "usage: $0 ISSUE... | --selected | --remove ISSUE..."; exit 1; }

mkdir -p "$WT"
for n in "$@"; do
  read -r pre merge < <(lookup "$n")
  for side in pre post; do
    rev=$([[ $side == pre ]] && echo "$pre" || echo "$merge")
    dir=$WT/i$n-$side
    if [[ -d $dir ]]; then
      echo "exists  i$n-$side ($(git -C "$dir" rev-parse --short HEAD))"
    else
      git -C "$REPO" worktree add --detach -q "$dir" "$rev"
      echo "created i$n-$side at $rev"
    fi
  done
done
