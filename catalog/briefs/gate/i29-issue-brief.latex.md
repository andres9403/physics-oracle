# Issue #29 brief: deliquoring species advection (`DeliquoringStep`)

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` (static reading; no PR, no working-tree diff) |
| Repository | PharmaPy, snapshot directory `pre/` |
| Checkout HEAD | `3148769c73` (pre-fix snapshot, no git history; not checked out via git) |
| Base / Merge-base / Head SHAs | n/a (issue-only); code inspected = `3148769c73` |
| Baseline anchor | none used (no `repo-baseline.md` by instruction) |
| Issue / PR links | Issue #29 (local copy `issue-29.md`); no PR |
| Execution | not run — PharmaPy execution excluded by protocol; static + pure-math check used |
| CI on head | n/a |
| Line drift | Issue cites `SolidLiquidSep.py` 278-288; in this snapshot the code is at `PharmaPy/SolidLiquidSep.py:494-518`, and the commented-out lines the issue quotes are **absent** |
| Verdict | The species update is the advective (velocity-outside-the-difference) upwind form described in the issue; the discrete solute inventory does not reduce to a boundary-only flux |

## Plain-language intuition

After a filter forms a wet cake, `DeliquoringStep` simulates blowing gas through it: liquid drains from the gas-inlet face
$z=0$ toward the outlet face $z=1$ (ambient pressure at the outlet face, `:607`, `:679`), saturation falls, and dissolved species ride along with the draining
liquid. Downstream units use the retained liquid mass and composition (`retrieve_results`, `SolidLiquidSep.py:780-850`).

Saturation is updated as "what flows in minus what flows out" per cell, so liquid is book-kept exactly.
The species concentration is instead updated as "local speed × concentration jump from the cell above".
In the continuous PDE these are equivalent; on the grid they are not, so the computed solute
inventory can rise or fall by amounts unrelated to what leaves through the bottom. The code already
acknowledges this: `retrieve_results` warns and sets `removal_diagnostics_valid = False` when an inventory
increases, citing #29 (`SolidLiquidSep.py:742-748`, `:798-809`).

## Mathematical and code delta

Path: `solve_unit` (`:596`) → `initialize_states` (`:520`) → CVODE on `unit_model` (`:457`, `:683-701`)
→ `material_balance` (`:466-518`) → `retrieve_results` (`:711`).

### Continuous model (textbook; Wakeman / Brooks–Corey form)

$$
\begin{aligned}
&\varepsilon\,\partial_t S=-\partial_z q,\qquad q=-\frac{k\,k_{rl}}{\mu}\,\partial_z p_l\quad(\text{Darcy},\ q\ \text{in m/s})\\
&p_l=p_g-p_b\,S^{*\,-1/\lambda},\quad \lambda=5,\qquad k_{rl}=S^{*\,3.4}\quad\left(3.4=\tfrac{2+3\lambda}{\lambda}\right),\qquad S^*=\frac{S-S_\infty}{1-S_\infty}\\
&\partial_t(\varepsilon S C_j)=-\partial_z(q\,C_j)\quad(\text{conservative; no dispersion term in code})\\
&\Rightarrow\ \varepsilon S\,\partial_t C_j=-q\,\partial_z C_j\quad(\text{advective; continuous limit only})\\
&\tilde z=z/H,\quad \tilde p=p/p_b,\quad \theta=t\,\frac{k\,p_b}{\mu H^2\varepsilon(1-S_\infty)}
\ \Rightarrow\ \partial_\theta S^*=-\partial_{\tilde z}\tilde q,\qquad \partial_\theta C_j=-\tilde q\,\frac{1-S_\infty}{S}\,\partial_{\tilde z}C_j
\end{aligned}
$$

### Units and basis on the path

| Quantity | Code (`file:line`) | Units / basis |
| --- | --- | --- |
| `theta` | `:690-693` | $\theta=t\cdot\text{theta\_conv}$, $\text{theta\_conv}=k_{perm}p_{thresh}/(\mu H^2\varepsilon(1-s_\infty))$ [1/s] |
| `k_perm` | `:671` | $1/(\alpha\rho_s(1-\varepsilon))$ [m²]; $\alpha$ [m/kg], $\rho_s$ [kg/m³] |
| `p_thresh` | `:660-668` | $4.6(1-\varepsilon)\sigma/(\varepsilon d)$ [Pa], number-CSD averaged over `x_distrib` [um]; $d$ in [m] |
| `p_gas` | `:674-679` | absolute [Pa], $N+1$ face values, linear from $p_{atm}+\Delta P-\Delta P_{media}$ (z=0) to $p_{atm}$ (z=1) |
| `sat_inf` ($S_\infty$) | `:649-655` | [-], volume-weighted Wakeman correlation, must be $<1$ |
| `sat_star` ($S^*$) | `:474-475`, `:586` | reduced saturation [-], shape `(N,)` |
| `conc_star` ($C^*$) | `:476-477`, `:586-593` | reduced concentration [-], shape `(N, n_sp)` |
| $C$ (dimensional) | `:771-776` | species mass per liquid volume [kg/m³]; $C=C^*(\rho_j-\bar C_{0,j})+\bar C_{0,j}$ |
| `rho_j` | `:587`; `ThermoModule.py:390-398` | pure-liquid mass density per species [kg/m³] (`[0]` = mass basis) |
| `conc_mean_init` ($\bar C_0$) | `:588-589` | $\Delta z\cdot C_{initial}$ cell-width mean per species [kg/m³], tiled to `(N, n_sp)` |
| `q_liq` ($\tilde q$) | `:497-503` | dimensionless, length $N$ |
| `advection_vel` | `:505-507` | $\tilde q_i(1-S_\infty)/S_i$, $S_i=S^*_i(1-S_\infty)+S_\infty$ (true saturation) |
| inventory $m_j$ | `:780-784` | $\varepsilon V_{cake}\sum_i\Delta z_i S_i C_{ij}$ [kg]; $\varepsilon$ from `CakePhase.porosity` |

### Discretization as coded (`material_balance`, `:493-518`)

Grid: faces `linspace(0,1,N+1)`, $\Delta z=1/N$ uniform (`:417-426`); cells $i=0,\dots,N-1$, top $=0$.
$S^*$ is floored at machine `eps` in the RHS only (`:494`). `upwind_fvm(f, bc)` returns $[bc,f_0,\dots,f_{N-1}]$ (`:66-69`).

$$
\begin{aligned}
&\tilde p_{l,i}=p_{g,i}/p_b-\left(S^*_{aug,i}\right)^{-1/5},\quad S^*_{aug}=[S^*_0,\dots,S^*_{N-1},S^*_{N-1}]\quad(\texttt{:496-497})\\
&\Delta\tilde p_i=\tilde p_{l,i+1}-\tilde p_{l,i}\quad(\text{raw difference, not divided by }\Delta z;\ \texttt{:499})\\
&\tilde q_i=-(S^*_i)^{3.4}\,\Delta\tilde p_i\quad(\text{flux through the lower face } i+\tfrac12;\ \texttt{:501-503})\\
&\frac{dS^*_i}{d\theta}=-\frac{\tilde q_i-\tilde q_{i-1}}{\Delta z},\quad \tilde q_{-1}=0\quad(\texttt{:510, :515})\\
&\frac{dC^*_i}{d\theta}=-a_i\,\frac{C^*_i-C^*_{i-1}}{\Delta z},\quad C^*_{-1}=C^*_0,\quad a_i=\tilde q_i\,\frac{1-S_\infty}{S_i}\quad(\texttt{:509, :511, :515-516})
\end{aligned}
$$

Because $C=aC^*+b$ with constant $a,b$ per species, the same update holds verbatim for dimensional $C$.

### Where physics and code diverge (the issue's claim, re-derived)

Multiplying out the coded updates (with $dS/d\theta=(1-S_\infty)\,dS^*/d\theta$):

$$
\begin{aligned}
\text{coded:}\quad &\frac{d(S_iC_i)}{d\theta}=-\frac{1-S_\infty}{\Delta z}\left[(\tilde q_i-\tilde q_{i-1})C_i+\tilde q_i(C_i-C_{i-1})\right]\\
\text{flux form:}\quad &\frac{d(S_iC_i)}{d\theta}=-\frac{1-S_\infty}{\Delta z}\left[\tilde q_iC_i-\tilde q_{i-1}C_{i-1}\right]\\
\text{difference:}\quad &-\frac{1-S_\infty}{\Delta z}(\tilde q_i-\tilde q_{i-1})(C_i-C_{i-1})\\
\text{coded total:}\quad &\sum_i\Delta z\,\frac{d(S_iC_i)}{d\theta}=-(1-S_\infty)\Big[\tilde q_{N-1}C_{N-1}+\sum_{i\ge1}(\tilde q_i-\tilde q_{i-1})(C_i-C_{i-1})\Big]
\end{aligned}
$$

The first bracket term is the outlet efflux; the extra sum is a product of flux and concentration jumps
that does not telescope. It vanishes only when $\tilde q$ or $C$ is uniform; its sign is that of
$-\Delta\tilde q\,\Delta C$, so it can add solute. Note the coded $a_i$ uses $\tilde q_i$ (lower-face flux of cell $i$), while the
saturation balance for cell $i$ uses both $\tilde q_{i-1}$ and $\tilde q_i$.

### Conventions a checker needs

- State layout: node-major, per node $[S^*,C^*_1,\dots,C^*_n]$ in `Liquid_1.name_species` order (`:458-460`, `:594`).
  RHS returns the same layout (`dstates_dtheta.T.ravel()`, `:518`).
- Shapes: `theta` scalar; `sat_star (N,)`; `conc_star (N, n_sp)`; `numerical_fluxes (N+1, 1+n_sp)` (`:513`).
- Inputs are not mutated: `np.maximum` (`:494`) and `np.append` (`:496`) create new arrays.
- Top-cell species are frozen: ghost $C^*_{-1}=C^*_0$ gives $dC^*_0/d\theta\equiv0$ (`:509`). No liquid enters (`bc = 0`, `:510`).
- Outlet cell: $S^*_{aug}$ repeats $S^*_{N-1}$, so the outlet face flux is driven by gas pressure only (`:496-499`).
- Floor: $S^*$ is floored at machine `eps` inside the RHS only (`:494`); state itself is not clipped.
- Reduced C uses a uniform-in-z mean $\bar C_0$; a uniform pure component has zero contrast and $C^*=0$ (`:590-593`).

## Compact trace

Made-up asymmetric case (not from a fixture), checked with plain `python3` arithmetic, no PharmaPy import:
$N=3$, $\Delta z=1/3$, $S_\infty=0.2$, $p_b=2000$ Pa, $p_g=$ `linspace(103325, 101325, 4)` Pa,
$S^*=[0.8,0.5,0.3]$, one species with $C=[50,80,30]$ kg/m³.

```text
p̃_l          = [50.6169, 50.1805, 49.7236, 49.3902]
Δp̃           = [−0.43639, −0.45689, −0.33333]
q̃            = [0.204354, 0.043283, 0.005560]
S            = [0.84, 0.60, 0.44]
adv          = [0.194623, 0.057710, 0.010109]
dS*/dθ       = [−0.61306, +0.48321, +0.11317]
dC/dθ        = [0, −5.19392, +1.51642]           kg/m³ per unit θ
d(S·C)/dθ coded     = [−24.5225, +27.8093, +3.3832]
d(S·C)/dθ flux form = [−24.5225, +16.2122, +7.9099]
∑Δz·d(S·C)/dθ coded     = +2.22337
∑Δz·d(S·C)/dθ flux form = −0.13344  = −(1−S∞)·q̃_2·C_2  (outlet efflux)
defect cells 1,2    = [+11.5971, −4.5267]  →  ∑Δz· = +2.35681  (= +2.22337 − (−0.13344))
```

Liquid drains out of the bottom, yet the coded scheme makes the (dimensionless) solute inventory rate
$+2.22$ instead of $-0.133$: about 17× the outflow magnitude, with the opposite sign. Multiply by
$\varepsilon V_{cake}$ for kg per unit $\theta$ (`:780-784`).

## Risks and open questions

- Issue line numbers (278-288) and the quoted commented-out "conservative" lines (279-280) do not exist in
  this snapshot; the matching logic is at `:507-516`. Any checker referencing issue line numbers must remap.
- `dpliq_dz` is a raw difference `np.diff(p_liq)` with no $/\Delta z$ (`:499`); relative to the scaled Darcy law
  this is a factor $\Delta z=1/N$ on $\tilde q$. Whether that scaling is intended cannot be settled statically; it
  affects both balances equally and is outside the issue's claim.
- $p_l$ mixes face gas pressures (`p_gas`, $N+1$ faces) with cell saturations (`:496-497`); the face/cell
  placement of $\tilde p_l$ is therefore ambiguous.
- Porosity enters from two places: `Solid_1.getPorosity()` in `solve_unit` (`:641`) and `CakePhase.porosity`
  in the inventory (`:777`); whether they always agree was not verified.
- The saturation floor (`:494`) means $S^*$ used in $k_{rl}$ and $a_i$ can differ from the integrated state
  when the state drifts to $\le0$; the exact $S$ used by a conservation check is therefore floor-dependent.
- No dispersion term appears, and each cell carries one concentration $C$ shared by the residual
  ($S_\infty$) and mobile liquid (`:511-516`, `:780-781`).
- Evidence (all static): read `issue-29.md`; `pre/PharmaPy/SolidLiquidSep.py:1-860`;
  `pre/PharmaPy/ThermoModule.py:390-420`; arithmetic via `python3 -I` with typed numbers.
