# #87: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only. It contains no review verdicts and no run results; nothing was run, only read.

**Headline:** In a non-isothermal semibatch reactor, the temperature equation subtracts the enthalpy of a liquid of tank composition leaving the vessel, but nothing leaves the vessel. The predicted temperature drifts whenever the feed composition differs from the tank contents.

**The error:** the code's temperature equation, which `SemibatchReactor` inherits from the CSTR:

$$
\Big(\sum_i N_i c_{p,i}(T)\Big)\frac{dT}{dt}=F\Big[\sum_i C_{in,i}\,h_i(T_{in})-\sum_i \underbrace{C_i}_{\text{should be } C_{in,i}}h_i(T)\Big]+\dot Q_{rxn}-\dot Q_{ht}
$$

Expected form for a vessel with no outflow:

$$
\Big(\sum_i N_i c_{p,i}\Big)\frac{dT}{dt}=F\sum_i C_{in,i}\big[h_i(T_{in})-h_i(T)\big]+\dot Q_{rxn}-\dot Q_{ht}
$$

```python
dT_dt = SemibatchReactor(...).unit_model(t, states)[n_species + 1]   # SemibatchReactor has no override
_, cp_j = self.Liquid_1.getCpPure(temp)                                # Reactors.py:1025
h_tempj = self.Liquid_1.getEnthalpy(temp, self.temp_ref, total_h=False, basis='mole')  # Reactors.py:1026
h_inj = stream.getEnthalpy(inlet_temp, temp_ref=self.temp_ref, total_h=False, basis='mole')  # Reactors.py:1043
h_in = (inlet_conc * h_inj).sum(axis=1) * 1000                         # Reactors.py:1046
h_temp = (mole_conc * h_tempj).sum(axis=1) * 1000                      # Reactors.py:1047  <-- issue: holdup C_i, not feed C_in,i
flow_term = inlet_flow * (h_in - h_temp)                               # Reactors.py:1048
div = vol * np.dot(mole_conc * 1000, cp_j)                             # Reactors.py:1068
dtemp_dt = (flow_term + source_term - ht_term) / div                   # Reactors.py:1069
```

**Notation:**
- $T$, $T_{in}$: tank and feed temperature [K]
- $T_{ref}$: enthalpy reference temperature [K]
- $C_i$, $C_{in,i}$: molar concentration of species $i$ (solvent included) in the tank and in the feed [$\mathrm{mol\,L^{-1}}$]
- $N_i = 1000\,V C_i$: moles of $i$ held in the tank [mol]
- $V$: liquid volume [$\mathrm{m^3}$]
- $F$: feed flow [$\mathrm{m^3\,s^{-1}}$]
- $c_{p,i}$: pure-liquid molar heat capacity [$\mathrm{J\,mol^{-1}\,K^{-1}}$]
- $h_i(T)=\int_{T_{ref}}^{T}c_{p,i}\,dT'$: molar sensible enthalpy [$\mathrm{J\,mol^{-1}}$]
- $\dot Q_{rxn}$: heat released by reaction [W]
- $\dot Q_{ht}$: heat removed through the jacket [W]

## TL;DR
- **Context:** `CSTR.energy_balances` gives $dT/dt$ for the CSTR and also, through inheritance, for `SemibatchReactor` when `isothermal=False`. Every candidate evaluates one right-hand-side call through `unit_model`.
- **c1:** Checks that the rate of change of total holdup enthalpy equals the enthalpy brought in by the feed, at $T_{in}\neq T$. It builds $h_i$ and $c_{p,i}$ from the database itself but takes $\dot C_i,\dot V,\dot T$ from PharmaPy. Blind spot: it shares the code's $c_p$ polynomial and species order.
- **c2:** With $T_{in}=T$, no reaction and no jacket duty, it expects $dT/dt=0$ exactly. Blind spot: it never tests the size of the inlet sensible-heat term or of $\sum N_i c_{p,i}$.
- **c3:** Checks that $dT/dt$ does not change when $T_{ref}$ changes (a metamorphic relation between two PharmaPy outputs). Blind spot: any error that does not depend on $T_{ref}$ passes.
- **Key differences:** Only c1 checks a quantitative heat-in balance at $T_{in}\neq T$. c2 and c3 test invariances that the expected form satisfies but that some other faulty forms also satisfy.
- **Key differences (cont.):** All three use the same setup: fixture database, holdup B plus solvent, feed A plus solvent, $k=10^{-20}$, jacket temperature set to $T$.
- **Main open question:** Is each invariance (zero, closure, $T_{ref}$-independence) narrow enough to pin down the issue's term? And does c1's reuse of the $c_p$ polynomial count as an independent derivation of the expected value?

