"""
Activity Loader Module
======================
Parses monthly activity CSVs (trades, transfers, deposits, withdrawals, funding)
and calculates net quantity changes per account per asset.

Output: activities.csv with columns:
  - Account_ID, Account_Name, Wallet_Type, Asset
  - Trades_In, Trades_Out, Trades_Net
  - Transfers_In, Transfers_Out, Transfers_Net
  - Deposits, Withdrawals, Funding_Fees
  - Total_Activity (sum of all changes)

This should reconcile with balances:
  Opening_Balance + Total_Activity = Closing_Balance
"""

import pandas as pd
import json
from pathlib import Path
from datetime import datetime
import argparse
from collections import defaultdict

# --- Configuration ---
SCRIPT_DIR = Path(__file__).parent
CONFIG_PATH = SCRIPT_DIR.parent / "config" / "config.json"

with open(CONFIG_PATH, 'r') as f:
    CONFIG = json.load(f)

ACCOUNT_MAPPING = CONFIG['account_mapping']
STABLECOINS = set(CONFIG['stablecoins'])

GDRIVE_BASE_2025 = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025"
GDRIVE_BASE_2026 = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2026\2026 - PNL"

MONTH_FOLDERS = {
    '2025-01': ('2025', '01. January'),
    '2025-02': ('2025', '02. February'),
    '2025-03': ('2025', '03. March'),
    '2025-04': ('2025', '04. April'),
    '2025-05': ('2025', '05. May'),
    '2025-06': ('2025', '06. June'),
    '2025-07': ('2025', '07. July'),
    '2025-08': ('2025', '08. August'),
    '2025-09': ('2025', '09. September'),
    '2025-10': ('2025', '10. October'),
    '2025-11': ('2025', '11. November'),
    '2025-12': ('2025', '12. December'),
    '2026-01': ('2026', '01. January'),
    '2026-02': ('2026', '02. February'),
}


def get_account_name(account_id):
    """Get friendly account name from ID."""
    return ACCOUNT_MAPPING.get(str(account_id), f"Unknown ({account_id})")


def parse_symbol(symbol):
    """
    Parse trading symbol into base and quote assets.
    E.g., ADAUSDT -> (ADA, USDT), ETHBTC -> (ETH, BTC)
    """
    # Common quote assets to check (longest first to avoid partial matches)
    quote_assets = ['USDT', 'USDC', 'BUSD', 'FDUSD', 'BTC', 'ETH', 'BNB']
    
    for quote in quote_assets:
        if symbol.endswith(quote):
            base = symbol[:-len(quote)]
            return base, quote
    
    # Fallback: assume last 4 chars are quote
    return symbol[:-4], symbol[-4:]


def load_trades(file_path, wallet_type):
    """
    Load trades and calculate quantity changes per account per asset.
    Returns dict: {(account_id, asset): {'in': x, 'out': y, 'fees': z}}
    """
    if not file_path.exists():
        return {}
    
    df = pd.read_csv(file_path)
    if len(df) == 0:
        return {}
    
    changes = defaultdict(lambda: {'in': 0.0, 'out': 0.0, 'fees': 0.0})
    
    for _, row in df.iterrows():
        account_id = str(row['User ID'])
        symbol = row['Symbol']
        side = row['Side'].upper()
        quantity = float(row['Quantity'])
        price = float(row['Price'])
        fee = float(row['Fee']) if pd.notna(row['Fee']) else 0.0
        fee_asset = row['Commission Asset'] if pd.notna(row.get('Commission Asset')) else None
        
        base_asset, quote_asset = parse_symbol(symbol)
        
        if side == 'BUY':
            # Bought base asset, paid quote asset
            changes[(account_id, base_asset, wallet_type)]['in'] += quantity
            changes[(account_id, quote_asset, wallet_type)]['out'] += quantity * price
        else:  # SELL
            # Sold base asset, received quote asset
            changes[(account_id, base_asset, wallet_type)]['out'] += quantity
            changes[(account_id, quote_asset, wallet_type)]['in'] += quantity * price
        
        # Fee deduction (negative fee means rebate)
        if fee_asset and fee != 0:
            if fee > 0:
                changes[(account_id, fee_asset, wallet_type)]['fees'] += fee
            else:
                # Negative fee = rebate = income
                changes[(account_id, fee_asset, wallet_type)]['in'] += abs(fee)
    
    return dict(changes)


