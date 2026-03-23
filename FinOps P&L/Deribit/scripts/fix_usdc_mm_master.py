"""
Fix USDC_MM master USDC file by combining Jan split data with new Feb download.

The downloaded USDC file starts from Jan 31 and misses earlier history.
We need the Jan data to establish the correct opening balance for Feb.
"""

import pandas as pd
from pathlib import Path

MASTER_DIR = Path(
    r"G:\Shared drives\Financial Ops Documents\Dans Folder"
    r"\Quantity Walk\Deribit\Raw Files\USDC_MM"
)

JAN_SPLIT = Path(
    r"G:\Shared drives\Financial Ops Documents\Dans Folder"
    r"\Quantity Walk\Deribit\PNL 2026\01. January"
    r"\Raw Files\USDC_MM\transaction_log-303755-USDC-2026-01.csv"
)

NEW_DOWNLOAD = Path(
    r"C:\Users\DanPeterson\Downloads"
    r"\transaction_log-303755-USDC-1_31_2026, 5_00_00 AM_3_10_2026, 1_37_03 PM.csv"
)

# Also pull in any older history from the Dec 2025 split if it exists
DEC_SPLIT_DIR = Path(
    r"G:\Shared drives\Financial Ops Documents\Dans Folder"
    r"\Quantity Walk\Deribit\PNL 2025"
)


def main():
    frames = []

    # 1. Load all monthly split files from PNL 2025 and PNL 2026 for USDC_MM USDC
    for year_dir in [
        Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Deribit\PNL 2025"),
        Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Deribit\PNL 2026"),
    ]:
        if not year_dir.exists():
            continue
        for month_dir in sorted(year_dir.iterdir()):
            if not month_dir.is_dir():
                continue
            usdc_mm_dir = month_dir / "Raw Files" / "USDC_MM"
            if not usdc_mm_dir.exists():
                continue
            for csv_file in usdc_mm_dir.glob("*303755*USDC*.csv"):
                df = pd.read_csv(csv_file)
                df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
                df = df[df["Date"].notna()]
                if not df.empty:
                    print(f"  Loaded split: {csv_file.name} ({len(df)} rows, {df['Date'].min()} to {df['Date'].max()})")
                    frames.append(df)

    # 2. Load the new download (Feb+ data)
    df_new = pd.read_csv(NEW_DOWNLOAD)
    df_new["Date"] = pd.to_datetime(df_new["Date"], errors="coerce")
    df_new = df_new[df_new["Date"].notna()]
    print(f"  Loaded download: {NEW_DOWNLOAD.name} ({len(df_new)} rows, {df_new['Date'].min()} to {df_new['Date'].max()})")
    frames.append(df_new)

    # 3. Combine and deduplicate
    combined = pd.concat(frames, ignore_index=True)
    combined["Date"] = pd.to_datetime(combined["Date"], errors="coerce")
    combined = combined.sort_values("Date")

    # Deduplicate by ID if available, otherwise by Date+Type+Change
    if "ID" in combined.columns:
        combined = combined.drop_duplicates(subset=["ID"], keep="last")
    else:
        combined = combined.drop_duplicates(subset=["Date", "Type", "Change"], keep="last")

    combined = combined.sort_values("Date").reset_index(drop=True)

    print(f"\n  Combined: {len(combined)} rows, {combined['Date'].min()} to {combined['Date'].max()}")
    print(f"  Last balance: {combined.iloc[-1]['Balance']}")

    # Check Jan closing
    jan_rows = combined[(combined["Date"].dt.year == 2026) & (combined["Date"].dt.month == 1)]
    if not jan_rows.empty:
        last_jan = jan_rows.sort_values("Date").iloc[-1]
        print(f"  Jan 2026 closing balance: {last_jan['Balance']} on {last_jan['Date']}")

    # 4. Remove old USDC file and save combined
    old_files = list(MASTER_DIR.glob("*303755*USDC*"))
    for old in old_files:
        old.unlink()
        print(f"  Removed: {old.name}")

    out_name = "transaction_log-303755-USDC-combined_through_2026-03.csv"
    out_path = MASTER_DIR / out_name
    combined.to_csv(out_path, index=False)
    print(f"\n  Wrote: {out_path}")
    print(f"  Total rows: {len(combined)}")


if __name__ == "__main__":
    main()
