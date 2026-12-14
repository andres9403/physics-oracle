# Issue #18 brief: VaporPhase mass-basis enthalpy weights latent heat by mole fraction

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` |
| Repository | PharmaPy (process simulator, Python), static snapshot directory `brief-i18/PharmaPy/` |
| Checkout HEAD | unused: snapshot has no git history; stated by requester to be commit `1c3a046fce` (not independently verifiable) |
| Base / Merge-base / Head SHAs | base = `1c3a046fce` (pre-fix snapshot); no PR, no head |
| Baseline anchor | none: no `repo-baseline.md` card for this run (by instruction) |
| Issue / PR links | Issue #18 (local copy `issue-18.md`); no PR |
| Execution | not run (PharmaPy execution excluded by instruction); static reading + pure-arithmetic check used |
| CI on head | not applicable |
| Verdict | Statically confirmed: with `basis='mass'` and `total_h=True`, `VaporPhase.getEnthalpy` adds per-species latent heats in J/kg weighted by mole fractions (`Phases.py:730`), while the sensible term is mass-fraction weighted |

## Plain-language intuition

A vapor stream leaving an evaporator or condenser carries energy. To close an energy balance, the simulator asks the vapor phase for its enthalpy, either per mole of mixture (J/mol) or per kilogram of mixture (J/kg). PharmaPy builds this enthalpy as "heat the pure liquid from a reference temperature, then vaporize it": a sensible part plus a latent part, summed over the species in the mixture.

Per-kilogram quantities must be averaged with mass fractions, and per-mole quantities with mole fractions. The issue reports that, on the per-kilogram path, the latent part is averaged with mole fractions instead. When species have similar molar masses this barely matters. When a light species (water, 18 g/mol) is mixed with a heavy one, the result can be off by a factor of about two. The per-mole path and the per-species (unsummed) output are not affected by this report. In this snapshot, every in-repo evaporator/extractor call of `VaporPhase.getEnthalpy` passes `basis='mole'`. The mass basis is the method's default, so any caller that omits `basis` reaches the reported path.

## Mathematical and code delta

No baseline card exists for this run, so the needed repository conventions are stated here. All paths are relative to `PharmaPy/PharmaPy/` in the snapshot. The thermodynamic path per species $i$ starts from the reference state, pure liquid $i$ at $T_\text{ref}$ (`temp_ref`): liquid($T_\text{ref}$) is heated with $c_{p,L,i}$ to liquid($T$), then vaporized with $L_i(T)$ to vapor($T$).

$$
s_i(T)=\int_{T_\text{ref}}^{T} c_{p,L,i}\,d\tau=\sum_k \frac{a_{ik}}{k+1}\left(T^{k+1}-T_\text{ref}^{k+1}\right)\ \left[\text{J mol}_i^{-1}\right],\qquad c_{p,L,i}=\sum_k a_{ik}T^k
$$

$$
L_i(T)=\Delta H_i\left(\frac{T_{c,i}-T}{T_{c,i}-T_{h,i}}\right)^{0.38}\ (T<T_{c,i}),\qquad \Delta H_i=\texttt{delta\_hvap}\text{ at }T_{h,i}=\texttt{tref\_hvap}
$$

$$
\hat s_i=\frac{1000\,s_i}{M_i},\quad \hat L_i=\frac{1000\,L_i}{M_i}\ \left[\text{J kg}_i^{-1}\right],\qquad \bar M=\sum_j x_jM_j,\quad w_i=\frac{x_iM_i}{\bar M},\quad x_i=\frac{w_i/M_i}{\sum_j w_j/M_j}
$$

For the textbook ideal mixture (no excess enthalpy), with $M_i$ in g/mol:

$$
\tilde h_V=\sum_i x_i\,(s_i+L_i)\ [\text{J/mol}],\qquad \hat h_V=\sum_i w_i\,(\hat s_i+\hat L_i)=\frac{1000\,\tilde h_V}{\bar M}\ [\text{J/kg}]
$$

What the code returns now (all species subcritical, scalar $T$):

$$
\begin{cases}
h=\sum_i x_is_i+\sum_i x_iL_i\ [\text{J/mol}] & \text{basis=mole, total-h=True}\\
h=\sum_i w_i\hat s_i+\sum_i x_i\hat L_i\ [\text{J/kg}] & \text{basis=mass, total-h=True (reported mismatch)}\\
h_i=s_i+L_i\ \text{or}\ \hat s_i+\hat L_i & \text{total-h=False, per species, no weighting}
\end{cases}
$$

$$
\Delta\hat h=\sum_i (x_i-w_i)\,\hat L_i
$$

On the reported path, this gap vanishes for every composition when all $M_i$ are equal (then $x=w$), and for a single component.

| Step | Code (`file:line`) | Basis / units | What it does now |
| --- | --- | --- | --- |
| Class layout | `Phases.py:506-527` | | `VaporPhase` subclasses `ThermoPhysicalManager` (not `LiquidPhase`); the constructor builds a helper `LiquidPhase` only to derive `mass_frac`, `mole_frac`, `mw_av` |
| Composition resolution | `Phases.py:685-691` | dimensionless | neither given: stored `self.mass_frac`/`self.mole_frac`; only `mole_frac`: `mass_frac` derived; otherwise (including both given) `mole_frac` is recomputed from `mass_frac` |
| Fraction conversion | `ThermoModule.py:401-417` | | $w=xM/(x\cdot M)$, $x=(w/M)/(w\cdot M^{-1})$; 2-D input means one composition per row |
| Default temperature | `Phases.py:693-694` | K | `temp=None` → `self.temp` |
| Supercritical split | `Phases.py:697-718` | | species with $T>T_c$ get vapor-$c_p$ sensible heat from $T_\text{ref}$ (`phase='vapor'`); others liquid $c_p$ |
| Sensible heat (parent) | `ThermoModule.py:195-256` | J/mol → J/kg via $\times 1000/M$ (`:224`, `:252`) | integral shape `(n_T, len(idx))`; `total_h` mass weights `mass_frac[idx]` (`:228-233`), mole weights `mole_frac[idx]` (`:238-244`); one $T$ → scalar (`:246-247`) |
| Latent heat | `Phases.py:623-657` | J/mol (`:647-649`), J/kg (`:651-655`) | Watson exponent 0.38 (`:641`); only species with $T<T_c$ (`idx`, `:633`/`:636`) get a value; NaN guard raises (`:642-643`) |
| Combine | `Phases.py:729-733` | inherits `basis` | `total_h=True`: `hSens + np.dot(deltaVap, mole_frac)` for both bases; `False`: `hSens + deltaVap` |
| Average MW | `Phases.py:225,246` | g/mol | $\bar M=x\cdot M$; `moles = mass/mw_av·1000` (`:229`) |

| Quantity | Source | Units / convention |
| --- | --- | --- |
| `mw` | `doc/online_docs/examples/PharmaPy_guide.rst:24`; `ThermoModule.py:161` | g/mol (the code divides J/mol by `mw` and multiplies by 1000 to get J/kg) |
| `delta_hvap` | guide `:44`; `Phases.py:647` comment | J/mol, latent heat at `tref_hvap` |
| `tref_hvap` | database field, or `ThermoModule.py:46-57` | K; a plain per-compound field (e.g. `"tref_hvap": 378` in the test database), or built from dict-form `delta_hvap` entries |
| `t_crit` | guide | K |
| `cp_liq`, `cp_vapor` | guide; `ThermoModule.py:212-218` | $\text{J mol}^{-1}\text{K}^{-1}$, polynomial $\sum_k a_kT^k$, integrated analytically |
| `temp_ref` | `Phases.py:659,661-662` | K, default 298.15; reference state is liquid at `temp_ref` |
| Return value | docstring `Phases.py:679-682` | J/kg for `basis='mass'` (default), J/mol for `basis='mole'` |

Conventions a checker needs:

- **Species order** is the JSON key order of the compound file (`ThermoModule.py:44,87`; multiple files merge with `dict.update`, `:15-23`). `mw`, `t_crit`, `delta_hvap`, `cp_*`, and the fraction vectors all share this order.
- **`tref_hvap` alignment:** `tests/Flowsheet/data/compound_database.json` stores `tref_hvap` as a plain per-compound field (A: 378 K), loaded like any other property in file order. `ThermoModule.py:49-50` also builds it from dict-form `delta_hvap` entries; a file mixing both forms could misalign it. *(Verifier note: corrected after a static check; the first draft said the test database lacks `tref_hvap`.)*
- **Array shapes (scalar $T$):** `total_h=True` returns a float. `total_h=False` returns shape `(1, n_species)` because the parent `vstack`s (`ThermoModule.py:220`).
- **Latent-heat length depends on basis:** with `basis='mole'`, `deltaVap` has length `n_species` with zeros for supercritical species (`Phases.py:644-649`). With `basis='mass'`, only the subcritical columns `idx` are returned (`:653,655`).
- **Defaults:** `basis='mass'`, `total_h=True`, `temp_ref=298.15` (`Phases.py:659-660`).

## Compact trace

Made-up asymmetric two-species case, all species subcritical, with `temp = temp_ref` so that sensible heat is zero and only the latent term remains. The numbers were checked with plain `python3` arithmetic; PharmaPy was not imported.

Inputs: $M=(18,120)$ g/mol, $\Delta H=(40000,30000)$ J/mol, $T_h=(373.15,400)$ K, $T_c=(647.1,600)$ K, $x=(0.3,0.7)$, $T=T_\text{ref}=350$ K.

$$
\left(\frac{T_c-T}{T_c-T_h}\right)^{0.38}=(1.031307,\ 1.088493),\qquad L(T)=(41252.27,\ 32654.80)\ \text{J/mol}
$$

$$
\bar M=0.3\cdot 18+0.7\cdot 120=89.4\ \text{g/mol},\qquad w=(0.060403,\ 0.939597),\qquad \hat L=(2\,291\,793,\ 272\,123)\ \text{J/kg}
$$

$$
\sum_i x_iL_i=35\,234.04\ \text{J/mol}\ \Rightarrow\ \frac{1000\cdot 35\,234.04}{89.4}=394\,116.8\ \text{J/kg}=\sum_i w_i\hat L_i
$$

$$
\text{as coded (Phases.py:730, basis=mass)}:\ \sum_i x_i\hat L_i=878\,024.3\ \text{J/kg},\qquad \Delta\hat h=\sum_i (x_i-w_i)\hat L_i=483\,907.4\ \text{J/kg}\ (\times 2.228,\ +123\%)
$$

Cross-check against the issue: its equimolar water/heavy (18/100 g/mol) figures, $1.28\times10^6$ vs $5.99\times10^5$ J/kg (+114 %), are reproduced by latent heats of about 40.68 and 30.00 kJ/mol with Watson factor 1 and zero sensible heat. These values were back-solved here; the issue does not state its inputs.

## Risks and reviewer checklist

- **Unaffected paths:** with `basis='mole'`, $x$-weighted J/mol is basis-consistent. With `total_h=False`, nothing is weighted. Both are therefore usable as independent references for the mass total.
- **Mixed reference states:** a supercritical species ($T>T_c$) gets vapor-$c_p$ sensible heat from $T_\text{ref}$ and no latent term. Its implied reference state is therefore vapor at $T_\text{ref}$, not liquid (`Phases.py:703-705`).
- **Mass basis with a supercritical species (static inference):** `deltaVap` has `len(idx) < n_species` entries, while `mole_frac` has `n_species`. The `np.dot` at `Phases.py:730` would then mismatch in shape.
- **$T=T_c$ exactly:** the species falls in neither `ind_super` nor `ind_sub` (strict `>`/`<`, `Phases.py:698-699`). When another species is supercritical, it is dropped from the sensible sum.
- **Vector temperatures:** `getHeatVaporization` supports `(n_T, n_species)` (`:631-634`). However, `any(temp > self.t_crit)` (`:697`) compares `(n_T,)` against `(n_species,)`, which only broadcasts when `n_T` is 1 or `n_species`.
- **Caller exposure:** all `VaporPhase` enthalpy calls found in `Evaporators.py` and `Extractors.py` pass `basis='mole'` (for example `Evaporators.py:131,699,1143`; `Extractors.py:169`). Whether any flowsheet reaches the mass default, for example `MixedPhases.py:37` `phase.getEnthalpy()`, was not established.

- [ ] Check $\hat h(\text{mass})=1000\,\tilde h(\text{mole})/\bar M$ for species with unequal $M_i$, with `temp = temp_ref` to isolate the latent term.
- [ ] Check $\hat h$(`basis='mass'`, `total_h=True`) against $\sum_i w_i\,h_i$(`basis='mass'`, `total_h=False`), taking care over the `(1, n_species)` row shape.
- [ ] Include equal-$M_i$ and single-component controls, where the gap $\sum_i (x_i-w_i)\hat L_i$ must vanish, so the check is not vacuous.
- [ ] Verify the Watson factor (exponent 0.38, `tref_hvap` as $T_h$) and the $\times 1000/M_i$ conversion at $T\neq T_h$.
- [ ] Keep all species subcritical with scalar $T$ unless the supercritical and vector-$T$ conventions above are tested deliberately.
- [ ] Make sure the fixture's database provides `tref_hvap` for every species (plain field or dict-form `delta_hvap`), aligned with species order.

**Evidence** (snapshot of `1c3a046fce`, no git):
- Read: `issue-18.md`; `PharmaPy/Phases.py` (1-15, 98-290, 367-382, 500-806); `PharmaPy/ThermoModule.py` (1-258, 316-325, 379-420).
- Grep and excerpts: `PharmaPy/Evaporators.py`, `PharmaPy/Extractors.py`, `PharmaPy/MixedPhases.py`, `PharmaPy/Streams.py` (enthalpy callers); `doc/online_docs/examples/PharmaPy_guide.rst:15-60`; JSON property files (`mw`, `t_crit`, `delta_hvap`).
- Arithmetic: `python3 -c` with typed-in numbers for the trace and for back-solving the issue's figures (no PharmaPy import).