def load_transfers(file_path):
    """
    Load internal transfers between accounts/wallets.
    Returns dict: {(account_id, asset, wallet_type): {'in': x, 'out': y}}
    
    Note: Transfers affect two accounts - From gets negative, To gets positive.
    """
    if not file_path.exists():
        return {}
    
    df = pd.read_csv(file_path)
    if len(df) == 0:
        return {}
    
    changes = defaultdict(lambda: {'in': 0.0, 'out': 0.0})
    
    for _, row in df.iterrows():
        from_account = str(row['From'])
        to_account = str(row['To'])
        asset = row['Coin']
        amount = float(row['Amount'])
        
        # From account loses the asset
        changes[(from_account, asset, 'Transfer')]['out'] += amount
        
        # To account gains the asset
        changes[(to_account, asset, 'Transfer')]['in'] += amount
    
    return dict(changes)


def load_deposits(file_path):
    """
    Load external crypto deposits.
    Returns dict: {(account_id, asset, wallet_type): {'in': x}}
    """
    if not file_path.exists():
        return {}
    
    df = pd.read_csv(file_path)
    if len(df) == 0:
        return {}
    
    changes = defaultdict(lambda: {'in': 0.0, 'out': 0.0})
    
    for _, row in df.iterrows():
        account_id = str(row['User ID'])
        asset = row['Asset']
        amount = float(row['Transfer Amount'])
        
        changes[(account_id, asset, 'Deposit')]['in'] += amount
    
    return dict(changes)


def load_withdrawals(file_path):
    """
    Load external crypto withdrawals.
    Returns dict: {(account_id, asset, wallet_type): {'out': x, 'fees': y}}
    """
    if not file_path.exists():
        return {}
    
    df = pd.read_csv(file_path)
    if len(df) == 0:
        return {}
    
    changes = defaultdict(lambda: {'in': 0.0, 'out': 0.0, 'fees': 0.0})
    
    for _, row in df.iterrows():
        account_id = str(row['User ID'])
        asset = row['Asset']
        amount = float(row['Withdraw Amount'])
        fee = float(row['Transaction Fee']) if pd.notna(row.get('Transaction Fee')) else 0.0
        
        # Total out = amount + fee (fee is included in the withdrawal)
        changes[(account_id, asset, 'Withdrawal')]['out'] += amount
        if fee > 0:
            changes[(account_id, asset, 'Withdrawal')]['fees'] += fee
    
    return dict(changes)


def load_funding_fees(file_path):
    """
    Load futures funding fees.
    Returns dict: {(account_id, asset, wallet_type): {'in': x, 'out': y}}
    
    Positive funding fee = received (in)
    Negative funding fee = paid (out)
    """
    if not file_path.exists():
        return {}
    
    df = pd.read_csv(file_path)
    if len(df) == 0:
        return {}
    
    changes = defaultdict(lambda: {'in': 0.0, 'out': 0.0})
    
    for _, row in df.iterrows():
        account_id = str(row['User ID'])
        asset = row['Asset']
        fee = float(row['Funding Fee'])
        wallet_type = row.get('Funding Fee Type', 'Funding')
        
        if fee >= 0:
            changes[(account_id, asset, wallet_type)]['in'] += fee
        else:
            changes[(account_id, asset, wallet_type)]['out'] += abs(fee)
    
    return dict(changes)


def combine_activities(all_changes):
    """
    Combine all activity changes into a single summary per account/asset.
    """
    # Structure: {(account_id, asset): {activity_type: {in, out, fees}}}
    combined = defaultdict(lambda: defaultdict(lambda: {'in': 0.0, 'out': 0.0, 'fees': 0.0}))
    
    for (account_id, asset, activity_type), values in all_changes.items():
        combined[(account_id, asset)][activity_type]['in'] += values.get('in', 0.0)
        combined[(account_id, asset)][activity_type]['out'] += values.get('out', 0.0)
        combined[(account_id, asset)][activity_type]['fees'] += values.get('fees', 0.0)
    
    return combined


