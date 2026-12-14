# Issue #87 brief: SemibatchReactor convective enthalpy term

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` |
| Repository | PharmaPy (pre-fix snapshot `gate-i87/pre/`) |
| Checkout HEAD | unused; snapshot of commit `3f2cc9d7d6`, no git history |
| Base / Merge-base / Head SHAs | base `3f2cc9d7d6` (contains reported bug); no PR, no head |
| Baseline anchor | none; no `repo-baseline.md` exists or was created (experiment rule) |
| Issue / PR links | Issue #87 (local copy `issue-87.md`); no PR |
| Execution | not run — PharmaPy not executed by rule; static reading + pure-arithmetic check used |
| CI on head | n/a |
| Verdict | Code path matches the issue's description: the semibatch energy balance reuses the CSTR convective term $F\left(\sum_i C_{in,i}h_i(T_{in})-\sum_i C_i h_i(T)\right)$ with holdup $C_i$; this differs from the textbook temperature-form balance by $F\sum_i (C_{in,i}-C_i)\,h_i(T)$ |

## Plain-language intuition

A semibatch reactor starts with a charge in the tank (here: species B in solvent) and is fed continuously with a stream of different composition (species A in solvent). Nothing leaves. The user picks `isothermal=False` to let the model predict the temperature trajectory, which in turn sets the Arrhenius rate constants and hence the conversion and product distribution.

The temperature equation must account for the enthalpy carried in by the feed. Physically, the feed only matters through how much heating or cooling it takes to bring the *fed* material from $T_{in}$ to the tank temperature $T$. The issue reports that the code also subtracts an enthalpy computed at the *tank* composition, as if material of holdup composition were leaving, which a semibatch tank does not do. The extra term vanishes only when the holdup and feed concentrations coincide or when $T$ equals the enthalpy reference temperature (298.15 K by default), so it is generally non-zero in the normal use case.

## Mathematical and code delta

No `repo-baseline.md` is available; all relations below are stated directly.

### Call path (all paths relative to `pre/`)

| Step | Location | What happens |
| --- | --- | --- |
| class | `PharmaPy/Reactors.py:1213` | `SemibatchReactor(CSTR)`; no `energy_balances` override in the class (`1213-1410`) |
| ctor | `Reactors.py:1256-1274` | `isothermal=True`, `temp_ref=298.15`, `ht_mode='jacket'` defaults; `diam`, `vol_ht = 0.15·vol_tank`, `area_base` from `vol_tank` |
| states | `Reactors.py:1278-1287` | `states_uo` gets `'vol'`, then `'temp'`, `'temp_ht'` only if `isothermal=False` (jacket mode) |
| solve | `Reactors.py:1296-1359` | builds `states_init`, integrates `unit_model` with CVode, then `retrieve_results` |
| RHS | `Reactors.py:369-395` | unpack states, fill missing `vol/temp/temp_ht` from `Liquid_1` or controls, call material then (if `'temp'` in `states_uo`) energy balance |
| material | `Reactors.py:1289-1294` -> `990-1011` | `dC/dt` from CSTR form, plus `dV/dt = F` |
| energy | `Reactors.py:1013-1091` | inherited `CSTR.energy_balances`; convective term at `1046-1048`; `dT/dt` at `1068-1069` |
| enthalpy | `PharmaPy/Phases.py:367-381` -> `ThermoModule.py:195-256` | per-species sensible enthalpy, `total_h=False`, `basis='mole'` |
| cp | `ThermoModule.py:143-167` | per-species polynomial `c_p` |
| inputs | `Reactors.py:360-367`, `Connections.py:127-192`, `93-124` | static `LiquidStream`: `mole_conc`, `temp`, `vol_flow` read from stream attributes |

### Governing relations (textbook; ideal liquid mixture, no shaft work, no heat of mixing)

Holdup moles, with code $C_i$ in mol/L and $V$ in m³: $N_i=1000\,V C_i$ mol. Sensible enthalpy as coded (`ThermoModule.py:210-218`):

$$
h_i(T)=\int_{T_{ref}}^{T} c_{p,i}\,dT'=\sum_k \frac{a_{ik}}{k+1}\left(T^{k+1}-T_{ref}^{k+1}\right)\quad[\text{J/mol}]
$$

Material balance, general stirred tank (inflow $F$, outflow $F_{out}$); semibatch has $F_{out}=0$, $dV/dt=F$:

$$
\frac{dN_i}{dt}=F C_{in,i}-F_{out}C_i+V R_i,\qquad \frac{dC_i}{dt}=\frac{F}{V}\left(C_{in,i}-C_i\right)+R_i
$$

Energy, total-enthalpy form (plus formation terms), then temperature form after expanding the left side with $dN_i/dt$ (the $F_{out}$ terms cancel):

$$
\frac{d}{dt}\sum_i N_i h_i(T)=F\sum_i C_{in,i}h_i(T_{in})-F_{out}\sum_i C_i h_i(T)-Q_{ht}
$$

$$
\Big(\sum_i N_i c_{p,i}\Big)\frac{dT}{dt}=F\sum_i C_{in,i}\left[h_i(T_{in})-h_i(T)\right]-V\sum_k \Delta H_k(T)\,r_k-Q_{ht}
$$

The temperature-form convective term is reference-independent ($h_i(T_{in})-h_i(T)=\int_T^{T_{in}}c_{p,i}\,dT'$) and contains no $F_{out}$.

### What the code computes

Code, `Reactors.py:1046-1048`, `1054`, `294-302`, `1068-1069` ($C_i$ = holdup):

$$
\begin{aligned}
h_{in}&=1000\sum_i C_{in,i}h_i(T_{in})\ [\text{J/m}^3], \qquad h_{temp}=1000\sum_i C_i h_i(T)\ [\text{J/m}^3]\\
\text{flow\_term}&=F\,(h_{in}-h_{temp})\ [\text{W}], \qquad \text{source}=-1000\,V\sum_k \Delta H_k(T)\,r_k\ [\text{W}]\\
\text{ht\_term}&=U A\,(T-T_{ht}),\quad A=4V/\text{diam}+\text{area\_base}\\
\text{div}&=1000\,V\sum_i C_i c_{p,i}(T)\ [\text{J/K}], \qquad \frac{dT}{dt}=\frac{\text{flow\_term}+\text{source}-\text{ht\_term}}{\text{div}}\ [\text{K/s}]
\end{aligned}
$$

Difference from the temperature-form relation above (the issue's "spurious term"):

$$
\text{flow\_term}-1000\,F\sum_i C_{in,i}\left[h_i(T_{in})-h_i(T)\right]=1000\,F\sum_i\left(C_{in,i}-C_i\right)h_i(T)
$$

It is zero iff $\sum_i (C_{in,i}-C_i)h_i(T)=0$, e.g. $C=C_{in}$, or $T=T_{ref}$ (all $h_i=0$). Unlike the textbook term, it changes when `temp_ref` changes. The issue's line references (`1046-1048`, `1069`, `1289-1294`, `1233-1235`) match this snapshot.

### Units and basis on the path

| Quantity | Code symbol (`file:line`) | Units / basis |
| --- | --- | --- |
| holdup and feed concentration | `mole_conc`, `inlet_conc` (`Reactors.py:320-321`, `1019`) | mol/L (= kmol/m³), includes solvent as a species |
| solvent concentration | `conc_to_frac` (`ThermoModule.py:422-432`) | closure from pure molar volumes `mw/rho` (L/mol): $C_s=\left(1-\sum_{j\ne s}C_j\,mw_j/\rho_j\right)/(mw_s/\rho_s)$ |
| volume | `vol` state (`Reactors.py:340`) | m³ |
| feed flow | `vol_flow` (`Reactors.py:1018`, `1292`; test comment `flowsheet_tests.py:141`) | m³/s |
| `h_tempj`, `h_inj` | `ThermoModule.py:250-256` | J/mol per species, sensible from `T_ref` (liquid `cp_liq` polynomial) |
| `T_ref` (enthalpy) | `self.temp_ref` (`Reactors.py:161`, `1026`, `1043`) | K, default 298.15 (`1258`) |
| `cp_j` | `ThermoModule.py:159` | J/(mol·K) per species (`cpMole`, 2nd return value) |
| `deltah_rxn` | `ThermoModule.py:258-282` | J/mol, $\Delta H_{ref}+\sum_i \nu_{ik}\int_{T_{ref,rxn}}^{T}c_{p,i}$; reference `Kinetics.tref_hrxn`, separate from `temp_ref` |
| `rates` | `Reactors.py:1037-1039` (`overall_rates=False`) | per reaction, mol/(L·s) assumed from conc basis |
| `u_ht` | `Reactors.py:273` | W/(m²·K), `1/(1/h_conv + 1/h_conv,utility)` |
| jacket water | `Utilities.py:16-17` | `rho = 1000` kg/m³, `cp = 4180` J/(kg·K) |
| the `·1000` factors | `Reactors.py:1046-1047`, `1054`, `1068` | mol/L -> mol/m³ (equivalently V m³ -> L) |

### Conventions a checker needs

| Item | Behaviour (`file:line`) |
| --- | --- |
| species order | JSON key order of the property file (`ThermoModule.py:87`), copied to `name_species` (`Reactors.py:224`); fixture order `A, B, C, D, solvent` |
| participating species | `mask_species` (`Reactors.py:305-310`); rates scattered into full vector (`1006-1007`) |
| state vector | `[C_1..C_n, V, T, T_ht]` for `isothermal=False`, jacket (`Reactors.py:1316-1323`); RHS order material then energy (`1294`, `389`, `1087`) |
| name vs dim order | `name_states` reordered material-first (`Reactors.py:47-57`, `351`) while `dim_states` follows `states_di` insertion order (`352`); sizes agree here because `V`, `T`, `T_ht` are all dim 1 |
| shapes, integration | scalar `T` made `(1,)` (`1022`); `h_tempj`, `h_inj` are `(1, n)` (`ThermoModule.py:220`); `C` is `(n,)`; `flow_term` is `(1,)`; `cp_j` squeezed to `(n,)` (`163-165`) |
| shapes, post-processing | `retrieve_results` passes time vectors: `C` `(n_t, n)`, `h` `(n_t, n)`, feed broadcast with `np.outer` (`Connections.py:107-110`) |
| `isothermal=True` (default) | energy balance not integrated (`Reactors.py:385`); `T` from `Liquid_1.temp` (`376-378`); `retrieve_results` still calls `energy_balances(heat_prof=True)` and sets `ht_term = −(source + flow_term)` (`1057-1058`), so reported `q_ht` (`1189`) contains the same `flow_term` |
| `heat_prof` output | columns `[source, −ht_term, flow_term]` (`1062-1063`); only cols 0, 1 stored as `q_rxn`, `q_ht` (`1188-1189`) |
| `vol_ht` | semibatch uses `0.15·vol_tank` (`1079-1080`, `1273`); CSTR uses `0.15·V` (`1082`) |
| in-place mutation | `unit_model` writes `self.Liquid_1.temp` each RHS call (`380`); `retrieve_results` updates `Liquid_1` and aliases `Outlet = Liquid_1` (`1198-1201`); `conc_to_frac` overwrites the solvent entry of the array passed in (`ThermoModule.py:432`) |

## Compact trace

Illustrative, made-up two-species case (solute A, solvent S), constant $c_p$ so $h_i=c_{p,i}(T-298.15)$. Pure arithmetic, no PharmaPy import.

| Input | Value |
| --- | --- |
| `c_p` (A, S) | 150, 100 J/(mol·K) |
| holdup `C` (A, S), `T` | 0.1, 9.5 mol/L; 320 K |
| feed `C_in` (A, S), `T_in` | 2.0, 5.0 mol/L; 310 K |
| `F`, `V` | 1e-5 m³/s, 0.02 m³ |

```text
h(T=320)  = (3277.5, 2185.0) J/mol        h(T_in=310) = (1777.5, 1185.0) J/mol
h_in   = 1000·(2.0·1777.5 + 5.0·1185.0) =  9 480 000 J/m³
h_temp = 1000·(0.1·3277.5 + 9.5·2185.0) = 21 085 250 J/m³
code flow_term  = 1e-5·(9 480 000 − 21 085 250)                 = −116.05 W
textbook term   = 1e-5·1000·[2.0·(−1500) + 5.0·(−1000)]          =  −80.00 W
difference      = 1e-5·1000·[(1.9)·3277.5 + (−4.5)·2185.0]        =  −36.05 W
div = N·Cp      = 0.02·1000·(0.1·150 + 9.5·100)                  = 19 300 J/K
dT/dt error     = −36.05/19 300 = −1.87e-3 K/s  (≈ −6.7 K/h)
same case, T_ref = 273.15 K: code −157.30 W, textbook −80.00 W (unchanged)
```

Fixture scale (`tests/Flowsheet/flowsheet_tests.py:130-146`, t = 0 only, same arithmetic with the fixture's `cp_liq` polynomials, `mw`, `rho` from `tests/Flowsheet/data/compound_database.json`): holdup `C = (0, 0.66, 0, 0, 11.840)`, feed `C_in = (0.66, 0, 0, 0, 11.649)` mol/L (solvent from the closure), `T = 313`, `T_in = 313.15` K, `F = 0.03/7200` m³/s, `V = 0.03` m³. Code `flow_term ≈ −3.84 W`; textbook term `≈ +0.93 W`; difference `≈ −4.77 W`, i.e. `≈ −0.37 K/h` in `dT/dt` (`div ≈ 47 067 J/K`). Opposite sign at t = 0 here; later times not evaluated.

## Risks and reviewer checklist

Open questions and ambiguities (static reading could not settle these; no checks proposed):

- CSTR scope: in the derivation above the `F_out` terms cancel for any outflow, so the temperature-form convective term has the same `C_in` weighting for a CSTR as for a semibatch tank. The issue states the line-1048 form "is the correct in-minus-out form for a CSTR". Whether the expert accepts that statement is outside #87 but affects how far the divergence extends.
- Thermodynamic model: pure-component liquid `c_p` and sensible enthalpies, ideal mixing (no excess enthalpy, no heat of mixing). Whether this is the intended model is not documented on the path.
- Volume model: `dV/dt = F` (`Reactors.py:1292`) treats volume as additive and unchanged by reaction, while the solvent concentration in Phase objects is set by an ideal molar-volume closure (`ThermoModule.py:429-432`); the ODE integrates solvent concentration as an ordinary species. Consistency between these was not examined.
- Reaction term basis: whether `deltah_rxn` (per reaction) and `rates` (per reaction, `overall_rates=False`) share the same stoichiometric normalization (`Kinetics.py:633-637`) was not traced; not part of the issue.
- Mutation side effect: `updatePhase(mole_conc=dp['mole_conc'][-1])` (`Reactors.py:1198-1200`) passes a row that, via `np.split` (`Commons.py:125`), appears to be a view of the solver output, so the solvent entry of the last stored state may be overwritten by the closure value (`ThermoModule.py:432`). Inferred statically only.
- Inlet ordering: feed `mole_conc` is assumed to follow the holdup's species order (same property file); nothing on this path enforces it.
- Line drift: the issue cites `flowsheet_tests.py:131` for the trigger; in this snapshot `SemibatchReactor(isothermal=False, ...)` is at line 146.
- Magnitude over a run: the downstream effect on rates (Arrhenius `temp_term`, `Kinetics.py:444-464`) and concentration profiles needs simulation, which was not done.

Evidence (snapshot `3f2cc9d7d6`, static):

- `PharmaPy/Reactors.py` (`33-57`, `99-395`, `913-1410`), `PharmaPy/ThermoModule.py` (`14-330`, `375-470`), `PharmaPy/Phases.py` (`84-381`), `PharmaPy/Streams.py` (`105-222`), `PharmaPy/Connections.py` (`93-192`), `PharmaPy/Commons.py` (`118-138`, `188-219`), `PharmaPy/Kinetics.py` (`196-210`, `444-469`, `616-637`), `PharmaPy/Utilities.py` (`1-70`), `tests/Flowsheet/flowsheet_tests.py` (`100-175`), `tests/Flowsheet/data/compound_database.json`.
- Arithmetic: `python3 -I` with typed-in numbers (trace values above).
