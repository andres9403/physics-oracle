<!-- Copy to i<N>.md and fill in. Commit it BEFORE running harness/translate_spec.py.
     Everything physical lives here: the translator implements this text and adds no physics.
     If it would have to choose a quantity, basis, case, formula or tolerance, the spec is
     not finished and it will come back with questions instead of code. Write it so it stands
     on its own: the translator sees this file, the pre-fix code and any candidate named
     under "Based on", not the issue or the fix. -->

# Held-out constraint for #N

- **Kind:** balance_closure | dimensional | metamorphic | bounds | convergence
- **Minutes spent writing this spec:** (for the RQ3 expert-cost figure)
- **Based on:** `new`, or the generated candidate(s) you started from, e.g. `i21_c2`
  (from `catalog/full-issue_label.md`; give your label for each one there first)

## Critique (only if based on a candidate)
What the candidate gets wrong or leaves weak, and what this spec changes: law, case,
expected value, tolerance, or the code path it reaches. "Adopted as is" is a valid answer.

## Law
One sentence: what must hold for correct code.

## Equation
The law in LaTeX, then each symbol with its meaning and units.

## Code path
The class, method or function to exercise (e.g. `VaporPhase.getEnthalpy` with
`basis='mass'`), and how to build the object if it matters (`tests/` examples are fine).

## Case
The smallest configuration that exercises the law: species (names in
`compound_database.json`), temperatures, pressures, compositions, flows, with units.

## Expected value
How to compute the right answer *without PharmaPy*: the formula, every
constant and where it comes from (a data-file field, a textbook value). If the
expected value is a relation between two PharmaPy outputs (e.g. scaling), say
which two and what the relation is.

## Residual and tolerance
The relative quantity to return (e.g. |got − expected| / |expected|), the
tolerance, and why: algebraic ≈1e-6, or tied to the solver's rtol/atol you set.

## Known-answer control (optional)
A configuration where the suspected defect cannot change the result (a single
species, equal molar masses, T = T_ref, zero flow...), and its expected value.
Leave empty to let the translator propose one; you then review it.

## What buggy code would return (optional)
If you expect a specific wrong value on the pre-fix code, write it here. The
worked example then shows the residual that value would give.
