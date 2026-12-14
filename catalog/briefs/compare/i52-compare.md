# #52: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only; no review verdicts or run results. Not run: static reading.

**Headline:** When crystals are not unit cubes (shape factor other than one), a slurry built from size-distribution moments gets too little liquid, and a filter cake gets too large a bulk volume, because the crystals' third moment is used as their volume without the shape factor.

**The error:**

$$
V_{\ell,\text{code}} = V\Bigl(1-\underbrace{\mu_3}_{\text{should be } k_v\mu_3}\Bigr),
\qquad
V_{\text{cake,code}} = \frac{\overbrace{\mu_3^{\text{tot}}}^{\text{should be } k_v\mu_3^{\text{tot}}}}{1-\varepsilon}
$$

```python
slurry.Phases = (liq, sol); cake.Phases = (liq, sol)        # setters run the lines below
vol_liq = self.vol * (1 - self.moments[3])                 # MixedPhases.py:118  # <-- issue: no kv
self.Solid_1.updatePhase(moments=self.moments * self.vol)  # MixedPhases.py:119
self.Liquid_1.updatePhase(vol=vol_liq)                     # MixedPhases.py:120
self.porosity = self.Solid_1.getPorosity()                 # MixedPhases.py:568
self.cake_vol = self.Solid_1.moments[3] / (1 - self.porosity)  # MixedPhases.py:569  # <-- issue: no kv
vol_solid = mom_three * self.Solid_1.kv                    # MixedPhases.py:276 (sibling, has kv)
```

**Notation:** $V$ slurry volume [$\mathrm{m^3}$]; $V_\ell$ liquid volume in the slurry [$\mathrm{m^3}$]; $\mu_3$ third moment of the number density per unit slurry volume [$\mathrm{m^3\,m^{-3}}$]; $\mu_3^{\text{tot}}$ total third moment of the crystal population [$\mathrm{m^3}$]; $k_v$ volumetric shape factor (crystal volume $=k_vL^3$) [-]; $L$ crystal size [m]; $\varepsilon$ cake porosity [-]; $V_{\text{cake}}$ bulk cake volume [$\mathrm{m^3}$]; $m_s$ crystal mass [kg]; $\rho_s$ crystal density [$\mathrm{kg\,m^{-3}}$].

## TL;DR
- **Context:** `Slurry.Phases` (moments branch) sets the liquid volume and `Cake.Phases` sets the cake volume. The cake volume feeds cake height in deliquoring, washing and drying.
- **c1:** checks that slurry liquid volume equals $V(1-k_v\mu_3)$, with the expected value computed by hand from the inputs. Blind spot: it assumes $\mu_3$ is in SI per volume, and its $k_v=1$ case carries no signal.
- **c2:** checks that solid mass in the cake equals $\rho_s(1-\varepsilon)V_{\text{cake}}=m_s$, with $m_s$ as an input. It relies on $k_v\mu_3^{\text{tot}}=m_s/\rho_s$ holding exactly under PharmaPy's discretisation.
- **c3:** checks that $V_{\text{cake}}$ is unchanged when $k_v$ changes at fixed mass and volume CSD (metamorphic). It relies on the porosity being independent of $k_v$.
- **Key differences:** c1 is the only check on the slurry site, and its expected value is closed-form. c2 compares against an input mass but inherits the trapezoid, end-point and normalisation conventions. c3 compares PharmaPy against itself and needs no quadrature exactness.
- **Key differences (2):** porosity cancels algebraically in c2 but not in c3. In c3 a machine-epsilon guard in the porosity routine gives a $k_v$-dependent shift near the $10^{-6}$ tolerance.
- **Main open question:** does c2's exact discrete identity count as a shared convention, and is c3's tolerance above the porosity round-off it will see?

