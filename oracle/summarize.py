#!/usr/bin/env python3
"""Summarize a proposal run: per-candidate outcomes, per-run totals, labels sheet.

  summarize.py <run_id>

Outcome per candidate (pre -> post):
  detects       violation -> pass   (catches the bug, accepts the fix)
  detects?      error -> pass       (inspect: buggy code crashed, or the check
                                     relies on something the fix added)
  false alarm   * -> violation      (rejects the developers' fix)
  broken        * -> error
  vacuous       pass -> pass        (holds on both; does not see this bug)

Writes results/<run_id>_labels.csv for the author's judgment of each candidate
(human_label: correct | fragile | wrong | vacuous); existing labels are preserved.
"""
import ast
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LABEL_COLS = ["invariant", "issue", "kind", "statement", "pre", "post", "outcome",
              "human_label", "notes"]


def constants(path):
    out = {}
    for node in ast.parse(path.read_text()).body:
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant):
            for t in node.targets:
                if isinstance(t, ast.Name):
                    out[t.id] = node.value.value
    return out


def outcome(pre, post):
    if post is None or pre is None:
        return "not run"
    if post == "error":
        return "broken"
    if post == "violation":
        return "false alarm"
    return {"violation": "detects", "error": "detects?", "pass": "vacuous"}[pre]


def main():
    run = sys.argv[1]
    gen = ROOT / "generated" / run
    log = ROOT / f"results/{run}.jsonl"
    latest = {}
    if log.exists():
        for line in log.read_text().splitlines():
            r = json.loads(line)
            latest[(r["invariant"], r["side"])] = r

    rows = []
    for f in sorted(gen.glob("i*_c*.py"), key=lambda p: (int(p.stem.split("_")[0][1:]), p.stem)):
        c = constants(f)
        pre, post = latest.get((f.name, "pre")), latest.get((f.name, "post"))
        rows.append({
            "invariant": f.name, "issue": f.stem.split("_")[0][1:],
            "kind": c.get("KIND", ""), "statement": c.get("STATEMENT", ""),
            "pre": pre and pre["status"], "post": post and post["status"],
            "pre_detail": pre and (pre.get("error") or f"{pre['residual']:.3g}"),
            "post_detail": post and (post.get("error") or f"{post['residual']:.3g}"),
            "outcome": outcome(pre and pre["status"], post and post["status"]),
        })

    print("| Invariant | Kind | Statement | Pre | Post | Outcome |\n|---|---|---|---|---|---|")
    for r in rows:
        cell = lambda s, d: f"{s} ({(d or '')[:40]})" if s else "—"
        print(f"| {r['invariant']} | {r['kind']} | {r['statement'][:70]} | "
              f"{cell(r['pre'], r['pre_detail'])} | {cell(r['post'], r['post_detail'])} | {r['outcome']} |")

    metas = [json.loads(p.read_text()) for p in sorted(gen.glob("i*.meta.json"))]
    issues = {m["issue"] for m in metas}
    detected = {int(r["issue"]) for r in rows if r["outcome"] == "detects"}
    maybe = {int(r["issue"]) for r in rows if r["outcome"] == "detects?"} - detected
    cost = sum(m["cost_usd"] or 0 for m in metas)
    out_tok = sum((m["usage"] or {}).get("output_tokens", 0) for m in metas)
    count = lambda o: sum(r["outcome"] == o for r in rows)
    print(f"\nRun {run}: {len(issues)} issues, {len(rows)} candidates")
    print(f"  outcomes: detects {count('detects')}, detects? {count('detects?')}, "
          f"vacuous {count('vacuous')}, false alarm {count('false alarm')}, broken {count('broken')}")
    print(f"  bugs detected by >=1 candidate: {len(detected)}/{len(issues)}"
          f" (+{len(maybe)} via pre-fix error only)")
    print(f"  cost ${cost:.2f} total, ${cost / max(len(issues), 1):.2f}/issue, {out_tok} output tokens")

    labels_path = ROOT / f"results/{run}_labels.csv"
    old = {}
    if labels_path.exists():
        old = {r["invariant"]: r for r in csv.DictReader(open(labels_path))}
    with open(labels_path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=LABEL_COLS)
        w.writeheader()
        for r in rows:
            prev = old.get(r["invariant"], {})
            w.writerow({**{k: r.get(k, "") for k in LABEL_COLS},
                        "human_label": prev.get("human_label", ""), "notes": prev.get("notes", "")})
    print(f"  labels sheet: {labels_path}")


if __name__ == "__main__":
    main()
