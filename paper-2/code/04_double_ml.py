"""
04_double_ml.py
Double/Debiased ML for causal effect of estate tax repeal on college tuition.
Uses Partially Linear Regression (PLR) with Lasso and Gradient Boosting nuisance models.
"""

import warnings
warnings.filterwarnings('ignore')

import pandas as pd
import numpy as np
import json

from doubleml import DoubleMLData, DoubleMLPLR
from sklearn.linear_model import LassoCV, RidgeCV
from sklearn.ensemble import GradientBoostingRegressor
import statsmodels.api as sm

print("Loading data...")
panel = pd.read_parquet('data/processed/analysis_panel.parquet')

# ── Feature engineering ────────────────────────────────────────────────────────
df_dml = panel.dropna(subset=['log_tuition_oos', 'post_repeal']).copy()
print(f"DML sample before cleaning: {len(df_dml)} obs")

# Time features
df_dml['year_centered'] = df_dml['year'] - 2011   # center around mid-panel
df_dml['year_sq'] = df_dml['year_centered'] ** 2

# State dummies (one-hot) — captures state-level confounders
state_dummies = pd.get_dummies(df_dml['stabbr'], prefix='state', drop_first=True, dtype=float)

# Sector dummies (1=public, 2=private nonprofit, 3=private for-profit)
sector_dummies = pd.get_dummies(df_dml['sector'].fillna(0).astype(int),
                                 prefix='sector', drop_first=True, dtype=float)

# Construct feature matrix X
# Include year trends, state income, sector, and their interactions with year
X_base_cols = ['year_centered', 'year_sq', 'income_rel_natl']
X_base = df_dml[X_base_cols].copy()
X_base['income_x_year'] = X_base['income_rel_natl'] * X_base['year_centered']

X = pd.concat([X_base, state_dummies, sector_dummies], axis=1)
X = X.astype(float)

Y = df_dml['log_tuition_oos'].values
D = df_dml['post_repeal'].values.astype(float)

# Remove rows with any NaN
mask = ~(np.isnan(Y) | np.isnan(D) | np.any(np.isnan(X.values), axis=1))
X_clean = X[mask].values
Y_clean = Y[mask]
D_clean = D[mask]
cluster_ids = df_dml.loc[mask, 'stabbr'].values

print(f"DML sample after cleaning: {len(Y_clean)} obs, {X_clean.shape[1]} features")
print(f"Treatment prevalence: {D_clean.mean():.3f}")

# ── Double ML: Lasso nuisance models ─────────────────────────────────────────
print("\n" + "="*60)
print("Double ML: PLR with Lasso nuisance models")
print("="*60)

dml_summary_lasso = None
dml_coef_lasso = np.nan
dml_se_lasso   = np.nan

try:
    dml_data = DoubleMLData.from_arrays(X_clean, Y_clean, D_clean)

    ml_g = LassoCV(cv=5, max_iter=10000, n_jobs=-1)
    ml_m = LassoCV(cv=5, max_iter=10000, n_jobs=-1)

    dml_plr = DoubleMLPLR(dml_data, ml_g, ml_m, n_folds=5, n_rep=3)
    dml_plr.fit()
    print(dml_plr.summary)

    dml_summary_lasso = dml_plr.summary
    dml_coef_lasso = float(dml_plr.coef[0])
    dml_se_lasso   = float(dml_plr.se[0])
    dml_ci_lasso   = dml_plr.confint()

    print(f"\nDML Lasso ATT: {dml_coef_lasso:.4f} (SE: {dml_se_lasso:.4f})")
    print(f"95% CI: [{float(dml_ci_lasso.iloc[0,0]):.4f}, {float(dml_ci_lasso.iloc[0,1]):.4f}]")

    dml_plr.summary.to_csv('tables/table_doubleml_plr.csv')
    print("Saved: tables/table_doubleml_plr.csv")

except Exception as e:
    print(f"Double ML Lasso failed: {e}")
    print("Traceback:")
    import traceback; traceback.print_exc()

# ── Double ML: Gradient Boosting nuisance models ──────────────────────────────
print("\n" + "="*60)
print("Double ML: PLR with Gradient Boosting nuisance models")
print("="*60)

