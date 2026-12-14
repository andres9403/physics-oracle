# #81: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only. It contains no review verdicts or run results. Nothing was run; this is a static reading.

**Headline:** While a wet cake dries, the model pushes gas through it at the same speed at every node and makes that speed grow as the cake gets drier on average, instead of letting each node's local liquid content hold it back. The vapour source term in the gas composition balance is also inflated when the pores are nearly full of liquid. When the cake is given as one uniform node, the initial state is built without the solid temperature.

**The error:**

$$
u_{g,\text{code}}=\frac{k}{\mu_g}\frac{\Delta P}{L}\,\underbrace{\frac{1}{\bar S}}_{\text{should be }k_{rg}(S_e)},\qquad
\left.\frac{dy_i}{dt}\right|_{\text{source}}=\frac{N_i}{\varepsilon(1-S)\rho_g}\,\underbrace{\frac{1}{1-S}}_{\text{should be }1},\qquad
\mathbf y_{0,k}=[S^0,\mathbf y^0,\mathbf x^0,T_g^0,\underbrace{\ }_{\text{missing }T_c^0}]
$$

```python
dryer.solve_unit(deltaP)            # builds y0, then calls unit_model as the CVode RHS
states.reshape(-1, 3 + num_comp + self.num_volatiles)          # Drying_Model.py:277 (expects 5 groups)
k_ra = (1 - sat_red)**2 * (1 - sat_red**1.4)                   # Drying_Model.py:293 (never used)
# vel_gas = self.k_perm * k_ra * self.dPg_dz / visc_gas        # Drying_Model.py:294
vel_gas = self.dPg_dz/ \
(self.CakePhase.alpha * visc_gas * self.rho_sol * (1 - self.porosity))/ np.mean(satur)  # :295-296 <-- issue: no k_ra, /mean(S)
transfer_gas = dry_rate.T / epsilon_gas / dens_gas / \
    (1 - satur)  # [1/s]                                       # :410-411 <-- issue: extra 1/(1-S)
states_tuple = (satur_init, y_gas_init, x_liq_init, temp_gas_init)  # :549 <-- issue: temp_cond_init missing
```

**Notation:** $u_g$ superficial gas velocity [$\mathrm{m\,s^{-1}}$]; $k=1/(\alpha\rho_s(1-\varepsilon))$ cake permeability [$\mathrm{m^2}$]; $\alpha$ specific cake resistance [$\mathrm{m\,kg^{-1}}$]; $\rho_s$ solid density [$\mathrm{kg\,m^{-3}}$]; $\varepsilon$ porosity [-]; $\mu_g$ gas viscosity [$\mathrm{Pa\,s}$]; $\Delta P/L$ gas pressure gradient over the cake [$\mathrm{Pa\,m^{-1}}$]; $S$ local liquid saturation [-]; $\bar S$ saturation averaged over all nodes [-]; $S_\infty$ irreducible saturation [-]; $S_e=\max(0,(S-S_\infty)/(1-S_\infty))$ effective saturation [-]; $k_{rg}$ gas relative permeability [-]; $y_i$ gas mass fraction [-]; $x_i$ liquid mass fraction of a volatile [-]; $N_i$ evaporation rate per bed volume [$\mathrm{kg\,m^{-3}\,s^{-1}}$]; $\rho_g,\rho_l$ gas and liquid densities [$\mathrm{kg\,m^{-3}}$]; $T_g,T_c$ gas and condensed-phase temperatures [K]; $u_0=k(\Delta P/L)/\mu_g$ single-phase Darcy velocity [$\mathrm{m\,s^{-1}}$].

## TL;DR
- **Context:** `Drying.unit_model` is the right-hand side for the 1-D cake-drying transient (saturation, $y$, $x$, $T_g$, $T_c$ per node). `solve_unit` builds the initial state $\mathbf y_0$.
- **c1:** checks the species balance on both sides of the pore space, with $u_g=0$, on one direct `material_balance` call. The expected value is the input $N_i$. Blind spot: it never checks that $\sum_i dy_i/dt=0$, and it covers only defect 2.
- **c2:** checks the endpoints of the Darcy law: $u_g=0$ at $S=1$ and $u_g=u_0$ at $S\le S_\infty$, node by node, with both balance routines stubbed. The expected value comes from $k,\Delta P/L,\mu$ set in the test. Covers only defect 1, at its endpoints.
- **c3:** checks that the uniform single-node initial state has $N_z(3+N_c+N_v)$ entries in the order $[S,y,x,T_g,T_c]$. The expected value is the inputs themselves. Covers only defect 3, and it is a structural check, not a physical one.
- **Key differences:** c2 and c3 compare against values built outside PharmaPy. c1 compares a combination of PharmaPy outputs with the input $N_i$, and that combination uses the code's own $+y_i\dot S/(1-S)$ correction.
- **Key differences:** the three cover separate defects and do not overlap. None of them runs the coupled transient or the energy-balance use of $u_g$.
- **Main open question:** is c1's per-species gas law, at fixed $\rho_g$ and $u_g=0$, physics or one choice of gas-balance closure?

