# Invariant catalog: run `pilot-opus-noissue`

Generator: claude-opus-5-5 (without issue text). Execution outcome is pre-fix → post-fix; neither the reviewer nor the human gate saw it. References are suggestions and must be verified before citing.

| Candidate | Law | Reviewer | Execution | Human gate |
|---|---|---|---|---|
| i18_c1.py | Mass-specific and molar enthalpies of the same mixture are related by its mixture molar mass. | correct | detects | — |
| i18_c2.py | Component mass and mole accounting, with additive liquid component volumes under the implemented mixing model. | correct | vacuous | — |
| i18_c3.py | At fixed thermodynamic state and composition, mass and amount are extensive, while composition and specific enthalpy are intensive. | correct | vacuous | — |
| i50_c1.py | Species inventory conservation, additive liquid volumes, and extensivity at fixed composition. | correct | vacuous | — |
| i50_c2.py | The third size-distribution moment determines solid volume; a distribution per reference volume gives solid volume fraction and mass concentration, rather than total volume and mass. | wrong | vacuous | — |
| i50_c3.py | Consistently referenced vapor and liquid enthalpies differ by the latent heat, and molar and mass-specific properties are related by mixture molecular weight. | correct | vacuous | — |
| i51_c1.py | Total molecular moles equal the sum of species mole inventories; solid volume determines mass through the model's additive-volume density. | correct | vacuous | — |
| i51_c2.py | At fixed composition, molecular amount is extensive and independent of the route used to specify the same mass. | correct | vacuous | — |
| i51_c3.py | Mixture molar mass is the mass-fraction harmonic mean of species molar masses, and mole fractions form a normalized composition. | correct | vacuous | — |
| i52_c1.py | Conservation of enthalpy during adiabatic mixing at constant pressure with unchanged phase inventories. | correct | vacuous | — |
| i52_c2.py | Phase fractions and bulk density must agree with additive phase inventories. | correct | vacuous | — |
| i52_c3.py | Solids loading, heat capacity, and enthalpy must use consistent extensive inventories and normalization bases. | correct | vacuous | — |
| i156_c1.py | Additive liquid–solid volume closure and solid mass per slurry volume. | correct | vacuous | — |
| i156_c2.py | Packed-cake solid-volume closure; conditional cancellation of a common scalar shape factor from normalized resistance weights. | wrong | vacuous | — |
| i156_c3.py | Particle-volume and mass accounting, linear population scaling, and conversion between mass and molar flow. | wrong | vacuous | — |
| i177_c1.py | Additive liquid volumes and consistent composition and inventory bases. | correct | vacuous | — |
| i177_c2.py | Solid volume from the third number-distribution moment, with consistent mass and mole inventories. | wrong | vacuous | — |
| i177_c3.py | Mass–mole enthalpy conversion, Watson reference normalization, and consistency of independent temperature evaluations. | correct | vacuous | — |
| i269_c1.py | Species inventory consistency under additive liquid volumes and the implemented retained-mass update contract. | correct | vacuous | — |
| i269_c2.py | Ideal-gas equation of state, species inventory consistency, and conserved inventory during heating and compression. | correct | vacuous | — |
| i269_c3.py | Solid inventory from particle-size moments and mixture density; physical moments must also satisfy nonnegative-population constraints. | wrong | vacuous | — |

Reviewer verdict × execution outcome: correct/detects: 1, correct/vacuous: 15, wrong/vacuous: 5

---

## #18: Critical: [Phases] VaporPhase mass-basis enthalpy weights latent heat by mole fraction

Category: basis · touched: `PharmaPy/Phases.py` · pre `1c3a046fce` → post `4098d77661`


### i18_c1: Mass-specific and molar enthalpies of the same mixture are related by its mixture molar mass.

**Statement.** Vapor-phase specific enthalpy must be basis-consistent: the mass-basis value (J/kg) times the mixture molar mass (kg/mol) must equal the mole-basis value (J/mol), latent-heat term included.

$$
h_{\mathrm{mol}}=\overline{M}h_{\mathrm{mass}},\qquad \overline{M}=\sum_i x_iM_i
$$

**Symbols.** h_mol: mixture enthalpy in J/mol; h_mass: mixture enthalpy in J/kg; x_i: mole fraction; M_i: species molar mass in kg/mol; M̄: mixture molar mass in kg/mol.

**Assumptions.**
- Both enthalpies describe the same composition, temperature, and reference state.
- Species order is A, B, C, D, solvent, as confirmed in the fixture.

**Code under test.** PharmaPy/Phases.py: VaporPhase.__init__, VaporPhase.getEnthalpy (lines 659–735), and VaporPhase.getHeatVaporization; PharmaPy/ThermoModule.py: getEnthalpy and frac_to_frac. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. The relation follows independently from H/n=(H/m)(m/n), including every enthalpy contribution. The hardcoded molecular weights match the fixture and are converted correctly to kg/mol. Although both results come from getEnthalpy, the basis branches perform different conversions and weighting, so this is a meaningful consistency test. In the snapshot, line 730 weights deltaVap by mole fractions even when deltaVap is in J/kg of each species; that branch requires mass fractions. A failure caused by this discrepancy would identify an implementation defect. All selected temperatures are below every species critical temperature, and the relative tolerance is appropriate for these algebraic calculations.

