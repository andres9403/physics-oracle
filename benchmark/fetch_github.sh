#!/usr/bin/env bash
# Dump PharmaPy issue and PR metadata from GitHub (plan Section 4.4).
set -euo pipefail
cd "$(dirname "$0")"
REPO=PharmaPy-org/PharmaPy

gh issue list -R "$REPO" --label bug --state closed --limit 500 \
  --json number,title,labels,closedAt > closed_bugs.json
gh issue list -R "$REPO" --state all --limit 1000 \
  --json number,title,labels,state,createdAt,closedAt > all_issues.json
gh pr list -R "$REPO" --state merged --limit 500 \
  --json number,title,headRefName,mergeCommit,mergedAt,body,reviews,closingIssuesReferences \
  > merged_prs.json

python3 - <<'EOF'
import json
for f in ["closed_bugs.json", "all_issues.json", "merged_prs.json"]:
    print(f, len(json.load(open(f))))
EOF
