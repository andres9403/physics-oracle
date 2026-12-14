# Scientific briefs

Written by Claude subagents (`scientific-brief` skill style) as reading aids for the author.
Each was made in an isolated snapshot with no git history; the agent could not see this repo,
the candidates, their outcomes, or the reviewer verdicts. Claims were checked by static reading
only (no PharmaPy run); a sample of `file:line` claims was spot-checked against the snapshots.
Disclose their use in the report's AI-use section.

| Folder | Sees | Use for | Do NOT use for |
|---|---|---|---|
| `gate/` (25 bugs) | issue text + pre-fix code only | blind gate and labels: units, conventions, where the code diverges from the issue | — |
| `fix/` (#30, #68, #72, #74, #80, #101) | issue, fix diff, pre and post code | classification spot-check, held-out constraints | the blind gate: they reveal the fix |
| `compare/` (per bug, on request) | issue text, the gate brief, pre-fix code and the bug's 3 issue-mode candidates (no verdicts, outcomes, fix or patches) | labels and choosing what to refine into a spec; made by `harness/compare_candidates.py` (`/constraint-compare <N>`); evidence per rubric question, no labels or ranking | — |

Each brief has a GitHub-markdown file (`*-brief.md`) and a LaTeX-math twin (`*-brief.latex.md`).
Line numbers in the briefs refer to the snapshot at the issue's pre-fix (or post-fix) commit,
which often differ from the line numbers quoted in the issue.
