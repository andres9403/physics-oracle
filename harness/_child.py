"""Runs inside the PharmaPy environment for one worktree; invoked by run_invariant.py.

argv: worktree invariant_path. Prints one JSON line prefixed with RESULT:.
"""
import importlib.util
import json
import os
import sys
import time
import traceback
from pathlib import Path

worktree, inv_path = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
sys.path.insert(0, str(worktree))

out = {}
try:
    import PharmaPy
    pkg = Path(PharmaPy.__file__).resolve()
    out["pharmapy_file"] = str(pkg)
    # Guard against silently testing master through pixi's editable install.
    if worktree not in pkg.parents:
        raise RuntimeError(f"PharmaPy imported from {pkg}, not from {worktree}")

    spec = importlib.util.spec_from_file_location(inv_path.stem, inv_path)
    inv = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(inv)

    t0 = time.perf_counter()
    res = inv.residual()
    out["seconds"] = time.perf_counter() - t0
    out["residual"] = float(res)
    out["tolerance"] = float(inv.TOLERANCE)
    out["status"] = "pass" if abs(out["residual"]) <= out["tolerance"] else "violation"
    # Opt-in (translate_spec.py check): the quantities behind the residual, for review.
    if os.environ.get("PHARMAPY_TRACE") and hasattr(inv, "trace"):
        out["trace"] = inv.trace()
except Exception as exc:
    out["status"] = "error"
    out["error"] = f"{type(exc).__name__}: {exc}"
    out["traceback"] = traceback.format_exc()

print("RESULT:" + json.dumps(out, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o)))
