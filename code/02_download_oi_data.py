"""
02_download_oi_data.py
======================
Downloads Opportunity Insights (Chetty et al.) college mobility data tables.

Fetches:
  - MRC Table 2  : college-level summary statistics
  - MRC Table 10 : cohort trends
  - MRC Table 1  : college-level (alternative)

Outputs
-------
tables/mrc_table2.csv
tables/mrc_table10.csv
tables/mrc_table1.csv   (if available)
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

import pandas as pd
import numpy as np
from pathlib import Path
from typing import Optional, Dict

from utils import fetch_with_retry, save_table, TABLES_DIR


# ---------------------------------------------------------------------------
# OI download targets
# ---------------------------------------------------------------------------
OI_URLS = {
    "mrc_table2":  "https://opportunityinsights.org/wp-content/uploads/2018/04/mrc_table2.csv",
    "mrc_table10": "https://opportunityinsights.org/wp-content/uploads/2018/04/mrc_table10.csv",
    "mrc_table1":  "https://opportunityinsights.org/wp-content/uploads/2018/04/mrc_table1.csv",
}


def download_oi_table(key: str, url: str) -> "Optional[pd.DataFrame]":
    """
    Download a single OI CSV table. Returns DataFrame or None on failure.
    """
    out_path = TABLES_DIR / f"{key}.csv"
    # Use cached version if it already exists
    if out_path.exists():
        print(f"  {key}: using cached file ({out_path.stat().st_size // 1024} KB)")
        return pd.read_csv(out_path)

    print(f"  Downloading {key} from:\n    {url}")
    resp = fetch_with_retry(url, timeout=60)
    if resp is None:
        print(f"  WARNING: Failed to download {key}")
        return None

    # Write raw bytes → parse
    out_path.write_bytes(resp.content)
    df = pd.read_csv(out_path)
    print(f"  {key}: {len(df):,} rows, {df.shape[1]} columns  →  saved")
    return df


def describe_mrc2(df: pd.DataFrame) -> None:
    """Print key descriptive stats for MRC Table 2."""
    print("\n--- MRC Table 2 summary ---")
    print(f"  Total institutions: {len(df):,}")
    if "tier" in df.columns:
        tier_counts = df.groupby(["tier", "tier_name"]).size().reset_index(name="n")
        print("  By tier:")
        print(tier_counts.to_string(index=False))

    # Key outcome variables
    key_cols = ["par_median", "par_top1pc", "par_top10pc",
                "mr_kq5_pq1", "scorecard_netprice_2013", "sticker_price_2013"]
    avail = [c for c in key_cols if c in df.columns]
    if avail:
        print("\n  Means of key variables:")
        print(df[avail].mean().round(4).to_string())


def describe_mrc10(df: pd.DataFrame) -> None:
    """Print key descriptive stats for MRC Table 10 (cohort trends)."""
    print("\n--- MRC Table 10 summary ---")
    print(f"  Rows: {len(df):,}")
    print(f"  Columns: {list(df.columns[:10])} ...")
    if "cohort" in df.columns:
        print(f"  Cohorts: {df['cohort'].min()} – {df['cohort'].max()}")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    print("=" * 60)
    print("02_download_oi_data.py")
    print("=" * 60)

    results = {}
    for key, url in OI_URLS.items():
        df = download_oi_table(key, url)
        if df is not None:
            results[key] = df

    if "mrc_table2" in results:
        describe_mrc2(results["mrc_table2"])
    if "mrc_table10" in results:
        describe_mrc10(results["mrc_table10"])

    print(f"\nDownloaded {len(results)} of {len(OI_URLS)} OI tables.")
    return results


if __name__ == "__main__":
    main()
