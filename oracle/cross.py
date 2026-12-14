#!/usr/bin/env python3
"""Run every candidate of a proposal run against other bugs' pre/post worktrees.

Tests whether invariants generated for one bug (or with no issue text) catch
bugs elsewhere in the module, as in released-code mode (RQ5). No LLM calls.

  cross.py <run_id> 50 18 51 52 156 177 269     # targets
  cross.py <run_id> --table-only
"""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "oracle"))
from summarize import outcome  # noqa: E402

SHORT = {"detects": "DET", "detects?": "det?", "vacuous": ".", "false alarm": "FA",
         "broken": "x", "not run": " "}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run")
    ap.add_argument("targets", nargs="*", type=int)
    ap.add_argument("--table-only", action="store_true")
    args = ap.parse_args()
    gen = ROOT / "generated" / args.run
    log = ROOT / f"results/{args.run}_cross.jsonl"
    files = sorted(gen.glob("i*_c*.py"), key=lambda p: (int(p.stem.split("_")[0][1:]), p.stem))

    if not args.table_only:
        env = {**os.environ, "PHARMAPY_LOG": str(log)}
        for t in args.targets:
            print(f"--- target #{t}", flush=True)
            subprocess.run([sys.executable, str(ROOT / "harness/run_invariant.py"),
                            *map(str, files), "--target", str(t), "--timeout", "120"],
                           env=env, stdout=subprocess.DEVNULL)

    latest = {}
    for line in log.read_text().splitlines():
        r = json.loads(line)
        latest[(r["invariant"], r["issue"], r["side"])] = r["status"]
    targets = args.targets or sorted({k[1] for k in latest})

    print(f"\n| Candidate | " + " | ".join(f"#{t}" for t in targets) + " |")
    print("|---|" + "---|" * len(targets))
    hits = []
    for f in files:
        cells = []
        for t in targets:
            o = outcome(latest.get((f.name, t, "pre")), latest.get((f.name, t, "post")))
            cells.append(SHORT[o] + ("*" if t == int(f.stem.split("_")[0][1:]) else ""))
            if o == "detects":
                hits.append((f.name, t))
        print(f"| {f.name} | " + " | ".join(cells) + " |")
    print("\nDET = violation on pre, pass on post; FA = rejects the fix; . = vacuous; "
          "x = broken (e.g. API absent at that commit); * = the candidate's own bug")
    caught = sorted({t for _, t in hits})
    print(f"Detections: {len(hits)} candidate-bug pairs; bugs caught by any candidate: "
          f"{len(caught)}/{len(targets)} {caught}")
    for name, t in hits:
        print(f"  {name} -> #{t}")


if __name__ == "__main__":
    main()
