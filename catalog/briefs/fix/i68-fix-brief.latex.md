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
| Category | primary: units/basis mismatch ($\text{J/kg}$ used where $\text{J/m}^3$ is required); secondary: aliasing bug that re-weights the solid fraction in a mixture enthalpy |
| Verdict | 2 of 11 hunks change numbers for runs that already worked; both corrections are exact for the term they touch; 2 hunks are crash fixes; the other 7 are docs/comments only |

## Plain-language intuition

A crystallizer model tracks tank temperature by bookkeeping heat: hot or cold feed coming in, heat of crystallization, heat removed by a cooling jacket. For a continuous (MSMPR) or fed-batch (semibatch) crystallizer fed with a plain liquid solution, the feed's heat content was computed *per kilogram* while the tank's heat content was *per cubic metre*. Both were multiplied by a volumetric flow and subtracted. Because liquid density is roughly $10^3\,\text{kg/m}^3$, the feed's contribution was about $1000\times$ too small. The model then behaved as if the feed brought in almost no heat, so a feed hotter than the tank could even cool it. Temperature drives solubility and supersaturation, so this error also shifts nucleation, growth, crystal size distribution and the reported heat duty.

The patch also fixes three other things: (i) a helper that silently overwrote the caller's phase-fraction list, so the semibatch tank enthalpy counted the solid phase with weight $\phi_S/\phi_L$ instead of $\phi_S$; (ii) a crash for an adiabatic MSMPR; (iii) a crash for a jacketed semibatch. Items (ii) and (iii) only affect configurations that could not run before.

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
| H11 | `-328` (MixedPhases) | `Slurry.getCp` | **physics** (via aliasing) + robustness | **yes**: semibatch $h_{sp}$ when solids are present |

`post/tests/test_crystallizer_energy_balances.py` exists in post/ but not in `i68.diff`. It was not analysed.

### Physics change 1 (H2): inlet enthalpy basis

| Item | Before (`pre:Crystallizers.py:593`) | After (`post:Crystallizers.py:596-597`) |
| --- | --- | --- |
| $h_{in}$, liquid inlet | `Inlet.getEnthalpy(temp=T_in)` $\to\text{J/kg}$ (default `basis='mass'`, `pre:Phases.py:367-368`; $\times 1000/M_w$ at `pre:ThermoModule.py:224`) | `h_in_mass * rho_liq_in` $\to\text{J/m}^3$ |
| $\rho_{in,L}$ | computed but unused in $h_{in}$ (`pre:Crystallizers.py:589`) | $\text{kg/m}^3$, inlet composition (`pre:Phases.py:340-351`) |
| Slurry-inlet branch | already volumetric: $\sum_k \phi_{in,k}\rho_{in,k}\hat h_{in,k}$ (`pre:Crystallizers.py:587`, `pre:MixedPhases.py:312`) | unchanged |

Consumers (each multiplies $h_{in}$ by volumetric flow $Q_{in}$ in $\text{m}^3/\text{s}$). MSMPR (`post:Crystallizers.py:2121-2136`) and semibatch (`post:Crystallizers.py:2543-2561`):

$$
V C_v \frac{dT}{dt} = Q_{in}\,(h_{in} - h_{sp}) - \Delta H_c R_v V - q_{ht},
\qquad
V_L C^{*} \frac{dT}{dt} = Q_{in} h_{in} - \dot m_{in}\frac{h_{sp}}{\rho_{sl}} - \Delta H_c R - q_{ht}
$$

Here $h_{sp}=\sum_k \phi_k\rho_k\hat h_k$ in $\text{J/m}^3$ slurry, $k\in\{L,S\}$ (`pre:MixedPhases.py:312`); $\dot m_{in}=Q_{in}\rho_{in,L}$ and $\rho_{sl}=\sum_k\phi_k\rho_k$ (`post:Crystallizers.py:2529, 2543`); $C_v$ is `getCp(...)` and $C^{*}$ is `getCp(..., times_vliq=True)`, which the patch does not change (`post:Crystallizers.py:2109, 2532`). The required relation and the pre-fix defect:

$$
Q_{in} h_{in} = \text{inflow enthalpy rate [W]} \;\Rightarrow\; h_{in} = \rho_{in,L}\,\hat h_{in}\;[\text{J/m}^3];
\qquad
\text{before: } Q_{in}\hat h_{in}\ \text{has units}\ \text{m}^3\text{J/(kg s)},\ \text{off by } \rho_{in,L}\approx 10^3
$$

### Physics change 2 (H11): aliasing in `Slurry.getCp`

- Before: `volfracs[1] *= 1/volfracs[0]` acts on the caller's list (`pre:MixedPhases.py:338-339`). The semibatch caller builds `phis = [φ, 1 − φ]` (`pre:Crystallizers.py:2206`), calls `getCp(..., times_vliq=True)` (`pre:Crystallizers.py:2210-2211`), then reuses `phis` in `getEnthalpy` (`pre:Crystallizers.py:2212`).
- After: `volfracs = np.array(volfracs, copy=True)` (`post:MixedPhases.py:331`); the caller's list is untouched.

