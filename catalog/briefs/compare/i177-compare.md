# #177: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only; no review verdicts or run results. Not run: static reading.

**Headline:** When per-species vapor enthalpies are requested for a mixture with both condensable and supercritical species, the two groups of sensible heats are stacked along the temperature axis instead of the species axis. This either raises an error or returns a square array where one species' latent heat is added to another species' sensible heat.

**The error:** for one temperature and one supercritical plus one subcritical species, the returned array has entry $[r,c]$:

$$
h^{\text{code}}_{r,c}=\underbrace{s_{\pi(r)}}_{\text{should be } s_c\text{ (one row only)}}+\lambda_c,\qquad
h_i=s_i+\lambda_i
$$

```python
h = phase.getEnthalpy(temp=660.0, total_h=False, basis="mole")
ind_super = np.where(temp > self.t_crit)[0]                    # Phases.py:858
ind_sub = np.where(temp < self.t_crit)[0]                      # Phases.py:859
ind_sort = np.argsort(np.concatenate((ind_super, ind_sub)))    # Phases.py:861
sensSuper = super().getEnthalpy(..., idx=ind_super, phase='vapor', ...)  # :863-865, (n_T, k1)
sensSub = super().getEnthalpy(..., phase='liquid', idx=ind_sub, ...)     # :868-870, (n_T, k2)
integral = np.vstack(integral)                                 # ThermoModule.py:264
hSens = np.concatenate((sensSuper, sensSub))[ind_sort]         # Phases.py:875  # <-- issue: axis 0 (temperature), not species
deltaVap = self.getHeatVaporization(temp, basis=basis)         # Phases.py:886, shape (n,)
hVap = hSens + deltaVap                                        # Phases.py:894, broadcasts to (n, n)
```

**Notation:** $T$ vapor temperature [K]; $T_{\mathrm{ref}}$ reference temperature, 298.15 K; $T_{c,i}$ critical temperature of species $i$ [K]; $s_i=\int_{T_{\mathrm{ref}}}^{T}c_{p,i}\,dT'$ sensible enthalpy of species $i$ [$\mathrm{J\,mol^{-1}}$], with $c_{p,i}^{V}$ (vapor) if $T>T_{c,i}$ and $c_{p,i}^{L}$ (liquid) otherwise; $\lambda_i$ latent heat of vaporization at $T$ (Watson), zero if $T>T_{c,i}$ [$\mathrm{J\,mol^{-1}}$]; $h_i$ per-species molar enthalpy [$\mathrm{J\,mol^{-1}}$]; $\hat h_i=1000\,h_i/M_i$ specific enthalpy [$\mathrm{J\,kg^{-1}}$]; $M_i$ molar mass [$\mathrm{g\,mol^{-1}}$]; $x_i$ mole fraction; $w_i$ mass fraction; $n$ number of species; $k_1,k_2$ number of supercritical and subcritical species; $\pi$ the row permutation `ind_sort`.

## TL;DR
- **Context:** `VaporPhase.getEnthalpy` gives vapor enthalpy relative to $T_{\mathrm{ref}}$. Evaporators and extractors call it with the default `total_h=True`. The per-species output is public API only.
- **c1:** checks each $h_i$ / $\hat h_i$ against closed-form $\int c_p\,dT$ plus Watson $\lambda_i$, without calling PharmaPy for the expected value. It shares the code's model choices (Watson 0.38, no latent heat and $c_p^V$ from $T_{\mathrm{ref}}$ for supercritical species).
- **c2:** checks $\sum_i x_i h_i = h_{\mathrm{mix}}$ (mole basis) and $\sum_i w_i\hat h_i=\hat h_{\mathrm{mix}}$ (mass basis), with both sides from PharmaPy. Blind to any error that the total path and the per-species path share.
- **c3:** checks that the mixture's $h_i$ equals $h_i$ from a one-species phase, with both sides from PharmaPy. It isolates the mixture assembly but is blind to errors in the pure-species paths.
- **Key differences:** only c1 has an expected value derived outside PharmaPy. c2 and c3 are relations between PharmaPy outputs: c2 compares two branches of one call, c3 compares the split and non-split paths.
- **Key differences:** all three use the same three fixtures ($k_1{:}k_2$ = 2:1, 1:1, 2:2), both bases, the same 1e-8 relative tolerance, and the same `size != n` gate.
- **Main open question:** does the code's treatment of supercritical species ($c_p^V$ from $T_{\mathrm{ref}}$, no latent heat) count as the model being simulated, even though the docstring says "liquid at t_ref"?

