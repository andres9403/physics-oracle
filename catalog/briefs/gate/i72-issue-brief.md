# Issue #72 brief: shortcut distillation design (`calculate_heuristics` / `calc_min_reflux`)

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` |
| Repository | PharmaPy (fork); file `PharmaPy/Distillation.py` |
| Checkout HEAD | unused; read a static snapshot of commit `660919eb5b` (pre-fix, no git history) |
| Base / Merge-base / Head SHAs | base `660919eb5b`; no PR, no head |
| Baseline anchor | none; no `repo-baseline.md` used (blinded run) |
| Issue / PR links | Issue #72 (part of #67); related but separate: #49, #59 |
| Execution | not run (PharmaPy execution not allowed here); static reading + pure-arithmetic check |
| CI on head | n/a |
| Verdict | Both reported divergences are present in the snapshot: line 266 reads an attribute that is not set yet, and the Underwood root in lines 214-224 never uses `q_feed` |

## Plain-language intuition

A shortcut (Fenske–Underwood–Gilliland) design takes a multicomponent feed and a target split of two "key" components. It estimates the smallest reflux that could ever achieve the split (`Rmin`), the fewest stages at total reflux (`Nmin`), and then a practical reflux and stage count. PharmaPy runs this before every steady-state solve (`DistillationColumn.solve_unit`) and before every dynamic start-up (`DynamicDistillation.column_startup`). The resulting reflux, number of plates and feed plate then define the column that gets simulated.

The issue reports two problems on this path. (1) If the user asks for a positive reflux that is below `Rmin`, the code prints a warning saying it will fall back to `1.5·Rmin`. The next line then reads `self.min_reflux`, which has not been set the first time through, so the code raises `AttributeError` instead of falling back. (2) `Rmin` comes from Underwood's first equation, whose right-hand side depends on the feed's thermal state `q`. The code always solves it as if the feed were saturated liquid (`q = 1`), whatever `q_feed` the user passes. So any partly vaporized, saturated-vapour, subcooled or superheated feed gets the `q = 1` value of `Rmin`.

## Mathematical and code delta

No baseline card exists for this run, so the relations used are written out below.

```text
Relative volatility   α_i = K_i / K_HK ,  K_i = γ_i · P_i^sat(T) / P          (dimensionless)
Feed quality          q = moles of liquid per mole of feed  (textbook: q>1 subcooled, q<0 superheated)
Section flows         L' = L + q·F ,  V' = V − (1 − q)·F ,  V = L + D ,  F = D + B
Underwood (1st)       ∑_i α_i z_i / (α_i − φ) = 1 − q ,     φ between α_HK and α_LK
Underwood (2nd)       V_min = ∑_i α_i D x_D,i / (α_i − φ) ,  R_min = L_min / D = V_min / D − 1
Fenske                N_min = ln[ r_LK/(1−r_LK) · (1−r_HK)/r_HK ] / ln( sqrt(α_LK,top · α_LK,bot) )
Molokanov (Gilliland) X = (R − R_min)/(R + 1) ,  Y = 1 − exp[ (1+54.4X)/(11+117.2X) · (X−1)/sqrt(X) ] ,  N = (Y + N_min)/(1 − Y)
```

What the code does now:

| Quantity | Units / basis | Code (`Distillation.py` unless noted) |
| --- | --- | --- |
| `pres` | Pa (docstring) | stored line 30; docstring 322-323 |
| `q_feed` | molar liquid fraction of feed (docstring), not range-checked | stored line 29; docstring 324-325; used at 383 and 696 only |
| `perc_LK`, `perc_HK` | percent of the key in the feed that goes to the top product | `frac_* = perc/100` lines 34-35; docstring 330-335 |
| `feed_flowrate`, `z_feed` | `Inlet.mole_flow` (molar flow) and `Inlet.mole_frac` (mole fractions) | Inlet setter lines 54-55 |
| `D`, `B`, `x_D`, `x_B` | molar flows (same units as `feed_flowrate`), mole fractions | `global_material_bce` 131-154; non-keys sharp-split via `x_NLK=1`, `x_NHK=0` (40-41) |
| `alpha` | `K/K_HK` at the bubble point of `z_feed` and `pres` | `get_alpha` 90-99; `alpha[HK_index] = 1` by construction (97) |
| `K` | `p_vap·γ/pres` | `ThermoModule.py:561`; bubble T uses `thermo_method='ideal'` default (`Phases.py:384`, call at line 91) while `K` uses `self.gamma_model` (93-95) |
| Underwood objective | `f(φ) = (∑ α z/(α − φ + eps))²` with `eps ≈ 2.2e-16` | lines 214-218; minimized over `φ ∈ [α_HK, α_LK] = [1, α_LK]` from the midpoint start, `tol=1e-10` (220-224) |
| `V_min`, `L_min`, `min_reflux` | molar flow, molar flow, dimensionless `L/D` | 227-230 (2nd equation, no `eps`); `x_bot`, `bot_flowrate` arguments unused |
| Reflux branches | `None` or `0` → `1.5·Rmin`; `<0` → `∣reflux∣·Rmin`; `0<reflux<Rmin` → warning, then line 266; else as given | lines 256-269 |
| Stage branches | `None` or `0` → `ceil(Molokanov)`; `<0` → `ceil(Nmin·∣n∣)`; `>0` → as given (warning if `< ceil(Nmin)`) | lines 272-284; Molokanov at 172-180 |

Where the issue says code and physics diverge:

```text
Defect 2: code root condition   ∑_i α_i z_i/(α_i − φ) = 0        (lines 215-216; q_feed never read in 204-232)
          textbook condition    ∑_i α_i z_i/(α_i − φ) = 1 − q
          ⇒ the two agree only when q_feed = 1; the φ, V_min and Rmin returned assume q = 1 for every feed
