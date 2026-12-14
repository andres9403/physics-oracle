# #25: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only; no review verdicts or run results. Not run: static reading.

**Headline:** When the mixer combines streams that carry crystals, its adiabatic energy balance multiplies each stream's enthalpy per kg of slurry by the stream's liquid mass only, so the crystals' heat content is left out and the mixing temperature comes out off whenever the inlets differ in solids loading.

**The error:**

$$
\sum_i \underbrace{m_{L,i}}_{\text{should be } m_{L,i}+m_{S,i}}\,\hat h_i(T_i)\;=\;\underbrace{\Big(\sum_i m_{L,i}\Big)}_{\text{should be } \sum_i (m_{L,i}+m_{S,i})}\,\hat h_{\text{out}}(T_{\text{out}})
$$

```python
temp_out = self.energy_balance(u_inputs)                     # Containers.py:506
mass_in = u_inputs['mass_liq']                               # Containers.py:348  <-- issue: liquid mass only
h_in.append(inlet.getEnthalpy(temp_in[ind],                  # Containers.py:354
                              mass_frac=massfrac_in[ind],    # Containers.py:355
                              distrib=distrib_in[ind]))      # Containers.py:356
h_out = self.Outlet.getEnthalpy(temp)                        # Containers.py:362
balance = mass_in.dot(h_in) - sum(mass_in) * h_out           # Containers.py:364  <-- issue: solid mass dropped on both sides
temp_bce = newton(temp_root, temp_seed)                      # Containers.py:369
```

**Notation:** $m_{L,i}$, $m_{S,i}$ liquid and solid mass of inlet $i$ [$\mathrm{kg}$]; $\hat h_i$ specific enthalpy of inlet $i$ per kg of total slurry [$\mathrm{J\,kg^{-1}}$]; $\hat h_{\text{out}}$ the same for the outlet; $T_i$, $T_{\text{out}}$ inlet and outlet temperatures [$\mathrm{K}$]; $T_{\text{ref}}=298.15\,\mathrm{K}$ enthalpy reference; $c_{p,L}$, $c_{p,S}$ constant liquid and solid specific heats [$\mathrm{J\,kg^{-1}\,K^{-1}}$]; $M_L=\sum_i m_{L,i}$, $M_S=\sum_i m_{S,i}$ outlet phase masses [$\mathrm{kg}$].

## TL;DR
- **Context:** `Mixer.energy_balance` solves the adiabatic $T_{\text{out}}$ on the solids path of `Mixer.solve_unit` (slurry/cake inlets).
- **c1:** checks that $T_{\text{out}}$ is the heat-capacity-weighted mean $\sum_i C_i T_i/\sum_i C_i$ with $C_i=m_{L,i}c_{p,L}+m_{S,i}c_{p,S}$; the expected value is a hand formula; every PharmaPy object is a stub.
- **c2:** uses $c_{p,L}=c_{p,S}$, so $T_{\text{out}}$ is the total-mass-weighted mean; hand formula; blind to how phase heat capacities are weighted.
- **c3:** checks that the phase-resolved first-law residual vanishes at the code's $T_{\text{out}}$, for a slurry mixed with a solids-free liquid; also runs the liquid-inlet branch.
- **Key differences:** c1 and c2 compare against an independent temperature; c3 scores the code's temperature with a hand enthalpy balance; c2 is a special case of c1.
- **Shared:** all three call `energy_balance` directly, with stubs whose `getEnthalpy` is per kg of slurry by default; the real `Slurry.getEnthalpy` defaults to per m³ and takes different keywords.
- **Main open question:** does a stub that follows the issue's per-kg slurry model count as "the model being simulated", given that the real `Slurry` interface differs?

