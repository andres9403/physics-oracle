# Issue #81 brief: Drying gas balance, Darcy velocity, and single-node init

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` |
| Repository | PharmaPy (snapshot directory `pre/`, no git history) |
| Checkout HEAD | unused; snapshot of commit `58bbe0ff56` (pre-fix) |
| Base / Merge-base / Head SHAs | `58bbe0ff56` / n.a. / n.a. (no PR) |
| Baseline anchor | none; no `repo-baseline.md` used or created (blinded run) |
| Issue / PR links | Issue #81 (text supplied locally); no PR |
| Execution | not run (by rule); static reading + pure-arithmetic check used |
| CI on head | n.a. |
| Verdict | All three code patterns the issue describes are present in the snapshot, at line numbers shifted about +52 to +77 from the ones the issue cites (map below) |

## Plain-language intuition

After filtration, a wet crystal cake sits on a filter and warm gas is pushed down through it under a pressure drop. Liquid trapped in the pores evaporates into the gas and is carried out the bottom. PharmaPy's `Drying` unit integrates that transient on a 1-D axial grid: per node it tracks liquid saturation, gas and liquid compositions, and gas and solid temperatures. Users read off drying time, moisture profiles, and outlet gas composition.

The issue makes three claims. (1) The gas flow rate through the cake ignores how much of the pore space is blocked by liquid: the code computes a relative-permeability factor and then never uses it, and divides instead by the cake-average saturation. (2) The source term that adds evaporated vapour to the gas composition has one more `1/(1−S)` factor than the gas-phase accumulation term elsewhere in the same model. (3) When the cake is given as one uniform node, the initial state vector is built without the solid-temperature column, so its width does not match what the right-hand side expects. Claims (1) and (2) bias every node's gas composition and temperature; claim (3) breaks start-up.

## Mathematical and code delta

No `repo-baseline.md` exists for this run. Paths are relative to the snapshot root. The issue's line numbers come from an older revision:

| Issue cites | Snapshot location | Content |
| --- | --- | --- |
| 225 | `PharmaPy/Drying_Model.py:277` | `states.reshape(-1, 3 + num_comp + num_volatiles)` |
| 239-244 | `PharmaPy/Drying_Model.py:291-296` | `sat_red`, `k_ra`, commented k_ra line, active `vel_gas` |
| 324, 332, 334, 336 | `PharmaPy/Drying_Model.py:400, 408, 410-411, 413` | `epsilon_gas`, `convection`, `transfer_gas`, `total_mass_correction` |
| 362, 387 | `PharmaPy/Drying_Model.py:439, 464` | `denom_gas`, `conv_term` (energy) |
| 463-475 | `PharmaPy/Drying_Model.py:537-552` | uniform-composition init branches |
| 520, 575 | `PharmaPy/Drying_Model.py:597, 652` | `k_perm`, first `model(0, y0)` call |

**Call path.** `Drying.solve_unit` (`:502`) builds `states_prev` (`:537-570`), sets `k_perm`, `a_V`, `dPg_dz`, `pres_gas`, `s_inf` (`:597-632`), calls `unit_model` once (`:652`), then passes it to CVode as the RHS (`:638`, `:656`). `unit_model` (`:254`) computes `vel_gas` (`:295`), `rho_gas` (`:300`), the mass-basis `dry_rate` (`:318-323`), then calls `material_balance` (`:345`) and `energy_balance` (`:425`).

**Defect 1: Darcy gas velocity.** Textbook two-phase Darcy (superficial gas velocity) with Kozeny–Carman permeability:

```text
u_g = k · k_rg(S_e) · (ΔP/L) / μ_g                 [m/s]
k   = 1 / (α · ρ_s · (1 − ε))                      [m²]   (Drying_Model.py:597)
α   = Σ_j φ_j · 180 (1 − ε) / (ε³ x_j² ρ_s)          [m/kg] (MixedPhases.py:572-597, x in m)
S_e = max(0, (S − S_∞)/(1 − S_∞))                   (Drying_Model.py:291-292)
k_rg = (1 − S_e)² · (1 − S_e^1.4)                    (Drying_Model.py:293; unused)
code: u = (ΔP/L) / (α μ_g ρ_s (1 − ε)) / mean_z(S)  = k (ΔP/L)/μ_g / mean_z(S)   (:295-296)
```

`k_rg` has the Brooks–Corey non-wetting form `(1−S_e)²(1−S_e^((2+λ)/λ))`; exponent 1.4 corresponds to λ = 5. `k_rg → 0` as `S_e → 1` and `→ 1` as `S_e → 0`. The active line has no `k_ra` and a factor `1/mean(S)` that is a *scalar over all nodes* (`np.mean(satur)`), while `visc_gas` is per node, so `vel_gas` has shape `(num_nodes,)`. The commented line `:294` is the `k_perm·k_ra·dPg_dz/visc_gas` form. `vel_gas` is used at `:408` (y convection), at `:464` (energy convection), and goes into `energy_balance` via `:333`. Contrary to the issue's item 1, it does **not** appear in the `transfer_gas` denominator (`:410-411`).

**Defect 2: gas species source.** Textbook mass balance for species `i` in the gas pores (mass fraction `y_i`, `ε_g = ε(1−S)`, `N_i` in kg per m³ bed per s):

```text
∂(ε_g ρ_g y_i)/∂t + ∂(u ρ_g y_i)/∂z = N_i
expanded with ρ_g, u treated as locally constant:
  ∂y_i/∂t = −(u/ε_g) ∂y_i/∂z + N_i/(ε_g ρ_g) + y_i (∂S/∂t)/(1 − S)
