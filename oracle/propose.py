#!/usr/bin/env python3
"""Pipeline step 1: an LLM proposes executable physics invariants.

For each benchmark issue the proposer sees only what an oracle could see while
the fix is under review: the issue text, the files the change touches, and a
snapshot of the pre-fix code (no git history, no fix diff, no post-fix code).
Claude Code runs headless and read-only inside that snapshot; candidates are
written to generated/<run>/i<N>_c<k>.py with a metadata file per issue.

  propose.py 50 18                  # propose K=3 candidates per issue
  propose.py --selected --run       # all selected instances, then run pre/post
  propose.py 50 --no-issue          # released-code mode (RQ5): no issue text
  propose.py 50 --patch             # reviewer mode: the patch under review, no issue text

Modes (what the proposer sees besides the pre-fix snapshot and touched files):
  issue      the issue title and body
  no_issue   nothing else
  patch      the source-only diff of the change (benchmark/diffs/i<N>.diff, its
             header with the issue title stripped); never the PR's tests
"""
import argparse
import ast
import csv
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = Path(os.environ.get("PHARMAPY_REPO", Path.home() / "research/PharmaPy"))
GH_REPO = "PharmaPy-org/PharmaPy"
TOOLS = "Read,Grep,Glob"
# Agent instructions in the target repo describe its own PR workflow; keep them out.
STRIP = ["CLAUDE.md", "AGENTS.md", ".claude", ".codex"]
BLOCK_RE = re.compile(r"```python\s*\n(.*?)```", re.S)


def instances():
    return {int(r["issue"]): r for r in csv.DictReader(open(ROOT / "benchmark/instances.csv"))}


def issue_text(n):
    cache = ROOT / f"benchmark/issues/i{n}.json"
    if not cache.exists():
        cache.parent.mkdir(exist_ok=True)
        out = subprocess.run(["gh", "issue", "view", str(n), "-R", GH_REPO, "--json", "title,body"],
                             check=True, capture_output=True, text=True).stdout
        cache.write_text(out)
    return json.loads(cache.read_text())


def snapshot(rev, dest):
    """Export the tree at rev without .git, so history (and the fix) is unreachable."""
    archive = subprocess.run(["git", "-C", str(REPO), "archive", "--format=tar", rev],
                             check=True, capture_output=True).stdout
    subprocess.run(["tar", "-x", "-C", str(dest)], input=archive, check=True)
    for name in STRIP:
        for p in dest.rglob(name):
            shutil.rmtree(p) if p.is_dir() else p.unlink()


def patch_text(n):
    """Source-only fix diff, without the header lines that name the issue and PR."""
    lines = (ROOT / f"benchmark/diffs/i{n}.diff").read_text().splitlines()
    start = next((i for i, l in enumerate(lines) if l.startswith("diff --git")), len(lines))
    if not lines[start:]:
        raise SystemExit(f"benchmark/diffs/i{n}.diff has no source diff")
    return "\n".join(lines[start:])


def context_section(n, mode, reviewer=False):
    """The information section of the prompt for one issue in one mode."""
    if mode == "issue":
        issue = issue_text(n)
        return f"## Issue #{n}: {issue['title']}\n\n{issue['body'].strip()}"
    if mode == "no_issue":
        return ("## Mode\n\nThe candidates were proposed without an issue report." if reviewer else
                "## Mode\n\nNo issue report is available; look for physics violations in the touched files.")
    if mode == "patch":
        lead = ("The candidates were proposed from the patch under review below, without an "
                "issue report. The snapshot holds the code before the patch." if reviewer else
                "No issue report is available. The patch below is the change under review; the "
                "snapshot in the working directory holds the code *before* it is applied. The patch "
                "may be wrong or incomplete: use it to find the code path and the physical property "
                "at stake, but derive every expected value from physics, never from the patched "
                "code, and write invariants that correct code must satisfy whether or not this "
                "patch is the right fix.")
        return f"## Patch under review (no issue report)\n\n{lead}\n\n```diff\n{patch_text(n)}\n```"
    raise ValueError(mode)


def build_prompt(row, k, mode):
    section = context_section(int(row["issue"]), mode)
    files = "\n".join(f"- {p}" for p in row["src_paths"].split(";") if p)
    return (ROOT / "oracle/prompt.md").read_text().format(
        issue_section=section, files=files, k=k)


def validate(src):
    """Return None if src parses and defines the interface, else the problem."""
    try:
        tree = ast.parse(src)
    except SyntaxError as e:
        return f"syntax error: {e}"
    names = {t.id for n in tree.body if isinstance(n, ast.Assign) for t in n.targets if isinstance(t, ast.Name)}
    names |= {n.name for n in tree.body if isinstance(n, ast.FunctionDef)}
    missing = {"residual", "TOLERANCE"} - names
    return f"missing {sorted(missing)}" if missing else None


