"""
02_panel_construction.py
------------------------
Constructs the institution × year analysis panel for the hc-tax-paper-2 study.

Merge spine: IPEDS academic-year-tuition (unitid × year)
  - Filtered to level_of_study=1 (undergrad), tuition_type in {3,4}
  - Pivot to get tuition_instate (type=3) and tuition_oos (type=4)

Add:
  - IPEDS directory              → state (state_abbr), sector, inst_control
  - OI MRC Table 2               → tier, par_top1pc, par_top10pc
  - State estate-tax panel       → has_estate_tax, post_repeal, etc.
  - State income controls        → income_rel_natl

Filters:
  - 4-year institutions only (sector 1-3)
  - Non-missing out-of-state tuition > $0
  - States in the treated or control set

Outputs:
  data/processed/analysis_panel.csv
  data/processed/analysis_panel.parquet
  results/data_diagnostics.md
  tables/balance_table_raw.csv
"""

import sys
import json
import logging
import numpy as np
import pandas as pd
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from utils import (
    logger, DATA_RAW, DATA_PROCESSED, RESULTS_DIR, TABLES_DIR,
    build_estate_tax_panel, build_state_income_controls,
)

DATA_PROCESSED.mkdir(parents=True, exist_ok=True)
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
TABLES_DIR.mkdir(parents=True, exist_ok=True)


# ── States in analysis ─────────────────────────────────────────────────────────

TREATED_STATES = {"OH", "NC", "IN", "TN", "NJ", "DE"}

ALWAYS_ET_STATES = {"MA", "NY", "WA", "OR", "MN", "IL", "MD", "CT", "ME",
                    "VT", "RI", "HI", "DC"}

NEVER_ET_STATES = {"TX", "FL", "CA", "NV", "AZ", "CO", "GA", "VA", "SC",
                   "AK", "WY", "SD", "ND", "NM", "MS", "AL", "AR", "KS",
                   "KY", "LA", "MO", "MT", "NE", "NH", "OK", "UT", "WV",
                   "WI"}

ALL_ANALYSIS_STATES = TREATED_STATES | ALWAYS_ET_STATES | NEVER_ET_STATES


# ── Load raw IPEDS data ────────────────────────────────────────────────────────

def load_ipeds_jsons(prefix):
    """
    Load all cached {prefix}_{year}.json files from DATA_RAW.
    Returns a single concatenated DataFrame.
    """
    dfs = []
    years_loaded = []
    safe_prefix = prefix.replace("/", "_")
    for path in sorted(DATA_RAW.glob(f"{safe_prefix}_*.json")):
        try:
            year_str = path.stem.replace(f"{safe_prefix}_", "")
            year = int(year_str)
        except ValueError:
            continue
        with open(path) as f:
            records = json.load(f)
        if records:
            df = pd.DataFrame(records)
            df["_source_year"] = year
            dfs.append(df)
            years_loaded.append(year)

    if not dfs:
        logger.warning(f"No cached JSON files found for prefix '{safe_prefix}'")
        return pd.DataFrame()

    combined = pd.concat(dfs, ignore_index=True)
    logger.info(f"Loaded '{prefix}': {len(combined):,} rows across {len(years_loaded)} years "
                f"({min(years_loaded)}-{max(years_loaded)})")
    return combined


# ── Process tuition data ───────────────────────────────────────────────────────

