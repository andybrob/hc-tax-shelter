"""
utils.py — Shared utilities for hc-tax-paper analyses.

Provides:
  - Project path constants
  - Plotting helpers (style, saving)
  - Regression table formatting
  - API fetch helper with retry/timeout/fallback
"""

import os
import time
import requests
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import statsmodels.api as sm
from pathlib import Path
from typing import Optional, Dict, Any, List

# ---------------------------------------------------------------------------
# Project paths
# ---------------------------------------------------------------------------
PROJECT_ROOT = Path("/Users/andrewrobinson/projects/hc-tax-paper")
CODE_DIR     = PROJECT_ROOT / "code"
FIGURES_DIR  = PROJECT_ROOT / "figures"
TABLES_DIR   = PROJECT_ROOT / "tables"
RESULTS_DIR  = PROJECT_ROOT / "results"

for d in [FIGURES_DIR, TABLES_DIR, RESULTS_DIR]:
    d.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# Plotting style
# ---------------------------------------------------------------------------
def set_style() -> None:
    """Apply consistent seaborn whitegrid style to all plots."""
    plt.style.use("seaborn-v0_8-whitegrid")
    plt.rcParams.update({
        "font.size": 11,
        "axes.titlesize": 13,
        "axes.labelsize": 11,
        "legend.fontsize": 10,
        "figure.dpi": 100,
    })


def save_figure(fig: plt.Figure, name: str, dpi: int = 300) -> None:
    """Save figure to figures/ directory as high-resolution PNG."""
    path = FIGURES_DIR / f"{name}.png"
    fig.savefig(path, dpi=dpi, bbox_inches="tight")
    print(f"  Saved figure: {path}")


def save_table(df: pd.DataFrame, name: str, index: bool = True) -> None:
    """Save DataFrame as CSV to tables/ directory."""
    path = TABLES_DIR / f"{name}.csv"
    df.to_csv(path, index=index)
    print(f"  Saved table:  {path}")


# ---------------------------------------------------------------------------
# API helpers
# ---------------------------------------------------------------------------
def fetch_with_retry(
    url: str,
    params: Optional[Dict[str, Any]] = None,
    max_retries: int = 3,
    timeout: int = 30,
) -> Optional[requests.Response]:
    """
    GET url with up to max_retries attempts and the given timeout (seconds).
    Returns Response on success, None on failure.
    """
    for attempt in range(1, max_retries + 1):
        try:
            resp = requests.get(url, params=params, timeout=timeout)
            if resp.status_code == 200:
                return resp
            print(f"    Attempt {attempt}: HTTP {resp.status_code} for {url}")
        except requests.exceptions.Timeout:
            print(f"    Attempt {attempt}: Timeout for {url}")
        except requests.exceptions.RequestException as exc:
            print(f"    Attempt {attempt}: {exc}")
        if attempt < max_retries:
            time.sleep(2 ** attempt)   # exponential back-off
    return None


def fetch_paginated(
    url: str,
    params: Optional[Dict[str, Any]] = None,
    max_pages: int = 20,
    timeout: int = 30,
) -> List[Dict]:
    """
    Fetch a paginated JSON API (Urban Institute style) and return all results.
    Stops at max_pages to avoid infinite loops.
    """
    results = []
    current_url: Optional[str] = url
    page = 0
    while current_url and page < max_pages:
        resp = fetch_with_retry(current_url, params=params if page == 0 else None, timeout=timeout)
        if resp is None:
            break
        data = resp.json()
        batch = data.get("results", [])
        results.extend(batch)
        current_url = data.get("next")
        page += 1
        if page % 5 == 0:
            print(f"    Fetched {len(results)} records ({page} pages)…")
    return results


# ---------------------------------------------------------------------------
# Regression helpers
# ---------------------------------------------------------------------------
def ols_summary_to_df(result) -> pd.DataFrame:
    """
    Convert a statsmodels OLS result to a tidy DataFrame with
    coef, std_err, t_stat, p_value, conf_int_lo, conf_int_hi.
    """
    ci = result.conf_int()
    df = pd.DataFrame({
        "coef":       result.params,
        "std_err":    result.bse,
        "t_stat":     result.tvalues,
        "p_value":    result.pvalues,
        "ci_lo":      ci.iloc[:, 0],
        "ci_hi":      ci.iloc[:, 1],
    })
    df["n_obs"]  = int(result.nobs)
    df["r2"]     = round(result.rsquared, 4)
    df["r2_adj"] = round(result.rsquared_adj, 4)
    return df


def shade_estate_tax_regimes(ax: plt.Axes, ymin: float = 0, ymax: float = 1) -> None:
    """
    Add shaded bands for estate tax policy regimes on a time-series plot.
      - Blue tint  : high estate tax (2001-2009)
      - Gray       : 2010 repeal year
      - Green tint : ATRA restored (2013-2017)
      - Orange tint: TCJA doubling (2018-2022)
    """
    regimes = [
        (2001, 2009, "#cce5ff", "High ET (55→45%)"),
        (2010, 2010, "#e0e0e0", "Repeal (2010)"),
        (2011, 2012, "#fff0cc", "Transition"),
        (2013, 2017, "#d4edda", "ATRA 40%"),
        (2018, 2022, "#ffe0cc", "TCJA (doubled exempt.)"),
    ]
    for x0, x1, color, label in regimes:
        ax.axvspan(x0 - 0.5, x1 + 0.5, color=color, alpha=0.35, label=label, zorder=0)


# ---------------------------------------------------------------------------
# Annualized growth helper
# ---------------------------------------------------------------------------
def cagr(start_val: float, end_val: float, n_years: float) -> float:
    """Compound annual growth rate (returns as decimal, e.g. 0.03 = 3%)."""
    if start_val <= 0 or n_years <= 0:
        return np.nan
    return (end_val / start_val) ** (1.0 / n_years) - 1.0
