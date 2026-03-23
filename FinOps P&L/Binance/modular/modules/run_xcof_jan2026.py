"""
XCOF Binance Quantity Walk - Jan 2026 (One-Off Spot Check)
==========================================================

Standalone runner that:
1. Patches all pipeline modules to use XCOF account mappings and G: Drive paths
2. Extracts XCOF ZIPs into standardized Raw Files/ folder
3. Builds prices.csv via Binance Vision klines
4. Runs the full pipeline: statements -> activities -> Excel builder -> reconcile
5. Outputs everything to the XCOF source folder

Usage:
  python run_xcof_jan2026.py
  python run_xcof_jan2026.py --skip-prices       # if prices.csv already exists
  python run_xcof_jan2026.py --skip-prep          # if Raw Files/ already extracted
  python run_xcof_jan2026.py --out-version 2      # set workbook version suffix
"""

from __future__ import annotations

import json
import sys
import shutil
import argparse
from pathlib import Path
from datetime import datetime

# ---------------------------------------------------------------------------
# 0) Load XCOF config
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
CONFIG_DIR = SCRIPT_DIR.parent / "config"
XCOF_CONFIG_PATH = CONFIG_DIR / "xcof_config.json"

with open(XCOF_CONFIG_PATH, "r") as f:
    XCOF_CONFIG = json.load(f)

XCOF_ACCOUNT_MAPPING = XCOF_CONFIG["account_mapping"]
XCOF_BASE = Path(XCOF_CONFIG["paths"]["gdrive_base"])
XCOF_STABLECOINS = set(XCOF_CONFIG["stablecoins"])
XCOF_NO_PRICE_TOKENS = set(XCOF_CONFIG.get("no_price_tokens", []))

MONTH = "2026-01"

# The XCOF folder is flat (not PNL 2025/01. January structure).
# Everything lives directly in the Binance Extract Spot check folder.
# We point all modules to this folder as the "month folder".
XCOF_MONTH_FOLDER = XCOF_BASE


def _xcof_get_month_path(month_str: str) -> Path:
    """Override: always return the XCOF base folder for 2026-01."""
    if month_str == MONTH:
        return XCOF_MONTH_FOLDER
    # For prior month (2025-12), there is no XCOF folder - return a non-existent path
    # so prior-day-snapshot lookups gracefully skip.
    return XCOF_MONTH_FOLDER / "__no_prior_month__"


# ---------------------------------------------------------------------------
# 1) Monkey-patch modules BEFORE importing pipeline functions
# ---------------------------------------------------------------------------
# We must patch the modules' globals so that when their functions run,
# they see XCOF paths and account mappings instead of XBTOI ones.

# First, import the modules (this triggers their config reads, which is fine -
# we will overwrite the resulting globals immediately after).
import load_statements
import load_activities_v2
import reconcile_quantity_walk
import build_quantity_walk_v8
import build_price_table_binance

# --- load_statements ---
load_statements.ACCOUNT_MAPPING = XCOF_ACCOUNT_MAPPING
load_statements.CONFIG["account_mapping"] = XCOF_ACCOUNT_MAPPING
load_statements.GDRIVE_BASE_2025 = str(XCOF_BASE)
load_statements.GDRIVE_BASE_2026 = str(XCOF_BASE)
# Override MONTH_FOLDERS so "2026-01" resolves to our flat folder
load_statements.MONTH_FOLDERS["2026-01"] = ("2026", ".")

# --- load_activities_v2 ---
load_activities_v2.ACCOUNT_MAPPING = XCOF_ACCOUNT_MAPPING
load_activities_v2.CONFIG["account_mapping"] = XCOF_ACCOUNT_MAPPING
load_activities_v2.GDRIVE_BASE_2025 = str(XCOF_BASE)
load_activities_v2.GDRIVE_BASE_2026 = str(XCOF_BASE)
load_activities_v2.MONTH_FOLDERS["2026-01"] = ("2026", ".")
# MASTER_RAW_ROOT: point to XCOF folder (no master exports for XCOF, but prevents errors)
load_activities_v2.MASTER_RAW_ROOT = XCOF_BASE

