"""
05_placebo_tests.py
Placebo / falsification tests:
  Type 1 – Fake repeal timing (shift ±2, ±4 years)
  Type 2 – Fake treatment states (permutation test, 200 reps)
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

np.random.seed(42)

# ── Load data and TWFE results ─────────────────────────────────────────────────
panel = pd.read_parquet('data/processed/analysis_panel.parquet')
panel['unitid'] = panel['unitid'].astype(str)
panel['year']   = panel['year'].astype(int)
panel['stabbr'] = panel['stabbr'].astype(str)

with open('results/did_results.json') as f:
    did_results = json.load(f)

actual_coef = did_results['twfe_coef']
print(f"Actual TWFE coefficient: {actual_coef:.4f}")

REPEAL_YEAR_MAP = {'OH': 2013, 'NC': 2013, 'IN': 2013, 'TN': 2016, 'NJ': 2018, 'DE': 2018}
TREATED_STATES = set(REPEAL_YEAR_MAP.keys())

# ── Type 1: Fake Repeal Timing ────────────────────────────────────────────────
print("\n" + "="*60)
print("PLACEBO TYPE 1: Fake Repeal Timing (±2, ±4 years)")
print("="*60)

YEAR_MIN = int(panel['year'].min())
YEAR_MAX = int(panel['year'].max())

placebo_offsets = [-4, -2, +2, +4]
placebo_results = []

for offset in placebo_offsets:
    fake_repeal_years = {k: v + offset for k, v in REPEAL_YEAR_MAP.items()}
    print(f"\nOffset {offset:+d}: {fake_repeal_years}")

    panel_fake = panel.copy()
    panel_fake['repeal_year_fake'] = panel_fake['stabbr'].map(fake_repeal_years)

    panel_fake['post_repeal_fake'] = (
        panel_fake['stabbr'].isin(TREATED_STATES) &
        (panel_fake['year'] >= panel_fake['repeal_year_fake'].fillna(9999))
    ).astype(float)

    df_fake = panel_fake.dropna(subset=['log_tuition_oos']).copy()
    n_post = df_fake['post_repeal_fake'].sum()
    print(f"  post_repeal_fake = 1: {int(n_post)} obs")

    try:
        m = pf.feols(
            "log_tuition_oos ~ post_repeal_fake | unitid + year",
            data=df_fake,
            vcov={"CRV1": "stabbr"}
        )
        c = float(m.coef().iloc[0])
        s = float(m.se().iloc[0])
        t = float(m.tstat().iloc[0])
        p = float(m.pvalue().iloc[0])
        print(f"  β={c:.4f}, SE={s:.4f}, t={t:.3f}, p={p:.3f}")
        placebo_results.append({
            'offset': offset,
            'coef': c, 'se': s, 'tstat': t, 'pval': p
        })
    except Exception as e:
        print(f"  FAILED: {e}")
        placebo_results.append({
            'offset': offset,
            'coef': np.nan, 'se': np.nan, 'tstat': np.nan, 'pval': np.nan,
            'error': str(e)
        })

placebo_df = pd.DataFrame(placebo_results)
placebo_df.to_csv('tables/table_placebo_timing.csv', index=False)
print("\nFake-timing placebo results:")
print(placebo_df.to_string(index=False))
print("Saved: tables/table_placebo_timing.csv")

# ── Type 2: Permutation Test (Fake Treatment States) ─────────────────────────
print("\n" + "="*60)
print("PLACEBO TYPE 2: Permutation Test (200 permutations)")
print("="*60)

never_treated_states = panel[panel['ever_treated'] == 0]['stabbr'].unique()
print(f"Never-treated states available for permutation: {len(never_treated_states)}")

# The repeal structure: 3 states in 2013, 1 in 2016, 2 in 2018
FAKE_REPEAL_STRUCTURE = [2013, 2013, 2013, 2016, 2018, 2018]
N_PERMUTATIONS = 200  # Standard would be 1000+; 200 is computationally feasible
fake_coefs = []
n_success = 0

print(f"Running {N_PERMUTATIONS} permutations (standard for publication: 1000+)...")

for perm in range(N_PERMUTATIONS):
    # Randomly draw 6 never-treated states
    if len(never_treated_states) < 6:
        print("  Not enough never-treated states for permutation test.")
        break

    fake_states = np.random.choice(never_treated_states, size=6, replace=False)
    fake_repeal_map = dict(zip(fake_states, FAKE_REPEAL_STRUCTURE))

    panel_perm = panel[panel['stabbr'].isin(never_treated_states)].copy()
    panel_perm['repeal_year_perm'] = panel_perm['stabbr'].map(fake_repeal_map)
    panel_perm['post_repeal_perm'] = (
        panel_perm['stabbr'].isin(fake_states) &
        (panel_perm['year'] >= panel_perm['repeal_year_perm'].fillna(9999))
    ).astype(float)

    df_perm = panel_perm.dropna(subset=['log_tuition_oos']).copy()

    try:
        m_perm = pf.feols(
            "log_tuition_oos ~ post_repeal_perm | unitid + year",
            data=df_perm,
            vcov={"CRV1": "stabbr"}
        )
        fake_coefs.append(float(m_perm.coef().iloc[0]))
        n_success += 1
    except Exception:
        fake_coefs.append(np.nan)

    if (perm + 1) % 50 == 0:
        print(f"  Completed {perm+1}/{N_PERMUTATIONS} permutations "
              f"({n_success} succeeded)")

fake_coefs_clean = [x for x in fake_coefs if not np.isnan(x)]
print(f"\nSuccessful permutations: {len(fake_coefs_clean)}/{N_PERMUTATIONS}")

if len(fake_coefs_clean) > 0:
    # Randomization inference p-value
    ri_pval = float(np.mean(np.abs(fake_coefs_clean) >= np.abs(actual_coef)))
    perm_mean = float(np.mean(fake_coefs_clean))
    perm_sd   = float(np.std(fake_coefs_clean))
    perm_pct  = float(np.mean(np.array(fake_coefs_clean) <= actual_coef))

    print(f"\nPermutation results:")
    print(f"  Actual β:         {actual_coef:.4f}")
    print(f"  Permutation mean: {perm_mean:.4f}")
    print(f"  Permutation SD:   {perm_sd:.4f}")
    print(f"  RI p-value (two-tailed): {ri_pval:.3f}")
    print(f"  Percentile rank of actual: {perm_pct:.3f}")

    # Plot
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.hist(fake_coefs_clean, bins=35, color='lightsteelblue', edgecolor='steelblue',
            alpha=0.8, label=f'Permutation estimates (n={len(fake_coefs_clean)})')
    ax.axvline(actual_coef, color='crimson', linewidth=2.5,
               label=f'Actual estimate: {actual_coef:.4f}')
    ax.axvline(-actual_coef, color='crimson', linewidth=1.5, linestyle='--',
               alpha=0.6, label=f'Mirror: {-actual_coef:.4f}')
    ax.set_xlabel('DiD Coefficient (log out-of-state tuition)', fontsize=12)
    ax.set_ylabel('Frequency', fontsize=12)
    ax.set_title(f'Permutation Test: Distribution of Placebo Estimates\n'
                 f'RI p-value = {ri_pval:.3f}  (n={len(fake_coefs_clean)} permutations)',
                 fontsize=12)
    ax.legend(fontsize=10)
    ax.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig('figures/fig3_permutation_test.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Saved: figures/fig3_permutation_test.png")

    pd.DataFrame({
        'actual_coef': [actual_coef],
        'ri_pval': [ri_pval],
        'perm_mean': [perm_mean],
        'perm_sd': [perm_sd],
        'n_permutations': [len(fake_coefs_clean)]
    }).to_csv('tables/table_permutation_test.csv', index=False)
    print("Saved: tables/table_permutation_test.csv")

    # Save permutation distribution
    pd.DataFrame({'perm_coef': fake_coefs_clean}).to_csv(
        'tables/table_permutation_distribution.csv', index=False)

    # Update results JSON
    perm_results = {
        'ri_pval': ri_pval,
        'perm_mean': perm_mean,
        'perm_sd': perm_sd,
        'n_permutations_success': len(fake_coefs_clean)
    }
    with open('results/permutation_results.json', 'w') as f:
        json.dump(perm_results, f, indent=2)
    print("Saved: results/permutation_results.json")
else:
    print("No successful permutations — cannot compute RI p-value.")
    ri_pval = np.nan

print("\n--- STEP 5 COMPLETE ---")
