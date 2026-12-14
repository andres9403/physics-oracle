# Fix brief: issue #101 / PR #175 (VaporPhase mass-basis latent heat keeps all species columns)

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `patch` (diff file + pre/post source snapshots) |
| Repository | PharmaPy (snapshots only, no git history) |
| Checkout HEAD | unused; snapshots `pre/` and `post/` read directly |
| Base / Head SHAs | pre `281aefc91d` $\to$ post `280791133c` (merge-base not available) |
| Baseline anchor | none; no `repo-baseline.md` used or created (task rule), conventions given inline |
| Issue / PR | issue #101, PR #175 `fix/issue-101-vapor-latent-heat-shape` |
| Execution | not run (task rule); static reading + pure-arithmetic check used |
| CI on head | not checked |
| Verdict | Mainly a crash fix for a component-axis (indexing/pairing) defect. Each latent-heat value is unchanged. Results change only where NumPy broadcasting used to hide a misalignment. |

## Plain-language intuition

`VaporPhase.getHeatVaporization` returns each species' latent heat. Callers weight it by mass fractions or pair it with per-species drying rates. Before the fix, on a mass basis, the function silently dropped the columns of species that are supercritical ($T>T_c$). So the result had fewer columns than the composition vector it was later combined with. With a mass-basis mixture enthalpy at several temperatures, that raised a shape error (the issue's reproduction). In the dryer it worked only while "species subcritical by $T_c$" happened to equal "species the user declared volatile".

After the fix, supercritical species keep a column of zeros, so the mass result has the same shape as the mole result. The dryer now picks the volatile columns by index instead of relying on that coincidence. For the usual dryer setup (carrier such as N2 with $T_c$ far below the cake temperature), the numbers are bitwise unchanged. They change only in unusual setups where broadcasting used to let a mismatch through.

## Mathematical and code delta

No `repo-baseline.md` exists for this brief. The conventions it needs are listed at the end of this section.

**Hunk inventory** (the diff file holds source hunks only; test files also differ between the snapshots but are not in the diff and are not inventoried):

| # | Hunk (post lines) | What changes | Tag | Changes numbers for inputs that ran? |
| --- | --- | --- | --- | --- |
| H1 | `Drying_Model.py` Notes, post `Drying_Model.py:516-518` | docstring text | docs | no |
| H2 | `Drying_Model.py` energy balance, post `Drying_Model.py:569-577` | `np.atleast_2d(latent_heat)[:, idx_volatiles]` before pairing with `dry_rate[:, idx_volatiles]` | physics (pairing) + crash/robustness | only where $S\neq V$ but shapes broadcast (see cases below); identical when $S=V$ |
| H3 | `Phases.py` docstring, post `Phases.py:684-726` | new docstring; removes two commented-out lines (pre `Phases.py:684-685`) | docs | no |
| H4a | `Phases.py` comments, post `Phases.py:748,750` | `# J/mole` $\to$ `# [J/mol]` | docs | no |
| H4b | `Phases.py` mass branch, pre `Phases.py:711-715` $\to$ post `Phases.py:752-761` | in-place conversion of the columns in `idx`; result keeps full species width | crash/robustness (shape contract) | per-entry values identical; downstream numbers change only through broadcasting (H2 cases; `getEnthalpy(total_h=False)`, see Risks) |

$S$ is the set of species subcritical at every requested temperature (`idx`, pre `Phases.py:693,696`). $V$ is `idx_volatiles`, which is name-based: all species except the declared `supercrit_names` (pre `Drying_Model.py:123-126,632-635`).

**Governing relations** (per species $j$; unchanged by the fix):

$$
\lambda_{j}^{\text{mol}}(T)=\begin{cases}\Delta H_j(T_{\text{ref},j})\left(\dfrac{T_{c,j}-T}{T_{c,j}-T_{\text{ref},j}}\right)^{0.38} & T<T_{c,j}\\[4pt] 0 & T\ge T_{c,j}\end{cases}\quad[\text{J/mol}],\qquad \lambda_{j}^{\text{mass}}=\frac{1000\,\lambda_{j}^{\text{mol}}}{M_j}\quad[\text{J/kg}]
$$

$$
\Lambda^{\text{mass}}=\sum_j w_j\,\lambda_j^{\text{mass}},\qquad \Lambda^{\text{mol}}=\sum_j x_j\,\lambda_j^{\text{mol}}
$$

$$
Q_{\text{lat}}(z)=\sum_{j\in V}\dot r_j(z)\,\lambda_j^{\text{mass}}\big(T_s(z)\big)\ [\text{J/m}^3/\text{s}],\qquad \frac{dT_s}{dt}=\frac{-Q_{\text{lat}}+h\,a\,(T_g-T_s)-q_{\text{loss}}}{\rho_s(1-\varepsilon)c_s+\varepsilon\,S_{\text{sat}}\,c_l\,\rho_l}
$$