def build_activity_summary(combined):
    """
    Build final activity summary DataFrame.
    """
    rows = []
    
    for (account_id, asset), activities in combined.items():
        # Sum up by category
        trades_in = sum(v['in'] for k, v in activities.items() if 'Spot' in k or 'UM' in k or 'Margin' in k or 'CM' in k)
        trades_out = sum(v['out'] for k, v in activities.items() if 'Spot' in k or 'UM' in k or 'Margin' in k or 'CM' in k)
        trades_fees = sum(v['fees'] for k, v in activities.items() if 'Spot' in k or 'UM' in k or 'Margin' in k or 'CM' in k)
        
        transfers_in = activities.get('Transfer', {}).get('in', 0.0)
        transfers_out = activities.get('Transfer', {}).get('out', 0.0)
        
        deposits = activities.get('Deposit', {}).get('in', 0.0)
        
        withdrawals_out = activities.get('Withdrawal', {}).get('out', 0.0)
        withdrawals_fees = activities.get('Withdrawal', {}).get('fees', 0.0)
        
        # Funding fees (can be from USD-M or COIN-M)
        funding_in = sum(v['in'] for k, v in activities.items() if 'Funding' in k or 'USD-M' in k or 'COIN-M' in k)
        funding_out = sum(v['out'] for k, v in activities.items() if 'Funding' in k or 'USD-M' in k or 'COIN-M' in k)
        
        # Calculate totals
        total_in = trades_in + transfers_in + deposits + funding_in
        total_out = trades_out + trades_fees + transfers_out + withdrawals_out + withdrawals_fees + funding_out
        total_activity = total_in - total_out
        
        rows.append({
            'Account_ID': account_id,
            'Account_Name': get_account_name(account_id),
            'Asset': asset,
            'Trades_In': trades_in,
            'Trades_Out': trades_out,
            'Trades_Fees': trades_fees,
            'Trades_Net': trades_in - trades_out - trades_fees,
            'Transfers_In': transfers_in,
            'Transfers_Out': transfers_out,
            'Transfers_Net': transfers_in - transfers_out,
            'Deposits': deposits,
            'Withdrawals': withdrawals_out,
            'Withdrawal_Fees': withdrawals_fees,
            'Funding_In': funding_in,
            'Funding_Out': funding_out,
            'Funding_Net': funding_in - funding_out,
            'Total_In': total_in,
            'Total_Out': total_out,
            'Total_Activity': total_activity,
        })
    
    return pd.DataFrame(rows)


