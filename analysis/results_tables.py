#!/usr/bin/env python3
"""Print every results table, as markdown, from the committed data.

  python3 analysis/results_tables.py

Detection by information mode, review gates, known-answer controls, the author's labels
(and the labels used as a gate), patch acceptance by condition, and cost. Counts carry
95% Wilson intervals.
"""
import csv
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
for sub in ("oracle", "harness"):
    sys.path.insert(0, str(ROOT / sub))
from summarize import outcome  # noqa: E402
from gates import load as gate_rows  # noqa: E402
import hidden_tests  # noqa: E402
import repo_tests  # noqa: E402

MODES = [("full-issue", "Issue"), ("full-patch", "Patch"), ("full-noissue", "Neither")]
PATCH_DIR = ROOT / "patches/bench-luna"
SIDES = ("p1", "p2", "p3")
IFACE = re.compile(r"^(AttributeError|TypeError|UnboundLocalError|ImportError|NameError"
                   r"|Failed: (Regex|DID NOT)|.*StopAfterSetup)")
MD = True  # markdown only


# ---------------------------------------------------------------- helpers
def wilson(k, n, z=1.96):
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def frac(k, n, ci=True):
    if not ci or n == 0:
        return f"{k}/{n}"
    lo, hi = wilson(k, n)
    return f"{k}/{n} [{lo * 100:.0f}--{hi * 100:.0f}\\%]" if not MD else f"{k}/{n} [{lo*100:.0f}-{hi*100:.0f}%]"


def jsonl(path):
    out = {}
    if path.exists():
        for line in path.read_text().splitlines():
            r = json.loads(line)
            out[(r["invariant"], r["side"])] = r
    return out


