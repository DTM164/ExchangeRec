"""Check USDC_MM BTC data for opening balance context."""

import pandas as pd

f = (
    r"C:\Users\DanPeterson\Downloads"
    r"\transaction_log-303755-BTC-3_1_2023, 5_00_00 AM_3_10_2026, 1_37_03 PM.csv"
)
df = pd.read_csv(f)
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
print("USDC_MM BTC download:")
print(f"  Rows: {len(df)}, Range: {df['Date'].min()} to {df['Date'].max()}")

jan = df[(df["Date"].dt.year == 2026) & (df["Date"].dt.month == 1)]
feb = df[(df["Date"].dt.year == 2026) & (df["Date"].dt.month == 2)]
print(f"  Jan 2026 rows: {len(jan)}")
print(f"  Feb 2026 rows: {len(feb)}")

before_feb = df[df["Date"] < pd.Timestamp("2026-02-01")]
print(f"  Rows before Feb 2026: {len(before_feb)}")
if not before_feb.empty:
    last_pre = before_feb.sort_values("Date").iloc[-1]
    print(f"  Last pre-Feb balance: {last_pre['Balance']} on {last_pre['Date']}")

first_row = df.sort_values("Date").iloc[0]
print(f"  First row: Date={first_row['Date']} Balance={first_row['Balance']}")

# Show first few Feb rows
if not feb.empty:
    print("\n  First 5 Feb rows:")
    for _, row in feb.sort_values("Date").head(5).iterrows():
        print(f"    {row['Date']}  {row['Type']}  Change={row['Change']}  Balance={row['Balance']}")
