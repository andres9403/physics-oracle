#!/usr/bin/env python3
"""Print a compact view of instances.csv. Usage: show.py [all]"""
import csv
import sys
from pathlib import Path

rows = list(csv.DictReader(open(Path(__file__).parent / "instances.csv")))
show_all = len(sys.argv) > 1 and sys.argv[1] == "all"
for r in rows:
    if not show_all and r["draft_category"] == "not_physics":
        continue
    print(f"{r['issue']:>4} {r['draft_category'][:12]:12} mod={r['modules'][:28]:28} "
          f"+{r['src_added']:>4}/-{r['src_removed']:<4} integ={r['needs_integrator']:3} "
          f"rev={r['reviews']:>2} {r['section_1_1_hint'][:20]:20} | {r['issue_title'][:70]}")
