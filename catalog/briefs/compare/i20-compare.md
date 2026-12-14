# #20: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only; no review verdicts or run results. Not run: static reading.

**Headline:** As the cake dries, the model works out the solvent loss in moles but turns it into lost liquid volume by dividing by a density in kilograms. The pores therefore empty too fast, by a factor of one over the molar mass of the evaporating solvent in kg/mol.

**The error:**

$$
\frac{dS}{dt}\bigg|_{\text{code}} = -\frac{\sum_{i\in V}\underbrace{N_i}_{\text{should be } M_i N_i}}{\rho_L\,\varepsilon},
\qquad\text{expected}\quad \frac{dS}{dt} = -\frac{\sum_{i\in V} M_i N_i}{\rho_L\,\varepsilon}
$$

```python
dry = dr.get_drying_rate(x_liq, temp_cond, y_gas, p_gas)        # then dr.material_balance(..., dry, inputs)
dry_volatiles = self.k_y * self.a_V * (y_equil - y_volat).T       # Drying_Model.py:209  mol s^-1 m^-3
dry_rates[dry_rates < 0] = 0                                       # Drying_Model.py:215
self.rho_liq = 1 / np.sum((x_liq / rho_liq_), axis=1)              # Drying_Model.py:250  kg m^-3
dens_liq = self.rho_liq                                            # Drying_Model.py:300
sum_dry = dry_rate.sum(axis=1)                                     # Drying_Model.py:302  # <-- issue: molar sum, no M_i
dsat_dt = -sum_dry / dens_liq / self.porosity                      # Drying_Model.py:305  # <-- issue: mol rate / mass density
dxliq_dt = -1 / satur * (dry_rate.T[self.idx_volatiles] / dens_liq / self.porosity
                         + x_liq.T * dsat_dt)                      # Drying_Model.py:307-309 (same molar rate)
return [dsat_dt, dygas_dt.T, dxliq_dt.T]                           # Drying_Model.py:346
```

**Notation:** $S$ liquid saturation (liquid volume / pore volume) [–]; $t$ time [s]; $V$ set of volatile species; $N_i$ molar evaporation rate of species $i$ per cake volume [$\mathrm{mol\,s^{-1}\,m^{-3}}$]; $M_i$ molar mass [$\mathrm{kg\,mol^{-1}}$] (the database stores $\mathrm{g\,mol^{-1}}$); $\rho_L$ liquid mass density [$\mathrm{kg\,m^{-3}}$]; $\varepsilon$ cake porosity [–]; $w_i$ liquid mass fraction [–]; $x_i$ liquid mole fraction [–]; $y_i$ gas mole fraction [–]; $k_y$ gas-side mass-transfer coefficient [$\mathrm{mol\,s^{-1}\,m^{-2}}$]; $a_V$ interfacial area per cake volume [$\mathrm{m^{-1}}$]; $p^{\text{sat}}_i$ vapour pressure [Pa]; $P$ gas pressure [Pa]; $\bar M_{\text{flux}} = \sum_i M_iN_i/\sum_i N_i$ molar-mean molar mass of the evaporating flux [$\mathrm{kg\,mol^{-1}}$]; $\lambda$ dimensionless scale factor applied to all $M_i$ (c3 only; not a latent heat).

## TL;DR
- **Context:** `Drying.material_balance` turns the molar drying rate into $dS/dt$ and $dw_i/dt$ for each node of the dryer PDE, which CVode integrates.
- **c1:** $dS/dt = -\sum M_iN_i/(\rho_L\varepsilon)$, with $N_i$ rebuilt in NumPy from Raoult + Antoine; it also copies the code's driving-force model.
- **c2:** per-species mass balance $\varepsilon\rho_L(w_i\dot S + S\dot w_i) = -M_iN_i$; $\dot S$ cancels algebraically, so in practice it tests $dw_i/dt$ (`:307-309`), not `:305`.
- **c3:** scaling every $M_i$ by $\lambda=2$ should scale $dS/dt$ by $\lambda$. Both sides come from PharmaPy, so it cannot see the absolute factor (e.g. a missing $/1000$).
- **Key differences:** c1 fixes an absolute value; c3 fixes only how $dS/dt$ scales with $M$; c2 checks the species split and is blind to the line the issue cites.
- **Key differences:** c1 and c2 copy the code's Antoine form ($\log_{10}$), the mass→mole conversion and the ideal-$\gamma$ driving force; c3 copies none of them.
- **Main open question:** does each check exercise the defect at `:305` as claimed, and are the copied Raoult/Antoine pieces physics or implementation conventions?

