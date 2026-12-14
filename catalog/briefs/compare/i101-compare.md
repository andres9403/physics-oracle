# #101: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and the candidates only. It contains no review verdicts or run results. Nothing was run; everything below comes from reading the code.

**Headline:** When latent heats of vaporization are requested per kilogram at several temperatures at once, species above their critical temperature are removed from the table instead of being kept with zero latent heat. The mixture average over all species then fails.

**The error:**

$$
\hat\lambda^{\text{code}}_{k,\cdot}=\underbrace{\Big(\tfrac{1000\,\lambda_{k,i}}{M_i}\Big)_{i\in\mathcal S}}_{\text{should be }\big(\tfrac{1000\,\lambda_{k,i}}{M_i}\big)_{i=1,\dots,N_C}\text{ with }\lambda_{k,i}=0\text{ for }i\notin\mathcal S}
\qquad\Rightarrow\qquad
\sum_{i=1}^{N_C} w_i\,\hat\lambda_{k,i}\ \text{is undefined (length } \lvert\mathcal S\rvert \ne N_C\text{)}
$$

```python
lam = phase.getHeatVaporization(np.array([560., 580.]), basis='mass')
idx = np.unique(np.where(temp < self.t_crit)[1])          # Phases.py:693  subcritical union
deltahvap = np.zeros(delta_shape)                         # Phases.py:704  (num_temp, num_comp)
deltahvap[:, idx] = (watson * self.delta_hvap[idx])       # Phases.py:707  J/mol, full width
if basis == 'mass':                                       # Phases.py:711
    deltahvap = deltahvap[:, idx] / self.mw[idx] * 1000   # Phases.py:713  <-- issue: drops supercritical columns
hVap = hSens + np.dot(deltaVap, frac)                     # Phases.py:793  frac has num_comp entries
```

**Notation:**
- $\lambda_{k,i}$: molar latent heat of species $i$ at temperature $T_k$ [$\mathrm{J\,mol^{-1}}$].
- $\hat\lambda_{k,i}$: mass-basis latent heat [$\mathrm{J\,kg^{-1}}$].
- $M_i$: molar mass [$\mathrm{g\,mol^{-1}}$].
- $x_i$, $w_i$: mole and mass fractions [-].
- $T_k$: the $k$-th requested temperature [K]; $T_{c,i}$: critical temperature [K].
- $\mathcal S$: the set of subcritical species, $T_k<T_{c,i}$.
- $N_T$, $N_C$: number of temperatures and number of species.

## TL;DR
- **Context:** `VaporPhase.getHeatVaporization` returns Watson-extrapolated latent heats per species. It is used by `getEnthalpy` and by the dryer energy balance (multi-node, mass basis).
- **c1:** Checks $\hat\lambda_{k,i}=1000\,\lambda_{k,i}/M_i$ plus full $(N_T,N_C)$ shape. The expected value comes from PharmaPy's own mole-basis output, so it cannot see errors in the Watson values.
- **c2:** Checks the full table against a closed-form Watson formula and zero above $T_c$, using numbers retyped from the JSON. It shares the 0.38 exponent and the strict-`<` rule with the code.
- **c3:** Checks that the composition-weighted latent heat is the same on both bases, $m\sum_i w_i\hat\lambda_{k,i}=n\sum_i x_i\lambda_{k,i}$. It compares one scalar per temperature, so errors in individual columns that cancel in the weighted sum would not show.
- **Key differences:** c2 is the only one whose expected values do not come from a PharmaPy output. c1 and c3 are relations between two PharmaPy outputs, mass basis against mole basis.
- **Key differences:** None of the three calls `getEnthalpy`. c3 reproduces its `np.dot` by hand; c1 and c2 check only the shape and the values.
- **Main open question:** Does checking `getHeatVaporization` alone (not `getEnthalpy`) count as exercising the code the issue names? With this 5-species fixture, `getEnthalpy` cannot run on a 2- or 3-element temperature array anyway.

