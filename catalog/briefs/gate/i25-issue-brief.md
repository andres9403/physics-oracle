# Issue #25 brief: Mixer slurry energy balance mass basis

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` |
| Repository | PharmaPy (snapshot directory `pre/`, no git history) |
| Checkout HEAD | unused; source read from snapshot of commit `80ab0ec07c` (pre-fix) |
| Base / Merge-base / Head SHAs | base `80ab0ec07c`; no PR, no head |
| Baseline anchor | none (no `repo-baseline.md` read or created, per blinding rules) |
| Issue / PR links | Issue #25 (audit parent #17); no PR |
| Execution | not run (blinded experiment, PharmaPy import forbidden); static + pure-math check used |
| CI on head | n/a |
| Verdict | The cited lines exist: `Mixer.energy_balance` weights inlet and outlet specific enthalpies by liquid mass only. The snapshot also shows signature/unit mismatches on the same path (see open questions). |

## Plain-language intuition

A `Mixer` unit combines several inlets (pure liquids, slurries of crystals in liquid, or cakes) into one outlet and must report the outlet temperature. With no heat exchange and no work, the outlet temperature is set by an enthalpy balance: the total enthalpy brought in by all inlets equals the total enthalpy leaving. Every kilogram that enters, liquid or crystal, carries its own sensible enthalpy, so the balance must count the solid mass as well as the liquid mass.

The issue reports that when any inlet carries solids, the code multiplies each inlet's specific enthalpy (an average over liquid and solid) by the liquid mass only, and does the same on the outlet side. The solid mass is then not counted on either side, so the computed mixing temperature is wrong whenever streams with different solid loadings are mixed. Downstream units would receive a slurry at the wrong temperature.

## Mathematical and code delta

No `repo-baseline.md` exists for this run; the relations below are textbook definitions.

```text
Adiabatic, work-free steady (or instantaneous batch) mixing, common reference T_ref:
  ∑_i M_i · h_i(T_i)  =  M_out · h_out(T_out),        M_i = m_L,i + m_S,i   [kg] or [kg/s]
  M_out = ∑_i M_i,  m_L,out = ∑_i m_L,i,  m_S,out = ∑_i m_S,i
