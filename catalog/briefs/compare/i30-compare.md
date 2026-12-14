# #30: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only; no review verdicts or run results. Not run: static reading.

**Headline:** In the dynamic countercurrent extractor, each stage imposes one conservation balance and one partition relation per species but no summation condition, so when distribution coefficients differ from one the light- and heavy-phase compositions stop adding up to one.

**The error:**

$$
y_{nj}=K_j\,x_{nj}\quad(j=1,\dots,C)\;\;\Longrightarrow\;\;\sum_j y_{nj}=\underbrace{\sum_j K_j\,x_{nj}}_{\text{should be }1\text{; no summation equation is imposed}}
$$

```python
res = ext.unit_model(t, states, sdot)                       # DynamicExtraction.py:305
dxij_dt = y_augm[1:]*heavy_flows[1:, None] + x_augm[:-1]*light_flows[:-1, None] \
        - y_augm[:-1]*heavy_flows[:-1, None] - x_augm[1:]*light_flows[1:, None]  # :405-408
div = holdup_light[:, None] + holdup_heavy[:, None]*m_ij    # :411
equilibrium_alg = m_ij*(x_augm[1:] - x_augm[:-1]*(1 - self.eff)) - y_i   # :416-417
out = [dxij_dt, equilibrium_alg]  # <-- issue: C balances + C partitions, no sum x = 1 / sum y = 1  (:429)
light_flows[1:] = light_in; heavy_flows[:-1] = heavy_in     # :295, :299 constant molar flows
```

**Notation:** $x_{nj}$, $y_{nj}$: light- and heavy-phase mole fractions of species $j$ in stage $n$ [-]; $K_j$: liquid-liquid distribution coefficient [-]; $C$: number of species; $N$: number of stages; $L$, $V$: light and heavy molar flows [$\mathrm{mol\,s^{-1}}$]; $\eta$: stage efficiency [-]; $H_R$, $H_E$: light and heavy holdups [mol].

## TL;DR
- **Context:** `DynamicExtractor.unit_model` gives the DAE residuals of an $N$-stage countercurrent LLE cascade, which IDA integrates; outlet streams feed downstream units.
- **c1:** one stage, $\eta=1$, constant $K$: requires $\sum x=\sum y=1$ at steady state; expected value is the definitional 1. Blind spot: only $N=1$.
- **c2:** three stages, $\eta=1$: closure plus $0\le x,y\le 1$ in each stage. In the pre-fix code, the $N>1$ branch fails with a broadcasting error before any closure value exists.
- **c3:** two stages, $\eta=0.75$: closure per stage. It hits the same $N>1$ broadcasting failure, and the efficiency branch it targets is the one that breaks.
- **Key differences:** all three compare against the constant 1 (no PharmaPy-derived reference). They differ only in $N$, $\eta$ and the $[0,1]$ bound. Only c1's path runs in this snapshot.
- **Key differences:** all three build the unit by hand (stub enthalpy, hand-set attributes, overridden `get_inputs`) and solve the steady state with `scipy.optimize.root`. They do not use IDA or `initialize_model`.
- **Main open question:** with constant molar flows and fixed $K$, closure cannot hold together with every partition relation. Is "both sums equal 1" a law of the model a fix must produce, and do c2 and c3 measure the issue or the separate stage-shape defect?

## The defect in detail
Per stage, the code imposes $C$ species balances (`:405-413`) and $C$ partition relations $y=K x$ for $\eta=1$ (`:416`), with flows fixed at the inlet values (`:293-299`). Summing species gives total-mole conservation, but each phase's sum is free. Wherever $\sum_j (K_j-1)x_{nj}\neq 0$, $\sum_j x_{nj}$ and $\sum_j y_{nj}$ drift apart from 1 in opposite directions. The issue suggests replacing one species equation per phase with a summation equation, or using thermodynamically consistent $K$. The error vanishes when all $K_j=1$, e.g. `gamma_model='ideal'` with the default `k_fun` (`:117-145`). A constant $K_j\equiv K\neq 1$ still breaks closure under fixed flows.

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | bounds (closure) | bounds (closure + $[0,1]$) | bounds (closure) |
| Law it checks (one line) | $\sum_j x_j=\sum_j y_j=1$, one stage | closure and $0\le x,y\le1$, every stage | closure every stage, $\eta<1$ |
| PharmaPy code it calls (`file:line`) | `unit_model` `:305`, `nomenclature` `:147`, `unpack_discretized` `Commons.py:66` | same | same |
| Setup shortcuts (stubs, attributes set by hand, private methods) | stub `Liquid_1`, hand-set `target_states`, `fixed_vals`, `get_inputs` lambda | same | same |
| Case (species, state, sizes) | $C=3$, $N=1$, $K=[0.4,1.5,1.1]$, $L=10$, $V=8$ | $C=3$, $N=3$, $K=[0.3,2,1.2]$, $L=6$, $V=9$ | $C=3$, $N=2$, $K=[0.5,1.8,0.9]$, $L=7$, $V=5$, $\eta=0.75$ |
| Where the expected value comes from | constant 1 (definition of mole fraction) | constant 1; bounds 0 and 1 | constant 1 |
| Numerical conventions the expected value shares with the code | none; steady state, no grid or quadrature | none | none |
| Units and basis | mole fractions [-], molar flows | same | same |
| Tolerance, and the numerical error expected on this path | $10^{-6}$; linear solve, residual gate $10^{-7}$ | same | same |
| Does the case reach the term the issue describes? | yes, `:405-417` with $N=1$ | no: `ValueError` at `:421` ($m$ $(3,3)$ vs $(2,3)$) | no: `ValueError` at `:424` (output $(1,3)$ vs $(2,3)$) |

