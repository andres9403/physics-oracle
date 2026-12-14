# Patch brief: issue #80 / PR #393, `DynamicExtractor` inlet temperatures by phase role

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `patch` (diff file plus pre/post source snapshots) |
| Repository | PharmaPy fork, module `PharmaPy/DynamicExtraction.py` |
| Checkout HEAD | unused; snapshots only (`pre/` = `bdbac472b2`, `post/` = `9068154016`), no git history |
| Base / Merge-base / Head | `bdbac472b2` / n/a / `9068154016` |
| Baseline anchor | none; `repo-baseline.md` not used in this run (no `.review-local/` permitted) |
| Issue / PR | issue #80, PR #393 `fix/issue-80-extractor-inlet-temperatures` (GitHub not consulted) |
| Execution | not run (PharmaPy execution forbidden here); static reading + pure-arithmetic check used |
| CI on head | unknown |
| Verdict | Inlet-temperature pairing fixed exactly (1 line pair). PR also bundles an IDA differential/algebraic flag fix that changes numbers in every run |

## Plain-language intuition

A staged counter-current liquid-liquid extractor receives two streams: a `feed` and a `solvent`. The model decides from densities which is the light phase (enters stage 1) and which is the heavy phase (enters stage N). Each stage's energy balance needs the enthalpy carried in by each inlet: that stream's composition at that stream's own temperature. Before the fix, compositions were routed by light/heavy role, but temperatures were routed by name (feed temperature at the light-inlet end, solvent temperature at the heavy-inlet end). That is correct when the feed is light. When the feed is heavy, the light solvent was charged as if it arrived at the feed temperature, and the heavy feed as if it arrived at the solvent temperature.

The result is wrong energy inflow, so wrong stage temperatures, and, through temperature-dependent distribution coefficients, a wrong separation. This only matters when the feed is heavy and the two inlet temperatures differ. The PR also changes which state variables IDA treats as differential. That change alters integration and initialization for every run, including feed-light and single-stage runs. It does not alter the model equations.

## Mathematical and code delta

No repo baseline was used in this run. Everything below is derived from the snapshots.

### Hunk inventory (all 7 hunks in `i80.diff`, one file)

| # | Location pre → post | Content | Tag | Changes numbers for inputs that ran? |
| --- | --- | --- | --- | --- |
| 1 | `pre:20-42` → `post:20-45` | `get_alg_map`: type hints + docstring; body goes from field-major blocks `np.ones(dim*nstages)` (`pre:38,40,42`) to `np.tile(per-stage block, nstages)` (`post:41,43,45`) | numerics (DAE flag layout); also docs/API | yes, when `num_stages ≥ 2` |
| 2 | `pre:204` → `post:207` | `nomenclature(self) -> None` | refactor/API | no |
| 3 | `pre:223-230` → `post:226-240` | docstring rewrite; `x_i` type `'alg'` → `'diff'` (`pre:230`, `post:240`) | docs + numerics (DAE flags, result metadata) | yes, every run |
| 4 | `post:255-260` (new) | zero the flag of the last `x_i` component in each stage | numerics (DAE flags) | yes, together with hunk 3 |
| 5 | `pre:318-334` → `post:334-361` | `get_augmented_arrays` signature + docstring | refactor/docs | no |
| 6 | `pre:346-347` → `post:373-374` | `temp_augm` ends: `temp_in['feed']`/`temp_in['solvent']` → `temp_in[light]`/`temp_in[heavy]` | **physics** | yes, if feed is heavy and `T_feed ≠ T_solvent` |
| 7 | `pre:356,360` deleted | commented-out `top_flows`/`bottom_flows` lines | comment only | no |

The snapshots also differ outside the diff. `post/doc/online_docs/advanced_usage.rst` (new section, docs) and the new `post/tests/test_dynamic_extractor_inlet_temperatures.py` (tests) were not in `i80.diff`. Under the task's taxonomy, hunks 1, 3 and 4 also count as "change numbers". They change solver configuration, not a physical relation, so I tag them numerics rather than physics.

### Physics change (hunk 6)

Quantity: inlet temperatures in `temp_augm` [K], shape `(N+2,)` = `[T_light_in, T_1..T_N, T_heavy_in]` (`post:373-374`). They feed the inlet molar enthalpies [J/mol, mole basis]:

