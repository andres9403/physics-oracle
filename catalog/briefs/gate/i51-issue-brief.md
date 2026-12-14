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

A crystallizer or slurry model in PharmaPy describes the solid as a crystal size distribution (CSD): how many crystals there are at each characteristic size `x`. To get the volume of solid, it sums `x³` over all crystals (the third moment, `μ₃`). A crystal of size `x` is not a cube of side `x`, though. Its volume is `kv·x³`, where `kv` is the volumetric shape factor (`π/6 ≈ 0.524` for a sphere whose size is its diameter, `1` for a cube). So the true solid volume is `kv·μ₃`, and the solid mass is that volume times the crystal density.

When a `SolidPhase` is first built from a distribution, it applies `kv`. When an existing phase is later given a new distribution via `updatePhase(distrib=...)`, which crystallizers do at the end of a run, it stores `μ₃` as the volume and `μ₃·ρ` as the mass, with no `kv`. With `kv = 1` the two agree. For any other `kv`, the stored solid volume and mass are off by a factor `1/kv` (about 1.9× for spheres). Downstream code then reads these attributes for solid streams and slurry or cake balances.

## Mathematical and code delta

No `repo-baseline.md` is linked: this blinded run must not create `.review-local/`. Textbook population-balance relations (number density `n(x)`, size `x`):

```text
μ_k   = ∫ n(x) · x^k dx                 (k-th moment)
V_s   = kv · μ₃                          (solid volume; particle volume = kv · x³)
m_s   = ρ_s · V_s = ρ_s · kv · μ₃        (solid mass)
kv    = π/6 (sphere, x = diameter),  kv = 1 (cube, x = edge)
```

**Path and code, at snapshot `0d5142d9a1`**

| Step | Code (`path:line`) | What it computes |
| --- | --- | --- |
| Shape factor stored | `Phases.py:874`, `Phases.py:877` | `kv=1` default; kept as `self.kv` (scalar) |
| Ctor, distribution given | `Phases.py:905-915` | `distrib` → `getDistribution` → `self.moments = getMoments(mom_num=0..num_mom-1)` |
| Ctor, moments given | `Phases.py:896-903` | `self.moments = moments` as passed (no conversion) |
| Ctor mass/volume, `mass == 0` | `Phases.py:930-932` | `vol = moments[3]·kv`; `mass = vol·ρ` |
| Ctor mass/volume, `mass > 0` | `Phases.py:933-934` | `vol = mass/ρ` (no moment used) |
| Ctor moles | `Phases.py:936-939` | `moles = 1000·mass / mw_av`, mass in kg, `mw_av` in g/mol |
| `updatePhase(x_distrib=)` | `Phases.py:964-965` | replaces `self.x_distrib` only (`self.dx` unchanged) |
| `updatePhase(distrib=)` | `Phases.py:967-973` | `moments = getMoments()`; `vol = moments[3]`; `mass = moments[3]·ρ` (no `kv`) |
| `updatePhase(mass=)` | `Phases.py:975-977` | `mass = mass`; `vol = mass/ρ` (runs after, overrides the distrib branch) |
| `updatePhase(moments=)` | `Phases.py:979-980` | stores moments only; `vol`, `mass` untouched |
| Moments | `Phases.py:1041-1073` | trapezoid over `x` in µm, then `× (1e-6)^k` → m^k basis |
| Trapezoid | `Commons.py:673-679` | `∑ Δx·(y_i + y_{i+1})/2` (not a bin sum) |
| Density | `Phases.py:1075-1088`, `ThermoModule.py:284-314` | `ρ = 1/∑(w_i/ρ_i)`, mass basis, `ρ_i = rho_solid` |

**Units and basis on the path**

| Quantity | Units / basis | Source |
| --- | --- | --- |
| `x_distrib` | µm | docstring `Phases.py:833-835`; µm→m factor `Phases.py:1070` |
| `distrib` (docstring) | #/m³/µm (per slurry volume) | `Phases.py:836-838` |
| `distrib` after `vol_perc` conversion | #/µm (absolute count) | comment `Phases.py:1002`; `(mass/ρ)·w/kv/x³/dx·1e18` |
| `moments[k]` from `getMoments` | `[distrib]·µm·µm^k·1e-6^k` → #·m^k (or #·m^k/m³ if per-volume) | `Phases.py:1058-1071` |
| `moments` docstring | "um**n" | `Phases.py:828-830` (conflicts with m^k from `getMoments`) |
| `ρ` (`getDensity`) | kg/m³ (implied: `rhoMass/mw` labeled kmol/m³) | `ThermoModule.py:288-290` |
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
| `Crystallizers.py:2189` (MSMPR, 1D-FVM, `distrib·vol_slurry`) | no | stored `vol`, `mass` lack `kv` |
| `Crystallizers.py:2217` (MSMPR, 1D-FVM, `distrib_tilde`) | no | stored `vol`, `mass` lack `kv` |
| `MixedPhases.py:522` (`SlurryStream`, `vol·distrib`) | no | `Solid_1.vol`, `Solid_1.mass` lack `kv`; `mass_flow`/`vol_flow` set separately from `kv`-scaled fractions (`MixedPhases.py:503-506`, `523-524`) |
| `Crystallizers.py:985` (`paramest_wrapper`, user `solid_mod`) | user-dependent | depends on keys supplied |
| `Crystallizers.py:1768`, `Crystallizers.py:2238` | yes (mass from `kv·μ₃·ρ`, `1754-1757`, `2229-2231`) | overridden by `mass` branch |
| `MixedPhases.py:204`, `Containers.py:594`, `SolidLiquidSep.py:905` | yes | overridden by `mass` branch |