## The defect in detail
A crystal of size $L$ occupies $k_vL^3$, so the solids occupy $k_v\mu_3$ per unit slurry volume, not $\mu_3$. Sibling methods in the same class already use $k_v\mu_3$ (`MixedPhases.py:257, 276, 291`; also `Phases.py:931`), so one `Slurry` holds two different solid fractions. As the issue and the physics state it, the expected values are $V_\ell=V(1-k_v\mu_3)$ and $V_{\text{cake}}=k_v\mu_3^{\text{tot}}/(1-\varepsilon)$. Both differences vanish exactly when $k_v=1$, which is the default (`Phases.py:874`).

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | balance closure | balance closure | metamorphic |
| Law it checks (one line) | $V_\ell=V(1-k_v\mu_3)$ | $\rho_s(1-\varepsilon)V_{\text{cake}}=m_s$ | $V_{\text{cake}}(k_v)=V_{\text{cake}}(1)$ |
| PharmaPy code it calls (`file:line`) | `MixedPhases.py:100-120, 188`; `Phases.py:290-338` | `Phases.py:869-934, 1006-1073`; `MixedPhases.py:563-570` | same as c2 |
| Setup shortcuts (stubs, attributes set by hand, private methods) | none; public constructors and setter | none | none |
| Case (species, state, sizes) | $V=10^{-3}$, $\mu_3=0.2$, $k_v\in\{0.5,0.3,1\}$ | 20-pt grid 10–200 µm, $m_s=0.05$ kg, $k_v\in\{0.5,0.25\}$ | 15-pt grid 20–300 µm, $m_s=0.02$ kg, $k_v\in\{0.5,0.25\}$ |
| Where the expected value comes from | closed form from inputs | input $m_s$; $\rho_s$ from `getDensity` | PharmaPy run at $k_v=1$ |
| Numerical conventions the expected value shares with the code | none found | trapezoid rule, zero end values, discrete-sum normalisation | none for $\mu_3$; porosity routine's `eps` guard |
| Units and basis | $\mu_3$ taken as $\mathrm{m^3/m^3}$; docstring says µm$^n$ | $\mu_3^{\text{tot}}$ in $\mathrm{m^3}$, total | same as c2 |
| Tolerance, and the numerical error expected on this path | $10^{-6}$; round-off only | $10^{-6}$; round-off (porosity cancels) | $10^{-6}$; estimated porosity drift up to about $10^{-6}$–$10^{-5}$ |
| Does the case reach the term the issue describes? | yes, `MixedPhases.py:118` | yes, `MixedPhases.py:569` | yes, `MixedPhases.py:569` |

## c1

$$
V_\ell = V\,(1-k_v\mu_3)
$$

**The idea.**
1. Principle: volumes add up in a two-phase, void-free slurry.
2. Derivation: crystal volume per slurry volume is $\int n\,k_vL^3\,dL=k_v\mu_3$. Then $V_s=k_v\mu_3V$, and $V_\ell=V-V_s=V(1-k_v\mu_3)$.
3. Case: the moments are given directly, so the run takes the moments branch (`MixedPhases.py:114`). Two values $k_v\neq1$ expose the missing factor. $k_v=1$ is a control where code and expectation coincide.
4. Defect: the code returns $V(1-\mu_3)$, so the liquid volume is too small whenever $k_v<1$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The code's own solid fraction is $k_v\mu_3$ (`MixedPhases.py:276`). `getTotalVol` inverts exactly this relation, $V=V_\ell/(1-k_v\mu_3)$ (`MixedPhases.py:289-293`). The assumption of no gas phase matches `Slurry`, which classifies only liquid and solid here (`Phases.py:16-39`).
- **Is the expected value independent of the implementation?** Yes. `vol_slurry*(1-kv*mu3)` is computed from literals. The value read back is `Liquid_1.vol`, which `updatePhase(vol=...)` sets verbatim (`Phases.py:231-232, 337-338`).
- **Conventions physics does not fix:** none on this path. No grid or quadrature is involved, because the moments are supplied directly.
- **Units, basis, tolerance.** It treats `moments[3]` as dimensionless per slurry volume. That matches the code's use at `:118-119` and the comment at `:253`, but not the docstring "um**n" (`MixedPhases.py:59-61`). The tolerance is $10^{-6}$ on a purely algebraic path.
- **Could it fail?** By hand under the snapshot code:
  - $k_v=0.5$: code gives $10^{-3}(1-0.2)=8.0\times10^{-4}$ against $9.0\times10^{-4}$, a relative error of $0.111$.
  - $k_v=0.3$: $8.0\times10^{-4}$ against $9.4\times10^{-4}$, a relative error of $0.149$.
  - $k_v=1$: $0$.
  - The candidate's comment calls the error "$k_v$-independent", but its own formula $(1-k_v)\mu_3/(1-k_v\mu_3)$ depends on $k_v$. This affects only the comment.
- **Open:**
  - The `SolidPhase` is built with no moments, distribution or mass. `solid_spec` stays False, so `vol` is never set and `mass=0` (`Phases.py:886, 929`). Whether `energy_balance`'s `newton` converges with a zero-mass solid (`MixedPhases.py:35-49, 188`) cannot be settled statically. If it does not, the check raises before returning.
  - Only `Liquid_1.vol` is checked. `Solid_1.vol` and `Solid_1.mass` are not checked (`Phases.py:979-980`).

## c2

$$
\rho_s\,(1-\varepsilon)\,V_{\text{cake}} = m_s
$$

