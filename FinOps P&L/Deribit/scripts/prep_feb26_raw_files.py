"""
Prepare Feb 2026 raw files from downloaded Deribit transaction logs.

Reads master CSVs from Downloads, filters to Feb 2026, writes monthly
raw files to the shared drive matching the Jan 2026 format:
  <output_root>/Raw Files/<Account>/transaction_log-<UID>-<ASSET>-2026-02.csv
"""

from __future__ import annotations

import re
from pathlib import Path

import pandas as pd

DOWNLOADS = Path(r"C:\Users\DanPeterson\Downloads")

OUTPUT_ROOT = Path(
    r"G:\Shared drives\Financial Ops Documents\Dans Folder"
    r"\Quantity Walk\Deribit\PNL 2026\02. February"
)

UID_TO_ACCOUNT = {
    "40376": "Main",
    "303755": "USDC_MM",
    "303860": "ExchangeTesting",
    "306909": "XBTOI_OTC",
    "393826": "XBTOI_Strategy_1",
}

TARGET_YEAR = 2026
TARGET_MONTH = 2


def _parse_uid_asset(filename: str) -> tuple[str | None, str | None]:
    match = re.match(r"transaction_log-(\d+)-([A-Z0-9]+)-", filename)
    if not match:
        return None, None
    return match.group(1), match.group(2)


def main() -> None:
    csv_files = sorted(DOWNLOADS.glob("transaction_log-*.csv"))
    if not csv_files:
        print("No transaction_log CSVs found in Downloads.")
        return

    raw_root = OUTPUT_ROOT / "Raw Files"
    written = 0
    skipped = 0

    for csv_path in csv_files:
        uid, asset = _parse_uid_asset(csv_path.name)
        if not uid or not asset:
            print(f"  SKIP (parse fail): {csv_path.name}")
            skipped += 1
            continue

        account = UID_TO_ACCOUNT.get(uid)
        if not account:
            print(f"  SKIP (unknown UID {uid}): {csv_path.name}")
            skipped += 1
            continue

        df = pd.read_csv(csv_path)
        if "Date" not in df.columns:
            print(f"  SKIP (no Date column): {csv_path.name}")
            skipped += 1
            continue

        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
        df = df[df["Date"].notna()]

        feb_mask = (df["Date"].dt.year == TARGET_YEAR) & (df["Date"].dt.month == TARGET_MONTH)
        df_feb = df[feb_mask].copy()

        if df_feb.empty:
            print(f"  SKIP (no Feb 2026 rows): {csv_path.name}  [{account}/{asset}]")
            skipped += 1
            continue

        df_feb = df_feb.sort_values("Date")

        out_dir = raw_root / account
        out_dir.mkdir(parents=True, exist_ok=True)
        out_name = f"transaction_log-{uid}-{asset}-2026-02.csv"
        out_path = out_dir / out_name
        df_feb.to_csv(out_path, index=False)
        print(f"  WROTE {out_path.name}  ({len(df_feb):,} rows)  [{account}/{asset}]")
        written += 1

    print(f"\nDone: {written} files written, {skipped} skipped.")
    print(f"Raw files at: {raw_root}")


if __name__ == "__main__":
    main()