Sibling code that applies `kv` to `moments[3]`: `MixedPhases.py:136`, `276`, `295`, `310`, `625`; `Crystallizers.py:1754`, `2211`, `2230`; `convert_distribution` (`Phases.py:994`, `Phases.py:1001`). `getPorosity` uses a hard-coded `kv = 0.524` instead of `self.kv` (`Phases.py:1110`).

## Compact trace

Synthetic, illustrative case (not from a repository fixture). 1-D `distrib` in #/µm (as after `× vol_slurry`), `kv = 0.3`, `ρ = 1300 kg/m³`:

```text
x      = [50, 100, 150] µm          Δx = 50 µm
n      = [2e6, 5e6, 1e6] #/µm
n·x³   = [2.5e11, 5.0e12, 3.375e12] #·µm²
trapezoid: 50·(2.5e11 + 5.0e12)/2 = 1.3125e14
           50·(5.0e12 + 3.375e12)/2 = 2.09375e14
∫ n x³ dx = 3.40625e14 µm³  →  μ₃ = 3.40625e14 · 1e-18 = 3.40625e-4 m³

Textbook / constructor form (Phases.py:931-932):
  V_s = kv·μ₃     = 1.021875e-4 m³
  m_s = ρ·kv·μ₃   = 0.13284 kg
updatePhase(distrib=) form (Phases.py:972-973):
  vol  = μ₃        = 3.40625e-4 m³
  mass = ρ·μ₃      = 0.44281 kg
Ratio updatePhase / constructor = 1/kv = 3.333 (spheres: 1/(π/6) ≈ 1.910)
```

Arithmetic checked with plain `python3` (no PharmaPy import). With `kv = 1` (the default, `Phases.py:874`) the two forms coincide, which is why the divergence only appears for non-unit `kv`.

## Risks, conventions, and open questions

- Exposure is limited to callers that pass `distrib=` without `mass=` (MSMPR 1D-FVM, `SlurryStream`, user `modify_phase`); callers that also pass `mass=` have the branch overwritten (table above).
- Inside one object, `vol`/`mass` from `updatePhase(distrib=)` disagree with the `kv`-scaled values computed by sibling code from the same moments (e.g. `MixedPhases.py:276-279`, `Crystallizers.py:2211`).
- With 2-D `distrib`, `moments[3]` at `Phases.py:972-973` selects a row, not the third moment; crystallizer callers pass 1-D slices.
- Trapezoid moments (`Commons.py:673-679`) versus the bin-sum used to build `vol_perc` distributions (`Phases.py:1001-1002`) mean `kv·μ₃ ≈ mass/ρ` holds only approximately, even in the constructor.

Open questions (not resolvable statically):

- [ ] Which downstream consumers read `Solid_1.vol` / `Solid_1.mass` after an MSMPR 1D-FVM run (e.g. a later `Slurry.Phases` with `distrib is None`, `MixedPhases.py:141-148`)? Not traced end to end.
- [ ] Is `distrib` passed to `updatePhase` always an absolute count (#/µm), or sometimes per-volume (#/m³/µm, docstring `Phases.py:836-838`)? If per-volume, `vol` would be a fraction, not m³.
- [ ] Moments-given constructor path: docstring says µm^n (`Phases.py:828-830`) but `vol = moments[3]·kv` is used as m³ (`Phases.py:931`); `Slurry` documents m³/m³ (`MixedPhases.py:106-107`). Which basis callers use was not verified.
- [ ] `distrib_type='mass_perc'` (`Phases.py:1034`) has no `ρ` or `dx` term, unlike `vol_perc` (`Phases.py:1001-1002`); its resulting units were not resolved.
- [ ] `rho_solid` units come from the thermo JSON; kg/m³ is inferred from the comment at `ThermoModule.py:290`, not from the data file.

**Evidence** (snapshot `pre/` at `0d5142d9a1`, read-only):

- Read: `issue-51.md`; `PharmaPy/Phases.py:792-1160`; `PharmaPy/MixedPhases.py:51-320`, `405-530`; `PharmaPy/Crystallizers.py:960-990`, `1750-1776`, `2175-2245`; `PharmaPy/Containers.py:570-598`; `PharmaPy/SolidLiquidSep.py:890-910`; `PharmaPy/Streams.py:225-243`; `PharmaPy/ThermoModule.py:284-314`; `PharmaPy/Commons.py:673-679`.
- Commands: `grep -rn "updatePhase("`, `grep -n kv`; one `python3 -c` arithmetic check of the trace.
