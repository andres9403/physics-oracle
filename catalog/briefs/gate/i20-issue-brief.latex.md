# Issue #20 brief: drying saturation balance, molar rate ÷ mass density

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` |
| Repository | PharmaPy (snapshot, no git history) |
| Checkout HEAD | unused; static snapshot `pre/` of commit `4098d77661` |
| Base / Merge-base / Head SHAs | base `4098d77661` (pre-fix); no PR, no head |
| Baseline anchor | none; `repo-baseline.md` deliberately not created or read (blinded run) |
| Issue / PR links | Issue #20 (local copy `issue-20.md`); no PR |
| Execution | not run (blinded: no PharmaPy import); static reading + pure-arithmetic check |
| CI on head | n/a |
| Verdict | Code at the cited lines matches the issue's description: `dsat_dt` divides a molar volumetric rate by a mass density; the same `dry_rate` also feeds `dxliq_dt` |

## Plain-language intuition

A filter cake leaves the filter wet: solid particles with solvent filling part of the pore space. The dryer
model blows gas through the cake and tracks, at each axial slice, how full the pores still are (the liquid
*saturation* $S$, a volume fraction of the pore space), the liquid and gas compositions, and the gas and
solid temperatures. The evaporation rate sets how fast $S$ falls, so it controls the whole drying time
curve and when the cake is predicted to be dry.

The issue reports that the evaporation rate is computed in **moles** per second per cubic metre, while the
equation that turns it into a loss of liquid volume divides by the liquid density in **kilograms** per
cubic metre. A mole is not a kilogram, so the predicted rate of change of $S$ is off by a factor equal to
one over the molar mass of the evaporating solvent mixture (in kg/mol). For typical solvents that factor is
about 10 to 60, so by the issue's dimensional argument the model drains the cake far too fast. The size of
the error also changes with composition, so it is not just a uniform change of time scale.

## Mathematical and code delta

No baseline card was used (blinded run). All references are into `pre/PharmaPy/` at `4098d77661`.

**Call path.** `Drying.solve_unit` (`Drying_Model.py:425`) builds the initial state and hands
`Drying.unit_model` (`Drying_Model.py:219`) to CVode (`Drying_Model.py:561`, `:579`, `:597`).
`unit_model` calls `get_drying_rate` (`:266`, defined `:203`), which calls `get_y_equilib` (`:206`,
defined `:188`), then `material_balance` (`:274`, defined `:291`) and `energy_balance` (`:278`).

**Textbook target (pore-volume liquid balance).** Let $\varepsilon$ be cake porosity, $S$ saturation,
$\rho_L$ liquid mass density, $w_i$ liquid mass fraction, $N_i$ molar evaporation rate per cake volume,
$M_i$ molar mass. Liquid mass per cake volume is $\varepsilon S\rho_L$. With $\rho_L$ treated as constant
over a step:

$$
\frac{d(\varepsilon S\rho_L)}{dt}=-\sum_i N_i M_i\ \left[\tfrac{\text{kg}}{\text{s}\,\text{m}^3}\right],\qquad
\frac{dS}{dt}=-\frac{\sum_i N_i M_i}{\rho_L\,\varepsilon}\ \left[\text{s}^{-1}\right]
$$

$$
\frac{d(\varepsilon S\rho_L w_i)}{dt}=-N_i M_i\ \Rightarrow\ \frac{dw_i}{dt}=-\frac{1}{S}\left(\frac{N_i M_i}{\rho_L\,\varepsilon}+w_i\frac{dS}{dt}\right),\qquad
\left[\tfrac{\text{mol}}{\text{s}\,\text{m}^3}\right]\left[\tfrac{\text{kg}}{\text{mol}}\right]\Big/\left[\tfrac{\text{kg}}{\text{m}^3}\right]=\left[\text{s}^{-1}\right]
$$

**What the code computes now.**

$$
N_i=\max\!\left(0,\;k_y\,a_V\,(y_i^*-y_i)\right)\cdot\eta(S_\eta,w)\quad(\texttt{:209},\ \texttt{:215},\ \texttt{:269}),\qquad
\rho_L=\Big(\sum_{i\in\text{vol}}\frac{w_i}{\rho_i}\Big)^{-1}\quad(\texttt{:249-250})
$$

$$
\frac{dS}{dt}\Big|_{\text{code}}=-\frac{\sum_i N_i}{\rho_L\,\varepsilon}\quad(\texttt{:302},\ \texttt{:305}),\qquad
\frac{dw_i}{dt}\Big|_{\text{code}}=-\frac{1}{S}\left(\frac{N_i}{\rho_L\,\varepsilon}+w_i\frac{dS}{dt}\Big|_{\text{code}}\right)\quad(\texttt{:307-309})
$$

Dimensions of the code's $dS/dt$: $[\text{mol}/(\text{s}\,\text{m}^3)]/[\text{kg}/\text{m}^3]=[\text{mol}/(\text{kg}\,\text{s})]$.
The code's structure matches the textbook mass balance term by term if $N_i$ were a **mass** rate; the
issue's point is that `get_drying_rate` produces a **molar** rate, and no $M_i$ appears between `:209` and
`:305`.

| Quantity (code name) | Units / basis | Evidence (`path:line`) |
| --- | --- | --- |
| `k_y` | $10^{-3}$ mol/(s·m²), scalar, mole-fraction driving force | `Drying_Model.py:72` (comment) |
| `a_V` | $\mu_2(1-\varepsilon)/\mu_3$, m² per m³ **cake** (bed) volume | `Drying_Model.py:531`; moments in $\text{m}^k$ via $10^{-6k}$ at `Phases.py:1058-1059` |
| `y_equil` ($y_i^*$) | mole fraction, $\gamma_i x_i p_{\text{sat},i}/p_{\text{gas}}$; $\gamma=1$ by default (`method='ideal'`) | `Drying_Model.py:195-199`; `Phases.py:459`, `:467-468` |
| `y_volat` ($y_i$) | gas **mole** fraction, converted from mass fraction state | `Drying_Model.py:205`, `:208`; `ThermoModule.py:410-415` |
| `dry_rate` ($N_i$) | mol/(s·m³ cake); zero for supercritical species; negative values set to 0 | `Drying_Model.py:209-215` |
| `plot_rates` label | code itself labels drying rate $\text{mol}_i\,\text{s}^{-1}$ | `Drying_Model.py:715`, `:721` |
| `Liquid_1.rho_liq` | pure-component mass density, kg/m³ (database, T-independent) | `ThermoModule.py:286`, `:290`; e.g. `data/evaporator/props_nitrogen.json:12` |
| `self.rho_liq` (`dens_liq`) | mixture mass density kg/m³, ideal volume additivity over volatiles, shape `(num_nodes,)` | `Drying_Model.py:249-250`, `:300` |
| `self.porosity` ($\varepsilon$) | dimensionless, from `CakePhase.porosity` | `Drying_Model.py:508`, `:523` |
| `saturation` ($S$) | dimensionless, pore-volume basis; `units: ''` | `Drying_Model.py:153-155`; $\varepsilon(1-S)$ gas fraction at `:324` |
| `mw` arrays ($M_i$) | stored in **g/mol** (kg/kmol), not kg/mol | `Phases.py:238` (`moles·mw/1000` → kg); `ThermoModule.py:290`; `props_nitrogen.json:5` (`28.0134`) |
| `dens_gas` / `rho_gas` | kg/m³ from $P\bar{M}/(RT)/1000$ | `Drying_Model.py:247-248` |

**Conventions a checker needs.**

- State layout, node-major: `states.reshape(-1, 3 + num_comp + num_volatiles)`; each row is
  `[S | y_gas (num_comp mass fracs, all species) | x_liq (num_volatiles mass fracs) | T_gas | T_cond]`
  (`Drying_Model.py:221`, `:225-233`). Derivatives come back the same way via `column_stack(...).ravel()` (`:285-289`).
- Species order follows `Liquid_1.name_species` (`:124`, `:129`). `idx_supercrit` comes from
  `supercrit_names` (`:125-127`); `idx_volatiles` is a Python list of the remaining indices in order (`:431-434`).
- `x_liq` and `y_gas` states are **mass** fractions (`:449-450`); `get_y_equilib` converts `x_liq` to mole
  fractions with `mw[idx_volatiles]` (`:189-191`), and `get_drying_rate` converts `y_gas` (`:205`).
- All per-node quantities are 1-D arrays of length `num_nodes`; `dry_rate` is `(num_nodes, num_comp)`,
  `dry_rate.T[idx_volatiles]` is `(num_volatiles, num_nodes)` (`:212-213`, `:308`).
- `sum_dry = dry_rate.sum(axis=1)` sums over all species; supercritical columns are zero (`:212-213`, `:302`).
- `eta_fun` default returns ones (`:81-82`); `mass_eta=True` switches the limiter argument to a mass-fraction
  saturation that uses `self.rho_liq` (`:252-256`). The limiter scales `self.dry_rate` in place (`:269`).
- In-place edits: `x_liq[:, -2] = 0` (`:231`) and the `satur` clipping to $[\epsilon_{\text{mach}},1-\epsilon_{\text{mach}}]$ (`:294-295`) write
  into slices of `states`; `self.rho_liq` and `self.dry_rate` are overwritten on every RHS call (`:250`, `:266`).
- `solve_unit` computes a separate local `rho_liq` via `getDensity` (`:515-516`) used only for `s_inf`
  (`:553-555`); assignment to `self.rho_liq` there is commented out (`:521`).

## Compact trace

Illustrative toy numbers (not from a fixture), one node, two volatiles, asymmetric on purpose.
Molar masses are written in kg/mol here; the code's `mw` arrays hold g/mol.

- Inputs: $N=(0.30,\,0.05)$ mol/(s·m³ cake), $M=(0.046,\,0.018)$ kg/mol, $\rho_L=850$ kg/m³,
  $\varepsilon=0.4$, $S=0.6$, $w=(0.7,\,0.3)$.
- Code path (`:302`, `:305`, `:307-309`): $\sum N=0.35$;
  $dS/dt=-0.35/850/0.4=-1.0294\times10^{-3}$ (labelled $\text{s}^{-1}$; really $\text{mol}/(\text{kg}\,\text{s})$).
- Code: $dw_1/dt=-\tfrac{1}{0.6}\,(0.30/340+0.7\,dS/dt)=-2.696\times10^{-4}$, and $dw_2/dt=+2.696\times10^{-4}$.
- Textbook: $\sum N_iM_i=0.30\cdot0.046+0.05\cdot0.018=0.0147$ kg/(s·m³);
  $dS/dt=-0.0147/850/0.4=-4.3235\times10^{-5}\ \text{s}^{-1}$.
- Textbook: $dw_1/dt=-\tfrac{1}{0.6}\,(0.0138/340+0.7\,dS/dt)=-1.7206\times10^{-5}$.
- Ratio for $dS/dt$ (code / textbook): $23.81=\sum N_i/\sum N_iM_i=1/\bar{M}_{\text{flux}}$, with
  $\bar{M}_{\text{flux}}=0.042$ kg/mol.
- Ratio for $dw_i/dt$: $15.67$ (differs from $23.81$: flux fraction of species 1 is $0.857$ on a mole
  basis vs $0.939$ on a mass basis).
- Time for $S$ to fall by $0.1$ at these rates: $97$ s (code) vs $2313$ s (textbook).

The saturation ratio equals the inverse molar-mean molar mass of the evaporating flux, so it shifts as the
flux composition changes; the composition derivative ratio differs again because the code weights species
by moles where a mass balance weights by mass.

## Risks and open questions

- **Sibling uses of `dry_rate` with the same unit question** (outside the issue's cited lines):
  `dxliq_dt` (`:307-309`) divides `dry_rate` by `dens_liq` exactly as `dsat_dt` does; the gas mass-fraction
  transfer term divides `dry_rate` by `dens_gas` [kg/m³] (`:334`); `sensible_heat` multiplies it by
  `cpg_mix` [J/(kg·K)] (`:357-358`, `:373`); `drying_terms` multiplies it by latent heat in J/kg
  (`:364-365`, `:402`; `Phases.py:653-655`). Each treats `dry_rate` as mass-based.
- Liquid-composition closure: both code and textbook forms keep $\sum_i dw_i/dt=0$ given $\sum_i w_i=1$, but
  `x_liq[:, -2] = 0` (`:231`) forces one volatile's mass fraction to zero on every call, so $\sum_i w_i=1$ is not
  guaranteed on the path. Its intent is not stated in the code.
- The issue quotes $M_i$ in kg/mol (0.02 to 0.1); the code's `mw` arrays are g/mol (`Phases.py:238`,
  `ThermoModule.py:290`). Anyone comparing magnitudes must account for the factor 1000.
- $\rho_L$ varies with $w$ at every call (`:250`), but the balance at `:305`, `:307-309` has no $d\rho_L/dt$ term; a
  constant-density-per-step assumption is implicit.

Open questions (not resolvable statically):

- Units of $p_{\text{sat}}$ from `AntoineEquation` depend on the `p_vap` constants in the user's JSON
  (`Phases.py:740-749`); $p_{\text{gas}}$ is in Pa (`Drying_Model.py:428`, `:541-545`). For nitrogen
  (`props_nitrogen.json`, `p_vap = [8.7419, 264.651, −6.788]`) the output is near $9.4\times10^4$ at 77 K, consistent
  with Pa, but other species files were not checked.
- $a_V=\mu_2(1-\varepsilon)/\mu_3$ (`:531`) carries no shape factor (a sphere gives $6/d_{32}$; that form is commented out at
  `:530`). This scales $N_i$ but does not change its molar basis.
- `mw_avg_gas = y_gas · mw` (`:247`) is a mass-fraction-weighted mean of g/mol values, used in `rho_gas`;
  whether this is the intended mean molar mass was not resolved.
- `CakePhase.porosity` and `CakePhase.saturation` types (scalar vs array) were not traced into `MixedPhases.py`.
- Whether CVode's own state buffer is mutated by the in-place writes at `:231`, `:294-295` depends on
  Assimulo's array handling, not visible in this snapshot.

**Evidence.** Files read: `issue-20.md`; `pre/PharmaPy/Drying_Model.py` (1-600, 700-729);
`pre/PharmaPy/ThermoModule.py` (20-142, 280-330, 398-420, 505-545);
`pre/PharmaPy/Phases.py` (340-355, 459-480, 740-758, 1029-1077, plus `grep` hits);
`pre/data/evaporator/props_nitrogen.json` (1-15). Commands: `cat -n`/`sed -n`/`grep -n` on those files;
one `python3 -c` arithmetic check of the trace numbers above (no PharmaPy import).