## The defect in detail
Two-phase Darcy flow says gas moves through a cake in proportion to the local gas relative permeability. That permeability vanishes when the pores are full of liquid and approaches 1 near irreducible saturation. The snapshot computes $k_{rg}$ (`Drying_Model.py:293`) but replaces it with $1/\bar S$, a single scalar over all nodes (`:295-296`). Its trend is reversed: the result equals $u_0$ at $S=1$ and $6.45\,u_0$ at $S=0.155$. In the gas species balance the accumulation coefficient is $\varepsilon(1-S)\rho_g$, and the energy balance uses exactly that (`:438-439`). The source at `:410-411` divides by one more $1-S$, so the error factor is $1/(1-S)$, which vanishes only as $S\to0$. The issue's fix uses the commented form `:294`, drops the trailing `/(1 - satur)`, and adds `temp_cond_init` at `:549`. The developers' actual fix has not been seen.

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | balance closure | bounds | dimensional |
| Law it checks (one line) | per-species gas and liquid accumulation equal $\pm N_i$ | $u_g(S{=}1)=0$, $u_g(S{\le}S_\infty)=u_0$, local | $\dim\mathbf y_0=N_z(3+N_c+N_v)$, values copied |
| PharmaPy code it calls (`file:line`) | `material_balance` `:345-423` directly | `unit_model` `:254-343`, balances stubbed | `solve_unit` `:502-652`, `unit_model` stubbed |
| Setup shortcuts (stubs, attributes set by hand, private methods) | sets `idx_volatiles`, `porosity`, `rho_liq`, `dz` by hand | stubs phases, viscosity, drying rate, both balances | stubs phases, `get_sat_inf`, `unit_model` raises |
| Case (species, state, sizes) | 3 species, $N_z=2$, $S=0.9,0.6$, $u_g=0$ | 3 species, $N_z=3$, $S\in\{1,0.05\}$, mixed | 3 species, $N_z=3$, $S^0=0.9$ (length 1) |
| Where the expected value comes from | input `dry_rate` $N_i$ | $u_0=k\,\Delta P/(L\mu)$ in the test, and 0 | input initial values |
| Numerical conventions the expected value shares with the code | code's $\dot S$ correction form, fixed $\rho_g$ | none beyond $k$ definition | state order $[S,y,x,T_g,T_c]$ |
| Units and basis | mass basis $N_i$, mass fractions | SI, $u$ normalized by $u_0$ | mixed; relative error per entry |
| Tolerance, and the numerical error expected on this path | $10^{-8}$; algebra only, about $10^{-14}$ | $10^{-8}$; algebra only, about $10^{-16}$ | $10^{-9}$; exact copy |
| Does the case reach the term the issue describes? | yes, `:410-411` | yes, `:295-296` | yes, `:549` |

## c1

$$
\varepsilon\rho_g\!\left[(1-S)\frac{dy_i}{dt}-y_i\frac{dS}{dt}\right]=N_i=-\varepsilon\rho_l\!\left[S\frac{dx_i}{dt}+x_i\frac{dS}{dt}\right]
$$

**The idea.** Whatever leaves the liquid by evaporation must show up in the gas held in the same pores.
1. The principle is conservation of species mass at a node with no flow.
2. The gas mass of species $i$ per bed volume is $\varepsilon(1-S)\rho_g y_i$. With $\rho_g$ held fixed, $\tfrac{d}{dt}[\varepsilon(1-S)\rho_g y_i]=\varepsilon\rho_g[(1-S)\dot y_i-y_i\dot S]$. The liquid mass is $\varepsilon S\rho_l x_i$, so $\tfrac{d}{dt}[\varepsilon S\rho_l x_i]=\varepsilon\rho_l[S\dot x_i+x_i\dot S]$. The first equals $+N_i$ and the second equals $-N_i$.
3. Setting $u_g=0$ switches off convection (`:408`). Nitrogen has $N=0$, which tests the non-condensing column. Two saturations, 0.9 and 0.6, give different $1/(1-S)$ factors.
4. The extra $1/(1-S)$ makes the gas side equal $N_i/(1-S)$, so the residual is $N_iS/(1-S)$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?**
  - The liquid side is algebraically identical to `:392-396`, so it holds before and after any fix to `:410-411`.
  - The gas side matches the code's form `:408-415` once `/(1 - satur)` is removed.
  - Summing the gas law over all $i$ gives $-\varepsilon\rho_g\dot S+\varepsilon\rho_g(1-S)\sum_i\dot y_i=\sum N$. The liquid side gives $-\varepsilon\dot S=\sum N/\rho_l$. Together these force $\sum_i\dot y_i\neq0$ unless $\rho_g=\rho_l$, so the fractions drift off a sum of 1.
  - Hand calculation for node 0: $\sum N=0.006$. Gas-mass growth at fixed $\rho_g$ is $\rho_g\sum N/\rho_l=1.1\cdot0.006/800=8.25\times10^{-6}$, against the required 0.006.
  - In the code, $\rho_g$ is recomputed from $P,T,\bar M$ (`:300`) and is not a state. In real runs $u_g\neq0$ (`:295`).