## The defect in detail
A semibatch tank only gains material. In the temperature form of the energy balance, the feed's contribution is therefore the heat needed to bring the fed material from $T_{in}$ to $T$, weighted by feed composition. The code instead subtracts the enthalpy of a stream with tank composition, as a CSTR would (`Reactors.py:1047-1048`). The material balance has no outflow: $dV/dt=F$ (`Reactors.py:1292`) and $dC_i/dt=(F/V)(C_{in,i}-C_i)+R_i$ (`Reactors.py:1009`). The leftover term is $1000F\sum_i (C_{in,i}-C_i)h_i(T)$ [W]. It vanishes only when the tank and feed compositions match, or when every $h_i(T)=0$ (that is, $T=T_{ref}$). Unlike the expected form, it changes with $T_{ref}$. The issue proposes replacing $C_i$ with $C_{in,i}$ in the subtracted term; I have not seen the developers' actual fix.

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | balance closure | balance closure (zero) | metamorphic |
| Law it checks (one line) | $\frac{d}{dt}(V\sum C_i h_i)=F\sum C_{in,i}h_i(T_{in})$ | $dT/dt=0$ if $T_{in}=T$ | $dT/dt$ invariant under $T_{ref}$ |
| PharmaPy code it calls (`file:line`) | `unit_model` `Reactors.py:369-395` → `1289`, `1013-1091` | same | same, also `temp_ref` at `Reactors.py:1026,1043` |
| Setup shortcuts (stubs, attributes set by hand, private methods) | manual `set_names()`; state vector built by hand; no `solve_unit` | same | same |
| Case (species, state, sizes) | 5 species; $V=0.03$; $(T,T_{in})=(340,300),(320,360)$ | $T=T_{in}\in\{340,310\}$ | $(340,310),(315,345)$; $T_{ref}\in\{250,350\}$ vs $298.15$ |
| Where the expected value comes from | own $c_p$ polynomial integration plus PharmaPy's $\dot C,\dot V,\dot T$ | the constant $0$ | PharmaPy at $T_{ref}=298.15$ |
| Numerical conventions the expected value shares with the code | `cp_liq` polynomial form, JSON key order | none | none |
| Units and basis | $\times1000$ mol/L→mol/m³ on both sides | $\lvert\dot T\rvert\,(V/F)/T$, dimensionless | relative difference |
| Tolerance, and the numerical error expected on this path | $10^{-6}$; one algebraic call, round-off only | $10^{-6}$; round-off only | $10^{-6}$; round-off only |
| Does the case reach the term the issue describes? | yes, $C\neq C_{in}$ | yes, $C\neq C_{in}$ | yes, $C\neq C_{in}$ |

## c1

$$
\dot V\sum_i C_i h_i(T)+V\sum_i \dot C_i h_i(T)+V\Big(\sum_i C_i c_{p,i}\Big)\dot T=F\sum_i C_{in,i}h_i(T_{in})
$$

(All $C$ terms in mol/m³ here, i.e. $1000\times$ the code value.)

**The idea.**
1. Principle: conservation of energy for an open system with one inlet and no outlet. With no reaction and no jacket duty, the holdup enthalpy changes only by what the feed carries in.
2. Derivation:
   - Ideal mixing gives $H=\sum_i N_i h_i(T)$ with $N_i=VC_i$.
   - The product rule gives $\dot H=\dot V\sum C_ih_i+V\sum\dot C_ih_i+(\sum N_ic_{p,i})\dot T$.
   - The open-system energy balance with no outflow gives $\dot H=F\sum C_{in,i}h_i(T_{in})$.
3. Test case:
   - Species A is absent from the holdup, so the elementary rate $k\,C_AC_B=0$ and $\dot Q_{rxn}=0$.
   - The jacket state equals $T$, so $\dot Q_{ht}=0$.
   - $T_{in}\neq T$ exercises both enthalpy terms and the heat-capacity term.
4. Defect: the code's $\dot T$ carries the extra $1000F\sum(C_{in,i}-C_i)h_i(T)$, so the closure is off by exactly that amount.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?**
  - The code's thermodynamics are pure-component sensible enthalpies with no mixing term (`ThermoModule.py:210-218`, `total_h=False` at `Reactors.py:1026`).
  - The material balance is $\dot C_i=(F/V)(C_{in,i}-C_i)+R_i$ (`Reactors.py:1009`), with $\dot V=F$ (`1292`).
  - Substituting gives $\dot V\sum C_ih_i+V\sum\dot C_ih_i=F\sum C_{in,i}h_i(T)$, so c1 reduces to the expected temperature form above.
  - Rate is zero: elementary kinetics with $C_A=0$ (`Kinetics.py:626-632`), and the default `delta_hrxn=0` (`Kinetics.py:226`).
  - Heat transfer is zero: `temp_ht`$=T$ gives $\dot Q_{ht}=u A(T-T)=0$ (`Reactors.py:299-300`).
  - The law is independent of $T_{ref}$ as long as the same $T_{ref}$ is used throughout, and c1 passes the same $298.15$ to the reactor and to its own enthalpies.
