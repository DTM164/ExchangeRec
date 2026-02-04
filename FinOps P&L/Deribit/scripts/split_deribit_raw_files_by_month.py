"""
Split Deribit master transaction logs into monthly raw files (2025/2026).

Source:
  G:\\Shared drives\\Financial Ops Documents\\Dans Folder\\Quantity Walk\\Deribit\\Raw Files\\<Account>\\transaction_log-UID-ASSET-*.csv

Output:
  G:\\Shared drives\\Financial Ops Documents\\Dans Folder\\Quantity Walk\\Deribit\\PNL 2025\\<MM. Month>\\Raw Files\\<Account>\\
  G:\\Shared drives\\Financial Ops Documents\\Dans Folder\\Quantity Walk\\Deribit\\PNL 2026\\<MM. Month>\\Raw Files\\<Account>\\
"""

from __future__ import annotations

import argparse
import re
from datetime import datetime
from pathlib import Path

import pandas as pd


DEFAULT_RAW_ROOT = Path(
    r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Deribit\Raw Files"
)
DEFAULT_DERIBIT_ROOT = DEFAULT_RAW_ROOT.parent


def _month_folder_name(year: int, month: int) -> str:
    return datetime(year, month, 1).strftime("%m. %B")


def _parse_uid_asset(filename: str) -> tuple[str | None, str | None]:
    match = re.match(r"transaction_log-(\d+)-([A-Z0-9]+)-", filename)
    if not match:
        return None, None
    return match.group(1), match.group(2)


def split_master_files(
    raw_root: Path,
    deribit_root: Path,
    start_year: int,
    end_year: int,
    dry_run: bool,
) -> None:
    accounts = [p for p in raw_root.iterdir() if p.is_dir()]
    if not accounts:
        raise FileNotFoundError(f"No account folders found under {raw_root}")

    for account_dir in accounts:
        account_name = account_dir.name
        csv_files = sorted(account_dir.glob("*.csv"))
        if not csv_files:
            continue

        for csv_path in csv_files:
            df = pd.read_csv(csv_path)
            if "Date" not in df.columns:
                continue

            df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
            df = df[df["Date"].notna()]
            if df.empty:
                continue

            df = df[(df["Date"].dt.year >= start_year) & (df["Date"].dt.year <= end_year)]
            if df.empty:
                continue

            uid, asset = _parse_uid_asset(csv_path.name)
            for (year, month), df_month in df.groupby(
                [df["Date"].dt.year, df["Date"].dt.month]
            ):
                if year < start_year or year > end_year:
                    continue

                month_folder = _month_folder_name(year, month)
                month_root = deribit_root / f"PNL {year}" / month_folder
                out_dir = month_root / "Raw Files" / account_name
                out_name = (
                    f"transaction_log-{uid}-{asset}-{year:04d}-{month:02d}.csv"
                    if uid and asset
                    else f"{csv_path.stem}-{year:04d}-{month:02d}.csv"
                )
                out_path = out_dir / out_name

                if dry_run:
                    print(f"[DRY RUN] {out_path} <- {len(df_month):,} rows")
                    continue

                out_dir.mkdir(parents=True, exist_ok=True)
                df_month.sort_values("Date").to_csv(out_path, index=False)
                print(f"Wrote {out_path} ({len(df_month):,} rows)")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Split Deribit master transaction logs into monthly raw files."
    )
    parser.add_argument(
        "--raw-root",
        type=Path,
        default=DEFAULT_RAW_ROOT,
        help="Root folder with master Deribit raw files (account subfolders).",
    )
    parser.add_argument(
        "--deribit-root",
        type=Path,
        default=DEFAULT_DERIBIT_ROOT,
        help="Deribit root folder (where PNL 2025/2026 folders will be created).",
    )
    parser.add_argument("--start-year", type=int, default=2025, help="Start year.")
    parser.add_argument("--end-year", type=int, default=2026, help="End year.")
    parser.add_argument("--dry-run", action="store_true", help="Preview outputs only.")
    args = parser.parse_args()

    split_master_files(
        raw_root=args.raw_root,
        deribit_root=args.deribit_root,
        start_year=args.start_year,
        end_year=args.end_year,
        dry_run=args.dry_run,
    )


if __name__ == "__main__":
    main()
