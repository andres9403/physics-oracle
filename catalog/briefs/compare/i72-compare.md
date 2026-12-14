# #72: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only; no review verdicts or run results. Not run: static reading.

**Headline:** The shortcut column design always takes the minimum reflux for a saturated-liquid feed, whatever feed quality the user gives. It also crashes, instead of falling back to 1.5 times the minimum, when the user asks for a positive reflux below that minimum.

**The error:**

$$
\begin{aligned}
&\sum_i \frac{\alpha_i z_i}{\alpha_i-\phi} = \underbrace{0}_{\text{should be } 1-q},\qquad R_{min}+1=\sum_i\frac{\alpha_i x_{D,i}}{\alpha_i-\phi}\\
&0<R_{user}<R_{min}\;\Rightarrow\; R = 1.5\,\underbrace{R_{min}^{\text{attribute}}}_{\text{should be the local } R_{min}\text{; not yet set}}
\end{aligned}
$$

```python
out = col.calculate_heuristics()          # or col.calc_min_reflux(x_D, x_B, D, B, z)
alpha = self.get_alpha(self.pres, z_feed)                          # Distillation.py:212
fun = (sum(alpha * z_feed /
           (alpha - phi + np.finfo(float).eps)))**2                # :215-216  <-- issue: residual is sum - 0, q_feed never read
phi = scipy.optimize.minimize(f, (alpha[LK]+alpha[HK])/2,
                              bounds=bounds, tol=1e-10).x          # :222-224
V_min = sum(alpha * dist_flowrate * x_dist / (alpha - phi))        # :227
min_reflux = (V_min - dist_flowrate)/dist_flowrate                 # :228-230
elif self.reflux > 0 and self.reflux < min_reflux:                 # :261
    reflux = 1.5 * self.min_reflux                                 # :266  <-- issue: attribute, set only at :500 / :652
```

**Notation:** $\alpha_i$ relative volatility of species $i$ to the heavy key [-]; $z_i$ feed mole fraction [-]; $x_{D,i}$ distillate mole fraction [-]; $q$ feed quality, moles of liquid per mole of feed [-]; $\phi$ Underwood root [-]; $R_{min}$ minimum reflux ratio $L/D$ [-]; $R_{user}$ reflux requested by the user [-]; $D$, $B$ distillate and bottoms molar flows (feed basis $F=1$).

## TL;DR
- **Context:** `calc_min_reflux` gives the Underwood $R_{min}$. `calculate_heuristics` turns it into a reflux, a plate count and a feed plate. Both steady-state and dynamic columns run this before solving.
- **c1:** binary, constant $\alpha$. Compares the code's $R_{min}$ with a McCabe–Thiele pinch value (q-line meets equilibrium curve) for $q\in\{0,0.5,1,1.4\}$. Binary only; does not reach the crash.
- **c2:** binary, $q=1$, $R_{user}=0.5R_{min}$. Expects the returned reflux to be $1.5R_{min}$, with $R_{min}$ from the closed form ($=1.1$). Leaves the $q$ defect out.
- **c3:** three components, constant $\alpha$, light non-key. Expected $R_{min}$ comes from the same two Underwood equations, with $1-q$ and solved by `brentq`, for $q\in\{0,0.5,1,1.3\}$. Does not reach the crash.
- **Key differences:** c1 gets its expected value from a different graphical method (pinch), which agrees with Underwood only for binaries. c3 uses the same equations as the code, written out independently. c2 checks control flow and the documented 1.5 heuristic.
- **Main open question:** is the factor $1.5$ in c2 physics or a convention? Is a textbook re-statement of the code's own equations (c3) an independent expected value?

