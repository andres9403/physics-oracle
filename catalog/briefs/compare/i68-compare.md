# #68: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only; no review verdicts or run results. Not run: static reading.

**Headline:** The crystallizer tank temperature equations have four problems. A continuous tank declared adiabatic crashes on a jacket that does not exist. A jacketed semibatch tank crashes on cooling-water settings that are never stored. A plain liquid feed brings its heat per kilogram while the tank's heat is counted per cubic metre. In the semibatch tank, the slurry enthalpy over-counts the solids because a helper overwrote the volume fractions.

**The error:**

$$
V C\frac{dT}{dt}=Q\Big(\underbrace{\hat h_{\mathrm{in}}}_{\text{should be }\rho_{\mathrm{in}}\hat h_{\mathrm{in}}}-H_{sp}\Big)-\Delta H_c R_v V-\underbrace{UA\,(T-T_j)}_{\text{should be }0\text{ if adiabatic}},\qquad H_{sp}^{\text{semibatch}}=\phi_l\rho_l\hat h_l+\underbrace{\tfrac{\phi_s}{\phi_l}}_{\text{should be }\phi_s}\rho_s\hat h_s
$$

```python
rhs = cr.unit_model(0.0, states)                         # Crystallizers.py:531
h_in = self.Inlet.getEnthalpy(temp=inlet_temp)           # Crystallizers.py:593  <-- issue: J/kg, tank side J/m^3
flow_term = input_flow * (h_in - h_sp)                   # Crystallizers.py:1903 (MSMPR); :2224 semibatch
ht_term = self.u_ht*area_ht*(temp - temp_ht)             # Crystallizers.py:1909 <-- issue: no adiabatic branch, temp_ht None
return dtemp_dt, dtht_dt                                 # Crystallizers.py:1930 <-- issue: 2 equations for 1 state
capacitance = self.Slurry.getCp(temp, phis, rho_susp, times_vliq=True)  # Crystallizers.py:2210
    volfracs[1] *= 1/volfracs[0]                         # MixedPhases.py:339 <-- issue: mutates caller's phis
h_sp = self.Slurry.getEnthalpy(temp, phis, rho_susp)     # Crystallizers.py:2212 (reuses mutated phis)
tht_in = self.temp_ht_in                                 # Crystallizers.py:2243 <-- issue: attribute never assigned
```

**Notation:**
- $T$: tank temperature [K]; $T_{\mathrm{in}}$: feed temperature [K]; $T_j$: jacket temperature [K]; $T_{\mathrm{ref}}=298.15$ K.
- $Q$: volumetric feed flow [$\mathrm{m^3\,s^{-1}}$]; $V$: tank (slurry or liquid) volume [$\mathrm{m^3}$].
- $\hat h$: specific enthalpy [$\mathrm{J\,kg^{-1}}$]; $H_{sp}$: slurry enthalpy per slurry volume [$\mathrm{J\,m^{-3}}$].
- $C$: volumetric heat capacity [$\mathrm{J\,m^{-3}\,K^{-1}}$]; $c_p$: specific heat capacity [$\mathrm{J\,kg^{-1}\,K^{-1}}$].
- $\rho_l,\rho_s,\rho_{\mathrm{in}}$: liquid, solid and feed densities [$\mathrm{kg\,m^{-3}}$]; $\phi_l,\phi_s$: liquid and solid volume fractions [-].
- $\Delta H_c$: heat of crystallization [$\mathrm{J\,kg^{-1}}$]; $R_v$: crystallization rate [$\mathrm{kg\,m^{-3}\,s^{-1}}$]; $U$: overall heat-transfer coefficient [$\mathrm{W\,m^{-2}\,K^{-1}}$]; $A$: wall area [$\mathrm{m^2}$].

