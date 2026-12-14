# Patch brief: PharmaPy issue #68 / PR #106 (crystallizer energy balances)

Citation shorthand: `pre:F.py:N` = `pre/PharmaPy/F.py` line N (commit `4e1ea8be5e`); `post:F.py:N` = `post/PharmaPy/F.py` (commit `3350574d80`).

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `patch` (diff file + pre/post source snapshots) |
| Repository | PharmaPy fork (pharmaceutical process simulator, Python) |
| Checkout HEAD | unused; snapshots only, no git history read |
| Base / Head SHAs | pre `4e1ea8be5e` / post `3350574d80` |
| Baseline anchor | none; no `repo-baseline.md` used or created for this run |
| Issue / PR | issue #68, PR #106 (`fix/issue-68-crystallizer-energy`) |
| Execution | not run (instructed); static reading + pure-arithmetic check used |
| CI on head | not checked |
| Category | primary: units/basis mismatch (J/kg used where J/m³ is required); secondary: aliasing bug that re-weights the solid fraction in a mixture enthalpy |
| Verdict | 2 of 11 hunks change numbers for runs that already worked; both corrections are exact for the term they touch; 2 hunks are crash fixes; the other 7 are docs/comments only |

## Plain-language intuition

A crystallizer model tracks tank temperature by bookkeeping heat: hot or cold feed coming in, heat of crystallization, heat removed by a cooling jacket. For a continuous (MSMPR) or fed-batch (semibatch) crystallizer fed with a plain liquid solution, the feed's heat content was computed *per kilogram* while the tank's heat content was *per cubic metre*. Both were multiplied by a volumetric flow and subtracted. Because liquid density is roughly 10³ kg/m³, the feed's contribution was about 1000× too small. The model then behaved as if the feed brought in almost no heat, so a feed hotter than the tank could even cool it. Temperature drives solubility and supersaturation, so this error also shifts nucleation, growth, crystal size distribution and the reported heat duty.

The patch also fixes three other things: (i) a helper that silently overwrote the caller's phase-fraction list, so the semibatch tank enthalpy counted the solid phase with weight `φ_S/φ_L` instead of `φ_S`; (ii) a crash for an adiabatic MSMPR; (iii) a crash for a jacketed semibatch. Items (ii) and (iii) only affect configurations that could not run before.

## Mathematical and code delta

No repo-baseline exists for this run; unchanged repo equations are cited inline instead.

### Hunk inventory (11 source hunks; the diff has no test hunks)

| # | Diff header (pre line) | Location | Tag | Changes numbers for inputs that already ran? |
| --- | --- | --- | --- | --- |
| H1 | `-581` | `_BaseCryst.unit_model`, slurry-inlet branch | docs (comments only) | no |
| H2 | `-590` | `_BaseCryst.unit_model`, liquid-inlet branch | **physics** | **yes**: MSMPR (jacketed or temp-controlled heat profile) and adiabatic semibatch with liquid feed |
| H3 | `-1520` | `BatchCryst.material_balances` | docs (docstring) | no |
| H4 | `-1549` | `BatchCryst` return + `energy_balances` | docs (docstring and unit comments; `area_ht` line split, same expression) | no |
| H5 | `-1835` | `MSMPR.material_balances` | docs | no |
| H6 | `-1855` | `MSMPR.material_balances` | docs (comments) | no |
| H7 | `-1874` | `MSMPR.energy_balances` | crash/robustness (+ docstring) | no (adiabatic MSMPR raised `TypeError` before) |
| H8 | `-2135` | `SemibatchCryst.material_balances` | docs | no |
| H9 | `-2172` | `SemibatchCryst.material_balances` | docs (comments; `dvol_dt` line-wrapped, same expression) | no |
| H10 | `-2188` | `SemibatchCryst.energy_balances` | crash/robustness (+ docstring; drops a `# print` comment) | no (jacket branch raised `AttributeError` before) |
| H11 | `-328` (MixedPhases) | `Slurry.getCp` | **physics** (via aliasing) + robustness | **yes**: semibatch `h_sp` when solids are present |

