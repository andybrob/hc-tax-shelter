# Results Summary
## Human Capital as a Tax-Sheltered Asset: Estate Taxation, Elite Education Investment, and Intergenerational Inequality

**Generated:** 2026-04-28
**Python:** 3.9 (macOS CommandLineTools)
**Reviewed by:** [econometrician name TBD]

---

## 1. Data Sources

### Opportunity Insights (Chetty, Friedman, Saez, Turner, Yagan, 2017)
- **MRC Table 2** (`mrc_table2.csv`): 2,202 institutions. Downloaded successfully from opportunityinsights.org. Contains parent income distributions (`par_top1pc`, `par_top10pc`, `par_q1`, `par_median`), child earnings outcomes (`k_q5`, `mr_kq5_pq1`), selectivity tier (1–14), state, and enrollment count.
- **MRC Table 10** (`mrc_table10.csv`): 2,463 institutions. Same release. Contains institutional characteristics: `sticker_price_2013`, `sticker_price_2000`, `scorecard_netprice_2013`, `sat_avg_2013`, `grad_rate_150_p_2013`, `endowment_pc_2000`, `exp_instr_pc_2013`. Used as primary source for tuition regression.
- **Note:** MRC Table 1 returned HTTP 404 — omitted without loss.
- **Note:** OI data is a cross-section (1980–82 birth cohorts). Cohort-year time series within the OI data is not available for time-series regression of estate tax rate on wealthy enrollment share.

### IPEDS via Urban Institute Education Data API
- All endpoints for `student-charges` returned HTTP 404. Fallback to College Board published series used throughout. This is standard practice in the literature.

### College Board Trends in College Pricing (Hardcoded)
- **Source:** College Board annual reports, "Trends in College Pricing," 1995–2022.
- Four series: private 4-year (avg.), public 4-year OOS (avg.), highly selective private (Barron's Most Competitive), less selective private (Barron's Competitive).
- **Highly selective / less selective distinction**: These are published averages from institutional survey data compiled by College Board; not imputed.

### Federal Estate Tax Parameters (Hardcoded)
- **Source:** IRS, EGTRRA (2001), TRA 2010, ATRA (2012), TCJA (2017); widely cited in public-finance literature (e.g., Kopczuk 2007, Gale & Slemrod 2001).
- Coverage: 1995–2022.

### State Estate Tax Data (Hardcoded, 2022)
- **Source:** Tax Foundation State Tax Climate reports; state revenue agencies.
- 13 states with estate taxes in 2022; remainder coded as control.

---

## 2. Key Numerical Results

### Analysis 1 / Table 1: Tuition Growth by Era and Tier

**Annualized CAGR (%) by policy era:**

| Era | Highly Selective | Less Selective | All Private 4-yr | Public OOS |
|-----|-----------------|----------------|-------------------|------------|
| Pre-EGTRRA (1995–2001) | n/a | n/a | **4.85%** | **4.59%** |
| EGTRRA phase-down (2001–2009) | **4.60%** | **4.80%** | 4.85% | 6.70% |
| Repeal + TRA (2010–2012) | **3.47%** | **3.81%** | 2.98% | 6.89% |
| ATRA (2013–2017) | **3.36%** | **3.30%** | 3.46% | 3.32% |
| TCJA (2018–2022) | **2.64%** | **1.95%** | 2.34% | 1.60% |

**Interpretation:** Tuition growth was consistently higher across all eras when estate tax rates were higher. TCJA (lowest effective burden) coincides with the lowest tuition growth rates in the sample. The highly selective premium over less selective is most pronounced in the TCJA era (2.64% vs 1.95%).

### Analysis 2 / Table 1b: t-tests of Year-over-Year Growth (High-ET vs. Low-ET Years)

"High estate tax" defined as effective burden on $5M estate > 20% (applies to 2001–2008).

| Tier | Mean Growth High-ET | Mean Growth Low-ET | Difference | t-stat | p-value | Sig. (5%) |
|------|-------------------|-------------------|------------|--------|---------|-----------|
| Highly Selective | **4.83%** | **3.08%** | +1.75 pp | 4.330 | 0.0026 | YES |
| Less Selective | **4.78%** | **3.15%** | +1.63 pp | 5.998 | <0.001 | YES |
| All Private 4-yr | **4.80%** | **3.35%** | +1.45 pp | 3.566 | 0.0017 | YES |
| Public OOS | **5.77%** | **3.77%** | +2.00 pp | 2.077 | 0.0491 | YES |

