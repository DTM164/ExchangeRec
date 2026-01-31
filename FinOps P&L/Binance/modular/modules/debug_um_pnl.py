"""
Debug UM Futures Realized P&L - Check if P&L is being captured correctly
"""

import pandas as pd
from pathlib import Path
import json

CONFIG_PATH = Path(__file__).parent.parent / "config" / "config.json"
with open(CONFIG_PATH, 'r') as f:
    config = json.load(f)

GDRIVE_BASE = Path(config["paths"]["gdrive_base"])
ACCOUNT_MAPPING = config["account_mapping"]

def check_um_pnl(month_str):
    """Check UM Futures Realized P&L."""
    month_path = GDRIVE_BASE / "01. January" / "Raw Files"
    
    print(f"\n{'='*80}")
    print(f"  UM FUTURES REALIZED P&L CHECK")
    print(f"{'='*80}")
    
    # Load UM trades file
    um_file = month_path / "activity_trades_um.csv"
    if not um_file.exists():
        print(f"File not found: {um_file}")
        return
    
    df = pd.read_csv(um_file)
    print(f"\nColumns: {list(df.columns)}")
    print(f"Total rows: {len(df)}")
    
    # Show sample data
    print(f"\nFirst 5 rows:")
    print(df.head().to_string())
    
    # Check if there's a Realized Profit column
    if 'Realized Profit' in df.columns:
        print(f"\n=== REALIZED PROFIT ANALYSIS ===")
        
        # By account
        for uid, name in ACCOUNT_MAPPING.items():
            acct_df = df[df['User ID'] == int(uid)] if 'User ID' in df.columns else df
            if not acct_df.empty:
                total_pnl = acct_df['Realized Profit'].sum()
                if total_pnl != 0:
                    print(f"\n{name} (UID {uid}):")
                    print(f"  Total Realized P&L: {total_pnl:,.2f}")
                    
                    # Also show the asset this settles to
                    if 'Realized Profit Asset' in acct_df.columns:
                        pnl_assets = acct_df['Realized Profit Asset'].unique()
                        print(f"  P&L Assets: {list(pnl_assets)}")
    
    # Check total P&L for all accounts
    if 'Realized Profit' in df.columns:
        total_all = df['Realized Profit'].sum()
        print(f"\n=== TOTAL REALIZED P&L (ALL ACCOUNTS) ===")
        print(f"  {total_all:,.2f}")
    
    # Now check what we're capturing in activities.csv
    print(f"\n{'='*80}")
    print(f"  ACTIVITIES.CSV CHECK")
    print(f"{'='*80}")
    
    activities_path = GDRIVE_BASE / "01. January" / "activities.csv"
    if activities_path.exists():
        act_df = pd.read_csv(activities_path)
        
        # Check for UM Futures P&L column
        if 'UM_Futures_PNL' in act_df.columns:
            um_pnl_captured = act_df['UM_Futures_PNL'].sum()
            print(f"  UM_Futures_PNL captured: {um_pnl_captured:,.2f}")
        else:
            print(f"  No UM_Futures_PNL column in activities.csv")
        
        # Show all columns
        print(f"\nActivities columns: {list(act_df.columns)}")
        
        # Show Galevan's activities
        galevan_act = act_df[act_df['Account_Name'] == 'Galevan']
        print(f"\nGalevan activities:")
        print(galevan_act.to_string())

if __name__ == "__main__":
    check_um_pnl("2025-01")
