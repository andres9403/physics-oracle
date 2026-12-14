# #59: the three candidates side by side

> Reading aid for labeling. Written by Claude from the issue, the pre-fix code and
> the candidates only; no review verdicts or run results. Not run: static reading.

**Headline:** When a distillation column is set up with a non-ideal activity model (UNIQUAC or UNIFAC), the code still uses ideal-solution (Raoult's law) equilibrium ratios in three places: the feed volatility ranking, the dynamic stage bubble-point equations and the reported vapor compositions.

**The error:**

$$
K_i^{\text{code}}=\underbrace{1}_{\text{should be }\gamma_i(x,T)}\cdot\frac{p_i^{\text{sat}}(T)}{P},\qquad K_i^{\text{expected}}=\frac{\gamma_i(x,T)\,p_i^{\text{sat}}(T)}{P}
$$

```python
k = col.Inlet.getKeqVLE(temp=T, pres=P, x_liq=x)   # gamma_model omitted -> default 'ideal'
def getKeqVLE(self, temp=None, pres=None, x_liq=None, y_vap=None,
              gamma_model='ideal'):                  # ThermoModule.py:832-836
    if gamma_model == 'ideal':
        gamma = np.ones_like(x_liq)                  # ThermoModule.py:904-905
    k_vals = p_vap * gamma / pres                    # ThermoModule.py:911
self.gamma_model = gamma_model                       # Distillation.py:89 (stored, then not passed below)
k_feed = self.Inlet.getKeqVLE(temp=temp_bubble_feed, pres=self.pres)        # Distillation.py:240  # <-- issue: no gamma_model
k_vals = self._Inlet.getKeqVLE(pres=self.pres, temp=temp, x_liq=x)          # Distillation.py:1234 # <-- issue: no gamma_model
k_vals = self.Liquid_1.getKeqVLE(pres=self.pres, temp=row, x_liq=x_liquid)  # Distillation.py:1418 # <-- issue: no gamma_model
```

**Notation:** $K_i$ vapor–liquid equilibrium ratio $y_i/x_i$ [-]; $\gamma_i$ liquid activity coefficient [-]; $p_i^{\text{sat}}$ Antoine vapor pressure [Pa], $\log_{10}p^{\text{sat}}=a-b/(T+c)$; $P$ column pressure [Pa]; $x_i$, $y_i$ liquid and vapor mole fractions [-]; $T$ stage temperature [K]; $T_b$ bubble temperature [K]; $z_i$ feed mole fraction [-].

## TL;DR
- **Context:** `getKeqVLE` returns $K_i=\gamma_i p_i^{\text{sat}}/P$. Distillation uses it to rank the feed by volatility, for the dynamic stage residual $\sum_i x_i(K_i-1)$, and for the reported $y=Kx$.
- **c1:** At $T=T_b^{\gamma}(x)$, the dynamic residual must satisfy $\sum_i x_i(K_i-1)=0$. The expected value is 0 at a $T$ found by brentq with PharmaPy's UNIQUAC $\gamma$. It never runs the DAE.
- **c2:** The same $(T,x)$ is pushed through `retrieve_results`, and $\sum_i y_i=1$ is checked. The expected value is 1, using the same $\gamma$-bubble $T$ as c1. Its negativity term can never be active.
- **c3:** The feed ranking must follow the UNIQUAC $K$ at the feed bubble point. The reference $K$ uses $\gamma$ from PharmaPy plus Antoine values from the JSON. Only pairs with $K$ ratios above 5% are scored.
- **Key differences:** c1 and c2 compute the same number, $\sum_i K_ix_i-1$, at different sites (`:1234` and `:1418`). c3 covers the third site (`:240`) and checks an ordering, not a value.
- **Key differences:** All three take $\gamma$ from PharmaPy's own `UNIQUAC`, the function a fix would call. $p^{\text{sat}}$ is recomputed outside PharmaPy.
- **Main open question:** Does a reference that reuses PharmaPy's $\gamma$, with only the bubble root and $p^{\text{sat}}$ computed outside PharmaPy, count as independent for a bug about whether $\gamma$ is passed at all?

## The defect in detail
The column stores the user's activity model (`Distillation.py:88-89`). Three `getKeqVLE` calls omit it, so `getKeqVLE` falls back to $\gamma\equiv1$ (`ThermoModule.py:836`, `:904-905`). The column therefore mixes ideal $K$ (feed ranking, dynamic residual, reported $y$) with non-ideal $K$ (for example `get_alpha`, `Distillation.py:201-203`). Per the issue and modified Raoult's law, each call should use $K_i=\gamma_i(x,T)\,p_i^{\text{sat}}(T)/P$ evaluated at the relevant liquid composition. The feed bubble point at `:237` and the initial bubble point at `:1330` also use the ideal default (`Phases.py:597`). The error disappears when `gamma_model='ideal'`, the default in all constructors (`:33`, `:619`, `:943`), and wherever $\gamma_i\approx1$.

## Side by side
| | c1 | c2 | c3 |
|---|---|---|---|
| Kind | balance closure | bounds | metamorphic (ordering) |
| Law it checks (one line) | $\sum_i x_i(K_i-1)=0$ at $T_b^{\gamma}$ | $\sum_i y_i=1$, $y_i\ge0$ at $T_b^{\gamma}$ | rank follows $K_i^{\gamma}$ for pairs with ratio $>1.05$ |
| PharmaPy code it calls (`file:line`) | `material_balances` `Distillation.py:1199-1261` (column 0, `:1236`) | `retrieve_results` `Distillation.py:1384-1429` | `global_material_bce` `Distillation.py:209-284` |
| Setup shortcuts (stubs, attributes set by hand, private methods) | flows, reflux, `num_feed`, `holdup`, `ri/qi/qip/amk` set by hand | same, plus `Liquid_1`, `num_plates`; fake 2-row state history | `ri/qi/qip/amk` set by hand |
| Case (species, state, sizes) | 5 species A,B,C,D,solvent; 5 stages; $P=101325$ Pa | same 5×5 $x$; 2 identical time rows | feed $z=(0.1,0.3,0.2,0.2,0.2)$ |
| Where the expected value comes from | 0; $T$ from brentq on $\sum\gamma xp^{\text{sat}}/P=1$ | 1; same $T$ as c1 | $K$ from PharmaPy $\gamma$ × JSON Antoine at UNIQUAC $T_b$ |
| Numerical conventions the expected value shares with the code | base-10 Antoine in Pa (data convention); PharmaPy `UNIQUAC` | same as c1 | same; ties excluded by the 5% threshold |
| Units and basis | mole fractions, Pa, K | mole fractions, Pa, K | mole fractions, Pa, K |
| Tolerance, and the numerical error expected on this path | $10^{-6}$; error about $10^{-13}$ (see c1) | $10^{-6}$; same as c1 | 0.01 on a count fraction; any miss $\ge1/7$ |
| Does the case reach the term the issue describes? | yes, `:1234` | yes, `:1418` | yes, `:240` |

## c1

$$
r_j=\sum_i x_{ij}\left(\frac{\gamma_i(x_j,T_j)\,p_i^{\text{sat}}(T_j)}{P}-1\right)=0\quad\text{at }T_j=T_b^{\gamma}(x_j,P)
$$

**The idea.** Put every stage exactly at its non-ideal bubble temperature. The temperature (algebraic) residual of the dynamic model should then be zero.
1. Principle: at the bubble point, the vapor in equilibrium with the liquid sums to one (modified Raoult's law).
2. Derivation: $y_i=K_ix_i$, so the bubble point means $\sum_iK_ix_i=1$. Because $\sum_ix_i=1$, $\sum_ix_i(K_i-1)=\sum_iK_ix_i-1=0$. That is the column-0 residual at `Distillation.py:1236`.
3. Case design: all five rows of $x$ sum to 1 (for example $0.05+0.35+0.2+0.2+0.2=1$). A is given a strong UNIQUAC interaction, so $\gamma_A\gg1$ and ideal and non-ideal $K$ separate. Setting $r=q=q'=1$ removes the combinatorial term: $\phi_i=\theta_i=1$ and $l_i=5(r_i-q_i)-(r_i-1)=0$ (`ThermoModule.py:1043-1050`).
4. Defect: `:1234` uses $\gamma=1$, so the residual becomes $\sum_i x_ip_i^{\text{sat}}/P-1$, which is not zero at $T_b^{\gamma}$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The dynamic model's algebraic equation is $\sum x(K-1)=0$, with the `algvar` flag set at `Distillation.py:1363-1366`. If $K$ includes $\gamma$, the law is that equation evaluated at its own root. The candidate imposes $T$ instead of solving the DAE. The material-balance columns `:1239-1258` are computed but not checked.
- **Is the expected value independent of the implementation?** The target 0 and the brentq root are computed outside PharmaPy. $p^{\text{sat}}$ is recomputed from the JSON with the same formula as `ThermoModule.py:820-822`. $\gamma$ comes from `stream.getActivityCoeff('UNIQUAC', …)` → `self.UNIQUAC` (`Phases.py:725-726`), the same routine `getKeqVLE` would call (`ThermoModule.py:908-909`). Hand check of that routine at an assumed $T=340$ K: $\tau=e^{-3000/(8.314\cdot340)}=e^{-1.061}=0.346$. For a feed like c3's ($x_A=0.1$): $\ln\gamma_A=1-\ln(0.1+0.9\cdot0.346)-(0.1/0.4114+0.9\cdot0.346/0.9346)=1+0.888-0.576=1.312$, so $\gamma_A\approx3.7$; $\gamma_{\text{other}}\approx e^{0.021}\approx1.02$.
- **Conventions physics does not fix:** none identified. It uses the base-10, Pa Antoine form of the database. That is a data convention: at 340 K, $\log_{10}p_A=9.23027-1256.68/299.47=5.034$, so $p_A\approx1.08\times10^5$ Pa, which is plausible.
- **Units, basis, tolerance.** Everything is molar, Pa and K. The brentq stopping width is about $10^{-12}+10^{-14}\cdot340\approx4\times10^{-12}$ K. $d(\sum\gamma xp/P)/dT\approx b\ln10/(T+c)^2=1256.68\cdot2.3026/299.5^2\approx0.032\ \mathrm{K^{-1}}$, so the expected residual is about $10^{-13}$, far below $10^{-6}$.
- **Could it fail?** Before the fix, `:1234` gives ideal $K$ (`ThermoModule.py:904-905`). With $\gamma_A>1$ and $\gamma_{\text{other}}\gtrsim1$, the ideal $\sum xp/P$ falls below 1 at $T_b^{\gamma}$. The candidate's comment says by about 0.1; I did not compute this per row.
- **Open:** whether UNIQUAC with 2-D $x$ (5×5) and 1-D $T$ (5) works as a fix would call it. Statically it loops `tau` per temperature and pairs rows (`ThermoModule.py:1040-1061`), so rows should match the 1-D calls used for the reference. `get_inputs` on a plain stream falls through to stream attributes (`Connections.py:239-245`, `:147-166`); I assume it does not raise.

## c2

$$
\left|\sum_i y_{ij}-1\right|=0,\qquad y_{ij}=K_i x_{ij},\ T_j=T_b^{\gamma}(x_j,P)
$$

**The idea.** If a stage sits at its bubble point, the vapor composition the column reports for it should be a proper composition that sums to one.
1. Principle: at the bubble point, the equilibrium vapor mole fractions sum to one.
2. Derivation: $y_i=\gamma_ix_ip_i^{\text{sat}}/P$, and the bubble condition gives $\sum_iy_i=1$. $y_i\ge0$ because $p^{\text{sat}}>0$ and $\gamma=e^{\ln\gamma}>0$.
3. Case design: same $x$ and $T$ as c1. Two identical time rows make a synthetic history that `unpack_discretized` reshapes to (times × stages) (`Commons.py:78-109`). A separate `Liquid_1` stream carries the UNIQUAC parameters because `:1418` uses that object.
4. Defect: `:1418` uses $\gamma=1$, so the stored $y$ is $x\,p^{\text{sat}}/P$, which does not sum to one at $T_b^{\gamma}$.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** `y_vals = k_vals * x_liquid` is unnormalized (`Distillation.py:1420`). $\sum y=1$ holds only where the bubble residual holds. The candidate supplies such $T$.
- **Is the expected value independent of the implementation?** The target 1 is closed-form. $T$ comes from the same mix as c1 (PharmaPy $\gamma$, plus brentq and Antoine computed outside PharmaPy).
- **Same number as c1:** with $\sum_ix_i=1$, $\sum_iy_i-1=\sum_iK_ix_i-1=\sum_ix_i(K_i-1)$. The quantity is identical. The differences are the call site (`:1418` vs `:1234`), the object (`Liquid_1` vs `_Inlet`), and the state reshaping path.
- **Conventions physics does not fix:** none beyond c1's. The stage/time layout follows the code's stage-major flattening (`Commons.py:71-109`), which the candidate builds with `np.column_stack((temps, x)).ravel()`.
- **Units, basis, tolerance.** Same as c1.
- **Bounds term:** `neg = max(0, -min(y))` cannot be positive on this path, since every $K>0$ (`ThermoModule.py:911`). In practice only the sum is tested.
- **Could it fail?** Before the fix, `y_vap` comes from ideal $K$ at `:1418-1420`. The sum deviates as in c1. `y_vap` is placed on `self.result` at `:1426-1429`, before the output/stream post-processing that the candidate's `except` tolerates.
- **Open:** The `except Exception` also hides any failure after `:1429`, for example in `retrieve_pde_result` (`Commons.py:141-185`) or in building `LiquidStream` (`:1443-1449`). Whether those raise on this hand-built object cannot be settled statically. If a fix moved the `self.result` assignment, the check might re-raise rather than report.

## c3

$$
\frac{K_i^{\gamma}}{K_k^{\gamma}}>1.05\ \Rightarrow\ \operatorname{rank}(i)<\operatorname{rank}(k),\qquad K_i^{\gamma}=\frac{\gamma_i(z,T_b)\,p_i^{\text{sat}}(T_b)}{P}
$$

**The idea.** A shortcut design should decide which species are lighter or heavier than the keys from the K-values of the chosen thermodynamic model. The feed is built so that the non-ideal and ideal rankings disagree.
1. Principle: in multicomponent shortcut design, volatility order is the order of $K_i$ at the feed bubble point.
2. Derivation: compute $T_b$ from $\sum\gamma_iz_ip_i^{\text{sat}}/P=1$, then $K_i^{\gamma}$. Every pair with a clear gap (ratio $>1.05$) must appear in that order in `sorted_by_volatility` (`Distillation.py:241-243`).
3. Case design: A, C and solvent share Antoine constants (JSON lines 11, 43, 74), and D is slightly more volatile. At 340 K, $\log_{10}(p_D/p_A)=0.55473-1610/340+1256.68/299.47=0.0158$, so $p_D/p_A\approx1.037$. Ideally D ranks above A. With $\gamma_A\approx3.7$ (hand check under c1), A ranks first. The 5% threshold excludes the exact tie between C and solvent and the ≈4% gap between D and C/solvent.
4. Defect: `:240` uses ideal $K$, so D (and possibly C or solvent, by tie-break) ranks above A.

**Evidence for the rubric:**
- **Does the law hold for the model the code simulates?** The code orders by `argsort(k_feed)[::-1]` (`:241`). That K is ideal at `:240`, and the bubble temperature is ideal at `:237-238`. The candidate's reference uses the UNIQUAC $T_b$. A fix that passes $\gamma$ only at `:240` would compare at the ideal $T_b$. The candidate relies on the 5% margin to absorb that difference. $p_D/p_A$ stays about 1.03 from 300 to 400 K (hand: 1.075 at 300 K, 1.061 at 400 K for the log terms → ratios ≈1.07 and ≈1.06; both well below the factor ≈3.6 from $\gamma_A$).
- **Is the expected value independent of the implementation?** $T_b$ (brentq) and $p^{\text{sat}}$ are computed outside PharmaPy. $\gamma$ comes from PharmaPy `UNIQUAC` via `getActivityCoeff` (`Phases.py:725-726`).
- **Conventions physics does not fix:** tie-breaking in `argsort` among equal $K$ (A/C/solvent ideally; C/solvent under the fix) is excluded by the threshold. The 1.05 threshold is the candidate's own choice.
- **Units, basis, tolerance.** Molar, Pa, K. The residual is the fraction of mis-ranked pairs. Scored pairs: A over B, C, D, solvent (4); C, D, solvent over B (3); D over C/solvent excluded (ratio ≈1.04). That gives 7 pairs, not the 10 in the comment. Any miss gives $\ge1/7\approx0.14\gg0.01$.
- **Could it fail?** Before the fix, ideal $K$ puts D above A (ratio ≈1.04 > 1), so the A–D pair is mis-ranked. That gives $n_{\text{bad}}\ge1$ and a residual of at least 1/7.
- **Coverage:** only `:240`. The method is shared with the dynamic column through `calculate_shortcut_design` (`:495`, `:527`). It does not touch `:1234` or `:1418`. The ranking does not depend on the missing `x_liq` at `:240`, because `Inlet.mole_frac` equals the $z$ passed in.
- **Open:** whether the ideal `getBubblePoint` Newton solve (`Phases.py:616-618`) converges for this feed (seed $\sum z_iT_i^{\text{sat}}$). Whether $\gamma_A\approx3.7$ holds at the real $T_b$ and not at the assumed 340 K: it falls as $T$ rises but stays well above 1.05 relative to the others for any plausible $T_b$.

## Overlap
- c1 and c2 evaluate the same quantity, $\sum_iK_ix_i-1$, at identical $(T,x)$. c1 covers the dynamic residual (`:1234`, `_Inlet`). c2 covers the reported vapor (`:1418`, `Liquid_1`) plus the state unpacking. A fix to only one site would be caught by only one of them.
- c3 alone covers the feed ranking (`:240`) and the steady `DistillationColumn`. It checks an order, not a magnitude.
- None of the three covers the ideal bubble points at `:199`, `:237` or `:1330`, or the dew-point path at `Phases.py:1276-1288`.
- All three share the same hand-set UNIQUAC parameters and PharmaPy's `UNIQUAC` for $\gamma$. An error inside `UNIQUAC` would affect reference and code alike.

## Questions for the expert
1. c1, c2, c3: the bug concerns whether $\gamma$ is passed, not how it is computed. Is taking $\gamma$ from PharmaPy's `UNIQUAC` acceptable as an independent expected value?
2. c1: it imposes $T=T_b^{\gamma}$ and reads only the algebraic column. Does checking the residual's definition at its own root exercise "the dynamic material balances" as the statement claims?
3. c2: given its identity with c1, does the change of call site (`:1418`) count as distinct coverage? Does the broad `except` (which tolerates errors after `:1429`) or the inert negativity term affect how you read it?
4. c3: is "rank follows non-ideal $K$ at the feed bubble point" a physical law here or a design choice? Are the threshold of 1.05 and the ideal-vs-UNIQUAC $T_b$ mismatch numerical conventions that a reasonable fix could break?
5. c3: the comment's "≥ 1/10" is ≥ 1/7 by hand count. Does that misstatement matter for the label?
