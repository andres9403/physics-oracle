# Issue #30 brief: `DynamicExtractor` stage equilibrium has no mole-fraction closure

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` |
| Repository | PharmaPy (fork), static snapshot `pre/` |
| Checkout HEAD | unused; snapshot of commit `91f829dead` (pre-fix, no git history) |
| Base / Merge-base / Head SHAs | base `91f829dead`; no PR, no head |
| Baseline anchor | none (blinded run; no `repo-baseline.md` read or written) |
| Issue / PR links | Issue #30 (audit parent #17); no PR |
| Execution | not run — blinded rules; static reading + pure-arithmetic check used |
| CI on head | n/a |
| Verdict | Code as written matches the issue's description: per stage, `C` component balances + `C` relations `y = m·x`, no `∑x = 1` / `∑y = 1` equation |

Line numbers quoted in the issue (257-272, 80-81) do not match this snapshot; the cited code is at `PharmaPy/DynamicExtraction.py:365-431` (material balances) and `:147-186` (nomenclature). All `file:line` below refer to the snapshot.

## Plain-language intuition

A dynamic liquid-liquid extractor is a cascade of `N` stirred stages. A light liquid flows one way, a heavy liquid flows the other way, and in each stage a solute partitions between the two phases. The model tracks, per stage, the light-phase composition `x` and heavy-phase composition `y` (mole fractions), plus energy and temperature, and integrates them in time with a DAE solver (IDA). Downstream units receive outlet streams built from those compositions.

The issue says each stage's equations only say "component `j` is conserved" and "heavy-phase fraction of `j` equals `m_j` times light-phase fraction of `j`". When the `m_j` differ between components, nothing forces the light-phase fractions to add up to 1, nor the heavy-phase ones. Total moles can still be conserved (the excess in one phase is compensated in the other), but each phase's composition vector stops being a set of mole fractions. Anything computed from them (outlet compositions, enthalpies, densities, component flows `flow × x`) then inherits that inconsistency.

## Mathematical and code delta

No `repo-baseline.md` is available in this blinded run; equations below are stated from the snapshot.

**Phase/symbol map and units**

| Symbol (code) | Meaning | Units / basis | Where |
| --- | --- | --- | --- |
| `x_i` | light-phase mole fractions, shape `(N, C)` | [-] mole | `DynamicExtraction.py:168`, `:519` (`x_light → x_i`) |
| `y_i` | heavy-phase mole fractions, shape `(N, C)` | [-] mole | `:170`, `:519` (`x_heavy → y_i`) |
| `u_int` | stage internal energy, `(N,)` | J (from `h` in J/mol × mol) | `:172`, `:569` |
| `temp` | stage temperature, `(N,)` | K | `:173` |
| `H_R` = `holdup_light` | light-phase holdup, constant in time, same every stage | mol | `:341`, `:532` (`res.mol_light`) |
| `H_E` = `holdup_heavy` | heavy-phase holdup, constant | mol | `:342`, `:533` (`res.mol_heavy`) |
| `L` = `light_flows` | light molar flow, `(N+1,)`, all entries = light inlet flow | mol/s | `:287-295` |
| `V` = `heavy_flows` | heavy molar flow, `(N+1,)`, all entries = heavy inlet flow | mol/s | `:288-299` |
| `k_ij` | `K_j = γ_light,j / γ_heavy,j` (default `k_fun`) | [-] | `:117-145`, `:400` |
| `m_ij` | `K / eff` | [-] | `:401` |
| `eff` | stage efficiency, default 1 | [-] | `:73`, `:107` |
| `h_light`, `h_heavy` | molar enthalpies, `basis='mole'` | J/mol | `:465-471` |

**Thermodynamic convention.** Liquid-liquid iso-activity, `x_j γ_light,j = y_j γ_heavy,j`, gives `y_j = K_j x_j` with `K_j = γ_light,j / γ_heavy,j`; that is exactly the default `k_fun` (`:145`) and the `eff = 1` limit of `:416`. `gamma_model` defaults to `'UNIQUAC'` (`:73`); with `'ideal'`, `γ = 1` (`Phases.py:521-522`) so all `K_j = 1`.

**Inlet-augmented arrays** (`:282-283`): `x_augm = [x_in; x_1 … x_N]`, `y_augm = [y_1 … y_N; y_in]`. Light enters at stage 1 and moves `n−1 → n`; heavy enters at stage `N` and moves `n+1 → n`. `x_in` comes from the stream mapped to `light_phase`, `y_in` from `heavy_phase` (`:277-278`, mapping set at `:517-529`).

**Residuals per stage `n`, component `j`** (`material_balances`, `:395-431`):

```text
differential (x-equation), :405-413, :427:
  (H_R + H_E·m_j) · dx_nj/dt = V·y_(n+1)j + L·x_(n−1)j − V·y_nj − L·x_nj        [mol/s]
  residual = RHS/(H_R + H_E·m_j) − ẋ_nj                                         [1/s]
