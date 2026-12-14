# Issue #269 brief: shape factor in number-to-volume distribution fractions

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` (issue text + pre-fix code snapshot; no PR, no diff) |
| Repository | PharmaPy (`PharmaPy-org/PharmaPy`, per the issue's source link) |
| Checkout HEAD | Not used; static snapshot of commit `4c3c888195` (no git history) |
| Base / Merge-base / Head SHAs | Snapshot `4c3c888195` only. Issue cites `c11abed8…` (master) and `f7a99c8d…` (PR #263); not inspected |
| Baseline anchor | None. No `repo-baseline.md` exists and none was created (blinded run) |
| Issue / PR links | Issue #269; mentions #263, #162, #165, #64 |
| Execution | not run (blinded rules); static reading + pure-arithmetic check |
| CI on head | Not applicable |
| Verdict | Snapshot matches the issue: the number→volume branch puts $k_v$ in the numerator but divides by the shape-free trapezoidal third moment $\mu_3$, so the fractions sum to $k_v R_q$ instead of 1 |

## Plain-language intuition

A crystallizer simulation tracks how many crystals sit in each size bin (a number density). Engineers often want the *volume* view instead: what share of the total solid volume each size bin holds. That share is what `vol_distrib` reports and what the volume-based CSD plots draw. A crystal of size $L$ has volume $k_v L^3$, where $k_v$ is a shape factor (1 for a cube, $\pi/6$ for a sphere).

The bin volume and the total volume both scale with the same $k_v$, so a volume *share* should not depend on $k_v$. The issue reports that the shares do depend on it: in the code, $k_v$ multiplies each bin's volume but the total it divides by is the bare third moment without $k_v$. In the issue's own fixture, two equal-volume bins come out as $0.1/0.1$ at $k_v=0.2$ and $0.5/0.5$ at $k_v=1$. The issue says the effect is on reported distributions and plots. It found no corruption of solver trajectories. A second, separate effect also changes the sum: the bin sum and the moment integral use different quadratures. The issue keeps that effect distinct.

## Mathematical and code delta

No repo baseline is available, so the relevant relations are stated here. Size $L$, grid node $x_i$ [µm]. Number density $n(L)$ is [#/µm] (total population) or [#/(m³·µm)] (MSMPR, per slurry volume).

Particle volume (Phases.py:1471), third moment as coded (Phases.py:1784-1816), solid volume (Phases.py:1402, 1559, 1666), rectangle bin volume, and the definition of a volume fraction (metadata `'m**3/m**3'`, Crystallizers.py:513-516):

$$
v_p(L)=k_v L^3,\qquad \mu_3=10^{-18}\sum_{\text{trap}} n(x_i)\,x_i^3\,\Delta x,\qquad V_s=k_v\,\mu_3,\qquad V_i=10^{-18}\,k_v\,n_i\,\Delta x_i\,x_i^3,\qquad \varphi_i=\frac{V_i}{\sum_j V_j},\ \sum_i\varphi_i=1
$$

Code, `num_distr` branch (Phases.py:1688-1692), and `vol_distr` branch (Phases.py:1697-1699; $m$ [kg], $\rho$ [kg/m³], output [#/µm]):

$$
f_i=\frac{n_i\,\Delta x_i\,x_i^3\,k_v}{\mu_3\cdot 10^{18}}\ \Rightarrow\ \sum_i f_i=k_v\,\frac{\sum_i n_i\,\Delta x_i\,x_i^3}{\sum_{\text{trap}} n\,x^3\,\Delta x}=k_v\,R_q,\qquad n_i=\frac{(m/\rho)\,w_i\cdot 10^{18}}{k_v\,x_i^3\,\Delta x_i}
$$

$R_q$ is the ratio of bin-sum quadrature ($\Delta x_i$ widths) to trapezoidal moment quadrature. $R_q=1$ on a uniform grid with zero end values. The trapezoid halves the end-node weights (Commons.py:805-811). The inverse branch divides by $k_v$, which matches $v_p=k_v L^3$. The forward branch's denominator lacks $k_v$, which is the divergence the issue reports. By contrast, `getPorosity` normalizes kv-bearing bin volumes by a kv-bearing total, and its comment says "common kv cancels exactly" (Phases.py:1893-1897).

| Item | Units / shape | Convention (`file:line`, snapshot) |
| --- | --- | --- |
| `kv` | [-], finite positive scalar, default 1 | Validated at Phases.py:1492-1495, stored at 1498. At $k_v=1$ the defect is invisible |
| `x_distrib` | [µm], `(num_sizes,)`, node values | Stored at Phases.py:1537 or 1657. Crystallizer `x_grid = Slurry.x_distrib` (Crystallizers.py:1264) |
| `dx` | [µm]; **scalar** if uniform, else array `(num_sizes,)` | `_get_grid_spacing` at Phases.py:1734-1745. Geometric case: boundaries at geometric means, ends extended by $x_1/x_0$ |
| `num_distr` | [#/µm] or [#/(m³·µm)]; `(n,)` or `(num_times, n)` | Output has the same shape. 2-D: $\mu_3$ is `(num_times, 1)`, so each row is normalized separately (Phases.py:1807-1814) |
| $\mu_3$ from `getMoments` | [m³] or [m³/m³] | Trapezoid on `x_distrib` (Phases.py:1802/1811). The $10^{-18}$ factor is applied at 1813-1814. 1-D call returns shape `(1,)` |
| zero guard | $\mu_3=0\to\varepsilon$ | Phases.py:1689. An all-zero row gives $0/\varepsilon=0$ |
| `x_distrib` arg of `convert_distribution` | optional | Used **only** in the $x_i^3$ factor (1691). $\mu_3$ (1688) and `self.dx` always use the phase's own grid |
| `mass` arg | [kg], default 0 | Used only in the `vol_distr` branch. 0 raises `ValueError` (1694-1696) |
| neither distrib given | none | `distrib_out` is unbound at 1701, so `UnboundLocalError` is raised (static reading) |
| mutation | none in `convert_distribution` | Retrieval rescales `dp['distrib']` in place first (Crystallizers.py:2394, 3303) |
| species / temperature | not on this path | The number branch uses no density, `mass_frac`, or `temp`. Density is used only in the `vol_distr` branch |

Call path: `BatchCryst.retrieve_results` (Crystallizers.py:2361, 2400-2401) and `MSMPR.retrieve_results` (3251, 3307-3308; inherited by `SemibatchCryst`, 3450) both store `convert_distribution(num_distr=dp['distrib'])` as `dp['vol_distrib']` (1D-FVM only). Consumers: `plot_csd(vol_based=True)` (1733-1737) and `plot_csd_heatmap(vol_based=True)` (1766-1767). The heatmap colorbar label stays #/(m³·µm) in both modes (1776-1781). The constructor with $m>0$ goes through the `vol_distr` branch (Phases.py:1775-1778). With $m=0$ it sets $V_s=k_v\mu_3$ (1558-1560).

## Compact trace

Issue fixture (uniform, zero-ended; $\Delta x=50$ µm; $n=[0,\,8\times10^6,\,10^6,\,0]$ #/µm at $x=[0,50,100,150]$ µm):

$$
n_i x_i^3=[0,\,10^{12},\,10^{12},\,0],\qquad \mu_3=50\,(0.5+1+0.5)\times10^{12}=10^{14}\ \mu\text{m}^3=10^{-4}\ \text{m}^3,\qquad f_i=\frac{k_v\cdot 5\times10^{13}}{10^{14}}=0.5\,k_v
$$

For $k_v=0.2,\ 0.5,\ 1.0$ this gives $f=[0,.1,.1,0]$, $[0,.25,.25,0]$, $[0,.5,.5,0]$, and $\sum f=k_v$ (matches the issue).

Made-up asymmetric case ($k_v=0.4$, uniform $\Delta x=20$ µm, zero ends, so $R_q=1$):

```text
x  = [0, 20, 40, 60, 80] µm         n = [0, 5e6, 2e6, 1e6, 0] #/µm
n·x³        = [0, 4.0e10, 1.28e11, 2.16e11, 0]
μ₃ (trap)   = 20·(4.0e10+1.28e11+2.16e11) = 7.68e12 µm³ = 7.68e-6 m³
V_s = kv·μ₃ = 3.072e-6 m³
code fᵢ     = [0, 0.04167, 0.13333, 0.22500, 0]      Σ = 0.400 = kv
φᵢ (def.)   = [0, 5/48, 16/48, 27/48, 0] = [0, 0.10417, 0.33333, 0.56250, 0]   Σ = 1
ratio fᵢ/φᵢ = 0.4 in every occupied bin (uniform scaling by kv; the shape is unchanged)
Feed fᵢ to vol_distr with m/ρ = V_s: nᵢ' = V_s·fᵢ·1e18/(kv·xᵢ³·Δx) = kv·nᵢ = 0.4·nᵢ
```

Geometric control (snapshot test fixture $x=[25,100,400,1600]$, $\Delta x=[37.5,150,600,2400]$, same $n$, $k_v=0.5$; tests/test_phase_names_and_distribution.py:33-37, 207-210):

$$
\sum_i n_i\Delta x_i x_i^3=1.2\times10^{15}+3.84\times10^{16}=3.96\times10^{16},\qquad \mu_3^{\text{trap}}=4.95\times10^{16}\ \mu\text{m}^3,\qquad R_q=0.8,\qquad \sum f=k_v R_q=0.4
$$

Here $f=[0,\,2/165,\,64/165,\,0]$, which matches the issue's ".4" and ".8".

## Risks and reviewer checklist

Scope note: this brief is explanatory only. Per the blinded-experiment rules it proposes no fixes, tests, or checks, so the checklist is replaced by conventions and open questions.

- Two separate factors set $\sum f$: the $k_v$ basis mismatch (the issue's subject) and $R_q\neq1$ from bin-sum vs trapezoid quadrature. They coincide only on uniform zero-ended grids. Nonzero end values or geometric grids change $R_q$.
- On a uniform zero-ended grid, $f_i$ is a uniform rescaling of $\varphi_i$, so the *shape* of the plotted curve is unchanged and only its magnitude scales by $k_v$. On other grids $R_q$ also enters, but it is still a single scalar per time row.
- The MSMPR per-volume basis [#/(m³·µm)] cancels in the ratio. Only $k_v$ and $R_q$ survive. The output is labelled `m**3/m**3` (Crystallizers.py:516).
- The snapshot test `test_grid_update_refreshes_conversion_widths` (tests/test_phase_names_and_distribution.py:207-260) pins the current values $[0,.25,.25,0]$ and $[0,2/165,64/165,0]$ at $k_v=0.5$ as provisional (docstring 225-237). The docstring at 116-123 cites #269 for the *quadrature* mismatch, which differs from the issue's framing of #269 as the $k_v$ defect.
- Open: is `Solid_1.x_distrib`/`dx` always equal to the crystallizer's `x_grid` at retrieval? The Slurry setter copies the grid both ways (MixedPhases.py:170-178, 200-201), but this was not traced through every flowsheet path.
- Open: a 2-D `num_distr` with one time row takes the 1-D branch of `getMoments` (Phases.py:1798). Assigning a `(1,)` result into a scalar slot depends on the NumPy version. Not executed.
- Open: the issue's line link (`Phases.py#L1643` at `f7a99c8`) does not match snapshot line 1691. Whether `4c3c888195` equals either cited revision is unverified, though the expression matches the issue's description.
- Open: which quadrature the reported "volume fraction" should use for normalization is a modelling choice the issue leaves open ("specify how conversion normalization relates to moment quadrature").

**Evidence** (snapshot `4c3c888195`, static):
- Read: `issue-269.md`; `PharmaPy/Phases.py` (95-125, 1397-1905); `PharmaPy/Commons.py` (805-811); `PharmaPy/Crystallizers.py` (495-516, 1255-1265, 1725-1790, 2361-2401, 3251-3312, class list); `PharmaPy/MixedPhases.py` (140-202); `tests/test_phase_names_and_distribution.py` (27-37, 105-135, 205-345).
- Commands: `grep`/`sed`/`awk` over the snapshot; `python3 -I` pure arithmetic for both traces; one NumPy-only shape check (`np.float64 *= array(shape (1,))` → `ndarray (1,)`).
