# Fix brief: issue #74 / PR #194 (deliquoring and drying particle-size units)

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `patch` (pre snapshot vs post snapshot plus `i74.diff`) |
| Repository | PharmaPy (fork); files `PharmaPy/SolidLiquidSep.py`, `PharmaPy/Drying_Model.py` |
| Checkout HEAD | unused; snapshots only, no git history read |
| Base / Head SHAs | pre `8f56afce74` → post `880ff01633` (from `i74.diff` line 2) |
| Baseline anchor | none; `.review-local/repo-baseline.md` deliberately not created or read |
| Issue / PR | issue #74 (`issue-74.md`), PR #194 `fix/issue-74-particle-size-units` |
| Execution | not run (PharmaPy execution out of scope); static reading plus pure-arithmetic check |
| CI on head | not inspected |
| Verdict | Units/dimensional error (µm grid fed into SI correlations). For the threshold pressure and capillary number the fix is an exact unit rescaling. It also bundles a new `ValueError` guard, which turns some inputs that used to run (small crystals) into errors, plus a $[0,1]$ clip and an `ndim == 2` reduction change |

## Plain-language intuition

After a filter has formed a wet crystal cake, PharmaPy's `DeliquoringStep` models gas
blowing liquid out of the cake, and `Drying` models the cake drying afterwards. Both
need two cake properties computed from the crystal sizes. The first is the *irreducible
saturation* $S_\infty$, the liquid fraction that capillarity holds back and that gas cannot
remove. The second (deliquoring only) is the *threshold (entry) pressure* $p_b$, the gas
overpressure needed to start emptying pores. Both depend strongly on particle diameter:
smaller crystals hold liquid more tightly.

PharmaPy stores crystal sizes in micrometres, but the correlations expect metres. Before
the fix, the µm numbers went in unconverted, so a 100 µm crystal was treated as 100 m.
The capillary number came out about $10^{12}$ too large, which pinned $S_\infty$ at its 0.155 floor
for any realistic cake. $p_b$ came out exactly $10^{6}$ too small. The fix multiplies the size
grid by `1e-6` in both units. It also adds a guard that stops the run when the corrected
$S_\infty$ reaches 1, which now happens for micron-scale crystals.

## Mathematical and code delta

Baseline card not used (see table above). Pure docstring/comment hunks are listed for
completeness and change no numbers.

**Hunk inventory** (pre → post `file:line`)

| # | Location | Change | Tag | Numbers change for inputs that ran? |
| --- | --- | --- | --- | --- |
| 1 | SLS module docstring, post `SolidLiquidSep.py:7-11` | Destro et al. (2021) reference | docs | no |
| 2 | `get_alpha` docstring, post `SolidLiquidSep.py:67-95` | docstring only; body unchanged (pre `:73-95`) | docs | no |
| 3 | `get_sat_inf` docstring, post `SolidLiquidSep.py:134-167` | docstring only | docs | no |
| 4 | `get_sat_inf` reduction, pre `:128` → post `:198-201` | 2-D `s_inf` summed over size axis (axis 0) instead of over all elements | physics (latent) | only for direct callers whose props are not `float`; both in-repo callers pass floats (see conventions) |
| 5 | `get_sat_inf` clip, post `:203` | `np.clip(s_inf, 0, 1)` | crash/robustness | at most round-off (see exactness) |
| 6 | new `_validate_irreducible_saturation`, post `:208-246` | raises `ValueError` if `s_inf` is non-finite or $\ge 1$ | crash/robustness (new guard) | turns some runs into errors; changes no values |
| 7 | `solve_unit` docstring, post `:407-434` | docstring only | docs | no |
| 8 | `solve_unit` sizes, pre `:293-296` → post `:437-441` | `diam_i = x_distrib * 1e-6`; `csd`, `mom_zero`, `alpha` unchanged apart from comments | **physics** | **yes**, feeds hunks 4 and 10 and `get_sat_inf` |
| 9 | `solve_unit` guard call, post `:454-456` | calls hunk 6 | crash/robustness | as hunk 6 |
| 10 | `p_thresh`, pre `:313-314` → post `:463-469` | per-size $p_b$ now uses metres; integration measure kept on the µm grid | **physics** | **yes**, exactly $\times 10^{6}$ |
| 11 | Drying imports, pre `Drying_Model.py:16` → post `:16-21` | import validator | refactor | no |
| 12 | Drying docstring, post `Drying_Model.py:656-658` | docstring only | docs | no |
| 13 | Drying sizes, pre `:749-751` → post `:757-759` | `x_csd = x_distrib * 1e-6`; `csd`/`mom_zero` comments only | **physics** | **yes**, `self.s_inf` |
| 14 | Drying guard call, post `:764-766` | calls hunk 6 | crash/robustness | as hunk 6 |
| 15 | tests | not in `i74.diff`; post snapshot adds `tests/test_deliquoring_particle_size_units.py` and edits the `tests/test_drying_gas_balance.py:181-182` fixture from `[1.0, 2.0]` "[m]" to `[50.0, 100.0]` µm | tests | n/a |

