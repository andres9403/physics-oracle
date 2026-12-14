# Held-out constraints: written spec, translated code

The author writes each held-out constraint as text; Claude translates it into
`invariants/i<N>.py`; the author reviews the code and commits it. The physics is
the author's: the spec fixes the law, case, expected value and tolerance, and
the translator may only choose the API calls that implement them.

The author works as a critic of the generated constraints: label the bug's
issue-mode candidates first, then either adopt one, improve one, or write a new
constraint. Not seen before the spec is committed: how the agent patches did
(hidden tests, C2/C5 reviews, constraint runs on p1-p3). Codex gate verdicts are
seen only after the blind labels are saved.

## Steps for bug N

0. Label the bug's candidates in `catalog/full-issue_label.md` (blind sheet:
   `results/full-issue_labels_blind.csv`).
1. `cp invariants/specs/_template.md invariants/specs/i<N>.md`, fill it in
   (issue, `catalog/briefs/`, `benchmark/diffs/`, the candidates). Under
   **Based on** name the candidate(s) you started from, or `new`, and say what
   you changed in **Critique**. Note your minutes, **commit**.
2. `python3 harness/translate_spec.py <N>` (about $0.30-0.70, 1-2 min). It writes:
   - `invariants/i<N>.py`: the constraint;
   - `invariants/controls/i<N>_control.py`: a known-answer control (same check on a
     configuration the defect cannot affect);
   - `invariants/specs/i<N>.example.md`: spec-to-code table, a worked example by
     hand, and the actual numbers from running both files on the **pre-fix** code.

   If the spec leaves a physical choice open, you get `i<N>.questions.md`
   instead: edit the spec, commit, run again.
3. Review: the code does what the spec says (same case, formula, tolerance);
   the control passes; the hand numbers in the example match `expected` in the run.
   Fix small API issues yourself and re-check with `--check-only`. Then replace
   `Author review: PENDING` in the header with your sign-off and **commit**.
4. Only then: `python3 harness/run_invariant.py invariants/i<N>.py` (pre and post,
   logged to `results/residuals.jsonl`). Edits after this point go in the commit
   message with the reason.

The translator sees the spec, a pre-fix snapshot and the candidates named
under **Based on**: no issue text, fix diff, post-fix code, catalog or results. The check runs
pre-fix code only and logs to `results/translation_checks.jsonl`.
