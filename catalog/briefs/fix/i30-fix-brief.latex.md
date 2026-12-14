# Patch brief: issue #30 / PR #192, DynamicExtractor phase-normalization closure

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `patch` (merged fix; issue text + diff + pre/post snapshots) |
| Repository | PharmaPy fork; file `PharmaPy/DynamicExtraction.py` only (diff header) |
| Checkout HEAD | unused; snapshots `pre/` = `91f829dead`, `post/` = `f5d7b277f0` |
| Base / Head | pre `91f829dead` → post `f5d7b277f0` (branch `fix/issue-30-extraction-normalization`) |
| Baseline anchor | none; no `repo-baseline.md` consulted or created (brief rules) |
| Issue / PR | issue #30 (audit category "conservation"); PR #192; follow-up #195 named in code |
| Execution | not run (rules forbid running PharmaPy); static reading + pure-arithmetic check |
| CI on head | not inspected |
| Category | balance/closure formulation error: missing phase summation equations (MESH "S") under a frozen-flow stage model |
| Verdict | Real physics change in 2 hunks; normalization now exact, but the fix is an acknowledged approximation that drops the last species' equilibrium and is species-order dependent |

## Plain-language intuition

A staged liquid-liquid extractor runs a light phase and a heavy phase counter-currently through stages; in each stage solutes split between the phases by distribution coefficients $K_j$. A user simulates it to read stage and outlet compositions. Before the fix, each stage solved one balance and one equilibrium relation per species with both phase flows frozen at their inlet values, and nothing required either phase's mole fractions to sum to 1. With unequal $K_j$ the solver happily returned "compositions" summing to e.g. 1.038 and 0.924, and the outlet stream paired those fractions with the unchanged inlet flow.

Physically, when solutes move between phases the phase flows change, so with frozen flows you cannot satisfy every balance, every equilibrium and both sums at once. The fix keeps the frozen flows and all balances, forces both sums to 1, and gives up the equilibrium of the last-listed species to make room. Results are now normalized, but the last species is off-equilibrium and the answer depends on which species is listed last.

## Mathematical and code delta

No `repo-baseline.md` exists for this run; unchanged equations are cited directly.

### Hunk inventory (diff `i30.diff`, 6 hunks, 1 file)

| # | Location (post) | What changes | Tag | Numbers change for runs that already ran? |
| --- | --- | --- | --- | --- |
| 1 | class docstring, `post:73-86` | Documents constant-flow limitation, last-species closure, #195 | docs | no |
| 2 | `nomenclature` docstring, `post:176-183` | Same caveat; "#56 fix" → "focused closure change" | docs | no |
| 3 | `material_balances` docstring, `post:412-424` | Describes new residual layout + permutation warning | docs | no |
| 4 | `material_balances` body, `post:461-470` (pre `pre:429`) | Last-species column of both residual blocks replaced by $\sum x-1$, $\sum y-1$ | physics | yes (whole DAE trajectory) |
| 5 | `initialize_model` docstring, `post:544-549` | States init uses the same closure | docs | no |
| 6 | `initialize_model.equilibrium_eqns`, `post:643-644` (pre `pre:593-595`) | Same closure substitution in the initial-state root solve | physics | yes, when the pre root was unnormalized (see open questions) |

Hunks 1-3 and 5 are pure docstrings. Outside the diff, `post/tests/test_dynamic_extractor_normalization.py` exists in `post/` but not in `pre/` and is not in `i30.diff` (tests; not inventoried as a hunk). No hunk is crash/robustness or refactor; no clips, guards, or default changes are added.

### Governing relations (stage $k$, species $j$, both pre and post)

$$
m_{kj}=\frac{K_{kj}}{\eta},\qquad K=\frac{\gamma_\text{light}}{\gamma_\text{heavy}}\quad(\text{pre:401, post:433, post:160})
$$

$$
(H_R+H_E\,m_{kj})\,\frac{dx_{kj}}{dt}=H\,y_{k+1,j}+L\,x_{k-1,j}-H\,y_{kj}-L\,x_{kj}\quad[\text{mol/s}]\quad(\text{post:437-445})
$$

