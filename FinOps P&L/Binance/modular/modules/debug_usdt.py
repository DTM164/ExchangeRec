"""
Debug USDT Variances
"""

import pandas as pd
from pathlib import Path
from datetime import datetime
import json

CONFIG_PATH = Path(__file__).parent.parent / "config" / "config.json"
with open(CONFIG_PATH, 'r') as f:
    config = json.load(f)

GDRIVE_BASE = Path(config["paths"]["gdrive_base"])
ACCOUNT_MAPPING = config["account_mapping"]

def investigate_usdt(month_str, account_name):
    """Deep dive into USDT for a specific account."""
    year = month_str.split('-')[0]
    month_folder = datetime.strptime(month_str, '%Y-%m').strftime("%m. %B")
    if year == "2026":
        month_path = GDRIVE_BASE.parent / "PNL 2026" / month_folder
    else:
        month_path = GDRIVE_BASE / month_folder
    
    print(f"\n{'='*80}")
    print(f"  USDT INVESTIGATION: {account_name}")
    print(f"{'='*80}")
    
    # Load balances
    balances = pd.read_csv(month_path / "balances.csv")
    bal = balances[(balances['Account_Name'] == account_name) & (balances['Asset'] == 'USDT')]
    print(f"\n=== USDT BALANCES (from balances.csv) ===")
    print(bal.to_string())
    
    if not bal.empty:
        total_opening = bal['Opening_Balance'].sum()
        total_closing = bal['Closing_Balance'].sum()
        print(f"\n  Total Opening USDT: {total_opening:,.6f}")
        print(f"  Total Closing USDT: {total_closing:,.6f}")
    
    # Load activities
    activities = pd.read_csv(month_path / "activities.csv")
    act = activities[(activities['Account_Name'] == account_name) & (activities['Asset'] == 'USDT')]
    print(f"\n=== USDT ACTIVITIES (from activities.csv) ===")
    if act.empty:
        print("  No USDT activities found!")
    else:
        print(act.to_string())
        
        # Activity breakdown
        print(f"\n  Activity Breakdown:")
        for col in ['Trades_Net', 'Trades_Fees', 'Transfers_In', 'Transfers_Out', 'Transfers_Net', 
                    'Deposits', 'Withdrawals', 'Funding_Net', 'UM_Futures_PNL']:
            if col in act.columns:
                total = act[col].sum()
                if total != 0:
                    print(f"    {col}: {total:,.6f}")
        
        total_activity = act['Total_Activity'].sum() if 'Total_Activity' in act.columns else 0
        print(f"\n  Total USDT Activity: {total_activity:,.6f}")
    
    # Reconciliation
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
    
    # Check raw files for USDT
    print(f"\n=== RAW FILE ANALYSIS ===")
    raw_path = month_path / "Raw Files"
    
    # Find account UID
    account_uid = None
    for uid, name in ACCOUNT_MAPPING.items():
        if name == account_name:
            account_uid = uid
            break
    print(f"  Account UID: {account_uid}")
    
    # Check trades
    print(f"\n--- USDT in Trades ---")
    for trade_file in ['activity_trades_spot.csv', 'activity_trades_cross_margin.csv', 'activity_trades_um.csv']:
        trade_path = raw_path / trade_file
        if trade_path.exists():
            df = pd.read_csv(trade_path)
            # Filter by account
            if 'User ID' in df.columns:
                df = df[df['User ID'] == int(account_uid)] if account_uid else df
            
            # Count USDT trades
            usdt_trades = df[(df.get('Quote Asset', pd.Series()) == 'USDT') | 
                            (df.get('Base Asset', pd.Series()) == 'USDT')]
            if not usdt_trades.empty:
                print(f"  {trade_file}: {len(usdt_trades)} USDT trades")
                
                # Calculate net USDT from trades
                usdt_bought = 0
                usdt_sold = 0
                fees = 0
                
                for _, row in usdt_trades.iterrows():
                    if row.get('Quote Asset') == 'USDT':
                        # Buying base with USDT
                        usdt_sold += row.get('Filled Quote', 0)
                    elif row.get('Base Asset') == 'USDT':
                        # Selling something for USDT
                        usdt_bought += row.get('Filled Total', 0)
                    
                    if row.get('Fee Asset') == 'USDT':
                        fees += row.get('Fee', 0)
                
                print(f"    USDT bought: {usdt_bought:,.2f}")
                print(f"    USDT sold: {usdt_sold:,.2f}")
                print(f"    USDT fees: {fees:,.2f}")
    
    # Check transfers
    print(f"\n--- USDT in Transfers ---")
    transfer_file = raw_path / "activity_transfers.csv"
    if transfer_file.exists():
        df = pd.read_csv(transfer_file)
        usdt_xfers = df[df.get('Coin', pd.Series()) == 'USDT']
        if not usdt_xfers.empty:
            print(usdt_xfers.to_string())
    
    # Check deposits/withdrawals
    print(f"\n--- USDT Deposits ---")
    deposit_file = raw_path / "activity_deposits_crypto.csv"
    if deposit_file.exists():
        df = pd.read_csv(deposit_file)
        if 'User ID' in df.columns:
            df = df[df['User ID'] == int(account_uid)] if account_uid else df
        usdt_deps = df[df.get('Coin', pd.Series()) == 'USDT']
        if not usdt_deps.empty:
            print(usdt_deps.to_string())
        else:
            print("  No USDT deposits")
    
    print(f"\n--- USDT Withdrawals ---")
    withdraw_file = raw_path / "activity_withdrawals_crypto.csv"
    if withdraw_file.exists():
        df = pd.read_csv(withdraw_file)
        if 'User ID' in df.columns:
            df = df[df['User ID'] == int(account_uid)] if account_uid else df
        usdt_wds = df[df.get('Coin', pd.Series()) == 'USDT']
        if not usdt_wds.empty:
            print(usdt_wds.to_string())
        else:
            print("  No USDT withdrawals")
    
    # Check UM futures realized P&L
    print(f"\n--- UM Futures P&L (usually in USDT) ---")
    um_trade_file = raw_path / "activity_trades_um.csv"
    if um_trade_file.exists():
        df = pd.read_csv(um_trade_file)
        if 'User ID' in df.columns:
            df = df[df['User ID'] == int(account_uid)] if account_uid else df
        if 'Realized Profit' in df.columns:
            total_pnl = df['Realized Profit'].sum()
            print(f"  Total UM Realized P&L: {total_pnl:,.2f}")
    
    # Check funding fees
    print(f"\n--- Funding Fees (usually in USDT) ---")
    funding_file = raw_path / "activity_funding_fees.csv"
    if funding_file.exists():
        df = pd.read_csv(funding_file)
        if 'User ID' in df.columns:
            df = df[df['User ID'] == int(account_uid)] if account_uid else df
        if len(df) > 0:
            total_funding = df['Funding Fee'].sum() if 'Funding Fee' in df.columns else 0
            print(f"  Total Funding Fees (this account): {total_funding:,.2f}")

if __name__ == "__main__":
    # Investigate top USDT variances
    investigate_usdt("2025-01", "Galevan")
    print("\n\n")
    investigate_usdt("2025-01", "Strategy 3 USD Sub")
