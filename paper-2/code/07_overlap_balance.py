"""
07_overlap_balance.py
Overlap and balance diagnostics:
  - Propensity score estimation (state-level, ever-treated vs. never-treated)
  - Overlap plot
  - Standardized mean differences (SMD) table
  - IPW-weighted DiD as robustness check
"""

import warnings
warnings.filterwarnings('ignore')

import pandas as pd
import numpy as np
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pyfixest as pf

from sklearn.linear_model import LogisticRegressionCV, LogisticRegression
from sklearn.preprocessing import StandardScaler

# ── Load data ─────────────────────────────────────────────────────────────────
panel = pd.read_parquet('data/processed/analysis_panel.parquet')
panel['unitid'] = panel['unitid'].astype(str)
panel['year']   = panel['year'].astype(int)
panel['stabbr'] = panel['stabbr'].astype(str)

TREATED_STATES = {'DE', 'IN', 'NC', 'NJ', 'OH', 'TN'}

# ── State-level pre-treatment characteristics ──────────────────────────────────
print("="*60)
print("PROPENSITY SCORE AND BALANCE")
print("="*60)

# Use pre-2013 data (before any state was treated)
pre_treat = (
    panel[panel['year'] < 2013]
    .groupby('stabbr')
    .agg(
        mean_tuition_oos=('tuition_oos', 'mean'),
        mean_log_tuition=('log_tuition_oos', 'mean'),
        income_rel=('income_rel_natl', 'first'),
        n_institutions=('unitid', 'nunique'),
        mean_par_top1=('par_top1pc', 'mean'),
        pell_share=('pell_share', 'mean'),
        frac_selective=('selective', 'mean'),
    )
    .reset_index()
)

pre_treat['ever_treated'] = pre_treat['stabbr'].isin(TREATED_STATES).astype(int)
print(f"States in pre-treatment sample: {len(pre_treat)}")
print(f"  Treated: {pre_treat['ever_treated'].sum()}")
print(f"  Control: {(pre_treat['ever_treated']==0).sum()}")

# ── SMD Table ─────────────────────────────────────────────────────────────────
def smd(treated_vals, control_vals):
    """Standardized mean difference (Cohen's d approximation)."""
    t_vals = treated_vals.dropna()
    c_vals = control_vals.dropna()
    if len(t_vals) == 0 or len(c_vals) == 0:
        return np.nan
    pool_sd = np.sqrt((np.std(t_vals)**2 + np.std(c_vals)**2) / 2)
    if pool_sd == 0:
        return np.nan
    return float((np.mean(t_vals) - np.mean(c_vals)) / pool_sd)

smd_vars = {
    'mean_tuition_oos':   'Mean OOS Tuition (pre-2013)',
    'mean_log_tuition':   'Mean log(OOS Tuition)',
    'income_rel':         'State income (rel. to national)',
    'n_institutions':     'N institutions',
    'pell_share':         'Pell grant share',
    'frac_selective':     'Fraction selective',
}

smd_results = []
treated_df = pre_treat[pre_treat['ever_treated']==1]
control_df = pre_treat[pre_treat['ever_treated']==0]

print("\n--- Standardized Mean Differences ---")
for col, label in smd_vars.items():
    if col not in pre_treat.columns:
        continue
    s = smd(treated_df[col], control_df[col])
    t_mean = float(treated_df[col].mean()) if not treated_df[col].isna().all() else np.nan
    c_mean = float(control_df[col].mean()) if not control_df[col].isna().all() else np.nan
    smd_results.append({'variable': label, 'treated_mean': t_mean,
                        'control_mean': c_mean, 'smd': s})
    flag = '' if s is None or abs(s) < 0.25 else ' *'
    print(f"  {label:40s} T={t_mean:.3f}, C={c_mean:.3f}, SMD={s:.3f}{flag}")

smd_df = pd.DataFrame(smd_results)
smd_df.to_csv('tables/table_smd_balance.csv', index=False)
print("\nSaved: tables/table_smd_balance.csv")
max_smd = float(smd_df['smd'].abs().max())
print(f"Max |SMD|: {max_smd:.3f} "
      f"({'GOOD (<0.10)' if max_smd < 0.10 else 'ACCEPTABLE (<0.25)' if max_smd < 0.25 else 'CONCERN (>0.25)'})")

# ── Propensity Score (state-level) ────────────────────────────────────────────
# Only use features that have non-trivial coverage (drop pell_share if all NaN)
candidate_ps_cols = ['mean_log_tuition', 'income_rel', 'n_institutions', 'frac_selective']
ps_feature_cols = [c for c in candidate_ps_cols
                   if c in pre_treat.columns and pre_treat[c].notna().sum() >= 10]
print(f"\nPropensity score features: {ps_feature_cols}")

X_ps_raw = pre_treat[ps_feature_cols].copy()
# Impute remaining NaNs with column mean
X_ps = X_ps_raw.fillna(X_ps_raw.mean()).values
y_ps = pre_treat['ever_treated'].values

scaler = StandardScaler()
X_ps_scaled = scaler.fit_transform(X_ps)

