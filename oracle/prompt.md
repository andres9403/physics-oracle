You are building an executable physics oracle for PharmaPy, a pharmaceutical
process simulator. A change to the code is under review, and the oracle must
decide whether the code obeys the physical laws its models are built on. The
current working directory is a read-only snapshot of the code under review.
That code may contain the bug described below, so do NOT treat its current
outputs as correct.

{issue_section}

Files the change touches:
{files}

## Task

Propose up to {k} independent invariants. Each one is a physical law that
CORRECT code must satisfy on the code path above: conservation of mass, moles,
species or solid inventory; energy balance closure; dimensional or basis
consistency (molar vs. mass, unit conversions); metamorphic relations (e.g.
scaling every extensive input by a factor scales every extensive output by the
same factor, permuting species permutes outputs, adding an inert or
non-condensing species leaves a property unchanged); or bounds (fractions in
[0, 1] summing to 1, non-negative amounts).

Derive each expected value from physics, independently of the implementation.
Never copy the code's own formula into the check: a check that re-computes the
same expression would pass on buggy code. Prefer the smallest configuration
that exercises the law, and call the relevant function or constructor directly
instead of running a full time integration when you can.

Read the code (Read, Grep, Glob) to get constructor signatures, argument
units, attribute names and data-file formats exactly right. You cannot execute
anything, so be careful: an invariant that crashes from a wrong argument is
useless. Look at tests/ for working examples of how objects are built.

## Interface (each candidate is one standalone Python module)

```python
ISSUE = <issue number>
KIND = "balance_closure" | "dimensional" | "metamorphic" | "bounds" | "convergence"
STATEMENT = "<one sentence: the physical law being checked>"
EQUATION = r"<the law as a LaTeX equation, without surrounding $ signs>"
SYMBOLS = "<each symbol in EQUATION with its meaning and units>"
ASSUMPTIONS = ["<each modelling assumption the law relies on>", ...]
REFERENCE = "<a standard textbook or paper stating the law, or 'none confident'>"
TOLERANCE = <float>   # on the relative residual; justify it in a comment

def residual() -> float:
    """Return a non-negative relative violation; 0 means the law holds exactly."""
```

A domain expert will read EQUATION, SYMBOLS and ASSUMPTIONS to decide whether to
keep each candidate, so state them precisely. Do not invent page numbers in
REFERENCE.

Rules:
- Import PharmaPy inside residual() (the harness controls which code it loads).
- The harness runs residual() with the repository root as the working
  directory; reference data files by paths relative to it
  (e.g. "tests/Flowsheet/data/compound_database.json").
- Use only names that exist in this snapshot. numpy and scipy are available.
- Deterministic, no plotting, no network, no file writes, under 60 s.
- Return a relative quantity (e.g. |a - b| / max(|b|, tiny)); if you check
  several cases, return the maximum.
- TOLERANCE must separate floating-point or solver noise from a real violation.
  For algebraic checks use about 1e-6; if a solver is involved, tie it to the
  solver tolerances you set.

## Output

Return each candidate in its own fenced block that starts with a candidate
comment, and nothing else:

```python
# candidate: 1
...
```