`post/tests/test_crystallizer_energy_balances.py` exists in post/ but not in `i68.diff`. It was not analysed.

### Physics change 1 (H2): inlet enthalpy basis

| Item | Before (`pre:Crystallizers.py:593`) | After (`post:Crystallizers.py:596-597`) |
| --- | --- | --- |
| `h_in`, liquid inlet | `Inlet.getEnthalpy(temp=T_in)` → J/kg (default `basis='mass'`, `pre:Phases.py:367-368`; `×1000/mw` at `pre:ThermoModule.py:224`) | `h_in_mass * rho_liq_in` → J/m³ |
| `rho_liq_in` | computed but unused in `h_in` (`pre:Crystallizers.py:589`) | kg/m³, inlet composition (`pre:Phases.py:340-351`) |
| Slurry-inlet branch | already volumetric: `Σ φ_in,k ρ_in,k h_in,k` (`pre:Crystallizers.py:587`, `pre:MixedPhases.py:312`) | unchanged |

Consumers (each multiplies `h_in` by volumetric flow `Q_in` [m³/s]):

```text
MSMPR      V·C_v·dT/dt = Q_in·(h_in − h_sp) − ΔH_c·R_v·V − q_ht                         (post:Crystallizers.py:2121-2136)
Semibatch  V_L·C*·dT/dt = Q_in·h_in − ṁ_in·h_sp/ρ_sl − ΔH_c·R − q_ht                   (post:Crystallizers.py:2543-2561)
  h_sp = Σ_k φ_k·ρ_k·h_k   [J/m³ slurry],  k ∈ {liquid, solid}                        (pre:MixedPhases.py:312)
  ṁ_in = Q_in·ρ_in,L [kg/s],  ρ_sl = Σ φ_k·ρ_k                                         (post:Crystallizers.py:2529, 2543)
  C_v = getCp(...) [J/(m³·K)];  C* = getCp(..., times_vliq=True), unchanged by the patch  (post:Crystallizers.py:2109, 2532)
Required: Q_in·h_in = inflow enthalpy rate [W]  ⇒  h_in = ρ_in,L·ĥ_in [J/m³]
Before:   Q_in·ĥ_in has units m³·J/(kg·s), off by a factor ρ_in,L ≈ 10³
```

### Physics change 2 (H11): aliasing in `Slurry.getCp`

- Before: `volfracs[1] *= 1/volfracs[0]` acts on the caller's list (`pre:MixedPhases.py:338-339`). The semibatch caller builds `phis = [φ, 1 − φ]` (`pre:Crystallizers.py:2206`), calls `getCp(..., times_vliq=True)` (`pre:Crystallizers.py:2210-2211`), then reuses `phis` in `getEnthalpy` (`pre:Crystallizers.py:2212`).
- After: `volfracs = np.array(volfracs, copy=True)` (`post:MixedPhases.py:331`); the caller's list is untouched.

```text
h_sp(before) = φ_L·ρ_L·h_L + (φ_S/φ_L)·ρ_S·h_S     (solid term inflated by 1/φ_L)
h_sp(after)  = φ_L·ρ_L·h_L +  φ_S·ρ_S·h_S          (matches pre:MixedPhases.py:312)
```

- `dens_slurry` is computed before the mutation (`pre:Crystallizers.py:2207`), so it is unaffected. `capacitance` is identical before and after, because `getCp` used the scaled values internally in both versions.
- MSMPR: no effect. It calls `getEnthalpy` before `getCp` and does not pass `times_vliq` (`pre:Crystallizers.py:1891-1892`).
- BatchCryst: no effect. `phis` is not reused after `getCp` (`post:Crystallizers.py:1667-1671`).

### Crash fixes (H7, H10)