- **Is the expected value independent of the implementation?**
  - $h_i$ and $c_{p,i}$ come from c1's `_enthalpy_and_cp`, which reads `cp_liq` from the JSON and integrates the polynomial analytically. This is the same closed form the code uses (`ThermoModule.py:212-218`, `159`).
  - $\dot C,\dot V,\dot T$ come from PharmaPy. The closure therefore relates PharmaPy's own material and energy derivatives.
- **Conventions physics does not fix:**
  - Species order: JSON key order (`ThermoModule.py:87`) matches the code. All `cp_liq` arrays have five entries (`compound_database.json:6,21,38,53,69`), so no zero padding is involved.
  - The polynomial $c_p$ is data, not a quadrature rule. The integral is exact in both places.
- **Units, basis, tolerance:**
  - Both sides are converted to mol/m³ ($\times1000$), consistent with `Reactors.py:1046-1047,1068`.
  - The residual is normalised by $F\sum C_{in,i}(\lvert h_i(T_{in})\rvert+\lvert h_i(T)\rvert)$.
  - It is a single algebraic evaluation (no ODE solve), so round-off is far below $10^{-6}$.
- **Could it fail?** Yes. Hand estimate for $(T,T_{in})=(340,300)$:
  - Inputs: polynomial for A, C, D and solvent (identical), $h(340)\approx5110.8$, $h(300)\approx220.5$; for B, $h_B(340)\approx8580.9$ J/mol.
  - Solvent concentrations from the closure (`ThermoModule.py:429-432`): holdup $(1-3\cdot50/864.7)/(72.107/887.6)=10.174$; feed $(1-3\cdot100/1230)/0.081238=9.307$ mol/L.
  - Leftover term: $\sum(C_{in,i}-C_i)h_i(340)=(3-0.867)\cdot5110.8-3\cdot8580.9\approx-14841$.
  - Scale: $12.307\cdot(220.5+5110.8)\approx65612$.
  - Residual $\approx0.226$, against a tolerance of $10^{-6}$. The second case was not computed.
- **Open:**
  - The database path is relative (`tests/Flowsheet/data/compound_database.json`), so the check depends on the working directory.
  - The check bypasses `solve_unit` (`Reactors.py:1296-1323`). The `states` order follows `name_states` (material first, `Reactors.py:47-57,351`), which matches `unit_model`'s unpacking because every non-concentration state has dimension 1 (`352`).

## c2

$$
\Big(\sum_i N_i c_{p,i}\Big)\frac{dT}{dt}=F\sum_i C_{in,i}\big[h_i(T)-h_i(T)\big]=0\qquad(T_{in}=T)
$$

**The idea.**
1. Principle: energy conservation for an ideal mixture with no heat of mixing. Adding liquid at the tank temperature carries no net sensible heat.
2. Derivation:
   - Start from the expected temperature form.
   - Set $T_{in}=T$, so each $h_i(T_{in})-h_i(T)=0$.
   - With $\dot Q_{rxn}=\dot Q_{ht}=0$, this gives $\dot T=0$.
3. Test case: same zero reaction and zero jacket duty as c1. The feed composition (A plus solvent) differs from the holdup (B plus solvent), which is the only way the issue's term can show up.
4. Defect: $\dot T$ becomes $1000F\sum(C_{in,i}-C_i)h_i(T)/\big(1000V\sum C_ic_{p,i}\big)\neq0$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** Same model facts as c1. No excess-enthalpy term exists on the path (`ThermoModule.py:250-256`). Heat transfer is zero (`Reactors.py:300`) and the rate is zero (`Kinetics.py:632`).
- **Is the expected value independent of the implementation?** Yes: it is the constant $0$.
- **Conventions physics does not fix:** none used in the expected value.
- **Units, basis, tolerance:**
  - The residual $\lvert\dot T\rvert\,(V/F)/T$ is the temperature change over one fill time ($V/F=7200$ s) relative to $T$, so it is dimensionless.
  - Tolerance $10^{-6}$ against round-off from one evaluation.
