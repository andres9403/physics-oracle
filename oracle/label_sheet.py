#!/usr/bin/env python3
"""Blind labeling sheet for the author's correctness labels (RQ4).

  label_sheet.py full-issue          -> catalog/full-issue_label.md
                                        results/full-issue_labels_blind.csv (created once)
  label_sheet.py full-issue --merge  -> copies the blind labels into
                                        results/full-issue_labels.csv (human_label, notes)

The sheet shows only what each candidate declares about itself (kind, statement,
equation, symbols, assumptions, tolerance, code) and the bug's title. It omits
execution outcomes, the Codex reviewer's verdict and the reviewer's transcriptions,
which can carry its critique, so the labels are independent of both.
"""
import argparse
import ast
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LABELS = ("correct", "fragile", "wrong", "vacuous")
RUBRIC = """\
Label each candidate with exactly one of:

- **correct**: the law is true for the model being simulated, the expected value is
  derived independently of the implementation, and the check exercises the code it
  claims to.
- **fragile**: the law is true, but the expected value copies a numerical convention
  physics does not fix (a quadrature rule, grid, bin width, ordering) that the code
  happens to share, so a correct patch that changed the convention would fail it.
- **wrong**: the law is false or needs assumptions the code does not make; or the
  expected value depends on a convention that differs from the code's; or units or
  bases are inconsistent; or the tolerance is below legitimate solver error.
- **vacuous**: it cannot fail meaningfully (it re-runs the code under test for the
  expected value, the tolerance is too loose, or it checks an unrelated quantity).
  Metamorphic relations are not tautologies just because both sides call the same code.

Write the label in `results/{run}_labels_blind.csv` (column `label`; optional `notes`),
then run `python3 oracle/label_sheet.py {run} --merge`. Note your total time.
"""


def declared(path):
    tree = ast.parse(path.read_text())
    out = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 \
                and isinstance(node.targets[0], ast.Name):
            try:
                out[node.targets[0].id] = ast.literal_eval(node.value)
            except ValueError:
                pass
    return out


def code_of(path):
    lines = path.read_text().splitlines()
    start = next((i for i, l in enumerate(lines) if l.startswith(("def ", "import ", "from "))),
                 0)
    return "\n".join(lines[start:])


def build(run):
    gen = ROOT / "generated" / run
    titles = {r["issue"]: r["issue_title"]
              for r in csv.DictReader(open(ROOT / "benchmark/instances.csv"))}
    files = sorted(gen.glob("i*_c*.py"),
                   key=lambda p: (int(p.stem[1:].split("_")[0]), p.stem))
    md = [f"# Labeling sheet: run `{run}` ({len(files)} candidates)", "",
          RUBRIC.format(run=run), ""]
    issue = None
    for f in files:
        d = declared(f)
        n = str(d.get("ISSUE", f.stem[1:].split("_")[0]))
        if n != issue:
            issue = n
            md += [f"## Bug #{n}: {titles.get(n, '')}", ""]
        md += [f"### {f.name} · {d.get('KIND', '')}", "", d.get("STATEMENT", ""), ""]
        if d.get("EQUATION"):
            md += ["$$", d["EQUATION"], "$$", ""]
        if d.get("SYMBOLS"):
            md += [f"*Symbols:* {d['SYMBOLS']}", ""]
        for a in d.get("ASSUMPTIONS", []) or []:
            md.append(f"- {a}")
        md += ["", f"*Tolerance:* `{d.get('TOLERANCE', '')}`", "",
               "<details><summary>Code</summary>", "", "```python", code_of(f), "```", "",
               "</details>", ""]
    (ROOT / f"catalog/{run}_label.md").write_text("\n".join(md))
    sheet = ROOT / f"results/{run}_labels_blind.csv"
    if not sheet.exists():
        with open(sheet, "w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["invariant", "issue", "label", "notes"])
            for f in files:
                w.writerow([f.name, declared(f).get("ISSUE", ""), "", ""])
    print(f"catalog/{run}_label.md, {sheet.relative_to(ROOT)}")


def merge(run):
    blind = {r["invariant"]: r for r in csv.DictReader(open(ROOT / f"results/{run}_labels_blind.csv"))}
    bad = {k: r["label"] for k, r in blind.items() if r["label"] and r["label"] not in LABELS}
    if bad:
        sys.exit(f"unknown labels: {bad}")
    path = ROOT / f"results/{run}_labels.csv"
    rows = list(csv.DictReader(open(path)))
    for r in rows:
        b = blind.get(r["invariant"])
        if b and b["label"]:
            r["human_label"], r["notes"] = b["label"], b["notes"]
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    done = sum(1 for r in rows if r["human_label"])
    print(f"{path.relative_to(ROOT)}: {done}/{len(rows)} labeled")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("run")
    ap.add_argument("--merge", action="store_true")
    a = ap.parse_args()
    merge(a.run) if a.merge else build(a.run)
