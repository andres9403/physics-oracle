# Issue #52 brief: `kv` and moment 3 in `Slurry` / `Cake` volumes

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` |
| Repository | PharmaPy, read from a snapshot directory (`pre/`) |
| Checkout HEAD | Snapshot of `bcb8f2314d` (before any fix), no git history; paths below are relative to the snapshot root |
| Base / Merge-base / Head SHAs | `bcb8f2314d` / n/a / n/a (no PR) |
| Baseline anchor | None. No `repo-baseline.md` used (blinded run; `.review-local` not allowed) |
| Issue / PR links | Issue #52 (local issue text only); no PR |
| Execution | not run (blinded-experiment rule); static reading + pure-arithmetic check used |
| CI on head | n/a |
| Verdict | The code matches the issue: two sites turn $\mu_3$ into a physical volume without $k_v$, while sibling methods on the same objects multiply by $k_v$ |

## Plain-language intuition

PharmaPy describes a crystal population by its size distribution and moments. The third moment $\mu_3=\sum N L^3$ is in m³ but is **not** a volume. A crystal of characteristic size $L$ has volume $k_v L^3$, where $k_v$ is the volumetric shape factor ($\pi/6\approx 0.524$ for spheres, 1 for cubes with $L$ as the edge). So the solids' volume is $k_v\mu_3$. `SolidPhase` takes `kv` as a user argument, with default 1 (`PharmaPy/Phases.py:848-849, 874, 877`).

Issue #52 reports that two places treat $\mu_3$ alone as the solid volume. (1) When a `Slurry` is built from moments, the liquid volume is the slurry volume minus $\mu_3 V$. (2) A filter `Cake` gets its bulk volume as $\mu_3/(1-\varepsilon)$. With $k_v=1$ both results are identical to the $k_v$-weighted form. For any other $k_v$, the liquid volume and mass in the slurry change, and so do the cake volume and cake height. Deliquoring, displacement washing and drying use that height. Other methods in the same file already use $k_v\mu_3$, so one object can hold two different solid volumes.

## Mathematical and code delta

No repo baseline card exists for this run, so the relevant relations are written out here. Textbook relations (population balance and packed bed), with $n(L)$ in #/m³/m (per volume) or #/m (total):

$$
\mu_n=\int n(L)\,L^n\,dL,\qquad V_s=k_v\,\mu_3\,V\ \ (\mu_3\ \text{per volume, m}^3/\text{m}^3)\quad\text{or}\quad V_s=k_v\,\mu_3\ \ (\mu_3\ \text{total, m}^3)
$$

$$
\phi_s=\frac{V_s}{V}=k_v\mu_3,\qquad V_{liq}=V\,(1-k_v\mu_3),\qquad V_{cake}=\frac{V_s}{1-\varepsilon},\qquad H_{cake}=\frac{V_{cake}}{A}
$$

| Site (`path:line`) | What the snapshot computes | $k_v$ present? |
| --- | --- | --- |
| `Slurry.Phases`, moments branch, `PharmaPy/MixedPhases.py:114-120` | `vol_liq = self.vol * (1 - self.moments[3])` (`:118`); `Solid_1.updatePhase(moments=self.moments * self.vol)` (`:119`); `Liquid_1.updatePhase(vol=vol_liq)` (`:120`) | No (issue site 1) |
| `Cake.Phases`, `PharmaPy/MixedPhases.py:568-569` | `porosity = Solid_1.getPorosity()`; `cake_vol = Solid_1.moments[3] / (1 - porosity)` | No (issue site 2; the issue says `:566-568`, the snapshot has `:569`) |
| `Slurry.getSolidsConcentr`, `PharmaPy/MixedPhases.py:252-257` | `vol_frac = mom_three * Solid_1.kv`, comment says $\mu_3$ is `m**3/m**3` | Yes |
| `Slurry.getFractions`, `PharmaPy/MixedPhases.py:268-277` | `vol_solid = mom_three * kv`; returns $[1-k_v\mu_3,\ k_v\mu_3]$ | Yes |
| `Slurry.getTotalVol`, `PharmaPy/MixedPhases.py:289-293` | `epsilon = 1 - kv * Solid_1.moments[3]`; `V = vol_liq / epsilon` | Yes |
| `SolidPhase.__init__`, `PharmaPy/Phases.py:929-932` | if `mass == 0`: `vol = moments[3] * kv`; `mass = vol * dens` | Yes |
| `getPropsPhaseMix`, `PharmaPy/Phases.py:62-64` | `vfrac_solid = mom_meters[-1] * phase.kv` (after a µm→m conversion) | Yes |
| MSMPR result update, `PharmaPy/Crystallizers.py:2212, 2223` | `vol_liq = (1 - kv * mu_n[3]) * vol_slurry`, then `Slurry(moments=mu_n, vol=vol_slurry)` | Yes at `:2212`; the new `Slurry` then runs `:118` |
| `SolidPhase.updatePhase(distrib=...)`, `PharmaPy/Phases.py:967-973` | `vol = moments[3]`; `mass = moments[3] * density` | No (sibling the issue does not cite) |

**Units and basis on the path**

| Quantity | Units / basis | Evidence |
| --- | --- | --- |
| `Slurry.vol` | m³ of slurry | docstring `MixedPhases.py:57-58` |
| `Slurry.moments` (moments branch) | Used as **per slurry volume**: $\mu_3$ dimensionless (m³/m³), since `:118` subtracts it from 1 and `:119` multiplies by `vol` to get totals | `MixedPhases.py:118-119`, `:253` comment |
| `getMoments` output | m$^n$: integrates over the µm grid, then multiplies by $(10^{-6})^n$ | `Phases.py:1070-1071` |
| Moment docstrings | say "moments in um**n" | `MixedPhases.py:59-61`, `Phases.py:828-830` (they conflict with the line above) |
| MSMPR `mu_n` passed to `Slurry` | m$^n$, per volume in the MSMPR branch | `Crystallizers.py:554-555, 2212, 2223` |
| `Solid_1.moments[3]` in `Cake` | m³ in total if the solid's `distrib` is a total count (#/µm) | `SolidLiquidSep.py:906` (filter passes its solid's `distrib`); see open questions |
| `LiquidPhase.updatePhase(vol=v)` | sets `vol = v` and `mass` $=v\,\rho_{liq}$ (kg/m³), and `moles` from `mw` in g/mol | `Phases.py:231-234, 337-338` |
| `porosity` | [-], Yu–Zou packing model, with a **hard-coded** `kv = 0.524` | `Phases.py:1090-1156`, `:1110` |
| `Cake.alpha` | specific cake resistance, also hard-coded `kv = 0.524` | `MixedPhases.py:574-601`, `:580` |
| `cake_height` | m: `cake_vol / area_cross`, with `area_cross` $=\pi d^2/4$ | `SolidLiquidSep.py:167, 199`; `:1161`; `Drying_Model.py:116` |

**Conventions a checker needs**

- Phase naming: `classify_phases` sets `Liquid_1`, `Solid_1`, ... from class names in list order (`Phases.py:16-39`). `getFractions` returns `[liquid, solid]` in that order (`MixedPhases.py:277`).
- `Slurry.Phases` has three branches (`:114`, `:121`, `:141`). The $k_v$ omission is only in the `moments is not None` branch. It raises `ValueError` if `vol == 0` (`:115-116`).
- In-place effects: `:119` replaces `Solid_1.moments` with **total** moments (`moments·vol`). `updatePhase(moments=...)` changes only `moments`; it does not update `Solid_1.vol` or `Solid_1.mass` (`Phases.py:979-980`). `:120` overwrites the liquid's `vol`, `mass` and `moles`.
- `self.moments` stays per volume. `getFractions()` with no arguments reads `self.moments[3]` (`MixedPhases.py:270`) and applies $k_v$. So `energy_balance`, which goes through `getEnthalpy` to `getFractions` (`:188, :306, :314`), uses $k_v\mu_3$ right after `:118` used $\mu_3$.
- `Cake.Phases` calls `getPorosity()` with its default `diam_filter=1` (`MixedPhases.py:568`; `Phases.py:1090`). Washing recomputes $\varepsilon$ with `diam_filter=self.diam_unit` (`SolidLiquidSep.py:1150, 1156`), but still uses `cake_vol` from `:569`.
- Three shape factors are in play: the user's `Solid_1.kv` (default 1) and the fixed `0.524` at `Phases.py:1110` and `MixedPhases.py:580`.
- Scalars: in the moments branch `vol` is a scalar and `moments` is a 1-D array (indexed `[3]`). `getSolidsConcentr` also takes 2-D `(n_t, n_mom)` arrays (`:252-255`).

**Downstream consumers of `cake_vol` / `cake_height`** (all scale with $1/k_v$ relative to a $k_v$-weighted volume):

- `DeliquoringStep`: `cake_height = cake_vol / area_cross` (`SolidLiquidSep.py:199`). Used in `get_sat_inf` (`:308`), the medium pressure split (`:323-324`), the axial grid `z_dim` (`:340`), and the time scale $\theta=k\,p_{th}/(\mu H^2\varepsilon(1-s_\infty))$ (`:370-371`).
- `DisplacementWashing`: `cake_height` (`:1161`) sets the liquid velocity $v=\Delta P/(\mu(\alpha\rho_s H(1-\varepsilon)+R_m))$ (`:1162-1163`), the grid (`:1166`) and `time_total` $=$ `wash_ratio` $\cdot H/v$ (`:1185`).
- `Drying`: `cake_height` (`Drying_Model.py:116`) sets the z grid (`:119`), the flow terms (`:712`) and `dPg_dz` $=\Delta P/H$ (`:718`).

## Compact trace

This is a made-up asymmetric case worked by hand, not a repository fixture. Only the arithmetic was checked in plain `python3`.

Slurry, moments branch (`MixedPhases.py:118` vs `getFractions` `:276`), with $V=2.0$ m³, $\mu_3=0.15$ m³/m³ (per volume), $k_v=0.4$, $\rho_{liq}=800$ kg/m³:

$$
\phi_s=k_v\mu_3=0.06,\qquad V_{liq}^{code}=2.0(1-0.15)=1.700\ \text{m}^3\ (1360\ \text{kg}),\qquad V_{liq}^{k_v}=2.0(1-0.06)=1.880\ \text{m}^3\ (1504\ \text{kg})
$$

The relative difference is $-9.57\%$. Closure fails: $V_{liq}^{code}+k_v\mu_3V=1.70+0.12=1.82\ \text{m}^3\neq V=2.0\ \text{m}^3$.

Cake (`MixedPhases.py:569` → `SolidLiquidSep.py:199`), with total $\mu_3=3.0\times10^{-4}$ m³, $k_v=0.4$, $\varepsilon=0.45$, `diam_unit` $=0.1$ m so $A=7.854\times10^{-3}$ m²:

$$
V_{cake}^{code}=\frac{3.0\times10^{-4}}{0.55}=5.455\times10^{-4}\ \text{m}^3\ (H=0.0694\ \text{m}),\qquad V_{cake}^{k_v}=\frac{0.4\cdot3.0\times10^{-4}}{0.55}=2.182\times10^{-4}\ \text{m}^3\ (H=0.0278\ \text{m})
$$

The code-to-$k_v$-weighted ratio is $1/k_v=2.5$. The $H^2$ in $\theta$ (`:371`) changes by $(1/k_v)^2=6.25$.

With $k_v=1$ (the `SolidPhase` default) every difference above is exactly zero. The discrepancy only appears when a user sets `kv`. For spheres ($k_v=0.524$), the cake volume and height from `:569` are about 1.91 times the $k_v$-weighted values.

## Risks and reviewer checklist

- Exposure is limited to $k_v\neq1$ and to the `Slurry` moments branch or any `Cake`. The distribution branches of `Slurry` (`:121-185`) compute fractions through `getFractions`, which applies $k_v$.
- Sibling not cited by the issue: `SolidPhase.updatePhase(distrib=...)` sets `vol = moments[3]` with no $k_v$ (`Phases.py:972-973`). On the filter path a following `mass=` argument overwrites `vol` with $m/\rho$ (`Phases.py:975-977`; `SolidLiquidSep.py:906`).
- `SlurryStream.Phases` (`MixedPhases.py:399-418`) has no copy of `:118`; it goes through `getFractions`.
- Reachability caveat: `DeliquoringStep` builds `Cake(self.num_nodes)` (`SolidLiquidSep.py:188`), which passes an int as `z_external`, while `Cake.__init__` calls `len(self.z_external)` (`MixedPhases.py:552`). Static reading suggests the list/tuple input route may fail before it reaches `:569`. The `Cake`-object route (`:190-192`) is not affected.

Open questions (static reading cannot settle these):

- [ ] Basis of user-supplied `Slurry(moments=...)`: the docstrings say µm$^n$, but `:118` and the MSMPR producer (`Crystallizers.py:554-555`) treat it as m$^n$ per m³.
- [ ] Is `Cake.Solid_1.moments[3]` always a **total** m³? That depends on how each upstream unit scales `distrib` (filter: `SolidLiquidSep.py:906`; deliquoring/washing outlets: `:466-472`, `:1270-1271`).
- [ ] Should the hard-coded `kv = 0.524` in `getPorosity` and `get_alpha` be read as the same shape factor as `Solid_1.kv`? The code never ties them together.
- [ ] The moments branch never updates `Solid_1.mass` or `Solid_1.vol` (`Phases.py:979-980`), but `energy_balance` weights the phases by `.mass` (`MixedPhases.py:36, 188`). Whether that solid mass agrees with $k_v\mu_3V\rho_s$ depends on how the `SolidPhase` was constructed (`Phases.py:929-934`).

**Evidence** (snapshot `bcb8f2314d`, static only)

- Read: `issue-52.md`; `pre/PharmaPy/MixedPhases.py` (whole file); `pre/PharmaPy/Phases.py:16-83, 215-345, 810-1160`; `pre/PharmaPy/SolidLiquidSep.py:150-260, 290-375, 455-475, 870-915, 1030-1080, 1150-1170`; `pre/PharmaPy/Drying_Model.py:90-135`; `pre/PharmaPy/Crystallizers.py:545-562, 1565-1590, 2195-2240`; plus `grep` hits for `kv`, `cake_vol`, `moments=`.
- Arithmetic: `python3 -c` with the numbers in the trace above (no PharmaPy import).