- **Could it fail?** Yes. Hand estimate at $T=340$:
  - Residual $=\lvert\sum(C_{in,i}-C_i)h_i\rvert/(T\sum C_ic_{p,i})$.
  - Heat capacities: $c_{p,B}(340)\approx209.5$; polynomial for the other species $\approx125.4$.
  - Denominator: $340\cdot(3\cdot209.5+10.174\cdot125.4)\approx647{,}000$.
  - Residual $\approx14841/647{,}000\approx0.023$, matching the candidate's own claim of about $2\times10^{-2}$.
- **What it does not constrain:** at $T_{in}=T$ the expected inlet term is identically zero. Any patch that makes the flow term vanish at $T_{in}=T$ would pass, including one that drops the flow term entirely or weights both enthalpies by holdup $C_i$. It also does not check the normaliser $\sum N_ic_{p,i}$ (`Reactors.py:1068`).
- **Open:** same path and bypass notes as c1.

## c3

$$
\frac{dT}{dt}\Big|_{T_{ref}=T'}=\frac{dT}{dt}\Big|_{T_{ref}=298.15},\qquad T'\in\{250,350\}\ \mathrm{K}
$$

**The idea.**
1. Principle: only enthalpy differences are physical, so the choice of reference temperature cannot change a predicted rate.
2. Derivation:
   - Changing the reference gives $h_i^{T'}(T)=h_i^{298}(T)-\int_{298.15}^{T'}c_{p,i}$.
   - In the expected form each pair $h_i(T_{in})-h_i(T)$ loses that constant, so $\dot T$ is unchanged.
   - In the code's form the shift is $-1000F\sum_i(C_{in,i}-C_i)\int_{298.15}^{T'}c_{p,i}$, which is not zero.
3. Test case:
   - No reaction and no jacket duty, so only the flow term can depend on $T_{ref}$.
   - The reaction-heat reference `tref_hrxn` is a separate parameter (`Kinetics.py:227,306`) and is left unchanged.
   - References on both sides of 298.15 are tested.
4. Defect: the shift above changes $\dot T$ by an amount proportional to the composition difference.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?**
  - `temp_ref` enters the reactor only at `Reactors.py:1026` and `1043` (it is stored at `161`). `getHeatOfRxn` uses `tref_dh` (`Reactors.py:1031-1035`).
  - $\dot Q_{rxn}=0$ in this case anyway, because the rate is zero.
  - Under the expected form the invariance holds.
- **Is the expected value independent of the implementation?** No. Both sides are PharmaPy outputs; it is a metamorphic relation.
- **Conventions physics does not fix:** none.
- **Units, basis, tolerance:** the residual is a relative difference normalised by $\max(\lvert\dot T_1\rvert,\lvert\dot T_2\rvert)$, with tolerance $10^{-6}$. At $T_{in}\neq T$ the expected $\dot T$ is not zero, so the denominator is not degenerate.
- **Could it fail?** Yes, whenever $\sum_i(C_{in,i}-C_i)\int_{298.15}^{T'}c_{p,i}\neq0$. Here B has a different polynomial from A and the solvent, and $C_{in}\neq C$, so the sum is non-zero. I did not hand-compute the magnitude; the candidate claims $0.1$ to $0.5$.
- **What it does not constrain:** any error that does not depend on $T_{ref}$ passes. Examples: dropping the flow term, using holdup-weighted $F\sum C_i[h_i(T_{in})-h_i(T)]$, or a wrong $\sum N_ic_{p,i}$.
- **Open:** same path and bypass notes as c1.

## Overlap
- All three use the same fixture and the same zero-reaction, zero-jacket setup, and all reach `Reactors.py:1047-1048` with $C\neq C_{in}$.
- c1 is the only one that checks the size of the heat-in term at $T_{in}\neq T$ and the heat-capacity normaliser.
- c2 is the special case of c1's relation at $T_{in}=T$; it uses no external enthalpy data.
- c3 tests a different property, reference invariance. It is the only one that varies a constructor argument.
- The issue's leftover term trips all three. The alternative faulty forms listed under c2 and c3 would pass those two but not c1.

## Questions for the expert
1. c1: The $c_{p,i}$ polynomial from the database is shared with the code. Is that model data (so the expected value counts as independent), or a convention copied from the implementation?
2. c1: The closure mixes PharmaPy's $\dot C$ and $\dot V$ with its $\dot T$. Is a balance relation among the code's own derivatives acceptable as an independent derivation?
3. c2: Is "zero temperature change at $T_{in}=T$" specific enough to the issue's term, given the alternative faulty forms that would also give zero?
4. c3: Is reference-temperature invariance enough on its own to count as exercising the defect, given that $T_{ref}$-independent errors pass?
5. All: Does calling `unit_model` with a hand-built state vector after a manual `set_names()` (rather than `solve_unit`, `Reactors.py:1296-1323`) count as exercising the code the check claims to?
