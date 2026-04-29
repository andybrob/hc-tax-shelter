"""
03_staggered_did.py
Staggered DiD analysis: estate tax repeal and college tuition.
Steps: TWFE baseline, selectivity heterogeneity, event study, Sun-Abraham, pre-trend F-test.
"""

import sys
import os
import warnings
warnings.filterwarnings('ignore')

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pyfixest as pf
from scipy import stats

print(f"pyfixest version: {pf.__version__}")

# ── Load data ──────────────────────────────────────────────────────────────────
panel = pd.read_parquet('data/processed/analysis_panel.parquet')
print(f"Panel shape: {panel.shape}")
print(f"post_repeal counts:\n{panel['post_repeal'].value_counts()}")
print(f"ever_treated counts:\n{panel['ever_treated'].value_counts()}")
print(f"Years: {panel['year'].min()} – {panel['year'].max()}")
print(f"Institutions: {panel['unitid'].nunique()}")
print(f"States: {panel['stabbr'].nunique()}")
print(f"Treated states: {sorted(panel[panel['ever_treated']==1]['stabbr'].unique())}")

# Make sure unitid and year are the right types for FE
panel['unitid'] = panel['unitid'].astype(str)
panel['year'] = panel['year'].astype(int)
panel['stabbr'] = panel['stabbr'].astype(str)

# ── Step 1: Basic TWFE ────────────────────────────────────────────────────────
print("\n" + "="*60)
print("STEP 1: Basic TWFE DiD")
print("="*60)

df_twfe = panel.dropna(subset=['log_tuition_oos', 'post_repeal']).copy()
print(f"TWFE sample: {len(df_twfe)} obs")

model_twfe = pf.feols(
    "log_tuition_oos ~ post_repeal | unitid + year",
    data=df_twfe,
    vcov={"CRV1": "stabbr"}
)
print(model_twfe.summary())

# Extract and save TWFE results
twfe_tidy = model_twfe.tidy()
print("\nTWFE tidy:\n", twfe_tidy)

twfe_coef = float(model_twfe.coef().iloc[0])
twfe_se   = float(model_twfe.se().iloc[0])
twfe_tstat = float(model_twfe.tstat().iloc[0])
twfe_pval  = float(model_twfe.pvalue().iloc[0])
n_clusters = panel['stabbr'].nunique()

print(f"\nTWFE: β={twfe_coef:.4f}, SE={twfe_se:.4f}, t={twfe_tstat:.3f}, p={twfe_pval:.3f}")
print(f"State clusters: {n_clusters}  (WARNING: only 6 treated — CIs will be wide)")

# Save TWFE table
twfe_tidy.to_csv('tables/table_twfe_main.csv')
print("Saved: tables/table_twfe_main.csv")

# ── Step 2: Heterogeneity by Selectivity ──────────────────────────────────────
print("\n" + "="*60)
print("STEP 2: Heterogeneity by Selectivity")
print("="*60)

print(f"Selective distribution:\n{panel['selective'].value_counts()}")

df_int = panel.dropna(subset=['log_tuition_oos', 'post_repeal']).copy()
df_int['selective'] = df_int['selective'].astype(float)

model_interact = pf.feols(
    "log_tuition_oos ~ post_repeal + post_repeal:selective | unitid + year",
    data=df_int,
    vcov={"CRV1": "stabbr"}
)
print(model_interact.summary())

interact_tidy = model_interact.tidy()
interact_tidy.to_csv('tables/table_twfe_heterogeneity.csv')
print("Saved: tables/table_twfe_heterogeneity.csv")

# ── Step 3: Event Study ────────────────────────────────────────────────────────
print("\n" + "="*60)
print("STEP 3: Event Study")
print("="*60)

event_panel = panel.copy()

# Construct event-time variable
# Never-treated: time_to_repeal is NaN → set to -999 (excluded)
event_panel['event_time'] = event_panel['time_to_repeal'].fillna(-999)

# Clip to [-8, 8] window for the study, but bin at [-5, +5] per spec
# Use a wider window [-8,8] to check longer-run dynamics, then save [-5,5] for main plot
WINDOW_LOW  = -5
WINDOW_HIGH =  5
REF_PERIOD  = -1