## The defect in detail
Underwood's first equation sets $\sum_i \alpha_i z_i/(\alpha_i-\phi)$ equal to $1-q$, so the root $\phi$ moves with the feed's thermal state. The code drives the sum to zero (lines 214-218) and never reads `self.q_feed` in lines 204-232. That is the $q=1$ case. Physics requires minimizing the residual against $1-q$ instead, as the issue states. The error vanishes only for $q_{feed}=1$. Separately, the below-minimum branch (line 266) reads `self.min_reflux`. That attribute is first assigned after `calculate_heuristics` returns (line 500 in `solve_unit`, line 652 in `column_startup`) and not in `__init__` (lines 23-44, 360). The first call therefore raises `AttributeError`. Using the local `min_reflux` from line 246 gives the documented fallback.

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | `balance_closure` | `bounds` | `balance_closure` |
| Law it checks (one line) | Underwood $R_{min}$ = McCabe–Thiele pinch $R_{min}$ (binary) | $R_{user}<R_{min}\Rightarrow R=1.5R_{min}\ge R_{min}$ | Underwood root satisfies $\sum=1-q$; $R_{min}$ from 2nd eq. |
| PharmaPy code it calls (`file:line`) | `calc_min_reflux` `Distillation.py:204-232` | `calculate_heuristics` `:234-309`, `calc_min_reflux` `:204-232` | `calc_min_reflux` `:204-232` |
| Setup shortcuts (stubs, attributes set by hand, private methods) | No `Inlet`; `get_alpha` stubbed; indices and `z_feed` set by hand | Also stubs `global_material_bce`, `calc_num_min` | Same as c1 |
| Case (species, state, sizes) | 2 species, $\alpha=2.5$, $z=0.5$, $x_D=0.95$ | 2 species, $q=1$, $R_{user}=0.55$, 10 plates, feed plate 5 | 3 species, $\alpha=[4,2,1]$, $z=[0.3,0.4,0.3]$ |
| Where the expected value comes from | `brentq` on q-line ∩ equilibrium; pinch formula | Closed-form binary $R_{min}$ times 1.5 | `brentq` on Underwood eq. 1, then eq. 2 |
| Numerical conventions the expected value shares with the code | None beyond constant $\alpha$ | The 1.5 heuristic factor (`:258`, `:264`) | Same two-equation Underwood form; root interval $[\alpha_{HK},\alpha_{LK}]$ |
| Units and basis | Mole fractions, $F=1$; dimensionless $R$ | Same | Same |
| Tolerance, and the numerical error expected on this path | $10^{-3}$ rel.; L-BFGS-B error not measured | $10^{-3}$ rel.; same optimizer | $10^{-3}$ rel.; same optimizer |
| Does the case reach the term the issue describes? | Defect 2 yes ($q\ne1$); defect 1 no | Defect 1 yes; defect 2 no ($q=1$) | Defect 2 yes; defect 1 no |

## c1

$$
R_{min}=\frac{x_D-y^*}{y^*-x^*},\qquad y^*=\frac{\alpha x^*}{1+(\alpha-1)x^*},\qquad (q-1)\,y^*=q\,x^*-z_F
$$

($x_D$, $z_F$ light-key fractions; $x^*,y^*$ pinch compositions; $\alpha$ the LK/HK volatility.)

**The idea.**
1. Principle: at minimum reflux, the operating lines, the q-line and the equilibrium curve meet at one point, the pinch. For a binary with constant $\alpha$ and constant molar overflow, Underwood's method is exact and gives the same $R_{min}$.
2. Derivation: the q-line is $y=\frac{q}{q-1}x-\frac{z_F}{q-1}$. Intersect it with the equilibrium curve to get $(x^*,y^*)$. The rectifying line through $(x_D,x_D)$ and $(x^*,y^*)$ has slope $R/(R+1)$, which gives the formula above.
3. Case: two species isolate the q-line geometry. $q=1$ is an anchor where the code and physics already agree. $q=0,0.5,1.4$ move the pinch.
4. The defect makes the code return the $q=1$ value (1.1) for every $q$.