$$
y_{kj}=m_{kj}\left(x_{kj}-(1-\eta)\,x_{k-1,j}\right)\quad[-]\quad(\text{post:448-449}),\qquad L_k=L_\text{in},\ H_k=H_\text{in}\ \ (\text{post:313-319})
$$

Here $\eta$ is `eff`; for $\eta<1$ stage $k$ also couples to $dx_{k-1}/dt$ (`post:452-456`).

Pre residuals per stage: $dx_{kj}/dt-\dot x_{kj}$ and the equilibrium residual for every $j=1..n$ (`pre:427-429`): square ($2n\times 2n$), no closure.

Post residual per stage (`post:465-470`):

$$
\begin{cases}
j<n: & dx_{kj}/dt-\dot x_{kj}\ [1/\text{s}],\quad m_{kj}(\dots)-y_{kj}\ [-]\\
j=n: & \sum_j x_{kj}-1\ [-],\quad \sum_j y_{kj}-1\ [-]
\end{cases}
$$

Initial-state solve (`post:630-644`), with $H_R,H_E$ = batch holdups [mol], $\text{mol}_j$ = batch component moles [mol] (`post:651`): pre solves $(H_R x_j+H_E y_j-\text{mol}_j)/H_R=0$ and $y_j=m_j x_j$ for all $j$; post keeps these for $j<n$ and replaces the $j=n$ rows by $\sum x-1=0$ and $\sum y-1=0$.

### Why the frozen-flow model cannot close exactly

Summing the $n$ component balances with normalized inlets and normalized stage fractions gives $H+L-H-L=0$: the total balance carries no information, so the balances supply only $n-1$ independent equations. $n$ equilibria $+\,(n-1)$ balances $=2n-1$ equations for $2n-2$ free normalized fractions: over-determined by one. Pre resolved it by dropping closure; post drops one equilibrium (the docstring says this, `post:77-85`). The exact remedy is variable phase flows $L_k,H_k$ (two extra unknowns, two sums), deferred to #195 (`post:84-85`, `post:463-464`). A thermodynamically consistent $K$ alone would not remove the counting problem.

### Category

Primary: conservation/balance, specifically a missing closure (summation) constraint in the stage equation set; species balances held but phase totals were inconsistent ($L\sum x\neq L$). Root cause is a modelling assumption (constant phase flows, `post:313-319`), so "model formulation" is a fair secondary label. Not units, basis, or indexing.

### Is the fix exact?

- Normalization: exact (residuals `post:467-468`).
- Balances: $j<n$ explicit; $j=n$ implied at steady state when inlets sum to 1 (sum argument above). Transiently it is implied only if the code's balance form equals the physical $H_R\dot x+H_E\dot y$, i.e. constant $m$ and $\eta=1$; with composition-dependent $K$ the $x\,dm/dt$ term is already neglected in both pre and post (`post:443`).
- Equilibrium: species $n$ is no longer constrained (`post:468`); deviation is unbounded by the code and order-dependent (`post:81-85`, `post:421-424`).
- Bundled side effects: x-block residual now mixes [1/s] and [-] (`post:465-467`); `yd0` from `unit_model(0, …)` (`post:696`) now holds $\sum x-1$ in the last x slot. `x_i` was already flagged algebraic (`pre:168`, `post:188`), so `algvar` is unchanged.
- Verdict: approximation / partial fix, not exact satisfaction of the governing relations.

### Conventions

| Item | Convention |
| --- | --- |
| `x_i` / `y_i` | light / heavy phase fractions, shape `(num_stages, num_comp)` (`post:188-191`) |
| Flow direction | light enters at stage 1 (`x_augm` row 0 = inlet, `post:302`); heavy enters at last stage (`y_augm` last row, `post:303`) |
| Feed vs solvent | which is light is chosen by density match to the batch result (`post:565-575`) |
| Species order | `Liquid_1.name_species` (`post:224`); last entry is the dependent species post-fix |
| Units | flows [mol/s], holdups $H_R$ light / $H_E$ heavy [mol] fixed from batch (`post:580-581`) |
| Residual layout | per stage `[x rows, y rows, u_int, temp]` via `column_stack(...).ravel()` (`post:379`) |

