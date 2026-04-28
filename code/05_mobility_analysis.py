"""
05_mobility_analysis.py
=======================
Analysis 3: Opportunity Insights — Wealthy Enrollment Share and Mobility by Tier

Uses MRC Table 2 (Chetty et al., 2017) to document:
  - Extreme concentration of top-income students at elite institutions
  - Low economic mobility rates at elite schools relative to less selective ones
  - The trade-off: high top-income share ↔ low upward mobility rates

Produces:
  Figure 2a — par_top1pc and par_top10pc by selectivity tier (bar plot)
  Figure 2b — Mobility rate (mr_kq5_pq1) by tier (scatter/bar)
  Figure 2c — Scatter: par_top1pc vs mr_kq5_pq1 at institution level
  Table 2   — Summary stats by tier: par_top1pc, par_top10pc, par_q1, mr_kq5_pq1
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns

from utils import set_style, save_figure, save_table, TABLES_DIR


# ---------------------------------------------------------------------------
# Tier definitions (OI MRC Table 2)
# ---------------------------------------------------------------------------
TIER_ORDER = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

TIER_NAMES = {
    1: "Ivy Plus",
    2: "Other Elite (top 30)",
    3: "Highly Selective Public",
    4: "Highly Selective Private",
    5: "Selective Public",
    6: "Selective Private",
    7: "Nonselective 4-yr Public",
    8: "Nonselective 4-yr Private",
    9: "Two-yr / Less selective",
    10: "For-profit",
    14: "Not in college (baseline)",
}

TIER_LABELS_SHORT = {
    1:  "Ivy+",
    2:  "Other\nElite",
    3:  "Hi-Sel\nPublic",
    4:  "Hi-Sel\nPrivate",
    5:  "Sel.\nPublic",
    6:  "Sel.\nPrivate",
    7:  "Non-sel\nPublic",
    8:  "Non-sel\nPrivate",
    9:  "2-yr",
    10: "For-\nprofit",
}


def load_mrc2() -> pd.DataFrame:
    """Load MRC Table 2 from tables/ directory."""
    path = TABLES_DIR / "mrc_table2.csv"
    if not path.exists():
        raise FileNotFoundError(
            "mrc_table2.csv not found. Run 02_download_oi_data.py first."
        )
    df = pd.read_csv(path)
    # Standardise column names to lower
    df.columns = [c.lower().strip() for c in df.columns]
    return df


def check_columns(df: pd.DataFrame, required: list) -> list:
    """Return list of required columns that are present."""
    return [c for c in required if c in df.columns]


# ---------------------------------------------------------------------------
# Table 2: Summary stats by tier
# ---------------------------------------------------------------------------
def build_tier_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    Compute mean of key variables by selectivity tier.
    """
    cols_want = ["tier", "par_top1pc", "par_top10pc", "par_q1",
                 "par_median", "mr_kq5_pq1", "kq5_cond_parq1",
                 "scorecard_netprice_2013", "sticker_price_2013", "count"]
    cols_have = check_columns(df, cols_want)

    # Filter to 4-year tiers (1–8)
    df_4yr = df[df["tier"].isin(range(1, 9))].copy() if "tier" in df.columns else df.copy()

    summary = (
        df_4yr
        .groupby("tier")[cols_have[1:]]  # exclude 'tier'
        .agg(["mean", "median", "std", "count"])
        .round(4)
    )
    summary.columns = ["_".join(c) for c in summary.columns]
    summary = summary.reset_index()

    # Add tier name
    if "tier_name" in df_4yr.columns:
        tier_name_map = df_4yr.groupby("tier")["tier_name"].first()
        summary["tier_name"] = summary["tier"].map(tier_name_map)
    else:
        summary["tier_name"] = summary["tier"].map(TIER_NAMES)

    return summary


def build_tier_means(df: pd.DataFrame) -> pd.DataFrame:
    """Simple tier-level mean DataFrame for plotting."""
    cols_want = ["par_top1pc", "par_top10pc", "par_q1",
                 "par_median", "mr_kq5_pq1", "kq5_cond_parq1",
                 "scorecard_netprice_2013", "sticker_price_2013"]
    cols_have = check_columns(df, cols_want)

    df_4yr = df[df["tier"].isin(range(1, 9))].copy() if "tier" in df.columns else df.copy()
    means = df_4yr.groupby("tier")[cols_have].mean().reset_index()

    if "tier_name" in df_4yr.columns:
        tier_name_map = df_4yr.groupby("tier")["tier_name"].first()
        means["tier_name"] = means["tier"].map(tier_name_map)
    else:
        means["tier_name"] = means["tier"].map(TIER_NAMES)

    return means


