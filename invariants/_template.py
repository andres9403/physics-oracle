"""Invariant template. Copy to i<issue>.py (e.g. i156.py) and fill in.

The harness imports this file with PharmaPy resolved to the pre- or post-fix
worktree, calls residual(), and records pass if |residual| <= TOLERANCE.

Usually written for you: see specs/README.md (text spec -> translated code).
Write the invariant from the physics (what must hold), not from the fix diff,
and commit it before running it on the post worktree.
"""

ISSUE = 0
KIND = ""          # balance_closure | dimensional | metamorphic | bounds | convergence
STATEMENT = ""     # one sentence: the physical law being checked
TOLERANCE = 1e-8   # relative; tie to solver rtol/atol when an integrator is involved


# Optional: def trace() -> dict returning the inputs, "expected", "got" and
# "residual"; harness/translate_spec.py prints it so the numbers can be reviewed.

def residual() -> float:
    """Build the smallest case that exercises the law; return the relative violation."""
    raise NotImplementedError