**Governing relations** (Wakeman correlations as adapted in Destro et al. 2021 per post
docstring `SolidLiquidSep.py:161-166`; $x$ is the diameter in **m**):

$$
\begin{aligned}
\mathrm{Ca}_i &= \frac{\varepsilon^3\, x_i^2\, (\rho_l g h + \Delta P)}{(1-\varepsilon)^2\, h\, \sigma} \;[-], \qquad
S_{\infty,i} = \min\!\left(1,\; 0.155\,\bigl(1 + 0.031\,\mathrm{Ca}_i^{-0.49}\bigr)\right) \;[-] \\
S_\infty &= \sum_i w_i\, S_{\infty,i}, \qquad w_i = \frac{\bar n_i\, \Delta x_i\, \bar x_i^3}{\sum_j \bar n_j\, \Delta x_j\, \bar x_j^3} \;[-] \\
p_b(x) &= \frac{4.6\,(1-\varepsilon)\,\sigma}{\varepsilon\, x} \;[\mathrm{Pa}], \qquad
\bar p_b = \frac{\int p_b(x)\, n(x)\, dx_{\mu m}}{\mu_0}, \quad \mu_0 = \int n\, dx_{\mu m} \;[\mathrm{Pa}] \\
\theta_{conv} &= \frac{k\, \bar p_b}{\mu\, h^2\, \varepsilon\, (1 - S_\infty)} \;[\mathrm{s}^{-1}]
\end{aligned}
$$

Lines: $\mathrm{Ca}$ pre `:109-110` / post `:179-180`; $S_{\infty,i}$ pre `:122-123` / post `:192-193`;
$w_i$, $S_\infty$ pre `:117,126-128` / post `:187,196-201`; $p_b$, $\bar p_b$ pre `:313-314` / post `:463-469`;
$\theta_{conv}$ pre `:369-370` / post `:524-525`. Dimensional check: $x^2\,\mathrm{Pa} = \mathrm{N}$ and
$h\sigma = \mathrm{N}$, so $\mathrm{Ca}$ is dimensionless only when $x$ is in m. Likewise $\sigma/x$ is in Pa only when $x$ is in m.

**Before vs after**

| Quantity | Pre-fix (x read as µm-number in "m") | Post-fix | Ratio post/pre |
| --- | --- | --- | --- |
| $\mathrm{Ca}_i$ | uses µm magnitude → $\times 10^{12}$ too large | SI | exactly $10^{-12}$ |
| $w_i$ volume fractions | ratio of $\bar x^3$ terms; scale cancels | same | exactly 1 |
| $S_{\infty,i}$, $S_\infty$ | $\approx 0.155$ floor for any µm-scale cake | correlation value | non-linear ($\ge 1$) |
| $p_b(x)$, $\bar p_b$ | units N/(m·µm); $10^{6}$ too small | Pa | exactly $10^{6}$ |
| $\theta_{conv}$ | $\propto \bar p_b/(1-S_\infty)$ | same form | $10^{6}(1-S_{\infty,pre})/(1-S_{\infty,post})$ |
| Drying `self.s_inf` | floor $\approx 0.155$ | correlation value | non-linear |

