# Fix brief: issue #101 / PR #175 (VaporPhase mass-basis latent heat keeps all species columns)

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `patch` (diff file + pre/post source snapshots) |
| Repository | PharmaPy (snapshots only, no git history) |
| Checkout HEAD | unused; snapshots `pre/` and `post/` read directly |
| Base / Head SHAs | pre `281aefc91d` → post `280791133c` (merge-base not available) |
| Baseline anchor | none; no `repo-baseline.md` used or created (task rule), conventions given inline |
| Issue / PR | issue #101, PR #175 `fix/issue-101-vapor-latent-heat-shape` |
| Execution | not run (task rule); static reading + pure-arithmetic check used |
| CI on head | not checked |
| Verdict | Mainly a crash fix for a component-axis (indexing/pairing) defect. Each latent-heat value is unchanged. Results change only where NumPy broadcasting used to hide a misalignment. |

## Plain-language intuition

`VaporPhase.getHeatVaporization` returns each species' latent heat. Callers weight it by mass fractions or pair it with per-species drying rates. Before the fix, on a mass basis, the function silently dropped the columns of species that are supercritical (T above Tc). So the result had fewer columns than the composition vector it was later combined with. With a mass-basis mixture enthalpy at several temperatures, that raised a shape error (the issue's reproduction). In the dryer it worked only while "species subcritical by Tc" happened to equal "species the user declared volatile".

After the fix, supercritical species keep a column of zeros, so the mass result has the same shape as the mole result. The dryer now picks the volatile columns by index instead of relying on that coincidence. For the usual dryer setup (carrier such as N2 with Tc far below the cake temperature), the numbers are bitwise unchanged. They change only in unusual setups where broadcasting used to let a mismatch through.

## Mathematical and code delta

No `repo-baseline.md` exists for this brief. The conventions it needs are listed at the end of this section.

**Hunk inventory** (the diff file holds source hunks only; test files also differ between the snapshots but are not in the diff and are not inventoried):

| # | Hunk (post lines) | What changes | Tag | Changes numbers for inputs that ran? |
| --- | --- | --- | --- | --- |
| H1 | `Drying_Model.py` Notes, post `Drying_Model.py:516-518` | docstring text | docs | no |
| H2 | `Drying_Model.py` energy balance, post `Drying_Model.py:569-577` | `np.atleast_2d(latent_heat)[:, idx_volatiles]` before pairing with `dry_rate[:, idx_volatiles]` | physics (pairing) + crash/robustness | only where S ≠ V but shapes broadcast (see cases below); identical when S = V |
| H3 | `Phases.py` docstring, post `Phases.py:684-726` | new docstring; removes two commented-out lines (pre `Phases.py:684-685`) | docs | no |
| H4a | `Phases.py` comments, post `Phases.py:748,750` | `# J/mole` → `# [J/mol]` | docs | no |
| H4b | `Phases.py` mass branch, pre `Phases.py:711-715` → post `Phases.py:752-761` | in-place conversion of the columns in `idx`; result keeps full species width | crash/robustness (shape contract) | per-entry values identical; downstream numbers change only through broadcasting (H2 cases; `getEnthalpy(total_h=False)`, see Risks) |

S is the set of species subcritical at every requested temperature (`idx`, pre `Phases.py:693,696`). V is `idx_volatiles`, which is name-based: all species except the declared `supercrit_names` (pre `Drying_Model.py:123-126,632-635`).

**Governing relations** (per species j; unchanged by the fix):

```text
Watson:       λ_j,mol(T)  = ΔH_j(Tref_j) · ((Tc_j − T)/(Tc_j − Tref_j))^0.38    for T < Tc_j   [J/mol]
              λ_j,mol(T)  = 0                                                   for T ≥ Tc_j
Mass basis:   λ_j,mass(T) = λ_j,mol(T) / MW_j · 1000        MW in g/mol  →  [J/kg]
Mixture:      Λ_mass = ∑_j w_j · λ_j,mass        Λ_mol = ∑_j x_j · λ_j,mol
Dryer:        Q_lat(z) = ∑_{j∈V} ṙ_j(z) · λ_j,mass(T_s(z))     ṙ in kg/m³/s  →  [J/m³/s]
              dT_s/dt  = (−Q_lat + h·a·(T_g − T_s) − q_loss) / (ρ_s(1−ε)c_s + ε·sat·c_l·ρ_l)
```