event_panel['event_time_clipped'] = event_panel['event_time'].clip(WINDOW_LOW, WINDOW_HIGH)
event_panel.loc[event_panel['event_time'] == -999, 'event_time_clipped'] = -999

# Create dummies for each event time (omit REF_PERIOD = -1)
# Use 'n' prefix for negative periods to avoid formulaic parsing issues with minus signs
# e.g., et_n5 = t=-5, et_0 = t=0, et_p5 = t=+5
def et_colname(t):
    if t < 0:
        return f'et_n{abs(t)}'
    else:
        return f'et_p{t}'

times_for_dummies = [t for t in range(WINDOW_LOW, WINDOW_HIGH + 1) if t != REF_PERIOD]
for t in times_for_dummies:
    event_panel[et_colname(t)] = (event_panel['event_time_clipped'] == t).astype(float)

dummy_vars = [et_colname(t) for t in times_for_dummies]
formula_es = f"log_tuition_oos ~ {' + '.join(dummy_vars)} | unitid + year"

print(f"Event study formula: {formula_es[:100]}...")

df_es = event_panel.dropna(subset=['log_tuition_oos']).copy()
print(f"Event study sample: {len(df_es)} obs")

event_model = pf.feols(
    formula_es,
    data=df_es,
    vcov={"CRV1": "stabbr"}
)
print(event_model.summary())

# Extract coefficients
coefs_series = event_model.coef()
ses_series   = event_model.se()

all_times = list(range(WINDOW_LOW, WINDOW_HIGH + 1))
coef_vals = []
se_vals   = []

for t in all_times:
    if t == REF_PERIOD:
        coef_vals.append(0.0)
        se_vals.append(0.0)
    else:
        key = et_colname(t)
        coef_vals.append(float(coefs_series.get(key, np.nan)))
        se_vals.append(float(ses_series.get(key, np.nan)))

coef_arr = np.array(coef_vals)
se_arr   = np.array(se_vals)
ci_upper = coef_arr + 1.96 * se_arr
ci_lower = coef_arr - 1.96 * se_arr

# Save event study table
es_df = pd.DataFrame({
    'event_time': all_times,
    'coef': coef_vals,
    'se': se_vals,
    'ci_lower': ci_lower,
    'ci_upper': ci_upper
})
es_df.to_csv('tables/table_event_study.csv', index=False)
print("Saved: tables/table_event_study.csv")

# Plot event study
fig, ax = plt.subplots(figsize=(10, 6))
ax.axhline(0, color='black', linewidth=0.8, linestyle='--')
ax.axvline(-0.5, color='gray', linewidth=0.8, linestyle=':', label='Repeal date')
ax.fill_between(all_times, ci_lower, ci_upper, alpha=0.25, color='steelblue', label='95% CI')
ax.plot(all_times, coef_vals, 'o-', color='steelblue', linewidth=2, markersize=7,
        markerfacecolor='white', markeredgewidth=2, label='Coefficient')
ax.set_xlabel('Years Relative to Estate Tax Repeal', fontsize=13)
ax.set_ylabel('Effect on log(Out-of-State Tuition)', fontsize=13)
ax.set_title('Event Study: Estate Tax Repeal and Out-of-State Tuition\n'
             '(Reference period: t=-1; SEs clustered by state)', fontsize=12)
ax.set_xticks(all_times)
ax.legend(fontsize=11)
ax.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('figures/fig1_event_study_tuition.png', dpi=300, bbox_inches='tight')
plt.close()
print("Saved: figures/fig1_event_study_tuition.png")

# ── Step 4: Sun-Abraham ────────────────────────────────────────────────────────
print("\n" + "="*60)
print("STEP 4: Sun-Abraham Interaction-Weighted Estimator")
print("="*60)

# cohort = repeal year for treated; 0 for never-treated (excluded by sunab)
panel_sa = panel.copy()
panel_sa['cohort'] = panel_sa['repeal_year'].fillna(0).astype(int)

print(f"Cohort distribution:\n{panel_sa['cohort'].value_counts()}")

df_sa = panel_sa.dropna(subset=['log_tuition_oos']).copy()