# --- reconcile_quantity_walk ---
reconcile_quantity_walk.ACCOUNT_MAPPING = XCOF_ACCOUNT_MAPPING
reconcile_quantity_walk.GDRIVE_BASE_2025 = str(XCOF_BASE)
reconcile_quantity_walk.GDRIVE_BASE_2026 = str(XCOF_BASE)
reconcile_quantity_walk.MONTH_FOLDERS["2026-01"] = ("2026", ".")

# --- build_quantity_walk_v8 ---
build_quantity_walk_v8.ACCOUNT_MAPPING = XCOF_ACCOUNT_MAPPING
build_quantity_walk_v8.config["account_mapping"] = XCOF_ACCOUNT_MAPPING
build_quantity_walk_v8.GDRIVE_BASE = XCOF_BASE
build_quantity_walk_v8.MASTER_RAW_ROOT = XCOF_BASE
build_quantity_walk_v8.STABLECOINS = XCOF_STABLECOINS
build_quantity_walk_v8.get_month_path = _xcof_get_month_path

# --- build_price_table_binance ---
build_price_table_binance.GDRIVE_BASE = XCOF_BASE
build_price_table_binance.STABLECOINS = XCOF_STABLECOINS
build_price_table_binance.NO_PRICE_TOKENS = XCOF_NO_PRICE_TOKENS
build_price_table_binance.get_month_path = _xcof_get_month_path

# Now import the functions we need
from load_statements import load_month_balances
from load_activities_v2 import load_month_activities
from build_quantity_walk_v8 import load_raw_files, write_excel, load_prices, load_pricing_data_bn, load_pricing_data_tx_time
from reconcile_quantity_walk import reconcile_month
from build_price_table_binance import build_prices_csv, write_prices_csv
from prep_xcof_raw_files import prep_raw_files


def _seed_asset_hint(month_folder: Path):
    """
    Create a minimal 'prices_prebinance_backup_*.csv' so the price builder's
    asset scanner uses ONLY statement assets instead of scanning the huge
    transaction records CSV (62K+ rows with hundreds of trading symbols).
    """
    import pandas as pd
    raw_dir = month_folder / "Raw Files"
    assets = set()
    for stmt_file in ["statement_spot.csv", "statement_um_asset.csv", "statement_cross_margin.csv",
                       "statement_funding.csv", "statement_cm_asset.csv"]:
        p = raw_dir / stmt_file
        if p.exists():
            try:
                df = pd.read_csv(p, usecols=["Asset"])
                assets.update(str(a).upper() for a in df["Asset"].dropna().unique())
            except Exception:
                pass
    if not assets:
        return
    # Write a minimal CSV with just the Asset column
    seed_path = month_folder / "prices_prebinance_backup_seed.csv"
    rows = [{"Asset": a} for a in sorted(assets)]
    pd.DataFrame(rows).to_csv(seed_path, index=False)
    print(f"  [SEED] Created asset hint with {len(assets)} assets: {sorted(assets)}")


