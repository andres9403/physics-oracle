# Issue #58 brief: steady distillation outlets built with mole fractions as `mole_conc`

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` |
| Repository | PharmaPy (snapshot at `61679f416f`, no git history) |
| Checkout HEAD | unused; code read from the snapshot directory `pre/` |
| Base / Merge-base / Head SHAs | base `61679f416f` (pre-fix); no PR, no head |
| Baseline anchor | none: baseline card not used in this blinded run |
| Issue / PR links | Issue #58 (text supplied locally); no PR |
| Execution | not run (blinded rules); static reading + pure-arithmetic check |
| CI on head | n/a |
| Verdict | Confirmed statically: `DistillationColumn.retrieve_results` passes dimensionless $x_D$, $x_B$ as `mole_conc` (`Distillation.py:916-921`). Mole/mass fractions and flows survive; `mole_conc` and `mass_conc` are off by the factor $c_{\text{tot}}$ (mol/L). |

## Plain-language intuition

A steady-state shortcut column (Fenske, Underwood, Gilliland, Kirkbride) takes a liquid feed with known molar flow and mole fractions. It returns a distillate and a bottoms product: a molar flow and a composition for each. Those products are wrapped as `LiquidStream` objects so later units, or the user, can read temperature, flow, fractions and concentrations from them.

The composition comes out of a mole balance as mole fractions (dimensionless, summing to 1). The stream constructor is told these numbers are molar concentrations (mol/L). The constructor normalizes concentrations to get fractions, so the fractions come back right. The stored concentrations, though, are the raw fractions: a liquid whose total molar concentration is typically tens of mol/L is labelled as about 1 mol/L in total. Mass concentrations inherit the same error. Anything that later reads `mole_conc` or `mass_conc` from these outlets gets the wrong values.

## Mathematical and code delta

No `repo-baseline.md` link: the baseline workflow is disabled for this run.

**Call path** (steady column only):

| Step | Code (`file:line` in snapshot) | What it produces |
| --- | --- | --- |
| 1 | `DistillationColumn.solve_unit`, `Distillation.py:833`, `851`, `858-861` | calls shortcut design, then `calc_plates` when `solve_ss=True` (default) |
| 2 | `calculate_shortcut_design`, `Distillation.py:488`, `520-529` | dict `mat_bce` with keys `x_dist`, `x_bottom`, `dist_flow`, `bottom_flow` |
| 3 | `global_material_bce`, `Distillation.py:202-277` | `x_dist`, `x_bot` [-], `dist_flow`, `bot_flow` [mol/s] |
| 4 | `calc_plates`, `Distillation.py:697`, `828-830` | plate profiles `x`, `y`, `T`; forwards `x_dist`, `x_bottom` |
| 5 | `retrieve_results`, `Distillation.py:865`, `908-922` | `OutletDistillate`, `OutletBottom` (`Outlet` aliases bottoms) |
| 6 | `LiquidStream.__init__`, `Streams.py:107-124` | forwards `mole_conc`, `mole_flow` to `LiquidPhase` as `moles` |
| 7 | `LiquidPhase.__init__` `mole_conc` branch, `Phases.py:193-200` | stores `np.array(mole_conc)` (copy), calls `__calcComposition` |
| 8 | `__calcComposition`, `Phases.py:252-261` | `conc_to_frac`, then `mass_conc = mole_conc * mw` |
| 9 | `conc_to_frac`, `ThermoModule.py:463-500` | `ind_solv` None $\Rightarrow$ `mole_frac = conc / conc.sum()` (`:479`) |
| 10 | `__set_amounts`, `Phases.py:224-248` | density, `mw_av`, mass/vol from fractions; stores the four composition fields |

**Global shortcut mole balance** (`Distillation.py:252-275`). Here $r_i$ is the fraction of species $i$ recovered to the distillate: $r_{LK}=\text{perc\_LK}/100$, $r_{HK}=\text{perc\_HK}/100$ (`:79-80`); 1 for lighter non-keys, 0 for heavier ones (`:85-86`).

$$
\begin{aligned}
B &= F\sum_i z_i\,(1-r_i) && [\text{mol/s}]\\
D &= F-B && [\text{mol/s}]\\
x_{B,i} &= \frac{F z_i (1-r_i)}{B} && [-]\\
x_{D,i} &= \frac{F z_i - B\,x_{B,i}}{D} && [-]\\
\textstyle\sum_i x_{B,i} &= 1,\quad \textstyle\sum_i x_{D,i} = 1 && \text{whenever } \textstyle\sum_i z_i = 1
\end{aligned}
$$

**Textbook relations, and the conversion the code base itself uses** (ideal volume additivity with T-independent pure-liquid densities, `ThermoModule.py:328-335`, `:330` TODO, `:423-443`):

$$
\begin{aligned}
x_i &= \frac{n_i}{\sum_j n_j} && [-]\ \text{mole fraction}\\
c_i &= \frac{n_i}{V} && [\text{mol/L} = \text{kmol/m}^3]\\
\tilde\rho_j &= \frac{\rho_j}{M_j} && [\text{kmol/m}^3]\ \text{pure molar density}\\
c_{\text{tot}} &= \frac{1}{\sum_j x_j/\tilde\rho_j} && [\text{mol/L}]\\
c_i &= x_i\,c_{\text{tot}}\\
\rho'_i &= c_i\,M_i && [\text{kg/m}^3]\ \text{mass concentration}\\
\textstyle\sum_i \rho'_i &= \rho_{\text{mix}} = \frac{1}{\sum_j w_j/\rho_j} && [\text{kg/m}^3]\\
w_i &= \frac{x_i M_i}{\sum_j x_j M_j} && [-]\ \text{mass fraction}
\end{aligned}
$$

Units of `mw` and `rho_liq` are not declared in the parser. The comments imply $\rho$ in kg/m$^3$ and $M$ in g/mol: `rhoMole` is noted as kmol/m$^3$ (`ThermoModule.py:334`), `mass = moles·mw_av/1000 # kg` (`Phases.py:240`), and `mass_conc` is noted as kg/m$^3$ (`Phases.py:261`).

