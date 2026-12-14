# #18: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only; no review verdicts or run results. Not run: static reading.

**Headline:** When the total vapor enthalpy is requested per kilogram, the per-kilogram latent heats of the species are averaged with mole fractions instead of mass fractions, while the sensible part is averaged with mass fractions.

**The error:**

$$
\hat h_{\text{code}}=\sum_i w_i\,\hat s_i+\sum_i \underbrace{x_i}_{\text{should be } w_i}\hat\lambda_i ,
\qquad
\hat h_{\text{expected}}=\sum_i w_i(\hat s_i+\hat\lambda_i)=\frac{1000}{\bar M}\sum_i x_i(s_i+\lambda_i)
$$

```python
h = vap.getEnthalpy(temp=350.0, mole_frac=x, basis='mass')            # J/kg, total_h=True (default)
integralMass = integral * 1000 / self.mw[idx]   # ThermoModule.py:224  per-species sensible, J/kg
enthalpyOut = (integralMass * mass_fr).sum(axis=1)  # ThermoModule.py:233  mass-fraction weighted
watson = ((self.t_crit[idx] - temp) / (self.t_crit[idx] - tref))**0.38  # Phases.py:641
deltahvap[idx] = (watson * self.delta_hvap[idx])  # Phases.py:649  J/mol
deltahvap = deltahvap[idx] / self.mw[idx] * 1000  # Phases.py:655  J/kg when basis='mass'
deltaVap = self.getHeatVaporization(temp, basis=basis)  # Phases.py:726
hVap = hSens + np.dot(deltaVap, mole_frac)  # Phases.py:730  <-- issue: J/kg latent weighted by mole fraction
```

**Notation:** $x_i$ is the mole fraction and $w_i=x_iM_i/\bar M$ the mass fraction of species $i$ [–]. $M_i$ is the molar mass [$\mathrm{g\,mol^{-1}}$] and $\bar M=\sum_i x_iM_i$ the mean molar mass. $s_i=\int_{T_{\text{ref}}}^{T}c_{p,i}^{L}\,dT$ is the molar sensible heat of the liquid [$\mathrm{J\,mol^{-1}}$], and $\lambda_i$ is the molar latent heat of vaporization at $T$ [$\mathrm{J\,mol^{-1}}$]. Hats mark specific (per-kg) values: $\hat s_i=1000\,s_i/M_i$ and $\hat\lambda_i=1000\,\lambda_i/M_i$ [$\mathrm{J\,kg^{-1}}$]. $\hat h$ is the specific mixture enthalpy [$\mathrm{J\,kg^{-1}}$] and $\tilde h$ the molar mixture enthalpy [$\mathrm{J\,mol^{-1}}$]. $T$ is the temperature and $T_{\text{ref}}=298.15$ K the reference temperature.

## TL;DR
- **Context:** `VaporPhase.getEnthalpy` returns vapor enthalpy relative to liquid at $T_{\text{ref}}$. All in-repo evaporator and extractor callers pass `basis='mole'`; `'mass'` is the default.
- **c1:** checks the change of basis $\hat h\,\bar M/1000=\tilde h$. Both sides come from PharmaPy, so per-species errors shared by both bases cancel.
- **c2:** compares both bases with a hand-built $\sum_i w_i(\hat s_i+\hat\lambda_i)$ and $\sum_i x_i(s_i+\lambda_i)$. It reuses the code's Watson form (exponent 0.38, `tref_hvap`).
- **c3:** checks that mass-weighted mixing at fixed $T$ conserves $m\hat h$, i.e. that $\hat h$ is linear in $w$. It uses PharmaPy on both sides and does not test the size of $\lambda_i$.
- **Key differences:** only c2 has an expected value computed outside PharmaPy. c1 and c3 are relations between PharmaPy outputs.
- **Key differences:** c1 and c2 also exercise `basis='mole'`. c3 exercises only the mass basis, with `mass_frac` input.
- **Main open question:** for c2, is copying the Watson exponent 0.38 and the `tref_hvap` anchor a physics-fixed model choice or a convention a valid patch could change?

