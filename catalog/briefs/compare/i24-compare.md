# #24: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only; no review verdicts or run results. Not run: static reading.

**Headline:** When solvent evaporates from the wet filter cake, the dryer model takes twice the latent heat of the evaporated solvent out of the cake (solid plus liquid). The cake therefore cools at twice the textbook rate for a given drying rate.

**The error:**

$$
C_c\,\frac{dT_s}{dt}=h\,a_V\,(T_g-T_s)-\underbrace{2}_{\text{should be }1}\sum_{i\in\text{vol}}\dot m_i\,\lambda_i(T_s)-q_{\text{loss}},\qquad C_c=(1-\varepsilon)\rho_s c_{p,s}+\varepsilon S\rho_l c_{p,l}
$$

```python
_, dTcond_dt = dryer.energy_balance(t, T_g, T_s, S, y_gas, x_liq, u_gas, rho_gas, dry_rate, inputs)
latent_heat = self.Vapor_1.getHeatVaporization(temp_sol, basis='mass')  # Drying_Model.py:542  [J/kg]
heat_transf = self.h_T_j * self.a_V * (temp_gas - temp_sol)            # Drying_Model.py:553
heat_loss_cond = np.zeros_like(temp_sol)                               # Drying_Model.py:568
drying_terms = (
    dry_rate[:, self.idx_volatiles] * latent_heat * 2                  # Drying_Model.py:570  <-- issue: latent heat counted twice
).sum(axis=1)
denom_cond = self.rho_sol * (1 - self.porosity) * self.cp_sol + \
    self.porosity * satur * cpl_mix * dens_liq                         # Drying_Model.py:572-573
dTcond_dt = (-drying_terms + heat_transf - heat_loss_cond) / denom_cond  # Drying_Model.py:575
return [dTg_dt, dTcond_dt]                                             # Drying_Model.py:587
```

**Notation:** $T_s$ condensed-phase (solid + liquid) temperature [K]; $T_g$ gas temperature [K]; $t$ time [s]; $h$ gas-to-cake heat-transfer coefficient [$\mathrm{W\,m^{-2}\,K^{-1}}$]; $a_V$ specific interfacial area [$\mathrm{m^2\,m^{-3}}$]; $\dot m_i$ mass drying rate of volatile $i$ per bed volume [$\mathrm{kg\,m^{-3}\,s^{-1}}$]; $\lambda_i$ mass latent heat of vaporization of $i$ [$\mathrm{J\,kg^{-1}}$]; $C_c$ condensed-phase heat capacity per bed volume [$\mathrm{J\,m^{-3}\,K^{-1}}$]; $\varepsilon$ porosity [-]; $S$ liquid saturation [-]; $\rho_s,\rho_l$ solid and liquid densities [$\mathrm{kg\,m^{-3}}$]; $c_{p,s},c_{p,l}$ solid and liquid mass heat capacities [$\mathrm{J\,kg^{-1}\,K^{-1}}$]; $q_{\text{loss}}$ heat-loss term [$\mathrm{W\,m^{-3}}$]; $Q_{\text{ev}}=\sum_i\dot m_i\lambda_i$ evaporative power [$\mathrm{W\,m^{-3}}$].

## TL;DR
- **Context:** `Drying.energy_balance` gives $dT_g/dt$ and $dT_s/dt$ per node for the filter-dryer cake model and is called from `Drying.unit_model`.
- **c1:** checks the wet-bulb balance: if $h a_V(T_g-T_s)=Q_{\text{ev}}$, then $dT_s/dt=0$. It uses $C_c$ only through a ratio of two runs. $Q_{\text{ev}}$ comes from stub inputs. Blind spot: the stubbed $\lambda$ ignores $T_s$.
- **c2:** checks that with $h=0$, $C_c\,dT_s/dt=-Q_{\text{ev}}$. It writes out $C_c$ again in the test, using the same formula as the code. Blind spot: it shares the $C_c$ mixing rule with the code.
- **c3:** same relation as c2, but the right-hand side is rebuilt as $\sum_i\lambda_i$ times the liquid-loss rate from `material_balance`. Algebraically that loss rate equals $\dot m_i$.
- **Key differences:** c1 cancels $C_c$ and adds a heat-transfer term. c2 and c3 test the absolute capacity-weighted rate. c3 also ties the energy balance to the code's own mass balance.
- **Coverage:** all three bypass `unit_model`, the real `getHeatVaporization`, `getCp` and the drying-rate law. Each is a single RHS evaluation with stubbed phases.
- **Main open question:** whether checking one RHS evaluation with stubbed thermo counts as "exercising the code it claims to" for this defect.

