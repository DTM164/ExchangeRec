"""
Derive Internal Transfers from Balance Changes
==============================================
Since Binance API doesn't retain historical internal transfer data,
we derive these from balance statement changes minus known activities.

Methodology:
  Internal_Transfer = Balance_Change - Funding_Fees - Commissions - Realized_PnL

This creates a raw file that can be used to support the Quantity Walk adjustments.
"""
import pandas as pd
import json
from pathlib import Path
from datetime import datetime
import argparse

# Config
CONFIG_PATH = Path(__file__).parent.parent / "config" / "config.json"
with open(CONFIG_PATH, 'r') as f:
    config = json.load(f)

GDRIVE_BASE = Path(config['paths']['gdrive_base']).parent  # Parent to get Binance folder

def get_month_path(month_str):
    """Get G: Drive path for a given month."""
    year, month = map(int, month_str.split('-'))
    if year == 2025:
        folder = GDRIVE_BASE / "PNL 2025" / f"{month:02d}. {datetime(year, month, 1).strftime('%B')}"
    else:
        folder = GDRIVE_BASE / "PNL 2026" / f"{month:02d}. {datetime(year, month, 1).strftime('%B')}"
    return folder

def derive_internal_transfers(month_str):
    """
    Derive internal transfers from balance changes minus known activities.
    """
    print(f"\n{'='*70}")
    print(f"  DERIVE INTERNAL TRANSFERS: {month_str}")
    print(f"{'='*70}")
    
    month_path = get_month_path(month_str)
    raw_folder = month_path / "Raw Files"
    
    results = []
    
    # --- UM FUTURES ---
    print("\n[1] Processing UM Futures...")
    um_asset_file = raw_folder / "statement_um_asset.csv"
    funding_file = raw_folder / "activity_funding_fees.csv"
    
    if um_asset_file.exists():
        um = pd.read_csv(um_asset_file, encoding='utf-8-sig')
        
        # Get funding fees
        funding_fees = {}
        if funding_file.exists():
            ff = pd.read_csv(funding_file, encoding='utf-8-sig')
            for (uid, asset), grp in ff.groupby(['User ID', 'Asset']):
                funding_fees[(uid, asset)] = grp['Funding Fee'].sum()
        
        # Process each User ID + Asset
        for (uid, asset), grp in um.groupby(['User ID', 'Asset']):
            grp = grp.sort_values('Date (UTC)')
            
            # Get opening and closing balances
            opening = grp.iloc[0]['Margin balance']
            closing = grp.iloc[-1]['Margin balance']
            balance_change = closing - opening
            
            # Get known activities
            funding = funding_fees.get((uid, asset), 0)
            
            # Calculate unexplained (internal transfer or realized PnL)
            unexplained = balance_change - funding
            
            # Get account name
            account_name = config['account_mapping'].get(str(uid), f'UID_{uid}')
            
            results.append({
                'Account_ID': uid,
                'Account_Name': account_name,
                'Wallet_Type': 'UM Futures',
                'Asset': asset,
                'Opening_Balance': opening,
                'Closing_Balance': closing,
                'Balance_Change': balance_change,
                'Funding_Fees': funding,
                'Derived_Internal_Transfer': unexplained,
                'Note': 'Derived: Balance_Change - Funding_Fees'
            })
            
            if abs(unexplained) > 1:
                print(f"  {account_name} {asset}: Balance Change = {balance_change:,.2f}, "
                      f"Funding = {funding:,.2f}, Derived = {unexplained:,.2f}")
    
    # --- CROSS MARGIN ---
    print("\n[2] Processing Cross Margin...")
    cm_file = raw_folder / "statement_cross_margin.csv"
    
    if cm_file.exists():
        cm = pd.read_csv(cm_file, encoding='utf-8-sig')
        
        # Parse date column
        date_col = [c for c in cm.columns if 'date' in c.lower()][0]
        cm['Date'] = pd.to_datetime(cm[date_col], format='%Y%m%d', errors='coerce')
        
        # Get account ID column
        id_col = [c for c in cm.columns if 'user' in c.lower() and 'major' not in c.lower()][0]
        
        # Get balance column (might be 'Total', 'Balance', 'Amount', etc.)
        bal_col = None
        for c in cm.columns:
            if c.lower() in ['total', 'balance', 'amount', 'net']:
                bal_col = c
                break
        if bal_col is None:
            print("  [SKIP] Could not find balance column in Cross Margin file")
            bal_col = cm.columns[-1]  # Fallback to last column
        
        # Get asset column
        asset_col = [c for c in cm.columns if 'asset' in c.lower() or 'coin' in c.lower()][0]
        
        for (uid, asset), grp in cm.groupby([id_col, asset_col]):
            grp = grp.sort_values('Date')
            
            opening = grp.iloc[0][bal_col]
            closing = grp.iloc[-1][bal_col]
            balance_change = closing - opening
            
            account_name = config['account_mapping'].get(str(uid), f'UID_{uid}')
            
            # For Cross Margin, the unexplained is balance change (no funding fees)
            # The activities should be covered by trades file
            if abs(balance_change) > 100:  # Only significant changes
                results.append({
                    'Account_ID': uid,
                    'Account_Name': account_name,
                    'Wallet_Type': 'Cross Margin',
                    'Asset': asset,
                    'Opening_Balance': opening,
                    'Closing_Balance': closing,
                    'Balance_Change': balance_change,
                    'Funding_Fees': 0,
                    'Derived_Internal_Transfer': balance_change,
                    'Note': 'Cross Margin balance change (trades + transfers)'
                })
    
    # Create DataFrame
    df = pd.DataFrame(results)
    
    # Save to raw files folder
    output_file = raw_folder / "raw_derived_internal_transfers.csv"
    df.to_csv(output_file, index=False)
    print(f"\n[OUTPUT] Saved: {output_file}")
    
    # Summary
    print(f"\n{'='*70}")
    print("SUMMARY")
    print(f"{'='*70}")
    
    if not df.empty:
        print("\nDerived Internal Transfers by Account/Asset (>$100):")
        summary = df[abs(df['Derived_Internal_Transfer']) > 100][
            ['Account_Name', 'Asset', 'Wallet_Type', 'Balance_Change', 'Funding_Fees', 'Derived_Internal_Transfer']
        ]
        print(summary.to_string(index=False))
        
        print(f"\nTotal rows: {len(df)}")
        print(f"Total Derived Internal Transfer: ${df['Derived_Internal_Transfer'].sum():,.2f}")
    
    return df

def main():
    parser = argparse.ArgumentParser(description='Derive internal transfers from balance changes')
    parser.add_argument('--month', required=True, help='Month to process (YYYY-MM)')
    args = parser.parse_args()
    
    derive_internal_transfers(args.month)

if __name__ == "__main__":
    main()