**The idea.**
1. Principle: mass conservation in a packed bed, where solids fill the fraction $1-\varepsilon$ of the bulk volume.
2. Derivation: $V_s=(1-\varepsilon)V_{\text{cake}}$ and $m_s=\rho_sV_s$, hence $\rho_s(1-\varepsilon)V_{\text{cake}}=m_s$. If the code computes $V_{\text{cake}}=k_v\mu_3^{\text{tot}}/(1-\varepsilon)$, this requires $k_v\mu_3^{\text{tot}}=m_s/\rho_s$.
3. Case: the CSD is given as volume percent together with a mass, so `convert_distribution` builds a number density $\propto 1/k_v$ (`Phases.py:996-1002`). A uniform grid with zero end values makes the trapezoid moment exact (see conventions below). Two values $k_v\neq1$ are used.
4. Defect: the code gives $V_{\text{cake}}=\mu_3^{\text{tot}}/(1-\varepsilon)$, so the left side becomes $m_s/k_v$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?**
  - $\varepsilon$ is read back from `cake.porosity` (`MixedPhases.py:568`), so it cancels whatever the porosity model is.
  - `Phases.py:934` sets `sol.vol = m_s/\rho_s`, which matches the candidate's mass basis.
  - `getPorosity` uses its own hard-coded $k_v=0.524$ (`Phases.py:1110`). That does not matter here because $\varepsilon$ cancels.
- **Is the expected value independent of the implementation?** $m_s$ is an input literal. $\rho_s$ comes from `sol.getDensity()`, the same call `convert_distribution` uses (`Phases.py:1000`). The temperature and mass fractions are the same in both calls, so the values are identical.
- **Conventions physics does not fix:** $k_v\mu_3^{\text{tot}}=m_s/\rho_s$ holds exactly only through this chain:
  1. `getDistribution` normalises by the discrete sum, $\sum_ip_i=1$ (`Phases.py:1029`).
  2. The number density is $n_i=(m_s/\rho_s)\,p_i/(k_vx_i^3\,\Delta x)\cdot10^{18}$ (`Phases.py:1001-1002`).
  3. `getMoments` applies the trapezoid rule and a $10^{-18}$ factor (`Phases.py:1058-1059, 1070-1071`; `Commons.py:673-679`).
  4. This gives $\mu_3^{\text{tot}}=\frac{m_s}{\rho_sk_v\Delta x}\,\Delta x\bigl(\sum_ip_i-\tfrac{p_0+p_N}{2}\bigr)=\frac{m_s}{\rho_sk_v}$ only because $p_0=p_N=0$ and the grid is uniform.

  The candidate states this in its third assumption. A different quadrature in `getMoments`, or integral-based normalisation, would leave a discretisation-sized residual.
- **Units, basis, tolerance.** `distrib` is a total count per µm (`Phases.py:1002` comment "number/um"), so $\mu_3^{\text{tot}}$ is in $\mathrm{m^3}$, total. The tolerance is $10^{-6}$. Porosity cancels exactly, so only round-off remains.
- **Could it fail?** Under the snapshot code the left side is $m_s/k_v$, so the residual is $1/k_v-1$: $1$ at $k_v=0.5$ and $3$ at $k_v=0.25$. An implementation using `Solid_1.vol` instead of $k_v\mu_3$ would also give $0$.
- **Open:** whether the discrete exactness in the chain above counts as a convention the expected value copies. A `getMoments` change, outside the issue's sites, would move the residual.

## c3

$$
V_{\text{cake}}(k_v=a) = V_{\text{cake}}(k_v=1),\qquad a\in\{0.5,\,0.25\}
$$

**The idea.**
1. Principle: at fixed crystal mass and fixed volume-based CSD, the physical solid volume $m_s/\rho_s$ does not depend on how many crystals that volume is split into.
2. Derivation: $n\propto1/k_v$ (`Phases.py:1001`), so $\mu_3^{\text{tot}}\propto1/k_v$ and $k_v\mu_3^{\text{tot}}$ is constant. If $\varepsilon$ is also unchanged, then $V_{\text{cake}}=k_v\mu_3^{\text{tot}}/(1-\varepsilon)$ is unchanged.
3. Case: only `kv` differs between runs. The $k_v=1$ run is the reference, where code and physics agree. The zero end values are not needed for this relation, because $\mu_3$ is linear in $n$ for any quadrature.
4. Defect: the code gives $V_{\text{cake}}\propto\mu_3^{\text{tot}}\propto1/k_v$, so the ratio is $1/a$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?**
  - The law needs $\varepsilon$ to be independent of $k_v$.
  - In `getPorosity`, the user's $k_v$ enters only through `distrib`. It cancels in `frac_vol_cry` (`Phases.py:1119`) and in `D_mean`$=\mu_1/(\mu_0+\epsilon)$ (`Phases.py:1127`), except for the machine-epsilon guards. The shape factor there is hard-coded at $0.524$, with sphericity $0.7$ (`Phases.py:1107, 1110`).
  - Physically, packing does depend on particle shape. The code's model ignores the user's $k_v$, and the candidate's second assumption relies on that.
