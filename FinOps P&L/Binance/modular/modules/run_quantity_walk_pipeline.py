"""
Run Quantity Walk Pipeline (one command)
========================================

This script is the reproducible, audit-grade "one prompt" runner.

It runs, in order:
1) Statement Loader (writes balances.csv to the month folder)
2) Activity Loader v2 (writes activities.csv to the month folder)
3) Quantity Walk Excel builder (writes Binance_Quantity_Walk_YYYYMM_vN.xlsx)
4) Reconcile check (confirms Opening + Activity = Closing, variances near/at zero)

Usage:
  python run_quantity_walk_pipeline.py --month 2025-06 --out-version 9
"""

from __future__ import annotations

import argparse
from pathlib import Path
import zipfile
from datetime import datetime
import shutil

import pandas as pd

from load_activities_v2 import load_month_activities
from reconcile_quantity_walk import reconcile_month
from build_quantity_walk_v8 import (
    get_month_path,
    load_prices,
    load_pricing_data_bn,
    load_pricing_data_tx_time,
    load_raw_files,
    write_excel,
)
from load_statements import load_month_balances


def _month_bounds(month: str) -> tuple[datetime, datetime]:
    year, m = map(int, month.split("-"))
    start = datetime(year, m, 1)
    # Use end-exclusive bound to avoid accidentally dropping most of month-end day.
    next_month_start = (pd.Timestamp(start) + pd.offsets.MonthBegin(1)).to_pydatetime()
    return start, next_month_start


def _find_latest_transaction_records_zip(master_raw_dir: Path) -> Path | None:
    """
    Find the most recently modified ZIP in the master raw directory root that looks like a
    Transaction Records export (Assets History).
    """
    if not master_raw_dir.exists():
        return None
    zips = sorted(master_raw_dir.glob("*.zip"), key=lambda p: p.stat().st_mtime, reverse=True)
    for z in zips:
        try:
            with zipfile.ZipFile(z, "r") as zz:
                names = zz.namelist()
                if not names:
                    continue
                # Heuristic: the export is usually split into multiple UUID csv parts
                if not any(n.lower().endswith(".csv") for n in names):
                    continue
                # Peek header from first CSV
                first = next(n for n in names if n.lower().endswith(".csv"))
                head = zz.open(first).read(2048).decode("utf-8", "replace").lstrip("\ufeff")
                if all(k in head for k in ["User_ID", "UTC_Time", "Account", "Operation", "Coin", "Change"]):
                    return z
        except Exception:
            continue
    return None


def ensure_monthly_transaction_records(month: str, force: bool = False) -> Path | None:
    """
    Ensure a month-stamped Transaction Records slice exists in the month Raw Files folder.
    If missing, slice it from the latest Transaction Records ZIP in master Raw Files.
    """
    month_dir = get_month_path(month)
    raw_dir = month_dir / "Raw Files"
    raw_dir.mkdir(parents=True, exist_ok=True)
    out_month = raw_dir / f"activity_transaction_records_{month}.csv"
    out_legacy = raw_dir / "activity_transaction_records.csv"
    if out_month.exists() and not force:
        return out_month
    # If the legacy filename exists (created by earlier versions), create the month-stamped copy
    # without altering the legacy file.
    if out_legacy.exists():
        shutil.copy2(out_legacy, out_month)
        return out_month

    master_raw_dir = month_dir.parent / "Raw Files"
    src_zip = _find_latest_transaction_records_zip(master_raw_dir)
    if src_zip is None:
        return None

    start, end_exclusive = _month_bounds(month)
    parts = []
    with zipfile.ZipFile(src_zip, "r") as z:
        for name in z.namelist():
            if not name.lower().endswith(".csv"):
                continue
            df = pd.read_csv(z.open(name), low_memory=False)
            parts.append(df)
    if not parts:
        return None

    df = pd.concat(parts, ignore_index=True)
    if "UTC_Time" not in df.columns:
        return None
    df["UTC_Time"] = pd.to_datetime(df["UTC_Time"], errors="coerce")
    df = df[df["UTC_Time"].notna()]
    df = df[(df["UTC_Time"] >= start) & (df["UTC_Time"] < end_exclusive)]
    if len(df) == 0:
        return None
    df.to_csv(out_month, index=False)
    return out_month


