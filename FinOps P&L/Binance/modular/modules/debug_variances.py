"""
Debug Variances - Deep Investigation
=====================================
Trace through specific variances to find the root cause.
"""

import pandas as pd
import json
from pathlib import Path
from datetime import datetime, timedelta
import os

# Config
CONFIG_PATH = Path(__file__).parent.parent / "config" / "config.json"
with open(CONFIG_PATH, 'r') as f:
    config = json.load(f)

GDRIVE_BASE = Path(config["paths"]["gdrive_base"])
ACCOUNT_MAPPING = config["account_mapping"]

def get_month_path(month_str):
    """Get the G: Drive path for a month."""
    year = month_str.split('-')[0]
    month_folder = datetime.strptime(month_str, '%Y-%m').strftime("%m. %B")
    if year == "2026":
        return GDRIVE_BASE.parent / "PNL 2026" / month_folder
    return GDRIVE_BASE / month_folder

def load_raw_files(month_str):
    """Load all raw CSV files for a month."""
    month_path = get_month_path(month_str)
    raw_path = month_path / "Raw Files"
    
    files = {}
    if raw_path.exists():
        for f in raw_path.glob("*.csv"):
            files[f.stem] = pd.read_csv(f)
            print(f"  Loaded {f.stem}: {len(files[f.stem])} rows")
    return files

def investigate_variance(month_str, account_name, asset):
    """Deep dive into a specific variance."""
    print(f"\n{'='*80}")
    print(f"  INVESTIGATING: {account_name} - {asset} ({month_str})")
    print(f"{'='*80}")
    
    month_path = get_month_path(month_str)
    
    # Load processed files
    balances_df = pd.read_csv(month_path / "balances.csv")
    activities_df = pd.read_csv(month_path / "activities.csv")
    
    # Filter for this account/asset
    bal = balances_df[(balances_df['Account_Name'] == account_name) & (balances_df['Asset'] == asset)]
    act = activities_df[(activities_df['Account_Name'] == account_name) & (activities_df['Asset'] == asset)]
    
    print(f"\n=== BALANCES (from balances.csv) ===")
    if bal.empty:
        print("  No balance records found!")
    else:
        print(bal.to_string())
        total_opening = bal['Opening_Balance'].sum()
        total_closing = bal['Closing_Balance'].sum()
        print(f"\n  Total Opening: {total_opening:,.6f}")
        print(f"  Total Closing: {total_closing:,.6f}")
    
    print(f"\n=== ACTIVITIES (from activities.csv) ===")
    if act.empty:
        print("  No activity records found!")
    else:
        print(act.to_string())
        
        # Show activity breakdown
        print(f"\n  Activity Breakdown:")
        for col in ['Trades_Net', 'Transfers_In', 'Transfers_Out', 'Deposits', 'Withdrawals', 
                    'Funding_Net', 'UM_Futures_PNL']:
            if col in act.columns:
                total = act[col].sum()
                if total != 0:
                    print(f"    {col}: {total:,.6f}")
        
        total_activity = act['Total_Activity'].sum() if 'Total_Activity' in act.columns else 0
        print(f"\n  Total Activity: {total_activity:,.6f}")
    
    # Calculate expected vs actual
    if not bal.empty:
        total_opening = bal['Opening_Balance'].sum()
        total_closing = bal['Closing_Balance'].sum()
        total_activity = act['Total_Activity'].sum() if not act.empty and 'Total_Activity' in act.columns else 0
        expected = total_opening + total_activity
        variance = total_closing - expected
        
        print(f"\n=== RECONCILIATION ===")
        print(f"  Opening:  {total_opening:,.6f}")
        print(f"  Activity: {total_activity:,.6f}")
        print(f"  Expected: {expected:,.6f}")
        print(f"  Actual:   {total_closing:,.6f}")
        print(f"  VARIANCE: {variance:,.6f}")
    
    # Now look at RAW files to verify
    print(f"\n=== RAW DATA VERIFICATION ===")
    raw_path = month_path / "Raw Files"
    
    # Find the account UID
    account_uid = None
    for uid, name in ACCOUNT_MAPPING.items():
        if name == account_name:
            account_uid = uid
            break
    print(f"  Account UID: {account_uid}")
    
    # Check statement files for this account
    print(f"\n--- Statement Files ---")
    for stmt_file in raw_path.glob("*statement*.csv"):
        try:
            df = pd.read_csv(stmt_file)
            # Look for this asset
            asset_col = None
            for col in df.columns:
                if 'asset' in col.lower() or 'coin' in col.lower():
                    asset_col = col
                    break
            
            if asset_col:
                asset_rows = df[df[asset_col] == asset]
                if not asset_rows.empty:
                    print(f"\n  {stmt_file.name}: {len(asset_rows)} rows for {asset}")
                    print(asset_rows.head(5).to_string())
        except Exception as e:
            print(f"  Error reading {stmt_file.name}: {e}")
    
    # Check trade files
    print(f"\n--- Trade Files ---")
    for trade_file in raw_path.glob("*trade*.csv"):
        try:
            df = pd.read_csv(trade_file)
            # Look for this asset in base or quote
            asset_rows = df[
                (df.get('Base Asset', pd.Series()).astype(str) == asset) |
                (df.get('Quote Asset', pd.Series()).astype(str) == asset) |
                (df.get('Realized Profit Asset', pd.Series()).astype(str) == asset)
            ]
            if not asset_rows.empty:
                print(f"\n  {trade_file.name}: {len(asset_rows)} trades involving {asset}")
        except Exception as e:
            pass
    
    # Check transfer files
    print(f"\n--- Transfer Files ---")
    for transfer_file in raw_path.glob("*transfer*.csv"):
        try:
            df = pd.read_csv(transfer_file)
            asset_col = None
            for col in df.columns:
                if 'coin' in col.lower() or 'asset' in col.lower():
                    asset_col = col
                    break
            if asset_col:
                asset_rows = df[df[asset_col] == asset]
                if not asset_rows.empty:
                    print(f"\n  {transfer_file.name}: {len(asset_rows)} transfers of {asset}")
                    print(asset_rows.to_string())
        except Exception as e:
            pass