- **Is the expected value independent of the implementation?** The right side is the input `dry_rate`. The left side combines PharmaPy outputs ($\dot y,\dot S,\dot x$). The combination copies the code's choice of $+y_i\dot S/(1-S)$ (`:413`). A closure with total-gas continuity, $\dot y_i\supset(N_i-y_i\sum N)/(\varepsilon_g\rho_g)$, would not satisfy it.
- **Conventions physics does not fix:** grid and upwinding are unused because $u_g=0$ (`SolidLiquidSep.py:55-58`). The test sets `rho_liq` per node ([800, 900]); the code reads `self.rho_liq` per node (`:387`).
- **Units, basis, tolerance:** `dry_rate` is on a mass basis, matching the docstring (`:367-368`). The direct call bypasses the mol→kg conversion (`:322`). Normalization is by $\max N=0.004$. The tolerance of $10^{-8}$ is far above round-off.
- **Could it fail?** Yes. Pre-fix, by hand: node 0, species 2 gives $0.004\cdot0.9/0.1/0.004=9$. Node 1 gives $0.003\cdot1.5/0.004=1.125$. The residual is 9. The liquid-side terms cannot fail on this bug.
- **Open:** whether the expert accepts a per-species law that, at fixed $\rho_g$ with no flow, cannot also keep $\sum y_i=1$ (see Q1).

## c2

$$
u_g(S)=u_0\,k_{rg}(S_e),\qquad k_{rg}(S_e{=}1)=0,\quad k_{rg}(S_e{\le}0)=1,\qquad u_0=\frac{1}{\alpha\rho_s(1-\varepsilon)}\frac{\Delta P/L}{\mu_g}
$$

**The idea.** Gas cannot pass through pores that are full of liquid. Once liquid is down to its irreducible level, gas flows as in a dry cake.
1. The principle is two-phase Darcy flow with a relative permeability that depends only on the local saturation.
2. Brooks–Corey-type $k_{rg}$ satisfies $k_{rg}(1)=0$ and $k_{rg}(0)=1$, and the clamp $S_e=\max(0,\cdot)$ maps $S\le S_\infty$ to 1. So $u_g$ is 0 at $S=1$ and $u_0$ below $S_\infty$, whatever exponent is used.
3. Constant viscosity removes the Wilke-mixing dependence. A zero drying rate and stubbed balances isolate `:288-296`. Case 3, $S=[1,0.1,0.1]$, separates a local law from one based on $\bar S$.
4. The $1/\bar S$ factor gives $u_0$ at $S=1$ and $20u_0$ at $S=0.05$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?**
  - The intended model is the commented form `:294`, with the clamp at `:292` and $k_{rg}$ at `:293`. At $S=1$: $S_e=(1-0.2)/(1-0.2)=1$ exactly, so $k_{rg}=0$. At $S=0.05$: $S_e=0$, so $k_{rg}=1$.
  - The law asserts a local dependence. The snapshot uses $\bar S$ (`:296`).