## c1

$$
\sum_{j=1}^{3}x_j=1,\qquad \sum_{j=1}^{3}y_j=1
$$

**The idea.**
1. Principle: mole fractions of a phase sum to one by definition (MESH summation equations).
2. Derivation: at steady state with $\eta=1$, setting the time derivatives to zero gives the following (hand arithmetic below).

   $$
   0=V y^{\text{in}}_j+L x^{\text{in}}_j-V y_j-L x_j,\quad y_j=K_jx_j\;\Rightarrow\; x_j=\frac{V y^{\text{in}}_j+L x^{\text{in}}_j}{K_jV+L}
   $$

   - $x=[6.8/13.2,\;3.8/22,\;7.4/18.8]=[0.51515,\,0.17273,\,0.39362]$, so $\sum x=1.08150$.
   - $y=K x=[0.20606,\,0.25909,\,0.43298]$, so $\sum y=0.89813$.
   - Total moles check: $8(0.89813)+10(1.08150)=18.000$, which equals the inflow $V+L$.
   - The holdups $H_R=5$, $H_E=4$ only scale the residual through `div` (`:411`) and drop out at steady state.
3. Case design: a single stage avoids the multi-stage block (`:420-424`). $\eta=1$ removes the $x_{n-1}$ term in `:416`. Distinct $K_j$ make $\sum_j (K_j-1)x_j\neq0$. Equal inlet temperatures and a linear stub enthalpy give $T=310$ K at steady state, which decouples the energy rows.
4. Defect signature: the residual would be about $\max(0.0815,\,0.1019)\approx0.10\gg10^{-6}$. The candidate's comment ("about 1.08") matches.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?**
  - Closure is definitional for physical compositions.
  - But the model fixes flows (`:295`, `:299`) and imposes all $C$ partition relations (`:416`). With closure added, a stage would have $2C+2$ conditions on $2C$ composition unknowns.
  - So any model that satisfies closure must drop or relax something: one partition relation (as the issue suggests), or the fixed flows.
  - Also, $K$ enters through `k_fun` as a constant, so the activity-model path (`:139-145`) is bypassed.
- **Is the expected value independent of the implementation?** Yes: the constant 1. Only the steady state comes from `unit_model` (`:305-363`), via `root` with derivatives set to zero.
- **Conventions physics does not fix:**
  - None in the expected value.
  - The guess layout assumes stage-major ordering of `name_states`/`dim_states` (`:176-177`, `Commons.py:72`).
  - It tolerates a reduced $C-1$ state through the `nc - 1` completion branch (cf. unused `complete_molefrac`, `:45-69`).
- **Units, basis, tolerance:**
  - Molar basis throughout (`:277-278`, `:465-471`, with `basis='mole'`).
  - The tolerance $10^{-6}$ sits above the round-off of a linear solve and four orders below the defect.
- **Could it fail?**
  - Yes. Pre-fix, the steady state is reached and the sums are off by about 0.1.
  - If a patched model makes `root` fail or leaves the residual above $10^{-7}$, it returns 1.0. That outcome looks the same as the defect.
- **Open:**
  - Whether a fixed `DynamicExtractor` still runs with this stub `Liquid_1` (only `getEnthalpy`, `name_species`, `temp`) and the hand-set `fixed_vals` keys `H_R`, `H_E`.
  - Whether the import of `PharmaPy._assimulo` (`:4`) succeeds in the test environment.

## c2

$$
\sum_j x_{n,j}=1,\quad \sum_j y_{n,j}=1,\quad 0\le x_{n,j},\,y_{n,j}\le1\qquad n=1,2,3
$$

**The idea.**
1. Principle: same summation equations, plus the requirement that mole fractions are bounded.
2. Derivation: in a countercurrent cascade at steady state, each stage's species balance is $V y_{n+1,j}+L x_{n-1,j}=V y_{nj}+L x_{nj}$ with $y_{nj}=K_jx_{nj}$. Every stage composition should be a physical mole fraction.
3. Case design: three stages exercise the interior-stage coupling (`:405-408` via `x_augm`/`y_augm`, `:282-283`). $V>L$ and a wide $K$ range ($0.3$ to $2$) produce strong partitioning.
4. Defect signature: the stage sums would deviate from 1. The candidate claims $O(10^{-2})$, not hand-checkable for a three-stage linear system.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** Same caveat as c1: fixed flows (`:295`, `:299`) plus all partition relations (`:416`).
- **Does it reach the code?**
  - `kf` returns `ones_like(x_light) * K`, shape $(N,C)=(3,3)$, because `x_i` is passed as $(N,C)$ (`:400`).
  - At `:420-421`, `m_ij * (1-eff) / div[1:]` divides $(3,3)$ by $(2,3)$. This is not broadcastable, so numpy raises `ValueError` on the first `f(s0)` call inside `root`. The factor $(1-\eta)=0$ does not prevent this.
  - The candidate does not catch the exception, so `residual()` raises instead of returning a number. The code comment at `:399` attributes stage-wise $K$ support to #123.