# Use simple LR due to small N (47 states)
ps_model = LogisticRegression(C=1.0, random_state=42, max_iter=1000)
ps_model.fit(X_ps_scaled, y_ps)
pre_treat['pscore'] = ps_model.predict_proba(X_ps_scaled)[:, 1]

print(f"\nPropensity score summary:")
print(f"  Treated:  {pre_treat[pre_treat['ever_treated']==1]['pscore'].describe().to_dict()}")
print(f"  Control:  {pre_treat[pre_treat['ever_treated']==0]['pscore'].describe().to_dict()}")

# Overlap plot
fig, ax = plt.subplots(figsize=(8, 5))
treated_ps = pre_treat[pre_treat['ever_treated']==1]['pscore']
control_ps = pre_treat[pre_treat['ever_treated']==0]['pscore']

ax.hist(control_ps, bins=15, alpha=0.6, color='steelblue',
        label=f'Control states (n={len(control_ps)})', density=True, edgecolor='white')
ax.hist(treated_ps, bins=8, alpha=0.7, color='crimson',
        label=f'Treated states (n={len(treated_ps)})', density=True, edgecolor='white')

# Label treated states
for _, row in pre_treat[pre_treat['ever_treated']==1].iterrows():
    ax.axvline(row['pscore'], color='darkred', linewidth=0.8, linestyle=':')
    ax.text(row['pscore'], ax.get_ylim()[1]*0.98, row['stabbr'],
            ha='center', va='top', fontsize=7, color='darkred')

ax.set_xlabel('Propensity Score P(treated | state covariates)', fontsize=12)
ax.set_ylabel('Density', fontsize=12)
ax.set_title('Propensity Score Overlap: Treated vs. Control States\n'
             '(State-level logistic regression, pre-2013 covariates)', fontsize=11)
ax.legend(fontsize=11)
ax.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('figures/fig4_overlap_pscore.png', dpi=300, bbox_inches='tight')
plt.close()
print("Saved: figures/fig4_overlap_pscore.png")

# ── IPW-Weighted DiD ──────────────────────────────────────────────────────────
print("\n" + "="*60)
print("IPW-WEIGHTED DiD")
print("="*60)

# Compute weights at state level, merge to institution panel
# Standard ATT weights: w_treated=1, w_control = p/(1-p)
# (so control observations matching treated states' propensity get upweighted)
# This is IPW for ATT
pre_treat_weights = pre_treat[['stabbr', 'ever_treated', 'pscore']].copy()
pre_treat_weights['ipw_att'] = np.where(
    pre_treat_weights['ever_treated'] == 1,
    1.0,
    pre_treat_weights['pscore'] / (1.0 - pre_treat_weights['pscore'])
)

panel_ipw = panel.merge(
    pre_treat_weights[['stabbr', 'ipw_att']],
    on='stabbr', how='left'
)
panel_ipw['ipw_att'] = panel_ipw['ipw_att'].fillna(0.01)  # 0-weight for states not in pre-treat

df_ipw = panel_ipw.dropna(subset=['log_tuition_oos', 'post_repeal']).copy()
print(f"IPW sample: {len(df_ipw)} obs")
print(f"Weight distribution:\n{df_ipw['ipw_att'].describe()}")

try:
    model_ipw = pf.feols(
        "log_tuition_oos ~ post_repeal | unitid + year",
        data=df_ipw,
        weights="ipw_att",
        vcov={"CRV1": "stabbr"}
    )
    ipw_coef = float(model_ipw.coef().iloc[0])
    ipw_se   = float(model_ipw.se().iloc[0])
    print(f"\nIPW DiD: β={ipw_coef:.4f}, SE={ipw_se:.4f}, "
          f"t={model_ipw.tstat().iloc[0]:.3f}, p={model_ipw.pvalue().iloc[0]:.3f}")
    model_ipw.tidy().to_csv('tables/table_ipw_did.csv')
    print("Saved: tables/table_ipw_did.csv")

    ipw_results = {'ipw_coef': ipw_coef, 'ipw_se': ipw_se}
except Exception as e:
    print(f"IPW DiD failed: {e}")
    import traceback; traceback.print_exc()
    ipw_coef = np.nan
    ipw_se   = np.nan
    ipw_results = {'ipw_coef': None, 'ipw_se': None}

# ── Save overlap results ───────────────────────────────────────────────────────
overlap_results = {
    'max_smd': max_smd,
    'balance_assessment': (
        'GOOD' if max_smd < 0.10 else
        'ACCEPTABLE' if max_smd < 0.25 else
        'CONCERN'
    ),
    'n_treated_states': int(pre_treat['ever_treated'].sum()),
    'n_control_states': int((pre_treat['ever_treated']==0).sum()),
    'treated_ps_mean':  float(treated_ps.mean()),
    'control_ps_mean':  float(control_ps.mean()),
    **ipw_results
}
with open('results/overlap_results.json', 'w') as f:
    json.dump(overlap_results, f, indent=2)
print("\nSaved: results/overlap_results.json")
print("\n--- STEP 7 COMPLETE ---")
