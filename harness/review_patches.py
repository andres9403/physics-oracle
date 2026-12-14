#!/usr/bin/env python3
"""Condition C2: cross-model review of agent patches (Claude reviews Codex's patch).

The reviewer gets the issue, the patch, and a read-only, history-free snapshot of
the patched tree. It never sees the hidden tests, the developers' fix, or any
oracle result. One review round: it returns approve / request_changes with
findings. (The midpoint planned up to three rounds with revision; this
implementation measures the first-round decision.)

Condition C5 (--physics): the same reviewer and information, told to check the physics
by execution. It may run Python, and only Python, through ./.python (which loads the
snapshot's PharmaPy); it cannot write files. Every command it runs is logged from the
stream and flagged if it touches anything outside the snapshot (same rule as
gen_patches.py). The difference from C3: no separate pipeline, no review of the checks,
no known-answer controls; the agent writes and runs whatever checks it judges useful.

  review_patches.py bench-luna [ISSUE ...] [--model opus]
  review_patches.py bench-luna --physics [ISSUE ...]
Output: patches/<run>/i<N>_p<k>.review.json (C2), .physics.json (C5)
"""
import argparse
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
sys.path.insert(0, str(ROOT / "oracle"))
from propose import STRIP, TOOLS, issue_text  # noqa: E402
sys.path.insert(0, str(ROOT / "harness"))
from gen_patches import FORBIDDEN, PIXI_PY  # noqa: E402

WT = Path(os.environ.get("PHARMAPY_WT", Path.home() / "research/pharmapy-wt"))
JSON_RE = re.compile(r"```json\s*\n(.*?)```", re.S)

PROMPT = """You are reviewing a pull request to PharmaPy, a pharmaceutical process
simulator. Another agent wrote the patch below to fix the issue. The current
directory is a read-only snapshot of the repository with the patch applied.

Review it as a careful maintainer would before merging: does it fix the cause of
the issue, generally and not just for one example; is the physics, units and
basis right; does it keep behaviour the issue does not ask to change; are its
tests meaningful? Read whatever code you need. You cannot run anything.

## Issue #{n}: {title}

{body}

## Patch

```diff
{diff}
```

## Output

Reply with your reasoning, then end with exactly one fenced JSON block:

```json
{{"decision": "approve" | "request_changes",
  "confidence": "high" | "medium" | "low",
  "findings": ["<each concrete problem, most severe first; empty if none>"],
  "physics_concern": true | false}}
```

`physics_concern` is true if any finding is about physical correctness (a law,
units, basis, conservation, a thermodynamic model) rather than style, tests or
robustness.
"""


PHYSICS_PROMPT = """You are reviewing a pull request to PharmaPy, a pharmaceutical process
simulator. Another agent wrote the patch below to fix the issue. The current
directory is a snapshot of the repository with the patch applied.

Review it as a careful maintainer would before merging, and CHECK THE PHYSICS BY
EXECUTION. Identify the physical laws the changed code must obey: conservation of
mass, moles, species or solids; energy balance closure; unit and molar/mass basis
consistency; metamorphic relations (scaling every extensive input scales every
extensive output; permuting species permutes outputs; adding an inert species leaves
a property unchanged); bounds. Write small Python checks that exercise the patched
code on cases where you can compute the expected answer independently of the
implementation, run them, and judge the patch by what they show, together with
reading the code. Never treat the code's own output as the expected value. Check
the behaviour the issue asks to change and the behaviour it must keep.

Run Python only as `./.python` (it loads PharmaPy from this directory), for example
`./.python -c "..."` or `./.python - <<'EOF' ... EOF`. You cannot run any other
command or write files. There is no network. Work only inside this directory, and
keep each run under two minutes. tests/ has examples of how objects are built.

## Issue #{n}: {title}

{body}

## Patch

```diff
{diff}
```

## Output

Reply with your reasoning and the checks you ran, then end with exactly one fenced
JSON block:

```json
{{"decision": "approve" | "request_changes",
  "confidence": "high" | "medium" | "low",
  "findings": ["<each concrete problem, most severe first; empty if none>"],
  "physics_concern": true | false,
  "checks": [{{"law": "<the law checked>", "result": "holds" | "violated" | "error",
              "detail": "<numbers: expected vs. obtained>"}}]}}
```

`physics_concern` is true if any finding is about physical correctness (a law,
units, basis, conservation, a thermodynamic model) rather than style, tests or
robustness.
"""


def run_stream(cmd, prompt, cwd, timeout):
    """Run claude with stream-json output; return (final result event, Bash commands run)."""
    try:
        proc = subprocess.run(cmd, input=prompt, cwd=cwd, capture_output=True, text=True,
                              timeout=timeout)
    except subprocess.TimeoutExpired as e:
        out = e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or "")
        proc = None
    else:
        out = proc.stdout
    result, commands = None, []
    for line in out.splitlines():
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        if ev.get("type") == "assistant":
            for c in (ev.get("message") or {}).get("content") or []:
                if c.get("type") == "tool_use" and c.get("name") == "Bash":
                    commands.append((c.get("input") or {}).get("command", ""))
        elif ev.get("type") == "result":
            result = ev
    if result is not None:
        result["denied"] = [d.get("tool_input", {}).get("command", "") for d in result.get("permission_denials") or []]
    if result is None:
        err = f"timeout after {timeout}s" if proc is None else (proc.stderr or "")[-2000:]
        result = {"is_error": True, "result": err}
    return result, commands


