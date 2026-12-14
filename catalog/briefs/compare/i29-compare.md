# #29: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only; no review verdicts or run results. Not run: static reading.

**Headline:** When gas drains liquid from a filter cake during deliquoring, each cell's dissolved-species concentration is updated with the speed of the liquid leaving through its lower face, not the liquid entering through its upper face. Wherever both the flow and the composition change along the cake, the solute held in the cake changes by amounts that do not match what flows out of the bottom.

**The error:**

$$
\frac{dC_{ij}}{d\theta}\bigg|_{\text{code}}=-\frac{1-S_\infty}{S_i}\,\underbrace{q_i}_{\text{should be } q_{i-1}}\,\frac{C_{ij}-C_{i-1,j}}{\Delta z},
\qquad
\frac{d(S_iC_{ij})}{d\theta}\bigg|_{\text{flux form}}=-(1-S_\infty)\frac{q_iC_{ij}-q_{i-1}C_{i-1,j}}{\Delta z}
$$

```python
dydt = step.material_balance(theta, sat_star, conc_star)               # SolidLiquidSep.py:466
q_liq = -k_rl * dpliq_dz                                               # :503  flux through lower face of cell i
sat_fun = (1 - sinf) / (sat_star*(1 - sinf) + sinf)                    # :506  (1-S_inf)/S_i
advection_vel = q_liq * sat_fun                                        # :507
conc_bound = conc_star[0]                                              # :509  ghost C_{-1}=C_0
flux_sat = upwind_fvm(q_liq, boundary_cond=0)                          # :510  [0, q_0..q_{N-1}]
flux_conc = upwind_fvm(conc_star, boundary_cond=conc_bound)            # :511  bare C, no velocity
numerical_fluxes = np.column_stack((flux_sat, flux_conc))              # :513
dstates_dtheta = -np.diff(numerical_fluxes, axis=0).T / self.delta_z   # :515
dstates_dtheta[1:] = dstates_dtheta[1:] * advection_vel                # :516 <-- issue: cell q_i multiplies a bare-C difference
```

**Notation:** $S_i$ liquid saturation of cell $i$ [-]; $S_\infty$ irreducible saturation [-]; $S^*_i=(S_i-S_\infty)/(1-S_\infty)$ reduced saturation [-]; $C_{ij}$ concentration of species $j$ in cell $i$ (in the code, the reduced value $C^*$, an affine map of $\mathrm{kg\,m^{-3}}$) [-]; $q_i$ dimensionless Darcy liquid flux through the lower face of cell $i$ [-]; $\theta$ reduced time [-]; $z$ reduced depth, $0$ at the gas inlet and $1$ at the outlet [-]; $\Delta z=1/N$ cell width [-]; $N$ number of cells; $M_j=\sum_i\Delta z\,S_iC_{ij}$ reduced solute inventory [-].

## TL;DR
- **Context:** `DeliquoringStep.material_balance` gives the right-hand side of the deliquoring ODE: liquid saturation and species concentration in each cell. The step integrates it with CVODE, and the retained-liquid mass and composition it reports are passed to downstream units.
- **c1:** checks at one right-hand-side evaluation that $dM_j/d\theta=-(1-S_\infty)q_NC_{Nj}$. Expected value: $q_N$ telescoped from the code's own $dS^*/d\theta$, times the last-cell $C$. Blind spot: the outlet face value assumes first-order upwind.
- **c2:** time-integrated version of c1. Checks that inventory plus cumulative bottom efflux equals the initial inventory, using SciPy LSODA over $\theta\in[0,0.05]$. Same expected-value source as c1, plus solver error.
- **c3:** uniform composition gives $dC/d\theta=0$ everywhere. The expected value is the constant 0. The issue's defect term vanishes when $C$ is uniform.
- **Key differences:** c1 and c2 test the cross term $(q_i-q_{i-1})(C_i-C_{i-1})$ that the issue's defect introduces. c3 uses a case where that term is zero, under both the current code and the flux form.
- **Key differences:** c1 and c2 take their outlet-face value $C_N$ from a first-order upwind convention. The code already contains a high-resolution reconstruction routine (`high_resolution_fvm`) that a conservative patch could use instead.
- **Main open question:** Is "the outlet face carries the last cell's concentration" part of the model, or a numerical convention (for c1 and c2)? Does a relation that the current code satisfies exactly test this issue (for c3)?