def list_top_variances(month_str, top_n=10):
    """List the top variances to investigate."""
    month_path = get_month_path(month_str)
    
    balances_df = pd.read_csv(month_path / "balances.csv")
    activities_df = pd.read_csv(month_path / "activities.csv")
    
    # Aggregate balances by Account+Asset (across wallets)
    bal_agg = balances_df.groupby(['Account_Name', 'Asset']).agg({
        'Opening_Balance': 'sum',
        'Closing_Balance': 'sum'
    }).reset_index()
    
    # Aggregate activities by Account+Asset
    act_agg = activities_df.groupby(['Account_Name', 'Asset']).agg({
        'Total_Activity': 'sum'
    }).reset_index() if 'Total_Activity' in activities_df.columns else pd.DataFrame()
    
    # Merge
    if not act_agg.empty:
        merged = bal_agg.merge(act_agg, on=['Account_Name', 'Asset'], how='left')
        merged['Total_Activity'] = merged['Total_Activity'].fillna(0)
    else:
        merged = bal_agg
        merged['Total_Activity'] = 0
    
    merged['Expected'] = merged['Opening_Balance'] + merged['Total_Activity']
    merged['Variance'] = merged['Closing_Balance'] - merged['Expected']
    
    # Filter to significant variances
    significant = merged[merged['Variance'].abs() > 1].copy()
    significant = significant.sort_values(by='Variance', key=abs, ascending=False)
    
    print(f"\n{'='*80}")
    print(f"  TOP {top_n} VARIANCES FOR {month_str}")
    print(f"{'='*80}")
    print(significant.head(top_n).to_string())
    
    return significant.head(top_n)

def check_activity_sources(month_str):
    """Check what activity sources we have and if any are missing."""
    month_path = get_month_path(month_str)
    raw_path = month_path / "Raw Files"
    
    print(f"\n{'='*80}")
    print(f"  ACTIVITY SOURCES CHECK FOR {month_str}")
    print(f"{'='*80}")
    
    print("\nRaw files available:")
    if raw_path.exists():
        for f in sorted(raw_path.glob("*.csv")):
            df = pd.read_csv(f)
            print(f"  {f.name}: {len(df)} rows")
    
    # Load activities and show what types we captured
    activities_path = month_path / "activities.csv"
    if activities_path.exists():
        act_df = pd.read_csv(activities_path)
        print(f"\nActivities captured in activities.csv:")
        print(f"  Total rows: {len(act_df)}")
        if 'Activity_Type' in act_df.columns:
            print(f"\n  By Activity Type:")
            print(act_df['Activity_Type'].value_counts().to_string())

if __name__ == "__main__":
    month = "2025-01"
    
    # First, list top variances
    top_variances = list_top_variances(month, 15)
    
    # Check what activity sources we have
    check_activity_sources(month)
    
    # Investigate the top variance
    if not top_variances.empty:
        print("\n\n" + "="*80)
        print("  DEEP DIVE INTO TOP VARIANCE")
        print("="*80)
        row = top_variances.iloc[0]
        investigate_variance(month, row['Account_Name'], row['Asset'])