Hand arithmetic, $\alpha=2.5$, $z_F=0.5$, $x_D=0.95$:
- $q=1$: $x^*=0.5$, $y^*=1.25/1.75=0.71429$, $R_{min}=0.23571/0.21429=1.1$.
- Underwood $q=1$: $\phi=2.5/1.75=1.42857$, $V/D=2.375/1.07143-0.05/0.42857=2.1$, so $R_{min}=1.1$. Agrees.
- $q=0$: $y^*=0.5$, $x^*=0.5/1.75=0.28571$, $R_{min}=0.45/0.21429=2.1$.
- Underwood $q=0$: $\phi^2-1.75\phi=0\Rightarrow\phi=1.75$, $V/D=3.1$, so $R_{min}=2.1$. Agrees.
- $q=0.5$: $1.5x^2+2x-1=0\Rightarrow x^*=0.38743$, $y^*=0.61257$, $R_{min}\approx1.499$.
- Pre-fix residual: $\lvert1.1-2.1\rvert/2.1\approx0.48$ at $q=0$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The code implements Underwood with constant $\alpha$ evaluated once (line 212) and the second equation on the given $x_D$ (line 227). For a binary, that is equivalent to the pinch construction, as the hand arithmetic above confirms at $q=0$ and $q=1$. The q-line form in `h` is algebraically the standard one. $q=1.4$ (subcooled) lies outside the docstring wording "fraction of liquid" (line 325). The textbook relation still holds there, and the root stays in $(1,2.5)$ because the sum spans $-\infty$ to $+\infty$.
- **Is the expected value independent of the implementation?** Yes, in the sense that it comes from McCabe–Thiele geometry and `brentq`, without calling PharmaPy and without Underwood's equations.
- **Conventions physics does not fix:** none seen. The species order `[A,B]` with LK at index 0 is set by hand and matches `LK_index`/`HK_index` used at line 220.
- **Units, basis, tolerance.** All quantities are dimensionless mole fractions. $x_D=0.95$ is consistent with 95 % LK recovery and $D=0.5$. The tolerance is $10^{-3}$ relative, while the pre-fix gap is $\approx0.27$–$0.48$. The candidate's estimate of the L-BFGS-B error ($\sim10^{-4}$) is asserted, not derived.
- **Could it fail?** Pre-fix, every $q\ne1$ gives a gap of order 0.3–0.5. A fix that subtracts $1-q$ in the residual would bring the gap to optimizer error.
- **Open:** whether `minimize(..., tol=1e-10)` on a squared residual reaches $\lvert\sum-(1-q)\rvert\lesssim10^{-5}$ in practice. The import of `PharmaPy.Distillation` (assimulo, line 2) happens outside the `try` block, so an import failure would raise instead of returning `inf`. If a fix passes $q$ into `calc_min_reflux` as a new argument instead of reading `self.q_feed`, the direct call would need to change.

## c2

$$
0<R_{user}<R_{min}\;\Rightarrow\;R_{used}=1.5\,R_{min},\qquad R_{min}^{q=1}=\frac{1}{\alpha-1}\left(\frac{x_D}{z_F}-\frac{\alpha(1-x_D)}{1-z_F}\right)
$$