## The defect in detail
`get_drying_rate` returns $k_y a_V(y^*_i - y_i)$ with $k_y$ in $\mathrm{mol\,s^{-1}\,m^{-2}}$ (`Drying_Model.py:72`, `:209`), so the rate is molar. `material_balance` divides its sum by the mass density $\rho_L$ (`:250`, `:300`, `:305`), which gives $\mathrm{mol\,kg^{-1}\,s^{-1}}$ where $\mathrm{s^{-1}}$ is needed. The issue and the physics both call for converting each species' molar rate to a mass rate with $M_i$ (database g/mol divided by 1000) before dividing by $\rho_L\varepsilon$. The same molar rate enters $dw_i/dt$ at `:308`. The size of the error is $1/\bar M_{\text{flux}}$, which varies with composition, so the mismatch never cancels for real solvents. It would vanish only if $\bar M_{\text{flux}} = 1\ \mathrm{kg\,mol^{-1}}$.

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | dimensional | balance closure | metamorphic |
| Law it checks (one line) | $\dot S = -\sum M_iN_i/(\rho_L\varepsilon)$ | $\varepsilon\rho_L(w_i\dot S+S\dot w_i) = -M_iN_i$ | $\dot S(\lambda M)=\lambda\,\dot S(M)$ |
| PharmaPy code it calls (`file:line`) | `get_drying_rate` `:203`; `material_balance` `:291` | same, uses `out[0]`, `out[2]` (`:346`) | same, called twice, `out[0]` |
| Setup shortcuts (stubs, attributes set by hand, private methods) | bypasses `Phases` setter/`solve_unit`; sets `a_V`, `rho_liq`, `mw`, `idx_*`, `dz` | same | same, plus scales `liq.mw`, `vap.mw` |
| Case (species, state, sizes) | A,B,C,solvent volatile, D carrier; 2 nodes; $\rho=900$ for all | same | same |
| Where the expected value comes from | NumPy Raoult/Antoine re-derivation, $M=$ mw$/1000$ | same $N_i$ re-derivation; LHS from PharmaPy outputs | $\lambda\times$ PharmaPy's own baseline output |
| Numerical conventions the expected value shares with the code | $\log_{10}$ Antoine, $\gamma=1$, mass→mole formula | same as c1 | none (relation only) |
| Units and basis | $M$ in kg/mol; result in $\mathrm{s^{-1}}$ | $\mathrm{kg\,s^{-1}\,m^{-3}}$ both sides | dimensionless ratio |
| Tolerance, and the numerical error expected on this path | $10^{-6}$; no solver, round-off only | $10^{-6}$; round-off only | $10^{-6}$; round-off only |
| Does the case reach the term the issue describes? | yes, `:302`, `:305` | `:308`; `:305` cancels out | yes, `:302`, `:305` |

## c1

$$
\frac{dS}{dt} = -\frac{\sum_{i\in V} M_i N_i}{\rho_L\,\varepsilon},\qquad N_i = k_y a_V\Big(\frac{x_i\,p^{\text{sat}}_i(T_s)}{P} - y_i\Big)
$$

