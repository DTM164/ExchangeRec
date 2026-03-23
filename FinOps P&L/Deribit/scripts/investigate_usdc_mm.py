"""Investigate the USDC_MM opening balance gap for Feb 2026."""

import os
import pandas as pd

# Check the USDC_MM USDC file that starts from Jan 31
f1 = (
    r"C:\Users\DanPeterson\Downloads"
    r"\transaction_log-303755-USDC-1_31_2026, 5_00_00 AM_3_10_2026, 1_37_03 PM.csv"
)
df1 = pd.read_csv(f1)
df1["Date"] = pd.to_datetime(df1["Date"], errors="coerce")
print("=== Downloaded USDC_MM USDC (Jan 31 start) ===")
print(f"Rows: {len(df1)}")
print(f"Date range: {df1['Date'].min()} to {df1['Date'].max()}")
print(df1[["Date", "Type", "Change", "Balance"]].to_string())
print()

# Check what's in the master folder now
master = (
    r"G:\Shared drives\Financial Ops Documents"
    r"\Dans Folder\Quantity Walk\Deribit\Raw Files\USDC_MM"
)
print("=== Current Master USDC_MM files ===")
for f in sorted(os.listdir(master)):
    path = os.path.join(master, f)
    df = pd.read_csv(path)
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    print(f"\nFile: {f}")
    print(f"  Rows: {len(df)}, Date range: {df['Date'].min()} to {df['Date'].max()}")
    if "Balance" in df.columns:
        last_row = df.sort_values("Date").iloc[-1]
        print(f"  Last balance: {last_row['Balance']}")
        jan_rows = df[(df["Date"].dt.year == 2026) & (df["Date"].dt.month == 1)]
        if not jan_rows.empty:
            last_jan = jan_rows.sort_values("Date").iloc[-1]
            print(f"  Last Jan 2026 balance: {last_jan['Balance']} on {last_jan['Date']}")
        else:
            print("  No Jan 2026 rows")

# Check if there's an older USDC_MM USDC file with full history
old_files = [
    r"C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Deribit\data\raw"
    r"\transaction_log-306909-USDC-1_1_2023, 5_00_00 AM_1_15_2026, 3_56_35 AM.csv",
]
print("\n=== Jan FINAL raw data for USDC_MM ===")
jan_xlsx = (
    r"G:\Shared drives\Financial Ops Documents\Dans Folder"
    r"\Quantity Walk\Deribit\PNL 2026\01. January"
    r"\Deribit Quantity Walk Jan26 - FINAL.xlsx"
)
from openpyxl import load_workbook
wb = load_workbook(jan_xlsx, data_only=True)
ws = wb["Raw Data"]
print(f"Raw Data rows: {ws.max_row}")
# Find USDC_MM rows
for r in range(2, min(ws.max_row + 1, 5000)):
    acct = ws.cell(row=r, column=2).value
    token = ws.cell(row=r, column=3).value
    if acct == "USDC_MM":
        date_val = ws.cell(row=r, column=4).value
        type_val = ws.cell(row=r, column=5).value
        change = ws.cell(row=r, column=19).value
        balance = ws.cell(row=r, column=20).value
        print(f"  Row {r}: {acct} {token} {date_val} {type_val} Change={change} Balance={balance}")
