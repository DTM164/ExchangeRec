import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
import pandas as pd

files = [
    r"c:\Users\DanPeterson\Downloads\Bybit-Spot-TradeHistory-1735707600-1748750399 (1).csv",
    r"c:\Users\DanPeterson\Downloads\Bybit-Spot-TradeHistory-1748750400-1751342399 (1).csv",
    r"c:\Users\DanPeterson\Downloads\Bybit-Spot-TradeHistory-1751342400-1767243599 (2).csv",
]

all_dfs = []
for f in files:
    df = pd.read_csv(f, low_memory=False)
    df["_source_file"] = f.split("\\")[-1]
    all_dfs.append(df)

combined = pd.concat(all_dfs, ignore_index=True)
print(f"Total rows: {len(combined)}")
print(f"Unique pairs: {sorted(combined['Spot Pairs'].unique())}")
print(f"Unique directions: {sorted(combined['Direction'].unique())}")

ts_col = "Timestamp (UTC)"
print(f"Timestamp range: {combined[ts_col].iloc[-1]} to {combined[ts_col].iloc[0]}")

grp = combined.groupby(["Spot Pairs", "Direction"]).agg(
    count=("Transaction ID", "count"),
    total_value=("Filled Value", "sum"),
    total_qty=("Filled Quantity", "sum"),
).reset_index()
print()
print(grp.to_string())

print()
print("Fee columns sample:")
print(combined[["feeCoin", "ExecFeeV2", "Fees"]].head(10).to_string())
print()
print("feeCoin unique:", combined["feeCoin"].unique())

# Parse dates to get month breakdown
combined["_ts_parsed"] = pd.to_datetime(combined[ts_col], format="mixed", dayfirst=False)
combined["_month"] = combined["_ts_parsed"].dt.strftime("%Y-%m")
print()
print("Monthly breakdown:")
mgrp = combined.groupby(["_month", "Spot Pairs", "Direction"]).agg(
    count=("Transaction ID", "count"),
    total_value=("Filled Value", "sum"),
    total_qty=("Filled Quantity", "sum"),
).reset_index()
print(mgrp.to_string())
