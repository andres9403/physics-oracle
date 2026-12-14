# #47: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only; no review verdicts or run results. Not run: static reading.

**Headline:** When the kinetics are set up on a mass-fraction basis, the continuous (MSMPR) crystallizer divides its dissolved-species rates by the liquid density before returning them. The integrator still stores those species as concentrations in kg per cubic metre, so the liquid composition moves about a thousand times too slowly. Batch and semibatch contain the same division, but it acts on a discarded copy and never reaches their output.

**The error:** what MSMPR returns for the composition block when `basis='mass_frac'`:

$$
\left.\frac{dc_i}{dt}\right|_{\text{returned}}=\underbrace{\frac{1}{\rho_L}}_{\text{should be }1}\cdot\frac{1}{\phi}\Big[\tau^{-1}\big(\phi_{in}c_{in,i}-\phi\,c_i\big)-R\big(\delta_{iA}-c_i/\rho_L\big)\Big]
$$

```python
dmat, R = unit.material_balances(t, None, u_in, rhos, mu_n, distrib, c, T, None, V, phi_in)
# PharmaPy/Crystallizers.py:3024
flow_term = tau_inv * (input_conc*phi_in[0] - mass_conc*phi)
# PharmaPy/Crystallizers.py:3025
transf_term = transf * (self.kron_jtg - mass_conc / rho_liq)
# PharmaPy/Crystallizers.py:3026
dcomp_dt = 1 / phi * (flow_term - transf_term)
# PharmaPy/Crystallizers.py:3028-3029
if self.basis == 'mass_frac':
    dcomp_dt *= 1 / rho_liq        # <-- issue: rate becomes [1/s] on a kg/m**3 state
# Batch PharmaPy/Crystallizers.py:2157-2160, Semibatch :3513-3516: same division after np.append (dead)
```

**Notation:** $c_i$ liquid mass concentration of species $i$ [$\mathrm{kg\,m^{-3}}$]; $c_{in,i}$ feed concentration [$\mathrm{kg\,m^{-3}}$]; $\rho_L$ liquid density [$\mathrm{kg\,m^{-3}}$]; $\rho_s$ crystal density [$\mathrm{kg\,m^{-3}}$]; $\phi,\ \phi_{in}$ tank and feed liquid volume fractions [-]; $\tau^{-1}=Q/V$ inverse residence time [$\mathrm{s^{-1}}$]; $Q$ feed flow [$\mathrm{m^3\,s^{-1}}$]; $V_L$ liquid volume [$\mathrm{m^3}$]; $R$ crystallization mass rate ($\mathrm{kg\,m^{-3}\,s^{-1}}$ for MSMPR, $\mathrm{kg\,s^{-1}}$ for Batch/Semibatch); $\delta_{iA}$ is 1 for the crystallizing solute $A$, else 0; $x_i$ kinetics input composition ($c_i/\rho_L$ [$\mathrm{kg\,kg^{-1}}$] on `mass_frac`).

