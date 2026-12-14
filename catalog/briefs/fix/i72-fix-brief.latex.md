# Brief (LaTeX): issue #72 fix (PR #121), Underwood `q_feed` + below-Rmin crash

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `patch` (snapshot diff `pre/` → `post/`, single file `PharmaPy/Distillation.py`) |
| Repository | PharmaPy fork (owner not given in inputs) |
| Checkout HEAD | unused; static snapshots only, no git history |
| Base / Head SHAs | pre `660919eb5b` → post `8c7d14d806`, branch `fix/issue-72-distillation-underwood` |
| Baseline anchor | none; `repo-baseline.md` not used or created (by instruction) |
| Issue / PR | issue #72, PR #121 (no links; web/GitHub not consulted) |
| Execution | not run (by instruction); static reading, AST comparison of pre/post functions, pure-arithmetic check |
| CI on head | unknown |
| Verdict | One physics hunk (first Underwood equation now uses $1-q$), one crash fix that can also change numbers on re-solve, the rest rename/API/docs. At default settings, numbers change only when $q_{\text{feed}} \ne 1$. |

## Plain-language intuition

A shortcut column design (Fenske → Underwood → Gilliland/Molokanov → Kirkbride) gives the minimum reflux `Rmin`. That value then sets the default operating reflux (`1.5·Rmin`), the stage count and the feed tray. How much of the feed arrives as vapour (`q_feed`, liquid fraction) changes `Rmin`: vapour in the feed bypasses the stripping section, so the rectifying section needs more reflux. Before the fix, `Rmin` was always computed as if the feed were saturated liquid (`q = 1`), while the plate-by-plate step already used the real `q_feed`. So the design for any partly vaporised or subcooled feed rested on the wrong `Rmin`.

The second defect was a crash. A positive user reflux below `Rmin` was supposed to fall back to `1.5·Rmin`, but the code read an attribute that does not yet exist on the first solve, so it raised `AttributeError` instead of falling back.

## Mathematical and code delta

No `repo-baseline.md` exists for this run; unchanged equations are cited directly.

**Hunk inventory** (21 hunks, all in `PharmaPy/Distillation.py`; AST comparison shows that `calc_plates`, `material_balances`, `VLE`, `retrieve_results`, `kirkbride_correlation`, `molokanov_equation`, `calc_num_min` and `get_alpha` are unchanged in code, so their hunks are docstring/comment-only):

| Diff hunk (old → new) | Change | Tag | Changes numbers for inputs that already ran? |
| --- | --- | --- | --- |
| `-1,3 +1,5` | `import warnings` (post:1) | refactor/API | no |
| `-19,287 +21,565` (a) | `DEFAULT_REFLUX_TO_MINIMUM_RATIO = 1.5` (post:26); new kwarg + attribute (post:35, post:75) | refactor/API | no at default 1.5 |
| same (b) | first Underwood eq. target `0` → `1 − q_feed` (pre:214-218 → post:434, post:451-453) | **physics** | **yes, whenever `q_feed ≠ 1`** |
| same (c) | `phi.x` → `phi.x[0]`; builtin `sum` → `np.sum` (pre:224,227 → post:461,464) | refactor | no, apart from possible last-bit (ulp) summation-order differences (open question) |
| same (d) | below-Rmin branch: `1.5 * self.min_reflux` → `ratio * min_reflux` (pre:266 → post:546); default branch `1.5` → `ratio` (pre:258 → post:537) | crash/robustness | mostly no; **yes in the stale-attribute re-solve case below** |
| same (e) | renames `calc_min_reflux` → `calc_underwood_min_reflux`, `calculate_heuristics` → `calculate_shortcut_design` (post:392, post:490, post:525) | refactor/API | no by itself |
| same (f) | `states_di` units `'K'` → `'[K]'`, adds `'[-]'` to `x_liq`/`y_vap` (pre:71-83 → post:145-159) | docs/metadata | no; plot labels strip brackets (post/PharmaPy/Plotting.py:89-93) |
| same (g) | print text `K`/`Pa` → `[K]`/`[Pa]` (post:248-251); docstrings, unit comments | docs | no |
| `-308,11 +588,31` | `calc_min_reflux` and `calculate_heuristics` kept as deprecated aliases with `DeprecationWarning` (post:471-488, post:591-606); `DistillationColumn` signature (post:612-615) | refactor/API | no (the alias now returns the q-aware value) |
| `-358,134 +664,166` | `super().__init__` passes the ratio (post:666-668); the rest is docstrings/comments | refactor/API + docs | no |
| `-495,17 +833,30` | `solve_unit` calls `calculate_shortcut_design` (post:853) | refactor | no |
| `-540,9`, `-572,20` | `DynamicDistillation` kwarg + `super` call (post:930-933, post:983-985) | refactor/API | no |
| `-623,19`, `-652,9` | `column_startup(time_shortcut_design=None, **kwargs)` accepts the deprecated `time_heuristics` keyword; sets `self.shortcut_design` (post:1068-1125) | refactor/API | no |
| remaining 12 hunks (`-322`, `-350`, `-516`, `-550`, `-595`, `-663`, `-723`, `-740`, `-784`, `-806`, `-815`, `-843`) | docstrings, unit comments, a dead comment removed | docs | no |

