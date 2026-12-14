# Issue #74 brief: `DeliquoringStep` crystal-size units (µm used where m expected)

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` |
| Repository | PharmaPy (snapshot directory `pre/`, no git history) |
| Checkout HEAD | unused; snapshot of commit `8f56afce74` (pre-fix) |
| Base / Merge-base / Head SHAs | `8f56afce74` / n.a. / n.a. (no PR) |
| Baseline anchor | none: `repo-baseline.md` not used (blinded run) |
| Issue / PR links | Issue #74 (local copy `issue-74.md`); no PR |
| Execution | not run (rules forbid running PharmaPy); static reading + pure-arithmetic check |
| CI on head | n.a. |
| Verdict | Code matches the issue's description: `diam_i` is the µm grid, unconverted, inside the capillary number and the threshold pressure |

Line numbers below refer to the snapshot. The issue's line numbers are one higher than the snapshot's for `SolidLiquidSep.py` (issue 295 → snapshot 294, 314 → 313, 110-111 → 109-110, 261 → 260, 333 → 332, 370-371 → 369-370). The issue's `MixedPhases.py:576` (Cake alpha) is at 689 here.

## Plain-language intuition

After filtration, a wet cake of crystals sits on a filter. Gas is pushed through it at an
applied pressure difference $\Delta P$, and liquid drains out until the cake approaches an irreducible
(residual) saturation $S_\infty$. Two cake properties control this. The **threshold (entry) pressure**
$p_b$ is the capillary suction the gas must overcome to enter the pores, roughly surface
tension divided by pore size. The **capillary number** compares the driving pressure gradient
with the capillary forces and sets how much liquid stays behind. Both depend on the crystal
size $d$: $p_b \propto 1/d$ and $N_{cap} \propto d^2$.

PharmaPy stores crystal sizes in micrometres. The issue reports that `DeliquoringStep.solve_unit`
feeds the raw µm numbers into formulas written in SI. Physically that is like treating a
100 µm crystal as a 100 m boulder: entry pressure drops by $10^6$ and the capillary number grows by $10^{12}$.
The consequences are the reduced-saturation mapping, the liquid-pressure profile in the PDE, and the
conversion between dimensionless and physical time.

## Mathematical and code delta

No `repo-baseline.md` was used. Physics as implemented (Wakeman-type deliquoring model; docstring
says "Based on Wakeman", `PharmaPy/SolidLiquidSep.py:252`):

$$
\begin{aligned}
S_R &= \frac{S - S_\infty}{1 - S_\infty} && [-]\\
N_{cap} &= \frac{\varepsilon^3 d^2 (\rho_l g L + \Delta P)}{(1-\varepsilon)^2 L \sigma} && [-]\ (d \text{ in m})\\
S_\infty(d) &= 0.155\left(1 + 0.031\, N_{cap}^{-0.49}\right),\ \text{capped at } 1 && [-]\\
p_b(d) &= \frac{4.6 (1-\varepsilon)\sigma}{\varepsilon d} && [\text{Pa}]\ (d \text{ in m})\\
p_c &= p_b S_R^{-1/\lambda},\quad \lambda = 5,\quad p_{liq} = p_{gas} - p_c && [\text{Pa}]\\
k_{rl} &= S_R^{3.4} = S_R^{(2+3\lambda)/\lambda}\ \text{(Brooks–Corey, } \lambda=5) && [-]\\
k &= \frac{1}{\alpha \rho_s (1-\varepsilon)},\quad \alpha \text{ Carman–Kozeny } [\text{m/kg}] && [\text{m}^2]\\
\theta &= t\,\frac{k\, p_b}{\mu L^2 \varepsilon (1 - S_\infty)} && [-]
\end{aligned}
$$

Dimensional check: $N_{cap} \to \text{m}^2 \cdot (\text{Pa/m}) / (\text{N/m}) = 1$; $p_b \to (\text{N/m})/\text{m} = \text{Pa}$.

Path, with units at each step (`SolidLiquidSep.py` unless noted):

| Quantity | Code (`file:line`) | Units / basis as stored |
| --- | --- | --- |
| `diam_i = self.Solid_1.x_distrib# * 1e-6  # um` | `:294` | µm (`Phases.py:993-995` docstring); the `* 1e-6` sits after `#`, so it is a comment |
| `csd = self.Solid_1.distrib #* 1e6` | `:293` | number density per µm, `#/um` (`Phases.py:996-1002`) |
| `mom_zero = moments[0]` | `:295` | count [-]; `getMoments` scales order n by `(1e-6)**n` (`Phases.py:1291-1292`), so moments are SI `m**n` |
| `epsilon = getPorosity()` | `:299` | [-]; converts µm → m internally (`Phases.py:1322`) |
| `rho_liq`, `visc_liq`, `surf_tens` | `:301-306` | node means; kg/m³ mass basis (`ThermoModule.py:328-350`), Pa·s (`ThermoModule.py:378`), N/m (`doc/online_docs/examples/PharmaPy_guide.rst:48`) |
| `cake_height = cake_vol / area_cross` | `:198`, `MixedPhases.py:648-649` | m; `cake_vol = kv · moments[3] / (1 − ε)` |
| `alpha = CakePhase.alpha` | `:296`, `MixedPhases.py:650, 654-714` | m/kg; converts µm → m (`MixedPhases.py:688-689`) |
| `get_sat_inf(diam_i, csd, deltaP, ...)` | `:307-308` → `:98-130` | receives µm grid |
| `N_cap` | `:109-110` | uses `x_vec**2` with `x_vec` = µm bin midpoints (`:104, :107`): numerically 10¹² × SI value |
| `s_inf` per bin, cap, volume-weighted | `:122-123`, `:117, :126-128` | [-]; weights `node_CSD·Δx·kv·x³` normalized, so the µm scale and `kv = 0.524` cancel in the weights |
| `p_thresh` local | `:313` | `4.6(1−ε)σ/ε/diam_i`: numerically 10⁻⁶ × SI value (Pa) |
| `p_thresh` mean | `:314` | `trapezoidal_rule(diam_i, p·csd)/mom_zero` (`Commons.py:673-679`): number-weighted mean; the integral over a µm grid with `#/um` density divided by a count is unit-consistent |
| `k_perm` | `:319` | m² |
| `p_gas` | `:322-327` | Pa absolute; `num_nodes+1` face values, linear from `p_atm + ΔP − ΔP_media` (z = 0) to `p_atm` |
| `sat_red_init` | `:331-332` | uses `s_inf`; uniform, from `CakePhase.saturation[0]` only |
| `p_liq` (reduced) | `:259-260` | `(p_gas − p_thresh·S_R^(−1/5)) / p_thresh` = `p_gas/p_thresh − S_R^(−0.2)` |
| `theta_conv` | `:369-370` | 1/s, `∝ p_thresh / (1 − s_inf)` |
| `t_final`, output time | `:372`, `:393` | `runtime` in s × `theta_conv`; `time = theta / theta_conv` |

