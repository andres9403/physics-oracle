# Invariant catalog: run `pilot-opus`

Generator: claude-opus-5-5 (with issue text). Execution outcome is pre-fix → post-fix; neither the reviewer nor the human gate saw it. References are suggestions and must be verified before citing.

| Candidate | Law | Reviewer | Execution | Human gate |
|---|---|---|---|---|
| i18_c1.py | Mass-specific and molar enthalpy describe the same extensive enthalpy and differ by mixture molar mass. | correct | detects | — |
| i18_c2.py | An ideal mixture's mass-specific enthalpy is the mass-fraction-weighted sum of its species-specific enthalpies. | correct | detects | — |
| i18_c3.py | Ideal vapor mixing at a common temperature preserves additive enthalpy relative to consistent species reference states. | correct | detects | — |
| i51_c1.py | Crystal volume is the shape factor times the third number-distribution moment; crystal mass is density times volume. | wrong | detects | — |
| i51_c2.py | Identical current particle inventories and material properties imply identical solid mass and volume, independently of initialization history. | correct | detects | — |
| i51_c3.py | For fixed particle number distribution and density, solid volume and mass scale linearly with volumetric shape factor. | correct | detects | — |
| i52_c1.py | The liquid and crystal volumes partition the total slurry volume. | correct | detects | — |
| i52_c2.py | At fixed slurry volume, equal physical solid volume fractions imply equal liquid volumes. | correct | detects | — |
| i52_c3.py | The non-pore volume of a cake equals its physical crystal volume. | wrong | detects | — |
| i156_c1.py | Solid mass, volume, and total moles must describe the same amount at fixed composition under the implemented additive-volume model. | correct | detects | — |
| i156_c2.py | Scaling a total-population number distribution at fixed sizes, composition, density, and shape factor scales solid volume, mass, and moles proportionally. | correct | detects | — |
| i156_c3.py | A volume-normalized third moment determines the solid volume fraction and therefore the solid mass and molar flow rates. | correct | detects | — |
| i177_c1.py | Under PharmaPy's specified caloric model, each species receives its own sensible and Watson latent enthalpy, followed by the appropriate basis conversion. | correct | detects | — |
| i177_c2.py | An ideal mixture's enthalpy is the composition-weighted sum of its species enthalpies on the corresponding basis. | vacuous | detects | — |
| i177_c3.py | Species relabelling preserves component properties under the corresponding permutation, and mass-specific and molar enthalpies differ by molecular weight. | vacuous | detects | — |
| i269_c1.py | A common particle shape factor cancels from volume fractions, but numerical bin ratios require an explicit binning convention. | wrong | false alarm | — |
| i269_c2.py | On the specified quadrature-compatible fixtures, volume fractions are normalized relative particle-bin volumes and are independent of a common shape factor. | correct | detects | — |
| i269_c3.py | Consistent conversion between volume-bin fractions and number density preserves the original fractions when the two quadratures agree. | correct | detects | — |

Reviewer verdict × execution outcome: correct/detects: 13, vacuous/detects: 2, wrong/detects: 2, wrong/false alarm: 1

---

## #18: Critical: [Phases] VaporPhase mass-basis enthalpy weights latent heat by mole fraction

Category: basis · touched: `PharmaPy/Phases.py` · pre `1c3a046fce` → post `4098d77661`


### i18_c1: Mass-specific and molar enthalpy describe the same extensive enthalpy and differ by mixture molar mass.

**Statement.** The vapor specific enthalpy on a mass basis (J/kg), multiplied by the mixture molar mass mw_av = sum_i x_i*MW_i (kg/mol), must equal the molar enthalpy (J/mol) at the same state.

$$
\bar h=\overline M h,\qquad \overline M=\sum_i x_i M_i
$$

**Symbols.** h: mass-specific enthalpy in J/kg; bar h: molar enthalpy in J/mol; x_i: mole fraction; M_i and bar M: species and mixture molar masses in kg/mol.

**Assumptions.**
- Both evaluations describe the same composition, temperature, and enthalpy reference.
- Database molecular weights are in g/mol; the explicit division by 1000 converts them to kg/mol.

**Code under test.** PharmaPy/Phases.py: VaporPhase.getEnthalpy and getHeatVaporization; PharmaPy/ThermoModule.py: ThermoPhysicalManager.getEnthalpy. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. The conversion follows independently from H/m, H/n, and m/n. Source inspection confirms distinct mass and molar weighting branches for sensible enthalpy, followed by the unconditional mole weighting of latent heat at Phases.py:730. Unequal molecular weights and nonzero latent heats make this a meaningful check of that aggregation. At 350 K all five species are subcritical, and 1e-6 is appropriate for these algebraic calculations.

