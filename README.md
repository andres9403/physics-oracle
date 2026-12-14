# physics-oracle

Physics-aware validation of agent-generated patches in scientific software
(CS59300-ASE project, Purdue, Fall 2026).

A **constraint check** for code changes: Claude Opus proposes executable physical
constraints (conservation, energy balance, dimensional consistency, metamorphic
relations) for the code under change, a Codex model reviews them, known-answer
controls filter them, and the survivors are executed against historical fixes and
agent-written patches. Benchmark: 25 physics bug fixes from
[PharmaPy](https://github.com/PharmaPy-org/PharmaPy), a pharmaceutical process
simulator developed with agent-written, agent-reviewed pull requests.

Terminology: each executable constraint is a partial test oracle in the usual software
engineering sense (for one input, it decides whether the output obeys a law). The layer
that generates, vets and runs the constraints is the *constraint check* (condition C3).
The repository and the `oracle/` directory keep their original names.

## Main results

| | Result |
|---|---|
| Detection, constraints generated from the issue text | 23 of 25 bugs (62 of 75 candidates), about $0.65 per bug |
| from the fix diff only | 23 of 25 bugs, no false alarm |
| from the code only (released-code mode) | 3 of 25 bugs |
| 75 Codex patches: accepted by repository tests | 75 (36 of them fail a numeric check in the developers' hidden tests) |
| approved by one round of Claude review | 42 (16 of the 36) |
| approved by a reviewer told to check physics by running code | 49 (18 of the 36) |
| accepted by the constraint check | 73 (all 36) |
| Author labels of 48 constraints vs. the Codex reviewer | agreement at chance, Cohen's κ = −0.07 |

`python3 analysis/results_tables.py` prints every table, with intervals and costs.

## Repository layout

| Path | Contents |
|---|---|
| `benchmark/` | mining scripts, `instances.csv` (all fixes, classification, the 25 selected), issue texts, fix diffs |
| `oracle/` | proposal (`propose.py`, `prompt.md`), review (`review.py`, `review_prompt.md`), known-answer controls (`controls.py`), gates, catalogs, labeling sheet |
| `harness/` | worktrees, constraint runner, patch generation, hidden tests (ground truth), C1 repository tests, C2/C5 review, spec translation, comparison briefs |
| `generated/<run>/` | proposed candidates, raw replies, Codex reviews, controls, per-issue cost and tokens (`full-issue`, `full-patch`, `full-noissue`, pilot runs) |
| `patches/bench-luna/` | the 75 Codex patches, their audit logs, C2 reviews (`*.review.json`) and C5 reviews (`*.physics.json`) |
| `results/` | execution logs (`*.jsonl`), hidden-test and repository-test results, the author's labels (`full-issue_labels.csv`, column `human_label`) |
| `catalog/` | human-readable candidate catalogs, blind gate reports, and Claude-written reading aids (`briefs/`: issue briefs and per-bug comparison briefs) |
| `invariants/` | constraint and spec templates for expert-written constraints |
| `analysis/` | `results_tables.py`: every results table from the committed data |

## Setup

Requirements: Linux, Python 3.10+, git, [pixi](https://pixi.sh), `gh`, and, for
re-running the LLM steps, the Claude Code CLI (`claude`) and the Codex CLI (`codex`).

```bash
git clone https://github.com/PharmaPy-org/PharmaPy ~/research/PharmaPy   # master at 3194efd was used
bash harness/setup_env.sh                       # PharmaPy's locked Assimulo env (pixi)
bash harness/make_worktrees.sh --selected       # pre/post worktree per bug in ~/research/pharmapy-wt/
python3 harness/make_patch_worktrees.py bench-luna   # i<N>-p<k> worktrees for the 75 patches
```

Paths can be changed with `PHARMAPY_REPO`, `PHARMAPY_WT` and `PHARMAPY_PYTHON`.
Committed logs show local paths as `<repo>`, `<PharmaPy>` or `~`.

## Reproduce the results

All results are committed, so the tables rebuild without any LLM call:

```bash
python3 analysis/results_tables.py
```

To re-execute from the committed candidates and patches (no LLM cost; integrator
cases take a few minutes):

| Result | Command |
|---|---|
| Detection by mode, gates | re-execute with `PHARMAPY_LOG=results/full-issue.jsonl python3 harness/run_invariant.py generated/full-issue/i*_c*.py` (same for `full-patch`, `full-noissue`); then `python3 oracle/summarize.py full-issue`, `python3 oracle/gates.py full-issue` |
| Known-answer controls | `python3 oracle/controls.py full-issue --summary` (re-execute: `PHARMAPY_LOG=results/full-issue_controls.jsonl python3 harness/run_invariant.py generated/full-issue/controls/*_ctl.py --side pre`) |
| Hidden tests (ground truth) | `python3 harness/hidden_tests.py --selected --side pre post p1 p2 p3`, then `--summary` |
| C1 repository tests | `python3 harness/repo_tests.py <issues> --side pre p1 p2 p3`, then `--summary` |
| C2 review | `patches/bench-luna/*.review.json` (re-run: `python3 harness/review_patches.py bench-luna`, about $17) |
| C3 constraint check on patches | `PHARMAPY_LOG=results/full-issue_patches.jsonl python3 harness/run_invariant.py generated/full-issue/i*_c*.py --side p1 p2 p3` |
| C5 reviewer checks physics | `patches/bench-luna/*.physics.json` (re-run: `python3 harness/review_patches.py bench-luna --physics`, about $30) |

Re-running the LLM steps (proposal about $15 per mode, controls about $10 per mode,
Codex patches and reviews) gives different candidates; the committed ones are the
ones reported. Models: Claude Opus 5.5 (proposal, controls, C2, C5, briefs); Codex
`gpt-6-luna` (review of the full runs, patches); the pilot review used `gpt-6.1-sol`.
No run set a reasoning effort: Claude ran at its default and Codex at its configured
`model_reasoning_effort = "high"`; pass `--effort` (Claude) or
`-c model_reasoning_effort=...` (Codex) on reruns.

## Pipeline commands

```bash
# Benchmark
bash benchmark/fetch_github.sh      # gh dumps: merged_prs.json, closed_bugs.json, all_issues.json
python3 benchmark/mine_fixes.py     # -> benchmark/instances.csv (draft classification, hand-checked)
python3 benchmark/stats.py          # funnel and category tables

# Step 1: proposal (Claude Code headless, read-only, in a history-free pre-fix snapshot)
python3 oracle/propose.py --selected --run                 # with issue text
python3 oracle/propose.py --selected --run --patch         # with the fix diff, no issue
python3 oracle/propose.py --selected --run --no-issue      # snapshot only (released code)

# Step 2: review (Codex; rubric in oracle/review_prompt.md) and catalogs
python3 oracle/review.py <run_id>
python3 oracle/catalog.py <run_id>              # catalog/<run>.md: law in LaTeX, assumptions, code, verdicts
python3 oracle/catalog.py --blind <run_id>      # optional expert gate report (no outcomes, no verdicts)

# Step 3: known-answer controls
python3 oracle/controls.py <run_id> --all

# Expert labels and reading aids
python3 oracle/label_sheet.py full-issue        # blind labeling sheet; --merge copies the labels
python3 harness/compare_candidates.py <N>       # side-by-side brief of a bug's three candidates
```

The generator never sees the fix: it reads a `git archive` snapshot of the pre-fix
tree with no history and PharmaPy's agent instruction files removed, and cannot
execute code. The reviewer never sees execution results. Codex's sandbox does not
confine reads, so every command it runs is logged and audited; none touched anything
outside its snapshot. The harness puts the worktree first on the import path and
errors if `PharmaPy` resolves anywhere else.

## AI use

The pipeline itself uses Claude and Codex as described above. The code in this
repository was written with Claude's assistance; the briefs in `catalog/briefs/` are
Claude-written reading aids. The labels in `results/full-issue_labels.csv` are the
author's.

## License

MIT for the code in this repository (see `LICENSE`). Files under `benchmark/diffs/`,
`benchmark/issues/` and the `benchmark/*.json` dumps are excerpts of PharmaPy's public
history: PharmaPy, Copyright (c) 2021, Purdue University, distributed under its
BSD-style license (see PharmaPy's `LICENSE.md`).