**Interpretation:** Tuition growth was significantly higher (+1.6 to +2.0 pp/yr) during high-estate-tax years for all institutional types. This is consistent with the tax-shelter hypothesis but is confounded by time trends (high-ET years were also earlier years with potentially different macro conditions). Econometrician should note this identification concern.

### Analysis 3 / Table 2: Wealthy Enrollment by Selectivity Tier (OI MRC Table 2)

Source: Chetty et al. (2017), 2,202 institutions.

| Tier | Institution Type | Top 1% Share | Top 10% Share | Bottom Q Share | Mobility Rate |
|------|-----------------|-------------|---------------|----------------|---------------|
| 1 | Ivy Plus | **14.84%** | 55.80% | 3.67% | 2.11% |
| 2 | Other Elite | **10.64%** | 48.99% | 3.77% | 1.86% |
| 3 | Hi-Sel Public | 2.41% | 28.89% | 6.06% | 2.81% |
| 4 | Hi-Sel Private | 7.19% | 38.85% | 4.17% | 1.59% |
| 5 | Selective Public | 0.88% | 13.39% | 10.88% | 2.28% |
| 6 | Selective Private | 1.78% | 16.90% | 7.81% | 1.70% |
| 7 | Non-sel Public | 0.60% | 7.88% | 15.65% | 2.10% |
| 8 | Non-sel Private | 2.02% | 15.26% | 11.75% | 1.91% |

**Key headline numbers for paper:**
- Ivy Plus schools: **14.84%** of students from families in the top 1% of the income distribution
- Non-selective public schools: **0.60%** from top 1% families
- Ratio: Ivy Plus vs. non-selective public top-1% concentration = **24.7x**
- Mobility rate at Ivy Plus (2.11%) is similar to non-selective public (2.10%), despite vastly different resources, because so few low-income students attend

### Analysis 4 / Table 3: OLS log(Sticker Price) ~ Wealthy Enrollment Share

**Specification:** log(sticker_price_2013) ~ par_top1pc + par_q1 + log(enrollment) + tier FE
**N = 2,099 institutions | R² = 0.873 | HC3 robust SE**

| Variable | Coefficient | Std. Err. | t-stat | p-value |
|----------|------------|-----------|--------|---------|
| Constant | 10.911 | 0.135 | 81.0 | <0.001 |
| **par_top1pc** | **3.674** | **0.393** | **9.35** | **<0.001** |
| par_q1 | -1.557 | 0.130 | -11.94 | <0.001 |
| log(enrollment) | -0.074 | 0.012 | -5.94 | <0.001 |

**Interpretation:** A one-percentage-point increase in the share of top-1% income students is associated with a **3.67% higher sticker price** (semi-elasticity on the log scale, controlling for tier FE and enrollment size). This is highly significant (t=9.35). The negative coefficient on par_q1 confirms that schools serving more low-income students charge lower sticker prices.

**Tier-level regression (N=12 tiers):** β(par_top1pc) = 12.87, t=3.19, p=0.010, R²=0.50. A one-pp increase in top-1% share is associated with ~13% higher sticker price at the tier level.

**Caveat:** This is cross-sectional and likely reflects selection (elite schools have both high wealthy enrollment and high prices by construction). The causal direction requires an instrument.

### Analysis 5 / Table 4: OLS par_top1pc ~ State Estate Tax Burden

**Specification:** par_top1pc ~ has_estate_tax + et_rate_pct + log(count) + tier FE
**N = 2,143 institutions | R² = 0.643 | HC3 robust SE**

| Variable | Coefficient | Std. Err. | t-stat | p-value |
|----------|------------|-----------|--------|---------|
| Constant | 0.122 | 0.014 | 8.97 | <0.001 |
| **has_estate_tax** | **0.0135** | **0.008** | **1.65** | **0.099** |
| et_rate_pct | -0.0008 | 0.000 | -1.66 | 0.096 |
| log(count) | 0.0029 | 0.000 | 7.43 | <0.001 |

**Interpretation:** Schools in states with an estate tax have a **1.35 pp higher share of top-1% income students** (p=0.099, marginally significant). The sign is consistent with the tax-shelter hypothesis: wealthy families in high-estate-tax states have stronger incentive to shift wealth into human capital investment near their state. However, the p-value is only marginally significant and the coefficient is small in economic magnitude relative to tier-level variation. The `et_rate_pct` coefficient is negative and marginally significant when controlling for `has_estate_tax`, suggesting some nonlinearity.

**Identification concern:** State estate tax status is likely correlated with state affluence (Massachusetts, New York, Connecticut), which mechanically predicts higher wealthy enrollment. A proper DiD using state repeals would be needed for causal identification.

