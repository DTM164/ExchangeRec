"""
Check UM Position statement for P&L data
"""

import pandas as pd
from pathlib import Path

path = Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\01. January\Raw Files\statement_um_position.csv")

df = pd.read_csv(path)
print(f"Columns: {list(df.columns)}")
print(f"Total rows: {len(df)}")
print(f"\nFirst 10 rows:")
print(df.head(10).to_string())

# Check for realized P&L
if 'Unrealized PNL' in df.columns:
    print(f"\n=== UNREALIZED PNL BY ACCOUNT ===")
    print(df.groupby('User ID')['Unrealized PNL'].sum())

# Show unique dates
print(f"\nUnique dates: {sorted(df['Date (UTC)'].unique())[:5]}... {sorted(df['Date (UTC)'].unique())[-5:]}")
