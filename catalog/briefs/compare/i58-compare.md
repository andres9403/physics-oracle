# #58: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only; no review verdicts or run results. Not run: static reading.

**Headline:** The steady-state shortcut column builds its distillate and bottoms streams from mole fractions, but passes them in as molar concentrations. The outlets keep the right composition and flows, but their molar and mass concentrations are too small by the factor of the liquid's total molar density.

**The error:**

$$
c_{i,\text{code}}=\underbrace{x_i}_{\text{should be } x_i\,c_{\text{tot}}},\qquad
\rho'_{i,\text{code}}=c_{i,\text{code}}\,M_i=x_iM_i,\qquad
c_{\text{tot}}=\Big(\sum_j \frac{x_jM_j}{\rho_j}\Big)^{-1}
$$

```python
col.retrieve_results(num_plates, x, y, T, B, D, R, n_f, x_dist, x_bot, Rmin, Nmin)
self.OutletDistillate = LiquidStream(path, temp=dist_result['T'][0],     # Distillation.py:916
                                     mole_conc=dist_result['x_dist'],    # Distillation.py:917  <-- issue: fraction passed as mol/L
                                     mole_flow=dist_result['dist_flowrate'])
self.OutletBottom = LiquidStream(path, temp=dist_result['T'][-1],        # Distillation.py:919
                                 mole_conc=dist_result['x_bot'],         # Distillation.py:920  <-- issue: same
                                 mole_flow=dist_result['bot_flowrate'])
self.mole_conc = np.array(mole_conc)                                     # Phases.py:194
mole_frac = conc / conc.sum()                                            # ThermoModule.py:479 (fractions survive)
mass_conc = mole_conc * self.mw  # kg / m3                               # Phases.py:261 (inherits the error)
```

**Notation:** $x_i$ mole fraction of species $i$ [-]; $w_i$ mass fraction [-]; $M_i$ molar mass [g/mol]; $\rho_j$ pure-liquid mass density [kg/m³]; $c_i$ molar concentration [mol/L]; $c_{\text{tot}}$ total liquid molar density [mol/L]; $\rho'_i$ mass concentration [kg/m³]; $\rho_{\text{mix}}$ mixture mass density [kg/m³]; $\dot N$ outlet molar flow [mol/s]; $Q$ outlet volumetric flow [m³/s].

## TL;DR
- **Context:** `DistillationColumn.retrieve_results` wraps the shortcut design's $x_D$, $x_B$ as `LiquidStream` outlets. Users and downstream units then read these outlets.
- **c1:** checks $c_i=x_i\,c_{\text{tot}}$ against `mole_conc`. The expected value is rebuilt by hand from database $M$ and $\rho$ with ideal mixing. Blind spot: it assumes the code's constant-density, ideal-mixing model.
- **c2:** checks $1000\,c_iQ=\dot N x_i$. It pairs PharmaPy's `mole_conc` with PharmaPy's `vol_flow`, and takes the right side from its inputs. Blind spot: it does not pin the density model.
- **c3:** checks $\rho'_i=w_i\rho_{\text{mix}}$ against `mass_conc`. The expected value is rebuilt by hand with ideal mixing. Blind spot: `mass_conc` is computed from `mole_conc`, so this is the same defect seen one step later.
- **Key differences:** c1 and c3 compute an independent number from the database. c2 is a relation between two PharmaPy outputs and holds for any density model.
- **Key differences:** all three bypass `solve_unit` and call `retrieve_results` with synthetic profiles. On the pre-fix code each residual is $1-1/c_{\text{tot}}$.
- **Main open question:** Is ideal mixing with T-independent $\rho_j$ a fixed property of the model (c1, c3)? And does bypassing the shortcut solve count as exercising the code the issue names?