## TL;DR
- **Context:** The tank and jacket temperature right-hand sides of the `MSMPR` and `SemibatchCryst` crystallizers, together with the `Slurry` enthalpy and $C$ helpers they call.
- **c1:** Checks that `getEnthalpy` returns $\phi_l\rho_l\hat h_l+\phi_s\rho_s\hat h_s$ after a `getCp(times_vliq=True)` call, and that $\phi$ is unchanged. The expected value comes from integrating the database $c_p$ polynomials by hand. It tests only the helper, not a crystallizer.
- **c2:** Takes an adiabatic MSMPR with liquid only and checks $dT/dt=(Q/V)(\hat h(T_{\mathrm{in}})-\hat h(T))/c_p$ and the RHS length. The expected value comes from the hand-integrated $c_p$. Kinetics and inputs are stubbed out.
- **c3:** Takes a jacketed semibatch tank with liquid only and $T_j=T_{j,\mathrm{in}}=T$. It checks the same $dT/dt$ and $dT_j/dt=0$. The jacket part is zero by construction.
- **Key differences:** c1 covers defect 4 only, at the helper level. c2 covers defects 1 and 3; c3 covers defects 2 and 3. Neither c2 nor c3 has solids, so neither can see defect 4.
- **Key differences:** In c1 the absolute enthalpy depends on $T_{\mathrm{ref}}$. In c2 and c3, $T_{\mathrm{ref}}$ cancels because $\rho_{\mathrm{in}}=\rho$.
- **Main open question:** Is "`getCp` must not modify its input" a physical law (c1)? And is a jacket equation that vanishes by symmetry enough to exercise defect 2 (c3)?

## The defect in detail
The tank energy balance is in watts. The feed's heat flow therefore has to be $Q\rho_{\mathrm{in}}\hat h_{\mathrm{in}}$ (equivalently $Q H_{\mathrm{in}}$), the same per-volume basis as $QH_{sp}$. For a plain liquid feed the code passes $\hat h_{\mathrm{in}}$ in $\mathrm{J\,kg^{-1}}$ (`Crystallizers.py:593`, default `basis='mass'` at `Phases.py:368`). The slurry feed branch is per volume (`Crystallizers.py:587`, `MixedPhases.py:312`).

The issue also points out three more problems:
- An adiabatic tank should have no wall term and no jacket equation. MSMPR has neither an `adiabatic` test (`Crystallizers.py:1906-1909`) nor a single-equation return (`:1930`).
- The semibatch jacket should take its inlet temperature and flow from the utility, as `BatchCryst` does (`:1595-1597`). Instead it reads attributes that are never set (`:2243-2244`).
- The slurry heat capacity helper should not rewrite the caller's fractions (`MixedPhases.py:339`).

When the defects vanish:
- The basis mismatch goes away only for a slurry inlet.
- The fraction mutation does nothing when $\phi_s=0$ ($0\cdot 1/\phi_l=0$).

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | metamorphic | balance closure | balance closure |
| Law it checks (one line) | $H_{sp}$ mixing rule; fractions unchanged by `getCp` | adiabatic CSTR: $dT/dt$ from feed enthalpy | semibatch: $dT/dt$ from feed; $dT_j/dt=0$ |
| PharmaPy code it calls (`file:line`) | `MixedPhases.py:297-343` | `Crystallizers.py:531-625`, `:1879-1930` | `Crystallizers.py:531-625`, `:2193-2255` |
| Setup shortcuts (stubs, attributes set by hand, private methods) | sets `Liquid_1`, `Solid_1` on bare `Slurry()` | stubs `get_inputs`, `material_balances`, assimulo; sets `diam_tank`, `area_base` | same stubs; sets `diam_tank`, `area_base` |
| Case (species, state, sizes) | 5 species, $w_A=0.1$; $T=330$; $\phi=(0.8,0.2)$ | same liquid; $T=310$, $T_{\mathrm{in}}=330$; $V=0.01$; 20 bins, all zero | as c2, plus $T_j=T$ and $V_{tank}=0.02$ |
| Where the expected value comes from | hand-integrated database $c_p$ polynomials | hand-integrated $\hat h$, $c_p$ | hand-integrated $\hat h$, $c_p$; $0$ for jacket |
| Numerical conventions the expected value shares with the code | $T_{\mathrm{ref}}=298.15$ K; densities passed in | none visible ($T_{\mathrm{ref}}$ cancels) | none visible ($T_{\mathrm{ref}}$ cancels) |
| Units and basis | $\mathrm{J\,m^{-3}}$, relative | $\mathrm{K\,s^{-1}}$, relative | $\mathrm{K\,s^{-1}}$, relative to $dT/dt$ |
| Tolerance, and the numerical error expected on this path | $10^{-6}$; algebra only, round-off | $10^{-6}$; one RHS call, round-off | $10^{-6}$; one RHS call, round-off |
| Does the case reach the term the issue describes? | defect 4 (helper only) | defects 1 and 3 | defects 2 and 3; not 4 ($\phi_s=0$) |