**Problems noted.**
- Hardcodes the five-species database layout and a repository-relative path.
- Cannot detect enthalpy errors shared consistently by both bases.
- The statement describes mw_av in kg/mol, whereas the local variable is in g/mol; the executable conversion is correct.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.838); post: pass (3.09e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Felder, Rousseau, and Bullard, Elementary Principles of Chemical Processes.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus model=opus
# candidate: 1
ISSUE = 18
KIND = "dimensional"
STATEMENT = ("The vapor specific enthalpy on a mass basis (J/kg), multiplied by the "
             "mixture molar mass mw_av = sum_i x_i*MW_i (kg/mol), must equal the "
             "molar enthalpy (J/mol) at the same state.")
# Purely algebraic (no solver); enthalpies are ~1e4-1e6, so double-precision
# round-off gives relative residuals ~1e-14. The bug produces O(10-100%) errors.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import VaporPhase

    path = "tests/Flowsheet/data/compound_database.json"
    temp = 350.0  # below every t_crit in the database (min 540.2 K)

    compositions = [
        np.array([0.0, 0.5, 0.0, 0.5, 0.0]),   # equimolar MW 50 / MW 250
        np.array([0.6, 0.0, 0.0, 0.1, 0.3]),   # MW 100 / 250 / 72.1
        np.array([0.2, 0.2, 0.2, 0.2, 0.2]),
    ]

    worst = 0.0
    for x in compositions:
        ph = VaporPhase(path, temp=temp, mass=1.0, mole_frac=x,
                        check_input=False, verbose=False)
        mw = np.asarray(ph.mw, dtype=float)
        mw_av = float(np.dot(x, mw))  # g/mol

        h_mass = float(np.squeeze(ph.getEnthalpy(temp, mole_frac=x.copy(),
                                                 basis='mass')))   # J/kg
        h_mole = float(np.squeeze(ph.getEnthalpy(temp, mole_frac=x.copy(),
                                                 basis='mole')))   # J/mol

        h_mass_as_mole = h_mass * mw_av / 1000.0  # J/kg * kg/mol -> J/mol
        res = abs(h_mass_as_mole - h_mole) / max(abs(h_mole), 1e-12)
        worst = max(worst, res)

    return worst

```
</details>


### i18_c2: An ideal mixture's mass-specific enthalpy is the mass-fraction-weighted sum of its species-specific enthalpies.

**Statement.** The mixture specific enthalpy (J/kg) of an ideal vapor mixture equals the mass-fraction-weighted sum of the per-species specific enthalpies (J/kg_i) at the same temperature: h_mix = sum_i w_i * h_i.

$$
h_{\mathrm{mix}}=\sum_i w_i h_i,\qquad w_i=\frac{x_i M_i}{\sum_j x_j M_j}
$$

**Symbols.** h_mix: mixture enthalpy in J/kg mixture; h_i: species enthalpy in J/kg species; w_i: mass fraction; x_i: mole fraction; M_i: species molar mass.

**Assumptions.**
- Enthalpy has no excess mixing contribution, consistent with this implementation.
- Species and mixture enthalpies use the same temperature and reference states.
- total_h=False returns unweighted species-specific enthalpies, as confirmed in the source.

**Code under test.** PharmaPy/Phases.py: VaporPhase.getEnthalpy, total_h=True and total_h=False branches; PharmaPy/ThermoModule.py: ThermoPhysicalManager.getEnthalpy. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. The reference uses the species-return branch, which adds species sensible and latent enthalpies without mixture aggregation. The candidate independently derives mass fractions and applies the physical mixing rule outside the implementation. It therefore does not repeat the faulty total_h=True weighting. The selected compositions distinguish mass from mole weighting, and the tolerance allows ample floating-point error.

**Problems noted.**
- Assumes ideal enthalpy mixing; acceptable because the inspected implementation contains no excess enthalpy term.
- Shared errors in species sensible or latent enthalpies can escape detection.
- Hardcodes five species and tests only one subcritical temperature.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.838); post: pass (1.99e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Smith, Van Ness, and Abbott, Introduction to Chemical Engineering Thermodynamics, chapter on solution thermodynamics.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus model=opus
# candidate: 2
ISSUE = 18
KIND = "balance_closure"
STATEMENT = ("The mixture specific enthalpy (J/kg) of an ideal vapor mixture equals "
             "the mass-fraction-weighted sum of the per-species specific enthalpies "
             "(J/kg_i) at the same temperature: h_mix = sum_i w_i * h_i.")
# Algebraic identity, no iteration; round-off ~1e-14 relative. Mole-fraction
# weighting of J/kg latent heats gives tens-of-percent deviations.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import VaporPhase

    path = "tests/Flowsheet/data/compound_database.json"
    temp = 350.0

    compositions = [
        np.array([0.0, 0.5, 0.0, 0.5, 0.0]),
        np.array([0.6, 0.0, 0.0, 0.1, 0.3]),
        np.array([0.1, 0.4, 0.05, 0.25, 0.2]),
    ]

    worst = 0.0
    for x in compositions:
        ph = VaporPhase(path, temp=temp, mass=1.0, mole_frac=x,
                        check_input=False, verbose=False)
        mw = np.asarray(ph.mw, dtype=float)
        w = x * mw / np.dot(x, mw)  # mass fractions from physics definition

        h_species = np.asarray(
            ph.getEnthalpy(temp, mole_frac=x.copy(), total_h=False,
                           basis='mass'), dtype=float).ravel()  # J/kg_i
        h_mix = float(np.squeeze(
            ph.getEnthalpy(temp, mole_frac=x.copy(), total_h=True,
                           basis='mass')))  # J/kg

        expected = float(np.dot(w, h_species))
        res = abs(h_mix - expected) / max(abs(expected), 1e-12)
        worst = max(worst, res)

    return worst

```
</details>


### i18_c3: Ideal vapor mixing at a common temperature preserves additive enthalpy relative to consistent species reference states.

**Statement.** Mixing pure vapors is enthalpy-additive (ideal mixture): the enthalpy of 1 kg of mixture with mass fractions w_i equals the sum of enthalpies of w_i kg of each pure species, h_mix = sum_i w_i * h_pure_i (J/kg).

$$
H=\sum_i m_i h_i^{\mathrm{pure}},\qquad h_{\mathrm{mix}}=\sum_i w_i h_i^{\mathrm{pure}},\qquad w_i=\frac{m_i}{\sum_j m_j}
$$

**Symbols.** H: total enthalpy; m_i: species mass; h_i^pure: pure-species mass-specific enthalpy at the mixture temperature; h_mix: mixture mass-specific enthalpy; w_i: mass fraction.

**Assumptions.**
- The vapor enthalpy model has zero enthalpy of mixing.
- Pure and mixed evaluations share temperature and species reference states.
- Explicit mass_frac arguments override the object's stored composition, as confirmed in the source.

**Code under test.** PharmaPy/Phases.py: VaporPhase.getEnthalpy, including mass-to-mole composition conversion and latent-heat aggregation at line 730. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. Although pure and mixed states call the same method, this is a nontrivial independent mixing constraint. At each pure endpoint, mass and mole fractions coincide, so the reported weighting defect cannot corrupt the endpoint through incorrect mixture weights. The externally mass-weighted endpoint sum constrains mixed-state aggregation. The method recomputes mole fractions from every supplied mass fraction, so reusing the object does not retain its initial composition. The tolerance is suitable for algebraic evaluation.

**Problems noted.**
- Pure references share property calculations with mixed evaluations, leaving common species-property errors undetected.
- Ideal mixing is essential and is consistent with the inspected implementation.
- Hardcodes five species and does not cover other temperatures or supercritical branches.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.838); post: pass (1.99e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Smith, Van Ness, and Abbott, Introduction to Chemical Engineering Thermodynamics, chapter on solution thermodynamics.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus model=opus
# candidate: 3
ISSUE = 18
KIND = "metamorphic"
STATEMENT = ("Mixing pure vapors is enthalpy-additive (ideal mixture): the enthalpy of "
             "1 kg of mixture with mass fractions w_i equals the sum of enthalpies of "
             "w_i kg of each pure species, h_mix = sum_i w_i * h_pure_i (J/kg).")
# Pure-component evaluations are immune to mole/mass weighting mix-ups
# (x = w = unit vector), so they serve as an independent reference. Algebraic,
# round-off ~1e-14; bug produces O(10-100%) violations.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import VaporPhase

    path = "tests/Flowsheet/data/compound_database.json"
    temp = 350.0

    x0 = np.array([0.2, 0.2, 0.2, 0.2, 0.2])
    ph = VaporPhase(path, temp=temp, mass=1.0, mole_frac=x0,
                    check_input=False, verbose=False)
    n = len(ph.mw)

    # Pure-component specific enthalpies, J/kg
    h_pure = np.zeros(n)
    for i in range(n):
        e = np.zeros(n)
        e[i] = 1.0
        h_pure[i] = float(np.squeeze(
            ph.getEnthalpy(temp, mass_frac=e, basis='mass')))

    mass_fracs = [
        np.array([0.0, 0.5, 0.0, 0.5, 0.0]),
        np.array([0.0, 1.0 / 6.0, 0.0, 5.0 / 6.0, 0.0]),  # equimolar MW 50/250
        np.array([0.3, 0.1, 0.2, 0.25, 0.15]),
    ]

    worst = 0.0
    for w in mass_fracs:
        h_mix = float(np.squeeze(
            ph.getEnthalpy(temp, mass_frac=w.copy(), basis='mass')))
        expected = float(np.dot(w, h_pure))
        res = abs(h_mix - expected) / max(abs(expected), 1e-12)
        worst = max(worst, res)

    return worst

```
</details>


## #51: High: [Phases] SolidPhase.updatePhase drops shape factor kv when recomputing mass and volume

Category: conservation · touched: `PharmaPy/Phases.py` · pre `0d5142d9a1` → post `ad72512c43`


### i51_c1: Crystal volume is the shape factor times the third number-distribution moment; crystal mass is density times volume.

**Statement.** After SolidPhase.updatePhase(distrib=...), crystal volume equals kv * mu_3 and crystal mass equals rho_solid * kv * mu_3.

$$
V_s=k_v\mu_3,\qquad m_s=\rho_s V_s,\qquad \mu_3=10^{-18}\int L^3n(L)\,dL
$$

**Symbols.** V_s: solid material volume in m³; m_s: solid mass in kg; k_v: dimensionless volumetric shape factor; rho_s: solid density in kg/m³; L: size in µm; n(L): total number distribution in particles/µm; mu_3: third moment converted to m³.

**Assumptions.**
- The distribution describes total particle numbers rather than number concentration per suspension volume.
- Particles have a constant volumetric shape factor and uniform solid density.
- The nearly pure-A composition has density equal to the database value within round-off.

**Code under test.** PharmaPy/Phases.py: SolidPhase.__init__, updatePhase, getMoments, getDensity; PharmaPy/Commons.py: trapezoidal_rule. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **wrong**, high confidence. The physical inventory relation is valid, and the density reference is independent. However, the executable expectation manually duplicates getMoments' composite trapezoidal quadrature and unit conversion. Physics does not require this quadrature for the sampled Gaussian. Agreement to 1e-6 therefore enforces an implementation convention and could reject a legitimate change in numerical integration.

**Problems noted.**
- The expected moment depends on precisely the quadrature convention prohibited by the rubric.
- The tolerance accounts for round-off but provides no allowance for quadrature error or a different valid integration method.
- The SolidPhase docstring describes concentration units, whereas this check requires the total-number interpretation used by the mass=0 inventory path.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1); post: pass (1.28e-15).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). A. D. Randolph and M. A. Larson, Theory of Particulate Processes, 2nd edition.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus model=opus
# candidate: 1
# Solid inventory closure after a distribution update: the solid volume is
# kv * mu_3 and the solid mass is rho_s * kv * mu_3. mu_3 is integrated by hand
# from the number density (trapezoid, um**3 -> m**3) and rho_s is read straight
# from the JSON database, so nothing comes from SolidPhase's own formula.
ISSUE = 51
KIND = "balance_closure"
STATEMENT = ("After SolidPhase.updatePhase(distrib=...), crystal volume equals "
             "kv * mu_3 and crystal mass equals rho_solid * kv * mu_3.")
# The check is purely algebraic. The only perturbation is the eps (~2e-16) that
# replaces zero mass fractions in the density mixing rule, so 1e-6 is far above
# round-off. The missing kv (kv = 0.5) gives a residual of 1.0.
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        rho_s = float(json.load(f)["A"]["rho_solid"])  # [kg/m**3]

    kv = 0.5
    mass_frac = [1.0, 0.0, 0.0, 0.0, 0.0]
    x = np.linspace(10.0, 500.0, 50)  # [um]
    d0 = 5.0e5 * np.exp(-0.5 * ((x - 150.0) / 40.0)**2)  # [#/um]
    d1 = 9.0e5 * np.exp(-0.5 * ((x - 260.0) / 70.0)**2)  # [#/um]

    solid = SolidPhase(path, mass_frac=mass_frac, x_distrib=x,
                       distrib=d0, kv=kv)
    solid.updatePhase(distrib=d1)

    f = d1 * x**3
    mu3 = np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(x)) * 1e-18  # [m**3]

    vol_exp = kv * mu3
    mass_exp = rho_s * vol_exp

    r_vol = abs(float(solid.vol) - vol_exp) / max(abs(vol_exp), 1e-300)
    r_mass = abs(float(solid.mass) - mass_exp) / max(abs(mass_exp), 1e-300)
    return max(r_vol, r_mass)

```
</details>


### i51_c2: Identical current particle inventories and material properties imply identical solid mass and volume, independently of initialization history.

**Statement.** Solid mass and volume are state functions of the CSD: constructing with distrib d1 equals constructing with d0 and calling updatePhase(distrib=d1).

$$
n_A(L)=n_B(L),\ k_{v,A}=k_{v,B},\ \rho_A=\rho_B\quad\Longrightarrow\quad V_A=V_B,\ m_A=m_B
$$

**Symbols.** A and B: directly constructed and subsequently updated phases; n(L): total particle number distribution; k_v: volumetric shape factor; rho: solid density; V: solid material volume; m: solid mass.

**Assumptions.**
- Both phases have identical size grids, composition, temperature, pressure, and shape factor.
- Default mass=0 makes construction derive inventory from the supplied distribution without normalization.
- The update replaces the current distribution rather than adding particles.

**Code under test.** PharmaPy/Phases.py: SolidPhase.__init__, getDistribution, updatePhase, getMoments, getDensity. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. Inspection confirms that mass=0 leaves d1 unchanged during direct construction, while updatePhase also stores d1 directly. Thus both paths represent the same physical inventory. Equality is an independent metamorphic requirement between distinct entry points, not a comparison of an output with its own recomputation. Shared moment discretization cancels, making 1e-6 appropriate.

**Problems noted.**
- A shared error in both entry points, such as both omitting kv, could pass; this limits coverage without making the comparison vacuous.
- The statement requires fixed shape factor and density as well as the current CSD; the fixture supplies these conditions.
- Nonzero constructor mass would invoke distribution normalization and require a different argument.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). A. D. Randolph and M. A. Larson, Theory of Particulate Processes, 2nd edition; particle-distribution moments and solids inventory.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus model=opus
# candidate: 2
# Path independence (state function): a SolidPhase built directly from
# distribution d1 must have the same crystal mass and volume as one built from
# d0 and then updated to d1. Mass and volume depend on the current CSD only,
# not on how the phase got there.
ISSUE = 51
KIND = "metamorphic"
STATEMENT = ("Solid mass and volume are state functions of the CSD: "
             "constructing with distrib d1 equals constructing with d0 and "
             "calling updatePhase(distrib=d1).")