def table(label, caption, cols, rows, star=False, notes=None, text_cols=1):
    """rows: list of lists, or the string 'MIDRULE'."""
    if MD:
        out = [f"\n### {caption}\n", "| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
        out += [("| _" + r + "_ |") if isinstance(r, str) else "| " + " | ".join(map(str, r)) + " |"
                for r in rows if r != "MIDRULE"]
        return "\n".join(out) + ("\n\n" + notes if notes else "") + "\n"
    env = "table*" if star else "table"
    spec = "l" * text_cols + "r" * (len(cols) - text_cols)
    def line(r):
        if r == "MIDRULE":
            return "\\midrule"
        if isinstance(r, str):  # a pending placeholder spanning the table
            return f"\\multicolumn{{{len(cols)}}}{{l}}{{\\emph{{{r}}}}} \\\\"
        return " & ".join(map(str, r)) + " \\\\"
    body = "\n".join(line(r) for r in rows)
    cap = caption + (" " + notes if notes else "")
    return (f"\\begin{{{env}}}[t]\n\\caption{{{cap}}}\n\\label{{tab:{label}}}\n\\small\n"
            f"\\begin{{tabular}}{{{spec}}}\n\\toprule\n{' & '.join(cols)} \\\\\n\\midrule\n{body}\n"
            f"\\bottomrule\n\\end{{tabular}}\n\\end{{{env}}}\n")


def pending(what, ncols=None):
    return f"pending: {what}"


def meta_costs(run, sub=""):
    return [float(json.loads(p.read_text()).get("cost_usd") or 0)
            for p in (ROOT / "generated" / run / sub).glob("i*.meta.json")]


# ---------------------------------------------------------------- oracle level
def detection():
    rows = []
    for run, name in MODES:
        rs = gate_rows(run)
        c = Counter(r["outcome"] for r in rs)
        bugs = len({r["issue"] for r in rs})
        caught = len({r["issue"] for r in rs if r["outcome"] == "detects"})
        rows.append([name, frac(caught, bugs), c["detects"], c["detects?"], c["false alarm"],
                     c["broken"], c["vacuous"], f"{sum(meta_costs(run)):.2f}"])
    return table("detection", "Detection by information mode (25 bugs, 3 candidates each, "
                 "outcomes at each bug's own pre/post commits).",
                 ["Mode", "Bugs caught", "Detects", "Crash pre", "Rejects fix", "Crash post",
                  "No trigger", "USD"], rows, star=True,
                 notes="Issue: issue text and pre-fix snapshot; Patch: the fix diff and snapshot, no "
                       "issue; Neither: snapshot only. Interval: 95\\% Wilson.")


def controls_pre(run):
    ctl = jsonl(ROOT / f"results/{run}_controls.jsonl")
    gen = ROOT / "generated" / run / "controls"

    def status(f):
        if (gen / f"{Path(f).stem}_ctl.none.txt").exists():
            return "none"
        r = ctl.get((f.replace(".py", "_ctl.py"), "pre"))
        return r["status"] if r else "missing"
    return status


def gates():
    rows = []
    for run, name in MODES:
        rs = gate_rows(run)
        ctl = controls_pre(run)
        has_human = all(r["human"] is not None for r in rs)
        g = {"none": lambda r: True,
             "Codex": lambda r: r["codex"] == "correct",
             "Codex+fragile": lambda r: r["codex"] in ("correct", "fragile"),
             "Codex+step 3": lambda r: r["codex"] == "correct" and ctl(r["file"]) in ("pass", "none", "missing"),
             "human": lambda r: bool(r["human"]),
             "Codex and human": lambda r: r["codex"] == "correct" and bool(r["human"]),
             "Codex or human": lambda r: r["codex"] == "correct" or bool(r["human"])}
        if not (ROOT / f"results/{run}_controls.jsonl").exists():
            g.pop("Codex+step 3")
        for i, (gname, keep) in enumerate(g.items()):
            label = name if i == 0 else ""
            if "human" in gname and not has_human:
                continue  # expert gate not run (scope decision, Dec 9); rows appear if decisions exist
            kept = [r for r in rs if keep(r)]
            caught = len({r["issue"] for r in kept if r["outcome"] == "detects"})
            rows.append([label, gname, f"{len(kept)}/{len(rs)}", f"{caught}/{len({r['issue'] for r in rs})}",
                         sum(r["outcome"] == "false alarm" for r in kept),
                         sum(r["outcome"] == "detects" and not keep(r) for r in rs)])
        rows.append("MIDRULE")
    return table("gates", "Review gates on the same candidates, scored by execution outcomes.",
                 ["Mode", "Gate", "Kept", "Bugs caught", "False alarms kept", "Detecting dropped"],
                 rows[:-1], star=True, text_cols=2)


def step3():
    rows = []
    for run, name in MODES[:2]:
        if not (ROOT / f"results/{run}_controls.jsonl").exists():
            continue
        rs = gate_rows(run)
        ctl = controls_pre(run)
        for oc in ("detects", "detects?", "vacuous", "false alarm", "broken"):
            sub = [r for r in rs if r["outcome"] == oc]
            if not sub:
                continue
            st = Counter(ctl(r["file"]) for r in sub)
            rows.append([name if oc == "detects" else "", oc, len(sub),
                         st["violation"] + st["error"], st["none"] + st["missing"]])
        rows.append("MIDRULE")
    cost = sum(meta_costs("full-issue", "controls")) + sum(meta_costs("full-patch", "controls"))
    return table("step3", f"Step 3 known-answer controls on the pre-fix code (USD {cost:.2f}). "
                 "A candidate whose control fails is discarded.",
                 ["Mode", "Outcome", "$n$", "Discarded", "No control"], rows[:-1], text_cols=2)


def labeled_rows(run="full-issue"):
    """Issue-mode candidates the author labeled (Dec 13: bugs #18-#68, 48 of 75), with Codex verdicts."""
    p = ROOT / f"results/{run}_labels.csv"
    if not p.exists():
        return []
    codex = {r["file"]: r["codex"] for r in gate_rows(run)}
    out = []
    for r in csv.DictReader(open(p)):
        lab = r["human_label"].strip().lower()
        if lab:
            out.append({"inv": r["invariant"], "issue": r["issue"], "label": lab,
                        "outcome": r["outcome"], "codex": codex.get(r["invariant"])})
    return out


def labels():
    """Author labels by outcome on the developers' fix, and agreement with the Codex reviewer."""
    rs = labeled_rows()
    if not rs:
        return table("labels", "Author labels.", ["Label"], [pending("author labels")])
    from gates import kappa
    nb = len({r["issue"] for r in rs})
    outs = [("detects", "Det."), ("false alarm", "Rej."),
            ("vacuous", "Silent"), ("broken", "Crash")]
    rows = []
    for lab in ("correct", "fragile", "wrong", "vacuous"):
        g = [r for r in rs if r["label"] == lab]
        if not g:
            continue
        rows.append([lab, len(g), sum(r["codex"] == lab for r in g)]
                    + [sum(r["outcome"] == o for r in g) for o, _ in outs])
    rows += ["MIDRULE", ["all", len(rs), sum(r["codex"] == r["label"] for r in rs)]
             + [sum(r["outcome"] == o for r in rs) for o, _ in outs]]
    pairs = [(r["codex"] == "correct", r["label"] == "correct") for r in rs]
    k = kappa(pairs)
    agree = sum(a == b for a, b in pairs)
    cap = (f"Author labels of the issue-mode candidates for {nb} of the 25 bugs ({len(rs)} of 75 "
           f"candidates; the rest are unlabeled), against the Codex reviewer's label and each "
           f"candidate's outcome (Det.: detects; Rej.: rejects the fix, a false alarm; Silent: never "
           f"fires; Crash: crashes on the fixed code; Same: Codex gave the same label). "
           f"On correct vs.\ not, author and "
           f"reviewer agree on {agree} of {len(rs)} (Cohen's $\\kappa={k:.2f}$).")
    return table("labels", cap, ["Author", "$n$", "Same", *[c for _, c in outs]], rows)


def human_gate():
    """Gates restricted to the author-labeled bugs: what each keeps."""
    rs = labeled_rows()
    if not rs:
        return ""
    bugs = {r["issue"] for r in rs}
    gates = [("No gate", lambda r: True),
             ("Codex", lambda r: r["codex"] == "correct"),
             ("Author", lambda r: r["label"] == "correct"),
             ("Author (correct or fragile)", lambda r: r["label"] in ("correct", "fragile")),
             ("Codex and author", lambda r: r["codex"] == "correct" and r["label"] == "correct")]
    rows = []
    for name, f in gates:
        kept = [r for r in rs if f(r)]
        rows.append([name, len(kept),
                     f"{len({r['issue'] for r in kept if r['outcome'] == 'detects'})}/{len(bugs)}",
                     sum(r["outcome"] == "false alarm" for r in kept),
                     sum(r["outcome"] == "detects" and not f(r) for r in rs)])
    return table("humangate", f"The author's labels used as a review gate, on the {len(bugs)} labeled "
                 "bugs (issue mode): candidates kept, bugs still caught, false alarms admitted, and "
                 "detecting candidates discarded.",
                 ["Gate", "Kept", "Bugs", "False alarms", "Discarded"], rows)


# ---------------------------------------------------------------- patch level
def patch_groups():
    lat = hidden_tests.latest()
    gt = {}
    for (n, side), r in lat.items():
        if side not in SIDES or r.get("error"):
            continue
        v = hidden_tests.verdict(n, side, lat)
        if v is None:
            continue
        fails = v["failed_F2P"] + v["failed_P2P"]
        numeric = [m for m in (r["messages"].get(t, "") for t in fails) if not IFACE.match(m)]
        gt[(n, side)] = "pass" if not fails else ("interface" if not numeric else "numeric")
    return gt


def c2(n, side):
    p = PATCH_DIR / f"i{n}_{side}.review.json"
    if not p.exists():
        return None
    v = json.loads(p.read_text()).get("verdict") or {}
    return v.get("decision") == "approve"


def c5(n, side):
    """C5: reviewer told to check physics by execution; None if not run or contaminated."""
    p = PATCH_DIR / f"i{n}_{side}.physics.json"
    if not p.exists():
        return None
    r = json.loads(p.read_text())
    if r.get("contaminated") or not r.get("verdict"):
        return None
    return r["verdict"].get("decision") == "approve"


def c3(n, side, rs, st):
    kept = [r for r in rs if r["issue"] == n and r["codex"] == "correct"]
    return not any(st.get((r["file"], side), {}).get("status") == "violation" for r in kept)


def heldout_runs():
    """Latest run per (constraint, side), only for current, filled-in invariants/i<N>.py files
    (the logged hash must match the file, so runs of an edited or stub version do not count)."""
    import hashlib
    current = {}
    for f in (ROOT / "invariants").glob("i*.py"):
        if re.fullmatch(r"i\d+(_\w+)?\.py", f.name) and "raise NotImplementedError" not in f.read_text():
            current[f.name] = hashlib.sha256(f.read_bytes()).hexdigest()[:12]
    return {k: r for k, r in jsonl(ROOT / "results/residuals.jsonl").items()
            if current.get(k[0]) == r.get("invariant_sha256")}


def heldout(n, side, runs=None):
    """True/False if the author's held-out constraints pass/fail on this side; None if not run."""
    runs = heldout_runs() if runs is None else runs
    res = [r for (inv, s), r in runs.items()
           if s == side and r.get("issue") == n and re.fullmatch(rf"i{n}(_\w+)?\.py", inv)]
    if not res or any(r["status"] == "error" for r in res):
        return None
    return all(r["status"] == "pass" for r in res)


def patches():
    gt = patch_groups()
    rs = gate_rows("full-issue")
    st = jsonl(ROOT / "results/full-issue_patches.jsonl")
    c1lat = repo_tests.latest()
    groups = [("pass", "Hidden tests pass"), ("interface", "Fail on interface only"),
              ("numeric", "Fail a numeric check")]
    cond = {
        "C1 repository tests": lambda n, s: (repo_tests.verdict(n, s, c1lat) or {}).get("accept"),
        "C2 Claude review": c2,
        "C3 constraint check (Codex gate)": lambda n, s: c3(n, s, rs, st),
        "C4 constraint check and review": lambda n, s: c3(n, s, rs, st) and c2(n, s),
        "C5 agent checks physics": c5,
    }
    def cell(acc, keys):
        """accepted / patches the condition was run on (a condition not run on a patch returns None)"""
        vals = [v for v in (acc(*k) for k in keys) if v is not None]
        return f"{sum(bool(v) for v in vals)}/{len(vals)}"

    rows = []
    for cname, acc in cond.items():
        cells = []
        for g, _ in groups:
            keys = [k for k, v in gt.items() if v == g]
            cells.append(cell(acc, keys))
        cells.append(cell(acc, list(gt)))
        rows.append([cname] + cells)
    return table("patches", "Patches accepted by each condition, by the fix PR's hidden tests "
                 "(75 Codex patches, 3 per bug).",
                 ["Condition"] + [g for _, g in groups] + ["All"], rows, star=True)


def rq1():
    """Held-out constraint violations among accepted patches (RQ1) and physically correct resolve rate."""
    gt = patch_groups()
    keys = sorted(gt)
    runs = heldout_runs()
    ho = {k: heldout(*k, runs=runs) for k in keys}
    ran = [k for k in keys if ho[k] is not None]
    bugs = len({n for n, _ in ran})
    if not ran:
        return table("rq1", "Held-out constraint violations among accepted patches.",
                     ["Condition", "Accepted", "Violate held-out", "Physically correct"],
                     [pending("held-out constraints run on the 75 patches")])
    rs = gate_rows("full-issue")
    st = jsonl(ROOT / "results/full-issue_patches.jsonl")
    c1lat = repo_tests.latest()
    cond = {
        "C1": lambda n, s: (repo_tests.verdict(n, s, c1lat) or {}).get("accept"),
        "C2": c2, "C3": lambda n, s: c3(n, s, rs, st),
        "C4": lambda n, s: c3(n, s, rs, st) and c2(n, s),
        "Hidden tests": lambda n, s: gt[(n, s)] == "pass",
    }
    rows = []
    for cname, acc in cond.items():
        a = [k for k in ran if acc(*k)]
        bad = sum(ho[k] is False for k in a)
        good = sum(ho[k] is True for k in a)
        rows.append([cname, len(a), frac(bad, len(a)), frac(good, len(ran))])
    return table("rq1", f"Held-out constraints on the patches ({len(ran)} patches of {bugs} bugs with "
                 "constraints). Physically correct: accepted and satisfies the held-out constraints, "
                 "over all patches run.", ["Condition", "Accepted", "Violate held-out", "Physically correct"], rows)


def heldout_bugs():
    """Held-out constraints at each bug's own commits."""
    res = heldout_runs()
    oc = Counter()
    for inv in {inv for inv, _ in res}:
        pre, post = res.get((inv, "pre")), res.get((inv, "post"))
        if pre and post:
            oc[outcome(pre["status"], post["status"])] += 1
    if not sum(oc.values()):
        return table("heldout", "Author's held-out constraints at each bug's own commits.",
                     ["Outcome", "Constraints"], [pending("held-out constraints", 2)])
    rows = [[k, oc[k]] for k in ("detects", "detects?", "vacuous", "false alarm", "broken") if oc[k]]
    return table("heldout", "Author's held-out constraints at each bug's own commits.",
                 ["Outcome", "Constraints"], rows + ["MIDRULE", ["Total", sum(oc.values())]])


# ---------------------------------------------------------------- cost (RQ3)
def costs():
    def tokens(paths, key="usage"):
        tot = 0
        for p in paths:
            u = json.loads(p.read_text()).get(key) or {}
            tot += (u.get("input_tokens") or 0) + (u.get("output_tokens") or 0)
        return tot

    rows = []
    for run, name in MODES:
        c = meta_costs(run)
        rows.append([f"Propose, {name.lower()}", f"{sum(c):.2f}", f"{sum(c) / max(len(c), 1):.2f}", ""])
    for run, name in MODES[:2]:
        c = meta_costs(run, "controls")
        if c:
            rows.append([f"Controls, {name.lower()}", f"{sum(c):.2f}", f"{sum(c) / len(c):.2f}", ""])
    rev = sorted((ROOT / "generated/full-issue").glob("i*.review.json"))
    rows.append(["Codex review, issue", "--", "--", f"{tokens(rev) / max(len(rev), 1) / 1e3:.0f}k"])
    pr = sorted(PATCH_DIR.glob("i*_p*.review.json"))
    c2c = [float(json.loads(p.read_text()).get("cost_usd") or 0) for p in pr]
    pp = sorted(PATCH_DIR.glob("i*_p*.physics.json"))
    if pp:
        c5c = [float(json.loads(p.read_text()).get("cost_usd") or 0) for p in pp]
        rows.append(["C5 physics review (patch)", f"{sum(c5c):.2f}", f"{sum(c5c) / len(c5c):.2f}", ""])
    rows.append(["C2 review (patch)", f"{sum(c2c):.2f}", f"{sum(c2c) / max(len(c2c), 1):.2f}", ""])
    gen = [p for p in PATCH_DIR.glob("i*_p?.json")]
    rows.append(["Codex patch (patch)", "--", "--", f"{tokens(gen) / max(len(gen), 1) / 1e3:.0f}k"])
    return table("cost", "Cost per step. Unit: one bug, or one patch where marked. USD is Claude Code's "
                 "list-price figure; Codex reports tokens only (input, including cached, plus output).",
                 ["Step", "USD", "USD/unit", "Tokens/unit"], rows)


def main():
    print("\n".join([detection(), gates(), step3(), labels(), human_gate(), patches(), costs()]))


if __name__ == "__main__":
    main()
