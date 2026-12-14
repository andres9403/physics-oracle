# #46: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only; no review verdicts or run results. Not run: static reading.

**Headline:** In the continuous MSMPR crystallizer, the dilution correction for the liquid volume lost to crystallization uses the crystal density instead of the liquid density, while the batch and semibatch units use the liquid density.

**The error:**

$$
\frac{dc_j}{dt}\bigg|_{\text{code}}=\frac{1}{\phi}\left[\tau^{-1}\left(\phi_{in}c_{in,j}-\phi c_j\right)-R\left(\delta_{jt}-\frac{c_j}{\underbrace{\rho_s}_{\text{should be }\rho_L\text{ (per issue)}}}\right)\right]
$$

```python
dmat, transf = cryst.material_balances(t, params, u_inputs, rhos, mu_n=..., mass_conc=c, ...)
rho_sol = rhos[0][1]                                          # Crystallizers.py:2036  (rhos[0] = [liquid, solid], MixedPhases.py:260-272)
tau_inv = input_flow / vol                                    # Crystallizers.py:2055
phi = 1 - self.Solid_1.kv * mu_n[3]                           # Crystallizers.py:2060
flow_term = tau_inv * (input_conc*phi_in[0] - c_tank*phi)     # Crystallizers.py:2065
transf_term = transf * (self.kron_jtg - c_tank / rho_sol)     # Crystallizers.py:2066  # <-- issue: solid density in liquid dilution term
dcomp_dt = 1 / phi * (flow_term - transf_term)                # Crystallizers.py:2067
```

**Notation:** $c_j$ liquid-phase mass concentration of species $j$ [$\mathrm{kg\,m^{-3}}$ liquid]; $\rho_L$ liquid density, $\rho_s$ crystal (solid) density [$\mathrm{kg\,m^{-3}}$]; $R$ crystallization mass rate per slurry volume [$\mathrm{kg\,m^{-3}\,s^{-1}}$]; $\phi=1-k_v\mu_3$ liquid volume fraction [–]; $k_v$ volume shape factor [–]; $\mu_3$ third moment per slurry volume [$\mathrm{m^3\,m^{-3}}$]; $\tau^{-1}=Q/V$ inverse residence time [$\mathrm{s^{-1}}$]; $Q$ inlet flow [$\mathrm{m^3\,s^{-1}}$]; $V$ slurry volume [$\mathrm{m^3}$]; $\phi_{in}$ inlet liquid fraction [–]; $c_{in,j}$ inlet concentration [$\mathrm{kg\,m^{-3}}$]; $\delta_{jt}$ 1 for the crystallizing (target) species, else 0.

## TL;DR
- **Context:** `MSMPR.material_balances` gives $dc_j/dt$ and CSD derivatives for the continuous crystallizer. `SemibatchCryst` overrides it, so it does not use this code path.
- **c1:** in a closed tank, $\sum_j dc_j/dt=0$ when $\sum_j c_j=\rho_L$. The expected value is the constant 0. Blind spot: a per-species error whose sum is zero would pass.
- **c2:** each species: $dc_j/dt=-(R/\phi)(\delta_{jt}-c_j/\rho_L)$. The expected value is a closed form in numpy. Blind spot: the case is closed, so flow is not exercised.
- **c3:** $dc_j/dt$ does not depend on $\rho_s$ when $R$ is held fixed. Two code outputs are compared. Blind spot: any $\rho_s$-free term passes, including wrong ones.
- **Key differences:** c2 pins the value species by species. c1 checks one linear combination. c3 is metamorphic and is the only one with nonzero flow.
- **Main open question:** for this fixed-volume model with $\phi=1-k_v\mu_3$, is the liquid-density closure the physically intended one? All three assume it.

