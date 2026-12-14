# Issue #22 brief: heat of reaction vs. normalized reaction rates

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` (blinded; no PR, no diff) |
| Repository | PharmaPy (snapshot `pre/`, no git history) |
| Checkout HEAD | unused; snapshot of commit `032f8d4f27` (pre-fix) |
| Base / Merge-base / Head SHAs | `032f8d4f27` / n/a / n/a |
| Baseline anchor | none — `repo-baseline.md` not used in this blinded run |
| Issue / PR links | Issue #22 (local copy `issue-22.md`); no PR |
| Execution | not run — static reading + pure-arithmetic check only |
| CI on head | n/a |
| Line drift | issue cites `Kinetics.py:275-281, 593-614`, `Reactors.py:680-694`; in the snapshot these are `Kinetics.py:278-286, 769-821`, `Reactors.py:695-728` |
| Verdict | Statically confirmed: rates are on a "first-reactant coefficient = 1" basis, $\Delta H_{rxn}$ is on the as-written basis, and the energy balances multiply the two directly |

## Plain-language intuition

A user describes a liquid-phase reaction network as strings such as `'2A --> B'`, gives rate constants, and gives a heat of reaction per reaction (`delta_hrxn`, J per mol of reaction). A batch, CSTR, semibatch or plug-flow reactor then integrates species balances and, if non-isothermal, a temperature balance. The heat released per second should equal the enthalpy change per "unit of reaction as written" times how many units of reaction happen per second.

PharmaPy internally rescales each reaction so that one reactant has coefficient $-1$, and its per-reaction rate $r$ is the consumption rate of that reactant. The heat of reaction, however, stays on the as-written basis (per 2 mol of A for `'2A --> B'`). The energy balance multiplies $\Delta H_{\text{as written}}\,r$ with no rescaling, so whenever the reference reactant's coefficient is not 1, the reported heat (`q_rxn`) and the temperature trajectory are off by that coefficient for that reaction. Isothermal species profiles do not use $\Delta H$ (unless the reaction is reversible, see below) and are unaffected.

## Mathematical and code delta

No baseline card is linked (blinded run); all equations below are stated here.

**Textbook target** (liquid, constant volume $V$, reaction $i$ with as-written coefficients $\nu_{ij}$ and extent rate per volume $\xi_i$):

$$
\frac{dC_j}{dt}=\sum_i \nu_{ij}\,\xi_i\ [\text{mol/L/s}],\qquad
Q_{rxn}=-\sum_i \Delta H_i(T)\,\xi_i\,V\ [\text{W}],\qquad
\Delta H_i(T)=\Delta H_i(T_{ref})+\sum_j \nu_{ij}\int_{T_{ref}}^{T} C_{p,j}\,dT
$$

$\Delta H$ and $\xi$ must be defined on the same reaction basis; rescaling a reaction by $\lambda$ rescales $\Delta H$ by $\lambda$ and $\xi$ by $1/\lambda$, leaving $\Delta H\,\xi$ unchanged.

**What the code builds**

| Symbol | Code | Units / basis | `file:line` |
| --- | --- | --- | --- |
| raw $\nu$ | `stoich_matrix`, shape `(n_rxn, n_species)`, reactants negative | as written | `Kinetics.py:111,120,243` |
| column order | permuted to key order of the JSON database at `path` | — | `Kinetics.py:238,249-252` |
| reference coeff | first negative entry per row, in permuted (DB) order, not order written | — | `Kinetics.py:279-283` |
| $\tilde\nu$ | `normalized_stoich = stoich_matrix.T / abs(ref)`, shape `(n_species, n_rxn)` (transposed) | ref reactant $=-1$ | `Kinetics.py:285` |
| $r_i$ | `rxn_rates = temp_terms * f_terms` | mol/L/time (time set by `k_params`) | `Kinetics.py:816,795-797` |
| species rates | `rxn_rates · normalized_stoich.T` (`overall_rates=True`, default) | mol/L/time | `Kinetics.py:817-819` |
| $\Delta H_i(T_{ref})$ | `delta_hrxn` (default 0), stored `atleast_1d` | J/mol_rxn at `tref_hrxn` (default 298.15 K) | `Kinetics.py:203-206,230-231,306` |
| $\int C_p\,dT$ | `integral[t, j]` $=\sum_k \frac{a_{jk}}{k+1}(T^{k+1}-T_{ref}^{k+1})$ | J/mol$_j$ | `ThermoModule.py:266-274` |
| $\Delta H_i(T)$ | `heat_rxn_ref + integral · stoich_matrix.T` (raw $\nu$) | J/mol, as-written basis | `ThermoModule.py:276-282` |
| $Q_{rxn}$ (batch) | `-(deltah_rxn * rates).sum(axis=1) * vol * 1000` | W (vol in m³, ×1000 → L) | `Reactors.py:717-728` |

So the code computes, per reaction $i$ with reference coefficient $s_i=\lvert\nu_{i,ref}\rvert$:

$$
\frac{dC_j}{dt}=\sum_i \frac{\nu_{ij}}{s_i}\,r_i\ \Rightarrow\ r_i=s_i\,\xi_i,\qquad
Q_{rxn,code}=-\sum_i \Delta H_i\,r_i\,V=-\sum_i s_i\,\Delta H_i\,\xi_i\,V,\qquad
\frac{Q_{rxn,code}}{Q_{rxn,target}}=s_i\ \text{(single reaction)}
$$

**Every energy balance on the path uses the same product**

| Unit / method | ΔH call (raw `stoich_matrix`) | rates call | source term |
| --- | --- | --- | --- |
| `BatchReactor.energy_balances` | `Reactors.py:717-718` | `overall_rates=False`, `:720-722` | `:728` |
| `CSTR.energy_balances` (also semibatch, which subclasses CSTR, `:1260`) | `:1068-1070` | `:1072-1074` | `:1094` |
| `PlugFlowReactor.energy_steady` | `:1623-1624` | `:1626-1627` | `:1634` (W/m³) |
| `PlugFlowReactor.energy_balances` | `:1777-1778` | `rate_i` from `unit_model` `:1831-1844,1852-1862` | `:1784` (W/m³) |

The PFR material balance uses the normalized basis via `rates_j = rates_i · normalized_stoich.T` (`Reactors.py:1846`).

**Conventions a checker needs**

- Units: concentrations mol/L (`Reactors.py:344`), volume m³ (`Reactors.py:303,363`), `cp_liq` polynomial in $T$ giving J/mol/K (`ThermoModule.py:159`; mass $C_p$ derived at `:161`), heat terms W (`Reactors.py:348-349,308`), heat capacity term J/K (`Reactors.py:746`).
- Shapes: `get_rxn_rates` takes `conc` `(n_sp,)` or `(n_t, n_sp)` and scalar or `(n_t,)` temp (`Kinetics.py:775-779`); `getHeatOfRxn` returns `(n_rxn,)` for one temperature, else `(n_t, n_rxn)` (`ThermoModule.py:260,279-280`); batch `energy_balances` forces `temp` 1-D and `mole_conc` 2-D (`Reactors.py:698-699`).
- Species order: Kinetics columns follow the DB key order (`Kinetics.py:238,249-252`); the phase's `name_species` is also the JSON key order (`ThermoModule.py:87,101`), and `cp_liq[mask]` selects participating species with `mask_species` (`ThermoModule.py:266`, `Reactors.py:327-333`).
- Batch state vector: `[mole_conc (Kinetics.partic_species order), temp, temp_ht]`, with temperature entries only when non-isothermal and not controlled (`Reactors.py:336,342-360,46-56,667-671`). `BatchReactor` defaults to `isothermal=True` (`Reactors.py:649`).
- `q_rxn` sign: non-isothermal batch stores `+source_term` (`Reactors.py:741,920`); isothermal batch stores `-source_term` (`Reactors.py:738,920`).
- Default reaction orders equal the raw reactant coefficients (`Kinetics.py:344-346`), so `'2A --> B'` is second order in A by default while `'A --> 0.5 B'` is first order.
- Reversible mode (`keq_params` given) also feeds the as-written `deltah_rxn` to a van't Hoff factor $K(T)=K_{ref}\exp\!\left[-\frac{\Delta H}{R}\left(\frac{1}{T}-\frac{1}{T_{ref}}\right)\right]$ (`Kinetics.py:470-485,814`); there the reverse term uses raw product coefficients (`Kinetics.py:548-549`). The issue does not discuss this path.
- No inputs are mutated by `get_rxn_rates` or `getHeatOfRxn`; `unit_model` sets `Liquid_1.temp` in place (`Reactors.py:403`).

## Compact trace

Illustrative, made-up numbers (pure arithmetic; no PharmaPy run). DB order `[A, B, C, D]`, two reactions, $T=$ `tref_hrxn` so the Kirchhoff term is zero:

| Reaction (as written) | raw $\nu$ row (A,B,C,D) | ref coeff $s$ | $\tilde\nu$ row | $\Delta H$ (J/mol_rxn) | $r$ (mol/L/s) |
| --- | --- | --- | --- | --- | --- |
| R1 `'2A --> B'` | $(-2,1,0,0)$ | 2 | $(-1,0.5,0,0)$ | $-40\,000$ | 0.03 |
| R2 `'B + 3C --> D'` | $(0,-1,-3,1)$ | 1 (B is first in DB order) | $(0,-1,-3,1)$ | $-25\,000$ | 0.05 |

$$
\frac{dC}{dt}=r\,\tilde\nu^{T}=(-0.030,\,-0.035,\,-0.150,\,+0.050)\ \text{mol/L/s},\qquad
\xi_1=\tfrac{0.03}{2}=0.015,\quad \xi_2=\tfrac{0.05}{1}=0.05,\quad V=0.002\ \text{m}^3
$$

$$
Q_{code}=-(-40000\cdot0.03-25000\cdot0.05)\cdot0.002\cdot1000=4900\ \text{W},\qquad
Q_{target}=-(-40000\cdot0.015-25000\cdot0.05)\cdot0.002\cdot1000=3700\ \text{W}
$$

Excess $=1200$ W (R1's true heat; R1 is double-counted), ratio $4900/3700\approx1.324$.

Check by moles: A disappears at 0.03 mol/L/s × 2 L = 0.06 mol/s = 0.03 mol_rxn/s of R1 as written, i.e. 1200 W from R1; the code books 2400 W. R2 ($s=1$) agrees. The issue's single-reaction case `'2A --> B'` vs `'A --> 0.5 B'` (same heat per mol A) gives $\tilde\nu=(-1,0.5)$ in both writings, but code heat $40\,000\,r$ vs $20\,000\,r$: factor 2.

## Risks and reviewer checklist

- Affected outputs: temperature trajectories of non-isothermal batch, CSTR, semibatch and PFR units, and the reported `q_rxn` (also `q_ht` in isothermal batch, which is built from the same source term, `Reactors.py:738`). Isothermal species profiles are unaffected for irreversible kinetics.
- Unaffected cases: every reaction whose first DB-ordered reactant has coefficient 1. "First" is DB key order, not the order typed in the reaction string (`Kinetics.py:249-252,279`).
- The size of the error is per reaction ($s_i$), so in a network it is not a single global factor (trace: 1.324, not 2).
- Edge: a row with no negative entry gives `argmax = 0`, so `ref` may be 0 or positive (`Kinetics.py:279-285`); if `tref_hrxn=None` and `temp_ref` is unset, `tref_hrxn` becomes `np.inf` (`Kinetics.py:257-258,307-308`). Neither is raised by the issue.

**Open questions (not resolvable statically)**

- [ ] Basis of `delta_hrxn`: the docstring says only "J/mol_rxn" (`Kinetics.py:204`); it does not say whether this is per reaction as written or per mol of the reference reactant. The issue assumes "as written"; the Kirchhoff term with raw $\nu$ (`ThermoModule.py:276`) is consistent with that reading.
- [ ] Basis of user `k_params` / custom `kinetic_model`: whether users intend $r$ as the reference-reactant rate or as an extent rate is not documented beyond "mol/L/time" (`Kinetics.py:795-797`).
- [ ] Reversible path: whether the user-supplied `keq_params` and van't Hoff $\Delta H$ share a basis with the normalized rate is not specified (`Kinetics.py:180-182,470-485`).
- [ ] Unrelated to this issue but on the same branch: `CSTR.material_balances` calls `getHeatOfRxn(temp, tref_hrxn)` with two arguments, while the method takes five (`Reactors.py:1034-1035` vs `ThermoModule.py:258`); its runtime behaviour was not checked.

**Evidence** (snapshot `032f8d4f27`, static only)

- Read: `issue-22.md`; `pre/PharmaPy/Kinetics.py:1-900`; `pre/PharmaPy/Reactors.py:36-490,608-925,1025-1112,1575-1652,1745-1866`; `pre/PharmaPy/ThermoModule.py:14-104 (grep),105-320`; `pre/PharmaPy/Commons.py:25-45`; grep of `pre/tests` for `delta_hrxn`/`rxn_list`.
- Arithmetic: `python3 -c` with the trace numbers above → `4900.0 3700.0 1200.0 1.3243…`.