algebraic (equilibrium), :416-417:
  0 = m_j · ( x_nj − (1 − eff)·x_(n−1)j ) − y_nj                                [-]
  eff = 1  ⇒  y_nj = K_j · x_nj
stage n ≥ 2 extra term (eff < 1 only), :420-424:
  dx_nj/dt += H_E·m_j·(1 − eff)/(H_R + H_E·m_j) · (dx/dt)_(n−1)j
```

The `div` factor comes from `d(H_R x + H_E y)/dt` with `y = m x`, `H_R`, `H_E`, `m` treated as constant in time (no `dm/dt` term). With `x_(n−1)` written explicitly, the algebraic row is a light-phase Murphree relation: `x_n − x_(n−1) = eff·(y_n/K − x_(n−1))`.

**What is (not) enforced.**

```text
∑_j of the flow numerator = V·∑y_(n+1) + L·∑x_(n−1) − V·∑y_n − L·∑x_n
  ⇒ summed over all stages: total moles in = total moles out (telescopes)
∑_j y_nj = ∑_j m_j·x_nj   (eff = 1)   — ∑x = ∑y = 1 needs ∑_j (m_j − 1)·x_nj = 0 and ∑x = 1; neither is imposed
∑_j dx_nj/dt = ∑_j num_j/(H_R + H_E·m_j)   — component weights differ, so ∑x is not held fixed
```

No residual in `material_balances` or `energy_balances` (`:433-485`) contains `∑_j x_nj − 1` or `∑_j y_nj − 1`. Per stage there are `2C + 2` states (`x` C, `y` C, `u_int`, `temp`) and `2C + 2` residuals (`dxij_dt` C, `equilibrium_alg` C, `duint_dt`, `temp_eqns`), so the system is square; closure is simply not among the equations.

**Initialization** (`initialize_model`, `:487-616`): a `BatchExtractor` flash (`Extractors.py:150-225`) supplies `x_light`, `x_heavy`, holdups; that flash solves a Rachford-Rice sum and rescales `x_1`, `x_2` to unit sum (`Extractors.py:175-179`, `:203-204`). The dynamic model then re-solves, per stage, `(H_R x + H_E y − mol_i)/H_R = 0` and `y = m·x` (stage 1: `y_1 = m·x_1` with no `x_in` term, `:590`; stages ≥ 2 use `x_(n−1)`, `:593`) with `scipy.optimize.root` (`:605`). Summing the first set gives only `H_R ∑x + H_E ∑y = H_R + H_E` if `res` fractions sum to 1, not each sum separately.

**Layout and other conventions**

| Item | Behavior | Where |
| --- | --- | --- |
| State vector | stage-major: `[x_1(C), y_1(C), u_1, T_1, x_2(C), …]`; unpacked by `reshape(-1, 2C+2)` | `:642-643`, `Commons.py:71-76` |
| Residual vector | same stage-major order (`column_stack(...).ravel()`) | `:359` |
| `alg_map` | built variable-major (`[x all stages, y all stages, u all, T all]`); flags: `x_i`, `y_i`, `temp` = `'alg'` (0), `u_int` = `'diff'` (1) | `:20-42`, `:168-174`, `:182` |
| `x_i` typed `'alg'` | yet its residual subtracts `ẋ` (`di_sdot['x_i']`) | `:168`, `:427` |
| Solver | `make_consistent('IDA_YA_YDP_INIT')`, `suppress_alg = True`; `yd0` = raw residuals from `unit_model(0, y0)` with `sdot=None` | `:645-654` |
| `k_fun` shape | called with full `(N, C)` arrays; `'ideal'` returns `(N, C)`; stage-wise support noted as tracked in #123 | `:399-400`, `Phases.py:522` |
| Temperatures | `temp_augm = [T_feed, T_1…T_N, T_solvent]` regardless of which stream is light | `:284-285` |
| Outlets | both outlet streams use stage `N` values (`x_i`, `y_i`, `temp`) and inlet flows | `:704-726` |
| In-place effects | `initialize_model` sets `target_states`, `fixed_vals`; `retrieve_results` appends `profiles_runs`, sets `result`, `Outlet`, `outputs`; `Inlet` setter merges `inlet ∣ self.inlets` (existing keys win) | `:227`, `:529-533`, `:699-737` |

## Compact trace

Illustrative toy (made-up numbers, not from the issue or tests): one stage, `C = 3`, `eff = 1`, constant `m`, steady state (`ẋ = 0`).

```text
inputs:  L = 6 mol/s, V = 4 mol/s
         x_in = [0.70, 0.20, 0.10]  (∑ = 1),   y_in = [0.05, 0.15, 0.80]  (∑ = 1)
         m    = [0.3, 2.5, 1.4]
