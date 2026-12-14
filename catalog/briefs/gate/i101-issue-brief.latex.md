# Issue #101 brief: multi-temperature mass-basis latent heat in `VaporPhase`

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` (blinded; issue text + pre-fix snapshot only) |
| Repository | PharmaPy (snapshot directory `pre/`, no git history) |
| Checkout HEAD | unused; snapshot of commit `281aefc91d` (pre-fix) |
| Base / Merge-base / Head SHAs | base `281aefc91d`; no PR inspected; issue verified upstream on `56c68351` |
| Baseline anchor | none (no `repo-baseline.md`; not created per blinded protocol) |
| Issue / PR links | Issue #101; related #18 and PR #100 (cited by the issue, not inspected) |
| Execution | not run (PharmaPy execution forbidden); static reading + pure numpy/arithmetic mimic of the cited lines |
| CI on head | not applicable |
| Line offsets | issue cites `Phases.py:651-655` and `:732-733`; in this snapshot the same code is at `Phases.py:711-715` and `:791-793` |
| Verdict | Statically confirmed: for array `temp` with `basis='mass'`, `getHeatVaporization` returns `(num_temp, n_sub)` instead of `(num_temp, num_comp)`, and `getEnthalpy` then fails at `np.dot` |

## Plain-language intuition

A `VaporPhase` holds a gas mixture and can report its enthalpy relative to the liquid mixture at a reference temperature: each species is heated as a liquid to `T`, then vaporized at `T`, and the per-species results are averaged with the composition. Some callers ask for this at many temperatures at once (for example a dryer model evaluating every spatial node). A species above its critical temperature cannot be vaporized, so it carries no latent-heat term; the mixture average still runs over all species.

The issue reports that when several temperatures are passed and the answer is wanted per kilogram, the latent-heat table loses the columns of supercritical species instead of keeping them. The table then has fewer columns than there are mass fractions, and the mixture average fails with a shape error. The per-mole path keeps every column and does not fail. Nothing silently wrong is returned on the total-enthalpy path; the call raises.

## Mathematical and code delta

No `repo-baseline.md` exists for this blinded run; equations below are stated directly.

Watson correlation (per species $i$, subcritical $T<T_{c,i}$), J/mol, and mass-basis conversion ($M_i$ in g/mol):

$$
\Delta H_{vap,i}(T)=\Delta H_{vap,i}(T_{ref,i})\left(\frac{T_{c,i}-T}{T_{c,i}-T_{ref,i}}\right)^{0.38},\qquad \Delta\hat h_{vap,i}\,[\text{J/kg}]=\frac{1000\,\Delta H_{vap,i}\,[\text{J/mol}]}{M_i}
$$

Sensible part with $c_{p,i}(T)=\sum_k a_{ik}T^k$ in J/(mol K), and ideal-mixture vapor enthalpy (reference: liquid at `temp_ref`):

$$
H_{sens,i}(T)=\sum_k \frac{a_{ik}}{k+1}\left(T^{k+1}-T_{ref}^{k+1}\right),\qquad h_{mole}=\sum_i x_i\,(H_{sens,i}+\Delta H_{vap,i}),\qquad h_{mass}=\sum_i w_i\,(\hat H_{sens,i}+\Delta\hat h_{vap,i})
$$

$$
h_{mass}=\frac{1000\,h_{mole}}{\bar M},\qquad \bar M=\sum_i x_i M_i
$$

| Quantity | Units / basis | Where (`pre/PharmaPy/...`) |
| --- | --- | --- |
| `self.delta_hvap` | J/mol at `self.tref_hvap` | `Phases.py:707` comment; fixture `tests/test_phases_vapor_mole_conc_basis.py:30` |
| `self.tref_hvap` | K; from `delta_hvap.temp_ref` dict or a top-level `tref_hvap` key | `ThermoModule.py:46-57`; fixture `:31` |
| `self.t_crit` | K, shape `(num_comp,)` | `Phases.py:688`; fixture `:26` |
| `self.mw` | g/mol (code multiplies by 1000 to get per-kg) | `Phases.py:713`, `ThermoModule.py:161,224`; fixture `:25` |
| `cp_liq`, `cp_vapor` | polynomial coefficients, J/(mol·K) | `ThermoModule.py:159,204-218` |
| `getHeatVaporization` output | J/mol (`mole`) or J/kg (`mass`) | `Phases.py:707,713` |
| `getEnthalpy` output | J/kg (`mass`) or J/mol (`mole`) | docstring `Phases.py:741-744` |
| `mass_frac`, `mole_frac` | dimensionless, 1-D `(num_comp,)` in this path | `Phases.py:537-539,747-753` |

Path and branches in `VaporPhase.getHeatVaporization(temp, basis='mass')` (`Phases.py:683-717`):

| Step | Single temperature (`num_temp == 1`) | Multiple temperatures (`num_temp > 1`) |
| --- | --- | --- |
| subcritical set `idx` | `np.where(temp < t_crit)[0]` (`:696`) | union over temps: `np.unique(np.where(temp[:,None] < t_crit)[1])` (`:692-693`) |
| Watson factor | shape `(n_sub,)` (`:701`) | shape `(num_temp, n_sub)` (`:701`) |
| `deltahvap` allocated | zeros `(num_comp,)` (`:697,704`) | zeros `(num_temp, num_comp)` (`:694,704`) |
| fill (J/mol) | `deltahvap[idx] = ...` (`:709`) | `deltahvap[:, idx] = ...` (`:707`) |
| `basis == 'mole'` return | `(num_comp,)`, zeros at supercritical | `(num_temp, num_comp)`, zeros at supercritical |
| `basis == 'mass'` | reassigned to `deltahvap[idx]/mw[idx]*1000` → `(n_sub,)` (`:715`) | reassigned to `deltahvap[:, idx]/mw[idx]*1000` → `(num_temp, n_sub)` (`:713`) |

`VaporPhase.getEnthalpy` (`Phases.py:719-798`) consumes it:

- Fractions: if neither given, uses `self.mass_frac` and `self.mole_frac` (`:747-749`); if only `mole_frac` given, `mass_frac` is derived (`:751`); otherwise `mole_frac` is derived from `mass_frac` and any passed `mole_frac` is overwritten (`:753`).
- `temp=None` falls back to the scalar `self.temp` (`:755-756`, set as `float` at `:588`).
- Sensible split (`:759-785`): `temp > self.t_crit` is an elementwise comparison. For a 1-D `temp`, element `k` of `temp` is compared with component `k` of `t_crit`; `ind_super`/`ind_sub` come from those positions (`:760-761`). Supercritical species use `cp_vapor` (`:765-767`), subcritical use `cp_liq` (`:770-772`); with none supercritical, all use `cp_liq` (`:783-785`). With `total_h=True` each part is `(num_temp,)` (`ThermoModule.py:233,244`), or a scalar when `num_temp == 1` (`ThermoModule.py:246-247`).
- Latent term (`:788`) then `total_h=True`: `hVap = hSens + np.dot(deltaVap, frac)` with `frac = mass_frac` for `mass` (`:792-793`). With `deltaVap` of shape `(num_temp, n_sub)` and `frac` of shape `(num_comp,)`, `np.dot` needs `n_sub == num_comp`, i.e. it raises whenever any column was dropped.
- `total_h=False`: `hVap = hSens + deltaVap` (`:796`), broadcasting, no `np.dot`.

Conventions a checker needs:

- Species order is JSON key order (`ThermoModule.py:44,87`); every per-species array is indexed by it.
- `temp` may be a Python float or a 1-D array; `getHeatVaporization` wraps it with `np.atleast_1d` (`:687`). No input or attribute is mutated in place on this path.
- Strict inequalities: a species with `T == Tc` is in neither `ind_super` nor `ind_sub` (`:760-761`) and is excluded from `idx` (`:693,696`).
- Multi-temperature `idx` is a union: a species subcritical at one requested temperature but supercritical at another stays in `idx`, the Watson base goes negative, `**0.38` gives NaN, and `ValueError` is raised at `:702-703`. So the issue's trigger requires each species to be on the same side of `Tc` for all temperatures.
- Defaults: `basis='mass'` in both functions (`:683,720`), `temp_ref=298.15`, `total_h=True` (`:719-720`).

## Compact trace

Made-up asymmetric case (illustrative, not the issue's fixture, which is not given): two species, order `[A, B]`.

```text
Tc = [600, 720] K   Tref_hvap = [300, 380] K   ΔHvap(Tref) = [30000, 45000] J/mol
MW = [32, 120] g/mol   w = [0.3, 0.7]   temp = [640, 690] K
A is supercritical at both temps; B is subcritical at both.
idx (:693)            = [1]                       (only B)
Watson B              = (80/340)^0.38, (30/340)^0.38 = 0.57705, 0.39751
mole basis (:707)     = [[0, 25967.18], [0, 17887.79]] J/mol     shape (2, 2)
mass basis (:713)     = [[216393.13], [149064.89]]   J/kg       shape (2, 1)
np.dot(mass, w) (:793) → ValueError: shapes (2,1) and (2,) not aligned
Line :759 pairing: temp > Tc → [640>600, 690>720] = [True, False]
  → ind_super = [0], ind_sub = [1] (coincides with the physical split here)