## The defect in detail
The shortcut mole balance returns dimensionless fractions that sum to 1. `LiquidPhase` stores whatever is passed as `mole_conc` unchanged (`Phases.py:194`), so the outlet's species concentrations sum to 1 mol/L. Its mass concentrations sum to the mean molar mass $\bar M$ in "kg/m³" (`Phases.py:261`). The issue and the physics both say the composition should go in as `mole_frac`. Then `frac_to_conc` would give $c_i=x_i/\sum_j x_j(M_j/\rho_j)$ (`ThermoModule.py:427`), and $\rho'_i=c_iM_i$ (`Phases.py:284`). Fractions, flows, mass and volume are unaffected, because they come from normalized fractions (`ThermoModule.py:479`, `Phases.py:226-241`). The error would vanish only if $c_{\text{tot}}=1$ mol/L.

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | dimensional | balance_closure | dimensional |
| Law it checks (one line) | $c_i=x_i c_{\text{tot}}$ | $1000\,c_iQ=\dot N x_i$ | $\rho'_i=w_i\rho_{\text{mix}}$ |
| PharmaPy code it calls (`file:line`) | `retrieve_results` `Distillation.py:865-922` | same, plus `vol_flow` `Streams.py:123` | same, `mass_conc` `Phases.py:261` |
| Setup shortcuts (stubs, attributes set by hand, private methods) | direct `retrieve_results` with synthetic profiles; no `solve_unit` | same | same |
| Case (species, state, sizes) | 5 species A,B,C,D,solvent; $D=B=5$ | same; $D=4$, $B=6$ | same; $D=4$, $B=6$ |
| Where the expected value comes from | hand formula from JSON $M$, $\rho$ | inputs $\dot N$, $x$ only | hand formula from JSON $M$, $\rho$ |
| Numerical conventions the expected value shares with the code | ideal additivity, constant $\rho_j$ (`ThermoModule.py:330`) | none on density | ideal additivity, constant $\rho_j$ |
| Units and basis | (kg/m³)/(g/mol) = mol/L | mol/L·m³/s·1000 = mol/s | g/mol·mol/L = kg/m³ |
| Tolerance, and the numerical error expected on this path | $10^{-6}$; algebraic, round-off only | $10^{-6}$; algebraic | $10^{-6}$; algebraic |
| Does the case reach the term the issue describes? | yes, `Distillation.py:917,920` | yes | yes, via `Phases.py:261` |

## c1

$$
c_i = x_i\Big(\sum_j \frac{x_jM_j}{\rho_j}\Big)^{-1}
$$

**The idea.** A concentration is a fraction multiplied by how many moles fit in a litre of the mixture.
1. Principle: change of basis from mole fraction to molar concentration, using the ideal-solution molar volume.
2. Derivation: $c_i=n_i/V$. With volume additivity, $V=\sum_j n_jM_j/\rho_j$ (kg/m³ and g/mol give L/mol). Dividing by $n=\sum n_j$ gives $c_i=x_i/\sum_j x_jM_j/\rho_j$.
3. Case: no solvent designation, so no volume-balance overwrite (`ThermoModule.py:466`). Distillate and bottoms have different compositions, so two different $c_{\text{tot}}$ are tested. The synthetic $x$, $y$, $T$ profiles skip the VLE solve.
4. Defect: `mole_conc` comes back equal to $x$, low by $c_{\text{tot}}$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The code's own concentration conversion is the same ideal, constant-density formula: `frac_to_conc`, `ThermoModule.py:424-427`, with `getDensityPure` returning the database `rho_liq` with no temperature dependence (`ThermoModule.py:330`, with a TODO). The candidate's assumptions (no solvent, $\sum x=1$) match the path: `name_solv` is not passed at `Distillation.py:916-921`. Both $x_D$ and $x_B$ sum to 1.00.
- **Is the expected value independent of the implementation?** It is computed with numpy from `json.load` of the database, indexed by species name. It does not call PharmaPy's conversion functions. Its formula is algebraically identical to `ThermoModule.py:427`.
- **Conventions physics does not fix:** ideal volume additivity with 25 °C-style constant densities. Species order is handled by name, so ordering is not copied. Temperatures 340/370 K do not enter, because density is T-independent (`ThermoModule.py:330`).
- **Units, basis, tolerance.** (kg/m³)/(g/mol) = kmol/m³ = mol/L, which matches the comment at `ThermoModule.py:334`. The 1e-6 relative tolerance is well above round-off on a closed-form path.
- **Could it fail?** By hand, $M_j/\rho_j$ = 0.08130, 0.05782, 0.1250, 0.2883, 0.08124 L/mol.
  - Distillate: $\sum x M/\rho$ = 0.04472+0.01735+0.0100+0.01442+0.00162 = 0.08810, so $c_{\text{tot}}\approx 11.35$ mol/L.
  - Bottoms: 0.00407+0.01156+0.0400+0.07208+0.01462 = 0.14233, so $c_{\text{tot}}\approx 7.03$ mol/L.
  - Pre-fix the residual is $1-1/c_{\text{tot}}$, about 0.91 (distillate) and 0.86 (bottoms), against a tolerance of $10^{-6}$.
