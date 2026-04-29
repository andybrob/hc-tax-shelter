"""
01_data_download.py
-------------------
Downloads and caches raw data for the hc-tax-paper-2 causal DiD study.

Urban Institute Education Data API endpoints used:
  academic-year-tuition/{year}/  — undergraduate tuition (in-state, out-of-state)
  directory/{year}/              — institutional characteristics (state, sector, control)

Outputs (all in data/raw/):
  academic-year-tuition_{year}.json   - tuition by institution × year
  directory_{year}.json               - directory/characteristics by year
  oi_mrc_table2.csv                   - Opportunity Insights MRC Table 2

tuition_type codes in academic-year-tuition:
  2 = in-district, 3 = in-state, 4 = out-of-state
level_of_study codes:
  1 = undergraduate, 2 = graduate

Runs in ~15-30 min on first call; subsequent runs load from cache.
"""

import sys
import time
import json
import requests
import pandas as pd
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from utils import logger, DATA_RAW, fetch_all_pages

DATA_RAW.mkdir(parents=True, exist_ok=True)

URBAN_BASE = "https://educationdata.urban.org/api/v1/college-university/ipeds"
ALL_YEARS = list(range(2001, 2023))


# ── helpers ───────────────────────────────────────────────────────────────────

def fetch_year_endpoint(endpoint, year, force=False):
    """
    Fetch all pages for a given IPEDS endpoint and year.
    Caches result to DATA_RAW/{endpoint}_{year}.json.
    Returns list of records, or [] on failure.
    """
    safe_endpoint = endpoint.replace("/", "_")
    cache_path = DATA_RAW / f"{safe_endpoint}_{year}.json"

    if cache_path.exists() and not force:
        with open(cache_path) as f:
            records = json.load(f)
        logger.info(f"  [cache] {safe_endpoint} {year}: {len(records)} records")
        return records

    url = f"{URBAN_BASE}/{endpoint}/{year}/"
    params = {"page_size": 5000}
    records = fetch_all_pages(url, params)

    if records:
        with open(cache_path, "w") as f:
            json.dump(records, f)
        logger.info(f"  [fetched] {safe_endpoint} {year}: {len(records)} records")
    else:
        logger.warning(f"  [FAILED] {safe_endpoint} {year}: no data retrieved")

    return records


# ── Dataset 1a: Tuition (academic-year-tuition) ────────────────────────────────

def download_tuition(years=None):
    """
    Download IPEDS academic-year-tuition for each year.
    tuition_type=3 → in-state, tuition_type=4 → out-of-state
    level_of_study=1 → undergraduate (the main outcome)
    """
    if years is None:
        years = ALL_YEARS
    success, failed = [], []
    for year in years:
        records = fetch_year_endpoint("academic-year-tuition", year)
        if records:
            success.append(year)
        else:
            failed.append(year)
        time.sleep(0.3)

    logger.info(f"Tuition download complete. Success: {len(success)} years, Failed: {len(failed)} years")
    if failed:
        logger.warning(f"  Failed years: {failed}")
    return success, failed


# ── Dataset 1b: Directory (state, sector, control) ────────────────────────────

def download_directory(years=None):
    """Download IPEDS directory for each year (state, sector, inst_control, etc.)."""
    if years is None:
        years = ALL_YEARS
    success, failed = [], []
    for year in years:
        records = fetch_year_endpoint("directory", year)
        if records:
            success.append(year)
        else:
            failed.append(year)
        time.sleep(0.3)

    logger.info(f"Directory download complete. Success: {len(success)}, Failed: {len(failed)}")
    if failed:
        logger.warning(f"  Failed years: {failed}")
    return success, failed


# ── Dataset 2: Opportunity Insights MRC Table 2 ────────────────────────────────

def download_oi_mrc():
    """Download Opportunity Insights MRC Table 2."""
    url = "https://opportunityinsights.org/wp-content/uploads/2018/04/mrc_table2.csv"
    out_path = DATA_RAW / "oi_mrc_table2.csv"

    if out_path.exists():
        logger.info(f"[cache] OI MRC Table 2 already at {out_path}")
        return True

    logger.info("Downloading OI MRC Table 2...")
    try:
        resp = requests.get(url, timeout=60)
        resp.raise_for_status()
        with open(out_path, "wb") as f:
            f.write(resp.content)
        df = pd.read_csv(out_path)
        logger.info(f"  Downloaded OI MRC Table 2: {len(df)} rows, cols: {list(df.columns)}")
        return True
    except Exception as e:
        logger.error(f"  Failed to download OI MRC Table 2: {e}")
        return False


# ── Download status summary ────────────────────────────────────────────────────

def write_download_summary(tuition_ok, tuition_fail, dir_ok, dir_fail, oi_ok):
    out = DATA_RAW / "download_summary.txt"
    with open(out, "w") as f:
        f.write("=== Download Summary ===\n\n")
        f.write(f"Tuition (academic-year-tuition): {len(tuition_ok)} ok, {len(tuition_fail)} failed\n")
        if tuition_fail:
            f.write(f"  Failed: {tuition_fail}\n")
        f.write(f"Directory:                       {len(dir_ok)} ok, {len(dir_fail)} failed\n")
        if dir_fail:
            f.write(f"  Failed: {dir_fail}\n")
        f.write(f"OI MRC Table 2:                  {'OK' if oi_ok else 'FAILED'}\n")
    logger.info(f"Download summary written to {out}")


# ── main ──────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    logger.info("=" * 60)
    logger.info("01_data_download.py starting")
    logger.info("=" * 60)

    logger.info("\n--- Downloading Tuition (academic-year-tuition) ---")
    t_ok, t_fail = download_tuition(ALL_YEARS)

    logger.info("\n--- Downloading Directory (state, sector, control) ---")
    d_ok, d_fail = download_directory(ALL_YEARS)

    logger.info("\n--- Downloading OI MRC Table 2 ---")
    oi_ok = download_oi_mrc()

    write_download_summary(t_ok, t_fail, d_ok, d_fail, oi_ok)

    logger.info("\n=== Download phase complete ===")
    logger.info(f"  Tuition years with data:    {sorted(t_ok)}")
    logger.info(f"  Directory years with data:  {sorted(d_ok)}")
    logger.info(f"  OI MRC:                     {'OK' if oi_ok else 'FAILED'}")
