# #156: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only; no review verdicts or run results. Not run: static reading.

**Headline:** When a solid phase's mass, or a solid stream's mass flow, is changed after the object is built, its mole amount (or molar flow) keeps the value from construction, so the mass basis and the mole basis disagree.

**The error:** what the code stores after an update to a new mass $m'$:

$$
n_{\text{code}} = \underbrace{\frac{1000\,m_0}{\bar M}}_{\text{should be } 1000\,m'/\bar M},\qquad
\dot n_{\text{code}} = \underbrace{\frac{1000\,\dot m_0}{\bar M}}_{\text{should be } 1000\,\dot m'/\bar M},\qquad
\frac{1}{\bar M}=\sum_i \frac{w_i}{M_i}
$$

```python
phase.updatePhase(mass=m_new); phase.moles          # or: stream.mass_flow = m_new; stream.mole_flow
self.moles = mass_grams / mw_av                     # Phases.py:947  (constructor only)
if distrib is not None:                             # Phases.py:1015
    self.mass = self.vol * self.getDensity()        # Phases.py:1022  <-- issue: moles not recomputed
if mass is not None:                                # Phases.py:1024
    self.mass = mass                                # Phases.py:1025  <-- issue: moles not recomputed
    self.vol = mass / self.getDensity()             # Phases.py:1026
self.mass_flow = self.mass                          # Streams.py:235  (plain attribute)
self.mole_flow = self.moles                         # Streams.py:237  <-- issue: copied once, never refreshed
self.Solid_1.mass_flow = mass_sol                   # MixedPhases.py:458, 523  <-- issue: mole_flow left stale
```

**Notation:** $m$ solid mass [kg]; $\dot m$ solid mass flow [$\mathrm{kg\,s^{-1}}$]; $n$ solid amount [mol]; $\dot n$ molar flow [$\mathrm{mol\,s^{-1}}$]; $m_0,\dot m_0$ values at construction; $m',\dot m'$ values after the update; $w_i$ mass fraction of species $i$ [-]; $M_i$ molar mass [$\mathrm{g\,mol^{-1}}$]; $\bar M$ mixture molar mass [$\mathrm{g\,mol^{-1}}$]; 1000 converts kg to g.

## TL;DR
- **Context:** `SolidPhase`/`SolidStream` hold both mass and mole amounts. Crystallizers, containers, slurries and solid–liquid separators update the mass. The mole-basis reader is `get_raw_inlets(basis='mole')`.
- **c1:** checks $n=1000\,m\sum_i w_i/M_i$ after `updatePhase(mass=…)` (increase, then decrease). The expected value is hand-computed from database constants. It does not cover distribution or stream paths.
- **c2:** checks the same relation after `updatePhase(distrib=…)` alone and with an explicit `mass`. Path A takes $m$ from PharmaPy's own output. It does not cover the mass-only path or streams.
- **c3:** checks $\dot n=1000\,\dot m\sum_i w_i/M_i$ after assigning `SolidStream.mass_flow` directly. It assumes the fix makes plain attribute assignment synchronize.
- **Key differences:** c1 and c3 compare against fully hand-computed numbers. c2 path A compares two PharmaPy outputs ($n$ vs $m$) through a hand-computed $\bar M$.
- **Key differences:** each covers a different update path: mass branch, distribution branch, stream attribute.
- **Main open question:** does the fix synchronize bare `mass_flow =` assignment (c3's premise), or only the update methods that callers use?

## The defect in detail
For a solid of fixed composition, mass and amount are tied by one constant, $\bar M$. The constructor applies it once (`Phases.py:944-947`). The update branches rewrite `mass` and `vol` but not `moles` (`Phases.py:1015-1026`). `SolidStream` copies `mass`/`moles` into plain attributes `mass_flow`/`mole_flow` once (`Streams.py:235-237`), and `SlurryStream` overwrites `mass_flow` directly (`MixedPhases.py:458`, `523`). By the issue and by the physics, after every update a consistent implementation stores $n=1000\,m'/\bar M$ (and $\dot n=1000\,\dot m'/\bar M$), as `LiquidPhase` already does. The error vanishes only when $m'=m_0$. Otherwise the stored amount is off by the factor $m_0/m'$, whatever the composition. The code's own docstrings acknowledge the stale `moles` (`Phases.py:871-873`, `1008-1010`).

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | dimensional (mass→mole conversion) | dimensional (mass→mole conversion) | dimensional (mass-flow→mole-flow conversion) |
| Law it checks (one line) | $n=1000\,m'\sum_i w_i/M_i$ | $n=1000\,m'\sum_i w_i/M_i$, $m'$ from distrib or explicit | $\dot n=1000\,\dot m'\sum_i w_i/M_i$ |
| PharmaPy code it calls (`file:line`) | `SolidPhase.__init__` `Phases.py:877`; `updatePhase` `Phases.py:1024-1026` | `__init__` distrib branch `Phases.py:914-940`; `updatePhase` `1015-1026` | `SolidStream.__init__` `Streams.py:226-237`; attribute assignment only |
| Setup shortcuts (stubs, attributes set by hand, private methods) | none | none | sets `mass_flow` by hand (that is the path under test) |
| Case (species, state, sizes) | A/B 0.6/0.4, three species at 0; 2 → 5 → 0.75 kg | same composition; 4-node $\mu$m grid; ×3 distrib; 0.5×distrib with 4 kg | same composition; 2 → 5 → 0.75 kg/s |
| Where the expected value comes from | hand constants $M_A=100$, $M_B=50$ and the input $m'$ | path A: `ph.mass` × hand $1/\bar M$; path B: input 4 kg | hand constants and the input $\dot m'$ |
| Numerical conventions the expected value shares with the code | none; $\bar M$ is exact algebra | path A: $m'$ from trapezoid on the grid, but it cancels in $n/m$ | none |
| Units and basis | kg, g/mol, mol; ×1000 | kg, g/mol, mol; ×1000 | kg/s, g/mol, mol/s; ×1000 |
| Tolerance, and the numerical error expected on this path | $10^{-6}$ relative; round-off and eps padding $\sim10^{-15}$ | $10^{-6}$; round-off only | $10^{-6}$; round-off only |
| Does the case reach the term the issue describes? | yes, `Phases.py:1025` | yes, `Phases.py:1022` and `1025` | yes, `Streams.py:237` stale after reassignment |

## c1

$$
n_{\text{after}} = 1000\,m'\left(\frac{w_A}{M_A}+\frac{w_B}{M_B}\right)
$$

**The idea.** Changing how much solid there is, without changing what it is made of, scales the amount of substance in proportion to the mass.
1. Principle: change of basis from mass to moles at fixed composition.
2. Derivation: $n_i = 1000\,w_i m/M_i$ (moles of species $i$). Summing, $n=\sum_i n_i = 1000\,m\sum_i w_i/M_i$. Composition is not an argument of `updatePhase` (`Phases.py:970-973`), so $w_i$ is fixed.
3. Case design: the 0.6/0.4 split with $M_A\neq M_B$ makes $\bar M$ differ from both pure values. Zero fractions for C, D and solvent switch those species off. The increase (5 kg) and the decrease (0.75 kg) are both asymmetric with respect to 2 kg. The construction-time check confirms the baseline.
4. With the defect, `moles` stays at the construction value after each update.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The code itself uses $\bar M=\sum_i x_iM_i$ with $x$ from `frac_to_frac` (`Phases.py:944`, `ThermoModule.py:411`), which equals $1/\sum_i w_i/M_i$. The database gives `mw` A = 100 and B = 50 (`tests/Flowsheet/data/compound_database.json:3,19`). Zeros are replaced by `eps` (`Phases.py:898`, `15`), which shifts $\bar M$ at the $10^{-16}$ level. `mass_frac` is passed as `list(w)` and becomes a float array, so the caller's list is not mutated.
- **Is the expected value independent of the implementation?** Yes. $1/\bar M = 0.6/100+0.4/50=0.014\ \mathrm{mol\,g^{-1}}$ is typed in by hand, and $m'$ is the input.
- **Conventions physics does not fix:** species order (A, B first) must match the JSON key order (`ThermoModule.py:30`, `87`). No grid or quadrature is involved.
- **Units, basis, tolerance:** kg×1000/(g/mol) gives mol, which is consistent. Relative tolerance $10^{-6}$ is far above round-off.
- **Could it fail?** Hand arithmetic for pre-fix behaviour: construction gives $2\cdot1000\cdot0.014=28$ mol, which matches. After 5 kg, the stored value is 28 mol against an expected 70 mol, so the residual is $42/70=0.6$. After 0.75 kg, it is 28 against 10.5 mol, so $17.5/10.5\approx1.67$. The `mass` sub-checks are 0 (`Phases.py:1025`).
- **Open:** the database path is relative (`ThermoModule.py:25`), so it resolves only if the run starts at the repository root. The distribution branch (`Phases.py:1022`) is not exercised.

## c2

$$
n_{\text{after}} = 1000\,m'\sum_i \frac{w_i}{M_i},\qquad m'=\begin{cases}k_v\,\mu_3\,\rho_s & \text{distribution only}\\ 4\ \mathrm{kg} & \text{explicit mass}\end{cases}
$$

($k_v$ volumetric shape factor [-]; $\mu_3$ third moment of the size distribution [$\mathrm{m^3}$]; $\rho_s$ solid mixture density [$\mathrm{kg\,m^{-3}}$].)

**The idea.** A new crystal-size distribution changes how much solid is present but not its composition, so the amount must follow whatever mass the update ends with.
1. Principle: the same mass-to-mole change of basis at fixed composition.
2. Derivation: $V=k_v\mu_3$ and $m'=\rho_sV$ (`Phases.py:1021-1022`), then $n=1000\,m'/\bar M$. When `mass` is also passed, the explicit value overrides (`Phases.py:1024-1026`, docstring `1005-1006`).
3. Case design: with `mass=0` the distribution is stored without normalization (`Phases.py:1085-1086`), so scaling it by 3 scales $m$ by 3. The sanity gate `m_after > 2*m_before > 0` makes sure the inventory really changed. Path B passes 0.5× the distribution together with 4 kg, which isolates the precedence rule.
4. With the defect, `moles` stays at the value from the constructor's distribution-derived mass (`Phases.py:938-947`).

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** It holds for the same reasons as c1. The constructor and the update both call `getMoments` with the trapezoid rule (`Phases.py:1108`, `Commons.py:673-679`) and the $10^{-18}$ scaling (`Phases.py:1119-1120`). The grid $[0,100,200,300]$ is uniform, so `dx` = 100 (`Phases.py:1059-1062`).
- **Is the expected value independent of the implementation?** Partly. $\bar M$ is hand-computed. In path A, $m'$ is read from `ph.mass`, which is PharmaPy output, so the check compares two outputs of the same update. In path B, $m'$ is the input 4 kg.
- **Conventions physics does not fix:** path A's $m'$ depends on the trapezoid rule and the grid, but $n/m'$ does not, so a change of quadrature would move both sides together. The sanity gate relies only on linearity in the distribution.
- **Units, basis, tolerance:** as in c1. The distribution is in $\#/\mu\mathrm{m}$ with $x$ in $\mu$m, so $\mu_3$ comes out in $\mathrm{m^3}$ after scaling.
- **Could it fail?** Hand arithmetic: $f\,x^3 = [0,\,10^{13},\,10^{13},\,0]$. The trapezoid sum is $100\cdot(0.5+1+0.5)\cdot10^{13}=2\times10^{15}$, so $\mu_3=2\times10^{-3}\ \mathrm{m^3}$ and $V=10^{-3}\ \mathrm{m^3}$. Next, $\rho_s=1/(0.6/1230+0.4/864.7)\approx1052\ \mathrm{kg\,m^{-3}}$, so $m_0\approx1.052$ kg and $n_0\approx14.73$ mol. Path A: $m'\approx3.157$ kg and the expected value is $\approx44.2$ mol, so the residual is $1-1/3\approx0.667$. Path B: the expected value is $4000\cdot0.014=56$ mol, so the residual is $(56-14.73)/56\approx0.74$.
- **Open:** whether the fix synchronizes `moles` on the distribution branch. The issue's criterion says "every supported update path", but its evidence only names `mass=`. If the trapezoid result in path A is exactly linear in round-off, the gate passes; it is not run. The path is relative, as in c1.

## c3

$$
\dot n_{\text{after}} = 1000\,\dot m'\left(\frac{w_A}{M_A}+\frac{w_B}{M_B}\right)
$$

**The idea.** For a stream of fixed composition, the molar flow must track the mass flow whenever the mass flow is reset.
1. Principle: the mass-to-mole change of basis applied to rates.
2. Derivation: $\dot n_i=1000\,w_i\dot m/M_i$, then sum over $i$. $\bar M$ is unchanged because composition is not reassigned.
3. Case design: the same composition as c1, with flows of 2 → 5 → 0.75 kg/s. The update is a bare `stream.mass_flow = …`, which mimics `MixedPhases.py:458`, `523`.
4. With the defect, `mole_flow` stays at 28 mol/s, because it is a plain attribute copied once (`Streams.py:237`).

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The relation holds. `SolidStream` passes `mass_flow` into `mass` (`Streams.py:231`), so `moles` is really a flow at construction. There is no property or setter on `mass_flow` in this snapshot (`Streams.py:225-241`). The premise that direct assignment must synchronize depends on how the fix is built: a property setter, or caller-side changes in `MixedPhases`.
- **Is the expected value independent of the implementation?** Yes. It is the hand constant 0.014 mol/g times the input $\dot m'$.
- **Conventions physics does not fix:** only species order. Nothing else.
- **Units, basis, tolerance:** kg/s×1000/(g/mol) gives mol/s. Tolerance $10^{-6}$.
- **Could it fail?** Pre-fix, the residuals are the same as in c1: 0.6 after 5 kg/s and $\approx1.67$ after 0.75 kg/s. The `mass_flow` sub-checks are trivially 0.
- **Open:** the check does not touch `SolidStream.updatePhase(mass=…)`, which changes `mass` but neither `*_flow` field (`Phases.py:1025`). A fix that adds a stream-specific update method, and has `MixedPhases` call it, would satisfy "without requiring callers to update both manually" while leaving bare assignment unsynchronized. The issue's own evidence uses bare assignment.

## Overlap
- c1 and c3 share the composition, the asymmetric sequence and the hand constant. c1 covers the phase `mass=` branch (`Phases.py:1024-1026`). c3 covers the stream attribute (`Streams.py:237`).
- Only c2 reaches the distribution branch (`Phases.py:1015-1022`) and the distrib+mass precedence. Its path B also hits the `mass=` branch, which partly overlaps c1.
- None covers `updatePhase(moments=…)` (`Phases.py:1028-1029`), the `SlurryStream`/`Slurry.Phases` callers (`MixedPhases.py:204`, `457-458`, `522-523`), or `SolidStream.updatePhase`.

## Questions for the expert
1. (c3) Is a bare assignment to `mass_flow` a "supported update path" that the fix must synchronize, or is synchronizing through `MixedPhases`/update methods enough?
2. (c2) Is the distribution-only update inside the scope of "every supported update path", given that the issue's evidence names only `mass=`?
3. (c2) In path A, $m'$ is read from PharmaPy output. Do you treat $n$ vs `ph.mass` as an independent expected value, or as a relation between outputs (and does that matter, given that $\bar M$ is hand-computed)?
4. (c1, c2, c3) Does the relative database path, which depends on the working directory, affect whether the checks exercise the code as claimed in your harness?