code (:408-415):
  convection            = −u · dy/dz / ε_g                   (:408)
  transfer_gas          = N_i / ε_g / ρ_g / (1 − S)          (:410-411)
  total_mass_correction = y_i / (1 − S) · dS/dt              (:413)
```

So the code's source carries `1/(ε (1−S)² ρ_g)`, while the single-`(1−S)` coefficient `ε_g ρ_g` appears in `denom_gas = c_v,g ε_g ρ_g` (`:438-439`). The liquid side uses the same constant-density expansion consistently: `dS/dt = −ΣN/(ρ_l ε)` (`:392`), `dx_i/dt = −(1/S)(N_i/(ρ_l ε) + x_i dS/dt)` (`:394-396`). The expanded form above leaves out the total-gas continuity (`ΣN` added to the gas mass), so it is one modelling choice, not the only valid one.

**Defect 3: single-node init.** In `if x_liq_init.ndim == 1` (`:537`), when `len(satur_init) == 1`, the else-branch builds `(satur_init, y_gas_init, x_liq_init, temp_gas_init)` (`:549`) without `temp_cond_init`. Width is `w = 2 + num_comp + num_volatiles`, tiled to `(num_nodes, w)` (`:552`). The sibling branch (`:541-545`) and the 2-D branch (`:565-567`) both include `temp_cond_init`. `unit_model` reshapes to width `w+1` (`:277`). Because `gcd(w, w+1) = 1`, `num_nodes·w` is divisible by `w+1` only when `num_nodes` is a multiple of `w+1`. Otherwise `reshape` raises; if it is a multiple, it yields `num_nodes·w/(w+1)` rows with shifted columns. `:587` slices `states_prev` before the reshape and does not fail.

**Units and basis on the path**

| Quantity | Units / basis (`file:line`) |
| --- | --- |
| `satur` S | pore-volume liquid fraction, 0-1, per node (`MixedPhases.py:533-535`) |
| `y_gas`, `x_liq` | **mass** fractions; `y_gas` all `num_comp` species, `x_liq` volatiles only (`Drying_Model.py:156-160, 210-213`) |
| `dry_rate` | molar `k_y a_V (y* − y)` in mol/m³/s, `y` as mole fractions (`:223-227`); times `mw/1000` → kg/m³/s (`:250-252, 322`); clipped ≥ 0 (`:233`) |
| `k_y` | 1e-3 mol/(s·m²) (`:72`); `a_V = μ₂(1−ε)/μ₃` m²/m³, no explicit shape factor (`:608`) |
| `rho_gas` | `P/(R T)·MW_avg/1000` kg/m³, per node; `pres_gas` is linear top→bottom (`:300, 621`) |
| `rho_liq` | `1/Σ(x_i/ρ_i)` over volatiles, recomputed each RHS call, stored on `self` (`:301-302`) |
| `dPg_dz` | (ΔP − ΔP_medium)/L Pa/m, constant in time; split uses single-phase cake resistance `α ρ_s (1−ε) L` (`:613-620`) |
| `visc_gas` | Wilke mixing of JSON `visc_gas` (`ThermoModule.py:342-372`); unit of the JSON values not verified |
| `y*` | `γ x p_sat / P` with `x` converted to mole fractions (`Drying_Model.py:188-201`) |
| `s_inf` | `0.155(1 + 0.031 Ca^−0.49)`, volume-weighted (`SolidLiquidSep.py:99-131`) |

**Conventions.** Per-node state layout is `[S, y_gas(num_comp), x_liq(num_volatiles), T_gas, T_cond]` (`:145-146, 277-285`). Species order is `Liquid_1.name_species` (`:124-129`); volatiles are the indices not in `supercrit_names` (`:508-511`). Grid: node 0 is the top (inlet, highest `pres_gas`); upwind ghost value is the inlet composition (`SolidLiquidSep.py:55-58`, `Drying_Model.py:404`). **In-place mutation:** `states_reord` is a reshape (view) of the state vector, and `x_liq[:, -2] = 0` (`:283`) and the saturation clip to `[eps, 1−eps]` (`:381-382`) write into it. The clip runs *after* `vel_gas` (`:295`), so Darcy sees unclipped `S` while energy sees clipped `S`. `Cake(saturation=None)` defaults to `ones(len(z_external))` (`MixedPhases.py:549-550`), so the single-node branch needs an explicit length-1 saturation.

## Compact trace

Illustrative made-up numbers, checked with plain Python arithmetic (no PharmaPy). Take 3 nodes, `S = [0.95, 0.60, 0.30]`, `S_∞ = 0.155`, `α = 1e10 m/kg`, `ρ_s = 1500 kg/m³`, `ε = 0.4`, `μ_g = 1.8e-5 Pa·s`, `ΔP/L = 5e6 Pa/m`.

```text
k = 1/(1e10 · 1500 · 0.6)       = 1.111e-13 m²
k (ΔP/L)/μ_g                    = 0.03086 m/s       (single-phase Darcy)
mean(S) = 0.6167  ⇒  1/mean(S) = 1.6216  ⇒  code u = 0.05005 m/s at every node (μ_g equal)
node   S     S_e     k_rg        k k_rg ΔP/(L μ)   code / k_rg-form
0      0.95  0.9408  2.90e-4     8.95e-6 m/s       5659
1      0.60  0.5266  0.1328      4.10e-3 m/s       12.2
2      0.30  0.1716  0.6281      1.94e-2 m/s       2.58
uniform-S limits of 1/S vs k_rg:  S=0.999 → 1.001 vs 0.0 ; S=0.5 → 2.0 vs 0.250 ;
                                  S=0.2 → 5.0 vs 0.882 ; S=S_∞=0.155 → 6.45 vs 1.0