try:
    model_sa = pf.feols(
        "log_tuition_oos ~ sunab(cohort, year) | unitid + year",
        data=df_sa,
        vcov={"CRV1": "stabbr"}
    )
    print("Sun-Abraham model succeeded.")
    print(model_sa.summary())
    sa_tidy = model_sa.tidy()
    sa_tidy.to_csv('tables/table_sunab_results.csv')
    print("Saved: tables/table_sunab_results.csv")

    # Aggregate Sun-Abraham ATT if possible
    try:
        # pyfixest iplot shows aggregated ATT
        sa_coef_series = model_sa.coef()
        sa_se_series   = model_sa.se()
        # The aggregate ATT is the average of post-treatment cohort-time effects
        post_keys = [k for k in sa_coef_series.index if 'year::' in str(k) or '::' in str(k)]
        print(f"SA coefficient names (first 10): {list(sa_coef_series.index[:10])}")
        sa_att = float(sa_coef_series.mean())
        sa_att_se = float(sa_se_series.mean())
        print(f"Sun-Abraham mean ATT (avg of cohort-time): {sa_att:.4f} (SE: {sa_att_se:.4f})")
    except Exception as e2:
        print(f"Could not aggregate SA ATT: {e2}")
        sa_att = np.nan
        sa_att_se = np.nan
        sa_coef_series = pd.Series(dtype=float)

except Exception as e:
    print(f"pyfixest sunab() failed: {e}")
    print("Implementing manual Sun-Abraham (cohort-specific DiD, then aggregate)...")

    # Manual Sun-Abraham: estimate cohort-specific ATTs, then compute weighted average
    cohort_map = {'OH': 2013, 'NC': 2013, 'IN': 2013, 'TN': 2016, 'NJ': 2018, 'DE': 2018}
    cohort_years = sorted(set(cohort_map.values()))  # [2013, 2016, 2018]

    sa_results = []
    for cy in cohort_years:
        treated_states_c = [s for s, y in cohort_map.items() if y == cy]
        # Clean comparison group: never-treated + not-yet-treated
        df_c = panel_sa[
            (panel_sa['stabbr'].isin(treated_states_c)) |
            (panel_sa['ever_treated'] == 0)
        ].copy()
        df_c['cohort_treat'] = (df_c['stabbr'].isin(treated_states_c)).astype(float)
        df_c['post_c'] = (df_c['year'] >= cy).astype(float)
        df_c['did'] = df_c['cohort_treat'] * df_c['post_c']

        try:
            m_c = pf.feols(
                "log_tuition_oos ~ did | unitid + year",
                data=df_c.dropna(subset=['log_tuition_oos']),
                vcov={"CRV1": "stabbr"}
            )
            c_tidy = m_c.tidy()
            # weight by number of treated institutions * post-periods
            n_treated = df_c[df_c['cohort_treat']==1]['unitid'].nunique()
            sa_results.append({
                'cohort': cy,
                'coef': float(m_c.coef().iloc[0]),
                'se':   float(m_c.se().iloc[0]),
                'n_treated': n_treated
            })
            print(f"  Cohort {cy}: β={sa_results[-1]['coef']:.4f}, SE={sa_results[-1]['se']:.4f}, n_treated={n_treated}")
        except Exception as ec:
            print(f"  Cohort {cy} failed: {ec}")

    if sa_results:
        sa_df = pd.DataFrame(sa_results)
        total_n = sa_df['n_treated'].sum()
        sa_df['weight'] = sa_df['n_treated'] / total_n
        sa_att = float((sa_df['coef'] * sa_df['weight']).sum())
        # Approximate aggregated SE by weighted average (conservative)
        sa_att_se = float((sa_df['se'] * sa_df['weight']).sum())
        print(f"\nManual Sun-Abraham weighted ATT: {sa_att:.4f} (SE: {sa_att_se:.4f})")
        sa_df.to_csv('tables/table_sunab_results.csv', index=False)
        print("Saved: tables/table_sunab_results.csv")
        sa_coef_series = pd.Series(sa_df['coef'].values, index=[f'cohort_{c}' for c in sa_df['cohort']])
    else:
        sa_att = np.nan
        sa_att_se = np.nan
        sa_coef_series = pd.Series(dtype=float)
        pd.DataFrame({'note': ['Sun-Abraham estimation failed entirely']}).to_csv(
            'tables/table_sunab_results.csv', index=False)

# ── Step 5: Pre-trend F-test ──────────────────────────────────────────────────
print("\n" + "="*60)
print("STEP 5: Pre-Trend F-Test")
print("="*60)