steady:  0 = V·y_in + L·x_in − V·y − L·x,   y = m·x
      ⇒  x_j = (V·y_in,j + L·x_in,j) / (m_j·V + L)
x_1 = (0.20 + 4.20)/(1.2 + 6) = 4.4/7.2  = 0.61111
x_2 = (0.60 + 1.20)/(10  + 6) = 1.8/16   = 0.11250
x_3 = (3.20 + 0.60)/(5.6 + 6) = 3.8/11.6 = 0.32759      ∑x = 1.05120  (+5.1 %)
y   = m·x = [0.18333, 0.28125, 0.45862]                  ∑y = 0.92320  (−7.7 %)
total moles: in V∑y_in + L∑x_in = 10.000;  out V∑y + L∑x = 3.6928 + 6.3072 = 10.000 mol/s
component out-flows: L·x = [3.6667, 0.6750, 1.9655],  V·y = [0.7333, 1.1250, 1.8345] mol/s
```

Total molar flow balances exactly, while the light-phase fractions sum above 1 and the heavy-phase fractions below 1. With all `m_j = 1` (e.g. `'ideal'`) the toy gives `∑x = ∑y = 1`; with all `m_j` equal to some `m ≠ 1`, the total balance gives `∑x = (V + L)/(m·V + L) ≠ 1` (e.g. `m = 2`: `∑x = 10/14 = 0.714`). The issue's own example (`m = [0.4, 1.5, 1.1]`, `L = 10`, `H = 8`, `∑x = 1.0113`, `∑y = 0.9858`) cannot be re-derived because its `x_in`, `y_in` are not stated, and its `L`/`H` symbols may not map to this code's light/heavy labels.

## Risks and reviewer checklist

Reviewer checklist omitted by the experiment's rules (no tests or checks proposed). Key context and open questions:

- Scope: the issue is about the `DynamicExtractor` stage relations only. The sibling `BatchExtractor`/`ContinuousExtractor` flash does impose a sum condition and renormalizes (`Extractors.py:175-179`, `:203-204`).
- With UNIQUAC/UNIFAC, `K` depends on `x` and `y` (`:400`), so the issue's constant-`m` steady-state argument is a simplification; whether a converged nonideal run lands near unit sums is not decidable statically.
- `div` and the stage ≥ 2 correction neglect `dm/dt` (`:411`, `:421-424`), and for `eff < 1` stage 1 has no `d x_in/dt` term; these are modeling approximations separate from closure.
- Open: the issue says sums deviate "whenever the m_ij are not all equal"; in the constant-`m`, `eff = 1` toy, equal `m ≠ 1` also breaks closure (see trace). Which condition the issue intends is for the checker.
- Open: `k_fun` return shape. If it returns `(N, C)` with `N > 1`, `m_ij·…/div[1:]` (`(N, C)` with `(N−1, C)`, `:421`) and `y_eqns[0] = m_ij·xi[0]` (`:590`) would not broadcast; the comment at `:399` says stage-wise `K` is tracked in #123. Which shapes run in practice is unverified.
- Open: `alg_map` is variable-major while states are stage-major (`:36-42` vs `Commons.py:72`); for `N > 1` the `'diff'` flags would land on non-`u_int` slots. Also `x_i` is flagged algebraic despite having a time derivative (`:168`, `:427`). Effect on IDA initialization/error control is not determinable statically.
- Open: the issue calls the system "over-determined by one redundant component balance per phase"; by count the per-stage system is square (`2C+2` states and residuals). How to read that claim is for the checker.
- Open: whether `LiquidStream`/`LiquidPhase` renormalize non-unit `mole_frac` when outlets are built (`:724-726`); the constructor only warns when `∑ < 0.99` (`Phases.py:166-180`) and `__calcComposition` was not traced fully.
- Open: enthalpies are evaluated on non-normalized compositions (`:465-471`), and `temp_augm` pairs `T_feed` with `x_in` even when the light phase is the solvent (`:284-285`); impact on energy residuals not assessed.
- Open: outlet streams are built from stage `N` for both phases (`:704-721`), whereas in the balances the heavy phase leaves the cascade from stage 1 (`y_augm[:-1]` at `:407`). Whether stage indexing is intended this way was not resolved.

**Evidence** (snapshot `91f829dead`, static only):

- Read: `issue-30.md`; `pre/PharmaPy/DynamicExtraction.py` (full); `pre/PharmaPy/Commons.py:66-111`; `pre/PharmaPy/Phases.py:160-215, 250-280, 421-433, 513-532`; `pre/PharmaPy/Extractors.py:150-225, 340-372`.
- Arithmetic: plain `python3 -c` with the toy numbers above (no PharmaPy import).
