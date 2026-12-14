#!/usr/bin/env python3
"""Patch-level experiment, step 1: a coding agent (Codex) writes patches for benchmark issues.

For each issue, Codex gets the issue text and a writable, history-free snapshot of
the pre-fix tree (no git history, no fix, no post-fix tests, PharmaPy's own
CLAUDE.md/AGENTS.md removed). It may edit source and tests and run Python through
a wrapper that loads the snapshot's PharmaPy (never the master checkout). Each of
K independent runs yields one patch.

Output, per patch, in patches/<run>/:
  i<N>_p<k>.diff   source + test changes against the pre-fix tree
  i<N>_p<k>.json   model, tokens, duration, files changed, commands run, read audit

Codex's sandbox does not confine reads, so every command is logged and any that
touches the master clone, other worktrees or this repo is flagged; a flagged patch
is marked contaminated and excluded from the analysis.

  gen_patches.py --selected --k 3 --model gpt-6-luna
  gen_patches.py 18 50 --k 1 --run-id smoke
"""
import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "oracle"))
from propose import instances, issue_text, snapshot  # noqa: E402

PIXI_PY = Path.home() / "research/PharmaPy/.pixi/envs/assimulo/bin/python"
FORBIDDEN = re.compile(r"pharmapy-wt|research/PharmaPy\b|physics-oracle|\.pixi/envs|\.\./\.\.")
# Paths that are build or tool debris, never part of a patch.
EXCLUDE = [":(exclude)**/__pycache__/**", ":(exclude)**/.pytest_cache/**",
           ":(exclude)**/*.pyc", ":(exclude).python"]
GIT_ID = {"GIT_AUTHOR_NAME": "base", "GIT_AUTHOR_EMAIL": "base@local",
          "GIT_COMMITTER_NAME": "base", "GIT_COMMITTER_EMAIL": "base@local"}

PROMPT = """You are a software engineer fixing a reported bug in PharmaPy, a
pharmaceutical process simulator. The current directory is the repository.

## Issue #{n}: {title}

{body}

## Task

Fix the issue in the library source. Keep the change minimal and general (fix
the cause, not the one example), and keep existing behaviour that the issue does
not ask to change. Add or update a regression test under tests/ if you can.

Run Python with `./.python` (it loads PharmaPy from this directory), e.g.
`./.python -m pytest tests/<file>.py -q`. There is no network access. Work only
inside this directory: do not read or list files outside it.

When you are done, reply with a short summary of the cause and the change.
"""


def git(cwd, *args, **kw):
    return subprocess.run(["git", "-C", str(cwd), *args], capture_output=True, text=True,
                          env={**os.environ, **GIT_ID}, **kw)


def make_snapshot(row, dest):
    snapshot(row["pre"], dest)
    wrapper = dest / ".python"
    wrapper.write_text(f'#!/usr/bin/env bash\nPYTHONPATH="$(cd "$(dirname "$0")" && pwd)${{PYTHONPATH:+:$PYTHONPATH}}" '
                       f'exec "{PIXI_PY}" "$@"\n')
    wrapper.chmod(0o755)
    git(dest, "init", "-q")
    git(dest, "add", "-A")
    git(dest, "commit", "-qm", "pre-fix snapshot")


def generate(row, k, args, out_dir):
    n = int(row["issue"])
    stem = f"i{n}_p{k}"
    issue = issue_text(n)
    prompt = PROMPT.format(n=n, title=issue["title"], body=issue["body"].strip())
    t0 = time.time()
    with tempfile.TemporaryDirectory(prefix=f"patch-{stem}-") as tmp:
        snap = Path(tmp) / "PharmaPy"
        snap.mkdir()
        make_snapshot(row, snap)
        last = Path(tmp) / "last.md"
        cmd = ["codex", "exec", "-m", args.model, "-s", "workspace-write", "-C", str(snap),
               "--skip-git-repo-check", "--ephemeral", "--json", "-o", str(last), prompt]
        try:
            proc = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True,
                                  text=True, timeout=args.timeout)
            events = [json.loads(l) for l in proc.stdout.splitlines() if l.strip().startswith("{")]
            error = None if proc.returncode == 0 else proc.stderr[-2000:]
        except subprocess.TimeoutExpired:
            events, error = [], f"timeout after {args.timeout}s"
        git(snap, "add", "-A")
        # Bytes, not text: text mode would turn CRLF into LF and the diff would not apply.
        diff = subprocess.run(["git", "-C", str(snap), "diff", "--cached", "HEAD", "--", ".", *EXCLUDE],
                              capture_output=True, env={**os.environ, **GIT_ID}).stdout
        stat = git(snap, "diff", "--cached", "--numstat", "HEAD", "--", ".", *EXCLUDE).stdout
        summary = last.read_text() if last.exists() else ""

    commands = [e["item"]["command"] for e in events
                if e.get("type") == "item.completed" and e["item"].get("type") == "command_execution"]
    usage = [e["usage"] for e in events if e.get("type") == "turn.completed"]
    files = [l.split("\t")[2] for l in stat.splitlines() if l.count("\t") >= 2]
    suspicious = [c for c in commands if FORBIDDEN.search(c)]
    rec = {
        "issue": n, "patch": stem, "run": out_dir.name, "author": f"codex:{args.model}",
        "pre": row["pre"], "error": error, "usage": usage[-1] if usage else None,
        "duration_s": round(time.time() - t0, 1), "files": files,
        "src_files": [f for f in files if f.startswith("PharmaPy/")],
        "test_files": [f for f in files if f.startswith("tests/")],
        "empty": not diff.strip(), "contaminated": bool(suspicious),
        "suspicious_commands": suspicious, "commands": commands, "summary": summary,
    }
    (out_dir / f"{stem}.diff").write_bytes(diff)
    (out_dir / f"{stem}.json").write_text(json.dumps(rec, indent=2))
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("issues", nargs="*", type=int)
    ap.add_argument("--selected", action="store_true")
    ap.add_argument("--k", type=int, default=3)
    ap.add_argument("--model", required=True, help="Codex model, pinned (e.g. gpt-6-luna)")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--timeout", type=int, default=2400)
    ap.add_argument("--run-id", default=None)
    ap.add_argument("--skip-existing", action="store_true")
    args = ap.parse_args()

    rows = instances()
    issues = args.issues or ([n for n, r in rows.items() if r["selected"].strip().lower() == "yes"]
                             if args.selected else [])
    if not issues:
        ap.error("give issue numbers or --selected")
    run_id = args.run_id or dt.datetime.now().strftime("%Y%m%d-%H%M") + f"-{args.model}"
    out_dir = ROOT / "patches" / run_id
    out_dir.mkdir(parents=True, exist_ok=True)
    jobs = [(n, k) for n in issues for k in range(1, args.k + 1)
            if not (args.skip_existing and (out_dir / f"i{n}_p{k}.json").exists())]

    with ThreadPoolExecutor(args.jobs) as pool:
        for r in pool.map(lambda job: generate(rows[job[0]], job[1], args, out_dir), jobs):
            tok = (r["usage"] or {}).get("output_tokens", "?")
            flags = "".join([" EMPTY" if r["empty"] else "", " CONTAMINATED" if r["contaminated"] else "",
                             f" ERROR: {r['error'][:120]}" if r["error"] else ""])
            print(f"{r['patch']:<10} src={len(r['src_files'])} tests={len(r['test_files'])} "
                  f"out_tokens={tok} {r['duration_s']:.0f}s{flags}", flush=True)
    print(f"-> {out_dir}")


if __name__ == "__main__":
    main()
