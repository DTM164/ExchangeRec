"""Check Jan split raw file and old master for USDC_MM USDC closing balance."""

import pandas as pd

# Jan split raw file
jan_raw = (
    r"G:\Shared drives\Financial Ops Documents\Dans Folder"
    r"\Quantity Walk\Deribit\PNL 2026\01. January"
    r"\Raw Files\USDC_MM\transaction_log-303755-USDC-2026-01.csv"
)
df = pd.read_csv(jan_raw)
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
print(f"Jan raw USDC_MM/USDC: {len(df)} rows")
print(f"Date range: {df['Date'].min()} to {df['Date'].max()}")
last = df.sort_values("Date").iloc[-1]
print(f"Last row: Date={last['Date']} Balance={last['Balance']}")
print()

# Check if there's still an old master file in local data/raw
import os
local_raw = r"C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Deribit\data\raw"
print("Local data/raw files:")
for f in sorted(os.listdir(local_raw)):
    if "303755" in f:
        path = os.path.join(local_raw, f)
        df2 = pd.read_csv(path)
        df2["Date"] = pd.to_datetime(df2["Date"], errors="coerce")
        print(f"  {f}: {len(df2)} rows, {df2['Date'].min()} to {df2['Date'].max()}")
