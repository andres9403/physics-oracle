#!/usr/bin/env python3
"""Mine single-issue fix merges from PharmaPy into benchmark/instances.csv.

For every merge whose branch is ``fix/issue-N-<slug>`` (since the agent
workflow started on 2026-07-02), record the pre/post commits, diff stats,
issue/PR metadata from the gh dumps, and a *draft* classification that the
author must check by hand (plan Phase A).

Usage: python3 mine_fixes.py [--repo ~/research/PharmaPy]
"""
import argparse
import csv
import json
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
SINCE = "2026-07-02"
REVIEW_COLS = ["confirmed_physics", "selected", "category", "invariant_kind",
               "function_level", "family", "notes"]
BRANCH_RE = re.compile(r"Merge pull request #(\d+) from ([^/\s]+)/(fix/issue-(\d+)-(\S+))")

# Provisional classification from plan.md Section 2.2, keyed by issue number.
PLAN_CATEGORY = {
    **dict.fromkeys([29, 47, 156, 81, 21, 50], "conservation"),
    **dict.fromkeys([25, 68, 87, 69, 24, 80], "energy_balance"),
    **dict.fromkeys([18, 22, 48, 58, 46], "basis"),
    **dict.fromkeys([20, 74], "units"),
    **dict.fromkeys([101, 177, 51, 52, 269, 30], "shape_indexing_normalization"),
    **dict.fromkeys([59, 72, 31, 26], "thermo_model"),
    **dict.fromkeys([11, 19, 23, 49, 53, 55, 56, 57, 61, 70, 71, 76, 78, 82,
                     83, 109, 134, 160, 238, 252, 284, 312, 327, 387], "not_physics"),
}

INVARIANT_TYPE = {
    "conservation": "balance_closure",
    "energy_balance": "balance_closure",
    "basis": "dimensional",
    "units": "dimensional",
    "shape_indexing_normalization": "metamorphic/bounds",
    "thermo_model": "metamorphic/analytical",
    "not_physics": "",
}

# Keyword fallback for anything the plan table doesn't cover.
KEYWORDS = [
    ("energy_balance", r"energy|enthalp|heat|latent|temperature|adiabatic"),
    ("conservation", r"conserv|balance|mass[- ]rate|moles|amount|inventory"),
    ("basis", r"basis|molar|mass[- ]frac|density"),
    ("units", r"unit"),
    ("shape_indexing_normalization", r"shape|axis|index|normaliz"),
    ("thermo_model", r"gamma|activity|underwood|equilibr|jacobian|kinetic"),
]

# Section 1.1 motivating bugs: search hints over issue title + branch slug.
SECTION_1_1 = {
    "drying_latent_heat_pairing": r"(drying|dry).*(latent|vapor|volatile|subcritical)|(latent|vapor).*(drying|shape)",
    "moments_truncation": r"moment|solid[- ]phase",
    "psd_solid_mass": r"distribution|psd|solid[- ]mass|normaliz",
}


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], check=True,
                          capture_output=True, text=True).stdout


def load_json(name):
    path = HERE / name
    return json.loads(path.read_text()) if path.exists() else []


def is_test_path(p):
    return p.startswith(("tests/", "test/")) or "/tests/" in p or Path(p).name.startswith("test_")


def is_src_path(p):
    return p.endswith(".py") and p.startswith("PharmaPy/") and not is_test_path(p)


def diff_stats(repo, pre, post):
    rows = []
    for line in git(repo, "diff", "--numstat", pre, post).splitlines():
        add, rem, path = line.split("\t", 2)
        rows.append((int(add) if add != "-" else 0, int(rem) if rem != "-" else 0, path))
    src = [r for r in rows if is_src_path(r[2])]
    tests = [r for r in rows if is_test_path(r[2])]
    return {
        "files_changed": len(rows),
        "src_files": len(src),
        "src_added": sum(r[0] for r in src),
        "src_removed": sum(r[1] for r in src),
        "test_files": len(tests),
        "test_added": sum(r[0] for r in tests),
        "src_paths": ";".join(r[2] for r in src),
        "modules": ";".join(sorted({r[2].split("/")[1].removesuffix(".py") for r in src})),
    }


