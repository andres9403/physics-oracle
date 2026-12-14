#!/usr/bin/env python3
"""Benchmark funnel and category breakdown for the report (markdown).

Uses confirmed_physics / selected columns once filled in; falls back to the
draft classification until then.
"""
import csv
import json
import subprocess
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = Path.home() / "research/PharmaPy"
SINCE = "2026-07-02"
YES = ("yes", "y", "1", "x")

rows = list(csv.DictReader(open(HERE / "instances.csv")))
subjects = subprocess.run(["git", "-C", str(REPO), "log", "--merges", "--first-parent", "master",
                           f"--since={SINCE}T00:00:00", "--format=%s"], capture_output=True, text=True).stdout.splitlines()
prs = json.loads((HERE / "merged_prs.json").read_text())

confirmed = any(r["confirmed_physics"].strip() for r in rows)
verdict = lambda r: r["confirmed_physics"].strip().lower()
physics = [r for r in rows if (verdict(r) in YES + ("partial",) if confirmed
                               else r["draft_category"] != "not_physics")]
selected = [r for r in rows if r["selected"].strip().lower() in YES]
category = lambda r: r.get("category") or r["draft_category"]

print("| Stage | Count |\n|---|---|")
print(f"| Merged PRs since {SINCE} (gh) | {sum(p['mergedAt'] >= SINCE for p in prs)} |")
print(f"| Merge commits on master first-parent | {len(subjects)} |")
print(f"| ... from fix/ branches | {sum('/fix/' in s for s in subjects)} |")
print(f"| Single-issue fixes (fix/issue-N) | {len(rows)} |")
print(f"| ... with a source change | {sum(int(r['src_files']) > 0 for r in rows)} |")
print(f"| Physics-related ({'confirmed' if confirmed else 'draft'}) | {len(physics)} |")
if confirmed:
    print(f"| ... of which partial (crash + physics fix) | {sum(verdict(r) == 'partial' for r in physics)} |")
print(f"| Selected | {len(selected) or '—'} |")

pool = selected or physics
print(f"\n| Category | n | Needs integrator | Function-level | Median src lines | Median reviews |"
      f"\n|---|---|---|---|---|---|")
by = {}
for r in pool:
    by.setdefault(category(r), []).append(r)
med = lambda xs: sorted(xs)[len(xs) // 2]
for cat, rs in sorted(by.items(), key=lambda kv: -len(kv[1])):
    print(f"| {cat} | {len(rs)} | {sum(r['needs_integrator'] == 'yes' for r in rs)} | "
          f"{sum(r.get('function_level') == 'yes' for r in rs)} | "
          f"{med([int(r['src_added']) + int(r['src_removed']) for r in rs])} | "
          f"{med([int(r['reviews']) for r in rs])} |")
print(f"\nInvariant kinds: {dict(Counter(r.get('invariant_kind', '') for r in pool).most_common())}")
print(f"Families: {dict(Counter(r.get('family', '') for r in pool).most_common())}")
print(f"\nModules:{dict(Counter(m for r in pool for m in r['modules'].split(';') if m).most_common())}")