# Both paths do the same floating-point work on the same grid, so they should
# agree to about 1e-15. The missing kv (kv = 0.5) gives a residual of 1.0.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    kv = 0.5
    x = np.linspace(10.0, 500.0, 50)  # [um]
    d0 = 5.0e5 * np.exp(-0.5 * ((x - 150.0) / 40.0)**2)  # [#/um]
    d1 = 9.0e5 * np.exp(-0.5 * ((x - 260.0) / 70.0)**2)  # [#/um]

    direct = SolidPhase(path, mass_frac=[1.0, 0.0, 0.0, 0.0, 0.0],
                        x_distrib=x, distrib=d1.copy(), kv=kv)

    updated = SolidPhase(path, mass_frac=[1.0, 0.0, 0.0, 0.0, 0.0],
                         x_distrib=x, distrib=d0.copy(), kv=kv)
    updated.updatePhase(distrib=d1.copy())

    m_ref = float(direct.mass)
    v_ref = float(direct.vol)
    r_mass = abs(float(updated.mass) - m_ref) / max(abs(m_ref), 1e-300)
    r_vol = abs(float(updated.vol) - v_ref) / max(abs(v_ref), 1e-300)
    return max(r_mass, r_vol)

```
</details>


### i51_c3: For fixed particle number distribution and density, solid volume and mass scale linearly with volumetric shape factor.

**Statement.** Updating to the same CSD, crystal mass and volume scale linearly with the volumetric shape factor kv.

$$
\frac{V_a}{V_b}=\frac{m_a}{m_b}=\frac{k_{v,a}}{k_{v,b}}
$$

**Symbols.** V_a and V_b: solid material volumes; m_a and m_b: solid masses; k_{v,a} and k_{v,b}: volumetric shape factors of two phases with identical number distributions and density.

**Assumptions.**
- The characteristic size coordinate remains fixed when shape factor changes.
- Both phases have identical absolute number distributions and solid density.
- The common third moment and both shape factors are positive.

**Code under test.** PharmaPy/Phases.py: SolidPhase.__init__, getDistribution, updatePhase, getMoments, getDensity. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. Particle volume is kv times size cubed. Holding the number distribution and density fixed therefore gives the prescribed ratio independently of any moment quadrature. The expected ratio comes solely from input shape factors. Default mass=0 preserves the common input distribution, and both objects execute the affected update branch.

**Problems noted.**
- A common multiplicative error in moments or density cancels, so this checks shape-factor scaling rather than absolute inventory.
- The ratio would be undefined for an empty distribution; the supplied positive distributions avoid this.
- Fixed number inventory is essential: the relation would not apply to distributions renormalized to fixed mass.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). A. D. Randolph and M. A. Larson, Theory of Particulate Processes, 2nd edition.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus model=opus
# candidate: 3
# Shape-factor scaling: for the same number density n(L), the crystal volume
# integral(kv * L**3 * n dL) is linear in kv. Two phases with kv = 0.5 and
# kv = 1.0, updated to the same distribution, must have mass and volume in the
# ratio 0.5. With kv dropped, the ratio is 1.
ISSUE = 51
KIND = "metamorphic"
STATEMENT = ("Updating to the same CSD, crystal mass and volume scale linearly "
             "with the volumetric shape factor kv.")
# Algebraic ratio of two identical computations except for kv: round-off is
# about 1e-15. The bug gives |1.0/0.5 - 1|/1 = 1.0.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    x = np.linspace(10.0, 500.0, 50)  # [um]
    d0 = 5.0e5 * np.exp(-0.5 * ((x - 150.0) / 40.0)**2)  # [#/um]
    d1 = 9.0e5 * np.exp(-0.5 * ((x - 260.0) / 70.0)**2)  # [#/um]

    kv_a, kv_b = 0.5, 1.0
    out = []
    for kv in (kv_a, kv_b):
        s = SolidPhase(path, mass_frac=[1.0, 0.0, 0.0, 0.0, 0.0],
                       x_distrib=x, distrib=d0.copy(), kv=kv)
        s.updatePhase(distrib=d1.copy())
        out.append((float(s.mass), float(s.vol)))

    ratio_exp = kv_a / kv_b
    r_mass = abs(out[0][0] / out[1][0] - ratio_exp) / ratio_exp
    r_vol = abs(out[0][1] / out[1][1] - ratio_exp) / ratio_exp
    return max(r_mass, r_vol)

```
</details>


## #52: High: [MixedPhases] Slurry and Cake volume calculations omit solid shape factor kv

Category: conservation · touched: `PharmaPy/MixedPhases.py` · pre `bcb8f2314d` → post `05f94e0867`


### i52_c1: The liquid and crystal volumes partition the total slurry volume.

**Statement.** Slurry volume closure: when a Slurry is built from per-volume moments, liquid volume plus physical solid volume (kv * mu_3 * V_slurry) must equal the slurry volume.

$$
V_\ell + k_v\mu_3 V = V
$$

**Symbols.** V: slurry volume; V_ell: liquid volume; k_v: dimensionless crystal volume shape factor; mu_3: third size moment per slurry volume, using metres.

**Assumptions.**
- The slurry contains liquid and solid with no additional gas volume.
- Crystal volume is k_v L^3 and the supplied moments use an SI slurry-volume basis.
- The solid volume fraction satisfies 0 < k_v mu_3 < 1.

**Code under test.** PharmaPy/MixedPhases.py:114-120, Slurry.Phases setter, moments branch; LiquidPhase.updatePhase. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. The expected solid volume follows independently from particle geometry and the supplied third moment. The setter multiplies the per-volume moments by slurry volume, confirming the candidate's basis despite misleading micrometre documentation. The check observes the resulting liquid volume without obtaining its expectation from a production helper. The tolerance is appropriate for this algebraic volume calculation.

**Problems noted.**
- The lower moments are not jointly realizable as a nonnegative CSD: mu_0 mu_2 = mu_1^2 requires monodispersity, but the supplied mu_3 disagrees. This does not invalidate the tested third-moment volume identity, but physically consistent fixtures would be preferable.
- It does not check Solid_1.mass or Solid_1.vol; updatePhase(moments=...) leaves those quantities unreconciled.
- Requires execution from the repository root for the relative database path.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.28); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Randolph and Larson, Theory of Particulate Processes.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus model=opus
# candidate: 1
ISSUE = 52
KIND = "balance_closure"
STATEMENT = ("Slurry volume closure: when a Slurry is built from per-volume moments, "
             "liquid volume plus physical solid volume (kv * mu_3 * V_slurry) must "
             "equal the slurry volume.")
# Purely algebraic (no ODE solver); the Newton energy balance does not touch
# volumes. The only error is floating-point round-off, about 1e-15. The bug
# (dropping kv) gives a residual of about kv_mismatch * mu3 / (1 - kv*mu3) ~ 0.1-0.3.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import LiquidPhase, SolidPhase
    from PharmaPy.MixedPhases import Slurry

    path = "tests/Flowsheet/data/compound_database.json"
    vol_slurry = 2e-3  # m**3
    worst = 0.0

    for kv, mu3 in [(0.5236, 0.25), (0.3, 0.4), (np.pi / 6, 0.1)]:
        liq = LiquidPhase(path, temp=298.15,
                          mass_frac=[0., 0., 0.1, 0., 0.9], vol=1e-3)
        sol = SolidPhase(path, temp=298.15,
                         mass_frac=[0., 0., 1., 0., 0.], kv=kv)

        # moments per m**3 of slurry, SI units (m**n / m**3); mu_3 in m**3/m**3
        moments = np.array([1e12, 1e7, 1e2, mu3])
        slurry = Slurry(vol=vol_slurry, moments=moments)
        slurry.Phases = [liq, sol]

        vol_solid_phys = kv * mu3 * vol_slurry  # physical crystal volume
        vol_total = slurry.Liquid_1.vol + vol_solid_phys

        worst = max(worst, abs(vol_total - vol_slurry) / vol_slurry)

    return float(worst)

```
</details>


### i52_c2: At fixed slurry volume, equal physical solid volume fractions imply equal liquid volumes.

**Statement.** Physical solid volume depends only on the product kv * mu_3, so Slurry inputs (kv, mu_3) and (kv/c, c*mu_3) must give the same liquid volume.

$$
k_{v,a}\mu_{3,a}=k_{v,b}\mu_{3,b}\quad\Longrightarrow\quad V_{\ell,a}=V_{\ell,b}=V\left(1-k_{v,a}\mu_{3,a}\right)
$$

**Symbols.** V: common slurry volume; V_ell,a and V_ell,b: liquid volumes; k_v,a and k_v,b: crystal volume shape factors; mu_3,a and mu_3,b: third size moments per slurry volume in SI units.

**Assumptions.**
- Both constructions have the same total slurry volume and contain only liquid and solid.
- Particle volume is k_v L^3.
- Both solid volume fractions lie between zero and one.

**Code under test.** PharmaPy/MixedPhases.py:114-120, Slurry.Phases setter, moments branch. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. The paired inputs preserve the physical solid volume fraction independently of the implementation. Comparing the constructed liquid volumes therefore tests a valid geometric invariance and directly exercises the missing-shape-factor branch. No discretization error enters the comparison.

**Problems noted.**
- The fixed lower moments are not jointly realizable with the supplied third moments; consistent CSD moments would improve the fixtures without changing the volume law.
- A common incorrect liquid volume, including a constant output, can pass this metamorphic relation; it does not establish absolute volume closure.
- Requires execution from the repository root for the relative database path.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.412); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Randolph and Larson, Theory of Particulate Processes.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus model=opus
# candidate: 2
ISSUE = 52
KIND = "metamorphic"
STATEMENT = ("Physical solid volume depends only on the product kv * mu_3, so Slurry "
             "inputs (kv, mu_3) and (kv/c, c*mu_3) must give the same liquid volume.")
# Algebraic comparison of two constructions; only round-off is expected
# (~1e-15). On the buggy code (liquid volume = V*(1 - mu_3)), case pairs below
# differ by about 0.1-0.3 in relative terms.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import LiquidPhase, SolidPhase
    from PharmaPy.MixedPhases import Slurry

    path = "tests/Flowsheet/data/compound_database.json"
    vol_slurry = 1.5e-3  # m**3

    def liquid_vol(kv, mu3):
        liq = LiquidPhase(path, temp=298.15,
                          mass_frac=[0., 0., 0.05, 0., 0.95], vol=1e-3)
        sol = SolidPhase(path, temp=298.15,
                         mass_frac=[0., 0., 1., 0., 0.], kv=kv)
        moments = np.array([5e11, 5e6, 5e1, mu3])
        slurry = Slurry(vol=vol_slurry, moments=moments)
        slurry.Phases = [liq, sol]
        return slurry.Liquid_1.vol

    worst = 0.0
    # each pair has the same kv * mu3 (= physical solid volume fraction)
    for (kv_a, mu_a), (kv_b, mu_b) in [((1.0, 0.1), (0.5, 0.2)),
                                       ((1.0, 0.15), (0.3, 0.5)),
                                       ((0.5236, 0.2), (0.2618, 0.4))]:
        va = liquid_vol(kv_a, mu_a)
        vb = liquid_vol(kv_b, mu_b)
        worst = max(worst, abs(va - vb) / max(abs(va), 1e-30))

    return float(worst)

```
</details>


