# Issue #156 brief: solid moles and mole flow after mass updates

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` (blinded: issue text + pre-fix source snapshot only) |
| Repository | PharmaPy (snapshot directory `pre/`, no git history) |
| Checkout HEAD | unused; snapshot stands for commit `ad72512c43` (pre-fix) |
| Base / Merge-base / Head SHAs | base `ad72512c43`; no PR or head inspected |
| Baseline anchor | none; no `repo-baseline.md` used or created (blinded run) |
| Issue / PR links | Issue #156 (follow-up to #50, found in PR #155, overlaps #148) |
| Execution | not run (rule of the experiment); static reading + pure-arithmetic check |
| CI on head | not applicable |
| Verdict | Confirmed statically: after construction, `SolidPhase.moles` and `SolidStream.mole_flow` are not recomputed by any of the update paths the issue names, so they hold the construction-time values while `mass` / `mass_flow` change |

## Plain-language intuition

PharmaPy simulates crystallizers, filters, dryers and holding tanks. Each solid phase carries how much solid there is, both as a mass (kg, or kg/s for a stream) and as an amount of substance (mol, or mol/s). For a solid whose composition does not change, those two numbers are tied together by one constant, the average molar mass: $n=1000\,m/\bar M$. When a crystallizer finishes, or a slurry is split into liquid and solid, the code writes a new solid mass. The issue reports that the mole number is not rewritten at the same time.

The result is a phase whose two amount fields disagree. Code that works on a mass basis (density, volume, enthalpy balances) sees the new value. Code that reads the mole basis sees the value from when the object was built. The size of the error equals the ratio of the old mass to the new mass, so it can be large.

## Mathematical and code delta

No `repo-baseline.md` exists for this blinded run, so the relations the issue relies on are given here.

Molar-mass conversion at constant composition ($w_i$ mass fraction, $M_i$ in g/mol):

$$
x_i=\frac{w_i/M_i}{\sum_j w_j/M_j},\qquad \bar M=\sum_i x_i M_i=\frac{1}{\sum_i w_i/M_i}\;[\text{g/mol}]
$$

$$
n=\frac{1000\,m}{\bar M}\;(m\,[\text{kg}]\to n\,[\text{mol}]),\qquad \dot n=\frac{1000\,\dot m}{\bar M}\;(\dot m\,[\text{kg/s}]\to\dot n\,[\text{mol/s}])
$$

Solid mixture density (ideal volume additivity, $\rho_i$ in kg/m³) and CSD volume ($\mu_3$ in m³ after the µm→m scaling):

$$
\rho_s=\frac{1}{\sum_i w_i/\rho_i},\qquad V=\frac{m}{\rho_s},\qquad \mu_k=\int f(L)\,L^k\,dL,\qquad V=k_v\,\mu_3
$$

Invariant the issue asks for, after every update:

$$
\frac{n\,\bar M}{1000}=m,\qquad \frac{\dot n\,\bar M}{1000}=\dot m
$$

**Units and basis on the path**

| Quantity | Units / basis | Where (`pre/PharmaPy/...`) |
| --- | --- | --- |
| `mw` | g/mol per species, from the JSON database | docstring `Phases.py:867-868`; `ThermoModule.py:106-109` loads JSON into `__dict__` |
| `mass_frac`, `mole_frac` | mass fractions [-] given; mole fractions derived with `frac_to_frac` | `Phases.py:897-901`; `ThermoModule.py:401-418` |
| `mw_av` | `dot(mole_frac, mw)` [g/mol] (equals the harmonic mass-fraction mean) | `Phases.py:944-945` |
| `mass` | kg (phase); a `SolidStream` passes `mass_flow` [kg/s] into the same slot | `Phases.py:895`; `Streams.py:230-231` |
| `moles` | `mass*1000/mw_av` [mol]; set once in `__init__` | `Phases.py:946-947` |
| `vol` | m³; $m/\rho_s$ or $k_v\mu_3$ | `Phases.py:937-942`, `1021`, `1026` |
| density | `1/dot(w, 1/rho_solid)` [kg/m³], no T dependence | `Phases.py:1124-1137`; `ThermoModule.py:284-314` |
| `moments[k]` | $\text{m}^k$ (count for $k=0$), after `(1e-6)**k` scaling of a um grid | `Phases.py:1090-1122` |
| `mass_flow`, `mole_flow` (SolidStream) | kg/s and mol/s; plain attributes copied from `mass`/`moles` in `__init__` | `Streams.py:235`, `237` |

**Code paths named in the issue (pre-fix behaviour)**

| Path | What it writes | What it leaves unchanged |
| --- | --- | --- |
| `SolidPhase.__init__` (`Phases.py:877-960`) | `mass`, `vol` (only when moments or distrib given, `937-942`), `mw_av`, `moles` (`944-947`) | — |
| `SolidPhase.updatePhase(distrib=…)` (`Phases.py:1015-1022`) | `distrib`, `moments`, `num_distrib`, $V=k_v\mu_3$, $m=V\rho_s$ | `moles` |
| `SolidPhase.updatePhase(mass=…)` (`Phases.py:1024-1026`) | `mass`, $V=m/\rho_s$ | `moles` |
| `SolidPhase.updatePhase(moments=…)` (`Phases.py:1028-1029`) | `moments` only | `mass`, `vol`, `moles` |
| `SolidStream` (`Streams.py:225-241`) | inherits `SolidPhase.updatePhase`; it has no override | `updatePhase` changes `mass`, not `mass_flow` or `mole_flow` |
| `SlurryStream.Phases`, moments branch (`MixedPhases.py:440-459`) | `Solid_1.updatePhase(moments=…)`, then `Solid_1.mass_flow = mass_sol`, `Solid_1.vol_flow = …` | `Solid_1.mole_flow`, `Solid_1.mass`, `Solid_1.moles` |
| `SlurryStream.Phases`, distrib branch (`MixedPhases.py:520-524`) | `Solid_1.updatePhase(x_distrib, distrib)` (sets `mass`, `vol`), then `Solid_1.mass_flow = mass_sol` | `Solid_1.mole_flow`, `Solid_1.moles` |
| `Slurry.Phases`, distrib branch (`MixedPhases.py:203-204`) | `Solid_1.updatePhase(distrib=…, mass=mass_sol)` | `Solid_1.moles` |

For comparison, `LiquidPhase.__set_amounts` (`Phases.py:224-248`) and `VaporPhase.__set_amounts` (`Phases.py:546-570`) recompute all three of `mass`, `vol` and `moles` on every update, with the precedence mass > vol > moles. `LiquidStream.updatePhase` copies them back to `*_flow` and then deletes `mass`, `vol`, `moles` (`Streams.py:189-211`). `SolidPhase` has no such step. Its own docstrings already state this: `Phases.py:871-873` and `1008-1010`.

**Conventions a checker needs**

- Species order is the key order of the JSON database. `mw`, `rho_solid`, `mass_frac` and `mole_frac` are 1-D arrays in that order.
- In the constructor, `mass_frac = np.atleast_1d(mass_frac)` and then `mass_frac[mass_frac == 0] = eps` (`Phases.py:897-898`). This mutates a caller's float ndarray in place. A list is copied first. Integer arrays would truncate `eps` to 0.
- `updatePhase` has no composition argument (`Phases.py:970-973`). `mass_frac`, `mole_frac` and `mw_av` keep their construction values, so $\bar M$ is constant across updates.
- `updatePhase` arguments default to `None`, and the branches run in the order `x_distrib` → `distrib` → `mass` → `moments`. An explicit `mass` overrides the mass derived from the distribution in the same call (`Phases.py:1012-1029`).
- A `SolidPhase` built with `mass > 0` and no moments or distribution never gets a `vol` attribute in `__init__` (the guard is `solid_spec`, `Phases.py:937`). `vol` first appears on the first `updatePhase(mass=…)` or `distrib=…` call.
- Scalars are expected here: `mass` is a float. `getMoments` returns a 1-D array for a 1-D `distrib` (`Phases.py:1104-1110`).

**Mole-basis consumers found statically**

- `SimExec.get_raw_inlets(basis='mole')` (`SimExec.py:573`). It loops over `inlet.Phases` for MixedPhases inlets (`622-624`). It reads `stream.moles` for batch inlets (`638-644`) and `stream.mole_flow` for continuous inlets (`657-658`).
- Mass-basis consumers read the updated values. Examples: `energy_balance(inst, 'mass_flow')` (`MixedPhases.py:34-48`, called at `527`) and density/volume.
- A grep of `Crystallizers.py`, `Containers.py` and `SolidLiquidSep.py` finds no read of a solid `.moles` or `.mole_flow`. These modules do call `Solid_1.updatePhase(mass=…/distrib=…)`: `Crystallizers.py:985`, `1768-1769`, `2238-2239`; `Containers.py:594`; `SolidLiquidSep.py:905`.

## Compact trace

This is an illustrative toy with made-up asymmetric numbers, checked with plain Python arithmetic (no PharmaPy import). Two solids: A with `mw` 120 g/mol and `rho_solid` 1400 kg/m³, B with 60 g/mol and 1800 kg/m³. `mass_frac = [0.7, 0.3]`.

```text
x      = (0.7/120, 0.3/60) / (0.7/120 + 0.3/60) = (0.53846, 0.46154)
M̄     = 0.53846·120 + 0.46154·60 = 92.3077 g/mol      [Phases.py:944]
ρ_s    = 1 / (0.7/1400 + 0.3/1800) = 1500 kg/m³       [ThermoModule.py:306]