Code: Watson at post `Phases.py:742`; mole fill at post `Phases.py:747-750`; mass conversion at post `Phases.py:758-761`; mixture dot at post `Phases.py:839`; $Q_{\text{lat}}$ and $dT_s/dt$ at post `Drying_Model.py:575-581`. Units come from code comments: `delta_hvap` [J/mol] (pre `Phases.py:707`), $M_j$ [g/mol] (pre `Drying_Model.py:217`), `dry_rate` [kg/m³/s] (pre `Drying_Model.py:492-493,358-360`).

**Quantity before / after** (`getHeatVaporization(temp, basis='mass')`):

| | Pre (pre `Phases.py:713,715`) | Post (post `Phases.py:758-761`) |
| --- | --- | --- |
| Units / basis | J/kg, each entry divided by its own `mw[idx]` | J/kg, identical arithmetic on the same entries |
| Shape, $N>1$ temps | $(N,\lvert S\rvert)$, columns = sorted $S$ | $(N,n)$, zeros in columns not in $S$ |
| Shape, 1 temp | $(\lvert S\rvert,)$ | $(n,)$ |
| Mole basis | already $(N,n)$ / $(n,)$ (pre `Phases.py:704-709`) | unchanged |

**Dryer pairing before / after:** pre `Drying_Model.py:568-570` multiplies `dry_rate[:, V]` (shape $(N,\lvert V\rvert)$) by the narrowed $(N,\lvert S\rvert)$ array by position. Post `Drying_Model.py:573-577` pairs column $j$ with column $j$. Cases:

- $S=V$ (both sorted ascending, `np.unique` and the list comprehension): identical values and pairing $\Rightarrow$ no change.
- $\lvert V\rvert=1<\lvert S\rvert$ (a declared non-condensable is subcritical by $T_c$): pre broadcasts, so $Q_{\text{lat}}=\dot r_v\sum_{j\in S}\lambda_j$. Post gives $\dot r_v\lambda_v$.
- $\lvert S\rvert=1<\lvert V\rvert$: pre applies the one $\lambda$ to every volatile. Post gives zero latent heat to the volatiles outside $S$.
- $\lvert S\rvert=\lvert V\rvert$ with $S\neq V$: pre pairs $\dot r_j$ with another species' $\lambda$. Post pairs each species with its own value.
- Any other combination raised a shape error before the fix and runs now (robustness).

**Category:** indexing/pairing (component-axis alignment), primary. A per-species array was shortened to a subset and then combined by position with full-width or differently chosen vectors. It is not a units or basis error: each entry was already divided by its own $M_j$ (pre `Phases.py:713`), and mass versus mole fractions were chosen correctly (pre `Phases.py:792`). The issue's label "shape/basis" overstates the basis part. The physical consequence in the broadcast cases is a conservation-type error: the wrong latent power enters the condensed-phase energy balance. That is secondary, and follows from the pairing error.

**Is the fix exact?** For `getHeatVaporization`, yes, within its stated domain. Post `Phases.py:752-761` reproduces Watson plus the mass conversion for every $j\in S$ and returns the limit value $0$ for supercritical species, which is continuous at $T=T_c$ because the Watson factor goes to $0$ there. No clips, new guards or default changes were added. The NaN guard (post `Phases.py:743-744`) and the default `basis='mass'` are unchanged. The fix is limited, not approximate:

- A species that is subcritical at some temperatures and supercritical at others still raises (post `Phases.py:712-719,742-744`), so per-temperature switching is not implemented.
- H2 is a bundled semantic change. Dryer pairing now follows the name-based $V$ instead of the $T_c$-based $S$. That excludes declared non-condensables even when $T_c$ says they are subcritical, and it gives zero $\lambda$ to a volatile that is supercritical at every node while its `dry_rate` stays non-zero.

**Conventions:**

- Species axis = order of the thermo JSON. One `Vapor_1` and `Liquid_1` species list is shared, so `num_y_gas` $=\lvert V\rvert+\lvert\text{supercrit}\rvert$ (pre `Drying_Model.py:637`).
- `temp` arrays are independent temperatures (nodes), not one temperature per species (post `Phases.py:694-698`).
- `getEnthalpy` still compares `temp > t_crit` elementwise (post `Phases.py:805-806`). Multi-temperature calls therefore need $N=n$.
- Dryer layout assumes the non-condensables come last: `xliq_extended` appends zeros (pre `Drying_Model.py:540-541`) and `x_liq[:, -2] = 0` (pre `Drying_Model.py:323`). The fix does not touch this.