The $\bar p_b$ integral measure is the stored µm grid both before (`diam_i` was the µm grid,
pre `:294,314`) and after (`size_grid_um`, post `:437,468`). $\mu_0$ comes from the same µm
measure (`Phases.py:1279-1280`, order-0 factor $(10^{-6})^0 = 1$ at `:1291-1292`). Hence the
average is consistent and only the integrand changes.

Downstream (Deliquoring): $\bar p_b$ enters the dimensionless liquid pressure
$p_{liq} = (p_{gas} - \bar p_b S^{*\,-1/\lambda})/\bar p_b$ (pre `:260`, post `:376`). $S_\infty$ enters
`sat_fun` (post `:385`), the initial reduced saturation (post `:487`), $\theta_{conv}$ (post `:524-525`)
and the reconstructed profile (post `:561`). By algebra on these lines, in physical time
$t = \theta/\theta_{conv}$ (post `:548`) the gas-pressure-gradient drive does not depend on $\bar p_b$, but the
capillary term scales with $\bar p_b$. Before the fix, capillary suction was therefore
suppressed by about $10^{6}$ (static derivation; not executed). Drying uses `s_inf` only in
the clipped reduced saturation for gas relative permeability (`Drying_Model.py` post `:360-362`).

## Compact trace

Illustrative made-up asymmetric cake. Grid $x = [40, 90, 160]$ µm, $n = [1, 3, 2]$ #/m³/µm,
$\varepsilon = 0.4$, $\sigma = 0.072$ N/m, $\rho_l = 1000$ kg/m³, $h = 0.015$ m, $\Delta P = 5\times10^{4}$ Pa, $g = 9.8$ m/s².
Pure Python arithmetic reproducing the formulas above, no PharmaPy import:

```text
midpoints x̄ = [65, 125] µm ;  μ0 = trapz = 275 #/m³
w = [0.07437, 0.92563]                         (identical pre and post)
Ca  pre  = [3.488e10, 1.290e11]   →  S∞,i = [0.15500003, 0.15500002]
Ca  post = [0.03488,  0.12898]    →  S∞,i = [0.17988,    0.16811]
S∞  pre  = 0.1550000   post = 0.1689836          (+9.0 % relative)
p̄_b pre  = 0.0055325 "Pa"   post = 5532.55 Pa    (×1.000000e6 exactly)
θ_conv ratio post/pre = 1e6 · 0.8450000/0.8310164 = 1.0168e6
initial reduced saturation, S0 = 0.8: pre 0.76331 → post 0.75933
```

Size sensitivity: before the fix even a 1 µm crystal (read as "1 m") gives $\mathrm{Ca} \approx 8.3\times10^{6}$
and $S_\infty \approx 0.155002$, so $S_\infty$ stays at the floor. After the fix, the same parameters cap
$S_{\infty,i}$ at 1 for $\bar x \lesssim 1.78$ µm ($\mathrm{Ca}_{crit} = ((1/0.155 - 1)/0.031)^{-1/0.49} \approx 2.62\times10^{-5}$).
A cake whose volume lies entirely below that size reaches $S_\infty = 1$ and now raises
`ValueError` (post `:236-246`) where it previously ran.

## Risks and reviewer checklist

**Category.** Primary: **units/dimensional**. A µm-valued grid entered SI correlations
($\mathrm{Ca} \propto x^2$, $p_b \propto 1/x$) without the `1e-6` factor, in two units (SLS pre `:294`,
Drying pre `:749`). It is not a basis mismatch in the number/volume sense: the
volume-weighting and number-averaging bases are unchanged and self-consistent. Hunk 4
is a secondary, latent indexing/pairing issue on a path the in-repo callers do not reach.