def process_tuition(raw_df):
    """
    Process IPEDS academic-year-tuition.
    Filter to undergrad (level_of_study=1).
    Pivot tuition_type 3 → in-state, 4 → out-of-state.

    tuition_type codes:
      2 = in-district  (skip)
      3 = in-state
      4 = out-of-state

    The `tuition_fees_ft` field = combined tuition + fees (what students actually pay).
    """
    if raw_df.empty:
        logger.error("Tuition data is empty — check 01_data_download.py")
        return pd.DataFrame()

    df = raw_df.copy()

    # Normalise year
    if "year" not in df.columns and "_source_year" in df.columns:
        df["year"] = df["_source_year"]

    df["unitid"] = pd.to_numeric(df["unitid"], errors="coerce")
    df["year"] = pd.to_numeric(df["year"], errors="coerce")

    # Filter to undergrad
    if "level_of_study" in df.columns:
        df = df[df["level_of_study"] == 1].copy()
        logger.info(f"  After undergrad filter: {len(df):,} rows")

    # We want tuition_fees_ft (tuition + fees, full-time) — the published sticker price
    tuition_col = "tuition_fees_ft"
    if tuition_col not in df.columns:
        # Fallback to just tuition
        tuition_col = next((c for c in ["tuition_ft", "tuition_published"] if c in df.columns), None)
        if tuition_col is None:
            logger.error(f"No tuition column found. Columns: {list(df.columns)}")
            return pd.DataFrame()
    logger.info(f"  Using tuition column: {tuition_col}")

    df[tuition_col] = pd.to_numeric(df[tuition_col], errors="coerce")

    # Keep in-state (3) and out-of-state (4)
    if "tuition_type" in df.columns:
        df = df[df["tuition_type"].isin([3, 4])].copy()

        # Pivot to wide: one row per unitid × year
        pivot = df.pivot_table(
            index=["unitid", "year"],
            columns="tuition_type",
            values=tuition_col,
            aggfunc="first",
        ).reset_index()
        pivot.columns.name = None
        pivot = pivot.rename(columns={3: "tuition_instate", 4: "tuition_oos"})

        if "tuition_instate" not in pivot.columns:
            pivot["tuition_instate"] = np.nan
        if "tuition_oos" not in pivot.columns:
            pivot["tuition_oos"] = np.nan
    else:
        # No tuition_type column — just use the single tuition column as oos proxy
        logger.warning("  No tuition_type column; treating all tuition as out-of-state")
        pivot = df[["unitid", "year", tuition_col]].copy()
        pivot = pivot.rename(columns={tuition_col: "tuition_oos"})
        pivot["tuition_instate"] = np.nan
        pivot = pivot.drop_duplicates(subset=["unitid", "year"])

    logger.info(f"  Processed tuition: {len(pivot):,} unit×year rows, "
                f"{pivot['tuition_oos'].notna().sum():,} with oos tuition")
    return pivot


# ── Process directory data ─────────────────────────────────────────────────────

def process_directory(raw_df):
    """
    Extract unitid, year, state_abbr, sector, inst_control, inst_name
    from IPEDS directory.

    sector codes:
      1 = Public 4-year
      2 = Private nonprofit 4-year
      3 = Private for-profit 4-year
      4 = Public 2-year
      5 = Private nonprofit 2-year
      6 = Private for-profit 2-year
      ...
    """
    if raw_df.empty:
        logger.error("Directory data is empty")
        return pd.DataFrame()

    df = raw_df.copy()

    if "year" not in df.columns and "_source_year" in df.columns:
        df["year"] = df["_source_year"]

    df["unitid"] = pd.to_numeric(df["unitid"], errors="coerce")
    df["year"] = pd.to_numeric(df["year"], errors="coerce")

    # Rename state column
    if "state_abbr" in df.columns:
        df = df.rename(columns={"state_abbr": "stabbr"})
    elif "stabbr" not in df.columns:
        state_col = next((c for c in df.columns if "state" in c.lower()), None)
        if state_col:
            df = df.rename(columns={state_col: "stabbr"})

    # Rename control column
    if "inst_control" in df.columns:
        df = df.rename(columns={"inst_control": "control"})

    keep_cols = ["unitid", "year"]
    for col in ["stabbr", "sector", "control", "inst_name", "hbcu", "institution_level"]:
        if col in df.columns:
            keep_cols.append(col)

    if "sector" in df.columns:
        df["sector"] = pd.to_numeric(df["sector"], errors="coerce")
    if "control" in df.columns:
        df["control"] = pd.to_numeric(df["control"], errors="coerce")

    df = df[keep_cols].dropna(subset=["unitid", "year"])
    df = df.drop_duplicates(subset=["unitid", "year"])

    logger.info(f"  Processed directory: {len(df):,} unit×year rows")
    if "stabbr" in df.columns:
        logger.info(f"  States represented: {df['stabbr'].nunique()}")
    return df


# ── Load and process OI MRC Table 2 ───────────────────────────────────────────