Test files also differ between the snapshots (`tests/test_distillation.py`, new `tests/test_distillation_shortcut_design.py`, `tests/assimulo_helpers.py`, `tests/test_cryst_kinetics.py`), but they are **not in `i72.diff`** and are not inventoried here.

**Governing relations** (Underwood, constant `α`, constant molar overflow). Pinch balances summed over the feed stage, with $V - V' = (1-q)F$:

Equation 1 (feed):

$$
\sum_i \frac{\alpha_i z_i}{\alpha_i - \varphi} = 1 - q, \qquad \varphi \in (\alpha_{HK}, \alpha_{LK})
$$

Equation 2 (distillate):

$$
V_{\min} = \sum_i \frac{\alpha_i D\, x_{D,i}}{\alpha_i - \varphi}, \qquad L_{\min} = V_{\min} - D, \qquad R_{\min} = \frac{L_{\min}}{D}
$$

Pre (pre:214-218) minimises $\left(\sum_i \alpha_i z_i/(\alpha_i-\varphi+\varepsilon)\right)^2$, i.e. it solves Eq. 1 with $q \equiv 1$. Post (post:434-453) minimises $\left(\sum_i \alpha_i z_i/(\alpha_i-\varphi+\varepsilon) - (1-q)\right)^2$, i.e. it solves Eq. 1 as written.

Eq. 2 is unchanged (pre:227-230, post:464-467). $q$ changes $R_{\min}$ only through the root $\varphi$.

| Symbol | Code (post) | Units / basis | Convention |
| --- | --- | --- | --- |
| $q$ | `self.q_feed` (post:76; doc post:42-43) | [-], molar liquid fraction of feed | $q=1$ saturated liquid; the code accepts any float, and $q>1$ or $q<0$ (subcooled/superheated) only makes sense as a thermal-condition `q` |
| $\alpha_i$ | `get_alpha(pres, z_feed)` (post:194-200, used at post:433) | [-], $K_i/K_{HK}$ at the feed **bubble point** | $\alpha_{HK}=1$ exactly, so the bounds are $(1,\alpha_{LK})$ (post:457) |
| $z_i$, $x_{D,i}$ | `z_feed`, `x_dist` (post:117, post:277) | [-], mole fractions, Inlet species order | indices `LK_index`/`HK_index` from `name_species` (post:121-122) |
| $D$ | `dist_flowrate` (post:259) | mol/s; cancels in $R_{\min}$ | from the sharp-split balance with `x_NLK = 1`, `x_NHK = 0` (post:87-88) |
| $\varepsilon$ | `np.finfo(float).eps` (post:452) | [-] | only in Eq. 1's objective, not in Eq. 2 (same as pre) |
| reflux flag | `self.reflux` (post:534-549) | [-] | `None`/0 → $\text{ratio}\cdot R_{\min}$; $<0$ → $\lvert\text{reflux}\rvert R_{\min}$; $0<R<R_{\min}$ → $\text{ratio}\cdot R_{\min}$; else as given |
| `num_feed` | (post:86 comment vs post:651-653 doc) | [-] | comment says "from bottom", docstring says "top to bottom" (pre-existing inconsistency) |

Downstream consumers of `q` that were already correct and are unchanged: $L_m = L_n + qF$ (post:734, post:1218).

**Category.** Primary: a **governing-equation/balance error**. The first Underwood equation was hard-coded to its `q = 1` special case, dropping the $(1-q)F$ feed-vapour term from the feed-stage section-flow balance it comes from. Secondary: a cross-module **assumption inconsistency** (`Rmin` assumed `q = 1` while the operating lines at pre:383 used the real `q`). It is not a units, basis, indexing or VLE-model error, because `q`, `z` and `α` are all dimensionless and molar on both sides. The bundled crash is a separate defect (wrong variable: an attribute instead of the local, at pre:266).

**Is the fix exact?** For Eq. 1 the post code has the correct form (post:451-453). The root is still found numerically, by bounded `scipy.optimize.minimize` on a squared residual with `tol=1e-10` (post:459-461), the same method as before. Approximations are unchanged: constant `α` taken at the feed bubble point (post:433), the CMO-based Underwood framework, and only one root `φ` (enough for adjacent keys). No clips, guards or default changes were added: the ratio defaults to 1.5 (post:26), so the `None`/0 path is numerically identical (post:537). Bundled behaviour changes that can move numbers:

- **Stale `self.min_reflux` (pre:266).** Pre code crashed only when the attribute was missing. `solve_unit` sets `self.min_reflux` and overwrites `self.reflux` with the operating value (pre:500-502); `column_startup` does the same (pre:647, pre:652). On a repeat solve of the same object where `Rmin` has risen above the stored reflux (for example a time-varying inlet re-sampled at `final_time`, pre:750, or edited attributes), pre code ran silently with `1.5·Rmin_old`. Post code uses `ratio·Rmin_new` (post:546).
- **Branch flip from the physics hunk.** A user reflux between `Rmin_pre` and `Rmin_post` was accepted before and is replaced by `ratio·Rmin` after (post:540-546).
- **Renamed internal calls** (post:525, post:853, post:1107). Subclasses or monkeypatches that override the old names `calculate_heuristics`/`calc_min_reflux` are no longer reached by `solve_unit`/`column_startup`. Calling the aliases emits a `DeprecationWarning`.

## Compact trace

Illustrative synthetic case (made-up constant `α`, not from a fixture). Plain-python bisection on Eq. 1, then Eq. 2:

```text
species (order) : A = LK, B = HK, C (heavier)
α = (2.50, 1.00, 0.45)   z = (0.30, 0.50, 0.20)   F = 1 mol/s
perc_LK = 95, perc_HK = 5   ⇒ D = 0.285 + 0.025 = 0.31 mol/s, B = 0.69 mol/s
x_D = (0.919355, 0.080645, 0)            (post:254-277 sharp split)

q = 0.6 (40 % vapour feed)
  pre : ∑ αz/(α−φ) = 0    ⇒ φ = 1.633396,  V_min/D = 2.524856,  Rmin = 1.524856
  post: ∑ αz/(α−φ) = 0.4  ⇒ φ = 1.808534,  V_min/D = 3.224189,  Rmin = 2.224189   (+45.9 %)
  pre φ checked against the q = 0.6 equation: residual = −0.4 (not a root)

default reflux 1.5·Rmin : 2.287284 → 3.336284
Molokanov with assumed N_min = 6 (post:337-342), then ceil (post:555):
  X = 0.23193 → 0.25646;   N = 11.36 → 10.95;   num_plates 12 → 11
user reflux R = 2.0 : pre accepted (≥ 1.525), N = ceil(12.93) = 13
                      post 2.0 < 2.224 ⇒ replaced by 3.336, N = 11
sensitivity, post Rmin: q = 1 → 1.5249 (= pre);  q = 0 → 3.6694 (+141 %);  q = 1.2 → 1.2743 (−16 %)
```

Direction check: $\sum_i \alpha_i z_i/(\alpha_i-\varphi)$ increases monotonically in $\varphi$ on $(\alpha_{HK},\alpha_{LK})$, from $-\infty$ to $+\infty$. So a smaller $q$ (larger target) pushes $\varphi$ toward $\alpha_{LK}$ and raises $R_{\min}$, as expected physically. There is exactly one root for any finite $q$.

## Risks and reviewer checklist

- `q_feed = 1` inputs are unaffected apart from possible ulp-level summation-order differences (`np.sum` vs `sum`).
- `get_alpha` evaluates `α` at the feed bubble point even for vapour-containing feeds (post:433). This is unchanged but is now combined with a `q`-aware Eq. 1.
- A negative reflux multiplier with $\lvert\text{reflux}\rvert<1$ still yields $R<R_{\min}$ with no warning (post:538-539). This is pre-existing.
- `DynamicDistillation.material_balances` uses `self.feed_flowrate` for `Lm` but the time-varying `feed_flow` on the feed plate (post:1209, 1218, 1238). This is pre-existing and untouched.

Open questions for the expert (no tests are proposed here, by instruction):

- [ ] Does L-BFGS-B with `tol=1e-10` on a squared residual give enough accuracy in `φ` near the poles for extreme `q`? This was not verified statically.
- [ ] Is the stale-`self.min_reflux` re-solve path (pre:266 with pre:500-502/647-652) reachable in real workflows? It decides whether the crash hunk is purely robustness.
- [ ] Should `q_feed` outside `[0, 1]` be accepted given the "liquid fraction" docstring (post:42-43)?
- [ ] Should the ulp-level `np.sum`/`phi.x[0]` changes count as numerically neutral for classification?

**Evidence:** read `issue-72.md`, `i72.diff`, `pre/PharmaPy/Distillation.py`, `post/PharmaPy/Distillation.py`, `post/PharmaPy/Plotting.py:60-95`, `post/PharmaPy/Results.py:165-200`, `pre|post/pytest.ini`, test diffs (headers only); `diff -q -r pre post`; AST diff of pre/post functions (`ast.parse`, no import); plain-python bisection for the trace.