- **Open:** Is the constant-density ideal mixture fixed physics of this model, or a convention a future patch might change (for example a T-dependent $\rho$)? Calling `retrieve_results` with $D=B=5$ and profiles that do not close the feed balance (feed $3.0$ mol/s of A vs $5(0.55+0.05)$) does not affect the checked fields. Whether `solve_unit` can reach this line at all was not settled (brief: `num_plates` float issue, `Distillation.py:550-555`, `:777`).

## c2

$$
1000\,c_i\,Q=\dot N\,x_i
$$

**The idea.** If you multiply concentration by volumetric flow, you must get back the species molar flow you put in.
1. Principle: species molar flow is concentration times volumetric flow.
2. Derivation: $\dot n_i=c_iQ$. With $c_i$ in mol/L and $Q$ in m³/s, multiply by 1000 L/m³. The species flow is also $\dot N x_i$ by definition of mole fraction.
3. Case: $D\ne B$ (4 and 6), so a swap of distillate and bottoms flows would show. Two compositions are used. No solvent.
4. Defect: $Q$ is computed from the right density, but $c$ is low by $c_{\text{tot}}$, so the left side comes out as $\dot N x_i/c_{\text{tot}}$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** Yes for any homogeneous stream. In the code, $Q=$ `vol` $=\dot N\bar M/1000/\rho_{\text{mix}}$ (`Phases.py:240-241`, `:226`). With the ideal model that equals $\dot N/(1000\,c_{\text{tot}})$, so the relation closes if `mole_conc` $=x\,c_{\text{tot}}$.
- **Is the expected value independent of the implementation?** The right side uses only the candidate's inputs $D$, $B$, $x$. The left side multiplies two PharmaPy outputs, so this is a consistency relation between `mole_conc` and `vol_flow` (`Streams.py:123`).
- **Conventions physics does not fix:** none for density. Any density model cancels, as long as `vol_flow` and `mole_conc` use the same one. The argument order (bottoms flow before distillate flow) matches the signature at `Distillation.py:865-866` and the real call at `:828`.
- **Units, basis, tolerance.** mol/L · m³/s · 1000 L/m³ = mol/s. `mass = moles*mw_av/1000 # kg` (`Phases.py:240`) makes $Q$ m³/s if $\rho$ is in kg/m³. Tolerance is $10^{-6}$ on algebra.
- **Could it fail?** Pre-fix, the residual is $1-1/c_{\text{tot}}$, the same ≈0.91 and ≈0.86 as c1. The comment's "roughly a factor of 10" matches $c_{\text{tot}}\approx 11.35$ and $7.03$.
- **Open:** A patch that scaled `mole_conc` and `vol_flow` consistently but used the wrong density would still pass. Does the expert count a relation between two outputs as exercising the issue's code? Same reachability question as c1.

## c3

$$
\rho'_i=w_i\,\rho_{\text{mix}},\qquad w_i=\frac{x_iM_i}{\sum_j x_jM_j},\qquad \rho_{\text{mix}}=\Big(\sum_j\frac{w_j}{\rho_j}\Big)^{-1}
$$

