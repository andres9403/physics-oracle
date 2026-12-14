# Issue #51 brief: `SolidPhase.updatePhase` and the volumetric shape factor `kv`

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` |
| Repository | PharmaPy (snapshot directory `pre/`, no git metadata) |
| Checkout HEAD | unused; static read of snapshot at commit `0d5142d9a1` (pre-fix) |
| Base / Merge-base / Head SHAs | base `0d5142d9a1`; no PR, no head |
| Baseline anchor | none; `repo-baseline.md` deliberately not read or created (blinded run) |
| Issue / PR links | Issue #51 (local copy `issue-51.md`); no PR |
| Execution | not run (blinded; PharmaPy not imported); static + pure-arithmetic check used |
| CI on head | n/a |
| Verdict | Confirmed statically: the constructor scales `moments[3]` by `kv` (`PharmaPy/Phases.py:931-932`); the `distrib=` branch of `updatePhase` does not (`PharmaPy/Phases.py:972-973`). |

Line numbers in the issue (`916-919`, `947-958`) do not match this snapshot; the same statements are at `Phases.py:931-932` and `Phases.py:972-973`.

## Plain-language intuition

A crystallizer or slurry model in PharmaPy describes the solid as a crystal size distribution (CSD): how many crystals there are at each characteristic size `x`. To get the volume of solid, it sums `x³` over all crystals (the third moment, $\mu_3$). A crystal of size `x` is not a cube of side `x`, though. Its volume is $k_v x^3$, where `kv` is the volumetric shape factor ($\pi/6 \approx 0.524$ for a sphere whose size is its diameter, `1` for a cube). So the true solid volume is $k_v\mu_3$, and the solid mass is that volume times the crystal density.

When a `SolidPhase` is first built from a distribution, it applies `kv`. When an existing phase is later given a new distribution via `updatePhase(distrib=...)`, which crystallizers do at the end of a run, it stores $\mu_3$ as the volume and $\mu_3\rho$ as the mass, with no `kv`. With `kv = 1` the two agree. For any other `kv`, the stored solid volume and mass are off by a factor $1/k_v$ (about 1.9× for spheres). Downstream code then reads these attributes for solid streams and slurry or cake balances.

## Mathematical and code delta

No `repo-baseline.md` is linked: this blinded run must not create `.review-local/`. Textbook population-balance relations (number density `n(x)`, size `x`):

$$
\begin{aligned}
\mu_k &= \int n(x)\,x^k\,dx && \text{($k$-th moment)}\\
V_s &= k_v\,\mu_3 && \text{(solid volume; particle volume } k_v x^3\text{)}\\
m_s &= \rho_s V_s = \rho_s\,k_v\,\mu_3 && \text{(solid mass)}\\
k_v &= \pi/6 \ \text{(sphere, } x=\text{diameter)}, \quad k_v = 1 \ \text{(cube, } x=\text{edge)}
\end{aligned}
$$

**Path and code, at snapshot `0d5142d9a1`**

| Step | Code (`path:line`) | What it computes |
| --- | --- | --- |
| Shape factor stored | `Phases.py:874`, `Phases.py:877` | `kv=1` default; kept as `self.kv` (scalar) |
| Ctor, distribution given | `Phases.py:905-915` | `distrib` → `getDistribution` → `self.moments = getMoments(mom_num=0..num_mom-1)` |
| Ctor, moments given | `Phases.py:896-903` | `self.moments = moments` as passed (no conversion) |
| Ctor mass/volume, `mass == 0` | `Phases.py:930-932` | `vol = moments[3]*kv`; `mass = vol*rho` |
| Ctor mass/volume, `mass > 0` | `Phases.py:933-934` | `vol = mass/rho` (no moment used) |
| Ctor moles | `Phases.py:936-939` | $n = 1000\,m/\bar{M}_w$, mass in kg, `mw_av` in g/mol |
| `updatePhase(x_distrib=)` | `Phases.py:964-965` | replaces `self.x_distrib` only (`self.dx` unchanged) |
| `updatePhase(distrib=)` | `Phases.py:967-973` | `moments = getMoments()`; `vol = moments[3]`; `mass = moments[3]*rho` (no `kv`) |
| `updatePhase(mass=)` | `Phases.py:975-977` | `mass = mass`; `vol = mass/rho` (runs after, overrides the distrib branch) |
| `updatePhase(moments=)` | `Phases.py:979-980` | stores moments only; `vol`, `mass` untouched |
| Moments | `Phases.py:1041-1073` | trapezoid over `x` in µm, then times $(10^{-6})^k$, giving an $\text{m}^k$ basis |
| Trapezoid | `Commons.py:673-679` | $\sum_i \Delta x_i\,(y_i+y_{i+1})/2$ (not a bin sum) |
| Density | `Phases.py:1075-1088`, `ThermoModule.py:284-314` | $\rho = 1/\sum_i (w_i/\rho_i)$, mass basis, $\rho_i$ = `rho_solid` |

**Units and basis on the path**

| Quantity | Units / basis | Source |
| --- | --- | --- |
| `x_distrib` | µm | docstring `Phases.py:833-835`; µm→m factor `Phases.py:1070` |
| `distrib` (docstring) | #/m³/µm (per slurry volume) | `Phases.py:836-838` |
| `distrib` after `vol_perc` conversion | #/µm (absolute count) | comment `Phases.py:1002`; $(m/\rho)\,w/(k_v x^3\,\Delta x)\cdot 10^{18}$ |
| `moments[k]` from `getMoments` | $[\text{distrib}]\cdot\mu\text{m}^{k+1}\cdot 10^{-6k}$, i.e. $\#\cdot\text{m}^k$ (or $\#\cdot\text{m}^k/\text{m}^3$ if per-volume) | `Phases.py:1058-1071` |
| `moments` docstring | "um**n" | `Phases.py:828-830` (conflicts with m^k from `getMoments`) |
| $\rho$ (`getDensity`) | kg/m³ (implied: `rhoMass/mw` labeled kmol/m³) | `ThermoModule.py:288-290` |
| `mass` | kg | docstring `Phases.py:823-824`, Notes `Phases.py:859-861` |
| `vol` | m³ when `distrib` is #/µm | follows from rows above |
| `mass_frac` | mass fractions; zeros replaced by machine `eps` | `Phases.py:888-891`, `eps` at `Phases.py:13` |

**Conventions a checker needs**

- `getMoments()` with `mom_num=None` always returns orders `0..3` (`Phases.py:1048-1049`), regardless of `self.num_mom`.
- Shape: 1-D `distrib` (or `len(distrib) == 1`) gives a length-4 vector (`Phases.py:1055-1062`); 2-D `distrib` of shape `(n_t, n_bins)` gives `(n_t, 4)` (`Phases.py:1064-1068`). In `updatePhase`, `self.moments[3]` is then row 3 (a time index), not the third moment (`Phases.py:972-973`). Crystallizer callers pass a single time slice (`dp[...][-1]`); the shape of `SlurryStream.distrib` at `MixedPhases.py:518-522` was not verified.
- Argument order inside `updatePhase`: `x_distrib` → `distrib` → `mass` → `moments` (`Phases.py:964-980`). Passing `mass=` with `distrib=` overwrites `vol` and `mass` from the distrib branch.
- In-place/aliasing: `distrib` and `moments` are stored by reference (`Phases.py:968`, `Phases.py:980`); the constructor's `mass_frac[mass_frac == 0] = eps` mutates an ndarray argument in place (`Phases.py:888-889`).
- `moles` (and `SolidStream.mass_flow`, `Streams.py:235`) are set only at construction and go stale after `updatePhase` (docstring `Phases.py:863-865`).
- `SolidStream` inherits `updatePhase` unchanged (`Streams.py:225-237`).

**Callers of `updatePhase(distrib=...)`, by whether the no-`kv` values survive**

| Caller (`path:line`) | Also passes `mass=`? | Effect of no-`kv` branch |
| --- | --- | --- |
| `Crystallizers.py:2189` (MSMPR, 1D-FVM, `distrib*vol_slurry`) | no | stored `vol`, `mass` lack `kv` |
| `Crystallizers.py:2217` (MSMPR, 1D-FVM, `distrib_tilde`) | no | stored `vol`, `mass` lack `kv` |
| `MixedPhases.py:522` (`SlurryStream`, `vol*distrib`) | no | `Solid_1.vol`, `Solid_1.mass` lack `kv`; `mass_flow`/`vol_flow` set separately from `kv`-scaled fractions (`MixedPhases.py:503-506`, `523-524`) |
| `Crystallizers.py:985` (`paramest_wrapper`, user `solid_mod`) | user-dependent | depends on keys supplied |
| `Crystallizers.py:1768`, `Crystallizers.py:2238` | yes (mass from $k_v\mu_3\rho$, `1754-1757`, `2229-2231`) | overridden by `mass` branch |
| `MixedPhases.py:204`, `Containers.py:594`, `SolidLiquidSep.py:905` | yes | overridden by `mass` branch |

Sibling code that applies `kv` to `moments[3]`: `MixedPhases.py:136`, `276`, `295`, `310`, `625`; `Crystallizers.py:1754`, `2211`, `2230`; `convert_distribution` (`Phases.py:994`, `Phases.py:1001`). `getPorosity` uses a hard-coded `kv = 0.524` instead of `self.kv` (`Phases.py:1110`).

## Compact trace

Synthetic, illustrative case (not from a repository fixture). 1-D `distrib` in #/µm (as after multiplying by `vol_slurry`), $k_v = 0.3$, $\rho = 1300\ \text{kg/m}^3$:

$$
\begin{aligned}
x &= [50,\ 100,\ 150]\ \mu\text{m}, \qquad \Delta x = 50\ \mu\text{m}\\
n &= [2\times10^{6},\ 5\times10^{6},\ 10^{6}]\ \#/\mu\text{m}\\
n x^3 &= [2.5\times10^{11},\ 5.0\times10^{12},\ 3.375\times10^{12}]\ \#\cdot\mu\text{m}^2\\
\textstyle\int n x^3\,dx &\approx 50\cdot\tfrac{2.5\times10^{11}+5.0\times10^{12}}{2} + 50\cdot\tfrac{5.0\times10^{12}+3.375\times10^{12}}{2}\\
&= 1.3125\times10^{14} + 2.09375\times10^{14} = 3.40625\times10^{14}\ \mu\text{m}^3\\
\mu_3 &= 3.40625\times10^{14}\cdot10^{-18} = 3.40625\times10^{-4}\ \text{m}^3\\
\text{constructor (Phases.py:931-932):}\quad V_s &= k_v\mu_3 = 1.021875\times10^{-4}\ \text{m}^3,\quad m_s = \rho k_v \mu_3 = 0.13284\ \text{kg}\\
\text{updatePhase (Phases.py:972-973):}\quad V &= \mu_3 = 3.40625\times10^{-4}\ \text{m}^3,\quad m = \rho\mu_3 = 0.44281\ \text{kg}\\
\text{ratio} &= 1/k_v = 3.333 \quad (\text{spheres: } 1/(\pi/6) \approx 1.910)
\end{aligned}
$$

Arithmetic checked with plain `python3` (no PharmaPy import). With $k_v = 1$ (the default, `Phases.py:874`) the two forms coincide, which is why the divergence only appears for non-unit `kv`.

## Risks, conventions, and open questions

- Exposure is limited to callers that pass `distrib=` without `mass=` (MSMPR 1D-FVM, `SlurryStream`, user `modify_phase`); callers that also pass `mass=` have the branch overwritten (table above).
- Inside one object, `vol`/`mass` from `updatePhase(distrib=)` disagree with the `kv`-scaled values computed by sibling code from the same moments (e.g. `MixedPhases.py:276-279`, `Crystallizers.py:2211`).
- With 2-D `distrib`, `moments[3]` at `Phases.py:972-973` selects a row, not the third moment; crystallizer callers pass 1-D slices.
- Trapezoid moments (`Commons.py:673-679`) versus the bin-sum used to build `vol_perc` distributions (`Phases.py:1001-1002`) mean $k_v\mu_3 \approx m/\rho$ holds only approximately, even in the constructor.

Open questions (not resolvable statically):

- [ ] Which downstream consumers read `Solid_1.vol` / `Solid_1.mass` after an MSMPR 1D-FVM run (e.g. a later `Slurry.Phases` with `distrib is None`, `MixedPhases.py:141-148`)? Not traced end to end.
- [ ] Is `distrib` passed to `updatePhase` always an absolute count (#/µm), or sometimes per-volume (#/m³/µm, docstring `Phases.py:836-838`)? If per-volume, `vol` would be a fraction, not m³.
- [ ] Moments-given constructor path: docstring says µm^n (`Phases.py:828-830`) but `vol = moments[3]*kv` is used as $\text{m}^3$ (`Phases.py:931`); `Slurry` documents m³/m³ (`MixedPhases.py:106-107`). Which basis callers use was not verified.
- [ ] `distrib_type='mass_perc'` (`Phases.py:1034`) has no $\rho$ or $\Delta x$ term, unlike `vol_perc` (`Phases.py:1001-1002`); its resulting units were not resolved.
- [ ] `rho_solid` units come from the thermo JSON; kg/m³ is inferred from the comment at `ThermoModule.py:290`, not from the data file.

**Evidence** (snapshot `pre/` at `0d5142d9a1`, read-only):

- Read: `issue-51.md`; `PharmaPy/Phases.py:792-1160`; `PharmaPy/MixedPhases.py:51-320`, `405-530`; `PharmaPy/Crystallizers.py:960-990`, `1750-1776`, `2175-2245`; `PharmaPy/Containers.py:570-598`; `PharmaPy/SolidLiquidSep.py:890-910`; `PharmaPy/Streams.py:225-243`; `PharmaPy/ThermoModule.py:284-314`; `PharmaPy/Commons.py:673-679`.
- Commands: `grep -rn "updatePhase("`, `grep -n kv`; one `python3 -c` arithmetic check of the trace.