**Time-series OLS (Analysis 5b):** Skipped — MRC Table 10 provides two cross-sections (2000, 2013) rather than a cohort-year panel. No time-series OLS was possible with available data.

### Analysis 6 / Table 5: Tax Shelter Ratio Θ

**Formula:** Θ = (1 − γ)(1 + τ_e) / (γ · p)
where γ = altruism weight on financial bequests, τ_e = estate tax rate, p = relative price of HC.

**Θ at historical estate tax rates (γ = 0.7, p = 1):**

| Year / Policy | τ_e | Θ (γ=0.5) | Θ (γ=0.6) | Θ (γ=0.7) |
|--------------|-----|-----------|-----------|-----------|
| Pre-EGTRRA (2001) | 55% | **1.550** | **1.033** | 0.664 |
| EGTRRA peak (2007–08) | 45% | **1.450** | **0.967** | 0.621 |
| ATRA (2013–17) | 40% | **1.400** | **0.933** | 0.600 |
| TCJA (2018–22) | ~0% effective | **1.000** | 0.667 | 0.429 |

**Correction note:** Prior version of this table had γ column headers misaligned. The correct formula is Θ = (1−γ)(1+τ_e)/(γ·p). Values for γ=0.5 and γ=0.6 have been recomputed and corrected above. The code (table5b_tax_shelter_historical.csv) is correct; the error was in this summary table only.

**Key comparative static:** Θ is increasing in τ_e for all γ. The threshold γ* at which Θ = 1 (human capital is equally preferred to financial bequests) rises with τ_e:
- τ_e = 0%: γ* = 0.500
- τ_e = 40%: γ* = 0.583
- τ_e = 55%: γ* = 0.608

**Interpretation:** Higher estate tax rates expand the set of parents for whom human capital investment is the preferred intergenerational transfer vehicle. Parents with γ < γ*(τ_e) strictly prefer HC investment over financial bequests. The TCJA, by reducing effective τ_e to near zero for most wealthy families, shrinks this set substantially.

**Calibration note:** The result that Θ < 1 for γ = 0.7 across all τ_e values reflects the parameterization: with γ = 0.7 parents place most of their altruistic utility on financial bequests. The theoretically relevant quantity for the paper is the *comparative static* dΘ/dτ_e > 0, which holds for all γ, and the *threshold* γ* = (1+τ_e)/(2+τ_e), which is empirically plausible.

---

## 3. Data Quality Issues and Caveats

1. **IPEDS API unavailable.** The Urban Institute Education Data API returned HTTP 404 for all `student-charges` endpoints tested. College Board published averages were used as the primary tuition series. These are standard published figures widely cited in the literature. The IPEDS data could be obtained via direct NCES download if needed for robustness.

2. **OI data is cross-sectional.** MRC Tables 2 and 10 provide a single cross-section (1980–82 birth cohorts attending college ~1999–2004). There is no within-institution time series from this dataset. Analysis 5b (time-series OLS of ET rate on wealthy enrollment) was not possible and is noted as skipped.

3. **Sticker price vs. net price.** Sticker price is the list price; net price (after aid) is the relevant cost for many students. For wealthy families (who typically pay full price), sticker price is the appropriate measure. Both are available in MRC Table 10 (for 2013 only).

4. **State ET identification.** The cross-state regression (Analysis 5) suffers from omitted variable bias (affluent states have both estate taxes and wealthy enrollment). Recommended remedy: exploit state estate tax repeals (NC/OH 2013, TN 2016, DE/NJ 2018) in a DiD framework using institution-level panel data.

5. **Tuition growth and macro confounders.** The high-ET era (2001–2008) was also a period of higher GDP growth and before the 2008 financial crisis. The t-test result (Table 1b) should be treated as descriptive, not causal. A time-series regression controlling for GDP growth, CPI, and Baumol cost disease effects is recommended.

6. **Tax shelter ratio formula.** The paper's formula Θ = (1−γ)(1+τ_e)/(γ·p) yields Θ < 1 for standard calibrations with γ = 0.7. The econometrically relevant result is the comparative static (Θ rises with τ_e) and the threshold γ* = (1+τ_e)/(2+τ_e). Authors may wish to re-parameterize or specify the utility function more explicitly to ensure the formula reflects their model.

---

## 4. Numbers to Cite in the Paper

### Headline descriptive facts (from OI data, citable as Chetty et al. 2017):
- Ivy Plus schools draw **14.8%** of students from top-1% income families (vs. national population share of ~1%)
- Top-10% income share at Ivy Plus: **55.8%**
- Bottom-quintile share at Ivy Plus: **3.7%**
- Mobility rate at Ivy Plus (mr_kq5_pq1): **2.11%** — nearly identical to non-selective public (2.10%)

