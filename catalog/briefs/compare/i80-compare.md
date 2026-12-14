# #80: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only; no review verdicts or run results. Not run: static reading.

**Headline:** When the feed enters as the heavy phase, the extractor's energy balance prices each inlet's composition at the other inlet's temperature, so the two end-stage inlet enthalpies are off whenever the feed and solvent enter at different temperatures.

**The error:** the stage energy balance in the code. The inlet temperature slots are filled by stream name, but the inlet compositions and flows are filled by light/heavy role:

$$
\frac{dU_j}{dt}=F_L\,h\big(x_{j-1},T_{j-1}\big)+F_H\,h\big(y_{j+1},T_{j+1}\big)-F_L\,h(x_j,T_j)-F_H\,h(y_j,T_j),\qquad
T_0=\underbrace{T_{\text{feed}}}_{\text{should be } T_L^{in}},\quad T_{N+1}=\underbrace{T_{\text{solvent}}}_{\text{should be } T_H^{in}}
$$

Expected form: $(x_0,T_0)=(x^{in}_L,T^{in}_L)$ and $(y_{N+1},T_{N+1})=(y^{in}_H,T^{in}_H)$, each taken from the stream that plays that role.

```python
duint, teq = ex.energy_balances(t, ..., augm_arrays=ex.get_augmented_arrays(di_states, inputs))
x_in = inputs[light]['Inlet']['mole_frac']             # DynamicExtraction.py:339 (by role)
y_in = inputs[heavy]['Inlet']['mole_frac']             # DynamicExtraction.py:340 (by role)
temp_augm = np.hstack((temp_in['feed'], di_states['temp'],
                       temp_in['solvent']))            # DynamicExtraction.py:346-347  # <-- issue: by name, not by light/heavy role
h_light = self.Liquid_1.getEnthalpy(mole_frac=x_augm, temp=temp_augm[:-1], basis='mole')  # :551-553
h_heavy = self.Liquid_1.getEnthalpy(mole_frac=y_augm, temp=temp_augm[1:], basis='mole')   # :555-557
duint_dt = heavy_flows[1:]*h_heavy[1:] + light_flows[:-1]*h_light[:-1] \
    - heavy_flows[:-1]*h_heavy[:-1] - light_flows[1:]*h_light[1:]                 # :559-561
```

**Notation:** $U_j$ internal energy of stage $j$ [J]; $N$ number of stages; $F_L,F_H$ light/heavy molar flows, constant through the cascade [$\mathrm{mol\,s^{-1}}$]; $x_j,y_j$ light/heavy mole fractions on stage $j$ [-]; $T_j$ stage temperature [K]; $x^{in}_L,T^{in}_L$ and $y^{in}_H,T^{in}_H$ composition and temperature of the stream that enters as the light/heavy phase; $T_{\text{feed}},T_{\text{solvent}}$ inlet temperatures of the streams named feed/solvent [K]; $h(z,T)=\sum_i z_i\int_{T_{ref}}^{T}c_{p,i}\,d\tau$ molar liquid enthalpy [$\mathrm{J\,mol^{-1}}$]; $c_{p,i}$ pure liquid molar heat capacity [$\mathrm{J\,mol^{-1}\,K^{-1}}$]; $T_{ref}=298.15$ K.

## TL;DR
- **Context:** `DynamicExtractor.energy_balances` gives the stage $dU_j/dt$ and the $U$-closure residuals of the counter-current extractor DAE, and `unit_model` calls it.
- **c1:** one stage with the same composition in every stream, evaluated at the adiabatic mixing $T^*$; expects $dU/dt=0$ in both role assignments. $T^*$ comes from its own $h$. It only probes whether each flow is paired with its own temperature.
- **c2:** metamorphic check: swapping the feed/solvent labels together with the roles must leave every $dU_j/dt$ unchanged. Both sides come from PharmaPy. Code that ignored the inlet temperatures would also pass.
- **c3:** over $N=3$ stages, $\sum_j dU_j/dt$ must equal inlet enthalpy minus outlet enthalpy, computed with its own $h$. It shares $T_{ref}$ and the stage-index direction with the code.
- **Key differences:** c1 and c3 compare with a value built outside PharmaPy, while c2 compares two PharmaPy outputs. c1 removes composition effects and $T_{ref}$; c3 keeps both.
- **Key differences:** c2 compares each stage separately; c1 has one stage and c3 checks only the sum over stages.
- **Main open question:** whether c3's dependence on $T_{ref}$ and stage direction counts as a copied convention, and whether c2's label symmetry is tied tightly enough to the physical law.

