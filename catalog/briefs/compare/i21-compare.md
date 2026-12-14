# #21: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only; no review verdicts or run results. Not run: static reading.

**Headline:** In the cake dryer, the gas composition balance is tracked in mass fractions, but each solvent's evaporation rate is added to it in moles and never converted to mass. So the gas picks up the wrong amount of each solvent, and the error is worse for lighter solvents.

**The error:**

$$
\frac{\partial w_i}{\partial t}\Big|_{\text{code}} = -\frac{u}{\varepsilon_g}\frac{\partial w_i}{\partial z} + \underbrace{\frac{N_i}{\varepsilon_g\,\rho_g\,(1-S)}}_{\text{should be } N_i M_i/(\varepsilon_g\rho_g)} + \frac{w_i}{1-S}\frac{dS}{dt},\qquad \varepsilon_g=\phi(1-S)
$$

```python
dw_dt = Drying.material_balance(t, S, Tg, Ts, w, x, u, rho_g, N, inputs)[1]
mw_volatiles = self.Liquid_1.mw[self.idx_volatiles] / 1000      # Drying_Model.py:304 (liquid side: kg/mol)
dry_rate_mass = dry_rate[:, self.idx_volatiles] * mw_volatiles   # Drying_Model.py:305
dsat_dt = -sum_dry / dens_liq / self.porosity                    # Drying_Model.py:308
epsilon_gas = self.porosity * (1 - satur)                        # Drying_Model.py:316
convection = -u_gas * dygas_dz / epsilon_gas                     # Drying_Model.py:324
transfer_gas = dry_rate.T / epsilon_gas / dens_gas/ (1 - satur)  # Drying_Model.py:326 <-- issue: molar N_i, no M_i
total_mass_correction = y_gas.T / (1 - satur) * dsat_dt          # Drying_Model.py:328
dygas_dt = convection + transfer_gas + total_mass_correction     # Drying_Model.py:330
```

