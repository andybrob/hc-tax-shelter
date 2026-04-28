"""
06_main_regression.py
=====================
Analysis 4, 5, 6: Main regressions and tax-shelter ratio estimation.

Analysis 4 — OLS: log(tuition) ~ wealthy_share + controls (Table 3)
  Using OI cross-sectional data merged with sticker/net price.

Analysis 5 — OLS: wealthy_share ~ state_estate_tax_burden + controls (Table 4)
  Cross-state variation exploiting state-level estate tax differences.
  Also: time-series OLS using federal ET rate (1-year lag).

Analysis 6 — Tax Shelter Ratio Θ simulation (Table 5 + Figure 3)
  Θ = (1-γ)(1+τ_e) / (γ × p)
  Shows how human capital investment responds to τ_e.

Produces:
  Table 3 — OLS: tuition on wealthy enrollment
  Table 4 — OLS: wealthy enrollment on estate tax burden
  Table 5 — Tax shelter ratio by τ_e and γ
  Figure 3a — Event-study style: federal ET rate vs. par_top1pc (time series)
  Figure 3b — Tax shelter ratio sensitivity plot
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import statsmodels.api as sm
from scipy.stats import pearsonr

from utils import (
    set_style, save_figure, save_table, shade_estate_tax_regimes,
    ols_summary_to_df, TABLES_DIR
)


# ---------------------------------------------------------------------------
# Load data helpers
# ---------------------------------------------------------------------------
def load_mrc2() -> pd.DataFrame:
    path = TABLES_DIR / "mrc_table2.csv"
    if not path.exists():
        raise FileNotFoundError("mrc_table2.csv not found — run 02_download_oi_data.py")
    df = pd.read_csv(path)
    df.columns = [c.lower().strip() for c in df.columns]
    return df


def load_mrc10() -> pd.DataFrame:
    path = TABLES_DIR / "mrc_table10.csv"
    if not path.exists():
        raise FileNotFoundError("mrc_table10.csv not found — run 02_download_oi_data.py")
    df = pd.read_csv(path)
    df.columns = [c.lower().strip() for c in df.columns]
    return df


def load_estate_tax() -> pd.DataFrame:
    path = TABLES_DIR / "estate_tax_params.csv"
    if not path.exists():
        raise FileNotFoundError("estate_tax_params.csv — run 01_estate_tax_params.py")
    return pd.read_csv(path, index_col="year")


def load_state_et() -> pd.DataFrame:
    path = TABLES_DIR / "state_estate_taxes_2022.csv"
    if not path.exists():
        raise FileNotFoundError("state_estate_taxes_2022.csv — run 01_estate_tax_params.py")
    return pd.read_csv(path)


# ---------------------------------------------------------------------------
# Analysis 4: OLS log(tuition) ~ wealthy_share
# ---------------------------------------------------------------------------
def analysis4_tuition_on_wealthy(df_mrc2: pd.DataFrame) -> dict:
    """
    OLS: log(sticker_price_2013) ~ par_top1pc + par_q1 + log(enrollment) + tier FE

    Uses MRC Table 10 (institutional characteristics) merged with MRC Table 2
    (income distribution). Outcome: log sticker price in 2013.
    Also runs a secondary regression with k_q5 (earnings outcomes) as outcome.

    Returns dict with result object and coefficient DataFrame.
    """
    print("\n--- Analysis 4: OLS outcome ~ wealthy_share (MRC Table 2) ---")

    # ------------------------------------------------------------------
    # Primary: log(sticker_price_2013) ~ par_top1pc + par_q1 + controls
    # ------------------------------------------------------------------
    price_col = None
    for c in ["sticker_price_2013", "scorecard_netprice_2013"]:
        if c in df_mrc2.columns:
            price_col = c
            break

    # Secondary quality proxy if price unavailable
    outcome_col = price_col
    use_log_price = True
    if price_col is None:
        for c in ["k_q5", "kq5_cond_parq1", "k_top10pc"]:
            if c in df_mrc2.columns:
                outcome_col = c
                use_log_price = False
                break
    if outcome_col is None:
        print("  No usable outcome column found — skipping Analysis 4")
        return {}

    sample = df_mrc2.copy()

    # Enrollment: prefer ipeds_enrollment_2013 then count
    enroll_col = None
    for c in ["ipeds_enrollment_2013", "count"]:
        if c in sample.columns:
            enroll_col = c
            break

    needed = ["par_top1pc", outcome_col]
    sample = sample.dropna(subset=needed).copy()
    if use_log_price:
        sample = sample[sample[outcome_col] > 0].copy()
        sample["log_price"] = np.log(sample[outcome_col])
        dep_var = "log_price"
        dep_label = f"log({price_col})"
    else:
        dep_var = outcome_col
        dep_label = outcome_col

    if enroll_col:
        sample["log_count"] = np.log(sample[enroll_col].fillna(1).clip(lower=1))
    else:
        sample["log_count"] = 0.0

    print(f"\n  Regression 4a: {dep_label} ~ par_top1pc + par_q1 + log_enrollment + tier FE")

    X_cols = ["par_top1pc"]
    if "par_q1" in sample.columns:
        X_cols.append("par_q1")
    X_cols.append("log_count")

    if "tier" in sample.columns:
        tier_dummies = pd.get_dummies(sample["tier"].fillna(0).astype(int).astype(str),
                                      prefix="tier", drop_first=True).astype(float)
        X = pd.concat([sample[X_cols].astype(float), tier_dummies], axis=1)
    else:
        X = sample[X_cols].astype(float).copy()

    X = sm.add_constant(X.astype(float))
    y = sample[dep_var].astype(float)
    mask = np.isfinite(X.values).all(axis=1) & np.isfinite(y.values)
    X4a, y4a = X[mask], y[mask]
    print(f"  Sample: {len(y4a)} institutions")
    result4a = sm.OLS(y4a, X4a).fit(cov_type="HC3")
    print(result4a.summary())

    # Tier-level summary regression
    print(f"\n  Regression 4b: {dep_label} ~ par_top1pc (tier-level means)")
    tier_means = sample.groupby("tier")[["par_top1pc", "par_q1", dep_var]].mean().reset_index()
    tier_means = tier_means.dropna()
    result4b = None
    if len(tier_means) >= 4:
        X4b = sm.add_constant(tier_means[["par_top1pc"]].astype(float))
        y4b = tier_means[dep_var].astype(float)
        result4b = sm.OLS(y4b, X4b).fit()
        print(f"  Tier-level sample: {len(y4b)} tiers")
        print(result4b.summary())

    coef_df = ols_summary_to_df(result4a)
    return {
        "result":    result4a,
        "result4b":  result4b,
        "coef_df":   coef_df,
        "outcome":   dep_label,
        "n":         int(result4a.nobs),
        "r2":        result4a.rsquared,
    }


# ---------------------------------------------------------------------------
# Analysis 5a: OLS wealthy_share ~ state estate tax burden
# ---------------------------------------------------------------------------
def analysis5a_cross_state(df_mrc2: pd.DataFrame, df_state_et: pd.DataFrame) -> dict:
    """
    Cross-sectional OLS: par_top1pc ~ has_estate_tax + tier dummies + log(count)

    State-level estate tax is matched to institutions' states.
    MRC Table 2 must have a state identifier column.
    """
    print("\n--- Analysis 5a: OLS par_top1pc ~ state ET burden (cross-section) ---")

    # Identify state column
    state_col = None
    for c in ["state", "stateabbrv", "state_abbr"]:
        if c in df_mrc2.columns:
            state_col = c
            break

    if state_col is None:
        print("  No state column found in MRC Table 2 — attempting to skip state-level merge.")
        print("  Will run OLS using tier as sole regressor for par_top1pc.")
        return _analysis5a_tier_only(df_mrc2)

    # Merge
    df_et2 = df_state_et[["state", "has_estate_tax", "threshold_M", "top_rate_pct"]].copy()
    df_et2.columns = ["state_et_state", "has_estate_tax", "et_threshold_M", "et_rate_pct"]
    df_mrc2_s = df_mrc2.rename(columns={state_col: "state_et_state"})
    merged = df_mrc2_s.merge(df_et2, on="state_et_state", how="left")

    needed = ["par_top1pc", "has_estate_tax"]
    sample = merged.dropna(subset=needed).copy()
    sample["has_estate_tax"] = sample["has_estate_tax"].astype(float)
    if "count" in sample.columns:
        sample["log_count"] = np.log(sample["count"] + 1)
    else:
        sample["log_count"] = 0.0

    X_cols = ["has_estate_tax", "et_rate_pct"]
    X_cols = [c for c in X_cols if c in sample.columns]

    if "log_count" in sample.columns:
        X_cols.append("log_count")

    X = sample[X_cols].astype(float).copy()

    if "tier" in sample.columns:
        tier_dummies = pd.get_dummies(sample["tier"].fillna(0).astype(int).astype(str),
                                      prefix="tier", drop_first=True).astype(float)
        X = pd.concat([X, tier_dummies], axis=1)

    X = sm.add_constant(X.astype(float))
    y = sample["par_top1pc"].astype(float)

    mask = np.isfinite(X.values).all(axis=1) & np.isfinite(y.values)
    X, y = X[mask], y[mask]

    print(f"  Sample: {len(y)} institutions")
    result = sm.OLS(y, X).fit(cov_type="HC3")
    print(result.summary())

    coef_df = ols_summary_to_df(result)
    return {"result": result, "coef_df": coef_df, "n": int(result.nobs), "r2": result.rsquared}


def _analysis5a_tier_only(df_mrc2: pd.DataFrame) -> dict:
    """Fallback: regress par_top1pc on tier dummies when no state variable is available."""
    if "par_top1pc" not in df_mrc2.columns or "tier" not in df_mrc2.columns:
        print("  Insufficient columns — Analysis 5a skipped.")
        return {}
    sample = df_mrc2[["par_top1pc", "tier", "count"]].dropna().copy()
    sample["log_count"] = np.log(sample["count"] + 1)
    tier_dummies = pd.get_dummies(sample["tier"].astype(int).astype(str),
                                  prefix="tier", drop_first=True).astype(float)
    X = sm.add_constant(pd.concat([sample[["log_count"]].astype(float), tier_dummies], axis=1))
    y = sample["par_top1pc"].astype(float)
    mask = np.isfinite(X.values).all(axis=1) & np.isfinite(y.values)
    X, y = X[mask], y[mask]
    result = sm.OLS(y, X).fit(cov_type="HC3")
    print(result.summary())
    coef_df = ols_summary_to_df(result)
    return {"result": result, "coef_df": coef_df, "n": int(result.nobs), "r2": result.rsquared}


# ---------------------------------------------------------------------------
# Analysis 5b: Time-series OLS using federal ET rate
# ---------------------------------------------------------------------------
def analysis5b_time_series(df_mrc10: pd.DataFrame, et_df: pd.DataFrame) -> dict:
    """
    Time-series OLS using MRC Table 10 cohort data.
    Outcome: par_top1pc (or par_top10pc) at tier 1 by cohort year.
    Regressor: lagged federal ET effective burden.
    """
    print("\n--- Analysis 5b: Time-series OLS par_topX ~ lagged ET rate ---")

    df10 = df_mrc10.copy()
    print(f"  MRC10 columns: {list(df10.columns[:15])}")

    # Identify cohort column
    cohort_col = None
    for c in ["cohort", "year", "cohort_year"]:
        if c in df10.columns:
            cohort_col = c
            break

    if cohort_col is None:
        print("  No cohort column found — skipping time-series analysis.")
        return {}

    # Identify selectivity / tier column
    tier_col = None
    for c in ["tier", "tier_name", "selectivity"]:
        if c in df10.columns:
            tier_col = c
            break

    # Identify outcome column
    outcome_col = None
    for c in ["par_top1pc", "par_top10pc", "par_toppt1pc"]:
        if c in df10.columns:
            outcome_col = c
            break

    if outcome_col is None:
        print("  No income-share outcome column in MRC10 — skipping.")
        return {}

    # Filter to elite tier if available
    if tier_col is not None and tier_col == "tier":
        df_elite = df10[df10[tier_col].isin([1, 2])].copy()
        label = "Elite Tiers (1+2)"
    else:
        df_elite = df10.copy()
        label = "All"

    ts = df_elite.groupby(cohort_col)[outcome_col].mean().reset_index()
    ts.columns = ["cohort", outcome_col]
    ts = ts.merge(
        et_df[["effective_burden_5M", "top_rate_pct", "high_estate_tax"]].reset_index(),
        left_on="cohort", right_on="year", how="left"
    )
    ts = ts.dropna(subset=[outcome_col, "effective_burden_5M"])

    if len(ts) < 5:
        print(f"  Only {len(ts)} matched cohort-years — time-series OLS not run.")
        return {}

    X = sm.add_constant(ts["effective_burden_5M"])
    y = ts[outcome_col]
    result = sm.OLS(y, X).fit()
    print(f"  Sample: {len(ts)} cohort-years ({label})")
    print(result.summary())

    coef_df = ols_summary_to_df(result)
    return {"result": result, "coef_df": coef_df, "ts": ts,
            "n": int(result.nobs), "r2": result.rsquared, "outcome": outcome_col}


# ---------------------------------------------------------------------------
# Analysis 6: Tax Shelter Ratio Θ
# ---------------------------------------------------------------------------
def compute_tax_shelter_ratio(
    gamma: float,
    tau_e_values: np.ndarray,
    p: float = 1.0,
) -> np.ndarray:
    """
    Compute Tax Shelter Ratio Θ = (1-γ)(1+τ_e) / (γ × p)

    Θ > 1 means human capital investment provides a tax-shelter benefit
    (1 dollar of HC expenditure yields more than 1 dollar of after-tax bequest).

    Parameters
    ----------
    gamma   : altruism parameter (share of utility from financial bequests)
    tau_e   : estate tax rate (array)
    p       : relative price of human capital vs. financial asset (default 1)
    """
    return (1 - gamma) * (1 + tau_e_values) / (gamma * p)


def analysis6_tax_shelter(et_df: pd.DataFrame) -> pd.DataFrame:
    """
    Simulate tax shelter ratio across:
      - All tau_e in [0, 0.55]
      - gamma in {0.5, 0.6, 0.7, 0.8}
    """
    print("\n--- Analysis 6: Tax Shelter Ratio Θ ---")
    tau_e_vals = np.linspace(0, 0.55, 200)
    gamma_vals = [0.5, 0.6, 0.7, 0.8]

    rows = []
    for gamma in gamma_vals:
        theta = compute_tax_shelter_ratio(gamma, tau_e_vals, p=1.0)
        for tau_e, th in zip(tau_e_vals, theta):
            rows.append({"gamma": gamma, "tau_e": round(tau_e, 4), "theta": round(th, 4)})

    df_theta = pd.DataFrame(rows)

    # Also compute Θ at actual historical ET rates
    historical_rows = []
    for year in sorted(et_df.index):
        rate = et_df.loc[year, "top_rate_pct"] / 100.0
        for gamma in [0.6, 0.7]:
            th = compute_tax_shelter_ratio(gamma, np.array([rate]), p=1.0)[0]
            historical_rows.append({
                "year": year, "gamma": gamma, "tau_e": rate, "theta": round(th, 4)
            })
    df_hist = pd.DataFrame(historical_rows)

    print("\n  Tax Shelter Ratio at key rates (γ=0.7):")
    for rate_label, tau_e in [("55% (pre-EGTRRA)", 0.55), ("45% (EGTRRA peak)", 0.45),
                               ("40% (ATRA)", 0.40), ("0% (2010 repeal)", 0.0)]:
        th = compute_tax_shelter_ratio(0.7, np.array([tau_e]))[0]
        print(f"    τ_e = {tau_e:.0%} ({rate_label}): Θ = {th:.3f}")

    return df_theta, df_hist


def fig_tax_shelter_ratio(df_theta: pd.DataFrame) -> plt.Figure:
    """Plot Θ as function of τ_e for multiple γ values."""
    set_style()
    fig, ax = plt.subplots(figsize=(10, 6))

    colors = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728"]
    for (gamma, grp), color in zip(df_theta.groupby("gamma"), colors):
        ax.plot(grp["tau_e"] * 100, grp["theta"], linewidth=2.5,
                label=f"γ = {gamma}", color=color)

    ax.axhline(1.0, color="black", linewidth=1.2, linestyle="--",
               label="Θ = 1 (no shelter benefit)")

    # Mark key ET rates
    for rate_label, tau_e_pct in [("TCJA ~0%", 0), ("ATRA 40%", 40),
                                   ("EGTRRA 45%", 45), ("Pre-EGTRRA 55%", 55)]:
        ax.axvline(tau_e_pct, color="gray", linewidth=0.8, linestyle=":", alpha=0.7)
        ax.text(tau_e_pct + 0.5, ax.get_ylim()[1] * 0.98 if ax.get_ylim()[1] > 1 else 1.5,
                rate_label, fontsize=8, va="top", color="gray")

    ax.set_xlabel("Estate Tax Rate τ_e (%)")
    ax.set_ylabel("Tax Shelter Ratio Θ")
    ax.set_title(
        "Figure 3b: Tax Shelter Ratio Θ = (1-γ)(1+τ_e)/(γ·p)\n"
        "Θ > 1 implies human capital is a preferred vehicle for intergenerational transfer",
        fontweight="bold"
    )
    ax.legend(fontsize=10)
    plt.tight_layout()
    return fig


def fig_event_study_ts(ts_dict: dict) -> plt.Figure:
    """
    Plot time series of par_top1pc at elite schools alongside federal ET rate.
    """
    set_style()
    if not ts_dict or "ts" not in ts_dict:
        fig, ax = plt.subplots()
        ax.text(0.5, 0.5, "Time-series data unavailable", transform=ax.transAxes, ha="center")
        return fig

    ts = ts_dict["ts"]
    outcome_col = ts_dict.get("outcome", "par_top1pc")

    fig, ax1 = plt.subplots(figsize=(12, 5))
    shade_estate_tax_regimes(ax1)

    ax1.plot(ts["cohort"], ts[outcome_col] * 100, color="#1f77b4",
             linewidth=2.5, marker="o", markersize=5, label=f"{outcome_col} (%)")
    ax1.set_ylabel(f"Mean {outcome_col} at Elite Colleges (%)")

    ax2 = ax1.twinx()
    ax2.plot(ts["cohort"], ts["top_rate_pct"], color="black",
             linewidth=1.8, linestyle=":", marker="D", markersize=3,
             label="Federal ET top rate (%)")
    ax2.set_ylabel("Federal Estate Tax Top Rate (%)")

    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc="lower left", fontsize=9)

    ax1.set_title(
        f"Figure 3a: Elite College Top-Income Enrollment Share vs. Federal Estate Tax Rate\n"
        f"(Cohort trend — {outcome_col})",
        fontweight="bold"
    )
    ax1.set_xlabel("Student Cohort")
    plt.tight_layout()
    return fig


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    print("=" * 60)
    print("06_main_regression.py")
    print("=" * 60)

    # Load data
    try:
        df_mrc2 = load_mrc2()
    except FileNotFoundError as e:
        print(f"  Cannot load mrc_table2: {e}")
        df_mrc2 = None

    try:
        df_mrc10 = load_mrc10()
    except FileNotFoundError as e:
        print(f"  Cannot load mrc_table10: {e}")
        df_mrc10 = None

    et_df       = load_estate_tax()
    df_state_et = load_state_et()

    # --- Analysis 4 ---
    # Prefer mrc_table10 for Analysis 4 since it has sticker_price_2013
    res4 = {}
    df_for_a4 = df_mrc10 if df_mrc10 is not None else df_mrc2
    if df_for_a4 is not None:
        # Merge mrc2 income-share columns into mrc10 for analysis 4
        if df_mrc10 is not None and df_mrc2 is not None:
            merge_cols = ["super_opeid"] + [c for c in ["par_top1pc", "par_q1", "par_top10pc",
                          "mr_kq5_pq1", "k_q5"] if c in df_mrc2.columns and c not in df_mrc10.columns]
            if len(merge_cols) > 1:
                df_for_a4 = df_mrc10.merge(df_mrc2[merge_cols], on="super_opeid", how="left")
        res4 = analysis4_tuition_on_wealthy(df_for_a4)
        if res4.get("coef_df") is not None:
            save_table(res4["coef_df"], "table3_ols_tuition_on_wealthy")

    # --- Analysis 5a ---
    res5a = {}
    if df_mrc2 is not None:
        res5a = analysis5a_cross_state(df_mrc2, df_state_et)
        if res5a.get("coef_df") is not None:
            save_table(res5a["coef_df"], "table4_ols_wealthy_on_state_et")

    # --- Analysis 5b ---
    res5b = {}
    if df_mrc10 is not None:
        res5b = analysis5b_time_series(df_mrc10, et_df)
        if res5b.get("coef_df") is not None:
            save_table(res5b["coef_df"], "table4b_ols_timeseries_et")

    # --- Analysis 6 ---
    df_theta, df_hist = analysis6_tax_shelter(et_df)
    save_table(df_theta, "table5_tax_shelter_ratio")
    save_table(df_hist,  "table5b_tax_shelter_historical")

    # --- Figures ---
    print("\n  Generating Figure 3a (event study / time series)…")
    fig3a = fig_event_study_ts(res5b)
    save_figure(fig3a, "figure3a_event_study_ts")
    plt.close(fig3a)

    print("  Generating Figure 3b (tax shelter ratio)…")
    fig3b = fig_tax_shelter_ratio(df_theta)
    save_figure(fig3b, "figure3b_tax_shelter_ratio")
    plt.close(fig3b)

    # Print summary
    print("\n  Key regression results:")
    if res4.get("result"):
        r = res4["result"]
        outcome = res4.get("outcome", "outcome")
        print(f"  Table 3: {outcome} ~ par_top1pc: n={int(r.nobs)}, R²={r.rsquared:.3f}")
        if "par_top1pc" in r.params:
            print(f"    β(par_top1pc) = {r.params['par_top1pc']:.4f}  "
                  f"[t={r.tvalues['par_top1pc']:.2f}, p={r.pvalues['par_top1pc']:.4f}]")
    if res5a.get("result"):
        r = res5a["result"]
        print(f"  Table 4: par_top1pc ~ state ET: n={int(r.nobs)}, R²={r.rsquared:.3f}")
        if "has_estate_tax" in r.params:
            print(f"    β(has_estate_tax) = {r.params['has_estate_tax']:.4f}  "
                  f"[t={r.tvalues['has_estate_tax']:.2f}, p={r.pvalues['has_estate_tax']:.4f}]")
    if res5b.get("result"):
        r = res5b["result"]
        print(f"  Table 4b: time-series par_topX ~ ET_burden: n={int(r.nobs)}, R²={r.rsquared:.3f}")
        if "effective_burden_5M" in r.params:
            print(f"    β(ET_burden) = {r.params['effective_burden_5M']:.4f}  "
                  f"[t={r.tvalues['effective_burden_5M']:.2f}, p={r.pvalues['effective_burden_5M']:.4f}]")

    print("\nDone.")
    return res4, res5a, res5b, df_theta


if __name__ == "__main__":
    main()