Conventions a checker needs:

- **Shapes.** `diam_i`, `csd` are `(N_x,)` on the grid; `get_sat_inf` works on `N_x − 1` bin midpoints (`:103-107`).
  `p_thresh` at `:313` is evaluated on grid points, not midpoints. The argument `mu_zero` and the local `frac_vol_cry` are unused (`:98, :118`).
- **Branch in `get_sat_inf`.** `isinstance(surf_tens, float) or isinstance(rho_liq, float)` (`:108`) picks the scalar formula.
  Here both are `np.mean(...)` results (`:302, :306`), i.e. `numpy.float64`, a subclass of Python `float`, so the scalar branch runs.
  The `np.outer` branch (`:112-115`) is not reached from this caller.
- **Weighting differs by quantity.** `s_inf` and `alpha` are volume-weighted over bins; `p_thresh` is number-weighted on the grid (`:314`).
- **State vector.** Node-major and interleaved: `[S_R, c*_1..c*_ns]` per node (`:360`, reshape at `:239-241`).
  Solver time is dimensionless `θ`. If `t_final < eps` it is reset to 1 (`:377-378`).
- **Discretization details on the same path.** `dpliq_dz = np.diff(p_liq)` has no `/Δz` (`:262`); the divergence is divided by `delta_z` at `:284`.
  `S_R < 0` is clipped to `eps` (`:257`). Lines 277-288 are the subject of separate issue #29.
- **In-place effects.** `getSurfTensionPure` writes `0` into `self.surf_tension` where it is NaN (`Phases.py:541-542`).
  `solve_unit` sets `sat_inf`, `p_thresh`, `p_gas`, `theta_conv`, `rho_j`, `conc_mean_init` on `self`. `Solid_1` arrays are not modified: `x_vec` is rebound at `:107`, not written.
- **Construction.** The `Phases` setter accepts a `Cake` (`:189-191`) or a list. For a list it calls `Cake(self.num_nodes)` (`:187`), but `Cake.__init__`'s first parameter is `z_external` (`MixedPhases.py:588`). The issue's trigger passes a `Cake`.
- **Sibling sizes.** In `SolidPhase`, the default `kv` is 1 (`Phases.py:1038, 1041`, used for `cake_vol`); `get_sat_inf` and `get_alpha` hard-code 0.524 (`:101`, `:77`).

## Compact trace

This is a made-up asymmetric case, checked with plain `python3` (no PharmaPy). Inputs: `x_distrib = [40, 90, 200]` µm,
`distrib = [1, 3, 2]` #/µm, $\varepsilon = 0.4$, $\sigma = 0.025$ N/m, $\rho_l = 850$ kg/m³, $L = 0.02$ m, $\Delta P = 5\times10^4$ Pa,
so $\rho_l g L = 166.6$ Pa. $\mu_0 = 50\cdot\frac{1+3}{2} + 110\cdot\frac{3+2}{2} = 375$ (`mom_zero`).

