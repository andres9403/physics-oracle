# #22: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only; no review verdicts or run results. Not run: static reading.

**Headline:** When the first reactant of a reaction (in database order) has a stoichiometric coefficient other than one, the reactor energy balances multiply the heat of reaction for the reaction as written by the consumption rate of that reactant, not by the rate of the reaction itself. The reaction heat for that reaction then comes out too large by that coefficient.

**The error:**

$$
\dot Q_{\text{rxn,code}} = -1000\,V\sum_i \Delta H_{\text{rxn},i}(T)\;\underbrace{r_i}_{\text{should be } \dot\xi_i = r_i/s_i}
$$

```python
q = reactor.energy_balances(t, conc, vol, T, T_ht, None, heat_prof=True)[0, 0]
first_negative = (stoich_matrix < 0).argmax(axis=1)            # Kinetics.py:279
self.normalized_stoich = stoich_matrix.T / abs(ref_stoich)     # Kinetics.py:285
rxn_rates = temp_terms * f_terms                               # Kinetics.py:816
total_rates = np.dot(rxn_rates, self.normalized_stoich.T)      # Kinetics.py:818  (dC/dt = nu/s * r)
delta_cp = np.dot(integral, stoich_matrix.T)                   # ThermoModule.py:276 (raw nu)
deltah_rxn = self.Liquid_1.getHeatOfRxn(stoich, temp, ...)     # Reactors.py:717
rates = self.Kinetics.get_rxn_rates(..., overall_rates=False)  # Reactors.py:720
source_term = -(deltah_rxn * rates).sum(axis=1) * vol * 1000   # Reactors.py:728  # <-- issue: as-written dH times reference-reactant rate
```

**Notation:** $\dot Q_{\text{rxn}}$ reaction heat source [$\mathrm{W}$]; $V$ liquid volume [$\mathrm{m^3}$]; $\Delta H_{\text{rxn},i}$ heat of reaction $i$ per mole of reaction as written [$\mathrm{J\,mol^{-1}}$]; $\nu_{ij}$ as-written stoichiometric coefficient of species $j$ in reaction $i$ [-]; $s_i=\lvert\nu_{i,\text{ref}}\rvert$ coefficient of the first reactant of reaction $i$ in database order [-]; $r_i$ per-reaction rate returned by the code [$\mathrm{mol\,L^{-1}\,s^{-1}}$]; $\dot\xi_i$ extent rate per volume [$\mathrm{mol\,L^{-1}\,s^{-1}}$]; $C_j$ molar concentration [$\mathrm{mol\,L^{-1}}$]; $c_{p,j}$ liquid molar heat capacity [$\mathrm{J\,mol^{-1}\,K^{-1}}$]; $T$, $T_{\text{ref}}$ temperature and heat-of-reaction reference temperature [$\mathrm{K}$]; $\lambda$ positive scale factor on a reaction equation [-].

## TL;DR
- **Context:** `BatchReactor.energy_balances` turns $\Delta H_{\text{rxn},i}(T)$ and $r_i$ into $\dot Q_{\text{rxn}}$ and $dT/dt$. The same product appears in the CSTR, semibatch and PFR energy balances.
- **c1:** checks $\dot Q_{\text{rxn}}=-1000V\sum_i\Delta H_i\dot\xi_i$ at $T=T_{\text{ref}}$, taking $\dot\xi_i=\dot C_{j^*}/\nu_{ij^*}$ from PharmaPy's own species balance. Blind spot: Kirchhoff term, $dT/dt$ and heat capacity are not reached.
- **c2:** checks that the heat per mole of A stays the same when the equation and its $\Delta H$ are scaled by $\lambda$ ($\lambda=\tfrac12,2$). Both sides are PharmaPy outputs. Blind spot: one reaction only, and any error that scales out with $\lambda$ goes unseen.
- **c3:** checks $\big(\sum_j C_jc_{p,j}\big)\,dT/dt=-\sum_i\Delta H_i(T)\dot\xi_i$ at $T\neq T_{\text{ref}}$, with Kirchhoff by Gauss–Legendre quadrature of the database $c_p$. Blind spot: it rebuilds the code's heat-capacity formula.
- **Key differences:** c1 and c3 compare against a value built outside the energy balance, with $\dot\xi$ read off the material balance. c2 is a relation between two PharmaPy runs. Only c3 reaches the Kirchhoff and $dT/dt$ path. c1 and c3 include a network with $s=2$ and $s=3$.
- **Main open question:** does `delta_hrxn` mean per mole of reaction as written? The docstring says only "J/mol_rxn". All three assume it does.

