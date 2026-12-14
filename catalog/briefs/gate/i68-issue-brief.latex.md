# Issue #68 brief: crystallizer energy balances (MSMPR / SemibatchCryst / Slurry)

## State and verdict

| Field | Value |
| --- | --- |
| Mode | `issue-only` (blinded; issue text + static snapshot only) |
| Repository | PharmaPy snapshot at `4e1ea8be5e` (pre-fix), paths below relative to `pre/` |
| Checkout HEAD | Unused; snapshot has no git history |
| Base / Merge-base / Head SHAs | Base `4e1ea8be5e`; no merge-base or head (no PR) |
| Baseline anchor | None; `repo-baseline.md` deliberately not read or created in this run |
| Issue / PR links | Issue #68 (local copy `issue-68.md`); no PR |
| Execution | not run — PharmaPy execution disallowed; static + pure-math check used |
| CI on head | n/a |
| Verdict | All four cited code paths exist in the snapshot as the issue describes; issue line numbers are offset (often by +30) from the snapshot |

## Plain-language intuition

A crystallizer model tracks crystal sizes, dissolved concentration and, unless temperature is imposed, tank temperature (plus a cooling-jacket temperature). Temperature matters because solubility, and therefore supersaturation, nucleation and growth, depend on it. Two unit types are involved: `MSMPR` (continuous, constant-volume stirred tank with feed and outflow) and `SemibatchCryst` (fed tank with no outflow, volume grows).

The issue reports four problems in these temperature equations: (1) a continuous tank declared adiabatic (no jacket) still evaluates a jacket term with a missing jacket temperature and crashes; (2) the semibatch jacket equation reads two attributes that are never set and crashes in the default (jacketed) configuration; (3) when the feed is a plain liquid, its enthalpy is per kilogram while the tank enthalpy it is compared with is per cubic metre, so the feed's heat contribution is off by roughly a liquid density ($\sim 10^3$); (4) a helper silently rewrites a list of volume fractions that the semibatch model then reuses for the slurry enthalpy, inflating the solid share by $1/\phi_l$.

## Mathematical and code delta

No baseline card is used; relations below are textbook, symbols mapped to the snapshot.

**Phase enthalpies (sensible only, ideal mixing).** `ThermoModule.getEnthalpy` (`PharmaPy/ThermoModule.py:195-249`):

