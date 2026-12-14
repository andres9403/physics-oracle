# Gate report: run `full-noissue`

Candidates proposed by claude-haiku-5-5, claude-opus-5-5 (without issue text). Decide for each candidate whether to **keep** it (a correct physical law, correctly checked) or **drop** it (wrong, convention-dependent, or unable to fail). Record decisions in `results/full-noissue_gate.csv` (column `decision`: keep / drop; optional `reason`) and note your total time. Execution results and the automatic reviewer's verdicts are deliberately hidden. For candidates that do not declare their own equation, the equation and symbols shown were transcribed by the reviewer pass; its summaries, assumptions and references are omitted because they can carry its judgment.

| Candidate | Law | Decision |
|---|---|---|
| i18_c1.py | For an ideal mixture with the stated liquid reference state, vapor enthalpy on a mass basis equals molar enthalpy divided by mixture molar mass; molar enthalpy is the mole-fraction-weighted sum of sensible and vaporization enthalpies. | — |
| i18_c2.py | With the model's ideal volume-additive liquid density rule, mass, moles, volume, fractions, and concentrations must describe the same species inventories. | — |
| i18_c3.py | The solid mass represented by a number distribution equals the mixture solid density times particle shape factor times its third size moment. | — |
| i20_c1.py | With equal gas and condensed-phase temperatures and no heat loss, evaporation removes latent heat from the condensed phase. | — |
| i20_c2.py | For gas convection with fixed velocity, heat capacities, gas volume fraction, and temperature profile, scaling gas density scales both stored thermal energy and convective heat flux equally, leaving the convection-only temperature derivative unchanged. | — |
| i20_c3.py | For an evaporating liquid mixture with no liquid flow, each species' liquid inventory decreases at its evaporation rate, and normalized liquid mass fractions have derivatives summing to zero. | — |
| i21_c1.py | With the gas state, density, velocity, and other conditions fixed, a mass-fraction balance depends on each drying source through its mass rate r_i M_i. Changing molar rates and molar masses while preserving those products preserves the gas derivative. The saturation derivative also remains unchanged. | — |
| i21_c2.py | For two gas species with equal mass fractions and equal mass drying rates in the same node, their source contributions to the mass-fraction derivatives are equal. With no convection, the shared saturation correction is also equal for the two species. | — |
| i21_c3.py | The liquid species inventory per bed volume is ερ_l S x_i. Its time derivative equals minus the species mass drying rate; summing over the liquid species gives the saturation balance. | — |
| i22_c1.py | For a mass-balanced stoichiometric reaction network, the molar-mass-weighted sum of species production rates is zero. | — |
| i22_c2.py | At equilibrium, the forward and reverse mass-action rates are equal. A van't Hoff temperature dependence follows for a thermodynamic equilibrium constant when reaction enthalpy is constant. | — |
| i22_c3.py | The species-rate Jacobian with respect to concentrations equals the derivative of the species-rate function; for this bilinear mass-action rate, central differences have no truncation error in exact arithmetic. | — |
| i24_c1.py | For the stated adiabatic, no-heat-transfer case, evaporation removes latent heat from the condensed phase, so its sensible enthalpy rate is the negative of the evaporated mass rate times latent heat. | — |
| i24_c2.py | With fixed liquid density and no liquid flux, the liquid inventory and each volatile-component inventory decrease at their respective drying rates. If liquid mass fractions initially sum to one, their derivative sum is zero. | — |
| i24_c3.py | With zero evaporation, convection, and heat loss, interphase heat transfer is an equal and opposite energy source for the condensed phase and sink for the gas. At fixed gas holdup, the gas storage term uses constant-volume heat capacity. | — |
| i25_c1.py | For a well-mixed, adiabatic liquid holdup with inlet composition equal to tank composition and no outlet, the mass-basis enthalpy balance gives the stated temperature rate. | — |
| i25_c2.py | In a nonreactive semibatch holdup with no outlet, each species accumulates at its inlet mass flow; normalized inlet and tank mass fractions imply that their derivatives sum to zero. | — |
| i25_c3.py | Adiabatic batch mixing without reaction or phase change conserves total mass, each species’ mass, and total enthalpy. | — |
| i29_c1.py | Conservation of liquid in the reduced cake: the integrated saturation rate equals the negative outlet flux; for uniform reduced saturation and a linear gas-pressure profile, Darcy flux is independent of axial position and cell count. | — |
| i29_c2.py | For the stated uniform-saturation, constant-flux case, species concentration is advected at the interstitial velocity corresponding to the liquid flux, and a linear concentration profile has a constant interior rate of change. | — |
| i29_c3.py | For constant-pressure cake filtration with series cake and medium resistance, the filtrate mass rate follows the Ruth/Darcy relation. With no other liquid source or sink, filtrate gain equals liquid-holdup loss. | — |
| i30_c1.py | For a stage with constant phase holdups and flows, each component’s accumulation equals its net convective inflow; differentiating the Murphree relation gives the corresponding heavy-phase composition rate. | — |
| i30_c2.py | For an adiabatic stage with constant flows, the internal-energy inventory rate equals the net enthalpy flow. The model’s inventory constraint relates that inventory to phase holdups and molar enthalpies. | — |
| i30_c3.py | At steady state, each component’s net convective flow into every stage is zero. For ideal stages with constant distribution coefficients, the component equations form a linear counter-current cascade. | — |
| i46_c1.py | For a semibatch crystallizer with no outlet, each liquid species inventory plus target crystals accumulates at the feed rate; total liquid-plus-crystal mass accumulation equals total feed mass. | — |
| i46_c2.py | For a well-mixed MSMPR at fixed slurry volume, the rate of change of each species inventory per slurry volume equals inlet minus outlet species flow, with crystals contributing to the target inventory. | — |
| i46_c3.py | With no crystallization or stream flow, wall heat transfer is U A (T−T_j); the tank loses that heat and the jacket gains it, with each temperature rate divided by that vessel's heat capacity. | — |
| i47_c1.py | For a closed batch, the liquid inventory of each species changes only by transfer into the crystals. For pure target crystals, that transfer is the target species’ crystal mass formation rate. | — |
| i47_c2.py | For a well-mixed semibatch vessel receiving slurry, liquid-species inventory changes by liquid feed minus crystallization of the target. Crystal formation in the vessel excludes the solid crystals carried in with the feed. | — |
| i47_c3.py | For a well-mixed batch with unchanged intensive state, scaling liquid volume and total crystal moments by k scales extensive rates by k and leaves intensive rates unchanged, provided kinetics and energy terms are extensive in vessel inventory. | — |
| i50_c1.py | For an ideal additive-volume liquid mixture, each species' mole inventory follows from its mass, while total volume follows from the mass-weighted specific volumes. Mole fractions follow from the species mole amounts. | — |
| i50_c2.py | The code's vapor enthalpy model uses liquid sensible enthalpy referenced to T_ref plus latent heat, and computes ideal-mixture enthalpy as a composition-weighted sum. Mass and molar specific enthalpy are related by the mixture-average molar mass. | — |
| i50_c3.py | For particles with volume k_v L^3 and solid density rho_s, total solid mass equals rho_s k_v times the third moment of the number density distribution. The discrete check depends on the code's rectangle allocation and trapezoidal integration conventions coinciding for this selected grid and endpoint values. | — |
| i51_c1.py | For a solid mixture, total moles equal total mass times the mass-fraction-weighted sum of inverse molar masses. If mass is inferred from particle moments, mass is volume times mixture density. | — |
| i51_c2.py | For the model's ideal, volume-additive liquid mixture, mass, moles, volume, and composition are related by the stated mass-fraction and molar-mass conversions; equivalent mass- and mole-specified constructions give the same amounts. | — |
| i51_c3.py | For the same state and composition, mass-specific and molar enthalpy are related by the mixture-average molar mass. | — |
| i52_c1.py | For an additive two-phase slurry, liquid volume plus crystal volume equals total slurry volume; crystal volume is the shape factor times the total third moment. | — |
| i52_c2.py | For adiabatic mixing without reaction or phase change, conservation of enthalpy with constant heat capacities gives the heat-capacity-weighted mean temperature. | — |
| i52_c3.py | For an additive two-phase slurry, phase mass fractions and mixture density follow from volume fractions and phase densities; extensive enthalpy and heat capacity per mixture volume are the volume-weighted sums of phase mass-specific properties. | — |
| i58_c1.py | Steady-state component balances close across the feed, distillate, and bottoms, with the specified key recoveries and sharp non-key splits. | — |
| i58_c2.py | For a binary mixture with constant relative volatility, the Underwood minimum reflux ratio agrees with the closed-form binary result for saturated-liquid and saturated-vapour feeds, independent of species array order. | — |
| i58_c3.py | Summing the dynamic stage component balances telescopes internal flows, leaving feed minus distillate and bottoms component outflows. A uniform composition state with y=x is stationary when the model's total-flow closures hold. | — |
| i59_c1.py | For the shortcut model’s sharp split of non-key species, component flows balance across the feed and products; key recoveries set the distillate component flows, and both product compositions normalize. | — |
| i59_c2.py | Summing the stage component accumulation balances cancels internal liquid and vapor flows, leaving feed component inflow minus distillate and bottoms component outflows. | — |
| i59_c3.py | For a binary constant-relative-volatility mixture, the Underwood minimum reflux equations reduce to the stated closed forms for saturated-liquid and saturated-vapor feeds. | — |
| i68_c1.py | For these batch and semibatch setups, liquid species inventory and liquid mass change by inlet flow minus crystallization deposition; deposition is driven by the third-moment growth term. | — |
| i68_c2.py | In a perfectly mixed MSMPR with constant slurry volume, the liquid species inventory per slurry volume changes by liquid inlet minus outlet flow and crystallization. With matched inlet and tank solid fractions, liquid fraction decreases by the crystal volume formed. | — |
| i68_c3.py | For an ideal two-phase slurry with additive phase volumes and enthalpies, phase fractions determine mixture density and mass fractions; slurry enthalpy density is the sum of phase enthalpy densities and equals mixture density times mass-specific enthalpy. | — |
| i72_c1.py | Summing the component material balances over the condenser, trays, feed stage, and reboiler cancels internal flows, leaving feed minus distillate and bottoms. | — |
| i72_c2.py | Under the specified sharp non-key split and key recoveries, each product's component flow equals the feed component flow times its assigned recovery or unrecovered fraction; the two products close the component balance. | — |
| i72_c3.py | For the model's constant molar overflow flow definitions, the rectifying vapor flow is (R+1)D and its difference from stripping vapor flow is the vapor portion of the feed when F=D+B. | — |
| i74_c1.py | Liquid component mass balances imply the mass-fraction rate and saturation rate relations only when the liquid composition used by the balance is normalized. | — |
| i74_c2.py | For constant-pressure filtration with the Ruth relation implemented by Filter.material_balance, the filtrate mass rate is the reciprocal time-volume slope converted from volume to mass; the upstream liquid mass rate is its negative. | — |
| i74_c3.py | Under the model's local thermal-equilibrium condensed-phase energy balance, the sensible heat capacity per bed volume times the condensed temperature rate equals gas-to-condensed convective heat input minus the volatile-species latent heat load. | — |
| i80_c1.py | For each independent species, the light- and heavy-phase accumulation rates implied by the constant-efficiency relation equal the net convective inflow. | — |
| i80_c2.py | Stage internal-energy accumulation equals net enthalpy inflow, and the model's algebraic temperature relation sets stage internal energy to the holdup-weighted phase enthalpy sum. | — |
| i80_c3.py | The light-phase Murphree efficiency relation is algebraically equivalent to the stated equilibrium residual being zero for each independent species. | — |
| i81_c1.py | For each node, liquid mass loss equals the summed volatile drying rate; each volatile species balance closes, and normalized liquid mass fractions have derivatives summing to zero. | — |
| i81_c2.py | For each volatile, the molar drying rate is the gas-film coefficient times interfacial area times the nonnegative difference between equilibrium and bulk-gas mole fractions. Nonvolatile species have zero drying rate. | — |
| i81_c3.py | The saturation derivative should balance the total volatile mass evaporation rate: porosity times liquid density times saturation change equals negative mass loss per cake volume. | — |
| i87_c1.py | For a constant-volume, adiabatic batch reaction A + B → C with equimolar A and B, sensible enthalpy plus reaction formation enthalpy is conserved, reactive mass is conserved, and the concentration follows the integrated second-order rate law. | — |
| i87_c2.py | A steady, perfectly mixed CSTR with constant volume and density obeys Q(C_in,j − C_j) + ν_j rV = 0; for first-order A consumption, C_A = C_A,in/(1 + kτ). | — |
| i87_c3.py | At steady state in an adiabatic plug-flow reactor with constant volumetric flow, A + C is invariant for a 1:1 A → C conversion, and sensible plus formation enthalpy is conserved along the flow. | — |
| i101_c1.py | Watson correlation for the molar heat of vaporization, with conversion from J/mol to J/kg by the component molar mass. | — |
| i101_c2.py | The condensed-phase energy balance equates its thermal storage rate to gas-to-cake convective heat input minus the latent power consumed by evaporation. | — |
| i101_c3.py | For an ideal liquid solution in an ideal-gas mixture, each equilibrium vapor partial pressure follows Raoult's law; liquid mass fractions must first be converted to mole fractions. | — |
| i156_c1.py | For a number-based crystal size distribution, solid volume is the shape factor times its third moment; mass and initial mole amount follow from solid density and mixture molecular weight. A volume-percent distribution normalized from a prescribed mass should represent that same mass. | — |
| i156_c2.py | For an additive-volume slurry, liquid volume plus physical solid volume equals slurry volume. Liquid mass and mole amount follow from its volume, ideal-mixture density, and mixture molecular weight. | — |
| i156_c3.py | For a slurry stream with additive phase volumes, total mass flow is the sum of liquid and solid mass flows. Liquid mole flow follows from its mass flow and mixture molecular weight, and mass-basis solids concentration equals solid mass flow divided by liquid mass flow. | — |
| i177_c1.py | For a number-based crystal-size distribution, solid volume is shape factor times its third moment; mass is volume times the ideal-mixture solid density; and amount is mass converted to grams divided by mixture-average molar mass. | — |
| i177_c2.py | The Watson correlation gives each subcritical species' molar latent heat; the check requires supercritical species to return zero and converts the result to a mass basis using that species' molar mass. | — |
| i177_c3.py | For an ideal volume-additive liquid mixture with solvent concentration back-calculated from the volume balance, mole fractions follow molar concentrations; total moles and mass follow from volume times total molar and mass concentrations. | — |
| i269_c1.py | Liquid mass is the conserved inventory for the tested scalar, one-dimensional phase when no positive amount is supplied; ideal volume-additive mixture density gives the stated amounts and composition. | — |
| i269_c2.py | For the ideal-gas vapor model, PV=nRT; species concentrations sum to the total molar and mass densities, and a temperature-only update at fixed pressure conserves moles. | — |
| i269_c3.py | For the tested solid phase, particle volume is k_v times the total-population third moment; mixture density relates solid mass and volume, and mass scaling at fixed composition and distribution scales volume and moles proportionally. | — |
---

## #18: Critical: [Phases] VaporPhase mass-basis enthalpy weights latent heat by mole fraction

Category: basis · touched: `PharmaPy/Phases.py`


### i18_c1: For an ideal mixture with the stated liquid reference state, vapor enthalpy on a mass basis equals molar enthalpy divided by mixture molar mass; molar enthalpy is the mole-fraction-weighted sum of sensible and vaporization enthalpies.

**Statement.** The vapor-phase specific enthalpy (liquid reference state at T_ref) on a mass basis must equal the molar enthalpy divided by the mixture molar mass, and both must equal the fraction-weighted sum of pure-component sensible heat plus Watson-corrected latent heat.

$$
\hat h_{mass} = \frac{1000\,\tilde h_{mole}}{\bar M},\qquad \tilde h_{mole}=\sum_i x_i\left[\int_{T_{ref}}^{T} c_{p,i}^{L}\,dT + \Delta H_{vap,i}^{ref}\left(\frac{T_{c,i}-T}{T_{c,i}-T_{b,i}}\right)^{0.38}\right],\qquad \bar M=\sum_i x_i M_i
$$

**Symbols.** \hat h_{mass}: vapor mixture enthalpy per mass [J/kg]; \tilde h_{mole}: per mole [J/mol]; x_i: mole fraction [-]; M_i: molar mass [g/mol]; \bar M: mixture molar mass [g/mol]; c_{p,i}^L: liquid heat capacity polynomial [J/mol/K]; T: temperature [K]; T_ref: 298.15 K; \Delta H_{vap,i}^{ref}: heat of vaporization at T_{b,i} (tref_hvap) [J/mol]; T_{c,i}: critical temperature [K]; 1000: g/kg conversion

**Assumptions.**
- Ideal mixture (no excess enthalpy)
- Reference state is liquid at T_ref; vapor enthalpy = liquid sensible heat + latent heat at T
- Watson correlation with exponent 0.38 for latent heat
- T below every species' critical temperature (330 K here)

**Code under test.** VaporPhase.getEnthalpy at 330 K for both mass and mole bases; its inherited sensible-enthalpy calculation and getHeatVaporization.

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Poling, Prausnitz, O'Connell, The Properties of Gases and Liquids, 5th ed. (Watson correlation); Felder & Rousseau, Elementary Principles of Chemical Processes (enthalpy basis conversion)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 0
KIND = "dimensional"
STATEMENT = ("The vapor-phase specific enthalpy (liquid reference state at T_ref) on a mass basis "
             "must equal the molar enthalpy divided by the mixture molar mass, and both must equal the "
             "fraction-weighted sum of pure-component sensible heat plus Watson-corrected latent heat.")
EQUATION = r"\hat h_{mass} = \frac{1000\,\tilde h_{mole}}{\bar M},\qquad \tilde h_{mole}=\sum_i x_i\left[\int_{T_{ref}}^{T} c_{p,i}^{L}\,dT + \Delta H_{vap,i}^{ref}\left(\frac{T_{c,i}-T}{T_{c,i}-T_{b,i}}\right)^{0.38}\right],\qquad \bar M=\sum_i x_i M_i"
SYMBOLS = ("\\hat h_{mass}: vapor mixture enthalpy per mass [J/kg]; \\tilde h_{mole}: per mole [J/mol]; "
           "x_i: mole fraction [-]; M_i: molar mass [g/mol]; \\bar M: mixture molar mass [g/mol]; "
           "c_{p,i}^L: liquid heat capacity polynomial [J/mol/K]; T: temperature [K]; T_ref: 298.15 K; "
           "\\Delta H_{vap,i}^{ref}: heat of vaporization at T_{b,i} (tref_hvap) [J/mol]; T_{c,i}: critical temperature [K]; "
           "1000: g/kg conversion")
ASSUMPTIONS = ["Ideal mixture (no excess enthalpy)",
               "Reference state is liquid at T_ref; vapor enthalpy = liquid sensible heat + latent heat at T",
               "Watson correlation with exponent 0.38 for latent heat",
               "T below every species' critical temperature (330 K here)"]
REFERENCE = "Poling, Prausnitz, O'Connell, The Properties of Gases and Liquids, 5th ed. (Watson correlation); Felder & Rousseau, Elementary Principles of Chemical Processes (enthalpy basis conversion)"
TOLERANCE = 1e-6  # purely algebraic; only floating-point round-off expected


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import VaporPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        data = json.load(f)
    names = list(data.keys())
    mw = np.array([data[n]["mw"] for n in names], dtype=float)
    tc = np.array([data[n]["t_crit"] for n in names], dtype=float)
    dh = np.array([data[n]["delta_hvap"] for n in names], dtype=float)
    tb = np.array([data[n]["tref_hvap"] for n in names], dtype=float)
    cps = [np.array(data[n]["cp_liq"], dtype=float) for n in names]

    temp = 330.0
    tref = 298.15
    w = np.array([0.1, 0.2, 0.3, 0.15, 0.25])
    x = (w / mw) / np.sum(w / mw)
    mbar = np.dot(x, mw)

    h_i = np.zeros(len(names))
    for i, a in enumerate(cps):
        k = np.arange(len(a))
        h_i[i] = np.sum(a / (k + 1) * (temp ** (k + 1) - tref ** (k + 1)))
        h_i[i] += dh[i] * ((tc[i] - temp) / (tc[i] - tb[i])) ** 0.38
    h_mole_exp = np.dot(x, h_i)            # J/mol
    h_mass_exp = h_mole_exp / mbar * 1000  # J/kg

    vap = VaporPhase(path_thermo=path, temp=temp, mass=1.0, mass_frac=w.copy(),
                     check_input=False, verbose=False)

    h_mass = float(np.squeeze(vap.getEnthalpy(temp=temp, mass_frac=w.copy(), basis='mass')))
    h_mole = float(np.squeeze(vap.getEnthalpy(temp=temp, mole_frac=x.copy(), basis='mole')))

    r1 = abs(h_mass - h_mass_exp) / max(abs(h_mass_exp), 1e-300)
    r2 = abs(h_mole - h_mole_exp) / max(abs(h_mole_exp), 1e-300)
    r3 = abs(h_mass * mbar / 1000 - h_mole) / max(abs(h_mole), 1e-300)
    return float(max(r1, r2, r3))

```
</details>


### i18_c2: With the model's ideal volume-additive liquid density rule, mass, moles, volume, fractions, and concentrations must describe the same species inventories.

**Statement.** For a liquid phase specified by mass, volume or moles plus a mass-fraction vector, the derived moles, volume, mole fractions and molar concentrations must be mutually consistent (species mass and mole inventories close, with ideal volume additivity).

$$
n = 1000\,m\sum_i \frac{w_i}{M_i},\quad V = m\sum_i \frac{w_i}{\rho_i},\quad x_i=\frac{w_i/M_i}{\sum_j w_j/M_j},\quad 1000\,V\sum_i c_i = n
$$

**Symbols.** m: phase mass [kg]; n: phase moles [mol]; V: phase volume [m^3]; w_i: mass fraction [-]; x_i: mole fraction [-]; M_i: molar mass [g/mol]; \rho_i: pure liquid density [kg/m^3]; c_i: molar concentration [mol/L = kmol/m^3]; 1000: g/kg and L/m^3 conversions

**Assumptions.**
- Ideal (volume-additive) liquid mixing, as used by the model's density rule
- Temperature-independent pure-component liquid densities from the database
- No solvent index (all species are specified by fractions)

**Code under test.** LiquidPhase initialization and its composition and amount calculations, including __calcComposition, __set_amounts, and inherited concentration and density conversions.

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Felder & Rousseau, Elementary Principles of Chemical Processes (mass/mole basis conversions)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("For a liquid phase specified by mass, volume or moles plus a mass-fraction vector, "
             "the derived moles, volume, mole fractions and molar concentrations must be mutually "
             "consistent (species mass and mole inventories close, with ideal volume additivity).")
EQUATION = r"n = 1000\,m\sum_i \frac{w_i}{M_i},\quad V = m\sum_i \frac{w_i}{\rho_i},\quad x_i=\frac{w_i/M_i}{\sum_j w_j/M_j},\quad 1000\,V\sum_i c_i = n"
SYMBOLS = ("m: phase mass [kg]; n: phase moles [mol]; V: phase volume [m^3]; w_i: mass fraction [-]; "
           "x_i: mole fraction [-]; M_i: molar mass [g/mol]; \\rho_i: pure liquid density [kg/m^3]; "
           "c_i: molar concentration [mol/L = kmol/m^3]; 1000: g/kg and L/m^3 conversions")
ASSUMPTIONS = ["Ideal (volume-additive) liquid mixing, as used by the model's density rule",
               "Temperature-independent pure-component liquid densities from the database",
               "No solvent index (all species are specified by fractions)"]
REFERENCE = "Felder & Rousseau, Elementary Principles of Chemical Processes (mass/mole basis conversions)"
TOLERANCE = 1e-9  # pure algebra on O(1) quantities; only round-off expected


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import LiquidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        data = json.load(f)
    names = list(data.keys())
    mw = np.array([data[n]["mw"] for n in names], dtype=float)
    rho = np.array([data[n]["rho_liq"] for n in names], dtype=float)

    w = np.array([0.05, 0.1, 0.15, 0.2, 0.5])
    x_exp = (w / mw) / np.sum(w / mw)

    def rel(a, b):
        return abs(a - b) / max(abs(b), 1e-300)

    res = []
    m_ref = 2.0
    n_ref = 1000 * m_ref * np.sum(w / mw)
    v_ref = m_ref * np.sum(w / rho)

    for kw in ({"mass": m_ref}, {"vol": v_ref}, {"moles": n_ref}):
        liq = LiquidPhase(path_thermo=path, temp=298.15, mass_frac=w.copy(),
                          verbose=False, check_input=False, **kw)
        res.append(rel(liq.mass, m_ref))
        res.append(rel(liq.moles, n_ref))
        res.append(rel(liq.vol, v_ref))
        res.append(float(np.max(np.abs(np.asarray(liq.mole_frac) - x_exp))))
        res.append(rel(1000 * liq.vol * np.sum(liq.mole_conc), n_ref))
        # species mass inventory from mass concentration [kg/m^3]
        res.append(float(np.max(np.abs(np.asarray(liq.mass_conc) * liq.vol - m_ref * w))) / m_ref)

    return float(max(res))

```
</details>


### i18_c3: The solid mass represented by a number distribution equals the mixture solid density times particle shape factor times its third size moment.

**Statement.** A solid phase built from a total mass and a volume-percent size distribution must conserve that mass: shape factor times third moment times solid density gives back the input mass.

$$
m = \rho_s\,k_v\,\mu_3,\qquad \mu_3 = 10^{-18}\int_0^\infty n(L)\,L^3\,dL,\qquad \rho_s = \left(\sum_i w_i/\rho_{s,i}\right)^{-1}
$$

**Symbols.** m: solid mass [kg]; \rho_s: mixture solid density [kg/m^3]; k_v: volumetric shape factor [-]; \mu_3: third moment of the number distribution [m^3]; n(L): number distribution [#/um]; L: crystal size [um]; 1e-18: um^3 to m^3; w_i: solid mass fractions; \rho_{s,i}: pure solid densities

**Assumptions.**
- Particle volume = k_v L^3
- Uniform size grid whose volume distribution is zero at both ends, so the trapezoidal third moment equals the discrete sum exactly
- Volume-additive solid density mixing

**Code under test.** SolidPhase initialization, getDistribution, convert_distribution, and getMoments for a vol_perc size distribution.

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (moments of the population balance)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("A solid phase built from a total mass and a volume-percent size distribution must "
             "conserve that mass: shape factor times third moment times solid density gives back the input mass.")
EQUATION = r"m = \rho_s\,k_v\,\mu_3,\qquad \mu_3 = 10^{-18}\int_0^\infty n(L)\,L^3\,dL,\qquad \rho_s = \left(\sum_i w_i/\rho_{s,i}\right)^{-1}"
SYMBOLS = ("m: solid mass [kg]; \\rho_s: mixture solid density [kg/m^3]; k_v: volumetric shape factor [-]; "
           "\\mu_3: third moment of the number distribution [m^3]; n(L): number distribution [#/um]; "
           "L: crystal size [um]; 1e-18: um^3 to m^3; w_i: solid mass fractions; \\rho_{s,i}: pure solid densities")
ASSUMPTIONS = ["Particle volume = k_v L^3",
               "Uniform size grid whose volume distribution is zero at both ends, so the trapezoidal "
               "third moment equals the discrete sum exactly",
               "Volume-additive solid density mixing"]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (moments of the population balance)"
TOLERANCE = 1e-8  # algebraic; trapezoid is exact for this grid choice, only round-off remains


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        data = json.load(f)
    names = list(data.keys())
    rho = np.array([data[n]["rho_solid"] for n in names], dtype=float)

    x = np.linspace(1.0, 500.0, 60)
    vol = np.exp(-0.5 * ((x - 200.0) / 50.0) ** 2)
    vol[0] = 0.0
    vol[-1] = 0.0

    res = []
    for mass, kv, w in ((0.01, 0.5, np.array([1.0, 0, 0, 0, 0])),
                        (0.37, 1.0, np.array([0.2, 0.3, 0.1, 0.25, 0.15]))):
        sol = SolidPhase(path, temp=298.15, mass=mass, mass_frac=w.astype(float).copy(),
                         distrib=vol.copy(), x_distrib=x.copy(), distrib_type='vol_perc', kv=kv)
        w_used = np.asarray(sol.mass_frac, dtype=float)
        rho_mix = 1.0 / np.sum(w_used / rho)
        mu3 = float(np.atleast_1d(sol.moments)[3])
        mass_rec = rho_mix * kv * mu3
        res.append(abs(mass_rec - mass) / mass)
        res.append(abs(sol.vol * rho_mix - mass) / mass)

    return float(max(res))

```
</details>


## #20: Critical: [Drying] Liquid saturation balance mixes molar drying rate with mass density

Category: basis · touched: `PharmaPy/Drying_Model.py`


### i20_c1: With equal gas and condensed-phase temperatures and no heat loss, evaporation removes latent heat from the condensed phase.

**Statement.** With the gas and the condensed phase at the same temperature (so no gas-to-solid heat transfer) and no heat loss, the condensed phase (solid plus held-up liquid) can only cool by the latent heat that evaporation carries away: (heat capacity per volume) x dT/dt = - sum over species of (evaporation rate x heat of vaporization).

$$
\left[\rho_s(1-\varepsilon)c_{p,s}+\varepsilon S\rho_l c_{p,l}\right]\frac{dT_c}{dt} = -\sum_{i\in vol}\dot r_i\,\Delta H^{vap}_i \quad (T_g=T_c,\ \dot Q_{loss}=0)
$$

**Symbols.** rho_s: solid density [kg/m^3]; varepsilon: cake porosity [-]; c_{p,s}: solid heat capacity [J/(kg K)]; S: liquid saturation [-]; rho_l: liquid density [kg/m^3]; c_{p,l}: liquid mass heat capacity [J/(kg K)]; T_c: condensed-phase temperature [K]; T_g: gas temperature [K]; r_i: volumetric evaporation rate of volatile i [kg/(m^3 s)]; Delta H^vap_i: mass-basis heat of vaporization of i [J/kg]

**Assumptions.**
- Solid and liquid share a single temperature T_c inside each finite volume
- T_g = T_c, so the h a_V (T_g - T_c) heat-transfer term is zero
- No heat loss through the wall (the code sets heat_loss_cond = 0)
- Each kg of species i that evaporates takes exactly Delta H^vap_i (mass basis) from the condensed phase
- dry_rate is a mass rate per unit bed volume, matching the mass-basis latent heat and densities used
- Physical properties come from simple constant mock phases, so the check tests only the balance

**Code under test.** PharmaPy/Drying_Model.py: Drying.energy_balance

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Mujumdar, Handbook of Industrial Drying (heat balance of the wet solid during drying); Bird, Stewart & Lightfoot, Transport Phenomena

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("With the gas and the condensed phase at the same temperature (so no "
             "gas-to-solid heat transfer) and no heat loss, the condensed phase (solid "
             "plus held-up liquid) can only cool by the latent heat that evaporation "
             "carries away: (heat capacity per volume) x dT/dt = - sum over species of "
             "(evaporation rate x heat of vaporization).")
EQUATION = r"\left[\rho_s(1-\varepsilon)c_{p,s}+\varepsilon S\rho_l c_{p,l}\right]\frac{dT_c}{dt} = -\sum_{i\in vol}\dot r_i\,\Delta H^{vap}_i \quad (T_g=T_c,\ \dot Q_{loss}=0)"
SYMBOLS = ("rho_s: solid density [kg/m^3]; varepsilon: cake porosity [-]; c_{p,s}: solid "
           "heat capacity [J/(kg K)]; S: liquid saturation [-]; rho_l: liquid density "
           "[kg/m^3]; c_{p,l}: liquid mass heat capacity [J/(kg K)]; T_c: condensed-phase "
           "temperature [K]; T_g: gas temperature [K]; r_i: volumetric evaporation rate of "
           "volatile i [kg/(m^3 s)]; Delta H^vap_i: mass-basis heat of vaporization of i [J/kg]")
ASSUMPTIONS = [
    "Solid and liquid share a single temperature T_c inside each finite volume",
    "T_g = T_c, so the h a_V (T_g - T_c) heat-transfer term is zero",
    "No heat loss through the wall (the code sets heat_loss_cond = 0)",
    "Each kg of species i that evaporates takes exactly Delta H^vap_i (mass basis) from the condensed phase",
    "dry_rate is a mass rate per unit bed volume, matching the mass-basis latent heat and densities used",
    "Physical properties come from simple constant mock phases, so the check tests only the balance",
]
REFERENCE = "Mujumdar, Handbook of Industrial Drying (heat balance of the wet solid during drying); Bird, Stewart & Lightfoot, Transport Phenomena"
# The check is purely algebraic (no solver), so only round-off remains (~1e-15).
# A wrong latent-heat factor gives a residual of order 1.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Drying_Model import Drying

    dH = np.array([8.5e5, 1.1e6])  # J/kg

    class MockVapor:
        mw = np.array([46.0, 32.0, 28.0])

        def getCp(self, temp=None, mass_frac=None, basis='mass'):
            return 1000.0 * np.ones(len(np.atleast_1d(temp)))

        def getHeatVaporization(self, temp, basis='mass'):
            return np.tile(dH, (len(np.atleast_1d(temp)), 1))

    class MockLiquid:
        def getCp(self, temp=None, mass_frac=None, basis='mass'):
            return 2400.0 * np.ones(len(np.atleast_1d(temp)))

    n = 3
    obj = Drying(number_nodes=n, supercrit_names=['N2'])
    obj.Vapor_1 = MockVapor()
    obj.Liquid_1 = MockLiquid()
    obj.idx_volatiles = [0, 1]
    obj.idx_supercrit = np.array([2])
    obj.num_volatiles = 2
    obj.a_V = 1.0e4
    obj.h_T_j = 10.0
    obj.cake_height = 0.03
    obj.dz = np.full(n, 0.01)
    rho_sol, eps_p, cp_sol = 1400.0, 0.4, 1200.0
    obj.rho_sol, obj.porosity, obj.cp_sol = rho_sol, eps_p, cp_sol
    rho_l = np.array([850.0, 820.0, 900.0])
    obj.rho_liq = rho_l.copy()

    T = np.array([320.0, 320.0, 320.0])
    satur = np.array([0.6, 0.4, 0.2])
    y_gas = np.tile([0.02, 0.03, 0.95], (n, 1))
    x_liq = np.array([[0.7, 0.3], [0.5, 0.5], [0.2, 0.8]])
    rho_gas = np.full(n, 1.2)
    dry = np.array([[0.010, 0.020, 0.0],
                    [0.030, 0.005, 0.0],
                    [0.002, 0.040, 0.0]])
    inputs = {'temp': 320.0}

    out = obj.energy_balance(0.0, T.copy(), T.copy(), satur.copy(), y_gas.copy(),
                             x_liq.copy(), 0.05, rho_gas.copy(), dry.copy(), inputs)
    dTc = np.asarray(out[1])

    cap = rho_sol * (1 - eps_p) * cp_sol + eps_p * satur * rho_l * 2400.0
    expected = -(dry[:, :2] * dH).sum(axis=1) / cap
    return float(np.max(np.abs(dTc - expected) / np.maximum(np.abs(expected), 1e-300)))

```
</details>


### i20_c2: For gas convection with fixed velocity, heat capacities, gas volume fraction, and temperature profile, scaling gas density scales both stored thermal energy and convective heat flux equally, leaving the convection-only temperature derivative unchanged.

**Statement.** In the gas energy balance, with no evaporation and no gas-to-solid heat transfer, the temperature change caused by convection alone cannot depend on gas density, because both the stored heat and the convected heat are proportional to rho_g. Doubling rho_g must therefore leave dT_g/dt unchanged.

$$
\varepsilon_g\rho_g c_{v,g}\frac{\partial T_g}{\partial t} = -u\,\rho_g c_{p,g}\frac{\partial T_g}{\partial z}\ \Rightarrow\ \frac{\partial T_g}{\partial t}\Big|_{\lambda\rho_g} = \frac{\partial T_g}{\partial t}\Big|_{\rho_g}
$$

**Symbols.** varepsilon_g = varepsilon(1-S): gas volume fraction [-]; rho_g: gas density [kg/m^3]; c_{v,g}, c_{p,g}: gas mass heat capacities [J/(kg K)]; T_g: gas temperature [K]; u: gas velocity [m/s]; z: axial coordinate [m]; lambda: density scale factor (here 2) [-]

**Assumptions.**
- No evaporation (dry_rate = 0), so there is no sensible-heat source term
- T_g = T_c, so there is no interphase heat transfer
- No wall heat loss (the code sets heat_loss = 0)
- Velocity, heat capacities and the temperature profile are held fixed while only rho_g is scaled
- Accumulation and convection are both proportional to rho_g (the basic form of the enthalpy transport equation)

**Code under test.** PharmaPy/Drying_Model.py: Drying.energy_balance

**Kind** metamorphic; **tolerance** 1e-06 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena (equation of change for thermal energy)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 0
KIND = "metamorphic"
STATEMENT = ("In the gas energy balance, with no evaporation and no gas-to-solid heat "
             "transfer, the temperature change caused by convection alone cannot depend "
             "on gas density, because both the stored heat and the convected heat are "
             "proportional to rho_g. Doubling rho_g must therefore leave dT_g/dt unchanged.")
EQUATION = r"\varepsilon_g\rho_g c_{v,g}\frac{\partial T_g}{\partial t} = -u\,\rho_g c_{p,g}\frac{\partial T_g}{\partial z}\ \Rightarrow\ \frac{\partial T_g}{\partial t}\Big|_{\lambda\rho_g} = \frac{\partial T_g}{\partial t}\Big|_{\rho_g}"
SYMBOLS = ("varepsilon_g = varepsilon(1-S): gas volume fraction [-]; rho_g: gas density "
           "[kg/m^3]; c_{v,g}, c_{p,g}: gas mass heat capacities [J/(kg K)]; T_g: gas "
           "temperature [K]; u: gas velocity [m/s]; z: axial coordinate [m]; lambda: "
           "density scale factor (here 2) [-]")
ASSUMPTIONS = [
    "No evaporation (dry_rate = 0), so there is no sensible-heat source term",
    "T_g = T_c, so there is no interphase heat transfer",
    "No wall heat loss (the code sets heat_loss = 0)",
    "Velocity, heat capacities and the temperature profile are held fixed while only rho_g is scaled",
    "Accumulation and convection are both proportional to rho_g (the basic form of the enthalpy transport equation)",
]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena (equation of change for thermal energy)"
# The check is algebraic. Van Leer limiter fluxes are identical in both cases, so only
# round-off remains. A spurious extra rho_g factor gives a residual of order 1.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Drying_Model import Drying

    class MockVapor:
        mw = np.array([46.0, 32.0, 28.0])

        def getCp(self, temp=None, mass_frac=None, basis='mass'):
            return 1000.0 * np.ones(len(np.atleast_1d(temp)))

        def getHeatVaporization(self, temp, basis='mass'):
            return np.tile([8.5e5, 1.1e6], (len(np.atleast_1d(temp)), 1))

    class MockLiquid:
        def getCp(self, temp=None, mass_frac=None, basis='mass'):
            return 2400.0 * np.ones(len(np.atleast_1d(temp)))

    n = 3
    obj = Drying(number_nodes=n, supercrit_names=['N2'])
    obj.Vapor_1 = MockVapor()
    obj.Liquid_1 = MockLiquid()
    obj.idx_volatiles = [0, 1]
    obj.idx_supercrit = np.array([2])
    obj.num_volatiles = 2
    obj.a_V = 1.0e4
    obj.h_T_j = 10.0
    obj.cake_height = 0.03
    obj.dz = np.full(n, 0.01)
    obj.rho_sol, obj.porosity, obj.cp_sol = 1400.0, 0.4, 1200.0
    obj.rho_liq = np.array([850.0, 820.0, 900.0])

    T = np.array([350.0, 340.0, 330.0])
    satur = np.array([0.5, 0.4, 0.3])
    y_gas = np.tile([0.02, 0.03, 0.95], (n, 1))
    x_liq = np.array([[0.7, 0.3], [0.5, 0.5], [0.2, 0.8]])
    dry = np.zeros((n, 3))
    inputs = {'temp': 360.0}
    rho1 = np.array([1.2, 1.1, 1.0])

    def dTg(rho):
        out = obj.energy_balance(0.0, T.copy(), T.copy(), satur.copy(),
                                 y_gas.copy(), x_liq.copy(), 0.05, rho.copy(),
                                 dry.copy(), inputs)
        return np.asarray(out[0], dtype=float)

    d1 = dTg(rho1)
    d2 = dTg(2.0 * rho1)
    scale = max(np.max(np.abs(d1)), 1e-300)
    return float(np.max(np.abs(d2 - d1)) / scale)

```
</details>


### i20_c3: For an evaporating liquid mixture with no liquid flow, each species' liquid inventory decreases at its evaporation rate, and normalized liquid mass fractions have derivatives summing to zero.

**Statement.** When the full right-hand side (unit_model) is evaluated at a valid state, the liquid hold-up of each volatile species must fall exactly by its own evaporation rate, and the liquid mass fractions, which sum to 1, must have time derivatives that sum to 0.

$$
\varepsilon\rho_l\left(S\frac{dx_i}{dt}+x_i\frac{dS}{dt}\right) = -\dot r_i\ \ \forall i\in vol,\qquad \sum_i\frac{dx_i}{dt}=0,\qquad \frac{1}{\rho_l}=\sum_i\frac{x_i}{\rho_{l,i}}
$$

**Symbols.** varepsilon: cake porosity [-]; rho_l: liquid mixture density [kg/m^3] (ideal volume mixing of the pure-species densities rho_{l,i}); S: saturation [-]; x_i: liquid mass fraction of volatile i in the input state [-]; r_i: evaporation rate of i that the model reports (Drying.dry_rate) [kg/(m^3 s)]; t: time [s]

**Assumptions.**
- The liquid contains only the volatile species; the input mass fractions sum to 1
- Liquid density is constant over the step and follows ideal volume mixing of pure-species densities
- Liquid is lost only by evaporation (no convective liquid flow in the drying stage)
- The state passed to unit_model is the physical state, so the model must not modify the liquid composition
- Physical properties come from simple deterministic mock phases; all volatiles are subcritical

**Code under test.** PharmaPy/Drying_Model.py: Drying.unit_model and Drying.material_balance

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena (species continuity equation)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("When the full right-hand side (unit_model) is evaluated at a valid state, "
             "the liquid hold-up of each volatile species must fall exactly by its own "
             "evaporation rate, and the liquid mass fractions, which sum to 1, must have "
             "time derivatives that sum to 0.")
EQUATION = r"\varepsilon\rho_l\left(S\frac{dx_i}{dt}+x_i\frac{dS}{dt}\right) = -\dot r_i\ \ \forall i\in vol,\qquad \sum_i\frac{dx_i}{dt}=0,\qquad \frac{1}{\rho_l}=\sum_i\frac{x_i}{\rho_{l,i}}"
SYMBOLS = ("varepsilon: cake porosity [-]; rho_l: liquid mixture density [kg/m^3] "
           "(ideal volume mixing of the pure-species densities rho_{l,i}); S: saturation "
           "[-]; x_i: liquid mass fraction of volatile i in the input state [-]; r_i: "
           "evaporation rate of i that the model reports (Drying.dry_rate) [kg/(m^3 s)]; "
           "t: time [s]")
ASSUMPTIONS = [
    "The liquid contains only the volatile species; the input mass fractions sum to 1",
    "Liquid density is constant over the step and follows ideal volume mixing of pure-species densities",
    "Liquid is lost only by evaporation (no convective liquid flow in the drying stage)",
    "The state passed to unit_model is the physical state, so the model must not modify the liquid composition",
    "Physical properties come from simple deterministic mock phases; all volatiles are subcritical",
]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena (species continuity equation)"
# The check is a single algebraic RHS evaluation with no solver, so only round-off
# remains. Zeroing a liquid fraction or a mass-balance error gives O(1e-2..1) residuals.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Drying_Model import Drying

    mw = np.array([46.0, 32.0, 28.0])
    rho_pure = np.array([789.0, 1000.0, 1.0])

    class MockVapor:
        def __init__(self):
            self.mw = mw

        def getViscosity(self, temp=None, mass_frac=None):
            return 1.8e-5 * np.ones(len(np.atleast_1d(temp)))

        def frac_to_frac(self, mass_frac=None):
            w = np.atleast_2d(mass_frac)
            m = w / mw
            return m / m.sum(axis=1, keepdims=True)

        def getCp(self, temp=None, mass_frac=None, basis='mass'):
            return 1000.0 * np.ones(len(np.atleast_1d(temp)))

        def getHeatVaporization(self, temp, basis='mass'):
            return np.tile([8.5e5, 1.1e6], (len(np.atleast_1d(temp)), 1))

    class MockLiquid:
        def __init__(self):
            self.mw = mw
            self.num_species = 3
            self.rho_liq = rho_pure

        def AntoineEquation(self, temp=None):
            return np.tile([2.0e4, 1.5e4, 1.0e9], (len(np.atleast_1d(temp)), 1))

        def getActivityCoeff(self, mole_frac=None):
            return np.ones_like(mole_frac)

        def getCp(self, temp=None, mass_frac=None, basis='mass'):
            return 2400.0 * np.ones(len(np.atleast_1d(temp)))

    class MockCake:
        alpha = 1.0e10

    n = 3
    obj = Drying(number_nodes=n, supercrit_names=['N2'])
    obj.Vapor_1 = MockVapor()
    obj.Liquid_1 = MockLiquid()
    obj.CakePhase = MockCake()
    obj.idx_volatiles = [0, 1]
    obj.idx_supercrit = np.array([2])
    obj.num_volatiles = 2
    obj.a_V = 1.0e4
    obj.cake_height = 0.03
    obj.dz = np.full(n, 0.01)
    eps_p = 0.4
    obj.rho_sol, obj.porosity, obj.cp_sol = 1400.0, eps_p, 1200.0
    obj.s_inf = 0.05
    obj.dPg_dz = 1.0e4 / 0.03
    obj.pres_gas = np.linspace(1.1e5, 1.0e5, n)
    obj.get_inputs = lambda t: {'Inlet': {'mass_frac': np.array([0.0, 0.0, 1.0]),
                                          'temp': 330.0}}

    S = np.array([0.6, 0.5, 0.4])
    y = np.array([[0.01, 0.01, 0.98]] * n)
    x = np.array([[0.6, 0.4], [0.5, 0.5], [0.3, 0.7]])
    T = np.full(n, 330.0)
    states = np.column_stack((S, y, x, T, T))
    x_orig = x.copy()
    S_orig = S.copy()

    der = np.asarray(obj.unit_model(0.0, states.copy().ravel())).reshape(n, -1)
    dS = der[:, 0]
    dx = der[:, 4:6]
    r = np.asarray(obj.dry_rate)[:, :2]

    rho_l = 1.0 / np.sum(x_orig / rho_pure[:2], axis=1)

    res = 0.0
    # Species liquid inventory
    lhs = eps_p * rho_l[:, None] * (S_orig[:, None] * dx + x_orig * dS[:, None]) + r
    scale_r = max(np.max(np.abs(r)), 1e-300)
    res = max(res, float(np.max(np.abs(lhs)) / scale_r))
    # Fractions remain normalised
    scale_dx = max(np.max(np.abs(dx)), 1e-300)
    res = max(res, float(np.max(np.abs(dx.sum(axis=1))) / scale_dx))
    return res

```
</details>


## #21: Critical: [Drying] Gas species balance adds molar source terms to mass-fraction states

Category: basis · touched: `PharmaPy/Drying_Model.py`


### i21_c1: With the gas state, density, velocity, and other conditions fixed, a mass-fraction balance depends on each drying source through its mass rate r_i M_i. Changing molar rates and molar masses while preserving those products preserves the gas derivative. The saturation derivative also remains unchanged.

**Statement.** The gas-phase species balance in mass-fraction form depends on the drying source only through the mass transfer rate r_i*M_i. So if each volatile's molar mass and molar drying rate are changed together, keeping r_i*M_i fixed, dy_gas/dt must not change.

$$
\varepsilon_g \rho_g \frac{\partial y_i}{\partial t} + u\rho_g\frac{\partial y_i}{\partial z} = r_i M_i - y_i\sum_j r_j M_j \;\Rightarrow\; \frac{\partial y_i}{\partial t}\Big|_{(r,M)} = \frac{\partial y_i}{\partial t}\Big|_{(r',M')}\ \text{if}\ r_i M_i = r'_i M'_i\ \forall i
$$

**Symbols.** y_i: gas mass fraction of species i [-]; r_i: molar drying rate per unit bed volume [mol/m^3/s]; M_i: molar mass [kg/mol]; rho_g: gas density [kg/m^3]; eps_g: gas volume fraction [-]; u: superficial gas velocity [m/s]; z: axial coordinate [m]; t: time [s]

**Assumptions.**
- Gas composition is tracked as mass fractions, so the source term must be a mass rate
- Gas density, liquid density, porosity, saturation, compositions and velocity are held fixed between the two cases
- The inert carrier species (nitrogen) has zero drying rate in both cases
- Molar masses enter the material balance only through the molar-to-mass conversion of the drying rate

**Code under test.** PharmaPy.Drying_Model.Drying.material_balance; compares returned gas mass-fraction and saturation derivatives for two rate/molar-mass combinations with identical r_i M_i.

**Kind** dimensional; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena (species continuity equation in mass units)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 21
KIND = "dimensional"
STATEMENT = ("The gas-phase species balance in mass-fraction form depends on the drying source only through the mass transfer rate "
             "r_i*M_i. So if each volatile's molar mass and molar drying rate are changed together, keeping r_i*M_i fixed, "
             "dy_gas/dt must not change.")
EQUATION = r"\varepsilon_g \rho_g \frac{\partial y_i}{\partial t} + u\rho_g\frac{\partial y_i}{\partial z} = r_i M_i - y_i\sum_j r_j M_j \;\Rightarrow\; \frac{\partial y_i}{\partial t}\Big|_{(r,M)} = \frac{\partial y_i}{\partial t}\Big|_{(r',M')}\ \text{if}\ r_i M_i = r'_i M'_i\ \forall i"
SYMBOLS = ("y_i: gas mass fraction of species i [-]; r_i: molar drying rate per unit bed volume [mol/m^3/s]; "
           "M_i: molar mass [kg/mol]; rho_g: gas density [kg/m^3]; eps_g: gas volume fraction [-]; "
           "u: superficial gas velocity [m/s]; z: axial coordinate [m]; t: time [s]")
ASSUMPTIONS = ["Gas composition is tracked as mass fractions, so the source term must be a mass rate",
               "Gas density, liquid density, porosity, saturation, compositions and velocity are held fixed between the two cases",
               "The inert carrier species (nitrogen) has zero drying rate in both cases",
               "Molar masses enter the material balance only through the molar-to-mass conversion of the drying rate"]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena (species continuity equation in mass units)"
# Purely algebraic evaluation with no solver; the two cases differ only by rounding in r*M.
TOLERANCE = 1e-8


def residual() -> float:
    from types import SimpleNamespace
    import numpy as np
    from PharmaPy.Drying_Model import Drying

    def run(mw, dry_rate):
        dryer = Drying(number_nodes=2, supercrit_names=["nitrogen"])
        dryer.idx_volatiles = [0, 2]
        dryer.porosity = 0.4
        dryer.rho_liq = np.array([800.0, 900.0])
        dryer.dz = np.array([0.005, 0.005])
        dryer.Liquid_1 = SimpleNamespace(mw=np.array(mw, dtype=float),
                                         num_species=3)
        dryer.Vapor_1 = SimpleNamespace(mw=np.array(mw, dtype=float))
        satur = np.array([0.6, 0.8])
        y_gas = np.array([[0.02, 0.96, 0.02],
                          [0.03, 0.94, 0.03]])
        x_liq = np.array([[0.25, 0.75],
                          [0.40, 0.60]])
        out = dryer.material_balance(
            time=0.0, satur=satur.copy(),
            temp_gas=np.array([300.0, 305.0]),
            temp_sol=np.array([299.0, 304.0]),
            y_gas=y_gas.copy(), x_liq=x_liq.copy(),
            u_gas=np.array([0.01, 0.01]),
            dens_gas=np.array([1.2, 1.1]),
            dry_rate=np.array(dry_rate, dtype=float),
            inputs={"mass_frac": np.array([0.01, 0.98, 0.01])})
        return np.asarray(out[1], dtype=float), np.asarray(out[0], dtype=float)

    mw_a = [18.0, 28.0, 46.0]                 # g/mol
    rate_a = np.array([[2.0, 0.0, 4.0],
                       [3.0, 0.0, 5.0]])      # mol/m3/s
    mass_rate = rate_a * np.array(mw_a)       # g/m3/s (fixed)
    mw_b = [36.0, 28.0, 23.0]
    rate_b = mass_rate / np.array(mw_b)       # mol/m3/s with same mass rate

    dy_a, ds_a = run(mw_a, rate_a)
    dy_b, ds_b = run(mw_b, rate_b)
    scale_y = max(np.max(np.abs(dy_a)), 1e-300)
    scale_s = max(np.max(np.abs(ds_a)), 1e-300)
    return float(max(np.max(np.abs(dy_a - dy_b)) / scale_y,
                     np.max(np.abs(ds_a - ds_b)) / scale_s))

```
</details>


### i21_c2: For two gas species with equal mass fractions and equal mass drying rates in the same node, their source contributions to the mass-fraction derivatives are equal. With no convection, the shared saturation correction is also equal for the two species.

**Statement.** Take two volatile species with the same gas mass fraction and the same mass drying rate, with no convection. They must have the same rate of change of gas mass fraction, whatever their molar masses.

$$
u=0,\; y_a=y_b,\; r_a M_a = r_b M_b \;\Rightarrow\; \frac{\partial y_a}{\partial t} = \frac{\partial y_b}{\partial t}, \quad \text{since}\ \varepsilon_g\rho_g\frac{\partial y_i}{\partial t} = r_i M_i - y_i\sum_j r_j M_j
$$

**Symbols.** y_a, y_b: gas mass fractions of volatiles a and b [-]; r_a, r_b: molar drying rates [mol/m^3/s]; M_a, M_b: molar masses [kg/mol]; rho_g: gas density [kg/m^3]; eps_g: gas volume fraction [-]; u: gas velocity [m/s]

**Assumptions.**
- Gas composition is tracked as mass fractions, so the source term must be a mass rate
- Zero gas velocity, so the convective term is zero
- Any saturation-change correction term depends on species only through y_i, which is equal for a and b
- All other state values are shared by the two species in the same node

**Code under test.** PharmaPy.Drying_Model.Drying.material_balance; compares returned derivatives for volatile species 0 and 2, which have equal mass fractions and equal mass drying rates at each node.

**Kind** metamorphic; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena (species continuity equation in mass units)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 21
KIND = "metamorphic"
STATEMENT = ("Take two volatile species with the same gas mass fraction and the same mass drying rate, with no convection. "
             "They must have the same rate of change of gas mass fraction, whatever their molar masses.")
EQUATION = r"u=0,\; y_a=y_b,\; r_a M_a = r_b M_b \;\Rightarrow\; \frac{\partial y_a}{\partial t} = \frac{\partial y_b}{\partial t}, \quad \text{since}\ \varepsilon_g\rho_g\frac{\partial y_i}{\partial t} = r_i M_i - y_i\sum_j r_j M_j"
SYMBOLS = ("y_a, y_b: gas mass fractions of volatiles a and b [-]; r_a, r_b: molar drying rates [mol/m^3/s]; "
           "M_a, M_b: molar masses [kg/mol]; rho_g: gas density [kg/m^3]; eps_g: gas volume fraction [-]; u: gas velocity [m/s]")
ASSUMPTIONS = ["Gas composition is tracked as mass fractions, so the source term must be a mass rate",
               "Zero gas velocity, so the convective term is zero",
               "Any saturation-change correction term depends on species only through y_i, which is equal for a and b",
               "All other state values are shared by the two species in the same node"]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena (species continuity equation in mass units)"
# Algebraic evaluation with no solver; only round-off from computing r = m/M.
TOLERANCE = 1e-8


def residual() -> float:
    from types import SimpleNamespace
    import numpy as np
    from PharmaPy.Drying_Model import Drying

    mw = np.array([18.0, 28.0, 46.0])  # g/mol: water, nitrogen, ethanol
    dryer = Drying(number_nodes=2, supercrit_names=["nitrogen"])
    dryer.idx_volatiles = [0, 2]
    dryer.porosity = 0.4
    dryer.rho_liq = np.array([850.0, 850.0])
    dryer.dz = np.array([0.005, 0.005])
    dryer.Liquid_1 = SimpleNamespace(mw=mw.copy(), num_species=3)
    dryer.Vapor_1 = SimpleNamespace(mw=mw.copy())

    mass_rate = np.array([10.0, 20.0])  # g/m3/s, same for both volatiles in a node
    dry_rate = np.column_stack((mass_rate / mw[0], np.zeros(2),
                                mass_rate / mw[2]))  # mol/m3/s
    y_gas = np.array([[0.05, 0.90, 0.05],
                      [0.10, 0.80, 0.10]])
    x_liq = np.array([[0.5, 0.5],
                      [0.5, 0.5]])
    out = dryer.material_balance(
        time=0.0, satur=np.array([0.5, 0.7]),
        temp_gas=np.array([300.0, 300.0]),
        temp_sol=np.array([299.0, 299.0]),
        y_gas=y_gas.copy(), x_liq=x_liq.copy(),
        u_gas=np.zeros(2), dens_gas=np.array([1.2, 1.2]),
        dry_rate=dry_rate,
        inputs={"mass_frac": np.array([0.05, 0.90, 0.05])})
    dy = np.asarray(out[1], dtype=float)  # (nodes, species)
    diff = np.abs(dy[:, 0] - dy[:, 2])
    scale = np.maximum(np.maximum(np.abs(dy[:, 0]), np.abs(dy[:, 2])), 1e-300)
    return float(np.max(diff / scale))

```
</details>


### i21_c3: The liquid species inventory per bed volume is ερ_l S x_i. Its time derivative equals minus the species mass drying rate; summing over the liquid species gives the saturation balance.

**Statement.** The liquid-phase species mass balance closes: the rate of change of species i liquid mass per unit bed volume equals minus its mass drying rate r_i*M_i. Summed over species, this gives the saturation equation.

$$
\varepsilon\rho_l\left(S\frac{dx_i}{dt} + x_i\frac{dS}{dt}\right) = -r_i M_i,\qquad \varepsilon\rho_l\frac{dS}{dt} = -\sum_i r_i M_i
$$

**Symbols.** eps: cake porosity [-]; rho_l: liquid density [kg/m^3]; S: liquid saturation [-]; x_i: liquid mass fraction of volatile i [-]; r_i: molar drying rate [mol/m^3/s]; M_i: molar mass [kg/mol]; t: time [s]

**Assumptions.**
- Liquid density is constant over the instant considered (the model's own assumption)
- Liquid mass fractions sum to 1
- Volatiles leave the liquid only by evaporation; the solid and the cake porosity do not change
- Saturation lies strictly inside (0, 1), so the code's clipping does not apply

**Code under test.** PharmaPy.Drying_Model.Drying.material_balance; checks the returned saturation and liquid-composition derivatives against independently calculated mass rates.

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena (species continuity equation in mass units)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 21
KIND = "balance_closure"
STATEMENT = ("The liquid-phase species mass balance closes: the rate of change of species i liquid mass per unit bed volume "
             "equals minus its mass drying rate r_i*M_i. Summed over species, this gives the saturation equation.")
EQUATION = r"\varepsilon\rho_l\left(S\frac{dx_i}{dt} + x_i\frac{dS}{dt}\right) = -r_i M_i,\qquad \varepsilon\rho_l\frac{dS}{dt} = -\sum_i r_i M_i"
SYMBOLS = ("eps: cake porosity [-]; rho_l: liquid density [kg/m^3]; S: liquid saturation [-]; "
           "x_i: liquid mass fraction of volatile i [-]; r_i: molar drying rate [mol/m^3/s]; M_i: molar mass [kg/mol]; t: time [s]")
ASSUMPTIONS = ["Liquid density is constant over the instant considered (the model's own assumption)",
               "Liquid mass fractions sum to 1",
               "Volatiles leave the liquid only by evaporation; the solid and the cake porosity do not change",
               "Saturation lies strictly inside (0, 1), so the code's clipping does not apply"]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena (species continuity equation in mass units)"
# Algebraic identity with no solver; only floating-point round-off.
TOLERANCE = 1e-8


def residual() -> float:
    from types import SimpleNamespace
    import numpy as np
    from PharmaPy.Drying_Model import Drying

    mw = np.array([18.0, 28.0, 46.0])  # g/mol
    dryer = Drying(number_nodes=2, supercrit_names=["nitrogen"])
    dryer.idx_volatiles = [0, 2]
    dryer.porosity = 0.4
    rho_l = np.array([800.0, 900.0])
    dryer.rho_liq = rho_l.copy()
    dryer.dz = np.array([0.005, 0.005])
    dryer.Liquid_1 = SimpleNamespace(mw=mw.copy(), num_species=3)
    dryer.Vapor_1 = SimpleNamespace(mw=mw.copy())

    satur = np.array([0.6, 0.8])
    x_liq = np.array([[0.25, 0.75],
                      [0.40, 0.60]])
    dry_rate = np.array([[2.0, 0.0, 4.0],
                         [3.0, 0.0, 5.0]])  # mol/m3/s
    out = dryer.material_balance(
        time=0.0, satur=satur.copy(),
        temp_gas=np.array([300.0, 305.0]),
        temp_sol=np.array([299.0, 304.0]),
        y_gas=np.array([[0.02, 0.96, 0.02],
                        [0.03, 0.94, 0.03]]),
        x_liq=x_liq.copy(), u_gas=np.array([0.01, 0.01]),
        dens_gas=np.array([1.2, 1.1]), dry_rate=dry_rate.copy(),
        inputs={"mass_frac": np.array([0.01, 0.98, 0.01])})
    dsat = np.asarray(out[0], dtype=float)
    dx = np.asarray(out[2], dtype=float)  # (nodes, volatiles)

    mass_rate = dry_rate[:, [0, 2]] * mw[[0, 2]] / 1000.0  # kg/m3/s
    eps = 0.4
    lhs_i = eps * rho_l[:, None] * (satur[:, None] * dx + x_liq * dsat[:, None])
    res_species = np.abs(lhs_i + mass_rate) / np.maximum(np.abs(mass_rate), 1e-300)
    tot = mass_rate.sum(axis=1)
    res_total = np.abs(eps * rho_l * dsat + tot) / np.maximum(np.abs(tot), 1e-300)
    return float(max(np.max(res_species), np.max(res_total)))

```
</details>


## #22: High: [Kinetics/Reactors] Heat of reaction uses unnormalized stoichiometry with normalized rates

Category: energy_balance · touched: `PharmaPy/Kinetics.py`, `PharmaPy/Reactors.py`


### i22_c1: For a mass-balanced stoichiometric reaction network, the molar-mass-weighted sum of species production rates is zero.

**Statement.** Chemical reactions conserve mass: the molar-mass-weighted sum of species net production rates returned by RxnKinetics must vanish for a mass-balanced stoichiometry.

$$
\sum_{j=1}^{n_c} M_j R_j = \sum_{i=1}^{n_r} r_i \sum_{j=1}^{n_c} M_j \nu_{ij} = 0
$$

**Symbols.** M_j: molar mass of species j [g/mol]; R_j: net molar production rate of species j [mol/L/s]; r_i: rate of reaction i [mol/L/s]; nu_ij: stoichiometric coefficient of species j in reaction i [-]; n_c, n_r: numbers of species and reactions

**Assumptions.**
- Reaction A + B -> C, molar masses from tests/integration/data/pfr_test_pure_comp.json (105.52 + 99.1741 = 204.6941 g/mol, closes exactly)
- Closed reacting system: no nuclear or mass-creating processes, so every reaction conserves mass
- The result holds for any rate law (elementary or custom reaction orders) and any species ordering of the input
- Species rates are returned in the order of RxnKinetics.partic_species

**Code under test.** RxnKinetics construction and get_rxn_rates(..., overall_rates=True) in PharmaPy/Kinetics.py.

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Fogler, Elements of Chemical Reaction Engineering (stoichiometry and mole balances)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 0
KIND = "balance_closure"
STATEMENT = "Chemical reactions conserve mass: the molar-mass-weighted sum of species net production rates returned by RxnKinetics must vanish for a mass-balanced stoichiometry."
EQUATION = r"\sum_{j=1}^{n_c} M_j R_j = \sum_{i=1}^{n_r} r_i \sum_{j=1}^{n_c} M_j \nu_{ij} = 0"
SYMBOLS = "M_j: molar mass of species j [g/mol]; R_j: net molar production rate of species j [mol/L/s]; r_i: rate of reaction i [mol/L/s]; nu_ij: stoichiometric coefficient of species j in reaction i [-]; n_c, n_r: numbers of species and reactions"
ASSUMPTIONS = [
    "Reaction A + B -> C, molar masses from tests/integration/data/pfr_test_pure_comp.json (105.52 + 99.1741 = 204.6941 g/mol, closes exactly)",
    "Closed reacting system: no nuclear or mass-creating processes, so every reaction conserves mass",
    "The result holds for any rate law (elementary or custom reaction orders) and any species ordering of the input",
    "Species rates are returned in the order of RxnKinetics.partic_species",
]
REFERENCE = "Fogler, Elements of Chemical Reaction Engineering (stoichiometry and mole balances)"
# Algebraic identity evaluated in double precision; terms are O(1e2-1e4), so
# round-off is ~1e-14 relative. 1e-8 separates noise from any wrong/missing coefficient.
TOLERANCE = 1e-8


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Kinetics import RxnKinetics

    path = "tests/integration/data/pfr_test_pure_comp.json"
    with open(path) as f:
        db = json.load(f)

    cases = []
    # Case 1: reaction string, default elementary orders, with Arrhenius term
    cases.append(dict(
        kin=RxnKinetics(path=path, k_params=[5.0e3], ea_params=[2.0e4],
                        rxn_list=['A + B --> C']),
        conc=lambda names: np.array([{'A': 0.7, 'B': 1.3, 'C': 0.2,
                                      'solv': 9.0}[n] for n in names]),
        temp=330.0))
    # Case 2: stoichiometric matrix with species listed out of database order
    # and non-integer custom orders
    cases.append(dict(
        kin=RxnKinetics(path=path, k_params=[2.0], ea_params=[0.0],
                        stoich_matrix=[[1, 0, -1, -1]],
                        partic_species=['C', 'solv', 'A', 'B'],
                        params_f=[0.5, 1.5]),
        conc=lambda names: np.array([{'A': 0.4, 'B': 2.1, 'C': 0.9,
                                      'solv': 8.0}[n] for n in names]),
        temp=300.0))
    # Case 3: reversed direction C -> A + B
    cases.append(dict(
        kin=RxnKinetics(path=path, k_params=[3.0], ea_params=[1.0e4],
                        rxn_list=['C --> A + B']),
        conc=lambda names: np.array([{'A': 0.3, 'B': 0.6, 'C': 1.7,
                                      'solv': 8.0}[n] for n in names]),
        temp=310.0))

    worst = 0.0
    for c in cases:
        kin = c['kin']
        names = list(kin.partic_species)
        conc = c['conc'](names)
        rates = np.asarray(kin.get_rxn_rates(conc, c['temp'],
                                             overall_rates=True), dtype=float)
        mws = np.array([db[n]['mw'] for n in names], dtype=float)
        terms = mws * rates
        denom = max(np.sum(np.abs(terms)), 1e-300)
        if not np.isfinite(denom) or np.sum(np.abs(rates)) == 0.0:
            return float('inf')  # a reacting system must produce nonzero rates
        worst = max(worst, abs(np.sum(terms)) / denom)
    return float(worst)

```
</details>


### i22_c2: At equilibrium, the forward and reverse mass-action rates are equal. A van't Hoff temperature dependence follows for a thermodynamic equilibrium constant when reaction enthalpy is constant.

**Statement.** Detailed balance: the net rate of a reversible elementary reaction vanishes when the concentrations satisfy the equilibrium mass-action law with the equilibrium constant at temperature T obtained from ΔG = ΔH − TΔS (constant ΔH, ΔS).

$$
r_{net}(T, C^{eq}) = 0 \quad \text{when} \quad \frac{C_C}{C_A C_B} = K(T) = \exp\!\left(-\frac{\Delta H - T\Delta S}{R T}\right),\ \ \Delta S = R\ln K_{ref} + \frac{\Delta H}{T_{ref}}
$$

**Symbols.** r_net: net rate of A + B <=> C [mol/L/s]; C_j: molar concentration of j [mol/L]; K(T): concentration equilibrium constant [L/mol, unit standard state 1 mol/L]; K_ref: value of K at T_ref [L/mol]; ΔH: heat of reaction [J/mol]; ΔS: reaction entropy implied by K_ref [J/mol/K]; R = 8.314 J/mol/K; T, T_ref: temperature and reference temperature [K]

**Assumptions.**
- Elementary reversible reaction A + B <=> C: forward order 1 in A and B, reverse order 1 in C
- ΔH and ΔS independent of temperature (ΔCp_rxn = 0), so the runtime delta_hrxn passed equals the reference value
- Ideal solution, so the concentration-based equilibrium constant applies
- The gas constant is taken as 8.314 J/mol/K, the value PharmaPy uses
- Arrhenius forward rate constant with temp_ref = None (plain k*exp(-Ea/RT)); it cancels at equilibrium

**Code under test.** RxnKinetics construction, equil_term, equilibrium_model, and get_rxn_rates in PharmaPy/Kinetics.py.

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Atkins & de Paula, Physical Chemistry (van 't Hoff equation, ΔG° = −RT ln K); Fogler, Elements of Chemical Reaction Engineering (reversible rate laws)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 0
KIND = "balance_closure"
STATEMENT = "Detailed balance: the net rate of a reversible elementary reaction vanishes when the concentrations satisfy the equilibrium mass-action law with the equilibrium constant at temperature T obtained from ΔG = ΔH − TΔS (constant ΔH, ΔS)."
EQUATION = r"r_{net}(T, C^{eq}) = 0 \quad \text{when} \quad \frac{C_C}{C_A C_B} = K(T) = \exp\!\left(-\frac{\Delta H - T\Delta S}{R T}\right),\ \ \Delta S = R\ln K_{ref} + \frac{\Delta H}{T_{ref}}"
SYMBOLS = "r_net: net rate of A + B <=> C [mol/L/s]; C_j: molar concentration of j [mol/L]; K(T): concentration equilibrium constant [L/mol, unit standard state 1 mol/L]; K_ref: value of K at T_ref [L/mol]; ΔH: heat of reaction [J/mol]; ΔS: reaction entropy implied by K_ref [J/mol/K]; R = 8.314 J/mol/K; T, T_ref: temperature and reference temperature [K]"
ASSUMPTIONS = [
    "Elementary reversible reaction A + B <=> C: forward order 1 in A and B, reverse order 1 in C",
    "ΔH and ΔS independent of temperature (ΔCp_rxn = 0), so the runtime delta_hrxn passed equals the reference value",
    "Ideal solution, so the concentration-based equilibrium constant applies",
    "The gas constant is taken as 8.314 J/mol/K, the value PharmaPy uses",
    "Arrhenius forward rate constant with temp_ref = None (plain k*exp(-Ea/RT)); it cancels at equilibrium",
]
REFERENCE = "Atkins & de Paula, Physical Chemistry (van 't Hoff equation, ΔG° = −RT ln K); Fogler, Elements of Chemical Reaction Engineering (reversible rate laws)"
# Algebraic: forward and reverse terms are equal to ~1e-15 relative at the
# constructed equilibrium point; 1e-6 allows round-off in exp/log but catches
# any sign or 1/T-direction error in the van 't Hoff term (O(1) effect here).
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Kinetics import RxnKinetics

    path = "tests/integration/data/pfr_test_pure_comp.json"
    R = 8.314
    k0, ea = 1.0e3, 3.0e4
    worst = 0.0
    for dh, kref, tref in [(-5.0e4, 2.0, 298.15), (3.5e4, 0.7, 320.0)]:
        kin = RxnKinetics(path=path, k_params=[k0], ea_params=[ea],
                          rxn_list=['A + B --> C'], keq_params=[kref],
                          delta_hrxn=[dh], tref_hrxn=tref)
        names = list(kin.partic_species)  # expected ['A', 'B', 'C']
        ds = R * np.log(kref) + dh / tref
        for temp in (tref, 280.0, 350.0, 400.0):
            k_eq = np.exp(-(dh - temp * ds) / (R * temp))
            ca, cb = 0.5, 0.8
            cc = k_eq * ca * cb
            vals = {'A': ca, 'B': cb, 'C': cc}
            conc = np.array([vals[n] for n in names], dtype=float)
            r = np.asarray(kin.get_rxn_rates(conc, temp, overall_rates=False,
                                             delta_hrxn=np.array([dh])),
                           dtype=float)
            fwd_scale = k0 * np.exp(-ea / (R * temp)) * ca * cb
            worst = max(worst, float(np.max(np.abs(r))) / max(fwd_scale, 1e-300))
    return float(worst)

```
</details>


### i22_c3: The species-rate Jacobian with respect to concentrations equals the derivative of the species-rate function; for this bilinear mass-action rate, central differences have no truncation error in exact arithmetic.

**Statement.** The analytic concentration Jacobian of the species rates for a reversible reaction must equal the derivative of the rate function itself, approximated by central finite differences.

$$
J_{jk} = \frac{\partial R_j}{\partial C_k} \approx \frac{R_j(C + h e_k) - R_j(C - h e_k)}{2h}, \qquad R_j = \nu_j\left(k_f C_A C_B - \frac{k_f}{K(T)} C_C\right)
$$

**Symbols.** J_jk: analytic Jacobian entry returned by get_rxn_rates(jac=True) [1/s]; R_j: net production rate of species j [mol/L/s]; C_k: concentration of species k [mol/L]; h: finite-difference step [mol/L]; e_k: unit vector; nu_j: stoichiometric coefficient; k_f: forward rate constant; K(T): equilibrium constant at T

**Assumptions.**
- Reversible elementary reaction A + B <=> C, forward orders from the reactant stoichiometry, reverse order 1 in C
- The rate is bilinear in the concentrations, so central differences have zero truncation error and only round-off remains
- The same runtime delta_hrxn is used for the rates and for the Jacobian
- Concentrations are well above the eps floor, so the floor does not affect either evaluation

**Code under test.** RxnKinetics.derivatives and get_rxn_rates(..., jac=True) in PharmaPy/Kinetics.py.

**Kind** convergence; **tolerance** 1e-06 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). none confident

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 0
KIND = "convergence"
STATEMENT = "The analytic concentration Jacobian of the species rates for a reversible reaction must equal the derivative of the rate function itself, approximated by central finite differences."
EQUATION = r"J_{jk} = \frac{\partial R_j}{\partial C_k} \approx \frac{R_j(C + h e_k) - R_j(C - h e_k)}{2h}, \qquad R_j = \nu_j\left(k_f C_A C_B - \frac{k_f}{K(T)} C_C\right)"
SYMBOLS = "J_jk: analytic Jacobian entry returned by get_rxn_rates(jac=True) [1/s]; R_j: net production rate of species j [mol/L/s]; C_k: concentration of species k [mol/L]; h: finite-difference step [mol/L]; e_k: unit vector; nu_j: stoichiometric coefficient; k_f: forward rate constant; K(T): equilibrium constant at T"
ASSUMPTIONS = [
    "Reversible elementary reaction A + B <=> C, forward orders from the reactant stoichiometry, reverse order 1 in C",
    "The rate is bilinear in the concentrations, so central differences have zero truncation error and only round-off remains",
    "The same runtime delta_hrxn is used for the rates and for the Jacobian",
    "Concentrations are well above the eps floor, so the floor does not affect either evaluation",
]
REFERENCE = "none confident"
# Rates are bilinear in C, so central-difference truncation error is zero;
# round-off ~ eps*|R|/h ~ 1e-10 relative for h = 1e-6. 1e-6 catches any
# missing or wrongly scaled forward/reverse Jacobian term.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Kinetics import RxnKinetics

    path = "tests/integration/data/pfr_test_pure_comp.json"
    dh = np.array([-4.0e4])
    kin = RxnKinetics(path=path, k_params=[50.0], ea_params=[1.0e4],
                      rxn_list=['A + B --> C'], keq_params=[3.0],
                      delta_hrxn=[-4.0e4], tref_hrxn=298.15)
    names = list(kin.partic_species)
    vals = {'A': 0.9, 'B': 1.4, 'C': 0.6}
    conc = np.array([vals[n] for n in names], dtype=float)

    worst = 0.0
    for temp in (298.15, 345.0):
        jac = np.asarray(kin.get_rxn_rates(conc, temp, overall_rates=True,
                                           jac=True, delta_hrxn=dh),
                         dtype=float)

        def rates(c):
            return np.asarray(kin.get_rxn_rates(c, temp, overall_rates=True,
                                                delta_hrxn=dh), dtype=float)

        n = conc.size
        fd = np.zeros((n, n))
        h = 1e-6
        for k in range(n):
            cp = conc.copy(); cp[k] += h
            cm = conc.copy(); cm[k] -= h
            fd[:, k] = (rates(cp) - rates(cm)) / (2 * h)

        if jac.shape != fd.shape:
            return float('inf')
        scale = max(float(np.max(np.abs(fd))), 1e-300)
        worst = max(worst, float(np.max(np.abs(jac - fd))) / scale)
    return float(worst)

```
</details>


## #24: High: [Drying] Condensed-phase energy balance doubles latent heat

Category: energy_balance · touched: `PharmaPy/Drying_Model.py`


### i24_c1: For the stated adiabatic, no-heat-transfer case, evaporation removes latent heat from the condensed phase, so its sensible enthalpy rate is the negative of the evaporated mass rate times latent heat.

**Statement.** With no gas-to-solid heat transfer, no heat loss and no convection, the condensed-phase (solid + liquid) enthalpy of a bed element may only fall by the latent heat taken away by the evaporated mass, i.e. one latent heat per kilogram evaporated.

$$
\left[\rho_s(1-\varepsilon)c_{p,s} + \varepsilon S \rho_l c_{p,l}\right]\frac{dT_c}{dt} = -\sum_{i\in vol}\dot m_i\,\Delta H^{vap}_i + h a_V (T_g - T_c),\quad h=0
$$

**Symbols.** rho_s: solid density [kg/m^3]; epsilon: cake porosity [-]; c_{p,s}: solid heat capacity [J/kg/K]; S: liquid saturation [-]; rho_l: liquid density [kg/m^3]; c_{p,l}: liquid mass heat capacity [J/kg/K]; T_c: condensed-phase temperature [K]; t: time [s]; dot m_i: mass drying rate of volatile i per bed volume [kg/m^3/s]; Delta H^vap_i: mass latent heat of vaporization of i [J/kg]; h: gas-solid heat transfer coefficient [W/m^2/K] (set to 0); a_V: specific interfacial area [m^2/m^3]; T_g: gas temperature [K]

**Assumptions.**
- Local thermal equilibrium between the solid and the liquid in the cake (a single condensed temperature)
- Evaporation enthalpy is supplied entirely by the condensed phase at the mass latent heat Delta H^vap_i(T_c)
- Heat transfer and heat-loss coefficients are zero, so latent heat is the only enthalpy sink
- Gas velocity is zero, so there is no convective contribution
- Phase property callables are replaced by constant-valued stubs; rho_l is held fixed

**Code under test.** PharmaPy/Drying_Model.py: Drying.energy_balance

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Mujumdar, Handbook of Industrial Drying (heat balance for evaporation); Bird, Stewart & Lightfoot, Transport Phenomena (energy balance)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 24
KIND = "balance_closure"
STATEMENT = ("With no gas-to-solid heat transfer, no heat loss and no convection, the condensed-phase "
             "(solid + liquid) enthalpy of a bed element may only fall by the latent heat taken away "
             "by the evaporated mass, i.e. one latent heat per kilogram evaporated.")
EQUATION = r"\left[\rho_s(1-\varepsilon)c_{p,s} + \varepsilon S \rho_l c_{p,l}\right]\frac{dT_c}{dt} = -\sum_{i\in vol}\dot m_i\,\Delta H^{vap}_i + h a_V (T_g - T_c),\quad h=0"
SYMBOLS = ("rho_s: solid density [kg/m^3]; epsilon: cake porosity [-]; c_{p,s}: solid heat capacity [J/kg/K]; "
           "S: liquid saturation [-]; rho_l: liquid density [kg/m^3]; c_{p,l}: liquid mass heat capacity [J/kg/K]; "
           "T_c: condensed-phase temperature [K]; t: time [s]; dot m_i: mass drying rate of volatile i per bed volume "
           "[kg/m^3/s]; Delta H^vap_i: mass latent heat of vaporization of i [J/kg]; h: gas-solid heat transfer "
           "coefficient [W/m^2/K] (set to 0); a_V: specific interfacial area [m^2/m^3]; T_g: gas temperature [K]")
ASSUMPTIONS = [
    "Local thermal equilibrium between the solid and the liquid in the cake (a single condensed temperature)",
    "Evaporation enthalpy is supplied entirely by the condensed phase at the mass latent heat Delta H^vap_i(T_c)",
    "Heat transfer and heat-loss coefficients are zero, so latent heat is the only enthalpy sink",
    "Gas velocity is zero, so there is no convective contribution",
    "Phase property callables are replaced by constant-valued stubs; rho_l is held fixed",
]
REFERENCE = "Mujumdar, Handbook of Industrial Drying (heat balance for evaporation); Bird, Stewart & Lightfoot, Transport Phenomena (energy balance)"
# Algebraic evaluation with no solver: only round-off, so a tolerance of 1e-6 is generous.
# A spurious factor on the latent term gives a residual of order 1.
TOLERANCE = 1e-6


def residual() -> float:
    import sys
    from types import ModuleType, SimpleNamespace
    import numpy as np
    try:
        import assimulo.problem  # noqa: F401
        import assimulo.solvers  # noqa: F401
    except Exception:
        a = ModuleType("assimulo"); p = ModuleType("assimulo.problem")
        s = ModuleType("assimulo.solvers"); e = ModuleType("assimulo.exception")
        p.Explicit_Problem = object; s.CVode = object; e.TerminateSimulation = Exception
        sys.modules.setdefault("assimulo", a); sys.modules.setdefault("assimulo.problem", p)
        sys.modules.setdefault("assimulo.solvers", s); sys.modules.setdefault("assimulo.exception", e)
    from PharmaPy.Drying_Model import Drying

    N = 3
    d = Drying(number_nodes=N, supercrit_names=["nitrogen"])
    d.idx_volatiles = np.array([0, 2]); d.idx_supercrit = np.array([1]); d.num_volatiles = 2
    d.porosity = 0.4; d.rho_sol = 1200.0; d.cp_sol = 900.0
    d.h_T_j = 0.0; d.a_V = 100.0
    d.dz = np.full(N, 0.01)
    rho_l = 850.0; cp_l = 2500.0; cp_g = 1040.0
    dH = np.array([2.26e6, 0.85e6])  # [J/kg]
    d.rho_liq = np.full(N, rho_l)
    d.Vapor_1 = SimpleNamespace(
        mw=np.array([28.0, 28.0, 28.0]),
        getCp=lambda temp, mass_frac, basis: np.full(np.size(temp), cp_g),
        getHeatVaporization=lambda temp, basis: dH.copy())
    d.Liquid_1 = SimpleNamespace(
        getCp=lambda temp, mass_frac, basis: np.full(np.size(temp), cp_l))

    temp_gas = np.full(N, 310.0); temp_sol = np.array([300.0, 302.0, 305.0])
    satur = np.array([0.3, 0.5, 0.8])
    y_gas = np.tile([0.05, 0.90, 0.05], (N, 1))
    x_liq = np.array([[0.6, 0.4], [0.5, 0.5], [0.3, 0.7]])
    u_gas = np.zeros(N); rho_gas = np.full(N, 1.1)
    dry = np.array([[1e-3, 0.0, 2e-3], [3e-3, 0.0, 1e-3], [5e-4, 0.0, 4e-3]])
    inputs = {"temp": 310.0, "mass_frac": np.array([0.0, 1.0, 0.0])}

    _, dTc = d.energy_balance(0.0, temp_gas.copy(), temp_sol.copy(), satur.copy(),
                              y_gas.copy(), x_liq.copy(), u_gas, rho_gas,
                              dry.copy(), inputs)
    dTc = np.asarray(dTc, dtype=float)
    C = d.rho_sol * (1 - d.porosity) * d.cp_sol + d.porosity * satur * rho_l * cp_l
    latent = dry[:, 0] * dH[0] + dry[:, 2] * dH[1]
    expected = -latent / C
    return float(np.max(np.abs(dTc - expected) / np.maximum(np.abs(expected), 1e-300)))

```
</details>


### i24_c2: With fixed liquid density and no liquid flux, the liquid inventory and each volatile-component inventory decrease at their respective drying rates. If liquid mass fractions initially sum to one, their derivative sum is zero.

**Statement.** Liquid held in the cake loses total mass and the mass of each volatile species at exactly the drying rates; equivalently the liquid mass fractions stay summed to one.

$$
\varepsilon\rho_l\frac{dS}{dt} = -\sum_i \dot m_i,\qquad \varepsilon\rho_l\left(S\frac{dx_i}{dt} + x_i\frac{dS}{dt}\right) = -\dot m_i
$$

**Symbols.** epsilon: cake porosity [-]; rho_l: liquid density [kg/m^3]; S: saturation [-]; x_i: liquid mass fraction of volatile i [-]; dot m_i: mass drying rate of i per bed volume [kg/m^3/s]; t: time [s]

**Assumptions.**
- Liquid density does not depend on composition here (rho_l is held fixed), so d(rho_l)/dt = 0
- Liquid is immobile in the drying stage: no convective liquid flux
- Only the volatile species evaporate; the supercritical species has zero drying rate
- Saturation lies strictly inside (0, 1), so the code's clipping is inactive

**Code under test.** PharmaPy/Drying_Model.py: Drying.material_balance

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena (species continuity equation)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 24
KIND = "balance_closure"
STATEMENT = ("Liquid held in the cake loses total mass and the mass of each volatile species at exactly "
             "the drying rates; equivalently the liquid mass fractions stay summed to one.")
EQUATION = r"\varepsilon\rho_l\frac{dS}{dt} = -\sum_i \dot m_i,\qquad \varepsilon\rho_l\left(S\frac{dx_i}{dt} + x_i\frac{dS}{dt}\right) = -\dot m_i"
SYMBOLS = ("epsilon: cake porosity [-]; rho_l: liquid density [kg/m^3]; S: saturation [-]; x_i: liquid mass "
           "fraction of volatile i [-]; dot m_i: mass drying rate of i per bed volume [kg/m^3/s]; t: time [s]")
ASSUMPTIONS = [
    "Liquid density does not depend on composition here (rho_l is held fixed), so d(rho_l)/dt = 0",
    "Liquid is immobile in the drying stage: no convective liquid flux",
    "Only the volatile species evaporate; the supercritical species has zero drying rate",
    "Saturation lies strictly inside (0, 1), so the code's clipping is inactive",
]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena (species continuity equation)"
# Algebraic evaluation with no solver: only round-off, so the tolerance is 1e-6.
TOLERANCE = 1e-6


def residual() -> float:
    import sys
    from types import ModuleType
    import numpy as np
    try:
        import assimulo.problem  # noqa: F401
        import assimulo.solvers  # noqa: F401
    except Exception:
        a = ModuleType("assimulo"); p = ModuleType("assimulo.problem")
        s = ModuleType("assimulo.solvers"); e = ModuleType("assimulo.exception")
        p.Explicit_Problem = object; s.CVode = object; e.TerminateSimulation = Exception
        sys.modules.setdefault("assimulo", a); sys.modules.setdefault("assimulo.problem", p)
        sys.modules.setdefault("assimulo.solvers", s); sys.modules.setdefault("assimulo.exception", e)
    from PharmaPy.Drying_Model import Drying

    N = 3
    d = Drying(number_nodes=N, supercrit_names=["nitrogen"])
    d.idx_volatiles = np.array([0, 2]); d.idx_supercrit = np.array([1]); d.num_volatiles = 2
    d.porosity = 0.45
    rho_l = 870.0
    d.rho_liq = np.full(N, rho_l)
    d.dz = np.full(N, 0.01)

    satur = np.array([0.3, 0.55, 0.85])
    x_liq = np.array([[0.6, 0.4], [0.25, 0.75], [0.9, 0.1]])
    y_gas = np.tile([0.05, 0.90, 0.05], (N, 1))
    dry = np.array([[1e-3, 0.0, 2e-3], [3e-3, 0.0, 1e-3], [5e-4, 0.0, 4e-3]])
    out = d.material_balance(0.0, satur.copy(), np.full(N, 310.0), np.full(N, 300.0),
                             y_gas.copy(), x_liq.copy(), np.zeros(N), np.full(N, 1.1),
                             dry.copy(), {"mass_frac": np.array([0.0, 1.0, 0.0])})
    dS = np.asarray(out[0], dtype=float)
    dx = np.asarray(out[2], dtype=float)  # (N, n_vol)

    m_vol = dry[:, [0, 2]]
    scale = np.max(np.abs(m_vol))
    res = []
    total = d.porosity * rho_l * dS + m_vol.sum(axis=1)
    res.append(np.max(np.abs(total)) / scale)
    species = d.porosity * rho_l * (satur[:, None] * dx + x_liq * dS[:, None]) + m_vol
    res.append(np.max(np.abs(species)) / scale)
    # Sum of fractions conserved: sum_i dx_i/dt = 0, compared with the per-species magnitude
    res.append(np.max(np.abs(dx.sum(axis=1))) / max(np.max(np.abs(dx)), 1e-300))
    return float(max(res))

```
</details>


### i24_c3: With zero evaporation, convection, and heat loss, interphase heat transfer is an equal and opposite energy source for the condensed phase and sink for the gas. At fixed gas holdup, the gas storage term uses constant-volume heat capacity.

**Statement.** With no evaporation, no convection and no heat loss, the heat the condensed phase gains equals the convective gas-to-solid transfer h a_V (T_g - T_c), and the gas loses the same amount, so total bed energy is conserved.

$$
C_c\frac{dT_c}{dt} = h a_V (T_g - T_c),\qquad \varepsilon(1-S)\rho_g c_{v,g}\frac{dT_g}{dt} + C_c\frac{dT_c}{dt} = 0
$$

**Symbols.** C_c = rho_s(1-eps)c_{p,s} + eps S rho_l c_{p,l}: condensed heat capacity per bed volume [J/m^3/K]; T_c, T_g: condensed and gas temperatures [K]; h: heat transfer coefficient [W/m^2/K]; a_V: specific area [m^2/m^3]; eps: porosity [-]; S: saturation [-]; rho_g: gas density [kg/m^3]; c_{v,g} = c_{p,g} - R/M: gas constant-volume heat capacity [J/kg/K]; R = 8.314 J/mol/K; M: gas molar mass [kg/mol]

**Assumptions.**
- Drying rate is zero, so there are no latent or sensible evaporation terms
- Gas velocity is zero and the heat-loss terms are zero
- Gas holdup is modelled at fixed pore volume (internal-energy basis, c_v = c_p - R/M, ideal gas)
- All gas species share one molar mass, so the mixture molar mass is unambiguous
- Phase property callables are replaced by constant-valued stubs

**Code under test.** PharmaPy/Drying_Model.py: Drying.energy_balance

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena (energy balance, interphase heat transfer)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 24
KIND = "balance_closure"
STATEMENT = ("With no evaporation, no convection and no heat loss, the heat the condensed phase gains "
             "equals the convective gas-to-solid transfer h a_V (T_g - T_c), and the gas loses the same "
             "amount, so total bed energy is conserved.")
EQUATION = r"C_c\frac{dT_c}{dt} = h a_V (T_g - T_c),\qquad \varepsilon(1-S)\rho_g c_{v,g}\frac{dT_g}{dt} + C_c\frac{dT_c}{dt} = 0"
SYMBOLS = ("C_c = rho_s(1-eps)c_{p,s} + eps S rho_l c_{p,l}: condensed heat capacity per bed volume [J/m^3/K]; "
           "T_c, T_g: condensed and gas temperatures [K]; h: heat transfer coefficient [W/m^2/K]; a_V: specific "
           "area [m^2/m^3]; eps: porosity [-]; S: saturation [-]; rho_g: gas density [kg/m^3]; c_{v,g} = c_{p,g} - R/M: "
           "gas constant-volume heat capacity [J/kg/K]; R = 8.314 J/mol/K; M: gas molar mass [kg/mol]")
ASSUMPTIONS = [
    "Drying rate is zero, so there are no latent or sensible evaporation terms",
    "Gas velocity is zero and the heat-loss terms are zero",
    "Gas holdup is modelled at fixed pore volume (internal-energy basis, c_v = c_p - R/M, ideal gas)",
    "All gas species share one molar mass, so the mixture molar mass is unambiguous",
    "Phase property callables are replaced by constant-valued stubs",
]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena (energy balance, interphase heat transfer)"
# Algebraic evaluation with no solver: only round-off, so the tolerance is 1e-6.
TOLERANCE = 1e-6


def residual() -> float:
    import sys
    from types import ModuleType, SimpleNamespace
    import numpy as np
    try:
        import assimulo.problem  # noqa: F401
        import assimulo.solvers  # noqa: F401
    except Exception:
        a = ModuleType("assimulo"); p = ModuleType("assimulo.problem")
        s = ModuleType("assimulo.solvers"); e = ModuleType("assimulo.exception")
        p.Explicit_Problem = object; s.CVode = object; e.TerminateSimulation = Exception
        sys.modules.setdefault("assimulo", a); sys.modules.setdefault("assimulo.problem", p)
        sys.modules.setdefault("assimulo.solvers", s); sys.modules.setdefault("assimulo.exception", e)
    from PharmaPy.Drying_Model import Drying

    N = 3
    d = Drying(number_nodes=N, supercrit_names=["nitrogen"])
    d.idx_volatiles = np.array([0, 2]); d.idx_supercrit = np.array([1]); d.num_volatiles = 2
    d.porosity = 0.4; d.rho_sol = 1200.0; d.cp_sol = 900.0
    d.h_T_j = 10.0; d.a_V = 150.0
    d.dz = np.full(N, 0.01)
    rho_l = 850.0; cp_l = 2500.0; cp_g = 1040.0; mw = 28.0  # [g/mol]
    d.rho_liq = np.full(N, rho_l)
    d.Vapor_1 = SimpleNamespace(
        mw=np.array([mw, mw, mw]),
        getCp=lambda temp, mass_frac, basis: np.full(np.size(temp), cp_g),
        getHeatVaporization=lambda temp, basis: np.array([2.26e6, 0.85e6]))
    d.Liquid_1 = SimpleNamespace(
        getCp=lambda temp, mass_frac, basis: np.full(np.size(temp), cp_l))

    temp_gas = np.full(N, 330.0); temp_sol = np.array([300.0, 310.0, 320.0])
    satur = np.array([0.3, 0.5, 0.8])
    y_gas = np.tile([0.05, 0.90, 0.05], (N, 1))
    x_liq = np.array([[0.6, 0.4], [0.5, 0.5], [0.3, 0.7]])
    rho_gas = np.full(N, 1.1)
    dry = np.zeros((N, 3))
    inputs = {"temp": 330.0, "mass_frac": np.array([0.0, 1.0, 0.0])}

    dTg, dTc = d.energy_balance(0.0, temp_gas.copy(), temp_sol.copy(), satur.copy(),
                                y_gas.copy(), x_liq.copy(), np.zeros(N), rho_gas,
                                dry, inputs)
    dTg = np.asarray(dTg, dtype=float); dTc = np.asarray(dTc, dtype=float)

    Q = d.h_T_j * d.a_V * (temp_gas - temp_sol)  # [W/m^3]
    Cc = d.rho_sol * (1 - d.porosity) * d.cp_sol + d.porosity * satur * rho_l * cp_l
    cv_g = cp_g - 8.314 / (mw / 1000.0)
    Cg = d.porosity * (1 - satur) * rho_gas * cv_g
    r1 = np.abs(Cc * dTc - Q) / np.abs(Q)
    r2 = np.abs(Cg * dTg + Cc * dTc) / np.abs(Q)
    return float(max(np.max(r1), np.max(r2)))

```
</details>


## #25: High: [Containers] Mixer slurry energy balance weights liquid enthalpy by total slurry Cp

Category: energy_balance · touched: `PharmaPy/Containers.py`


### i25_c1: For a well-mixed, adiabatic liquid holdup with inlet composition equal to tank composition and no outlet, the mass-basis enthalpy balance gives the stated temperature rate.

**Statement.** For a well-mixed liquid holdup fed at the holdup composition, the total energy balance d(mh)/dt = F h_in with dm/dt = F fixes the temperature rate as dT/dt = F (h_in - h) / (m * dh/dT), all on a consistent mass basis.

$$
\frac{dT}{dt} = \frac{F\,[\hat h(T_{in}, w) - \hat h(T, w)]}{m\,\left(\partial \hat h/\partial T\right)_w}
$$

**Symbols.** T: holdup temperature [K]; T_in: inlet temperature [K]; F: inlet mass flow [kg/s]; m: holdup mass [kg]; w: mass-fraction vector shared by inlet and holdup [-]; \hat h: specific (per kg) liquid enthalpy [J/kg]; (\partial \hat h/\partial T)_w: mass-basis heat capacity [J/kg/K], evaluated by central finite difference of \hat h

**Assumptions.**
- Well-mixed, adiabatic liquid holdup with no outlet (semibatch collector)
- Inlet composition equals holdup composition, so dw/dt = 0 and composition terms in dh/dt vanish
- Pressure/volume work negligible (enthalpy balance for a liquid)
- Enthalpy is a function of T and w only

**Code under test.** DynamicCollector.energy_balance(time, fracs, mass, temp, u_inputs), compared against the enthalpy-balance rate with c_p estimated by a central difference of LiquidPhase.getEnthalpy.

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena (macroscopic energy balance)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("For a well-mixed liquid holdup fed at the holdup composition, the total "
             "energy balance d(mh)/dt = F h_in with dm/dt = F fixes the temperature rate "
             "as dT/dt = F (h_in - h) / (m * dh/dT), all on a consistent mass basis.")
EQUATION = r"\frac{dT}{dt} = \frac{F\,[\hat h(T_{in}, w) - \hat h(T, w)]}{m\,\left(\partial \hat h/\partial T\right)_w}"
SYMBOLS = ("T: holdup temperature [K]; T_in: inlet temperature [K]; F: inlet mass flow [kg/s]; "
           "m: holdup mass [kg]; w: mass-fraction vector shared by inlet and holdup [-]; "
           "\\hat h: specific (per kg) liquid enthalpy [J/kg]; (\\partial \\hat h/\\partial T)_w: "
           "mass-basis heat capacity [J/kg/K], evaluated by central finite difference of \\hat h")
ASSUMPTIONS = [
    "Well-mixed, adiabatic liquid holdup with no outlet (semibatch collector)",
    "Inlet composition equals holdup composition, so dw/dt = 0 and composition terms in dh/dt vanish",
    "Pressure/volume work negligible (enthalpy balance for a liquid)",
    "Enthalpy is a function of T and w only",
]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena (macroscopic energy balance)"
# Algebraic check; the only error is the central finite-difference error on a
# polynomial cp (O(delta^2 cp'') ~ 1e-10 relative) plus roundoff, so 1e-6 is a safe
# separator. A mole/mass basis mix-up changes the result by a factor of ~MW/1000.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Containers import DynamicCollector
    from PharmaPy.Streams import LiquidStream
    from PharmaPy.Phases import LiquidPhase

    path = "tests/integration/data/pfr_test_pure_comp.json"
    w = np.array([0.1, 0.2, 0.3, 0.4])
    F = 2.0        # kg/s
    m = 5.0        # kg
    T_in = 340.0   # K

    inlet = LiquidStream(path, temp=T_in, mass_flow=F, mass_frac=w)
    col = DynamicCollector()
    col.Inlet = inlet
    liq = LiquidPhase(path, temp=300.0, mass=m, mass_frac=w)
    col.Phases = (liq,)

    ref = LiquidPhase(path, temp=300.0, mass=1.0, mass_frac=w)

    def h(T):
        return float(np.squeeze(ref.getEnthalpy(temp=T, temp_ref=298.15,
                                                mass_frac=w, basis='mass')))

    u = {'mass_flow': F, 'mass_frac': w, 'temp': T_in}
    worst = 0.0
    for T_tank in (300.0, 320.0, 360.0):
        got = float(np.squeeze(col.energy_balance(0.0, w, m, T_tank, u)))
        d = 1e-2
        cp_mass = (h(T_tank + d) - h(T_tank - d)) / (2 * d)
        expected = F * (h(T_in) - h(T_tank)) / (m * cp_mass)
        worst = max(worst, abs(got - expected) / max(abs(expected), 1e-12))
    return worst

```
</details>


### i25_c2: In a nonreactive semibatch holdup with no outlet, each species accumulates at its inlet mass flow; normalized inlet and tank mass fractions imply that their derivatives sum to zero.

**Statement.** In a semibatch liquid holdup with no outlet and no reaction, the mass of each species accumulates at exactly its inlet mass flow, and mass fractions keep summing to one.

$$
\frac{d(m w_i)}{dt} = w_i \frac{dm}{dt} + m \frac{dw_i}{dt} = F\,w_{in,i}\ \ \forall i, \qquad \sum_i \frac{dw_i}{dt} = 0
$$

**Symbols.** m: holdup mass [kg]; w_i: holdup mass fraction of species i [-]; w_{in,i}: inlet mass fraction of species i [-]; F: inlet mass flow [kg/s]; t: time [s]

**Assumptions.**
- Well-mixed holdup, single liquid phase
- No outlet stream and no chemical reaction
- Inlet and holdup mass fractions each sum to one

**Code under test.** DynamicCollector.material_balances(time, fracs, mass, u_inputs), with species accumulation reconstructed as w_tank*dm/dt + m*dw/dt.

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Felder & Rousseau, Elementary Principles of Chemical Processes (general balance equation)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("In a semibatch liquid holdup with no outlet and no reaction, the mass of each "
             "species accumulates at exactly its inlet mass flow, and mass fractions keep "
             "summing to one.")
EQUATION = r"\frac{d(m w_i)}{dt} = w_i \frac{dm}{dt} + m \frac{dw_i}{dt} = F\,w_{in,i}\ \ \forall i, \qquad \sum_i \frac{dw_i}{dt} = 0"
SYMBOLS = ("m: holdup mass [kg]; w_i: holdup mass fraction of species i [-]; w_{in,i}: inlet mass "
           "fraction of species i [-]; F: inlet mass flow [kg/s]; t: time [s]")
ASSUMPTIONS = [
    "Well-mixed holdup, single liquid phase",
    "No outlet stream and no chemical reaction",
    "Inlet and holdup mass fractions each sum to one",
]
REFERENCE = "Felder & Rousseau, Elementary Principles of Chemical Processes (general balance equation)"
# Pure algebra on a few floats, so roundoff is ~1e-15; 1e-6 flags any real violation.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Containers import DynamicCollector
    from PharmaPy.Streams import LiquidStream

    path = "tests/integration/data/pfr_test_pure_comp.json"
    w_in = np.array([0.1, 0.2, 0.3, 0.4])
    w_tank = np.array([0.4, 0.05, 0.25, 0.3])
    F = 3.0   # kg/s
    m = 7.0   # kg

    inlet = LiquidStream(path, temp=310.0, mass_flow=F, mass_frac=w_in)
    col = DynamicCollector()
    col.Inlet = inlet

    u = {'mass_flow': F, 'mass_frac': w_in, 'temp': 310.0}
    out = np.asarray(col.material_balances(0.0, w_tank, m, u), dtype=float)
    n = len(w_in)
    dw = out[:n]
    dm = out[n]

    species_rate = w_tank * dm + m * dw     # kg/s
    expected = F * w_in
    scale = F
    r1 = np.max(np.abs(species_rate - expected)) / scale
    r2 = abs(dm - F) / scale
    r3 = abs(np.sum(dw)) / (F / m)
    return float(max(r1, r2, r3))

```
</details>


### i25_c3: Adiabatic batch mixing without reaction or phase change conserves total mass, each species’ mass, and total enthalpy.

**Statement.** Adiabatic batch mixing of liquid charges conserves total mass, each species' mass, and total enthalpy.

$$
M=\sum_k m_k,\quad M w_i=\sum_k m_k w_{k,i},\quad \sum_k m_k \hat h(T_k, w_k) = M\,\hat h(T_{out}, w)
$$

**Symbols.** m_k: mass of inlet charge k [kg]; w_{k,i}: mass fraction of species i in charge k [-]; T_k: temperature of charge k [K]; M: mixed mass [kg]; w: mixed mass-fraction vector [-]; T_out: mixed temperature [K]; \hat h: specific liquid enthalpy, mass basis, reference 298.15 K [J/kg]

**Assumptions.**
- Adiabatic, isobaric mixing with no reaction and no phase change
- Liquid enthalpy depends on T and composition only (same thermo model for all charges)
- Common enthalpy reference temperature for all streams

**Code under test.** Mixer.solve_unit() in batch mode, exercising Mixer.balances() mass, composition, and enthalpy calculations.

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Felder & Rousseau, Elementary Principles of Chemical Processes (energy balances on nonreactive processes)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("Adiabatic batch mixing of liquid charges conserves total mass, each species' mass, "
             "and total enthalpy.")
EQUATION = r"M=\sum_k m_k,\quad M w_i=\sum_k m_k w_{k,i},\quad \sum_k m_k \hat h(T_k, w_k) = M\,\hat h(T_{out}, w)"
SYMBOLS = ("m_k: mass of inlet charge k [kg]; w_{k,i}: mass fraction of species i in charge k [-]; "
           "T_k: temperature of charge k [K]; M: mixed mass [kg]; w: mixed mass-fraction vector [-]; "
           "T_out: mixed temperature [K]; \\hat h: specific liquid enthalpy, mass basis, reference 298.15 K [J/kg]")
ASSUMPTIONS = [
    "Adiabatic, isobaric mixing with no reaction and no phase change",
    "Liquid enthalpy depends on T and composition only (same thermo model for all charges)",
    "Common enthalpy reference temperature for all streams",
]
REFERENCE = "Felder & Rousseau, Elementary Principles of Chemical Processes (energy balances on nonreactive processes)"
# The outlet T comes from scipy.optimize.newton (step tol 1.48e-8 K), so the enthalpy
# residual is ~cp*1e-8/|h| ~ 1e-10 relative; 1e-6 separates solver noise from real errors.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.Containers import Mixer
    from PharmaPy.Phases import LiquidPhase

    path = "tests/integration/data/pfr_test_pure_comp.json"
    m1, m2 = 2.0, 5.0
    w1 = np.array([0.1, 0.2, 0.3, 0.4])
    w2 = np.array([0.5, 0.1, 0.05, 0.35])
    T1, T2 = 300.0, 355.0

    l1 = LiquidPhase(path, temp=T1, mass=m1, mass_frac=w1)
    l2 = LiquidPhase(path, temp=T2, mass=m2, mass_frac=w2)

    mixer = Mixer()
    mixer.Inlets = [l1, l2]
    M, w_out, T_out = mixer.solve_unit()
    M = float(np.squeeze(M))
    w_out = np.asarray(w_out, dtype=float).ravel()
    T_out = float(np.squeeze(T_out))

    ref = LiquidPhase(path, temp=300.0, mass=1.0, mass_frac=w1)

    def h(T, w):
        return float(np.squeeze(ref.getEnthalpy(temp=T, temp_ref=298.15,
                                                mass_frac=np.asarray(w), basis='mass')))

    M_exp = m1 + m2
    sp_exp = m1 * w1 + m2 * w2
    r_mass = abs(M - M_exp) / M_exp
    r_sp = np.max(np.abs(M * w_out - sp_exp)) / M_exp

    H_in = m1 * h(T1, w1) + m2 * h(T2, w2)
    H_out = M_exp * h(T_out, sp_exp / M_exp)
    scale = abs(m1 * h(T1, w1)) + abs(m2 * h(T2, w2))
    r_h = abs(H_in - H_out) / max(scale, 1e-12)
    return float(max(r_mass, r_sp, r_h))

```
</details>


## #29: High: [SolidLiquidSep] Deliquoring species advection is non-conservative

Category: conservation · touched: `PharmaPy/SolidLiquidSep.py`


### i29_c1: Conservation of liquid in the reduced cake: the integrated saturation rate equals the negative outlet flux; for uniform reduced saturation and a linear gas-pressure profile, Darcy flux is independent of axial position and cell count.

**Statement.** In the Wakeman reduced deliquoring model, the drainage rate of the whole cake equals the Darcy liquid flux at the outlet, -S_R^3.4 dp*/dz*, and does not depend on the number of axial cells. When pressure at both faces is purely capillary and blocked, total saturation is conserved.

$$
\sum_i \Delta z^*_i \frac{dS_{R,i}}{d\theta} = -q^*_{out},\quad q^* = -S_R^{3.4}\frac{\partial p_l^*}{\partial z^*},\quad p_l^* = \frac{p_g - p_{th} S_R^{-1/\lambda}}{p_{th}}
$$

**Symbols.** S_R: reduced saturation (S-S_inf)/(1-S_inf) [-]; theta: reduced time [-]; z^*: axial coordinate z/L in [0,1] [-]; Delta z^*_i: reduced cell width [-]; q^*: dimensionless Darcy liquid flux [-]; p_l^*: liquid pressure / p_th [-]; p_g: gas pressure [Pa]; p_th: threshold (entry) pressure [Pa]; lambda = 5: pore-size index [-]

**Assumptions.**
- Incompressible liquid, rigid cake, Darcy flow with Wakeman relative permeability k_rl = S_R^3.4 (lambda=5)
- No liquid flux through the top face (z*=0)
- Capillary pressure gradient is zero at the outlet face (outlet saturation equals that of the last cell)
- Gas pressure is linear in z*; z* spans the full cake height [0, 1], so dp_g/dz* = p_g(1) - p_g(0)
- Uniform reduced-saturation field in case A, so the only driving force is the gas pressure gradient

**Code under test.** PharmaPy/SolidLiquidSep.py:DeliquoringStep.material_balance

**Kind** convergence; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Wakeman, R. J. (1979), low-pressure dewatering kinetics of incompressible filter cakes; Destro et al. (2021), Chem. Eng. Sci. 244, 116803

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 29
KIND = "convergence"
STATEMENT = ("In the Wakeman reduced deliquoring model, the drainage rate of the whole cake equals the Darcy "
             "liquid flux at the outlet, -S_R^3.4 dp*/dz*, and does not depend on the number of axial cells. "
             "When pressure at both faces is purely capillary and blocked, total saturation is conserved.")
EQUATION = r"\sum_i \Delta z^*_i \frac{dS_{R,i}}{d\theta} = -q^*_{out},\quad q^* = -S_R^{3.4}\frac{\partial p_l^*}{\partial z^*},\quad p_l^* = \frac{p_g - p_{th} S_R^{-1/\lambda}}{p_{th}}"
SYMBOLS = ("S_R: reduced saturation (S-S_inf)/(1-S_inf) [-]; theta: reduced time [-]; z^*: axial coordinate z/L in [0,1] [-]; "
           "Delta z^*_i: reduced cell width [-]; q^*: dimensionless Darcy liquid flux [-]; p_l^*: liquid pressure / p_th [-]; "
           "p_g: gas pressure [Pa]; p_th: threshold (entry) pressure [Pa]; lambda = 5: pore-size index [-]")
ASSUMPTIONS = [
    "Incompressible liquid, rigid cake, Darcy flow with Wakeman relative permeability k_rl = S_R^3.4 (lambda=5)",
    "No liquid flux through the top face (z*=0)",
    "Capillary pressure gradient is zero at the outlet face (outlet saturation equals that of the last cell)",
    "Gas pressure is linear in z*; z* spans the full cake height [0, 1], so dp_g/dz* = p_g(1) - p_g(0)",
    "Uniform reduced-saturation field in case A, so the only driving force is the gas pressure gradient",
]
REFERENCE = ("Wakeman, R. J. (1979), low-pressure dewatering kinetics of incompressible filter cakes; "
             "Destro et al. (2021), Chem. Eng. Sci. 244, 116803")
# Algebraic evaluation of a right-hand side only. Cancellation between pressure terms
# of order 10 is about 1e-13 relative, so 1e-8 separates roundoff from any O(1) or factor-N error.
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.SolidLiquidSep import DeliquoringStep

    worst = 0.0
    p_th = 2.0e4      # [Pa]
    p_top = 1.6e5     # [Pa], gas pressure at z*=0
    p_bot = 1.01325e5 # [Pa], gas pressure at z*=1
    num_species = 2
    for n in (5, 12):
        unit = DeliquoringStep(num_nodes=n)
        z_faces = np.linspace(0.0, 1.0, n + 1)
        unit.delta_z = np.diff(z_faces)
        unit.p_thresh = p_th
        unit.sat_inf = 0.15

        # Case A: uniform S_R, linear gas pressure -> uniform Darcy flux everywhere
        unit.p_gas = np.linspace(p_top, p_bot, n + 1)
        s_red = 0.6
        sat = np.full(n, s_red)
        conc = np.zeros((n, num_species))
        d = np.asarray(unit.material_balance(0.0, sat, conc), dtype=float).reshape(n, 1 + num_species)
        dS = d[:, 0]
        q_expected = s_red**3.4 * (p_top - p_bot) / p_th  # -k_rl * dp*/dz*, length of z* is 1
        total = float(unit.delta_z @ dS)
        worst = max(worst, abs(total + q_expected) / q_expected)
        # Interior cells: same flux in and out, so no change in saturation
        scale_cell = q_expected / unit.delta_z[0]
        worst = max(worst, float(np.max(np.abs(dS[1:]))) / scale_cell)
        # Top cell loses exactly q/dz
        worst = max(worst, abs(dS[0] + q_expected / unit.delta_z[0]) / scale_cell)

        # Case B: purely capillary redistribution with blocked faces -> total saturation conserved
        unit.p_gas = np.full(n + 1, p_bot)
        sat_b = np.linspace(0.9, 0.3, n)
        d_b = np.asarray(unit.material_balance(0.0, sat_b, conc), dtype=float).reshape(n, 1 + num_species)
        dS_b = d_b[:, 0]
        scale_b = float(np.sum(np.abs(unit.delta_z * dS_b)))
        if scale_b > 0:
            worst = max(worst, abs(float(unit.delta_z @ dS_b)) / scale_b)
    return float(worst)

```
</details>


### i29_c2: For the stated uniform-saturation, constant-flux case, species concentration is advected at the interstitial velocity corresponding to the liquid flux, and a linear concentration profile has a constant interior rate of change.

**Statement.** In reduced deliquoring coordinates, species concentration is carried at the interstitial velocity q*(1-S_inf)/S. Here q* = -S_R^3.4 dp*/dz* is the grid-independent Darcy flux and S = S_inf + (1-S_inf) S_R is the actual saturation.

$$
\frac{\partial c^*}{\partial \theta} = -\frac{q^*(1-S_\infty)}{S_\infty + (1-S_\infty)S_R}\frac{\partial c^*}{\partial z^*},\qquad q^* = -S_R^{3.4}\frac{\partial p_g/p_{th}}{\partial z^*}
$$

**Symbols.** c^*: reduced species concentration [-]; theta: reduced time t*k*p_th/(mu*L^2*eps*(1-S_inf)) [-]; z^*: z/L in [0,1] [-]; q^*: dimensionless Darcy flux [-]; S_R: reduced saturation [-]; S_inf: irreducible saturation [-]; p_g: gas pressure [Pa]; p_th: threshold pressure [Pa]

**Assumptions.**
- Species balance d(S c)/dt + d(u c)/dz = 0 combined with the saturation balance gives pure advection at u/(eps S)
- Uniform reduced saturation and linear gas pressure, so q* is the same at every face and the capillary gradient vanishes
- Concentration is linear in z*, so the first-order upwind gradient is exact
- No liquid enters through the top face, so the top cell's concentration does not change

**Code under test.** PharmaPy/SolidLiquidSep.py:DeliquoringStep.material_balance

**Kind** dimensional; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Wakeman, R. J. (1979), dewatering kinetics of filter cakes; Destro et al. (2021), Chem. Eng. Sci. 244, 116803

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 29
KIND = "dimensional"
STATEMENT = ("In reduced deliquoring coordinates, species concentration is carried at the interstitial "
             "velocity q*(1-S_inf)/S. Here q* = -S_R^3.4 dp*/dz* is the grid-independent Darcy flux and "
             "S = S_inf + (1-S_inf) S_R is the actual saturation.")
EQUATION = r"\frac{\partial c^*}{\partial \theta} = -\frac{q^*(1-S_\infty)}{S_\infty + (1-S_\infty)S_R}\frac{\partial c^*}{\partial z^*},\qquad q^* = -S_R^{3.4}\frac{\partial p_g/p_{th}}{\partial z^*}"
SYMBOLS = ("c^*: reduced species concentration [-]; theta: reduced time t*k*p_th/(mu*L^2*eps*(1-S_inf)) [-]; "
           "z^*: z/L in [0,1] [-]; q^*: dimensionless Darcy flux [-]; S_R: reduced saturation [-]; "
           "S_inf: irreducible saturation [-]; p_g: gas pressure [Pa]; p_th: threshold pressure [Pa]")
ASSUMPTIONS = [
    "Species balance d(S c)/dt + d(u c)/dz = 0 combined with the saturation balance gives pure advection at u/(eps S)",
    "Uniform reduced saturation and linear gas pressure, so q* is the same at every face and the capillary gradient vanishes",
    "Concentration is linear in z*, so the first-order upwind gradient is exact",
    "No liquid enters through the top face, so the top cell's concentration does not change",
]
REFERENCE = ("Wakeman, R. J. (1979), dewatering kinetics of filter cakes; "
             "Destro et al. (2021), Chem. Eng. Sci. 244, 116803")
# Algebraic RHS evaluation; the linear profile makes upwind exact. Roundoff is about 1e-13, and a
# missing 1/dz or a wrong velocity factor gives O(1) errors, so 1e-8 separates them.
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.SolidLiquidSep import DeliquoringStep

    worst = 0.0
    p_th = 2.0e4       # [Pa]
    p_top = 1.6e5      # [Pa]
    p_bot = 1.01325e5  # [Pa]
    slopes = np.array([0.3, -0.2])  # [-], dc*/dz* for two species
    for n, s_inf, s_red in ((6, 0.15, 0.6), (15, 0.3, 0.4)):
        unit = DeliquoringStep(num_nodes=n)
        z_faces = np.linspace(0.0, 1.0, n + 1)
        z_cent = 0.5 * (z_faces[1:] + z_faces[:-1])
        unit.delta_z = np.diff(z_faces)
        unit.p_thresh = p_th
        unit.sat_inf = s_inf
        unit.p_gas = np.linspace(p_top, p_bot, n + 1)

        sat = np.full(n, s_red)
        conc = 0.1 + np.outer(z_cent, slopes)  # linear profiles
        d = np.asarray(unit.material_balance(0.0, sat, conc), dtype=float).reshape(n, 1 + len(slopes))
        dC = d[:, 1:]

        q = s_red**3.4 * (p_top - p_bot) / p_th            # Darcy flux in reduced units
        s_actual = s_inf + (1.0 - s_inf) * s_red
        vel = q * (1.0 - s_inf) / s_actual                 # interstitial velocity in theta units
        expected_interior = -vel * slopes                  # dc*/dtheta for i >= 1
        scale = vel * np.max(np.abs(slopes))
        worst = max(worst, float(np.max(np.abs(dC[1:] - expected_interior))) / scale)
        worst = max(worst, float(np.max(np.abs(dC[0]))) / scale)
    return float(worst)

```
</details>


### i29_c3: For constant-pressure cake filtration with series cake and medium resistance, the filtrate mass rate follows the Ruth/Darcy relation. With no other liquid source or sink, filtrate gain equals liquid-holdup loss.

**Statement.** In a constant-pressure batch cake filter, the filtrate mass rate follows the Ruth/Darcy law. Mass gained by the filtrate equals mass lost by the liquid held above the cake.

$$
\frac{dm_f}{dt} = \rho\frac{dV}{dt} = \frac{\rho A \Delta P}{\mu\left(\alpha c V/A + R_m\right)},\quad V = m_f/\rho,\qquad \frac{dm_f}{dt} + \frac{dm_{up}}{dt} = 0
$$

**Symbols.** m_f: filtrate mass [kg]; m_up: liquid mass remaining above/in the cake [kg]; V: filtrate volume [m^3]; rho: liquid density [kg/m^3]; A: filter area [m^2]; Delta P: pressure drop [Pa]; mu: liquid viscosity [Pa s]; alpha: specific cake resistance [m/kg]; c: dry cake mass per filtrate volume [kg/m^3]; R_m: medium resistance [1/m]

**Assumptions.**
- Incompressible cake (constant alpha) at constant pressure drop
- Cake resistance and medium resistance act in series (Ruth equation)
- Liquid is only transferred between the slurry/cake holdup and the filtrate; there is no other source or sink
- Constant liquid density and viscosity

**Code under test.** PharmaPy/SolidLiquidSep.py:Filter.material_balance

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Ruth, B. F. (1935), Studies in filtration; McCabe, Smith & Harriott, Unit Operations of Chemical Engineering (cake filtration)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 29
KIND = "balance_closure"
STATEMENT = ("In a constant-pressure batch cake filter, the filtrate mass rate follows the Ruth/Darcy law. "
             "Mass gained by the filtrate equals mass lost by the liquid held above the cake.")
EQUATION = r"\frac{dm_f}{dt} = \rho\frac{dV}{dt} = \frac{\rho A \Delta P}{\mu\left(\alpha c V/A + R_m\right)},\quad V = m_f/\rho,\qquad \frac{dm_f}{dt} + \frac{dm_{up}}{dt} = 0"
SYMBOLS = ("m_f: filtrate mass [kg]; m_up: liquid mass remaining above/in the cake [kg]; V: filtrate volume [m^3]; "
           "rho: liquid density [kg/m^3]; A: filter area [m^2]; Delta P: pressure drop [Pa]; mu: liquid viscosity [Pa s]; "
           "alpha: specific cake resistance [m/kg]; c: dry cake mass per filtrate volume [kg/m^3]; R_m: medium resistance [1/m]")
ASSUMPTIONS = [
    "Incompressible cake (constant alpha) at constant pressure drop",
    "Cake resistance and medium resistance act in series (Ruth equation)",
    "Liquid is only transferred between the slurry/cake holdup and the filtrate; there is no other source or sink",
    "Constant liquid density and viscosity",
]
REFERENCE = "Ruth, B. F. (1935), Studies in filtration; McCabe, Smith & Harriott, Unit Operations of Chemical Engineering (cake filtration)"
# Pure algebraic evaluation of the ODE right-hand side; only float64 roundoff (~1e-15) is expected.
TOLERANCE = 1e-9


def residual() -> float:
    import numpy as np
    from PharmaPy.SolidLiquidSep import Filter

    worst = 0.0
    diam = 0.1  # [m]
    unit = Filter(station_diam=diam, alpha=1e10)
    area = np.pi * diam**2 / 4.0  # [m^2], independent recomputation
    rho, mu = 870.0, 1.2e-3       # [kg/m^3], [Pa s]
    unit.physical_props = [rho, mu, 0.03, 1500.0]
    unit.c_solids = 25.0          # [kg/m^3 filtrate]
    for alpha, r_m, dP in ((2e10, 5e9, 2e5), (7e11, 1e9, 5e4)):
        unit.params = (alpha, r_m)
        for m_f in (0.0, 0.05, 0.4):
            m_up = 1.0 - m_f
            out = np.asarray(unit.material_balance(0.0, [m_f, m_up], dP), dtype=float)
            vol = m_f / rho
            dVdt = area * dP / (mu * (alpha * unit.c_solids * vol / area + r_m))
            expected = rho * dVdt
            worst = max(worst, abs(out[0] - expected) / abs(expected))
            worst = max(worst, abs(out[0] + out[1]) / abs(expected))
    return float(worst)

```
</details>


## #30: High: [DynamicExtraction] Stage equilibrium relation is not normalized

Category: conservation · touched: `PharmaPy/DynamicExtraction.py`


### i30_c1: For a stage with constant phase holdups and flows, each component’s accumulation equals its net convective inflow; differentiating the Murphree relation gives the corresponding heavy-phase composition rate.

**Statement.** In every stage of the counter-current dynamic extractor, the rate of change of each component's holdup (light plus heavy phase) equals the net convective inflow of that component. The heavy-phase rate comes from differentiating the Murphree stage relation, and the returned algebraic residual must be zero for states that satisfy that relation.

$$
H_R\frac{dx_{j,i}}{dt}+H_E\frac{dy_{j,i}}{dt}=L\,x_{j-1,i}+V\,y_{j+1,i}-L\,x_{j,i}-V\,y_{j,i},\qquad x_{j,i}=x_{j-1,i}+E\left(\frac{y_{j,i}}{K_i}-x_{j-1,i}\right)
$$

**Symbols.** H_R: light-phase molar holdup per stage [mol]; H_E: heavy-phase molar holdup per stage [mol]; x_{j,i}: light-phase mole fraction of species i leaving stage j [-] (x_0 = light inlet); y_{j,i}: heavy-phase mole fraction leaving stage j [-] (y_{N+1} = heavy inlet); L: light-phase molar flow [mol/s]; V: heavy-phase molar flow [mol/s]; K_i = y*/x distribution coefficient [-]; E: Murphree stage efficiency on the light phase [-]; t: time [s]

**Assumptions.**
- Constant molar holdups H_R, H_E in each stage and constant phase flows L, V between stages (the model's dilute/constant-flow assumption)
- Composition-independent constant K_i supplied through k_fun
- Inlet compositions are time-invariant, so dx_0/dt = 0
- Light phase = 'feed', entering stage 1; heavy phase = 'solvent', entering stage N
- The cases use N=1,2 (with E<1) and N=3 (with E=1) so that the Murphree derivative coupling is exact

**Code under test.** DynamicExtractor.get_augmented_arrays; DynamicExtractor.material_balances

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Seader, Henley & Roper, Separation Process Principles (equilibrium-stage material balances and Murphree efficiency)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("In every stage of the counter-current dynamic extractor, the rate of change of each "
             "component's holdup (light plus heavy phase) equals the net convective inflow of that "
             "component. The heavy-phase rate comes from differentiating the Murphree stage relation, "
             "and the returned algebraic residual must be zero for states that satisfy that relation.")
EQUATION = r"H_R\frac{dx_{j,i}}{dt}+H_E\frac{dy_{j,i}}{dt}=L\,x_{j-1,i}+V\,y_{j+1,i}-L\,x_{j,i}-V\,y_{j,i},\qquad x_{j,i}=x_{j-1,i}+E\left(\frac{y_{j,i}}{K_i}-x_{j-1,i}\right)"
SYMBOLS = ("H_R: light-phase molar holdup per stage [mol]; H_E: heavy-phase molar holdup per stage [mol]; "
           "x_{j,i}: light-phase mole fraction of species i leaving stage j [-] (x_0 = light inlet); "
           "y_{j,i}: heavy-phase mole fraction leaving stage j [-] (y_{N+1} = heavy inlet); "
           "L: light-phase molar flow [mol/s]; V: heavy-phase molar flow [mol/s]; "
           "K_i = y*/x distribution coefficient [-]; E: Murphree stage efficiency on the light phase [-]; t: time [s]")
ASSUMPTIONS = ["Constant molar holdups H_R, H_E in each stage and constant phase flows L, V between stages (the model's dilute/constant-flow assumption)",
               "Composition-independent constant K_i supplied through k_fun",
               "Inlet compositions are time-invariant, so dx_0/dt = 0",
               "Light phase = 'feed', entering stage 1; heavy phase = 'solvent', entering stage N",
               "The cases use N=1,2 (with E<1) and N=3 (with E=1) so that the Murphree derivative coupling is exact"]
REFERENCE = "Seader, Henley & Roper, Separation Process Principles (equilibrium-stage material balances and Murphree efficiency)"
# Purely algebraic evaluation (no solver), so only round-off is expected: about 1e-14 relative.
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.DynamicExtraction import DynamicExtractor

    K = np.array([2.0, 0.5, 1.3])

    def kf(x_light, x_heavy, temp):
        return K.copy()

    L, V = 2.5, 1.7          # mol/s
    HR, HE = 10.0, 6.0       # mol
    x_in = np.array([0.6, 0.3, 0.1])
    y_in = np.array([0.05, 0.15, 0.8])
    rng = np.random.default_rng(0)

    worst = 0.0
    for n, E in [(1, 0.6), (2, 0.7), (3, 1.0)]:
        ex = DynamicExtractor(num_stages=n, k_fun=kf, eff=E)
        ex.target_states = {'light_phase': 'feed', 'heavy_phase': 'solvent'}

        x = rng.uniform(0.2, 0.5, (n, 3))
        xprev = np.vstack([x_in, x[:-1]])
        m = K / E
        # Murphree (light phase): x_j = x_{j-1} + E (y_j/K - x_{j-1})  ->  y_j
        y = K * (x - (1 - E) * xprev) / E
        ynext = np.vstack([y[1:], y_in])
        temp = np.full(n, 305.0)

        inputs = {'feed': {'Inlet': {'mole_frac': x_in, 'mole_flow': L, 'temp': 300.0}},
                  'solvent': {'Inlet': {'mole_frac': y_in, 'mole_flow': V, 'temp': 310.0}}}
        di_states = {'x_i': x, 'y_i': y, 'temp': temp, 'u_int': np.zeros(n)}
        augm = ex.get_augmented_arrays(di_states, inputs)
        dx, alg = ex.material_balances(0.0, x_i=x, y_i=y,
                                       holdup_light=np.full(n, HR),
                                       holdup_heavy=np.full(n, HE),
                                       u_int=np.zeros(n), temp=temp,
                                       di_sdot=None, augm_arrays=augm)
        dx = np.asarray(dx, dtype=float)
        alg = np.asarray(alg, dtype=float)

        # dy_j/dt from differentiating the Murphree relation (dx_0/dt = 0)
        dy = m * dx
        if n > 1:
            dy[1:] -= m * (1 - E) * dx[:-1]

        lhs = HR * dx + HE * dy
        rhs = L * xprev + V * ynext - L * x - V * y
        scale = max(np.max(np.abs(L * xprev)), np.max(np.abs(V * ynext)),
                    np.max(np.abs(L * x)), np.max(np.abs(V * y)), 1e-30)
        worst = max(worst, float(np.max(np.abs(lhs - rhs))) / scale)
        worst = max(worst, float(np.max(np.abs(alg))) / max(np.max(np.abs(y)), 1e-30))

    return worst

```
</details>


### i30_c2: For an adiabatic stage with constant flows, the internal-energy inventory rate equals the net enthalpy flow. The model’s inventory constraint relates that inventory to phase holdups and molar enthalpies.

**Statement.** For each stage, dU/dt equals the enthalpy carried in by the light stream from the previous stage (or the feed) and by the heavy stream from the next stage (or the solvent), minus the enthalpy of the two streams leaving. Each enthalpy is evaluated at its own stream's composition and temperature. The stage internal energy is the sum of the two phase holdups times their molar enthalpies at the stage temperature.

$$
\frac{dU_j}{dt}=L\,h(x_{j-1},T_{j-1})+V\,h(y_{j+1},T_{j+1})-L\,h(x_j,T_j)-V\,h(y_j,T_j),\qquad U_j=H_R\,h(x_j,T_j)+H_E\,h(y_j,T_j)
$$

**Symbols.** U_j: internal energy (enthalpy) inventory of stage j [J]; h(z,T): liquid molar enthalpy [J/mol]; x_j, y_j: light/heavy-phase mole-fraction vectors leaving stage j [-]; T_j: stage temperature [K], T_0 = light (feed) inlet temperature, T_{N+1} = heavy (solvent) inlet temperature; L, V: light/heavy molar flows [mol/s]; H_R, H_E: light/heavy holdups [mol]

**Assumptions.**
- Adiabatic stages with no shaft work, and U taken as H for liquids (negligible pv work)
- Constant flows and holdups, as in the model
- Light phase = 'feed' (enters stage 1), heavy phase = 'solvent' (enters stage N)
- A stub phase with ideal linear enthalpy h = sum_i z_i (h0_i + cp_i (T - 298.15)) is used, so the expected values are independent of PharmaPy thermo

**Code under test.** DynamicExtractor.get_augmented_arrays; DynamicExtractor.energy_balances

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Seader, Henley & Roper, Separation Process Principles (equilibrium-stage energy balance)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("For each stage, dU/dt equals the enthalpy carried in by the light stream from the previous "
             "stage (or the feed) and by the heavy stream from the next stage (or the solvent), minus the "
             "enthalpy of the two streams leaving. Each enthalpy is evaluated at its own stream's "
             "composition and temperature. The stage internal energy is the sum of the two phase holdups "
             "times their molar enthalpies at the stage temperature.")
EQUATION = r"\frac{dU_j}{dt}=L\,h(x_{j-1},T_{j-1})+V\,h(y_{j+1},T_{j+1})-L\,h(x_j,T_j)-V\,h(y_j,T_j),\qquad U_j=H_R\,h(x_j,T_j)+H_E\,h(y_j,T_j)"
SYMBOLS = ("U_j: internal energy (enthalpy) inventory of stage j [J]; h(z,T): liquid molar enthalpy [J/mol]; "
           "x_j, y_j: light/heavy-phase mole-fraction vectors leaving stage j [-]; T_j: stage temperature [K], "
           "T_0 = light (feed) inlet temperature, T_{N+1} = heavy (solvent) inlet temperature; "
           "L, V: light/heavy molar flows [mol/s]; H_R, H_E: light/heavy holdups [mol]")
ASSUMPTIONS = ["Adiabatic stages with no shaft work, and U taken as H for liquids (negligible pv work)",
               "Constant flows and holdups, as in the model",
               "Light phase = 'feed' (enters stage 1), heavy phase = 'solvent' (enters stage N)",
               "A stub phase with ideal linear enthalpy h = sum_i z_i (h0_i + cp_i (T - 298.15)) is used, so the expected values are independent of PharmaPy thermo"]
REFERENCE = "Seader, Henley & Roper, Separation Process Principles (equilibrium-stage energy balance)"
# Algebraic evaluation only; round-off is about 1e-14 relative.
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.DynamicExtraction import DynamicExtractor

    cp = np.array([120.0, 80.0, 150.0])     # J/mol/K
    h0 = np.array([-1000.0, 500.0, -200.0])  # J/mol

    def h(z, T):
        z = np.atleast_2d(np.asarray(z, float))
        T = np.asarray(T, float).reshape(-1)
        return (z @ cp) * (T - 298.15) + z @ h0

    class _Phase:
        def getEnthalpy(self, mole_frac=None, temp=None, basis='mole', **kw):
            return h(mole_frac, temp)

    def kf(x_light, x_heavy, temp):
        return np.array([2.0, 0.5, 1.3])

    L, V = 2.5, 1.7
    HR, HE = 10.0, 6.0
    Tf, Ts = 290.0, 330.0
    x_in = np.array([0.6, 0.3, 0.1])
    y_in = np.array([0.05, 0.15, 0.8])
    rng = np.random.default_rng(1)

    worst = 0.0
    for n in (1, 3):
        ex = DynamicExtractor(num_stages=n, k_fun=kf, eff=1.0)
        ex.Liquid_1 = _Phase()
        ex.target_states = {'light_phase': 'feed', 'heavy_phase': 'solvent'}

        x = rng.uniform(0.1, 0.6, (n, 3))
        y = rng.uniform(0.1, 0.6, (n, 3))
        T = np.linspace(300.0, 320.0, n)
        u = rng.uniform(-5e4, 5e4, n)

        inputs = {'feed': {'Inlet': {'mole_frac': x_in, 'mole_flow': L, 'temp': Tf}},
                  'solvent': {'Inlet': {'mole_frac': y_in, 'mole_flow': V, 'temp': Ts}}}
        di_states = {'x_i': x, 'y_i': y, 'temp': T, 'u_int': u}
        augm = ex.get_augmented_arrays(di_states, inputs)
        du, teq = ex.energy_balances(0.0, x_i=x, y_i=y,
                                     holdup_light=np.full(n, HR),
                                     holdup_heavy=np.full(n, HE),
                                     u_int=u, temp=T, di_sdot=None,
                                     augm_arrays=augm)
        du = np.asarray(du, float).reshape(-1)
        teq = np.asarray(teq, float).reshape(-1)

        xprev = np.vstack([x_in, x[:-1]])
        Tprev = np.hstack([Tf, T[:-1]])
        ynext = np.vstack([y[1:], y_in])
        Tnext = np.hstack([T[1:], Ts])

        t_in_l = L * h(xprev, Tprev)
        t_in_h = V * h(ynext, Tnext)
        t_out_l = L * h(x, T)
        t_out_h = V * h(y, T)
        exp_du = t_in_l + t_in_h - t_out_l - t_out_h
        sc1 = max(np.max(np.abs(np.hstack([t_in_l, t_in_h, t_out_l, t_out_h]))), 1e-30)
        worst = max(worst, float(np.max(np.abs(du - exp_du))) / sc1)

        exp_teq = HR * h(x, T) + HE * h(y, T) - u
        sc2 = max(np.max(np.abs(np.hstack([HR * h(x, T), HE * h(y, T), u]))), 1e-30)
        worst = max(worst, float(np.max(np.abs(teq - exp_teq))) / sc2)

    return worst

```
</details>


### i30_c3: At steady state, each component’s net convective flow into every stage is zero. For ideal stages with constant distribution coefficients, the component equations form a linear counter-current cascade.

**Statement.** A counter-current equilibrium cascade at steady state, with constant K, constant flows and ideal stages, has the composition profile given by the stage balances (Kremser system). When the extractor is evaluated at that profile, every component holdup must have zero time derivative.

$$
0=L\,x_{j-1,i}+V K_i x_{j+1,i}-(L+VK_i)\,x_{j,i}\ \ (x_{0}=x^{in},\ K_i x_{N+1,i}\equiv y^{in}_i)\ \Rightarrow\ \frac{dx_{j,i}}{dt}=0
$$

**Symbols.** x_{j,i}: light-phase mole fraction leaving stage j [-]; y_{j,i}=K_i x_{j,i}: heavy-phase mole fraction [-]; K_i: constant distribution coefficient [-]; L, V: light/heavy molar flows [mol/s]; x^{in}, y^{in}: light (feed) and heavy (solvent) inlet compositions [-]; N: number of stages

**Assumptions.**
- Ideal stages (E = 1) with constant composition-independent K_i
- Constant molar flows and holdups (dilute/constant-flow model)
- Light phase = 'feed' enters stage 1 and heavy phase = 'solvent' enters stage N
- The species are decoupled (linear system per species), so the steady profile need not have fractions summing to one; the model equations are linear in x and do not use that closure

**Code under test.** DynamicExtractor.get_augmented_arrays; DynamicExtractor.material_balances

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Seader, Henley & Roper, Separation Process Principles (Kremser method for countercurrent cascades)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("A counter-current equilibrium cascade at steady state, with constant K, constant flows and "
             "ideal stages, has the composition profile given by the stage balances (Kremser system). "
             "When the extractor is evaluated at that profile, every component holdup must have zero "
             "time derivative.")
EQUATION = r"0=L\,x_{j-1,i}+V K_i x_{j+1,i}-(L+VK_i)\,x_{j,i}\ \ (x_{0}=x^{in},\ K_i x_{N+1,i}\equiv y^{in}_i)\ \Rightarrow\ \frac{dx_{j,i}}{dt}=0"
SYMBOLS = ("x_{j,i}: light-phase mole fraction leaving stage j [-]; y_{j,i}=K_i x_{j,i}: heavy-phase mole fraction [-]; "
           "K_i: constant distribution coefficient [-]; L, V: light/heavy molar flows [mol/s]; "
           "x^{in}, y^{in}: light (feed) and heavy (solvent) inlet compositions [-]; N: number of stages")
ASSUMPTIONS = ["Ideal stages (E = 1) with constant composition-independent K_i",
               "Constant molar flows and holdups (dilute/constant-flow model)",
               "Light phase = 'feed' enters stage 1 and heavy phase = 'solvent' enters stage N",
               "The species are decoupled (linear system per species), so the steady profile need not have fractions summing to one; the model equations are linear in x and do not use that closure"]
REFERENCE = "Seader, Henley & Roper, Separation Process Principles (Kremser method for countercurrent cascades)"
# The steady profile comes from a direct dense linear solve (round-off about 1e-14), so 1e-8 separates noise from real errors.
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.DynamicExtraction import DynamicExtractor

    K = np.array([2.0, 0.5, 1.3])

    def kf(x_light, x_heavy, temp):
        return K.copy()

    L, V = 2.0, 1.5
    HR, HE = 8.0, 5.0
    x_in = np.array([0.6, 0.3, 0.1])
    y_in = np.array([0.05, 0.15, 0.8])

    worst = 0.0
    for n in (1, 4):
        x = np.zeros((n, 3))
        for i in range(3):
            A = np.zeros((n, n))
            b = np.zeros(n)
            for j in range(n):
                A[j, j] = -(L + V * K[i])
                if j > 0:
                    A[j, j - 1] = L
                else:
                    b[j] -= L * x_in[i]
                if j < n - 1:
                    A[j, j + 1] = V * K[i]
                else:
                    b[j] -= V * y_in[i]
            x[:, i] = np.linalg.solve(A, b)
        y = K * x
        temp = np.full(n, 300.0)

        ex = DynamicExtractor(num_stages=n, k_fun=kf, eff=1.0)
        ex.target_states = {'light_phase': 'feed', 'heavy_phase': 'solvent'}
        inputs = {'feed': {'Inlet': {'mole_frac': x_in, 'mole_flow': L, 'temp': 300.0}},
                  'solvent': {'Inlet': {'mole_frac': y_in, 'mole_flow': V, 'temp': 300.0}}}
        di_states = {'x_i': x, 'y_i': y, 'temp': temp, 'u_int': np.zeros(n)}
        augm = ex.get_augmented_arrays(di_states, inputs)
        dx, alg = ex.material_balances(0.0, x_i=x, y_i=y,
                                       holdup_light=np.full(n, HR),
                                       holdup_heavy=np.full(n, HE),
                                       u_int=np.zeros(n), temp=temp,
                                       di_sdot=None, augm_arrays=augm)
        dx = np.asarray(dx, float)
        # convert to component accumulation rate [mol/s] using effective holdup
        acc = dx * (HR + HE * K)
        scale = max(L * np.max(np.abs(x_in)), V * np.max(np.abs(y_in)), 1e-30)
        worst = max(worst, float(np.max(np.abs(acc))) / scale)

    return worst

```
</details>


## #46: High: [Crystallizers] MSMPR concentration balance uses solid density in the liquid transfer term

Category: conservation · touched: `PharmaPy/Crystallizers.py`


### i46_c1: For a semibatch crystallizer with no outlet, each liquid species inventory plus target crystals accumulates at the feed rate; total liquid-plus-crystal mass accumulation equals total feed mass.

**Statement.** In a semibatch crystallizer the time derivatives returned by the material balance must close the species and total-mass inventories: accumulation in liquid plus crystals equals what the feed brings in.

$$
\frac{d(V_L c_j)}{dt} + \delta_{j,t}\,\rho_s k_v \frac{d\mu_3}{dt} = \phi_{in} Q c_{in,j} + \delta_{j,t}\,\rho_s k_v Q \mu_{3,in},\qquad \rho_L\frac{dV_L}{dt} + \rho_s k_v\frac{d\mu_3}{dt} = \phi_{in} Q \rho_{L,in} + \rho_s k_v Q \mu_{3,in}
$$

**Symbols.** V_L: liquid volume [m^3]; c_j: liquid mass concentration of species j [kg/m^3]; \delta_{j,t}: 1 if j is the crystallizing target, else 0; rho_s: crystal density [kg/m^3]; k_v: volume shape factor [-]; mu_3: total third moment of the tank CSD [m^3]; Q: feed volumetric flow [m^3/s]; phi_in = 1 - k_v mu_{3,in}: feed liquid volume fraction [-]; c_{in,j}: feed liquid concentration [kg/m^3]; mu_{3,in}: feed third moment per feed volume [m^3/m^3]; rho_L, rho_{L,in}: tank and feed liquid densities [kg/m^3]

**Assumptions.**
- No outlet stream (semibatch); feed contains liquid plus crystals of pure target compound
- Crystals consist only of the target species and have constant density rho_s
- Tank liquid density rho_L is constant at the instant considered
- Crystal volume is k_v times the third moment of the size distribution
- Moments method, distribution states on a total basis in um^n; feed moments in um^n per m^3 of feed

**Code under test.** PharmaPy/Crystallizers.py: SemibatchCryst.material_balances

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (population and mass balances for crystallizers)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("In a semibatch crystallizer the time derivatives returned by the material balance must close "
             "the species and total-mass inventories: accumulation in liquid plus crystals equals what the feed brings in.")
EQUATION = r"\frac{d(V_L c_j)}{dt} + \delta_{j,t}\,\rho_s k_v \frac{d\mu_3}{dt} = \phi_{in} Q c_{in,j} + \delta_{j,t}\,\rho_s k_v Q \mu_{3,in},\qquad \rho_L\frac{dV_L}{dt} + \rho_s k_v\frac{d\mu_3}{dt} = \phi_{in} Q \rho_{L,in} + \rho_s k_v Q \mu_{3,in}"
SYMBOLS = ("V_L: liquid volume [m^3]; c_j: liquid mass concentration of species j [kg/m^3]; "
           "\\delta_{j,t}: 1 if j is the crystallizing target, else 0; rho_s: crystal density [kg/m^3]; "
           "k_v: volume shape factor [-]; mu_3: total third moment of the tank CSD [m^3]; "
           "Q: feed volumetric flow [m^3/s]; phi_in = 1 - k_v mu_{3,in}: feed liquid volume fraction [-]; "
           "c_{in,j}: feed liquid concentration [kg/m^3]; mu_{3,in}: feed third moment per feed volume [m^3/m^3]; "
           "rho_L, rho_{L,in}: tank and feed liquid densities [kg/m^3]")
ASSUMPTIONS = [
    "No outlet stream (semibatch); feed contains liquid plus crystals of pure target compound",
    "Crystals consist only of the target species and have constant density rho_s",
    "Tank liquid density rho_L is constant at the instant considered",
    "Crystal volume is k_v times the third moment of the size distribution",
    "Moments method, distribution states on a total basis in um^n; feed moments in um^n per m^3 of feed",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (population and mass balances for crystallizers)"
TOLERANCE = 1e-8  # purely algebraic evaluation of one RHS; only float round-off (~1e-15 relative) expected


def residual() -> float:
    import numpy as np
    from PharmaPy.Crystallizers import SemibatchCryst

    class Kin:
        def get_kinetics(self, comp, temp, kv, mu):
            return 1.0e6, 0.05, 0.0  # nucleation [#/m3/s], growth [um/s], dissolution [um/s]

        def alpha_fn(self, conc):
            return 1.0

    class Liq:
        def updatePhase(self, **kw):
            pass

    class Sol:
        kv = 0.5

    cr = SemibatchCryst.__new__(SemibatchCryst)
    cr.scale = 1.0
    cr.method = 'moments'
    cr.basis = 'mass_conc'
    cr.num_distr = 4
    cr.rad = 5.0  # um
    cr.kron_jtg = np.array([1.0, 0.0])
    cr.Liquid_1 = Liq()
    cr.Solid_1 = Sol()
    cr._Kinetics = Kin()

    kv = 0.5
    rho_l, rho_s, rho_l_in = 1000.0, 1500.0, 980.0
    rhos = [np.array([rho_l, rho_s]), np.array([rho_l_in, None])]

    Q = 2.0e-6
    mu_in = np.array([1e11, 1e13, 1e15, 1e17])  # um^n / m^3 feed
    solid_vfrac_in = kv * mu_in[3] * 1e-18
    phi_in0 = 1.0 - solid_vfrac_in
    phi_in = np.array([phi_in0, 1.0 - phi_in0])
    c_in = np.array([120.0, 860.0])

    u_inputs = {'Inlet': {'vol_flow': Q, 'distrib': mu_in},
                'Liquid_1': {'mass_conc': c_in}}

    distrib = np.array([1e8, 1e10, 1e12, 1e14])  # um^n total
    mu_n = distrib * (1e-6) ** np.arange(4)  # m^n total
    c = np.array([100.0, 880.0])
    V = 1.0e-3

    dmat, transf = cr.material_balances(0.0, None, u_inputs, rhos, mu_n=mu_n,
                                        distrib=distrib, mass_conc=c, temp=300.0,
                                        temp_ht=None, vol=V, phi_in=phi_in)
    dmat = np.asarray(dmat, dtype=float)
    dmu3_m3 = dmat[3] * 1e-18  # m^3/s
    dc = dmat[4:6]
    dV = dmat[6]

    solid_in = rho_s * Q * solid_vfrac_in  # kg/s of crystals fed
    scale = max(abs(phi_in0 * Q * c_in[0]), solid_in, abs(float(np.ravel(transf)[0])), 1e-30)

    res = []
    for j in range(2):
        d = 1.0 if j == 0 else 0.0
        lhs = V * dc[j] + c[j] * dV + d * rho_s * kv * dmu3_m3
        rhs = phi_in0 * Q * c_in[j] + d * solid_in
        res.append(abs(lhs - rhs) / max(scale, abs(phi_in0 * Q * c_in[j])))
    lhs_m = rho_l * dV + rho_s * kv * dmu3_m3
    rhs_m = phi_in0 * Q * rho_l_in + solid_in
    res.append(abs(lhs_m - rhs_m) / max(abs(rhs_m), 1e-30))
    return float(max(res))

```
</details>


### i46_c2: For a well-mixed MSMPR at fixed slurry volume, the rate of change of each species inventory per slurry volume equals inlet minus outlet species flow, with crystals contributing to the target inventory.

**Statement.** In a constant-volume MSMPR crystallizer the volumetric derivatives returned by the material balance must close each species inventory (liquid plus crystals) per unit slurry volume against in/out flows.

$$
\phi\frac{dc_j}{dt} + c_j\frac{d\phi}{dt} + \delta_{j,t}\rho_s k_v\frac{d\mu_3}{dt} = \frac{1}{\tau}\Big[\phi_{in}c_{in,j} + \delta_{j,t}\rho_s(1-\phi_{in}) - \phi c_j - \delta_{j,t}\rho_s(1-\phi)\Big],\quad \frac{d\phi}{dt} = -k_v\frac{d\mu_3}{dt}
$$

**Symbols.** phi = 1 - k_v mu_3: tank liquid volume fraction [-]; c_j: liquid mass concentration [kg/m^3]; mu_3: third moment per slurry volume [m^3/m^3]; k_v: volume shape factor [-]; rho_s: crystal density [kg/m^3]; \delta_{j,t}: 1 for the target species else 0; tau = V/Q: residence time [s]; phi_in = 1 - k_v mu_{3,in}: feed liquid volume fraction [-]; c_{in,j}: feed liquid concentration [kg/m^3]

**Assumptions.**
- Perfectly mixed, constant slurry volume V, outlet composition equals tank composition, outflow = inflow Q
- Crystals are pure target species with constant density
- Moments method on a volumetric basis (um^n per m^3 slurry); feed moments in m^n per m^3
- Feed solids volume fraction chosen equal to the tank's (phi_in = phi) so that the volume-change treatment of the flow terms is unambiguous

**Code under test.** PharmaPy/Crystallizers.py: MSMPR.material_balances

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (MSMPR population and mass balances)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("In a constant-volume MSMPR crystallizer the volumetric derivatives returned by the material balance "
             "must close each species inventory (liquid plus crystals) per unit slurry volume against in/out flows.")
EQUATION = r"\phi\frac{dc_j}{dt} + c_j\frac{d\phi}{dt} + \delta_{j,t}\rho_s k_v\frac{d\mu_3}{dt} = \frac{1}{\tau}\Big[\phi_{in}c_{in,j} + \delta_{j,t}\rho_s(1-\phi_{in}) - \phi c_j - \delta_{j,t}\rho_s(1-\phi)\Big],\quad \frac{d\phi}{dt} = -k_v\frac{d\mu_3}{dt}"
SYMBOLS = ("phi = 1 - k_v mu_3: tank liquid volume fraction [-]; c_j: liquid mass concentration [kg/m^3]; "
           "mu_3: third moment per slurry volume [m^3/m^3]; k_v: volume shape factor [-]; rho_s: crystal density [kg/m^3]; "
           "\\delta_{j,t}: 1 for the target species else 0; tau = V/Q: residence time [s]; "
           "phi_in = 1 - k_v mu_{3,in}: feed liquid volume fraction [-]; c_{in,j}: feed liquid concentration [kg/m^3]")
ASSUMPTIONS = [
    "Perfectly mixed, constant slurry volume V, outlet composition equals tank composition, outflow = inflow Q",
    "Crystals are pure target species with constant density",
    "Moments method on a volumetric basis (um^n per m^3 slurry); feed moments in m^n per m^3",
    "Feed solids volume fraction chosen equal to the tank's (phi_in = phi) so that the volume-change treatment of the flow terms is unambiguous",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (MSMPR population and mass balances)"
TOLERANCE = 1e-8  # algebraic RHS evaluation, round-off only


def residual() -> float:
    import numpy as np
    from PharmaPy.Crystallizers import MSMPR

    class Kin:
        def get_kinetics(self, comp, temp, kv, mu):
            return 1.0e9, 0.05, 0.0  # [#/m3/s], [um/s], [um/s]

        def alpha_fn(self, conc):
            return 1.0

    class Liq:
        def updatePhase(self, **kw):
            pass

        def getDensity(self, temp=None):
            return 1000.0

    class Sol:
        kv = 0.5

    cr = MSMPR.__new__(MSMPR)
    cr.scale = 1.0
    cr.method = 'moments'
    cr.basis = 'mass_conc'
    cr.num_distr = 4
    cr.rad = 5.0  # um
    cr.kron_jtg = np.array([1.0, 0.0])
    cr.Liquid_1 = Liq()
    cr.Solid_1 = Sol()
    cr._Kinetics = Kin()

    kv = 0.5
    rho_s = 1500.0
    rhos = [np.array([1000.0, rho_s]), np.array([980.0, None])]

    V = 1.0e-3
    Q = 2.0e-6
    tau_inv = Q / V

    distrib = np.array([1e11, 1e13, 1e15, 1e17])  # um^n / m^3 slurry
    mu_n = distrib * (1e-6) ** np.arange(4)       # m^n / m^3
    phi = 1.0 - kv * mu_n[3]

    mu_in_um = np.array([5e10, 8e12, 1.2e15, 1e17])
    mu_in_m = mu_in_um * (1e-6) ** np.arange(4)
    phi_in0 = 1.0 - kv * mu_in_m[3]               # equals phi by construction
    phi_in = np.array([phi_in0, 1.0 - phi_in0])
    c_in = np.array([120.0, 860.0])
    c = np.array([100.0, 880.0])

    u_inputs = {'Inlet': {'vol_flow': Q, 'mu_n': mu_in_m},
                'Liquid_1': {'mass_conc': c_in}}

    dmat, transf = cr.material_balances(0.0, None, u_inputs, rhos, mu_n=mu_n,
                                        distrib=distrib, mass_conc=c, temp=300.0,
                                        temp_ht=None, vol=V, phi_in=phi_in)
    dmat = np.asarray(dmat, dtype=float)
    dmu3 = dmat[3] * 1e-18  # m^3/m^3/s
    dc = dmat[4:6]
    dphi = -kv * dmu3

    tr = abs(float(np.ravel(transf)[0]))
    res = []
    for j in range(2):
        d = 1.0 if j == 0 else 0.0
        lhs = phi * dc[j] + c[j] * dphi + d * rho_s * kv * dmu3
        rhs = tau_inv * (phi_in0 * c_in[j] + d * rho_s * (1 - phi_in0)
                         - phi * c[j] - d * rho_s * (1 - phi))
        scale = max(abs(tau_inv * phi_in0 * c_in[j]), tr, 1e-30)
        res.append(abs(lhs - rhs) / scale)
    return float(max(res))

```
</details>


### i46_c3: With no crystallization or stream flow, wall heat transfer is U A (T−T_j); the tank loses that heat and the jacket gains it, with each temperature rate divided by that vessel's heat capacity.

**Statement.** With no crystallization and no throughflow, the heat leaving the tank through the wetted wall equals U*A*(T - T_j) with A the geometric wetted area, and the jacket gains exactly that heat.

$$
C_{v} V \frac{dT}{dt} = -U A (T - T_j),\quad \rho_{ht} c_{p,ht} V_{ht}\frac{dT_j}{dt} = U A (T - T_j),\quad A = \pi D \frac{V}{\pi D^2/4} + A_{base}
$$

**Symbols.** C_v: volumetric heat capacity of the (solid-free) tank contents [J/m^3/K]; V: tank contents volume [m^3]; T, T_j: tank and jacket temperatures [K]; U: overall heat-transfer coefficient [W/m^2/K]; A: wetted heat-transfer area [m^2]; D: tank diameter [m]; A_base: tank base area [m^2]; rho_ht, c_{p,ht}: utility density [kg/m^3] and heat capacity [J/kg/K]; V_ht: jacket holdup volume [m^3]

**Assumptions.**
- Crystallization rate zero, feed/utility flow zero (semibatch feed clipped to machine eps, negligible)
- No crystals present (mu_3 = 0), so liquid volume = slurry volume and the capacitance is that of the liquid
- Cylindrical vessel, liquid height = V/(pi D^2/4), area = lateral wetted area + base
- Jacket holdup volume V_ht = 0.14*V_tank as specified by the MSMPR/Semibatch models (batch jacket is not checked)

**Code under test.** PharmaPy/Crystallizers.py: BatchCryst.energy_balances, MSMPR.energy_balances, SemibatchCryst.energy_balances

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Incropera & DeWitt, Fundamentals of Heat and Mass Transfer (lumped energy balance with overall U)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("With no crystallization and no throughflow, the heat leaving the tank through the wetted wall equals "
             "U*A*(T - T_j) with A the geometric wetted area, and the jacket gains exactly that heat.")
EQUATION = r"C_{v} V \frac{dT}{dt} = -U A (T - T_j),\quad \rho_{ht} c_{p,ht} V_{ht}\frac{dT_j}{dt} = U A (T - T_j),\quad A = \pi D \frac{V}{\pi D^2/4} + A_{base}"
SYMBOLS = ("C_v: volumetric heat capacity of the (solid-free) tank contents [J/m^3/K]; V: tank contents volume [m^3]; "
           "T, T_j: tank and jacket temperatures [K]; U: overall heat-transfer coefficient [W/m^2/K]; "
           "A: wetted heat-transfer area [m^2]; D: tank diameter [m]; A_base: tank base area [m^2]; "
           "rho_ht, c_{p,ht}: utility density [kg/m^3] and heat capacity [J/kg/K]; V_ht: jacket holdup volume [m^3]")
ASSUMPTIONS = [
    "Crystallization rate zero, feed/utility flow zero (semibatch feed clipped to machine eps, negligible)",
    "No crystals present (mu_3 = 0), so liquid volume = slurry volume and the capacitance is that of the liquid",
    "Cylindrical vessel, liquid height = V/(pi D^2/4), area = lateral wetted area + base",
    "Jacket holdup volume V_ht = 0.14*V_tank as specified by the MSMPR/Semibatch models (batch jacket is not checked)",
]
REFERENCE = "Incropera & DeWitt, Fundamentals of Heat and Mass Transfer (lumped energy balance with overall U)"
TOLERANCE = 1e-6  # algebraic; semibatch eps-clipped inflow contributes ~1e-10 relative


def residual() -> float:
    import numpy as np
    from PharmaPy.Crystallizers import MSMPR, SemibatchCryst, BatchCryst

    CPV = 3.0e6  # J/m3/K

    class Sol:
        kv = 0.5

    class Slur:
        vol = 1.0e-3

        def getCp(self, temp, volfracs, density, times_vliq=False):
            return CPV

        def getEnthalpy(self, temp, volfracs, density):
            return 2.0e8

    class Util:
        cp = 3500.0
        rho = 800.0

        def get_inputs(self, time):
            return {'temp_in': 285.0, 'vol_flow': 0.0}

    V = 1.0e-3
    D = 0.1
    A_base = 0.01
    U = 500.0
    T, Tj = 300.0, 290.0
    A = np.pi * D * (V / (np.pi / 4 * D ** 2)) + A_base
    Qht = U * A * (T - Tj)
    dT_exp = -Qht / (CPV * V)
    dTj_exp = Qht / (Util.rho * Util.cp * 0.14 * V)

    def setup(cls):
        cr = cls.__new__(cls)
        cr.Solid_1 = Sol()
        cr.Slurry = Slur()
        cr.controls = {}
        cr.adiabatic = False
        cr.states_uo = ['mass_conc', 'vol', 'temp', 'temp_ht']
        cr.diam_tank = D
        cr.area_base = A_base
        cr.u_ht = U
        cr.vol_tank = V
        cr._Utility = Util()
        return cr

    rhos = [np.array([1000.0, 2000.0]), np.array([1000.0, None])]
    common = dict(time=0.0, params=None, cryst_rate=0.0,
                  u_inputs={'Inlet': {'vol_flow': 0.0}}, rhos=rhos,
                  mu_n=np.zeros(4), distrib=None, mass_conc=np.array([100.0, 880.0]),
                  temp=T, temp_ht=Tj, vol=V)

    res = []
    m = setup(MSMPR)
    dT, dTj = m.energy_balances(h_in=1.0e5, **common)
    res += [abs(dT - dT_exp) / abs(dT_exp), abs(dTj - dTj_exp) / abs(dTj_exp)]

    s = setup(SemibatchCryst)
    dT, dTj = s.energy_balances(h_in=1.0e5, **common)
    res += [abs(dT - dT_exp) / abs(dT_exp), abs(dTj - dTj_exp) / abs(dTj_exp)]

    b = setup(BatchCryst)
    out = b.energy_balances(**common)
    dT = out[0] if isinstance(out, tuple) else out
    res.append(abs(float(np.ravel(dT)[0]) - dT_exp) / abs(dT_exp))

    return float(max(res))

```
</details>


## #47: High: [Crystallizers] Keep composition residuals on the mass-concentration state basis

Category: units · touched: `PharmaPy/Crystallizers.py`


### i47_c1: For a closed batch, the liquid inventory of each species changes only by transfer into the crystals. For pure target crystals, that transfer is the target species’ crystal mass formation rate.

**Statement.** In a closed batch crystallizer, every species leaving the liquid goes into the crystals: the liquid inventory of each species changes only through the crystal mass formation rate, which is set by the third-moment derivative.

$$
\frac{d(C_j V_L)}{dt} = V_L\frac{dC_j}{dt} + C_j\frac{dV_L}{dt} = -\delta_{jt}\,\rho_s k_v \frac{d\mu_3}{dt}
$$

**Symbols.** C_j: liquid mass concentration of species j [kg/m^3]; V_L: liquid volume [m^3]; delta_{jt}: 1 for the crystallizing target species, else 0; rho_s: crystal density [kg/m^3]; k_v: volume shape factor [-]; mu_3: total third moment of the crystal population [m^3] (solver state in um^3, converted with 1 um = 1e-6 m).

**Assumptions.**
- Batch vessel: no inlet or outlet flows
- Crystals are pure target species (solid mass_frac = [1,0,0,0,0])
- Solid volume equals k_v*mu_3, so solid mass equals rho_s*k_v*mu_3
- Temperature prescribed (isothermal control), so no energy state
- Primary nucleation at a finite nucleus size rad_zero = 5 um and size-independent growth

**Code under test.** BatchCryst.unit_model → BatchCryst.material_balances (moment method)

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (moment form of the population balance coupled to the solute mass balance)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 47
KIND = "balance_closure"
STATEMENT = ("In a closed batch crystallizer, every species leaving the liquid "
             "goes into the crystals: the liquid inventory of each species changes "
             "only through the crystal mass formation rate, which is set by the "
             "third-moment derivative.")
EQUATION = (r"\frac{d(C_j V_L)}{dt} = V_L\frac{dC_j}{dt} + C_j\frac{dV_L}{dt} "
            r"= -\delta_{jt}\,\rho_s k_v \frac{d\mu_3}{dt}")
SYMBOLS = ("C_j: liquid mass concentration of species j [kg/m^3]; V_L: liquid volume "
           "[m^3]; delta_{jt}: 1 for the crystallizing target species, else 0; "
           "rho_s: crystal density [kg/m^3]; k_v: volume shape factor [-]; "
           "mu_3: total third moment of the crystal population [m^3] "
           "(solver state in um^3, converted with 1 um = 1e-6 m).")
ASSUMPTIONS = [
    "Batch vessel: no inlet or outlet flows",
    "Crystals are pure target species (solid mass_frac = [1,0,0,0,0])",
    "Solid volume equals k_v*mu_3, so solid mass equals rho_s*k_v*mu_3",
    "Temperature prescribed (isothermal control), so no energy state",
    "Primary nucleation at a finite nucleus size rad_zero = 5 um and size-independent growth",
]
REFERENCE = ("Randolph & Larson, Theory of Particulate Processes (moment form of the "
             "population balance coupled to the solute mass balance)")
# Single algebraic RHS evaluation; only roundoff separates the two sides.
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.Crystallizers import BatchCryst
    from PharmaPy.Kinetics import CrystKinetics
    from PharmaPy.Phases import LiquidPhase, SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    T = 310.0  # K
    V = 2.0  # m^3 liquid
    kv = 0.5
    grid = np.array([10.0, 20.0, 40.0])  # um
    distrib = np.array([1e7, 2e7, 1e7])  # #/um

    unit = BatchCryst('A', method='moments', rad_zero=5.0,
                      controls={'temp': lambda time: T + np.zeros_like(time)})
    liquid = LiquidPhase(path, temp=T, vol=V,
                         mass_frac=[0.1, 0.1, 0.1, 0.1, 0.6])
    solid = SolidPhase(path, temp=T, x_distrib=grid, distrib=distrib, kv=kv,
                       mass_frac=[1, 0, 0, 0, 0])
    unit.Phases = (liquid, solid)

    conc = np.array(liquid.mass_conc, dtype=float).copy()  # kg/m^3
    c_sat = 0.5 * conc[unit.target_ind]  # relative supersaturation = 1
    unit.Kinetics = CrystKinetics(coeff_solub=[c_sat],
                                  nucl_prim=(1e10, 0.0, 1.0),
                                  growth=(1.0, 0.0, 1.0))
    unit.Kinetics.target_idx = unit.target_ind
    unit.num_species = len(conc)
    unit.x_grid = grid

    nd = unit.num_distr
    mu_um = np.asarray(solid.moments, dtype=float) * 1e6 ** np.arange(nd)
    states = np.concatenate((mu_um, conc, [V]))

    rhs = np.asarray(unit.unit_model(0.0, states), dtype=float)
    dmu3 = rhs[3] * 1e-18  # m^3/s
    dC = rhs[nd:nd + len(conc)]
    dV = rhs[nd + len(conc)]

    rho_s = float(np.atleast_1d(unit.Solid_1.getDensity(temp=T))[0])
    r_solid = rho_s * kv * dmu3  # kg/s, crystal mass formation

    delta = np.zeros(len(conc))
    delta[unit.target_ind] = 1.0
    d_inv = V * dC + conc * dV  # kg/s, liquid species inventory change
    viol = np.abs(d_inv + delta * r_solid)
    scale = max(abs(r_solid), 1e-30)
    return float(np.max(viol) / scale)

```
</details>


### i47_c2: For a well-mixed semibatch vessel receiving slurry, liquid-species inventory changes by liquid feed minus crystallization of the target. Crystal formation in the vessel excludes the solid crystals carried in with the feed.

**Statement.** In a semibatch crystallizer fed with slurry, the liquid inventory of each species changes by the liquid-phase feed of that species minus (for the target) the mass of crystals formed in the tank; crystals formed = total solid accumulation minus solid fed.

$$
V_L\frac{dC_j}{dt} + C_j\frac{dV_L}{dt} = Q\,\phi_{in} C_{in,j} - \delta_{jt}\,\rho_s k_v\left(\frac{d\mu_3}{dt} - Q\,\mu_{3,in}\right),\quad \phi_{in} = 1 - k_v\mu_{3,in}
$$

**Symbols.** C_j: tank liquid concentration of species j [kg/m^3]; V_L: tank liquid volume [m^3]; Q: inlet slurry volumetric flow [m^3/s]; phi_in: inlet liquid volume fraction [-]; C_{in,j}: inlet liquid concentration [kg/m^3]; mu_3: total tank third moment [m^3]; mu_{3,in}: inlet third moment per slurry volume [m^3/m^3]; rho_s: crystal density [kg/m^3]; k_v: shape factor [-]; delta_{jt}: 1 for the target species.

**Assumptions.**
- Semibatch: inflow only, no outflow
- Crystals are pure target species; solid volume = k_v*mu_3
- Inlet solid volume fraction = k_v*mu_{3,in}; the rest of the inlet is liquid
- Isothermal (prescribed temperature); inlet at tank temperature and composition
- Primary nucleation at rad_zero = 5 um plus size-independent growth

**Code under test.** SemibatchCryst.unit_model → SemibatchCryst.material_balances (moment method)

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (population balance with feed terms coupled to the solute mass balance)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 47
KIND = "balance_closure"
STATEMENT = ("In a semibatch crystallizer fed with slurry, the liquid inventory of "
             "each species changes by the liquid-phase feed of that species minus "
             "(for the target) the mass of crystals formed in the tank; crystals "
             "formed = total solid accumulation minus solid fed.")
EQUATION = (r"V_L\frac{dC_j}{dt} + C_j\frac{dV_L}{dt} = Q\,\phi_{in} C_{in,j} "
            r"- \delta_{jt}\,\rho_s k_v\left(\frac{d\mu_3}{dt} - Q\,\mu_{3,in}\right),"
            r"\quad \phi_{in} = 1 - k_v\mu_{3,in}")
SYMBOLS = ("C_j: tank liquid concentration of species j [kg/m^3]; V_L: tank liquid "
           "volume [m^3]; Q: inlet slurry volumetric flow [m^3/s]; phi_in: inlet "
           "liquid volume fraction [-]; C_{in,j}: inlet liquid concentration [kg/m^3]; "
           "mu_3: total tank third moment [m^3]; mu_{3,in}: inlet third moment per "
           "slurry volume [m^3/m^3]; rho_s: crystal density [kg/m^3]; k_v: shape factor [-]; "
           "delta_{jt}: 1 for the target species.")
ASSUMPTIONS = [
    "Semibatch: inflow only, no outflow",
    "Crystals are pure target species; solid volume = k_v*mu_3",
    "Inlet solid volume fraction = k_v*mu_{3,in}; the rest of the inlet is liquid",
    "Isothermal (prescribed temperature); inlet at tank temperature and composition",
    "Primary nucleation at rad_zero = 5 um plus size-independent growth",
]
REFERENCE = ("Randolph & Larson, Theory of Particulate Processes (population balance "
             "with feed terms coupled to the solute mass balance)")
# Single algebraic RHS evaluation; only roundoff.
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.Crystallizers import SemibatchCryst
    from PharmaPy.Kinetics import CrystKinetics
    from PharmaPy.MixedPhases import SlurryStream
    from PharmaPy.Phases import LiquidPhase, SolidPhase
    from PharmaPy.Streams import LiquidStream, SolidStream

    path = "tests/Flowsheet/data/compound_database.json"
    T = 310.0
    V = 2.0
    kv = 0.5
    Q = 0.02  # m^3/s
    grid = np.array([10.0, 20.0, 40.0])
    distrib = np.array([1e7, 2e7, 1e7])

    liquid = LiquidPhase(path, temp=T, vol=V,
                         mass_frac=[0.1, 0.1, 0.1, 0.1, 0.6])
    seed = SolidPhase(path, temp=T, x_distrib=grid, distrib=distrib, kv=kv,
                      mass_frac=[1, 0, 0, 0, 0])
    solid = SolidPhase(path, temp=T, kv=kv,
                       moments=seed.getMoments(mom_num=range(4)),
                       mass_frac=[1, 0, 0, 0, 0])

    unit = SemibatchCryst('A', method='moments', rad_zero=5.0,
                          controls={'temp': lambda time: T + np.zeros_like(time)})
    unit.Phases = (liquid, solid)

    conc = np.array(liquid.mass_conc, dtype=float).copy()
    c_sat = 0.5 * conc[unit.target_ind]
    unit.Kinetics = CrystKinetics(coeff_solub=[c_sat],
                                  nucl_prim=(1e10, 0.0, 1.0),
                                  growth=(1.0, 0.0, 1.0))
    unit.Kinetics.target_idx = unit.target_ind
    unit.num_species = len(conc)
    unit.x_grid = solid.x_distrib
    unit.diam_tank = 1.0
    unit.area_base = np.pi / 4

    mu_in = np.asarray(unit.Slurry.moments, dtype=float).copy()  # m^n/m^3
    inlet = SlurryStream(vol_flow=Q, moments=mu_in.copy())
    inlet.Phases = (
        LiquidStream(liquid.path_data, temp=T, mass_frac=liquid.mass_frac,
                     vol_flow=Q),
        SolidStream(solid.path_data, temp=T, mass_frac=solid.mass_frac, kv=kv))
    inlet.y_inlet = dict(mu_n=inlet.moments, mass_conc=conc.copy(),
                         temp=T, vol_flow=Q)
    inlet.y_upstream = inlet.y_inlet
    inlet.time_upstream = None
    unit.Inlet = inlet

    nd = unit.num_distr
    mu_um = np.asarray(solid.moments, dtype=float) * 1e6 ** np.arange(nd)
    states = np.concatenate((mu_um, conc, [V]))

    rhs = np.asarray(unit.unit_model(0.0, states), dtype=float)
    dmu3 = rhs[3] * 1e-18  # m^3/s total
    dC = rhs[nd:nd + len(conc)]
    dV = rhs[nd + len(conc)]

    rho_s = float(np.atleast_1d(unit.Solid_1.getDensity(temp=T))[0])
    phi_in = 1.0 - kv * mu_in[3]
    r_cryst = rho_s * kv * (dmu3 - Q * mu_in[3])  # kg/s formed in tank

    delta = np.zeros(len(conc))
    delta[unit.target_ind] = 1.0
    lhs = V * dC + conc * dV
    rhs_expected = Q * phi_in * conc - delta * r_cryst
    viol = np.abs(lhs - rhs_expected)
    scale = max(abs(r_cryst), Q * phi_in * conc[unit.target_ind], 1e-30)
    return float(np.max(viol) / scale)

```
</details>


### i47_c3: For a well-mixed batch with unchanged intensive state, scaling liquid volume and total crystal moments by k scales extensive rates by k and leaves intensive rates unchanged, provided kinetics and energy terms are extensive in vessel inventory.

**Statement.** Scaling all extensive inventories of a well-mixed batch crystallizer (liquid volume and every total crystal moment) by k at fixed intensive state leaves concentration and temperature rates unchanged and scales volume and total-moment rates by k.

$$
f(k\mu, C, kV_L, T) = \left(k\frac{d\mu}{dt},\ \frac{dC}{dt},\ k\frac{dV_L}{dt},\ \frac{dT}{dt}\right)\Big|_{(\mu, C, V_L, T)}
$$

**Symbols.** mu: vector of total crystal moments mu_0..mu_3 [um^n]; C: liquid mass concentrations [kg/m^3]; V_L: liquid volume [m^3]; T: slurry temperature [K]; k: dimensionless scale factor (3); f: crystallizer RHS (unit_model).

**Assumptions.**
- Well-mixed vessel: kinetics depend only on intensive quantities (C, T, moments per slurry volume)
- Adiabatic operation (no wall heat transfer, so vessel geometry does not enter)
- Primary nucleation rate is per unit slurry volume; secondary nucleation depends on k_v*mu_3 per slurry volume
- Heat capacitance and crystallization heat are both proportional to the inventory

**Code under test.** BatchCryst.unit_model (moment method, adiabatic)

**Kind** metamorphic; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (extensive/intensive structure of MSMPR/batch population balances); homogeneity of degree one of extensive balances

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 47
KIND = "metamorphic"
STATEMENT = ("Scaling all extensive inventories of a well-mixed batch crystallizer "
             "(liquid volume and every total crystal moment) by k at fixed "
             "intensive state leaves concentration and temperature rates unchanged "
             "and scales volume and total-moment rates by k.")
EQUATION = (r"f(k\mu, C, kV_L, T) = \left(k\frac{d\mu}{dt},\ \frac{dC}{dt},\ "
            r"k\frac{dV_L}{dt},\ \frac{dT}{dt}\right)\Big|_{(\mu, C, V_L, T)}")
SYMBOLS = ("mu: vector of total crystal moments mu_0..mu_3 [um^n]; C: liquid mass "
           "concentrations [kg/m^3]; V_L: liquid volume [m^3]; T: slurry temperature [K]; "
           "k: dimensionless scale factor (3); f: crystallizer RHS (unit_model).")
ASSUMPTIONS = [
    "Well-mixed vessel: kinetics depend only on intensive quantities (C, T, moments per slurry volume)",
    "Adiabatic operation (no wall heat transfer, so vessel geometry does not enter)",
    "Primary nucleation rate is per unit slurry volume; secondary nucleation depends on k_v*mu_3 per slurry volume",
    "Heat capacitance and crystallization heat are both proportional to the inventory",
]
REFERENCE = ("Randolph & Larson, Theory of Particulate Processes (extensive/intensive "
             "structure of MSMPR/batch population balances); homogeneity of degree one "
             "of extensive balances")
# Pure algebraic comparison of two RHS evaluations; roundoff only.
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.Crystallizers import BatchCryst
    from PharmaPy.Kinetics import CrystKinetics
    from PharmaPy.Phases import LiquidPhase, SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    T = 310.0
    V = 2.0
    kv = 0.5
    grid = np.array([10.0, 20.0, 40.0])
    distrib = np.array([1e7, 2e7, 1e7])
    k = 3.0

    unit = BatchCryst('A', method='moments', rad_zero=5.0, adiabatic=True)
    liquid = LiquidPhase(path, temp=T, vol=V,
                         mass_frac=[0.1, 0.1, 0.1, 0.1, 0.6])
    solid = SolidPhase(path, temp=T, x_distrib=grid, distrib=distrib, kv=kv,
                       mass_frac=[1, 0, 0, 0, 0])
    unit.Phases = (liquid, solid)

    conc = np.array(liquid.mass_conc, dtype=float).copy()
    c_sat = 0.5 * conc[unit.target_ind]
    unit.Kinetics = CrystKinetics(coeff_solub=[c_sat],
                                  nucl_prim=(1e10, 0.0, 1.0),
                                  nucl_sec=(1e15, 0.0, 1.0, 1.0),
                                  growth=(1.0, 0.0, 1.0))
    unit.Kinetics.target_idx = unit.target_ind
    unit.num_species = len(conc)
    unit.x_grid = grid
    unit.diam_tank = (4 / np.pi * V) ** (1 / 3)
    unit.area_base = np.pi / 4 * unit.diam_tank ** 2

    nd = unit.num_distr
    ns = len(conc)
    mu_um = np.asarray(solid.moments, dtype=float) * 1e6 ** np.arange(nd)

    s1 = np.concatenate((mu_um, conc, [V], [T]))
    s2 = np.concatenate((k * mu_um, conc, [k * V], [T]))

    r1 = np.asarray(unit.unit_model(0.0, s1), dtype=float).ravel().copy()
    r2 = np.asarray(unit.unit_model(0.0, s2), dtype=float).ravel().copy()

    expected = r1.copy()
    expected[:nd] *= k
    expected[nd + ns] *= k

    blocks = [slice(0, nd), slice(nd, nd + ns), slice(nd + ns, nd + ns + 1),
              slice(nd + ns + 1, nd + ns + 2)]
    worst = 0.0
    for b in blocks:
        num = np.linalg.norm(r2[b] - expected[b])
        den = max(np.linalg.norm(expected[b]), 1e-300)
        worst = max(worst, num / den)
    return float(worst)

```
</details>


## #50: High: [Phases] SolidPhase moles use stale mass and miss kg-to-g conversion

Category: units · touched: `PharmaPy/Phases.py`


### i50_c1: For an ideal additive-volume liquid mixture, each species' mole inventory follows from its mass, while total volume follows from the mass-weighted specific volumes. Mole fractions follow from the species mole amounts.

**Statement.** For a LiquidPhase specified by total mass (or volume) and mass fractions, the species mole inventory implied by the stored moles, mole fractions, molar concentrations and volume must equal the mass of each species divided by its molar mass, and the volume must equal the ideal-mixing volume.

$$
n = 1000\,M\sum_i \frac{w_i}{MW_i},\quad V = M\sum_i\frac{w_i}{\rho_i},\quad 1000\,c_i V = 1000\,\frac{M w_i}{MW_i},\quad x_i = \frac{w_i/MW_i}{\sum_j w_j/MW_j}
$$

**Symbols.** M: liquid mass [kg]; w_i: mass fraction of species i [-]; MW_i: molar mass [g/mol]; n: total moles [mol]; V: liquid volume [m^3]; rho_i: pure-liquid density [kg/m^3]; c_i: molar concentration [mol/L = kmol/m^3]; x_i: mole fraction [-]

**Assumptions.**
- Ideal (additive-volume) liquid mixing, which is the PharmaPy liquid density model
- Densities are temperature-independent constants from the JSON database
- Mass in kg, molar mass in g/mol, concentration in mol/L, volume in m^3

**Code under test.** PharmaPy/Phases.py: LiquidPhase.__init__, __calcComposition, and __set_amounts; these derive composition concentrations and mass, volume, and mole amounts.

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Felder & Rousseau, Elementary Principles of Chemical Processes (mass/mole basis conversions)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("For a LiquidPhase specified by total mass (or volume) and mass fractions, the species mole "
             "inventory implied by the stored moles, mole fractions, molar concentrations and volume must "
             "equal the mass of each species divided by its molar mass, and the volume must equal the "
             "ideal-mixing volume.")
EQUATION = r"n = 1000\,M\sum_i \frac{w_i}{MW_i},\quad V = M\sum_i\frac{w_i}{\rho_i},\quad 1000\,c_i V = 1000\,\frac{M w_i}{MW_i},\quad x_i = \frac{w_i/MW_i}{\sum_j w_j/MW_j}"
SYMBOLS = ("M: liquid mass [kg]; w_i: mass fraction of species i [-]; MW_i: molar mass [g/mol]; "
           "n: total moles [mol]; V: liquid volume [m^3]; rho_i: pure-liquid density [kg/m^3]; "
           "c_i: molar concentration [mol/L = kmol/m^3]; x_i: mole fraction [-]")
ASSUMPTIONS = [
    "Ideal (additive-volume) liquid mixing, which is the PharmaPy liquid density model",
    "Densities are temperature-independent constants from the JSON database",
    "Mass in kg, molar mass in g/mol, concentration in mol/L, volume in m^3",
]
REFERENCE = "Felder & Rousseau, Elementary Principles of Chemical Processes (mass/mole basis conversions)"
TOLERANCE = 1e-6  # purely algebraic; double-precision round-off is ~1e-15


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import LiquidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        data = json.load(f)
    names = list(data.keys())
    mw = np.array([float(data[k]["mw"]) for k in names])
    rho = np.array([float(data[k]["rho_liq"]) for k in names])

    w = np.array([0.1, 0.2, 0.3, 0.15, 0.25])
    res = []

    def rel(a, b):
        return abs(a - b) / max(abs(b), 1e-300)

    # Case A: specified by mass
    M = 2.0
    liq = LiquidPhase(path, temp=300.0, mass=M, mass_frac=w, verbose=False)
    n_i = 1000.0 * M * w / mw              # mol of each species
    n_tot = n_i.sum()
    V = M * np.sum(w / rho)                # m^3
    res.append(rel(liq.moles, n_tot))
    res.append(rel(liq.vol, V))
    res.append(rel(liq.mass, M))
    x_exp = n_i / n_tot
    res.append(np.max(np.abs(np.asarray(liq.mole_frac) - x_exp)))
    n_from_conc = np.asarray(liq.mole_conc) * liq.vol * 1000.0
    res.append(np.max(np.abs(n_from_conc - n_i)) / n_tot)
    res.append(abs(np.sum(liq.mass_frac) - 1.0))

    # Case B: specified by volume
    V_B = 1.5e-3
    liqB = LiquidPhase(path, temp=300.0, vol=V_B, mass_frac=w, verbose=False)
    M_B = V_B / np.sum(w / rho)
    res.append(rel(liqB.mass, M_B))
    res.append(rel(liqB.moles, 1000.0 * M_B * np.sum(w / mw)))

    # Case C: specified by moles + mole fractions (inverse direction)
    liqC = LiquidPhase(path, temp=300.0, moles=n_tot, mole_frac=x_exp, verbose=False)
    res.append(rel(liqC.mass, M))
    res.append(rel(liqC.vol, V))
    res.append(np.max(np.abs(np.asarray(liqC.mass_frac) - w)))

    return float(max(res))

```
</details>


### i50_c2: The code's vapor enthalpy model uses liquid sensible enthalpy referenced to T_ref plus latent heat, and computes ideal-mixture enthalpy as a composition-weighted sum. Mass and molar specific enthalpy are related by the mixture-average molar mass.

**Statement.** Vapor-phase enthalpy (liquid reference at T_ref plus Watson-corrected latent heat) must be basis-consistent (h_mole = h_mass * MW_avg / 1000), equal to the sensible heat integral plus delta_H_vap for a pure species at its latent-heat reference temperature, and additive over species in mole fraction for an ideal mixture.

$$
\hat h^{mol} = \frac{\overline{MW}}{1000}\hat h^{mass},\quad \hat h^{mol}_{A}(T_{b,A}) = \int_{T_{ref}}^{T_{b,A}} c_{p,A}^{L}\,dT + \Delta H^{vap}_{A}(T_{b,A}),\quad \hat h^{mol}_{mix}(T) = \sum_i x_i\,\hat h^{mol}_i(T)
$$

**Symbols.** h^mol: vapor molar enthalpy [J/mol]; h^mass: vapor specific enthalpy [J/kg]; MW_avg = sum_i x_i MW_i [g/mol]; c_p^L: liquid molar heat capacity polynomial [J/mol/K]; T_ref = 298.15 K: reference temperature (liquid); T_b,A = tref_hvap of species A = 378 K; Delta H^vap_A(T_b,A) = delta_hvap of A = 40600 J/mol; x_i: vapor mole fraction [-]

**Assumptions.**
- Reference state is liquid at T_ref = 298.15 K, all species subcritical (T < T_c)
- At T equal to the latent-heat reference temperature the Watson factor is exactly 1
- Ideal vapor mixture: no enthalpy of mixing
- Molar mass in g/mol, so J/kg * g/mol / 1000 = J/mol

**Code under test.** PharmaPy/Phases.py: VaporPhase.getHeatVaporization and VaporPhase.getEnthalpy.

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids (Watson correlation; ideal-gas mixture enthalpy)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 0
KIND = "dimensional"
STATEMENT = ("Vapor-phase enthalpy (liquid reference at T_ref plus Watson-corrected latent heat) must be "
             "basis-consistent (h_mole = h_mass * MW_avg / 1000), equal to the sensible heat integral "
             "plus delta_H_vap for a pure species at its latent-heat reference temperature, and additive "
             "over species in mole fraction for an ideal mixture.")
EQUATION = r"\hat h^{mol} = \frac{\overline{MW}}{1000}\hat h^{mass},\quad \hat h^{mol}_{A}(T_{b,A}) = \int_{T_{ref}}^{T_{b,A}} c_{p,A}^{L}\,dT + \Delta H^{vap}_{A}(T_{b,A}),\quad \hat h^{mol}_{mix}(T) = \sum_i x_i\,\hat h^{mol}_i(T)"
SYMBOLS = ("h^mol: vapor molar enthalpy [J/mol]; h^mass: vapor specific enthalpy [J/kg]; "
           "MW_avg = sum_i x_i MW_i [g/mol]; c_p^L: liquid molar heat capacity polynomial [J/mol/K]; "
           "T_ref = 298.15 K: reference temperature (liquid); T_b,A = tref_hvap of species A = 378 K; "
           "Delta H^vap_A(T_b,A) = delta_hvap of A = 40600 J/mol; x_i: vapor mole fraction [-]")
ASSUMPTIONS = [
    "Reference state is liquid at T_ref = 298.15 K, all species subcritical (T < T_c)",
    "At T equal to the latent-heat reference temperature the Watson factor is exactly 1",
    "Ideal vapor mixture: no enthalpy of mixing",
    "Molar mass in g/mol, so J/kg * g/mol / 1000 = J/mol",
]
REFERENCE = "Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids (Watson correlation; ideal-gas mixture enthalpy)"
TOLERANCE = 1e-6  # algebraic plus scipy.quad on a polynomial (error ~1e-12)


def residual() -> float:
    import json
    import numpy as np
    from scipy.integrate import quad
    from PharmaPy.Phases import VaporPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        data = json.load(f)
    names = list(data.keys())
    mw = np.array([float(data[k]["mw"]) for k in names])
    n = len(names)

    x0 = np.ones(n) / n
    vap = VaporPhase(path, temp=350.0, moles=1.0, mole_frac=x0,
                     check_input=False, verbose=False)

    def rel(a, b):
        return abs(a - b) / max(abs(b), 1e-300)

    res = []

    # (1) pure species A at its latent-heat reference temperature
    xA = np.zeros(n); xA[0] = 1.0
    T_b = float(data["A"]["tref_hvap"])
    cp = data["A"]["cp_liq"]
    sens, _ = quad(lambda T: sum(c * T**k for k, c in enumerate(cp)), 298.15, T_b,
                   epsabs=0, epsrel=1e-13)
    h_exp = sens + float(data["A"]["delta_hvap"])  # J/mol
    hA_mole = float(np.squeeze(vap.getEnthalpy(temp=T_b, mole_frac=xA, basis='mole')))
    hA_mass = float(np.squeeze(vap.getEnthalpy(temp=T_b, mole_frac=xA, basis='mass')))
    res.append(rel(hA_mole, h_exp))
    res.append(rel(hA_mass, h_exp / mw[0] * 1000.0))

    # (2) mixture: mass/mole basis consistency at T = 350 K
    T = 350.0
    x = np.array([0.1, 0.3, 0.2, 0.15, 0.25])
    h_mole = float(np.squeeze(vap.getEnthalpy(temp=T, mole_frac=x, basis='mole')))
    h_mass = float(np.squeeze(vap.getEnthalpy(temp=T, mole_frac=x, basis='mass')))
    mw_av = np.dot(x, mw)
    res.append(rel(h_mass * mw_av / 1000.0, h_mole))

    # (3) ideal mixing: mixture molar enthalpy = sum x_i * pure molar enthalpy
    h_pure = []
    for i in range(n):
        xi = np.zeros(n); xi[i] = 1.0
        h_pure.append(float(np.squeeze(vap.getEnthalpy(temp=T, mole_frac=xi, basis='mole'))))
    h_pure = np.array(h_pure)
    res.append(abs(h_mole - np.dot(x, h_pure)) / max(np.max(np.abs(h_pure)), 1e-300))

    return float(max(res))

```
</details>


### i50_c3: For particles with volume k_v L^3 and solid density rho_s, total solid mass equals rho_s k_v times the third moment of the number density distribution. The discrete check depends on the code's rectangle allocation and trapezoidal integration conventions coinciding for this selected grid and endpoint values.

**Statement.** When a SolidPhase is built from a volume-percent size distribution and a total solid mass, the third moment of the resulting number density distribution, times the volume shape factor and the solid density, must give back the specified solid mass.

$$
\rho_s\,k_v\,\mu_3 = M_s,\qquad \mu_3 = \int_0^\infty n(L)\,L^3\,dL
$$

**Symbols.** rho_s: solid density [kg/m^3]; k_v: volumetric shape factor [-]; mu_3: third moment of the number density [m^3 of L^3 per basis, as stored in SolidPhase.moments[3]]; n(L): number density [#/um per basis]; L: characteristic crystal size [um, converted to m]; M_s: specified solid mass [kg]

**Assumptions.**
- Particle volume = k_v L^3
- Uniform size grid, with the distribution set to zero at both ends so the trapezoid quadrature matches the bin-wise (rectangle) volume allocation exactly
- Solid density from the ideal mixing rule 1/rho = sum w_i/rho_i (essentially pure species A here)

**Code under test.** PharmaPy/Phases.py: SolidPhase.__init__, getDistribution, convert_distribution, and getMoments.

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (moments of the crystal size distribution)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("When a SolidPhase is built from a volume-percent size distribution and a total solid mass, "
             "the third moment of the resulting number density distribution, times the volume shape "
             "factor and the solid density, must give back the specified solid mass.")
EQUATION = r"\rho_s\,k_v\,\mu_3 = M_s,\qquad \mu_3 = \int_0^\infty n(L)\,L^3\,dL"
SYMBOLS = ("rho_s: solid density [kg/m^3]; k_v: volumetric shape factor [-]; "
           "mu_3: third moment of the number density [m^3 of L^3 per basis, as stored in SolidPhase.moments[3]]; "
           "n(L): number density [#/um per basis]; L: characteristic crystal size [um, converted to m]; "
           "M_s: specified solid mass [kg]")
ASSUMPTIONS = [
    "Particle volume = k_v L^3",
    "Uniform size grid, with the distribution set to zero at both ends so the trapezoid quadrature "
    "matches the bin-wise (rectangle) volume allocation exactly",
    "Solid density from the ideal mixing rule 1/rho = sum w_i/rho_i (essentially pure species A here)",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (moments of the crystal size distribution)"
TOLERANCE = 1e-6  # algebraic; the only extra error is eps-level mass fractions (~1e-16)


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        data = json.load(f)
    names = list(data.keys())
    rho_s = np.array([float(data[k]["rho_solid"]) for k in names])

    x = np.linspace(10.0, 500.0, 50)              # um, uniform grid
    vol_distr = np.exp(-((x - 200.0) / 50.0) ** 2)
    vol_distr[0] = 0.0
    vol_distr[-1] = 0.0

    res = []
    for kv, M in ((0.5, 0.01), (1.0, 2.5)):
        w = np.array([1.0, 0.0, 0.0, 0.0, 0.0])
        sol = SolidPhase(path, temp=298.15, mass=M, mass_frac=w.copy(),
                         distrib=vol_distr.copy(), x_distrib=x.copy(),
                         distrib_type='vol_perc', kv=kv)
        w_eff = np.where(w == 0, np.finfo(float).eps, w)
        rho_mix = 1.0 / np.sum(w_eff / rho_s)
        mass_back = rho_mix * kv * float(sol.moments[3])
        res.append(abs(mass_back - M) / M)

    return float(max(res))

```
</details>


## #51: High: [Phases] SolidPhase.updatePhase drops shape factor kv when recomputing mass and volume

Category: conservation · touched: `PharmaPy/Phases.py`


### i51_c1: For a solid mixture, total moles equal total mass times the mass-fraction-weighted sum of inverse molar masses. If mass is inferred from particle moments, mass is volume times mixture density.

**Statement.** The mole inventory of a SolidPhase must equal the sum over species of species mass divided by species molar mass, for the mass the phase actually holds (given directly, or found from the third moment and the density).

$$
n_{s} = \sum_i \frac{1000\, m_s\, w_i}{M_i}, \qquad m_s = k_v\,\mu_3\,\Big(\sum_i \frac{w_i}{\rho_i}\Big)^{-1}\ \text{(when built from moments with } m=0)
$$

**Symbols.** n_s: solid moles [mol]; m_s: solid mass [kg]; w_i: mass fraction of species i [-]; M_i: molar mass of species i [g/mol]; 1000: g per kg; k_v: volumetric shape factor [-]; mu_3: third moment of the size distribution [m^3/m^3]; rho_i: pure-solid density of species i [kg/m^3]

**Assumptions.**
- Mass fractions are strictly positive and sum to 1, so the eps substitution for zero fractions does not apply
- Ideal (volume-additive) solid mixture density
- Molar masses in the database are in g/mol and masses in kg

**Code under test.** PharmaPy.Phases.SolidPhase.__init__

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Felder & Rousseau, Elementary Principles of Chemical Processes (mass/mole conversion); Randolph & Larson, Theory of Particulate Processes (moments and solid volume)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 0
KIND = "balance_closure"
STATEMENT = "The mole inventory of a SolidPhase must equal the sum over species of species mass divided by species molar mass, for the mass the phase actually holds (given directly, or found from the third moment and the density)."
EQUATION = r"n_{s} = \sum_i \frac{1000\, m_s\, w_i}{M_i}, \qquad m_s = k_v\,\mu_3\,\Big(\sum_i \frac{w_i}{\rho_i}\Big)^{-1}\ \text{(when built from moments with } m=0)"
SYMBOLS = "n_s: solid moles [mol]; m_s: solid mass [kg]; w_i: mass fraction of species i [-]; M_i: molar mass of species i [g/mol]; 1000: g per kg; k_v: volumetric shape factor [-]; mu_3: third moment of the size distribution [m^3/m^3]; rho_i: pure-solid density of species i [kg/m^3]"
ASSUMPTIONS = ["Mass fractions are strictly positive and sum to 1, so the eps substitution for zero fractions does not apply", "Ideal (volume-additive) solid mixture density", "Molar masses in the database are in g/mol and masses in kg"]
REFERENCE = "Felder & Rousseau, Elementary Principles of Chemical Processes (mass/mole conversion); Randolph & Larson, Theory of Particulate Processes (moments and solid volume)"
TOLERANCE = 1e-8  # purely algebraic; double-precision round-off is ~1e-15


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    mw = np.array([100.0, 50.0, 150.0, 250.0, 72.107])
    rho = np.array([1230.0, 864.7, 1200.0, 867.1, 887.6])
    w = np.array([0.1, 0.2, 0.3, 0.25, 0.15])

    res = []

    # Case A: mass given directly, no distribution
    m = 0.5
    sp = SolidPhase(path, mass=m, mass_frac=list(w))
    n_exp = 1000.0 * m * np.sum(w / mw)
    res.append(abs(sp.mass - m) / m)
    res.append(abs(float(sp.moles) - n_exp) / n_exp)

    # Case B: mass inferred from moments (mass=0)
    kv = 0.5
    moments = np.array([1e12, 1e7, 1e2, 1e-3])
    sp2 = SolidPhase(path, mass=0, mass_frac=list(w), moments=moments, kv=kv)
    rho_mix = 1.0 / np.sum(w / rho)
    m2_exp = kv * moments[3] * rho_mix
    n2_exp = 1000.0 * m2_exp * np.sum(w / mw)
    res.append(abs(float(sp2.mass) - m2_exp) / m2_exp)
    res.append(abs(float(sp2.moles) - n2_exp) / n2_exp)

    # Case C: scaling the mass by k scales the moles by k
    sp3 = SolidPhase(path, mass=3 * m, mass_frac=list(w))
    res.append(abs(float(sp3.moles) - 3 * float(sp.moles)) / (3 * n_exp))

    return float(max(res))

```
</details>


### i51_c2: For the model's ideal, volume-additive liquid mixture, mass, moles, volume, and composition are related by the stated mass-fraction and molar-mass conversions; equivalent mass- and mole-specified constructions give the same amounts.

**Statement.** For a LiquidPhase, moles, mass and volume must match the species mass fractions, molar masses and ideal-mixture density, and a phase built from moles must equal one built from the matching mass.

$$
n = 1000\, m \sum_i \frac{w_i}{M_i},\quad V = m\sum_i \frac{w_i}{\rho_i},\quad x_i = \frac{w_i/M_i}{\sum_j w_j/M_j},\quad \sum_i x_i = 1
$$

**Symbols.** n: liquid moles [mol]; m: liquid mass [kg]; V: liquid volume [m^3]; w_i: mass fraction [-]; x_i: mole fraction [-]; M_i: molar mass [g/mol]; rho_i: pure-liquid density [kg/m^3]

**Assumptions.**
- Ideal (volume-additive) liquid mixture
- Constant pure-liquid densities from the database (no temperature dependence)
- Molar masses in g/mol, mass in kg

**Code under test.** PharmaPy.Phases.LiquidPhase.__init__; LiquidPhase.__set_amounts; ThermoPhysicalManager.getDensityMix; ThermoPhysicalManager.frac_to_frac

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Felder & Rousseau, Elementary Principles of Chemical Processes

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 0
KIND = "balance_closure"
STATEMENT = "For a LiquidPhase, moles, mass and volume must match the species mass fractions, molar masses and ideal-mixture density, and a phase built from moles must equal one built from the matching mass."
EQUATION = r"n = 1000\, m \sum_i \frac{w_i}{M_i},\quad V = m\sum_i \frac{w_i}{\rho_i},\quad x_i = \frac{w_i/M_i}{\sum_j w_j/M_j},\quad \sum_i x_i = 1"
SYMBOLS = "n: liquid moles [mol]; m: liquid mass [kg]; V: liquid volume [m^3]; w_i: mass fraction [-]; x_i: mole fraction [-]; M_i: molar mass [g/mol]; rho_i: pure-liquid density [kg/m^3]"
ASSUMPTIONS = ["Ideal (volume-additive) liquid mixture", "Constant pure-liquid densities from the database (no temperature dependence)", "Molar masses in g/mol, mass in kg"]
REFERENCE = "Felder & Rousseau, Elementary Principles of Chemical Processes"
TOLERANCE = 1e-8  # algebraic identity; round-off only


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import LiquidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    mw = np.array([100.0, 50.0, 150.0, 250.0, 72.107])
    rho = np.array([1230.0, 864.7, 1200.0, 867.1, 887.6])
    w = np.array([0.05, 0.15, 0.1, 0.2, 0.5])

    m = 2.0
    liq = LiquidPhase(path, temp=300.0, mass=m, mass_frac=w.copy(), verbose=False)

    n_exp = 1000.0 * m * np.sum(w / mw)
    v_exp = m * np.sum(w / rho)
    x_exp = (w / mw) / np.sum(w / mw)

    res = [abs(liq.moles - n_exp) / n_exp,
           abs(liq.vol - v_exp) / v_exp,
           float(np.max(np.abs(np.asarray(liq.mole_frac) - x_exp))),
           abs(np.sum(liq.mole_frac) - 1.0)]

    # Build from moles: must give the same mass and volume
    liq2 = LiquidPhase(path, temp=300.0, moles=n_exp, mass_frac=w.copy(),
                       verbose=False)
    res.append(abs(liq2.mass - m) / m)
    res.append(abs(liq2.vol - v_exp) / v_exp)

    # Build from mole fractions: mass fractions must come back
    liq3 = LiquidPhase(path, temp=300.0, mass=m, mole_frac=x_exp.copy(),
                       verbose=False)
    res.append(float(np.max(np.abs(np.asarray(liq3.mass_frac) - w))))
    res.append(abs(liq3.moles - n_exp) / n_exp)

    return float(max(res))

```
</details>


### i51_c3: For the same state and composition, mass-specific and molar enthalpy are related by the mixture-average molar mass.

**Statement.** The vapor-phase specific enthalpy on a mass basis, multiplied by the mean molar mass, must equal the enthalpy on a mole basis for the same state and composition.

$$
\hat{h}_{V}\,\frac{\bar{M}}{1000} = \tilde{h}_{V}, \qquad \bar{M} = \sum_i x_i M_i
$$

**Symbols.** hat h_V: vapor specific enthalpy, mass basis [J/kg]; tilde h_V: vapor molar enthalpy [J/mol]; bar M: mole-averaged molar mass [g/mol]; x_i: mole fraction [-]; M_i: molar mass [g/mol]; 1000: g per kg

**Assumptions.**
- Temperature (320 K) is below every species' critical temperature, so the subcritical liquid-plus-latent-heat path applies to all species
- Reference state is liquid at 298.15 K for both bases
- Enthalpy is an intensive state function, independent of the basis it is reported on

**Code under test.** PharmaPy.Phases.VaporPhase.getEnthalpy; VaporPhase.getHeatVaporization; ThermoPhysicalManager.getEnthalpy

**Kind** dimensional; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (specific vs. molar properties)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 0
KIND = "dimensional"
STATEMENT = "The vapor-phase specific enthalpy on a mass basis, multiplied by the mean molar mass, must equal the enthalpy on a mole basis for the same state and composition."
EQUATION = r"\hat{h}_{V}\,\frac{\bar{M}}{1000} = \tilde{h}_{V}, \qquad \bar{M} = \sum_i x_i M_i"
SYMBOLS = "hat h_V: vapor specific enthalpy, mass basis [J/kg]; tilde h_V: vapor molar enthalpy [J/mol]; bar M: mole-averaged molar mass [g/mol]; x_i: mole fraction [-]; M_i: molar mass [g/mol]; 1000: g per kg"
ASSUMPTIONS = ["Temperature (320 K) is below every species' critical temperature, so the subcritical liquid-plus-latent-heat path applies to all species", "Reference state is liquid at 298.15 K for both bases", "Enthalpy is an intensive state function, independent of the basis it is reported on"]
REFERENCE = "Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (specific vs. molar properties)"
TOLERANCE = 1e-8  # algebraic basis conversion; round-off only


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import VaporPhase

    path = "tests/Flowsheet/data/compound_database.json"
    mw = np.array([100.0, 50.0, 150.0, 250.0, 72.107])
    w = np.array([0.1, 0.2, 0.3, 0.15, 0.25])
    x = (w / mw) / np.sum(w / mw)
    mw_av = np.dot(x, mw)

    vap = VaporPhase(path, temp=320.0, mass=1.0, mass_frac=w.copy(),
                     verbose=False)

    res = []
    for T in (320.0, 360.0):
        h_mass = float(np.squeeze(vap.getEnthalpy(temp=T, basis='mass')))
        h_mole = float(np.squeeze(vap.getEnthalpy(temp=T, basis='mole')))
        lhs = h_mass * mw_av / 1000.0
        res.append(abs(lhs - h_mole) / max(abs(h_mole), 1e-12))

        # Same check with mole fractions passed in explicitly
        h_mass2 = float(np.squeeze(vap.getEnthalpy(temp=T, mole_frac=x.copy(),
                                                   basis='mass')))
        h_mole2 = float(np.squeeze(vap.getEnthalpy(temp=T, mole_frac=x.copy(),
                                                   basis='mole')))
        res.append(abs(h_mass2 * mw_av / 1000.0 - h_mole2)
                   / max(abs(h_mole2), 1e-12))

    return float(max(res))

```
</details>


## #52: High: [MixedPhases] Slurry and Cake volume calculations omit solid shape factor kv

Category: conservation · touched: `PharmaPy/MixedPhases.py`


### i52_c1: For an additive two-phase slurry, liquid volume plus crystal volume equals total slurry volume; crystal volume is the shape factor times the total third moment.

**Statement.** When a Slurry of total volume V is built from per-volume crystal moments, the liquid volume plus the crystal volume (k_v times the total third moment) handed to the phases must add up to V.

$$
V_L + k_v\,\mu_3^{tot} = V,\qquad \mu_3^{tot} = \mu_3 V
$$

**Symbols.** V: slurry volume given to Slurry(vol=...) [m^3]; V_L: volume passed to Liquid_1.updatePhase(vol=...) [m^3]; mu_3: third moment per unit slurry volume given to Slurry(moments=...) [m^3/m^3]; mu_3^tot: total third moment passed to Solid_1.updatePhase(moments=...) [m^3]; k_v: volumetric shape factor of the solid [-]

**Assumptions.**
- Two-phase slurry (one liquid, one solid) with no gas phase
- Crystal volume is k_v times the third moment of the number distribution
- Volumes are additive (ideal mixing of phases)
- The moments passed to Slurry are per unit slurry volume

**Code under test.** Sets Slurry.Phases with moments and volume, exercising the touched setter's solid-moment and liquid-volume handoff; checks closure using the captured phase values.

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (moment definition of crystal volume fraction)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("When a Slurry of total volume V is built from per-volume crystal moments, the liquid volume plus the "
             "crystal volume (k_v times the total third moment) handed to the phases must add up to V.")
EQUATION = r"V_L + k_v\,\mu_3^{tot} = V,\qquad \mu_3^{tot} = \mu_3 V"
SYMBOLS = ("V: slurry volume given to Slurry(vol=...) [m^3]; V_L: volume passed to Liquid_1.updatePhase(vol=...) [m^3]; "
           "mu_3: third moment per unit slurry volume given to Slurry(moments=...) [m^3/m^3]; "
           "mu_3^tot: total third moment passed to Solid_1.updatePhase(moments=...) [m^3]; "
           "k_v: volumetric shape factor of the solid [-]")
ASSUMPTIONS = ["Two-phase slurry (one liquid, one solid) with no gas phase",
               "Crystal volume is k_v times the third moment of the number distribution",
               "Volumes are additive (ideal mixing of phases)",
               "The moments passed to Slurry are per unit slurry volume"]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (moment definition of crystal volume fraction)"
# Pure algebra on floats; any genuine error is O(k_v*mu_3) ~ 0.1, far above round-off.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.MixedPhases import Slurry

    class StubLiquid:
        transferred_from_uo = False
        num_species = 2

        def __init__(self):
            self.rho, self.cp, self.temp = 1000.0, 4000.0, 300.0
            self.vol, self.mass = 0.0, 0.0

        def getDensity(self, temp=None, basis='mass', **kw):
            return self.rho

        def getEnthalpy(self, temp=None, basis='mass', **kw):
            t = self.temp if temp is None else temp
            return self.cp * (t - 298.15)

        def getCp(self, temp=None, basis='mass', **kw):
            return self.cp

        def updatePhase(self, **kw):
            if 'vol' in kw:
                self.vol = kw['vol']
                self.mass = self.vol * self.rho

    class StubSolid:
        transferred_from_uo = False
        kv = 0.5

        def __init__(self):
            self.rho, self.cp, self.temp = 2000.0, 1200.0, 300.0
            self.mass, self.moments = 0.0, None
            self.x_distrib = None
            self.distrib = None

        def getDensity(self, temp=None, basis='mass', **kw):
            return self.rho

        def getEnthalpy(self, temp=None, basis='mass', **kw):
            t = self.temp if temp is None else temp
            return self.cp * (t - 298.15)

        def getCp(self, temp=None, basis='mass', **kw):
            return self.cp

        def updatePhase(self, **kw):
            if 'moments' in kw:
                self.moments = np.asarray(kw['moments'], dtype=float)
                self.mass = self.kv * self.moments[3] * self.rho

    V = 2.0e-3
    kv = StubSolid.kv
    mu = np.array([1.0e12, 1.0e6, 1.0, 0.2 / kv])  # solid volume fraction 0.2
    liq, sol = StubLiquid(), StubSolid()
    s = Slurry(vol=V, moments=mu)
    s.Phases = [liq, sol]

    v_sol = kv * sol.moments[3]
    r1 = abs(liq.vol + v_sol - V) / V
    # expected solid volume from physics: kv * mu3 * V
    r2 = abs(v_sol - kv * mu[3] * V) / (kv * mu[3] * V)
    return float(max(r1, r2))

```
</details>


### i52_c2: For adiabatic mixing without reaction or phase change, conservation of enthalpy with constant heat capacities gives the heat-capacity-weighted mean temperature.

**Statement.** Adiabatic mixing of a liquid and a solid phase at different temperatures, done by the slurry energy_balance, conserves enthalpy; with constant heat capacities this gives the heat-capacity-weighted mean temperature.

$$
T = \frac{m_L c_{p,L} T_L + m_S c_{p,S} T_S}{m_L c_{p,L} + m_S c_{p,S}}
$$

**Symbols.** T: slurry temperature returned by energy_balance [K]; m_L, m_S: liquid and solid masses [kg]; c_{p,L}, c_{p,S}: constant specific heat capacities [J/kg/K]; T_L, T_S: phase temperatures before mixing [K]

**Assumptions.**
- Adiabatic, closed mixing with no phase change or reaction
- Constant specific heat capacities (h = c_p (T - T_ref)) with a shared reference temperature
- Phase masses match the per-volume moments and densities (m_S = rho_S k_v mu_3 V)

**Code under test.** Calls MixedPhases.energy_balance on a Slurry instance and checks the returned temperature against the independently calculated constant-cp enthalpy balance.

**Kind** balance_closure; **tolerance** 1e-07 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (first-law enthalpy balance)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("Adiabatic mixing of a liquid and a solid phase at different temperatures, done by the slurry "
             "energy_balance, conserves enthalpy; with constant heat capacities this gives the "
             "heat-capacity-weighted mean temperature.")
EQUATION = r"T = \frac{m_L c_{p,L} T_L + m_S c_{p,S} T_S}{m_L c_{p,L} + m_S c_{p,S}}"
SYMBOLS = ("T: slurry temperature returned by energy_balance [K]; m_L, m_S: liquid and solid masses [kg]; "
           "c_{p,L}, c_{p,S}: constant specific heat capacities [J/kg/K]; T_L, T_S: phase temperatures before mixing [K]")
ASSUMPTIONS = ["Adiabatic, closed mixing with no phase change or reaction",
               "Constant specific heat capacities (h = c_p (T - T_ref)) with a shared reference temperature",
               "Phase masses match the per-volume moments and densities (m_S = rho_S k_v mu_3 V)"]
REFERENCE = "Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (first-law enthalpy balance)"
# The balance is linear in T, so Newton converges to about 1e-10 relative; a basis error moves T by kelvins.
TOLERANCE = 1e-7


def residual() -> float:
    import numpy as np
    from PharmaPy.MixedPhases import Slurry, energy_balance

    class StubLiquid:
        transferred_from_uo = False
        num_species = 2

        def __init__(self, rho, cp, temp, mass):
            self.rho, self.cp, self.temp, self.mass = rho, cp, temp, mass

        def getDensity(self, temp=None, basis='mass', **kw):
            return self.rho

        def getEnthalpy(self, temp=None, basis='mass', **kw):
            t = self.temp if temp is None else temp
            return self.cp * (t - 298.15)

    class StubSolid(StubLiquid):
        kv = 0.5

    V = 1.0e-3
    phi_s = 0.2
    rho_l, rho_s = 1000.0, 2000.0
    cp_l, cp_s = 4000.0, 1200.0
    T_l, T_s = 320.0, 280.0
    m_l = V * (1 - phi_s) * rho_l
    m_s = V * phi_s * rho_s

    liq = StubLiquid(rho_l, cp_l, T_l, m_l)
    sol = StubSolid(rho_s, cp_s, T_s, m_s)

    s = Slurry.__new__(Slurry)
    s._Phases = [liq, sol]
    s.Liquid_1, s.Solid_1 = liq, sol
    s.moments = np.array([1.0e12, 1.0e6, 1.0, phi_s / StubSolid.kv])

    T = float(energy_balance(s, 'mass'))
    T_exp = (m_l * cp_l * T_l + m_s * cp_s * T_s) / (m_l * cp_l + m_s * cp_s)
    return abs(T - T_exp) / T_exp

```
</details>


### i52_c3: For an additive two-phase slurry, phase mass fractions and mixture density follow from volume fractions and phase densities; extensive enthalpy and heat capacity per mixture volume are the volume-weighted sums of phase mass-specific properties.

**Statement.** The slurry's phase mass fractions, solids concentration (per volume and per liquid mass), mixture density, volumetric enthalpy and volumetric heat capacity must all agree with the phase masses implied by the solid volume fraction, and the volumetric and mass-specific enthalpies must be related through the mixture density.

$$
w_S=\frac{\phi_S\rho_S}{\phi_L\rho_L+\phi_S\rho_S},\; c_S^{vol}=\phi_S\rho_S,\; c_S^{mass}=\frac{\phi_S\rho_S}{\phi_L\rho_L},\; \bar\rho=\sum_i\phi_i\rho_i,\; \hat H=\sum_i\phi_i\rho_i h_i=\bar\rho\sum_i w_i h_i,\; \hat C_p=\sum_i\phi_i\rho_i c_{p,i}
$$

**Symbols.** phi_S = k_v mu_3: solid volume fraction [-]; phi_L = 1 - phi_S [-]; rho_i: phase mass density [kg/m^3]; w_i: phase mass fraction [-]; c_S^vol: solids per slurry volume [kg/m^3]; c_S^mass: solids per liquid mass [kg/kg]; rho_bar: slurry density [kg/m^3]; h_i: phase specific enthalpy [J/kg]; H_hat: slurry volumetric enthalpy [J/m^3]; c_{p,i}: phase specific heat [J/kg/K]; Cp_hat: slurry volumetric heat capacity [J/m^3/K]

**Assumptions.**
- Two-phase slurry with additive volumes
- Per-volume moments, solid volume fraction = k_v mu_3
- Extensive properties of the slurry are the sums of the phase contributions (no mixing excess)

**Code under test.** Calls Slurry.getFractions, getSolidsConcentr, getDensity, getEnthalpy, and getCp, all defined in the touched file.

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena (mixture mass/volume basis definitions)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 0
KIND = "dimensional"
STATEMENT = ("The slurry's phase mass fractions, solids concentration (per volume and per liquid mass), mixture "
             "density, volumetric enthalpy and volumetric heat capacity must all agree with the phase masses implied "
             "by the solid volume fraction, and the volumetric and mass-specific enthalpies must be related through "
             "the mixture density.")
EQUATION = (r"w_S=\frac{\phi_S\rho_S}{\phi_L\rho_L+\phi_S\rho_S},\; c_S^{vol}=\phi_S\rho_S,\; "
            r"c_S^{mass}=\frac{\phi_S\rho_S}{\phi_L\rho_L},\; \bar\rho=\sum_i\phi_i\rho_i,\; "
            r"\hat H=\sum_i\phi_i\rho_i h_i=\bar\rho\sum_i w_i h_i,\; \hat C_p=\sum_i\phi_i\rho_i c_{p,i}")
SYMBOLS = ("phi_S = k_v mu_3: solid volume fraction [-]; phi_L = 1 - phi_S [-]; rho_i: phase mass density [kg/m^3]; "
           "w_i: phase mass fraction [-]; c_S^vol: solids per slurry volume [kg/m^3]; "
           "c_S^mass: solids per liquid mass [kg/kg]; rho_bar: slurry density [kg/m^3]; "
           "h_i: phase specific enthalpy [J/kg]; H_hat: slurry volumetric enthalpy [J/m^3]; "
           "c_{p,i}: phase specific heat [J/kg/K]; Cp_hat: slurry volumetric heat capacity [J/m^3/K]")
ASSUMPTIONS = ["Two-phase slurry with additive volumes", "Per-volume moments, solid volume fraction = k_v mu_3",
               "Extensive properties of the slurry are the sums of the phase contributions (no mixing excess)"]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena (mixture mass/volume basis definitions)"
# Pure floating-point algebra; a basis error (mass vs volume, wrong normaliser) gives O(0.1-1) residuals.
TOLERANCE = 1e-6


def residual() -> float:
    import numpy as np
    from PharmaPy.MixedPhases import Slurry

    class StubLiquid:
        transferred_from_uo = False
        num_species = 2

        def __init__(self, rho, cp):
            self.rho, self.cp, self.temp = rho, cp, 300.0

        def getDensity(self, temp=None, basis='mass', **kw):
            return self.rho

        def getEnthalpy(self, temp=None, basis='mass', **kw):
            t = self.temp if temp is None else temp
            return self.cp * (t - 298.15)

        def getCp(self, temp=None, basis='mass', **kw):
            return self.cp

    class StubSolid(StubLiquid):
        kv = 0.5

    phi_s = 0.2
    phi_l = 1 - phi_s
    rho_l, rho_s = 1000.0, 2000.0
    cp_l, cp_s = 4000.0, 1200.0
    T = 310.0
    liq, sol = StubLiquid(rho_l, cp_l), StubSolid(rho_s, cp_s)

    s = Slurry.__new__(Slurry)
    s._Phases = [liq, sol]
    s.Liquid_1, s.Solid_1 = liq, sol
    s.moments = np.array([1.0e12, 1.0e6, 1.0, phi_s / StubSolid.kv])

    ml, ms = phi_l * rho_l, phi_s * rho_s  # kg per m^3 slurry
    w_exp = np.array([ml, ms]) / (ml + ms)
    rho_mix = ml + ms
    hl, hs = cp_l * (T - 298.15), cp_s * (T - 298.15)
    hvol_exp = ml * hl + ms * hs
    hmass_exp = hvol_exp / rho_mix
    cpvol_exp = ml * cp_l + ms * cp_s

    res = []
    w = np.asarray(s.getFractions(vol_basis=False), dtype=float)
    res.append(np.max(np.abs(w - w_exp)))
    res.append(abs(w.sum() - 1.0))
    vf = np.asarray(s.getFractions(), dtype=float)
    res.append(np.max(np.abs(vf - np.array([phi_l, phi_s]))))
    res.append(abs(float(s.getSolidsConcentr(basis='vol')) - ms) / ms)
    res.append(abs(float(s.getSolidsConcentr(basis='mass')) - ms / ml) / (ms / ml))
    res.append(abs(float(s.getDensity(total=True)) - rho_mix) / rho_mix)
    res.append(abs(float(s.getEnthalpy(T, volumetric=True)) - hvol_exp) / abs(hvol_exp))
    res.append(abs(float(s.getEnthalpy(T, volumetric=False)) - hmass_exp) / abs(hmass_exp))
    res.append(abs(float(s.getCp(T)) - cpvol_exp) / cpvol_exp)
    return float(max(res))

```
</details>


## #58: Medium: [Distillation] Outlet streams pass mole fractions as mole_conc

Category: basis · touched: `PharmaPy/Distillation.py`


### i58_c1: Steady-state component balances close across the feed, distillate, and bottoms, with the specified key recoveries and sharp non-key splits.

**Statement.** The Fenske-Underwood-Gilliland shortcut global material balance must conserve every species (F z_i = D x_D,i + B x_B,i). The key components must be split according to the specified distillate recoveries, with all lighter non-keys in the distillate and all heavier non-keys in the bottoms. Both product compositions must sum to one.

$$
F z_i = D x_{D,i} + B x_{B,i},\quad D x_{D,i} = r_i F z_i,\quad D = \sum_i r_i F z_i,\quad \sum_i x_{D,i} = \sum_i x_{B,i} = 1
$$

**Symbols.** F: feed molar flow [mol/s]; z_i: feed mole fraction of species i [-]; D, B: distillate and bottoms molar flows [mol/s]; x_{D,i}, x_{B,i}: distillate and bottoms mole fractions [-]; r_i: fractional recovery of species i to the distillate [-] (r_LK = perc_LK/100, r_HK = perc_HK/100, r = 1 for species more volatile than the LK, r = 0 for species less volatile than the HK)

**Assumptions.**
- Steady state, with no reaction in the column
- Sharp split of the non-key components (lighter ones go fully to the distillate, heavier ones fully to the bottoms)
- Volatility ordering taken from the K-values at the feed bubble point (supplied here by a stub with constant K)

**Code under test.** DistillationColumn.global_material_bce

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Seader, Henley & Roper, Separation Process Principles, shortcut (FUG) method, component recovery specification

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("The Fenske-Underwood-Gilliland shortcut global material balance must conserve every species "
             "(F z_i = D x_D,i + B x_B,i). The key components must be split according to the specified "
             "distillate recoveries, with all lighter non-keys in the distillate and all heavier non-keys "
             "in the bottoms. Both product compositions must sum to one.")
EQUATION = r"F z_i = D x_{D,i} + B x_{B,i},\quad D x_{D,i} = r_i F z_i,\quad D = \sum_i r_i F z_i,\quad \sum_i x_{D,i} = \sum_i x_{B,i} = 1"
SYMBOLS = ("F: feed molar flow [mol/s]; z_i: feed mole fraction of species i [-]; D, B: distillate and bottoms "
           "molar flows [mol/s]; x_{D,i}, x_{B,i}: distillate and bottoms mole fractions [-]; r_i: fractional "
           "recovery of species i to the distillate [-] (r_LK = perc_LK/100, r_HK = perc_HK/100, r = 1 for "
           "species more volatile than the LK, r = 0 for species less volatile than the HK)")
ASSUMPTIONS = [
    "Steady state, with no reaction in the column",
    "Sharp split of the non-key components (lighter ones go fully to the distillate, heavier ones fully to the bottoms)",
    "Volatility ordering taken from the K-values at the feed bubble point (supplied here by a stub with constant K)",
]
REFERENCE = "Seader, Henley & Roper, Separation Process Principles, shortcut (FUG) method, component recovery specification"
# Purely algebraic check, so only floating-point round-off is expected (~1e-15). 1e-9 leaves wide margin.
TOLERANCE = 1e-9


def residual() -> float:
    import numpy as np
    from PharmaPy.Distillation import DistillationColumn

    # Species are deliberately listed out of volatility order to exercise the indexing.
    names = ['hk', 'nlk', 'nhk', 'lk']
    K = {'nlk': 4.0, 'lk': 2.0, 'hk': 1.0, 'nhk': 0.5}
    k_arr = np.array([K[n] for n in names])

    class FakeInlet:
        name_species = names

        def getBubblePoint(self, pres=None, mole_frac=None, **kw):
            return 350.0

        def getKeqVLE(self, temp=None, pres=None, x_liq=None, **kw):
            return k_arr.copy()

    perc_LK, perc_HK = 95.0, 3.0
    col = DistillationColumn(pres=101325.0, q_feed=1.0, LK='lk', HK='hk',
                             perc_LK=perc_LK, perc_HK=perc_HK)
    F = 7.3
    z = np.array([0.30, 0.15, 0.20, 0.35])  # hk, nlk, nhk, lk
    col._Inlet = FakeInlet()
    col.feed_flowrate = F
    col.z_feed = z
    col.name_species = names
    col.num_species = len(names)
    col.LK_index = names.index('lk')
    col.HK_index = names.index('hk')

    x_d, x_b, D, B = col.global_material_bce(z)
    x_d = np.asarray(x_d, dtype=float)
    x_b = np.asarray(x_b, dtype=float)

    rec = np.array([perc_HK / 100, 1.0, 0.0, perc_LK / 100])
    d_exp = rec * F * z
    D_exp = d_exp.sum()
    B_exp = F - D_exp
    xd_exp = d_exp / D_exp
    xb_exp = (F * z - d_exp) / B_exp

    res = [abs(D - D_exp) / F, abs(B - B_exp) / F]
    res += list(np.abs(F * z - (D * x_d + B * x_b)) / F)
    res += list(np.abs(x_d - xd_exp))
    res += list(np.abs(x_b - xb_exp))
    res += [abs(x_d.sum() - 1.0), abs(x_b.sum() - 1.0)]
    return float(np.max(res))

```
</details>


### i58_c2: For a binary mixture with constant relative volatility, the Underwood minimum reflux ratio agrees with the closed-form binary result for saturated-liquid and saturated-vapour feeds, independent of species array order.

**Statement.** For a binary with constant relative volatility, Underwood's minimum reflux must equal the classical closed-form pinch-point result for a saturated-liquid feed (q=1) and for a saturated-vapour feed (q=0). It must not change when the species order is swapped.

$$
q=1:\ R_{min}=\frac{1}{\alpha-1}\left[\frac{x_D}{z}-\frac{\alpha(1-x_D)}{1-z}\right];\qquad q=0:\ R_{min}=\frac{1}{\alpha-1}\left[\frac{\alpha x_D}{z}-\frac{1-x_D}{1-z}\right]-1
$$

**Symbols.** R_min: minimum reflux ratio L_min/D [-]; alpha: light-to-heavy relative volatility [-]; x_D: light-key mole fraction in the distillate [-]; z: light-key mole fraction in the feed [-]; q: liquid fraction of the feed on a molar basis [-]

**Assumptions.**
- Binary mixture with constant relative volatility (get_alpha is stubbed with a fixed vector)
- Constant molar overflow
- Pinch at the feed stage, where the q-line meets the equilibrium curve
- q is the molar liquid fraction of the feed, so the first Underwood equation's right-hand side is 1 - q

**Code under test.** DistillationColumn.calc_underwood_min_reflux

**Kind** balance_closure; **tolerance** 0.001 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Underwood, A.J.V., Chem. Eng. Prog. 44 (1948) 603; King, Separation Processes, binary minimum reflux

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("For a binary with constant relative volatility, Underwood's minimum reflux must equal the classical "
             "closed-form pinch-point result for a saturated-liquid feed (q=1) and for a saturated-vapour feed "
             "(q=0). It must not change when the species order is swapped.")
EQUATION = r"q=1:\ R_{min}=\frac{1}{\alpha-1}\left[\frac{x_D}{z}-\frac{\alpha(1-x_D)}{1-z}\right];\qquad q=0:\ R_{min}=\frac{1}{\alpha-1}\left[\frac{\alpha x_D}{z}-\frac{1-x_D}{1-z}\right]-1"
SYMBOLS = ("R_min: minimum reflux ratio L_min/D [-]; alpha: light-to-heavy relative volatility [-]; x_D: light-key "
           "mole fraction in the distillate [-]; z: light-key mole fraction in the feed [-]; q: liquid fraction "
           "of the feed on a molar basis [-]")
ASSUMPTIONS = [
    "Binary mixture with constant relative volatility (get_alpha is stubbed with a fixed vector)",
    "Constant molar overflow",
    "Pinch at the feed stage, where the q-line meets the equilibrium curve",
    "q is the molar liquid fraction of the feed, so the first Underwood equation's right-hand side is 1 - q",
]
REFERENCE = "Underwood, A.J.V., Chem. Eng. Prog. 44 (1948) 603; King, Separation Processes, binary minimum reflux"
# Underwood's root is found with scipy minimize(tol=1e-10) on a squared residual, so phi is accurate only to
# about 1e-5 relative. 1e-3 covers that solver noise, while a wrong q-target or wrong flow definition
# changes R_min by O(1).
TOLERANCE = 1e-3


def residual() -> float:
    import numpy as np
    from PharmaPy.Distillation import DistillationColumn

    alpha_val, z_l, xd_l = 2.5, 0.5, 0.95
    D, B = 10.0, 10.0
    Rmin_q1 = (xd_l / z_l - alpha_val * (1 - xd_l) / (1 - z_l)) / (alpha_val - 1)        # 1.1
    Rmin_q0 = (alpha_val * xd_l / z_l - (1 - xd_l) / (1 - z_l)) / (alpha_val - 1) - 1.0  # 2.1

    res = []
    for q, R_exp in ((1.0, Rmin_q1), (0.0, Rmin_q0)):
        for perm in (False, True):
            if not perm:
                alpha = np.array([alpha_val, 1.0])
                z = np.array([z_l, 1 - z_l])
                xd = np.array([xd_l, 1 - xd_l])
                lk, hk = 0, 1
            else:
                alpha = np.array([1.0, alpha_val])
                z = np.array([1 - z_l, z_l])
                xd = np.array([1 - xd_l, xd_l])
                lk, hk = 1, 0
            xb = (z * (D + B) - D * xd) / B

            class Col(DistillationColumn):
                def get_alpha(self, pres, x_frac, _a=alpha):
                    return _a.copy()

            col = Col(pres=101325.0, q_feed=q, LK='l', HK='h',
                      perc_LK=95.0, perc_HK=5.0)
            col.LK_index = lk
            col.HK_index = hk
            Rmin = col.calc_underwood_min_reflux(xd, xb, D, B, z_feed=z)
            res.append(abs(Rmin - R_exp) / abs(R_exp))
    return float(max(res))

```
</details>


### i58_c3: Summing the dynamic stage component balances telescopes internal flows, leaving feed minus distillate and bottoms component outflows. A uniform composition state with y=x is stationary when the model's total-flow closures hold.

**Statement.** In the dynamic tray-column model with constant molar holdup, the column-wide species balance must close: summing M dx/dt over all stages (condenser to reboiler) gives F z - D x_0 - B x_N for any state. A column whose stages all hold the feed composition with y = x must be at rest, which requires total-mole closure on every stage (V' = L' - B, L' = L + qF, V = L + D).

$$
\sum_{j=0}^{N} M\frac{dx_{j,i}}{dt} = F z_i - D x_{0,i} - B x_{N,i};\qquad x_j=y_j=z\ \forall j \Rightarrow \frac{dx_{j,i}}{dt}=0
$$

**Symbols.** M: constant molar holdup per stage [mol]; x_{j,i}: liquid mole fraction of species i on stage j [-] (j=0 is the condenser/reflux drum, j=N the reboiler); y: vapour mole fraction [-]; F: feed molar flow [mol/s]; z_i: feed mole fraction [-]; D, B: distillate and bottoms flows [mol/s]; q: liquid fraction of the feed [-]

**Assumptions.**
- Constant molar overflow and equal constant molar holdup on every stage
- Total condenser; the reboiler is an equilibrium stage
- Overall balance F = D + B holds (imposed here)
- K-values are supplied by a stub: arbitrary fixed values for the telescoping check, K = 1 for the uniform-state check

**Code under test.** DynamicDistillation.material_balances

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Skogestad, S., Dynamics and control of distillation columns: a tutorial introduction, Trans IChemE 75A (1997)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("In the dynamic tray-column model with constant molar holdup, the column-wide species balance must "
             "close: summing M dx/dt over all stages (condenser to reboiler) gives F z - D x_0 - B x_N for any "
             "state. A column whose stages all hold the feed composition with y = x must be at rest, which "
             "requires total-mole closure on every stage (V' = L' - B, L' = L + qF, V = L + D).")
EQUATION = r"\sum_{j=0}^{N} M\frac{dx_{j,i}}{dt} = F z_i - D x_{0,i} - B x_{N,i};\qquad x_j=y_j=z\ \forall j \Rightarrow \frac{dx_{j,i}}{dt}=0"
SYMBOLS = ("M: constant molar holdup per stage [mol]; x_{j,i}: liquid mole fraction of species i on stage j [-] "
           "(j=0 is the condenser/reflux drum, j=N the reboiler); y: vapour mole fraction [-]; F: feed molar flow "
           "[mol/s]; z_i: feed mole fraction [-]; D, B: distillate and bottoms flows [mol/s]; q: liquid fraction "
           "of the feed [-]")
ASSUMPTIONS = [
    "Constant molar overflow and equal constant molar holdup on every stage",
    "Total condenser; the reboiler is an equilibrium stage",
    "Overall balance F = D + B holds (imposed here)",
    "K-values are supplied by a stub: arbitrary fixed values for the telescoping check, K = 1 for the uniform-state check",
]
REFERENCE = "Skogestad, S., Dynamics and control of distillation columns: a tutorial introduction, Trans IChemE 75A (1997)"
# Only algebraic evaluation of the right-hand side is involved, so round-off is ~1e-14. 1e-9 leaves wide margin.
TOLERANCE = 1e-9


def residual() -> float:
    import numpy as np
    from PharmaPy.Distillation import DynamicDistillation

    nc = 3
    N = 6          # stage indices 0..N
    nfeed = 3
    F, D = 5.0, 2.0
    B = F - D
    M = 1.7
    q = 0.7
    z = np.array([0.3, 0.45, 0.25])

    class Col(DynamicDistillation):
        def get_inputs(self, time):
            return {'Inlet': {'mole_frac': z.copy(), 'mole_flow': F}}

    class FakeInlet:
        def __init__(self, K):
            self.K = K

        def getKeqVLE(self, pres=None, temp=None, x_liq=None, **kw):
            return np.broadcast_to(self.K, np.shape(x_liq)).copy()

    def make(K):
        col = Col(pres=101325.0, q_feed=q, LK='a', HK='b',
                  perc_LK=95.0, perc_HK=5.0)
        col._Inlet = FakeInlet(K)
        col.bot_flowrate = B
        col.dist_flowrate = D
        col.reflux = 1.8
        col.num_feed = nfeed
        col.holdup = M
        col.feed_flowrate = F
        return col

    res = []

    # Case 1: arbitrary state and K-values -> column-wide species balance telescopes.
    rng = np.random.default_rng(0)
    x = rng.uniform(0.05, 1.0, size=(N + 1, nc))
    x /= x.sum(axis=1, keepdims=True)
    K = rng.uniform(0.3, 3.0, size=(N + 1, nc))
    temp = np.full(N + 1, 350.0)
    mb = make(K).material_balances(0.0, temp, x)
    dxdt = mb[:, 1:]
    lhs = M * dxdt.sum(axis=0)
    rhs = F * z - D * x[0] - B * x[-1]
    res += list(np.abs(lhs - rhs) / F)

    # Case 2: uniform feed composition everywhere with y = x (K = 1) -> no stage changes.
    x_u = np.tile(z, (N + 1, 1))
    mb2 = make(np.ones((N + 1, nc))).material_balances(0.0, temp, x_u)
    res += list((np.abs(mb2[:, 1:]) * M / F).ravel())

    return float(np.max(res))

```
</details>


## #59: Medium: [Distillation] VLE calls drop gamma_model and use ideal activity coefficients

Category: thermo_model · touched: `PharmaPy/Distillation.py`


### i59_c1: For the shortcut model’s sharp split of non-key species, component flows balance across the feed and products; key recoveries set the distillate component flows, and both product compositions normalize.

**Statement.** The shortcut global material balance must conserve every species (F z_i = D x_D,i + B x_B,i), honour the specified key recoveries, put lighter-than-LK species fully in the distillate and heavier-than-HK species fully in the bottoms, and return product mole fractions that each sum to 1.

$$
F z_i = D x_{D,i} + B x_{B,i},\quad D x_{D,i} = r_i F z_i,\quad r_i=\begin{cases}1 & i\ \text{lighter than LK}\\ f_{LK} & i=LK\\ f_{HK} & i=HK\\ 0 & i\ \text{heavier than HK}\end{cases},\quad \sum_i x_{D,i}=\sum_i x_{B,i}=1
$$

**Symbols.** F: feed molar flow [mol/s]; z_i: feed mole fraction [-]; D, B: distillate and bottoms molar flows [mol/s]; x_{D,i}, x_{B,i}: distillate/bottoms mole fractions [-]; f_LK, f_HK: fractional recoveries of light/heavy key to the distillate [-] (perc/100); r_i: fractional recovery of species i to the distillate [-]

**Assumptions.**
- Steady state, one feed and two products (distillate, bottoms)
- Sharp split of non-key species: species lighter than LK go entirely to the distillate, species heavier than HK go entirely to the bottoms
- Volatility order comes from the K-values at the feed bubble point (stubbed here with fixed K-values)
- The species list is deliberately not in volatility order, so index handling is exercised too

**Code under test.** DistillationColumn.global_material_bce

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Seader, Henley & Roper, Separation Process Principles, shortcut (Fenske-Underwood-Gilliland) method, component material balances

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("The shortcut global material balance must conserve every species "
             "(F z_i = D x_D,i + B x_B,i), honour the specified key recoveries, put "
             "lighter-than-LK species fully in the distillate and heavier-than-HK species "
             "fully in the bottoms, and return product mole fractions that each sum to 1.")
EQUATION = r"F z_i = D x_{D,i} + B x_{B,i},\quad D x_{D,i} = r_i F z_i,\quad r_i=\begin{cases}1 & i\ \text{lighter than LK}\\ f_{LK} & i=LK\\ f_{HK} & i=HK\\ 0 & i\ \text{heavier than HK}\end{cases},\quad \sum_i x_{D,i}=\sum_i x_{B,i}=1"
SYMBOLS = ("F: feed molar flow [mol/s]; z_i: feed mole fraction [-]; D, B: distillate and bottoms "
           "molar flows [mol/s]; x_{D,i}, x_{B,i}: distillate/bottoms mole fractions [-]; "
           "f_LK, f_HK: fractional recoveries of light/heavy key to the distillate [-] (perc/100); "
           "r_i: fractional recovery of species i to the distillate [-]")
ASSUMPTIONS = [
    "Steady state, one feed and two products (distillate, bottoms)",
    "Sharp split of non-key species: species lighter than LK go entirely to the distillate, species heavier than HK go entirely to the bottoms",
    "Volatility order comes from the K-values at the feed bubble point (stubbed here with fixed K-values)",
    "The species list is deliberately not in volatility order, so index handling is exercised too",
]
REFERENCE = "Seader, Henley & Roper, Separation Process Principles, shortcut (Fenske-Underwood-Gilliland) method, component material balances"
# Pure algebra on O(1) numbers; the only error is double-precision rounding (~1e-15).
TOLERANCE = 1e-9


def residual() -> float:
    import numpy as np
    from PharmaPy.Distillation import DistillationColumn

    # Volatility: A (K=4) > B (K=2) > C (K=1) > D (K=0.5); LK = B, HK = C
    names = ['C', 'A', 'D', 'B']
    K_by_name = {'A': 4.0, 'B': 2.0, 'C': 1.0, 'D': 0.5}
    K = np.array([K_by_name[n] for n in names])
    z_by_name = {'A': 0.1, 'B': 0.3, 'C': 0.4, 'D': 0.2}
    z = np.array([z_by_name[n] for n in names])
    F = 10.0  # [mol/s]
    fLK, fHK = 0.95, 0.05

    class FakeInlet:
        def getBubblePoint(self, pres=None, mole_frac=None, **kw):
            return 350.0

        def getKeqVLE(self, temp=None, pres=None, x_liq=None, **kw):
            return K.copy()

    col = DistillationColumn(pres=101325.0, q_feed=1.0, LK='B', HK='C',
                             perc_LK=100 * fLK, perc_HK=100 * fHK,
                             num_plates=10, num_feed=5)
    col._Inlet = FakeInlet()
    col.feed_flowrate = F
    col.z_feed = z
    col.name_species = names
    col.num_species = len(names)
    col.LK_index = names.index('B')
    col.HK_index = names.index('C')

    x_dist, x_bot, D, B = col.global_material_bce(z)
    x_dist = np.asarray(x_dist, dtype=float)
    x_bot = np.asarray(x_bot, dtype=float)

    rec = {'A': 1.0, 'B': fLK, 'C': fHK, 'D': 0.0}
    d_exp = np.array([rec[n] * F * z_by_name[n] for n in names])
    b_exp = F * z - d_exp
    D_exp, B_exp = d_exp.sum(), b_exp.sum()

    res = [
        abs(D - D_exp) / F,
        abs(B - B_exp) / F,
        np.max(np.abs(D * x_dist - d_exp)) / F,
        np.max(np.abs(B * x_bot - b_exp)) / F,
        np.max(np.abs(F * z - D * x_dist - B * x_bot)) / F,
        abs(x_dist.sum() - 1.0),
        abs(x_bot.sum() - 1.0),
        max(0.0, -x_dist.min()), max(0.0, -x_bot.min()),
    ]
    return float(max(res))

```
</details>


### i59_c2: Summing the stage component accumulation balances cancels internal liquid and vapor flows, leaving feed component inflow minus distillate and bottoms component outflows.

**Statement.** In the dynamic constant-holdup column model, summing the species accumulation over all stages (condenser drum, trays, reboiler) must equal the feed inflow minus the distillate and bottoms outflows: all internal liquid and vapour streams must cancel.

$$
\sum_{j=0}^{N} M \frac{dx_{j,i}}{dt} = F z_i - D x_{0,i} - B x_{N,i},\qquad L_m = L_n + qF,\; V_n = L_n + D,\; V_m = L_m - B
$$

**Symbols.** M: constant molar holdup per stage [mol]; x_{j,i}: liquid mole fraction of species i on stage j [-] (j=0 total-condenser drum, j=N reboiler); F: feed molar flow [mol/s]; z_i: feed mole fraction [-]; D, B: distillate/bottoms molar flows [mol/s]; L_n, V_n: rectifying liquid/vapour flows [mol/s]; L_m, V_m: stripping liquid/vapour flows [mol/s]; q: feed liquid fraction [-]; N: number of plates [-]

**Assumptions.**
- Constant molar holdup M on every stage and constant molar overflow within each section
- Total condenser: the drum is fed by V_n and sends L_n back as reflux plus D as product, all at x_0
- Overall molar balance F = D + B (imposed on the inputs)
- The identity holds for any stage compositions and temperatures (y_j = K_j x_j given by any positive K), because internal streams telescope

**Code under test.** DynamicDistillation.material_balances

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Skogestad, 'Dynamics and control of distillation columns: a tutorial introduction', Trans IChemE 75 (1997); constant-holdup tray material balances

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("In the dynamic constant-holdup column model, summing the species accumulation over "
             "all stages (condenser drum, trays, reboiler) must equal the feed inflow minus the "
             "distillate and bottoms outflows: all internal liquid and vapour streams must cancel.")
EQUATION = r"\sum_{j=0}^{N} M \frac{dx_{j,i}}{dt} = F z_i - D x_{0,i} - B x_{N,i},\qquad L_m = L_n + qF,\; V_n = L_n + D,\; V_m = L_m - B"
SYMBOLS = ("M: constant molar holdup per stage [mol]; x_{j,i}: liquid mole fraction of species i on stage j [-] "
           "(j=0 total-condenser drum, j=N reboiler); F: feed molar flow [mol/s]; z_i: feed mole fraction [-]; "
           "D, B: distillate/bottoms molar flows [mol/s]; L_n, V_n: rectifying liquid/vapour flows [mol/s]; "
           "L_m, V_m: stripping liquid/vapour flows [mol/s]; q: feed liquid fraction [-]; N: number of plates [-]")
ASSUMPTIONS = [
    "Constant molar holdup M on every stage and constant molar overflow within each section",
    "Total condenser: the drum is fed by V_n and sends L_n back as reflux plus D as product, all at x_0",
    "Overall molar balance F = D + B (imposed on the inputs)",
    "The identity holds for any stage compositions and temperatures (y_j = K_j x_j given by any positive K), because internal streams telescope",
]
REFERENCE = "Skogestad, 'Dynamics and control of distillation columns: a tutorial introduction', Trans IChemE 75 (1997); constant-holdup tray material balances"
# Algebraic telescoping sum of O(10) numbers; double-precision rounding only.
TOLERANCE = 1e-9


def residual() -> float:
    import numpy as np
    from PharmaPy.Distillation import DynamicDistillation

    nc = 3
    N = 6            # plates -> N+1 = 7 stages (0 = drum, 6 = reboiler)
    num_feed = 3
    F, D, B = 10.0, 4.0, 6.0      # [mol/s], F = D + B
    reflux = 2.0
    q = 0.7
    M = 5.0                        # [mol]
    z = np.array([0.3, 0.45, 0.25])
    alpha = np.array([3.0, 1.5, 0.6])

    class FakeInlet:
        def getKeqVLE(self, pres=None, temp=None, x_liq=None, **kw):
            temp = np.atleast_1d(temp)
            return alpha[None, :] * np.exp(0.01 * (temp - 350.0))[:, None] \
                * np.ones_like(x_liq)

    class Col(DynamicDistillation):
        def get_inputs(self, time):
            return {'Inlet': {'mole_frac': z.copy(), 'mole_flow': F,
                              'temp': 350.0}}

    col = Col(pres=101325.0, q_feed=q, LK='a', HK='b',
              perc_LK=95.0, perc_HK=5.0)
    col._Inlet = FakeInlet()
    col.feed_flowrate = F
    col.bot_flowrate = B
    col.dist_flowrate = D
    col.reflux = reflux
    col.num_feed = num_feed
    col.holdup = M

    rng = np.random.RandomState(0)
    x = rng.rand(N + 1, nc) + 0.05
    x = x / x.sum(axis=1, keepdims=True)
    temp = np.linspace(340.0, 380.0, N + 1)

    mat = col.material_balances(0.0, temp, x)
    dx = np.asarray(mat)[:, 1:]

    lhs = M * dx.sum(axis=0)
    rhs = F * z - D * x[0] - B * x[-1]
    return float(np.max(np.abs(lhs - rhs)) / F)

```
</details>


### i59_c3: For a binary constant-relative-volatility mixture, the Underwood minimum reflux equations reduce to the stated closed forms for saturated-liquid and saturated-vapor feeds.

**Statement.** For a binary with constant relative volatility, the Underwood minimum reflux must match the closed-form pinch-point result: for a saturated-liquid feed (q=1) the pinch is at the feed liquid composition, and for a saturated-vapour feed (q=0) at the feed vapour composition.

$$
q=1:\ R_{min}=\frac{1}{\alpha-1}\left[\frac{x_D}{z}-\frac{\alpha(1-x_D)}{1-z}\right];\qquad q=0:\ R_{min}=\frac{1}{\alpha-1}\left[\frac{\alpha x_D}{z}-\frac{1-x_D}{1-z}\right]-1
$$

**Symbols.** R_min: minimum reflux ratio L_min/D [-]; alpha: LK/HK relative volatility [-]; x_D: light-key mole fraction in the distillate [-]; z: light-key feed mole fraction [-]; q: feed liquid fraction [-]

**Assumptions.**
- Binary mixture with constant relative volatility (alpha supplied directly, so no thermo model is used)
- Constant molar overflow; pinch at the feed stage
- Saturated-liquid (q=1) and saturated-vapour (q=0) feeds
- The Underwood root phi lies between alpha_HK=1 and alpha_LK

**Code under test.** DistillationColumn.calc_underwood_min_reflux

**Kind** balance_closure; **tolerance** 0.0001 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). King, Separation Processes (2nd ed.), minimum reflux for binary constant-alpha systems; Underwood, Chem. Eng. Prog. 44 (1948)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("For a binary with constant relative volatility, the Underwood minimum reflux must "
             "match the closed-form pinch-point result: for a saturated-liquid feed (q=1) the pinch "
             "is at the feed liquid composition, and for a saturated-vapour feed (q=0) at the feed vapour composition.")
EQUATION = r"q=1:\ R_{min}=\frac{1}{\alpha-1}\left[\frac{x_D}{z}-\frac{\alpha(1-x_D)}{1-z}\right];\qquad q=0:\ R_{min}=\frac{1}{\alpha-1}\left[\frac{\alpha x_D}{z}-\frac{1-x_D}{1-z}\right]-1"
SYMBOLS = ("R_min: minimum reflux ratio L_min/D [-]; alpha: LK/HK relative volatility [-]; "
           "x_D: light-key mole fraction in the distillate [-]; z: light-key feed mole fraction [-]; "
           "q: feed liquid fraction [-]")
ASSUMPTIONS = [
    "Binary mixture with constant relative volatility (alpha supplied directly, so no thermo model is used)",
    "Constant molar overflow; pinch at the feed stage",
    "Saturated-liquid (q=1) and saturated-vapour (q=0) feeds",
    "The Underwood root phi lies between alpha_HK=1 and alpha_LK",
]
REFERENCE = "King, Separation Processes (2nd ed.), minimum reflux for binary constant-alpha systems; Underwood, Chem. Eng. Prog. 44 (1948)"
# phi comes from bounded L-BFGS-B minimisation of a squared residual (tol=1e-10),
# which leaves phi with an error of about 1e-6 relative; 1e-4 is well above that noise
# and far below a real formula or basis error (O(0.1-1)).
TOLERANCE = 1e-4


def residual() -> float:
    import numpy as np
    from PharmaPy.Distillation import DistillationColumn

    a = 2.5
    zl = 0.5
    xd = 0.95
    z = np.array([zl, 1 - zl])
    x_dist = np.array([xd, 1 - xd])
    x_bot = np.array([0.05, 0.95])
    D, B = 10.0, 10.0

    class Col(DistillationColumn):
        def get_alpha(self, pres, x_frac):
            return np.array([a, 1.0])

    expected = {
        1.0: ((xd / zl) - a * (1 - xd) / (1 - zl)) / (a - 1),        # 1.1
        0.0: ((a * xd / zl) - (1 - xd) / (1 - zl)) / (a - 1) - 1.0,  # 2.1
    }

    res = []
    for q, r_exp in expected.items():
        col = Col(pres=101325.0, q_feed=q, LK='light', HK='heavy',
                  perc_LK=95.0, perc_HK=5.0)
        col.LK_index = 0
        col.HK_index = 1
        r = col.calc_underwood_min_reflux(x_dist=x_dist, x_bot=x_bot,
                                          dist_flowrate=D, bot_flowrate=B,
                                          z_feed=z)
        res.append(abs(r - r_exp) / abs(r_exp))
    return float(max(res))

```
</details>


## #68: Critical: [Crystallizers] Energy balances crash in adiabatic/jacket modes and mix enthalpy bases

Category: units · touched: `PharmaPy/Crystallizers.py`, `PharmaPy/MixedPhases.py`


### i68_c1: For these batch and semibatch setups, liquid species inventory and liquid mass change by inlet flow minus crystallization deposition; deposition is driven by the third-moment growth term.

**Statement.** In batch and semibatch crystallizer material balances (moments method), the liquid-phase inventory of every species and the liquid mass close exactly against inflow and the crystal mass deposition rate rho_s*kv*3*G*mu_2.

$$
\frac{d(V c_j)}{dt} = \phi_{in} Q c_{in,j} - \dot m_s \delta_{j,t},\quad \frac{d(V\rho_L)}{dt} = \phi_{in} Q \rho_{L,in} - \dot m_s,\quad \dot m_s = \rho_s k_v\, 3 G \mu_2 \cdot 10^{-18}
$$

**Symbols.** V: liquid volume [m^3]; c_j: liquid mass concentration of species j [kg/m^3]; Q: inlet volumetric flow [m^3/s] (Q=0 for batch); phi_in: inlet liquid volume fraction [-]; c_in,j: inlet liquid concentration [kg/m^3]; rho_L, rho_L,in: tank/inlet liquid density [kg/m^3]; rho_s: crystal density [kg/m^3]; k_v: volume shape factor [-]; G: growth rate [um/s]; mu_2: total second moment [um^2]; delta_{j,t}: 1 if j is the crystallizing target else 0; m_s_dot: crystallization mass rate [kg/s]

**Assumptions.**
- Liquid density constant over the step (dV = dm_L/rho_L)
- Only the target species crystallizes; solvents/impurities are not incorporated in crystals
- Nucleus size rad_zero = 0, no dissolution, impurity factor = 1
- Moments carried in um^n as total (not per volume) quantities

**Code under test.** BatchCryst.material_balances and SemibatchCryst.material_balances, using the moments method.

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (population/mass balance for crystallizers)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("In batch and semibatch crystallizer material balances (moments method), the liquid-phase "
             "inventory of every species and the liquid mass close exactly against inflow and the "
             "crystal mass deposition rate rho_s*kv*3*G*mu_2.")
EQUATION = r"\frac{d(V c_j)}{dt} = \phi_{in} Q c_{in,j} - \dot m_s \delta_{j,t},\quad \frac{d(V\rho_L)}{dt} = \phi_{in} Q \rho_{L,in} - \dot m_s,\quad \dot m_s = \rho_s k_v\, 3 G \mu_2 \cdot 10^{-18}"
SYMBOLS = ("V: liquid volume [m^3]; c_j: liquid mass concentration of species j [kg/m^3]; "
           "Q: inlet volumetric flow [m^3/s] (Q=0 for batch); phi_in: inlet liquid volume fraction [-]; "
           "c_in,j: inlet liquid concentration [kg/m^3]; rho_L, rho_L,in: tank/inlet liquid density [kg/m^3]; "
           "rho_s: crystal density [kg/m^3]; k_v: volume shape factor [-]; G: growth rate [um/s]; "
           "mu_2: total second moment [um^2]; delta_{j,t}: 1 if j is the crystallizing target else 0; "
           "m_s_dot: crystallization mass rate [kg/s]")
ASSUMPTIONS = ["Liquid density constant over the step (dV = dm_L/rho_L)",
               "Only the target species crystallizes; solvents/impurities are not incorporated in crystals",
               "Nucleus size rad_zero = 0, no dissolution, impurity factor = 1",
               "Moments carried in um^n as total (not per volume) quantities"]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (population/mass balance for crystallizers)"
TOLERANCE = 1e-8  # purely algebraic evaluation of one RHS; only float round-off expected


def _import_cryst():
    import sys
    import types
    try:
        import PharmaPy.Crystallizers as m
    except ModuleNotFoundError as e:
        if e.name is None or not e.name.startswith('assimulo'):
            raise
        a = types.ModuleType('assimulo')
        s = types.ModuleType('assimulo.solvers')
        s.CVode = object
        p = types.ModuleType('assimulo.problem')
        p.Explicit_Problem = object
        a.solvers = s
        a.problem = p
        sys.modules['assimulo'] = a
        sys.modules['assimulo.solvers'] = s
        sys.modules['assimulo.problem'] = p
        sys.modules.pop('PharmaPy.Crystallizers', None)
        import PharmaPy.Crystallizers as m
    return m


def residual() -> float:
    import numpy as np
    m = _import_cryst()

    G = 0.5        # um/s
    B = 1e6        # #/m3/s (irrelevant to mass since rad=0)
    kv = 0.6
    rho_s = 1300.0
    rho_l = 950.0

    class FakeKin:
        def get_kinetics(self, conc, temp, kv_, mu=None, *a, **k):
            return B, G, 0.0

        def alpha_fn(self, conc):
            return 1.0

    class FakeSolid:
        pass

    class FakeLiquid:
        def updatePhase(self, **kw):
            pass

        def getDensity(self, *a, **k):
            return rho_l

    sol = FakeSolid()
    sol.kv = kv

    def setup(obj):
        obj.Solid_1 = sol
        obj.Liquid_1 = FakeLiquid()
        obj._Kinetics = FakeKin()
        obj.method = 'moments'
        obj.basis = 'mass_conc'
        obj.num_distr = 4
        obj.rad = 0
        obj.scale = 1
        obj.target_ind = 0
        obj.kron_jtg = np.array([1.0, 0.0, 0.0])

    mu_um = np.array([1e12, 1e14, 1e16, 1e18])          # um^n (total)
    mu_m = mu_um * (1e-6) ** np.arange(4)               # m^n
    c = np.array([300.0, 500.0, 120.0])                 # kg/m3
    V = 2.0                                             # m3 liquid
    temp = 300.0
    mdot = rho_s * kv * 3 * G * mu_um[2] * 1e-18        # kg/s
    kron = np.array([1.0, 0.0, 0.0])

    res = []

    # ---- Batch
    bc = m.BatchCryst.__new__(m.BatchCryst)
    setup(bc)
    out, _ = bc.material_balances(0.0, None, {}, (rho_l, rho_s), mu_m,
                                  mu_um.copy(), c.copy(), temp, None, V)
    out = np.asarray(out, dtype=float).ravel()
    dc = out[4:7]
    dV = out[7]
    dVc = V * dc + c * dV
    scale = mdot
    res.append(np.max(np.abs(dVc - (-mdot * kron))) / scale)
    res.append(abs(rho_l * dV - (-mdot)) / scale)
    res.append(abs(rho_s * kv * 1e-18 * out[3] - mdot) / scale)

    # ---- Semibatch
    sb = m.SemibatchCryst.__new__(m.SemibatchCryst)
    setup(sb)
    Q = 1e-3
    c_in = np.array([400.0, 500.0, 50.0])
    rho_in = 980.0
    phi_in = [0.9, 0.1]
    u = {'Inlet': {'vol_flow': Q, 'distrib': np.array([1e9, 1e10, 1e11, 1e12])},
         'Liquid_1': {'mass_conc': c_in}}
    rhos = [np.array([rho_l, rho_s]), np.array([rho_in, rho_s])]
    out, _ = sb.material_balances(0.0, None, u, rhos, mu_m, mu_um.copy(),
                                  c.copy(), temp, None, V, phi_in)
    out = np.asarray(out, dtype=float).ravel()
    dc = out[4:7]
    dV = out[7]
    dVc = V * dc + c * dV
    expected = phi_in[0] * Q * c_in - mdot * kron
    scale = max(mdot, phi_in[0] * Q * np.max(np.abs(c_in)))
    res.append(np.max(np.abs(dVc - expected)) / scale)
    res.append(abs(rho_l * dV - (phi_in[0] * Q * rho_in - mdot)) / scale)

    return float(max(res))

```
</details>


### i68_c2: In a perfectly mixed MSMPR with constant slurry volume, the liquid species inventory per slurry volume changes by liquid inlet minus outlet flow and crystallization. With matched inlet and tank solid fractions, liquid fraction decreases by the crystal volume formed.

**Statement.** In a constant-volume MSMPR (moments method), the liquid-phase species inventory per slurry volume, phi*c_j, obeys inflow - outflow - crystallization, with the liquid fraction phi decreasing by the crystal volume formed (m_dot/rho_s).

$$
\phi\frac{dc_j}{dt} + c_j\frac{d\phi}{dt} = \frac{Q}{V}(\phi_{in}c_{in,j} - \phi c_j) - \dot m_s\delta_{j,t},\quad \frac{d\phi}{dt} = \frac{Q}{V}(\phi_{in}-\phi) - \frac{\dot m_s}{\rho_s},\quad \dot m_s = \rho_s k_v 3G\mu_2 10^{-18}
$$

**Symbols.** phi = 1 - k_v mu_3: liquid volume fraction of slurry [-]; c_j: liquid mass concentration [kg/m^3]; Q: slurry volumetric flow in = out [m^3/s]; V: slurry volume [m^3]; phi_in: inlet liquid fraction [-]; c_in,j: inlet liquid concentration [kg/m^3]; rho_s: crystal density [kg/m^3]; k_v: shape factor [-]; G: growth rate [um/s]; mu_2: second moment per slurry volume [um^2/m^3]; m_s_dot: crystallization rate per slurry volume [kg/m^3/s]; delta_{j,t}: 1 for target species

**Assumptions.**
- Constant slurry volume, outlet flow equals inlet flow, perfectly mixed outlet
- Inlet solids volume fraction chosen equal to the tank's (phi_in = phi) so the solids-flow contribution to dphi/dt vanishes
- Only the target species crystallizes; rad_zero = 0; no dissolution; impurity factor 1
- Crystal density constant

**Code under test.** MSMPR.material_balances and its method_of_moments path.

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (MSMPR population and mass balances)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("In a constant-volume MSMPR (moments method), the liquid-phase species inventory per slurry "
             "volume, phi*c_j, obeys inflow - outflow - crystallization, with the liquid fraction phi "
             "decreasing by the crystal volume formed (m_dot/rho_s).")
EQUATION = r"\phi\frac{dc_j}{dt} + c_j\frac{d\phi}{dt} = \frac{Q}{V}(\phi_{in}c_{in,j} - \phi c_j) - \dot m_s\delta_{j,t},\quad \frac{d\phi}{dt} = \frac{Q}{V}(\phi_{in}-\phi) - \frac{\dot m_s}{\rho_s},\quad \dot m_s = \rho_s k_v 3G\mu_2 10^{-18}"
SYMBOLS = ("phi = 1 - k_v mu_3: liquid volume fraction of slurry [-]; c_j: liquid mass concentration [kg/m^3]; "
           "Q: slurry volumetric flow in = out [m^3/s]; V: slurry volume [m^3]; phi_in: inlet liquid fraction [-]; "
           "c_in,j: inlet liquid concentration [kg/m^3]; rho_s: crystal density [kg/m^3]; k_v: shape factor [-]; "
           "G: growth rate [um/s]; mu_2: second moment per slurry volume [um^2/m^3]; "
           "m_s_dot: crystallization rate per slurry volume [kg/m^3/s]; delta_{j,t}: 1 for target species")
ASSUMPTIONS = ["Constant slurry volume, outlet flow equals inlet flow, perfectly mixed outlet",
               "Inlet solids volume fraction chosen equal to the tank's (phi_in = phi) so the solids-flow "
               "contribution to dphi/dt vanishes",
               "Only the target species crystallizes; rad_zero = 0; no dissolution; impurity factor 1",
               "Crystal density constant"]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (MSMPR population and mass balances)"
TOLERANCE = 1e-8  # algebraic single-RHS evaluation; float round-off only


def _import_cryst():
    import sys
    import types
    try:
        import PharmaPy.Crystallizers as m
    except ModuleNotFoundError as e:
        if e.name is None or not e.name.startswith('assimulo'):
            raise
        a = types.ModuleType('assimulo')
        s = types.ModuleType('assimulo.solvers')
        s.CVode = object
        p = types.ModuleType('assimulo.problem')
        p.Explicit_Problem = object
        a.solvers = s
        a.problem = p
        sys.modules['assimulo'] = a
        sys.modules['assimulo.solvers'] = s
        sys.modules['assimulo.problem'] = p
        sys.modules.pop('PharmaPy.Crystallizers', None)
        import PharmaPy.Crystallizers as m
    return m


def residual() -> float:
    import numpy as np
    m = _import_cryst()

    G = 0.5
    B = 1e6
    kv = 0.6
    rho_s = 1300.0
    rho_l = 950.0

    class FakeKin:
        def get_kinetics(self, conc, temp, kv_, mu=None, *a, **k):
            return B, G, 0.0

        def alpha_fn(self, conc):
            return 1.0

    class FakeSolid:
        pass

    class FakeLiquid:
        def updatePhase(self, **kw):
            pass

        def getDensity(self, *a, **k):
            return rho_l

    sol = FakeSolid()
    sol.kv = kv
    sol.moments = np.zeros(4)

    ms = m.MSMPR.__new__(m.MSMPR)
    ms.Solid_1 = sol
    ms.Liquid_1 = FakeLiquid()
    ms._Kinetics = FakeKin()
    ms.method = 'moments'
    ms.basis = 'mass_conc'
    ms.num_distr = 4
    ms.rad = 0
    ms.scale = 1
    ms.target_ind = 0
    ms.kron_jtg = np.array([1.0, 0.0, 0.0])
    kron = ms.kron_jtg.copy()

    mu_um = np.array([1e11, 1e13, 1e15, 1e17])           # um^n / m3 slurry
    mu_m = mu_um * (1e-6) ** np.arange(4)                # m^n / m3 (mu3 = 0.1)
    phi = 1 - kv * mu_m[3]
    phi_in_l = phi                                       # inlet solids fraction = tank
    phi_in = np.array([phi_in_l, 1 - phi_in_l])

    c = np.array([300.0, 500.0, 120.0])
    c_in = np.array([420.0, 480.0, 90.0])
    Q = 2e-3
    V = 1.5
    temp = 300.0

    u = {'Inlet': {'vol_flow': Q, 'mu_n': mu_m.copy()},
         'Liquid_1': {'mass_conc': c_in}}
    rhos = [np.array([rho_l, rho_s]), np.array([rho_l, rho_s])]

    out, _ = ms.material_balances(0.0, None, u, rhos, mu_m, mu_um.copy(),
                                  c.copy(), temp, None, V, phi_in)
    out = np.asarray(out, dtype=float).ravel()
    dc = out[4:7]

    mdot = rho_s * kv * 3 * G * mu_um[2] * 1e-18     # kg/m3/s
    dphi = Q / V * (phi_in_l - phi) - mdot / rho_s
    lhs = phi * dc + c * dphi
    rhs = Q / V * (phi_in_l * c_in - phi * c) - mdot * kron

    scale = max(mdot, Q / V * np.max(np.abs(c_in)))
    r1 = np.max(np.abs(lhs - rhs)) / scale
    # solid inventory: k_v*rho_s*dmu3/dt equals deposition (inlet mu3 = tank mu3 -> no net flow)
    r2 = abs(kv * rho_s * 1e-18 * out[3] - mdot) / mdot
    return float(max(r1, r2))

```
</details>


### i68_c3: For an ideal two-phase slurry with additive phase volumes and enthalpies, phase fractions determine mixture density and mass fractions; slurry enthalpy density is the sum of phase enthalpy densities and equals mixture density times mass-specific enthalpy.

**Statement.** Slurry phase fractions, mixture density and enthalpy must be mutually consistent: the solid mass fraction follows from the volume fraction and phase densities, and the volumetric enthalpy equals the mixture density times the mass-specific enthalpy.

$$
\phi_s = k_v\mu_3,\ \rho_m = (1-\phi_s)\rho_L + \phi_s\rho_S,\ w_s = \frac{\phi_s\rho_S}{\rho_m},\ \hat h = (1-w_s)h_L + w_s h_S,\ \tilde h = \rho_m \hat h
$$

**Symbols.** phi_s: solid volume fraction [-]; k_v: volume shape factor [-]; mu_3: third moment per slurry volume [m^3/m^3]; rho_L, rho_S: liquid/solid mass densities [kg/m^3]; rho_m: slurry density [kg/m^3]; w_s: solid mass fraction [-]; h_L, h_S: phase specific enthalpies [J/kg]; hat h: slurry specific enthalpy [J/kg]; tilde h: slurry enthalpy density [J/m^3]

**Assumptions.**
- Ideal two-phase mixture: volumes and enthalpies are additive between phases
- mu_3 stored per unit slurry volume in m^3/m^3 (Slurry.moments)
- Phase properties evaluated at the same temperature

**Code under test.** Slurry.getFractions, Slurry.getDensity(total=True), and Slurry.getEnthalpy in PharmaPy.MixedPhases.

**Kind** dimensional; **tolerance** 1e-09 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). none confident

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 0
KIND = "dimensional"
STATEMENT = ("Slurry phase fractions, mixture density and enthalpy must be mutually consistent: the solid "
             "mass fraction follows from the volume fraction and phase densities, and the volumetric "
             "enthalpy equals the mixture density times the mass-specific enthalpy.")
EQUATION = r"\phi_s = k_v\mu_3,\ \rho_m = (1-\phi_s)\rho_L + \phi_s\rho_S,\ w_s = \frac{\phi_s\rho_S}{\rho_m},\ \hat h = (1-w_s)h_L + w_s h_S,\ \tilde h = \rho_m \hat h"
SYMBOLS = ("phi_s: solid volume fraction [-]; k_v: volume shape factor [-]; mu_3: third moment per slurry "
           "volume [m^3/m^3]; rho_L, rho_S: liquid/solid mass densities [kg/m^3]; rho_m: slurry density "
           "[kg/m^3]; w_s: solid mass fraction [-]; h_L, h_S: phase specific enthalpies [J/kg]; "
           "hat h: slurry specific enthalpy [J/kg]; tilde h: slurry enthalpy density [J/m^3]")
ASSUMPTIONS = ["Ideal two-phase mixture: volumes and enthalpies are additive between phases",
               "mu_3 stored per unit slurry volume in m^3/m^3 (Slurry.moments)",
               "Phase properties evaluated at the same temperature"]
REFERENCE = "none confident"
TOLERANCE = 1e-9  # closed-form algebra on scalars; only float round-off expected


def residual() -> float:
    import numpy as np
    from PharmaPy.MixedPhases import Slurry

    kv = 0.6
    rho_l = 900.0
    rho_s = 1400.0
    T = 320.0
    Tref = 298.15

    class FakeLiquid:
        def getDensity(self, temp=None, basis='mass'):
            return rho_l

        def getEnthalpy(self, temp=None, basis='mass', **kw):
            return 2000.0 * (temp - Tref)

    class FakeSolid:
        def getDensity(self, temp=None, basis='mass'):
            return rho_s

        def getEnthalpy(self, temp=None, basis='mass', **kw):
            return 1200.0 * (temp - Tref)

    sol = FakeSolid()
    sol.kv = kv

    s = Slurry.__new__(Slurry)
    s.Liquid_1 = FakeLiquid()
    s.Solid_1 = sol
    s.moments = np.array([1e9, 1e3, 1e-3, 0.2])   # m^n/m^3, mu3 = 0.2

    phi_s = kv * 0.2
    phi_l = 1 - phi_s
    rho_m = phi_l * rho_l + phi_s * rho_s
    w_s = phi_s * rho_s / rho_m
    h_l = 2000.0 * (T - Tref)
    h_s = 1200.0 * (T - Tref)
    h_mass = (1 - w_s) * h_l + w_s * h_s
    h_vol = phi_l * rho_l * h_l + phi_s * rho_s * h_s

    res = []
    vf = np.asarray(s.getFractions(), dtype=float)
    res.append(np.max(np.abs(vf - [phi_l, phi_s])))
    mf = np.asarray(s.getFractions(vol_basis=False), dtype=float)
    res.append(np.max(np.abs(mf - [1 - w_s, w_s])))
    res.append(abs(float(s.getDensity(total=True)) - rho_m) / rho_m)
    hm = float(s.getEnthalpy(T, volumetric=False))
    res.append(abs(hm - h_mass) / abs(h_mass))
    hv = float(s.getEnthalpy(T))
    res.append(abs(hv - h_vol) / abs(h_vol))
    # cross-consistency: volumetric = density * specific
    res.append(abs(hv - rho_m * hm) / abs(h_vol))
    return float(max(res))

```
</details>


## #72: High: [Distillation] Shortcut design crashes below Rmin and ignores q_feed in Underwood calculation

Category: thermo_model · touched: `PharmaPy/Distillation.py`


### i72_c1: Summing the component material balances over the condenser, trays, feed stage, and reboiler cancels internal flows, leaving feed minus distillate and bottoms.

**Statement.** Summed over all stages (total condenser, trays, reboiler), the species accumulation in the dynamic constant-molar-overflow distillation model equals feed minus distillate minus bottoms, for any tray compositions and K-values.

$$
\sum_{j=0}^{N} M\,\frac{dx_{j,i}}{dt} = F z_i - D x_{0,i} - B x_{N,i}\quad \forall i
$$

**Symbols.** M: constant molar holdup per stage [mol]; x_{j,i}: liquid mole fraction of species i on stage j (j=0 reflux drum/total condenser, j=N reboiler) [-]; F: feed molar flow [mol/s]; z_i: feed mole fraction [-]; D: distillate molar flow [mol/s]; B: bottoms molar flow [mol/s]; t: time [s]

**Assumptions.**
- Constant molar holdup on every stage
- Constant molar overflow: V_n = L_n + D in the rectifying section, V_m = L_m - B in the stripping section
- Total condenser: the reflux and distillate have the composition of the drum liquid x_0
- Internal stage-to-stage streams cancel when summed (they leave one stage and enter the next)
- Single feed stream with constant flow and composition

**Code under test.** PharmaPy.Distillation.DynamicDistillation.material_balances

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Skogestad, S., 'Dynamics and control of distillation columns: a tutorial introduction', Trans IChemE 75A (1997)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("Summed over all stages (total condenser, trays, reboiler), the species accumulation in the dynamic "
             "constant-molar-overflow distillation model equals feed minus distillate minus bottoms, for any "
             "tray compositions and K-values.")
EQUATION = r"\sum_{j=0}^{N} M\,\frac{dx_{j,i}}{dt} = F z_i - D x_{0,i} - B x_{N,i}\quad \forall i"
SYMBOLS = ("M: constant molar holdup per stage [mol]; x_{j,i}: liquid mole fraction of species i on stage j "
           "(j=0 reflux drum/total condenser, j=N reboiler) [-]; F: feed molar flow [mol/s]; z_i: feed mole "
           "fraction [-]; D: distillate molar flow [mol/s]; B: bottoms molar flow [mol/s]; t: time [s]")
ASSUMPTIONS = ["Constant molar holdup on every stage",
               "Constant molar overflow: V_n = L_n + D in the rectifying section, V_m = L_m - B in the stripping section",
               "Total condenser: the reflux and distillate have the composition of the drum liquid x_0",
               "Internal stage-to-stage streams cancel when summed (they leave one stage and enter the next)",
               "Single feed stream with constant flow and composition"]
REFERENCE = "Skogestad, S., 'Dynamics and control of distillation columns: a tutorial introduction', Trans IChemE 75A (1997)"
# Algebraic identity evaluated once; only round-off from O(10) terms -> 1e-9
TOLERANCE = 1e-9


def residual() -> float:
    import numpy as np
    from PharmaPy.Distillation import DynamicDistillation

    names = ['A', 'B', 'C']
    a = np.array([2.0, 1.0, 0.5])
    b = np.array([0.02, 0.03, 0.04])

    class FakeInlet:
        name_species = names

        def getKeqVLE(self, pres=None, temp=None, x_liq=None, **kw):
            temp = np.atleast_1d(np.asarray(temp, dtype=float))
            return a[None, :] * np.exp(b[None, :] * (temp[:, None] - 360.0))

    F, D, B, R, q, M = 10.0, 4.0, 6.0, 2.0, 0.6, 3.0
    z = np.array([0.3, 0.3, 0.4])
    N, nf = 5, 2

    col = DynamicDistillation(pres=101325.0, q_feed=q, LK='A', HK='B',
                              perc_LK=95.0, perc_HK=5.0)
    col._Inlet = FakeInlet()
    col.name_species = names
    col.num_species = 3
    col.feed_flowrate = F
    col.bot_flowrate = B
    col.dist_flowrate = D
    col.reflux = R
    col.num_feed = nf
    col.holdup = M
    col.get_inputs = lambda t: {'Inlet': {'mole_frac': z, 'mole_flow': F}}

    rng = np.random.RandomState(0)
    x = rng.uniform(0.05, 1.0, size=(N + 1, 3))
    x = x / x.sum(axis=1, keepdims=True)
    temp = np.linspace(340.0, 380.0, N + 1)

    out = np.asarray(col.material_balances(0.0, temp, x))
    dxdt = out[:, 1:]

    lhs = M * dxdt.sum(axis=0)
    rhs = F * z - D * x[0] - B * x[-1]
    scale = max(np.abs(F * z).max(), 1e-12)
    return float(np.max(np.abs(lhs - rhs)) / scale)

```
</details>


### i72_c2: Under the specified sharp non-key split and key recoveries, each product's component flow equals the feed component flow times its assigned recovery or unrecovered fraction; the two products close the component balance.

**Statement.** The shortcut global material balance gives the specified fractional recoveries of the light and heavy keys in the distillate, sends all lighter non-keys to the distillate and all heavier non-keys to the bottoms, and closes the species balance F z = D x_D + B x_B.

$$
D x_{D,i} = r_i F z_i,\quad B x_{B,i} = (1-r_i) F z_i,\quad r_{LK}=\tfrac{perc_{LK}}{100},\ r_{HK}=\tfrac{perc_{HK}}{100},\ r_{LNK}=1,\ r_{HNK}=0
$$

**Symbols.** F: feed molar flow [mol/s]; z_i: feed mole fraction [-]; D, B: distillate and bottoms molar flows [mol/s]; x_{D,i}, x_{B,i}: distillate and bottoms mole fractions [-]; r_i: fractional recovery of species i in the distillate [-]; LK/HK: light/heavy key; LNK/HNK: lighter/heavier non-key species

**Assumptions.**
- Steady state
- Sharp split of non-keys: species more volatile than the LK all go to the distillate, species less volatile than the HK all go to the bottoms
- perc_LK and perc_HK are percentages of the feed amount of each key that ends up in the distillate
- Volatility order is set by the K-values (constant K-values from a mock thermo object)

**Code under test.** PharmaPy.Distillation._BaseDistillation.global_material_bce, exercised through DistillationColumn

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Seader, Henley & Roper, Separation Process Principles, chapter on approximate methods for multicomponent distillation (Fenske-Underwood-Gilliland)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("The shortcut global material balance gives the specified fractional recoveries of the light and heavy "
             "keys in the distillate, sends all lighter non-keys to the distillate and all heavier non-keys to the "
             "bottoms, and closes the species balance F z = D x_D + B x_B.")
EQUATION = r"D x_{D,i} = r_i F z_i,\quad B x_{B,i} = (1-r_i) F z_i,\quad r_{LK}=\tfrac{perc_{LK}}{100},\ r_{HK}=\tfrac{perc_{HK}}{100},\ r_{LNK}=1,\ r_{HNK}=0"
SYMBOLS = ("F: feed molar flow [mol/s]; z_i: feed mole fraction [-]; D, B: distillate and bottoms molar flows "
           "[mol/s]; x_{D,i}, x_{B,i}: distillate and bottoms mole fractions [-]; r_i: fractional recovery of "
           "species i in the distillate [-]; LK/HK: light/heavy key; LNK/HNK: lighter/heavier non-key species")
ASSUMPTIONS = ["Steady state",
               "Sharp split of non-keys: species more volatile than the LK all go to the distillate, species less volatile than the HK all go to the bottoms",
               "perc_LK and perc_HK are percentages of the feed amount of each key that ends up in the distillate",
               "Volatility order is set by the K-values (constant K-values from a mock thermo object)"]
REFERENCE = "Seader, Henley & Roper, Separation Process Principles, chapter on approximate methods for multicomponent distillation (Fenske-Underwood-Gilliland)"
# Pure algebra -> round-off only
TOLERANCE = 1e-9


def residual() -> float:
    import numpy as np
    from PharmaPy.Distillation import DistillationColumn

    names = ['A', 'B', 'C', 'D']           # volatility order A > B > C > D
    K = np.array([4.0, 2.0, 1.0, 0.5])
    F = 10.0
    z = np.array([0.1, 0.3, 0.4, 0.2])

    class FakeInlet:
        def __init__(self):
            self.name_species = names
            self.mole_flow = F
            self.mole_frac = z.copy()
            self.pres = None
            self.path_data = None

        def getBubblePoint(self, pres=None, mole_frac=None, **kw):
            return 350.0

        def getKeqVLE(self, temp=None, pres=None, **kw):
            return K.copy()

    rLK, rHK = 0.95, 0.05
    col = DistillationColumn(pres=101325.0, q_feed=1.0, LK='B', HK='C',
                             perc_LK=100 * rLK, perc_HK=100 * rHK)
    col.Inlet = FakeInlet()

    x_dist, x_bot, dist_flow, bot_flow = col.global_material_bce(z.copy())
    x_dist = np.asarray(x_dist, dtype=float)
    x_bot = np.asarray(x_bot, dtype=float)

    r = np.array([1.0, rLK, rHK, 0.0])
    d_exp = r * F * z
    b_exp = (1 - r) * F * z

    res = []
    res.append(np.max(np.abs(dist_flow * x_dist - d_exp)) / F)
    res.append(np.max(np.abs(bot_flow * x_bot - b_exp)) / F)
    res.append(abs(dist_flow - d_exp.sum()) / F)
    res.append(abs(bot_flow - b_exp.sum()) / F)
    res.append(abs(x_dist.sum() - 1.0))
    res.append(abs(x_bot.sum() - 1.0))
    return float(max(res))

```
</details>


### i72_c3: For the model's constant molar overflow flow definitions, the rectifying vapor flow is (R+1)D and its difference from stripping vapor flow is the vapor portion of the feed when F=D+B.

**Statement.** In the dynamic constant-molar-overflow column, the rectifying vapour flow is (R+1)D, and the vapour flow drops across the feed stage by exactly the vapour part of the feed, (1-q)F.

$$
V_n = (R+1)D,\qquad V_n - V_m = (1-q)F
$$

**Symbols.** V_n: rectifying-section vapour flow [mol/s]; V_m: stripping-section vapour flow [mol/s]; R: reflux ratio L_n/D [-]; D: distillate flow [mol/s]; F: feed flow [mol/s]; q: liquid fraction of the feed (molar) [-]. V_n and V_m are inferred from stage derivatives using M dx_j/dt = V (y_{j+1}-y_j) when the liquid composition is the same on every stage

**Assumptions.**
- Constant molar overflow in each section
- Total condenser, so V_n = L_n + D
- Feed of quality q adds qF to the liquid and (1-q)F to the vapour at the feed stage (q-line)
- Overall balance F = D + B holds for the chosen flows
- Same liquid composition on every stage, so the liquid terms cancel on trays and in the condenser and only vapour terms remain

**Code under test.** PharmaPy.Distillation.DynamicDistillation.material_balances

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). McCabe, Smith & Harriott, Unit Operations of Chemical Engineering, McCabe-Thiele method (feed-quality q-line)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("In the dynamic constant-molar-overflow column, the rectifying vapour flow is (R+1)D, and the vapour "
             "flow drops across the feed stage by exactly the vapour part of the feed, (1-q)F.")
EQUATION = r"V_n = (R+1)D,\qquad V_n - V_m = (1-q)F"
SYMBOLS = ("V_n: rectifying-section vapour flow [mol/s]; V_m: stripping-section vapour flow [mol/s]; R: reflux "
           "ratio L_n/D [-]; D: distillate flow [mol/s]; F: feed flow [mol/s]; q: liquid fraction of the feed "
           "(molar) [-]. V_n and V_m are inferred from stage derivatives using M dx_j/dt = V (y_{j+1}-y_j) "
           "when the liquid composition is the same on every stage")
ASSUMPTIONS = ["Constant molar overflow in each section",
               "Total condenser, so V_n = L_n + D",
               "Feed of quality q adds qF to the liquid and (1-q)F to the vapour at the feed stage (q-line)",
               "Overall balance F = D + B holds for the chosen flows",
               "Same liquid composition on every stage, so the liquid terms cancel on trays and in the condenser and only vapour terms remain"]
REFERENCE = "McCabe, Smith & Harriott, Unit Operations of Chemical Engineering, McCabe-Thiele method (feed-quality q-line)"
# Linear least-squares inversion of algebraic expressions -> round-off only
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.Distillation import DynamicDistillation

    names = ['A', 'B', 'C']
    a = np.array([2.0, 1.0, 0.5])
    b = np.array([0.02, 0.03, 0.04])

    class FakeInlet:
        name_species = names

        def getKeqVLE(self, pres=None, temp=None, x_liq=None, **kw):
            temp = np.atleast_1d(np.asarray(temp, dtype=float))
            return a[None, :] * np.exp(b[None, :] * (temp[:, None] - 360.0))

    F, D, B, R, q, M = 10.0, 4.0, 6.0, 2.0, 0.6, 3.0
    z = np.array([0.3, 0.3, 0.4])
    N, nf = 6, 3

    col = DynamicDistillation(pres=101325.0, q_feed=q, LK='A', HK='B',
                              perc_LK=95.0, perc_HK=5.0)
    col._Inlet = FakeInlet()
    col.name_species = names
    col.num_species = 3
    col.feed_flowrate = F
    col.bot_flowrate = B
    col.dist_flowrate = D
    col.reflux = R
    col.num_feed = nf
    col.holdup = M
    col.get_inputs = lambda t: {'Inlet': {'mole_frac': z, 'mole_flow': F}}

    x = np.tile(z, (N + 1, 1))
    temp = np.linspace(340.0, 380.0, N + 1)
    y = FakeInlet().getKeqVLE(temp=temp) * x

    out = np.asarray(col.material_balances(0.0, temp, x))
    dxdt = out[:, 1:]

    def infer(j, below):
        dy = below - y[j]
        return float(np.dot(M * dxdt[j], dy) / np.dot(dy, dy))

    Vn_exp = (R + 1) * D
    Vm_exp = Vn_exp - (1 - q) * F

    res = []
    # condenser: M dx0/dt = Vn (y1 - x0)
    dy0 = y[1] - x[0]
    res.append(abs(np.dot(M * dxdt[0], dy0) / np.dot(dy0, dy0) - Vn_exp) / Vn_exp)
    for j in range(1, nf):              # rectifying trays
        res.append(abs(infer(j, y[j + 1]) - Vn_exp) / Vn_exp)
    for j in range(nf + 1, N):          # stripping trays
        res.append(abs(infer(j, y[j + 1]) - Vm_exp) / Vm_exp)
    return float(max(res))

```
</details>


## #74: High: [SolidLiquidSep] DeliquoringStep treats micrometer crystal sizes as meters

Category: units · touched: `PharmaPy/Drying_Model.py`, `PharmaPy/SolidLiquidSep.py`


### i74_c1: Liquid component mass balances imply the mass-fraction rate and saturation rate relations only when the liquid composition used by the balance is normalized.

**Statement.** Per-species liquid mass balance in the drying cake: the liquid mass-fraction rates returned by Drying.unit_model must follow from the species drying rates and the *actual* liquid composition in the state vector, so they sum to zero, and the saturation rate must equal the total evaporation rate divided by porosity times the liquid density of that composition.

$$
\frac{dx_i}{dt} = \frac{(w_i - x_i W)}{S\,W}\frac{dS}{dt},\quad \sum_i \frac{dx_i}{dt}=0,\quad \varepsilon\,\rho_l\frac{dS}{dt}=-W,\quad \rho_l=\Big(\sum_i x_i/\rho_i\Big)^{-1},\quad W=\sum_i w_i,\ w_i=r_i M_i
$$

**Symbols.** x_i: liquid mass fraction of volatile i in the input state [-]; S: saturation [-]; w_i: mass drying rate of volatile i [kg/m^3/s]; r_i: molar drying rate [mol/m^3/s]; M_i: molar mass [kg/mol]; W: total mass drying rate [kg/m^3/s]; epsilon: cake porosity [-]; rho_i: pure-liquid density of i [kg/m^3]; rho_l: liquid mixture density [kg/m^3]

**Assumptions.**
- Liquid is immobile within a node during drying (no liquid convection term)
- Liquid density is treated as constant over the time derivative (as in the model's saturation equation)
- Ideal volume additivity for the liquid mixture density
- Liquid mass fractions of volatiles in the state sum to one
- Drying-rate limiter eta = 1 (default eta_fun) and energy balance stubbed out (does not affect material RHS)

**Code under test.** PharmaPy.Drying_Model.Drying.unit_model and Drying.material_balance

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena (species continuity equation); Mujumdar, Handbook of Industrial Drying

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("Per-species liquid mass balance in the drying cake: the liquid mass-fraction "
             "rates returned by Drying.unit_model must follow from the species drying rates "
             "and the *actual* liquid composition in the state vector, so they sum to zero, "
             "and the saturation rate must equal the total evaporation rate divided by "
             "porosity times the liquid density of that composition.")
EQUATION = (r"\frac{dx_i}{dt} = \frac{(w_i - x_i W)}{S\,W}\frac{dS}{dt},\quad "
            r"\sum_i \frac{dx_i}{dt}=0,\quad "
            r"\varepsilon\,\rho_l\frac{dS}{dt}=-W,\quad \rho_l=\Big(\sum_i x_i/\rho_i\Big)^{-1},\quad W=\sum_i w_i,\ w_i=r_i M_i")
SYMBOLS = ("x_i: liquid mass fraction of volatile i in the input state [-]; S: saturation [-]; "
           "w_i: mass drying rate of volatile i [kg/m^3/s]; r_i: molar drying rate [mol/m^3/s]; "
           "M_i: molar mass [kg/mol]; W: total mass drying rate [kg/m^3/s]; "
           "epsilon: cake porosity [-]; rho_i: pure-liquid density of i [kg/m^3]; "
           "rho_l: liquid mixture density [kg/m^3]")
ASSUMPTIONS = [
    "Liquid is immobile within a node during drying (no liquid convection term)",
    "Liquid density is treated as constant over the time derivative (as in the model's saturation equation)",
    "Ideal volume additivity for the liquid mixture density",
    "Liquid mass fractions of volatiles in the state sum to one",
    "Drying-rate limiter eta = 1 (default eta_fun) and energy balance stubbed out (does not affect material RHS)",
]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena (species continuity equation); Mujumdar, Handbook of Industrial Drying"
TOLERANCE = 1e-8  # purely algebraic RHS evaluation; float64 round-off is ~1e-15 relative


def residual() -> float:
    import numpy as np
    from types import SimpleNamespace
    from PharmaPy.Drying_Model import Drying

    dryer = Drying(number_nodes=2, supercrit_names=["nitrogen"])
    dryer.num_volatiles = 2
    dryer.idx_volatiles = np.array([0, 2])
    dryer.idx_supercrit = np.array([1])
    dryer.porosity = 0.5
    dryer.rho_sol = 1500.0
    dryer.s_inf = 0.1
    dryer.k_perm = 1e-12
    dryer.dPg_dz = 2.0
    dryer.dz = np.ones(2) * 0.01
    dryer.pres_gas = np.array([101325.0, 101000.0])
    rho_pure = np.array([800.0, 850.0, 900.0])
    mw = np.array([18.0, 28.0, 46.0])
    dryer.Liquid_1 = SimpleNamespace(num_species=3, mw=mw, rho_liq=rho_pure)
    dryer.Vapor_1 = SimpleNamespace(
        mw=mw, getViscosity=lambda temp, mass_frac: np.ones(2) * 1.8e-5)
    dryer.get_inputs = lambda time: {
        "Inlet": {"mass_frac": np.array([0.05, 0.90, 0.05]), "temp": 300.0}}
    molar_rate = np.array([[2.0, 0.0, 4.0],
                           [3.0, 0.0, 5.0]])  # [mol/m^3/s]
    dryer.get_drying_rate = lambda x_liq, temp_sol, y_gas, p_gas: molar_rate.copy()
    dryer.energy_balance = lambda *a, **k: [np.zeros(2), np.zeros(2)]

    satur = np.array([0.6, 0.7])
    x_in = np.array([[0.55, 0.45],
                     [0.60, 0.40]])
    states = np.array([
        [satur[0], 0.10, 0.80, 0.10, x_in[0, 0], x_in[0, 1], 300.0, 299.0],
        [satur[1], 0.20, 0.70, 0.10, x_in[1, 0], x_in[1, 1], 301.0, 300.0],
    ])
    out = np.asarray(dryer.unit_model(0.0, states.ravel().copy())).reshape(2, 8)
    dS = out[:, 0]
    dx = out[:, 4:6]

    w = molar_rate[:, [0, 2]] * (mw[[0, 2]] / 1000.0)  # [kg/m^3/s]
    W = w.sum(axis=1)
    eps_ = dryer.porosity
    rho_mix = 1.0 / np.sum(x_in / rho_pure[[0, 2]], axis=1)

    res = 0.0
    # (a) Saturation rate from total liquid mass balance
    dS_exp = -W / (eps_ * rho_mix)
    res = max(res, np.max(np.abs(dS - dS_exp) / np.abs(dS_exp)))
    # (b) species balance, using the code's own dS/dt (density-independent form)
    dx_exp = (w - x_in * W[:, None]) / (satur[:, None] * W[:, None]) * dS[:, None]
    scale = np.max(np.abs(dx_exp))
    res = max(res, np.max(np.abs(dx - dx_exp)) / scale)
    # (c) mass fractions stay normalised
    res = max(res, np.max(np.abs(dx.sum(axis=1))) / max(np.max(np.abs(dx)), 1e-300))
    return float(res)

```
</details>


### i74_c2: For constant-pressure filtration with the Ruth relation implemented by Filter.material_balance, the filtrate mass rate is the reciprocal time-volume slope converted from volume to mass; the upstream liquid mass rate is its negative.

**Statement.** Constant-pressure cake filtration: the Filter.material_balance filtrate rate must equal the reciprocal of the derivative of the integrated Ruth equation (in mass terms), and liquid moved to the filtrate must equal liquid removed from the slurry.

$$
t(V)=\frac{\mu}{\Delta P}\left(\frac{\alpha c}{2}\frac{V^2}{A^2}+R_m\frac{V}{A}\right)\Rightarrow \frac{dm_f}{dt}=\rho\Big/\frac{dt}{dV}\Big|_{V=m_f/\rho},\qquad \frac{dm_f}{dt}+\frac{dm_{up}}{dt}=0
$$

**Symbols.** t: filtration time [s]; V: filtrate volume [m^3]; m_f: filtrate mass [kg]; m_up: liquid mass remaining upstream [kg]; rho: liquid density [kg/m^3]; mu: liquid viscosity [Pa s]; Delta P: applied pressure drop [Pa]; alpha: specific cake resistance [m/kg]; c: dry cake mass per filtrate volume [kg/m^3]; R_m: filter medium resistance [1/m]; A: filter area [m^2]

**Assumptions.**
- Incompressible cake (constant alpha) and constant pressure drop
- Laminar Darcy flow through cake and medium in series
- Constant liquid density and viscosity
- Batch operation: no liquid fed or created, so total liquid mass is conserved

**Code under test.** PharmaPy.SolidLiquidSep.Filter.material_balance

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). McCabe, Smith & Harriott, Unit Operations of Chemical Engineering (constant-pressure filtration, Ruth equation)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("Constant-pressure cake filtration: the Filter.material_balance filtrate rate must "
             "equal the reciprocal of the derivative of the integrated Ruth equation (in mass "
             "terms), and liquid moved to the filtrate must equal liquid removed from the slurry.")
EQUATION = (r"t(V)=\frac{\mu}{\Delta P}\left(\frac{\alpha c}{2}\frac{V^2}{A^2}+R_m\frac{V}{A}\right)"
            r"\Rightarrow \frac{dm_f}{dt}=\rho\Big/\frac{dt}{dV}\Big|_{V=m_f/\rho},\qquad "
            r"\frac{dm_f}{dt}+\frac{dm_{up}}{dt}=0")
SYMBOLS = ("t: filtration time [s]; V: filtrate volume [m^3]; m_f: filtrate mass [kg]; "
           "m_up: liquid mass remaining upstream [kg]; rho: liquid density [kg/m^3]; "
           "mu: liquid viscosity [Pa s]; Delta P: applied pressure drop [Pa]; "
           "alpha: specific cake resistance [m/kg]; c: dry cake mass per filtrate volume [kg/m^3]; "
           "R_m: filter medium resistance [1/m]; A: filter area [m^2]")
ASSUMPTIONS = [
    "Incompressible cake (constant alpha) and constant pressure drop",
    "Laminar Darcy flow through cake and medium in series",
    "Constant liquid density and viscosity",
    "Batch operation: no liquid fed or created, so total liquid mass is conserved",
]
REFERENCE = "McCabe, Smith & Harriott, Unit Operations of Chemical Engineering (constant-pressure filtration, Ruth equation)"
TOLERANCE = 1e-9  # algebraic evaluation only; round-off ~1e-15


def residual() -> float:
    import numpy as np
    from PharmaPy.SolidLiquidSep import Filter

    diam = 0.05
    alpha, R_m = 2.0e10, 1.5e9
    filt = Filter(station_diam=diam, alpha=alpha, resist_medium=R_m)
    rho, mu, tens, rho_s = 950.0, 1.2e-3, 0.03, 1400.0
    c = 45.0
    dP = 2.0e5
    filt.physical_props = [rho, mu, tens, rho_s]
    filt.c_solids = c
    filt.params = (alpha, R_m)

    A = np.pi * diam**2 / 4.0
    m_total = 2.0
    res = 0.0
    for m_f in [0.0, 0.05, 0.4, 1.3]:
        d = filt.material_balance(0.0, [m_f, m_total - m_f], dP)
        d = [float(np.asarray(v)) for v in d]
        V = m_f / rho
        dt_dV = mu / dP * (alpha * c * V / A**2 + R_m / A)
        dm_exp = rho / dt_dV
        res = max(res, abs(d[0] - dm_exp) / abs(dm_exp))
        res = max(res, abs(d[0] + d[1]) / abs(dm_exp))
    return float(res)

```
</details>


### i74_c3: Under the model's local thermal-equilibrium condensed-phase energy balance, the sensible heat capacity per bed volume times the condensed temperature rate equals gas-to-condensed convective heat input minus the volatile-species latent heat load.

**Statement.** Condensed-phase (solid + liquid) energy balance in the dryer: heat capacity per unit bed volume times the temperature rate equals gas-to-solid convective heat minus the latent heat of each evaporating species (mass rate times that species' own mass-basis latent heat).

$$
\left[\rho_s(1-\varepsilon)c_{p,s}+\varepsilon S\rho_l c_{p,l}\right]\frac{dT_c}{dt}= h\,a_V\,(T_g-T_c)-\sum_{i\in\mathrm{vol}} w_i\,\Delta H^{vap}_i
$$

**Symbols.** rho_s: solid density [kg/m^3]; epsilon: porosity [-]; c_{p,s}: solid heat capacity [J/kg/K]; S: saturation [-]; rho_l: liquid density [kg/m^3]; c_{p,l}: liquid heat capacity [J/kg/K]; T_c: condensed-phase temperature [K]; T_g: gas temperature [K]; h: gas-solid heat transfer coefficient [W/m^2/K]; a_V: specific interfacial area [m^2/m^3]; w_i: mass drying rate of volatile i [kg/m^3/s]; Delta H^{vap}_i: mass-basis latent heat of i [J/kg]

**Assumptions.**
- Solid and liquid in local thermal equilibrium at T_c
- No wall heat loss for the condensed phase (the model sets heat_loss_cond = 0)
- Evaporation enthalpy evaluated at T_c; non-condensable carrier has zero drying rate
- Property callbacks are stubbed with constant values

**Code under test.** PharmaPy.Drying_Model.Drying.energy_balance

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Mujumdar, Handbook of Industrial Drying; Bird, Stewart & Lightfoot, Transport Phenomena (energy equation)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("Condensed-phase (solid + liquid) energy balance in the dryer: heat capacity per "
             "unit bed volume times the temperature rate equals gas-to-solid convective heat "
             "minus the latent heat of each evaporating species (mass rate times that species' "
             "own mass-basis latent heat).")
EQUATION = (r"\left[\rho_s(1-\varepsilon)c_{p,s}+\varepsilon S\rho_l c_{p,l}\right]\frac{dT_c}{dt}"
            r"= h\,a_V\,(T_g-T_c)-\sum_{i\in\mathrm{vol}} w_i\,\Delta H^{vap}_i")
SYMBOLS = ("rho_s: solid density [kg/m^3]; epsilon: porosity [-]; c_{p,s}: solid heat capacity [J/kg/K]; "
           "S: saturation [-]; rho_l: liquid density [kg/m^3]; c_{p,l}: liquid heat capacity [J/kg/K]; "
           "T_c: condensed-phase temperature [K]; T_g: gas temperature [K]; h: gas-solid heat transfer "
           "coefficient [W/m^2/K]; a_V: specific interfacial area [m^2/m^3]; w_i: mass drying rate of "
           "volatile i [kg/m^3/s]; Delta H^{vap}_i: mass-basis latent heat of i [J/kg]")
ASSUMPTIONS = [
    "Solid and liquid in local thermal equilibrium at T_c",
    "No wall heat loss for the condensed phase (the model sets heat_loss_cond = 0)",
    "Evaporation enthalpy evaluated at T_c; non-condensable carrier has zero drying rate",
    "Property callbacks are stubbed with constant values",
]
REFERENCE = "Mujumdar, Handbook of Industrial Drying; Bird, Stewart & Lightfoot, Transport Phenomena (energy equation)"
TOLERANCE = 1e-9  # algebraic evaluation only


def residual() -> float:
    import numpy as np
    from types import SimpleNamespace
    from PharmaPy.Drying_Model import Drying

    n = 2
    dryer = Drying(number_nodes=n, supercrit_names=["nitrogen"])
    dryer.idx_volatiles = [0, 2]
    dryer.idx_supercrit = np.array([1])
    dryer.num_volatiles = 2
    dryer.porosity = 0.4
    dryer.rho_sol = 1300.0
    dryer.cp_sol = 1100.0
    dryer.a_V = 500.0
    dryer.dz = np.ones(n) * 0.01
    rho_l = np.array([850.0, 870.0])
    dryer.rho_liq = rho_l
    h = dryer.h_T_j

    dH = np.array([2.26e6, 0.0, 0.85e6])  # [J/kg]
    cp_g, cp_l = 1500.0, 3000.0
    dryer.Vapor_1 = SimpleNamespace(
        mw=np.array([18.0, 28.0, 46.0]),
        getCp=lambda temp, mass_frac, basis='mass': np.full(np.size(temp), cp_g),
        getHeatVaporization=lambda temp, basis='mass': np.tile(dH, (np.size(temp), 1)),
    )
    dryer.Liquid_1 = SimpleNamespace(
        mw=np.array([18.0, 28.0, 46.0]),
        getCp=lambda temp, mass_frac, basis='mass': np.full(np.size(temp), cp_l),
    )

    satur = np.array([0.6, 0.3])
    y_gas = np.array([[0.05, 0.90, 0.05], [0.10, 0.85, 0.05]])
    x_liq = np.array([[0.55, 0.45], [0.30, 0.70]])
    u_gas = np.array([0.01, 0.01])
    rho_gas = np.array([1.2, 1.15])
    w = np.array([[0.036, 0.0, 0.184], [0.054, 0.0, 0.230]])  # [kg/m^3/s]
    inputs = {"temp": 330.0, "mass_frac": np.array([0.0, 1.0, 0.0])}

    res = 0.0
    for temp_gas, temp_sol in [(np.array([310.0, 305.0]), np.array([310.0, 305.0])),
                               (np.array([330.0, 320.0]), np.array([300.0, 302.0]))]:
        out = dryer.energy_balance(0.0, temp_gas.copy(), temp_sol.copy(), satur.copy(),
                                   y_gas.copy(), x_liq.copy(), u_gas, rho_gas,
                                   w.copy(), inputs)
        dTc = np.asarray(out[1], dtype=float)
        cap = dryer.rho_sol * (1 - dryer.porosity) * dryer.cp_sol + \
            dryer.porosity * satur * rho_l * cp_l
        latent = w[:, 0] * dH[0] + w[:, 2] * dH[2]
        dTc_exp = (h * dryer.a_V * (temp_gas - temp_sol) - latent) / cap
        res = max(res, np.max(np.abs(dTc - dTc_exp) / np.abs(dTc_exp)))
    return float(res)

```
</details>


## #80: Medium: [DynamicExtraction] Energy balance assigns inlet temperatures by feed/solvent names, not phase roles

Category: shape_indexing · touched: `PharmaPy/DynamicExtraction.py`


### i80_c1: For each independent species, the light- and heavy-phase accumulation rates implied by the constant-efficiency relation equal the net convective inflow.

**Statement.** For every stage of the constant-flow counter-current extractor, the species accumulation H_R dx_ij/dt + H_E dy_ij/dt (with dy/dt obtained by differentiating the stage equilibrium/Murphree relation at constant K) equals the net convective species inflow L x_{i,j-1} + E y_{i,j+1} - L x_ij - E y_ij.

$$
H_R\frac{dx_{ij}}{dt}+H_E\frac{dy_{ij}}{dt}=L\,x_{i,j-1}+E\,y_{i,j+1}-L\,x_{ij}-E\,y_{ij},\quad \frac{dy_{ij}}{dt}=\frac{K_i}{\eta}\left(\frac{dx_{ij}}{dt}-(1-\eta)\frac{dx_{i,j-1}}{dt}\right),\ \frac{dx_{i,0}}{dt}=0
$$

**Symbols.** H_R: light-phase stage holdup [mol]; H_E: heavy-phase stage holdup [mol]; x_ij: light-phase mole fraction of species i on stage j [-] (x_i0 = light inlet); y_ij: heavy-phase mole fraction [-] (y_{i,N+1} = heavy inlet); L, E: light/heavy molar flows, constant across stages [mol/s]; K_i: distribution coefficient y/x [-]; eta: Murphree stage efficiency on the light phase [-]; t: time [s]

**Assumptions.**
- constant molar holdups and constant interstage flows (equal to inlet flows)
- K_i independent of composition and temperature (constant k_fun)
- inlet compositions are constant in time
- stage equilibrium y_j = (K/eta)(x_j - (1-eta) x_{j-1}) (light-phase Murphree efficiency)
- only the first num_comp-1 species are checked (last one is replaced by normalisation)

**Code under test.** PharmaPy/DynamicExtraction.py: DynamicExtractor.get_augmented_arrays and DynamicExtractor.material_balances

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Seader, Henley & Roper, Separation Process Principles (staged-cascade species balances, Murphree efficiency)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("For every stage of the constant-flow counter-current extractor, the species accumulation "
             "H_R dx_ij/dt + H_E dy_ij/dt (with dy/dt obtained by differentiating the stage equilibrium/Murphree "
             "relation at constant K) equals the net convective species inflow L x_{i,j-1} + E y_{i,j+1} - L x_ij - E y_ij.")
EQUATION = r"H_R\frac{dx_{ij}}{dt}+H_E\frac{dy_{ij}}{dt}=L\,x_{i,j-1}+E\,y_{i,j+1}-L\,x_{ij}-E\,y_{ij},\quad \frac{dy_{ij}}{dt}=\frac{K_i}{\eta}\left(\frac{dx_{ij}}{dt}-(1-\eta)\frac{dx_{i,j-1}}{dt}\right),\ \frac{dx_{i,0}}{dt}=0"
SYMBOLS = ("H_R: light-phase stage holdup [mol]; H_E: heavy-phase stage holdup [mol]; x_ij: light-phase mole fraction of "
           "species i on stage j [-] (x_i0 = light inlet); y_ij: heavy-phase mole fraction [-] (y_{i,N+1} = heavy inlet); "
           "L, E: light/heavy molar flows, constant across stages [mol/s]; K_i: distribution coefficient y/x [-]; "
           "eta: Murphree stage efficiency on the light phase [-]; t: time [s]")
ASSUMPTIONS = ["constant molar holdups and constant interstage flows (equal to inlet flows)",
               "K_i independent of composition and temperature (constant k_fun)",
               "inlet compositions are constant in time",
               "stage equilibrium y_j = (K/eta)(x_j - (1-eta) x_{j-1}) (light-phase Murphree efficiency)",
               "only the first num_comp-1 species are checked (last one is replaced by normalisation)"]
REFERENCE = "Seader, Henley & Roper, Separation Process Principles (staged-cascade species balances, Murphree efficiency)"
TOLERANCE = 1e-8  # purely algebraic evaluation; round-off is ~1e-14 relative


def residual() -> float:
    import numpy as np
    from PharmaPy.DynamicExtraction import DynamicExtractor

    K = np.array([2.5, 0.4, 1.3])
    nc = len(K)

    def kfun(x_light, x_heavy, temp):
        return K.copy()

    worst = 0.0
    for nst, eff in ((1, 1.0), (3, 1.0), (3, 0.7), (4, 0.55)):
        ext = DynamicExtractor(nst, k_fun=kfun, eff=eff)
        ext.num_comp = nc
        ext.target_states = {'light_phase': 'feed', 'heavy_phase': 'solvent'}

        L, E = 2.0, 3.5
        HR, HE = 7.0, 4.0
        x_in = np.array([0.6, 0.3, 0.1])
        y_in = np.array([0.05, 0.15, 0.8])
        rng = np.random.RandomState(nst + int(eff * 100))
        x = rng.dirichlet(np.ones(nc), size=nst)
        y = rng.dirichlet(np.ones(nc), size=nst)
        temp = 300.0 * np.ones(nst)
        inputs = {'feed': {'Inlet': {'mole_frac': x_in, 'temp': 300.0, 'mole_flow': L}},
                  'solvent': {'Inlet': {'mole_frac': y_in, 'temp': 300.0, 'mole_flow': E}}}
        di_states = {'x_i': x, 'y_i': y, 'u_int': np.zeros(nst), 'temp': temp}
        augm = ext.get_augmented_arrays(di_states, inputs)

        out = ext.material_balances(0.0, x_i=x, y_i=y,
                                    holdup_light=HR * np.ones(nst),
                                    holdup_heavy=HE * np.ones(nst),
                                    u_int=np.zeros(nst), temp=temp,
                                    di_sdot=None, augm_arrays=augm)
        dx = np.asarray(out[0])[:, :nc - 1]

        m = K[:nc - 1] / eff
        x_prev = np.vstack((x_in, x))[:-1, :nc - 1]
        y_next = np.vstack((y, y_in))[1:, :nc - 1]
        for j in range(nst):
            dx_prev = dx[j - 1] if j > 0 else np.zeros(nc - 1)
            dy = m * (dx[j] - (1 - eff) * dx_prev)
            acc = HR * dx[j] + HE * dy
            net = L * x_prev[j] + E * y_next[j] - L * x[j, :nc - 1] - E * y[j, :nc - 1]
            scale = max(np.max(np.abs(L * x_prev[j])) + np.max(np.abs(E * y_next[j])), 1e-12)
            worst = max(worst, float(np.max(np.abs(acc - net)) / scale))
    return worst

```
</details>


### i80_c2: Stage internal-energy accumulation equals net enthalpy inflow, and the model's algebraic temperature relation sets stage internal energy to the holdup-weighted phase enthalpy sum.

**Statement.** Each stage's internal-energy rate equals the enthalpy carried in by the light stream from the stage before and the heavy stream from the stage after, minus the enthalpy leaving in both outlets. The stage internal energy equals the holdup-weighted sum of phase enthalpies at the stage temperature.

$$
\frac{dU_j}{dt}=L\,h(x_{j-1},T_{j-1})+E\,h(y_{j+1},T_{j+1})-L\,h(x_j,T_j)-E\,h(y_j,T_j),\qquad U_j=H_E\,h(y_j,T_j)+H_R\,h(x_j,T_j)
$$

**Symbols.** U_j: stage internal energy [J]; h(z,T): molar liquid enthalpy of composition z at temperature T [J/mol]; L, E: light/heavy molar flows [mol/s]; x_j, y_j: light/heavy compositions on stage j [-] (x_0, T_0 = light (feed) inlet; y_{N+1}, T_{N+1} = heavy (solvent) inlet); H_R, H_E: light/heavy holdups [mol]; T_j: stage temperature [K]

**Assumptions.**
- constant interstage molar flows equal to inlet flows
- the feed is the light phase and the solvent is the heavy phase
- both phases on a stage share the stage temperature
- no heat exchange with the surroundings, no work, U taken as H for liquids
- test enthalpy model h = sum_i z_i (h_f,i + cp_i (T - 298.15)) supplied by a stand-in phase object

**Code under test.** PharmaPy/DynamicExtraction.py: DynamicExtractor.get_augmented_arrays and DynamicExtractor.energy_balances

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Seader, Henley & Roper, Separation Process Principles (MESH equations, enthalpy balance)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("Each stage's internal-energy rate equals the enthalpy carried in by the light stream from the stage before "
             "and the heavy stream from the stage after, minus the enthalpy leaving in both outlets. The stage internal "
             "energy equals the holdup-weighted sum of phase enthalpies at the stage temperature.")
EQUATION = r"\frac{dU_j}{dt}=L\,h(x_{j-1},T_{j-1})+E\,h(y_{j+1},T_{j+1})-L\,h(x_j,T_j)-E\,h(y_j,T_j),\qquad U_j=H_E\,h(y_j,T_j)+H_R\,h(x_j,T_j)"
SYMBOLS = ("U_j: stage internal energy [J]; h(z,T): molar liquid enthalpy of composition z at temperature T [J/mol]; "
           "L, E: light/heavy molar flows [mol/s]; x_j, y_j: light/heavy compositions on stage j [-] "
           "(x_0, T_0 = light (feed) inlet; y_{N+1}, T_{N+1} = heavy (solvent) inlet); "
           "H_R, H_E: light/heavy holdups [mol]; T_j: stage temperature [K]")
ASSUMPTIONS = ["constant interstage molar flows equal to inlet flows",
               "the feed is the light phase and the solvent is the heavy phase",
               "both phases on a stage share the stage temperature",
               "no heat exchange with the surroundings, no work, U taken as H for liquids",
               "test enthalpy model h = sum_i z_i (h_f,i + cp_i (T - 298.15)) supplied by a stand-in phase object"]
REFERENCE = "Seader, Henley & Roper, Separation Process Principles (MESH equations, enthalpy balance)"
TOLERANCE = 1e-8  # algebraic only; round-off ~1e-14


def residual() -> float:
    import numpy as np
    from PharmaPy.DynamicExtraction import DynamicExtractor

    cp = np.array([120.0, 75.0, 200.0])
    hf = np.array([-5.0e3, 1.0e3, 2.0e3])

    def h(z, T):
        z = np.atleast_2d(z)
        T = np.atleast_1d(T)
        return z @ hf + (z @ cp) * (T - 298.15)

    class StubLiquid:
        def getEnthalpy(self, mole_frac=None, temp=None, basis='mole', **kw):
            return h(np.asarray(mole_frac), np.asarray(temp))

    worst = 0.0
    for nst in (1, 3):
        ext = DynamicExtractor(nst, k_fun=lambda a, b, c: np.ones(3), eff=1)
        ext.num_comp = 3
        ext.Liquid_1 = StubLiquid()
        ext.target_states = {'light_phase': 'feed', 'heavy_phase': 'solvent'}

        L, E, HR, HE = 1.7, 2.9, 6.0, 3.0
        x_in = np.array([0.5, 0.4, 0.1]); T_feed = 305.0
        y_in = np.array([0.1, 0.1, 0.8]); T_solv = 290.0
        rng = np.random.RandomState(11 + nst)
        x = rng.dirichlet(np.ones(3), size=nst)
        y = rng.dirichlet(np.ones(3), size=nst)
        T = 300.0 + 10.0 * np.arange(1, nst + 1)
        u_int = 1234.0 * np.ones(nst)
        inputs = {'feed': {'Inlet': {'mole_frac': x_in, 'temp': T_feed, 'mole_flow': L}},
                  'solvent': {'Inlet': {'mole_frac': y_in, 'temp': T_solv, 'mole_flow': E}}}
        di_states = {'x_i': x, 'y_i': y, 'u_int': u_int, 'temp': T}
        augm = ext.get_augmented_arrays(di_states, inputs)
        dU, temp_eq = ext.energy_balances(0.0, x_i=x, y_i=y,
                                          holdup_light=HR * np.ones(nst),
                                          holdup_heavy=HE * np.ones(nst),
                                          u_int=u_int, temp=T,
                                          di_sdot=None, augm_arrays=augm)
        dU = np.asarray(dU); temp_eq = np.asarray(temp_eq)

        xs = np.vstack((x_in, x)); Tx = np.hstack((T_feed, T))
        ys = np.vstack((y, y_in)); Ty = np.hstack((T, T_solv))
        for j in range(nst):
            hin_L = h(xs[j], Tx[j])[0]; hout_L = h(x[j], T[j])[0]
            hin_E = h(ys[j + 1], Ty[j + 1])[0]; hout_E = h(y[j], T[j])[0]
            exp_dU = L * hin_L + E * hin_E - L * hout_L - E * hout_E
            sc = abs(L * hin_L) + abs(E * hin_E) + abs(L * hout_L) + abs(E * hout_E)
            worst = max(worst, abs(dU[j] - exp_dU) / max(sc, 1e-12))
            exp_U = HE * hout_E + HR * hout_L
            worst = max(worst, abs((temp_eq[j] + u_int[j]) - exp_U) / max(abs(HE * hout_E) + abs(HR * hout_L), 1e-12))
    return float(worst)

```
</details>


### i80_c3: The light-phase Murphree efficiency relation is algebraically equivalent to the stated equilibrium residual being zero for each independent species.

**Statement.** If the light-phase composition on each stage satisfies the Murphree efficiency definition relative to the light stream entering that stage (the feed on stage 1), the stage equilibrium residuals for the independent species must be zero.

$$
x_{ij}-x_{i,j-1}=\eta\left(\frac{y_{ij}}{K_i}-x_{i,j-1}\right)\ \Longrightarrow\ \frac{K_i}{\eta}\left(x_{ij}-(1-\eta)x_{i,j-1}\right)-y_{ij}=0
$$

**Symbols.** x_ij: light-phase mole fraction of species i leaving stage j [-] (x_i0 = light-phase inlet); y_ij: heavy-phase mole fraction leaving stage j [-]; K_i: distribution coefficient y/x [-]; eta: light-phase Murphree stage efficiency [-]

**Assumptions.**
- Murphree efficiency defined on the light phase against the light stream entering the stage
- K_i constant (composition- and temperature-independent k_fun)
- only the first num_comp-1 species are checked (last one is replaced by y normalisation)

**Code under test.** PharmaPy/DynamicExtraction.py: DynamicExtractor.material_balances

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Seader, Henley & Roper, Separation Process Principles (Murphree stage efficiency)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("If the light-phase composition on each stage satisfies the Murphree efficiency definition relative to the "
             "light stream entering that stage (the feed on stage 1), the stage equilibrium residuals for the independent "
             "species must be zero.")
EQUATION = r"x_{ij}-x_{i,j-1}=\eta\left(\frac{y_{ij}}{K_i}-x_{i,j-1}\right)\ \Longrightarrow\ \frac{K_i}{\eta}\left(x_{ij}-(1-\eta)x_{i,j-1}\right)-y_{ij}=0"
SYMBOLS = ("x_ij: light-phase mole fraction of species i leaving stage j [-] (x_i0 = light-phase inlet); "
           "y_ij: heavy-phase mole fraction leaving stage j [-]; K_i: distribution coefficient y/x [-]; "
           "eta: light-phase Murphree stage efficiency [-]")
ASSUMPTIONS = ["Murphree efficiency defined on the light phase against the light stream entering the stage",
               "K_i constant (composition- and temperature-independent k_fun)",
               "only the first num_comp-1 species are checked (last one is replaced by y normalisation)"]
REFERENCE = "Seader, Henley & Roper, Separation Process Principles (Murphree stage efficiency)"
TOLERANCE = 1e-9  # algebraic identity; round-off ~1e-15


def residual() -> float:
    import numpy as np
    from PharmaPy.DynamicExtraction import DynamicExtractor

    K = np.array([3.0, 0.5, 1.2])
    nc = 3
    worst = 0.0
    for nst, eff in ((1, 1.0), (3, 1.0), (3, 0.6), (5, 0.85)):
        ext = DynamicExtractor(nst, k_fun=lambda a, b, c: K.copy(), eff=eff)
        ext.num_comp = nc
        ext.target_states = {'light_phase': 'feed', 'heavy_phase': 'solvent'}

        x_in = np.array([0.55, 0.35, 0.10])
        y_in = np.array([0.02, 0.08, 0.90])
        rng = np.random.RandomState(7 * nst + int(10 * eff))
        y = rng.dirichlet(np.ones(nc), size=nst)
        # Build x from the Murphree definition, stage by stage
        x = np.zeros((nst, nc))
        prev = x_in.copy()
        for j in range(nst):
            x[j] = prev + eff * (y[j] / K - prev)
            prev = x[j]
        temp = 300.0 * np.ones(nst)
        inputs = {'feed': {'Inlet': {'mole_frac': x_in, 'temp': 300.0, 'mole_flow': 1.0}},
                  'solvent': {'Inlet': {'mole_frac': y_in, 'temp': 300.0, 'mole_flow': 1.5}}}
        di_states = {'x_i': x, 'y_i': y, 'u_int': np.zeros(nst), 'temp': temp}
        augm = ext.get_augmented_arrays(di_states, inputs)
        out = ext.material_balances(0.0, x_i=x, y_i=y,
                                    holdup_light=5.0 * np.ones(nst),
                                    holdup_heavy=4.0 * np.ones(nst),
                                    u_int=np.zeros(nst), temp=temp,
                                    di_sdot=None, augm_arrays=augm)
        eq = np.asarray(out[1])[:, :nc - 1]
        scale = max(np.max(np.abs(y[:, :nc - 1])), 1e-12)
        worst = max(worst, float(np.max(np.abs(eq)) / scale))
    return worst

```
</details>


## #81: High: [Drying] Gas balance and Darcy velocity produce order-of-magnitude drying transient errors

Category: conservation · touched: `PharmaPy/Drying_Model.py`


### i81_c1: For each node, liquid mass loss equals the summed volatile drying rate; each volatile species balance closes, and normalized liquid mass fractions have derivatives summing to zero.

**Statement.** With the liquid density held constant over the step, the liquid-phase species balance in each cake node must close: the rate of change of the liquid mass of each volatile, eps*rho_l*S*x_i, equals minus its mass drying rate, and the liquid mass fractions stay normalised.

$$
\varepsilon\,\rho_l\left(S\,\frac{dx_i}{dt} + x_i\,\frac{dS}{dt}\right) = -\dot m_i,\qquad \varepsilon\,\rho_l\,\frac{dS}{dt} = -\sum_i \dot m_i,\qquad \sum_i \frac{dx_i}{dt}=0
$$

**Symbols.** eps: cake porosity [-]; rho_l: liquid density [kg/m^3]; S: liquid saturation [-]; x_i: liquid mass fraction of volatile i [-]; dot m_i: mass drying rate of volatile i per cake volume [kg/m^3/s]; t: time [s]

**Assumptions.**
- Liquid density and porosity are constant within a single right-hand-side evaluation
- Liquid leaves the cake only by evaporation (no drainage, no reaction)
- Only volatile species are present in the liquid and their mass fractions sum to 1
- Dry rates passed to material_balance are on a mass basis [kg/m^3/s]

**Code under test.** Drying.material_balance

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Bird, Stewart & Lightfoot, Transport Phenomena (species continuity equation)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("With the liquid density held constant over the step, the liquid-phase species balance in each cake node must close: "
             "the rate of change of the liquid mass of each volatile, eps*rho_l*S*x_i, equals minus its mass drying rate, "
             "and the liquid mass fractions stay normalised.")
EQUATION = r"\varepsilon\,\rho_l\left(S\,\frac{dx_i}{dt} + x_i\,\frac{dS}{dt}\right) = -\dot m_i,\qquad \varepsilon\,\rho_l\,\frac{dS}{dt} = -\sum_i \dot m_i,\qquad \sum_i \frac{dx_i}{dt}=0"
SYMBOLS = ("eps: cake porosity [-]; rho_l: liquid density [kg/m^3]; S: liquid saturation [-]; "
           "x_i: liquid mass fraction of volatile i [-]; dot m_i: mass drying rate of volatile i per cake volume [kg/m^3/s]; t: time [s]")
ASSUMPTIONS = [
    "Liquid density and porosity are constant within a single right-hand-side evaluation",
    "Liquid leaves the cake only by evaporation (no drainage, no reaction)",
    "Only volatile species are present in the liquid and their mass fractions sum to 1",
    "Dry rates passed to material_balance are on a mass basis [kg/m^3/s]",
]
REFERENCE = "Bird, Stewart & Lightfoot, Transport Phenomena (species continuity equation)"
TOLERANCE = 1e-8  # purely algebraic single RHS evaluation; only floating-point round-off expected


def residual() -> float:
    import numpy as np
    from PharmaPy.Drying_Model import Drying

    n = 3
    dryer = Drying(number_nodes=n, supercrit_names=["nitrogen"])
    dryer.idx_volatiles = [0, 2]
    dryer.porosity = 0.45
    rho_l = np.array([820.0, 900.0, 990.0])
    dryer.rho_liq = rho_l.copy()
    dryer.dz = np.ones(n) * 0.01

    satur = np.array([0.35, 0.6, 0.85])
    temp = np.array([300.0, 305.0, 310.0])
    y_gas = np.array([[0.02, 0.96, 0.02],
                      [0.03, 0.94, 0.03],
                      [0.01, 0.98, 0.01]])
    x_liq = np.array([[0.25, 0.75],
                      [0.40, 0.60],
                      [0.70, 0.30]])
    dry = np.array([[0.036, 0.0, 0.184],
                    [0.054, 0.0, 0.230],
                    [0.010, 0.0, 0.020]])  # kg/m^3/s
    inputs = {"mass_frac": np.array([0.02, 0.96, 0.02])}

    dS, _, dx = dryer.material_balance(0.0, satur.copy(), temp, temp - 1,
                                       y_gas.copy(), x_liq.copy(), np.zeros(n),
                                       np.ones(n), dry.copy(), inputs)
    dS = np.asarray(dS); dx = np.asarray(dx)
    eps_ = 0.45
    dry_v = dry[:, [0, 2]]
    res = []
    # total liquid
    tot = eps_ * rho_l * dS + dry_v.sum(axis=1)
    res.append(np.max(np.abs(tot) / dry_v.sum(axis=1)))
    # species
    for i in range(2):
        r = eps_ * rho_l * (satur * dx[:, i] + x_liq[:, i] * dS) + dry_v[:, i]
        res.append(np.max(np.abs(r) / np.abs(dry_v).sum(axis=1)))
    # normalisation
    scale = np.abs(dx).max() + 1e-30
    res.append(np.max(np.abs(dx.sum(axis=1))) / scale)
    return float(max(res))

```
</details>


### i81_c2: For each volatile, the molar drying rate is the gas-film coefficient times interfacial area times the nonnegative difference between equilibrium and bulk-gas mole fractions. Nonvolatile species have zero drying rate.

**Statement.** The molar drying rate of each volatile must equal the film mass-transfer flux k_y*a_V times the mole-fraction driving force (Raoult equilibrium with liquid MOLE fractions minus the gas MOLE fraction), floored at zero. Non-condensable species must have zero drying rate.

$$
N_i = k_y\,a_V\,\max\!\left(0,\ \frac{\gamma_i\,\tilde x_i\,p_i^{sat}(T_s)}{P} - \tilde y_i\right),\quad \tilde x_i=\frac{x_i/M_i}{\sum_j x_j/M_j},\quad \tilde y_i=\frac{y_i/M_i}{\sum_j y_j/M_j},\quad N_{inert}=0
$$

**Symbols.** N_i: molar drying rate [mol/m^3/s]; k_y: gas-film coefficient [mol/m^2/s]; a_V: specific interfacial area [m^2/m^3]; gamma_i: activity coefficient [-] (=1 here); x_i, y_i: liquid/gas mass fractions [-]; tilde x_i, tilde y_i: mole fractions [-]; M_i: molar mass [g/mol]; p_i^sat: vapour pressure [Pa]; P: gas pressure [Pa]; T_s: condensed-phase temperature [K]

**Assumptions.**
- Ideal liquid (gamma=1) and modified Raoult's law at the interface
- Linear driving force in gas mole fraction with a constant k_y
- No condensation (negative rates clipped to zero)
- Nitrogen is non-condensable

**Code under test.** Drying.get_drying_rate and Drying.get_y_equilib

**Kind** dimensional; **tolerance** 1e-09 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Seader, Henley & Roper, Separation Process Principles (Raoult's law; mass-transfer coefficients)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 0
KIND = "dimensional"
STATEMENT = ("The molar drying rate of each volatile must equal the film mass-transfer flux k_y*a_V times the mole-fraction driving force "
             "(Raoult equilibrium with liquid MOLE fractions minus the gas MOLE fraction), floored at zero. Non-condensable species must have zero drying rate.")
EQUATION = r"N_i = k_y\,a_V\,\max\!\left(0,\ \frac{\gamma_i\,\tilde x_i\,p_i^{sat}(T_s)}{P} - \tilde y_i\right),\quad \tilde x_i=\frac{x_i/M_i}{\sum_j x_j/M_j},\quad \tilde y_i=\frac{y_i/M_i}{\sum_j y_j/M_j},\quad N_{inert}=0"
SYMBOLS = ("N_i: molar drying rate [mol/m^3/s]; k_y: gas-film coefficient [mol/m^2/s]; a_V: specific interfacial area [m^2/m^3]; "
           "gamma_i: activity coefficient [-] (=1 here); x_i, y_i: liquid/gas mass fractions [-]; tilde x_i, tilde y_i: mole fractions [-]; "
           "M_i: molar mass [g/mol]; p_i^sat: vapour pressure [Pa]; P: gas pressure [Pa]; T_s: condensed-phase temperature [K]")
ASSUMPTIONS = [
    "Ideal liquid (gamma=1) and modified Raoult's law at the interface",
    "Linear driving force in gas mole fraction with a constant k_y",
    "No condensation (negative rates clipped to zero)",
    "Nitrogen is non-condensable",
]
REFERENCE = "Seader, Henley & Roper, Separation Process Principles (Raoult's law; mass-transfer coefficients)"
TOLERANCE = 1e-9  # algebraic only


def residual() -> float:
    import numpy as np
    from types import SimpleNamespace
    from PharmaPy.Drying_Model import Drying

    mw = np.array([18.015, 28.014, 46.07])
    psat_tab = np.array([[3200.0, 1e9, 7900.0],
                         [4200.0, 1e9, 10500.0],
                         [5600.0, 1e9, 13800.0]])

    def frac_to_frac(mass_frac):
        m = np.atleast_2d(mass_frac) / mw
        return m / m.sum(axis=1, keepdims=True)

    dryer = Drying(number_nodes=3, supercrit_names=["nitrogen"])
    dryer.idx_volatiles = [0, 2]
    dryer.idx_supercrit = np.array([1])
    dryer.a_V = 1500.0
    dryer.k_y = 1e-3
    dryer.Liquid_1 = SimpleNamespace(
        mw=mw,
        AntoineEquation=lambda temp: psat_tab.copy(),
        getActivityCoeff=lambda mole_frac: np.ones_like(mole_frac))
    dryer.Vapor_1 = SimpleNamespace(frac_to_frac=frac_to_frac)

    x_liq = np.array([[0.30, 0.70], [0.60, 0.40], [0.95, 0.05]])
    y_gas = np.array([[0.005, 0.990, 0.005],
                      [0.010, 0.980, 0.010],
                      [0.001, 0.900, 0.099]])  # last node ethanol oversaturated in gas
    temp = np.array([298.0, 305.0, 312.0])
    P = np.array([105000.0, 103000.0, 101325.0])

    rates = np.asarray(dryer.get_drying_rate(x_liq.copy(), temp, y_gas.copy(), P))

    # independent expectation
    mwv = mw[[0, 2]]
    xm = (x_liq / mwv) / (x_liq / mwv).sum(axis=1, keepdims=True)
    ym = (y_gas / mw) / (y_gas / mw).sum(axis=1, keepdims=True)
    expected = np.zeros((3, 3))
    for k, i in enumerate([0, 2]):
        drive = xm[:, k] * psat_tab[:, i] / P - ym[:, i]
        expected[:, i] = dryer.k_y * dryer.a_V * np.maximum(drive, 0.0)

    scale = np.max(np.abs(expected))
    return float(np.max(np.abs(rates - expected)) / scale)

```
</details>


### i81_c3: The saturation derivative should balance the total volatile mass evaporation rate: porosity times liquid density times saturation change equals negative mass loss per cake volume.

**Statement.** When unit_model is given molar drying rates N_i, the saturation derivative it returns must close the total liquid-mass balance using the mass rates N_i*M_i: the liquid mass lost per cake volume equals the evaporated mass.

$$
\varepsilon\,\rho_l\,\frac{dS}{dt} = -\sum_{i\in vol} N_i\,\frac{M_i}{1000}
$$

**Symbols.** eps: porosity [-]; rho_l: liquid density [kg/m^3]; S: saturation [-]; N_i: molar drying rate [mol/m^3/s]; M_i: molar mass [g/mol] (divided by 1000 to give kg/mol); t: time [s]

**Assumptions.**
- Liquid density is constant (all volatile pure-component densities are equal here, so rho_l does not depend on composition)
- Limiting factor eta = 1 (default eta_fun, mass_eta=False)
- Evaporation is the only liquid sink

**Code under test.** Drying.unit_model, including its mass-rate conversion and call to Drying.material_balance

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Mujumdar, Handbook of Industrial Drying (mass balance on the drying solid)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("When unit_model is given molar drying rates N_i, the saturation derivative it returns must close the total liquid-mass balance "
             "using the mass rates N_i*M_i: the liquid mass lost per cake volume equals the evaporated mass.")
EQUATION = r"\varepsilon\,\rho_l\,\frac{dS}{dt} = -\sum_{i\in vol} N_i\,\frac{M_i}{1000}"
SYMBOLS = ("eps: porosity [-]; rho_l: liquid density [kg/m^3]; S: saturation [-]; N_i: molar drying rate [mol/m^3/s]; "
           "M_i: molar mass [g/mol] (divided by 1000 to give kg/mol); t: time [s]")
ASSUMPTIONS = [
    "Liquid density is constant (all volatile pure-component densities are equal here, so rho_l does not depend on composition)",
    "Limiting factor eta = 1 (default eta_fun, mass_eta=False)",
    "Evaporation is the only liquid sink",
]
REFERENCE = "Mujumdar, Handbook of Industrial Drying (mass balance on the drying solid)"
TOLERANCE = 1e-8  # single algebraic RHS evaluation


def residual() -> float:
    import numpy as np
    from types import SimpleNamespace
    from PharmaPy.Drying_Model import Drying

    n = 3
    mw = np.array([18.0, 28.0, 46.0])
    rho_l = 800.0
    eps_ = 0.4
    dryer = Drying(number_nodes=n, supercrit_names=["nitrogen"])
    dryer.num_volatiles = 2
    dryer.idx_volatiles = [0, 2]
    dryer.idx_supercrit = np.array([1])
    dryer.porosity = eps_
    dryer.rho_sol = 1500.0
    dryer.s_inf = 0.1
    dryer.dPg_dz = 2.0
    dryer.dz = np.ones(n) * 0.01
    dryer.pres_gas = np.array([101325.0, 101200.0, 101100.0])
    dryer.CakePhase = SimpleNamespace(alpha=1.2e9)
    dryer.Liquid_1 = SimpleNamespace(num_species=3, mw=mw,
                                     rho_liq=np.array([rho_l, 850.0, rho_l]))
    dryer.Vapor_1 = SimpleNamespace(mw=mw,
                                    getViscosity=lambda temp, mass_frac: np.ones(n) * 1.8e-5)
    dryer.get_inputs = lambda time: {"Inlet": {"mass_frac": np.array([0.05, 0.90, 0.05]),
                                               "temp": 300.0}}
    N = np.array([[2.0, 0.0, 4.0],
                  [3.0, 0.0, 5.0],
                  [0.5, 0.0, 1.5]])  # mol/m^3/s
    dryer.get_drying_rate = lambda x_liq, temp_sol, y_gas, pres_gas: N.copy()
    dryer.energy_balance = lambda *a, **k: [np.zeros(n), np.zeros(n)]

    states = np.array([
        [0.6, 0.10, 0.80, 0.10, 0.0, 1.0, 300.0, 299.0],
        [0.7, 0.20, 0.70, 0.10, 0.0, 1.0, 301.0, 300.0],
        [0.5, 0.05, 0.90, 0.05, 0.0, 1.0, 302.0, 301.0],
    ])
    d = np.asarray(dryer.unit_model(0.0, states.ravel().copy())).reshape(n, -1)
    dS = d[:, 0]
    mass_rate = (N[:, [0, 2]] * mw[[0, 2]] / 1000.0).sum(axis=1)  # kg/m^3/s
    r = np.abs(eps_ * rho_l * dS + mass_rate) / mass_rate
    return float(np.max(r))

```
</details>


## #87: High: [Reactors] Semibatch energy balance subtracts fictitious outflow enthalpy

Category: energy_balance · touched: `PharmaPy/Reactors.py`


### i87_c1: For a constant-volume, adiabatic batch reaction A + B → C with equimolar A and B, sensible enthalpy plus reaction formation enthalpy is conserved, reactive mass is conserved, and the concentration follows the integrated second-order rate law.

**Statement.** In a closed, (practically) adiabatic, constant-volume liquid batch reactor running A + B -> C, total enthalpy (sensible + formation) and total mass are conserved, and C_A follows the analytic second-order law for an equimolar feed with a temperature-independent rate constant.

$$
\sum_j C_j(t)\int_{T_r}^{T(t)} c_{p,j}\,dT' - \sum_j C_j(0)\int_{T_r}^{T_0} c_{p,j}\,dT' + \left(C_{A,0}-C_A(t)\right)\Delta H_{rxn}(T_r) = 0,\quad \sum_j M_j C_j(t)=\sum_j M_j C_j(0),\quad C_A(t)=\frac{C_{A,0}}{1+k C_{A,0} t}
$$

**Symbols.** C_j: molar concentration of species j (A, B, C and inert solvent) [mol/L]; T: reactor temperature [K]; T_0: initial temperature [K]; T_r = 298.15 K reference temperature of the heat of reaction; c_{p,j}: liquid molar heat capacity polynomial sum_i a_ij T^i [J/(mol K)]; Delta H_rxn(T_r): heat of reaction at T_r [J/mol of A]; M_j: molar mass [g/mol]; k: second-order rate constant [L/(mol s)]; t: time [s]

**Assumptions.**
- Constant liquid volume (batch, no inflow or outflow), so per-litre balances equal extensive balances
- Ideal liquid mixture: enthalpy is the mole-weighted sum of pure-liquid enthalpies, no heat of mixing
- Heat of reaction varies with temperature by Kirchhoff's law, using the same liquid c_p polynomials
- Heat exchange with the jacket is negligible: reactor-side h_conv = 1e-10 W/m2/K, so the jacket heat is ~1e-8 J against ~1e4 J of reaction heat
- Activation energy 0 and temp_ref=None, so k does not depend on temperature
- Elementary kinetics r = k C_A C_B with C_A0 = C_B0 (equimolar feed)
- Stoichiometry A + B -> C is mass-balanced (M_A + M_B = M_C in the test data file)

**Code under test.** PharmaPy.Reactors.BatchReactor.material_balances, energy_balances, and solve_unit

**Kind** balance_closure; **tolerance** 1e-05 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Fogler, Elements of Chemical Reaction Engineering (energy balance for batch reactors; second-order batch kinetics)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 0  # no issue report available
KIND = "balance_closure"
STATEMENT = ("In a closed, (practically) adiabatic, constant-volume liquid batch reactor running A + B -> C, "
             "total enthalpy (sensible + formation) and total mass are conserved, and C_A follows the "
             "analytic second-order law for an equimolar feed with a temperature-independent rate constant.")
EQUATION = (r"\sum_j C_j(t)\int_{T_r}^{T(t)} c_{p,j}\,dT' - \sum_j C_j(0)\int_{T_r}^{T_0} c_{p,j}\,dT' "
            r"+ \left(C_{A,0}-C_A(t)\right)\Delta H_{rxn}(T_r) = 0,\quad "
            r"\sum_j M_j C_j(t)=\sum_j M_j C_j(0),\quad C_A(t)=\frac{C_{A,0}}{1+k C_{A,0} t}")
SYMBOLS = ("C_j: molar concentration of species j (A, B, C and inert solvent) [mol/L]; "
           "T: reactor temperature [K]; T_0: initial temperature [K]; T_r = 298.15 K reference temperature of "
           "the heat of reaction; c_{p,j}: liquid molar heat capacity polynomial sum_i a_ij T^i [J/(mol K)]; "
           "Delta H_rxn(T_r): heat of reaction at T_r [J/mol of A]; M_j: molar mass [g/mol]; "
           "k: second-order rate constant [L/(mol s)]; t: time [s]")
ASSUMPTIONS = [
    "Constant liquid volume (batch, no inflow or outflow), so per-litre balances equal extensive balances",
    "Ideal liquid mixture: enthalpy is the mole-weighted sum of pure-liquid enthalpies, no heat of mixing",
    "Heat of reaction varies with temperature by Kirchhoff's law, using the same liquid c_p polynomials",
    "Heat exchange with the jacket is negligible: reactor-side h_conv = 1e-10 W/m2/K, so the jacket heat is ~1e-8 J against ~1e4 J of reaction heat",
    "Activation energy 0 and temp_ref=None, so k does not depend on temperature",
    "Elementary kinetics r = k C_A C_B with C_A0 = C_B0 (equimolar feed)",
    "Stoichiometry A + B -> C is mass-balanced (M_A + M_B = M_C in the test data file)",
]
REFERENCE = "Fogler, Elements of Chemical Reaction Engineering (energy balance for batch reactors; second-order batch kinetics)"
# CVode runs with rtol=1e-10, atol=1e-12, so integration error is ~1e-8 relative.
# Neglected jacket heat is ~1e-12 relative. 1e-5 leaves room for accumulated solver error
# while catching any O(1e-3) or larger modelling/unit error.
TOLERANCE = 1e-5


def residual() -> float:
    import json
    import warnings
    import numpy as np

    path = "tests/integration/data/pfr_test_pure_comp.json"
    with open(path) as f:
        db = json.load(f)
    names = list(db.keys())  # A, B, C, solv
    mw = np.array([db[n]["mw"] for n in names], dtype=float)
    cp_coef = np.array([db[n]["cp_liq"] for n in names], dtype=float)  # (4, 5)

    def sens_int(T, Tr=298.15):
        # integral of cp_j from Tr to T for each species, J/mol
        p = np.arange(cp_coef.shape[1]) + 1
        return (cp_coef / p) @ (T ** p - Tr ** p)

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        from PharmaPy.Reactors import BatchReactor
        from PharmaPy.Phases import LiquidPhase
        from PharmaPy.Kinetics import RxnKinetics
        from PharmaPy.Utilities import CoolingWater

        T0 = 305.0
        c0 = 0.5
        k = 0.01      # L/mol/s
        dh = -5.0e4   # J/mol
        phase = LiquidPhase(path, temp=T0, vol=1e-3,
                            mole_conc=[c0, c0, 0.0, 0.0], name_solv="solv")
        c_init_all = np.array(phase.mole_conc, dtype=float).copy()

        kin = RxnKinetics(path, k_params=k, ea_params=0.0,
                          stoich_matrix=[-1, -1, 1],
                          partic_species=["A", "B", "C"],
                          delta_hrxn=dh, tref_hrxn=298.15)
        util = CoolingWater(mass_flow=0.1, temp_in=T0)

        reactor = BatchReactor(isothermal=False, h_conv=1e-10)
        reactor.Phases = phase
        reactor.Kinetics = kin
        reactor.Utility = util

        tgrid = np.linspace(0.0, 400.0, 41)
        time, states = reactor.solve_unit(time_grid=tgrid, verbose=False,
                                          sundials_opts={"rtol": 1e-10,
                                                         "atol": 1e-12})
    time = np.asarray(time)
    states = np.asarray(states)
    conc_p = states[:, :3]          # A, B, C
    temp = states[:, 3]
    c_solv = c_init_all[3]

    h0 = np.dot(c_init_all, sens_int(T0))
    xi_end = c0 - conc_p[-1, 0]
    scale_h = max(abs(xi_end * dh), 1e-12)
    m0 = np.dot(mw[:3], c_init_all[:3])

    res = 0.0
    for i in range(len(time)):
        c_all = np.array([conc_p[i, 0], conc_p[i, 1], conc_p[i, 2], c_solv])
        xi = c0 - conc_p[i, 0]
        h = np.dot(c_all, sens_int(temp[i])) + xi * dh
        res = max(res, abs(h - h0) / scale_h)
        res = max(res, abs(np.dot(mw[:3], conc_p[i]) - m0) / m0)
        ca_exact = c0 / (1.0 + (k) * c0 * time[i])
        res = max(res, abs(conc_p[i, 0] - ca_exact) / c0)
    return float(res)

```
</details>


### i87_c2: A steady, perfectly mixed CSTR with constant volume and density obeys Q(C_in,j − C_j) + ν_j rV = 0; for first-order A consumption, C_A = C_A,in/(1 + kτ).

**Statement.** At steady state, an isothermal constant-density CSTR running a first-order reaction A -> C satisfies the species mole balance Q(C_in,j - C_j) + nu_j k C_A V = 0, giving C_A = C_A,in/(1+k tau).

$$
C_A^{ss}=\frac{C_{A,in}}{1+k\tau},\quad C_j^{ss}=C_{j,in}+\nu_j\left(C_{A,in}-C_A^{ss}\right),\quad \tau=V/Q
$$

**Symbols.** C_j: outlet (= reactor) molar concentration of species j [mol/L]; C_{j,in}: inlet concentration [mol/L]; nu_j: stoichiometric coefficient (A: -1, C: +1, others 0); k: first-order rate constant [1/s]; V: liquid volume [m^3]; Q: volumetric flow rate [m^3/s]; tau: residence time [s]

**Assumptions.**
- Perfect mixing, constant density, outlet flow equal to inlet flow, constant volume
- Isothermal operation; Ea = 0, so k does not depend on temperature
- Elementary first-order kinetics r = k C_A for A -> C
- Steady state reached: the simulation runs 40 tau and the slowest mode decays as exp(-(1/tau + k) t) = exp(-80)

**Code under test.** PharmaPy.Reactors.CSTR.material_balances and solve_unit

**Kind** balance_closure; **tolerance** 1e-05 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Levenspiel, Chemical Reaction Engineering (steady-state mixed-flow reactor, first-order reaction)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 0  # no issue report available
KIND = "balance_closure"
STATEMENT = ("At steady state, an isothermal constant-density CSTR running a first-order reaction A -> C "
             "satisfies the species mole balance Q(C_in,j - C_j) + nu_j k C_A V = 0, giving C_A = C_A,in/(1+k tau).")
EQUATION = (r"C_A^{ss}=\frac{C_{A,in}}{1+k\tau},\quad C_j^{ss}=C_{j,in}+\nu_j\left(C_{A,in}-C_A^{ss}\right),"
            r"\quad \tau=V/Q")
SYMBOLS = ("C_j: outlet (= reactor) molar concentration of species j [mol/L]; C_{j,in}: inlet concentration [mol/L]; "
           "nu_j: stoichiometric coefficient (A: -1, C: +1, others 0); k: first-order rate constant [1/s]; "
           "V: liquid volume [m^3]; Q: volumetric flow rate [m^3/s]; tau: residence time [s]")
ASSUMPTIONS = [
    "Perfect mixing, constant density, outlet flow equal to inlet flow, constant volume",
    "Isothermal operation; Ea = 0, so k does not depend on temperature",
    "Elementary first-order kinetics r = k C_A for A -> C",
    "Steady state reached: the simulation runs 40 tau and the slowest mode decays as exp(-(1/tau + k) t) = exp(-80)",
]
REFERENCE = "Levenspiel, Chemical Reaction Engineering (steady-state mixed-flow reactor, first-order reaction)"
# CVode rtol=1e-10/atol=1e-12; residual transient ~exp(-80). Remaining error ~1e-8 relative,
# so 1e-5 separates solver noise from any real balance error.
TOLERANCE = 1e-5


def residual() -> float:
    import warnings
    import numpy as np

    path = "tests/integration/data/pfr_test_pure_comp.json"

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        from PharmaPy.Reactors import CSTR
        from PharmaPy.Phases import LiquidPhase
        from PharmaPy.Streams import LiquidStream
        from PharmaPy.Kinetics import RxnKinetics
        from PharmaPy.Utilities import CoolingWater

        vol = 1e-3
        q = 1e-5
        tau = vol / q          # 100 s
        k = 0.01               # 1/s -> k tau = 1
        c_in = 0.4

        inlet = LiquidStream(path, temp=298.15, vol_flow=q,
                             mole_conc=[c_in, 0.0, 0.0, 0.0], name_solv="solv")
        c_in_all = np.array(inlet.mole_conc, dtype=float).copy()

        phase = LiquidPhase(path, temp=298.15, vol=vol,
                            mole_conc=[0.0, 0.0, 0.0, 0.0], name_solv="solv")

        kin = RxnKinetics(path, k_params=k, ea_params=0.0,
                          stoich_matrix=[-1, 1], partic_species=["A", "C"],
                          delta_hrxn=0.0)
        util = CoolingWater(mass_flow=0.1, temp_in=298.15)

        reactor = CSTR(isothermal=True)
        reactor.Inlet = inlet
        reactor.Phases = phase
        reactor.Kinetics = kin
        reactor.Utility = util

        time, states = reactor.solve_unit(runtime=40 * tau, verbose=False,
                                          sundials_opts={"rtol": 1e-10,
                                                         "atol": 1e-12})
    c_out = np.asarray(states)[-1, :4]   # A, B, C, solv

    ca_exact = c_in / (1.0 + k * tau)
    xi = c_in - ca_exact
    nu = np.array([-1.0, 0.0, 1.0, 0.0])
    expected = c_in_all + nu * xi

    res = abs(c_out[0] - ca_exact) / c_in
    res = max(res, abs(c_out[2] - expected[2]) / c_in)
    res = max(res, abs(c_out[1] - expected[1]) / c_in)
    res = max(res, abs(c_out[3] - expected[3]) / max(abs(expected[3]), 1e-12))
    return float(res)

```
</details>


### i87_c3: At steady state in an adiabatic plug-flow reactor with constant volumetric flow, A + C is invariant for a 1:1 A → C conversion, and sensible plus formation enthalpy is conserved along the flow.

**Statement.** In an adiabatic plug-flow reactor at steady state with constant volumetric flow, the stoichiometric invariant C_A + C_C and the total enthalpy flux (sensible + formation) are constant along the reactor and equal their inlet values.

$$
C_A(V)+C_C(V)=C_{A,in},\quad \sum_j C_j(V)\int_{T_r}^{T(V)} c_{p,j}\,dT' - \sum_j C_{j,in}\int_{T_r}^{T_{in}} c_{p,j}\,dT' + \left(C_{A,in}-C_A(V)\right)\Delta H_{rxn}(T_r) = 0
$$

**Symbols.** C_j(V): concentration of species j (A, B, C, solvent) at volume coordinate V [mol/L]; C_{j,in}: inlet concentration [mol/L]; T(V): temperature at V [K]; T_in: inlet temperature [K]; T_r = 298.15 K reference temperature; c_{p,j}: liquid molar heat capacity polynomial [J/(mol K)]; Delta H_rxn(T_r): heat of reaction of A -> C [J/mol]

**Assumptions.**
- Steady state reached: the simulation runs 30 residence times
- Constant volumetric flow and density along the tube, no axial dispersion, adiabatic wall
- Ideal liquid mixture: no heat of mixing; heat of reaction follows Kirchhoff's law
- Reaction A -> C (1:1) with Ea = 0; A, C and the solvent share the same c_p polynomial in the data file
- Finite-volume (50 cells) upwind discretization: the stoichiometric invariant holds exactly in each cell, while the enthalpy closure has an O(c_p' dT_cell^2) truncation error (~3e-4 relative here)

**Code under test.** PharmaPy.Reactors.PlugFlowReactor.material_balances, energy_balances, and solve_unit

**Kind** balance_closure; **tolerance** 0.002 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Fogler, Elements of Chemical Reaction Engineering (adiabatic energy balance for flow reactors)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 0  # no issue report available
KIND = "balance_closure"
STATEMENT = ("In an adiabatic plug-flow reactor at steady state with constant volumetric flow, the stoichiometric "
             "invariant C_A + C_C and the total enthalpy flux (sensible + formation) are constant along the reactor "
             "and equal their inlet values.")
EQUATION = (r"C_A(V)+C_C(V)=C_{A,in},\quad "
            r"\sum_j C_j(V)\int_{T_r}^{T(V)} c_{p,j}\,dT' - \sum_j C_{j,in}\int_{T_r}^{T_{in}} c_{p,j}\,dT' "
            r"+ \left(C_{A,in}-C_A(V)\right)\Delta H_{rxn}(T_r) = 0")
SYMBOLS = ("C_j(V): concentration of species j (A, B, C, solvent) at volume coordinate V [mol/L]; "
           "C_{j,in}: inlet concentration [mol/L]; T(V): temperature at V [K]; T_in: inlet temperature [K]; "
           "T_r = 298.15 K reference temperature; c_{p,j}: liquid molar heat capacity polynomial [J/(mol K)]; "
           "Delta H_rxn(T_r): heat of reaction of A -> C [J/mol]")
ASSUMPTIONS = [
    "Steady state reached: the simulation runs 30 residence times",
    "Constant volumetric flow and density along the tube, no axial dispersion, adiabatic wall",
    "Ideal liquid mixture: no heat of mixing; heat of reaction follows Kirchhoff's law",
    "Reaction A -> C (1:1) with Ea = 0; A, C and the solvent share the same c_p polynomial in the data file",
    "Finite-volume (50 cells) upwind discretization: the stoichiometric invariant holds exactly in each cell, while the enthalpy closure has an O(c_p' dT_cell^2) truncation error (~3e-4 relative here)",
]
REFERENCE = "Fogler, Elements of Chemical Reaction Engineering (adiabatic energy balance for flow reactors)"
# Stoichiometric part: solver-limited (~1e-7). Enthalpy part: upwind truncation error is estimated at
# 0.5*c_p'*sum(dT_i^2)*C_tot ~ 4 J/L against ~1.5e4 J/L of reaction heat (~3e-4). 2e-3 covers this,
# while dropping a 1000 factor or using the wrong basis would give O(1) residuals.
TOLERANCE = 2e-3


def residual() -> float:
    import json
    import warnings
    import numpy as np

    path = "tests/integration/data/pfr_test_pure_comp.json"
    with open(path) as f:
        db = json.load(f)
    names = list(db.keys())  # A, B, C, solv
    cp_coef = np.array([db[n]["cp_liq"] for n in names], dtype=float)

    def sens_int(T, Tr=298.15):
        p = np.arange(cp_coef.shape[1]) + 1
        return (cp_coef / p) @ (T ** p - Tr ** p)

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        from PharmaPy.Reactors import PlugFlowReactor
        from PharmaPy.Phases import LiquidPhase
        from PharmaPy.Streams import LiquidStream
        from PharmaPy.Kinetics import RxnKinetics
        from PharmaPy.Utilities import CoolingWater

        vol = 1e-3
        q = 1e-5
        tau = vol / q       # 100 s
        k = 0.02            # 1/s
        dh = -6.0e4         # J/mol
        c_in = 0.3
        t_in = 298.15
        n_discr = 50

        inlet = LiquidStream(path, temp=t_in, vol_flow=q,
                             mole_conc=[c_in, 0.0, 0.0, 0.0], name_solv="solv")
        c_in_all = np.array(inlet.mole_conc, dtype=float).copy()

        phase = LiquidPhase(path, temp=t_in, vol=vol,
                            mole_conc=[c_in, 0.0, 0.0, 0.0], name_solv="solv")

        kin = RxnKinetics(path, k_params=k, ea_params=0.0,
                          stoich_matrix=[-1, 1], partic_species=["A", "C"],
                          delta_hrxn=dh, tref_hrxn=298.15)
        util = CoolingWater(mass_flow=0.1, temp_in=t_in)

        reactor = PlugFlowReactor(diam_in=0.0254, num_discr=n_discr,
                                  isothermal=False, adiabatic=True)
        reactor.Inlet = inlet
        reactor.Phases = phase
        reactor.Kinetics = kin
        reactor.Utility = util

        time, states = reactor.solve_unit(runtime=30 * tau, verbose=False,
                                          sundials_opts={"rtol": 1e-9,
                                                         "atol": 1e-11})
    last = np.asarray(states)[-1].reshape(n_discr, 5)  # per cell: A, B, C, solv, T
    conc = last[:, :4]
    temp = last[:, 4]

    h_in = np.dot(c_in_all, sens_int(t_in))
    xi_out = c_in - conc[-1, 0]
    scale_h = max(abs(xi_out * dh), 1e-12)

    res = 0.0
    for i in range(n_discr):
        res = max(res, abs(conc[i, 0] + conc[i, 2] - c_in) / c_in)
        res = max(res, abs(conc[i, 1] - c_in_all[1]) / c_in)
        res = max(res, abs(conc[i, 3] - c_in_all[3]) / c_in_all[3])
        xi = c_in - conc[i, 0]
        h = np.dot(conc[i], sens_int(temp[i])) + xi * dh
        res = max(res, abs(h - h_in) / scale_h)
    return float(res)

```
</details>


## #101: High: [Phases] Multi-temperature VaporPhase mass-basis latent heat drops component columns

Category: shape_indexing · touched: `PharmaPy/Drying_Model.py`, `PharmaPy/Phases.py`


### i101_c1: Watson correlation for the molar heat of vaporization, with conversion from J/mol to J/kg by the component molar mass.

**Statement.** The latent heat of vaporization returned by VaporPhase.getHeatVaporization must follow the Watson correlation anchored at the tabulated (delta_hvap, tref_hvap), and its mass-basis value must equal the molar value divided by the molar mass (J/mol -> J/kg), identically for scalar and vector temperatures.

$$
\lambda_i^{mol}(T)=\Delta H_i^{ref}\left(\frac{T_{c,i}-T}{T_{c,i}-T_{ref,i}}\right)^{0.38},\qquad \lambda_i^{mass}(T)=\frac{1000\,\lambda_i^{mol}(T)}{M_i}
$$

**Symbols.** lambda_i^mol: molar latent heat of species i [J/mol]; lambda_i^mass: mass latent heat [J/kg]; Delta H_i^ref: tabulated latent heat at T_ref,i [J/mol]; T_c,i: critical temperature [K]; T_ref,i: reference temperature of Delta H_i^ref [K]; T: temperature [K]; M_i: molar mass [g/mol]; 1000: g/kg conversion

**Assumptions.**
- All species are subcritical at the test temperatures (T < T_c,i), so every species has a latent heat
- The Watson exponent is 0.38, as in standard practice
- The database values delta_hvap are in J/mol, mw in g/mol, temperatures in K
- A vector of temperatures returns one row per temperature that equals the scalar evaluation

**Code under test.** PharmaPy.Phases.VaporPhase.getHeatVaporization

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids, 5th ed. (Watson correlation)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 0
KIND = "dimensional"
STATEMENT = ("The latent heat of vaporization returned by VaporPhase.getHeatVaporization must follow the Watson "
             "correlation anchored at the tabulated (delta_hvap, tref_hvap), and its mass-basis value must equal "
             "the molar value divided by the molar mass (J/mol -> J/kg), identically for scalar and vector temperatures.")
EQUATION = r"\lambda_i^{mol}(T)=\Delta H_i^{ref}\left(\frac{T_{c,i}-T}{T_{c,i}-T_{ref,i}}\right)^{0.38},\qquad \lambda_i^{mass}(T)=\frac{1000\,\lambda_i^{mol}(T)}{M_i}"
SYMBOLS = ("lambda_i^mol: molar latent heat of species i [J/mol]; lambda_i^mass: mass latent heat [J/kg]; "
           "Delta H_i^ref: tabulated latent heat at T_ref,i [J/mol]; T_c,i: critical temperature [K]; "
           "T_ref,i: reference temperature of Delta H_i^ref [K]; T: temperature [K]; M_i: molar mass [g/mol]; "
           "1000: g/kg conversion")
ASSUMPTIONS = [
    "All species are subcritical at the test temperatures (T < T_c,i), so every species has a latent heat",
    "The Watson exponent is 0.38, as in standard practice",
    "The database values delta_hvap are in J/mol, mw in g/mol, temperatures in K",
    "A vector of temperatures returns one row per temperature that equals the scalar evaluation",
]
REFERENCE = "Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids, 5th ed. (Watson correlation)"
# Purely algebraic evaluation; double-precision round-off is ~1e-14, so 1e-6 cleanly separates noise from a
# basis/unit error (factor 1000 or M_i) or a wrong exponent/reference.
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import VaporPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        data = json.load(f)
    names = list(data.keys())
    mw = np.array([data[n]["mw"] for n in names], dtype=float)          # [g/mol]
    tc = np.array([data[n]["t_crit"] for n in names], dtype=float)      # [K]
    dh = np.array([data[n]["delta_hvap"] for n in names], dtype=float)  # [J/mol]
    tref = np.array([data[n]["tref_hvap"] for n in names], dtype=float)  # [K]

    vap = VaporPhase(path_thermo=path, temp=300.0,
                     mass_frac=np.full(len(names), 1.0 / len(names)),
                     mass=1.0, verbose=False)

    def lam_mole(T):
        return dh * ((tc - T) / (tc - tref)) ** 0.38  # [J/mol]

    def rel(a, b):
        a = np.asarray(a, dtype=float)
        b = np.asarray(b, dtype=float)
        if a.shape != b.shape:
            return float("inf")
        return float(np.max(np.abs(a - b) / np.maximum(np.abs(b), 1e-300)))

    res = []
    temps = np.array([300.0, 330.0, 360.0, 400.0])  # all < min(T_c) = 540.2 K

    # Vector-temperature path, mole and mass basis
    exp_mole = np.array([lam_mole(T) for T in temps])
    exp_mass = exp_mole / mw * 1000.0
    res.append(rel(vap.getHeatVaporization(temps, basis="mole"), exp_mole))
    res.append(rel(vap.getHeatVaporization(temps, basis="mass"), exp_mass))

    # Scalar-temperature path
    for T in temps:
        res.append(rel(vap.getHeatVaporization(float(T), basis="mass"),
                       lam_mole(T) / mw * 1000.0))
        res.append(rel(vap.getHeatVaporization(float(T), basis="mole"),
                       lam_mole(T)))

    # Anchor: at T = T_ref,i the molar latent heat equals the tabulated value
    for i in range(len(names)):
        out = np.asarray(vap.getHeatVaporization(float(tref[i]), basis="mole"))
        res.append(abs(out[i] - dh[i]) / abs(dh[i]))
        out_m = np.asarray(vap.getHeatVaporization(float(tref[i]), basis="mass"))
        res.append(abs(out_m[i] - dh[i] / mw[i] * 1000.0) / abs(dh[i] / mw[i] * 1000.0))

    return float(max(res))

```
</details>


### i101_c2: The condensed-phase energy balance equates its thermal storage rate to gas-to-cake convective heat input minus the latent power consumed by evaporation.

**Statement.** In the drying model the condensed-phase (solid + liquid) energy balance must close: the stored-heat rate equals the gas-to-cake convective heat input minus the latent heat consumed by the mass evaporation rate of each volatile, with the latent heat taken on a mass basis at the condensed-phase temperature.

$$
\left[\rho_s(1-\varepsilon)c_{p,s}+\varepsilon S\rho_l c_{p,l}\right]\frac{dT_s}{dt}=h\,a_V\,(T_g-T_s)-\sum_i \dot m_i\,\frac{1000\,\Delta H_i^{ref}}{M_i}\left(\frac{T_{c,i}-T_s}{T_{c,i}-T_{ref,i}}\right)^{0.38}
$$

**Symbols.** rho_s: solid density [kg/m^3]; epsilon: cake porosity [-]; c_p,s: solid heat capacity [J/kg/K]; S: liquid saturation [-]; rho_l: liquid density [kg/m^3]; c_p,l: liquid heat capacity [J/kg/K]; T_s: condensed-phase temperature [K]; T_g: gas temperature [K]; h: gas-cake heat-transfer coefficient [W/m^2/K]; a_V: specific interfacial area [m^2/m^3]; m_dot_i: mass evaporation rate of species i per bed volume [kg/m^3/s]; Delta H_i^ref: tabulated molar latent heat [J/mol] at T_ref,i [K]; T_c,i: critical temperature [K]; M_i: molar mass [g/mol]

**Assumptions.**
- Heat losses from the condensed phase are zero (as in the model)
- Liquid density and both heat capacities are taken as given constants per node (heat capacities stubbed)
- Latent heat follows the Watson correlation from the compound database; all species are subcritical
- Evaporation rates are given on a mass basis [kg/m^3/s], the basis energy_balance documents
- The vapor is taken to leave at the condensed-phase temperature (latent heat evaluated at T_s)

**Code under test.** PharmaPy.Drying_Model.Drying.energy_balance, including its call to VaporPhase.getHeatVaporization

**Kind** balance_closure; **tolerance** 1e-06 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Mujumdar (ed.), Handbook of Industrial Drying; Bird, Stewart & Lightfoot, Transport Phenomena (energy balance)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("In the drying model the condensed-phase (solid + liquid) energy balance must close: the stored-heat rate "
             "equals the gas-to-cake convective heat input minus the latent heat consumed by the mass evaporation "
             "rate of each volatile, with the latent heat taken on a mass basis at the condensed-phase temperature.")
EQUATION = r"\left[\rho_s(1-\varepsilon)c_{p,s}+\varepsilon S\rho_l c_{p,l}\right]\frac{dT_s}{dt}=h\,a_V\,(T_g-T_s)-\sum_i \dot m_i\,\frac{1000\,\Delta H_i^{ref}}{M_i}\left(\frac{T_{c,i}-T_s}{T_{c,i}-T_{ref,i}}\right)^{0.38}"
SYMBOLS = ("rho_s: solid density [kg/m^3]; epsilon: cake porosity [-]; c_p,s: solid heat capacity [J/kg/K]; "
           "S: liquid saturation [-]; rho_l: liquid density [kg/m^3]; c_p,l: liquid heat capacity [J/kg/K]; "
           "T_s: condensed-phase temperature [K]; T_g: gas temperature [K]; h: gas-cake heat-transfer coefficient "
           "[W/m^2/K]; a_V: specific interfacial area [m^2/m^3]; m_dot_i: mass evaporation rate of species i per bed "
           "volume [kg/m^3/s]; Delta H_i^ref: tabulated molar latent heat [J/mol] at T_ref,i [K]; T_c,i: critical "
           "temperature [K]; M_i: molar mass [g/mol]")
ASSUMPTIONS = [
    "Heat losses from the condensed phase are zero (as in the model)",
    "Liquid density and both heat capacities are taken as given constants per node (heat capacities stubbed)",
    "Latent heat follows the Watson correlation from the compound database; all species are subcritical",
    "Evaporation rates are given on a mass basis [kg/m^3/s], the basis energy_balance documents",
    "The vapor is taken to leave at the condensed-phase temperature (latent heat evaluated at T_s)",
]
REFERENCE = "Mujumdar (ed.), Handbook of Industrial Drying; Bird, Stewart & Lightfoot, Transport Phenomena (energy balance)"
# One algebraic RHS evaluation, no solver: round-off ~1e-13. 1e-6 separates noise from any missing/extra factor
# (mass vs mole basis, double-counted latent heat, wrong heat-capacity holdup).
TOLERANCE = 1e-6


def residual() -> float:
    import json
    from types import SimpleNamespace
    import numpy as np
    from PharmaPy.Phases import VaporPhase
    from PharmaPy.Drying_Model import Drying

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        data = json.load(f)
    names = list(data.keys())
    ns = len(names)
    mw = np.array([data[n]["mw"] for n in names], dtype=float)
    tc = np.array([data[n]["t_crit"] for n in names], dtype=float)
    dh = np.array([data[n]["delta_hvap"] for n in names], dtype=float)
    tref = np.array([data[n]["tref_hvap"] for n in names], dtype=float)

    vap = VaporPhase(path_thermo=path, temp=300.0, mass_frac=np.full(ns, 1.0 / ns),
                     mass=1.0, verbose=False)

    n = 3
    cp_gas = 1000.0   # [J/kg/K]
    cp_liq = 2000.0   # [J/kg/K]

    temp_gas = np.array([330.0, 335.0, 340.0])
    temp_sol = np.array([300.0, 310.0, 320.0])
    satur = np.array([0.3, 0.5, 0.7])
    y_gas = np.tile(np.full(ns, 1.0 / ns), (n, 1))
    x_liq = np.tile(np.array([0.1, 0.2, 0.3, 0.25, 0.15]), (n, 1))
    dry_rate = np.array([
        [0.010, 0.004, 0.006, 0.002, 0.008],
        [0.005, 0.012, 0.003, 0.007, 0.001],
        [0.002, 0.003, 0.009, 0.004, 0.006],
    ])  # [kg/m^3/s]

    res = []
    for h_T, a_V in [(0.0, 10.0), (1.0, 10.0)]:
        dryer = Drying(number_nodes=n, supercrit_names=[])
        dryer.idx_volatiles = np.arange(ns)
        dryer.idx_supercrit = np.array([], dtype=int)
        dryer.porosity = 0.4
        dryer.rho_sol = 1200.0
        dryer.cp_sol = 1100.0
        dryer.rho_liq = np.full(n, 900.0)
        dryer.h_T_j = h_T
        dryer.a_V = a_V
        dryer.h_T_loss = 0.0
        dryer.dz = np.full(n, 1.0 / n)
        dryer.cake_height = 1.0
        dryer.Vapor_1 = SimpleNamespace(
            mw=vap.mw,
            getCp=lambda temp, mass_frac, basis: np.full(n, cp_gas),
            getHeatVaporization=vap.getHeatVaporization,
        )
        dryer.Liquid_1 = SimpleNamespace(
            getCp=lambda temp, mass_frac, basis: np.full(n, cp_liq),
        )

        out = dryer.energy_balance(
            0.0, temp_gas.copy(), temp_sol.copy(), satur.copy(), y_gas.copy(),
            x_liq.copy(), np.zeros(n), np.ones(n), dry_rate.copy(),
            {"temp": 340.0, "mass_frac": np.full(ns, 1.0 / ns)})
        dTs = np.asarray(out[1], dtype=float)

        lam_mass = np.array([dh * ((tc - T) / (tc - tref)) ** 0.38 / mw * 1000.0
                             for T in temp_sol])  # [J/kg]
        latent = (dry_rate * lam_mass).sum(axis=1)  # [W/m^3]
        q_conv = h_T * a_V * (temp_gas - temp_sol)  # [W/m^3]
        cap = dryer.rho_sol * (1 - dryer.porosity) * dryer.cp_sol + \
            dryer.porosity * satur * 900.0 * cp_liq  # [J/m^3/K]
        expected = (q_conv - latent) / cap

        if dTs.shape != expected.shape:
            return float("inf")
        res.append(float(np.max(np.abs(dTs - expected) /
                                np.maximum(np.abs(expected), 1e-300))))
    return max(res)

```
</details>


### i101_c3: For an ideal liquid solution in an ideal-gas mixture, each equilibrium vapor partial pressure follows Raoult's law; liquid mass fractions must first be converted to mole fractions.

**Statement.** The equilibrium vapor composition over the cake liquid (ideal solution) must obey Raoult's law with liquid MOLE fractions obtained from the liquid mass fractions, reducing to y = p_sat/P for a pure liquid.

$$
y_i^{*}=\frac{x_i\,p_i^{sat}(T)}{P},\quad x_i=\frac{w_i/M_i}{\sum_j w_j/M_j},\quad p_i^{sat}(T)=10^{A_i-B_i/(T+C_i)}
$$

**Symbols.** y_i^*: equilibrium vapor mole fraction of species i [-]; x_i: liquid mole fraction [-]; w_i: liquid mass fraction [-]; M_i: molar mass [g/mol]; p_i^sat: vapor pressure [Pa]; A_i, B_i [K], C_i [K]: Antoine constants from the database (Pa basis); T: condensed temperature [K]; P: gas pressure [Pa]

**Assumptions.**
- Ideal liquid solution (activity coefficients equal to 1, the LiquidPhase default 'ideal' method)
- Ideal gas vapor phase (Dalton's law)
- Antoine constants in the database give vapor pressure in Pa with T in K
- All database species are treated as volatile

**Code under test.** PharmaPy.Drying_Model.Drying.get_y_equilib, using LiquidPhase composition, activity-coefficient, and Antoine methods

**Kind** dimensional; **tolerance** 1e-06 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (Raoult's law)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 0
KIND = "dimensional"
STATEMENT = ("The equilibrium vapor composition over the cake liquid (ideal solution) must obey Raoult's law with "
             "liquid MOLE fractions obtained from the liquid mass fractions, reducing to y = p_sat/P for a pure liquid.")
EQUATION = r"y_i^{*}=\frac{x_i\,p_i^{sat}(T)}{P},\quad x_i=\frac{w_i/M_i}{\sum_j w_j/M_j},\quad p_i^{sat}(T)=10^{A_i-B_i/(T+C_i)}"
SYMBOLS = ("y_i^*: equilibrium vapor mole fraction of species i [-]; x_i: liquid mole fraction [-]; "
           "w_i: liquid mass fraction [-]; M_i: molar mass [g/mol]; p_i^sat: vapor pressure [Pa]; "
           "A_i, B_i [K], C_i [K]: Antoine constants from the database (Pa basis); T: condensed temperature [K]; "
           "P: gas pressure [Pa]")
ASSUMPTIONS = [
    "Ideal liquid solution (activity coefficients equal to 1, the LiquidPhase default 'ideal' method)",
    "Ideal gas vapor phase (Dalton's law)",
    "Antoine constants in the database give vapor pressure in Pa with T in K",
    "All database species are treated as volatile",
]
REFERENCE = "Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (Raoult's law)"
# Purely algebraic (no solver); round-off ~1e-14, so 1e-6 separates noise from a mass/mole basis error.
TOLERANCE = 1e-6


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import LiquidPhase
    from PharmaPy.Drying_Model import Drying

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        data = json.load(f)
    names = list(data.keys())
    ns = len(names)
    mw = np.array([data[n]["mw"] for n in names], dtype=float)
    ant = np.array([data[n]["p_vap"] for n in names], dtype=float)  # (ns, 3)

    liq = LiquidPhase(path_thermo=path, temp=300.0,
                      mass_frac=np.full(ns, 1.0 / ns), mass=1.0, verbose=False)

    dryer = Drying(number_nodes=3, supercrit_names=[])
    dryer.Liquid_1 = liq
    dryer.idx_volatiles = np.arange(ns)

    temp_cond = np.array([300.0, 320.0, 340.0])
    x_mass = np.array([
        [0.10, 0.20, 0.30, 0.25, 0.15],
        [0.00, 1.00, 0.00, 0.00, 0.00],   # pure liquid B: y_B = p_sat,B / P
        [0.40, 0.05, 0.05, 0.10, 0.40],
    ])
    p_gas = 101325.0

    out = np.asarray(dryer.get_y_equilib(temp_cond, x_mass.copy(), p_gas),
                     dtype=float)

    x_mole = (x_mass / mw) / (x_mass / mw).sum(axis=1, keepdims=True)
    psat = 10.0 ** (ant[:, 0][None, :] -
                    ant[:, 1][None, :] / (temp_cond[:, None] + ant[:, 2][None, :]))
    expected = x_mole * psat / p_gas  # (nodes, species)

    if out.shape != expected.shape:
        if out.shape == expected.T.shape:
            out = out.T
        else:
            return float("inf")

    scale = np.max(np.abs(expected))
    denom = np.maximum(np.abs(expected), 1e-12 * scale)
    return float(np.max(np.abs(out - expected) / denom))

```
</details>


## #156: High: [Phases/Streams] Keep solid moles synchronized after mass updates

Category: conservation · touched: `PharmaPy/MixedPhases.py`, `PharmaPy/Phases.py`, `PharmaPy/Streams.py`


### i156_c1: For a number-based crystal size distribution, solid volume is the shape factor times its third moment; mass and initial mole amount follow from solid density and mixture molecular weight. A volume-percent distribution normalized from a prescribed mass should represent that same mass.

**Statement.** For a SolidPhase built from a crystal size distribution, the stored solid volume, mass and moles must equal kv*mu_3, rho_s*kv*mu_3 and m*1000/M_avg, whether the CSD is number-based (mass=0), updated via updatePhase, or generated from a volume-percent CSD with a prescribed mass.

$$
m_s = \rho_s\,k_v\,\mu_3,\quad \mu_3 = 10^{-18}\int_{x_0}^{x_N} n(x)\,x^3\,dx,\quad \rho_s = \Big(\sum_i w_i/\rho_{s,i}\Big)^{-1},\quad N_s = \frac{1000\,m_s}{\bar M},\ \bar M = \Big(\sum_i w_i/M_i\Big)^{-1}
$$

**Symbols.** m_s: solid mass [kg]; rho_s: solid mixture density [kg/m^3]; rho_{s,i}: pure-solid density of species i [kg/m^3]; w_i: solid mass fraction [-]; k_v: volumetric shape factor [-]; mu_3: total third moment [m^3]; n(x): number CSD [#/um]; x: crystal size [um]; N_s: solid moles [mol]; M_i: molecular weight [g/mol]; \bar M: mean molecular weight [g/mol]

**Assumptions.**
- Crystal volume is k_v x^3, so total solid volume is k_v*mu_3
- Ideal (volume-additive) solid mixing: 1/rho = sum w_i/rho_i
- mu_3 is evaluated by the trapezoidal rule on the given grid; the CSD vanishes at both grid ends so the vol_perc conversion (bin weight / dx) integrates exactly
- Molecular weight in g/mol and mass in kg (factor 1000)

**Code under test.** Constructs SolidPhase with a number-based CSD and zero mass, updates its distribution with updatePhase, and constructs it from a volume-percent CSD with prescribed mass. Compares volume, mass, and constructor mole amount against independently calculated values.

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (moments of the CSD, V = k_v mu_3)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 156
KIND = "balance_closure"
STATEMENT = ("For a SolidPhase built from a crystal size distribution, the stored solid "
             "volume, mass and moles must equal kv*mu_3, rho_s*kv*mu_3 and m*1000/M_avg, "
             "whether the CSD is number-based (mass=0), updated via updatePhase, or "
             "generated from a volume-percent CSD with a prescribed mass.")
EQUATION = r"m_s = \rho_s\,k_v\,\mu_3,\quad \mu_3 = 10^{-18}\int_{x_0}^{x_N} n(x)\,x^3\,dx,\quad \rho_s = \Big(\sum_i w_i/\rho_{s,i}\Big)^{-1},\quad N_s = \frac{1000\,m_s}{\bar M},\ \bar M = \Big(\sum_i w_i/M_i\Big)^{-1}"
SYMBOLS = ("m_s: solid mass [kg]; rho_s: solid mixture density [kg/m^3]; rho_{s,i}: pure-solid density "
           "of species i [kg/m^3]; w_i: solid mass fraction [-]; k_v: volumetric shape factor [-]; "
           "mu_3: total third moment [m^3]; n(x): number CSD [#/um]; x: crystal size [um]; "
           "N_s: solid moles [mol]; M_i: molecular weight [g/mol]; \\bar M: mean molecular weight [g/mol]")
ASSUMPTIONS = [
    "Crystal volume is k_v x^3, so total solid volume is k_v*mu_3",
    "Ideal (volume-additive) solid mixing: 1/rho = sum w_i/rho_i",
    "mu_3 is evaluated by the trapezoidal rule on the given grid; the CSD vanishes at both grid ends so the "
    "vol_perc conversion (bin weight / dx) integrates exactly",
    "Molecular weight in g/mol and mass in kg (factor 1000)",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (moments of the CSD, V = k_v mu_3)"
TOLERANCE = 1e-9  # purely algebraic; eps-substitution of zero mass fractions perturbs by ~1e-16


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        db = json.load(f)
    names = list(db.keys())
    rho_i = np.array([float(db[k]["rho_solid"]) for k in names])
    mw_i = np.array([float(db[k]["mw"]) for k in names])

    w = np.array([0.8, 0.0, 0.0, 0.0, 0.2])
    rho_s = 1.0 / np.sum(w / rho_i)
    mw_av = 1.0 / np.sum(w / mw_i)
    kv = 0.5

    x = np.array([50.0, 150.0, 250.0, 350.0, 450.0])  # um, uniform
    n = np.array([0.0, 2.0e7, 5.0e6, 1.0e6, 0.0])     # #/um

    def trap(xv, yv):
        s = 0.0
        for i in range(len(xv) - 1):
            s += 0.5 * (yv[i] + yv[i + 1]) * (xv[i + 1] - xv[i])
        return s

    mu3 = trap(x, n * x**3) * 1e-18  # m^3
    res = []

    def rel(a, b):
        return abs(float(a) - float(b)) / max(abs(float(b)), 1e-300)

    # Case A: number-based CSD, mass = 0
    ph = SolidPhase(path, mass=0, mass_frac=w.copy(), x_distrib=x.copy(),
                    distrib=n.copy(), kv=kv)
    m_exp = rho_s * kv * mu3
    res.append(rel(ph.vol, kv * mu3))
    res.append(rel(ph.mass, m_exp))
    res.append(rel(ph.moles, m_exp * 1000.0 / mw_av))

    # Case B: updatePhase with a scaled number CSD
    ph.updatePhase(distrib=2.0 * n)
    res.append(rel(ph.vol, 2.0 * kv * mu3))
    res.append(rel(ph.mass, 2.0 * m_exp))

    # Case C: vol_perc CSD with prescribed mass -> generated CSD must hold that mass
    M = 0.05  # kg
    v = np.array([0.0, 0.5, 0.3, 0.2, 0.0])
    ph2 = SolidPhase(path, mass=M, mass_frac=w.copy(), x_distrib=x.copy(),
                     distrib=v.copy(), distrib_type='vol_perc', kv=kv)
    mu3_c = trap(x, np.asarray(ph2.distrib) * x**3) * 1e-18
    res.append(rel(rho_s * kv * mu3_c, M))
    res.append(rel(ph2.mass, M))
    res.append(rel(ph2.moles, M * 1000.0 / mw_av))

    return float(max(res))

```
</details>


### i156_c2: For an additive-volume slurry, liquid volume plus physical solid volume equals slurry volume. Liquid mass and mole amount follow from its volume, ideal-mixture density, and mixture molecular weight.

**Statement.** When a Slurry of volume V is built from volume-specific moments, the liquid volume plus the physical solid volume kv*mu_3 must equal V, and the liquid mass and moles must follow from the liquid volume through the ideal-mixture density and mean molecular weight.

$$
V_L + k_v\,\mu_3^{tot} = V,\quad V_L = V\,(1 - k_v\,\hat\mu_3),\quad m_L = \rho_L V_L,\ \rho_L = \Big(\sum_i w_i/\rho_{L,i}\Big)^{-1},\quad N_L = \frac{1000\,m_L}{\bar M}
$$

**Symbols.** V: slurry volume [m^3]; V_L: liquid volume [m^3]; k_v: shape factor [-]; \hat mu_3: volume-specific third moment [m^3/m^3]; mu_3^{tot} = V \hat mu_3: total third moment stored on the solid [m^3]; m_L: liquid mass [kg]; rho_L: liquid density [kg/m^3]; rho_{L,i}: pure-liquid density [kg/m^3]; w_i: liquid mass fractions [-]; N_L: liquid moles [mol]; \bar M = (sum w_i/M_i)^{-1} [g/mol]

**Assumptions.**
- Slurry volume is the sum of liquid and solid volumes (no excess volume)
- Crystal volume is k_v x^3, so solid volume fraction is k_v * hat mu_3
- Ideal (volume-additive) liquid mixing
- Molecular weight in g/mol, mass in kg

**Code under test.** Builds a Slurry with volume-specific moments and attaches LiquidPhase and SolidPhase objects. Checks liquid volume, the slurry volume closure, and liquid mass and moles.

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (suspension volume fraction k_v mu_3)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 156
KIND = "balance_closure"
STATEMENT = ("When a Slurry of volume V is built from volume-specific moments, the liquid volume plus the "
             "physical solid volume kv*mu_3 must equal V, and the liquid mass and moles must follow "
             "from the liquid volume through the ideal-mixture density and mean molecular weight.")
EQUATION = r"V_L + k_v\,\mu_3^{tot} = V,\quad V_L = V\,(1 - k_v\,\hat\mu_3),\quad m_L = \rho_L V_L,\ \rho_L = \Big(\sum_i w_i/\rho_{L,i}\Big)^{-1},\quad N_L = \frac{1000\,m_L}{\bar M}"
SYMBOLS = ("V: slurry volume [m^3]; V_L: liquid volume [m^3]; k_v: shape factor [-]; "
           "\\hat mu_3: volume-specific third moment [m^3/m^3]; mu_3^{tot} = V \\hat mu_3: total third moment "
           "stored on the solid [m^3]; m_L: liquid mass [kg]; rho_L: liquid density [kg/m^3]; "
           "rho_{L,i}: pure-liquid density [kg/m^3]; w_i: liquid mass fractions [-]; N_L: liquid moles [mol]; "
           "\\bar M = (sum w_i/M_i)^{-1} [g/mol]")
ASSUMPTIONS = [
    "Slurry volume is the sum of liquid and solid volumes (no excess volume)",
    "Crystal volume is k_v x^3, so solid volume fraction is k_v * hat mu_3",
    "Ideal (volume-additive) liquid mixing",
    "Molecular weight in g/mol, mass in kg",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (suspension volume fraction k_v mu_3)"
TOLERANCE = 1e-9  # algebraic identities only; the Newton energy balance does not touch these quantities


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import LiquidPhase, SolidPhase
    from PharmaPy.MixedPhases import Slurry

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        db = json.load(f)
    names = list(db.keys())
    rho_l_i = np.array([float(db[k]["rho_liq"]) for k in names])
    mw_i = np.array([float(db[k]["mw"]) for k in names])

    w_liq = np.array([0.1, 0.1, 0.1, 0.1, 0.6])
    rho_l = 1.0 / np.sum(w_liq / rho_l_i)
    mw_av = 1.0 / np.sum(w_liq / mw_i)

    kv = 0.5
    V = 1.0e-3
    mu3_hat = 0.2
    moments = np.array([1.0e12, 1.0e6, 1.0e3, mu3_hat])

    liquid = LiquidPhase(path, mass_frac=list(w_liq), verbose=False, check_input=False)
    solid = SolidPhase(path, mass_frac=[1.0, 0.0, 0.0, 0.0, 0.0],
                       moments=moments.copy(), kv=kv)
    slurry = Slurry(vol=V, moments=moments.copy())
    slurry.Phases = (liquid, solid)

    def rel(a, b):
        return abs(float(a) - float(b)) / max(abs(float(b)), 1e-300)

    V_L_exp = V * (1.0 - kv * mu3_hat)
    m_L_exp = rho_l * V_L_exp
    res = [
        rel(slurry.Liquid_1.vol, V_L_exp),
        rel(slurry.Liquid_1.vol + kv * float(slurry.Solid_1.moments[3]), V),
        rel(slurry.Liquid_1.mass, m_L_exp),
        rel(slurry.Liquid_1.moles, m_L_exp * 1000.0 / mw_av),
    ]
    return float(max(res))

```
</details>


### i156_c3: For a slurry stream with additive phase volumes, total mass flow is the sum of liquid and solid mass flows. Liquid mole flow follows from its mass flow and mixture molecular weight, and mass-basis solids concentration equals solid mass flow divided by liquid mass flow.

**Statement.** For a SlurryStream built from volume-specific moments, the total mass flow must equal the sum of liquid and solid mass flows, rho_L(1-phi)Q + rho_s*phi*Q with phi = kv*mu_3, the liquid mole flow must be consistent with its mass flow, and the mass-basis solids concentration must equal the solid-to-liquid mass-flow ratio.

$$
\dot m = \rho_L(1-\phi)Q + \rho_s\phi Q,\ \phi = k_v\hat\mu_3,\quad \dot m_L = \rho_L(1-\phi)Q,\ \dot N_L = \frac{1000\,\dot m_L}{\bar M},\quad c_s = \frac{\rho_s\phi}{\rho_L(1-\phi)} = \frac{\dot m_S}{\dot m_L}
$$

**Symbols.** Q: slurry volumetric flow [m^3/s]; phi: solid volume fraction [-]; k_v: shape factor [-]; \hat mu_3: volume-specific third moment [m^3/m^3]; rho_L, rho_s: ideal-mixture liquid and solid densities [kg/m^3]; \dot m, \dot m_L, \dot m_S: total, liquid and solid mass flows [kg/s]; \dot N_L: liquid mole flow [mol/s]; \bar M = (sum w_i/M_i)^{-1} [g/mol]; c_s: solids concentration [kg solid/kg liquid]

**Assumptions.**
- Slurry volume is the sum of the phase volumes (no excess volume)
- Crystal volume is k_v x^3, so phi = k_v * hat mu_3
- Ideal (volume-additive) mixing within each phase
- Molecular weight in g/mol, mass in kg

**Code under test.** Builds a SlurryStream from volume flow and volume-specific moments, attaches LiquidStream and SolidPhase objects, then checks total and phase mass flows, liquid mole flow, and mass-basis solids concentration.

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (suspension density / magma density)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 156
KIND = "balance_closure"
STATEMENT = ("For a SlurryStream built from volume-specific moments, the total mass flow must equal the sum "
             "of liquid and solid mass flows, rho_L(1-phi)Q + rho_s*phi*Q with phi = kv*mu_3, the liquid "
             "mole flow must be consistent with its mass flow, and the mass-basis solids concentration must "
             "equal the solid-to-liquid mass-flow ratio.")
EQUATION = r"\dot m = \rho_L(1-\phi)Q + \rho_s\phi Q,\ \phi = k_v\hat\mu_3,\quad \dot m_L = \rho_L(1-\phi)Q,\ \dot N_L = \frac{1000\,\dot m_L}{\bar M},\quad c_s = \frac{\rho_s\phi}{\rho_L(1-\phi)} = \frac{\dot m_S}{\dot m_L}"
SYMBOLS = ("Q: slurry volumetric flow [m^3/s]; phi: solid volume fraction [-]; k_v: shape factor [-]; "
           "\\hat mu_3: volume-specific third moment [m^3/m^3]; rho_L, rho_s: ideal-mixture liquid and solid "
           "densities [kg/m^3]; \\dot m, \\dot m_L, \\dot m_S: total, liquid and solid mass flows [kg/s]; "
           "\\dot N_L: liquid mole flow [mol/s]; \\bar M = (sum w_i/M_i)^{-1} [g/mol]; "
           "c_s: solids concentration [kg solid/kg liquid]")
ASSUMPTIONS = [
    "Slurry volume is the sum of the phase volumes (no excess volume)",
    "Crystal volume is k_v x^3, so phi = k_v * hat mu_3",
    "Ideal (volume-additive) mixing within each phase",
    "Molecular weight in g/mol, mass in kg",
]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (suspension density / magma density)"
TOLERANCE = 1e-9  # algebraic identities; the Newton temperature solve does not touch these quantities


def residual() -> float:
    import json
    import numpy as np
    from PharmaPy.Phases import SolidPhase
    from PharmaPy.Streams import LiquidStream
    from PharmaPy.MixedPhases import SlurryStream

    path = "tests/Flowsheet/data/compound_database.json"
    with open(path) as f:
        db = json.load(f)
    names = list(db.keys())
    rho_l_i = np.array([float(db[k]["rho_liq"]) for k in names])
    rho_s_i = np.array([float(db[k]["rho_solid"]) for k in names])
    mw_i = np.array([float(db[k]["mw"]) for k in names])

    w_liq = np.array([0.2, 0.0, 0.0, 0.0, 0.8])
    w_sol = np.array([1.0, 0.0, 0.0, 0.0, 0.0])
    rho_l = 1.0 / np.sum(w_liq / rho_l_i)
    rho_s = 1.0 / np.sum(w_sol / rho_s_i)
    mw_av = 1.0 / np.sum(w_liq / mw_i)

    kv = 0.5
    Q = 2.0e-3
    mu3_hat = 0.15
    moments = np.array([1.0e12, 1.0e6, 1.0e3, mu3_hat])
    phi = kv * mu3_hat

    liquid = LiquidStream(path, mass_flow=1.0e-3, mass_frac=list(w_liq),
                          verbose=False, check_input=False)
    solid = SolidPhase(path, mass_frac=list(w_sol), moments=moments.copy(), kv=kv)
    stream = SlurryStream(vol_flow=Q, moments=moments.copy())
    stream.Phases = [liquid, solid]

    def rel(a, b):
        return abs(float(a) - float(b)) / max(abs(float(b)), 1e-300)

    mL = rho_l * (1.0 - phi) * Q
    mS = rho_s * phi * Q
    res = [
        rel(stream.mass_flow, mL + mS),
        rel(stream.Liquid_1.mass_flow, mL),
        rel(stream.Solid_1.mass_flow, mS),
        rel(stream.Liquid_1.mole_flow, mL * 1000.0 / mw_av),
        rel(stream.solid_conc, mS / mL),
    ]
    return float(max(res))

```
</details>


## #177: High: [Phases] VaporPhase.getEnthalpy per-species branch joins on the wrong axis and returns cross-contaminated values

Category: shape_indexing · touched: `PharmaPy/Phases.py`


### i177_c1: For a number-based crystal-size distribution, solid volume is shape factor times its third moment; mass is volume times the ideal-mixture solid density; and amount is mass converted to grams divided by mixture-average molar mass.

**Statement.** The solid-phase inventory must stay consistent in every update: the volume equals the shape factor times the third moment of the number distribution, the mass equals that volume times the ideal-mixture solid density, and the moles equal the mass divided by the species molar masses.

$$
V_s = k_v \int_0^\infty n(L) L^3 \, dL,\quad m_s = \rho_s V_s,\quad \frac{1}{\rho_s} = \sum_i \frac{w_i}{\rho_i},\quad N_s = 1000\, m_s \sum_i \frac{w_i}{M_i}
$$

**Symbols.** V_s: solid volume [m^3]; k_v: volumetric shape factor [-]; n(L): number density distribution [#/um]; L: crystal size [um] (L^3 dL converted with 1e-18 m^3/um^3); m_s: solid mass [kg]; rho_s: solid mixture density [kg/m^3]; rho_i: pure-species solid density [kg/m^3]; w_i: species mass fraction [-]; M_i: molar mass [g/mol]; N_s: solid amount [mol]; 1000: g per kg

**Assumptions.**
- Crystals of one shape whose volume is k_v L^3
- Ideal (volume-additive) solid mixture
- The moment integral is evaluated with the trapezoid rule on the given grid (the same quadrature on both sides)
- A distribution passed to updatePhase, or to the constructor with mass=0, is a number distribution [#/um]
- Species fractions set to machine epsilon instead of exact zero contribute a negligible (~1e-16) error

**Code under test.** PharmaPy.Phases.SolidPhase constructor, updatePhase, getMoments, and _reconcile_moles_from_mass.

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (moment definitions); Felder & Rousseau, Elementary Principles of Chemical Processes (mass-mole conversion)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 177
KIND = "balance_closure"
STATEMENT = ("The solid-phase inventory must stay consistent in every update: the volume equals "
             "the shape factor times the third moment of the number distribution, the mass equals "
             "that volume times the ideal-mixture solid density, and the moles equal the mass "
             "divided by the species molar masses.")
EQUATION = (r"V_s = k_v \int_0^\infty n(L) L^3 \, dL,\quad m_s = \rho_s V_s,\quad "
            r"\frac{1}{\rho_s} = \sum_i \frac{w_i}{\rho_i},\quad "
            r"N_s = 1000\, m_s \sum_i \frac{w_i}{M_i}")
SYMBOLS = ("V_s: solid volume [m^3]; k_v: volumetric shape factor [-]; n(L): number density "
           "distribution [#/um]; L: crystal size [um] (L^3 dL converted with 1e-18 m^3/um^3); "
           "m_s: solid mass [kg]; rho_s: solid mixture density [kg/m^3]; rho_i: pure-species "
           "solid density [kg/m^3]; w_i: species mass fraction [-]; M_i: molar mass [g/mol]; "
           "N_s: solid amount [mol]; 1000: g per kg")
ASSUMPTIONS = [
    "Crystals of one shape whose volume is k_v L^3",
    "Ideal (volume-additive) solid mixture",
    "The moment integral is evaluated with the trapezoid rule on the given grid (the same quadrature on both sides)",
    "A distribution passed to updatePhase, or to the constructor with mass=0, is a number distribution [#/um]",
    "Species fractions set to machine epsilon instead of exact zero contribute a negligible (~1e-16) error",
]
REFERENCE = ("Randolph & Larson, Theory of Particulate Processes (moment definitions); "
             "Felder & Rousseau, Elementary Principles of Chemical Processes (mass-mole conversion)")
# The checks are purely algebraic, using a quadrature that matches the code's.
# Round-off is about 1e-14, so 1e-8 leaves a wide margin and still catches any
# unit-factor, shape-factor or stale-moles error.
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    mw = np.array([100.0, 50.0, 150.0, 250.0, 72.107])          # g/mol
    rho = np.array([1230.0, 864.7, 1200.0, 867.1, 887.6])       # kg/m3 (solid)
    w = np.array([0.4, 0.0, 0.6, 0.0, 0.0])
    kv = 0.5

    rho_mix = 1.0 / np.sum(w / rho)
    inv_mw = np.sum(w / mw)

    def trap(x, y):
        return float(np.sum(0.5 * (y[1:] + y[:-1]) * np.diff(x)))

    x = np.linspace(10.0, 500.0, 50)                       # um
    n = 1e6 * np.exp(-((x - 200.0) / 60.0) ** 2)           # #/um

    res = []

    def rel(a, b):
        return abs(a - b) / max(abs(b), 1e-300)

    def check(sp, vol_exp=None, mass_exp=None):
        if vol_exp is not None:
            res.append(rel(sp.vol, vol_exp))
        if mass_exp is not None:
            res.append(rel(sp.mass, mass_exp))
        res.append(rel(sp.moles, 1000.0 * sp.mass * inv_mw))
        if mass_exp is not None:
            res.append(rel(sp.moles, 1000.0 * mass_exp * inv_mw))

    # 1) constructor, number distribution (mass = 0)
    sp = SolidPhase(path, mass_frac=w.copy(), x_distrib=x.copy(),
                    distrib=n.copy(), kv=kv)
    v1 = kv * trap(x, n * x ** 3) * 1e-18
    check(sp, v1, v1 * rho_mix)

    # 2) updatePhase with a new number distribution
    n2 = 2.5 * n
    sp.updatePhase(distrib=n2.copy())
    v2 = kv * trap(x, n2 * x ** 3) * 1e-18
    check(sp, v2, v2 * rho_mix)

    # 3) updatePhase with an explicit mass
    m3 = 0.37
    sp.updatePhase(mass=m3)
    check(sp, m3 / rho_mix, m3)

    # 4) constructor with a specified mass (vol_perc distribution)
    m4 = 0.8
    sp4 = SolidPhase(path, mass=m4, mass_frac=w.copy(), x_distrib=x.copy(),
                     distrib=n.copy(), kv=kv)
    check(sp4, m4 / rho_mix, m4)

    return float(max(res))

```
</details>


### i177_c2: The Watson correlation gives each subcritical species' molar latent heat; the check requires supercritical species to return zero and converts the result to a mass basis using that species' molar mass.

**Statement.** The latent heat of vaporization from the Watson correlation must be returned for every species in order, be zero for species above their critical temperature, and convert from J/mol to J/kg by dividing by each species' own molar mass.

$$
\Delta h_i^{mol}(T) = \Delta h_i(T_{ref,i}) \left(\frac{T_{c,i}-T}{T_{c,i}-T_{ref,i}}\right)^{0.38} \ (T<T_{c,i}),\quad \Delta h_i^{mol}=0\ (T>T_{c,i}),\quad \Delta h_i^{mass} = 1000\,\Delta h_i^{mol}/M_i
$$

**Symbols.** Delta h_i^{mol}: molar latent heat of species i [J/mol]; Delta h_i(T_ref,i): tabulated latent heat [J/mol] at T_ref,i [K]; T_c,i: critical temperature [K]; T: temperature [K]; M_i: molar mass [g/mol]; Delta h_i^{mass}: specific latent heat [J/kg]

**Assumptions.**
- Watson correlation with exponent 0.38
- A supercritical species has no latent heat
- Output column i belongs to species i of the database (aligned with fraction vectors)
- Each requested temperature in an array is an independent state point

**Code under test.** PharmaPy.Phases.VaporPhase.getHeatVaporization.

**Kind** dimensional; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Watson, Ind. Eng. Chem. 35 (1943) 398; Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 177
KIND = "dimensional"
STATEMENT = ("The latent heat of vaporization from the Watson correlation must be returned for "
             "every species in order, be zero for species above their critical temperature, and "
             "convert from J/mol to J/kg by dividing by each species' own molar mass.")
EQUATION = (r"\Delta h_i^{mol}(T) = \Delta h_i(T_{ref,i}) \left(\frac{T_{c,i}-T}{T_{c,i}-T_{ref,i}}\right)^{0.38} "
            r"\ (T<T_{c,i}),\quad \Delta h_i^{mol}=0\ (T>T_{c,i}),\quad "
            r"\Delta h_i^{mass} = 1000\,\Delta h_i^{mol}/M_i")
SYMBOLS = ("Delta h_i^{mol}: molar latent heat of species i [J/mol]; Delta h_i(T_ref,i): tabulated "
           "latent heat [J/mol] at T_ref,i [K]; T_c,i: critical temperature [K]; T: temperature [K]; "
           "M_i: molar mass [g/mol]; Delta h_i^{mass}: specific latent heat [J/kg]")
ASSUMPTIONS = [
    "Watson correlation with exponent 0.38",
    "A supercritical species has no latent heat",
    "Output column i belongs to species i of the database (aligned with fraction vectors)",
    "Each requested temperature in an array is an independent state point",
]
REFERENCE = "Watson, Ind. Eng. Chem. 35 (1943) 398; Poling, Prausnitz & O'Connell, The Properties of Gases and Liquids"
# These are closed-form evaluations, so the only error is double-precision
# round-off (~1e-15). A misaligned column or a wrong molar mass gives an O(1)
# error.
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import VaporPhase

    path = "tests/Flowsheet/data/compound_database.json"
    mw = np.array([100.0, 50.0, 150.0, 250.0, 72.107])
    tc = np.array([540.2, 614.6, 540.2, 615.0, 540.2])
    dh = np.array([40600.0, 40600.0, 61400.0, 30800.0, 32300.0])
    tref = np.array([378.0, 378.0, 299.0, 282.0, 305.0])

    vp = VaporPhase(path, temp=400.0, mole_frac=np.full(5, 0.2), moles=1.0,
                    check_input=False, verbose=False)

    def expected_mole(T):
        out = np.zeros(5)
        sub = T < tc
        out[sub] = dh[sub] * ((tc[sub] - T) / (tc[sub] - tref[sub])) ** 0.38
        return out

    res = []

    def cmp(calc, exp):
        calc = np.asarray(calc, dtype=float)
        if calc.shape != exp.shape:
            res.append(1e6)
            return
        scale = max(np.max(np.abs(exp)), 1e-300)
        res.append(float(np.max(np.abs(calc - exp)) / scale))

    for T in (400.0, 580.0):   # all subcritical; only B and D subcritical
        em = expected_mole(T)
        cmp(vp.getHeatVaporization(T, basis='mole'), em)
        cmp(vp.getHeatVaporization(T, basis='mass'), em / mw * 1000.0)

    # several temperatures, same species subset subcritical at each (B, D)
    temps = np.array([560.0, 590.0])
    em2 = np.vstack([expected_mole(T) for T in temps])
    cmp(vp.getHeatVaporization(temps.copy(), basis='mole'), em2)
    cmp(vp.getHeatVaporization(temps.copy(), basis='mass'), em2 / mw * 1000.0)

    return float(max(res))

```
</details>


### i177_c3: For an ideal volume-additive liquid mixture with solvent concentration back-calculated from the volume balance, mole fractions follow molar concentrations; total moles and mass follow from volume times total molar and mass concentrations.

**Statement.** For a liquid given as molar concentrations with a solvent back-calculated from ideal volume additivity, the stored composition and amounts must satisfy the volume balance, give mole fractions proportional to concentrations, and match moles = volume times total concentration and mass = volume times total mass concentration.

$$
\sum_i c_i \frac{M_i}{\rho_i} = 1,\quad x_i = \frac{c_i}{\sum_j c_j},\quad N = 1000\,V\sum_i c_i,\quad m = V \sum_i c_i M_i
$$

**Symbols.** c_i: molar concentration [mol/L]; M_i: molar mass [g/mol]; rho_i: pure liquid density [kg/m^3 = g/L], so M_i/rho_i is the molar volume [L/mol]; x_i: mole fraction [-]; N: liquid amount [mol]; V: liquid volume [m^3]; 1000: L per m^3; m: liquid mass [kg] (sum c_i M_i in g/L = kg/m^3)

**Assumptions.**
- Ideal (volume-additive) liquid mixture using pure-species densities
- The solvent concentration closes the volume balance; any input value at the solvent index is ignored
- Amount is set by whichever of mass, volume or moles is given as positive
- Densities do not depend on temperature (as in the database)

**Code under test.** PharmaPy.Phases.LiquidPhase constructor, updatePhase, __calcComposition, and __set_amounts; solvent concentration conversion is implemented in ThermoPhysicalManager.conc_to_frac.

**Kind** balance_closure; **tolerance** 1e-08 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Felder & Rousseau, Elementary Principles of Chemical Processes (concentration, fraction and density relations for ideal mixtures)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 177
KIND = "balance_closure"
STATEMENT = ("For a liquid given as molar concentrations with a solvent back-calculated from ideal "
             "volume additivity, the stored composition and amounts must satisfy the volume "
             "balance, give mole fractions proportional to concentrations, and match moles = "
             "volume times total concentration and mass = volume times total mass concentration.")
EQUATION = (r"\sum_i c_i \frac{M_i}{\rho_i} = 1,\quad x_i = \frac{c_i}{\sum_j c_j},\quad "
            r"N = 1000\,V\sum_i c_i,\quad m = V \sum_i c_i M_i")
SYMBOLS = ("c_i: molar concentration [mol/L]; M_i: molar mass [g/mol]; rho_i: pure liquid density "
           "[kg/m^3 = g/L], so M_i/rho_i is the molar volume [L/mol]; x_i: mole fraction [-]; "
           "N: liquid amount [mol]; V: liquid volume [m^3]; 1000: L per m^3; m: liquid mass [kg] "
           "(sum c_i M_i in g/L = kg/m^3)")
ASSUMPTIONS = [
    "Ideal (volume-additive) liquid mixture using pure-species densities",
    "The solvent concentration closes the volume balance; any input value at the solvent index is ignored",
    "Amount is set by whichever of mass, volume or moles is given as positive",
    "Densities do not depend on temperature (as in the database)",
]
REFERENCE = "Felder & Rousseau, Elementary Principles of Chemical Processes (concentration, fraction and density relations for ideal mixtures)"
# These are algebraic identities, so the only error is double-precision
# round-off (~1e-14). A wrong solvent index, a tuple unpacking error or a
# unit-factor error gives an O(1) residual.
TOLERANCE = 1e-8


def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import LiquidPhase

    path = "tests/Flowsheet/data/compound_database.json"
    mw = np.array([100.0, 50.0, 150.0, 250.0, 72.107])
    rho = np.array([1230.0, 864.7, 1200.0, 867.1, 887.6])
    v_mol = mw / rho          # L/mol
    s = 4                     # solvent index

    def close(c_in):
        c = np.array(c_in, dtype=float)
        mask = np.ones(5, bool)
        mask[s] = False
        c[s] = (1.0 - np.dot(c[mask], v_mol[mask])) / v_mol[s]
        return c

    res = []

    def rel(a, b):
        return abs(a - b) / max(abs(b), 1e-300)

    def check(ph, c, vol=None, mass=None):
        x_exp = c / c.sum()
        res.append(float(np.max(np.abs(np.asarray(ph.mole_frac) - x_exp))))
        res.append(abs(float(np.dot(c, v_mol)) - 1.0))
        rho_mix = float(np.dot(c, mw))             # kg/m3
        if vol is not None:
            V = vol
            res.append(rel(ph.vol, V))
        else:
            V = mass / rho_mix
            res.append(rel(ph.mass, mass))
            res.append(rel(ph.vol, V))
        res.append(rel(ph.mass, V * rho_mix))
        res.append(rel(ph.moles, 1000.0 * V * c.sum()))
        # mass/mole basis consistency of the stored fractions
        w = np.asarray(ph.mass_frac)
        res.append(float(np.max(np.abs(w - x_exp * mw / np.dot(x_exp, mw)))))

    c1 = np.array([0.3, 0.1, 0.05, 0.02, 0.0])
    ph = LiquidPhase(path, temp=300.0, mole_conc=c1.copy(), vol=0.01,
                     name_solv='solvent', verbose=False)
    check(ph, close(c1), vol=0.01)

    c2 = np.array([0.5, 0.0, 0.2, 0.01, 123.0])   # solvent entry must be ignored
    ph.updatePhase(mole_conc=c2.copy(), vol=0.02)
    cc2 = close(c2)
    check(ph, cc2, vol=0.02)

    ph.updatePhase(mass=5.0)                        # composition retained
    check(ph, cc2, mass=5.0)

    return float(max(res))

```
</details>


## #269: [Phases] Remove shape-factor dependence from number-to-volume distribution fractions

Category: basis · touched: `PharmaPy/Phases.py`


### i269_c1: Liquid mass is the conserved inventory for the tested scalar, one-dimensional phase when no positive amount is supplied; ideal volume-additive mixture density gives the stated amounts and composition.

**Statement.** For a liquid phase built from species mass fractions and a total mass, the stored moles, volume and mole fractions must equal the species-wise sums n=sum(M w_i/MW_i), V=sum(M w_i/rho_i), and an update of temperature or composition without a new amount must conserve the liquid mass.

$$
n = \sum_i \frac{1000\,M w_i}{MW_i},\quad V = \sum_i \frac{M w_i}{\rho_i},\quad x_i = \frac{1000\,M w_i/MW_i}{n},\quad M_{after}=M_{before}
$$

**Symbols.** M: liquid mass [kg]; w_i: mass fraction of species i [-]; MW_i: molar mass [g/mol]; n: total moles [mol]; V: liquid volume [m^3]; rho_i: pure-liquid mass density [kg/m^3]; x_i: mole fraction [-]; 1000: g/kg

**Assumptions.**
- Ideal (volume-additive) liquid mixing with temperature-independent pure densities, as in the database
- Mass is the conserved inventory when no explicit amount is passed to updatePhase
- Single (1-D) composition vector

**Code under test.** LiquidPhase construction from mass, volume, or moles; updatePhase for temperature-only and composition-only updates.

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Felder & Rousseau, Elementary Principles of Chemical Processes (mass/mole conversions, ideal mixing)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 1
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("For a liquid phase built from species mass fractions and a total mass, the stored moles, "
             "volume and mole fractions must equal the species-wise sums n=sum(M w_i/MW_i), "
             "V=sum(M w_i/rho_i), and an update of temperature or composition without a new amount "
             "must conserve the liquid mass.")
EQUATION = r"n = \sum_i \frac{1000\,M w_i}{MW_i},\quad V = \sum_i \frac{M w_i}{\rho_i},\quad x_i = \frac{1000\,M w_i/MW_i}{n},\quad M_{after}=M_{before}"
SYMBOLS = ("M: liquid mass [kg]; w_i: mass fraction of species i [-]; MW_i: molar mass [g/mol]; "
           "n: total moles [mol]; V: liquid volume [m^3]; rho_i: pure-liquid mass density [kg/m^3]; "
           "x_i: mole fraction [-]; 1000: g/kg")
ASSUMPTIONS = ["Ideal (volume-additive) liquid mixing with temperature-independent pure densities, as in the database",
               "Mass is the conserved inventory when no explicit amount is passed to updatePhase",
               "Single (1-D) composition vector"]
REFERENCE = "Felder & Rousseau, Elementary Principles of Chemical Processes (mass/mole conversions, ideal mixing)"
TOLERANCE = 1e-9  # pure algebra in double precision; rounding errors are ~1e-15

def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import LiquidPhase
    path = "tests/Flowsheet/data/compound_database.json"
    mw = np.array([100.0, 50.0, 150.0, 250.0, 72.107])
    rho = np.array([1230.0, 864.7, 1200.0, 867.1, 887.6])

    def rel(a, b):
        a = np.asarray(a, dtype=float); b = np.asarray(b, dtype=float)
        return float(np.max(np.abs(a - b)) / max(np.max(np.abs(b)), 1e-300))

    res = []
    w = np.array([0.1, 0.05, 0.15, 0.2, 0.5])
    M = 2.5
    liq = LiquidPhase(path, temp=300.0, mass=M, mass_frac=w.copy(), verbose=False)
    n_i = 1000 * M * w / mw
    n_exp = n_i.sum()
    V_exp = np.sum(M * w / rho)
    res += [rel(liq.mass, M), rel(liq.moles, n_exp), rel(liq.vol, V_exp),
            rel(liq.mole_frac, n_i / n_exp)]

    # Equivalent specification by volume and by moles must give the same inventory
    liq_v = LiquidPhase(path, temp=300.0, vol=V_exp, mass_frac=w.copy(), verbose=False)
    res += [rel(liq_v.mass, M), rel(liq_v.moles, n_exp)]
    liq_n = LiquidPhase(path, temp=300.0, moles=n_exp, mass_frac=w.copy(), verbose=False)
    res += [rel(liq_n.mass, M), rel(liq_n.vol, V_exp)]

    # Temperature-only update: mass conserved
    liq.updatePhase(temp=330.0)
    res += [rel(liq.mass, M), rel(liq.moles, n_exp), rel(liq.vol, V_exp)]

    # Composition-only update (mole fractions): mass conserved, moles/vol recomputed
    x2 = np.array([0.3, 0.1, 0.1, 0.1, 0.4])
    liq.updatePhase(mole_frac=x2)
    mw_av2 = np.sum(x2 * mw)
    w2 = x2 * mw / mw_av2
    res += [rel(liq.mass, M), rel(liq.moles, 1000 * M / mw_av2),
            rel(liq.vol, np.sum(M * w2 / rho)), rel(liq.mass_frac, w2)]
    return max(res)

```
</details>


### i269_c2: For the ideal-gas vapor model, PV=nRT; species concentrations sum to the total molar and mass densities, and a temperature-only update at fixed pressure conserves moles.

**Statement.** A vapor phase must obey the ideal-gas equation of state PV = nRT with n = 1000 M / sum(y_i MW_i), its species concentrations must sum to the molar and mass densities n/V and M/V, and a temperature-only update must conserve moles.

$$
PV = nRT,\quad n=\frac{1000\,M}{\sum_i y_i MW_i},\quad 1000\sum_i c_i = \frac{n}{V}=\frac{P}{RT},\quad \sum_i \rho_i^{(m)} = \frac{M}{V},\quad n(T_2)=n(T_1)
$$

**Symbols.** P: pressure [Pa]; V: vapor volume [m^3]; n: moles [mol]; R = 8.314462618 J/(mol K); T: temperature [K]; M: vapor mass [kg]; y_i: mole fraction [-]; MW_i: molar mass [g/mol]; c_i: species molar concentration [mol/L]; rho_i^(m): species mass concentration [kg/m^3]; 1000: g/kg or L/m^3

**Assumptions.**
- Ideal-gas vapor
- Uniform single composition (1-D fraction vector)
- Moles are the conserved inventory when only temperature changes (closed system)
- Code uses R = 8.314 instead of CODATA 8.314462618 (5.6e-5 relative), absorbed by the tolerance

**Code under test.** VaporPhase construction from mass, volume, or mass fractions; updatePhase for temperature-only changes; getDensity on mass and mole bases.

**Kind** balance_closure; **tolerance** 0.0002 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (ideal-gas law)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 2
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("A vapor phase must obey the ideal-gas equation of state PV = nRT with n = 1000 M / sum(y_i MW_i), "
             "its species concentrations must sum to the molar and mass densities n/V and M/V, and a "
             "temperature-only update must conserve moles.")
EQUATION = r"PV = nRT,\quad n=\frac{1000\,M}{\sum_i y_i MW_i},\quad 1000\sum_i c_i = \frac{n}{V}=\frac{P}{RT},\quad \sum_i \rho_i^{(m)} = \frac{M}{V},\quad n(T_2)=n(T_1)"
SYMBOLS = ("P: pressure [Pa]; V: vapor volume [m^3]; n: moles [mol]; R = 8.314462618 J/(mol K); T: temperature [K]; "
           "M: vapor mass [kg]; y_i: mole fraction [-]; MW_i: molar mass [g/mol]; c_i: species molar "
           "concentration [mol/L]; rho_i^(m): species mass concentration [kg/m^3]; 1000: g/kg or L/m^3")
ASSUMPTIONS = ["Ideal-gas vapor", "Uniform single composition (1-D fraction vector)",
               "Moles are the conserved inventory when only temperature changes (closed system)",
               "Code uses R = 8.314 instead of CODATA 8.314462618 (5.6e-5 relative), absorbed by the tolerance"]
REFERENCE = "Smith, Van Ness & Abbott, Introduction to Chemical Engineering Thermodynamics (ideal-gas law)"
TOLERANCE = 2e-4  # R rounding (8.314 vs 8.314462618) gives 5.6e-5; unit errors (x1000) or wrong T/P are >> 1e-3

def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import VaporPhase
    path = "tests/Flowsheet/data/compound_database.json"
    mw = np.array([100.0, 50.0, 150.0, 250.0, 72.107])
    R = 8.314462618

    def rel(a, b):
        a = np.asarray(a, dtype=float); b = np.asarray(b, dtype=float)
        return float(np.max(np.abs(a - b)) / max(np.max(np.abs(b)), 1e-300))

    res = []
    y = np.array([0.2, 0.3, 0.1, 0.1, 0.3])
    M, T, P = 0.01, 350.0, 2.0e5
    vap = VaporPhase(path, temp=T, pres=P, mass=M, mole_frac=y.copy(), verbose=False)
    n_exp = 1000 * M / np.sum(y * mw)
    V_exp = n_exp * R * T / P
    res += [rel(vap.moles, n_exp), rel(vap.vol, V_exp), rel(vap.mass, M)]
    res += [rel(np.sum(vap.mole_conc) * 1000, P / (R * T))]
    res += [rel(np.sum(vap.mass_conc), M / V_exp)]
    res += [rel(vap.getDensity(), M / V_exp)]
    res += [rel(vap.getDensity(basis='mole') * 1000, n_exp / V_exp)]
    res += [rel(vap.mass_frac, y * mw / np.sum(y * mw))]

    # Mass-fraction specification gives the same state
    w = y * mw / np.sum(y * mw)
    vap_w = VaporPhase(path, temp=T, pres=P, mass=M, mass_frac=w, verbose=False)
    res += [rel(vap_w.moles, n_exp), rel(vap_w.vol, V_exp), rel(vap_w.mole_frac, y)]

    # Volume specification
    vap_v = VaporPhase(path, temp=T, pres=P, vol=V_exp, mole_frac=y.copy(), verbose=False)
    res += [rel(vap_v.moles, n_exp), rel(vap_v.mass, M)]

    # Temperature-only update: moles conserved, V scales with T
    T2 = 420.0
    vap.updatePhase(temp=T2)
    res += [rel(vap.moles, n_exp), rel(vap.mass, M), rel(vap.vol, n_exp * R * T2 / P),
            rel(np.sum(vap.mole_conc) * 1000, P / (R * T2))]
    return max(res)

```
</details>


### i269_c3: For the tested solid phase, particle volume is k_v times the total-population third moment; mixture density relates solid mass and volume, and mass scaling at fixed composition and distribution scales volume and moles proportionally.

**Statement.** A solid phase built from a total mass and size-bin weights must have a number distribution whose third moment satisfies k_v mu_3 rho_s = M, with consistent volume and moles, and doubling the mass must double its volume and moles.

$$
k_v\,\mu_3\,\rho_s = M,\quad V_s = \frac{M}{\rho_s},\quad \rho_s = \Big(\sum_i \frac{w_i}{\rho_i}\Big)^{-1},\quad n = 1000\,M\sum_i \frac{w_i}{MW_i}
$$

**Symbols.** k_v: volumetric shape factor [-]; mu_3: third moment of the number distribution [m^3]; rho_s: solid mixture density [kg/m^3]; rho_i: pure solid density [kg/m^3]; M: solid mass [kg]; V_s: solid volume [m^3]; w_i: species mass fraction [-]; MW_i: molar mass [g/mol]; n: moles [mol]

**Assumptions.**
- Uniform solid density across size bins (volume-additive species)
- Uniform size grid with zero weight in the end bins, so the trapezoidal third moment equals the bin-sum exactly
- Particle volume = k_v L^3

**Code under test.** SolidPhase construction from mass and bin weights; updatePhase with the stored distribution and with an explicit mass.

**Kind** balance_closure; **tolerance** 1e-09 (relative).

**Your decision** (`results/full-noissue_gate.csv`): keep or drop. Current: _undecided_

**Reference** (unverified; declared by the candidate). Randolph & Larson, Theory of Particulate Processes (moments of the CSD; solid mass = rho k_v mu_3)

<details><summary>Code</summary>

```python
# generated by oracle/propose.py run=full-noissue model=opus
# candidate: 3
ISSUE = 0
KIND = "balance_closure"
STATEMENT = ("A solid phase built from a total mass and size-bin weights must have a number distribution "
             "whose third moment satisfies k_v mu_3 rho_s = M, with consistent volume and moles, "
             "and doubling the mass must double its volume and moles.")
EQUATION = r"k_v\,\mu_3\,\rho_s = M,\quad V_s = \frac{M}{\rho_s},\quad \rho_s = \Big(\sum_i \frac{w_i}{\rho_i}\Big)^{-1},\quad n = 1000\,M\sum_i \frac{w_i}{MW_i}"
SYMBOLS = ("k_v: volumetric shape factor [-]; mu_3: third moment of the number distribution [m^3]; "
           "rho_s: solid mixture density [kg/m^3]; rho_i: pure solid density [kg/m^3]; M: solid mass [kg]; "
           "V_s: solid volume [m^3]; w_i: species mass fraction [-]; MW_i: molar mass [g/mol]; n: moles [mol]")
ASSUMPTIONS = ["Uniform solid density across size bins (volume-additive species)",
               "Uniform size grid with zero weight in the end bins, so the trapezoidal third moment equals the bin-sum exactly",
               "Particle volume = k_v L^3"]
REFERENCE = "Randolph & Larson, Theory of Particulate Processes (moments of the CSD; solid mass = rho k_v mu_3)"
TOLERANCE = 1e-9  # algebraic; with zero-end weights the quadrature is exact up to rounding (~1e-14)

def residual() -> float:
    import numpy as np
    from PharmaPy.Phases import SolidPhase
    path = "tests/Flowsheet/data/compound_database.json"
    mw = np.array([100.0, 50.0, 150.0, 250.0, 72.107])
    rho_i = np.array([1230.0, 864.7, 1200.0, 867.1, 887.6])

    def rel(a, b):
        a = np.asarray(a, dtype=float); b = np.asarray(b, dtype=float)
        return float(np.max(np.abs(a - b)) / max(np.max(np.abs(b)), 1e-300))

    res = []
    w = np.array([0.6, 0.1, 0.1, 0.1, 0.1])
    M = 0.05
    kv = 0.5
    x = np.linspace(10.0, 500.0, 50)  # um, uniform
    weights = np.exp(-((x - 200.0) / 60.0) ** 2)
    weights[0] = 0.0
    weights[-1] = 0.0
    sol = SolidPhase(path, temp=298.15, mass=M, mass_frac=w.copy(),
                     distrib=weights, x_distrib=x, kv=kv)
    rho_s = 1.0 / np.sum(w / rho_i)
    n_exp = 1000 * M * np.sum(w / mw)
    res += [rel(kv * sol.moments[3] * rho_s, M), rel(sol.mass, M),
            rel(sol.vol, M / rho_s), rel(sol.moles, n_exp)]

    # Re-imposing the stored number distribution reproduces the same inventory
    sol.updatePhase(distrib=np.array(sol.distrib, dtype=float))
    res += [rel(sol.mass, M), rel(sol.vol, M / rho_s), rel(sol.moles, n_exp)]

    # Extensive scaling: doubling mass doubles volume and moles
    sol.updatePhase(mass=2 * M)
    res += [rel(sol.vol, 2 * M / rho_s), rel(sol.moles, 2 * n_exp)]
    return max(res)

```
</details>