## The defect in detail
Evaporating a mass flux $\dot m_i$ takes $\dot m_i\lambda_i$ of enthalpy out of the liquid, once. `getHeatVaporization` already returns the full Watson-corrected latent heat on a mass basis (`PharmaPy/Phases.py:641-655`), so the extra `* 2` at `Drying_Model.py:570` doubles the sink. The issue and the textbook balance both give $C_c\,dT_s/dt=h a_V(T_g-T_s)-\sum_i\dot m_i\lambda_i-q_{\text{loss}}$. The error disappears only when no volatile is evaporating ($\dot m_i=0$). The snapshot's own docstring calls the factor a "legacy latent-heat factor" left unchanged (`Drying_Model.py:521-523`). The existing test expects the doubled value (`tests/test_drying_energy_rate_basis.py:120-126`).

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | balance closure (ratio of two RHS calls) | balance closure (absolute) | balance closure coupled to mass balance |
| Law it checks (one line) | $h a_V\Delta T=Q_{\text{ev}}\Rightarrow dT_s/dt=0$ | $C_c\,dT_s/dt=-Q_{\text{ev}}$ at $h=0$ | $C_c\,dT_s/dt=-\sum_i\lambda_i\cdot$(liquid loss of $i$) |
| PharmaPy code it calls (`file:line`) | `energy_balance` `Drying_Model.py:475-587`, twice | `energy_balance` once | `material_balance` `:384-473` + `energy_balance` |
| Setup shortcuts (stubs, attributes set by hand, private methods) | assimulo stubbed; `Liquid_1`/`Vapor_1` `SimpleNamespace`; attributes set by hand | same | same |
| Case (species, state, sizes) | 3 nodes; ethanol, N$_2$, water; vol $=[0,2]$ | same values as c1 | 3 nodes; different $\varepsilon,S,x,\dot m$ |
| Where the expected value comes from | $Q_{\text{ev}}$ from stub $\lambda$ and given $\dot m$ | $C_c$ and $Q_{\text{ev}}$ written out in the test | $C_c$ written out; loss rate from `material_balance` |
| Numerical conventions the expected value shares with the code | none; $C_c$ cancels | $C_c$ mixing rule `:572-573` | $C_c$ mixing rule; constant $\rho_l$ as in `:441-445` |
| Units and basis | mass basis throughout; $\mathrm{W\,m^{-3}}$ | mass basis; $\mathrm{W\,m^{-3}}$ | mass basis; $\mathrm{W\,m^{-3}}$ |
| Tolerance, and the numerical error expected on this path | $10^{-6}$; round-off $\sim10^{-13}$ | $10^{-6}$; round-off $\sim10^{-15}$ | $10^{-6}$; round-off $\sim10^{-15}$ |
| Does the case reach the term the issue describes? | yes, `:570` with $\dot m\neq0$ | yes | yes |

## c1

$$
h\,a_V\,(T_g-T_s)=\sum_{i\in\text{vol}}\dot m_i\lambda_i\;\Longrightarrow\;\frac{dT_s}{dt}=0,\qquad r=\max_{\text{nodes}}\frac{\lvert dT_s/dt\rvert_{B}}{\lvert dT_s/dt\rvert_{A}}
$$