## The defect in detail
On the multi-temperature path, the mole-basis table is built at full width, with zeros for supercritical species (`Phases.py:704-707`). The mass-basis conversion then slices it down to the subcritical columns (`Phases.py:713`), so the table no longer lines up with a per-species fraction vector. A table that matches the issue and the physics keeps all $N_C$ columns: it divides each populated column by $M_i/1000$ and leaves supercritical columns at zero. The error disappears when every species is subcritical, because then $\mathcal S$ contains all species, and also on the mole basis, which never slices. The single-temperature branch slices the same way (`Phases.py:715`), but the issue does not name it.

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | dimensional | bounds | balance_closure |
| Law it checks (one line) | $\hat\lambda_{k,i}=1000\lambda_{k,i}/M_i$, full shape | Watson below $T_c$, zero above, full shape | $m\sum w_i\hat\lambda_{k,i}=n\sum x_i\lambda_{k,i}$ |
| PharmaPy code it calls (`file:line`) | `getHeatVaporization` `Phases.py:683-717`, both bases | same, mass basis only | same, both bases |
| Setup shortcuts (stubs, attributes set by hand, private methods) | none; public constructor `Phases.py:516` | none | none |
| Case (species, state, sizes) | 5 species, $T=[560,580]$, A/C/solvent supercritical | 5 species, $T=[560,580,600]$, same split | 5 species, unequal $x$, $T=[560,590]$, same split |
| Where the expected value comes from | PharmaPy mole output × hard-coded $1000/M_i$ | closed form from retyped JSON data | PharmaPy mole output, weighted by hand-built $x$ |
| Numerical conventions the expected value shares with the code | species order; $\lambda=0$ above $T_c$ | exponent 0.38; strict `<`; species order | species order; zero above $T_c$ |
| Units and basis | J/mol → J/kg, $M$ in g/mol | J/kg; $M$ in g/mol | J on both sides |
| Tolerance, and the numerical error expected on this path | $10^{-6}$ relative; round-off $\sim10^{-16}$ | $10^{-6}$ relative; round-off $\sim10^{-15}$ | $10^{-6}$ relative; round-off $\sim10^{-16}$ |
| Does the case reach the term the issue describes? | yes, `:713`; not `:793` | yes, `:713`; not `:793` | yes, `:713`; mimics `:793` outside PharmaPy |

## c1

$$
\hat\lambda_{k,i}=\frac{1000\,\lambda_{k,i}}{M_i}\quad\forall k,i,\qquad \operatorname{shape}(\hat\lambda)=\operatorname{shape}(\lambda)=(N_T,N_C)
$$

**The idea.** Latent heat belongs to each species, so changing from per-mole to per-kilogram only rescales each species' column. It cannot change how many columns there are.
1. Principle: change of basis for an intensive per-species property.
2. Derivation: one mole of $i$ has mass $M_i/1000$ kg, so $\hat\lambda_{k,i}=\lambda_{k,i}/(M_i/1000)$. Zero maps to zero. Hence the two arrays have the same shape and differ column by column by the factor $1000/M_i$.
3. Case design: at 560 and 580 K, A, C and the solvent ($T_c=540.2$ K) are supercritical, while B (614.6 K) and D (615 K) are subcritical (`compound_database.json:4,20,35,51,67`). That gives a mixed case, and each species stays on the same side of $T_c$ at both temperatures, which avoids the NaN guard at `Phases.py:702-703`.
4. Defect signature: before the fix, `h_mass` has shape $(2,2)$ while the expected shape is $(2,5)$, so the residual is 1.0.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The code converts exactly as `deltahvap[...]/self.mw*1000` (`Phases.py:713,715`), with `mw` in g/mol (`ThermoModule.py:161` uses the same convention). Supercritical columns are 0 in the mole table (`Phases.py:704,707`). The candidate's assumptions match these lines.
- **Is the expected value independent of the implementation?** No for the values: they are PharmaPy's mole-basis output (`Phases.py:707`) rescaled. Errors in the Watson factor, `tref_hvap` or `delta_hvap` cancel. Only the factor $1000/M_i$ is independent: `mw` is hard-coded as `[100,50,150,250,72.107]`, matching `compound_database.json:3,19,34,50,66` rather than `phase.mw`.
- **Conventions physics does not fix:** species order follows JSON key order (`ThermoModule.py:30,87`). The mixed fixture makes c1 rely on "zero above $T_c$" in both tables.
- **Units, basis, tolerance.** g/mol → J/kg is consistent. The code computes `/mw*1000` and the candidate computes `*1000/mw`; the difference is only floating-point ordering, which is $\ll 10^{-6}$.
- **Could it fail?** Before the fix, the shape gate returns 1.0. It would also fail if a fix filled supercritical mass columns with nonzero values or used the wrong $M_i$. It would not catch a fix that broke the mole and mass values in the same way.
- **Open:** whether the constructor succeeds on this JSON (B has no `p_crit`, which `ThermoModule.py:81` would turn into NaN; not used on this path). Also whether the relative path `tests/Flowsheet/data/...` resolves from the runner's working directory.

