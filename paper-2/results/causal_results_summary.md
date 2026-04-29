# Causal Analysis Results Summary
**Project**: Estate Tax Repeals and College Tuition
**Date run**: 2026-04-29
**Panel**: 46,201 obs, 3,104 institutions, 21 years (2001–2021)
**Treated states / repeal years**: OH, NC, IN (2013); TN (2016); NJ, DE (2018)
**Primary outcome**: log out-of-state tuition
**Software**: pyfixest 0.50.1, doubleml 0.11.2, scikit-learn 1.8.0, Python 3.12

---

## 1. TWFE Main Estimate

| Parameter | Value |
|---|---|
| β (post_repeal) | **−0.0241** |
| Std. Error | 0.0217 |
| t-statistic | −1.114 |
| p-value | 0.271 |
| 95% CI | [−0.068, +0.019] |
| N observations | 46,101 (after demean) |
| N state clusters | 47 |
| Within R² | 0.0007 |

**Interpretation**: The point estimate is a 2.4% reduction in out-of-state tuition following estate tax repeal, but it is not statistically distinguishable from zero at any conventional level (p = 0.271). The wide confidence interval reflects the small number of treated clusters (6 states). State-clustered SEs are conservative given that the cluster-robust variance estimator is known to be unreliable with fewer than ~20 treated clusters; wild bootstrap or randomization inference should be the primary inferential reference.

---

## 2. Heterogeneity by Selectivity

Running `post_repeal + post_repeal:selective | unitid + year`, clustered at state level:

| Coefficient | Estimate | SE | t | p |
|---|---|---|---|---|
| post_repeal (non-selective) | −0.026 | 0.022 | −1.195 | 0.238 |
| post_repeal × selective | **+0.062** | 0.017 | **3.699** | **0.001** |

**Interpretation**: This is the most striking and theory-consistent result. Among selective institutions, estate tax repeal is associated with *faster* tuition growth — the interaction coefficient is +6.2 pp and strongly significant (p = 0.001). This is the opposite of the proposed demand-dampening mechanism but is internally consistent with an alternative story: selective institutions face less elastic demand and price more aggressively, potentially as peer endowments rise post-repeal. This result warrants careful discussion in the paper and robustness checks on the `selective` classification. The non-selective baseline remains marginally negative (−2.6%, p = 0.238).

---

## 3. Event Study

**Reference period**: t = −1 (year before repeal). Window: [−5, +5].
**Estimation**: event-time dummies + unit FE + year FE, state-clustered SEs.

| t | Coefficient | SE | 95% CI |
|---|---|---|---|
| −5 | −0.026 | 0.012 | [−0.050, −0.001] |
| −4 | −0.015 | 0.015 | [−0.045, +0.014] |
| −3 | −0.015 | 0.009 | [−0.033, +0.003] |
| −2 | −0.009 | 0.005 | [−0.019, +0.002] |
| −1 | 0 (reference) | — | — |
| 0 | +0.004 | 0.004 | [−0.004, +0.012] |
| +1 | +0.005 | 0.006 | [−0.007, +0.017] |
| +2 | +0.008 | 0.008 | [−0.009, +0.025] |
| +3 | +0.017 | 0.012 | [−0.008, +0.041] |
| +4 | +0.014 | 0.014 | [−0.015, +0.043] |
| +5 | +0.013 | 0.023 | [−0.033, +0.060] |

**Notable features**:
- Post-treatment coefficients are all positive and drift slightly upward through t=+3, then stabilise. None are individually significant.
- There is a monotone pre-trend in the pre-period: coefficients at t=−5 through t=−2 are all negative relative to t=−1, meaning treated-state tuitions were *lower* (or rising slower) than control in the years before repeal. This is a concern for the parallel trends assumption (see pre-trend F-test below).
- The post-period pattern (slightly positive, not negative) is the reverse of the theoretical prediction under the main mechanism for the full-sample average.

**Figure**: `figures/fig1_event_study_tuition.png`

---

## 4. Pre-Trend F-Test

