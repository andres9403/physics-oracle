# Issue #177 brief: `VaporPhase.getEnthalpy` per-species branch joins on the wrong axis

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` |
| Repository | PharmaPy (snapshot directory `pre/`, no git metadata) |
| Checkout HEAD | unused; snapshot of commit `71ef40544b` (pre-fix code) |
| Base / Merge-base / Head SHAs | base `71ef40544b`; no PR, no head |
| Baseline anchor | none (no `repo-baseline.md` used, by experiment rule) |
| Issue / PR links | Issue #177 (refs #101, #175, #178) |
| Line-number drift | Issue cites `281aefc`; in the snapshot `getEnthalpy` starts at `Phases.py:817`, not `:719` (offset +98, not the "about 39" the issue predicts) |
| Execution | not run (experiment rule); static reading + pure arithmetic/numpy-on-typed-arrays check used |
| CI on head | n/a |
| Verdict | The code path described in the issue is present in the snapshot exactly as described; the axis mismatch is confirmed statically |

## Plain-language intuition

A vapor phase in PharmaPy (e.g. the headspace of an evaporator or dryer) can hold a condensable solvent plus a permanent gas such as nitrogen. Its enthalpy is measured from a liquid reference at `temp_ref`: a condensable species is heated as a liquid and then vaporized, while a species above its critical temperature cannot be liquid, so it is heated with its vapor heat capacity and gets no latent heat. The method can return either the mixture total (`total_h=True`, the default) or one enthalpy per species (`total_h=False`).

The issue says that when the mixture has some supercritical and some subcritical species, the per-species option splits the species into two groups, computes each group, and then glues the two pieces together along the temperature axis instead of the species axis. Depending on the group sizes this either crashes or returns a square array in which some entries add one species' latent heat to another species' sensible heat. The total-enthalpy option and all-subcritical / all-supercritical mixtures do not take this branch. The issue states that no in-package caller currently requests `total_h=False` on a vapor phase (verified below), so the exposure is the public API.

## Mathematical and code delta

No repo baseline card is used; equations below are stated directly from the snapshot.

### Physical target (per species i, molar basis)

$$
c_{p,i}(T)=\sum_k a_{i,k}\,T^k\quad[\text{J mol}^{-1}\text{K}^{-1}],\qquad S_i(T)=\int_{T_\text{ref}}^{T}c_{p,i}\,dT=\sum_k \frac{a_{i,k}}{k+1}\left(T^{k+1}-T_\text{ref}^{k+1}\right)\quad[\text{J mol}^{-1}]
$$

$$
\Delta H_{\text{vap},i}(T)=\Delta H_{\text{vap},i}(T_{\text{ref,hvap}})\left(\frac{T_{c,i}-T}{T_{c,i}-T_{\text{ref,hvap}}}\right)^{0.38}\quad[\text{J mol}^{-1}]\ \text{(Watson)}
$$

$$
h_i(T)=\begin{cases}S_i(T;\,c_{p,\text{liq}})+\Delta H_{\text{vap},i}(T) & \text{subcritical, } T<T_{c,i}\\ S_i(T;\,c_{p,\text{vapor}}) & \text{supercritical, } T>T_{c,i}\ \text{(latent term}=0)\end{cases}
$$

$$
h_i^{\text{mass}}=\frac{1000\,h_i}{M_i}\ [\text{J kg}^{-1}],\ M_i\ \text{in g mol}^{-1};\qquad H^{\text{mole}}=\sum_i x_i h_i,\qquad H^{\text{mass}}=\sum_i w_i h_i^{\text{mass}}
$$

### Units and basis on the path

| Quantity | Units / basis | Where (snapshot) |
| --- | --- | --- |
| `temp`, `temp_ref`, `t_crit`, `tref_hvap` | K; `temp_ref` default 298.15 | `Phases.py:817`, `:792`, `:794` |
| `mw` | g/mol (mass = moles·mw/1000 kg) | `Phases.py:672` |
| `cp_liq`, `cp_vapor` | polynomial coefficients in T, giving J/(mol·K); rows padded with zeros to equal length | `ThermoModule.py:203`, `:115-120` |
| sensible integral | J/mol; ÷`mw[idx]`·1000 → J/kg for `basis='mass'` | `ThermoModule.py:259-264`, `:296` |
| `delta_hvap` | J/mol at `tref_hvap`; converted to J/kg by ÷`mw`·1000 on mass basis | `Phases.py:800-802`, `:813` |
| fractions | `mass_frac` (w) and `mole_frac` (x), both resolved before use | `Phases.py:845-851` |
| reference state | docstring: "liquid at t_ref" | `Phases.py:819-820` |

### Call path and shapes (scalar `temp`, n species)

| Step | Code | Shape / behavior |
| --- | --- | --- |
| Split test | `any(temp > self.t_crit)` | `Phases.py:857` |
| Subsets | `ind_super = where(temp > t_crit)`, `ind_sub = where(temp < t_crit)` (strict on both sides) | `Phases.py:858-859` |
| Reorder key | `ind_sort = argsort(concatenate((ind_super, ind_sub)))`, a permutation of species indices, length n | `Phases.py:861` |
| Supercritical sensible | parent `getEnthalpy(..., idx=ind_super, phase='vapor')` | `Phases.py:863-865` |
| Subcritical sensible | parent `getEnthalpy(..., idx=ind_sub, phase='liquid')` | `Phases.py:867-870` |
| Parent, per-species | `integral = np.vstack(list over temps)` → `(num_temp, len(idx))`; returned unsqueezed | `ThermoModule.py:264`, `:294-300` |
| Parent, total | fraction-weighted over its own `idx` subset, squeezed to scalar when one temperature | `ThermoModule.py:266-293` |
| Join, total | `hSens = sensSuper + sensSub` (scalar + scalar) | `Phases.py:872-873` |
| Join, per-species | `hSens = np.concatenate((sensSuper, sensSub))[ind_sort]` (default `axis=0` = temperature axis; `ind_sort` also applied to axis 0) | `Phases.py:875` |
| All supercritical | `hSens = sensSuper` with `idx` = all species ascending | `Phases.py:877-878` |
| No split | parent with `phase='liquid'`, all species | `Phases.py:880-883` |
| Latent | `getHeatVaporization(temp, basis)` → `(n,)` for scalar temp, zeros for supercritical | `Phases.py:780-802` |
| Collect, total | `hSens + np.dot(deltaVap, frac)`, `frac` = w (mass) or x (mole) | `Phases.py:889-891` |
| Collect, per-species | `hSens + deltaVap` (NumPy broadcasting) | `Phases.py:893-894` |

Where the issue says code and contract diverge, given $(1,k_1)$ and $(1,k_2)$ sensible blocks ($k_1$ = supercritical count, $k_2$ = subcritical count):

$$
\begin{cases}k_1\neq k_2: & \text{concatenate along axis 0 needs equal column counts}\Rightarrow\texttt{ValueError}\\ k_1=k_2=1\ (n=2): & (2,1)\ \text{after concat; rows permuted by ind\_sort; }+(2,)\ \text{latent}\Rightarrow(2,2),\ \ [r,c]=S_r+L_c\\ \text{contract}: & (1,n),\ \ [0,i]=h_i\ \text{(shape of the non-split path)}\end{cases}
$$

The contract shape is taken from `ThermoModule.py:294-300`.

Conventions: species order is the JSON key order (`ThermoModule.py:88`, `:131`); no inputs are mutated (`frac_to_frac` returns new arrays, `ThermoModule.py:445-461`); defaults `total_h=True`, `basis='mass'` (`Phases.py:818`); `temp=None` uses `self.temp` (`Phases.py:853-854`).

## Compact trace

Issue's own fixture (2 species, `temp = 660 K`, `T_ref = 298.15 K`, mole basis), reproduced by hand: species 0 sensible `35 × 361.85 = 12664.75`; species 1 sensible `150 × 361.85 = 54277.50`; species 1 latent `60000 × (40/350)^0.38 = 26314.08`; so `h = [12664.75, 80591.58] J/mol`. The issue's returned off-diagonals `38978.83 = 12664.75 + 26314.08` and `54277.50` match the broadcasting rule above.

Illustrative asymmetric toy (made-up numbers), with the supercritical species second so `ind_sort` is not the identity:

```text
species        M [g/mol]  T_c [K]  cp_liq  cp_vapor  ΔH_vap @ T_ref,hvap
0 (solvent)    46         514      112     —         42000 J/mol @ 351 K
1 (carrier)    28         126      —       29.1      (supercritical → 0)
T = 330 K, T_ref = 298.15 K, ΔT = 31.85 K