Code: Watson at post `Phases.py:742`; mole fill at post `Phases.py:747-750`; mass conversion at post `Phases.py:758-761`; mixture dot at post `Phases.py:839`; Q_lat and dT_s/dt at post `Drying_Model.py:575-581`. Units come from code comments: `delta_hvap` [J/mol] (pre `Phases.py:707`), MW [g/mol] (pre `Drying_Model.py:217`), `dry_rate` [kg/m³/s] (pre `Drying_Model.py:492-493,358-360`).

**Quantity before / after** (`getHeatVaporization(temp, basis='mass')`):

| | Pre (pre `Phases.py:713,715`) | Post (post `Phases.py:758-761`) |
| --- | --- | --- |
| Units / basis | J/kg, each entry divided by its own `mw[idx]` | J/kg, identical arithmetic on the same entries |
| Shape, N > 1 temps | `(N, ∣S∣)`, columns = sorted S | `(N, n)`, zeros in columns not in S |
| Shape, 1 temp | `(∣S∣,)` | `(n,)` |
| Mole basis | already `(N, n)` / `(n,)` (pre `Phases.py:704-709`) | unchanged |

**Dryer pairing before / after:** pre `Drying_Model.py:568-570` multiplies `dry_rate[:, V]` (shape `(N, ∣V∣)`) by the narrowed `(N, ∣S∣)` array by position. Post `Drying_Model.py:573-577` pairs column j with column j. Cases:

- S = V (both sorted ascending, `np.unique` and the list comprehension): identical values and pairing → no change.
- ∣V∣ = 1 < ∣S∣ (a declared non-condensable is subcritical by Tc): pre broadcasts, so Q_lat = ṙ_v · ∑_{j∈S} λ_j. Post gives ṙ_v · λ_v.
- ∣S∣ = 1 < ∣V∣: pre applies the one λ to every volatile. Post gives zero latent heat to the volatiles outside S.
- ∣S∣ = ∣V∣ with S ≠ V: pre pairs ṙ_j with another species' λ. Post pairs each species with its own value.
- Any other combination raised a shape error before the fix and runs now (robustness).

**Category:** indexing/pairing (component-axis alignment), primary. A per-species array was shortened to a subset and then combined by position with full-width or differently chosen vectors. It is not a units or basis error: each entry was already divided by its own MW (pre `Phases.py:713`), and mass versus mole fractions were chosen correctly (pre `Phases.py:792`). The issue's label "shape/basis" overstates the basis part. The physical consequence in the broadcast cases is a conservation-type error: the wrong latent power enters the condensed-phase energy balance. That is secondary, and follows from the pairing error.

**Is the fix exact?** For `getHeatVaporization`, yes, within its stated domain. Post `Phases.py:752-761` reproduces Watson plus the mass conversion for every j ∈ S and returns the limit value 0 for supercritical species, which is continuous at T = Tc because the Watson factor goes to 0 there. No clips, new guards or default changes were added. The NaN guard (post `Phases.py:743-744`) and the default `basis='mass'` are unchanged. The fix is limited, not approximate:

- A species that is subcritical at some temperatures and supercritical at others still raises (post `Phases.py:712-719,742-744`), so per-temperature switching is not implemented.
- H2 is a bundled semantic change. Dryer pairing now follows the name-based V instead of the Tc-based S. That excludes declared non-condensables even when Tc says they are subcritical, and it gives zero λ to a volatile that is supercritical at every node while its `dry_rate` stays non-zero.

**Conventions:**

- Species axis = order of the thermo JSON. One `Vapor_1` and `Liquid_1` species list is shared, so `num_y_gas = ∣V∣ + ∣supercrit∣` (pre `Drying_Model.py:637`).
- `temp` arrays are independent temperatures (nodes), not one temperature per species (post `Phases.py:694-698`).
- `getEnthalpy` still compares `temp > t_crit` elementwise (post `Phases.py:805-806`). Multi-temperature calls therefore need N = n.
- Dryer layout assumes the non-condensables come last: `xliq_extended` appends zeros (pre `Drying_Model.py:540-541`) and `x_liq[:, -2] = 0` (pre `Drying_Model.py:323`). The fix does not touch this.

