#!/usr/bin/env python3
"""Build human-readable invariant catalogs (Markdown + LaTeX math) for runs.

  catalog.py pilot-opus test-i50 ...          ->  catalog/<run>.md         (full)
  catalog.py --blind pilot-opus test-i50 ...  ->  catalog/<run>_gate.md    (for the human gate)
                                                  results/<run>_gate.csv   (keep/drop decisions)

Full catalog: the law as an equation, symbols, assumptions, the code it
exercises, the reviewer's verdict and reasoning, the execution outcome, the
suggested reference (unverified), the author's label, and the code.

Blind catalog: what a human gate may see before deciding which candidates to
keep. It omits execution outcomes and the reviewer's verdict, reasoning and
problems, so the human decision is independent of both. The equation, symbols
and assumptions come from the candidate itself when it declares them (EQUATION,
SYMBOLS, ASSUMPTIONS, REFERENCE); for older candidates they are the reviewer
pass's transcription, and the catalog says so.

Math renders in VS Code's Markdown preview (Ctrl+Shift+V) and on GitHub.
"""
import argparse
import ast
import csv
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "oracle"))
from propose import instances, issue_text  # noqa: E402
from summarize import outcome  # noqa: E402

EXEC_TEXT = {"detects": "**detects** (violated before the fix, holds after)",
             "detects?": "crashes before the fix, holds after (inspect)",
             "vacuous": "did not trigger (holds before and after)",
             "false alarm": "**rejects the fix** (violated after the fix)",
             "broken": "crashes after the fix", "not run": "not run"}
GATE_COLS = ["invariant", "issue", "decision", "reason"]


def constants(path):
    """Module-level literal assignments (strings, numbers, lists) of a candidate."""
    out = {}
    for node in ast.parse(path.read_text()).body:
        if isinstance(node, ast.Assign):
            try:
                value = ast.literal_eval(node.value)
            except ValueError:
                continue
            for t in node.targets:
                if isinstance(t, ast.Name):
                    out[t.id] = value
    return out


def latest(run):
    log = ROOT / f"results/{run}.jsonl"
    out = {}
    if log.exists():
        for line in log.read_text().splitlines():
            r = json.loads(line)
            out[(r["invariant"], r["side"])] = r
    return out


def read_csv(path, key="invariant"):
    return {r[key]: r for r in csv.DictReader(open(path))} if path.exists() else {}


def detail(r):
    if not r:
        return "—"
    return f"{r['status']} ({r.get('error') or format(r['residual'], '.3g')})"


def describe(c, rv):
    """Equation, symbols, assumptions, reference: from the candidate if declared, else the reviewer."""
    if c.get("EQUATION"):
        return (c["EQUATION"], c.get("SYMBOLS", ""), c.get("ASSUMPTIONS", []),
                c.get("REFERENCE", ""), "declared by the candidate")
    if rv:
        return (rv["equation_latex"], rv["symbols"], rv["assumptions"], rv["reference"],
                "transcribed by the reviewer pass")
    return None