# ---------------------------------------------------------------------------
# Figure 2a: Parent income concentration by tier
# ---------------------------------------------------------------------------
def fig_income_concentration(means: pd.DataFrame) -> plt.Figure:
    set_style()
    fig, ax = plt.subplots(figsize=(12, 6))

    tiers_plot = means[means["tier"].isin(range(1, 9))].sort_values("tier")
    x = np.arange(len(tiers_plot))
    width = 0.35

    if "par_top1pc" in tiers_plot.columns:
        bars1 = ax.bar(x - width/2, tiers_plot["par_top1pc"] * 100,
                       width, label="Share from Top 1% Income", color="#1f77b4", alpha=0.85)
    if "par_top10pc" in tiers_plot.columns:
        bars2 = ax.bar(x + width/2, tiers_plot["par_top10pc"] * 100,
                       width, label="Share from Top 10% Income", color="#aec7e8", alpha=0.85)

    # Add value labels on top-1% bars
    if "par_top1pc" in tiers_plot.columns:
        for rect in bars1:
            h = rect.get_height()
            ax.text(rect.get_x() + rect.get_width() / 2., h + 0.3,
                    f"{h:.1f}%", ha="center", va="bottom", fontsize=8)

    labels = [TIER_LABELS_SHORT.get(t, str(t)) for t in tiers_plot["tier"]]
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9)
    ax.set_ylabel("Share of Students (%)")
    ax.set_title(
        "Figure 2a: Parent Income Concentration by College Selectivity Tier\n"
        "(Chetty et al., 2017 — MRC Table 2)",
        fontweight="bold"
    )
    ax.legend(loc="upper right", fontsize=10)
    ax.yaxis.set_major_formatter(mticker.PercentFormatter(decimals=0))
    plt.tight_layout()
    return fig


# ---------------------------------------------------------------------------
# Figure 2b: Mobility rate by tier
# ---------------------------------------------------------------------------
def fig_mobility_rate(means: pd.DataFrame) -> plt.Figure:
    set_style()
    fig, ax = plt.subplots(figsize=(12, 5))

    tiers_plot = means[means["tier"].isin(range(1, 9))].sort_values("tier")
    x = np.arange(len(tiers_plot))

    color_mobility = "#d62728"
    if "mr_kq5_pq1" in tiers_plot.columns:
        bars = ax.bar(x, tiers_plot["mr_kq5_pq1"] * 100, color=color_mobility, alpha=0.8,
                      label="Mobility Rate (Bottom Q → Top Q)")
        for rect in bars:
            h = rect.get_height()
            ax.text(rect.get_x() + rect.get_width() / 2., h + 0.02,
                    f"{h:.2f}%", ha="center", va="bottom", fontsize=8)

    labels = [TIER_LABELS_SHORT.get(t, str(t)) for t in tiers_plot["tier"]]
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9)
    ax.set_ylabel("Mobility Rate (% reaching top quintile from bottom quintile)")
    ax.set_title(
        "Figure 2b: Upward Mobility Rate by Selectivity Tier\n"
        "mr_kq5_pq1 = P(top income quintile | bottom quintile parent) × enrollment share",
        fontweight="bold"
    )
    ax.legend(fontsize=10)
    plt.tight_layout()
    return fig


# ---------------------------------------------------------------------------
# Figure 2c: Scatter — top-1% share vs. mobility rate
# ---------------------------------------------------------------------------
def fig_scatter_rich_vs_mobility(df: pd.DataFrame) -> plt.Figure:
    set_style()
    fig, ax = plt.subplots(figsize=(9, 6))

    df_4yr = df[df["tier"].isin(range(1, 9))].copy() if "tier" in df.columns else df.copy()

    if "par_top1pc" not in df_4yr.columns or "mr_kq5_pq1" not in df_4yr.columns:
        ax.text(0.5, 0.5, "Required columns missing", transform=ax.transAxes, ha="center")
        return fig

    # Drop missing
    sub = df_4yr[["par_top1pc", "mr_kq5_pq1", "tier"]].dropna()

    palette = {t: plt.cm.tab10(i) for i, t in enumerate(sorted(sub["tier"].unique()))}
    for tier_val, grp in sub.groupby("tier"):
        ax.scatter(grp["par_top1pc"] * 100, grp["mr_kq5_pq1"] * 100,
                   color=palette[tier_val], alpha=0.5, s=20,
                   label=TIER_NAMES.get(tier_val, f"Tier {tier_val}"))

    # Trend line
    x = sub["par_top1pc"].values * 100
    y = sub["mr_kq5_pq1"].values * 100
    mask = ~(np.isnan(x) | np.isnan(y))
    if mask.sum() > 5:
        m, b = np.polyfit(x[mask], y[mask], 1)
        xfit = np.linspace(x[mask].min(), x[mask].max(), 100)
        ax.plot(xfit, m * xfit + b, "k--", linewidth=1.5, label=f"OLS trend (slope={m:.2f})")

    ax.set_xlabel("Share of Students from Top 1% Income (%)")
    ax.set_ylabel("Mobility Rate (% reaching top quintile)")
    ax.set_title("Figure 2c: Top-1% Enrollment Share vs. Mobility Rate\nBy Institution", fontweight="bold")
    ax.legend(loc="upper right", fontsize=8, markerscale=1.5)
    plt.tight_layout()
    return fig


