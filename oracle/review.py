#!/usr/bin/env python3
"""Pipeline step 2: a second model family reviews proposed invariants.

Codex reviews each issue's candidates (one call per issue) against a rubric,
without seeing execution results, inside a read-only snapshot of the pre-fix
tree. Output: generated/<run>/i<N>.review.json (verdicts, LaTeX equation,
assumptions, suggested reference) plus an audit of the commands it ran.

  review.py <run_id> [ISSUE ...]
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "oracle"))
from propose import context_section, instances, snapshot  # noqa: E402

# Paths a reviewer must not touch: other worktrees, the full clone, this repo's results.
FORBIDDEN = re.compile(r"pharmapy-wt|research/PharmaPy\b|physics-oracle|\.\./")


def codex_model():
    """The top-level `model = "..."` in ~/.codex/config.toml, if any."""
    try:
        text = (Path.home() / ".codex/config.toml").read_text()
    except OSError:
        return "default"
    m = re.search(r'^model\s*=\s*"([^"]+)"', text, re.M)
    return m[1] if m else "default"


def review(run, n, row, model, timeout):
    gen = ROOT / "generated" / run
    meta = json.loads((gen / f"i{n}.meta.json").read_text())
    files = sorted(gen.glob(f"i{n}_c*.py"))
    cands = "\n\n".join(f"### {f.name}\n```python\n{f.read_text()}\n```" for f in files)
    section = context_section(n, meta["mode"], reviewer=True)
    prompt = (ROOT / "oracle/review_prompt.md").read_text().format(
        issue_section=section, candidates=cands,
        files="\n".join(f"- {p}" for p in row["src_paths"].split(";") if p))

    with tempfile.TemporaryDirectory(prefix=f"review-i{n}-") as tmp:
        snap = Path(tmp) / "PharmaPy"
        snap.mkdir()
        snapshot(row["pre"], snap)
        out = Path(tmp) / "out.json"
        cmd = ["codex", "exec", "-s", "read-only", "-C", str(snap), "--skip-git-repo-check",
               "--ephemeral", "--output-schema", str(ROOT / "oracle/review_schema.json"),
               "-o", str(out), "--json", prompt]
        if model:
            cmd[2:2] = ["-m", model]
        try:
            proc = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True,
                                  text=True, timeout=timeout)
            events = [json.loads(l) for l in proc.stdout.splitlines() if l.strip().startswith("{")]
            result = json.loads(out.read_text()) if out.exists() else {"candidates": []}
            error = None if out.exists() else proc.stderr[-2000:]
        except subprocess.TimeoutExpired:
            events, result, error = [], {"candidates": []}, f"timeout after {timeout}s"

    commands = [e["item"]["command"] for e in events
                if e.get("type") == "item.completed" and e["item"].get("type") == "command_execution"]
    usage = [e["usage"] for e in events if e.get("type") == "turn.completed"]
    record = {
        "issue": n, "run": run, "reviewer": f"codex:{model or codex_model()}",
        "error": error, "usage": usage[-1] if usage else None,
        "commands": commands, "suspicious_commands": [c for c in commands if FORBIDDEN.search(c)],
        **result,
    }
    (gen / f"i{n}.review.json").write_text(json.dumps(record, indent=2))
    return record


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run")
    ap.add_argument("issues", nargs="*", type=int)
    ap.add_argument("--model", default=None, help="Codex model (default: ~/.codex/config.toml)")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--timeout", type=int, default=1200)
    args = ap.parse_args()

    gen = ROOT / "generated" / args.run
    issues = args.issues or sorted(int(p.name[1:].split(".")[0]) for p in gen.glob("i*.meta.json"))
    rows = instances()
    with ThreadPoolExecutor(args.jobs) as pool:
        for r in pool.map(lambda n: review(args.run, n, rows[n], args.model, args.timeout), issues):
            verdicts = ", ".join(f"{c['file'].split('_')[1].removesuffix('.py')}={c['verdict']}"
                                 for c in r["candidates"])
            flag = f"  SUSPICIOUS: {r['suspicious_commands']}" if r["suspicious_commands"] else ""
            err = f"  ERROR: {r['error'][:200]}" if r["error"] else ""
            tok = (r["usage"] or {}).get("output_tokens", "?")
            print(f"#{r['issue']:<4} {verdicts}  out_tokens={tok}{flag}{err}", flush=True)


if __name__ == "__main__":
    main()
