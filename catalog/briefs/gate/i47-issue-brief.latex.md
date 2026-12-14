# Issue #47 brief: crystallizer composition-residual basis (`basis='mass_frac'`)

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` |
| Repository | PharmaPy, static snapshot `pre/` (no git history, by design) |
| Checkout HEAD | unused; snapshot taken at commit `6a9f01c34f` (pre-fix code) |
| Base / Merge-base / Head SHAs | base `6a9f01c34f` / n/a / n/a (no PR) |
| Baseline anchor | none; `repo-baseline.md` deliberately not created (blinded experiment) |
| Issue / PR links | issue #47 (local text `issue-47.md`); no PR inspected |
| Execution | not run (experiment rule); static reading + pure-arithmetic/NumPy-semantics check |
| CI on head | n/a |
| Verdict | ODE composition state is always mass concentration $c$ [kg/m$^3$]. On `basis='mass_frac'`, MSMPR returns $dc/dt$ divided by $\rho_L$ (units 1/s), while Batch and Semibatch apply the same division to a detached array and return [kg/m³/s]. |

## Plain-language intuition

A crystallizer model tracks how much dissolved drug (and solvent) is in the liquid while crystals
nucleate and grow. Users pick `basis` because their kinetic fits (solubility curve, nucleation and
growth prefactors) were regressed against either mass concentration (kg per m³ of liquid) or mass
fraction (kg per kg of liquid). The integrator then advances the state vector in time, and each
derivative it receives is interpreted in that state's units per second.

The issue's maintainer decision says the liquid composition state is always stored in kg/m³,
whichever basis is chosen; `basis` only changes the number handed to the kinetics. In the pre-fix
code, MSMPR in `mass_frac` mode divides its composition rate by liquid density (order 1000 kg/m³)
before returning it. The integrator still reads that rate as kg/m³/s, so, against the issue's stated
contract, MSMPR liquid composition responds to feed and crystallization roughly $\rho_L$ times too slowly.
Batch and Semibatch contain the same division, but it is applied to a throwaway copy and has no
effect. So the three units disagree with one another on the same `basis` setting.

## Mathematical and code delta

No `repo-baseline.md` exists (not created, per experiment rules); everything below is cited at the
snapshot. Paths are relative to `pre/`; `C` = `PharmaPy/Crystallizers.py`.

| Step on the issue's path | Location | What the code does |
| --- | --- | --- |
| Store `basis` | `C:139-140`, `C:187` | docstring: `'mass_conc'` [kg/m**3] or `'mass_frac'` [kg/kg]; stored as `self.basis` |
| Declare liquid state | `C:434-437` | `states_di['mass_conc']`, `units 'kg/m**3'`, dim = species count, for every class and both bases |
| Declare volume state | `C:439-442` | `vol` [m³] for Batch/Semibatch only (not MSMPR) |
| Seed initial state | `C:1259`, `C:1266-1267`, `C:1283` | `init_liquid = Liquid_1.mass_conc.copy()`; append `Liquid_1.vol`; prepend solid states |
| RHS entry | `C:898`, `C:908-909`, `C:912`, `C:968` | unpack; `Liquid_1.updatePhase(mass_conc=...)`; set temp; densities; call `material_balances` |
| Kinetics input | `C:692-696` (moments), `C:807-811` (FVM) | `comp_kin = conc / rho_liq` if `mass_frac`, else `conc` |
| Growth inhibition | `C:705`, `C:822` | `alpha_fn(conc)` always receives [kg/m³], both bases |
| Balances | Batch `C:2154-2164`; MSMPR `C:3024-3033`; Semibatch `C:3505-3520` | see equations and table below |
| Every read of `basis` | `C:187, 692, 807, 1092, 2159, 2628-2638, 3028, 3515` | grep; no other conversion of the state or its derivative |

Governing balances (textbook solute + liquid inventory, constant $\rho_L$ within a step;
$\delta_i = 1$ for the target species, else 0; this is what the code implements):

Batch ($c_i$ in kg/m$^3$ of liquid, $V_L$ in m$^3$ of liquid, $R$ total crystal mass rate in kg/s):

$$
\frac{d(c_i V_L)}{dt} = -R\,\delta_i, \qquad \frac{dV_L}{dt} = -\frac{R}{\rho_L}
\;\Rightarrow\; \frac{dc_i}{dt} = -\frac{R}{V_L}\left(\delta_i - \frac{c_i}{\rho_L}\right) \quad [\text{kg m}^{-3}\,\text{s}^{-1}]
$$

MSMPR (per slurry volume $V$; $\tau^{-1} = Q/V$ in 1/s; $\varphi = 1 - k_v\mu_3$; $R$ in kg/m$^3$/s):

$$
\frac{dc_i}{dt} = \frac{1}{\varphi}\left[\tau^{-1}\left(c_{\text{in},i}\,\varphi_{\text{in}} - c_i\,\varphi\right) - R\left(\delta_i - \frac{c_i}{\rho_L}\right)\right] \quad [\text{kg m}^{-3}\,\text{s}^{-1}]
$$

Semibatch ($V$ liquid volume; $Q$ in m$^3$/s; $\rho_{\text{in}}$ inlet liquid density; $R$ in kg/s):

$$
\frac{dc_i}{dt} = \frac{1}{V}\left[\varphi_{\text{in}} Q\left(c_{\text{in},i} - c_i\frac{\rho_{\text{in}}}{\rho_L}\right) - R\left(\delta_i - \frac{c_i}{\rho_L}\right)\right], \qquad \frac{dV}{dt} = \frac{\varphi_{\text{in}} Q \rho_{\text{in}} - R}{\rho_L}
$$

Kinetics input on `mass_frac`, and a reference identity for a mass-fraction variable:

$$
x_i = \frac{c_i}{\rho_L}\ [\text{kg/kg}], \qquad w_i = \frac{c_i}{\rho} \;\Rightarrow\; \frac{dw_i}{dt} = \frac{1}{\rho}\frac{dc_i}{dt} - \frac{c_i}{\rho^2}\frac{d\rho}{dt}
$$

What each unit returns for the composition block (code facts):

| Unit | Rate computed | Order of operations | Returned on `mass_conc` | Returned on `mass_frac` |
| --- | --- | --- | --- | --- |
| Batch | `C:2155` | `dliq_dt = np.append(dcomp_dt, dvol_liq)` `C:2157`, then `dcomp_dt *= 1/rho_liq` `C:2159-2160`, then concatenate `dliq_dt` `C:2162` | kg/m³/s | kg/m³/s (division dead: `np.append` copies) |
| Semibatch | `C:3509` | append `C:3513`, divide `C:3515-3516`, concatenate `dliq_dt` `C:3518` | kg/m³/s | kg/m³/s (division dead) |
| MSMPR | `C:3026` | divide `C:3028-3029`, then concatenate `dcomp_dt` `C:3031` | kg/m³/s | 1/s (division live) |

Volume derivatives (`C:2154`, `C:3510-3511`) are [m³/s] on both bases. The issue states all three
composition residuals are meant to stay in [kg/m³/s] and names the MSMPR post-balance division as
part of the same defect; the dead Batch/Semibatch lines are the "detached conversions" it mentions.

Conventions a checker needs:

| Topic | Fact (`file:line`) |
| --- | --- |
| State order | population (`distrib` or `mu_n`), `mass_conc`, `vol` (non-MSMPR), then `temp`, `temp_ht` if integrated (`C:396-455`, `C:1283`, `C:1311`) |
| Species order | `Liquid_1.name_species` (`C:311`, `C:434-436`); target `target_ind` from `target_comp` (`C:318`); `kron_jtg` one-hot (`C:326-327`) |
| $R$ basis | Batch/Semibatch: total [kg/s], kinetics called with `vol=vol_slurry` (`C:2144-2149`, `C:3486-3494`); MSMPR: [kg/m³/s], default `vol=1` (`C:3005-3010`; docstring `C:670-672`) |
| `vol` argument | Batch/Semibatch: liquid volume state (`C:2110`, `C:3442`); MSMPR: slurry volume, not a state (`C:2966`) |
| Moments | raw solver lengths in µm (`C:1235-1247`); MSMPR per slurry m³; `phi = 1 − kv·mu_n[3]` uses SI `mu_n` (`C:3021`, `C:916-919`) |
| $\rho_L$ in balances | `Slurry.getDensity(temp)` → `[Liquid_1.getDensity(temp), Solid_1...]` (`C:912`, `MixedPhases.py:231-243`) |
| $\rho_L$ at kinetics boundary | `Liquid_1.getDensity()` with stored temp set at `C:909` (`Phases.py:522-534`) |
| Density model | $\rho_{\text{mix}} = 1/\sum_j (w_j/\rho_j)$ (`ThermoModule.py:412`); `Liquid_1.mass_frac` $= c_i/\sum_j c_j$ (`ThermoModule.py:775-776`) |
| Defaults | `basis='mass_conc'` for Batch, MSMPR, Semibatch (`C:1844`, `C:2447`, `C:3391`); class docstrings spell options `'massfrac', 'massconc'` (`C:1834`, `C:2437`, `C:3383`) |
| Analytical sensitivities | `set_ode_problem` raises unless Batch, moments, `rad=0`, `basis=='mass_conc'`, prescribed T (`C:1091-1096`); `jac_states` conc block documented [1/s] for concentration states (`C:1878`, `C:1991`) |
| In-place writes | `dcomp_dt *= ...` acts on a fresh local array (no input mutated). `updatePhase` may store the passed array by reference (`Phases.py:48`, `Phases.py:478-481`); with a solvent index, `mass_conc_to_frac` overwrites the solvent entry in place (`ThermoModule.py:757-773`) |

Docstrings that disagree with each other: `unit_model` says composition is "[kg/kg] for mass_frac"
(`C:868-871`), against `kg/m**3` metadata (`C:434-437`); Batch/Semibatch say the rescaling "never
reaches the returned array (tracked in issue #47)" (`C:2131-2134`, `C:3463-3466`); MSMPR documents
"[1/s] when basis == 'mass_frac'" (`C:2975-2976`); `solve_steady_state` documents `final_fn` as
[kg/kg/s] on `mass_frac` (`C:2523-2525`, `C:2556-2557`) and takes it from `material_balances`
(`C:2921-2930`). `CrystKinetics` docstrings say inputs are [kg/m**3] (`Kinetics.py:1366`) but also
that prefactors must match the selected basis (`Kinetics.py:1110-1111`).

## Compact trace

Illustrative made-up numbers, two species (target A, solvent S), $\rho_L = 1040$ kg/m$^3$ (chosen
independently of $\sum_j c_j$), $c = [130, 870]$ kg/m$^3$, $\delta = [1, 0]$.

```text
Batch:  R = 2.0e-3 kg/s, V_L = 4.0e-3 m³ → R/V_L = 0.5 kg/m³/s
  dc_A/dt = −0.5·(1 − 130/1040) = −0.5·0.875     = −0.4375   kg/m³/s
  dc_S/dt = −0.5·(0 − 870/1040) = +0.5·0.83654   = +0.41827  kg/m³/s
  dV_L/dt = −2.0e-3/1040                          = −1.923e-6 m³/s
  returned on mass_frac: same three numbers (C:2157 copy precedes C:2159-2160)
  dead value of dcomp_dt after C:2160: [−4.207e-4, +4.022e-4]