- H7: `nomenclature` makes `temp` a state without `temp_ht` when `adiabatic` (`pre:Crystallizers.py:386-390`). `complete_dict_states` then yields `getattr(Slurry, 'temp_ht', None)`, which is `None` (`pre:Commons.py:198`; `MixedPhases.py` defines no `temp_ht`). Before, `u_ht·A·(T − None)` raised (`pre:Crystallizers.py:1908-1909`). After: `ht_term = 0` (`post:Crystallizers.py:2124-2125`), and only `dT/dt` is returned (`post:Crystallizers.py:2138-2139`).
- H10: `self.temp_ht_in` and `self.flow_ht` are never assigned in `pre/PharmaPy` (grep; only read at `pre:Crystallizers.py:2243-2244`). After: they are read from `Utility.get_inputs(time)`, `Utility.cp` and `Utility.rho` (`post:Crystallizers.py:2564-2568`). `CoolingWater` defaults are `rho=1000`, `cp=4180` (`post:Utilities.py:16-17`), equal to the old hard-coded constants.

### Category

Primary: **units/dimensional basis mismatch** (H2). A specific enthalpy [J/kg] is combined with a volumetric enthalpy [J/m³] inside one energy-balance term. It is primary because it is a direct dimensional violation, its size is about ρ (~10³), and it affects the standard liquid-fed MSMPR and semibatch cases. Secondary: **mixture-weighting error caused by aliasing** (H11). A software side effect changes the volume-fraction weights in `Σφρh`. Its size is `1/φ_L − 1` on the solid term, and it is limited to the semibatch unit.

### Is the fix exact?