- **Is the expected value independent of the implementation?** No closed form is used. The reference is the same PharmaPy path at $k_v=1$, which makes this a metamorphic relation.
- **Conventions physics does not fix:** no quadrature exactness is needed. It does depend on the `eps` guard in `frac_vol_cry`. `eps` is `np.finfo(float).eps`$\approx2.2\times10^{-16}$ (`Phases.py:13`).
- **Units, basis, tolerance.** Basis is the same as c2. The tolerance is $10^{-6}$. Rough hand estimate of the `eps` effect:
  - Sum of bin volumes: $S=\sum$`vol_cry`$\approx0.524\times10^{-6}\times m_s/(\rho_sk_v)$. The extra $10^{-6}$ comes from µm-based `distrib` times a Δx in metres (`Phases.py:1101, 1118`).
  - With $m_s/\rho_s=0.02/1200=1.67\times10^{-5}$: $S\approx8.7\times10^{-12}/k_v$.
  - So $\epsilon/S\approx2.5\times10^{-5}k_v$. All volume fractions are scaled by $1-\epsilon/S$, which differs from the reference by about $1.3\times10^{-5}$ ($k_v=0.5$) and $1.9\times10^{-5}$ ($k_v=0.25$).
  - $V_{\text{cake}}\propto1/(1-\varepsilon)=V_T$ (`Phases.py:1150-1154`). Each node value is $V_T=V_0-C$, with $C$ linear in the fractions, so the relative shift is about $(C/V_T)\times(1.3\text{–}1.9)\times10^{-5}$. The factor $C/V_T$ is below 1 but was not computed. The drift may sit at or above $10^{-6}$ even when the defect is absent.
- **Could it fail?** Under the snapshot code the residual is $1/a-1$: $1$ at $a=0.5$ and $3$ at $a=0.25$. Any implementation where $k_v\mu_3^{\text{tot}}$ or `Solid_1.vol` sets the cake volume would remove this.
- **Open:** the size of the `eps`-induced porosity drift relative to $10^{-6}$ (estimate above, not run). Also, whether the expert reads "porosity independent of shape" as a property of the simulated model or as an assumption the physics does not support.

## Overlap
- c1 alone covers the slurry site (`MixedPhases.py:118`). c2 and c3 both cover only the cake site (`MixedPhases.py:569`).
- c2 and c3 build the same kind of `SolidPhase` (mass plus volume-percent CSD), so both go through `convert_distribution` and `getMoments`. c2 checks against an external mass. c3 checks invariance under $k_v$.
- c2 depends on quadrature exactness but not on the porosity model, because $\varepsilon$ cancels. c3 is the reverse: it does not depend on quadrature but does depend on the porosity's insensitivity to $k_v$, including the `eps` guard.
- None of them touches the uncited sibling `SolidPhase.updatePhase(distrib=...)` (`Phases.py:972-973`) or the downstream cake height (`SolidLiquidSep.py:199, 1161`; `Drying_Model.py:116`).

## Questions for the expert
1. (c1) Is it acceptable to treat `Slurry(moments=...)` as $\mathrm{m^n}$ per $\mathrm{m^3}$, given that the docstring says µm$^n$ (`MixedPhases.py:59-61`) while the code at `:118-119` and the MSMPR producer (`Crystallizers.py:2212, 2223`) use it dimensionlessly?
2. (c1) If `energy_balance` fails to converge with a zero-mass solid (`MixedPhases.py:188`; `Phases.py:886, 929`), does that change how you read the check?
3. (c2) Does the exact identity $k_v\mu_3^{\text{tot}}=m_s/\rho_s$ count as a numerical convention the expected value shares with the code? It rests on the trapezoid rule, zero end values and discrete-sum normalisation (`Phases.py:1029, 1001-1002, 1058-1059`; `Commons.py:673-679`).
4. (c3) Is a $10^{-6}$ tolerance above the porosity drift from the `eps` guard? The hand estimate is about $(C/V_T)\times1$–$2\times10^{-5}$ (`Phases.py:1119, 1150-1154`).
5. (c3) Is "cake porosity does not depend on the crystal shape factor" a property of the model being simulated (hard-coded $0.524$ at `Phases.py:1110`), and is that enough for the law to count as true?
