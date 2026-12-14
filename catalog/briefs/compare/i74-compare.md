# #74: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only; no review verdicts or run results. Not run: static reading.

**Headline:** When a filter cake is deliquored, the crystal sizes are still in micrometres where the formulas expect metres. As a result the cake's entry pressure comes out a million times too small, and the residual liquid saturation sits at its lowest possible value.

**The error:**

$$
p_{b,\text{code}}=\frac{\int \dfrac{4.6\,(1-\varepsilon)\,\sigma}{\varepsilon\,\underbrace{x}_{\text{should be } d=10^{-6}x}}\,n\,dx}{\int n\,dx},\qquad
N_{cap,\text{code}}=\frac{\varepsilon^{3}\,\underbrace{x^{2}}_{\text{should be } d^{2}}\,(\rho_l g H+\Delta P)}{(1-\varepsilon)^{2} H\,\sigma}
$$

```python
theta, states = DeliquoringStep(n).solve_unit(deltaP, runtime)
csd = self.Solid_1.distrib #* 1e6                         # SolidLiquidSep.py:293  (#/um)
diam_i = self.Solid_1.x_distrib# * 1e-6  # um             # SolidLiquidSep.py:294  <-- issue: um grid, conversion commented out
s_inf = get_sat_inf(diam_i, csd, deltaP, epsilon, ...)    # SolidLiquidSep.py:307
capillary_number = porosity**3 * x_vec**2 * (...)         # SolidLiquidSep.py:109  (x_vec = um midpoints)
s_inf = 0.155 * (1 + 0.031*capillary_number**(-0.49))     # SolidLiquidSep.py:122
p_thresh = 4.6 * (1 - epsilon) * surf_tens / epsilon / diam_i   # SolidLiquidSep.py:313
p_thresh = trapezoidal_rule(diam_i, p_thresh*csd) / mom_zero    # SolidLiquidSep.py:314
x_csd = self.Solid_1.x_distrib  # [m]                     # Drying_Model.py:749  <-- same um grid, labelled [m]
```

