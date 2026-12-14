# Issue #21 brief: gas species balance in `Drying` (molar source in a mass-fraction ODE)

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` |
| Repository | PharmaPy, read-only snapshot `pre/` (no git history) |
| Checkout HEAD | unused; snapshot of commit `0f89b71999` (pre-fix) |
| Base / Merge-base / Head SHAs | base `0f89b71999`; no PR, no head |
| Baseline anchor | none: `repo-baseline.md` deliberately not read or created (blinded run) |
| Issue / PR links | Issue #21 (audit parent #17); siblings named in code: #20 (liquid, applied), #48 (energy) |
| Execution | not run (rules forbid running PharmaPy); static reading + pure-arithmetic check |
| CI on head | n/a |
| Verdict | Snapshot matches the issue's description: molar `N_i` divided by mass density is added to the time derivative of a gas mass fraction |

Line numbers: the issue cites `Drying_Model.py` lines 334/338/449; in this snapshot the same statements sit at `:326` (`transfer_gas`), `:330` (`dygas_dt`) and `:441` (`y_gas_init`).

## Plain-language intuition

A filter cake (solid particles wetted by solvent) sits in a dryer while warm gas is pushed down through it. Solvent evaporates from the wet particles into the gas, the gas carries the vapour downstream, and the model tracks, at each height in the cake, how much liquid is left (saturation), what the liquid and gas are made of, and two temperatures. A user reads the outputs to decide how long drying takes and when the outlet gas stops carrying solvent.

The evaporation rate is computed as moles of solvent per second per cubic metre of cake. The liquid side converts this to kilograms before removing it (that conversion is marked in the code as done for #20). The gas side does not: it divides the molar rate by the gas density in kg/m³ and adds the result to the rate of change of a mass fraction. The issue says this makes the gas gain a different amount of each solvent than the liquid loses, with the error depending on each species' molecular weight, so lighter solvents are over-weighted relative to heavier ones in the predicted gas composition.

## Mathematical and code delta

No `repo-baseline.md` is linked: none exists for this blinded run. All references are `PharmaPy/<file>:<line>` in the snapshot.

**Call path.** `Drying.solve_unit` (`Drying_Model.py:417`) builds `y0` and hands `unit_model` to CVode (`:553`, `:571`). `unit_model` (`:219`) unpacks states, computes `rho_gas` (`:248`) and `dry_rate` via `get_drying_rate` (`:203`, `:266`), then calls `material_balance` (`:274`, defined `:291`) whose gas block is `:314`-`:330`.

**State vector** (`:221`, `:225`-`:233`): reshaped to `(num_nodes, 3 + num_comp + num_volatiles)`; per node the columns are `S | y_gas (num_comp) | x_liq (num_volatiles) | T_gas | T_cond`. `num_comp = Liquid_1.num_species` (`:224`). `len_states = [1, num_y_gas, num_x_liq, 1, 1]` (`:430`). The derivative is assembled column-wise and flattened node-major (`:285`-`:289`).

| Quantity (code) | Units / basis | Shape | Source (`file:line`) |
| --- | --- | --- | --- |
| `satur` = S | liquid volume / pore volume | `(nodes,)` | `Drying_Model.py:227` |
| `y_gas` = w_i | gas **mass** fractions, species order = `Liquid_1.name_species` | `(nodes, n_sp)` | `:228`, init `Vapor_1.mass_frac` `:441`, index list `:129`, `:156` |
| `x_liq` | liquid **mass** fractions of volatiles only | `(nodes, n_vol)` | `:229`, init `Liquid_1.mass_frac` `:442`, `:453`/`:470` |
| `mw` | g/mol (= kg/kmol) | `(n_sp,)` | `ThermoModule.py:290` comment, `:161` (`/mw*1000` gives J/kg/K) |
| `k_y` | mol/(m²·s), constant 1e-3 | scalar | `Drying_Model.py:72` |
| `a_V` = μ₂(1−φ)/μ₃ | 1/m (m² per m³ bed); moments converted µm→m | scalar | `:523`, `Phases.py:1058`-`:1059` |
| `dry_rate` = N_i | **mol/(m³ bed·s)**; zero for supercritical species; clipped ≥ 0 | `(nodes, n_sp)` | `Drying_Model.py:209`, `:212`-`:215` |
| `pres_gas` | Pa, linear from `p_atm + ΔP` down by `ΔP` | `(nodes,)` | `:533`-`:537` |
| `mw_avg_gas` = ∑ w_i·MW_i | g/mol, weighted by **mass** fractions | `(nodes,)` | `:247` |
| `rho_gas` (`dens_gas`) | kg/m³, ideal gas P·M̄/(R·T)/1000 | `(nodes,)` | `:248`, `R = 8.314` `:29` |
| `rho_liq` | kg/m³, 1/∑(x_i/ρ_i) over volatiles | `(nodes,)` | `:249`-`:250` |
| `porosity` φ | bed void fraction | scalar | `:515` |
| `vel_gas` u | m/s, superficial (Darcy), divided by mean(S) | `(nodes,)` | `:243`-`:244` |
| `epsilon_gas` ε_g = φ(1−S) | gas volume / bed volume, floored at `eps` | `(nodes,)` | `:316`-`:317` |

**Drying rate (molar).** Liquid mass fractions are converted to mole fractions with `Liquid_1.mw` (`:189`-`:191`); `y*_i = γ_i·x_i·p_sat,i/P` (`:193`-`:199`); gas mass fractions are converted to mole fractions with `Vapor_1.frac_to_frac` (`:205`, `ThermoModule.py:410`-`:415`). Then:

```text
N_i = k_y · a_V · (y*_i − y_i)        [mol/(m²·s)]·[m²/m³] = mol/(m³·s)     (:209)
N_i ← max(N_i, 0);  N_i ← η(S or S_mass, x_liq) · N_i                     (:215, :263, :269)
```

**Liquid side (already mass-based, `:302`-`:312`).**

```text
Ṅm_i  = N_i · MW_i/1000                       [kg/(m³·s)]   (:304-:305)
dS/dt = −(∑ Ṅm_i) / (ρ_liq · φ)               [1/s]         (:306, :308)
dx_i/dt = −(1/S)·( Ṅm_i/(ρ_liq·φ) + x_i·dS/dt )             (:310-:312)
```

**Gas side as coded (`:320`-`:330`).**

```text
convection_i = −u · (w_i,k − w_i,k−1)/Δz / ε_g        [1/s]          (:320-:324; upwind, w_i,0 = inlet mass_frac)
transfer_i   = N_i / ε_g / ρ_g / (1 − S)              [mol/(kg·s)]   (:326)
correction_i = w_i / (1 − S) · dS/dt                   [1/s]          (:328)
dw_i/dt      = convection_i + transfer_i + correction_i               (:330)
```

`upwind_fvm` just prepends the inlet row to the node values (`SolidLiquidSep.py:55`-`:58`); `np.diff` then gives a backward difference (`Drying_Model.py:322`). The inlet is `inputs['mass_frac']` (`:297`), so the boundary condition is also a mass fraction.

**Textbook target (species mass balance in the gas, per m³ of bed).** With N_i per m³ bed and MW_i in kg/mol:

```text
∂(ε_g·ρ_g·w_i)/∂t + ∂(ρ_g·u·w_i)/∂z = N_i·MW_i                         [kg/(m³·s)]
∂(ε_g·ρ_g)/∂t     + ∂(ρ_g·u)/∂z     = ∑_j N_j·MW_j                      (total gas mass)
```

Dividing the species balance by ε_g·ρ_g, each source enters `dw_i/dt` as `N_i·MW_i/(ε_g·ρ_g)` with units 1/s, the form the issue quotes. In the coded line `:326` the numerator is `N_i` (mol, no MW_i), and the denominator carries an extra `(1 − S)` on top of the one inside ε_g (`:316`). The issue mentions the missing MW_i but not the extra `(1 − S)`. Per species, the coded value divided by the mass-basis value is `1/(MW_i[kg/mol]·(1 − S))`, so the error is not a common factor: it changes the ratios between species.

**Modes and defaults.** `eta_fun=None` gives η ≡ 1 (`:81`-`:82`). `mass_eta=True` switches η's first argument to a mass-based saturation (`:252`-`:256`). `return_terms=True` in `material_balance` returns the stub `1` (`:332`-`:335`). `supercrit_names` decides `idx_supercrit` (`:125`-`:127`) and, through it, `idx_volatiles` (`:423`-`:426`).

**In-place effects.** `x_liq[:, -2] = 0` (`:231`) and the `satur` clamp to `[eps, 1−eps]` (`:294`-`:295`) write into slices of `states_reord`, the reshaped solver state (`:225`). `self.dry_rate` is scaled in place (`:269`) and `self.rho_liq` is overwritten on every call (`:250`).

**Siblings on the same rate.** The energy balance also uses the molar `dry_rate`: it multiplies by mass-basis `cpg_mix` (`:349`-`:350`, `:365`) and by mass-basis latent heat (`:356`-`:357`, `:394`). The comment at `:302`-`:303` says gas and energy are "pending #21 and #48".

## Compact trace

Illustrative toy case (made-up, asymmetric). Three species: A (MW 46.07 g/mol), B (18.015 g/mol), supercritical N₂ (28.014 g/mol). One node: w = (0.05, 0.02, 0.93), N = (0.30, 0.12, 0) mol/(m³·s), φ = 0.45, S = 0.30, P = 111325 Pa, T_g = 320 K. Checked with plain `python3` arithmetic (no PharmaPy import).

```text
ε_g             = 0.45·(1 − 0.30)                         = 0.315
M̄ (code, :247)  = ∑ w_i·MW_i                              = 28.717 g/mol
M̄ (1/∑ w_i/MW_i, ideal-gas mixture molar mass)            = 28.254 g/mol
ρ_g (code, :248)= 111325/(8.314·320)·28.717/1000          = 1.2016 kg/m³