ind_super = [1], ind_sub = [0], ind_sort = argsort([1, 0]) = [1, 0]
S_0 = 112 × 31.85 = 3567.20 J/mol          (cp_liq)
S_1 = 29.1 × 31.85 = 926.835 J/mol         (cp_vapor)
Watson ratio (514−330)/(514−351) = 1.12883; ^0.38 = 1.04713
L_0 = 42000 × 1.04713 = 43979.35 J/mol;  L_1 = 0

concat(axis 0) → [[926.835], [3567.20]];  [ind_sort] → [[3567.20], [926.835]]   (2,1)
+ deltaVap [43979.35, 0] → returned (2,2):
    [[47546.55,  3567.20],
     [44906.18,   926.835]]
physical per-species target (1,2): [[47546.55, 926.835]]  J/mol
```

Discrepancy: shape `(2,2)` vs `(1,2)`; diagonal entries equal the target; `[0,1]` is species 0 sensible without its latent heat (labelled as species 1); `[1,0]` is carrier sensible plus solvent latent, `44906.18` vs either correct value (`926.835` or `47546.55`), i.e. it contains 43979.35 J/mol of another species' latent heat. On `basis='mass'` the same pattern holds with per-species J/kg: target `[1033620.58, 33101.25]`, `[1,0]` becomes `33101.25 + 956072.75 = 989174.00 J/kg`.

Numpy check on typed arrays: with $k_1=k_2=2$ (four species), `concatenate` gives `(2, 2)` and indexing axis 0 with `ind_sort` (values up to 3) raises `IndexError`. So the silent case appears limited to $k_1=k_2=1$ for a scalar `temp`; see open questions.

## Risks and open questions

- Silent path: only the 1-supercritical + 1-subcritical case returns without error (scalar `temp`); the issue's "equal subset sizes" wording is broader than what static/numpy-semantics reasoning supports ($k_1=k_2\geq 2$ gives `IndexError`, not silent output).
- Unequal subsets (e.g. 3 species, 1 + 2) raise `ValueError` in `np.concatenate`, on both bases; the latent term is never reached.
- `total_h=True` (`Phases.py:873`) adds two scalars, each already weighted by the fractions of its own subset (`ThermoModule.py:272-288`); this branch has no axis join. All ten vapor call sites in `Evaporators.py` (`:129`, `:299`, `:697`, `:875`, `:1141`, `:1535`, `:1544`, `:1685`, `:1932`) and `Extractors.py:254` use the default `total_h=True`; the `total_h=False` calls are `Reactors.py:1091` on `self.Liquid_1` and `:1110-1111` on `self.Inlet` (class of the inlet not verified here; the issue says liquid), and `LiquidPhase.getEnthalpy` (`Phases.py:421-435`) has no split.
- Existing test `tests/test_phases_vapor_enthalpy.py:64-71` covers `total_h=False` only at 350 K with no supercritical species, so it never enters the split; it does fix the expected per-species shape as `atleast_2d`, i.e. `(1, n)`.

Open questions (not resolvable statically):

1. Reference-state convention: the docstring says "liquid at t_ref" (`Phases.py:819-820`), yet supercritical species are integrated with `cp_vapor` from `temp_ref` with no latent term (`Phases.py:863-865`, `:797`), i.e. effectively a vapor reference for those species. Whether a checker should treat this as intended is a modelling choice not documented in the code.
2. A species with `temp == t_crit` exactly falls in neither `ind_super` nor `ind_sub` (`Phases.py:858-859`) and gets zero latent (`Phases.py:789`); behavior in that case is undocumented.
3. Array `temp` (several temperatures): `temp > self.t_crit` at `Phases.py:857-858` compares a `(num_temp,)` array against `(n,)`, which only broadcasts when the lengths match or one is 1; this is the separate issue #178 and is not analyzed here.
4. Whether the intended per-species return shape for a scalar `temp` is `(1, n)` or `(n,)` is not stated in the docstring (`Phases.py:832-843`); `(1, n)` is inferred from the non-split path and the existing test.

Evidence (snapshot `71ef40544b`, read-only):

- Files: `PharmaPy/Phases.py:405-436, 560-966`; `PharmaPy/ThermoModule.py:1-300, 445-461`; `tests/test_phases_vapor_enthalpy.py`; `data/evaporator/props_nitrogen.json`; caller lines in `Evaporators.py`, `Extractors.py`, `Reactors.py` via grep.
- Commands: `python3 -I` arithmetic for both traces and a numpy concatenate/index check on typed arrays (no PharmaPy import).