**The idea.**
1. Principle: a column cannot achieve the specified split below $R_{min}$. The documented fallback (warning text at lines 263-264, same factor as line 258) is $1.5R_{min}$.
2. Derivation: with $q=1$, the binary Underwood root has a closed form. $R_{min}=\frac{1}{1.5}(1.9-0.25)=1.1$ (matches c1's pinch value). Then $R_{user}=0.55<1.1$, so the expected reflux is $1.65$.
3. Case: $q=1$ keeps defect 2 out. Fixed $D$, $B$, $x_D$ and a stubbed $N_{min}=5$ avoid the thermodynamics. `num_plates=10` and `num_feed=5` skip Molokanov (lines 278-284) and Kirkbride (lines 298-302).
4. Pre-fix, line 266 raises `AttributeError`. The `try` block catches it and the check returns `inf`.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The feasibility part ($R_{used}\ge R_{min}$) is physics. The value $1.5R_{min}$ is the code's documented heuristic (line 258; constructor docstring lines 338-340 for the `None` case; warning at lines 263-264), not physics. The stubbed material balance is consistent with 95 %/5 % recovery: $0.475/0.5=0.95$.
- **Is the expected value independent of the implementation?** $R_{min}$ is closed form, computed without PharmaPy. The factor 1.5 is taken from the code's documented behaviour.
- **Conventions physics does not fix:** the 1.5 multiplier. A patch choosing another fallback (e.g. clipping to $R_{min}$, or raising an error) would fail the equality part but pass the feasibility part.
- **Units, basis, tolerance.** Dimensionless. $10^{-3}$ relative on $1.65$. The reflux inherits the optimizer error in $R_{min}$ (line 222).
- **Could it fail?** Pre-fix, it returns `inf` from the crash. Post-fix (local `min_reflux`), it gives about $1.65$. It does not exercise the $q$ defect, because $q=1$ gives the same root either way.
- **Open:** whether the expert treats the 1.5 heuristic as part of "the model being simulated" (it is documented) or as a convention. Stubbing `global_material_bce` and `calc_num_min` on the instance works because lines 243 and 250 call them through `self`.

## c3

$$
\sum_i\frac{\alpha_i z_i}{\alpha_i-\phi}=1-q,\quad \alpha_{HK}<\phi<\alpha_{LK};\qquad R_{min}+1=\sum_i\frac{\alpha_i x_{D,i}}{\alpha_i-\phi}
$$

**The idea.**
1. Principle: Underwood's two equations for constant $\alpha$ and constant molar overflow, with the feed-quality right-hand side.
2. Derivation: species balances at the two pinch zones give eq. 1 with $1-q$. Between $\alpha_{HK}=1$ and $\alpha_{LK}=2$ every term increases with $\phi$, so the root is unique. Eq. 2 with the distillate composition then gives $V_{min}/D$.
3. Case: a light non-key (A, $\alpha=4$) tests the multicomponent sum. Its sharp split to the distillate mirrors `x_NLK = 1` (line 40). $d=[0.3,0.38,0.015]$, $D=0.695$, $x_D\approx[0.4317,0.5468,0.0216]$.
4. Pre-fix, the code returns the $q=1$ root for every $q$.

Rough hand bisection:
- $q=1$: $\phi\approx1.208$ gives $R_{min}\approx0.90$.
- $q=0$ (sum $=1$): $\phi\approx1.39$ gives $R_{min}\approx1.40$.
- Pre-fix gap $\approx0.36$ relative at $q=0$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** Same assumptions as the code: constant $\alpha$ (stub replaces line 212), root bounded in $[\alpha_{HK},\alpha_{LK}]$ (line 220), second equation on the given $x_D$ (line 227). The candidate cites "Class 2" in Seader & Henley, although its own sharp-split assumption describes non-distributing non-keys (Class 1). $q=1.3$ is again beyond the docstring's "fraction" (line 325).
- **Is the expected value independent of the implementation?** It is computed without PharmaPy (`brentq`, `xtol=1e-14`). It still uses the same two-equation formulation the code uses. There is no second method behind it, unlike c1's pinch construction.
- **Conventions physics does not fix:** none beyond what the method itself specifies. The bracket $[1+10^{-10},\,2-10^{-10}]$ matches the code's bounds. The code's `eps` in the denominator (line 216) is negligible here.
- **Units, basis, tolerance.** Dimensionless, $F=1$. `x_bot` and `B` are passed but unused (lines 204-232). Tolerance $10^{-3}$, against a pre-fix gap of order 0.3+.
- **Could it fail?** Yes, at $q=0$, $0.5$ and $1.3$ pre-fix. $q=1$ is the anchor.
- **Open:** optimizer accuracy (as in c1). Same import and signature caveats as c1. With three species, the sum still spans $-\infty$ to $+\infty$ in $(1,2)$, so the bounded optimizer has a root to find; convergence was not run.

## Overlap
- c1 and c3 both check defect 2 by calling `calc_min_reflux` directly over a sweep of $q$, both include $q=1$ as an anchor, and both include a $q>1$ point. c1 uses a different method (pinch geometry), binary only. c3 uses the same Underwood equations, multicomponent with a non-key.
- c2 alone reaches line 266 (defect 1) and the reflux branching in `calculate_heuristics`. It is the only one that uses the 1.5 factor.
- None reaches `global_material_bce`, `get_alpha`'s thermodynamics, Molokanov or Kirkbride, the downstream users of the $q=1$ $R_{min}$ (lines 274, 288-289).
- c1 and c2 share the $q=1$ binary $R_{min}=1.1$.

## Questions for the expert
1. (c2) Is the 1.5 fallback (documented at lines 258 and 263-264) a property of the model, or a convention a different fix could legitimately change?
2. (c3) Is the textbook Underwood procedure, written independently from the code but with the same equations, an expected value "derived independently of the implementation"?
3. (c1, c3) Are $q>1$ cases (1.4, 1.3) within the domain of `q_feed` as documented ("fraction of liquid", line 325)?
4. (c1, c2, c3) Is $10^{-3}$ relative above the error of bounded `minimize` with `tol=1e-10` on a squared residual (lines 222-224)? No candidate derives the "≈1e-4" figure.
5. (c3) Does the Class 1 vs Class 2 citation mismatch matter, given that the sharp split of the light non-key matches the code's `x_NLK = 1` (line 40)?