## The defect in detail
In words: the code decides which stream is light or heavy, then takes the inlet compositions and flows from that decision (`DynamicExtraction.py:339-340`, `:352-361`). The two inlet temperatures, however, are always taken from the dictionary keys `'feed'` (slot 0) and `'solvent'` (slot $N+1$) (`:346-347`). When `initialize_model` picks the feed as the heavy phase (`:614-616`), the solvent's composition and flow are therefore priced at $T_{\text{feed}}$, and the feed's at $T_{\text{solvent}}$. A role-consistent balance would pair each inlet's composition and flow with that stream's own temperature, and those enter only through the stage-1 and stage-$N$ inlet terms (`:559-561`). The error disappears when $T_{\text{feed}}=T_{\text{solvent}}$ or when the feed is the light phase. The net (summed) error also vanishes when $F_L c_{p,L}=F_H c_{p,H}$. `temp_eqns` (`:566-567`) uses only stage temperatures and is not affected.

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | balance closure | metamorphic | balance closure |
| Law it checks (one line) | one adiabatic stage at $T^*$: $dU/dt=0$ | label swap leaves each $dU_j/dt$, $U$-residual unchanged | $\sum_j dU_j/dt=$ in $-$ out enthalpy |
| PharmaPy code it calls (`file:line`) | `get_augmented_arrays` `DE:318`, `energy_balances` `DE:519` | same two | same two |
| Setup shortcuts (stubs, attributes set by hand, private methods) | `target_states`, `inputs` by hand; inert `k_fun` stub | same | same |
| Case (species, state, sizes) | 5 species, $N=1$, uniform $z$, $T$ 350/290 K | $N=2$, distinct compositions, $T$ 290/350 K | $N=3$, distinct compositions, $T$ 350/290 K |
| Where the expected value comes from | 0, at $T^*$ from own $h$ + `brentq` | second PharmaPy run with labels swapped | own $h$ from the JSON $c_p$ polynomials |
| Numerical conventions the expected value shares with the code | none visible ($T_{ref}$ cancels) | none (relation between outputs) | $T_{ref}=298.15$ K; stage 1 = light inlet |
| Units and basis | J/s, mole basis, relative to inflow scale | J/s and J, relative to max | J/s, mole basis, relative to term sum |
| Tolerance, and the numerical error expected on this path | $10^{-6}$; round-off + `xtol` $10^{-12}$ K | $10^{-9}$; identical flops, ~0 | $10^{-8}$; telescoping, round-off |
| Does the case reach the term the issue describes? | yes, branch light = solvent | yes, run A | yes, branch light = solvent |

## c1

$$
\frac{dU}{dt}=F_L\big[h(z,T_L^{in})-h(z,T^*)\big]+F_H\big[h(z,T_H^{in})-h(z,T^*)\big]=0
$$

**The idea.**
1. Principle: energy conservation for an adiabatic, steady-flow stage with ideal liquid enthalpy.
2. Derivation:
   - Constant flows mean the same moles enter and leave in each phase, so $dU/dt=\sum_k F_k[h(z,T_k^{in})-h(z,T)]$.
   - With the same $z$ everywhere, $h$ depends only on $T$.
   - $T^*$ is defined as the temperature at which this sum is zero.
3. Case design: the uniform $z$ removes mass transfer and composition effects, so only the temperature-to-stream pairing matters. $N=1$ removes stage ordering. Running both role assignments covers both branches.
4. Defect: in the branch light = solvent, each flow is paired with the other stream's temperature, so $dU/dt\neq0$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** In words: the code's model is sensible enthalpy only with constant flows, which matches the candidate's assumptions.
  - Enthalpy is $\sum_i z_i\int c_{p,i}$ with no mixing term (`ThermoModule.py:318-350`, through `Phases.py:595-608`). Flows are constant (`DE:355-361`). These are the candidate's assumptions.
  - For $N=1$, `DE:559-561` reduces to $F_H h_H[1]+F_L h_L[0]-F_H h_H[0]-F_L h_L[1]$. The outlet entries use `temp_augm[1]` $=T^*$ (`DE:346`, `:552`, `:556`).
  - `holdup_*` and `u_int` enter only `temp_eqns` (`DE:566`), which c1 discards.