$$
h_{sp}^{\text{before}} = \phi_L\rho_L\hat h_L + \frac{\phi_S}{\phi_L}\rho_S\hat h_S,
\qquad
h_{sp}^{\text{after}} = \phi_L\rho_L\hat h_L + \phi_S\rho_S\hat h_S
$$

- The solid term was inflated by $1/\phi_L$; the after form matches `pre:MixedPhases.py:312`.
- `dens_slurry` is computed before the mutation (`pre:Crystallizers.py:2207`), so it is unaffected. `capacitance` is identical before and after, because `getCp` used the scaled values internally in both versions.
- MSMPR: no effect. It calls `getEnthalpy` before `getCp` and does not pass `times_vliq` (`pre:Crystallizers.py:1891-1892`).
- BatchCryst: no effect. `phis` is not reused after `getCp` (`post:Crystallizers.py:1667-1671`).

### Crash fixes (H7, H10)

- H7: `nomenclature` makes `temp` a state without `temp_ht` when `adiabatic` (`pre:Crystallizers.py:386-390`). `complete_dict_states` then yields `getattr(Slurry, 'temp_ht', None)`, which is `None` (`pre:Commons.py:198`; `MixedPhases.py` defines no `temp_ht`). Before, $u_{ht}A(T-\texttt{None})$ raised (`pre:Crystallizers.py:1908-1909`). After: `ht_term = 0` (`post:Crystallizers.py:2124-2125`), and only $dT/dt$ is returned (`post:Crystallizers.py:2138-2139`).
- H10: `self.temp_ht_in` and `self.flow_ht` are never assigned in `pre/PharmaPy` (grep; only read at `pre:Crystallizers.py:2243-2244`). After: they are read from `Utility.get_inputs(time)`, `Utility.cp` and `Utility.rho` (`post:Crystallizers.py:2564-2568`). `CoolingWater` defaults are `rho=1000`, `cp=4180` (`post:Utilities.py:16-17`), equal to the old hard-coded constants.

### Category

Primary: **units/dimensional basis mismatch** (H2). A specific enthalpy $[\text{J/kg}]$ is combined with a volumetric enthalpy $[\text{J/m}^3]$ inside one energy-balance term. It is primary because it is a direct dimensional violation, its size is about $\rho\sim10^3$, and it affects the standard liquid-fed MSMPR and semibatch cases. Secondary: **mixture-weighting error caused by aliasing** (H11). A software side effect changes the volume-fraction weights in $\sum\phi\rho\hat h$. Its size is $1/\phi_L-1$ on the solid term, and it is limited to the semibatch unit.

### Is the fix exact?

