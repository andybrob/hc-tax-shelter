"""
Shared utilities for hc-tax-paper-2 data pipeline.
"""

import requests
import time
import logging
import os
import json
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger(__name__)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_RAW = PROJECT_ROOT / "data" / "raw"
DATA_PROCESSED = PROJECT_ROOT / "data" / "processed"
RESULTS_DIR = PROJECT_ROOT / "results"
TABLES_DIR = PROJECT_ROOT / "tables"
FIGURES_DIR = PROJECT_ROOT / "figures"


def fetch_ipeds_with_retry(url, params=None, retries=3, timeout=45):
    """Fetch a single page from the Urban Institute API with retry logic."""
    for attempt in range(retries):
        try:
            resp = requests.get(url, params=params, timeout=timeout)
            if resp.status_code == 200:
                return resp.json()
            else:
                logger.warning(f"HTTP {resp.status_code} for {url} (attempt {attempt+1})")
        except Exception as e:
            logger.warning(f"Attempt {attempt+1} failed for {url}: {e}")
            time.sleep(5)
    return None


def fetch_all_pages(base_url, params=None):
    """Fetch all pages from a paginated Urban Institute API endpoint."""
    results = []
    url = base_url
    page_count = 0
    while url:
        data = fetch_ipeds_with_retry(url, params if page_count == 0 else None)
        if not data:
            logger.warning(f"No data returned from {url}, stopping pagination.")
            break
        page_results = data.get("results", [])
        results.extend(page_results)
        page_count += 1
        url = data.get("next")
        if url:
            time.sleep(0.5)
    logger.info(f"  Fetched {len(results)} records across {page_count} pages from {base_url}")
    return results


def cache_raw(filename, fetch_fn, force_refresh=False):
    """
    Cache raw API data to disk as JSON. If the file already exists and
    force_refresh is False, load from disk instead of fetching again.
    """
    path = DATA_RAW / filename
    if path.exists() and not force_refresh:
        logger.info(f"Loading cached raw data from {path}")
        with open(path) as f:
            return json.load(f)
    logger.info(f"Fetching and caching {filename}...")
    data = fetch_fn()
    with open(path, "w") as f:
        json.dump(data, f)
    return data


# ── Estate Tax Panel ─────────────────────────────────────────────────────────