def load_oi_mrc():
    """
    Load Opportunity Insights MRC Table 2 via the name+state crosswalk.

    OI MRC uses a proprietary `super_opeid` that does NOT match IPEDS `unitid`.
    The crosswalk (data/raw/oi_unitid_crosswalk.csv) was built by fuzzy name+state
    normalization and maps super_opeid → unitid for 1,631 of 2,202 OI institutions.
    """
    crosswalk_path = DATA_RAW / "oi_unitid_crosswalk.csv"
    mrc_path = DATA_RAW / "oi_mrc_table2.csv"

    if crosswalk_path.exists():
        # Use pre-built crosswalk
        df = pd.read_csv(crosswalk_path)
        df["unitid"] = pd.to_numeric(df["unitid"], errors="coerce")
        df = df.dropna(subset=["unitid"])
        df["unitid"] = df["unitid"].astype(int)
        df = df.drop_duplicates(subset=["unitid"])
        keep = [c for c in ["unitid", "super_opeid", "tier", "tier_name",
                             "par_top1pc", "par_top10pc", "par_q1", "mr_kq5_pq1"] if c in df.columns]
        df = df[keep]
        logger.info(f"  OI MRC (via crosswalk): {len(df):,} institutions with IPEDS unitid")
        return df

    elif mrc_path.exists():
        # Crosswalk not available — warn and return empty
        logger.warning(
            "OI crosswalk (oi_unitid_crosswalk.csv) not found. "
            "OI MRC Table 2 uses super_opeid, not IPEDS unitid — direct merge will produce 0 matches. "
            "Run the crosswalk-building script or place oi_unitid_crosswalk.csv in data/raw/."
        )
        return pd.DataFrame()

    else:
        logger.warning("OI MRC Table 2 not found — wealthy enrollment vars will be missing")
        return pd.DataFrame()


# ── Build panel ────────────────────────────────────────────────────────────────

def build_panel():
    logger.info("\n=== Loading raw IPEDS data ===")
    tuition_raw = load_ipeds_jsons("academic-year-tuition")
    directory_raw = load_ipeds_jsons("directory")

    logger.info("\n=== Processing IPEDS data ===")
    tuition = process_tuition(tuition_raw)
    directory = process_directory(directory_raw)
    oi = load_oi_mrc()

    if tuition.empty:
        raise ValueError("Tuition data is empty. Run 01_data_download.py first.")

    logger.info("\n=== Building estate-tax and income panels ===")
    et_panel = build_estate_tax_panel()
    income_ctrl = build_state_income_controls()

    # ── Step 1: Merge tuition + directory ──
    logger.info("\n=== Merging panel ===")
    panel = tuition.copy()
    logger.info(f"  Spine (tuition): {len(panel):,} rows")

    if not directory.empty:
        panel = panel.merge(directory, on=["unitid", "year"], how="left")
        logger.info(f"  After directory merge: {len(panel):,} rows")

        # Fill state forward/backward within unitid (chars change rarely)
        if "stabbr" in panel.columns:
            panel = panel.sort_values(["unitid", "year"])
            panel["stabbr"] = panel.groupby("unitid")["stabbr"].transform(
                lambda x: x.ffill().bfill()
            )
            if "sector" in panel.columns:
                panel["sector"] = panel.groupby("unitid")["sector"].transform(
                    lambda x: x.ffill().bfill()
                )

    if "stabbr" not in panel.columns:
        raise ValueError("stabbr not available after directory merge. Cannot assign state treatment.")

    # ── Step 2: Filter to analysis states ──
    pre_filter = len(panel)
    panel = panel[panel["stabbr"].isin(ALL_ANALYSIS_STATES)].copy()
    logger.info(f"  After state filter ({len(ALL_ANALYSIS_STATES)} states): "
                f"{len(panel):,} rows (dropped {pre_filter - len(panel):,})")

    # ── Step 3: Filter to 4-year institutions ──
    if "sector" in panel.columns:
        four_year_mask = panel["sector"].isin([1, 2, 3])
        n_4yr = four_year_mask.sum()
        n_missing = panel["sector"].isna().sum()
        logger.info(f"  Sector distribution (in analysis states):\n"
                    f"{panel['sector'].value_counts().sort_index().to_string()}")
        # Keep 4-year or missing sector (can't verify)
        panel = panel[four_year_mask].copy()
        logger.info(f"  After 4-year filter (sectors 1-3): {len(panel):,} rows")

    # ── Step 4: Filter to valid tuition ──
    panel = panel[panel["tuition_oos"].notna() & (panel["tuition_oos"] > 0)].copy()
    logger.info(f"  After tuition_oos > 0 filter: {len(panel):,} rows")

    # ── Step 5: Log-transform tuition ──
    panel["log_tuition_oos"] = np.log(panel["tuition_oos"])
    panel["log_tuition_instate"] = np.log(panel["tuition_instate"].replace(0, np.nan))

    # Pell share is not available via this API version — set to NaN
    panel["pell_share"] = np.nan

    # ── Step 6: Add OI MRC data (cross-sectional) ──
    if not oi.empty and "unitid" in oi.columns:
        oi_cols = ["unitid"] + [c for c in ["tier", "tier_name", "par_top1pc", "par_top10pc",
                                              "par_q1", "mr_kq5_pq1", "inst_name_oi"] if c in oi.columns]
        panel = panel.merge(oi[oi_cols], on="unitid", how="left")
        n_with_tier = panel["tier"].notna().sum()
        logger.info(f"  OI merge: {n_with_tier:,} obs ({panel[panel['tier'].notna()]['unitid'].nunique():,} insts) with tier")
    else:
        for col in ["tier", "tier_name", "par_top1pc", "par_top10pc", "par_q1", "mr_kq5_pq1"]:
            panel[col] = np.nan

    # ── Step 7: Selective indicator ──
    if "tier" in panel.columns:
        panel["selective"] = (panel["tier"] <= 3).astype("Int8")
    else:
        panel["selective"] = pd.NA

    # ── Step 8: Add estate-tax panel ──
    et_merge_cols = ["stabbr", "year", "has_estate_tax", "et_threshold_M",
                     "et_top_rate", "repeal_year", "ever_treated",
                     "post_repeal", "time_to_repeal"]
    panel = panel.merge(et_panel[et_merge_cols], on=["stabbr", "year"], how="left")
    logger.info(f"  After ET panel merge: {len(panel):,} rows")

    # ── Step 9: Add income controls ──
    panel = panel.merge(income_ctrl, on="stabbr", how="left")

    # ── Final ordering ──
    front_cols = [
        "unitid", "year", "stabbr",
        "tuition_oos", "tuition_instate",
        "log_tuition_oos", "log_tuition_instate",
        "pell_share",
        "tier", "tier_name", "selective",
        "par_top1pc", "par_top10pc", "par_q1", "mr_kq5_pq1",
        "has_estate_tax", "et_threshold_M", "et_top_rate",
        "repeal_year", "ever_treated", "post_repeal", "time_to_repeal",
        "income_rel_natl",
        "sector", "control", "inst_name",
    ]
    other_cols = [c for c in panel.columns if c not in front_cols]
    panel = panel[[c for c in front_cols if c in panel.columns] + other_cols]
    panel = panel.sort_values(["unitid", "year"]).reset_index(drop=True)

    n_inst = panel["unitid"].nunique()
    n_years = panel["year"].nunique()
    logger.info(f"\n=== Panel complete: {len(panel):,} obs | {n_inst:,} institutions | "
                f"{n_years} years ({panel['year'].min()}-{panel['year'].max()}) ===")
    return panel


