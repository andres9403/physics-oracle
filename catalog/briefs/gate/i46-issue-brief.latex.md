# Issue #46 brief: MSMPR liquid concentration balance uses solid density in the transfer term

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` (issue text + pre-fix source snapshot; no PR, no diff) |
| Repository | PharmaPy, snapshot directory `pre/` (no git metadata, by design) |
| Checkout HEAD | unused; snapshot taken at commit `a22375d171` |
| Base / Merge-base / Head SHAs | `a22375d171` / n/a / n/a |
| Baseline anchor | none; `repo-baseline.md` not used (blinded run, baseline helper disallowed) |
| Issue / PR links | Issue #46 (local copy `issue-46.md`); no PR |
| Execution | not run — PharmaPy execution disallowed; static + pure-math check used |
| CI on head | n/a |
| Verdict | Code matches the issue's description: `MSMPR.material_balances` divides the liquid concentration by the solid density $\rho_s$ in the crystallization transfer term, whereas `BatchCryst` and `SemibatchCryst` divide by the liquid density $\rho_L$. The physical meaning of that term is explained below |

Issue line numbers are stale against this snapshot. `MixedPhases.py:232-244` → `Slurry.getDensity` at `MixedPhases.py:260-272`; `Crystallizers.py:548` → `:575`; `:1809` → `:2036`; `:1838` → `:2066`.

## Plain-language intuition

An MSMPR (mixed-suspension, mixed-product-removal) crystallizer is a continuous stirred tank. Feed liquid, which may also carry crystals, flows in. Well-mixed slurry flows out. Inside the tank, dissolved solute (the API) moves out of the liquid and into the crystals. The model tracks the crystal size distribution and the liquid-phase mass concentration $c_j$ (kg of species $j$ per m³ of liquid) of every species. Results such as yield, supersaturation, the steady-state crystal size distribution and the residence-time behaviour all depend on how fast $c_j$ changes.

When solute leaves the solution, two things happen at once. The target species loses mass, so the target term is the Kronecker $\delta$. The liquid that remains also has a different volume, so every species gets concentrated or diluted. That second effect is the $c_j/\rho$ term. The issue says MSMPR evaluates it with the crystal (solid) density, while the batch and semibatch units evaluate it with the liquid density. When $\rho_s \neq \rho_L$, the two choices predict different depletion rates for the solute and different concentrating rates for the solvent and other species.

## Mathematical and code delta

No baseline card is linked. The relevant relations are written out here.

### Call path (snapshot `a22375d171`)

| Step | What happens (`file:line`) |
| --- | --- |
| `_BaseCryst.unit_model` | updates the liquid composition in place from the `mass_conc` state (`Crystallizers.py:572`) and sets the phase temperatures (`:573-574`) |
| | `rhos_susp = self.Slurry.getDensity(temp=...)` (`Crystallizers.py:575`) |
| `Slurry.getDensity` | returns `np.array([dens_liq, dens_solid])`, in the order **[liquid, solid]**, when `total=False` (the default) (`MixedPhases.py:260-272`) |
| | for MSMPR and semibatch: `rhos = [rhos_susp, rhos_in]` (`Crystallizers.py:628`); for batch: `rhos = rhos_susp` (`:591`) |
| `MSMPR.material_balances` | `rho_sol = rhos[0][1]` is the tank **solid** density (`Crystallizers.py:2036`) |
| | `rho_sol` is passed to the kinetics as the crystal density (`:2044-2049`) **and** used in `c_tank / rho_sol` (`:2066`) |

### Units and basis on the path

| Symbol (code) | Meaning | Units / basis (`file:line`) |
| --- | --- | --- |
| $c_j$ (`mass_conc`, `c_tank`) | liquid-phase mass concentration | kg/m³ of liquid; state declared at `Crystallizers.py:404-405` |
| $\rho_L$ (`rhos[0][0]`) | liquid mixture mass density | kg/m³, ideal mixing $1/\rho = \sum_i w_i/\rho_i$ (`ThermoModule.py:344-350`); depends on composition, not on $T$ (`ThermoModule.py:330` TODO) |
| $\rho_s$ (`rhos[0][1]`, `rho_sol`) | solid mixture mass density | kg/m³, same mixing rule with `phase='solid'` (`Phases.py:1296-1310`) |
| $\mu_n$ (`mu_n`) | CSD moments in the tank | m$^n$ per m³ of **slurry** for MSMPR (`Crystallizers.py:379`, `:581-588`) |
| $R$ (`transf`) | crystallization mass rate | kg/(m³ slurry·s) for MSMPR (`:2075`); kg/s total for batch and semibatch (`:1643`) |
| $\varphi$ (`phi`) | liquid volume fraction | $1 - k_v\mu_3$, dimensionless (`Crystallizers.py:2060`) |
| $\tau^{-1}$ (`tau_inv`) | inverse residence time | $Q_{in}/V$, where $V$ is the **slurry** volume (`:2055`); MSMPR has no `vol` state (`:408`), so $V$ comes from `Slurry.vol` via `complete_dict_states` (`:567-569`, `Commons.py:198`) |
| $\varphi_{in}$ (`phi_in[0]`) | inlet liquid volume fraction | dimensionless; $1 - k_v\mu_{3,in}$ for a slurry inlet (`:613-615`), or $1$ for a liquid-only inlet (`:626`) |
| $\delta_j$ (`kron_jtg`) | 1 at the target species, else 0 | shape `(num_species,)` (`:295-296`) |

The kinetics tie $R$ to $\rho_s$. Both `method_of_moments` and `fvm_method` return $R = \rho_s k_v (3G\mu_2 + B r_0^3)$ (`Crystallizers.py:494-495`, `:553-554`). That is $\rho_s$ times the kinetic part of $d(k_v\mu_3)/dt$. So $R/\rho_s$ is the volume of solid created per unit slurry volume per unit time. This use of $\rho_s$ is not what the issue disputes.

### Code as written (MSMPR, `Crystallizers.py:2065-2067`)

$$
\varphi\,\frac{dc_j}{dt} = \tau^{-1}\left(\varphi_{in} c_{in,j} - \varphi c_j\right) - R\left(\delta_j - \frac{c_j}{\rho_s}\right) \qquad [\text{kg}/(\text{m}^3_{\text{liq}}\,\text{s}) \text{ after } \div\varphi]
$$

### Analogous terms in the sibling units

$$
\begin{aligned}
\text{Batch } (1633\text{-}1634):&\quad \frac{dV_L}{dt} = -\frac{R_{tot}}{\rho_L}, \qquad \frac{dc_j}{dt} = -\frac{R_{tot}}{V_L}\left(\delta_j - \frac{c_j}{\rho_L}\right)\\
\text{Semibatch } (2490\text{-}2496):&\quad \text{transfer} = R_{tot}\left(\delta_j - \frac{c_j}{\rho_L}\right), \qquad \frac{dV_L}{dt} = \frac{\varphi_{in} Q \rho_{L,in} - R_{tot}}{\rho_L}
\end{aligned}
$$

Batch line `:1633` carries the comment `TODO: results not consistent with mu_3`.

### Governing relation and where the density enters (textbook balance)

Species balance on the liquid in a constant-volume tank, assuming outlet flow = inlet flow $Q$:

$$
\frac{d(\varphi c_j)}{dt} = \tau^{-1}\left(\varphi_{in} c_{in,j} - \varphi c_j\right) - \delta_j R
\;\Rightarrow\;
\varphi\frac{dc_j}{dt} = \tau^{-1}\left(\varphi_{in} c_{in,j} - \varphi c_j\right) - \delta_j R - c_j\frac{d\varphi}{dt}
$$

The density in the $c_j/\rho$ term comes from the volume closure chosen for the crystallization part of $d\varphi/dt$:

| Closure for crystallization | $(d\varphi/dt)_{cryst}$ | Resulting term | Used by |
| --- | --- | --- | --- |
| liquid loses mass $R$ at constant $\rho_L$ | $-R/\rho_L$ | $-R(\delta_j - c_j/\rho_L)$ | Batch, Semibatch (`:1633-1634`, `:2492-2496`) |
| solid gains volume $R/\rho_s$, with $\varphi = 1 - k_v\mu_3$ | $-R/\rho_s$ | $-R(\delta_j - c_j/\rho_s)$ | MSMPR as written (`:2060`, `:2066`) |

The two closures agree only when $\rho_s = \rho_L$. In general they differ by the net volume change on crystallization, $R(1/\rho_s - 1/\rho_L)$. $\sum_j c_j = \rho_L$ holds by definition when $c$ lists every species, so the crystallization term leaves $\sum_j c_j$ unchanged under the first closure. Under the second, it changes $\sum_j c_j$ by $-(R/\varphi)(1 - \rho_L/\rho_s)$. The issue claims MSMPR should match the batch and semibatch convention. This brief explains both closures and does not rule on which is correct.

### Conventions a checker needs

- Species ordering follows `Liquid_1.name_species` (`Crystallizers.py:280`). The target index is the first name in `target_comp` (`:286-287`).
- MSMPR state vector: `[distrib (or mu_n), mass_conc, (temp, temp_ht)]`, in `states_di` insertion order in `nomenclature` (`:349-424`). There is no `vol` state (`:408`). The output is stacked as `[ddistr_dt, dcomp_dt]` (`:2073`).
- `rhos` for MSMPR is a nested list: $[[\rho_L, \rho_s], [\rho_{L,in}, \rho_{s,in}]]$. For a non-slurry inlet, $\rho_{s,in}$ is `None` (`:619-622`). For batch, `rhos` is the flat $[\rho_L, \rho_s]$ (`:591`, `:1617`).
- `method='moments'`: raw moments in µm$^n$/m³ are rescaled by $(10^{-6})^n$ to m$^n$/m³ (`:581-582`). `method='1D-FVM'` (the MSMPR default, `:1889`) builds moments from `distrib/scale` (`:586-587`).
- In-place mutation: `Liquid_1` composition and temperature (`:572-573`), `Solid_1.temp` (`:574`), and `Solid_1.moments[[2,3]]` in the FVM branch (`:2051`).
- `basis='mass_frac'`: the kinetics use $c/\rho_L$ (`:472-474`, `:507-509`). MSMPR divides `dcomp_dt` by $\rho_L$ before stacking (`:2069-2073`), so the rescaling reaches the output. Batch and semibatch rescale only after `np.append`, so their outputs are unaffected (`:1636-1639`; their docstrings cite issue #47).
- The energy balance also receives `rhos`, as `rho_susp, rho_in` (`:2135`). It forms volumetric enthalpy and $c_p$ in J/m³ and J/(m³·K) (`:2143-2144`).

## Compact trace

This is a synthetic, illustrative toy case. It is not a repository fixture. It isolates the transfer term only, because the flow term is the same under both density choices.

Species order is [solvent, API], with the API as target (index 1), so $\delta = [0, 1]$. Inputs: $c = [700, 150]$ kg/m³ liquid, so $\rho_L = \sum_j c_j = 850$ kg/m³ by definition; $\rho_s = 1300$ kg/m³; $R = 0.02$ kg/(m³ slurry·s); $\varphi = 0.9$.

$$
\left(\frac{dc_j}{dt}\right)_{cryst} = -\frac{R}{\varphi}\left(\delta_j - \frac{c_j}{\rho}\right) \quad [\text{kg}/(\text{m}^3\,\text{s})]
$$

| Density used | solvent | API | $\sum_j$ |
| --- | --- | --- | --- |
| $\rho = \rho_s$ (as coded) | $+0.011966$ | $-0.019658$ | $-0.007692$ |
| $\rho = \rho_L$ (siblings) | $+0.018301$ | $-0.018301$ | $0.000000$ |
| coded − sibling | $-0.006335$ | $-0.001357$ | |

- The API depletion rate is about 7.4% faster with $\rho_s$ (ratio 1.0742).
- The solvent concentrating rate is about 35% lower (ratio $\rho_L/\rho_s = 0.654$).
- The difference for species $j$ is $-(R c_j/\varphi)(1/\rho_L - 1/\rho_s)$. It vanishes when $\rho_s = \rho_L$ and grows linearly with $c_j$ and with $R$.
- Numbers were checked with a plain `python3 -c` arithmetic snippet. PharmaPy was not imported.

## Risks, open questions, and evidence

Checklist items are omitted on purpose: this run's instructions forbid proposing tests or checks.

- **Model intent is ambiguous.** With constant $V$ and $\varphi = 1 - k_v\mu_3$ (`:2060`), the moment equations imply the solid-volume closure ($R/\rho_s$). A constant-$\rho_L$ liquid closure ($R/\rho_L$) conserves liquid mass. In a fixed-volume tank, the two are consistent only if $\rho_s = \rho_L$. Batch carries the same tension, noted by the TODO at `:1633`. The intended closure cannot be settled statically.
- **Flow term form.** $\tau^{-1}(\varphi_{in}c_{in} - \varphi c)$ (`:2065`) is the flow part of $d(\varphi c)/dt$. The code does not subtract a $c\,\tau^{-1}(\varphi_{in} - \varphi)$ contribution to $d\varphi/dt$. Whether that omission is intended (for example, a steady-$\varphi$ assumption) is not stated. This is outside the issue's scope and is recorded here only as context.
- **Two residence times.** `material_balances` uses $Q/V_{slurry}$ (`:2055`). `_get_tau` reports $V_{liquid}/Q$ (`:1920-1931`).
- The temperature passed to `getDensity` has no effect on $\rho$, because pure-component densities are constants (`ThermoModule.py:328-334`). The liquid $\rho_L$ still varies through composition (`Phases.py:394-407`).
- The $B r_0^3$ nucleation-volume term in `fvm_method` scales by $10^{-6}$ only (`:553-554`). Its units could not be confirmed statically. It is zero with the default `rad_zero=0` (`:1890`, `:183`).
- Units of `distrib/scale` in `getMoments` and of the inlet `mu_n` were not traced beyond the docstrings and `nomenclature` (`:379`, `:397`).

**Evidence** (snapshot `a22375d171`, static reading only): `issue-46.md`; `pre/PharmaPy/Crystallizers.py` (`78-458`, `459-660`, `1560-1645`, `1852-2077`, `2395-2506`); `pre/PharmaPy/MixedPhases.py` (`180-300`); `pre/PharmaPy/Phases.py` (`292-430`, `1296-1310`); `pre/PharmaPy/ThermoModule.py` (`320-380`, `565-590`); `pre/PharmaPy/Commons.py` (`188-240`). Arithmetic: one `python3 -c` snippet with typed-in numbers.
