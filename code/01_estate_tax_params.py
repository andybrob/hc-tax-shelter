"""
01_estate_tax_params.py
=======================
Builds the federal estate tax parameter table (1995–2022) and computes
derived policy variables used throughout the paper:
  - top marginal rate (tau_e)
  - exemption level (millions, nominal)
  - effective burden on a $5M estate
  - "high estate tax" indicator
  - era labels for shading

Also builds state estate tax cross-section for 2022 (used in Analysis 5).

Outputs
-------
tables/estate_tax_params.csv
tables/state_estate_taxes_2022.csv
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

from utils import set_style, save_figure, save_table, shade_estate_tax_regimes


# ---------------------------------------------------------------------------
# 1.  Federal estate tax parameters (historical facts)
# ---------------------------------------------------------------------------
# Source: IRS, EGTRRA 2001, ATRA 2012, TCJA 2017; widely cited in public-finance literature.
_FEDERAL_PARAMS = {
    # year: (top_rate_pct, exemption_millions)
    1995: (55, 0.600),
    1996: (55, 0.600),
    1997: (55, 0.600),
    1998: (55, 0.625),
    1999: (55, 0.650),
    2000: (55, 0.675),
    2001: (55, 0.675),   # EGTRRA enacted (phased in after this)
    2002: (50, 1.000),
    2003: (49, 1.000),
    2004: (48, 1.500),
    2005: (47, 1.500),
    2006: (46, 2.000),
    2007: (45, 2.000),
    2008: (45, 2.000),
    2009: (45, 3.500),
    2010: ( 0, float("inf")),  # one-year repeal under EGTRRA
    2011: (35, 5.000),         # TRA 2010 restored with higher exemption
    2012: (35, 5.120),
    2013: (40, 5.250),         # ATRA 2012 permanently set 40% / $5M+indexed
    2014: (40, 5.340),
    2015: (40, 5.430),
    2016: (40, 5.450),
    2017: (40, 5.490),
    2018: (40, 11.180),        # TCJA doubled exemption
    2019: (40, 11.400),
    2020: (40, 11.580),
    2021: (40, 11.700),
    2022: (40, 12.060),
}


def build_federal_table() -> pd.DataFrame:
    """
    Construct the federal estate tax parameter DataFrame.

    Returns
    -------
    pd.DataFrame with columns:
        year, top_rate_pct, exemption_M, effective_burden_5M,
        effective_burden_10M, high_estate_tax, era
    """
    rows = []
    for year in sorted(_FEDERAL_PARAMS):
        rate_pct, exempt_M = _FEDERAL_PARAMS[year]
        rate = rate_pct / 100.0

        # Effective burden: tax paid / gross estate, for a $5M estate
        if np.isinf(exempt_M):
            eff_5M = 0.0
        else:
            taxable_5M = max(0.0, 5.0 - exempt_M)
            eff_5M = rate * taxable_5M / 5.0

        # Same for a $10M estate
        if np.isinf(exempt_M):
            eff_10M = 0.0
        else:
            taxable_10M = max(0.0, 10.0 - exempt_M)
            eff_10M = rate * taxable_10M / 10.0

        # "High estate tax" era definition:
        # Effective burden on $5M estate > 20%
        high_et = eff_5M > 0.20

        # Era label for the paper
        if year <= 2001:
            era = "Pre-EGTRRA (55%)"
        elif year <= 2009:
            era = "EGTRRA phase-down"
        elif year == 2010:
            era = "Repeal (2010)"
        elif year <= 2012:
            era = "TRA 2010 transition"
        elif year <= 2017:
            era = "ATRA (40%)"
        else:
            era = "TCJA (doubled exempt.)"

        rows.append({
            "year":              year,
            "top_rate_pct":      rate_pct,
            "exemption_M":       exempt_M if not np.isinf(exempt_M) else 999.0,
            "effective_burden_5M":  round(eff_5M, 4),
            "effective_burden_10M": round(eff_10M, 4),
            "high_estate_tax":   high_et,
            "era":               era,
        })

    df = pd.DataFrame(rows).set_index("year")
    return df


# ---------------------------------------------------------------------------
# 2.  State estate tax data (2022 cross-section)
# ---------------------------------------------------------------------------
# Sources: Tax Foundation, state revenue department publications.
_STATE_ET_2022 = {
    "WA": {"threshold_M": 2.193, "top_rate_pct": 20},
    "OR": {"threshold_M": 1.000, "top_rate_pct": 16},
    "MN": {"threshold_M": 3.000, "top_rate_pct": 16},
    "IL": {"threshold_M": 4.000, "top_rate_pct": 16},
    "MD": {"threshold_M": 5.000, "top_rate_pct": 16},
    "DC": {"threshold_M": 4.000, "top_rate_pct": 16},
    "MA": {"threshold_M": 1.000, "top_rate_pct": 16},
    "CT": {"threshold_M": 9.100, "top_rate_pct": 12},
    "NY": {"threshold_M": 6.110, "top_rate_pct": 16},
    "ME": {"threshold_M": 6.010, "top_rate_pct": 12},
    "VT": {"threshold_M": 5.000, "top_rate_pct": 16},
    "RI": {"threshold_M": 1.648, "top_rate_pct": 16},
    "HI": {"threshold_M": 5.490, "top_rate_pct": 20},
}

# States that had estate taxes in 2001 but repealed them (reference set)
_STATE_ET_REPEALED = {
    "NC": 2013,
    "OH": 2013,
    "TN": 2016,
    "DE": 2018,
    "NJ": 2018,  # NJ repealed its estate tax (kept inheritance tax)
    "IN": 2013,
}


def build_state_table() -> pd.DataFrame:
    """Build a tidy DataFrame of state estate taxes for 2022."""
    rows = []
    for state, info in _STATE_ET_2022.items():
        rows.append({
            "state":          state,
            "has_estate_tax": True,
            "threshold_M":    info["threshold_M"],
            "top_rate_pct":   info["top_rate_pct"],
            "year":           2022,
        })
    df_et = pd.DataFrame(rows)

    # States with no state estate tax in 2022 are the control group
    all_states = [
        "AL","AK","AZ","AR","CA","CO","FL","GA","ID","IN","IA","KS",
        "KY","LA","MI","MS","MO","MT","NE","NV","NH","NM","NC","ND",
        "OH","OK","PA","SC","SD","TN","TX","UT","VA","WV","WI","WY",
    ]
    rows_no_et = []
    for st in all_states:
        rows_no_et.append({
            "state":          st,
            "has_estate_tax": False,
            "threshold_M":    np.nan,
            "top_rate_pct":   0,
            "year":           2022,
        })
    df_no_et = pd.DataFrame(rows_no_et)
    return pd.concat([df_et, df_no_et], ignore_index=True)


# ---------------------------------------------------------------------------
# 3.  Visualisation: estate tax rate timeline
# ---------------------------------------------------------------------------
def plot_estate_tax_timeline(df: pd.DataFrame) -> plt.Figure:
    """
    Plot federal estate tax top rate and exemption level over time.
    Shade policy eras.
    """
    set_style()
    fig, ax1 = plt.subplots(figsize=(12, 5))

    years = df.index.values
    ax1.plot(years, df["top_rate_pct"], color="#1f77b4", linewidth=2.5,
             marker="o", markersize=4, label="Top marginal rate (%)", zorder=3)
    ax1.set_ylabel("Top Federal Estate Tax Rate (%)", color="#1f77b4")
    ax1.tick_params(axis="y", labelcolor="#1f77b4")
    ax1.set_ylim(0, 65)
    ax1.set_xlabel("Year")

    ax2 = ax1.twinx()
    exempt_plot = df["exemption_M"].replace(999.0, 12.0)   # visual cap for 2010
    ax2.plot(years, exempt_plot, color="#d62728", linewidth=2.5,
             marker="s", markersize=4, linestyle="--",
             label="Exemption ($M)", zorder=3)
    ax2.set_ylabel("Exemption Threshold ($M, nominal)", color="#d62728")
    ax2.tick_params(axis="y", labelcolor="#d62728")
    ax2.set_ylim(0, 14)

    shade_estate_tax_regimes(ax1)

    # Mark key reform events
    events = {
        2001: "EGTRRA\nenacted",
        2010: "Repeal\n(2010)",
        2013: "ATRA\n(40%)",
        2018: "TCJA\n(2x exempt.)",
    }
    for yr, label in events.items():
        ax1.axvline(yr, color="black", linewidth=0.8, linestyle=":", alpha=0.7)
        ax1.text(yr + 0.1, 58, label, fontsize=8, va="top", color="black")

    # Combined legend
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    # deduplicate regime patches (shade_estate_tax_regimes adds to ax1)
    ax1.legend(lines1 + lines2, labels1 + labels2,
               loc="lower left", fontsize=9, framealpha=0.9)

    ax1.set_title("Federal Estate Tax: Top Rate and Exemption Threshold (1995–2022)",
                  fontweight="bold")
    ax1.set_xlim(1994.5, 2022.5)
    plt.tight_layout()
    return fig


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    print("=" * 60)
    print("01_estate_tax_params.py")
    print("=" * 60)

    # Build tables
    df_fed   = build_federal_table()
    df_state = build_state_table()

    print("\nFederal estate tax parameters (2001–2022):")
    print(df_fed.loc[2001:2022, ["top_rate_pct", "exemption_M",
                                  "effective_burden_5M", "era"]].to_string())

    # Save
    save_table(df_fed,   "estate_tax_params")
    save_table(df_state, "state_estate_taxes_2022")

    # Plot
    fig = plot_estate_tax_timeline(df_fed)
    save_figure(fig, "estate_tax_timeline")
    plt.close(fig)

    print("\nDone. Key derived statistics:")
    for yr in [2001, 2009, 2010, 2013, 2017, 2018, 2022]:
        row = df_fed.loc[yr]
        print(f"  {yr}: rate={row['top_rate_pct']}%  "
              f"exempt=${row['exemption_M']:.2f}M  "
              f"eff_burden_5M={row['effective_burden_5M']:.1%}  "
              f"era={row['era']}")


if __name__ == "__main__":
    main()