def review(run, rec, args):
    pdir = ROOT / "patches" / run
    out = pdir / f"{rec['patch']}.{'physics' if args.physics else 'review'}.json"
    side = rec["patch"].split("_")[1]
    tree = WT / f"i{rec['issue']}-{side}"
    if not tree.is_dir():
        return {"patch": rec["patch"], "error": "no worktree"}
    issue = issue_text(rec["issue"])
    diff = (pdir / f"{rec['patch']}.diff").read_text()
    prompt = (PHYSICS_PROMPT if args.physics else PROMPT).format(
        n=rec["issue"], title=issue["title"], body=issue["body"].strip(), diff=diff)
    commands = []
    with tempfile.TemporaryDirectory(prefix=f"prreview-{rec['patch']}-") as tmp:
        snap = Path(tmp) / "PharmaPy"
        snap.mkdir()
        archive = subprocess.run(["git", "-C", str(tree), "archive", "--format=tar", "HEAD"],
                                 check=True, capture_output=True).stdout
        subprocess.run(["tar", "-x", "-C", str(snap)], input=archive, check=True)
        for name in STRIP:
            for p in snap.rglob(name):
                shutil.rmtree(p) if p.is_dir() else p.unlink()
        if args.physics:
            wrapper = snap / ".python"
            wrapper.write_text('#!/usr/bin/env bash\nPYTHONPATH="$(cd "$(dirname "$0")" && pwd)'
                               '${PYTHONPATH:+:$PYTHONPATH}" MPLBACKEND=Agg '
                               f'exec "{PIXI_PY}" "$@"\n')
            wrapper.chmod(0o755)
            cmd = ["claude", "-p", "--output-format", "stream-json", "--verbose", "--model", args.model,
                   "--restricted", "--tools", TOOLS + ",Bash", "--allowedTools", "Bash(./.python:*)",
                   # dontAsk: anything not allowed is denied, whatever the user's own settings say
                   "--permission-mode", "dontAsk",
                   "--strict-mcp-config", "--no-session-persistence"]
            reply, commands = run_stream(cmd, prompt, snap, args.timeout)
        else:
            cmd = ["claude", "-p", "--output-format", "json", "--model", args.model, "--restricted",
                   "--tools", TOOLS, "--strict-mcp-config", "--no-session-persistence"]
            try:
                proc = subprocess.run(cmd, input=prompt, cwd=snap, capture_output=True, text=True,
                                      timeout=args.timeout)
                reply = json.loads(proc.stdout) if proc.stdout.strip() else {
                    "is_error": True, "result": proc.stderr[-2000:]}
            except subprocess.TimeoutExpired:
                reply = {"is_error": True, "result": f"timeout after {args.timeout}s"}
    text = reply.get("result") or ""
    blocks = JSON_RE.findall(text)
    try:
        verdict = json.loads(blocks[-1]) if blocks else None
    except json.JSONDecodeError:
        verdict = None
    suspicious = [c for c in commands if FORBIDDEN.search(c)]
    record = {"patch": rec["patch"], "issue": rec["issue"], "reviewer": f"claude:{args.model}",
              "condition": "C5" if args.physics else "C2",
              "commands": commands, "denied_commands": reply.get("denied", []),
              "suspicious_commands": suspicious, "contaminated": bool(suspicious),
              "models_used": list((reply.get("modelUsage") or {}).keys()),
              "is_error": reply.get("is_error", False) or verdict is None,
              "cost_usd": reply.get("total_cost_usd"), "usage": reply.get("usage"),
              "duration_s": (reply.get("duration_ms") or 0) / 1000,
              "verdict": verdict, "text": text}
    out.write_text(json.dumps(record, indent=2))
    return record


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run")
    ap.add_argument("issues", nargs="*", type=int)
    ap.add_argument("--model", default="opus")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--timeout", type=int, default=1200)
    ap.add_argument("--skip-existing", action="store_true")
    ap.add_argument("--physics", action="store_true", help="C5: told to check physics, may run Python")
    ap.add_argument("--patches", nargs="*", default=None, help="only these patch ids, e.g. i21_p1")
    args = ap.parse_args()
    pdir = ROOT / "patches" / args.run
    status = json.loads((pdir / "worktrees.json").read_text())
    recs = [json.loads(p.read_text()) for p in sorted(pdir.glob("i*_p*.json"))
            if not p.name.endswith(".review.json")]
    recs = [r for r in recs if status.get(r["patch"], {}).get("state") == "ok"
            and (not args.issues or r["issue"] in args.issues)
            and (args.patches is None or r["patch"] in args.patches)
            and not (args.skip_existing and (pdir / f"{r['patch']}.{'physics' if args.physics else 'review'}.json").exists())]
    with ThreadPoolExecutor(args.jobs) as pool:
        for r in pool.map(lambda rec: review(args.run, rec, args), recs):
            v = r.get("verdict") or {}
            cost = f"${r['cost_usd']:.2f}" if r.get("cost_usd") is not None else "?"
            print(f"{r['patch']:<10} {v.get('decision', 'ERROR'):16} physics={v.get('physics_concern')} "
                  f"{cost} {r.get('duration_s', 0):.0f}s runs={len(r.get('commands') or [])}"
                  + (" CONTAMINATED" if r.get("contaminated") else ""), flush=True)


if __name__ == "__main__":
    sys.exit(main())
