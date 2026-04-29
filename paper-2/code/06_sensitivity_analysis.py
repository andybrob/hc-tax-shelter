"""
06_sensitivity_analysis.py
Sensitivity analysis:
  - E-values (VanderWeele & Ding 2017)
  - Oster's delta (Oster 2019)
  - Coefficient stability plot as controls added progressively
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
import statsmodels.api as sm

# ── Load data and prior results ────────────────────────────────────────────────
panel = pd.read_parquet('data/processed/analysis_panel.parquet')
panel['unitid'] = panel['unitid'].astype(str)
panel['year']   = panel['year'].astype(int)
panel['stabbr'] = panel['stabbr'].astype(str)

with open('results/did_results.json') as f:
    did = json.load(f)
with open('results/dml_results.json') as f:
    dml = json.load(f)

# ── E-value functions ─────────────────────────────────────────────────────────
def evalue_from_beta(beta, se):
    """
    Compute E-value for an OLS log-outcome coefficient.
    Converts beta to approximate risk ratio via exp(beta),
    then applies VanderWeele & Ding (2017) formula.
    E-value = minimum strength of association (on RR scale) that an unmeasured
    confounder would need to have with BOTH treatment and outcome to explain away
    the observed estimate.
    Also returns E-value for the confidence limit closest to null.
    """
    RR = np.exp(beta)
    CI_null_side = np.exp(beta - np.sign(beta) * 1.96 * se)  # CI limit closer to null

    def ev(rr):
        if rr >= 1:
            return rr + np.sqrt(rr * (rr - 1))
        else:
            rr_inv = 1.0 / rr
            return rr_inv + np.sqrt(rr_inv * (rr_inv - 1))

    E_point = ev(RR)
    E_ci    = ev(CI_null_side)

    return float(E_point), float(E_ci), float(RR)

# ── Compute E-values for all main estimates ───────────────────────────────────
print("="*60)
print("E-VALUES")
print("="*60)

estimates = {}

# TWFE
twfe_b = did['twfe_coef']
twfe_s = did['twfe_se']
twfe_E, twfe_E_ci, twfe_RR = evalue_from_beta(twfe_b, twfe_s)
estimates['TWFE'] = {
    'coef': twfe_b, 'se': twfe_s,
    'RR': twfe_RR, 'E_point': twfe_E, 'E_ci': twfe_E_ci
}
print(f"TWFE:       β={twfe_b:.4f}, SE={twfe_s:.4f}, RR={twfe_RR:.4f}, "
      f"E-value={twfe_E:.3f}, E-value(CI)={twfe_E_ci:.3f}")

# Sun-Abraham
sa_b = did.get('sa_att')
sa_s = did.get('sa_att_se')
if sa_b is not None and sa_s is not None:
    sa_E, sa_E_ci, sa_RR = evalue_from_beta(sa_b, sa_s)
    estimates['Sun-Abraham'] = {
        'coef': sa_b, 'se': sa_s,
        'RR': sa_RR, 'E_point': sa_E, 'E_ci': sa_E_ci
    }
    print(f"Sun-Abraham: β={sa_b:.4f}, SE={sa_s:.4f}, RR={sa_RR:.4f}, "
          f"E-value={sa_E:.3f}, E-value(CI)={sa_E_ci:.3f}")

# Double ML Lasso
dml_b = dml.get('dml_lasso_coef')
dml_s = dml.get('dml_lasso_se')
if dml_b is not None and dml_s is not None:
    dml_E, dml_E_ci, dml_RR = evalue_from_beta(dml_b, dml_s)
    estimates['DML_Lasso'] = {
        'coef': dml_b, 'se': dml_s,
        'RR': dml_RR, 'E_point': dml_E, 'E_ci': dml_E_ci
    }
    print(f"DML Lasso:  β={dml_b:.4f}, SE={dml_s:.4f}, RR={dml_RR:.4f}, "
          f"E-value={dml_E:.3f}, E-value(CI)={dml_E_ci:.3f}")

# ── E-value sensitivity figure ────────────────────────────────────────────────
# Plot: for a range of beta values, show E-value curve and mark our estimates
beta_range = np.linspace(-0.15, 0.15, 300)
evalues_curve = [evalue_from_beta(b, 0.02)[0] for b in beta_range]

fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(beta_range, evalues_curve, color='gray', linewidth=1.5, label='E-value curve (SE=0.02)')
ax.axhline(1.0, color='black', linewidth=0.8, linestyle='--')

colors = {'TWFE': 'steelblue', 'Sun-Abraham': 'darkorange', 'DML_Lasso': 'forestgreen'}
for label, est in estimates.items():
    b = est['coef']
    ev_pt = est['E_point']
    ev_ci = est['E_ci']
    col = colors.get(label, 'black')
    ax.scatter(b, ev_pt, color=col, s=80, zorder=5)
    ax.scatter(b - np.sign(b) * 1.96 * est['se'], ev_ci,
               color=col, s=40, marker='D', zorder=5)
    ax.annotate(f'{label}\nE={ev_pt:.2f}',
                xy=(b, ev_pt), xytext=(b + 0.005, ev_pt + 0.03),
                fontsize=9, color=col)

ax.set_xlabel('OLS Coefficient (log out-of-state tuition)', fontsize=12)
ax.set_ylabel('E-value', fontsize=12)
ax.set_title('E-value Sensitivity Analysis\n'
             'Minimum unmeasured confounding (RR scale) needed to explain away the estimate',
             fontsize=11)
ax.legend(fontsize=10)
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('figures/fig5_evalue_sensitivity.png', dpi=300, bbox_inches='tight')
plt.close()
print("\nSaved: figures/fig5_evalue_sensitivity.png")

# ── Oster's Delta ─────────────────────────────────────────────────────────────
print("\n" + "="*60)
print("OSTER'S DELTA")
print("="*60)

def oster_delta(beta_restricted, beta_full, r2_restricted, r2_full, r2_max=None):
    """
    Oster (2019) coefficient stability test.
    delta = (beta_restricted - beta_full) / beta_full * (r2_max - r2_full) / (r2_full - r2_restricted)
    Interpretation: |delta| > 1 means unobservables would need to be proportionally more
    important than observables to explain away the treatment effect.
    r2_max default: min(1.3 * r2_full, 1.0) per Oster (2019) recommendation.
    """
    if r2_max is None:
        r2_max = min(1.3 * r2_full, 1.0)
    if beta_full == 0:
        return np.nan, r2_max
    denom_r2 = r2_full - r2_restricted
    if abs(denom_r2) < 1e-10:
        return np.nan, r2_max
    delta = ((beta_restricted - beta_full) / beta_full) * ((r2_max - r2_full) / denom_r2)
    return float(abs(delta)), float(r2_max)

df_oster = panel.dropna(subset=['log_tuition_oos', 'post_repeal']).copy()

# Restricted model: no additional controls (just post_repeal | unit + year)
m_restricted = pf.feols(
    "log_tuition_oos ~ post_repeal | unitid + year",
    data=df_oster,
    vcov={"CRV1": "stabbr"}
)
beta_r = float(m_restricted.coef().iloc[0])
r2_r   = float(m_restricted._r2_within)  # within R²
print(f"Restricted model: β={beta_r:.4f}, within R²={r2_r:.4f}")

# Full model: add income + sector controls
df_oster['sector_f'] = df_oster['sector'].astype(str)

m_full = pf.feols(
    "log_tuition_oos ~ post_repeal + income_rel_natl + i(sector_f) | unitid + year",
    data=df_oster,
    vcov={"CRV1": "stabbr"}
)
beta_f = float(m_full.coef().get('post_repeal', beta_r))
r2_f   = float(m_full._r2_within)
print(f"Full model:       β={beta_f:.4f}, within R²={r2_f:.4f}")
print(m_full.summary())

# Oster's delta at r2_max = min(1.3*r2_full, 1.0)
delta_oster, r2_max_used = oster_delta(beta_r, beta_f, r2_r, r2_f)
# Also compute at r2_max = 0.9 (conservative)
delta_09, _ = oster_delta(beta_r, beta_f, r2_r, r2_f, r2_max=0.9)
print(f"\nOster's delta (r2_max = {r2_max_used:.3f}): {delta_oster:.3f}")
print(f"Oster's delta (r2_max = 0.90):          {delta_09:.3f}")
print("Interpretation: |delta| > 1 → favorable (unobservables need to exceed observables)")

# ── Coefficient Stability Plot ────────────────────────────────────────────────
print("\n" + "="*60)
print("COEFFICIENT STABILITY PLOT")
print("="*60)

df_stab = panel.dropna(subset=['log_tuition_oos', 'post_repeal']).copy()
df_stab['sector_f'] = df_stab['sector'].astype(str)
df_stab['year_f']   = df_stab['year'].astype(str)

# Create region variable from stabbr
northeast = ['ME','NH','VT','MA','RI','CT','NY','NJ','PA']
midwest   = ['OH','IN','IL','MI','WI','MN','IA','MO','ND','SD','NE','KS']
south     = ['DE','MD','VA','WV','NC','SC','GA','FL','KY','TN','AL','MS','AR','LA','OK','TX','DC']
west      = ['MT','ID','WY','CO','NM','AZ','UT','NV','WA','OR','CA','AK','HI']
def get_region(s):
    if s in northeast: return 'NE'
    if s in midwest:   return 'MW'
    if s in south:     return 'SO'
    if s in west:      return 'WE'
    return 'OT'

df_stab['region'] = df_stab['stabbr'].apply(get_region)
df_stab['region_f'] = df_stab['region'].astype(str)

specs = [
    ("(1) TWFE baseline",
     "log_tuition_oos ~ post_repeal | unitid + year"),
    ("(2) + state income",
     "log_tuition_oos ~ post_repeal + income_rel_natl | unitid + year"),
    ("(3) + sector x year FE",
     "log_tuition_oos ~ post_repeal | unitid + year + sector_f^year_f"),
    ("(4) + region x year FE",
     "log_tuition_oos ~ post_repeal | unitid + year + region_f^year_f"),
]

stab_results = []
for label, formula in specs:
    try:
        m = pf.feols(formula, data=df_stab, vcov={"CRV1": "stabbr"})
        c = float(m.coef().get('post_repeal', np.nan))
        s = float(m.se().get('post_repeal', np.nan))
        stab_results.append({'spec': label, 'coef': c, 'se': s,
                              'ci_lo': c - 1.96*s, 'ci_hi': c + 1.96*s})
        print(f"{label}: β={c:.4f}, SE={s:.4f}")
    except Exception as e:
        print(f"{label}: FAILED — {e}")
        stab_results.append({'spec': label, 'coef': np.nan, 'se': np.nan,
                              'ci_lo': np.nan, 'ci_hi': np.nan})

stab_df = pd.DataFrame(stab_results)
stab_df.to_csv('tables/table_coefficient_stability.csv', index=False)
print("Saved: tables/table_coefficient_stability.csv")

# Plot coefficient stability
fig, ax = plt.subplots(figsize=(9, 5))
n_specs = len(stab_df)
y_pos = range(n_specs)

for i, row in stab_df.iterrows():
    if not np.isnan(row['coef']):
        ax.errorbar(row['coef'], i,
                    xerr=[[row['coef'] - row['ci_lo']], [row['ci_hi'] - row['coef']]],
                    fmt='o', color='steelblue', capsize=5, linewidth=2, markersize=8)
    else:
        ax.scatter(0, i, marker='x', color='red', s=80)

ax.axvline(0, color='black', linewidth=0.8, linestyle='--')
ax.set_yticks(list(y_pos))
ax.set_yticklabels(stab_df['spec'].tolist(), fontsize=11)
ax.set_xlabel('Coefficient on post_repeal (log OOS tuition)', fontsize=12)
ax.set_title('Coefficient Stability: Adding Controls Progressively\n'
             '(95% CI, clustered SEs by state)', fontsize=11)
ax.grid(axis='x', alpha=0.3)
plt.tight_layout()
plt.savefig('figures/fig2_coefficient_stability.png', dpi=300, bbox_inches='tight')
plt.close()
print("Saved: figures/fig2_coefficient_stability.png")

# ── Compile sensitivity table ─────────────────────────────────────────────────
print("\n" + "="*60)
print("COMPILING SENSITIVITY TABLE")
print("="*60)

rows = []
for label, est in estimates.items():
    rows.append({
        'estimator': label,
        'coef': est['coef'],
        'se': est['se'],
        'RR_approx': est['RR'],
        'E_value_point': est['E_point'],
        'E_value_CI': est['E_ci'],
        'oster_delta_r2max_auto': delta_oster if label == 'TWFE' else np.nan,
        'oster_delta_r2max_09':   delta_09    if label == 'TWFE' else np.nan,
    })

sens_df = pd.DataFrame(rows)
sens_df.to_csv('tables/table_sensitivity.csv', index=False)
print("Saved: tables/table_sensitivity.csv")
print(sens_df.to_string(index=False))

# Save sensitivity results to JSON
sens_results = {
    'twfe_evalue_point': twfe_E,
    'twfe_evalue_ci':    twfe_E_ci,
    'twfe_RR':           twfe_RR,
    'oster_delta_auto':  float(delta_oster) if delta_oster is not None else None,
    'oster_delta_09':    float(delta_09)    if delta_09 is not None else None,
    'r2_restricted':     r2_r,
    'r2_full':           r2_f,
    'r2_max_used':       r2_max_used,
    'beta_restricted':   beta_r,
    'beta_full':         beta_f,
}

with open('results/sensitivity_results.json', 'w') as f:
    json.dump(sens_results, f, indent=2)
print("Saved: results/sensitivity_results.json")
print("\n--- STEP 6 COMPLETE ---")