### i52_c3: The non-pore volume of a cake equals its physical crystal volume.

**Statement.** Cake solid-volume closure: (1 - porosity) * cake_vol must equal the physical crystal volume kv * integral(n(x) x^3 dx) of the cake's CSD.

$$
(1-\varepsilon)V_c = V_s = k_v\int n(L)L^3\,\mathrm{d}L
$$

**Symbols.** epsilon: cake porosity; V_c: cake bulk volume; V_s: crystal volume; k_v: dimensionless crystal volume shape factor; n(L): absolute number density per unit crystal size; L: crystal size in metres.

**Assumptions.**
- Porosity is pore volume divided by cake bulk volume.
- The CSD represents absolute particle numbers rather than numbers per slurry volume.
- Particle volume is k_v L^3.

**Code under test.** PharmaPy/MixedPhases.py:563-570, Cake.Phases setter; PharmaPy/Phases.py:1041-1073, SolidPhase.getMoments; PharmaPy/Commons.py:673, trapezoidal_rule. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **wrong**, high confidence. The continuum law and micrometre-to-cubic-metre conversion are valid. However, the expected volume explicitly reproduces the same grid-based trapezoidal calculation used by SolidPhase.getMoments. Physics does not prescribe that quadrature, so the executable expectation violates the rubric's independence and numerical-convention requirements. This is not vacuous: it can detect a missing k_v, but it is unsuitable as the requested independent physics oracle.

**Problems noted.**
- The expected third moment reproduces the production trapezoidal quadrature on the same grid.
- The claimed round-off agreement comes from matching numerical conventions, not from independently establishing the continuum integral.
- Reading cake.porosity conditions the check on the implemented porosity and does not validate that model.
- mass=0 correctly preserves the supplied absolute number distribution despite the default distrib_type='vol_perc'; a positive mass would change that interpretation.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (2.33); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Richardson, Harker and Backhurst, Chemical Engineering, Volume 2: Particle Technology and Separation Processes.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus model=opus
# candidate: 3
ISSUE = 52
KIND = "balance_closure"
STATEMENT = ("Cake solid-volume closure: (1 - porosity) * cake_vol must equal the "
             "physical crystal volume kv * integral(n(x) x^3 dx) of the cake's CSD.")
# Algebraic: the expected crystal volume uses my own trapezoid integral on the
# same grid, so they agree to round-off (~1e-14). The porosity is read from the
# object itself, so the porosity model doesn't affect the check. The bug (no kv)
# gives a residual of |1/kv - 1| >= 0.9 for the kv values used.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import LiquidPhase, SolidPhase
    from PharmaPy.MixedPhases import Cake

    path = "tests/Flowsheet/data/compound_database.json"

    x_um = np.linspace(10.0, 500.0, 50)                      # um, uniform grid
    n_num = 1e6 * np.exp(-((x_um - 200.0) / 60.0) ** 2) + 1.0  # number / um

    # Independent crystal volume integral: sum over bins of n * x^3 dx, in m**3
    f = n_num * x_um ** 3
    mu3_m3 = np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(x_um)) * 1e-18

    worst = 0.0
    for kv in [0.5236, 0.3]:
        liq = LiquidPhase(path, temp=298.15,
                          mass_frac=[0., 0., 0.1, 0., 0.9], vol=1e-4)
        sol = SolidPhase(path, temp=298.15, mass=0,
                         mass_frac=[0., 0., 1., 0., 0.],
                         x_distrib=x_um, distrib=n_num, kv=kv)

        cake = Cake()
        cake.Phases = [liq, sol]

        vol_solid_expected = kv * mu3_m3
        vol_solid_from_cake = (1.0 - cake.porosity) * cake.cake_vol

        worst = max(worst, abs(vol_solid_from_cake - vol_solid_expected)
                    / max(abs(vol_solid_expected), 1e-300))

    return float(worst)

```
</details>


## #156: High: [Phases/Streams] Keep solid moles synchronized after mass updates

Category: conservation · touched: `PharmaPy/MixedPhases.py`, `PharmaPy/Phases.py`, `PharmaPy/Streams.py` · pre `ad72512c43` → post `86c43ecb45`


### i156_c1: Solid mass, volume, and total moles must describe the same amount at fixed composition under the implemented additive-volume model.

**Statement.** After SolidPhase.updatePhase(mass=m) the solid phase must report mass = m [kg], volume = m * sum(w_i/rho_i) [m^3] and moles = m * 1000 [g/kg] * sum(w_i/MW_i) [mol]; mass, volume and moles describe the same amount of material.

$$
m=m_{\mathrm{new}},\qquad V=m\sum_i\frac{w_i}{\rho_i},\qquad n=1000m\sum_i\frac{w_i}{M_i}
$$

**Symbols.** m: solid mass [kg]; V: solid material volume [m^3]; n: total amount [mol]; w_i: species mass fraction; rho_i: pure-solid density [kg/m^3]; M_i: molecular weight [g/mol]; 1000: grams per kilogram.

**Assumptions.**
- Composition remains fixed and mass fractions sum to one.
- Solid constituent volumes are additive, as implemented by ThermoPhysicalManager.getDensityMix.
- Volume means material volume rather than packed-bed volume including voids.

**Code under test.** PharmaPy/Phases.py: SolidPhase.__init__, SolidPhase.updatePhase(mass=...), SolidPhase.getDensity. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. Species amounts independently give n_i = 1000 m w_i / M_i, and additive constituent volumes give the expected volume. Expectations use database constants and prescribed masses, without calling the implementation's conversion helpers. Both updates change the amount asymmetrically. The 1e-6 relative tolerance comfortably accommodates arithmetic roundoff while detecting stale moles.

**Problems noted.**
- Additive volumes are a model assumption; acceptable because this code explicitly implements it.
- The five fractions depend on the fixture retaining its current species count and JSON order, which the database parser preserves.
- No explicit finiteness check: max can ignore a NaN residual.
- Covers mass-only updates, not every supported update path.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1.67); post: pass (1.49e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Felder, Rousseau, and Bullard, Elementary Principles of Chemical Processes, Chapter 3, Processes and Process Variables.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus model=opus
# candidate: 1
ISSUE = 156
KIND = "dimensional"
STATEMENT = ("After SolidPhase.updatePhase(mass=m) the solid phase must report "
             "mass = m [kg], volume = m * sum(w_i/rho_i) [m^3] and moles = "
             "m * 1000 [g/kg] * sum(w_i/MW_i) [mol]; mass, volume and moles "
             "describe the same amount of material.")
# Pure algebra (sums of ratios over five species), so the only error is
# floating-point round-off of about 1e-15. 1e-6 sits far above that noise and
# far below the stale-moles violation (for example 2 kg -> 5 kg gives a
# relative error of about 0.6).
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        db = json.load(f)
    mw = np.array([float(v["mw"]) for v in db.values()])          # [g/mol]
    rho = np.array([float(v["rho_solid"]) for v in db.values()])  # [kg/m^3]

    # Use five non-zero solid mass fractions so the mixture MW and density
    # are real mixture properties.
    w = np.array([0.4, 0.3, 0.15, 0.1, 0.05])
    inv_mw_av = float(np.sum(w / mw))     # [mol/g]
    inv_rho = float(np.sum(w / rho))      # [m^3/kg], ideal (additive) volumes

    phase = SolidPhase(path, mass=2.0, mass_frac=w.copy())

    worst = 0.0
    # The masses change in both directions (up, then down) so the before and
    # after values differ.
    for m_new in (5.0, 0.75):
        phase.updatePhase(mass=m_new)
        exp_moles = m_new * 1000.0 * inv_mw_av   # [mol]
        exp_vol = m_new * inv_rho                # [m^3]
        worst = max(
            worst,
            abs(float(phase.mass) - m_new) / m_new,
            abs(float(phase.vol) - exp_vol) / exp_vol,
            abs(float(phase.moles) - exp_moles) / exp_moles,
        )
    return float(worst)

```
</details>


### i156_c2: Scaling a total-population number distribution at fixed sizes, composition, density, and shape factor scales solid volume, mass, and moles proportionally.

**Statement.** Scaling a number-based crystal size distribution by k through SolidPhase.updatePhase(distrib=...) scales the solid mass and the solid moles by the same k, and the moles always equal mass * 1000 * sum(w_i/MW_i).

$$
f_k(L)=k f_0(L)\ \Longrightarrow\ \mu_{3,k}=k\mu_{3,0},\quad m_k=k m_0,\quad n_k=1000k m_0\sum_i\frac{w_i}{M_i},\qquad \mu_3=\int L^3f(L)\,dL
$$

**Symbols.** f: total-population number distribution per unit length; L: crystal size; mu_3: third moment [m^3] when length is expressed in metres; k: positive distribution multiplier; m: mass [kg]; n: amount [mol]; w_i: mass fraction; M_i: molecular weight [g/mol].

**Assumptions.**
- Distribution updates use the documented total-population number basis.
- Grid, composition, density, and shape factor remain fixed.
- Each update scales the original distribution, rather than the preceding updated distribution.