## The defect in detail
A per-kilogram mixture property is the mass-fraction-weighted sum of per-kilogram species properties. Weighting $\mathrm{J\,kg^{-1}}$ values with mole fractions therefore mixes bases. The sensible part follows this rule (`ThermoModule.py:224-233`); the latent part at `Phases.py:730` does not. Following the issue and the physics, a consistent mass-basis total weights $\hat\lambda_i$ by $w_i$, so that $\hat h=1000\,\tilde h/\bar M$. The gap $\sum_i(x_i-w_i)\hat\lambda_i$ vanishes when all $M_i$ are equal, for a single component, and on the mole basis or with `total_h=False` (`Phases.py:733`).

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | dimensional (basis change) | balance closure vs closed form | metamorphic (mixing) |
| Law it checks (one line) | $\hat h\,\bar M/1000=\tilde h$ | $\hat h=\sum w_i(\hat s_i+\hat\lambda_i)$, $\tilde h=\sum x_i(s_i+\lambda_i)$ | $(m_1+m_2)\hat h(w_{\text{mix}})=m_1\hat h(w_1)+m_2\hat h(w_2)$ |
| PharmaPy code it calls (`file:line`) | `Phases.py:506,659-735`, both bases | same, both bases | same, mass basis only |
| Setup shortcuts (stubs, attributes set by hand, private methods) | none; public constructor and method | none | none |
| Case (species, state, sizes) | 5 species, $T=350$ K, 3 mole compositions | 5 species, $T=350$ K, 2 mole compositions | 5 species, $T=350$ K, two mass compositions, $m=1,3$ |
| Where the expected value comes from | PharmaPy mole-basis output | numpy closed form from JSON constants | PharmaPy at two other compositions |
| Numerical conventions the expected value shares with the code | species order (file order) for $\bar M$ | Watson 0.38, `tref_hvap` anchor, liquid path, species order | none beyond the shared function |
| Units and basis | $\mathrm{J\,kg^{-1}}\cdot\mathrm{g\,mol^{-1}}/1000$ vs $\mathrm{J\,mol^{-1}}$ | $\mathrm{J\,kg^{-1}}$ and $\mathrm{J\,mol^{-1}}$ separately | $\mathrm{kg}\cdot\mathrm{J\,kg^{-1}}$ both sides |
| Tolerance, and the numerical error expected on this path | $10^{-6}$ rel.; analytic path, roundoff only | $10^{-6}$ rel.; roundoff only | $10^{-6}$ rel.; roundoff only |
| Does the case reach the term the issue describes? | yes; $M_i$ differ (50–250) | yes, mass branch | yes; $\bar M_1\approx59$, $\bar M_2\approx153$ |

## c1

$$
\hat h_{\text{mix}}\,\frac{\bar M}{1000}=\tilde h_{\text{mix}},\qquad \bar M=\sum_i x_iM_i
$$

**The idea.**
1. Principle: the same state expressed per kilogram and per mole differs only by the mass of one mole of mixture.
2. Derivation: an ideal mixture gives $\tilde h=\sum_i x_i h_i$. Each species has $\hat h_i=1000\,h_i/M_i$, so $\hat h=\sum_i w_i\hat h_i=\frac{1000}{\bar M}\sum_i x_ih_i$. Multiplying by $\bar M/1000$ gives $\tilde h$.
3. Case: all species are subcritical at 350 K. The compositions are a general mix, an equimolar B/D pair ($M=50,250$) with zeros elsewhere, and equimolar over all five species. All have unequal $M_i$, so $x\neq w$.
4. Defect: the mass-basis latent term is $\sum x_i\hat\lambda_i$ instead of $\sum w_i\hat\lambda_i$, so the two sides differ whenever the $M_i$ differ.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The code's model is ideal: the sensible and latent parts are simple fraction-weighted sums with no mixing term (`ThermoModule.py:233,244`; `Phases.py:730`). The reference state is the same for both bases (`Phases.py:659`, `temp_ref` default). All species have $T_c\ge540.2$ K (`tests/Flowsheet/data/compound_database.json:4,20,35,51,67`), so the supercritical branch (`Phases.py:697`) is not entered.
- **Is the expected value independent of the implementation?** No closed form is used. The right side is PharmaPy's own `basis='mole'` output, which runs the same `getHeatVaporization` with `basis='mole'` (`Phases.py:649`) and mole-weighted sensible heat (`ThermoModule.py:238-244`). $\bar M$ is computed by the candidate from the JSON in file order, which matches the code's species order (`ThermoModule.py:44,87`).
- **Conventions physics does not fix:** only the species order. Watson, the cp integration and the reference state cancel between the two sides.
- **Units, basis, tolerance:** $\mathrm{J\,kg^{-1}}\times\mathrm{g\,mol^{-1}}/1000=\mathrm{J\,mol^{-1}}$. With `mole_frac` given, `mass_frac` is derived by `frac_to_frac` (`Phases.py:688-689`, `ThermoModule.py:404`) with the same $w$ definition. Every operation on this path is closed-form, so $10^{-6}$ is far above roundoff.
- **Could it fail?** Yes. Hand estimate for the B/D case, using JSON constants:
  - Latent heats: $\lambda_B=40600\,(264.6/236.6)^{0.38}\approx42363$ and $\lambda_D=30800\,(265/333)^{0.38}\approx28239$ $\mathrm{J\,mol^{-1}}$.
  - Sensible heats: $s_B\approx8687$ and $s_D\approx6374$ $\mathrm{J\,mol^{-1}}$ (polynomial integral 298.15→350 K).
  - With $\bar M=150$: the coded latent term times $\bar M/1000$ is $0.15\cdot\tfrac12(847260+112960)\approx72017$, against $\tfrac12(42363+28239)\approx35301$ on the mole side.
  - $\tilde h\approx42832$, so the residual is $\approx36715/42832\approx0.86$. Sensible terms cancel exactly in the code.