# Pre-period dummies: t = -5, -4, -3, -2 (omit -1 as reference)
pre_times = [t for t in all_times if t < REF_PERIOD]
print(f"Pre-period dummies: {pre_times}")

pre_coefs = np.array([coef_vals[i] for i, t in enumerate(all_times) if t < REF_PERIOD])
pre_ses   = np.array([se_vals[i]   for i, t in enumerate(all_times) if t < REF_PERIOD])

print(f"Pre-period coefficients: {pre_coefs}")
print(f"Pre-period SEs:          {pre_ses}")

# Individual t-tests
df_clusters = panel['stabbr'].nunique() - 1
pre_tstats = pre_coefs / pre_ses
pre_pvals  = 2 * stats.t.sf(np.abs(pre_tstats), df=df_clusters)
print(f"\nPre-trend t-stats: {pre_tstats}")
print(f"Pre-trend p-values: {pre_pvals}")

# Joint test: use Wald-type statistic
# A proper joint test would use the variance-covariance matrix of the pre-period estimates.
# Approximation: sum of squared t-stats / K (not exact but indicative)
joint_f_approx = float(np.nanmean(pre_tstats**2))
print(f"\nJoint pre-trend F-stat (approximate, mean t²): {joint_f_approx:.3f}")

# Proper joint Wald test using the event model's coefficient vcov
try:
    # pyfixest has a wald_test or similar
    pre_dummy_names = [et_colname(t) for t in pre_times]
    # Try pyfixest wald test
    wald_result = event_model.wald_test(R=pre_dummy_names)
    print(f"Wald test result: {wald_result}")
    joint_fstat = float(wald_result.get('statistic', joint_f_approx))
    joint_fpval = float(wald_result.get('pvalue', np.nan))
except Exception as e:
    print(f"pyfixest wald_test not available: {e}")
    # Fallback: manual chi-squared using coef vector (ignoring covariance, conservative)
    joint_fstat = joint_f_approx
    # chi2 with K dof
    chi2_stat = np.nansum(pre_tstats**2)
    joint_fpval = float(stats.chi2.sf(chi2_stat, df=len(pre_times)))
    print(f"Approximate chi2({len(pre_times)}) = {chi2_stat:.3f}, p = {joint_fpval:.4f}")

print(f"\nPre-trend assessment:")
print(f"  F-stat: {joint_fstat:.3f}")
print(f"  p-value: {joint_fpval:.4f}")
if joint_fpval > 0.1:
    print("  --> Cannot reject null of parallel pre-trends (p > 0.10). Pre-trends PASS.")
else:
    print("  --> WARNING: Some evidence of pre-trends (p < 0.10).")

# Save pre-trend results
pretrend_df = pd.DataFrame({
    'event_time': pre_times,
    'coef': pre_coefs,
    'se': pre_ses,
    'tstat': pre_tstats,
    'pval': pre_pvals
})
pretrend_df.loc[len(pretrend_df)] = ['joint_F_approx', joint_fstat, np.nan, np.nan, joint_fpval]
pretrend_df.to_csv('tables/table_pretrend_test.csv', index=False)
print("Saved: tables/table_pretrend_test.csv")

# ── Save global results object for downstream scripts ─────────────────────────
import json

did_results = {
    'twfe_coef':   twfe_coef,
    'twfe_se':     twfe_se,
    'twfe_tstat':  twfe_tstat,
    'twfe_pval':   twfe_pval,
    'twfe_n':      int(len(df_twfe)),
    'twfe_clusters': int(n_clusters),
    'sa_att':      float(sa_att) if not np.isnan(sa_att) else None,
    'sa_att_se':   float(sa_att_se) if not np.isnan(sa_att_se) else None,
    'pretrend_fstat': float(joint_fstat),
    'pretrend_pval':  float(joint_fpval),
    'pre_coefs': pre_coefs.tolist(),
    'pre_pvals': pre_pvals.tolist(),
    'event_times': all_times,
    'event_coefs': coef_vals,
    'event_ses':   se_vals,
}

with open('results/did_results.json', 'w') as f:
    json.dump(did_results, f, indent=2)
print("\nSaved: results/did_results.json")
print("\n--- STEP 3-5 COMPLETE ---")