## The defect in detail
When solute leaves the liquid, the remaining liquid's volume shrinks, which concentrates every species; that is the $c_j/\rho$ term. If the liquid keeps its density, the volume lost is $R/\rho_L$, and the term leaves $\sum_j c_j=\rho_L$ unchanged. That is what batch (`Crystallizers.py:1633-1634`) and semibatch (`:2492-2496`) code. MSMPR uses $\rho_s$ (`:2036`, `:2066`), which corresponds to "the liquid volume lost equals the crystal volume gained". That is also the closure implied by $\phi=1-k_v\mu_3$ at fixed $V$ (`:2060`). The two forms differ by $(R c_j/\phi)(1/\rho_L-1/\rho_s)$, which vanishes only when $\rho_s=\rho_L$ or $R=0$.

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | balance closure (sum rule) | balance closure (per species) | metamorphic |
| Law it checks (one line) | $\sum_j dc_j/dt=0$, closed tank | $dc_j/dt=-(R/\phi)(\delta_{jt}-c_j/\rho_L)$ | $\partial(dc_j/dt)/\partial\rho_s=0$ at fixed $R$ |
| PharmaPy code it calls (`file:line`) | `MSMPR.material_balances` `Crystallizers.py:1977-2075` | same | same |
| Setup shortcuts (stubs, attributes set by hand, private methods) | `__new__` without `__init__`; `method_of_moments` stubbed; fake phases | same | same |
| Case (species, state, sizes) | 3 species, $c$ sums to 900; $\phi=0.9$; $\rho_s\in\{1400,2600\}$ | 3 species, sum 1050; $\phi=0.85$; $\rho_s=1500$ | 2 species, sum 1000; $\phi=0.92$; $Q\in\{0,2\times10^{-6}\}$ |
| Where the expected value comes from | constant 0 | numpy closed form, no PharmaPy | second PharmaPy call, $\rho_s$ changed |
| Numerical conventions the expected value shares with the code | none (algebraic) | $\phi=1-k_v\mu_3$; $R$ per slurry volume | none |
| Units and basis | `mass_conc`; $\mathrm{kg\,m^{-3}}$ | `mass_conc`; $\mathrm{kg\,m^{-3}}$ | `mass_conc`; $\mathrm{kg\,m^{-3}}$ |
| Tolerance, and the numerical error expected on this path | $10^{-6}$ relative; round-off $\sim10^{-15}$ | $10^{-6}$; round-off | $10^{-6}$; difference exactly 0 if $\rho_s$-free |
| Does the case reach the term the issue describes? | yes, `:2066` | yes, `:2066` | yes, `:2066` (and `:2065`) |

## c1

$$
\sum_j\frac{dc_j}{dt}=-\frac{R}{\phi}\left(1-\frac{\sum_j c_j}{\rho_L}\right)=0\quad\text{when }\sum_j c_j=\rho_L
$$

**The idea.**
1. Principle: the liquid's mass per volume is its density. If crystallization does not change the liquid density, the total of the concentrations has to stay equal to $\rho_L$.
2. Derivation: liquid mass and volume both drop, by $R$ and by $R/\rho_L$. So $\sum_j dc_j/dt=-(R/\phi)(\sum_j\delta_{jt}-\sum_j c_j/\rho_L)=-(R/\phi)(1-1)=0$.
3. Case: $Q=0$ removes the flow term. The kinetics are stubbed so that $R$ is fixed. $c=(120,30,750)$ sums exactly to $\rho_L=900$. Two values of $\rho_s$ show that the crystal density has no effect.
4. Defect: with $\rho_s$, the sum becomes $-(R/\phi)(1-\rho_L/\rho_s)\neq0$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** It holds under constant-$\rho_L$ liquid accounting, which batch and semibatch use (`Crystallizers.py:1633-1634`, `:2492`). MSMPR's own volume bookkeeping, fixed $V$ with $\phi=1-k_v\mu_3$ (`:2055`, `:2060`), implies the liquid loses $R/\rho_s$ instead. The brief flags the same tension, and batch carries a TODO about it at `:1633`. The candidate's assumption 4 ("crystal density has no effect") is the issue's claim, not something the code establishes. In a real run, PharmaPy's ideal-mixing closure (`ThermoModule.py:609-613`) makes $\rho_L$ depend on composition, so constant $\rho_L$ is an approximation.
- **Is the expected value independent of the implementation?** Yes. It is the literal 0, and PharmaPy supplies only the observed sum.
- **Conventions physics does not fix:** species ordering does not matter for a sum. Target index 0 is set by hand (`kron_jtg`).
- **Units, basis, tolerance.** `basis='mass_conc'`, so the `:2069-2071` rescaling is skipped. The residual is normalized by $R/\phi$. The tolerance of $10^{-6}$ is far above round-off.
- **Could it fail?** Yes. Pre-fix residual $=1-\rho_L/\rho_s$: for $\rho_s=1400$, $1-900/1400=0.357$; for $\rho_s=2600$, $1-900/2600=0.654$. Worst case 0.654. With $\rho_L$ in `:2066`, the residual is round-off.
- **Open:** a per-species error that keeps the sum fixed would pass, for example a wrong target index or $\delta$ mis-scaled together with $c/\rho$. Whether a fix that reads $\rho_L$ from `self.Liquid_1.getDensity()` instead of `rhos[0][0]` returns the same value: the stub returns `rho_liq` either way, so this case cannot tell them apart.