| Step | As coded (µm numbers) | Same formula with d in m | Ratio |
| --- | --- | --- | --- |
| bin midpoints | 65, 145 | 6.5×10⁻⁵, 1.45×10⁻⁴ m | 10⁻⁶ |
| volume fractions | 0.0317, 0.9683 | 0.0317, 0.9683 | 1 (scale cancels) |
| $N_{cap}$ per bin | $7.54\times10^{10}$, $3.75\times10^{11}$ | 0.0754, 0.375 | $10^{12}$ |
| `s_inf` per bin | 0.1550000, 0.1550000 | 0.1721, 0.1628 | n/a |
| `s_inf` weighted | 0.155000 | 0.163064 | $1-S_\infty$: 0.8450 vs 0.8369 |
| `p_thresh` at grid pts | 0.00431, 0.00192, 0.00086 Pa | 4312, 1917, 862.5 Pa | 10⁻⁶ |
| `p_thresh` mean (`:314`) | 0.001767 Pa | 1767 Pa | $10^{-6}$ exactly ($p_b \propto 1/d$) |
| `p_gas/p_thresh` at 151325 Pa | 8.56×10⁷ | 85.6 | 10⁶ |
| `theta_conv` ratio | n/a | n/a | $0.9905\times10^{-6}$ |

Reading: the `p_thresh` error is a clean factor of $10^{-6}$. In the reduced liquid pressure (`:260`), the
gas-pressure term grows $10^6\times$ relative to the unit-free capillary term $S_R^{-0.2}$. For these sizes the `s_inf`
shift is modest (0.155 vs 0.163) because the SI $N_{cap}$ is already $O(0.1)$. It grows for finer crystals:
with $d = 10$ µm the SI value gives $S_\infty \approx 0.262$, while the µm-as-number value gives `0.155000`. So "collapses to the 0.155 floor" is accurate
for the coded value, but the size of the `s_inf` error depends on the true SI $N_{cap}$.

## Risks and reviewer checklist

Following this run's rules, the checklist has open questions in place of proposed tests.

- **Downstream exposure.** `s_inf` enters `sat_red_init` (`:332`), `sat_fun` (`:269`), `theta_conv` (`:370`), and output saturations (`:406, :438-439`).
  `p_thresh` enters `p_liq` (`:260`) and `theta_conv` (`:369`). The physical `time` (`:393`) inherits both.
- **Sibling caller.** `Drying_Model.py:749-755` passes `self.Solid_1.x_distrib` to `get_sat_inf` with the comment `# [m]`.
  `x_distrib` is documented in µm (`Phases.py:995`). The issue points to `Drying_Model.py:548`, but in this snapshot that line is unrelated (input-reading code).
- **Correct conversions elsewhere.** `getPorosity` (`Phases.py:1322`), `get_alpha` (`:75`), `Cake.get_alpha` (`MixedPhases.py:689`), and `getMoments` (`Phases.py:1291`) all convert µm → m.

Open questions (not resolvable statically):

- If `SolidPhase` is built from user-given `moments` (`Phases.py:1061-1066`), the code does not ensure that `moments[0]` equals `∫csd dx` over the µm grid.
  The `:314` mean is a number-weighted average only if it does.
- `get_sat_inf` and `p_thresh` use different crystal-size statistics: a volume-weighted bin average for `s_inf`, a number-weighted grid average for `p_b`.
  Static reading cannot tell whether this split is intended.
- Whether `ΔP` may be an array (the `np.outer` branch suggests vector use) is not established for this caller.
  With a vector, `vol_frac * s_inf` at `:128` would only broadcast if its length equals `N_x − 1`.
- Static reading cannot settle whether `np.diff(p_liq)` without `/Δz` (`:262`) is an intended scaling. It is outside #74, but it shares the `p_liq` path.
- Constants 4.6, 0.155, 0.031, −0.49, λ = 5, and 3.4 are taken from the code. Their literature source is not cited in the file beyond "Wakeman".

Evidence (files read, all under snapshot `pre/`): `PharmaPy/SolidLiquidSep.py:1-460`,
`PharmaPy/Phases.py` (394-420, 515-557, 968-1135, 1260-1400), `PharmaPy/MixedPhases.py:540-760`,
`PharmaPy/Commons.py:673-679`, `PharmaPy/ThermoModule.py` (20-60, 328-416), `PharmaPy/Drying_Model.py` (535-560, 735-775),
grep hits in `doc/online_docs/examples/PharmaPy_guide.rst:48` and `tests/Flowsheet/data/compound_database.json`.
Commands: `python3 -I` arithmetic script (numbers above); `baseline_helper.py validate`.