MSMPR:  Q/V = 1e-4/0.05 = 2e-3 1/s, φ = 0.9, φ_in = 1, c_in = [150, 850], R = 0.05 kg/m³/s
  A: (1/0.9)·[2e-3·(150 − 117) − 0.05·0.875]   = (0.066 − 0.04375)/0.9 = +0.024722 kg/m³/s
  S: (1/0.9)·[2e-3·(850 − 783) + 0.05·0.83654] = (0.134 + 0.04183)/0.9 = +0.195363 kg/m³/s
  returned on mass_frac (÷1040, C:3028-3029):  [+2.3771e-5, +1.8785e-4]
  integrator reads these as kg/m³/s on the c state (C:434-437, C:1259)
  over 60 s: Δc ≈ [+1.483, +11.72] kg/m³ (mass_conc) vs [+0.00143, +0.01127] (mass_frac)

Kinetics input on mass_frac (both units): c/ρ_L = [0.12500, 0.83654] kg/kg
Ratio of MSMPR returned rates, mass_frac : mass_conc = 1/ρ_L ≈ 9.6e-4, same for every species.
```

NumPy semantics checked with typed-in arrays: `np.append` returns a copy, so a later `*=` on the
source does not change it; `np.asarray(view, dtype=float)` on a float view returns the same object.

## Risks and open questions

- MSMPR `solve_steady_state` reports `final_fn` straight from `material_balances` (`C:2921-2930`),
  so on `mass_frac` its residual carries the same $1/\rho_L$ factor; its root solve itself works in
  [kg/m³] with a `concentration_scale` (`C:2637-2638`, `C:2696-2722`).
- `retrieve_results` computes reported supersaturation from `get_solubility(temp, mass_conc)` in
  [kg/m³] regardless of `basis` (`C:2327-2329`), while on `mass_frac` the kinetics call solubility
  with [kg/kg] input (`Kinetics.py:1402` via `C:694`). Whether solubility coefficients are expected in
  kg/kg on that basis is not settled statically.
- $c_i/\rho_L$ equals $w_i = c_i/\sum_j c_j$ only if $\sum_j c_j/\rho_j = 1$ (from `ThermoModule.py:412`, `:775-776`);
  that closure is enforced only when a solvent index is declared (`ThermoModule.py:764-773`).
  Without it the kinetics input on `mass_frac` is $w_i \sum_j (c_j/\rho_j)$, not exactly the stored fraction.
- Whether `self.Liquid_1` is the same object as `self.Slurry.Liquid_1` (suggested by
  `Phases.py:88`) determines whether the two $\rho_L$ evaluations are bit-identical; not traced fully.
- `unit_model` receives NumPy views of the solver state (`Commons.py:121-123`); whether the solver
  hands a fresh array each call (relevant to the in-place solvent write) is solver-side, not verified.
- The issue cites Batch analytical Jacobians "written for concentration-state residuals"; in the
  snapshot the analytical path is blocked for `mass_frac` at `C:1091-1096`, so it is reachable on that
  basis only by direct calls to `jac_states`/`jac_params`.
- Energy balances do not read `basis` (grep list above); their use of `mass_conc` was not audited.

Evidence (static, snapshot `6a9f01c34f`): read `issue-47.md`; `pre/PharmaPy/Crystallizers.py`
(lines 86-480, 640-1000, 1060-1135, 1225-1312, 1802-2330, 2488-2570, 2636-2640, 2685-2725, 2918-2978, 2934-3034,
3402-3521); `pre/PharmaPy/Phases.py` (26-52, 80-92, 387-534); `pre/PharmaPy/ThermoModule.py`
(400-420, 701-790); `pre/PharmaPy/MixedPhases.py` (231-261); `pre/PharmaPy/Kinetics.py`
(1098-1150, 1357-1403); `pre/PharmaPy/Commons.py` (118-138); grep of `pre/tests` for `mass_frac`. Arithmetic via `python3 -c`.