## The defect in detail
Saturation is updated as inflow minus outflow per cell, so liquid is book-kept exactly. The concentration update instead multiplies the concentration jump from the cell above by the cell's own lower-face flux $q_i$. With the flux form for $S_iC_i$ and the code's saturation update, the consistent concentration update uses the inflow-face flux $q_{i-1}$: $S_i\,dC_i/d\theta=-(1-S_\infty)q_{i-1}(C_i-C_{i-1})/\Delta z$. The issue suggests restoring the face flux $q\,C$ and dividing by liquid content. Summed over the cake, the code's version adds $-(1-S_\infty)\sum_{i\ge1}(q_i-q_{i-1})(C_i-C_{i-1})$ to the outlet efflux. This term is zero only where $q$ is uniform or $C$ is uniform. `retrieve_results` already warns about inventory increases and cites #29 (`PharmaPy/SolidLiquidSep.py:742-748`, `:803-809`).

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | balance closure, one right-hand-side evaluation | balance closure, integrated in time | metamorphic (uniform composition) |
| Law it checks (one line) | $dM_j/d\theta=-(1-S_\infty)q_NC_{Nj}$ | $M_j(\theta)+\text{efflux}=M_j(0)$ | $C_{ij}=c_j\Rightarrow dC_{ij}/d\theta=0$ |
| PharmaPy code it calls (`file:line`) | `material_balance` `:466-518`, ctor `:346` | same, inside SciPy `solve_ivp` | same as c1 |
| Setup shortcuts (stubs, attributes set by hand, private methods) | sets `sat_inf`, `p_thresh`, `p_gas`, `delta_z`; skips `Phases`/`solve_unit` | same; LSODA replaces CVODE (`:683-701`) | same as c1 |
| Case (species, state, sizes) | $N=12$, 2 species, sine $S^*$, varying $C$ | $N=10$, 2 species, sine $S^*$, varying $C$ | $N=12$, 2 species, sine $S^*$, $C=(0.4,0.9)$ |
| Where the expected value comes from | code's $dS^*$ telescoped to $q_N$, times last-cell $C$ | same, accumulated as an extra ODE state | constant 0 |
| Numerical conventions the expected value shares with the code | first-order upwind outlet; cell-sum inventory | same as c1 | none |
| Units and basis | reduced $S^*$, reduced $C$; affine-invariant | same as c1 | reduced $C$ |
| Tolerance, and the numerical error expected on this path | $10^{-6}$; round-off $\sim10^{-14}$ | $10^{-5}$; LSODA rtol $10^{-10}$ | $10^{-8}$; code gives exactly 0 |
| Does the case reach the term the issue describes? | yes: $q$ and $C$ both vary | yes, same profile type | no: $C_i-C_{i-1}=0$ cancels it |

## c1

$$
\sum_i\Delta z\Big[(1-S_\infty)\frac{dS^*_i}{d\theta}C_{ij}+S_i\frac{dC_{ij}}{d\theta}\Big]=-(1-S_\infty)\,q_N\,C_{Nj},\qquad q_N=-\sum_i\Delta z\,\frac{dS^*_i}{d\theta}
$$

**The idea.** Solute moves only with the liquid. On a finite-volume grid, the solute held in the cake can therefore change only by what crosses the top and bottom faces.
1. Principle: conservation of species mass in the mobile liquid.
2. Derivation:
   - The flux form gives $d(S_iC_i)/d\theta=-(1-S_\infty)(F_i-F_{i-1})/\Delta z$, where $F$ is the face solute flux.
   - Summing telescopes to $-(1-S_\infty)(F_{N}-F_{0})$.
   - $F_0=0$ because no liquid enters at the top.
   - $F_N=q_NC_N$ (upwind), and $q_N$ follows by telescoping the saturation update.
3. Case:
   - The sine $S^*$ makes $q_i$ vary from cell to cell.
   - Two non-uniform $C$ profiles make $C_i-C_{i-1}\neq0$.
   - The left side is built from the code's own $dS^*$ and $dC$ outputs with the product rule.