- **Is the expected value independent of the implementation?**
  - The target is 0. $T^*$ comes from c1's own `_h`, which integrates the polynomial from `compound_database.json` without calling PharmaPy.
  - `_cp_table` repeats the loader's key order and zero padding (`ThermoModule.py:144-153`, `:164`). All five rows have length 5 (json lines 6, 21, 38, 53, 69), so no padding is applied.
- **Conventions physics does not fix:** $T_{ref}$ cancels because every stream has the same $z$. With $N=1$ there is no stage-direction convention.
- **Units, basis, tolerance.**
  - The residual is in J/s, divided by the scale $\sum_k F_k\lvert h(z,T_k^{in})-h(z,T^*)\rvert$ (J/s). Mole basis is used on both sides (`DE:553`).
  - `brentq` `xtol` $10^{-12}$ K is far below the $10^{-6}$ tolerance.
- **Could it fail?** Yes, in the pre-fix branch light = solvent. Hand arithmetic, writing $h_f=h(z,350)$, $h_s=h(z,290)$, $h^*=h(z,T^*)$:
  - With light = solvent, $F_L=3$ and $F_H=5$. The code gives $dU/dt=5h_s+3h_f-8h^*$, while $T^*$ satisfies $5h_f+3h_s=8h^*$. So $dU/dt=2(h_s-h_f)$.
  - The scale is $5\lvert h_f-h^*\rvert+3\lvert h_s-h^*\rvert=10(h_f-h^*)$, because $5(h_f-h^*)=3(h^*-h_s)$.
  - Also $h_f-h_s=\tfrac{8}{3}(h_f-h^*)$, so the relative residual is $\tfrac{2\cdot 8/3}{10}=\tfrac{16}{30}\approx0.53$. This needs only $c_p>0$; the other branch gives about 0.
- **Open:**
  - Because $z$ is uniform, c1 cannot tell whether an inlet's composition is paired with its own temperature. It sees only the flow-to-temperature pairing.
  - `_PATH` is relative, so it depends on the current working directory.
  - The `k_fun` stub is never called on this path (`DE:473` is in `material_balances`).

## c2

$$
\left.\frac{dU_j}{dt}\right|_{L=S\text{ as 'solvent'},\,H=F\text{ as 'feed'}}=\left.\frac{dU_j}{dt}\right|_{L=S\text{ as 'feed'},\,H=F\text{ as 'solvent'}}\quad\forall j
$$

**The idea.**
1. Principle: the stream names are labels only; the physics depends only on each stream's role, flow, composition and temperature.
2. Derivation:
   - `energy_balances` should read only role-indexed inlet data.
   - Relabelling while keeping the roles fixed passes the same physical inputs.
   - So every residual should be identical.
3. Case design:
   - Run A has the feed as heavy, which is the issue's branch. Run B attaches the same streams to the opposite names, which is the role-consistent pre-fix branch.
   - The streams have different $T$ and compositions, and there are 2 stages, so the stage-1 and stage-2 errors are seen separately.
4. Defect: in run A the slot temperatures are 350/290 K, against 290/350 K in run B (`DE:346-347`), so stage 1 and stage 2 differ.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?**
  - With `target_states` fixed, the only use of the names `'feed'`/`'solvent'` on this path is `DE:346-347`. Everything else is keyed by role (`DE:336-340`, `:352-353`).
  - Elsewhere the names matter only in `initialize_model` (`DE:605-610`) and in `retrieve_results` (`DE:823`, `:826`). c2 bypasses both.
- **Is the expected value independent of the implementation?** No independent value exists: both sides run the code under test. In the pre-fix snapshot, run B happens to be the consistent branch.
- **Conventions physics does not fix:** none. Neither side depends on $T_{ref}$ or on stage direction beyond what both runs share.
- **Units, basis, tolerance.**
  - $dU/dt$ [J/s] and `temp_eqns` [J] are compared separately, each relative to its own maximum (floored at 1).
  - $10^{-9}$ relative; after a fix both runs perform the same flops.
- **Could it fail?** Yes. Run A gives stage 1 the term $3\,h(x^{in},350)$ where run B gives $3\,h(x^{in},290)$, and gives stage 2 the term $5\,h(y^{in},290)$ where run B gives $5\,h(y^{in},350)$. Since $c_p>0$, these differ.
- **Open:**
  - Any implementation that treats the labels the same way passes, including one that drops inlet temperatures or uses one shared inlet temperature.
  - The `temp_eqns` comparison (`DE:566`) does not involve inlet temperatures, so it is always equal.
  - `_PATH` is relative.