## c2

$$
\hat\lambda_{k,i}=\begin{cases}\dfrac{1000\,\lambda_{\text{ref},i}}{M_i}\left(\dfrac{T_{c,i}-T_k}{T_{c,i}-T_{\text{ref},i}}\right)^{0.38}, & T_k<T_{c,i}\\[4pt] 0, & T_k>T_{c,i}\end{cases}
$$

Here $\lambda_{\text{ref},i}$ is the molar latent heat at the reference temperature $T_{\text{ref},i}$ (both from the JSON).

**The idea.** Below its critical point each species has a latent heat that follows Watson's correlation. Above it, there is no phase change, so the latent heat is zero. The full table on a mass basis should therefore be fully predictable from the property data.
1. Principle: Watson temperature scaling of the enthalpy of vaporization, plus the absence of a liquid–vapor transition above $T_c$.
2. Derivation: $\lambda_i(T)=\lambda_{\text{ref},i}\big((T_c-T)/(T_c-T_{\text{ref}})\big)^{0.38}$. Divide by $M_i/1000$. Set the value to 0 where $T\ge T_c$.
3. Case design: three temperatures with the same supercritical/subcritical split as c1. At 600 K, D is close to $T_c$, where the base $15/333\approx0.045$ is small.
4. Defect signature: before the fix, the shape is $(3,2)$ instead of $(3,5)$, so the residual is 1.0.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The code uses exactly this form (`Phases.py:699-701,707`) with zeros elsewhere (`:704`). The retyped data match the JSON:
  - $\lambda_{\text{ref}}=[40600,40600,61400,30800,32300]$ (`compound_database.json:13,28,44,60,75`)
  - $T_{\text{ref}}=[378,378,299,282,305]$ (`:14,29,45,61,77`)
  - $T_c$ (`:4,20,35,51,67`)
  - `tref_hvap` is read as a top-level key; no dict form is used here (`ThermoModule.py:44-57`).
- **Is the expected value independent of the implementation?** Yes in computation: a pure-numpy loop with no PharmaPy output feeding it. PharmaPy is called only for the value under test.
  - Hand check, B at 560 K: base $54.6/236.6=0.23077$; $\ln 0.23077=-1.4663$; $\times0.38=-0.55721$; $e^{-0.55721}=0.5728$.
  - $\hat\lambda=40600\cdot1000/50\cdot0.5728\approx4.651\times10^{5}\ \mathrm{J\,kg^{-1}}$.
- **Conventions physics does not fix:**
  - The exponent 0.38 is Watson's empirical value. It is the same constant the code hard-codes (`Phases.py:701`), and other exponents appear in the literature.
  - The test uses strict `<` at $T_c$, as the code does (`:693`). No test temperature equals a $T_c$, so this does not matter here.
  - Species order is JSON key order.
- **Units, basis, tolerance.** J/mol × 1000 / (g/mol) gives J/kg, which is consistent. The scale is $\sim10^5$–$10^6$ J/kg; relative $10^{-6}$ is far above round-off.
- **Could it fail?** Before the fix, the shape gate returns 1.0. After a fix it would also catch wrong Watson values, the wrong $M_i$ or nonzero supercritical columns. It would also fail if the correlation or the data file changed, because the data are retyped rather than read.
- **Open:** whether the expert treats the 0.38 exponent as model physics (stated in REFERENCE) or as a shared convention. Same constructor and path caveats as c1.

## c3

$$
m\sum_{i=1}^{N_C} w_i\,\hat\lambda_{k,i}=n\sum_{i=1}^{N_C} x_i\,\lambda_{k,i},\qquad m=\frac{n\sum_i x_iM_i}{1000},\quad w_i=\frac{x_iM_i}{\sum_j x_jM_j}
$$