4. Under the issue's defect the left side carries the extra non-telescoping sum $-(1-S_\infty)\sum_{i\ge1}(q_i-q_{i-1})(C_i-C_{i-1})$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?**
  - The code's saturation update is $-(q_i-q_{i-1})/\Delta z$ with $q_{-1}=0$ (`:510`, `:515`). So $-\sum\Delta z\,dS^*_i/d\theta=q_{N-1}$ holds exactly.
  - The inventory $\sum\Delta z\,S_iC_{ij}$ matches the code's inventory up to $\varepsilon V$ (`:780-784`). One concentration is shared by mobile and irreducible liquid (`:780-781`), as the candidate assumes.
  - The outlet flux is positive here. The last face uses a repeated $S^*_{N-1}$ (`:496`), so the capillary terms cancel and $q_{N-1}=S^{*3.4}_{N-1}\cdot50000/(12\cdot5000)$. For the last cell, $z=23/24$ gives $S^*=0.55+0.3\sin(2.396\pi)\approx0.834$. Then $q_{N-1}\approx0.834^{3.4}\times0.833\approx0.54\times0.833\approx0.45>0$.
  - The affine map from reduced to dimensional $C$ preserves the identity. The constant offset $b$ adds $b\sum\Delta z\,dS/d\theta$ to the left side and $-(1-S_\infty)q_Nb$ to the right side, and these are equal.
- **Is the expected value independent of the implementation?**
  - $q_N$ is computed from the code's $dS^*/d\theta$ output, not from a separate Darcy evaluation.
  - $C_{Nj}$ is the input state.
  - The saturation update is not the part the issue disputes.
- **Conventions physics does not fix:**
  - The bottom face carries the last-cell concentration (first-order upwind). A conservative patch using a limiter reconstruction, such as `high_resolution_fvm` (`:46-63`, already in the file), would give a different $F_N$.
  - The face velocity is the one the saturation flux uses ($q_i$ at face $i+\tfrac12$, `:503`).
- **Units, basis, tolerance:**
  - All quantities are dimensionless and reduced.
  - The scale is the sum of absolute values of the terms.
  - $10^{-6}$ against round-off from about 36 order-1 numbers.
  - $p$ is about $10^5\,\mathrm{Pa}/5000$ and enters through differences of terms of order 20-30, so round-off is somewhat above $10^{-15}$.
- **Could it fail?** Yes, under the current code. The extra sum is nonzero whenever $q$ and $C$ both vary between neighbouring cells, which the sine profiles ensure. The relative size of the effect was not computed by hand.
- **Open:**
  - The defect's magnitude relative to the scale for these exact profiles.
  - Whether a fixed version's outlet face value would be the last-cell $C$.

## c2

$$
\sum_i\Delta z\,S_i(\theta)C_{ij}(\theta)+(1-S_\infty)\int_0^\theta q_N(\tau)\,C_{Nj}(\tau)\,d\tau=\sum_i\Delta z\,S_i(0)\,C_{ij}(0)
$$

**The idea.** The solute still in the cake plus everything that has drained out stays equal to the starting amount.
1. Principle: conservation of species mass, integrated over time.
2. Derivation:
   - Integrate c1's rate identity from $0$ to $\theta$.
   - The efflux integral is carried as an extra ODE state with rate $(1-S_\infty)q_NC_{Nj}$.
   - The closure residual is therefore the time integral of c1's residual.
3. Case:
   - Same kind of profiles as c1 ($N=10$, sine $S^*$, varying $C$).
   - $\theta\in[0,0.05]$ is short enough that saturation stays well above the floor.
   - Tight tolerances ($\mathrm{rtol}=10^{-10}$, $\mathrm{atol}=10^{-12}$) keep integration error below the tolerance.
4. The issue's defect accumulates as a drift in $M_j+\text{efflux}$ over the interval.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?**
  - It is the same identity as c1, integrated in time.
  - It holds for any scheme in flux form whose outlet flux is $q_NC_N$.
  - `theta` is passed through to `material_balance` but not used (`:466-518`).
- **Is the expected value independent of the implementation?**
  - $M_j(0)$ comes from the inputs.
  - The efflux is built from the code's saturation rate ($q_N=-\sum\Delta z\,dS^*/d\theta$) and the integrated $C_N$.
  - It does not go through `solve_unit`/`initialize_states`/`theta_conv` (`:596-706`, `:520-594`).
- **Conventions physics does not fix:** the same first-order upwind outlet value as c1. There is no time-quadrature convention, because the efflux is integrated by the same ODE solver.
- **Units, basis, tolerance:**
  - Reduced quantities; the affine argument from c1 carries over.
  - $M_j$ is quadratic in the state. Linear multistep methods preserve only linear invariants exactly, so the closure error is of the order of the global integration error. The candidate estimates about $10^{-8}$; not verified.
  - Tolerance $10^{-5}$.