**The idea.**
1. Principle: conservation of liquid mass in the pores, with liquid volume = mass / density.
2. Derivation: liquid mass per cake volume is $\varepsilon S\rho_L$; it falls at the evaporated mass rate $\sum M_iN_i$, so $\varepsilon\rho_L\dot S = -\sum M_iN_i$ when $\rho_L$ is constant; divide by $\varepsilon\rho_L$.
3. Case design: the carrier gas is pure D, so $y_i=0$ for all volatiles, every $N_i>0$ and the clip at `:215` never acts. Equal pure densities (900) make $\rho_L$ independent of composition. `eta` is never applied because `unit_model` is bypassed. Two nodes with different $T_s$, $P$, $S$ and $w$ vary $\bar M_{\text{flux}}$ between nodes.
4. Defect: the pre-fix code omits $M_i$, so its $\dot S$ is $1/\bar M_{\text{flux}}$ times the expected value.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The model's liquid balance treats $\rho_L$ as constant per step (`:305` has no $\dot\rho_L$ term). The candidate makes $\rho_L$ exactly constant by setting `dr.rho_liq = 900` and `liq.rho_liq = 900`. The model's equilibrium is Raoult with $\gamma$ from `getActivityCoeff` default `'ideal'` → ones (`Drying_Model.py:195`; `Phases.py:459`, `:467-468`). The driving force is mole-fraction based (`:198-199`, `:208-209`). The candidate's $N_i$ formula matches these lines.
- **Is the expected value independent of the implementation?** It is computed in NumPy without calling PharmaPy: mass→mole with `mw/1000` (mirrors `:189-191`), `10**(A - B/(T+C))` (mirrors `Phases.py:747-749`), $y^*=x\,p^{\text{sat}}/P$, then $\sum M N/\rho/\varepsilon$. It reads `mw` and `p_vap` from the JSON (`tests/Flowsheet/data/compound_database.json:3-74`).
- **Conventions physics does not fix:** no grid, quadrature or bin width. It does share the Antoine base-10 form and the mole-fraction driving force with the code; a fix that changed the rate law would also change $N_i$. Species order follows JSON key order (A,B,C,D,solvent), the same as `name_species`.
- **Units, basis, tolerance:** $M$ is converted from g/mol to kg/mol explicitly; $p_{\text{sat}}$ and $P$ are both in Pa here. At 300 K, $\log_{10}p = 9.23027 - 1256.68/259.471 \approx 4.387$, so $p \approx 2.4\times10^4$ Pa for A/C/solvent. Tolerance $10^{-6}$ against round-off only.
- **Could it fail?** Pre-fix, $\text{code}/\text{expected} = 1/\bar M_{\text{flux}}$ at each node. With $M\in\{0.05, 0.072107, 0.1, 0.15\}$ kg/mol, that ratio lies in $[6.67, 20]$, so the residual is in $[5.67, 19]$, far above $10^{-6}$. A fix that multiplies by mw in g/mol (no $/1000$) would give a ratio of 1000 and also fail.
- **Open:** the database path is relative (depends on CWD); `LiquidPhase.__calcComposition` was not traced for this 5-species input; a fix that changes the `material_balance` signature (`:291-292`) would make the call error rather than fail numerically.

## c2

$$
\varepsilon\,\rho_L\Big(w_i\frac{dS}{dt} + S\frac{dw_i}{dt}\Big) = -M_iN_i\qquad\forall i\in V
$$

**The idea.**
1. Principle: per-species mass conservation in the liquid.
2. Derivation: the mass of species $i$ per cake volume is $\varepsilon S\rho_L w_i$; with constant $\varepsilon$ and $\rho_L$, $\frac{d}{dt}(\varepsilon\rho_L S w_i) = \varepsilon\rho_L(w_i\dot S + S\dot w_i)$; this equals $-M_iN_i$.
3. Case design: same as c1 (pure-D gas, no clipping, constant $\rho_L$, two nodes), and it reads both $\dot S$ (`out[0]`) and $\dot w$ (`out[2]`, shape $(n, 4)$ from `:346`).
4. Defect: the pre-fix $\dot w_i$ uses the molar $N_i$ at `:308`, so the left side comes out as $-N_i$, not $-M_iN_i$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** Yes, under the stated constant-$\rho_L$, rigid-cake assumptions; the code's form at `:307-309` is this balance solved for $\dot w_i$.
- **Which code it exercises:** substituting the code's $\dot w_i$ from `:307-309` into the left side gives