## The defect in detail
The inlet enthalpies are specific values, per kg of whole slurry, but the code multiplies them by the liquid mass alone (`Containers.py:348`, `364`). The result is not the inlet enthalpy flow. The physics and the issue call for $\sum_i (m_{L,i}+m_{S,i})\hat h_i(T_i) = (M_L+M_S)\hat h_{\text{out}}(T_{\text{out}})$, which is the same as summing $m_{L}h_L+m_{S}h_S$ phase by phase. The liquid-mass form returns the same temperature only when every inlet has the same liquid share $m_{L,i}/(m_{L,i}+m_{S,i})$, because that common factor cancels; with no solids anywhere both forms coincide. Separately, the real `Slurry.getEnthalpy(temp, volfracs, densMass, volumetric=True)` (`MixedPhases.py:325`) returns $\mathrm{J\,m^{-3}}$ by default (`MixedPhases.py:340`) and does not accept the `mass_frac`/`distrib` keywords passed at `Containers.py:355-356`.

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | balance closure, expected $T_{\text{out}}$ | balance closure, expected $T_{\text{out}}$ (special case) | first-law residual at code's $T_{\text{out}}$ |
| Law it checks (one line) | $T_{\text{out}}=\sum C_iT_i/\sum C_i$ | $T_{\text{out}}=\sum M_iT_i/\sum M_i$, equal $c_p$ | $H_{\text{in}}-H_{\text{out}}(T_{\text{out}})=0$ phase by phase |
| PharmaPy code it calls (`file:line`) | `Mixer.__init__` `:159`; `energy_balance` `:344-371` | same | same, plus liquid branch `:357-359` |
| Setup shortcuts (stubs, attributes set by hand, private methods) | sets `_Inlets`, `Outlet`; slurry stubs; skips `balances_solids` | same | same; one stub has no `Solid_1`/`Liquid_1` |
| Case (species, state, sizes) | 2 slurries, $(1,3,360)$, $(3,1,300)$ | 2 slurries, $(0.5,4.5,370)$, $(4,0.5,300)$ | slurry $(1,4,370)$ + liquid $(2,280)$ |
| Where the expected value comes from | closed form from $c_p$, masses, $T_i$ | mass-weighted mean of $T_i$ | hand $H$ from $c_p$, at code $T_{\text{out}}$ |
| Numerical conventions the expected value shares with the code | none found; $T_{\text{ref}}$ cancels | none found | $T_{\text{ref}}$ only in normalizer |
| Units and basis | stub $\hat h$ per kg slurry, $\mathrm{J\,kg^{-1}}$ | same | same; liquid per kg liquid |
| Tolerance, and the numerical error expected on this path | $10^{-6}$ of 60 K; linear root, secant | $10^{-6}$ of 70 K | $10^{-6}$ relative; linear root |
| Does the case reach the term the issue describes? | yes, liquid shares $1/4$ vs $3/4$ | yes, shares $0.1$ vs $0.89$ | yes, shares $0.2$ vs $1$ |

## c1

$$
T_{\text{out}}=\frac{\sum_i \left(m_{L,i}c_{p,L}+m_{S,i}c_{p,S}\right)T_i}{\sum_i \left(m_{L,i}c_{p,L}+m_{S,i}c_{p,S}\right)}
$$

**The idea.** When two slurries are mixed with no heat loss, the heat the hot one gives up equals the heat the cold one takes up, counted over both liquid and crystals.
1. Principle: first law for an adiabatic, work-free closed mixing step; enthalpy is additive over phases.
2. Derivation: $H_{\text{in}}=\sum_i C_i(T_i-T_{\text{ref}})$ with $C_i=m_{L,i}c_{p,L}+m_{S,i}c_{p,S}$; outlet $H=(\sum_i C_i)(T_{\text{out}}-T_{\text{ref}})$; setting them equal, $T_{\text{ref}}$ cancels and the formula above follows.
3. Case: $c_{p,L}=4000$, $c_{p,S}=1000$ so the phases have different heat capacities; inlets have opposite loadings (1:3 vs 3:1), so the liquid-share cancellation does not happen; equal total masses (4 kg each).
4. Defect: weighting by $m_{L,i}$ pulls $T_{\text{out}}$ toward the liquid-rich cold inlet.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** With constant phase $c_p$ and no latent terms on this path (brief: `ThermoModule.py:239-300`), yes. However, `_SlurryStub.getEnthalpy` defaults to `volumetric=False` (per kg slurry), while the real `Slurry.getEnthalpy` defaults to `volumetric=True`, $\mathrm{J\,m^{-3}}$ (`MixedPhases.py:325`, `336-340`). The stub also accepts the `mass_frac`/`distrib` keywords that the real signature rejects (`Containers.py:355-356` vs `MixedPhases.py:325`). So the check tests the issue's per-kg model, not the real `Slurry` object.
- **Is the expected value independent of the implementation?** Yes: `_expected_tout` uses only the constants, masses and $T_i$, and does not call PharmaPy.
- **Conventions physics does not fix:** none found. Phase order and `num_distrib` are passed but not used by the stubs.
- **Units, basis, tolerance.** Consistent per-kg basis inside the stubs. With a linear residual the secant step lands on the root; `newton`'s default `tol` ($1.48\times10^{-8}$ K, `Containers.py:369`) is far below $10^{-6}\times 60=6\times10^{-5}$ K.
- **Could it fail?** By hand, with the pre-fix weights: $\hat h_1=7000\cdot61.85/4=108237.5$, $\hat h_2=13000\cdot1.85/4=6012.5$, $\hat h_{\text{out}}=2500\,(T-T_{\text{ref}})$. Code: $(1\cdot108237.5+3\cdot6012.5)/(4\cdot2500)=12.63$, so $T=310.78$ K. Expected: $(7000\cdot61.85+13000\cdot1.85)/20000=22.85$, so $T=321.00$ K. Residual $10.22/60\approx0.17$; the candidate's comment says about 8 K and 0.14.
- **Open:** whether a post-fix `energy_balance` still reads `u_inputs['mass_solid']`, calls `inlet.getEnthalpy(...)` with keywords the stub accepts, and does not need `getFractions`/`getCp` on the slurry (the stub defines neither). `type_out` and `is_continuous` are set but `energy_balance` does not read them (`Containers.py:344-371`).

