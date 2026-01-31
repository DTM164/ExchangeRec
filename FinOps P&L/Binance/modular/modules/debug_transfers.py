"""
Debug Transfers - Analyze transfer types and internal wallet movements
"""

import pandas as pd
from pathlib import Path
import json

CONFIG_PATH = Path(__file__).parent.parent / "config" / "config.json"
with open(CONFIG_PATH, 'r') as f:
    config = json.load(f)

ACCOUNT_MAPPING = config["account_mapping"]
raw_path = Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\01. January\Raw Files")

def analyze_transfers():
    """Analyze all transfers."""
    print("=" * 100)
    print("  TRANSFERS ANALYSIS")
    print("=" * 100)
    
    df = pd.read_csv(raw_path / "activity_transfers.csv")
    print(f"\nColumns: {list(df.columns)}")
    print(f"Total rows: {len(df)}")
    
    # Show by transfer type
    print(f"\n=== BY TRANSFER TYPE ===")
    for tran_type in df['Tran Type'].unique():
        type_df = df[df['Tran Type'] == tran_type]
        print(f"\nType {tran_type}:")
        print(type_df[['User ID', 'Coin', 'Amount', 'From', 'To', 'Status']].to_string())
    
    # Focus on Galevan (942106028)
    print(f"\n" + "=" * 100)
    print("  GALEVAN TRANSFERS (Type -60)")
    print("=" * 100)
    
    galevan_df = df[df['User ID'] == 942106028]
    print(galevan_df.to_string())
    
    if not galevan_df.empty:
        total_in = galevan_df[galevan_df['To'].astype(str) == '942106028']['Amount'].sum()
        total_out = galevan_df[galevan_df['From'].astype(str) == '942106028']['Amount'].sum()
        print(f"\nGalevan transfers:")
        print(f"  Total IN: {total_in:,.2f}")
        print(f"  Total OUT: {total_out:,.2f}")
    
    # Check what UIDs 948551508 and 950288990 are
    print(f"\n=== UID MAPPING CHECK ===")
    print(f"948551508 = {ACCOUNT_MAPPING.get('948551508', 'Unknown')}")
    print(f"950288990 = {ACCOUNT_MAPPING.get('950288990', 'Unknown')}")
    
    # Calculate net USDT movements
    print(f"\n=== USDT TRANSFER SUMMARY ===")
    usdt_df = df[df['Coin'] == 'USDT']
    for _, row in usdt_df.iterrows():
        from_name = ACCOUNT_MAPPING.get(str(row['From']), f"Unknown ({row['From']})")
        to_name = ACCOUNT_MAPPING.get(str(row['To']), f"Unknown ({row['To']})")
        account_name = ACCOUNT_MAPPING.get(str(row['User ID']), f"Unknown ({row['User ID']})")
        print(f"  {account_name}: {row['Amount']:,.2f} USDT from {from_name} to {to_name} [{row['Status']}]")

def check_load_activities():
    """Check how activities.csv captures transfers."""
    print(f"\n" + "=" * 100)
    print("  ACTIVITIES.CSV - TRANSFER COLUMNS")
    print("=" * 100)
    
    activities = pd.read_csv(Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\01. January\activities.csv"))
    
    # Show Galevan's transfer columns
    galevan = activities[activities['Account_Name'] == 'Galevan']
    print(f"\nGalevan transfer columns:")
    print(galevan[['Asset', 'Transfers_In', 'Transfers_Out', 'Transfers_Net']].to_string())
    
    # Sum up USDT transfers
    usdt = galevan[galevan['Asset'] == 'USDT']
    if not usdt.empty:
        print(f"\nGalevan USDT transfers captured in activities.csv:")
        print(usdt[['Wallet_Type', 'Transfers_In', 'Transfers_Out', 'Transfers_Net']].to_string())

if __name__ == "__main__":
    analyze_transfers()
    check_load_activities()