- **Is the expected value independent of the implementation?** $u_0$ is computed in the test from $\alpha,\rho_s,\varepsilon,\Delta P/L,\mu$. It does not call PharmaPy. Only the endpoint values of $k_{rg}$ are used, not the exponent 1.4.
- **Conventions physics does not fix:** $k=1/(\alpha\rho_s(1-\varepsilon))$ is the code's definition (`:597`). The test sets `k_perm` to the same value and also sets `CakePhase.alpha`, so both `:294` and `:296` see consistent inputs.
- **Units, basis, tolerance:** SI units throughout. By hand, $u_0=1.11\times10^{-13}\cdot10^6/1.8\times10^{-5}=6.17\times10^{-3}\ \mathrm{m\,s^{-1}}$. The residual is normalized by $u_0$, with tolerance $10^{-8}$.
- **Could it fail?** Yes. Pre-fix, by hand:
  - case 1: $\lvert u_0-0\rvert/u_0=1$
  - case 2: $20-1=19$
  - case 3: $\bar S=0.4$, giving $2.5$
  - maximum: 19

  It reaches the code at `:295-296`. Stub plumbing checks out:
  - `material_balance` gets `vel_gas` as positional argument 6 (`:328-330`), which matches `args[6]`.
  - `x_liq[:, -2] = 0` (`:283`) zeroes water but leaves $\rho_l$ finite (`:302`).
- **Open:** intermediate saturations are not checked, so a fix with any $k_{rg}$ shape that has the same endpoints passes. Whether $k_{rg}(S_e\le0)=1$ counts as physics or as a Brooks–Corey normalization is for the expert.

## c3

$$
\dim\mathbf y_0=N_z(3+N_c+N_v),\qquad \mathbf y_{0,k}=[S^0,\mathbf y^0,\mathbf x^0_{\mathrm{vol}},T_g^0,T_c^0]\ \ \forall k
$$

**The idea.** Every node carries one saturation, every gas fraction, every volatile liquid fraction and two temperatures, so the starting vector must too.
1. The principle is consistency between the declared state set (`:145-146`, `:515`) and what the right-hand side reads (`:277-285`).
2. With $N_c=3$ and $N_v=2$ the width per node is 8, so $\mathbf y_0$ has $3\cdot8=24$ entries. Each row should equal the inputs.
3. A length-1 saturation and a 1-D composition force the branch at `:547-552`. Intercepting `unit_model` captures $\mathbf y_0$ before the reshape at `:277` can crash, so the check does not depend on divisibility.
4. Pre-fix, the row width is 7, giving 21 entries, and the residual returns 1.0.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The model has two temperature states (`:145-146`, `:284-285`). The sibling branches include `temp_cond_init` (`:541`, `:565-567`).
- **Is the expected value independent of the implementation?** The row is built from the test's own inputs, with $x$ restricted to indices [0, 2] to match `:509`, `:538`. No PharmaPy output is used.
- **Conventions physics does not fix:** the per-node order $[S,y,x,T_g,T_c]$ is the code's layout (`:262-263`, `:277-285`). A fix that reordered the state would fail the check unless `unit_model` changed with it.
- **Units, basis, tolerance:** relative error per entry, floored at $10^{-12}$. Nitrogen's $x$ is dropped, so no zero denominators. Tolerance $10^{-9}$ for exact copies.
- **Could it fail?** Yes. Pre-fix $\mathbf y_0$ has $3\cdot7=21\neq24$ entries and the check returns 1.0. The stubs reach `:652`:
  - `model` calls `self.unit_model` (`:637`), which is the capture function.
  - `get_sat_inf` is looked up as a module global (`:17`, `:630`), so patching `dm.get_sat_inf` takes effect.
  - The phase stubs supply every attribute read at `:526-627`.
- **Open:**
  - assimulo is not in the snapshot. Whether `Explicit_Problem(...)` (`:638`) calls the RHS at construction could not be verified. If it did, the capture would still fire and raise `_Stop` there.
  - Any other exception before `:652` propagates rather than returning a residual.

## Overlap
- c1 covers only defect 2 (`:410-411`).
- c2 covers only defect 1 (`:295-296`).
- c3 covers only defect 3 (`:549`).

No two candidates check the same term. None exercises `vel_gas` in energy convection (`:464`), the coupled CVode transient, or the multi-node branch `:540-545`. c1 bypasses `unit_model`. c2 bypasses both balances.

## Questions for the expert
1. c1: with $u_g=0$ and fixed $\rho_g$, the per-species gas law forces $\sum_i\dot y_i\neq0$ (node 0: $8.25\times10^{-6}$ against 0.006). Is the law true for the model, or does it encode the code's $+y_i\dot S/(1-S)$ closure (`:413`) rather than physics?
2. c1: would a physically defensible fix that uses total-gas continuity instead of `:413` fail c1? If so, does that make the expected value depend on a convention?
3. c2: is $k_{rg}=1$ at $S\le S_\infty$ (with $k$ from `:597`) a physical requirement or a Brooks–Corey normalization choice? And does checking only the two endpoints plus locality test the claimed law enough?
4. c3: does a check on state-vector size and order count as a physics check under the rubric? Is the $[S,y,x,T_g,T_c]$ order a convention that a fix could legitimately change?