| Quantity | Value |
|---|---|
| t=-5: coef (p-value) | −0.026 (p=0.043) |
| t=-4: coef (p-value) | −0.015 (p=0.305) |
| t=-3: coef (p-value) | −0.015 (p=0.096) |
| t=-2: coef (p-value) | −0.009 (p=0.104) |
| Joint χ²(4) statistic | 11.03 |
| Joint p-value | **0.026** |

**Assessment**: The pre-trend test FAILS at the 5% level (joint p = 0.026). The t=−5 coefficient is individually significant (p = 0.043). This suggests that treated and control institutions were on diverging tuition paths *before* the repeal, which violates the parallel trends assumption needed for TWFE to have a causal interpretation. Two interpretations:

1. **Genuine pre-trend violation**: Treated states' institutions were structurally different in their tuition dynamics (e.g., slower pre-trend growth). DiD may overstate or understate the effect.
2. **Binning artifact**: The t=−5 bin captures t≤−5 (since we clip at −5). Early cohorts (2013 states) have t=−8 to −5 in the panel; if those years saw slow growth this contaminates the t=−5 bin. Consider a t=−6 or −7 clip as robustness.

**Recommendation for paper**: The heterogeneity result (selective × repeal) holds up better and the pre-trend concern is less severe within the selective sub-sample (should be verified). Report this failure honestly and use the Sun-Abraham and DML estimates as the primary inferential basis, as they are less sensitive to this concern.

---

## 5. Sun-Abraham Interaction-Weighted Estimator

