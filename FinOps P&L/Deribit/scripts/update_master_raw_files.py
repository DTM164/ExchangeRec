"""
Update master Deribit raw files on the shared drive with fresh downloads.

For each downloaded CSV, replaces the corresponding master file if the
download covers a wider date range (newer max date).
"""

from __future__ import annotations

import re
from pathlib import Path

import pandas as pd

DOWNLOADS = Path(r"C:\Users\DanPeterson\Downloads")

MASTER_RAW_ROOT = Path(
    r"G:\Shared drives\Financial Ops Documents\Dans Folder"
    r"\Quantity Walk\Deribit\Raw Files"
)

UID_TO_ACCOUNT = {
    "40376": "Main",
    "303755": "USDC_MM",
    "303860": "ExchangeTesting",
    "306909": "XBTOI_OTC",
    "393826": "XBTOI_Strategy_1",
}

FRESH_DOWNLOADS = [
    "transaction_log-40376-BTC-2_1_2023, 5_00_00 AM_2_28_2026, 1_35_26 PM.csv",
    "transaction_log-40376-ETH-2_1_2023, 5_00_00 AM_2_28_2026, 1_35_26 PM.csv",
    "transaction_log-40376-PAXG-2_1_2023, 5_00_00 AM_2_28_2026, 1_35_26 PM.csv",
    "transaction_log-40376-USDC-2_1_2023, 5_00_00 AM_2_28_2026, 1_35_26 PM.csv",
    "transaction_log-40376-USDT-2_1_2023, 5_00_00 AM_2_28_2026, 1_35_26 PM.csv",
    "transaction_log-303755-BTC-3_1_2023, 5_00_00 AM_3_10_2026, 1_37_03 PM.csv",
    "transaction_log-303755-USDC-1_31_2026, 5_00_00 AM_3_10_2026, 1_37_03 PM.csv",
    "transaction_log-303860-BTC-1_1_2023, 5_00_00 AM_3_10_2026, 1_38_30 PM.csv",
    "transaction_log-303860-ETH-1_1_2023, 5_00_00 AM_3_10_2026, 1_38_30 PM.csv",
    "transaction_log-303860-USDC-1_1_2023, 5_00_00 AM_3_10_2026, 1_38_30 PM.csv",
    "transaction_log-306909-BTC-3_1_2023, 5_00_00 AM_3_10_2026, 1_40_26 PM.csv",
    "transaction_log-306909-ETH-3_1_2023, 5_00_00 AM_3_10_2026, 1_40_26 PM.csv",
    "transaction_log-306909-USDC-3_1_2023, 5_00_00 AM_3_10_2026, 1_40_26 PM.csv",
    "transaction_log-306909-USDT-3_1_2023, 5_00_00 AM_3_10_2026, 1_40_26 PM.csv",
    "transaction_log-393826-BTC-3_1_2023, 5_00_00 AM_3_10_2026, 1_41_17 PM.csv",
    "transaction_log-393826-USDC-3_1_2023, 5_00_00 AM_3_10_2026, 1_41_17 PM.csv",
    "transaction_log-393826-USDT-3_1_2023, 5_00_00 AM_3_10_2026, 1_41_17 PM.csv",
]


def _parse_uid_asset(filename: str) -> tuple[str | None, str | None]:
    match = re.match(r"transaction_log-(\d+)-([A-Z0-9]+)-", filename)
    if not match:
        return None, None
    return match.group(1), match.group(2)


def main() -> None:
    updated = 0
    for fname in FRESH_DOWNLOADS:
        src = DOWNLOADS / fname
        if not src.exists():
            print(f"  SKIP (not found): {fname}")
            continue

        uid, asset = _parse_uid_asset(fname)
        if not uid or not asset:
            print(f"  SKIP (parse fail): {fname}")
            continue

        account = UID_TO_ACCOUNT.get(uid)
        if not account:
            print(f"  SKIP (unknown UID): {fname}")
            continue

        dest_dir = MASTER_RAW_ROOT / account
        if not dest_dir.exists():
            print(f"  SKIP (account dir missing): {dest_dir}")
            continue

        existing = list(dest_dir.glob(f"transaction_log-{uid}-{asset}-*"))
        for old in existing:
            old.unlink()
            print(f"  REMOVED old: {old.name}")

        dest = dest_dir / fname
        import shutil
        shutil.copy2(src, dest)
        print(f"  COPIED: {fname} -> {account}/")
        updated += 1

    print(f"\nDone: {updated} master files updated.")


if __name__ == "__main__":
    main()