**What the outlet streams hold now** (`name_solv` not passed $\Rightarrow$ `ind_solv = None`, `Phases.py:111-112`):

| Attribute | Value on this path | Units it is labelled with | Correct by the relations above? |
| --- | --- | --- | --- |
| `mole_conc` | $x$ (copy of $x_D$ or $x_B$) | mol/L | no: equals $c_i/c_{\text{tot}}$ |
| `mole_frac` | $x/\sum x$ ($=x$ when $\sum x=1$) | [-] | yes (`ThermoModule.py:479`) |
| `mass_frac` | $x_i M_i/\sum_j x_j M_j$ | [-] | yes (`ThermoModule.py:496`, `:447-448`) |
| `mass_conc` | $x_i M_i$, summing to $\bar M$ | kg/m$^3$ | no: equals $\rho'_i/c_{\text{tot}}$ |
| `moles`, `mole_flow` | $D$ or $B$ | mol/s | yes (`Phases.py:238-239`, `Streams.py:124`) |
| `mass`, `mass_flow` | $\dot n\,\bar M/1000$ | kg/s | yes (`Phases.py:240`) |
| `vol`, `vol_flow` | mass$/\rho_{\text{mix}}$ (from `mass_frac`) | m$^3$/s | yes (`Phases.py:226`, `:241`) |
| `temp` | `T[0]` / `T[-1]` | K | see conventions below |
| `pres` | default `101325` | Pa | column `pres` not passed (`Streams.py:108`) |

The two wrong fields are both scaled by the same uniform factor $1/c_{\text{tot}}$. Species ratios inside each vector are preserved.

**Conventions a checker needs**

- Species order is the database order `name_species` (`Distillation.py:117-122`). The `x`/`y` profile arrays are stored transposed, `(species, plate)`, in `dist_result` (`:908`). The plate index runs top (0) to bottom (`:781`).
- `x_dist`, `x_bot` are 1-D `(n_species,)` arrays, so the 1-D branches of `conc_to_frac` and `frac_to_frac` apply.
- `OutletDistillate.temp = T[0]`. `T[0]` comes from `VLE(y[0] = x_D)` (`:781-784`), a dew-point solve on a vapor of composition $x_D$ (`:690-694`, `Phases.py:865-896`). So it is the top-stage dew temperature, not the bubble point of the liquid distillate. `OutletBottom.temp = T[-1]`, the last plate row.
- `mole_conc` inputs are not mutated: `Phases.py:194` copies, and `conc_to_frac` with `solvent_ind=None` writes nothing.
- Sibling path: `DynamicDistillation.retrieve_results` builds its outlets with the `mole_frac=` keyword (`Distillation.py:1430-1438`). The issue concerns only the steady class.

## Compact trace

Synthetic, illustrative numbers. Three made-up species A, B, C with deliberately unequal properties: $M=[32.0,\,92.1,\,60.1]$ g/mol, $\rho=[792,\,867,\,803]$ kg/m$^3$, $x_D=[0.70,\,0.25,\,0.05]$ ($\sum=1$, as the balance guarantees).