## The defect in detail
The species balances treat $r_i$ as the consumption rate of the reference reactant: $\dot C_j=\sum_i(\nu_{ij}/s_i)\,r_i$, so the extent rate is $\dot\xi_i=r_i/s_i$. The heat of reaction, including its Kirchhoff term built with raw $\nu$ (`ThermoModule.py:276`), is per reaction as written. A consistent heat source is $-1000V\sum_i\Delta H_i\,r_i/s_i$. The issue says this can be done either by dividing $\Delta H$ by $s_i$ or by feeding normalized stoichiometry. Reactions with $s_i=1$ are unaffected, and so are isothermal species profiles for irreversible kinetics.

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | balance closure on $\dot Q$ | metamorphic (scaling of equation) | balance closure on $dT/dt$ |
| Law it checks (one line) | $\dot Q=-1000V\sum\Delta H_i\dot\xi_i$ | $\dot Q/(-\dot n_A)$ invariant under $\nu,\Delta H\to\lambda\nu,\lambda\Delta H$ | $NC_p\,dT/dt=-\sum\Delta H_i(T)\dot\xi_i\cdot1000V$ |
| PharmaPy code it calls (`file:line`) | `material_balances` `Reactors.py:676`; `energy_balances` `:695-743` | same two methods | `material_balances` `:676`; `energy_balances` `:744-765` |
| Setup shortcuts (stubs, attributes set by hand, private methods) | `Liquid_1`, `mask_species`, `conc_inert`, `u_ht`, `diam`, `area_base` set by hand; no `Phases` | same as c1 | same as c1; also reads JSON directly |
| Case (species, state, sizes) | $2A\to B$; $A\to2B$; $2A\to B$ plus $3B\to C$; $T=298.15$ | $2A\to B$, $A\to\tfrac12B$, $4A\to2B$; $T=298.15$ | $2A\to B$ at 320 K; two-reaction network at 335 K |
| Where the expected value comes from | $\Delta H$ input times $\dot\xi$ from PharmaPy $\dot C$ | PharmaPy's own $2A\to B$ result | Hand Kirchhoff and $NC_p$, with $\dot\xi$ from PharmaPy $\dot C$ |
| Numerical conventions the expected value shares with the code | none beyond $1000\,\mathrm{L/m^3}$ | none (ratio of outputs) | $N c_p$ capacitance form; same $c_p$ polynomial data |
| Units and basis | W; $\Delta H$ per reaction as written | J per mol A; as-written $\Delta H$ | K/s; as-written $\Delta H$ and $\nu$ |
| Tolerance, and the numerical error expected on this path | $10^{-6}$; algebraic, round-off about $10^{-14}$ | $10^{-6}$; algebraic | $10^{-6}$; 10-point Gauss–Legendre exact for degree-4 $c_p$ |
| Does the case reach the term the issue describes? | yes, $s=2,3$ (case 2: $s=1$ control) | yes, $s=1,2,4$ | yes, $s=2,3$, plus Kirchhoff term |

## c1

$$
\dot Q_{\text{rxn}} = -1000\,V\sum_i \Delta H_{\text{rxn},i}\,\dot\xi_i,\qquad \dot\xi_i=\frac{1}{\nu_{ij^*}}\frac{dC_{j^*}}{dt}
$$

**The idea.**
1. Principle: the heat released equals the enthalpy per unit reaction as written times the number of units of reaction per second.
2. Derivation: the species balance gives $\dot C_{j^*}=\nu_{ij^*}\dot\xi_i$ when $j^*$ appears only in reaction $i$. Solving gives $\dot\xi_i=\dot C_{j^*}/\nu_{ij^*}$. Then $\dot Q=-\sum_i\Delta H_i\dot\xi_i\cdot1000V$.
3. Case design: $T=T_{\text{ref}}$ makes the Kirchhoff term exactly zero, because `val**exp - temp_ref**exp` is evaluated on identical floats (`ThermoModule.py:273`). `u_ht=0` and bath mode remove heat transfer (`Reactors.py:322-323`). Case 2 ($s=1$) is a control. Case 3 identifies reaction 1 through A and reaction 2 through C.
4. Under the defect, $\dot Q_{\text{code}}$ is $s_i$ times too large for each reaction.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The material balance is $\dot C=r\,\tilde\nu^{\mathsf T}$ (`Kinetics.py:818`, `Reactors.py:679,691`), so $\dot C_A/\nu_A$ recovers $\dot\xi$ on the as-written basis. Bath mode and zero $U$ give `ht_term = 0`, and the non-isothermal `heat_prof` column 0 is `+source_term` (`Reactors.py:740-741`). Assumption: `delta_hrxn` is per reaction as written. The docstring says only J/mol_rxn (`Kinetics.py:204`). The Kirchhoff term with raw $\nu$ (`ThermoModule.py:276`) fits that reading.
- **Is the expected value independent of the implementation?** $\Delta H$ is the input number. $\dot\xi$ comes from PharmaPy's `material_balances`, which is not the code being challenged. The candidate does not call `getHeatOfRxn` or `get_rxn_rates(overall_rates=False)` for the expected value. If a patch moved the rate onto an extent basis instead, $\dot C/\nu$ would still give $\dot\xi$.
- **Conventions physics does not fix:** the partic lists are already in DB order (`A,B,C`), so the permutation at `Kinetics.py:249-252` is not exercised. The only constant is the $1000\,\mathrm{L/m^3}$ factor.
- **Units, basis, tolerance:** W on both sides, with mol/L, m³ and ×1000 as in `Reactors.py:728`. The `eps` added to $k$ and $E_a$ (`Kinetics.py:334-335`) enters both sides through the same rates.
- **Could it fail?** By-hand pre-fix arithmetic, with default orders equal to the coefficients (`Kinetics.py:344-346`):
  - Case 1: $r=0.3\cdot1.2^2=0.432$ and $\dot\xi=0.216$. Expected $5\times10^4\cdot0.216\cdot2=21600$ W; code $43200$ W; residual $1.0$.
  - Case 2: residual $0$.
  - Case 3: $r_1=0.432$ and $r_2=0.05\cdot0.8^3=0.0256$, so $\dot\xi_2=0.0256/3=0.008533$. Expected $(10800+170.7)\cdot2=21941$ W; code $(21600+512)\cdot2=44224$ W; residual about $1.016$.
  - If $\Delta H$ is divided by $s_i$, all three residuals drop to round-off.