Here $n$ is the total amount [mol] and $m$ the total mass [kg].

**The idea.** The heat needed to vaporize a given amount of mixture is a single energy. It must come out the same whether it is computed per kilogram with mass fractions or per mole with mole fractions.
1. Principle: an extensive energy does not depend on the basis used to express it.
2. Derivation: $m\,w_i=n\,x_iM_i/1000$. Then $m\,w_i\hat\lambda_{k,i}=(n\,x_iM_i/1000)(1000\,\lambda_{k,i}/M_i)=n\,x_i\lambda_{k,i}$. Summing over $i$ gives the identity. Note that $n$ cancels from both sides.
3. Case design: unequal $x=[0.1,0.3,0.2,0.25,0.15]$ (sum $=1.00$), so each column carries a different weight. The supercritical split is the same as in c1 and c2.
4. Defect signature: before the fix, `np.dot((2,2),(5,))` raises `ValueError`, which the candidate catches and reports as 1.0. This mirrors the `getEnthalpy` failure at `Phases.py:793`.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The model's mixture latent term is $\sum_i \mathrm{frac}_i\,\lambda_i$ (`Phases.py:792-793`), which matches the candidate's "ideal mixture" assumption. The identity is pure algebra once $\hat\lambda=1000\lambda/M$ (`Phases.py:713`).
- **Is the expected value independent of the implementation?** No: both sides use PharmaPy outputs (mole and mass tables). $x$, $w$, $m$ and the $M_i$ are built by hand rather than taken from `phase.mass_frac`. This is a relation between the two bases, so Watson errors cancel.
- **Conventions physics does not fix:** species order, and zero latent heat above $T_c$ on both bases.
- **Units, basis, tolerance.** Both sides are in J. In effect this is the c1 relation weighted by $x_iM_i$ and summed.
- **Could it fail?** Before the fix it fails through the caught exception. After a fix, a column-level error is visible only through its weighted sum. Errors in different columns that cancel would pass; for example, nonzero supercritical mass entries offset by errors elsewhere. A single wrong column would fail, because each weight $x_iM_i>0$.
- **Open:** it does not call `getEnthalpy`. With a 2-element `temp` and 5 species, `temp > self.t_crit` at `Phases.py:759` would raise a broadcast error before reaching `:788`, so the issue's `getEnthalpy` symptom cannot be reached with this fixture. Same constructor and path caveats as c1.

## Overlap
- **Shape:** all three detect the dropped columns at `Phases.py:713` on the same fixture and the same supercritical/subcritical split. None tests the single-temperature sibling at `:715`, a species that crosses $T_c$ between requested temperatures, or `getEnthalpy` itself.
- **c1 and c3:** both test the basis conversion against PharmaPy's own mole table. c1 checks each column; c3 checks one weighted sum per temperature, which c1's per-column check implies.
- **c2 only:** it pins down the absolute latent-heat values (Watson law and data). It is also the only one tied to the 0.38 constant and to the retyped data.
- **Mixture weighting:** only c3 reproduces the mixture-weighting step where the issue's `ValueError` surfaces.

## Questions for the expert
1. c1: Does a basis-conversion relation whose expected value is PharmaPy's own mole-basis output count as an independent expectation, or as a relation between outputs (metamorphic)?
2. c2: Is the Watson exponent 0.38 (`Phases.py:701`) part of the modeled physics, or a convention that a correct patch could change?
3. c2: Does retyping the JSON data into the test count as independent derivation?
4. c3: Does its by-hand `np.dot` stand in for the code the issue names (`Phases.py:793`), given that `getEnthalpy` is never called?
5. c3: Is a single weighted scalar per temperature a tight enough check on a per-column defect?
6. All: The issue cites `getEnthalpy` as the failing call, but this fixture cannot reach `getEnthalpy` with multiple temperatures because of the broadcast at `Phases.py:759`. Does checking `getHeatVaporization` alone exercise "the code it claims to"?
7. All: Can the relative path `tests/Flowsheet/data/compound_database.json` and the constructor (`Phases.py:516-588`, `:100-214`) be assumed to work in the runner? This could not be confirmed without running anything.