$$
\begin{aligned}
\tilde\rho &= \rho/M = [24.750,\ 9.4137,\ 13.361]\ \text{kmol/m}^3\\
\textstyle\sum x/\tilde\rho &= \tfrac{0.70}{24.750}+\tfrac{0.25}{9.4137}+\tfrac{0.05}{13.361} = 0.058582\ \text{L/mol}\\
c_{\text{tot}} &= 17.070\ \text{mol/L}
\end{aligned}
$$

| Quantity | By the relations | Stored by the code |
| --- | --- | --- |
| molar conc. [mol/L] | $c=[11.949,\,4.2675,\,0.8535]$ | `mole_conc` $=[0.70,\,0.25,\,0.05]$ |
| mass conc. [kg/m$^3$] | $\rho'=[382.37,\,393.04,\,51.30]$, $\sum=826.70=\rho_{\text{mix}}$ | `mass_conc` $=[22.400,\,23.025,\,3.005]$, $\sum=48.43=\bar M$ |
| ratio relation / stored | $17.070$ for every species ($=c_{\text{tot}}$) | — |
| `mole_frac` | $[0.70,\,0.25,\,0.05]$ | unchanged |
| `mass_frac` | $[0.4625,\,0.4754,\,0.0620]$ | unchanged |
| $\rho_{\text{mix}}$ used for vol | $1/\sum(w/\rho)=826.70$ kg/m$^3$ | unchanged |

So in this example the outlet reports 1.000 mol/L total where the relation gives 17.07 mol/L: about 94% low. Its total mass concentration (48.43) is numerically just the mean molar mass in g/mol, against a density of 826.7 kg/m$^3$. Arithmetic checked with plain `python3`.

## Risks and open questions

- **Line drift.** The issue cites `Distillation.py:533-539`. In this snapshot the constructors sit at `Distillation.py:916-921`. The code matches the issue's description.
- **Density claim.** The issue says derived densities are wrong. Statically, `__set_amounts` computes density from `mass_frac` (`Phases.py:226`), and `mass_frac` is correct here. So `vol`/density look unaffected on this path. Only `mole_conc` and `mass_conc` diverge. Not confirmed by execution.
- **Who consumes it?** The steady `DistillationColumn` defines no `oper_mode`, `outputs`, or `is_continuous`; those are set only in `DynamicDistillation.__init__` (`Distillation.py:985-987`). `Connection.FeedConnection` reads `source_uo.outputs` and `source_uo.result.time` (`Connections.py:284-298`). Whether the steady column can feed a downstream unit through a `Flowsheet` is unclear from static reading, so which consumer actually reads the bad fields is open.
- **Reachability.** When `num_plates` is None, 0 or negative, it ends up a `numpy.float64` from `np.ceil` (`Distillation.py:550-555`). `calc_plates` then calls `np.zeros((num_plates + 1, n))` (`:777`), which raised `TypeError` for a float64 in a standalone numpy 1.26 check. If the project's numpy does the same, the outlet constructors are reached only with a positive integer `num_plates`. The project's pinned numpy was not checked.
- **`T[-1]` content.** With fixed `num_plates` and no `num_feed`, rows that meet neither branch condition stay zero (`Distillation.py:791-808`). `T[-1]` may then be 0 K. This was not traced to completion and is separate from the issue.
- **Solvent mode.** If `name_solv` were set, `conc_to_frac` would overwrite the solvent entry from a volume balance (`ThermoModule.py:466-476`). The `LiquidPhase` docstring says `mole_conc` excludes solvent (`Phases.py:93-95`). Distillation never passes `name_solv`, so this mode is not on the path.
- **Feed composition.** $\sum x=1$ holds only if the feed $z$ sums to 1. Fractions are renormalized (`ThermoModule.py:479`) but not otherwise checked on this path.
- **Existing tests.** The distillation tests override `retrieve_results` (`tests/test_distillation.py:83`), so the outlet construction is not exercised there.

**Evidence** (snapshot `61679f416f`, read statically):

- `pre/PharmaPy/Distillation.py` (lines 1-130, 155-280, 488-700, 700-925, 975-995, 1405-1441)
- `pre/PharmaPy/Streams.py:107-190`; `pre/PharmaPy/Phases.py:86-360`, `:865-896`
- `pre/PharmaPy/ThermoModule.py:149-186`, `:328-370`, `:423-553`; `pre/PharmaPy/Connections.py:240-420`
- `grep` over `pre/tests/test_distillation*.py`
- `python3` arithmetic for the trace; `python3 -I` numpy check of `np.zeros` with a float64 shape