**The idea.**
1. Principle: steady wet-bulb condition. The cake temperature is stationary when the heat convected in equals the latent heat carried out by evaporation.
2. Derivation: start from the condensed balance with $q_{\text{loss}}=0$. Set $T_g=T_s+Q_{\text{ev}}/(h a_V)$ (run B), so the right-hand side is $Q_{\text{ev}}-Q_{\text{ev}}=0$. Normalize by run A ($h=0$), where $C_c\,dT_s/dt=-Q_{\text{ev}}$. $C_c$ cancels in the ratio.
3. Case design: run A switches off heat transfer, which gives the evaporative-only scale. In run B the gas temperature is chosen to balance $Q_{\text{ev}}$ exactly. Nitrogen has $\dot m=0$, so it does not enter the latent sum.
4. Defect: with the factor 2, run B is left with a net sink of $-Q_{\text{ev}}$ and run A has $-2Q_{\text{ev}}$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The code's condensed balance is $(-\text{drying} + h a_V(T_g-T_s) - 0)/C_c$ (`Drying_Model.py:553, 568-575`). $\lambda$ depends only on $T_s$ (`:542`), and $T_s$ is the same in A and B. $C_c$ does not depend on $T_g$ (`:572-573`). Sensible heat of the vapour enters only the gas balance (`:551, 563`), which matches the candidate's assumption that it is neglected.
- **Is the expected value independent of the implementation?** The target is $0$. $Q_{\text{ev}}$ is computed in the test from the stub $\lambda=[0.85,2.26]\times10^6$ and the given $\dot m$, without calling PharmaPy. The only PharmaPy output used for scaling is run A's $dT_s/dt$.
- **Conventions physics does not fix:** none that I could identify. Stub column order $[\lambda_0,\lambda_2]$ matches `idx_volatiles=[0,2]`. The real `getHeatVaporization` also returns only the subcritical columns in species order (`Phases.py:633, 653`).
- **Units, basis, tolerance.** Mass basis on both sides. By hand, $Q_{\text{ev}}$ for node 1 is $10^{-3}\cdot0.85\times10^6+2\times10^{-3}\cdot2.26\times10^6=850+4520=5370\ \mathrm{W\,m^{-3}}$. Nodes 2 and 3 give $425+2260=2685$ and $1700+678=2378$. With $h a_V=10^4$, the offsets are $\Delta T=0.537,\,0.2685,\,0.2378$ K. The round-off from forming $(T_s+\Delta T)-T_s$ at $T\approx300$ K is about $300\epsilon/0.24\approx10^{-13}$ relative, far below $10^{-6}$.
- **Could it fail?** With the code as written, run A gives $-2Q/C_c$ and run B gives $(Q-2Q)/C_c=-Q/C_c$, so $r=0.5$, not the $1$ stated in the candidate's comment. With the factor removed, $r\approx0$.
- **Open:**
  - The stub ignores $T_s$, so the Watson evaluation (`Phases.py:641`) is not exercised.
  - I did not confirm statically that the import chain under the assimulo stub succeeds (`Drying_Model.py:9-25`). The stub covers `CVode`, `Explicit_Problem` and `TerminateSimulation`, which `SolidLiquidSep.py:25-27` also needs.
  - `high_resolution_fvm` on 3-node arrays (`SolidLiquidSep.py:35-52`) only affects $dT_g/dt$.

## c2

$$
\left[(1-\varepsilon)\rho_s c_{p,s}+\varepsilon S\rho_l c_{p,l}\right]\frac{dT_s}{dt}=-\sum_{i\in\text{vol}}\dot m_i\lambda_i\qquad(h=0,\ q_{\text{loss}}=0)
$$