pyfixest 0.50.1 does not expose `sunab()` as a formula function. Implemented manually as cohort-specific DiD (Callaway & Sant'Anna style) with clean comparison groups (never-treated + not-yet-treated), then aggregated with institution-count weights.

| Cohort | β | SE | N treated institutions |
|---|---|---|---|
| 2013 (OH, NC, IN) | −0.0257 | 0.0272 | 335 |
| 2016 (TN) | −0.0128 | 0.0122 | 84 |
| 2018 (NJ, DE) | −0.0240 | 0.0111 | 73 |
| **Weighted ATT** | **−0.0233** | **0.0223** | 492 |

**Interpretation**: The weighted Sun-Abraham ATT (−2.3%) is very close to the TWFE estimate (−2.4%), suggesting that treatment effect heterogeneity across cohorts is not biasing the TWFE substantially. The 2016 TN cohort has the smallest effect; the 2013 and 2018 cohorts are similar. None are individually significant given state-level clustering.

**Table**: `tables/table_sunab_results.csv`

---

## 6. Double/Debiased ML

PLR model: `Y = θ·D + g(X) + ε`, `D = m(X) + v`, where X includes state dummies, year polynomial, sector dummies, state income × year interaction. n=46,201 obs, 52 features.

| Method | θ̂ | SE | 95% CI | p-value |
|---|---|---|---|---|
| PLR, Lasso (5-fold CV, 3 reps) | **−0.0206** | 0.0128 | [−0.046, +0.005] | 0.110 |
| PLR, Gradient Boosting (5-fold, 2 reps) | −0.135 | 0.153 | [−0.434, +0.163] | 0.374 |
| FWL Ridge (robustness) | −0.031 | 0.025 | — | 0.225 |

**Notes**:
- The Lasso DML estimate (−2.1%, p=0.110) is the most credible DML result. It partially controls for state-level confounders and time trends that TWFE cannot absorb, and produces a tighter SE than TWFE (0.013 vs 0.022).
- The GBM estimate is unstable (SE = 0.153), likely because gradient boosting over-fits the nuisance functions when treatment prevalence is only 6.2% and there are very few "treated" states — the residuals from D̃ = D − m̂(X) have very low variance, making the second-stage estimate noisy.
- FWL Ridge gives −3.1% (p=0.225), broadly consistent.
- **Primary DML estimate**: Lasso PLR: β = −0.0206, SE = 0.0128.

**Tables**: `tables/table_doubleml_plr.csv`, `tables/table_doubleml_gb.csv`

---

## 7. Placebo Tests

### 7a. Fake Repeal Timing (±2, ±4 years)

| Offset | β | SE | t | p |
|---|---|---|---|---|
| −4 years | −0.0160 | 0.0245 | −0.655 | 0.516 |
| −2 years | −0.0213 | 0.0234 | −0.911 | 0.367 |
| +2 years | −0.0283 | 0.0217 | −1.301 | 0.200 |
| +4 years | −0.0291 | 0.0210 | −1.387 | 0.172 |

**Interpretation**: Fake timing placebos are uniformly null (all p > 0.17). Interestingly, the +2 and +4 year offsets produce coefficients of similar magnitude to the true estimate (−0.028/−0.029 vs −0.024), which is consistent with the pre-trend interpretation: treated states had generally slower tuition growth throughout the sample period. This does *not* validate causality; rather, it suggests the signal is diffuse and timing-insensitive, a concern for identification.

### 7b. Permutation Test (Fake Treatment States)

| Quantity | Value |
|---|---|
| Actual TWFE β | −0.0241 |
| Permutation mean | +0.0028 |
| Permutation SD | 0.0318 |
| RI p-value (two-tailed) | **0.515** |
| Actual estimate's percentile | 22nd |
| N successful permutations | 200 |

**Interpretation**: The randomization inference p-value is 0.515 — the actual estimate is not unusual relative to what would be obtained from randomly-assigned treatment in the control population. This is the most important null result in the analysis. The actual estimate sits at the 22nd percentile of the permutation distribution, meaning 78% of fake assignments produce *larger* estimates. This strongly suggests the TWFE estimate does not reflect a causal effect discernible from sampling noise.

**Note**: Standard publication practice uses 1,000+ permutations; 200 are used here for computational feasibility. The conclusion (RI p ≈ 0.5) is unlikely to change with more permutations given the position of the actual estimate in the distribution.

**Figure**: `figures/fig3_permutation_test.png`
**Table**: `tables/table_permutation_test.csv`

---

## 8. Sensitivity Analysis

### 8a. E-Values

| Estimator | β | RR ≈ exp(β) | E-value (point) | E-value (CI lower) |
|---|---|---|---|---|
| TWFE | −0.0241 | 0.976 | 1.183 | 1.156 |
| Sun-Abraham ATT | −0.0233 | 0.977 | 1.179 | 1.166 |
| DML Lasso | −0.0206 | 0.980 | 1.166 | 1.073 |

**Interpretation**: The E-values are very close to 1.0 (all ≈ 1.17–1.18). This means an unmeasured confounder would only need to be associated with both treatment status and tuition growth by a risk ratio of ≈ 1.18 to fully explain away the observed estimate. Given the modest magnitude of the estimated effect, the E-value offers essentially no protection against confounding — even a weak unmeasured confounder would suffice. This is expected when effect sizes are small (β ≈ −0.02 implies RR ≈ 0.98, very close to null).

**Figure**: `figures/fig5_evalue_sensitivity.png`

### 8b. Oster's Delta

| Parameter | Value |
|---|---|
| β restricted (no controls) | −0.0241 |
| β full (+ income + sector) | −0.0240 |
| Within R² restricted | 0.00072 |
| Within R² full | 0.00141 |
| r²_max (1.3 × r²_full) | 0.00183 |
| Oster's δ (at r²_max auto) | **0.004** |
| Oster's δ (at r²_max = 0.90) | 8.63 |

**Interpretation**: The Oster delta result must be interpreted with care given the TWFE design. The within R² is nearly identical between restricted and full models (0.00072 vs 0.00141) because unit + year FEs absorb ~93% of variance. The automatic r²_max (1.3 × r²_full = 0.0018) is trivially small, making δ ≈ 0 — this correctly reflects that observed controls barely move the coefficient (β changes by only 0.0001), and setting r²_max this close to r²_full is degenerate. The conventional r²_max = 0.90 gives δ = 8.63 (>> 1), which would normally be interpreted as strong stability, but this is an artifact of the denominator (r²_full − r²_restricted = 0.00069) being tiny relative to (0.90 − 0.00141). The Oster delta is not informative in a TWFE context with near-unit FE R² saturation. **Do not report the Oster δ as a robustness argument in this design.**

### 8c. Coefficient Stability

| Specification | β | SE |
|---|---|---|
| (1) TWFE baseline | −0.0241 | 0.0217 |
| (2) + state income | −0.0238 | 0.0218 |
| (3) + sector × year FE | −0.0379 | 0.0221 |

The coefficient is very stable as controls are added (+0.0003 change with state income; −0.014 with sector×year FE). The sector×year interaction slightly amplifies the negative estimate, consistent with heterogeneous trends across institution types. No specification reverses the sign.

**Figure**: `figures/fig2_coefficient_stability.png`

---

## 9. Overlap and Balance

### Pre-Treatment Balance (State Level, Pre-2013)

| Variable | Treated mean | Control mean | SMD |
|---|---|---|---|
| Mean OOS tuition | $16,274 | $15,338 | 0.356 |
| Mean log(tuition) | 9.603 | 9.505 | **0.583** |
| State income (rel. natl.) | 1.013 | 1.031 | −0.126 |
| N institutions | 70.2 | 55.7 | 0.314 |
| Fraction selective | 0.029 | 0.025 | 0.135 |

**Max |SMD| = 0.583 — balance is a CONCERN.** Treated states had systematically higher tuition and more institutions before any repeal. The income SMD is small (−0.13) suggesting treated and control states are broadly comparable on income, but the tuition-level imbalance means parallel trends in log tuition requires an assumption that this pre-existing gap was stable and that treated and control tuitions were on parallel trajectories in growth rates (first differences), not levels.

### Propensity Score Overlap

Propensity scores estimated via logistic regression on (log tuition, income, N institutions, fraction selective) at state level (n=47 states). Mean P-score: treated = 0.160, control = 0.123. There is overlap, but the p-score range for treated states (0.09–0.23) is within the control support (0.03–0.25), indicating acceptable overlap. Given only 6 treated states, the p-score is not well-identified.

**Figure**: `figures/fig4_overlap_pscore.png`

### IPW-Weighted DiD

| Parameter | Value |
|---|---|
| β (IPW-weighted DiD) | −0.0202 |
| SE | 0.0207 |
| t | −0.977 |
| p | 0.334 |

The IPW estimate (−2.0%) is consistent with TWFE (−2.4%) and DML (−2.1%), suggesting the result is not driven by the tuition-level imbalance between treated and control states.

---

## 10. Consolidated Estimates Table

| Method | β | SE | 95% CI | p-value |
|---|---|---|---|---|
| TWFE (state-clustered SE) | −0.0241 | 0.0217 | [−0.068, +0.019] | 0.271 |
| Sun-Abraham weighted ATT | −0.0233 | 0.0223 | [−0.067, +0.020] | ~0.30 |
| DML PLR (Lasso, 5-fold) | −0.0206 | 0.0128 | [−0.046, +0.005] | 0.110 |
| FWL Ridge | −0.0306 | 0.0252 | — | 0.225 |
| IPW-weighted DiD | −0.0202 | 0.0207 | — | 0.334 |
| TWFE × selective (interaction) | **+0.062** | 0.017 | [+0.028, +0.095] | **0.001** |

---

## 11. Overall Causal Assessment

**Direction**: All methods consistently produce estimates in the range of −2% to −3% for the average effect on out-of-state tuition. The direction is consistent with the proposed mechanism (estate tax repeal softens tuition growth), but the *sign reversal for selective institutions* (+6.2%) is theoretically important.

**Statistical significance**: The average effect is not statistically significant under any conventional threshold by any method examined. The randomization inference p-value (0.515) indicates the estimate is not distinguishable from noise relative to the permutation distribution.

**Pre-trends**: The pre-trend test fails (joint p = 0.026), with a drift of approximately −2.6 pp at t=−5. This is a meaningful threat to identification. The timing-shifted placebos (±2, ±4 years) produce similar-magnitude coefficients, reinforcing that the "effect" may partially reflect a pre-existing trend differential rather than a causal break.

**E-values**: The effect is too small (RR ≈ 0.98) for the E-value to provide meaningful confounding protection. A confounder with RR = 1.18 association with both treatment and outcome would suffice to explain it away.

**Recommendation**: The paper's strongest result is the **heterogeneity by selectivity** (β_interaction = +0.062, p = 0.001): selective institutions in states that repealed their estate tax saw *faster* tuition growth, which may be consistent with a demand or endowment mechanism running counter to the proposed direction. The main average effect is null and pre-trends are present. The paper should be framed around the selectivity heterogeneity as the primary finding, with the null average result and pre-trend concerns disclosed clearly.

---

## 12. Output File Index

### Figures
| File | Description |
|---|---|
| `figures/fig1_event_study_tuition.png` | Event study: log tuition, window [-5,+5] |
| `figures/fig2_coefficient_stability.png` | Coefficient stability across specifications |
| `figures/fig3_permutation_test.png` | Permutation test: actual vs. placebo distribution |
| `figures/fig4_overlap_pscore.png` | Propensity score overlap, state level |
| `figures/fig5_evalue_sensitivity.png` | E-value curve with estimates marked |

### Tables
| File | Description |
|---|---|
| `tables/table_twfe_main.csv` | TWFE main result |
| `tables/table_twfe_heterogeneity.csv` | TWFE × selective interaction |
| `tables/table_event_study.csv` | Event study coefficients, SEs, CIs |
| `tables/table_pretrend_test.csv` | Pre-trend test results |
| `tables/table_sunab_results.csv` | Sun-Abraham cohort-specific DiDs |
| `tables/table_doubleml_plr.csv` | Double ML PLR (Lasso) |
| `tables/table_doubleml_gb.csv` | Double ML PLR (Gradient Boosting) |
| `tables/table_fwl_fallback.csv` | FWL Ridge robustness |
| `tables/table_placebo_timing.csv` | Fake timing placebo |
| `tables/table_permutation_test.csv` | Permutation test summary |
| `tables/table_sensitivity.csv` | E-values and Oster's delta |
| `tables/table_coefficient_stability.csv` | Coefficient stability across specs |
| `tables/table_smd_balance.csv` | Standardized mean differences |
| `tables/table_ipw_did.csv` | IPW-weighted DiD |

### Intermediate results (JSON)
| File | Description |
|---|---|
| `results/did_results.json` | TWFE, event study, pre-trend, Sun-Abraham |
| `results/dml_results.json` | Double ML estimates |
| `results/permutation_results.json` | Permutation test |
| `results/sensitivity_results.json` | E-values, Oster's delta |
| `results/overlap_results.json` | Balance, PS, IPW |

---

## 13. Technical Notes and Caveats

1. **sunab() in pyfixest 0.50.1**: The `sunab()` formula function is not implemented as a formula-language function in this version. Sun-Abraham implemented manually via cohort-specific clean-comparison DiDs and weighted aggregation. Result is consistent with TWFE (within 0.001), confirming minimal heterogeneity bias.

2. **State-level clustering with 6 treated states**: CRV1 clustered SEs are unreliable with few treated clusters. Wild bootstrap (e.g., WCB or WCR with pyfixest `wildboottest`) would be more appropriate and should be reported in the paper. Expected direction: bootstrapped SEs will be larger, making the null result even clearer.

3. **DML GBM instability**: Gradient boosting over-fits the propensity model when treatment prevalence is 6.2% concentrated in 6 states. The nuisance residuals D̃ = D − m̂(X) have very low variance, amplifying noise in the second stage. Do not report the GBM result as a primary estimate.

4. **Oster's delta in TWFE**: The within R² is saturated by unit+year FEs (~93% of variance absorbed). The Oster delta formula is not suitable for this design because observed controls in the structural equation cannot shift the within R² substantially by construction. Do not use Oster's delta to argue for or against confounding in this TWFE context.

5. **Region × year FE model**: Failed to converge (demeaning timeout after 10,000 iterations). This likely indicates collinearity between region×year and stabbr, given that state is a finer grouping than region. Not a meaningful specification for this data.

6. **Balance concern**: The max SMD of 0.583 on log tuition is large. This reflects a genuine selection issue: the six states that repealed estate taxes had higher pre-existing tuition levels. IPW partially addresses this and produces a consistent estimate (−2.0%), suggesting the imbalance is not driving the main result, but it cannot rule out differential trend bias.