SolidPhase(mass=1.5):
  moles = 1.5·1000 / 92.3077 = 16.25 mol              [Phases.py:946-947]
  (vol not set: no moments/distrib)                    [Phases.py:937]
updatePhase(mass=4.2):
  mass  = 4.2 kg,  vol = 4.2/1500 = 0.0028 m³          [Phases.py:1025-1026]
  moles = 16.25 mol (unchanged)
  relation value 1000·4.2/92.3077 = 45.50 mol
  gap = 45.50 − 16.25 = 29.25 mol; stored/relation = 1.5/4.2 = 0.357 (−64.3 %)

SolidStream(mass_flow=1.5):  mass_flow 1.5 kg/s, mole_flow 16.25 mol/s  [Streams.py:235-237]
stream.mass_flow = 4.2   (as at MixedPhases.py:458, 523)
  mole_flow = 16.25 mol/s (relation: 45.50 mol/s); mass = 1.5, moles = 16.25 unchanged
```

The mismatch factor is always $m_\text{old}/m_\text{new}$, whatever the composition, because $\bar M$ is fixed. The issue's own example ($\bar M=100$ g/mol, $2\to5$ kg, so 20 vs 50 mol) is the case $m_\text{old}/m_\text{new}=0.4$.

## Risks and reviewer checklist

- Stale solid moles or mole flow reach `get_raw_inlets(basis='mole')` for slurry inlets and for solid inlets that were updated after construction. This is the one mole-basis reader found statically.
- In the stream cases the mismatch is three-way. After `SlurryStream.Phases`, `Solid_1.mass_flow` (assigned), `Solid_1.mass` (set by `updatePhase` or left from construction) and `Solid_1.mole_flow` (from construction) can hold three different values. A checker has to choose which one is the reference.
- In the moments path, `SolidPhase.updatePhase(moments=…)` changes neither mass nor moles. Both stay at their construction values, so they stay consistent with each other but not with the new moments. Whether this falls inside the issue's "every supported update path" is not stated.
- Side observation, not part of the issue: the `elif self.mass_slurry > 0` branches use `dens_phases` without defining it in that branch (`MixedPhases.py:199`, `516`). `SlurryStream` also reads `vol_phases` at `524`.

Open questions (cannot be resolved statically):

- Whether the `SolidStream.mole_flow` in the issue should follow `mass_flow` alone, or also `SolidPhase.mass` after a `SolidStream.updatePhase(mass=…)` call (which today changes neither `*_flow` field).
- Whether the moles of a zero-mass phase ($n=0$) or an `eps`-padded composition matter for the checks. `eps` padding shifts $\bar M$ only at the $10^{-16}$ level.
- The issue cites PR #155 head `7156e73`. The snapshot is `ad72512c43`. Their line numbers or constructor details may differ.
- Whether `mw` in every shipped JSON database is really in g/mol. Only the docstring (`Phases.py:867-868`) and test fixtures (`tests/test_solid_phase_moles.py:20-21`) say so.

Evidence (snapshot `ad72512c43`, read-only):

- Read: `issue-156.md`; `pre/PharmaPy/Phases.py` (1-100, 200-345, 812-1140, 1245-1278); `pre/PharmaPy/Streams.py` (105-130, 185-243); `pre/PharmaPy/MixedPhases.py` (34-210, 367-530); `pre/PharmaPy/ThermoModule.py` (100-142, 284-325, 401-418); `pre/PharmaPy/SimExec.py` (545-560, 595-690); excerpts of `Crystallizers.py`, `Containers.py`; `pre/tests/test_solid_phase_moles.py`, `pre/tests/test_solid_stream_mole_flow.py`.
- Commands: `grep -n` for `.moles`, `mole_flow`, `updatePhase`, `mass_flow` across `pre/PharmaPy/*.py`; `python3 -c` arithmetic for the trace.