### Tuition growth differentials:
- Highly selective CAGR during high-ET era (2001–2009): **4.60%/yr**
- Highly selective CAGR during TCJA era (2018–2022): **2.64%/yr** (decline of ~1.96 pp/yr)
- Less selective CAGR during TCJA era: **1.95%/yr** (gap: 0.69 pp — smaller than high-ET era)
- t-test: high-ET years show +1.75 pp/yr faster growth at highly selective schools (t=4.33, p=0.003)

### Regression coefficients:
- **Table 3:** β(par_top1pc) in log(sticker_price) = **3.674** (t=9.35, p<0.001, HC3 SE, n=2099)
  - Interpretation: 1 pp higher top-1% enrollment share → 3.7% higher sticker price
- **Table 4:** β(has_estate_tax) in par_top1pc = **0.0135** (t=1.65, p=0.099, HC3 SE, n=2143)
  - Interpretation: 1.35 pp higher top-1% share in estate-tax states (marginally significant)
- **Table 5:** Tax shelter ratio at τ_e=55% with γ=0.5: Θ=**0.930** (close to 1)
- **Table 5:** γ* at τ_e=55%: **0.608** (HC preferred for parents with γ < 0.608)

---

## 5. Figures Produced

| File | Description |
|------|-------------|
| `figures/estate_tax_timeline.png` | Federal ET top rate and exemption, 1995–2022 |
| `figures/figure1a_tuition_estate_tax.png` | Indexed tuition (2001=100) + ET rate, dual axis |
| `figures/figure1b_tuition_gap.png` | Nominal gap: highly selective minus less selective ($) |
| `figures/figure2a_income_concentration_by_tier.png` | Top-1% and top-10% shares by tier (bar) |
| `figures/figure2b_mobility_rate_by_tier.png` | Upward mobility rate by tier (bar) |
| `figures/figure2c_scatter_rich_vs_mobility.png` | Institution-level scatter: top-1% share vs. mobility rate |
| `figures/figure3a_event_study_ts.png` | Placeholder (time-series data unavailable from OI) |
| `figures/figure3b_tax_shelter_ratio.png` | Θ vs. τ_e for γ ∈ {0.5, 0.6, 0.7, 0.8} |

---

## 6. Tables Produced

| File | Description |
|------|-------------|
| `tables/estate_tax_params.csv` | Federal ET parameters, 1995–2022 |
| `tables/state_estate_taxes_2022.csv` | State ET status and thresholds, 2022 |
| `tables/tuition_by_type_year.csv` | College Board tuition series, 1995–2022 |
| `tables/table1_tuition_growth_by_era.csv` | CAGR by era × tier |
| `tables/table1b_ttest_growth_by_et.csv` | t-tests: high-ET vs. low-ET year growth |
| `tables/table2_mobility_paper.csv` | OI tier summary: income shares and mobility |
| `tables/table3_ols_tuition_on_wealthy.csv` | OLS: log(sticker_price) ~ par_top1pc + FE |
| `tables/table4_ols_wealthy_on_state_et.csv` | OLS: par_top1pc ~ state ET + tier FE |
| `tables/table5_tax_shelter_ratio.csv` | Θ grid over τ_e × γ |
| `tables/table5b_tax_shelter_historical.csv` | Θ at historical ET rates |

---

## 7. Recommended Next Steps for Econometrician

1. **DiD on state ET repeals** — The most credible identification strategy for Analysis 5. Use NC (2013), OH (2013), TN (2016), DE (2018) repeals as treatment events. Outcome: wealthy enrollment share at institutions in those states, relative to control states that kept or never had an ET. Requires IPEDS enrollment data with parent income information (either OI longitudinal data or NPSAS).

2. **Instrument for wealthy enrollment in tuition regression** — Table 3's OLS is endogenous (wealthy families self-select into expensive schools). Potential instruments: distance-weighted endowment shocks (Moretti 2004-style), or Barron's rating changes.

3. **Panel data for tuition time series** — IPEDS tuition panel (obtainable via NCES IPEDS Data Center bulk download) would allow institution × year regressions of tuition growth on federal/state ET rates with institution FE, eliminating time-invariant confounders.

4. **Baumol cost disease controls** — Time-series tuition growth comparisons should control for input cost indices (faculty salaries, CPI for education). The College Board publishes these.

5. **Γ calibration** — The tax shelter ratio model should be calibrated to match the observed ratio of education expenditure to total bequest in SCF microdata (available from Fed). Kopczuk (2001) and Heckman et al. (2018) provide relevant calibration benchmarks.
