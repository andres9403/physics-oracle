# #269: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only; no review verdicts or run results. Not run: static reading.

**Headline:** When a crystal number distribution is converted to volume fractions, each bin's crystal volume includes the shape factor but the total solid volume it is divided by does not, so the reported fractions scale with the shape factor and sum to it instead of to one.

**The error:**

$$
f_i^{\text{code}}=\frac{k_v\,n_i\,\Delta L_i\,L_i^3}{\underbrace{\mu_3}_{\text{should be } k_v\mu_3}}\cdot 10^{-18},
\qquad
\phi_i=\frac{k_v\,n_i\,\Delta L_i\,L_i^3}{\sum_j k_v\,n_j\,\Delta L_j\,L_j^3}
$$

```python
frac = solid.convert_distribution(num_distr=solid.distrib)
# PharmaPy/Phases.py:1688  mom_three = self.getMoments(distrib=num_distr, mom_num=3)   # trapezoid, no kv
# PharmaPy/Phases.py:1689  mom_three[mom_three == 0] = eps
# PharmaPy/Phases.py:1691  distrib_out = num_distr * self.dx * x_distrib**3 * self.kv / \  # <-- issue: kv in numerator only
# PharmaPy/Phases.py:1692      mom_three / 1e18
# PharmaPy/Phases.py:1698  distrib_out = (mass / dens) * vol_distr / self.kv / \   # inverse branch: divides by kv
# PharmaPy/Phases.py:1699      x_distrib**3 / self.dx * 1e18  # number/um
# PharmaPy/Phases.py:1802  moments[ind] = trapezoidal_rule(x_distrib, integrand.T)
# PharmaPy/Phases.py:1559  self.vol = self.moments[3] * kv                           # solid volume = kv*mu3
```