Defect 1: line 261 compares against local min_reflux (from line 246);
          line 266 reads self.min_reflux, first assigned at 500 (DistillationColumn.solve_unit)
          or 652 (DynamicDistillation.column_startup), both after calculate_heuristics returns;
          neither __init__ (23-44, 313-361, 543-595) sets it
```

Conventions a checker needs:

- Species order is `Inlet.name_species` (line 57). `alpha`, `z_feed`, `x_dist`, `x_bot` are 1-D arrays in that order, and `LK_index`/`HK_index` come from `name_species.index` (59-60). `DynamicDistillation`'s `Phases` setter re-derives these indices from `Liquid_1.name_species` (628-631).
- `scipy.optimize.minimize` returns `phi.x` with shape `(1,)` (line 224). Line 227 sums over the elements with Python's built-in `sum`, so `V_min` and `min_reflux` come out as scalars.
- The volatility ordering and the adjacency warning use ideal `K` (line 114 has no `gamma_model`). If the keys are not adjacent, lines 125-128 only print a warning, and the interval `[α_HK, α_LK]` then contains other `α_i` (more poles of the sum).
- State that changes between calls: `DistillationColumn.solve_unit` overwrites `self.reflux`, `self.num_plates` and `self.min_reflux` (500-503), and `calc_plates` sets `self.num_feed` (490). `column_startup` overwrites `num_plates`, `num_feed`, `reflux` and `min_reflux` (642-653). So the first call and any repeat call start from different attribute values.
- `q_feed` elsewhere: `calc_plates` uses `Lm = Ln + F + F(q−1) = Ln + qF` and `Vm = Lm − B` (383-384). `material_balances` uses `Lm = Ln + F·q` and `Vm = Lm − B` (696-697). Both use `self.feed_flowrate` (set at line 54), not the time-varying `feed_flow` (683).
- Dynamic path: `calculate_heuristics(final_time)` takes `z_feed` from the inlet inputs at `final_time` (638, 240-241). `global_material_bce` still uses `self.feed_flowrate` (108).

## Compact trace

Illustrative toy case with made-up numbers, worked as pure arithmetic with constant `α` (no PharmaPy). Species order `[LK, HK, heavy]`, `α = [2.4, 1.0, 0.5]`, `z = [0.30, 0.45, 0.25]`, `F = 1`, `perc_LK = 95`, `perc_HK = 5`.

```text
Material balance (lines 131-136, sharp split of the heavy non-key to bottoms):
  B = 1·(0.45·0.95 + 0.30·0.05 + 0.25·1) = 0.6925 ,  D = 0.3075
  x_D = [0.285, 0.0225, 0] / 0.3075 = [0.92683, 0.07317, 0]