- **Could it fail?**
  - The drift is roughly c1's defect rate times $0.05$, relative to $M_j\approx\sum\Delta z\,S\,C\sim0.3$–$0.5$.
  - If the per-unit-$\theta$ defect is of order $0.1$, the drift is about $10^{-2}$, far above $10^{-5}$. This is not computed.
  - The defect changes sign between cells, so part of it may cancel over time.
- **Open:**
  - Actual drift size over $\theta\le0.05$.
  - LSODA behaviour on this right-hand side, including stiffness from the capillary term.
  - Whether the SciPy integrator stands in adequately for CVODE.

## c3

$$
C_{ij}=c_j\ \ \forall i\quad\Longrightarrow\quad \frac{dC_{ij}}{d\theta}=0\ \ \forall i,j
$$

**The idea.** Draining a liquid of uniform composition removes solvent and solute in the same proportion, so the concentration cannot change anywhere.
1. Principle: pure advection without dispersion or sources preserves a uniform composition field.
2. Derivation:
   - Flux form: $S_i\,dC_i/d\theta=d(S_iC_i)/d\theta-C_i\,dS_i/d\theta=-(1-S_\infty)q_{i-1}(C_i-C_{i-1})/\Delta z$.
   - With $C_i=C_{i-1}$ this is $0$.
   - The top cell has $q_{-1}=0$.
3. Case: the non-uniform $S^*$ keeps $q_i$ and $dS^*/d\theta$ non-zero, so any leftover rate would come from a mismatch between the liquid and solute updates. Constant $c=(0.4,0.9)$ isolates that mismatch.
4. The issue's defect term $(q_i-q_{i-1})(C_i-C_{i-1})$ is zero in this case. The current code gives $dC_i/d\theta=-\text{adv}_i\,(c_j-c_j)/\Delta z=0$ exactly in floating point (`:509`, `:511`, `:515-516`).

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** Yes for both the code's advective form and the flux form. There is no dispersion term in the code (`:493-518`).
- **Is the expected value independent of the implementation?** It is the constant $0$, not computed with PharmaPy.
- **Conventions physics does not fix:** none. The top ghost value $C_{-1}=C_0$ (`:509`) is consistent with zero inflow.
- **Units, basis, tolerance:**
  - Reduced $C$; the result is the same under the affine map.
  - Scale is $\max\lvert dS^*\rvert\,\max c/(1-S_\infty)$.
  - Tolerance $10^{-8}$; the current code returns exactly $0$.
- **Could it fail?**
  - Not under the current code, because the issue's term cancels in this case.
  - It could fail for a patch that divides a flux divergence $-(q_iC_i-q_{i-1}C_{i-1})/\Delta z$ by $S_i$ without subtracting $C_i\,dS_i/d\theta$. That form leaves $-(1-S_\infty)c_j(q_i-q_{i-1})/(S_i\Delta z)\ne0$.
  - So it guards how a fix is written, not the reported defect.
- **Open:** whether "detects a class of incorrect fixes but not the reported bug" counts as exercising the code the issue describes.

## Overlap
- c1 and c2 check the same discrete balance: c1 as an instantaneous rate, c2 integrated over time. c2 adds integration error and a solver other than the one PharmaPy uses (CVODE, `:683-701`).
- Both rely on the code's saturation update for $q_N$ and on a first-order upwind outlet value.
- c3 shares their setup but tests a different property: preservation of a uniform composition. Both the current code and the flux form satisfy it. It overlaps with c1 and c2 only in guarding the consistency between the liquid and solute updates.
- All three bypass `Phases`, `initialize_states` and `solve_unit` by setting attributes by hand. None touches the dimensional reconstruction or `retrieve_results` (`:711-858`), where the issue's effect reaches users.

## Questions for the expert
1. c1 and c2: is "the bottom face carries the last cell's concentration" fixed by the model? Or is it a numerical convention that a conservative patch could change, for example with the limiter reconstruction at `:46-63`?
2. c1 and c2: $q_N$ is taken from the code's own saturation rates. Is that acceptable as an independent source, given that the saturation update is not the disputed part?
3. c2: is $10^{-5}$ a safe margin above LSODA error for a quadratic invariant at $\mathrm{rtol}=10^{-10}$? And is the drift accumulated over $\theta\le0.05$ large enough, given that the defect changes sign between cells?
4. c3: the issue's defect term is identically zero in its case and the current code returns exactly $0$. Does a check that only catches mis-written fixes count as exercising the code the issue describes?
5. All: does setting `sat_inf`, `p_thresh`, `p_gas`, `delta_z` by hand (in place of `:641-679`, `:417-426`) leave out any part of the path the expert considers in scope for #29?