def build(run, blind):
    gen = ROOT / "generated" / run
    rows = instances()
    ex = latest(run)
    labels = read_csv(ROOT / f"results/{run}_labels.csv")
    gate_path = ROOT / f"results/{run}_gate.csv"
    gate = read_csv(gate_path)
    metas = {m["issue"]: m for m in (json.loads(p.read_text()) for p in gen.glob("i*.meta.json"))}
    reviews = {}
    for p in gen.glob("i*.review.json"):
        rv = json.loads(p.read_text())
        for c in rv["candidates"]:
            reviews[c["file"]] = {**c, "reviewer": rv["reviewer"]}

    entries, summary, gate_rows = [], [], []
    for n in sorted(metas):
        title = issue_text(n)["title"] if (ROOT / f"benchmark/issues/i{n}.json").exists() else ""
        row = rows[n]
        entries.append(f"## #{n}: {title}\n\n"
                       f"Category: {row.get('category') or row['draft_category']} · "
                       f"touched: {', '.join(f'`{p}`' for p in row['src_paths'].split(';') if p)}"
                       + ("" if blind else f" · pre `{row['pre']}` → post `{row['merge']}`") + "\n")
        for f in sorted(gen.glob(f"i{n}_c*.py")):
            c, rv = constants(f), reviews.get(f.name)
            pre, post = ex.get((f.name, "pre")), ex.get((f.name, "post"))
            oc = outcome(pre and pre["status"], post and post["status"])
            desc = describe(c, rv)
            law = rv["law"] if rv else c.get("STATEMENT", "")[:60]
            # The reviewer's law summary, assumptions and reference can carry its critique
            # (e.g. "requires an explicit binning convention"); a blind gate shows only the
            # candidate's own words plus the reviewer's neutral equation and symbols.
            transcribed = desc is not None and desc[4] != "declared by the candidate"
            if blind and transcribed:
                law = c.get("STATEMENT", "")[:90]
                desc = (desc[0], desc[1], [], "", desc[4])
            decision = gate.get(f.name, {}).get("decision", "")
            gate_rows.append({"invariant": f.name, "issue": n, "decision": decision,
                              "reason": gate.get(f.name, {}).get("reason", "")})

            e = [f"### {f.stem}: {law}\n", f"**Statement.** {c.get('STATEMENT', '')}\n"]
            if desc:
                eq, sym, assume, ref, source = desc
                e += [f"$$\n{eq}\n$$\n", f"**Symbols.** {sym}\n"]
                if assume:
                    e.append("**Assumptions.**\n" + "\n".join(f"- {a}" for a in assume) + "\n")
            if rv:
                e.append(f"**Code under test.** {rv['code_under_test']}"
                         + ("" if blind else f" (exercises the change: {'yes' if rv['exercises_change'] else 'no'})")
                         + "\n")
            e.append(f"**Kind** {c.get('KIND', '')}; **tolerance** {c.get('TOLERANCE', '')} (relative).\n")
            if blind:
                e.append(f"**Your decision** (`results/{run}_gate.csv`): keep or drop. "
                         f"Current: {decision or '_undecided_'}\n")
            else:
                if rv:
                    e.append(f"**Reviewer** ({rv['reviewer']}): **{rv['verdict']}**, {rv['confidence']} "
                             f"confidence. {rv['reasoning']}\n")
                    if rv["problems"]:
                        e.append("**Problems noted.**\n" + "\n".join(f"- {p}" for p in rv["problems"]) + "\n")
                e += [f"**Execution.** {EXEC_TEXT[oc]}. Pre: {detail(pre)}; post: {detail(post)}.\n",
                      f"**Human gate.** {decision or '_undecided_'} · "
                      f"**Author label.** {labels.get(f.name, {}).get('human_label') or '_unlabeled_'}\n"]
            if desc and desc[3]:
                e.append(f"**Reference** (unverified; {desc[4]}). {desc[3]}\n")
            e.append(f"<details><summary>Code</summary>\n\n```python\n{f.read_text()}\n```\n</details>\n")
            entries.append("\n".join(e))
            summary.append((f.name, law, rv["verdict"] if rv else "—", oc, decision or "—"))

    mode = next(iter(metas.values()))["mode"] if metas else ""
    gen_models = ", ".join(sorted({m for mt in metas.values() for m in mt["models_used"]}))
    if blind:
        head = [f"# Gate report: run `{run}`\n",
                f"Candidates proposed by {gen_models} "
                f"({'with issue text' if mode == 'issue' else 'without issue text'}). "
                f"Decide for each candidate whether to **keep** it (a correct physical law, "
                f"correctly checked) or **drop** it (wrong, convention-dependent, or unable to fail). "
                f"Record decisions in `results/{run}_gate.csv` (column `decision`: keep / drop; "
                f"optional `reason`) and note your total time. Execution results and the automatic "
                f"reviewer's verdicts are deliberately hidden. For candidates that do not declare their own "
                f"equation, the equation and symbols shown were transcribed by the reviewer pass; its "
                f"summaries, assumptions and references are omitted because they can carry its judgment.\n",
                "| Candidate | Law | Decision |", "|---|---|---|"]
        head += [f"| {a} | {b} | {e} |" for a, b, c, d, e in summary]
        out = ROOT / f"catalog/{run}_gate.md"
        with open(gate_path, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=GATE_COLS)
            w.writeheader()
            w.writerows(gate_rows)
    else:
        head = [f"# Invariant catalog: run `{run}`\n",
                f"Generator: {gen_models} "
                f"({'with issue text' if mode == 'issue' else 'without issue text'}). "
                f"Execution outcome is pre-fix → post-fix; neither the reviewer nor the human gate saw it. "
                f"References are suggestions and must be verified before citing.\n",
                "| Candidate | Law | Reviewer | Execution | Human gate |", "|---|---|---|---|---|"]
        head += [f"| {a} | {b} | {c} | {d} | {e} |" for a, b, c, d, e in summary]
        agree = Counter((s[2], s[3]) for s in summary)
        head.append("\nReviewer verdict × execution outcome: " +
                    ", ".join(f"{v}/{o}: {k}" for (v, o), k in sorted(agree.items())) + "\n")
        out = ROOT / f"catalog/{run}.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text("\n".join(head) + "\n---\n\n" + "\n\n".join(entries))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--blind", action="store_true", help="gate report without outcomes or verdicts")
    args = ap.parse_args()
    for run in args.runs:
        print(build(run, args.blind))


if __name__ == "__main__":
    main()
