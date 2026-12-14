"""Harness self-test, not a physics invariant: the worktree's modules import and
an Assimulo solver can be built. Copy to i<N>_selftest.py for other worktrees."""
import importlib

ISSUE = 18
TOLERANCE = 0.0
MODULES = ["PharmaPy.Phases", "PharmaPy.Streams", "PharmaPy.MixedPhases",
           "PharmaPy.Crystallizers", "PharmaPy.Drying_Model", "PharmaPy.SolidLiquidSep"]


def residual():
    for m in MODULES:
        importlib.import_module(m)
    import numpy as np
    from assimulo.problem import Explicit_Problem
    from assimulo.solvers import CVode
    sim = CVode(Explicit_Problem(lambda t, y: -y, np.array([1.0])))
    sim.verbosity = 50
    _, y = sim.simulate(1.0)
    return abs(y[-1][0] - np.exp(-1.0)) if abs(y[-1][0] - np.exp(-1.0)) > 1e-4 else 0.0
