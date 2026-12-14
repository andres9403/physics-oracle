# Invariant catalog: run `full-patch`

Generator: claude-haiku-5-5, claude-opus-5-5 (without issue text). Execution outcome is pre-fix → post-fix; neither the reviewer nor the human gate saw it. References are suggestions and must be verified before citing.

| Candidate | Law | Reviewer | Execution | Human gate |
|---|---|---|---|---|
| i18_c1.py | Specific and molar enthalpy describe the same extensive energy per different amount bases; multiplying the mass-specific value by the mixture molar mass converts J/kg to J/mol. | correct | detects | — |
| i18_c2.py | For the ideal-mixture model with no excess enthalpy, mixture mass-specific enthalpy is the mass-fraction-weighted sum of the component mass-specific enthalpies at the same state and reference. | correct | detects | — |
| i18_c3.py | For ideal streams mixed adiabatically at a common temperature, total enthalpy is conserved; the outlet composition is mass-weighted, so its mass-specific enthalpy obeys the corresponding linear mixing relation. | correct | detects | — |
| i20_c1.py | For a pore liquid whose density changes with composition, the total liquid-mass balance must include the density change. The candidate omits it, while the model recalculates liquid density from composition. | wrong | detects | — |
| i20_c2.py | For a pore-liquid species inventory with composition-dependent liquid density, its mass balance includes the density derivative. The candidate omits that term although the model recalculates density from composition. | wrong | detects | — |
| i20_c3.py | With an ideal liquid, equal volatile vapor pressures, and zero volatile vapor in the gas, each molar evaporation rate is proportional to liquid mole fraction. Converting those rates to mass gives removal proportional to liquid mass fraction, so liquid mass fractions remain constant during evaporation. | correct | detects | — |
| i21_c1.py | For zero initial vapor fractions and no convection, interphase transfer changes each gas species and liquid species at rates proportional to the same mass transfer rate; their species ratios therefore match, independent of molar mass. | correct | detects | — |
| i21_c2.py | Under the stated ideal-activity and zero-vapor-fraction conditions, the molar linear-driving-force flux converts to mass flux by multiplying by molar mass; the liquid mass loss and gas uptake must reflect that same component mass flux. | correct | detects | — |
| i21_c3.py | When material_balance receives component drying rates on a mass basis, zero gas composition and zero velocity make gas uptake ratios match the corresponding liquid mass-loss ratios. | correct | detects | — |
| i22_c1.py | A batch reaction heat source is the negative sum of raw-basis reaction enthalpies times the corresponding raw-basis extent rates, multiplied by liquid volume. | correct | detects | — |
| i22_c2.py | Scaling a raw stoichiometric reaction and its enthalpy by the same positive factor preserves species rates and reaction heat when the normalized-basis rate law is held fixed. | correct | detects | — |
| i22_c3.py | For an adiabatic steady plug-flow reactor, the reaction heat source per reactor volume equals volumetric flow times volumetric heat capacity times the axial temperature gradient, with extent rates consistent with the material balance. | correct | detects | — |
| i24_c1.py | For the same condensed state and heat capacity, latent cooling at power Q is canceled by convective heating at the same power, when these are the only condensed-phase energy terms. | correct | detects | — |
| i24_c2.py | With latent heat as the only condensed-phase energy term, condensed-phase heat capacity per bed volume times the temperature rate equals negative latent power per bed volume. | correct | detects | — |
| i24_c3.py | The magnitude of the latent contribution to the condensed-temperature rate is latent power divided by condensed-phase heat capacity per bed volume. | correct | detects | — |
| i25_c1.py | For adiabatic batch mixing without phase change, total inlet enthalpy equals total outlet enthalpy. Under the stated ideal-mixture and pure-solid assumptions, the independently computed root gives the outlet temperature. | correct | detects? | — |
| i25_c2.py | For adiabatic mixing with no phase change, if all inlet phases begin at the same temperature, the mixed outlet remains at that temperature, provided the mixture enthalpy is additive on the phase-mass basis. | correct | detects? | — |
| i25_c3.py | Scaling every batch inlet inventory by the same positive factor while holding intensive states fixed preserves the adiabatic outlet temperature and scales outlet phase inventories by that factor. | correct | detects? | — |
| i29_c1.py | The semi-discrete liquid-held concentration inventory changes only by the net solute flux at the cake boundaries. With zero inlet flux and outlet upwinding, the rate is the negative outlet flux times the last-cell concentration. | correct | detects | — |
| i29_c2.py | For positive face liquid flux, first-order upwinding carries the upstream cell concentration at each downstream face; at the outlet it carries the last cell concentration. The stated flux-recursion form is consistent with the conservative balance, but the candidate's definition of F has an incompatible scale. | wrong | detects | — |
| i29_c3.py | For passive solute transport with concentration-independent liquid flow, the concentration equation is linear: adding a spatially uniform concentration offset leaves concentration rates unchanged, scaling concentrations scales their rates, a uniform composition remains uniform, and saturation rates do not depend on concentration. | correct | vacuous | — |
| i30_c1.py | Each liquid-phase composition sums to one on every stage. | wrong | broken | — |
| i30_c2.py | At steady state, with no reaction or other source or sink, each species entering the column must leave it. With normalized phase compositions and constant phase flows, the omitted final-component stage balance is implied by the other component balances and the phase-sum constraints. | wrong | broken | — |
| i30_c3.py | For K_i=1 and efficiency one, each stage has equal light- and heavy-phase compositions; the steady compositions follow from the countercurrent component balances. | wrong | broken | — |
| i46_c1.py | For a closed MSMPR with constant liquid density, crystallization changes the liquid composition while preserving the sum of liquid-phase mass concentrations. | correct | detects | — |
| i46_c2.py | At fixed liquid state, liquid density, liquid volume fraction, and crystallization mass rate, the liquid-composition derivatives do not depend separately on crystal density and growth rate. | correct | detects | — |
| i46_c3.py | With a feed matching the tank slurry and constant liquid density, convection leaves liquid composition unchanged; crystallization changes liquid mass fractions according to the concentration balance divided by liquid density. | correct | detects | — |
| i47_c1.py | With no crystals, no crystallization transfer, and a constant-volume, well-mixed MSMPR, each liquid species follows the CSTR dilution balance. The returned composition derivative is on a mass-concentration basis for either kinetics-input basis. | correct | detects | — |
| i47_c2.py | For the same liquid concentration, density, crystal moments, and temperature, concentration-basis and mass-fraction-basis kinetics with correspondingly converted solubility have the same relative supersaturation and therefore the same rates and crystal mass transfer. The physical concentration-state derivative should consequently agree between the two units. | correct | detects | — |
| i47_c3.py | In a closed batch crystallizer where only target species A forms pure crystals, the liquid inventory rate of each species equals the negative rate at which that species enters the solid. The target crystal mass rate is rho_s k_v times the total third-moment rate. | correct | vacuous | — |
| i50_c1.py | For a normalized solid mass-fraction composition, total moles equal the sum of each species' mass divided by its molecular weight, with kg converted to g. | correct | detects | — |
| i50_c2.py | When mass is inferred from the supplied solid volume and density, the phase mole amount must equal the inferred mass converted to grams and divided by molecular weight. | correct | detects | — |
| i50_c3.py | For a pure solid of fixed density and molecular weight, moles per unit solid volume equal the molar density, independent of the amount of solid. | correct | detects | — |
| i51_c1.py | For a total-population number distribution, solid volume is the shape factor times its third moment; solid mass is density times volume. | fragile | detects | — |
| i51_c2.py | At fixed distribution, grid, composition, temperature, and density, construction and updating should yield the same solid volume and mass; both should scale linearly with the volumetric shape factor. | correct | detects | — |
| i51_c3.py | The stored moment vector has the configured length, and each entry is the corresponding size-distribution moment converted to SI size units. | fragile | detects | — |
| i52_c1.py | For a two-phase slurry with additive liquid and crystal volumes, the liquid occupies the remainder after accounting for the shape-corrected solid volume fraction. | correct | detects | — |
| i52_c2.py | For a cake whose bulk volume consists of solid material and pore space, the packed solid fraction times cake volume equals the true crystal volume. | correct | detects | — |
| i52_c3.py | For a two-phase stream with additive phase volumes and constant phase densities, the phase volumetric flows sum to the slurry volumetric flow, and the slurry mass flow equals the sum of each phase density times its volumetric flow. | correct | vacuous | — |
| i58_c1.py | For an ideal liquid mixture with additive pure-component molar volumes, each species’ molar concentration is its mole fraction divided by the mixture’s molar volume. | correct | detects | — |
| i58_c2.py | For each nonreacting species at steady state, feed molar flow equals the sum of outlet molar flows; an outlet molar flow is its volumetric flow times its molar concentration. | correct | detects | — |
| i58_c3.py | For a homogeneous mixture, partial mass concentrations sum to the mixture mass density, and their normalized values equal species mass fractions calculated from mole fractions and molar masses. | correct | detects | — |
| i59_c1.py | At a specified liquid composition and temperature, relative volatility to the heavy key is the ratio of the species’ equilibrium ratios. Shortcut volatility evaluated at the column-model bubble point must use that same activity model for both the bubble point and K-values. | correct | detects | — |
| i59_c2.py | At the feed bubble point, species volatility ordering for key classification must be determined from the equilibrium ratios of the selected activity model at the feed composition and temperature. | correct | detects | — |
| i59_c3.py | For a liquid at its bubble-point temperature and pressure, the vapor composition obtained from equilibrium ratios sums to one; equivalently, the temperature residual sum_i x_i K_i - 1 is zero. | correct | detects | — |
| i68_c1.py | Open-system energy balance: when feed and tank phases have equal specific enthalpy, crystallization and heat transfer are zero, and the feed density matches the tank liquid density, feed enthalpy input cancels the enthalpy carried by the accumulating mass, so the tank temperature does not change. | correct | broken | — |
| i68_c2.py | A heat-capacity property evaluation must not mutate the caller's phase-volume fractions; a subsequent mixture enthalpy evaluation must therefore use the original volume partition. | correct | detects | — |
| i68_c3.py | For a well-mixed continuous tank with equal inlet and tank volumetric enthalpy, no crystallization, and no temperature difference driving jacket heat transfer, the tank temperature is stationary; a jacket at tank temperature with matching inlet temperature is also stationary. | correct | broken | — |
| i72_c1.py | For a binary mixture with constant relative volatility and constant molar overflow, the Underwood minimum reflux agrees with the McCabe–Thiele minimum reflux at the feed pinch for the tested feed qualities. | correct | detects | — |
| i72_c2.py | For a binary mixture with constant relative volatility, the saturated-vapor and saturated-liquid Underwood minimum refluxes satisfy the stated alpha-independent relation. | correct | detects | — |
| i72_c3.py | For a feasible column design, operating reflux must be at least the minimum reflux; the shortcut-design policy must therefore return R_oper >= R_min for each tested specification. | correct | detects | — |
| i74_c1.py | For a narrowly distributed, completely wettable cake with uniform liquid properties, irreducible saturation follows the stated capillary-number correlation using particle diameter in metres. | correct | detects | — |
| i74_c2.py | For a completely wettable cake, the entry pressure is the number-distribution average of the size-dependent Wakeman threshold pressure, with diameter in metres and number density integrated over the native micrometre grid. | correct | detects | — |
| i74_c3.py | For a narrowly distributed, completely wetted cake with uniform liquid properties, DeliquoringStep's irreducible saturation follows the capillary-number correlation using particle diameter in metres. | correct | detects | — |
| i80_c1.py | A state’s IDA flag is 1 exactly when its time derivative contributes to a residual. Here, the independent light-phase fractions and internal energy are differential; the dependent light fraction, all heavy fractions, and temperature are algebraic, with this pattern repeated per stage. | correct | detects | — |
| i80_c2.py | Summing the stage energy balances cancels the internal interstage enthalpy flows. The total internal-energy accumulation equals inlet enthalpy flow minus outlet enthalpy flow, using each inlet’s temperature and the model’s countercurrent outlet locations. | correct | detects | — |
| i80_c3.py | Renaming the two inlet streams while preserving which physical stream supplies the light and heavy phases must leave the DAE residual unchanged; the stream names are labels, while the phase roles and inlet states determine the balances. | correct | detects | — |
| i81_c1.py | For the model’s clipped relative-permeability law, gas flow at saturation at or below irreducible saturation follows Darcy’s law with k_rg=1. | correct | detects | — |
| i81_c2.py | For a gas species absent at the instant considered, with zero gas velocity, its mass-fraction derivative equals its source per bed volume divided by gas mass holdup per bed volume. | correct | detects | — |
| i81_c3.py | With pressure gradient, viscosity, and other local state variables held fixed, the model’s Darcy velocity is node-local in saturation, nonincreasing with saturation, and zero at full liquid saturation. | correct | detects | — |
| i87_c1.py | For an adiabatic, nonreacting semibatch reactor with ideal liquid enthalpies, the temperature derivative follows from the inlet enthalpy difference divided by the reactor heat capacity. | wrong | detects | — |
| i87_c2.py | A consistently formulated energy balance is invariant to the arbitrary reference temperature used to tabulate species enthalpies. | correct | detects | — |
| i87_c3.py | For an ideal liquid semibatch system with no reaction heat or heat transfer, adding feed at the reactor temperature causes no temperature change, regardless of feed composition. | correct | detects | — |
| i101_c1.py | Adding a supercritical carrier species must leave each condensable species’ pure-component latent heat unchanged, while the carrier’s latent heat is zero and the species axis remains aligned. | correct | detects | — |
| i101_c2.py | Mass- and mole-basis latent heats for a species convert through its molar mass; at that species’ reference temperature, the mole-basis value equals its tabulated reference enthalpy. | correct | detects | — |
| i101_c3.py | With heat transfer and heat loss set to zero, latent evaporation cools the condensed phase at a rate equal to the sum of each volatile species’ mass drying rate times its own mass-basis latent heat, divided by the condensed-phase volumetric heat capacity. | correct | vacuous | — |
| i156_c1.py | Solid mole amount follows from mass and mixture-average molecular weight; distribution-derived solid mass is density times shape-adjusted third moment. | fragile | detects | — |
| i156_c2.py | For a slurry initialized from volume-normalized moments, the physical solid volume is the shape-adjusted third moment times slurry volume; phase volumes sum to slurry volume, and mass and moles follow from density and molecular weight. | correct | detects | — |
| i156_c3.py | For a slurry stream with a per-volume number distribution, solid mass flow follows from its volume fraction and density; mole flow follows from mass and molecular weight; phase mass flows close to total slurry mass flow. | fragile | detects | — |
| i177_c1.py | For an ideal mixture, mixture enthalpy is the sum of each species enthalpy weighted by its fraction on the selected basis. | correct | detects | — |
| i177_c2.py | The model assigns each supercritical species vapor sensible enthalpy and each subcritical species liquid sensible enthalpy plus Watson-correlated latent heat. | correct | detects | — |
| i177_c3.py | Molar and mass specific enthalpies describe the same state and differ by molecular weight; mixture values use the mixture mean molecular weight. | correct | detects | — |
| i269_c1.py | For a nonnegative, nonempty number population, normalized node volume contributions are nonnegative, at most one, and sum to one. | correct | detects | — |
| i269_c2.py | For a uniform solid density, the mass represented by the number distribution is density times the volume-weighted third moment. | fragile | detects | — |
| i269_c3.py | For a fixed size grid and consistent conversion rules, converting discrete volume fractions to number density and back recovers those fractions; number density scales linearly with inventory mass, while normalized volume fractions are invariant to scaling the number density. | correct | detects | — |

Reviewer verdict × execution outcome: correct/broken: 2, correct/detects: 54, correct/detects?: 3, correct/vacuous: 4, fragile/detects: 5, wrong/broken: 3, wrong/detects: 4

---

## #18: Critical: [Phases] VaporPhase mass-basis enthalpy weights latent heat by mole fraction

Category: basis · touched: `PharmaPy/Phases.py` · pre `1c3a046fce` → post `4098d77661`


### i18_c1: Specific and molar enthalpy describe the same extensive energy per different amount bases; multiplying the mass-specific value by the mixture molar mass converts J/kg to J/mol.

**Statement.** The mass-specific enthalpy of a vapor mixture times its mean molar mass must equal its molar enthalpy at the same state and reference.

$$
\hat{h}_{mass}\,\frac{\bar{M}}{1000} = \hat{h}_{mole}, \qquad \bar{M} = \sum_i x_i M_i
$$

**Symbols.** \hat{h}_{mass}: mixture vapor enthalpy relative to liquid at T_ref, J/kg; \hat{h}_{mole}: same quantity per mole of mixture, J/mol; \bar{M}: mean molar mass of the mixture, g/mol; x_i: mole fraction of species i, -; M_i: molar mass of species i, g/mol; 1000: g/kg conversion

**Assumptions.**
- Both bases describe the same state (same T, T_ref, composition)
- All species are subcritical at T so the same (liquid-sensible + vaporization) path applies
- Molar masses are taken from the compound database (mw in g/mol)

**Code under test.** PharmaPy.Phases.VaporPhase.getEnthalpy, called with total_h=True for both basis='mass' and basis='mole'. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The check compares two basis representations of the same mixture enthalpy. The conversion is an independently stated dimensional identity, and the code has separate mass- and mole-basis weighting for sensible and vaporization contributions. In the pre-patch implementation, the mass-basis vaporization contribution is weighted by mole fractions, so the identity can be violated; using mass fractions for that contribution restores the basis conversion.

**Problems noted.**
- The fixed five-entry composition assumes the compound database has exactly five species in the expected order.
- The stated all-subcritical assumption is stronger than necessary for the basis conversion; the code also has a supercritical sensible-heat branch.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.325); post: pass (1.53e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Felder & Rousseau, Elementary Principles of Chemical Processes (specific vs. molar properties)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 18
KIND = "dimensional"
STATEMENT = "The mass-specific enthalpy of a vapor mixture times its mean molar mass must equal its molar enthalpy at the same state and reference."
EQUATION = r"\hat{h}_{mass}\,\frac{\bar{M}}{1000} = \hat{h}_{mole}, \qquad \bar{M} = \sum_i x_i M_i"
SYMBOLS = (r"\hat{h}_{mass}: mixture vapor enthalpy relative to liquid at T_ref, J/kg; "
           r"\hat{h}_{mole}: same quantity per mole of mixture, J/mol; "
           r"\bar{M}: mean molar mass of the mixture, g/mol; x_i: mole fraction of species i, -; "
           r"M_i: molar mass of species i, g/mol; 1000: g/kg conversion")
ASSUMPTIONS = [
    "Both bases describe the same state (same T, T_ref, composition)",
    "All species are subcritical at T so the same (liquid-sensible + vaporization) path applies",
    "Molar masses are taken from the compound database (mw in g/mol)",
]
REFERENCE = "Felder & Rousseau, Elementary Principles of Chemical Processes (specific vs. molar properties)"
# Pure algebraic identity; only floating-point round-off (~1e-15 relative) separates the two sides.
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import VaporPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        raw = json.load(f)
    mw = np.array([float(v["mw"]) for v in raw.values()])  # g/mol

    x = np.array([0.1, 0.3, 0.2, 0.15, 0.25])
    vap = VaporPhase(path, temp=350.0, mole_frac=x, moles=1.0, verbose=False)

    worst = 0.0
    for temp in (330.0, 350.0, 370.0):
        h_mass = float(vap.getEnthalpy(temp=temp, mole_frac=x.copy(),
                                       total_h=True, basis='mass'))   # J/kg
        h_mole = float(vap.getEnthalpy(temp=temp, mole_frac=x.copy(),
                                       total_h=True, basis='mole'))   # J/mol
        mbar = float(np.dot(x, mw))  # g/mol
        lhs = h_mass * mbar / 1000.0
        res = abs(lhs - h_mole) / max(abs(h_mole), 1e-12)
        worst = max(worst, res)
    return worst

```
</details>


### i18_c2: For the ideal-mixture model with no excess enthalpy, mixture mass-specific enthalpy is the mass-fraction-weighted sum of the component mass-specific enthalpies at the same state and reference.

**Statement.** For an ideal vapor mixture (no enthalpy of mixing), the mass-specific mixture enthalpy equals the mass-fraction-weighted sum of the pure-component mass-specific enthalpies.

$$
\hat{h}_{mass}(T; w) = \sum_i w_i\, \hat{h}^{pure}_{i,mass}(T), \qquad w_i = \frac{x_i M_i}{\sum_j x_j M_j}
$$

**Symbols.** \hat{h}_{mass}(T; w): mixture vapor enthalpy relative to liquid at T_ref, J/kg; \hat{h}^{pure}_{i,mass}(T): enthalpy of pure vapor i (same reference), J/kg of i; w_i: mass fraction of i, -; x_i: mole fraction of i, -; M_i: molar mass of i, g/mol

**Assumptions.**
- Ideal mixture: zero excess enthalpy, which is what the model assumes (no mixing term)
- Each pure-component value is obtained from the same function evaluated at a unit composition vector, where mass and mole fractions coincide
- All species are subcritical at T

**Code under test.** PharmaPy.Phases.VaporPhase.getEnthalpy with total_h=True and basis='mass'; pure-component calls use unit composition vectors and the mixture call supplies mass_frac. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. With no mixing term, component enthalpies add on an extensive basis, so dividing by total mass yields the mass-fraction-weighted sum. Evaluating pure-component states supplies the component values while the mass-composition mixture call exercises the weighting under review. The check can detect the current mismatch where the mass-basis vaporization term is weighted by mole fractions.

**Problems noted.**
- The fixed five-entry mixture composition assumes the database contains exactly five species in the expected order.
- Pure-component enthalpies are obtained through the same function under test, so a bug shared by pure and mixture calls could escape; the check specifically tests the composition-weighting relation.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.325); post: pass (1.35e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (ideal-solution enthalpy, Delta H_mix = 0)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 18
KIND = "balance_closure"
STATEMENT = "For an ideal vapor mixture (no enthalpy of mixing), the mass-specific mixture enthalpy equals the mass-fraction-weighted sum of the pure-component mass-specific enthalpies."
EQUATION = r"\hat{h}_{mass}(T; w) = \sum_i w_i\, \hat{h}^{pure}_{i,mass}(T), \qquad w_i = \frac{x_i M_i}{\sum_j x_j M_j}"
SYMBOLS = (r"\hat{h}_{mass}(T; w): mixture vapor enthalpy relative to liquid at T_ref, J/kg; "
           r"\hat{h}^{pure}_{i,mass}(T): enthalpy of pure vapor i (same reference), J/kg of i; "
           r"w_i: mass fraction of i, -; x_i: mole fraction of i, -; M_i: molar mass of i, g/mol")
ASSUMPTIONS = [
    "Ideal mixture: zero excess enthalpy, which is what the model assumes (no mixing term)",
    "Each pure-component value is obtained from the same function evaluated at a unit composition vector, where mass and mole fractions coincide",
    "All species are subcritical at T",
]
REFERENCE = "Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (ideal-solution enthalpy, Delta H_mix = 0)"
# Linear combination of the same floating-point quantities; round-off only.
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import VaporPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        raw = json.load(f)
    mw = np.array([float(v["mw"]) for v in raw.values()])
    n = len(mw)

    x = np.array([0.1, 0.3, 0.2, 0.15, 0.25])
    w = x * mw / np.dot(x, mw)

    vap = VaporPhase(path, temp=350.0, mole_frac=x, moles=1.0, verbose=False)

    worst = 0.0
    for temp in (330.0, 350.0, 370.0):
        h_pure = np.zeros(n)
        for i in range(n):
            e = np.zeros(n)
            e[i] = 1.0
            h_pure[i] = float(vap.getEnthalpy(temp=temp, mole_frac=e,
                                              total_h=True, basis='mass'))
        expected = float(np.dot(w, h_pure))
        h_mix = float(vap.getEnthalpy(temp=temp, mass_frac=w.copy(),
                                      total_h=True, basis='mass'))
        scale = max(float(np.dot(w, np.abs(h_pure))), 1e-12)
        worst = max(worst, abs(h_mix - expected) / scale)
    return worst

```
</details>


### i18_c3: For ideal streams mixed adiabatically at a common temperature, total enthalpy is conserved; the outlet composition is mass-weighted, so its mass-specific enthalpy obeys the corresponding linear mixing relation.

**Statement.** Adiabatically mixing two ideal vapor streams at the same temperature conserves enthalpy, so the mass-specific enthalpy is linear in mass fractions under mass-weighted mixing.

$$
m_1\,\hat{h}_{mass}(T; w^{(1)}) + m_2\,\hat{h}_{mass}(T; w^{(2)}) = (m_1+m_2)\,\hat{h}_{mass}\!\left(T; \frac{m_1 w^{(1)} + m_2 w^{(2)}}{m_1+m_2}\right)
$$

**Symbols.** m_1, m_2: masses of the two streams, kg; w^{(k)}: mass-fraction vector of stream k, -; \hat{h}_{mass}(T; w): mixture vapor enthalpy relative to liquid at T_ref, J/kg; T: common temperature, K

**Assumptions.**
- Ideal mixing: zero heat of mixing, so the mixture at unchanged T has the summed enthalpy (first law, no heat or work)
- Both streams and the mixture are at the same T and share the same reference state
- All species are subcritical at T

**Code under test.** PharmaPy.Phases.VaporPhase.getEnthalpy with total_h=True and basis='mass', evaluated for two stream compositions and their mass-weighted mixture. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. This is a metamorphic check with related but distinct compositions. Under the stated ideal-mixture and common-temperature assumptions, component enthalpies add, requiring the extensive enthalpy relation. The current mass-basis vaporization contribution uses mole fractions, which generally breaks linearity in mass fractions.

**Problems noted.**
- The fixed five-entry compositions assume exactly five database species in the expected order.
- The relation checks isothermal mixing at a common temperature; it does not calculate the outlet temperature for general adiabatic mixing of streams at different temperatures.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.0103); post: pass (1.43e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Felder & Rousseau, Elementary Principles of Chemical Processes (energy balance on adiabatic mixing of ideal streams)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 18
KIND = "metamorphic"
STATEMENT = "Adiabatically mixing two ideal vapor streams at the same temperature conserves enthalpy, so the mass-specific enthalpy is linear in mass fractions under mass-weighted mixing."
EQUATION = r"m_1\,\hat{h}_{mass}(T; w^{(1)}) + m_2\,\hat{h}_{mass}(T; w^{(2)}) = (m_1+m_2)\,\hat{h}_{mass}\!\left(T; \frac{m_1 w^{(1)} + m_2 w^{(2)}}{m_1+m_2}\right)"
SYMBOLS = (r"m_1, m_2: masses of the two streams, kg; w^{(k)}: mass-fraction vector of stream k, -; "
           r"\hat{h}_{mass}(T; w): mixture vapor enthalpy relative to liquid at T_ref, J/kg; T: common temperature, K")
ASSUMPTIONS = [
    "Ideal mixing: zero heat of mixing, so the mixture at unchanged T has the summed enthalpy (first law, no heat or work)",
    "Both streams and the mixture are at the same T and share the same reference state",
    "All species are subcritical at T",
]
REFERENCE = "Felder & Rousseau, Elementary Principles of Chemical Processes (energy balance on adiabatic mixing of ideal streams)"
# Algebraic identity on extensive enthalpy; round-off only.
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import VaporPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        raw = json.load(f)
    mw = np.array([float(v["mw"]) for v in raw.values()])

    x1 = np.array([0.6, 0.05, 0.05, 0.05, 0.25])
    x2 = np.array([0.05, 0.5, 0.1, 0.3, 0.05])
    w1 = x1 * mw / np.dot(x1, mw)
    w2 = x2 * mw / np.dot(x2, mw)

    vap = VaporPhase(path, temp=350.0, mole_frac=x1, moles=1.0, verbose=False)

    worst = 0.0
    for (m1, m2) in ((1.0, 1.0), (0.3, 2.0)):
        for temp in (330.0, 360.0):
            wmix = (m1 * w1 + m2 * w2) / (m1 + m2)
            h1 = float(vap.getEnthalpy(temp=temp, mass_frac=w1.copy(),
                                       total_h=True, basis='mass'))
            h2 = float(vap.getEnthalpy(temp=temp, mass_frac=w2.copy(),
                                       total_h=True, basis='mass'))
            hm = float(vap.getEnthalpy(temp=temp, mass_frac=wmix.copy(),
                                       total_h=True, basis='mass'))
            lhs = m1 * h1 + m2 * h2
            rhs = (m1 + m2) * hm
            scale = max(abs(m1 * h1) + abs(m2 * h2), 1e-12)
            worst = max(worst, abs(lhs - rhs) / scale)
    return worst

```
</details>


## #20: Critical: [Drying] Liquid saturation balance mixes molar drying rate with mass density

Category: basis · touched: `PharmaPy/Drying_Model.py` · pre `4098d77661` → post `a3d22c3891`


### i20_c1: For a pore liquid whose density changes with composition, the total liquid-mass balance must include the density change. The candidate omits it, while the model recalculates liquid density from composition.

**Statement.** Total liquid mass balance in the drying cake: the rate at which liquid mass held in the pores (porosity * saturation * liquid density) falls must equal the summed evaporation mass flux, where each species' molar drying rate is multiplied by its molar mass.

$$
\varepsilon\,\rho_L\,\frac{dS}{dt} = -\sum_{i\in\mathrm{vol}} r_i\,\frac{M_i}{1000}
$$

**Symbols.** varepsilon: cake porosity [-]; rho_L: liquid mass density (mass basis, from mass fractions) [kg/m^3]; S: liquid saturation [-]; t: time [s]; r_i: molar drying rate of volatile species i per unit bed volume, r_i = k_y a_V max(y_i^eq - y_i, 0) [mol/m^3/s]; M_i: molar mass of species i [g/mol]; y_i^eq = gamma_i x_i^mol P_i^sat / P with gamma_i = 1 here [-]

**Assumptions.**
- Liquid density is treated as constant over the time step (the model's own assumption in dS/dt)
- Rigid cake: porosity is constant
- Drying rates from get_drying_rate are molar (k_y in mol/s/m^2, a_V in m^2/m^3), molar masses in g/mol
- Ideal liquid (activity coefficients = 1) and constant vapour pressures (stubbed) so the expected molar rates are known
- Supercritical (carrier gas) species does not evaporate

**Code under test.** Drying.material_balance, called after Drying.get_drying_rate; the check compares the saturation derivative to an independently reconstructed evaporation rate. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **wrong**, high confidence. The candidate checks \varepsilon\rho_L dS/dt alone against the mass loss. But the pore-liquid mass per bed volume is \varepsilon S\rho_L, whose derivative also contains \varepsilon S d\rho_L/dt. The stated constant-density assumption is not maintained across model states: unit_model recomputes the mixture density from composition. Thus this is not a valid total liquid-mass closure for the simulated state.

**Problems noted.**
- The stated equation omits the composition-dependent density term.
- The test reconstructs rates independently, but that cannot make the incomplete balance law physically correct.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (37.9); post: pass (1.99e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena (species/total mass balance); Mujumdar, Handbook of Industrial Drying

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 20
KIND = "balance_closure"
STATEMENT = ("Total liquid mass balance in the drying cake: the rate at which liquid mass held in the pores "
             "(porosity * saturation * liquid density) falls must equal the summed evaporation mass flux, "
             "where each species' molar drying rate is multiplied by its molar mass.")
EQUATION = r"\varepsilon\,\rho_L\,\frac{dS}{dt} = -\sum_{i\in\mathrm{vol}} r_i\,\frac{M_i}{1000}"
SYMBOLS = ("varepsilon: cake porosity [-]; rho_L: liquid mass density (mass basis, from mass fractions) [kg/m^3]; "
           "S: liquid saturation [-]; t: time [s]; r_i: molar drying rate of volatile species i per unit bed volume, "
           "r_i = k_y a_V max(y_i^eq - y_i, 0) [mol/m^3/s]; M_i: molar mass of species i [g/mol]; "
           "y_i^eq = gamma_i x_i^mol P_i^sat / P with gamma_i = 1 here [-]")
ASSUMPTIONS = [
    "Liquid density is treated as constant over the time step (the model's own assumption in dS/dt)",
    "Rigid cake: porosity is constant",
    "Drying rates from get_drying_rate are molar (k_y in mol/s/m^2, a_V in m^2/m^3), molar masses in g/mol",
    "Ideal liquid (activity coefficients = 1) and constant vapour pressures (stubbed) so the expected molar rates are known",
    "Supercritical (carrier gas) species does not evaporate",
]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena (species/total mass balance); Mujumdar, Handbook of Industrial Drying"
# Purely algebraic evaluation of the RHS (no solver); 1e-6 is far above round-off (~1e-14)
# and far below the ~factor-30 discrepancy produced by treating mol as kg.
TOLERANCE = 1e-6


def residual() -> float:
    import types
    import numpy as np
    from PharmaPy.Drying_Model import Drying

    mw = np.array([46.07, 18.015, 28.01])        # g/mol: ethanol-like, water-like, N2
    rho_pure = np.array([789.0, 997.0, 1.0])    # kg/m^3
    psat = np.array([7900.0, 3500.0, 1.0e9])    # Pa (carrier value irrelevant)
    n = 3

    liq = types.SimpleNamespace()
    liq.mw = mw
    liq.rho_liq = rho_pure
    liq.num_species = 3
    liq.name_species = ['A', 'B', 'N2']
    liq.AntoineEquation = lambda temp=None, **kw: np.tile(psat, (len(np.atleast_1d(temp)), 1))
    liq.getActivityCoeff = lambda mole_frac=None, **kw: np.ones_like(mole_frac)

    vap = types.SimpleNamespace()
    vap.mw = mw

    def frac_to_frac(mass_frac=None, **kw):
        m = np.asarray(mass_frac) / mw
        return (m.T / m.sum(axis=-1)).T
    vap.frac_to_frac = frac_to_frac

    obj = Drying.__new__(Drying)
    obj.Liquid_1 = liq
    obj.Vapor_1 = vap
    obj.k_y = 1e-3
    obj.a_V = 3000.0
    obj.porosity = 0.4
    obj.idx_volatiles = [0, 1]
    obj.idx_supercrit = np.array([2])
    obj.num_volatiles = 2
    obj.dz = np.full(n, 0.01 / n)

    x_liq = np.array([[0.3, 0.7], [0.5, 0.5], [0.8, 0.2]])
    satur = np.array([0.6, 0.5, 0.4])
    temp = np.full(n, 300.0)
    y_gas = np.tile(np.array([1e-4, 1e-4, 1 - 2e-4]), (n, 1))
    pres = np.full(n, 101325.0)
    rho_L = 1.0 / np.sum(x_liq / rho_pure[:2], axis=1)
    obj.rho_liq = rho_L

    dry = obj.get_drying_rate(x_liq.copy(), temp.copy(), y_gas.copy(), pres)
    inputs = {'mass_frac': np.array([0.0, 0.0, 1.0])}
    out = obj.material_balance(0.0, satur.copy(), temp.copy(), temp.copy(),
                               y_gas.copy(), x_liq.copy(), 0.1,
                               np.full(n, 1.2), dry, inputs)
    dsat = np.asarray(out[0], dtype=float)

    # Independent expected molar rates (Raoult, gamma = 1)
    xm = (x_liq / mw[:2]); xm = (xm.T / xm.sum(axis=1)).T
    ym = frac_to_frac(y_gas)[:, :2]
    r = obj.k_y * obj.a_V * np.maximum(xm * psat[:2] / pres[:, None] - ym, 0.0)  # mol/m^3/s
    mass_loss = (r * mw[:2] / 1000.0).sum(axis=1)                                # kg/m^3/s

    lhs = obj.porosity * rho_L * dsat
    res = np.abs(lhs + mass_loss) / np.maximum(np.abs(mass_loss), 1e-300)
    return float(np.max(res))

```
</details>


### i20_c2: For a pore-liquid species inventory with composition-dependent liquid density, its mass balance includes the density derivative. The candidate omits that term although the model recalculates density from composition.

**Statement.** Species liquid mass balance: for each volatile species, the rate of change of its pore-liquid mass (porosity * liquid density * saturation * mass fraction) must equal minus its molar drying rate times its molar mass.

$$
\varepsilon\,\rho_L\left(S\frac{dx_i}{dt} + x_i\frac{dS}{dt}\right) = -r_i\,\frac{M_i}{1000}\quad\forall i\in\mathrm{vol}
$$

**Symbols.** varepsilon: porosity [-]; rho_L: liquid mass density [kg/m^3]; S: saturation [-]; x_i: liquid mass fraction of volatile i [-]; r_i: molar drying rate of i per bed volume, r_i = k_y a_V max(y_i^eq - y_i, 0) [mol/m^3/s]; M_i: molar mass [g/mol]; y_i^eq = x_i^mol P_i^sat/P [-]

**Assumptions.**
- Liquid density constant over the time step; rigid cake (constant porosity)
- x_liq states are mass fractions; drying rates are molar; molar masses in g/mol
- Ideal liquid (gamma = 1) with stubbed constant vapour pressures
- No reaction or diffusion between nodes in the liquid phase

**Code under test.** Drying.material_balance, called after Drying.get_drying_rate; the check uses the returned saturation and liquid-composition derivatives. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **wrong**, high confidence. The derivative of species inventory per bed volume, \varepsilon S\rho_L x_i, contains a term in d\rho_L/dt. The candidate equation omits it. Its constant-density assumption is inconsistent with the model's recalculation of liquid density from composition, so the candidate does not state the full species mass balance for this model.

**Problems noted.**
- The equation omits \varepsilon Sx_i d\rho_L/dt.
- The test's independent evaporation-rate calculation does not address the missing density term.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (27.7); post: pass (2.38e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena (species continuity equation)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 20
KIND = "balance_closure"
STATEMENT = ("Species liquid mass balance: for each volatile species, the rate of change of its pore-liquid mass "
             "(porosity * liquid density * saturation * mass fraction) must equal minus its molar drying rate times its molar mass.")
EQUATION = r"\varepsilon\,\rho_L\left(S\frac{dx_i}{dt} + x_i\frac{dS}{dt}\right) = -r_i\,\frac{M_i}{1000}\quad\forall i\in\mathrm{vol}"
SYMBOLS = ("varepsilon: porosity [-]; rho_L: liquid mass density [kg/m^3]; S: saturation [-]; x_i: liquid mass fraction "
           "of volatile i [-]; r_i: molar drying rate of i per bed volume, r_i = k_y a_V max(y_i^eq - y_i, 0) [mol/m^3/s]; "
           "M_i: molar mass [g/mol]; y_i^eq = x_i^mol P_i^sat/P [-]")
ASSUMPTIONS = [
    "Liquid density constant over the time step; rigid cake (constant porosity)",
    "x_liq states are mass fractions; drying rates are molar; molar masses in g/mol",
    "Ideal liquid (gamma = 1) with stubbed constant vapour pressures",
    "No reaction or diffusion between nodes in the liquid phase",
]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena (species continuity equation)"
# Algebraic RHS check; round-off ~1e-14, unit-basis error gives O(10) residual.
TOLERANCE = 1e-6


def residual() -> float:
    import types
    import numpy as np
    from PharmaPy.Drying_Model import Drying

    mw = np.array([46.07, 18.015, 28.01])
    rho_pure = np.array([789.0, 997.0, 1.0])
    psat = np.array([7900.0, 3500.0, 1.0e9])
    n = 3

    liq = types.SimpleNamespace()
    liq.mw = mw
    liq.rho_liq = rho_pure
    liq.num_species = 3
    liq.name_species = ['A', 'B', 'N2']
    liq.AntoineEquation = lambda temp=None, **kw: np.tile(psat, (len(np.atleast_1d(temp)), 1))
    liq.getActivityCoeff = lambda mole_frac=None, **kw: np.ones_like(mole_frac)

    vap = types.SimpleNamespace()
    vap.mw = mw

    def frac_to_frac(mass_frac=None, **kw):
        m = np.asarray(mass_frac) / mw
        return (m.T / m.sum(axis=-1)).T
    vap.frac_to_frac = frac_to_frac

    obj = Drying.__new__(Drying)
    obj.Liquid_1 = liq
    obj.Vapor_1 = vap
    obj.k_y = 1e-3
    obj.a_V = 3000.0
    obj.porosity = 0.4
    obj.idx_volatiles = [0, 1]
    obj.idx_supercrit = np.array([2])
    obj.num_volatiles = 2
    obj.dz = np.full(n, 0.01 / n)

    x_liq = np.array([[0.3, 0.7], [0.5, 0.5], [0.8, 0.2]])
    satur = np.array([0.6, 0.5, 0.4])
    temp = np.full(n, 300.0)
    y_gas = np.tile(np.array([1e-4, 1e-4, 1 - 2e-4]), (n, 1))
    pres = np.full(n, 101325.0)
    rho_L = 1.0 / np.sum(x_liq / rho_pure[:2], axis=1)
    obj.rho_liq = rho_L

    dry = obj.get_drying_rate(x_liq.copy(), temp.copy(), y_gas.copy(), pres)
    inputs = {'mass_frac': np.array([0.0, 0.0, 1.0])}
    out = obj.material_balance(0.0, satur.copy(), temp.copy(), temp.copy(),
                               y_gas.copy(), x_liq.copy(), 0.1,
                               np.full(n, 1.2), dry, inputs)
    dsat = np.asarray(out[0], dtype=float)
    dx = np.asarray(out[2], dtype=float).reshape(n, 2)

    xm = (x_liq / mw[:2]); xm = (xm.T / xm.sum(axis=1)).T
    ym = frac_to_frac(y_gas)[:, :2]
    r = obj.k_y * obj.a_V * np.maximum(xm * psat[:2] / pres[:, None] - ym, 0.0)
    mass_rate = r * mw[:2] / 1000.0   # kg/m^3/s per species

    lhs = obj.porosity * rho_L[:, None] * (satur[:, None] * dx + x_liq * dsat[:, None])
    scale = np.maximum(mass_rate.sum(axis=1, keepdims=True), 1e-300)
    res = np.abs(lhs + mass_rate) / scale
    return float(np.max(res))

```
</details>


### i20_c3: With an ideal liquid, equal volatile vapor pressures, and zero volatile vapor in the gas, each molar evaporation rate is proportional to liquid mole fraction. Converting those rates to mass gives removal proportional to liquid mass fraction, so liquid mass fractions remain constant during evaporation.

**Statement.** If both volatiles form an ideal liquid with equal vapour pressures and the gas holds no vapour, the evaporating vapour has the same composition as the liquid, so the liquid mass fractions must not change even when the molar masses differ.

$$
P_1^{sat}=P_2^{sat},\ \gamma_i=1,\ y_i=0\ \Rightarrow\ r_i \propto x_i^{mol}\ \Rightarrow\ \frac{dx_i}{dt}=0
$$

**Symbols.** P_i^sat: vapour pressure of volatile i [Pa]; gamma_i: activity coefficient [-]; y_i: gas-phase mole fraction of volatile i [-]; r_i: molar drying rate [mol/m^3/s]; x_i^mol: liquid mole fraction [-]; x_i: liquid mass fraction [-]; t: time [s]

**Assumptions.**
- Raoult's law with gamma = 1 and identical constant vapour pressures (stubbed), so y_i^eq is proportional to x_i^mol
- Gas phase is pure carrier (no volatile in it), so every r_i > 0 and r_i is proportional to x_i^mol
- Liquid density constant over the time step; rigid cake
- Molar masses of the two volatiles differ (46.07 vs 18.015 g/mol), so a mol-vs-kg mix-up shows up as a composition change

**Code under test.** Drying.get_drying_rate and Drying.material_balance; the check evaluates liquid-composition derivatives for the stated equal-vapor-pressure, volatile-free-gas condition. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. Under these conditions, r_i is proportional to liquid mole fraction. Since mass fraction is proportional to mole fraction times molar mass, the mass removal rates are proportional to the liquid mass fractions. Removing each component in that proportion preserves the liquid mass composition. The check exercises the edited liquid balance and uses a metamorphic physical condition rather than reproducing its balance formula.

**Problems noted.**
- The check only measures composition drift; a shared scalar error in all converted drying rates could leave dx/dt at zero while making the saturation balance wrong.
- Its near-zero tolerance relies on evaluating the instantaneous algebraic derivative, not on integrating the model over time.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (8.45); post: pass (2.15e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (Raoult's law; azeotrope-like constant-composition evaporation)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 20
KIND = "metamorphic"
STATEMENT = ("If both volatiles form an ideal liquid with equal vapour pressures and the gas holds no vapour, the evaporating "
             "vapour has the same composition as the liquid, so the liquid mass fractions must not change even when the molar masses differ.")
EQUATION = r"P_1^{sat}=P_2^{sat},\ \gamma_i=1,\ y_i=0\ \Rightarrow\ r_i \propto x_i^{mol}\ \Rightarrow\ \frac{dx_i}{dt}=0"
SYMBOLS = ("P_i^sat: vapour pressure of volatile i [Pa]; gamma_i: activity coefficient [-]; y_i: gas-phase mole fraction of "
           "volatile i [-]; r_i: molar drying rate [mol/m^3/s]; x_i^mol: liquid mole fraction [-]; x_i: liquid mass fraction [-]; t: time [s]")
ASSUMPTIONS = [
    "Raoult's law with gamma = 1 and identical constant vapour pressures (stubbed), so y_i^eq is proportional to x_i^mol",
    "Gas phase is pure carrier (no volatile in it), so every r_i > 0 and r_i is proportional to x_i^mol",
    "Liquid density constant over the time step; rigid cake",
    "Molar masses of the two volatiles differ (46.07 vs 18.015 g/mol), so a mol-vs-kg mix-up shows up as a composition change",
]
REFERENCE = "Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (Raoult's law; azeotrope-like constant-composition evaporation)"
# Exact cancellation in correct code (round-off ~1e-15 relative); mixing up the basis gives an O(0.1-1) relative composition drift.
TOLERANCE = 1e-6


def residual() -> float:
    import types
    import numpy as np
    from PharmaPy.Drying_Model import Drying

    mw = np.array([46.07, 18.015, 28.01])
    rho_pure = np.array([789.0, 997.0, 1.0])
    psat = np.array([5000.0, 5000.0, 1.0e9])
    n = 3

    liq = types.SimpleNamespace()
    liq.mw = mw
    liq.rho_liq = rho_pure
    liq.num_species = 3
    liq.name_species = ['A', 'B', 'N2']
    liq.AntoineEquation = lambda temp=None, **kw: np.tile(psat, (len(np.atleast_1d(temp)), 1))
    liq.getActivityCoeff = lambda mole_frac=None, **kw: np.ones_like(mole_frac)

    vap = types.SimpleNamespace()
    vap.mw = mw

    def frac_to_frac(mass_frac=None, **kw):
        m = np.asarray(mass_frac) / mw
        return (m.T / m.sum(axis=-1)).T
    vap.frac_to_frac = frac_to_frac

    obj = Drying.__new__(Drying)
    obj.Liquid_1 = liq
    obj.Vapor_1 = vap
    obj.k_y = 1e-3
    obj.a_V = 3000.0
    obj.porosity = 0.4
    obj.idx_volatiles = [0, 1]
    obj.idx_supercrit = np.array([2])
    obj.num_volatiles = 2
    obj.dz = np.full(n, 0.01 / n)

    x_liq = np.array([[0.3, 0.7], [0.5, 0.5], [0.8, 0.2]])
    satur = np.array([0.6, 0.5, 0.4])
    temp = np.full(n, 300.0)
    y_gas = np.tile(np.array([0.0, 0.0, 1.0]), (n, 1))
    pres = np.full(n, 101325.0)
    rho_L = 1.0 / np.sum(x_liq / rho_pure[:2], axis=1)
    obj.rho_liq = rho_L

    dry = obj.get_drying_rate(x_liq.copy(), temp.copy(), y_gas.copy(), pres)
    inputs = {'mass_frac': np.array([0.0, 0.0, 1.0])}
    out = obj.material_balance(0.0, satur.copy(), temp.copy(), temp.copy(),
                               y_gas.copy(), x_liq.copy(), 0.1,
                               np.full(n, 1.2), dry, inputs)
    dx = np.asarray(out[2], dtype=float).reshape(n, 2)

    # Typical rate of change of a mass fraction: (total evaporation mass flux)/(pore liquid mass)
    xm = (x_liq / mw[:2]); xm = (xm.T / xm.sum(axis=1)).T
    r = obj.k_y * obj.a_V * xm * psat[:2] / pres[:, None]
    mass_loss = (r * mw[:2] / 1000.0).sum(axis=1)
    scale = mass_loss / (obj.porosity * rho_L * satur)

    res = np.max(np.abs(dx), axis=1) / np.maximum(scale, 1e-300)
    return float(np.max(res))

```
</details>


## #21: Critical: [Drying] Gas species balance adds molar source terms to mass-fraction states

Category: basis · touched: `PharmaPy/Drying_Model.py` · pre `0f89b71999` → post `c7a38a412d`


### i21_c1: For zero initial vapor fractions and no convection, interphase transfer changes each gas species and liquid species at rates proportional to the same mass transfer rate; their species ratios therefore match, independent of molar mass.

**Statement.** Drying moves volatile mass from the liquid to the gas inside a node, so with no convection the gas-phase uptake of each volatile species must be split between species in the same ratio as the liquid-phase mass loss, whatever the molar masses.

$$
\frac{\varepsilon(1-S)\rho_g\,\partial_t y_i}{\varepsilon(1-S)\rho_g\,\partial_t y_j}\Big|_{y_i=y_j=0} = \frac{-\varepsilon\rho_L\,(S\,\partial_t x_i + x_i\,\partial_t S)}{-\varepsilon\rho_L\,(S\,\partial_t x_j + x_j\,\partial_t S)} = \frac{\dot m_i}{\dot m_j}
$$

**Symbols.** y_i: gas mass fraction of volatile i [-]; x_i: liquid mass fraction of volatile i [-]; S: liquid saturation [-]; varepsilon: cake porosity [-]; rho_g: gas density [kg/m^3]; rho_L: liquid density [kg/m^3]; \dot m_i: interphase mass transfer rate of species i per bed volume [kg/m^3/s]; partial_t: time derivative [1/s]

**Assumptions.**
- No convection: gas velocity is zero and the gas composition is uniform and equal to the inlet
- Volatile gas mass fractions are zero, so the dilution terms in the gas balance that multiply y_i drop out
- Liquid density is held constant over the instant (the same assumption the saturation equation uses)
- Any factor shared by all species in the gas balance (epsilon, S, rho_g) cancels in the ratio
- Limiter factor eta = 1 (default eta_fun); the energy balance is replaced by a stub because it does not affect material derivatives
- Phase objects are minimal stubs: constant vapour pressures, unit activity coefficients, mass-to-mole conversion done exactly

**Code under test.** Calls Drying.unit_model, which obtains molar rates from get_drying_rate, converts them to mass rates in the proposed patch, then passes them through material_balance. It compares gas derivative ratios with liquid mass-loss ratios reconstructed from the returned derivatives. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. With zero volatile gas fractions, both the gas uptake and liquid loss are driven by the same component mass rates. The common gas storage factors and liquid density/porosity factors cancel in species ratios. The test computes those ratios from returned derivatives and uses different-molar-mass species, so a molar-to-mass basis error would be exposed.

**Problems noted.**
- It checks only the ratio, so it would not detect a common multiplicative error in all component rates.
- The assertion is undefined if either selected component rate is zero; the chosen inputs give positive rates for the compared species.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1.56); post: pass (2.22e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena (species continuity equations, mass basis)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 21
KIND = "balance_closure"
STATEMENT = ("Drying moves volatile mass from the liquid to the gas inside a node, so with no "
             "convection the gas-phase uptake of each volatile species must be split between "
             "species in the same ratio as the liquid-phase mass loss, whatever the molar masses.")
EQUATION = r"\frac{\varepsilon(1-S)\rho_g\,\partial_t y_i}{\varepsilon(1-S)\rho_g\,\partial_t y_j}\Big|_{y_i=y_j=0} = \frac{-\varepsilon\rho_L\,(S\,\partial_t x_i + x_i\,\partial_t S)}{-\varepsilon\rho_L\,(S\,\partial_t x_j + x_j\,\partial_t S)} = \frac{\dot m_i}{\dot m_j}"
SYMBOLS = ("y_i: gas mass fraction of volatile i [-]; x_i: liquid mass fraction of volatile i [-]; "
           "S: liquid saturation [-]; varepsilon: cake porosity [-]; rho_g: gas density [kg/m^3]; "
           "rho_L: liquid density [kg/m^3]; \\dot m_i: interphase mass transfer rate of species i "
           "per bed volume [kg/m^3/s]; partial_t: time derivative [1/s]")
ASSUMPTIONS = [
    "No convection: gas velocity is zero and the gas composition is uniform and equal to the inlet",
    "Volatile gas mass fractions are zero, so the dilution terms in the gas balance that multiply y_i drop out",
    "Liquid density is held constant over the instant (the same assumption the saturation equation uses)",
    "Any factor shared by all species in the gas balance (epsilon, S, rho_g) cancels in the ratio",
    "Limiter factor eta = 1 (default eta_fun); the energy balance is replaced by a stub because it does not affect material derivatives",
    "Phase objects are minimal stubs: constant vapour pressures, unit activity coefficients, mass-to-mole conversion done exactly",
]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena (species continuity equations, mass basis)"
TOLERANCE = 1e-6  # purely algebraic evaluation of one RHS call; any basis slip gives an O(M_i/M_j - 1) ~ 1.5 error


def residual() -> float:
    import numpy as np
    from types import SimpleNamespace
    from PharmaPy.Drying_Model import Drying

    n = 3
    mw = np.array([18.015, 32.04, 46.07, 28.014])        # g/mol: water, methanol, ethanol, N2
    rho_pure = np.array([997.0, 792.0, 789.0, 800.0])    # kg/m^3
    psat = np.array([3200.0, 13000.0, 7900.0, 0.0])      # Pa

    def frac_to_frac(mass_frac):
        m = np.asarray(mass_frac, dtype=float) / mw
        return m / m.sum(axis=-1, keepdims=True)

    dryer = Drying(number_nodes=n, supercrit_names=['nitrogen'])
    dryer.Liquid_1 = SimpleNamespace(
        num_species=4, mw=mw, rho_liq=rho_pure,
        AntoineEquation=lambda temp: np.tile(psat, (np.size(temp), 1)),
        getActivityCoeff=lambda mole_frac: np.ones_like(mole_frac))
    dryer.Vapor_1 = SimpleNamespace(
        mw=mw, frac_to_frac=frac_to_frac,
        getViscosity=lambda temp, mass_frac: 1.8e-5 * np.ones_like(temp))
    dryer.idx_volatiles = [0, 1, 2]
    dryer.idx_supercrit = np.array([3])
    dryer.num_volatiles = 3
    dryer.s_inf = 0.1
    dryer.dPg_dz = 0.0
    dryer.CakePhase = SimpleNamespace(alpha=1e10)
    dryer.rho_sol = 1500.0
    dryer.porosity = 0.4
    dryer.pres_gas = np.full(n, 101325.0)
    dryer.a_V = 500.0
    dryer.dz = np.full(n, 0.01 / n)
    y_in = np.array([0.0, 0.0, 0.0, 1.0])
    dryer.get_inputs = lambda time: {'Inlet': {'mass_frac': y_in, 'temp': 330.0}}
    dryer.energy_balance = lambda *a, **k: [np.zeros(n), np.zeros(n)]

    S = np.array([0.3, 0.5, 0.7])
    y = np.tile(y_in, (n, 1))
    x = np.array([[0.3, 0.0, 0.7], [0.5, 0.0, 0.5], [0.8, 0.0, 0.2]])
    states = np.column_stack((S, y, x, np.full(n, 330.0), np.full(n, 300.0)))

    d = np.asarray(dryer.unit_model(0.0, states.ravel().copy())).reshape(n, -1)
    dS = d[:, 0]
    dy = d[:, 1:5]
    dx = d[:, 5:8]

    rho_L = 1.0 / np.sum(x / rho_pure[:3], axis=1)
    eps_p = 0.4
    L = -eps_p * rho_L[:, None] * (S[:, None] * dx + x * dS[:, None])  # kg/m^3/s

    res = 0.0
    for k in range(n):
        gas_ratio = dy[k, 0] / dy[k, 2]
        liq_ratio = L[k, 0] / L[k, 2]
        res = max(res, abs(gas_ratio / liq_ratio - 1.0))
    return float(res)

```
</details>


### i21_c2: Under the stated ideal-activity and zero-vapor-fraction conditions, the molar linear-driving-force flux converts to mass flux by multiplying by molar mass; the liquid mass loss and gas uptake must reflect that same component mass flux.

**Statement.** The molar linear-driving-force drying flux N_i = k_y a_V (y_i^* - y_i) must enter both the liquid and gas mass-fraction balances as the mass flux N_i M_i, so the liquid mass loss equals N_i M_i and the gas-phase uptake ratio between species equals N_i M_i / (N_j M_j).

$$
-\varepsilon\rho_L\,(S\,\partial_t x_i + x_i\,\partial_t S) = N_i M_i,\qquad \frac{\partial_t y_i}{\partial_t y_j}\Big|_{y_i=y_j=0} = \frac{N_i M_i}{N_j M_j},\qquad N_i = k_y a_V\left(\frac{\gamma_i \tilde x_i p_i^{sat}}{P} - \tilde y_i\right)
$$

**Symbols.** N_i: molar drying rate [mol/m^3/s]; M_i: molar mass [kg/mol]; k_y: gas-side mass transfer coefficient [mol/m^2/s]; a_V: specific interfacial area [m^2/m^3]; gamma_i: activity coefficient [-]; tilde x_i, tilde y_i: liquid/gas mole fractions [-]; p_i^sat: vapour pressure [Pa]; P: gas pressure [Pa]; x_i, y_i: liquid/gas mass fractions [-]; S: saturation [-]; varepsilon: porosity [-]; rho_L: liquid density [kg/m^3]

**Assumptions.**
- Modified Raoult's law at the interface, with gamma = 1 here
- Linear driving force in gas mole fraction with k_y in mol/m^2/s (the model's documented units)
- Ideal-mixing liquid density rho_L = 1/sum(x_i/rho_i), held constant over the instant
- No convection; volatile gas mass fractions are zero, so gas dilution terms vanish and the shared gas-side factors cancel in the ratio
- Limiter factor eta = 1; the energy balance is stubbed because it does not affect the material derivatives

**Code under test.** Calls Drying.unit_model and checks liquid mass loss against independently calculated molar-rate-times-molar-mass values, then checks the gas derivative ratio against the independently calculated mass-rate ratio. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The independent expected rate uses liquid mole fractions, saturation pressures, pressure, the configured transfer coefficient and area, then converts molar rate to mass rate. Under the stated assumptions this matches the mass-basis balance in the patch and tests both the absolute liquid conversion and relative gas uptake.

**Problems noted.**
- The exact liquid-rate comparison relies on the test's ideal-mixture density and the same node state used by the model; that is appropriate for these stubs but does not establish behavior for nonideal density models.
- Only two volatile species are included in the assertions, so a species-specific error in the omitted volatile could escape.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1.56); post: pass (2.65e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Seader, Henley & Roper, Separation Process Principles (interphase mass transfer, k_y driving force)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 21
KIND = "dimensional"
STATEMENT = ("The molar linear-driving-force drying flux N_i = k_y a_V (y_i^* - y_i) must enter both the "
             "liquid and gas mass-fraction balances as the mass flux N_i M_i, so the liquid mass loss equals "
             "N_i M_i and the gas-phase uptake ratio between species equals N_i M_i / (N_j M_j).")
EQUATION = r"-\varepsilon\rho_L\,(S\,\partial_t x_i + x_i\,\partial_t S) = N_i M_i,\qquad \frac{\partial_t y_i}{\partial_t y_j}\Big|_{y_i=y_j=0} = \frac{N_i M_i}{N_j M_j},\qquad N_i = k_y a_V\left(\frac{\gamma_i \tilde x_i p_i^{sat}}{P} - \tilde y_i\right)"
SYMBOLS = ("N_i: molar drying rate [mol/m^3/s]; M_i: molar mass [kg/mol]; k_y: gas-side mass transfer "
           "coefficient [mol/m^2/s]; a_V: specific interfacial area [m^2/m^3]; gamma_i: activity coefficient [-]; "
           "tilde x_i, tilde y_i: liquid/gas mole fractions [-]; p_i^sat: vapour pressure [Pa]; P: gas pressure [Pa]; "
           "x_i, y_i: liquid/gas mass fractions [-]; S: saturation [-]; varepsilon: porosity [-]; rho_L: liquid density [kg/m^3]")
ASSUMPTIONS = [
    "Modified Raoult's law at the interface, with gamma = 1 here",
    "Linear driving force in gas mole fraction with k_y in mol/m^2/s (the model's documented units)",
    "Ideal-mixing liquid density rho_L = 1/sum(x_i/rho_i), held constant over the instant",
    "No convection; volatile gas mass fractions are zero, so gas dilution terms vanish and the shared gas-side factors cancel in the ratio",
    "Limiter factor eta = 1; the energy balance is stubbed because it does not affect the material derivatives",
]
REFERENCE = "Seader, Henley & Roper, Separation Process Principles (interphase mass transfer, k_y driving force)"
TOLERANCE = 1e-6  # algebraic single RHS evaluation; a molar/mass basis error gives a relative error of order M_i/M_j - 1 or 1 - 1/1000


def residual() -> float:
    import numpy as np
    from types import SimpleNamespace
    from PharmaPy.Drying_Model import Drying

    n = 3
    mw = np.array([18.015, 32.04, 46.07, 28.014])        # g/mol
    rho_pure = np.array([997.0, 792.0, 789.0, 800.0])    # kg/m^3
    psat = np.array([3200.0, 13000.0, 7900.0, 0.0])      # Pa
    P = 101325.0
    k_y = 1e-3
    a_V = 500.0
    eps_p = 0.4

    def frac_to_frac(mass_frac):
        m = np.asarray(mass_frac, dtype=float) / mw
        return m / m.sum(axis=-1, keepdims=True)

    dryer = Drying(number_nodes=n, supercrit_names=['nitrogen'])
    dryer.Liquid_1 = SimpleNamespace(
        num_species=4, mw=mw, rho_liq=rho_pure,
        AntoineEquation=lambda temp: np.tile(psat, (np.size(temp), 1)),
        getActivityCoeff=lambda mole_frac: np.ones_like(mole_frac))
    dryer.Vapor_1 = SimpleNamespace(
        mw=mw, frac_to_frac=frac_to_frac,
        getViscosity=lambda temp, mass_frac: 1.8e-5 * np.ones_like(temp))
    dryer.idx_volatiles = [0, 1, 2]
    dryer.idx_supercrit = np.array([3])
    dryer.num_volatiles = 3
    dryer.k_y = k_y
    dryer.s_inf = 0.1
    dryer.dPg_dz = 0.0
    dryer.CakePhase = SimpleNamespace(alpha=1e10)
    dryer.rho_sol = 1500.0
    dryer.porosity = eps_p
    dryer.pres_gas = np.full(n, P)
    dryer.a_V = a_V
    dryer.dz = np.full(n, 0.01 / n)
    y_in = np.array([0.0, 0.0, 0.0, 1.0])
    dryer.get_inputs = lambda time: {'Inlet': {'mass_frac': y_in, 'temp': 330.0}}
    dryer.energy_balance = lambda *a, **k: [np.zeros(n), np.zeros(n)]

    S = np.array([0.3, 0.5, 0.7])
    y = np.tile(y_in, (n, 1))
    x = np.array([[0.3, 0.0, 0.7], [0.5, 0.0, 0.5], [0.8, 0.0, 0.2]])
    states = np.column_stack((S, y, x, np.full(n, 330.0), np.full(n, 300.0)))

    d = np.asarray(dryer.unit_model(0.0, states.ravel().copy())).reshape(n, -1)
    dS = d[:, 0]
    dy = d[:, 1:5]
    dx = d[:, 5:8]

    # Independent physics
    mw_v = mw[:3]
    xm = (x / mw_v) / np.sum(x / mw_v, axis=1, keepdims=True)   # liquid mole fractions
    N = k_y * a_V * (xm * psat[:3] / P - 0.0)                    # mol/m^3/s
    mdot = N * mw_v / 1000.0                                     # kg/m^3/s
    rho_L = 1.0 / np.sum(x / rho_pure[:3], axis=1)
    L = -eps_p * rho_L[:, None] * (S[:, None] * dx + x * dS[:, None])

    res = 0.0
    for k in range(n):
        for i in (0, 2):
            res = max(res, abs(L[k, i] - mdot[k, i]) / max(abs(mdot[k, i]), 1e-300))
        ratio_exp = mdot[k, 0] / mdot[k, 2]
        ratio_gas = dy[k, 0] / dy[k, 2]
        res = max(res, abs(ratio_gas - ratio_exp) / abs(ratio_exp))
    return float(res)

```
</details>


### i21_c3: When material_balance receives component drying rates on a mass basis, zero gas composition and zero velocity make gas uptake ratios match the corresponding liquid mass-loss ratios.

**Statement.** In material_balance, the liquid and gas balances must read the given drying-rate array in the same basis, so the gas-phase uptake of the volatile species is split in the same ratio as their liquid-phase mass loss, whatever the molar masses.

$$
\frac{\partial_t y_i}{\partial_t y_j}\Big|_{y_i=y_j=0,\,u=0} = \frac{S\,\partial_t x_i + x_i\,\partial_t S}{S\,\partial_t x_j + x_j\,\partial_t S}
$$

**Symbols.** y_i: gas mass fraction of volatile i [-]; x_i: liquid mass fraction of volatile i [-]; S: liquid saturation [-]; u: superficial gas velocity [m/s]; partial_t: time derivative [1/s]

**Assumptions.**
- Interphase transfer only moves mass between the liquid and gas in the same node (species mass conservation)
- Gas velocity is zero; volatile gas mass fractions are zero and uniform, equal to the inlet
- Liquid density and porosity are the same for all species, so they cancel in the liquid-side ratio
- epsilon(1-S) and rho_g are the same for all species, so they cancel in the gas-side ratio
- Volatile species have different molar masses (18 vs 46 g/mol), so a molar/mass mismatch is detectable

**Code under test.** Calls Drying.material_balance directly with mass-basis component rates, then compares gas derivative ratios to liquid mass-loss ratios reconstructed from saturation and liquid composition derivatives. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. For the patched balance, both phase equations consume the same mass-rate components. The shared gas storage denominator cancels in the gas ratio, while the shared liquid density and porosity factors cancel in the liquid ratio. The selected rates and molar masses make a leftover molar-to-mass conversion detectable.

**Problems noted.**
- The direct material_balance call bypasses unit_model and therefore does not test the proposed conversion of get_drying_rate output from molar to mass basis.
- The test's chosen dry_rate values are mass rates by contract; interpreting them as molar rates would invalidate the asserted law for the pre-patch balance.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1.56); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena (species continuity equations, mass basis)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 21
KIND = "balance_closure"
STATEMENT = ("In material_balance, the liquid and gas balances must read the given drying-rate array in the "
             "same basis, so the gas-phase uptake of the volatile species is split in the same ratio as their "
             "liquid-phase mass loss, whatever the molar masses.")
EQUATION = r"\frac{\partial_t y_i}{\partial_t y_j}\Big|_{y_i=y_j=0,\,u=0} = \frac{S\,\partial_t x_i + x_i\,\partial_t S}{S\,\partial_t x_j + x_j\,\partial_t S}"
SYMBOLS = ("y_i: gas mass fraction of volatile i [-]; x_i: liquid mass fraction of volatile i [-]; "
           "S: liquid saturation [-]; u: superficial gas velocity [m/s]; partial_t: time derivative [1/s]")
ASSUMPTIONS = [
    "Interphase transfer only moves mass between the liquid and gas in the same node (species mass conservation)",
    "Gas velocity is zero; volatile gas mass fractions are zero and uniform, equal to the inlet",
    "Liquid density and porosity are the same for all species, so they cancel in the liquid-side ratio",
    "epsilon(1-S) and rho_g are the same for all species, so they cancel in the gas-side ratio",
    "Volatile species have different molar masses (18 vs 46 g/mol), so a molar/mass mismatch is detectable",
]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena (species continuity equations, mass basis)"
TOLERANCE = 1e-6  # direct algebraic evaluation; a basis mismatch gives |46/18 - 1| ~ 1.6


def residual() -> float:
    import numpy as np
    from types import SimpleNamespace
    from PharmaPy.Drying_Model import Drying

    dryer = Drying(number_nodes=2, supercrit_names=["nitrogen"])
    dryer.idx_volatiles = np.array([0, 2])
    dryer.porosity = 0.4
    dryer.rho_liq = np.array([800.0, 900.0])
    dryer.dz = np.ones(2)
    dryer.Liquid_1 = SimpleNamespace(mw=np.array([18.0, 28.0, 46.0]))

    S = np.array([0.6, 0.8])
    y_gas = np.array([[0.0, 1.0, 0.0], [0.0, 1.0, 0.0]])
    x_liq = np.array([[0.25, 0.75], [0.40, 0.60]])
    dry_rate = np.array([[2.0, 0.0, 4.0], [3.0, 0.0, 5.0]])
    inputs = {"mass_frac": np.array([0.0, 1.0, 0.0])}

    dsat, dy, dx = dryer.material_balance(
        time=0.0, satur=S.copy(), temp_gas=np.array([300.0, 305.0]),
        temp_sol=np.array([299.0, 304.0]), y_gas=y_gas.copy(), x_liq=x_liq.copy(),
        u_gas=np.zeros(2), dens_gas=np.array([1.2, 1.1]), dry_rate=dry_rate.copy(),
        inputs=inputs)
    dsat = np.asarray(dsat)
    dy = np.asarray(dy)
    dx = np.asarray(dx)

    # Liquid mass loss per species (common factor eps*rho_L dropped)
    L = -(S[:, None] * dx + x_liq * dsat[:, None])

    res = 0.0
    for k in range(2):
        gas_ratio = dy[k, 0] / dy[k, 2]
        liq_ratio = L[k, 0] / L[k, 1]
        res = max(res, abs(gas_ratio / liq_ratio - 1.0))
    return float(res)

```
</details>


## #22: High: [Kinetics/Reactors] Heat of reaction uses unnormalized stoichiometry with normalized rates

Category: energy_balance · touched: `PharmaPy/Kinetics.py`, `PharmaPy/Reactors.py` · pre `032f8d4f27` → post `dac0a0bda3`


### i22_c1: A batch reaction heat source is the negative sum of raw-basis reaction enthalpies times the corresponding raw-basis extent rates, multiplied by liquid volume.

**Statement.** In a batch reactor the reaction heat source in the energy balance must equal minus the sum over reactions of the heat of reaction (per mole of reaction as written) times the extent rate of that reaction implied by the reactor's own material balance, times the liquid volume.

$$
\dot Q_{rxn} = -V\,\sum_i \Delta H_{r,i}\,\dot\xi_i,\qquad \frac{dC_j}{dt}\Big|_{rxn} = \sum_i \nu_{ij}\,\dot\xi_i
$$

**Symbols.** \dot Q_{rxn}: reaction heat source term in the batch energy balance [W]; V: liquid volume [m^3] (converted to L, factor 1000); \Delta H_{r,i}: heat of reaction i per mole of reaction as written with the raw stoichiometric row \nu_{i\cdot} [J/mol]; \dot\xi_i: extent rate per unit volume of reaction i as written [mol/L/s]; \nu_{ij}: raw stoichiometric coefficient of species j in reaction i [-]; dC_j/dt: species rate from the reactor material balance [mol/L/s].

**Assumptions.**
- Well-mixed constant-volume batch liquid; reaction heat is the only source examined.
- Temperature equals tref_hrxn, so Delta H_r(T) = delta_hrxn exactly (stand-in phase returns the reference value).
- delta_hrxn is specified per mole of reaction as written with the raw stoich_matrix rows (documented basis).
- Stoichiometric rows are linearly independent, so the extent rates are uniquely recovered from species rates.
- Heat-transfer term is zero (temp_ht = temp, u_ht = 0) and is not part of column 0 of the heat profile.

**Code under test.** BatchReactor.material_balances and BatchReactor.energy_balances; the candidate infers raw-basis extents by solving against the raw stoichiometric matrix, then compares the independently calculated heat source with the energy-balance profile. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The material balance maps per-reaction kinetic rates through normalized stoichiometry. Solving the resulting species rates against the raw stoichiometric matrix recovers raw-basis extent rates. The heat source must use those extents with raw-basis enthalpies. This checks the energy calculation against an independently derived physical balance and can detect a missing stoichiometric normalization factor.

**Problems noted.**
- The extent recovery requires full row rank for the raw stoichiometric matrix; the chosen fixture satisfies that condition.
- The test relies on a fake liquid phase that returns the reference enthalpy unchanged, so it checks the reaction-heat basis rather than temperature-dependent thermochemistry.
- The relative residual is unsuitable if the expected heat is nearly zero, though the chosen fixture is constructed to give a nonzero source.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.977); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Fogler, Elements of Chemical Reaction Engineering, energy balance for batch reactors with multiple reactions

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 22
KIND = "balance_closure"
STATEMENT = ("In a batch reactor the reaction heat source in the energy balance must equal "
             "minus the sum over reactions of the heat of reaction (per mole of reaction as "
             "written) times the extent rate of that reaction implied by the reactor's own "
             "material balance, times the liquid volume.")
EQUATION = r"\dot Q_{rxn} = -V\,\sum_i \Delta H_{r,i}\,\dot\xi_i,\qquad \frac{dC_j}{dt}\Big|_{rxn} = \sum_i \nu_{ij}\,\dot\xi_i"
SYMBOLS = ("\\dot Q_{rxn}: reaction heat source term in the batch energy balance [W]; "
           "V: liquid volume [m^3] (converted to L, factor 1000); "
           "\\Delta H_{r,i}: heat of reaction i per mole of reaction as written with the raw "
           "stoichiometric row \\nu_{i\\cdot} [J/mol]; "
           "\\dot\\xi_i: extent rate per unit volume of reaction i as written [mol/L/s]; "
           "\\nu_{ij}: raw stoichiometric coefficient of species j in reaction i [-]; "
           "dC_j/dt: species rate from the reactor material balance [mol/L/s].")
ASSUMPTIONS = [
    "Well-mixed constant-volume batch liquid; reaction heat is the only source examined.",
    "Temperature equals tref_hrxn, so Delta H_r(T) = delta_hrxn exactly (stand-in phase returns the reference value).",
    "delta_hrxn is specified per mole of reaction as written with the raw stoich_matrix rows (documented basis).",
    "Stoichiometric rows are linearly independent, so the extent rates are uniquely recovered from species rates.",
    "Heat-transfer term is zero (temp_ht = temp, u_ht = 0) and is not part of column 0 of the heat profile.",
]
REFERENCE = "Fogler, Elements of Chemical Reaction Engineering, energy balance for batch reactors with multiple reactions"
# Pure algebra on O(1) numbers; only floating-point round-off and the eps added to
# kinetic parameters enter, so 1e-8 cleanly separates noise from factor-of-2/3 errors.
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.Kinetics import RxnKinetics
    from PharmaPy.Reactors import BatchReactor

    path = "tests/integration/data/pfr_test_pure_comp.json"
    stoich = np.array([[-2.0, 1.0, 0.0],     # 2A -> B
                       [0.0, -3.0, 1.0]])    # 3B -> C
    dh = np.array([-5.0e4, 2.0e4])           # J/mol of reaction as written
    tref = 298.15

    kin = RxnKinetics(path=path, k_params=[0.7, 0.3], ea_params=[0.0, 0.0],
                      stoich_matrix=stoich, partic_species=["A", "B", "C"],
                      delta_hrxn=dh, tref_hrxn=tref)

    class _Liq:
        def __init__(self):
            self.mole_conc = np.array([1.0, 1.0, 1.0, 1.0])
            self.cp = np.array([150.0, 200.0, 250.0, 80.0])

        def getCpPure(self, temp):
            return None, self.cp.copy()

        def getHeatOfRxn(self, stoich_m, temp, mask, dh_ref, tref_hrxn):
            return np.array(dh_ref, dtype=float).copy()

    r = BatchReactor(isothermal=False)
    r._Kinetics = kin
    r.Liquid_1 = _Liq()
    r.mask_species = np.array([True, True, True, False])
    r.conc_inert = np.array([5.0])
    r.diam = 1.0
    r.area_base = 1.0
    r.u_ht = 0.0

    conc = np.array([0.8, 0.5, 0.2])  # mol/L
    vol = 2.0e-3                       # m^3
    temp = tref

    dcdt = np.asarray(r.material_balances(0.0, conc, vol, temp, temp, {}),
                      dtype=float).ravel()
    S = np.asarray(kin.stoich_matrix, dtype=float)
    xi, *_ = np.linalg.lstsq(S.T, dcdt, rcond=None)

    q_expected = -np.dot(dh, xi) * vol * 1000.0  # W

    hp = np.asarray(r.energy_balances(0.0, conc, vol, temp, temp, {},
                                      heat_prof=True), dtype=float)
    q_code = float(hp[0, 0])

    return abs(q_code - q_expected) / max(abs(q_expected), 1e-30)

```
</details>


### i22_c2: Scaling a raw stoichiometric reaction and its enthalpy by the same positive factor preserves species rates and reaction heat when the normalized-basis rate law is held fixed.

**Statement.** Multiplying every stoichiometric coefficient of a reaction by a constant m and multiplying its heat of reaction by the same m describes the same physical reaction; with the rate law held fixed, the species rates and the CSTR reaction heat source must not change.

$$
\nu_{i\cdot}\to m\,\nu_{i\cdot},\ \Delta H_{r,i}\to m\,\Delta H_{r,i}\ \Rightarrow\ \dot Q_{rxn}' = \dot Q_{rxn},\ R_j' = R_j
$$

**Symbols.** \nu_{i\cdot}: raw stoichiometric row of reaction i [-]; m: positive scale factor (here 2) [-]; \Delta H_{r,i}: heat of reaction per mole of reaction as written [J/mol]; \dot Q_{rxn}: reaction heat source in the CSTR energy balance [W]; R_j: net species production rate [mol/L/s].

**Assumptions.**
- Reaction orders are fixed explicitly via params_f, so the concentration dependence of the rate is identical in both descriptions.
- Heat of reaction is extensive in the written reaction: scaling the equation by m scales Delta H_r by m.
- Temperature equals tref_hrxn, so Delta H_r(T) = delta_hrxn exactly (stand-in phase returns the reference value).
- Same holdup composition, volume, and temperature in both evaluations; only the reaction-heat column is compared.

**Code under test.** RxnKinetics.get_rxn_rates for the species-rate metamorphic comparison and CSTR.energy_balances for the reaction-heat profile. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The normalization factor scales with the raw stoichiometric row, so normalized stoichiometry and species production rates remain unchanged. Scaling raw enthalpy by the same factor also leaves enthalpy per normalized extent unchanged. The paired-input comparison is a valid metamorphic check of the reactor heat-source basis.

**Problems noted.**
- Only the first of two reactions is scaled, so the check exercises the transformation on one reaction while the other acts as an unchanged control.
- The check assumes a nonzero baseline heat source and nonzero species-rate scale for its relative residuals.
- The phase stand-in suppresses heat-capacity corrections; this isolates basis scaling but does not test thermodynamic enthalpy corrections.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1.1); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (standard heat of reaction depends on how the equation is written)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 22
KIND = "metamorphic"
STATEMENT = ("Multiplying every stoichiometric coefficient of a reaction by a constant m and "
             "multiplying its heat of reaction by the same m describes the same physical "
             "reaction; with the rate law held fixed, the species rates and the CSTR reaction "
             "heat source must not change.")
EQUATION = r"\nu_{i\cdot}\to m\,\nu_{i\cdot},\ \Delta H_{r,i}\to m\,\Delta H_{r,i}\ \Rightarrow\ \dot Q_{rxn}' = \dot Q_{rxn},\ R_j' = R_j"
SYMBOLS = ("\\nu_{i\\cdot}: raw stoichiometric row of reaction i [-]; m: positive scale factor (here 2) [-]; "
           "\\Delta H_{r,i}: heat of reaction per mole of reaction as written [J/mol]; "
           "\\dot Q_{rxn}: reaction heat source in the CSTR energy balance [W]; "
           "R_j: net species production rate [mol/L/s].")
ASSUMPTIONS = [
    "Reaction orders are fixed explicitly via params_f, so the concentration dependence of the rate is identical in both descriptions.",
    "Heat of reaction is extensive in the written reaction: scaling the equation by m scales Delta H_r by m.",
    "Temperature equals tref_hrxn, so Delta H_r(T) = delta_hrxn exactly (stand-in phase returns the reference value).",
    "Same holdup composition, volume, and temperature in both evaluations; only the reaction-heat column is compared.",
]
REFERENCE = "Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (standard heat of reaction depends on how the equation is written)"
# Algebraic comparison of two evaluations on O(1) numbers; 1e-8 is far above round-off
# and far below the factor-of-2 discrepancy a basis error produces.
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.Kinetics import RxnKinetics
    from PharmaPy.Reactors import CSTR

    path = "tests/integration/data/pfr_test_pure_comp.json"
    tref = 298.15
    dh0 = np.array([-6.0e4, 1.5e4])

    class _Liq:
        def __init__(self):
            self.mole_conc = np.array([1.0, 1.0, 1.0, 1.0])
            self.cp = np.array([150.0, 200.0, 250.0, 80.0])

        def getCpPure(self, temp):
            return None, self.cp.copy()

        def getEnthalpy(self, temp, temp_ref, total_h=False, basis="mole"):
            temp = np.atleast_1d(temp)
            return self.cp[None, :] * (temp[:, None] - temp_ref)

        def getHeatOfRxn(self, stoich_m, temp, mask, dh_ref, tref_hrxn):
            return np.array(dh_ref, dtype=float).copy()

    def evaluate(scale):
        stoich = np.array([[-2.0 * scale, 1.0 * scale, 0.0],  # 2A -> B (scaled)
                           [0.0, -1.0, 1.0]])                 # B -> C
        dh = dh0 * np.array([scale, 1.0])
        kin = RxnKinetics(path=path, k_params=[0.9, 0.4], ea_params=[0.0, 0.0],
                          stoich_matrix=stoich, partic_species=["A", "B", "C"],
                          params_f=[[2.0], [1.0]],
                          delta_hrxn=dh, tref_hrxn=tref)

        r = CSTR(isothermal=True)
        liq = _Liq()
        r._Kinetics = kin
        r.Liquid_1 = liq
        r.Inlet = liq
        r.mask_species = np.array([True, True, True, False])

        mole_conc = np.array([0.8, 0.5, 0.2, 5.0])
        vol = 1.5e-3
        inputs = {"Inlet": {"vol_flow": 1.0e-5,
                            "mole_conc": np.array([1.0, 0.0, 0.0, 5.0]),
                            "temp": tref}}
        hp = np.asarray(r.energy_balances(0.0, mole_conc, vol, tref, tref,
                                          inputs, heat_prof=True), dtype=float)
        q = float(hp[0, 0])
        species_rates = np.asarray(kin.get_rxn_rates(mole_conc[:3], tref),
                                   dtype=float).ravel()
        return q, species_rates

    q1, R1 = evaluate(1.0)
    q2, R2 = evaluate(2.0)

    res_q = abs(q2 - q1) / max(abs(q1), 1e-30)
    res_R = np.max(np.abs(R2 - R1)) / max(np.max(np.abs(R1)), 1e-30)
    return float(max(res_q, res_R))

```
</details>


### i22_c3: For an adiabatic steady plug-flow reactor, the reaction heat source per reactor volume equals volumetric flow times volumetric heat capacity times the axial temperature gradient, with extent rates consistent with the material balance.

**Statement.** In a steady adiabatic plug-flow reactor, the axial temperature gradient times volumetric flow times volumetric heat capacity must equal minus the sum of heats of reaction (per mole of reaction as written) times the extent rates implied by the same reactor's steady material balance.

$$
Q\,\Big(\sum_j c_j C_{p,j}\Big)\frac{dT}{dV} = -\sum_i \Delta H_{r,i}\,\dot\xi_i,\qquad Q\,\frac{dC_j}{dV} = \sum_i \nu_{ij}\,\dot\xi_i
$$

**Symbols.** Q: volumetric flow rate [m^3/s]; c_j: molar concentration of species j incl. inert solvent [mol/L] (times 1000 to mol/m^3); C_{p,j}: molar heat capacity [J/mol/K]; T: temperature [K]; V: reactor volume coordinate [m^3]; \Delta H_{r,i}: heat of reaction i per mole of reaction as written with the raw stoichiometric row [J/mol]; \dot\xi_i: extent rate of reaction i as written [mol/L/s] (times 1000 to mol/m^3/s); \nu_{ij}: raw stoichiometric coefficient [-]; C_j: participating-species concentration [mol/L].

**Assumptions.**
- Steady state, plug flow, constant density and flow, no axial dispersion.
- Adiabatic wall (no heat transfer term).
- Temperature equals tref_hrxn, so Delta H_r(T) = delta_hrxn exactly (stand-in phase returns the reference value).
- delta_hrxn is specified per mole of reaction as written with the raw stoich_matrix rows (documented basis).
- Stoichiometric rows are linearly independent, so extent rates are uniquely recovered from species rates.

**Code under test.** PlugFlowReactor.material_steady and PlugFlowReactor.energy_steady. These methods are in a touched file, but energy_steady is not changed by the patch; the patch changes the spatial energy_balances method instead. (exercises the change: no)

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The steady material balance gives species concentration gradients. Multiplying by flow and resolving against raw stoichiometry yields raw-basis extent rates. The adiabatic steady energy balance then gives the stated local temperature gradient. The comparison is a physical closure check, but it does not exercise the PFR energy-balance function changed in the patch.

**Problems noted.**
- This candidate checks energy_steady, which the patch does not modify, so it cannot validate the PFR energy-balance change under review.
- Extent recovery requires full row rank for the raw stoichiometric matrix; the fixture satisfies that assumption.
- The phase stand-in checks the rate-basis conversion at the reference temperature, not temperature-dependent heat-of-reaction behavior.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1.9); post: pass (2.57e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Fogler, Elements of Chemical Reaction Engineering, steady-state PFR energy balance with multiple reactions

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 22
KIND = "balance_closure"
STATEMENT = ("In a steady adiabatic plug-flow reactor, the axial temperature gradient times "
             "volumetric flow times volumetric heat capacity must equal minus the sum of heats "
             "of reaction (per mole of reaction as written) times the extent rates implied by "
             "the same reactor's steady material balance.")
EQUATION = r"Q\,\Big(\sum_j c_j C_{p,j}\Big)\frac{dT}{dV} = -\sum_i \Delta H_{r,i}\,\dot\xi_i,\qquad Q\,\frac{dC_j}{dV} = \sum_i \nu_{ij}\,\dot\xi_i"
SYMBOLS = ("Q: volumetric flow rate [m^3/s]; c_j: molar concentration of species j incl. inert solvent [mol/L] "
           "(times 1000 to mol/m^3); C_{p,j}: molar heat capacity [J/mol/K]; T: temperature [K]; "
           "V: reactor volume coordinate [m^3]; \\Delta H_{r,i}: heat of reaction i per mole of reaction "
           "as written with the raw stoichiometric row [J/mol]; \\dot\\xi_i: extent rate of reaction i as "
           "written [mol/L/s] (times 1000 to mol/m^3/s); \\nu_{ij}: raw stoichiometric coefficient [-]; "
           "C_j: participating-species concentration [mol/L].")
ASSUMPTIONS = [
    "Steady state, plug flow, constant density and flow, no axial dispersion.",
    "Adiabatic wall (no heat transfer term).",
    "Temperature equals tref_hrxn, so Delta H_r(T) = delta_hrxn exactly (stand-in phase returns the reference value).",
    "delta_hrxn is specified per mole of reaction as written with the raw stoich_matrix rows (documented basis).",
    "Stoichiometric rows are linearly independent, so extent rates are uniquely recovered from species rates.",
]
REFERENCE = "Fogler, Elements of Chemical Reaction Engineering, steady-state PFR energy balance with multiple reactions"
# Pure algebra; round-off only. 1e-8 separates noise from factor-of-2/3 basis errors.
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.Kinetics import RxnKinetics
    from PharmaPy.Reactors import PlugFlowReactor

    path = "tests/integration/data/pfr_test_pure_comp.json"
    stoich = np.array([[-3.0, 2.0, 0.0],     # 3A -> 2B
                       [0.0, -2.0, 1.0]])    # 2B -> C
    dh = np.array([-8.0e4, -3.0e4])          # J/mol of reaction as written
    tref = 298.15

    kin = RxnKinetics(path=path, k_params=[0.5, 0.2], ea_params=[0.0, 0.0],
                      stoich_matrix=stoich, partic_species=["A", "B", "C"],
                      delta_hrxn=dh, tref_hrxn=tref)

    cp = np.array([150.0, 200.0, 250.0, 80.0])
    c_inert = np.array([5.0])

    class _Liq:
        def __init__(self):
            self.mole_conc = np.array([1.0, 1.0, 1.0, 1.0])

        def getCpPure(self, temp):
            return None, cp.copy()

        def getHeatOfRxn(self, stoich_m, temp, mask, dh_ref, tref_hrxn):
            return np.array(dh_ref, dtype=float).copy()

    class _Inlet:
        vol_flow = 1.0e-4  # m^3/s

    r = PlugFlowReactor(diam_in=0.05, num_discr=10, adiabatic=True)
    r._Kinetics = kin
    r.Liquid_1 = _Liq()
    r._Inlet = _Inlet()
    r.mask_species = np.array([True, True, True, False])
    r.c_inert = c_inert
    r.adiabatic = True

    conc = np.array([0.8, 0.5, 0.2])  # mol/L
    temp = tref
    flow = _Inlet.vol_flow

    dcdv = np.asarray(r.material_steady(conc, temp), dtype=float).ravel()
    S = np.asarray(kin.stoich_matrix, dtype=float)
    xi, *_ = np.linalg.lstsq(S.T, dcdv * flow, rcond=None)  # mol/L/s

    cp_vol = (np.dot(cp[:3], conc) + np.dot(cp[3:], c_inert)) * 1000.0  # J/m^3/K
    expected = -np.dot(dh, xi) * 1000.0 / (flow * cp_vol)               # K/m^3

    dtdv = float(np.asarray(r.energy_steady(conc, temp), dtype=float).ravel()[0])

    return abs(dtdv - expected) / max(abs(expected), 1e-30)

```
</details>


## #24: High: [Drying] Condensed-phase energy balance doubles latent heat

Category: energy_balance · touched: `PharmaPy/Drying_Model.py` · pre `18442e9c16` → post `660919eb5b`


### i24_c1: For the same condensed state and heat capacity, latent cooling at power Q is canceled by convective heating at the same power, when these are the only condensed-phase energy terms.

**Statement.** First law for the condensed (solid + liquid) phase: evaporating volatiles at mass rates m_i, with no gas-to-solid heat transfer, removes exactly sum_i m_i*dH_vap,i [J/m^3/s] from the cake. So the condensed-temperature rate must be the exact negative of the rate caused by supplying that same power by convective heat transfer with no evaporation.

$$
\left.\frac{dT_c}{dt}\right|_{\dot m_i,\;h=0} + \left.\frac{dT_c}{dt}\right|_{\dot m_i=0,\;h a_V (T_g-T_c)=\sum_i \dot m_i \Delta H_{vap,i}} = 0
$$

**Symbols.** T_c: condensed-phase temperature [K]; t: time [s]; \dot m_i: volumetric evaporation mass rate of volatile i [kg/m^3/s]; \Delta H_{vap,i}: mass-basis latent heat of i [J/kg]; h: gas-solid heat-transfer coefficient [W/m^2/K]; a_V: specific interfacial area [m^2/m^3]; T_g: gas temperature [K]

**Assumptions.**
- The condensed-phase heat capacity is the same in both cases (same T_c, saturation, composition, porosity)
- The only condensed-phase energy sinks or sources are latent heat of evaporation and gas-solid convective transfer (heat loss is zero)
- Latent heat is on a mass basis [J/kg] and drying rates are on a mass basis [kg/m^3/s], so their product is the latent power
- Gas convection is switched off (u_gas = 0) and the gas temperature is uniform

**Code under test.** PharmaPy/Drying_Model.py: Drying.energy_balance, including its condensed-phase latent term and heat_transf term. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The two evaluations independently set the latent power and convective power to equal magnitudes. With a common condensed heat capacity, their temperature-rate contributions must cancel. The check calls energy_balance and compares the two returned condensed-temperature derivatives; it does not derive either expected value by repeating the implementation formula.

**Problems noted.**
- The relation relies on the test's fixed condensed state and heat capacity across both cases; it would not hold if evaporation-induced state changes were included between evaluations.
- The mock property objects must satisfy the attributes and method signatures used by Drying.energy_balance.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1); post: pass (4.44e-15).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena (2nd ed.), equations of change for energy; Mujumdar, Handbook of Industrial Drying

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 24
KIND = "metamorphic"
STATEMENT = ("First law for the condensed (solid + liquid) phase: evaporating volatiles at mass rates m_i, "
             "with no gas-to-solid heat transfer, removes exactly sum_i m_i*dH_vap,i [J/m^3/s] from the cake. "
             "So the condensed-temperature rate must be the exact negative of the rate caused by supplying "
             "that same power by convective heat transfer with no evaporation.")
EQUATION = r"\left.\frac{dT_c}{dt}\right|_{\dot m_i,\;h=0} + \left.\frac{dT_c}{dt}\right|_{\dot m_i=0,\;h a_V (T_g-T_c)=\sum_i \dot m_i \Delta H_{vap,i}} = 0"
SYMBOLS = ("T_c: condensed-phase temperature [K]; t: time [s]; \\dot m_i: volumetric evaporation mass rate of volatile i "
           "[kg/m^3/s]; \\Delta H_{vap,i}: mass-basis latent heat of i [J/kg]; h: gas-solid heat-transfer coefficient "
           "[W/m^2/K]; a_V: specific interfacial area [m^2/m^3]; T_g: gas temperature [K]")
ASSUMPTIONS = [
    "The condensed-phase heat capacity is the same in both cases (same T_c, saturation, composition, porosity)",
    "The only condensed-phase energy sinks or sources are latent heat of evaporation and gas-solid convective transfer (heat loss is zero)",
    "Latent heat is on a mass basis [J/kg] and drying rates are on a mass basis [kg/m^3/s], so their product is the latent power",
    "Gas convection is switched off (u_gas = 0) and the gas temperature is uniform",
]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena (2nd ed.), equations of change for energy; Mujumdar, Handbook of Industrial Drying"
# Purely algebraic evaluation of a single RHS. A correct implementation agrees to roundoff (~1e-15).
# The factor-of-two latent-heat bug gives a residual of 1.0.
TOLERANCE = 1e-6


def residual() -> float:
    import sys
    from types import ModuleType, SimpleNamespace
    import numpy as np

    try:
        from PharmaPy import Drying_Model
    except ModuleNotFoundError as exc:
        if exc.name is None or not exc.name.startswith("assimulo"):
            raise
        assimulo = ModuleType("assimulo")
        solvers = ModuleType("assimulo.solvers")
        solvers.CVode = object
        problem = ModuleType("assimulo.problem")

        class _EP:
            def __init__(self, *a, **k):
                pass
        problem.Explicit_Problem = _EP
        exception = ModuleType("assimulo.exception")
        exception.TerminateSimulation = Exception
        sys.modules["assimulo"] = assimulo
        sys.modules["assimulo.solvers"] = solvers
        sys.modules["assimulo.problem"] = problem
        sys.modules["assimulo.exception"] = exception
        from PharmaPy import Drying_Model

    n = 3
    dH = np.array([2.26e6, 0.85e6])  # [J/kg] for volatiles 0 and 2

    def build(h):
        d = Drying_Model.Drying(number_nodes=n, supercrit_names=["nitrogen"])
        d.num_volatiles = 2
        d.idx_volatiles = [0, 2]
        d.idx_supercrit = np.array([1])
        d.porosity = 0.4
        d.rho_sol = 1300.0       # [kg/m3]
        d.cp_sol = 1100.0        # [J/kg/K]
        d.rho_liq = np.array([950.0, 900.0, 850.0])  # [kg/m3]
        d.h_T_j = h
        d.a_V = 100.0            # [m2/m3]
        d.dz = np.ones(n) * 0.01
        d.Liquid_1 = SimpleNamespace(
            num_species=3, mw=np.array([18.0, 28.0, 46.0]),
            getCp=lambda temp, mass_frac, basis: np.full(len(np.atleast_1d(temp)), 2500.0))
        d.Vapor_1 = SimpleNamespace(
            mw=np.array([18.0, 28.0, 46.0]),
            getCp=lambda temp, mass_frac, basis: np.full(len(np.atleast_1d(temp)), 1040.0),
            getHeatVaporization=lambda temp, basis: dH.copy())
        return d

    satur = np.array([0.6, 0.4, 0.2])
    temp_sol = np.array([300.0, 302.0, 304.0])
    y_gas = np.tile([0.01, 0.98, 0.01], (n, 1))
    x_liq = np.array([[0.7, 0.3], [0.5, 0.5], [0.2, 0.8]])
    u_gas = np.zeros(n)
    rho_gas = np.ones(n) * 1.15

    mdot = np.array([[2e-3, 0.0, 1e-3],
                     [1e-3, 0.0, 3e-3],
                     [5e-4, 0.0, 5e-4]])  # [kg/m3/s]
    Q = mdot[:, [0, 2]] @ dH  # latent power [J/m3/s]

    # Case A: evaporation, no heat transfer (Tg == Tc, h = 0)
    dA = build(0.0)
    tg_a = temp_sol.copy()
    _, dTc_a = dA.energy_balance(0.0, tg_a, temp_sol.copy(), satur.copy(), y_gas.copy(),
                                 x_liq.copy(), u_gas, rho_gas, mdot.copy(),
                                 {"temp": float(tg_a[0]), "mass_frac": y_gas[0]})

    # Case B: no evaporation, convective heating equal to Q
    h = 10.0
    dB = build(h)
    dT = Q / (h * dB.a_V)
    tg_b = temp_sol + dT
    _, dTc_b = dB.energy_balance(0.0, tg_b, temp_sol.copy(), satur.copy(), y_gas.copy(),
                                 x_liq.copy(), u_gas, rho_gas, np.zeros_like(mdot),
                                 {"temp": float(tg_b[0]), "mass_frac": y_gas[0]})

    dTc_a = np.asarray(dTc_a, float)
    dTc_b = np.asarray(dTc_b, float)
    res = np.abs(dTc_a + dTc_b) / np.maximum(np.abs(dTc_b), 1e-300)
    return float(np.max(res))

```
</details>


### i24_c2: With latent heat as the only condensed-phase energy term, condensed-phase heat capacity per bed volume times the temperature rate equals negative latent power per bed volume.

**Statement.** Condensed-phase energy balance closure: with no gas-solid heat transfer and no heat loss, the volumetric heat capacity of solid plus retained liquid times dT_c/dt must equal minus the total latent power sum_i m_i*dH_vap,i.

$$
\left[(1-\varepsilon)\rho_s c_{p,s} + \varepsilon S \rho_l c_{p,l}\right]\frac{dT_c}{dt} = -\sum_i \dot m_i \,\Delta H_{vap,i}
$$

**Symbols.** \varepsilon: cake porosity [-]; \rho_s: solid density [kg/m^3]; c_{p,s}: solid heat capacity [J/kg/K]; S: liquid saturation [-]; \rho_l: liquid density [kg/m^3]; c_{p,l}: liquid mass heat capacity [J/kg/K]; T_c: condensed temperature [K]; t: time [s]; \dot m_i: evaporation mass rate of volatile i per bed volume [kg/m^3/s]; \Delta H_{vap,i}: mass-basis latent heat [J/kg]

**Assumptions.**
- Solid and pore liquid share one temperature T_c (local thermal equilibrium in the condensed phase)
- No convective gas-solid heat transfer (h = 0) and no wall heat loss
- Evaporated liquid takes away exactly its mass-basis latent heat; sensible-heat changes of the vapor are booked in the gas balance
- The heat capacity of the gas held in the pores is not counted in the condensed phase

**Code under test.** PharmaPy/Drying_Model.py: Drying.energy_balance, specifically dTcond_dt, denom_cond, and the latent-power calculation. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The expected rate is computed from independently supplied latent heats and condensed material properties, then compared with the condensed derivative returned by energy_balance. Units close to K/s. The test supplies a nonzero evaporation rate and zero gas-to-condensed temperature difference, so the latent contribution is exercised.

**Problems noted.**
- The law applies to the condensed balance with no other condensed heat sources or sinks; the test sets the heat-transfer term to zero by using equal gas and condensed temperatures.
- The property mocks and supplied liquid composition must represent a normalized mixture for the specified mixture heat capacity.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Mujumdar, Handbook of Industrial Drying (heat balance of a wet porous solid); Bird, Stewart & Lightfoot, Transport Phenomena

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 24
KIND = "balance_closure"
STATEMENT = ("Condensed-phase energy balance closure: with no gas-solid heat transfer and no heat loss, the "
             "volumetric heat capacity of solid plus retained liquid times dT_c/dt must equal minus the total "
             "latent power sum_i m_i*dH_vap,i.")
EQUATION = r"\left[(1-\varepsilon)\rho_s c_{p,s} + \varepsilon S \rho_l c_{p,l}\right]\frac{dT_c}{dt} = -\sum_i \dot m_i \,\Delta H_{vap,i}"
SYMBOLS = ("\\varepsilon: cake porosity [-]; \\rho_s: solid density [kg/m^3]; c_{p,s}: solid heat capacity [J/kg/K]; "
           "S: liquid saturation [-]; \\rho_l: liquid density [kg/m^3]; c_{p,l}: liquid mass heat capacity [J/kg/K]; "
           "T_c: condensed temperature [K]; t: time [s]; \\dot m_i: evaporation mass rate of volatile i per bed volume "
           "[kg/m^3/s]; \\Delta H_{vap,i}: mass-basis latent heat [J/kg]")
ASSUMPTIONS = [
    "Solid and pore liquid share one temperature T_c (local thermal equilibrium in the condensed phase)",
    "No convective gas-solid heat transfer (h = 0) and no wall heat loss",
    "Evaporated liquid takes away exactly its mass-basis latent heat; sensible-heat changes of the vapor are booked in the gas balance",
    "The heat capacity of the gas held in the pores is not counted in the condensed phase",
]
REFERENCE = "Mujumdar, Handbook of Industrial Drying (heat balance of a wet porous solid); Bird, Stewart & Lightfoot, Transport Phenomena"
# Algebraic single-RHS evaluation, so roundoff is ~1e-15. The doubled-latent-heat bug gives a residual of 1.0.
TOLERANCE = 1e-6


def residual() -> float:
    import sys
    from types import ModuleType, SimpleNamespace
    import numpy as np

    try:
        from PharmaPy import Drying_Model
    except ModuleNotFoundError as exc:
        if exc.name is None or not exc.name.startswith("assimulo"):
            raise
        assimulo = ModuleType("assimulo")
        solvers = ModuleType("assimulo.solvers")
        solvers.CVode = object
        problem = ModuleType("assimulo.problem")

        class _EP:
            def __init__(self, *a, **k):
                pass
        problem.Explicit_Problem = _EP
        exception = ModuleType("assimulo.exception")
        exception.TerminateSimulation = Exception
        sys.modules["assimulo"] = assimulo
        sys.modules["assimulo.solvers"] = solvers
        sys.modules["assimulo.problem"] = problem
        sys.modules["assimulo.exception"] = exception
        from PharmaPy import Drying_Model

    n = 3
    dH = np.array([2.26e6, 0.85e6])  # [J/kg]
    eps_p = 0.45
    rho_s, cp_s = 1250.0, 1200.0
    rho_l = np.array([990.0, 900.0, 820.0])
    cp_l = 2400.0

    d = Drying_Model.Drying(number_nodes=n, supercrit_names=["nitrogen"])
    d.num_volatiles = 2
    d.idx_volatiles = [0, 2]
    d.idx_supercrit = np.array([1])
    d.porosity = eps_p
    d.rho_sol = rho_s
    d.cp_sol = cp_s
    d.rho_liq = rho_l.copy()
    d.h_T_j = 0.0
    d.a_V = 50.0
    d.dz = np.ones(n) * 0.01
    d.Liquid_1 = SimpleNamespace(
        num_species=3, mw=np.array([18.0, 28.0, 46.0]),
        getCp=lambda temp, mass_frac, basis: np.full(len(np.atleast_1d(temp)), cp_l))
    d.Vapor_1 = SimpleNamespace(
        mw=np.array([18.0, 28.0, 46.0]),
        getCp=lambda temp, mass_frac, basis: np.full(len(np.atleast_1d(temp)), 1040.0),
        getHeatVaporization=lambda temp, basis: dH.copy())

    satur = np.array([0.8, 0.5, 0.15])
    temp = np.array([298.0, 305.0, 310.0])
    y_gas = np.tile([0.02, 0.96, 0.02], (n, 1))
    x_liq = np.array([[0.6, 0.4], [0.3, 0.7], [0.9, 0.1]])
    mdot = np.array([[1.5e-3, 0.0, 2e-3],
                     [4e-3, 0.0, 1e-3],
                     [2e-4, 0.0, 6e-4]])  # [kg/m3/s]

    _, dTc = d.energy_balance(0.0, temp.copy(), temp.copy(), satur.copy(), y_gas,
                              x_liq.copy(), np.zeros(n), np.ones(n) * 1.2, mdot.copy(),
                              {"temp": float(temp[0]), "mass_frac": y_gas[0]})
    dTc = np.asarray(dTc, float)

    C = (1 - eps_p) * rho_s * cp_s + eps_p * satur * rho_l * cp_l  # [J/m3/K]
    Q = mdot[:, [0, 2]] @ dH  # [J/m3/s]
    expected = -Q / C
    return float(np.max(np.abs(dTc - expected) / np.abs(expected)))

```
</details>


### i24_c3: The magnitude of the latent contribution to the condensed-temperature rate is latent power divided by condensed-phase heat capacity per bed volume.

**Statement.** The reported latent-heat diagnostic is a condensed-phase temperature rate [K/s]. When latent heat is the only condensed-phase energy term, its size must equal the size of the condensed-temperature derivative, -sum_i m_i*dH_i / C_cond. It must not be divided by the gas-phase heat capacity.

$$
\left|\mathrm{drying}_{diag}\right| = \left|\frac{dT_c}{dt}\right|_{h=0} = \frac{\sum_i \dot m_i \Delta H_{vap,i}}{(1-\varepsilon)\rho_s c_{p,s} + \varepsilon S \rho_l c_{p,l}}
$$

**Symbols.** drying_diag: latent-heat diagnostic returned by energy_balance(return_terms=True) [K/s]; T_c: condensed temperature [K]; \dot m_i: evaporation mass rate [kg/m^3/s]; \Delta H_{vap,i}: latent heat [J/kg]; \varepsilon: porosity [-]; \rho_s, c_{p,s}: solid density [kg/m^3] and heat capacity [J/kg/K]; S: saturation [-]; \rho_l, c_{p,l}: liquid density [kg/m^3] and heat capacity [J/kg/K]

**Assumptions.**
- Latent heat is taken up by the condensed phase (the liquid evaporates at T_c), so its temperature effect is scaled by the condensed-phase heat capacity
- No gas-solid heat transfer (h = 0) and no heat loss, so latent cooling is the only term in dT_c/dt
- The diagnostic is compared by magnitude, so either sign convention is accepted

**Code under test.** PharmaPy/Drying_Model.py: Drying.energy_balance(return_terms=True), whose second returned term is self.drying. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The check compares the returned latent diagnostic against an independently computed physical rate based on supplied latent heats and condensed heat capacity. It tests the diagnostic's stated K/s meaning and its condensed-phase denominator; the magnitudes avoid depending on the sign convention.

**Problems noted.**
- It assumes the second return value remains the latent diagnostic; that is the return ordering documented by energy_balance.
- The diagnostic is checked only in a setup with zero heat transfer and heat loss, where it can be isolated from the other condensed energy terms.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1.65e+04); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). none confident

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 24
KIND = "dimensional"
STATEMENT = ("The reported latent-heat diagnostic is a condensed-phase temperature rate [K/s]. When latent heat "
             "is the only condensed-phase energy term, its size must equal the size of the condensed-temperature "
             "derivative, -sum_i m_i*dH_i / C_cond. It must not be divided by the gas-phase heat capacity.")
EQUATION = r"\left|\mathrm{drying}_{diag}\right| = \left|\frac{dT_c}{dt}\right|_{h=0} = \frac{\sum_i \dot m_i \Delta H_{vap,i}}{(1-\varepsilon)\rho_s c_{p,s} + \varepsilon S \rho_l c_{p,l}}"
SYMBOLS = ("drying_diag: latent-heat diagnostic returned by energy_balance(return_terms=True) [K/s]; T_c: condensed "
           "temperature [K]; \\dot m_i: evaporation mass rate [kg/m^3/s]; \\Delta H_{vap,i}: latent heat [J/kg]; "
           "\\varepsilon: porosity [-]; \\rho_s, c_{p,s}: solid density [kg/m^3] and heat capacity [J/kg/K]; S: saturation [-]; "
           "\\rho_l, c_{p,l}: liquid density [kg/m^3] and heat capacity [J/kg/K]")
ASSUMPTIONS = [
    "Latent heat is taken up by the condensed phase (the liquid evaporates at T_c), so its temperature effect is scaled by the condensed-phase heat capacity",
    "No gas-solid heat transfer (h = 0) and no heat loss, so latent cooling is the only term in dT_c/dt",
    "The diagnostic is compared by magnitude, so either sign convention is accepted",
]
REFERENCE = "none confident"
# Algebraic, so only roundoff applies. The legacy code divides by the gas heat capacity and doubles the latent power,
# giving errors of orders of magnitude.
TOLERANCE = 1e-6


def residual() -> float:
    import sys
    from types import ModuleType, SimpleNamespace
    import numpy as np

    try:
        from PharmaPy import Drying_Model
    except ModuleNotFoundError as exc:
        if exc.name is None or not exc.name.startswith("assimulo"):
            raise
        assimulo = ModuleType("assimulo")
        solvers = ModuleType("assimulo.solvers")
        solvers.CVode = object
        problem = ModuleType("assimulo.problem")

        class _EP:
            def __init__(self, *a, **k):
                pass
        problem.Explicit_Problem = _EP
        exception = ModuleType("assimulo.exception")
        exception.TerminateSimulation = Exception
        sys.modules["assimulo"] = assimulo
        sys.modules["assimulo.solvers"] = solvers
        sys.modules["assimulo.problem"] = problem
        sys.modules["assimulo.exception"] = exception
        from PharmaPy import Drying_Model

    n = 3
    dH = np.array([2.0e6, 1.0e6])
    eps_p = 0.5
    rho_s, cp_s = 1000.0, 1000.0
    rho_l = np.array([800.0, 850.0, 900.0])
    cp_l = 2000.0

    d = Drying_Model.Drying(number_nodes=n, supercrit_names=["nitrogen"])
    d.num_volatiles = 2
    d.idx_volatiles = [0, 2]
    d.idx_supercrit = np.array([1])
    d.porosity = eps_p
    d.rho_sol = rho_s
    d.cp_sol = cp_s
    d.rho_liq = rho_l.copy()
    d.h_T_j = 0.0
    d.a_V = 80.0
    d.dz = np.ones(n) * 0.01
    d.Liquid_1 = SimpleNamespace(
        num_species=3, mw=np.array([18.0, 28.0, 46.0]),
        getCp=lambda temp, mass_frac, basis: np.full(len(np.atleast_1d(temp)), cp_l))
    d.Vapor_1 = SimpleNamespace(
        mw=np.array([18.0, 28.0, 46.0]),
        getCp=lambda temp, mass_frac, basis: np.full(len(np.atleast_1d(temp)), 1040.0),
        getHeatVaporization=lambda temp, basis: dH.copy())

    satur = np.array([0.7, 0.45, 0.25])
    temp = np.array([300.0, 303.0, 306.0])
    y_gas = np.tile([0.02, 0.96, 0.02], (n, 1))
    x_liq = np.array([[0.5, 0.5], [0.4, 0.6], [0.8, 0.2]])
    mdot = np.array([[1e-3, 0.0, 2e-3],
                     [3e-3, 0.0, 1e-3],
                     [5e-4, 0.0, 5e-4]])
    rho_gas = np.ones(n) * 1.15
    inputs = {"temp": float(temp[0]), "mass_frac": y_gas[0]}

    out = d.energy_balance(0.0, temp.copy(), temp.copy(), satur.copy(), y_gas.copy(),
                           x_liq.copy(), np.zeros(n), rho_gas, mdot.copy(), inputs,
                           return_terms=True)
    diag = np.asarray(out[1], float)

    C = (1 - eps_p) * rho_s * cp_s + eps_p * satur * rho_l * cp_l
    expected = (mdot[:, [0, 2]] @ dH) / C  # [K/s], positive magnitude
    return float(np.max(np.abs(np.abs(diag) - expected) / expected))

```
</details>


## #25: High: [Containers] Mixer slurry energy balance weights liquid enthalpy by total slurry Cp

Category: energy_balance · touched: `PharmaPy/Containers.py` · pre `80ab0ec07c` → post `e7fd0eb331`


### i25_c1: For adiabatic batch mixing without phase change, total inlet enthalpy equals total outlet enthalpy. Under the stated ideal-mixture and pure-solid assumptions, the independently computed root gives the outlet temperature.

**Statement.** Adiabatic batch mixing of a pure-liquid charge with a solid-liquid slurry conserves total enthalpy, so the Mixer outlet temperature must equal the temperature at which the outlet enthalpy, summed phase by phase over all liquid and solid mass, equals the total inlet enthalpy.

$$
\sum_{k} m^{L}_{k}\,\hat h_L(T_k,\mathbf w_k) + m^{S}\,\hat h_S(T_{slu}) = \Big(\sum_k m^{L}_{k}\Big)\hat h_L(T_{out},\mathbf w_{out}) + m^{S}\,\hat h_S(T_{out}),\quad \mathbf w_{out}=\frac{\sum_k m^L_k \mathbf w_k}{\sum_k m^L_k}
$$

**Symbols.** m^L_k: liquid mass of inlet k [kg]; m^S: solid mass carried by the slurry [kg]; T_k: inlet temperature [K]; T_slu: slurry temperature [K]; T_out: adiabatic outlet temperature [K]; w_k, w_out: liquid species mass fractions [-]; \hat h_L(T,w) = \sum_i w_i (1000/M_i) \int_{T_ref}^{T} c_{p,i}^{L}(T') dT' [J/kg]; \hat h_S(T) = (1000/M_A) c_{p,A}^{S} (T - T_ref) [J/kg] for pure solid A; M_i: molar mass [g/mol]; c_p: molar heat capacity [J/mol/K]; T_ref = 298.15 K

**Assumptions.**
- Adiabatic, isobaric batch mixing with no shaft work
- No dissolution or crystallization during mixing (solid mass and liquid composition only mix)
- Ideal liquid mixture: no excess enthalpy of mixing, so specific enthalpy is mass-fraction weighted
- Pure-component heat capacities are taken from tests/Flowsheet/data/compound_database.json (molar polynomials in T)
- Solid is pure species A with constant molar cp; the trace eps mass fractions PharmaPy puts on the other solid species are negligible
- Each inlet is internally at thermal equilibrium (liquid and solid of the slurry at the same T)

**Code under test.** PharmaPy/Containers.py: Mixer.get_inputs_solids, Mixer.balances_solids, Mixer.energy_balance; Slurry.getEnthalpy and phase enthalpy methods. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The oracle builds liquid enthalpies by integrating the database heat-capacity polynomials and solid enthalpy from the database's constant solid heat capacity, then independently solves the total-mass energy balance with brentq. It compares that root with the temperature returned through the Mixer solids balance. The solid inventory is taken from the constructed inlet phase, which is an input amount to the balance rather than an output from the Mixer energy-balance code.

**Problems noted.**
- The check covers one batch case with a pure-A solid; it does not establish correctness for other solids or continuous streams.
- The expected value assumes ideal liquid mixing and no dissolution or crystallization, as stated.
- LiquidPhase replaces exact zero mass fractions with a small epsilon, while the oracle uses exact zeros; this discrepancy is negligible at the stated tolerance.

**Execution.** crashes before the fix, holds after (inspect). Pre: error (TypeError: Slurry.getEnthalpy() got an unexpected keyword argument 'mass_frac'); post: pass (1.18e-11).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Felder & Rousseau, Elementary Principles of Chemical Processes, energy balances on nonreactive processes (adiabatic mixing)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("Adiabatic batch mixing of a pure-liquid charge with a solid-liquid "
             "slurry conserves total enthalpy, so the Mixer outlet temperature "
             "must equal the temperature at which the outlet enthalpy, summed "
             "phase by phase over all liquid and solid mass, equals the total "
             "inlet enthalpy.")
EQUATION = (r"\sum_{k} m^{L}_{k}\,\hat h_L(T_k,\mathbf w_k) + m^{S}\,\hat h_S(T_{slu})"
            r" = \Big(\sum_k m^{L}_{k}\Big)\hat h_L(T_{out},\mathbf w_{out}) + m^{S}\,\hat h_S(T_{out}),"
            r"\quad \mathbf w_{out}=\frac{\sum_k m^L_k \mathbf w_k}{\sum_k m^L_k}")
SYMBOLS = ("m^L_k: liquid mass of inlet k [kg]; m^S: solid mass carried by the slurry [kg]; "
           "T_k: inlet temperature [K]; T_slu: slurry temperature [K]; T_out: adiabatic outlet temperature [K]; "
           "w_k, w_out: liquid species mass fractions [-]; "
           "\\hat h_L(T,w) = \\sum_i w_i (1000/M_i) \\int_{T_ref}^{T} c_{p,i}^{L}(T') dT' [J/kg]; "
           "\\hat h_S(T) = (1000/M_A) c_{p,A}^{S} (T - T_ref) [J/kg] for pure solid A; "
           "M_i: molar mass [g/mol]; c_p: molar heat capacity [J/mol/K]; T_ref = 298.15 K")
ASSUMPTIONS = [
    "Adiabatic, isobaric batch mixing with no shaft work",
    "No dissolution or crystallization during mixing (solid mass and liquid composition only mix)",
    "Ideal liquid mixture: no excess enthalpy of mixing, so specific enthalpy is mass-fraction weighted",
    "Pure-component heat capacities are taken from tests/Flowsheet/data/compound_database.json (molar polynomials in T)",
    "Solid is pure species A with constant molar cp; the trace eps mass fractions PharmaPy puts on the other solid species are negligible",
    "Each inlet is internally at thermal equilibrium (liquid and solid of the slurry at the same T)",
]
REFERENCE = ("Felder & Rousseau, Elementary Principles of Chemical Processes, "
             "energy balances on nonreactive processes (adiabatic mixing)")
# Newton (scipy secant) default absolute tol is ~1.5e-8 K, which is ~3e-10 of the
# 60 K temperature span. The trapezoid-vs-rectangle inconsistency in the outlet CSD
# is below 1e-9 because the Gaussian CSD vanishes at the grid ends. 1e-6 leaves a
# wide margin, while weighting by liquid mass only shifts T by about 1e-2 of the span.
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from scipy.optimize import brentq
    from PharmaPy.Phases import LiquidPhase, SolidPhase
    from PharmaPy.MixedPhases import Slurry
    from PharmaPy.Containers import Mixer

    path = "tests/Flowsheet/data/compound_database.json"

    # ---- independent thermodynamics straight from the database
    with open(path) as f:
        db = json.load(f)
    names = list(db.keys())  # A, B, C, D, solvent
    mw = np.array([db[n]["mw"] for n in names], dtype=float)  # g/mol
    cpl = [np.array(db[n]["cp_liq"], dtype=float) for n in names]  # J/mol/K poly
    cps_A = float(db["A"]["cp_solid"][0])  # J/mol/K
    t_ref = 298.15

    def h_liq(temp, w):  # J/kg
        out = 0.0
        for i in range(len(names)):
            k = np.arange(len(cpl[i])) + 1
            integ = np.sum(cpl[i] / k * (temp**k - t_ref**k))  # J/mol
            out += w[i] * integ * 1000.0 / mw[i]
        return out

    def h_sol(temp):  # J/kg, pure A
        return cps_A * 1000.0 / mw[0] * (temp - t_ref)

    # ---- inlet definitions
    t_liq, t_slu = 285.0, 345.0
    m_liq_in = 1.5
    w_liq_in = np.array([0.0, 0.0, 0.0, 0.0, 1.0])
    m_liq_slu = 1.0
    w_liq_slu = np.array([0.1, 0.0, 0.0, 0.0, 0.9])

    x = np.linspace(10.0, 400.0, 80)  # um
    n = 2.5e5 * np.exp(-0.5 * ((x - 200.0) / 30.0) ** 2)  # #/um

    liquid_in = LiquidPhase(path, temp=t_liq, mass=m_liq_in, mass_frac=w_liq_in)

    liq_s = LiquidPhase(path, temp=t_slu, mass=m_liq_slu, mass_frac=w_liq_slu)
    sol_s = SolidPhase(path, temp=t_slu, mass_frac=[1.0, 0.0, 0.0, 0.0, 0.0],
                       x_distrib=x, distrib=n)
    slurry = Slurry()
    slurry.Phases = (liq_s, sol_s)
    m_sol = float(slurry.Solid_1.mass)  # inlet solid inventory [kg]

    mixer = Mixer()
    mixer.Inlets = [liquid_in, slurry]
    u_in, ind_sol = mixer.get_inputs_solids()
    out = mixer.balances_solids(u_in, ind_sol)
    t_code = float(np.asarray(out[4]).ravel()[0])

    # ---- expected outlet temperature from the total enthalpy balance
    m_liq_tot = m_liq_in + m_liq_slu
    w_out = (m_liq_in * w_liq_in + m_liq_slu * w_liq_slu) / m_liq_tot
    e_in = (m_liq_in * h_liq(t_liq, w_liq_in) + m_liq_slu * h_liq(t_slu, w_liq_slu)
            + m_sol * h_sol(t_slu))

    def f(temp):
        return m_liq_tot * h_liq(temp, w_out) + m_sol * h_sol(temp) - e_in

    t_exp = brentq(f, 200.0, 500.0, xtol=1e-12, rtol=1e-14)

    return abs(t_code - t_exp) / abs(t_slu - t_liq)

```
</details>


### i25_c2: For adiabatic mixing with no phase change, if all inlet phases begin at the same temperature, the mixed outlet remains at that temperature, provided the mixture enthalpy is additive on the phase-mass basis.

**Statement.** Adiabatically mixing a liquid charge and a slurry that are already at the same temperature T0 must give an outlet at exactly T0, whatever the compositions and the solid loading.

$$
T_k = T_0\ \forall k \;\Rightarrow\; T_{out} = T_0
$$

**Symbols.** T_k: temperature of inlet k (pure liquid charge and slurry) [K]; T_0: common inlet temperature, 330 K here [K]; T_out: Mixer adiabatic outlet temperature [K]

**Assumptions.**
- Adiabatic, isobaric batch mixing with no shaft work
- No phase change, dissolution or crystallization on mixing
- Ideal liquid mixture (zero excess enthalpy), so specific enthalpy is linear in mass fractions and the phase-mass-weighted outlet enthalpy at T0 equals the total inlet enthalpy
- Total mass (liquid plus solid) is conserved
- T0 differs from the enthalpy reference temperature 298.15 K, so the specific enthalpies are nonzero and the check is non-trivial

**Code under test.** PharmaPy/Containers.py: Mixer.get_inputs_solids, Mixer.balances_solids, Mixer.energy_balance; Slurry.getEnthalpy and phase enthalpy methods. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The check compares the computed outlet temperature to the independently specified common inlet temperature. The input temperature is away from the enthalpy reference, so omitted or misweighted phase enthalpy can move the outlet from T0. Its tolerance corresponds to about 3.3e-6 K, comfortably above the stated root-solver absolute tolerance while still detecting meaningful temperature shifts.

**Problems noted.**
- Only one composition and solid loading are exercised, despite the statement's broader 'whatever' wording.
- The result relies on the model's ideal-mixture enthalpy assumption and on both slurry phases having the same temperature.

**Execution.** crashes before the fix, holds after (inspect). Pre: error (TypeError: Slurry.getEnthalpy() got an unexpected keyword argument 'mass_frac'); post: pass (2.96e-09).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics, first-law energy balance for ideal-solution mixing

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 0
KIND = "metamorphic"
STATEMENT = ("Adiabatically mixing a liquid charge and a slurry that are already "
             "at the same temperature T0 must give an outlet at exactly T0, "
             "whatever the compositions and the solid loading.")
EQUATION = r"T_k = T_0\ \forall k \;\Rightarrow\; T_{out} = T_0"
SYMBOLS = ("T_k: temperature of inlet k (pure liquid charge and slurry) [K]; "
           "T_0: common inlet temperature, 330 K here [K]; T_out: Mixer adiabatic outlet temperature [K]")
ASSUMPTIONS = [
    "Adiabatic, isobaric batch mixing with no shaft work",
    "No phase change, dissolution or crystallization on mixing",
    "Ideal liquid mixture (zero excess enthalpy), so specific enthalpy is linear in mass fractions and the phase-mass-weighted outlet enthalpy at T0 equals the total inlet enthalpy",
    "Total mass (liquid plus solid) is conserved",
    "T0 differs from the enthalpy reference temperature 298.15 K, so the specific enthalpies are nonzero and the check is non-trivial",
]
REFERENCE = ("Smith, Van Ness & Abbott, Introduction to Chemical Engineering "
             "Thermodynamics, first-law energy balance for ideal-solution mixing")
# Newton/secant default tolerance ~1.5e-8 K gives a relative error < 5e-11 at 330 K.
# Outlet CSD discretization inconsistencies are < 1e-9 in the solid fraction.
# Weighting by liquid mass only (instead of total mass) moves T_out by roughly
# 1e-3 to 1e-2 relative, so 1e-8 separates the two cleanly.
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import LiquidPhase, SolidPhase
    from PharmaPy.MixedPhases import Slurry
    from PharmaPy.Containers import Mixer

    path = "tests/Flowsheet/data/compound_database.json"
    t0 = 330.0

    x = np.linspace(10.0, 400.0, 80)  # um
    n = 4.0e5 * np.exp(-0.5 * ((x - 220.0) / 35.0) ** 2)  # #/um

    liquid_in = LiquidPhase(path, temp=t0, mass=1.2,
                            mass_frac=[0.0, 0.0, 0.0, 0.0, 1.0])

    liq_s = LiquidPhase(path, temp=t0, mass=0.8,
                        mass_frac=[0.15, 0.0, 0.05, 0.0, 0.8])
    sol_s = SolidPhase(path, temp=t0, mass_frac=[1.0, 0.0, 0.0, 0.0, 0.0],
                       x_distrib=x, distrib=n)
    slurry = Slurry()
    slurry.Phases = (liq_s, sol_s)

    mixer = Mixer()
    mixer.Inlets = [liquid_in, slurry]
    u_in, ind_sol = mixer.get_inputs_solids()
    out = mixer.balances_solids(u_in, ind_sol)
    t_code = float(np.asarray(out[4]).ravel()[0])

    return abs(t_code - t0) / t0

```
</details>


### i25_c3: Scaling every batch inlet inventory by the same positive factor while holding intensive states fixed preserves the adiabatic outlet temperature and scales outlet phase inventories by that factor.

**Statement.** Scaling every extensive inlet amount (liquid masses and the slurry particle-number distribution, hence the solid mass) by the same factor must leave the adiabatic Mixer outlet temperature unchanged and scale the outlet liquid and solid masses by that factor.

$$
T_{out}(\lambda m^L_k, \lambda m^S) = T_{out}(m^L_k, m^S),\qquad M^{L,S}_{out}(\lambda\,\cdot) = \lambda\, M^{L,S}_{out}(\cdot)
$$

**Symbols.** lambda: scale factor applied to all extensive inlet amounts, 3 here [-]; m^L_k: liquid mass of inlet k [kg]; m^S: slurry solid mass [kg], scaled by scaling the number distribution n(x) [#/um]; T_out: adiabatic outlet temperature [K]; M^L_out, M^S_out: outlet liquid and solid masses [kg]

**Assumptions.**
- Adiabatic batch mixing; the energy balance is homogeneous of degree one in the inlet amounts
- Temperatures and compositions (intensive variables) are held fixed while the amounts are scaled
- No phase change, dissolution or crystallization on mixing
- Solid mass is proportional to the third moment of the number distribution (SolidPhase built with mass=0)

**Code under test.** PharmaPy/Containers.py: Mixer.get_inputs_solids, Mixer.balances_solids, Mixer.energy_balance; SolidPhase distribution-to-mass construction. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The two runs use related but distinct inlet inventories: the second scales liquid masses and the particle-number distribution together. Energy and material balances are homogeneous in these amounts, so temperature should remain fixed while outlet masses scale. This can expose failures of extensive scaling or output material balances; it does not depend on a particular independent quadrature convention because the same grid and distribution convention are used in both runs.

**Problems noted.**
- A scale-invariant enthalpy-basis error can still pass the temperature relation, so this check does not replace an absolute energy-balance oracle.
- The check uses one scale factor, one fixed particle-size grid, and one batch composition.

**Execution.** crashes before the fix, holds after (inspect). Pre: error (TypeError: Slurry.getEnthalpy() got an unexpected keyword argument 'mass_frac'); post: pass (1.03e-15).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Callen, Thermodynamics and an Introduction to Thermostatistics: first-order homogeneity of extensive variables

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 0
KIND = "metamorphic"
STATEMENT = ("Scaling every extensive inlet amount (liquid masses and the slurry "
             "particle-number distribution, hence the solid mass) by the same "
             "factor must leave the adiabatic Mixer outlet temperature unchanged "
             "and scale the outlet liquid and solid masses by that factor.")
EQUATION = (r"T_{out}(\lambda m^L_k, \lambda m^S) = T_{out}(m^L_k, m^S),\qquad "
            r"M^{L,S}_{out}(\lambda\,\cdot) = \lambda\, M^{L,S}_{out}(\cdot)")
SYMBOLS = ("lambda: scale factor applied to all extensive inlet amounts, 3 here [-]; "
           "m^L_k: liquid mass of inlet k [kg]; m^S: slurry solid mass [kg], scaled by scaling the number distribution n(x) [#/um]; "
           "T_out: adiabatic outlet temperature [K]; M^L_out, M^S_out: outlet liquid and solid masses [kg]")
ASSUMPTIONS = [
    "Adiabatic batch mixing; the energy balance is homogeneous of degree one in the inlet amounts",
    "Temperatures and compositions (intensive variables) are held fixed while the amounts are scaled",
    "No phase change, dissolution or crystallization on mixing",
    "Solid mass is proportional to the third moment of the number distribution (SolidPhase built with mass=0)",
]
REFERENCE = ("Callen, Thermodynamics and an Introduction to Thermostatistics: "
             "first-order homogeneity of extensive variables")
# Both runs solve the same scalar root with scipy secant (abs tol ~1.5e-8 K),
# which is ~3e-10 of the 55 K span. Masses are algebraic (round-off ~1e-15).
# 1e-6 covers solver noise; a basis mismatch between inlet and outlet enthalpies
# (e.g. J/m^3 vs J/kg) changes T_out with scale far above this.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import LiquidPhase, SolidPhase
    from PharmaPy.MixedPhases import Slurry
    from PharmaPy.Containers import Mixer

    path = "tests/Flowsheet/data/compound_database.json"
    t_liq, t_slu = 350.0, 295.0  # hot liquid, cold slurry
    x = np.linspace(10.0, 400.0, 80)  # um
    n_base = 3.0e5 * np.exp(-0.5 * ((x - 180.0) / 28.0) ** 2)  # #/um

    def run(lam):
        liquid_in = LiquidPhase(path, temp=t_liq, mass=1.0 * lam,
                                mass_frac=[0.0, 0.0, 0.0, 0.05, 0.95])
        liq_s = LiquidPhase(path, temp=t_slu, mass=1.4 * lam,
                            mass_frac=[0.1, 0.0, 0.0, 0.0, 0.9])
        sol_s = SolidPhase(path, temp=t_slu,
                           mass_frac=[1.0, 0.0, 0.0, 0.0, 0.0],
                           x_distrib=x, distrib=n_base * lam)
        slurry = Slurry()
        slurry.Phases = (liq_s, sol_s)

        mixer = Mixer()
        mixer.Inlets = [liquid_in, slurry]
        u_in, ind_sol = mixer.get_inputs_solids()
        out = mixer.balances_solids(u_in, ind_sol)
        m_liq = float(np.asarray(out[0]).ravel()[0])
        m_sol = float(np.asarray(out[1]).ravel()[0])
        temp = float(np.asarray(out[4]).ravel()[0])
        return m_liq, m_sol, temp

    lam = 3.0
    ml1, ms1, t1 = run(1.0)
    ml3, ms3, t3 = run(lam)

    r_temp = abs(t3 - t1) / abs(t_liq - t_slu)
    r_liq = abs(ml3 - lam * ml1) / max(abs(lam * ml1), 1e-300)
    r_sol = abs(ms3 - lam * ms1) / max(abs(lam * ms1), 1e-300)
    return max(r_temp, r_liq, r_sol)

```
</details>


## #29: High: [SolidLiquidSep] Deliquoring species advection is non-conservative

Category: conservation · touched: `PharmaPy/SolidLiquidSep.py` · pre `3148769c73` → post `8dfb934413`


### i29_c1: The semi-discrete liquid-held concentration inventory changes only by the net solute flux at the cake boundaries. With zero inlet flux and outlet upwinding, the rate is the negative outlet flux times the last-cell concentration.

**Statement.** In the semi-discrete deliquoring balance, the rate of change of the total solute held in the cake liquid equals minus the solute carried out through the outlet face by the outflowing liquid (no solute enters through the gas-side inlet face).

$$
\sum_{i}\Delta z_i\,\frac{d(S_i C_{i,k})}{d\theta} = -(1-S_\infty)\,q_{N+1/2}\,C_{N,k},\qquad q_{N+1/2} = -\sum_i \Delta z_i \frac{dS^*_i}{d\theta},\qquad S_i = S^*_i(1-S_\infty)+S_\infty
$$

**Symbols.** S_i: true liquid saturation of cell i [-]; S^*_i: reduced saturation (solver state) [-]; S_\infty: irreducible saturation [-]; C_{i,k}: reduced concentration of species k in cell i (affine image of mass concentration, kg/m^3, so conservation is preserved) [-]; \Delta z_i: reduced cell width [-]; \theta: reduced time [-]; q_{N+1/2}: reduced liquid flux through the outlet face, obtained from the liquid balance with zero inlet flux [-]; C_{N,k}: concentration in the last (outlet) cell [-].

**Assumptions.**
- Solute is passive (no reaction, adsorption or evaporation) and moves only with the liquid.
- No liquid and no solute enter through the gas inlet face z = 0.
- Liquid flows toward the outlet at the outlet face, so outflowing liquid has the composition of the last cell (outflow boundary).
- Liquid volume per cell is proportional to porosity * S_i * Delta z_i with constant porosity.
- Reduced concentration C* = (C - Cmean)/(rho_j - Cmean) is affine in C with constant coefficients, so the balance holds in C*.

**Code under test.** PharmaPy/SolidLiquidSep.py: DeliquoringStep.material_balance, called with manually configured sat_inf, p_thresh, p_gas, and delta_z; the test reconstructs the returned interleaved saturation and concentration derivatives and checks the summed inventory balance. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The candidate independently reconstructs the inventory derivative by the product rule, S dC/dθ + C dS/dθ, then compares its spatial sum with the boundary flux. The zero inlet flux and outlet upwind value make the stated closure the finite-volume conservation identity for the patched balance. The outlet flux reconstruction follows from the saturation balance and zero inlet flux.

**Problems noted.**
- The test uses synthetic reduced concentrations, including negative values; this is algebraically valid for an affine reduced variable but is not a physically realizable nonnegative mass concentration field.
- The law relies on the stated zero-inlet-flux and outflow-boundary assumptions; it does not establish conservation for nonzero inlet flux or flow reversal.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (4.01); post: pass (3.67e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Wakeman, R. J. deliquoring theory as used in Destro et al. (2021), Chem. Eng. Sci. 244, 116803; finite-volume conservation: LeVeque, Finite Volume Methods for Hyperbolic Problems (2002)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 29
KIND = "balance_closure"
STATEMENT = ("In the semi-discrete deliquoring balance, the rate of change of the total solute "
             "held in the cake liquid equals minus the solute carried out through the outlet "
             "face by the outflowing liquid (no solute enters through the gas-side inlet face).")
EQUATION = (r"\sum_{i}\Delta z_i\,\frac{d(S_i C_{i,k})}{d\theta}"
            r" = -(1-S_\infty)\,q_{N+1/2}\,C_{N,k},\qquad"
            r" q_{N+1/2} = -\sum_i \Delta z_i \frac{dS^*_i}{d\theta},\qquad S_i = S^*_i(1-S_\infty)+S_\infty")
SYMBOLS = ("S_i: true liquid saturation of cell i [-]; S^*_i: reduced saturation (solver state) [-]; "
           "S_\\infty: irreducible saturation [-]; C_{i,k}: reduced concentration of species k in cell i "
           "(affine image of mass concentration, kg/m^3, so conservation is preserved) [-]; "
           "\\Delta z_i: reduced cell width [-]; \\theta: reduced time [-]; "
           "q_{N+1/2}: reduced liquid flux through the outlet face, obtained from the liquid balance with zero inlet flux [-]; "
           "C_{N,k}: concentration in the last (outlet) cell [-].")
ASSUMPTIONS = [
    "Solute is passive (no reaction, adsorption or evaporation) and moves only with the liquid.",
    "No liquid and no solute enter through the gas inlet face z = 0.",
    "Liquid flows toward the outlet at the outlet face, so outflowing liquid has the composition of the last cell (outflow boundary).",
    "Liquid volume per cell is proportional to porosity * S_i * Delta z_i with constant porosity.",
    "Reduced concentration C* = (C - Cmean)/(rho_j - Cmean) is affine in C with constant coefficients, so the balance holds in C*.",
]
REFERENCE = ("Wakeman, R. J. deliquoring theory as used in Destro et al. (2021), Chem. Eng. Sci. 244, 116803; "
             "finite-volume conservation: LeVeque, Finite Volume Methods for Hyperbolic Problems (2002)")
# Pure algebra on O(1-100) numbers with ~10 cells: roundoff is ~1e-13 relative; 1e-8 separates
# that from a nonconservative scheme (defect is O(1) relative).
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.SolidLiquidSep import DeliquoringStep

    worst = 0.0
    cases = [
        (0.15, np.array([0.0, 0.12, 0.3, 0.45, 0.7, 1.0]),
         np.array([0.9, 0.55, 0.75, 0.4, 0.85]),
         np.array([[0.8, -0.3], [0.1, 0.5], [0.6, -0.9], [-0.2, 0.2], [0.4, 0.7]])),
        (0.3, np.array([0.0, 0.2, 0.25, 0.5, 0.8, 0.9, 1.0]),
         np.array([0.45, 0.95, 0.6, 0.7, 0.5, 0.88]),
         np.array([[0.0, 1.0], [0.9, -0.5], [0.2, 0.3], [-0.6, 0.1], [0.5, 0.8], [0.1, -0.4]])),
    ]
    for sinf, z, s, c in cases:
        n = len(s)
        st = DeliquoringStep(num_nodes=n)
        st.sat_inf = sinf
        st.p_thresh = 5000.0  # Pa
        st.p_gas = np.linspace(101325.0 + 1.0e5, 101325.0, n + 1)  # Pa, decreasing to outlet
        st.delta_z = np.diff(z)

        out = np.asarray(st.material_balance(0.0, s.copy(), c.copy()), dtype=float)
        out = out.reshape(n, c.shape[1] + 1)
        dsat = out[:, 0]
        dconc = out[:, 1:]

        S = s * (1 - sinf) + sinf
        dz = st.delta_z
        q_out = -np.sum(dz * dsat)  # liquid balance, zero inlet flux

        lhs = np.sum(dz[:, None] * (S[:, None] * dconc
                                    + (1 - sinf) * c * dsat[:, None]), axis=0)
        expected = -(1 - sinf) * q_out * c[-1]
        scale = max((1 - sinf) * abs(q_out) * np.max(np.abs(c)), 1e-300)
        worst = max(worst, float(np.max(np.abs(lhs - expected)) / scale))
    return worst

```
</details>


### i29_c2: For positive face liquid flux, first-order upwinding carries the upstream cell concentration at each downstream face; at the outlet it carries the last cell concentration. The stated flux-recursion form is consistent with the conservative balance, but the candidate's definition of F has an incompatible scale.

**Statement.** Each cell's solute balance must be in flux form with the same liquid face flux as the saturation balance: the face concentration implied by successive cell balances must lie between the two adjacent cell concentrations at interior faces and equal the last cell's concentration at the outlet face.

$$
F_{1/2}=0,\; F_{i+1/2}=F_{i-1/2}-\Delta z_i\Big(\tfrac{S_i}{1-S_\infty}\tfrac{dC_{i,k}}{d\theta}+C_{i,k}\tfrac{dS^*_i}{d\theta}\Big),\; q_{i+1/2}=q_{i-1/2}-\Delta z_i\tfrac{dS^*_i}{d\theta},\; \hat C_{i+1/2}=F_{i+1/2}/q_{i+1/2}\in[\min(C_i,C_{i+1}),\max(C_i,C_{i+1})],\; \hat C_{N+1/2}=C_N
$$

**Symbols.** F_{i+1/2}: reduced solute flux through the face downstream of cell i, divided by (1-S_inf) [-]; q_{i+1/2}: reduced liquid flux through that face [-] (q_{1/2}=0); \hat C_{i+1/2}: concentration carried across that face [-]; S_i = S^*_i(1-S_inf)+S_inf true saturation [-]; S^*_i reduced saturation [-]; C_{i,k} reduced concentration [-]; \Delta z_i reduced cell width [-]; \theta reduced time [-].

**Assumptions.**
- Solute is passive and advected only by the liquid; no dispersion term in the model.
- No liquid or solute crosses the inlet face z = 0.
- All liquid face fluxes are positive (toward the outlet) for the chosen state, so the carried concentration must be a monotone (convex) combination of the adjacent cells (first-order upwind gives the upstream cell exactly).
- At the outlet, outflowing liquid has the composition of the last cell.
- Reduced concentration is an affine image of mass concentration, preserving flux form and bounds.

**Code under test.** PharmaPy/SolidLiquidSep.py: DeliquoringStep.material_balance; the candidate reconstructs face fluxes from the returned derivatives and checks their implied concentrations against adjacent-cell bounds. (exercises the change: yes)

**Kind** bounds; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **wrong**, high confidence. The code's solute face flux is q times the face concentration, so its concentration ratio to q is the upwind donor concentration, which is the upstream cell for these positive-flux cases. However, the candidate defines F as the solute flux divided by (1-S_∞) while its recurrence, residual calculation, and concentration bounds use the unscaled solute flux. With the stated definition, F/q is scaled by 1/(1-S_∞), so the claimed concentration bounds and outlet equality are inconsistent.

**Problems noted.**
- The symbols define F as solute flux divided by (1-S_∞), but the recurrence and code-under-test quantity use the unscaled flux q C. This scaling mismatch invalidates the stated bound check.
- The fixtures contain negative reduced concentrations; that is compatible with an affine reduced variable, but the result should not be interpreted as bounds on nonnegative physical concentrations.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (16.8); post: pass (2.16e-15).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). LeVeque, Finite Volume Methods for Hyperbolic Problems (2002), conservative upwind/monotone schemes

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 29
KIND = "bounds"
STATEMENT = ("Each cell's solute balance must be in flux form with the same liquid face flux as the "
             "saturation balance: the face concentration implied by successive cell balances must "
             "lie between the two adjacent cell concentrations at interior faces and equal the last "
             "cell's concentration at the outlet face.")
EQUATION = (r"F_{1/2}=0,\; F_{i+1/2}=F_{i-1/2}-\Delta z_i\Big(\tfrac{S_i}{1-S_\infty}\tfrac{dC_{i,k}}{d\theta}"
            r"+C_{i,k}\tfrac{dS^*_i}{d\theta}\Big),\; q_{i+1/2}=q_{i-1/2}-\Delta z_i\tfrac{dS^*_i}{d\theta},\;"
            r" \hat C_{i+1/2}=F_{i+1/2}/q_{i+1/2}\in[\min(C_i,C_{i+1}),\max(C_i,C_{i+1})],\; \hat C_{N+1/2}=C_N")
SYMBOLS = ("F_{i+1/2}: reduced solute flux through the face downstream of cell i, divided by (1-S_inf) [-]; "
           "q_{i+1/2}: reduced liquid flux through that face [-] (q_{1/2}=0); "
           "\\hat C_{i+1/2}: concentration carried across that face [-]; S_i = S^*_i(1-S_inf)+S_inf true saturation [-]; "
           "S^*_i reduced saturation [-]; C_{i,k} reduced concentration [-]; \\Delta z_i reduced cell width [-]; "
           "\\theta reduced time [-].")
ASSUMPTIONS = [
    "Solute is passive and advected only by the liquid; no dispersion term in the model.",
    "No liquid or solute crosses the inlet face z = 0.",
    "All liquid face fluxes are positive (toward the outlet) for the chosen state, so the carried concentration must be a monotone (convex) combination of the adjacent cells (first-order upwind gives the upstream cell exactly).",
    "At the outlet, outflowing liquid has the composition of the last cell.",
    "Reduced concentration is an affine image of mass concentration, preserving flux form and bounds.",
]
REFERENCE = "LeVeque, Finite Volume Methods for Hyperbolic Problems (2002), conservative upwind/monotone schemes"
# Algebraic recursion over <=6 cells; roundoff ~1e-13 relative to the concentration range.
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.SolidLiquidSep import DeliquoringStep

    worst = 0.0
    cases = [
        (0.15, np.array([0.0, 0.12, 0.3, 0.45, 0.7, 1.0]),
         np.array([0.9, 0.55, 0.75, 0.4, 0.85]),
         np.array([[0.8, -0.3], [0.1, 0.5], [0.6, -0.9], [-0.2, 0.2], [0.4, 0.7]])),
        (0.3, np.array([0.0, 0.2, 0.25, 0.5, 0.8, 0.9, 1.0]),
         np.array([0.45, 0.95, 0.6, 0.7, 0.5, 0.88]),
         np.array([[0.0, 1.0], [0.9, -0.5], [0.2, 0.3], [-0.6, 0.1], [0.5, 0.8], [0.1, -0.4]])),
    ]
    for sinf, z, s, c in cases:
        n, ns = c.shape
        st = DeliquoringStep(num_nodes=n)
        st.sat_inf = sinf
        st.p_thresh = 5000.0  # Pa
        st.p_gas = np.linspace(101325.0 + 1.0e5, 101325.0, n + 1)  # Pa
        st.delta_z = np.diff(z)

        out = np.asarray(st.material_balance(0.0, s.copy(), c.copy()), dtype=float)
        out = out.reshape(n, ns + 1)
        dsat = out[:, 0]
        dconc = out[:, 1:]
        S = s * (1 - sinf) + sinf
        dz = st.delta_z

        q = np.zeros(n + 1)
        F = np.zeros((n + 1, ns))
        for i in range(n):
            q[i + 1] = q[i] - dz[i] * dsat[i]
            F[i + 1] = F[i] - dz[i] * (S[i] / (1 - sinf) * dconc[i] + c[i] * dsat[i])

        if np.any(q[1:] <= 0):
            return float('inf')  # configuration meant to have outflow at every face

        crange = max(np.max(c) - np.min(c), 1e-300)
        for i in range(n):
            cf = F[i + 1] / q[i + 1]
            if i < n - 1:
                lo = np.minimum(c[i], c[i + 1])
                hi = np.maximum(c[i], c[i + 1])
                viol = np.maximum(lo - cf, 0.0) + np.maximum(cf - hi, 0.0)
            else:
                viol = np.abs(cf - c[-1])
            worst = max(worst, float(np.max(viol)) / crange)
    return worst

```
</details>


### i29_c3: For passive solute transport with concentration-independent liquid flow, the concentration equation is linear: adding a spatially uniform concentration offset leaves concentration rates unchanged, scaling concentrations scales their rates, a uniform composition remains uniform, and saturation rates do not depend on concentration.

**Statement.** Passive solute transport is linear in concentration: shifting all reduced concentrations by a constant leaves their rates unchanged, scaling them scales the rates, a spatially uniform liquid composition stays unchanged while draining, and liquid (saturation) transport is independent of solute concentration.

$$
\dot C(S^*,C+\kappa)=\dot C(S^*,C),\quad \dot C(S^*,\lambda C)=\lambda\dot C(S^*,C),\quad \dot C(S^*,C_0\mathbf 1)=0,\quad \dot S^*(S^*,C)=\dot S^*(S^*,C')
$$

**Symbols.** \dot C: d(reduced concentration)/d(theta) per cell and species [-]; \dot S^*: d(reduced saturation)/d(theta) [-]; S^*: reduced saturation field [-]; C: reduced concentration field [-]; \kappa: constant shift per species [-]; \lambda: scalar factor [-]; C_0: uniform concentration per species [-].

**Assumptions.**
- Solute is a passive tracer in the liquid: no reaction, no adsorption, no concentration dependence of liquid properties within one RHS call.
- Transport equation d(S C)/dt = -d(q C)/dz is linear homogeneous in C, and the liquid balance alone gives sum of face-flux differences = dS/dt, so constants are preserved.
- Reduced concentration is an affine image of mass concentration with constant coefficients.
- Inlet boundary carries no liquid, so its concentration value does not affect the cake.

**Code under test.** PharmaPy/SolidLiquidSep.py: DeliquoringStep.material_balance, called repeatedly at the same saturation field with shifted, scaled, and spatially uniform concentration fields. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. These are valid metamorphic consequences of the linear passive-solute balance and the concentration-independent saturation balance. The cases alter the inputs, and a concentration-dependent transport error, failure to preserve uniform composition, or accidental coupling from concentration into saturation can violate the asserted relations.

**Problems noted.**
- These relations do not directly test inventory conservation: a nonconservative concentration discretization can still be linear, preserve uniform composition, and leave saturation independent of concentration.
- The input includes negative reduced concentrations, which are algebraically valid for the affine reduced variable but are not physical mass concentrations.

**Execution.** did not trigger (holds before and after). Pre: pass (4.89e-17); post: pass (3.34e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). LeVeque, Finite Volume Methods for Hyperbolic Problems (2002); Destro et al. (2021), Chem. Eng. Sci. 244, 116803

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 29
KIND = "metamorphic"
STATEMENT = ("Passive solute transport is linear in concentration: shifting all reduced concentrations "
             "by a constant leaves their rates unchanged, scaling them scales the rates, a spatially "
             "uniform liquid composition stays unchanged while draining, and liquid (saturation) "
             "transport is independent of solute concentration.")
EQUATION = (r"\dot C(S^*,C+\kappa)=\dot C(S^*,C),\quad \dot C(S^*,\lambda C)=\lambda\dot C(S^*,C),\quad"
            r" \dot C(S^*,C_0\mathbf 1)=0,\quad \dot S^*(S^*,C)=\dot S^*(S^*,C')")
SYMBOLS = ("\\dot C: d(reduced concentration)/d(theta) per cell and species [-]; \\dot S^*: d(reduced saturation)/d(theta) [-]; "
           "S^*: reduced saturation field [-]; C: reduced concentration field [-]; \\kappa: constant shift per species [-]; "
           "\\lambda: scalar factor [-]; C_0: uniform concentration per species [-].")
ASSUMPTIONS = [
    "Solute is a passive tracer in the liquid: no reaction, no adsorption, no concentration dependence of liquid properties within one RHS call.",
    "Transport equation d(S C)/dt = -d(q C)/dz is linear homogeneous in C, and the liquid balance alone gives sum of face-flux differences = dS/dt, so constants are preserved.",
    "Reduced concentration is an affine image of mass concentration with constant coefficients.",
    "Inlet boundary carries no liquid, so its concentration value does not affect the cake.",
]
REFERENCE = "LeVeque, Finite Volume Methods for Hyperbolic Problems (2002); Destro et al. (2021), Chem. Eng. Sci. 244, 116803"
# Algebraic comparisons of identical-size RHS evaluations; roundoff ~1e-13 relative.
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.SolidLiquidSep import DeliquoringStep

    sinf = 0.2
    z = np.array([0.0, 0.12, 0.3, 0.45, 0.7, 1.0])
    s = np.array([0.9, 0.55, 0.75, 0.4, 0.85])
    c = np.array([[0.8, -0.3], [0.1, 0.5], [0.6, -0.9], [-0.2, 0.2], [0.4, 0.7]])
    n, ns = c.shape

    st = DeliquoringStep(num_nodes=n)
    st.sat_inf = sinf
    st.p_thresh = 5000.0  # Pa
    st.p_gas = np.linspace(101325.0 + 1.0e5, 101325.0, n + 1)  # Pa
    st.delta_z = np.diff(z)

    def rhs(cc):
        out = np.asarray(st.material_balance(0.0, s.copy(), np.array(cc, dtype=float)),
                         dtype=float).reshape(n, ns + 1)
        return out[:, 0], out[:, 1:]

    ds0, dc0 = rhs(c)
    S = s * (1 - sinf) + sinf
    ref_c = max(np.max(np.abs(dc0)), 1e-300)
    ref_s = max(np.max(np.abs(ds0)), 1e-300)

    res = []
    kappa = np.array([0.37, -1.25])
    ds1, dc1 = rhs(c + kappa)
    res.append(np.max(np.abs(dc1 - dc0)) / ref_c)
    res.append(np.max(np.abs(ds1 - ds0)) / ref_s)

    lam = 2.5
    ds2, dc2 = rhs(lam * c)
    res.append(np.max(np.abs(dc2 - lam * dc0)) / (lam * ref_c))
    res.append(np.max(np.abs(ds2 - ds0)) / ref_s)

    c_uni = np.tile(np.array([0.6, -0.4]), (n, 1))
    ds3, dc3 = rhs(c_uni)
    scale_uni = max((1 - sinf) * np.max(np.abs(ds0)) * np.max(np.abs(c_uni)) / np.min(S), 1e-300)
    res.append(np.max(np.abs(dc3)) / scale_uni)
    res.append(np.max(np.abs(ds3 - ds0)) / ref_s)

    return float(max(res))

```
</details>


## #30: High: [DynamicExtraction] Stage equilibrium relation is not normalized

Category: conservation · touched: `PharmaPy/DynamicExtraction.py` · pre `91f829dead` → post `f5d7b277f0`


### i30_c1: Each liquid-phase composition sums to one on every stage.

**Statement.** At steady state of the staged constant-flow extractor, the light- and heavy-phase mole fractions on every stage must each sum to one (phase normalization).

$$
\sum_{i=1}^{n} x_{ij} = 1,\quad \sum_{i=1}^{n} y_{ij} = 1\quad \forall j=1..N
$$

**Symbols.** x_{ij}: light-phase mole fraction of species i on stage j [-]; y_{ij}: heavy-phase mole fraction of species i on stage j [-]; n: number of species [-]; N: number of stages [-]

**Assumptions.**
- Steady state: material_balances residuals (di_sdot=None, so they are rates) are driven to zero
- Constant, composition-independent distribution coefficients K_i supplied through k_fun
- Stage efficiency eff = 1
- Inlet compositions are normalized; interstage flows fixed at inlet values (model assumption)

**Code under test.** PharmaPy/DynamicExtraction.py: DynamicExtractor.get_augmented_arrays and material_balances (exercises the change: yes)

**Kind** bounds; **tolerance** 1e-07 (relative).

**Reviewer** (codex:gpt-6-luna): **wrong**, medium confidence. Phase normalization is a physical requirement, and the returned metric directly compares each phase sum with one. However, the root function concatenates material-balance residuals in 1/s with equilibrium residuals that are dimensionless, then uses their unscaled maximum as a convergence gate. That makes solver acceptance dependent on an arbitrary mixture of units and can reject a valid solution or accept an inadequately solved one.

**Problems noted.**
- The solver residual combines rates [1/s] and dimensionless equilibrium residuals without scaling; the convergence threshold is therefore not physically unit-consistent.
- The normalization metric itself is dimensionless and independently meaningful.

**Execution.** crashes after the fix. Pre: error (ValueError: operands could not be broadcast together with shapes (3,3) (2,3) ); post: error (ValueError: operands could not be broadcast together with shapes (3,3) (2,3) ).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Seader, Henley & Roper, Separation Process Principles (MESH equations, summation equations)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 30
KIND = "bounds"
STATEMENT = ("At steady state of the staged constant-flow extractor, the light- and heavy-phase "
             "mole fractions on every stage must each sum to one (phase normalization).")
EQUATION = r"\sum_{i=1}^{n} x_{ij} = 1,\quad \sum_{i=1}^{n} y_{ij} = 1\quad \forall j=1..N"
SYMBOLS = ("x_{ij}: light-phase mole fraction of species i on stage j [-]; "
           "y_{ij}: heavy-phase mole fraction of species i on stage j [-]; "
           "n: number of species [-]; N: number of stages [-]")
ASSUMPTIONS = [
    "Steady state: material_balances residuals (di_sdot=None, so they are rates) are driven to zero",
    "Constant, composition-independent distribution coefficients K_i supplied through k_fun",
    "Stage efficiency eff = 1",
    "Inlet compositions are normalized; interstage flows fixed at inlet values (model assumption)",
]
REFERENCE = "Seader, Henley & Roper, Separation Process Principles (MESH equations, summation equations)"
# The steady-state equations are linear for constant K; root is called with tol=1e-13, so sums
# should match 1 to ~1e-10. 1e-7 separates solver noise from the O(1e-1) violation of an unnormalized closure.
TOLERANCE = 1e-7


def _steady_state(K, L, V, x_in, y_in, N, eff=1.0):
    import numpy as np
    from scipy.optimize import root
    from PharmaPy.DynamicExtraction import DynamicExtractor

    K = np.asarray(K, dtype=float)
    n = len(K)

    def kfun(x, y, T):
        return np.tile(K, (np.atleast_2d(x).shape[0], 1))

    ext = DynamicExtractor(num_stages=N, k_fun=kfun, eff=eff)
    ext.num_comp = n
    ext.target_states = {'light_phase': 'feed', 'heavy_phase': 'solvent'}

    inputs = {
        'feed': {'Inlet': {'mole_frac': np.asarray(x_in, float),
                           'mole_flow': float(L), 'temp': 298.15}},
        'solvent': {'Inlet': {'mole_frac': np.asarray(y_in, float),
                              'mole_flow': float(V), 'temp': 298.15}},
    }
    temp = np.full(N, 298.15)
    hl = np.full(N, 2.0)
    hh = np.full(N, 3.0)
    u = np.zeros(N)

    def f(z):
        v = z.reshape(N, 2 * n)
        x = v[:, :n].copy()
        y = v[:, n:].copy()
        di = {'x_i': x, 'y_i': y, 'u_int': u, 'temp': temp}
        augm = ext.get_augmented_arrays(di, inputs)
        mat = ext.material_balances(0.0, x_i=x, y_i=y, holdup_light=hl,
                                    holdup_heavy=hh, u_int=u, temp=temp,
                                    di_sdot=None, augm_arrays=augm)
        return np.concatenate([np.asarray(m, float).ravel() for m in mat])

    z0 = np.column_stack((np.tile(x_in, (N, 1)), np.tile(y_in, (N, 1)))).ravel()
    sol = root(f, z0, method='hybr', tol=1e-13)
    fres = np.max(np.abs(f(sol.x)))
    v = sol.x.reshape(N, 2 * n)
    return v[:, :n], v[:, n:], fres


def residual() -> float:
    import numpy as np
    cases = [
        dict(K=[3.0, 0.5, 1.5], L=1.0, V=1.0, x_in=[0.2, 0.3, 0.5], y_in=[0.0, 0.1, 0.9], N=1),
        dict(K=[3.0, 0.5, 1.5], L=1.0, V=1.5, x_in=[0.2, 0.3, 0.5], y_in=[0.0, 0.1, 0.9], N=3),
        dict(K=[0.4, 2.5], L=2.0, V=1.0, x_in=[0.3, 0.7], y_in=[0.05, 0.95], N=2),
    ]
    worst = 0.0
    for c in cases:
        x, y, fres = _steady_state(**c)
        if not np.isfinite(fres) or fres > 1e-8:
            return 1.0  # steady state not found: treat as violation
        worst = max(worst, np.max(np.abs(x.sum(axis=1) - 1.0)),
                    np.max(np.abs(y.sum(axis=1) - 1.0)))
    return float(worst)

```
</details>


### i30_c2: At steady state, with no reaction or other source or sink, each species entering the column must leave it. With normalized phase compositions and constant phase flows, the omitted final-component stage balance is implied by the other component balances and the phase-sum constraints.

**Statement.** At steady state, every species entering a countercurrent extractor (feed plus solvent) must leave it in the raffinate/extract outlets: overall species balance over the column.

$$
L\,x_{i,\mathrm{in}} + V\,y_{i,\mathrm{in}} = L\,x_{i,N} + V\,y_{i,1}\quad \forall i
$$

**Symbols.** L: light-phase molar flow, fixed at its inlet value [mol/s]; V: heavy-phase molar flow, fixed at its inlet value [mol/s]; x_{i,in}: light inlet mole fraction [-]; y_{i,in}: heavy inlet mole fraction [-]; x_{i,N}: light outlet mole fraction (last stage) [-]; y_{i,1}: heavy outlet mole fraction (first stage) [-]

**Assumptions.**
- Steady state: material_balances rate residuals driven to zero
- Countercurrent cascade: light enters stage 1 and leaves stage N; heavy enters stage N and leaves stage 1
- Outlet flows equal to inlet flows (constant-flow model assumption)
- Constant distribution coefficients K_i, stage efficiency 1, no reaction

**Code under test.** PharmaPy/DynamicExtraction.py: DynamicExtractor.get_augmented_arrays and material_balances (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-07 (relative).

**Reviewer** (codex:gpt-6-luna): **wrong**, medium confidence. The overall species balance is physically required under the stated assumptions, and the outlet calculation uses the correct countercurrent endpoints. With phase normalization, the final component balance follows from the other component balances because the sum of component balances at each stage is zero. But the root solve concatenates material-balance rates [1/s] and dimensionless equilibrium residuals and uses an unscaled maximum residual as its convergence gate, so the check has a unit-inconsistent solver acceptance criterion.

**Problems noted.**
- The root convergence gate compares mixed-unit residuals without scaling; its threshold is not physically unit-consistent.
- The overall balance metric itself compares molar flow rates and normalizes by total inlet molar flow, giving a dimensionless residual.

**Execution.** crashes after the fix. Pre: error (ValueError: operands could not be broadcast together with shapes (3,3) (2,3) ); post: error (ValueError: operands could not be broadcast together with shapes (3,3) (2,3) ).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Treybal, Mass-Transfer Operations (countercurrent multistage extraction material balances)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 30
KIND = "balance_closure"
STATEMENT = ("At steady state, every species entering a countercurrent extractor (feed plus solvent) "
             "must leave it in the raffinate/extract outlets: overall species balance over the column.")
EQUATION = r"L\,x_{i,\mathrm{in}} + V\,y_{i,\mathrm{in}} = L\,x_{i,N} + V\,y_{i,1}\quad \forall i"
SYMBOLS = ("L: light-phase molar flow, fixed at its inlet value [mol/s]; V: heavy-phase molar flow, "
           "fixed at its inlet value [mol/s]; x_{i,in}: light inlet mole fraction [-]; y_{i,in}: heavy inlet "
           "mole fraction [-]; x_{i,N}: light outlet mole fraction (last stage) [-]; "
           "y_{i,1}: heavy outlet mole fraction (first stage) [-]")
ASSUMPTIONS = [
    "Steady state: material_balances rate residuals driven to zero",
    "Countercurrent cascade: light enters stage 1 and leaves stage N; heavy enters stage N and leaves stage 1",
    "Outlet flows equal to inlet flows (constant-flow model assumption)",
    "Constant distribution coefficients K_i, stage efficiency 1, no reaction",
]
REFERENCE = "Treybal, Mass-Transfer Operations (countercurrent multistage extraction material balances)"
# Linear steady-state equations solved with root tol=1e-13; balance closure is expected to ~1e-10.
TOLERANCE = 1e-7


def _steady_state(K, L, V, x_in, y_in, N, eff=1.0):
    import numpy as np
    from scipy.optimize import root
    from PharmaPy.DynamicExtraction import DynamicExtractor

    K = np.asarray(K, dtype=float)
    n = len(K)

    def kfun(x, y, T):
        return np.tile(K, (np.atleast_2d(x).shape[0], 1))

    ext = DynamicExtractor(num_stages=N, k_fun=kfun, eff=eff)
    ext.num_comp = n
    ext.target_states = {'light_phase': 'feed', 'heavy_phase': 'solvent'}

    inputs = {
        'feed': {'Inlet': {'mole_frac': np.asarray(x_in, float),
                           'mole_flow': float(L), 'temp': 298.15}},
        'solvent': {'Inlet': {'mole_frac': np.asarray(y_in, float),
                              'mole_flow': float(V), 'temp': 298.15}},
    }
    temp = np.full(N, 298.15)
    hl = np.full(N, 2.0)
    hh = np.full(N, 3.0)
    u = np.zeros(N)

    def f(z):
        v = z.reshape(N, 2 * n)
        x = v[:, :n].copy()
        y = v[:, n:].copy()
        di = {'x_i': x, 'y_i': y, 'u_int': u, 'temp': temp}
        augm = ext.get_augmented_arrays(di, inputs)
        mat = ext.material_balances(0.0, x_i=x, y_i=y, holdup_light=hl,
                                    holdup_heavy=hh, u_int=u, temp=temp,
                                    di_sdot=None, augm_arrays=augm)
        return np.concatenate([np.asarray(m, float).ravel() for m in mat])

    z0 = np.column_stack((np.tile(x_in, (N, 1)), np.tile(y_in, (N, 1)))).ravel()
    sol = root(f, z0, method='hybr', tol=1e-13)
    fres = np.max(np.abs(f(sol.x)))
    v = sol.x.reshape(N, 2 * n)
    return v[:, :n], v[:, n:], fres


def residual() -> float:
    import numpy as np
    cases = [
        dict(K=[3.0, 0.5, 1.5], L=1.0, V=1.5, x_in=[0.2, 0.3, 0.5], y_in=[0.0, 0.1, 0.9], N=3),
        dict(K=[0.4, 2.5], L=2.0, V=1.0, x_in=[0.3, 0.7], y_in=[0.05, 0.95], N=2),
        dict(K=[3.0, 0.5, 1.5], L=1.0, V=1.0, x_in=[0.2, 0.3, 0.5], y_in=[0.0, 0.1, 0.9], N=1),
    ]
    worst = 0.0
    for c in cases:
        x, y, fres = _steady_state(**c)
        if not np.isfinite(fres) or fres > 1e-8:
            return 1.0
        L, V = c['L'], c['V']
        xin = np.asarray(c['x_in']); yin = np.asarray(c['y_in'])
        moles_in = L * xin + V * yin                      # [mol/s]
        moles_out = L * x[-1] + V * y[0]                  # [mol/s]
        scale = max(np.sum(moles_in), 1e-30)
        worst = max(worst, np.max(np.abs(moles_in - moles_out)) / scale,
                    abs(np.sum(moles_in) - np.sum(moles_out)) / scale)
    return float(worst)

```
</details>


### i30_c3: For K_i=1 and efficiency one, each stage has equal light- and heavy-phase compositions; the steady compositions follow from the countercurrent component balances.

**Statement.** With no preferential partitioning (K_i = 1 for all species), equilibrium stages are ideal mixers: both phases on a stage share one composition, fixed only by the countercurrent species balances. So the steady state is known in closed form, is normalized, and satisfies every species' equilibrium relation.

$$
K_i=1:\ y_{ij}=x_{ij};\ N=1:\ x_i=\frac{L x_{i,0}+V y_{i,\mathrm{in}}}{L+V};\ N=2:\ x_{i1}=\frac{a x_{i,0}+b^2 y_{i,\mathrm{in}}}{1-ab},\ x_{i2}=a x_{i1}+b y_{i,\mathrm{in}},\ a=\frac{L}{L+V},\ b=\frac{V}{L+V}
$$

**Symbols.** x_{ij}, y_{ij}: light/heavy mole fractions of species i on stage j [-]; x_{i,0}: light (feed) inlet mole fraction [-]; y_{i,in}: heavy (solvent) inlet mole fraction [-]; L, V: light and heavy molar flows [mol/s]; a, b: flow fractions [-]; K_i: distribution coefficient [-]

**Assumptions.**
- Steady state: material_balances rate residuals driven to zero
- All distribution coefficients equal to 1 (no partitioning), so constant phase flows are exact
- Stage efficiency 1 (equilibrium stages)
- Countercurrent flow: light enters stage 1, heavy enters stage N

**Code under test.** PharmaPy/DynamicExtraction.py: DynamicExtractor.get_augmented_arrays and material_balances (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-07 (relative).

**Reviewer** (codex:gpt-6-luna): **wrong**, medium confidence. The closed-form N=1 and N=2 expressions follow from the countercurrent balances when K_i=1 and efficiency is one, and comparing the solver output against them is a meaningful check. However, the root solve uses the same unscaled mixture of rate residuals [1/s] and dimensionless equilibrium residuals as the other candidates, so its convergence gate is unit-inconsistent.

**Problems noted.**
- The root convergence gate compares rate and dimensionless residuals without scaling, making its threshold unit-inconsistent.
- The analytic expected values are dimensionless mole fractions and are independently derived from the stage balances.

**Execution.** crashes after the fix. Pre: error (ValueError: non-broadcastable output operand with shape (1,3) doesn't match the broadcast shape (2,3)); post: error (ValueError: non-broadcastable output operand with shape (1,3) doesn't match the broadcast shape (2,3)).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Seader, Henley & Roper, Separation Process Principles (equilibrium-stage MESH equations)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 30
KIND = "balance_closure"
STATEMENT = ("With no preferential partitioning (K_i = 1 for all species), equilibrium stages are "
             "ideal mixers: both phases on a stage share one composition, fixed only by the "
             "countercurrent species balances. So the steady state is known in closed form, is "
             "normalized, and satisfies every species' equilibrium relation.")
EQUATION = r"K_i=1:\ y_{ij}=x_{ij};\ N=1:\ x_i=\frac{L x_{i,0}+V y_{i,\mathrm{in}}}{L+V};\ N=2:\ x_{i1}=\frac{a x_{i,0}+b^2 y_{i,\mathrm{in}}}{1-ab},\ x_{i2}=a x_{i1}+b y_{i,\mathrm{in}},\ a=\frac{L}{L+V},\ b=\frac{V}{L+V}"
SYMBOLS = ("x_{ij}, y_{ij}: light/heavy mole fractions of species i on stage j [-]; x_{i,0}: light (feed) inlet "
           "mole fraction [-]; y_{i,in}: heavy (solvent) inlet mole fraction [-]; L, V: light and heavy "
           "molar flows [mol/s]; a, b: flow fractions [-]; K_i: distribution coefficient [-]")
ASSUMPTIONS = [
    "Steady state: material_balances rate residuals driven to zero",
    "All distribution coefficients equal to 1 (no partitioning), so constant phase flows are exact",
    "Stage efficiency 1 (equilibrium stages)",
    "Countercurrent flow: light enters stage 1, heavy enters stage N",
]
REFERENCE = "Seader, Henley & Roper, Separation Process Principles (equilibrium-stage MESH equations)"
# Linear problem solved with root tol=1e-13, so the analytic solution should match to ~1e-10.
TOLERANCE = 1e-7


def _steady_state(K, L, V, x_in, y_in, N, eff=1.0):
    import numpy as np
    from scipy.optimize import root
    from PharmaPy.DynamicExtraction import DynamicExtractor

    K = np.asarray(K, dtype=float)
    n = len(K)

    def kfun(x, y, T):
        return np.tile(K, (np.atleast_2d(x).shape[0], 1))

    ext = DynamicExtractor(num_stages=N, k_fun=kfun, eff=eff)
    ext.num_comp = n
    ext.target_states = {'light_phase': 'feed', 'heavy_phase': 'solvent'}

    inputs = {
        'feed': {'Inlet': {'mole_frac': np.asarray(x_in, float),
                           'mole_flow': float(L), 'temp': 298.15}},
        'solvent': {'Inlet': {'mole_frac': np.asarray(y_in, float),
                              'mole_flow': float(V), 'temp': 298.15}},
    }
    temp = np.full(N, 298.15)
    hl = np.full(N, 2.0)
    hh = np.full(N, 3.0)
    u = np.zeros(N)

    def f(z):
        v = z.reshape(N, 2 * n)
        x = v[:, :n].copy()
        y = v[:, n:].copy()
        di = {'x_i': x, 'y_i': y, 'u_int': u, 'temp': temp}
        augm = ext.get_augmented_arrays(di, inputs)
        mat = ext.material_balances(0.0, x_i=x, y_i=y, holdup_light=hl,
                                    holdup_heavy=hh, u_int=u, temp=temp,
                                    di_sdot=None, augm_arrays=augm)
        return np.concatenate([np.asarray(m, float).ravel() for m in mat])

    z0 = np.column_stack((np.tile(x_in, (N, 1)), np.tile(y_in, (N, 1)))).ravel()
    sol = root(f, z0, method='hybr', tol=1e-13)
    fres = np.max(np.abs(f(sol.x)))
    v = sol.x.reshape(N, 2 * n)
    return v[:, :n], v[:, n:], fres


def residual() -> float:
    import numpy as np
    L, V = 2.0, 1.0
    x0 = np.array([0.2, 0.3, 0.5])
    yin = np.array([0.6, 0.1, 0.3])
    K = [1.0, 1.0, 1.0]
    a = L / (L + V)
    b = V / (L + V)

    worst = 0.0

    # Single stage: ideal mixing
    x, y, fres = _steady_state(K, L, V, x0, yin, N=1)
    if not np.isfinite(fres) or fres > 1e-8:
        return 1.0
    exp1 = (L * x0 + V * yin) / (L + V)
    worst = max(worst, np.max(np.abs(x[0] - exp1)), np.max(np.abs(y[0] - exp1)))

    # Two stages: analytic countercurrent solution
    x, y, fres = _steady_state(K, L, V, x0, yin, N=2)
    if not np.isfinite(fres) or fres > 1e-8:
        return 1.0
    x1 = (a * x0 + b * b * yin) / (1.0 - a * b)
    x2 = a * x1 + b * yin
    exp2 = np.vstack((x1, x2))
    worst = max(worst, np.max(np.abs(x - exp2)), np.max(np.abs(y - exp2)))
    # analytic solution fractions are O(0.1-1), so absolute error is effectively relative
    return float(worst)

```
</details>


## #46: High: [Crystallizers] MSMPR concentration balance uses solid density in the liquid transfer term

Category: conservation · touched: `PharmaPy/Crystallizers.py` · pre `a22375d171` → post `91f829dead`


### i46_c1: For a closed MSMPR with constant liquid density, crystallization changes the liquid composition while preserving the sum of liquid-phase mass concentrations.

**Statement.** In a closed MSMPR (no flow) whose liquid is a constant-density mixture, removing crystallized solute from the liquid changes each liquid mass concentration as dc_j/dt = J (w_j - delta_jt)/phi, so the liquid concentrations keep summing to rho_L.

$$
\frac{dc_j}{dt} = \rho_L\frac{dw_j}{dt} = \frac{J\,(w_j - \delta_{jt})}{\phi},\quad w_j=\frac{c_j}{\rho_L},\quad J=\rho_s k_v\,3G\mu_2,\quad \sum_j \frac{dc_j}{dt}=0
$$

**Symbols.** c_j: liquid mass concentration of species j [kg/m^3 liquid]; w_j: liquid mass fraction [-]; rho_L: liquid density = sum_j c_j [kg/m^3]; rho_s: crystal density [kg/m^3]; J: crystallization mass rate per slurry volume [kg/m^3/s]; phi = 1 - k_v mu_3: liquid volume fraction [-]; k_v: volume shape factor [-]; G: growth rate [m/s]; mu_2, mu_3: 2nd/3rd CSD moments [m^2/m^3, m^3/m^3]; delta_jt: 1 if j is the crystallizing species else 0; t: time [s]

**Assumptions.**
- Liquid phase density rho_L is constant (incompressible ideal liquid), so c_j = rho_L w_j
- Only the target species leaves the liquid, at rate J per slurry volume
- No inflow/outflow (vol_flow = 0) so only the crystallization term acts
- Nucleation at zero size (rad_zero = 0) so J = rho_s k_v 3 G mu_2
- Kinetics are stubbed to a fixed (B, G) with no impurity factor

**Code under test.** Calls MSMPR.material_balances with no inlet flow, a fixed liquid density, zero-size nucleation, and stubbed kinetics. It independently computes J from the supplied density, shape factor, growth rate, and second moment, then compares the returned liquid derivatives with the balance law and checks their sum. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The revised balance uses the liquid density in the concentration correction. With zero flow, the resulting derivative is J(w_j-delta_jt)/phi. Summing over species gives zero because the mass fractions sum to one and exactly one component is selected for crystallization. The expected derivative is constructed from the physical inputs rather than by rerunning the implementation formula.

**Problems noted.**
- The stated law requires constant liquid density and a closed tank; it does not apply to general flow or variable-density cases.
- The numerical setup uses c.sum() as rho_L, so it enforces the assumed concentration sum by construction; the derivative comparison still tests the balance law meaningfully.
- The reference does not identify a section confidently.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.526); post: pass (1.35e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (2nd ed.), MSMPR population and mass balances

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("In a closed MSMPR (no flow) whose liquid is a constant-density mixture, removing "
             "crystallized solute from the liquid changes each liquid mass concentration as "
             "dc_j/dt = J (w_j - delta_jt)/phi, so the liquid concentrations keep summing to rho_L.")
EQUATION = r"\frac{dc_j}{dt} = \rho_L\frac{dw_j}{dt} = \frac{J\,(w_j - \delta_{jt})}{\phi},\quad w_j=\frac{c_j}{\rho_L},\quad J=\rho_s k_v\,3G\mu_2,\quad \sum_j \frac{dc_j}{dt}=0"
SYMBOLS = ("c_j: liquid mass concentration of species j [kg/m^3 liquid]; w_j: liquid mass fraction [-]; "
           "rho_L: liquid density = sum_j c_j [kg/m^3]; rho_s: crystal density [kg/m^3]; "
           "J: crystallization mass rate per slurry volume [kg/m^3/s]; phi = 1 - k_v mu_3: liquid volume "
           "fraction [-]; k_v: volume shape factor [-]; G: growth rate [m/s]; mu_2, mu_3: 2nd/3rd CSD moments "
           "[m^2/m^3, m^3/m^3]; delta_jt: 1 if j is the crystallizing species else 0; t: time [s]")
ASSUMPTIONS = [
    "Liquid phase density rho_L is constant (incompressible ideal liquid), so c_j = rho_L w_j",
    "Only the target species leaves the liquid, at rate J per slurry volume",
    "No inflow/outflow (vol_flow = 0) so only the crystallization term acts",
    "Nucleation at zero size (rad_zero = 0) so J = rho_s k_v 3 G mu_2",
    "Kinetics are stubbed to a fixed (B, G) with no impurity factor",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (2nd ed.), MSMPR population and mass balances"
TOLERANCE = 1e-8  # purely algebraic evaluation; values O(0.1-1), so round-off is ~1e-15


def residual() -> float:
    import types
    import numpy as np
    from PharmaPy.Crystallizers import MSMPR

    kv, rho_s, G_um, B = 0.5, 1500.0, 0.1, 1e6
    c = np.array([150.0, 500.0, 200.0])          # kg/m3; target is index 0
    rho_L = c.sum()
    mu_m = np.array([2e11, 2e7, 2e3, 0.2])       # m^n/m^3
    mu_um = mu_m * (1e6) ** np.arange(4)         # um^n/m^3

    cr = MSMPR('API', method='moments')
    cr.Solid_1 = types.SimpleNamespace(kv=kv, moments=np.zeros(4))
    cr.Liquid_1 = types.SimpleNamespace(getDensity=lambda *a, **k: rho_L)
    cr._Kinetics = types.SimpleNamespace(
        get_kinetics=lambda *a, **k: (B, G_um, 0.0),
        alpha_fn=lambda conc: 1.0)
    cr.kron_jtg = np.array([1.0, 0.0, 0.0])
    cr.num_distr = 4
    cr.rad = 0
    cr.basis = 'mass_conc'

    u = {'Inlet': {'vol_flow': 0.0, 'mu_n': np.zeros(4)},
         'Liquid_1': {'mass_conc': c.copy()}}
    rhos = [np.array([rho_L, rho_s]), np.array([rho_L, rho_s])]
    out, _ = cr.material_balances(0.0, None, u, rhos, mu_n=mu_m.copy(),
                                  distrib=mu_um.copy(), mass_conc=c.copy(),
                                  temp=300.0, temp_ht=None, vol=1e-3,
                                  phi_in=[1.0, 0.0])
    dc = np.asarray(out[-3:], dtype=float)

    phi = 1 - kv * mu_m[3]
    J = rho_s * kv * 3 * (G_um * 1e-6) * mu_m[2]
    w = c / rho_L
    expected = J * (w - np.array([1.0, 0.0, 0.0])) / phi

    scale = np.max(np.abs(expected))
    r1 = np.max(np.abs(dc - expected)) / scale
    r2 = abs(dc.sum()) / scale
    return float(max(r1, r2))

```
</details>


### i46_c2: At fixed liquid state, liquid density, liquid volume fraction, and crystallization mass rate, the liquid-composition derivatives do not depend separately on crystal density and growth rate.

**Statement.** At a fixed crystallization mass rate J, the liquid-composition derivatives of an MSMPR do not depend on the crystal density: doubling rho_s while halving G (same J) must leave dc_j/dt unchanged.

$$
\frac{dc_j}{dt}\Big|_{\rho_s,\,G} = \frac{dc_j}{dt}\Big|_{2\rho_s,\,G/2}\quad\text{since}\quad J=\rho_s k_v 3 G \mu_2 \text{ is invariant}
$$

**Symbols.** c_j: liquid mass concentration of species j [kg/m^3]; rho_s: crystal density [kg/m^3]; G: growth rate [m/s]; k_v: volume shape factor [-]; mu_2: second CSD moment [m^2/m^3]; J: crystallization mass rate per slurry volume [kg/m^3/s]; t: time [s]

**Assumptions.**
- The liquid is a constant-density mixture; its composition changes only through mass removed (J) and convective exchange
- Liquid composition depends on the solid only through the mass it removes, not through the solid's density
- Inflow/outflow terms are independent of rho_s (same inlet, same tau, same phi)
- Nucleation at zero size (rad_zero = 0)

**Code under test.** Runs MSMPR.material_balances twice with crystal density doubled and growth rate halved, then compares the returned liquid-composition derivatives. The supplied zero-radius nucleation and zero dissolution make the mass transfer rate invariant under that change. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The composition balance uses the crystallization transfer rate, not crystal density and growth independently. Under the specified zero-nucleation, zero-dissolution conditions, doubling rho_s while halving G leaves the transfer rate unchanged. The code then receives the same liquid and flow terms, so the derivatives must match. Comparing outputs for related inputs is a valid metamorphic check.

**Problems noted.**
- The relation is restricted to the specified kinetics: nonzero nucleation at a nonzero radius or nonzero dissolution would add transfer terms not preserved by the stated density-growth scaling.
- The candidate comment describes J as 3 rho_s k_v G mu_2, which omits those other possible terms; the test's stubs make that simplification valid.
- The reference does not identify a section confidently.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.167); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (2nd ed.), MSMPR mass balance

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 0
KIND = "metamorphic"
STATEMENT = ("At a fixed crystallization mass rate J, the liquid-composition derivatives of an MSMPR "
             "do not depend on the crystal density: doubling rho_s while halving G (same J) must leave "
             "dc_j/dt unchanged.")
EQUATION = r"\frac{dc_j}{dt}\Big|_{\rho_s,\,G} = \frac{dc_j}{dt}\Big|_{2\rho_s,\,G/2}\quad\text{since}\quad J=\rho_s k_v 3 G \mu_2 \text{ is invariant}"
SYMBOLS = ("c_j: liquid mass concentration of species j [kg/m^3]; rho_s: crystal density [kg/m^3]; "
           "G: growth rate [m/s]; k_v: volume shape factor [-]; mu_2: second CSD moment [m^2/m^3]; "
           "J: crystallization mass rate per slurry volume [kg/m^3/s]; t: time [s]")
ASSUMPTIONS = [
    "The liquid is a constant-density mixture; its composition changes only through mass removed (J) and convective exchange",
    "Liquid composition depends on the solid only through the mass it removes, not through the solid's density",
    "Inflow/outflow terms are independent of rho_s (same inlet, same tau, same phi)",
    "Nucleation at zero size (rad_zero = 0)",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (2nd ed.), MSMPR mass balance"
TOLERANCE = 1e-8  # algebraic, round-off only


def residual() -> float:
    import types
    import numpy as np
    from PharmaPy.Crystallizers import MSMPR

    kv, B = 0.5, 1e6
    c = np.array([150.0, 500.0, 200.0])
    c_in = np.array([180.0, 480.0, 190.0])
    rho_L = c.sum()
    mu_m = np.array([2e11, 2e7, 2e3, 0.2])
    mu_um = mu_m * (1e6) ** np.arange(4)

    def run(rho_s, G_um):
        cr = MSMPR('API', method='moments')
        cr.Solid_1 = types.SimpleNamespace(kv=kv, moments=np.zeros(4))
        cr.Liquid_1 = types.SimpleNamespace(getDensity=lambda *a, **k: rho_L)
        cr._Kinetics = types.SimpleNamespace(
            get_kinetics=lambda *a, **k: (B, G_um, 0.0),
            alpha_fn=lambda conc: 1.0)
        cr.kron_jtg = np.array([1.0, 0.0, 0.0])
        cr.num_distr = 4
        cr.rad = 0
        cr.basis = 'mass_conc'
        u = {'Inlet': {'vol_flow': 1e-5, 'mu_n': np.zeros(4)},
             'Liquid_1': {'mass_conc': c_in.copy()}}
        rhos = [np.array([rho_L, rho_s]), np.array([rho_L, rho_s])]
        out, transf = cr.material_balances(0.0, None, u, rhos,
                                           mu_n=mu_m.copy(),
                                           distrib=mu_um.copy(),
                                           mass_conc=c.copy(), temp=300.0,
                                           temp_ht=None, vol=1e-3,
                                           phi_in=[1.0, 0.0])
        return np.asarray(out[-3:], dtype=float)

    d1 = run(1500.0, 0.1)
    d2 = run(3000.0, 0.05)
    return float(np.max(np.abs(d1 - d2)) / max(np.max(np.abs(d1)), 1e-30))

```
</details>


### i46_c3: With a feed matching the tank slurry and constant liquid density, convection leaves liquid composition unchanged; crystallization changes liquid mass fractions according to the concentration balance divided by liquid density.

**Statement.** In mass-fraction basis, an MSMPR fed with slurry identical to the tank contents changes liquid mass fractions only by solute removal: dw_j/dt = J (w_j - delta_jt)/(rho_L phi), and the fractions keep summing to one.

$$
\frac{dw_j}{dt} = \frac{J\,(w_j-\delta_{jt})}{\rho_L\,\phi},\qquad \sum_j\frac{dw_j}{dt}=0
$$

**Symbols.** w_j: liquid mass fraction of species j [-]; J = rho_s k_v 3 G mu_2: crystallization mass rate per slurry volume [kg/m^3/s]; rho_L: liquid density [kg/m^3]; phi = 1 - k_v mu_3: liquid volume fraction [-]; delta_jt: 1 for the crystallizing species else 0; t: time [s]

**Assumptions.**
- Liquid density rho_L constant; liquid mass per slurry volume is rho_L phi
- Inlet liquid composition equals tank composition and inlet liquid volume fraction equals tank phi, so convection does not change composition
- Only the target species crystallizes, at rate J
- Nucleation at zero size (rad_zero = 0)

**Code under test.** Calls MSMPR.material_balances in mass-fraction basis with matching tank and inlet concentrations and matching moments/volume fractions. It independently computes the growth-only transfer rate and compares the returned fraction derivatives with the balance law, including the zero-sum check. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The matched-feed setup cancels the flow term in the liquid balance. The mass-concentration derivative from crystallization is J(w_j-delta_jt)/phi; converting it to a mass-fraction derivative divides by the constant liquid density. Summing the resulting derivatives gives zero. The candidate calculates the expected values from the stubs and supplied state, not from the balance implementation.

**Problems noted.**
- The law applies only to the matched-feed, constant-density case; unmatched inlet composition or volume fractions introduce a convective term.
- The candidate supplies mass concentrations and separately forms w=c/rho_L, so the law depends on the code's mass-fraction basis conversion being interpreted as concentration derivative divided by liquid density.
- The reference does not identify a section confidently.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.526); post: pass (1.12e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (2nd ed.), MSMPR mass balance

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("In mass-fraction basis, an MSMPR fed with slurry identical to the tank contents changes "
             "liquid mass fractions only by solute removal: dw_j/dt = J (w_j - delta_jt)/(rho_L phi), "
             "and the fractions keep summing to one.")
EQUATION = r"\frac{dw_j}{dt} = \frac{J\,(w_j-\delta_{jt})}{\rho_L\,\phi},\qquad \sum_j\frac{dw_j}{dt}=0"
SYMBOLS = ("w_j: liquid mass fraction of species j [-]; J = rho_s k_v 3 G mu_2: crystallization mass "
           "rate per slurry volume [kg/m^3/s]; rho_L: liquid density [kg/m^3]; phi = 1 - k_v mu_3: liquid "
           "volume fraction [-]; delta_jt: 1 for the crystallizing species else 0; t: time [s]")
ASSUMPTIONS = [
    "Liquid density rho_L constant; liquid mass per slurry volume is rho_L phi",
    "Inlet liquid composition equals tank composition and inlet liquid volume fraction equals tank phi, so convection does not change composition",
    "Only the target species crystallizes, at rate J",
    "Nucleation at zero size (rad_zero = 0)",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (2nd ed.), MSMPR mass balance"
TOLERANCE = 1e-8  # algebraic, round-off only


def residual() -> float:
    import types
    import numpy as np
    from PharmaPy.Crystallizers import MSMPR

    kv, rho_s, G_um, B = 0.5, 1500.0, 0.1, 1e6
    c = np.array([150.0, 500.0, 200.0])
    rho_L = c.sum()
    mu_m = np.array([2e11, 2e7, 2e3, 0.2])
    mu_um = mu_m * (1e6) ** np.arange(4)
    phi = 1 - kv * mu_m[3]

    cr = MSMPR('API', method='moments', basis='mass_frac')
    cr.Solid_1 = types.SimpleNamespace(kv=kv, moments=np.zeros(4))
    cr.Liquid_1 = types.SimpleNamespace(getDensity=lambda *a, **k: rho_L)
    cr._Kinetics = types.SimpleNamespace(
        get_kinetics=lambda *a, **k: (B, G_um, 0.0),
        alpha_fn=lambda conc: 1.0)
    cr.kron_jtg = np.array([1.0, 0.0, 0.0])
    cr.num_distr = 4
    cr.rad = 0
    cr.basis = 'mass_frac'

    u = {'Inlet': {'vol_flow': 1e-5, 'mu_n': mu_m.copy()},
         'Liquid_1': {'mass_conc': c.copy()}}
    rhos = [np.array([rho_L, rho_s]), np.array([rho_L, rho_s])]
    out, _ = cr.material_balances(0.0, None, u, rhos, mu_n=mu_m.copy(),
                                  distrib=mu_um.copy(), mass_conc=c.copy(),
                                  temp=300.0, temp_ht=None, vol=1e-3,
                                  phi_in=[phi, 1 - phi])
    dw = np.asarray(out[-3:], dtype=float)

    J = rho_s * kv * 3 * (G_um * 1e-6) * mu_m[2]
    w = c / rho_L
    expected = J * (w - np.array([1.0, 0.0, 0.0])) / (rho_L * phi)

    scale = np.max(np.abs(expected))
    r1 = np.max(np.abs(dw - expected)) / scale
    r2 = abs(dw.sum()) / scale
    return float(max(r1, r2))

```
</details>


## #47: High: [Crystallizers] Keep composition residuals on the mass-concentration state basis

Category: units · touched: `PharmaPy/Crystallizers.py` · pre `6a9f01c34f` → post `872fd0db04`


### i47_c1: With no crystals, no crystallization transfer, and a constant-volume, well-mixed MSMPR, each liquid species follows the CSTR dilution balance. The returned composition derivative is on a mass-concentration basis for either kinetics-input basis.

**Statement.** For a solids-free, constant-volume MSMPR (no crystals, so no crystallization mass transfer), the species balance reduces to pure CSTR dilution, dc_j/dt = (Q/V)(c_in,j - c_j) in kg/m^3/s, no matter which composition basis the kinetics receive.

$$
\frac{dc_j}{dt} = \frac{Q}{V}\left(c_{in,j} - c_j\right)\quad \forall j,\ \text{when } \mu_n = 0
$$

**Symbols.** c_j: liquid mass concentration of species j in the tank [kg/m^3] (the ODE state); c_{in,j}: inlet mass concentration [kg/m^3]; Q: inlet volumetric flow [m^3/s]; V: slurry (tank) volume [m^3]; mu_n: crystal moments per slurry volume [m^n/m^3]

**Assumptions.**
- well-mixed continuous tank with constant slurry volume (outflow = inflow)
- no crystals in the tank or the feed (all moments zero), so the liquid volume fraction is 1 and the crystallization mass source is 0
- zero-size nuclei (rad_zero = 0), so nucleation carries no mass
- basis='mass_frac' changes only the composition passed to the kinetics; the state is liquid mass concentration

**Code under test.** MSMPR.material_balances; with zero solids, phi=1 and transf=0, its flow term reduces to (Q/V)(c_in-c). (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The balance follows directly from the CSTR species balance. The method returns the concentration derivative in its assembled dmaterial_dt; the mass-fraction rescaling in the snapshot acts on dcomp_dt after dliq_dt has already copied it, so it does not alter the returned derivative. This is precisely the basis-sensitive balance behavior changed by the patch.

**Problems noted.**
- The setup uses finite, positive moments in the distribution argument but passes zero SI moments to the balance; the zero SI moments determine the liquid volume fraction and transfer contribution, so the stated no-crystal condition is met for the balance call.
- The check assumes the inlet volume fraction is one and does not test nonzero solids or feed solids.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.999); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (MSMPR solute balance); Fogler, Elements of Chemical Reaction Engineering (CSTR mole/mass balance)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 47
KIND = "balance_closure"
STATEMENT = ("For a solids-free, constant-volume MSMPR (no crystals, so no crystallization mass transfer), "
             "the species balance reduces to pure CSTR dilution, dc_j/dt = (Q/V)(c_in,j - c_j) in kg/m^3/s, "
             "no matter which composition basis the kinetics receive.")
EQUATION = r"\frac{dc_j}{dt} = \frac{Q}{V}\left(c_{in,j} - c_j\right)\quad \forall j,\ \text{when } \mu_n = 0"
SYMBOLS = ("c_j: liquid mass concentration of species j in the tank [kg/m^3] (the ODE state); "
           "c_{in,j}: inlet mass concentration [kg/m^3]; Q: inlet volumetric flow [m^3/s]; "
           "V: slurry (tank) volume [m^3]; mu_n: crystal moments per slurry volume [m^n/m^3]")
ASSUMPTIONS = ["well-mixed continuous tank with constant slurry volume (outflow = inflow)",
               "no crystals in the tank or the feed (all moments zero), so the liquid volume fraction is 1 "
               "and the crystallization mass source is 0",
               "zero-size nuclei (rad_zero = 0), so nucleation carries no mass",
               "basis='mass_frac' changes only the composition passed to the kinetics; "
               "the state is liquid mass concentration"]
REFERENCE = ("Randolph & Larson, Theory of Particulate Processes (MSMPR solute balance); "
             "Fogler, Elements of Chemical Reaction Engineering (CSTR mole/mass balance)")
TOLERANCE = 1e-9  # exact algebra on O(100) kg/m^3 values; only float64 roundoff (~1e-15) expected


def residual() -> float:
    import numpy as np
    from PharmaPy.Crystallizers import MSMPR
    from PharmaPy.Kinetics import CrystKinetics
    from PharmaPy.Phases import LiquidPhase, SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    T = 310.0  # [K]
    grid = np.array([10.0, 20.0, 40.0])  # [um]
    distrib = np.array([1e7, 2e7, 1e7])  # [#/um]
    worst = 0.0
    for basis in ('mass_frac', 'mass_conc'):
        unit = MSMPR('A', method='moments', basis=basis,
                     controls={'temp': lambda t: T + np.zeros_like(t)})
        liquid = LiquidPhase(path, temp=T, vol=2.0,
                             mass_frac=[0.1, 0.1, 0.1, 0.1, 0.6])
        solid = SolidPhase(path, temp=T, x_distrib=grid, distrib=distrib,
                           kv=0.5, mass_frac=[1, 0, 0, 0, 0])
        unit.Phases = (liquid, solid)
        rho_l = unit.Liquid_1.getDensity()  # [kg/m**3]
        conc = unit.Liquid_1.mass_conc.copy()  # [kg/m**3]
        c_A = conc[unit.target_ind]
        sat = 0.5 * c_A / rho_l if basis == 'mass_frac' else 0.5 * c_A
        unit.Kinetics = CrystKinetics(coeff_solub=[sat], growth=(1.0, 0.0, 1.0))
        unit.Kinetics.target_idx = unit.target_ind
        rho_s = unit.Solid_1.getDensity()

        n = unit.num_distr
        V = 2.0      # [m**3] slurry volume
        Q = 1e-4     # [m**3/s]
        c_in = 1.5 * conc  # [kg/m**3]
        u_inputs = {'Inlet': {'vol_flow': Q, 'mu_n': np.zeros(n)},
                    'Liquid_1': {'mass_conc': c_in}}
        rhos = [[rho_l, rho_s], [rho_l, None]]
        dmat, _ = unit.material_balances(
            0.0, None, u_inputs, rhos, np.zeros(n), np.zeros(n),
            conc, T, None, V, [1.0, 0.0])
        dcomp = np.asarray(dmat[n:n + len(conc)], dtype=float)
        expected = Q / V * (c_in - conc)  # [kg/m**3/s]
        res = np.max(np.abs(dcomp - expected)) / max(np.max(np.abs(expected)), 1e-300)
        worst = max(worst, float(res))
    return worst

```
</details>


### i47_c2: For the same liquid concentration, density, crystal moments, and temperature, concentration-basis and mass-fraction-basis kinetics with correspondingly converted solubility have the same relative supersaturation and therefore the same rates and crystal mass transfer. The physical concentration-state derivative should consequently agree between the two units.

**Statement.** The physical rate of change of liquid mass concentration in an MSMPR is a property of the physical state. Two units in the same state, one with kinetics on a mass-concentration basis and one on a mass-fraction basis with physically identical kinetics (solubility rescaled by rho_l, same relative supersaturation), must return the same dc/dt in kg/m^3/s.

$$
\left.\frac{dc_j}{dt}\right|_{\text{mass\_frac}}\!\left(c, \mu, \frac{c^{*}}{\rho_l}\right) = \left.\frac{dc_j}{dt}\right|_{\text{mass\_conc}}\!\left(c, \mu, c^{*}\right),\quad \sigma=\frac{c_A-c^{*}}{c^{*}}=\frac{w_A-w^{*}}{w^{*}}
$$

**Symbols.** c_j: liquid mass concentration of species j [kg/m^3] (ODE state on both bases); mu: crystal moments per slurry volume [m^n/m^3]; c^*: solubility of the target A on a mass-concentration basis [kg/m^3]; w_A = c_A/rho_l, w^* = c^*/rho_l: the same quantities on a mass-fraction basis [kg/kg]; rho_l: liquid density [kg/m^3]; sigma: relative supersaturation [-], identical on both bases

**Assumptions.**
- MSMPR with constant slurry volume, solids-free feed, zero-size nuclei
- growth rate is a power law in relative supersaturation, which does not depend on the basis, so equal sigma gives an identical growth rate and crystal mass source
- the same liquid density converts kg/m^3 to kg/kg in the kinetics and in the balance
- basis selects only the kinetics input; the integrated state is liquid mass concentration

**Code under test.** MSMPR.material_balances calls _BaseCryst.method_of_moments for rates, converts concentration to mass fraction for kinetics when configured, then assembles the liquid balance. It compares both the returned derivative and transfer rate across related inputs. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. This is a metamorphic comparison of physically equivalent kinetic inputs. The kinetic method converts tank concentration by rho_l for the mass-fraction case; paired solubility conversion preserves relative supersaturation, and the shared moments, density, and alpha factor preserve the crystal transfer rate. The balance law then requires the same concentration derivative. In the snapshot, MSMPR.material_balances additionally divides the mass-fraction case derivative by rho_l, so the check can detect the touched behavior.

**Problems noted.**
- The equivalence relies on using kinetics whose driving force and solubility scaling are compatible with the stated conversion; it is established for the candidate's built-in polynomial solubility and relative-supersaturation growth setup, not arbitrary custom kinetics.
- The test uses the same code for both sides, as appropriate for a metamorphic check, so it does not independently establish the absolute correctness of either derivative.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.999); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (MSMPR population and solute balances)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 47
KIND = "metamorphic"
STATEMENT = ("The physical rate of change of liquid mass concentration in an MSMPR is a property of the "
             "physical state. Two units in the same state, one with kinetics on a mass-concentration basis "
             "and one on a mass-fraction basis with physically identical kinetics (solubility rescaled by "
             "rho_l, same relative supersaturation), must return the same dc/dt in kg/m^3/s.")
EQUATION = r"\left.\frac{dc_j}{dt}\right|_{\text{mass\_frac}}\!\left(c, \mu, \frac{c^{*}}{\rho_l}\right) = \left.\frac{dc_j}{dt}\right|_{\text{mass\_conc}}\!\left(c, \mu, c^{*}\right),\quad \sigma=\frac{c_A-c^{*}}{c^{*}}=\frac{w_A-w^{*}}{w^{*}}"
SYMBOLS = ("c_j: liquid mass concentration of species j [kg/m^3] (ODE state on both bases); "
           "mu: crystal moments per slurry volume [m^n/m^3]; c^*: solubility of the target A on a "
           "mass-concentration basis [kg/m^3]; w_A = c_A/rho_l, w^* = c^*/rho_l: the same quantities on a "
           "mass-fraction basis [kg/kg]; rho_l: liquid density [kg/m^3]; "
           "sigma: relative supersaturation [-], identical on both bases")
ASSUMPTIONS = ["MSMPR with constant slurry volume, solids-free feed, zero-size nuclei",
               "growth rate is a power law in relative supersaturation, which does not depend on the basis, "
               "so equal sigma gives an identical growth rate and crystal mass source",
               "the same liquid density converts kg/m^3 to kg/kg in the kinetics and in the balance",
               "basis selects only the kinetics input; the integrated state is liquid mass concentration"]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (MSMPR population and solute balances)"
TOLERANCE = 1e-9  # same algebra on both sides apart from c/rho rounding (~1e-15 relative)


def residual() -> float:
    import numpy as np
    from PharmaPy.Crystallizers import MSMPR
    from PharmaPy.Kinetics import CrystKinetics
    from PharmaPy.Phases import LiquidPhase, SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    T = 310.0  # [K]
    grid = np.array([10.0, 20.0, 40.0])  # [um]
    distrib = np.array([1e7, 2e7, 1e7])  # [#/um]
    V = 2.0    # [m**3] slurry volume
    Q = 1e-6   # [m**3/s], flow term comparable to the transfer term

    out = {}
    for basis in ('mass_conc', 'mass_frac'):
        unit = MSMPR('A', method='moments', basis=basis,
                     controls={'temp': lambda t: T + np.zeros_like(t)})
        liquid = LiquidPhase(path, temp=T, vol=2.0,
                             mass_frac=[0.1, 0.1, 0.1, 0.1, 0.6])
        solid = SolidPhase(path, temp=T, x_distrib=grid, distrib=distrib,
                           kv=0.5, mass_frac=[1, 0, 0, 0, 0])
        unit.Phases = (liquid, solid)
        rho_l = unit.Liquid_1.getDensity()  # [kg/m**3]
        conc = unit.Liquid_1.mass_conc.copy()  # [kg/m**3]
        c_sat = 0.5 * conc[unit.target_ind]  # [kg/m**3], sigma = 1
        sat = c_sat / rho_l if basis == 'mass_frac' else c_sat
        unit.Kinetics = CrystKinetics(coeff_solub=[sat], growth=(1.0, 0.0, 1.0))
        unit.Kinetics.target_idx = unit.target_ind
        rho_s = unit.Solid_1.getDensity()

        n = unit.num_distr
        mu_si = np.asarray(solid.moments, dtype=float) / V  # [m**n/m**3]
        mu_um = mu_si * 1e6 ** np.arange(n)  # [um**n/m**3]
        c_in = 1.2 * conc
        u_inputs = {'Inlet': {'vol_flow': Q, 'mu_n': np.zeros(n)},
                    'Liquid_1': {'mass_conc': c_in}}
        rhos = [[rho_l, rho_s], [rho_l, None]]
        dmat, transf = unit.material_balances(
            0.0, None, u_inputs, rhos, mu_si, mu_um, conc, T, None, V, [1.0, 0.0])
        out[basis] = (np.asarray(dmat[n:n + len(conc)], dtype=float),
                      float(np.atleast_1d(transf)[0]))

    d_c, r_c = out['mass_conc']
    d_f, r_f = out['mass_frac']
    if r_c <= 0:  # setup must actually exercise crystallization
        return 1.0
    res_comp = np.max(np.abs(d_f - d_c)) / max(np.max(np.abs(d_c)), 1e-300)
    res_rate = abs(r_f - r_c) / abs(r_c)
    return float(max(res_comp, res_rate))

```
</details>


### i47_c3: In a closed batch crystallizer where only target species A forms pure crystals, the liquid inventory rate of each species equals the negative rate at which that species enters the solid. The target crystal mass rate is rho_s k_v times the total third-moment rate.

**Statement.** In a closed batch crystallizer the mass of each species (liquid plus crystal) is conserved. The target solute lost from the liquid equals the crystal mass gained, rho_s k_v dmu_3/dt, and non-crystallizing species keep a constant liquid inventory c_j V_L. This holds on the mass_frac kinetics basis too.

$$
V_L\frac{dc_j}{dt} + c_j\frac{dV_L}{dt} = -\delta_{jA}\,\rho_s k_v \frac{d\mu_3}{dt}
$$

**Symbols.** c_j: liquid mass concentration of species j [kg/m^3]; V_L: liquid volume [m^3]; delta_{jA}: 1 for the crystallizing species A, else 0; rho_s: crystal density [kg/m^3]; k_v: volume shape factor [-]; mu_3: total third moment of the CSD [m^3]

**Assumptions.**
- closed batch vessel, no feed or withdrawal
- only species A crystallizes, as pure solid
- zero-size nuclei (rad_zero = 0)
- moment-method population balance; dmu_3/dt converted from um^3/s with 1 um = 1e-6 m
- basis='mass_frac' changes only the kinetics input; the state is mass concentration

**Code under test.** BatchCryst.material_balances and _BaseCryst.method_of_moments; the check reconstructs liquid inventory rates from returned composition and volume derivatives and compares them with the returned third-moment derivative. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The liquid balance removes transf from species A and includes the volume change caused by the same transfer. For non-target species, the concentration change exactly offsets the volume change, preserving liquid inventory. For A, the two liquid terms sum to -transf. The independently reconstructed crystal mass rate from dmu3 is rho_s k_v dmu3, matching the moment method's mass-transfer definition under the stated zero-radius assumption.

**Problems noted.**
- This check covers the moment method and a pure-A solid only; it does not validate FVM or mixed-composition crystals.
- The setup depends on the state ordering placing the third moment at index 3, which is the expected four-moment ordering used here.

**Execution.** did not trigger (holds before and after). Pre: pass (2.06e-16); post: pass (2.06e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (batch solute mass balance)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 47
KIND = "balance_closure"
STATEMENT = ("In a closed batch crystallizer the mass of each species (liquid plus crystal) is conserved. "
             "The target solute lost from the liquid equals the crystal mass gained, rho_s k_v dmu_3/dt, "
             "and non-crystallizing species keep a constant liquid inventory c_j V_L. This holds on the "
             "mass_frac kinetics basis too.")
EQUATION = r"V_L\frac{dc_j}{dt} + c_j\frac{dV_L}{dt} = -\delta_{jA}\,\rho_s k_v \frac{d\mu_3}{dt}"
SYMBOLS = ("c_j: liquid mass concentration of species j [kg/m^3]; V_L: liquid volume [m^3]; "
           "delta_{jA}: 1 for the crystallizing species A, else 0; rho_s: crystal density [kg/m^3]; "
           "k_v: volume shape factor [-]; mu_3: total third moment of the CSD [m^3]")
ASSUMPTIONS = ["closed batch vessel, no feed or withdrawal",
               "only species A crystallizes, as pure solid",
               "zero-size nuclei (rad_zero = 0)",
               "moment-method population balance; dmu_3/dt converted from um^3/s with 1 um = 1e-6 m",
               "basis='mass_frac' changes only the kinetics input; the state is mass concentration"]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (batch solute mass balance)"
TOLERANCE = 1e-9  # pure algebra; float64 roundoff only


def residual() -> float:
    import numpy as np
    from PharmaPy.Crystallizers import BatchCryst
    from PharmaPy.Kinetics import CrystKinetics
    from PharmaPy.Phases import LiquidPhase, SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    T = 310.0  # [K]
    VL = 2.0   # [m**3]
    grid = np.array([10.0, 20.0, 40.0])  # [um]
    distrib = np.array([1e7, 2e7, 1e7])  # [#/um]

    unit = BatchCryst('A', method='moments', basis='mass_frac',
                      controls={'temp': lambda t: T + np.zeros_like(t)})
    liquid = LiquidPhase(path, temp=T, vol=VL, mass_frac=[0.1, 0.1, 0.1, 0.1, 0.6])
    solid = SolidPhase(path, temp=T, x_distrib=grid, distrib=distrib,
                       kv=0.5, mass_frac=[1, 0, 0, 0, 0])
    unit.Phases = (liquid, solid)
    rho_l = unit.Liquid_1.getDensity()  # [kg/m**3]
    conc = unit.Liquid_1.mass_conc.copy()  # [kg/m**3]
    sat_frac = 0.5 * conc[unit.target_ind] / rho_l  # [kg/kg], sigma = 1
    unit.Kinetics = CrystKinetics(coeff_solub=[sat_frac], growth=(1.0, 0.0, 1.0))
    unit.Kinetics.target_idx = unit.target_ind
    rho_s = unit.Solid_1.getDensity()
    kv = unit.Solid_1.kv

    n = unit.num_distr
    mu_si = np.asarray(solid.moments, dtype=float)  # [m**n] total
    mu_um = mu_si * 1e6 ** np.arange(n)  # [um**n]
    dmat, _ = unit.material_balances(
        0.0, None, None, [rho_l, rho_s], mu_si, mu_um, conc.copy(), T, None, VL, None)
    dmat = np.asarray(dmat, dtype=float)
    ns = len(conc)
    dmu3 = dmat[3] * 1e-18  # [m**3/s]
    dcomp = dmat[n:n + ns]  # [kg/m**3/s]
    dVL = dmat[n + ns]  # [m**3/s]

    crystal_rate = rho_s * kv * dmu3  # [kg/s]
    if crystal_rate <= 0:
        return 1.0
    kron = np.zeros(ns)
    kron[unit.target_ind] = 1.0
    lhs = VL * dcomp + conc * dVL  # [kg/s], liquid inventory rate per species
    rhs = -kron * crystal_rate
    return float(np.max(np.abs(lhs - rhs)) / crystal_rate)

```
</details>


## #50: High: [Phases] SolidPhase moles use stale mass and miss kg-to-g conversion

Category: units · touched: `PharmaPy/Phases.py` · pre `3350574d80` → post `bcb8f2314d`


### i50_c1: For a normalized solid mass-fraction composition, total moles equal the sum of each species' mass divided by its molecular weight, with kg converted to g.

**Statement.** The mole amount of a solid phase built from a given mass (kg) and mass fractions must equal the sum over species of mass*w_i/M_i, after converting kg to g because molecular weights are in g/mol.

$$
n_{\mathrm{solid}} = \frac{1000\,\mathrm{g\,kg^{-1}} \cdot m}{\bar{M}} = 1000\, m \sum_i \frac{w_i}{M_i}
$$

**Symbols.** n_solid: total moles in the solid phase [mol]; m: solid mass [kg]; w_i: mass fraction of species i [-]; M_i: molecular weight of species i [g/mol]; \bar{M}: mole-fraction-averaged molecular weight [g/mol]; 1000: g per kg

**Assumptions.**
- SolidPhase.mass is in kg (per docstring) and database 'mw' is in g/mol
- SolidPhase.moles is the total amount of substance in mol
- Zero mass fractions are replaced by machine eps, contributing ~1e-16 relative error

**Code under test.** Constructs SolidPhase with specified masses and mass fractions, then compares sol.moles with a separately calculated species sum. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The expected value follows from summing component masses, 1000 m w_i in grams, divided by each M_i. The constructor converts mass fractions to mole fractions and calculates an average molecular weight; for normalized mass fractions, that route is algebraically equivalent. The test invokes the touched SolidPhase constructor with pure and mixed compositions.

**Problems noted.**
- The law assumes normalized mass fractions; the constructor only rejects sums below 0.99 and does not normalize the supplied mass fractions.
- The expected calculation uses the test database's species order, which must remain aligned with the explicit M array; it matches the current database.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.999); post: pass (3.19e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). IUPAC Green Book (Quantities, Units and Symbols in Physical Chemistry): n = m/M

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 50
KIND = "dimensional"
STATEMENT = "The mole amount of a solid phase built from a given mass (kg) and mass fractions must equal the sum over species of mass*w_i/M_i, after converting kg to g because molecular weights are in g/mol."
EQUATION = r"n_{\mathrm{solid}} = \frac{1000\,\mathrm{g\,kg^{-1}} \cdot m}{\bar{M}} = 1000\, m \sum_i \frac{w_i}{M_i}"
SYMBOLS = "n_solid: total moles in the solid phase [mol]; m: solid mass [kg]; w_i: mass fraction of species i [-]; M_i: molecular weight of species i [g/mol]; \\bar{M}: mole-fraction-averaged molecular weight [g/mol]; 1000: g per kg"
ASSUMPTIONS = [
    "SolidPhase.mass is in kg (per docstring) and database 'mw' is in g/mol",
    "SolidPhase.moles is the total amount of substance in mol",
    "Zero mass fractions are replaced by machine eps, contributing ~1e-16 relative error",
]
REFERENCE = "IUPAC Green Book (Quantities, Units and Symbols in Physical Chemistry): n = m/M"
# Algebraic check; only round-off and eps-substituted zero fractions (~1e-16) contribute.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    mw = {"A": 100.0, "B": 50.0, "C": 150.0, "D": 250.0, "solvent": 72.107}
    order = ["A", "B", "C", "D", "solvent"]
    M = np.array([mw[k] for k in order])

    cases = [
        (2.0, [1.0, 0.0, 0.0, 0.0, 0.0]),   # pure A: 2 kg / 0.1 kg/mol = 20 mol
        (2.0, [0.5, 0.3, 0.2, 0.0, 0.0]),   # mixture: 24.667 mol
        (0.35, [0.0, 0.0, 0.0, 0.6, 0.4]),
    ]
    worst = 0.0
    for mass, w in cases:
        w = np.array(w, dtype=float)
        sol = SolidPhase(path, mass=mass, mass_frac=w.copy())
        expected = 1000.0 * mass * np.sum(w / M)  # mol
        got = float(np.sum(np.atleast_1d(sol.moles)))
        worst = max(worst, abs(got - expected) / max(abs(expected), 1e-300))
    return worst

```
</details>


### i50_c2: When mass is inferred from the supplied solid volume and density, the phase mole amount must equal the inferred mass converted to grams and divided by molecular weight.

**Statement.** When solid mass is inferred from the third moment (mass=0 passed), the mole amount must match the inferred mass, n = 1000*rho*kv*mu3/M, not be computed from the zero input mass.

$$
n_{\mathrm{solid}} = \frac{1000\, \rho_s\, k_v\, \mu_3}{M}
$$

**Symbols.** n_solid: moles in solid phase [mol]; rho_s: solid mass density [kg/m^3]; k_v: volumetric shape factor [-]; mu_3: third moment of the crystal size distribution, taken as solid volume / k_v [m^3]; M: molecular weight of the pure solid [g/mol]; 1000: g per kg

**Assumptions.**
- Pure solid species A (rho_solid = 1230 kg/m^3, mw = 100 g/mol from the test database)
- Solid volume V = k_v * mu_3 when mass is not specified, and m = rho_s V
- Moles must describe the finalized phase inventory, not the raw constructor argument

**Code under test.** Constructs SolidPhase with mass=0, supplied moments, and kv; compares sol.moles against the amount calculated from the resulting volume and known pure-component density and molecular weight. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The constructor sets volume to k_v times the third moment when mass is zero, then infers mass from density. Converting that inferred mass to grams and dividing by molecular weight gives the stated amount. The expected value is independently calculated from the supplied moment, density, and molecular weight, and this case directly exercises the touched constructor behavior.

**Problems noted.**
- The check relies on the database's species ordering matching the single nonzero A fraction; that is true for the current database.
- The equation assumes the supplied moment is expressed in the internal volume units used by the constructor.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1); post: pass (1.01e-15).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (moment-based crystal mass m = rho k_v mu_3); IUPAC Green Book n = m/M

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 50
KIND = "balance_closure"
STATEMENT = "When solid mass is inferred from the third moment (mass=0 passed), the mole amount must match the inferred mass, n = 1000*rho*kv*mu3/M, not be computed from the zero input mass."
EQUATION = r"n_{\mathrm{solid}} = \frac{1000\, \rho_s\, k_v\, \mu_3}{M}"
SYMBOLS = "n_solid: moles in solid phase [mol]; rho_s: solid mass density [kg/m^3]; k_v: volumetric shape factor [-]; mu_3: third moment of the crystal size distribution, taken as solid volume / k_v [m^3]; M: molecular weight of the pure solid [g/mol]; 1000: g per kg"
ASSUMPTIONS = [
    "Pure solid species A (rho_solid = 1230 kg/m^3, mw = 100 g/mol from the test database)",
    "Solid volume V = k_v * mu_3 when mass is not specified, and m = rho_s V",
    "Moles must describe the finalized phase inventory, not the raw constructor argument",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (moment-based crystal mass m = rho k_v mu_3); IUPAC Green Book n = m/M"
# Algebraic check; eps-substituted zero fractions perturb the density by ~1e-16.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    rho_A, M_A = 1230.0, 100.0
    worst = 0.0
    for kv, mu3 in [(1.0, 1e-3), (0.5, 4e-4)]:
        moments = np.array([1e10, 1e4, 1e-2, mu3])
        w = np.array([1.0, 0.0, 0.0, 0.0, 0.0])
        sol = SolidPhase(path, mass=0, mass_frac=w, moments=moments, kv=kv)
        expected = 1000.0 * rho_A * kv * mu3 / M_A  # mol
        got = float(np.sum(np.atleast_1d(sol.moles)))
        worst = max(worst, abs(got - expected) / max(abs(expected), 1e-300))
    return worst

```
</details>


### i50_c3: For a pure solid of fixed density and molecular weight, moles per unit solid volume equal the molar density, independent of the amount of solid.

**Statement.** For a pure solid, moles divided by solid volume must equal the molar density 1000*rho_s/M (mol/m^3), independent of the amount of solid.

$$
\frac{n_{\mathrm{solid}}}{V_{\mathrm{solid}}} = \frac{1000\,\rho_s}{M}
$$

**Symbols.** n_solid: moles in solid phase [mol]; V_solid: solid volume [m^3]; rho_s: solid mass density [kg/m^3]; M: molecular weight [g/mol]; 1000: g per kg

**Assumptions.**
- Pure species B (rho_solid = 864.7 kg/m^3, mw = 50 g/mol from the test database), so molar density is 17294 mol/m^3
- Moments are supplied so the constructor sets vol = mass / density
- Molar density is intensive: identical for any solid mass

**Code under test.** Constructs SolidPhase at two different masses with a pure-B mass fraction, then compares sol.moles/sol.vol to the independently calculated molar density. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. For pure B, converting density to g/m^3 and dividing by g/mol gives mol/m^3. The test uses two masses, and the constructor sets volume from mass and density, so a mass-to-moles unit error changes the tested ratio while the independently computed expected molar density remains fixed.

**Problems noted.**
- The expected value assumes pure-component density; the constructor technically includes epsilon-sized contributions from nominally absent species, negligible at the chosen tolerance.
- The supplied moments do not determine volume in this test because mass is nonzero; volume is set from mass and density.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.999); post: pass (1.47e-15).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). IUPAC Green Book (Quantities, Units and Symbols in Physical Chemistry): amount concentration c = n/V = rho/M

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 50
KIND = "dimensional"
STATEMENT = "For a pure solid, moles divided by solid volume must equal the molar density 1000*rho_s/M (mol/m^3), independent of the amount of solid."
EQUATION = r"\frac{n_{\mathrm{solid}}}{V_{\mathrm{solid}}} = \frac{1000\,\rho_s}{M}"
SYMBOLS = "n_solid: moles in solid phase [mol]; V_solid: solid volume [m^3]; rho_s: solid mass density [kg/m^3]; M: molecular weight [g/mol]; 1000: g per kg"
ASSUMPTIONS = [
    "Pure species B (rho_solid = 864.7 kg/m^3, mw = 50 g/mol from the test database), so molar density is 17294 mol/m^3",
    "Moments are supplied so the constructor sets vol = mass / density",
    "Molar density is intensive: identical for any solid mass",
]
REFERENCE = "IUPAC Green Book (Quantities, Units and Symbols in Physical Chemistry): amount concentration c = n/V = rho/M"
# Algebraic check; only round-off and eps-substituted zero fractions (~1e-16).
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    rho_B, M_B = 864.7, 50.0
    expected = 1000.0 * rho_B / M_B  # mol/m^3
    worst = 0.0
    for mass in (0.5, 3.0):
        moments = np.array([1e10, 1e4, 1e-2, 1e-3])
        w = np.array([0.0, 1.0, 0.0, 0.0, 0.0])
        sol = SolidPhase(path, mass=mass, mass_frac=w, moments=moments, kv=1)
        got = float(np.sum(np.atleast_1d(sol.moles))) / float(sol.vol)
        worst = max(worst, abs(got - expected) / expected)
    return worst

```
</details>


## #51: High: [Phases] SolidPhase.updatePhase drops shape factor kv when recomputing mass and volume

Category: conservation · touched: `PharmaPy/Phases.py` · pre `0d5142d9a1` → post `ad72512c43`


### i51_c1: For a total-population number distribution, solid volume is the shape factor times its third moment; solid mass is density times volume.

**Statement.** After SolidPhase.updatePhase(distrib=n), the solid volume must equal the volumetric shape factor times the third moment of the number distribution, and the solid mass must equal the solid density times that volume.

$$
V_s = k_v \int_{x_0}^{x_N} n(x)\,x^3\,dx \cdot 10^{-18}, \qquad m_s = \rho_s V_s
$$

**Symbols.** V_s: solid (crystal) volume [m^3]; k_v: volumetric shape factor [-]; n(x): total-population number-based crystal size distribution [#/um]; x: characteristic crystal size [um]; 10^{-18}: um^3 to m^3 conversion; m_s: solid mass [kg]; rho_s: solid density of pure component A in tests/Flowsheet/data/compound_database.json (rho_solid = 1230 kg/m^3)

**Assumptions.**
- distrib passed to updatePhase is a number distribution on a total-population basis [#/um]
- Single crystal volume is k_v x^3 (shape-factor definition), so the total crystal volume is k_v mu_3
- Solid density is constant (temperature-independent rho_solid), and the solid is pure component A
- mu_3 is evaluated with the trapezoidal rule on the given uniform grid (exact for the discrete integral used)

**Code under test.** `SolidPhase.updatePhase(distrib=...)`, which recalculates moments, then sets `vol` and `mass`. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **fragile**, high confidence. The physical relation is sound, and the check independently forms the distribution’s third moment instead of reading it from the phase. However, it uses the same trapezoidal rule and grid convention as `getMoments` without allowing for a different valid discretization. Under the rubric, that makes the check fragile.

**Problems noted.**
- The independently computed expected moment shares the implementation’s trapezoidal quadrature convention; a correct implementation using another quadrature convention could be rejected.
- The constructor replaces zero mass fractions with machine epsilon, so the computed mixture density is only approximately the stated pure-component density, though the difference should be negligible at this tolerance.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1); post: pass (1.3e-15).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (2nd ed., 1988), moment definitions and shape factors

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 0
KIND = "dimensional"
STATEMENT = ("After SolidPhase.updatePhase(distrib=n), the solid volume must equal the volumetric shape "
             "factor times the third moment of the number distribution, and the solid mass must equal "
             "the solid density times that volume.")
EQUATION = r"V_s = k_v \int_{x_0}^{x_N} n(x)\,x^3\,dx \cdot 10^{-18}, \qquad m_s = \rho_s V_s"
SYMBOLS = ("V_s: solid (crystal) volume [m^3]; k_v: volumetric shape factor [-]; n(x): total-population "
           "number-based crystal size distribution [#/um]; x: characteristic crystal size [um]; "
           "10^{-18}: um^3 to m^3 conversion; m_s: solid mass [kg]; rho_s: solid density of pure "
           "component A in tests/Flowsheet/data/compound_database.json (rho_solid = 1230 kg/m^3)")
ASSUMPTIONS = [
    "distrib passed to updatePhase is a number distribution on a total-population basis [#/um]",
    "Single crystal volume is k_v x^3 (shape-factor definition), so the total crystal volume is k_v mu_3",
    "Solid density is constant (temperature-independent rho_solid), and the solid is pure component A",
    "mu_3 is evaluated with the trapezoidal rule on the given uniform grid (exact for the discrete integral used)",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (2nd ed., 1988), moment definitions and shape factors"
# The check is purely algebraic: the residual comes from floating-point summation order
# (~1e-14). A missing k_v=0.5 gives a residual of 1.0.
TOLERANCE = 1e-9


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    mass_frac = [1.0, 0.0, 0.0, 0.0, 0.0]
    rho_A = 1230.0  # [kg/m^3] rho_solid of A in the database
    kv = 0.5

    x = np.linspace(10.0, 500.0, 50)  # [um]
    n_init = 5.0e5 * np.exp(-0.5 * ((x - 150.0) / 40.0) ** 2)  # [#/um]
    n_new = 1.0e6 * np.exp(-0.5 * ((x - 200.0) / 60.0) ** 2)  # [#/um]

    phase = SolidPhase(path, mass_frac=list(mass_frac), x_distrib=x,
                       distrib=n_init, kv=kv)
    phase.updatePhase(distrib=n_new.copy())

    f = n_new * x ** 3
    mu3 = float(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(x))) * 1e-18  # [m^3]
    vol_exp = kv * mu3
    mass_exp = rho_A * vol_exp

    r_vol = abs(float(phase.vol) - vol_exp) / max(abs(vol_exp), 1e-300)
    r_mass = abs(float(phase.mass) - mass_exp) / max(abs(mass_exp), 1e-300)
    return float(max(r_vol, r_mass))

```
</details>


### i51_c2: At fixed distribution, grid, composition, temperature, and density, construction and updating should yield the same solid volume and mass; both should scale linearly with the volumetric shape factor.

**Statement.** The solid volume and mass from a number distribution are state functions of that distribution: building a SolidPhase from n (mass=0) or updating a different SolidPhase to n by updatePhase gives the same volume and mass, and both scale linearly with the shape factor k_v.

$$
V_s^{\mathrm{update}}(n;k_v) = V_s^{\mathrm{ctor}}(n;k_v),\quad m_s^{\mathrm{update}}(n;k_v) = m_s^{\mathrm{ctor}}(n;k_v),\quad \frac{V_s^{\mathrm{update}}(n;k_{v,1})}{V_s^{\mathrm{update}}(n;k_{v,2})} = \frac{k_{v,1}}{k_{v,2}}
$$

**Symbols.** V_s: solid volume [m^3]; m_s: solid mass [kg]; n: total-population number distribution [#/um]; k_v: volumetric shape factor [-]; superscript ctor: SolidPhase constructed with mass=0 and distrib=n; superscript update: SolidPhase constructed from another distribution then updatePhase(distrib=n)

**Assumptions.**
- With mass=0, the constructor treats distrib as a number distribution [#/um] and stores it unchanged, which is the same basis updatePhase requires
- Crystal volume is k_v * mu_3, so it is linear in k_v at fixed distribution
- Solid density depends only on composition and temperature, which are the same in all compared objects

**Code under test.** `SolidPhase.__init__` and `SolidPhase.updatePhase(distrib=...)`. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. This is a valid metamorphic comparison between two code paths and between two shape-factor inputs. The physical state-function relation requires equivalent distribution states to produce equivalent volume and mass, while the shape-factor relation requires linear scaling. The paired inputs differ, and plausible omissions of the shape factor or update/construction inconsistencies would break the checks.

**Problems noted.**
- The relation requires matching grid, composition, and temperature across objects; the candidate does use matching values.
- The constructor’s zero mass fractions are replaced by machine epsilon, equally in each object, producing a negligible departure from exactly pure component A.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (3); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (2nd ed., 1988), moment definitions and shape factors

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 0
KIND = "metamorphic"
STATEMENT = ("The solid volume and mass from a number distribution are state functions of that distribution: "
             "building a SolidPhase from n (mass=0) or updating a different SolidPhase to n by updatePhase "
             "gives the same volume and mass, and both scale linearly with the shape factor k_v.")
EQUATION = r"V_s^{\mathrm{update}}(n;k_v) = V_s^{\mathrm{ctor}}(n;k_v),\quad m_s^{\mathrm{update}}(n;k_v) = m_s^{\mathrm{ctor}}(n;k_v),\quad \frac{V_s^{\mathrm{update}}(n;k_{v,1})}{V_s^{\mathrm{update}}(n;k_{v,2})} = \frac{k_{v,1}}{k_{v,2}}"
SYMBOLS = ("V_s: solid volume [m^3]; m_s: solid mass [kg]; n: total-population number distribution [#/um]; "
           "k_v: volumetric shape factor [-]; superscript ctor: SolidPhase constructed with mass=0 and distrib=n; "
           "superscript update: SolidPhase constructed from another distribution then updatePhase(distrib=n)")
ASSUMPTIONS = [
    "With mass=0, the constructor treats distrib as a number distribution [#/um] and stores it unchanged, which is the same basis updatePhase requires",
    "Crystal volume is k_v * mu_3, so it is linear in k_v at fixed distribution",
    "Solid density depends only on composition and temperature, which are the same in all compared objects",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (2nd ed., 1988), moment definitions and shape factors"
# The paths differ only in floating-point evaluation order (~1e-15). If k_v is dropped in
# either path, the residual is O(1) (k_v = 0.5 and 0.25 are used).
TOLERANCE = 1e-9


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    mass_frac = [1.0, 0.0, 0.0, 0.0, 0.0]

    x = np.linspace(10.0, 500.0, 50)  # [um]
    n_init = 5.0e5 * np.exp(-0.5 * ((x - 150.0) / 40.0) ** 2)  # [#/um]
    n_new = 1.0e6 * np.exp(-0.5 * ((x - 200.0) / 60.0) ** 2)  # [#/um]

    res = []
    vols = {}
    for kv in (0.5, 0.25):
        ctor = SolidPhase(path, mass=0, mass_frac=list(mass_frac),
                          x_distrib=x, distrib=n_new.copy(), kv=kv)
        upd = SolidPhase(path, mass=0, mass_frac=list(mass_frac),
                         x_distrib=x, distrib=n_init.copy(), kv=kv)
        upd.updatePhase(distrib=n_new.copy())

        v_c, v_u = float(ctor.vol), float(upd.vol)
        m_c, m_u = float(ctor.mass), float(upd.mass)
        res.append(abs(v_u - v_c) / max(abs(v_c), 1e-300))
        res.append(abs(m_u - m_c) / max(abs(m_c), 1e-300))
        vols[kv] = v_u

    ratio = vols[0.5] / max(abs(vols[0.25]), 1e-300)
    res.append(abs(ratio - 2.0) / 2.0)
    return float(max(res))

```
</details>


### i51_c3: The stored moment vector has the configured length, and each entry is the corresponding size-distribution moment converted to SI size units.

**Statement.** After updatePhase(distrib=n), the stored moment vector must keep the configured number of moments num_mom, and each entry must be the n-th moment of the new distribution in SI units [m^n].

$$
\mu_j = 10^{-6 j}\int_{x_0}^{x_N} n(x)\,x^{j}\,dx,\quad j = 0,\dots,N_\mu - 1,\qquad \dim(\boldsymbol{\mu}) = N_\mu
$$

**Symbols.** mu_j: j-th moment of the total-population crystal size distribution [m^j] (mu_0 is a count [-]); n(x): number distribution [#/um]; x: crystal size [um]; 10^{-6j}: um^j to m^j conversion; N_mu: number of moments configured at construction (num_mom = 5 here)

**Assumptions.**
- num_mom passed to the constructor sets the size of the moment state vector (orders 0..num_mom-1)
- distrib passed to updatePhase is a number distribution [#/um] on a total-population basis
- Moments are evaluated with the trapezoidal rule on the given grid

**Code under test.** `SolidPhase.updatePhase(distrib=...)`, including its recalculation of `moments`. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **fragile**, high confidence. The vector-length requirement and unit conversion are physically and dimensionally consistent with this model. The expected values are independently formed from the new distribution, but use the same trapezoidal quadrature convention as `getMoments`; without allowance for discretization differences, the check is fragile under the rubric.

**Problems noted.**
- The expected moments reuse the implementation’s trapezoidal grid convention; another valid numerical integration convention could produce different values.
- The check uses a particular finite grid and distribution, so it validates that case rather than general moment accuracy.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1); post: pass (2.71e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (2nd ed., 1988), definition of CSD moments

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 0
KIND = "dimensional"
STATEMENT = ("After updatePhase(distrib=n), the stored moment vector must keep the configured number of "
             "moments num_mom, and each entry must be the n-th moment of the new distribution in SI units [m^n].")
EQUATION = r"\mu_j = 10^{-6 j}\int_{x_0}^{x_N} n(x)\,x^{j}\,dx,\quad j = 0,\dots,N_\mu - 1,\qquad \dim(\boldsymbol{\mu}) = N_\mu"
SYMBOLS = ("mu_j: j-th moment of the total-population crystal size distribution [m^j] (mu_0 is a count [-]); "
           "n(x): number distribution [#/um]; x: crystal size [um]; 10^{-6j}: um^j to m^j conversion; "
           "N_mu: number of moments configured at construction (num_mom = 5 here)")
ASSUMPTIONS = [
    "num_mom passed to the constructor sets the size of the moment state vector (orders 0..num_mom-1)",
    "distrib passed to updatePhase is a number distribution [#/um] on a total-population basis",
    "Moments are evaluated with the trapezoidal rule on the given grid",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (2nd ed., 1988), definition of CSD moments"
# This is an algebraic check, so summation round-off is ~1e-14. A wrong vector size
# (e.g., 4 instead of 5 entries) returns a residual of 1.0.
TOLERANCE = 1e-9


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    mass_frac = [1.0, 0.0, 0.0, 0.0, 0.0]
    num_mom = 5

    x = np.linspace(10.0, 500.0, 50)  # [um]
    n_init = 5.0e5 * np.exp(-0.5 * ((x - 150.0) / 40.0) ** 2)  # [#/um]
    n_new = 1.0e6 * np.exp(-0.5 * ((x - 200.0) / 60.0) ** 2)  # [#/um]

    phase = SolidPhase(path, mass=0, mass_frac=list(mass_frac), x_distrib=x,
                       distrib=n_init.copy(), num_mom=num_mom, kv=1.0)
    phase.updatePhase(distrib=n_new.copy())

    mom = np.atleast_1d(np.asarray(phase.moments, dtype=float)).ravel()
    if mom.size != num_mom:
        return 1.0

    res = []
    for j in range(num_mom):
        f = n_new * x ** j
        mu_j = float(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(x))) * (1e-6) ** j
        res.append(abs(mom[j] - mu_j) / max(abs(mu_j), 1e-300))
    return float(max(res))

```
</details>


## #52: High: [MixedPhases] Slurry and Cake volume calculations omit solid shape factor kv

Category: conservation · touched: `PharmaPy/MixedPhases.py` · pre `bcb8f2314d` → post `05f94e0867`


### i52_c1: For a two-phase slurry with additive liquid and crystal volumes, the liquid occupies the remainder after accounting for the shape-corrected solid volume fraction.

**Statement.** When a Slurry is built from volume-normalized moments, the liquid volume plus the true solid volume (shape factor kv times the third moment, times the slurry volume) must equal the slurry volume.

$$
V_{L} + k_v\,\mu_3\,V = V
$$

**Symbols.** V: total slurry volume [m^3]; V_L: volume assigned to the liquid phase (Liquid_1) [m^3]; k_v: volumetric shape factor of the crystals [-]; mu_3: third moment of the CSD per unit slurry volume [m^3 (characteristic length)^3 / m^3 slurry], so k_v*mu_3 is the solid volume fraction [-]

**Assumptions.**
- Two-phase slurry (one liquid, one solid); volumes are additive, with no voids or gas
- Particle volume is k_v L^3, so the solid volume fraction is k_v*mu_3, not mu_3
- Moments are given per unit slurry volume (the moments-based branch of Slurry.Phases)
- Phases are lightweight stubs that expose the interface Slurry uses; only the volume split is checked

**Code under test.** Slurry.Phases moment-based branch; checks the assigned Liquid_1.vol against the independently calculated volume split and closure. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The physical solid fraction is k_v times the normalized third moment under the stated assumptions. The expected liquid volume is calculated directly from the input volume, moment, and shape factor, then compared with the setter's assigned liquid volume. The stub enthalpy methods support the setter's energy-balance call without supplying the expected volume.

**Problems noted.**
- The SYMBOLS text gives a confusing dimensional description for \mu_3; it should identify it as a dimensionless volume-normalized third moment when physical size and number-density units are used consistently.
- The closure residual is algebraically redundant with the expected-liquid-volume residual, though both compare against the independent physical expectation.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.143); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (2nd ed.), moment definitions and volume shape factor

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("When a Slurry is built from volume-normalized moments, the liquid volume plus the true solid "
             "volume (shape factor kv times the third moment, times the slurry volume) must equal the slurry volume.")
EQUATION = r"V_{L} + k_v\,\mu_3\,V = V"
SYMBOLS = ("V: total slurry volume [m^3]; V_L: volume assigned to the liquid phase (Liquid_1) [m^3]; "
           "k_v: volumetric shape factor of the crystals [-]; mu_3: third moment of the CSD per unit slurry volume "
           "[m^3 (characteristic length)^3 / m^3 slurry], so k_v*mu_3 is the solid volume fraction [-]")
ASSUMPTIONS = [
    "Two-phase slurry (one liquid, one solid); volumes are additive, with no voids or gas",
    "Particle volume is k_v L^3, so the solid volume fraction is k_v*mu_3, not mu_3",
    "Moments are given per unit slurry volume (the moments-based branch of Slurry.Phases)",
    "Phases are lightweight stubs that expose the interface Slurry uses; only the volume split is checked",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (2nd ed.), moment definitions and volume shape factor"
TOLERANCE = 1e-9  # purely algebraic; only floating-point round-off is expected (~1e-16)


def residual() -> float:
    import numpy as np
    from PharmaPy.MixedPhases import Slurry

    class LiquidStub:
        def __init__(self, vol, rho=1000.0, cp=4000.0, temp=300.0):
            self.transferred_from_uo = False
            self.num_species = 1
            self.rho = rho
            self.cp = cp
            self.temp = temp
            self.vol = vol
            self.mass = vol * rho
            self.mass_flow = self.mass

        def updatePhase(self, vol=None, mass=None, mass_flow=None, **kw):
            if vol is not None:
                self.vol = vol
                self.mass = vol * self.rho
            if mass is not None:
                self.mass = mass
                self.vol = mass / self.rho
            if mass_flow is not None:
                self.mass_flow = mass_flow

        def getDensity(self, temp=None, basis='mass', **kw):
            return self.rho

        def getEnthalpy(self, temp=None, basis='mass', **kw):
            T = self.temp if temp is None else temp
            return self.cp * (T - 298.15)

    class SolidStub:
        def __init__(self, kv, mass, rho=1500.0, cp=1200.0, temp=300.0):
            self.transferred_from_uo = False
            self.kv = kv
            self.rho = rho
            self.cp = cp
            self.temp = temp
            self.mass = mass
            self.mass_flow = mass
            self.vol = mass / rho
            self.moments = None
            self.x_distrib = None
            self.distrib = None

        def updatePhase(self, moments=None, mass=None, distrib=None, x_distrib=None, **kw):
            if moments is not None:
                self.moments = np.asarray(moments, dtype=float)
            if mass is not None:
                self.mass = mass
                self.vol = mass / self.rho

        def getDensity(self, temp=None, basis='mass', **kw):
            return self.rho

        def getEnthalpy(self, temp=None, basis='mass', **kw):
            T = self.temp if temp is None else temp
            return self.cp * (T - 298.15)

    worst = 0.0
    for kv, mu3, V in [(0.5, 0.2, 2.0), (np.pi / 6, 0.3, 0.5), (1.0, 0.1, 1.0)]:
        phi = kv * mu3  # independent physical solid volume fraction
        moments = np.array([1e12, 1e6, 1.0, mu3])
        liq = LiquidStub(vol=V)
        sol = SolidStub(kv=kv, mass=1500.0 * phi * V)
        sl = Slurry(vol=V, moments=moments)
        sl.Phases = [liq, sol]

        v_liq_expected = V * (1.0 - phi)
        r1 = abs(sl.Liquid_1.vol - v_liq_expected) / V
        # closure: liquid + solid volume equals slurry volume
        r2 = abs(sl.Liquid_1.vol + phi * V - V) / V
        worst = max(worst, r1, r2)
    return float(worst)

```
</details>


### i52_c2: For a cake whose bulk volume consists of solid material and pore space, the packed solid fraction times cake volume equals the true crystal volume.

**Statement.** A packed filter cake's solid volume, which is the cake volume times the packed solid fraction (1 - porosity), must equal the true crystal volume, kv times the third moment.

$$
V_{cake}\,(1-\varepsilon) = k_v\,\mu_3
$$

**Symbols.** V_cake: cake volume (Cake.cake_vol) [m^3]; epsilon: cake porosity (void fraction) [-]; k_v: volumetric shape factor [-]; mu_3: unscaled third moment of the solid phase [m^3] (the total of particle-size cubed)

**Assumptions.**
- Cake consists of crystals plus pores; the solid fraction of the bulk volume is 1 - porosity
- Particle volume is k_v L^3, so total crystal volume is k_v*mu_3
- Solid_1.moments[3] is the extensive (unscaled) third moment
- Porosity is supplied by a stub (fixed value), so the check isolates the volume bookkeeping

**Code under test.** Cake.Phases setter; compares Cake.cake_vol with the independently computed k_v times the supplied extensive moment divided by the solid fraction. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The expected cake volume follows from crystal volume divided by the packed solid fraction. It is computed from the stub's input moment, shape factor, and fixed porosity, independently of Cake.cake_vol. The setter also calls get_alpha, for which the stub supplies the needed distribution, grid, density, and porosity attributes.

**Problems noted.**
- The result depends on the stated extensive-moment basis; callers supplying a concentration-normalized third moment would need to convert it before using this relation.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Svarovsky, Solid-Liquid Separation (cake filtration: porosity and cake volume relations)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("A packed filter cake's solid volume, which is the cake volume times the packed solid fraction "
             "(1 - porosity), must equal the true crystal volume, kv times the third moment.")
EQUATION = r"V_{cake}\,(1-\varepsilon) = k_v\,\mu_3"
SYMBOLS = ("V_cake: cake volume (Cake.cake_vol) [m^3]; epsilon: cake porosity (void fraction) [-]; "
           "k_v: volumetric shape factor [-]; mu_3: unscaled third moment of the solid phase [m^3] "
           "(the total of particle-size cubed)")
ASSUMPTIONS = [
    "Cake consists of crystals plus pores; the solid fraction of the bulk volume is 1 - porosity",
    "Particle volume is k_v L^3, so total crystal volume is k_v*mu_3",
    "Solid_1.moments[3] is the extensive (unscaled) third moment",
    "Porosity is supplied by a stub (fixed value), so the check isolates the volume bookkeeping",
]
REFERENCE = "Svarovsky, Solid-Liquid Separation (cake filtration: porosity and cake volume relations)"
TOLERANCE = 1e-9  # algebraic identity; only round-off error expected


def residual() -> float:
    import numpy as np
    from PharmaPy.MixedPhases import Cake

    class LiquidStub:
        def __init__(self):
            self.transferred_from_uo = False
            self.num_species = 1
            self.temp = 300.0

        def getDensity(self, temp=None, basis='mass', **kw):
            return 1000.0

    class SolidStub:
        def __init__(self, kv, mu3, porosity):
            self.transferred_from_uo = False
            self.kv = kv
            self.moments = np.array([1e9, 1e3, 1e-3, mu3])
            self.x_distrib = np.linspace(10.0, 100.0, 10)  # um
            self.distrib = np.ones(10)
            self._por = porosity
            self.temp = 300.0

        def getPorosity(self, *a, **kw):
            return self._por

        def getDensity(self, temp=None, basis='mass', **kw):
            return 1500.0

    worst = 0.0
    for kv, mu3, por in [(0.5, 2e-3, 0.4), (np.pi / 6, 5e-4, 0.35), (1.0, 1e-3, 0.5)]:
        cake = Cake(num_discr=5)
        cake.Phases = [LiquidStub(), SolidStub(kv, mu3, por)]
        solid_vol = kv * mu3  # true crystal volume [m^3]
        expected = solid_vol / (1.0 - por)
        r = abs(cake.cake_vol - expected) / expected
        worst = max(worst, r)
    return float(worst)

```
</details>


### i52_c3: For a two-phase stream with additive phase volumes and constant phase densities, the phase volumetric flows sum to the slurry volumetric flow, and the slurry mass flow equals the sum of each phase density times its volumetric flow.

**Statement.** For a SlurryStream built from volume-normalized moments, the phase volumetric flows must add up to the stream flow, the solid flow must be kv*mu3 times it, and the total mass flow must equal the sum over phases of density times volumetric flow.

$$
\frac{\dot m_L}{\rho_L} + \dot V_S = \dot V,\quad \dot V_S = k_v\mu_3\dot V,\quad \dot m = \rho_L(1-k_v\mu_3)\dot V + \rho_S k_v\mu_3\dot V
$$

**Symbols.** V_dot: stream volumetric flow [m^3/s]; m_dot_L: liquid mass flow [kg/s]; rho_L, rho_S: liquid and solid mass densities [kg/m^3]; V_dot_S: solid volumetric flow (Solid_1.vol_flow) [m^3/s]; m_dot: slurry mass flow (mass_flow) [kg/s]; k_v: volumetric shape factor [-]; mu_3: third moment per unit slurry volume [m^3/m^3]

**Assumptions.**
- Two-phase stream with additive volumes and constant phase densities
- Solid volume fraction is k_v*mu_3
- Phases are stubs that expose constant density and linear enthalpy; both phases are at the same temperature

**Code under test.** SlurryStream.Phases moment-based branch; checks the assigned solid volumetric flow, volume closure using liquid mass flow divided by liquid density, and slurry mass flow against independently calculated input-based expectations. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The test derives the phase shares from the input moment and shape factor, and derives mass flow from those shares and the supplied densities. Those expectations do not call getFractions or reuse the setter's computed output. The relations are required by additive volumes and mass conservation under the stated assumptions.

**Problems noted.**
- The candidate's first equation omits an explicit liquid volumetric-flow output; its check infers that flow as Liquid_1.mass_flow/rho_L, which is valid only under its constant-density assumption.
- The candidate describes the moments as [m^3/m^3], a compact notation that should be understood as a dimensionless normalized third moment with consistent particle-size and number-density units.

**Execution.** did not trigger (holds before and after). Pre: pass (1.36e-16); post: pass (1.36e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (2nd ed.); standard mixture mass/volume balances

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("For a SlurryStream built from volume-normalized moments, the phase volumetric flows must add up "
             "to the stream flow, the solid flow must be kv*mu3 times it, and the total mass flow must equal the "
             "sum over phases of density times volumetric flow.")
EQUATION = r"\frac{\dot m_L}{\rho_L} + \dot V_S = \dot V,\quad \dot V_S = k_v\mu_3\dot V,\quad \dot m = \rho_L(1-k_v\mu_3)\dot V + \rho_S k_v\mu_3\dot V"
SYMBOLS = ("V_dot: stream volumetric flow [m^3/s]; m_dot_L: liquid mass flow [kg/s]; rho_L, rho_S: liquid and "
           "solid mass densities [kg/m^3]; V_dot_S: solid volumetric flow (Solid_1.vol_flow) [m^3/s]; "
           "m_dot: slurry mass flow (mass_flow) [kg/s]; k_v: volumetric shape factor [-]; "
           "mu_3: third moment per unit slurry volume [m^3/m^3]")
ASSUMPTIONS = [
    "Two-phase stream with additive volumes and constant phase densities",
    "Solid volume fraction is k_v*mu_3",
    "Phases are stubs that expose constant density and linear enthalpy; both phases are at the same temperature",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (2nd ed.); standard mixture mass/volume balances"
TOLERANCE = 1e-9  # algebraic; round-off only


def residual() -> float:
    import numpy as np
    from PharmaPy.MixedPhases import SlurryStream

    RHO_L, RHO_S = 1000.0, 1500.0

    class LiquidStub:
        def __init__(self):
            self.transferred_from_uo = False
            self.num_species = 1
            self.temp = 300.0
            self.mass_flow = 0.0
            self.mass = 0.0
            self.vol = 0.0

        def updatePhase(self, mass_flow=None, vol=None, mass=None, **kw):
            if mass_flow is not None:
                self.mass_flow = mass_flow
            if vol is not None:
                self.vol = vol
            if mass is not None:
                self.mass = mass

        def getDensity(self, temp=None, basis='mass', **kw):
            return RHO_L

        def getEnthalpy(self, temp=None, basis='mass', **kw):
            T = self.temp if temp is None else temp
            return 4000.0 * (T - 298.15)

    class SolidStub:
        def __init__(self, kv):
            self.transferred_from_uo = False
            self.kv = kv
            self.temp = 300.0
            self.moments = None
            self.mass_flow = 0.0
            self.vol_flow = 0.0

        def updatePhase(self, moments=None, **kw):
            if moments is not None:
                self.moments = np.asarray(moments, dtype=float)

        def getDensity(self, temp=None, basis='mass', **kw):
            return RHO_S

        def getEnthalpy(self, temp=None, basis='mass', **kw):
            T = self.temp if temp is None else temp
            return 1200.0 * (T - 298.15)

    worst = 0.0
    for kv, mu3, Vdot in [(0.5, 0.2, 1e-3), (np.pi / 6, 0.3, 2e-4)]:
        phi = kv * mu3
        st = SlurryStream(vol_flow=Vdot, moments=np.array([1e12, 1e6, 1.0, mu3]))
        st.Phases = [LiquidStub(), SolidStub(kv)]

        vs_exp = phi * Vdot
        m_exp = RHO_L * (1 - phi) * Vdot + RHO_S * phi * Vdot
        r1 = abs(st.Solid_1.vol_flow - vs_exp) / Vdot
        r2 = abs(st.Liquid_1.mass_flow / RHO_L + st.Solid_1.vol_flow - Vdot) / Vdot
        r3 = abs(st.mass_flow - m_exp) / m_exp
        worst = max(worst, r1, r2, r3)
    return float(worst)

```
</details>


## #58: Medium: [Distillation] Outlet streams pass mole fractions as mole_conc

Category: basis · touched: `PharmaPy/Distillation.py` · pre `61679f416f` → post `daed6697b2`


### i58_c1: For an ideal liquid mixture with additive pure-component molar volumes, each species’ molar concentration is its mole fraction divided by the mixture’s molar volume.

**Statement.** The molar concentration of every species in each distillation outlet stream equals its mole fraction times the total molar density of the liquid mixture, where that density follows from ideal volume additivity of the pure-component molar volumes.

$$
c_{k,i} = \frac{x_{k,i}}{\sum_j x_{k,j} M_j / \rho_j}, \quad k \in \{D, B\}
$$

**Symbols.** c_{k,i}: molar concentration of species i in outlet k (OutletDistillate.mole_conc / OutletBottom.mole_conc) [mol/L]; x_{k,i}: specified outlet mole fraction (x_dist, x_bot) [-]; M_j: molar mass of species j [g/mol]; rho_j: pure-liquid mass density of species j [kg/m^3]; M_j/rho_j: pure molar volume [L/mol].

**Assumptions.**
- Ideal liquid mixing: the mixture volume is the mole-weighted sum of pure-component molar volumes (no excess volume), which matches PharmaPy's liquid density model.
- Pure liquid densities are constant (rho_liq from the database, not temperature dependent).
- x_dist and x_bot passed to retrieve_results are mole fractions summing to 1.

**Code under test.** DistillationColumn.retrieve_results creates OutletDistillate and OutletBottom; LiquidStream derives mole_conc from the supplied mole_frac. The test invokes the changed outlet-construction path and compares the resulting concentrations with an independently calculated mixture-volume relation. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The test computes mixture molar volume directly from the outlet mole fractions and database molar masses and densities, then checks each species concentration. PharmaPy’s fraction-to-concentration calculation uses the same ideal-volume-additivity law. Passing mole fractions to the streams lets them derive concentrations on the proper basis; passing those fractions as concentrations does not.

**Problems noted.**
- The law depends on PharmaPy’s ideal volume-additivity model; it is not a universal law for nonideal liquid mixtures.
- The test relies on the database and stream species orders agreeing.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.921); post: pass (5.37e-17).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids, 5th ed. (ideal-solution molar volume / Amagat's law)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 58
KIND = "dimensional"
STATEMENT = ("The molar concentration of every species in each distillation outlet stream equals its mole "
             "fraction times the total molar density of the liquid mixture, where that density follows "
             "from ideal volume additivity of the pure-component molar volumes.")
EQUATION = r"c_{k,i} = \frac{x_{k,i}}{\sum_j x_{k,j} M_j / \rho_j}, \quad k \in \{D, B\}"
SYMBOLS = ("c_{k,i}: molar concentration of species i in outlet k (OutletDistillate.mole_conc / "
           "OutletBottom.mole_conc) [mol/L]; x_{k,i}: specified outlet mole fraction (x_dist, x_bot) [-]; "
           "M_j: molar mass of species j [g/mol]; rho_j: pure-liquid mass density of species j [kg/m^3]; "
           "M_j/rho_j: pure molar volume [L/mol].")
ASSUMPTIONS = [
    "Ideal liquid mixing: the mixture volume is the mole-weighted sum of pure-component molar volumes "
    "(no excess volume), which matches PharmaPy's liquid density model.",
    "Pure liquid densities are constant (rho_liq from the database, not temperature dependent).",
    "x_dist and x_bot passed to retrieve_results are mole fractions summing to 1.",
]
REFERENCE = "Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids, 5th ed. (ideal-solution molar volume / Amagat's law)"
TOLERANCE = 1e-6  # purely algebraic in float64; the bug gives an O(10) relative error (missing factor of molar density)


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Streams import LiquidStream
    from PharmaPy.Distillation import DistillationColumn

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        db = json.load(f)
    names = list(db.keys())  # A, B, C, D, solvent
    mw = np.array([float(db[n]["mw"]) for n in names])         # g/mol
    rho = np.array([float(db[n]["rho_liq"]) for n in names])   # kg/m^3

    F = 10.0
    z = np.array([0.3, 0.2, 0.1, 0.1, 0.3])
    d = np.array([2.9, 0.8, 0.2, 0.0, 0.1])   # distillate species flows [mol/s]
    b = F * z - d                              # bottoms species flows [mol/s]
    D, B = d.sum(), b.sum()
    x_d, x_b = d / D, b / B

    feed = LiquidStream(path, temp=350.0, mole_flow=F, mole_frac=z, verbose=False)
    col = DistillationColumn(pres=101325.0, q_feed=1.0, LK="A", HK="B",
                             perc_LK=95.0, perc_HK=5.0)
    col.Inlet = feed

    n_pl = 2
    w = np.linspace(0, 1, n_pl + 1)[:, None]
    x_prof = (1 - w) * x_d + w * x_b
    T = np.array([350.0, 360.0, 370.0])
    col.retrieve_results(n_pl, x_prof, x_prof.copy(), T, B, D, 2.0, 1,
                         x_d, x_b, 1.0, 1.5)

    res = 0.0
    for stream, x in ((col.OutletDistillate, x_d), (col.OutletBottom, x_b)):
        c_tot = 1.0 / np.dot(x, mw / rho)       # mol/L
        c_exp = x * c_tot
        c_got = np.asarray(stream.mole_conc, dtype=float).ravel()
        res = max(res, float(np.max(np.abs(c_got - c_exp)) / max(np.max(np.abs(c_exp)), 1e-30)))
    return res

```
</details>


### i58_c2: For each nonreacting species at steady state, feed molar flow equals the sum of outlet molar flows; an outlet molar flow is its volumetric flow times its molar concentration.

**Statement.** Species moles are conserved across the column when the outlet species flows are computed on the concentration basis, i.e. volumetric flow times molar concentration, of the outlet streams.

$$
F z_i = \sum_{k \in \{D,B\}} 1000\, Q_k\, c_{k,i} \quad \forall i
$$

**Symbols.** F: feed molar flow [mol/s]; z_i: feed mole fraction of species i [-]; Q_k: volumetric flow of outlet k (vol_flow) [m^3/s]; c_{k,i}: molar concentration of species i in outlet k (mole_conc) [mol/L]; 1000: L per m^3.

**Assumptions.**
- Steady state with no reaction: the species balance F z_i = D x_{D,i} + B x_{B,i} holds for the imposed split (built that way in the test).
- The volumetric flow of each outlet stream is consistent with its molar flow and liquid density.
- mole_conc is reported in mol/L and vol_flow in m^3/s.

**Code under test.** DistillationColumn.retrieve_results constructs the outlet LiquidStreams. The residual uses their vol_flow and mole_conc to recover outlet species flows, then checks both each stream’s total molar-flow identity and the species balance. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The expected feed species flows are calculated from the independently specified feed flow and composition, while the outlet species flows are reconstructed from the returned streams’ volumetric flows and concentrations. The 1000 factor correctly converts m³/s × mol/L to mol/s. The proposed basis fix allows LiquidStream to derive concentrations and volumetric flow consistently from the outlet mole fractions and molar flows.

**Problems noted.**
- The balance applies to the test’s steady, nonreacting split; it would need additional terms for reaction or accumulation.
- The test relies on the feed and outlet vectors sharing the database species order.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.921); post: pass (2.96e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Seader, Henley & Roper, Separation Process Principles (steady-state component material balance)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 58
KIND = "balance_closure"
STATEMENT = ("Species moles are conserved across the column when the outlet species flows are computed "
             "on the concentration basis, i.e. volumetric flow times molar concentration, of the outlet streams.")
EQUATION = r"F z_i = \sum_{k \in \{D,B\}} 1000\, Q_k\, c_{k,i} \quad \forall i"
SYMBOLS = ("F: feed molar flow [mol/s]; z_i: feed mole fraction of species i [-]; Q_k: volumetric flow "
           "of outlet k (vol_flow) [m^3/s]; c_{k,i}: molar concentration of species i in outlet k (mole_conc) "
           "[mol/L]; 1000: L per m^3.")
ASSUMPTIONS = [
    "Steady state with no reaction: the species balance F z_i = D x_{D,i} + B x_{B,i} holds for the "
    "imposed split (built that way in the test).",
    "The volumetric flow of each outlet stream is consistent with its molar flow and liquid density.",
    "mole_conc is reported in mol/L and vol_flow in m^3/s.",
]
REFERENCE = "Seader, Henley & Roper, Separation Process Principles (steady-state component material balance)"
TOLERANCE = 1e-6  # algebraic; the basis bug breaks closure by a factor of the molar density (~10)


def residual() -> float:
    import numpy as np
    from PharmaPy.Streams import LiquidStream
    from PharmaPy.Distillation import DistillationColumn

    path = "tests/Flowsheet/data/compound_database.json"
    F = 10.0
    z = np.array([0.3, 0.2, 0.1, 0.1, 0.3])
    d = np.array([2.9, 0.8, 0.2, 0.0, 0.1])
    b = F * z - d
    D, B = d.sum(), b.sum()
    x_d, x_b = d / D, b / B

    feed = LiquidStream(path, temp=350.0, mole_flow=F, mole_frac=z, verbose=False)
    col = DistillationColumn(pres=101325.0, q_feed=1.0, LK="A", HK="B",
                             perc_LK=95.0, perc_HK=5.0)
    col.Inlet = feed

    n_pl = 2
    w = np.linspace(0, 1, n_pl + 1)[:, None]
    x_prof = (1 - w) * x_d + w * x_b
    T = np.array([350.0, 360.0, 370.0])
    col.retrieve_results(n_pl, x_prof, x_prof.copy(), T, B, D, 2.0, 1,
                         x_d, x_b, 1.0, 1.5)

    out = np.zeros_like(z)
    res = 0.0
    for stream, flow in ((col.OutletDistillate, D), (col.OutletBottom, B)):
        c = np.asarray(stream.mole_conc, dtype=float).ravel()
        q = float(stream.vol_flow)
        out += 1000.0 * q * c
        # also the stream's own total-moles identity on the concentration basis
        res = max(res, abs(1000.0 * q * c.sum() - flow) / flow)
    feed_sp = F * z
    res = max(res, float(np.max(np.abs(out - feed_sp)) / np.max(feed_sp)))
    return res

```
</details>


### i58_c3: For a homogeneous mixture, partial mass concentrations sum to the mixture mass density, and their normalized values equal species mass fractions calculated from mole fractions and molar masses.

**Statement.** In each distillation outlet stream, the partial mass concentrations sum to the mixture mass density (mass flow over volumetric flow), and each one divided by that density equals the species mass fraction obtained from the mole fractions and molar masses.

$$
\sum_i \rho_{k,i} = \frac{\dot m_k}{Q_k}, \qquad \frac{\rho_{k,i}}{\sum_j \rho_{k,j}} = \frac{x_{k,i} M_i}{\sum_j x_{k,j} M_j}
$$

**Symbols.** rho_{k,i}: mass concentration (partial density) of species i in outlet k (mass_conc) [kg/m^3]; \dot m_k: outlet mass flow (mass_flow) [kg/s]; Q_k: outlet volumetric flow (vol_flow) [m^3/s]; x_{k,i}: outlet mole fraction (x_dist, x_bot) [-]; M_i: molar mass [g/mol].

**Assumptions.**
- Single homogeneous liquid phase in each outlet stream.
- x_dist and x_bot are mole fractions; the conversion to mass fraction needs only the molar masses.
- mass_conc is in kg/m^3, consistent with mass_flow [kg/s] and vol_flow [m^3/s].

**Code under test.** DistillationColumn.retrieve_results constructs the outlet LiquidStreams. The residual checks that their mass_conc sums to mass_flow/vol_flow and that normalized partial mass concentrations match mass fractions computed from the specified mole fractions and database molar masses. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. Both checked identities follow from mixture mass concentration and mass-fraction definitions. PharmaPy computes mass_conc from mole_conc and molar mass, and derives stream flow quantities from composition and the specified molar flow. Supplying mole fractions through the changed outlet path makes these quantities consistent; supplying mole fractions as concentrations breaks the density identity.

**Problems noted.**
- The mixture-density identity assumes the reported partial mass concentrations cover all species in the outlet.
- The test relies on database and stream species ordering being identical.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.921); post: pass (2.46e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena, 2nd ed. (definitions of mass concentration and mixture density)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 58
KIND = "dimensional"
STATEMENT = ("In each distillation outlet stream, the partial mass concentrations sum to the mixture mass "
             "density (mass flow over volumetric flow), and each one divided by that density equals the "
             "species mass fraction obtained from the mole fractions and molar masses.")
EQUATION = r"\sum_i \rho_{k,i} = \frac{\dot m_k}{Q_k}, \qquad \frac{\rho_{k,i}}{\sum_j \rho_{k,j}} = \frac{x_{k,i} M_i}{\sum_j x_{k,j} M_j}"
SYMBOLS = ("rho_{k,i}: mass concentration (partial density) of species i in outlet k (mass_conc) [kg/m^3]; "
           "\\dot m_k: outlet mass flow (mass_flow) [kg/s]; Q_k: outlet volumetric flow (vol_flow) [m^3/s]; "
           "x_{k,i}: outlet mole fraction (x_dist, x_bot) [-]; M_i: molar mass [g/mol].")
ASSUMPTIONS = [
    "Single homogeneous liquid phase in each outlet stream.",
    "x_dist and x_bot are mole fractions; the conversion to mass fraction needs only the molar masses.",
    "mass_conc is in kg/m^3, consistent with mass_flow [kg/s] and vol_flow [m^3/s].",
]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena, 2nd ed. (definitions of mass concentration and mixture density)"
TOLERANCE = 1e-6  # algebraic identities; with the bug, sum(mass_conc) = mean molar mass [g/mol] instead of ~1000 kg/m^3


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Streams import LiquidStream
    from PharmaPy.Distillation import DistillationColumn

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        db = json.load(f)
    mw = np.array([float(db[n]["mw"]) for n in db.keys()])

    F = 10.0
    z = np.array([0.3, 0.2, 0.1, 0.1, 0.3])
    d = np.array([2.9, 0.8, 0.2, 0.0, 0.1])
    b = F * z - d
    D, B = d.sum(), b.sum()
    x_d, x_b = d / D, b / B

    feed = LiquidStream(path, temp=350.0, mole_flow=F, mole_frac=z, verbose=False)
    col = DistillationColumn(pres=101325.0, q_feed=1.0, LK="A", HK="B",
                             perc_LK=95.0, perc_HK=5.0)
    col.Inlet = feed

    n_pl = 2
    w = np.linspace(0, 1, n_pl + 1)[:, None]
    x_prof = (1 - w) * x_d + w * x_b
    T = np.array([350.0, 360.0, 370.0])
    col.retrieve_results(n_pl, x_prof, x_prof.copy(), T, B, D, 2.0, 1,
                         x_d, x_b, 1.0, 1.5)

    res = 0.0
    for stream, x in ((col.OutletDistillate, x_d), (col.OutletBottom, x_b)):
        mc = np.asarray(stream.mass_conc, dtype=float).ravel()
        rho_mix = float(stream.mass_flow) / float(stream.vol_flow)
        res = max(res, abs(mc.sum() - rho_mix) / rho_mix)
        w_exp = x * mw / np.dot(x, mw)
        res = max(res, float(np.max(np.abs(mc / mc.sum() - w_exp))))
    return res

```
</details>


## #59: Medium: [Distillation] VLE calls drop gamma_model and use ideal activity coefficients

Category: thermo_model · touched: `PharmaPy/Distillation.py` · pre `1dd85bcf38` → post `515e3db55a`


### i59_c1: At a specified liquid composition and temperature, relative volatility to the heavy key is the ratio of the species’ equilibrium ratios. Shortcut volatility evaluated at the column-model bubble point must use that same activity model for both the bubble point and K-values.

**Statement.** The relative volatility returned by the shortcut design must be evaluated at the bubble temperature of the liquid under the same activity-coefficient model the column uses, i.e. alpha_i = gamma_i P_i^sat(T_b) / (gamma_HK P_HK^sat(T_b)) with sum_i x_i gamma_i P_i^sat(T_b) = P.

$$
\alpha_{i}=\frac{\gamma_i(x,T_b)\,P_i^{sat}(T_b)}{\gamma_{HK}(x,T_b)\,P_{HK}^{sat}(T_b)},\quad \sum_i x_i\,\gamma_i(x,T_b)\,P_i^{sat}(T_b)=P
$$

**Symbols.** alpha_i: relative volatility of species i to heavy key [-]; gamma_i: UNIQUAC liquid activity coefficient [-]; P_i^sat: Antoine vapour pressure 10^(A-B/(T+C)) [Pa]; T_b: bubble temperature of liquid x at pressure P [K]; x_i: liquid mole fraction [-]; P: column pressure [Pa]

**Assumptions.**
- Modified Raoult's law: ideal vapour, activity-coefficient liquid, no Poynting correction
- Synthetic binary with UNIQUAC r_i = q_i = q'_i = 1 so the combinatorial term vanishes
- Symmetric interaction energies a_12 = a_21, tau_ij = exp(-a_ij/(R T)), R = 8.314 J/mol/K
- Both species subcritical (t_crit set far above operating temperatures), so no Henry-law branch

**Code under test.** DistillationColumn.get_alpha, which obtains a bubble point and then calls getKeqVLE; the patch under review passes gamma_model to both equilibrium calculations. (exercises the change: yes)

**Kind** bounds; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The reference computes the bubble point from the modified-Raoult summation equation and computes K-values from the resulting temperature and UNIQUAC activity coefficients. It then forms the heavy-key-normalized ratio. This independently checks both that the bubble point uses the selected activity model and that the returned volatility uses it at that temperature. The pre-patch get_alpha uses the default ideal bubble point, so the check can detect the mismatch addressed by the patch.

**Problems noted.**
- The oracle is specialized to its synthetic binary and stated UNIQUAC parameter choices; it does not validate other activity models or database parameter sets.
- The candidate’s custom bubble solver uses a fixed 300–1200 K bracket, which is suitable only for its chosen inputs.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.112); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Abrams & Prausnitz, AIChE J. 21 (1975) 116 (UNIQUAC); Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (modified Raoult's law, bubble point)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 59
KIND = "bounds"
STATEMENT = ("The relative volatility returned by the shortcut design must be evaluated at the "
             "bubble temperature of the liquid under the same activity-coefficient model the column "
             "uses, i.e. alpha_i = gamma_i P_i^sat(T_b) / (gamma_HK P_HK^sat(T_b)) with "
             "sum_i x_i gamma_i P_i^sat(T_b) = P.")
EQUATION = (r"\alpha_{i}=\frac{\gamma_i(x,T_b)\,P_i^{sat}(T_b)}{\gamma_{HK}(x,T_b)\,P_{HK}^{sat}(T_b)},"
            r"\quad \sum_i x_i\,\gamma_i(x,T_b)\,P_i^{sat}(T_b)=P")
SYMBOLS = ("alpha_i: relative volatility of species i to heavy key [-]; gamma_i: UNIQUAC liquid activity "
           "coefficient [-]; P_i^sat: Antoine vapour pressure 10^(A-B/(T+C)) [Pa]; T_b: bubble temperature "
           "of liquid x at pressure P [K]; x_i: liquid mole fraction [-]; P: column pressure [Pa]")
ASSUMPTIONS = [
    "Modified Raoult's law: ideal vapour, activity-coefficient liquid, no Poynting correction",
    "Synthetic binary with UNIQUAC r_i = q_i = q'_i = 1 so the combinatorial term vanishes",
    "Symmetric interaction energies a_12 = a_21, tau_ij = exp(-a_ij/(R T)), R = 8.314 J/mol/K",
    "Both species subcritical (t_crit set far above operating temperatures), so no Henry-law branch",
]
REFERENCE = ("Abrams & Prausnitz, AIChE J. 21 (1975) 116 (UNIQUAC); Smith, Van Ness & Abbott, "
             "Introduction to Chemical Engineering Thermodynamics (modified Raoult's law, bubble point)")
# Code bubble point uses scipy.newton (tol ~1.5e-8 K); reference uses brentq at 1e-12 K.
# Induced alpha error is ~1e-10 relative; a wrong (ideal) bubble T shifts alpha by >1e-3.
TOLERANCE = 1e-6

_P = 1.0e5  # [Pa]
_R = 8.314  # [J/mol/K]
_ANT = [[8.0, 1500.0, -40.0], [8.0, 1900.0, -40.0]]  # log10(Pa), K, K
_A12 = 3000.0  # [J/mol]


def _psat(T):
    import numpy as np
    return np.array([10.0 ** (a - b / (T + c)) for a, b, c in _ANT])


def _gamma(x, T):
    import numpy as np
    a = np.array([[0.0, _A12], [_A12, 0.0]])
    tau = np.exp(-a / (_R * T))
    n = len(x)
    lng = np.zeros(n)
    for i in range(n):
        s_i = sum(x[j] * tau[j][i] for j in range(n))
        term = 0.0
        for j in range(n):
            den = sum(x[k] * tau[k][j] for k in range(n))
            term += x[j] * tau[i][j] / den
        lng[i] = 1.0 - np.log(s_i) - term
    return np.exp(lng)


def _bubble(x):
    import numpy as np
    from scipy.optimize import brentq
    f = lambda T: float(np.sum(x * _gamma(x, T) * _psat(T))) / _P - 1.0
    return brentq(f, 300.0, 1200.0, xtol=1e-12, rtol=1e-13, maxiter=500)


def _phase():
    import numpy as np
    from PharmaPy.Phases import LiquidPhase
    ph = LiquidPhase.__new__(LiquidPhase)
    ph.name_species = ['light', 'heavy']
    ph.num_species = 2
    ph.p_vap = np.array(_ANT, dtype=float)
    ph.t_crit = np.array([5000.0, 5000.0])
    ph.henry_constant = np.array([np.nan, np.nan])
    ph.ri = np.ones(2)
    ph.qi = np.ones(2)
    ph.qip = np.ones(2)
    ph.amk = np.array([[0.0, _A12], [_A12, 0.0]])
    ph.pres = _P
    ph.temp = 500.0
    ph.mole_frac = np.array([0.5, 0.5])
    ph.mole_flow = 1.0
    ph._name = None
    return ph


def residual() -> float:
    import numpy as np
    from PharmaPy.Distillation import DistillationColumn

    col = DistillationColumn(pres=_P, q_feed=1.0, LK='light', HK='heavy',
                             perc_LK=95.0, perc_HK=5.0, gamma_model='UNIQUAC')
    col._Inlet = _phase()
    col.name_species = ['light', 'heavy']
    col.num_species = 2
    col.LK_index = 0
    col.HK_index = 1

    worst = 0.0
    for x in (np.array([0.3, 0.7]), np.array([0.8, 0.2]), np.array([0.05, 0.95])):
        Tb = _bubble(x)
        k = _gamma(x, Tb) * _psat(Tb) / _P
        alpha_ref = k / k[1]
        alpha = np.asarray(col.get_alpha(_P, x.copy()), dtype=float)
        rel = np.max(np.abs(alpha - alpha_ref) / np.maximum(np.abs(alpha_ref), 1e-300))
        worst = max(worst, float(rel))
    return worst

```
</details>


### i59_c2: At the feed bubble point, species volatility ordering for key classification must be determined from the equilibrium ratios of the selected activity model at the feed composition and temperature.

**Statement.** The volatility ranking the column uses to classify species against the keys must follow the K-values K_i = gamma_i P_i^sat / P of the column's own activity model, evaluated at the feed bubble point under that model; a strongly non-ideal feed can reverse the ranking you get from pure-component vapour pressures alone.

$$
\mathrm{rank}\big(K_i\big)_{\downarrow},\; K_i=\frac{\gamma_i(z,T_b)P_i^{sat}(T_b)}{P},\; \sum_i z_i K_i = 1
$$

**Symbols.** K_i: vapour-liquid equilibrium ratio of species i [-]; gamma_i: UNIQUAC activity coefficient at feed composition [-]; P_i^sat: Antoine vapour pressure [Pa]; T_b: feed bubble temperature under the same model [K]; z_i: feed mole fraction [-]; P: column pressure [Pa]

**Assumptions.**
- Modified Raoult's law with ideal vapour
- Synthetic binary, UNIQUAC r = q = q' = 1 (no combinatorial term), symmetric a_12 = a_21 = 4114 J/mol
- Feed z = (0.9 light, 0.1 heavy): gamma_heavy/gamma_light ~ 3 exceeds Psat_light/Psat_heavy ~ 1.3, so under the model the nominally heavy species is more volatile in this feed
- Both species subcritical (no Henry-law branch)

**Code under test.** DistillationColumn.global_material_bce, which computes the feed bubble point, K-values, and sorted_by_volatility; the patch under review passes feed composition and gamma_model to these calculations. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 0.5 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The reference independently computes the feed bubble point and K-values under UNIQUAC, then compares their ordering with the column’s stored volatility order. A strong ranking margin avoids sensitivity to root-solver noise. The pre-patch method uses the default ideal bubble point and K-values, while the patch supplies the selected activity model and feed composition.

**Problems noted.**
- This is an absolute oracle comparison rather than a metamorphic relation, despite KIND being labeled metamorphic.
- It tests one synthetic binary and one feed composition; it does not establish correct ranking for arbitrary mixtures or near-ties.
- The specified synthetic feed is intentionally non-ideal, so its nominal light/heavy labels need not match the volatility order at that feed condition.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Abrams & Prausnitz, AIChE J. 21 (1975) 116; Seader, Henley & Roper, Separation Process Principles (K-values with activity coefficients, key-component selection)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 59
KIND = "metamorphic"
STATEMENT = ("The volatility ranking the column uses to classify species against the keys must follow "
             "the K-values K_i = gamma_i P_i^sat / P of the column's own activity model, evaluated at "
             "the feed bubble point under that model; a strongly non-ideal feed can reverse the ranking "
             "you get from pure-component vapour pressures alone.")
EQUATION = (r"\mathrm{rank}\big(K_i\big)_{\downarrow},\; K_i=\frac{\gamma_i(z,T_b)P_i^{sat}(T_b)}{P},"
            r"\; \sum_i z_i K_i = 1")
SYMBOLS = ("K_i: vapour-liquid equilibrium ratio of species i [-]; gamma_i: UNIQUAC activity coefficient "
           "at feed composition [-]; P_i^sat: Antoine vapour pressure [Pa]; T_b: feed bubble temperature "
           "under the same model [K]; z_i: feed mole fraction [-]; P: column pressure [Pa]")
ASSUMPTIONS = [
    "Modified Raoult's law with ideal vapour",
    "Synthetic binary, UNIQUAC r = q = q' = 1 (no combinatorial term), symmetric a_12 = a_21 = 4114 J/mol",
    "Feed z = (0.9 light, 0.1 heavy): gamma_heavy/gamma_light ~ 3 exceeds Psat_light/Psat_heavy ~ 1.3, "
    "so under the model the nominally heavy species is more volatile in this feed",
    "Both species subcritical (no Henry-law branch)",
]
REFERENCE = ("Abrams & Prausnitz, AIChE J. 21 (1975) 116; Seader, Henley & Roper, Separation Process "
             "Principles (K-values with activity coefficients, key-component selection)")
# Discrete check: 0 if ranking matches, 1 otherwise. The reference ln(K_heavy/K_light) margin is ~0.9,
# far from the tie, so solver noise cannot flip it; also returns 1 if the margin assumption fails.
TOLERANCE = 0.5

_P = 1.0e5  # [Pa]
_R = 8.314  # [J/mol/K]
_ANT = [[8.0, 1500.0, -40.0], [8.0, 1550.0, -40.0]]
_A12 = 8.314 * 540.0 * 0.9162907318741551  # [J/mol], tau ~ 0.4 near 540 K


def _psat(T):
    import numpy as np
    return np.array([10.0 ** (a - b / (T + c)) for a, b, c in _ANT])


def _gamma(x, T):
    import numpy as np
    a = np.array([[0.0, _A12], [_A12, 0.0]])
    tau = np.exp(-a / (_R * T))
    n = len(x)
    lng = np.zeros(n)
    for i in range(n):
        s_i = sum(x[j] * tau[j][i] for j in range(n))
        term = 0.0
        for j in range(n):
            den = sum(x[k] * tau[k][j] for k in range(n))
            term += x[j] * tau[i][j] / den
        lng[i] = 1.0 - np.log(s_i) - term
    return np.exp(lng)


def _bubble(x):
    import numpy as np
    from scipy.optimize import brentq
    f = lambda T: float(np.sum(x * _gamma(x, T) * _psat(T))) / _P - 1.0
    return brentq(f, 300.0, 1200.0, xtol=1e-12, rtol=1e-13, maxiter=500)


def _phase():
    import numpy as np
    from PharmaPy.Phases import LiquidPhase
    ph = LiquidPhase.__new__(LiquidPhase)
    ph.name_species = ['light', 'heavy']
    ph.num_species = 2
    ph.p_vap = np.array(_ANT, dtype=float)
    ph.t_crit = np.array([5000.0, 5000.0])
    ph.henry_constant = np.array([np.nan, np.nan])
    ph.ri = np.ones(2)
    ph.qi = np.ones(2)
    ph.qip = np.ones(2)
    ph.amk = np.array([[0.0, _A12], [_A12, 0.0]])
    ph.pres = _P
    ph.temp = 500.0
    ph.mole_frac = np.array([0.9, 0.1])
    ph.mole_flow = 1.0
    ph._name = None
    return ph


def residual() -> float:
    import warnings
    import numpy as np
    from PharmaPy.Distillation import DistillationColumn

    z = np.array([0.9, 0.1])
    Tb = _bubble(z)
    k_ref = _gamma(z, Tb) * _psat(Tb) / _P
    if abs(np.log(k_ref[1] / k_ref[0])) < 0.2:  # test design guard: need a clear ranking
        return 1.0
    names = ['light', 'heavy']
    expected = [names[i] for i in np.argsort(k_ref)[::-1]]

    col = DistillationColumn(pres=_P, q_feed=1.0, LK='light', HK='heavy',
                             perc_LK=95.0, perc_HK=5.0, gamma_model='UNIQUAC')
    col._Inlet = _phase()
    col.name_species = names
    col.num_species = 2
    col.LK_index = 0
    col.HK_index = 1
    col.feed_flowrate = 1.0
    col.z_feed = z.copy()

    with warnings.catch_warnings(), np.errstate(all='ignore'):
        warnings.simplefilter('ignore')
        col.global_material_bce(z_feed=z.copy())

    return 0.0 if list(col.sorted_by_volatility) == expected else 1.0

```
</details>


### i59_c3: For a liquid at its bubble-point temperature and pressure, the vapor composition obtained from equilibrium ratios sums to one; equivalently, the temperature residual sum_i x_i K_i - 1 is zero.

**Statement.** On every equilibrium stage of the dynamic column, the bubble-point (temperature) residual sum_i x_i K_i - 1, i.e. sum_i y_i - 1, must vanish when the stage temperature is the bubble temperature of its liquid under the column's activity model.

$$
r_n=\sum_i x_{n,i}\,\frac{\gamma_i(x_n,T_n)P_i^{sat}(T_n)}{P}-1=0\quad\text{for } T_n=T_b(x_n)
$$

**Symbols.** r_n: temperature residual of stage n [-]; x_{n,i}: liquid mole fraction of species i on stage n [-]; gamma_i: UNIQUAC activity coefficient [-]; P_i^sat: Antoine vapour pressure [Pa]; T_n: stage temperature [K], set to the model bubble temperature T_b(x_n); P: column pressure [Pa]

**Assumptions.**
- Each stage is an equilibrium stage obeying modified Raoult's law with ideal vapour
- Synthetic binary, UNIQUAC r = q = q' = 1, symmetric a_12 = a_21 = 3000 J/mol, R = 8.314 J/mol/K
- Both species subcritical (no Henry-law branch)
- Feed/flow parameters do not affect the stage bubble-point constraint

**Code under test.** DynamicDistillation.material_balances, which calculates K-values, forms the temperature residual as sum_i x_i(K_i-1), and returns it in the first column. The patch under review passes gamma_model to its K-value calculation. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The reference independently solves the bubble-point equation for each stage composition. The candidate then calls the dynamic material-balance method at those temperatures and checks its algebraic temperature residual. That residual is exactly sum_i x_i K_i - 1, so a mismatch in the activity model used by the column’s K-value call is detectable. The pre-patch method uses ideal K-values, whereas the patch supplies the configured model.

**Problems noted.**
- The check isolates only the temperature residual column; it does not verify component material-balance derivatives or the full dynamic model.
- It covers a synthetic binary and five chosen compositions, not all possible stage states.
- The reference root is solved with a fixed 300–1200 K bracket, appropriate to the supplied synthetic parameters.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.336); post: pass (1.14e-13).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Abrams & Prausnitz, AIChE J. 21 (1975) 116; Seader, Henley & Roper, Separation Process Principles (MESH equations, summation equation sum y = 1)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 59
KIND = "balance_closure"
STATEMENT = ("On every equilibrium stage of the dynamic column, the bubble-point (temperature) "
             "residual sum_i x_i K_i - 1, i.e. sum_i y_i - 1, must vanish when the stage temperature is "
             "the bubble temperature of its liquid under the column's activity model.")
EQUATION = (r"r_n=\sum_i x_{n,i}\,\frac{\gamma_i(x_n,T_n)P_i^{sat}(T_n)}{P}-1=0"
            r"\quad\text{for } T_n=T_b(x_n)")
SYMBOLS = ("r_n: temperature residual of stage n [-]; x_{n,i}: liquid mole fraction of species i on "
           "stage n [-]; gamma_i: UNIQUAC activity coefficient [-]; P_i^sat: Antoine vapour pressure [Pa]; "
           "T_n: stage temperature [K], set to the model bubble temperature T_b(x_n); P: column pressure [Pa]")
ASSUMPTIONS = [
    "Each stage is an equilibrium stage obeying modified Raoult's law with ideal vapour",
    "Synthetic binary, UNIQUAC r = q = q' = 1, symmetric a_12 = a_21 = 3000 J/mol, R = 8.314 J/mol/K",
    "Both species subcritical (no Henry-law branch)",
    "Feed/flow parameters do not affect the stage bubble-point constraint",
]
REFERENCE = ("Abrams & Prausnitz, AIChE J. 21 (1975) 116; Seader, Henley & Roper, Separation Process "
             "Principles (MESH equations, summation equation sum y = 1)")
# Reference T_b from brentq at xtol 1e-12 K -> |r| ~ d ln P/dT * 1e-12 ~ 1e-13. Omitting gamma
# (ideal K) gives |r| of order 0.1-0.5, so 1e-6 cleanly separates the two.
TOLERANCE = 1e-6

_P = 1.0e5  # [Pa]
_R = 8.314  # [J/mol/K]
_ANT = [[8.0, 1500.0, -40.0], [8.0, 1900.0, -40.0]]
_A12 = 3000.0  # [J/mol]


def _psat(T):
    import numpy as np
    return np.array([10.0 ** (a - b / (T + c)) for a, b, c in _ANT])


def _gamma(x, T):
    import numpy as np
    a = np.array([[0.0, _A12], [_A12, 0.0]])
    tau = np.exp(-a / (_R * T))
    n = len(x)
    lng = np.zeros(n)
    for i in range(n):
        s_i = sum(x[j] * tau[j][i] for j in range(n))
        term = 0.0
        for j in range(n):
            den = sum(x[k] * tau[k][j] for k in range(n))
            term += x[j] * tau[i][j] / den
        lng[i] = 1.0 - np.log(s_i) - term
    return np.exp(lng)


def _bubble(x):
    import numpy as np
    from scipy.optimize import brentq
    f = lambda T: float(np.sum(x * _gamma(x, T) * _psat(T))) / _P - 1.0
    return brentq(f, 300.0, 1200.0, xtol=1e-12, rtol=1e-13, maxiter=500)


def _phase():
    import numpy as np
    from PharmaPy.Phases import LiquidPhase
    ph = LiquidPhase.__new__(LiquidPhase)
    ph.name_species = ['light', 'heavy']
    ph.num_species = 2
    ph.p_vap = np.array(_ANT, dtype=float)
    ph.t_crit = np.array([5000.0, 5000.0])
    ph.henry_constant = np.array([np.nan, np.nan])
    ph.ri = np.ones(2)
    ph.qi = np.ones(2)
    ph.qip = np.ones(2)
    ph.amk = np.array([[0.0, _A12], [_A12, 0.0]])
    ph.pres = _P
    ph.temp = 500.0
    ph.mole_frac = np.array([0.5, 0.5])
    ph.mole_flow = 1.0
    ph._name = None
    return ph


def residual() -> float:
    import numpy as np
    from PharmaPy.Distillation import DynamicDistillation

    z_feed = np.array([0.5, 0.5])

    class _Col(DynamicDistillation):
        def get_inputs(self, time):
            return {'Inlet': {'mole_frac': z_feed.copy(), 'mole_flow': 1.0,
                              'temp': 400.0}}

    col = _Col(pres=_P, q_feed=1.0, LK='light', HK='heavy',
               perc_LK=95.0, perc_HK=5.0, gamma_model='UNIQUAC')
    col._Inlet = _phase()
    col.name_species = ['light', 'heavy']
    col.num_species = 2
    col.LK_index = 0
    col.HK_index = 1
    col.feed_flowrate = 1.0  # [mol/s]
    col.bot_flowrate = 0.5  # [mol/s]
    col.dist_flowrate = 0.5  # [mol/s]
    col.reflux = 2.0  # [-]
    col.num_feed = 2  # [-]
    col.holdup = 10.0  # [mol]

    xl = np.array([0.9, 0.7, 0.5, 0.3, 0.1])
    x = np.column_stack((xl, 1.0 - xl))
    temps = np.array([_bubble(row) for row in x])

    mat = col.material_balances(0.0, temps.copy(), x.copy())
    r = np.asarray(mat)[:, 0]
    return float(np.max(np.abs(r)))

```
</details>


## #68: Critical: [Crystallizers] Energy balances crash in adiabatic/jacket modes and mix enthalpy bases

Category: units · touched: `PharmaPy/Crystallizers.py`, `PharmaPy/MixedPhases.py` · pre `4e1ea8be5e` → post `3350574d80`


### i68_c1: Open-system energy balance: when feed and tank phases have equal specific enthalpy, crystallization and heat transfer are zero, and the feed density matches the tank liquid density, feed enthalpy input cancels the enthalpy carried by the accumulating mass, so the tank temperature does not change.

**Statement.** In an adiabatic semibatch crystallizer with no crystallization, feeding liquid whose temperature, composition and specific enthalpy equal those of every phase already in the tank cannot change the tank temperature.

$$
\Big(\sum_k m_k c_{p,k}\Big)\frac{dT}{dt} = \dot m_{in}\,\big(\hat h_{in}(T_{in}) - \hat h(T)\big) - \Delta \hat h_c\,R_c - \dot Q_{ht} \;=\; 0 \quad\text{when } T_{in}=T,\ \hat h_{in}=\hat h_k\ \forall k,\ R_c=0,\ \dot Q_{ht}=0
$$

**Symbols.** m_k: mass of phase k (liquid, solid) in the tank [kg]; c_{p,k}: specific heat of phase k [J/kg/K]; T: tank temperature [K]; T_in: feed temperature [K]; \dot m_{in} = Q\rho_{in}: feed mass flow [kg/s] (Q feed volumetric flow [m^3/s], rho_in feed liquid density [kg/m^3]); \hat h_{in}, \hat h_k: specific enthalpies of the feed and of phase k [J/kg]; \Delta\hat h_c: heat of crystallization [J/kg]; R_c: crystallization mass rate [kg/s]; \dot Q_{ht}: heat removed to the jacket [W].

**Assumptions.**
- Well-mixed tank; the feed is pure liquid with the same composition and density as the tank liquid.
- Feed temperature equals tank temperature, so feed specific enthalpy equals tank-liquid specific enthalpy.
- Case 2 (with solids): the solid phase is given the same specific enthalpy function as the liquid, so the hold-up has a single specific enthalpy and mixing cannot release or absorb heat.
- No crystallization (R_c = 0; material balance stubbed to return zero transfer) and adiabatic operation.
- Pressure-volume work and kinetic/potential energy are neglected.

**Code under test.** Calls SemibatchCryst.unit_model, which routes the inlet enthalpy into SemibatchCryst.energy_balances; compares the resulting tank-temperature derivative against the independently required zero for cases with and without solids. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The snapshot's semibatch energy balance uses both the inlet enthalpy flow and an accumulation term. With the candidate's equal phase enthalpies and matched feed/tank liquid density, those terms cancel; zero crystallization and adiabatic operation leave zero temperature derivative. The test exercises the non-MixedPhases inlet enthalpy conversion changed in the patch, and its normalized residual can expose a mass-specific versus volumetric enthalpy mismatch.

**Problems noted.**
- The test uses property stubs and a stubbed zero crystallization rate, so it validates this restricted balance case rather than general semibatch energy behavior.
- The stated equation's heat-capacity left side is a simplified constant-property form; the executable check tests the derivative cancellation directly.

**Execution.** crashes after the fix. Pre: error (AttributeError: 'SemibatchCryst' object has no attribute 'num_interp_points'); post: error (AttributeError: 'SemibatchCryst' object has no attribute 'num_interp_points').

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena, macroscopic energy balance for open systems

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("In an adiabatic semibatch crystallizer with no crystallization, feeding liquid "
             "whose temperature, composition and specific enthalpy equal those of every phase "
             "already in the tank cannot change the tank temperature.")
EQUATION = r"\Big(\sum_k m_k c_{p,k}\Big)\frac{dT}{dt} = \dot m_{in}\,\big(\hat h_{in}(T_{in}) - \hat h(T)\big) - \Delta \hat h_c\,R_c - \dot Q_{ht} \;=\; 0 \quad\text{when } T_{in}=T,\ \hat h_{in}=\hat h_k\ \forall k,\ R_c=0,\ \dot Q_{ht}=0"
SYMBOLS = ("m_k: mass of phase k (liquid, solid) in the tank [kg]; c_{p,k}: specific heat of phase k [J/kg/K]; "
           "T: tank temperature [K]; T_in: feed temperature [K]; \\dot m_{in} = Q\\rho_{in}: feed mass flow [kg/s] "
           "(Q feed volumetric flow [m^3/s], rho_in feed liquid density [kg/m^3]); \\hat h_{in}, \\hat h_k: specific "
           "enthalpies of the feed and of phase k [J/kg]; \\Delta\\hat h_c: heat of crystallization [J/kg]; "
           "R_c: crystallization mass rate [kg/s]; \\dot Q_{ht}: heat removed to the jacket [W].")
ASSUMPTIONS = [
    "Well-mixed tank; the feed is pure liquid with the same composition and density as the tank liquid.",
    "Feed temperature equals tank temperature, so feed specific enthalpy equals tank-liquid specific enthalpy.",
    "Case 2 (with solids): the solid phase is given the same specific enthalpy function as the liquid, so the hold-up "
    "has a single specific enthalpy and mixing cannot release or absorb heat.",
    "No crystallization (R_c = 0; material balance stubbed to return zero transfer) and adiabatic operation.",
    "Pressure-volume work and kinetic/potential energy are neglected.",
]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena, macroscopic energy balance for open systems"
# Correct code has only floating-point cancellation error (~1e-15 relative);
# the J/kg-vs-J/m^3 inlet enthalpy bug gives a relative residual of ~1.
TOLERANCE = 1e-6


def residual() -> float:
    import sys
    import types
    import numpy as np

    try:
        import PharmaPy.Crystallizers as C
    except ModuleNotFoundError as exc:
        if exc.name is None or not exc.name.startswith('assimulo'):
            raise
        a = types.ModuleType('assimulo')
        s = types.ModuleType('assimulo.solvers')
        s.CVode = object
        p = types.ModuleType('assimulo.problem')
        p.Explicit_Problem = object
        sys.modules['assimulo'] = a
        sys.modules['assimulo.solvers'] = s
        sys.modules['assimulo.problem'] = p
        import PharmaPy.Crystallizers as C
    from PharmaPy.MixedPhases import Slurry

    T_REF = 298.15  # [K]

    class _Phase:
        def __init__(self, rho, cp):
            self.rho = rho  # [kg/m**3]
            self.cp = cp    # [J/kg/K]
            self.temp = None

        def updatePhase(self, **kwargs):
            pass

        def getDensity(self, temp=None, basis='mass', **kwargs):
            return self.rho

        def getCp(self, temp=None, basis='mass', **kwargs):
            return self.cp

        def getEnthalpy(self, temp=None, basis='mass', **kwargs):
            return self.cp * (temp - T_REF)  # [J/kg]

    class _Solid(_Phase):
        kv = 0.5

        def __init__(self, rho, cp, mu3):
            super().__init__(rho, cp)
            self.mu3 = mu3  # total third moment [m**3]

        def getMoments(self, distrib=None, mom_num=None):
            return np.array([1.0, 1.0, 1.0, self.mu3])

    def case(vol_liq, vol_sol):
        rho_l, rho_s, cp = 850.0, 1300.0, 2000.0
        temp, q_in = 330.0, 1e-4
        conc = np.array([60.0, 790.0])  # [kg/m**3]

        liq = _Phase(rho_l, cp)
        sol = _Solid(rho_s, cp, vol_sol / _Solid.kv)
        sl = Slurry.__new__(Slurry)
        sl.Liquid_1 = liq
        sl.Solid_1 = sol

        cr = C.SemibatchCryst.__new__(C.SemibatchCryst)
        cr.Liquid_1 = liq
        cr.Solid_1 = sol
        cr.Slurry = sl
        cr.Inlet = _Phase(rho_l, cp)  # pure liquid feed, same liquid as tank
        cr.method = '1D-FVM'
        cr.scale = 1.0
        cr.controls = {}
        cr.adiabatic = True
        cr.vol_tank = 2.0
        cr.diam_tank = (4 / np.pi * cr.vol_tank) ** (1 / 3)
        cr.area_base = np.pi / 4 * cr.diam_tank ** 2
        cr.u_ht = 0.0
        cr.name_states = ['distrib', 'mass_conc', 'vol', 'temp']
        cr.dim_states = [3, 2, 1, 1]
        cr.states_uo = ['total_distrib', 'mass_conc', 'vol', 'temp']
        cr.get_inputs = lambda t: {
            'Inlet': {'vol_flow': q_in, 'temp': temp, 'distrib': np.zeros(3)},
            'Liquid_1': {'mass_conc': conc.copy()}}
        cr.material_balances = lambda *a, **k: (np.zeros(0), np.array([0.0]))

        states = np.concatenate([np.zeros(3), conc, [vol_liq], [temp]])
        out = np.ravel(np.asarray(cr.unit_model(0.0, states, None), dtype=float))
        dtemp = out[0]

        h = cp * (temp - T_REF)
        heat_cap = vol_liq * rho_l * cp + vol_sol * rho_s * cp  # [J/K]
        scale = q_in * rho_l * abs(h) / heat_cap  # [K/s]
        return abs(dtemp) / scale

    return max(case(0.8, 0.0), case(0.8, 0.2))

```
</details>


### i68_c2: A heat-capacity property evaluation must not mutate the caller's phase-volume fractions; a subsequent mixture enthalpy evaluation must therefore use the original volume partition.

**Statement.** Evaluating the slurry heat capacity must leave the phase volume fractions unchanged: the stored fractions stay in [0,1], sum to 1, and the volumetric slurry enthalpy computed afterwards from the same fractions is unchanged.

$$
\varepsilon_L+\varepsilon_S=1,\quad 0\le\varepsilon_k\le 1,\quad \tilde h_{sl}=\sum_k \varepsilon_k\,\rho_k\,\hat h_k(T)\ \text{(unaffected by a prior } c_p \text{ evaluation)}
$$

**Symbols.** \varepsilon_k: volume fraction of phase k (L liquid, S solid) in the slurry [-]; rho_k: density of phase k [kg/m^3]; \hat h_k: specific enthalpy of phase k [J/kg]; \tilde h_{sl}: slurry enthalpy per unit slurry volume [J/m^3]; T: temperature [K].

**Assumptions.**
- Two-phase slurry (one liquid, one solid) whose phase volumes add up to the slurry volume.
- Volumetric mixture enthalpy is the volume-fraction-weighted sum of phase enthalpy densities (ideal mixing).
- A property evaluation is a pure function of state; it must not change the state it is given.

**Code under test.** Calls Slurry.getCp with times_vliq both true and false for list and array inputs, then checks the input fractions, stored fractions, and the subsequent Slurry.getEnthalpy result against the original partition. (exercises the change: yes)

**Kind** bounds; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. Slurry.getCp mutates volfracs when times_vliq is true in the snapshot. The check independently specifies the original phase partition and calculates its enthalpy from the phase densities and enthalpies; it will detect the resulting mutation in both the caller's fractions and the later enthalpy evaluation. The patch copies the fractions before the transformation and separately copies the stored fractions.

**Problems noted.**
- The enthalpy relation assumes additive phase enthalpy densities; that is the mixture model used by Slurry.getEnthalpy here.
- The test checks two phases and one chosen partition, not every valid phase count or fraction.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.25); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). none confident

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 0
KIND = "bounds"
STATEMENT = ("Evaluating the slurry heat capacity must leave the phase volume fractions unchanged: "
             "the stored fractions stay in [0,1], sum to 1, and the volumetric slurry enthalpy "
             "computed afterwards from the same fractions is unchanged.")
EQUATION = r"\varepsilon_L+\varepsilon_S=1,\quad 0\le\varepsilon_k\le 1,\quad \tilde h_{sl}=\sum_k \varepsilon_k\,\rho_k\,\hat h_k(T)\ \text{(unaffected by a prior } c_p \text{ evaluation)}"
SYMBOLS = ("\\varepsilon_k: volume fraction of phase k (L liquid, S solid) in the slurry [-]; rho_k: density of phase k "
           "[kg/m^3]; \\hat h_k: specific enthalpy of phase k [J/kg]; \\tilde h_{sl}: slurry enthalpy per unit "
           "slurry volume [J/m^3]; T: temperature [K].")
ASSUMPTIONS = [
    "Two-phase slurry (one liquid, one solid) whose phase volumes add up to the slurry volume.",
    "Volumetric mixture enthalpy is the volume-fraction-weighted sum of phase enthalpy densities (ideal mixing).",
    "A property evaluation is a pure function of state; it must not change the state it is given.",
]
REFERENCE = "none confident"
# Pure algebra on O(1e8) J/m^3 quantities; round-off is ~1e-15 relative.
# The aliasing bug gives eps_S -> eps_S/eps_L (0.2 -> 0.25), a residual of ~5e-2.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.MixedPhases import Slurry

    T_REF = 298.15

    class _Phase:
        def __init__(self, rho, cp):
            self.rho, self.cp = rho, cp

        def getDensity(self, temp=None, basis='mass', **kwargs):
            return self.rho

        def getCp(self, temp=None, basis='mass', **kwargs):
            return self.cp

        def getEnthalpy(self, temp=None, basis='mass', **kwargs):
            return self.cp * (temp - T_REF)

    rho_l, rho_s, cp_l, cp_s = 850.0, 1300.0, 2000.0, 1200.0
    temp = 330.0
    eps_l, eps_s = 0.8, 0.2

    sl = Slurry.__new__(Slurry)
    sl.Liquid_1 = _Phase(rho_l, cp_l)
    sl.Solid_1 = _Phase(rho_s, cp_s)

    h_expected = (eps_l * rho_l * cp_l * (temp - T_REF)
                  + eps_s * rho_s * cp_s * (temp - T_REF))  # [J/m**3]

    worst = 0.0
    for make in (lambda: [eps_l, eps_s], lambda: np.array([eps_l, eps_s])):
        for times_vliq in (True, False):
            phis = make()
            dens = np.array([rho_l, rho_s])
            sl.getCp(temp, phis, dens, times_vliq=times_vliq)

            # input fractions must be untouched
            phis_arr = np.asarray(phis, dtype=float)
            worst = max(worst, abs(phis_arr[0] - eps_l) / eps_l,
                        abs(phis_arr[1] - eps_s) / eps_s)

            # stored fractions must be a valid partition of the volume
            stored = np.asarray(sl.epsilon, dtype=float)
            worst = max(worst, abs(stored.sum() - 1.0))
            worst = max(worst, float(np.max(np.clip(-stored, 0, None))),
                        float(np.max(np.clip(stored - 1.0, 0, None))))
            worst = max(worst, abs(stored[0] - eps_l) / eps_l,
                        abs(stored[1] - eps_s) / eps_s)

            # enthalpy evaluated with the same fractions object afterwards
            h_sp = sl.getEnthalpy(temp, phis, dens)
            worst = max(worst, abs(h_sp - h_expected) / abs(h_expected))

    return float(worst)

```
</details>


### i68_c3: For a well-mixed continuous tank with equal inlet and tank volumetric enthalpy, no crystallization, and no temperature difference driving jacket heat transfer, the tank temperature is stationary; a jacket at tank temperature with matching inlet temperature is also stationary.

**Statement.** In a solids-free continuous MSMPR tank with no crystallization and the jacket at tank temperature, feeding liquid identical in temperature and composition to the tank contents leaves the tank and jacket temperatures unchanged.

$$
\rho\,c_p\,V\frac{dT}{dt} = Q\,\big(\tilde h_{in}(T_{in}) - \tilde h(T)\big) - \Delta\hat h_c R_c V - UA\,(T-T_{ht}) = 0\ \text{ for } T_{in}=T,\ R_c=0,\ T_{ht}=T;\qquad \tilde h=\rho\,\hat h\ [\mathrm{J/m^3}]
$$

**Symbols.** rho: liquid density [kg/m^3]; c_p: liquid specific heat [J/kg/K]; V: tank volume [m^3]; T: tank temperature [K]; T_in: feed temperature [K]; Q: volumetric feed (= outlet) flow [m^3/s]; \tilde h_{in}, \tilde h: enthalpy per unit volume of the feed and of the tank contents [J/m^3]; \hat h: specific enthalpy [J/kg]; \Delta\hat h_c: heat of crystallization [J/kg]; R_c: crystallization rate per volume [kg/m^3/s]; U: overall heat-transfer coefficient [W/m^2/K]; A: heat-transfer area [m^2]; T_ht: jacket temperature [K].

**Assumptions.**
- Constant-volume, well-mixed continuous tank; feed and outlet volumetric flows are equal.
- The tank contains no solids (zero third moment) and the feed is pure liquid of the same composition and density.
- No crystallization (material balance stubbed to zero transfer rate).
- Jacket temperature and jacket inlet temperature equal the tank temperature, so no heat is exchanged.
- Pressure-volume work and kinetic/potential energy are neglected.

**Code under test.** Calls MSMPR.unit_model with a zero-solid state and stubbed zero crystallization, then checks tank and jacket temperature derivatives from MSMPR.energy_balances. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. For the zero-solid state, Slurry.getEnthalpy returns the liquid enthalpy density, while the corrected inlet branch supplies inlet specific enthalpy multiplied by liquid density. Since feed and tank temperatures and properties match, the flow term vanishes. The crystallization and jacket terms also vanish under the supplied conditions. The test uses independently calculated expected zero derivatives and a physically scaled tolerance; it exercises the inlet enthalpy change in unit_model.

**Problems noted.**
- The test fixes properties and uses a stubbed material balance, so it covers the stated zero-crystallization case rather than general continuous crystallizer behavior.
- The equation assumes constant tank volume and a single liquid phase, matching the test's solids-free state.

**Execution.** crashes after the fix. Pre: error (AttributeError: 'MSMPR' object has no attribute 'num_interp_points'); post: error (AttributeError: 'MSMPR' object has no attribute 'num_interp_points').

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena, macroscopic energy balance for open systems

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("In a solids-free continuous MSMPR tank with no crystallization and the jacket at tank "
             "temperature, feeding liquid identical in temperature and composition to the tank "
             "contents leaves the tank and jacket temperatures unchanged.")
EQUATION = r"\rho\,c_p\,V\frac{dT}{dt} = Q\,\big(\tilde h_{in}(T_{in}) - \tilde h(T)\big) - \Delta\hat h_c R_c V - UA\,(T-T_{ht}) = 0\ \text{ for } T_{in}=T,\ R_c=0,\ T_{ht}=T;\qquad \tilde h=\rho\,\hat h\ [\mathrm{J/m^3}]"
SYMBOLS = ("rho: liquid density [kg/m^3]; c_p: liquid specific heat [J/kg/K]; V: tank volume [m^3]; T: tank "
           "temperature [K]; T_in: feed temperature [K]; Q: volumetric feed (= outlet) flow [m^3/s]; \\tilde h_{in}, "
           "\\tilde h: enthalpy per unit volume of the feed and of the tank contents [J/m^3]; \\hat h: specific "
           "enthalpy [J/kg]; \\Delta\\hat h_c: heat of crystallization [J/kg]; R_c: crystallization rate per volume "
           "[kg/m^3/s]; U: overall heat-transfer coefficient [W/m^2/K]; A: heat-transfer area [m^2]; T_ht: jacket "
           "temperature [K].")
ASSUMPTIONS = [
    "Constant-volume, well-mixed continuous tank; feed and outlet volumetric flows are equal.",
    "The tank contains no solids (zero third moment) and the feed is pure liquid of the same composition and density.",
    "No crystallization (material balance stubbed to zero transfer rate).",
    "Jacket temperature and jacket inlet temperature equal the tank temperature, so no heat is exchanged.",
    "Pressure-volume work and kinetic/potential energy are neglected.",
]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena, macroscopic energy balance for open systems"
# Correct code cancels exactly up to round-off (~1e-15 relative); mixing a
# J/kg feed enthalpy with a J/m^3 hold-up enthalpy gives a relative residual of ~1.
TOLERANCE = 1e-6


def residual() -> float:
    import sys
    import types
    import numpy as np

    try:
        import PharmaPy.Crystallizers as C
    except ModuleNotFoundError as exc:
        if exc.name is None or not exc.name.startswith('assimulo'):
            raise
        a = types.ModuleType('assimulo')
        s = types.ModuleType('assimulo.solvers')
        s.CVode = object
        p = types.ModuleType('assimulo.problem')
        p.Explicit_Problem = object
        sys.modules['assimulo'] = a
        sys.modules['assimulo.solvers'] = s
        sys.modules['assimulo.problem'] = p
        import PharmaPy.Crystallizers as C
    from PharmaPy.MixedPhases import Slurry

    T_REF = 298.15

    class _Phase:
        def __init__(self, rho, cp):
            self.rho, self.cp = rho, cp
            self.temp = None

        def updatePhase(self, **kwargs):
            pass

        def getDensity(self, temp=None, basis='mass', **kwargs):
            return self.rho

        def getCp(self, temp=None, basis='mass', **kwargs):
            return self.cp

        def getEnthalpy(self, temp=None, basis='mass', **kwargs):
            return self.cp * (temp - T_REF)  # [J/kg]

    class _Solid(_Phase):
        kv = 0.5

        def getMoments(self, distrib=None, mom_num=None):
            return np.zeros(4)  # solids-free tank

    rho_l, rho_s, cp = 850.0, 1300.0, 2000.0
    temp, q_in, vol = 330.0, 1e-4, 1.0
    conc = np.array([60.0, 790.0])

    class _Utility:
        cp = 4180.0
        rho = 1000.0

        def get_inputs(self, time):
            return {'temp_in': temp, 'vol_flow': 1e-3}

    liq = _Phase(rho_l, cp)
    sol = _Solid(rho_s, 1200.0)
    sl = Slurry.__new__(Slurry)
    sl.Liquid_1 = liq
    sl.Solid_1 = sol
    sl.vol = vol  # slurry volume [m**3], picked up by complete_dict_states

    cr = C.MSMPR.__new__(C.MSMPR)
    cr.Liquid_1 = liq
    cr.Solid_1 = sol
    cr.Slurry = sl
    cr.Inlet = _Phase(rho_l, cp)
    cr._Utility = _Utility()
    cr.method = '1D-FVM'
    cr.scale = 1.0
    cr.controls = {}
    cr.adiabatic = False
    cr.u_ht = 500.0
    cr.vol_tank = 1.5
    cr.diam_tank = (4 / np.pi * cr.vol_tank) ** (1 / 3)
    cr.area_base = np.pi / 4 * cr.diam_tank ** 2
    cr.name_states = ['distrib', 'mass_conc', 'temp', 'temp_ht']
    cr.dim_states = [3, 2, 1, 1]
    cr.states_uo = ['distrib', 'mass_conc', 'temp', 'temp_ht']
    cr.get_inputs = lambda t: {
        'Inlet': {'vol_flow': q_in, 'temp': temp, 'distrib': np.zeros(3)},
        'Liquid_1': {'mass_conc': conc.copy()}}
    cr.material_balances = lambda *a, **k: (np.zeros(0), np.array([0.0]))

    states = np.concatenate([np.zeros(3), conc, [temp], [temp]])
    out = np.ravel(np.asarray(cr.unit_model(0.0, states, None), dtype=float))
    dtemp = out[0]
    dtemp_ht = out[1] if out.size > 1 else 0.0

    h = cp * (temp - T_REF)
    scale = q_in * rho_l * abs(h) / (rho_l * cp * vol)  # [K/s]
    return float(max(abs(dtemp), abs(dtemp_ht)) / scale)

```
</details>


## #72: High: [Distillation] Shortcut design crashes below Rmin and ignores q_feed in Underwood calculation

Category: thermo_model · touched: `PharmaPy/Distillation.py` · pre `660919eb5b` → post `8c7d14d806`


### i72_c1: For a binary mixture with constant relative volatility and constant molar overflow, the Underwood minimum reflux agrees with the McCabe–Thiele minimum reflux at the feed pinch for the tested feed qualities.

**Statement.** For a binary mixture with constant relative volatility and constant molar overflow, the Underwood minimum reflux must equal the McCabe-Thiele feed-pinch minimum reflux, where the pinch is the intersection of the q-line with the equilibrium curve, for any feed quality q.

$$
R_{min}=\frac{x_D-y^*}{y^*-x^*},\quad y^*=\frac{\alpha x^*}{1+(\alpha-1)x^*},\quad y^*=\frac{q\,x^*-z}{q-1}\ (q\neq1),\ x^*=z\ (q=1)
$$

**Symbols.** R_min: minimum reflux ratio L/D [-]; x_D: light-key mole fraction in distillate [-]; z: light-key mole fraction in feed [-]; q: liquid fraction of the feed, molar basis [-]; alpha: relative volatility of light key to heavy key [-]; (x*, y*): liquid/vapor mole fractions at the feed pinch [-]

**Assumptions.**
- Binary mixture with constant relative volatility, so there is no tangent pinch and Underwood is exact
- Constant molar overflow in both sections
- The minimum-reflux pinch sits at the feed (q-line / equilibrium-curve intersection)
- get_alpha is stubbed to return a constant alpha, so no thermodynamic data files are needed

**Code under test.** DistillationColumn.calc_min_reflux in the snapshot (or calc_underwood_min_reflux when present), through _code_rmin; the independent reference is calculated by solving the McCabe–Thiele q-line/equilibrium intersection in _pinch_rmin. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 0.001 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The pinch formula and Underwood equations express the same minimum-reflux condition under the stated binary, constant-relative-volatility assumptions. The reference is independently constructed from the equilibrium curve and q-line rather than from the Underwood implementation. Varying q can reveal an implementation that omits feed quality from the first Underwood equation.

**Problems noted.**
- The invariant statement says “any feed quality,” while the executable cases cover only four values in [0,1]; the limiting q=1 and q=0 branches are exercised, but superheated or subcooled feed qualities are not.
- In the supplied pre-patch snapshot, calc_min_reflux does not use q_feed in the first Underwood equation. That is a defect the candidate can expose; the candidate should be run against the implementation being evaluated.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.578); post: pass (7.66e-09).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). McCabe, Smith & Harriott, Unit Operations of Chemical Engineering (minimum reflux, McCabe-Thiele); Underwood, Chem. Eng. Prog. 44 (1948) 603

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 72
KIND = "balance_closure"
STATEMENT = ("For a binary mixture with constant relative volatility and constant molar overflow, "
             "the Underwood minimum reflux must equal the McCabe-Thiele feed-pinch minimum reflux, "
             "where the pinch is the intersection of the q-line with the equilibrium curve, for any feed quality q.")
EQUATION = r"R_{min}=\frac{x_D-y^*}{y^*-x^*},\quad y^*=\frac{\alpha x^*}{1+(\alpha-1)x^*},\quad y^*=\frac{q\,x^*-z}{q-1}\ (q\neq1),\ x^*=z\ (q=1)"
SYMBOLS = ("R_min: minimum reflux ratio L/D [-]; x_D: light-key mole fraction in distillate [-]; "
           "z: light-key mole fraction in feed [-]; q: liquid fraction of the feed, molar basis [-]; "
           "alpha: relative volatility of light key to heavy key [-]; (x*, y*): liquid/vapor mole fractions at the feed pinch [-]")
ASSUMPTIONS = [
    "Binary mixture with constant relative volatility, so there is no tangent pinch and Underwood is exact",
    "Constant molar overflow in both sections",
    "The minimum-reflux pinch sits at the feed (q-line / equilibrium-curve intersection)",
    "get_alpha is stubbed to return a constant alpha, so no thermodynamic data files are needed",
]
REFERENCE = "McCabe, Smith & Harriott, Unit Operations of Chemical Engineering (minimum reflux, McCabe-Thiele); Underwood, Chem. Eng. Prog. 44 (1948) 603"
# The Underwood root comes from L-BFGS-B with tol=1e-10 on a squared residual, so the root error
# is about 1e-5, giving an Rmin error of about 1e-5 relative. 1e-3 leaves a wide margin. The bug of
# dropping (1-q) gives relative errors of order 0.5 to 1 when q != 1.
TOLERANCE = 1e-3


def _code_rmin(alpha, z, xD, q):
    import warnings
    import numpy as np
    from PharmaPy.Distillation import DistillationColumn
    col = DistillationColumn(pres=101325.0, q_feed=q, LK='A', HK='B',
                             perc_LK=95.0, perc_HK=5.0)
    col.LK_index = 0
    col.HK_index = 1
    col.name_species = ['A', 'B']
    col.num_species = 2
    col.feed_flowrate = 1.0
    zf = np.array([z, 1.0 - z])
    col.z_feed = zf
    a = np.array([alpha, 1.0])
    col.get_alpha = lambda pres, x_frac: a.copy()
    x_dist = np.array([xD, 1.0 - xD])
    x_bot = np.array([0.05, 0.95])
    fn = getattr(col, 'calc_underwood_min_reflux', None)
    if fn is None:
        fn = col.calc_min_reflux
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        r = fn(x_dist, x_bot, 0.5, 0.5, zf)
    return float(np.asarray(r, dtype=float).ravel()[0])


def _pinch_rmin(alpha, z, xD, q):
    from scipy.optimize import brentq
    eq = lambda x: alpha * x / (1.0 + (alpha - 1.0) * x)
    if abs(q - 1.0) < 1e-14:
        xs = z
        ys = eq(z)
    elif abs(q) < 1e-14:
        ys = z
        xs = z / (alpha - (alpha - 1.0) * z)
    else:
        g = lambda x: eq(x) - (q * x - z) / (q - 1.0)
        xs = brentq(g, 0.0, z, xtol=1e-15, rtol=1e-15)
        ys = eq(xs)
    return (xD - ys) / (ys - xs)


def residual() -> float:
    cases = [(2.5, 0.5, 0.95, 1.0), (2.5, 0.5, 0.95, 0.5), (2.5, 0.5, 0.95, 0.0),
             (4.0, 0.3, 0.98, 0.3)]
    worst = 0.0
    for alpha, z, xD, q in cases:
        exp = _pinch_rmin(alpha, z, xD, q)
        got = _code_rmin(alpha, z, xD, q)
        worst = max(worst, abs(got - exp) / max(abs(exp), 1e-12))
    return worst

```
</details>


### i72_c2: For a binary mixture with constant relative volatility, the saturated-vapor and saturated-liquid Underwood minimum refluxes satisfy the stated alpha-independent relation.

**Statement.** For a binary mixture with constant relative volatility, going from a saturated-liquid feed (q=1) to a saturated-vapor feed (q=0) raises the minimum reflux by an amount fixed only by the distillate and feed compositions, whatever alpha is.

$$
R_{min}(q=0)+1-R_{min}(q=1)=\frac{x_D}{z}+\frac{1-x_D}{1-z}
$$

**Symbols.** R_min(q): Underwood minimum reflux ratio L/D at feed liquid fraction q [-]; x_D: light-key mole fraction in distillate [-]; z: light-key mole fraction in feed [-]

**Assumptions.**
- Binary mixture with constant relative volatility alpha > 1
- Constant molar overflow
- The pinch is at the feed (classical King/Underwood closed forms: R_min(q=1)=[x_D/z - alpha(1-x_D)/(1-z)]/(alpha-1), R_min(q=0)+1=[alpha x_D/z - (1-x_D)/(1-z)]/(alpha-1))
- get_alpha is stubbed to return a constant alpha

**Code under test.** DistillationColumn.calc_min_reflux in the snapshot (or calc_underwood_min_reflux when present), called at q=0 and q=1 with the same alpha, z, and xD; the comparison target is the independently stated closed-form identity. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 0.001 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. Subtracting the stated saturated-liquid closed form from the saturated-vapor closed form cancels alpha and yields the right-hand side. The two related calls constitute a meaningful metamorphic comparison, and the closed-form identity can detect an implementation that ignores or mishandles feed quality.

**Problems noted.**
- The code compares the two implementation results to an independently derived identity, but all tested cases have 0 < z < xD < 1; edge compositions are not covered.
- The snapshot's calc_min_reflux omits q_feed from its first Underwood equation, so this check is expected to expose that omission when run against the snapshot.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.741); post: pass (1.57e-08).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). King, Separation Processes (binary minimum reflux for saturated liquid and saturated vapor feeds); Underwood, Chem. Eng. Prog. 44 (1948) 603

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 72
KIND = "metamorphic"
STATEMENT = ("For a binary mixture with constant relative volatility, going from a saturated-liquid feed (q=1) "
             "to a saturated-vapor feed (q=0) raises the minimum reflux by an amount fixed only by the "
             "distillate and feed compositions, whatever alpha is.")
EQUATION = r"R_{min}(q=0)+1-R_{min}(q=1)=\frac{x_D}{z}+\frac{1-x_D}{1-z}"
SYMBOLS = ("R_min(q): Underwood minimum reflux ratio L/D at feed liquid fraction q [-]; "
           "x_D: light-key mole fraction in distillate [-]; z: light-key mole fraction in feed [-]")
ASSUMPTIONS = [
    "Binary mixture with constant relative volatility alpha > 1",
    "Constant molar overflow",
    "The pinch is at the feed (classical King/Underwood closed forms: R_min(q=1)=[x_D/z - alpha(1-x_D)/(1-z)]/(alpha-1), "
    "R_min(q=0)+1=[alpha x_D/z - (1-x_D)/(1-z)]/(alpha-1))",
    "get_alpha is stubbed to return a constant alpha",
]
REFERENCE = "King, Separation Processes (binary minimum reflux for saturated liquid and saturated vapor feeds); Underwood, Chem. Eng. Prog. 44 (1948) 603"
# Each Rmin carries about 1e-5 relative error from the bounded optimizer used to find the root.
# If q is ignored, the left-hand side drops to 1 instead of about 2, an O(1) violation.
TOLERANCE = 1e-3


def _code_rmin(alpha, z, xD, q):
    import warnings
    import numpy as np
    from PharmaPy.Distillation import DistillationColumn
    col = DistillationColumn(pres=101325.0, q_feed=q, LK='A', HK='B',
                             perc_LK=95.0, perc_HK=5.0)
    col.LK_index = 0
    col.HK_index = 1
    col.name_species = ['A', 'B']
    col.num_species = 2
    col.feed_flowrate = 1.0
    zf = np.array([z, 1.0 - z])
    col.z_feed = zf
    a = np.array([alpha, 1.0])
    col.get_alpha = lambda pres, x_frac: a.copy()
    x_dist = np.array([xD, 1.0 - xD])
    x_bot = np.array([0.05, 0.95])
    fn = getattr(col, 'calc_underwood_min_reflux', None)
    if fn is None:
        fn = col.calc_min_reflux
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        r = fn(x_dist, x_bot, 1.0, 1.0, zf)
    return float(np.asarray(r, dtype=float).ravel()[0])


def residual() -> float:
    worst = 0.0
    for alpha, z, xD in [(3.0, 0.4, 0.9), (2.0, 0.6, 0.97), (5.0, 0.25, 0.95)]:
        lhs = _code_rmin(alpha, z, xD, 0.0) + 1.0 - _code_rmin(alpha, z, xD, 1.0)
        rhs = xD / z + (1.0 - xD) / (1.0 - z)
        worst = max(worst, abs(lhs - rhs) / abs(rhs))
    return worst

```
</details>


### i72_c3: For a feasible column design, operating reflux must be at least the minimum reflux; the shortcut-design policy must therefore return R_oper >= R_min for each tested specification.

**Statement.** A feasible column needs an operating reflux at least as large as the minimum reflux, so the operating reflux chosen by shortcut design must satisfy R >= R_min for every user specification (None, a positive value below R_min, a negative multiplier >= 1, or a value above R_min).

$$
R_{oper}\ \ge\ R_{min}=\frac{x_D-y^*}{y^*-x^*}\Big|_{x^*=z,\ y^*=\frac{\alpha z}{1+(\alpha-1)z}}
$$

**Symbols.** R_oper: operating reflux ratio L/D returned by shortcut design [-]; R_min: minimum reflux ratio [-]; x_D: light-key distillate mole fraction [-]; z: light-key feed mole fraction [-]; alpha: constant relative volatility [-]; (x*, y*): feed pinch compositions for a saturated-liquid feed [-]

**Assumptions.**
- Binary mixture with constant relative volatility 2.5, saturated-liquid feed (q=1)
- Constant molar overflow, so the pinch is at the feed and R_min = 1.1 for z=0.5, x_D=0.95
- The feed stream and get_alpha are stubbed with constant K-values, so no thermodynamic data files are needed
- Specified num_plates and num_feed bypass the Gilliland and Kirkbride correlations

**Code under test.** DistillationColumn.calculate_shortcut_design in the candidate (or calculate_heuristics in the snapshot), including its reflux selection branches; the independent R_min oracle is computed from the saturated-liquid feed pinch. (exercises the change: yes)

**Kind** bounds; **tolerance** 0.001 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. Reflux below R_min cannot meet the specified separation under the assumed model. The test exercises the default, positive-below-minimum, negative-multiplier, and above-minimum policies, and checks the result against an independent pinch calculation. The additional comparison with the returned min_reflux also verifies internal consistency.

**Problems noted.**
- The exception handling converts an AttributeError into infinity, which reliably fails the residual check but does not distinguish the specific cause.
- The assertion uses both returned min_reflux and an independent physical value; the independent value prevents the check from being merely a comparison of two outputs from the same shortcut-design call.
- The specified reflux 0.6 is below the independently calculated R_min=1.1, as required to exercise that fallback branch.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (inf); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Seader, Henley & Roper, Separation Process Principles (minimum reflux and the Fenske-Underwood-Gilliland shortcut method)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 72
KIND = "bounds"
STATEMENT = ("A feasible column needs an operating reflux at least as large as the minimum reflux, "
             "so the operating reflux chosen by shortcut design must satisfy R >= R_min for every "
             "user specification (None, a positive value below R_min, a negative multiplier >= 1, "
             "or a value above R_min).")
EQUATION = r"R_{oper}\ \ge\ R_{min}=\frac{x_D-y^*}{y^*-x^*}\Big|_{x^*=z,\ y^*=\frac{\alpha z}{1+(\alpha-1)z}}"
SYMBOLS = ("R_oper: operating reflux ratio L/D returned by shortcut design [-]; R_min: minimum reflux ratio [-]; "
           "x_D: light-key distillate mole fraction [-]; z: light-key feed mole fraction [-]; "
           "alpha: constant relative volatility [-]; (x*, y*): feed pinch compositions for a saturated-liquid feed [-]")
ASSUMPTIONS = [
    "Binary mixture with constant relative volatility 2.5, saturated-liquid feed (q=1)",
    "Constant molar overflow, so the pinch is at the feed and R_min = 1.1 for z=0.5, x_D=0.95",
    "The feed stream and get_alpha are stubbed with constant K-values, so no thermodynamic data files are needed",
    "Specified num_plates and num_feed bypass the Gilliland and Kirkbride correlations",
]
REFERENCE = "Seader, Henley & Roper, Separation Process Principles (minimum reflux and the Fenske-Underwood-Gilliland shortcut method)"
# Pure inequality check. The 1e-3 margin absorbs the about 1e-5 optimizer error in the code's Rmin.
TOLERANCE = 1e-3


class _FakeInlet:
    def __init__(self, alpha):
        self.alpha = alpha
        self.name_species = ['A', 'B']

    def getBubblePoint(self, *args, **kwargs):
        return 350.0

    def getKeqVLE(self, *args, **kwargs):
        import numpy as np
        return np.array([self.alpha * 0.8, 0.8])


def residual() -> float:
    import warnings
    import numpy as np
    from PharmaPy.Distillation import DistillationColumn

    alpha, z, xD = 2.5, 0.5, 0.95
    ys = alpha * z / (1.0 + (alpha - 1.0) * z)
    rmin_phys = (xD - ys) / (ys - z)  # = 1.1

    worst = 0.0
    for spec in [None, 0.6, -1.2, 5.0]:
        col = DistillationColumn(pres=101325.0, q_feed=1.0, LK='A', HK='B',
                                 perc_LK=95.0, perc_HK=5.0, reflux=spec,
                                 num_plates=20, num_feed=10)
        col._Inlet = _FakeInlet(alpha)
        col.name_species = ['A', 'B']
        col.num_species = 2
        col.LK_index = 0
        col.HK_index = 1
        col.feed_flowrate = 1.0
        col.z_feed = np.array([z, 1.0 - z])
        a = np.array([alpha, 1.0])
        col.get_alpha = lambda pres, x_frac: a.copy()

        fn = getattr(col, 'calculate_shortcut_design', None)
        if fn is None:
            fn = col.calculate_heuristics
        try:
            with warnings.catch_warnings():
                warnings.simplefilter('ignore')
                out = fn()
        except AttributeError:
            return float('inf')
        reflux = float(np.asarray(out['reflux'], dtype=float).ravel()[0])
        rmin_code = float(np.asarray(out['min_reflux'], dtype=float).ravel()[0])
        for rmin in (rmin_code, rmin_phys):
            worst = max(worst, max(0.0, (rmin - reflux) / abs(rmin)))
    return worst

```
</details>


## #74: High: [SolidLiquidSep] DeliquoringStep treats micrometer crystal sizes as meters

Category: units · touched: `PharmaPy/Drying_Model.py`, `PharmaPy/SolidLiquidSep.py` · pre `8f56afce74` → post `880ff01633`


### i74_c1: For a narrowly distributed, completely wettable cake with uniform liquid properties, irreducible saturation follows the stated capillary-number correlation using particle diameter in metres.

**Statement.** Drying's irreducible cake saturation must equal Wakeman's correlation evaluated with the particle diameter in metres, given that SolidPhase.x_distrib is stored in micrometres.

$$
S_\infty = 0.155\left(1 + 0.031\,N_c^{-0.49}\right),\qquad N_c = \frac{\varepsilon^3 d^2 (\rho_L g H + \Delta P)}{(1-\varepsilon)^2 H \sigma}
$$

**Symbols.** S_inf: irreducible saturation [-]; N_c: capillary number [-]; eps: cake porosity [-]; d: particle diameter [m] (= x_distrib[um]*1e-6); rho_L: liquid density [kg/m^3]; g: gravitational acceleration [m/s^2]; H: cake height [m]; DeltaP: gas pressure drop across the cake [Pa]; sigma: liquid surface tension [N/m]

**Assumptions.**
- Incompressible, completely wetted cake of near-monodisperse particles (CSD is a single 0.02 um wide bin around 20 um, so the volume weighting reduces to one size)
- Filter-medium resistance is set to zero, so the full applied DeltaP acts across the cake
- SolidPhase.x_distrib is in micrometres (the PharmaPy convention), so N_c must use d = x*1e-6 m to be dimensionless
- Scalar surface tension and liquid density (mean / first node)

**Code under test.** Drying.solve_unit -> SolidLiquidSep.get_sat_inf (exercises the change: yes)

**Kind** dimensional; **tolerance** 0.001 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The expected value is independently evaluated from the stated correlation using 20 µm converted to metres. The patched Drying path converts the stored grid from micrometres before calling get_sat_inf, whose formula and volume weighting match this single-interval case. Using g=9.81 in the expectation while the implementation uses 9.8 causes a difference well within the stated tolerance.

**Problems noted.**
- This setup exercises the unit conversion for one narrow interval only; it does not check behavior for broad distributions or spatially varying liquid properties.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.187); post: pass (8.24e-08).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Wakeman, R.J. (1979), Int. J. Mineral Processing (dewatering of incompressible filter cakes); Destro et al. (2021), Chem. Eng. Sci. 244, 116803, Eqs. 17-18

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 74
KIND = "dimensional"
STATEMENT = ("Drying's irreducible cake saturation must equal Wakeman's correlation evaluated with the "
             "particle diameter in metres, given that SolidPhase.x_distrib is stored in micrometres.")
EQUATION = r"S_\infty = 0.155\left(1 + 0.031\,N_c^{-0.49}\right),\qquad N_c = \frac{\varepsilon^3 d^2 (\rho_L g H + \Delta P)}{(1-\varepsilon)^2 H \sigma}"
SYMBOLS = ("S_inf: irreducible saturation [-]; N_c: capillary number [-]; eps: cake porosity [-]; "
           "d: particle diameter [m] (= x_distrib[um]*1e-6); rho_L: liquid density [kg/m^3]; "
           "g: gravitational acceleration [m/s^2]; H: cake height [m]; DeltaP: gas pressure drop across the cake [Pa]; "
           "sigma: liquid surface tension [N/m]")
ASSUMPTIONS = [
    "Incompressible, completely wetted cake of near-monodisperse particles (CSD is a single 0.02 um wide bin around 20 um, so the volume weighting reduces to one size)",
    "Filter-medium resistance is set to zero, so the full applied DeltaP acts across the cake",
    "SolidPhase.x_distrib is in micrometres (the PharmaPy convention), so N_c must use d = x*1e-6 m to be dimensionless",
    "Scalar surface tension and liquid density (mean / first node)",
]
REFERENCE = ("Wakeman, R.J. (1979), Int. J. Mineral Processing (dewatering of incompressible filter cakes); "
             "Destro et al. (2021), Chem. Eng. Sci. 244, 116803, Eqs. 17-18")
# The bin is 0.02 um wide around 20 um, so d varies by about 5e-4 relative. Using g = 9.81 instead of 9.80
# changes rho*g*H by about 1 Pa out of 1e5 Pa. Both effects stay below 1e-4. If the size is read
# in micrometres as metres, the result is about 0.155 instead of about 0.265 (an error of about 40%).
TOLERANCE = 1e-3


def residual() -> float:
    import numpy as np
    from types import SimpleNamespace
    import PharmaPy.Drying_Model as drying_model

    eps_c = 0.45          # [-]
    H = 0.01              # [m]
    rho_L = 900.0         # [kg/m^3]
    sigma = 0.072         # [N/m]
    dP = 1.0e5            # [Pa]
    x_um = np.array([19.99, 20.01])   # [um]
    d_m = 20.0e-6         # [m]

    dryer = drying_model.Drying(number_nodes=1, supercrit_names=["nitrogen"],
                                resist_medium=0.0)
    dryer.names_states_in = ["temp", "mass_frac"]
    dryer.idx_supercrit = np.array([1])
    dryer.cake_height = H
    dryer.Liquid_1 = SimpleNamespace(
        num_species=3,
        mass_frac=np.array([0.20, 0.10, 0.70]),
        mw=np.array([18.0, 28.0, 46.0]),
        getDensity=lambda temp, mass_frac, basis: np.array([rho_L]),
        getSurfTension=lambda temp, mass_frac: np.array([sigma]),
    )
    mom = np.array([0.02, 0.4, 8.0, 160.0, 3200.0])
    solid = SimpleNamespace(
        temp=302.0,
        x_distrib=x_um,
        distrib=np.array([1.0, 1.0]),
        moments=mom,
        getDensity=lambda: 1200.0,
        getCp=lambda: 700.0,
        getMoments=lambda mom_num: mom,
    )
    dryer.Solid_1 = solid
    dryer.Vapor_1 = SimpleNamespace(mass_frac=np.array([0.01, 0.98, 0.01]),
                                    temp=300.0)
    dryer.CakePhase = SimpleNamespace(
        Liquid_1=SimpleNamespace(mass_frac=np.array([0.20, 0.10, 0.70])),
        Solid_1=solid,
        saturation=np.array([0.55]),
        z_external=np.array([0.0, H]),
        alpha=1.0e10,
        porosity=eps_c,
    )

    class _Captured(Exception):
        pass

    def _stop(*args, **kwargs):
        raise _Captured

    dryer.unit_model = _stop
    orig_ep = drying_model.Explicit_Problem
    drying_model.Explicit_Problem = lambda *a, **k: SimpleNamespace()
    try:
        try:
            dryer.solve_unit(deltaP=dP)
        except _Captured:
            pass
    finally:
        drying_model.Explicit_Problem = orig_ep

    s_code = float(np.asarray(dryer.s_inf).ravel()[0])

    g = 9.81
    Nc = eps_c**3 * d_m**2 * (rho_L * g * H + dP) / ((1 - eps_c)**2 * H * sigma)
    s_exp = 0.155 * (1.0 + 0.031 * Nc**(-0.49))
    s_exp = min(s_exp, 1.0)
    return abs(s_code - s_exp) / max(abs(s_exp), 1e-300)

```
</details>


### i74_c2: For a completely wettable cake, the entry pressure is the number-distribution average of the size-dependent Wakeman threshold pressure, with diameter in metres and number density integrated over the native micrometre grid.

**Statement.** DeliquoringStep's cake threshold (entry) pressure must equal the number-averaged Wakeman capillary entry pressure, with particle diameters in metres and the CSD integrated on its native micrometre grid.

$$
p_b = \frac{\int 4.6\,\frac{(1-\varepsilon)\sigma}{\varepsilon\, d(x)}\, n(x)\,dx}{\int n(x)\,dx},\qquad d(x) = 10^{-6}x
$$

**Symbols.** p_b: cake threshold pressure [Pa]; eps: cake porosity [-]; sigma: liquid surface tension [N/m]; x: particle size on the stored grid [um]; d: particle diameter [m]; n(x): number density distribution [#/m^3/um]; int n dx = mu_0, the zeroth moment [#/m^3]

**Assumptions.**
- Completely wettable, incompressible cake (Wakeman threshold coefficient 4.6)
- Near-monodisperse CSD: one 0.02 um wide bin around 20 um, so the number average of 1/d equals 1/(20 um) to about 1e-7
- The zeroth moment passed in is consistent with the distribution on the micrometre grid (mu_0 = 0.02 for n = 1 on [19.99, 20.01])

**Code under test.** DeliquoringStep.solve_unit -> threshold-pressure calculation in SolidLiquidSep.py (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-05 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The expected pressure is independently computed from the analytic threshold law at the midpoint diameter. The patched code converts the grid to metres for the size-dependent pressure, then integrates the CSD-weighted pressure over the native micrometre grid and divides by the supplied zeroth moment. The midpoint approximation error for this narrow interval is smaller than the tolerance.

**Problems noted.**
- The narrow constant CSD checks the diameter-unit conversion and number average near one size; it does not exercise a broad or irregular distribution.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1); post: pass (2.5e-07).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Wakeman, R.J. (1979), Int. J. Mineral Processing (dewatering of incompressible filter cakes); Destro et al. (2021), Chem. Eng. Sci. 244, 116803, Eq. 16

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 74
KIND = "dimensional"
STATEMENT = ("DeliquoringStep's cake threshold (entry) pressure must equal the number-averaged Wakeman "
             "capillary entry pressure, with particle diameters in metres and the CSD integrated on its "
             "native micrometre grid.")
EQUATION = r"p_b = \frac{\int 4.6\,\frac{(1-\varepsilon)\sigma}{\varepsilon\, d(x)}\, n(x)\,dx}{\int n(x)\,dx},\qquad d(x) = 10^{-6}x"
SYMBOLS = ("p_b: cake threshold pressure [Pa]; eps: cake porosity [-]; sigma: liquid surface tension [N/m]; "
           "x: particle size on the stored grid [um]; d: particle diameter [m]; "
           "n(x): number density distribution [#/m^3/um]; int n dx = mu_0, the zeroth moment [#/m^3]")
ASSUMPTIONS = [
    "Completely wettable, incompressible cake (Wakeman threshold coefficient 4.6)",
    "Near-monodisperse CSD: one 0.02 um wide bin around 20 um, so the number average of 1/d equals 1/(20 um) to about 1e-7",
    "The zeroth moment passed in is consistent with the distribution on the micrometre grid (mu_0 = 0.02 for n = 1 on [19.99, 20.01])",
]
REFERENCE = ("Wakeman, R.J. (1979), Int. J. Mineral Processing (dewatering of incompressible filter cakes); "
             "Destro et al. (2021), Chem. Eng. Sci. 244, 116803, Eq. 16")
# The trapezoidal average of 1/x over [19.99, 20.01] differs from 1/20 by about 1e-7 relative.
# A metre/micrometre mix-up gives a factor of 1e6.
TOLERANCE = 1e-5


def residual() -> float:
    import numpy as np
    from types import SimpleNamespace
    from PharmaPy.SolidLiquidSep import DeliquoringStep

    eps_c = 0.45
    sigma = 0.072
    rho_L = 900.0
    d_m = 20.0e-6
    x_um = np.array([19.99, 20.01])
    mu0 = 0.02  # [#/m^3] = int n dx on the um grid

    step = DeliquoringStep(num_nodes=3)
    step.cake_height = 0.01
    step.z_centers = np.array([1 / 6, 0.5, 5 / 6])

    class _Captured(Exception):
        pass

    def _stop(*a, **k):
        raise _Captured

    step.Solid_1 = SimpleNamespace(
        distrib=np.array([1.0, 1.0]),
        x_distrib=x_um,
        moments=np.array([mu0, 0.4, 8.0, 160.0]),
        getPorosity=lambda: eps_c,
        getDensity=lambda: 1200.0,
    )
    step.Liquid_1 = SimpleNamespace(
        getDensity=lambda *a, **k: np.array([rho_L, rho_L, rho_L]),
        getViscosity=lambda *a, **k: np.array([1e-3, 1e-3, 1e-3]),
        getSurfTension=lambda *a, **k: np.array([sigma, sigma, sigma]),
        getDensityPure=_stop,
        name_species=["a"],
        num_species=1,
    )
    step.CakePhase = SimpleNamespace(alpha=1.0e10, saturation=np.array([0.9]))

    try:
        step.solve_unit(deltaP=1.0e5, runtime=1.0, verbose=False)
    except _Captured:
        pass

    p_code = float(np.asarray(step.p_thresh).ravel()[0])
    p_exp = 4.6 * (1 - eps_c) * sigma / (eps_c * d_m)
    return abs(p_code - p_exp) / max(abs(p_exp), 1e-300)

```
</details>


### i74_c3: For a narrowly distributed, completely wetted cake with uniform liquid properties, DeliquoringStep's irreducible saturation follows the capillary-number correlation using particle diameter in metres.

**Statement.** DeliquoringStep's irreducible saturation must equal Wakeman's correlation, with a dimensionless capillary number formed from the particle diameter in metres (x_distrib is stored in micrometres).

$$
S_\infty = 0.155\left(1 + 0.031\,N_c^{-0.49}\right),\qquad N_c = \frac{\varepsilon^3 d^2 (\rho_L g H + \Delta P)}{(1-\varepsilon)^2 H \sigma}
$$

**Symbols.** S_inf: irreducible saturation [-]; N_c: capillary number [-]; eps: porosity [-]; d: particle diameter [m] (= x[um]*1e-6); rho_L: liquid density [kg/m^3]; g: gravity [m/s^2]; H: cake height [m]; DeltaP: applied pressure drop [Pa]; sigma: surface tension [N/m]

**Assumptions.**
- Incompressible, completely wetted cake of near-monodisperse particles (one 0.02 um wide bin around 20 um)
- The applied DeltaP is the pressure drop used in the capillary number (as in DeliquoringStep)
- SolidPhase.x_distrib is in micrometres
- Uniform liquid properties across the nodes

**Code under test.** DeliquoringStep.solve_unit -> SolidLiquidSep.get_sat_inf (exercises the change: yes)

**Kind** dimensional; **tolerance** 0.001 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The expected value is computed independently from the capillary-number correlation at 20 µm converted to metres. The patched solve path converts the stored micrometre grid before calling get_sat_inf. The implementation's gravity constant is 9.8 rather than the expectation's 9.81; the resulting difference is within the stated tolerance.

**Problems noted.**
- This setup checks unit conversion for one narrow interval only; it does not test broad CSD weighting or nonuniform liquid properties.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.187); post: pass (8.24e-08).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Wakeman, R.J. (1979), Int. J. Mineral Processing (dewatering of incompressible filter cakes); Destro et al. (2021), Chem. Eng. Sci. 244, 116803, Eqs. 17-18

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 74
KIND = "dimensional"
STATEMENT = ("DeliquoringStep's irreducible saturation must equal Wakeman's correlation, with a "
             "dimensionless capillary number formed from the particle diameter in metres "
             "(x_distrib is stored in micrometres).")
EQUATION = r"S_\infty = 0.155\left(1 + 0.031\,N_c^{-0.49}\right),\qquad N_c = \frac{\varepsilon^3 d^2 (\rho_L g H + \Delta P)}{(1-\varepsilon)^2 H \sigma}"
SYMBOLS = ("S_inf: irreducible saturation [-]; N_c: capillary number [-]; eps: porosity [-]; "
           "d: particle diameter [m] (= x[um]*1e-6); rho_L: liquid density [kg/m^3]; g: gravity [m/s^2]; "
           "H: cake height [m]; DeltaP: applied pressure drop [Pa]; sigma: surface tension [N/m]")
ASSUMPTIONS = [
    "Incompressible, completely wetted cake of near-monodisperse particles (one 0.02 um wide bin around 20 um)",
    "The applied DeltaP is the pressure drop used in the capillary number (as in DeliquoringStep)",
    "SolidPhase.x_distrib is in micrometres",
    "Uniform liquid properties across the nodes",
]
REFERENCE = ("Wakeman, R.J. (1979), Int. J. Mineral Processing (dewatering of incompressible filter cakes); "
             "Destro et al. (2021), Chem. Eng. Sci. 244, 116803, Eqs. 17-18")
# Differences in g (9.80 vs 9.81) and the 5e-4 relative bin width move S_inf by less than 1e-4.
# Treating the size in micrometres as metres gives about 0.155 instead of about 0.265.
TOLERANCE = 1e-3


def residual() -> float:
    import numpy as np
    from types import SimpleNamespace
    from PharmaPy.SolidLiquidSep import DeliquoringStep

    eps_c = 0.45
    sigma = 0.072
    rho_L = 900.0
    H = 0.01
    dP = 1.0e5
    d_m = 20.0e-6
    x_um = np.array([19.99, 20.01])

    step = DeliquoringStep(num_nodes=3)
    step.cake_height = H
    step.z_centers = np.array([1 / 6, 0.5, 5 / 6])

    class _Captured(Exception):
        pass

    def _stop(*a, **k):
        raise _Captured

    step.Solid_1 = SimpleNamespace(
        distrib=np.array([1.0, 1.0]),
        x_distrib=x_um,
        moments=np.array([0.02, 0.4, 8.0, 160.0]),
        getPorosity=lambda: eps_c,
        getDensity=lambda: 1200.0,
    )
    step.Liquid_1 = SimpleNamespace(
        getDensity=lambda *a, **k: np.array([rho_L, rho_L, rho_L]),
        getViscosity=lambda *a, **k: np.array([1e-3, 1e-3, 1e-3]),
        getSurfTension=lambda *a, **k: np.array([sigma, sigma, sigma]),
        getDensityPure=_stop,
        name_species=["a"],
        num_species=1,
    )
    step.CakePhase = SimpleNamespace(alpha=1.0e10, saturation=np.array([0.9]))

    try:
        step.solve_unit(deltaP=dP, runtime=1.0, verbose=False)
    except _Captured:
        pass

    s_code = float(np.asarray(step.sat_inf).ravel()[0])
    g = 9.81
    Nc = eps_c**3 * d_m**2 * (rho_L * g * H + dP) / ((1 - eps_c)**2 * H * sigma)
    s_exp = min(0.155 * (1.0 + 0.031 * Nc**(-0.49)), 1.0)
    return abs(s_code - s_exp) / max(abs(s_exp), 1e-300)

```
</details>


## #80: Medium: [DynamicExtraction] Energy balance assigns inlet temperatures by feed/solvent names, not phase roles

Category: shape_indexing · touched: `PharmaPy/DynamicExtraction.py` · pre `bdbac472b2` → post `9068154016`


### i80_c1: A state’s IDA flag is 1 exactly when its time derivative contributes to a residual. Here, the independent light-phase fractions and internal energy are differential; the dependent light fraction, all heavy fractions, and temperature are algebraic, with this pattern repeated per stage.

**Statement.** The IDA differential/algebraic flag of every state entry must equal 1 exactly when that entry's time derivative appears in the DAE residual and 0 otherwise. The states are laid out stage-major, so every stage repeats the pattern: independent light-phase mole fractions and internal energy are differential; the dependent light fraction, all heavy fractions and temperature are algebraic.

$$
\mathrm{algvar}_k = \begin{cases}1 & \exists\, r:\ \partial F_r/\partial \dot{z}_k \neq 0\\ 0 & \text{otherwise}\end{cases},\quad k=1..N_{st}(2n_c+2)
$$

**Symbols.** algvar_k: Assimulo/IDA flag of state k [-] (1 differential, 0 algebraic); F_r: residual r of the implicit DAE F(t,z,zdot)=0 returned by unit_model [mixed units]; z_k: state k (stage-major: x_i [-], y_i [-], u_int [J], T [K] per stage); zdot_k: its time derivative; n_c: number of components; N_st: number of stages.

**Assumptions.**
- Implicit DAE F(t, z, zdot) = 0 solved by IDA, where algvar marks the variables whose derivatives enter F
- The state vector is flattened stage-major (all fields of stage 1, then stage 2, ...), as unpack_discretized does
- The constant-flow closure: the last light-phase fraction is set by sum(x)=1, so it carries no derivative
- Dependence on zdot is detected by unit perturbations of zdot; the residual is linear in zdot

**Code under test.** DynamicExtractor.nomenclature, get_alg_map, and unit_model in PharmaPy/DynamicExtraction.py. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The independent expected pattern matches material_balances, which subtracts x_i derivatives and then replaces the last component residual with the normalization equation, and energy_balances, which subtracts the u_int derivative. The candidate also checks observed derivative sensitivity in unit_model against that expected pattern, so it exercises both residual behavior and alg_map layout.

**Problems noted.**
- The finite-difference sensitivity check relies on the chosen unit perturbation and 1e-12 threshold; the derivative terms are exactly additive here, so this is a reasonable check for this model.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.5); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Brenan, Campbell & Petzold, Numerical Solution of Initial-Value Problems in Differential-Algebraic Equations (SIAM, 1996)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 0
KIND = "dimensional"
STATEMENT = ("The IDA differential/algebraic flag of every state entry must equal 1 exactly when "
             "that entry's time derivative appears in the DAE residual and 0 otherwise. The states "
             "are laid out stage-major, so every stage repeats the pattern: independent light-phase "
             "mole fractions and internal energy are differential; the dependent light fraction, all "
             "heavy fractions and temperature are algebraic.")
EQUATION = r"\mathrm{algvar}_k = \begin{cases}1 & \exists\, r:\ \partial F_r/\partial \dot{z}_k \neq 0\\ 0 & \text{otherwise}\end{cases},\quad k=1..N_{st}(2n_c+2)"
SYMBOLS = ("algvar_k: Assimulo/IDA flag of state k [-] (1 differential, 0 algebraic); F_r: residual r of "
           "the implicit DAE F(t,z,zdot)=0 returned by unit_model [mixed units]; z_k: state k (stage-major: "
           "x_i [-], y_i [-], u_int [J], T [K] per stage); zdot_k: its time derivative; n_c: number of "
           "components; N_st: number of stages.")
ASSUMPTIONS = [
    "Implicit DAE F(t, z, zdot) = 0 solved by IDA, where algvar marks the variables whose derivatives enter F",
    "The state vector is flattened stage-major (all fields of stage 1, then stage 2, ...), as unpack_discretized does",
    "The constant-flow closure: the last light-phase fraction is set by sum(x)=1, so it carries no derivative",
    "Dependence on zdot is detected by unit perturbations of zdot; the residual is linear in zdot",
]
REFERENCE = "Brenan, Campbell & Petzold, Numerical Solution of Initial-Value Problems in Differential-Algebraic Equations (SIAM, 1996)"
TOLERANCE = 1e-9  # residual is a fraction of mismatched integer flags; any mismatch gives >= 1/N_states


def residual() -> float:
    import numpy as np
    import PharmaPy.DynamicExtraction as de

    nc, ns = 3, 3
    cp = np.array([75.0, 220.0, 130.0])      # [J/mol/K]
    h0 = np.array([-2.0e3, 1.0e3, 5.0e2])    # [J/mol]

    class _Liq:
        def getEnthalpy(self, mole_frac=None, temp=None, basis='mole', **kw):
            x = np.atleast_2d(np.asarray(mole_frac, dtype=float))
            T = np.atleast_1d(np.asarray(temp, dtype=float))
            return x @ cp * (T - 298.15) + x @ h0

    def kfun(xl, xh, T):
        return np.broadcast_to(np.array([0.4, 1.5, 1.1]), np.shape(xl))

    ext = de.DynamicExtractor(num_stages=ns, k_fun=kfun, eff=1.0, gamma_model='ideal')
    ext.name_species = ['a', 'b', 'c']
    ext.num_comp = nc
    ext.nomenclature()
    ext.Liquid_1 = _Liq()
    ext.fixed_vals = {'H_R': 12.0, 'H_E': 6.0}
    ext.target_states = {'x_light': 'x_i', 'x_heavy': 'y_i',
                         'light_phase': 'feed', 'heavy_phase': 'solvent'}
    inputs = {
        'feed': {'Inlet': {'mole_flow': 10.0, 'mole_frac': np.array([0.3, 0.3, 0.4]), 'temp': 295.0}},
        'solvent': {'Inlet': {'mole_flow': 8.0, 'mole_frac': np.array([0.2, 0.2, 0.6]), 'temp': 310.0}},
    }
    ext.get_inputs = lambda t: inputs

    x = np.array([[0.25, 0.35, 0.40], [0.22, 0.38, 0.40], [0.20, 0.40, 0.40]])
    y = np.array([[0.10, 0.50, 0.40], [0.09, 0.55, 0.36], [0.08, 0.60, 0.32]])
    u = np.array([1.0e4, 1.1e4, 1.2e4])
    T = np.array([300.0, 303.0, 306.0])
    z = np.column_stack((x, y, u, T)).ravel()
    n = z.size

    base = np.asarray(ext.unit_model(0.0, z, np.zeros(n)), dtype=float)
    truth = np.zeros(n)
    for k in range(n):
        sd = np.zeros(n)
        sd[k] = 1.0
        r = np.asarray(ext.unit_model(0.0, z, sd), dtype=float)
        if np.max(np.abs(r - base)) > 1e-12:
            truth[k] = 1.0

    # Independent physical expectation per stage: [1]*(nc-1)+[0], [0]*nc, [1], [0]
    expected = np.tile(np.r_[np.ones(nc - 1), 0.0, np.zeros(nc), 1.0, 0.0], ns)

    alg = np.asarray(ext.alg_map, dtype=float).ravel()
    if alg.size != n:
        return 1.0
    mism = max(np.sum(alg != truth), np.sum(alg != expected))
    return float(mism) / n

```
</details>


### i80_c2: Summing the stage energy balances cancels the internal interstage enthalpy flows. The total internal-energy accumulation equals inlet enthalpy flow minus outlet enthalpy flow, using each inlet’s temperature and the model’s countercurrent outlet locations.

**Statement.** Summed over all stages, the convective internal-energy accumulation must equal the enthalpy carried in by both inlets at their own temperatures minus the enthalpy carried out by both outlets. This must hold when the feed is the heavy phase, so the light inlet is the solvent.

$$
\sum_{j=1}^{N}\frac{dU_j}{dt} = L\,h(x^{in}_L,T^{in}_L) + V\,h(y^{in}_H,T^{in}_H) - L\,h(x_N,T_N) - V\,h(y_1,T_1)
$$

**Symbols.** dU_j/dt: stage-j internal-energy accumulation from unit_model with zero derivatives supplied (sdot=None) [J/s]; L: light-phase molar flow (= light inlet flow) [mol/s]; V: heavy-phase molar flow (= heavy inlet flow) [mol/s]; h(z,T): liquid molar enthalpy at composition z [-] and temperature T [K] [J/mol]; x^in_L, T^in_L: light-inlet composition and temperature; y^in_H, T^in_H: heavy-inlet composition and temperature; x_N, T_N: light-phase outlet (last stage); y_1, T_1: heavy-phase outlet (first stage); N: number of stages.

**Assumptions.**
- Countercurrent cascade: light phase flows from stage 1 to N, heavy phase from stage N to 1
- Interstage flows are constant and equal to the inlet flows (model's constant-flow approximation)
- No heat exchange with surroundings and no shaft work; only convective enthalpy flows
- Each inlet stream enters at its own temperature, whichever phase role (feed or solvent) it plays
- A stub ideal-mixture enthalpy h = sum z_i (h0_i + cp_i (T - 298.15)) stands in for the thermo package

**Code under test.** DynamicExtractor.get_augmented_arrays, unit_model, and energy_balances in PharmaPy/DynamicExtraction.py. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The expected value is computed from the four boundary enthalpy flows, independently of the stage accumulation sum. Summing the implementation’s stage equations telescopes internal flows; the check exercises inlet role and temperature augmentation as well as energy_balances. With the snapshot’s current feed/solvent temperature indexing, the heavy-feed configuration can expose an inlet-temperature mismatch.

**Problems noted.**
- The conservation check is evaluated at arbitrary stage states rather than only at an algebraic solution; that is valid for the implemented instantaneous energy-rate balance, whose interstage terms still telescope.
- The stub enthalpy assumes the same liquid enthalpy model for both phases, matching the code’s use of Liquid_1 for both.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.174); post: pass (2.83e-17).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Seader, Henley & Roper, Separation Process Principles (Wiley), equilibrium-stage MESH energy balance

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("Summed over all stages, the convective internal-energy accumulation must equal the "
             "enthalpy carried in by both inlets at their own temperatures minus the enthalpy carried "
             "out by both outlets. This must hold when the feed is the heavy phase, so the light inlet "
             "is the solvent.")
EQUATION = r"\sum_{j=1}^{N}\frac{dU_j}{dt} = L\,h(x^{in}_L,T^{in}_L) + V\,h(y^{in}_H,T^{in}_H) - L\,h(x_N,T_N) - V\,h(y_1,T_1)"
SYMBOLS = ("dU_j/dt: stage-j internal-energy accumulation from unit_model with zero derivatives supplied (sdot=None) [J/s]; "
           "L: light-phase molar flow (= light inlet flow) [mol/s]; V: heavy-phase molar flow (= heavy inlet flow) [mol/s]; "
           "h(z,T): liquid molar enthalpy at composition z [-] and temperature T [K] [J/mol]; x^in_L, T^in_L: light-inlet "
           "composition and temperature; y^in_H, T^in_H: heavy-inlet composition and temperature; x_N, T_N: light-phase "
           "outlet (last stage); y_1, T_1: heavy-phase outlet (first stage); N: number of stages.")
ASSUMPTIONS = [
    "Countercurrent cascade: light phase flows from stage 1 to N, heavy phase from stage N to 1",
    "Interstage flows are constant and equal to the inlet flows (model's constant-flow approximation)",
    "No heat exchange with surroundings and no shaft work; only convective enthalpy flows",
    "Each inlet stream enters at its own temperature, whichever phase role (feed or solvent) it plays",
    "A stub ideal-mixture enthalpy h = sum z_i (h0_i + cp_i (T - 298.15)) stands in for the thermo package",
]
REFERENCE = "Seader, Henley & Roper, Separation Process Principles (Wiley), equilibrium-stage MESH energy balance"
TOLERANCE = 1e-9  # pure algebra on O(1e4) J/s numbers; float round-off ~1e-14 relative


def residual() -> float:
    import numpy as np
    import PharmaPy.DynamicExtraction as de

    nc, ns = 3, 3
    cp = np.array([75.0, 220.0, 130.0])      # [J/mol/K]
    h0 = np.array([-2.0e3, 1.0e3, 5.0e2])    # [J/mol]

    def h(z, T):
        z = np.atleast_2d(np.asarray(z, dtype=float))
        T = np.atleast_1d(np.asarray(T, dtype=float))
        return z @ cp * (T - 298.15) + z @ h0

    class _Liq:
        def getEnthalpy(self, mole_frac=None, temp=None, basis='mole', **kw):
            return h(mole_frac, temp)

    def kfun(xl, xh, T):
        return np.broadcast_to(np.array([0.4, 1.5, 1.1]), np.shape(xl))

    ext = de.DynamicExtractor(num_stages=ns, k_fun=kfun, eff=1.0, gamma_model='ideal')
    ext.name_species = ['a', 'b', 'c']
    ext.num_comp = nc
    ext.nomenclature()
    ext.Liquid_1 = _Liq()
    ext.fixed_vals = {'H_R': 12.0, 'H_E': 6.0}

    # Feed is the HEAVY phase; solvent is the LIGHT phase.
    ext.target_states = {'x_light': 'x_i', 'x_heavy': 'y_i',
                         'light_phase': 'solvent', 'heavy_phase': 'feed'}
    L, V = 9.0, 7.0                       # [mol/s]
    xL_in = np.array([0.2, 0.2, 0.6])
    yH_in = np.array([0.3, 0.3, 0.4])
    TL_in, TH_in = 285.0, 330.0           # [K]
    inputs = {
        'solvent': {'Inlet': {'mole_flow': L, 'mole_frac': xL_in, 'temp': TL_in}},
        'feed': {'Inlet': {'mole_flow': V, 'mole_frac': yH_in, 'temp': TH_in}},
    }
    ext.get_inputs = lambda t: inputs

    x = np.array([[0.25, 0.35, 0.40], [0.22, 0.38, 0.40], [0.20, 0.40, 0.40]])
    y = np.array([[0.10, 0.50, 0.40], [0.09, 0.55, 0.36], [0.08, 0.60, 0.32]])
    u = np.array([1.0e4, 1.1e4, 1.2e4])
    T = np.array([300.0, 303.0, 306.0])
    z = np.column_stack((x, y, u, T)).ravel()

    res = np.asarray(ext.unit_model(0.0, z), dtype=float).reshape(ns, -1)
    du_dt = res[:, 2 * nc]   # stage internal-energy rates [J/s]

    terms = np.array([
        L * h(xL_in, TL_in)[0],
        V * h(yH_in, TH_in)[0],
        -L * h(x[-1], T[-1])[0],
        -V * h(y[0], T[0])[0],
    ])
    expected = terms.sum()
    scale = max(np.sum(np.abs(terms)), 1e-30)
    return float(abs(du_dt.sum() - expected) / scale)

```
</details>


### i80_c3: Renaming the two inlet streams while preserving which physical stream supplies the light and heavy phases must leave the DAE residual unchanged; the stream names are labels, while the phase roles and inlet states determine the balances.

**Statement.** The stage balances depend only on each stream's physical role (light or heavy phase) and its state, not on whether it is called 'feed' or 'solvent'. Swapping the labels together with the phase assignment must leave every DAE residual unchanged.

$$
F\big(z,\dot z;\ \{\text{feed}\to(L,x_L,T_L),\ \text{solvent}\to(V,y_H,T_H)\},\ \text{light}=\text{feed}\big) = F\big(z,\dot z;\ \{\text{solvent}\to(L,x_L,T_L),\ \text{feed}\to(V,y_H,T_H)\},\ \text{light}=\text{solvent}\big)
$$

**Symbols.** F: full residual vector of DynamicExtractor.unit_model (component balances [1/s], equilibrium/closure [-], energy rates [J/s], energy residuals [J]); z, zdot: stage states and derivatives; L, V: light/heavy inlet molar flows [mol/s]; x_L, y_H: light/heavy inlet mole fractions [-]; T_L, T_H: light/heavy inlet temperatures [K].

**Assumptions.**
- Stream names 'feed'/'solvent' are labels only; the physics depends on phase role (light/heavy), flow, composition and temperature
- Same stage states, holdups and distribution coefficients in both configurations
- A stub ideal-mixture enthalpy h = sum z_i (h0_i + cp_i (T - 298.15)) stands in for the thermo package

**Code under test.** DynamicExtractor.get_augmented_arrays and unit_model in PharmaPy/DynamicExtraction.py. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. This is a valid metamorphic comparison: both evaluations use the same states and physical inlet roles, but assign those roles to different stream keys. A role-preserving relabel should not affect any balance. In the snapshot, get_augmented_arrays chooses inlet temperatures by the literal feed/solvent keys, so the temperature assigned to each phase can change under this transformation and alter energy residuals.

**Problems noted.**
- The equation’s two sides look identical because the transformation is described in prose; the executable setup does implement the distinct key assignments and preserves the physical role values.
- The comparison uses a relative scale per residual column with a 1e-12 floor; very small residual columns may receive more sensitivity to roundoff than larger columns.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1.23); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). none confident

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 0
KIND = "metamorphic"
STATEMENT = ("The stage balances depend only on each stream's physical role (light or heavy phase) and "
             "its state, not on whether it is called 'feed' or 'solvent'. Swapping the labels together "
             "with the phase assignment must leave every DAE residual unchanged.")
EQUATION = r"F\big(z,\dot z;\ \{\text{feed}\to(L,x_L,T_L),\ \text{solvent}\to(V,y_H,T_H)\},\ \text{light}=\text{feed}\big) = F\big(z,\dot z;\ \{\text{solvent}\to(L,x_L,T_L),\ \text{feed}\to(V,y_H,T_H)\},\ \text{light}=\text{solvent}\big)"
SYMBOLS = ("F: full residual vector of DynamicExtractor.unit_model (component balances [1/s], equilibrium/closure [-], "
           "energy rates [J/s], energy residuals [J]); z, zdot: stage states and derivatives; L, V: light/heavy inlet "
           "molar flows [mol/s]; x_L, y_H: light/heavy inlet mole fractions [-]; T_L, T_H: light/heavy inlet temperatures [K].")
ASSUMPTIONS = [
    "Stream names 'feed'/'solvent' are labels only; the physics depends on phase role (light/heavy), flow, composition and temperature",
    "Same stage states, holdups and distribution coefficients in both configurations",
    "A stub ideal-mixture enthalpy h = sum z_i (h0_i + cp_i (T - 298.15)) stands in for the thermo package",
]
REFERENCE = "none confident"
TOLERANCE = 1e-9  # identical arithmetic expected; differences only from round-off


def residual() -> float:
    import numpy as np
    import PharmaPy.DynamicExtraction as de

    nc, ns = 3, 2
    cp = np.array([75.0, 220.0, 130.0])      # [J/mol/K]
    h0 = np.array([-2.0e3, 1.0e3, 5.0e2])    # [J/mol]

    class _Liq:
        def getEnthalpy(self, mole_frac=None, temp=None, basis='mole', **kw):
            zz = np.atleast_2d(np.asarray(mole_frac, dtype=float))
            TT = np.atleast_1d(np.asarray(temp, dtype=float))
            return zz @ cp * (TT - 298.15) + zz @ h0

    def kfun(xl, xh, T):
        return np.broadcast_to(np.array([0.4, 1.5, 1.1]), np.shape(xl))

    light_state = {'mole_flow': 10.0, 'mole_frac': np.array([0.3, 0.3, 0.4]), 'temp': 290.0}
    heavy_state = {'mole_flow': 6.0, 'mole_frac': np.array([0.1, 0.2, 0.7]), 'temp': 325.0}

    def build(light_name, heavy_name):
        ext = de.DynamicExtractor(num_stages=ns, k_fun=kfun, eff=0.8, gamma_model='ideal')
        ext.name_species = ['a', 'b', 'c']
        ext.num_comp = nc
        ext.nomenclature()
        ext.Liquid_1 = _Liq()
        ext.fixed_vals = {'H_R': 12.0, 'H_E': 6.0}
        ext.target_states = {'x_light': 'x_i', 'x_heavy': 'y_i',
                             'light_phase': light_name, 'heavy_phase': heavy_name}
        inputs = {light_name: {'Inlet': dict(light_state)},
                  heavy_name: {'Inlet': dict(heavy_state)}}
        ext.get_inputs = lambda t: inputs
        return ext

    x = np.array([[0.25, 0.35, 0.40], [0.22, 0.38, 0.40]])
    y = np.array([[0.10, 0.50, 0.40], [0.09, 0.55, 0.36]])
    u = np.array([1.0e4, 1.1e4])
    T = np.array([300.0, 306.0])
    z = np.column_stack((x, y, u, T)).ravel()
    zd = np.linspace(-0.01, 0.02, z.size)

    rA = np.asarray(build('feed', 'solvent').unit_model(0.0, z, zd), dtype=float)
    rB = np.asarray(build('solvent', 'feed').unit_model(0.0, z, zd), dtype=float)

    # Compare per residual type with its own scale
    rA2, rB2 = rA.reshape(ns, -1), rB.reshape(ns, -1)
    worst = 0.0
    for col in range(rA2.shape[1]):
        a, b = rA2[:, col], rB2[:, col]
        scale = max(np.max(np.abs(a)), np.max(np.abs(b)), 1e-12)
        worst = max(worst, float(np.max(np.abs(a - b)) / scale))
    return worst

```
</details>


## #81: High: [Drying] Gas balance and Darcy velocity produce order-of-magnitude drying transient errors

Category: conservation · touched: `PharmaPy/Drying_Model.py` · pre `58bbe0ff56` → post `18442e9c16`


### i81_c1: For the model’s clipped relative-permeability law, gas flow at saturation at or below irreducible saturation follows Darcy’s law with k_rg=1.

**Statement.** When the cake is drained to or below its irreducible saturation, the gas relative permeability is 1, so the superficial gas velocity must follow single-phase Darcy's law u = k dP/dz / mu with k = 1/(alpha rho_s (1-eps)). The velocity must not be divided by the saturation or by any other dimensionless factor.

$$
u_g = \frac{k\,k_{rg}(S)}{\mu_g}\frac{\Delta P}{L},\quad k=\frac{1}{\alpha\,\rho_s\,(1-\varepsilon)},\quad k_{rg}(S\le S_\infty)=1
$$

**Symbols.** u_g: superficial gas velocity [m/s]; k: intrinsic cake permeability [m^2]; k_rg: gas relative permeability [-]; mu_g: gas viscosity [Pa s]; Delta P/L = dPg_dz: gas pressure gradient across the cake [Pa/m]; alpha: specific cake resistance [m/kg]; rho_s: solid density [kg/m^3]; epsilon: cake porosity [-]; S: liquid saturation [-]; S_inf: irreducible saturation [-]

**Assumptions.**
- Creeping (Darcy) flow of gas through the porous cake
- Carman-Kozeny cake resistance relates to permeability by k = 1/(alpha rho_s (1-eps))
- Below the irreducible saturation the residual liquid is immobile and does not reduce gas permeability (k_rg = 1)
- Drying-rate and balance routines are stubbed; only the velocity passed to material_balance is checked

**Code under test.** Drying.unit_model; captures the velocity passed to the stubbed material_balance. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The snapshot computes velocity using a mean-saturation divisor, whereas the patch uses k_perm*k_ra*dPg_dz/visc_gas. Below S_inf, the patch’s clipped curve gives k_ra=1, so the expected Darcy velocity follows. The test varies saturation below S_inf and checks the captured velocity against that value.

**Problems noted.**
- The test assigns k_perm directly, so it does not check solve_unit’s calculation k_perm=1/(alpha*rho_sol*(1-porosity)).
- The k_rg=1 conclusion is specific to the model’s chosen clipped curve; it is not a universal statement about every porous medium with residual liquid.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (49); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Wakeman & Tarleton, Solid/Liquid Separation: Principles of Industrial Filtration (2005); Bear, Dynamics of Fluids in Porous Media (1972)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 81
KIND = "dimensional"
STATEMENT = ("When the cake is drained to or below its irreducible saturation, the gas relative "
             "permeability is 1, so the superficial gas velocity must follow single-phase Darcy's law "
             "u = k dP/dz / mu with k = 1/(alpha rho_s (1-eps)). The velocity must not be divided by "
             "the saturation or by any other dimensionless factor.")
EQUATION = r"u_g = \frac{k\,k_{rg}(S)}{\mu_g}\frac{\Delta P}{L},\quad k=\frac{1}{\alpha\,\rho_s\,(1-\varepsilon)},\quad k_{rg}(S\le S_\infty)=1"
SYMBOLS = ("u_g: superficial gas velocity [m/s]; k: intrinsic cake permeability [m^2]; "
           "k_rg: gas relative permeability [-]; mu_g: gas viscosity [Pa s]; Delta P/L = dPg_dz: "
           "gas pressure gradient across the cake [Pa/m]; alpha: specific cake resistance [m/kg]; "
           "rho_s: solid density [kg/m^3]; epsilon: cake porosity [-]; S: liquid saturation [-]; "
           "S_inf: irreducible saturation [-]")
ASSUMPTIONS = [
    "Creeping (Darcy) flow of gas through the porous cake",
    "Carman-Kozeny cake resistance relates to permeability by k = 1/(alpha rho_s (1-eps))",
    "Below the irreducible saturation the residual liquid is immobile and does not reduce gas permeability (k_rg = 1)",
    "Drying-rate and balance routines are stubbed; only the velocity passed to material_balance is checked",
]
REFERENCE = "Wakeman & Tarleton, Solid/Liquid Separation: Principles of Industrial Filtration (2005); Bear, Dynamics of Fluids in Porous Media (1972)"
# Purely algebraic evaluation; a 1e-8 relative tolerance sits far above round-off and far below
# the O(1/S) error that results from dividing by the saturation.
TOLERANCE = 1e-8


def residual() -> float:
    from types import SimpleNamespace
    import numpy as np
    from PharmaPy.Drying_Model import Drying

    n = 3
    alpha = 1.0e10      # [m/kg]
    rho_sol = 1500.0    # [kg/m^3]
    porosity = 0.4      # [-]
    mu = 1.8e-5         # [Pa s]
    k_perm = 1.0 / (alpha * rho_sol * (1.0 - porosity))  # [m^2]

    worst = 0.0
    for dPdz in (1.0e5, 3.0e4):
        for s_val in (0.02, 0.05, 0.08):
            dryer = Drying(number_nodes=n, supercrit_names=["nitrogen"])
            dryer.num_volatiles = 2
            dryer.idx_volatiles = np.array([0, 2])
            dryer.idx_supercrit = np.array([1])
            dryer.porosity = porosity
            dryer.rho_sol = rho_sol
            dryer.k_perm = k_perm
            dryer.s_inf = 0.1
            dryer.dPg_dz = dPdz
            dryer.dz = np.ones(n) * 0.01
            dryer.pres_gas = np.linspace(101325.0 + 1000.0, 101325.0, n)
            dryer.CakePhase = SimpleNamespace(alpha=alpha)
            dryer.Liquid_1 = SimpleNamespace(
                num_species=3, mw=np.array([18.0, 28.0, 46.0]),
                rho_liq=np.array([1000.0, 800.0, 790.0]))
            dryer.Vapor_1 = SimpleNamespace(
                mw=np.array([18.0, 28.0, 46.0]),
                getViscosity=lambda temp, mass_frac: mu * np.ones(len(temp)))
            dryer.get_inputs = lambda time: {
                "Inlet": {"mass_frac": np.array([0.0, 1.0, 0.0]), "temp": 330.0}}
            dryer.get_drying_rate = lambda x, T, y, p: np.zeros((n, 3))
            cap = {}

            def mb(*args, **kwargs):
                cap["u"] = np.array(kwargs["u_gas"] if "u_gas" in kwargs else args[6],
                                    dtype=float).copy()
                return [np.zeros(n), np.zeros((n, 3)), np.zeros((n, 2))]

            dryer.material_balance = mb
            dryer.energy_balance = lambda *a, **k: [np.zeros(n), np.zeros(n)]

            row = [s_val, 0.0, 1.0, 0.0, 0.0, 1.0, 330.0, 300.0]
            states = np.array([row] * n, dtype=float)
            dryer.unit_model(0.0, states.ravel())

            u_expected = k_perm * dPdz / mu  # [m/s]
            u = np.broadcast_to(cap["u"], (n,))
            worst = max(worst, float(np.max(np.abs(u - u_expected)) / abs(u_expected)))
    return worst

```
</details>


### i81_c2: For a gas species absent at the instant considered, with zero gas velocity, its mass-fraction derivative equals its source per bed volume divided by gas mass holdup per bed volume.

**Statement.** With no convection, the gas-phase mass balance of a species that is not yet in the gas (y_i = 0) gives dy_i/dt = R_i / (eps (1-S) rho_g). Here eps (1-S) rho_g is the gas mass held per unit bed volume, and it is divided out exactly once.

$$
\frac{\partial}{\partial t}\left[\varepsilon(1-S)\rho_g y_i\right]=R_i\;\Rightarrow\;\left.\frac{dy_i}{dt}\right|_{y_i=0,\,u_g=0}=\frac{R_i}{\varepsilon(1-S)\rho_g}
$$

**Symbols.** y_i: gas mass fraction of species i [-]; R_i: mass drying (evaporation) rate of i per bed volume [kg/m^3/s]; epsilon: porosity [-]; S: liquid saturation [-]; rho_g: gas density [kg/m^3]; u_g: superficial gas velocity [m/s]

**Assumptions.**
- Zero gas velocity, so there is no convective transport
- The gas holdup per bed volume is epsilon*(1-S)*rho_g
- At y_i = 0, every term proportional to y_i drops out (holdup change, density change, and the -y_i*sum(R) closure term), leaving only the source term
- Mass-basis drying rate R_i is given directly in kg/m^3/s

**Code under test.** Drying.material_balance, specifically the species transfer term in dygas_dt. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. In the snapshot, transfer_gas divides by epsilon_gas, dens_gas, and an additional (1-satur). For y_i=0 and u_gas=0, the other species-balance terms vanish, leaving a source divided by ε(1-S)ρ_g. The test uses positive sources and nonzero gas holdup, so the extra divisor produces a measurable mismatch.

**Problems noted.**
- The test checks a zero gas mass fraction for the sourced species while other gas fractions are nonzero; this is a valid instantaneous state, though it is not a normalized composition if interpreted as having only those listed species without the other fractions summing to one.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (2.33); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena, 2nd ed. (2002), species continuity equation in porous media

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 81
KIND = "balance_closure"
STATEMENT = ("With no convection, the gas-phase mass balance of a species that is not yet in the gas "
             "(y_i = 0) gives dy_i/dt = R_i / (eps (1-S) rho_g). Here eps (1-S) rho_g is the gas mass "
             "held per unit bed volume, and it is divided out exactly once.")
EQUATION = r"\frac{\partial}{\partial t}\left[\varepsilon(1-S)\rho_g y_i\right]=R_i\;\Rightarrow\;\left.\frac{dy_i}{dt}\right|_{y_i=0,\,u_g=0}=\frac{R_i}{\varepsilon(1-S)\rho_g}"
SYMBOLS = ("y_i: gas mass fraction of species i [-]; R_i: mass drying (evaporation) rate of i per bed "
           "volume [kg/m^3/s]; epsilon: porosity [-]; S: liquid saturation [-]; rho_g: gas density "
           "[kg/m^3]; u_g: superficial gas velocity [m/s]")
ASSUMPTIONS = [
    "Zero gas velocity, so there is no convective transport",
    "The gas holdup per bed volume is epsilon*(1-S)*rho_g",
    "At y_i = 0, every term proportional to y_i drops out (holdup change, density change, and the -y_i*sum(R) closure term), leaving only the source term",
    "Mass-basis drying rate R_i is given directly in kg/m^3/s",
]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena, 2nd ed. (2002), species continuity equation in porous media"
# Purely algebraic evaluation; an extra 1/(1-S) factor would give O(1) relative errors at S = 0.3 to 0.7.
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.Drying_Model import Drying

    dryer = Drying(number_nodes=2, supercrit_names=["nitrogen"])
    dryer.idx_volatiles = np.array([0, 2])
    porosity = 0.4
    dryer.porosity = porosity
    dryer.rho_liq = np.array([800.0, 800.0])
    dryer.dz = np.ones(2) * 0.01

    satur = np.array([0.3, 0.7])
    dens_gas = np.array([1.1, 1.3])
    R0 = np.array([0.02, 0.05])
    dry_rate = np.array([[R0[0], 0.0, 0.0],
                         [R0[1], 0.0, 0.0]])
    y_gas = np.array([[0.0, 0.9, 0.1],
                      [0.0, 0.8, 0.2]])
    x_liq = np.array([[0.5, 0.5],
                      [0.5, 0.5]])
    inputs = {"mass_frac": np.array([0.0, 0.9, 0.1]), "temp": 330.0}

    out = dryer.material_balance(
        0.0, satur.copy(), np.array([330.0, 330.0]), np.array([300.0, 300.0]),
        y_gas.copy(), x_liq.copy(), np.zeros(2), dens_gas.copy(),
        dry_rate.copy(), inputs)
    dygas_dt = np.asarray(out[1])

    expected = R0 / (porosity * (1.0 - satur) * dens_gas)  # [1/s]
    got = dygas_dt[:, 0]
    return float(np.max(np.abs(got - expected) / np.abs(expected)))

```
</details>


### i81_c3: With pressure gradient, viscosity, and other local state variables held fixed, the model’s Darcy velocity is node-local in saturation, nonincreasing with saturation, and zero at full liquid saturation.

**Statement.** Darcy gas flow is local: the gas velocity at a node depends only on that node's own saturation, not on the saturation of other nodes. It does not increase as local saturation rises, and it is zero when the pores are fully filled with liquid (S = 1).

$$
u_g(z_j)=\frac{k\,k_{rg}(S_j)}{\mu_g}\frac{\partial P}{\partial z},\quad \frac{\partial u_g(z_j)}{\partial S_{m\neq j}}=0,\quad \frac{dk_{rg}}{dS}\le 0,\quad k_{rg}(1)=0
$$

**Symbols.** u_g(z_j): superficial gas velocity at node j [m/s]; S_j: liquid saturation at node j [-]; k: intrinsic permeability [m^2]; k_rg: gas relative permeability [-]; mu_g: gas viscosity [Pa s]; dP/dz: gas pressure gradient [Pa/m]

**Assumptions.**
- Local (pointwise) Darcy law with a saturation-dependent relative permeability
- Gas relative permeability does not increase with liquid saturation and is zero when the pores are completely filled with liquid
- Uniform viscosity and pressure gradient across nodes (stubbed), so node velocities differ only through saturation

**Code under test.** Drying.unit_model; captures node velocities passed to the stubbed material_balance under two saturation profiles. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The patch computes relative permeability from each node’s clipped reduced saturation. This makes velocity independent of other nodes’ saturations, nonincreasing with local saturation, and zero at S=1. The three residual components probe those properties; the first compares a node with unchanged local saturation while altering the other nodes.

**Problems noted.**
- The locality comparison changes other nodes but holds all non-saturation inputs fixed; that control is necessary because the full model’s viscosity also depends on local gas state.
- The check verifies the stated properties for the selected saturation values and fixed conditions, not every possible state or parameter value.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.909); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Bear, Dynamics of Fluids in Porous Media (1972); Wakeman & Tarleton, Solid/Liquid Separation (2005)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 81
KIND = "metamorphic"
STATEMENT = ("Darcy gas flow is local: the gas velocity at a node depends only on that node's own "
             "saturation, not on the saturation of other nodes. It does not increase as local "
             "saturation rises, and it is zero when the pores are fully filled with liquid (S = 1).")
EQUATION = r"u_g(z_j)=\frac{k\,k_{rg}(S_j)}{\mu_g}\frac{\partial P}{\partial z},\quad \frac{\partial u_g(z_j)}{\partial S_{m\neq j}}=0,\quad \frac{dk_{rg}}{dS}\le 0,\quad k_{rg}(1)=0"
SYMBOLS = ("u_g(z_j): superficial gas velocity at node j [m/s]; S_j: liquid saturation at node j [-]; "
           "k: intrinsic permeability [m^2]; k_rg: gas relative permeability [-]; mu_g: gas viscosity "
           "[Pa s]; dP/dz: gas pressure gradient [Pa/m]")
ASSUMPTIONS = [
    "Local (pointwise) Darcy law with a saturation-dependent relative permeability",
    "Gas relative permeability does not increase with liquid saturation and is zero when the pores are completely filled with liquid",
    "Uniform viscosity and pressure gradient across nodes (stubbed), so node velocities differ only through saturation",
]
REFERENCE = "Bear, Dynamics of Fluids in Porous Media (1972); Wakeman & Tarleton, Solid/Liquid Separation (2005)"
# Algebraic evaluation only; 1e-8 is far above round-off. Using the bed-mean saturation breaks
# locality by O(1), and a velocity not throttled by k_rg leaves u(S=1) = O(u_dry).
TOLERANCE = 1e-8


def residual() -> float:
    from types import SimpleNamespace
    import numpy as np
    from PharmaPy.Drying_Model import Drying

    n = 3
    alpha, rho_sol, porosity, mu, dPdz = 1.0e10, 1500.0, 0.4, 1.8e-5, 1.0e5
    k_perm = 1.0 / (alpha * rho_sol * (1.0 - porosity))

    def velocities(sats):
        dryer = Drying(number_nodes=n, supercrit_names=["nitrogen"])
        dryer.num_volatiles = 2
        dryer.idx_volatiles = np.array([0, 2])
        dryer.idx_supercrit = np.array([1])
        dryer.porosity = porosity
        dryer.rho_sol = rho_sol
        dryer.k_perm = k_perm
        dryer.s_inf = 0.1
        dryer.dPg_dz = dPdz
        dryer.dz = np.ones(n) * 0.01
        dryer.pres_gas = np.linspace(102325.0, 101325.0, n)
        dryer.CakePhase = SimpleNamespace(alpha=alpha)
        dryer.Liquid_1 = SimpleNamespace(
            num_species=3, mw=np.array([18.0, 28.0, 46.0]),
            rho_liq=np.array([1000.0, 800.0, 790.0]))
        dryer.Vapor_1 = SimpleNamespace(
            mw=np.array([18.0, 28.0, 46.0]),
            getViscosity=lambda temp, mass_frac: mu * np.ones(len(temp)))
        dryer.get_inputs = lambda time: {
            "Inlet": {"mass_frac": np.array([0.0, 1.0, 0.0]), "temp": 330.0}}
        dryer.get_drying_rate = lambda x, T, y, p: np.zeros((n, 3))
        cap = {}

        def mb(*args, **kwargs):
            cap["u"] = np.array(kwargs["u_gas"] if "u_gas" in kwargs else args[6],
                                dtype=float).copy()
            return [np.zeros(n), np.zeros((n, 3)), np.zeros((n, 2))]

        dryer.material_balance = mb
        dryer.energy_balance = lambda *a, **k: [np.zeros(n), np.zeros(n)]
        states = np.array([[s, 0.0, 1.0, 0.0, 0.0, 1.0, 330.0, 300.0] for s in sats],
                          dtype=float)
        dryer.unit_model(0.0, states.ravel())
        return np.array(np.broadcast_to(cap["u"], (n,)), dtype=float)

    uA = velocities([0.05, 0.05, 0.05])
    uB = velocities([0.05, 0.6, 1.0])
    scale = max(abs(uA[0]), 1e-300)

    locality = abs(uB[0] - uA[0]) / scale
    monotone = max(0.0, uB[1] - uB[0]) / scale
    saturated = abs(uB[2]) / scale
    return float(max(locality, monotone, saturated))

```
</details>


## #87: High: [Reactors] Semibatch energy balance subtracts fictitious outflow enthalpy

Category: energy_balance · touched: `PharmaPy/Reactors.py` · pre `3f2cc9d7d6` → post `4e1ea8be5e`


### i87_c1: For an adiabatic, nonreacting semibatch reactor with ideal liquid enthalpies, the temperature derivative follows from the inlet enthalpy difference divided by the reactor heat capacity.

**Statement.** For an adiabatic, non-reacting semibatch reactor (dV/dt = F, no outlet), the temperature derivative must close the enthalpy balance: V sum_i c_i cp_i dT/dt = F sum_i c_in,i [h_i(T_in) - h_i(T)], with h_i(T_in) - h_i(T) the integral of the pure-liquid cp_i.

$$
\frac{dT}{dt} = \frac{F \sum_i c_{in,i} \int_{T}^{T_{in}} c_{p,i}(\theta)\,d\theta}{V \sum_i c_i\, c_{p,i}(T)}
$$

**Symbols.** T: reactor temperature [K]; T_in: feed temperature [K]; F: volumetric feed flow [m^3/s]; V: liquid volume [m^3]; c_i: reactor molar concentration of species i [mol/m^3]; c_in,i: feed molar concentration [mol/m^3]; c_p,i: pure-liquid molar heat capacity polynomial from the data file [J/mol/K]; theta: integration variable [K]

**Assumptions.**
- Ideal liquid mixture: partial molar enthalpies equal pure-component enthalpies (no heat of mixing)
- Semibatch operation: only an inlet stream, dV/dt = F, no outlet stream
- Perfect mixing, constant pressure, no shaft work
- No reaction heat: reference heat of reaction set to 0 and rate constant ~0
- No heat transfer: bath temperature equals reactor temperature

**Code under test.** PharmaPy/Reactors.py: SemibatchReactor.energy_balances (inherited from CSTR) (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **wrong**, high confidence. The closure is physically appropriate under the stated assumptions, and the expected value is independently integrated from the raw heat-capacity polynomials. However, the candidate labels its concentration inputs as mol/m^3 while multiplying them by 1000 to convert from the code's mol/L convention. That makes the check's stated units inconsistent.

**Problems noted.**
- Concentration units are inconsistent: the code's balance multiplies mol/L concentrations by 1000 to obtain mol/m^3, but SYMBOLS declares the inputs already in mol/m^3.
- The closure assumes reaction and heat-transfer contributions vanish; the chosen zero reaction enthalpy and equal bath/reactor temperatures are intended to enforce this.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.026); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Fogler, Elements of Chemical Reaction Engineering, energy balance for unsteady-state/semibatch reactors

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("For an adiabatic, non-reacting semibatch reactor (dV/dt = F, no outlet), the temperature "
             "derivative must close the enthalpy balance: V sum_i c_i cp_i dT/dt = F sum_i c_in,i "
             "[h_i(T_in) - h_i(T)], with h_i(T_in) - h_i(T) the integral of the pure-liquid cp_i.")
EQUATION = r"\frac{dT}{dt} = \frac{F \sum_i c_{in,i} \int_{T}^{T_{in}} c_{p,i}(\theta)\,d\theta}{V \sum_i c_i\, c_{p,i}(T)}"
SYMBOLS = ("T: reactor temperature [K]; T_in: feed temperature [K]; F: volumetric feed flow [m^3/s]; "
           "V: liquid volume [m^3]; c_i: reactor molar concentration of species i [mol/m^3]; "
           "c_in,i: feed molar concentration [mol/m^3]; c_p,i: pure-liquid molar heat capacity "
           "polynomial from the data file [J/mol/K]; theta: integration variable [K]")
ASSUMPTIONS = [
    "Ideal liquid mixture: partial molar enthalpies equal pure-component enthalpies (no heat of mixing)",
    "Semibatch operation: only an inlet stream, dV/dt = F, no outlet stream",
    "Perfect mixing, constant pressure, no shaft work",
    "No reaction heat: reference heat of reaction set to 0 and rate constant ~0",
    "No heat transfer: bath temperature equals reactor temperature",
]
REFERENCE = "Fogler, Elements of Chemical Reaction Engineering, energy balance for unsteady-state/semibatch reactors"
# Purely algebraic evaluation plus adaptive quadrature of a smooth polynomial (error ~1e-12);
# the expected bug produces ~1e-2 relative deviation.
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from scipy.integrate import quad
    from PharmaPy.Reactors import SemibatchReactor
    from PharmaPy.Phases import LiquidPhase
    from PharmaPy.Streams import LiquidStream
    from PharmaPy.Kinetics import RxnKinetics

    path = "tests/integration/data/pfr_test_pure_comp.json"
    T, T_in, F, V = 320.0, 300.0, 1e-6, 0.002

    phase = LiquidPhase(path, temp=T, vol=V, mole_conc=[0.5, 0.0, 0.0, 0.0],
                        name_solv="solv", verbose=False)
    inlet = LiquidStream(path, temp=T_in, vol_flow=F,
                         mole_conc=[0.0, 1.0, 0.0, 0.0], name_solv="solv",
                         verbose=False)
    kin = RxnKinetics(path, k_params=0.0, ea_params=0.0,
                      stoich_matrix=[-1, -1, 1], partic_species=["A", "B", "C"],
                      delta_hrxn=0.0)

    r = SemibatchReactor(vol_tank=V / 0.75, isothermal=False, ht_mode="bath",
                         temp_ref=298.15)
    r.Phases = phase
    r.Kinetics = kin
    r.Inlet = inlet
    r.u_ht = 500.0
    r.set_names()

    c = np.asarray(r.Liquid_1.mole_conc, dtype=float)
    c_in = np.asarray(inlet.mole_conc, dtype=float)
    inputs = {"Inlet": {"vol_flow": F, "mole_conc": c_in, "temp": T_in}}

    dTdt = float(np.atleast_1d(r.energy_balances(0.0, c, V, T, T, inputs))[0])

    # Independent expectation from raw cp polynomials in the data file
    with open(path) as f:
        db = json.load(f)
    names = list(db.keys())
    coefs = [np.asarray(db[n]["cp_liq"], dtype=float) for n in names]

    def cp(a, x):
        return sum(ak * x**k for k, ak in enumerate(a))

    dh = np.array([quad(lambda x, a=a: cp(a, x), T, T_in, epsabs=0, epsrel=1e-13)[0]
                   for a in coefs])  # J/mol
    cp_T = np.array([cp(a, T) for a in coefs])

    expected = F * np.dot(c_in * 1000.0, dh) / (V * np.dot(c * 1000.0, cp_T))
    return abs(dTdt - expected) / max(abs(expected), 1e-30)

```
</details>


### i87_c2: A consistently formulated energy balance is invariant to the arbitrary reference temperature used to tabulate species enthalpies.

**Statement.** The temperature derivative of a semibatch reactor is a physical quantity and must be invariant to the arbitrary enthalpy reference temperature used to tabulate species enthalpies.

$$
\left.\frac{dT}{dt}\right|_{T_{ref}=T_1} = \left.\frac{dT}{dt}\right|_{T_{ref}=T_2}
$$

**Symbols.** dT/dt: reactor temperature derivative returned by the energy balance [K/s]; T_ref: enthalpy reference temperature [K]; T_1 = 298.15 K, T_2 = 350 K

**Assumptions.**
- Semibatch operation: inlet only, dV/dt = F, no outlet stream
- Species enthalpies defined as h_i(T) = integral of cp_i from T_ref to T, so changing T_ref shifts each h_i by a species-dependent constant
- Feed and reactor compositions differ, so a reference-dependent error cannot cancel
- No reaction heat (reference heat of reaction 0, rate constant ~0) and no heat transfer (bath at reactor temperature)

**Code under test.** PharmaPy/Reactors.py: SemibatchReactor.energy_balances (inherited from CSTR) (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. Changing the enthalpy reference shifts inlet and reactor species enthalpies by the same species-dependent constants. With the inlet composition used for both terms in the semibatch enthalpy-flow difference, those shifts cancel. Comparing independently constructed reactors at two reference temperatures is a valid metamorphic check and can expose a composition-weighting error in that balance.

**Problems noted.**
- The invariant is tested at one state and composition, so it does not establish behavior across all operating states.
- The check relies on the selected reaction and heat-transfer terms being negligible or zero.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.0593); post: pass (3.43e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (enthalpy reference states are arbitrary)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 0
KIND = "metamorphic"
STATEMENT = ("The temperature derivative of a semibatch reactor is a physical quantity and must be "
             "invariant to the arbitrary enthalpy reference temperature used to tabulate species enthalpies.")
EQUATION = r"\left.\frac{dT}{dt}\right|_{T_{ref}=T_1} = \left.\frac{dT}{dt}\right|_{T_{ref}=T_2}"
SYMBOLS = ("dT/dt: reactor temperature derivative returned by the energy balance [K/s]; "
           "T_ref: enthalpy reference temperature [K]; T_1 = 298.15 K, T_2 = 350 K")
ASSUMPTIONS = [
    "Semibatch operation: inlet only, dV/dt = F, no outlet stream",
    "Species enthalpies defined as h_i(T) = integral of cp_i from T_ref to T, so changing T_ref shifts each h_i by a species-dependent constant",
    "Feed and reactor compositions differ, so a reference-dependent error cannot cancel",
    "No reaction heat (reference heat of reaction 0, rate constant ~0) and no heat transfer (bath at reactor temperature)",
]
REFERENCE = "Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (enthalpy reference states are arbitrary)"
# Algebraic evaluation in double precision; enthalpies ~1e4 J/mol give round-off ~1e-12 relative.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Reactors import SemibatchReactor
    from PharmaPy.Phases import LiquidPhase
    from PharmaPy.Streams import LiquidStream
    from PharmaPy.Kinetics import RxnKinetics

    path = "tests/integration/data/pfr_test_pure_comp.json"
    T, T_in, F, V = 320.0, 300.0, 1e-6, 0.002

    def dTdt(temp_ref):
        phase = LiquidPhase(path, temp=T, vol=V, mole_conc=[0.5, 0.0, 0.0, 0.0],
                            name_solv="solv", verbose=False)
        inlet = LiquidStream(path, temp=T_in, vol_flow=F,
                             mole_conc=[0.0, 1.0, 0.0, 0.0], name_solv="solv",
                             verbose=False)
        kin = RxnKinetics(path, k_params=0.0, ea_params=0.0,
                          stoich_matrix=[-1, -1, 1],
                          partic_species=["A", "B", "C"], delta_hrxn=0.0)
        r = SemibatchReactor(vol_tank=V / 0.75, isothermal=False,
                             ht_mode="bath", temp_ref=temp_ref)
        r.Phases = phase
        r.Kinetics = kin
        r.Inlet = inlet
        r.u_ht = 500.0
        r.set_names()
        c = np.asarray(r.Liquid_1.mole_conc, dtype=float)
        c_in = np.asarray(inlet.mole_conc, dtype=float)
        inputs = {"Inlet": {"vol_flow": F, "mole_conc": c_in, "temp": T_in}}
        return float(np.atleast_1d(r.energy_balances(0.0, c, V, T, T, inputs))[0])

    a = dTdt(298.15)
    b = dTdt(350.0)
    return abs(a - b) / max(abs(a), abs(b), 1e-30)

```
</details>


### i87_c3: For an ideal liquid semibatch system with no reaction heat or heat transfer, adding feed at the reactor temperature causes no temperature change, regardless of feed composition.

**Statement.** Feeding an ideal liquid at the reactor temperature into an adiabatic, non-reacting semibatch reactor cannot change its temperature, whatever the feed composition.

$$
T_{in} = T \;\Rightarrow\; \frac{dT}{dt} = \frac{F \sum_i c_{in,i}\,[h_i(T_{in}) - h_i(T)]}{V \sum_i c_i c_{p,i}} = 0
$$

**Symbols.** T: reactor temperature [K]; T_in: feed temperature [K]; F: feed flow [m^3/s]; V: liquid volume [m^3]; c_i, c_in,i: reactor and feed molar concentrations [mol/m^3]; h_i: pure-liquid molar enthalpy [J/mol]; c_p,i: pure-liquid molar heat capacity [J/mol/K]. Residual is scaled by F/V x 1 K

**Assumptions.**
- Ideal liquid mixture (no heat of mixing), so mixing liquids at equal temperature releases no heat
- Semibatch operation: inlet only, dV/dt = F, no outlet stream
- No reaction heat (reference heat of reaction 0, rate constant ~0)
- No heat transfer: bath temperature equals reactor temperature
- Enthalpy reference temperature (298.15 K) differs from T, so reference-dependent errors are not hidden

**Code under test.** PharmaPy/Reactors.py: SemibatchReactor.energy_balances (inherited from CSTR) (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. At equal temperatures each species has zero inlet-to-reactor sensible enthalpy difference, independent of its concentration. The chosen cases use differing feed and reactor compositions, so an erroneous composition-weighted enthalpy subtraction can produce a nonzero result. The residual is normalized by a temperature-rate scale and the tolerance is reasonable for this direct balance evaluation.

**Problems noted.**
- Only two feed/reactor composition pairs are exercised, so the test samples rather than exhaustively covers the stated composition independence.
- The small nonzero reaction rate mentioned in the comments is harmless here because the configured reaction enthalpy is zero.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.525); post: pass (1.49e-13).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Fogler, Elements of Chemical Reaction Engineering, energy balance for unsteady-state/semibatch reactors

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("Feeding an ideal liquid at the reactor temperature into an adiabatic, non-reacting semibatch "
             "reactor cannot change its temperature, whatever the feed composition.")
EQUATION = r"T_{in} = T \;\Rightarrow\; \frac{dT}{dt} = \frac{F \sum_i c_{in,i}\,[h_i(T_{in}) - h_i(T)]}{V \sum_i c_i c_{p,i}} = 0"
SYMBOLS = ("T: reactor temperature [K]; T_in: feed temperature [K]; F: feed flow [m^3/s]; V: liquid volume [m^3]; "
           "c_i, c_in,i: reactor and feed molar concentrations [mol/m^3]; h_i: pure-liquid molar enthalpy [J/mol]; "
           "c_p,i: pure-liquid molar heat capacity [J/mol/K]. Residual is scaled by F/V x 1 K")
ASSUMPTIONS = [
    "Ideal liquid mixture (no heat of mixing), so mixing liquids at equal temperature releases no heat",
    "Semibatch operation: inlet only, dV/dt = F, no outlet stream",
    "No reaction heat (reference heat of reaction 0, rate constant ~0)",
    "No heat transfer: bath temperature equals reactor temperature",
    "Enthalpy reference temperature (298.15 K) differs from T, so reference-dependent errors are not hidden",
]
REFERENCE = "Fogler, Elements of Chemical Reaction Engineering, energy balance for unsteady-state/semibatch reactors"
# Exact zero expected; round-off in enthalpy differences ~1e-12 relative to F/V*1K scale.
# The expected bug gives a residual of order 0.1.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Reactors import SemibatchReactor
    from PharmaPy.Phases import LiquidPhase
    from PharmaPy.Streams import LiquidStream
    from PharmaPy.Kinetics import RxnKinetics

    path = "tests/integration/data/pfr_test_pure_comp.json"
    F, V = 1e-6, 0.002
    worst = 0.0
    for T, c_r, c_f in [(320.0, [0.5, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0]),
                        (340.0, [0.2, 0.3, 0.1, 0.0], [1.5, 0.0, 0.0, 0.0])]:
        phase = LiquidPhase(path, temp=T, vol=V, mole_conc=c_r,
                            name_solv="solv", verbose=False)
        inlet = LiquidStream(path, temp=T, vol_flow=F, mole_conc=c_f,
                             name_solv="solv", verbose=False)
        kin = RxnKinetics(path, k_params=0.0, ea_params=0.0,
                          stoich_matrix=[-1, -1, 1],
                          partic_species=["A", "B", "C"], delta_hrxn=0.0)
        r = SemibatchReactor(vol_tank=V / 0.75, isothermal=False,
                             ht_mode="bath", temp_ref=298.15)
        r.Phases = phase
        r.Kinetics = kin
        r.Inlet = inlet
        r.u_ht = 500.0
        r.set_names()
        c = np.asarray(r.Liquid_1.mole_conc, dtype=float)
        c_in = np.asarray(inlet.mole_conc, dtype=float)
        inputs = {"Inlet": {"vol_flow": F, "mole_conc": c_in, "temp": T}}
        dTdt = float(np.atleast_1d(r.energy_balances(0.0, c, V, T, T, inputs))[0])
        # Rate from the (negligible) reaction: k ~ 2e-16, so its contribution is far below tolerance.
        worst = max(worst, abs(dTdt) / (F / V * 1.0))
    return worst

```
</details>


## #101: High: [Phases] Multi-temperature VaporPhase mass-basis latent heat drops component columns

Category: shape_indexing · touched: `PharmaPy/Drying_Model.py`, `PharmaPy/Phases.py` · pre `281aefc91d` → post `280791133c`


### i101_c1: Adding a supercritical carrier species must leave each condensable species’ pure-component latent heat unchanged, while the carrier’s latent heat is zero and the species axis remains aligned.

**Statement.** Adding a non-condensable (supercritical) carrier gas to a mixture must not change the latent heat of vaporization of any condensable species: the carrier's own latent heat is zero, and the species axis of the result stays aligned with the species list.

$$
\Delta h^{vap}_{i}\big|_{\{N_2\}\cup S}(T) = \Delta h^{vap}_{i}\big|_{S}(T)\ \ \forall i\in S,\qquad \Delta h^{vap}_{N_2}(T)=0\ \text{for}\ T>T_{c,N_2}
$$

**Symbols.** \Delta h^{vap}_i: latent heat of vaporization of species i [J/kg on mass basis, J/mol on mole basis]; S: set of condensable species {water, ethanol}; N_2: non-condensable carrier; T: temperature [K]; T_{c,N_2}: critical temperature of nitrogen [K] (126.2 K)

**Assumptions.**
- Latent heat is a pure-component property; it does not depend on which other species are in the list
- A species above its critical temperature has no liquid-vapor transition, so its latent heat is zero
- The returned array has one column per species, in the order of the property database
- Every requested temperature (300-360 K) is above T_c of N2 and below T_c of water and ethanol

**Code under test.** PharmaPy.Phases.VaporPhase.getHeatVaporization (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The method computes latent heat from species-specific critical temperatures, reference temperatures, and enthalpies; other species do not enter that calculation. Comparing the condensables’ outputs before and after adding nitrogen is a valid metamorphic check. The shape assertion also catches loss of the supercritical species column, and the zero assertion checks its latent heat.

**Problems noted.**
- Uses synthetic nitrogen, water, and ethanol property arrays rather than the repository’s property database; the tested temperatures satisfy the stated critical-temperature assumptions.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1e+06); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids, 5th ed. (latent heat as a pure-component property; Watson correlation)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 101
KIND = "metamorphic"
STATEMENT = ("Adding a non-condensable (supercritical) carrier gas to a mixture must not change "
             "the latent heat of vaporization of any condensable species: the carrier's own latent "
             "heat is zero, and the species axis of the result stays aligned with the species list.")
EQUATION = r"\Delta h^{vap}_{i}\big|_{\{N_2\}\cup S}(T) = \Delta h^{vap}_{i}\big|_{S}(T)\ \ \forall i\in S,\qquad \Delta h^{vap}_{N_2}(T)=0\ \text{for}\ T>T_{c,N_2}"
SYMBOLS = ("\\Delta h^{vap}_i: latent heat of vaporization of species i [J/kg on mass basis, J/mol on mole basis]; "
           "S: set of condensable species {water, ethanol}; N_2: non-condensable carrier; "
           "T: temperature [K]; T_{c,N_2}: critical temperature of nitrogen [K] (126.2 K)")
ASSUMPTIONS = [
    "Latent heat is a pure-component property; it does not depend on which other species are in the list",
    "A species above its critical temperature has no liquid-vapor transition, so its latent heat is zero",
    "The returned array has one column per species, in the order of the property database",
    "Every requested temperature (300-360 K) is above T_c of N2 and below T_c of water and ethanol",
]
REFERENCE = "Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids, 5th ed. (latent heat as a pure-component property; Watson correlation)"
TOLERANCE = 1e-9  # pure algebra on identical inputs; any real misalignment gives an O(1) residual


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import VaporPhase

    def make(mw, tc, dh, tref):
        v = object.__new__(VaporPhase)
        v.mw = np.asarray(mw, dtype=float)            # [g/mol]
        v.t_crit = np.asarray(tc, dtype=float)        # [K]
        v.delta_hvap = np.asarray(dh, dtype=float)    # [J/mol]
        v.tref_hvap = np.asarray(tref, dtype=float)   # [K]
        v.num_species = len(v.mw)
        return v

    # species: nitrogen, water, ethanol
    mw = [28.0134, 18.015, 46.07]
    tc = [126.2, 647.1, 513.9]
    dh = [5570.0, 40650.0, 38560.0]
    tref = [77.35, 373.15, 351.4]

    mix = make(mw, tc, dh, tref)                 # with inert carrier first
    cond = make(mw[1:], tc[1:], dh[1:], tref[1:])  # condensables only

    worst = 0.0
    for temp in (330.0, np.array([300.0, 330.0, 360.0])):
        n_t = np.atleast_1d(temp).size
        exp_shape = (3,) if n_t == 1 else (n_t, 3)
        for basis in ("mass", "mole"):
            try:
                full = np.asarray(mix.getHeatVaporization(temp, basis=basis), dtype=float)
                ref = np.asarray(cond.getHeatVaporization(temp, basis=basis), dtype=float)
            except Exception:
                return 1e6
            if full.shape != exp_shape:
                return 1e6
            full2 = np.atleast_2d(full)
            ref2 = np.atleast_2d(ref)
            scale = max(np.max(np.abs(ref2)), 1e-30)
            # inert column must be zero
            worst = max(worst, np.max(np.abs(full2[:, 0])) / scale)
            # condensable columns unchanged by adding the inert
            worst = max(worst, np.max(np.abs(full2[:, 1:] - ref2)) / scale)
    return float(worst)

```
</details>


### i101_c2: Mass- and mole-basis latent heats for a species convert through its molar mass; at that species’ reference temperature, the mole-basis value equals its tabulated reference enthalpy.

**Statement.** For each species, the mass-basis latent heat times its molar mass must equal the mole-basis latent heat, with both arrays of the same shape. At a species' reference temperature, the mole-basis latent heat must equal the tabulated value.

$$
\Delta h^{vap}_{i,\mathrm{mass}}(T_k)\,\frac{M_i}{1000} = \Delta h^{vap}_{i,\mathrm{mol}}(T_k)\ \ \forall i,k;\qquad \Delta h^{vap}_{i,\mathrm{mol}}(T_{ref,i}) = \Delta h^{vap}_{i,ref}
$$

**Symbols.** \Delta h^{vap}_{i,mass}: latent heat of species i [J/kg]; \Delta h^{vap}_{i,mol}: latent heat of species i [J/mol]; M_i: molar mass [g/mol] (division by 1000 converts it to kg/mol); T_k: k-th requested temperature [K]; T_{ref,i}: temperature at which the tabulated latent heat is given [K]; \Delta h^{vap}_{i,ref}: tabulated latent heat [J/mol]

**Assumptions.**
- Mass and mole bases differ only by the molar mass of each species: J/kg = (J/mol) / (kg/mol)
- The temperature-extrapolation factor equals 1 at T = T_ref (a requirement of any correlation anchored at T_ref)
- A supercritical species (N2) has zero latent heat on both bases, so its column must exist and be zero in both
- An array of temperatures stands for independent nodes; the result has shape (n_T, n_species)

**Code under test.** PharmaPy.Phases.VaporPhase.getHeatVaporization (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The unit conversion follows directly from J/kg multiplied by kg/mol. The anchor checks independently compare the method’s output at each species’ reference temperature with the supplied tabulated value. The shape checks exercise the intended full species axis, including the zero nitrogen column.

**Problems noted.**
- Uses synthetic species properties. The tested temperatures include nitrogen above its critical temperature and both condensables below theirs, so the zero-column assumption applies.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1e+06); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids, 5th ed. (Watson correlation anchored at a reference enthalpy of vaporization)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 101
KIND = "dimensional"
STATEMENT = ("For each species, the mass-basis latent heat times its molar mass must equal the "
             "mole-basis latent heat, with both arrays of the same shape. At a species' reference "
             "temperature, the mole-basis latent heat must equal the tabulated value.")
EQUATION = r"\Delta h^{vap}_{i,\mathrm{mass}}(T_k)\,\frac{M_i}{1000} = \Delta h^{vap}_{i,\mathrm{mol}}(T_k)\ \ \forall i,k;\qquad \Delta h^{vap}_{i,\mathrm{mol}}(T_{ref,i}) = \Delta h^{vap}_{i,ref}"
SYMBOLS = ("\\Delta h^{vap}_{i,mass}: latent heat of species i [J/kg]; \\Delta h^{vap}_{i,mol}: latent heat of species i [J/mol]; "
           "M_i: molar mass [g/mol] (division by 1000 converts it to kg/mol); T_k: k-th requested temperature [K]; "
           "T_{ref,i}: temperature at which the tabulated latent heat is given [K]; \\Delta h^{vap}_{i,ref}: tabulated latent heat [J/mol]")
ASSUMPTIONS = [
    "Mass and mole bases differ only by the molar mass of each species: J/kg = (J/mol) / (kg/mol)",
    "The temperature-extrapolation factor equals 1 at T = T_ref (a requirement of any correlation anchored at T_ref)",
    "A supercritical species (N2) has zero latent heat on both bases, so its column must exist and be zero in both",
    "An array of temperatures stands for independent nodes; the result has shape (n_T, n_species)",
]
REFERENCE = "Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids, 5th ed. (Watson correlation anchored at a reference enthalpy of vaporization)"
TOLERANCE = 1e-9  # unit conversion and an exact factor of 1; only round-off is expected


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import VaporPhase

    mw = np.array([18.015, 28.0134, 46.07])      # water, nitrogen, ethanol [g/mol]
    tc = np.array([647.1, 126.2, 513.9])         # [K]
    dh = np.array([40650.0, 5570.0, 38560.0])    # [J/mol] at tref
    tref = np.array([373.15, 77.35, 351.4])      # [K]

    v = object.__new__(VaporPhase)
    v.mw, v.t_crit, v.delta_hvap, v.tref_hvap = mw, tc, dh, tref
    v.num_species = 3

    worst = 0.0
    temps = np.array([351.4, 373.15, 330.0])
    cases = [(temps, (3, 3)), (373.15, (3,))]
    for temp, shape in cases:
        try:
            hm = np.asarray(v.getHeatVaporization(temp, basis="mole"), dtype=float)
            hk = np.asarray(v.getHeatVaporization(temp, basis="mass"), dtype=float)
        except Exception:
            return 1e6
        if hm.shape != shape or hk.shape != shape:
            return 1e6
        hm2, hk2 = np.atleast_2d(hm), np.atleast_2d(hk)
        scale = max(np.max(np.abs(hm2)), 1e-30)
        # basis consistency, column by column
        worst = max(worst, np.max(np.abs(hk2 * mw / 1000.0 - hm2)) / scale)
        # supercritical N2 column is zero
        worst = max(worst, np.max(np.abs(hm2[:, 1])) / scale,
                    np.max(np.abs(hk2[:, 1] * mw[1] / 1000.0)) / scale)

    # anchor values at each species' own reference temperature
    hm = np.atleast_2d(v.getHeatVaporization(temps, basis="mole"))
    worst = max(worst, abs(hm[1, 0] - dh[0]) / dh[0])   # water at 373.15 K
    worst = max(worst, abs(hm[0, 2] - dh[2]) / dh[2])   # ethanol at 351.4 K
    return float(worst)

```
</details>


### i101_c3: With heat transfer and heat loss set to zero, latent evaporation cools the condensed phase at a rate equal to the sum of each volatile species’ mass drying rate times its own mass-basis latent heat, divided by the condensed-phase volumetric heat capacity.

**Statement.** In the dryer's condensed-phase energy balance, with no heat transfer and no heat loss, the evaporative cooling rate must equal the sum over volatile species of each one's own mass drying rate times its own latent heat, divided by the condensed-phase heat capacity. The inert carrier contributes nothing.

$$
\frac{dT_{c}}{dt}\Big|_{n} = -\frac{\sum_{j\in V}\dot m_{n,j}\,\lambda_j(T_{c,n})}{\rho_s(1-\varepsilon)c_{p,s}+\varepsilon S_n c_{p,l}\rho_l},\qquad \lambda_j(T_{ref,j})=\frac{1000\,\Delta h^{vap}_{j,ref}}{M_j}
$$

**Symbols.** T_c: condensed-phase temperature [K]; n: spatial node; V: volatile species (water, ethanol); \dot m_{n,j}: mass drying rate of species j at node n [kg/m^3/s]; \lambda_j: latent heat of species j [J/kg]; \rho_s: solid density [kg/m^3]; \varepsilon: porosity [-]; c_{p,s}: solid heat capacity [J/kg/K]; S_n: saturation [-] (0 here); c_{p,l}: liquid heat capacity [J/kg/K]; \rho_l: liquid density [kg/m^3]; \Delta h^{vap}_{j,ref}: tabulated latent heat [J/mol] at T_{ref,j}; M_j: molar mass [g/mol]

**Assumptions.**
- Gas-to-solid heat transfer is switched off (h_T_j = 0) and condensed-phase heat loss is zero
- Each volatile's drying rate is multiplied by that same volatile's latent heat, on a mass basis
- The non-condensable carrier (N2, index 1, supercritical) has zero drying rate and zero latent heat
- The condensed temperature equals both volatiles' reference temperature (350 K), so the latent heat equals the tabulated value
- Holds for any number of nodes, including a single node
- Gas convection is replaced by a zero-gradient flux stub because the gas balance is not under test

**Code under test.** PharmaPy.Drying_Model.Drying.energy_balance and PharmaPy.Phases.VaporPhase.getHeatVaporization (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The expected derivative is independently calculated from supplied latent enthalpies, molar masses, rates, and the solid heat-capacity term. The direct energy-balance call checks species-by-species latent pairing and the condensed-phase sign and denominator, with both single-node and multi-node cases. Its tolerance allows floating-point arithmetic while remaining tight for this algebraic evaluation.

**Problems noted.**
- The exact reference-temperature setup avoids Watson extrapolation, so this check verifies the latent pairing and energy-balance contribution, not the temperature dependence of the latent heat.
- The zero-gradient flux stub isolates the condensed-phase law; this candidate does not validate the gas energy balance.

**Execution.** did not trigger (holds before and after). Pre: pass (0); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Mujumdar (ed.), Handbook of Industrial Drying (energy balance of the wet solid during drying: evaporative cooling = sum of drying rate x latent heat)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 101
KIND = "balance_closure"
STATEMENT = ("In the dryer's condensed-phase energy balance, with no heat transfer and no heat loss, "
             "the evaporative cooling rate must equal the sum over volatile species of each one's own "
             "mass drying rate times its own latent heat, divided by the condensed-phase heat capacity. "
             "The inert carrier contributes nothing.")
EQUATION = r"\frac{dT_{c}}{dt}\Big|_{n} = -\frac{\sum_{j\in V}\dot m_{n,j}\,\lambda_j(T_{c,n})}{\rho_s(1-\varepsilon)c_{p,s}+\varepsilon S_n c_{p,l}\rho_l},\qquad \lambda_j(T_{ref,j})=\frac{1000\,\Delta h^{vap}_{j,ref}}{M_j}"
SYMBOLS = ("T_c: condensed-phase temperature [K]; n: spatial node; V: volatile species (water, ethanol); "
           "\\dot m_{n,j}: mass drying rate of species j at node n [kg/m^3/s]; \\lambda_j: latent heat of species j [J/kg]; "
           "\\rho_s: solid density [kg/m^3]; \\varepsilon: porosity [-]; c_{p,s}: solid heat capacity [J/kg/K]; S_n: saturation [-] (0 here); "
           "c_{p,l}: liquid heat capacity [J/kg/K]; \\rho_l: liquid density [kg/m^3]; \\Delta h^{vap}_{j,ref}: tabulated latent heat [J/mol] at T_{ref,j}; M_j: molar mass [g/mol]")
ASSUMPTIONS = [
    "Gas-to-solid heat transfer is switched off (h_T_j = 0) and condensed-phase heat loss is zero",
    "Each volatile's drying rate is multiplied by that same volatile's latent heat, on a mass basis",
    "The non-condensable carrier (N2, index 1, supercritical) has zero drying rate and zero latent heat",
    "The condensed temperature equals both volatiles' reference temperature (350 K), so the latent heat equals the tabulated value",
    "Holds for any number of nodes, including a single node",
    "Gas convection is replaced by a zero-gradient flux stub because the gas balance is not under test",
]
REFERENCE = "Mujumdar (ed.), Handbook of Industrial Drying (energy balance of the wet solid during drying: evaporative cooling = sum of drying rate x latent heat)"
TOLERANCE = 1e-9  # one algebraic right-hand-side evaluation, no integration


def residual() -> float:
    import numpy as np
    from types import SimpleNamespace
    import PharmaPy.Drying_Model as dm
    from PharmaPy.Drying_Model import Drying
    from PharmaPy.Phases import VaporPhase

    mw = np.array([18.0, 28.0134, 46.0])        # water-like, N2, ethanol-like [g/mol]
    tc = np.array([647.0, 126.2, 514.0])        # [K]
    dh = np.array([41000.0, 5570.0, 38600.0])   # [J/mol]
    tref = np.array([350.0, 77.35, 350.0])      # [K]

    vap = object.__new__(VaporPhase)
    vap.mw, vap.t_crit, vap.delta_hvap, vap.tref_hvap = mw, tc, dh, tref
    vap.num_species = 3

    idx_vol = np.array([0, 2])
    lam = dh[idx_vol] / mw[idx_vol] * 1000.0     # [J/kg], value at T = tref

    rho_sol, cp_sol, por = 1200.0, 1500.0, 0.4
    denom = rho_sol * (1 - por) * cp_sol         # saturation = 0 -> liquid term vanishes

    orig_fvm = dm.high_resolution_fvm
    dm.high_resolution_fvm = lambda f, boundary_cond, *a, **k: np.full(
        np.asarray(f).size + 1, float(boundary_cond))
    worst = 0.0
    try:
        base_rates = np.array([[2.0e-3, 0.0, 1.0e-3],
                               [5.0e-4, 0.0, 3.0e-3],
                               [1.5e-3, 0.0, 2.5e-4]])  # [kg/m^3/s]
        for n in (3, 1):
            dryer = Drying(number_nodes=n, supercrit_names=["nitrogen"])
            dryer.idx_volatiles = idx_vol
            dryer.idx_supercrit = np.array([1])
            dryer.num_volatiles = 2
            dryer.porosity = por
            dryer.rho_sol = rho_sol
            dryer.cp_sol = cp_sol
            dryer.rho_liq = 800.0
            dryer.h_T_j = 0.0
            dryer.a_V = 1.0
            dryer.dz = np.full(n, 0.01)
            dryer.Vapor_1 = SimpleNamespace(
                mw=mw,
                getCp=lambda temp, mass_frac, basis: np.full(np.atleast_1d(temp).shape, 1100.0),
                getHeatVaporization=vap.getHeatVaporization,
            )
            dryer.Liquid_1 = SimpleNamespace(
                getCp=lambda temp, mass_frac, basis: np.full(np.atleast_1d(temp).shape, 2000.0),
            )
            temp_gas = np.full(n, 330.0)
            temp_sol = np.full(n, 350.0)
            satur = np.zeros(n)
            y_gas = np.tile([0.05, 0.90, 0.05], (n, 1))
            x_liq = np.tile([0.5, 0.5], (n, 1))
            u_gas = np.ones(n)
            rho_gas = np.full(n, 1.1)
            dry_rate = base_rates[:n].copy()

            try:
                out = dryer.energy_balance(0.0, temp_gas, temp_sol, satur, y_gas, x_liq,
                                           u_gas, rho_gas, dry_rate, {"temp": 330.0})
                dTc = np.asarray(out[1], dtype=float).ravel()
            except Exception:
                return 1e6
            expected = -(dry_rate[:, idx_vol] @ lam) / denom
            if dTc.shape != expected.shape:
                return 1e6
            worst = max(worst, np.max(np.abs(dTc - expected)) / np.max(np.abs(expected)))
    finally:
        dm.high_resolution_fvm = orig_fvm
    return float(worst)

```
</details>


## #156: High: [Phases/Streams] Keep solid moles synchronized after mass updates

Category: conservation · touched: `PharmaPy/MixedPhases.py`, `PharmaPy/Phases.py`, `PharmaPy/Streams.py` · pre `ad72512c43` → post `86c43ecb45`


### i156_c1: Solid mole amount follows from mass and mixture-average molecular weight; distribution-derived solid mass is density times shape-adjusted third moment.

**Statement.** After SolidPhase.updatePhase changes the solid inventory (explicit mass, or a new number distribution), the stored mole amount must equal the stored mass converted with 1000 g/kg and the mass-fraction-weighted mixture molecular weight, and a distribution update must give mass = rho_s * kv * mu_3.

$$
n_s = \frac{1000\,m_s}{\bar M},\quad \frac{1}{\bar M}=\sum_i \frac{w_i}{M_i},\quad m_s^{(distrib)} = \rho_s\,k_v\,\mu_3,\quad \frac{1}{\rho_s}=\sum_i\frac{w_i}{\rho_{s,i}},\quad \mu_3 = 10^{-18}\int f(x)\,x^3\,dx
$$

**Symbols.** n_s: solid moles [mol]; m_s: solid mass [kg]; 1000: g per kg; \bar M: mixture average molecular weight [g/mol]; w_i: solid mass fraction of species i [-]; M_i: molecular weight of species i [g/mol]; rho_s: solid mixture density [kg/m^3]; rho_{s,i}: pure-solid density [kg/m^3]; k_v: volumetric shape factor [-]; mu_3: third moment of the total-population number distribution [m^3]; f(x): number distribution [#/um]; x: crystal size [um]; 10^{-18}: um^3 to m^3

**Assumptions.**
- Solid composition is fixed (mass fractions 0.6 A / 0.4 C), so only the amount changes
- Solid density follows ideal volume-additive mixing of pure-solid densities, with no temperature dependence
- The distribution passed to updatePhase is a total-population number density [#/um]
- Third moment evaluated by trapezoidal quadrature on the given size grid
- Zero mass fractions replaced by machine epsilon contribute only ~1e-16 relative error

**Code under test.** PharmaPy.Phases.SolidPhase.__init__, SolidPhase.updatePhase, SolidPhase.getMoments, SolidPhase.getDensity (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **fragile**, high confidence. The mass-to-moles relation and density-times-shape-adjusted-third-moment mass relation hold for the stated fixed-composition model. The expected third moment is independently calculated, but it uses the same trapezoidal quadrature convention as getMoments. Physics does not require that particular quadrature; a correct implementation using another grid integration convention could disagree beyond the very tight tolerance.

**Problems noted.**
- The quadrature convention is implementation-specific and the check allows no discretization difference from another correct convention.
- The test uses only one fixed composition, so it does not exercise composition changes.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.667); post: pass (1.07e-15).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (moment definitions); Felder & Rousseau, Elementary Principles of Chemical Processes (mass-mole conversion)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 156
KIND = "dimensional"
STATEMENT = ("After SolidPhase.updatePhase changes the solid inventory (explicit mass, or a new "
             "number distribution), the stored mole amount must equal the stored mass converted "
             "with 1000 g/kg and the mass-fraction-weighted mixture molecular weight, and a "
             "distribution update must give mass = rho_s * kv * mu_3.")
EQUATION = r"n_s = \frac{1000\,m_s}{\bar M},\quad \frac{1}{\bar M}=\sum_i \frac{w_i}{M_i},\quad m_s^{(distrib)} = \rho_s\,k_v\,\mu_3,\quad \frac{1}{\rho_s}=\sum_i\frac{w_i}{\rho_{s,i}},\quad \mu_3 = 10^{-18}\int f(x)\,x^3\,dx"
SYMBOLS = ("n_s: solid moles [mol]; m_s: solid mass [kg]; 1000: g per kg; \\bar M: mixture average "
           "molecular weight [g/mol]; w_i: solid mass fraction of species i [-]; M_i: molecular weight "
           "of species i [g/mol]; rho_s: solid mixture density [kg/m^3]; rho_{s,i}: pure-solid density "
           "[kg/m^3]; k_v: volumetric shape factor [-]; mu_3: third moment of the total-population "
           "number distribution [m^3]; f(x): number distribution [#/um]; x: crystal size [um]; "
           "10^{-18}: um^3 to m^3")
ASSUMPTIONS = [
    "Solid composition is fixed (mass fractions 0.6 A / 0.4 C), so only the amount changes",
    "Solid density follows ideal volume-additive mixing of pure-solid densities, with no temperature dependence",
    "The distribution passed to updatePhase is a total-population number density [#/um]",
    "Third moment evaluated by trapezoidal quadrature on the given size grid",
    "Zero mass fractions replaced by machine epsilon contribute only ~1e-16 relative error",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (moment definitions); Felder & Rousseau, Elementary Principles of Chemical Processes (mass-mole conversion)"
# Purely algebraic with O(1e-16) perturbations from eps-substituted fractions; 1e-9 is far
# above round-off yet far below any stale-mole error (factor ~3 here).
TOLERANCE = 1e-9


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    # Species order in database: A, B, C, D, solvent
    mw = {"A": 100.0, "C": 150.0}            # [g/mol]
    rho = {"A": 1230.0, "C": 1200.0}         # [kg/m^3] solid
    wA, wC = 0.6, 0.4
    inv_mw_av = wA / mw["A"] + wC / mw["C"]          # [mol/g]
    rho_s = 1.0 / (wA / rho["A"] + wC / rho["C"])    # [kg/m^3]

    def mf():
        return [wA, 0.0, wC, 0.0, 0.0]

    res = []

    # Case a: explicit mass update
    ph = SolidPhase(path, mass=1.0, mass_frac=mf())
    m_new = 3.0  # [kg]
    ph.updatePhase(mass=m_new)
    n_exp = m_new * 1000.0 * inv_mw_av
    res.append(abs(ph.moles - n_exp) / abs(n_exp))
    res.append(abs(ph.mass - m_new) / m_new)

    # Case b: distribution update (number-based, total population)
    kv = 0.5
    x = np.linspace(10.0, 500.0, 40)  # [um]
    f0 = 8.0e5 * np.exp(-0.5 * ((x - 200.0) / 60.0) ** 2)  # [#/um]
    ph2 = SolidPhase(path, mass=0, mass_frac=mf(), x_distrib=x, distrib=f0, kv=kv)
    f_new = 2.5 * f0
    ph2.updatePhase(distrib=f_new)

    integrand = f_new * x ** 3
    mu3 = np.sum(0.5 * (integrand[1:] + integrand[:-1]) * np.diff(x)) * 1e-18  # [m^3]
    m_exp = rho_s * kv * mu3
    n_exp2 = m_exp * 1000.0 * inv_mw_av
    res.append(abs(ph2.mass - m_exp) / abs(m_exp))
    res.append(abs(ph2.moles - n_exp2) / abs(n_exp2))

    return float(max(res))

```
</details>


### i156_c2: For a slurry initialized from volume-normalized moments, the physical solid volume is the shape-adjusted third moment times slurry volume; phase volumes sum to slurry volume, and mass and moles follow from density and molecular weight.

**Statement.** For a Slurry specified by volume-normalized moments, the solid phase must hold the physical solid inventory: volume V*kv*mu3, mass rho_s*V*kv*mu3, moles 1000*mass/Mbar, and liquid plus solid volume must close to the slurry volume.

$$
V_s = V\,k_v\,\mu_3',\quad m_s = \rho_s V_s,\quad n_s = \frac{1000\,m_s}{\bar M},\quad V_L + V_s = V
$$

**Symbols.** V: slurry volume [m^3]; mu_3': volume-normalized third moment [m^3/m^3]; k_v: volumetric shape factor [-]; V_s: solid volume [m^3]; V_L: liquid volume [m^3]; rho_s: solid mixture density, 1/rho_s = sum_i w_i/rho_{s,i} [kg/m^3]; m_s: solid mass [kg]; n_s: solid moles [mol]; \bar M: mixture molecular weight, 1/\bar M = sum_i w_i/M_i [g/mol]; 1000: g per kg

**Assumptions.**
- Slurry moments are per unit slurry volume, so total moments are V times them
- Liquid and solid volumes are additive (no excess volume)
- Solid density follows ideal volume-additive mixing and does not depend on temperature
- Solid composition is fixed (0.6 A / 0.4 C by mass)

**Code under test.** PharmaPy.MixedPhases.Slurry.Phases setter; PharmaPy.Phases.SolidPhase.updatePhase and getDensity (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The expected solid volume, mass, and amount are calculated directly from the input moments, mixture properties, and physical definitions, independently of the update path. The liquid volume is the remaining slurry volume under the model's additive-volume assumption. The check uses a valid third moment and calls the touched Slurry and SolidPhase paths.

**Problems noted.**
- The check covers one fixed composition and one admissible moment vector.
- Volume closure assumes additive liquid and solid volumes, which is the convention used by this model.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (999); post: pass (9.12e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (population balance moments and solids volume fraction)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 156
KIND = "balance_closure"
STATEMENT = ("For a Slurry specified by volume-normalized moments, the solid phase must hold "
             "the physical solid inventory: volume V*kv*mu3, mass rho_s*V*kv*mu3, moles "
             "1000*mass/Mbar, and liquid plus solid volume must close to the slurry volume.")
EQUATION = r"V_s = V\,k_v\,\mu_3',\quad m_s = \rho_s V_s,\quad n_s = \frac{1000\,m_s}{\bar M},\quad V_L + V_s = V"
SYMBOLS = ("V: slurry volume [m^3]; mu_3': volume-normalized third moment [m^3/m^3]; k_v: volumetric "
           "shape factor [-]; V_s: solid volume [m^3]; V_L: liquid volume [m^3]; rho_s: solid mixture "
           "density, 1/rho_s = sum_i w_i/rho_{s,i} [kg/m^3]; m_s: solid mass [kg]; n_s: solid moles "
           "[mol]; \\bar M: mixture molecular weight, 1/\\bar M = sum_i w_i/M_i [g/mol]; 1000: g per kg")
ASSUMPTIONS = [
    "Slurry moments are per unit slurry volume, so total moments are V times them",
    "Liquid and solid volumes are additive (no excess volume)",
    "Solid density follows ideal volume-additive mixing and does not depend on temperature",
    "Solid composition is fixed (0.6 A / 0.4 C by mass)",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (population balance moments and solids volume fraction)"
# Algebraic relations only; the eps substitution of zero fractions gives ~1e-16. A stale
# inventory gives O(1) error (here factor 1000), so 1e-9 is a safe separation.
TOLERANCE = 1e-9


def residual() -> float:
    import numpy as np
    from PharmaPy.MixedPhases import Slurry
    from PharmaPy.Phases import LiquidPhase, SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    wA, wC = 0.6, 0.4
    inv_mw_av = wA / 100.0 + wC / 150.0               # [mol/g]
    rho_s = 1.0 / (wA / 1230.0 + wC / 1200.0)         # [kg/m^3]

    kv = 0.5
    V = 1.0e-3        # [m^3]
    mu3 = 0.2         # [m^3/m^3]
    moments = np.array([1.0e12, 1.0e6, 1.0e3, mu3])

    liquid = LiquidPhase(path, mass_frac=[0.1, 0.1, 0.1, 0.1, 0.6])
    solid = SolidPhase(path, mass_frac=[wA, 0.0, wC, 0.0, 0.0],
                       moments=moments.copy(), kv=kv)

    slurry = Slurry(vol=V, moments=moments.copy())
    slurry.Phases = (liquid, solid)

    sol = slurry.Solid_1
    liq = slurry.Liquid_1

    vs_exp = V * kv * mu3              # [m^3]
    ms_exp = rho_s * vs_exp            # [kg]
    ns_exp = ms_exp * 1000.0 * inv_mw_av  # [mol]

    res = [
        abs(sol.vol - vs_exp) / vs_exp,
        abs(sol.mass - ms_exp) / ms_exp,
        abs(sol.moles - ns_exp) / ns_exp,
        abs((liq.vol + sol.vol) - V) / V,
    ]
    return float(max(res))

```
</details>


### i156_c3: For a slurry stream with a per-volume number distribution, solid mass flow follows from its volume fraction and density; mole flow follows from mass and molecular weight; phase mass flows close to total slurry mass flow.

**Statement.** For a SlurryStream specified by a per-volume number distribution and a volumetric flow, the solid stream's mass flow must equal rho_s*Q*kv*mu3', its mole flow must equal 1000*mass_flow/Mbar, and liquid plus solid mass flows must close to the slurry mass flow Q*[(1-phi)rho_L + phi rho_s].

$$
\phi = k_v\mu_3',\ \dot m_s = \rho_s Q\phi,\ \dot n_s = \frac{1000\,\dot m_s}{\bar M},\ \dot m_L + \dot m_s = \dot m = Q[(1-\phi)\rho_L + \phi\rho_s]
$$

**Symbols.** Q: slurry volumetric flow [m^3/s]; mu_3' = 1e-18*int f'(x) x^3 dx: third moment of the per-volume number distribution f' [#/m^3/um] [m^3/m^3]; x: size [um]; k_v: shape factor [-]; phi: solid volume fraction [-]; rho_s, rho_L: solid and liquid mixture densities via ideal volume-additive mixing [kg/m^3]; \dot m_s, \dot m_L, \dot m: solid, liquid, slurry mass flows [kg/s]; \dot n_s: solid mole flow [mol/s]; \bar M: solid mixture molecular weight, 1/\bar M = sum_i w_i/M_i [g/mol]; 1000: g per kg

**Assumptions.**
- Slurry-stream distribution is per unit slurry volume, so total solid flow is Q times its moments
- Liquid and solid volumes are additive
- Densities follow ideal volume-additive mixing of pure-component values with no temperature dependence
- Third moment evaluated by trapezoidal quadrature on the given size grid
- Fixed solid composition 0.6 A / 0.4 C; liquid composition 0.1/0.1/0.1/0.1/0.6

**Code under test.** PharmaPy.MixedPhases.SlurryStream.Phases setter; PharmaPy.Streams.SolidStream.updatePhase; PharmaPy.Phases.SolidPhase.getMoments and getDensity (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **fragile**, high confidence. The flow balances and mass-to-moles relation are physically required for the stated stream basis, and the expected values are formed independently from Q, composition, densities, and the input distribution. However, the expected third moment uses trapezoidal quadrature, matching the implementation's convention. Since physics does not fix that numerical convention and the tolerance leaves no allowance for a different correct discretization, the check is fragile.

**Problems noted.**
- The third-moment expectation shares the implementation's trapezoidal quadrature convention; a correct alternate discretization could disagree beyond tolerance.
- The check assumes the distribution is per unit slurry volume, which is essential to multiplying its moments by Q.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1e+04); post: pass (1.46e-15).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes; Felder & Rousseau, Elementary Principles of Chemical Processes

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 156
KIND = "balance_closure"
STATEMENT = ("For a SlurryStream specified by a per-volume number distribution and a volumetric "
             "flow, the solid stream's mass flow must equal rho_s*Q*kv*mu3', its mole flow must "
             "equal 1000*mass_flow/Mbar, and liquid plus solid mass flows must close to the "
             "slurry mass flow Q*[(1-phi)rho_L + phi rho_s].")
EQUATION = r"\phi = k_v\mu_3',\ \dot m_s = \rho_s Q\phi,\ \dot n_s = \frac{1000\,\dot m_s}{\bar M},\ \dot m_L + \dot m_s = \dot m = Q[(1-\phi)\rho_L + \phi\rho_s]"
SYMBOLS = ("Q: slurry volumetric flow [m^3/s]; mu_3' = 1e-18*int f'(x) x^3 dx: third moment of the "
           "per-volume number distribution f' [#/m^3/um] [m^3/m^3]; x: size [um]; k_v: shape factor "
           "[-]; phi: solid volume fraction [-]; rho_s, rho_L: solid and liquid mixture densities via "
           "ideal volume-additive mixing [kg/m^3]; \\dot m_s, \\dot m_L, \\dot m: solid, liquid, slurry "
           "mass flows [kg/s]; \\dot n_s: solid mole flow [mol/s]; \\bar M: solid mixture molecular "
           "weight, 1/\\bar M = sum_i w_i/M_i [g/mol]; 1000: g per kg")
ASSUMPTIONS = [
    "Slurry-stream distribution is per unit slurry volume, so total solid flow is Q times its moments",
    "Liquid and solid volumes are additive",
    "Densities follow ideal volume-additive mixing of pure-component values with no temperature dependence",
    "Third moment evaluated by trapezoidal quadrature on the given size grid",
    "Fixed solid composition 0.6 A / 0.4 C; liquid composition 0.1/0.1/0.1/0.1/0.6",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes; Felder & Rousseau, Elementary Principles of Chemical Processes"
# Algebraic only (no solver feeds these quantities); round-off/eps effects ~1e-15.
# Stale mole flow is off by a factor 1/Q = 1e4, so 1e-9 separates cleanly.
TOLERANCE = 1e-9


def residual() -> float:
    import numpy as np
    from PharmaPy.MixedPhases import SlurryStream
    from PharmaPy.Streams import LiquidStream, SolidStream

    path = "tests/Flowsheet/data/compound_database.json"
    wA, wC = 0.6, 0.4
    inv_mw_av = wA / 100.0 + wC / 150.0                # [mol/g]
    rho_s = 1.0 / (wA / 1230.0 + wC / 1200.0)          # [kg/m^3]
    wl = [0.1, 0.1, 0.1, 0.1, 0.6]
    rho_liq_pure = [1230.0, 864.7, 1200.0, 867.1, 887.6]
    rho_L = 1.0 / sum(w / r for w, r in zip(wl, rho_liq_pure))  # [kg/m^3]

    kv = 0.5
    Q = 1.0e-4  # [m^3/s]
    x = np.linspace(10.0, 500.0, 40)  # [um]
    f = 8.0e6 * np.exp(-0.5 * ((x - 200.0) / 60.0) ** 2)  # [#/m^3/um]

    liquid = LiquidStream(path, vol_flow=1.0e-4, mass_frac=list(wl))
    solid = SolidStream(path, mass_frac=[wA, 0.0, wC, 0.0, 0.0],
                        x_distrib=x.copy(), distrib=f.copy(), kv=kv)

    stream = SlurryStream(vol_flow=Q, x_distrib=x.copy(), distrib=f.copy())
    stream.Phases = (liquid, solid)

    integrand = f * x ** 3
    mu3 = np.sum(0.5 * (integrand[1:] + integrand[:-1]) * np.diff(x)) * 1e-18  # [m^3/m^3]
    phi = kv * mu3

    ms_exp = rho_s * Q * phi                     # [kg/s]
    ns_exp = ms_exp * 1000.0 * inv_mw_av         # [mol/s]
    mtot_exp = Q * ((1.0 - phi) * rho_L + phi * rho_s)  # [kg/s]

    sol = stream.Solid_1
    liq = stream.Liquid_1

    res = [
        abs(sol.mass_flow - ms_exp) / ms_exp,
        abs(sol.mole_flow - ns_exp) / ns_exp,
        abs((liq.mass_flow + sol.mass_flow) - mtot_exp) / mtot_exp,
        abs(stream.mass_flow - mtot_exp) / mtot_exp,
    ]
    return float(max(res))

```
</details>


## #177: High: [Phases] VaporPhase.getEnthalpy per-species branch joins on the wrong axis and returns cross-contaminated values

Category: shape_indexing · touched: `PharmaPy/Phases.py` · pre `71ef40544b` → post `fd85025dd0`


### i177_c1: For an ideal mixture, mixture enthalpy is the sum of each species enthalpy weighted by its fraction on the selected basis.

**Statement.** For an ideal vapor mixture containing both supercritical and subcritical species, the mixture enthalpy returned by VaporPhase.getEnthalpy must equal the fraction-weighted sum of the per-species enthalpies returned by the same method, on both mass and molar bases.

$$
h_{mix}^{(b)}(T) = \sum_{i=1}^{N} z_i^{(b)}\, h_i^{(b)}(T), \quad z^{(\mathrm{mole})}=x,\; z^{(\mathrm{mass})}=w
$$

**Symbols.** h_mix^(b): mixture enthalpy relative to liquid reference at T_ref, J/mol (b=mole) or J/kg (b=mass); h_i^(b): enthalpy of pure species i in the same reference state and basis; x_i: mole fraction [-]; w_i: mass fraction [-], w_i = x_i M_i / sum_j x_j M_j; M_i: molar mass g/mol; T: temperature K; N: number of species

**Assumptions.**
- Ideal mixture: no excess enthalpy, so mixture enthalpy is the fraction-weighted sum of species enthalpies
- Mass-basis species enthalpies are weighted by mass fractions, molar-basis by mole fractions
- Single scalar temperature that differs from every species critical temperature
- Mixture: A, B, C, solv (subcritical at 400-450 K) plus nitrogen (supercritical), nitrogen last in species order

**Code under test.** Calls VaporPhase.getEnthalpy with total_h=True and total_h=False at 400 K and 450 K, then compares the mixture result with the fraction-weighted species results on both bases. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The closure relation is physically valid for the ideal mixture represented by the code. The two total_h modes exercise distinct aggregation paths, so comparing their outputs is a meaningful consistency check rather than a tautology. The chosen temperatures place nitrogen above its critical temperature and the other listed species below theirs.

**Problems noted.**
- On the pre-patch snapshot, the mixed-criticality total_h=False path concatenates species arrays along the default axis; with different numbers of supercritical and subcritical species, that can raise before the check obtains its species enthalpies. This is a meaningful failure for the change under review.
- The relation checks mixture/species closure, not the absolute correctness of the shared species enthalpy values.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (inf); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (ideal-solution property relations)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 177
KIND = "balance_closure"
STATEMENT = ("For an ideal vapor mixture containing both supercritical and subcritical species, the mixture "
             "enthalpy returned by VaporPhase.getEnthalpy must equal the fraction-weighted sum of the "
             "per-species enthalpies returned by the same method, on both mass and molar bases.")
EQUATION = r"h_{mix}^{(b)}(T) = \sum_{i=1}^{N} z_i^{(b)}\, h_i^{(b)}(T), \quad z^{(\mathrm{mole})}=x,\; z^{(\mathrm{mass})}=w"
SYMBOLS = ("h_mix^(b): mixture enthalpy relative to liquid reference at T_ref, J/mol (b=mole) or J/kg (b=mass); "
           "h_i^(b): enthalpy of pure species i in the same reference state and basis; "
           "x_i: mole fraction [-]; w_i: mass fraction [-], w_i = x_i M_i / sum_j x_j M_j; "
           "M_i: molar mass g/mol; T: temperature K; N: number of species")
ASSUMPTIONS = [
    "Ideal mixture: no excess enthalpy, so mixture enthalpy is the fraction-weighted sum of species enthalpies",
    "Mass-basis species enthalpies are weighted by mass fractions, molar-basis by mole fractions",
    "Single scalar temperature that differs from every species critical temperature",
    "Mixture: A, B, C, solv (subcritical at 400-450 K) plus nitrogen (supercritical), nitrogen last in species order",
]
REFERENCE = "Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (ideal-solution property relations)"
# Pure algebraic identity between two evaluations of the same polynomial/Watson
# expressions; only floating-point round-off (~1e-15 relative) separates them.
TOLERANCE = 1e-9


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import VaporPhase

    paths = ["tests/integration/data/pfr_test_pure_comp.json",
             "data/evaporator/props_nitrogen.json"]
    x = np.array([0.2, 0.15, 0.25, 0.1, 0.3])
    try:
        phase = VaporPhase(paths, temp=400.0, moles=1.0, mole_frac=x,
                           check_input=False, verbose=False)
        n = len(phase.mw)
        mw = np.asarray(phase.mw, dtype=float)
        w = x * mw / np.dot(x, mw)

        worst = 0.0
        for temp in (400.0, 450.0):
            for basis, frac in (("mole", x), ("mass", w)):
                h_mix = phase.getEnthalpy(temp=temp, mole_frac=x,
                                          total_h=True, basis=basis)
                h_i = phase.getEnthalpy(temp=temp, mole_frac=x,
                                        total_h=False, basis=basis)
                h_mix = np.asarray(h_mix, dtype=float).ravel()
                h_i = np.asarray(h_i, dtype=float).ravel()
                if h_mix.size != 1 or h_i.size != n:
                    return float("inf")
                if not (np.all(np.isfinite(h_i)) and np.isfinite(h_mix[0])):
                    return float("inf")
                expected = float(np.dot(frac, h_i))
                scale = max(abs(expected), np.max(np.abs(frac * h_i)), 1e-30)
                worst = max(worst, abs(h_mix[0] - expected) / scale)
        return float(worst)
    except Exception:
        return float("inf")

```
</details>


### i177_c2: The model assigns each supercritical species vapor sensible enthalpy and each subcritical species liquid sensible enthalpy plus Watson-correlated latent heat.

**Statement.** The per-species vapor enthalpy relative to a liquid reference at T_ref equals the integral of the vapor heat capacity for a supercritical species, and the integral of the liquid heat capacity plus the Watson-extrapolated latent heat for a subcritical species, with each value assigned to its own species.

$$
h_i(T) = \begin{cases} \int_{T_{ref}}^{T} c_{p,i}^{V}(\tau)\,d\tau, & T > T_{c,i} \\ \int_{T_{ref}}^{T} c_{p,i}^{L}(\tau)\,d\tau + \Delta h_{vap,i}(T_{b,i})\left(\frac{T_{c,i}-T}{T_{c,i}-T_{b,i}}\right)^{0.38}, & T < T_{c,i} \end{cases},\quad h_i^{mass} = \frac{1000\,h_i}{M_i}
$$

**Symbols.** h_i: molar enthalpy of species i, J/mol; h_i^mass: specific enthalpy, J/kg; T: temperature, K; T_ref = 298.15 K: reference temperature (liquid reference state); c_p,i^V, c_p,i^L: vapor/liquid molar heat capacity polynomials sum_k a_k tau^k, J/mol/K; T_c,i: critical temperature, K; Delta h_vap,i(T_b,i): tabulated latent heat at tref_hvap T_b,i, J/mol; 0.38: Watson exponent; M_i: molar mass, g/mol

**Assumptions.**
- Reference state for every species is liquid at T_ref = 298.15 K (PharmaPy VaporPhase convention)
- Supercritical species cannot condense: zero latent heat, vapor sensible heat only (model convention)
- Subcritical species: liquid sensible heat from T_ref to T plus latent heat at T (Watson correlation, exponent 0.38)
- Heat capacities are polynomials in T, coefficients as tabulated in the JSON databases (J/mol/K)
- Mixture: A, B, C, solv (subcritical) plus nitrogen (supercritical), nitrogen last in species order, so a misordered result is detected

**Code under test.** Reads heat-capacity and latent-heat properties directly from the JSON databases, integrates the heat-capacity polynomials with scipy.quad, applies the Watson correlation independently, and compares both individual and mixture VaporPhase.getEnthalpy results on mass and molar bases. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The stated equations match the model's phase-dependent sensible-heat and latent-heat calculations. The reference values are derived from raw property data rather than from getEnthalpy, and adaptive integration approximates the polynomial integral without imposing the implementation's summation convention. The test temperatures keep the criticality classification unambiguous.

**Problems noted.**
- On the pre-patch snapshot, the mixed-criticality total_h=False path may fail while assembling individual species enthalpies; that is directly relevant to the proposed change.
- The candidate compares mixture enthalpy against the ideal fraction-weighted sum, so that part also assumes the model's ideal-mixture aggregation.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (inf); post: pass (5.51e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Watson, K. M., Ind. Eng. Chem. 35 (1943) 398 (latent-heat correlation); Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 177
KIND = "balance_closure"
STATEMENT = ("The per-species vapor enthalpy relative to a liquid reference at T_ref equals the integral of the "
             "vapor heat capacity for a supercritical species, and the integral of the liquid heat capacity plus "
             "the Watson-extrapolated latent heat for a subcritical species, with each value assigned to its own species.")
EQUATION = r"h_i(T) = \begin{cases} \int_{T_{ref}}^{T} c_{p,i}^{V}(\tau)\,d\tau, & T > T_{c,i} \\ \int_{T_{ref}}^{T} c_{p,i}^{L}(\tau)\,d\tau + \Delta h_{vap,i}(T_{b,i})\left(\frac{T_{c,i}-T}{T_{c,i}-T_{b,i}}\right)^{0.38}, & T < T_{c,i} \end{cases},\quad h_i^{mass} = \frac{1000\,h_i}{M_i}"
SYMBOLS = ("h_i: molar enthalpy of species i, J/mol; h_i^mass: specific enthalpy, J/kg; T: temperature, K; "
           "T_ref = 298.15 K: reference temperature (liquid reference state); "
           "c_p,i^V, c_p,i^L: vapor/liquid molar heat capacity polynomials sum_k a_k tau^k, J/mol/K; "
           "T_c,i: critical temperature, K; Delta h_vap,i(T_b,i): tabulated latent heat at tref_hvap T_b,i, J/mol; "
           "0.38: Watson exponent; M_i: molar mass, g/mol")
ASSUMPTIONS = [
    "Reference state for every species is liquid at T_ref = 298.15 K (PharmaPy VaporPhase convention)",
    "Supercritical species cannot condense: zero latent heat, vapor sensible heat only (model convention)",
    "Subcritical species: liquid sensible heat from T_ref to T plus latent heat at T (Watson correlation, exponent 0.38)",
    "Heat capacities are polynomials in T, coefficients as tabulated in the JSON databases (J/mol/K)",
    "Mixture: A, B, C, solv (subcritical) plus nitrogen (supercritical), nitrogen last in species order, so a misordered result is detected",
]
REFERENCE = "Watson, K. M., Ind. Eng. Chem. 35 (1943) 398 (latent-heat correlation); Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids"
# Reference values come from adaptive scipy quad integration of smooth polynomials
# (relative error ~1e-13); 1e-8 separates that from any real error.
TOLERANCE = 1e-8


def residual() -> float:
    import json
    import numpy as np
    from scipy.integrate import quad
    from PharmaPy.Phases import VaporPhase

    paths = ["tests/integration/data/pfr_test_pure_comp.json",
             "data/evaporator/props_nitrogen.json"]

    # Independent reference data, read directly from the JSON files.
    raw = {}
    for p in paths:
        with open(p) as f:
            raw.update(json.load(f))
    names = list(raw.keys())

    def val(d, key):
        v = d.get(key)
        if isinstance(v, dict):
            return v["value"]
        return v

    def tref_hvap(d):
        v = d.get("delta_hvap")
        if isinstance(v, dict) and "temp_ref" in v:
            return float(v["temp_ref"])
        return float(d["tref_hvap"])

    def poly_integral(coefs, t0, t1):
        coefs = [float(c) for c in (coefs or [])]
        f = lambda t: sum(c * t**k for k, c in enumerate(coefs))
        return quad(f, t0, t1, epsabs=0.0, epsrel=1e-13, limit=200)[0]

    t_ref = 298.15
    x = np.array([0.2, 0.15, 0.25, 0.1, 0.3])
    try:
        phase = VaporPhase(paths, temp=400.0, moles=1.0, mole_frac=x,
                           check_input=False, verbose=False)
        if list(phase.name_species) != names:
            return float("inf")
        n = len(names)
        worst = 0.0
        for temp in (400.0, 450.0):
            h_mole_ref = np.zeros(n)
            mw = np.zeros(n)
            for i, nm in enumerate(names):
                d = raw[nm]
                mw[i] = float(d["mw"])
                tc = float(d["t_crit"])
                if temp > tc:
                    h_mole_ref[i] = poly_integral(d.get("cp_vapor"), t_ref, temp)
                else:
                    tb = tref_hvap(d)
                    dh = float(val(d, "delta_hvap"))
                    h_mole_ref[i] = (poly_integral(d.get("cp_liq"), t_ref, temp)
                                     + dh * ((tc - temp) / (tc - tb))**0.38)
            h_mass_ref = h_mole_ref * 1000.0 / mw
            w = x * mw / np.dot(x, mw)

            for basis, ref, frac in (("mole", h_mole_ref, x),
                                     ("mass", h_mass_ref, w)):
                h_i = np.asarray(phase.getEnthalpy(temp=temp, mole_frac=x,
                                                   total_h=False, basis=basis),
                                 dtype=float).ravel()
                if h_i.size != n or not np.all(np.isfinite(h_i)):
                    return float("inf")
                scale = np.maximum(np.abs(ref), 1e-30)
                worst = max(worst, float(np.max(np.abs(h_i - ref) / scale)))

                h_mix = np.asarray(phase.getEnthalpy(temp=temp, mole_frac=x,
                                                     total_h=True, basis=basis),
                                   dtype=float).ravel()
                if h_mix.size != 1 or not np.isfinite(h_mix[0]):
                    return float("inf")
                mix_ref = float(np.dot(frac, ref))
                worst = max(worst, abs(h_mix[0] - mix_ref) / max(abs(mix_ref), 1e-30))
        return float(worst)
    except Exception:
        return float("inf")

```
</details>


### i177_c3: Molar and mass specific enthalpies describe the same state and differ by molecular weight; mixture values use the mixture mean molecular weight.

**Statement.** Mass-basis and molar-basis vapor enthalpies must describe the same physical state: each species' specific enthalpy equals its molar enthalpy divided by its molar mass, and the mixture specific enthalpy equals the mixture molar enthalpy divided by the mean molar mass.

$$
h_i^{mass} = \frac{1000\,h_i^{mole}}{M_i}\ \ \forall i, \qquad h_{mix}^{mass} = \frac{1000\,h_{mix}^{mole}}{\bar M},\quad \bar M = \sum_i x_i M_i
$$

**Symbols.** h_i^mass: specific enthalpy of species i, J/kg; h_i^mole: molar enthalpy of species i, J/mol; h_mix^mass, h_mix^mole: mixture enthalpies, J/kg and J/mol; M_i: molar mass, g/mol; M_bar: mean molar mass, g/mol; x_i: mole fraction [-]; 1000: g/kg conversion

**Assumptions.**
- Enthalpy is a state property: changing the basis only rescales it by molar mass
- Ideal mixture with mass fractions w_i = x_i M_i / M_bar
- Single scalar temperature that differs from every species critical temperature
- Mixture: A, B, C, solv (subcritical) plus nitrogen (supercritical) at 400 K and 450 K

**Code under test.** Calls VaporPhase.getEnthalpy for individual species and mixtures on both mass and molar bases at 400 K and 450 K, then checks the molecular-weight conversions. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The component conversion follows directly from units. For the mixture, the mass-weighted specific enthalpy equals the mole-weighted molar enthalpy divided by the mole-fraction-weighted mean molecular weight. Comparing the same function under two basis inputs is a meaningful metamorphic check because a basis-conversion error can break the relation.

**Problems noted.**
- On the pre-patch snapshot, the mixed-criticality total_h=False path may fail while assembling individual species enthalpies; that is directly relevant to the proposed change.
- Because both sides are produced by getEnthalpy, a shared error that affects both bases consistently could escape this conversion check.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (inf); post: pass (1.68e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Felder & Rousseau, Elementary Principles of Chemical Processes (specific vs. molar property conversion)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 177
KIND = "dimensional"
STATEMENT = ("Mass-basis and molar-basis vapor enthalpies must describe the same physical state: each species' "
             "specific enthalpy equals its molar enthalpy divided by its molar mass, and the mixture specific "
             "enthalpy equals the mixture molar enthalpy divided by the mean molar mass.")
EQUATION = r"h_i^{mass} = \frac{1000\,h_i^{mole}}{M_i}\ \ \forall i, \qquad h_{mix}^{mass} = \frac{1000\,h_{mix}^{mole}}{\bar M},\quad \bar M = \sum_i x_i M_i"
SYMBOLS = ("h_i^mass: specific enthalpy of species i, J/kg; h_i^mole: molar enthalpy of species i, J/mol; "
           "h_mix^mass, h_mix^mole: mixture enthalpies, J/kg and J/mol; M_i: molar mass, g/mol; "
           "M_bar: mean molar mass, g/mol; x_i: mole fraction [-]; 1000: g/kg conversion")
ASSUMPTIONS = [
    "Enthalpy is a state property: changing the basis only rescales it by molar mass",
    "Ideal mixture with mass fractions w_i = x_i M_i / M_bar",
    "Single scalar temperature that differs from every species critical temperature",
    "Mixture: A, B, C, solv (subcritical) plus nitrogen (supercritical) at 400 K and 450 K",
]
REFERENCE = "Felder & Rousseau, Elementary Principles of Chemical Processes (specific vs. molar property conversion)"
# Exact unit-conversion identity; only floating-point round-off differs.
TOLERANCE = 1e-9


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import VaporPhase

    paths = ["tests/integration/data/pfr_test_pure_comp.json",
             "data/evaporator/props_nitrogen.json"]
    x = np.array([0.2, 0.15, 0.25, 0.1, 0.3])
    try:
        phase = VaporPhase(paths, temp=400.0, moles=1.0, mole_frac=x,
                           check_input=False, verbose=False)
        mw = np.asarray(phase.mw, dtype=float)
        n = len(mw)
        mw_bar = float(np.dot(x, mw))
        worst = 0.0
        for temp in (400.0, 450.0):
            hi_mole = np.asarray(phase.getEnthalpy(temp=temp, mole_frac=x,
                                                   total_h=False, basis="mole"),
                                 dtype=float).ravel()
            hi_mass = np.asarray(phase.getEnthalpy(temp=temp, mole_frac=x,
                                                   total_h=False, basis="mass"),
                                 dtype=float).ravel()
            if hi_mole.size != n or hi_mass.size != n:
                return float("inf")
            if not (np.all(np.isfinite(hi_mole)) and np.all(np.isfinite(hi_mass))):
                return float("inf")
            expected = hi_mole * 1000.0 / mw
            worst = max(worst, float(np.max(np.abs(hi_mass - expected)
                                            / np.maximum(np.abs(expected), 1e-30))))

            hm_mole = np.asarray(phase.getEnthalpy(temp=temp, mole_frac=x,
                                                   total_h=True, basis="mole"),
                                 dtype=float).ravel()
            hm_mass = np.asarray(phase.getEnthalpy(temp=temp, mole_frac=x,
                                                   total_h=True, basis="mass"),
                                 dtype=float).ravel()
            if hm_mole.size != 1 or hm_mass.size != 1:
                return float("inf")
            exp_mix = hm_mole[0] * 1000.0 / mw_bar
            worst = max(worst, abs(hm_mass[0] - exp_mix) / max(abs(exp_mix), 1e-30))
        return float(worst)
    except Exception:
        return float("inf")

```
</details>


## #269: [Phases] Remove shape-factor dependence from number-to-volume distribution fractions

Category: basis · touched: `PharmaPy/Phases.py` · pre `4c3c888195` → post `79967e86b2`


### i269_c1: For a nonnegative, nonempty number population, normalized node volume contributions are nonnegative, at most one, and sum to one.

**Statement.** Volume fractions obtained from a number density for a complete particle population are each in [0, 1] and add up to exactly one, for any grid and any shape factor kv.

$$
\sum_{i=1}^{N} \phi_i = 1,\qquad 0 \le \phi_i \le 1 \quad \text{for } n_i \ge 0
$$

**Symbols.** phi_i: volume fraction [-] returned for size node i; n_i: number density [#/um] at node i; N: number of size nodes [-]

**Assumptions.**
- The number density given describes the whole solid population (no particles outside the grid)
- Number densities are nonnegative, so every node holds a nonnegative share of the volume
- Particle volume is kv*L^3 with one constant shape factor kv > 0
- Each row of a 2-D input is a separate population and is normalized on its own

**Code under test.** SolidPhase.convert_distribution(num_distr=...) (exercises the change: yes)

**Kind** bounds; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The candidate checks the defining normalization and bounds of the returned volume fractions. These properties follow directly from normalizing nonnegative node volume contributions and do not depend on a particular quadrature convention or shape-factor value.

**Problems noted.**
- The statement says 'for any grid,' but the check uses only one uniform and one geometric grid.
- It tests only strictly positive populations, not the zero-population case described in the proposed method documentation.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.859); post: pass (1.11e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (volume-weighted distributions)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 1
ISSUE = 269
KIND = "bounds"
STATEMENT = ("Volume fractions obtained from a number density for a complete particle population "
             "are each in [0, 1] and add up to exactly one, for any grid and any shape factor kv.")
EQUATION = r"\sum_{i=1}^{N} \phi_i = 1,\qquad 0 \le \phi_i \le 1 \quad \text{for } n_i \ge 0"
SYMBOLS = ("phi_i: volume fraction [-] returned for size node i; n_i: number density [#/um] at node i; "
           "N: number of size nodes [-]")
ASSUMPTIONS = [
    "The number density given describes the whole solid population (no particles outside the grid)",
    "Number densities are nonnegative, so every node holds a nonnegative share of the volume",
    "Particle volume is kv*L^3 with one constant shape factor kv > 0",
    "Each row of a 2-D input is a separate population and is normalized on its own",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (volume-weighted distributions)"
# Algebraic normalization with no solver involved. Roundoff on sums of ~15 terms is ~1e-15.
# Legacy errors (endpoint half-weights, geometric dx, kv in the numerator only) are O(1e-2..1).
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    mass_frac = [0, 0, 1, 0, 0]
    worst = 0.0
    grids = [np.geomspace(5.0, 500.0, 15), np.linspace(10.0, 300.0, 12)]
    for x in grids:
        for kv in (1.0, 0.5):
            n = 1e6 * np.exp(-((np.log(x) - np.log(80.0)) / 0.8) ** 2) + 1e3  # [#/um]
            phase = SolidPhase(path, mass_frac=mass_frac, x_distrib=x,
                               distrib=n, mass=0, kv=kv)
            # two rows: different populations (second one is a different shape)
            n2 = np.vstack([n, 1e4 * (x / x.max()) + 5.0])
            phi = np.asarray(phase.convert_distribution(num_distr=n2), dtype=float)
            if phi.shape != n2.shape or not np.all(np.isfinite(phi)):
                return float("inf")
            sums = phi.sum(axis=-1)
            worst = max(worst, float(np.max(np.abs(sums - 1.0))))
            worst = max(worst, float(np.max(np.clip(-phi, 0, None))))
            worst = max(worst, float(np.max(np.clip(phi - 1.0, 0, None))))
    return worst

```
</details>


### i269_c2: For a uniform solid density, the mass represented by the number distribution is density times the volume-weighted third moment.

**Statement.** When a SolidPhase is built from a specified solid mass and volume-fraction weights, the number distribution it creates must hold exactly that mass: rho_s * kv * mu_3 = M.

$$
\rho_s\, k_v \int_{L_1}^{L_N} n(L)\, L^3\, dL = M
$$

**Symbols.** rho_s: solid mixture density [kg/m^3]; k_v: volumetric shape factor [-]; n(L): number density produced by the constructor [#/m]; L: particle size [m]; M: solid mass specified to the constructor [kg]; the integral is the third moment mu_3 [m^3], evaluated with the composite trapezoidal rule on the size nodes (the model's moment definition)

**Assumptions.**
- One uniform solid density applies to every size node
- Particle volume is kv*L^3 with a constant kv
- The population lies entirely on the size grid, and its moments are defined by trapezoidal quadrature over the nodes
- distrib_type='vol_perc', so the given weights are volume fractions, which the constructor normalizes

**Code under test.** SolidPhase.__init__ → getDistribution → convert_distribution(vol_distr=...) → getMoments (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **fragile**, high confidence. The mass closure is physically valid under the stated uniform-density and particle-volume assumptions. The test computes the third moment with composite trapezoidal quadrature, which matches the code's moment convention and the proposed conversion's node weights. Physics does not require that particular discrete quadrature, so a correct implementation using a different consistent convention could fail this exact comparison.

**Problems noted.**
- The check would reject a correct implementation that used a different consistent quadrature convention or grid weighting.
- The test covers only two grids, two shape factors, and one positive mass.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.0264); post: pass (1.5e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (moment definitions, solids mass = rho*kv*mu3)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 2
ISSUE = 269
KIND = "balance_closure"
STATEMENT = ("When a SolidPhase is built from a specified solid mass and volume-fraction weights, "
             "the number distribution it creates must hold exactly that mass: rho_s * kv * mu_3 = M.")
EQUATION = r"\rho_s\, k_v \int_{L_1}^{L_N} n(L)\, L^3\, dL = M"
SYMBOLS = ("rho_s: solid mixture density [kg/m^3]; k_v: volumetric shape factor [-]; "
           "n(L): number density produced by the constructor [#/m]; L: particle size [m]; "
           "M: solid mass specified to the constructor [kg]; the integral is the third moment mu_3 [m^3], "
           "evaluated with the composite trapezoidal rule on the size nodes (the model's moment definition)")
ASSUMPTIONS = [
    "One uniform solid density applies to every size node",
    "Particle volume is kv*L^3 with a constant kv",
    "The population lies entirely on the size grid, and its moments are defined by trapezoidal quadrature over the nodes",
    "distrib_type='vol_perc', so the given weights are volume fractions, which the constructor normalizes",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (moment definitions, solids mass = rho*kv*mu3)"
# Pure algebra plus quadrature, no solver. Roundoff is ~1e-14; the legacy dx/trapezoid mismatch gives O(1e-2) or more.
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    def trap(x, y):
        return float(np.sum(np.diff(x) * (y[1:] + y[:-1]) / 2.0))

    path = "tests/Flowsheet/data/compound_database.json"
    mass_frac = [0, 0, 1, 0, 0]
    mass = 0.37  # [kg]
    worst = 0.0
    grids = [np.geomspace(5.0, 500.0, 15), np.linspace(10.0, 300.0, 12)]
    for x in grids:
        for kv in (1.0, 0.5):
            w = np.exp(-((x - 0.4 * x.max()) / (0.3 * x.max())) ** 2) + 0.05  # unnormalized
            phase = SolidPhase(path, mass_frac=mass_frac, x_distrib=x,
                               distrib=w, mass=mass, kv=kv)
            rho = float(np.squeeze(phase.getDensity()))  # [kg/m^3]
            n_per_um = np.asarray(phase.distrib, dtype=float)  # [#/um]
            x_m = x * 1e-6
            n_per_m = n_per_um * 1e6
            mu3 = trap(x_m, n_per_m * x_m ** 3)  # [m^3]
            mass_back = rho * kv * mu3
            worst = max(worst, abs(mass_back - mass) / mass)
    return worst

```
</details>


### i269_c3: For a fixed size grid and consistent conversion rules, converting discrete volume fractions to number density and back recovers those fractions; number density scales linearly with inventory mass, while normalized volume fractions are invariant to scaling the number density.

**Statement.** Converting volume fractions to a number density for mass M and back must return the original normalized volume fractions; the number density must scale linearly with M; and the fractions must not change when the population is scaled.

$$
\Phi\big(\mathcal{N}_M(\phi)\big) = \phi,\qquad \mathcal{N}_{\lambda M}(\phi) = \lambda\,\mathcal{N}_M(\phi),\qquad \Phi(\lambda n) = \Phi(n)
$$

**Symbols.** phi: normalized nodal volume fractions [-] (sum 1); N_M: volume-to-number conversion at solid mass M [kg] giving n [#/um]; Phi: number-to-volume-fraction conversion [-]; lambda: positive scale factor [-]

**Assumptions.**
- Both conversion directions use the same particle volume kv*L^3 and the same nodal size weights, so they are exact inverses
- Uniform solid density, so mass and volume are proportional
- Volume fractions are invariant to the inventory basis (intensive), while number density is extensive in M
- Size grid has strictly positive sizes, so every node has a finite particle volume

**Code under test.** SolidPhase.convert_distribution(vol_distr=...) and SolidPhase.convert_distribution(num_distr=...) (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. These are meaningful metamorphic relations: scaling mass must scale the extensive number density, and a conversion followed by its inverse must recover the supplied discrete fractions. The expected fractions are the original inputs, so the check does not depend on choosing one particular quadrature convention. It can catch inconsistencies between the two conversion branches.

**Problems noted.**
- Only two grids, two shape factors, one mass, and one scaling factor are exercised.
- A common error in the node weights used by both directions could preserve the round trip, so the check does not independently validate the physical accuracy of the chosen quadrature.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.501); post: pass (1.45e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (number/volume distribution relations)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-patch model=opus
# candidate: 3
ISSUE = 269
KIND = "metamorphic"
STATEMENT = ("Converting volume fractions to a number density for mass M and back must return the original "
             "normalized volume fractions; the number density must scale linearly with M; and the "
             "fractions must not change when the population is scaled.")
EQUATION = r"\Phi\big(\mathcal{N}_M(\phi)\big) = \phi,\qquad \mathcal{N}_{\lambda M}(\phi) = \lambda\,\mathcal{N}_M(\phi),\qquad \Phi(\lambda n) = \Phi(n)"
SYMBOLS = ("phi: normalized nodal volume fractions [-] (sum 1); N_M: volume-to-number conversion at solid mass M [kg] "
           "giving n [#/um]; Phi: number-to-volume-fraction conversion [-]; lambda: positive scale factor [-]")
ASSUMPTIONS = [
    "Both conversion directions use the same particle volume kv*L^3 and the same nodal size weights, so they are exact inverses",
    "Uniform solid density, so mass and volume are proportional",
    "Volume fractions are invariant to the inventory basis (intensive), while number density is extensive in M",
    "Size grid has strictly positive sizes, so every node has a finite particle volume",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (number/volume distribution relations)"
# Algebraic only. Roundoff is ~1e-14; inconsistent weights or kv in the two directions give O(1e-2) or more.
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    mass_frac = [0, 0, 1, 0, 0]
    mass = 0.25  # [kg]
    lam = 3.0
    worst = 0.0
    grids = [np.geomspace(5.0, 500.0, 15), np.linspace(10.0, 300.0, 12)]
    for x in grids:
        for kv in (1.0, 0.5):
            w = np.exp(-((x - 0.5 * x.max()) / (0.25 * x.max())) ** 2) + 0.02
            phi = w / w.sum()
            phase = SolidPhase(path, mass_frac=mass_frac, x_distrib=x,
                               distrib=w, mass=mass, kv=kv)
            n1 = np.asarray(phase.convert_distribution(vol_distr=phi, mass=mass), dtype=float)
            n2 = np.asarray(phase.convert_distribution(vol_distr=phi, mass=lam * mass), dtype=float)
            # linear scaling in mass
            worst = max(worst, float(np.max(np.abs(n2 - lam * n1)) / max(np.max(np.abs(lam * n1)), 1e-300)))
            # round trip, two rows: n1 and lam*n1 must both give phi back
            back = np.asarray(phase.convert_distribution(num_distr=np.vstack([n1, lam * n1])), dtype=float)
            if back.shape != (2, x.size) or not np.all(np.isfinite(back)):
                return float("inf")
            worst = max(worst, float(np.max(np.abs(back - phi[None, :]))) / float(np.max(phi)))
    return worst

```
</details>