- H2 is exact for the term it fixes: $Q_{in}\rho_{in,L}\hat h_{in}$ is the inflow enthalpy rate. It is the $\phi_{in}=[1,0]$ case of the slurry-branch formula (`pre:MixedPhases.py:312`), with density and enthalpy both taken at inlet composition. Density does not depend on temperature (`pre:ThermoModule.py:286`).
- H11 exactly restores $h_{sp}=\sum\phi\rho\hat h$ for the semibatch unit.
- Other bundled behaviour changes: `self.epsilon` now stores the unscaled fractions (`post:MixedPhases.py:337`; pre aliased the scaled list, `pre:MixedPhases.py:335`). No reader of `.epsilon` was found in `pre/PharmaPy` or `pre/tests`. `np.asarray(density)` (`post:MixedPhases.py:335`) changes no numbers. The crash fixes add new behaviour (adiabatic $q_{ht}=0$; jacket inputs from `Utility`) only on paths that used to raise. One exception: a user who manually set `temp_ht_in`/`flow_ht` on a semibatch would now get `Utility` values instead.
- Not addressed (unchanged, outside the issue's four items): see Risks.

### Conventions

| Item | Convention (`file:line`) |
| --- | --- |
| Phase order | `[liquid, solid]` for `phis`, densities and enthalpies (`pre:MixedPhases.py:242, 302`) |
| `mu_n` basis | MSMPR volumetric $\text{m}^n/\text{m}^3$; Batch/Semibatch total $\text{m}^n$ (`pre:Crystallizers.py:348-358, 368-374`) |
| `vol` | MSMPR: slurry volume (no `vol` state, `pre:Crystallizers.py:381`); Semibatch/Batch: liquid volume (`pre:Crystallizers.py:2202-2205`) |
| Thermal states | `adiabatic` $\to$ `temp` only; otherwise, unless `temp` is controlled $\to$ `temp`, `temp_ht` (`pre:Crystallizers.py:386-397`) |
| Enthalpy | sensible only, $\int c_p\,dT$ from $298.15\,\text{K}$, $\text{J/kg}$ via $\times1000/M_w$ (`pre:ThermoModule.py:195-233`) |
| Inlet type | `MixedPhases` slurry vs `LiquidStream` (subclass of `LiquidPhase`, `pre:Streams.py:105`); branch at `pre:Crystallizers.py:570` |
| `cryst_rate` | MSMPR $\text{kg/(m}^3\text{s)}$ (hence $\cdot V$); Batch/Semibatch $\text{kg/s}$ (`post:Crystallizers.py:2122, 2548`) |

## Compact trace

Made-up asymmetric numbers, constant $c_p$, $T_{ref}=298.15\,\text{K}$. MSMPR, liquid feed at $318.15\,\text{K}$, tank at $303.15\,\text{K}$: $Q_{in}=2.0\times10^{-5}\,\text{m}^3/\text{s}$, $V=3.5\times10^{-3}\,\text{m}^3$, $\rho_{in,L}=790$, $\rho_L=800$, $\rho_S=1300\,\text{kg/m}^3$, $c_L=2400$, $c_S=1200\,\text{J/(kg K)}$, $\phi_L=0.92$.

$$
\hat h_{in}=2400\cdot20=48\,000\ \text{J/kg},\quad h_{in}=790\cdot48\,000=3.792\times10^{7}\ \text{J/m}^3
$$

$$
h_{sp}=0.92\cdot800\cdot12\,000+0.08\cdot1300\cdot6\,000=9.456\times10^{6},\quad C_v=1.8912\times10^{6},\quad V C_v=6619.2\ \text{J/K}
$$

$$
\text{before: } 2\times10^{-5}(48\,000-9.456\times10^{6})=-188.16\ (-0.0284\ \text{K/s});\qquad \text{after: } 2\times10^{-5}(3.792\times10^{7}-9.456\times10^{6})=+569.28\ \text{W}\ (+0.0860\ \text{K/s})
$$

The feed is hotter than the tank, yet before the fix the term had the wrong sign ($\approx -Q_{in}h_{sp}$).

Semibatch, same properties, $Q_{in}=10^{-5}$, $\phi_L=0.85$, $\dot m_{in}=0.0079\,\text{kg/s}$, $\rho_{sl}=875$:

| Quantity | Before | After |
| --- | --- | --- |
| $h_{sp}$ ($\text{J/m}^3$) | $9.5365\times10^{6}$ ($+2.21\%$, solid term $\times1.1765$) | $9.3300\times10^{6}$ |
| accum $=\dot m_{in}h_{sp}/\rho_{sl}$ | 86.10 W | 84.24 W |
| flow $=Q_{in}h_{in}$ | 0.48 (mixed units) | 379.20 W |
| net (flow $-$ accum) | $-85.62$ | $+294.96\ \text{W}=\dot m_{in}(\hat h_{in}-h_{sp}/\rho_{sl})$ |

## Risks and reviewer checklist

- Exposure: every previously runnable MSMPR or semibatch with a `LiquidStream` inlet changes temperature trajectories. For temperature-controlled MSMPR, only the flow column of `heat_prof` changes: `get_heat_duty` integrates `q_ht`, which is `capacitance·vol` there (`post:Crystallizers.py:2127, 2307-2310`).
- Unchanged and worth classifying separately: with `times_vliq` the weights become $[\phi_L,\ \phi_S/\phi_L]$ (`post:MixedPhases.py:340-343`). With semibatch's division by liquid `vol` (`post:Crystallizers.py:2560-2561`) the effective heat capacity is $\phi_L V_L\rho_L c_L + V_S\rho_S c_S$. With Batch's slurry `vol` (`post:Crystallizers.py:1678`) it is $V_L\rho_L c_L + V_S\rho_S c_S/\phi_L$.
- Unchanged: the semibatch accumulation term uses only the liquid inlet mass flow (`post:Crystallizers.py:2542-2545`), while a slurry $h_{in}$ includes solids.
- Unchanged: the MSMPR accumulation is written as $V C_v\,dT/dt$, which drops $\partial h_{sp}/\partial\phi$ and composition terms, and $\Delta H_c$ is a hard-coded constant (`post:Crystallizers.py:2112`).
- The template's `[ ]` checklist is omitted on purpose: these instructions forbid proposing checks. Open questions instead:
  - Which inlet type does the semibatch built at `pre:Containers.py:833` (forced `adiabatic=True`) receive? That decides whether H2 changes its numbers. It could not be settled statically from the excerpt read.
  - Are the `times_vliq` heat-capacity weightings above intended, or a separate defect? The issue does not mention them.
  - The post-only test file was not analysed, so the brief makes no claim about what it covers.
- Evidence: read `issue-68.md`, `i68.diff`; pre/post `Crystallizers.py`, `MixedPhases.py`; pre `Phases.py`, `ThermoModule.py`, `Commons.py`, `Streams.py`, `Containers.py` (excerpts); post `Utilities.py`; `diff -rq pre post`; grep for `temp_ht_in`, `.epsilon`, `times_vliq`; `python3 -I -c` arithmetic for the trace.