def ensure_year_transaction_records_slices(year: int, force: bool = True) -> list[Path]:
    """
    Create month-stamped Transaction Records slices for all months that exist as folders
    under the year root (e.g., PNL 2025/01. January ... 12. December).
    """
    out: list[Path] = []
    year_root = get_month_path(f"{year}-01").parent
    if not year_root.exists():
        return out

    for m in range(1, 13):
        month = f"{year}-{m:02d}"
        p = ensure_monthly_transaction_records(month, force=force)
        if p is not None:
            out.append(p)
    return out


def run_pipeline(month: str, out_version: int, skip_reconcile: bool = False) -> Path:
    # 0) Ensure Transaction Records monthly slice exists (used for futures-transfer backfill)
    ensure_monthly_transaction_records(month)

    # 1) Build balances.csv (applies USD-M Futures wallet-balance rule)
    load_month_balances(month, dry_run=False)

    # 2) Build activities.csv (drives Raw_Adjustments + transfer backfills)
    load_month_activities(month, dry_run=False)

    # 3) Build formulaic Excel workbook
    raw_data = load_raw_files(month)
    prices_df = load_prices(month)
    pricing_bn_df = load_pricing_data_bn(month)
    pricing_tx_df = load_pricing_data_tx_time(month)
    out_path = get_month_path(month) / f"Binance_Quantity_Walk_{month.replace('-', '')}_v{int(out_version)}.xlsx"
    # Write to a local temp path first, then copy to GDrive.
    # This avoids partial/corrupted XLSX files if the network share is slow or drops mid-write.
    tmp_dir = (Path(__file__).resolve().parent.parent / "data" / "intermediate")
    tmp_dir.mkdir(parents=True, exist_ok=True)
    tmp_path = tmp_dir / f"__tmp_Binance_Quantity_Walk_{month.replace('-', '')}_v{int(out_version)}.xlsx"
    write_excel(month, raw_data, prices_df, tmp_path, pricing_bn_df=pricing_bn_df, pricing_tx_df=pricing_tx_df)
    shutil.copy2(tmp_path, out_path)
    try:
        tmp_path.unlink(missing_ok=True)
    except Exception:
        pass

    # 4) Reconcile (physical check of quantity walk)
    if not skip_reconcile:
        reconcile_month(month, dry_run=False)

    return out_path


def main() -> None:
    parser = argparse.ArgumentParser(description="One-command Quantity Walk pipeline (activities -> Excel -> reconcile)")
    parser.add_argument("--month", required=True, help="Month in YYYY-MM format (e.g., 2025-01)")
    parser.add_argument("--out-version", type=int, default=13, help="Output workbook version suffix (default: 13)")
    parser.add_argument(
        "--force-tx-slice",
        action="store_true",
        help="Rebuild the month-stamped Transaction Records slice from the master ZIP (overwrites the month-stamped CSV).",
    )
    parser.add_argument(
        "--rebuild-tx-slices-year",
        type=int,
        default=None,
        help="Rebuild month-stamped Transaction Records slices for a full year (e.g., 2025) and exit.",
    )
    parser.add_argument("--skip-reconcile", action="store_true", help="Skip reconcile_month() verification step")
    args = parser.parse_args()

    if args.rebuild_tx_slices_year is not None:
        out = ensure_year_transaction_records_slices(args.rebuild_tx_slices_year, force=True)
        print(f"\n[DONE] Rebuilt Transaction Records month slices: {len(out)} file(s)")
        return

    # Ensure month-stamped Transaction Records slice exists (and optionally force rebuild)
    ensure_monthly_transaction_records(args.month, force=bool(args.force_tx_slice))

    out = run_pipeline(args.month, out_version=args.out_version, skip_reconcile=args.skip_reconcile)
    print(f"\n[DONE] Pipeline complete. Output: {out}")


if __name__ == "__main__":
    main()