`h_light` pairs rows $[x^{L,\text{in}}, x_1,\dots,x_N]$ with $[T_0, T_1,\dots,T_N]$ (`post:576-578`); `h_heavy` pairs $[y_1,\dots,y_N, y^{H,\text{in}}]$ with $[T_1,\dots,T_N, T_{N+1}]$ (`post:580-582`). The enthalpy is an ideal-mixing sensible integral (`ThermoModule.py:321-350`, pre/):

$$
H(z,T)=\sum_i z_i\int_{298.15}^{T} c_{p,i}(T')\,dT' \quad [\text{J/mol}]
$$

Governing stage energy balance (light flows $1\to N$, heavy flows $N\to 1$, constant flows $F_L$, $F_H$; `post:584-586`), with required inlet terms and the pre-fix terms (`pre:346-347`):

$$
\frac{dU_j}{dt}=F_L h_{L,j-1}+F_H h_{H,j+1}-F_L h_{L,j}-F_H h_{H,j}
$$

$$
\text{required: } h_{L,0}=H(x^{L,\text{in}},T^{L,\text{in}}),\; h_{H,N+1}=H(y^{H,\text{in}},T^{H,\text{in}}); \quad \text{pre-fix: } h_{L,0}=H(x^{L,\text{in}},T_{\text{feed}}),\; h_{H,N+1}=H(y^{H,\text{in}},T_{\text{solvent}})
$$

- Feed light (`idx_raff == 1`, `post:643-645`): $T_{\text{feed}}=T^{L,\text{in}}$, so pre and post are identical.
- Feed heavy (`idx_raff == 0`, `post:639-641`): inlet temperatures are swapped. The error enters only $dU_1/dt$ (light inlet) and $dU_N/dt$ (heavy inlet). `temp_eqns` uses stage rows only (`h_heavy[:-1]`, `h_light[1:]`, `post:591`) and `material_balances` unpacks but never reads `temp_augm` (`post:494-542`).
- With constant cp, the change in total inlet enthalpy flow is $\Delta=(T^{H,\text{in}}-T^{L,\text{in}})(F_H c_{p,H}-F_L c_{p,L})$. When $N=1$ it vanishes if $F_H c_{p,H}=F_L c_{p,L}$, but the per-inlet terms still change. When $N\ge 2$ the two errors land on different stages.

### Category

Primary category: **indexing/pairing (stream-role mislabel)**. Each inlet composition was paired with the other stream's temperature in the enthalpy evaluation. Units (K), basis (mole) and the thermo model `H(z,T)` are unchanged. The balance equation itself (`post:584-586`) has the right form. The wrong pairing then violates energy conservation for the real inlet streams, so a conservation/balance error is a secondary consequence, not the root category. Hunks 1/3/4 are a separate, bundled defect: flag-vector layout (field-major vs stage-major) plus DAE variable classification. That is a numerical-method error, not a physics-model error.

### Is the fix exact?

- **Hunk 6: exact.** `temp_in[light]` and `temp_in[heavy]` use the same `light`/`heavy` keys as `x_in`/`y_in` (`post:363-367, 373-374`). The keys are always `'feed'`/`'solvent'` in some order (`post:639-645`), so the dict keys accessed are the same as before. There are no clips, guards or default changes in this hunk.
- **Bundled behaviour changes (hunks 1, 3, 4).** These change the flags passed to IDA as `problem.algvar` (`post:772`). The flags are used by `make_consistent('IDA_YA_YDP_INIT')` and by `suppress_alg = True` (`post:775-776`, unchanged from `pre:747-751`).
  - Pre flags are field-major (`pre:35-42`). States and residuals, however, are stage-major: `column_stack(...).ravel()` (`post:446, 764-765`; `Commons.py:72` in pre/). So for $N\ge 2$ the flags were misplaced.
  - Pre flags marked all `x_i` algebraic (`pre:230`), even though the first $n_c-1$ rows are $\text{rate}-\dot{x}$ (`pre:504`). Post flags match the residual structure per stage: `[1]*(nc−1), 0, [0]*nc, 1, 0` (`post:529, 537-538, 589, 591`).
  - These changes leave the residual function unchanged but change initial consistent states and error control, so trajectories change for all configurations.

### Conventions

| Item | Convention (`file:line`) |
| --- | --- |
| Species order | `Liquid_1.name_species` (`post:282`); last index is the dependent component (`post:535-538`) |
| Per-stage state | `[x_i (nc), y_i (nc), u_int, temp]`, stage-major (`post:239-249, 762-765`) |
| x / y | `x` = light phase, `y` = heavy phase (`post:637`) |
| Phase roles | `rhos_holdups = [rho_heavy, rho_light]`; $\text{idx\_raff}=\arg\min\lvert\rho-\rho_{\text{feed}}\rvert$; 0 ⇒ feed heavy (`post:630-645`) |
| Flows | fixed at inlet values, mol/s (`post:376-386`) |
| Units | T in K; h in J/mol (`basis='mole'`); `u_int` in J = holdup·h, i.e. enthalpy stands in for internal energy (`post:591`, pre-existing) |
| Holdups | `H_R` = light, `H_E` = heavy, mol (`post:650-651`) |
| IDA flag | 1 = differential, 0 = algebraic (`post:34`); Assimulo itself not in snapshot |

## Compact trace

Made-up single stage ($N=1$), feed heavy, constant $c_p$, $T_{\text{ref}}=298.15$ K. Pure arithmetic (python3, no PharmaPy).

| Inlet | Role | F [mol/s] | cp_mix [J/mol/K] | T [K] |
| --- | --- | --- | --- | --- |
| solvent | light | 2.0 | 110 | 290 |
| feed | heavy | 3.0 | 150 | 320 |

| Term | Post [J/s] | Pre [J/s] |
| --- | --- | --- |
| light: $F_L c_{p,L}(T-T_{\text{ref}})$ | $-1793.0$ (290 K) | $4807.0$ (320 K) |
| heavy: $F_H c_{p,H}(T-T_{\text{ref}})$ | $9832.5$ (320 K) | $-3667.5$ (290 K) |
| total inlet enthalpy flow | $8039.5$ | $1139.5$ |

$$
\Delta=8039.5-1139.5=6900\ \text{J/s}=(320-290)\,(3\cdot150-2\cdot110)=30\times230
$$

Illustrative steady-state stage temperature, assuming outlet cp equals inlet cp per phase (mass transfer ignored): $T=\sum F c_p T/\sum F c_p$ gives **310.15 K post vs 299.85 K pre** (≈ 10.3 K shift). With temperature-dependent `k_fun`, K-values shift accordingly.

Bundled flag change, $n_c=3$, $N=2$, per-stage layout `[x1 x2 x3 y1 y2 y3 u T]`:

```text
pre  stage 1: 0 0 0 0 0 0 0 0    stage 2: 0 0 0 0 1 1 0 0   (u_int of both stages algebraic; y2,y3 of stage 2 differential)
post stage 1: 1 1 0 0 0 0 1 0    stage 2: 1 1 0 0 0 0 1 0
N = 1:  pre 0 0 0 0 0 0 1 0  →  post 1 1 0 0 0 0 1 0
```

## Risks and open questions

Per this run's rules no test or check checklist is proposed. The remaining items are open questions.

- **Bundled numerics.** I cannot gauge statically how much hunks 1/3/4 move trajectories or steady states. In principle the DAE residual (and therefore any steady state) is unchanged. IC computation (`IDA_YA_YDP_INIT`) and error control do change. The size of that change needs execution. Hunk 6's effect is therefore hard to isolate from post-fix results unless the flags are held fixed.
- **Steady-state numbers.** The 10.3 K figure is a toy estimate. Real outlet compositions differ from inlet compositions, and `H` uses polynomial cp (`ThermoModule.py:321-326`).
- **Adjacent pairing, untouched by the PR.** `retrieve_results` builds both outlets from stage `N` (`post:826, 843, 847`). By `dxij_dt` (`post:504-507`), though, the heavy phase leaves at stage 1. Whether this is intended (or a separate issue) is not settled here.
- **Initial temperatures.** Initial stage temperatures are `Liquid_1.temp` (`post:669`), not inlet temperatures. This is unchanged and irrelevant to the pairing, but it sets the start of transients.
- **Result metadata.** `states_di['x_i']['type']` is now `'diff'` (`post:240`). The docstring says `SimulationResult` counts whole fields by type (`post:232-235`), so downstream summaries change. That class was not inspected.
- **Assimulo semantics.** The meaning of `algvar` and `suppress_alg` is taken from code comments/docs (`post:34`, `advanced_usage.rst`), not from Assimulo source.

**Evidence:** read `issue-80.md`, `i80.diff`, `pre|post/PharmaPy/DynamicExtraction.py`, `pre/PharmaPy/Commons.py:66-110`, `pre/PharmaPy/ThermoModule.py:301-360`, `pre/PharmaPy/Phases.py:595-602, 1136-1215`, `pre/PharmaPy/_assimulo.py` header, `diff` of `advanced_usage.rst`, header of the new post test file. Commands: `diff`, `grep`, `sed`, and python3 arithmetic for the trace and flag layouts.