dml_coef_gb = np.nan
dml_se_gb   = np.nan

try:
    dml_data_gb = DoubleMLData.from_arrays(X_clean, Y_clean, D_clean)

    ml_g_gb = GradientBoostingRegressor(n_estimators=100, max_depth=3,
                                         learning_rate=0.1, random_state=42)
    ml_m_gb = GradientBoostingRegressor(n_estimators=100, max_depth=3,
                                         learning_rate=0.1, random_state=42)

    dml_plr_gb = DoubleMLPLR(dml_data_gb, ml_g_gb, ml_m_gb, n_folds=5, n_rep=2)
    dml_plr_gb.fit()
    print(dml_plr_gb.summary)

    dml_coef_gb = float(dml_plr_gb.coef[0])
    dml_se_gb   = float(dml_plr_gb.se[0])
    dml_ci_gb   = dml_plr_gb.confint()
    print(f"\nDML GBM ATT: {dml_coef_gb:.4f} (SE: {dml_se_gb:.4f})")
    print(f"95% CI: [{float(dml_ci_gb.iloc[0,0]):.4f}, {float(dml_ci_gb.iloc[0,1]):.4f}]")

    dml_plr_gb.summary.to_csv('tables/table_doubleml_gb.csv')
    print("Saved: tables/table_doubleml_gb.csv")

except Exception as e:
    print(f"Double ML GB failed: {e}")
    import traceback; traceback.print_exc()

# ── Fallback: FWL with Ridge ──────────────────────────────────────────────────
print("\n" + "="*60)
print("FWL (Frisch-Waugh-Lovell) with Ridge — robustness check")
print("="*60)

fwl_coef = np.nan
fwl_se   = np.nan

try:
    # Partial out confounders using Ridge
    reg_y = RidgeCV(cv=5).fit(X_clean, Y_clean)
    reg_d = RidgeCV(cv=5).fit(X_clean, D_clean)

    resid_y = Y_clean - reg_y.predict(X_clean)
    resid_d = D_clean - reg_d.predict(X_clean)

    fwl_model = sm.OLS(resid_y, sm.add_constant(resid_d)).fit(
        cov_type='cluster',
        cov_kwds={'groups': cluster_ids}
    )
    fwl_coef = float(fwl_model.params[1])
    fwl_se   = float(fwl_model.bse[1])
    print(f"FWL (Ridge): β={fwl_coef:.4f}, SE={fwl_se:.4f}, "
          f"t={fwl_model.tvalues[1]:.3f}, p={fwl_model.pvalues[1]:.3f}")

    pd.DataFrame({
        'method': ['FWL_Ridge'],
        'coef': [fwl_coef], 'se': [fwl_se],
        'tstat': [fwl_model.tvalues[1]], 'pval': [fwl_model.pvalues[1]]
    }).to_csv('tables/table_fwl_fallback.csv', index=False)
    print("Saved: tables/table_fwl_fallback.csv")

except Exception as e:
    print(f"FWL fallback failed: {e}")

# ── Save combined DML results ─────────────────────────────────────────────────
dml_results = {
    'dml_lasso_coef': float(dml_coef_lasso) if not np.isnan(dml_coef_lasso) else None,
    'dml_lasso_se':   float(dml_se_lasso)   if not np.isnan(dml_se_lasso)   else None,
    'dml_gb_coef':    float(dml_coef_gb)    if not np.isnan(dml_coef_gb)    else None,
    'dml_gb_se':      float(dml_se_gb)      if not np.isnan(dml_se_gb)      else None,
    'fwl_ridge_coef': float(fwl_coef)       if not np.isnan(fwl_coef)       else None,
    'fwl_ridge_se':   float(fwl_se)         if not np.isnan(fwl_se)         else None,
    'n_obs': int(len(Y_clean)),
    'n_features': int(X_clean.shape[1]),
}

with open('results/dml_results.json', 'w') as f:
    json.dump(dml_results, f, indent=2)
print("\nSaved: results/dml_results.json")
print("\n--- STEP 4 COMPLETE ---")