**Notation:** $f_i$ volume fraction returned by the code for bin $i$ [-]; $\phi_i$ physical volume fraction [-]; $n_i$ number density at node $i$ [$\#\,\mu\mathrm{m}^{-1}$]; $L_i$ crystal size at node $i$ [$\mu\mathrm{m}$]; $\Delta L_i$ bin width from the grid-spacing rule [$\mu\mathrm{m}$]; $k_v$ volumetric shape factor [-]; $\mu_3=\int n L^3\,dL$ third moment, trapezoidal on the nodes [$\mathrm{m^3}$]; $R_q$ ratio of the bin-sum $\sum_i n_i\Delta L_i L_i^3$ to the trapezoidal $\mu_3$ [-].

## TL;DR
- **Context:** `convert_distribution` turns number density into per-bin volume fractions. Crystallizer result retrieval publishes it as `vol_distrib`, and the volume-based CSD plots read it.
- **c1:** absolute check, $f_i=n_iL_i^3/\sum_j n_jL_j^3$ and $\sum f_i=1$, for five $k_v$. The expected value comes from NumPy. Uniform zero-ended grid only, so $R_q=1$.
- **c2:** metamorphic check, $f_i(k_v)=f_i(1)$, on a geometric grid with nonzero ends. It never checks the sum or absolute values.
- **c3:** round trip, weights → number (mass $>0$ constructor) → volume fractions = normalized weights. Uniform grid with zero-weight ends.
- **Key differences:** c1 compares against an independent value. c2 and c3 compare PharmaPy outputs with each other. Only c2 leaves $R_q=1$. Only c3 goes through the inverse branch.
- **Key differences:** none of them calls the crystallizer `vol_distrib` publication path or `test_grid_update_refreshes_conversion_widths`.
- **Main open question:** should the fractions be normalized by the bin sum or by $k_v\mu_3$ (trapezoid)? This decides how much c1's sum-to-one check relies on a quadrature choice, and why c2 deliberately avoids it.

## The defect in detail
Particle volume is $k_vL^3$ (`Phases.py:1471`), and the code itself defines the solid volume as $k_v\mu_3$ (`Phases.py:1559`, `1666`). So a fraction whose numerator carries $k_v$ has to be divided by a total that also carries $k_v$. At `Phases.py:1691-1692` it is divided by the bare $\mu_3$, which gives $\sum_i f_i=k_v R_q$. A consistent conversion would divide by $k_v$ times the same total, so $k_v$ cancels and the fractions depend only on $n_iL_i^3\Delta L_i$. The issue leaves open whether that total should be the bin sum or the trapezoidal $\mu_3$. The error disappears when $k_v=1$ (the default, `Phases.py:1417`). Separately, $R_q=1$ only on uniform grids whose end values are zero.

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | dimensional (absolute values) | metamorphic ($k_v$ sweep) | balance closure (round trip) |
| Law it checks (one line) | $f_i=\phi_i$, $\sum f_i=1$ | $f_i(k_v)=f_i(1)$ | $f_i=w_i/\sum w_j$ after round trip |
| PharmaPy code it calls (`file:line`) | ctor `Phases.py:1410`; `convert_distribution` 1679-1692 | same as c1 | ctor → `getDistribution` 1773-1778 → 1698; then 1691 |
| Setup shortcuts (stubs, attributes set by hand, private methods) | none; public ctor and method | none | none; uses ctor-converted `solid.distrib` |
| Case (species, state, sizes) | species 1 only, 298.15 K; $L=0..200$, 5 nodes | species 1; geometric $L=10\cdot1.5^k$, 8 nodes | species 1; $L=20..120$, 6 nodes; $M=10^{-3}$ kg |
| Where the expected value comes from | NumPy: $n_iL_i^3/\sum n_jL_j^3$ | PharmaPy at $k_v=1$ | input weights $w/\sum w$ |
| Numerical conventions the expected value shares with the code | uniform $\Delta L$ dropped; rectangle bins; relies on $R_q=1$ | none in expected value; grid and widths shared by both sides | $\Delta L$ and $L^3$ cancel inside PharmaPy; needs $R_q=1$ |
| Units and basis | dimensionless ratios; $\mu\mathrm{m}$ factors cancel | dimensionless | $\rho$ and $10^{\pm18}$ cancel; volume = mass basis (single density) |
| Tolerance, and the numerical error expected on this path | $10^{-6}$; round-off $\sim10^{-15}$ | $10^{-6}$; round-off | $10^{-6}$; round-off |
| Does the case reach the term the issue describes? | yes; $k_v\neq1$ at line 1691 | yes; $k_v\neq1$ at line 1691 | yes; lines 1698 and 1691 |

## c1

$$
f_i(k_v)=\frac{n_iL_i^3}{\sum_j n_jL_j^3},\qquad \sum_i f_i=1,\qquad k_v\in\{0.1,0.3,\pi/6,0.7,1\}
$$

**The idea.**
1. Principle: a volume fraction is a bin's share of a total that the same shape factor scales, so the shape factor cancels.
2. Derivation: $V_i=k_vn_iL_i^3\Delta L$. Then $\sum_jV_j=k_v\Delta L\sum_jn_jL_j^3$ on a uniform grid, so $\phi_i=n_iL_i^3/\sum_jn_jL_j^3$, which does not depend on $k_v$ or $\Delta L$.
3. Case design: a uniform grid and $n=0$ at both ends make the trapezoid equal the bin sum ($R_q=1$), so the separate quadrature mismatch is switched off. The sweep includes $k_v=1$, where the bug does not show.
4. The defect would make $f_i=k_v\phi_i$, which fails both the per-bin and the sum checks for every $k_v<1$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The code uses particle volume $k_vL^3$ with one scalar $k_v$ (`Phases.py:1471`, `1498`) and solid volume $k_v\mu_3$ (`1559`). The grid is uniform, so `dx` is the scalar 50 (`Phases.py:1734-1737`). With `mass=0` the constructor stores `distrib` unchanged (`1779-1780`), so `solid.distrib` is exactly `n`. The node $L=0$ gives $L^3=0$, and that path has no division by $L$.
- **Is the expected value independent of the implementation?** Yes. It is `x**3 * n / sum`, computed in NumPy without PharmaPy. By hand: $n_iL_i^3=[0,\,5\times10^{11},\,10^{12},\,1.6\times10^{12},\,0]$, sum $3.1\times10^{12}$, so the expected value is $\approx[0,\,0.1613,\,0.3226,\,0.5161,\,0]$.
- **Conventions physics does not fix:** the expected value drops the uniform $\Delta L$ and uses rectangle bin volumes $n_i\Delta L L_i^3$. The trapezoid gives the same result here: $\mu_3=50\cdot3.1\times10^{12}\,\mu\mathrm{m}^3$ both ways, because the end values are zero. A fix that normalizes by $k_v\mu_3$ and one that normalizes by the bin sum agree on this fixture. A fix that also changes how the numerator assigns weight to the end nodes is not distinguished either, because those nodes are zero.
- **Units, basis, tolerance:** both sides are dimensionless. The $10^{-18}$ factor cancels between the numerator (`1692`) and `getMoments` (`1813-1814`). The error is normalized by $\max\phi_i$. The tolerance $10^{-6}$ is far above the expected round-off.
- **Could it fail?** Under the snapshot code, $f=k_v\phi$. At $k_v=0.1$ the per-bin error is $0.9\cdot0.5161/0.5161=0.9$ and the sum error is $0.9$. Both are far above $10^{-6}$.
- **Open:** whether 1-D `mom_three` is a shape-$(1,)$ array (from `np.float64 *= array`, `1805`, `1813-1814`) so that the item assignment at `1689` works. This depends on the NumPy version and was not executed. The same applies to c2 and c3.

## c2

$$
f_i(k_v)=f_i(k_v^{\mathrm{ref}}=1)\quad\forall i,\qquad k_v\in\{0.1,0.25,\pi/6,0.8\}
$$

**The idea.**
1. Principle: the shape factor multiplies every crystal volume and the total by the same amount, so it is a common factor.
2. Derivation: whatever normalization $D$ is used, if $V_i\propto k_v$ and $D\propto k_v$, then $V_i/D$ does not depend on $k_v$. This holds for any grid and any quadrature that the numerator and $D$ share.
3. Case design: the geometric grid and nonzero end densities ($n_0=10^5$, $n_7=10^4$) give $R_q\neq1$ on purpose. Comparing against PharmaPy's own $k_v=1$ output removes the quadrature question from the check.
4. The defect would make $f(k_v)=k_v\,f(1)$, a relative deviation of $\lvert k_v-1\rvert$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** $k_v$ enters `convert_distribution` only at `Phases.py:1691` and nowhere in `getMoments` (`1784-1816`) or `_get_grid_spacing` (`1734-1745`). With `mass=0` the stored `distrib` does not depend on $k_v$ (`1779-1780`). The grid is nonuniform, so the geometric-boundary widths are used (`1739-1745`). The ratio is 1.5, so `isclose` at `1735` is false.
- **Is the expected value independent of the implementation?** No. The reference is PharmaPy's own `convert_distribution` at $k_v=1$. This is a metamorphic relation between two outputs; no absolute value is checked.
- **Conventions physics does not fix:** both sides share the geometric widths and the trapezoidal $\mu_3$. The relation does not depend on which ones are used. It does not test $\sum f_i=1$, so the $R_q$ mismatch (about $0.8$ on the issue's geometric control) is invisible by design.
- **Units, basis, tolerance:** dimensionless. The error is normalized by $\max f(1)$. The tolerance is $10^{-6}$.
- **Could it fail?** Under the snapshot code, the deviation is $\lvert k_v-1\rvert$: $0.9$ at $k_v=0.1$. A change that removes $k_v$ from the output but scales the result wrongly in some $k_v$-independent way would pass (for example, normalizing by $\mu_3$ without $k_v$ and without a bin sum, or returning all zeros: the scale floor `1e-300` makes zero minus zero pass).
- **Open:** whether the expert treats "no absolute or sum check" as enough coverage for an issue whose acceptance list asks for nonuniform-grid handling of the remaining quadrature mismatch.

## c3

$$
n_i=\frac{M\,w_i}{\rho\,k_v\,L_i^3\,\Delta L}\cdot10^{18},\qquad
f_i=\frac{k_v\,n_i\,\Delta L\,L_i^3}{k_v\,\mu_3}\cdot10^{-18}=\frac{w_i}{\sum_j w_j}
$$

**The idea.**
1. Principle: conservation of solid volume through a change of basis (volume fractions → number density → volume fractions).
2. Derivation: the constructor gives $n_i\propto w_i/(k_vL_i^3\Delta L)$. Then $n_i\Delta L L_i^3\propto w_i/k_v$, and the total is $\propto\sum_j w_j/k_v$, so the ratio is $w_i/\sum_j w_j$.
3. Case design: $L$ starts at 20 µm, which avoids dividing by $L^3=0$ in the inverse branch. Zero weights at both ends on a uniform grid make the trapezoid equal the bin sum. There is one species, so one density and mass basis = volume basis.
4. The defect would return $k_v\,w_i/\sum w_j$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** With `mass=1e-3 > 0` the constructor normalizes the weights (`Phases.py:1776`) and calls the inverse branch (`1777-1778`, `1698-1699`), which divides by `self.kv` (set at `1498`, before `1538`). By hand on the snapshot: $\mu_3=10^{-18}\Delta L\sum_i n_iL_i^3=(M/\rho)/k_v$ (zero ends), so $f_i=(M/\rho)\,w_i/\mu_3=k_v\,w_i$. Density cancels. The default `distrib_type='vol_perc'` (`1415`) is not branched on in `getDistribution` (`1773-1782`).
- **Is the expected value independent of the implementation?** The target $w/\sum w$ is the input. The number density in between is PharmaPy's own inverse conversion, so both directions are code under test.
- **Conventions physics does not fix:** this needs $R_q=1$ (uniform grid, zero-weight ends). $\Delta L$ and $L^3$ cancel inside PharmaPy, so the check does not depend on the width rule.
- **Units, basis, tolerance:** $M$ [kg], $\rho$ [$\mathrm{kg\,m^{-3}}$]. The factors $10^{18}$ (`1699`) and $10^{-18}$ (`1692`, `1813-1814`) cancel. The tolerance is $10^{-6}$.
- **Could it fail?** Under the snapshot code, the error is $(1-k_v)\cdot0.4/0.4=1-k_v\approx0.476$ for $k_v=\pi/6$ and $0.7$ for $k_v=0.3$. Because the round trip cancels any common factor, a change that also dropped $k_v$ from the inverse branch (`1698`) would still pass. The number densities would then be off by $1/k_v$, and this check would not see it.
- **Open:** whether the round trip, rather than an absolute number density, is enough to pin the inverse branch. The issue asks for a round trip "where quadratures agree", which this case meets.

## Overlap
- All three hit line `1691` with $k_v\neq1$, and each would show the $k_v$ scaling under the snapshot code.
- c1 and c3 both use uniform zero-ended grids ($R_q=1$) and check absolute fractions. c1 builds the number density directly. c3 builds it through the mass $>0$ inverse branch (`1698`).
- Only c2 uses a nonuniform grid and nonzero end values. It checks only $k_v$-invariance, not the sum or the quadrature mismatch.
- Only c1 checks $\sum f_i=1$ explicitly. c3 checks it implicitly because its targets sum to one.
- None of them exercises the crystallizer `vol_distrib` publication (`Crystallizers.py:2400`, `3307`), 2-D time-row inputs (`Phases.py:1807-1811`), the `x_distrib` argument of `convert_distribution`, or the provisional test (`tests/test_phase_names_and_distribution.py:211`).

## Questions for the expert
1. c1: since $R_q=1$ on its fixture, does its sum-to-one and bin-volume expectation depend on a quadrature convention the code shares, or is it pinned by physics on this grid?
2. c2: does a $k_v$-invariance relation against PharmaPy's own $k_v=1$ output, with no sum or absolute check, test what the issue claims? Note that it would also pass some $k_v$-free outputs with the wrong scale.
3. c3: since the round trip cancels any $k_v$ error shared by both branches, is checking the forward branch through the inverse branch an acceptable way to exercise the code it claims to?
4. All: is the open normalization choice (bin sum or $k_v\mu_3$ trapezoid) something the expected values must stay neutral on? c1 and c3 avoid it with $R_q=1$, and c2 avoids it by checking only a ratio.