## The defect in detail
`ThermoPhysicalManager.getEnthalpy` returns per-species sensible heats with temperatures as rows and the selected species as columns (`ThermoModule.py:264`, `:294-300`). Joining the supercritical and subcritical blocks therefore has to happen along columns, followed by a column reorder. The code joins rows and reorders rows (`Phases.py:875`). The issue and the physics say the per-species result for one temperature should be one row, $[h_0,\dots,h_{n-1}]$, with $h_i=s_i+\lambda_i$ in the original species order. The defect shows up only with `total_h=False` and a mix of supercritical and subcritical species ($k_1\ge1$, $k_2\ge1$). Mixtures that are all subcritical or all supercritical, and the `total_h=True` branch (`Phases.py:873`, a scalar sum), do not take this line.

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | balance_closure | balance_closure | metamorphic |
| Law it checks (one line) | $h_i$ = closed-form $s_i+\lambda_i$ | $\sum_i x_i h_i = h_{\mathrm{mix}}$; mass basis with $w_i$ | $h_i^{\mathrm{mix}} = h_i^{\mathrm{pure}}$ |
| PharmaPy code it calls (`file:line`) | `Phases.py:817` (`total_h=False`) | `Phases.py:817`, both `total_h` values | `Phases.py:817` on the $n$-species and 1-species phases |
| Setup shortcuts (stubs, attributes set by hand, private methods) | 5-species DB phase; 9 attributes overwritten | same; non-equimolar $x$ | same, on a subset `sel` |
| Case (species, state, sizes) | 3 cases: $k_1{:}k_2$ = 2:1, 1:1, 2:2 | same three, $x$ unequal | same three, equimolar |
| Where the expected value comes from | hand formula in Python | PharmaPy `total_h=True` | PharmaPy on the pure-species phase |
| Numerical conventions the expected value shares with the code | Watson 0.38; supercritical gets $c_p^V$ and no $\lambda$ | whatever both branches share | everything on the non-split path |
| Units and basis | J/mol; J/kg via $1000/M_i$ | $x$ with mole basis, $w$ with mass basis | same basis on both sides |
| Tolerance, and the numerical error expected on this path | 1e-8 rel; closed form, round-off $\sim10^{-15}$ | 1e-8 rel; round-off only | 1e-8 rel; round-off only |
| Does the case reach the term the issue describes? | yes, `Phases.py:875` in all 3 cases | yes, per-species call | yes, mixture call |

## c1

$$
h_i=\begin{cases}\int_{T_{\mathrm{ref}}}^{T}c_{p,i}^{V}\,dT' & T>T_{c,i}\\[2pt]
\int_{T_{\mathrm{ref}}}^{T}c_{p,i}^{L}\,dT'+\lambda_i(T) & T<T_{c,i}\end{cases},\qquad \hat h_i=\frac{1000\,h_i}{M_i}
$$