- **Open:** the relative JSON path needs the working directory to be the repo root. Hand-set attributes skip `set_names`; the values used (`mask_species`, `conc_inert`) match what `energy_balances` reads (`Reactors.py:701-708`).

## c2

$$
\frac{\dot Q_{\text{rxn}}[\lambda\nu,\lambda\Delta H]}{-\dot n_A[\lambda\nu,\lambda\Delta H]}=\frac{\dot Q_{\text{rxn}}[\nu,\Delta H]}{-\dot n_A[\nu,\Delta H]}
$$
with $\dot n_A = 1000\,V\,dC_A/dt$ the rate of change of moles of A [$\mathrm{mol\,s^{-1}}$].

**The idea.**
1. Principle: a reaction equation can be rescaled freely. $\Delta H$ scales with $\lambda$ and the extent with $1/\lambda$, so heat per mole of A consumed does not change.
2. Derivation: $\dot n_A=\lambda\nu_A\cdot\dot\xi/\lambda\cdot1000V$ and $\dot Q=-\lambda\Delta H\cdot\dot\xi/\lambda\cdot1000V$. Their ratio $-\Delta H/\nu_A$ does not depend on $\lambda$.
3. Case design: `params_f=[2.0]` fixes second order in A for all three forms (parsed at `Kinetics.py:349-357`), so the rates match. $T=T_{\text{ref}}$ removes the Kirchhoff term. Bath mode with $U=0$ removes heat transfer.
4. Under the defect the ratio equals $-\Delta H$ as entered, so it scales with $\lambda$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** In the code, $\dot C_A=-r$ for all three forms because A is the reference ($\tilde\nu_A=-1$, `Kinetics.py:285`). $\dot Q=-\Delta H\,r\cdot1000V$ (`Reactors.py:728`). Invariance needs `delta_hrxn` to be on the as-written basis (stated as an assumption).
- **Is the expected value independent of the implementation?** No outside number is used. Both sides are PharmaPy outputs, so this is a metamorphic relation. The reference form $2A\to B$ is itself affected by the defect.
- **Conventions physics does not fix:** none used. The ratio cancels $r$, $V$ and the factor 1000.
- **Units, basis, tolerance:** J per mol A. Algebraic, tolerance $10^{-6}$.
- **Could it fail?** By-hand pre-fix arithmetic, with $r=0.2\cdot0.9^2=0.162$ and $-\dot n_A=0.243$ mol/s:
  - $2A\to B$: $6\times10^4\cdot0.243=14580$ W, ratio $60000$.
  - $A\to\tfrac12B$: ratio $30000$.
  - $4A\to2B$: ratio $120000$.
  - Residual $=\max(30000,60000)/60000=1.0$. After a basis-consistent change, all three ratios are $30000$ and the residual is 0.
  - It cannot detect an error common to all forms, such as a wrong ×1000 or a missing $V$, or an error in multi-reaction coupling.
- **Open:** the same working-directory dependence as c1.

## c3

$$
\Big(\sum_j C_jc_{p,j}(T)\Big)\frac{dT}{dt}=-\sum_i\Big[\Delta H^\circ_i+\int_{T_{\text{ref}}}^{T}\sum_j\nu_{ij}c_{p,j}\,d\tau\Big]\dot\xi_i
$$

