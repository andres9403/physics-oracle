You are validating proposed physics invariants for PharmaPy, a pharmaceutical
process simulator, before they are allowed to judge any code change. The current
working directory is a read-only snapshot of the code. That code may contain the
defect described below.

{context_section}

Files the change touches:
{files}

## Task

For each candidate invariant below, write a **control**: a copy of the candidate
that checks the same law with the same checking logic, but on a **known-answer
configuration**, one where the result cannot depend on whether the suspected
defect above is present. Use one of:

- **analytical**: a case with a closed-form answer you can derive by hand (e.g.
  a pure component, a linear profile, an isothermal or adiabatic limit), with
  the expected value computed from that closed form; or
- **unaffected**: a degenerate configuration in which the suspected defect cannot
  change the result (e.g. a single species; equal molar masses so mass and mole
  fractions coincide; temperature equal to the reference; zero rates or flows;
  a shape factor of 1), or a code path the change does not touch.

The control must fail **only** if the invariant itself is wrong: a false law,
inconsistent units or basis, a wrong constructor or argument, a broken expected
value, or a tolerance below legitimate numerical error. Keep the candidate's
imports, constructors and residual computation as close to the original as you
can; change only the configuration (inputs, parameters, species set).

If no such configuration exists for a candidate (every configuration that
exercises the law also exercises the defect), output a block whose only content
is `NONE: <reason>` instead of code.

Do not run anything (you cannot). Read the code to get signatures right, and
look at tests/ for working constructor examples.

## Interface

Each control is a standalone module with the candidate's interface plus:

```python
CONTROL_OF = "<candidate file name, e.g. i18_c1.py>"
CONTROL_KIND = "analytical" | "unaffected"
UNAFFECTED = "<why the suspected defect cannot change the result in this configuration>"
```

Rules as for the candidates: import PharmaPy inside residual(); the working
directory is the repository root; deterministic, no files written, under 60 s;
return a non-negative relative violation; keep TOLERANCE as in the candidate
unless the configuration changes the expected numerical error (justify it).

## Output

One fenced block per candidate, in order, each starting with a comment naming
the candidate, and nothing else:

```python
# control-of: i18_c1.py
...
```

## Candidates

{candidates}