- **Is the expected value independent of the implementation?** Yes: the constants 1, 0, 1.
- **Conventions physics does not fix:** none in the expected value; same layout assumptions as c1.
- **Units, basis, tolerance:** same as c1. The bound term is one-sided and adds nothing unless a fraction leaves $[0,1]$.
- **Could it fail?** In this snapshot it errors before computing closure. If a patch also fixed the $(N,C)$ broadcasting, it would measure the multi-stage closure error.
- **Open:**
  - How the harness scores an exception.
  - Whether the reference fix touches `:420-424` or the shape `k_fun` returns.
  - Whether any composition actually leaves $[0,1]$ under the defect.

## c3

$$
\sum_j x_{n,j}=1,\quad \sum_j y_{n,j}=1\qquad n=1,2,\ \eta=0.75
$$

**The idea.**
1. Principle: summation equations hold for any physical composition, whatever efficiency model is used.
2. Derivation: the code's relation (`:416`) with $m_j=K_j/\eta$ (`:401`) is

   $$
   y_{nj}=\frac{K_j}{\eta}\bigl(x_{nj}-(1-\eta)x_{n-1,j}\bigr)\;\Leftrightarrow\;x_{nj}-x_{n-1,j}=\eta\Bigl(\frac{y_{nj}}{K_j}-x_{n-1,j}\Bigr)
   $$

   This is a light-phase Murphree form. With all $K_j=1$ and unit sums, $\sum_j y_{nj}=(1-(1-\eta))/\eta=1$, so it is compatible with closure. At steady state the extra term at `:421-424` is proportional to the upstream $\dot x$, which is zero.
3. Case design: $\eta<1$ activates the $x_{n-1}$ term in `:416` and the stage-2 correction `:420-424`. Two stages are the minimum for that branch.
4. Defect signature: closure errors claimed $O(10^{-2})$, not hand-checkable.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?**
  - Same fixed-flow caveat as c1.
  - The ASSUMPTIONS line "closure holds whatever the efficiency model" holds for real compositions. Whether $y_{nj}$ here is a phase composition or a Murphree pseudo-quantity is a modeling reading.
- **Does it reach the code?**
  - With $N=2$, `m_ij` is $(2,3)$ and `div[1:]` is $(1,3)$, so `deriv_term` broadcasts to $(2,3)$ (`:421-422`).
  - Then `dxij_dt[1:] += deriv_term` writes a $(2,3)$ result into a $(1,3)$ slice (`:424`), which raises `ValueError` (non-broadcastable output).
  - The exception is uncaught, so `residual()` raises.
- **Is the expected value independent of the implementation?** Yes: the constant 1.
- **Conventions physics does not fix:** none in the expected value.
- **Units, basis, tolerance:** same as c1.
- **Could it fail?** In this snapshot it errors in the $\eta<1$ branch it targets. It does not measure closure.
- **Open:**
  - Harness treatment of exceptions.
  - Whether the reference fix changes `:420-424`.
  - `initialize_model` uses a different stage-1 relation without $x^{\text{in}}$ (`:590` vs `:416`). It is not exercised here.

## Overlap
- All three share the same setup helper, the same constant reference (1) and the same tolerance.
- c1 is the only one whose path runs in this snapshot. It covers $N=1$, $\eta=1$ only.
- c2 adds interior-stage coupling and the $[0,1]$ bound.
- c3 adds the $\eta<1$ Murphree branch.
- c2 and c3 both stop at the stage-shape broadcasting in `:420-424` (#123 territory, per `:399`) before reaching the closure question. For $\eta=1$, c2 would otherwise check the same relation as c1 with more stages.

## Questions for the expert
1. (all) Is "both phase sums equal 1" a law of this model? With fixed flows (`:295`, `:299`) and every partition relation imposed (`:416`), closure needs one relation dropped or flows freed. Does that matter for how you treat the expected value 1?
2. (c1) Does stubbing `Liquid_1` and setting `target_states`/`fixed_vals`/`get_inputs` by hand still count as exercising `DynamicExtractor`? And is returning 1.0 when `root` fails acceptable, given it looks the same as the defect?
3. (c2, c3) In this snapshot both raise `ValueError` at `:421`/`:424`, a stage-shape problem separate from #30. Do they "exercise the code they claim to"? How should a crash, rather than a returned residual, be treated?
4. (c2) Does the $[0,1]$ bound add a meaningful failure mode, or is closure the only active part?
5. (c3) Is closure of $y_{nj}$ under the code's light-phase Murphree relation (`:416`) a physical requirement, or an assumption about how efficiency is modeled?
