"""
04_tuition_analysis.py
======================
Analysis 1 & 2: Tuition growth trends by selectivity tier and estate tax era.

Produces:
  Figure 1a — Dual-axis: indexed tuition (selective vs. non-selective) + estate tax rate
  Figure 1b — Indexed tuition growth, 2001=100, four series
  Table 1   — Annualised tuition growth rates by era × tier
  Table 1b  — t-tests: selective vs. less-selective growth differentials

Uses College Board tuition series (from 03_download_ipeds_data.py).
Estate tax parameters from 01_estate_tax_params.py.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from scipy import stats

from utils import (
    set_style, save_figure, save_table, shade_estate_tax_regimes,
    cagr, TABLES_DIR
)


# ---------------------------------------------------------------------------
# Helper: load required tables (build them inline if not cached)
# ---------------------------------------------------------------------------
def load_tuition_df() -> pd.DataFrame:
    path = TABLES_DIR / "tuition_by_type_year.csv"
    if not path.exists():
        print("  tuition table not found — running 03_download_ipeds_data.py first…")
        import importlib, importlib.util
        spec = importlib.util.spec_from_file_location(
            "dl_ipeds", os.path.join(os.path.dirname(__file__), "03_download_ipeds_data.py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.main()
    return pd.read_csv(path)


def load_estate_tax_df() -> pd.DataFrame:
    path = TABLES_DIR / "estate_tax_params.csv"
    if not path.exists():
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "et_params", os.path.join(os.path.dirname(__file__), "01_estate_tax_params.py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.main()
    return pd.read_csv(path, index_col="year")


# ---------------------------------------------------------------------------
# ERA DEFINITIONS
# ---------------------------------------------------------------------------
ERAS = {
    "Pre-EGTRRA (1995–2001)":    (1995, 2001),
    "EGTRRA phase-down (2001–2009)": (2001, 2009),
    "Repeal + TRA (2010–2012)":  (2010, 2012),
    "ATRA (2013–2017)":          (2013, 2017),
    "TCJA (2018–2022)":          (2018, 2022),
}

TIERS = {
    "highly_selective":   "tuition_highly_selective",
    "less_selective":     "tuition_less_selective",
    "private_4yr_avg":    "tuition_private_4yr",
    "public_4yr_oos_avg": "tuition_public_4yr_oos",
}

TIER_LABELS = {
    "tuition_highly_selective":  "Highly Selective (Barron's Most Comp.)",
    "tuition_less_selective":    "Less Selective (Barron's Competitive)",
    "tuition_private_4yr":       "All Private 4-Year (avg.)",
    "tuition_public_4yr_oos":    "Public 4-Year OOS (avg.)",
}

COLORS = {
    "tuition_highly_selective":  "#1f77b4",
    "tuition_less_selective":    "#d62728",
    "tuition_private_4yr":       "#2ca02c",
    "tuition_public_4yr_oos":    "#ff7f0e",
}


# ---------------------------------------------------------------------------
# Figure 1a: Dual-axis indexed tuition + estate tax rate
# ---------------------------------------------------------------------------
def fig_dual_axis(df: pd.DataFrame, et_df: pd.DataFrame) -> plt.Figure:
    set_style()
    fig, ax1 = plt.subplots(figsize=(13, 6))

    # Index 2001 = 100
    base_year = 2001
    df_plot = df[df["year"] >= 2001].copy()
    for col in ["tuition_highly_selective", "tuition_less_selective",
                "tuition_private_4yr", "tuition_public_4yr_oos"]:
        base_val = df_plot.loc[df_plot["year"] == base_year, col].values
        if len(base_val) > 0 and not np.isnan(base_val[0]):
            df_plot[f"{col}_idx"] = 100.0 * df_plot[col] / base_val[0]

    shade_estate_tax_regimes(ax1)

    ax1.plot(df_plot["year"], df_plot["tuition_highly_selective_idx"],
             color=COLORS["tuition_highly_selective"], linewidth=2.5,
             marker="o", markersize=4, label="Highly Selective (index)", zorder=4)
    ax1.plot(df_plot["year"], df_plot["tuition_less_selective_idx"],
             color=COLORS["tuition_less_selective"], linewidth=2.5,
             marker="s", markersize=4, label="Less Selective (index)", zorder=4)
    ax1.plot(df_plot["year"], df_plot["tuition_private_4yr_idx"],
             color=COLORS["tuition_private_4yr"], linewidth=1.5, linestyle="--",
             marker="^", markersize=3, label="All Private 4-yr (index)", zorder=3)
    ax1.set_ylabel("Tuition Index (2001 = 100)", fontsize=11)
    ax1.set_ylim(90, 240)
    ax1.set_xlabel("Year")

    # Right axis: estate tax rate
    ax2 = ax1.twinx()
    et_plot = et_df.loc[et_df.index >= 2001].copy()
    ax2.plot(et_plot.index, et_plot["top_rate_pct"],
             color="black", linewidth=2.0, linestyle=":",
             marker="D", markersize=3, label="Fed. ET top rate (%)", zorder=5)
    ax2.set_ylabel("Federal Estate Tax Top Rate (%)", fontsize=11)
    ax2.set_ylim(0, 70)

    # Annotations
    for yr, label in [(2001, "EGTRRA"), (2010, "Repeal"), (2013, "ATRA"), (2018, "TCJA")]:
        ax1.axvline(yr, color="gray", linewidth=0.8, linestyle=":", alpha=0.8)
        ax1.text(yr + 0.1, 230, label, fontsize=8, va="top", color="gray")

    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left", fontsize=9, framealpha=0.9)
    ax1.set_title(
        "Figure 1a: Indexed Tuition Growth (2001=100) and Federal Estate Tax Rate, 2001–2022\n"
        "Shaded regions = policy eras",
        fontweight="bold"
    )
    ax1.set_xlim(2000.5, 2022.5)
    plt.tight_layout()
    return fig


# ---------------------------------------------------------------------------
# Figure 1b: Spread between tiers over time
# ---------------------------------------------------------------------------
def fig_tier_spread(df: pd.DataFrame) -> plt.Figure:
    set_style()
    fig, ax = plt.subplots(figsize=(12, 5))

    df_plot = df[df["year"] >= 2001].copy()
    df_plot["spread"] = df_plot["tuition_highly_selective"] - df_plot["tuition_less_selective"]

    shade_estate_tax_regimes(ax)
    ax.bar(df_plot["year"], df_plot["spread"], color="#1f77b4", alpha=0.7,
           label="Tuition gap: Highly Selective minus Less Selective ($)")
    ax.set_xlabel("Year")
    ax.set_ylabel("Tuition Gap ($)")
    ax.set_title("Figure 1b: Nominal Tuition Gap — Highly vs. Less Selective Institutions (2001–2022)",
                 fontweight="bold")
    ax.legend(fontsize=9)
    ax.yaxis.set_major_formatter(mticker.StrMethodFormatter("${x:,.0f}"))
    plt.tight_layout()
    return fig


# ---------------------------------------------------------------------------
# Table 1: Annualised tuition growth by era × tier
# ---------------------------------------------------------------------------
def compute_growth_table(df: pd.DataFrame) -> pd.DataFrame:
    """
    For each era × tier combination, compute:
      - start value, end value
      - n years
      - CAGR (%)
    """
    rows = []
    for era_label, (yr0, yr1) in ERAS.items():
        for tier_key, col in TIERS.items():
            sub = df[df["year"].isin([yr0, yr1])].set_index("year")
            if col not in sub.columns:
                continue
            try:
                v0 = sub.loc[yr0, col]
                v1 = sub.loc[yr1, col]
                if pd.isna(v0) or pd.isna(v1) or v0 <= 0:
                    continue
                g = cagr(v0, v1, yr1 - yr0)
                rows.append({
                    "era":       era_label,
                    "tier":      TIER_LABELS[col],
                    "year_start": yr0,
                    "year_end":   yr1,
                    "n_years":    yr1 - yr0,
                    "tuition_start": round(v0, 0),
                    "tuition_end":   round(v1, 0),
                    "cagr_pct":  round(g * 100, 2),
                })
            except (KeyError, TypeError):
                pass
    return pd.DataFrame(rows)


def compute_era_stats(df: pd.DataFrame, et_df: pd.DataFrame) -> pd.DataFrame:
    """
    For each year, compute year-over-year growth for each tier.
    Merge with estate tax rate and compute summary by era.
    """
    df2 = df.sort_values("year").copy()
    for col in TIERS.values():
        if col in df2.columns:
            df2[f"{col}_yoy"] = df2[col].pct_change() * 100

    # Merge estate tax
    df2 = df2.merge(
        et_df[["top_rate_pct", "effective_burden_5M", "high_estate_tax", "era"]].reset_index(),
        on="year", how="left"
    )
    return df2


# ---------------------------------------------------------------------------
# t-test: is selective growth higher in high-ET years?
# ---------------------------------------------------------------------------
def ttest_growth_by_et(df_yoy: pd.DataFrame) -> pd.DataFrame:
    """
    Split year-over-year growth observations into high-ET vs. low-ET years.
    Run two-sample t-test for each tier.
    """
    results = []
    high_et_years = df_yoy[df_yoy["high_estate_tax"] == True]["year"].values
    low_et_years  = df_yoy[df_yoy["high_estate_tax"] == False]["year"].values

    for col, label in TIERS.items():
        yoy_col = f"tuition_{col}_yoy" if f"tuition_{col}_yoy" not in df_yoy.columns else f"tuition_{col}_yoy"
        # Try different column name patterns
        raw_col = TIERS[col]
        yoy_col = f"{raw_col}_yoy"
        if yoy_col not in df_yoy.columns:
            continue

        high_growth = df_yoy.loc[df_yoy["year"].isin(high_et_years), yoy_col].dropna()
        low_growth  = df_yoy.loc[df_yoy["year"].isin(low_et_years), yoy_col].dropna()

        if len(high_growth) < 2 or len(low_growth) < 2:
            continue

        t_stat, p_val = stats.ttest_ind(high_growth, low_growth, equal_var=False)
        results.append({
            "tier":           TIER_LABELS[raw_col],
            "mean_growth_high_ET": round(high_growth.mean(), 2),
            "mean_growth_low_ET":  round(low_growth.mean(), 2),
            "difference":    round(high_growth.mean() - low_growth.mean(), 2),
            "n_high_ET":     len(high_growth),
            "n_low_ET":      len(low_growth),
            "t_stat":        round(t_stat, 3),
            "p_value":       round(p_val, 4),
            "significant_5pct": p_val < 0.05,
        })
    return pd.DataFrame(results)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    print("=" * 60)
    print("04_tuition_analysis.py")
    print("=" * 60)

    df   = load_tuition_df()
    et_df = load_estate_tax_df()

    print(f"  Tuition data: {len(df)} rows, years {df['year'].min()}–{df['year'].max()}")

    # Figure 1a
    print("\n  Generating Figure 1a (dual-axis)…")
    fig1a = fig_dual_axis(df, et_df)
    save_figure(fig1a, "figure1a_tuition_estate_tax")
    plt.close(fig1a)

    # Figure 1b
    print("  Generating Figure 1b (tuition spread)…")
    df_post01 = df[df["year"] >= 2001].copy()
    if "tuition_highly_selective" in df_post01.columns:
        fig1b = fig_tier_spread(df_post01)
        save_figure(fig1b, "figure1b_tuition_gap")
        plt.close(fig1b)

    # Table 1: CAGR by era × tier
    print("\n  Computing Table 1 (CAGR by era × tier)…")
    tbl1 = compute_growth_table(df)
    print(tbl1.to_string(index=False))
    save_table(tbl1, "table1_tuition_growth_by_era", index=False)

    # YoY growth merged with ET
    df_yoy = compute_era_stats(df, et_df)

    # Table 1b: t-tests
    print("\n  Running t-tests (high-ET vs. low-ET years)…")
    tbl1b = ttest_growth_by_et(df_yoy)
    print(tbl1b.to_string(index=False))
    save_table(tbl1b, "table1b_ttest_growth_by_et", index=False)

    # Summary stats
    print("\n  Key results:")
    if not tbl1.empty:
        for _, row in tbl1.iterrows():
            print(f"    {row['era'][:35]:35s} | {row['tier'][:40]:40s} | CAGR = {row['cagr_pct']:.2f}%")

    print("\nDone.")
    return tbl1, tbl1b


if __name__ == "__main__":
    main()