## c2

$$
T_{\text{out}}=\frac{\sum_i (m_{L,i}+m_{S,i})\,T_i}{\sum_i (m_{L,i}+m_{S,i})}\qquad (c_{p,L}=c_{p,S})
$$

**The idea.** If crystals and liquid store heat equally per kg, the mixing temperature is just the average weighted by total mass.
1. Principle: adiabatic first law with additive enthalpy.
2. Derivation: with $c_{p,L}=c_{p,S}=c_p$, every slurry has $\hat h=c_p(T-T_{\text{ref}})$ whatever its loading; the balance $\sum_i M_i c_p(T_i-T_{\text{ref}})=(\sum_i M_i)c_p(T_{\text{out}}-T_{\text{ref}})$ gives the mass-weighted mean.
3. Case: equal $c_p$ separates the mass-basis error from any heat-capacity weighting; loadings are very different (0.5:4.5 hot vs 4:0.5 cold).
4. Defect: the code then returns the liquid-mass-weighted mean.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** Under the same per-kg stub model as c1 (stub `volumetric=False` default vs real `MixedPhases.py:325`), yes. Equal phase $c_p$ is an assumption of the case; it is not a property of PharmaPy materials.
- **Is the expected value independent of the implementation?** Yes: a NumPy weighted mean of the inputs.
- **Conventions physics does not fix:** none found.
- **Units, basis, tolerance.** As c1; band $10^{-6}\times70=7\times10^{-5}$ K.
- **Could it fail?** By hand: expected $(5\cdot370+4.5\cdot300)/9.5=3200/9.5=336.84$ K; pre-fix code $(0.5\cdot370+4\cdot300)/4.5=1385/4.5=307.78$ K; difference $29.06$ K, residual $\approx0.42$. The comment says about 13 K.
- **Blind spot:** because $\hat h$ does not depend on the phase split, a post-fix implementation that weights the phases inconsistently (for example swaps $m_L$ and $m_S$ in a phase-resolved sum, or uses volume fractions as weights) would still satisfy it.
- **Open:** same interface questions as c1.

## c3

$$
\frac{\left\lvert \sum_i \left[m_{L,i}c_{p,L}+m_{S,i}c_{p,S}\right](T_i-T_{\text{ref}}) - \left(M_Lc_{p,L}+M_Sc_{p,S}\right)(T_{\text{out}}-T_{\text{ref}})\right\rvert}{\sum_i\left\lvert \left[m_{L,i}c_{p,L}+m_{S,i}c_{p,S}\right](T_i-T_{\text{ref}})\right\rvert}=0
$$