## Compact trace

Illustrative made-up numbers (not from a dataset). Two species: 0 = solvent (volatile), 1 = carrier listed in `supercrit_names` but with Tc above the cake temperature. This is the ∣V∣ = 1 < ∣S∣ case, where the pre-fix code ran without error.

| j | MW [g/mol] | Tc [K] | ΔH(Tref) [J/mol] | Tref [K] |
| --- | --- | --- | --- | --- |
| 0 | 60.10 | 521.3 | 44150 | 355.4 |
| 1 | 44.01 | 304.1 | 15870 | 248.6 |

Nodes T_s = [296.2, 301.7] K; ṙ_0 = [0.0137, 0.0089] kg/m³/s; V = [0]; S = {0, 1}.

```text
Watson factor (node 0):  j=0: ((521.3−296.2)/(521.3−355.4))^0.38 = 1.12295   j=1: ((304.1−296.2)/(304.1−248.6))^0.38 = 0.47672
λ_mass (node 0):         j=0: 49578.3/60.10·1000 = 824930 J/kg               j=1: 7565.6/44.01·1000 = 171907 J/kg
λ_mass (node 1):         j=0: 817212 J/kg                                    j=1: 109314 J/kg
Pre  Q_lat: (2,1)·(2,2) broadcast, row sum → [0.0137·(824930+171907), 0.0089·(817212+109314)] = [13656.7, 8246.1] J/m³/s
Post Q_lat: (2,1)·(2,1)                    → [0.0137·824930,          0.0089·817212]          = [11301.5, 7273.2] J/m³/s
Pre / post = [1.208, 1.134]  →  latent cooling overstated by 20.8 % and 13.4 %
```

In the same setup `getHeatVaporization(T_s, 'mass')` returns pre shape `(2, 2)` with columns [0, 1] and post shape `(2, 2)` with the same values, so the function output is unchanged. The difference comes only from H2 selecting V. A typical order `[solvent, N2 (Tc ≈ 126 K), water]` gives S = V = [0, 2] and identical numbers before and after.

## Risks and open questions

- Exposure: inside the repo, mass-basis `getHeatVaporization` is consumed only by the dryer (pre `Drying_Model.py:537-538`) and by `VaporPhase.getEnthalpy` (pre `Phases.py:788`). Every in-repo `VaporPhase.getEnthalpy` call found uses `basis='mole'` (e.g. pre `Evaporators.py:129-130,299,697`, pre `Extractors.py:253-254`). Outside the dryer, the change therefore mainly reaches direct user calls.
- `getEnthalpy(total_h=False)` with a supercritical species: the sensible part is assembled by `np.concatenate` along axis 0 (post `Phases.py:823`; per-call shape `(N, k)` from pre `ThermoModule.py:216-220,250-256`). By static reading, a single-temperature, 2-species case returned `(2,1)` before the fix (the one λ broadcast onto both species) and returns `(2,2)` after it. The mole basis already behaved like the post-fix mass basis there. This path looks pre-existing and broken. Not executed.
- Open: should a "volatile" that is supercritical at every node keep a non-zero `dry_rate` while getting λ = 0 (post `Drying_Model.py:573-577`)? Or should it be excluded upstream?
- Open: is excluding a declared non-condensable that is subcritical by Tc the intended model? Before the fix its latent heat was counted, by accident, only in the broadcast case.
- Open: mixed sub/supercritical across nodes still raises (post `Phases.py:742-744`). Whether any real dryer run reaches this cannot be settled statically.
- Not verified: actual thermo JSON values for real species and whether any shipped example hits a broadcast case. No CI or execution evidence.

**Evidence:** `issue-101.md`; `i101.diff`; pre and post `PharmaPy/Phases.py` (VaporPhase 560-853), `PharmaPy/Drying_Model.py` (1-140, 200-260, 300-375, 420-700), pre `PharmaPy/ThermoModule.py` (20-80, 143-256, 530-560); pre `Evaporators.py` / `Extractors.py` call sites; post test-file diffs (read only). Commands: `diff` pre vs post, `grep` for call sites, one `python3 -I` arithmetic check (no PharmaPy import) for the trace numbers and NumPy broadcast shapes.