Sensible specific enthalpy per kg of slurry (no latent/formation terms on this path):
  h_slurry(T) = x_L · h_L(T) + x_S · h_S(T),   x_L = m_L/M, x_S = m_S/M   [J/kg slurry]
  h_k(T)      = ∑_j w_k,j · ∫_{T_ref}^{T} cp_k,j(T') dT'  ,  k ∈ {L, S}  [J/kg phase]
Equivalent phase-resolved form:
  ∑_i [ m_L,i h_L,i(T_i) + m_S,i h_S,i(T_i) ] = m_L,out h_L(T_out) + m_S,out h_S(T_out)
Form solved by the code, as described in the issue (Containers.py:364):
  ∑_i m_L,i · h_i(T_i)  −  (∑_i m_L,i) · h_out(T)  =  0
```

Path the issue describes (all lines in snapshot `pre/PharmaPy/`):

| Step | What the code does | `file:line` |
| --- | --- | --- |
| Dispatch | `solve_unit` sets `solids_flag` if any inlet module is `PharmaPy.MixedPhases`, then calls `get_inputs_solids` and `balances_solids` | `Containers.py:513-531` |
| Inputs | Builds arrays `mass_liq` (liquid kg), `mass_solid` (solid kg), `mass_frac` (liquid composition), `temp` (from `Liquid_1.temp`), `num_distrib`; liquid-only inlets get `mass_solid = 0` | `Containers.py:310-340` |
| Material balance | `total_solid = sum(mass_solid)`, `total_liquid = sum(mass_liquid)`, liquid composition mass-weighted | `Containers.py:453-456` |
| Outlet object | If `vol_liq > vol_pores`: builds `Slurry(vol=vol_total)` (batch) or `SlurryStream()` (continuous) with phases of mass `total_liquid`, `total_solid` before the energy balance | `Containers.py:477-500` |
| Energy call | `temp_out = self.energy_balance(u_inputs)` | `Containers.py:506` |
| Inlet weights | `mass_in = u_inputs['mass_liq']` (liquid mass only) | `Containers.py:348` |
| Inlet enthalpy | Solid-bearing inlet: `inlet.getEnthalpy(T, mass_frac=..., distrib=...)`; liquid inlet: `inlet.getEnthalpy(T, mass_frac=...)` | `Containers.py:351-359` |
| Residual | `mass_in.dot(h_in) - sum(mass_in) * h_out`, `h_out = self.Outlet.getEnthalpy(temp)` | `Containers.py:361-366` |
| Solve | `scipy.optimize.newton` without derivative (secant), seed `np.mean(temp_in)`, default tolerances | `Containers.py:368-369` |

Units and basis of each quantity on the path:

| Quantity | Units / basis | Notes (`file:line`) |
| --- | --- | --- |
| `cp_liq`, `cp_solid` polynomial | J/(mol·K) per species | integrated from `temp_ref` to `T`; ×1000/`mw` gives J/kg_i (`ThermoModule.py:256-268`) |
| `LiquidPhase.getEnthalpy` | J/kg liquid, default `basis='mass'`, `temp_ref=298.15` K | mass-fraction weighted (`Phases.py:421-433`, `ThermoModule.py:277`) |
| `SolidPhase.getEnthalpy` | J/kg solid, default `basis='mass'`, `temp_ref=298.15` K | uses solid's own `mass_frac` if none passed (`Phases.py:1392-1404`) |
| `Slurry.getEnthalpy(temp, volfracs, densMass, volumetric=True)` | default: J/m³ suspension = ∑ ε_k ρ_k h_k; with `volumetric=False`: J/kg slurry = ∑ x_k h_k | `MixedPhases.py:325-345` |
| `Slurry.getFractions` | volume fractions `[1 − kv·μ₃, kv·μ₃]` (liquid, solid); mass fractions if `vol_basis=False` | `MixedPhases.py:296-315` |
| `Cake.getEnthalpy(temp, mass_frac, distrib)` | J/kg cake; phase mass fractions from porosity ε: `[ε, 1−ε]·ρ / (ρ·[ε, 1−ε])` | `MixedPhases.py:716-736` |
| `mass_liq`, `mass_solid` | kg (read from `Liquid_1.mass`, `Solid_1.mass`) | `Containers.py:312-313` |
| `num_distrib` | Slurry: `distrib·vol` (#/µm total); Cake: `Solid_1.distrib` as stored | `Containers.py:317-320` |
| Densities | kg/m³; liquid density not T-dependent ("TODO: T-dependent rho") | `ThermoModule.py:328-330` |
| Mixer `temp_refer` | 298.15 K default, but not passed on the solids path (only liquid paths use it) | `Containers.py:159`, `388`, `362` |

Conventions a checker needs:

- Phase order in all slurry 2-vectors is liquid then solid (`MixedPhases.py:305`, `330`, `728`).
- Species order follows the shared `path_data` component list; `mass_frac` per inlet has length `num_species` (`Containers.py:516`).
- Batch solids path shapes: `mass_liq`, `mass_solid`, `temp` are `(n_inlets,)`; `mass_frac` is `(n_inlets, n_species)`; `num_distrib` is `(n_inlets, n_bins)` (`Containers.py:332-336`). With a scalar temperature, `getEnthalpy` returns a scalar (`ThermoModule.py:290-291`), so `h_in` is a list of floats.
- If any inlet has a time-series upstream, `get_inputs_solids` skips filling arrays (`pass`) and returns empty lists (`Containers.py:306-307`); `solve_unit` then skips the balances (`Containers.py:528-529`).
- `get_inputs_solids` overwrites `self.oper_mode = 'Batch'` (`Containers.py:309`); `is_continuous` stays as set by the `Inlets` setter from `hasattr(inlet, 'mass_flow')` (`Containers.py:189-196`).
- The `Inlets` setter appends; reassigning accumulates inlets (`Containers.py:184-187`).
- No latent heat of crystallization or dissolution appears on this path: both phases use sensible ∫cp dT from the same `T_ref` (`ThermoModule.py:239-300`).
- Line numbers in the issue are close but not exact for this snapshot: issue `Containers.py 343-370` corresponds to `344-371`; issue `MixedPhases.py 601-621` falls in `Cake.__init__` here, while the mass-fraction-weighted enthalpies are at `MixedPhases.py:342-343` and `716-736`.

## Compact trace

Illustrative toy case (made-up numbers, constant cp, the issue's described model with h per kg slurry), checked with plain Python arithmetic:

```text
T_ref = 298.15 K,  cp_L = 2000 J/(kg·K),  cp_S = 1000 J/(kg·K)
Inlet 1 (hot slurry):  m_L = 2 kg, m_S = 3 kg, T = 350 K
  cp_1 = (2·2000 + 3·1000)/5 = 1400 J/(kg·K);  h_1 = 1400 · 51.85 = 72 590 J/kg
Inlet 2 (cold liquid): m_L = 4 kg, m_S = 0 kg, T = 300 K
  h_2 = 2000 · 1.85 = 3 700 J/kg
Outlet: m_L = 6 kg, m_S = 3 kg, cp_out = (6·2000 + 3·1000)/9 = 1666.67 J/(kg·K)

Total-mass balance:   5·72 590 + 4·3 700 = 377 750 J
  T_out = 298.15 + 377 750 / (9 · 1666.67) = 298.15 + 25.183 = 323.333 K
Liquid-mass form (Containers.py:364):   2·72 590 + 4·3 700 = 159 980 J
  T = 298.15 + 159 980 / (6 · 1666.67) = 298.15 + 15.998 = 314.148 K
Difference: 9.19 K.  At T = 314.148 K the total-mass balance is short by 137 780 J.
```

A property of the liquid-mass form: if every inlet has the same liquid share `m_L,i / M_i = r` (including identical inlets), the factor `r` multiplies both sides and the solved temperature equals the total-mass result. The discrepancy appears only when inlets differ in solid loading (as above, slurry plus pure liquid).

## Risks and open questions

Reviewer checklist and tests omitted per the blinding rules; open questions only.

- Signature mismatch: `Mixer.energy_balance` calls `inlet.getEnthalpy(T, mass_frac=..., distrib=...)` for any inlet with `Solid_1` (`Containers.py:352-356`), but `Slurry.getEnthalpy` (inherited by `SlurryStream`) accepts only `temp, volfracs, densMass, volumetric` (`MixedPhases.py:325`). Statically, a `Slurry`/`SlurryStream` inlet would raise `TypeError` before the residual is evaluated; not verified by execution.
- Outlet unit basis: `self.Outlet.getEnthalpy(temp)` on a `Slurry`/`SlurryStream` uses the default `volumetric=True`, i.e. J/m³ suspension (`MixedPhases.py:336-340`), which `Containers.py:364` multiplies by kg. The issue describes `h_out` as J/kg slurry; whether the intended reading is `volumetric=False` cannot be settled statically.
- Cake inlets: `Cake.getEnthalpy` accepts the Mixer's keywords but calls `self.getDensity()` (`MixedPhases.py:730`), and no `getDensity` is defined on `Cake` (`MixedPhases.py:587-736`). Its `distrib` argument is unused.
- Cake outlet branch: when `vol_liq ≤ vol_pores`, no `Outlet` is built (`Containers.py:501-503`) yet `energy_balance` reads `self.Outlet` (`Containers.py:362`), and `distrib` is undefined at `Containers.py:508`.
- `h_out` is evaluated with the outlet object's own phase fractions and solid composition (masses `total_liquid`, `total_solid`, `Containers.py:485-500`), and the residual call passes only `temp` (`Containers.py:362`), so the outlet liquid's stored composition (`massfrac`, `Containers.py:485-486`, `492-493`) is used.
- Reference temperature: solids path uses the default `temp_ref = 298.15` K in each `getEnthalpy` rather than `Mixer.temp_refer`; harmless only if `temp_refer` is left at its default (`Containers.py:159`).
- Continuous slurry inlets: the solids path reads `Liquid_1.mass` / `Solid_1.mass` (kg), not mass flows, and forces `oper_mode = 'Batch'` (`Containers.py:309-313`); how this interacts with streams was not resolved statically.

**Evidence:** read `issue-25.md`; `pre/PharmaPy/Containers.py:1-640`; `pre/PharmaPy/MixedPhases.py:1-736`; `pre/PharmaPy/Phases.py:18-46, 390-440, 1290-1330, 1375-1406`; `pre/PharmaPy/ThermoModule.py:239-330`; `pre/PharmaPy/Connections.py:355-400`; `pre/PharmaPy/SimExec.py:600-620`. Arithmetic: one `python3 -c` snippet with the toy numbers above (no PharmaPy import).
