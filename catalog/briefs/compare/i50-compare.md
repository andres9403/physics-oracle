# #50: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only; no review verdicts or run results. Not run: static reading.

**Headline:** A solid phase reports its amount in kilomoles while liquids and vapours report moles, and when the solid's mass comes from its crystal size distribution it reports zero moles even though it has a positive mass.

**The error:**

$$
n_{\text{code}}=\frac{\underbrace{m_{\text{arg}}}_{\text{should be } m}}{\bar M}\cdot\underbrace{1}_{\text{should be } 1000},
\qquad n_{\text{expected}}=\frac{1000\,m}{\bar M}=1000\,m\sum_i\frac{w_i}{M_i}
$$

```python
solid = SolidPhase(path, temp=298.15, mass=0, mass_frac=w, moments=mom, kv=kv)
self.mass = mass                                   # Phases.py:876  (argument, default 0)
self.mole_frac = self.frac_to_frac(mass_frac=self.mass_frac)  # Phases.py:882
if solid_spec:                                     # Phases.py:919
    if self.mass == 0:                             # Phases.py:920
        self.vol = self.moments[3] * kv            # Phases.py:921
        self.mass = self.vol * dens                # Phases.py:922
mw_av = np.dot(self.mole_frac, self.mw)            # Phases.py:926  [g/mol]
self.moles = mass / mw_av                          # Phases.py:927 <-- issue: stale argument `mass`, no x1000
self.mole_flow = self.moles                        # Streams.py:237 (SolidStream)
```

**Notation:** $m$ final solid mass [kg] (`self.mass`); $m_{\text{arg}}$ the constructor's `mass` argument [kg]; $n$ amount of solid [mol]; $w_i$ mass fraction of species $i$ [-]; $x_i$ mole fraction [-]; $M_i$ molar mass [$\mathrm{g\,mol^{-1}}$]; $\bar M=\sum_i x_i M_i=\big(\sum_i w_i/M_i\big)^{-1}$ mean molar mass [$\mathrm{g\,mol^{-1}}$]; $\rho_s$ solid mixture density [$\mathrm{kg\,m^{-3}}$]; $k_v$ volumetric shape factor [-]; $\mu_3$ third moment of the size distribution.

## TL;DR
- **Context:** `SolidPhase.__init__` sets the solid's mole count once; `SolidStream` copies it to `mole_flow`, and mole-basis consumers such as `SimExec` read it.
- **c1:** explicit mass, no size data, checks $n=1000\,m\sum_i w_i/M_i$ against hand algebra; only the missing $\times1000$ is exercised.
- **c2:** mass from user-supplied moments ($m=\rho_s k_v\mu_3$), checks $n$ only; it reaches the stale-mass part and treats $\mu_3$ as $\mathrm{m^3}$, which is what the code does.
- **c3:** `SolidStream` from a number distribution; it checks both $\dot m$ and $\dot n$, but its $\mu_3$ leaves out the code's $(10^{-6})^3$ µm→m factor.
- **Key differences:** c1/c2 compute the expected value from the JSON with no call into PharmaPy; c3 also copies the code's trapezoid rule on the same grid.
- **Key differences:** c2 and c3 share the harmonic density mixing rule with `getDensityMix`; c3 also asserts on mass, which the issue does not dispute.
- **Main open question:** what units the moments are in (µm$^n$ in the docstring, m$^n$ in the code), and whether c3's $10^{18}$ mass mismatch counts against the law it states or against its unit basis.