def uses_integrator(repo, commit, src_paths):
    """Heuristic: a changed source file imports or calls Assimulo."""
    for p in filter(None, src_paths.split(";")):
        try:
            text = git(repo, "show", f"{commit}:{p}")
        except subprocess.CalledProcessError:
            continue
        if re.search(r"assimulo|CVode|IDA\(|Explicit_Problem|Implicit_Problem", text):
            return "yes"
    return "no"


def classify(issue, text):
    if issue in PLAN_CATEGORY:
        return PLAN_CATEGORY[issue], "plan"
    for cat, pat in KEYWORDS:
        if re.search(pat, text, re.I):
            return cat, "keyword"
    return "not_physics", "keyword"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=str(Path.home() / "research/PharmaPy"))
    ap.add_argument("--out", default=str(HERE / "instances.csv"))
    args = ap.parse_args()
    repo = Path(args.repo)

    # Hand-reviewed verdicts live in classification.csv so re-mining never overwrites them.
    reviewed = {}
    if (HERE / "classification.csv").exists():
        reviewed = {int(r["issue"]): r for r in csv.DictReader(open(HERE / "classification.csv"))}
    issues = {i["number"]: i for i in load_json("all_issues.json")}
    prs = {p["number"]: p for p in load_json("merged_prs.json")}
    first_parent = set(git(repo, "log", "--merges", "--first-parent", "master",
                           f"--since={SINCE}T00:00:00", "--format=%H").split())

    # A bare date means that date at the current time of day; pin it to midnight.
    log = git(repo, "log", "--merges", f"--since={SINCE}T00:00:00", "--format=%H\t%P\t%cI\t%s")
    rows = []
    for line in log.splitlines():
        sha, parents, date, subject = line.split("\t", 3)
        m = BRANCH_RE.search(subject)
        if not m:
            continue
        pr_num, owner, branch, issue_num, slug = int(m[1]), m[2], m[3], int(m[4]), m[5]
        pre = parents.split()[0]
        stats = diff_stats(repo, pre, sha)
        issue = issues.get(issue_num, {})
        pr = prs.get(pr_num, {})
        reviews = pr.get("reviews") or []
        title = issue.get("title", "")
        text = f"{slug.replace('-', ' ')} {title}"
        category, source = classify(issue_num, text)
        hints = [k for k, pat in SECTION_1_1.items() if re.search(pat, text, re.I)]
        rows.append({
            "issue": issue_num,
            "pr": pr_num,
            "branch": branch,
            "owner": owner,
            "merge": sha[:10],
            "pre": pre[:10],
            "merged_at": date[:10],
            "on_master": "yes" if sha in first_parent else "no (stacked)",
            "issue_title": title,
            "pr_title": pr.get("title", ""),
            "severity": (re.match(r"(\w+):", title) or [None, ""])[1],
            **stats,
            "single_module": "yes" if len(stats["modules"].split(";")) == 1 and stats["modules"] else "no",
            "reviews": len(reviews),
            "changes_requested": sum(r.get("state") == "CHANGES_REQUESTED" for r in reviews),
            "closes_issue": "yes" if pr.get("closingIssuesReferences") else "no",
            "draft_category": category,
            "category_source": source,
            "draft_invariant_type": INVARIANT_TYPE[category],
            "needs_integrator": uses_integrator(repo, sha, stats["src_paths"]),
            "section_1_1_hint": ";".join(hints),
            # Reviewed columns, merged from classification.csv below.
            **dict.fromkeys(REVIEW_COLS, ""),
        })
        if issue_num in reviewed:
            rows[-1].update({k: reviewed[issue_num].get(k, "") for k in REVIEW_COLS})
        elif stats["src_files"] == 0:
            rows[-1]["notes"] = "test-only PR; source fix landed elsewhere"

    rows.sort(key=lambda r: r["issue"])
    with open(args.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    by_cat = {}
    for r in rows:
        by_cat[r["draft_category"]] = by_cat.get(r["draft_category"], 0) + 1
    print(f"{len(rows)} fix/issue merges -> {args.out}")
    print(f"  on master first-parent: {sum(r['on_master'] == 'yes' for r in rows)}")
    print(f"  single source module:   {sum(r['single_module'] == 'yes' for r in rows)}")
    print(f"  needs integrator:       {sum(r['needs_integrator'] == 'yes' for r in rows)}")
    for cat, n in sorted(by_cat.items(), key=lambda kv: -kv[1]):
        print(f"  {cat:30s} {n}")


if __name__ == "__main__":
    main()