**The idea.**
1. Principle: enthalpy balance on the condensed phase. With no heat input, the only enthalpy loss is the latent heat of the evaporated mass.
2. Derivation: drop $h a_V(T_g-T_s)$ and $q_{\text{loss}}$ from the condensed balance. The sensible enthalpy change of solid plus liquid, $C_c\,dT_s/dt$, then equals $-Q_{\text{ev}}$. The residual is $\lvert C_c\,dT_s/dt+Q_{\text{ev}}\rvert/Q_{\text{ev}}$.
3. Case design: `h_T_j = 0` switches off convection. $u_g=0$ and the gas-side terms do not enter $dT_s/dt$. Nitrogen is non-volatile with $\dot m=0$.
4. Defect: the code gives $C_c\,dT_s/dt=-2Q_{\text{ev}}$, so the residual is exactly $1$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** Yes for the code's balance form (`Drying_Model.py:568-575`) with `h_T_j = 0` and zero heat loss (`:568`). The single-temperature and volume-weighted capacity assumptions are the code's model (`:572-573`).
- **Is the expected value independent of the implementation?** $Q_{\text{ev}}$ is computed from stub inputs without PharmaPy. $C_c$ is rebuilt in the test as `(1-eps_p)*rho_s*cp_s + eps_p*satur*rho_l*cp_l`. That is term-for-term the code's `denom_cond` (`:572-573`), with `cpl_mix` given by the stub and `dens_liq = self.rho_liq` set by hand (`:567`).
- **Conventions physics does not fix:** the capacity mixing rule is a modeling choice, not a numerical scheme, and the test copies it. A patch that changed $C_c$ (for example, adding vapor holdup or using a different $\rho_l$ basis) would shift the residual even if the latent term were fixed. The expert should decide whether this counts as a "convention".
- **Units, basis, tolerance.** $C_c$ is in $\mathrm{J\,m^{-3}\,K^{-1}}$ and $Q_{\text{ev}}$ in $\mathrm{W\,m^{-3}}$. There is no subtraction with cancellation, so round-off is $\sim10^{-15}$ against a tolerance of $10^{-6}$.
- **Could it fail?** Yes. Residual $=1$ with the code as written and $\approx0$ with the factor removed. $Q_{\text{ev}}$ per node is the same as in c1 (5370, 2685, 2378 $\mathrm{W\,m^{-3}}$).
- **Open:** same stub and import caveats as c1. $\lambda$'s temperature dependence and the real `getCp` mixing are not exercised.

## c3

$$
C_c\frac{dT_s}{dt}=-\sum_{i\in\text{vol}}\lambda_i\left[-\varepsilon\rho_l\left(S\frac{dx_i}{dt}+x_i\frac{dS}{dt}\right)\right],\qquad h=0
$$

where $x_i$ is the liquid mass fraction of volatile $i$ [-].

**The idea.**
1. Principle: coupled mass and energy conservation. Every kg of liquid that the mass balance removes from the cake must carry its latent heat out of the condensed phase.
2. Derivation, in three steps:
   - The liquid inventory of $i$ per bed volume is $\varepsilon S\rho_l x_i$, with $\rho_l$ frozen over the step.
   - Its loss rate is $-\varepsilon\rho_l(S\dot x_i+x_i\dot S)$.
   - The energy balance should equal $-\sum_i\lambda_i\cdot$ that loss rate.