def build_estate_tax_panel():
    """
    Returns the hardcoded state × year estate-tax policy panel as a DataFrame.
    """
    import pandas as pd
    import numpy as np

    state_et_panel = {}

    # --- Treated states (eventual repealers) ---
    for year in range(2000, 2013):
        state_et_panel.setdefault("OH", {})[year] = (1, 0.338, 7.0)
    for year in range(2013, 2023):
        state_et_panel["OH"][year] = (0, None, 0)

    for year in range(2000, 2013):
        state_et_panel.setdefault("NC", {})[year] = (1, 5.0, 16.0)
    for year in range(2013, 2023):
        state_et_panel["NC"][year] = (0, None, 0)

    for year in range(2000, 2013):
        state_et_panel.setdefault("IN", {})[year] = (1, 0.1, 20.0)
    for year in range(2013, 2023):
        state_et_panel["IN"][year] = (0, None, 0)

    for year in range(2000, 2012):
        state_et_panel.setdefault("TN", {})[year] = (1, 1.0, 9.5)
    for year in [2012, 2013, 2014, 2015]:
        state_et_panel["TN"][year] = (0.5, 1.25, 5.0)
    for year in range(2016, 2023):
        state_et_panel["TN"][year] = (0, None, 0)

    for year in range(2000, 2018):
        state_et_panel.setdefault("NJ", {})[year] = (1, 0.675, 16.0)
    for year in range(2018, 2023):
        state_et_panel["NJ"][year] = (0, None, 0)

    for year in range(2000, 2018):
        state_et_panel.setdefault("DE", {})[year] = (1, 5.49, 16.0)
    for year in range(2018, 2023):
        state_et_panel["DE"][year] = (0, None, 0)

    # --- Always-treated control states ---
    always_et_states = {
        "MA": (1, 1.0, 16.0),
        "NY": (1, 1.0, 16.0),
        "WA": (1, 2.0, 20.0),
        "OR": (1, 1.0, 16.0),
        "MN": (1, 1.0, 16.0),
        "IL": (1, 4.0, 16.0),
        "MD": (1, 1.0, 16.0),
        "CT": (1, 2.0, 12.0),
        "ME": (1, 1.0, 12.0),
        "VT": (1, 2.75, 16.0),
        "RI": (1, 1.5, 16.0),
        "HI": (1, 3.5, 15.7),
        "DC": (1, 1.0, 16.0),
    }
    for state, vals in always_et_states.items():
        for year in range(2000, 2023):
            state_et_panel.setdefault(state, {})[year] = vals

    # --- Never-treated control states ---
    no_et_states = [
        "TX", "FL", "CA", "NV", "AZ", "CO", "GA", "VA", "SC", "AK", "WY",
        "SD", "ND", "NM", "MS", "AL", "AR", "KS", "KY", "LA", "MO", "MT",
        "NE", "NH", "OK", "UT", "WV", "WI",
    ]
    for state in no_et_states:
        for year in range(2000, 2023):
            state_et_panel.setdefault(state, {})[year] = (0, None, 0)

    rows = []
    for state, years in state_et_panel.items():
        for year, (has_et, threshold, rate) in years.items():
            rows.append(
                {
                    "stabbr": state,
                    "year": year,
                    "has_estate_tax": has_et,
                    "et_threshold_M": threshold,
                    "et_top_rate": rate,
                }
            )
    df = pd.DataFrame(rows)

    repeal_years = {"OH": 2013, "NC": 2013, "IN": 2013, "TN": 2016, "NJ": 2018, "DE": 2018}
    df["repeal_year"] = df["stabbr"].map(repeal_years)
    df["ever_treated"] = df["stabbr"].isin(repeal_years.keys()).astype(int)
    df["post_repeal"] = (
        (df["ever_treated"] == 1) & (df["year"] >= df["repeal_year"])
    ).astype(int)
    df["time_to_repeal"] = df["repeal_year"] - df["year"]

    return df


# ── State income controls ─────────────────────────────────────────────────────

def build_state_income_controls():
    """
    Returns approximate state per-capita income relative to national average.
    These are cross-sectional proxies (2019 baseline). The panel version is
    constructed by interacting with a time trend in the downstream script.
    """
    import pandas as pd

    state_income_relative = {
        "MA": 1.35, "NY": 1.25, "CT": 1.30, "NJ": 1.28, "MD": 1.22,
        "WA": 1.18, "CA": 1.15, "CO": 1.12, "VA": 1.10, "IL": 1.05,
        "MN": 1.08, "OR": 1.02, "DE": 1.05, "RI": 1.03, "NH": 1.15,
        "HI": 1.08, "TX": 1.00, "FL": 0.97, "GA": 0.97, "NC": 0.95,
        "OH": 0.95, "IN": 0.93, "TN": 0.92, "NV": 0.98, "AZ": 0.94,
        # fill remaining states at national average
        "SC": 0.90, "AK": 1.10, "WY": 1.05, "SD": 0.95, "ND": 1.02,
        "NM": 0.85, "MS": 0.82, "AL": 0.87, "AR": 0.87, "KS": 0.96,
        "KY": 0.90, "LA": 0.88, "MO": 0.95, "MT": 0.93, "NE": 0.98,
        "OK": 0.93, "UT": 0.96, "WV": 0.83, "WI": 0.98,
        "DC": 1.60, "ME": 0.97, "VT": 1.03,
        "PA": 1.02, "MI": 0.95, "WI": 0.98, "IA": 0.98, "ID": 0.92,
    }
    rows = [{"stabbr": s, "income_rel_natl": v} for s, v in state_income_relative.items()]
    return pd.DataFrame(rows)