**The idea.**
1. Principle: enthalpy is a state function, so the enthalpy of each species is the path from its reference state through heating and, if it can condense, vaporization.
2. Derivation: with $c_p=a+bT$, $\int c_p\,dT = a(T-T_{\mathrm{ref}})+\tfrac b2(T^2-T_{\mathrm{ref}}^2)$. Then add $\lambda_i=\lambda_i(T_{b,i})\left(\frac{T_{c,i}-T}{T_{c,i}-T_{b,i}}\right)^{0.38}$ for subcritical species, and divide by $M_i/1000$ for the mass basis.
3. Case design: the three cases have unequal (2:1), single-pair (1:1) and paired (2:2) subsets, with supercritical species placed out of order so that `ind_sort` is not the identity. Note that the comment on case 1 says "1 supercritical (in the middle), 2 subcritical", but $660>650$, so species 0 is also supercritical, giving $k_1=2$, $k_2=1$. `_expected_mole` uses `T > tc`, so it handles species 0 as the code does.
4. Defect: every case reaches `Phases.py:875` and either raises or returns $n^2$ entries, which trips the `out.size != n` gate.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The code integrates `cp_vapor` for supercritical species (`Phases.py:863-865`) and `cp_liq` for subcritical ones (`:868-870`). It sets $\lambda=0$ for supercritical species (`:797`, `:802`) and uses the Watson exponent 0.38 (`:794`). c1's formula matches each of these. Its first assumption, "reference state is the pure liquid at $T_{\mathrm{ref}}$" (docstring `Phases.py:819-820`), does not describe how supercritical species are treated: they start as vapor at $T_{\mathrm{ref}}$ with no latent heat, in both c1 and the code.
- **Is the expected value independent of the implementation?** Yes for the arithmetic: `_expected_mole` uses only the fixture numbers and does not call PharmaPy. Worked check for case 2, from the issue's fixture: $s_0=35\times361.85=12664.75$, $s_1=150\times361.85=54277.50$, $\lambda_1=60000\,(40/350)^{0.38}\approx26314.08$, so $h=[12664.75,\ 80591.58]\ \mathrm{J\,mol^{-1}}$.
- **Conventions physics does not fix:** no quadrature (the code integrates the polynomial exactly, `ThermoModule.py:261-262`) and no grid. The Watson exponent and the supercritical reference convention are model choices shared with the code. Species order is the input order, which the docstring implies (`Phases.py:833-834`).
- **Units, basis, tolerance:** $M_i$ is in g/mol and the code converts with $1000/M_i$ (`ThermoModule.py:296`, `Phases.py:813`). c1 uses the same factor. The tolerance is 1e-8 relative on values of $10^4$ to $10^6$. Both sides evaluate the same closed form in a different order, so the expected difference is about $10^{-15}$.
- **Could it fail?** Pre-fix: case 1 (2:1) raises `ValueError` in `concatenate`, which the `except` turns into `1e6`. Case 2 returns shape $(2,2)$, which fails `size != 2`. Case 3 (2:2) concatenates to $(2,2)$ and then indexes rows with values up to 3, which raises `IndexError`. The value comparison itself is never reached before the fix. After a fix, any misplacement or cross-added $\lambda$ changes at least one entry by $\gtrsim10^3$.
- **Open:** whether `VaporPhase(_DB, …, mole_frac=np.full(5,0.2))` builds without error (`Phases.py:622-628` builds a `LiquidPhase` from the 5-species DB, `tests/Flowsheet/data/compound_database.json:2-65`). Also whether overwriting `mw`, `t_crit`, `cp_*`, `delta_hvap` and `tref_hvap` is enough. Statically, these are the only attributes the path reads (`Phases.py:781-813`, `:857-894`; `ThermoModule.py:245-300`, `:445-461`).

## c2

$$
\sum_i x_i\,h_i = h_{\mathrm{mix}}\ (\text{mole}),\qquad \sum_i w_i\,\hat h_i=\hat h_{\mathrm{mix}}\ (\text{mass})
$$

**The idea.**
1. Principle: in an ideal mixture, enthalpy is additive, so the mixture value is the fraction-weighted sum of species values.
2. Derivation: $H=\sum_i N_i h_i$. Dividing by $N$ gives $\sum_i x_i h_i$. On a mass basis, $\sum_i m_i\hat h_i/m=\sum_i w_i\hat h_i$.
3. Case design: the same fixtures as c1, but with unequal $x$ (for example $[0.3,0.7]$). A species permutation then changes the weighted sum. For case 2: $0.3(12664.75)+0.7(80591.58)=60213.53$, while with the order swapped $0.3(80591.58)+0.7(12664.75)=33042.80$.
4. Defect: the per-species call raises or returns the wrong size, so the result is `1e6`.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The total path weights each subset's sensible heat by its own fractions (`ThermoModule.py:268-288`) and sums the two (`Phases.py:873`). It adds $\sum_i f_i\lambda_i$ with $f=w$ or $x$ to match the basis (`Phases.py:890-891`), and $\lambda$ is zero-padded for supercritical species (`:797`). That is the fraction-weighted sum of the per-species quantities. The code has no excess-enthalpy term.
- **Is the expected value independent of the implementation?** No. Both sides are `VaporPhase.getEnthalpy`, but they run through different branches: a scalar sum at `:873`/`:891` versus array assembly at `:875`/`:894`. This is a relation between two outputs.
- **Conventions physics does not fix:** none are copied into the expected value. Anything the two branches share, such as the $c_p$ integration, Watson, the reference convention and the $1000/M_i$ conversion, cancels and is not checked.
- **Units, basis, tolerance:** $w$ is computed from $x$ and $M$ in the candidate. The code computes it with the same formula (`ThermoModule.py:448`). The tolerance is 1e-8 relative, and the expected error is round-off only.
- **Could it fail?** Before the fix it fails through the exception or size gate, as c1 does. After a fix, a wrong species order or a cross-added $\lambda$ changes the weighted sum, unless it happens to preserve $\sum_i f_i h_i$.
- **Open:** whether a "same order, values shifted in a way that preserves the weighted sum" error is plausible enough to matter. Also the same construction question as c1.