**Code under test.** PharmaPy/Phases.py: SolidPhase.__init__, getDistribution, getMoments, and updatePhase(distrib=...). (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. Construction with mass=0 retains the supplied number distribution, and updatePhase assigns subsequent number distributions directly. Moment linearity supplies an independent metamorphic expectation k times the baseline mass; this is not a repeat of the tested update formula. The independently calculated mole-to-mass ratio also checks absolute amount consistency. Fixed-grid linearity holds regardless of quadrature accuracy, so no continuum integration accuracy is demanded.

**Problems noted.**
- Using the reported baseline mass cannot detect a common multiplicative mass or moment-conversion error shared by construction and updates; the synchronization check remains meaningful.
- The comment's 'number density' means number per size interval, not number per slurry volume.
- No explicit finiteness checks after updates: max can ignore NaN residuals.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1.5); post: pass (5.63e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Randolph and Larson, Theory of Particulate Processes, treatment of particle-size-distribution moments; Felder, Rousseau, and Bullard, Elementary Principles of Chemical Processes, Chapter 3.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus model=opus
# candidate: 2
ISSUE = 156
KIND = "metamorphic"
STATEMENT = ("Scaling a number-based crystal size distribution by k through "
             "SolidPhase.updatePhase(distrib=...) scales the solid mass and "
             "the solid moles by the same k, and the moles always equal "
             "mass * 1000 * sum(w_i/MW_i).")
# Moments are linear in the distribution, and the moles/mass relation is
# algebraic. Round-off in the trapezoidal integration is about 1e-14
# relative. 1e-6 is far below the stale-moles violation (factor k = 2.5).
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        db = json.load(f)
    mw = np.array([float(v["mw"]) for v in db.values()])  # [g/mol]

    w = np.array([0.4, 0.3, 0.15, 0.1, 0.05])
    inv_mw_av = float(np.sum(w / mw))  # [mol/g]

    x = np.linspace(10.0, 500.0, 40)                          # [um]
    distrib = 8.0e5 * np.exp(-0.5 * ((x - 200.0) / 60.0)**2)  # [#/um]
    kv = 0.5

    # mass=0 -> distribution stored as number density; mass from mu_3.
    phase = SolidPhase(path, mass=0, mass_frac=w.copy(),
                       x_distrib=x, distrib=distrib.copy(), kv=kv)
    mass0 = float(phase.mass)
    if not mass0 > 0:
        return float("inf")

    worst = 0.0
    for k in (2.5, 0.4):
        phase.updatePhase(distrib=k * distrib)
        mass_new = float(phase.mass)
        moles_new = float(phase.moles)
        exp_mass = k * mass0                       # moments linear in distrib
        exp_moles = exp_mass * 1000.0 * inv_mw_av  # [mol]
        exp_moles_from_mass = mass_new * 1000.0 * inv_mw_av
        worst = max(
            worst,
            abs(mass_new - exp_mass) / exp_mass,
            abs(moles_new - exp_moles) / exp_moles,
            abs(moles_new - exp_moles_from_mass) / max(exp_moles_from_mass,
                                                       1e-300),
        )
    return float(worst)

```
</details>


### i156_c3: A volume-normalized third moment determines the solid volume fraction and therefore the solid mass and molar flow rates.

**Statement.** When a SlurryStream with volume-specific moments takes on its phases, the solid stream's mass flow must equal vol_flow * kv * mu_3 * rho_solid_mix [kg/s], and its mole flow must equal mass_flow * 1000 * sum(w_i/MW_i) [mol/s], not the value left over from construction.

$$
\phi_s=k_v\mu_3,\qquad \rho_s=\left(\sum_i\frac{w_i}{\rho_i}\right)^{-1},\qquad \dot m_s=Q\phi_s\rho_s,\qquad \dot n_s=1000\dot m_s\sum_i\frac{w_i}{M_i}
$$

**Symbols.** phi_s: solid volume fraction; k_v: volumetric shape factor; mu_3: third moment per slurry volume [m^3/m^3]; Q: slurry volumetric flow [m^3/s]; rho_s: solid mixture density [kg/m^3]; dot m_s: solid mass flow [kg/s]; dot n_s: solid molar flow [mol/s]; w_i: solid mass fraction; rho_i: constituent density [kg/m^3]; M_i: molecular weight [g/mol].

**Assumptions.**
- The supplied third moment is volume-normalized in SI units, as documented by the Phases setter.
- Solid constituent volumes are additive.
- The solid fraction is between zero and one; here it is 0.1.
- Both phases begin at the enthalpy reference temperature.

**Code under test.** PharmaPy/MixedPhases.py: SlurryStream.Phases setter and Slurry.getFractions; PharmaPy/Streams.py: SolidStream.__init__; PharmaPy/Phases.py: SolidPhase.updatePhase(moments=...). (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. The setter computes phase volume flows from Q and the shape-factor-adjusted third moment, then directly assigns Solid_1.mass_flow. The candidate independently derives both expected flows from fixture properties and prescribed inputs, exposing a construction-time mole_flow left stale by that assignment. All unit conversions agree with the documented setter contract. The energy solve starts at the common zero-enthalpy reference state, so the tolerance is appropriate.

**Problems noted.**
- The lower moments are not jointly realizable by a nonnegative size distribution: mu_2 squared exceeds mu_1 times mu_3. Only mu_3 enters this check, so the tested flow identities remain valid, but the fixture should use realizable moments.
- Covers the moment-based attachment branch, not the separate distribution-based assignment branch.
- No explicit finiteness check: max can ignore NaN mole-flow residuals.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (18.4); post: pass (1.78e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Randolph and Larson, Theory of Particulate Processes, treatment of distribution moments and particle volume; Felder, Rousseau, and Bullard, Elementary Principles of Chemical Processes, Chapter 3.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus model=opus
# candidate: 3
ISSUE = 156
KIND = "balance_closure"
STATEMENT = ("When a SlurryStream with volume-specific moments takes on its "
             "phases, the solid stream's mass flow must equal "
             "vol_flow * kv * mu_3 * rho_solid_mix [kg/s], and its mole flow "
             "must equal mass_flow * 1000 * sum(w_i/MW_i) [mol/s], not the "
             "value left over from construction.")
# All quantities are algebraic: products, ratios and an energy-balance Newton
# solve that starts at the exact root, since every phase sits at T_ref. The
# expected noise is about 1e-14. 1e-6 is far below the stale-mole-flow
# violation (2 kg/s at construction vs about 0.1 kg/s after the update, a
# relative error of about 20).
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Streams import LiquidStream, SolidStream
    from PharmaPy.MixedPhases import SlurryStream

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        db = json.load(f)
    mw = np.array([float(v["mw"]) for v in db.values()])          # [g/mol]
    rho = np.array([float(v["rho_solid"]) for v in db.values()])  # [kg/m^3]

    w_sol = np.array([0.4, 0.3, 0.15, 0.1, 0.05])
    inv_mw_av = float(np.sum(w_sol / mw))     # [mol/g]
    rho_mix = 1.0 / float(np.sum(w_sol / rho))  # [kg/m^3], additive volumes

    kv = 0.5
    mu3 = 0.2                                   # [m^3/m^3]
    moments = np.array([1.0e12, 1.0e6, 1.0e3, mu3])
    vol_flow = 1.0e-3                           # [m^3/s]

    liquid = LiquidStream(path, mass_flow=1.0,
                          mass_frac=[0.1, 0.1, 0.1, 0.1, 0.6])
    # Construction gives 2 kg/s. The slurry update must replace this value.
    solid = SolidStream(path, mass_flow=2.0, mass_frac=w_sol.copy(), kv=kv)

    slurry = SlurryStream(vol_flow=vol_flow, moments=moments)
    slurry.Phases = (liquid, solid)

    sol = slurry.Solid_1
    mass_flow = float(sol.mass_flow)
    mole_flow = float(sol.mole_flow)

    exp_mass_flow = vol_flow * kv * mu3 * rho_mix        # [kg/s]
    exp_mole_flow = exp_mass_flow * 1000.0 * inv_mw_av   # [mol/s]
    exp_mole_from_reported = mass_flow * 1000.0 * inv_mw_av

    return float(max(
        abs(mass_flow - exp_mass_flow) / exp_mass_flow,
        abs(mole_flow - exp_mole_flow) / exp_mole_flow,
        abs(mole_flow - exp_mole_from_reported) / max(
            abs(exp_mole_from_reported), 1e-300),
    ))

```
</details>


## #177: High: [Phases] VaporPhase.getEnthalpy per-species branch joins on the wrong axis and returns cross-contaminated values

Category: shape_indexing · touched: `PharmaPy/Phases.py` · pre `71ef40544b` → post `fd85025dd0`


### i177_c1: Under PharmaPy's specified caloric model, each species receives its own sensible and Watson latent enthalpy, followed by the appropriate basis conversion.

**Statement.** With the supercritical split active, each per-species vapor enthalpy (total_h=False) equals that species' own sensible heat (integral of cp_vapor if T > Tc, else integral of cp_liq) plus its own Watson latent heat (zero if supercritical), in the original species order, on both mole [J/mol] and mass [J/kg] bases.

$$
h_i^{\mathrm{mol}}(T)=\int_{T_0}^{T}c_{p,i}^{\alpha_i(T)}(\theta)\,d\theta+L_i(T),\qquad L_i(T)=\begin{cases}\Delta h_{i,r}\left(\frac{T_{c,i}-T}{T_{c,i}-T_{r,i}}\right)^{0.38},&T<T_{c,i},\\0,&T>T_{c,i},\end{cases}\qquad h_i^{\mathrm{mass}}=\frac{1000}{M_i}h_i^{\mathrm{mol}}
$$

**Symbols.** T is temperature; T0=298.15 K; alpha_i(T) selects vapor heat capacity above species i's critical temperature Tc,i and liquid heat capacity below it; Li is molar latent enthalpy; Delta h_i,r is its tabulated value at Tr,i; Mi is molecular weight in g/mol; molar and mass enthalpies have units J/mol and J/kg.

**Assumptions.**
- The caloric reference and critical-temperature branch selection are PharmaPy model assumptions, rather than a universal real-fluid enthalpy relation.
- Watson's correlation with exponent 0.38 defines the latent-heat approximation.
- All fixtures avoid critical-temperature equality and have valid latent-heat reference temperatures.

**Code under test.** PharmaPy/Phases.py: VaporPhase.getEnthalpy and VaporPhase.getHeatVaporization; PharmaPy/ThermoModule.py: ThermoPhysicalManager.getEnthalpy and frac_to_frac. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. The expected sensible enthalpy is integrated independently by quadrature, whereas production uses polynomial antiderivatives. Expected latent enthalpies and mass conversions use fixture data without calling the target methods. The scalar fixtures activate the split with equal, unequal, and interleaved species subsets. Shape and species-specific values are checked. The tolerance comfortably accommodates numerical error.

**Problems noted.**
- Tests only scalar temperatures; it does not cover the separate temperature-axis limitation.
- Does not independently check the total_h=True sibling.
- Broad exception handling reports unrelated failures as an invariant violation.
- The branch-dependent enthalpy reference is accepted as the model contract; the check does not establish thermodynamic continuity across critical temperatures.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1); post: pass (3.27e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Poling, Prausnitz, and O'Connell, The Properties of Gases and Liquids, Chapter 7, for vaporization enthalpy and the Watson correlation; Smith, Van Ness, and Abbott, Introduction to Chemical Engineering Thermodynamics, for sensible enthalpy integration.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus model=opus
# candidate: 1
import numpy as np

ISSUE = 177
KIND = "balance_closure"
STATEMENT = ("With the supercritical split active, each per-species vapor enthalpy "
             "(total_h=False) equals that species' own sensible heat (integral of "
             "cp_vapor if T > Tc, else integral of cp_liq) plus its own Watson latent "
             "heat (zero if supercritical), in the original species order, on both "
             "mole [J/mol] and mass [J/kg] bases.")
# quad integrates low-order polynomials to ~1e-14 relative; everything else is
# algebra on O(1e4-1e6) numbers, so 1e-6 separates round-off from any
# axis/ordering error (which is O(1)).
TOLERANCE = 1e-6

T_REF = 298.15


def _make(mw, tc, tref, dh, cpv, cpl, x):
    from PharmaPy.Phases import VaporPhase
    ph = VaporPhase.__new__(VaporPhase)
    ph.mw = np.asarray(mw, dtype=float)
    ph.t_crit = np.asarray(tc, dtype=float)
    ph.tref_hvap = np.asarray(tref, dtype=float)
    ph.delta_hvap = np.asarray(dh, dtype=float)
    ph.cp_vapor = np.asarray(cpv, dtype=float)
    ph.cp_liq = np.asarray(cpl, dtype=float)
    ph.name_species = ['s%d' % i for i in range(len(mw))]
    ph.num_species = len(mw)
    x = np.asarray(x, dtype=float)
    x = x / x.sum()
    ph.mole_frac = x
    ph.mass_frac = x * ph.mw / np.dot(x, ph.mw)
    ph.temp = 300.0
    return ph, x


def _expected_mole(temp, mw, tc, tref, dh, cpv, cpl):
    from scipy.integrate import quad
    out = []
    for i in range(len(mw)):
        coefs = cpv[i] if temp > tc[i] else cpl[i]
        cp = lambda t, c=coefs: sum(ck * t**k for k, ck in enumerate(c))
        sens = quad(cp, T_REF, temp, epsabs=0, epsrel=1e-13)[0]
        lat = 0.0
        if temp < tc[i]:
            lat = dh[i] * ((tc[i] - temp) / (tc[i] - tref[i]))**0.38
        out.append(sens + lat)
    return np.array(out)


def _per_species(ph, temp, x, basis, n):
    out = np.asarray(ph.getEnthalpy(temp=temp, mole_frac=x, total_h=False,
                                    basis=basis), dtype=float)
    if out.size != n or out.ndim > 2 or (out.ndim == 2 and out.shape[0] != 1):
        return None
    return out.reshape(-1)


def _cases():
    return [
        # issue fixture: equal subset sizes (silent corruption path)
        dict(temp=660.0, mw=[18, 100], tc=[650, 700], tref=[350, 350],
             dh=[40000, 60000], cpv=[[35], [80]], cpl=[[75], [150]],
             x=[0.5, 0.5]),
        # unequal subset sizes: 1 super, 2 sub (crash path)
        dict(temp=660.0, mw=[28, 46, 78], tc=[650, 700, 720],
             tref=[300, 351, 353], dh=[6000, 38600, 30700],
             cpv=[[29.0, 0.004], [52.0, 0.06], [60.0, 0.09]],
             cpl=[[55.0, 0.01], [110.0, 0.05], [130.0, 0.02]],
             x=[0.2, 0.5, 0.3]),
        # interleaved: super at 1, 3; sub at 0, 2
        dict(temp=600.0, mw=[18, 32, 60, 2], tc=[700, 500, 720, 400],
             tref=[373, 300, 370, 300], dh=[40700, 9000, 45000, 1000],
             cpv=[[33.0, 0.002], [28.0, 0.006], [70.0, 0.05], [28.8, 0.001]],
             cpl=[[75.0, 0.003], [55.0, 0.02], [140.0, 0.04], [20.0, 0.01]],
             x=[0.1, 0.4, 0.2, 0.3]),
        # 5 species: super at 0, 2, 4; sub at 1, 3
        dict(temp=600.0, mw=[28, 46, 32, 92, 44], tc=[400, 700, 450, 750, 500],
             tref=[300, 351, 300, 384, 300], dh=[5000, 38600, 7000, 33200, 9000],
             cpv=[[29.0, 0.003], [52.0, 0.06], [28.0, 0.005], [80.0, 0.1], [36.0, 0.02]],
             cpl=[[56.0, 0.01], [110.0, 0.05], [54.0, 0.02], [150.0, 0.03], [80.0, 0.01]],
             x=[0.3, 0.1, 0.2, 0.15, 0.25]),
    ]


def residual() -> float:
    worst = 0.0
    for c in _cases():
        n = len(c['mw'])
        ph, x = _make(c['mw'], c['tc'], c['tref'], c['dh'], c['cpv'], c['cpl'], c['x'])
        exp_mole = _expected_mole(c['temp'], c['mw'], c['tc'], c['tref'], c['dh'],
                                  c['cpv'], c['cpl'])
        exp_mass = exp_mole * 1000.0 / np.asarray(c['mw'], dtype=float)
        for basis, exp in (('mole', exp_mole), ('mass', exp_mass)):
            try:
                got = _per_species(ph, c['temp'], x, basis, n)
            except Exception:
                return 1.0
            if got is None or not np.all(np.isfinite(got)):
                return 1.0
            rel = np.max(np.abs(got - exp) / np.maximum(np.abs(exp), 1.0))
            worst = max(worst, float(rel))
    return worst

```
</details>


### i177_c2: An ideal mixture's enthalpy is the composition-weighted sum of its species enthalpies on the corresponding basis.

**Statement.** The fraction-weighted sum of per-species vapor enthalpies (total_h=False) closes to the mixture enthalpy (total_h=True): sum_i x_i h_i = h_mix on mole basis and sum_i w_i h_i = h_mix on mass basis, with the supercritical split active.

$$
h_{\mathrm{mix}}^{\mathrm{mol}}=\sum_i x_i h_i^{\mathrm{mol}},\qquad h_{\mathrm{mix}}^{\mathrm{mass}}=\sum_i w_i h_i^{\mathrm{mass}},\qquad w_i=\frac{x_iM_i}{\sum_jx_jM_j}
$$

**Symbols.** x_i and w_i are mole and mass fractions; Mi is species molecular weight; h_i denotes species enthalpy; h_mix denotes mixture enthalpy.

**Assumptions.**
- There is no excess enthalpy of mixing, consistent with the implemented enthalpy model.
- Species and mixture enthalpies use consistent reference states and bases.

**Code under test.** PharmaPy/Phases.py: VaporPhase.getEnthalpy with total_h=False and total_h=True, including getHeatVaporization; PharmaPy/ThermoModule.py: shared sensible-enthalpy calculation. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **vacuous**, medium confidence. The physical relation and fraction conversions are valid. However, under the rubric's independent-expectation requirement, the expected mixture enthalpy is supplied by getEnthalpy itself. Both sides share the sensible and latent providers. This supplies internal consistency evidence rather than an independent physical enthalpy oracle.

**Problems noted.**
- The expected total is obtained directly from the function under test.
- Shared errors in sensible or latent enthalpy can satisfy closure.
- Its shape guard can meaningfully detect #177; the vacuous classification concerns its lack of an independent physical expectation.
- Covers scalar temperatures only.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1); post: pass (2.03e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Smith, Van Ness, and Abbott, Introduction to Chemical Engineering Thermodynamics, treatment of ideal-mixture properties.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus model=opus
# candidate: 2
import numpy as np

ISSUE = 177
KIND = "balance_closure"
STATEMENT = ("The fraction-weighted sum of per-species vapor enthalpies "
             "(total_h=False) closes to the mixture enthalpy (total_h=True): "
             "sum_i x_i h_i = h_mix on mole basis and sum_i w_i h_i = h_mix on mass "
             "basis, with the supercritical split active.")
# Pure algebraic identity between two code paths on O(1e4-1e6) values;
# round-off is ~1e-15 relative, so 1e-6 is far above noise and far below
# the O(1) error produced by a wrong-axis join.
TOLERANCE = 1e-6


def _make(mw, tc, tref, dh, cpv, cpl, x):
    from PharmaPy.Phases import VaporPhase
    ph = VaporPhase.__new__(VaporPhase)
    ph.mw = np.asarray(mw, dtype=float)
    ph.t_crit = np.asarray(tc, dtype=float)
    ph.tref_hvap = np.asarray(tref, dtype=float)
    ph.delta_hvap = np.asarray(dh, dtype=float)
    ph.cp_vapor = np.asarray(cpv, dtype=float)
    ph.cp_liq = np.asarray(cpl, dtype=float)
    ph.name_species = ['s%d' % i for i in range(len(mw))]
    ph.num_species = len(mw)
    x = np.asarray(x, dtype=float)
    x = x / x.sum()
    ph.mole_frac = x
    ph.mass_frac = x * ph.mw / np.dot(x, ph.mw)
    ph.temp = 300.0
    return ph, x


def _cases():
    return [
        dict(temp=660.0, mw=[18, 100], tc=[650, 700], tref=[350, 350],
             dh=[40000, 60000], cpv=[[35], [80]], cpl=[[75], [150]],
             x=[0.5, 0.5]),
        dict(temp=660.0, mw=[28, 46, 78], tc=[650, 700, 720],
             tref=[300, 351, 353], dh=[6000, 38600, 30700],
             cpv=[[29.0, 0.004], [52.0, 0.06], [60.0, 0.09]],
             cpl=[[55.0, 0.01], [110.0, 0.05], [130.0, 0.02]],
             x=[0.2, 0.5, 0.3]),
        dict(temp=600.0, mw=[18, 32, 60, 2], tc=[700, 500, 720, 400],
             tref=[373, 300, 370, 300], dh=[40700, 9000, 45000, 1000],
             cpv=[[33.0, 0.002], [28.0, 0.006], [70.0, 0.05], [28.8, 0.001]],
             cpl=[[75.0, 0.003], [55.0, 0.02], [140.0, 0.04], [20.0, 0.01]],
             x=[0.1, 0.4, 0.2, 0.3]),
        dict(temp=600.0, mw=[28, 46, 32, 92, 44], tc=[400, 700, 450, 750, 500],
             tref=[300, 351, 300, 384, 300], dh=[5000, 38600, 7000, 33200, 9000],
             cpv=[[29.0, 0.003], [52.0, 0.06], [28.0, 0.005], [80.0, 0.1], [36.0, 0.02]],
             cpl=[[56.0, 0.01], [110.0, 0.05], [54.0, 0.02], [150.0, 0.03], [80.0, 0.01]],
             x=[0.3, 0.1, 0.2, 0.15, 0.25]),
    ]


def residual() -> float:
    worst = 0.0
    for c in _cases():
        n = len(c['mw'])
        ph, x = _make(c['mw'], c['tc'], c['tref'], c['dh'], c['cpv'], c['cpl'], c['x'])
        mw = np.asarray(c['mw'], dtype=float)
        w = x * mw / np.dot(x, mw)
        for basis, frac in (('mole', x), ('mass', w)):
            try:
                per = np.asarray(ph.getEnthalpy(temp=c['temp'], mole_frac=x,
                                                total_h=False, basis=basis),
                                 dtype=float)
                tot = float(np.asarray(ph.getEnthalpy(temp=c['temp'], mole_frac=x,
                                                      total_h=True, basis=basis),
                                       dtype=float).reshape(-1)[0])
            except Exception:
                return 1.0
            if per.size != n or per.ndim > 2 or (per.ndim == 2 and per.shape[0] != 1):
                return 1.0
            closed = float(np.dot(per.reshape(-1), frac))
            rel = abs(closed - tot) / max(abs(tot), 1.0)
            if not np.isfinite(rel):
                return 1.0
            worst = max(worst, rel)
    return worst

```
</details>


### i177_c3: Species relabelling preserves component properties under the corresponding permutation, and mass-specific and molar enthalpies differ by molecular weight.

**Statement.** Relabelling species permutes the per-species vapor enthalpies by the same permutation, and the per-species mass-basis enthalpy times mw_i/1000 equals the mole-basis enthalpy, with the supercritical split active.

$$
h_j^{\mathrm{mol}\prime}=h_{p(j)}^{\mathrm{mol}},\qquad h_i^{\mathrm{mol}}=\frac{M_i}{1000}h_i^{\mathrm{mass}}
$$

**Symbols.** p maps each relabelled position j to its original species index; the prime denotes the relabelled fixture; Mi is molecular weight in g/mol; molar and mass enthalpies are in J/mol and J/kg.

**Assumptions.**
- Every species property and its composition entry are permuted together.
- Both bases use the same species reference states.

**Code under test.** PharmaPy/Phases.py: VaporPhase.getEnthalpy and getHeatVaporization, called repeatedly with permuted properties and different bases; PharmaPy/ThermoModule.py: sensible-enthalpy and basis conversions. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **vacuous**, medium confidence. Both stated relations are valid, and the unit conversion is correct. Under the rubric's strict independence requirement, however, every numerical reference originates from another execution of the same getEnthalpy path. Permutation and basis consistency constrain its behavior but do not supply independently derived species enthalpies.

**Problems noted.**
- Expected numerical values are transformed target outputs.
- A consistently wrong, permutation-covariant enthalpy calculation with correct unit conversion can pass.
- The shape and metamorphic checks can detect ordering or basis disagreements; they remain useful regression checks despite lacking an independent absolute oracle.
- Does not check permutation covariance on the mass basis or cover multiple temperatures.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1); post: pass (2.22e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Smith, Van Ness, and Abbott, Introduction to Chemical Engineering Thermodynamics, for molar and mass-specific property conversion; species permutation covariance follows from relabelling.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus model=opus
# candidate: 3
import numpy as np

ISSUE = 177
KIND = "metamorphic"
STATEMENT = ("Relabelling species permutes the per-species vapor enthalpies by the "
             "same permutation, and the per-species mass-basis enthalpy times "
             "mw_i/1000 equals the mole-basis enthalpy, with the supercritical "
             "split active.")
# Both relations are exact algebraic identities (reordering and a unit
# conversion); round-off is ~1e-15 relative, so 1e-6 separates noise from a
# species-order or axis error, which is O(1).
TOLERANCE = 1e-6


def _make(mw, tc, tref, dh, cpv, cpl, x):
    from PharmaPy.Phases import VaporPhase
    ph = VaporPhase.__new__(VaporPhase)
    ph.mw = np.asarray(mw, dtype=float)
    ph.t_crit = np.asarray(tc, dtype=float)
    ph.tref_hvap = np.asarray(tref, dtype=float)
    ph.delta_hvap = np.asarray(dh, dtype=float)
    ph.cp_vapor = np.asarray(cpv, dtype=float)
    ph.cp_liq = np.asarray(cpl, dtype=float)
    ph.name_species = ['s%d' % i for i in range(len(mw))]
    ph.num_species = len(mw)
    x = np.asarray(x, dtype=float)
    x = x / x.sum()
    ph.mole_frac = x
    ph.mass_frac = x * ph.mw / np.dot(x, ph.mw)
    ph.temp = 300.0
    return ph, x


def _per_species(c, perm, basis):
    p = np.asarray(perm)
    ph, x = _make(np.asarray(c['mw'], float)[p], np.asarray(c['tc'], float)[p],
                  np.asarray(c['tref'], float)[p], np.asarray(c['dh'], float)[p],
                  np.asarray(c['cpv'], float)[p], np.asarray(c['cpl'], float)[p],
                  np.asarray(c['x'], float)[p])
    n = len(p)
    out = np.asarray(ph.getEnthalpy(temp=c['temp'], mole_frac=x, total_h=False,
                                    basis=basis), dtype=float)
    if out.size != n or out.ndim > 2 or (out.ndim == 2 and out.shape[0] != 1):
        return None
    return out.reshape(-1)


def _cases():
    return [
        (dict(temp=660.0, mw=[18, 100], tc=[650, 700], tref=[350, 350],
              dh=[40000, 60000], cpv=[[35], [80]], cpl=[[75], [150]],
              x=[0.5, 0.5]),
         [1, 0]),
        (dict(temp=660.0, mw=[28, 46, 78], tc=[650, 700, 720],
              tref=[300, 351, 353], dh=[6000, 38600, 30700],
              cpv=[[29.0, 0.004], [52.0, 0.06], [60.0, 0.09]],
              cpl=[[55.0, 0.01], [110.0, 0.05], [130.0, 0.02]],
              x=[0.2, 0.5, 0.3]),
         [2, 0, 1]),
        (dict(temp=600.0, mw=[28, 46, 32, 92, 44], tc=[400, 700, 450, 750, 500],
              tref=[300, 351, 300, 384, 300], dh=[5000, 38600, 7000, 33200, 9000],
              cpv=[[29.0, 0.003], [52.0, 0.06], [28.0, 0.005], [80.0, 0.1], [36.0, 0.02]],
              cpl=[[56.0, 0.01], [110.0, 0.05], [54.0, 0.02], [150.0, 0.03], [80.0, 0.01]],
              x=[0.3, 0.1, 0.2, 0.15, 0.25]),
         [3, 1, 4, 0, 2]),
    ]


def residual() -> float:
    worst = 0.0
    for c, perm in _cases():
        n = len(c['mw'])
        ident = list(range(n))
        mw = np.asarray(c['mw'], dtype=float)
        try:
            h_mole = _per_species(c, ident, 'mole')
            h_mass = _per_species(c, ident, 'mass')
            h_mole_p = _per_species(c, perm, 'mole')
        except Exception:
            return 1.0
        if h_mole is None or h_mass is None or h_mole_p is None:
            return 1.0
        # permutation covariance
        ref = h_mole[np.asarray(perm)]
        rel_p = np.max(np.abs(h_mole_p - ref) / np.maximum(np.abs(ref), 1.0))
        # basis consistency: J/kg * (g/mol) / 1000 = J/mol
        conv = h_mass * mw / 1000.0
        rel_b = np.max(np.abs(conv - h_mole) / np.maximum(np.abs(h_mole), 1.0))
        for r in (rel_p, rel_b):
            if not np.isfinite(r):
                return 1.0
            worst = max(worst, float(r))
    return worst

```
</details>


## #269: [Phases] Remove shape-factor dependence from number-to-volume distribution fractions

Category: basis · touched: `PharmaPy/Phases.py` · pre `4c3c888195` → post `79967e86b2`


### i269_c1: A common particle shape factor cancels from volume fractions, but numerical bin ratios require an explicit binning convention.

**Statement.** Number-to-volume fractions depend only on relative bin volumes kv*n_i*dx_i*x_i**3, so the common shape factor kv cancels: the fractions are identical for every physical kv, and the ratios between bins equal the ratios of their independently computed volumes.

$$
f_i=\frac{V_i}{\sum_j V_j},\quad V_i=k_v N_i L_i^3,\quad \frac{\partial f_i}{\partial k_v}=0,\quad \frac{f_i}{f_j}=\frac{N_i L_i^3}{N_j L_j^3}
$$

**Symbols.** f_i: volume fraction; V_i: represented bin volume; N_i: bin particle count; L_i: representative size in meters; k_v: common dimensionless volume shape factor.

**Assumptions.**
- Particles share a size-independent shape factor.
- The ratio check identifies bin counts with number density times the candidate's chosen widths.
- All reference bins have positive represented volume.

**Code under test.** PharmaPy/Phases.py: SolidPhase.__init__, _get_grid_spacing, getDistribution, getMoments, convert_distribution(num_distr=...). (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **wrong**, high confidence. Shape-factor invariance is valid and meaningfully tested. However, the combined residual also requires full uniform widths and extended geometric-mean boundaries. Those reproduce the current binning convention rather than follow uniquely from physics. getMoments instead uses trapezoidal weights. A conversion using consistent trapezoidal bin contributions would preserve shape-factor invariance and normalization while failing these endpoint ratios. Under the rubric, this additional convention-dependent requirement makes the candidate wrong.

**Problems noted.**
- Nonzero endpoints expose a convention-dependent ratio requirement: the uniform fixture assigns full endpoint widths, whereas trapezoidal integration assigns half widths.
- For the geometric grid, trapezoidal weights are [5, 15, 30, 60, 40] micrometers, which are not proportional to the candidate's widths across all bins.
- Does not check absolute normalization; a shape-independent common scaling error can pass.
- Does not exercise crystallizer result publication.

**Execution.** **rejects the fix** (violated after the fix). Pre: violation (9); post: violation (0.667).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Randolph and Larson, Theory of Particulate Processes, for particle-size distributions and moment representations; the selected boundary convention is not a physical law.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus model=opus
# candidate: 1
ISSUE = 269
KIND = "metamorphic"
STATEMENT = ("Number-to-volume fractions depend only on relative bin volumes kv*n_i*dx_i*x_i**3, "
             "so the common shape factor kv cancels: the fractions are identical for every "
             "physical kv, and the ratios between bins equal the ratios of their independently computed volumes.")
# Pure algebra (no solver); the only error is float rounding (~1e-15), so 1e-6 cleanly
# separates noise from the bug, which scales the output by kv (residual >= 0.5 here).
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    mass_frac = [1, 0, 0, 0, 0]
    # kv values: thin plate, octahedron-ish, sphere (pi/6), cube
    kvs = (0.1, 0.4714, np.pi / 6, 1.0)

    # Uniform grid and a geometric grid (ratio 2); positive interior and end-loaded profiles
    cases = []
    x_u = np.array([50., 100., 150., 200., 250.])  # [um]
    n_u = np.array([2e6, 8e6, 3e6, 1e6, 5e5])      # [#/um]
    w_u = np.full_like(x_u, 50.)                   # [um] uniform widths
    cases.append((x_u, n_u, w_u))

    x_g = 10. * 2. ** np.arange(5)                 # [10, 20, 40, 80, 160] um
    n_g = np.array([4e7, 9e6, 2e6, 3e5, 4e4])      # [#/um]
    # Independent geometric bin widths: boundaries at geometric means,
    # outer boundaries extended by the ratio r=2.
    r = 2.
    b = np.empty(len(x_g) + 1)
    b[1:-1] = np.sqrt(x_g[1:] * x_g[:-1])
    b[0] = b[1] / r
    b[-1] = b[-2] * r
    w_g = np.diff(b)
    cases.append((x_g, n_g, w_g))

    worst = 0.0
    for x, n, w in cases:
        ref = None
        for kv in kvs:
            solid = SolidPhase(path, mass_frac=mass_frac, kv=kv,
                               x_distrib=x.copy(), distrib=n.copy())
            f = np.asarray(solid.convert_distribution(num_distr=solid.distrib),
                           dtype=float).ravel()
            if not np.all(np.isfinite(f)):
                return float("inf")
            if ref is None:
                ref = f
            else:
                worst = max(worst, np.max(np.abs(f - ref)) / max(np.max(np.abs(ref)), 1e-300))

            # bin-to-bin ratios must equal ratios of physical bin volumes
            vol_bins = kv * n * w * x ** 3
            exp_ratio = vol_bins / vol_bins[1]
            got_ratio = f / f[1]
            worst = max(worst, np.max(np.abs(got_ratio - exp_ratio) / np.abs(exp_ratio)))
    return float(worst)

```
</details>


### i269_c2: On the specified quadrature-compatible fixtures, volume fractions are normalized relative particle-bin volumes and are independent of a common shape factor.

**Statement.** On a uniform grid with zero-valued endpoints, where bin sums equal trapezoidal moments, number-to-volume fractions equal the independently computed bin-volume fractions and sum to 1 for any physical kv.

$$
f_i=\frac{k_v n_i\Delta L\,L_i^3}{\sum_j k_v n_j\Delta L\,L_j^3}=\frac{n_iL_i^3}{\sum_j n_jL_j^3},\qquad \sum_i f_i=1
$$

**Symbols.** f_i: volume fraction; n_i: number density per unit size; Delta L: common size spacing; L_i: particle size, using consistent length units; k_v: common volume shape factor.

**Assumptions.**
- Uniform spacing and zero-valued endpoints make bin summation and trapezoidal third-moment integration agree.
- Total represented particle volume is positive.
- A common shape factor applies to every size bin.

**Code under test.** PharmaPy/Phases.py: SolidPhase.__init__, getDistribution, getMoments, convert_distribution(num_distr=...). (exercises the change: yes)

**Kind** bounds; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. The expected fractions are independently constructed from supplied particle counts and cubic sizes. The constructor's default zero mass preserves these inputs as number densities. Uniform spacing cancels, and zero endpoints eliminate the endpoint-weight discrepancy with getMoments. Thus normalization and the expected fractions follow on these fixtures without imposing a disputed nonuniform-grid convention. The 1e-6 tolerance comfortably accommodates arithmetic rounding.

**Problems noted.**
- The temporary volume weights use micrometer-cubed units; this is acceptable because the common SI conversion and shape factor cancel during normalization.
- Does not cover nonuniform grids, end-loaded distributions, refreshed widths, or crystallizer publication.
- The normalization conclusion must remain restricted to the stated quadrature-compatible fixtures.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.9); post: pass (2.22e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Randolph and Larson, Theory of Particulate Processes, for number- and volume-based particle-size distributions and third moments.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus model=opus
# candidate: 2
ISSUE = 269
KIND = "bounds"
STATEMENT = ("On a uniform grid with zero-valued endpoints, where bin sums equal trapezoidal moments, "
             "number-to-volume fractions equal the independently computed bin-volume fractions and sum to 1 for any physical kv.")
# Algebraic check, float rounding only (~1e-15). The bug gives sums equal to kv (e.g. 0.1 or 0.52),
# which is far above 1e-6.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    fixtures = [
        # issue fixture: two occupied bins with equal crystal volumes -> [0, .5, .5, 0]
        (np.array([0., 50., 100., 150.]), np.array([0., 8e6, 1e6, 0.])),
        # richer uniform zero-ended fixture
        (np.array([20., 40., 60., 80., 100., 120.]),
         np.array([0., 5e7, 2e7, 6e6, 1e6, 0.])),
    ]
    worst = 0.0
    for x, n in fixtures:
        dx = x[1] - x[0]  # [um]
        vol_bins = n * dx * x ** 3          # kv omitted: it is a common factor
        expected = vol_bins / vol_bins.sum()
        for kv in (0.1, 0.2, 0.5, np.pi / 6, 1.0):
            solid = SolidPhase(path, mass_frac=[1, 0, 0, 0, 0], kv=kv,
                               x_distrib=x.copy(), distrib=n.copy())
            f = np.asarray(solid.convert_distribution(num_distr=solid.distrib),
                           dtype=float).ravel()
            if not np.all(np.isfinite(f)) or np.any(f < -1e-12):
                return float("inf")
            worst = max(worst, abs(f.sum() - 1.0))
            worst = max(worst, np.max(np.abs(f - expected)) / np.max(expected))
    return float(worst)