3. Case design: `h_T_j = 0` isolates evaporative cooling. Using compositions $x$ that differ by node and $\dot m$ for both volatiles exercises the composition term $S\dot x_i$ as well as $\dot S$.
4. Defect: the energy side gives $-2Q_{\text{ev}}$ while the mass side gives $Q_{\text{ev}}$, so the residual is $1$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The code's mass balance is $\dot S=-\sum\dot m/(\rho_l\varepsilon)$ and $\dot x_i=-\frac1S(\dot m_i/(\rho_l\varepsilon)+x_i\dot S)$ (`Drying_Model.py:438-445`). By hand, $S\dot x_i+x_i\dot S=-\dot m_i/(\rho_l\varepsilon)$, so the loss rate is exactly $\dot m_i$. The right-hand side therefore reduces algebraically to c2's $Q_{\text{ev}}$. This holds for any $x$, because $\rho_l$ is treated as constant in both the code and the candidate.
- **Is the expected value independent of the implementation?** No. The right-hand side is built from `material_balance` outputs (`:473`), which are PharmaPy code, but a different function from the one under test. This is a relation between two PharmaPy outputs, not a value computed from first principles. $C_c$ is rebuilt with the same formula as `:572-573`.
- **Conventions physics does not fix:** the $C_c$ mixing rule, as in c2. The frozen-$\rho_l$ form of the inventory derivative is the same as the code's (`:441-445`). `material_balance` clamps $S$ in place (`:430-431`), but on a copy and with $S\in[0.45,0.7]$, so it has no effect.
- **Units, basis, tolerance.** $\varepsilon\rho_l\dot x$ is in $\mathrm{kg\,m^{-3}\,s^{-1}}$ and times $\lambda$ gives $\mathrm{W\,m^{-3}}$. For node 1, by hand: $\dot S$-scale $=1.9\times10^{-3}/(790\cdot0.35)\approx6.87\times10^{-6}$; $\dot m_0/(\rho_l\varepsilon)\approx5.42\times10^{-6}$; $x_0\dot S\approx2.06\times10^{-6}$. These are comparable magnitudes, so there is no catastrophic cancellation; round-off is $\sim10^{-15}$ against a tolerance of $10^{-6}$.
- **Could it fail?** Yes. Residual $=1$ with the code as written and $\approx0$ with the factor removed. It would also fail if `material_balance` and the latent sink disagreed on which columns are volatile (both use `idx_volatiles`, `:438, 570`).
- **Signatures:** `material_balance(time, satur, temp_gas, temp_sol, y_gas, x_liq, u_gas, dens_gas, dry_rate, inputs)` (`:384-385`) matches the call. The unpacking `dS, _, dx` matches `[dsat_dt, dygas_dt.T, dxliq_dt.T]` (`:473`).
- **Open:**
  - Whether the expert treats routing through `material_balance` as adding coverage or as just re-expressing $\dot m_i$.
  - The same stub and import caveats as c1/c2. `upwind_fvm` (`SolidLiquidSep.py:55-58`) is now also on the path, but $u_g=0$.

## Overlap
- c2 and c3 test the same absolute relation, $C_c\,dT_s/dt=-Q_{\text{ev}}$ at $h=0$. Both copy $C_c$ from `:572-573`. c3's right-hand side reduces algebraically to c2's. What c3 adds is a check that `material_balance` and `energy_balance` agree on the volatile set and that the mass-loss rate is $\dot m_i$.
- c1 is the only one where $C_c$ cancels, and the only one that exercises the heat-transfer term `:553` against the latent term. It tests the balance between the two terms rather than an absolute rate.
- None of the three exercises:
  - the real `getHeatVaporization` (`Phases.py:623-657`), including its shape rules;
  - `unit_model`'s conversion from molar to mass rate and the limiter (`Drying_Model.py:360-365`);
  - the in-place `x_liq[:, -2] = 0` (`:328`);
  - an integrated run of the kind the issue suggests.

## Questions for the expert
1. c1: the comment says the doubled latent heat gives a residual of $1$, but by hand it is $0.5$. Does this misstatement affect your reading, given that $0.5\gg10^{-6}$ still separates the two cases?
2. c2, c3: the test rebuilds $C_c$ term-for-term from `Drying_Model.py:572-573`. Do you count that mixing rule as model physics or as a convention the code happens to share?
3. c3: the right-hand side is a PharmaPy output (`material_balance`) that reduces exactly to $\dot m_i$. Do you count this as a metamorphic relation between two code paths, or as a re-expression of c2's input?
4. All: the stubs fix $\lambda$ independent of $T_s$ and bypass `unit_model`. Is checking a single RHS evaluation with stubbed thermo enough to say each "exercises the code it claims to" for the issue's term at `:570`?
5. All: the issue suggests an integrated enthalpy check over time. Does checking the instantaneous rate instead change what you require of these candidates?