## c1

$$
H_{sp}(T)=\phi_l\rho_l\hat h_l(T)+\phi_s\rho_s\hat h_s(T),\qquad (\phi_l,\phi_s)\ \text{unchanged by a prior heat-capacity query}
$$

**The idea.** A state function cannot depend on the order in which properties are queried. Asking for the heat capacity first must therefore leave the enthalpy unchanged.
1. Principle: enthalpy is an extensive state function, and the slurry is an ideal mixture of two phases.
2. Derivation:
   - Per phase, $\hat h_k=\sum_i w_{k,i}\,(1000/M_i)\int_{T_{\mathrm{ref}}}^{T}c_{p,i}\,dT'$.
   - Per volume of slurry, weight each phase by $\phi_k\rho_k$.
   - $\phi_l+\phi_s=1$ is a property of the state and must not change.
3. Case design:
   - $\phi_s=0.2$ makes the $1/\phi_l$ inflation visible.
   - Both a list and an ndarray are tried, because the crystallizers pass lists (`Crystallizers.py:1890`, `:2206`).
   - `times_vliq=True` copies the semibatch call (`:2210-2211`).
4. Defect: `MixedPhases.py:339` turns `phis[1]` into $0.2/0.8=0.25$ before `getEnthalpy`.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?**
  - The mixing rule is exactly the code's per-volume formula (`MixedPhases.py:312`).
  - Phase enthalpies are mass-fraction weighted polynomial integrals (`ThermoModule.py:212-233`).
  - "Fractions unchanged" is a contract on the helper's API. Physics does not say it. In the crystallizer it matters only through `Crystallizers.py:2210-2212`.
  - The solid has `eps` fractions of the other species (`Phases.py:878-879`); the contribution is of order $10^{-16}$.
- **Is the expected value independent of the implementation?**
  - $\hat h_l$ and $\hat h_s$ come from c1's own polynomial integration of the database (`tests/Flowsheet/data/compound_database.json`).
  - $\rho_l,\rho_s$ are computed by c1 and passed into `getEnthalpy`, so the code's density path (`ThermoModule.py:306`) is not tested. Only the input is shared.
- **Conventions physics does not fix:** $T_{\mathrm{ref}}=298.15$ K is hardcoded. It matches the code default (`Phases.py:367`, `:1203`), and the absolute $H_{sp}$ depends on it. No grid or quadrature is involved.
- **Units, basis, tolerance:**
  - $\mathrm{J\,m^{-3}}$ throughout.
  - `cp_solid` is $1600\ \mathrm{J\,mol^{-1}\,K^{-1}}$ and $M_A=100$, so $\hat c_{p,s}=16\,000\ \mathrm{J\,kg^{-1}\,K^{-1}}$ (json:3,7).
  - Tolerance is $10^{-6}$ relative on a purely algebraic path.
- **Could it fail?** Pre-fix: `r_frac` is $\lvert 0.25-0.2\rvert=0.05$ exactly. A rough hand estimate of `r_h`:
  - Solid enthalpy: $\hat h_s=16\,000\times31.85=509\,600$ J/kg.
  - Solid term $=0.2\cdot1230\cdot509\,600\approx1.254\times10^8$; the inflation adds $0.05\cdot1230\cdot509\,600\approx3.13\times10^7$.
  - Liquid term: with $\rho_l\approx913$ and $\hat h_l\approx52\,000$, it is $\approx3.8\times10^7$.
  - So `r_h` $\approx3.13/16.3\approx0.19$ (approximate).
- **Open:**
  - The check passes only if the copy happens inside `getCp`. If a fix copied `phis` inside `SemibatchCryst` instead, it would still fail.
  - The `getCp` return value itself is never compared.

## c2

$$
\frac{dT}{dt}=\frac{Q\rho_{\mathrm{in}}\,[\hat h(T_{\mathrm{in}})-\hat h(T)]}{\rho V c_p(T)}\overset{\rho_{\mathrm{in}}=\rho}{=}\frac{Q}{V}\,\frac{\hat h(T_{\mathrm{in}})-\hat h(T)}{c_p(T)},\qquad \dim\dot x=\dim x
$$