## c2

$$
\frac{dc_j}{dt}=-\frac{R}{\phi}\left(\delta_{jt}-\frac{c_j}{\rho_L}\right)
$$

**The idea.**
1. Principle: conservation of each species' mass in the liquid, plus a liquid-volume balance at constant liquid density.
2. Derivation: $d(c_jV_L)/dt=-RV\delta_{jt}$, $dV_L/dt=-RV/\rho_L$, $V_L=\phi V$. Then $\phi V\,dc_j/dt=-RV\delta_{jt}+c_jRV/\rho_L$. Divide by $\phi V$.
3. Case: closed tank ($Q=0$), with $R$ fixed by the stub. $c=(200,50,800)$ sums to $\rho_L=1050$. $\rho_s=1500$ is set different from $\rho_L$ so the two choices separate.
4. Defect: the solvent and impurity rows are under-concentrated and the target row over-depleted, by $(R/\phi)c_j(1/\rho_L-1/\rho_s)$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The same closure question as c1: constant-$\rho_L$ liquid accounting versus the solid-volume closure implied by `:2060` at fixed $V$. The derivation does not need constant $V$. It does take $V_L=\phi V$ with $\phi$ from `:2060`.
- **Is the expected value independent of the implementation?** It is computed in numpy from inputs and does not call PharmaPy. Its form matches the sibling units' transfer term divided by $\phi$ (`:1634`, `:2492`).
- **Conventions physics does not fix:** $R$ is per slurry volume, as in MSMPR (`:2075` docstring). The target index is 0. Both are set by the candidate and used consistently.
- **Units, basis, tolerance.** $\mathrm{kg\,m^{-3}\,s^{-1}}$ in `mass_conc` basis. The residual is the maximum absolute deviation divided by the maximum $\lvert$expected$\rvert$. The tolerance of $10^{-6}$ is far above round-off.
- **Could it fail?** Yes. By hand: $R/\phi=0.8/0.85=0.9412$. The expected value is $-0.9412\times(0.8095,-0.0476,-0.7619)=(-0.7619,0.0448,0.7171)$, so the scale is 0.7619. The deviation is $0.9412\cdot c_j\cdot(1/1050-1/1500)$, with $1/1050-1/1500=2.857\times10^{-4}$. Its maximum is at $c=800$: $0.2151$. Residual $\approx0.2151/0.7619=0.282$.
- **Open:** the flow term `:2065` and the `1D-FVM` branch (`:2046-2051`) are not exercised, nor is `mass_frac` (`:2069-2071`). Whether the expert accepts the constant-$\rho_L$ closure as the model's physics is the same question as for c1.

## c3

$$
\left.\frac{\partial}{\partial\rho_s}\frac{dc_j}{dt}\right|_{R,\,c,\,\phi,\,Q}=0
$$