**Is the fix exact?** For the unit error, yes. `diam_i` and `x_csd` are now exact SI
diameters (post SLS `:438`, Drying `:757`), so $\mathrm{Ca}$ and $p_b$ satisfy the relations above
exactly. The averaging scheme (midpoint volume weights; trapezoid number average) is
untouched. Bundled behaviour changes:
- Guard (hunks 6, 9, 14): new `ValueError` when $S_\infty \ge 1$ or non-finite. Before the fix,
  Deliquoring would divide by $1 - S_\infty = 0$ (pre `:332, 370`). Drying would clip the reduced
  saturation and run with $k_{ra} = 1$ (pre `Drying_Model.py:355-357`), or NaN if $S = 1$.
  Under the pre-fix units $S_\infty = 1$ was practically unreachable, so in practice the guard
  only fires on post-fix micron-scale cakes.
- Clip (hunk 5): $S_{\infty,i} \in [0.155, 1]$ already (pre `:122-123`) and $\sum_i w_i = 1$, so the
  clip can only remove round-off above 1. That round-off then trips the guard; it does
  not change values otherwise. NaN passes through the clip and is caught by the guard.
- Reduction (hunk 4): with non-float props, pre `vol_frac * s_inf` broadcast $(m,)$
  against $(m, p)$ on the trailing axis. It raised unless $p \in \{1, m\}$; for $p = 1$ it
  returned $\sum_i S_{\infty,i}$ (not a weighted mean), and for $p = m$ it paired weights with the
  property axis. Post returns a per-property-node vector (post `:201`). Both callers pass
  `np.float64` means (SLS post `:447,451`; Drying post `:763`), which are `float`
  instances (checked: `isinstance(np.float64(1.0), float)` is `True`), so they stay on the
  1-D branch.
- No default, coefficient (4.6, 0.155, 0.031, −0.49, `kv = 0.524`) or $\Delta P$ choice changed.

**Conventions.** `x_distrib` [µm], shape $(N,)$ (`Phases.py:993-995`). Bins use $N-1$
midpoints (SLS post `:173-175`). `distrib` is documented as [#/µm] in `Phases.py:997-1001`
but commented [#/m³/µm] in the patch; the difference cancels in both $w_i$ and $\bar p_b/\mu_0$.
Moments of order $n$ are converted to $\mathrm{m}^n$ (`Phases.py:1291-1292`). Deliquoring passes the
applied $\Delta P$ to `get_sat_inf`, while Drying passes $\Delta P$ net of filter-medium loss
(Drying post `:749`); unchanged by the fix. Liquid props are node means (SLS post `:446-451`).

**Open questions** (not verifiable statically from the allowed inputs):
- Whether Destro et al. (2021) Eq. 16 averages $p_b$ by number (as coded) and Eq. 18 $S_\infty$
  by volume; only the post docstring (`SLS:161-166`) and code comment (`:461-462`) assert this.
- Whether any caller sets `Solid_1.moments` directly (`Phases.py:1063`) so that $\mu_0$ is
  not $\int n\,dx_{\mu m}$, which would bias $\bar p_b$.
- Whether `Cake` construction (`MixedPhases.py:159-187`) can hand `DeliquoringStep` a
  `distrib` that is not on the `x_distrib` grid.
- Whether halting at $S_\infty = 1$ (rather than, for example, treating the cake as non-drainable)
  is the intended modelling choice for micronized cakes.

**Evidence** (snapshot files read): `issue-74.md`; `i74.diff`; pre/post
`PharmaPy/SolidLiquidSep.py`, `PharmaPy/Drying_Model.py`; pre `PharmaPy/Phases.py`,
`PharmaPy/Commons.py:673-679`, `PharmaPy/MixedPhases.py` (grep); post `REFERENCES.md`
(grep); post `tests/test_deliquoring_particle_size_units.py:1-165`;
`diff` of `tests/test_drying_gas_balance.py`. Arithmetic: `python3 -I` with typed numbers.
