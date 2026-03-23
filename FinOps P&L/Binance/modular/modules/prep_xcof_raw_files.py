"""
Prep XCOF Raw Files
===================
Extracts XCOF Binance statement ZIPs and transaction records into the
standardized `Raw Files/` folder structure expected by the pipeline.

Source: G:\...\Binance Extract Spot check\  (raw ZIPs from Binance)
Target: G:\...\Binance Extract Spot check\Raw Files\  (standardized CSVs)

Mapping:
  Account Statement_Spot_*.zip            -> statement_spot.csv
  Account Statement_USD-M Futures Asset   -> statement_um_asset.csv
  Account Statement_USD-M Futures Pos     -> statement_um_position.csv
  Account Statement_Cross Margin_*.zip    -> statement_cross_margin.csv
  Account Statement_Funding_*.zip         -> statement_funding.csv
  Account Statement_Coin-M Futures Asset  -> statement_cm_asset.csv
  Transaction Records ZIP                 -> activity_transaction_records_2026-01.csv
"""

from __future__ import annotations

import os
import sys
import zipfile
from pathlib import Path
from datetime import datetime

import pandas as pd


# ZIP filename fragment -> target CSV name
STATEMENT_MAP = {
    "Statement_Spot_":                  "statement_spot.csv",
    "Futures Asset_":                   "statement_um_asset.csv",
    "Futures Position_":                "statement_um_position.csv",
    "Cross Margin_":                    "statement_cross_margin.csv",
    "Statement_Funding_":               "statement_funding.csv",
    "Coin-M Futures Asset_":            "statement_cm_asset.csv",
    "Isolated Margin_":                 "statement_isolated_margin.csv",
    "Earn_":                            "statement_earn.csv",
    "Options Asset_":                   "statement_opt_asset.csv",
    "Options Position_":                "statement_opt_position.csv",
    "Coin-M Futures Position_":         "statement_cm_position.csv",
}

# Disambiguation: USD-M vs Coin-M for "Futures Asset" and "Futures Position"
# We resolve by checking if "Coin-M" is in the filename
USD_M_ASSET_TARGET = "statement_um_asset.csv"
USD_M_POS_TARGET = "statement_um_position.csv"
CM_ASSET_TARGET = "statement_cm_asset.csv"
CM_POS_TARGET = "statement_cm_position.csv"


def _classify_statement_zip(filename: str) -> str | None:
    """Return the target CSV name for a given statement ZIP filename."""
    fn = filename

    # Coin-M must be checked before generic "Futures" matches
    if "Coin-M Futures Asset" in fn:
        return CM_ASSET_TARGET
    if "Coin-M Futures Position" in fn:
        return CM_POS_TARGET

    # USD-M Futures (the filename contains a special S-circle character)
    if "Futures Asset" in fn and "Coin-M" not in fn:
        return USD_M_ASSET_TARGET
    if "Futures Position" in fn and "Coin-M" not in fn:
        return USD_M_POS_TARGET

    # Everything else
    for fragment, target in STATEMENT_MAP.items():
        if fragment in fn:
            return target

    return None


def _is_transaction_records_zip(filename: str) -> bool:
    """Heuristic: TX records ZIP has a hash-like filename, not 'Account Statement'."""
    return (
        filename.endswith(".zip")
        and "Account Statement" not in filename
        and "Profit" not in filename
    )


def prep_raw_files(source_dir: str | Path, month_str: str = "2026-01") -> Path:
    """
    Extract XCOF raw ZIPs into Raw Files/ subfolder.

    Returns the path to the Raw Files folder.
    """
    source_dir = Path(source_dir)
    raw_dir = source_dir / "Raw Files"
    raw_dir.mkdir(parents=True, exist_ok=True)

    print(f"\n{'='*60}")
    print(f"  XCOF Raw File Preparation: {month_str}")
    print(f"{'='*60}")
    print(f"  Source: {source_dir}")
    print(f"  Target: {raw_dir}")

    extracted = 0

    # --- Statement ZIPs ---
    for f in sorted(source_dir.iterdir()):
        if not f.name.endswith(".zip"):
            continue

        target_name = _classify_statement_zip(f.name)
        if target_name is not None:
            target_path = raw_dir / target_name
            try:
                with zipfile.ZipFile(f, "r") as z:
                    csvs = [n for n in z.namelist() if n.lower().endswith(".csv")]
                    if not csvs:
                        print(f"  [SKIP] {f.name}: no CSVs inside")
                        continue
                    # Read and write (handles encoding)
                    with z.open(csvs[0]) as src:
                        df = pd.read_csv(src, encoding="utf-8-sig")
                    if len(df) == 0:
                        print(f"  [SKIP] {f.name}: empty CSV ({target_name})")
                        continue
                    df.to_csv(target_path, index=False)
                    print(f"  [OK]   {f.name} -> {target_name} ({len(df)} rows)")
                    extracted += 1
            except Exception as e:
                print(f"  [ERR]  {f.name}: {e}")
            continue

        # --- Transaction Records ZIP ---
        if _is_transaction_records_zip(f.name):
            target_path = raw_dir / f"activity_transaction_records_{month_str}.csv"
            try:
                with zipfile.ZipFile(f, "r") as z:
                    csvs = [n for n in z.namelist() if n.lower().endswith(".csv")]
                    if not csvs:
                        print(f"  [SKIP] {f.name}: no CSVs inside")
                        continue
                    # Concat all CSV parts (TX records can be split)
                    parts = []
                    for csv_name in csvs:
                        with z.open(csv_name) as src:
                            part = pd.read_csv(src, encoding="utf-8-sig")
                            parts.append(part)
                    df = pd.concat(parts, ignore_index=True)

                    # Filter to target month
                    if "UTC_Time" in df.columns:
                        df["UTC_Time"] = pd.to_datetime(df["UTC_Time"], errors="coerce")
                        year, month = map(int, month_str.split("-"))
                        start = datetime(year, month, 1)
                        # Include prior-day (Dec 31) for opening snapshot alignment
                        from datetime import timedelta
                        start_inclusive = start - timedelta(days=1)
                        end_exclusive = datetime(year, month + 1 if month < 12 else 1, 1)
                        if month == 12:
                            end_exclusive = datetime(year + 1, 1, 1)
                        df = df[
                            (df["UTC_Time"] >= start_inclusive) &
                            (df["UTC_Time"] < end_exclusive)
                        ]

                    df.to_csv(target_path, index=False)
                    print(f"  [OK]   {f.name} -> activity_transaction_records_{month_str}.csv ({len(df)} rows)")
                    extracted += 1
            except Exception as e:
                print(f"  [ERR]  {f.name}: {e}")

    print(f"\n  Extracted {extracted} files to {raw_dir}")
    return raw_dir


if __name__ == "__main__":
    source = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\Jan\Binance Extract Spot check"
    prep_raw_files(source, "2026-01")
