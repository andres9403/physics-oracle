#!/usr/bin/env python3
"""Compare review gates on the same candidates, scored by execution outcomes.

Gates decide which proposed candidates the oracle keeps:
  none           keep everything
  codex          keep if the Codex reviewer judged it correct
  codex+fragile  keep if Codex judged it correct or fragile (valid law, shared convention)
  human          keep if the human gate decided keep (results/<run>_gate.csv)
  codex and human  keep only if both keep
  codex or human   keep if either keeps

Every gate is scored by what its kept candidates do on the historical pre/post
pairs (not by anyone's labels): bugs still caught, false alarms let through,
detecting candidates dropped. Also reports Codex-human agreement and kappa.

  gates.py test-i50 pilot-opus i101-opus
"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "oracle"))
from summarize import outcome  # noqa: E402

YES = {"keep", "k", "yes", "y", "1"}
NO = {"drop", "d", "no", "n", "0"}


def load(run):
    gen = ROOT / "generated" / run
    st = {}
    log = ROOT / f"results/{run}.jsonl"
    if log.exists():
        for line in log.read_text().splitlines():
            r = json.loads(line)
            st[(r["invariant"], r["side"])] = r["status"]
    codex = {}
    for p in gen.glob("i*.review.json"):
        for c in json.loads(p.read_text())["candidates"]:
            codex[c["file"]] = c["verdict"]
    human = {}
    gp = ROOT / f"results/{run}_gate.csv"
    if gp.exists():
        for r in csv.DictReader(open(gp)):
            d = r["decision"].strip().lower()
            if d in YES | NO:
                human[r["invariant"]] = d in YES
    rows = []
    for f in sorted(gen.glob("i*_c*.py")):
        n = int(f.stem.split("_")[0][1:])
        rows.append({"file": f.name, "issue": n,
                     "outcome": outcome(st.get((f.name, "pre")), st.get((f.name, "post"))),
                     "codex": codex.get(f.name), "human": human.get(f.name)})
    return rows


def codex_keep(r):
    return r["codex"] == "correct"


def kappa(pairs):
    n = len(pairs)
    if not n:
        return None
    po = sum(a == b for a, b in pairs) / n
    pa, pb = sum(a for a, _ in pairs) / n, sum(b for _, b in pairs) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def main():
    rows = [r for run in sys.argv[1:] for r in load(run)]
    bugs = sorted({r["issue"] for r in rows})
    has_human = [r for r in rows if r["human"] is not None]
    gates = {
        "none": lambda r: True,
        "codex": codex_keep,
        "codex+fragile": lambda r: r["codex"] in ("correct", "fragile"),
        "human": lambda r: bool(r["human"]),
        "codex and human": lambda r: codex_keep(r) and bool(r["human"]),
        "codex or human": lambda r: codex_keep(r) or bool(r["human"]),
    }
    print(f"{len(rows)} candidates, {len(bugs)} bugs; human decisions for {len(has_human)}\n")
    print("| Gate | Kept | Bugs caught | False alarms kept | Detecting dropped |")
    print("|---|---|---|---|---|")
    for name, keep in gates.items():
        if "human" in name and len(has_human) < len(rows):
            print(f"| {name} | (needs a human decision for every candidate) | | | |")
            continue
        kept = [r for r in rows if keep(r)]
        caught = len({r["issue"] for r in kept if r["outcome"] == "detects"})
        fa = sum(r["outcome"] == "false alarm" for r in kept)
        dropped = sum(r["outcome"] == "detects" and not keep(r) for r in rows)
        print(f"| {name} | {len(kept)}/{len(rows)} | {caught}/{len(bugs)} | {fa} | {dropped} |")
    pairs = [(codex_keep(r), r["human"]) for r in has_human if r["codex"] is not None]
    if pairs:
        agree = sum(a == b for a, b in pairs) / len(pairs)
        print(f"\nCodex-human agreement on keep/drop: {agree:.0%} over {len(pairs)} candidates, "
              f"Cohen's kappa = {kappa(pairs):.2f}")
        for r in has_human:
            if r["codex"] is not None and codex_keep(r) != r["human"]:
                print(f"  disagree: {r['file']} codex={r['codex']} "
                      f"human={'keep' if r['human'] else 'drop'} outcome={r['outcome']}")


if __name__ == "__main__":
    main()
