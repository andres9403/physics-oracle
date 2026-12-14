# #51: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only; no review verdicts or run results. Not run: static reading.

**Headline:** When an existing solid phase is given a new crystal size distribution, its crystal volume and mass are computed as if every crystal were a cube, because the shape factor is left out. The constructor does apply it, so the two paths disagree whenever the shape factor is not 1.

**The error:**

$$
V_{s,\text{code}}=\underbrace{1}_{\text{should be }k_v}\cdot\,\mu_3,\qquad
m_{s,\text{code}}=\underbrace{1}_{\text{should be }k_v}\cdot\,\mu_3\,\rho_s
\qquad\text{expected: }V_s=k_v\mu_3,\; m_s=\rho_s k_v\mu_3
$$

```python
sp.updatePhase(distrib=n)                         # then read sp.vol, sp.mass
# constructor, Phases.py:930-932
if self.mass == 0:
    self.vol = self.moments[3] * kv               # Phases.py:931 (kv applied)
    self.mass = self.vol * dens                   # Phases.py:932
# updatePhase, Phases.py:967-973
    self.moments = self.getMoments()              # Phases.py:969 (trapezoid, orders 0..3)
    self.vol = self.moments[3]                    # Phases.py:972  <-- issue: kv missing
    self.mass = self.moments[3] * self.getDensity()  # Phases.py:973  <-- issue: kv missing
```