```

Textbook latent contribution for scale (same inputs, all species weighted):

$$
\sum_i w_i\,\Delta\hat h_{vap,i}=0.7\times[216393.13,\ 149064.89]=[151475.19,\ 104345.42]\ \text{J/kg}
$$

$$
x=[0.61644,\ 0.38356],\quad \bar M=65.753\ \text{g/mol},\quad \sum_i x_i\,\Delta H_{vap,i}=[9960.01,\ 6861.07]\ \text{J/mol}\ \Rightarrow\ \times\frac{1000}{\bar M}=[151475.19,\ 104345.42]\ \text{J/kg}
$$

So the mole branch yields a latent term consistent with the mass identity, while the mass branch produces about $1.5\times10^{5}$ J/kg of latent enthalpy per temperature that never reaches the result because the call raises. The numbers were reproduced with plain numpy mimicking `:687-715` (no PharmaPy import).

## Risks and reviewer checklist

Risks and sibling exposure (static observations, not fixes):

- Single-temperature sibling: the `num_temp == 1` mass branch at `:715` uses the same `idx` subsetting, so `deltaVap` is `(n_sub,)`; with any supercritical species, `np.dot` at `:793` against a `(num_comp,)` fraction vector also mismatches. The issue scopes itself to multi-temperature; whether this sibling is in scope is not stated.
- Direct caller depending on the reduced shape: `Drying_Model.py:537-538` calls `getHeatVaporization(temp_sol, basis='mass')` with a vector of node temperatures and multiplies by `dry_rate[:, self.idx_volatiles]` (`Drying_Model.py:568-570`), where `idx_volatiles` excludes user-named `supercrit_names` (`Drying_Model.py:123-126,633`). That product currently assumes the `(num_nodes, n_sub)` shape.
- `total_h=False` with a supercritical species: `np.concatenate((sensSuper, sensSub))` joins along axis 0 (`:777`), so rows are stacked rather than species columns; with `num_temp = 2` and one species each side, `[ind_sort]` keeps only the `sensSuper` rows (numpy mimic). This interacts with the latent shape at `:796` but is outside the issue's stated scope.
- Model choice: supercritical species use `cp_vapor` from `temp_ref` with no phase-change term, while the docstring states a liquid reference state (`:721-722`); this is the current model, not part of the issue.
- Mole-basis callers (`Evaporators.py:129,299,697`, `Extractors.py:254`) do not take the mass branch.

Open questions (not resolvable statically):

- The issue's `phase` fixture is not given; a supercritical species on the `getEnthalpy` path needs `cp_vapor` (`:765-767`, `ThermoModule.py:207-208`), which the repo's two-species test fixture (`tests/test_phases_vapor_enthalpy.py:9-28`) does not define.
- Whether `temp > self.t_crit` at `:759` is intended for 1-D `temp` (elementwise temperature-to-component pairing); with `num_temp ≠ num_comp` (both > 1) it would raise a broadcast error before `getHeatVaporization` is reached.
- Whether the issue's PR #100 head differs from this snapshot beyond the observed +60 line offset.

Reviewer checkboxes are intentionally omitted: this blinded brief must not propose checks or tests.

**Evidence** (snapshot `281aefc91d`, static):

- `pre/PharmaPy/Phases.py:508-798` (VaporPhase), `pre/PharmaPy/ThermoModule.py:14-257`
- `pre/PharmaPy/Drying_Model.py:110-130,505-575,625-640`; `pre/PharmaPy/Evaporators.py:126-132`; `pre/PharmaPy/Extractors.py:250-258`
- `pre/tests/test_phases_vapor_enthalpy.py`, `pre/tests/test_phases_vapor_mole_conc_basis.py:1-60`, `pre/data/evaporator/props_nitrogen.json`
- `python3 -I -c` numpy mimic of `Phases.py:687-715,759-777` with the toy numbers above