$$
\hat h_{\text{phase}}(T)=\sum_i w_i\,\frac{1000}{M_i}\int_{T_{\text{ref}}}^{T}c_{p,i}(T')\,dT'\;[\text{J/kg}],\qquad T_{\text{ref}}=298.15\ \text{K},\qquad c_{p,i}=\sum_k a_{ik}T^k\ [\text{J/(mol K)}]
$$

$M_i$ is in g/mol, so $1000/M_i$ converts J/mol to J/kg. No heat of solution or mixing term; the only latent term is a hardcoded `dh_cryst = −1.46e4` J/kg (`Crystallizers.py:1895`, `:2215`). Liquid and solid densities are $T$-independent (`ThermoModule.py:284-292`), mixed as $\rho=1/\sum_i w_i/\rho_i$ (`:306`).

**Slurry (volumetric) mixture** — `Slurry.getEnthalpy` / `getCp` (`PharmaPy/MixedPhases.py:297-343`):

$$
H_{sp}=\phi_l\rho_l\hat h_l+\phi_s\rho_s\hat h_s\ [\text{J/m}^3],\qquad C=\phi_l\rho_l c_{p,l}+\phi_s\rho_s c_{p,s}\ [\text{J/(m}^3\,\text{K)}],\qquad C'=\phi_l\rho_l c_{p,l}+\frac{\phi_s}{\phi_l}\rho_s c_{p,s}
$$

$H_{sp}$ uses `volumetric=True` by default (`:297`, `:312`); $C$ is `times_vliq=False` (`:341`); $C'$ is `times_vliq=True` via `volfracs[1] *= 1/volfracs[0]` (`:338-339`). `volfracs` is the caller's object; line 339 rebinds element `[1]` of that list in place, and `self.epsilon = volfracs` (`:335`) aliases it. `LiquidPhase.getEnthalpy` defaults `basis='mass'` (`Phases.py:367-368`); `LiquidPhase.getCp` defaults `basis='mole'` (`Phases.py:355`) but `Slurry.getCp` passes `basis='mass'` (`MixedPhases.py:320-324`).

**Textbook energy balances the code approximates** (W):

$$
\begin{aligned}
\text{MSMPR }(V\ \text{const},\ Q_{in}=Q_{out}=Q):&\quad VC\,\frac{dT}{dt}=Q\,(H_{in}-H_{sp})-\Delta H_c R_v V-UA\,(T-T_j)\\
\text{Semibatch (no outflow)}:&\quad VC\,\frac{dT}{dt}=Q\,H_{in}-\dot m_{in}\hat h_{sp}-\Delta H_c R-UA\,(T-T_j)\\
\text{Jacket}:&\quad \frac{dT_j}{dt}=\frac{F_j}{V_j}(T_{j,in}-T_j)-\frac{UA\,(T_j-T)}{\rho_j V_j c_{p,j}}
\end{aligned}
$$

$H_{in},H_{sp}$ in J/m³; $\hat h$ in J/kg; $\dot m_{in}=Q\rho_{in}$ [kg/s]; $U=1/(1/h_{tank}+1/h_{util})$ (`Crystallizers.py:319`).

**Inlet enthalpy, `_BaseCryst.unit_model`** (`Crystallizers.py:567-597`):

| Inlet type | `h_in` expression | Basis |
| --- | --- | --- |
| Slurry (`MixedPhases` module, `:570`) | `self.Inlet.getEnthalpy(inlet_temp, phis_in, rhos_in)` (`:587`) | J/m³ (volumetric default) |
| Liquid stream (else, `:588`) | `self.Inlet.getEnthalpy(temp=inlet_temp)` (`:593`) | J/kg (`basis='mass'` default) |

Slurry branch: $\phi_{in}=[1-k_v\mu_{3,in},\ k_v\mu_{3,in}]$ (`:584-585`); `rhos_in` evaluated at tank `temp`, not inlet temp (`:571`). Liquid branch: `rhos_in = [ρ_liq_in, None]` (`:589-592`), `phis_in = [1, 0]` (`:595`); composition used for `h_in` and $\rho_{in}$ is the stream object's current `mass_frac` attribute (`Phases.py:370-372`), not the interpolated `u_input['Liquid_1']['mass_conc']`.

**`MSMPR.energy_balances`** (`Crystallizers.py:1879-1930`): `phis` $=[\phi_l,1-\phi_l]$ with $\phi_l=1-k_v\mu_3$ (`:1888-1890`); `h_sp` computed before `getCp` and `getCp` called without `times_vliq` (`:1891-1892`). `flow_term` $=Q(h_{in}-h_{sp})$ (`:1903`); `source_term` $=\Delta H_c R V$ (`:1904`, $R$ in kg/(m³ s)). Branches: `'temp' in controls` → `ht_term = C·vol` (`:1906-1907`); `elif 'temp' in self.states_uo` → $UA(T-T_{ht})$ (`:1908-1909`). There is no `self.adiabatic` test. The non-`heat_prof` path always calls `self.Utility.get_inputs`, uses `self.Utility.cp/.rho`, and returns `(dtemp_dt, dtht_dt)` (`:1914-1930`).

**`SemibatchCryst.energy_balances`** (`Crystallizers.py:2193-2255`): `phis` $=[\phi,1-\phi]$, $\phi=V/(V+k_v\mu_3)$ (`:2202-2206`); `dens_slurry` $=\rho\cdot\phi$ before mutation (`:2207`); `getCp(..., times_vliq=True)` (`:2210-2211`) then `getEnthalpy(temp, phis, rho_susp)` with the same list (`:2212`). `accum_term` $=Q\rho_{in,l}h_{sp}/\rho_{sl}$ (`:2220-2223`), `flow_term` $=Q\,h_{in}$ (`:2224`), `source_term` $=\Delta H_c R$ (`:2226`, $R$ in kg/s). `self.adiabatic` → `ht_term = 0` (`:2231-2234`). If `temp_ht is not None` (`:2242`) it reads `self.temp_ht_in` and `self.flow_ht` (`:2243-2244`) and hardcodes `cp=4180`, `ρ=1000` (`:2245-2246`). A grep of the snapshot's `.py` files finds no assignment of `temp_ht_in` or `flow_ht` attributes; the `Utility` setter assigns only `u_ht` and `_Utility` (`:317-320`). Comparators: `BatchCryst` has `if self.adiabatic: ht_term = 0` (`:1580-1581`) and gates the jacket on `temp_ht is not None` using `self.Utility.get_inputs` (`:1594-1606`).

**State layout and mode flags** (`nomenclature`, `Crystallizers.py:322-404`; `solve_unit` init `:840-896`):

| Item | Convention (`file:line`) |
| --- | --- |
| State order | `distrib` or `mu_n` → `mass_conc` (n species) → `vol` (not MSMPR) → `temp` → `temp_ht` (`:353-397`) |
| Distribution units | MSMPR `#/m³/um` per slurry volume (`:370`); Batch/Semibatch `#/um` total (`:374`) |
| `adiabatic=True` | adds `temp` only (`:386-390`) |
| `adiabatic=False`, no temp control | adds `temp`, `temp_ht` (`:391-397`) |
| Defaults | `adiabatic=False` in Batch/MSMPR/Semibatch signatures (`:1301`, `:1749`, `:2123`); docstrings say True (`:76`, `:1734`, `:2110`) |
| Missing states | `complete_dict_states` fills `temp`/`temp_ht`/`vol` with `getattr(self.Slurry, key, None)` (`Commons.py:188-211`, called `Crystallizers.py:539-541`); `Slurry` defines no `temp_ht`, so `None` |
| MSMPR `vol` | not a state; comes from `Slurry.vol` (m³ slurry) via the line above |
| Scalars | dim-1 states unpack to scalars (`Commons.py:123`) |
| Tank geometry | $D=(4V_{tank}/\pi)^{1/3}$, then `vol_tank /= 0.75` (`Crystallizers.py:879-881`); jacket $V_j=0.14\,V_{tank}$ (`:1925`, `:2247`) |
| Temperature unit | K throughout; comment at `:2243` says `degC` for `temp_ht_in` |
| Internal caller | `Containers.py:833` builds `SemibatchCryst(..., adiabatic=True, ...)` |

**Where the issue says code and physics diverge.** (1) adiabatic MSMPR: `temp_ht = None` reaches `(temp − temp_ht)` at `:1909`, and a 2-tuple is returned for a 1-temperature state vector. (2) default Semibatch: `:2243` reads an unset attribute. (3) liquid feed: $Q(\hat h_{in}[\text{J/kg}]-H_{sp}[\text{J/m}^3])$ at `:1903` and $Q\hat h_{in}$ at `:2224` are not in W; slurry feed is consistent. (4) `phis[1]` becomes $\phi_s/\phi_l$ before `:2212`, so $H_{sp}$ uses $(\phi_s/\phi_l)\rho_s\hat h_s$.

## Compact trace

Illustrative made-up numbers (constant $c_p$ so $\hat h=c_p(T-298.15)$), not from any fixture:

```text
ρ_l = 1100, ρ_s = 1400, ρ_in = 1050 kg/m³;  cp_l = 2500, cp_s = 1200 J/kg/K
T = 290 K (tank), T_in = 320 K (feed), Q = 2e-5 m³/s, φ_l = 0.85, φ_s = 0.15
ĥ_l(T) = −20 375 J/kg,  ĥ_s(T) = −9 780 J/kg,  ĥ_in = 54 625 J/kg,  H_in = ρ_in·ĥ_in = 5.7356e7 J/m³
H_sp = 0.85·1100·(−20 375) + 0.15·1400·(−9 780) = −2.11044e7 J/m³

Defect 3, MSMPR flow_term (:1903):
  as coded, liquid inlet   Q·(ĥ_in − H_sp) = 2e-5·(54 625 + 2.11044e7)   = 423.2   (mixed units)
  all-volumetric           Q·(H_in − H_sp) = 2e-5·(5.7356e7 + 2.11044e7) = 1569.2 W
  feed share: 1.09 vs 1147.1  -> ratio = ρ_in = 1050
Defect 3, Semibatch flow_term (:2224): Q·ĥ_in = 1.09 vs Q·H_in = 1147.1 W;  accum_term (:2223) = −387.1 W

Defect 4, Semibatch phis after getCp (:2210, :339): [0.85, 0.15/0.85 = 0.17647]
  solid term 0.15·1400·(−9 780) = −2.0538e6  ->  −2.4162e6 J/m³  (×1/φ_l = 1.176)
  H_sp −2.11044e7 -> −2.14669e7 J/m³ (+1.7 %);  accum_term −387.1 -> −393.7 W
  C' (times_vliq) = 2.6340e6 vs C = 2.5895e6 J/m³/K;  at φ_l = 0.9 the inflation is 1/0.9 = 1.111
```

Signs: the tank is below $T_{\text{ref}}$, so $H_{sp}<0$; the as-coded MSMPR flow term is dominated by $-Q H_{sp}$, consistent with the issue's statement `flow_term ≈ −input_flow·h_sp`.

## Risks and reviewer checklist

Per this run's rules no fix, test or check is proposed; this section lists adjacent observations and open questions.

- **Crash order for defect 1 depends on setup.** `self.u_ht` exists only after a `Utility` is assigned (`Crystallizers.py:319`). Python evaluates `self.u_ht` before `(temp − temp_ht)` at `:1909`, so an adiabatic MSMPR with no Utility would raise `AttributeError` (no `u_ht`) rather than the `TypeError` quoted in the issue. The exact exception text was not verified (no execution).
- **`heat_prof` path.** `SemibatchCryst.energy_balances` has no `heat_prof` parameter (`:2193-2194`), but it inherits `MSMPR.get_heat_duty` (`:2068-2087`), which reaches `unit_model(..., enrgy_bce=True)` → `heat_prof=True` (`:606-608`). Static reading suggests an unexpected-keyword error; not part of the issue text.
- **`times_vliq` semantics.** In Semibatch the temperature denominator is $C'V$ (`:2237-2238`). With $V$ taken as liquid volume, $V_lC'=V_l\phi_l\rho_l c_{p,l}+V_s\rho_s c_{p,s}$; the liquid term carries an extra $\phi_l$. Undocumented intent; also used in `BatchCryst` (`:1565-1566`, `:1573`, `:1592`).
- **Basis of the `vol` state.** Comments say liquid volume (`:1524`, `:2153-2154`), but `solve_unit` initializes it with `Slurry.getTotalVol()` $=V_{liq}/\varepsilon$ (`:846-848`, `MixedPhases.py:289-295`). This affects what $\phi$ in `:2205` means.
- **Reference-state dependence.** $Q(H_{in}-H_{sp})$ drops $\hat h\,d(\phi\rho)/dt$ terms; with $\rho_{in}\neq\rho_{sl}$ the result depends on $T_{\text{ref}}=298.15$ K, so trace magnitudes are reference-dependent.
- **Hardcoded constants.** `dh_cryst = −1.46e4` J/kg (TODO note at `:1895`); Semibatch jacket `4180`/`1000` match `CoolingWater` defaults (`Utilities.py:16-17`) but ignore user changes.
- **Line-number drift.** Issue cites `:1876-1900`, `:2201-2222`, `:2176-2182`, and `nomenclature (1386-1390)`; snapshot equivalents are `:1906-1930`, `:2231-2255`, `:2205-2212`, and `:386-390`. `MixedPhases.py:338-343` and `Containers.py:833` match exactly.

**Evidence** (snapshot `4e1ea8be5e`, static only): `PharmaPy/Crystallizers.py` (55-626, 777-900, 1261-1316, 1521-1610, 1711-2255), `PharmaPy/MixedPhases.py:52-345`, `PharmaPy/Phases.py` (340-381, 1063-1076, 1190-1217), `PharmaPy/ThermoModule.py:143-320`, `PharmaPy/Commons.py:118-219`, `PharmaPy/Utilities.py:1-71`, `PharmaPy/Streams.py:105-140`, `PharmaPy/Containers.py:825-845`, `PharmaPy/Connections.py:127-167`; `grep -rn "temp_ht_in|flow_ht"` over the snapshot; one plain-Python arithmetic check for the trace.