**The idea.** Take the temperature the mixer reports and check that, at that temperature, the enthalpy of the combined liquid and crystals equals what came in.
1. Principle: adiabatic first law, enthalpy additive over phases.
2. Derivation: $H_{\text{in}}=\sum_i[m_{L,i}h_L(T_i)+m_{S,i}h_S(T_i)]$; $H_{\text{out}}=M_Lh_L(T_{\text{out}})+M_Sh_S(T_{\text{out}})$; mass conservation gives $M_L,M_S$; the difference is normalized by the summed magnitudes of the inlet enthalpies.
3. Case: a solids-free liquid inlet sends the second inlet through the no-`Solid_1` branch (`Containers.py:357-359`); the liquid is below $T_{\text{ref}}$ (280 K), so the inlet enthalpies have opposite signs; very different loadings (0.2 vs 1 liquid share).
4. Defect: at the pre-fix $T_{\text{out}}$ the solid's sensible heat is missing, so the residual is far from zero.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** Same stub caveat as c1 for the slurry. `_LiquidStub.getEnthalpy(temp, temp_ref, *args, **kwargs)` accepts the call at `Containers.py:358-359`.
- **Is the expected value independent of the implementation?** The enthalpies are computed by hand from the constants. $T_{\text{out}}$ is the code's output, so this is a residual check, not a comparison with an independent temperature. Because the residual is linear in $T_{\text{out}}$, a zero residual pins $T_{\text{out}}$ uniquely.
- **Conventions physics does not fix:** $T_{\text{ref}}$ cancels in the numerator (since $\sum_i C_i=C_{\text{out}}$) but sets the scale of the denominator.
- **Units, basis, tolerance.** Per-kg throughout. The relative tolerance is $10^{-6}$; the denominator is $\approx6.9\times10^5$ J, so the band is $\approx0.69$ J, or $\approx4\times10^{-5}$ K at $C_{\text{out}}=15600\,\mathrm{J\,K^{-1}}$.
- **Could it fail?** By hand: $H_0=7600\cdot71.85=546060$, $H_1=8000\cdot(-18.15)=-145200$. Pre-fix: $(546060/5\cdot1+(-72600)\cdot2)/(3\cdot15600/7)=-35988/6685.7=-5.38$, so $T=292.77$ K. Then $H_{\text{out}}=15600\cdot(-5.38)=-83972$, residual $(400860+83972)/691260\approx0.70$. The comment says order 0.1.
- **Open:** `_LiquidStub` has no `Liquid_1` attribute; a post-fix code that reads `inlet.Liquid_1` for every inlet would raise rather than return a residual. The interface questions from c1 also apply.

## Overlap
- All three bypass `get_inputs_solids` and `balances_solids` (`Containers.py:283-342`, `443-508`), hand-build `u_inputs`, and set `_Inlets`/`Outlet` directly. None exercises the real `Slurry`/`SlurryStream`/`Cake` enthalpy, the outlet built at `Containers.py:477-500`, or the `solve_unit` dispatch on `__module__` (`Containers.py:513`).
- c2 is the equal-$c_p$ special case of c1's formula; c1 also probes how the phase heat capacities are weighted.
- Only c3 covers mixing a solids-free inlet with a slurry, and inlet enthalpies of opposite sign.
- c1 and c2 compare with an independent temperature; c3 compares with an independent enthalpy evaluated at the code's temperature.

## Questions for the expert
1. (all) The stubs' `getEnthalpy` is per kg slurry by default and accepts `mass_frac`/`distrib`. The real `Slurry.getEnthalpy` is per m³ by default and rejects those keywords (`MixedPhases.py:325`, `Containers.py:355-356`). Does testing `energy_balance` against the issue's per-kg model count as testing "the model being simulated"?
2. (all) Does replacing every PharmaPy object except `Mixer` with a stub still "exercise the code it claims to", given that only `energy_balance` (`Containers.py:344-371`) runs?
3. (all) A post-fix `energy_balance` might call methods the stubs lack (`getFractions`, `Slurry`-level `getCp`) or change the `u_inputs` interface. Is that a failure mode of the check, or out of scope?
4. (c2) Is the equal-$c_p$ restriction, which hides how phase heat capacities are weighted, acceptable coverage for this issue?
5. (c3) Is a residual at the code's own $T_{\text{out}}$, with a $T_{\text{ref}}$-dependent normalizer, an independent expected value in the rubric's sense?
6. (c3) Should the missing `Liquid_1` on the liquid stub count against the check if a fix reads phase attributes uniformly?
