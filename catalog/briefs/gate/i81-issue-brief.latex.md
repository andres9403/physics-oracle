# Issue #81 brief: Drying gas balance, Darcy velocity, and single-node init

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` |
| Repository | PharmaPy (snapshot directory `pre/`, no git history) |
| Checkout HEAD | unused; snapshot of commit `58bbe0ff56` (pre-fix) |
| Base / Merge-base / Head SHAs | `58bbe0ff56` / n.a. / n.a. (no PR) |
| Baseline anchor | none; no `repo-baseline.md` used or created (blinded run) |
| Issue / PR links | Issue #81 (text supplied locally); no PR |
| Execution | not run (by rule); static reading + pure-arithmetic check used |
| CI on head | n.a. |
| Verdict | All three code patterns the issue describes are present in the snapshot, at line numbers shifted about +52 to +77 from the ones the issue cites (map below) |

## Plain-language intuition

After filtration, a wet crystal cake sits on a filter and warm gas is pushed down through it under a pressure drop. Liquid trapped in the pores evaporates into the gas and is carried out the bottom. PharmaPy's `Drying` unit integrates that transient on a 1-D axial grid: per node it tracks liquid saturation, gas and liquid compositions, and gas and solid temperatures. Users read off drying time, moisture profiles, and outlet gas composition.

The issue makes three claims. (1) The gas flow rate through the cake ignores how much of the pore space is blocked by liquid: the code computes a relative-permeability factor and then never uses it, and divides instead by the cake-average saturation. (2) The source term that adds evaporated vapour to the gas composition has one more $1/(1-S)$ factor than the gas-phase accumulation term elsewhere in the same model. (3) When the cake is given as one uniform node, the initial state vector is built without the solid-temperature column, so its width does not match what the right-hand side expects. Claims (1) and (2) bias every node's gas composition and temperature; claim (3) breaks start-up.

## Mathematical and code delta

No `repo-baseline.md` exists for this run. Paths are relative to the snapshot root. The issue's line numbers come from an older revision:

| Issue cites | Snapshot location | Content |
| --- | --- | --- |
| 225 | `PharmaPy/Drying_Model.py:277` | `states.reshape(-1, 3 + num_comp + num_volatiles)` |
| 239-244 | `PharmaPy/Drying_Model.py:291-296` | `sat_red`, `k_ra`, commented k_ra line, active `vel_gas` |
| 324, 332, 334, 336 | `PharmaPy/Drying_Model.py:400, 408, 410-411, 413` | `epsilon_gas`, `convection`, `transfer_gas`, `total_mass_correction` |
| 362, 387 | `PharmaPy/Drying_Model.py:439, 464` | `denom_gas`, `conv_term` (energy) |
| 463-475 | `PharmaPy/Drying_Model.py:537-552` | uniform-composition init branches |
| 520, 575 | `PharmaPy/Drying_Model.py:597, 652` | `k_perm`, first `model(0, y0)` call |

**Call path.** `Drying.solve_unit` (`:502`) builds `states_prev` (`:537-570`), sets `k_perm`, `a_V`, `dPg_dz`, `pres_gas`, `s_inf` (`:597-632`), calls `unit_model` once (`:652`), then passes it to CVode as the RHS (`:638`, `:656`). `unit_model` (`:254`) computes `vel_gas` (`:295`), `rho_gas` (`:300`), the mass-basis `dry_rate` (`:318-323`), then calls `material_balance` (`:345`) and `energy_balance` (`:425`).

**Defect 1: Darcy gas velocity.** Textbook two-phase Darcy (superficial gas velocity) with Kozeny–Carman permeability:

$$
\begin{aligned}
u_g &= \frac{k\,k_{rg}(S_e)}{\mu_g}\,\frac{\Delta P}{L} &&[\mathrm{m/s}]\\
k &= \frac{1}{\alpha\,\rho_s\,(1-\varepsilon)} &&[\mathrm{m^2}]\ (\texttt{Drying\_Model.py:597})\\
\alpha &= \sum_j \phi_j\,\frac{180\,(1-\varepsilon)}{\varepsilon^3 x_j^2 \rho_s} &&[\mathrm{m/kg}]\ (\texttt{MixedPhases.py:572-597},\ x\ \text{in m})\\
S_e &= \max\!\left(0,\ \frac{S-S_\infty}{1-S_\infty}\right) &&(\texttt{:291-292})\\
k_{rg} &= (1-S_e)^2\,\bigl(1-S_e^{1.4}\bigr) &&(\texttt{:293; unused})\\
u_{\text{code}} &= \frac{\Delta P/L}{\alpha\,\mu_g\,\rho_s\,(1-\varepsilon)}\cdot\frac{1}{\overline{S}_z} = \frac{k}{\mu_g}\frac{\Delta P}{L}\cdot\frac{1}{\overline{S}_z} &&(\texttt{:295-296})
\end{aligned}
$$

$k_{rg}$ has the Brooks–Corey non-wetting form $(1-S_e)^2\bigl(1-S_e^{(2+\lambda)/\lambda}\bigr)$; exponent 1.4 corresponds to $\lambda=5$. $k_{rg}\to0$ as $S_e\to1$ and $k_{rg}\to1$ as $S_e\to0$. The active line has no `k_ra` and a factor $1/\overline{S}$ (`1/np.mean(satur)`) that is a *scalar over all nodes* (`np.mean(satur)`), while `visc_gas` is per node, so `vel_gas` has shape `(num_nodes,)`. The commented line `:294` is the `k_perm·k_ra·dPg_dz/visc_gas` form. `vel_gas` is used at `:408` (y convection), at `:464` (energy convection), and goes into `energy_balance` via `:333`. Contrary to the issue's item 1, it does **not** appear in the `transfer_gas` denominator (`:410-411`).

**Defect 2: gas species source.** Textbook mass balance for species `i` in the gas pores (mass fraction $y_i$, $\varepsilon_g=\varepsilon(1-S)$, $N_i$ in kg per m³ bed per s):

$$
\begin{aligned}
&\frac{\partial(\varepsilon_g\rho_g y_i)}{\partial t}+\frac{\partial(u\,\rho_g y_i)}{\partial z}=N_i\\
&\text{expanded with } \rho_g,\ u \text{ locally constant:}\quad
\frac{\partial y_i}{\partial t}=-\frac{u}{\varepsilon_g}\frac{\partial y_i}{\partial z}+\frac{N_i}{\varepsilon_g\rho_g}+\frac{y_i}{1-S}\frac{\partial S}{\partial t}\\
&\text{code: } \texttt{convection}=-\frac{u}{\varepsilon_g}\frac{dy}{dz}\ (\texttt{:408}),\quad
\texttt{transfer\_gas}=\frac{N_i}{\varepsilon_g\,\rho_g\,(1-S)}\ (\texttt{:410-411}),\quad
\texttt{total\_mass\_correction}=\frac{y_i}{1-S}\frac{dS}{dt}\ (\texttt{:413})
\end{aligned}
$$

So the code's source carries $1/\bigl(\varepsilon(1-S)^2\rho_g\bigr)$, while the single-$(1-S)$ coefficient $\varepsilon_g\rho_g$ appears in `denom_gas` $=c_{v,g}\,\varepsilon_g\,\rho_g$ (`:438-439`). The liquid side uses the same constant-density expansion consistently: $dS/dt=-\sum N/(\rho_l\varepsilon)$ (`:392`), $dx_i/dt=-\tfrac{1}{S}\bigl(N_i/(\rho_l\varepsilon)+x_i\,dS/dt\bigr)$ (`:394-396`). The expanded form above leaves out the total-gas continuity ($\sum N$ added to the gas mass), so it is one modelling choice, not the only valid one.

**Defect 3: single-node init.** In `if x_liq_init.ndim == 1` (`:537`), when `len(satur_init) == 1`, the else-branch builds `(satur_init, y_gas_init, x_liq_init, temp_gas_init)` (`:549`) without `temp_cond_init`. Width is $w=2+n_{\text{comp}}+n_{\text{vol}}$, tiled to `(num_nodes, w)` (`:552`). The sibling branch (`:541-545`) and the 2-D branch (`:565-567`) both include `temp_cond_init`. `unit_model` reshapes to width $w+1$ (`:277`). Because $\gcd(w,w+1)=1$, $N_z w$ is divisible by $w+1$ only when $N_z$ (`num_nodes`) is a multiple of $w+1$. Otherwise `reshape` raises; if it is a multiple, it yields $N_z w/(w+1)$ rows with shifted columns. `:587` slices `states_prev` before the reshape and does not fail.

**Units and basis on the path**

| Quantity | Units / basis (`file:line`) |
| --- | --- |
| `satur` $S$ | pore-volume liquid fraction, 0-1, per node (`MixedPhases.py:533-535`) |
| `y_gas`, `x_liq` | **mass** fractions; `y_gas` all `num_comp` species, `x_liq` volatiles only (`Drying_Model.py:156-160, 210-213`) |
| `dry_rate` | molar $k_y a_V (y^*-y)$ in mol/m³/s, `y` as mole fractions (`:223-227`); times $M_w/1000$ → kg/m³/s (`:250-252, 322`); clipped $\ge0$ (`:233`) |
| `k_y` | 1e-3 mol/(s·m²) (`:72`); $a_V=\mu_2(1-\varepsilon)/\mu_3$ m²/m³, no explicit shape factor (`:608`) |
| `rho_gas` | $P\,\bar M/(R T\cdot1000)$ kg/m³, per node; `pres_gas` is linear top→bottom (`:300, 621`) |
| `rho_liq` | $1/\sum_i(x_i/\rho_i)$ over volatiles, recomputed each RHS call, stored on `self` (`:301-302`) |
| `dPg_dz` | $(\Delta P-\Delta P_{\text{medium}})/L$ Pa/m, constant in time; split uses single-phase cake resistance $\alpha\rho_s(1-\varepsilon)L$ (`:613-620`) |
| `visc_gas` | Wilke mixing of JSON `visc_gas` (`ThermoModule.py:342-372`); unit of the JSON values not verified |
| $y^*$ | $\gamma x p_{\text{sat}}/P$ with `x` converted to mole fractions (`Drying_Model.py:188-201`) |
| `s_inf` | $0.155\,(1+0.031\,\mathrm{Ca}^{-0.49})$, volume-weighted (`SolidLiquidSep.py:99-131`) |

**Conventions.** Per-node state layout is `[S, y_gas(num_comp), x_liq(num_volatiles), T_gas, T_cond]` (`:145-146, 277-285`). Species order is `Liquid_1.name_species` (`:124-129`); volatiles are the indices not in `supercrit_names` (`:508-511`). Grid: node 0 is the top (inlet, highest `pres_gas`); upwind ghost value is the inlet composition (`SolidLiquidSep.py:55-58`, `Drying_Model.py:404`). **In-place mutation:** `states_reord` is a reshape (view) of the state vector, and `x_liq[:, -2] = 0` (`:283`) and the saturation clip to $[\epsilon_{\text{mach}},1-\epsilon_{\text{mach}}]$ (`:381-382`) write into it. The clip runs *after* `vel_gas` (`:295`), so Darcy sees unclipped `S` while energy sees clipped `S`. `Cake(saturation=None)` defaults to `ones(len(z_external))` (`MixedPhases.py:549-550`), so the single-node branch needs an explicit length-1 saturation.

## Compact trace

Illustrative made-up numbers, checked with plain Python arithmetic (no PharmaPy). Take 3 nodes, $S=[0.95,0.60,0.30]$, $S_\infty=0.155$, $\alpha=10^{10}$ m/kg, $\rho_s=1500$ kg/m³, $\varepsilon=0.4$, $\mu_g=1.8\times10^{-5}$ Pa·s, $\Delta P/L=5\times10^{6}$ Pa/m.

$$
k=\frac{1}{10^{10}\cdot1500\cdot0.6}=1.111\times10^{-13}\ \mathrm{m^2},\qquad
\frac{k}{\mu_g}\frac{\Delta P}{L}=0.03086\ \mathrm{m/s},\qquad
\overline{S}=0.6167\Rightarrow u_{\text{code}}=1.6216\times0.03086=0.05005\ \mathrm{m/s}
$$

| node | $S$ | $S_e$ | $k_{rg}$ | $k\,k_{rg}\,\Delta P/(L\mu_g)$ | code / $k_{rg}$-form |
| --- | --- | --- | --- | --- | --- |
| 0 | 0.95 | 0.9408 | $2.90\times10^{-4}$ | $8.95\times10^{-6}$ m/s | 5659 |
| 1 | 0.60 | 0.5266 | 0.1328 | $4.10\times10^{-3}$ m/s | 12.2 |
| 2 | 0.30 | 0.1716 | 0.6281 | $1.94\times10^{-2}$ m/s | 2.58 |

Uniform-$S$ limits of $1/S$ vs $k_{rg}$: $S=0.999$: 1.001 vs 0.0; $S=0.5$: 2.0 vs 0.250; $S=0.2$: 5.0 vs 0.882; $S=S_\infty=0.155$: 6.45 vs 1.0.

Gas source at one node: $N=2\times10^{-3}$ kg/(m³·s), $\varepsilon=0.4$, $S=0.9$, $\rho_g=1.2$ kg/m³.

$$
\frac{N}{\varepsilon(1-S)\rho_g}=\frac{2\times10^{-3}}{0.04\cdot1.2}=0.0417\ \mathrm{s^{-1}},\qquad
\text{code: }\frac{0.0417}{1-S}=0.417\ \mathrm{s^{-1}}\ (\times10),\qquad
\frac{1}{1-S}\Big|_{S=0.95,\,0.60,\,0.30}=20,\ 2.5,\ 1.43
$$

Init width, with `num_comp = 3`, `num_volatiles = 2`: $w=7$, so RHS expects 8 columns. `num_nodes = 50` gives 350 elements, $350/8=43.75$, and `reshape` raises. `num_nodes = 40` gives $280/8=35$ rows, so the reshape succeeds but the columns are misaligned.

## Risks and reviewer checklist

Per this run's scope, there is no checklist (no checks or fixes are proposed). These are the open questions and coupling risks:

- **Line drift.** The issue's line numbers and some of its wording describe an older revision. For example, the snapshot already converts `dry_rate` to a mass basis before `material_balance` (`:317-323`), which bears on the issue's reference to #21.
- **`vel_gas` consumers.** The issue lists the `transfer_gas` denominator as a consumer. In the snapshot `vel_gas` reaches only y-convection (`:408`) and energy convection (`:464`).
- **Saturation floor.** The issue says `mean(S)` floors near $S_\infty\approx0.155$. Statically, $S$ is clipped only at `eps` (`:381`), and with the default `eta_fun ≡ 1` (`:81-82`) nothing in the snapshot explicitly stops drying at $S_\infty$. The real floor depends on `eta_fun` and the run.
- **`s_inf` input units.** `get_sat_inf` receives `Solid_1.x_distrib` unscaled (`Drying_Model.py:625`, `* 1e-6` commented out). `Cake.get_alpha` scales the same array by `1e-6` (`MixedPhases.py:576`), which suggests µm. If so, $\mathrm{Ca}$ is about $10^{12}$ too large and $S_\infty$ collapses to about 0.155. That changes $S_e$ and $k_{rg}$.
- **Unverified property units.** $p_{\text{sat}}=10^{A-B/(T+C)}$ (`ThermoModule.py:510-519`) has to be in Pa to match $P$ in $y^*$ (`Drying_Model.py:199`), and the JSON `visc_gas` units were not checked. Both depend on data files that were not read.
- **Gas-balance form.** Whether the intended gas balance includes total-gas continuity (a $-y_i\sum N/(\varepsilon_g\rho_g)$ term) or the code's $+y_i\dot S/(1-S)$ term is a modelling choice the snapshot does not document.
- **Related terms outside #81.** `dTg_dz` already contains $\varepsilon_g\rho_g$ before `conv_term` multiplies by $\rho_g$ again (`:462-464`, cf. #37). The latent heat is multiplied by 2 (`:479`, cf. #24). `x_liq[:, -2] = 0` (`:283`, cf. #42). All three couple into any transient comparison.
- **CVode state mutation.** Whether CVode hands `unit_model` a buffer whose in-place edits persist could not be determined statically.

**Evidence** (snapshot `58bbe0ff56`, static): read `issue-81.md`; `PharmaPy/Drying_Model.py:1-660`; `PharmaPy/MixedPhases.py:521-600`; `PharmaPy/SolidLiquidSep.py:32, 55-131`; `PharmaPy/Phases.py:792-809`; `PharmaPy/ThermoModule.py:326-372, 510-545`. Commands: `sed`/`grep` over the snapshot, and `python3 -B -c` for the arithmetic above.
