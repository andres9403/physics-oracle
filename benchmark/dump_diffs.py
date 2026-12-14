#!/usr/bin/env python3
"""Write each instance's source-only fix diff to benchmark/diffs/i<N>.diff."""
import csv
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = Path.home() / "research/PharmaPy"
out = HERE / "diffs"
out.mkdir(exist_ok=True)

for r in csv.DictReader(open(HERE / "instances.csv")):
    paths = [p for p in r["src_paths"].split(";") if p]
    diff = subprocess.run(["git", "-C", str(REPO), "diff", "-U3", r["pre"], r["merge"], "--", *paths],
                          capture_output=True, text=True).stdout if paths else ""
    header = f"# issue {r['issue']}: {r['issue_title']}\n# PR #{r['pr']} {r['branch']}  pre={r['pre']} post={r['merge']}\n"
    (out / f"i{r['issue']}.diff").write_text(header + diff)
    print(f"{r['issue']:>4} {r['draft_category'][:14]:14} {len(diff.splitlines()):>5} lines | {r['issue_title'][:80]}")
