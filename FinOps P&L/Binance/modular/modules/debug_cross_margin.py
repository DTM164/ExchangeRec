"""
Debug Cross Margin USDT - Deep dive into trades
"""

import pandas as pd
from pathlib import Path
import json

CONFIG_PATH = Path(__file__).parent.parent / "config" / "config.json"
with open(CONFIG_PATH, 'r') as f:
    config = json.load(f)

ACCOUNT_MAPPING = config["account_mapping"]
raw_path = Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\01. January\Raw Files")

def analyze_cross_margin_trades():
    """Analyze Cross Margin trades for Galevan's USDT."""
    print("=" * 80)
    print("  CROSS MARGIN TRADES ANALYSIS")
    print("=" * 80)
    
    df = pd.read_csv(raw_path / "activity_trades_cross_margin.csv")
    print(f"\nColumns: {list(df.columns)}")
    
    # Filter for Galevan
    galevan_uid = 942106028
    galevan_df = df[df['User ID'] == galevan_uid]
    print(f"\nGalevan trades: {len(galevan_df)} rows")
    
    # Show first 5 rows
    print(f"\nFirst 5 rows:")
    print(galevan_df.head().to_string())
    
    # Cross margin trades use 'Symbol' (e.g., TURBOUSDT) not separate Base/Quote columns
    # Calculate USDT flow by parsing Symbol
    usdt_in = 0  # USDT received (from selling)
    usdt_out = 0  # USDT spent (on buying)
    usdt_fees = 0
    
    for _, row in galevan_df.iterrows():
        symbol = str(row['Symbol'])
        if symbol.endswith('USDT'):
            # Calculate USDT amount = Price * Quantity
            usdt_amount = row['Price'] * row['Quantity']
            
            if row['Side'] == 'BUY':
                # Buying base asset WITH USDT - USDT goes out
                usdt_out += usdt_amount
            else:  # SELL
                # Selling base asset FOR USDT - USDT comes in
                usdt_in += usdt_amount
        
        # Check if fees are in USDT
        if row.get('Commission Asset') == 'USDT':
            usdt_fees += row['Fee']
    
    print(f"\n=== USDT FLOW FROM CROSS MARGIN TRADES ===")
    print(f"  USDT received (from sells): {usdt_in:,.2f}")
    print(f"  USDT spent (on buys): {usdt_out:,.2f}")
    print(f"  USDT fees: {usdt_fees:,.2f}")
    print(f"  Net USDT: {usdt_in - usdt_out - usdt_fees:,.2f}")
    
    # Show unique symbols traded
    print(f"\n=== SYMBOLS TRADED ===")
    symbols = galevan_df['Symbol'].unique()
    for sym in symbols[:10]:  # Show first 10
        sym_df = galevan_df[galevan_df['Symbol'] == sym]
        buys = sym_df[sym_df['Side'] == 'BUY']['Quantity'].sum()
        sells = sym_df[sym_df['Side'] == 'SELL']['Quantity'].sum()
        print(f"  {sym}: Buy {buys:,.2f}, Sell {sells:,.2f}, Net {sells-buys:,.2f}")
    
    # Check if there's a P&L column
    if 'Realized Profit' in df.columns:
        print(f"\n=== REALIZED P&L ===")
        print(f"  Total: {galevan_df['Realized Profit'].sum():,.2f}")
    else:
        print(f"\n[INFO] No Realized Profit column in cross margin trades")

def check_transfers():
    """Check transfers file for internal movements."""
    print("\n" + "=" * 80)
    print("  TRANSFERS FILE")
    print("=" * 80)
    
    df = pd.read_csv(raw_path / "activity_transfers.csv")
    print(f"\nColumns: {list(df.columns)}")
    print(f"Total rows: {len(df)}")
    print(f"\nAll transfers:")
    print(df.to_string())

def check_margin_interest():
    """Check cross margin statement for borrowed/interest."""
    print("\n" + "=" * 80)
    print("  CROSS MARGIN STATEMENT - BORROWED & INTEREST")
    print("=" * 80)
    
    df = pd.read_csv(raw_path / "statement_cross_margin.csv")
    
    # Filter for Galevan USDT
    galevan_usdt = df[(df['User ID'] == 942106028) & (df['Asset'] == 'USDT')]
    print(f"\nGalevan USDT rows: {len(galevan_usdt)}")
    print(galevan_usdt.to_string())
    
    # Check for borrowed amounts
    if 'Borrowed' in df.columns:
        borrowed = galevan_usdt['Borrowed'].sum()
        interest = galevan_usdt['Interest'].sum()
        print(f"\nTotal Borrowed (Galevan USDT): {borrowed:,.2f}")
        print(f"Total Interest (Galevan USDT): {interest:,.2f}")

if __name__ == "__main__":
    analyze_cross_margin_trades()
    check_transfers()
    check_margin_interest()