**The idea.**
1. Principle: the liquid balance needs only how much mass leaves the liquid. How much space the crystals occupy belongs to the solid phase.
2. Derivation: if the liquid volume lost is $R/\rho_L$, then $\rho_s$ does not appear in the $c_j$ equation. So two evaluations that differ only in $\rho_s$ must give identical $dc_j/dt$.
3. Case: the kinetics are stubbed, which removes the legitimate route $R\propto\rho_s$ (`:494-495`). $\rho_s\in\{1300,2500\}$. $Q=0$ isolates crystallization, and $Q=2\times10^{-6}$ with $V=10^{-3}$ ($\tau^{-1}=2\times10^{-3}\,\mathrm{s^{-1}}$) adds the flow term with $c_{in}\neq c$.
4. Defect: $\rho_s$ in `:2066` makes the two runs differ by $(R/\phi)c_j(1/\rho_{s,a}-1/\rho_{s,b})$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** It holds under the constant-$\rho_L$ closure. Under the solid-volume closure that $\phi=1-k_v\mu_3$ implies, the liquid term does depend on $\rho_s$. Same open closure question as c1 and c2.
- **Is the expected value independent of the implementation?** No. Both sides come from `material_balances`, which is a metamorphic relation. It does not say what value the derivative should take, so a fix that dropped the $c_j/\rho$ term, or used $\rho_{L,in}$ or $\phi$-scaled forms, would also pass.
- **Conventions physics does not fix:** none. The flow term is identical in both runs and cancels.
- **Units, basis, tolerance.** `mass_conc` basis. The difference is normalized by the larger $\max\lvert d\rvert$. Post-fix the difference is exactly 0, because `rho_sol` then reaches only the stubbed kinetics (`:2044-2045`).
- **Could it fail?** Yes. By hand, $R/\phi=0.6/0.92=0.6522$ and $1/1300-1/2500=3.692\times10^{-4}$. The maximum deviation, at $c=820$, is $0.6522\times820\times3.692\times10^{-4}=0.1975$.
  - With $Q=0$: $d_a=(-0.5619,0.4114)$ and $d_b=(-0.6052,0.2139)$, giving a ratio of $0.1975/0.6052=0.326$.
  - With $Q>0$: the flow contribution is $2\times10^{-3}(250-165.6,\,750-754.4)/0.92=(0.1835,-0.0096)$. That gives $d_b=(-0.4217,0.2043)$ and a ratio of $0.1975/0.4217=0.468$.
- **Open:** whether proving $\rho_s$-independence without pinning the value is enough for the expert's notion of exercising the claimed code. The $Q>0$ case shows the flow term has no $\rho_s$ in it, but it does not check that term's form.

## Overlap
- All three call only `MSMPR.material_balances` with the same harness. They share the `__new__` bypass, the stubbed `method_of_moments`, `method='moments'` and `basis='mass_conc'`. None of them reaches `unit_model` (`:558-656`), `Slurry.getDensity` ordering (`MixedPhases.py:260-272`), the default `1D-FVM` branch, or the `mass_frac` rescaling.
- c2 implies c1: summing c2's per-species law with $\sum_j c_j=\rho_L$ gives c1. c1 constrains only that sum.
- c2 implies c3 in the closed case, since its expected value has no $\rho_s$. Only c3 has a flowing case. Only c2 pins absolute per-species values.
- The harness's `assimulo` stub is redundant for `Crystallizers.py` itself, which imports the lazy `PharmaPy._assimulo` (`Crystallizers.py:4`, `_assimulo.py:101-171`). `Commons.py:15-19` falls back on `ImportError`, so the stub should not break import.

## Questions for the expert
1. (all) In a fixed-volume MSMPR with $\phi=1-k_v\mu_3$ (`Crystallizers.py:2055`, `:2060`), is the constant-$\rho_L$ liquid closure the model's intended physics, or is the $\rho_s$ (solid-volume) closure? Every candidate's law depends on this.
2. (c1) Is a single sum rule, $\sum_j dc_j/dt=0$, enough to exercise the term, given that it cannot detect per-species errors that cancel in the sum?
3. (c2) Is the closed form, which has the same shape as the batch/semibatch expression, independent physics or a copy of a sibling implementation's convention?
4. (c3) Does a metamorphic "$\rho_s$-independence" check meaningfully exercise the defect, given that any $\rho_s$-free replacement passes?
5. (all) Is the use of `__new__`, hand-set attributes and a stubbed `method_of_moments` acceptable as exercising `MSMPR.material_balances`? Should the untested `unit_model` density ordering (`:575`, `:628`) count against coverage?