```
</details>


### i269_c3: Consistent conversion between volume-bin fractions and number density preserves the original fractions when the two quadratures agree.

**Statement.** Volume fractions -> number density (constructor, mass > 0) -> volume fractions is an identity when the two quadratures agree (uniform grid, zero-weight endpoints): solid volume is conserved through the round trip for any shape factor.

$$
n_i=\frac{(m/\rho)w_i}{k_v L_i^3\Delta L},\qquad f_i=\frac{k_v n_iL_i^3\Delta L}{\sum_j k_v n_jL_j^3\Delta L}=w_i,\qquad \sum_i w_i=1
$$

**Symbols.** n_i: number density per unit size; m: solid mass; rho: solid density; w_i: input volume fraction; f_i: recovered volume fraction; L_i: size in meters; Delta L: spacing in meters; k_v: common volume shape factor.

**Assumptions.**
- Positive mass makes the constructor interpret the supplied distribution as bin weights.
- The phase uses one solid density across size bins.
- Uniform spacing and zero-weight endpoints make both quadratures agree.
- Every grid size is positive, avoiding division by zero.

**Code under test.** PharmaPy/Phases.py: SolidPhase.__init__, getDistribution, convert_distribution(vol_distr=...), getMoments, convert_distribution(num_distr=...). (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6.1-sol): **correct**, high confidence. The constructor normalizes raw weights and converts them to number density using mass, density, shape factor, cubic size, and bin width. For these fixtures, the third moment represents exactly the same bin-volume sum. Recovering the independently specified normalized weights is therefore a valid identity. The expected result comes from the input weights rather than either conversion's output, so the check is not tautological.

**Problems noted.**
- Checks preservation of relative fractions, not absolute solid-volume conservation; a common number-density scaling error could cancel in the recovered fractions.
- Shared errors in the forward and reverse conversions can escape a round-trip check.
- Does not cover nonuniform-grid quadrature mismatch or crystallizer publication.
- The 1e-6 tolerance is appropriate for these algebraic fixtures without solver integration.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.9); post: pass (1.22e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; transcribed by the reviewer pass). Randolph and Larson, Theory of Particulate Processes, for transformations between number- and volume-based particle-size distributions.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=pilot-opus model=opus
# candidate: 3
ISSUE = 269
KIND = "balance_closure"
STATEMENT = ("Volume fractions -> number density (constructor, mass > 0) -> volume fractions is an identity "
             "when the two quadratures agree (uniform grid, zero-weight endpoints): solid volume is conserved "
             "through the round trip for any shape factor.")
# Algebraic round trip with float rounding only. The bug returns kv * w (e.g. 0.1*w), so the residual
# is O(1) against a 1e-6 tolerance.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    x = np.array([50., 100., 150., 200., 250., 300.])   # [um], uniform, no zero size
    raw = np.array([0., 2., 5., 3., 1., 0.])            # volume weights, zero endpoints
    w = raw / raw.sum()                                 # expected volume fractions
    worst = 0.0
    for kv in (0.1, 0.3, np.pi / 6, 1.0):
        for mass in (1e-3, 2.5):  # [kg]
            solid = SolidPhase(path, mass=mass, mass_frac=[1, 0, 0, 0, 0], kv=kv,
                               x_distrib=x.copy(), distrib=raw.copy(),
                               distrib_type='vol_perc')
            f = np.asarray(solid.convert_distribution(num_distr=solid.distrib),
                           dtype=float).ravel()
            if not np.all(np.isfinite(f)):
                return float("inf")
            worst = max(worst, np.max(np.abs(f - w)) / np.max(w))
    return float(worst)

```
</details>