## c3

$$
\sum_{j=1}^{N}\frac{dU_j}{dt}=F_L\,h(x^{in}_L,T^{in}_L)+F_H\,h(y^{in}_H,T^{in}_H)-F_L\,h(x_N,T_N)-F_H\,h(y_1,T_1)
$$

**The idea.**
1. Principle: energy conservation over the whole adiabatic cascade.
2. Derivation:
   - Summing the stage balances `DE:559-561` over $j$ cancels the interstage terms because the flows are constant.
   - What remains is the light inlet (slot 0) minus the light outlet (stage $N$), plus the heavy inlet (slot $N+1$) minus the heavy outlet (stage 1).
3. Case design:
   - $N=3$ with arbitrary, non-steady stage states and distinct inlet compositions.
   - Both role assignments are run, and the outlet terms use stage temperatures only.
4. Defect: in the branch light = solvent the code's inlet terms use the swapped temperatures, while the expected value uses each stream's own temperature.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?**
  - Telescoping is exact when `light_flows` and `heavy_flows` are uniform (`DE:355-361`).
  - The outlet slots are `h_light[N]` at `temp_augm[N]` $=T_N$ and `h_heavy[0]` at $T_1$ (`DE:344-347`, `:551-557`), which is what c3 uses.
- **Is the expected value independent of the implementation?**
  - c3 recomputes $h$ with its own `_h` from the JSON polynomials and does not call PharmaPy for the expected value.
  - It uses the same $c_p$ data and integral form as `ThermoModule.py:318-350`, which is the model's property law.
- **Conventions physics does not fix:**
  - (a) $T_{ref}=298.15$ K is hard-coded in `_h`, matching the default at `ThermoModule.py:301`. It does not cancel in the branch light = solvent. Species B's $c_p$ differs from the others (json line 21 vs 6, 38, 53, 69), and the net B in-minus-out is $3(0-0.15)+5(0.30-0.25)=-0.20\ \mathrm{mol\,s^{-1}}$. In the other branch it is $5(0.30-0.15)+3(0-0.25)=0$.
  - (b) It assumes the light phase enters stage 1 and the heavy phase stage $N$, which is the code's indexing (`DE:344-345`).
- **Units, basis, tolerance.**
  - J/s on a mole basis on both sides, divided by $\sum\lvert\text{terms}\rvert$.
  - $10^{-8}$; with no solver involved, only round-off is expected.
- **Could it fail?** Yes. In the branch light = solvent, the code's sum contains $3\,h(x^{in},350)+5\,h(y^{in},290)$, while the expected value contains $3\,h(x^{in},290)+5\,h(y^{in},350)$. A per-stage error that nets to zero across stages would not show in this sum.
- **Open:**
  - Whether a patch could change $T_{ref}$ or the stage direction without being physically different.
  - `_PATH` is relative.
  - The `k_fun` stub is never called.

## Overlap
- All three call only `get_augmented_arrays` and `energy_balances`. They set `target_states` by hand, so none exercises the `idx_raff` role selection (`DE:605-620`) or a full solve.
- c1 and c3 both compare with a value built outside PharmaPy. c1 isolates the flow-to-temperature pairing; c3 also covers the composition-to-temperature pairing and outlet terms, but only through the sum over stages.
- Of the three, only c2 compares stages one by one, and it also covers `temp_eqns`. It has no external reference value.

## Questions for the expert
1. c1: is a check that only sees the flow-to-temperature pairing (uniform $z$, $N=1$) enough to exercise the issue's composition-to-temperature mismatch?
2. c1: does computing $T^*$ from a reimplementation of the code's $c_p$ integral count as independent of the implementation?
3. c2: is invariance under relabelling a statement of the physical law, given that an implementation that ignores inlet temperatures would also pass?
4. c3: is $T_{ref}=298.15$ K a convention physics does not fix and that the expected value copies from the code, given that it does not cancel in the tested branch?
5. c3: is "light enters stage 1" a code convention that a valid patch could change, or is it fixed by the model's definition?
6. All: is setting `target_states` by hand, rather than reaching `idx_raff == 0` through `initialize_model`, acceptable for exercising the code the issue names?