**The idea.** The mass of each species per unit volume is its share of the mass times the mixture density. These shares add up to the liquid density.
1. Principle: change of basis from mass fraction to mass concentration, with ideal-solution density.
2. Derivation: $\rho'_i=m_i/V=w_i\,m/V=w_i\rho_{\text{mix}}$. With additivity, $1/\rho_{\text{mix}}=\sum_j w_j/\rho_j$. Equivalently $\rho'_i=x_iM_i/\sum_j x_jM_j/\rho_j=c_iM_i$.
3. Case: same setup as c2 ($B=6$, $D=4$). The flows do not enter the check.
4. Defect: `mass_conc` $=x_iM_i$ (`Phases.py:261`), which sums to $\bar M$ instead of $\rho_{\text{mix}}$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The code's own mixture density is $1/\sum w_j/\rho_j$ (`ThermoModule.py:350`), and its mass concentration is $c_iM_i$ (`Phases.py:261`, `:284`). The candidate's formula equals both under the ideal, constant-density model.
- **Is the expected value independent of the implementation?** It is computed with numpy from the JSON file, without PharmaPy calls. Its formula is algebraically identical to `ThermoModule.py:350` and `:427` multiplied by $M$.
- **Conventions physics does not fix:** the same ideal-additivity, constant-$\rho_j$ model as c1. No ordering or grid conventions.
- **Units, basis, tolerance.** g/mol · mol/L = g/L = kg/m³. Tolerance is $10^{-6}$ on algebra.
- **Could it fail?** By hand for the distillate: $\bar M=55+15+12+12.5+1.44=95.9$ g/mol, so code $\sum\rho'=95.9$. Expected $\rho_{\text{mix}}=\bar M c_{\text{tot}}\approx 95.9\times11.35\approx1089$ kg/m³. The residual is again $1-1/c_{\text{tot}}$, about 0.91.
- **Open:** `mass_conc` is derived from `mole_conc` in one line (`Phases.py:261`), so c3 detects the same scalar as c1. Is the separate field a separate check? Same density-model and reachability questions as c1.

## Overlap
- All three use the same species, compositions and direct `retrieve_results` call. On the pre-fix code each reduces to the single factor $1/c_{\text{tot}}$ per stream, so they detect the defect with identical magnitude.
- c1 and c3 compare against the same hand-built ideal-mixture number: c1 on `mole_conc`, c3 on `mass_conc`. c3 would also catch a patch that fixed `mole_conc` but left `mass_conc` stale; in this code path that cannot happen separately (`Phases.py:261`).
- c2 alone ties concentration to `vol_flow` and the input flows $D$, $B$. It alone is independent of the density model. It alone cannot detect an error common to `mole_conc` and `vol_flow`.
- None checks `mole_frac`, `mass_frac` or `temp` on the outlets. None runs `solve_unit`/`calc_plates` (`Distillation.py:833-861`, `:697-831`), so the shortcut balance and VLE profiles are never exercised.

## Questions for the expert
1. (c1, c3) Is ideal volume additivity with T-independent database `rho_liq` (`ThermoModule.py:330`) part of the model being simulated? Or is it a convention a valid patch could change, for example by adding temperature dependence?
2. (c1, c2, c3) Calling `retrieve_results` directly with synthetic profiles and flows that do not close the feed balance skips the shortcut solve. Does that count as exercising the code the issue describes (`Distillation.py:916-921`)?
3. (c2) Does a closure relation between two PharmaPy outputs (`mole_conc`, `vol_flow`) with an input-derived right side count as an independently derived expected value?
4. (c3) `mass_conc` is a one-line consequence of `mole_conc` (`Phases.py:261`). Does c3 check a distinct quantity or the same one as c1?
5. (c1, c2, c3) Unsettled statically: can `solve_unit` reach the outlet constructors under the project's numpy, given the float `num_plates` passed to `np.zeros` (`Distillation.py:550-555`, `:777`)?
