---
name: constraint-compare
description: Compare a PharmaPy benchmark bug's three generated issue-mode constraints side by side, as a reading aid for the author's labels (correct / fragile / wrong / vacuous) and for choosing what to critique or refine into a spec. Use when the user asks to compare, brief or prepare the candidates of a bug (e.g. "/constraint-compare 21", "compare the constraints for #51"). Gives evidence per rubric question, never labels or a ranking.
---

# Constraint comparison brief

A short (≤220 lines) side-by-side brief of one bug's three issue-mode candidates
(`generated/full-issue/i<N>_c{1,2,3}.py`), so the author can label them and decide
what to adopt, improve or replace in `invariants/specs/i<N>.md`.

It is the candidate-level counterpart of the gate briefs (`catalog/briefs/gate/`,
issue and pre-fix code only), which it reads as background.

## What the brief may and may not see

The brief is written headless by `harness/compare_candidates.py`, inside a history-free
snapshot of the pre-fix code (Read, Grep and Glob only). Its prompt holds:
- the issue text,
- the bug's gate brief,
- the three candidate files as generated,
- the rubric, for orientation.

It never sees:
- review verdicts (`catalog/*_gate.md`, `generated/*/i<N>.review.json`, `results/`),
- run outcomes (`results/residuals.jsonl`),
- fix diffs or post-fix code,
- anything about the agent patches (`patches/`).

Keep it that way. The author's labels must stay blind to the Codex verdicts and the outcomes
(see `invariants/specs/README.md`). Do not add any of these to the prompt, and do not
paraphrase them to the user alongside a brief.

## Steps

1. **Run** for the requested bug(s):
   ```bash
   python3 harness/compare_candidates.py <N> [<N> ...] [--jobs 3]
   ```
   - Each bug takes about 2–4 min and roughly $0.5–1.5 with opus.
   - The output is `catalog/briefs/compare/i<N>-compare.md` plus `.meta.json` (cost, model,
     prompt hash, validation problems).
   - An existing brief is skipped; pass `--force` to redo it.
   - Use `--dry-run` to see the exact prompt.
2. **Validate.** The script flags briefs over 220 lines and any label-like word (correct,
   fragile, wrong, vacuous, recommend, best, strongest, weakest) outside the disclaimer.
   - If it reports problems, rerun with `--force`. Never fix by hand-editing in a verdict
     of your own.
   - Re-check with `--check <N>`.
3. **Spot-check 2–3 `file:line` claims** against the pre-fix code
   (`git -C <PharmaPy clone> show <pre>:<path>`; `pre` is in `benchmark/instances.csv`).
   - If one is off, note it in the reply.
   - Do not run the candidates: that would reveal outcomes.
4. **Reply in ≤10 lines:**
   - a link to the brief,
   - the cost,
   - the validation status,
   - the spot-check results,
   - the brief's open questions for the expert, unchanged.
   - Add no labels, rankings or physics opinions of your own. The physics judgment is the
     author's.

## Disclosure

The briefs are Claude-written aids used during human labeling. The report's AI-use section
must say so, together with the gate briefs (`catalog/briefs/README.md`).