## The defect in detail
Liquids and vapours convert kg to mol with $n=1000\,m/\bar M$ (`Phases.py:229`), because $M_i$ is in $\mathrm{g\,mol^{-1}}$ (`ThermoModule.py:290`). The solid leaves out the 1000, so its number is in kmol (`Phases.py:927`). It also divides the constructor argument and not the final `self.mass`, so when the mass is derived from moments or a distribution (`Phases.py:920-922`) the argument is still 0 and $n=0$. The physically consistent form is $n=1000\,m/\bar M$ evaluated after $m$ is final, which is the issue's suggested fix. Neither error disappears in any case except $m=0$: the 1000 factor is always missing, and the zero appears whenever the mass is derived.

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | dimensional | balance_closure | dimensional |
| Law it checks (one line) | $n=1000\,m\sum_i w_i/M_i$ | $n=1000\,\rho_s k_v\mu_3\sum_i w_i/M_i$ | $\dot m=\rho_s k_v\mu_3$ and $\dot n=1000\,\dot m\sum_i w_i/M_i$ |
| PharmaPy code it calls (`file:line`) | `SolidPhase` `Phases.py:859`; line 927 | `SolidPhase` moments branch `Phases.py:886-893,919-927` | `SolidStream` `Streams.py:226-237` → `Phases.py:895-907,1029-1061` |
| Setup shortcuts (stubs, attributes set by hand, private methods) | none; public constructor | none; moments given by hand | none; public constructor |
| Case (species, state, sizes) | 5 species, 298.15 K, $m\in\{0.5,2,13.7\}$ kg | 5 species, $m_{\text{arg}}=0$, two $(k_v,\mu_3)$ pairs | 5 species, 50-point uniform grid 1–100 µm, Gaussian $f$ |
| Where the expected value comes from | JSON `mw` with hand algebra | JSON `mw`, `rho_solid` with hand algebra | JSON with its own trapezoid sum of $f x^3$ |
| Numerical conventions the expected value shares with the code | none beyond JSON key order | harmonic $\rho_s$; `moments[3]` used directly as $\mathrm{m^3}$ | trapezoid on the same grid; harmonic $\rho_s$ |
| Units and basis | kg, $\mathrm{g\,mol^{-1}}$, mol | $\mu_3$ taken as $\mathrm{m^3}$; mol | $\mu_3$ in $\mathrm{\mu m^3}$-scaled units, code uses $\mathrm{m^3}$ |
| Tolerance, and the numerical error expected on this path | $10^{-6}$ rel.; rounding only | $10^{-6}$ rel.; rounding only | $10^{-6}$ rel.; off by a factor of $10^{18}$ in mass |
| Does the case reach the term the issue describes? | only the missing ×1000 | both: stale mass and ×1000 | both, through `mole_flow` |

## c1

$$
n=\sum_i\frac{1000\,m\,w_i}{M_i}=\frac{1000\,m}{\bar M}
$$

**The idea.**
1. Principle: changing basis from mass to moles. Grams of each species divided by molar mass gives moles, and moles add up over species.
2. Derivation: species mass $m w_i$ [kg] → $1000\,m w_i$ [g] → $1000\,m w_i/M_i$ [mol] → sum over $i$. This equals $1000\,m/\bar M$ because $\bar M=(\sum_i w_i/M_i)^{-1}$.
3. Case: an explicit mass and no moments or distribution, so `solid_spec` stays False (`Phases.py:909-910`) and $m=m_{\text{arg}}$. No mass fraction is zero, so the eps substitution (`Phases.py:879`) is off. Three masses show that $n$ scales linearly with $m$.
4. Defect: the code returns $m/\bar M$, which is $10^{-3}$ of the expected value, so the residual is $\approx0.999$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** $M_i$ is in $\mathrm{g\,mol^{-1}}$ (`ThermoModule.py:290`) and mass is in kg (docstring `Phases.py:823-824`). The code's $\bar M=x\cdot M$ (`Phases.py:926`) with $x$ from `frac_to_frac` (`ThermoModule.py:411`) is algebraically $(\sum_i w_i/M_i)^{-1}$. The liquid uses the same $\times1000$ (`Phases.py:229`).
- **Is the expected value independent of the implementation?** Yes. It reads `mw` from `tests/Flowsheet/data/compound_database.json` (A 100, B 50, C 150, D 250, solvent 72.107; lines 3, 19, 34, 50, 66) and computes the value with numpy, without calling PharmaPy. Species order is the JSON key order on both sides (`ThermoModule.py:87`).
- **Conventions physics does not fix:** none. $\sum w=0.3+0.2+0.25+0.15+0.1=1$, so the sum-of-fractions check (`Phases.py:929-933`) passes.
- **Units, basis, tolerance.** By hand: $\sum_i w_i/M_i=0.003+0.004+0.0016667+0.0006+0.0013868\approx0.011254$, so $\bar M\approx88.86\ \mathrm{g\,mol^{-1}}$. For $m=0.5$ kg the expected $n\approx5.627$ mol and the code gives $\approx0.005627$. The tolerance $10^{-6}$ is far above rounding error.
- **Could it fail?** Yes, before the fix (residual $\approx0.999$). After the issue's suggested fix, the residual is rounding only. It does not reach the stale-mass part (`Phases.py:920-922`): with an explicit mass, $m_{\text{arg}}=m$.
- **Open:** `solid.moles` is a numpy scalar here, so `np.ndim` is 0 and the `float(...)` branch runs. I did not settle whether a fix might store `moles` as a 1-element array; the candidate handles that case through `ravel`.

