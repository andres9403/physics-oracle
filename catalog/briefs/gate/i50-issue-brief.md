# Issue #50 brief: `SolidPhase` mole count (stale mass, missing kg-to-g factor)

All `file:line` references point into the pre-fix snapshot (commit `3350574d80`, no git history), path prefix `pre/`.

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` |
| Repository | PharmaPy (snapshot directory `pre/`) |
| Checkout HEAD | unused; static snapshot at `3350574d80` |
| Base / Merge-base / Head SHAs | base = `3350574d80`; no PR, no head |
| Baseline anchor | none; `repo-baseline.md` not read or created (blinded-experiment rule) |
| Issue / PR links | Issue #50 (text supplied locally); no PR |
| Execution | not run (experiment rule); static reading + pure arithmetic |
| CI on head | n/a |
| Verdict | Both claims hold statically: `PharmaPy/Phases.py:927` divides the constructor argument `mass` (not `self.mass`) by `mw_av` with no `× 1000`. Issue cites line 924; the line is 927 in this snapshot. |

## Plain-language intuition

PharmaPy describes material as phase objects (liquid, vapor, solid). Each object carries an amount in several bases: mass (kg), volume (m³) and moles. A user who builds a solid, for example crystals leaving a crystallizer or a solid feed stream, gives either a mass directly or a particle-size distribution / moments from which the mass is derived. Code that keeps mole-based inventories of a flowsheet then reads the solid's `moles` (or `mole_flow` on a stream) the same way it reads a liquid's.

The issue reports two defects in how the solid computes its mole count. (1) The liquid and vapor classes report moles in **mol**; the solid uses the same formula without the factor 1000, so its number is in **kmol**: 1000 times smaller than a liquid of the same mass and composition. (2) When the solid's mass comes from the size distribution and not from the `mass` argument, the mole count is computed from the argument (left at its default 0) and is therefore **zero**, even though the object has a positive mass.

## Mathematical and code delta

No repository baseline card is available (none was created, per experiment rules), so the relevant contracts are stated here.

**Units of shared quantities (verified):**

| Quantity | Units / basis | Evidence |
| --- | --- | --- |
| `self.mw` (per species) | g/mol (= kg/kmol) | `cpMass = cpMole / self.mw * 1000  # J/kg/K` at `PharmaPy/ThermoModule.py:161`; `rhoMass / self.mw  # kmol/m**3 (mol/L)` at `ThermoModule.py:290`; sample data `"mw": 28.0134` at `data/evaporator/props_nitrogen.json:5` |
| `mass` | kg (phase) or kg/s (stream) | docstring `PharmaPy/Phases.py:823-824`; `stream.mass_flow  # [kg/s]` at `PharmaPy/SimExec.py:651` |
| `rho_solid`, `getDensity()` | kg/m³, mass-basis mixing | `ThermoModule.py:288,306`; `Phases.py:1063-1074` |
| `mass_frac`, `mole_frac` | dimensionless, 1-D over species | `Phases.py:878-882`; conversion `ThermoModule.py:410-412` |
| Liquid/vapor `moles` | mol | `mass / mw_av * 1000` at `Phases.py:229,234` and `551,556`; inverse `moles * mw_av / 1000  # kg` at `238,560` |
| Consumer expectation | mol, mol/s | `stream.moles  # [mol]` and `stream.mole_flow  # [mol/s]` at `SimExec.py:644,658` |

**Governing relations (textbook):**

```text
x_i   = (w_i / M_i) / ∑_j (w_j / M_j)                      mass → mole fraction
M̄     = ∑_i x_i M_i = 1 / ∑_i (w_i / M_i)                  [g/mol]
n     = 1000 · m / M̄                                        m [kg] → n [mol]
ρ_mix = 1 / ∑_i (w_i / ρ_i)                                 [kg/m³]
V     = k_v · μ₃ ,   m = ρ_mix · V                          from 3rd moment
```

**What `SolidPhase.__init__` does now (`Phases.py:859-940`):**

```text
L876  self.mass = mass                      (constructor argument, default 0)
L878  mass_frac = atleast_1d(mass_frac); L879 zeros → eps
L882  self.mole_frac = frac_to_frac(mass_frac)
L886  if moments given:  self.moments = moments            (solid_spec = True)
L895  elif distrib given: distrib rescaled, moments 0..num_mom-1 computed
L919  if solid_spec:
L920-922  if self.mass == 0:  self.vol = moments[3]·kv ;  self.mass = self.vol·dens
L924      else:               self.vol = self.mass / dens
L926  mw_av = mole_frac · mw                                [g/mol]
L927  self.moles = mass / mw_av                             ← local arg `mass`, no ×1000
```

Divergence, as the issue states it:

```text
implemented:   n_solid = m_arg / M̄          → kmol numerically, and 0 whenever m_arg = 0
liquid/vapor:  n       = 1000 · m / M̄       → mol
```

- Explicit-mass path (`mass > 0`): `self.mass == mass`, so only the factor 1000 differs.
- Moments/distribution path with `mass = 0`: `self.mass` is set at `Phases.py:922` but line 927 still uses `mass = 0`, so `self.moles = 0`.
- No-size-data path (`Phases.py:909-910`): `self.vol` is never set; `self.moles = mass / mw_av` still runs.