def load_month_activities(month_str, dry_run=False):
    """
    Load all activity files for a month and combine into activities.csv.
    """
    year, folder_name = MONTH_FOLDERS.get(month_str, (None, None))
    if not year:
        print(f"[ERROR] Unknown month: {month_str}")
        return None
    
    base = GDRIVE_BASE_2025 if year == '2025' else GDRIVE_BASE_2026
    month_folder = Path(base) / folder_name
    raw_folder = month_folder / "Raw Files"
    
    if not raw_folder.exists():
        print(f"[ERROR] Raw Files folder not found: {raw_folder}")
        return None
    
    print(f"\n{'='*60}")
    print(f"  ACTIVITY LOADER: {month_str}")
    print(f"{'='*60}")
    
    all_changes = {}
    
    # Load Spot Trades
    spot_path = raw_folder / "activity_trades_spot.csv"
    spot_changes = load_trades(spot_path, 'Spot')
    print(f"[OK] Spot trades: {len(spot_changes)} account/asset pairs" if spot_changes else "[SKIP] Spot trades: no data")
    all_changes.update(spot_changes)
    
    # Load UM Futures Trades
    um_path = raw_folder / "activity_trades_um.csv"
    um_changes = load_trades(um_path, 'UM Futures')
    print(f"[OK] UM Futures trades: {len(um_changes)} account/asset pairs" if um_changes else "[SKIP] UM Futures trades: no data")
    all_changes.update(um_changes)
    
    # Load CM Futures Trades
    cm_path = raw_folder / "activity_trades_cm.csv"
    cm_changes = load_trades(cm_path, 'CM Futures')
    print(f"[OK] CM Futures trades: {len(cm_changes)} account/asset pairs" if cm_changes else "[SKIP] CM Futures trades: no data")
    all_changes.update(cm_changes)
    
    # Load Cross Margin Trades
    margin_path = raw_folder / "activity_trades_cross_margin.csv"
    margin_changes = load_trades(margin_path, 'Cross Margin')
    print(f"[OK] Cross Margin trades: {len(margin_changes)} account/asset pairs" if margin_changes else "[SKIP] Cross Margin trades: no data")
    all_changes.update(margin_changes)
    
    # Load Transfers
    transfers_path = raw_folder / "activity_transfers.csv"
    transfer_changes = load_transfers(transfers_path)
    print(f"[OK] Transfers: {len(transfer_changes)} account/asset pairs" if transfer_changes else "[SKIP] Transfers: no data")
    all_changes.update(transfer_changes)
    
    # Load Deposits
    deposits_path = raw_folder / "activity_deposits_crypto.csv"
    deposit_changes = load_deposits(deposits_path)
    print(f"[OK] Deposits: {len(deposit_changes)} account/asset pairs" if deposit_changes else "[SKIP] Deposits: no data")
    all_changes.update(deposit_changes)
    
    # Load Withdrawals
    withdrawals_path = raw_folder / "activity_withdrawals_crypto.csv"
    withdrawal_changes = load_withdrawals(withdrawals_path)
    print(f"[OK] Withdrawals: {len(withdrawal_changes)} account/asset pairs" if withdrawal_changes else "[SKIP] Withdrawals: no data")
    all_changes.update(withdrawal_changes)
    
    # Load Funding Fees
    funding_path = raw_folder / "activity_funding_fees.csv"
    funding_changes = load_funding_fees(funding_path)
    print(f"[OK] Funding fees: {len(funding_changes)} account/asset pairs" if funding_changes else "[SKIP] Funding fees: no data")
    all_changes.update(funding_changes)
    
    # Combine all activities
    combined = combine_activities(all_changes)
    
    # Build summary DataFrame
    df = build_activity_summary(combined)
    
    if len(df) == 0:
        print("[WARN] No activity data loaded")
        return None
    
    # Sort for readability
    df = df.sort_values(['Account_Name', 'Asset'])
    
    print(f"\n[COMBINED] {len(df)} total account/asset pairs with activity")
    
    # Summary stats
    print(f"\n[SUMMARY]")
    print(f"  Accounts: {df['Account_ID'].nunique()}")
    print(f"  Assets: {df['Asset'].nunique()}")
    print(f"  Total Trades In: {df['Trades_In'].sum():,.2f}")
    print(f"  Total Trades Out: {df['Trades_Out'].sum():,.2f}")
    print(f"  Total Trades Fees: {df['Trades_Fees'].sum():,.2f}")
    print(f"  Total Transfers In: {df['Transfers_In'].sum():,.2f}")
    print(f"  Total Transfers Out: {df['Transfers_Out'].sum():,.2f}")
    print(f"  Total Deposits: {df['Deposits'].sum():,.2f}")
    print(f"  Total Withdrawals: {df['Withdrawals'].sum():,.2f}")
    print(f"  Total Funding Net: {df['Funding_Net'].sum():,.2f}")
    
    # Show top movers
    print(f"\n[TOP 10 BY TOTAL ACTIVITY (absolute value)]")
    df['Abs_Activity'] = df['Total_Activity'].abs()
    top10 = df.nlargest(10, 'Abs_Activity')[['Account_Name', 'Asset', 'Total_Activity']]
    for _, row in top10.iterrows():
        sign = '+' if row['Total_Activity'] >= 0 else ''
        print(f"  {row['Account_Name']:20} {row['Asset']:8} {sign}{row['Total_Activity']:,.2f}")
    
    df = df.drop('Abs_Activity', axis=1)
    
    if not dry_run:
        # Save to monthly folder
        output_path = month_folder / "activities.csv"
        df.to_csv(output_path, index=False)
        print(f"\n[OUTPUT] Saved to {output_path}")
    else:
        print(f"\n[DRY RUN] Would save to {month_folder / 'activities.csv'}")
    
    return df


def main():
    parser = argparse.ArgumentParser(description="Load activity data for a month")
    parser.add_argument("--month", required=True, help="Month in YYYY-MM format (e.g., 2025-01)")
    parser.add_argument("--dry-run", action="store_true", help="Don't save output")
    args = parser.parse_args()
    
    load_month_activities(args.month, args.dry_run)


if __name__ == "__main__":
    main()