## c2

$$
n=1000\,\rho_s k_v\mu_3\sum_i\frac{w_i}{M_i},\qquad \rho_s=\Big(\sum_i\frac{w_i}{\rho_{s,i}}\Big)^{-1}
$$

($\rho_{s,i}$ pure-solid density of species $i$ [$\mathrm{kg\,m^{-3}}$].)

**The idea.**
1. Principle: closure between mass and moles. If the solid's mass is derived from its size distribution, its mole count must follow from that same mass.
2. Derivation: volume $V=k_v\mu_3$ → mass $m=\rho_s V$ → moles $n=1000\,m/\bar M$.
3. Case: `mass=0` with `moments` supplied forces the derived-mass branch (`Phases.py:886-893,920-922`). Two $(k_v,\mu_3)$ pairs check that $k_v$ is applied. All $w_i>0$.
4. Defect: line 927 divides the argument 0, so $n=0$ and the residual is exactly 1.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The code sets $V=$`moments[3]`$\cdot k_v$ and $m=V\rho_s$ (`Phases.py:921-922`), with $\rho_s$ the harmonic mass-fraction mix (`ThermoModule.py:306`, from `rho_solid` at 288). The candidate's mass step follows these lines. The mole step is the same change of basis as in c1.
- **Is the expected value independent of the implementation?** It is computed from the JSON (`rho_solid` 1230, 864.7, 1200, 867.1, 887.6) with numpy, without calling PharmaPy. Its density formula is the same mixing rule as `getDensityMix` (`ThermoModule.py:306`). That rule is a modelling choice (ideal volume additivity), not a quadrature.
- **Conventions physics does not fix:** `moments[3]` is used as $\mathrm{m^3}$ with no scaling. The docstring says user moments are in "um**n" (`Phases.py:829`), but line 921 applies no conversion. The candidate states this choice explicitly ("same convention as the constructor").
- **Units, basis, tolerance.** By hand: $\sum_i w_i/\rho_{s,i}\approx8.13\text{e-}5+4.626\text{e-}4+1.667\text{e-}4+2.307\text{e-}4+1.127\text{e-}4\approx1.0539\text{e-}3$, so $\rho_s\approx948.9$. For $(k_v,\mu_3)=(1,2\text{e-}4)$: $m\approx0.1898$ kg. $\sum_i w_i/M_i=0.001+0.008+0.001333+0.0008+0.001387\approx0.012520$, so $n\approx2.376$ mol. The tolerance $10^{-6}$ is well above rounding error.
- **Could it fail?** Yes, before the fix (residual 1). After the issue's fix (`self.mass/mw_av*1000`) the residual is rounding only. It would also fail if a fix changed how user moments are scaled (for example applying $10^{-18}$ for µm³).
- **Open:** whether `moments` are meant in µm$^n$ or m$^n$. The candidate does not assert on mass, so it does not test line 922 directly, only through $n$. The 4-element `moments` array leaves `x_distrib`/`distrib` as None (`Phases.py:890-891`). I found no later use of them in the constructor.

## c3

$$
\dot m=\rho_s k_v\int_{x_0}^{x_N} f(x)\,x^3\,dx,\qquad \dot n=1000\,\dot m\sum_i\frac{w_i}{M_i}
$$