```

Gas source at one node: `N = 2e-3 kg/(m³·s)`, `ε = 0.4`, `S = 0.9`, `ρ_g = 1.2 kg/m³`.

```text
N/(ε(1−S)ρ_g)          = 2e-3/(0.04 · 1.2)   = 0.0417 s⁻¹
code: same /(1 − S)    = 0.0417/0.1          = 0.417 s⁻¹    (factor 1/(1−S) = 10)
factor 1/(1−S) at S = 0.95, 0.60, 0.30:  20, 2.5, 1.43
```

Init width, with `num_comp = 3`, `num_volatiles = 2`: `w = 7`, so RHS expects 8 columns. `num_nodes = 50` gives 350 elements, 350/8 = 43.75, and `reshape` raises. `num_nodes = 40` gives 280/8 = 35 rows, so the reshape succeeds but the columns are misaligned.

## Risks and reviewer checklist

Per this run's scope, there is no checklist (no checks or fixes are proposed). These are the open questions and coupling risks:

- **Line drift.** The issue's line numbers and some of its wording describe an older revision. For example, the snapshot already converts `dry_rate` to a mass basis before `material_balance` (`:317-323`), which bears on the issue's reference to #21.
- **`vel_gas` consumers.** The issue lists the `transfer_gas` denominator as a consumer. In the snapshot `vel_gas` reaches only y-convection (`:408`) and energy convection (`:464`).
- **Saturation floor.** The issue says `mean(S)` floors near `S_∞ ≈ 0.155`. Statically, `S` is clipped only at `eps` (`:381`), and with the default `eta_fun ≡ 1` (`:81-82`) nothing in the snapshot explicitly stops drying at `S_∞`. The real floor depends on `eta_fun` and the run.
- **`s_inf` input units.** `get_sat_inf` receives `Solid_1.x_distrib` unscaled (`Drying_Model.py:625`, `* 1e-6` commented out). `Cake.get_alpha` scales the same array by `1e-6` (`MixedPhases.py:576`), which suggests µm. If so, `Ca` is about 1e12 too large and `S_∞` collapses to about 0.155. That changes `S_e` and `k_rg`.
- **Unverified property units.** `p_sat` from `10^(A − B/(T+C))` (`ThermoModule.py:510-519`) has to be in Pa to match `P` in `y*` (`Drying_Model.py:199`), and the JSON `visc_gas` units were not checked. Both depend on data files that were not read.
- **Gas-balance form.** Whether the intended gas balance includes total-gas continuity (a `−y_i ΣN/(ε_g ρ_g)` term) or the code's `+y_i Ṡ/(1−S)` term is a modelling choice the snapshot does not document.
- **Related terms outside #81.** `dTg_dz` already contains `ε_g ρ_g` before `conv_term` multiplies by `ρ_g` again (`:462-464`, cf. #37). The latent heat is multiplied by 2 (`:479`, cf. #24). `x_liq[:, -2] = 0` (`:283`, cf. #42). All three couple into any transient comparison.
- **CVode state mutation.** Whether CVode hands `unit_model` a buffer whose in-place edits persist could not be determined statically.

**Evidence** (snapshot `58bbe0ff56`, static): read `issue-81.md`; `PharmaPy/Drying_Model.py:1-660`; `PharmaPy/MixedPhases.py:521-600`; `PharmaPy/SolidLiquidSep.py:32, 55-131`; `PharmaPy/Phases.py:792-809`; `PharmaPy/ThermoModule.py:326-372, 510-545`. Commands: `sed`/`grep` over the snapshot, and `python3 -B -c` for the arithmetic above.