**The idea.** In an insulated, constant-volume stirred tank, the temperature changes only because warmer feed replaces tank contents.
1. Principle: unsteady CSTR energy conservation with no work, no heat loss and no reaction.
2. Derivation:
   - $\rho V c_p\,dT/dt=Q\rho_{\mathrm{in}}\hat h_{\mathrm{in}}-Q\rho\hat h$ (the $\hat h$-weighted mass balance is removed).
   - With equal compositions, $\rho_{\mathrm{in}}=\rho$ and $T_{\mathrm{ref}}$ cancels.
   - An adiabatic tank has one temperature state, so it needs one equation.
3. Case design:
   - A zero distribution means $\phi_l=1$ (`Crystallizers.py:1888`), so $C=\rho c_p$.
   - The stubbed `material_balances` returns rate $0$, so the source term is 0 (`:1904`).
   - The same `w` in feed and tank gives $\rho_{\mathrm{in}}=\rho$.
   - The `LiquidStream` feed sends it into the liquid branch (`:588-593`).
4. Defects: the jacket term at `:1909` raises, and if it did not, `:1903` would mix $\mathrm{J\,kg^{-1}}$ with $\mathrm{J\,m^{-3}}$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?**
  - State layout for `adiabatic=True` is `distrib`, `mass_conc`, `temp` (`Crystallizers.py:368-369`, `:376`, `:386-390`; no `vol` state for MSMPR, `:381`), so the 26-element state vector matches.
  - `vol` comes from `Slurry.vol` (`Commons.py:198`), which is $V_l+V_s=0.01$ (`MixedPhases.py:128`). It is not `cr.vol_tank`.
  - Densities do not depend on temperature (`ThermoModule.py:284-292`), so $\rho_{\mathrm{in}}=\rho$ up to round-off.
- **Is the expected value independent of the implementation?** Yes: $\hat h$ and $c_p$ are computed from the json polynomials without calling PharmaPy.
- **Conventions physics does not fix:** none visible. The bin grid is irrelevant with zero crystals, and $T_{\mathrm{ref}}$ cancels in the difference.
- **Units, basis, tolerance:** $\mathrm{K\,s^{-1}}$, relative $10^{-6}$. Hand estimate:
  - $c_p(310)\approx1616$, $\hat h(310)\approx19\,150$, $\hat h(330)\approx52\,070$.
  - Expected $dT/dt\approx2\times10^{-3}\cdot32\,920/1616\approx0.041\ \mathrm{K\,s^{-1}}$.