## Compact trace

Illustrative toy (not from the test fixture): 1 stage, $\eta=1$, constant $m=[0.3,3.0,1.5]$, $L=10$, $H=5$ mol/s, $x_\text{in}=[0.7,0.2,0.1]$, $y_\text{in}=[0.1,0.1,0.8]$. Steady state ($\dot x=0$, holdups drop out).

$$
F_j=H\,y_{\text{in},j}+L\,x_{\text{in},j}=[7.5,\ 2.5,\ 5.0]\ \text{mol/s},\qquad x_j^\text{pre}=\frac{F_j}{m_j H+L}
$$

- Pre: $x=[0.65217,0.10000,0.28571]$, $\sum x=1.03789$; $y=m\,x=[0.19565,0.30000,0.42857]$, $\sum y=0.92422$.
- Pre implied light outflow $L\sum x=10.379$ vs reported 10 mol/s (`post:763-769` pairs $x$ with $L_\text{in}$).
- Post (species 3 dependent): $x=[0.65217,0.10000,0.24783]$, $y=[0.19565,0.30000,0.50435]$, both sums 1.
- Post: all 3 balances $=0$ (to $10^{-12}$); $y_3/x_3=2.035$ vs $m_3=1.5$ ($+35.7\%$).
- Post vs pre: $\Delta x_3=-13.3\%$, $\Delta y_3=+17.7\%$; species 1, 2 unchanged.
- Post if species 1 were listed last: $x=[0.61429,0.10000,0.28571]$, $y=[0.27143,0.30000,0.42857]$; $y_1/x_1=0.442$ vs $0.3$.
- Reference variable-flow solve (same $m$, all equilibria + both sums): $H_\text{out}=2.651$, $L_\text{out}=12.349$; $x=[0.57059,0.12314,0.30627]$, $y=[0.17118,0.36942,0.45940]$.

In this toy, post is no closer to the variable-flow reference than pre ($x_3$: pre 0.286, post 0.248, reference 0.306); the closure fixes normalization, not accuracy.

## Risks and reviewer checklist

- Order dependence: permuting `name_species` changes results (trace above); the code warns but does not choose the dependent species physically (e.g. the carrier/solvent).
- Inlets not summing to 1 now conflict with forced $\sum x=\sum y=1$; the last-species balance then fails silently.
- Issue wording: the issue says deviations appear "whenever the m_ij are not all equal"; equal $m\neq 1$ also breaks closure (e.g. $m=0.5$, $L=10$, $H=5$ gives $\sum x=15/12.5=1.2$). The pre system was square, not over-determined; over-determination appears only once closure is demanded.
- $\eta<1$: closure still replaces the Murphree row of species $n$ (`post:448-449`, `post:468`).
- Checkboxes intentionally omitted: brief rules forbid proposing tests or checks.

### Open questions

- Does `BatchExtractor` always return normalized `x_light`, `x_heavy` with the same $K$ convention? It renormalizes in its loop (`post/PharmaPy/Extractors.py:203-204`), but final values were not traced; if so, for $\eta=1$ hunk 6 leaves the initial state unchanged and only $\eta<1$ ($m=K/\eta$) moves it.
- Does `LiquidStream` renormalize the unnormalized pre outlet fractions (`pre:717-721`)? Not inspected.
- Effect of mixed-unit residual rows on IDA Newton scaling and of the new `yd0` slot on `make_consistent` (`post:696-705`) was not verified.
- Whether the post test file belongs to PR #192 (absent from `i30.diff`) is unknown.

**Evidence:** read `issue-30.md`, `i30.diff`, `pre/` and `post/PharmaPy/DynamicExtraction.py`, `post/tests/test_dynamic_extractor_normalization.py`, grep of `post/PharmaPy/Extractors.py`; `diff -rq pre post`; plain `python3` arithmetic for the trace (no PharmaPy import).