**Problems noted.**
- Hardcoded molecular weights depend on the fixture's species order, which currently matches.
- The check cannot detect enthalpy errors shared consistently by both bases, such as omitting latent heat from both.
- Coverage is limited to scalar temperatures below all species critical temperatures.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.3); post: pass (1.71e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Felder, Rousseau, and Bullard, Elementary Principles of Chemical Processes, treatments of mass/molar specific properties and enthalpy.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus-noissue model=opus
# candidate: 1
ISSUE = 0
KIND = "dimensional"
STATEMENT = ("Vapor-phase specific enthalpy must be basis-consistent: the mass-basis "
             "value (J/kg) times the mixture molar mass (kg/mol) must equal the "
             "mole-basis value (J/mol), latent-heat term included.")
# Pure algebra (no solver): only floating-point round-off separates the two bases.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import VaporPhase

    path = "tests/Flowsheet/data/compound_database.json"
    mw = np.array([100.0, 50.0, 150.0, 250.0, 72.107])  # g/mol, from the data file

    cases = [
        (np.array([0.1, 0.2, 0.3, 0.15, 0.25]), 350.0),
        (np.array([0.5, 0.05, 0.05, 0.3, 0.1]), 320.0),
        (np.array([0.0, 0.7, 0.0, 0.0, 0.3]), 400.0),
    ]

    worst = 0.0
    for x, temp in cases:
        x = x / x.sum()
        vap = VaporPhase(path, temp=temp, moles=1.0, mole_frac=x,
                         check_input=False, verbose=False)
        mw_av = float(np.dot(x, mw)) / 1000.0  # kg/mol, computed independently

        h_mass = float(np.squeeze(vap.getEnthalpy(temp=temp, mole_frac=x,
                                                  basis='mass')))
        h_mole = float(np.squeeze(vap.getEnthalpy(temp=temp, mole_frac=x,
                                                  basis='mole')))

        res = abs(h_mass * mw_av - h_mole) / max(abs(h_mole), 1e-12)
        worst = max(worst, res)

    return worst

```
</details>


### i18_c2: Component mass and mole accounting, with additive liquid component volumes under the implemented mixing model.

**Statement.** For a liquid phase given total mass and mass fractions, moles must equal sum_i m*w_i/MW_i, volume must equal sum_i m*w_i/rho_i (ideal mixing), and mole fractions must be (w_i/MW_i)/sum_j(w_j/MW_j), within [0,1] and summing to 1.

$$
n=m\sum_i\frac{w_i}{M_i},\qquad V=m\sum_i\frac{w_i}{\rho_i},\qquad x_i=\frac{w_i/M_i}{\sum_j w_j/M_j},\qquad m=n\sum_i x_iM_i,\qquad \sum_i x_i=1,\quad 0\le x_i\le1
$$

**Symbols.** m: total mass in kg; n: total amount in mol; V: volume in m³; w_i and x_i: mass and mole fractions; M_i: molar mass in kg/mol; rho_i: pure-component liquid density in kg/m³.

**Assumptions.**
- Liquid component volumes are additive, with zero excess mixing volume.
- Pure-component liquid densities are constant, as implemented by getDensityPure.
- Input fractions are nonnegative and normalized; molecular weights and densities are positive.

**Code under test.** PharmaPy/Phases.py: LiquidPhase.__init__, __calcComposition, __set_amounts (lines 221–246), and updatePhase (lines 290–338); PharmaPy/ThermoModule.py: frac_to_frac, frac_to_conc, and getDensityMix. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. The mole and composition expectations follow from component amounts n_i=mw_i/M_i. The volume expectation follows from additive component volumes, matching getDensityMix's reciprocal-density rule. The candidate uses independently supplied fixture constants rather than calling the conversion or density methods to generate expectations. The factors of 1000 correctly handle the fixture's g/mol units. updatePhase defaults mass and volume to zero, so specifying moles genuinely exercises the moles-driven amount branch. No solver or numerical quadrature justifies errors approaching the stated tolerance.

**Problems noted.**
- Additive volume is not a universal law for real liquids; it is acceptable here because the code explicitly implements that model.
- Hardcoded densities and molecular weights depend on fixture values and species order, which currently match.
- The check covers mass-driven initialization and moles-driven updates, but not volume-driven initialization or concentration inputs.

**Execution.** did not trigger (holds before and after). Pre: pass (2.22e-16); post: pass (2.22e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Felder, Rousseau, and Bullard, Elementary Principles of Chemical Processes, treatments of process variables, composition, density, and specific gravity.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus-noissue model=opus
# candidate: 2
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("For a liquid phase given total mass and mass fractions, moles must equal "
             "sum_i m*w_i/MW_i, volume must equal sum_i m*w_i/rho_i (ideal mixing), and "
             "mole fractions must be (w_i/MW_i)/sum_j(w_j/MW_j), within [0,1] and summing to 1.")
# Pure algebra, no solver: round-off only.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import LiquidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    mw = np.array([100.0, 50.0, 150.0, 250.0, 72.107])      # g/mol
    rho = np.array([1230.0, 864.7, 1200.0, 867.1, 887.6])   # kg/m3

    cases = [
        (np.array([0.1, 0.2, 0.3, 0.15, 0.25]), 2.0),
        (np.array([0.0, 0.0, 0.4, 0.0, 0.6]), 0.37),
        (np.array([0.2, 0.2, 0.2, 0.2, 0.2]), 15.0),
    ]

    worst = 0.0
    for w, mass in cases:
        w = w / w.sum()
        liq = LiquidPhase(path, temp=300.0, mass=mass, mass_frac=w,
                          verbose=False, check_input=False)

        moles_exp = np.sum(mass * w / mw) * 1000.0   # mol
        vol_exp = np.sum(mass * w / rho)             # m3
        x_exp = (w / mw) / np.sum(w / mw)

        x = np.asarray(liq.mole_frac, dtype=float)
        worst = max(worst,
                    abs(liq.mass - mass) / mass,
                    abs(liq.moles - moles_exp) / moles_exp,
                    abs(liq.vol - vol_exp) / vol_exp,
                    np.max(np.abs(x - x_exp)),
                    abs(x.sum() - 1.0),
                    max(0.0, -x.min()), max(0.0, x.max() - 1.0))

        # Specify by moles instead: mass must close as n * sum(x_i MW_i)
        n = 7.5
        liq.updatePhase(mass_frac=w, moles=n)
        mass_exp = n * np.dot(x_exp, mw) / 1000.0
        worst = max(worst,
                    abs(liq.moles - n) / n,
                    abs(liq.mass - mass_exp) / mass_exp,
                    abs(liq.vol - np.sum(mass_exp * w / rho)) /
                    np.sum(mass_exp * w / rho))

    return float(worst)

```
</details>


### i18_c3: At fixed thermodynamic state and composition, mass and amount are extensive, while composition and specific enthalpy are intensive.

**Statement.** Scaling the amount of a vapor phase scales mass and moles by the same factor, leaves intensive properties (fractions, specific enthalpy) unchanged, and keeps mass = moles * sum(x_i MW_i).

$$
m(k)=k m(1),\qquad n(k)=k n(1),\qquad h_{\mathrm{mass}}(k)=h_{\mathrm{mass}}(1),\qquad m=n\overline{M},\qquad \overline{M}=\sum_i x_iM_i,\qquad w_i=\frac{x_iM_i}{\overline{M}}
$$

**Symbols.** k: positive amount scaling factor; m: mass in kg; n: amount in mol; h_mass: specific enthalpy in J/kg; x_i and w_i: mole and mass fractions; M_i: species molar mass in kg/mol; M̄: mixture molar mass.

**Assumptions.**
- Temperature, composition, and thermodynamic conditions are unchanged during scaling.
- The bulk phase model has no amount-dependent surface or finite-size contributions.
- The molecular weights follow the fixture's species order.

**Code under test.** PharmaPy/Phases.py: VaporPhase.__init__, updatePhase (lines 570–612), __set_amounts (lines 544–568), and getEnthalpy; initialization also calls LiquidPhase. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. The candidate independently computes mass and mass fractions from supplied mole fractions and fixture molecular weights. It then exercises VaporPhase's own update and amount-setting methods at three amounts. The baseline has k=1, so the subsequent scaling comparisons use the correct reference. Comparing enthalpy across amounts is a valid metamorphic test of intensivity, although it supplies no absolute enthalpy reference. Combined with the independent mass and composition expectations, the candidate is meaningfully falsifiable. The algebraic tolerance is appropriate.

**Problems noted.**
- The enthalpy comparison permits any amount-independent enthalpy error, including the existing latent-heat basis inconsistency.
- Mole fractions are resupplied on every update and are not read back explicitly, limiting coverage of composition retention.
- Hardcoded molecular weights match the current fixture but require maintenance if its values or ordering change.
- The check does not validate vapor volume or its equation of state.

**Execution.** did not trigger (holds before and after). Pre: pass (1.11e-16); post: pass (1.11e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Callen, Thermodynamics and an Introduction to Thermostatistics, treatment of extensive parameters and intensive properties.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus-noissue model=opus
# candidate: 3
ISSUE = 0
KIND = "metamorphic"
STATEMENT = ("Scaling the amount of a vapor phase scales mass and moles by the same "
             "factor, leaves intensive properties (fractions, specific enthalpy) "
             "unchanged, and keeps mass = moles * sum(x_i MW_i).")
# Pure algebra, no solver: round-off only.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import VaporPhase

    path = "tests/Flowsheet/data/compound_database.json"
    mw = np.array([100.0, 50.0, 150.0, 250.0, 72.107])  # g/mol

    x = np.array([0.3, 0.1, 0.2, 0.1, 0.3])
    temp = 340.0
    w_exp = x * mw / np.dot(x, mw)

    worst = 0.0
    base = None
    for k in (1.0, 3.0, 0.25):
        n = 2.0 * k
        vap = VaporPhase(path, temp=temp, moles=1.0, mole_frac=x,
                         check_input=False, verbose=False)
        vap.updatePhase(mole_frac=x, moles=n)

        mass_exp = n * np.dot(x, mw) / 1000.0  # kg
        w = np.asarray(vap.mass_frac, dtype=float)
        h = float(np.squeeze(vap.getEnthalpy(temp=temp, basis='mass')))

        worst = max(worst,
                    abs(vap.moles - n) / n,
                    abs(vap.mass - mass_exp) / mass_exp,
                    np.max(np.abs(w - w_exp)),
                    abs(w.sum() - 1.0))

        if base is None:
            base = (vap.mass, vap.moles, h)
        else:
            m0, n0, h0 = base
            worst = max(worst,
                        abs(vap.mass - k * m0) / (k * m0),
                        abs(vap.moles - k * n0) / (k * n0),
                        abs(h - h0) / max(abs(h0), 1e-12))

    return float(worst)

```
</details>


## #50: High: [Phases] SolidPhase moles use stale mass and miss kg-to-g conversion

Category: units · touched: `PharmaPy/Phases.py` · pre `3350574d80` → post `bcb8f2314d`


### i50_c1: Species inventory conservation, additive liquid volumes, and extensivity at fixed composition.

**Statement.** For an ideal-mixing LiquidPhase, mass, volume and moles must agree with m = sum(n_i*MW_i), V = sum(m_i/rho_i) whichever of mass, vol or moles is specified; species inventories c_i*V must equal m*w_i/MW_i; and doubling the amount doubles every extensive quantity.

$$
n_i=\frac{1000mw_i}{M_i},\quad n=\sum_i n_i,\quad x_i=\frac{n_i}{n},\quad V=m\sum_i\frac{w_i}{\rho_i},\quad 1000c_iV=n_i,\quad C_iV=mw_i,\quad (m,V,n)\mapsto\lambda(m,V,n)
$$

**Symbols.** m: mass in kg; w_i: species mass fraction; M_i: molecular weight in g/mol; rho_i: pure-liquid density in kg/m³; n_i and n: species and total amounts in mol; x_i: mole fraction; V: volume in m³; c_i: molar concentration in mol/L; C_i: mass concentration in kg/m³; lambda: amount scaling factor.

**Assumptions.**
- Normalized composition and positive molecular weights and densities.
- Additive constituent volumes with constant pure-liquid densities, as implemented by getDensityMix.
- Scaling preserves temperature, pressure, and composition.

**Code under test.** PharmaPy/Phases.py: LiquidPhase.__init__, __calcComposition, __set_amounts, and updatePhase; inherited ThermoModule.py composition and density conversions. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. The expected inventories and volume follow independently from molecular weights, supplied fractions, and additive constituent volumes. The constructor calls cover mass, volume, and mole specifications and both fraction bases; updatePhase exercises extensive scaling. The concentration factors correctly convert mol/L to mol/m³. A relative tolerance of 1e-6 comfortably accommodates these algebraic calculations.

**Problems noted.**
- Volume additivity is a model assumption, not a universal property of liquid mixtures; it is appropriate for the implemented density rule.
- The fixed five-element compositions depend on the supplied database retaining its species count and ordering.
- The scaling check covers volume and total moles, but does not explicitly recheck species inventories after updatePhase.

**Execution.** did not trigger (holds before and after). Pre: pass (2.13e-16); post: pass (2.13e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Felder, Rousseau, and Bullard, Elementary Principles of Chemical Processes, material balances and physical properties.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus-noissue model=opus
# candidate: 1
ISSUE = 50
KIND = "balance_closure"
STATEMENT = ("For an ideal-mixing LiquidPhase, mass, volume and moles must agree "
             "with m = sum(n_i*MW_i), V = sum(m_i/rho_i) whichever of mass, vol or "
             "moles is specified; species inventories c_i*V must equal m*w_i/MW_i; "
             "and doubling the amount doubles every extensive quantity.")
# Purely algebraic (no solver): only floating-point round-off is expected.
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import LiquidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        data = json.load(f)
    names = list(data.keys())
    mw = np.array([data[n]["mw"] for n in names], dtype=float)        # g/mol
    rho = np.array([data[n]["rho_liq"] for n in names], dtype=float)  # kg/m3

    w = np.array([0.1, 0.2, 0.3, 0.15, 0.25])
    m = 2.0  # kg

    # Independent expectations (ideal mixing, volume additivity)
    vol_exp = m * np.sum(w / rho)                  # m3
    n_i_exp = m * 1000.0 * w / mw                  # mol of each species
    moles_exp = n_i_exp.sum()
    x_exp = n_i_exp / moles_exp

    def rel(a, b):
        a = np.asarray(a, dtype=float)
        b = np.asarray(b, dtype=float)
        return float(np.max(np.abs(a - b) / np.maximum(np.abs(b), 1e-300)))

    res = []

    # (a) mass specified
    la = LiquidPhase(path, mass=m, mass_frac=w, verbose=False)
    res += [rel(la.vol, vol_exp), rel(la.moles, moles_exp),
            rel(la.mole_frac, x_exp)]
    # species inventory from concentrations: mol/L == kmol/m3
    res.append(rel(np.asarray(la.mole_conc) * la.vol * 1000.0, n_i_exp))
    res.append(rel(np.asarray(la.mass_conc) * la.vol, m * w))

    # (b) volume specified
    lb = LiquidPhase(path, vol=vol_exp, mass_frac=w, verbose=False)
    res += [rel(lb.mass, m), rel(lb.moles, moles_exp)]

    # (c) moles specified
    lc = LiquidPhase(path, moles=moles_exp, mass_frac=w, verbose=False)
    res += [rel(lc.mass, m), rel(lc.vol, vol_exp)]

    # (d) mole-fraction input gives the same state
    ld = LiquidPhase(path, mass=m, mole_frac=x_exp, verbose=False)
    res += [rel(ld.mass_frac, w), rel(ld.vol, vol_exp),
            rel(ld.moles, moles_exp)]

    # (e) extensive scaling via updatePhase
    la.updatePhase(mass=2.0 * m)
    res += [rel(la.vol, 2.0 * vol_exp), rel(la.moles, 2.0 * moles_exp)]

    return max(res)

```
</details>


### i50_c2: The third size-distribution moment determines solid volume; a distribution per reference volume gives solid volume fraction and mass concentration, rather than total volume and mass.

**Statement.** For a SolidPhase built from a crystal size distribution, the solid mass must equal rho_s * kv * mu3 (mu3 in m3/m3), and the moments must be the size integrals of the distribution in SI units (um -> m).

$$
\mu_j=10^{-6j}\int_0^{L} a^j f(a)\,da,\quad \phi_s=k_v\mu_3,\quad \frac{m_s}{V_{\mathrm{ref}}}=\rho_s k_v\mu_3,\quad V_s=V_{\mathrm{ref}}k_v\mu_3;\qquad M_3=V_{\mathrm{ref}}\mu_3,\quad m_s=\rho_s k_vM_3
$$

**Symbols.** a and L: size coordinate and upper limit in µm; f(a): number distribution in #/(m³ reference volume·µm); mu_j: SI size moment per reference volume; phi_s: solid volume fraction; k_v: dimensionless particle volume shape factor; rho_s: solid material density in kg/m³; V_ref: reference suspension volume in m³; V_s: total solid volume in m³; m_s: total solid mass in kg; M_3: third moment of the total particle distribution, in m³.

**Assumptions.**
- Particle volume is k_v times the cube of particle size.
- All particle sizes share the specified composition and material density.
- A distribution normalized per suspension volume must be distinguished from a total particle distribution.

**Code under test.** PharmaPy/Phases.py: SolidPhase.__init__, getDistribution, convert_distribution, getMoments, and getDensity. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-05 (relative).

**Reviewer** (codex:gpt-6.1-sol): **wrong**, high confidence. The candidate explicitly assigns nb units #/m³/µm and mu3 units m³/m³, but compares k_v*mu3 to sb.vol in m³ and rho_mix*k_v*mu3 to sb.mass in kg. Those expected quantities are respectively a volume fraction and a mass concentration; a reference-volume factor is missing. The implementation's mass-specified conversion instead constructs a total distribution, explicitly commented number/um. MixedPhases.py confirms this distinction by dividing SolidPhase.distrib by slurry volume and treating rho*k_v*mu3 of that normalized distribution as kg/m³. The analytic moment values and stated trapezoidal error do not resolve this basis inconsistency.

**Problems noted.**
- The stated mass equation equates kg/m³ with kg.
- Case B equates a dimensionless solid volume fraction with total solid volume in m³.
- Case A uses total particle moments produced from a supplied mass but labels its third moment as a volume-normalized moment.
- No reference suspension volume is specified. The check requires either total-distribution units throughout or an explicit reference volume and corresponding scaling.
- Case A's exact closure relies on the selected uniform-grid normalization and zero-endpoint trapezoidal cancellation.

**Execution.** did not trigger (holds before and after). Pre: pass (2.5e-07); post: pass (2.5e-07).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Randolph and Larson, Theory of Particulate Processes, population balances and distribution moments.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus-noissue model=opus
# candidate: 2
ISSUE = 50
KIND = "balance_closure"
STATEMENT = ("For a SolidPhase built from a crystal size distribution, the solid "
             "mass must equal rho_s * kv * mu3 (mu3 in m3/m3), and the moments must "
             "be the size integrals of the distribution in SI units (um -> m).")
# Case A is algebraically exact (zero end values make the trapezoid sum exact),
# so it only carries round-off. Case B compares mu3 with the analytic integral of
# x^3; the trapezoid error is about 2.5e-7 relative on this grid. 1e-5 sits
# above both and far below any unit or shape-factor error (factor >= 2).
TOLERANCE = 1e-5


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        data = json.load(f)
    names = list(data.keys())
    rho_s = np.array([data[n]["rho_solid"] for n in names], dtype=float)

    w = np.array([0.6, 0.1, 0.1, 0.1, 0.1])
    rho_mix = 1.0 / np.sum(w / rho_s)   # kg/m3, volume additivity
    kv = 0.5

    def rel(a, b):
        return abs(float(a) - float(b)) / max(abs(float(b)), 1e-300)

    res = []

    # Case A: mass given, volume-percent distribution
    x = np.linspace(1.0, 500.0, 100)  # um, uniform grid
    v = np.exp(-0.5 * ((x - 200.0) / 40.0) ** 2)
    v[0] = 0.0
    v[-1] = 0.0
    m = 0.3  # kg
    sa = SolidPhase(path, mass=m, mass_frac=w.copy(), x_distrib=x,
                    distrib=v, distrib_type='vol_perc', kv=kv)
    mu3 = sa.moments[3]                    # m3 / m3
    res.append(rel(rho_mix * kv * mu3, m))
    res.append(rel(sa.vol, m / rho_mix))

    # Case B: number distribution given (mass = 0), uniform n on [0, L]
    L = 100.0          # um
    n0 = 1e9           # #/m3/um
    xb = np.linspace(0.0, L, 2001)
    nb = n0 * np.ones_like(xb)
    sb = SolidPhase(path, mass=0, mass_frac=w.copy(), x_distrib=xb,
                    distrib=nb, kv=kv)
    mu0_exp = n0 * L                       # #/m3
    mu1_exp = n0 * L ** 2 / 2 * 1e-6       # m/m3
    mu3_exp = n0 * L ** 4 / 4 * 1e-18      # m3/m3
    res.append(rel(sb.moments[0], mu0_exp))
    res.append(rel(sb.moments[1], mu1_exp))
    res.append(rel(sb.moments[3], mu3_exp))
    res.append(rel(sb.vol, kv * mu3_exp))
    res.append(rel(sb.mass, rho_mix * kv * mu3_exp))

    return max(res)

```
</details>


### i50_c3: Consistently referenced vapor and liquid enthalpies differ by the latent heat, and molar and mass-specific properties are related by mixture molecular weight.

**Statement.** Enthalpy is a state function, so vapor minus liquid enthalpy of a pure species at its latent-heat reference temperature must equal delta_hvap (J/mol, or delta_hvap/MW*1000 in J/kg), and mass-basis and mole-basis H and Cp of one mixture must satisfy X_mole = X_mass*MW_av/1000.

$$
\bar h_v(T_r)-\bar h_l(T_r)=\Delta\bar h_{\mathrm{vap},r},\quad h_v(T_r)-h_l(T_r)=\frac{1000\Delta\bar h_{\mathrm{vap},r}}{M_A},\quad \bar h=\frac{\bar M}{1000}h,\quad \bar C_p=\frac{\bar M}{1000}c_p,\quad \bar M=\sum_i x_iM_i
$$

**Symbols.** T_r: species A's latent-heat reference temperature; barred h: molar enthalpy in J/mol; unbarred h: mass-specific enthalpy in J/kg; Delta barred h_vap,r: reference molar latent heat; M_A and M_i: molecular weights in g/mol; x_i: mole fractions; barred M: mixture molecular weight in g/mol; barred C_p: molar heat capacity in J/(mol·K); c_p: mass-specific heat capacity in J/(kg·K); subscripts v and l: vapor and liquid.

**Assumptions.**
- Liquid and vapor enthalpies use the same liquid reference state.
- Pressure effects on enthalpy are neglected, consistently with these property methods.
- All evaluated temperatures are below every species' critical temperature.
- Both property bases describe the same normalized mixture composition.

**Code under test.** PharmaPy/Phases.py: LiquidPhase and VaporPhase constructors, their getEnthalpy methods, VaporPhase.getHeatVaporization, and LiquidPhase.getCp; inherited ThermoModule.py property and composition methods. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. VaporPhase documents a liquid reference state and, below the critical temperatures, combines liquid sensible enthalpy with latent heat. At A's reference temperature, the latent-heat correlation must reproduce the independently supplied database value. The mixture conversion factor is calculated from input composition and database molecular weights, independently of the returned properties. The separate mass and mole branches are meaningfully checked, and 1e-6 is suitable for these algebraic evaluations.

**Problems noted.**
- The state-function premise alone does not establish the latent-heat equality; compatible phase references are essential and are implemented here.
- The latent-heat assertion relies on the model's pressure-independent enthalpy approximation.
- The check covers pure-species latent heat only for A and heat-capacity basis consistency only for liquid.
- Shared errors in both property bases can escape the basis checks; the absolute latent-heat assertion provides an additional independent constraint.

**Execution.** did not trigger (holds before and after). Pre: pass (1.92e-16); post: pass (1.92e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Smith, Van Ness, and Abbott, Introduction to Chemical Engineering Thermodynamics, enthalpy, heat capacities, and phase transitions.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus-noissue model=opus
# candidate: 3
ISSUE = 50
KIND = "dimensional"
STATEMENT = ("Enthalpy is a state function, so vapor minus liquid enthalpy of a "
             "pure species at its latent-heat reference temperature must equal "
             "delta_hvap (J/mol, or delta_hvap/MW*1000 in J/kg), and mass-basis "
             "and mole-basis H and Cp of one mixture must satisfy "
             "X_mole = X_mass*MW_av/1000.")
# Algebraic evaluations only (no solver); round-off on values around 1e3 to 1e5.
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import LiquidPhase, VaporPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        data = json.load(f)
    names = list(data.keys())
    mw = np.array([data[n]["mw"] for n in names], dtype=float)

    def rel(a, b):
        return abs(float(a) - float(b)) / max(abs(float(b)), 1e-300)

    res = []

    # Pure species A at its tref_hvap (Watson factor = 1)
    iA = names.index("A")
    T_ref_vap = float(data["A"]["tref_hvap"])
    dh_A = float(data["A"]["delta_hvap"])       # J/mol
    x_pure = np.zeros(len(names))
    x_pure[iA] = 1.0

    liq = LiquidPhase(path, temp=T_ref_vap, mass=1.0, mole_frac=x_pure,
                      verbose=False)
    vap = VaporPhase(path, temp=T_ref_vap, mass=1.0, mole_frac=x_pure,
                     verbose=False)

    hv_mole = vap.getEnthalpy(temp=T_ref_vap, mole_frac=x_pure, basis='mole')
    hl_mole = liq.getEnthalpy(temp=T_ref_vap, mole_frac=x_pure, basis='mole')
    res.append(rel(hv_mole - hl_mole, dh_A))

    hv_mass = vap.getEnthalpy(temp=T_ref_vap, mass_frac=x_pure.copy(),
                              basis='mass')
    hl_mass = liq.getEnthalpy(temp=T_ref_vap, mass_frac=x_pure.copy(),
                              basis='mass')
    res.append(rel(hv_mass - hl_mass, dh_A / mw[iA] * 1000.0))

    # Mixture: basis consistency at T = 350 K (subcritical for all species)
    T = 350.0
    x = np.array([0.15, 0.25, 0.2, 0.1, 0.3])
    mw_av = float(np.dot(x, mw))  # g/mol

    liq_m = LiquidPhase(path, temp=T, mass=1.0, mole_frac=x, verbose=False)
    vap_m = VaporPhase(path, temp=T, mass=1.0, mole_frac=x, verbose=False)

    hl_mo = liq_m.getEnthalpy(temp=T, mole_frac=x, basis='mole')
    hl_ma = liq_m.getEnthalpy(temp=T, mole_frac=x, basis='mass')
    res.append(rel(hl_ma * mw_av / 1000.0, hl_mo))

    hv_mo = vap_m.getEnthalpy(temp=T, mole_frac=x, basis='mole')
    hv_ma = vap_m.getEnthalpy(temp=T, mole_frac=x, basis='mass')
    res.append(rel(hv_ma * mw_av / 1000.0, hv_mo))

    cp_mo = liq_m.getCp(temp=T, mole_frac=x, basis='mole')
    cp_ma = liq_m.getCp(temp=T, mole_frac=x, basis='mass')
    res.append(rel(cp_ma * mw_av / 1000.0, cp_mo))

    return max(res)

```
</details>


## #51: High: [Phases] SolidPhase.updatePhase drops shape factor kv when recomputing mass and volume

Category: conservation · touched: `PharmaPy/Phases.py` · pre `0d5142d9a1` → post `ad72512c43`


### i51_c1: Total molecular moles equal the sum of species mole inventories; solid volume determines mass through the model's additive-volume density.

**Statement.** Solid-phase moles must equal the species mole inventory sum_i m*w_i/MW_i (kg -> g), both when mass is given directly and when it is derived from the moments as kv*mu3*rho_mix.

$$
n=10^3m\sum_i\frac{w_i}{M_i},\qquad m=k_v\mu_3\rho_s,\qquad \rho_s^{-1}=\sum_i\frac{w_i}{\rho_i}
$$

**Symbols.** n: total mol; m: mass in kg; w_i: species mass fraction; M_i: species molar mass in g/mol; rho_i and rho_s: pure and mixture solid densities in kg/m^3; k_v: dimensionless volume shape factor; mu_3: total third size moment in m^3.

**Assumptions.**
- Mass fractions are normalized and species molar masses are positive.
- Solid constituent volumes are additive, as implemented by getDensityMix.
- The supplied third moment is an absolute SI moment, consistent with getMoments and the constructor's actual calculation.

**Code under test.** PharmaPy/Phases.py: SolidPhase.__init__, SolidPhase.getDensity; PharmaPy/ThermoModule.py: frac_to_frac, getDensityMix. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. The expected mole inventory comes from independently supplied mass, composition, and database molar masses. For the moments branch, additive constituent volumes and particle geometry independently determine mass. Neither expectation calls a phase conversion method or reads the calculated mole amount. The algebraic tolerance is appropriate.

**Problems noted.**
- The moments parameter docstring says micrometre powers, but the executable constructor and getMoments use SI moments; this check follows the executable convention.
- The lower moments supplied are not a realizable nonnegative size distribution; only mu_3 enters the tested inventory calculation, so this does not invalidate the inventory identity.
- Does not cover distributions, updatePhase, or nonfinite outputs explicitly.

**Execution.** did not trigger (holds before and after). Pre: pass (2.55e-16); post: pass (2.55e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Felder, Rousseau, and Bullard, Elementary Principles of Chemical Processes, Chapter 3; Randolph and Larson, Theory of Particulate Processes, for distribution moments and particle volume.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus-noissue model=opus
# candidate: 1
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("Solid-phase moles must equal the species mole inventory "
             "sum_i m*w_i/MW_i (kg -> g), both when mass is given directly and "
             "when it is derived from the moments as kv*mu3*rho_mix.")
# Pure algebra on a few floats (no solver); 1e-6 is far above round-off
# (~1e-15) and far below any unit/basis error (factor 1e3 or MW ratios).
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        raw = json.load(f)
    raw.pop("interaction", None)
    mw = np.array([float(v["mw"]) for v in raw.values()])          # g/mol
    rho = np.array([float(v["rho_solid"]) for v in raw.values()])  # kg/m3

    def expected_moles(mass_kg, w):
        w = np.asarray(w, dtype=float)
        return float(np.sum(mass_kg * 1000.0 * w / mw))  # mol

    worst = 0.0
    comps = [
        [0.2, 0.2, 0.2, 0.2, 0.2],
        [0.5, 0.1, 0.15, 0.05, 0.2],
        [0.05, 0.6, 0.1, 0.2, 0.05],
    ]

    # Case A: mass given directly
    for w in comps:
        for mass in (0.37, 2.5):
            sol = SolidPhase(path, mass=mass, mass_frac=list(map(float, w)))
            exp = expected_moles(mass, w)
            worst = max(worst, abs(float(sol.moles) - exp) / max(abs(exp), 1e-300))

    # Case B: mass derived from moments (mass=0): m = kv * mu3 * rho_mix
    for w in comps:
        for kv in (1.0, 0.5):
            mu3 = 1.3e-3  # m3
            moments = np.array([1.0e9, 1.0e5, 1.0e1, mu3])
            sol = SolidPhase(path, mass=0, mass_frac=list(map(float, w)),
                             moments=moments, kv=kv)
            wa = np.asarray(w, dtype=float)
            rho_mix = 1.0 / np.sum(wa / rho)
            mass_exp = kv * mu3 * rho_mix
            worst = max(worst, abs(float(sol.mass) - mass_exp) / mass_exp)
            exp = expected_moles(mass_exp, w)
            worst = max(worst, abs(float(sol.moles) - exp) / max(abs(exp), 1e-300))

    return float(worst)

```
</details>


### i51_c2: At fixed composition, molecular amount is extensive and independent of the route used to specify the same mass.

**Statement.** Moles are extensive and depend only on mass and composition: scaling solid mass by lambda scales moles by lambda, and a solid built from moments has the same moles as one built from the equal mass directly.

$$
n(\lambda m,\mathbf{w})=\lambda n(m,\mathbf{w}),\qquad n_{\mathrm{moments}}=n(m_{\mathrm{moments}},\mathbf{w}),\qquad m>0\Rightarrow n>0
$$

**Symbols.** n: total molecular amount in mol; m: solid mass in kg; w: fixed species mass-fraction vector; lambda: positive dimensionless scaling factor; m_moments: mass returned by construction from moments.

**Assumptions.**
- Composition remains fixed during scaling.
- Moles denote molecular amount rather than particle count.
- Both constructor routes represent the same chemical species and composition.

**Code under test.** PharmaPy/Phases.py: SolidPhase.__init__, including explicit-mass and moments-derived-mass branches. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. The scaling expectation is the independently prescribed lambda. Using the returned mass for a second construction tests a meaningful relation between constructor routes: unequal conversion behavior can violate it. This is a valid metamorphic check, although it does not establish absolute mole accuracy. No solver or quadrature error requires a larger tolerance.

**Problems noted.**
- A common multiplicative error, including a shared kg/g conversion error, can pass both relations; this limits coverage without making the relations tautological.
- Reading from_mom.mass means the check cannot establish that the moments-to-mass conversion itself is correct.
- The lower moments violate moment realizability, but they are unused in the tested conversion.
- Does not cover updatePhase or explicitly reject all nonfinite outputs.

**Execution.** did not trigger (holds before and after). Pre: pass (1.39e-16); post: pass (1.39e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Callen, Thermodynamics and an Introduction to Thermostatistics, Chapter 1, on extensive parameters.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus-noissue model=opus
# candidate: 2
ISSUE = 0
KIND = "metamorphic"
STATEMENT = ("Moles are extensive and depend only on mass and composition: "
             "scaling solid mass by lambda scales moles by lambda, and a solid "
             "built from moments has the same moles as one built from the "
             "equal mass directly.")
# Ratios of algebraic outputs; round-off ~1e-15, so 1e-6 cleanly separates
# noise from any non-linear or path-dependent mole computation.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    w = [0.3, 0.25, 0.1, 0.15, 0.2]
    worst = 0.0

    # Scaling
    m0 = 0.8
    base = SolidPhase(path, mass=m0, mass_frac=list(w))
    for lam in (0.1, 3.7, 250.0):
        scaled = SolidPhase(path, mass=lam * m0, mass_frac=list(w))
        ratio = float(scaled.moles) / float(base.moles)
        worst = max(worst, abs(ratio - lam) / lam)

    # Path independence: moments-derived mass vs explicit equal mass
    kv = 0.5
    moments = np.array([2.0e9, 3.0e5, 4.0e1, 2.2e-3])
    from_mom = SolidPhase(path, mass=0, mass_frac=list(w),
                          moments=moments, kv=kv)
    m_equiv = float(from_mom.mass)
    direct = SolidPhase(path, mass=m_equiv, mass_frac=list(w))
    worst = max(worst, abs(float(from_mom.moles) - float(direct.moles))
                / max(abs(float(direct.moles)), 1e-300))

    # Moles must be strictly positive for positive mass
    if not (float(base.moles) > 0 and float(from_mom.moles) > 0):
        return 1.0

    return float(worst)

```
</details>


### i51_c3: Mixture molar mass is the mass-fraction harmonic mean of species molar masses, and mole fractions form a normalized composition.

**Statement.** For liquid and solid phases the average molar mass must be the mass-fraction harmonic mean 1/sum(w_i/MW_i) [g/mol], and mass[kg]*1000/moles must equal it; mole fractions must sum to 1.

$$
\overline{M}=\left(\sum_i\frac{w_i}{M_i}\right)^{-1}=\frac{10^3m}{n},\qquad \sum_i x_i=1,\qquad 0\le x_i\le1
$$

**Symbols.** M_bar: mixture molar mass in g/mol; M_i: species molar mass in g/mol; w_i: species mass fraction; x_i: species mole fraction; m: phase mass in kg; n: total molecular amount in mol.

**Assumptions.**
- Mass fractions are normalized and nonnegative.
- Database molar masses correspond to the species order used by the constructors.
- The reported moles count the same molecular species used to define composition.

**Code under test.** PharmaPy/Phases.py: SolidPhase.__init__, LiquidPhase.__init__, LiquidPhase.__calcComposition, LiquidPhase.__set_amounts; PharmaPy/ThermoModule.py: frac_to_frac. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. The harmonic-mean expectation follows from species mass and mole definitions using raw database inputs. The constructors instead obtain average molar mass from converted mole fractions, so the expectation does not reuse their conversion path. The mass-to-moles comparison provides an independent absolute unit check. These identities require no ideal-mixing assumption, and the tolerance is reasonable.

**Problems noted.**
- The fixture must retain five species in matching database order; ParseDatabase currently preserves that order.
- Mole-fraction normalization and bounds alone do not verify each individual species mole fraction.
- Covers only explicit-mass construction, not moments-derived mass or updates.
- Does not explicitly reject nonfinite outputs; NaNs can be masked by the residual accumulation.

**Execution.** did not trigger (holds before and after). Pre: pass (2.22e-16); post: pass (2.22e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Felder, Rousseau, and Bullard, Elementary Principles of Chemical Processes, Chapter 3, on molecular weight and mass and mole fractions.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus-noissue model=opus
# candidate: 3
ISSUE = 0
KIND = "dimensional"
STATEMENT = ("For liquid and solid phases the average molar mass must be the "
             "mass-fraction harmonic mean 1/sum(w_i/MW_i) [g/mol], and "
             "mass[kg]*1000/moles must equal it; mole fractions must sum to 1.")
# Closed-form algebra only; 1e-6 is well above round-off and well below a
# kg/g (1e3) slip or arithmetic-vs-harmonic averaging error (>1% here).
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import SolidPhase, LiquidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        raw = json.load(f)
    raw.pop("interaction", None)
    mw = np.array([float(v["mw"]) for v in raw.values()])  # g/mol

    comps = [
        [0.2, 0.2, 0.2, 0.2, 0.2],
        [0.6, 0.1, 0.1, 0.1, 0.1],
        [0.05, 0.05, 0.3, 0.5, 0.1],
    ]
    worst = 0.0
    for w in comps:
        wa = np.asarray(w, dtype=float)
        mw_exp = 1.0 / np.sum(wa / mw)
        mass = 1.7  # kg

        sol = SolidPhase(path, mass=mass, mass_frac=list(map(float, w)))
        liq = LiquidPhase(path, mass=mass, mass_frac=list(map(float, w)),
                          verbose=False)

        for ph in (sol, liq):
            mw_av = float(ph.mw_av)
            worst = max(worst, abs(mw_av - mw_exp) / mw_exp)
            mw_from_amounts = float(ph.mass) * 1000.0 / float(ph.moles)
            worst = max(worst, abs(mw_from_amounts - mw_exp) / mw_exp)
            xs = np.asarray(ph.mole_frac, dtype=float)
            worst = max(worst, abs(xs.sum() - 1.0))
            if np.any(xs < 0) or np.any(xs > 1):
                worst = max(worst, 1.0)

    return float(worst)

```
</details>


## #52: High: [MixedPhases] Slurry and Cake volume calculations omit solid shape factor kv

Category: conservation · touched: `PharmaPy/MixedPhases.py` · pre `bcb8f2314d` → post `05f94e0867`


### i52_c1: Conservation of enthalpy during adiabatic mixing at constant pressure with unchanged phase inventories.

**Statement.** Adiabatic mixing of a liquid and a solid phase into a Slurry conserves enthalpy: m_L*h_L(T_L) + m_S*h_S(T_S) = m_L*h_L(T) + m_S*h_S(T) at the slurry temperature T.

$$
m_L h_L(T_L)+m_S h_S(T_S)=m_L h_L(T_f)+m_S h_S(T_f)
$$

**Symbols.** m_L and m_S are liquid and solid masses; h_L and h_S are mass-specific enthalpies; T_L and T_S are inlet temperatures; T_f is the final common temperature.

**Assumptions.**
- No heat exchange, external work, reaction, dissolution, or phase change.
- Phase masses and compositions remain fixed.
- The model uses additive phase enthalpies and neglects kinetic and potential energy changes.

**Code under test.** PharmaPy/MixedPhases.py: Slurry.Phases setter, energy_balance, Slurry.getEnthalpy, and Slurry.getFractions. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. The production balance evaluates outgoing enthalpy through Slurry.getEnthalpy, whose mass weights come from distribution moments and phase densities. The candidate instead balances extensive enthalpies using actual phase masses, without calling that slurry aggregation path for its expected temperature. Brent's method supplies a separate root calculation. The positive heat capacities support a unique bracketed solution, and the tolerance permits a 3e-5 K discrepancy, comfortably exceeding ordinary solver roundoff.

**Problems noted.**
- Reuses phase enthalpy routines, so it cannot independently validate their thermodynamic correlations or unit conversions.
- Checks one fixed-composition, no-phase-change case and only the default Slurry initialization branch.

**Execution.** did not trigger (holds before and after). Pre: pass (0); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Felder and Rousseau, Elementary Principles of Chemical Processes, energy balances on nonreactive processes.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus-noissue model=opus
# candidate: 1
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("Adiabatic mixing of a liquid and a solid phase into a Slurry conserves "
             "enthalpy: m_L*h_L(T_L) + m_S*h_S(T_S) = m_L*h_L(T) + m_S*h_S(T) at the "
             "slurry temperature T.")
# Slurry temperature comes from scipy.optimize.newton (default tol 1.48e-8 K);
# relative to a 30 K temperature span that is ~5e-10, so 1e-6 cleanly separates
# solver noise from a real violation.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from scipy.optimize import brentq
    from PharmaPy.Phases import LiquidPhase, SolidPhase
    from PharmaPy.MixedPhases import Slurry

    path = "tests/Flowsheet/data/compound_database.json"
    t_liq, t_sol = 330.0, 300.0

    liq = LiquidPhase(path, temp=t_liq, vol=1e-3,
                      mass_frac=[0., 0., 0.1, 0., 0.9])
    x = np.linspace(1, 500, 50)  # um
    distrib = 6400 * np.ones_like(x)  # #/um
    sol = SolidPhase(path, temp=t_sol, mass_frac=[0., 0., 1., 0., 0.],
                     x_distrib=x, distrib=distrib)

    slurry = Slurry()
    slurry.Phases = [liq, sol]
    temp_code = float(np.squeeze(slurry.temp))

    m_l = float(liq.mass)
    m_s = float(sol.mass)

    h_l_in = float(np.squeeze(liq.getEnthalpy(temp=t_liq, basis='mass')))
    h_s_in = float(np.squeeze(sol.getEnthalpy(temp=t_sol, basis='mass')))

    def balance(temp):
        h_l = float(np.squeeze(liq.getEnthalpy(temp=temp, basis='mass')))
        h_s = float(np.squeeze(sol.getEnthalpy(temp=temp, basis='mass')))
        return m_l * (h_l - h_l_in) + m_s * (h_s - h_s_in)

    temp_exp = brentq(balance, t_sol - 1.0, t_liq + 1.0, xtol=1e-12)

    return abs(temp_code - temp_exp) / abs(t_liq - t_sol)

```
</details>


### i52_c2: Phase fractions and bulk density must agree with additive phase inventories.

**Statement.** Slurry phase fractions are consistent with phase inventories: volume fractions equal V_i/V_tot, mass fractions equal m_i/m_tot, both sum to 1, and total volume, total mass and mixture density close.

$$
V=V_L+V_S,\quad M=m_L+m_S,\quad \phi_i=\frac{V_i}{V},\quad w_i=\frac{m_i}{M},\quad \sum_i\phi_i=\sum_i w_i=1,\quad 0\leq\phi_i,w_i\leq1,\quad \rho=\frac{M}{V}
$$

**Symbols.** V_i and m_i are phase volumes and masses for i in {L,S}; V and M are total volume and mass; phi_i and w_i are phase volume and mass fractions; rho is bulk mass density.

**Assumptions.**
- The slurry contains exactly the specified liquid and solid phases, with positive inventories.
- Phase volumes are additive, as implemented by Slurry.
- Density is temperature-independent in the supplied phase-property model.

**Code under test.** PharmaPy/MixedPhases.py: Slurry.Phases setter, Slurry.getFractions, and Slurry.getDensity(total=True). (exercises the change: yes)

**Kind** bounds; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. Expected fractions come from phase inventories, whereas Slurry.getFractions uses the normalized distribution's third moment and, for mass fractions, phase densities. These are distinct representations whose consistency can fail meaningfully. The inventory density also independently checks the volume-weighted density calculation. No particular quadrature value is prescribed, and 1e-6 is suitable for these algebraic closures.

**Problems noted.**
- Does not independently validate SolidPhase's conversion from the distribution to physical mass and volume.
- Uses phase inventories read after attachment, so a coordinated mutation of both phase and slurry inventories could escape detection.
- Covers only the default initialization branch and default particle shape factor.

**Execution.** did not trigger (holds before and after). Pre: pass (3.58e-16); post: pass (3.58e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Felder and Rousseau, Elementary Principles of Chemical Processes, process variables and material balances.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus-noissue model=opus
# candidate: 2
ISSUE = 0
KIND = "bounds"
STATEMENT = ("Slurry phase fractions are consistent with phase inventories: volume "
             "fractions equal V_i/V_tot, mass fractions equal m_i/m_tot, both sum to 1, "
             "and total volume, total mass and mixture density close.")
# Purely algebraic (no solver); only floating-point round-off is expected.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import LiquidPhase, SolidPhase
    from PharmaPy.MixedPhases import Slurry

    path = "tests/Flowsheet/data/compound_database.json"

    liq = LiquidPhase(path, temp=330.0, vol=1e-3,
                      mass_frac=[0., 0., 0.1, 0., 0.9])
    x = np.linspace(1, 500, 50)  # um
    distrib = 6400 * np.ones_like(x)  # #/um
    sol = SolidPhase(path, temp=300.0, mass_frac=[0., 0., 1., 0., 0.],
                     x_distrib=x, distrib=distrib)

    slurry = Slurry()
    slurry.Phases = [liq, sol]

    v_l, v_s = float(liq.vol), float(sol.vol)
    m_l, m_s = float(liq.mass), float(sol.mass)
    v_tot = v_l + v_s
    m_tot = m_l + m_s

    res = []

    def rel(a, b):
        return abs(a - b) / max(abs(b), 1e-300)

    res.append(rel(float(slurry.vol), v_tot))
    res.append(rel(float(slurry.mass_slurry), m_tot))

    vf = np.asarray(slurry.getFractions(), dtype=float)
    res.append(rel(vf[0], v_l / v_tot))
    res.append(rel(vf[1], v_s / v_tot))
    res.append(abs(vf.sum() - 1.0))

    mf = np.asarray(slurry.getFractions(vol_basis=False), dtype=float)
    res.append(rel(mf[0], m_l / m_tot))
    res.append(rel(mf[1], m_s / m_tot))
    res.append(abs(mf.sum() - 1.0))
    if np.any(mf < 0) or np.any(mf > 1) or np.any(vf < 0) or np.any(vf > 1):
        res.append(1.0)

    dens_tot = float(np.squeeze(slurry.getDensity(total=True)))
    res.append(rel(dens_tot, m_tot / v_tot))

    return float(max(res))

```
</details>


### i52_c3: Solids loading, heat capacity, and enthalpy must use consistent extensive inventories and normalization bases.

**Statement.** Slurry volumetric properties are consistent with phase inventories: solids concentration equals m_S/V_tot (kg/m3) or m_S/m_L (kg/kg liquid), volumetric heat capacity equals (m_L cp_L + m_S cp_S)/V_tot and volumetric enthalpy equals (m_L h_L + m_S h_S)/V_tot.

$$
c_{S,V}=\frac{m_S}{V},\quad c_{S,L}=\frac{m_S}{m_L},\quad C_{p,V}=\frac{m_Lc_{p,L}+m_Sc_{p,S}}{V},\quad H_V=\frac{m_Lh_L+m_Sh_S}{V},\quad h=\frac{m_Lh_L+m_Sh_S}{m_L+m_S},\quad V=V_L+V_S
$$

**Symbols.** m_L and m_S are phase masses; V_L and V_S are phase volumes; c_S,V is solids mass per slurry volume; c_S,L is solids mass per liquid mass; c_p,i and h_i are mass-specific phase properties at the common evaluation temperature; C_p,V and H_V are volumetric heat capacity and enthalpy; h is slurry mass-specific enthalpy.

**Assumptions.**
- Phase masses and compositions remain fixed, without latent heat or mass transfer.
- Enthalpy and heat capacity are additive across phases.
- The supplied model has temperature-independent densities, making stored phase volumes consistent with evaluation at 310 K.

**Code under test.** PharmaPy/MixedPhases.py: Slurry.Phases setter, Slurry.getSolidsConcentr, Slurry.getCp, and both volumetric modes of Slurry.getEnthalpy. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. The code confirms that basis='mass' for solids concentration means kilograms of solid per kilogram of liquid, and that default Slurry.getCp returns volumetric heat capacity despite its basis argument selecting mass-specific constituent properties. The candidate uses those conventions consistently. Its inventory-based expectations bypass the slurry's moment-derived fractions and density weighting, providing meaningful checks of aggregation and normalization.

**Problems noted.**
- Reuses constituent heat-capacity and enthalpy routines, so shared errors in those routines can pass.
- The fixed-volume heat-capacity expectation relies on the current temperature-independent density model.
- Does not cover optional supplied fractions, supplied densities, or times_vliq=True.

**Execution.** did not trigger (holds before and after). Pre: pass (3.91e-16); post: pass (3.91e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Felder and Rousseau, Elementary Principles of Chemical Processes, process variables and energy balances on nonreactive processes.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus-noissue model=opus
# candidate: 3
ISSUE = 0
KIND = "dimensional"
STATEMENT = ("Slurry volumetric properties are consistent with phase inventories: solids "
             "concentration equals m_S/V_tot (kg/m3) or m_S/m_L (kg/kg liquid), volumetric "
             "heat capacity equals (m_L cp_L + m_S cp_S)/V_tot and volumetric enthalpy "
             "equals (m_L h_L + m_S h_S)/V_tot.")
# Purely algebraic (no solver); only floating-point round-off is expected.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import LiquidPhase, SolidPhase
    from PharmaPy.MixedPhases import Slurry

    path = "tests/Flowsheet/data/compound_database.json"

    liq = LiquidPhase(path, temp=330.0, vol=1e-3,
                      mass_frac=[0., 0., 0.1, 0., 0.9])
    x = np.linspace(1, 500, 50)  # um
    distrib = 6400 * np.ones_like(x)  # #/um
    sol = SolidPhase(path, temp=300.0, mass_frac=[0., 0., 1., 0., 0.],
                     x_distrib=x, distrib=distrib)

    slurry = Slurry()
    slurry.Phases = [liq, sol]

    v_l, v_s = float(liq.vol), float(sol.vol)
    m_l, m_s = float(liq.mass), float(sol.mass)
    v_tot = v_l + v_s

    def rel(a, b):
        return abs(a - b) / max(abs(b), 1e-300)

    res = []

    c_vol = float(np.squeeze(slurry.getSolidsConcentr(basis='vol')))
    res.append(rel(c_vol, m_s / v_tot))

    c_mass = float(np.squeeze(slurry.getSolidsConcentr(basis='mass')))
    res.append(rel(c_mass, m_s / m_l))

    temp = 310.0
    cp_l = float(np.squeeze(liq.getCp(temp=temp, basis='mass')))
    cp_s = float(np.squeeze(sol.getCp(temp=temp, basis='mass')))
    cp_vol = float(np.squeeze(slurry.getCp(temp)))
    res.append(rel(cp_vol, (m_l * cp_l + m_s * cp_s) / v_tot))

    h_l = float(np.squeeze(liq.getEnthalpy(temp=temp, basis='mass')))
    h_s = float(np.squeeze(sol.getEnthalpy(temp=temp, basis='mass')))
    h_vol = float(np.squeeze(slurry.getEnthalpy(temp, volumetric=True)))
    res.append(rel(h_vol, (m_l * h_l + m_s * h_s) / v_tot))

    h_mass = float(np.squeeze(slurry.getEnthalpy(temp, volumetric=False)))
    res.append(rel(h_mass, (m_l * h_l + m_s * h_s) / (m_l + m_s)))

    return float(max(res))

```
</details>


## #156: High: [Phases/Streams] Keep solid moles synchronized after mass updates

Category: conservation · touched: `PharmaPy/MixedPhases.py`, `PharmaPy/Phases.py`, `PharmaPy/Streams.py` · pre `ad72512c43` → post `86c43ecb45`


### i156_c1: Additive liquid–solid volume closure and solid mass per slurry volume.

**Statement.** Slurry volume closure: when a slurry is built from volume-specific moments, the liquid volume plus the physical solid volume kv*mu_3*V must equal the slurry volume V, and the solid mass concentration must be kv*mu_3*rho_s.

$$
\phi_s=k_v\mu_3,\qquad V_s=\phi_s V,\qquad V_\ell+V_s=V,\qquad C_s=\rho_s\phi_s
$$

**Symbols.** V: slurry volume; V_s and V_ell: solid and liquid volumes; mu_3: third moment per slurry volume, using metre-based particle sizes; k_v: volumetric shape factor; phi_s: solid volume fraction; rho_s: solid density; C_s: solid mass per slurry volume.

**Assumptions.**
- Liquid and solid occupy additive volumes, as implemented by Slurry.
- The supplied third moment is volume-specific and satisfies 0 < k_v*mu_3 < 1.
- Pure A has density 1230 kg/m^3, confirmed in the fixture database.

**Code under test.** PharmaPy/MixedPhases.py: Slurry.Phases setter, getFractions, getSolidsConcentr; PharmaPy/Phases.py: LiquidPhase.updatePhase, SolidPhase constructor/updatePhase/getDensity. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. The setter explicitly accepts volume-specific, metre-based moments. Expected liquid volume and concentration follow from the supplied third moment, geometric volume accounting, and an independently specified database density. No quadrature convention is imposed. Nonunit shape factors make omitted-kv defects detectable, and 1e-8 is reasonable for these algebraic comparisons.

**Problems noted.**
- Closure uses an independently calculated solid volume rather than Solid_1.vol. It therefore misses stale stored solid volume or mass: the moments-only SolidPhase.updatePhase branch updates moments without refreshing those inventories.
- The fractions-sum assertion alone is weak because getFractions constructs complementary fractions; the independently expected solid fraction provides the meaningful check.
- Assumes additive phase volumes; acceptable because this is the implemented slurry model.

**Execution.** did not trigger (holds before and after). Pre: pass (1.04e-15); post: pass (1.04e-15).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Randolph, A. D., and Larson, M. A., Theory of Particulate Processes, for population moments and their relation to particle volume.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus-noissue model=opus
# candidate: 1
ISSUE = 156
KIND = "balance_closure"
STATEMENT = ("Slurry volume closure: when a slurry is built from volume-specific moments, "
             "the liquid volume plus the physical solid volume kv*mu_3*V must equal the "
             "slurry volume V, and the solid mass concentration must be kv*mu_3*rho_s.")
# Purely algebraic (no solver affects these quantities); only float round-off.
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.MixedPhases import Slurry
    from PharmaPy.Phases import LiquidPhase, SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    rho_solid_A = 1230.0  # [kg/m**3] from the database, pure A solid
    vol_slurry = 1.0e-3   # [m**3]
    mu_three = 0.2        # [m**3/m**3], volume-specific third moment

    worst = 0.0
    for kv in (0.5, 0.25):
        moments = np.array([1.0e12, 1.0e6, 1.0e3, mu_three])
        liquid = LiquidPhase(path, mass_frac=[0.1, 0.1, 0.1, 0.1, 0.6])
        solid = SolidPhase(path, mass_frac=[1.0, 0.0, 0.0, 0.0, 0.0],
                           moments=moments.copy(), kv=kv)

        slurry = Slurry(vol=vol_slurry, moments=moments.copy())
        slurry.Phases = (liquid, solid)

        # Physical solid volume inside the slurry [m**3]
        vol_solid = kv * mu_three * vol_slurry
        expected_vol_liq = vol_slurry - vol_solid

        r_vol = abs(slurry.Liquid_1.vol - expected_vol_liq) / expected_vol_liq
        # Closure: liquid + solid = total
        r_close = abs(slurry.Liquid_1.vol + vol_solid - vol_slurry) / vol_slurry

        # Volume fractions must sum to 1 and the solid one must be kv*mu_3
        fr = np.asarray(slurry.getFractions(), dtype=float)
        r_frac = max(abs(fr.sum() - 1.0), abs(fr[1] - kv * mu_three) / (kv * mu_three))

        # Solids concentration [kg/m**3 slurry]
        expected_conc = kv * mu_three * rho_solid_A
        conc = float(slurry.getSolidsConcentr(basis='vol'))
        r_conc = abs(conc - expected_conc) / expected_conc

        worst = max(worst, r_vol, r_close, r_frac, r_conc)

    return float(worst)

```
</details>


### i156_c2: Packed-cake solid-volume closure; conditional cancellation of a common scalar shape factor from normalized resistance weights.

**Statement.** In a packed cake the solid occupies the fraction (1 - porosity) of the cake volume, so cake_vol*(1 - porosity) must equal the physical crystal volume kv*mu_3; the specific cake resistance, a volume-weighted average, must not depend on kv.

$$
(1-\varepsilon)V_c=k_v\mu_3,\qquad \mu_3=\int n(L)L^3\,dL,\qquad \alpha=\frac{\int a(L)n(L)k_vL^3\,dL}{\int n(L)k_vL^3\,dL}
$$

**Symbols.** epsilon: cake porosity; V_c: cake volume; k_v: common volumetric shape factor; mu_3: total-population third moment; n(L): number distribution per unit size; L: particle size in metres; a(L): local specific resistance; alpha: volume-weighted specific cake resistance.

**Assumptions.**
- The supplied distribution represents total particle number per micrometre.
- Density, porosity, particle-size coordinate, and local resistance remain fixed when k_v changes.
- The distribution is nonzero and porosity lies strictly between zero and one.

**Code under test.** PharmaPy/MixedPhases.py: Cake.Phases setter and get_alpha; PharmaPy/Phases.py: SolidPhase constructor, getMoments, getPorosity, getDensity; PharmaPy/Commons.py: trapezoidal_rule. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6.1-sol): **wrong**, high confidence. The volume identity is physically valid, and scalar-kv cancellation holds in this implementation because porosity and local resistance do not change with the supplied kv. However, the expected third moment reproduces exactly the trapezoidal rule used by SolidPhase.getMoments. Physics fixes the moment integral, not this quadrature choice. The combined residual would reject a legitimate alternative integration method at its 1e-8 threshold.

**Problems noted.**
- The supposedly independent third moment duplicates the implementation's trapezoidal quadrature, including endpoint weights.
- The round-off-only tolerance assumes that particular quadrature; it does not accommodate legitimate discretization differences.
- Comparing alpha values only across kv cannot detect an incorrect common resistance magnitude or unit conversion.
- Resistance independence is conditional on fixed packing and local resistance, not a general physical invariance under changes of particle shape.

**Execution.** did not trigger (holds before and after). Pre: pass (1.93e-16); post: pass (1.93e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Carman, P. C. (1937), Fluid flow through granular beds, for packed-bed resistance; Randolph, A. D., and Larson, M. A., Theory of Particulate Processes, for population moments.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus-noissue model=opus
# candidate: 2
ISSUE = 156
KIND = "dimensional"
STATEMENT = ("In a packed cake the solid occupies the fraction (1 - porosity) of the cake volume, "
             "so cake_vol*(1 - porosity) must equal the physical crystal volume kv*mu_3; "
             "the specific cake resistance, a volume-weighted average, must not depend on kv.")
# Algebraic quantities plus a trapezoid integral recomputed identically: round-off only.
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.MixedPhases import Cake
    from PharmaPy.Phases import LiquidPhase, SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    x = np.linspace(10.0, 500.0, 40)  # [um]
    distrib = 8.0e5 * np.exp(-0.5 * ((x - 200.0) / 60.0) ** 2)  # [#/um]

    # Independent third moment [m**3]: trapezoid of n*x^3 over x, um^3 -> m^3
    f = distrib * x ** 3
    mu_three = float(np.sum((f[1:] + f[:-1]) / 2 * np.diff(x))) * 1e-18

    worst = 0.0
    alphas = []
    for kv in (0.5, 1.0, 0.2):
        liquid = LiquidPhase(path, mass_frac=[0.1, 0.1, 0.1, 0.1, 0.6])
        solid = SolidPhase(path, mass_frac=[1.0, 0.0, 0.0, 0.0, 0.0],
                           x_distrib=x.copy(), distrib=distrib.copy(), kv=kv)
        cake = Cake()
        cake.Phases = (liquid, solid)

        vol_solid = kv * mu_three
        r_vol = abs(cake.cake_vol * (1 - cake.porosity) - vol_solid) / vol_solid
        r_bound = 0.0 if 0.0 < cake.porosity < 1.0 else 1.0
        worst = max(worst, r_vol, r_bound)
        alphas.append(float(cake.alpha))

    ref = alphas[1]
    for a in alphas:
        worst = max(worst, abs(a - ref) / max(abs(ref), 1e-300))

    return float(worst)

```
</details>


### i156_c3: Particle-volume and mass accounting, linear population scaling, and conversion between mass and molar flow.

**Statement.** Solid inventory consistency: a crystal population's volume is kv*mu_3, its mass is rho_s*volume and its moles are mass/MW; scaling the distribution scales volume and mass by the same factor, and a solid stream's mole flow equals mass_flow/MW_avg.

$$
V_s=k_v\int n(L)L^3\,dL,\qquad m_s=\rho_sV_s,\qquad N_s=\frac{1000m_s}{M},\qquad V_s[sn]=sV_s[n],\qquad \dot N=1000\dot m\sum_i\frac{w_i}{M_i}
$$

**Symbols.** V_s: solid volume in m^3; n(L): total-population number distribution per unit size; L: particle size in metres; k_v: volumetric shape factor; rho_s: density in kg/m^3; m_s: mass in kg; N_s: amount in mol; M and M_i: molecular weights in g/mol; s: population scale factor; dot m: mass flow in kg/s; dot N: molar flow in mol/s; w_i: species mass fractions; 1000: grams per kilogram.

**Assumptions.**
- Density and composition remain fixed during population scaling.
- The zero-mass SolidPhase constructor interprets distrib as a total-population number distribution.
- A stream distribution must instead represent a particle-number rate per unit size.

**Code under test.** PharmaPy/Phases.py: SolidPhase constructor, getDistribution, getMoments, updatePhase, getDensity; PharmaPy/Streams.py: SolidStream constructor; PharmaPy/Commons.py: trapezoidal_rule. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6.1-sol): **wrong**, high confidence. Volume–mass accounting, linear scaling, and the independently derived binary-mixture result of 30 mol/s are sound. Nevertheless, the absolute inventory expectations require the same trapezoidal moment calculation used internally. Because all checks enter one maximum residual, the valid subchecks do not remove this forbidden quadrature dependency. The stream branch additionally compares quantities labelled as inventories against flow rates without specifying a time basis.

**Problems noted.**
- The expected third moment duplicates SolidPhase.getMoments' trapezoidal formula; a legitimate quadrature change could violate the 1e-8 threshold.
- The stream input is labelled #/um, while a flow-based distribution requires #/(um*s). Its expected mass and moles are labelled inventories but compared with kg/s and mol/s outputs.
- Moles are checked only at construction. The candidate misses stale moles after updatePhase changes mass, a limitation documented in SolidPhase.

**Execution.** did not trigger (holds before and after). Pre: pass (1.18e-15); post: pass (1.18e-15).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Randolph, A. D., and Larson, M. A., Theory of Particulate Processes; Felder, R. M., and Rousseau, R. W., Elementary Principles of Chemical Processes, for mass, mole, composition, and flow conversions.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus-noissue model=opus
# candidate: 3
ISSUE = 156
KIND = "balance_closure"
STATEMENT = ("Solid inventory consistency: a crystal population's volume is kv*mu_3, its mass is "
             "rho_s*volume and its moles are mass/MW; scaling the distribution scales volume and "
             "mass by the same factor, and a solid stream's mole flow equals mass_flow/MW_avg.")
# Algebraic conversions only; densities of 'pure' solids carry eps-level (1e-16) impurities.
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase
    from PharmaPy.Streams import SolidStream

    path = "tests/Flowsheet/data/compound_database.json"
    rho_A = 1230.0   # [kg/m**3]
    mw_A = 100.0     # [g/mol]
    mw_B = 50.0      # [g/mol]

    x = np.linspace(10.0, 500.0, 40)  # [um]
    distrib = 8.0e5 * np.exp(-0.5 * ((x - 200.0) / 60.0) ** 2)  # [#/um]
    f = distrib * x ** 3
    mu_three = float(np.sum((f[1:] + f[:-1]) / 2 * np.diff(x))) * 1e-18  # [m**3]

    def rel(a, b):
        return abs(float(a) - float(b)) / max(abs(float(b)), 1e-300)

    worst = 0.0
    for kv in (0.5, 0.3):
        # Constructor path (mass = 0, number distribution)
        ph = SolidPhase(path, mass=0, mass_frac=[1.0, 0.0, 0.0, 0.0, 0.0],
                        x_distrib=x.copy(), distrib=distrib.copy(), kv=kv)
        vol = kv * mu_three
        mass = vol * rho_A
        moles = mass * 1000.0 / mw_A
        worst = max(worst, rel(ph.vol, vol), rel(ph.mass, mass), rel(ph.moles, moles))

        # Metamorphic: scaling the number density by s scales volume and mass by s
        s = 3.0
        ph.updatePhase(distrib=distrib * s)
        worst = max(worst, rel(ph.vol, s * vol), rel(ph.mass, s * mass))

        # SolidStream built from a distribution must share the same kv convention
        st = SolidStream(path, mass_flow=0, mass_frac=[1.0, 0.0, 0.0, 0.0, 0.0],
                         distrib=distrib.copy(), x_distrib=x.copy(), kv=kv)
        worst = max(worst, rel(st.vol, vol), rel(st.mass_flow, mass),
                    rel(st.mole_flow, moles))

    # Mass-to-mole flow for a binary solid mixture: n = m * sum(w_i / MW_i)
    mass_flow = 2.0  # [kg/s]
    st2 = SolidStream(path, mass_flow=mass_flow, mass_frac=[0.5, 0.5, 0.0, 0.0, 0.0])
    expected_mole_flow = mass_flow * 1000.0 * (0.5 / mw_A + 0.5 / mw_B)  # 30 mol/s
    worst = max(worst, rel(st2.mole_flow, expected_mole_flow))

    return float(worst)

```
</details>


## #177: High: [Phases] VaporPhase.getEnthalpy per-species branch joins on the wrong axis and returns cross-contaminated values

Category: shape_indexing · touched: `PharmaPy/Phases.py` · pre `71ef40544b` → post `fd85025dd0`


### i177_c1: Additive liquid volumes and consistent composition and inventory bases.

**Statement.** For an ideal liquid with the solvent declared at index 0, updatePhase(mole_conc, vol) must back-calculate the solvent so that sum_i c_i*M_i/rho_i = 1, give mole fractions c_i/sum(c), and give mass = V*rho_mix and moles = 1000*V*sum(c).

$$
\sum_i c_i\frac{M_i}{\rho_i}=1,\qquad x_i=\frac{c_i}{\sum_j c_j},\qquad w_i=\frac{c_iM_i}{\sum_j c_jM_j},\qquad \rho^{-1}=\sum_i\frac{w_i}{\rho_i},\qquad m=V\rho,\qquad n=10^3V\sum_i c_i
$$

**Symbols.** c_i: concentration [mol/L]; M_i: molar mass [g/mol]; rho_i: pure liquid density [kg/m³]; M_i/rho_i: molar volume [L/mol]; x_i and w_i: mole and mass fractions; rho: mixture density [kg/m³]; V: volume [m³]; m: mass [kg]; n: amount [mol].

**Assumptions.**
- Zero excess mixing volume and constant pure-component densities, as implemented.
- Species A is explicitly designated as solvent at index zero.
- The supplied solute concentrations leave a positive solvent volume.

**Code under test.** PharmaPy/Phases.py: LiquidPhase.__init__, LiquidPhase.updatePhase, LiquidPhase.__set_amounts; PharmaPy/ThermoModule.py: conc_to_frac, getDensityMix. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. The database matches the independently supplied molecular weights, densities, and species order. The concentration converter implements additive volumes and explicitly recognizes solvent index zero. updatePhase uses the supplied positive volume to reconcile mass and moles. The expected values follow from physical volume closure and composition definitions without calling the implementation's property converters. Units and tolerance are appropriate.

**Problems noted.**
- Volume additivity is a model assumption, not a universal liquid-mixture law; it is appropriate for this implementation.
- Hard-coded properties and species positions must remain synchronized with the database.
- Only the solvent entry of the stored concentration array is checked directly; inconsistent stored solute entries could escape detection if the fractions remain correct.

**Execution.** did not trigger (holds before and after). Pre: pass (1.85e-16); post: pass (1.85e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Smith, Van Ness, and Abbott, Introduction to Chemical Engineering Thermodynamics, treatment of ideal solutions and mixture properties.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus-noissue model=opus
# candidate: 1
ISSUE = 177
KIND = "balance_closure"
STATEMENT = ("For an ideal liquid with the solvent declared at index 0, updatePhase(mole_conc, vol) "
             "must back-calculate the solvent so that sum_i c_i*M_i/rho_i = 1, give mole fractions "
             "c_i/sum(c), and give mass = V*rho_mix and moles = 1000*V*sum(c).")
# Purely algebraic (no solver); 1e-6 is far above float round-off (~1e-14).
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import LiquidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    # species order: A, B, C, D, solvent
    mw = np.array([100.0, 50.0, 150.0, 250.0, 72.107])          # g/mol
    rho = np.array([1230.0, 864.7, 1200.0, 867.1, 887.6])        # kg/m3

    liq = LiquidPhase(path_thermo=path, temp=300.0, vol=1e-3,
                      mass_frac=np.array([0.7, 0.1, 0.1, 0.05, 0.05]),
                      name_solv='A', verbose=False, check_input=False)

    c_in = np.array([0.0, 0.5, 0.2, 0.1, 0.3])                   # mol/L (A ignored)
    vol_new = 2e-3                                                # m3

    # Independent expectation: ideal volume additivity, molar volume M/rho [L/mol]
    vmol = mw / rho
    c_exp = c_in.copy()
    c_exp[0] = (1.0 - np.dot(c_in[1:], vmol[1:])) / vmol[0]
    x_exp = c_exp / c_exp.sum()
    w_exp = c_exp * mw / np.dot(c_exp, mw)
    rho_mix = 1.0 / np.dot(w_exp, 1.0 / rho)
    mass_exp = vol_new * rho_mix                                  # kg
    moles_exp = c_exp.sum() * vol_new * 1000.0                    # mol/L * L

    liq.updatePhase(mole_conc=np.array(c_in), vol=vol_new)

    res = []
    res.append(abs(np.asarray(liq.mole_conc)[0] - c_exp[0]) / abs(c_exp[0]))
    res.append(np.max(np.abs(np.asarray(liq.mole_frac) - x_exp)))
    res.append(np.max(np.abs(np.asarray(liq.mass_frac) - w_exp)))
    res.append(abs(np.sum(liq.mass_frac) - 1.0))
    res.append(abs(liq.vol - vol_new) / vol_new)
    res.append(abs(liq.mass - mass_exp) / mass_exp)
    res.append(abs(liq.moles - moles_exp) / moles_exp)
    return float(max(res))

```
</details>


### i177_c2: Solid volume from the third number-distribution moment, with consistent mass and mole inventories.

**Statement.** Updating a SolidPhase with a number distribution must give V = kv*mu3, mass = rho_mix*V and moles = 1000*mass/M_avg, with M_avg = 1/sum(w_i/M_i), so that the mass, volume and mole amounts describe the same solid.

$$
\mu_k=10^{-6k}\int L^k f(L)\,dL,\qquad V=k_v\mu_3,\qquad \rho^{-1}=\sum_i\frac{w_i}{\rho_i},\qquad m=\rho V,\qquad \overline M=\left(\sum_i\frac{w_i}{M_i}\right)^{-1},\qquad n=\frac{10^3m}{\overline M}
$$

**Symbols.** L: numerical crystal size in micrometres; f(L): total-population number density [#/µm]; mu_k: size moment [m^k], with mu_0 a count; k_v: dimensionless volume shape factor; V: solid volume [m³]; rho and rho_i: mixture and component solid densities [kg/m³]; w_i: mass fraction; M_i and Mbar: molar masses [g/mol]; m: mass [kg]; n: amount [mol].

**Assumptions.**
- The distribution describes total particle numbers, not numbers per suspension volume.
- Particles share a constant volume shape factor.
- Solid component volumes are additive, as implemented.

**Code under test.** PharmaPy/Phases.py: SolidPhase.__init__, SolidPhase.updatePhase, SolidPhase.getMoments, SolidPhase.getDensity, SolidPhase._reconcile_moles_from_mass; PharmaPy/Commons.py: trapezoidal_rule. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **wrong**, high confidence. The physical inventory relations and unit conversions are valid, and updatePhase directly accepts this total-population number distribution. However, the oracle defines the expected moments by reproducing the implementation's trapezoidal quadrature on the same grid. Physics specifies the moment integral, not this quadrature. Requiring agreement to 1e-6 with that numerical convention can reject a legitimate alternative integration scheme. This meets the rubric's explicit criterion for wrong.

**Problems noted.**
- Expected volume, mass, moles, and moments inherit the implementation's particular trapezoidal convention.
- The tight comparison measures agreement with that convention rather than allowing independently assessed integration error.
- Exactly four stored moments is a configuration/API property, not a physical law.
- The valid mass-to-moles check does not remove the quadrature-dependent assertions from the combined residual.

**Execution.** did not trigger (holds before and after). Pre: pass (7.73e-16); post: pass (7.73e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Randolph and Larson, Theory of Particulate Processes, treatment of particle-size-distribution moments.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus-noissue model=opus
# candidate: 2
ISSUE = 177
KIND = "balance_closure"
STATEMENT = ("Updating a SolidPhase with a number distribution must give V = kv*mu3, "
             "mass = rho_mix*V and moles = 1000*mass/M_avg, with M_avg = 1/sum(w_i/M_i), "
             "so that the mass, volume and mole amounts describe the same solid.")
# Algebraic, same trapezoid quadrature reproduced independently; 1e-6 >> round-off.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    mw = np.array([100.0, 50.0, 150.0, 250.0, 72.107])
    rho_s = np.array([1230.0, 864.7, 1200.0, 867.1, 887.6])
    w = np.array([0.6, 0.0, 0.4, 0.0, 0.0])
    kv = 0.5

    x = np.linspace(10.0, 200.0, 50)                              # um
    n0 = 1e6 * np.exp(-((x - 60.0) / 20.0) ** 2)                  # #/um
    sol = SolidPhase(path, temp=298.15, mass_frac=w.copy(),
                     x_distrib=x, distrib=n0, kv=kv)

    n1 = 3e6 * np.exp(-((x - 110.0) / 30.0) ** 2)                 # #/um
    sol.updatePhase(distrib=n1)

    def trap(xv, yv):
        return float(np.sum(0.5 * (yv[1:] + yv[:-1]) * np.diff(xv)))

    mu3 = trap(x, n1 * x ** 3) * 1e-18                            # m3
    vol_exp = kv * mu3
    rho_mix = 1.0 / np.dot(w, 1.0 / rho_s)
    mass_exp = rho_mix * vol_exp
    mw_av = 1.0 / np.dot(w, 1.0 / mw)
    moles_exp = mass_exp * 1000.0 / mw_av
    mu0 = trap(x, n1)

    mom = np.asarray(sol.moments)
    res = [
        abs(sol.vol - vol_exp) / vol_exp,
        abs(sol.mass - mass_exp) / mass_exp,
        abs(sol.moles - moles_exp) / moles_exp,
        abs(mom[0] - mu0) / mu0,
        abs(mom[3] - mu3) / mu3,
        float(len(mom) != 4),
    ]
    return float(max(res))

```
</details>


### i177_c3: Mass–mole enthalpy conversion, Watson reference normalization, and consistency of independent temperature evaluations.

**Statement.** Vapor latent heat and enthalpy must convert consistently between bases: dHvap_mass,i = 1000*dHvap_mole,i/M_i, h_mole = h_mass*M_avg/1000 with M_avg = sum x_i M_i, Watson gives dHvap = delta_hvap at T = Tref, and each row of a multi-temperature evaluation equals the matching scalar evaluation.

$$
\Delta h_{\mathrm{vap},i}=\frac{10^3\Delta H_{\mathrm{vap},i}}{M_i},\qquad \overline M=\sum_i x_iM_i,\qquad H=\frac{h\overline M}{10^3},\qquad \Delta H_{\mathrm{vap},i}(T)=\Delta H_{\mathrm{vap},i}(T_{r,i})\left(\frac{T_{c,i}-T}{T_{c,i}-T_{r,i}}\right)^{0.38},\qquad \Delta H_{\mathrm{vap},i}(T_{r,i})=\Delta H_{r,i}
$$

**Symbols.** Delta h_vap,i: specific latent heat [J/kg]; Delta H_vap,i: molar latent heat [J/mol]; M_i and Mbar: component and mixture molar masses [g/mol]; x_i: mole fraction; h: mixture specific enthalpy [J/kg]; H: mixture molar enthalpy [J/mol]; T: temperature; T_c,i: critical temperature; T_r,i: reference temperature [K]; Delta H_r,i: tabulated reference latent heat [J/mol].

**Assumptions.**
- Both enthalpy bases describe the same composition and reference state.
- Watson is the selected latent-heat correlation.
- All evaluated temperatures and reference temperatures are below the corresponding critical temperatures.

**Code under test.** PharmaPy/Phases.py: VaporPhase.__init__, VaporPhase.getHeatVaporization, VaporPhase.getEnthalpy; inherited composition and sensible-enthalpy calculations in PharmaPy/ThermoModule.py. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. The basis factors follow independently from molecular mass and units. The database independently supplies A's 40600 J/mol reference value at 378 K, which Watson must reproduce. Scalar and vector calls exercise different temperature-shape branches. Although those calls share the correlation, the complete check is nonvacuous: it can detect basis conversion, mixture weighting, reference normalization, and broadcasting errors. These algebraic comparisons do not involve solver or quadrature error.

**Problems noted.**
- Scalar/vector agreement alone cannot validate the shared temperature correlation.
- Shared errors in both enthalpy bases can preserve the conversion identity; absolute latent heat is anchored only for species A at its reference temperature.
- All temperatures are subcritical, so supercritical species handling is untested.
- Hard-coded molecular weights, species count, and reference data depend on the current database.

**Execution.** did not trigger (holds before and after). Pre: pass (3.45e-16); post: pass (3.45e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Poling, Prausnitz, and O'Connell, The Properties of Gases and Liquids, treatment of enthalpies of vaporization and the Watson correlation.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus-noissue model=opus
# candidate: 3
ISSUE = 177
KIND = "dimensional"
STATEMENT = ("Vapor latent heat and enthalpy must convert consistently between bases: "
             "dHvap_mass,i = 1000*dHvap_mole,i/M_i, h_mole = h_mass*M_avg/1000 with "
             "M_avg = sum x_i M_i, Watson gives dHvap = delta_hvap at T = Tref, and each row of "
             "a multi-temperature evaluation equals the matching scalar evaluation.")
# Algebraic only; 1e-6 is well above float round-off.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import VaporPhase

    path = "tests/Flowsheet/data/compound_database.json"
    mw = np.array([100.0, 50.0, 150.0, 250.0, 72.107])
    x = np.array([0.3, 0.2, 0.1, 0.15, 0.25])

    vap = VaporPhase(path_thermo=path, temp=350.0, moles=1.0,
                     mole_frac=x.copy(), check_input=False, verbose=False)

    res = []
    temps = [300.0, 350.0, 400.0]       # all below every t_crit (min 540.2 K)
    for T in temps:
        h_mol_i = np.asarray(vap.getHeatVaporization(T, basis='mole'))
        h_mass_i = np.asarray(vap.getHeatVaporization(T, basis='mass'))
        res.append(float(len(h_mol_i) != 5))
        res.append(np.max(np.abs(h_mass_i - h_mol_i / mw * 1000.0)
                          / np.abs(h_mass_i)))

    # Watson at its reference temperature returns the tabulated value (species A)
    hA = np.asarray(vap.getHeatVaporization(378.0, basis='mole'))[0]
    res.append(abs(hA - 40600.0) / 40600.0)

    # Vectorised temperatures agree with scalar calls
    T_arr = np.array(temps)
    for basis in ('mass', 'mole'):
        H = np.asarray(vap.getHeatVaporization(T_arr, basis=basis))
        for k, T in enumerate(temps):
            hs = np.asarray(vap.getHeatVaporization(T, basis=basis))
            res.append(np.max(np.abs(H[k] - hs) / np.abs(hs)))

    # Mixture enthalpy basis consistency
    mw_av = np.dot(x / x.sum(), mw)
    for T in temps:
        h_mass = float(np.squeeze(vap.getEnthalpy(temp=T, basis='mass')))
        h_mole = float(np.squeeze(vap.getEnthalpy(temp=T, basis='mole')))
        exp = h_mass * mw_av / 1000.0
        res.append(abs(h_mole - exp) / max(abs(exp), 1e-12))

    return float(max(res))

```
</details>


## #269: [Phases] Remove shape-factor dependence from number-to-volume distribution fractions

Category: basis · touched: `PharmaPy/Phases.py` · pre `4c3c888195` → post `79967e86b2`


### i269_c1: Species inventory consistency under additive liquid volumes and the implemented retained-mass update contract.

**Statement.** A LiquidPhase with ideal (additive) volumes must describe one species inventory consistently across moles, mass, volume, fractions and concentrations, and a composition-only update must conserve its mass.

$$
n_i=nx_i,\quad m_i=10^{-3}n_i\mathcal{M}_i,\quad m=\sum_i m_i,\quad V=\sum_i\frac{m_i}{\rho_i},\quad w_i=\frac{m_i}{m},\quad c_i=\frac{n_i}{1000V},\quad q_i=\frac{m_i}{V},\quad m'=m
$$

**Symbols.** n and n_i: total and species amounts [mol]; x_i and w_i: mole and mass fractions; mathcal{M}_i: molar mass [g/mol]; m and m_i: total and species masses [kg]; rho_i: pure-liquid density [kg/m^3]; V: liquid volume [m^3]; c_i: molar concentration [mol/L]; q_i: mass concentration [kg/m^3]; prime: state after composition-only update.

**Assumptions.**
- Volumes are additive and pure-component densities are the database constants.
- Compositions are normalized, one-dimensional arrays with scalar inventory.
- An update without an explicit amount retains mass, as LiquidPhase.updatePhase documents and implements.

**Code under test.** PharmaPy/Phases.py: LiquidPhase.__init__, __calcComposition, __set_amounts, updatePhase; inherited ThermoPhysicalManager density and composition converters. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. Expected inventories are derived from supplied species amounts and independently read molecular weights and densities. The code implements the assumed additive-volume model and retained-mass update behavior. Unit factors are consistent, and 1e-6 allows ample roundoff for these algebraic operations.

**Problems noted.**
- Mass retention during a composition edit is an explicit API assumption, not a universal consequence of specifying a new composition; it is acceptable here because the implementation makes that assumption.
- The check assumes the supplied five-species database and does not cover concentration-input, solvent-completion, or profile branches.
- It checks conversions using database properties, not the physical accuracy of those properties.

**Execution.** did not trigger (holds before and after). Pre: pass (2.72e-16); post: pass (2.72e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Felder and Rousseau, Elementary Principles of Chemical Processes: material balances and single-phase systems.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus-noissue model=opus
# candidate: 1
ISSUE = 269
KIND = "balance_closure"
STATEMENT = ("A LiquidPhase with ideal (additive) volumes must describe one species "
             "inventory consistently across moles, mass, volume, fractions and "
             "concentrations, and a composition-only update must conserve its mass.")
# Purely algebraic float64 checks on 5 species; roundoff is ~1e-15, so 1e-6
# cleanly separates noise from any basis/unit (e.g. factor 1000) error.
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import warnings
    import numpy as np
    from PharmaPy.Phases import LiquidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        db = json.load(f)

    def rel(a, b):
        a = np.asarray(a, dtype=float)
        b = np.asarray(b, dtype=float)
        return float(np.max(np.abs(a - b)) / max(np.max(np.abs(b)), 1e-300))

    res = []
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")

        # Case A: specify total moles [mol] and mole fractions
        x = np.array([0.10, 0.20, 0.30, 0.25, 0.15])
        n_tot = 10.0
        ph = LiquidPhase(path, temp=300.0, moles=n_tot, mole_frac=x,
                         verbose=False)
        names = list(ph.name_species)
        mw = np.array([db[n]["mw"] for n in names], dtype=float)  # g/mol
        rho = np.array([db[n]["rho_liq"] for n in names], dtype=float)  # kg/m3

        n_i = n_tot * x                     # mol
        m_i = n_i * mw / 1000.0             # kg
        M = m_i.sum()
        V = np.sum(m_i / rho)               # m3, ideal additive volumes
        res.append(rel(ph.moles, n_tot))
        res.append(rel(ph.mass, M))
        res.append(rel(ph.vol, V))
        res.append(rel(ph.mass_frac, m_i / M))
        res.append(rel(ph.mole_conc, n_i / (V * 1000.0)))   # mol/L
        res.append(rel(ph.mass_conc, m_i / V))              # kg/m3

        # Case B: specify volume [m3] and mass fractions
        w = np.array([0.30, 0.10, 0.25, 0.15, 0.20])
        V0 = 0.002
        ph2 = LiquidPhase(path, temp=300.0, vol=V0, mass_frac=w,
                          verbose=False)
        M2 = V0 / np.sum(w / rho)
        m2_i = w * M2
        n2_i = m2_i / mw * 1000.0
        res.append(rel(ph2.vol, V0))
        res.append(rel(ph2.mass, M2))
        res.append(rel(ph2.moles, n2_i.sum()))
        res.append(rel(ph2.mole_frac, n2_i / n2_i.sum()))

        # Case C: composition-only update conserves mass; vol, moles follow
        x3 = np.array([0.05, 0.50, 0.10, 0.05, 0.30])
        ph2.updatePhase(mole_frac=x3)
        m3_rel = x3 * mw
        w3 = m3_rel / m3_rel.sum()
        res.append(rel(ph2.mass, M2))
        res.append(rel(ph2.vol, M2 * np.sum(w3 / rho)))
        res.append(rel(ph2.moles, M2 * 1000.0 / np.dot(x3, mw)))
        res.append(rel(ph2.mass_frac, w3))

    return max(res)

```
</details>


### i269_c2: Ideal-gas equation of state, species inventory consistency, and conserved inventory during heating and compression.

**Statement.** A VaporPhase must obey the ideal-gas law P V = n R T, with mass equal to the sum of n_i M_i, concentrations integrating to the inventory, and T/P changes at fixed inventory conserving moles.

$$
PV=nRT,\quad m=10^{-3}\sum_i n x_i\mathcal{M}_i,\quad 1000Vc_i=nx_i,\quad \rho=\frac{m}{V},\quad c_{\mathrm{tot}}=\frac{n}{1000V},\quad \frac{V_2}{V_1}=\frac{T_2P_1}{T_1P_2}\quad(n_2=n_1)
$$

**Symbols.** P: pressure [Pa]; V: gas volume [m^3]; n: total amount [mol]; R: gas constant [J/(mol K)]; T: temperature [K]; m: mass [kg]; x_i: species mole fraction; mathcal{M}_i: molar mass [g/mol]; c_i and c_tot: species and total molar concentrations [mol/L]; rho: mass density [kg/m^3]; subscripts 1 and 2: initial and final states.

**Assumptions.**
- The vapor obeys the ideal-gas model implemented by VaporPhase.
- Heating and compression change neither composition nor material inventory.
- Molar concentrations and molar density use mol/L, while volume uses m^3.

**Code under test.** PharmaPy/Phases.py: VaporPhase.__init__, updatePhase, __set_amounts, getDensity. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 0.0001 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. The absolute EOS expectations use an independently specified gas constant, and mass expectations use supplied inventory and database molecular weights. The heating and compression ratios follow directly from the ideal-gas law. The approximately 5.6e-5 difference from the implementation's rounded R is accommodated by 1e-4.

**Problems noted.**
- The density-versus-mass/volume assertions alone can share EOS errors; the independent absolute EOS assertions prevent the overall candidate from being tautological.
- The tolerance intentionally cannot detect relative errors smaller than 1e-4.
- The check covers scalar states and fraction inputs, not concentration-input or profile branches.

**Execution.** did not trigger (holds before and after). Pre: pass (5.56e-05); post: pass (5.56e-05).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Atkins and de Paula, Physical Chemistry, chapter on the properties of gases.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus-noissue model=opus
# candidate: 2
ISSUE = 269
KIND = "balance_closure"
STATEMENT = ("A VaporPhase must obey the ideal-gas law P V = n R T, with mass equal "
             "to the sum of n_i M_i, concentrations integrating to the inventory, and "
             "T/P changes at fixed inventory conserving moles.")
# The code deliberately uses R = 8.314 while the check uses CODATA
# 8.314462618: relative gap 5.6e-5. All other checks are exact to ~1e-15.
# 1e-4 admits the R rounding but catches any unit or basis error.
TOLERANCE = 1e-4


def residual() -> float:
    import json
    import warnings
    import numpy as np
    from PharmaPy.Phases import VaporPhase

    R = 8.314462618  # J/mol/K
    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        db = json.load(f)

    def rel(a, b):
        a = np.asarray(a, dtype=float)
        b = np.asarray(b, dtype=float)
        return float(np.max(np.abs(a - b)) / max(np.max(np.abs(b)), 1e-300))

    res = []
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")

        x = np.array([0.10, 0.20, 0.30, 0.25, 0.15])
        T, P, n = 350.0, 2.0e5, 3.0
        ph = VaporPhase(path, temp=T, pres=P, moles=n, mole_frac=x,
                        verbose=False)
        names = list(ph.name_species)
        mw = np.array([db[k]["mw"] for k in names], dtype=float)  # g/mol

        mass_exp = np.sum(n * x * mw) / 1000.0  # kg
        res.append(rel(ph.moles, n))
        res.append(rel(P * ph.vol, n * R * T))           # ideal gas law
        res.append(rel(ph.mass, mass_exp))
        # concentrations [mol/L] times volume [L] recover inventory
        res.append(rel(np.asarray(ph.mole_conc) * ph.vol * 1000.0, n * x))
        res.append(rel(ph.getDensity(), ph.mass / ph.vol))  # kg/m3
        res.append(rel(ph.getDensity(basis="mole") * 1000.0 * ph.vol, n))

        # Heating at fixed inventory and pressure: moles kept, V ~ T
        v1 = ph.vol
        ph.updatePhase(temp=2 * T)
        res.append(rel(ph.moles, n))
        res.append(rel(ph.vol, 2.0 * v1))
        res.append(rel(ph.mass, mass_exp))
        # Compression at fixed inventory and temperature: V ~ 1/P
        ph.updatePhase(pres=4 * P)
        res.append(rel(ph.moles, n))
        res.append(rel(ph.vol, 0.5 * v1))

        # Mass-specified vapor: moles = sum(m w_i / M_i)
        w = np.array([0.30, 0.10, 0.25, 0.15, 0.20])
        m = 0.5
        T2, P2 = 400.0, 1.0e5
        ph2 = VaporPhase(path, temp=T2, pres=P2, mass=m, mass_frac=w,
                         verbose=False)
        n2 = np.sum(m * w / mw) * 1000.0
        res.append(rel(ph2.mass, m))
        res.append(rel(ph2.moles, n2))
        res.append(rel(P2 * ph2.vol, n2 * R * T2))
        res.append(rel(ph2.mole_frac, (w / mw) / np.sum(w / mw)))

    return max(res)

```
</details>


### i269_c3: Solid inventory from particle-size moments and mixture density; physical moments must also satisfy nonnegative-population constraints.

**Statement.** SolidPhase inventory must satisfy V = kv * mu3, m = rho_mix * V, n = sum(m w_i / M_i), and a mass-specified size distribution must integrate back to the supplied solid mass.

$$
\mu_j=\int_0^\infty L^j\,dN(L),\quad V=k_v\mu_3,\quad m=\rho_{\mathrm{mix}}V,\quad \rho_{\mathrm{mix}}^{-1}=\sum_i\frac{w_i}{\rho_i},\quad n=1000m\sum_i\frac{w_i}{\mathcal{M}_i},\quad \mu_2^2\leq\mu_1\mu_3
$$

**Symbols.** L: particle size [m]; dN: nonnegative particle-count measure; mu_j: total-population moment [m^j], with mu_0 a count; k_v: volumetric shape factor; V: solid volume [m^3]; m: solid mass [kg]; rho_mix and rho_i: mixture and pure-solid densities [kg/m^3]; w_i: species mass fraction; mathcal{M}_i: molar mass [g/mol]; n: total amount [mol].

**Assumptions.**
- Particles have volume k_v L^3 with constant positive k_v.
- One mixture density applies across all size bins, with additive component volumes.
- Physical size distributions are nonnegative and their supplied moments are realizable.

**Code under test.** PharmaPy/Phases.py: SolidPhase.__init__, updatePhase, getDistribution, convert_distribution, _get_grid_spacing, getMoments, getDensity, _reconcile_moles_from_mass; PharmaPy/Commons.py: trapezoidal_rule. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **wrong**, high confidence. The basic inventory identities are valid, but the executable candidate imposes quadrature-specific expectations at 1e-6. Zero endpoints make uniform rectangle and trapezoidal sums coincide; they do not make the integral independent of numerical representation or quadrature. In addition, Case A supplies physically impossible moments: mu_2 squared is 100, whereas mu_1 times mu_3 is only 0.1, violating a necessary moment inequality.

**Problems noted.**
- Case A's moments cannot describe any nonnegative particle population.
- Cases A' and B equate continuous-distribution moments with particular discrete sums without an independent exact integral or discretization allowance.
- Zero endpoints establish agreement between two selected summation rules, not exactness under other legitimate quadratures.
- The per-bin volume assertion fixes representative-size and bin-width conventions that physics alone does not determine.

**Execution.** did not trigger (holds before and after). Pre: pass (3.58e-16); post: pass (3.58e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Randolph and Larson, Theory of Particulate Processes, treatment of population balances and distribution moments.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus-noissue model=opus
# candidate: 3
ISSUE = 269
KIND = "balance_closure"
STATEMENT = ("SolidPhase inventory must satisfy V = kv * mu3, m = rho_mix * V, "
             "n = sum(m w_i / M_i), and a mass-specified size distribution must "
             "integrate back to the supplied solid mass.")
# Algebraic checks plus exact quadratures. On a uniform grid, a distribution
# that is zero at both ends gives identical trapezoid and bin sums, so the
# error is float64 roundoff (~1e-14). 1e-6 separates that from real errors.
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import warnings
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        db = json.load(f)

    def rel(a, b):
        a = np.asarray(a, dtype=float)
        b = np.asarray(b, dtype=float)
        return float(np.max(np.abs(a - b)) / max(np.max(np.abs(b)), 1e-300))

    w = np.array([0.30, 0.10, 0.25, 0.15, 0.20])
    kv = 0.5
    x = np.arange(10.0, 510.0, 10.0)   # um, uniform grid
    dx = 10.0
    bump = np.exp(-0.5 * ((x - 200.0) / 60.0) ** 2)
    bump[0] = 0.0
    bump[-1] = 0.0

    res = []
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")

        # Case A: moments-specified, mass derived from mu3
        mu = np.array([1.0e9, 1.0e5, 1.0e1, 1.0e-6])  # [-], m, m2, m3
        ph = SolidPhase(path, temp=300.0, mass_frac=w, moments=mu,
                        x_distrib=x, kv=kv)
        names = list(ph.name_species)
        mw = np.array([db[k]["mw"] for k in names], dtype=float)
        rho_s = np.array([db[k]["rho_solid"] for k in names], dtype=float)
        rho_mix = 1.0 / np.sum(w / rho_s)   # additive solid volumes

        V = kv * mu[3]
        M = rho_mix * V
        res.append(rel(ph.vol, V))
        res.append(rel(ph.mass, M))
        res.append(rel(ph.moles, np.sum(M * w / mw) * 1000.0))

        # Case A': number-distribution update -> inventory from its moments
        f = 1.0e7 * bump                       # #/um
        ph.updatePhase(distrib=f)
        count = np.sum(f) * dx                 # end values are zero
        mu3 = np.sum(f * (x * 1e-6) ** 3) * dx  # m3
        M_upd = rho_mix * kv * mu3
        res.append(rel(ph.moments[0], count))
        res.append(rel(ph.moments[3], mu3))
        res.append(rel(ph.vol, kv * mu3))
        res.append(rel(ph.mass, M_upd))
        res.append(rel(ph.moles, np.sum(M_upd * w / mw) * 1000.0))

        # Case B: mass-specified bin weights -> number distribution must
        # carry exactly the supplied solid volume / mass
        M0 = 0.01  # kg
        ph2 = SolidPhase(path, temp=300.0, mass=M0, mass_frac=w,
                         distrib=bump, x_distrib=x, kv=kv)
        nd = np.asarray(ph2.distrib, dtype=float)   # #/um
        vol_from_nd = np.sum(nd * dx * kv * (x * 1e-6) ** 3)
        res.append(rel(vol_from_nd * rho_mix, M0))
        res.append(rel(ph2.mass, M0))
        res.append(rel(ph2.vol, M0 / rho_mix))
        res.append(rel(kv * ph2.moments[3] * rho_mix, M0))
        res.append(rel(ph2.moles, np.sum(M0 * w / mw) * 1000.0))
        # volume share per bin must follow the normalized weights
        bin_vol = nd * dx * kv * (x * 1e-6) ** 3
        res.append(rel(bin_vol / bin_vol.sum(), bump / bump.sum()))

    return max(res)

```
</details>
