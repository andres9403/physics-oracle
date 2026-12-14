# Issue #24 brief: condensed-phase latent-heat sink in `Drying.energy_balance`

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` |
| Repository | PharmaPy (snapshot directory `pre/`, no git history) |
| Checkout HEAD | unused; snapshot of commit `18442e9c16` (pre-fix) |
| Base / Merge-base / Head SHAs | base = `18442e9c16`; no PR, no head |
| Baseline anchor | none (blinded run; no `repo-baseline.md`, `.review-local/` not used) |
| Issue / PR links | Issue #24 (audit parent #17); no PR inspected |
| Execution | not run — blinded-experiment rule; static reading + pure arithmetic only |
| CI on head | n/a |
| Verdict | The cited `× 2` on the latent-heat sink is present (`Drying_Model.py:569-571`, used at `:575`); the issue's line numbers (402-406) have drifted |

## Plain-language intuition

A filter-dryer cake is a packed bed of wet crystals with warm gas blowing through it. Each spatial
node tracks a gas temperature and one shared "condensed" temperature for solid plus liquid. When
solvent evaporates, the energy needed to turn liquid into vapour (the latent heat) is drawn from the
condensed phase, so the cake cools. Gas-to-cake heat transfer warms it back. The balance of these
two terms sets how the wet cake's temperature evolves, and through vapour pressure, how fast it dries.

The issue reports that the code charges the cake twice the latent heat of the vapour it releases.
So for a given drying rate the code's evaporative cooling sink is twice the textbook value. That
cools the cake too much, and the drying rate then feeds back through that lower temperature.

## Mathematical and code delta

No repo baseline exists for this blinded run, so the relevant contracts are listed here directly.

**Call path (snapshot line numbers)**

| Step | Location | What it does |
| --- | --- | --- |
| RHS entry | `PharmaPy/Drying_Model.py:283-382` | `Drying.unit_model`: unpacks states, builds rates, calls both balances |
| Molar rate | `Drying_Model.py:232-264` | `get_drying_rate`: $\dot n_i = k_y a_V (y^*_i - y_i)$, clipped at 0 (`:262`) |
| Mass rate | `Drying_Model.py:266-281, 364-365` | $\dot m_i = \dot n_i M_i/1000$, then $\times\,\eta$ (limiter, `:357`) |
| Latent heat | `Drying_Model.py:542-543` → `PharmaPy/Phases.py:623-657` | `Vapor_1.getHeatVaporization(temp_sol, basis='mass')` |
| Condensed sink | `Drying_Model.py:569-571` | `drying_terms = (dry_rate[:, idx_volatiles] * latent_heat * 2).sum(axis=1)` |
| Condensed ODE | `Drying_Model.py:572-575` | `dTcond_dt = (−drying_terms + heat_transf − heat_loss_cond) / denom_cond` |
| Gas ODE | `Drying_Model.py:535-564` | `dTg_dt = (conv_term + sensible_heat − heat_transf − heat_loss) / denom_gas` |

**Textbook relations (per unit bed volume)**

Condensed-phase energy balance (non-conservative form, one temperature for solid + liquid), per unit bed volume:

$$
C_c\,\frac{dT_s}{dt} = h\,a_V\,(T_g - T_s) - \sum_i \dot m_i\,\Delta H_{vap,i}(T_s) - q_{loss},
\qquad C_c = (1-\varepsilon)\,\rho_s\,c_{p,s} + \varepsilon\,S\,\rho_l\,c_{p,l}\ \ [\mathrm{J\,m^{-3}\,K^{-1}}]
$$

Watson correlation (pure component $i$, $T < T_{c,i}$), and the mass-basis conversion:

$$
\Delta H_{vap,i}(T) = \Delta H_{vap,i}(T_{ref,i})\left[\frac{T_{c,i} - T}{T_{c,i} - T_{ref,i}}\right]^{0.38}\ [\mathrm{J/mol}],
\qquad \Delta H_{vap,i}[\mathrm{J/kg}] = \frac{\Delta H_{vap,i}[\mathrm{J/mol}]}{M_i[\mathrm{g/mol}]}\times 1000
$$

As coded (`Drying_Model.py:568-575`):

$$
C_c\,\frac{dT_s}{dt} = h\,a_V\,(T_g - T_s) - 2\sum_i \dot m_i\,\Delta H_{vap,i}(T_s) - 0
$$

**Units and basis on the path**

| Quantity | Units / basis | Source (`file:line`) |
| --- | --- | --- |
| $\dot n_i$ (`get_drying_rate` output) | $\mathrm{mol\,m^{-3}\,s^{-1}}$ (bed); supercritical columns 0 | `Drying_Model.py:249, 256-262` |
| $\dot m_i$ (`self.dry_rate`) | $\mathrm{kg\,m^{-3}\,s^{-1}}$ (bed); $M_i$ from `Liquid_1.mw` [g/mol] | `Drying_Model.py:279-281, 364` |
| $\Delta H_{vap,i}$ (`latent_heat`) | J/kg; Watson in J/mol, then divided by `Vapor_1.mw`, $\times 1000$ | `Phases.py:641-655` |
| $\Delta H_{vap}$ data entry | J/mol at `temp_ref` (descriptor metadata) | `workshop_data/Case_study_1/physical_property_descriptors.json:14` |
| `drying_terms` | W/m³ bed | `Drying_Model.py:569-571` |
| `heat_transf` | `h_T_j` $[\mathrm{W\,m^{-2}\,K^{-1}}]$ (default 10, `:74`) $\times\,a_V\,[\mathrm{m^2/m^3}]\times\Delta T$ | `Drying_Model.py:553` |
| $a_V$ | $\mu_2(1-\varepsilon)/\mu_3$ $[\mathrm{m^2/m^3}]$ | `Drying_Model.py:730` |
| `denom_cond` ($C_c$) | $\mathrm{J\,m^{-3}\,K^{-1}}$; mass-basis $c_p$ | `Drying_Model.py:572-573`; `ThermoModule.py:161, 175-182` |
| $\rho_l$ (`self.rho_liq`) | $\mathrm{kg/m^3}$; $1/\sum_i (x_i/\rho_i)$ over volatiles, mass fractions | `Drying_Model.py:344-345` |
| `heat_loss_cond`, `heat_loss` | identically zero arrays | `Drying_Model.py:554, 568` |
| $T_s$, $T_g$ | K | `Drying_Model.py:329-330` |
| wet-bulb reference in gas term | hard-coded `295 K` | `Drying_Model.py:550-551` |

**Conventions a checker needs**

- State per node, node-major flattening: `[S | y_gas (num_comp) | x_liq (num_volatiles) | T_g | T_s]`,
  row width `3 + num_comp + num_volatiles` (`Drying_Model.py:321-330, 380`).
- `y_gas` and `x_liq` are **mass** fractions; converted to mole fractions only for the driving force
  (`Drying_Model.py:218-220, 252`).
- `idx_volatiles`/`num_volatiles` are set in `solve_unit` (`:629-632`); `idx_supercrit` comes from
  `supercrit_names` looked up in `Liquid_1.name_species` (`:124-127`).
- `dry_rate` has shape `(num_nodes, num_comp)`; the sink sums only `idx_volatiles` columns (`:570`).
- `latent_heat` shape: with more than one node it is `(num_nodes, n_sub)`, where `n_sub` = species with
  $T < T_c$ at any node (`Phases.py:631-634, 653`); with one node it is `(n_sub,)` (`:636, 655`). It is
  multiplied **by position** against `dry_rate[:, idx_volatiles]`, so columns align only if the
  subcritical set of `Vapor_1` equals `idx_volatiles` in the same order.
- In-place mutation: `x_liq[:, -2] = 0` writes into the reshaped state (a view when `reshape` does not
  copy; `:321-328`); `material_balance` clamps `satur` in place (`:430-431`) before `energy_balance`
  receives the same array (`:370-376`).
- `return_terms=True` returns `self.drying = drying_terms / denom_gas` (`:579`), i.e. the doubled
  condensed sink divided by the gas capacity; the docstring calls this a legacy diagnostic (`:514-517`).
- The snapshot's own docstring labels the factor a "legacy latent-heat factor" left unchanged
  (`:521-523`); the existing test expects the doubled value (`tests/test_drying_energy_rate_basis.py:120-126`).

## Compact trace

Illustrative made-up case: one node, species order `[water, nitrogen, ethanol]`, `idx_volatiles = [0, 2]`,
$T_s = 310\ \mathrm{K}$, $T_g = 330\ \mathrm{K}$. Arithmetic checked with plain `python3` (no PharmaPy import).

| Item | water | ethanol |
| --- | --- | --- |
| $\Delta H_{vap}(T_{ref})$ [J/mol], $T_{ref}$ [K], $T_c$ [K] | 40650, 373.15, 647.1 | 38560, 351.4, 514.0 |
| Watson factor at 310 K | 1.08201 | 1.09002 |
| $\Delta H_{vap}(310\ \mathrm{K})$ [J/mol] | 43983.9 | 42031.1 |
| $M$ [g/mol] $\to \Delta H_{vap}$ [J/kg] | $18.015 \to 2.44152\times 10^{6}$ | $46.07 \to 9.12331\times 10^{5}$ |
| $\dot n$ $[\mathrm{mol\,m^{-3}\,s^{-1}}] \to \dot m$ $[\mathrm{kg\,m^{-3}\,s^{-1}}]$ | $0.5 \to 0.0090075$ | $0.2 \to 0.009214$ |
| $\dot m\,\Delta H_{vap}$ $[\mathrm{W/m^3}]$ | 21991.95 | 8406.22 |

Latent sink once ($=\sum_i \dot n_i\,\Delta H_i[\mathrm{J/mol}]$, basis-consistent) versus the code's sink, with $a_V = 200\ \mathrm{m^2/m^3}$ chosen and $(\rho_s, \varepsilon, c_{p,s}, S, c_{p,l}, \rho_l) = (1300, 0.4, 1200, 0.6, 3000, 900)$:

$$
L = 21991.95 + 8406.22 = 30398.17\ \mathrm{W/m^3},\qquad 2L = 60796.34\ \mathrm{W/m^3}
$$

$$
h\,a_V\,(T_g - T_s) = 10\cdot 200\cdot 20 = 40000\ \mathrm{W/m^3},\qquad C_c = 1300\cdot 0.6\cdot 1200 + 0.4\cdot 0.6\cdot 3000\cdot 900 = 1.584\times 10^{6}\ \mathrm{J\,m^{-3}\,K^{-1}}
$$

$$
\left.\frac{dT_s}{dt}\right|_{\text{once}} = \frac{40000 - 30398.17}{1.584\times 10^{6}} = +0.00606\ \mathrm{K/s},\qquad
\left.\frac{dT_s}{dt}\right|_{\text{coded}} = \frac{40000 - 60796.34}{1.584\times 10^{6}} = -0.01313\ \mathrm{K/s}
$$

Quasi-steady depression at fixed $\dot m$, $T_g - T_s = \text{sink}/(h\,a_V)$: $15.20\ \mathrm{K}$ once versus $30.40\ \mathrm{K}$ as coded.

The sink itself is exactly 2× by construction. The net $dT_s/dt$ can change sign, as it does here. The
snapshot's own fixture is consistent: latent power $256000\ \mathrm{W/m^3}$ doubled to $512000$, divided by
$C_c = 900000\ \mathrm{J\,m^{-3}\,K^{-1}}$ (`tests/test_drying_energy_rate_basis.py:120-126`).

## Risks and open questions

- **Size of the temperature effect.** The issue says the "temperature drop is overstated by ~2x". That
  is exact for the instantaneous sink, and for the quasi-steady depression only if $\dot m$ is held fixed.
  In a coupled run, $\dot m$ depends on $T_s$ through `AntoineEquation` (`Drying_Model.py:222`), so the net
  temperature and drying-rate effect cannot be quantified statically.
- **Two-phase enthalpy closure claim.** `heat_transf` enters gas and condensed balances with opposite
  signs (`:553, 563, 575`). Latent heat appears only in the condensed balance. The gas side carries
  $+c_{p,g}(T_g - 295\ \mathrm{K})\sum_i \dot m_i$ (`:550-551, 563`). Whether the pair conserves total enthalpy depends on the
  vapour enthalpy reference state, which the code does not state. Not resolved statically. The gas
  convection term has separately flagged unit debt (`:524-527, 564`).
- **Species alignment.** The latent heat uses `Vapor_1` `t_crit`/`mw`, and rates use `Liquid_1` indexing
  and `mw` (`Phases.py:628-655`; `Drying_Model.py:279`). Same species list and order is assumed, not verified.
- **Near-critical volatiles.** If $T_s \ge T_{c,i}$ for a volatile, it drops out of `idx` (`Phases.py:633, 636`),
  the column count changes, and positional broadcasting against `idx_volatiles` may fail or misalign.
- **Data units.** The `delta_hvap` descriptor says `"cols": ["vapH (kJ/mol)"]` but metadata
  `"units": "J/mol"` (`physical_property_descriptors.json:14`). The units of the `rho_liq` data entry are
  assumed kg/m³ from the inline comment only (`Drying_Model.py:344`).
- **$a_V$ convention.** $a_V = \mu_2(1-\varepsilon)/\mu_3$ (`:730`) has no explicit shape factor; it scales both
  $\dot n_i$ (`:256`) and `heat_transf` (`:553`). Moment conventions were not verified.

**Evidence** (snapshot `18442e9c16`, static only)

- Read: `issue-24.md`; `PharmaPy/Drying_Model.py:1-760`; `PharmaPy/Phases.py:600-660, 1063-1077, 1186-1202`;
  `PharmaPy/ThermoModule.py:1-120, 143-209`; `tests/test_drying_energy_rate_basis.py`;
  `workshop_data/Case_study_1/physical_property_descriptors.json` (grep); `doc/online_docs/examples/PharmaPy_SOP.rst` (grep).
- Arithmetic: one `python3 -I -c` snippet reproducing the trace numbers and the fixture's `256000` / `900000`.
