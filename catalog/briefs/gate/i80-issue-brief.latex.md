# Issue #80 brief: `DynamicExtractor` inlet temperatures follow feed/solvent names, inlet compositions follow light/heavy roles

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` |
| Repository | PharmaPy (snapshot of a fork) |
| Checkout HEAD | unused; code read from a static snapshot at `bdbac472b2` (pre-fix, no git history) |
| Base / Merge-base / Head SHAs | n/a (no PR); inspected code = `bdbac472b2` |
| Baseline anchor | none; `repo-baseline.md` not used (blinded-experiment rule) |
| Issue / PR links | Issue #80 (text supplied locally); no PR |
| Execution | not run (experiment rule); static reading + pure-arithmetic check |
| CI on head | not checked |
| Line drift | the issue cites `159-167`, `311-323`, `355-357`; the same code sits at `336-347`, `549-567`, `610-620` in the snapshot |
| Verdict | Static reading matches the issue: inlet compositions are placed by light/heavy role, the two inlet temperatures by the dict keys `'feed'`/`'solvent'`. They line up only when the feed is the light phase |

## Plain-language intuition

`DynamicExtractor` models a counter-current, multistage liquid-liquid extractor. A feed stream and a solvent stream enter at opposite ends. Inside, the code tracks two liquid phases, "light" and "heavy", and does not use the stream names. At initialization it works out which inlet stream is the heavy phase by comparing molar densities. The light phase then moves up the stage index and the heavy phase moves down it. Each stage's energy balance adds the enthalpy carried in by the stream arriving from each neighbour. At the two ends, those arriving streams are the inlets, and each inlet's enthalpy should depend on its own composition and its own inlet temperature.

The issue reports that the code pairs the light inlet's composition with the feed temperature and the heavy inlet's composition with the solvent temperature, whichever stream is actually light. If the feed is the light phase, the pairing is consistent. If the feed is the heavy phase, each inlet composition is evaluated at the other stream's temperature. This matters only when the feed and solvent enter at different temperatures. The stage temperatures that come out of the energy balance are then shifted, and if the distribution coefficients depend on temperature, so is the separation.

## Mathematical and code delta

No `repo-baseline.md` is linked: the experiment rules forbid creating or reading `.review-local/`. All references are to `PharmaPy/DynamicExtraction.py` in the snapshot (`DE`) unless another file is named.

**Physical model in the code.** $N$ stages with constant flows: light $L$ and heavy $V$ are fixed at their inlet values (`DE:355-361`). Light moves from stage $j-1$ to $j$ and heavy from $j+1$ to $j$ (`DE:479-482`, `DE:559-561`). For $j=1,\dots,N$:

$$
\frac{dU_j}{dt} = L\,h_L(x_{j-1},T_{j-1}) + V\,h_H(y_{j+1},T_{j+1}) - L\,h_L(x_j,T_j) - V\,h_H(y_j,T_j)\quad[\text{J/s}]
$$

The inlet slots are $(x_0,T_0)$ = light inlet and $(y_{N+1},T_{N+1})$ = heavy inlet. The algebraic closure and the liquid molar enthalpy are:

$$
U_j = H_E\,h_H(y_j,T_j) + H_R\,h_L(x_j,T_j)\quad[\text{J}],\qquad h(z,T)=\sum_i z_i\int_{T_\text{ref}}^{T} c_{p,i}(T')\,dT'\quad[\text{J/mol}]
$$

$$
c_{p,i}(T)=\sum_k a_{ik}T^k\quad[\text{J/(mol K)}],\qquad T_\text{ref}=298.15\ \text{K}
$$

**Code mapping.**

| Symbol | Code (`file:line`) | Units / shape |
| --- | --- | --- |
| light, heavy role | `target_states['light_phase' / 'heavy_phase']`, set at `DE:614-620` | the string `'feed'` or `'solvent'` |
| $x_0$ (light inlet comp.) | `x_in = inputs[light]...['mole_frac']`, `DE:339` | mole frac [-], `(nc,)` |
| $y_{N+1}$ (heavy inlet comp.) | `y_in = inputs[heavy]...['mole_frac']`, `DE:340` | mole frac [-], `(nc,)` |
| `x_augm` $=[x_0;x_1..x_N]$ | `DE:344` | `(N+1, nc)` |
| `y_augm` $=[y_1..y_N;y_{N+1}]$ | `DE:345` | `(N+1, nc)` |
| `temp_augm` $=[T_\text{feed},T_1..T_N,T_\text{solvent}]$ | `DE:346-347` (by key, not by role) | K, `(N+2,)` |
| `h_light` = $h$(`x_augm`, `temp_augm[:-1]`) | `DE:551-553`, `basis='mole'` | J/mol, `(N+1,)` |
| `h_heavy` = $h$(`y_augm`, `temp_augm[1:]`) | `DE:555-557`, `basis='mole'` | J/mol, `(N+1,)` |
| $dU/dt$ residual | `duint_dt`, `DE:559-564` | J/s, `(N,)` |
| $U$ closure residual | `temp_eqns`, `DE:566-567` | J, `(N,)` |
| $L$, $V$ | `light_flows`, `heavy_flows`, `DE:349-361` | mol/s, `(N+1,)`, all equal |
| $H_R$, $H_E$ holdups | `fixed_vals['H_R'] = res.mol_light`, `['H_E'] = res.mol_heavy`, `DE:625-626`, `DE:403-404` | mol |

So `h_light[0]` uses `temp_augm[0]` $=T_\text{feed}$, and `h_heavy[N]` uses `temp_augm[N+1]` $=T_\text{solvent}$. Every other entry of `h_light` and `h_heavy` uses a stage temperature. The issue is therefore confined to the two inlet enthalpy terms: `light_flows[0]·h_light[0]` in stage 1 and `heavy_flows[N]·h_heavy[N]` in stage $N$. `temp_eqns` uses only stage temperatures (`h_heavy[:-1]`, `h_light[1:]`). `material_balances` unpacks `temp_augm` but never uses it (`DE:469`). Its distribution coefficients use the stage `temp` (`DE:473-475`).

**Role selection branch** (`DE:605-620`). `rhos_holdups = [rho_heavy, rho_light]` comes from a nested `BatchExtractor` (`DE:597-608`). The selector is $\text{idx\_raff}=\arg\min\lvert\rho_\text{holdups}-\rho_\text{feed}\rvert$. Heavy and light are ranked by **molar** density in mol/L (`Extractors.py:342-365`), not by mass density.

| `idx_raff` | light | heavy | slot 0: composition @ temp | slot $N+1$: composition @ temp |
| --- | --- | --- | --- | --- |
| 0 (feed $\approx$ heavy) | solvent | feed | $x_\text{solvent}$ @ $T_\text{feed}$ | $y_\text{feed}$ @ $T_\text{solvent}$ (mismatched) |
| 1 (feed $\approx$ light) | feed | solvent | $x_\text{feed}$ @ $T_\text{feed}$ | $y_\text{solvent}$ @ $T_\text{solvent}$ (consistent) |

**Enthalpy model** (`ThermoModule.py:301-355`, called through `Phases.py:595-608`). Sensible enthalpy only, with integrated polynomial `cp_liq` (`ThermoModule.py:318-324`). The temperature reference is 298.15 K (default `temp_ref`). There is no heat of mixing or excess enthalpy, and the activity model is not used. With `basis='mole'` the result is $\sum_i z_i\int c_{p,i}\,dT$ in J/mol (`ThermoModule.py:340-350`). A 2-D `mole_frac` is paired row by row with a temperature vector of the same length. A single row collapses to a scalar (`ThermoModule.py:352-353`). Both phases use the one property set of `Liquid_1` (`DE:551`, `DE:555`). $U$ is taken as $H$, with no $pV$ term (`DE:566`).

**Conventions for a checker.**

- Species order is `Liquid_1.name_species` (`DE:266`). The last-indexed species carries the normalization closures (`DE:510-513`).
- State vector is stage-major. Each stage holds `[x_i (nc), y_i (nc), u_int, temp]` (`DE:229-236`, `Commons.py:71-76`). Residuals use the same layout (`DE:421`). `x_i`, `y_i` and `temp` are algebraic; `u_int` is the only differential state (`DE:230-236`).
- `inputs` keys are the `Inlet` dict keys. Both `'feed'` and `'solvent'` must be present for `DE:346-347`, even though the setter accepts either key alone (`DE:278-282`).
- The `Inlet` setter merges as `inlet | self.inlets` (`DE:289`), so an already stored key wins over a newly passed one.
- Inlet values come from the stream attributes `temp`, `mole_flow` and `mole_frac` when there is no dynamic or upstream data (`Connections.py:147-166`, `Connections.py:239-245`).
- Initial stage temperatures all equal `Liquid_1.temp`, not either inlet temperature (`DE:644`).
- `get_augmented_arrays` builds new arrays and mutates nothing it receives (`DE:336-365`).

## Compact trace

This is an illustrative toy case, pure arithmetic, not a PharmaPy run. Two species have constant $c_p$: A = 150 and B = 80 J/(mol K). The densities give `idx_raff = 0`, so the feed is heavy and the solvent is light.

- Feed (heavy): $y_\text{in}=[0.7,0.3]$, $T_\text{feed}=330$ K, $V=5$ mol/s.
- Solvent (light): $x_\text{in}=[0.1,0.9]$, $T_\text{solvent}=290$ K, $L=3$ mol/s.
- Mixture heat capacities: $c_{p,L}=0.1\cdot150+0.9\cdot80=87$ and $c_{p,H}=0.7\cdot150+0.3\cdot80=129$ J/(mol K). $T_\text{ref}=298.15$ K.

| Quantity | code (`DE:346-347, 551-557`) | own inlet temperature | $\Delta$ |
| --- | --- | --- | --- |
| `h_light[0]` [J/mol] | $87(330-298.15)=2770.95$ | $87(290-298.15)=-709.05$ | $+3480$ |
| `h_heavy[N]` [J/mol] | $129(290-298.15)=-1051.35$ | $129(330-298.15)=4108.65$ | $-5160$ |
| Stage-1 inlet term [J/s] | $L\,h_L=8312.85$ | $-2127.15$ | $+10440$ |
| Stage-$N$ inlet term [J/s] | $V\,h_H=-5256.75$ | $20543.25$ | $-25800$ |
| Net inlet enthalpy [J/s] | $3056.10$ | $18416.10$ | $-15360$ |

$$
\Delta_\text{net}=(T_\text{feed}-T_\text{solvent})\,(L\,c_{p,L}-V\,c_{p,H})=40\,(261-645)=-15360\ \text{J/s}
$$

For a rough sense of scale, take $N=1$ with no mass transfer, so outlet $c_p$ equals inlet $c_p$. The adiabatic stage temperature is $(L c_{p,L}T_L+V c_{p,H}T_H)/(L c_{p,L}+V c_{p,H})$. That gives 318.48 K with each inlet at its own temperature and 301.52 K with the swapped temperatures, a gap of about 16.95 K. Two consequences of the closed form:

- The net error vanishes if $T_\text{feed}=T_\text{solvent}$, or if $L c_{p,L}=V c_{p,H}$.
- For $N>1$ the stage-1 and stage-$N$ errors land on different stages, so they are not zero individually even when the net is zero.

## Risks and reviewer checklist

**Scope and exposure**

- Only the `idx_raff == 0` branch (feed heavy, solvent light) is affected, and only when the inlet temperatures differ. An existing test reaches this branch (`tests/test_dynamic_extractor_stage_efficiency.py:303-304`), but both inlets there are at 298.15 K (`:263-277`, temps at `:268`, `:275`), so the temperature pairing is not exercised.
- The issue's "wrong separation" path needs a `k_fun` that depends on temperature. The material balance sees temperature only through the stage `temp` passed to `k_fun` (`DE:473-475`).
- The default `k_fun` passes `temp` into `getActivityCoeff` (`DE:154-158`). Whether the result varies with $T$ depends on the chosen activity model, which was not inspected.
- The issue also contains a suggested code change. This brief does not evaluate it.

**Open questions (not resolvable statically)**

- **Physical orientation.** The code is index-based and does not say whether stage 1 is the top or the bottom. The issue's "feed at the top / solvent at the bottom" wording is the issue's interpretation.
- **Phase assignment.** `idx_raff` compares each holdup phase's molar density with the feed's molar density at stream conditions (`DE:605-610`). Whether that ranking matches a mass-density notion of "heavy" for a given system was not checked. Neither was whether `list − scalar` at `DE:610` always broadcasts, which depends on the return type of `getDensity`.
- **Time-varying inlets.** With a `DynamicInlet` or upstream data, the shape of `temp_in[...]` at scalar `time` was not traced (`Connections.py:204-237`). `DE:346` assumes scalars or 1-element arrays.
- **Other limitations.** It is not established how strongly the constant-flow closure (`DE:76-86`) or the neglect of heat of mixing interacts with the size of this error.

Per the experiment rules, this section deliberately omits the template's `[ ]` checkboxes: no tests or checks are proposed.

**Evidence**

- Read: `issue-80.md`. `pre/PharmaPy/DynamicExtraction.py` (whole file). `pre/PharmaPy/ThermoModule.py:182-362`. `pre/PharmaPy/Phases.py:51-132`, `:590-620`. `pre/PharmaPy/Connections.py:147-247`. `pre/PharmaPy/Extractors.py:330-368`. `pre/PharmaPy/Commons.py:66-96`. `pre/tests/test_dynamic_extractor_stage_efficiency.py:110-150`, `:255-310`.
- Commands: `grep` and `sed` on the snapshot, plus a `python3 -c` arithmetic check of the trace values. No PharmaPy import.
