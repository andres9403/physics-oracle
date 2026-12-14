# Invariant catalog: run `full-issue`

Generator: claude-haiku-5-5, claude-opus-5-5 (with issue text). Execution outcome is pre-fix → post-fix; neither the reviewer nor the human gate saw it. References are suggestions and must be verified before citing.

| Candidate | Law | Reviewer | Execution | Human gate |
|---|---|---|---|---|
| i18_c1.py | For the same mixture state, the mass-specific and molar mixture enthalpies are related by the mixture mean molar mass. | correct | detects | — |
| i18_c2.py | Under the stated ideal-mixture model, vapor enthalpy is the mass-fraction-weighted sum of species mass-specific enthalpies or, equivalently, the mole-fraction-weighted sum of species molar enthalpies. The species values use the simulator's liquid sensible-heat reference path and Watson latent-heat correlation. | correct | detects | — |
| i18_c3.py | For ideal vapor mixing at a common temperature and pressure, total enthalpy is additive; therefore the mixture mass-specific enthalpy is linear in mass fractions. | correct | detects | — |
| i20_c1.py | The liquid saturation decreases at the rate of evaporated liquid volume per pore volume; convert each molar evaporation rate to mass rate with its molecular weight before dividing by liquid density and porosity. | correct | detects | — |
| i20_c2.py | For constant liquid density, the liquid mass of volatile species i per cake volume is epsilon rho_L S w_i; its time derivative equals minus the evaporated mass rate M_i N_i. | correct | detects | — |
| i20_c3.py | When all molecular weights are multiplied by a common factor while mass fractions, density, porosity, transfer coefficient, vapor pressures, and temperatures remain fixed, mole fractions and molar evaporation rates remain unchanged; evaporated mass rate and saturation rate therefore scale by that factor. | correct | detects | — |
| i21_c1.py | At zero species mass fraction with convection off, the gas mass-fraction source ratio for two volatile species equals the ratio of their mass evaporation rates. Common node factors cancel. | correct | false alarm | — |
| i21_c2.py | For a gas species in the pores, conservation requires the time derivative of its mass inventory per bed volume to equal its interphase mass source when convection is absent. The candidate's inventory derivative omits the changing gas-density term for this model. | wrong | false alarm | — |
| i21_c3.py | With all other physical conditions, including gas density, held fixed, mass-based balances depend on the evaporation source through N_i M_i. The candidate changes molecular weights while assuming density is unchanged, but that relation is not physically required for this model's evolving gas state. | wrong | false alarm | — |
| i22_c1.py | Reaction heat must use an extent rate on the same stoichiometric basis as the heat of reaction. A unique species balance gives that extent rate when divided by its as-written stoichiometric coefficient. | correct | detects | — |
| i22_c2.py | Rescaling every stoichiometric coefficient by a positive factor and scaling the reaction enthalpy by the same factor preserves the chemistry and the heat released per mole of reactant A consumed. | correct | detects | — |
| i22_c3.py | For an adiabatic, constant-volume liquid batch with additive ideal-mixture heat capacity, the sensible heat capacity times the temperature rate equals the negative reaction enthalpy source computed from as-written extent rates. Kirchhoff's law gives the temperature-dependent reaction enthalpy. | correct | detects | — |
| i24_c1.py | If heat transfer into the condensed phase equals the latent-heat removal rate, with no other condensed-phase heat source or sink, its temperature is stationary. | correct | detects | — |
| i24_c2.py | With no heat transfer or heat loss, the condensed-phase sensible-energy change balances the latent heat carried away by evaporation, counted once. | correct | detects | — |
| i24_c3.py | The condensed-phase sensible-energy change balances latent heat associated with the loss of volatile liquid from the condensed phase. | vacuous | detects | — |
| i25_c1.py | For adiabatic mixing with conserved phase masses and constant phase heat capacities, total inlet sensible enthalpy equals outlet sensible enthalpy when each phase enthalpy is weighted by its mass. | correct | broken | — |
| i25_c2.py | If both phases have the same constant specific heat, the adiabatic outlet temperature is the total slurry mass-weighted mean of the inlet temperatures. | correct | broken | — |
| i25_c3.py | For adiabatic mixing with conserved phase masses and constant phase heat capacities, the sum of inlet phase enthalpy flows equals the outlet phase enthalpy at the returned temperature. | correct | broken | — |
| i29_c1.py | For each species, the rate of change of solute inventory in the cake equals the negative net boundary solute flux. | fragile | detects | — |
| i29_c2.py | The initial solute inventory equals the remaining cake inventory plus cumulative solute discharged through the outlet, when there is no solute inflow. | fragile | detects | — |
| i29_c3.py | Uniform liquid composition remains uniform under advection when there is no composition-changing source or inflow. | vacuous | vacuous | — |
| i30_c1.py | Each phase’s mole-fraction vector sums to one, regardless of whether the model enforces that constraint. | correct | detects | — |
| i30_c2.py | In every stage, each phase’s complete mole-fraction vector sums to one and each mole fraction lies between zero and one. | correct | broken | — |
| i30_c3.py | Each physical phase composition sums to one, including when the stage efficiency is below one. | correct | broken | — |
| i46_c1.py | For a closed liquid with constant density, if all liquid species are included and their concentrations sum to the liquid density, crystallization changes their individual concentrations but leaves their sum unchanged. | correct | detects | — |
| i46_c2.py | A closed liquid phase loses target-species mass to crystallization while its volume contracts according to liquid density; differentiating concentration as mass divided by liquid volume gives the stated species-wise derivative. | correct | detects | — |
| i46_c3.py | At fixed crystallization mass rate, liquid composition, liquid fraction, and flows, the liquid-phase concentration derivatives do not depend directly on crystal density. | correct | detects | — |
| i47_c1.py | For a closed, well-mixed batch crystallizer with fixed liquid density and only pure solute A crystallizing, species inventories change only through crystallization, while liquid volume shrinks by the crystal mass rate divided by liquid density. The composition state remains a mass concentration for either kinetics basis. | fragile | vacuous | — |
| i47_c2.py | For a well-mixed, constant-volume MSMPR with the stated inlet and withdrawal convention, liquid concentration derivatives satisfy the CSTR species balance with a crystallization sink/source term. The kinetics basis selects the input composition scale and does not change the concentration-state derivative basis. | correct | detects | — |
| i47_c3.py | For a well-mixed semibatch vessel with liquid feed and no outflow, each liquid species inventory changes by feed minus crystallization. With constant tank liquid density, liquid volume changes by incoming liquid mass divided by that density, minus the volume displaced by crystallization. | correct | vacuous | — |
| i50_c1.py | For a mixture with mass fractions w_i, molar masses M_i in g/mol, and total mass m in kg, total amount is the sum of each component’s mass in grams divided by its molar mass. | correct | detects | — |
| i50_c2.py | When mass is inferred from the third size-distribution moment, the total moles equal the inferred mass converted to grams and divided by each species’ molar mass, weighted by mass fraction. | correct | detects | — |
| i50_c3.py | For a distribution-based SolidStream, mole flow should be obtained from its mass flow by converting kg to g and applying the species mass fractions and molar masses. Distribution-derived mass uses the third moment with consistent length units. | wrong | false alarm | — |
| i51_c1.py | After a distribution update, crystal volume is the shape factor times the third number-distribution moment, and mass is density times volume. | fragile | detects | — |
| i51_c2.py | At fixed crystal size distribution and density, crystal volume and mass scale linearly with the volumetric shape factor. | correct | detects | — |
| i51_c3.py | Converting a specified solid mass to a volume-fraction distribution and back to a number distribution must preserve the mass and give the corresponding solid volume. | correct | detects | — |
| i52_c1.py | For an additive two-phase slurry, liquid volume is total volume minus physical crystal volume. | correct | detects | — |
| i52_c2.py | The mass of cake solids equals true solid density times the solids volume in the cake bed. | correct | detects | — |
| i52_c3.py | At fixed crystal mass, density, and volume-based size distribution, changing the shape factor used to convert that distribution to number density does not change physical solid volume or bulk cake volume, provided cake porosity is unchanged. | correct | detects | — |
| i58_c1.py | For an ideal liquid mixture with additive component volumes, each species molar concentration is its mole fraction times the mixture molar density. The database density model uses constant pure-component liquid densities and the same mixing rule. | correct | detects | — |
| i58_c2.py | For a homogeneous stream, species molar flow equals species molar concentration times volumetric flow. Converting cubic metres to litres gives the stated numerical relation. | correct | detects | — |
| i58_c3.py | Under ideal liquid volume additivity, species mass concentrations are mass fractions times mixture mass density, so their sum is the mixture density. | correct | detects | — |
| i59_c1.py | At the modified-Raoult bubble point, the vapor mole fractions sum to one, so the dynamic column's bubble-point residual vanishes. | correct | detects | — |
| i59_c2.py | At a bubble point under modified Raoult's law, the equilibrium vapor composition sums to one and each component fraction is nonnegative. | correct | detects | — |
| i59_c3.py | At a specified feed composition and bubble-point temperature, components with larger equilibrium K-values have greater volatility and must precede components with smaller K-values in the volatility ordering. | correct | detects | — |
| i68_c1.py | Slurry enthalpy per unit slurry volume is the phase-volume-fraction-weighted sum of each phase’s density times its specific enthalpy. Evaluating heat capacity must not alter the fractions later used to evaluate enthalpy. | correct | detects | — |
| i68_c2.py | For a well-mixed, adiabatic, constant-volume tank with equal feed and outlet flows and matching feed and tank composition, the liquid energy balance gives the stated temperature derivative. The MSMPR RHS should contain one temperature equation and no jacket-state equation when adiabatic. | correct | detects | — |
| i68_c3.py | For a semibatch tank with no outlet, constant density, no solids, and feed composition matching the tank, the instantaneous energy balance gives the stated temperature derivative. If jacket and coolant inlet temperatures equal the tank temperature, the jacket derivative is zero at that instant. | wrong | detects | — |
| i72_c1.py | For a binary constant-relative-volatility column under constant molar overflow, the minimum-reflux pinch is the intersection of the feed q-line and equilibrium curve; the rectifying operating line through that pinch and the distillate determines R_min. | correct | detects | — |
| i72_c2.py | Reflux at or above R_min is physically feasible with respect to the minimum-reflux bound. The exact fallback R_used = 1.5 R_min is a design heuristic, not a physical law. | wrong | detects | — |
| i72_c3.py | For constant-relative-volatility distillation under constant molar overflow, the selected Underwood root satisfies the feed equation with right-hand side 1-q, and the minimum reflux follows from the distillate equation. | correct | detects | — |
| i74_c1.py | For a narrow, number-based crystal-size distribution, the entry-pressure correlation is evaluated in SI units and averaged over particle number. | wrong | detects | — |
| i74_c2.py | The irreducible saturation is given by Wakeman’s empirical correlation using a dimensionless capillary number calculated from particle diameter in metres. | correct | detects | — |
| i74_c3.py | Drying’s irreducible saturation follows Wakeman’s capillary-number correlation using the pressure drop across the cake after subtracting the filter-medium share. | correct | detects | — |
| i80_c1.py | For an adiabatic stage with equal inlet and outlet compositions, constant phase flows, and both outlets at the same temperature, the zero-accumulation temperature satisfies the enthalpy-flow balance using each inlet’s own temperature. This holds whichever physical stream is assigned the light phase. | correct | detects | — |
| i80_c2.py | Relabeling the same two physical inlet streams while updating the light/heavy role assignments must leave the stage energy residuals and algebraic temperature residuals unchanged. Feed/solvent names do not enter the physical balance. | correct | detects | — |
| i80_c3.py | Summing the stage enthalpy-flow balances across the cascade cancels interstage flows. The total energy accumulation is the inlet enthalpy flow at each physical inlet temperature minus the outlet enthalpy flows at their respective end-stage temperatures. | correct | detects | — |
| i81_c1.py | For fixed porosity and gas density, the rate of change of species-i gas mass per bed volume equals its evaporation rate: ερ_g[(1−S)dy_i/dt−y_i dS/dt] = N_i. The liquid-side expression also equals N_i when written with a leading minus sign. | wrong | detects | — |
| i81_c2.py | For Darcy gas flow through the cake, the superficial velocity is the pressure gradient times intrinsic permeability and gas relative permeability, divided by gas viscosity. The relative permeability specified by the model's effective-saturation law vanishes at full liquid saturation and equals one at or below irreducible saturation. | correct | detects | — |
| i81_c3.py | The initial state for each node must contain saturation, all gas mass fractions, all volatile-liquid mass fractions, gas temperature, and condensed-phase temperature, with each initialized to its supplied value. | correct | detects | — |
| i87_c1.py | For an ideal, nonreacting semibatch liquid with no heat transfer, the rate of change of holdup sensible enthalpy equals the sensible enthalpy carried in by the feed. | correct | detects | — |
| i87_c2.py | For an ideal, nonreacting semibatch liquid with no heat transfer, feeding material at the current holdup temperature causes no temperature change, regardless of feed composition. | correct | detects | — |
| i87_c3.py | A physical temperature derivative is invariant to the arbitrary reference temperature chosen for sensible enthalpy when the material and energy balances are consistent. | correct | detects | — |
| i101_c1.py | Converting each component’s molar latent heat to a mass basis divides by that component’s molar mass, with the g/mol-to-kg/mol conversion factor. The component axis remains intact, including zero entries for supercritical components. | correct | detects | — |
| i101_c2.py | Under the stated Watson-correlation model, subcritical component latent heat follows the specified temperature correlation after conversion to J/kg; above the critical temperature it is zero. The output retains one column per component. | correct | detects | — |
| i101_c3.py | For a fixed mixture, the energy obtained from component latent heats is independent of whether it is expressed using mole fractions and molar latent heats or mass fractions and mass-basis latent heats, provided the total mass and fractions are converted consistently. | correct | detects | — |
| i156_c1.py | For unchanged solid composition, the amount of substance is the mass in grams divided by the mixture molar mass. | correct | detects | — |
| i156_c2.py | For unchanged solid composition, the amount of substance after a distribution or mass update is the resulting solid mass in grams divided by the mixture molar mass. | correct | detects | — |
| i156_c3.py | For unchanged solid-stream composition, molar flow is mass flow in grams per second divided by the mixture molar mass. | correct | false alarm | — |
| i177_c1.py | For each species, vapor enthalpy relative to a liquid reference is its sensible-heat integral plus Watson latent heat when subcritical; a supercritical species has only the vapor sensible-heat integral. Mass-basis values convert as 1000/M_i. | correct | detects | — |
| i177_c2.py | For an ideal mixture, mixture enthalpy is the fraction-weighted sum of component enthalpies on the corresponding basis. | correct | detects | — |
| i177_c3.py | In the ideal-mixture model, a component's enthalpy at fixed temperature and reference state is independent of which other species are present. | correct | detects | — |
| i269_c1.py | For a uniform grid with zero number density at both endpoints, each bin’s volume fraction is proportional to its number density times its size cubed; a common shape factor cancels. In this fixture the bin sum also equals the trapezoidal third moment, so the fractions sum to one. | correct | detects | — |
| i269_c2.py | For fixed size grid, number distribution, and bin widths, multiplying every particle volume by the same positive shape factor cannot change normalized volume fractions. This invariance does not require the discretized fractions to sum exactly to one. | correct | detects | — |
| i269_c3.py | With a uniform grid, zero endpoint weights, one mixture density, and matching bin-sum and trapezoidal quadrature, converting volume weights to number density and back should recover the normalized volume weights. | wrong | detects | — |

Reviewer verdict × execution outcome: correct/broken: 5, correct/detects: 53, correct/false alarm: 2, correct/vacuous: 1, fragile/detects: 3, fragile/vacuous: 1, vacuous/detects: 1, vacuous/vacuous: 1, wrong/detects: 5, wrong/false alarm: 3

---

## #18: Critical: [Phases] VaporPhase mass-basis enthalpy weights latent heat by mole fraction

Category: basis · touched: `PharmaPy/Phases.py` · pre `1c3a046fce` → post `4098d77661`


### i18_c1: For the same mixture state, the mass-specific and molar mixture enthalpies are related by the mixture mean molar mass.

**Statement.** The mass-basis specific enthalpy of a vapor mixture multiplied by its mean molar mass must equal the mole-basis molar enthalpy of the same mixture at the same state.

$$
\hat{h}_{mix}\,\frac{\bar{M}}{1000} = \tilde{h}_{mix}, \qquad \bar{M} = \sum_i x_i M_i
$$

**Symbols.** \hat{h}_{mix}: mixture specific enthalpy from getEnthalpy(basis='mass') [J/kg]; \tilde{h}_{mix}: mixture molar enthalpy from getEnthalpy(basis='mole') [J/mol]; \bar{M}: mean molar mass of the mixture [g/mol]; x_i: mole fraction of species i [-]; M_i: molar mass of species i [g/mol]; 1000: conversion factor g/kg.

**Assumptions.**
- Mass-basis and mole-basis results describe the same thermodynamic state (same T, same composition, same reference state).
- Ideal mixture: no enthalpy of mixing, so the mixture enthalpy is a fraction-weighted sum of pure-species enthalpies.
- Every species is below its critical temperature (T = 350 K < min Tc = 540.2 K), so all species get a latent-heat term.

**Code under test.** PharmaPy/Phases.py: VaporPhase.getEnthalpy(basis='mass' and basis='mole') (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The relation follows from converting the same mixture enthalpy between per-mass and per-mole units. It is independent of the implementation's weighting formula and will detect the erroneous mole-fraction weighting of mass-specific latent heats. The candidate calls both bases at each composition and uses the database mean molar mass for conversion.

**Problems noted.**
- The candidate assumes the compound database contains exactly five species in the order implied by the hard-coded composition vectors.
- The stated critical-temperature assumption depends on the database values; the candidate does not check it at runtime.
- The relative residual denominator assumes the expected molar enthalpy is nonzero; the chosen subcritical states should satisfy this.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.838); post: pass (3.09e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Felder & Rousseau, Elementary Principles of Chemical Processes (specific vs. molar property conversion via molecular weight)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
ISSUE = 18
KIND = "dimensional"
STATEMENT = ("The mass-basis specific enthalpy of a vapor mixture multiplied by its mean molar mass "
             "must equal the mole-basis molar enthalpy of the same mixture at the same state.")
EQUATION = r"\hat{h}_{mix}\,\frac{\bar{M}}{1000} = \tilde{h}_{mix}, \qquad \bar{M} = \sum_i x_i M_i"
SYMBOLS = ("\\hat{h}_{mix}: mixture specific enthalpy from getEnthalpy(basis='mass') [J/kg]; "
           "\\tilde{h}_{mix}: mixture molar enthalpy from getEnthalpy(basis='mole') [J/mol]; "
           "\\bar{M}: mean molar mass of the mixture [g/mol]; x_i: mole fraction of species i [-]; "
           "M_i: molar mass of species i [g/mol]; 1000: conversion factor g/kg.")
ASSUMPTIONS = [
    "Mass-basis and mole-basis results describe the same thermodynamic state (same T, same composition, same reference state).",
    "Ideal mixture: no enthalpy of mixing, so the mixture enthalpy is a fraction-weighted sum of pure-species enthalpies.",
    "Every species is below its critical temperature (T = 350 K < min Tc = 540.2 K), so all species get a latent-heat term.",
]
REFERENCE = "Felder & Rousseau, Elementary Principles of Chemical Processes (specific vs. molar property conversion via molecular weight)"
# Pure unit conversion of the same quantity; only floating-point roundoff (~1e-15 relative) is expected.
# The bug gives O(10-100%) discrepancies for MWs between 50 and 250.
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import VaporPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        db = json.load(f)
    mw = np.array([float(db[k]["mw"]) for k in db.keys()])  # g/mol, in file order

    temp = 350.0
    cases = [
        np.array([0.1, 0.4, 0.1, 0.3, 0.1]),
        np.array([0.0, 0.5, 0.0, 0.5, 0.0]),
        np.array([0.2, 0.2, 0.2, 0.2, 0.2]),
    ]

    worst = 0.0
    for x in cases:
        vap = VaporPhase(path, temp=temp, pres=101325, moles=1.0,
                         mole_frac=x.copy(), verbose=False)
        h_mass = float(np.asarray(vap.getEnthalpy(temp=temp, mole_frac=x.copy(),
                                                  basis='mass')).ravel()[0])  # J/kg
        h_mole = float(np.asarray(vap.getEnthalpy(temp=temp, mole_frac=x.copy(),
                                                  basis='mole')).ravel()[0])  # J/mol
        mw_av = float(np.dot(x, mw))  # g/mol
        lhs = h_mass * mw_av / 1000.0  # J/mol
        res = abs(lhs - h_mole) / max(abs(h_mole), 1e-12)
        worst = max(worst, res)
    return worst

```
</details>


### i18_c2: Under the stated ideal-mixture model, vapor enthalpy is the mass-fraction-weighted sum of species mass-specific enthalpies or, equivalently, the mole-fraction-weighted sum of species molar enthalpies. The species values use the simulator's liquid sensible-heat reference path and Watson latent-heat correlation.

**Statement.** The vapor mixture specific enthalpy (liquid reference at T_ref) equals the mass-fraction-weighted sum of the pure-species specific enthalpies, each built from integrated liquid Cp plus the Watson-corrected latent heat; the molar enthalpy is the matching mole-fraction-weighted sum.

$$
\hat{h}_{mix} = \sum_i w_i \frac{1000}{M_i}\left[\int_{T_{ref}}^{T} c_{p,i}^{L}\,dT + \Delta H_{vap,i}^{ref}\left(\frac{T_{c,i}-T}{T_{c,i}-T_{b,i}}\right)^{0.38}\right],\quad \tilde{h}_{mix} = \sum_i x_i\left[\cdots\right],\quad w_i = \frac{x_i M_i}{\sum_j x_j M_j}
$$

**Symbols.** \hat{h}_{mix}: mixture specific enthalpy [J/kg]; \tilde{h}_{mix}: mixture molar enthalpy [J/mol]; w_i: mass fraction [-]; x_i: mole fraction [-]; M_i: molar mass [g/mol]; c_{p,i}^{L}: liquid heat capacity polynomial sum_k a_{ik} T^k [J/(mol K)]; T: temperature [K]; T_{ref}: enthalpy reference temperature (298.15 K); \Delta H_{vap,i}^{ref}: latent heat at T_{b,i} [J/mol]; T_{b,i}: reference temperature of the latent-heat datum (tref_hvap) [K]; T_{c,i}: critical temperature [K].

**Assumptions.**
- Reference state is pure liquid at T_ref; the vapor path is liquid heating from T_ref to T, then vaporization at T (as the docstring says).
- Watson correlation with exponent 0.38 for the temperature dependence of the latent heat.
- Ideal mixture: no heat of mixing, so specific (per-kg) properties combine with mass fractions and molar properties with mole fractions.
- All species are subcritical at T = 350 K.

**Code under test.** PharmaPy/Phases.py: VaporPhase.getEnthalpy(total_h=True, basis='mass' and basis='mole'); ThermoModule.getEnthalpy for sensible heat (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The candidate computes each species' molar sensible and latent contributions directly from database properties, independently of getEnthalpy, then combines them using the appropriate mass or mole fractions. This directly exercises the mass-basis latent-heat weighting defect and also checks the matching molar result.

**Problems noted.**
- The candidate assumes exactly the species represented by the database arrays are all subcritical at 350 K; it does not assert that condition at runtime.
- The expected values intentionally use the simulator's Watson correlation and liquid heat-capacity model, so the check validates that model contract rather than independently validating the correlation's empirical accuracy.
- The hard-coded composition vectors require a database with five species in the assumed order.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.838); post: pass (1.6e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids, 5th ed. (Watson correlation; ideal-mixture enthalpy)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
ISSUE = 18
KIND = "balance_closure"
STATEMENT = ("The vapor mixture specific enthalpy (liquid reference at T_ref) equals the mass-fraction-weighted sum "
             "of the pure-species specific enthalpies, each built from integrated liquid Cp plus the Watson-corrected latent heat; "
             "the molar enthalpy is the matching mole-fraction-weighted sum.")
EQUATION = r"\hat{h}_{mix} = \sum_i w_i \frac{1000}{M_i}\left[\int_{T_{ref}}^{T} c_{p,i}^{L}\,dT + \Delta H_{vap,i}^{ref}\left(\frac{T_{c,i}-T}{T_{c,i}-T_{b,i}}\right)^{0.38}\right],\quad \tilde{h}_{mix} = \sum_i x_i\left[\cdots\right],\quad w_i = \frac{x_i M_i}{\sum_j x_j M_j}"
SYMBOLS = ("\\hat{h}_{mix}: mixture specific enthalpy [J/kg]; \\tilde{h}_{mix}: mixture molar enthalpy [J/mol]; "
           "w_i: mass fraction [-]; x_i: mole fraction [-]; M_i: molar mass [g/mol]; "
           "c_{p,i}^{L}: liquid heat capacity polynomial sum_k a_{ik} T^k [J/(mol K)]; T: temperature [K]; "
           "T_{ref}: enthalpy reference temperature (298.15 K); \\Delta H_{vap,i}^{ref}: latent heat at T_{b,i} [J/mol]; "
           "T_{b,i}: reference temperature of the latent-heat datum (tref_hvap) [K]; T_{c,i}: critical temperature [K].")
ASSUMPTIONS = [
    "Reference state is pure liquid at T_ref; the vapor path is liquid heating from T_ref to T, then vaporization at T (as the docstring says).",
    "Watson correlation with exponent 0.38 for the temperature dependence of the latent heat.",
    "Ideal mixture: no heat of mixing, so specific (per-kg) properties combine with mass fractions and molar properties with mole fractions.",
    "All species are subcritical at T = 350 K.",
]
REFERENCE = "Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids, 5th ed. (Watson correlation; ideal-mixture enthalpy)"
# Closed-form algebra with the same database constants; only roundoff is expected (~1e-14).
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import VaporPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        db = json.load(f)
    names = list(db.keys())
    mw = np.array([float(db[k]["mw"]) for k in names])
    tc = np.array([float(db[k]["t_crit"]) for k in names])
    dh_ref = np.array([float(db[k]["delta_hvap"]) for k in names])
    tb = np.array([float(db[k]["tref_hvap"]) for k in names])
    cps = [np.array(db[k]["cp_liq"], dtype=float) for k in names]

    temp = 350.0
    t_ref = 298.15

    # Per-species molar enthalpy, worked out independently
    h_i = np.zeros(len(names))
    for i, a in enumerate(cps):
        sens = sum(a[k] / (k + 1) * (temp ** (k + 1) - t_ref ** (k + 1))
                   for k in range(len(a)))
        lat = dh_ref[i] * ((tc[i] - temp) / (tc[i] - tb[i])) ** 0.38
        h_i[i] = sens + lat  # J/mol

    cases = [
        np.array([0.1, 0.4, 0.1, 0.3, 0.1]),
        np.array([0.0, 0.5, 0.0, 0.5, 0.0]),
    ]

    worst = 0.0
    for x in cases:
        w = x * mw / np.dot(x, mw)
        exp_mass = float(np.sum(w * h_i * 1000.0 / mw))  # J/kg
        exp_mole = float(np.sum(x * h_i))                # J/mol

        vap = VaporPhase(path, temp=temp, pres=101325, moles=1.0,
                         mole_frac=x.copy(), verbose=False)
        got_mass = float(np.asarray(vap.getEnthalpy(temp=temp, temp_ref=t_ref,
                                                    mole_frac=x.copy(),
                                                    basis='mass')).ravel()[0])
        got_mole = float(np.asarray(vap.getEnthalpy(temp=temp, temp_ref=t_ref,
                                                    mole_frac=x.copy(),
                                                    basis='mole')).ravel()[0])
        worst = max(worst,
                    abs(got_mass - exp_mass) / max(abs(exp_mass), 1e-12),
                    abs(got_mole - exp_mole) / max(abs(exp_mole), 1e-12))
    return worst

```
</details>


### i18_c3: For ideal vapor mixing at a common temperature and pressure, total enthalpy is additive; therefore the mixture mass-specific enthalpy is linear in mass fractions.

**Statement.** Adiabatic, isothermal mixing of two ideal vapor streams conserves enthalpy: the total enthalpy of the blend (mass times mass-basis specific enthalpy at the blended mass fractions) equals the sum of the stream enthalpies.

$$
(m_1+m_2)\,\hat{h}\!\left(\frac{m_1 \mathbf{w}_1 + m_2 \mathbf{w}_2}{m_1+m_2}\right) = m_1\,\hat{h}(\mathbf{w}_1) + m_2\,\hat{h}(\mathbf{w}_2)
$$

**Symbols.** m_1, m_2: stream masses [kg]; \mathbf{w}_1, \mathbf{w}_2: stream mass-fraction vectors [-]; \hat{h}(\mathbf{w}): vapor specific enthalpy from getEnthalpy(basis='mass') at composition w and fixed T [J/kg].

**Assumptions.**
- Both streams and the blend are at the same temperature (350 K) and pressure, so no sensible heat changes.
- Ideal vapor mixture: zero enthalpy of mixing, so the total enthalpy is additive in species masses (specific enthalpy is linear in mass fractions).
- All species are subcritical at 350 K, so each has a latent-heat contribution.

**Code under test.** PharmaPy/Phases.py: VaporPhase.getEnthalpy(basis='mass') (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The check compares outputs at distinct compositions and a blend composition. Additivity requires linearity in mass fractions, while the faulty use of mole fractions for mass-specific latent heats makes the result compositionally nonlinear for unequal molecular weights. The relation is metamorphic and does not reconstruct an expected enthalpy from the code under test.

**Problems noted.**
- The candidate assumes five species and hard-codes composition vectors for that species order.
- The candidate does not check at runtime that the mass-fraction vectors sum to one or that the selected temperature is below all critical temperatures.
- The common temperature makes the mixed enthalpy relation applicable; the test does not cover mixing streams at different temperatures.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.168); post: pass (2.77e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (ideal-solution property additivity; steady-flow energy balance)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
ISSUE = 18
KIND = "metamorphic"
STATEMENT = ("Adiabatic, isothermal mixing of two ideal vapor streams conserves enthalpy: the total enthalpy of the blend "
             "(mass times mass-basis specific enthalpy at the blended mass fractions) equals the sum of the stream enthalpies.")
EQUATION = r"(m_1+m_2)\,\hat{h}\!\left(\frac{m_1 \mathbf{w}_1 + m_2 \mathbf{w}_2}{m_1+m_2}\right) = m_1\,\hat{h}(\mathbf{w}_1) + m_2\,\hat{h}(\mathbf{w}_2)"
SYMBOLS = ("m_1, m_2: stream masses [kg]; \\mathbf{w}_1, \\mathbf{w}_2: stream mass-fraction vectors [-]; "
           "\\hat{h}(\\mathbf{w}): vapor specific enthalpy from getEnthalpy(basis='mass') at composition w and fixed T [J/kg].")
ASSUMPTIONS = [
    "Both streams and the blend are at the same temperature (350 K) and pressure, so no sensible heat changes.",
    "Ideal vapor mixture: zero enthalpy of mixing, so the total enthalpy is additive in species masses (specific enthalpy is linear in mass fractions).",
    "All species are subcritical at 350 K, so each has a latent-heat contribution.",
]
REFERENCE = "Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (ideal-solution property additivity; steady-flow energy balance)"
# Linear algebraic identity; only roundoff (~1e-14). Mole-fraction weighting of the latent heat makes h nonlinear in w,
# which gives percent-level violations for these compositions (MW 50 vs 250).
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import VaporPhase

    path = "tests/Flowsheet/data/compound_database.json"
    temp = 350.0

    w1 = np.array([0.1, 0.7, 0.05, 0.05, 0.1])
    w2 = np.array([0.1, 0.05, 0.05, 0.7, 0.1])
    m1, m2 = 1.0, 3.0
    wmix = (m1 * w1 + m2 * w2) / (m1 + m2)

    vap = VaporPhase(path, temp=temp, pres=101325, mass=1.0,
                     mass_frac=w1.copy(), verbose=False)

    def h(w):
        return float(np.asarray(vap.getEnthalpy(temp=temp, mass_frac=w.copy(),
                                                basis='mass')).ravel()[0])

    H1 = m1 * h(w1)
    H2 = m2 * h(w2)
    Hmix = (m1 + m2) * h(wmix)
    ref = abs(H1) + abs(H2)
    return abs(Hmix - (H1 + H2)) / max(ref, 1e-12)

```
</details>


## #20: Critical: [Drying] Liquid saturation balance mixes molar drying rate with mass density

Category: basis · touched: `PharmaPy/Drying_Model.py` · pre `4098d77661` → post `a3d22c3891`


### i20_c1: The liquid saturation decreases at the rate of evaporated liquid volume per pore volume; convert each molar evaporation rate to mass rate with its molecular weight before dividing by liquid density and porosity.

**Statement.** The liquid-saturation rate in the dryer must equal minus the evaporated MASS rate (molar rate N_i times molecular weight M_i, summed over volatiles) divided by the liquid mass density and the porosity, so that dS/dt has units of 1/s.

$$
\frac{dS}{dt} = -\frac{\sum_{i\in V} M_i N_i}{\rho_L\,\varepsilon},\qquad N_i = k_y a_V\left(\frac{x_i p^{sat}_i(T_s)}{P} - y_i\right)
$$

**Symbols.** S: liquid saturation = liquid volume / pore volume [-]; t: time [s]; V: set of volatile species; M_i: molecular weight of species i [kg/mol] (database mw in g/mol divided by 1000); N_i: molar evaporation rate per cake volume [mol/(s m^3)]; rho_L: liquid mass density [kg/m^3]; epsilon: cake porosity [-]; k_y: gas-side mass-transfer coefficient [mol/(s m^2)]; a_V: specific interfacial area [m^2/m^3]; x_i: liquid mole fraction [-]; p^sat_i: Antoine vapour pressure [Pa]; T_s: condensed-phase temperature [K]; P: local gas pressure [Pa]; y_i: gas mole fraction of species i [-]

**Assumptions.**
- Raoult's law with ideal activity coefficients (gamma=1) gives the interfacial equilibrium
- Drying gas contains no volatiles (pure non-condensing species D), so every N_i >= 0 and no clipping happens
- Limiting factor eta = 1 (default eta_fun)
- All volatile pure-component liquid densities are set equal (900 kg/m^3), so rho_L does not depend on composition and ideal-mixing volume equals mass/rho_L
- Database mw is in g/mol and liquid rho in kg/m^3

**Code under test.** Calls Drying.get_drying_rate and Drying.material_balance; checks the returned saturation derivative against independently reconstructed molar rates converted to mass rates. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The physical balance requires evaporated mass, not molar rate, in a liquid volume balance. The expected value independently reconstructs the ideal Raoult-law driving force and applies the required molecular-weight conversion. It exercises the changed material-balance path and should detect omission of that conversion.

**Problems noted.**
- The expected-rate calculation assumes the database species order and the supplied liquid and gas arrays remain aligned with it.
- It reconstructs the transfer-rate constitutive equation, so changes to activity-coefficient or transfer-rate conventions would require updating the oracle; this setup explicitly uses the model’s ideal default.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (10.6); post: pass (3.91e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Mujumdar, Handbook of Industrial Drying (moisture balance in a porous bed); Bird, Stewart & Lightfoot, Transport Phenomena (molar vs mass fluxes)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
ISSUE = 20
KIND = "dimensional"
STATEMENT = ("The liquid-saturation rate in the dryer must equal minus the evaporated MASS rate "
             "(molar rate N_i times molecular weight M_i, summed over volatiles) divided by the "
             "liquid mass density and the porosity, so that dS/dt has units of 1/s.")
EQUATION = r"\frac{dS}{dt} = -\frac{\sum_{i\in V} M_i N_i}{\rho_L\,\varepsilon},\qquad N_i = k_y a_V\left(\frac{x_i p^{sat}_i(T_s)}{P} - y_i\right)"
SYMBOLS = ("S: liquid saturation = liquid volume / pore volume [-]; t: time [s]; V: set of volatile species; "
           "M_i: molecular weight of species i [kg/mol] (database mw in g/mol divided by 1000); "
           "N_i: molar evaporation rate per cake volume [mol/(s m^3)]; rho_L: liquid mass density [kg/m^3]; "
           "epsilon: cake porosity [-]; k_y: gas-side mass-transfer coefficient [mol/(s m^2)]; "
           "a_V: specific interfacial area [m^2/m^3]; x_i: liquid mole fraction [-]; "
           "p^sat_i: Antoine vapour pressure [Pa]; T_s: condensed-phase temperature [K]; "
           "P: local gas pressure [Pa]; y_i: gas mole fraction of species i [-]")
ASSUMPTIONS = [
    "Raoult's law with ideal activity coefficients (gamma=1) gives the interfacial equilibrium",
    "Drying gas contains no volatiles (pure non-condensing species D), so every N_i >= 0 and no clipping happens",
    "Limiting factor eta = 1 (default eta_fun)",
    "All volatile pure-component liquid densities are set equal (900 kg/m^3), so rho_L does not depend on composition and ideal-mixing volume equals mass/rho_L",
    "Database mw is in g/mol and liquid rho in kg/m^3",
]
REFERENCE = "Mujumdar, Handbook of Industrial Drying (moisture balance in a porous bed); Bird, Stewart & Lightfoot, Transport Phenomena (molar vs mass fluxes)"
TOLERANCE = 1e-6  # purely algebraic evaluation (no solver); float round-off is ~1e-14


def _setup(mw_scale=1.0):
    import json
    import numpy as np
    from PharmaPy.Phases import LiquidPhase, VaporPhase
    from PharmaPy.Drying_Model import Drying

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        raw = json.load(f)
    names = list(raw.keys())  # A, B, C, D, solvent
    mw_gmol = np.array([raw[n]["mw"] for n in names], dtype=float) * mw_scale
    antoine = np.array([raw[n]["p_vap"] for n in names], dtype=float)

    liq = LiquidPhase(path, temp=300.0, mass_frac=[0.3, 0.2, 0.1, 0.0, 0.4],
                      mass=1.0, verbose=False, check_input=False)
    vap = VaporPhase(path, temp=300.0, mass_frac=[0.0, 0.0, 0.0, 1.0, 0.0],
                     mass=1.0, verbose=False, check_input=False)
    rho_pure = 900.0
    liq.rho_liq = np.full(len(names), rho_pure)
    vap.rho_liq = np.full(len(names), rho_pure)
    liq.mw = mw_gmol.copy()
    vap.mw = mw_gmol.copy()

    n = 2
    dr = Drying(number_nodes=n, supercrit_names=["D"])
    dr.Liquid_1 = liq
    dr.Vapor_1 = vap
    dr.name_species = list(liq.name_species)
    idx_sc = names.index("D")
    dr.idx_supercrit = np.atleast_1d([idx_sc])
    dr.idx_volatiles = [i for i in range(len(names)) if i != idx_sc]
    dr.num_volatiles = len(dr.idx_volatiles)
    dr.k_y = 1e-3
    dr.a_V = 500.0
    dr.porosity = 0.4
    dr.dz = np.full(n, 0.005)
    dr.rho_liq = np.full(n, rho_pure)

    case = dict(
        satur=np.array([0.6, 0.35]),
        temp_sol=np.array([300.0, 310.0]),
        temp_gas=np.array([320.0, 320.0]),
        p_gas=np.array([1.2e5, 1.0e5]),
        x_liq=np.array([[0.3, 0.2, 0.1, 0.4], [0.1, 0.5, 0.15, 0.25]]),
        y_gas=np.tile([0.0, 0.0, 0.0, 1.0, 0.0], (n, 1)),
        inputs={"mass_frac": np.array([0.0, 0.0, 0.0, 1.0, 0.0]), "temp": 330.0},
        u_gas=0.01,
        dens_gas=np.array([1.0, 1.0]),
    )
    return dr, case, mw_gmol, antoine, rho_pure


def _run(dr, c):
    dry = dr.get_drying_rate(c["x_liq"].copy(), c["temp_sol"].copy(),
                             c["y_gas"].copy(), c["p_gas"].copy())
    dr.dry_rate = dry
    out = dr.material_balance(0.0, c["satur"].copy(), c["temp_gas"].copy(),
                              c["temp_sol"].copy(), c["y_gas"].copy(),
                              c["x_liq"].copy(), c["u_gas"], c["dens_gas"].copy(),
                              dry, c["inputs"])
    return out


def _expected_molar(dr, c, mw_gmol, antoine):
    import numpy as np
    iv = dr.idx_volatiles
    M = mw_gmol[iv] / 1000.0  # kg/mol
    w = c["x_liq"]
    xm = (w / M) / (w / M).sum(axis=1, keepdims=True)
    A, B, C = antoine[iv, 0], antoine[iv, 1], antoine[iv, 2]
    T = c["temp_sol"][:, None]
    psat = 10.0 ** (A - B / (T + C))
    y_eq = xm * psat / c["p_gas"][:, None]
    N = dr.k_y * dr.a_V * y_eq  # gas phase has zero volatiles
    return N, M


def residual() -> float:
    import numpy as np
    dr, c, mw_gmol, antoine, rho = _setup()
    out = _run(dr, c)
    dsat = np.asarray(out[0], dtype=float).ravel()
    N, M = _expected_molar(dr, c, mw_gmol, antoine)
    expected = -(N * M).sum(axis=1) / rho / dr.porosity  # 1/s
    return float(np.max(np.abs(dsat - expected) / np.maximum(np.abs(expected), 1e-300)))

```
</details>


### i20_c2: For constant liquid density, the liquid mass of volatile species i per cake volume is epsilon rho_L S w_i; its time derivative equals minus the evaporated mass rate M_i N_i.

**Statement.** Per-species liquid mass balance: the rate of change of the liquid mass of each volatile species per cake volume, eps*rho_L*d(S*w_i)/dt, must equal minus its evaporated mass rate M_i*N_i.

$$
\varepsilon\,\rho_L\left(w_i\frac{dS}{dt} + S\frac{dw_i}{dt}\right) = -M_i N_i \quad \forall i\in V
$$

**Symbols.** epsilon: porosity [-]; rho_L: liquid mass density [kg/m^3] (constant here); S: saturation [-]; w_i: liquid mass fraction of volatile i [-]; t: time [s]; M_i: molecular weight [kg/mol]; N_i = k_y a_V (x_i p^sat_i/P - y_i): molar evaporation rate per cake volume [mol/(s m^3)]; k_y [mol/(s m^2)]; a_V [m^2/m^3]; x_i liquid mole fraction [-]; p^sat_i Antoine vapour pressure [Pa]; P gas pressure [Pa]; y_i gas mole fraction [-]

**Assumptions.**
- Rigid cake (constant porosity); liquid mass per cake volume = eps*S*rho_L*w_i
- All volatile pure-component densities are set equal (900 kg/m^3), so rho_L is constant and the constant-density form is exact
- Raoult's law with gamma=1; drying gas is pure non-condensing species D, so N_i >= 0 (no clipping)
- Limiting factor eta = 1; database mw in g/mol

**Code under test.** Calls Drying.get_drying_rate and Drying.material_balance; combines the returned saturation and liquid-composition derivatives and compares the species mass balance with independently reconstructed molar rates. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. Differentiating epsilon rho_L S w_i at constant epsilon and rho_L gives the candidate’s left-hand side. The right-hand side is the independently calculated evaporated mass rate. The check exercises both returned liquid derivatives, and the law specifically detects a molar-versus-mass mismatch.

**Problems noted.**
- The test uses a constructed constant-density mixture; the stated differential balance would need an additional density-derivative term if density varied with the state.
- As in candidate 1, it assumes database and state-array species ordering stays aligned.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (12.9); post: pass (1.41e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena (species mass balance); Mujumdar, Handbook of Industrial Drying

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
ISSUE = 20
KIND = "balance_closure"
STATEMENT = ("Per-species liquid mass balance: the rate of change of the liquid mass of each volatile "
             "species per cake volume, eps*rho_L*d(S*w_i)/dt, must equal minus its evaporated mass "
             "rate M_i*N_i.")
EQUATION = r"\varepsilon\,\rho_L\left(w_i\frac{dS}{dt} + S\frac{dw_i}{dt}\right) = -M_i N_i \quad \forall i\in V"
SYMBOLS = ("epsilon: porosity [-]; rho_L: liquid mass density [kg/m^3] (constant here); "
           "S: saturation [-]; w_i: liquid mass fraction of volatile i [-]; t: time [s]; "
           "M_i: molecular weight [kg/mol]; N_i = k_y a_V (x_i p^sat_i/P - y_i): molar evaporation rate "
           "per cake volume [mol/(s m^3)]; k_y [mol/(s m^2)]; a_V [m^2/m^3]; x_i liquid mole fraction [-]; "
           "p^sat_i Antoine vapour pressure [Pa]; P gas pressure [Pa]; y_i gas mole fraction [-]")
ASSUMPTIONS = [
    "Rigid cake (constant porosity); liquid mass per cake volume = eps*S*rho_L*w_i",
    "All volatile pure-component densities are set equal (900 kg/m^3), so rho_L is constant and the constant-density form is exact",
    "Raoult's law with gamma=1; drying gas is pure non-condensing species D, so N_i >= 0 (no clipping)",
    "Limiting factor eta = 1; database mw in g/mol",
]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena (species mass balance); Mujumdar, Handbook of Industrial Drying"
TOLERANCE = 1e-6  # algebraic check, no solver; round-off ~1e-13


def _setup(mw_scale=1.0):
    import json
    import numpy as np
    from PharmaPy.Phases import LiquidPhase, VaporPhase
    from PharmaPy.Drying_Model import Drying

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        raw = json.load(f)
    names = list(raw.keys())
    mw_gmol = np.array([raw[n]["mw"] for n in names], dtype=float) * mw_scale
    antoine = np.array([raw[n]["p_vap"] for n in names], dtype=float)

    liq = LiquidPhase(path, temp=300.0, mass_frac=[0.3, 0.2, 0.1, 0.0, 0.4],
                      mass=1.0, verbose=False, check_input=False)
    vap = VaporPhase(path, temp=300.0, mass_frac=[0.0, 0.0, 0.0, 1.0, 0.0],
                     mass=1.0, verbose=False, check_input=False)
    rho_pure = 900.0
    liq.rho_liq = np.full(len(names), rho_pure)
    vap.rho_liq = np.full(len(names), rho_pure)
    liq.mw = mw_gmol.copy()
    vap.mw = mw_gmol.copy()

    n = 2
    dr = Drying(number_nodes=n, supercrit_names=["D"])
    dr.Liquid_1 = liq
    dr.Vapor_1 = vap
    dr.name_species = list(liq.name_species)
    idx_sc = names.index("D")
    dr.idx_supercrit = np.atleast_1d([idx_sc])
    dr.idx_volatiles = [i for i in range(len(names)) if i != idx_sc]
    dr.num_volatiles = len(dr.idx_volatiles)
    dr.k_y = 1e-3
    dr.a_V = 500.0
    dr.porosity = 0.4
    dr.dz = np.full(n, 0.005)
    dr.rho_liq = np.full(n, rho_pure)

    case = dict(
        satur=np.array([0.6, 0.35]),
        temp_sol=np.array([300.0, 310.0]),
        temp_gas=np.array([320.0, 320.0]),
        p_gas=np.array([1.2e5, 1.0e5]),
        x_liq=np.array([[0.3, 0.2, 0.1, 0.4], [0.1, 0.5, 0.15, 0.25]]),
        y_gas=np.tile([0.0, 0.0, 0.0, 1.0, 0.0], (n, 1)),
        inputs={"mass_frac": np.array([0.0, 0.0, 0.0, 1.0, 0.0]), "temp": 330.0},
        u_gas=0.01,
        dens_gas=np.array([1.0, 1.0]),
    )
    return dr, case, mw_gmol, antoine, rho_pure


def residual() -> float:
    import numpy as np
    dr, c, mw_gmol, antoine, rho = _setup()
    dry = dr.get_drying_rate(c["x_liq"].copy(), c["temp_sol"].copy(),
                             c["y_gas"].copy(), c["p_gas"].copy())
    dr.dry_rate = dry
    out = dr.material_balance(0.0, c["satur"].copy(), c["temp_gas"].copy(),
                              c["temp_sol"].copy(), c["y_gas"].copy(),
                              c["x_liq"].copy(), c["u_gas"], c["dens_gas"].copy(),
                              dry, c["inputs"])
    dsat = np.asarray(out[0], dtype=float).ravel()           # (n,)
    dw = np.asarray(out[2], dtype=float).reshape(len(dsat), -1)  # (n, n_volatiles)

    # Independent molar evaporation rates
    iv = dr.idx_volatiles
    M = mw_gmol[iv] / 1000.0
    w = c["x_liq"]
    xm = (w / M) / (w / M).sum(axis=1, keepdims=True)
    A, B, C = antoine[iv, 0], antoine[iv, 1], antoine[iv, 2]
    psat = 10.0 ** (A - B / (c["temp_sol"][:, None] + C))
    N = dr.k_y * dr.a_V * xm * psat / c["p_gas"][:, None]

    S = c["satur"][:, None]
    lhs = dr.porosity * rho * (w * dsat[:, None] + S * dw)   # kg/(s m^3)
    rhs = -M * N                                             # kg/(s m^3)
    scale = np.max(np.abs(rhs))
    return float(np.max(np.abs(lhs - rhs)) / max(scale, 1e-300))

```
</details>


### i20_c3: When all molecular weights are multiplied by a common factor while mass fractions, density, porosity, transfer coefficient, vapor pressures, and temperatures remain fixed, mole fractions and molar evaporation rates remain unchanged; evaporated mass rate and saturation rate therefore scale by that factor.

**Statement.** Multiplying every species' molecular weight by lambda, while keeping mass fractions, mass densities, vapour pressures and the transfer coefficient fixed, leaves the molar evaporation rates unchanged, so the evaporated mass and dS/dt must both scale by lambda.

$$
\frac{dS}{dt}\Big|_{M_i\to\lambda M_i} = \lambda\,\frac{dS}{dt}\Big|_{M_i}
$$

**Symbols.** S: liquid saturation [-]; t: time [s]; M_i: molecular weight of species i [kg/mol]; lambda: dimensionless scale factor (=2 here) applied to all M_i

**Assumptions.**
- Mole fractions don't change when all M_i are scaled together at fixed mass fractions, so the Raoult driving force and N_i = k_y a_V Delta y_i (mol basis) stay the same
- Liquid mass density (900 kg/m^3 for every volatile) and porosity are held fixed
- Drying gas is pure non-condensing species D (no clipping of rates); eta = 1
- Saturation change = evaporated volume / pore volume = sum_i M_i N_i / (rho_L eps)

**Code under test.** Builds two Drying cases with molecular weights scaled by 1 and 2, calls get_drying_rate and material_balance for each, then compares their saturation derivatives. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. This is a valid metamorphic relation: uniform molecular-weight scaling preserves composition on a mole basis and therefore preserves molar transfer, while the corresponding evaporated mass scales linearly. The saturation derivative must scale with that mass rate. The current implementation’s unweighted molar-rate sum would not satisfy the relation.

**Problems noted.**
- The relation is a controlled mathematical transformation of molecular weights, not a claim that a real mixture can change molecular weights while all other physical properties remain fixed.
- The test assumes species ordering remains consistent between the database and the constructed phase arrays.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.5); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). none confident

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
ISSUE = 20
KIND = "metamorphic"
STATEMENT = ("Multiplying every species' molecular weight by lambda, while keeping mass fractions, "
             "mass densities, vapour pressures and the transfer coefficient fixed, leaves the molar "
             "evaporation rates unchanged, so the evaporated mass and dS/dt must both scale by lambda.")
EQUATION = r"\frac{dS}{dt}\Big|_{M_i\to\lambda M_i} = \lambda\,\frac{dS}{dt}\Big|_{M_i}"
SYMBOLS = ("S: liquid saturation [-]; t: time [s]; M_i: molecular weight of species i [kg/mol]; "
           "lambda: dimensionless scale factor (=2 here) applied to all M_i")
ASSUMPTIONS = [
    "Mole fractions don't change when all M_i are scaled together at fixed mass fractions, so the Raoult driving force and N_i = k_y a_V Delta y_i (mol basis) stay the same",
    "Liquid mass density (900 kg/m^3 for every volatile) and porosity are held fixed",
    "Drying gas is pure non-condensing species D (no clipping of rates); eta = 1",
    "Saturation change = evaporated volume / pore volume = sum_i M_i N_i / (rho_L eps)",
]
REFERENCE = "none confident"
TOLERANCE = 1e-6  # algebraic evaluation only; the result is exactly linear in lambda up to round-off


def _setup(mw_scale=1.0):
    import json
    import numpy as np
    from PharmaPy.Phases import LiquidPhase, VaporPhase
    from PharmaPy.Drying_Model import Drying

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        raw = json.load(f)
    names = list(raw.keys())
    mw_gmol = np.array([raw[n]["mw"] for n in names], dtype=float) * mw_scale

    liq = LiquidPhase(path, temp=300.0, mass_frac=[0.3, 0.2, 0.1, 0.0, 0.4],
                      mass=1.0, verbose=False, check_input=False)
    vap = VaporPhase(path, temp=300.0, mass_frac=[0.0, 0.0, 0.0, 1.0, 0.0],
                     mass=1.0, verbose=False, check_input=False)
    rho_pure = 900.0
    liq.rho_liq = np.full(len(names), rho_pure)
    vap.rho_liq = np.full(len(names), rho_pure)
    liq.mw = mw_gmol.copy()
    vap.mw = mw_gmol.copy()

    n = 2
    dr = Drying(number_nodes=n, supercrit_names=["D"])
    dr.Liquid_1 = liq
    dr.Vapor_1 = vap
    dr.name_species = list(liq.name_species)
    idx_sc = names.index("D")
    dr.idx_supercrit = np.atleast_1d([idx_sc])
    dr.idx_volatiles = [i for i in range(len(names)) if i != idx_sc]
    dr.num_volatiles = len(dr.idx_volatiles)
    dr.k_y = 1e-3
    dr.a_V = 500.0
    dr.porosity = 0.4
    dr.dz = np.full(n, 0.005)
    dr.rho_liq = np.full(n, rho_pure)

    case = dict(
        satur=np.array([0.6, 0.35]),
        temp_sol=np.array([300.0, 310.0]),
        temp_gas=np.array([320.0, 320.0]),
        p_gas=np.array([1.2e5, 1.0e5]),
        x_liq=np.array([[0.3, 0.2, 0.1, 0.4], [0.1, 0.5, 0.15, 0.25]]),
        y_gas=np.tile([0.0, 0.0, 0.0, 1.0, 0.0], (n, 1)),
        inputs={"mass_frac": np.array([0.0, 0.0, 0.0, 1.0, 0.0]), "temp": 330.0},
        u_gas=0.01,
        dens_gas=np.array([1.0, 1.0]),
    )
    return dr, case


def _dsat(mw_scale):
    import numpy as np
    dr, c = _setup(mw_scale)
    dry = dr.get_drying_rate(c["x_liq"].copy(), c["temp_sol"].copy(),
                             c["y_gas"].copy(), c["p_gas"].copy())
    dr.dry_rate = dry
    out = dr.material_balance(0.0, c["satur"].copy(), c["temp_gas"].copy(),
                              c["temp_sol"].copy(), c["y_gas"].copy(),
                              c["x_liq"].copy(), c["u_gas"], c["dens_gas"].copy(),
                              dry, c["inputs"])
    return np.asarray(out[0], dtype=float).ravel()


def residual() -> float:
    import numpy as np
    lam = 2.0
    base = _dsat(1.0)
    scaled = _dsat(lam)
    target = lam * base
    return float(np.max(np.abs(scaled - target) / np.maximum(np.abs(target), 1e-300)))

```
</details>


## #21: Critical: [Drying] Gas species balance adds molar source terms to mass-fraction states

Category: basis · touched: `PharmaPy/Drying_Model.py` · pre `0f89b71999` → post `c7a38a412d`


### i21_c1: At zero species mass fraction with convection off, the gas mass-fraction source ratio for two volatile species equals the ratio of their mass evaporation rates. Common node factors cancel.

**Statement.** In a mass-fraction gas species balance, the evaporation source of each volatile species is proportional to its mass flux N_i*MW_i. So when convection is off and the volatile mass fractions are zero, the ratio of two volatile species' dy/dt equals the ratio of their mass evaporation rates, not their molar rates.

$$
\frac{(\partial y_i/\partial t)}{(\partial y_j/\partial t)}\Big|_{u_g=0,\;y_i=y_j=0} = \frac{N_i\,M_i}{N_j\,M_j}
$$

**Symbols.** y_i: gas-phase mass fraction of species i [-]; t: time [s]; u_g: superficial gas velocity [m/s]; N_i: volumetric molar drying rate of species i [mol/(m^3 s)]; M_i: molecular weight of species i [g/mol] (any common unit cancels in the ratio)

**Assumptions.**
- The gas balance is written on a mass-fraction basis (y_gas initialised from Vapor_1.mass_frac).
- Gas density and gas void fraction are the same for every species within a node, so they cancel in the ratio.
- With y_i = 0 the dilution term y_i/(1-S)*dS/dt is zero, and with u_g = 0 the convection term is zero, so only the evaporation source is left.
- Water (18 g/mol) and ethanol (46 g/mol) are volatile; nitrogen is non-condensing with zero drying rate.

**Code under test.** PharmaPy/Drying_Model.py: Drying.material_balance (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The candidate derives the expected ratio from mass conversion of molar interphase rates and evaluates the method with zero volatile gas fractions and no convection. In the current implementation, transfer_gas uses bare dry_rate, so the computed ratio follows N_i/N_j and differs from the mass-rate ratio for the supplied molecular weights.

**Problems noted.**
- The ratio check does not verify the absolute source magnitude; an error common to both species could pass.
- The scenario is synthetic and tests the material_balance method directly, with density supplied as an argument.

**Execution.** **rejects the fix** (violated after the fix). Pre: violation (1.56); post: violation (1.56).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena (2nd ed.), species continuity equation on a mass basis

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
ISSUE = 21
KIND = "dimensional"
STATEMENT = ("In a mass-fraction gas species balance, the evaporation source of each volatile species is "
             "proportional to its mass flux N_i*MW_i. So when convection is off and the volatile mass "
             "fractions are zero, the ratio of two volatile species' dy/dt equals the ratio of their "
             "mass evaporation rates, not their molar rates.")
EQUATION = r"\frac{(\partial y_i/\partial t)}{(\partial y_j/\partial t)}\Big|_{u_g=0,\;y_i=y_j=0} = \frac{N_i\,M_i}{N_j\,M_j}"
SYMBOLS = ("y_i: gas-phase mass fraction of species i [-]; t: time [s]; u_g: superficial gas velocity [m/s]; "
           "N_i: volumetric molar drying rate of species i [mol/(m^3 s)]; M_i: molecular weight of species i "
           "[g/mol] (any common unit cancels in the ratio)")
ASSUMPTIONS = [
    "The gas balance is written on a mass-fraction basis (y_gas initialised from Vapor_1.mass_frac).",
    "Gas density and gas void fraction are the same for every species within a node, so they cancel in the ratio.",
    "With y_i = 0 the dilution term y_i/(1-S)*dS/dt is zero, and with u_g = 0 the convection term is zero, so only the evaporation source is left.",
    "Water (18 g/mol) and ethanol (46 g/mol) are volatile; nitrogen is non-condensing with zero drying rate.",
]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena (2nd ed.), species continuity equation on a mass basis"
TOLERANCE = 1e-8  # purely algebraic evaluation; only floating-point round-off is expected


def residual() -> float:
    from types import SimpleNamespace
    import numpy as np
    from PharmaPy.Drying_Model import Drying

    mw = np.array([18.0, 28.0, 46.0])  # g/mol: water, nitrogen, ethanol
    dryer = Drying(number_nodes=2, supercrit_names=["nitrogen"])
    dryer.idx_volatiles = [0, 2]
    dryer.porosity = 0.4
    dryer.rho_liq = np.array([800.0, 900.0])
    dryer.dz = np.ones(2) * 0.005
    dryer.Liquid_1 = SimpleNamespace(mw=mw.copy())
    dryer.Vapor_1 = SimpleNamespace(mw=mw.copy())

    satur = np.array([0.6, 0.8])
    y_gas = np.array([[0.0, 1.0, 0.0],
                      [0.0, 1.0, 0.0]])
    x_liq = np.array([[0.25, 0.75],
                      [0.40, 0.60]])
    dry_rate = np.array([[2.0, 0.0, 4.0],
                         [3.0, 0.0, 5.0]])  # mol/m^3/s
    inputs = {"mass_frac": np.array([0.0, 1.0, 0.0])}

    out = dryer.material_balance(
        time=0.0, satur=satur.copy(), temp_gas=np.array([300.0, 305.0]),
        temp_sol=np.array([299.0, 304.0]), y_gas=y_gas.copy(), x_liq=x_liq.copy(),
        u_gas=np.zeros(2), dens_gas=np.array([1.2, 1.15]),
        dry_rate=dry_rate.copy(), inputs=inputs)
    dygas = np.asarray(out[1])  # (nodes, species)

    worst = 0.0
    for k in range(2):
        expected = (dry_rate[k, 0] * mw[0]) / (dry_rate[k, 2] * mw[2])
        denom = dygas[k, 2]
        if abs(denom) < 1e-300:
            return float("inf")
        got = dygas[k, 0] / denom
        worst = max(worst, abs(got - expected) / abs(expected))
    return float(worst)

```
</details>


### i21_c2: For a gas species in the pores, conservation requires the time derivative of its mass inventory per bed volume to equal its interphase mass source when convection is absent. The candidate's inventory derivative omits the changing gas-density term for this model.

**Statement.** Species mass is conserved across the liquid/gas interface. With no convection, the rate at which species i accumulates in the gas held in the pores (per unit bed volume) equals its mass evaporation rate N_i*MW_i, and a non-condensing species does not accumulate.

$$
\frac{\partial(\varepsilon_g\rho_g y_i)}{\partial t} = \rho_g\left(\varepsilon_g\frac{\partial y_i}{\partial t} - \phi\,y_i\frac{\partial S}{\partial t}\right) = N_i M_i,\quad \frac{\partial S}{\partial t} = -\frac{\sum_j N_j M_j}{\phi\,\rho_l},\quad \varepsilon_g=\phi(1-S)
$$

**Symbols.** epsilon_g: gas volume fraction of the bed [-]; phi: cake porosity [-]; S: liquid saturation [-]; rho_g: gas mass density [kg/m^3]; rho_l: liquid mass density [kg/m^3]; y_i: gas mass fraction [-]; N_i: molar drying rate [mol/(m^3 s)]; M_i: molecular weight [kg/mol]; t: time [s]

**Assumptions.**
- Convection is switched off (u_g = 0), so each node is a closed control volume exchanging mass only between liquid and gas.
- Gas density rho_g and liquid density rho_l are treated as constant over the instant considered, as the model treats them as given parameters.
- dS/dt comes from the liquid mass balance on a mass basis (independently derived expected value, not the code's output).
- Nitrogen is non-condensing (N = 0); water and ethanol are volatile.

**Code under test.** PharmaPy/Drying_Model.py: Drying.material_balance (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **wrong**, high confidence. The mass-inventory balance is physically appropriate, but the candidate substitutes a constant-density derivative, omitting \varepsilon_g y_i\,\partial\rho_g/\partial t. This is not an assumption made by the full model: the caller computes gas density from gas temperature and mass-weighted molecular weight, both of which evolve. Its expected closure therefore is not valid for the simulated model, even though it can expose errors in the gas source term.

**Problems noted.**
- The candidate's derivative formula omits the density-rate contribution even though Drying's caller recalculates density from temperature and composition.
- The comment that the model treats gas density as a given parameter is inaccurate for the full model; material_balance receives density, but its caller computes it from the evolving states.
- The check calculates an expected saturation derivative but does not compare it with out[0].

**Execution.** **rejects the fix** (violated after the fix). Pre: violation (53.3); post: violation (53.3).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena (2nd ed.), species mass balances with interphase transfer

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
ISSUE = 21
KIND = "balance_closure"
STATEMENT = ("Species mass is conserved across the liquid/gas interface. With no convection, the rate at "
             "which species i accumulates in the gas held in the pores (per unit bed volume) equals its "
             "mass evaporation rate N_i*MW_i, and a non-condensing species does not accumulate.")
EQUATION = r"\frac{\partial(\varepsilon_g\rho_g y_i)}{\partial t} = \rho_g\left(\varepsilon_g\frac{\partial y_i}{\partial t} - \phi\,y_i\frac{\partial S}{\partial t}\right) = N_i M_i,\quad \frac{\partial S}{\partial t} = -\frac{\sum_j N_j M_j}{\phi\,\rho_l},\quad \varepsilon_g=\phi(1-S)"
SYMBOLS = ("epsilon_g: gas volume fraction of the bed [-]; phi: cake porosity [-]; S: liquid saturation [-]; "
           "rho_g: gas mass density [kg/m^3]; rho_l: liquid mass density [kg/m^3]; y_i: gas mass fraction [-]; "
           "N_i: molar drying rate [mol/(m^3 s)]; M_i: molecular weight [kg/mol]; t: time [s]")
ASSUMPTIONS = [
    "Convection is switched off (u_g = 0), so each node is a closed control volume exchanging mass only between liquid and gas.",
    "Gas density rho_g and liquid density rho_l are treated as constant over the instant considered, as the model treats them as given parameters.",
    "dS/dt comes from the liquid mass balance on a mass basis (independently derived expected value, not the code's output).",
    "Nitrogen is non-condensing (N = 0); water and ethanol are volatile.",
]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena (2nd ed.), species mass balances with interphase transfer"
TOLERANCE = 1e-8  # purely algebraic evaluation; only floating-point round-off is expected


def residual() -> float:
    from types import SimpleNamespace
    import numpy as np
    from PharmaPy.Drying_Model import Drying

    mw_g = np.array([18.0, 28.0, 46.0])  # g/mol
    mw = mw_g / 1000.0  # kg/mol
    phi = 0.4
    rho_l = np.array([800.0, 900.0])
    rho_g = np.array([1.2, 1.15])

    dryer = Drying(number_nodes=2, supercrit_names=["nitrogen"])
    dryer.idx_volatiles = [0, 2]
    dryer.porosity = phi
    dryer.rho_liq = rho_l.copy()
    dryer.dz = np.ones(2) * 0.005
    dryer.Liquid_1 = SimpleNamespace(mw=mw_g.copy())
    dryer.Vapor_1 = SimpleNamespace(mw=mw_g.copy())

    satur = np.array([0.6, 0.3])
    y_gas = np.array([[0.02, 0.96, 0.02],
                      [0.03, 0.94, 0.03]])
    x_liq = np.array([[0.25, 0.75],
                      [0.40, 0.60]])
    dry_rate = np.array([[2.0, 0.0, 4.0],
                         [3.0, 0.0, 5.0]])  # mol/m^3/s
    inputs = {"mass_frac": np.array([0.01, 0.98, 0.01])}

    out = dryer.material_balance(
        time=0.0, satur=satur.copy(), temp_gas=np.array([300.0, 305.0]),
        temp_sol=np.array([299.0, 304.0]), y_gas=y_gas.copy(), x_liq=x_liq.copy(),
        u_gas=np.zeros(2), dens_gas=rho_g.copy(),
        dry_rate=dry_rate.copy(), inputs=inputs)
    dygas = np.asarray(out[1])

    mass_rate = dry_rate * mw  # kg/m^3/s
    worst = 0.0
    for k in range(2):
        eps_g = phi * (1.0 - satur[k])
        dS_exp = -mass_rate[k].sum() / (phi * rho_l[k])
        scale = max(np.abs(mass_rate[k]).max(), 1e-300)
        for i in range(3):
            gain = rho_g[k] * (eps_g * dygas[k, i] - phi * y_gas[k, i] * dS_exp)
            worst = max(worst, abs(gain - mass_rate[k, i]) / scale)
    return float(worst)

```
</details>


### i21_c3: With all other physical conditions, including gas density, held fixed, mass-based balances depend on the evaporation source through N_i M_i. The candidate changes molecular weights while assuming density is unchanged, but that relation is not physically required for this model's evolving gas state.

**Statement.** A mass-based material balance depends on the evaporation rates only through the mass rates N_i*MW_i. So two configurations with different molecular weights but identical mass evaporation rates (N_i scaled by MW_i^A/MW_i^B) must give identical dS/dt, dy_gas/dt and dx_liq/dt.

$$
N_i^B M_i^B = N_i^A M_i^A\ \forall i \;\Rightarrow\; \left(\tfrac{dS}{dt},\tfrac{\partial y_i}{\partial t},\tfrac{\partial x_i}{\partial t}\right)^B = \left(\tfrac{dS}{dt},\tfrac{\partial y_i}{\partial t},\tfrac{\partial x_i}{\partial t}\right)^A
$$

**Symbols.** N_i: molar drying rate [mol/(m^3 s)]; M_i: molecular weight [g/mol]; S: liquid saturation [-]; y_i: gas mass fraction [-]; x_i: liquid mass fraction [-]; A, B: the two configurations

**Assumptions.**
- All states (S, y_gas, x_liq) are mass based, so the molecular weight can enter only through the product N_i*M_i.
- Densities, porosity, saturation, compositions and gas velocity are identical in both configurations; only MW and N change.
- The non-condensing species has zero drying rate in both configurations.

**Code under test.** PharmaPy/Drying_Model.py: Drying.material_balance (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **wrong**, high confidence. The candidate calls material_balance directly and passes the same gas density to both configurations, which can isolate the source-term basis in that method. But the stated general physical relation is not valid for the full model under this molecular-weight change: the caller calculates gas density from temperature and mass-weighted molecular weight. With the same gas mass fractions and temperature, the two molecular-weight sets generally produce different density and therefore different material-balance outputs even for a correct mass-based implementation.

**Problems noted.**
- Changing molecular weights while holding gas mass fractions and temperature fixed generally changes the mixture molecular weight and gas density; the candidate hard-codes the same density in both runs.
- The test compares direct material_balance outputs, bypassing the caller that computes density from the evolving gas state.
- The output equality therefore depends on an artificial fixed-density convention not stated by the physical law.

**Execution.** **rejects the fix** (violated after the fix). Pre: violation (1); post: violation (3.87).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena (2nd ed.), mass vs. molar flux relation n_i = M_i N_i

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
ISSUE = 21
KIND = "metamorphic"
STATEMENT = ("A mass-based material balance depends on the evaporation rates only through the mass rates "
             "N_i*MW_i. So two configurations with different molecular weights but identical mass "
             "evaporation rates (N_i scaled by MW_i^A/MW_i^B) must give identical dS/dt, dy_gas/dt and "
             "dx_liq/dt.")
EQUATION = r"N_i^B M_i^B = N_i^A M_i^A\ \forall i \;\Rightarrow\; \left(\tfrac{dS}{dt},\tfrac{\partial y_i}{\partial t},\tfrac{\partial x_i}{\partial t}\right)^B = \left(\tfrac{dS}{dt},\tfrac{\partial y_i}{\partial t},\tfrac{\partial x_i}{\partial t}\right)^A"
SYMBOLS = ("N_i: molar drying rate [mol/(m^3 s)]; M_i: molecular weight [g/mol]; S: liquid saturation [-]; "
           "y_i: gas mass fraction [-]; x_i: liquid mass fraction [-]; A, B: the two configurations")
ASSUMPTIONS = [
    "All states (S, y_gas, x_liq) are mass based, so the molecular weight can enter only through the product N_i*M_i.",
    "Densities, porosity, saturation, compositions and gas velocity are identical in both configurations; only MW and N change.",
    "The non-condensing species has zero drying rate in both configurations.",
]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena (2nd ed.), mass vs. molar flux relation n_i = M_i N_i"
TOLERANCE = 1e-8  # purely algebraic evaluation; only floating-point round-off is expected


def residual() -> float:
    from types import SimpleNamespace
    import numpy as np
    from PharmaPy.Drying_Model import Drying

    def run(mw_g, dry_rate):
        dryer = Drying(number_nodes=2, supercrit_names=["nitrogen"])
        dryer.idx_volatiles = [0, 2]
        dryer.porosity = 0.4
        dryer.rho_liq = np.array([800.0, 900.0])
        dryer.dz = np.ones(2) * 0.005
        dryer.Liquid_1 = SimpleNamespace(mw=np.array(mw_g, dtype=float))
        dryer.Vapor_1 = SimpleNamespace(mw=np.array(mw_g, dtype=float))
        satur = np.array([0.6, 0.8])
        y_gas = np.array([[0.02, 0.96, 0.02],
                          [0.03, 0.94, 0.03]])
        x_liq = np.array([[0.25, 0.75],
                          [0.40, 0.60]])
        inputs = {"mass_frac": np.array([0.01, 0.98, 0.01])}
        out = dryer.material_balance(
            time=0.0, satur=satur, temp_gas=np.array([300.0, 305.0]),
            temp_sol=np.array([299.0, 304.0]), y_gas=y_gas, x_liq=x_liq,
            u_gas=np.zeros(2), dens_gas=np.array([1.2, 1.15]),
            dry_rate=np.array(dry_rate, dtype=float), inputs=inputs)
        return [np.asarray(o, dtype=float) for o in out]

    mw_a = np.array([18.0, 28.0, 46.0])
    mw_b = np.array([36.0, 28.0, 23.0])
    n_a = np.array([[2.0, 0.0, 4.0],
                    [3.0, 0.0, 5.0]])
    n_b = n_a * mw_a / mw_b  # identical mass rates: [1,0,8], [1.5,0,10]

    out_a = run(mw_a, n_a)
    out_b = run(mw_b, n_b)

    worst = 0.0
    for a, b in zip(out_a, out_b):
        scale = max(np.abs(a).max(), 1e-300)
        worst = max(worst, float(np.abs(a - b).max() / scale))
    return float(worst)

```
</details>


## #22: High: [Kinetics/Reactors] Heat of reaction uses unnormalized stoichiometry with normalized rates

Category: energy_balance · touched: `PharmaPy/Kinetics.py`, `PharmaPy/Reactors.py` · pre `032f8d4f27` → post `dac0a0bda3`


### i22_c1: Reaction heat must use an extent rate on the same stoichiometric basis as the heat of reaction. A unique species balance gives that extent rate when divided by its as-written stoichiometric coefficient.

**Statement.** The rate at which a batch reactor releases heat must equal minus the heat of reaction (per mole of reaction as written) times the extent rate. The extent rate comes from the species balances the reactor actually uses, via xi_i = (dC_j/dt) / nu_ij with the stoichiometric coefficients as written.

$$
\dot Q_{rxn} = -V\cdot 1000 \sum_i \Delta H_{rxn,i}(T)\,\dot\xi_i ,\qquad \dot\xi_i = \frac{1}{\nu_{ij^*}}\frac{dC_{j^*}}{dt}
$$

**Symbols.** Q_rxn: reaction heat source returned by BatchReactor.energy_balances (heat_prof, column 0) [W]; V: liquid volume [m^3] (1000 L/m^3 conversion); Delta H_rxn,i: heat of reaction i per mole of reaction as written [J/mol_rxn] (= delta_hrxn at T = tref_hrxn); xi_i: extent rate of reaction i per unit volume [mol_rxn/L/s]; nu_ij*: raw (as-written) stoichiometric coefficient of a species j* that takes part only in reaction i [-]; dC_j*/dt: species production rate from BatchReactor.material_balances [mol/L/s]

**Assumptions.**
- Well-mixed constant-volume liquid batch reactor
- delta_hrxn is defined per mole of reaction as written by the stoichiometric matrix (RxnKinetics docstring: J/mol_rxn)
- T equals tref_hrxn, so Kirchhoff's sensible-heat correction is exactly zero and Delta H = delta_hrxn
- Each reaction has a species that takes part in no other reaction, so its extent can be identified from the species balances
- Bath heat-transfer mode with zero U, so only the reaction heat term is involved

**Code under test.** Calls BatchReactor.material_balances to obtain species rates and BatchReactor.energy_balances with heat_prof=True to obtain the reaction heat source; these paths call RxnKinetics.get_rxn_rates and ThermoPhysicalManager.getHeatOfRxn. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The material balance maps each per-reaction rate through normalized stoichiometry, while the energy balance multiplies those rates by heat of reaction computed from the raw stoichiometry. Dividing the selected species rate by its raw coefficient independently recovers the as-written extent rate. Comparing the resulting heat with the energy source tests the basis mismatch at issue.

**Problems noted.**
- The selected species must truly be unique to its reaction; the supplied cases identify such species.
- The test assumes kinetic time units are seconds when interpreting the source as watts.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1.02); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Fogler, Elements of Chemical Reaction Engineering, energy balance for batch reactors (heat generation = -dH_rx * extent rate)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
ISSUE = 22
KIND = "balance_closure"
STATEMENT = ("The rate at which a batch reactor releases heat must equal minus the heat "
             "of reaction (per mole of reaction as written) times the extent rate. The "
             "extent rate comes from the species balances the reactor actually uses, "
             "via xi_i = (dC_j/dt) / nu_ij with the stoichiometric coefficients as written.")
EQUATION = r"\dot Q_{rxn} = -V\cdot 1000 \sum_i \Delta H_{rxn,i}(T)\,\dot\xi_i ,\qquad \dot\xi_i = \frac{1}{\nu_{ij^*}}\frac{dC_{j^*}}{dt}"
SYMBOLS = ("Q_rxn: reaction heat source returned by BatchReactor.energy_balances (heat_prof, column 0) [W]; "
           "V: liquid volume [m^3] (1000 L/m^3 conversion); "
           "Delta H_rxn,i: heat of reaction i per mole of reaction as written [J/mol_rxn] (= delta_hrxn at T = tref_hrxn); "
           "xi_i: extent rate of reaction i per unit volume [mol_rxn/L/s]; "
           "nu_ij*: raw (as-written) stoichiometric coefficient of a species j* that takes part only in reaction i [-]; "
           "dC_j*/dt: species production rate from BatchReactor.material_balances [mol/L/s]")
ASSUMPTIONS = [
    "Well-mixed constant-volume liquid batch reactor",
    "delta_hrxn is defined per mole of reaction as written by the stoichiometric matrix (RxnKinetics docstring: J/mol_rxn)",
    "T equals tref_hrxn, so Kirchhoff's sensible-heat correction is exactly zero and Delta H = delta_hrxn",
    "Each reaction has a species that takes part in no other reaction, so its extent can be identified from the species balances",
    "Bath heat-transfer mode with zero U, so only the reaction heat term is involved",
]
REFERENCE = "Fogler, Elements of Chemical Reaction Engineering, energy balance for batch reactors (heat generation = -dH_rx * extent rate)"
TOLERANCE = 1e-6  # purely algebraic evaluation; floating-point error is ~1e-14, a stoichiometric-basis bug gives O(1)


def residual() -> float:
    import numpy as np
    from PharmaPy.Kinetics import RxnKinetics
    from PharmaPy.Reactors import BatchReactor
    from PharmaPy.ThermoModule import ThermoPhysicalManager

    path = "tests/integration/data/pfr_test_pure_comp.json"  # species A, B, C, solv
    temp = 298.15
    vol = 2e-3  # m**3

    def build(stoich, partic, k, dh, mask, inert):
        kin = RxnKinetics(path, k_params=k, ea_params=[0.0] * len(k),
                          stoich_matrix=np.array(stoich, dtype=float),
                          partic_species=partic, delta_hrxn=dh,
                          tref_hrxn=temp)
        r = BatchReactor(isothermal=False, ht_mode='bath')
        r.Kinetics = kin
        liq = ThermoPhysicalManager(path)
        liq.mole_conc = np.zeros(len(liq.name_species))
        r.Liquid_1 = liq
        r.mask_species = np.array(mask)
        r.conc_inert = np.array(inert, dtype=float)
        r.u_ht = 0.0
        r.diam = 1.0
        r.area_base = 0.0
        return r

    cases = [
        # (stoich, partic, k, dH, mask, inert, conc, [(rxn, species idx, raw nu)])
        ([[-2.0, 1.0]], ['A', 'B'], [0.3], [-5.0e4],
         [True, True, False, False], [0.5, 10.0], [1.2, 0.4],
         [(0, 0, -2.0)]),
        ([[-1.0, 2.0]], ['A', 'B'], [0.3], [-5.0e4],
         [True, True, False, False], [0.5, 10.0], [1.2, 0.4],
         [(0, 0, -1.0)]),
        ([[-2.0, 1.0, 0.0], [0.0, -3.0, 1.0]], ['A', 'B', 'C'],
         [0.3, 0.05], [-5.0e4, -2.0e4],
         [True, True, True, False], [10.0], [1.2, 0.8, 0.1],
         [(0, 0, -2.0), (1, 2, 1.0)]),
    ]

    worst = 0.0
    for stoich, partic, k, dh, mask, inert, conc, ident in cases:
        r = build(stoich, partic, k, dh, mask, inert)
        conc = np.array(conc, dtype=float)
        dcdt = np.ravel(r.material_balances(0.0, conc, vol, temp, temp, None))
        xi = np.zeros(len(dh))
        for i_rxn, j_sp, nu in ident:
            xi[i_rxn] = dcdt[j_sp] / nu
        q_expected = -np.dot(np.array(dh), xi) * vol * 1000.0  # W

        hp = r.energy_balances(0.0, conc, vol, temp, temp, None,
                               heat_prof=True)
        q_code = float(np.ravel(np.asarray(hp)[0])[0])
        worst = max(worst, abs(q_code - q_expected) /
                    max(abs(q_expected), 1e-300))
    return float(worst)

```
</details>


### i22_c2: Rescaling every stoichiometric coefficient by a positive factor and scaling the reaction enthalpy by the same factor preserves the chemistry and the heat released per mole of reactant A consumed.

**Statement.** Rewriting a reaction equation with every stoichiometric coefficient multiplied by lambda, and its molar heat of reaction multiplied by lambda, describes the same chemistry. The heat released per mole of reactant consumed must therefore stay the same.

$$
\frac{\dot Q_{rxn}[\lambda\nu,\ \lambda\Delta H]}{-\dot n_A[\lambda\nu,\ \lambda\Delta H]} = \frac{\dot Q_{rxn}[\nu,\ \Delta H]}{-\dot n_A[\nu,\ \Delta H]}
$$

**Symbols.** Q_rxn: reaction heat source from BatchReactor.energy_balances (heat_prof, column 0) [W]; n_A dot: rate of change of moles of reactant A = V*1000*dC_A/dt from material_balances [mol/s]; nu: stoichiometric row as written [-]; lambda: positive scale factor [-]; Delta H: heat of reaction per mole of reaction as written [J/mol_rxn]

**Assumptions.**
- delta_hrxn is per mole of reaction as written, so scaling the equation by lambda scales Delta H by lambda
- Both forms use the same concentration dependence (reaction order fixed to 2 in A through params_f)
- T equals tref_hrxn, so Delta H(T) = delta_hrxn exactly
- Constant-volume liquid batch reactor; bath mode with zero heat transfer

**Code under test.** Builds related RxnKinetics inputs and compares BatchReactor.energy_balances heat sources against BatchReactor.material_balances consumption rates for A. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. Under the rewrite, the normalized stoichiometry leaves A's species rate unchanged, while the enthalpy per reaction as written scales with the equation. Therefore the physical heat per mole of A consumed is invariant. The reactor's energy source currently multiplies raw-basis enthalpy by normalized-basis rate, so this relation can expose the mismatch.

**Problems noted.**
- The check is only meaningful with a nonzero A consumption rate; its supplied concentration and rate parameters are intended to ensure one.
- The reaction order is deliberately fixed across the rewrites; changing kinetic orders with stoichiometric coefficients would change the modeled rate law.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (standard heat of reaction depends on how the equation is written, scaling with the stoichiometric numbers)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
ISSUE = 22
KIND = "metamorphic"
STATEMENT = ("Rewriting a reaction equation with every stoichiometric coefficient "
             "multiplied by lambda, and its molar heat of reaction multiplied by "
             "lambda, describes the same chemistry. The heat released per mole of "
             "reactant consumed must therefore stay the same.")
EQUATION = r"\frac{\dot Q_{rxn}[\lambda\nu,\ \lambda\Delta H]}{-\dot n_A[\lambda\nu,\ \lambda\Delta H]} = \frac{\dot Q_{rxn}[\nu,\ \Delta H]}{-\dot n_A[\nu,\ \Delta H]}"
SYMBOLS = ("Q_rxn: reaction heat source from BatchReactor.energy_balances (heat_prof, column 0) [W]; "
           "n_A dot: rate of change of moles of reactant A = V*1000*dC_A/dt from material_balances [mol/s]; "
           "nu: stoichiometric row as written [-]; lambda: positive scale factor [-]; "
           "Delta H: heat of reaction per mole of reaction as written [J/mol_rxn]")
ASSUMPTIONS = [
    "delta_hrxn is per mole of reaction as written, so scaling the equation by lambda scales Delta H by lambda",
    "Both forms use the same concentration dependence (reaction order fixed to 2 in A through params_f)",
    "T equals tref_hrxn, so Delta H(T) = delta_hrxn exactly",
    "Constant-volume liquid batch reactor; bath mode with zero heat transfer",
]
REFERENCE = "Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (standard heat of reaction depends on how the equation is written, scaling with the stoichiometric numbers)"
TOLERANCE = 1e-6  # algebraic; the bug gives a mismatch equal to the ratio of the first-reactant coefficients (factor 2)


def residual() -> float:
    import numpy as np
    from PharmaPy.Kinetics import RxnKinetics
    from PharmaPy.Reactors import BatchReactor
    from PharmaPy.ThermoModule import ThermoPhysicalManager

    path = "tests/integration/data/pfr_test_pure_comp.json"
    temp = 298.15
    vol = 1.5e-3
    conc = np.array([0.9, 0.3])
    dh_base = -6.0e4  # J per mole of reaction '2A --> B'

    def heat_per_mole_A(stoich_row, dh):
        kin = RxnKinetics(path, k_params=[0.2], ea_params=[0.0],
                          stoich_matrix=np.array([stoich_row], dtype=float),
                          partic_species=['A', 'B'], params_f=[2.0],
                          delta_hrxn=[dh], tref_hrxn=temp)
        r = BatchReactor(isothermal=False, ht_mode='bath')
        r.Kinetics = kin
        liq = ThermoPhysicalManager(path)
        liq.mole_conc = np.zeros(len(liq.name_species))
        r.Liquid_1 = liq
        r.mask_species = np.array([True, True, False, False])
        r.conc_inert = np.array([0.5, 10.0])
        r.u_ht = 0.0
        r.diam = 1.0
        r.area_base = 0.0

        dcdt = np.ravel(r.material_balances(0.0, conc, vol, temp, temp, None))
        dna_dt = dcdt[0] * vol * 1000.0
        hp = r.energy_balances(0.0, conc, vol, temp, temp, None,
                               heat_prof=True)
        q = float(np.ravel(np.asarray(hp)[0])[0])
        return q / (-dna_dt)

    # '2A --> B' (dH), 'A --> 0.5B' (dH/2), '4A --> 2B' (2 dH)
    ref = heat_per_mole_A([-2.0, 1.0], dh_base)
    alt_half = heat_per_mole_A([-1.0, 0.5], dh_base / 2)
    alt_double = heat_per_mole_A([-4.0, 2.0], dh_base * 2)

    denom = max(abs(ref), 1e-300)
    return float(max(abs(alt_half - ref), abs(alt_double - ref)) / denom)

```
</details>


### i22_c3: For an adiabatic, constant-volume liquid batch with additive ideal-mixture heat capacity, the sensible heat capacity times the temperature rate equals the negative reaction enthalpy source computed from as-written extent rates. Kirchhoff's law gives the temperature-dependent reaction enthalpy.

**Statement.** In an adiabatic constant-volume liquid batch reactor, the total heat capacity times dT/dt must equal minus the sum of the heats of reaction times the extent rates. The heats of reaction are corrected to T with Kirchhoff's law, and the extents are taken from the as-written stoichiometry and the reactor's own species balances.

$$
\Big(\sum_j C_j c_{p,j}(T)\Big)\frac{dT}{dt} = -\sum_i\Big[\Delta H^{\circ}_{i} + \int_{T_{ref}}^{T}\sum_j \nu_{ij} c_{p,j}(\tau)\,d\tau\Big]\dot\xi_i ,\quad \dot\xi_i=\frac{1}{\nu_{ij^*}}\frac{dC_{j^*}}{dt}
$$

**Symbols.** C_j: molar concentration of every liquid species including inerts/solvent [mol/L]; c_p,j(T): pure-liquid molar heat capacity from the database polynomial sum_k a_jk T^k [J/mol/K]; dT/dt: temperature derivative from BatchReactor.energy_balances [K/s]; Delta H°_i: heat of reaction i at T_ref per mole of reaction as written [J/mol_rxn]; nu_ij: as-written stoichiometric coefficient [-]; T_ref: tref_hrxn [K]; xi_i: extent rate per unit volume [mol_rxn/L/s]; dC_j*/dt: production rate from material_balances of a species in reaction i only [mol/L/s]

**Assumptions.**
- Adiabatic (bath mode with zero overall heat-transfer coefficient), constant volume, no shaft work
- Ideal liquid mixture: zero excess enthalpy, so the mixture heat capacity is sum_j n_j c_p,j
- Kirchhoff's law with the liquid c_p polynomials from the database, as-written stoichiometry
- delta_hrxn is per mole of reaction as written (J/mol_rxn)
- The 1000 L/m^3 factor converts mol/L times m^3 to mol, and it cancels on both sides

**Code under test.** Uses BatchReactor.material_balances to infer extents and BatchReactor.energy_balances for dT/dt; the latter calls ThermoPhysicalManager.getHeatOfRxn and RxnKinetics.get_rxn_rates. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The independently evaluated enthalpy correction integrates the database heat-capacity polynomials against raw stoichiometry, and the expected temperature rate uses the additive mixture heat capacity. The unique-species material rates recover raw-basis extents. The 10-point Gauss-Legendre rule integrates the supplied low-degree polynomials exactly up to floating-point rounding, so the tight algebraic comparison does not depend on matching a discretized integration convention.

**Problems noted.**
- The candidate assumes the database heat-capacity coefficients represent the same pure-component polynomial convention used by the thermodynamics module.
- The selected species must be unique to its reaction, as it is in the supplied cases.
- The check assumes kinetic time units are seconds for dT/dt to be reported in K/s.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1.03); post: pass (2.45e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Fogler, Elements of Chemical Reaction Engineering, energy balance for batch reactors; Smith, Van Ness & Abbott, Kirchhoff temperature dependence of heat of reaction

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
ISSUE = 22
KIND = "balance_closure"
STATEMENT = ("In an adiabatic constant-volume liquid batch reactor, the total heat "
             "capacity times dT/dt must equal minus the sum of the heats of reaction "
             "times the extent rates. The heats of reaction are corrected to T with "
             "Kirchhoff's law, and the extents are taken from the as-written "
             "stoichiometry and the reactor's own species balances.")
EQUATION = r"\Big(\sum_j C_j c_{p,j}(T)\Big)\frac{dT}{dt} = -\sum_i\Big[\Delta H^{\circ}_{i} + \int_{T_{ref}}^{T}\sum_j \nu_{ij} c_{p,j}(\tau)\,d\tau\Big]\dot\xi_i ,\quad \dot\xi_i=\frac{1}{\nu_{ij^*}}\frac{dC_{j^*}}{dt}"
SYMBOLS = ("C_j: molar concentration of every liquid species including inerts/solvent [mol/L]; "
           "c_p,j(T): pure-liquid molar heat capacity from the database polynomial sum_k a_jk T^k [J/mol/K]; "
           "dT/dt: temperature derivative from BatchReactor.energy_balances [K/s]; "
           "Delta H°_i: heat of reaction i at T_ref per mole of reaction as written [J/mol_rxn]; "
           "nu_ij: as-written stoichiometric coefficient [-]; T_ref: tref_hrxn [K]; "
           "xi_i: extent rate per unit volume [mol_rxn/L/s]; dC_j*/dt: production rate from material_balances of a species in reaction i only [mol/L/s]")
ASSUMPTIONS = [
    "Adiabatic (bath mode with zero overall heat-transfer coefficient), constant volume, no shaft work",
    "Ideal liquid mixture: zero excess enthalpy, so the mixture heat capacity is sum_j n_j c_p,j",
    "Kirchhoff's law with the liquid c_p polynomials from the database, as-written stoichiometry",
    "delta_hrxn is per mole of reaction as written (J/mol_rxn)",
    "The 1000 L/m^3 factor converts mol/L times m^3 to mol, and it cancels on both sides",
]
REFERENCE = "Fogler, Elements of Chemical Reaction Engineering, energy balance for batch reactors; Smith, Van Ness & Abbott, Kirchhoff temperature dependence of heat of reaction"
TOLERANCE = 1e-6  # Gauss-Legendre quadrature of a degree-4 polynomial is exact to round-off; the bug gives an O(1) error


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Kinetics import RxnKinetics
    from PharmaPy.Reactors import BatchReactor
    from PharmaPy.ThermoModule import ThermoPhysicalManager

    path = "tests/integration/data/pfr_test_pure_comp.json"
    with open(path) as f:
        db = json.load(f)
    names = list(db.keys())  # A, B, C, solv
    ncoef = max(len(db[n]["cp_liq"]) for n in names)
    cp_coef = np.zeros((len(names), ncoef))
    for j, n in enumerate(names):
        cp_coef[j, :len(db[n]["cp_liq"])] = db[n]["cp_liq"]

    def cp(tau):  # J/mol/K for each species
        return np.array([np.polyval(c[::-1], tau) for c in cp_coef])

    # Gauss-Legendre (exact for polynomials up to degree 19)
    gl_x, gl_w = np.polynomial.legendre.leggauss(10)

    def int_cp(t0, t1):
        mid, half = 0.5 * (t0 + t1), 0.5 * (t1 - t0)
        return half * sum(w * cp(mid + half * x) for x, w in zip(gl_x, gl_w))

    tref = 298.15
    vol = 2e-3

    cases = [
        # stoich over partic, partic, k, dH_ref, mask over db, inert conc, conc, T, identification
        ([[-2.0, 1.0]], ['A', 'B'], [0.3], [-5.0e4],
         [True, True, False, False], [0.5, 10.0], [1.2, 0.4], 320.0,
         [(0, 0, -2.0)]),
        ([[-2.0, 1.0, 0.0], [0.0, -3.0, 1.0]], ['A', 'B', 'C'],
         [0.3, 0.05], [-5.0e4, -2.0e4],
         [True, True, True, False], [10.0], [1.2, 0.8, 0.1], 335.0,
         [(0, 0, -2.0), (1, 2, 1.0)]),
    ]

    worst = 0.0
    for stoich, partic, k, dh, mask, inert, conc, temp, ident in cases:
        stoich = np.array(stoich, dtype=float)
        kin = RxnKinetics(path, k_params=k, ea_params=[0.0] * len(k),
                          stoich_matrix=stoich, partic_species=partic,
                          delta_hrxn=dh, tref_hrxn=tref)
        r = BatchReactor(isothermal=False, ht_mode='bath')
        r.Kinetics = kin
        liq = ThermoPhysicalManager(path)
        liq.mole_conc = np.zeros(len(liq.name_species))
        r.Liquid_1 = liq
        mask = np.array(mask)
        r.mask_species = mask
        r.conc_inert = np.array(inert, dtype=float)
        r.u_ht = 0.0
        r.diam = 1.0
        r.area_base = 0.0

        conc = np.array(conc, dtype=float)
        dcdt = np.ravel(r.material_balances(0.0, conc, vol, temp, temp, None))
        xi = np.zeros(len(dh))
        for i_rxn, j_sp, nu in ident:
            xi[i_rxn] = dcdt[j_sp] / nu

        # Kirchhoff: full stoichiometry over all db species (partic in db order)
        nu_full = np.zeros((len(dh), len(names)))
        for col, sp in enumerate(partic):
            nu_full[:, names.index(sp)] = stoich[:, col]
        dh_T = np.array(dh) + nu_full.dot(int_cp(tref, temp))

        conc_all = np.zeros(len(names))
        conc_all[mask] = conc
        conc_all[~mask] = np.array(inert, dtype=float)
        capacitance = vol * 1000.0 * np.dot(conc_all, cp(temp))  # J/K
        dtdt_expected = -np.dot(dh_T, xi) * vol * 1000.0 / capacitance

        dtdt_code = float(np.ravel(r.energy_balances(
            0.0, conc, vol, temp, temp, None, heat_prof=False))[0])
        worst = max(worst, abs(dtdt_code - dtdt_expected) /
                    max(abs(dtdt_expected), 1e-300))
    return float(worst)

```
</details>


## #24: High: [Drying] Condensed-phase energy balance doubles latent heat

Category: energy_balance · touched: `PharmaPy/Drying_Model.py` · pre `18442e9c16` → post `660919eb5b`


### i24_c1: If heat transfer into the condensed phase equals the latent-heat removal rate, with no other condensed-phase heat source or sink, its temperature is stationary.

**Statement.** Wet-bulb steady state: when the convective heat delivered to the condensed (solid+liquid) phase exactly equals the latent heat taken away by evaporation (each evaporated kg carries its latent heat away once), the condensed-phase temperature is stationary.

$$
h\,a_V\,(T_g - T_c) = \sum_{i\in vol}\dot m_i\,\Delta H_{vap,i}(T_c)\;\Longrightarrow\;\frac{dT_c}{dt}=0
$$

**Symbols.** h: gas-to-solid heat transfer coefficient [W/m^2/K]; a_V: specific interfacial area [m^2/m^3]; T_g: gas temperature [K]; T_c: condensed-phase temperature [K]; \dot m_i: mass drying rate of volatile i per bed volume [kg/m^3/s]; \Delta H_{vap,i}: mass latent heat of vaporization of i [J/kg]; t: time [s]

**Assumptions.**
- Condensed-phase energy balance: (rho c)_eff dT_c/dt = h a_V (T_g - T_c) - sum_i mdot_i dH_vap,i - heat loss
- Heat loss from the condensed phase is zero (as hard-coded in the model)
- Latent heat returned by getHeatVaporization (mass basis) is the full enthalpy of vaporization
- Sensible heat carried by the vapour leaving the condensed phase is neglected (model assumption)
- Residual is normalised by the evaporative-only cooling rate (h = 0), so the heat capacity cancels

**Code under test.** PharmaPy.Drying_Model.Drying.energy_balance (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The candidate sets the heat-transfer term to q and compares the resulting condensed temperature derivative with the zero required by the balance. With the current factor of 2, the derivative is -q divided by the condensed heat capacity, so the returned ratio is 0.5 and fails a zero-residual check. With a single latent-heat factor, the derivative is zero. The ratio is unconventional but is a meaningful normalized residual for this nonzero evaporation case.

**Problems noted.**
- The comment claiming the current bug gives residual 1 is inaccurate: this residual is 0.5 for the stated inputs because it divides the remaining cooling by the no-transfer cooling rate.
- The heat-transfer coefficient and interfacial area are supplied as model attributes; the check assumes their product gives the same volumetric heat-transfer term used by energy_balance.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.5); post: pass (6.44e-14).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena (wet-bulb / simultaneous heat and mass transfer)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
import numpy as np

ISSUE = 24
KIND = "balance_closure"
STATEMENT = ("Wet-bulb steady state: when the convective heat delivered to the condensed "
             "(solid+liquid) phase exactly equals the latent heat taken away by evaporation "
             "(each evaporated kg carries its latent heat away once), the condensed-phase "
             "temperature is stationary.")
EQUATION = r"h\,a_V\,(T_g - T_c) = \sum_{i\in vol}\dot m_i\,\Delta H_{vap,i}(T_c)\;\Longrightarrow\;\frac{dT_c}{dt}=0"
SYMBOLS = ("h: gas-to-solid heat transfer coefficient [W/m^2/K]; a_V: specific interfacial area [m^2/m^3]; "
           "T_g: gas temperature [K]; T_c: condensed-phase temperature [K]; "
           "\\dot m_i: mass drying rate of volatile i per bed volume [kg/m^3/s]; "
           "\\Delta H_{vap,i}: mass latent heat of vaporization of i [J/kg]; t: time [s]")
ASSUMPTIONS = [
    "Condensed-phase energy balance: (rho c)_eff dT_c/dt = h a_V (T_g - T_c) - sum_i mdot_i dH_vap,i - heat loss",
    "Heat loss from the condensed phase is zero (as hard-coded in the model)",
    "Latent heat returned by getHeatVaporization (mass basis) is the full enthalpy of vaporization",
    "Sensible heat carried by the vapour leaving the condensed phase is neglected (model assumption)",
    "Residual is normalised by the evaporative-only cooling rate (h = 0), so the heat capacity cancels",
]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena (wet-bulb / simultaneous heat and mass transfer)"
# Pure algebra on a single RHS evaluation with O(1) numbers: round-off ~1e-14.
# The doubled latent heat gives residual = 1, so 1e-6 cleanly separates the cases.
TOLERANCE = 1e-6


def _import_drying():
    import sys
    from types import ModuleType
    try:
        from PharmaPy import Drying_Model
        return Drying_Model
    except ModuleNotFoundError as exc:
        if exc.name is None or not exc.name.startswith("assimulo"):
            raise
    assimulo = ModuleType("assimulo")
    problem = ModuleType("assimulo.problem")
    solvers = ModuleType("assimulo.solvers")
    exception = ModuleType("assimulo.exception")

    class _EP:
        def __init__(self, *a, **k):
            pass
    problem.Explicit_Problem = _EP
    solvers.CVode = object
    exception.TerminateSimulation = Exception
    sys.modules.setdefault("assimulo", assimulo)
    sys.modules.setdefault("assimulo.problem", problem)
    sys.modules.setdefault("assimulo.solvers", solvers)
    sys.modules.setdefault("assimulo.exception", exception)
    from PharmaPy import Drying_Model
    return Drying_Model


def _make_dryer(dm, h, a_v, lat):
    from types import SimpleNamespace
    d = dm.Drying(number_nodes=3, supercrit_names=["nitrogen"])
    d.idx_volatiles = [0, 2]
    d.idx_supercrit = np.array([1])
    d.num_volatiles = 2
    d.porosity = 0.4                    # [-]
    d.rho_sol = 1300.0                  # [kg/m^3]
    d.cp_sol = 1100.0                   # [J/kg/K]
    d.h_T_j = h                         # [W/m^2/K]
    d.a_V = a_v                         # [m^2/m^3]
    d.dz = np.full(3, 0.01)             # [m]
    d.rho_liq = np.array([800.0, 820.0, 840.0])  # [kg/m^3]
    d.Liquid_1 = SimpleNamespace(
        num_species=3, mw=np.array([46.07, 28.01, 18.02]),
        rho_liq=np.array([789.0, 808.0, 997.0]),
        getCp=lambda temp, mass_frac, basis: np.full(np.size(temp), 2400.0))
    d.Vapor_1 = SimpleNamespace(
        mw=np.array([46.07, 28.01, 18.02]),
        getCp=lambda temp, mass_frac, basis: np.full(np.size(temp), 1100.0),
        # subcritical (volatile) species only, as Phases.getHeatVaporization does
        getHeatVaporization=lambda temp, basis: np.tile(lat, (np.size(temp), 1)))
    return d


def residual() -> float:
    dm = _import_drying()
    lat = np.array([0.85e6, 2.26e6])                  # [J/kg]
    dry = np.array([[1.0e-3, 0.0, 2.0e-3],
                    [0.5e-3, 0.0, 1.0e-3],
                    [2.0e-3, 0.0, 0.3e-3]])           # [kg/m^3/s]
    q_evap = dry[:, 0] * lat[0] + dry[:, 2] * lat[1]  # [W/m^3]
    satur = np.array([0.5, 0.6, 0.4])
    y_gas = np.array([[0.05, 0.9, 0.05]] * 3)
    x_liq = np.array([[0.6, 0.4]] * 3)
    t_c = np.array([300.0, 302.0, 304.0])
    u_gas = np.zeros(3)
    rho_gas = np.full(3, 1.2)
    inputs = {"temp": 330.0, "mass_frac": np.array([0.0, 1.0, 0.0])}

    h, a_v = 10.0, 1000.0
    # Case A: no heat transfer -> pure evaporative cooling rate
    dA = _make_dryer(dm, 0.0, a_v, lat)
    _, dTa = dA.energy_balance(0.0, t_c + 10.0, t_c.copy(), satur.copy(), y_gas,
                               x_liq, u_gas, rho_gas, dry, inputs)
    # Case B: gas temperature at wet-bulb offset
    t_g = t_c + q_evap / (h * a_v)
    dB = _make_dryer(dm, h, a_v, lat)
    _, dTb = dB.energy_balance(0.0, t_g, t_c.copy(), satur.copy(), y_gas,
                               x_liq, u_gas, rho_gas, dry, inputs)
    dTa = np.asarray(dTa, float)
    dTb = np.asarray(dTb, float)
    return float(np.max(np.abs(dTb) / np.maximum(np.abs(dTa), 1e-300)))

```
</details>


### i24_c2: With no heat transfer or heat loss, the condensed-phase sensible-energy change balances the latent heat carried away by evaporation, counted once.

**Statement.** With no heat transfer and no heat loss, the rate of enthalpy loss of the condensed phase (heat capacity times cooling rate) equals the drying mass flux times the latent heat of vaporization, counted once.

$$
\left[(1-\varepsilon)\rho_s c_{p,s} + \varepsilon S \rho_l c_{p,l}\right]\frac{dT_c}{dt} = -\sum_{i\in vol}\dot m_i\,\Delta H_{vap,i}
$$

**Symbols.** \varepsilon: cake porosity [-]; \rho_s: solid density [kg/m^3]; c_{p,s}: solid heat capacity [J/kg/K]; S: liquid saturation [-]; \rho_l: liquid density [kg/m^3]; c_{p,l}: liquid mass heat capacity [J/kg/K]; T_c: condensed-phase temperature [K]; t: time [s]; \dot m_i: mass drying rate of volatile i per bed volume [kg/m^3/s]; \Delta H_{vap,i}: mass latent heat of i [J/kg]

**Assumptions.**
- Solid and pore liquid share one temperature T_c (local thermal equilibrium in the condensed phase)
- Condensed-phase heat capacity per bed volume is the volume-weighted sum of solid and liquid contributions
- Heat transfer from gas (h_T_j = 0) and heat loss are zero, isolating evaporative cooling
- Latent heat from getHeatVaporization (mass basis) is the full enthalpy of vaporization
- Sensible heat of the leaving vapour is neglected

**Code under test.** PharmaPy.Drying_Model.Drying.energy_balance (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The expected latent rate is calculated directly from the supplied drying fluxes and latent heats, independently of energy_balance. Its heat-capacity expression matches the balance denominator in the source. With the current doubled term, the computed left side is -2q while the expected right side is -q, giving a unit normalized residual; a single latent-heat term closes the check.

**Problems noted.**
- The check assumes the mocked heat capacities and liquid densities are the same values energy_balance uses, which its setup explicitly supplies.
- The chosen fluxes and latent heats are positive, so the normalization denominator is nonzero.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1); post: pass (1.69e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Mujumdar (ed.), Handbook of Industrial Drying (condensed-phase energy balance during drying)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
import numpy as np

ISSUE = 24
KIND = "balance_closure"
STATEMENT = ("With no heat transfer and no heat loss, the rate of enthalpy loss of the condensed "
             "phase (heat capacity times cooling rate) equals the drying mass flux times the "
             "latent heat of vaporization, counted once.")
EQUATION = r"\left[(1-\varepsilon)\rho_s c_{p,s} + \varepsilon S \rho_l c_{p,l}\right]\frac{dT_c}{dt} = -\sum_{i\in vol}\dot m_i\,\Delta H_{vap,i}"
SYMBOLS = ("\\varepsilon: cake porosity [-]; \\rho_s: solid density [kg/m^3]; c_{p,s}: solid heat capacity [J/kg/K]; "
           "S: liquid saturation [-]; \\rho_l: liquid density [kg/m^3]; c_{p,l}: liquid mass heat capacity [J/kg/K]; "
           "T_c: condensed-phase temperature [K]; t: time [s]; \\dot m_i: mass drying rate of volatile i "
           "per bed volume [kg/m^3/s]; \\Delta H_{vap,i}: mass latent heat of i [J/kg]")
ASSUMPTIONS = [
    "Solid and pore liquid share one temperature T_c (local thermal equilibrium in the condensed phase)",
    "Condensed-phase heat capacity per bed volume is the volume-weighted sum of solid and liquid contributions",
    "Heat transfer from gas (h_T_j = 0) and heat loss are zero, isolating evaporative cooling",
    "Latent heat from getHeatVaporization (mass basis) is the full enthalpy of vaporization",
    "Sensible heat of the leaving vapour is neglected",
]
REFERENCE = "Mujumdar (ed.), Handbook of Industrial Drying (condensed-phase energy balance during drying)"
# Single algebraic RHS evaluation; round-off ~1e-14. Bug gives residual = 1.
TOLERANCE = 1e-6


def _import_drying():
    import sys
    from types import ModuleType
    try:
        from PharmaPy import Drying_Model
        return Drying_Model
    except ModuleNotFoundError as exc:
        if exc.name is None or not exc.name.startswith("assimulo"):
            raise
    assimulo = ModuleType("assimulo")
    problem = ModuleType("assimulo.problem")
    solvers = ModuleType("assimulo.solvers")
    exception = ModuleType("assimulo.exception")

    class _EP:
        def __init__(self, *a, **k):
            pass
    problem.Explicit_Problem = _EP
    solvers.CVode = object
    exception.TerminateSimulation = Exception
    sys.modules.setdefault("assimulo", assimulo)
    sys.modules.setdefault("assimulo.problem", problem)
    sys.modules.setdefault("assimulo.solvers", solvers)
    sys.modules.setdefault("assimulo.exception", exception)
    from PharmaPy import Drying_Model
    return Drying_Model


def residual() -> float:
    from types import SimpleNamespace
    dm = _import_drying()

    eps_p, rho_s, cp_s = 0.4, 1300.0, 1100.0
    rho_l = np.array([800.0, 820.0, 840.0])
    cp_l = 2400.0
    lat = np.array([0.85e6, 2.26e6])

    d = dm.Drying(number_nodes=3, supercrit_names=["nitrogen"])
    d.idx_volatiles = [0, 2]
    d.idx_supercrit = np.array([1])
    d.num_volatiles = 2
    d.porosity = eps_p
    d.rho_sol = rho_s
    d.cp_sol = cp_s
    d.h_T_j = 0.0
    d.a_V = 1000.0
    d.dz = np.full(3, 0.01)
    d.rho_liq = rho_l.copy()
    d.Liquid_1 = SimpleNamespace(
        num_species=3, mw=np.array([46.07, 28.01, 18.02]),
        rho_liq=np.array([789.0, 808.0, 997.0]),
        getCp=lambda temp, mass_frac, basis: np.full(np.size(temp), cp_l))
    d.Vapor_1 = SimpleNamespace(
        mw=np.array([46.07, 28.01, 18.02]),
        getCp=lambda temp, mass_frac, basis: np.full(np.size(temp), 1100.0),
        getHeatVaporization=lambda temp, basis: np.tile(lat, (np.size(temp), 1)))

    dry = np.array([[1.0e-3, 0.0, 2.0e-3],
                    [0.5e-3, 0.0, 1.0e-3],
                    [2.0e-3, 0.0, 0.3e-3]])
    satur = np.array([0.5, 0.6, 0.4])
    y_gas = np.array([[0.05, 0.9, 0.05]] * 3)
    x_liq = np.array([[0.6, 0.4]] * 3)
    t_c = np.array([300.0, 302.0, 304.0])
    inputs = {"temp": 330.0, "mass_frac": np.array([0.0, 1.0, 0.0])}

    _, dTc = d.energy_balance(0.0, t_c + 10.0, t_c.copy(), satur.copy(), y_gas,
                              x_liq, np.zeros(3), np.full(3, 1.2), dry, inputs)

    cap = (1 - eps_p) * rho_s * cp_s + eps_p * satur * rho_l * cp_l   # [J/m^3/K]
    q_evap = dry[:, 0] * lat[0] + dry[:, 2] * lat[1]                   # [W/m^3]
    lhs = cap * np.asarray(dTc, float)
    return float(np.max(np.abs(lhs + q_evap) / np.abs(q_evap)))

```
</details>


### i24_c3: The condensed-phase sensible-energy change balances latent heat associated with the loss of volatile liquid from the condensed phase.

**Statement.** Coupled mass-energy closure: the condensed-phase enthalpy loss rate (h = 0) equals the sum over volatiles of the liquid-species mass loss rate, as given by the model's own material balance, times each species' latent heat.

$$
C_c\frac{dT_c}{dt} = \sum_{i\in vol}\Delta H_{vap,i}\,\varepsilon\rho_l\left(S\frac{dx_i}{dt}+x_i\frac{dS}{dt}\right),\quad C_c=(1-\varepsilon)\rho_s c_{p,s}+\varepsilon S\rho_l c_{p,l}
$$

**Symbols.** C_c: condensed-phase heat capacity per bed volume [J/m^3/K]; T_c: condensed temperature [K]; \Delta H_{vap,i}: mass latent heat of volatile i [J/kg]; \varepsilon: porosity [-]; \rho_l: liquid density [kg/m^3]; S: saturation [-]; x_i: liquid mass fraction of i [-]; \rho_s, c_{p,s}: solid density [kg/m^3] and heat capacity [J/kg/K]; c_{p,l}: liquid heat capacity [J/kg/K]; t: time [s]

**Assumptions.**
- Liquid inventory of species i per bed volume is epsilon*S*rho_l*x_i with rho_l treated constant over the step (as in the model's material balance)
- Every kg of liquid lost from the condensed phase leaves as vapour, removing its full latent heat once
- No gas-to-solid heat transfer (h_T_j = 0) and no heat loss
- Solid and liquid share one temperature; sensible heat of the leaving vapour neglected

**Code under test.** PharmaPy.Drying_Model.Drying.material_balance and PharmaPy.Drying_Model.Drying.energy_balance (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **vacuous**, medium confidence. The energy side does exercise the changed balance and would detect the doubled latent term for this setup. But the candidate derives its expected mass-loss rate by calling the model's own material_balance on the same input, then reconstructing the species inventory derivative. That makes the oracle depend on an implementation path instead of independently establishing the expected rate from the supplied drying fluxes. It can therefore conceal a shared or coordinated material-balance error, so it is not a suitable independent acceptance check.

**Problems noted.**
- The expected latent rate is computed using d.material_balance, which is part of the implementation under test; use the supplied dry rates directly or an independent mass-balance oracle.
- The rate reconstruction assumes fixed liquid density and the stated inventory formula.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1); post: pass (2.09e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Mujumdar (ed.), Handbook of Industrial Drying (coupled heat and mass balances in drying)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
import numpy as np

ISSUE = 24
KIND = "balance_closure"
STATEMENT = ("Coupled mass-energy closure: the condensed-phase enthalpy loss rate (h = 0) equals the "
             "sum over volatiles of the liquid-species mass loss rate, as given by the model's own "
             "material balance, times each species' latent heat.")
EQUATION = r"C_c\frac{dT_c}{dt} = \sum_{i\in vol}\Delta H_{vap,i}\,\varepsilon\rho_l\left(S\frac{dx_i}{dt}+x_i\frac{dS}{dt}\right),\quad C_c=(1-\varepsilon)\rho_s c_{p,s}+\varepsilon S\rho_l c_{p,l}"
SYMBOLS = ("C_c: condensed-phase heat capacity per bed volume [J/m^3/K]; T_c: condensed temperature [K]; "
           "\\Delta H_{vap,i}: mass latent heat of volatile i [J/kg]; \\varepsilon: porosity [-]; "
           "\\rho_l: liquid density [kg/m^3]; S: saturation [-]; x_i: liquid mass fraction of i [-]; "
           "\\rho_s, c_{p,s}: solid density [kg/m^3] and heat capacity [J/kg/K]; c_{p,l}: liquid heat capacity [J/kg/K]; t: time [s]")
ASSUMPTIONS = [
    "Liquid inventory of species i per bed volume is epsilon*S*rho_l*x_i with rho_l treated constant over the step (as in the model's material balance)",
    "Every kg of liquid lost from the condensed phase leaves as vapour, removing its full latent heat once",
    "No gas-to-solid heat transfer (h_T_j = 0) and no heat loss",
    "Solid and liquid share one temperature; sensible heat of the leaving vapour neglected",
]
REFERENCE = "Mujumdar (ed.), Handbook of Industrial Drying (coupled heat and mass balances in drying)"
# Two algebraic RHS evaluations (material and energy); round-off ~1e-13. Bug gives residual = 1.
TOLERANCE = 1e-6


def _import_drying():
    import sys
    from types import ModuleType
    try:
        from PharmaPy import Drying_Model
        return Drying_Model
    except ModuleNotFoundError as exc:
        if exc.name is None or not exc.name.startswith("assimulo"):
            raise
    assimulo = ModuleType("assimulo")
    problem = ModuleType("assimulo.problem")
    solvers = ModuleType("assimulo.solvers")
    exception = ModuleType("assimulo.exception")

    class _EP:
        def __init__(self, *a, **k):
            pass
    problem.Explicit_Problem = _EP
    solvers.CVode = object
    exception.TerminateSimulation = Exception
    sys.modules.setdefault("assimulo", assimulo)
    sys.modules.setdefault("assimulo.problem", problem)
    sys.modules.setdefault("assimulo.solvers", solvers)
    sys.modules.setdefault("assimulo.exception", exception)
    from PharmaPy import Drying_Model
    return Drying_Model


def residual() -> float:
    from types import SimpleNamespace
    dm = _import_drying()

    eps_p, rho_s, cp_s = 0.35, 1250.0, 900.0
    rho_l = np.array([790.0, 850.0, 910.0])
    cp_l = 2600.0
    lat = np.array([0.85e6, 2.26e6])

    d = dm.Drying(number_nodes=3, supercrit_names=["nitrogen"])
    d.idx_volatiles = [0, 2]
    d.idx_supercrit = np.array([1])
    d.num_volatiles = 2
    d.porosity = eps_p
    d.rho_sol = rho_s
    d.cp_sol = cp_s
    d.h_T_j = 0.0
    d.a_V = 500.0
    d.dz = np.full(3, 0.01)
    d.rho_liq = rho_l.copy()
    d.Liquid_1 = SimpleNamespace(
        num_species=3, mw=np.array([46.07, 28.01, 18.02]),
        rho_liq=np.array([789.0, 808.0, 997.0]),
        getCp=lambda temp, mass_frac, basis: np.full(np.size(temp), cp_l))
    d.Vapor_1 = SimpleNamespace(
        mw=np.array([46.07, 28.01, 18.02]),
        getCp=lambda temp, mass_frac, basis: np.full(np.size(temp), 1050.0),
        getHeatVaporization=lambda temp, basis: np.tile(lat, (np.size(temp), 1)))

    dry = np.array([[1.5e-3, 0.0, 0.4e-3],
                    [0.2e-3, 0.0, 2.5e-3],
                    [0.9e-3, 0.0, 0.9e-3]])
    satur = np.array([0.55, 0.45, 0.7])
    y_gas = np.array([[0.04, 0.92, 0.04]] * 3)
    x_liq = np.array([[0.3, 0.7], [0.5, 0.5], [0.8, 0.2]])
    t_c = np.array([299.0, 303.0, 306.0])
    inputs = {"temp": 330.0, "mass_frac": np.array([0.0, 1.0, 0.0])}

    dS, _, dx = d.material_balance(0.0, satur.copy(), t_c + 10.0, t_c.copy(),
                                   y_gas.copy(), x_liq.copy(), np.zeros(3),
                                   np.full(3, 1.2), dry, inputs)
    dS = np.asarray(dS, float)
    dx = np.asarray(dx, float)          # (nodes, n_vol)
    # liquid-species mass loss rate per bed volume [kg/m^3/s] (positive = lost)
    loss = -eps_p * rho_l[:, None] * (satur[:, None] * dx + x_liq * dS[:, None])
    q_from_mass = (loss * lat[None, :]).sum(axis=1)                    # [W/m^3]

    _, dTc = d.energy_balance(0.0, t_c + 10.0, t_c.copy(), satur.copy(), y_gas,
                              x_liq, np.zeros(3), np.full(3, 1.2), dry, inputs)
    cap = (1 - eps_p) * rho_s * cp_s + eps_p * satur * rho_l * cp_l
    lhs = cap * np.asarray(dTc, float)
    return float(np.max(np.abs(lhs + q_from_mass) / np.abs(q_from_mass)))

```
</details>


## #25: High: [Containers] Mixer slurry energy balance weights liquid enthalpy by total slurry Cp

Category: energy_balance · touched: `PharmaPy/Containers.py` · pre `80ab0ec07c` → post `e7fd0eb331`


### i25_c1: For adiabatic mixing with conserved phase masses and constant phase heat capacities, total inlet sensible enthalpy equals outlet sensible enthalpy when each phase enthalpy is weighted by its mass.

**Statement.** For adiabatic batch mixing of slurries, the outlet temperature returned by Mixer.energy_balance must satisfy the first law: total inlet enthalpy, weighted by each inlet's total (liquid + solid) mass, equals the enthalpy of the combined slurry mass at T_out.

$$
\sum_i \left(m_{L,i} c_{p,L} + m_{S,i} c_{p,S}\right)(T_i - T_{ref}) = \left(\sum_i m_{L,i} c_{p,L} + \sum_i m_{S,i} c_{p,S}\right)(T_{out} - T_{ref})
$$

**Symbols.** m_{L,i}: liquid mass of inlet i [kg]; m_{S,i}: solid mass of inlet i [kg]; c_{p,L}, c_{p,S}: constant specific heats of liquid and solid [J/(kg K)]; T_i: inlet temperature [K]; T_out: adiabatic mixing temperature [K]; T_ref: enthalpy reference temperature [K] (cancels out)

**Assumptions.**
- Adiabatic, isobaric batch mixing with no shaft work, reaction, dissolution or crystallization
- Phase specific heats are constant, so phase enthalpies are h = cp (T - T_ref)
- Slurry specific enthalpy is per kg of TOTAL slurry: h = (m_L h_L + m_S h_S)/(m_L + m_S)
- Liquid and solid masses are conserved through the mixer

**Code under test.** Calls PharmaPy.Containers.Mixer.energy_balance with synthetic slurry inlets and outlet. Its expected temperature is derived independently from the phase heat-capacity balance. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The test uses different liquid and solid heat capacities and unequal solid loadings, so weighting each slurry-specific enthalpy by liquid mass alone gives a different result from the independently calculated total phase enthalpy balance. The stub enthalpy contract matches the stated total-slurry basis, and the call exercises the changed Mixer function.

**Problems noted.**
- The synthetic stubs isolate Mixer.energy_balance and do not verify the native MixedPhases.getEnthalpy implementation.
- The asserted balance applies under the listed constant-property, no-phase-change assumptions.

**Execution.** crashes after the fix. Pre: violation (0.17); post: error (TypeError: Mixer.energy_balance supports Slurry and Cake solids-bearing inlets; got _SlurryStub.).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Felder & Rousseau, Elementary Principles of Chemical Processes (closed-system energy balance, adiabatic mixing)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
import numpy as np

ISSUE = 25
KIND = "balance_closure"
STATEMENT = ("For adiabatic batch mixing of slurries, the outlet temperature "
             "returned by Mixer.energy_balance must satisfy the first law: total "
             "inlet enthalpy, weighted by each inlet's total (liquid + solid) "
             "mass, equals the enthalpy of the combined slurry mass at T_out.")
EQUATION = (r"\sum_i \left(m_{L,i} c_{p,L} + m_{S,i} c_{p,S}\right)(T_i - T_{ref})"
            r" = \left(\sum_i m_{L,i} c_{p,L} + \sum_i m_{S,i} c_{p,S}\right)"
            r"(T_{out} - T_{ref})")
SYMBOLS = ("m_{L,i}: liquid mass of inlet i [kg]; m_{S,i}: solid mass of inlet i [kg]; "
           "c_{p,L}, c_{p,S}: constant specific heats of liquid and solid [J/(kg K)]; "
           "T_i: inlet temperature [K]; T_out: adiabatic mixing temperature [K]; "
           "T_ref: enthalpy reference temperature [K] (cancels out)")
ASSUMPTIONS = [
    "Adiabatic, isobaric batch mixing with no shaft work, reaction, dissolution or crystallization",
    "Phase specific heats are constant, so phase enthalpies are h = cp (T - T_ref)",
    "Slurry specific enthalpy is per kg of TOTAL slurry: h = (m_L h_L + m_S h_S)/(m_L + m_S)",
    "Liquid and solid masses are conserved through the mixer",
]
REFERENCE = ("Felder & Rousseau, Elementary Principles of Chemical Processes "
             "(closed-system energy balance, adiabatic mixing)")
# The balance is linear in T, so the secant solver converges to round-off. The default
# scipy newton tol is 1.48e-8 K, which is 1e-10 when divided by the 60 K spread. The bug
# moves T_out by about 8 K here (residual about 0.14).
TOLERANCE = 1e-6

CP_L = 4000.0  # J/kg/K
CP_S = 1000.0  # J/kg/K
RHO_L = 1000.0  # kg/m3
RHO_S = 1500.0  # kg/m3
TREF = 298.15


class _Phase:
    def __init__(self, cp, mass, rho, temp):
        self.cp = cp
        self.mass = mass
        self.mass_flow = mass
        self.rho = rho
        self.temp = temp
        self.vol = mass / rho
        self.mass_frac = np.array([0.5, 0.5])
        self.distrib = np.ones(3)
        self.x_distrib = np.array([10.0, 20.0, 30.0])

    def getEnthalpy(self, temp=None, temp_ref=TREF, *args, **kwargs):
        t = self.temp if temp is None else temp
        return self.cp * (np.asarray(t, dtype=float) - temp_ref)

    def getCp(self, *args, **kwargs):
        return self.cp

    def getDensity(self, *args, **kwargs):
        return self.rho


class _SlurryStub:
    """Slurry whose getEnthalpy is per kg of total slurry (liquid + solid)."""
    def __init__(self, m_liq, m_sol, temp):
        self.Liquid_1 = _Phase(CP_L, m_liq, RHO_L, temp)
        self.Solid_1 = _Phase(CP_S, m_sol, RHO_S, temp)
        self.Phases = [self.Liquid_1, self.Solid_1]
        self.temp = temp
        self.mass_slurry = m_liq + m_sol
        self.vol = m_liq / RHO_L + m_sol / RHO_S
        self.mass_frac = self.Liquid_1.mass_frac
        self.y_upstream = None
        self.name_species = ['a', 'b']
        self.num_species = 2

    def getEnthalpy(self, temp=None, *args, volumetric=False, **kwargs):
        kw = {}
        if 'temp_ref' in kwargs:
            kw['temp_ref'] = kwargs['temp_ref']
        mL, mS = self.Liquid_1.mass, self.Solid_1.mass
        h = (mL * self.Liquid_1.getEnthalpy(temp, **kw)
             + mS * self.Solid_1.getEnthalpy(temp, **kw)) / (mL + mS)
        if volumetric:
            h = h * (mL + mS) / self.vol
        return h


def _expected_tout(inlets):
    cap_in = [(mL * CP_L + mS * CP_S) for (mL, mS, _) in inlets]
    num = sum(c * (T - TREF) for c, (_, _, T) in zip(cap_in, inlets))
    return TREF + num / sum(cap_in)


def residual() -> float:
    from PharmaPy.Containers import Mixer

    # (liquid mass kg, solid mass kg, temperature K): unequal solid loadings
    inlets = [(1.0, 3.0, 360.0), (3.0, 1.0, 300.0)]
    mixer = Mixer()
    mixer._Inlets = [_SlurryStub(*d) for d in inlets]
    ML = sum(d[0] for d in inlets)
    MS = sum(d[1] for d in inlets)
    mixer.Outlet = _SlurryStub(ML, MS, np.mean([d[2] for d in inlets]))
    mixer.type_out = 'Slurry'
    mixer.is_continuous = False

    u_inputs = {
        'temp': np.array([d[2] for d in inlets]),
        'mass_frac': np.array([[0.5, 0.5], [0.5, 0.5]]),
        'mass_liq': np.array([d[0] for d in inlets]),
        'mass_solid': np.array([d[1] for d in inlets]),
        'num_distrib': np.ones((2, 3)),
    }
    t_code = float(np.squeeze(mixer.energy_balance(u_inputs)))
    t_exp = _expected_tout(inlets)
    spread = max(d[2] for d in inlets) - min(d[2] for d in inlets)
    return abs(t_code - t_exp) / spread

```
</details>


### i25_c2: If both phases have the same constant specific heat, the adiabatic outlet temperature is the total slurry mass-weighted mean of the inlet temperatures.

**Statement.** When liquid and solid have the same constant specific heat, the adiabatic mixing temperature of slurries is the mean of the inlet temperatures weighted by each inlet's TOTAL slurry mass, not by its liquid mass only.

$$
T_{out} = \frac{\sum_i (m_{L,i}+m_{S,i})\,T_i}{\sum_i (m_{L,i}+m_{S,i})}
$$

**Symbols.** m_{L,i}: liquid mass of inlet i [kg]; m_{S,i}: solid mass of inlet i [kg]; T_i: inlet temperature [K]; T_out: adiabatic outlet temperature [K]

**Assumptions.**
- Adiabatic, isobaric batch mixing; no phase change, dissolution or reaction
- Liquid and solid share one constant specific heat c_p, so h = c_p (T - T_ref) for both phases and for the slurry
- Slurry specific enthalpy is defined per kg of total slurry mass

**Code under test.** Calls PharmaPy.Containers.Mixer.energy_balance with synthetic slurry inlets and outlet; compares its returned temperature with an independently calculated total-mass-weighted mean. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. With equal phase heat capacities, the common heat capacity cancels from the first-law balance, leaving the total-mass-weighted temperature mean. The high-solids hot inlet and low-solids cold inlet make this distinguishable from liquid-mass weighting.

**Problems noted.**
- The synthetic stubs isolate Mixer.energy_balance and do not verify the native MixedPhases.getEnthalpy implementation.
- The temperature-mean relation requires the stated equal, constant phase heat capacities.

**Execution.** crashes after the fix. Pre: violation (0.415); post: error (TypeError: Mixer.energy_balance supports Slurry and Cake solids-bearing inlets; got _SlurryStub.).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Felder & Rousseau, Elementary Principles of Chemical Processes (adiabatic mixing energy balance)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
import numpy as np

ISSUE = 25
KIND = "balance_closure"
STATEMENT = ("When liquid and solid have the same constant specific heat, the "
             "adiabatic mixing temperature of slurries is the mean of the inlet "
             "temperatures weighted by each inlet's TOTAL slurry mass, not by its "
             "liquid mass only.")
EQUATION = r"T_{out} = \frac{\sum_i (m_{L,i}+m_{S,i})\,T_i}{\sum_i (m_{L,i}+m_{S,i})}"
SYMBOLS = ("m_{L,i}: liquid mass of inlet i [kg]; m_{S,i}: solid mass of inlet i [kg]; "
           "T_i: inlet temperature [K]; T_out: adiabatic outlet temperature [K]")
ASSUMPTIONS = [
    "Adiabatic, isobaric batch mixing; no phase change, dissolution or reaction",
    "Liquid and solid share one constant specific heat c_p, so h = c_p (T - T_ref) for both phases and for the slurry",
    "Slurry specific enthalpy is defined per kg of total slurry mass",
]
REFERENCE = "Felder & Rousseau, Elementary Principles of Chemical Processes (adiabatic mixing energy balance)"
# The balance is linear in T, so the secant solver reaches round-off. With these masses
# the liquid-mass-weighted (buggy) answer differs by about 13 K out of a 70 K spread.
TOLERANCE = 1e-6

CP = 2500.0  # J/kg/K, shared by liquid and solid
TREF = 298.15


class _Phase:
    def __init__(self, mass, rho, temp):
        self.mass = mass
        self.mass_flow = mass
        self.rho = rho
        self.temp = temp
        self.vol = mass / rho
        self.mass_frac = np.array([0.5, 0.5])
        self.distrib = np.ones(3)
        self.x_distrib = np.array([10.0, 20.0, 30.0])

    def getEnthalpy(self, temp=None, temp_ref=TREF, *args, **kwargs):
        t = self.temp if temp is None else temp
        return CP * (np.asarray(t, dtype=float) - temp_ref)

    def getCp(self, *args, **kwargs):
        return CP

    def getDensity(self, *args, **kwargs):
        return self.rho


class _SlurryStub:
    def __init__(self, m_liq, m_sol, temp):
        self.Liquid_1 = _Phase(m_liq, 1000.0, temp)
        self.Solid_1 = _Phase(m_sol, 1500.0, temp)
        self.Phases = [self.Liquid_1, self.Solid_1]
        self.temp = temp
        self.mass_slurry = m_liq + m_sol
        self.vol = self.Liquid_1.vol + self.Solid_1.vol
        self.mass_frac = self.Liquid_1.mass_frac
        self.y_upstream = None
        self.name_species = ['a', 'b']
        self.num_species = 2

    def getEnthalpy(self, temp=None, *args, volumetric=False, **kwargs):
        kw = {}
        if 'temp_ref' in kwargs:
            kw['temp_ref'] = kwargs['temp_ref']
        mL, mS = self.Liquid_1.mass, self.Solid_1.mass
        h = (mL * self.Liquid_1.getEnthalpy(temp, **kw)
             + mS * self.Solid_1.getEnthalpy(temp, **kw)) / (mL + mS)
        if volumetric:
            h = h * (mL + mS) / self.vol
        return h


def residual() -> float:
    from PharmaPy.Containers import Mixer

    # high-solids hot slurry + low-solids cold slurry
    inlets = [(0.5, 4.5, 370.0), (4.0, 0.5, 300.0)]
    mixer = Mixer()
    mixer._Inlets = [_SlurryStub(*d) for d in inlets]
    ML = sum(d[0] for d in inlets)
    MS = sum(d[1] for d in inlets)
    mixer.Outlet = _SlurryStub(ML, MS, 335.0)
    mixer.type_out = 'Slurry'
    mixer.is_continuous = False

    u_inputs = {
        'temp': np.array([d[2] for d in inlets]),
        'mass_frac': np.array([[0.5, 0.5], [0.5, 0.5]]),
        'mass_liq': np.array([d[0] for d in inlets]),
        'mass_solid': np.array([d[1] for d in inlets]),
        'num_distrib': np.ones((2, 3)),
    }
    t_code = float(np.squeeze(mixer.energy_balance(u_inputs)))
    m_tot = np.array([d[0] + d[1] for d in inlets])
    temps = np.array([d[2] for d in inlets])
    t_exp = float(m_tot.dot(temps) / m_tot.sum())
    return abs(t_code - t_exp) / (temps.max() - temps.min())

```
</details>


### i25_c3: For adiabatic mixing with conserved phase masses and constant phase heat capacities, the sum of inlet phase enthalpy flows equals the outlet phase enthalpy at the returned temperature.

**Statement.** When a solids-free liquid is mixed adiabatically with a slurry, the first-law residual H_in - H_out, evaluated phase by phase at the returned T_out, must vanish; the solid phase's sensible enthalpy must appear on both sides.

$$
\frac{\left| \sum_i \left[m_{L,i} h_L(T_i) + m_{S,i} h_S(T_i)\right] - \left[M_L h_L(T_{out}) + M_S h_S(T_{out})\right] \right|}{\sum_i \left| m_{L,i} h_L(T_i) + m_{S,i} h_S(T_i) \right|} = 0,\quad h_k(T) = c_{p,k}(T - T_{ref})
$$

**Symbols.** m_{L,i}, m_{S,i}: liquid / solid mass of inlet i [kg] (m_S = 0 for the pure liquid inlet); M_L = sum m_{L,i}, M_S = sum m_{S,i}: outlet phase masses [kg]; h_L, h_S: liquid / solid specific enthalpy [J/kg]; c_{p,k}: constant phase specific heat [J/(kg K)]; T_i, T_out: inlet / outlet temperatures [K]; T_ref = 298.15 K

**Assumptions.**
- Adiabatic, isobaric batch mixing; no heat of mixing, dissolution or crystallization
- Constant phase specific heats; the liquid composition change does not affect c_p,L
- A slurry's specific enthalpy is per kg of total slurry mass; a pure liquid's is per kg of liquid
- Phase masses are conserved, so outlet liquid and solid masses are the sums over the inlets

**Code under test.** Calls PharmaPy.Containers.Mixer.energy_balance for a hot slurry mixed with a cold, solids-free liquid, then independently computes the phase-resolved inlet and outlet enthalpy balance. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The expected residual is computed from phase masses and constant heat capacities rather than from the Mixer result or its enthalpy calls. Including the solids' sensible enthalpy on both sides tests the issue directly; liquid-only mass weighting produces a nonzero residual for these inputs.

**Problems noted.**
- The synthetic stubs isolate Mixer.energy_balance and do not verify the native MixedPhases.getEnthalpy implementation.
- The normalized residual is meaningful for the supplied nonzero enthalpy inputs; other input sets could make its denominator zero.

**Execution.** crashes after the fix. Pre: violation (0.701); post: error (TypeError: Mixer.energy_balance supports Slurry and Cake solids-bearing inlets; got _SlurryStub.).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (first law for closed systems)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
import numpy as np

ISSUE = 25
KIND = "balance_closure"
STATEMENT = ("When a solids-free liquid is mixed adiabatically with a slurry, the "
             "first-law residual H_in - H_out, evaluated phase by phase at the "
             "returned T_out, must vanish; the solid phase's sensible enthalpy "
             "must appear on both sides.")
EQUATION = (r"\frac{\left| \sum_i \left[m_{L,i} h_L(T_i) + m_{S,i} h_S(T_i)\right]"
            r" - \left[M_L h_L(T_{out}) + M_S h_S(T_{out})\right] \right|}"
            r"{\sum_i \left| m_{L,i} h_L(T_i) + m_{S,i} h_S(T_i) \right|} = 0,"
            r"\quad h_k(T) = c_{p,k}(T - T_{ref})")
SYMBOLS = ("m_{L,i}, m_{S,i}: liquid / solid mass of inlet i [kg] (m_S = 0 for the pure liquid inlet); "
           "M_L = sum m_{L,i}, M_S = sum m_{S,i}: outlet phase masses [kg]; "
           "h_L, h_S: liquid / solid specific enthalpy [J/kg]; c_{p,k}: constant phase specific heat [J/(kg K)]; "
           "T_i, T_out: inlet / outlet temperatures [K]; T_ref = 298.15 K")
ASSUMPTIONS = [
    "Adiabatic, isobaric batch mixing; no heat of mixing, dissolution or crystallization",
    "Constant phase specific heats; the liquid composition change does not affect c_p,L",
    "A slurry's specific enthalpy is per kg of total slurry mass; a pure liquid's is per kg of liquid",
    "Phase masses are conserved, so outlet liquid and solid masses are the sums over the inlets",
]
REFERENCE = "Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (first law for closed systems)"
# The balance is linear in T, so the solver reaches round-off and the relative residual is
# about 1e-12. The buggy liquid-mass weighting gives a residual of order 0.1.
TOLERANCE = 1e-6

CP_L = 4000.0
CP_S = 900.0
TREF = 298.15


class _Phase:
    def __init__(self, cp, mass, rho, temp):
        self.cp = cp
        self.mass = mass
        self.mass_flow = mass
        self.rho = rho
        self.temp = temp
        self.vol = mass / rho
        self.mass_frac = np.array([0.5, 0.5])
        self.distrib = np.ones(3)
        self.x_distrib = np.array([10.0, 20.0, 30.0])

    def getEnthalpy(self, temp=None, temp_ref=TREF, *args, **kwargs):
        t = self.temp if temp is None else temp
        return self.cp * (np.asarray(t, dtype=float) - temp_ref)

    def getCp(self, *args, **kwargs):
        return self.cp

    def getDensity(self, *args, **kwargs):
        return self.rho


class _LiquidStub:
    """Solids-free inlet (no Solid_1 attribute); enthalpy per kg of liquid."""
    def __init__(self, m_liq, temp):
        self._ph = _Phase(CP_L, m_liq, 1000.0, temp)
        self.mass = m_liq
        self.temp = temp
        self.vol = self._ph.vol
        self.mass_frac = np.array([0.5, 0.5])
        self.y_upstream = None
        self.name_species = ['a', 'b']
        self.num_species = 2

    def getEnthalpy(self, temp=None, temp_ref=TREF, *args, **kwargs):
        return self._ph.getEnthalpy(temp, temp_ref)

    def getCp(self, *args, **kwargs):
        return CP_L

    def getDensity(self, *args, **kwargs):
        return 1000.0


class _SlurryStub:
    def __init__(self, m_liq, m_sol, temp):
        self.Liquid_1 = _Phase(CP_L, m_liq, 1000.0, temp)
        self.Solid_1 = _Phase(CP_S, m_sol, 1500.0, temp)
        self.Phases = [self.Liquid_1, self.Solid_1]
        self.temp = temp
        self.mass_slurry = m_liq + m_sol
        self.vol = self.Liquid_1.vol + self.Solid_1.vol
        self.mass_frac = self.Liquid_1.mass_frac
        self.y_upstream = None
        self.name_species = ['a', 'b']
        self.num_species = 2

    def getEnthalpy(self, temp=None, *args, volumetric=False, **kwargs):
        kw = {}
        if 'temp_ref' in kwargs:
            kw['temp_ref'] = kwargs['temp_ref']
        mL, mS = self.Liquid_1.mass, self.Solid_1.mass
        h = (mL * self.Liquid_1.getEnthalpy(temp, **kw)
             + mS * self.Solid_1.getEnthalpy(temp, **kw)) / (mL + mS)
        if volumetric:
            h = h * (mL + mS) / self.vol
        return h


def residual() -> float:
    from PharmaPy.Containers import Mixer

    # inlet 0: hot, high-solids slurry; inlet 1: cold solids-free liquid
    mL0, mS0, T0 = 1.0, 4.0, 370.0
    mL1, T1 = 2.0, 280.0

    mixer = Mixer()
    mixer._Inlets = [_SlurryStub(mL0, mS0, T0), _LiquidStub(mL1, T1)]
    ML, MS = mL0 + mL1, mS0
    mixer.Outlet = _SlurryStub(ML, MS, 0.5 * (T0 + T1))
    mixer.type_out = 'Slurry'
    mixer.is_continuous = False

    u_inputs = {
        'temp': np.array([T0, T1]),
        'mass_frac': np.array([[0.5, 0.5], [0.5, 0.5]]),
        'mass_liq': np.array([mL0, mL1]),
        'mass_solid': np.array([mS0, 0.0]),
        'num_distrib': np.vstack((np.ones(3), np.zeros(3))),
    }
    t_out = float(np.squeeze(mixer.energy_balance(u_inputs)))

    H0 = mL0 * CP_L * (T0 - TREF) + mS0 * CP_S * (T0 - TREF)
    H1 = mL1 * CP_L * (T1 - TREF)
    H_in = H0 + H1
    H_out = (ML * CP_L + MS * CP_S) * (t_out - TREF)
    return abs(H_in - H_out) / (abs(H0) + abs(H1))

```
</details>


## #29: High: [SolidLiquidSep] Deliquoring species advection is non-conservative

Category: conservation · touched: `PharmaPy/SolidLiquidSep.py` · pre `3148769c73` → post `8dfb934413`


### i29_c1: For each species, the rate of change of solute inventory in the cake equals the negative net boundary solute flux.

**Statement.** On the discrete deliquoring grid, the rate of change of the total solute inventory sum_i dz_i*S_i*C_i equals minus the solute carried out at the bottom face: the liquid outflow times the upwind (last-cell) concentration. No solute crosses the top face, where the liquid flux is zero.

$$
\sum_i \Delta z_i\left[(1-S_\infty)\frac{dS^*_i}{d\theta}C_{ij}+S_i\frac{dC_{ij}}{d\theta}\right] = -(1-S_\infty)\,q_N\,C_{Nj},\quad q_N=-\sum_i\Delta z_i\frac{dS^*_i}{d\theta},\quad S_i=S_\infty+(1-S_\infty)S^*_i
$$

**Symbols.** S*_i: reduced saturation of cell i [-]; S_i: actual saturation [-]; S_inf: irreducible saturation [-]; C_ij: reduced concentration of species j in cell i [-] (an affine map of kg/m^3, so the balance carries over); theta: reduced time [-]; dz_i: reduced cell width [-]; q_N: reduced liquid flux leaving the bottom face [-], taken from the saturation equation by telescoping, using its zero-flux top boundary; N: last (outlet) cell

**Assumptions.**
- The solute is carried only by the liquid and is well mixed in each cell, including the irreducible (immobile) liquid
- Constant porosity, so porosity cancels from both sides
- Zero liquid flux at the top face (z=0), so no solute enters
- Liquid flows downward at the outlet (q_N > 0), so the outlet face carries the last cell's concentration (first-order upwind)
- The saturation equation is in flux-divergence form, so sum dz*dS*/dtheta = -q_N; this is not the disputed part

**Code under test.** PharmaPy.SolidLiquidSep.DeliquoringStep.material_balance (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **fragile**, medium confidence. The source computes saturation derivatives from a flux difference and concentration derivatives from a bare-concentration difference multiplied by cell-centered advection velocity. The proposed inventory-rate closure combines both derivatives and should expose the resulting failure to telescope to an outlet-only species flux. However, the expected outlet flow is inferred from the same returned saturation derivatives rather than independently computed from the constitutive liquid flux. This ties the oracle to the implementation's discrete saturation-flux convention and could mask errors in that part of the balance.

**Problems noted.**
- q_N is reconstructed as -sum_i Δz_i dS_i*/dθ from material_balance output, so the expected outlet flux is not wholly independent of the code under test.
- The test exercises only one grid, one saturation profile, and positive-flow conditions; it does not check behavior under reversed flow or varied grids.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.135); post: pass (1.71e-17).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). LeVeque, Finite Volume Methods for Hyperbolic Problems (2002), conservative finite-volume form; Wakeman deliquoring model as used in Destro et al. (2021) Chem. Eng. Sci. 244, 116803

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
ISSUE = 29
KIND = "balance_closure"
STATEMENT = ("On the discrete deliquoring grid, the rate of change of the total solute inventory "
             "sum_i dz_i*S_i*C_i equals minus the solute carried out at the bottom face: the liquid "
             "outflow times the upwind (last-cell) concentration. No solute crosses the top face, "
             "where the liquid flux is zero.")
EQUATION = r"\sum_i \Delta z_i\left[(1-S_\infty)\frac{dS^*_i}{d\theta}C_{ij}+S_i\frac{dC_{ij}}{d\theta}\right] = -(1-S_\infty)\,q_N\,C_{Nj},\quad q_N=-\sum_i\Delta z_i\frac{dS^*_i}{d\theta},\quad S_i=S_\infty+(1-S_\infty)S^*_i"
SYMBOLS = ("S*_i: reduced saturation of cell i [-]; S_i: actual saturation [-]; S_inf: irreducible saturation [-]; "
           "C_ij: reduced concentration of species j in cell i [-] (an affine map of kg/m^3, so the balance carries over); "
           "theta: reduced time [-]; dz_i: reduced cell width [-]; q_N: reduced liquid flux leaving the bottom face [-], "
           "taken from the saturation equation by telescoping, using its zero-flux top boundary; N: last (outlet) cell")
ASSUMPTIONS = [
    "The solute is carried only by the liquid and is well mixed in each cell, including the irreducible (immobile) liquid",
    "Constant porosity, so porosity cancels from both sides",
    "Zero liquid flux at the top face (z=0), so no solute enters",
    "Liquid flows downward at the outlet (q_N > 0), so the outlet face carries the last cell's concentration (first-order upwind)",
    "The saturation equation is in flux-divergence form, so sum dz*dS*/dtheta = -q_N; this is not the disputed part",
]
REFERENCE = "LeVeque, Finite Volume Methods for Hyperbolic Problems (2002), conservative finite-volume form; Wakeman deliquoring model as used in Destro et al. (2021) Chem. Eng. Sci. 244, 116803"
# The check is pure algebra on one RHS evaluation of about 36 numbers of order 1, so round-off is ~1e-14.
# The bug (cell velocity q_i instead of face velocity q_{i-1}) gives an O(0.1-1) relative defect.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.SolidLiquidSep import DeliquoringStep

    N = 12
    step = DeliquoringStep(N)
    sinf = 0.2
    p_atm = 101325.0
    step.sat_inf = sinf
    step.p_thresh = 5000.0
    step.p_gas = np.linspace(p_atm + 50000.0, p_atm, N + 1)
    z_grid = np.linspace(0, 1, N + 1)
    z = (z_grid[1:] + z_grid[:-1]) / 2
    step.z_grid = z_grid
    step.z_centers = z
    dz = np.diff(z_grid)
    step.delta_z = dz

    sat = 0.55 + 0.3 * np.sin(2.5 * np.pi * z)          # in (0.25, 0.85)
    conc = np.column_stack((0.1 + 0.8 * z,
                            0.5 + 0.3 * np.cos(3 * np.pi * z)))
    ns = conc.shape[1]

    d = np.asarray(step.material_balance(0.0, sat.copy(), conc.copy()),
                   dtype=float).reshape(N, ns + 1)
    dS = d[:, 0]
    dC = d[:, 1:]
    S = sinf + (1 - sinf) * sat
    qN = -dz @ dS

    res = 0.0
    for j in range(ns):
        Cj = conc[:, j]
        dM = dz @ ((1 - sinf) * dS * Cj + S * dC[:, j])
        expected = -(1 - sinf) * qN * Cj[-1]
        scale = (abs((1 - sinf) * qN * Cj[-1]) + dz @ np.abs(S * dC[:, j])
                 + dz @ np.abs((1 - sinf) * dS * Cj) + 1e-300)
        res = max(res, abs(dM - expected) / scale)
    return float(res)

```
</details>


### i29_c2: The initial solute inventory equals the remaining cake inventory plus cumulative solute discharged through the outlet, when there is no solute inflow.

**Statement.** When the deliquoring ODE is integrated over time, each species' solute inventory left in the cake plus the total solute that has left through the bottom face equals the initial inventory.

$$
\sum_i\Delta z_i S_i(\theta)C_{ij}(\theta)+(1-S_\infty)\int_0^{\theta}q_N(\tau)C_{Nj}(\tau)\,d\tau=\sum_i\Delta z_i S_i(0)C_{ij}(0)
$$

**Symbols.** S_i = S_inf + (1-S_inf) S*_i: actual saturation of cell i [-]; S_inf: irreducible saturation [-]; C_ij: reduced concentration of species j [-]; theta: reduced time [-]; dz_i: reduced cell width [-]; q_N = -sum_i dz_i dS*_i/dtheta: reduced liquid outflow at the bottom face [-]; C_Nj: concentration in the outlet cell [-]

**Assumptions.**
- The solute is carried only by the liquid and is well mixed in each cell, including the irreducible liquid
- Constant porosity
- No liquid or solute enters through the top face
- First-order upwind outlet: the bottom face carries the last cell's concentration, with downward flow
- The time integration is accurate to within the solver tolerances

**Code under test.** PharmaPy.SolidLiquidSep.DeliquoringStep.material_balance (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-05 (relative).

**Reviewer** (codex:gpt-6-luna): **fragile**, medium confidence. This integrated closure should detect the concentration-advection defect: the returned cake inventory and accumulated outlet discharge will generally fail to balance. But q_N is inferred at every RHS evaluation from the same returned saturation derivative, so the expected discharge depends on the implementation's saturation discretization convention. The time integration is an appropriate way to accumulate the proposed discrete law, but this coupling makes the oracle fragile as a standalone physics check.

**Problems noted.**
- The outlet flow q_N is calculated from the material_balance saturation derivative rather than independently from the liquid-flux constitutive relation.
- The check depends on LSODA and its numerical integration accuracy, though the stated tolerance gives substantial margin over its requested solver tolerances.
- It checks one grid and one flow direction only.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.0203); post: pass (1.96e-12).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). LeVeque, Finite Volume Methods for Hyperbolic Problems (2002); Wakeman deliquoring model as used in Destro et al. (2021) Chem. Eng. Sci. 244, 116803

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
ISSUE = 29
KIND = "balance_closure"
STATEMENT = ("When the deliquoring ODE is integrated over time, each species' solute inventory left in the cake "
             "plus the total solute that has left through the bottom face equals the initial inventory.")
EQUATION = r"\sum_i\Delta z_i S_i(\theta)C_{ij}(\theta)+(1-S_\infty)\int_0^{\theta}q_N(\tau)C_{Nj}(\tau)\,d\tau=\sum_i\Delta z_i S_i(0)C_{ij}(0)"
SYMBOLS = ("S_i = S_inf + (1-S_inf) S*_i: actual saturation of cell i [-]; S_inf: irreducible saturation [-]; "
           "C_ij: reduced concentration of species j [-]; theta: reduced time [-]; dz_i: reduced cell width [-]; "
           "q_N = -sum_i dz_i dS*_i/dtheta: reduced liquid outflow at the bottom face [-]; C_Nj: concentration in the outlet cell [-]")
ASSUMPTIONS = [
    "The solute is carried only by the liquid and is well mixed in each cell, including the irreducible liquid",
    "Constant porosity",
    "No liquid or solute enters through the top face",
    "First-order upwind outlet: the bottom face carries the last cell's concentration, with downward flow",
    "The time integration is accurate to within the solver tolerances",
]
REFERENCE = "LeVeque, Finite Volume Methods for Hyperbolic Problems (2002); Wakeman deliquoring model as used in Destro et al. (2021) Chem. Eng. Sci. 244, 116803"
# The solver runs at rtol=1e-10 and atol=1e-12 on states of order 1, so the integrated closure error is ~1e-8.
# 1e-5 leaves margin; the non-conservative bug gives an inventory drift of order 1e-2 to 1e-1.
TOLERANCE = 1e-5


def residual() -> float:
    import numpy as np
    from scipy.integrate import solve_ivp
    from PharmaPy.SolidLiquidSep import DeliquoringStep

    N = 10
    step = DeliquoringStep(N)
    sinf = 0.2
    p_atm = 101325.0
    step.sat_inf = sinf
    step.p_thresh = 5000.0
    step.p_gas = np.linspace(p_atm + 50000.0, p_atm, N + 1)
    z_grid = np.linspace(0, 1, N + 1)
    z = (z_grid[1:] + z_grid[:-1]) / 2
    step.z_grid = z_grid
    step.z_centers = z
    dz = np.diff(z_grid)
    step.delta_z = dz

    sat0 = 0.55 + 0.3 * np.sin(2.5 * np.pi * z)
    conc0 = np.column_stack((0.2 + 0.7 * z,
                             0.6 + 0.3 * np.cos(3 * np.pi * z)))
    ns = conc0.shape[1]
    n = N * (ns + 1)

    def rhs(t, y):
        st = y[:n].reshape(N, ns + 1)
        d = np.asarray(step.material_balance(t, st[:, 0].copy(), st[:, 1:].copy()),
                       dtype=float).reshape(N, ns + 1)
        qN = -dz @ d[:, 0]
        out_rate = (1 - sinf) * qN * st[-1, 1:]
        return np.concatenate((d.ravel(), out_rate))

    y0 = np.concatenate((np.column_stack((sat0, conc0)).ravel(), np.zeros(ns)))
    sol = solve_ivp(rhs, (0.0, 0.05), y0, method='LSODA',
                    rtol=1e-10, atol=1e-12)
    if not sol.success:
        return float('inf')
    yf = sol.y[:, -1]
    stf = yf[:n].reshape(N, ns + 1)
    out = yf[n:]
    S0 = sinf + (1 - sinf) * sat0
    Sf = sinf + (1 - sinf) * stf[:, 0]

    res = 0.0
    for j in range(ns):
        M0 = dz @ (S0 * conc0[:, j])
        Mf = dz @ (Sf * stf[:, j + 1])
        scale = dz @ np.abs(S0 * conc0[:, j]) + abs(out[j]) + 1e-300
        res = max(res, abs(Mf + out[j] - M0) / scale)
    return float(res)

```
</details>


### i29_c3: Uniform liquid composition remains uniform under advection when there is no composition-changing source or inflow.

**Statement.** If the liquid in the cake has the same composition everywhere, draining it by advection cannot change the concentration anywhere: every species' concentration rate is zero, whatever the saturation profile.

$$
C_{ij}=c_j\ \forall i\ \Rightarrow\ \frac{dC_{ij}}{d\theta}=0\ \forall i,j
$$

**Symbols.** C_ij: reduced concentration of species j in cell i [-]; c_j: a constant that is the same in every cell [-]; theta: reduced time [-]

**Assumptions.**
- Species move only by advection with the liquid; there is no axial dispersion, reaction or source term
- The top boundary condition has zero gradient or zero flux, so no liquid of a different composition enters
- Liquid volume and solute leave together, so draining a uniform liquid keeps its composition

**Code under test.** PharmaPy.SolidLiquidSep.DeliquoringStep.material_balance (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **vacuous**, high confidence. The physical relation is valid, and the candidate calls the touched balance. But the disputed implementation also produces zero concentration derivatives for uniform concentration: its bare-concentration difference is zero in every cell. Thus this check passes the specific non-conservative advection bug and cannot meaningfully accept or reject the relevant patch.

**Problems noted.**
- The current non-conservative concentration update satisfies this relation exactly for uniform concentration, so it does not detect the issue under review.
- The test checks only a uniform-composition state and does not test solute inventory closure.

**Execution.** did not trigger (holds before and after). Pre: pass (0); post: pass (1.83e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). none confident

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
ISSUE = 29
KIND = "metamorphic"
STATEMENT = ("If the liquid in the cake has the same composition everywhere, draining it by advection "
             "cannot change the concentration anywhere: every species' concentration rate is zero, "
             "whatever the saturation profile.")
EQUATION = r"C_{ij}=c_j\ \forall i\ \Rightarrow\ \frac{dC_{ij}}{d\theta}=0\ \forall i,j"
SYMBOLS = ("C_ij: reduced concentration of species j in cell i [-]; c_j: a constant that is the same in every cell [-]; "
           "theta: reduced time [-]")
ASSUMPTIONS = [
    "Species move only by advection with the liquid; there is no axial dispersion, reaction or source term",
    "The top boundary condition has zero gradient or zero flux, so no liquid of a different composition enters",
    "Liquid volume and solute leave together, so draining a uniform liquid keeps its composition",
]
REFERENCE = "none confident"
# Exact algebraic identity: any nonzero rate is round-off, about 1e-15 relative to the saturation-rate scale.
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.SolidLiquidSep import DeliquoringStep

    N = 12
    step = DeliquoringStep(N)
    sinf = 0.2
    p_atm = 101325.0
    step.sat_inf = sinf
    step.p_thresh = 5000.0
    step.p_gas = np.linspace(p_atm + 50000.0, p_atm, N + 1)
    z_grid = np.linspace(0, 1, N + 1)
    z = (z_grid[1:] + z_grid[:-1]) / 2
    step.z_grid = z_grid
    step.z_centers = z
    step.delta_z = np.diff(z_grid)

    sat = 0.55 + 0.3 * np.sin(2.5 * np.pi * z)
    cvals = np.array([0.4, 0.9])
    conc = np.tile(cvals, (N, 1))
    d = np.asarray(step.material_balance(0.0, sat.copy(), conc.copy()),
                   dtype=float).reshape(N, 3)
    dS = d[:, 0]
    dC = d[:, 1:]
    scale = np.max(np.abs(dS)) * np.max(np.abs(cvals)) / (1 - sinf) + 1e-300
    return float(np.max(np.abs(dC)) / scale)

```
</details>


## #30: High: [DynamicExtraction] Stage equilibrium relation is not normalized

Category: conservation · touched: `PharmaPy/DynamicExtraction.py` · pre `91f829dead` → post `f5d7b277f0`


### i30_c1: Each phase’s mole-fraction vector sums to one, regardless of whether the model enforces that constraint.

**Statement.** At the steady state of a single equilibrium extraction stage, the light-phase and heavy-phase mole fractions computed by DynamicExtractor must each sum to one.

$$
\sum_{j=1}^{N_c} x_{j} = 1, \qquad \sum_{j=1}^{N_c} y_{j} = 1
$$

**Symbols.** x_j: light-phase (raffinate, 'feed') mole fraction of component j in the stage [-]; y_j: heavy-phase (extract, 'solvent') mole fraction of component j in the stage [-]; N_c: number of components (3 here) [-]

**Assumptions.**
- One stage, efficiency eff = 1 (ideal equilibrium stage)
- Constant distribution coefficients K = [0.4, 1.5, 1.1], supplied through k_fun
- Inlet compositions each sum to 1: x_in = [0.2, 0.3, 0.5] (light, 10 mol/s), y_in = [0.6, 0.1, 0.3] (heavy, 8 mol/s)
- Both inlets at 310 K; ideal stub enthalpy h = (sum_j cp_j z_j)(T - 298.15) with cp_j = 2 J/mol/K
- Holdups fixed at H_R = 5 mol (light) and H_E = 4 mol (heavy)
- Steady state is found by setting all time derivatives to zero in unit_model and solving the residuals with root

**Code under test.** Calls DynamicExtractor.nomenclature and DynamicExtractor.unit_model, which calls material_balances and energy_balances; unpacks the resulting x_i and y_i for the closure check. (exercises the change: yes)

**Kind** bounds; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. Mole fractions are normalized composition variables by definition. The source declares full num_comp vectors for x_i and y_i, and the equilibrium residual imposes y_i = (k_ij/eff) x_i when eff=1 without adding a closure equation. The candidate checks the returned vectors against the independent physical normalization law.

**Problems noted.**
- The solver success flag is not checked, although the residual-size and finite-value checks provide a useful convergence guard.
- The fallback that completes an nc-1 vector would make closure automatic for that reduced representation; in the inspected source, the states have dimension num_comp, so that branch does not run.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.102); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Seader, Henley & Roper, Separation Process Principles (mole-fraction summation equations of the MESH model)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
ISSUE = 30
KIND = "bounds"
STATEMENT = ("At the steady state of a single equilibrium extraction stage, the light-phase "
             "and heavy-phase mole fractions computed by DynamicExtractor must each sum to one.")
EQUATION = r"\sum_{j=1}^{N_c} x_{j} = 1, \qquad \sum_{j=1}^{N_c} y_{j} = 1"
SYMBOLS = ("x_j: light-phase (raffinate, 'feed') mole fraction of component j in the stage [-]; "
           "y_j: heavy-phase (extract, 'solvent') mole fraction of component j in the stage [-]; "
           "N_c: number of components (3 here) [-]")
ASSUMPTIONS = [
    "One stage, efficiency eff = 1 (ideal equilibrium stage)",
    "Constant distribution coefficients K = [0.4, 1.5, 1.1], supplied through k_fun",
    "Inlet compositions each sum to 1: x_in = [0.2, 0.3, 0.5] (light, 10 mol/s), y_in = [0.6, 0.1, 0.3] (heavy, 8 mol/s)",
    "Both inlets at 310 K; ideal stub enthalpy h = (sum_j cp_j z_j)(T - 298.15) with cp_j = 2 J/mol/K",
    "Holdups fixed at H_R = 5 mol (light) and H_E = 4 mol (heavy)",
    "Steady state is found by setting all time derivatives to zero in unit_model and solving the residuals with root",
]
REFERENCE = "Seader, Henley & Roper, Separation Process Principles (mole-fraction summation equations of the MESH model)"
# The steady-state system is linear in the compositions and is solved to ~1e-12.
# The bug gives sum(x) of about 1.08, so 1e-6 cleanly separates the two.
TOLERANCE = 1e-6


def _steady_state(nstages, K, eff, x_in, y_in, L, H):
    import numpy as np
    from scipy.optimize import root
    from PharmaPy.DynamicExtraction import DynamicExtractor
    from PharmaPy.Commons import unpack_discretized

    Tref, Tin = 298.15, 310.0
    K = np.asarray(K, float)
    x_in = np.asarray(x_in, float)
    y_in = np.asarray(y_in, float)
    nc = len(K)
    cp = 2.0 * np.ones(nc)

    class _Liq:
        name_species = ['A', 'B', 'C'][:nc]
        temp = Tin

        def getEnthalpy(self, mole_frac=None, temp=None, basis='mole', **kw):
            mf = np.asarray(mole_frac, float)
            T = np.asarray(temp, float)
            return (mf @ cp[:mf.shape[-1]]) * (T - Tref)

    def kf(x_light, x_heavy, temp):
        return np.ones_like(np.asarray(x_light, float)) * K

    ext = DynamicExtractor(nstages, k_fun=kf, eff=eff, gamma_model='ideal')
    ext.Liquid_1 = _Liq()
    ext.name_species = list(_Liq.name_species)
    ext.num_comp = nc
    ext.nomenclature()
    ext.target_states = {'x_light': 'x_i', 'x_heavy': 'y_i',
                         'light_phase': 'feed', 'heavy_phase': 'solvent'}
    ext.fixed_vals = {'H_R': 5.0, 'H_E': 4.0}
    inputs = {'feed': {'Inlet': {'mole_flow': float(L), 'temp': Tin, 'mole_frac': x_in}},
              'solvent': {'Inlet': {'mole_flow': float(H), 'temp': Tin, 'mole_frac': y_in}}}
    ext.get_inputs = lambda time: inputs

    x0 = 0.5 * (x_in + y_in)
    guesses = {'x_i': x0, 'y_i': K * x0,
               'u_int': [9.0 * cp.mean() * (Tin - Tref)], 'temp': [Tin]}
    row = []
    for name, dim in zip(ext.name_states, ext.dim_states):
        g = np.asarray(guesses.get(name, np.zeros(dim)), float).ravel()
        if g.size != dim:
            g = np.resize(g, dim)
        row.append(g)
    s0 = np.tile(np.concatenate(row), nstages)

    def f(s):
        return np.asarray(ext.unit_model(0.0, s, np.zeros_like(s)), float).ravel()

    sol = root(f, s0, method='hybr', options={'xtol': 1e-13, 'maxfev': 20000})
    if not np.all(np.isfinite(sol.x)) or np.max(np.abs(f(sol.x))) > 1e-7:
        return None, None
    di = unpack_discretized(sol.x, ext.dim_states, ext.name_states)
    x = np.atleast_2d(np.asarray(di['x_i'], float))
    y = np.atleast_2d(np.asarray(di['y_i'], float))
    if x.shape[1] == nc - 1:
        x = np.column_stack((x, 1 - x.sum(axis=1)))
    if y.shape[1] == nc - 1:
        y = np.column_stack((y, 1 - y.sum(axis=1)))
    return x, y


def residual() -> float:
    import numpy as np
    x, y = _steady_state(1, [0.4, 1.5, 1.1], 1.0,
                         [0.2, 0.3, 0.5], [0.6, 0.1, 0.3], 10.0, 8.0)
    if x is None:
        return 1.0  # no physical steady state could be found
    return float(max(np.max(np.abs(x.sum(axis=1) - 1.0)),
                     np.max(np.abs(y.sum(axis=1) - 1.0))))

```
</details>


### i30_c2: In every stage, each phase’s complete mole-fraction vector sums to one and each mole fraction lies between zero and one.

**Statement.** In every stage of a three-stage countercurrent extraction cascade at steady state, each phase's mole fractions must lie in [0, 1] and sum to one.

$$
\sum_{j} x_{n,j} = 1,\ \sum_{j} y_{n,j} = 1,\ 0 \le x_{n,j},\,y_{n,j} \le 1 \quad \forall n = 1..N
$$

**Symbols.** x_{n,j}: light-phase mole fraction of component j in stage n [-]; y_{n,j}: heavy-phase mole fraction of component j in stage n [-]; N = 3 stages [-]

**Assumptions.**
- Three countercurrent stages, efficiency eff = 1
- Constant distribution coefficients K = [0.3, 2.0, 1.2], supplied through k_fun
- Inlet compositions each sum to 1: light feed x_in = [0.5, 0.2, 0.3] at 6 mol/s; heavy solvent y_in = [0.1, 0.1, 0.8] at 9 mol/s
- Both inlets at 310 K; ideal stub enthalpy; holdups H_R = 5 mol and H_E = 4 mol
- Steady state is found by setting all time derivatives to zero in unit_model

**Code under test.** Calls DynamicExtractor.nomenclature and DynamicExtractor.unit_model, which calls material_balances and energy_balances; unpacks x_i and y_i and checks closure and bounds in every stage. (exercises the change: yes)

**Kind** bounds; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. Both normalization and component bounds follow from the definition of mole fraction. The inspected model stores full num_comp composition vectors in every stage and computes equilibrium residuals componentwise without an explicit normalization constraint, so the check can expose nonphysical stage compositions.

**Problems noted.**
- The solver success flag is not checked, although the residual-size and finite-value checks provide a useful convergence guard.
- The fallback that completes an nc-1 vector would make closure automatic for that reduced representation; in the inspected source, the states have dimension num_comp, so that branch does not run.

**Execution.** crashes after the fix. Pre: error (ValueError: operands could not be broadcast together with shapes (3,3) (2,3) ); post: error (ValueError: operands could not be broadcast together with shapes (3,3) (2,3) ).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Seader, Henley & Roper, Separation Process Principles (MESH equations for countercurrent cascades)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
ISSUE = 30
KIND = "bounds"
STATEMENT = ("In every stage of a three-stage countercurrent extraction cascade at steady state, "
             "each phase's mole fractions must lie in [0, 1] and sum to one.")
EQUATION = r"\sum_{j} x_{n,j} = 1,\ \sum_{j} y_{n,j} = 1,\ 0 \le x_{n,j},\,y_{n,j} \le 1 \quad \forall n = 1..N"
SYMBOLS = ("x_{n,j}: light-phase mole fraction of component j in stage n [-]; "
           "y_{n,j}: heavy-phase mole fraction of component j in stage n [-]; N = 3 stages [-]")
ASSUMPTIONS = [
    "Three countercurrent stages, efficiency eff = 1",
    "Constant distribution coefficients K = [0.3, 2.0, 1.2], supplied through k_fun",
    "Inlet compositions each sum to 1: light feed x_in = [0.5, 0.2, 0.3] at 6 mol/s; heavy solvent y_in = [0.1, 0.1, 0.8] at 9 mol/s",
    "Both inlets at 310 K; ideal stub enthalpy; holdups H_R = 5 mol and H_E = 4 mol",
    "Steady state is found by setting all time derivatives to zero in unit_model",
]
REFERENCE = "Seader, Henley & Roper, Separation Process Principles (MESH equations for countercurrent cascades)"
# The linear steady-state system is solved to ~1e-12; the bug causes O(1e-2) or larger closure errors.
TOLERANCE = 1e-6


def _steady_state(nstages, K, eff, x_in, y_in, L, H):
    import numpy as np
    from scipy.optimize import root
    from PharmaPy.DynamicExtraction import DynamicExtractor
    from PharmaPy.Commons import unpack_discretized

    Tref, Tin = 298.15, 310.0
    K = np.asarray(K, float)
    x_in = np.asarray(x_in, float)
    y_in = np.asarray(y_in, float)
    nc = len(K)
    cp = 2.0 * np.ones(nc)

    class _Liq:
        name_species = ['A', 'B', 'C'][:nc]
        temp = Tin

        def getEnthalpy(self, mole_frac=None, temp=None, basis='mole', **kw):
            mf = np.asarray(mole_frac, float)
            T = np.asarray(temp, float)
            return (mf @ cp[:mf.shape[-1]]) * (T - Tref)

    def kf(x_light, x_heavy, temp):
        return np.ones_like(np.asarray(x_light, float)) * K

    ext = DynamicExtractor(nstages, k_fun=kf, eff=eff, gamma_model='ideal')
    ext.Liquid_1 = _Liq()
    ext.name_species = list(_Liq.name_species)
    ext.num_comp = nc
    ext.nomenclature()
    ext.target_states = {'x_light': 'x_i', 'x_heavy': 'y_i',
                         'light_phase': 'feed', 'heavy_phase': 'solvent'}
    ext.fixed_vals = {'H_R': 5.0, 'H_E': 4.0}
    inputs = {'feed': {'Inlet': {'mole_flow': float(L), 'temp': Tin, 'mole_frac': x_in}},
              'solvent': {'Inlet': {'mole_flow': float(H), 'temp': Tin, 'mole_frac': y_in}}}
    ext.get_inputs = lambda time: inputs

    x0 = 0.5 * (x_in + y_in)
    guesses = {'x_i': x0, 'y_i': K * x0,
               'u_int': [9.0 * cp.mean() * (Tin - Tref)], 'temp': [Tin]}
    row = []
    for name, dim in zip(ext.name_states, ext.dim_states):
        g = np.asarray(guesses.get(name, np.zeros(dim)), float).ravel()
        if g.size != dim:
            g = np.resize(g, dim)
        row.append(g)
    s0 = np.tile(np.concatenate(row), nstages)

    def f(s):
        return np.asarray(ext.unit_model(0.0, s, np.zeros_like(s)), float).ravel()

    sol = root(f, s0, method='hybr', options={'xtol': 1e-13, 'maxfev': 20000})
    if not np.all(np.isfinite(sol.x)) or np.max(np.abs(f(sol.x))) > 1e-7:
        return None, None
    di = unpack_discretized(sol.x, ext.dim_states, ext.name_states)
    x = np.atleast_2d(np.asarray(di['x_i'], float))
    y = np.atleast_2d(np.asarray(di['y_i'], float))
    if x.shape[1] == nc - 1:
        x = np.column_stack((x, 1 - x.sum(axis=1)))
    if y.shape[1] == nc - 1:
        y = np.column_stack((y, 1 - y.sum(axis=1)))
    return x, y


def residual() -> float:
    import numpy as np
    x, y = _steady_state(3, [0.3, 2.0, 1.2], 1.0,
                         [0.5, 0.2, 0.3], [0.1, 0.1, 0.8], 6.0, 9.0)
    if x is None:
        return 1.0  # no physical steady state could be found
    closure = max(np.max(np.abs(x.sum(axis=1) - 1.0)),
                  np.max(np.abs(y.sum(axis=1) - 1.0)))
    bounds = max(np.max(np.maximum(0.0, -x)), np.max(np.maximum(0.0, x - 1.0)),
                 np.max(np.maximum(0.0, -y)), np.max(np.maximum(0.0, y - 1.0)))
    return float(max(closure, bounds))

```
</details>


### i30_c3: Each physical phase composition sums to one, including when the stage efficiency is below one.

**Statement.** With a non-ideal stage efficiency (eff < 1), the steady-state phase compositions in each stage of a two-stage cascade must still each sum to one.

$$
\sum_{j} x_{n,j} = 1,\qquad \sum_{j} y_{n,j} = 1 \quad (n = 1, 2;\ \eta = 0.75)
$$

**Symbols.** x_{n,j}: light-phase mole fraction of component j in stage n [-]; y_{n,j}: heavy-phase mole fraction of component j in stage n [-]; \eta: stage (Murphree-type) efficiency [-]

**Assumptions.**
- Two countercurrent stages with efficiency eff = 0.75
- Constant distribution coefficients K = [0.5, 1.8, 0.9], supplied through k_fun
- Inlet compositions each sum to 1: light feed x_in = [0.3, 0.4, 0.3] at 7 mol/s; heavy solvent y_in = [0.2, 0.05, 0.75] at 5 mol/s
- Both inlets at 310 K; ideal stub enthalpy; holdups H_R = 5 mol and H_E = 4 mol
- Mole-fraction closure holds for any physical phase composition, whatever the efficiency model

**Code under test.** Calls DynamicExtractor.nomenclature and DynamicExtractor.unit_model, which calls material_balances and energy_balances; unpacks x_i and y_i for the stagewise closure check. (exercises the change: yes)

**Kind** bounds; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. Efficiency affects the componentwise equilibrium residual in material_balances, but it cannot change the normalization required of a physical phase composition. The candidate checks the complete composition vectors returned by the model.

**Problems noted.**
- The solver success flag is not checked, although the residual-size and finite-value checks provide a useful convergence guard.
- The fallback that completes an nc-1 vector would make closure automatic for that reduced representation; in the inspected source, the states have dimension num_comp, so that branch does not run.

**Execution.** crashes after the fix. Pre: error (ValueError: non-broadcastable output operand with shape (1,3) doesn't match the broadcast shape (2,3)); post: error (ValueError: non-broadcastable output operand with shape (1,3) doesn't match the broadcast shape (2,3)).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Seader, Henley & Roper, Separation Process Principles (summation equations; Murphree efficiency)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
ISSUE = 30
KIND = "bounds"
STATEMENT = ("With a non-ideal stage efficiency (eff < 1), the steady-state phase compositions in "
             "each stage of a two-stage cascade must still each sum to one.")
EQUATION = r"\sum_{j} x_{n,j} = 1,\qquad \sum_{j} y_{n,j} = 1 \quad (n = 1, 2;\ \eta = 0.75)"
SYMBOLS = ("x_{n,j}: light-phase mole fraction of component j in stage n [-]; "
           "y_{n,j}: heavy-phase mole fraction of component j in stage n [-]; "
           "\\eta: stage (Murphree-type) efficiency [-]")
ASSUMPTIONS = [
    "Two countercurrent stages with efficiency eff = 0.75",
    "Constant distribution coefficients K = [0.5, 1.8, 0.9], supplied through k_fun",
    "Inlet compositions each sum to 1: light feed x_in = [0.3, 0.4, 0.3] at 7 mol/s; heavy solvent y_in = [0.2, 0.05, 0.75] at 5 mol/s",
    "Both inlets at 310 K; ideal stub enthalpy; holdups H_R = 5 mol and H_E = 4 mol",
    "Mole-fraction closure holds for any physical phase composition, whatever the efficiency model",
]
REFERENCE = "Seader, Henley & Roper, Separation Process Principles (summation equations; Murphree efficiency)"
# The linear steady-state solve reaches ~1e-12; closure errors from the bug are O(1e-2).
TOLERANCE = 1e-6


def _steady_state(nstages, K, eff, x_in, y_in, L, H):
    import numpy as np
    from scipy.optimize import root
    from PharmaPy.DynamicExtraction import DynamicExtractor
    from PharmaPy.Commons import unpack_discretized

    Tref, Tin = 298.15, 310.0
    K = np.asarray(K, float)
    x_in = np.asarray(x_in, float)
    y_in = np.asarray(y_in, float)
    nc = len(K)
    cp = 2.0 * np.ones(nc)

    class _Liq:
        name_species = ['A', 'B', 'C'][:nc]
        temp = Tin

        def getEnthalpy(self, mole_frac=None, temp=None, basis='mole', **kw):
            mf = np.asarray(mole_frac, float)
            T = np.asarray(temp, float)
            return (mf @ cp[:mf.shape[-1]]) * (T - Tref)

    def kf(x_light, x_heavy, temp):
        return np.ones_like(np.asarray(x_light, float)) * K

    ext = DynamicExtractor(nstages, k_fun=kf, eff=eff, gamma_model='ideal')
    ext.Liquid_1 = _Liq()
    ext.name_species = list(_Liq.name_species)
    ext.num_comp = nc
    ext.nomenclature()
    ext.target_states = {'x_light': 'x_i', 'x_heavy': 'y_i',
                         'light_phase': 'feed', 'heavy_phase': 'solvent'}
    ext.fixed_vals = {'H_R': 5.0, 'H_E': 4.0}
    inputs = {'feed': {'Inlet': {'mole_flow': float(L), 'temp': Tin, 'mole_frac': x_in}},
              'solvent': {'Inlet': {'mole_flow': float(H), 'temp': Tin, 'mole_frac': y_in}}}
    ext.get_inputs = lambda time: inputs

    x0 = 0.5 * (x_in + y_in)
    guesses = {'x_i': x0, 'y_i': K * x0,
               'u_int': [9.0 * cp.mean() * (Tin - Tref)], 'temp': [Tin]}
    row = []
    for name, dim in zip(ext.name_states, ext.dim_states):
        g = np.asarray(guesses.get(name, np.zeros(dim)), float).ravel()
        if g.size != dim:
            g = np.resize(g, dim)
        row.append(g)
    s0 = np.tile(np.concatenate(row), nstages)

    def f(s):
        return np.asarray(ext.unit_model(0.0, s, np.zeros_like(s)), float).ravel()

    sol = root(f, s0, method='hybr', options={'xtol': 1e-13, 'maxfev': 20000})
    if not np.all(np.isfinite(sol.x)) or np.max(np.abs(f(sol.x))) > 1e-7:
        return None, None
    di = unpack_discretized(sol.x, ext.dim_states, ext.name_states)
    x = np.atleast_2d(np.asarray(di['x_i'], float))
    y = np.atleast_2d(np.asarray(di['y_i'], float))
    if x.shape[1] == nc - 1:
        x = np.column_stack((x, 1 - x.sum(axis=1)))
    if y.shape[1] == nc - 1:
        y = np.column_stack((y, 1 - y.sum(axis=1)))
    return x, y


def residual() -> float:
    import numpy as np
    x, y = _steady_state(2, [0.5, 1.8, 0.9], 0.75,
                         [0.3, 0.4, 0.3], [0.2, 0.05, 0.75], 7.0, 5.0)
    if x is None:
        return 1.0  # no physical steady state could be found
    return float(max(np.max(np.abs(x.sum(axis=1) - 1.0)),
                     np.max(np.abs(y.sum(axis=1) - 1.0))))

```
</details>


## #46: High: [Crystallizers] MSMPR concentration balance uses solid density in the liquid transfer term

Category: conservation · touched: `PharmaPy/Crystallizers.py` · pre `a22375d171` → post `91f829dead`


### i46_c1: For a closed liquid with constant density, if all liquid species are included and their concentrations sum to the liquid density, crystallization changes their individual concentrations but leaves their sum unchanged.

**Statement.** In a closed MSMPR (zero flow) whose liquid has constant density, removing solute by crystallization must leave the sum of liquid mass concentrations equal to the liquid density, so the sum of all dc_j/dt must be zero.

$$
\sum_j \frac{dc_j}{dt} = -\frac{\dot m_{cr}}{\phi}\left(1 - \frac{\sum_j c_j}{\rho_L}\right) = 0 \quad \text{when } \sum_j c_j = \rho_L
$$

**Symbols.** c_j: liquid-phase mass concentration of species j [kg/m^3 liquid]; rho_L: liquid density [kg/m^3]; \dot m_{cr}: crystallization mass rate per unit slurry volume [kg/m^3/s]; phi: liquid volume fraction of the slurry [-]

**Assumptions.**
- Zero inlet/outlet flow, so only the crystallization transfer term acts
- The liquid density is constant, so its volume equals its mass divided by rho_L; the concentrations satisfy sum_j c_j = rho_L
- Crystallization takes solute mass out of the liquid only; the liquid volume shrinks by (mass removed)/rho_L
- The crystal (solid) density has no effect on liquid-phase concentrations

**Code under test.** PharmaPy/Crystallizers.py: MSMPR.material_balances; the candidate calls it directly and checks the sum of dmat[4:]. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The independent mass and volume balances imply the stated closure when the total liquid concentration equals the constant liquid density. The candidate selects concentrations summing to rho_liq and checks that their derivative sum is zero. The implementation currently uses solid density in the liquid transfer correction, so changing rho_sol from rho_liq produces a nonzero residual and the check can detect the issue.

**Problems noted.**
- The closure requires that all liquid species are represented in mass_conc; omitted species would invalidate the sum-equals-density condition.
- The fixed-rate stub isolates the liquid balance and does not test whether the crystallization kinetics compute the correct transfer rate.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.654); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (MSMPR population and mass balances)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
import sys
import types

import numpy as np

ISSUE = 46
KIND = "balance_closure"
STATEMENT = ("In a closed MSMPR (zero flow) whose liquid has constant density, "
             "removing solute by crystallization must leave the sum of liquid "
             "mass concentrations equal to the liquid density, so the sum of "
             "all dc_j/dt must be zero.")
EQUATION = r"\sum_j \frac{dc_j}{dt} = -\frac{\dot m_{cr}}{\phi}\left(1 - \frac{\sum_j c_j}{\rho_L}\right) = 0 \quad \text{when } \sum_j c_j = \rho_L"
SYMBOLS = ("c_j: liquid-phase mass concentration of species j [kg/m^3 liquid]; "
           "rho_L: liquid density [kg/m^3]; "
           "\\dot m_{cr}: crystallization mass rate per unit slurry volume [kg/m^3/s]; "
           "phi: liquid volume fraction of the slurry [-]")
ASSUMPTIONS = [
    "Zero inlet/outlet flow, so only the crystallization transfer term acts",
    "The liquid density is constant, so its volume equals its mass divided by rho_L; the concentrations satisfy sum_j c_j = rho_L",
    "Crystallization takes solute mass out of the liquid only; the liquid volume shrinks by (mass removed)/rho_L",
    "The crystal (solid) density has no effect on liquid-phase concentrations",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (MSMPR population and mass balances)"
# Purely algebraic evaluation of one RHS call; round-off is about 1e-13 relative.
TOLERANCE = 1e-6


def _import_msmpr():
    missing = object()
    saved = {}
    try:
        from assimulo.problem import Explicit_Problem  # noqa: F401
        from assimulo.solvers import CVode  # noqa: F401
    except ImportError:
        for name in ("assimulo", "assimulo.problem", "assimulo.solvers"):
            saved[name] = sys.modules.get(name, missing)
            sys.modules[name] = types.ModuleType(name)
        sys.modules["assimulo"].problem = sys.modules["assimulo.problem"]
        sys.modules["assimulo"].solvers = sys.modules["assimulo.solvers"]
        sys.modules["assimulo.problem"].Explicit_Problem = object
        sys.modules["assimulo.solvers"].CVode = object
    try:
        from PharmaPy.Crystallizers import MSMPR
    finally:
        for name, prev in reversed(list(saved.items())):
            if prev is missing:
                sys.modules.pop(name, None)
            else:
                sys.modules[name] = prev
    return MSMPR


def _dcdt(rho_liq, rho_sol, conc, transf, vol_flow, conc_in, mu3, kv):
    MSMPR = _import_msmpr()

    class _Solid:
        pass

    class _Liquid:
        def getDensity(self, temp=None, *a, **k):
            return rho_liq

        def updatePhase(self, **k):
            pass

    solid = _Solid()
    solid.kv = kv
    solid.moments = np.zeros(4)

    cr = MSMPR.__new__(MSMPR)
    cr.method = 'moments'
    cr.num_distr = 4
    cr.basis = 'mass_conc'
    cr.scale = 1.0
    cr.rad = 0.0
    cr.Solid_1 = solid
    cr.Liquid_1 = _Liquid()
    cr.target_ind = 0
    kron = np.zeros(len(conc))
    kron[0] = 1.0
    cr.kron_jtg = kron
    cr.method_of_moments = lambda *a, **k: (np.zeros(4), np.atleast_1d(float(transf)))

    u_inputs = {'Inlet': {'vol_flow': vol_flow, 'mu_n': np.zeros(4), 'temp': 300.0},
                'Liquid_1': {'mass_conc': np.asarray(conc_in, dtype=float)}}
    rhos = [np.array([rho_liq, rho_sol]), np.array([rho_liq, rho_sol])]
    mu_n = np.array([0.0, 0.0, 0.0, mu3])
    dmat, _ = cr.material_balances(
        0.0, None, u_inputs, rhos, mu_n=mu_n, distrib=np.zeros(4),
        mass_conc=np.asarray(conc, dtype=float), temp=300.0, temp_ht=None,
        vol=1.0e-3, phi_in=np.array([1.0, 0.0]))
    return np.asarray(dmat[4:], dtype=float)


def residual() -> float:
    rho_liq = 900.0    # [kg/m^3]
    kv, mu3 = 0.5, 0.2  # phi = 0.9
    phi = 1 - kv * mu3
    transf = 0.5       # [kg/m^3/s]
    conc = np.array([120.0, 30.0, 750.0])  # sums to rho_liq
    worst = 0.0
    for rho_sol in (1400.0, 2600.0):
        d = _dcdt(rho_liq, rho_sol, conc, transf, 0.0, conc, mu3, kv)
        worst = max(worst, abs(np.sum(d)) / (transf / phi))
    return float(worst)

```
</details>


### i46_c2: A closed liquid phase loses target-species mass to crystallization while its volume contracts according to liquid density; differentiating concentration as mass divided by liquid volume gives the stated species-wise derivative.

**Statement.** In a closed MSMPR, each species' mass in the liquid changes only by crystallization (target species), while the liquid volume shrinks by the crystallized mass divided by the liquid density. That fixes each dc_j/dt exactly.

$$
\frac{d(c_j V_L)}{dt} = -\dot m_{cr} V \delta_{jt},\quad \frac{dV_L}{dt} = -\frac{\dot m_{cr} V}{\rho_L},\ V_L=\phi V \;\Rightarrow\; \frac{dc_j}{dt} = -\frac{\dot m_{cr}}{\phi}\left(\delta_{jt} - \frac{c_j}{\rho_L}\right)
$$

**Symbols.** c_j: liquid mass concentration of species j [kg/m^3 liquid]; V_L: liquid volume [m^3]; V: slurry volume [m^3]; phi = V_L/V [-]; \dot m_{cr}: crystallization mass rate per unit slurry volume [kg/m^3/s]; delta_{jt}: 1 for the crystallizing species, 0 otherwise; rho_L: liquid density [kg/m^3]

**Assumptions.**
- Zero inlet/outlet flow (closed vessel at this instant)
- Constant liquid density, so the liquid volume lost equals the crystallized mass divided by rho_L
- Only the target species crystallizes; the other species' masses in the liquid are conserved
- mass_conc basis; the crystal density has no effect on liquid concentrations

**Code under test.** PharmaPy/Crystallizers.py: MSMPR.material_balances; the candidate compares its returned concentration derivatives dmat[4:] with an independently derived species-wise balance. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The expected derivative follows from differentiating c_j=m_j/V_L and applying separate species-mass and liquid-volume balances. The candidate computes that expression from the input transfer rate, concentrations, liquid density, and liquid fraction, then compares it against the method output. The current solid-density denominator violates the independently derived expression.

**Problems noted.**
- The formula assumes concentrations are on a liquid-volume basis and that only the target species transfers to solids, consistent with this model's stated basis and target selection.
- The fixed-rate stub isolates the liquid balance and does not test whether the crystallization kinetics compute the correct transfer rate.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.282); post: pass (1.46e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (MSMPR population and mass balances)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
import sys
import types

import numpy as np

ISSUE = 46
KIND = "balance_closure"
STATEMENT = ("In a closed MSMPR, each species' mass in the liquid changes only "
             "by crystallization (target species), while the liquid volume "
             "shrinks by the crystallized mass divided by the liquid density. "
             "That fixes each dc_j/dt exactly.")
EQUATION = r"\frac{d(c_j V_L)}{dt} = -\dot m_{cr} V \delta_{jt},\quad \frac{dV_L}{dt} = -\frac{\dot m_{cr} V}{\rho_L},\ V_L=\phi V \;\Rightarrow\; \frac{dc_j}{dt} = -\frac{\dot m_{cr}}{\phi}\left(\delta_{jt} - \frac{c_j}{\rho_L}\right)"
SYMBOLS = ("c_j: liquid mass concentration of species j [kg/m^3 liquid]; "
           "V_L: liquid volume [m^3]; V: slurry volume [m^3]; phi = V_L/V [-]; "
           "\\dot m_{cr}: crystallization mass rate per unit slurry volume [kg/m^3/s]; "
           "delta_{jt}: 1 for the crystallizing species, 0 otherwise; "
           "rho_L: liquid density [kg/m^3]")
ASSUMPTIONS = [
    "Zero inlet/outlet flow (closed vessel at this instant)",
    "Constant liquid density, so the liquid volume lost equals the crystallized mass divided by rho_L",
    "Only the target species crystallizes; the other species' masses in the liquid are conserved",
    "mass_conc basis; the crystal density has no effect on liquid concentrations",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (MSMPR population and mass balances)"
# Single algebraic RHS evaluation; round-off is about 1e-13 relative.
TOLERANCE = 1e-6


def _import_msmpr():
    missing = object()
    saved = {}
    try:
        from assimulo.problem import Explicit_Problem  # noqa: F401
        from assimulo.solvers import CVode  # noqa: F401
    except ImportError:
        for name in ("assimulo", "assimulo.problem", "assimulo.solvers"):
            saved[name] = sys.modules.get(name, missing)
            sys.modules[name] = types.ModuleType(name)
        sys.modules["assimulo"].problem = sys.modules["assimulo.problem"]
        sys.modules["assimulo"].solvers = sys.modules["assimulo.solvers"]
        sys.modules["assimulo.problem"].Explicit_Problem = object
        sys.modules["assimulo.solvers"].CVode = object
    try:
        from PharmaPy.Crystallizers import MSMPR
    finally:
        for name, prev in reversed(list(saved.items())):
            if prev is missing:
                sys.modules.pop(name, None)
            else:
                sys.modules[name] = prev
    return MSMPR


def _dcdt(rho_liq, rho_sol, conc, transf, vol_flow, conc_in, mu3, kv):
    MSMPR = _import_msmpr()

    class _Solid:
        pass

    class _Liquid:
        def getDensity(self, temp=None, *a, **k):
            return rho_liq

        def updatePhase(self, **k):
            pass

    solid = _Solid()
    solid.kv = kv
    solid.moments = np.zeros(4)

    cr = MSMPR.__new__(MSMPR)
    cr.method = 'moments'
    cr.num_distr = 4
    cr.basis = 'mass_conc'
    cr.scale = 1.0
    cr.rad = 0.0
    cr.Solid_1 = solid
    cr.Liquid_1 = _Liquid()
    cr.target_ind = 0
    kron = np.zeros(len(conc))
    kron[0] = 1.0
    cr.kron_jtg = kron
    cr.method_of_moments = lambda *a, **k: (np.zeros(4), np.atleast_1d(float(transf)))

    u_inputs = {'Inlet': {'vol_flow': vol_flow, 'mu_n': np.zeros(4), 'temp': 300.0},
                'Liquid_1': {'mass_conc': np.asarray(conc_in, dtype=float)}}
    rhos = [np.array([rho_liq, rho_sol]), np.array([rho_liq, rho_sol])]
    mu_n = np.array([0.0, 0.0, 0.0, mu3])
    dmat, _ = cr.material_balances(
        0.0, None, u_inputs, rhos, mu_n=mu_n, distrib=np.zeros(4),
        mass_conc=np.asarray(conc, dtype=float), temp=300.0, temp_ht=None,
        vol=1.0e-3, phi_in=np.array([1.0, 0.0]))
    return np.asarray(dmat[4:], dtype=float)


def residual() -> float:
    rho_liq = 1050.0   # [kg/m^3]
    rho_sol = 1500.0   # [kg/m^3], crystal density (should be irrelevant)
    kv, mu3 = 0.5, 0.3  # phi = 0.85
    phi = 1 - kv * mu3
    transf = 0.8       # [kg/m^3/s]
    conc = np.array([200.0, 50.0, 800.0])  # [kg/m^3]
    delta = np.array([1.0, 0.0, 0.0])

    # Expected from the species-mass + liquid-volume balances
    expected = -(transf / phi) * (delta - conc / rho_liq)

    d = _dcdt(rho_liq, rho_sol, conc, transf, 0.0, conc, mu3, kv)
    scale = max(np.max(np.abs(expected)), 1e-30)
    return float(np.max(np.abs(d - expected)) / scale)

```
</details>


### i46_c3: At fixed crystallization mass rate, liquid composition, liquid fraction, and flows, the liquid-phase concentration derivatives do not depend directly on crystal density.

**Statement.** With the crystallization mass rate, the liquid state and the flows held fixed, the liquid-phase concentration derivatives of an MSMPR must not depend on the crystal (solid) density.

$$
\left.\frac{\partial}{\partial \rho_S}\frac{dc_j}{dt}\right|_{\dot m_{cr},\,c,\,\phi,\,Q} = 0
$$

**Symbols.** c_j: liquid mass concentration of species j [kg/m^3]; rho_S: crystal (solid) density [kg/m^3]; \dot m_{cr}: crystallization mass rate per unit slurry volume [kg/m^3/s]; phi: liquid volume fraction [-]; Q: inlet volumetric flow [m^3/s]

**Assumptions.**
- The liquid balance takes mass from crystallization at a given rate; how much volume the crystals occupy affects only the solid phase
- The liquid volume lost by crystallization is set by the liquid density, not the solid density
- The kinetics are replaced by a fixed mass-transfer rate, so rho_S cannot enter through the kinetics
- mass_conc basis; the inlet is solid-free liquid

**Code under test.** PharmaPy/Crystallizers.py: MSMPR.material_balances; the candidate calls it twice with different solid densities and compares dmat[4:]. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The liquid balance uses liquid density to convert transferred mass into liquid-volume change; crystal density is not part of that conversion. Holding rate and liquid fraction fixed therefore requires identical liquid concentration derivatives for the two solid densities. The current denominator uses solid density, so this metamorphic comparison can detect the bug. The fixed-rate stub prevents a density dependence in kinetics from confounding the check.

**Problems noted.**
- The relation is conditional: if changing crystal density also changed the held-fixed transfer rate or liquid fraction, the two outputs need not match.
- The fixed-rate stub isolates the balance and does not test whether the full kinetics introduce a density dependence.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.468); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (MSMPR population and mass balances)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
import sys
import types

import numpy as np

ISSUE = 46
KIND = "metamorphic"
STATEMENT = ("With the crystallization mass rate, the liquid state and the flows "
             "held fixed, the liquid-phase concentration derivatives of an MSMPR "
             "must not depend on the crystal (solid) density.")
EQUATION = r"\left.\frac{\partial}{\partial \rho_S}\frac{dc_j}{dt}\right|_{\dot m_{cr},\,c,\,\phi,\,Q} = 0"
SYMBOLS = ("c_j: liquid mass concentration of species j [kg/m^3]; "
           "rho_S: crystal (solid) density [kg/m^3]; "
           "\\dot m_{cr}: crystallization mass rate per unit slurry volume [kg/m^3/s]; "
           "phi: liquid volume fraction [-]; Q: inlet volumetric flow [m^3/s]")
ASSUMPTIONS = [
    "The liquid balance takes mass from crystallization at a given rate; how much volume the crystals occupy affects only the solid phase",
    "The liquid volume lost by crystallization is set by the liquid density, not the solid density",
    "The kinetics are replaced by a fixed mass-transfer rate, so rho_S cannot enter through the kinetics",
    "mass_conc basis; the inlet is solid-free liquid",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (MSMPR population and mass balances)"
# Two algebraic RHS evaluations differing only in rho_S; round-off is about 1e-13 relative.
TOLERANCE = 1e-6


def _import_msmpr():
    missing = object()
    saved = {}
    try:
        from assimulo.problem import Explicit_Problem  # noqa: F401
        from assimulo.solvers import CVode  # noqa: F401
    except ImportError:
        for name in ("assimulo", "assimulo.problem", "assimulo.solvers"):
            saved[name] = sys.modules.get(name, missing)
            sys.modules[name] = types.ModuleType(name)
        sys.modules["assimulo"].problem = sys.modules["assimulo.problem"]
        sys.modules["assimulo"].solvers = sys.modules["assimulo.solvers"]
        sys.modules["assimulo.problem"].Explicit_Problem = object
        sys.modules["assimulo.solvers"].CVode = object
    try:
        from PharmaPy.Crystallizers import MSMPR
    finally:
        for name, prev in reversed(list(saved.items())):
            if prev is missing:
                sys.modules.pop(name, None)
            else:
                sys.modules[name] = prev
    return MSMPR


def _dcdt(rho_liq, rho_sol, conc, transf, vol_flow, conc_in, mu3, kv):
    MSMPR = _import_msmpr()

    class _Solid:
        pass

    class _Liquid:
        def getDensity(self, temp=None, *a, **k):
            return rho_liq

        def updatePhase(self, **k):
            pass

    solid = _Solid()
    solid.kv = kv
    solid.moments = np.zeros(4)

    cr = MSMPR.__new__(MSMPR)
    cr.method = 'moments'
    cr.num_distr = 4
    cr.basis = 'mass_conc'
    cr.scale = 1.0
    cr.rad = 0.0
    cr.Solid_1 = solid
    cr.Liquid_1 = _Liquid()
    cr.target_ind = 0
    kron = np.zeros(len(conc))
    kron[0] = 1.0
    cr.kron_jtg = kron
    cr.method_of_moments = lambda *a, **k: (np.zeros(4), np.atleast_1d(float(transf)))

    u_inputs = {'Inlet': {'vol_flow': vol_flow, 'mu_n': np.zeros(4), 'temp': 300.0},
                'Liquid_1': {'mass_conc': np.asarray(conc_in, dtype=float)}}
    rhos = [np.array([rho_liq, rho_sol]), np.array([rho_liq, rho_sol])]
    mu_n = np.array([0.0, 0.0, 0.0, mu3])
    dmat, _ = cr.material_balances(
        0.0, None, u_inputs, rhos, mu_n=mu_n, distrib=np.zeros(4),
        mass_conc=np.asarray(conc, dtype=float), temp=300.0, temp_ht=None,
        vol=1.0e-3, phi_in=np.array([1.0, 0.0]))
    return np.asarray(dmat[4:], dtype=float)


def residual() -> float:
    rho_liq = 1000.0          # [kg/m^3]
    kv, mu3 = 0.5, 0.16       # phi = 0.92
    transf = 0.6              # [kg/m^3/s]
    conc = np.array([180.0, 820.0])     # [kg/m^3]
    conc_in = np.array([250.0, 750.0])  # [kg/m^3]
    worst = 0.0
    for q in (0.0, 2.0e-6):   # [m^3/s], closed and flowing cases
        d_a = _dcdt(rho_liq, 1300.0, conc, transf, q, conc_in, mu3, kv)
        d_b = _dcdt(rho_liq, 2500.0, conc, transf, q, conc_in, mu3, kv)
        scale = max(np.max(np.abs(d_a)), np.max(np.abs(d_b)), 1e-30)
        worst = max(worst, float(np.max(np.abs(d_a - d_b)) / scale))
    return float(worst)

```
</details>


## #47: High: [Crystallizers] Keep composition residuals on the mass-concentration state basis

Category: units · touched: `PharmaPy/Crystallizers.py` · pre `6a9f01c34f` → post `872fd0db04`


### i47_c1: For a closed, well-mixed batch crystallizer with fixed liquid density and only pure solute A crystallizing, species inventories change only through crystallization, while liquid volume shrinks by the crystal mass rate divided by liquid density. The composition state remains a mass concentration for either kinetics basis.

**Statement.** In a closed batch crystallizer, the liquid inventory of every species changes only by the crystal mass formed, and the liquid volume shrinks by that mass over the liquid density, for either kinetics basis, because the composition state is always in kg/m**3.

$$
V_L\frac{dc_j}{dt} + c_j\frac{dV_L}{dt} = -\delta_{jA}\dot m_{cr},\qquad \rho_L\frac{dV_L}{dt} = -\dot m_{cr},\qquad \dot m_{cr} = 3 k_v \rho_s G \mu_2,\quad G = k_g\,\frac{x_A - x_A^{*}}{x_A^{*}},\quad x_A = \begin{cases} c_A/\rho_L & \text{mass\_frac}\\ c_A & \text{mass\_conc}\end{cases}
$$

**Symbols.** V_L: liquid volume [m**3]; c_j: liquid mass concentration of species j [kg/m**3]; t: time [s]; delta_jA: Kronecker delta selecting the crystallizing solute A [-]; m_cr: crystal mass formation rate [kg/s]; rho_L: liquid density [kg/m**3]; rho_s: crystal density [kg/m**3]; k_v: volume shape factor [-]; G: linear growth rate [m/s]; mu_2: total second moment of the CSD [m**2]; k_g: growth prefactor [um/s]; x_A, x_A*: kinetic solute composition and its solubility, [kg/kg] for mass_frac or [kg/m**3] for mass_conc

**Assumptions.**
- Closed, well-mixed batch vessel; no feed or withdrawal
- Only solute A crystallizes; the crystals are pure A
- Crystallized mass leaves the liquid at the liquid density (ideal volume removal)
- No nucleation (zero primary and secondary prefactors) and size-independent growth, so dm/dt = 3 kv rho_s G mu_2
- Linear relative-supersaturation growth with zero activation energy; the solubility is set to half the current kinetic composition, so G = k_g = 1 um/s exactly
- The composition state is mass concentration [kg/m**3] for both basis options; basis selects only the kinetics input (c/rho_L for mass_frac)
- mu_2 = 0.285 m**2 is the trapezoidal second moment of the seed [1e7, 2e7, 1e7] #/um on the grid [10, 20, 40] um

**Code under test.** BatchCryst.unit_model, via both moments and 1D-FVM paths and both kinetics bases. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **fragile**, high confidence. The inventory closure follows from the concentration and volume derivatives: the concentration dilution term cancels the liquid-volume shrinkage term, leaving only the crystallization sink for species A. The code keeps the state in mass concentration and converts to mass fraction only at the kinetics boundary. The check exercises the touched Batch path and would detect the erroneous returned-derivative density division. It is fragile because its independently calculated second moment uses a trapezoidal quadrature convention that is not fixed by the physical law and is also the convention used to construct the phase moments; changing that convention could alter the expected crystal rate.

**Problems noted.**
- The expected \mu_2=0.285 m^2 is a trapezoidal approximation from the specified grid, not a convention-independent physical value; a valid change in moment quadrature could make this check fail.
- The closure presumes constant liquid density over the instantaneous balance, as the fixture does.

**Execution.** did not trigger (holds before and after). Pre: pass (0); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph, A. D. and Larson, M. A., Theory of Particulate Processes, 2nd ed., Academic Press (1988), batch crystallizer population and mass balances

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
ISSUE = 47
KIND = "balance_closure"
STATEMENT = ("In a closed batch crystallizer, the liquid inventory of every species changes only by the "
             "crystal mass formed, and the liquid volume shrinks by that mass over the liquid density, "
             "for either kinetics basis, because the composition state is always in kg/m**3.")
EQUATION = (r"V_L\frac{dc_j}{dt} + c_j\frac{dV_L}{dt} = -\delta_{jA}\dot m_{cr},\qquad "
            r"\rho_L\frac{dV_L}{dt} = -\dot m_{cr},\qquad "
            r"\dot m_{cr} = 3 k_v \rho_s G \mu_2,\quad G = k_g\,\frac{x_A - x_A^{*}}{x_A^{*}},\quad "
            r"x_A = \begin{cases} c_A/\rho_L & \text{mass\_frac}\\ c_A & \text{mass\_conc}\end{cases}")
SYMBOLS = ("V_L: liquid volume [m**3]; c_j: liquid mass concentration of species j [kg/m**3]; "
           "t: time [s]; delta_jA: Kronecker delta selecting the crystallizing solute A [-]; "
           "m_cr: crystal mass formation rate [kg/s]; rho_L: liquid density [kg/m**3]; "
           "rho_s: crystal density [kg/m**3]; k_v: volume shape factor [-]; G: linear growth rate [m/s]; "
           "mu_2: total second moment of the CSD [m**2]; k_g: growth prefactor [um/s]; "
           "x_A, x_A*: kinetic solute composition and its solubility, [kg/kg] for mass_frac or [kg/m**3] for mass_conc")
ASSUMPTIONS = [
    "Closed, well-mixed batch vessel; no feed or withdrawal",
    "Only solute A crystallizes; the crystals are pure A",
    "Crystallized mass leaves the liquid at the liquid density (ideal volume removal)",
    "No nucleation (zero primary and secondary prefactors) and size-independent growth, so dm/dt = 3 kv rho_s G mu_2",
    "Linear relative-supersaturation growth with zero activation energy; the solubility is set to half the current "
    "kinetic composition, so G = k_g = 1 um/s exactly",
    "The composition state is mass concentration [kg/m**3] for both basis options; basis selects only the kinetics "
    "input (c/rho_L for mass_frac)",
    "mu_2 = 0.285 m**2 is the trapezoidal second moment of the seed [1e7, 2e7, 1e7] #/um on the grid [10, 20, 40] um",
]
REFERENCE = ("Randolph, A. D. and Larson, M. A., Theory of Particulate Processes, 2nd ed., Academic Press (1988), "
             "batch crystallizer population and mass balances")
TOLERANCE = 1e-9  # direct algebra with no solver; float64 roundoff is ~1e-14 relative, and a 1/rho_L slip gives O(1)


def residual() -> float:
    import numpy as np
    from PharmaPy.Crystallizers import BatchCryst
    from PharmaPy.Kinetics import CrystKinetics
    from PharmaPy.Phases import LiquidPhase, SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    temp = 310.0                               # [K]
    vol_liq = 2.0                              # [m**3]
    kv = 0.5                                   # [-]
    grid = np.array([10.0, 20.0, 40.0])        # [um]
    distrib = np.array([1e7, 2e7, 1e7])        # [#/um]
    growth = 1.0                               # [um/s]
    mu2 = 0.285                                # [m**2], independent trapezoid of x**2 f
    c_target = 4.0                             # [kg/m**3]

    worst = 0.0
    for basis in ("mass_frac", "mass_conc"):
        for method in ("moments", "1D-FVM"):
            unit = BatchCryst("A", method=method, basis=basis,
                              controls={"temp": lambda time: temp + np.zeros_like(time)})
            liquid = LiquidPhase(path, temp=temp, vol=vol_liq,
                                 mass_frac=[0.1, 0.1, 0.1, 0.1, 0.6])
            solid = SolidPhase(path, temp=temp, x_distrib=grid, distrib=distrib,
                               kv=kv, mass_frac=[1, 0, 0, 0, 0])
            unit.Phases = (liquid, solid)
            tgt = unit.target_ind

            conc = np.array(liquid.mass_conc, dtype=float).copy()
            conc[tgt] = c_target
            # Same phase update unit_model performs, used only to read the liquid density
            unit.Liquid_1.updatePhase(mass_conc=conc)
            unit.Liquid_1.temp = temp
            rho_l = float(unit.Liquid_1.getDensity())

            if basis == "mass_frac":
                sat = 0.5 * c_target / rho_l      # [kg/kg], relative supersaturation = 1
            else:
                sat = 0.5 * c_target              # [kg/m**3], relative supersaturation = 1
            unit.Kinetics = CrystKinetics(coeff_solub=[sat], growth=(growth, 0.0, 1.0))
            unit.Kinetics.target_idx = tgt
            unit.num_species = len(conc)
            unit.x_grid = grid
            unit.dx = unit.Slurry.dx

            if method == "moments":
                pop = np.asarray(solid.moments, dtype=float) * 1e6 ** np.arange(unit.num_distr)
            else:
                pop = np.asarray(solid.distrib, dtype=float) * 1.0
            states = np.concatenate((pop, conc, [vol_liq]))

            rhs = np.asarray(unit.unit_model(0.0, states), dtype=float)
            nd = unit.num_distr
            ns = len(conc)
            dconc = rhs[nd:nd + ns]
            dvol = rhs[nd + ns]

            rho_s = float(unit.Solid_1.getDensity())
            m_cr = 3.0 * kv * rho_s * growth * 1e-6 * mu2   # [kg/s]

            delta = np.zeros(ns)
            delta[tgt] = 1.0

            r_vol = abs(rho_l * dvol + m_cr) / m_cr
            r_sp = np.max(np.abs(vol_liq * dconc + conc * dvol + delta * m_cr)) / m_cr
            worst = max(worst, float(r_vol), float(r_sp))

    if not np.isfinite(worst):
        return float("inf")
    return worst

```
</details>


### i47_c2: For a well-mixed, constant-volume MSMPR with the stated inlet and withdrawal convention, liquid concentration derivatives satisfy the CSTR species balance with a crystallization sink/source term. The kinetics basis selects the input composition scale and does not change the concentration-state derivative basis.

**Statement.** In an MSMPR crystallizer, basis='mass_frac' only rescales the kinetics input to c/rho_L. For the same crystallization rate, the composition residual equals the liquid-phase CSTR species balance in kg/m**3/s, whichever basis is chosen.

$$
\phi\frac{dc_j}{dt} = \tau^{-1}\left(\phi_{in}c_{in,j} - \phi c_j\right) - R\left(\delta_{jA} - \frac{c_j}{\rho_L}\right),\quad \phi = 1 - k_v\mu_3,\quad R = 3k_v\rho_s G\mu_2,\quad x^{kin}_j = \begin{cases} c_j/\rho_L & \text{mass\_frac}\\ c_j & \text{mass\_conc}\end{cases}
$$

**Symbols.** c_j, c_in_j: tank and inlet liquid mass concentrations [kg/m**3]; t: time [s]; phi, phi_in: tank and inlet liquid volume fractions [-]; tau^-1 = Q/V: inverse residence time [1/s]; R: crystallization mass rate per slurry volume [kg/m**3/s]; delta_jA: Kronecker delta for solute A [-]; rho_L: liquid density [kg/m**3]; rho_s: crystal density [kg/m**3]; k_v: shape factor [-]; mu_2, mu_3: slurry-specific moments [m**2/m**3], [m**3/m**3]; G: growth rate [m/s]; x_kin: composition passed to the kinetics

**Assumptions.**
- Well-mixed, constant-volume MSMPR; mixed-product withdrawal at tank composition
- Only solute A crystallizes as pure crystals; crystallized mass removes liquid volume at rho_L
- Size-independent growth with no nucleation; stub kinetics return a constant G = 20 um/s that does not depend on the input, so rates are identical across bases
- The composition state is mass concentration [kg/m**3] for both basis options
- Fixture: tau^-1 = 0.01 1/s, phi = 0.9, phi_in = 0.95, rho_L = 1000, rho_s = 1500 kg/m**3, giving R = 0.09 kg/m**3/s and dc/dt = (0.503, 0.1245)/0.9 kg/m**3/s, computed by hand

**Code under test.** MSMPR.material_balances, checking concentration derivatives, returned crystallization rate, and the composition passed into kinetics for both basis settings. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The expected derivatives are computed independently from the CSTR flow balance and crystallization term. The arithmetic matches the implemented liquid-volume-fraction balance, and the stub kinetics make the crystallization rate identical across bases while allowing the check to verify the mass-fraction kinetics input conversion. The returned derivative is compared in kg/m^3/s, as required by the declared concentration state.

**Problems noted.**
- The equal-rate comparison depends on the fixture's constant-growth kinetics ignoring composition; it is not a claim that arbitrary kinetics produce equal rates under the two input bases.
- The fixture directly supplies moment values and therefore does not check how moments are derived from a size distribution.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.999); post: pass (1.99e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph, A. D. and Larson, M. A., Theory of Particulate Processes, 2nd ed., Academic Press (1988), MSMPR crystallizer mass balance

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
ISSUE = 47
KIND = "dimensional"
STATEMENT = ("In an MSMPR crystallizer, basis='mass_frac' only rescales the kinetics input to c/rho_L. "
             "For the same crystallization rate, the composition residual equals the liquid-phase "
             "CSTR species balance in kg/m**3/s, whichever basis is chosen.")
EQUATION = (r"\phi\frac{dc_j}{dt} = \tau^{-1}\left(\phi_{in}c_{in,j} - \phi c_j\right) "
            r"- R\left(\delta_{jA} - \frac{c_j}{\rho_L}\right),\quad "
            r"\phi = 1 - k_v\mu_3,\quad R = 3k_v\rho_s G\mu_2,\quad "
            r"x^{kin}_j = \begin{cases} c_j/\rho_L & \text{mass\_frac}\\ c_j & \text{mass\_conc}\end{cases}")
SYMBOLS = ("c_j, c_in_j: tank and inlet liquid mass concentrations [kg/m**3]; t: time [s]; "
           "phi, phi_in: tank and inlet liquid volume fractions [-]; tau^-1 = Q/V: inverse residence time [1/s]; "
           "R: crystallization mass rate per slurry volume [kg/m**3/s]; delta_jA: Kronecker delta for solute A [-]; "
           "rho_L: liquid density [kg/m**3]; rho_s: crystal density [kg/m**3]; k_v: shape factor [-]; "
           "mu_2, mu_3: slurry-specific moments [m**2/m**3], [m**3/m**3]; G: growth rate [m/s]; "
           "x_kin: composition passed to the kinetics")
ASSUMPTIONS = [
    "Well-mixed, constant-volume MSMPR; mixed-product withdrawal at tank composition",
    "Only solute A crystallizes as pure crystals; crystallized mass removes liquid volume at rho_L",
    "Size-independent growth with no nucleation; stub kinetics return a constant G = 20 um/s that does not "
    "depend on the input, so rates are identical across bases",
    "The composition state is mass concentration [kg/m**3] for both basis options",
    "Fixture: tau^-1 = 0.01 1/s, phi = 0.9, phi_in = 0.95, rho_L = 1000, rho_s = 1500 kg/m**3, giving R = 0.09 kg/m**3/s "
    "and dc/dt = (0.503, 0.1245)/0.9 kg/m**3/s, computed by hand",
]
REFERENCE = ("Randolph, A. D. and Larson, M. A., Theory of Particulate Processes, 2nd ed., Academic Press (1988), "
             "MSMPR crystallizer mass balance")
TOLERANCE = 1e-9  # direct algebra; roundoff is ~1e-15 relative, and a spurious 1/rho_L gives about 1 relative


def residual() -> float:
    import numpy as np
    from PharmaPy.Crystallizers import MSMPR

    rho_liq, rho_sol = 1000.0, 1500.0   # [kg/m**3]

    class _Liquid:
        def getDensity(self, *args, **kwargs):
            return rho_liq

        def updatePhase(self, *args, **kwargs):
            return None

    class _Solid:
        kv = 0.5

        def getDensity(self, *args, **kwargs):
            return rho_sol

    class _Kin:
        def __init__(self):
            self.seen = []

        def get_kinetics(self, conc, temp, kv, moms, *args, **kwargs):
            self.seen.append(np.array(conc, dtype=float).copy())
            return 0.0, 20.0, 0.0      # [#/m**3/s], [um/s], [um/s]

        def alpha_fn(self, conc):
            return 1.0

    tank_raw = np.array([1.0e10, 5.0e11, 2.0e12, 2.0e17])     # [um**n/m**3]
    tank_si = tank_raw * (1e-6) ** np.arange(4)                # [m**n/m**3]
    inlet_mom = np.array([2.0e9, 1.0e5, 0.5, 0.1])             # [m**n/m**3]
    c_tank = np.array([200.0, 50.0])                           # [kg/m**3]
    c_in = np.array([250.0, 60.0])                             # [kg/m**3]
    phi_in = np.array([0.95, 0.05])
    densities = [np.array([rho_liq, rho_sol]), np.array([990.0, rho_sol])]

    # Hand evaluation of the CSTR liquid balance (kg/m**3/s)
    # flow = 0.01*(c_in*0.95 - c*0.9) = (0.575, 0.12)
    # sink = 0.09*(delta - c/1000) = (0.072, -0.0045)
    expected_dc = np.array([0.503, 0.1245]) / 0.9
    expected_R = 0.09

    worst = 0.0
    for basis in ("mass_frac", "mass_conc"):
        unit = MSMPR.__new__(MSMPR)
        unit.num_distr = 4
        unit.num_species = 2
        unit.target_ind = 0
        unit.kron_jtg = np.array([1.0, 0.0])
        unit.basis = basis
        unit.method = "moments"
        unit.rad = 0.0
        unit.Liquid_1 = _Liquid()
        unit.Solid_1 = _Solid()
        kin = _Kin()
        unit._Kinetics = kin

        u_inputs = {"Inlet": {"vol_flow": 1.0e-5, "mu_n": inlet_mom.copy()},
                    "Liquid_1": {"mass_conc": c_in.copy()}}
        dmat, transf = unit.material_balances(
            time=0.0, params=None, u_inputs=u_inputs, rhos=densities,
            mu_n=tank_si.copy(), distrib=tank_raw.copy(), mass_conc=c_tank.copy(),
            temp=300.0, temp_ht=None, vol=1.0e-3, phi_in=phi_in)
        dmat = np.asarray(dmat, dtype=float)
        dc = dmat[4:6]

        r_dc = np.max(np.abs(dc - expected_dc) / np.abs(expected_dc))
        r_R = abs(float(np.ravel(transf)[0]) - expected_R) / expected_R
        expected_kin = c_tank / rho_liq if basis == "mass_frac" else c_tank
        if not kin.seen:
            return float("inf")
        r_kin = np.max(np.abs(kin.seen[-1] - expected_kin) / np.abs(expected_kin))
        worst = max(worst, float(r_dc), float(r_R), float(r_kin))

    if not np.isfinite(worst):
        return float("inf")
    return worst

```
</details>


### i47_c3: For a well-mixed semibatch vessel with liquid feed and no outflow, each liquid species inventory changes by feed minus crystallization. With constant tank liquid density, liquid volume changes by incoming liquid mass divided by that density, minus the volume displaced by crystallization.

**Statement.** In a semibatch crystallizer with liquid feed and no outflow, each species' liquid inventory changes by its feed rate minus the crystal mass formed, and the liquid mass changes by feed minus crystallization, for either kinetics basis, because the composition state is kg/m**3.

$$
V_L\frac{dc_j}{dt} + c_j\frac{dV_L}{dt} = Q\,\phi_{in}\,c_{in,j} - \delta_{jA}\dot m_{cr},\qquad \rho_L\frac{dV_L}{dt} = Q\,\phi_{in}\,\rho_{L,in} - \dot m_{cr},\qquad \dot m_{cr} = 3k_v\rho_s G\mu_2
$$

**Symbols.** V_L: liquid volume [m**3]; c_j, c_in_j: tank and feed liquid mass concentrations [kg/m**3]; t: time [s]; Q: feed volumetric flow [m**3/s]; phi_in: feed liquid volume fraction [-]; delta_jA: Kronecker delta for solute A [-]; m_cr: crystal mass formation rate [kg/s]; rho_L, rho_L_in: tank and feed liquid densities [kg/m**3]; rho_s: crystal density [kg/m**3]; k_v: shape factor [-]; G: growth rate [m/s]; mu_2: total second moment [m**2]

**Assumptions.**
- Well-mixed tank fed with slurry and no withdrawal
- Only solute A crystallizes as pure crystals; crystallized mass removes liquid volume at the tank liquid density
- Size-independent growth with no nucleation; stub kinetics return a constant G = 20 um/s, so m_cr = 1500*0.5*3*20e-6*2e-6 = 0.09 kg/s with mu_2 = 2e12 um**2
- The composition state is mass concentration [kg/m**3] for both basis options; mass_frac passes c/rho_L to the kinetics

**Code under test.** SemibatchCryst.material_balances, checking species inventory closure, liquid mass/volume balance, crystallization rate, and kinetics input under both bases. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. Combining the code's concentration and volume derivatives cancels the density-correction terms and yields the stated feed-minus-crystallization species inventory balance. The fixture independently computes feed species rates and crystal mass rate from its supplied moments, then verifies that mass_frac changes only the composition passed into kinetics. It exercises the semibatch derivative path affected by the issue.

**Problems noted.**
- The total liquid-mass equation assumes the fixture's fixed tank density; variable-density inventory requires accounting for density changes.
- The constant-growth stub makes the rate comparison across bases meaningful for this fixture but does not establish equal rates for composition-dependent kinetics.

**Execution.** did not trigger (holds before and after). Pre: pass (3.08e-16); post: pass (3.08e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph, A. D. and Larson, M. A., Theory of Particulate Processes, 2nd ed., Academic Press (1988), macroscopic population and mass balances for open crystallizers

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
ISSUE = 47
KIND = "balance_closure"
STATEMENT = ("In a semibatch crystallizer with liquid feed and no outflow, each species' liquid inventory "
             "changes by its feed rate minus the crystal mass formed, and the liquid mass changes by feed "
             "minus crystallization, for either kinetics basis, because the composition state is kg/m**3.")
EQUATION = (r"V_L\frac{dc_j}{dt} + c_j\frac{dV_L}{dt} = Q\,\phi_{in}\,c_{in,j} - \delta_{jA}\dot m_{cr},\qquad "
            r"\rho_L\frac{dV_L}{dt} = Q\,\phi_{in}\,\rho_{L,in} - \dot m_{cr},\qquad "
            r"\dot m_{cr} = 3k_v\rho_s G\mu_2")
SYMBOLS = ("V_L: liquid volume [m**3]; c_j, c_in_j: tank and feed liquid mass concentrations [kg/m**3]; t: time [s]; "
           "Q: feed volumetric flow [m**3/s]; phi_in: feed liquid volume fraction [-]; "
           "delta_jA: Kronecker delta for solute A [-]; m_cr: crystal mass formation rate [kg/s]; "
           "rho_L, rho_L_in: tank and feed liquid densities [kg/m**3]; rho_s: crystal density [kg/m**3]; "
           "k_v: shape factor [-]; G: growth rate [m/s]; mu_2: total second moment [m**2]")
ASSUMPTIONS = [
    "Well-mixed tank fed with slurry and no withdrawal",
    "Only solute A crystallizes as pure crystals; crystallized mass removes liquid volume at the tank liquid density",
    "Size-independent growth with no nucleation; stub kinetics return a constant G = 20 um/s, so "
    "m_cr = 1500*0.5*3*20e-6*2e-6 = 0.09 kg/s with mu_2 = 2e12 um**2",
    "The composition state is mass concentration [kg/m**3] for both basis options; mass_frac passes c/rho_L to the kinetics",
]
REFERENCE = ("Randolph, A. D. and Larson, M. A., Theory of Particulate Processes, 2nd ed., Academic Press (1988), "
             "macroscopic population and mass balances for open crystallizers")
TOLERANCE = 1e-9  # direct algebra; roundoff is ~1e-15 relative, and a spurious 1/rho_L factor gives O(1)


def residual() -> float:
    import numpy as np
    from PharmaPy.Crystallizers import SemibatchCryst

    rho_liq, rho_sol, rho_in = 1000.0, 1500.0, 990.0   # [kg/m**3]

    class _Liquid:
        def getDensity(self, *args, **kwargs):
            return rho_liq

        def updatePhase(self, *args, **kwargs):
            return None

    class _Solid:
        kv = 0.5

        def getDensity(self, *args, **kwargs):
            return rho_sol

    class _Kin:
        def __init__(self):
            self.seen = []

        def get_kinetics(self, conc, temp, kv, moms, *args, **kwargs):
            self.seen.append(np.array(conc, dtype=float).copy())
            return 0.0, 20.0, 0.0      # [#/m**3/s], [um/s], [um/s]

        def alpha_fn(self, conc):
            return 1.0

    mu_raw = np.array([1.0e10, 5.0e11, 2.0e12, 2.0e17])   # [um**n], total
    mu_si = mu_raw * (1e-6) ** np.arange(4)               # [m**n]
    inlet_mom = np.array([2.0e9, 1.0e5, 0.5, 0.1])        # [m**n/m**3]
    c_tank = np.array([200.0, 50.0])                      # [kg/m**3]
    c_in = np.array([250.0, 60.0])                        # [kg/m**3]
    phi_in = np.array([0.95, 0.05])
    flow = 1.0e-3                                         # [m**3/s]
    vol_liq = 1.0                                         # [m**3]
    rhos = [[rho_liq, rho_sol], [rho_in, None]]

    m_cr = rho_sol * 0.5 * 3.0 * 20.0 * 2.0e12 * 1e-18    # [kg/s] = 0.09
    delta = np.array([1.0, 0.0])
    feed_sp = flow * phi_in[0] * c_in                     # [kg/s]
    species_rhs = feed_sp - delta * m_cr                  # [kg/s]
    scale_sp = np.abs(feed_sp) + delta * m_cr
    mass_rhs = flow * phi_in[0] * rho_in - m_cr           # [kg/s]
    scale_mass = flow * phi_in[0] * rho_in + m_cr

    worst = 0.0
    for basis in ("mass_frac", "mass_conc"):
        unit = SemibatchCryst.__new__(SemibatchCryst)
        unit.num_distr = 4
        unit.num_species = 2
        unit.target_ind = 0
        unit.kron_jtg = np.array([1.0, 0.0])
        unit.basis = basis
        unit.method = "moments"
        unit.rad = 0.0
        unit.Liquid_1 = _Liquid()
        unit.Solid_1 = _Solid()
        kin = _Kin()
        unit._Kinetics = kin

        u_inputs = {"Inlet": {"vol_flow": flow, "mu_n": inlet_mom.copy()},
                    "Liquid_1": {"mass_conc": c_in.copy()}}
        dmat, transf = unit.material_balances(
            0.0, None, u_inputs, rhos, mu_si.copy(), mu_raw.copy(), c_tank.copy(),
            300.0, None, vol_liq, phi_in)
        dmat = np.asarray(dmat, dtype=float)
        dc = dmat[4:6]
        dvol = dmat[6]

        r_sp = np.max(np.abs(vol_liq * dc + c_tank * dvol - species_rhs) / scale_sp)
        r_mass = abs(rho_liq * dvol - mass_rhs) / scale_mass
        r_tr = abs(float(np.ravel(transf)[0]) - m_cr) / m_cr
        expected_kin = c_tank / rho_liq if basis == "mass_frac" else c_tank
        if not kin.seen:
            return float("inf")
        r_kin = np.max(np.abs(kin.seen[-1] - expected_kin) / np.abs(expected_kin))
        worst = max(worst, float(r_sp), float(r_mass), float(r_tr), float(r_kin))

    if not np.isfinite(worst):
        return float("inf")
    return worst

```
</details>


## #50: High: [Phases] SolidPhase moles use stale mass and miss kg-to-g conversion

Category: units · touched: `PharmaPy/Phases.py` · pre `3350574d80` → post `bcb8f2314d`


### i50_c1: For a mixture with mass fractions w_i, molar masses M_i in g/mol, and total mass m in kg, total amount is the sum of each component’s mass in grams divided by its molar mass.

**Statement.** For a solid phase given an explicit mass in kg, the total amount in mol must equal the sum over species of (species mass in g) / (species molar mass in g/mol).

$$
n_{tot} = \sum_{i} \frac{1000\, m\, w_i}{M_i}
$$

**Symbols.** n_tot: total moles of the solid phase [mol] (SolidPhase.moles); m: solid mass [kg] passed to the constructor; w_i: mass fraction of species i [-]; M_i: molar mass of species i [g/mol] (database 'mw'); 1000: g per kg conversion factor

**Assumptions.**
- Database 'mw' values are in g/mol (consistent with LiquidPhase, which uses moles = mass/mw*1000 with mass in kg)
- SolidPhase mass is in kg (as the constructor docstring says)
- Mass fractions sum to 1, and every species is present (none is zero, so the eps substitution does not apply)
- Mole count is additive over species (ideal mixture of distinct species)

**Code under test.** SolidPhase(path, temp=298.15, mass=mass, mass_frac=w); reads solid.moles. The check constructs expected moles independently from mass fractions, molar masses, and the kg-to-g conversion. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The physical conversion gives 1000*m*sum(w_i/M_i). The candidate uses positive fractions and compares that independently calculated amount with SolidPhase.moles. The code computes moles from the original mass argument and omits the factor of 1000, so this check targets the reported defect.

**Problems noted.**
- The check assumes the database contains exactly five species in the order used by w; that matches the referenced test database, but a changed database could cause a shape mismatch or misassign fractions.
- The candidate’s description of mole additivity as an ideal-mixture assumption is unnecessary; total moles are additive for a mixture regardless of ideality.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.999); post: pass (1.95e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Felder & Rousseau, Elementary Principles of Chemical Processes (molar mass and mass/mole conversion)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
ISSUE = 50
KIND = "dimensional"
STATEMENT = ("For a solid phase given an explicit mass in kg, the total amount in mol must equal "
             "the sum over species of (species mass in g) / (species molar mass in g/mol).")
EQUATION = r"n_{tot} = \sum_{i} \frac{1000\, m\, w_i}{M_i}"
SYMBOLS = ("n_tot: total moles of the solid phase [mol] (SolidPhase.moles); "
           "m: solid mass [kg] passed to the constructor; "
           "w_i: mass fraction of species i [-]; "
           "M_i: molar mass of species i [g/mol] (database 'mw'); "
           "1000: g per kg conversion factor")
ASSUMPTIONS = [
    "Database 'mw' values are in g/mol (consistent with LiquidPhase, which uses moles = mass/mw*1000 with mass in kg)",
    "SolidPhase mass is in kg (as the constructor docstring says)",
    "Mass fractions sum to 1, and every species is present (none is zero, so the eps substitution does not apply)",
    "Mole count is additive over species (ideal mixture of distinct species)",
]
REFERENCE = "Felder & Rousseau, Elementary Principles of Chemical Processes (molar mass and mass/mole conversion)"
# Purely algebraic: the only differences are floating-point rounding (~1e-15). The bug gives a factor of 1000
# (residual ~0.999), so 1e-6 separates the two cleanly.
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        data = json.load(f)
    mw = np.array([data[k]["mw"] for k in data.keys()], dtype=float)  # g/mol

    w = np.array([0.3, 0.2, 0.25, 0.15, 0.1])
    worst = 0.0
    for mass in (0.5, 2.0, 13.7):  # kg
        solid = SolidPhase(path, temp=298.15, mass=mass, mass_frac=w.copy())
        expected = float(np.sum(1000.0 * mass * w / mw))  # mol
        got = float(np.asarray(solid.moles).ravel()[0]) if np.ndim(solid.moles) else float(solid.moles)
        worst = max(worst, abs(got - expected) / max(abs(expected), 1e-300))
    return worst

```
</details>


### i50_c2: When mass is inferred from the third size-distribution moment, the total moles equal the inferred mass converted to grams and divided by each species’ molar mass, weighted by mass fraction.

**Statement.** When a solid phase's mass is worked out from its third moment (V = k_v mu_3, m = rho V), its mole count must match that mass: n = sum_i 1000 m w_i / M_i, with n > 0.

$$
n_{tot} = \sum_i \frac{1000\, w_i\, \rho_s\, k_v\, \mu_3}{M_i}, \qquad \rho_s = \Big(\sum_i \frac{w_i}{\rho_{s,i}}\Big)^{-1}
$$

**Symbols.** n_tot: total moles of the solid phase [mol] (SolidPhase.moles); w_i: mass fraction of species i [-]; M_i: molar mass of species i [g/mol]; rho_s: solid mixture density [kg/m^3], from ideal volume additivity of the pure-solid densities rho_{s,i} [kg/m^3]; k_v: volumetric shape factor [-]; mu_3: third moment of the size distribution, taken as the solid volume per k_v [m^3] (same convention as the constructor: vol = moments[3]*kv); 1000: g per kg

**Assumptions.**
- Constructor called with mass=0 and moments given, so mass must come from vol = k_v*mu_3 and mass = rho_s*vol
- Solid mixture density follows ideal volume additivity (harmonic mass-fraction average)
- Database 'mw' values are in g/mol and the mass is in kg
- Every species has a nonzero mass fraction (no eps substitution)

**Code under test.** SolidPhase(path, temp=298.15, mass=0, mass_frac=w, moments=moments, kv=kv); reads solid.moles. The expected mass and amount are calculated from the supplied third moment, the mixture density, and the component molar masses. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The candidate’s density expression matches getDensityMix for mass fractions, and its moment inputs are passed directly to SolidPhase, where volume is moments[3]*kv. The independent expected amount then applies the kg-to-g conversion. With these positive fractions, the code’s stale constructor mass is zero, so the check detects the reported failure.

**Problems noted.**
- The density law is a mixture rule implemented by this code, not a universal law of solid mixtures; the candidate states that rule as an assumption.
- The given moments are treated as m^3 without conversion by the constructor. This is consistent with these direct moment inputs and the candidate’s stated assumption.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (moments of the crystal size distribution); Felder & Rousseau (mass/mole conversion)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
ISSUE = 50
KIND = "balance_closure"
STATEMENT = ("When a solid phase's mass is worked out from its third moment (V = k_v mu_3, m = rho V), "
             "its mole count must match that mass: n = sum_i 1000 m w_i / M_i, with n > 0.")
EQUATION = r"n_{tot} = \sum_i \frac{1000\, w_i\, \rho_s\, k_v\, \mu_3}{M_i}, \qquad \rho_s = \Big(\sum_i \frac{w_i}{\rho_{s,i}}\Big)^{-1}"
SYMBOLS = ("n_tot: total moles of the solid phase [mol] (SolidPhase.moles); "
           "w_i: mass fraction of species i [-]; M_i: molar mass of species i [g/mol]; "
           "rho_s: solid mixture density [kg/m^3], from ideal volume additivity of the pure-solid densities rho_{s,i} [kg/m^3]; "
           "k_v: volumetric shape factor [-]; mu_3: third moment of the size distribution, taken as the solid volume per k_v [m^3] "
           "(same convention as the constructor: vol = moments[3]*kv); 1000: g per kg")
ASSUMPTIONS = [
    "Constructor called with mass=0 and moments given, so mass must come from vol = k_v*mu_3 and mass = rho_s*vol",
    "Solid mixture density follows ideal volume additivity (harmonic mass-fraction average)",
    "Database 'mw' values are in g/mol and the mass is in kg",
    "Every species has a nonzero mass fraction (no eps substitution)",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (moments of the crystal size distribution); Felder & Rousseau (mass/mole conversion)"
# Algebraic only, so residuals are rounding noise (~1e-15). Buggy code gives moles = 0, a residual of exactly 1.
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        data = json.load(f)
    keys = list(data.keys())
    mw = np.array([data[k]["mw"] for k in keys], dtype=float)          # g/mol
    rho_i = np.array([data[k]["rho_solid"] for k in keys], dtype=float)  # kg/m3

    w = np.array([0.1, 0.4, 0.2, 0.2, 0.1])
    rho_mix = 1.0 / np.sum(w / rho_i)

    worst = 0.0
    for kv, mu3 in ((1.0, 2e-4), (0.5, 3e-3)):
        moments = np.array([1e3, 1e2, 1e1, mu3])
        solid = SolidPhase(path, temp=298.15, mass=0, mass_frac=w.copy(),
                           moments=moments, kv=kv)
        mass_expected = rho_mix * kv * mu3  # kg
        n_expected = float(np.sum(1000.0 * mass_expected * w / mw))  # mol
        n_got = float(np.ravel(solid.moles)[0])
        worst = max(worst, abs(n_got - n_expected) / max(abs(n_expected), 1e-300))
    return worst

```
</details>


### i50_c3: For a distribution-based SolidStream, mole flow should be obtained from its mass flow by converting kg to g and applying the species mass fractions and molar masses. Distribution-derived mass uses the third moment with consistent length units.

**Statement.** For a SolidStream whose mass flow comes from a number size distribution, the mole flow must be the mass flow (kg) converted to grams and divided by the molar mass, and the mass flow must equal rho_s k_v times the third moment of the distribution.

$$
\dot n = \sum_i \frac{1000\, \dot m\, w_i}{M_i}, \qquad \dot m = \rho_s\, k_v \int_{x_0}^{x_N} f(x)\, x^3\, dx
$$

**Symbols.** dot n: solid mole flow [mol per basis] (SolidStream.mole_flow); dot m: solid mass flow [kg per basis] (SolidStream.mass_flow); w_i: mass fraction of species i [-]; M_i: molar mass [g/mol]; rho_s: solid mixture density [kg/m^3], from ideal volume additivity; k_v: volumetric shape factor [-]; f(x): number distribution given as distrib; x: crystal size grid [um]; the integral is the third moment mu_3, evaluated by the trapezoidal rule on the given grid; 1000: g per kg

**Assumptions.**
- SolidStream is built with mass_flow=0 and a distribution, so the mass comes from the distribution moments
- The third moment is approximated by the trapezoidal rule on the supplied grid (the quadrature definition of mu_3 on a discrete grid)
- Volume = k_v*mu_3, the same volume convention as the SolidPhase constructor
- Database 'mw' values are in g/mol and the mass is in kg; mixture density follows ideal volume additivity

**Code under test.** SolidStream(path, temp=298.15, mass_flow=0, mass_frac=w, distrib=f, x_distrib=x, kv=kv); reads mass_flow and mole_flow. The candidate independently computes the distribution’s third moment and expected mass and mole flow. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **wrong**, high confidence. The supplied x grid is in micrometers, but the candidate integrates f*x^3 without converting the size moment to m^3. SolidPhase.getMoments multiplies the third moment by (1e-6)^3 before using it to derive volume and mass. Thus the candidate’s expected mass and mole flow use inconsistent units and do not match the code even if its mole calculation is physically correct.

**Problems noted.**
- The candidate computes the third moment using x in micrometers but treats it as m^3; it omits the 1e-18 conversion applied by getMoments.
- The equation requires a consistent definition and units for f(x) and x; the stated grid is in micrometers, whereas the expected mass uses density in kg/m^3.
- The check would need to convert x to meters, or multiply the integrated third moment by 1e-18, before calculating expected mass.

**Execution.** **rejects the fix** (violated after the fix). Pre: violation (1); post: violation (1).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (moments of the crystal size distribution); Felder & Rousseau (mass/mole conversion)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
ISSUE = 50
KIND = "dimensional"
STATEMENT = ("For a SolidStream whose mass flow comes from a number size distribution, the mole flow must be "
             "the mass flow (kg) converted to grams and divided by the molar mass, and the mass flow must equal "
             "rho_s k_v times the third moment of the distribution.")
EQUATION = r"\dot n = \sum_i \frac{1000\, \dot m\, w_i}{M_i}, \qquad \dot m = \rho_s\, k_v \int_{x_0}^{x_N} f(x)\, x^3\, dx"
SYMBOLS = ("dot n: solid mole flow [mol per basis] (SolidStream.mole_flow); "
           "dot m: solid mass flow [kg per basis] (SolidStream.mass_flow); "
           "w_i: mass fraction of species i [-]; M_i: molar mass [g/mol]; "
           "rho_s: solid mixture density [kg/m^3], from ideal volume additivity; k_v: volumetric shape factor [-]; "
           "f(x): number distribution given as distrib; x: crystal size grid [um]; "
           "the integral is the third moment mu_3, evaluated by the trapezoidal rule on the given grid; 1000: g per kg")
ASSUMPTIONS = [
    "SolidStream is built with mass_flow=0 and a distribution, so the mass comes from the distribution moments",
    "The third moment is approximated by the trapezoidal rule on the supplied grid (the quadrature definition of mu_3 on a discrete grid)",
    "Volume = k_v*mu_3, the same volume convention as the SolidPhase constructor",
    "Database 'mw' values are in g/mol and the mass is in kg; mixture density follows ideal volume additivity",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (moments of the crystal size distribution); Felder & Rousseau (mass/mole conversion)"
# Algebraic plus the same trapezoid on the same grid, so differences are only rounding (~1e-14).
# Buggy code gives mole_flow = 0, a residual of 1.
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Streams import SolidStream

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        data = json.load(f)
    keys = list(data.keys())
    mw = np.array([data[k]["mw"] for k in keys], dtype=float)
    rho_i = np.array([data[k]["rho_solid"] for k in keys], dtype=float)

    w = np.array([0.25, 0.25, 0.2, 0.2, 0.1])
    rho_mix = 1.0 / np.sum(w / rho_i)

    x = np.linspace(1.0, 100.0, 50)                 # um, uniform grid
    f = 1e-6 * np.exp(-((x - 40.0) / 15.0) ** 2)    # number distribution
    kv = 0.6

    stream = SolidStream(path, temp=298.15, mass_flow=0, mass_frac=w.copy(),
                         distrib=f.copy(), x_distrib=x.copy(), kv=kv)

    g = f * x ** 3
    mu3 = float(np.sum(np.diff(x) * 0.5 * (g[1:] + g[:-1])))
    m_expected = rho_mix * kv * mu3
    n_expected = float(np.sum(1000.0 * m_expected * w / mw))

    m_got = float(np.ravel(stream.mass_flow)[0])
    n_got = float(np.ravel(stream.mole_flow)[0])

    r_mass = abs(m_got - m_expected) / max(abs(m_expected), 1e-300)
    r_mole = abs(n_got - n_expected) / max(abs(n_expected), 1e-300)
    return max(r_mass, r_mole)

```
</details>


## #51: High: [Phases] SolidPhase.updatePhase drops shape factor kv when recomputing mass and volume

Category: conservation · touched: `PharmaPy/Phases.py` · pre `0d5142d9a1` → post `ad72512c43`


### i51_c1: After a distribution update, crystal volume is the shape factor times the third number-distribution moment, and mass is density times volume.

**Statement.** After SolidPhase.updatePhase(distrib=n), the crystal volume must equal the shape factor times the third moment of the number distribution, and the crystal mass must equal the solid density times that volume.

$$
V_s = k_v \int_{x_0}^{x_N} n(x)\,x^3\,dx \cdot 10^{-18}, \qquad m_s = \rho_s V_s
$$

**Symbols.** V_s: crystal volume (m^3 per distribution basis); m_s: crystal mass (kg per distribution basis); k_v: volumetric shape factor (-); n(x): number density distribution (#/um per basis); x: characteristic crystal size (um); 10^{-18}: um^3 -> m^3 conversion; rho_s: solid density at the phase temperature and composition (kg/m^3)

**Assumptions.**
- Every crystal of size x has volume k_v x^3 with one constant shape factor
- Solid density does not depend on crystal size
- The moment integral is evaluated with the trapezoidal rule on the given size grid (computed independently in the check)
- The density is a material property taken from the phase's thermo database (getDensity); it is not the quantity under test

**Code under test.** SolidPhase construction and updatePhase(distrib=...), followed by getMoments() and getDensity(). (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **fragile**, high confidence. The physical closure is appropriate, and the independently written trapezoidal sum would detect the missing k_v: the supplied distribution is passed directly to updatePhase, which recomputes the third moment. However, the expected moment uses the same trapezoidal convention as getMoments(). The quadrature convention is not fixed by physics, so a correct change to another numerical convention could be rejected.

**Problems noted.**
- The expected moment shares the implementation's trapezoidal quadrature convention; this is convention-sensitive despite being computed separately.
- The check assumes the supplied distribution remains number-based and uses the stated micrometre-to-metre conversion.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1.5); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes, 2nd ed. (moment definitions and volume shape factor)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
ISSUE = 51
KIND = "balance_closure"
STATEMENT = ("After SolidPhase.updatePhase(distrib=n), the crystal volume must equal the "
             "shape factor times the third moment of the number distribution, and the "
             "crystal mass must equal the solid density times that volume.")
EQUATION = r"V_s = k_v \int_{x_0}^{x_N} n(x)\,x^3\,dx \cdot 10^{-18}, \qquad m_s = \rho_s V_s"
SYMBOLS = ("V_s: crystal volume (m^3 per distribution basis); m_s: crystal mass (kg per distribution basis); "
           "k_v: volumetric shape factor (-); n(x): number density distribution (#/um per basis); "
           "x: characteristic crystal size (um); 10^{-18}: um^3 -> m^3 conversion; "
           "rho_s: solid density at the phase temperature and composition (kg/m^3)")
ASSUMPTIONS = [
    "Every crystal of size x has volume k_v x^3 with one constant shape factor",
    "Solid density does not depend on crystal size",
    "The moment integral is evaluated with the trapezoidal rule on the given size grid (computed independently in the check)",
    "The density is a material property taken from the phase's thermo database (getDensity); it is not the quantity under test",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes, 2nd ed. (moment definitions and volume shape factor)"
# Pure algebra plus one trapezoid sum on 60 points: the round-off is about 1e-14. The bug leaves
# out kv=0.4, which gives a relative error of 1.5, so 1e-6 cleanly separates the two.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    kv = 0.4
    x = np.linspace(10.0, 500.0, 60)  # um
    n0 = 8.0e5 * np.exp(-0.5 * ((x - 200.0) / 60.0) ** 2)  # #/um
    sp = SolidPhase(path, mass_frac=[1.0, 0.0, 0.0, 0.0, 0.0],
                    x_distrib=x, distrib=n0, kv=kv)

    n1 = 1.3e6 * np.exp(-0.5 * ((x - 280.0) / 45.0) ** 2)
    sp.updatePhase(distrib=n1.copy())

    integrand = n1 * x ** 3
    mu3 = np.sum(np.diff(x) * 0.5 * (integrand[1:] + integrand[:-1])) * 1e-18
    vol_exp = kv * mu3
    rho = float(np.atleast_1d(sp.getDensity())[0])
    mass_exp = rho * vol_exp

    r_vol = abs(float(sp.vol) - vol_exp) / max(abs(vol_exp), 1e-300)
    r_mass = abs(float(sp.mass) - mass_exp) / max(abs(mass_exp), 1e-300)
    return max(r_vol, r_mass)

```
</details>


### i51_c2: At fixed crystal size distribution and density, crystal volume and mass scale linearly with the volumetric shape factor.

**Statement.** For the same crystal number distribution, the crystal volume and mass after a distribution update are directly proportional to the shape factor, so changing kv from 1 to k scales both by k.

$$
\frac{m_s(k_v=k)}{m_s(k_v=1)} = \frac{V_s(k_v=k)}{V_s(k_v=1)} = k
$$

**Symbols.** m_s: crystal mass after updatePhase(distrib=n) (kg per basis); V_s: crystal volume after the same update (m^3 per basis); k_v: volumetric shape factor (-); k: test shape factor = 0.35 (-)

**Assumptions.**
- The volume of a single crystal is k_v x^3, so total volume is linear in k_v at a fixed number distribution
- The two phases share the same composition, temperature, size grid and number distribution, so the density is identical

**Code under test.** SolidPhase construction and updatePhase(distrib=...), returning mass and volume for two shape factors. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. This is a valid metamorphic relation: changing only k_v must scale crystal volume and, at unchanged density, mass by the same factor. The two cases use a non-unit factor and a nonzero distribution. The current update path drops the factor, so it can violate the asserted relation.

**Problems noted.**
- The ratio assumes both computed masses and volumes are nonzero; the chosen distributions make them nonzero.
- It checks scaling, rather than the absolute magnitude of the third moment.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1.86); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes, 2nd ed. (volume shape factor)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
ISSUE = 51
KIND = "metamorphic"
STATEMENT = ("For the same crystal number distribution, the crystal volume and mass after a "
             "distribution update are directly proportional to the shape factor, so changing "
             "kv from 1 to k scales both by k.")
EQUATION = r"\frac{m_s(k_v=k)}{m_s(k_v=1)} = \frac{V_s(k_v=k)}{V_s(k_v=1)} = k"
SYMBOLS = ("m_s: crystal mass after updatePhase(distrib=n) (kg per basis); V_s: crystal volume after the "
           "same update (m^3 per basis); k_v: volumetric shape factor (-); k: test shape factor = 0.35 (-)")
ASSUMPTIONS = [
    "The volume of a single crystal is k_v x^3, so total volume is linear in k_v at a fixed number distribution",
    "The two phases share the same composition, temperature, size grid and number distribution, so the density is identical",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes, 2nd ed. (volume shape factor)"
# This is a ratio of two identically computed quantities, so only round-off remains (about 1e-15).
# The bug makes the ratio 1 instead of 0.35, a relative error of about 1.86.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    x = np.linspace(10.0, 500.0, 50)  # um
    n0 = 5.0e5 * np.exp(-0.5 * ((x - 150.0) / 50.0) ** 2)  # #/um
    n1 = 9.0e5 * np.exp(-0.5 * ((x - 260.0) / 70.0) ** 2)  # #/um
    k = 0.35

    def run(kv):
        sp = SolidPhase(path, mass_frac=[1.0, 0.0, 0.0, 0.0, 0.0],
                        x_distrib=x.copy(), distrib=n0.copy(), kv=kv)
        sp.updatePhase(distrib=n1.copy())
        return float(sp.mass), float(sp.vol)

    m1, v1 = run(1.0)
    mk, vk = run(k)
    r_m = abs(mk / m1 - k) / k
    r_v = abs(vk / v1 - k) / k
    return max(r_m, r_v)

```
</details>


### i51_c3: Converting a specified solid mass to a volume-fraction distribution and back to a number distribution must preserve the mass and give the corresponding solid volume.

**Statement.** Solid inventory is conserved in a round trip: a phase built from a known mass M and a volume-fraction distribution, then updated with its own number distribution, must still have mass M and volume M/rho, for any shape factor.

$$
m_s^{\,after} = \rho_s\,k_v \int n(x)\,x^3\,dx\cdot10^{-18} = M, \quad n(x_i) = \frac{M\,w_i}{\rho_s k_v x_i^3 \Delta x}10^{18}, \ \sum_i w_i = 1
$$

**Symbols.** M: specified solid mass (kg); w_i: volume fraction of crystals in size bin i (-); n(x_i): number density (#/um); x_i: crystal size (um); Delta x: uniform grid spacing (um); k_v: volumetric shape factor (-); rho_s: solid density (kg/m^3); m_s^after: mass after updatePhase(distrib=n) (kg)

**Assumptions.**
- Crystal volume is k_v x^3 with a constant k_v (0.3 here)
- Uniform size grid with zero volume fraction at both end nodes, so the trapezoidal moment integral equals the bin sum exactly
- Density depends only on composition and temperature, which do not change between construction and update
- Converting volume fractions to a number distribution and back must neither create nor destroy solid mass

**Code under test.** SolidPhase construction with distrib_type='vol_perc', mass, and kv, then updatePhase(distrib=sp.distrib). (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The constructor's conversion uses the specified mass, density, k_v, size, and spacing to form a number distribution. On the selected uniform grid, zero endpoint weights make the trapezoidal third moment equal the normalized interior-bin sum, so the updated phase should recover M and M/rho. Omitting k_v in the update breaks both expected closures for k_v=0.3.

**Problems noted.**
- The exact round-trip relies on the uniform-grid and zero-endpoint assumptions; changing those inputs can introduce a quadrature discrepancy.
- The density is obtained from the phase's thermo database and is assumed unchanged through the update.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (2.33); post: pass (2.22e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes, 2nd ed. (population balance moments, mass of solids)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
ISSUE = 51
KIND = "balance_closure"
STATEMENT = ("Solid inventory is conserved in a round trip: a phase built from a known mass M "
             "and a volume-fraction distribution, then updated with its own number distribution, "
             "must still have mass M and volume M/rho, for any shape factor.")
EQUATION = r"m_s^{\,after} = \rho_s\,k_v \int n(x)\,x^3\,dx\cdot10^{-18} = M, \quad n(x_i) = \frac{M\,w_i}{\rho_s k_v x_i^3 \Delta x}10^{18}, \ \sum_i w_i = 1"
SYMBOLS = ("M: specified solid mass (kg); w_i: volume fraction of crystals in size bin i (-); "
           "n(x_i): number density (#/um); x_i: crystal size (um); Delta x: uniform grid spacing (um); "
           "k_v: volumetric shape factor (-); rho_s: solid density (kg/m^3); m_s^after: mass after "
           "updatePhase(distrib=n) (kg)")
ASSUMPTIONS = [
    "Crystal volume is k_v x^3 with a constant k_v (0.3 here)",
    "Uniform size grid with zero volume fraction at both end nodes, so the trapezoidal moment integral equals the bin sum exactly",
    "Density depends only on composition and temperature, which do not change between construction and update",
    "Converting volume fractions to a number distribution and back must neither create nor destroy solid mass",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes, 2nd ed. (population balance moments, mass of solids)"
# The quadrature is exact by construction (end nodes are zero), so only round-off from about 50-term
# sums remains (about 1e-14). The bug leaves out kv=0.3, which gives a relative error of about 2.3.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    kv = 0.3
    M = 0.25  # kg
    x = np.linspace(10.0, 500.0, 50)  # um, uniform grid
    w = np.exp(-0.5 * ((x - 220.0) / 70.0) ** 2)
    w[0] = 0.0
    w[-1] = 0.0
    w = w / w.sum()

    sp = SolidPhase(path, mass=M, mass_frac=[1.0, 0.0, 0.0, 0.0, 0.0],
                    x_distrib=x, distrib=w, distrib_type='vol_perc', kv=kv)
    rho = float(np.atleast_1d(sp.getDensity())[0])

    n_num = np.array(sp.distrib, dtype=float).copy()
    sp.updatePhase(distrib=n_num)

    r_m = abs(float(sp.mass) - M) / M
    vol_exp = M / rho
    r_v = abs(float(sp.vol) - vol_exp) / vol_exp
    return max(r_m, r_v)

```
</details>


## #52: High: [MixedPhases] Slurry and Cake volume calculations omit solid shape factor kv

Category: conservation · touched: `PharmaPy/MixedPhases.py` · pre `bcb8f2314d` → post `05f94e0867`


### i52_c1: For an additive two-phase slurry, liquid volume is total volume minus physical crystal volume.

**Statement.** When a Slurry of total volume V is built from per-volume CSD moments, the liquid volume must equal V minus the physical solid volume kv*mu3*V (volume additivity of the two phases).

$$
V_{liq} = V\,\left(1 - k_v\,\mu_3\right)
$$

**Symbols.** V_liq: liquid-phase volume assigned by the Slurry [m^3]; V: total slurry volume [m^3]; k_v: volumetric shape factor of the crystals (particle volume = k_v L^3) [-]; mu_3: third moment of the number density per unit slurry volume, int f L^3 dL [m^3 (of L^3) / m^3 slurry].

**Assumptions.**
- Slurry consists only of one liquid and one solid phase; volumes are additive (no voids, no gas).
- A crystal of characteristic size L occupies k_v L^3, so the solid volume fraction is k_v*mu_3.
- Moments passed to Slurry are already in SI per unit slurry volume (m^n/m^3).

**Code under test.** Slurry.Phases moments branch in PharmaPy/MixedPhases.py; it assigns Liquid_1.vol from Slurry.vol and moments[3]. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The liquid volume follows from phase-volume closure: the solid fraction is k_v times the third moment, so the liquid fraction is its complement. The candidate derives its expected value directly from the physical phase volumes and uses non-unit k_v values that expose omission of the shape factor in the current assignment.

**Problems noted.**
- The moment values must be in compatible units and interpreted per unit slurry volume; the Slurry API documentation describes moment units in um^n, so callers must convert consistently.
- The test also uses k_v=1, which is insensitive to the reported omission, but its non-unit cases make the aggregate worst-case residual sensitive to it.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.149); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (moment definitions and shape factors)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
ISSUE = 52
KIND = "balance_closure"
STATEMENT = ("When a Slurry of total volume V is built from per-volume CSD moments, the liquid "
             "volume must equal V minus the physical solid volume kv*mu3*V (volume additivity "
             "of the two phases).")
EQUATION = r"V_{liq} = V\,\left(1 - k_v\,\mu_3\right)"
SYMBOLS = ("V_liq: liquid-phase volume assigned by the Slurry [m^3]; V: total slurry volume [m^3]; "
           "k_v: volumetric shape factor of the crystals (particle volume = k_v L^3) [-]; "
           "mu_3: third moment of the number density per unit slurry volume, int f L^3 dL "
           "[m^3 (of L^3) / m^3 slurry].")
ASSUMPTIONS = [
    "Slurry consists only of one liquid and one solid phase; volumes are additive (no voids, no gas).",
    "A crystal of characteristic size L occupies k_v L^3, so the solid volume fraction is k_v*mu_3.",
    "Moments passed to Slurry are already in SI per unit slurry volume (m^n/m^3).",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (moment definitions and shape factors)"
# Purely algebraic: the only error source is floating-point round-off (~1e-15);
# the bug gives a relative error of k_v-independent size (1-kv)*mu3/(1-kv*mu3) ~ 0.1-0.2.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import LiquidPhase, SolidPhase
    from PharmaPy.MixedPhases import Slurry

    path = "tests/Flowsheet/data/compound_database.json"
    vol_slurry = 1e-3  # m^3
    mu3 = 0.2          # m^3/m^3 (L^3 basis)
    worst = 0.0
    for kv in (0.5, 0.3, 1.0):
        liq = LiquidPhase(path, temp=298.15, mass_frac=[0, 0, 0, 0, 1],
                          vol=5e-4, verbose=False)
        sol = SolidPhase(path, temp=298.15, mass_frac=[0, 0, 1, 0, 0], kv=kv)
        moments = np.array([1e10, 1e5, 1.0, mu3])
        slurry = Slurry(vol=vol_slurry, moments=moments)
        slurry.Phases = (liq, sol)

        expected = vol_slurry * (1.0 - kv * mu3)
        got = float(slurry.Liquid_1.vol)
        worst = max(worst, abs(got - expected) / max(abs(expected), 1e-300))
    return worst

```
</details>


### i52_c2: The mass of cake solids equals true solid density times the solids volume in the cake bed.

**Statement.** The solid volume contained in a filter cake, (1 - porosity) * V_cake, times the solid density must equal the mass of crystals that formed the cake.

$$
\rho_s\,(1-\varepsilon)\,V_{cake} = m_s
$$

**Symbols.** rho_s: crystal (true solid) density [kg/m^3]; epsilon: cake porosity (void volume / bed volume) [-]; V_cake: bulk cake volume [m^3]; m_s: total crystal mass in the cake [kg].

**Assumptions.**
- Cake = packed bed of crystals plus voids; porosity is the void fraction of the bulk volume.
- All crystals of the SolidPhase are in the cake; no crystal mass is lost or created.
- CSD is given as volume percentages on a uniform size grid with zero density at both grid ends, so the discrete third moment satisfies k_v*mu_3 = m_s/rho_s exactly (trapezoid rule).
- Non-unit shape factor k_v = 0.5 is used so the shape factor matters.

**Code under test.** Cake.Phases setter in PharmaPy/MixedPhases.py, which calculates porosity and cake_vol from the SolidPhase moments. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. This is the solid-phase mass identity applied to a porous bed. The expected mass is supplied independently as the SolidPhase input, while the left side uses the cake volume and porosity assigned by the code. With the candidate's volume-percent distribution and uniform grid, the conversion and third-moment integration use matching bin widths; non-unit k_v values expose the omitted shape factor in cake_vol.

**Problems noted.**
- The candidate relies on the stated uniform grid and endpoint-zero distribution so the volume-percent-to-moment conversion is consistent with the discrete integration used by this code.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (3); post: pass (1.39e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Wakeman & Tarleton, Solid/Liquid Separation: Principles of Industrial Filtration (cake porosity definition)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
ISSUE = 52
KIND = "balance_closure"
STATEMENT = ("The solid volume contained in a filter cake, (1 - porosity) * V_cake, times the "
             "solid density must equal the mass of crystals that formed the cake.")
EQUATION = r"\rho_s\,(1-\varepsilon)\,V_{cake} = m_s"
SYMBOLS = ("rho_s: crystal (true solid) density [kg/m^3]; epsilon: cake porosity (void volume / "
           "bed volume) [-]; V_cake: bulk cake volume [m^3]; m_s: total crystal mass in the cake [kg].")
ASSUMPTIONS = [
    "Cake = packed bed of crystals plus voids; porosity is the void fraction of the bulk volume.",
    "All crystals of the SolidPhase are in the cake; no crystal mass is lost or created.",
    "CSD is given as volume percentages on a uniform size grid with zero density at both grid "
    "ends, so the discrete third moment satisfies k_v*mu_3 = m_s/rho_s exactly (trapezoid rule).",
    "Non-unit shape factor k_v = 0.5 is used so the shape factor matters.",
]
REFERENCE = "Wakeman & Tarleton, Solid/Liquid Separation: Principles of Industrial Filtration (cake porosity definition)"
# Algebraic identity evaluated with round-off only (~1e-14); bug gives error |1/kv - 1| = 1.0.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import LiquidPhase, SolidPhase
    from PharmaPy.MixedPhases import Cake

    path = "tests/Flowsheet/data/compound_database.json"
    x = np.linspace(10.0, 200.0, 20)  # um, uniform grid
    vol_perc = np.exp(-0.5 * ((x - 100.0) / 30.0) ** 2)
    vol_perc[0] = 0.0
    vol_perc[-1] = 0.0

    worst = 0.0
    for kv in (0.5, 0.25):
        m_s = 0.05  # kg
        sol = SolidPhase(path, temp=298.15, mass=m_s, mass_frac=[0, 0, 1, 0, 0],
                         x_distrib=x, distrib=vol_perc, kv=kv)
        liq = LiquidPhase(path, temp=298.15, mass_frac=[0, 0, 0, 0, 1],
                          vol=1e-4, verbose=False)
        cake = Cake()
        cake.Phases = (liq, sol)

        rho_s = float(sol.getDensity())
        lhs = rho_s * (1.0 - cake.porosity) * float(cake.cake_vol)
        worst = max(worst, abs(lhs - m_s) / m_s)
    return worst

```
</details>


### i52_c3: At fixed crystal mass, density, and volume-based size distribution, changing the shape factor used to convert that distribution to number density does not change physical solid volume or bulk cake volume, provided cake porosity is unchanged.

**Statement.** For a fixed crystal mass and a fixed volume-based size distribution, the cake volume must not depend on the crystal shape factor k_v used to convert it to a number density (the physical solid volume m_s/rho_s is unchanged).

$$
V_{cake}(k_v = a) = V_{cake}(k_v = 1)
$$

**Symbols.** V_cake: bulk cake volume from Cake.Phases [m^3]; k_v: volumetric shape factor [-]; a: non-unit shape factor (0.5, 0.25) [-].

**Assumptions.**
- Same crystal mass, density and volume-percent CSD in both cases; only k_v changes, which rescales the number density by 1/k_v but leaves the solid volume k_v*mu_3 = m_s/rho_s fixed.
- Cake porosity depends only on the normalised CSD shape and mean size (unchanged by a uniform rescaling of the number density), so it is the same in both cases.
- Uniform grid with zero CSD at the end points so the discrete moments are exact.

**Code under test.** Cake.Phases setter in PharmaPy/MixedPhases.py, through its calculation of cake_vol from SolidPhase moments. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. This is a valid metamorphic relation: for the same physical crystals, changing the number-density representation through k_v cannot change the physical solid volume. With fixed porosity, it therefore cannot change bulk cake volume. The test changes k_v while keeping mass and volume-percent distribution fixed; the current raw-moment cake volume scales with 1/k_v and violates the relation.

**Problems noted.**
- The assertion depends on porosity being invariant under number-density scaling; this holds for the candidate's fixed distribution because the porosity calculation uses normalized distribution quantities.
- The candidate's comment that the discrete moments are exact depends on the uniform grid and matching conversion/integration conventions.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (3); post: pass (7.6e-07).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (shape factors, volume-to-number conversion)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
ISSUE = 52
KIND = "metamorphic"
STATEMENT = ("For a fixed crystal mass and a fixed volume-based size distribution, the cake volume "
             "must not depend on the crystal shape factor k_v used to convert it to a number density "
             "(the physical solid volume m_s/rho_s is unchanged).")
EQUATION = r"V_{cake}(k_v = a) = V_{cake}(k_v = 1)"
SYMBOLS = ("V_cake: bulk cake volume from Cake.Phases [m^3]; k_v: volumetric shape factor [-]; "
           "a: non-unit shape factor (0.5, 0.25) [-].")
ASSUMPTIONS = [
    "Same crystal mass, density and volume-percent CSD in both cases; only k_v changes, which "
    "rescales the number density by 1/k_v but leaves the solid volume k_v*mu_3 = m_s/rho_s fixed.",
    "Cake porosity depends only on the normalised CSD shape and mean size (unchanged by a uniform "
    "rescaling of the number density), so it is the same in both cases.",
    "Uniform grid with zero CSD at the end points so the discrete moments are exact.",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (shape factors, volume-to-number conversion)"
# Algebraic comparison, round-off only (~1e-14); the bug gives relative error 1/a - 1 >= 1.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import LiquidPhase, SolidPhase
    from PharmaPy.MixedPhases import Cake

    path = "tests/Flowsheet/data/compound_database.json"
    x = np.linspace(20.0, 300.0, 15)  # um
    vol_perc = np.exp(-0.5 * ((x - 150.0) / 50.0) ** 2)
    vol_perc[0] = 0.0
    vol_perc[-1] = 0.0
    m_s = 0.02  # kg

    def cake_vol(kv):
        sol = SolidPhase(path, temp=298.15, mass=m_s, mass_frac=[0, 0, 1, 0, 0],
                         x_distrib=x.copy(), distrib=vol_perc.copy(), kv=kv)
        liq = LiquidPhase(path, temp=298.15, mass_frac=[0, 0, 0, 0, 1],
                          vol=1e-4, verbose=False)
        cake = Cake()
        cake.Phases = (liq, sol)
        return float(cake.cake_vol)

    ref = cake_vol(1.0)
    worst = 0.0
    for kv in (0.5, 0.25):
        worst = max(worst, abs(cake_vol(kv) - ref) / max(abs(ref), 1e-300))
    return worst

```
</details>


## #58: Medium: [Distillation] Outlet streams pass mole fractions as mole_conc

Category: basis · touched: `PharmaPy/Distillation.py` · pre `61679f416f` → post `daed6697b2`


### i58_c1: For an ideal liquid mixture with additive component volumes, each species molar concentration is its mole fraction times the mixture molar density. The database density model uses constant pure-component liquid densities and the same mixing rule.

**Statement.** The molar concentration of each species in a steady-state distillation outlet stream equals its mole fraction times the liquid mixture's molar density (mol/L), not the dimensionless mole fraction itself.

$$
c_i = x_i\,\bar{\rho}_{mix}, \qquad \bar{\rho}_{mix} = \left(\sum_j \frac{x_j M_j}{\rho_j}\right)^{-1}
$$

**Symbols.** c_i: outlet stream molar concentration of species i [mol/L = kmol/m^3]; x_i: outlet mole fraction of species i (distillate or bottoms) [-]; M_j: molar mass of species j [g/mol]; rho_j: pure-liquid mass density of species j [kg/m^3]; rho_bar_mix: liquid mixture molar density [mol/L]

**Assumptions.**
- Ideal liquid mixing (Amagat volume additivity) using constant pure-component densities rho_liq from the database
- The distillate/bottoms compositions handed to retrieve_results are mole fractions summing to 1
- Outlet streams are single liquid phases with no designated solvent

**Code under test.** Calls DistillationColumn.retrieve_results, which constructs OutletDistillate and OutletBottom using the supplied compositions as mole_conc. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The code converts a mole-fraction input to concentration using pure-component molar densities and the ideal volume-additivity rule. Its expected-value expression is algebraically independent of the construction path and matches that rule. Passing a unit-summing fraction vector directly as mole_conc produces concentrations that differ substantially from the expected mixture-density-scaled values.

**Problems noted.**
- The check reads compound_database.json using species names from the column, so it depends on the fixture containing matching entries and ordering.
- The law depends on the stated ideal liquid mixing model; it would not describe a nonideal liquid-volume model.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.912); post: pass (1.42e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids (ideal-solution molar volume mixing); none confident on exact section

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
ISSUE = 58
KIND = "dimensional"
STATEMENT = ("The molar concentration of each species in a steady-state distillation "
             "outlet stream equals its mole fraction times the liquid mixture's molar "
             "density (mol/L), not the dimensionless mole fraction itself.")
EQUATION = r"c_i = x_i\,\bar{\rho}_{mix}, \qquad \bar{\rho}_{mix} = \left(\sum_j \frac{x_j M_j}{\rho_j}\right)^{-1}"
SYMBOLS = ("c_i: outlet stream molar concentration of species i [mol/L = kmol/m^3]; "
           "x_i: outlet mole fraction of species i (distillate or bottoms) [-]; "
           "M_j: molar mass of species j [g/mol]; rho_j: pure-liquid mass density of species j [kg/m^3]; "
           "rho_bar_mix: liquid mixture molar density [mol/L]")
ASSUMPTIONS = [
    "Ideal liquid mixing (Amagat volume additivity) using constant pure-component densities rho_liq from the database",
    "The distillate/bottoms compositions handed to retrieve_results are mole fractions summing to 1",
    "Outlet streams are single liquid phases with no designated solvent",
]
REFERENCE = "Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids (ideal-solution molar volume mixing); none confident on exact section"
# Purely algebraic chain (no solver); 1e-6 is far above float round-off (~1e-15)
# and far below the ~O(1) relative error the bug produces (c = x instead of x*rho).
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Streams import LiquidStream
    from PharmaPy.Distillation import DistillationColumn

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        db = json.load(f)

    z_feed = np.array([0.30, 0.25, 0.20, 0.15, 0.10])
    inlet = LiquidStream(path, temp=350.0, mole_frac=z_feed, mole_flow=10.0)

    col = DistillationColumn(pres=101325.0, q_feed=1.0, LK="A", HK="B",
                             perc_LK=95.0, perc_HK=5.0)
    col.Inlet = inlet
    names = col.name_species
    mw = np.array([float(db[n]["mw"]) for n in names])        # g/mol
    rho = np.array([float(db[n]["rho_liq"]) for n in names])  # kg/m3

    x_dist = np.array([0.55, 0.30, 0.08, 0.05, 0.02])
    x_bot = np.array([0.05, 0.20, 0.32, 0.25, 0.18])
    num_plates = 2
    x = np.vstack([x_dist, 0.5 * (x_dist + x_bot), x_bot])
    y = x.copy()
    T = np.array([340.0, 355.0, 370.0])

    col.retrieve_results(num_plates, x, y, T, 5.0, 5.0, 2.0, 1,
                         x_dist, x_bot, 1.2, 3.0)

    res = 0.0
    for stream, xs in ((col.OutletDistillate, x_dist), (col.OutletBottom, x_bot)):
        # mol/L: (kg/m3)/(g/mol) = kmol/m3 = mol/L
        rho_molar = 1.0 / np.sum(xs * mw / rho)
        c_exp = xs * rho_molar
        c = np.asarray(stream.mole_conc, dtype=float)
        res = max(res, float(np.max(np.abs(c - c_exp)) / max(np.max(np.abs(c_exp)), 1e-300)))
    return res

```
</details>


### i58_c2: For a homogeneous stream, species molar flow equals species molar concentration times volumetric flow. Converting cubic metres to litres gives the stated numerical relation.

**Statement.** For each outlet stream, the species molar flow computed as molar concentration times volumetric flow must equal total molar flow times mole fraction.

$$
1000\, c_i\, Q = \dot{N}\, x_i
$$

**Symbols.** c_i: outlet molar concentration of species i [mol/L]; Q: outlet volumetric flow [m^3/s] (1000 L/m^3 conversion factor); N_dot: outlet total molar flow [mol/s]; x_i: outlet mole fraction of species i [-]

**Assumptions.**
- The stream's concentration, volumetric flow, molar flow and composition all describe the same homogeneous liquid
- Single liquid phase, no solvent designation
- Distillate/bottoms compositions passed to retrieve_results are mole fractions summing to 1

**Code under test.** Calls DistillationColumn.retrieve_results and checks the concentration and volumetric flow of both outlet LiquidStreams against their specified molar flows and compositions. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. This is a stream material-flow identity, independently specified by the passed outlet flow and composition. With consistent PharmaPy units, concentration times volume flow gives species molar flow after the factor of 1000. The fraction-as-concentration bug breaks the identity for these inputs; using mole_frac lets the stream derive the proper concentration and volume from its molar flow.

**Problems noted.**
- The check relies on the outlet stream’s flow and volume bookkeeping being internally consistent; it is aimed at the concentration field error, not independent validation of the column material balance.
- It assumes the liquid stream is homogeneous and single phase, as stated.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.912); post: pass (1.16e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Felder & Rousseau, Elementary Principles of Chemical Processes (molar flow = concentration x volumetric flow); none confident on exact section

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
ISSUE = 58
KIND = "balance_closure"
STATEMENT = ("For each outlet stream, the species molar flow computed as molar "
             "concentration times volumetric flow must equal total molar flow times "
             "mole fraction.")
EQUATION = r"1000\, c_i\, Q = \dot{N}\, x_i"
SYMBOLS = ("c_i: outlet molar concentration of species i [mol/L]; Q: outlet volumetric flow [m^3/s] "
           "(1000 L/m^3 conversion factor); N_dot: outlet total molar flow [mol/s]; "
           "x_i: outlet mole fraction of species i [-]")
ASSUMPTIONS = [
    "The stream's concentration, volumetric flow, molar flow and composition all describe the same homogeneous liquid",
    "Single liquid phase, no solvent designation",
    "Distillate/bottoms compositions passed to retrieve_results are mole fractions summing to 1",
]
REFERENCE = "Felder & Rousseau, Elementary Principles of Chemical Processes (molar flow = concentration x volumetric flow); none confident on exact section"
# Algebraic identity, no solver: round-off ~1e-14. The bug gives c_i = x_i, so
# 1000*x_i*Q differs from N*x_i by roughly a factor of 10 here.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Streams import LiquidStream
    from PharmaPy.Distillation import DistillationColumn

    path = "tests/Flowsheet/data/compound_database.json"

    z_feed = np.array([0.30, 0.25, 0.20, 0.15, 0.10])
    inlet = LiquidStream(path, temp=350.0, mole_frac=z_feed, mole_flow=10.0)

    col = DistillationColumn(pres=101325.0, q_feed=1.0, LK="A", HK="B",
                             perc_LK=95.0, perc_HK=5.0)
    col.Inlet = inlet

    x_dist = np.array([0.55, 0.30, 0.08, 0.05, 0.02])
    x_bot = np.array([0.05, 0.20, 0.32, 0.25, 0.18])
    D, B = 4.0, 6.0  # mol/s
    num_plates = 2
    x = np.vstack([x_dist, 0.5 * (x_dist + x_bot), x_bot])
    T = np.array([340.0, 355.0, 370.0])

    col.retrieve_results(num_plates, x, x.copy(), T, B, D, 2.0, 1,
                         x_dist, x_bot, 1.2, 3.0)

    res = 0.0
    for stream, xs, N in ((col.OutletDistillate, x_dist, D), (col.OutletBottom, x_bot, B)):
        c = np.asarray(stream.mole_conc, dtype=float)    # mol/L
        Q = float(stream.vol_flow)                        # m3/s
        lhs = 1000.0 * c * Q                              # mol/s
        rhs = N * xs                                      # mol/s, physical spec
        res = max(res, float(np.max(np.abs(lhs - rhs)) / max(np.max(np.abs(rhs)), 1e-300)))
    return res

```
</details>


### i58_c3: Under ideal liquid volume additivity, species mass concentrations are mass fractions times mixture mass density, so their sum is the mixture density.

**Statement.** The mass concentrations of an outlet liquid stream are its mass fractions times the mixture mass density, so they add up to the ideal-mixture density in kg/m^3.

$$
\rho^{m}_i = w_i\,\rho_{mix}, \qquad w_i = \frac{x_i M_i}{\sum_j x_j M_j}, \qquad \rho_{mix} = \left(\sum_j \frac{w_j}{\rho_j}\right)^{-1}
$$

**Symbols.** rho^m_i: outlet mass concentration of species i [kg/m^3]; w_i: mass fraction of i [-]; x_i: mole fraction of i [-]; M_i: molar mass [g/mol]; rho_j: pure-liquid density [kg/m^3]; rho_mix: liquid mixture mass density [kg/m^3]

**Assumptions.**
- Ideal liquid mixing (volume additivity) with constant pure-component densities rho_liq
- Distillate/bottoms compositions passed to retrieve_results are mole fractions summing to 1
- Single liquid phase, no solvent designation

**Code under test.** Calls DistillationColumn.retrieve_results, then reads mass_conc from both constructed outlet LiquidStreams. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The independently calculated mass fractions and mixture density imply species mass concentrations that sum to the mixture density. PharmaPy derives mass_conc from mole_conc and molar mass using compatible numerical units. Treating the supplied fractions as mole_conc instead yields mass concentrations based on those dimensionless values, which violates the stated relation.

**Problems noted.**
- The expected mixture density relies on ideal volume additivity and constant database densities; a different liquid-volume model would require a different oracle.
- The fixture and species ordering must match the database lookup.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.912); post: pass (1.82e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids (ideal liquid mixture density); none confident on exact section

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
ISSUE = 58
KIND = "dimensional"
STATEMENT = ("The mass concentrations of an outlet liquid stream are its mass fractions "
             "times the mixture mass density, so they add up to the ideal-mixture "
             "density in kg/m^3.")
EQUATION = r"\rho^{m}_i = w_i\,\rho_{mix}, \qquad w_i = \frac{x_i M_i}{\sum_j x_j M_j}, \qquad \rho_{mix} = \left(\sum_j \frac{w_j}{\rho_j}\right)^{-1}"
SYMBOLS = ("rho^m_i: outlet mass concentration of species i [kg/m^3]; w_i: mass fraction of i [-]; "
           "x_i: mole fraction of i [-]; M_i: molar mass [g/mol]; rho_j: pure-liquid density [kg/m^3]; "
           "rho_mix: liquid mixture mass density [kg/m^3]")
ASSUMPTIONS = [
    "Ideal liquid mixing (volume additivity) with constant pure-component densities rho_liq",
    "Distillate/bottoms compositions passed to retrieve_results are mole fractions summing to 1",
    "Single liquid phase, no solvent designation",
]
REFERENCE = "Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids (ideal liquid mixture density); none confident on exact section"
# Algebraic, no solver. The bug gives mass_conc = x_i*M_i (~tens of kg/m3) versus
# ~1000 kg/m3 expected, so the relative error is O(1); round-off is ~1e-15.
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Streams import LiquidStream
    from PharmaPy.Distillation import DistillationColumn

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        db = json.load(f)

    z_feed = np.array([0.30, 0.25, 0.20, 0.15, 0.10])
    inlet = LiquidStream(path, temp=350.0, mole_frac=z_feed, mole_flow=10.0)

    col = DistillationColumn(pres=101325.0, q_feed=1.0, LK="A", HK="B",
                             perc_LK=95.0, perc_HK=5.0)
    col.Inlet = inlet
    names = col.name_species
    mw = np.array([float(db[n]["mw"]) for n in names])        # g/mol
    rho = np.array([float(db[n]["rho_liq"]) for n in names])  # kg/m3

    x_dist = np.array([0.55, 0.30, 0.08, 0.05, 0.02])
    x_bot = np.array([0.05, 0.20, 0.32, 0.25, 0.18])
    num_plates = 2
    x = np.vstack([x_dist, 0.5 * (x_dist + x_bot), x_bot])
    T = np.array([340.0, 355.0, 370.0])

    col.retrieve_results(num_plates, x, x.copy(), T, 6.0, 4.0, 2.0, 1,
                         x_dist, x_bot, 1.2, 3.0)

    res = 0.0
    for stream, xs in ((col.OutletDistillate, x_dist), (col.OutletBottom, x_bot)):
        w = xs * mw / np.sum(xs * mw)
        rho_mix = 1.0 / np.sum(w / rho)          # kg/m3
        mc_exp = w * rho_mix                     # kg/m3
        mc = np.asarray(stream.mass_conc, dtype=float)
        res = max(res, float(np.max(np.abs(mc - mc_exp)) / max(np.max(np.abs(mc_exp)), 1e-300)))
    return res

```
</details>


## #59: Medium: [Distillation] VLE calls drop gamma_model and use ideal activity coefficients

Category: thermo_model · touched: `PharmaPy/Distillation.py` · pre `1dd85bcf38` → post `515e3db55a`


### i59_c1: At the modified-Raoult bubble point, the vapor mole fractions sum to one, so the dynamic column's bubble-point residual vanishes.

**Statement.** On a plate whose temperature is the bubble point of its liquid under the configured activity model, the summation (bubble-point) residual in the dynamic column's material balances must vanish, i.e. sum_i x_i (K_i - 1) = 0 with K_i = gamma_i P_i^sat / P.

$$
r_j = \sum_i x_{ij}\left(\frac{\gamma_i(x_j,T_j)\,P_i^{sat}(T_j)}{P}-1\right)=0 \quad\text{at } T_j=T^{bub}_{\gamma}(x_j,P)
$$

**Symbols.** x_{ij}: liquid mole fraction of species i on plate j [-]; T_j: plate temperature [K], set to the modified-Raoult bubble point of x_j; gamma_i: UNIQUAC liquid activity coefficient [-]; P_i^sat: Antoine vapour pressure [Pa]; P: column pressure [Pa]; r_j: temperature (summation) residual returned in column 0 of material_balances [-].

**Assumptions.**
- Ideal vapour phase, liquid nonideality described by modified Raoult's law y_i = gamma_i x_i P_i^sat / P.
- The column is configured with gamma_model='UNIQUAC'; parameters ri=qi=qip=1 and a symmetric amk (3000 J/mol between species A and every other species, 0 otherwise) are attached in memory.
- All plate temperatures are subcritical, so Antoine vapour pressures apply (no Henry branch).
- The reference bubble temperature is solved independently with brentq on sum_i gamma_i x_i P_i^sat/P = 1.

**Code under test.** DynamicDistillation.material_balances, which computes the first residual column from x * (k_vals - 1). (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The oracle solves the bubble-point equation independently using UNIQUAC activity coefficients and saturation pressures, then checks the residual returned by the dynamic material balance. The implementation call omits gamma_model, so this check exercises the reported defect and can distinguish ideal K-values from the configured nonideal model.

**Problems noted.**
- The fixture depends on the compound database containing the stated species and valid UNIQUAC parameter support.
- The vector-temperature call relies on paired two-dimensional temperature and composition inputs being supported by the VLE implementation.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.338); post: pass (1.22e-15).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (modified Raoult's law, BUBL T calculation)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
ISSUE = 59
KIND = "balance_closure"
STATEMENT = ("On a plate whose temperature is the bubble point of its liquid under the "
             "configured activity model, the summation (bubble-point) residual in the "
             "dynamic column's material balances must vanish, i.e. sum_i x_i (K_i - 1) = 0 "
             "with K_i = gamma_i P_i^sat / P.")
EQUATION = r"r_j = \sum_i x_{ij}\left(\frac{\gamma_i(x_j,T_j)\,P_i^{sat}(T_j)}{P}-1\right)=0 \quad\text{at } T_j=T^{bub}_{\gamma}(x_j,P)"
SYMBOLS = ("x_{ij}: liquid mole fraction of species i on plate j [-]; T_j: plate temperature [K], "
           "set to the modified-Raoult bubble point of x_j; gamma_i: UNIQUAC liquid activity "
           "coefficient [-]; P_i^sat: Antoine vapour pressure [Pa]; P: column pressure [Pa]; "
           "r_j: temperature (summation) residual returned in column 0 of material_balances [-].")
ASSUMPTIONS = [
    "Ideal vapour phase, liquid nonideality described by modified Raoult's law y_i = gamma_i x_i P_i^sat / P.",
    "The column is configured with gamma_model='UNIQUAC'; parameters ri=qi=qip=1 and a symmetric amk "
    "(3000 J/mol between species A and every other species, 0 otherwise) are attached in memory.",
    "All plate temperatures are subcritical, so Antoine vapour pressures apply (no Henry branch).",
    "The reference bubble temperature is solved independently with brentq on sum_i gamma_i x_i P_i^sat/P = 1.",
]
REFERENCE = ("Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics "
             "(modified Raoult's law, BUBL T calculation)")
# Bubble T solved with xtol=1e-12 K; d(sum y)/dT ~ 0.05 1/K, so the floating-point residual
# is ~1e-12. Ideal K-values (the bug) give residuals of order 0.1 here.
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from scipy.optimize import brentq
    from PharmaPy.Streams import LiquidStream
    from PharmaPy.Distillation import DynamicDistillation

    path = "tests/Flowsheet/data/compound_database.json"
    pres = 101325.0  # [Pa]

    with open(path) as f:
        raw = json.load(f)
    names = list(raw.keys())
    ant = np.array([raw[n]["p_vap"] for n in names], dtype=float)  # log10(P/Pa)=a-b/(T+c)

    def psat(T):
        return 10.0 ** (ant[:, 0] - ant[:, 1] / (T + ant[:, 2]))  # [Pa]

    n = len(names)
    stream = LiquidStream(path, temp=340.0, pres=pres, mole_flow=1.0,
                          mole_frac=np.full(n, 1.0 / n))
    iA = names.index("A")
    amk = np.zeros((n, n))
    amk[iA, :] = 3000.0
    amk[:, iA] = 3000.0
    amk[iA, iA] = 0.0
    stream.ri = np.ones(n)
    stream.qi = np.ones(n)
    stream.qip = np.ones(n)
    stream.amk = amk

    def bubble_T(x):
        def f(T):
            g = np.asarray(stream.getActivityCoeff('UNIQUAC', mole_frac=x, temp=T))
            return float(np.sum(g * x * psat(T)) / pres - 1.0)
        return brentq(f, 250.0, 520.0, xtol=1e-12, rtol=1e-14, maxiter=500)

    col = DynamicDistillation(pres=pres, q_feed=1.0, LK="A", HK="B",
                              perc_LK=95.0, perc_HK=5.0, gamma_model='UNIQUAC')
    col.Inlet = stream
    col.bot_flowrate = 0.5   # [mol/s]
    col.dist_flowrate = 0.5  # [mol/s]
    col.reflux = 2.0         # [-]
    col.num_feed = 2         # [-]
    col.holdup = 10.0        # [mol]

    x = np.array([
        [0.05, 0.35, 0.20, 0.20, 0.20],
        [0.10, 0.30, 0.20, 0.20, 0.20],
        [0.20, 0.20, 0.20, 0.20, 0.20],
        [0.30, 0.10, 0.20, 0.20, 0.20],
        [0.40, 0.10, 0.10, 0.20, 0.20],
    ])
    temps = np.array([bubble_T(row) for row in x])

    mat = col.material_balances(0.0, temp=temps, x_liq=x)
    res_temp = np.asarray(mat)[:, 0]
    return float(np.max(np.abs(res_temp)))

```
</details>


### i59_c2: At a bubble point under modified Raoult's law, the equilibrium vapor composition sums to one and each component fraction is nonnegative.

**Statement.** Vapour compositions that the dynamic column reports for plates held at their (activity-model) bubble point must be valid mole fractions that sum to one.

$$
\left|\sum_i y_{ij}(t) - 1\right| = 0,\qquad y_{ij}=K_i x_{ij},\ T_j=T^{bub}_{\gamma}(x_j,P)
$$

**Symbols.** y_{ij}(t): vapour mole fraction of species i on plate j reported in result.y_vap [-]; x_{ij}: liquid mole fraction [-]; K_i: VLE ratio gamma_i P_i^sat/P [-]; T_j: plate temperature [K] set to the UNIQUAC modified-Raoult bubble point of x_j; P: pressure [Pa].

**Assumptions.**
- Ideal vapour, modified Raoult's law with UNIQUAC gamma (ri=qi=qip=1, symmetric amk with 3000 J/mol between A and every other species), attached in memory to the column's liquid phase.
- At a plate's bubble temperature the equilibrium vapour composition sums exactly to one.
- Subcritical temperatures (Antoine branch only).
- Two identical time rows are supplied as a synthetic state history; no time integration is performed.

**Code under test.** DynamicDistillation.retrieve_results, which recomputes vapor compositions from K-values and liquid compositions. (exercises the change: yes)

**Kind** bounds; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The candidate independently computes bubble temperatures with UNIQUAC, then inspects vapor compositions produced by the touched result-retrieval path. Because that path omits gamma_model, its reported vapor composition need not normalize at those bubble points, so the check can expose the defect.

**Problems noted.**
- The broad exception handler can hide downstream post-processing errors if col.result was already set; the returned residual still checks the vapor-composition property.
- The fixture depends on database species and attached UNIQUAC parameters matching the specified setup.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.338); post: pass (1.11e-15).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (modified Raoult's law, BUBL T calculation)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
ISSUE = 59
KIND = "bounds"
STATEMENT = ("Vapour compositions that the dynamic column reports for plates held at their "
             "(activity-model) bubble point must be valid mole fractions that sum to one.")
EQUATION = r"\left|\sum_i y_{ij}(t) - 1\right| = 0,\qquad y_{ij}=K_i x_{ij},\ T_j=T^{bub}_{\gamma}(x_j,P)"
SYMBOLS = ("y_{ij}(t): vapour mole fraction of species i on plate j reported in result.y_vap [-]; "
           "x_{ij}: liquid mole fraction [-]; K_i: VLE ratio gamma_i P_i^sat/P [-]; "
           "T_j: plate temperature [K] set to the UNIQUAC modified-Raoult bubble point of x_j; P: pressure [Pa].")
ASSUMPTIONS = [
    "Ideal vapour, modified Raoult's law with UNIQUAC gamma (ri=qi=qip=1, symmetric amk with "
    "3000 J/mol between A and every other species), attached in memory to the column's liquid phase.",
    "At a plate's bubble temperature the equilibrium vapour composition sums exactly to one.",
    "Subcritical temperatures (Antoine branch only).",
    "Two identical time rows are supplied as a synthetic state history; no time integration is performed.",
]
REFERENCE = ("Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics "
             "(modified Raoult's law, BUBL T calculation)")
# Bubble T solved to xtol=1e-12 K, so sum(y)-1 is ~1e-12; ideal K (the bug) gives ~0.1 deviations.
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from scipy.optimize import brentq
    from PharmaPy.Streams import LiquidStream
    from PharmaPy.Distillation import DynamicDistillation

    path = "tests/Flowsheet/data/compound_database.json"
    pres = 101325.0  # [Pa]

    with open(path) as f:
        raw = json.load(f)
    names = list(raw.keys())
    ant = np.array([raw[n]["p_vap"] for n in names], dtype=float)

    def psat(T):
        return 10.0 ** (ant[:, 0] - ant[:, 1] / (T + ant[:, 2]))  # [Pa]

    n = len(names)

    def make_stream():
        s = LiquidStream(path, temp=340.0, pres=pres, mole_flow=1.0,
                         mole_frac=np.full(n, 1.0 / n))
        iA = names.index("A")
        amk = np.zeros((n, n))
        amk[iA, :] = 3000.0
        amk[:, iA] = 3000.0
        amk[iA, iA] = 0.0
        s.ri = np.ones(n)
        s.qi = np.ones(n)
        s.qip = np.ones(n)
        s.amk = amk
        return s

    stream = make_stream()
    liquid = make_stream()

    def bubble_T(x):
        def f(T):
            g = np.asarray(stream.getActivityCoeff('UNIQUAC', mole_frac=x, temp=T))
            return float(np.sum(g * x * psat(T)) / pres - 1.0)
        return brentq(f, 250.0, 520.0, xtol=1e-12, rtol=1e-14, maxiter=500)

    col = DynamicDistillation(pres=pres, q_feed=1.0, LK="A", HK="B",
                              perc_LK=95.0, perc_HK=5.0, gamma_model='UNIQUAC')
    col.Inlet = stream
    col.Liquid_1 = liquid
    col.num_plates = 4
    col.bot_flowrate = 0.5
    col.dist_flowrate = 0.5
    col.reflux = 2.0
    col.num_feed = 2
    col.holdup = 10.0

    x = np.array([
        [0.05, 0.35, 0.20, 0.20, 0.20],
        [0.10, 0.30, 0.20, 0.20, 0.20],
        [0.20, 0.20, 0.20, 0.20, 0.20],
        [0.30, 0.10, 0.20, 0.20, 0.20],
        [0.40, 0.10, 0.10, 0.20, 0.20],
    ])
    temps = np.array([bubble_T(row) for row in x])
    profile = np.column_stack((temps, x))  # per plate: [T, x_1..x_n]
    row = profile.ravel()
    states = np.vstack((row, row))
    time = np.array([0.0, 1.0])

    col.result = None
    try:
        col.retrieve_results(time, states)
    except Exception:
        # y_vap is stored on self.result before downstream post-processing;
        # only fail if it was never produced.
        if col.result is None:
            raise

    y_vap = col.result.y_vap  # dict: species -> (num_times, num_plates)
    y = np.stack([np.asarray(y_vap[name]) for name in names], axis=-1)
    sums = y.sum(axis=-1)
    viol = np.max(np.abs(sums - 1.0))
    neg = max(0.0, -float(np.min(y)))
    return float(max(viol, neg))

```
</details>


### i59_c3: At a specified feed composition and bubble-point temperature, components with larger equilibrium K-values have greater volatility and must precede components with smaller K-values in the volatility ordering.

**Statement.** The volatility ranking used in the shortcut material balance must follow the nonideal K-values K_i = gamma_i P_i^sat / P of the configured activity model at the feed bubble point, not the ideal vapour-pressure ranking.

$$
\frac{K_i}{K_k} > 1.05 \;\Rightarrow\; \mathrm{rank}(i) < \mathrm{rank}(k),\qquad K_i=\frac{\gamma_i(z,T_b)P_i^{sat}(T_b)}{P}
$$

**Symbols.** K_i: nonideal VLE ratio of species i [-]; gamma_i: UNIQUAC activity coefficient at the feed composition z and its UNIQUAC bubble temperature T_b [K]; P_i^sat: Antoine vapour pressure [Pa]; P: column pressure [Pa]; rank(i): position of species i in column.sorted_by_volatility (0 = most volatile) [-].

**Assumptions.**
- Ideal vapour, modified Raoult's law; UNIQUAC with ri=qi=qip=1 and symmetric amk (3000 J/mol between A and every other species), attached in memory to the inlet stream.
- Feed z = [A 0.1, B 0.3, C 0.2, D 0.2, solvent 0.2] makes gamma_A about 3.7 and the others about 1.02, so K_A/K_D is about 3.5 although ideal P_D^sat/P_A^sat is about 1.04 (the ideal ranking flips this pair).
- Only pairs whose K ratio exceeds 5% are scored, so the ranking does not depend on the small ideal-vs-nonideal bubble-temperature difference or on exact ties (C and solvent are identical).
- Subcritical temperatures (Antoine branch only).

**Code under test.** DistillationColumn.global_material_bce, which computes feed K-values and stores sorted_by_volatility. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 0.01 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, medium confidence. The expected ordering is derived from independently calculated nonideal K-values, and the source path sorts using an ideal-default K-value call. The threshold excludes near-ties, while the reported fixture has a strongly separated pair whose ordering can expose the omitted activity model.

**Problems noted.**
- The implementation's bubble-point call in global_material_bce also omits an explicit activity-model argument; the candidate's expected bubble point is nonideal, so the check covers the intended end-to-end ordering behavior but not solely the K-value argument omission.
- The candidate labels this metamorphic, but it is an independent-oracle ordering check; that label does not undermine the physical relation.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.429); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Seader, Henley & Roper, Separation Process Principles (key components ordered by K-value in multicomponent shortcut distillation)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
ISSUE = 59
KIND = "metamorphic"
STATEMENT = ("The volatility ranking used in the shortcut material balance must follow the "
             "nonideal K-values K_i = gamma_i P_i^sat / P of the configured activity model at the "
             "feed bubble point, not the ideal vapour-pressure ranking.")
EQUATION = r"\frac{K_i}{K_k} > 1.05 \;\Rightarrow\; \mathrm{rank}(i) < \mathrm{rank}(k),\qquad K_i=\frac{\gamma_i(z,T_b)P_i^{sat}(T_b)}{P}"
SYMBOLS = ("K_i: nonideal VLE ratio of species i [-]; gamma_i: UNIQUAC activity coefficient at the feed "
           "composition z and its UNIQUAC bubble temperature T_b [K]; P_i^sat: Antoine vapour pressure [Pa]; "
           "P: column pressure [Pa]; rank(i): position of species i in column.sorted_by_volatility "
           "(0 = most volatile) [-].")
ASSUMPTIONS = [
    "Ideal vapour, modified Raoult's law; UNIQUAC with ri=qi=qip=1 and symmetric amk "
    "(3000 J/mol between A and every other species), attached in memory to the inlet stream.",
    "Feed z = [A 0.1, B 0.3, C 0.2, D 0.2, solvent 0.2] makes gamma_A about 3.7 and the others about 1.02, "
    "so K_A/K_D is about 3.5 although ideal P_D^sat/P_A^sat is about 1.04 (the ideal ranking flips this pair).",
    "Only pairs whose K ratio exceeds 5% are scored, so the ranking does not depend on the small "
    "ideal-vs-nonideal bubble-temperature difference or on exact ties (C and solvent are identical).",
    "Subcritical temperatures (Antoine branch only).",
]
REFERENCE = ("Seader, Henley & Roper, Separation Process Principles (key components ordered by K-value "
             "in multicomponent shortcut distillation)")
# Residual = fraction of strongly ordered pairs that are mis-ranked: 0 when correct, >= 1/10 if any
# pair is wrong. 0.01 separates the two cases.
TOLERANCE = 0.01


def residual() -> float:
    import json
    import numpy as np
    from scipy.optimize import brentq
    from PharmaPy.Streams import LiquidStream
    from PharmaPy.Distillation import DistillationColumn

    path = "tests/Flowsheet/data/compound_database.json"
    pres = 101325.0  # [Pa]

    with open(path) as f:
        raw = json.load(f)
    names = list(raw.keys())
    ant = np.array([raw[n]["p_vap"] for n in names], dtype=float)

    def psat(T):
        return 10.0 ** (ant[:, 0] - ant[:, 1] / (T + ant[:, 2]))  # [Pa]

    n = len(names)
    z = np.zeros(n)
    comp = {"A": 0.1, "B": 0.3, "C": 0.2, "D": 0.2, "solvent": 0.2}
    for k, v in comp.items():
        z[names.index(k)] = v

    stream = LiquidStream(path, temp=340.0, pres=pres, mole_flow=1.0, mole_frac=z)
    iA = names.index("A")
    amk = np.zeros((n, n))
    amk[iA, :] = 3000.0
    amk[:, iA] = 3000.0
    amk[iA, iA] = 0.0
    stream.ri = np.ones(n)
    stream.qi = np.ones(n)
    stream.qip = np.ones(n)
    stream.amk = amk

    def gam(x, T):
        return np.asarray(stream.getActivityCoeff('UNIQUAC', mole_frac=x, temp=T))

    def f(T):
        return float(np.sum(gam(z, T) * z * psat(T)) / pres - 1.0)

    Tb = brentq(f, 250.0, 520.0, xtol=1e-12, rtol=1e-14, maxiter=500)
    K = gam(z, Tb) * psat(Tb) / pres

    col = DistillationColumn(pres=pres, q_feed=1.0, LK="A", HK="B",
                             perc_LK=95.0, perc_HK=5.0, gamma_model='UNIQUAC')
    col.Inlet = stream
    col.global_material_bce(np.array(stream.mole_frac, dtype=float))
    order = list(col.sorted_by_volatility)
    rank = {name: order.index(name) for name in names}

    n_pairs = 0
    n_bad = 0
    for i in range(n):
        for k in range(n):
            if i != k and K[i] / K[k] > 1.05:
                n_pairs += 1
                if not rank[names[i]] < rank[names[k]]:
                    n_bad += 1
    return float(n_bad) / max(n_pairs, 1)

```
</details>


## #68: Critical: [Crystallizers] Energy balances crash in adiabatic/jacket modes and mix enthalpy bases

Category: units · touched: `PharmaPy/Crystallizers.py`, `PharmaPy/MixedPhases.py` · pre `4e1ea8be5e` → post `3350574d80`


### i68_c1: Slurry enthalpy per unit slurry volume is the phase-volume-fraction-weighted sum of each phase’s density times its specific enthalpy. Evaluating heat capacity must not alter the fractions later used to evaluate enthalpy.

**Statement.** The volumetric enthalpy of a slurry equals the volume-fraction-weighted sum of phase density times phase specific enthalpy, with volume fractions summing to 1, and it must not change because the slurry heat capacity was evaluated first using the same phase fractions (the order of property queries cannot change a state function).

$$
\hat{H}_{sl}(T) = \phi_L \rho_L h_L(T) + \phi_S \rho_S h_S(T),\quad \phi_L+\phi_S = 1,\quad h_k(T)=\sum_i w_{k,i}\int_{T_{ref}}^{T} c_{p,k,i}(\tau)\,d\tau
$$

**Symbols.** \hat{H}_{sl}: slurry enthalpy per unit slurry volume [J/m^3]; \phi_L, \phi_S: liquid and solid volume fractions of the slurry [-]; \rho_L, \rho_S: liquid and solid mass densities [kg/m^3]; h_L, h_S: liquid and solid specific enthalpies [J/kg]; w_{k,i}: mass fraction of species i in phase k [-]; c_{p,k,i}: specific heat capacity of pure species i in phase k [J/kg/K], from the database polynomial (J/mol/K coefficients divided by the molar mass in g/mol and multiplied by 1000); T: temperature [K]; T_ref = 298.15 K: enthalpy reference temperature

**Assumptions.**
- Ideal mixing: the liquid specific enthalpy is the mass-fraction-weighted sum of pure-liquid enthalpies (no excess enthalpy).
- Liquid density follows ideal volume additivity, 1/rho_L = sum_i w_i/rho_i, and the densities are temperature independent, as in the database.
- The solid is pure target compound A (the code puts an eps mass fraction on the other species, which is negligible).
- The caller's phase volume fractions [phi_L, phi_S] = [0.8, 0.2] are state variables: evaluating Cp, including the times_vliq option, must leave them unchanged.
- Tested for both a Python list and a numpy array of fractions, because the crystallizers pass lists.

**Code under test.** PharmaPy/MixedPhases.py: Slurry.getCp and Slurry.getEnthalpy (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The candidate independently integrates the database heat-capacity polynomials and forms the expected phase-weighted volumetric enthalpy. It calls getCp before getEnthalpy with both a list and an array, then checks that the caller’s fractions and the enthalpy remain correct. This directly exercises the in-place mutation defect.

**Problems noted.**
- The expected property calculation assumes ideal mixture rules; those are explicitly stated and match this implementation’s phase-property model.
- The list and array cases check the mutation directly; the computed enthalpy check also detects the resulting solid-term over-weighting.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.192); post: pass (7.29e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (enthalpy as a state function; ideal-solution mixing rules)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
ISSUE = 68
KIND = "metamorphic"
STATEMENT = ("The volumetric enthalpy of a slurry equals the volume-fraction-weighted sum of "
             "phase density times phase specific enthalpy, with volume fractions summing to 1, "
             "and it must not change because the slurry heat capacity was evaluated first "
             "using the same phase fractions (the order of property queries cannot change a state function).")
EQUATION = r"\hat{H}_{sl}(T) = \phi_L \rho_L h_L(T) + \phi_S \rho_S h_S(T),\quad \phi_L+\phi_S = 1,\quad h_k(T)=\sum_i w_{k,i}\int_{T_{ref}}^{T} c_{p,k,i}(\tau)\,d\tau"
SYMBOLS = ("\\hat{H}_{sl}: slurry enthalpy per unit slurry volume [J/m^3]; "
           "\\phi_L, \\phi_S: liquid and solid volume fractions of the slurry [-]; "
           "\\rho_L, \\rho_S: liquid and solid mass densities [kg/m^3]; "
           "h_L, h_S: liquid and solid specific enthalpies [J/kg]; "
           "w_{k,i}: mass fraction of species i in phase k [-]; "
           "c_{p,k,i}: specific heat capacity of pure species i in phase k [J/kg/K], from the database polynomial "
           "(J/mol/K coefficients divided by the molar mass in g/mol and multiplied by 1000); "
           "T: temperature [K]; T_ref = 298.15 K: enthalpy reference temperature")
ASSUMPTIONS = [
    "Ideal mixing: the liquid specific enthalpy is the mass-fraction-weighted sum of pure-liquid enthalpies (no excess enthalpy).",
    "Liquid density follows ideal volume additivity, 1/rho_L = sum_i w_i/rho_i, and the densities are temperature independent, as in the database.",
    "The solid is pure target compound A (the code puts an eps mass fraction on the other species, which is negligible).",
    "The caller's phase volume fractions [phi_L, phi_S] = [0.8, 0.2] are state variables: evaluating Cp, including the times_vliq option, must leave them unchanged.",
    "Tested for both a Python list and a numpy array of fractions, because the crystallizers pass lists.",
]
REFERENCE = "Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (enthalpy as a state function; ideal-solution mixing rules)"
# Purely algebraic check (polynomial integration plus weighted sums): only round-off,
# about 1e-13, is expected. The bug inflates the solid term by 1/phi_L = 1.25, which
# gives a residual of order 1e-1. So 1e-6 separates the two cleanly.
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import LiquidPhase, SolidPhase
    from PharmaPy.MixedPhases import Slurry

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        db = json.load(f)
    names = list(db.keys())
    mw = np.array([db[k]["mw"] for k in names], dtype=float)
    rho_l_pure = np.array([db[k]["rho_liq"] for k in names], dtype=float)
    rho_s_pure = np.array([db[k]["rho_solid"] for k in names], dtype=float)
    ncoef = max(len(db[k]["cp_liq"]) for k in names)
    cp_l = np.zeros((len(names), ncoef))
    for i, k in enumerate(names):
        cp_l[i, :len(db[k]["cp_liq"])] = db[k]["cp_liq"]
    cp_s_A = float(db[names[0]]["cp_solid"][0])  # J/mol/K, constant

    T = 330.0
    Tref = 298.15

    def h_liq_mass(temp, w):
        # integral of the cp polynomial, J/mol_i -> J/kg_i, then mass-fraction weighted
        k = np.arange(ncoef)
        integ = (cp_l / (k + 1)) @ (temp ** (k + 1) - Tref ** (k + 1))
        return float(np.dot(w, integ * 1000.0 / mw))

    w_l = np.array([0.1, 0.0, 0.0, 0.0, 0.9])
    w_s = np.array([1.0, 0.0, 0.0, 0.0, 0.0])

    liq = LiquidPhase(path, temp=T, mass_frac=w_l.copy(), vol=1e-3,
                      check_input=False)
    sol = SolidPhase(path, temp=T, mass_frac=w_s.copy())

    slurry = Slurry()
    slurry.Liquid_1 = liq
    slurry.Solid_1 = sol

    rho_l = 1.0 / np.dot(w_l, 1.0 / rho_l_pure)
    rho_s = rho_s_pure[0]
    dens = np.array([rho_l, rho_s])

    h_l = h_liq_mass(T, w_l)
    h_s = cp_s_A * (T - Tref) * 1000.0 / mw[0]

    phi_l, phi_s = 0.8, 0.2
    h_expected = phi_l * rho_l * h_l + phi_s * rho_s * h_s

    worst = 0.0
    for make in (lambda: [phi_l, phi_s], lambda: np.array([phi_l, phi_s])):
        phis = make()
        slurry.getCp(T, phis, dens.copy(), times_vliq=True)
        # fractions must be untouched and still sum to one
        r_frac = max(abs(float(phis[0]) - phi_l), abs(float(phis[1]) - phi_s),
                     abs(float(phis[0]) + float(phis[1]) - 1.0))
        h_sl = float(slurry.getEnthalpy(T, phis, dens.copy()))
        r_h = abs(h_sl - h_expected) / max(abs(h_expected), 1e-30)
        worst = max(worst, r_frac, r_h)
    return float(worst)

```
</details>


### i68_c2: For a well-mixed, adiabatic, constant-volume tank with equal feed and outlet flows and matching feed and tank composition, the liquid energy balance gives the stated temperature derivative. The MSMPR RHS should contain one temperature equation and no jacket-state equation when adiabatic.

**Statement.** For an adiabatic, constant-volume, perfectly mixed tank holding only liquid (no crystals, zero crystallization rate), fed with the same liquid at a different temperature, the energy balance gives rho V cp dT/dt = q rho_in [h(T_in) - h(T)], and the RHS has exactly one energy equation (no jacket state).

$$
\frac{dT}{dt} = \frac{q\,\rho_{in}\,[h(T_{in}) - h(T)]}{\rho\,V\,c_p(T)} \overset{\rho_{in}=\rho}{=} \frac{q}{V}\frac{h(T_{in})-h(T)}{c_p(T)},\qquad \dim(\dot{x}) = \dim(x)
$$

**Symbols.** T: tank temperature [K]; T_in: feed temperature [K]; q: volumetric feed (= outlet) flow [m^3/s]; V: tank liquid volume [m^3]; rho, rho_in: tank and feed liquid mass density [kg/m^3]; h(T): liquid specific enthalpy, the mass-weighted integral of the pure-component cp polynomials [J/kg]; c_p(T): liquid specific heat capacity, mass-fraction weighted [J/kg/K]; \dot{x}, x: RHS vector and state vector of the MSMPR model

**Assumptions.**
- MSMPR with adiabatic=True: no heat exchange with a jacket or the surroundings.
- Constant tank volume, with volumetric outflow equal to inflow and perfect mixing.
- No solids in the tank or feed (zero crystal distribution), and crystallization is switched off (the mass-transfer rate is set to 0 by replacing material_balances), so there is no latent-heat source.
- The feed has the same composition as the tank, so rho_in = rho (densities do not depend on temperature in the database). The feed is a plain LiquidStream (the liquid-inlet branch).
- Ideal-solution enthalpy: h is the mass-fraction-weighted pure-liquid enthalpy, and shaft work and pressure effects are neglected.
- If the RHS evaluation raises an exception (for example the reported TypeError on temp_ht=None), it counts as a violation.

**Code under test.** PharmaPy/Crystallizers.py: MSMPR.nomenclature, MSMPR.unit_model, and MSMPR.energy_balances (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The independently integrated liquid enthalpy and heat capacity give the expected CSTR temperature derivative. The candidate checks both that derivative and the RHS length. With adiabatic=True, the current model omits temp_ht from its states, but the energy balance still tries to use a jacket temperature and return a jacket equation; the caught exception or incorrect RHS size fails the check. Its energy derivative also detects the liquid-feed specific-enthalpy versus slurry-volumetric-enthalpy mismatch.

**Problems noted.**
- The test replaces material_balances, so it does not independently verify the equal feed/outlet material balance; this is appropriate for isolating the energy law, and the matching-composition assumption makes the zero concentration derivative physically consistent.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1e+06); post: pass (1.71e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Fogler, Elements of Chemical Reaction Engineering (unsteady CSTR energy balance); Randolph & Larson, Theory of Particulate Processes (MSMPR model)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
ISSUE = 68
KIND = "balance_closure"
STATEMENT = ("For an adiabatic, constant-volume, perfectly mixed tank holding only liquid "
             "(no crystals, zero crystallization rate), fed with the same liquid at a different "
             "temperature, the energy balance gives rho V cp dT/dt = q rho_in [h(T_in) - h(T)], "
             "and the RHS has exactly one energy equation (no jacket state).")
EQUATION = r"\frac{dT}{dt} = \frac{q\,\rho_{in}\,[h(T_{in}) - h(T)]}{\rho\,V\,c_p(T)} \overset{\rho_{in}=\rho}{=} \frac{q}{V}\frac{h(T_{in})-h(T)}{c_p(T)},\qquad \dim(\dot{x}) = \dim(x)"
SYMBOLS = ("T: tank temperature [K]; T_in: feed temperature [K]; q: volumetric feed (= outlet) flow [m^3/s]; "
           "V: tank liquid volume [m^3]; rho, rho_in: tank and feed liquid mass density [kg/m^3]; "
           "h(T): liquid specific enthalpy, the mass-weighted integral of the pure-component cp polynomials [J/kg]; "
           "c_p(T): liquid specific heat capacity, mass-fraction weighted [J/kg/K]; "
           "\\dot{x}, x: RHS vector and state vector of the MSMPR model")
ASSUMPTIONS = [
    "MSMPR with adiabatic=True: no heat exchange with a jacket or the surroundings.",
    "Constant tank volume, with volumetric outflow equal to inflow and perfect mixing.",
    "No solids in the tank or feed (zero crystal distribution), and crystallization is switched off (the mass-transfer rate is set to 0 by replacing material_balances), so there is no latent-heat source.",
    "The feed has the same composition as the tank, so rho_in = rho (densities do not depend on temperature in the database). The feed is a plain LiquidStream (the liquid-inlet branch).",
    "Ideal-solution enthalpy: h is the mass-fraction-weighted pure-liquid enthalpy, and shaft work and pressure effects are neglected.",
    "If the RHS evaluation raises an exception (for example the reported TypeError on temp_ht=None), it counts as a violation.",
]
REFERENCE = "Fogler, Elements of Chemical Reaction Engineering (unsteady CSTR energy balance); Randolph & Larson, Theory of Particulate Processes (MSMPR model)"
# Single algebraic RHS evaluation, no integrator. The expected value is exact for constant
# density, so the residual is round-off, about 1e-12. The basis-mixing bug gives an O(1)
# or larger error, and the crash returns 1e6.
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import sys
    import types
    import importlib
    import copy
    import numpy as np

    def _import_cryst():
        try:
            return importlib.import_module("PharmaPy.Crystallizers")
        except ModuleNotFoundError as exc:
            if not str(exc.name or "").startswith("assimulo"):
                raise
            a = types.ModuleType("assimulo")
            s = types.ModuleType("assimulo.solvers")
            p = types.ModuleType("assimulo.problem")
            e = types.ModuleType("assimulo.exception")
            s.CVode = object
            p.Explicit_Problem = object
            e.TerminateSimulation = Exception
            a.solvers, a.problem, a.exception = s, p, e
            sys.modules.update({"assimulo": a, "assimulo.solvers": s,
                                "assimulo.problem": p, "assimulo.exception": e})
            sys.modules.pop("PharmaPy.Crystallizers", None)
            return importlib.import_module("PharmaPy.Crystallizers")

    Cr = _import_cryst()
    from PharmaPy.Phases import LiquidPhase, SolidPhase
    from PharmaPy.Streams import LiquidStream

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        db = json.load(f)
    names = list(db.keys())
    mw = np.array([db[k]["mw"] for k in names], dtype=float)
    ncoef = max(len(db[k]["cp_liq"]) for k in names)
    cp_c = np.zeros((len(names), ncoef))
    for i, k in enumerate(names):
        cp_c[i, :len(db[k]["cp_liq"])] = db[k]["cp_liq"]
    kk = np.arange(ncoef)

    def h_mass(temp, w):  # J/kg, reference cancels in differences
        integ = (cp_c / (kk + 1)) @ (temp ** (kk + 1) - 298.15 ** (kk + 1))
        return float(np.dot(w, integ * 1000.0 / mw))

    def cp_mass(temp, w):  # J/kg/K
        return float(np.dot(w, (cp_c @ temp ** kk) * 1000.0 / mw))

    w = np.array([0.1, 0.0, 0.0, 0.0, 0.9])
    T, T_in = 310.0, 330.0
    V, q = 0.01, 2e-5
    x = np.linspace(1.0, 100.0, 20)
    n = len(x)

    liq = LiquidPhase(path, temp=T, mass_frac=w.copy(), vol=V,
                      check_input=False)
    sol = SolidPhase(path, temp=T, mass_frac=np.array([1.0, 0.0, 0.0, 0.0, 0.0]),
                     x_distrib=x, distrib=np.zeros(n))

    cr = Cr.MSMPR("A", adiabatic=True)
    cr.Phases = [liq, sol]
    cr.Inlet = LiquidStream(path, temp=T_in, mass_frac=w.copy(), vol_flow=q,
                            check_input=False)
    cr.vol_tank = V
    cr.diam_tank = (4.0 / np.pi * V) ** (1.0 / 3.0)
    cr.area_base = np.pi / 4.0 * cr.diam_tank ** 2

    c_tank = np.array(cr.Liquid_1.mass_conc, dtype=float).copy()
    nsp = len(c_tank)
    base_inputs = {"Inlet": {"vol_flow": q, "temp": T_in,
                             "distrib": np.zeros(n)},
                   "Liquid_1": {"mass_conc": c_tank.copy()}}
    cr.get_inputs = lambda time: copy.deepcopy(base_inputs)
    # switch off crystallization: zero material derivatives, zero mass-transfer rate
    cr.material_balances = lambda *a, **k: (np.zeros(n + nsp), 0.0)

    states = np.concatenate([np.zeros(n), c_tank, [T]])
    try:
        rhs = np.asarray(cr.unit_model(0.0, states, None), dtype=float).ravel()
    except (TypeError, AttributeError, ValueError, KeyError, IndexError):
        return 1e6
    if rhs.size != states.size:
        return 1e6

    dT = float(rhs[n + nsp])
    expected = q / V * (h_mass(T_in, w) - h_mass(T, w)) / cp_mass(T, w)
    return abs(dT - expected) / max(abs(expected), 1e-30)

```
</details>


### i68_c3: For a semibatch tank with no outlet, constant density, no solids, and feed composition matching the tank, the instantaneous energy balance gives the stated temperature derivative. If jacket and coolant inlet temperatures equal the tank temperature, the jacket derivative is zero at that instant.

**Statement.** For a jacketed semibatch tank holding only liquid (no crystals, no crystallization), fed with liquid of the same composition at T_in, with the jacket and the cooling-water inlet both at the tank temperature (no wall heat flux), the energy balance gives rho V cp dT/dt = q rho_in [h(T_in) - h(T)], and the jacket temperature stays constant.

$$
\frac{d(\rho V h)}{dt} = q\rho_{in}h(T_{in}),\ \frac{d(\rho V)}{dt}=q\rho_{in}\ \Rightarrow\ \frac{dT}{dt}=\frac{q\,\rho_{in}[h(T_{in})-h(T)]}{\rho V c_p(T)};\qquad \frac{dT_{ht}}{dt}\Big|_{T_{ht}=T=T_{ht,in}}=0
$$

**Symbols.** T: tank temperature [K]; T_in: feed temperature [K]; T_ht: jacket temperature [K]; T_{ht,in}: cooling-water inlet temperature [K]; q: volumetric feed flow [m^3/s]; V: liquid volume in the tank [m^3]; rho, rho_in: tank and feed liquid densities [kg/m^3]; h(T): liquid specific enthalpy from the integrated cp polynomials, mass-fraction weighted [J/kg]; c_p(T): liquid specific heat capacity [J/kg/K]

**Assumptions.**
- SemibatchCryst with adiabatic=False (jacket states temp and temp_ht present) and a CoolingWater utility whose inlet temperature equals T.
- Initial jacket temperature T_ht = T, so the wall heat flux U A (T - T_ht) is zero, and the jacket sees no driving force from its inlet water either.
- No outflow, perfect mixing, and densities that do not depend on temperature. The feed has the tank composition, so rho_in = rho.
- No solids present and crystallization switched off (material_balances replaced so the mass-transfer rate is 0), so there is no latent-heat source.
- The feed is a plain LiquidStream (the liquid-inlet branch). Ideal-solution enthalpy; work and pressure effects are neglected.
- If the RHS evaluation raises an exception (for example the reported AttributeError on temp_ht_in), it counts as a violation.

**Code under test.** PharmaPy/Crystallizers.py: SemibatchCryst.unit_model and SemibatchCryst.energy_balances (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **wrong**, high confidence. The temperature and jacket equations are physically valid for the stated semibatch conditions, and the candidate calls the affected energy balance. However, its replacement material_balances returns zero for the volume derivative despite a nonzero feed and no outlet. That creates a material-inconsistent setup for the claimed semibatch model, so the candidate does not test the law under the assumptions it states.

**Problems noted.**
- The patched material_balances forces dV/dt=0 even though the candidate specifies nonzero feed and no outlet; the semibatch liquid volume should increase at the feed rate when there are no solids or outlet.
- The assertion checks temperature and jacket derivatives but does not check the volume derivative that would expose this inconsistency.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1e+06); post: pass (1.71e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Fogler, Elements of Chemical Reaction Engineering (semibatch reactor energy balance with heat exchange)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
ISSUE = 68
KIND = "balance_closure"
STATEMENT = ("For a jacketed semibatch tank holding only liquid (no crystals, no crystallization), "
             "fed with liquid of the same composition at T_in, with the jacket and the cooling-water "
             "inlet both at the tank temperature (no wall heat flux), the energy balance gives "
             "rho V cp dT/dt = q rho_in [h(T_in) - h(T)], and the jacket temperature stays constant.")
EQUATION = r"\frac{d(\rho V h)}{dt} = q\rho_{in}h(T_{in}),\ \frac{d(\rho V)}{dt}=q\rho_{in}\ \Rightarrow\ \frac{dT}{dt}=\frac{q\,\rho_{in}[h(T_{in})-h(T)]}{\rho V c_p(T)};\qquad \frac{dT_{ht}}{dt}\Big|_{T_{ht}=T=T_{ht,in}}=0"
SYMBOLS = ("T: tank temperature [K]; T_in: feed temperature [K]; T_ht: jacket temperature [K]; "
           "T_{ht,in}: cooling-water inlet temperature [K]; q: volumetric feed flow [m^3/s]; "
           "V: liquid volume in the tank [m^3]; rho, rho_in: tank and feed liquid densities [kg/m^3]; "
           "h(T): liquid specific enthalpy from the integrated cp polynomials, mass-fraction weighted [J/kg]; "
           "c_p(T): liquid specific heat capacity [J/kg/K]")
ASSUMPTIONS = [
    "SemibatchCryst with adiabatic=False (jacket states temp and temp_ht present) and a CoolingWater utility whose inlet temperature equals T.",
    "Initial jacket temperature T_ht = T, so the wall heat flux U A (T - T_ht) is zero, and the jacket sees no driving force from its inlet water either.",
    "No outflow, perfect mixing, and densities that do not depend on temperature. The feed has the tank composition, so rho_in = rho.",
    "No solids present and crystallization switched off (material_balances replaced so the mass-transfer rate is 0), so there is no latent-heat source.",
    "The feed is a plain LiquidStream (the liquid-inlet branch). Ideal-solution enthalpy; work and pressure effects are neglected.",
    "If the RHS evaluation raises an exception (for example the reported AttributeError on temp_ht_in), it counts as a violation.",
]
REFERENCE = "Fogler, Elements of Chemical Reaction Engineering (semibatch reactor energy balance with heat exchange)"
# Single algebraic RHS evaluation, no integrator. For constant density the expected values
# are exact, so the residual is round-off, about 1e-12. Mixing a J/kg feed enthalpy with a
# J/m^3 holdup enthalpy gives an error of order 1e2 or more, and the crash returns 1e6.
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import sys
    import types
    import importlib
    import copy
    import numpy as np

    def _import_cryst():
        try:
            return importlib.import_module("PharmaPy.Crystallizers")
        except ModuleNotFoundError as exc:
            if not str(exc.name or "").startswith("assimulo"):
                raise
            a = types.ModuleType("assimulo")
            s = types.ModuleType("assimulo.solvers")
            p = types.ModuleType("assimulo.problem")
            e = types.ModuleType("assimulo.exception")
            s.CVode = object
            p.Explicit_Problem = object
            e.TerminateSimulation = Exception
            a.solvers, a.problem, a.exception = s, p, e
            sys.modules.update({"assimulo": a, "assimulo.solvers": s,
                                "assimulo.problem": p, "assimulo.exception": e})
            sys.modules.pop("PharmaPy.Crystallizers", None)
            return importlib.import_module("PharmaPy.Crystallizers")

    Cr = _import_cryst()
    from PharmaPy.Phases import LiquidPhase, SolidPhase
    from PharmaPy.Streams import LiquidStream
    from PharmaPy.Utilities import CoolingWater

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        db = json.load(f)
    names = list(db.keys())
    mw = np.array([db[k]["mw"] for k in names], dtype=float)
    ncoef = max(len(db[k]["cp_liq"]) for k in names)
    cp_c = np.zeros((len(names), ncoef))
    for i, k in enumerate(names):
        cp_c[i, :len(db[k]["cp_liq"])] = db[k]["cp_liq"]
    kk = np.arange(ncoef)

    def h_mass(temp, w):  # J/kg
        integ = (cp_c / (kk + 1)) @ (temp ** (kk + 1) - 298.15 ** (kk + 1))
        return float(np.dot(w, integ * 1000.0 / mw))

    def cp_mass(temp, w):  # J/kg/K
        return float(np.dot(w, (cp_c @ temp ** kk) * 1000.0 / mw))

    w = np.array([0.1, 0.0, 0.0, 0.0, 0.9])
    T, T_in = 310.0, 330.0
    V, q = 0.01, 2e-5
    vol_tank = 0.02
    x = np.linspace(1.0, 100.0, 20)
    n = len(x)

    liq = LiquidPhase(path, temp=T, mass_frac=w.copy(), vol=V,
                      check_input=False)
    sol = SolidPhase(path, temp=T, mass_frac=np.array([1.0, 0.0, 0.0, 0.0, 0.0]),
                     x_distrib=x, distrib=np.zeros(n))

    cr = Cr.SemibatchCryst("A", vol_tank=vol_tank, adiabatic=False)
    cr.Phases = [liq, sol]
    cr.Inlet = LiquidStream(path, temp=T_in, mass_frac=w.copy(), vol_flow=q,
                            check_input=False)
    cr.Utility = CoolingWater(vol_flow=1e-4, temp_in=T)
    cr.diam_tank = (4.0 / np.pi * vol_tank) ** (1.0 / 3.0)
    cr.area_base = np.pi / 4.0 * cr.diam_tank ** 2

    c_tank = np.array(cr.Liquid_1.mass_conc, dtype=float).copy()
    nsp = len(c_tank)
    base_inputs = {"Inlet": {"vol_flow": q, "temp": T_in,
                             "distrib": np.zeros(n)},
                   "Liquid_1": {"mass_conc": c_tank.copy()}}
    cr.get_inputs = lambda time: copy.deepcopy(base_inputs)
    # switch off crystallization: zero material derivatives (distrib, conc, vol), zero transfer
    cr.material_balances = lambda *a, **k: (np.zeros(n + nsp + 1), 0.0)

    # states: [total_distrib (n), mass_conc (nsp), vol, temp, temp_ht]
    states = np.concatenate([np.zeros(n), c_tank, [V, T, T]])
    try:
        rhs = np.asarray(cr.unit_model(0.0, states, None), dtype=float).ravel()
    except (TypeError, AttributeError, ValueError, KeyError, IndexError):
        return 1e6
    if rhs.size != states.size:
        return 1e6

    dT = float(rhs[n + nsp + 1])
    dTht = float(rhs[n + nsp + 2])
    expected = q / V * (h_mass(T_in, w) - h_mass(T, w)) / cp_mass(T, w)
    scale = max(abs(expected), 1e-30)
    return max(abs(dT - expected) / scale, abs(dTht) / scale)

```
</details>


## #72: High: [Distillation] Shortcut design crashes below Rmin and ignores q_feed in Underwood calculation

Category: thermo_model · touched: `PharmaPy/Distillation.py` · pre `660919eb5b` → post `8c7d14d806`


### i72_c1: For a binary constant-relative-volatility column under constant molar overflow, the minimum-reflux pinch is the intersection of the feed q-line and equilibrium curve; the rectifying operating line through that pinch and the distillate determines R_min.

**Statement.** For a binary constant-relative-volatility mixture, the shortcut minimum reflux must equal the McCabe-Thiele pinch value, where the operating lines, the q-line and the equilibrium curve all meet, for any feed quality q.

$$
R_{min} = \frac{x_D - y^*}{y^* - x^*},\quad y^* = \frac{\alpha x^*}{1+(\alpha-1)x^*},\quad (q-1)\,y^* = q\,x^* - z_F
$$

**Symbols.** R_min: minimum reflux ratio L/D [-]; x_D: light-key mole fraction in distillate [-]; z_F: light-key mole fraction in feed [-]; q: feed liquid fraction (feed quality) [-]; alpha: relative volatility LK/HK [-]; x^*, y^*: liquid/vapour light-key mole fractions at the feed pinch [-]

**Assumptions.**
- Binary mixture with constant relative volatility (get_alpha replaced by a constant vector)
- Constant molar overflow
- Ideal VLE curve without tangent pinch, so the pinch is at the q-line/equilibrium intersection
- q_feed is the molar liquid fraction of the feed, as documented in the DistillationColumn docstring

**Code under test.** PharmaPy/Distillation.py: DistillationColumn.calc_min_reflux (exercises the change: yes)

**Kind** balance_closure; **tolerance** 0.001 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The expected minimum reflux is derived independently from the binary equilibrium curve, q-line, and operating-line geometry. The tested inputs are materially balanced, and the range of q values varies the feed condition that the current Underwood calculation omits. The check calls calc_min_reflux directly, the affected method.

**Problems noted.**
- The oracle assumes the feed intersection is the controlling pinch; that is appropriate for this stated binary test setup, but should not be generalized to arbitrary multicomponent or non-ideal systems.
- The relative tolerance is justified by the candidate's stated optimizer-error estimate; actual optimizer behavior can depend on the supplied alpha ordering.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.476); post: pass (1.22e-08).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). McCabe, Smith & Harriott, Unit Operations of Chemical Engineering (McCabe-Thiele minimum reflux); Seader & Henley, Separation Process Principles

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
ISSUE = 72
KIND = "balance_closure"
STATEMENT = ("For a binary constant-relative-volatility mixture, the shortcut minimum reflux "
             "must equal the McCabe-Thiele pinch value, where the operating lines, the q-line "
             "and the equilibrium curve all meet, for any feed quality q.")
EQUATION = r"R_{min} = \frac{x_D - y^*}{y^* - x^*},\quad y^* = \frac{\alpha x^*}{1+(\alpha-1)x^*},\quad (q-1)\,y^* = q\,x^* - z_F"
SYMBOLS = ("R_min: minimum reflux ratio L/D [-]; x_D: light-key mole fraction in distillate [-]; "
           "z_F: light-key mole fraction in feed [-]; q: feed liquid fraction (feed quality) [-]; "
           "alpha: relative volatility LK/HK [-]; x^*, y^*: liquid/vapour light-key mole fractions "
           "at the feed pinch [-]")
ASSUMPTIONS = [
    "Binary mixture with constant relative volatility (get_alpha replaced by a constant vector)",
    "Constant molar overflow",
    "Ideal VLE curve without tangent pinch, so the pinch is at the q-line/equilibrium intersection",
    "q_feed is the molar liquid fraction of the feed, as documented in the DistillationColumn docstring",
]
REFERENCE = "McCabe, Smith & Harriott, Unit Operations of Chemical Engineering (McCabe-Thiele minimum reflux); Seader & Henley, Separation Process Principles"
# The code finds phi by L-BFGS-B on a squared residual (tol=1e-10). This gives a phi error of
# about 1e-5 and a relative error in R_min of about 1e-4 at most. Ignoring q changes R_min by
# more than 30 % here, so 1e-3 separates solver noise from the bug.
TOLERANCE = 1e-3


def residual() -> float:
    import numpy as np
    from scipy.optimize import brentq
    from PharmaPy.Distillation import DistillationColumn

    alpha_lk = 2.5
    alpha = np.array([alpha_lk, 1.0])
    z = np.array([0.5, 0.5])
    x_dist = np.array([0.95, 0.05])
    x_bot = np.array([0.05, 0.95])
    D, B = 0.5, 0.5

    worst = 0.0
    for q in (0.0, 0.5, 1.0, 1.4):
        col = DistillationColumn(pres=101325.0, q_feed=q, LK='A', HK='B',
                                 perc_LK=95.0, perc_HK=5.0)
        col.name_species = ['A', 'B']
        col.num_species = 2
        col.LK_index = 0
        col.HK_index = 1
        col.z_feed = z.copy()
        col.feed_flowrate = 1.0
        col.get_alpha = lambda *args, **kwargs: alpha.copy()

        try:
            r_code = float(np.squeeze(col.calc_min_reflux(
                x_dist.copy(), x_bot.copy(), D, B, z.copy())))
        except Exception:
            return float('inf')

        # independent McCabe-Thiele pinch
        def yeq(x):
            return alpha_lk * x / (1 + (alpha_lk - 1) * x)

        def h(x):
            return (q - 1) * yeq(x) - q * x + z[0]

        xs = brentq(h, 1e-12, 1 - 1e-12, xtol=1e-14)
        ys = yeq(xs)
        r_phys = (x_dist[0] - ys) / (ys - xs)

        worst = max(worst, abs(r_code - r_phys) / max(abs(r_phys), 1e-12))
    return worst

```
</details>


### i72_c2: Reflux at or above R_min is physically feasible with respect to the minimum-reflux bound. The exact fallback R_used = 1.5 R_min is a design heuristic, not a physical law.

**Statement.** When a positive reflux below the minimum is requested, the design must run at a feasible reflux at or above R_min. The documented fallback is 1.5*R_min, with R_min the Underwood/pinch minimum for the current feed.

$$
R < R_{min} \;\Rightarrow\; R_{used} = 1.5\,R_{min} \ge R_{min},\qquad R_{min}^{q=1} = \frac{1}{\alpha-1}\left(\frac{x_D}{z_F} - \frac{\alpha (1-x_D)}{1-z_F}\right)
$$

**Symbols.** R: user-specified reflux ratio [-]; R_used: reflux ratio returned by calculate_heuristics [-]; R_min: minimum reflux ratio [-]; alpha: LK/HK relative volatility [-]; x_D: LK mole fraction in distillate [-]; z_F: LK mole fraction in feed [-]

**Assumptions.**
- Binary mixture, constant relative volatility alpha = 2.5
- Saturated-liquid feed (q = 1), so the closed-form Underwood/King R_min applies and the q-handling defect is not involved
- Constant molar overflow
- Global material balance and Fenske N_min are replaced with fixed physically consistent values (D = B = 0.5, x_D = 0.95)
- Documented heuristic: a positive reflux below R_min is replaced by 1.5*R_min

**Code under test.** PharmaPy/Distillation.py: DistillationColumn.calculate_heuristics and DistillationColumn.calc_min_reflux (exercises the change: yes)

**Kind** bounds; **tolerance** 0.001 (relative).

**Reviewer** (codex:gpt-6-luna): **wrong**, high confidence. The fixture would catch the current AttributeError and checks a valid physical lower bound using an independently calculated R_min. But it also requires the exact 1.5 multiplier. Physics only requires reflux at or above R_min; the multiplier is an arbitrary heuristic, so the check would reject a physically correct implementation that chose another feasible fallback. That makes it unsuitable as a physics-oracle invariant.

**Problems noted.**
- The exact 1.5*R_min expectation is a code or product heuristic, not a physical law.
- The check's physical feasibility assertion is secondary to its exact heuristic-output assertion.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (inf); post: pass (3.53e-09).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Seader & Henley, Separation Process Principles (Underwood minimum reflux, binary closed form); King, Separation Processes

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
ISSUE = 72
KIND = "bounds"
STATEMENT = ("When a positive reflux below the minimum is requested, the design must run at a "
             "feasible reflux at or above R_min. The documented fallback is 1.5*R_min, with "
             "R_min the Underwood/pinch minimum for the current feed.")
EQUATION = r"R < R_{min} \;\Rightarrow\; R_{used} = 1.5\,R_{min} \ge R_{min},\qquad R_{min}^{q=1} = \frac{1}{\alpha-1}\left(\frac{x_D}{z_F} - \frac{\alpha (1-x_D)}{1-z_F}\right)"
SYMBOLS = ("R: user-specified reflux ratio [-]; R_used: reflux ratio returned by calculate_heuristics [-]; "
           "R_min: minimum reflux ratio [-]; alpha: LK/HK relative volatility [-]; "
           "x_D: LK mole fraction in distillate [-]; z_F: LK mole fraction in feed [-]")
ASSUMPTIONS = [
    "Binary mixture, constant relative volatility alpha = 2.5",
    "Saturated-liquid feed (q = 1), so the closed-form Underwood/King R_min applies and the q-handling defect is not involved",
    "Constant molar overflow",
    "Global material balance and Fenske N_min are replaced with fixed physically consistent values (D = B = 0.5, x_D = 0.95)",
    "Documented heuristic: a positive reflux below R_min is replaced by 1.5*R_min",
]
REFERENCE = "Seader & Henley, Separation Process Principles (Underwood minimum reflux, binary closed form); King, Separation Processes"
# Same L-BFGS-B phi accuracy as candidate 1, so the relative error in R_min is about 1e-4 at
# most. A crash returns inf.
TOLERANCE = 1e-3


def residual() -> float:
    import numpy as np
    from PharmaPy.Distillation import DistillationColumn

    alpha_lk = 2.5
    alpha = np.array([alpha_lk, 1.0])
    z = np.array([0.5, 0.5])
    x_dist = np.array([0.95, 0.05])
    x_bot = np.array([0.05, 0.95])
    D, B = 0.5, 0.5

    # closed-form binary Underwood minimum reflux, saturated-liquid feed
    r_min = (1.0 / (alpha_lk - 1)) * (x_dist[0] / z[0]
                                      - alpha_lk * (1 - x_dist[0]) / (1 - z[0]))  # = 1.1

    col = DistillationColumn(pres=101325.0, q_feed=1.0, LK='A', HK='B',
                             perc_LK=95.0, perc_HK=5.0, reflux=0.5 * r_min,
                             num_plates=10, num_feed=5)
    col.name_species = ['A', 'B']
    col.num_species = 2
    col.LK_index = 0
    col.HK_index = 1
    col.z_feed = z.copy()
    col.feed_flowrate = 1.0
    col.get_alpha = lambda *args, **kwargs: alpha.copy()
    col.global_material_bce = lambda *args, **kwargs: (x_dist.copy(), x_bot.copy(), D, B)
    col.calc_num_min = lambda *args, **kwargs: 5.0

    try:
        out = col.calculate_heuristics()
    except Exception:
        return float('inf')

    r_used = float(np.squeeze(out['reflux']))
    expected = 1.5 * r_min
    res = abs(r_used - expected) / expected
    if r_used < r_min:  # infeasible reflux regardless of heuristic
        res = max(res, (r_min - r_used) / r_min)
    return res

```
</details>


### i72_c3: For constant-relative-volatility distillation under constant molar overflow, the selected Underwood root satisfies the feed equation with right-hand side 1-q, and the minimum reflux follows from the distillate equation.

**Statement.** For a three-component feed with constant relative volatility, the minimum reflux must satisfy both Underwood equations. The common root phi between the key volatilities must solve the feed equation with right-hand side 1 - q.

$$
\sum_i \frac{\alpha_i z_i}{\alpha_i - \phi} = 1 - q,\quad \alpha_{HK}<\phi<\alpha_{LK};\qquad R_{min} + 1 = \sum_i \frac{\alpha_i x_{D,i}}{\alpha_i - \phi}
$$

**Symbols.** alpha_i: relative volatility of species i referred to the heavy key [-]; z_i: feed mole fraction [-]; q: feed liquid fraction (feed quality) [-]; phi: Underwood root [-]; x_{D,i}: distillate mole fraction [-]; R_min: minimum reflux ratio L/D [-]

**Assumptions.**
- Constant relative volatilities alpha = [4, 2, 1] (light non-key, LK, HK)
- Constant molar overflow
- Adjacent keys, so a single root lies between alpha_HK and alpha_LK and is unique (the left side is monotonic in phi there)
- Sharp split of the light non-key into the distillate, with 95 % LK and 5 % HK recovered overhead
- q_feed is the molar liquid fraction of the feed

**Code under test.** PharmaPy/Distillation.py: DistillationColumn.calc_min_reflux (exercises the change: yes)

**Kind** balance_closure; **tolerance** 0.001 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The test computes the root independently with brentq and evaluates the second Underwood equation independently of the implementation. Its feed qualities exercise the omitted q term, and the multicomponent composition exercises the actual species summation in calc_min_reflux.

**Problems noted.**
- The sharp split and adjacent-key assumptions are specific to the fixture; the equation itself remains applicable to the stated constant-relative-volatility model.
- The chosen q values and composition should yield a positive, well-defined minimum reflux for the comparison to be meaningful.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.359); post: pass (1.18e-08).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Underwood, A.J.V., Chem. Eng. Prog. 44 (1948) 603; Seader & Henley, Separation Process Principles (Class 2 Underwood method)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
ISSUE = 72
KIND = "balance_closure"
STATEMENT = ("For a three-component feed with constant relative volatility, the minimum reflux "
             "must satisfy both Underwood equations. The common root phi between the key "
             "volatilities must solve the feed equation with right-hand side 1 - q.")
EQUATION = r"\sum_i \frac{\alpha_i z_i}{\alpha_i - \phi} = 1 - q,\quad \alpha_{HK}<\phi<\alpha_{LK};\qquad R_{min} + 1 = \sum_i \frac{\alpha_i x_{D,i}}{\alpha_i - \phi}"
SYMBOLS = ("alpha_i: relative volatility of species i referred to the heavy key [-]; z_i: feed mole fraction [-]; "
           "q: feed liquid fraction (feed quality) [-]; phi: Underwood root [-]; "
           "x_{D,i}: distillate mole fraction [-]; R_min: minimum reflux ratio L/D [-]")
ASSUMPTIONS = [
    "Constant relative volatilities alpha = [4, 2, 1] (light non-key, LK, HK)",
    "Constant molar overflow",
    "Adjacent keys, so a single root lies between alpha_HK and alpha_LK and is unique (the left side is monotonic in phi there)",
    "Sharp split of the light non-key into the distillate, with 95 % LK and 5 % HK recovered overhead",
    "q_feed is the molar liquid fraction of the feed",
]
REFERENCE = "Underwood, A.J.V., Chem. Eng. Prog. 44 (1948) 603; Seader & Henley, Separation Process Principles (Class 2 Underwood method)"
# phi is computed independently by brentq (xtol 1e-14). The code's L-BFGS-B on a squared
# residual (tol=1e-10) gives a relative error in R_min of about 1e-4 at most. Ignoring q
# changes R_min by order 1 for q = 0 or 1.3.
TOLERANCE = 1e-3


def residual() -> float:
    import numpy as np
    from scipy.optimize import brentq
    from PharmaPy.Distillation import DistillationColumn

    alpha = np.array([4.0, 2.0, 1.0])
    z = np.array([0.3, 0.4, 0.3])
    frac_lk, frac_hk = 0.95, 0.05
    F = 1.0
    d_i = F * z * np.array([1.0, frac_lk, frac_hk])
    D = d_i.sum()
    b_i = F * z - d_i
    B = b_i.sum()
    x_dist = d_i / D
    x_bot = b_i / B

    worst = 0.0
    for q in (0.0, 0.5, 1.0, 1.3):
        col = DistillationColumn(pres=101325.0, q_feed=q, LK='B', HK='C',
                                 perc_LK=95.0, perc_HK=5.0)
        col.name_species = ['A', 'B', 'C']
        col.num_species = 3
        col.LK_index = 1
        col.HK_index = 2
        col.z_feed = z.copy()
        col.feed_flowrate = F
        col.get_alpha = lambda *args, **kwargs: alpha.copy()

        try:
            r_code = float(np.squeeze(col.calc_min_reflux(
                x_dist.copy(), x_bot.copy(), D, B, z.copy())))
        except Exception:
            return float('inf')

        def g(phi):
            return np.sum(alpha * z / (alpha - phi)) - (1.0 - q)

        phi = brentq(g, alpha[2] + 1e-10, alpha[1] - 1e-10, xtol=1e-14)
        r_phys = np.sum(alpha * x_dist / (alpha - phi)) - 1.0

        worst = max(worst, abs(r_code - r_phys) / max(abs(r_phys), 1e-12))
    return worst

```
</details>


## #74: High: [SolidLiquidSep] DeliquoringStep treats micrometer crystal sizes as meters

Category: units · touched: `PharmaPy/Drying_Model.py`, `PharmaPy/SolidLiquidSep.py` · pre `8f56afce74` → post `880ff01633`


### i74_c1: For a narrow, number-based crystal-size distribution, the entry-pressure correlation is evaluated in SI units and averaged over particle number.

**Statement.** The threshold (entry) capillary pressure of a nearly monodisperse filter cake from DeliquoringStep must equal Wakeman's correlation p_b = 4.6(1-eps)*sigma/(eps*d) evaluated in SI units with d in metres, giving pascals.

$$
p_b = \frac{4.6\,(1-\varepsilon)\,\sigma}{\varepsilon}\,\Big\langle \frac{1}{d} \Big\rangle_N,\qquad \Big\langle \frac{1}{d}\Big\rangle_N = \frac{\ln(d_{max}/d_{min})}{d_{max}-d_{min}}\ \text{(uniform number density)}
$$

**Symbols.** p_b: cake threshold (entry) pressure [Pa]; eps: cake porosity [-]; sigma: liquid surface tension [N/m]; d: crystal size [m] (x_distrib is stored in micrometres, so d = 1e-6*x); d_min, d_max: limits of the uniform number-density CSD [m]; <1/d>_N: number-weighted mean inverse size [1/m].

**Assumptions.**
- Wakeman threshold-pressure correlation for incompressible cakes of near-spherical particles
- Narrow CSD (19.9-20.1 um, uniform number density), so number- vs volume-weighting of 1/d differs by <1e-4 relative
- SolidPhase.x_distrib is in micrometres and distrib is a number density per micrometre (Phases.py convention)
- Porosity fixed to 0.4 and surface tension 0.072 N/m via stubs so the check is independent of thermo data
- The PDE integration is not needed: p_thresh is computed before the solver is constructed, which is stubbed out

**Code under test.** PharmaPy.SolidLiquidSep.DeliquoringStep.solve_unit, which calculates p_thresh by integrating the diameter-dependent pressure against the CSD and dividing by moments[0]. (exercises the change: yes)

**Kind** dimensional; **tolerance** 0.001 (relative).

**Reviewer** (codex:gpt-6-luna): **wrong**, high confidence. The analytic mean inverse diameter is independent of the implementation, but the check is not dimensionally consistent with the code’s normalization. SolidPhase stores x_distrib in µm and distrib in #/µm, while moments[0] is the count obtained using the µm grid. If solve_unit converts only diam_i to metres as suggested, its trapezoidal numerator integrates #/µm over metres, introducing a 1e-6 factor relative to moments[0]. The check expects the full SI pressure and would therefore reject that diameter-only correction. The invariant needs a consistent CSD and moment normalization before it can grade a valid fix.

**Problems noted.**
- The code’s CSD integration denominator uses a count formed on the µm grid; converting only the diameter axis makes the numerator and denominator use inconsistent size units.
- The candidate’s narrow-distribution approximation and trapezoidal discretization are secondary; the normalization mismatch is decisive.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1); post: pass (4.17e-08).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Wakeman, R. J. (1979). Low-pressure dewatering kinetics of incompressible filter cakes, I. Variable total pressure loss or low-capacity systems. Int. J. Mineral Processing 5, 379-393; Wakeman & Tarleton, Solid/Liquid Separation: Principles of Industrial Filtration (2005).

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
ISSUE = 74
KIND = "dimensional"
STATEMENT = ("The threshold (entry) capillary pressure of a nearly monodisperse "
             "filter cake from DeliquoringStep must equal Wakeman's "
             "correlation p_b = 4.6(1-eps)*sigma/(eps*d) evaluated in SI units "
             "with d in metres, giving pascals.")
EQUATION = r"p_b = \frac{4.6\,(1-\varepsilon)\,\sigma}{\varepsilon}\,\Big\langle \frac{1}{d} \Big\rangle_N,\qquad \Big\langle \frac{1}{d}\Big\rangle_N = \frac{\ln(d_{max}/d_{min})}{d_{max}-d_{min}}\ \text{(uniform number density)}"
SYMBOLS = ("p_b: cake threshold (entry) pressure [Pa]; eps: cake porosity [-]; "
           "sigma: liquid surface tension [N/m]; d: crystal size [m] "
           "(x_distrib is stored in micrometres, so d = 1e-6*x); d_min, d_max: "
           "limits of the uniform number-density CSD [m]; <1/d>_N: number-weighted "
           "mean inverse size [1/m].")
ASSUMPTIONS = [
    "Wakeman threshold-pressure correlation for incompressible cakes of near-spherical particles",
    "Narrow CSD (19.9-20.1 um, uniform number density), so number- vs volume-weighting of 1/d differs by <1e-4 relative",
    "SolidPhase.x_distrib is in micrometres and distrib is a number density per micrometre (Phases.py convention)",
    "Porosity fixed to 0.4 and surface tension 0.072 N/m via stubs so the check is independent of thermo data",
    "The PDE integration is not needed: p_thresh is computed before the solver is constructed, which is stubbed out",
]
REFERENCE = ("Wakeman, R. J. (1979). Low-pressure dewatering kinetics of incompressible "
             "filter cakes, I. Variable total pressure loss or low-capacity systems. "
             "Int. J. Mineral Processing 5, 379-393; Wakeman & Tarleton, Solid/Liquid "
             "Separation: Principles of Industrial Filtration (2005).")
# Narrow-CSD weighting ambiguity <1e-4 and trapezoid error ~1e-8; the bug gives a
# factor 1e-6 (residual ~1), so 1e-3 cleanly separates them.
TOLERANCE = 1e-3


def residual() -> float:
    import types
    import numpy as np
    import PharmaPy.SolidLiquidSep as sls
    from PharmaPy.Phases import SolidPhase

    class _Stop(Exception):
        pass

    eps_por = 0.4          # [-]
    sigma = 0.072          # [N/m]
    rho_l = 1000.0         # [kg/m3]
    mu_l = 1e-3            # [Pa s]
    height = 0.01          # [m]
    num_nodes = 5

    x_um = np.linspace(19.9, 20.1, 21)        # [um]
    distrib = np.full_like(x_um, 1e9)         # [#/um]
    solid = SolidPhase("tests/Flowsheet/data/compound_database.json",
                       mass_frac=[1.0, 0.0, 0.0, 0.0, 0.0],
                       x_distrib=x_um, distrib=distrib)
    solid.getPorosity = lambda *a, **k: eps_por
    solid.porosity = eps_por

    liquid = types.SimpleNamespace(
        name_species=["solvent"], num_species=1,
        mass_conc=np.array([10.0]), mass_frac=np.array([1.0]), temp=298.15,
        getDensity=lambda *a, **k: np.full(num_nodes, rho_l),
        getViscosity=lambda *a, **k: np.full(num_nodes, mu_l),
        getSurfTension=lambda *a, **k: np.full(num_nodes, sigma),
        getDensityPure=lambda *a, **k: np.array([[rho_l]]),
        updatePhase=lambda *a, **k: None,
    )
    cake = types.SimpleNamespace(
        alpha=1e10, porosity=eps_por, saturation=np.ones(num_nodes),
        Liquid_1=liquid, Solid_1=solid, z_external=np.linspace(0, 1, 50),
        cake_vol=height * np.pi / 4 * 0.01**2,
    )

    unit = sls.DeliquoringStep(num_nodes)
    unit.CakePhase = cake
    unit.Liquid_1 = liquid
    unit.Solid_1 = solid
    unit._Phases = [liquid, solid]
    unit.cake_height = height
    z = np.linspace(0, 1, num_nodes + 1)
    unit.z_grid = z
    unit.z_centers = (z[1:] + z[:-1]) / 2
    unit.delta_z = np.diff(z)
    unit.name_species = liquid.name_species

    def _fake_problem(*a, **k):
        return types.SimpleNamespace()

    def _fake_cvode(*a, **k):
        raise _Stop()

    orig_p, orig_c = sls.Explicit_Problem, sls.CVode
    sls.Explicit_Problem, sls.CVode = _fake_problem, _fake_cvode
    try:
        try:
            unit.solve_unit(2e4, 1.0, verbose=False)
        except _Stop:
            pass
    finally:
        sls.Explicit_Problem, sls.CVode = orig_p, orig_c

    p_code = float(np.atleast_1d(unit.p_thresh).ravel()[0])

    d_min, d_max = x_um[0] * 1e-6, x_um[-1] * 1e-6   # [m]
    inv_d_mean = np.log(d_max / d_min) / (d_max - d_min)  # [1/m]
    p_expected = 4.6 * (1 - eps_por) * sigma / eps_por * inv_d_mean  # [Pa]

    return abs(p_code - p_expected) / abs(p_expected)

```
</details>


### i74_c2: The irreducible saturation is given by Wakeman’s empirical correlation using a dimensionless capillary number calculated from particle diameter in metres.

**Statement.** The irreducible saturation used by DeliquoringStep for a nearly monodisperse cake must equal Wakeman's correlation s_inf = 0.155(1 + 0.031 N_cap^-0.49), where the capillary number is dimensionless and is computed in SI units with d in metres.

$$
s_\infty = 0.155\left(1 + 0.031\,N_{cap}^{-0.49}\right),\qquad N_{cap} = \frac{\varepsilon^3 d^2 (\rho_l g H + \Delta P)}{(1-\varepsilon)^2 H \sigma}
$$

**Symbols.** s_inf: irreducible (residual) saturation [-]; N_cap: capillary number [-]; eps: cake porosity [-]; d: crystal size [m] (20 um = 2e-5 m); rho_l: liquid density [kg/m3]; g: gravitational acceleration 9.81 [m/s2]; H: cake height [m]; DeltaP: applied gas pressure difference [Pa]; sigma: liquid surface tension [N/m].

**Assumptions.**
- Wakeman irreducible-saturation correlation for incompressible cakes
- Narrow CSD (19.9-20.1 um), so any size-weighted average of s_inf equals its value at d = 20 um to within ~1e-5 relative
- SolidPhase.x_distrib is in micrometres (Phases.py convention)
- Porosity 0.4, surface tension 0.072 N/m, density 1000 kg/m3 and cake height 0.01 m are fixed via stubs/attributes
- N_cap ~ 2e-3, so s_inf ~ 0.256 < 1 and the correlation is not clipped
- Using g = 9.81 rather than 9.8 changes N_cap by <1e-5 relative because rho_l g H << DeltaP

**Code under test.** PharmaPy.SolidLiquidSep.DeliquoringStep.solve_unit calls PharmaPy.SolidLiquidSep.get_sat_inf before constructing the ODE problem; the candidate intercepts solver construction and reads unit.sat_inf. (exercises the change: yes)

**Kind** dimensional; **tolerance** 0.0001 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The expected value is calculated independently from the empirical correlation with diameter converted from 20 µm to metres. The implementation’s get_sat_inf uses the same capillary-number law and volume-weights the size-dependent saturation; for the stated narrow distribution this differs negligibly from the single representative diameter. The chosen conditions keep the result below the clipping limit and make the µm-as-m error large relative to the tolerance.

**Problems noted.**
- Applicability depends on the stated Wakeman correlation being suitable for the modeled incompressible cake.
- The result relies on the narrow CSD; it is not a check of size weighting for broad or multimodal distributions.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.395); post: pass (5.51e-06).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Wakeman, R. J. (1979). Low-pressure dewatering kinetics of incompressible filter cakes, I. Int. J. Mineral Processing 5, 379-393; Wakeman & Tarleton, Solid/Liquid Separation: Principles of Industrial Filtration (2005).

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
ISSUE = 74
KIND = "dimensional"
STATEMENT = ("The irreducible saturation used by DeliquoringStep for a nearly "
             "monodisperse cake must equal Wakeman's correlation "
             "s_inf = 0.155(1 + 0.031 N_cap^-0.49), where the capillary number is "
             "dimensionless and is computed in SI units with d in metres.")
EQUATION = r"s_\infty = 0.155\left(1 + 0.031\,N_{cap}^{-0.49}\right),\qquad N_{cap} = \frac{\varepsilon^3 d^2 (\rho_l g H + \Delta P)}{(1-\varepsilon)^2 H \sigma}"
SYMBOLS = ("s_inf: irreducible (residual) saturation [-]; N_cap: capillary number [-]; "
           "eps: cake porosity [-]; d: crystal size [m] (20 um = 2e-5 m); rho_l: "
           "liquid density [kg/m3]; g: gravitational acceleration 9.81 [m/s2]; "
           "H: cake height [m]; DeltaP: applied gas pressure difference [Pa]; "
           "sigma: liquid surface tension [N/m].")
ASSUMPTIONS = [
    "Wakeman irreducible-saturation correlation for incompressible cakes",
    "Narrow CSD (19.9-20.1 um), so any size-weighted average of s_inf equals its value at d = 20 um to within ~1e-5 relative",
    "SolidPhase.x_distrib is in micrometres (Phases.py convention)",
    "Porosity 0.4, surface tension 0.072 N/m, density 1000 kg/m3 and cake height 0.01 m are fixed via stubs/attributes",
    "N_cap ~ 2e-3, so s_inf ~ 0.256 < 1 and the correlation is not clipped",
    "Using g = 9.81 rather than 9.8 changes N_cap by <1e-5 relative because rho_l g H << DeltaP",
]
REFERENCE = ("Wakeman, R. J. (1979). Low-pressure dewatering kinetics of incompressible "
             "filter cakes, I. Int. J. Mineral Processing 5, 379-393; Wakeman & "
             "Tarleton, Solid/Liquid Separation: Principles of Industrial Filtration (2005).")
# Polydispersity and g-rounding effects are <1e-5 relative. The bug (d in um) makes
# N_cap ~1e12x too large, so s_inf collapses to ~0.155 (residual ~0.4), far above 1e-4.
TOLERANCE = 1e-4


def residual() -> float:
    import types
    import numpy as np
    import PharmaPy.SolidLiquidSep as sls
    from PharmaPy.Phases import SolidPhase

    class _Stop(Exception):
        pass

    eps_por = 0.4          # [-]
    sigma = 0.072          # [N/m]
    rho_l = 1000.0         # [kg/m3]
    mu_l = 1e-3            # [Pa s]
    height = 0.01          # [m]
    deltaP = 2e4           # [Pa]
    num_nodes = 5

    x_um = np.linspace(19.9, 20.1, 21)        # [um]
    distrib = np.full_like(x_um, 1e9)         # [#/um]
    solid = SolidPhase("tests/Flowsheet/data/compound_database.json",
                       mass_frac=[1.0, 0.0, 0.0, 0.0, 0.0],
                       x_distrib=x_um, distrib=distrib)
    solid.getPorosity = lambda *a, **k: eps_por
    solid.porosity = eps_por

    liquid = types.SimpleNamespace(
        name_species=["solvent"], num_species=1,
        mass_conc=np.array([10.0]), mass_frac=np.array([1.0]), temp=298.15,
        getDensity=lambda *a, **k: np.full(num_nodes, rho_l),
        getViscosity=lambda *a, **k: np.full(num_nodes, mu_l),
        getSurfTension=lambda *a, **k: np.full(num_nodes, sigma),
        getDensityPure=lambda *a, **k: np.array([[rho_l]]),
        updatePhase=lambda *a, **k: None,
    )
    cake = types.SimpleNamespace(
        alpha=1e10, porosity=eps_por, saturation=np.ones(num_nodes),
        Liquid_1=liquid, Solid_1=solid, z_external=np.linspace(0, 1, 50),
        cake_vol=height * np.pi / 4 * 0.01**2,
    )

    unit = sls.DeliquoringStep(num_nodes)
    unit.CakePhase = cake
    unit.Liquid_1 = liquid
    unit.Solid_1 = solid
    unit._Phases = [liquid, solid]
    unit.cake_height = height
    z = np.linspace(0, 1, num_nodes + 1)
    unit.z_grid = z
    unit.z_centers = (z[1:] + z[:-1]) / 2
    unit.delta_z = np.diff(z)
    unit.name_species = liquid.name_species

    def _fake_problem(*a, **k):
        return types.SimpleNamespace()

    def _fake_cvode(*a, **k):
        raise _Stop()

    orig_p, orig_c = sls.Explicit_Problem, sls.CVode
    sls.Explicit_Problem, sls.CVode = _fake_problem, _fake_cvode
    try:
        try:
            unit.solve_unit(deltaP, 1.0, verbose=False)
        except _Stop:
            pass
    finally:
        sls.Explicit_Problem, sls.CVode = orig_p, orig_c

    s_code = float(np.atleast_1d(unit.sat_inf).ravel()[0])

    d = 20e-6  # [m]
    g = 9.81   # [m/s2]
    n_cap = eps_por**3 * d**2 * (rho_l * g * height + deltaP) / \
        ((1 - eps_por)**2 * height * sigma)
    s_expected = min(0.155 * (1 + 0.031 * n_cap**(-0.49)), 1.0)

    return abs(s_code - s_expected) / abs(s_expected)

```
</details>


### i74_c3: Drying’s irreducible saturation follows Wakeman’s capillary-number correlation using the pressure drop across the cake after subtracting the filter-medium share.

**Statement.** The irreducible saturation that Drying.solve_unit computes for a nearly monodisperse cake must equal Wakeman's correlation, with a dimensionless capillary number computed in SI units from crystal sizes in metres and the cake pressure drop net of the filter medium.

$$
s_\infty = 0.155\left(1 + 0.031\,N_{cap}^{-0.49}\right),\qquad N_{cap} = \frac{\varepsilon^3 d^2 (\rho_l g H + \Delta P_{cake})}{(1-\varepsilon)^2 H \sigma}
$$

**Symbols.** s_inf: irreducible saturation [-]; N_cap: capillary number [-]; eps: cake porosity [-]; d: crystal size [m] (20 um = 2e-5 m); rho_l: liquid density [kg/m3]; g: 9.81 [m/s2]; H: cake height [m]; DeltaP_cake: gas pressure drop across the cake after the medium share is subtracted (the dryer's deltaP attribute) [Pa]; sigma: liquid surface tension [N/m].

**Assumptions.**
- Wakeman irreducible-saturation correlation for incompressible cakes
- Narrow CSD (19.9-20.1 um), so size-weighting effects are <1e-5 relative
- SolidPhase.x_distrib is in micrometres (Phases.py convention), even though Drying_Model labels it [m]
- Liquid density 1000 kg/m3, surface tension 0.072 N/m, porosity 0.4, cake height 0.01 m are supplied by stubs
- s_inf is computed before the ODE problem is built; the problem constructor is stubbed so no integration runs
- N_cap ~ 2e-3 gives s_inf ~ 0.26 < 1, so the correlation is not clipped

**Code under test.** PharmaPy.Drying_Model.Drying.solve_unit computes the cake-only pressure drop in self.deltaP and calls PharmaPy.SolidLiquidSep.get_sat_inf using the unconverted Solid_1.x_distrib. (exercises the change: yes)

**Kind** dimensional; **tolerance** 0.0001 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The expected saturation is derived independently from the stated correlation and the observed cake-only pressure drop. The drying path passes the crystal-size grid directly to get_sat_inf, so it exercises the reported µm-versus-m defect. The narrow distribution and tolerance make the representative 20 µm calculation a suitable oracle for this case.

**Problems noted.**
- The candidate’s stubbed SolidPhase attributes and solver interception must remain compatible with the current solve_unit setup.
- The single-size oracle is only justified by the stated narrow CSD; broader distributions require an independently justified weighting calculation.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.398); post: pass (5.53e-06).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Wakeman, R. J. (1979). Low-pressure dewatering kinetics of incompressible filter cakes, I. Int. J. Mineral Processing 5, 379-393; Wakeman & Tarleton, Solid/Liquid Separation: Principles of Industrial Filtration (2005).

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
ISSUE = 74
KIND = "dimensional"
STATEMENT = ("The irreducible saturation that Drying.solve_unit computes for a "
             "nearly monodisperse cake must equal Wakeman's correlation, with a "
             "dimensionless capillary number computed in SI units from crystal sizes "
             "in metres and the cake pressure drop net of the filter medium.")
EQUATION = r"s_\infty = 0.155\left(1 + 0.031\,N_{cap}^{-0.49}\right),\qquad N_{cap} = \frac{\varepsilon^3 d^2 (\rho_l g H + \Delta P_{cake})}{(1-\varepsilon)^2 H \sigma}"
SYMBOLS = ("s_inf: irreducible saturation [-]; N_cap: capillary number [-]; eps: cake "
           "porosity [-]; d: crystal size [m] (20 um = 2e-5 m); rho_l: liquid density "
           "[kg/m3]; g: 9.81 [m/s2]; H: cake height [m]; DeltaP_cake: gas pressure drop "
           "across the cake after the medium share is subtracted (the dryer's deltaP "
           "attribute) [Pa]; sigma: liquid surface tension [N/m].")
ASSUMPTIONS = [
    "Wakeman irreducible-saturation correlation for incompressible cakes",
    "Narrow CSD (19.9-20.1 um), so size-weighting effects are <1e-5 relative",
    "SolidPhase.x_distrib is in micrometres (Phases.py convention), even though Drying_Model labels it [m]",
    "Liquid density 1000 kg/m3, surface tension 0.072 N/m, porosity 0.4, cake height 0.01 m are supplied by stubs",
    "s_inf is computed before the ODE problem is built; the problem constructor is stubbed so no integration runs",
    "N_cap ~ 2e-3 gives s_inf ~ 0.26 < 1, so the correlation is not clipped",
]
REFERENCE = ("Wakeman, R. J. (1979). Low-pressure dewatering kinetics of incompressible "
             "filter cakes, I. Int. J. Mineral Processing 5, 379-393; Wakeman & "
             "Tarleton, Solid/Liquid Separation: Principles of Industrial Filtration (2005).")
# Polydispersity and g-rounding effects are <1e-5 relative; the um-as-m bug drives
# s_inf to ~0.155 (residual ~0.4).
TOLERANCE = 1e-4


def residual() -> float:
    import types
    import numpy as np
    import PharmaPy.Drying_Model as dm

    class _Stop(Exception):
        pass

    num_nodes = 3
    eps_por = 0.4          # [-]
    sigma = 0.072          # [N/m]
    rho_l = 1000.0         # [kg/m3]
    rho_s = 1500.0         # [kg/m3]
    height = 0.01          # [m]
    deltaP_in = 2e4        # [Pa]

    x_um = np.linspace(19.9, 20.1, 21)        # [um]
    distrib = np.full_like(x_um, 1e9)         # [#/um]
    mom0 = np.trapz(distrib, x_um) if hasattr(np, "trapz") else \
        np.trapezoid(distrib, x_um)           # [#]

    solid = types.SimpleNamespace(
        x_distrib=x_um, distrib=distrib,
        moments=np.array([mom0, 1.0, 1.0, 1.0]), temp=298.0, kv=1.0,
        getDensity=lambda *a, **k: rho_s,
        getCp=lambda *a, **k: 1000.0,
        getMoments=lambda *a, **k: np.ones(5),
    )
    liquid = types.SimpleNamespace(
        num_species=3, name_species=["water", "nitrogen", "ethanol"],
        mass_frac=np.array([0.5, 0.0, 0.5]),
        getDensity=lambda *a, **k: np.full(num_nodes, rho_l),
        getSurfTension=lambda *a, **k: np.full(num_nodes, sigma),
    )
    vapor = types.SimpleNamespace(mass_frac=np.array([0.0, 1.0, 0.0]),
                                  temp=300.0)
    cake = types.SimpleNamespace(
        Liquid_1=liquid, Solid_1=solid, saturation=np.ones(num_nodes),
        z_external=np.linspace(0, height, num_nodes), alpha=1e10,
        porosity=eps_por,
    )

    dryer = dm.Drying(number_nodes=num_nodes, supercrit_names=["nitrogen"])
    dryer.CakePhase = cake
    dryer.Liquid_1 = liquid
    dryer.Solid_1 = solid
    dryer.Vapor_1 = vapor
    dryer.idx_supercrit = np.array([1])
    dryer.name_species = liquid.name_species
    dryer.names_states_in = ["temp", "mass_frac"]
    dryer.cake_height = height
    z = np.linspace(0, height, num_nodes + 1)
    dryer.z_grid = z
    dryer.z_centers = (z[1:] + z[:-1]) / 2
    dryer.dz = np.diff(z)

    def _fake_problem(*a, **k):
        raise _Stop()

    orig = dm.Explicit_Problem
    dm.Explicit_Problem = _fake_problem
    try:
        try:
            dryer.solve_unit(deltaP_in, runtime=1.0, verbose=False)
        except _Stop:
            pass
    finally:
        dm.Explicit_Problem = orig

    s_code = float(np.atleast_1d(dryer.s_inf).ravel()[0])
    dP_cake = float(dryer.deltaP)  # cake share of pressure drop [Pa]

    d = 20e-6  # [m]
    g = 9.81   # [m/s2]
    n_cap = eps_por**3 * d**2 * (rho_l * g * height + dP_cake) / \
        ((1 - eps_por)**2 * height * sigma)
    s_expected = min(0.155 * (1 + 0.031 * n_cap**(-0.49)), 1.0)

    return abs(s_code - s_expected) / abs(s_expected)

```
</details>


## #80: Medium: [DynamicExtraction] Energy balance assigns inlet temperatures by feed/solvent names, not phase roles

Category: shape_indexing · touched: `PharmaPy/DynamicExtraction.py` · pre `bdbac472b2` → post `9068154016`


### i80_c1: For an adiabatic stage with equal inlet and outlet compositions, constant phase flows, and both outlets at the same temperature, the zero-accumulation temperature satisfies the enthalpy-flow balance using each inlet’s own temperature. This holds whichever physical stream is assigned the light phase.

**Statement.** For one adiabatic counter-current stage with the same composition in every stream, the stage at the adiabatic mixing temperature of the two inlets has zero internal-energy accumulation, whichever stream (feed or solvent) is the light phase.

$$
\frac{dU}{dt} = F_L\left[h(z,T_L^{in}) - h(z,T^*)\right] + F_H\left[h(z,T_H^{in}) - h(z,T^*)\right] = 0,\quad h(z,T)=\sum_i z_i\int_{T_{ref}}^{T} c_{p,i}(\tau)\,d\tau
$$

**Symbols.** U: stage internal energy [J]; F_L, F_H: light/heavy molar flows, the same entering and leaving [mol/s]; T_L^in, T_H^in: temperatures of the stream that enters as the light/heavy phase [K]; T*: adiabatic mixing temperature, which solves the equation [K]; z: common mole-fraction vector [-]; c_{p,i}: pure liquid molar heat capacity polynomial [J/mol/K]; T_ref = 298.15 K; h: molar liquid enthalpy [J/mol]

**Assumptions.**
- Adiabatic stage with no heat of mixing (ideal liquid enthalpy: mole-fraction-weighted pure-component sensible enthalpy)
- Constant phase flows through the stage (the model's constant-flow approximation)
- Each inlet enters at its own stream temperature; the stage outlets leave at the stage temperature
- Every stream has the same composition, so only temperatures differ
- U ~ H for liquids (pressure-volume work neglected)

**Code under test.** DynamicExtractor.get_augmented_arrays and DynamicExtractor.energy_balances (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The zero-rate condition follows from the stage enthalpy-flow balance. The root temperature is computed independently from the supplied heat-capacity table, while the residual comes from the extraction energy-balance code. The two role assignments include the issue-triggering case where solvent is light and feed is heavy; the hardcoded feed/solvent temperature placement then mismatches the role-based inlet compositions and produces a nonzero residual.

**Problems noted.**
- The check assumes the compound database heat-capacity rows and their order match the five-component composition used to construct the LiquidPhase; that appears to be the intended test database contract.
- The result applies to this deliberately equal-composition, constant-flow stage state, not arbitrary extraction stages.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.533); post: pass (1.32e-15).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Seader, Henley & Roper, Separation Process Principles (stage energy balance, MESH equations)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
import json
import numpy as np

ISSUE = 80
KIND = "balance_closure"
STATEMENT = ("For one adiabatic counter-current stage with the same composition in every stream, "
             "the stage at the adiabatic mixing temperature of the two inlets has zero internal-energy "
             "accumulation, whichever stream (feed or solvent) is the light phase.")
EQUATION = r"\frac{dU}{dt} = F_L\left[h(z,T_L^{in}) - h(z,T^*)\right] + F_H\left[h(z,T_H^{in}) - h(z,T^*)\right] = 0,\quad h(z,T)=\sum_i z_i\int_{T_{ref}}^{T} c_{p,i}(\tau)\,d\tau"
SYMBOLS = ("U: stage internal energy [J]; F_L, F_H: light/heavy molar flows, the same entering and leaving [mol/s]; "
           "T_L^in, T_H^in: temperatures of the stream that enters as the light/heavy phase [K]; "
           "T*: adiabatic mixing temperature, which solves the equation [K]; z: common mole-fraction vector [-]; "
           "c_{p,i}: pure liquid molar heat capacity polynomial [J/mol/K]; T_ref = 298.15 K; h: molar liquid enthalpy [J/mol]")
ASSUMPTIONS = [
    "Adiabatic stage with no heat of mixing (ideal liquid enthalpy: mole-fraction-weighted pure-component sensible enthalpy)",
    "Constant phase flows through the stage (the model's constant-flow approximation)",
    "Each inlet enters at its own stream temperature; the stage outlets leave at the stage temperature",
    "Every stream has the same composition, so only temperatures differ",
    "U ~ H for liquids (pressure-volume work neglected)",
]
REFERENCE = "Seader, Henley & Roper, Separation Process Principles (stage energy balance, MESH equations)"
# Algebraic check apart from brentq on T* (xtol 1e-12 K); 1e-6 is far above the round-off
# and far below the O(0.1) error from swapping the inlet temperatures.
TOLERANCE = 1e-6

_PATH = "tests/Flowsheet/data/compound_database.json"


def _cp_table():
    with open(_PATH) as f:
        data = json.load(f)
    names = list(data.keys())
    rows = [np.asarray(data[n]["cp_liq"], dtype=float) for n in names]
    width = max(len(r) for r in rows)
    cp = np.zeros((len(rows), width))
    for i, r in enumerate(rows):
        cp[i, :len(r)] = r
    return cp


def _h(cp, z, T, tref=298.15):
    k = np.arange(cp.shape[1])
    h_i = (cp / (k + 1)) @ (T ** (k + 1) - tref ** (k + 1))  # [J/mol] per species
    return float(np.dot(z, h_i))


def residual() -> float:
    from scipy.optimize import brentq
    from PharmaPy.DynamicExtraction import DynamicExtractor
    from PharmaPy.Phases import LiquidPhase

    cp = _cp_table()
    z = np.array([0.20, 0.30, 0.10, 0.10, 0.30])
    flows = {"feed": 5.0, "solvent": 3.0}      # [mol/s]
    temps = {"feed": 350.0, "solvent": 290.0}  # [K]

    def mix_res(T):
        return sum(flows[k] * (_h(cp, z, temps[k]) - _h(cp, z, T)) for k in flows)

    t_star = brentq(mix_res, 290.0, 350.0, xtol=1e-12)
    scale = sum(flows[k] * abs(_h(cp, z, temps[k]) - _h(cp, z, t_star)) for k in flows)

    worst = 0.0
    for light, heavy in (("solvent", "feed"), ("feed", "solvent")):
        ex = DynamicExtractor(num_stages=1,
                              k_fun=lambda xl, xh, T: np.ones(np.shape(xl)),
                              eff=1.0)
        ex.Phases = LiquidPhase(_PATH, temp=298.15, moles=10.0,
                                mole_frac=z.copy(), verbose=False)
        ex.target_states = {"x_light": "x_i", "x_heavy": "y_i",
                            "light_phase": light, "heavy_phase": heavy}
        inputs = {k: {"Inlet": {"mole_flow": flows[k], "temp": temps[k],
                                "mole_frac": z.copy()}} for k in flows}
        x_i = z[np.newaxis, :].copy()
        y_i = z[np.newaxis, :].copy()
        temp = np.array([t_star])
        di_states = {"x_i": x_i, "y_i": y_i, "u_int": np.zeros(1), "temp": temp}
        augm = ex.get_augmented_arrays(di_states, inputs)
        duint, _ = ex.energy_balances(0.0, x_i=x_i, y_i=y_i,
                                      holdup_light=np.array([4.0]),
                                      holdup_heavy=np.array([6.0]),
                                      u_int=np.zeros(1), temp=temp,
                                      di_sdot=None, augm_arrays=augm)
        worst = max(worst, abs(float(np.ravel(duint)[0])) / max(scale, 1e-12))
    return worst

```
</details>


### i80_c2: Relabeling the same two physical inlet streams while updating the light/heavy role assignments must leave the stage energy residuals and algebraic temperature residuals unchanged. Feed/solvent names do not enter the physical balance.

**Statement.** The stage energy balance depends only on which physical stream enters as the light phase and which as the heavy phase, so swapping the 'feed'/'solvent' labels together with the light/heavy role assignment must leave every stage energy residual unchanged.

$$
\left.\frac{dU_j}{dt}\right|_{light=S,\;heavy=F} = \left.\frac{dU_j}{dt}\right|_{light=S',\;heavy=F'},\quad S'\equiv S,\;F'\equiv F\ \text{(labels swapped)}
$$

**Symbols.** U_j: internal energy of stage j [J]; S, F: the physical inlet streams (molar flow [mol/s], temperature [K], mole fractions [-]) entering as light and heavy phases; primes: the same streams under swapped dictionary labels 'feed'/'solvent'

**Assumptions.**
- The stream labels 'feed'/'solvent' have no physical meaning beyond the light/heavy role assigned to each
- Each inlet stream carries its own temperature with its own composition and flow
- Same stage states (compositions, temperatures, holdups) in both configurations

**Code under test.** DynamicExtractor.get_augmented_arrays and DynamicExtractor.energy_balances (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. This is a valid metamorphic check: the physical inputs and role assignments are preserved while only labels change. The residuals are recomputed through the implementation, but the required invariance is independent of those calculations. The hardcoded feed/solvent temperature ordering makes the paired evaluations differ when the physical streams have different temperatures, so the check can expose the reported defect.

**Problems noted.**
- The comparison relies on pairing the same stage states and physical streams across both runs; the candidate does so.
- The check tests label invariance for its selected unequal-temperature streams and states, not all possible operating conditions.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1.16); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). none confident

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
import numpy as np

ISSUE = 80
KIND = "metamorphic"
STATEMENT = ("The stage energy balance depends only on which physical stream enters as the light phase and "
             "which as the heavy phase, so swapping the 'feed'/'solvent' labels together with the "
             "light/heavy role assignment must leave every stage energy residual unchanged.")
EQUATION = r"\left.\frac{dU_j}{dt}\right|_{light=S,\;heavy=F} = \left.\frac{dU_j}{dt}\right|_{light=S',\;heavy=F'},\quad S'\equiv S,\;F'\equiv F\ \text{(labels swapped)}"
SYMBOLS = ("U_j: internal energy of stage j [J]; S, F: the physical inlet streams (molar flow [mol/s], "
           "temperature [K], mole fractions [-]) entering as light and heavy phases; primes: the same streams "
           "under swapped dictionary labels 'feed'/'solvent'")
ASSUMPTIONS = [
    "The stream labels 'feed'/'solvent' have no physical meaning beyond the light/heavy role assigned to each",
    "Each inlet stream carries its own temperature with its own composition and flow",
    "Same stage states (compositions, temperatures, holdups) in both configurations",
]
REFERENCE = "none confident"
# Both evaluations are the same floating-point operations on the same numbers when the
# code is correct, so any difference is round-off (~1e-15); 1e-9 leaves wide margin.
TOLERANCE = 1e-9

_PATH = "tests/Flowsheet/data/compound_database.json"


def residual() -> float:
    from PharmaPy.DynamicExtraction import DynamicExtractor
    from PharmaPy.Phases import LiquidPhase

    n = 2
    light_stream = {"mole_flow": 3.0, "temp": 290.0,
                    "mole_frac": np.array([0.05, 0.00, 0.15, 0.00, 0.80])}
    heavy_stream = {"mole_flow": 5.0, "temp": 350.0,
                    "mole_frac": np.array([0.35, 0.30, 0.15, 0.10, 0.10])}
    x_i = np.array([[0.10, 0.05, 0.15, 0.05, 0.65],
                    [0.08, 0.03, 0.15, 0.02, 0.72]])
    y_i = np.array([[0.30, 0.25, 0.15, 0.10, 0.20],
                    [0.33, 0.28, 0.15, 0.10, 0.14]])
    temp = np.array([305.0, 330.0])
    hl = np.array([4.0, 4.0])
    hh = np.array([6.0, 6.0])
    u = np.zeros(n)

    def run(light_label, heavy_label):
        ex = DynamicExtractor(num_stages=n,
                              k_fun=lambda xl, xh, T: np.ones(np.shape(xl)),
                              eff=1.0)
        ex.Phases = LiquidPhase(_PATH, temp=298.15, moles=10.0,
                                mole_frac=np.array([0.2, 0.2, 0.2, 0.2, 0.2]),
                                verbose=False)
        ex.target_states = {"x_light": "x_i", "x_heavy": "y_i",
                            "light_phase": light_label, "heavy_phase": heavy_label}
        inputs = {light_label: {"Inlet": {k: (np.copy(v) if isinstance(v, np.ndarray) else v)
                                          for k, v in light_stream.items()}},
                  heavy_label: {"Inlet": {k: (np.copy(v) if isinstance(v, np.ndarray) else v)
                                          for k, v in heavy_stream.items()}}}
        di_states = {"x_i": x_i.copy(), "y_i": y_i.copy(), "u_int": u.copy(),
                     "temp": temp.copy()}
        augm = ex.get_augmented_arrays(di_states, inputs)
        duint, teq = ex.energy_balances(0.0, x_i=x_i.copy(), y_i=y_i.copy(),
                                        holdup_light=hl, holdup_heavy=hh,
                                        u_int=u.copy(), temp=temp.copy(),
                                        di_sdot=None, augm_arrays=augm)
        return np.ravel(duint).astype(float), np.ravel(teq).astype(float)

    d_a, t_a = run("solvent", "feed")   # feed is the heavy phase (the issue's case)
    d_b, t_b = run("feed", "solvent")   # same physical streams, labels swapped

    scale_d = max(np.max(np.abs(d_a)), np.max(np.abs(d_b)), 1.0)
    scale_t = max(np.max(np.abs(t_a)), np.max(np.abs(t_b)), 1.0)
    return float(max(np.max(np.abs(d_a - d_b)) / scale_d,
                     np.max(np.abs(t_a - t_b)) / scale_t))

```
</details>


### i80_c3: Summing the stage enthalpy-flow balances across the cascade cancels interstage flows. The total energy accumulation is the inlet enthalpy flow at each physical inlet temperature minus the outlet enthalpy flows at their respective end-stage temperatures.

**Statement.** Summed over all stages of the counter-current cascade, the internal-energy accumulation equals the enthalpy carried in by the light and heavy inlets at their own temperatures minus the enthalpy carried out by the light outlet (last stage) and heavy outlet (first stage).

$$
\sum_{j=1}^{N}\frac{dU_j}{dt} = F_L\,h(x^{in},T_L^{in}) + F_H\,h(y^{in},T_H^{in}) - F_L\,h(x_N,T_N) - F_H\,h(y_1,T_1),\quad h(z,T)=\sum_i z_i\int_{T_{ref}}^{T} c_{p,i}\,d\tau
$$

**Symbols.** U_j: internal energy of stage j [J]; N: number of stages [-]; F_L, F_H: constant light/heavy molar flows [mol/s]; x^in, T_L^in: composition [-] and temperature [K] of the stream entering as the light phase (stage 1); y^in, T_H^in: composition [-] and temperature [K] of the stream entering as the heavy phase (stage N); x_N, T_N: light outlet composition and temperature of stage N; y_1, T_1: heavy outlet composition and temperature of stage 1; c_{p,i}: pure liquid molar heat-capacity polynomial [J/mol/K]; T_ref = 298.15 K

**Assumptions.**
- Adiabatic cascade; ideal liquid enthalpy (no heat of mixing)
- Constant light and heavy phase flows through every stage (the model's constant-flow approximation)
- Light phase enters at stage 1 and leaves at stage N; heavy phase enters at stage N and leaves at stage 1
- Each inlet enters at its own stream temperature; the outlets leave at their stage temperature
- U ~ H for liquids (pressure-volume work neglected)

**Code under test.** DynamicExtractor.get_augmented_arrays and DynamicExtractor.energy_balances (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The expected total is independently calculated from the database heat-capacity coefficients and the physical inlet/outlet compositions and temperatures. Summing the code's per-stage rates should telescope the interstage terms. In the solvent-light/feed-heavy case, the expected inlet terms use each stream's own temperature, so the implementation's hardcoded temperature order causes a detectable discrepancy.

**Problems noted.**
- The check assumes the compound database heat-capacity rows are ordered consistently with the five-component compositions and the LiquidPhase species order.
- The stated closure depends on the model's fixed-flow approximation; variable interstage flows would require a different total balance.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.386); post: pass (6.34e-17).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Seader, Henley & Roper, Separation Process Principles (stage energy balance, MESH equations)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
import json
import numpy as np

ISSUE = 80
KIND = "balance_closure"
STATEMENT = ("Summed over all stages of the counter-current cascade, the internal-energy accumulation "
             "equals the enthalpy carried in by the light and heavy inlets at their own temperatures minus "
             "the enthalpy carried out by the light outlet (last stage) and heavy outlet (first stage).")
EQUATION = r"\sum_{j=1}^{N}\frac{dU_j}{dt} = F_L\,h(x^{in},T_L^{in}) + F_H\,h(y^{in},T_H^{in}) - F_L\,h(x_N,T_N) - F_H\,h(y_1,T_1),\quad h(z,T)=\sum_i z_i\int_{T_{ref}}^{T} c_{p,i}\,d\tau"
SYMBOLS = ("U_j: internal energy of stage j [J]; N: number of stages [-]; F_L, F_H: constant light/heavy molar flows [mol/s]; "
           "x^in, T_L^in: composition [-] and temperature [K] of the stream entering as the light phase (stage 1); "
           "y^in, T_H^in: composition [-] and temperature [K] of the stream entering as the heavy phase (stage N); "
           "x_N, T_N: light outlet composition and temperature of stage N; y_1, T_1: heavy outlet composition and temperature of stage 1; "
           "c_{p,i}: pure liquid molar heat-capacity polynomial [J/mol/K]; T_ref = 298.15 K")
ASSUMPTIONS = [
    "Adiabatic cascade; ideal liquid enthalpy (no heat of mixing)",
    "Constant light and heavy phase flows through every stage (the model's constant-flow approximation)",
    "Light phase enters at stage 1 and leaves at stage N; heavy phase enters at stage N and leaves at stage 1",
    "Each inlet enters at its own stream temperature; the outlets leave at their stage temperature",
    "U ~ H for liquids (pressure-volume work neglected)",
]
REFERENCE = "Seader, Henley & Roper, Separation Process Principles (stage energy balance, MESH equations)"
# Purely algebraic: interstage terms telescope exactly, so the residual is round-off
# (~1e-14 relative); 1e-8 separates this from the O(0.1) temperature-swap error.
TOLERANCE = 1e-8

_PATH = "tests/Flowsheet/data/compound_database.json"


def _cp_table():
    with open(_PATH) as f:
        data = json.load(f)
    names = list(data.keys())
    rows = [np.asarray(data[n]["cp_liq"], dtype=float) for n in names]
    width = max(len(r) for r in rows)
    cp = np.zeros((len(rows), width))
    for i, r in enumerate(rows):
        cp[i, :len(r)] = r
    return cp


def _h(cp, z, T, tref=298.15):
    k = np.arange(cp.shape[1])
    h_i = (cp / (k + 1)) @ (T ** (k + 1) - tref ** (k + 1))  # [J/mol] per species
    return float(np.dot(z, h_i))


def residual() -> float:
    from PharmaPy.DynamicExtraction import DynamicExtractor
    from PharmaPy.Phases import LiquidPhase

    cp = _cp_table()
    n = 3
    streams = {
        "feed": {"mole_flow": 5.0, "temp": 350.0,
                 "mole_frac": np.array([0.35, 0.30, 0.15, 0.10, 0.10])},
        "solvent": {"mole_flow": 3.0, "temp": 290.0,
                    "mole_frac": np.array([0.05, 0.00, 0.15, 0.00, 0.80])},
    }
    x_i = np.array([[0.10, 0.05, 0.15, 0.05, 0.65],
                    [0.15, 0.10, 0.15, 0.05, 0.55],
                    [0.20, 0.15, 0.15, 0.10, 0.40]])
    y_i = np.array([[0.30, 0.25, 0.15, 0.10, 0.20],
                    [0.25, 0.20, 0.20, 0.10, 0.25],
                    [0.20, 0.30, 0.10, 0.15, 0.25]])
    temp = np.array([300.0, 315.0, 335.0])
    u = np.zeros(n)

    worst = 0.0
    for light, heavy in (("solvent", "feed"), ("feed", "solvent")):
        ex = DynamicExtractor(num_stages=n,
                              k_fun=lambda xl, xh, T: np.ones(np.shape(xl)),
                              eff=1.0)
        ex.Phases = LiquidPhase(_PATH, temp=298.15, moles=10.0,
                                mole_frac=np.array([0.2, 0.2, 0.2, 0.2, 0.2]),
                                verbose=False)
        ex.target_states = {"x_light": "x_i", "x_heavy": "y_i",
                            "light_phase": light, "heavy_phase": heavy}
        inputs = {k: {"Inlet": {"mole_flow": v["mole_flow"], "temp": v["temp"],
                                "mole_frac": v["mole_frac"].copy()}}
                  for k, v in streams.items()}
        di_states = {"x_i": x_i.copy(), "y_i": y_i.copy(), "u_int": u.copy(),
                     "temp": temp.copy()}
        augm = ex.get_augmented_arrays(di_states, inputs)
        duint, _ = ex.energy_balances(0.0, x_i=x_i.copy(), y_i=y_i.copy(),
                                      holdup_light=np.full(n, 4.0),
                                      holdup_heavy=np.full(n, 6.0),
                                      u_int=u.copy(), temp=temp.copy(),
                                      di_sdot=None, augm_arrays=augm)
        total = float(np.sum(np.ravel(duint)))

        fl = streams[light]["mole_flow"]
        fh = streams[heavy]["mole_flow"]
        terms = [fl * _h(cp, streams[light]["mole_frac"], streams[light]["temp"]),
                 fh * _h(cp, streams[heavy]["mole_frac"], streams[heavy]["temp"]),
                 -fl * _h(cp, x_i[-1], temp[-1]),
                 -fh * _h(cp, y_i[0], temp[0])]
        expected = sum(terms)
        scale = max(sum(abs(t) for t in terms), 1e-12)
        worst = max(worst, abs(total - expected) / scale)
    return worst

```
</details>


## #81: High: [Drying] Gas balance and Darcy velocity produce order-of-magnitude drying transient errors

Category: conservation · touched: `PharmaPy/Drying_Model.py` · pre `58bbe0ff56` → post `18442e9c16`


### i81_c1: For fixed porosity and gas density, the rate of change of species-i gas mass per bed volume equals its evaporation rate: ερ_g[(1−S)dy_i/dt−y_i dS/dt] = N_i. The liquid-side expression also equals N_i when written with a leading minus sign.

**Statement.** With gas convection switched off, the interphase evaporation source must conserve every species: the rate of change of species-i mass held in the gas pores equals the evaporation rate N_i, and equals the rate of loss of species-i mass from the pore liquid.

$$
\varepsilon\rho_g\left[(1-S)\frac{dy_i}{dt}-y_i\frac{dS}{dt}\right]=N_i=-\varepsilon\rho_l\left[S\frac{dx_i}{dt}+x_i\frac{dS}{dt}\right]
$$

**Symbols.** \varepsilon: cake porosity [-]; S: liquid saturation [-]; \rho_g: gas density [kg/m^3]; \rho_l: liquid density [kg/m^3]; y_i: gas mass fraction of species i [-]; x_i: liquid mass fraction of volatile i [-]; N_i: evaporation mass rate of species i per unit bed volume [kg/m^3/s] (zero for non-condensing species); t: time [s]

**Assumptions.**
- Gas superficial velocity set to zero, so convection does not contribute
- Gas volume fraction is eps*(1-S) and liquid volume fraction is eps*S (rigid cake, constant porosity)
- rho_g and rho_l are held fixed in the accumulation terms, as in the model's mass-fraction formulation
- Evaporation is the only interphase exchange; non-condensing gas species have N_i = 0

**Code under test.** PharmaPy/Drying_Model.py: Drying.material_balance (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **wrong**, high confidence. The liquid-side closure follows from the implemented saturation and liquid-composition derivatives. The gas-side equation is physically the gas-phase mass accumulation law, but the test applies it to code that computes transfer_gas with an extra division by (1−S). With convection set to zero, the code therefore gives ερ_g[(1−S)dy_i/dt−y_i dS/dt] = N_i/(1−S), not N_i. This candidate would reject the current defect rather than provide an invariant that the current implementation satisfies; as a physics oracle it is valid, but its stated “pure algebra” expectation is inconsistent with the code under test.

**Problems noted.**
- The expected gas-side closure does not hold for the current material_balance implementation because transfer_gas is divided by (1−S) twice in total.
- The candidate comment claims a residual near round-off, but at S=0.9 the implemented source produces an O(1) closure error.
- The model's dry_rate is mass-based here, as the candidate assumes.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (9); post: pass (2.17e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena (species continuity equation in a porous medium)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
ISSUE = 81
KIND = "balance_closure"
STATEMENT = ("With gas convection switched off, the interphase evaporation source must conserve every species: the "
             "rate of change of species-i mass held in the gas pores equals the evaporation rate N_i, and equals "
             "the rate of loss of species-i mass from the pore liquid.")
EQUATION = (r"\varepsilon\rho_g\left[(1-S)\frac{dy_i}{dt}-y_i\frac{dS}{dt}\right]=N_i"
            r"=-\varepsilon\rho_l\left[S\frac{dx_i}{dt}+x_i\frac{dS}{dt}\right]")
SYMBOLS = ("\\varepsilon: cake porosity [-]; S: liquid saturation [-]; \\rho_g: gas density [kg/m^3]; "
           "\\rho_l: liquid density [kg/m^3]; y_i: gas mass fraction of species i [-]; x_i: liquid mass fraction "
           "of volatile i [-]; N_i: evaporation mass rate of species i per unit bed volume [kg/m^3/s] "
           "(zero for non-condensing species); t: time [s]")
ASSUMPTIONS = [
    "Gas superficial velocity set to zero, so convection does not contribute",
    "Gas volume fraction is eps*(1-S) and liquid volume fraction is eps*S (rigid cake, constant porosity)",
    "rho_g and rho_l are held fixed in the accumulation terms, as in the model's mass-fraction formulation",
    "Evaporation is the only interphase exchange; non-condensing gas species have N_i = 0",
]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena (species continuity equation in a porous medium)"
# Pure algebra on one RHS evaluation: round-off is ~1e-15 relative. The bug gives an error of S/(1-S) (9 at S=0.9).
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.Drying_Model import Drying

    dryer = Drying(number_nodes=2, supercrit_names=["nitrogen"])
    dryer.idx_volatiles = [0, 2]
    dryer.idx_supercrit = np.array([1])
    dryer.num_volatiles = 2
    dryer.porosity = 0.4
    dryer.rho_liq = np.array([800.0, 900.0])
    dryer.dz = np.array([0.005, 0.005])

    satur = np.array([0.9, 0.6])
    temp_gas = np.array([320.0, 315.0])
    temp_sol = np.array([300.0, 301.0])
    y_gas = np.array([[0.02, 0.95, 0.03],
                      [0.05, 0.90, 0.05]])
    x_liq = np.array([[0.7, 0.3],
                      [0.4, 0.6]])
    u_gas = np.zeros(2)
    dens_gas = np.array([1.1, 1.3])
    dry_rate = np.array([[0.002, 0.0, 0.004],
                         [0.003, 0.0, 0.001]])  # kg/m^3/s, mass basis
    inputs = {"mass_frac": np.array([0.0, 1.0, 0.0]), "temp": 330.0}

    out = dryer.material_balance(0.0, satur.copy(), temp_gas.copy(), temp_sol.copy(),
                                 y_gas.copy(), x_liq.copy(), u_gas.copy(),
                                 dens_gas.copy(), dry_rate.copy(), inputs)
    dsat, dyg, dxl = [np.asarray(a, dtype=float) for a in out]
    dyg = dyg.reshape(2, 3)
    dxl = dxl.reshape(2, 2)

    eps_ = dryer.porosity
    scale = np.max(np.abs(dry_rate))
    res = 0.0
    for k in range(2):
        S = satur[k]
        # gas-side accumulation per species
        for i in range(3):
            dG = eps_ * dens_gas[k] * ((1 - S) * dyg[k, i] - y_gas[k, i] * dsat[k])
            res = max(res, abs(dG - dry_rate[k, i]) / scale)
        # liquid-side accumulation per volatile
        for j, i in enumerate(dryer.idx_volatiles):
            dL = eps_ * dryer.rho_liq[k] * (S * dxl[k, j] + x_liq[k, j] * dsat[k])
            res = max(res, abs(dL + dry_rate[k, i]) / scale)
    return float(res)

```
</details>


### i81_c2: For Darcy gas flow through the cake, the superficial velocity is the pressure gradient times intrinsic permeability and gas relative permeability, divided by gas viscosity. The relative permeability specified by the model's effective-saturation law vanishes at full liquid saturation and equals one at or below irreducible saturation.

**Statement.** Two-phase Darcy gas velocity depends only on the local saturation. It must be zero when the pores are fully liquid-saturated (S=1). At or below the irreducible saturation it must equal the single-phase Darcy velocity k*dP/dz/mu.

$$
u_g=\frac{k\,k_{rg}(S_e)}{\mu_g}\frac{\Delta P}{L},\quad k=\frac{1}{\alpha\rho_s(1-\varepsilon)},\quad k_{rg}(S_e{=}1)=0,\quad k_{rg}(S_e{\le}0)=1,\quad S_e=\frac{S-S_\infty}{1-S_\infty}
$$

**Symbols.** u_g: gas superficial velocity [m/s]; k: cake permeability [m^2]; k_rg: gas relative permeability [-]; \mu_g: gas viscosity [Pa s]; \Delta P/L: gas pressure gradient across the cake [Pa/m]; \alpha: specific cake resistance [m/kg]; \rho_s: solid density [kg/m^3]; \varepsilon: porosity [-]; S: local liquid saturation [-]; S_\infty: irreducible saturation [-]; S_e: effective saturation [-]

**Assumptions.**
- Darcy flow of gas through a rigid cake with permeability defined from the specific cake resistance
- Gas relative permeability is a function of local effective saturation only (Brooks-Corey type), equal to 0 at S_e=1 and 1 at S_e<=0
- Uniform imposed pressure gradient and viscosity (stub viscosity used to isolate the velocity law)

**Code under test.** PharmaPy/Drying_Model.py: Drying.unit_model (exercises the change: yes)

**Kind** bounds; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The test calls unit_model, which computes k_ra from the local effective saturation and passes the resulting velocity to the balance methods. Its expected values follow independently from the stated Darcy law and the coded relative-permeability endpoint values. The full-saturation, below-irreducible, and mixed-node cases exercise both endpoints and local dependence, so the implementation's current mean-saturation formula violates the invariant.

**Problems noted.**
- This verifies the specified endpoint behavior and local saturation dependence; it does not independently verify the full interior shape of the relative-permeability curve.
- The mixed-node case assumes a uniform imposed pressure gradient and stubbed constant viscosity, matching the test setup.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (19); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Brooks & Corey (1964), Hydraulic properties of porous media, Colorado State Univ. Hydrology Paper 3; Wakeman & Tarleton, Solid/Liquid Separation

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
ISSUE = 81
KIND = "bounds"
STATEMENT = ("Two-phase Darcy gas velocity depends only on the local saturation. It must be zero when the pores are "
             "fully liquid-saturated (S=1). At or below the irreducible saturation it must equal the single-phase "
             "Darcy velocity k*dP/dz/mu.")
EQUATION = (r"u_g=\frac{k\,k_{rg}(S_e)}{\mu_g}\frac{\Delta P}{L},\quad k=\frac{1}{\alpha\rho_s(1-\varepsilon)},"
            r"\quad k_{rg}(S_e{=}1)=0,\quad k_{rg}(S_e{\le}0)=1,\quad S_e=\frac{S-S_\infty}{1-S_\infty}")
SYMBOLS = ("u_g: gas superficial velocity [m/s]; k: cake permeability [m^2]; k_rg: gas relative permeability [-]; "
           "\\mu_g: gas viscosity [Pa s]; \\Delta P/L: gas pressure gradient across the cake [Pa/m]; "
           "\\alpha: specific cake resistance [m/kg]; \\rho_s: solid density [kg/m^3]; \\varepsilon: porosity [-]; "
           "S: local liquid saturation [-]; S_\\infty: irreducible saturation [-]; S_e: effective saturation [-]")
ASSUMPTIONS = [
    "Darcy flow of gas through a rigid cake with permeability defined from the specific cake resistance",
    "Gas relative permeability is a function of local effective saturation only (Brooks-Corey type), equal to 0 "
    "at S_e=1 and 1 at S_e<=0",
    "Uniform imposed pressure gradient and viscosity (stub viscosity used to isolate the velocity law)",
]
REFERENCE = "Brooks & Corey (1964), Hydraulic properties of porous media, Colorado State Univ. Hydrology Paper 3; Wakeman & Tarleton, Solid/Liquid Separation"
# Algebraic evaluation; round-off ~1e-15. The bug gives an error of 1 at S=1 and 1/S - 1 below S_inf.
TOLERANCE = 1e-8


def residual() -> float:
    from types import SimpleNamespace
    import numpy as np
    from PharmaPy.Drying_Model import Drying

    n = 3
    alpha, rho_sol, phi, dPdz, mu = 1e10, 1500.0, 0.4, 1e6, 1.8e-5
    k_perm = 1.0 / (alpha * rho_sol * (1 - phi))
    u0 = k_perm * dPdz / mu

    def make():
        d = Drying(number_nodes=n, supercrit_names=["nitrogen"])
        d.num_volatiles = 2
        d.idx_volatiles = [0, 2]
        d.idx_supercrit = np.array([1])
        d.porosity = phi
        d.rho_sol = rho_sol
        d.k_perm = k_perm
        d.s_inf = 0.2
        d.dPg_dz = dPdz
        d.dz = np.full(n, 0.01 / n)
        d.pres_gas = np.full(n, 101325.0)
        d.a_V = 1.0
        d.cp_sol = 1000.0
        d.cake_height = 0.01
        d.CakePhase = SimpleNamespace(alpha=alpha)
        d.Liquid_1 = SimpleNamespace(num_species=3, mw=np.array([18.0, 28.0, 46.0]),
                                     rho_liq=np.array([1000.0, 800.0, 790.0]))

        def visc(temp=None, mass_frac=None, **kw):
            return np.full(np.shape(np.atleast_1d(temp)), mu)

        d.Vapor_1 = SimpleNamespace(mw=np.array([18.0, 28.0, 46.0]), getViscosity=visc)
        d.get_inputs = lambda time: {"Inlet": {"mass_frac": np.array([0.0, 1.0, 0.0]),
                                               "temp": 330.0}}
        d.get_drying_rate = lambda *a, **k: np.zeros((n, 3))
        cap = {}

        def mb(*args, **kw):
            u = kw["u_gas"] if "u_gas" in kw else args[6]
            cap["u"] = np.array(u, dtype=float) * np.ones(n)
            return [np.zeros(n), np.zeros((n, 3)), np.zeros((n, 2))]

        def eb(*args, **kw):
            return [np.zeros(n), np.zeros(n)]

        d.material_balance = mb
        d.energy_balance = eb
        return d, cap

    cases = [
        (np.array([1.0, 1.0, 1.0]), np.array([0.0, 0.0, 0.0])),
        (np.array([0.05, 0.05, 0.05]), np.array([u0, u0, u0])),
        (np.array([1.0, 0.1, 0.1]), np.array([0.0, u0, u0])),
    ]
    res = 0.0
    for S, u_exp in cases:
        d, cap = make()
        states = np.column_stack([
            S,
            np.tile([0.02, 0.96, 0.02], (n, 1)),
            np.tile([0.5, 0.5], (n, 1)),
            np.full(n, 320.0),
            np.full(n, 300.0),
        ]).ravel().copy()
        d.unit_model(0.0, states)
        u = cap["u"]
        res = max(res, float(np.max(np.abs(u - u_exp)) / u0))
    return res

```
</details>


### i81_c3: The initial state for each node must contain saturation, all gas mass fractions, all volatile-liquid mass fractions, gas temperature, and condensed-phase temperature, with each initialized to its supplied value.

**Statement.** The initial state vector built for a uniform single-node cake must contain, for every spatial node, all 3 + N_c + N_v declared state variables (S, gas mass fractions, volatile liquid mass fractions, T_gas, T_cond) carrying the specified initial values.

$$
\dim(\mathbf{y}_0)=N_z\,(3+N_c+N_v),\quad \mathbf{y}_{0,k}=[S^0,\,\mathbf{y}^0,\,\mathbf{x}^0_{vol},\,T_g^0,\,T_{c}^0]\ \ \forall k
$$

**Symbols.** y_0: flattened initial state vector [mixed units]; N_z: number of axial nodes [-]; N_c: number of species [-]; N_v: number of volatile species [-]; S^0: initial saturation [-]; y^0: initial gas mass fractions [-]; x^0_vol: initial liquid mass fractions of volatiles [-]; T_g^0: initial gas temperature [K]; T_c^0: initial condensed-phase temperature [K]

**Assumptions.**
- Each node carries one saturation, N_c gas fractions, N_v liquid fractions, and two temperatures (gas and condensed phases are not in thermal equilibrium)
- A uniform initial condition (single saturation value, 1-D composition) is replicated to every node
- Phase objects are replaced by stubs; only the initial-state assembly in solve_unit is exercised

**Code under test.** PharmaPy/Drying_Model.py: Drying.solve_unit initialization (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-09 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The expected row and width are constructed from supplied initial values and declared species counts, independently of the assembled state vector. The test captures the vector passed to unit_model and checks both its size and every entry. The single-node, one-dimensional-composition setup reaches the branch that omits temp_cond_init, so the check exercises the reported initialization defect.

**Problems noted.**
- The check covers the uniform single-node-saturation initialization branch; it does not validate the separate nonuniform initialization path.
- This is a state-layout and initialization contract rather than a thermodynamic conservation law.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1); post: pass (0).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). none confident

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
ISSUE = 81
KIND = "dimensional"
STATEMENT = ("The initial state vector built for a uniform single-node cake must contain, for every spatial node, "
             "all 3 + N_c + N_v declared state variables (S, gas mass fractions, volatile liquid mass fractions, "
             "T_gas, T_cond) carrying the specified initial values.")
EQUATION = (r"\dim(\mathbf{y}_0)=N_z\,(3+N_c+N_v),\quad \mathbf{y}_{0,k}=[S^0,\,\mathbf{y}^0,\,\mathbf{x}^0_{vol},"
            r"\,T_g^0,\,T_{c}^0]\ \ \forall k")
SYMBOLS = ("y_0: flattened initial state vector [mixed units]; N_z: number of axial nodes [-]; N_c: number of "
           "species [-]; N_v: number of volatile species [-]; S^0: initial saturation [-]; y^0: initial gas mass "
           "fractions [-]; x^0_vol: initial liquid mass fractions of volatiles [-]; T_g^0: initial gas "
           "temperature [K]; T_c^0: initial condensed-phase temperature [K]")
ASSUMPTIONS = [
    "Each node carries one saturation, N_c gas fractions, N_v liquid fractions, and two temperatures (gas and "
    "condensed phases are not in thermal equilibrium)",
    "A uniform initial condition (single saturation value, 1-D composition) is replicated to every node",
    "Phase objects are replaced by stubs; only the initial-state assembly in solve_unit is exercised",
]
REFERENCE = "none confident"
# Exact copy of input values; any mismatch is O(1). The bug returns 1.0 because the vector has the wrong size.
TOLERANCE = 1e-9


def residual() -> float:
    from types import SimpleNamespace
    import numpy as np
    import PharmaPy.Drying_Model as dm
    from PharmaPy.Drying_Model import Drying

    class _Stop(Exception):
        pass

    n = 3
    names = ["water", "nitrogen", "ethanol"]
    d = Drying(number_nodes=n, supercrit_names=["nitrogen"])
    d.name_species = names
    d.idx_supercrit = np.array([1])
    d.nomenclature()

    d.Liquid_1 = SimpleNamespace(
        num_species=3, name_species=names,
        mw=np.array([18.0, 28.0, 46.0]), rho_liq=np.array([1000.0, 800.0, 790.0]),
        getDensity=lambda temp=None, mass_frac=None, basis=None, **k: np.full(n, 900.0),
        getSurfTension=lambda temp=None, mass_frac=None, **k: np.full(n, 0.05),
    )
    y_gas0 = np.array([0.01, 0.98, 0.01])
    Tg0, Tc0, S0 = 330.0, 300.0, 0.9
    x_liq_full = np.array([0.6, 0.0, 0.4])
    d.Vapor_1 = SimpleNamespace(mass_frac=y_gas0.copy(), temp=Tg0)
    moms = np.array([1e12, 1e7, 1e2, 1e-3, 1e-8])
    solid = SimpleNamespace(
        temp=Tc0,
        getDensity=lambda *a, **k: 1500.0,
        getCp=lambda *a, **k: 1000.0,
        getMoments=lambda *a, **k: moms.copy(),
        x_distrib=np.linspace(1.0, 100.0, 10),
        distrib=np.ones(10),
        moments=moms.copy(),
    )
    d.Solid_1 = solid
    d.CakePhase = SimpleNamespace(
        Liquid_1=SimpleNamespace(mass_frac=x_liq_full.copy()),
        saturation=np.array([S0]),
        Solid_1=solid,
        z_external=np.array([0.0]),
        alpha=1e10,
        porosity=0.4,
    )
    d.cake_height = 0.01
    d.z_centers = np.linspace(0, 0.01, n)

    cap = {}

    def capture(t, y, *a, **k):
        cap["y0"] = np.array(y, dtype=float).copy()
        raise _Stop()

    d.unit_model = capture

    orig = dm.get_sat_inf
    dm.get_sat_inf = lambda *a, **k: 0.15
    try:
        try:
            d.solve_unit(deltaP=1e4, runtime=10.0, verbose=False)
        except _Stop:
            pass
    finally:
        dm.get_sat_inf = orig

    if "y0" not in cap:
        return 1.0
    y0 = cap["y0"]
    row = np.concatenate(([S0], y_gas0, x_liq_full[[0, 2]], [Tg0, Tc0]))
    width = 3 + 3 + 2
    if y0.size != n * width:
        return 1.0
    y0 = y0.reshape(n, width)
    rel = np.abs(y0 - row) / np.maximum(np.abs(row), 1e-12)
    return float(np.max(rel))

```
</details>


## #87: High: [Reactors] Semibatch energy balance subtracts fictitious outflow enthalpy

Category: energy_balance · touched: `PharmaPy/Reactors.py` · pre `3f2cc9d7d6` → post `4e1ea8be5e`


### i87_c1: For an ideal, nonreacting semibatch liquid with no heat transfer, the rate of change of holdup sensible enthalpy equals the sensible enthalpy carried in by the feed.

**Statement.** For a semibatch (fed, no-outflow) perfectly mixed liquid reactor with no reaction and no heat transfer, the time derivative of the holdup's total enthalpy implied by the model's state derivatives must equal the enthalpy inflow rate carried by the feed.

$$
\frac{d}{dt}\Big(V\sum_i C_i h_i(T)\Big) = \dot V\sum_i C_i h_i(T) + V\sum_i \dot C_i h_i(T) + V\Big(\sum_i C_i c_{p,i}(T)\Big)\dot T = F\sum_i C_{in,i}\,h_i(T_{in}) - \dot Q_{ht} + \dot Q_{rxn},\quad \dot Q_{ht}=0,\ \dot Q_{rxn}\approx 0
$$

**Symbols.** V: liquid holdup volume [m^3]; C_i: holdup molar concentration of species i (incl. solvent) [mol/m^3 = 1000 mol/L]; C_{in,i}: feed molar concentration [mol/m^3]; F: feed volumetric flow [m^3/s]; T: holdup temperature [K]; T_in: feed temperature [K]; h_i(T)=\int_{T_ref}^{T} c_{p,i}dT: molar sensible enthalpy of pure liquid i [J/mol]; c_{p,i}: liquid molar heat capacity [J/mol/K]; dots: time derivatives returned by the model RHS; Q_ht: jacket heat removal [W]; Q_rxn: reaction heat [W]

**Assumptions.**
- Perfectly mixed liquid, constant pressure, no shaft work, negligible kinetic/potential energy
- Ideal liquid solution: mixture enthalpy is the mole-weighted sum of pure-component sensible enthalpies (no excess enthalpy)
- Semibatch: one feed stream, no outlet stream
- Reaction rates are negligible (species A absent from the holdup and k = 1e-20), so formation enthalpy changes vanish
- Jacket temperature equals reactor temperature, so the heat-transfer term is zero
- Pure-component enthalpies are computed independently from the cp_liq polynomial in the database

**Code under test.** SemibatchReactor.unit_model, including inherited CSTR.energy_balances and semibatch material_balances; independently reconstructs the enthalpy derivative from returned state derivatives. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The check evaluates the derivative of total holdup sensible enthalpy using the returned concentration, volume, and temperature derivatives, then compares it with feed enthalpy inflow computed independently from the database heat-capacity polynomials. With negligible reaction and zero jacket heat transfer, this is the appropriate balance. The current CSTR energy term subtracts holdup-composition enthalpy as though there were an outlet, so this check targets the reported inconsistency.

**Problems noted.**
- The independent property calculation assumes JSON database order matches the phase and inlet species-vector order.
- The negligible-reaction assumption is implemented with a very small rate constant; the check relies on that making reaction contributions negligible.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.226); post: pass (1.95e-17).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). H. S. Fogler, Elements of Chemical Reaction Engineering, unsteady-state nonisothermal reactor design (semibatch reactor energy balance)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
ISSUE = 87
KIND = "balance_closure"
STATEMENT = ("For a semibatch (fed, no-outflow) perfectly mixed liquid reactor with no reaction and "
             "no heat transfer, the time derivative of the holdup's total enthalpy implied by the "
             "model's state derivatives must equal the enthalpy inflow rate carried by the feed.")
EQUATION = (r"\frac{d}{dt}\Big(V\sum_i C_i h_i(T)\Big) = \dot V\sum_i C_i h_i(T) + V\sum_i \dot C_i h_i(T)"
            r" + V\Big(\sum_i C_i c_{p,i}(T)\Big)\dot T = F\sum_i C_{in,i}\,h_i(T_{in}) - \dot Q_{ht} + \dot Q_{rxn},"
            r"\quad \dot Q_{ht}=0,\ \dot Q_{rxn}\approx 0")
SYMBOLS = ("V: liquid holdup volume [m^3]; C_i: holdup molar concentration of species i (incl. solvent) "
           "[mol/m^3 = 1000 mol/L]; C_{in,i}: feed molar concentration [mol/m^3]; F: feed volumetric flow "
           "[m^3/s]; T: holdup temperature [K]; T_in: feed temperature [K]; h_i(T)=\\int_{T_ref}^{T} c_{p,i}dT: "
           "molar sensible enthalpy of pure liquid i [J/mol]; c_{p,i}: liquid molar heat capacity [J/mol/K]; "
           "dots: time derivatives returned by the model RHS; Q_ht: jacket heat removal [W]; Q_rxn: reaction heat [W]")
ASSUMPTIONS = [
    "Perfectly mixed liquid, constant pressure, no shaft work, negligible kinetic/potential energy",
    "Ideal liquid solution: mixture enthalpy is the mole-weighted sum of pure-component sensible enthalpies (no excess enthalpy)",
    "Semibatch: one feed stream, no outlet stream",
    "Reaction rates are negligible (species A absent from the holdup and k = 1e-20), so formation enthalpy changes vanish",
    "Jacket temperature equals reactor temperature, so the heat-transfer term is zero",
    "Pure-component enthalpies are computed independently from the cp_liq polynomial in the database",
]
REFERENCE = ("H. S. Fogler, Elements of Chemical Reaction Engineering, unsteady-state nonisothermal "
             "reactor design (semibatch reactor energy balance)")
# Purely algebraic evaluation of one RHS call in double precision; expected round-off ~1e-12.
# The reported bug produces a residual of order 0.1-0.3 for this configuration.
TOLERANCE = 1e-6


def _enthalpy_and_cp(path, T, Tref):
    import json
    import numpy as np
    with open(path) as f:
        db = json.load(f)
    coeffs = np.array([np.asarray(db[k]["cp_liq"], dtype=float) for k in db])
    k = np.arange(coeffs.shape[1])
    h = (coeffs / (k + 1)) @ (T ** (k + 1) - Tref ** (k + 1))
    cp = coeffs @ (T ** k)
    return h, cp


def _rhs(T, T_in, temp_ref=298.15):
    import numpy as np
    from PharmaPy.Reactors import SemibatchReactor
    from PharmaPy.Phases import LiquidPhase
    from PharmaPy.Streams import LiquidStream
    from PharmaPy.Kinetics import RxnKinetics
    from PharmaPy.Utilities import CoolingWater

    path = "tests/Flowsheet/data/compound_database.json"
    V = 0.03
    F = V / 7200.0

    liq = LiquidPhase(path, temp=T, mole_conc=np.array([0.0, 3.0, 0.0, 0.0, 0.0]),
                      vol=V, name_solv='solvent')
    inlet = LiquidStream(path, temp=T_in, mole_conc=np.array([3.0, 0.0, 0.0, 0.0, 0.0]),
                         vol_flow=F, name_solv='solvent')
    kin = RxnKinetics(path=path, rxn_list=['A + B --> C'],
                      k_params=np.array([1e-20]), ea_params=np.array([1e4]))

    r = SemibatchReactor(vol_tank=0.1, isothermal=False, temp_ref=temp_ref)
    r.Utility = CoolingWater(mass_flow=0.01, temp_in=T)
    r.Phases = liq
    r.Kinetics = kin
    r.Inlet = inlet
    r.set_names()

    C = np.array(r.Liquid_1.mole_conc, dtype=float).copy()
    vals = {'mole_conc': C, 'vol': np.array([V]), 'temp': np.array([float(T)]),
            'temp_ht': np.array([float(T)])}
    states = np.concatenate([np.atleast_1d(vals[n]) for n in r.name_states]).astype(float)
    out = np.asarray(r.unit_model(0.0, states), dtype=float).ravel()
    n = len(C)
    dC = out[:n]
    dV = out[n]
    dT = out[n + 1]
    C_in = np.array(inlet.mole_conc, dtype=float)
    return path, C, C_in, V, F, dC, dV, dT


def residual() -> float:
    import numpy as np
    worst = 0.0
    Tref = 298.15
    for T, T_in in [(340.0, 300.0), (320.0, 360.0)]:
        path, C, C_in, V, F, dC, dV, dT = _rhs(T, T_in, Tref)
        h_T, cp_T = _enthalpy_and_cp(path, T, Tref)
        h_in, _ = _enthalpy_and_cp(path, T_in, Tref)
        C_m3 = 1000.0 * C
        dC_m3 = 1000.0 * dC
        Cin_m3 = 1000.0 * C_in
        dH_dt = dV * np.dot(C_m3, h_T) + V * np.dot(dC_m3, h_T) + V * np.dot(C_m3, cp_T) * dT
        inflow = F * np.dot(Cin_m3, h_in)
        scale = F * (np.dot(Cin_m3, np.abs(h_in)) + np.dot(Cin_m3, np.abs(h_T)))
        worst = max(worst, abs(dH_dt - inflow) / max(scale, 1e-300))
    return float(worst)

```
</details>


### i87_c2: For an ideal, nonreacting semibatch liquid with no heat transfer, feeding material at the current holdup temperature causes no temperature change, regardless of feed composition.

**Statement.** Feeding an ideal liquid into a semibatch reactor at the same temperature as the holdup, with no reaction and no heat transfer, must not change the holdup temperature, whatever the feed composition.

$$
\Big(\sum_i N_i c_{p,i}\Big)\frac{dT}{dt} = F\sum_i C_{in,i}\big(h_i(T_{in})-h_i(T)\big) = 0 \quad\text{when } T_{in}=T,\ \dot Q_{ht}=0,\ r=0
$$

**Symbols.** N_i: moles of species i in the holdup [mol]; c_{p,i}: molar heat capacity [J/mol/K]; T: holdup temperature [K]; T_in: feed temperature [K]; F: feed volumetric flow [m^3/s]; C_{in,i}: feed concentration [mol/m^3]; h_i: pure-component molar sensible enthalpy [J/mol]; residual reported as |dT/dt|*(V/F)/T, i.e. the temperature change over one fill time relative to T (dimensionless)

**Assumptions.**
- Perfectly mixed liquid, constant pressure, no shaft work
- Ideal liquid solution (zero heat of mixing): adding feed at the holdup temperature carries no net sensible heat
- Semibatch: no outlet stream
- Reaction negligible (A absent from holdup, k = 1e-20)
- Jacket temperature equals reactor temperature, so the heat-transfer term is zero
- Feed composition (A + solvent) differs from holdup composition (B + solvent)

**Code under test.** SemibatchReactor.unit_model, including inherited CSTR.energy_balances; checks the returned temperature derivative for equal feed and holdup temperatures. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. At equal temperatures, incoming material has the same sensible enthalpy per species as material in the holdup. In a no-outflow reactor, changing feed composition changes inventory, not temperature, under the stated ideal-mixture and no-heat/no-reaction assumptions. The current code's holdup-weighted subtraction can leave a spurious temperature derivative when feed and holdup compositions differ.

**Problems noted.**
- The executable uses one feed composition that differs from the charge, so it demonstrates the law for that case rather than sweeping arbitrary compositions.
- The reaction is suppressed with a very small rate constant rather than disabled exactly.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.0229); post: pass (4.1e-31).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). H. S. Fogler, Elements of Chemical Reaction Engineering, unsteady-state nonisothermal reactor design (semibatch reactor energy balance)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
ISSUE = 87
KIND = "balance_closure"
STATEMENT = ("Feeding an ideal liquid into a semibatch reactor at the same temperature as the holdup, "
             "with no reaction and no heat transfer, must not change the holdup temperature, whatever "
             "the feed composition.")
EQUATION = (r"\Big(\sum_i N_i c_{p,i}\Big)\frac{dT}{dt} = F\sum_i C_{in,i}\big(h_i(T_{in})-h_i(T)\big)"
            r" = 0 \quad\text{when } T_{in}=T,\ \dot Q_{ht}=0,\ r=0")
SYMBOLS = ("N_i: moles of species i in the holdup [mol]; c_{p,i}: molar heat capacity [J/mol/K]; T: holdup "
           "temperature [K]; T_in: feed temperature [K]; F: feed volumetric flow [m^3/s]; C_{in,i}: feed "
           "concentration [mol/m^3]; h_i: pure-component molar sensible enthalpy [J/mol]; residual reported as "
           "|dT/dt|*(V/F)/T, i.e. the temperature change over one fill time relative to T (dimensionless)")
ASSUMPTIONS = [
    "Perfectly mixed liquid, constant pressure, no shaft work",
    "Ideal liquid solution (zero heat of mixing): adding feed at the holdup temperature carries no net sensible heat",
    "Semibatch: no outlet stream",
    "Reaction negligible (A absent from holdup, k = 1e-20)",
    "Jacket temperature equals reactor temperature, so the heat-transfer term is zero",
    "Feed composition (A + solvent) differs from holdup composition (B + solvent)",
]
REFERENCE = ("H. S. Fogler, Elements of Chemical Reaction Engineering, unsteady-state nonisothermal "
             "reactor design (semibatch reactor energy balance)")
# Exact zero in exact arithmetic; floating round-off ~1e-13. The bug gives ~2e-2 here.
TOLERANCE = 1e-6


def _rhs(T, T_in, temp_ref=298.15):
    import numpy as np
    from PharmaPy.Reactors import SemibatchReactor
    from PharmaPy.Phases import LiquidPhase
    from PharmaPy.Streams import LiquidStream
    from PharmaPy.Kinetics import RxnKinetics
    from PharmaPy.Utilities import CoolingWater

    path = "tests/Flowsheet/data/compound_database.json"
    V = 0.03
    F = V / 7200.0

    liq = LiquidPhase(path, temp=T, mole_conc=np.array([0.0, 3.0, 0.0, 0.0, 0.0]),
                      vol=V, name_solv='solvent')
    inlet = LiquidStream(path, temp=T_in, mole_conc=np.array([3.0, 0.0, 0.0, 0.0, 0.0]),
                         vol_flow=F, name_solv='solvent')
    kin = RxnKinetics(path=path, rxn_list=['A + B --> C'],
                      k_params=np.array([1e-20]), ea_params=np.array([1e4]))

    r = SemibatchReactor(vol_tank=0.1, isothermal=False, temp_ref=temp_ref)
    r.Utility = CoolingWater(mass_flow=0.01, temp_in=T)
    r.Phases = liq
    r.Kinetics = kin
    r.Inlet = inlet
    r.set_names()

    C = np.array(r.Liquid_1.mole_conc, dtype=float).copy()
    vals = {'mole_conc': C, 'vol': np.array([V]), 'temp': np.array([float(T)]),
            'temp_ht': np.array([float(T)])}
    states = np.concatenate([np.atleast_1d(vals[n]) for n in r.name_states]).astype(float)
    out = np.asarray(r.unit_model(0.0, states), dtype=float).ravel()
    n = len(C)
    return V, F, out[n + 1]


def residual() -> float:
    worst = 0.0
    for T in (340.0, 310.0):
        V, F, dT = _rhs(T, T)
        worst = max(worst, abs(dT) * (V / F) / T)
    return float(worst)

```
</details>


### i87_c3: A physical temperature derivative is invariant to the arbitrary reference temperature chosen for sensible enthalpy when the material and energy balances are consistent.

**Statement.** The temperature derivative of a semibatch reactor must not depend on the arbitrary enthalpy reference temperature, because only enthalpy differences have physical meaning.

$$
\frac{dT}{dt}\Big|_{T_{ref}=T_1} = \frac{dT}{dt}\Big|_{T_{ref}=T_2},\qquad \frac{dT}{dt}=\frac{F\sum_i C_{in,i}\int_{T}^{T_{in}}c_{p,i}\,dT' - \dot Q_{ht} + \dot Q_{rxn}}{\sum_i N_i c_{p,i}(T)}
$$

**Symbols.** T_ref: reference temperature of the sensible enthalpies (constructor argument temp_ref) [K]; T, T_in: holdup and feed temperatures [K]; F: feed flow [m^3/s]; C_{in,i}: feed concentration [mol/m^3]; c_{p,i}: molar heat capacity [J/mol/K]; N_i: holdup moles [mol]; Q_ht, Q_rxn: heat transfer and reaction heat [W] (both zero/negligible here)

**Assumptions.**
- Perfectly mixed liquid, constant pressure, no shaft work
- Ideal solution; species sensible enthalpies h_i = int_{T_ref}^{T} c_{p,i} dT
- Semibatch: no outlet stream, so no outflow enthalpy term exists that could depend on T_ref
- Reaction negligible (A absent from holdup, k = 1e-20); heat of reaction uses its own tref_hrxn, unchanged
- Jacket temperature equals reactor temperature (Q_ht = 0)

**Code under test.** SemibatchReactor.unit_model evaluated at identical physical states and inputs with different constructor temp_ref values; compares the returned temperature derivatives. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. Changing the enthalpy zero adds a constant reference shift to each species enthalpy. In a consistent balance, that shift cancels through the material accumulation terms, leaving the physical temperature derivative unchanged. The current flow term combines feed enthalpy weighted by feed composition with a subtracted holdup enthalpy weighted by holdup composition, so its result can vary with temp_ref. The two related evaluations form a meaningful metamorphic check.

**Problems noted.**
- The check tests two reference temperatures and two physical states, so it samples rather than proves invariance over all inputs.
- It assumes the tiny reaction rate and zero heat transfer remain negligible and unchanged across evaluations.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.413); post: pass (6.31e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). H. S. Fogler, Elements of Chemical Reaction Engineering, unsteady-state nonisothermal reactor design (semibatch reactor energy balance)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
ISSUE = 87
KIND = "metamorphic"
STATEMENT = ("The temperature derivative of a semibatch reactor must not depend on the arbitrary "
             "enthalpy reference temperature, because only enthalpy differences have physical meaning.")
EQUATION = (r"\frac{dT}{dt}\Big|_{T_{ref}=T_1} = \frac{dT}{dt}\Big|_{T_{ref}=T_2},\qquad "
            r"\frac{dT}{dt}=\frac{F\sum_i C_{in,i}\int_{T}^{T_{in}}c_{p,i}\,dT' - \dot Q_{ht} + \dot Q_{rxn}}{\sum_i N_i c_{p,i}(T)}")
SYMBOLS = ("T_ref: reference temperature of the sensible enthalpies (constructor argument temp_ref) [K]; "
           "T, T_in: holdup and feed temperatures [K]; F: feed flow [m^3/s]; C_{in,i}: feed concentration "
           "[mol/m^3]; c_{p,i}: molar heat capacity [J/mol/K]; N_i: holdup moles [mol]; Q_ht, Q_rxn: heat "
           "transfer and reaction heat [W] (both zero/negligible here)")
ASSUMPTIONS = [
    "Perfectly mixed liquid, constant pressure, no shaft work",
    "Ideal solution; species sensible enthalpies h_i = int_{T_ref}^{T} c_{p,i} dT",
    "Semibatch: no outlet stream, so no outflow enthalpy term exists that could depend on T_ref",
    "Reaction negligible (A absent from holdup, k = 1e-20); heat of reaction uses its own tref_hrxn, unchanged",
    "Jacket temperature equals reactor temperature (Q_ht = 0)",
]
REFERENCE = ("H. S. Fogler, Elements of Chemical Reaction Engineering, unsteady-state nonisothermal "
             "reactor design (semibatch reactor energy balance)")
# Algebraic comparison of two RHS evaluations; round-off ~1e-12 relative. The bug yields ~0.1-0.5.
TOLERANCE = 1e-6


def _dTdt(T, T_in, temp_ref):
    import numpy as np
    from PharmaPy.Reactors import SemibatchReactor
    from PharmaPy.Phases import LiquidPhase
    from PharmaPy.Streams import LiquidStream
    from PharmaPy.Kinetics import RxnKinetics
    from PharmaPy.Utilities import CoolingWater

    path = "tests/Flowsheet/data/compound_database.json"
    V = 0.03
    F = V / 7200.0

    liq = LiquidPhase(path, temp=T, mole_conc=np.array([0.0, 3.0, 0.0, 0.0, 0.0]),
                      vol=V, name_solv='solvent')
    inlet = LiquidStream(path, temp=T_in, mole_conc=np.array([3.0, 0.0, 0.0, 0.0, 0.0]),
                         vol_flow=F, name_solv='solvent')
    kin = RxnKinetics(path=path, rxn_list=['A + B --> C'],
                      k_params=np.array([1e-20]), ea_params=np.array([1e4]))

    r = SemibatchReactor(vol_tank=0.1, isothermal=False, temp_ref=temp_ref)
    r.Utility = CoolingWater(mass_flow=0.01, temp_in=T)
    r.Phases = liq
    r.Kinetics = kin
    r.Inlet = inlet
    r.set_names()

    C = np.array(r.Liquid_1.mole_conc, dtype=float).copy()
    vals = {'mole_conc': C, 'vol': np.array([V]), 'temp': np.array([float(T)]),
            'temp_ht': np.array([float(T)])}
    states = np.concatenate([np.atleast_1d(vals[n]) for n in r.name_states]).astype(float)
    out = np.asarray(r.unit_model(0.0, states), dtype=float).ravel()
    return float(out[len(C) + 1])


def residual() -> float:
    worst = 0.0
    for T, T_in in [(340.0, 310.0), (315.0, 345.0)]:
        base = _dTdt(T, T_in, 298.15)
        for tref in (250.0, 350.0):
            other = _dTdt(T, T_in, tref)
            worst = max(worst, abs(other - base) / max(abs(base), abs(other), 1e-300))
    return float(worst)

```
</details>


## #101: High: [Phases] Multi-temperature VaporPhase mass-basis latent heat drops component columns

Category: shape_indexing · touched: `PharmaPy/Drying_Model.py`, `PharmaPy/Phases.py` · pre `281aefc91d` → post `280791133c`


### i101_c1: Converting each component’s molar latent heat to a mass basis divides by that component’s molar mass, with the g/mol-to-kg/mol conversion factor. The component axis remains intact, including zero entries for supercritical components.

**Statement.** For every temperature and every component, the mass-basis latent heat of vaporization equals the molar latent heat divided by that component's molar mass, so the mass-basis array must keep the same (temperatures x components) shape as the molar-basis array.

$$
\lambda_{k,i}^{(m)} = \frac{1000\,\Delta H_{k,i}^{(n)}}{M_i}\quad \forall k\in\{1..N_T\},\ i\in\{1..N_C\}
$$

**Symbols.** lambda^{(m)}_{k,i}: latent heat of component i at temperature T_k on a mass basis [J/kg]; Delta H^{(n)}_{k,i}: latent heat of component i at T_k on a molar basis [J/mol]; M_i: molar mass of component i [g/mol]; 1000: g/kg conversion factor; N_T: number of requested temperatures; N_C: number of components.

**Assumptions.**
- Latent heat is a per-component property; changing the basis only rescales each column by 1000/M_i
- Supercritical components (T_k > T_c,i) have zero latent heat on both bases, so 0 maps to 0
- Multi-temperature call: the result is a 2-D array indexed (temperature, component) on both bases

**Code under test.** Calls VaporPhase.getHeatVaporization for both bases. The multi-temperature mass branch in PharmaPy/Phases.py currently slices away columns for components that are supercritical at all requested temperatures, so the shape assertion detects the reported defect. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The per-component basis conversion follows directly from units and does not depend on the mixture weighting implementation. The selected temperatures leave some components subcritical and others supercritical, exercising the column reduction in the mass-basis multi-temperature branch.

**Problems noted.**
- The test assumes the supplied component ordering and molar masses match the database ordering; they do for the listed data.
- It checks the latent-heat conversion and shape contract, but does not call getEnthalpy itself.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1); post: pass (1.25e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids, 5th ed. (enthalpy of vaporization, unit bases)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
ISSUE = 101
KIND = "dimensional"
STATEMENT = ("For every temperature and every component, the mass-basis latent heat of "
             "vaporization equals the molar latent heat divided by that component's molar "
             "mass, so the mass-basis array must keep the same (temperatures x components) "
             "shape as the molar-basis array.")
EQUATION = r"\lambda_{k,i}^{(m)} = \frac{1000\,\Delta H_{k,i}^{(n)}}{M_i}\quad \forall k\in\{1..N_T\},\ i\in\{1..N_C\}"
SYMBOLS = ("lambda^{(m)}_{k,i}: latent heat of component i at temperature T_k on a mass basis [J/kg]; "
           "Delta H^{(n)}_{k,i}: latent heat of component i at T_k on a molar basis [J/mol]; "
           "M_i: molar mass of component i [g/mol]; 1000: g/kg conversion factor; "
           "N_T: number of requested temperatures; N_C: number of components.")
ASSUMPTIONS = [
    "Latent heat is a per-component property; changing the basis only rescales each column by 1000/M_i",
    "Supercritical components (T_k > T_c,i) have zero latent heat on both bases, so 0 maps to 0",
    "Multi-temperature call: the result is a 2-D array indexed (temperature, component) on both bases",
]
REFERENCE = "Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids, 5th ed. (enthalpy of vaporization, unit bases)"
# Pure algebraic rescaling in double precision: relative error is about 1e-15, so 1e-6 leaves a
# wide margin. A dropped column is reported as a residual of 1.0.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import VaporPhase

    path = "tests/Flowsheet/data/compound_database.json"
    # species A,B,C,D,solvent: t_crit = 540.2, 614.6, 540.2, 615, 540.2 K
    mole_frac = np.full(5, 0.2)
    phase = VaporPhase(path, temp=560.0, moles=1.0, mole_frac=mole_frac,
                       check_input=False)

    mw = np.array([100.0, 50.0, 150.0, 250.0, 72.107])
    temps = np.array([560.0, 580.0])  # A, C, solvent supercritical; B, D subcritical

    h_mole = np.asarray(phase.getHeatVaporization(temps, basis="mole"), dtype=float)
    h_mass = np.asarray(phase.getHeatVaporization(temps, basis="mass"), dtype=float)

    expected_shape = (len(temps), len(mw))
    if h_mole.shape != expected_shape or h_mass.shape != expected_shape:
        return 1.0

    expected_mass = h_mole * 1000.0 / mw[np.newaxis, :]
    scale = max(np.max(np.abs(expected_mass)), 1e-300)
    return float(np.max(np.abs(h_mass - expected_mass)) / scale)

```
</details>


### i101_c2: Under the stated Watson-correlation model, subcritical component latent heat follows the specified temperature correlation after conversion to J/kg; above the critical temperature it is zero. The output retains one column per component.

**Statement.** On a mass basis, every component's latent heat must be exactly zero above its critical temperature and must follow the Watson correlation below it, giving a full (temperatures x components) array with no columns dropped.

$$
\lambda_{k,i} = \begin{cases} \frac{1000\,\Delta H_{\mathrm{ref},i}}{M_i}\left(\frac{T_{c,i}-T_k}{T_{c,i}-T_{\mathrm{ref},i}}\right)^{0.38} & T_k < T_{c,i} \\ 0 & T_k > T_{c,i}\end{cases}
$$

**Symbols.** lambda_{k,i}: mass-basis latent heat of component i at temperature T_k [J/kg]; Delta H_{ref,i}: molar latent heat of i at reference temperature T_{ref,i} [J/mol]; T_{c,i}: critical temperature of i [K]; T_k: requested temperature [K]; M_i: molar mass of i [g/mol]; 0.38: Watson exponent [-].

**Assumptions.**
- Watson correlation with exponent 0.38 extrapolates the latent heat from T_ref to T
- There is no liquid-vapor transition above the critical temperature, so the latent heat is zero there
- Database values (delta_hvap, tref_hvap, t_crit, mw) are taken as given in tests/Flowsheet/data/compound_database.json

**Code under test.** Calls VaporPhase.getHeatVaporization(temp_array, basis='mass'), including the affected multi-temperature branch in PharmaPy/Phases.py. (exercises the change: yes)

**Kind** bounds; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, medium confidence. The independently copied property data and Watson relation provide expected component values, while the temperatures include components above and below their critical points. The shape assertion also detects dropped columns.

**Problems noted.**
- Watson’s correlation is an empirical model assumption, not a universal thermodynamic identity; the candidate states that assumption explicitly.
- The equation uses the zero-latent-heat condition at equality as well as above critical temperature; the tested temperatures avoid equality, and the code’s strict subcritical selection returns zero at equality.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1); post: pass (1.25e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Watson, K. M., Ind. Eng. Chem. 35 (1943) 398; Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids, 5th ed.

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
ISSUE = 101
KIND = "bounds"
STATEMENT = ("On a mass basis, every component's latent heat must be exactly zero above its "
             "critical temperature and must follow the Watson correlation below it, giving a "
             "full (temperatures x components) array with no columns dropped.")
EQUATION = r"\lambda_{k,i} = \begin{cases} \frac{1000\,\Delta H_{\mathrm{ref},i}}{M_i}\left(\frac{T_{c,i}-T_k}{T_{c,i}-T_{\mathrm{ref},i}}\right)^{0.38} & T_k < T_{c,i} \\ 0 & T_k > T_{c,i}\end{cases}"
SYMBOLS = ("lambda_{k,i}: mass-basis latent heat of component i at temperature T_k [J/kg]; "
           "Delta H_{ref,i}: molar latent heat of i at reference temperature T_{ref,i} [J/mol]; "
           "T_{c,i}: critical temperature of i [K]; T_k: requested temperature [K]; "
           "M_i: molar mass of i [g/mol]; 0.38: Watson exponent [-].")
ASSUMPTIONS = [
    "Watson correlation with exponent 0.38 extrapolates the latent heat from T_ref to T",
    "There is no liquid-vapor transition above the critical temperature, so the latent heat is zero there",
    "Database values (delta_hvap, tref_hvap, t_crit, mw) are taken as given in tests/Flowsheet/data/compound_database.json",
]
REFERENCE = "Watson, K. M., Ind. Eng. Chem. 35 (1943) 398; Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids, 5th ed."
# Closed-form algebra evaluated in double precision; round-off is about 1e-15, so 1e-6 is safe.
# A wrong shape is reported as 1.0.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import VaporPhase

    path = "tests/Flowsheet/data/compound_database.json"
    phase = VaporPhase(path, temp=560.0, moles=1.0, mole_frac=np.full(5, 0.2),
                       check_input=False)

    # Data copied independently from the JSON file (order A, B, C, D, solvent)
    mw = np.array([100.0, 50.0, 150.0, 250.0, 72.107])
    tc = np.array([540.2, 614.6, 540.2, 615.0, 540.2])
    dh_ref = np.array([40600.0, 40600.0, 61400.0, 30800.0, 32300.0])
    t_ref = np.array([378.0, 378.0, 299.0, 282.0, 305.0])

    temps = np.array([560.0, 580.0, 600.0])
    lam = np.asarray(phase.getHeatVaporization(temps, basis="mass"), dtype=float)
    if lam.shape != (len(temps), len(mw)):
        return 1.0

    expected = np.zeros((len(temps), len(mw)))
    for k, T in enumerate(temps):
        for i in range(len(mw)):
            if T < tc[i]:
                expected[k, i] = (dh_ref[i] * 1000.0 / mw[i]
                                  * ((tc[i] - T) / (tc[i] - t_ref[i])) ** 0.38)

    scale = max(np.max(np.abs(expected)), 1e-300)
    return float(np.max(np.abs(lam - expected)) / scale)

```
</details>


### i101_c3: For a fixed mixture, the energy obtained from component latent heats is independent of whether it is expressed using mole fractions and molar latent heats or mass fractions and mass-basis latent heats, provided the total mass and fractions are converted consistently.

**Statement.** The latent heat needed to vaporize a fixed amount of mixture does not depend on basis: total mass times the mass-fraction-weighted J/kg latent heat must equal total moles times the mole-fraction-weighted J/mol latent heat, at every requested temperature.

$$
m\sum_i w_i\,\lambda_{k,i} = n\sum_i x_i\,\Delta H_{k,i},\qquad m = \frac{n\sum_i x_i M_i}{1000},\quad w_i=\frac{x_i M_i}{\sum_j x_j M_j}
$$

**Symbols.** m: total mixture mass [kg]; n: total moles [mol]; w_i: mass fraction of i [-]; x_i: mole fraction of i [-]; lambda_{k,i}: mass-basis latent heat of i at T_k [J/kg]; Delta H_{k,i}: molar latent heat of i at T_k [J/mol]; M_i: molar mass [g/mol].

**Assumptions.**
- Ideal mixture: the mixture latent heat is the composition-weighted sum of pure-component latent heats
- Energy is extensive and independent of the basis chosen to express it
- Supercritical components contribute zero latent heat but still count in the mixture mass and moles

**Code under test.** Calls VaporPhase.getHeatVaporization in both bases. The mass-basis call enters the affected multi-temperature branch in PharmaPy/Phases.py; the resulting reduced component axis causes the caught dot-product shape error on the current code. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The equality follows from componentwise conversion and consistent mass/mole fractions. The chosen composition assigns nonzero fractions to components on both sides of their critical temperatures, so losing supercritical columns breaks the calculation and is reported as a residual of 1.

**Problems noted.**
- The weighted-sum mixture model is an assumption of this implementation; nonideal mixture effects are outside this check.
- The check catches shape errors as a fixed residual of 1.0, which is adequate for this tolerance but discards diagnostic detail.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1); post: pass (8.37e-17).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Felder & Rousseau, Elementary Principles of Chemical Processes (energy balances, mass vs. molar basis)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
ISSUE = 101
KIND = "balance_closure"
STATEMENT = ("The latent heat needed to vaporize a fixed amount of mixture does not depend on "
             "basis: total mass times the mass-fraction-weighted J/kg latent heat must equal "
             "total moles times the mole-fraction-weighted J/mol latent heat, at every "
             "requested temperature.")
EQUATION = r"m\sum_i w_i\,\lambda_{k,i} = n\sum_i x_i\,\Delta H_{k,i},\qquad m = \frac{n\sum_i x_i M_i}{1000},\quad w_i=\frac{x_i M_i}{\sum_j x_j M_j}"
SYMBOLS = ("m: total mixture mass [kg]; n: total moles [mol]; w_i: mass fraction of i [-]; "
           "x_i: mole fraction of i [-]; lambda_{k,i}: mass-basis latent heat of i at T_k [J/kg]; "
           "Delta H_{k,i}: molar latent heat of i at T_k [J/mol]; M_i: molar mass [g/mol].")
ASSUMPTIONS = [
    "Ideal mixture: the mixture latent heat is the composition-weighted sum of pure-component latent heats",
    "Energy is extensive and independent of the basis chosen to express it",
    "Supercritical components contribute zero latent heat but still count in the mixture mass and moles",
]
REFERENCE = "Felder & Rousseau, Elementary Principles of Chemical Processes (energy balances, mass vs. molar basis)"
# Algebraic identity in double precision (round-off about 1e-15); 1e-6 separates noise from a
# real violation. Shape mismatches or exceptions in the dot product are reported as 1.0.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import VaporPhase

    path = "tests/Flowsheet/data/compound_database.json"
    mw = np.array([100.0, 50.0, 150.0, 250.0, 72.107])
    x = np.array([0.1, 0.3, 0.2, 0.25, 0.15])
    n_tot = 2.0  # mol
    w = x * mw / np.dot(x, mw)
    m_tot = n_tot * np.dot(x, mw) / 1000.0  # kg

    phase = VaporPhase(path, temp=560.0, moles=n_tot, mole_frac=x,
                       check_input=False)

    temps = np.array([560.0, 590.0])  # A, C, solvent supercritical
    dh_mole = np.asarray(phase.getHeatVaporization(temps, basis="mole"), dtype=float)
    lam_mass = np.asarray(phase.getHeatVaporization(temps, basis="mass"), dtype=float)

    try:
        q_mole = n_tot * np.dot(dh_mole, x)      # J, per temperature
        q_mass = m_tot * np.dot(lam_mass, w)     # J, per temperature
    except ValueError:
        return 1.0

    q_mole = np.atleast_1d(q_mole)
    q_mass = np.atleast_1d(q_mass)
    if q_mole.shape != (len(temps),) or q_mass.shape != (len(temps),):
        return 1.0

    scale = max(np.max(np.abs(q_mole)), 1e-300)
    return float(np.max(np.abs(q_mass - q_mole)) / scale)

```
</details>


## #156: High: [Phases/Streams] Keep solid moles synchronized after mass updates

Category: conservation · touched: `PharmaPy/MixedPhases.py`, `PharmaPy/Phases.py`, `PharmaPy/Streams.py` · pre `ad72512c43` → post `86c43ecb45`


### i156_c1: For unchanged solid composition, the amount of substance is the mass in grams divided by the mixture molar mass.

**Statement.** After SolidPhase.updatePhase(mass=m), the stored amount of substance must equal the new mass divided by the mixture molar mass, n = m / M_avg, with 1/M_avg = sum_i w_i / M_i, for every mass update (increase and decrease).

$$
n_{\mathrm{solid}} = 1000\,m_{\mathrm{solid}} \sum_{i} \frac{w_i}{M_i}
$$

**Symbols.** n_solid: moles of solid reported by the phase [mol]; m_solid: solid mass passed to updatePhase [kg]; 1000: g per kg; w_i: mass fraction of species i in the solid [-]; M_i: molar mass of species i [g/mol] (A = 100, B = 50 from compound_database.json).

**Assumptions.**
- Solid composition (mass fractions) is unchanged by a mass-only update
- Molar masses are constant pure-component properties read from the database
- Zero mass fractions are replaced internally by machine epsilon, contributing < 1e-15 relative

**Code under test.** PharmaPy.Phases.SolidPhase.__init__ and SolidPhase.updatePhase(mass=...). (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. For a mixture, 1/M_avg = sum_i(w_i/M_i), so n = 1000 m/M_avg when mass is in kg and molar mass is in g/mol. The candidate computes the expected amount from fixed input composition and database molar masses, then checks both an increase and a decrease through updatePhase. It directly exercises the stale-moles path described in the issue.

**Problems noted.**
- The test assumes it is run from the repository root because the compound database path is relative.
- The zero-fraction epsilon substitution is implementation-specific, though its effect on this expected value is negligible at the stated tolerance.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1.67); post: pass (2.54e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Felder & Rousseau, Elementary Principles of Chemical Processes (mass-mole conversion via average molecular weight)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
ISSUE = 156
KIND = "dimensional"
STATEMENT = ("After SolidPhase.updatePhase(mass=m), the stored amount of substance must equal "
             "the new mass divided by the mixture molar mass, n = m / M_avg, with "
             "1/M_avg = sum_i w_i / M_i, for every mass update (increase and decrease).")
EQUATION = r"n_{\mathrm{solid}} = 1000\,m_{\mathrm{solid}} \sum_{i} \frac{w_i}{M_i}"
SYMBOLS = ("n_solid: moles of solid reported by the phase [mol]; m_solid: solid mass passed to "
           "updatePhase [kg]; 1000: g per kg; w_i: mass fraction of species i in the solid [-]; "
           "M_i: molar mass of species i [g/mol] (A = 100, B = 50 from compound_database.json).")
ASSUMPTIONS = [
    "Solid composition (mass fractions) is unchanged by a mass-only update",
    "Molar masses are constant pure-component properties read from the database",
    "Zero mass fractions are replaced internally by machine epsilon, contributing < 1e-15 relative",
]
REFERENCE = "Felder & Rousseau, Elementary Principles of Chemical Processes (mass-mole conversion via average molecular weight)"
# Purely algebraic conversion; only float round-off (~1e-15) and the eps
# substitution for zero fractions (~1e-16) separate code from the law.
TOLERANCE = 1e-6


def residual() -> float:
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    w = [0.6, 0.4, 0.0, 0.0, 0.0]  # species A, B, C, D, solvent
    inv_mw_av = 0.6 / 100.0 + 0.4 / 50.0  # [mol/g] = 0.014

    phase = SolidPhase(path, mass=2.0, mass_frac=list(w))

    res = []
    expected0 = 2.0 * 1000.0 * inv_mw_av  # 28 mol
    res.append(abs(float(phase.moles) - expected0) / expected0)

    for m_new in (5.0, 0.75):  # asymmetric increase, then decrease [kg]
        phase.updatePhase(mass=m_new)
        expected = m_new * 1000.0 * inv_mw_av
        res.append(abs(float(phase.moles) - expected) / expected)
        # mass itself must be the requested value
        res.append(abs(float(phase.mass) - m_new) / m_new)

    return float(max(res))

```
</details>


### i156_c2: For unchanged solid composition, the amount of substance after a distribution or mass update is the resulting solid mass in grams divided by the mixture molar mass.

**Statement.** When SolidPhase.updatePhase changes the solid inventory through a new crystal-size distribution (alone or together with an explicit mass), the reported moles must equal the reported/explicit mass divided by the mixture molar mass.

$$
n_{\mathrm{solid}} = 1000\,m_{\mathrm{solid}} \sum_{i} \frac{w_i}{M_i}
$$

**Symbols.** n_solid: moles of solid reported by the phase after the update [mol]; m_solid: solid mass after the update [kg] (derived from the distribution, or the explicit mass argument when given, which takes precedence); w_i: solid mass fraction of species i [-]; M_i: molar mass of species i [g/mol] (A = 100, B = 50).

**Assumptions.**
- A distribution update changes the amount of solid, not its composition
- When mass is passed together with distrib, the explicit mass defines the solid inventory (documented precedence)
- Molar masses are constant; zero mass fractions are replaced by machine epsilon (negligible)

**Code under test.** PharmaPy.Phases.SolidPhase.updatePhase(distrib=...) and updatePhase(distrib=..., mass=...). (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The mixture conversion is dimensionally consistent. The distribution-only case checks that moles track the resulting mass after a distribution-derived inventory change; the combined case checks the documented explicit-mass precedence. Expected moles come from the independently specified composition and molar masses, rather than from the implementation's moles calculation.

**Problems noted.**
- The distribution-only expected value uses the mass reported by the same update path, so it checks mole/mass synchronization but does not independently validate the distribution-to-mass calculation.
- The test assumes the repository-root working directory for its relative database path.
- It does not exercise the separate moments-only update path.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.737); post: pass (3.22e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Felder & Rousseau, Elementary Principles of Chemical Processes (mass-mole conversion via average molecular weight)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
ISSUE = 156
KIND = "dimensional"
STATEMENT = ("When SolidPhase.updatePhase changes the solid inventory through a new crystal-size "
             "distribution (alone or together with an explicit mass), the reported moles must "
             "equal the reported/explicit mass divided by the mixture molar mass.")
EQUATION = r"n_{\mathrm{solid}} = 1000\,m_{\mathrm{solid}} \sum_{i} \frac{w_i}{M_i}"
SYMBOLS = ("n_solid: moles of solid reported by the phase after the update [mol]; m_solid: solid "
           "mass after the update [kg] (derived from the distribution, or the explicit mass "
           "argument when given, which takes precedence); w_i: solid mass fraction of species i "
           "[-]; M_i: molar mass of species i [g/mol] (A = 100, B = 50).")
ASSUMPTIONS = [
    "A distribution update changes the amount of solid, not its composition",
    "When mass is passed together with distrib, the explicit mass defines the solid inventory (documented precedence)",
    "Molar masses are constant; zero mass fractions are replaced by machine epsilon (negligible)",
]
REFERENCE = "Felder & Rousseau, Elementary Principles of Chemical Processes (mass-mole conversion via average molecular weight)"
# Algebraic identity between state variables; only round-off is expected.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    w = [0.6, 0.4, 0.0, 0.0, 0.0]
    inv_mw_av = 0.6 / 100.0 + 0.4 / 50.0  # [mol/g]

    x = np.array([0.0, 100.0, 200.0, 300.0])  # [um], uniform grid
    f0 = np.array([0.0, 1.0e7, 1.25e6, 0.0])  # [#/um], number-based (mass=0)

    res = []

    # Path A: distribution-only update (mass derived from mu_3), scaled x3
    ph = SolidPhase(path, mass=0, mass_frac=list(w), x_distrib=x,
                    distrib=f0.copy(), kv=0.5)
    m_before = float(ph.mass)
    ph.updatePhase(distrib=3.0 * f0)
    m_after = float(ph.mass)
    # sanity: the update must actually have changed the inventory
    if not (m_after > 2.0 * m_before > 0):
        return 1.0
    expected = m_after * 1000.0 * inv_mw_av
    res.append(abs(float(ph.moles) - expected) / expected)

    # Path B: distribution + explicit mass (explicit mass takes precedence)
    ph2 = SolidPhase(path, mass=0, mass_frac=list(w), x_distrib=x,
                     distrib=f0.copy(), kv=0.5)
    m_explicit = 4.0  # [kg]
    ph2.updatePhase(distrib=0.5 * f0, mass=m_explicit)
    expected2 = m_explicit * 1000.0 * inv_mw_av  # 56 mol
    res.append(abs(float(ph2.moles) - expected2) / expected2)

    return float(max(res))

```
</details>


### i156_c3: For unchanged solid-stream composition, molar flow is mass flow in grams per second divided by the mixture molar mass.

**Statement.** For a SolidStream, the molar flow rate must equal the mass flow rate divided by the mixture molar mass whenever mass_flow is (re)assigned after construction.

$$
\dot n_{\mathrm{solid}} = 1000\,\dot m_{\mathrm{solid}} \sum_{i} \frac{w_i}{M_i}
$$

**Symbols.** \dot n_solid: stream mole_flow [mol/s]; \dot m_solid: stream mass_flow [kg/s]; 1000: g per kg; w_i: solid mass fraction of species i [-]; M_i: molar mass of species i [g/mol] (A = 100, B = 50).

**Assumptions.**
- Stream composition is unchanged when only the mass flow rate is reassigned
- Assigning mass_flow is a supported public update path (used by Slurry/SlurryStream Phases setters) and must keep mole_flow synchronized without callers setting it manually
- Zero mass fractions are replaced by machine epsilon (negligible)

**Code under test.** PharmaPy.Streams.SolidStream construction and subsequent mass_flow assignments. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The conversion has consistent units and the candidate tests construction plus asymmetric reassignment values against an independently calculated mixture conversion. It exercises the SolidStream state whose mass_flow and mole_flow can become inconsistent after assignment.

**Problems noted.**
- The test checks direct SolidStream assignment but does not exercise the two Slurry update paths in PharmaPy/MixedPhases.py that also assign Solid_1.mass_flow.
- The test assumes the repository-root working directory for its relative database path.

**Execution.** **rejects the fix** (violated after the fix). Pre: violation (1.67); post: violation (1.67).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Felder & Rousseau, Elementary Principles of Chemical Processes (mass-mole conversion via average molecular weight)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
ISSUE = 156
KIND = "dimensional"
STATEMENT = ("For a SolidStream, the molar flow rate must equal the mass flow rate divided by the "
             "mixture molar mass whenever mass_flow is (re)assigned after construction.")
EQUATION = r"\dot n_{\mathrm{solid}} = 1000\,\dot m_{\mathrm{solid}} \sum_{i} \frac{w_i}{M_i}"
SYMBOLS = ("\\dot n_solid: stream mole_flow [mol/s]; \\dot m_solid: stream mass_flow [kg/s]; "
           "1000: g per kg; w_i: solid mass fraction of species i [-]; M_i: molar mass of "
           "species i [g/mol] (A = 100, B = 50).")
ASSUMPTIONS = [
    "Stream composition is unchanged when only the mass flow rate is reassigned",
    "Assigning mass_flow is a supported public update path (used by Slurry/SlurryStream Phases setters) and must keep mole_flow synchronized without callers setting it manually",
    "Zero mass fractions are replaced by machine epsilon (negligible)",
]
REFERENCE = "Felder & Rousseau, Elementary Principles of Chemical Processes (mass-mole conversion via average molecular weight)"
# Algebraic conversion; round-off only.
TOLERANCE = 1e-6


def residual() -> float:
    from PharmaPy.Streams import SolidStream

    path = "tests/Flowsheet/data/compound_database.json"
    w = [0.6, 0.4, 0.0, 0.0, 0.0]
    inv_mw_av = 0.6 / 100.0 + 0.4 / 50.0  # [mol/g]

    stream = SolidStream(path, mass_flow=2.0, mass_frac=list(w))

    res = []
    exp0 = 2.0 * 1000.0 * inv_mw_av  # 28 mol/s
    res.append(abs(float(stream.mole_flow) - exp0) / exp0)

    for mdot in (5.0, 0.75):  # [kg/s], asymmetric increase then decrease
        stream.mass_flow = mdot
        expected = mdot * 1000.0 * inv_mw_av
        res.append(abs(float(stream.mole_flow) - expected) / expected)
        res.append(abs(float(stream.mass_flow) - mdot) / mdot)

    return float(max(res))

```
</details>


## #177: High: [Phases] VaporPhase.getEnthalpy per-species branch joins on the wrong axis and returns cross-contaminated values

Category: shape_indexing · touched: `PharmaPy/Phases.py` · pre `71ef40544b` → post `fd85025dd0`


### i177_c1: For each species, vapor enthalpy relative to a liquid reference is its sensible-heat integral plus Watson latent heat when subcritical; a supercritical species has only the vapor sensible-heat integral. Mass-basis values convert as 1000/M_i.

**Statement.** With the reference state taken as liquid at T_ref, the per-species vapor enthalpy returned by VaporPhase.getEnthalpy(total_h=False) must equal, for each species i in its own position, the integral of cp_vapor (if T > Tc_i) or the integral of cp_liq plus the Watson latent heat (if T < Tc_i). Both bases are checked, along with unequal and equal supercritical/subcritical subset sizes.

$$
h_i(T)=\begin{cases}\int_{T_\mathrm{ref}}^{T}c_{p,i}^{V}\,dT' & T>T_{c,i}\\\int_{T_\mathrm{ref}}^{T}c_{p,i}^{L}\,dT'+\Delta h_{v,i}(T_{b,i})\left(\frac{T_{c,i}-T}{T_{c,i}-T_{b,i}}\right)^{0.38} & T<T_{c,i}\end{cases},\qquad \hat h_i=\frac{1000\,h_i}{M_i}
$$

**Symbols.** h_i: molar enthalpy of species i relative to liquid i at T_ref [J/mol]; hat h_i: the same on a mass basis [J/kg]; T: vapor temperature [K]; T_ref: reference temperature, 298.15 K; c_{p,i}^V, c_{p,i}^L: vapor and liquid molar heat capacities, cp = a + b T [J/mol/K]; T_{c,i}: critical temperature [K]; Delta h_{v,i}(T_{b,i}): latent heat at the tabulated reference temperature T_{b,i} [J/mol]; M_i: molar mass [g/mol]

**Assumptions.**
- Reference state is the pure liquid at T_ref, as the getEnthalpy docstring states
- A supercritical species is non-condensable: it carries vapor sensible heat only, with no latent term
- Latent heat of subcritical species follows the Watson correlation with exponent 0.38
- Ideal mixture: per-species enthalpy does not depend on composition
- Heat capacities are linear in T, so the integrals are evaluated analytically
- Output for a scalar temperature has exactly num_species entries in the original species order, either as (num_species,) or as (1, num_species)

**Code under test.** VaporPhase.getEnthalpy(total_h=False), including its supercritical/subcritical split and latent-heat addition, for mole and mass bases. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The expected species values are computed directly from the supplied heat-capacity coefficients and Watson expression, without calling the implementation to construct expectations. The fixtures include unequal and equal subset sizes, interleaved species ordering, and both bases. They compare each returned entry to its species-specific expected value, so both the concatenation failure and silent cross-contamination violate the check.

**Problems noted.**
- The scalar-only fixtures do not exercise the separate multiple-temperature axis limitation noted in the issue context.
- The check assumes the public result can be flattened to one value per species; it rejects unexpected shape as intended, but does not pin the accepted one-row versus one-dimensional representation.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1e+06); post: pass (1.64e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids, 5th ed. (Watson correlation); Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (enthalpy path via cp integration)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
import numpy as np

ISSUE = 177
KIND = "balance_closure"
STATEMENT = ("With the reference state taken as liquid at T_ref, the per-species vapor enthalpy returned by "
             "VaporPhase.getEnthalpy(total_h=False) must equal, for each species i in its own position, "
             "the integral of cp_vapor (if T > Tc_i) or the integral of cp_liq plus the Watson latent heat "
             "(if T < Tc_i). Both bases are checked, along with unequal and equal supercritical/subcritical "
             "subset sizes.")
EQUATION = (r"h_i(T)=\begin{cases}\int_{T_\mathrm{ref}}^{T}c_{p,i}^{V}\,dT' & T>T_{c,i}\\"
            r"\int_{T_\mathrm{ref}}^{T}c_{p,i}^{L}\,dT'+\Delta h_{v,i}(T_{b,i})"
            r"\left(\frac{T_{c,i}-T}{T_{c,i}-T_{b,i}}\right)^{0.38} & T<T_{c,i}\end{cases},\qquad "
            r"\hat h_i=\frac{1000\,h_i}{M_i}")
SYMBOLS = ("h_i: molar enthalpy of species i relative to liquid i at T_ref [J/mol]; hat h_i: the same on a mass "
           "basis [J/kg]; T: vapor temperature [K]; T_ref: reference temperature, 298.15 K; c_{p,i}^V, "
           "c_{p,i}^L: vapor and liquid molar heat capacities, cp = a + b T [J/mol/K]; T_{c,i}: critical "
           "temperature [K]; Delta h_{v,i}(T_{b,i}): latent heat at the tabulated reference temperature "
           "T_{b,i} [J/mol]; M_i: molar mass [g/mol]")
ASSUMPTIONS = [
    "Reference state is the pure liquid at T_ref, as the getEnthalpy docstring states",
    "A supercritical species is non-condensable: it carries vapor sensible heat only, with no latent term",
    "Latent heat of subcritical species follows the Watson correlation with exponent 0.38",
    "Ideal mixture: per-species enthalpy does not depend on composition",
    "Heat capacities are linear in T, so the integrals are evaluated analytically",
    "Output for a scalar temperature has exactly num_species entries in the original species order, "
    "either as (num_species,) or as (1, num_species)",
]
REFERENCE = ("Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids, 5th ed. (Watson correlation); "
             "Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (enthalpy path via cp integration)")
# All quantities are closed-form algebra in double precision (values ~1e4-1e5 J/mol);
# round-off is ~1e-12 relative, so 1e-8 cleanly separates noise from any misplacement/mixing.
TOLERANCE = 1e-8

_DB = "tests/Flowsheet/data/compound_database.json"
_TREF = 298.15


def _make(spec):
    from PharmaPy.Phases import VaporPhase
    ph = VaporPhase(_DB, temp=300.0, moles=1.0, mole_frac=np.full(5, 0.2),
                    check_input=False, verbose=False)
    n = len(spec["mw"])
    ph.mw = np.asarray(spec["mw"], float)
    ph.t_crit = np.asarray(spec["tc"], float)
    ph.cp_liq = np.asarray(spec["cpl"], float).reshape(n, -1)
    ph.cp_vapor = np.asarray(spec["cpv"], float).reshape(n, -1)
    ph.delta_hvap = np.asarray(spec["dh"], float)
    ph.tref_hvap = np.asarray(spec["trh"], float)
    ph.name_species = ["s%d" % i for i in range(n)]
    ph.num_species = n
    x = np.full(n, 1.0 / n)
    ph.mole_frac = x
    ph.mass_frac = x * ph.mw / np.dot(x, ph.mw)
    return ph


def _expected_mole(spec, T):
    out = []
    for i in range(len(spec["mw"])):
        tc = spec["tc"][i]
        if T > tc:
            a, b = spec["cpv"][i]
            h = a * (T - _TREF) + 0.5 * b * (T**2 - _TREF**2)
        else:
            a, b = spec["cpl"][i]
            h = a * (T - _TREF) + 0.5 * b * (T**2 - _TREF**2)
            h += spec["dh"][i] * ((tc - T) / (tc - spec["trh"][i]))**0.38
        out.append(h)
    return np.array(out)


_CASES = [
    # unequal subsets: 1 supercritical (in the middle), 2 subcritical
    (dict(mw=[18.0, 28.0, 100.0], tc=[650.0, 126.2, 700.0],
          cpl=[[75.0, 0.01], [55.0, 0.0], [150.0, 0.05]],
          cpv=[[33.0, 0.005], [29.0, 0.002], [80.0, 0.1]],
          dh=[40000.0, 5600.0, 60000.0], trh=[350.0, 77.0, 350.0]), 660.0),
    # equal subsets of size 1 (issue fixture; silent-corruption path)
    (dict(mw=[18.0, 100.0], tc=[650.0, 700.0],
          cpl=[[75.0, 0.0], [150.0, 0.0]], cpv=[[35.0, 0.0], [80.0, 0.0]],
          dh=[40000.0, 60000.0], trh=[350.0, 350.0]), 660.0),
    # equal subsets of size 2, interleaved
    (dict(mw=[28.0, 18.0, 32.0, 100.0], tc=[126.2, 650.0, 154.6, 700.0],
          cpl=[[55.0, 0.0], [75.0, 0.01], [53.0, 0.0], [150.0, 0.05]],
          cpv=[[29.0, 0.002], [33.0, 0.005], [29.5, 0.003], [80.0, 0.1]],
          dh=[5600.0, 40000.0, 6800.0, 60000.0], trh=[77.0, 350.0, 90.0, 350.0]), 500.0),
]


def residual() -> float:
    worst = 0.0
    for spec, T in _CASES:
        n = len(spec["mw"])
        mw = np.asarray(spec["mw"], float)
        h_mole = _expected_mole(spec, T)
        expected = {"mole": h_mole, "mass": h_mole * 1000.0 / mw}
        for basis in ("mole", "mass"):
            ph = _make(spec)
            try:
                out = ph.getEnthalpy(temp=T, temp_ref=_TREF, mole_frac=np.full(n, 1.0 / n),
                                     total_h=False, basis=basis)
            except Exception:
                return 1e6
            out = np.asarray(out, dtype=float)
            if out.size != n:
                return 1e6
            out = out.reshape(n)
            exp = expected[basis]
            rel = np.max(np.abs(out - exp) / np.maximum(np.abs(exp), 1e-12))
            worst = max(worst, float(rel))
    return worst

```
</details>


### i177_c2: For an ideal mixture, mixture enthalpy is the fraction-weighted sum of component enthalpies on the corresponding basis.

**Statement.** For an ideal vapor mixture, the total specific enthalpy (total_h=True) must equal the fraction-weighted sum of the per-species enthalpies (total_h=False): mole fractions on a molar basis, mass fractions on a mass basis.

$$
h_{\mathrm{mix}}=\sum_i x_i\,h_i\ \ (\text{mole}),\qquad \hat h_{\mathrm{mix}}=\sum_i w_i\,\hat h_i\ \ (\text{mass})
$$

**Symbols.** h_mix: mixture molar enthalpy [J/mol]; hat h_mix: mixture specific enthalpy [J/kg]; h_i, hat h_i: per-species enthalpy on the molar [J/mol] and mass [J/kg] basis; x_i: mole fraction [-]; w_i: mass fraction [-]

**Assumptions.**
- Ideal mixture: no excess enthalpy, so the mixture enthalpy is the fraction-weighted sum of species enthalpies
- Both the total_h=True and the total_h=False outputs use the same reference state and the same supercritical/subcritical classification at T
- For a scalar temperature, the per-species output has exactly num_species entries in the original species order
- Non-equimolar compositions are used so that a species-order error changes the weighted sum

**Code under test.** VaporPhase.getEnthalpy(total_h=True) and VaporPhase.getEnthalpy(total_h=False), including the supercritical split, for scalar temperatures and both bases. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The weighted-sum closure is the ideal-mixture enthalpy law. Its per-species side exercises the broken branch, while the total enthalpy call provides the independently accumulated mixture value. The test cases activate the split with unequal and equal subset sizes and use non-equimolar mixtures. The relation is not tautological: the two calls take distinct aggregation paths.

**Problems noted.**
- The check uses the implementation's own per-species and total outputs, as appropriate for this balance relation, so it does not independently verify the absolute component enthalpies.
- It exercises scalar temperatures only and does not test the multiple-temperature contract.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1e+06); post: pass (2.03e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (ideal-solution property relations)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
import numpy as np

ISSUE = 177
KIND = "balance_closure"
STATEMENT = ("For an ideal vapor mixture, the total specific enthalpy (total_h=True) must equal the "
             "fraction-weighted sum of the per-species enthalpies (total_h=False): mole fractions on a "
             "molar basis, mass fractions on a mass basis.")
EQUATION = (r"h_{\mathrm{mix}}=\sum_i x_i\,h_i\ \ (\text{mole}),\qquad "
            r"\hat h_{\mathrm{mix}}=\sum_i w_i\,\hat h_i\ \ (\text{mass})")
SYMBOLS = ("h_mix: mixture molar enthalpy [J/mol]; hat h_mix: mixture specific enthalpy [J/kg]; "
           "h_i, hat h_i: per-species enthalpy on the molar [J/mol] and mass [J/kg] basis; "
           "x_i: mole fraction [-]; w_i: mass fraction [-]")
ASSUMPTIONS = [
    "Ideal mixture: no excess enthalpy, so the mixture enthalpy is the fraction-weighted sum of species enthalpies",
    "Both the total_h=True and the total_h=False outputs use the same reference state and the same "
    "supercritical/subcritical classification at T",
    "For a scalar temperature, the per-species output has exactly num_species entries in the original species order",
    "Non-equimolar compositions are used so that a species-order error changes the weighted sum",
]
REFERENCE = "Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (ideal-solution property relations)"
# Pure algebraic identity on O(1e4-1e6) values; double-precision round-off ~1e-13 relative.
TOLERANCE = 1e-8

_DB = "tests/Flowsheet/data/compound_database.json"
_TREF = 298.15


def _make(spec):
    from PharmaPy.Phases import VaporPhase
    ph = VaporPhase(_DB, temp=300.0, moles=1.0, mole_frac=np.full(5, 0.2),
                    check_input=False, verbose=False)
    n = len(spec["mw"])
    ph.mw = np.asarray(spec["mw"], float)
    ph.t_crit = np.asarray(spec["tc"], float)
    ph.cp_liq = np.asarray(spec["cpl"], float).reshape(n, -1)
    ph.cp_vapor = np.asarray(spec["cpv"], float).reshape(n, -1)
    ph.delta_hvap = np.asarray(spec["dh"], float)
    ph.tref_hvap = np.asarray(spec["trh"], float)
    ph.name_species = ["s%d" % i for i in range(n)]
    ph.num_species = n
    x = np.asarray(spec["x"], float)
    ph.mole_frac = x
    ph.mass_frac = x * ph.mw / np.dot(x, ph.mw)
    return ph


_CASES = [
    (dict(mw=[18.0, 28.0, 100.0], tc=[650.0, 126.2, 700.0],
          cpl=[[75.0, 0.01], [55.0, 0.0], [150.0, 0.05]],
          cpv=[[33.0, 0.005], [29.0, 0.002], [80.0, 0.1]],
          dh=[40000.0, 5600.0, 60000.0], trh=[350.0, 77.0, 350.0],
          x=[0.2, 0.7, 0.1]), 660.0),
    (dict(mw=[18.0, 100.0], tc=[650.0, 700.0],
          cpl=[[75.0, 0.0], [150.0, 0.0]], cpv=[[35.0, 0.0], [80.0, 0.0]],
          dh=[40000.0, 60000.0], trh=[350.0, 350.0], x=[0.3, 0.7]), 660.0),
    (dict(mw=[28.0, 18.0, 32.0, 100.0], tc=[126.2, 650.0, 154.6, 700.0],
          cpl=[[55.0, 0.0], [75.0, 0.01], [53.0, 0.0], [150.0, 0.05]],
          cpv=[[29.0, 0.002], [33.0, 0.005], [29.5, 0.003], [80.0, 0.1]],
          dh=[5600.0, 40000.0, 6800.0, 60000.0], trh=[77.0, 350.0, 90.0, 350.0],
          x=[0.5, 0.2, 0.15, 0.15]), 500.0),
]


def residual() -> float:
    worst = 0.0
    for spec, T in _CASES:
        n = len(spec["mw"])
        x = np.asarray(spec["x"], float)
        mw = np.asarray(spec["mw"], float)
        w = x * mw / np.dot(x, mw)
        for basis, frac in (("mole", x), ("mass", w)):
            ph = _make(spec)
            try:
                h_tot = ph.getEnthalpy(temp=T, temp_ref=_TREF, mole_frac=x.copy(),
                                       total_h=True, basis=basis)
                ph2 = _make(spec)
                h_sp = ph2.getEnthalpy(temp=T, temp_ref=_TREF, mole_frac=x.copy(),
                                       total_h=False, basis=basis)
            except Exception:
                return 1e6
            h_tot = np.asarray(h_tot, dtype=float)
            h_sp = np.asarray(h_sp, dtype=float)
            if h_tot.size != 1 or h_sp.size != n:
                return 1e6
            h_tot = float(h_tot.reshape(-1)[0])
            weighted = float(np.dot(frac, h_sp.reshape(n)))
            rel = abs(weighted - h_tot) / max(abs(h_tot), 1e-12)
            worst = max(worst, rel)
    return worst

```
</details>


### i177_c3: In the ideal-mixture model, a component's enthalpy at fixed temperature and reference state is independent of which other species are present.

**Statement.** In an ideal vapor mixture, the per-species enthalpy of species i must not depend on which other species are present. Each entry of getEnthalpy(total_h=False) for the mixture must equal the enthalpy of a phase made only of species i, at the same T and on the same basis.

$$
h_i^{\mathrm{mix}}(T;\{1..N\})=h_i^{\mathrm{pure}}(T;\{i\})\quad\forall i
$$

**Symbols.** h_i^mix: entry i of the per-species enthalpy for the N-species mixture [J/mol or J/kg]; h_i^pure: per-species enthalpy from a phase that contains only species i, with identical properties [J/mol or J/kg]; T: temperature [K]

**Assumptions.**
- Ideal mixture: species enthalpies are pure-component properties, independent of the companion species
- A species' supercritical/subcritical classification depends only on its own T_c and T
- Reference state is the pure liquid at T_ref = 298.15 K in both evaluations
- For a scalar temperature, the per-species output has exactly num_species entries in the original species order

**Code under test.** VaporPhase.getEnthalpy(total_h=False), comparing a multicomponent phase with single-component phases for each species, on both bases. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-08 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. This is a valid metamorphic relation for the ideal-mixture model. The pure and mixture evaluations use related but distinct inputs, and the broken species join can make the mixture entry differ from the corresponding pure-component result or raise. The fixtures cover both equal and unequal subset sizes and nontrivial species ordering.

**Problems noted.**
- Both sides use the function under test, so this relation checks composition independence and ordering but does not independently validate the absolute enthalpy values.
- The fixtures use scalar temperatures only and do not address the multiple-temperature axis limitation. 

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (1e+06); post: pass (1.64e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (ideal-solution model)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
import numpy as np

ISSUE = 177
KIND = "metamorphic"
STATEMENT = ("In an ideal vapor mixture, the per-species enthalpy of species i must not depend on which other "
             "species are present. Each entry of getEnthalpy(total_h=False) for the mixture must equal the "
             "enthalpy of a phase made only of species i, at the same T and on the same basis.")
EQUATION = r"h_i^{\mathrm{mix}}(T;\{1..N\})=h_i^{\mathrm{pure}}(T;\{i\})\quad\forall i"
SYMBOLS = ("h_i^mix: entry i of the per-species enthalpy for the N-species mixture [J/mol or J/kg]; "
           "h_i^pure: per-species enthalpy from a phase that contains only species i, with identical "
           "properties [J/mol or J/kg]; T: temperature [K]")
ASSUMPTIONS = [
    "Ideal mixture: species enthalpies are pure-component properties, independent of the companion species",
    "A species' supercritical/subcritical classification depends only on its own T_c and T",
    "Reference state is the pure liquid at T_ref = 298.15 K in both evaluations",
    "For a scalar temperature, the per-species output has exactly num_species entries in the original species order",
]
REFERENCE = "Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (ideal-solution model)"
# The two evaluations are the same closed-form algebra on different array layouts; round-off ~1e-13 relative.
TOLERANCE = 1e-8

_DB = "tests/Flowsheet/data/compound_database.json"
_TREF = 298.15


def _make(spec, sel):
    from PharmaPy.Phases import VaporPhase
    ph = VaporPhase(_DB, temp=300.0, moles=1.0, mole_frac=np.full(5, 0.2),
                    check_input=False, verbose=False)
    sel = list(sel)
    n = len(sel)
    pick = lambda key: np.asarray(spec[key], float)[sel]
    ph.mw = pick("mw")
    ph.t_crit = pick("tc")
    ph.cp_liq = pick("cpl").reshape(n, -1)
    ph.cp_vapor = pick("cpv").reshape(n, -1)
    ph.delta_hvap = pick("dh")
    ph.tref_hvap = pick("trh")
    ph.name_species = ["s%d" % i for i in sel]
    ph.num_species = n
    x = np.full(n, 1.0 / n)
    ph.mole_frac = x
    ph.mass_frac = x * ph.mw / np.dot(x, ph.mw)
    return ph


def _per_species(spec, sel, T, basis):
    n = len(sel)
    ph = _make(spec, sel)
    out = ph.getEnthalpy(temp=T, temp_ref=_TREF, mole_frac=np.full(n, 1.0 / n),
                         total_h=False, basis=basis)
    out = np.asarray(out, dtype=float)
    if out.size != n:
        return None
    return out.reshape(n)


_CASES = [
    (dict(mw=[18.0, 28.0, 100.0], tc=[650.0, 126.2, 700.0],
          cpl=[[75.0, 0.01], [55.0, 0.0], [150.0, 0.05]],
          cpv=[[33.0, 0.005], [29.0, 0.002], [80.0, 0.1]],
          dh=[40000.0, 5600.0, 60000.0], trh=[350.0, 77.0, 350.0]), 660.0),
    (dict(mw=[18.0, 100.0], tc=[650.0, 700.0],
          cpl=[[75.0, 0.0], [150.0, 0.0]], cpv=[[35.0, 0.0], [80.0, 0.0]],
          dh=[40000.0, 60000.0], trh=[350.0, 350.0]), 660.0),
    (dict(mw=[28.0, 18.0, 32.0, 100.0], tc=[126.2, 650.0, 154.6, 700.0],
          cpl=[[55.0, 0.0], [75.0, 0.01], [53.0, 0.0], [150.0, 0.05]],
          cpv=[[29.0, 0.002], [33.0, 0.005], [29.5, 0.003], [80.0, 0.1]],
          dh=[5600.0, 40000.0, 6800.0, 60000.0], trh=[77.0, 350.0, 90.0, 350.0]), 500.0),
]


def residual() -> float:
    worst = 0.0
    for spec, T in _CASES:
        n = len(spec["mw"])
        for basis in ("mole", "mass"):
            try:
                mix = _per_species(spec, range(n), T, basis)
            except Exception:
                return 1e6
            if mix is None:
                return 1e6
            for i in range(n):
                try:
                    pure = _per_species(spec, [i], T, basis)
                except Exception:
                    return 1e6
                if pure is None:
                    return 1e6
                ref = pure[0]
                rel = abs(mix[i] - ref) / max(abs(ref), 1e-12)
                worst = max(worst, float(rel))
    return worst

```
</details>


## #269: [Phases] Remove shape-factor dependence from number-to-volume distribution fractions

Category: basis · touched: `PharmaPy/Phases.py` · pre `4c3c888195` → post `79967e86b2`


### i269_c1: For a uniform grid with zero number density at both endpoints, each bin’s volume fraction is proportional to its number density times its size cubed; a common shape factor cancels. In this fixture the bin sum also equals the trapezoidal third moment, so the fractions sum to one.

**Statement.** The volume fraction of each size bin in a number-to-volume conversion is that bin's crystal volume (kv * L_i^3 * n_i * dL) divided by the total solid volume (kv * mu_3). kv cancels, so for every physically meaningful kv the fractions match ones computed independently from bin volumes and sum to 1.

$$
\phi_i = \frac{k_v L_i^3 n_i \Delta L}{\sum_j k_v L_j^3 n_j \Delta L} = \frac{L_i^3 n_i}{\sum_j L_j^3 n_j},\qquad \sum_i \phi_i = 1
$$

**Symbols.** phi_i: volume fraction of solid in bin i [-]; k_v: volumetric shape factor [-]; L_i: crystal size at node i [um]; n_i: number density [#/um]; Delta L: uniform bin width [um]; mu_3 = int n L^3 dL: third moment [m^3]

**Assumptions.**
- A crystal of size L has volume k_v L^3, and k_v is the same for every size
- The grid is uniform and the number density is zero at both endpoints, so the bin sum equals the trapezoidal third moment
- Volume fractions are taken relative to the total solid volume k_v * mu_3

**Code under test.** Calls `SolidPhase.convert_distribution(num_distr=solid.distrib)` across a meaningful positive `kv` sweep and compares the result to independently formed relative bin-volume weights. (exercises the change: yes)

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. The expected weights are built independently from the fixture’s node sizes and number densities. With the stated uniform-grid and zero-endpoint assumptions, the common bin width cancels and the trapezoidal third moment matches the sum of the bin-volume weights. The check exercises the reported shape-factor defect directly.

**Problems noted.**
- The sum-to-one claim depends on the stated grid and endpoint assumptions; it should not be generalized to arbitrary or nonuniform grids.
- The listed moment units omit the size-unit conversion, but that does not affect this dimensionless ratio.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.9); post: pass (1.21e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes, 2nd ed. (Academic Press, 1988), moment/volume-distribution relations

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 1
ISSUE = 269
KIND = "dimensional"
STATEMENT = ("The volume fraction of each size bin in a number-to-volume conversion is that bin's crystal volume "
             "(kv * L_i^3 * n_i * dL) divided by the total solid volume (kv * mu_3). kv cancels, so for every "
             "physically meaningful kv the fractions match ones computed independently from bin volumes and sum to 1.")
EQUATION = r"\phi_i = \frac{k_v L_i^3 n_i \Delta L}{\sum_j k_v L_j^3 n_j \Delta L} = \frac{L_i^3 n_i}{\sum_j L_j^3 n_j},\qquad \sum_i \phi_i = 1"
SYMBOLS = ("phi_i: volume fraction of solid in bin i [-]; k_v: volumetric shape factor [-]; "
           "L_i: crystal size at node i [um]; n_i: number density [#/um]; Delta L: uniform bin width [um]; "
           "mu_3 = int n L^3 dL: third moment [m^3]")
ASSUMPTIONS = [
    "A crystal of size L has volume k_v L^3, and k_v is the same for every size",
    "The grid is uniform and the number density is zero at both endpoints, so the bin sum equals the trapezoidal third moment",
    "Volume fractions are taken relative to the total solid volume k_v * mu_3",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes, 2nd ed. (Academic Press, 1988), moment/volume-distribution relations"
# Purely algebraic check, so only floating-point round-off (~1e-15) should remain. The bug shifts results by a factor of kv (O(1)).
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    x = np.array([0., 50., 100., 150., 200.])        # [um], uniform
    n = np.array([0., 4e6, 1e6, 2e5, 0.])            # [#/um], zero endpoints
    # Independent bin volumes (kv cancels; any common factor cancels)
    vbin = x**3 * n                                   # proportional to kv*L^3*n*dL
    expected = vbin / vbin.sum()

    worst = 0.0
    for kv in (0.1, 0.3, np.pi / 6, 0.7, 1.0):
        solid = SolidPhase('tests/Flowsheet/data/compound_database.json',
                           mass_frac=[1, 0, 0, 0, 0], kv=kv,
                           x_distrib=x.copy(), distrib=n.copy())
        frac = np.asarray(solid.convert_distribution(num_distr=solid.distrib),
                          dtype=float)
        worst = max(worst, float(np.max(np.abs(frac - expected))) / max(expected.max(), 1e-300))
        worst = max(worst, abs(float(frac.sum()) - 1.0))
    return worst

```
</details>


### i269_c2: For fixed size grid, number distribution, and bin widths, multiplying every particle volume by the same positive shape factor cannot change normalized volume fractions. This invariance does not require the discretized fractions to sum exactly to one.

**Statement.** Changing the volumetric shape factor kv while keeping the number distribution and grid fixed scales every crystal volume and the total solid volume by the same factor, so the volume-fraction distribution must not change. This holds on a nonuniform geometric grid as well, whatever quadrature the normalization uses.

$$
\phi_i(k_v) = \phi_i(k_v^{\mathrm{ref}})\quad \forall i,\ \forall k_v>0
$$

**Symbols.** phi_i(k_v): volume fraction of bin i returned for shape factor k_v [-]; k_v^{ref} = 1: reference shape factor [-]

**Assumptions.**
- Particle volume is k_v L^3 with a single size-independent k_v
- The number distribution, grid and bin widths do not depend on k_v
- Bin volumes and total volume share the same k_v, so k_v is a common factor in numerator and denominator (any quadrature-based normalization is independent of k_v)

**Code under test.** Calls the conversion on the same geometric grid and number distribution for several values of `kv`, then compares each output with the `kv=1` output. (exercises the change: yes)

**Kind** metamorphic; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **correct**, high confidence. This is a valid metamorphic check: the related inputs differ only in `kv`, while physics requires the normalized bin fractions to remain unchanged. It catches the current extra shape-factor dependence without assuming that the grid’s bin sum and moment quadrature agree or that the returned fractions sum to one.

**Problems noted.**
- It checks shape-factor invariance only; it does not test normalization or resolve the separate bin-sum versus trapezoidal-moment discrepancy.
- The equation assumes the conversion denominator is the physical total solid volume, including the common shape factor.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.9); post: pass (3.29e-16).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes, 2nd ed. (Academic Press, 1988), definition of volume shape factor

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 2
ISSUE = 269
KIND = "metamorphic"
STATEMENT = ("Changing the volumetric shape factor kv while keeping the number distribution and grid fixed scales "
             "every crystal volume and the total solid volume by the same factor, so the volume-fraction "
             "distribution must not change. This holds on a nonuniform geometric grid as well, whatever quadrature "
             "the normalization uses.")
EQUATION = r"\phi_i(k_v) = \phi_i(k_v^{\mathrm{ref}})\quad \forall i,\ \forall k_v>0"
SYMBOLS = ("phi_i(k_v): volume fraction of bin i returned for shape factor k_v [-]; "
           "k_v^{ref} = 1: reference shape factor [-]")
ASSUMPTIONS = [
    "Particle volume is k_v L^3 with a single size-independent k_v",
    "The number distribution, grid and bin widths do not depend on k_v",
    "Bin volumes and total volume share the same k_v, so k_v is a common factor in numerator and denominator (any quadrature-based normalization is independent of k_v)",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes, 2nd ed. (Academic Press, 1988), definition of volume shape factor"
# Algebraic ratio of identical computations apart from the kv scalar, so only round-off (~1e-15) should remain. The bug gives relative deviations of |kv-1| (up to 0.9).
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    x = 10.0 * 1.5 ** np.arange(8)                                  # [um], geometric grid
    n = np.array([1e5, 8e5, 2e6, 1.5e6, 6e5, 2e5, 5e4, 1e4])        # [#/um]

    def fractions(kv):
        solid = SolidPhase('tests/Flowsheet/data/compound_database.json',
                           mass_frac=[1, 0, 0, 0, 0], kv=kv,
                           x_distrib=x.copy(), distrib=n.copy())
        return np.asarray(solid.convert_distribution(num_distr=solid.distrib),
                          dtype=float)

    ref = fractions(1.0)
    scale = max(float(np.max(np.abs(ref))), 1e-300)
    worst = 0.0
    for kv in (0.1, 0.25, np.pi / 6, 0.8):
        f = fractions(kv)
        worst = max(worst, float(np.max(np.abs(f - ref))) / scale)
    return worst

```
</details>


### i269_c3: With a uniform grid, zero endpoint weights, one mixture density, and matching bin-sum and trapezoidal quadrature, converting volume weights to number density and back should recover the normalized volume weights.

**Statement.** Converting volume-fraction bin weights to a number density for a given solid mass and density, then back to volume fractions, must return the original normalized weights. Volume is conserved through the round trip when the bin sum and the trapezoidal moment quadrature agree.

$$
n_i = \frac{M w_i}{\rho\,k_v L_i^3 \Delta L},\quad \phi_i = \frac{k_v L_i^3 n_i \Delta L}{k_v \int n L^3 dL} = \frac{w_i}{\sum_j w_j}
$$

**Symbols.** w_i: input volume-fraction bin weights [-]; M: solid mass [kg]; rho: solid density [kg/m^3]; k_v: volumetric shape factor [-]; L_i: node size [um]; Delta L: uniform bin width [um]; n_i: number density [#/um]; phi_i: recovered volume fraction [-]

**Assumptions.**
- Uniform grid that starts at a positive size, with zero weights at both endpoints, so the trapezoidal third moment equals the bin sum
- A single mixture density applies to every bin, so mass fractions equal volume fractions
- Particle volume k_v L^3 with size-independent k_v
- With mass > 0, the constructor turns the weights into a number density (the vol_perc basis)

**Code under test.** Constructs `SolidPhase` with positive mass and `distrib=w`, reads the resulting number distribution, then calls `convert_distribution` and compares against the original weights. (exercises the change: yes)

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Reviewer** (codex:gpt-6-luna): **wrong**, high confidence. The intended round trip is physically valid under the stated fixture assumptions, and the test exercises both the constructor conversion and the touched conversion method. However, the candidate’s defining number-density equation is dimensionally inconsistent with its stated units: it uses \(L_i\) in micrometers and returns \(n_i\) in number per micrometer without the required size-unit conversion factor. The implementation includes a `1e18` conversion factor, but the candidate equation does not.

**Problems noted.**
- The equation omits the \(10^{18}\) conversion needed when \(L_i\) and \(\Delta L\) are in micrometers while mass and density are SI; as written, its units do not yield number per micrometer.
- The round trip covers a uniform grid only; it does not address the requested nonuniform-grid quadrature mismatch.

**Execution.** **detects** (violated before the fix, holds after). Pre: violation (0.7); post: pass (6.94e-17).

**Human gate.** _undecided_ · **Author label.** _unlabeled_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes, 2nd ed. (Academic Press, 1988), number/volume distribution relations

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-issue model=opus
# candidate: 3
ISSUE = 269
KIND = "balance_closure"
STATEMENT = ("Converting volume-fraction bin weights to a number density for a given solid mass and density, then "
             "back to volume fractions, must return the original normalized weights. Volume is conserved through "
             "the round trip when the bin sum and the trapezoidal moment quadrature agree.")
EQUATION = r"n_i = \frac{M w_i}{\rho\,k_v L_i^3 \Delta L},\quad \phi_i = \frac{k_v L_i^3 n_i \Delta L}{k_v \int n L^3 dL} = \frac{w_i}{\sum_j w_j}"
SYMBOLS = ("w_i: input volume-fraction bin weights [-]; M: solid mass [kg]; rho: solid density [kg/m^3]; "
           "k_v: volumetric shape factor [-]; L_i: node size [um]; Delta L: uniform bin width [um]; "
           "n_i: number density [#/um]; phi_i: recovered volume fraction [-]")
ASSUMPTIONS = [
    "Uniform grid that starts at a positive size, with zero weights at both endpoints, so the trapezoidal third moment equals the bin sum",
    "A single mixture density applies to every bin, so mass fractions equal volume fractions",
    "Particle volume k_v L^3 with size-independent k_v",
    "With mass > 0, the constructor turns the weights into a number density (the vol_perc basis)",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes, 2nd ed. (Academic Press, 1988), number/volume distribution relations"
# Algebraic round trip; the only error is round-off from the 1e18/1e-18 unit factors (~1e-14). The bug returns kv*w (error 1-kv ≈ 0.48 for spheres).
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    x = np.array([20., 40., 60., 80., 100., 120.])      # [um], uniform, positive
    w = np.array([0., 0.1, 0.4, 0.3, 0.2, 0.])          # [-], zero endpoints
    expected = w / w.sum()

    worst = 0.0
    for kv in (np.pi / 6, 0.3):
        solid = SolidPhase('tests/Flowsheet/data/compound_database.json',
                           mass=1e-3, mass_frac=[1, 0, 0, 0, 0], kv=kv,
                           x_distrib=x.copy(), distrib=w.copy())
        num = np.asarray(solid.distrib, dtype=float)    # [#/um]
        frac = np.asarray(solid.convert_distribution(num_distr=num), dtype=float)
        worst = max(worst, float(np.max(np.abs(frac - expected))) / max(expected.max(), 1e-300))
    return worst

```
</details>