# ---------------------------------------------------------------------------
# Flagship Table 2 (formatted for paper)
# ---------------------------------------------------------------------------
def build_paper_table2(means: pd.DataFrame) -> pd.DataFrame:
    """
    Concise version of tier summary for the paper.
    """
    cols_select = {
        "tier":                  "Tier",
        "tier_name":             "Institution Type",
        "par_top1pc":            "Top 1% Share",
        "par_top10pc":           "Top 10% Share",
        "par_q1":                "Bottom Quintile Share",
        "mr_kq5_pq1":            "Mobility Rate",
        "scorecard_netprice_2013": "Net Price 2013 ($)",
        "sticker_price_2013":    "Sticker Price 2013 ($)",
    }
    avail = {k: v for k, v in cols_select.items() if k in means.columns}
    tbl = means[list(avail.keys())].rename(columns=avail)

    # Format percentages
    for col in ["Top 1% Share", "Top 10% Share", "Bottom Quintile Share", "Mobility Rate"]:
        if col in tbl.columns:
            tbl[col] = (tbl[col] * 100).round(2)

    return tbl.sort_values("Tier")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    print("=" * 60)
    print("05_mobility_analysis.py")
    print("=" * 60)

    try:
        df = load_mrc2()
    except FileNotFoundError as e:
        print(f"  ERROR: {e}")
        print("  Running 02_download_oi_data.py first…")
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "dl_oi", os.path.join(os.path.dirname(__file__), "02_download_oi_data.py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.main()
        df = load_mrc2()

    print(f"  Loaded MRC Table 2: {len(df):,} institutions")
    print(f"  Columns: {list(df.columns[:12])} …")

    if "tier" not in df.columns:
        print("  WARNING: 'tier' column not found — attempting to proceed with available data")

    # Build summaries
    summary_full = build_tier_summary(df)
    means        = build_tier_means(df)
    tbl2         = build_paper_table2(means)

    print("\n  Table 2 — Key variables by tier:")
    print(tbl2.to_string(index=False))

    save_table(summary_full, "table2_mobility_full_summary")
    save_table(tbl2,         "table2_mobility_paper")

    # Figures
    print("\n  Generating Figure 2a…")
    fig2a = fig_income_concentration(means)
    save_figure(fig2a, "figure2a_income_concentration_by_tier")
    plt.close(fig2a)

    print("  Generating Figure 2b…")
    fig2b = fig_mobility_rate(means)
    save_figure(fig2b, "figure2b_mobility_rate_by_tier")
    plt.close(fig2b)

    print("  Generating Figure 2c…")
    fig2c = fig_scatter_rich_vs_mobility(df)
    save_figure(fig2c, "figure2c_scatter_rich_vs_mobility")
    plt.close(fig2c)

    # Print headline numbers
    if "par_top1pc" in means.columns and "tier" in means.columns:
        tier1_row = means[means["tier"] == 1]
        if len(tier1_row) > 0:
            top1pc_ivyplus = tier1_row["par_top1pc"].values[0]
            print(f"\n  Ivy Plus: {top1pc_ivyplus*100:.1f}% of students from top-1% income families")
        tier7_row = means[means["tier"] == 7]
        if len(tier7_row) > 0:
            top1pc_nonsel = tier7_row["par_top1pc"].values[0]
            print(f"  Non-selective public: {top1pc_nonsel*100:.1f}% from top-1% income families")

    print("\nDone.")
    return tbl2, means


if __name__ == "__main__":
    main()