**Downstream path:** `SolidStream.__init__` passes `mass=mass_flow` (`PharmaPy/Streams.py:230-233`), then copies `self.mass_flow = self.mass` and `self.mole_flow = self.moles` (`Streams.py:235,237`). The stream's "moles" is therefore a flow, and inherits both defects. `SolidStream` passes no `moments` (line 232 is commented out), so only the `distrib` route reaches `solid_spec`. A mass-derived `SolidStream` can report `mass_flow > 0` together with `mole_flow == 0`. Explicit-mass constructions include `Containers.py:486,493`.

**Conventions a checker needs:**

- Species order = key order of the JSON property file (`ThermoModule.py:87`); `mw`, `rho_solid` and fractions follow it.
- `SolidPhase(path_thermo, temp, temp_ref, pres, mass, ...)`: `temp_ref` is the 3rd positional argument (`Phases.py:859`). `SolidStream` passes `temp` positionally and everything else by keyword (`Streams.py:230`).
- `mass_frac` is mutated in place when the caller passes a float ndarray. `np.atleast_1d` returns the same object, and zeros are overwritten with `eps` (`Phases.py:878-879`).
- `self.moles` is assigned only at `Phases.py:927`. `SolidPhase.updatePhase` (`Phases.py:950-968`) changes `mass`/`vol`/`moments` but never `moles`.
- `SolidPhase` stores no `self.mw_av` (local variable only, `Phases.py:926`), unlike `LiquidPhase` (`Phases.py:246`).
- Moments from `getMoments` are multiplied by `(1e-6)^n` (`Phases.py:1058-1059`), i.e. um^n → m^n. The docstring describes user-supplied `moments` as "um**n" (`Phases.py:829`), and line 921 uses `moments[3]` directly.

## Compact trace

Illustrative made-up two-species solid (not from any repository fixture), checked with plain `python3` arithmetic:

```text
inputs: w = [0.7, 0.3],  M = [150, 50] g/mol,  ρ = [1400, 1000] kg/m³,  k_v = 0.6

mole fractions  x = (0.7/150, 0.3/50) / 0.0106667 = [0.4375, 0.5625]
M̄ = 0.4375·150 + 0.5625·50 = 93.75 g/mol
ρ_mix = 1 / (0.7/1400 + 0.3/1000) = 1250 kg/m³

Case A, explicit mass = 2.0 kg (L924 branch or no size data):
  L927:  self.moles = 2.0 / 93.75           = 0.021333   (kmol numerically)
  liquid convention (L229): 2.0/93.75·1000  = 21.333 mol
  ratio = 1000

Case B, moments given, mass = 0, μ₃ = 2.5e-3 (taken as m³):
  L921:  self.vol  = 2.5e-3 · 0.6           = 1.5e-3 m³
  L922:  self.mass = 1.5e-3 · 1250          = 1.875 kg
  L927:  self.moles = 0 / 93.75             = 0
  liquid convention on self.mass: 1.875/93.75·1000 = 20.0 mol
  ratio: undefined (0 reported vs 20 mol)

SolidStream with the same numbers: mole_flow copies self.moles (Streams.py:237),
so Case A gives 0.021333 instead of 21.333 mol/s; Case B gives mass_flow = 1.875 with mole_flow = 0.
```

## Risks and open questions

- **Sibling exposure:** any consumer that sums solid `moles`/`mole_flow` with liquid/vapor moles on a mole basis. `SimExec.get_raw_inlets` (`SimExec.py:573`, mole branch `643-662`) iterates over every phase of a mixed inlet (`SimExec.py:623-626`) and labels the result [mol].
- **Staleness beyond the constructor:** since `updatePhase` never refreshes `moles`, a solid's mole count can disagree with its mass after any update. This holds independently of line 927.
- **Line drift:** the issue cites `Phases.py:916-924` and `226-230`; in this snapshot the statements are at `919-927` and `226-229`. `Streams.py:235-237` matches.
- Open: I could not confirm statically whether user-supplied `moments` are meant in um^n (docstring, `Phases.py:829`) or m^n (what `getMoments` produces). The mass in Case B depends on that choice. The moles = 0 outcome does not.
- Open: in the `distrib` route with `mass == 0`, `getDistribution` keeps the raw distribution (`Phases.py:1024-1025`), documented as #/m³/um (`Phases.py:837-838`). `moments[3]·kv` is then per unit suspension volume, not an absolute m³. Whether `self.vol`/`self.mass` at `921-922` are absolute or specific is not resolvable statically.
- Open: behavior with `mass_frac=None` (the default). `np.atleast_1d(None)` gives an object array, and `frac_to_frac` would then receive it (`Phases.py:878-882`). I did not establish whether this path is usable, so the moles result there is unverified.
- Open: whether any caller deliberately relies on the kmol-valued solid `moles` (none found in the files read). `Extractors.py:49-51` and `Evaporators.py:100-102` read `.moles`/`.mole_flow` of their inlets, but I did not trace whether those inlets can be solids.

**Evidence (static only, snapshot `3350574d80`):** `PharmaPy/Phases.py` (1-15, 84-290, 506-560 grep, 810-1075), `PharmaPy/Streams.py` (1-30, 180-293), `PharmaPy/ThermoModule.py` (14-165, 284-325, 401-418), `PharmaPy/SimExec.py` (615-700), `PharmaPy/MixedPhases.py` (360-390), `data/evaporator/props_nitrogen.json` (grep). Grep over `PharmaPy/*.py` for `.moles`, `mole_flow`, `SolidPhase(`, `SolidStream(`. Arithmetic: `python3 -I -c` with typed-in numbers (and one `np.atleast_1d` identity probe).