($f$ number distribution supplied as `distrib`; $x$ crystal size [µm]; $\dot m,\dot n$ stream mass and mole flows.)

**The idea.**
1. Principle: the third moment of a number distribution gives particle volume, and the mass/mole closure follows from it.
2. Derivation: $\mu_3=\int f x^3\,dx$ → $V=k_v\mu_3$ → $\dot m=\rho_s V$ → $\dot n=1000\,\dot m/\bar M$.
3. Case: `mass_flow=0` sends the distribution route; the raw `distrib` is kept (`Phases.py:1024-1025`). A uniform grid makes `getDistribution` take the equal-spacing branch (`Phases.py:999-1001`). It goes through `SolidStream` to reach `mole_flow` (`Streams.py:237`).
4. Defect: $\dot n=0$, so `r_mole` is 1.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** `SolidStream` passes `temp` positionally and the rest by keyword, all accepted (`Streams.py:226-233`). The code computes moments with `trapezoidal_rule` (`Commons.py:673-679`) and **then multiplies by $(10^{-6})^n$** (`Phases.py:1058-1059`). So `moments[3]` $=10^{-18}\times$ trapz$(f x^3)$, which converts µm³ to m³.
- **Is the expected value independent of the implementation?** The expected value comes from the JSON plus its own trapezoid. That trapezoid is the same formula as `Commons.py:674-677` on the same grid. The $10^{-18}$ factor is missing.
- **Conventions physics does not fix:** the trapezoid rule on the 50-point grid is shared with the code. With a different quadrature the expected value would no longer match. The basis of $f$ (#/m³/µm, `Phases.py:837-838`) makes $\dot m$ a quantity per unit suspension volume, not an absolute flow.
- **Units, basis, tolerance.** The units do not match. The expected $\dot m$ is $10^{18}$ times the code's $\dot m$, so $r_{\text{mass}}=\lvert m_{\text{got}}-m_{\text{exp}}\rvert/m_{\text{exp}}=1-10^{-18}\approx1$, and the same holds for $\dot n$. The tolerance $10^{-6}$ is irrelevant at this scale.
- **Could it fail?** It returns $\approx1$ both before and after the issue's suggested fix. The mass term alone keeps the residual near 1, because the issue's fix does not touch `getMoments`. So the check cannot tell the defect apart from the fixed code (static inference, not run).
- **Open:** whether the $10^{-6}$ per-order conversion in `getMoments` is intended (the docstring of `distrib` uses µm, so it appears intended). I also could not settle whether the expert should read the mass mismatch as a unit error in the candidate or as a code convention.

## Overlap
- c1 is the only check that isolates the missing $\times1000$ with an explicit mass and no size data. It does not touch the stale-mass part.
- c2 and c3 both target the derived-mass path where $n=0$. c2 goes through user `moments` on `SolidPhase`. c3 goes through `distrib` on `SolidStream`, which is the only route that stream can take (`moments` is commented out at `Streams.py:232`).
- All three share the change of basis $n=1000\,m/\bar M$ from the same JSON. c2 and c3 also share the harmonic $\rho_s$.
- Only c3 asserts on mass and on the stream attribute. Only c3 relies on a quadrature, and only c3 omits the $10^{-18}$ scaling.

## Questions for the expert
1. c1: is checking only the kg→g factor, without the derived-mass path, enough to count as exercising the code it claims (its statement says "explicit mass")?
2. c2: are user-supplied `moments` meant to be in m$^n$ (as `Phases.py:921` uses them) or µm$^n$ (docstring `Phases.py:829`)? And is treating $\mu_3$ as m³ a physical choice or a copied convention?
3. c2/c3: is the harmonic density mixing rule part of the model being simulated, or a convention the expected value copies?
4. c3: does the missing $(10^{-6})^3$ factor against `Phases.py:1058-1059` make its expected value inconsistent in units? Given that, how much weight goes to its trapezoid on the same grid?
5. c3: since the residual stays near 1 both before and after the issue's fix (static reading), how does that bear on the label?