- H2 is exact for the term it fixes: `Q_in·ρ_in,L·ĥ_in` is the inflow enthalpy rate. It is the `φ_in = [1, 0]` case of the slurry-branch formula (`pre:MixedPhases.py:312`), with density and enthalpy both taken at inlet composition. Density does not depend on temperature (`pre:ThermoModule.py:286`).
- H11 exactly restores `h_sp = Σφρh` for the semibatch unit.
- Other bundled behaviour changes: `self.epsilon` now stores the unscaled fractions (`post:MixedPhases.py:337`; pre aliased the scaled list, `pre:MixedPhases.py:335`). No reader of `.epsilon` was found in `pre/PharmaPy` or `pre/tests`. `np.asarray(density)` (`post:MixedPhases.py:335`) changes no numbers. The crash fixes add new behaviour (adiabatic `q_ht = 0`; jacket inputs from `Utility`) only on paths that used to raise. One exception: a user who manually set `temp_ht_in`/`flow_ht` on a semibatch would now get `Utility` values instead.
- Not addressed (unchanged, outside the issue's four items): see Risks.

### Conventions

| Item | Convention (`file:line`) |
| --- | --- |
| Phase order | `[liquid, solid]` for `phis`, densities and enthalpies (`pre:MixedPhases.py:242, 302`) |
| `mu_n` basis | MSMPR volumetric `m**n/m**3`; Batch/Semibatch total `m**n` (`pre:Crystallizers.py:348-358, 368-374`) |
| `vol` | MSMPR: slurry volume (no `vol` state, `pre:Crystallizers.py:381`); Semibatch/Batch: liquid volume (`pre:Crystallizers.py:2202-2205`) |
| Thermal states | `adiabatic` → `temp` only; otherwise, unless `temp` is controlled → `temp`, `temp_ht` (`pre:Crystallizers.py:386-397`) |
| Enthalpy | sensible only, `∫cp dT` from 298.15 K, J/kg via `×1000/mw` (`pre:ThermoModule.py:195-233`) |
| Inlet type | `MixedPhases` slurry vs `LiquidStream` (subclass of `LiquidPhase`, `pre:Streams.py:105`); branch at `pre:Crystallizers.py:570` |
| `cryst_rate` | MSMPR kg/m³/s (hence `·vol`); Batch/Semibatch kg/s (`post:Crystallizers.py:2122, 2548`) |

## Compact trace

Made-up asymmetric numbers, constant cp, `T_ref = 298.15 K`. MSMPR, liquid feed at 318.15 K, tank at 303.15 K:

```text
Q_in = 2.0e-5 m³/s, V = 3.5e-3 m³, ρ_in,L = 790, ρ_L = 800, ρ_S = 1300 kg/m³
c_L = 2400, c_S = 1200 J/(kg·K), φ_L = 0.92
ĥ_in  = 2400·20                      = 48 000 J/kg
h_in  = 790·48 000                   = 3.792e7 J/m³              (after)
h_sp  = 0.92·800·12 000 + 0.08·1300·6 000 = 9.456e6 J/m³
C_v   = 0.92·800·2400 + 0.08·1300·1200   = 1.8912e6 J/(m³·K),  V·C_v = 6619.2 J/K
flow_term before = 2e-5·(48 000 − 9.456e6)  = −188.16   → dT/dt contribution −0.0284 K/s
flow_term after  = 2e-5·(3.792e7 − 9.456e6) = +569.28 W → dT/dt contribution +0.0860 K/s
```

The feed is hotter than the tank, yet before the fix the term had the wrong sign (≈ `−Q_in·h_sp`).

Semibatch, same properties, `Q_in = 1e-5`, `φ_L = 0.85`, `ṁ_in = 0.0079 kg/s`, `ρ_sl = 875`:

```text
h_sp before (φ_S/φ_L weight) = 9.5365e6 J/m³; after = 9.3300e6 J/m³ (+2.21 %, solid term ×1.1765)
accum_term = ṁ_in·h_sp/ρ_sl : before 86.10 W, after 84.24 W
flow_term  = Q_in·h_in      : before 0.48 (mixed units), after 379.20 W
net (flow − accum)          : before −85.62, after +294.96 W = ṁ_in·(ĥ_in − h_sp/ρ_sl)
```

## Risks and reviewer checklist

- Exposure: every previously runnable MSMPR or semibatch with a `LiquidStream` inlet changes temperature trajectories. For temperature-controlled MSMPR, only the flow column of `heat_prof` changes: `get_heat_duty` integrates `q_ht`, which is `capacitance·vol` there (`post:Crystallizers.py:2127, 2307-2310`).
- Unchanged and worth classifying separately: with `times_vliq` the weights become `[φ_L, φ_S/φ_L]` (`post:MixedPhases.py:340-343`). With semibatch's division by liquid `vol` (`post:Crystallizers.py:2560-2561`) the effective heat capacity is `φ_L·V_L·ρ_L·c_L + V_S·ρ_S·c_S`. With Batch's slurry `vol` (`post:Crystallizers.py:1678`) it is `V_L·ρ_L·c_L + V_S·ρ_S·c_S/φ_L`.
- Unchanged: the semibatch `accum_term` uses only the liquid inlet mass flow (`post:Crystallizers.py:2542-2545`), while a slurry `h_in` includes solids.
- Unchanged: the MSMPR accumulation is written as `V·C_v·dT/dt`, which drops `∂h_sp/∂φ` and composition terms, and `ΔH_c` is a hard-coded constant (`post:Crystallizers.py:2112`).
- The template's `[ ]` checklist is omitted on purpose: these instructions forbid proposing checks. Open questions instead:
  - Which inlet type does the semibatch built at `pre:Containers.py:833` (forced `adiabatic=True`) receive? That decides whether H2 changes its numbers. It could not be settled statically from the excerpt read.
  - Are the `times_vliq` heat-capacity weightings above intended, or a separate defect? The issue does not mention them.
  - The post-only test file was not analysed, so the brief makes no claim about what it covers.
- Evidence: read `issue-68.md`, `i68.diff`; pre/post `Crystallizers.py`, `MixedPhases.py`; pre `Phases.py`, `ThermoModule.py`, `Commons.py`, `Streams.py`, `Containers.py` (excerpts); post `Utilities.py`; `diff -rq pre post`; grep for `temp_ht_in`, `.epsilon`, `times_vliq`; `python3 -I -c` arithmetic for the trace.