**Notation:** $x$ characteristic crystal size [$\mathrm{\mu m}$]; $n(x)$ number density [$\#\,\mathrm{\mu m^{-1}}$, absolute count]; $\mu_3=\int n\,x^3\,dx\cdot10^{-18}$ third moment [$\mathrm{m^3}$]; $k_v$ volumetric shape factor [–]; $\rho_s$ solid density [$\mathrm{kg\,m^{-3}}$]; $V_s$ crystal volume [$\mathrm{m^3}$]; $m_s$ crystal mass [kg]; $k$ test shape factor in c2 [–]; $M$ specified solid mass in c3 [kg]; $w_i$ volume fraction in size bin $i$ [–]; $\Delta x$ uniform grid spacing [$\mathrm{\mu m}$].

## TL;DR
- **Context:** `SolidPhase.updatePhase(distrib=)` recomputes $V_s, m_s$ from $\mu_3$; used by the MSMPR 1D-FVM crystallizer, `SlurryStream`, and user phase edits.
- **c1:** absolute check $V_s=k_v\mu_3$ and $m_s=\rho_s V_s$, with $\mu_3$ recomputed in the test by the trapezoid rule; it uses the same quadrature as the code.
- **c2:** metamorphic check: same $n$, $k_v=1$ vs $k_v=0.35$, ratios of $V_s$ and $m_s$ must equal $k$; blind to any factor shared by both runs.
- **c3:** round trip: build from $M$ plus volume fractions, update with the phase's own $n$, then $m_s=M$ and $V_s=M/\rho_s$; relies on trapezoid = bin sum.
- **Key differences:** c1 checks the absolute value through a test-side copy of the trapezoid rule; c2 checks scaling only and does not depend on the quadrature; c3 checks mass conservation, which depends on the trapezoid moments matching the bin-sum conversion.
- **Key differences:** c3 also runs `convert_distribution`/`getDistribution` (`vol_perc`); c1 and c2 build the phase from the number density directly.
- **Main open question:** does a test that copies the trapezoid rule (c1), or relies on the trapezoid rule equalling the bin sum at end nodes set to zero (c3), copy a convention that physics does not fix?

## The defect in detail
A crystal of size $x$ has volume $k_v x^3$, so the solid volume of a population is $k_v\mu_3$, not $\mu_3$. The constructor follows this (`Phases.py:931`), but the update branch stores $\mu_3$ as the volume and $\rho_s\mu_3$ as the mass (`Phases.py:972-973`). As the issue and the physics describe it, the update should store $V_s=k_v\mu_3$ and $m_s=\rho_s V_s$, using the stored `self.kv` (`Phases.py:877`). The error goes away when $k_v=1$ (the default, `Phases.py:874`), and also when the caller passes `mass=`, because that branch runs afterwards and overwrites both values (`Phases.py:975-977`).

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | balance closure (absolute) | metamorphic (scaling in $k_v$) | balance closure (round trip) |
| Law it checks (one line) | $V_s=k_v\mu_3$, $m_s=\rho_s V_s$ | $V_s(k)/V_s(1)=m_s(k)/m_s(1)=k$ | $m_s=M$, $V_s=M/\rho_s$ after update |
| PharmaPy code it calls (`file:line`) | ctor `Phases.py:869`; `updatePhase` `:962`; `getDensity` `:1075` | ctor `:869`; `updatePhase` `:962` (twice) | ctor + `getDistribution` `:1006`, `convert_distribution` `:982`; `updatePhase` `:962` |
| Setup shortcuts (stubs, attributes set by hand, private methods) | none; public API only | none | reads `sp.distrib` back as input |
| Case (species, state, sizes) | 5-species DB, pure species 1, 298.15 K, 60 nodes 10–500 µm, $k_v=0.4$ | same DB, 50 nodes, $k_v\in\{1,0.35\}$ | same DB, 50 nodes, $M=0.25$ kg, $k_v=0.3$ |
| Where the expected value comes from | test-side trapezoid $\mu_3$ × $k_v$; $\rho_s$ from `getDensity` | the constant $k$ | input $M$; $\rho_s$ from `getDensity` |
| Numerical conventions the expected value shares with the code | trapezoid rule on the same grid | none (identical quadrature on both sides cancels) | trapezoid moments = bin sum in `convert_distribution` |
| Units and basis | $\mu_3$ in $\mathrm{m^3}$ via $10^{-18}$; matches `:1070` | dimensionless ratios | kg and $\mathrm{m^3}$; $n$ in #/µm (`:1002`) |
| Tolerance, and the numerical error expected on this path | $10^{-6}$; round-off ~$10^{-15}$ | $10^{-6}$; round-off ~$10^{-15}$ | $10^{-6}$; round-off ~$10^{-14}$ |
| Does the case reach the term the issue describes? | yes, `distrib=` without `mass=` | yes, both runs | yes, `distrib=` without `mass=` |

## c1

$$
V_s=k_v\,\mu_3,\qquad m_s=\rho_s V_s,\qquad \mu_3=\sum_{j}\Delta x_j\,\tfrac{1}{2}\big(n_jx_j^3+n_{j+1}x_{j+1}^3\big)\cdot10^{-18}
$$

**The idea.** After the update, the stored volume should be the shape factor times the third moment of the new distribution, and the mass should be density times that volume.
1. Principle: particle volume is $k_v x^3$, and volume adds over particles.
2. Derivation: $V_s=\int n(x)\,k_vx^3\,dx = k_v\int n x^3dx$; converting $\mathrm{\mu m^3}\to\mathrm{m^3}$ gives the factor $10^{-18}$; then $m_s=\rho_s V_s$ because density does not depend on size.
3. Case: the constructor gets `mass=0`, so `getDistribution` leaves $n$ unchanged (`Phases.py:1036-1037`). A second, different Gaussian $n_1$ makes sure the update actually replaces the moments. $k_v=0.4$ makes the missing factor visible.
4. Defect: before the fix, $V_s=\mu_3$, so the residual is $\lvert\mu_3-0.4\mu_3\rvert/(0.4\mu_3)=1.5$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** Yes. The constructor uses the same relation (`Phases.py:931-932`), as does sibling code (`MixedPhases.py:276`, `Crystallizers.py:2211`). Density is a mass-basis mixture value $1/\sum w_i/\rho_i$ (`ThermoModule.py:306`), with no size dependence.
- **Is the expected value independent of the implementation?** $\mu_3$ is recomputed in the test with numpy, without calling `getMoments`, but with the same formula as `trapezoidal_rule` (`Commons.py:673-679`). $\rho_s$ comes from `sp.getDensity()`, which is also what the code uses at `Phases.py:973`. The issue does not concern density.
- **Conventions physics does not fix:** trapezoid quadrature on the given nodes. Rough hand estimate of the gap to a bin sum $\sum n_jx_j^3\Delta x$: $\Delta x=490/59\approx8.31$. At $x=500$, $n_1=1.3\times10^6 e^{-11.95}\approx8.4$, so $n_1x^3\approx1.05\times10^9$. The bin sum adds $\Delta x\cdot f_N/2\approx4.4\times10^9$ (with $f_N=n_Nx_N^3$; the $x=10$ end is negligible). The whole integral is about $1.3\times10^6\cdot45\sqrt{2\pi}\,(280^3+3\cdot280\cdot45^2)\approx3.5\times10^{15}$. The relative difference is about $1.3\times10^{-6}$, on the order of the tolerance $10^{-6}$.
- **Units, basis, tolerance:** the $10^{-18}$ factor matches `(1e-6)**3` (`Phases.py:1070-1071`). The SYMBOLS say #/µm, while the docstring says #/m³/µm (`Phases.py:836-838`). The law is linear in $n$, so the basis does not change the residual. Tolerance $10^{-6}$ against identical-formula round-off.
- **Could it fail?** Yes. Before the fix the residual is 1.5 for both volume and mass.
- **Open:** whether a fix that changes the moment quadrature would count as legitimate. The relative path `tests/Flowsheet/data/compound_database.json` depends on the working directory. The file exists, has 5 species, and all `rho_solid` values are nonzero.

## c2

$$
\frac{V_s(k_v=k)}{V_s(k_v=1)}=\frac{m_s(k_v=k)}{m_s(k_v=1)}=k,\qquad k=0.35
$$

**The idea.** With the number distribution held fixed, the solid volume and mass should be proportional to the shape factor.
1. Principle: particle volume is $k_vx^3$, so total volume is linear in $k_v$.
2. Derivation: $V_s(k_v)=k_v\mu_3[n]$; at fixed $n$, $\mu_3$ cancels in the ratio, and so does $\rho_s$ (same composition and temperature).
3. Case: two phases that are identical except for $k_v$. Each is updated with the same $n_1$, so only the update path sets the compared values. $k_v=1$ is the reference.
4. Defect: before the fix, both ratios are 1, so the residual is $\lvert1-0.35\rvert/0.35\approx1.86$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** Yes, for the model as stated. `self.kv` is a scalar stored per phase (`Phases.py:877`), and density does not use `kv` (`Phases.py:1075-1088`).
- **Is the expected value independent of the implementation?** The expected value is the input constant $k$. Both sides call the same PharmaPy code, which is the metamorphic design.
- **Conventions physics does not fix:** none enter, since the quadrature and $10^{-18}$ factor are identical in numerator and denominator.
- **Units, basis, tolerance:** ratios are dimensionless; tolerance $10^{-6}$ against round-off.
- **Could it fail?** Yes, before the fix (1.86). It also fails a partial fix that applies $k_v$ to volume but not mass, since both ratios are checked. It cannot detect an error that scales both runs equally, for example a missing $10^{-18}$ or a wrong density factor.
- **Open:** whether checking scaling alone, without an absolute value, covers enough of the claim in the issue.

## c3

$$
n_i=\frac{M\,w_i}{\rho_s k_v x_i^3\,\Delta x}\,10^{18}\;\Rightarrow\;
m_s^{\text{after}}=\rho_s k_v\!\int n x^3dx\cdot10^{-18}=M\sum_i w_i=M
$$

**The idea.** If a phase is built from a known solid mass and then updated with its own number distribution, the solid mass should not change.
1. Principle: conservation of solid mass through a change of representation (volume fractions to number density and back).
2. Derivation: `convert_distribution` gives $n_i$ above (`Phases.py:1001-1002`, with scalar `self.dx` on a uniform grid, `Phases.py:1011-1013`). Then $n_ix_i^3=(M/\rho_s)w_i/(k_v\Delta x)\cdot10^{18}$. The trapezoid on a uniform grid equals $\Delta x\big[\sum_i f_i-\tfrac12(f_0+f_N)\big]$, where $f_i=n_ix_i^3$ and the end values $f_0, f_N$ are zero here. So $\mu_3=M/(\rho_sk_v)$, and $k_v\mu_3\rho_s=M$.
3. Case: uniform grid and $w_0=w_N=0$ make the trapezoid equal the bin sum. `mass=M>0` sends the constructor through `vol_perc` (`Phases.py:1028-1032`) and sets `vol=M/ρ` without using moments (`Phases.py:934`). The update is called without `mass=`, so the distrib branch decides.
4. Defect: before the fix, $m_s=M/k_v$, so the residual is $1/0.3-1\approx2.33$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** Mass conservation holds physically. Whether the code reproduces it exactly depends on the conversion (`Phases.py:1001-1002`, a bin sum with `self.dx`) and the moments (`Commons.py:673-679`, trapezoid) agreeing. The brief notes that in general they agree only approximately; the end values set to zero make them agree exactly here.
- **Is the expected value independent of the implementation?** $M$ is an input. $\rho_s$ comes from `sp.getDensity()`. $n$ is PharmaPy's own output (`sp.distrib`, `Phases.py:909`), so `convert_distribution` is part of the path being tested.
- **Conventions physics does not fix:** that the trapezoid moments and the bin-sum conversion (uniform $\Delta x$) match. A quadrature with other weights (for example Simpson) would break the equality even with $k_v$ applied.
- **Units, basis, tolerance:** $n$ is an absolute count in #/µm (comment `Phases.py:1002`), so $\mu_3$ is in $\mathrm{m^3}$ and mass in kg. The $10^{18}$ and $10^{-18}$ factors cancel. Tolerance $10^{-6}$ against round-off from about 50-term sums.
- **Could it fail?** Yes, before the fix (2.33). It would also fail if the conversion at `Phases.py:1001` and the update disagreed on $k_v$.
- **Open:** whether the expert treats the trapezoid/bin-sum match as physics (conservation) or as a shared numerical convention. `w` is normalized twice (in the test and at `Phases.py:1029`); both normalizations leave it unchanged.

## Overlap
- All three reach `Phases.py:972-973` with `distrib=` and no `mass=`, and all fail before the fix by a factor that follows from $1/k_v$.
- c1 and c3 both check absolute $V_s$ and $m_s$. c1 gets $\mu_3$ from a test-side trapezoid; c3 gets it from conservation of a specified mass.
- c2 is the only one that does not depend on the quadrature, and the only one that cannot see an error common to both runs.
- c3 is the only one that runs `getDistribution`/`convert_distribution` (`vol_perc`, `mass>0`), and the only one that ties the update to the constructor's `vol=M/ρ` path.
- c1 and c2 use a Gaussian number density with small but nonzero end values; c3 forces the end values to zero.

## Questions for the expert
1. (c1) Does recomputing $\mu_3$ with the same trapezoid rule as `trapezoidal_rule` count as copying a convention? A bin-sum quadrature would shift the expected value by about $1.3\times10^{-6}$ (hand estimate), on the order of the tolerance.
2. (c2) Is a check that tests linearity in $k_v$ without any absolute value enough evidence for the claimed law, given that factors common to both runs cancel?
3. (c3) Is exact recovery of $M$ a physical conservation law here, or a result of the bin-sum conversion (`Phases.py:1001-1002`) and the trapezoid moments matching only because the end values are zero on a uniform grid?
4. (c3) Since $n$ is PharmaPy's own output from `convert_distribution`, does running that function count as part of the code the check claims to test, or as an outside dependency?
5. (all) Is taking $\rho_s$ from `getDensity()` acceptable, given that the issue does not concern density and the code uses the same call at `Phases.py:973`?