def propose(row, args, out_dir):
    n = int(row["issue"])
    prompt = build_prompt(row, args.k, args.mode)
    with tempfile.TemporaryDirectory(prefix=f"oracle-i{n}-") as tmp:
        snap = Path(tmp) / "PharmaPy"
        snap.mkdir()
        snapshot(row["pre"], snap)
        cmd = ["claude", "-p", "--output-format", "json", "--model", args.model,
               "--restricted", "--tools", TOOLS, "--strict-mcp-config", "--no-session-persistence"]
        if args.effort:
            cmd += ["--effort", args.effort]
        try:
            proc = subprocess.run(cmd, input=prompt, cwd=snap, capture_output=True,
                                  text=True, timeout=args.timeout)
            reply = json.loads(proc.stdout) if proc.stdout.strip() else {
                "is_error": True, "result": proc.stderr[-2000:]}
        except subprocess.TimeoutExpired:
            reply = {"is_error": True, "result": f"timeout after {args.timeout}s"}

    text = reply.get("result") or ""
    candidates = []
    for k, src in enumerate(BLOCK_RE.findall(text)[:args.k], start=1):
        name = f"i{n}_c{k}.py"
        header = f"# generated by oracle/propose.py run={out_dir.name} model={args.model}\n"
        (out_dir / name).write_text(header + src)
        candidates.append({"file": name, "invalid": validate(src)})

    meta = {
        "issue": n, "run": out_dir.name, "model": args.model,
        "models_used": list((reply.get("modelUsage") or {}).keys()),
        "mode": args.mode,
        "pre": row["pre"], "k_requested": args.k, "candidates": candidates,
        "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest()[:12],
        "is_error": reply.get("is_error", False),
        "cost_usd": reply.get("total_cost_usd"), "usage": reply.get("usage"),
        "duration_s": (reply.get("duration_ms") or 0) / 1000, "num_turns": reply.get("num_turns"),
    }
    (out_dir / f"i{n}.meta.json").write_text(json.dumps(meta, indent=2))
    (out_dir / f"i{n}.reply.md").write_text(text)
    return meta


def run_candidates(out_dir, issues):
    missing = [str(n) for n in issues if not (Path.home() / f"research/pharmapy-wt/i{n}-pre").is_dir()]
    if missing:
        subprocess.run(["bash", str(ROOT / "harness/make_worktrees.sh"), *missing], check=True)
    files = sorted(str(p) for p in out_dir.glob("i*_c*.py"))
    env = {**os.environ, "PHARMAPY_LOG": str(ROOT / f"results/{out_dir.name}.jsonl")}
    subprocess.run([sys.executable, str(ROOT / "harness/run_invariant.py"), *files], env=env)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("issues", nargs="*", type=int)
    ap.add_argument("--selected", action="store_true")
    ap.add_argument("--k", type=int, default=3)
    ap.add_argument("--model", default="opus")
    ap.add_argument("--effort", default=None)
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--no-issue", action="store_true")
    mode.add_argument("--patch", action="store_true", help="show the fix diff, not the issue")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--timeout", type=int, default=1200)
    ap.add_argument("--run-id", default=None)
    ap.add_argument("--run", action="store_true", help="execute candidates on pre/post afterwards")
    args = ap.parse_args()
    args.mode = "patch" if args.patch else "no_issue" if args.no_issue else "issue"

    rows = instances()
    issues = args.issues or ([n for n, r in rows.items() if r["selected"].strip().lower() == "yes"]
                             if args.selected else [])
    if not issues:
        ap.error("give issue numbers or --selected")
    run_id = args.run_id or (dt.datetime.now().strftime("%Y%m%d-%H%M") + f"-{args.model}"
                             + {"issue": "", "no_issue": "-noissue", "patch": "-patch"}[args.mode])
    out_dir = ROOT / "generated" / run_id
    out_dir.mkdir(parents=True, exist_ok=True)

    with ThreadPoolExecutor(args.jobs) as pool:
        for meta in pool.map(lambda n: propose(rows[n], args, out_dir), issues):
            ok = sum(c["invalid"] is None for c in meta["candidates"])
            cost = f"${meta['cost_usd']:.2f}" if meta["cost_usd"] is not None else "?"
            flag = " ERROR" if meta["is_error"] else ""
            print(f"#{meta['issue']:<4} {ok}/{len(meta['candidates'])} valid  {cost}  "
                  f"{meta['duration_s']:.0f}s{flag}")
    print(f"-> {out_dir}")
    if args.run:
        run_candidates(out_dir, issues)
        subprocess.run([sys.executable, str(ROOT / "oracle/summarize.py"), run_id])


if __name__ == "__main__":
    main()
