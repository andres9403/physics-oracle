# Issue #59 brief: distillation K-value calls that omit `gamma_model`

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` |
| Repository | PharmaPy (process simulator), static snapshot `pre/` |
| Checkout HEAD | snapshot of commit `1dd85bcf38`, no git history (unused) |
| Base / Merge-base / Head SHAs | n/a (no PR, no diff); all refs below are into the snapshot |
| Baseline anchor | none; no `repo-baseline.md` used or created (experiment rules) |
| Issue / PR links | Issue #59 (local text `issue-59.md`); no PR |
| Execution | not run; static reading + pure-arithmetic check only |
| CI on head | n/a |
| Verdict | The three call sites the issue cites exist in the snapshot at shifted line numbers and call `getKeqVLE` without `gamma_model`, so the default `'ideal'` ($\gamma=1$) applies there |

Line numbers in the issue (`111-115`, `680-704`, `822-830`) do not match this snapshot; the matching calls are at `Distillation.py:240`, `:1234`, `:1418`.

## Plain-language intuition

A user builds a distillation column (steady `DistillationColumn` or dynamic `DynamicDistillation`) for a liquid mixture that is not ideal, for example one containing water and an organic, and picks an activity-coefficient model (`'UNIFAC'` or `'UNIQUAC'`) in the constructor. The model decides how strongly each species "wants" to leave the liquid. That tendency is the equilibrium ratio $K=y/x$. It sets which species are light or heavy, how many stages are needed, the stage temperatures, and the vapor compositions.

The issue says that some places in the column code ask the thermodynamics layer for K without passing the chosen model along. The thermodynamics function then quietly uses its default, the ideal-solution assumption (all activity coefficients equal to 1). So within one column object, some quantities follow the chosen non-ideal model and others follow ideal Raoult's law. For a strongly non-ideal mixture this can reorder volatilities, shift the dynamic stage temperatures and compositions, and change the reported vapor profiles. The issue did not say whether this has been seen in a real simulation; it is a source-review finding.

## Mathematical and code delta

No baseline card is available; the relations below come from textbook VLE and the snapshot.

Modified Raoult's law (ideal vapor, no fugacity or Poynting corrections):

$$
y_i P=\gamma_i(x,T)\,p_i(T)\,x_i,\qquad K_i\equiv\frac{y_i}{x_i}=\frac{\gamma_i(x,T)\,p_i(T)}{P}\quad[-]
$$

$$
p_i(T)=\begin{cases}10^{\,A_i-B_i/(T+C_i)} & T\le T_{\text{crit},i}\ \text{(Antoine, Pa)}\\ H_i & T>T_{\text{crit},i}\ \text{(Henry constant, Pa)}\end{cases}\qquad \text{ideal solution: }\gamma_i\equiv1\Rightarrow K_i=\frac{p_i(T)}{P}
$$

$$
\text{bubble (fixed }P,x\text{): }\sum_i x_i(K_i-1)=0,\qquad \text{dew (fixed }P,y\text{): }\sum_i \frac{y_i}{K_i}-1=0,\qquad \alpha_i=\frac{K_i}{K_{HK}}
$$

| Quantity | Units / basis | Where (`pre/PharmaPy/...`) |
| --- | --- | --- |
| `pres` | Pa, total pressure, scalar | `Distillation.py:40`, stored `:81` |
| `temp` | K; scalar or shape `(N,)` | `ThermoModule.py:841-843` |
| `x_liq`, `y` | mole fractions [-], species on last axis | `ThermoModule.py:846-848` |
| `K` (`k_vals`) | [-], `p_vap·γ/pres` | `ThermoModule.py:911` |
| `p_vap` | Pa (docstring); Antoine is base-10 | `ThermoModule.py:813-821`, `:873` |
| $\gamma$ | [-], molar basis | `ThermoModule.py:904-909`, `:27` |
| flows `Ln, Vn, Lm, Vm`, `feed_flow` | mol/s | `Distillation.py:1226-1230` |
| holdup `M_const` | mol (`Liquid_1.moles`) | `Distillation.py:1068`, `:1222-1224` |
| `q_feed` | liquid fraction of feed, molar [-] | `Distillation.py:42`, `:1229` |

`getKeqVLE` contract (`ThermoModule.py:832-913`):

- Signature `(temp=None, pres=None, x_liq=None, y_vap=None, gamma_model='ideal')` (`:832-836`). Each `None` defaults to the phase's own `temp`, `pres`, `mole_frac` (`:883-890`).
- `'ideal'` sets `gamma = np.ones_like(x_liq)` (`:904-905`). With the ideal model, the composition passed has no effect on K. `y_vap` is unused (`:850-851`).
- `'UNIFAC'` calls `UNIFAC_DMD(x_liq, temp)` and `'UNIQUAC'` calls `UNIQUAC(x_liq, temp)` (`:906-909`). The selector is validated case-sensitively (`:881`, `:18-47`).
- A 1-D `temp` of shape `(N,)` gives K of shape `(N, n_species)` (`:892-897`). The docstring says non-ideal models require a paired 2-D `x_liq` of shape `(N, n_species)` (`:875-879`).

How the column stores and uses the model:

- `gamma_model` is validated and stored as `self.gamma_model` (`Distillation.py:88-89`). The default is `'ideal'` in all three constructors (`:33`, `:619`, `:943`).
- Species order is `Inlet.name_species` (`:124-129`); in the dynamic column it is reset from `Liquid_1.name_species` (`:1070-1073`). Arrays are indexed by `LK_index` and `HK_index`.

Call sites on the issue's path (✔ = passes the model, ✘ = falls back to the default `'ideal'`):

| Site | Call | $\gamma$ used | Ref |
| --- | --- | --- | --- |
| `global_material_bce`: feed bubble T | `getBubblePoint(pres, mole_frac=z_feed)` | ✘ (`thermo_method='ideal'` default, `Phases.py:597`) | `Distillation.py:237-238` |
| `global_material_bce`: K for volatility order | `getKeqVLE(temp=T_bub, pres=P)` | ✘; `x_liq` defaults to `Inlet.mole_frac`, not `z_feed` | `:240` (issue item 1) |
| order → LK/HK split, lighter/heavier sets | `argsort(k_feed)[::-1]` | follows ✘ | `:241-262` |
| `get_alpha` (Fenske, Underwood): bubble T | `getBubblePoint(pres, mole_frac=x_frac)` | ✘ | `:199` |
| `get_alpha`: K | `getKeqVLE(..., x_liq=x_frac, gamma_model=self.gamma_model)` | ✔ | `:201-203` |
| steady `VLE` (dew point per plate) | `getDewPoint(..., thermo_method=self.gamma_model, x_liq=...)` | ✔ (see open questions) | `:699-700` |
| dynamic `material_balances` | `self._Inlet.getKeqVLE(pres, temp=temp, x_liq=x)` | ✘ | `:1234` (issue item 2) |
| dynamic `solve_unit` initial T | `Liquid_1.getBubblePoint(pres, mole_frac=x_init)` | ✘ | `:1330-1331` |
| dynamic `retrieve_results` vapor | `Liquid_1.getKeqVLE(pres, temp=row, x_liq=x_liquid)` | ✘ | `:1418-1419` (issue item 3) |

Dynamic model layout (`DynamicDistillation`):

- State per stage: `[T, x_1..x_n]`, with `len_out = [1, n]` (`Distillation.py:133`, `:150-155`). Stages run `0..num_plates`: index 0 is the reflux tank, the last is the reboiler, and the feed stage is `num_feed` (`:1239-1258`). The flattened vector is stage-major (`Commons.py:71-76`, `Distillation.py:1333-1334`, `:1348`).
- DAE residual: column 0 holds the algebraic temperature equations `∑ x(K − 1)`, and the other columns hold `dx/dt − ẋ` (`:1236`, `:1259`, `:1193-1194`). The `algvar` flag is 1 in column 0 (`:1363-1366`).
- `y = K·x` is not normalized (`:1237`, `:1420`). $\sum_i y_i=1$ holds only where the bubble residual is satisfied, and that residual uses the same ideal K.
- Material balances use constant molar overflow (`Ln = R·D`, `Vn = Ln + D`, `Lm = Ln + F·q`, `Vm = Lm − B`) and one constant holdup `M` (`:1226-1230`).
- In `retrieve_results`, `dp['temp']` has shape `(n_times, N)`, and each `row` is one time across all stages. `x_liquid` is stacked to `(N, n)` (`:1414-1420`, `Commons.py:96-103`). The stored `y_vap` therefore comes from ideal K at the solved T and x.
- `material_balances` uses `self._Inlet` thermo, while `retrieve_results` and the initial bubble point use `self.Liquid_1` (`:1234`, `:1330`, `:1418`).

## Compact trace

Illustrative toy case: made-up numbers, not taken from a fixture, $\gamma$ assumed rather than computed by UNIFAC. Binary A/B at $P=101325$ Pa, $T$ fixed, $p_A=150000$ Pa, $p_B=60000$ Pa, $x=(0.2,0.8)$, $\gamma=(2.5,1.1)$.

$$
\begin{array}{lcc}
 & \text{ideal }(\gamma=1,\text{ as at :1234, :1418}) & \text{with }\gamma\\
K_A=\gamma_A p_A/P & 1.4804 & 3.7010\\
K_B=\gamma_B p_B/P & 0.5922 & 0.6514\\
\alpha_{AB}=K_A/K_B & 2.500 & 5.682\\
y=Kx & (0.2961,\,0.4737),\ \textstyle\sum=0.7698 & (0.7402,\,0.5211),\ \textstyle\sum=1.2613\\
\sum_i x_i(K_i-1) & -0.2302 & +0.2613
\end{array}
$$

- At this $T$ the two models give residuals of opposite sign. Since every $p_i$, and hence every $K_i$, rises with $T$, a negative ideal residual places the ideal bubble $T$ above this $T$, and the positive non-ideal residual places that bubble $T$ below it. The dynamic DAE (`:1236`) therefore settles at the ideal-solution $T$ for each stage's x.
- Vapor mole fraction of A at this x: 0.296 (ideal) vs 0.740 (non-ideal), unnormalized. That is the size of the change in the `y` values that drive `dx/dt` (`:1239-1258`) and in the reported `y_vap` (`:1420`).
- Volatility order (feed step, `:240-249`), ternary, $P=101325$ Pa, $p=(120000,100000,40000)$ Pa, $\gamma=(1.0,1.6,1.2)$. Ideal $K=(1.184,0.987,0.395)$, giving order $A>B>C$. With $\gamma$, $K=(1.184,1.579,0.474)$, giving order $B>A>C$. The ordering sets which species count as lighter or heavier than the keys and whether LK and HK are adjacent (`:245-262`).

Arithmetic checked with plain `python3` (no PharmaPy import).

## Risks and open questions

Per the experiment rules, the reviewer checklist from the template is left out.

- Mixed model inside one object: `get_alpha` pairs an ideal bubble T (`:199`) with non-ideal K (`:201-203`). The feed volatility order uses ideal K throughout (`:237-240`). Steady plate VLE passes the model (`:699-700`); the dynamic residual and outputs do not (`:1234`, `:1418`).
- With the default `gamma_model='ideal'` (`:33`, `:619`, `:943`), every site gives the same K, so the issue shows up only for `'UNIFAC'`/`'UNIQUAC'`.
- Open: whether `UNIFAC_DMD` (`ThermoModule.py:1164`) and `UNIQUAC` (`:915`) accept `temp` of shape `(N,)` with `x_liq` of shape `(N, n)` as the dynamic sites would supply. The docstring states the requirement (`:875-879`) but the model bodies were not traced.
- Open (adjacent, outside the issue's three items): `VaporPhase.getDewPoint` passes the vapor composition `mole_frac` (y) as the positional `x_liq` of `getKeqVLE` (`Phases.py:1276-1277`, `:1287-1288`). With a non-ideal model, $\gamma$ is then evaluated at $y$, while the textbook $\gamma_i$ depends on the liquid $x$.
- Open: whether the property databases hold Antoine constants in Pa/K (base-10), as the docstring says (`ThermoModule.py:873`). Data files were not inspected.
- Open: `material_balances` takes K from `self._Inlet` while outputs come from `self.Liquid_1`. Whether both objects always share one database and species order cannot be confirmed statically (`Distillation.py:1234`, `:1418`).
- Open: `global_material_bce(z_feed)` with a time-dependent `z_feed` (`:520-525`) passes no `x_liq` at `:240`, so `getKeqVLE` falls back to `Inlet.mole_frac`. Because no `gamma_model` is passed either, that composition does not affect `k_feed` (`ThermoModule.py:904-905`).

**Evidence** (snapshot `pre/`, commit `1dd85bcf38`): `PharmaPy/Distillation.py` (1-320, 614-870, 938-1460), `PharmaPy/ThermoModule.py` (15-60, 182-215, 800-930), `PharmaPy/Phases.py` (590-700, 1240-1300), `PharmaPy/Commons.py` (66-116), `tests/test_distillation.py` (36-60); commands: `grep`, `sed -n`, `python3 -c` arithmetic.