## Compact trace

Illustrative made-up numbers (not from a dataset). Two species: 0 = solvent (volatile), 1 = carrier listed in `supercrit_names` but with $T_c$ above the cake temperature. This is the $\lvert V\rvert=1<\lvert S\rvert$ case, where the pre-fix code ran without error.

| $j$ | $M$ [g/mol] | $T_c$ [K] | $\Delta H(T_{\text{ref}})$ [J/mol] | $T_{\text{ref}}$ [K] |
| --- | --- | --- | --- | --- |
| 0 | 60.10 | 521.3 | 44150 | 355.4 |
| 1 | 44.01 | 304.1 | 15870 | 248.6 |

Nodes $T_s=[296.2,\ 301.7]$ K; $\dot r_0=[0.0137,\ 0.0089]$ kg/m³/s; $V=[0]$; $S=\{0,1\}$.

$$
\text{node 0: }\left(\tfrac{521.3-296.2}{521.3-355.4}\right)^{0.38}=1.12295,\quad \left(\tfrac{304.1-296.2}{304.1-248.6}\right)^{0.38}=0.47672
$$

$$
\lambda^{\text{mass}}_{\text{node 0}}=\left[\tfrac{49578.3}{60.10}\cdot 1000,\ \tfrac{7565.6}{44.01}\cdot 1000\right]=[824930,\ 171907]\ \text{J/kg},\qquad \lambda^{\text{mass}}_{\text{node 1}}=[817212,\ 109314]\ \text{J/kg}
$$

$$
Q^{\text{pre}}_{\text{lat}}=[0.0137(824930+171907),\ 0.0089(817212+109314)]=[13656.7,\ 8246.1]\ \text{J/m}^3/\text{s}
$$

$$
Q^{\text{post}}_{\text{lat}}=[0.0137\cdot 824930,\ 0.0089\cdot 817212]=[11301.5,\ 7273.2]\ \text{J/m}^3/\text{s},\qquad Q^{\text{pre}}/Q^{\text{post}}=[1.208,\ 1.134]
$$

So latent cooling was overstated by 20.8 % and 13.4 %. In the same setup `getHeatVaporization(T_s, 'mass')` returns pre shape $(2,2)$ with columns $[0,1]$ and post shape $(2,2)$ with the same values, so the function output is unchanged. The difference comes only from H2 selecting $V$. A typical order `[solvent, N2 (Tc ≈ 126 K), water]` gives $S=V=[0,2]$ and identical numbers before and after.

## Risks and open questions

- Exposure: inside the repo, mass-basis `getHeatVaporization` is consumed only by the dryer (pre `Drying_Model.py:537-538`) and by `VaporPhase.getEnthalpy` (pre `Phases.py:788`). Every in-repo `VaporPhase.getEnthalpy` call found uses `basis='mole'` (e.g. pre `Evaporators.py:129-130,299,697`, pre `Extractors.py:253-254`). Outside the dryer, the change therefore mainly reaches direct user calls.
- `getEnthalpy(total_h=False)` with a supercritical species: the sensible part is assembled by `np.concatenate` along axis 0 (post `Phases.py:823`; per-call shape $(N,k)$ from pre `ThermoModule.py:216-220,250-256`). By static reading, a single-temperature, 2-species case returned $(2,1)$ before the fix (the one $\lambda$ broadcast onto both species) and returns $(2,2)$ after it. The mole basis already behaved like the post-fix mass basis there. This path looks pre-existing and broken. Not executed.
- Open: should a "volatile" that is supercritical at every node keep a non-zero `dry_rate` while getting $\lambda=0$ (post `Drying_Model.py:573-577`)? Or should it be excluded upstream?
- Open: is excluding a declared non-condensable that is subcritical by $T_c$ the intended model? Before the fix its latent heat was counted, by accident, only in the broadcast case.
- Open: mixed sub/supercritical across nodes still raises (post `Phases.py:742-744`). Whether any real dryer run reaches this cannot be settled statically.
- Not verified: actual thermo JSON values for real species and whether any shipped example hits a broadcast case. No CI or execution evidence.

**Evidence:** `issue-101.md`; `i101.diff`; pre and post `PharmaPy/Phases.py` (VaporPhase 560-853), `PharmaPy/Drying_Model.py` (1-140, 200-260, 300-375, 420-700), pre `PharmaPy/ThermoModule.py` (20-80, 143-256, 530-560); pre `Evaporators.py` / `Extractors.py` call sites; post test-file diffs (read only). Commands: `diff` pre vs post, `grep` for call sites, one `python3 -I` arithmetic check (no PharmaPy import) for the trace numbers and NumPy broadcast shapes.