- **Could it fail?**
  - Pre-fix, no Utility is assigned, so `self.u_ht` (set only at `Crystallizers.py:319`) is missing. `:1909` raises `AttributeError` (not the issue's `TypeError`), which is caught, and the check returns $10^6$.
  - If only defect 1 were fixed, the numerator becomes $\hat h_{\mathrm{in}}-\rho\hat h\approx52\,070-913\cdot19\,150\approx-1.74\times10^7$ instead of $32\,920$. The residual would be $\approx530$ (approximate).
- **Open:**
  - A fix that still calls `self.Utility.get_inputs` unconditionally (`:1918`) with `_Utility=None` (`:135`) would also return $10^6$.
  - Whether the assimulo stub is enough for every transitive import (`Commons.py:16`) cannot be settled statically.

## c3

$$
\frac{dT}{dt}=\frac{Q\rho_{\mathrm{in}}[\hat h(T_{\mathrm{in}})-\hat h(T)]}{\rho V c_p(T)},\qquad \left.\frac{dT_j}{dt}\right|_{T_j=T=T_{j,\mathrm{in}}}=0
$$

**The idea.** In a fed tank with no outflow, the feed's heat goes into a growing holdup. If the jacket, its inlet water and the tank are all at the same temperature, nothing flows through the wall.
1. Principle: semibatch energy conservation together with the total mass balance.
2. Derivation:
   - $d(\rho V\hat h)/dt=Q\rho_{\mathrm{in}}\hat h_{\mathrm{in}}$ and $d(\rho V)/dt=Q\rho_{\mathrm{in}}$.
   - Subtracting $\hat h$ times the mass balance gives $\rho Vc_p\,dT/dt=Q\rho_{\mathrm{in}}(\hat h_{\mathrm{in}}-\hat h)$.
   - Jacket: both of its terms are proportional to $(T_{j,\mathrm{in}}-T_j)$ or $(T_j-T)$, which are $0$ here.
3. Case design:
   - `adiabatic=False` adds `temp` and `temp_ht` (`Crystallizers.py:391-392`).
   - $T_j=T$ makes $UA(T-T_j)=0$ (`:2234`).
   - $\phi_s=0$ gives $C=\rho c_p$, `dens_slurry`$=\rho_l$ and $H_{sp}=\rho_l\hat h$ (`:2205-2212`).
   - The `CoolingWater` constructor and `h_conv` match `Utilities.py:13-18`.
4. Defects: `:2243` raises, and if it did not, `:2224` would use $Q\hat h_{\mathrm{in}}$ in $\mathrm{J\,kg^{-1}}$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?**
  - The code's form, $\mathtt{flow}-\mathtt{accum}=Q\rho_{\mathrm{in}}\hat h_{\mathrm{in}}-Q\rho_{\mathrm{in}}H_{sp}/\rho_{sl}$ (`:2221-2224`), reduces to the candidate's law once the feed basis matches.
  - The state order distrib, mass_conc, vol, temp, temp_ht (`:373`, `:376`, `:382-384`, `:392`) matches the index use `n+nsp+1` and `n+nsp+2`.
- **Is the expected value independent of the implementation?** $\hat h$ and $c_p$ are computed by hand, as in c2. The jacket target is exactly $0$ by symmetry, and $(T-T)$ is exactly $0.0$ in floating point.
- **Conventions physics does not fix:** none visible.
  - The hardcoded $4180$ and $1000$ (`:2245-2246`) and the factor $0.14V_{tank}$ (`:2247`) all multiply zero.
  - So the jacket check cannot tell whether `Utility.cp`/`.rho` are used, as the issue asks.
- **Units, basis, tolerance:**
  - Both residuals are scaled by $\lvert dT/dt\rvert\approx0.041$, with tolerance $10^{-6}$.
  - `vol` state is $V=0.01$ (liquid). `Liquid_1.vol` is also $0.01$.
- **Could it fail?**
  - Pre-fix, `self.temp_ht_in` at `:2243` raises `AttributeError`, which is caught, and the check returns $10^6$.
  - With only defect 2 fixed, the same $\approx530$ residual as in c2 follows from $Q\hat h_{\mathrm{in}}-Q\rho\hat h$.
  - Defect 4 is invisible here: $0\cdot1/1=0$ at `MixedPhases.py:339`.
- **Open:**
  - A post-fix `Utility.get_inputs` goes through `Connections.get_inputs_new`. Whether that works for a plain `CoolingWater` (`Utilities.py:67-71`) was not traced.

## Overlap
- c2 and c3 both test the feed-basis term (defect 3) with the same fixture, same $\hat h$ and $c_p$ code, and same numbers. They differ only in MSMPR vs semibatch, and in defect 1 vs defect 2.
- Only c1 reaches defect 4, and only at the `Slurry` helper level, not through `SemibatchCryst`.
- None of the three has solids inside a crystallizer RHS, a nonzero latent-heat source, or a nonzero jacket driving force.

## Questions for the expert
1. c1: Is "a heat-capacity query must leave the caller's fraction list unchanged" a physical law, or an API contract that a fix located in `SemibatchCryst` could legitimately break?
2. c1: The expected absolute $H_{sp}$ uses $T_{\mathrm{ref}}=298.15$ K, the same as the code. Is this reference state a shared convention of the kind the rubric means?
3. c1: Does a check on the `Slurry` helper alone "exercise the code it claims to" for a defect whose consequence is in the semibatch temperature?
4. c2: The pre-fix failure comes from a missing `u_ht` (`Crystallizers.py:1909`), not the reported `TypeError`. Does it matter that any exception is scored as $10^6$?
5. c3: The jacket equation is checked only where both of its terms vanish identically. Is that enough to exercise defect 2, given that $T_{j,\mathrm{in}}$, the jacket flow, $c_p$ and $\rho$ of the water all multiply zero?
6. c2/c3: The kinetics and `get_inputs` are replaced by stubs. Is the RHS evaluated this way still "the code it claims to" test?
