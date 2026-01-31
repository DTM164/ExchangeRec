"""
Diagnose why Main account shows variances in v4 but not v6.
"""

import pandas as pd
import json
from pathlib import Path

# Load config
config_path = Path(__file__).resolve().parents[1] / "config" / "config.json"
with open(config_path) as f:
    config = json.load(f)

account_mapping = config['account_mapping']
MAIN_UID = 35343395  # Main account

raw_folder = Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\01. January\Raw Files")

print("=" * 80)
print("  MAIN ACCOUNT DIAGNOSIS")
print("=" * 80)

# 1. Check Spot Statement
print("\n1. SPOT STATEMENT - Main (UID 35343395)")
print("-" * 60)
spot_df = pd.read_csv(raw_folder / "statement_spot.csv")
main_spot = spot_df[spot_df['User ID'] == MAIN_UID]
print(f"Total rows: {len(main_spot)}")

if len(main_spot) > 0:
    print(f"Assets: {sorted(main_spot['Asset'].unique())}")
    
    # Check specific assets
    date_col = 'Date (UTC)' if 'Date (UTC)' in main_spot.columns else 'Date'
    for asset in ['USDC', 'USDT', 'ETH', 'BNB', 'ADA', 'SOL']:
        asset_df = main_spot[main_spot['Asset'] == asset]
        if len(asset_df) > 0:
            first = asset_df.sort_values(date_col).iloc[0]
            last = asset_df.sort_values(date_col).iloc[-1]
            print(f"  {asset:6}: Open={first['Total']:>15,.6f}  Close={last['Total']:>15,.6f}  Diff={last['Total'] - first['Total']:>15,.6f}")
else:
    print("  [NONE FOUND]")

# 2. Check if Main has any activity
print("\n2. MAIN ACCOUNT ACTIVITY")
print("-" * 60)

# Trades
trades_path = raw_folder / "activity_trades_spot.csv"
if trades_path.exists():
    trades_df = pd.read_csv(trades_path)
    main_trades = trades_df[trades_df['User ID'] == MAIN_UID]
    print(f"Spot Trades: {len(main_trades)} rows")
else:
    print("Spot Trades: FILE NOT FOUND")

# Deposits
deposits_path = raw_folder / "activity_deposits_crypto.csv"
if deposits_path.exists():
    deposits_df = pd.read_csv(deposits_path)
    main_deposits = deposits_df[deposits_df['User ID'] == MAIN_UID]
    print(f"Deposits: {len(main_deposits)} rows")
    if len(main_deposits) > 0:
        for _, row in main_deposits.iterrows():
            print(f"  + {row['Asset']:6} {row['Transfer Amount']:>15,.6f}")
else:
    print("Deposits: FILE NOT FOUND")

# Withdrawals
withdrawals_path = raw_folder / "activity_withdrawals_crypto.csv"
if withdrawals_path.exists():
    withdrawals_df = pd.read_csv(withdrawals_path)
    main_withdrawals = withdrawals_df[withdrawals_df['User ID'] == MAIN_UID]
    print(f"Withdrawals: {len(main_withdrawals)} rows")
    if len(main_withdrawals) > 0:
        for _, row in main_withdrawals.iterrows():
            print(f"  - {row['Asset']:6} {row['Withdraw Amount']:>15,.6f}")
else:
    print("Withdrawals: FILE NOT FOUND")

# Transfers
transfers_path = raw_folder / "activity_transfers.csv"
if transfers_path.exists():
    transfers_df = pd.read_csv(transfers_path)
    # Transfers where Main is From or To
    main_transfers = transfers_df[(transfers_df['From'] == MAIN_UID) | (transfers_df['To'] == MAIN_UID)]
    print(f"Transfers: {len(main_transfers)} rows")
    if len(main_transfers) > 0:
        for _, row in main_transfers.iterrows():
            from_name = account_mapping.get(str(row['From']), 'Unknown')
            to_name = account_mapping.get(str(row['To']), 'Unknown')
            print(f"  {row['Coin']:6} {row['Amount']:>15,.6f} From: {from_name:20} To: {to_name:20}")
else:
    print("Transfers: FILE NOT FOUND")

# 3. Calculate Expected vs Actual
print("\n3. EXPECTED vs ACTUAL (MAIN ACCOUNT)")
print("-" * 60)

# For each key asset, calculate the variance
date_col = 'Date (UTC)' if 'Date (UTC)' in main_spot.columns else 'Date'
for asset in ['USDC', 'USDT', 'ETH', 'BNB', 'ADA', 'SOL']:
    asset_df = main_spot[main_spot['Asset'] == asset]
    if len(asset_df) > 0:
        sorted_df = asset_df.sort_values(date_col)
        opening = sorted_df.iloc[0]['Total']
        closing = sorted_df.iloc[-1]['Total']
        
        # Calculate activity
        # Deposits
        deposits = 0
        if deposits_path.exists():
            dep = deposits_df[(deposits_df['User ID'] == MAIN_UID) & (deposits_df['Asset'] == asset)]
            deposits = dep['Transfer Amount'].sum() if len(dep) > 0 else 0
        
        # Withdrawals
        withdrawals = 0
        if withdrawals_path.exists():
            wth = withdrawals_df[(withdrawals_df['User ID'] == MAIN_UID) & (withdrawals_df['Asset'] == asset)]
            withdrawals = wth['Withdraw Amount'].sum() if len(wth) > 0 else 0
        
        # Transfers IN/OUT
        transfers_in = 0
        transfers_out = 0
        if transfers_path.exists():
            # Transfers TO Main
            tr_in = transfers_df[(transfers_df['To'] == MAIN_UID) & (transfers_df['Coin'] == asset)]
            transfers_in = tr_in['Amount'].sum() if len(tr_in) > 0 else 0
            
            # Transfers FROM Main
            tr_out = transfers_df[(transfers_df['From'] == MAIN_UID) & (transfers_df['Coin'] == asset)]
            transfers_out = tr_out['Amount'].sum() if len(tr_out) > 0 else 0
        
        # Expected
        expected = opening + deposits - withdrawals + transfers_in - transfers_out
        variance = closing - expected
        
        print(f"\n{asset}:")
        print(f"  Opening:      {opening:>18,.6f}")
        print(f"  + Deposits:   {deposits:>18,.6f}")
        print(f"  - Withdrawals:{withdrawals:>18,.6f}")
        print(f"  + Trans In:   {transfers_in:>18,.6f}")
        print(f"  - Trans Out:  {transfers_out:>18,.6f}")
        print(f"  ------------------------------------")
        print(f"  = Expected:   {expected:>18,.6f}")
        print(f"  Actual:       {closing:>18,.6f}")
        print(f"  VARIANCE:     {variance:>18,.6f}")

print("\n[DONE]")