**Notation:** $p_b$ threshold (entry) pressure [$\mathrm{Pa}$]; $\varepsilon$ cake porosity [-]; $\sigma$ surface tension [$\mathrm{N\,m^{-1}}$]; $x$ stored crystal size [$\mu\mathrm{m}$]; $d$ crystal size [$\mathrm{m}$]; $n$ number density [$\#\,\mu\mathrm{m}^{-1}$]; $N_{cap}$ capillary number [-]; $S_\infty$ irreducible saturation [-]; $\rho_l$ liquid density [$\mathrm{kg\,m^{-3}}$]; $g$ gravity [$\mathrm{m\,s^{-2}}$]; $H$ cake height [$\mathrm{m}$]; $\Delta P$ applied gas pressure difference [$\mathrm{Pa}$].

## TL;DR
- **Context:** `DeliquoringStep.solve_unit` computes $S_\infty$ and $p_b$ from the cake's size distribution before integrating the Wakeman PDE. `Drying.solve_unit` computes $S_\infty$ the same way, through `get_sat_inf`.
- **c1:** checks the deliquoring $p_b$ against $4.6(1-\varepsilon)\sigma\langle 1/d\rangle_N/\varepsilon$ in SI, with an analytic mean. It does not touch $S_\infty$.
- **c2:** checks the deliquoring $S_\infty$ against Wakeman's correlation at $d=20\,\mu\mathrm{m}$ with the gross $\Delta P$. It does not touch $p_b$.
- **c3:** checks the $S_\infty$ that the dryer `Drying` computes, against the same correlation. The net cake $\Delta P$ in its expected value is read back from the code.
- **Key differences:** c1 and c2 run the method the issue names and cover disjoint quantities. c3 runs the sibling caller that the issue only flags as "likely related".
- **Key differences:** all three use a narrow distribution, so the code's weighting choices (number-weighted for $p_b$, volume-weighted for $S_\infty$) barely affect the result.
- **Main open question:** does a check on `Drying.solve_unit` (c3) exercise the code that #74 is about?

## The defect in detail
Both correlations are written in SI units: the capillary number is dimensionless only when $d$ is in metres, and $p_b$ comes out in pascals only when $d$ is in metres. `x_distrib` is stored in micrometres (`Phases.py:993-995`). So with micrometres, $N_{cap}$ is $10^{12}$ times too large and $S_\infty$ collapses to its 0.155 floor (`SolidLiquidSep.py:122`). The pointwise $p_b$ is $10^{6}$ times too small (`:313`). Per the issue and the physics, an implementation should evaluate both with $d=10^{-6}x$. Each per-bin $S_\infty$ value is a function of $d$, and the volume weights are normalized, so their scale cancels (`:117, :126-128`). The $p_b$ average at `:314` is different: it integrates over `diam_i` with the per-µm density `csd` (the `#* 1e6` at `:293` is also commented out). By hand, converting only `diam_i` multiplies $p_b(x)$ by $10^{6}$ and the integration step by $10^{-6}$, so the average at `:314` is unchanged unless the density or the grid is also rescaled. The error would vanish only if sizes were given in metres. It never vanishes for realistic sizes.

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | dimensional | dimensional | dimensional |
| Law it checks (one line) | $p_b=4.6(1-\varepsilon)\sigma\langle 1/d\rangle_N/\varepsilon$ | Wakeman $S_\infty(N_{cap})$, gross $\Delta P$ | Wakeman $S_\infty(N_{cap})$, net cake $\Delta P$ |
| PharmaPy code it calls (`file:line`) | `SolidLiquidSep.py:289-366` (stops at `CVode`) | same; reads `sat_inf` (`:310`) | `Drying_Model.py:616-761`, `get_sat_inf` `:98` |
| Setup shortcuts (stubs, attributes set by hand, private methods) | liquid/cake stubs; setter `:182` bypassed; `CVode` patched | identical to c1 | all phases stubbed; setter `:97` bypassed; `Explicit_Problem` patched |
| Case (species, state, sizes) | uniform $n$, $19.9$–$20.1\,\mu\mathrm{m}$, $\varepsilon=0.4$, $\sigma=0.072$ | same, $\Delta P=2\times10^4$, $H=0.01$ | same sizes; $\Delta P_{in}=2\times10^4$, 3 nodes |
| Where the expected value comes from | analytic $\ln(d_{max}/d_{min})/(d_{max}-d_{min})$ | hand formula at $d=20\,\mu\mathrm{m}$ | hand formula; $\Delta P$ taken from `dryer.deltaP` |
| Numerical conventions the expected value shares with the code | number weighting of $1/d$ (as `:314`) | none beyond narrow-CSD limit | media split of $\Delta P$ (`Drying_Model.py:738-742`) |
| Units and basis | SI, $d$ in m | SI; $g=9.81$ vs code $9.8$ (`:31`) | SI; $g=9.81$ vs code $9.8$ |
| Tolerance, and the numerical error expected on this path | $10^{-3}$; trapezoid about $4\times10^{-8}$ | $10^{-4}$; weighting about $10^{-5}$ | $10^{-4}$; weighting about $10^{-5}$ |
| Does the case reach the term the issue describes? | yes, `:313-314` | yes, `:307`→`:109` | sibling site `Drying_Model.py:749-755` |

## c1

$$
p_b=\frac{4.6\,(1-\varepsilon)\,\sigma}{\varepsilon}\,\Big\langle\frac1d\Big\rangle_N,\qquad \Big\langle\frac1d\Big\rangle_N=\frac{\ln(d_{max}/d_{min})}{d_{max}-d_{min}}
$$

**The idea.**
1. Principle: the entry pressure of a packed bed scales as surface tension over pore size, and pore size scales with particle size (Wakeman's correlation).
2. Derivation: the pointwise value is $p_b(d)=4.6(1-\varepsilon)\sigma/(\varepsilon d)$. A number-weighted mean over a uniform $n$ gives $\int_{d_{min}}^{d_{max}} d^{-1}\,\mathrm{d}d/(d_{max}-d_{min})$, which equals the logarithm formula, with $d=10^{-6}x$.
3. Case: $\varepsilon$ and $\sigma$ are fixed by stubs to remove the thermo data. The narrow distribution makes the weighting basis immaterial. Stopping at `CVode` avoids the PDE, which is not needed because `p_thresh` is set at `:316`, before `:362`.
4. Defect: with $x$ in µm the code's $p_b$ is $10^{-6}$ of the expected value.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The code applies the same pointwise law (`:313`) and a number-weighted grid average (`:314`, `Commons.py:673-679`) divided by `moments[0]`. `getMoments` with order 0 gives $\int n\,dx$ with factor $1$ (`Phases.py:1279-1292`), so `:314` is a number mean. $\varepsilon$ comes from `getPorosity` (`:299`), which the candidate overrides on the instance. $\sigma$ is `np.mean` of the stubbed array (`:305-306`).
- **Is the expected value independent of the implementation?** Yes, it is a closed-form integral. It does not call PharmaPy.
- **Conventions physics does not fix:** the expected value uses number weighting, the same as `:314`. For this case, volume weighting would differ by about $3s^2/\bar x^2$, where $s^2=(0.2)^2/12=3.3\times10^{-3}\,\mu\mathrm{m}^2$ is the size variance and $\bar x=20\,\mu\mathrm{m}$ the mean size: $3\times3.3\times10^{-3}/400\approx2.5\times10^{-5}$, well below $10^{-3}$.
- **Units, basis, tolerance.** By hand: $4.6\times0.6\times0.072/0.4=0.4968\ \mathrm{N\,m^{-1}}$ and $\langle1/d\rangle\approx5.0\times10^{4}\,\mathrm{m^{-1}}$, so the expected value is $\approx2.48\times10^{4}$ Pa. The trapezoid error on $1/x$ with step $0.01$ is about $h^2/(6x^2)\approx4\times10^{-8}$.
- **Could it fail?** Pre-fix, the code gives $\approx0.0248$ Pa and the residual is $\approx1-10^{-6}$. By the hand argument in "The defect in detail", restoring only `:294` would leave `:314` numerically unchanged, so the residual would stay $\approx1$ unless `csd` or the grid is rescaled too.
- **Open:** whether `SolidPhase(...)` with the relative path `tests/Flowsheet/data/compound_database.json` and five mass fractions (the file has five species) constructs fully past `Phases.py:1097`; this depends on the working directory. Whether the developers' fix touches `:293`/`:314`.

## c2

$$
S_\infty=0.155\left(1+0.031\,N_{cap}^{-0.49}\right),\qquad N_{cap}=\frac{\varepsilon^3 d^2(\rho_l g H+\Delta P)}{(1-\varepsilon)^2 H\sigma}
$$

**The idea.**
1. Principle: the liquid held back after drainage depends on the balance between the driving pressure gradient and the capillary forces (Wakeman's correlation).
2. Derivation: $N_{cap}$ is evaluated in SI at $d=2\times10^{-5}$ m, then substituted into $S_\infty$ and capped at 1.
3. Case: the narrow distribution makes the code's volume-weighted average equal to the value at the mean size. $N_{cap}\approx2\times10^{-3}$ keeps $S_\infty$ below the cap and well above the floor, so the two values are far apart.
4. Defect: with µm sizes, $N_{cap}$ is about $2\times10^{9}$, so the code returns $S_\infty\approx0.155$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The code applies the same formula per bin midpoint (`:107-110, :122-123`), volume-weights the bins (`:117, :126-128`) and passes the gross `deltaP` (`:307`). The scalar branch runs because `np.mean` returns a `float64` (`:108`). The code uses $g=9.8$ (`:31`).
- **Is the expected value independent of the implementation?** Yes, it is computed from the candidate's own constants.
- **Conventions physics does not fix:** it evaluates at a single $d$. The code's volume weighting shifts the effective $d$ by about $3s^2/\bar x\approx5\times10^{-4}\,\mu\mathrm{m}$ (relative $2.5\times10^{-5}$). With $\mathrm{d}\ln S_\infty/\mathrm{d}\ln d\approx-0.98\times0.40$, $S_\infty$ moves by about $10^{-5}$, which is close to the candidate's "$<10^{-5}$" and 10 times below the tolerance.
- **Units, basis, tolerance.** By hand: $N_{cap}=0.064\times4\times10^{-10}\times20098/(0.36\times0.01\times0.072)\approx1.99\times10^{-3}$. Then $N_{cap}^{-0.49}\approx21.1$, so $S_\infty\approx0.256$. The $g$ difference changes $\rho_l g H$ by 0.1 Pa out of about $2\times10^4$, a negligible effect.
- **Could it fail?** Pre-fix, the residual is $\approx(0.256-0.155)/0.256\approx0.40$. Restoring `:294` alone fixes `get_sat_inf`'s input, because the weights are scale-free.
- **Open:** the same `SolidPhase` construction question as c1. Whether the gross $\Delta P$ (`:307`), rather than the net of the filter medium, is the intended driving pressure in this unit; the candidate follows the code here.

## c3

$$
S_\infty=0.155\left(1+0.031\,N_{cap}^{-0.49}\right),\qquad N_{cap}=\frac{\varepsilon^3 d^2(\rho_l g H+\Delta P_{cake})}{(1-\varepsilon)^2 H\sigma}
$$

Here $\Delta P_{cake}$ is the gas pressure drop across the cake after the filter medium's share is subtracted [$\mathrm{Pa}$].

**The idea.**
1. Principle: the same Wakeman correlation, driven by the pressure drop across the cake alone.
2. Derivation: take $\Delta P_{cake}=\Delta P-\Delta P_{medium}$ from the dryer, form $N_{cap}$ with $d=2\times10^{-5}$ m, then compute $S_\infty$.
3. Case: every phase is stubbed so that only the code up to `get_sat_inf` runs. `Explicit_Problem` raises right after `self.s_inf` is set (`Drying_Model.py:753-761`).
4. Defect: `Drying_Model.py:749` passes the µm grid labelled `[m]`, so $S_\infty\to0.155$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The dryer passes the net `deltaP` (`Drying_Model.py:738-742, 753`), $\sigma$ as a mean and $\rho_l$ at node 0 (`:755`), and $\varepsilon$ from `CakePhase.porosity` (`:718`). The stubs make the nodes uniform. By hand, the stubs survive `:660-755`: `x_liq_init` is 1-D and `satur_init` has length 3 (`:683-691`); `names_states_in` is set by hand for `:671`.
- **Is the expected value independent of the implementation?** Only partly. `dP_cake` is read from `dryer.deltaP` (`:742`), so the medium split enters both sides identically. By hand: $\Delta P_{medium}=2\times10^4\times2.22\times10^9/(9\times10^{10}+2.22\times10^9)\approx481$ Pa, giving $\Delta P_{cake}\approx19519$ Pa.
- **Conventions physics does not fix:** single $d$ versus the code's volume weighting, about $10^{-5}$ as in c2.
- **Units, basis, tolerance.** By hand: $N_{cap}\approx2.56\times10^{-11}\times19617/2.592\times10^{-4}\approx1.94\times10^{-3}$, so $S_\infty\approx0.258$. The tolerance is $10^{-4}$.
- **Could it fail?** Pre-fix, the residual is $\approx0.40$. It reacts only to a change at `Drying_Model.py:749`, not to a change in `SolidLiquidSep.py:294`.
- **Open:** the issue cites `Drying_Model.py:548`, which in this snapshot is unrelated code. Whether any upstream path supplies `x_distrib` in metres to the dryer, as the `# [m]` comment claims, was not traced. The `np.trapz`/`np.trapezoid` fallback only feeds `moments[0]`, which `get_sat_inf` never uses (`SolidLiquidSep.py:98, :118`).

## Overlap
- c1 alone covers $p_b$ (`:313-314`), the term behind the liquid-pressure profile (`:260`) and the time scale (`:369-370`). It is also the only check sensitive to how the `:314` average is rescaled.
- c2 and c3 check the same correlation through the same `get_sat_inf`, but from different callers: c2 from `DeliquoringStep` with gross $\Delta P$, c3 from `Drying` with net $\Delta P$. They would split on a fix that touches only one caller.
- None of the three checks `theta_conv`, the PDE, or the output saturations.

## Questions for the expert
1. c3: does the dryer's call (`Drying_Model.py:749-755`) count as code that #74 covers, given that the issue calls it only "likely related, not independently confirmed"?
2. c3: is reading the medium-adjusted $\Delta P$ back from `dryer.deltaP` acceptable when deriving the expected value independently, given that both sides then share the media-split computation?
3. c1: the law is the SI $p_b$, but by hand the issue's one-line fix leaves the `:314` average unchanged. Should c1 be judged against the physics, or against what that fix would produce?
4. c1: the expected value is number-weighted, like `:314`. Is number versus volume weighting of $1/d$ a convention the check shares with the code, or is it immaterial at a $2.5\times10^{-5}$ effect against a $10^{-3}$ tolerance?
5. c2/c3: is a weighting effect of about $10^{-5}$ comfortably below the $10^{-4}$ tolerance, and is the gross $\Delta P$ in c2 (following `:307`) physically the intended driving pressure?