transfer as coded  N_i/(ε_g·ρ_g·(1−S))       A: 1.1323    B: 0.4529     [mol/(kg·s)]
mass-basis form    N_i·MW_i/(ε_g·ρ_g)        A: 0.03651   B: 0.005711   [1/s]
ratio coded / mass-basis = 1/(MW_i·(1−S))    A: 31.0      B: 79.3

A:B source ratio   coded 0.30/0.12 = 2.50      mass basis 2.50·46.07/18.015 = 6.39

Liquid loses   ∑ N_i·MW_i                     = 0.013821 + 0.002162 = 0.01598 kg/(m³·s)
Gas "gains"    ε_g·ρ_g·transfer_i = N_i/(1−S) = 0.4286 + 0.1714     (numbers in mol/(m³·s),
               added as if they were kg/(m³·s))
```

So in this toy case the gas-side source is roughly 31 to 79 times the mass-basis value, depending on the species. The A:B split also changes, from 6.39 on a mass basis to 2.50 as coded. The ε_g·ρ_g product cancels, so the size of the gap is set only by MW_i and S.

## Risks and reviewer checklist

Open questions and ambiguities (not resolved statically):

- **Extra `(1 − S)`.** `:326` divides by ε_g = φ(1−S) and then by `(1 − S)` again. The issue does not mention this, and nothing in the snapshot says whether the extra factor is intended.
- **`mw_avg_gas` basis.** `:247` weights `Vapor_1.mw` by mass fractions. The ideal-gas mixture molar mass is ∑ y_i·MW_i = 1/∑(w_i/MW_i), which `ThermoModule.getMolWeight` computes (`ThermoModule.py:316`-`:324`). So `ρ_g` on this path differs slightly from the ideal-gas mixture value (about 1.6% in the toy case). The issue does not raise this.
- **Total-mass term.** `correction_i` (`:328`) is a w_i·Ṡ/(1−S) term with ρ_g treated as constant in time. The snapshot has no term like `−w_i·∑_j N_j·MW_j/(ε_g·ρ_g)`, which would come from total gas continuity. Whether the model intends to neglect that term cannot be settled from the code.
- **Species ordering.** `y_gas` columns are indexed by `Liquid_1.name_species` (`:129`, `:156`), but `frac_to_frac` and `mw_avg_gas` use `Vapor_1.mw` (`:205`, `:247`). This assumes both phases load the same species list in the same order. Not checked, because the phase setup comes from user JSON.
- **Pressure units.** `p_sat` from `AntoineEquation` (`Phases.py:740`-`:749`) is `10**(A − B/(T+C))`. Its units depend on the user's Antoine constants and must match `pres_gas` in Pa (`:536`). This cannot be verified statically.
- **View vs copy.** The in-place writes at `:231` and `:294`-`:295` reach the solver's `y` only if `states.reshape` returns a view. That holds for a contiguous ndarray, but what Assimulo actually passes was not verified. Also unexplained: `x_liq[:, -2] = 0` zeroes the second-to-last volatile column, and the snapshot gives no reason for it.
- **`u` scaling.** `vel_gas` divides by the bed-wide `np.mean(satur)` (`:244`), not by the local S. This matters for the size of the convection term, against which the transfer term is compared.

Evidence (snapshot of commit `0f89b71999`, static):
- `PharmaPy/Drying_Model.py` (full), `PharmaPy/ThermoModule.py:105`-`:142`, `:284`-`:325`, `:401`-`:440`, `PharmaPy/Phases.py:506`-`:560`, `:740`-`:808`, `:1029`-`:1062`, `PharmaPy/SolidLiquidSep.py:35`-`:98`, `PharmaPy/Connections.py:127`-`:167`, `PharmaPy/MixedPhases.py` (grep only).
- Arithmetic: one `python3 -c` snippet with the toy numbers above.