**Notation:** $w_i$ is the gas mass fraction of species $i$ [–]. $x_i$ is the liquid mass fraction [–]. $S$ is liquid saturation [–]. $\phi$ is cake porosity [–]. $\varepsilon_g=\phi(1-S)$ is the gas volume fraction [–]. $\rho_g$ and $\rho_l$ are the gas and liquid mass densities [$\mathrm{kg\,m^{-3}}$]. $N_i$ is the molar drying rate [$\mathrm{mol\,m^{-3}\,s^{-1}}$]. $M_i$ is the molar mass [$\mathrm{g\,mol^{-1}}$ in candidates c1 and c3; $\mathrm{kg\,mol^{-1}}$ in c2 and the code's liquid side]. $u$ is the gas velocity [$\mathrm{m\,s^{-1}}$]. $z$ is cake height [m]. $t$ is time [s].

## TL;DR
- **Context:** `Drying.material_balance` gives $dS/dt$, $\partial w_i/\partial t$ and $\partial x_i/\partial t$ per node; CVode calls it through `unit_model`.
- **c1:** With no convection and zero solvent in the gas, the ratio of two solvents' $\partial w/\partial t$ should be $N_iM_i/(N_jM_j)$. Expected value is hand algebra. It cannot see a factor shared by all species, such as the extra $(1-S)$.
- **c2:** Per-node gas mass gain $\rho_g(\varepsilon_g\dot w_i-\phi w_i\dot S)$ should equal $N_iM_i$. Expected value is hand algebra. Its target has the same structure as the code's dilution term and assumes constant $\rho_g$.
- **c3:** Metamorphic: change $M_i$ and $N_i$ with $N_iM_i$ held fixed, and all three derivative arrays should be unchanged. Both sides come from PharmaPy. It cannot see the extra $(1-S)$ or the size of the source.
- **Key differences:** c1 and c3 test only how $M_i$ enters, and they hold for several forms of the dilution and total-mass term. c2 pins the full absolute source, including the dilution term's form.
- **Key differences:** None of the three calls `get_drying_rate` or `unit_model`. $N$, $\rho_g$ and $\rho_l$ are set by hand.
- **Main open question:** Is c2's closed-node, constant-$\rho_g$ balance the model being simulated, or one particular choice of the total-mass term?

## The defect in detail
The gas state is a mass fraction. Its time derivative must be in $\mathrm{s^{-1}}$, and the convection term already is. The source term divides a molar rate by a mass density, which gives $\mathrm{mol\,kg^{-1}\,s^{-1}}$. A mass-basis species balance, $\partial(\varepsilon_g\rho_g w_i)/\partial t+\partial(\rho_g u w_i)/\partial z=N_iM_i$, puts the source into $\partial w_i/\partial t$ as $N_iM_i/(\varepsilon_g\rho_g)$. This is the form the issue quotes.

The code also divides by $(1-S)$ a second time, on top of the $(1-S)$ already inside $\varepsilon_g$ (`Drying_Model.py:316`, `:326`). The issue does not mention this. With no total-gas-continuity term, the coded source divided by the mass-basis source is $1/(M_i[\mathrm{kg/mol}](1-S))$. This ratio depends on the species, so the two sources never agree for real molar masses. The error vanishes only when $N_i=0$, i.e. for the non-condensing species or when nothing evaporates.

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | dimensional (ratio) | balance closure | metamorphic |
| Law it checks (one line) | $\dot w_0/\dot w_2=N_0M_0/(N_2M_2)$ | $\rho_g(\varepsilon_g\dot w_i-\phi w_i\dot S)=N_iM_i$ | outputs invariant if $N_iM_i$ fixed |
| PharmaPy code it calls (`file:line`) | `Drying.__init__` :34, `material_balance` :291 | same | same, twice |
| Setup shortcuts (stubs, attributes set by hand, private methods) | `SimpleNamespace` phases; `idx_volatiles`, `rho_liq`, `dz`, `porosity` set by hand | same | same |
| Case (species, state, sizes) | water, N₂, ethanol; 2 nodes; $w_{vol}=0$, $u=0$ | same species; $w_{vol}\neq0$, $S=0.6,0.3$, $u=0$ | same species; $S=0.6,0.8$; $M_B=(36,28,23)$ |
| Where the expected value comes from | hand ratio of $N_iM_i$ | hand $N_iM_i$ and hand $\dot S$ | PharmaPy output with other $(M,N)$ |
| Numerical conventions the expected value shares with the code | none on the volatile path tested | dilution term $w_i\dot S/(1-S)$; no $-w_i\sum N_jM_j$ | none (the upwind term is zero because $u=0$) |
| Units and basis | $M$ in g/mol, cancels in ratio | $M$ in kg/mol, $\mathrm{kg\,m^{-3}\,s^{-1}}$ | $M$ in g/mol, both sides the same |
| Tolerance, and the numerical error expected on this path | $10^{-8}$; algebraic only, round-off $\sim10^{-15}$ | $10^{-8}$; round-off only | $10^{-8}$; round-off only |
| Does the case reach the term the issue describes? | yes, `:326` alone on volatiles | yes, `:326` plus `:328` | yes, `:326` (and `:305` via $NM$) |

## c1

$$
\frac{\partial w_i/\partial t}{\partial w_j/\partial t}\Big|_{u=0,\;w_i=w_j=0}=\frac{N_iM_i}{N_jM_j}
$$

**The idea.**
1. Principle: in a mass-basis species balance, each species enters the gas as a mass flux, $N_iM_i$.
2. Derivation: $\partial w_i/\partial t = N_iM_i/(\varepsilon_g\rho_g)+(\text{terms}\propto w_i)+(\text{convection}\propto u)$. With $u=0$ and $w_i=0$, only the first term is left. $\varepsilon_g\rho_g$ is the same for every species in a node, so it cancels in the ratio.
3. Case: $u=0$ switches off convection (`:324`). $w_{\text{water}}=w_{\text{EtOH}}=0$ switches off `:328` for those species. The only species in the gas is nitrogen ($w=1$), which is not checked.
4. Defect: as coded, the ratio is $N_0/N_2$ (no $M$), so it differs by $M_2/M_0$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The state is a mass fraction (`:441`) and the liquid side uses $N_iM_i$ (`:305`). At $w_i=0$, the ratio is the same whether or not the extra $(1-S)$ stays, and whether or not a textbook term $-w_i\sum_jN_jM_j/(\varepsilon_g\rho_g)$ is present, because that term also vanishes. The ratio would change if the fix moved the whole gas balance to a molar basis, which the issue offers as an alternative. That would also change the state basis at `:441`.
- **Is the expected value independent of the implementation?** Yes. It is `dry_rate*mw` arithmetic on the inputs and calls no PharmaPy code.
- **Conventions physics does not fix:** None on the checked path. Species order (water, N₂, ethanol) is set by the candidate itself and matches `idx_volatiles=[0,2]`.
- **Units, basis, tolerance:** The units of $M$ cancel. Tolerance $10^{-8}$ relative, on a closed-form path.
- **Could it fail?** By hand, pre-fix: node 0 gives $2/4=0.5$ coded against $36/184=0.19565$ expected, a relative gap of $46/18-1=1.556$. Node 1 gives $0.6$ against $54/230=0.2348$, also $1.556$. The residual is about $1.56\gg10^{-8}$.
- **Open:** The module imports `assimulo` and `matplotlib` at load time (`:9`-`:11`); whether the import succeeds is not settled. Nothing checks the absolute size of the source or the nitrogen row.

## c2

$$
\rho_g\Big(\varepsilon_g\frac{\partial w_i}{\partial t}-\phi\,w_i\frac{dS}{dt}\Big)=N_iM_i,\qquad \frac{dS}{dt}=-\frac{\sum_jN_jM_j}{\phi\,\rho_l}
$$

**The idea.**
1. Principle: conservation of species mass between the liquid and the gas in a node with no gas flow.
2. Derivation: Write the gas mass of species $i$ per bed volume as $\varepsilon_g\rho_g w_i$. With $\rho_g$ held constant, $d(\varepsilon_g\rho_g w_i)/dt=\rho_g(\varepsilon_g\dot w_i+w_i\dot\varepsilon_g)$, and $\dot\varepsilon_g=-\phi\dot S$. Set this equal to the mass evaporated, $N_iM_i$. Take $\dot S$ from the liquid-side mass balance.
3. Case: $u=0$ closes each node. Nonzero $w_i$ makes the dilution term matter. Nitrogen ($N=0$) must not accumulate. Two saturations, 0.6 and 0.3, make the extra $(1-S)$ visible.
4. Defect: the gain computed from the code equals $N_i/(1-S)$ instead of $N_iM_i$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** Solving the relation for $\dot w_i$ gives $N_iM_i/(\varepsilon_g\rho_g)+w_i\dot S/(1-S)$. That is the code's `:328` term with the issue's mass-basis source. Two facts bear on whether the law holds:
  - Summed over species, the relation gives $\sum_i\dot w_i=\frac{\sum_jN_jM_j}{\varepsilon_g}\big(\frac1{\rho_g}-\frac1{\rho_l}\big)\neq0$. Node 0 by hand: $\frac{0.22}{0.24}(0.8333-0.00125)=0.763\ \mathrm{s^{-1}}$. So the mass fractions do not stay summed to 1. Constant $\rho_g$ plus a closed node plus mass conservation are not mutually consistent unless the gas density rises or gas leaves the node.
  - The textbook form with total gas continuity, $\dot w_i=(N_iM_i-w_i\sum_jN_jM_j)/(\varepsilon_g\rho_g)$, would not satisfy c2: the nitrogen row would give $-w_{N_2}\sum NM(1-\rho_g/\rho_l)\neq0$. The snapshot has no such term; the brief already flags this.
- **Is the expected value independent of the implementation?** $N_iM_i$ and $\dot S$ are recomputed by hand and do not use the code's $\dot S$. The structure of the dilution term on the left, however, is the code's (`:328`).
- **Conventions physics does not fix:** No grid or quadrature. The modelling choice of the total-mass term is shared with the code (see above).
- **Units, basis, tolerance:** $M$ in kg/mol, matching `:304`, so both sides are in $\mathrm{kg\,m^{-3}\,s^{-1}}$. Each species' residual is scaled by the largest mass rate in its node. Tolerance $10^{-8}$.
- **Could it fail?** By hand, pre-fix, the gain is $N_i/(1-S)$. Node 0, ethanol: $(10-0.184)/0.184\approx53.3$. Node 1, ethanol: $(7.143-0.23)/0.23\approx30.1$. Nitrogen gives 0. Worst is about 53. A fix that keeps the extra $(1-S)$ would also fail, as would a fix that adds the $-w_i\sum NM$ term.
- **Open:** whether the model intends to neglect total gas continuity; whether the assumption of constant $\rho_g$ in time is part of the model (`rho_gas` is recomputed each call at `:248`). The same import question as c1.

## c3

$$
N_i^BM_i^B=N_i^AM_i^A\ \forall i\ \Rightarrow\ \Big(\tfrac{dS}{dt},\tfrac{\partial w_i}{\partial t},\tfrac{\partial x_i}{\partial t}\Big)^B=\Big(\tfrac{dS}{dt},\tfrac{\partial w_i}{\partial t},\tfrac{\partial x_i}{\partial t}\Big)^A
$$

**The idea.**
1. Principle: a balance written entirely on a mass basis can depend on evaporation only through the mass flux $n_i=M_iN_i$.
2. Derivation: every state (`:441`, `:442`) is mass based. If $M_i$ enters only as $N_iM_i$, the right-hand sides are functions of $(N_iM_i)$, so swapping $(M,N)$ pairs with the same product leaves them unchanged.
3. Case: densities, $S$, compositions and $u=0$ are identical in both runs. Nitrogen keeps $M=28$ and $N=0$. $M_B=(36,28,23)$ gives $N_B=[1,0,8],[1.5,0,10]$; for example $2\cdot18/36=1$ and $4\cdot46/23=8$.
4. Defect: the liquid outputs (`:305`-`:312`) are invariant, but `:326` uses bare $N_i$, so the gas outputs change.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** Within `material_balance`, molar mass enters only at `:304` (`Liquid_1.mw`). $\rho_g$ is passed in as an argument (`:292`), so the candidate controls it. `Vapor_1.mw` is not used in this function; c3 sets it equal to `Liquid_1.mw` anyway. The relation holds for any mass-basis source, with or without the extra $(1-S)$ or a $-w_i\sum NM$ term.
- **Is the expected value independent of the implementation?** No. Both sides are PharmaPy outputs, so this is a metamorphic relation between two runs.
- **Conventions physics does not fix:** none. Upwinding (`SolidLiquidSep.py:55`) contributes zero because $u=0$.
- **Units, basis, tolerance:** The basis is the same on both sides. The residual for each output array is scaled by that array's max in run A. Tolerance $10^{-8}$.
- **Could it fail?** By hand, pre-fix, node 1: $\varepsilon_g\rho_g(1-S)=0.08\cdot1.15\cdot0.2=0.0184$. Ethanol: $\dot w^A\approx5/0.0184=271.7$ and $\dot w^B-\dot w^A=(10-5)/0.0184=271.7$. The residual is about 1.0. $dS/dt$ and $\partial x/\partial t$ give 0.
- **Open:** It cannot see the absolute size of the source, the extra $(1-S)$, or the dilution term's form. $M_B$ is not physical (water at 36), which the expert may or may not consider relevant to a metamorphic relation. Same import question as c1.

## Overlap
- c1 and c3 both test only how molar mass enters the gas source. Both are blind to the extra $(1-S)$ and to the form of the total-mass term. c1 compares against a closed-form value. c3 compares two code runs, and it also covers $dS/dt$ and $\partial x/\partial t$, which c1 ignores.
- Only c2 checks the absolute size of the source, the nitrogen row, and the extra $(1-S)$. It is also the only one whose target encodes the code's dilution term `:328`.
- None of them exercises `get_drying_rate` (`:203`), the $\rho_g$ formula (`:247`-`:248`), `unit_model`, or convection with $u\neq0$.

## Questions for the expert
1. c2: Does the simulated model treat each node as closed, with $\rho_g$ constant and no total-gas-continuity term? Or is the $w_i\dot S/(1-S)$ form at `:328` one of several admissible choices, so that c2's target copies it?
2. c2: Given that its relation makes $\sum_i\dot w_i\neq0$, does the law as stated hold for the model?
3. c1 and c2: Is the extra $(1-S)$ at `:326` part of the defect? c2 fails if it is kept; c1 and c3 do not.
4. c1 and c3: The issue allows a fix that moves the gas balance to a molar basis. Does a fix that changes the state basis count as "a correct patch" for these two?
5. c3: Is invariance under a non-physical swap of molar masses an acceptable metamorphic relation, given that it tests only where $M_i$ enters?
6. All: Is it acceptable to call `material_balance` directly with attributes set by hand (`idx_volatiles`, `rho_liq`, `dz`) as "exercising the code it claims to"?