Underwood root φ ∈ (1, 2.4); the sum rises monotonically from −∞ to +∞ there, so there is one root for any q:
  q      condition   φ         V_min     Rmin = V_min/D − 1
  1.0    sum = 0     1.58540   0.80124   1.6057   ← the only value the code can return (any q_feed)
  1.2    sum = −0.2  1.50896   0.72343   1.3526
  0.5    sum = 0.5   1.78492   1.08339   2.5232
  0.0    sum = 1     1.94008   1.46328   3.7586
Consequences for q_feed = 0.5:
  Rmin used = 1.6057 vs textbook 2.5232  (−36%);  default reflux 1.5·1.6057 = 2.409 < 2.5232
  For q_feed = 0 (saturated vapour), Rmin used is 57% below the textbook value
Defect 1 on the same feed (q_feed = 1, user reflux = 1.0):
  line 261: 0 < 1.0 < 1.6057 → True → warning printed → line 266 reads self.min_reflux
  on a fresh object → AttributeError (attribute first set at 500 / 652)
```

In this example the error in `Rmin` grows with `∣1 − q∣`, as the issue says. For `q_feed = 0.5`, the default `1.5·Rmin` reflux comes out below the q-consistent minimum reflux, so the design it feeds cannot reach the specified split.

## Risks and reviewer checklist

- Line 266 fails only when `self.min_reflux` does not exist yet. On a repeat `solve_unit` it reads the value stored by the previous call (line 500) instead of raising. By then `self.reflux` has also been overwritten (line 502), so a repeat call may not reach this branch at all.
- The `q = 1` assumption sits only in `calc_min_reflux` (204-232). The section flows in `calc_plates` (383) and `material_balances` (696) do use `q_feed`. On one object, the `Rmin` uses `q = 1` while the column flows use the user's `q`.
- `min_reflux` feeds the default reflux (258), the negative-multiplier reflux (260), the below-Rmin test (261) and the Molokanov stage count (274, `X = (R−Rmin)/(R+1)`). The `q = 1` assumption therefore carries into `num_plates` and, through Kirkbride (288-289), into `num_feed`.
- The `α` values are evaluated once, at the bubble point of `z_feed` (91, 212), with ideal bubble T but `gamma_model` K-values. Changing `q` does not change the `α` used.
- Line 176 takes `np.sqrt(X)`, which needs `X ≥ 0`. The default branch has `R = 1.5·Rmin`, so `X ≥ 0` there when `Rmin ≥ 0`. A negative `reflux` with `∣reflux∣ < 1` (line 260) gives `R < Rmin` and `X < 0`; this sits outside the issue's scope.

Open questions (not resolvable statically; no checks proposed, per this run's rules):

- [ ] Do the Antoine constants in the shipped data give `P^sat` in Pa? `K = p_vap·γ/pres` (`ThermoModule.py:561`) is dimensionless only if they do, because `pres` is documented in Pa.
- [ ] Is `q_feed` meant to cover subcooled (`q > 1`) and superheated (`q < 0`) feeds? The docstring (325) calls it a "fraction of liquid", which suggests `0 ≤ q ≤ 1`.
- [ ] With non-adjacent keys, the bounded least-squares search in `[α_HK, α_LK]` can stop at a different root or near a pole. Which root is intended is not stated.
- [ ] Can `Inlet.name_species` and `Liquid_1.name_species` differ in order for `DynamicDistillation`? The indices are reset at 628-631.
- [ ] Does L-BFGS-B (SciPy's default when `bounds` are given) reach `f ≈ 0` reliably near the poles with `tol=1e-10`? This was not executed.

Evidence (static; snapshot `660919eb5b`): `PharmaPy/Distillation.py` (all 906 lines), `PharmaPy/ThermoModule.py:510-563`, `PharmaPy/Phases.py:383-415`, `tests/test_distillation.py`. The arithmetic was a plain `python3 -I -c` bisection on the toy numbers above.