def run(skip_prep: bool = False, skip_prices: bool = False, out_version: int = 1, skip_reconcile: bool = False):
    print("=" * 70)
    print("  XCOF Binance Quantity Walk - Jan 2026 (Spot Check)")
    print("=" * 70)
    print(f"  Config:  {XCOF_CONFIG_PATH}")
    print(f"  Source:  {XCOF_BASE}")
    print(f"  Month:   {MONTH}")
    print(f"  Accounts: {XCOF_ACCOUNT_MAPPING}")
    print()

    # --- Step 1: Prep raw files ---
    if not skip_prep:
        print("\n[STEP 1] Preparing raw files from XCOF ZIPs...")
        prep_raw_files(XCOF_BASE, MONTH)
    else:
        print("\n[STEP 1] Skipped (--skip-prep)")

    # --- Step 2: Build prices.csv ---
    if not skip_prices:
        print("\n[STEP 2] Building prices.csv via Binance Vision klines...")
        # Create a minimal "backup" prices CSV with ONLY the assets from statements.
        # This prevents the scanner from reading the 62K-row TX records and trying
        # to fetch klines for hundreds of trading symbols.
        _seed_asset_hint(XCOF_MONTH_FOLDER)
        try:
            out_path = write_prices_csv(MONTH)
            print(f"  [OK] prices.csv written to {out_path}")
        except Exception as e:
            print(f"  [WARN] Price table build failed: {e}")
            print("         Pipeline will continue; USD values may be incomplete.")
    else:
        print("\n[STEP 2] Skipped (--skip-prices)")

    # --- Step 3: Load statements -> balances.csv ---
    print("\n[STEP 3] Loading statements -> balances.csv...")
    load_month_balances(MONTH, dry_run=False)

    # --- Step 4: Load activities -> activities.csv ---
    print("\n[STEP 4] Loading activities -> activities.csv...")
    load_month_activities(MONTH, dry_run=False)

    # --- Step 5: Build Excel workbook ---
    print("\n[STEP 5] Building Quantity Walk Excel workbook...")
    raw_data = load_raw_files(MONTH)

    # CRITICAL FIX: Force prev_date_str to Dec 31 for start equity.
    # The XCOF statements already include Dec 31 rows (prior-month snapshot),
    # but load_raw_files didn't find a separate prior-month folder so it
    # didn't set prev_date_str. Without this, start equity uses Jan 1 (wrong).
    if "prev_date_str" not in raw_data or raw_data.get("prev_date_str") == "20260101":
        raw_data["prev_date_str"] = "20251231"
        print("  [FIX] Set prev_date_str=20251231 (prior month-end for start equity)")

    prices_df = load_prices(MONTH)
    pricing_bn_df = load_pricing_data_bn(MONTH)
    pricing_tx_df = load_pricing_data_tx_time(MONTH)

    out_name = f"Binance_Quantity_Walk_XCOF_202601_v{out_version}.xlsx"
    out_path = XCOF_MONTH_FOLDER / out_name

    # Write to local temp first, then copy (avoids partial writes on G: Drive)
    tmp_dir = SCRIPT_DIR.parent / "data" / "intermediate"
    tmp_dir.mkdir(parents=True, exist_ok=True)
    tmp_path = tmp_dir / f"__tmp_{out_name}"

    write_excel(MONTH, raw_data, prices_df, tmp_path, pricing_bn_df=pricing_bn_df, pricing_tx_df=pricing_tx_df)
    shutil.copy2(tmp_path, out_path)
    try:
        tmp_path.unlink(missing_ok=True)
    except Exception:
        pass

    print(f"\n  [OK] Workbook: {out_path}")

    # --- Step 6: Reconcile ---
    if not skip_reconcile:
        print("\n[STEP 6] Reconciling (Opening + Activity = Closing)...")
        reconcile_month(MONTH, dry_run=False)
    else:
        print("\n[STEP 6] Skipped (--skip-reconcile)")

    print("\n" + "=" * 70)
    print(f"  DONE: XCOF Jan 2026 Quantity Walk")
    print(f"  Output: {out_path}")
    print("=" * 70)


def main():
    parser = argparse.ArgumentParser(description="XCOF Binance Quantity Walk - Jan 2026 (Spot Check)")
    parser.add_argument("--skip-prep", action="store_true", help="Skip ZIP extraction (Raw Files already prepared)")
    parser.add_argument("--skip-prices", action="store_true", help="Skip price table build (prices.csv already exists)")
    parser.add_argument("--skip-reconcile", action="store_true", help="Skip reconciliation step")
    parser.add_argument("--out-version", type=int, default=1, help="Output workbook version suffix (default: 1)")
    args = parser.parse_args()

    run(
        skip_prep=args.skip_prep,
        skip_prices=args.skip_prices,
        out_version=args.out_version,
        skip_reconcile=args.skip_reconcile,
    )


if __name__ == "__main__":
    main()