$$
S\dot w_i = -\frac{N_i}{\rho_L\varepsilon} - w_i\dot S \;\Rightarrow\; \varepsilon\rho_L(w_i\dot S + S\dot w_i) = -N_i
$$

  for any $\dot S$. The value from `:305` cancels, so the check depends only on the `dry_rate / dens_liq / porosity` term at `:308`. A fix that corrects `:305` alone (as the issue's suggested patch does) leaves c2's residual unchanged; a fix that corrects `:308` passes it whatever `:305` does.
- **Is the expected value independent of the implementation?** The right side $-M_iN_i$ is rebuilt in NumPy exactly as in c1. The left side is a combination of PharmaPy outputs.
- **Conventions physics does not fix:** the same Antoine/Raoult/mole-conversion copy as c1; output layout `dxliq_dt.T` (`:346`) and volatile column order `idx_volatiles` = [0,1,2,4].
- **Units, basis, tolerance:** both sides in $\mathrm{kg\,s^{-1}\,m^{-3}}$; residual normalised by $\max\lvert M_iN_i\rvert$ over all nodes and species; tolerance $10^{-6}$, round-off only.
- **Could it fail?** Pre-fix, at the entry that attains $\max\lvert MN\rvert$ the residual is $(1-M_i)/M_i \ge (1-0.15)/0.15 = 5.67$. So the check fails pre-fix through `:308`, not through `:305`.
- **Open:** whether the eventual fix touches `:308` at all (the issue text only cites `:302-305`); the same CWD/signature caveats as c1.

## c3

$$
\frac{dS}{dt}\Big|_{M_i\to\lambda M_i} = \lambda\,\frac{dS}{dt}\Big|_{M_i},\qquad \lambda = 2
$$

**The idea.**
1. Principle: a change of molar-mass scale at fixed mass fractions leaves mole fractions, and therefore molar rates, unchanged, while mass carried per mole scales.
2. Derivation: $x_i = (w_i/M_i)/\sum_j(w_j/M_j)$ is unchanged by $M\to\lambda M$, so $N_i$ is unchanged. $\sum M_iN_i \to \lambda\sum M_iN_i$, and $\dot S\to\lambda\dot S$ with $\rho_L$ and $\varepsilon$ held fixed.
3. Case design: the same pure-D gas (its mole fraction is 1 under any scaling, `ThermoModule.py:414`), equal $\rho$, and both `liq.mw` and `vap.mw` scaled, so whichever phase object a fix reads $M$ from is covered.
4. Defect: pre-fix $\dot S$ does not depend on $M$ at all (mw enters only through `:189-191` and `:205`, where it cancels), so scaled = base.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** Within this model, $p^{\text{sat}}$ (`Phases.py:747-749`), $\gamma=1$, $k_y$, $a_V$ and $\rho_L$ do not depend on $M$. Under the fixed-density assumption the relation follows from $\dot S\propto\sum M_iN_i$.
- **Is the expected value independent of the implementation?** No absolute value is computed; both sides are PharmaPy outputs at two inputs (a metamorphic relation).
- **Conventions physics does not fix:** none used. Neither $N_i$ nor Antoine is re-derived.
- **Units, basis, tolerance:** dimensionless relative residual; tolerance $10^{-6}$, round-off only.
- **Could it fail?** Pre-fix, $\text{scaled} = \text{base} = b$, so the residual is $\lvert b - 2b\rvert/\lvert 2b\rvert = 0.5$. After any fix of the form $\sum c\,M_iN_i$ the residual is 0, whatever the constant $c$ is ($1$, $1/1000$, …). A fix with the wrong unit factor therefore passes. A fix using any other quantity proportional to $M$ (e.g. a mixture-mean $M$ times $\sum N_i$) also passes.
- **Open:** whether any cached quantity computed in `LiquidPhase.__init__` from the unscaled JSON mw (e.g. `mw_av`, `Phases.py:225`) would be read by a fixed `material_balance`; same CWD/signature caveats.

## Overlap
- c1 and c3 both target `:302`/`:305`. c1 pins the absolute magnitude, including the g/mol→kg/mol factor. c3 pins only the proportionality to $M$, without copying Antoine/Raoult.
- c2 alone covers the species split at `:308` (the sibling use noted in the brief). It does not constrain `:305`.
- c1 and c2 share the same independent $N_i$ re-derivation and so the same dependence on the mole-fraction driving force, ideal $\gamma$ and $\log_{10}$ Antoine.
- None of the three runs `unit_model` (`:219`), so none reaches the composition-dependent $\rho_L$ (`:250`), the limiter (`:269`), the `x_liq[:, -2] = 0` write (`:231`), the clip at `:215`, or the energy-balance uses of `dry_rate` (`:373`, `:402`).

## Questions for the expert
1. c1: is re-deriving $N_i$ with the code's Raoult/$\log_{10}$-Antoine/mole-fraction driving force a physical model fixed by the problem, or a numerical convention that a valid patch could change?
2. c1/c2: with `dr.rho_liq` set by hand and `unit_model` bypassed, does the check still exercise the model as simulated, given that $\rho_L$ there varies with $w$ (`:250`) and has no $\dot\rho_L$ term?
3. c2: given that $\dot S$ cancels algebraically, does a check on `:308` count as exercising the code the issue describes (`:302-305`), or as checking a related but different quantity?
4. c2: if the intended fix corrects only `dsat_dt`, c2 still fails after the fix; is the per-species balance part of the defect being tested?
5. c3: is a relation that cannot distinguish $\sum M_iN_i$ from $\sum M_iN_i/1000$ (or from $\bar M\sum N_i$) discriminating enough for this units bug?
6. All: is a $10^{-6}$ relative tolerance appropriate for a purely algebraic, solver-free evaluation?