- **Open:** a defect common to both bases is invisible to c1, for example a wrong Watson factor or wrong per-species $\lambda_i$. Whether that matters for this issue is the expert's call.

## c2

$$
\hat h_{\text{mix}}=\sum_i w_i\,\frac{1000}{M_i}\Big[s_i+\lambda_i^{\text{ref}}\Big(\tfrac{T_{c,i}-T}{T_{c,i}-T_{h,i}}\Big)^{0.38}\Big],\qquad
\tilde h_{\text{mix}}=\sum_i x_i\big[\cdots\big]
$$
($T_{c,i}$ critical temperature; $T_{h,i}$ = `tref_hvap`, the temperature of the latent-heat datum $\lambda_i^{\text{ref}}$ = `delta_hvap`.)

**The idea.**
1. Principle: the enthalpy of an ideal mixture is additive. Per-kg values combine with $w$, per-mole values with $x$, along the path "heat the liquid, then vaporize at $T$".
2. Derivation: integrate the cp polynomial exactly to get $s_i$. Scale $\lambda_i^{\text{ref}}$ to $T$ with Watson to get $\lambda_i$, and set $h_i=s_i+\lambda_i$. Then $\hat h=\sum w_i\,1000h_i/M_i$ and $\tilde h=\sum x_ih_i$.
3. Case: 350 K keeps every species subcritical. The two compositions (general; B/D only, with zeros) both have $x\ne w$. Passing `temp_ref=298.15` explicitly matches the hand integral.
4. Defect: the mass-basis comparison picks up $\sum(x_i-w_i)\hat\lambda_i$; the mole-basis comparison does not.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The path matches the docstring ("reference state is a liquid at t_ref", `Phases.py:661-662`), liquid cp for subcritical species (`Phases.py:721-723`) and Watson (`Phases.py:641,649`). The STATEMENT calls $T_{h,i}$ a boiling point $T_b$. In the database it is `tref_hvap` (e.g. 299 K for C, `compound_database.json:45`), used as the Watson anchor (`Phases.py:639-641`).
- **Is the expected value independent of the implementation?** It is computed in numpy from the JSON fields `mw`, `t_crit`, `delta_hvap`, `tref_hvap` and `cp_liq` without calling PharmaPy. All five species have plain `tref_hvap` fields (`compound_database.json:14,29,45,61,77`), loaded in file order (`ThermoModule.py:41-54`). The cp lists all have length 5, so the padding at `ThermoModule.py:67-76` is a no-op.
- **Conventions physics does not fix:**
  - The Watson exponent 0.38 is copied from `Phases.py:641`. Poling et al. give 0.375 or 0.38.
  - Using `tref_hvap` as the Watson anchor is copied too.
  - The cp integral is exact polynomial algebra, not a quadrature (`ThermoModule.py:212-218`).
  - The reference state (liquid at $T_{\text{ref}}$) matches the docstring.
- **Units, basis, tolerance:** $s_i,\lambda_i$ are in $\mathrm{J\,mol^{-1}}$ and $1000/M_i$ converts them to $\mathrm{J\,kg^{-1}}$, matching `ThermoModule.py:224` and `Phases.py:655`. The relative tolerance of $10^{-6}$ is well above roundoff on this closed-form path.
- **Could it fail?** The mole-basis comparison should agree in pre-fix code. The mass-basis one differs by $\sum(x_i-w_i)\hat\lambda_i$. For the B/D case: expected $1000\cdot42832/150\approx285500$ $\mathrm{J\,kg^{-1}}$ vs coded $\approx50200+480110\approx530300$, a relative residual $\approx0.86$ (hand estimate).
- **Open:** whether a patch to #18 could legitimately change the Watson exponent or anchor and so break the expected value. Also whether the expert treats the mole-basis half as exercising the issue or as an extra regression check.

## c3

$$
(m_1+m_2)\,\hat h\!\Big(\tfrac{m_1w_1+m_2w_2}{m_1+m_2}\Big)=m_1\hat h(w_1)+m_2\hat h(w_2)
$$