## c3

$$
h_i^{\mathrm{mix}}(T;\{1,\dots,n\}) = h_i^{\mathrm{pure}}(T;\{i\})\quad\forall i
$$

**The idea.**
1. Principle: in an ideal mixture, a species' partial enthalpy is its pure-component enthalpy, which does not depend on which other species are present.
2. Derivation: no mixing term means $h_i$ depends only on $T$ and species $i$'s properties, and whether a species is supercritical depends only on $T_{c,i}$ (`Phases.py:858-859`). The same entry must therefore come out of a one-species phase.
3. Case design: a one-species phase never takes the mixed branch at `:875`. A subcritical species goes through `:880-883`, and a supercritical one through `:877-878` with an empty `ind_sub`. Empty-`idx` Watson is handled at `:789-802`. The reference side therefore avoids the defective line.
4. Defect: the mixture call raises or returns $n^2$ entries, so the result is `1e6`.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** Yes for the model in the code: nothing on the path reads other species' properties for entry $i$ (`ThermoModule.py:254-264`, `Phases.py:792-802`).
- **Is the expected value independent of the implementation?** No. The reference is PharmaPy on a sub-phase, using the same integration, Watson and unit conversion. This is a metamorphic relation, and its two sides follow different code paths.
- **Conventions physics does not fix:** none in the expected value beyond what both sides share. Errors common to the pure and mixture paths cancel.
- **Units, basis, tolerance:** both sides use the same basis. The pure phase sets $x=[1]$, so $w=[1]$. Per-species output does not depend on the fractions (`ThermoModule.py:294-300`). The tolerance is 1e-8 relative, and the expected error is round-off only.
- **Could it fail?** Before the fix it fails through the exception or size gate. After a fix, misordering or cross-added $\lambda$ makes $h_i^{\mathrm{mix}}$ differ from $h_i^{\mathrm{pure}}$, because the pure values differ between species.
- **Open:** whether the 1-species phase with an empty `ind_sub` returns size 1 as the static reading suggests: `sensSuper` $(1,1)$ plus `zeros(1)` gives $(1,1)$ (`Phases.py:878`, `:894`). The construction question is the same as for c1.

## Overlap
- All three use identical fixtures and temperatures, and the same `size != n` gate. Before the fix they fail for the same reason: an exception or $n^2$ entries.
- Only c1 tests the numbers themselves ($c_p$ integration, Watson, $1000/M_i$, supercritical convention) against an outside formula. c2 and c3 cancel these.
- c2 also exercises the `total_h=True` branch at `Phases.py:873`, `:891`, which is item (b) of the issue. Neither c1 nor c3 calls it.
- c3 is the only one that compares the split path against the non-split paths (`:877-883`). c2 and c3 both detect ordering and cross-contamination, by different routes.
- None of them uses array `temp` (#178), or a species at exactly $T=T_{c,i}$, which falls in neither subset (`:858-859`).

## Questions for the expert
1. (c1) The code treats supercritical species as vapor at $T_{\mathrm{ref}}$ with no latent heat, while its docstring says the reference is liquid at $T_{\mathrm{ref}}$ (`Phases.py:819-820`, `:863-865`). Does c1's expected value then follow the simulated model, or a convention that a fix could change?
2. (c1) Does the Watson exponent 0.38 count as part of the physics model, or as a shared convention?
3. (c1) Does the mislabelled comment on case 1 (actually $k_1=2$, $k_2=1$) matter, given that the expected formula classifies species 0 by `T > tc`?
4. (c2) Does a relation between the `total_h=True` and `total_h=False` outputs of the same method exercise the per-species assembly enough, given that shared errors cancel?
5. (c3) Is comparing against a one-species PharmaPy phase a legitimate metamorphic relation here, or is it re-running the code under test?
6. (all) Before the fix, every case fails at the shape or exception gate before any value is compared. Does that affect how you read what each check exercises?