# ── Diagnostics ───────────────────────────────────────────────────────────────

def write_diagnostics(panel):
    n_inst = panel["unitid"].nunique()
    n_years = panel["year"].nunique()
    n_obs = len(panel)
    year_min, year_max = panel["year"].min(), panel["year"].max()

    treated_panel = panel[panel["ever_treated"] == 1]
    control_panel = panel[panel["ever_treated"] == 0]

    n_inst_treated = treated_panel["unitid"].nunique()
    n_inst_control = control_panel["unitid"].nunique()

    tuition_by_year = (
        panel.groupby("year")["tuition_oos"]
        .agg(["mean", "median", "count"])
        .round(0)
    )

    sel_col = "selective"
    if sel_col in panel.columns and panel[sel_col].notna().any():
        tuition_by_sel = (
            panel.groupby(sel_col)["tuition_oos"]
            .agg(["mean", "median", "count"])
            .round(0)
        )
    else:
        tuition_by_sel = pd.DataFrame()

    missing = panel.isnull().sum()
    missing_pct = (missing / len(panel) * 100).round(1)

    inst_by_state = (
        panel.groupby("stabbr")["unitid"].nunique()
        .sort_values(ascending=False)
    )
    treated_states_count = (
        panel[panel["stabbr"].isin(TREATED_STATES)]
        .groupby("stabbr")["unitid"].nunique()
        .sort_values(ascending=False)
    )

    lines = []
    lines.append("# Data Diagnostics — hc-tax-paper-2\n")
    lines.append(f"Generated: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

    lines.append("## 1. Panel Dimensions\n")
    lines.append(f"- Observations: {n_obs:,}\n")
    lines.append(f"- Unique institutions: {n_inst:,}\n")
    lines.append(f"- Years: {year_min}-{year_max} ({n_years} years)\n")
    lines.append(f"- Balance: {'Balanced' if n_obs == n_inst * n_years else 'Unbalanced'}\n\n")

    lines.append("## 2. Treatment Group Sizes\n")
    lines.append(f"- Institutions in treated states (eventual repealers): {n_inst_treated:,}\n")
    lines.append(f"- Institutions in control states: {n_inst_control:,}\n\n")
    lines.append("### Treated states — institution counts\n")
    lines.append("```\n")
    lines.append(treated_states_count.to_string())
    lines.append("\n```\n\n")
    lines.append("### All states — institution counts (top 20)\n")
    lines.append("```\n")
    lines.append(inst_by_state.head(20).to_string())
    lines.append("\n```\n\n")

    lines.append("## 3. Tuition Summary by Year\n")
    lines.append("```\n")
    lines.append(tuition_by_year.to_string())
    lines.append("\n```\n\n")

    if not tuition_by_sel.empty:
        lines.append("## 4. Tuition by Selectivity (tier <= 3)\n")
        lines.append("```\n")
        lines.append(tuition_by_sel.to_string())
        lines.append("\n```\n\n")

    lines.append("## 5. Missing Data Summary\n")
    lines.append("```\n")
    miss_df = pd.DataFrame({"n_missing": missing, "pct_missing": missing_pct})
    miss_df = miss_df[miss_df["n_missing"] > 0].sort_values("n_missing", ascending=False)
    lines.append(miss_df.to_string())
    lines.append("\n```\n\n")

    if "tier" in panel.columns:
        tier_counts = panel.drop_duplicates("unitid")["tier"].value_counts().sort_index()
        lines.append("## 6. Tier Distribution (unique institutions)\n")
        lines.append("```\n")
        lines.append(tier_counts.to_string())
        lines.append("\n```\n\n")

    out_path = RESULTS_DIR / "data_diagnostics.md"
    with open(out_path, "w") as f:
        f.writelines(lines)
    logger.info(f"Diagnostics written to {out_path}")


def write_balance_table(panel):
    """
    Pre-treatment (year < 2013, before earliest repeal) means and SDs
    for treated vs. control states.
    """
    pre = panel[panel["year"] < 2013].copy()

    balance_vars = ["tuition_oos", "tuition_instate", "log_tuition_oos", "income_rel_natl"]
    for v in ["pell_share", "par_top1pc"]:
        if v in panel.columns and panel[v].notna().any():
            balance_vars.append(v)

    rows = []
    for grp_name, grp_df in [
        ("Treated (ever_treated=1)", pre[pre["ever_treated"] == 1]),
        ("Control (ever_treated=0)", pre[pre["ever_treated"] == 0]),
    ]:
        for v in balance_vars:
            if v in grp_df.columns:
                rows.append({
                    "group": grp_name,
                    "variable": v,
                    "mean": round(grp_df[v].mean(), 4),
                    "sd": round(grp_df[v].std(), 4),
                    "n_obs": int(grp_df[v].notna().sum()),
                })

    balance_df = pd.DataFrame(rows)
    out_path = TABLES_DIR / "balance_table_raw.csv"
    balance_df.to_csv(out_path, index=False)
    logger.info(f"Balance table written to {out_path}")
    return balance_df


# ── main ──────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    logger.info("=" * 60)
    logger.info("02_panel_construction.py starting")
    logger.info("=" * 60)

    panel = build_panel()

    logger.info("\n=== Saving panel ===")
    csv_path = DATA_PROCESSED / "analysis_panel.csv"
    parquet_path = DATA_PROCESSED / "analysis_panel.parquet"

    panel.to_csv(csv_path, index=False)
    logger.info(f"  Saved CSV: {csv_path}")

    panel.to_parquet(parquet_path, index=False)
    logger.info(f"  Saved Parquet: {parquet_path}")

    logger.info("\n=== Writing diagnostics ===")
    write_diagnostics(panel)

    logger.info("\n=== Writing balance table ===")
    balance = write_balance_table(panel)
    logger.info(f"\n{balance.to_string(index=False)}")

    logger.info("\n" + "=" * 60)
    logger.info("PANEL BUILD COMPLETE")
    logger.info("=" * 60)
    logger.info(f"  Panel file:              {parquet_path}")
    logger.info(f"  Observations:            {len(panel):,}")
    logger.info(f"  Unique institutions:     {panel['unitid'].nunique():,}")
    logger.info(f"  Years:                   {panel['year'].min()}-{panel['year'].max()}")
    logger.info(f"  Treated-state insts:     {panel[panel['ever_treated']==1]['unitid'].nunique():,}")
    logger.info(f"  Control-state insts:     {panel[panel['ever_treated']==0]['unitid'].nunique():,}")
    if "selective" in panel.columns:
        n_sel = panel[panel["selective"] == 1]["unitid"].nunique()
        logger.info(f"  Selective insts (tier<=3): {n_sel:,}")
