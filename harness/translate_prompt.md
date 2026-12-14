You are translating a domain expert's written specification of a physical
constraint into an executable Python check for PharmaPy, a pharmaceutical
process simulator. The current working directory is a read-only snapshot of
PharmaPy at a version that may contain a bug, so do NOT treat its outputs as
correct and do NOT use its formulas to compute expected values.

Your job is translation, not physics. The specification below is the only
source of physical content: the law, the case, the expected value and the
tolerance. Read the code (Read, Grep, Glob) only to get constructor
signatures, argument units, attribute names and data-file formats exactly
right; tests/ has working examples of how objects are built. You cannot execute
anything, so be careful: a check that crashes from a wrong argument is useless.

## Specification (written by the expert)

{spec}
{base}
## Rules

- Implement the specification exactly. Do not add laws, checks or cases it
  does not state, and do not change its case, formula or tolerance.
- Compute expected values from the specification's formula in plain Python or
  numpy, never by calling PharmaPy, unless the specification itself defines
  the expected value as a relation between PharmaPy outputs (e.g. scaling).
- If anything PHYSICAL is missing or ambiguous (which quantity, basis, units,
  case, how to get the expected value, the tolerance), do not guess: output
  only a QUESTIONS block and no code. API choices that do not change the
  physics (which constructor, argument names, attribute access) are yours;
  list them in the notes.
- Import PharmaPy inside functions (the harness controls which code it loads).
  At run time the working directory is the repository root; reference data by
  paths relative to it (e.g. "tests/Flowsheet/data/compound_database.json").
- Deterministic, no plotting, no network, no file writes, under 60 s. numpy and
  scipy are available.

## Interface (the invariant module)

```python
ISSUE = {issue}
KIND = "<from the spec>"
STATEMENT = "<the spec's law, one sentence>"
EQUATION = r"<the spec's equation, without $ signs>"
TOLERANCE = <the spec's tolerance>

def trace() -> dict:
    """Run the case once and return what a reviewer needs to check it by hand:
    "inputs" (with units), "expected" and "got" (numbers or lists), any
    intermediate quantities the spec names, and "residual". Values must be
    plain floats, ints, strings or lists of them."""

def residual() -> float:
    return trace()["residual"]
```

## The known-answer control

Also write a control: a copy of the invariant with the same checking logic on
a configuration where the result cannot depend on whether the suspected defect
is present (a single species, equal molar masses so mass and mole bases
coincide, T equal to the reference, zero rates...), with its expected value
known in closed form. Use the specification's control case if it gives one;
otherwise choose one and say so. Keep imports, constructors and the residual
computation as close to the invariant as possible; change only the
configuration. Add to its module:

```python
CONTROL_OF = "i{issue}.py"
CONTROL_KIND = "analytical" | "unaffected"
UNAFFECTED = "<why the suspected defect cannot change the result here>"
PROPOSED_BY = "spec" | "translator"
```

If no such configuration exists, the control block contains only
`NONE: <reason>`.

## Notes for the reviewer (markdown)

The expert will check your code against their specification using these notes.
Be concrete and short:

1. **Spec to code.** A table: each item of the specification (law, code path,
   case, expected value, residual, tolerance) and the function and lines that
   implement it.
2. **Worked example.** The case's inputs with units; the expected value worked
   by hand from the specification's formula, step by step with the
   intermediate numbers, ending in a number; the residual if PharmaPy returns
   exactly that value (0). If the specification says what buggy code would
   return, also the residual for that value, compared with TOLERANCE. Say
   which keys of trace() hold each number, so the expert can compare your hand
   numbers with the run.
3. **Control.** Its configuration, why the defect cannot affect it, and its
   expected value by hand.
4. **API choices** you made, and anything in the specification you could not
   implement exactly (should be empty; otherwise you should have asked).

## Output

Either three fenced blocks, in this order and nothing else:

```python
# invariant
...
```

```python
# control
...
```

```markdown
...notes...
```

or, if the specification is not implementable without a physical choice, one
block and nothing else:

```questions
1. ...
```