**The idea.**
1. Principle: energy conservation in an adiabatic, constant-volume, ideal liquid batch with no work.
2. Derivation: total heat capacity times $dT/dt$ equals the reaction heat. Kirchhoff carries $\Delta H$ from $T_{\text{ref}}$ to $T$ with as-written $\nu$. As in c1, $\dot\xi_i=\dot C_{j^*}/\nu_{ij^*}$. The factor $1000V$ cancels.
3. Case design: $T=320$ and $335$ K switch the Kirchhoff term on. Inerts (C and solvent, or solvent only) enter the capacitance. Bath mode with $U=0$ makes the reactor adiabatic.
4. Under the defect, $dT/dt_{\text{code}}$ is too large by $s$ for a single reaction, and by a weighted mix of $s_1=2$ and $s_2=3$ in the network.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The code computes `(source_term - ht_term)/capacitance` with capacitance `vol*dot(conc_all*1000, cp_j)` (`Reactors.py:745-747`). The heat capacities are molar liquid polynomials (`ThermoModule.py:159`). Inerts fill `conc_all` (`Reactors.py:707-708`). Bath mode adds no `temp_ht` state, so the output is `dtemp_dt` (`Reactors.py:670,765`). Assumption: ideal mixture with $c_p\approx c_v$ for liquids, and `delta_hrxn` per reaction as written.
- **Is the expected value independent of the implementation?** Kirchhoff is computed by 10-point Gauss–Legendre quadrature of the JSON polynomials. The code uses the term-by-term antiderivative (`ThermoModule.py:266-274`). For degree $\le4$ both are exact, so no quadrature rule is shared. The capacitance $\sum_j C_jc_{p,j}\cdot1000V$ has the same form as `Reactors.py:746`. `np.polyval(c[::-1], ·)` reverses the low-to-high coefficients, which matches `getCpPure` (`ThermoModule.py:159`). $\dot\xi$ comes from PharmaPy's `material_balances`, as in c1.
- **Conventions physics does not fix:** capacitance as $\sum n_jc_{p,j}$ evaluated at the current $T$. Species are mapped into DB order by name (`names.index`), mirroring `Kinetics.py:249-252`. Inerts are assigned in DB order of the unmasked species, as in the code.
- **Units, basis, tolerance:** K/s. Tolerance $10^{-6}$. Round-off in $T^{k+1}-T_{\text{ref}}^{k+1}$ near 300 K is far below that.
- **Could it fail?** Case 1 is a single reaction, so the Kirchhoff and capacitance factors are the same on both sides. The pre-fix ratio is exactly $2$, giving residual $1.0$. For case 2 I did not compute the residual by hand. It lies between 1 and 2 if both $\Delta H_i(T)$ stay negative; my rough estimate of the Kirchhoff shift is a few percent of $\Delta H$. A heat-capacity defect would also make c3 fail, independently of #22.
- **Open:** I have not checked the size of the Kirchhoff term for reaction 2 at 335 K. The same working-directory dependence as c1 applies.

## Overlap
- c1 and c3 use the same species-identification method and the same two-reaction network. c3 adds the Kirchhoff term at $T\neq T_{\text{ref}}$, the heat capacity and the $dT/dt$ output (`Reactors.py:744-747`). c1 isolates $\dot Q$ alone through `heat_prof`.
- c1's case 2 ($s=1$) is a pre-fix control that should already pass; neither of the others has one.
- c2 is the only check whose expected value is another PharmaPy run, and the only one varying $\lambda$ on one reaction. It covers $s=4$. It does not test multi-reaction coupling or an absolute heat scale.
- None reaches the CSTR, semibatch or PFR energy balances (`Reactors.py:1094,1634,1784`), the reversible van't Hoff path (`Kinetics.py:470-485`), or a case where DB order differs from the order the species are written.

## Questions for the expert
1. (all) Should `delta_hrxn` be read as per mole of reaction as written (`Kinetics.py:204`, consistent with raw $\nu$ in `ThermoModule.py:276`)? If it is per mole of reference reactant, the pre-fix code is self-consistent, and every candidate's law needs an assumption the code does not make.
2. (c1, c3) Does taking $\dot\xi$ from PharmaPy's own `material_balances` count as an independent expected value, given that the issue concerns energy versus material consistency rather than the material balance?
3. (c2) Can a scaling-invariance relation between PharmaPy outputs fail meaningfully here, given that pre-fix it gives residual $1.0$ and any basis-consistent patch gives 0? Is the blindness to common-mode errors acceptable for this issue?
4. (c3) Is the capacitance $\sum_j C_jc_{p,j}\cdot1000V$ a law physics fixes for an ideal liquid batch, or a modelling convention copied from `Reactors.py:746`?
5. (c1, c2, c3) Is it acceptable that each check calls methods on a hand-assembled `BatchReactor` (no `Phases`, `Liquid_1` set to a `ThermoPhysicalManager`), rather than through `solve_unit`?