## TL;DR
- **Context:** `material_balances` of BatchCryst/MSMPR/SemibatchCryst give the liquid-composition ODE right-hand side; `unit_model` feeds it to the integrator.
- **c1:** Batch closure $V_L\dot c_j+c_j\dot V_L=-\delta_{jA}\dot m_{cr}$, $\rho_L\dot V_L=-\dot m_{cr}$ via `unit_model`, with $\dot m_{cr}$ from a hand trapezoid $\mu_2$. Pre-fix Batch is already in $\mathrm{kg\,m^{-3}\,s^{-1}}$.
- **c2:** MSMPR $dc/dt$ compared with hand-computed numbers on both bases, plus the kinetics input $=c/\rho_L$. Stubs only; moments only.
- **c3:** Semibatch inventory closure $V_L\dot c_j+c_j\dot V_L=Q\phi_{in}c_{in,j}-\delta_{jA}\dot m_{cr}$, plus the liquid-mass closure and the kinetics input. Stubs only; pre-fix Semibatch is already in $\mathrm{kg\,m^{-3}\,s^{-1}}$.
- **Key differences:** only c2 reaches the live MSMPR division. c1 and c3 detect a rate divided by $\rho_L$ on Batch/Semibatch, i.e. the superseded remedy.
- **Key differences:** c1 uses real phases/kinetics and both methods; c2/c3 bypass `__init__` and stub all property objects.
- **Main open question:** whether each balance form (especially MSMPR's $\phi\,dc/dt$ form copied by c2) is the conservation law for the model simulated, and whether c1's trapezoid $\mu_2$ counts as a copied convention.

## The defect in detail
The liquid composition state is declared and seeded as mass concentration in $\mathrm{kg\,m^{-3}}$ for every unit and both bases (`PharmaPy/Crystallizers.py:434-437`, `:1259`). Its time derivative must therefore be in $\mathrm{kg\,m^{-3}\,s^{-1}}$. MSMPR multiplies that derivative by $1/\rho_L$ on `mass_frac` (`:3028-3029`), which makes the units $\mathrm{s^{-1}}$ while the integrator still reads $\mathrm{kg\,m^{-3}\,s^{-1}}$. Per the issue and the state metadata, a consistent implementation applies $x_i=c_i/\rho_L$ only to the kinetics input (`:692-696`, `:807-811`) and returns the balance unscaled on both bases. The error vanishes on `basis='mass_conc'`, and in Batch/Semibatch, where `np.append` copies the rate before the division (`:2157`, `:3513`).

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | balance_closure | dimensional | balance_closure |
| Law it checks (one line) | Batch species + volume inventory closure | MSMPR $dc/dt$ equals the code-form CSTR balance | Semibatch species + liquid-mass inventory closure |
| PharmaPy code it calls (`file:line`) | `unit_model` `Crystallizers.py:856`→`:2081`→`:643`/`:738` | `MSMPR.material_balances` `:2934`→`:643` | `SemibatchCryst.material_balances` `:3402`→`:643` |
| Setup shortcuts (stubs, attributes set by hand, private methods) | real phases; sets `target_idx`, `dx`, `x_grid` by hand | `__new__`, stub liquid/solid/kinetics, attrs by hand | `__new__`, stub liquid/solid/kinetics, attrs by hand |
| Case (species, state, sizes) | 5 species, 3-bin grid, moments + FVM, both bases | 2 species, 4 moments, both bases | 2 species, 4 moments, both bases |
| Where the expected value comes from | Identity + $\dot m_{cr}$ from hand trapezoid $\mu_2=0.285$ | Hand arithmetic $[0.503,0.1245]/0.9$ | Identity + hand $\dot m_{cr}=0.09$, feed terms |
| Numerical conventions the expected value shares with the code | Trapezoid quadrature for $\mu_2$ (`Commons.py:765-771`) | Code's MSMPR balance form (`:3024-3026`) | Constant-$\rho_L$ volume removal (`:3505-3511`) |
| Units and basis | $\mathrm{kg\,m^{-3}\,s^{-1}}$, $\mathrm{m^3\,s^{-1}}$; $\rho_L$ read from PharmaPy | $\mathrm{kg\,m^{-3}\,s^{-1}}$; $\rho_L=1000$ stubbed | $\mathrm{kg\,s^{-1}}$ closure; $\rho_L=1000$, $\rho_{in}=990$ stubbed |
| Tolerance, and the numerical error expected on this path | $10^{-9}$; roundoff only, no solver | $10^{-9}$; roundoff only | $10^{-9}$; roundoff only |
| Does the case reach the term the issue describes? | Batch dead division only | Yes, live MSMPR division | Semibatch dead division only |

## c1

$$
V_L\frac{dc_j}{dt}+c_j\frac{dV_L}{dt}=-\delta_{jA}\dot m_{cr},\qquad \rho_L\frac{dV_L}{dt}=-\dot m_{cr},\qquad \dot m_{cr}=3k_v\rho_s G\mu_2
$$

**The idea.**
1. Principle: species mass conservation in a closed batch liquid. The only sink is solute A leaving into pure crystals, and the liquid volume falls by the crystal mass divided by $\rho_L$.
2. Derivation: $\tfrac{d}{dt}(c_jV_L)=-\delta_{jA}\dot m_{cr}$ (species inventory); product rule gives the first equation; $\tfrac{d}{dt}(\rho_LV_L)=-\dot m_{cr}$ with constant $\rho_L$ gives the second. Here $k_v$ is the shape factor [-], $G$ the growth rate [$\mathrm{m\,s^{-1}}$] and $\mu_2$ the total second moment [$\mathrm{m^2}$].
3. Case design: zero nucleation and size-independent growth leave only $3k_v\rho_sG\mu_2$. Setting solubility to half the kinetic composition makes relative supersaturation 1, so $G=k_g=1\,\mu\mathrm{m\,s^{-1}}$ on either basis. Both methods and both bases are looped.
4. Defect visibility: if the Batch composition rate were divided by $\rho_L$, the species closure would be off by $O(1)$. The pre-fix Batch division is dead (`Crystallizers.py:2157-2160`).

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?**
  - The code's Batch balances are $\dot V_L=-R/\rho_L$ and $\dot c=-(R/V_L)(\delta-c/\rho_L)$ (`Crystallizers.py:2154-2155`).
  - Substituting gives $V_L\dot c_j+c_j\dot V_L=-R\delta_j$ identically, so the closure holds for the code's model.
  - The constant-$\rho_L$ volume removal is a modeling assumption that the candidate lists explicitly.
  - Kinetics: `growth=(1,0,1)` gives $k\,e^{0}\sigma\lvert\sigma\rvert^{0}=\sigma$ (`Kinetics.py:26-44`). $\sigma=(x-x^*)/x^*$ (`Kinetics.py:1352-1355`), and the constant polynomial solubility comes from `Kinetics.py:1314-1320`.
  - Nucleation defaults to $k=0$ (`Kinetics.py:1287-1293`). `alpha_fn` defaults to 1 (`Kinetics.py:1242-1243`).
- **Is the expected value independent of the implementation?**
  - The closure parts are algebraic consequences of the code's own two equations. The only independent number is $\dot m_{cr}$.
  - Hand check of $\mu_2$ (trapezoid of $x^2f$): $x^2f=[10^9,\,8\cdot10^9,\,1.6\cdot10^{10}]$, so $10\cdot\tfrac{9\cdot10^9}{2}+20\cdot\tfrac{2.4\cdot10^{10}}{2}=2.85\cdot10^{11}\,\mu\mathrm{m^2}=0.285\,\mathrm{m^2}$. This matches the candidate.
  - $\rho_L$ and $\rho_s$ are read from PharmaPy (`Phases.py:522-534`, `:1803-1816`). The code uses the same objects through `Slurry.getDensity` (`MixedPhases.py:231-243`), and `classify_phases` installs the same phase objects (`Phases.py:51-76`).
  - The setup mirrors `solve_unit`: `target_idx` (`Crystallizers.py:1229`) and `dx`/`x_grid` (`:1253-1254`).
- **Conventions physics does not fix:**
  - $\mu_2=0.285$ is the trapezoid rule on the 3-point grid, the same rule as `getMoments` (`Phases.py:1769-1799`, `Commons.py:765-771`).
  - For FVM the code's $\mu_2$ comes from that rule at `Crystallizers.py:922-923`. For moments, the state is built from `solid.moments`, which also used it (`Phases.py:1527-1528`).
- **Units, basis, tolerance:**
  - The state is in $\mathrm{kg\,m^{-3}}$ and $\mathrm{m^3}$.
  - The `mass_frac` kinetics input is $c/\rho_L$ with $\rho_L$ from `Liquid_1.getDensity()` (`Crystallizers.py:692-694`, `:807-809`), the same call c1 uses to build `sat`.
  - The tolerance is $10^{-9}$ on algebra.
  - `name_solv=None`, so `ind_solv` is None (`Phases.py:153`, `:205-209`) and there is no in-place solvent overwrite (`ThermoModule.py:764-773`).
- **Could it fail?**
  - The pre-fix Batch returns $\mathrm{kg\,m^{-3}\,s^{-1}}$ on both bases, and the issue's live defect (MSMPR) is not called.
  - A change that made the Batch division live would break the species closure by $O(1)$.
  - A change of moment quadrature would shift the code's $R$ away from $0.285$-based $\dot m_{cr}$.
- **Open:**
  - The test does not check the population derivative or FVM fluxes.
  - The test does not check that $G$ actually equals 1 inside the code: a wrong kinetics input would change $R$, but $R$ is compared only through $\dot m_{cr}$, so it would show. Exact float equality of $\sigma$ to 1 on `mass_frac` relies on $4/\rho$ vs $2/\rho$ roundoff, which is negligible at $10^{-9}$.
  - `analyze_controls` / `complete_dict_states` handling of the lambda control was not traced.

## c2

$$
\phi\frac{dc_j}{dt}=\tau^{-1}\big(\phi_{in}c_{in,j}-\phi c_j\big)-R\Big(\delta_{jA}-\frac{c_j}{\rho_L}\Big)\quad\text{in }\mathrm{kg\,m^{-3}\,s^{-1}}\text{ on both bases}
$$

**The idea.**
1. Principle: dimensional consistency. A concentration state needs a concentration-per-time residual, and the basis only rescales the kinetics input.
2. Derivation: the CSTR liquid balance per slurry volume, with feed, mixed withdrawal and a crystallization sink. Divide by $\phi$; identical $R$ on both bases implies identical $dc/dt$.
3. Case design: stub kinetics return constant $G=20\,\mu\mathrm{m\,s^{-1}}$ regardless of input, so $R$ is basis-independent. The input is recorded to check $x=c/\rho_L$. Here $\phi_{in}\ne\phi$ and $c\ne c_{in}$, so every term is nonzero.
4. Defect visibility: on `mass_frac` the code returns $dc/dt\div1000$, so the relative error is $1-10^{-3}$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?**
  - The equation is term-for-term the code's (`Crystallizers.py:3021-3026`).
  - The conservation form is $\tfrac{d}{dt}(\phi c_j)=\tau^{-1}(\phi_{in}c_{in,j}-\phi c_j)-R\delta_{jA}$. The code's form drops a $c_j\,d\phi/dt$ flow contribution.
  - With $\phi=1-k_v\mu_3$ and the population balance, $d\phi/dt=\tau^{-1}(\phi_{in}-\phi)-R/\rho_s$. That would give $\tau^{-1}\phi_{in}(c_{in}-c)-R(\delta-c/\rho_s)$; my derivation, not in the issue. Here the flow part would be $0.01\cdot0.95\cdot[50,10]=[0.475,0.095]$ vs the code-form $[0.575,0.12]$.
  - The issue does not discuss this; it concerns only the basis factor.
- **Is the expected value independent of the implementation?** Yes for the numbers, by hand:
  - $\tau^{-1}=10^{-5}/10^{-3}=0.01$.
  - $\phi=1-0.5\cdot0.2=0.9$.
  - flow $=0.01([237.5,57]-[180,45])=[0.575,0.12]$.
  - $R=1500\cdot0.5\cdot3\cdot20\cdot2\cdot10^{12}\cdot10^{-18}=0.09$ (`:716-717`, `vol=1`).
  - sink $=0.09[0.8,-0.05]=[0.072,-0.0045]$.
  - $dc/dt=[0.503,0.1245]/0.9$.
  - The balance form itself is the code's.
- **Conventions physics does not fix:** none for quadrature or grid. It does rely on the state order population → composition (`dmat[4:6]`, `:3031`).
- **Units, basis, tolerance:**
  - The kinetics-input check compares with $c/1000$, where 1000 is the stub's `getDensity` and equals `rhos[0][0]`. It therefore cannot tell which $\rho_L$ source the code uses.
  - `rhos[1]` is unused by MSMPR (`:2997`). The tolerance is $10^{-9}$.
- **Could it fail?**
  - Pre-fix, `mass_frac` gives $r_{dc}\approx0.999$ (`:3028-3029`), so it fails there; `mass_conc` passes.
  - It does not go through `unit_model`, so state metadata and phase handoff (`:908`) are not exercised.
- **Open:**
  - Whether the code-form MSMPR balance counts as "the law" (see first bullet).
  - Moments only; FVM path (`:3007-3012`) untested.
  - Call signature matches `:2934-2935` (keywords valid).

## c3

$$
V_L\frac{dc_j}{dt}+c_j\frac{dV_L}{dt}=Q\phi_{in}c_{in,j}-\delta_{jA}\dot m_{cr},\qquad \rho_L\frac{dV_L}{dt}=Q\phi_{in}\rho_{L,in}-\dot m_{cr}
$$

**The idea.**
1. Principle: species and liquid-mass conservation in a fed tank with no outflow. $\rho_{L,in}$ is the feed liquid density [$\mathrm{kg\,m^{-3}}$].
2. Derivation: $\tfrac{d}{dt}(c_jV_L)$ = feed − crystal sink; product rule. $\tfrac{d}{dt}(\rho_LV_L)$ = feed mass − crystal mass with constant $\rho_L$.
3. Case design: $\rho_{in}=990\ne\rho_L=1000$ exercises the $c\,\rho_{in}/\rho_L$ term; constant stub $G$ fixes $\dot m_{cr}$; both bases are looped.
4. Defect visibility: a $\rho_L$-divided Semibatch rate would break the species closure. The pre-fix division is dead (`:3513-3516`).

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?**
  - Code: $\dot c=(1/V)[\phi_{in}Q(c_{in}-c\rho_{in}/\rho_L)-R(\delta-c/\rho_L)]$ and $\dot V=(\phi_{in}Q\rho_{in}-R)/\rho_L$ (`:3505-3511`).
  - Substitution gives the candidate's closure identically.
- **Is the expected value independent of the implementation?** The closure is the code's identity; the independent numbers come by hand:
  - $\dot m_{cr}=1500\cdot0.5\cdot3\cdot20\cdot2\cdot10^{12}\cdot10^{-18}=0.09$, with nucleation zero so `vol_slurry` drops out (`:716-717`).
  - Code values: $\dot c=[0.0494-0.072,\ 0.009975+0.0045]=[-0.0226,0.014475]$ and $\dot V=(0.9405-0.09)/1000=8.505\cdot10^{-4}$.
  - $V\dot c+c\dot V=[0.1475,0.057]$, which equals $9.5\cdot10^{-4}[250,60]-[0.09,0]$.
- **Conventions physics does not fix:** state order (`dmat[4:6]`, `dmat[6]`, `:3513`, `:3518`); none for quadrature.
- **Units, basis, tolerance:**
  - The closure is in $\mathrm{kg\,s^{-1}}$, scaled by feed + sink.
  - The `rhos` layout `[[1000,1500],[990,None]]` matches `:3468-3471`, and the positional call matches `:3402-3407`.
  - `input_flow` is clipped at `eps` (`:3474`), which has no effect at $10^{-3}$. The tolerance is $10^{-9}$.
- **Could it fail?**
  - Pre-fix it passes on both bases, since the division is dead.
  - A live division would give a species-0 residual of $\approx(0.1475-0.17008)\to0.0226/0.3275\approx0.069$.
  - It does not check $\dot c$ against a direct value, only the combination.
- **Open:** whether the identity-type closure is considered to test the term at issue; moments only; no `unit_model` path.

## Overlap
- c2 alone exercises the live MSMPR division that the issue names.
- c1 and c3 check the same pattern (inventory closure + volume/mass closure) on Batch and Semibatch respectively. Pre-fix, both units already return $\mathrm{kg\,m^{-3}\,s^{-1}}$.
- c2 and c3 share stubs and the kinetics-input check $x=c/\rho_L$. c1 checks the input only indirectly, through $G=1$ in $\dot m_{cr}$.
- c1 alone goes through `unit_model`, real phases and the FVM method.
- None of the three compares the Batch analytical Jacobians with finite differences, though the acceptance criteria ask for that.

## Questions for the expert
1. c1: is the trapezoidal $\mu_2$ on the 3-point grid a convention the expected value copies from `getMoments`, or an exact property of the seeded distribution?
2. c1 and c3: do closures that are algebraic identities of the code's two balance equations count as exercising the code, when the only independent number is $\dot m_{cr}$?
3. c1 and c3: does a check that the pre-fix Batch/Semibatch code already passes, and that only the superseded remedy would fail, meet the "exercises the code it claims to" criterion for this issue?
4. c2: is the code's MSMPR form $\phi\,dc/dt=\tau^{-1}(\phi_{in}c_{in}-\phi c)-R(\delta-c/\rho_L)$ the true law for this model? Or does $c\,d\phi/dt$ with $\phi=1-k_v\mu_3$ (flow part $[0.475,0.095]$ vs $[0.575,0.12]$ here) make the hand value depend on an assumption the issue does not settle?
5. c2 and c3: with the stub `getDensity` equal to `rhos[0][0]`, is the kinetics-input check sufficient for the "kinetics input basis" criterion?