**The idea.**
1. Principle: enthalpy is extensive, and ideal mixing at constant $T,p$ has zero heat of mixing.
2. Derivation:
   - The total enthalpy is $H=\sum_i m_i\hat h_i$, where $m_i$ is the mass of species $i$, so $\hat h(w)=\sum_i w_i\hat h_i$ is linear in $w$.
   - The blend's species masses are the sums of the streams' species masses.
   - So the blend's $H$ is the sum of the streams' $H$.
3. Case: the same $T$ for all three states removes any sensible change. The two streams are rich in B ($M=50$) and D ($M=250$) respectively, giving different $\bar M$. Unequal masses $1:3$ make the mix weights asymmetric.
4. Defect: $\sum_i x_i(w)\hat\lambda_i$ with $x_i=(w_i/M_i)/\sum_j(w_j/M_j)$ is a ratio of linear functions of $w$. It is not linear unless $\bar M_1=\bar M_2$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The code's model has no excess enthalpy (`ThermoModule.py:233`, `Phases.py:730`). The mass-basis sensible term is linear in $w$ (`ThermoModule.py:233`). `mass_frac` input sets `mole_frac` via `Phases.py:691`. The composition passes through to `getEnthalpy`; `vap` is constructed once with `mass=1.0, mass_frac=w1` (`Phases.py:507-527`).
- **Is the expected value independent of the implementation?** No independent value is used. Both sides are `getEnthalpy(basis='mass')` at different compositions. This is a metamorphic relation; it constrains the shape (linearity in $w$), not the magnitude.
- **Conventions physics does not fix:** none are copied. Species order matters only in that $w_1,w_2$ refer to file order (A, B, C, D, solvent).
- **Units, basis, tolerance:** $\mathrm{kg}\times\mathrm{J\,kg^{-1}}$ on both sides. The residual is normalized by $\lvert H_1\rvert+\lvert H_2\rvert$. A relative tolerance of $10^{-6}$ is well above roundoff.
- **Could it fail?** Yes. Using $D=\sum_j w_j/M_j$: $D_1\approx0.01692$ and $D_2\approx0.00652$.
  - The coded latent term at the blend equals a $D$-weighted (not mass-weighted) average of the stream values: $f_{\text{mix}}=(m_1D_1f_1+m_2D_2f_2)/(m_1D_1+m_2D_2)$.
  - Hand values: $f_1\approx769100$, $f_2\approx351600$, $f_{\text{mix}}\approx545300$ $\mathrm{J\,kg^{-1}}$.
  - The gap is $4\cdot545300-(769100+3\cdot351600)\approx3.57\times10^5$ J. With sensible terms (which cancel in the gap) the denominator is $\approx2.10\times10^6$ J, giving a residual $\approx0.17$.
  - After a mass-weighting fix, $\hat h$ is linear in $w$ and the relation holds to roundoff.
- **Open:** c3 cannot detect errors that keep $\hat h$ linear in $w$. Examples are a wrong Watson factor, a missing $1000/M_i$, or the J/mol latent heat weighted by $w$. The mole basis is not exercised. Whether linearity alone exercises "the code it claims to" is for the expert.

## Overlap
- **Mass branch:** all three reach `Phases.py:730` on the mass basis, with all species subcritical, scalar $T$ and the same 5-species database at 350 K.
- **c1 and c2:** both use mole-fraction input and both evaluate the two bases. c2's mass-vs-mole pair implies c1's relation. c2 also pins absolute per-species values (Watson, cp integral), which c1 and c3 leave free.
- **c3 only:** c3 alone uses mass-fraction input (`Phases.py:691` branch). It alone tests a property, additivity under mixing, that does not need any $\lambda_i$ value.
- **Not covered by any of them:** supercritical species (`Phases.py:697-718`), where the mass-basis `deltaVap` has fewer entries than `mole_frac` (`Phases.py:655` vs `:730`); vector $T$; `total_h=False`.

## Questions for the expert
1. c1: is a basis-change identity between two PharmaPy outputs an adequate exercise of the latent term, given that per-species errors common to both bases cancel?
2. c2: is the Watson exponent 0.38 with the `tref_hvap` anchor (`Phases.py:641`) part of the model being simulated, or a convention a valid fix could change?
3. c2: the docstring sets the reference state as liquid at $T_{\text{ref}}$ (`Phases.py:661-662`). Does that make the "heat liquid, then vaporize at $T$" path a model fact rather than a convention?
4. c3: does checking only that $\hat h$ is linear in $w$, with no anchor on its magnitude, count as exercising the code the candidate claims to test?
5. All: the $10^{-6}$ relative tolerance assumes a closed-form path with no solver. Is that consistent with your view of the legitimate error here?
