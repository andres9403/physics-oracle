#!/usr/bin/env python3
"""Translate the author's written held-out constraint into code, then smoke-test it.

The author writes the physics as text (invariants/specs/i<N>.md, from
specs/_template.md) and commits it. Claude Code then translates it, headless and
read-only, inside a snapshot of the PRE-fix code: no git history, no fix diff, no
post-fix code, no issue text, no results. The only generated candidates it sees are
those the spec names under "Based on" (the author critiqued them first). It writes:

  invariants/i<N>.py                  the held-out constraint (author reviews, then commits)
  invariants/controls/i<N>_control.py a known-answer control (same check, defect cannot matter)
  invariants/specs/i<N>.example.md    reviewer notes: spec-to-code map, worked example by
                                      hand, then the actual numbers from a run on PRE code
  invariants/specs/i<N>.translate.json  model, cost, spec hash and commit
  invariants/specs/i<N>.questions.md  instead of code, if the spec left a physical choice open

The check runs the control and the constraint on the pre-fix worktree only and
logs to results/translation_checks.jsonl (not residuals.jsonl). The post-fix
code is never run here: run harness/run_invariant.py after the author commits.

  translate_spec.py 21                 # translate (spec must be committed), then check
  translate_spec.py 21 --dry-run       # print the prompt only
  translate_spec.py 21 --check-only    # re-run the pre check after the author edits the code
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "oracle"))
sys.path.insert(0, str(ROOT / "harness"))
from propose import instances, snapshot, validate  # noqa: E402

SPECS = ROOT / "invariants/specs"
CONTROLS = ROOT / "invariants/controls"
CHECK_LOG = ROOT / "results/translation_checks.jsonl"
CANDIDATES = ROOT / "generated/full-issue"   # issue-mode candidates the author labels
TOOLS = "Read,Grep,Glob"
BLOCK_RE = re.compile(r"```(python|markdown|questions)\s*\n(.*?)```", re.S)


def sh(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT).stdout.strip()


def spec_status(path):
    """(last commit of the spec, uncommitted?)"""
    rel = str(path.relative_to(ROOT))
    return sh("git", "log", "-1", "--format=%h %cI", "--", rel), bool(sh("git", "status", "--porcelain", "--", rel))


def is_stub(path):
    """True for a file that is still the unfilled template (e.g. the old invariants/i50.py)."""
    return path.exists() and "raise NotImplementedError" in path.read_text()


def parse(text):
    blocks = BLOCK_RE.findall(text)
    if any(lang == "questions" for lang, _ in blocks):
        return {"questions": next(b for lang, b in blocks if lang == "questions").strip()}
    out = {}
    for lang, body in blocks:
        first = body.lstrip().splitlines()[0].strip() if body.strip() else ""
        if lang == "python" and first == "# invariant":
            out["invariant"] = body
        elif lang == "python" and first == "# control":
            out["control"] = body
        elif lang == "markdown":
            out["notes"] = body.strip()
    return out


def base_candidates(spec, n):
    """Generated candidates the spec says it starts from ("Based on: i21_c2"), as paths."""
    m = re.search(r"\*\*Based on:\*\*(.*)", spec)
    names = sorted(set(re.findall(rf"\bi{n}_c\d+\b", m.group(1)))) if m else []
    paths = [CANDIDATES / f"{x}.py" for x in names]
    missing = [str(q.relative_to(ROOT)) for q in paths if not q.exists()]
    if missing:
        sys.exit(f"Based on names a candidate that does not exist: {missing}")
    return paths


def base_section(paths):
    """Prompt text: the candidates the author critiqued. The spec wins where they differ."""
    if not paths:
        return ""
    out = ["## Candidate(s) the expert started from",
           "",
           "The expert critiqued these generated checks and wrote the specification above "
           "from them. Reuse their API calls where the specification agrees with them, but "
           "the specification is authoritative: where it changes the law, case, expected "
           "value, tolerance or code path (see its Critique section), follow the "
           "specification and drop what it replaces. List what you reused and what you "
           "changed in the notes.", ""]
    for q in paths:
        out += [f"### {q.name}", "", "```python", q.read_text().rstrip(), "```", ""]
    return "\n".join(out) + "\n"


def translate(n, args):
    row = instances()[n]
    spec_path = SPECS / f"i{n}.md"
    if not spec_path.exists():
        sys.exit(f"missing {spec_path.relative_to(ROOT)}; copy specs/_template.md and fill it in")
    commit, dirty = spec_status(spec_path)
    if (not commit or dirty) and not args.allow_uncommitted:
        sys.exit(f"commit {spec_path.relative_to(ROOT)} first (the timestamp is the protocol), "
                 "or pass --allow-uncommitted for a trial run")
    spec = spec_path.read_text()
    based_on = base_candidates(spec, n)
    prompt = (ROOT / "harness/translate_prompt.md").read_text() \
        .replace("{spec}", spec.strip()).replace("{base}", base_section(based_on)) \
        .replace("{issue}", str(n))
    if args.dry_run:
        print(prompt)
        return None

    inv_path = ROOT / f"invariants/i{n}.py"
    if inv_path.exists() and not is_stub(inv_path) and not args.force:
        sys.exit(f"{inv_path.relative_to(ROOT)} exists; pass --force to replace it")

    with tempfile.TemporaryDirectory(prefix=f"translate-i{n}-") as tmp:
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
    got = parse(text)
    spec_sha = hashlib.sha256(spec.encode()).hexdigest()[:12]
    meta = {
        "issue": n, "spec": str(spec_path.relative_to(ROOT)), "spec_sha256": spec_sha,
        "spec_commit": commit, "pre": row["pre"], "model": args.model,
        "based_on": [str(q.relative_to(ROOT)) for q in based_on],
        "models_used": list((reply.get("modelUsage") or {}).keys()),
        "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest()[:12],
        "is_error": reply.get("is_error", False), "outcome": None,
        "cost_usd": reply.get("total_cost_usd"), "usage": reply.get("usage"),
        "duration_s": (reply.get("duration_ms") or 0) / 1000, "num_turns": reply.get("num_turns"),
    }
    header = (f"# Translated from {meta['spec']} (spec sha {spec_sha}, commit {commit or 'uncommitted'})\n"
              f"# by harness/translate_spec.py, model={args.model}. Author review: PENDING\n")

    if "questions" in got:
        meta["outcome"] = "questions"
        (SPECS / f"i{n}.questions.md").write_text(
            f"# Questions on the #{n} spec (spec sha {spec_sha})\n\n"
            "Answer by editing and committing the spec, then translate again.\n\n"
            + got["questions"] + "\n")
    elif "invariant" not in got:
        meta["outcome"] = "no_code"
        (SPECS / f"i{n}.reply.md").write_text(text)
    else:
        meta["outcome"] = "code"
        meta["invalid"] = validate(got["invariant"])
        inv_path.write_text(header + got["invariant"])
        CONTROLS.mkdir(exist_ok=True)
        ctrl = got.get("control", "NONE: no control block returned")
        ctrl_path = CONTROLS / f"i{n}_control.py"
        ctrl_body = "\n".join(l for l in ctrl.strip().splitlines() if l.strip() != "# control").strip()
        if ctrl_body.startswith("NONE:"):
            ctrl_path.unlink(missing_ok=True)
            meta["control"] = ctrl.strip()
        else:
            ctrl_path.write_text(header + ctrl)
            meta["control"] = str(ctrl_path.relative_to(ROOT))
        (SPECS / f"i{n}.example.md").write_text(
            f"# #{n}: translation notes (spec sha {spec_sha})\n\n"
            f"Written by the translator from the spec and the pre-fix code only. Check every "
            f"number here against `{meta['spec']}`; the section after the notes is an actual run.\n\n"
            + got.get("notes", "_No notes returned._") + "\n")
        (SPECS / f"i{n}.questions.md").unlink(missing_ok=True)

    (SPECS / f"i{n}.translate.json").write_text(json.dumps(meta, indent=2) + "\n")
    cost = f"${meta['cost_usd']:.2f}" if meta["cost_usd"] is not None else "?"
    print(f"#{n:<4} {meta['outcome']}  {cost}  {meta['duration_s']:.0f}s"
          + (" ERROR" if meta["is_error"] else "") + (f"  INVALID: {meta.get('invalid')}" if meta.get("invalid") else ""))
    return meta["outcome"]


def check(n, timeout):
    """Run the control and the constraint on the PRE-fix worktree; append the traces to the notes."""
    os.environ["PHARMAPY_TRACE"] = "1"
    import run_invariant
    run_invariant.LOG = CHECK_LOG
    if not (run_invariant.WT / f"i{n}-pre").is_dir():
        subprocess.run(["bash", str(ROOT / "harness/make_worktrees.sh"), str(n)], check=True)

    lines = ["", "---", "", "## Run on the pre-fix code (harness/translate_spec.py check)", "",
             "Pre-fix code only; the post-fix code has not been run. The control should pass. "
             "Compare `expected` below with the worked example above.", ""]
    for label, path in [("Control", CONTROLS / f"i{n}_control.py"), ("Constraint", ROOT / f"invariants/i{n}.py")]:
        if not path.exists():
            lines += [f"### {label}", "", "_none_", ""]
            continue
        r = run_invariant.run_one(path, "pre", timeout, target=n)
        status = r["status"] + (f": {r.get('error')}" if r["status"] == "error" else
                                f", residual {r['residual']:.3g} (tolerance {r['tolerance']:g})")
        print(f"#{n:<4} {label.lower():10} pre {status}")
        lines += [f"### {label} (`{path.relative_to(ROOT)}`, sha {r['invariant_sha256']}, "
                  f"pre {r['commit']})", "", f"Status: {status}", ""]
        if r.get("trace") is not None:
            lines += ["```json", json.dumps(r["trace"], indent=2), "```", ""]
        if r["status"] == "error":
            lines += ["```", (r.get("traceback") or r.get("stderr") or "").strip()[-1500:], "```", ""]

    notes = SPECS / f"i{n}.example.md"
    body = notes.read_text() if notes.exists() else f"# #{n}: translation notes\n"
    body = body.split("\n---\n\n## Run on the pre-fix code")[0].rstrip("\n") + "\n"
    notes.write_text(body + "\n".join(lines))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("issues", nargs="+", type=int)
    ap.add_argument("--model", default="opus")
    ap.add_argument("--effort", default=None)
    ap.add_argument("--timeout", type=int, default=1200)
    ap.add_argument("--run-timeout", type=int, default=600)
    ap.add_argument("--dry-run", action="store_true", help="print the prompt and stop")
    ap.add_argument("--check-only", action="store_true", help="skip translation; re-run the pre check")
    ap.add_argument("--no-check", action="store_true")
    ap.add_argument("--force", action="store_true", help="replace an existing invariants/i<N>.py")
    ap.add_argument("--allow-uncommitted", action="store_true", help="trial run on an uncommitted spec")
    args = ap.parse_args()

    for n in args.issues:
        outcome = "code" if args.check_only else translate(n, args)
        if outcome == "code" and not args.no_check:
            check(n, args.run_timeout)


if __name__ == "__main__":
    main()
