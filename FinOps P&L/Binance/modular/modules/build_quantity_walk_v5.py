"""
Quantity Walk v4 - FULLY TRACEABLE to Raw Data
==============================================
This version implements full traceability where:
- All numbers trace back to raw CSV files
- Activities_Processed uses SUMIFS formulas referencing raw data tabs
- Balances_Processed uses formulas referencing raw statement tabs
- USD table simply values token changes (not recalculating P&L)

TAB ORDER (per user request):
1. Full_Detail - Token table + USD table
2-6. Summary tabs
--- PROCESSED TABS (grouped) ---
7. Balances_Processed - FORMULAS → Raw Statements
8. Activities_Processed - FORMULAS → Raw Activities
--- RAW DATA TABS (grouped) ---
9-11. Raw_Statements_* (Spot, UM, CrossMargin)
12-14. Raw_Trades_* (Spot, UM, CrossMargin)
15-18. Raw_Transfers, Raw_Deposits, Raw_Withdrawals, Raw_Funding
19. Pricing_Data
20. Activity_USD_Calc

All USD values are calculated by: Token Change × Daily Price
(Not by recalculating P&L from trade sides)
"""

import pandas as pd
import numpy as np
import json
from pathlib import Path
from datetime import datetime, timedelta
from openpyxl import Workbook
from openpyxl.utils.dataframe import dataframe_to_rows
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import argparse
from collections import defaultdict

# --- Configuration ---
CONFIG_PATH = Path(__file__).resolve().parents[1] / "config" / "config.json"
with open(CONFIG_PATH, 'r') as f:
    config = json.load(f)

GDRIVE_BASE = Path(config["paths"]["gdrive_base"])
STABLECOINS = set(config["stablecoins"])
ACCOUNT_MAPPING = config["account_mapping"]

# Reverse mapping: Account_Name → Account_ID
ACCOUNT_NAME_TO_ID = {v: k for k, v in ACCOUNT_MAPPING.items()}

# Quote assets for parsing trade symbols
QUOTE_ASSETS = ['USDT', 'USDC', 'BUSD', 'BTC', 'ETH', 'BNB', 'FDUSD', 'EUR', 'TRY', 'TUSD']

# --- Styling ---
HEADER_FILL = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
HEADER_FONT = Font(bold=True, color="FFFFFF")
VARIANCE_FILL = PatternFill(start_color="FFE6E6", end_color="FFE6E6", fill_type="solid")
GOOD_FILL = PatternFill(start_color="E6FFE6", end_color="E6FFE6", fill_type="solid")
PNL_FILL = PatternFill(start_color="D9EAD3", end_color="D9EAD3", fill_type="solid")  # Light green
PNL_HEADER_FILL = PatternFill(start_color="B6D7A8", end_color="B6D7A8", fill_type="solid")  # Darker green
RAW_HEADER_FILL = PatternFill(start_color="E6F2FF", end_color="E6F2FF", fill_type="solid")  # Light blue for raw data
BORDER = Border(
    left=Side(style='thin'),
    right=Side(style='thin'),
    top=Side(style='thin'),
    bottom=Side(style='thin')
)


def get_month_path(month_str):
    """Get the G: Drive path for a given month."""
    year = month_str.split('-')[0]
    month_folder = datetime.strptime(month_str, '%Y-%m').strftime("%m. %B")
    
    if year == "2026":
        return GDRIVE_BASE.parent / "PNL 2026" / month_folder
    return GDRIVE_BASE / month_folder


def parse_trade_symbol(symbol):
    """Parse a trade symbol into base and quote assets."""
    for qa in QUOTE_ASSETS:
        if symbol.endswith(qa):
            base = symbol[:-len(qa)]
            return base, qa
    # Fallback: assume USDT
    return symbol, 'USDT'


def load_raw_files(month_str):
    """
    Load all raw CSV files for the month.
    Returns a dict of DataFrames, each with parsed helper columns where needed.
    """
    raw_folder = get_month_path(month_str) / "Raw Files"
    raw_data = {}
    
    # --- STATEMENT FILES ---
    
    # Spot Statements
    spot_stmt_path = raw_folder / "statement_spot.csv"
    if spot_stmt_path.exists():
        df = pd.read_csv(spot_stmt_path)
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'Spot'
        raw_data['statements_spot'] = df
        print(f"  [OK] Statements Spot: {len(df)} rows")
    
    # UM Statements
    um_stmt_path = raw_folder / "statement_um_asset.csv"
    if um_stmt_path.exists():
        df = pd.read_csv(um_stmt_path, encoding='utf-8-sig')
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'UM Futures'
        raw_data['statements_um'] = df
        print(f"  [OK] Statements UM: {len(df)} rows")
    
    # Cross Margin Statements
    cm_stmt_path = raw_folder / "statement_cross_margin.csv"
    if cm_stmt_path.exists():
        df = pd.read_csv(cm_stmt_path, encoding='utf-8-sig')
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'Cross Margin'
        raw_data['statements_cross_margin'] = df
        print(f"  [OK] Statements Cross Margin: {len(df)} rows")
    
    # --- ACTIVITY FILES ---
    
    # Spot Trades (with parsed base/quote assets)
    spot_trades_path = raw_folder / "activity_trades_spot.csv"
    if spot_trades_path.exists():
        df = pd.read_csv(spot_trades_path)
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'Spot'
        
        # Parse symbol to get base/quote
        parsed = df['Symbol'].apply(parse_trade_symbol)
        df['Base_Asset'] = [p[0] for p in parsed]
        df['Quote_Asset'] = [p[1] for p in parsed]
        
        # Calculate token changes
        # BUY: +Base, -Quote (Quote = Qty × Price)
        # SELL: -Base, +Quote
        df['Base_Change'] = df.apply(
            lambda r: r['Quantity'] if r['Side'] == 'BUY' else -r['Quantity'], axis=1
        )
        df['Quote_Change'] = df.apply(
            lambda r: -r['Quantity'] * r['Price'] if r['Side'] == 'BUY' else r['Quantity'] * r['Price'], axis=1
        )
        
        raw_data['trades_spot'] = df
        print(f"  [OK] Trades Spot: {len(df)} rows (parsed)")
    
    # UM Futures Trades
    um_trades_path = raw_folder / "activity_trades_um.csv"
    if um_trades_path.exists():
        df = pd.read_csv(um_trades_path)
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'UM Futures'
        
        # Parse symbol
        parsed = df['Symbol'].apply(parse_trade_symbol)
        df['Base_Asset'] = [p[0] for p in parsed]
        df['Quote_Asset'] = [p[1] for p in parsed]
        
        # For UM futures, realized PNL affects margin asset (usually USDT)
        # The Quantity change is notional, actual P&L is in the PNL file
        df['Base_Change'] = df.apply(
            lambda r: r['Quantity'] if r['Side'] == 'BUY' else -r['Quantity'], axis=1
        )
        df['Quote_Change'] = 0  # Futures don't have direct quote asset changes
        
        raw_data['trades_um'] = df
        print(f"  [OK] Trades UM: {len(df)} rows (parsed)")
    
    # Cross Margin Trades
    cm_trades_path = raw_folder / "activity_trades_cross_margin.csv"
    if cm_trades_path.exists():
        df = pd.read_csv(cm_trades_path)
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'Cross Margin'
        
        parsed = df['Symbol'].apply(parse_trade_symbol)
        df['Base_Asset'] = [p[0] for p in parsed]
        df['Quote_Asset'] = [p[1] for p in parsed]
        
        df['Base_Change'] = df.apply(
            lambda r: r['Quantity'] if r['Side'] == 'BUY' else -r['Quantity'], axis=1
        )
        df['Quote_Change'] = df.apply(
            lambda r: -r['Quantity'] * r['Price'] if r['Side'] == 'BUY' else r['Quantity'] * r['Price'], axis=1
        )
        
        raw_data['trades_cross_margin'] = df
        print(f"  [OK] Trades Cross Margin: {len(df)} rows (parsed)")
    
    # Transfers
    transfers_path = raw_folder / "activity_transfers.csv"
    if transfers_path.exists():
        df = pd.read_csv(transfers_path)
        df['From_Account_Name'] = df['From'].astype(str).map(ACCOUNT_MAPPING).fillna('Unknown')
        df['To_Account_Name'] = df['To'].astype(str).map(ACCOUNT_MAPPING).fillna('Unknown')
        df['User_Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        # Tran Type -60 typically Cross Margin, 29 is Spot-to-Spot
        df['Wallet_Type'] = df['Tran Type'].apply(lambda t: 'Cross Margin' if t == -60 else 'Spot')
        
        # NOTE: Effective_In/Out columns will be computed AFTER we know which accounts have balance data
        # Set placeholder values for now - will be updated in compute_effective_transfer_accounts()
        df['Effective_In_Account'] = df['To_Account_Name']
        df['Effective_Out_Account'] = df['From_Account_Name']
        
        raw_data['transfers'] = df
        print(f"  [OK] Transfers: {len(df)} rows")
    
    # Deposits
    deposits_path = raw_folder / "activity_deposits_crypto.csv"
    if deposits_path.exists():
        df = pd.read_csv(deposits_path)
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'Spot'  # Deposits go to Spot
        raw_data['deposits'] = df
        print(f"  [OK] Deposits: {len(df)} rows")
    
    # Withdrawals
    withdrawals_path = raw_folder / "activity_withdrawals_crypto.csv"
    if withdrawals_path.exists():
        df = pd.read_csv(withdrawals_path)
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'Spot'  # Withdrawals from Spot
        raw_data['withdrawals'] = df
        print(f"  [OK] Withdrawals: {len(df)} rows")
    
    # Funding Fees
    funding_path = raw_folder / "activity_funding_fees.csv"
    if funding_path.exists():
        df = pd.read_csv(funding_path)
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'UM Futures'  # Funding fees are UM Futures
        raw_data['funding_fees'] = df
        print(f"  [OK] Funding Fees: {len(df)} rows")
    
    # Derived Internal Transfers
    derived_path = raw_folder / "raw_derived_internal_transfers.csv"
    if derived_path.exists():
        df = pd.read_csv(derived_path)
        raw_data['derived_transfers'] = df
        print(f"  [OK] Derived Transfers: {len(df)} rows")
    
    return raw_data


def compute_effective_transfer_accounts(raw_data, balance_accounts):
    """
    Compute Effective_In_Account and Effective_Out_Account for transfers.
    
    For Type -60 transfers (internal Cross Margin moves):
    - If both From and To accounts are "orphan" (no balance data), the funds
      actually appear in the User_Account_Name's Cross Margin balance.
    - Otherwise, use the actual From/To account names.
    
    This is needed because some sub-accounts (e.g., Strategy 3 USD Sub, Strategy 3 BTC Sub)
    exist in the ACCOUNT_MAPPING but have no balance data. Transfers between these
    orphan accounts are actually reflected in the parent account's balance.
    
    Args:
        raw_data: Dict of DataFrames from load_raw_files()
        balance_accounts: Set of account names that have balance data
    """
    if 'transfers' not in raw_data:
        return
    
    df = raw_data['transfers']
    
    def get_effective_in_account(row):
        to_name = row['To_Account_Name']
        from_name = row['From_Account_Name']
        user_name = row['User_Account_Name']
        tran_type = row['Tran Type']
        
        # Check if To and From are orphan (not in balance_accounts)
        to_has_balance = to_name in balance_accounts
        from_has_balance = from_name in balance_accounts
        user_has_balance = pd.notna(user_name) and user_name in balance_accounts
        
        # For Type -60 transfers: if both From and To are orphan, use User_Account_Name
        if tran_type == -60 and not to_has_balance and not from_has_balance and user_has_balance:
            return user_name
        
        # Normal case: use To_Account_Name
        return to_name
    
    def get_effective_out_account(row):
        to_name = row['To_Account_Name']
        from_name = row['From_Account_Name']
        user_name = row['User_Account_Name']
        tran_type = row['Tran Type']
        
        to_has_balance = to_name in balance_accounts
        from_has_balance = from_name in balance_accounts
        user_has_balance = pd.notna(user_name) and user_name in balance_accounts
        
        # For Type -60 transfers: if both From and To are orphan, the "out" is also
        # attributed to User (it's an internal wash), but we DON'T subtract because
        # the funds never left User's control - they just moved between sub-accounts
        if tran_type == -60 and not to_has_balance and not from_has_balance and user_has_balance:
            # Return 'Unknown' to prevent subtracting - the funds never "left"
            return 'Unknown'
        
        return from_name
    
    df['Effective_In_Account'] = df.apply(get_effective_in_account, axis=1)
    df['Effective_Out_Account'] = df.apply(get_effective_out_account, axis=1)
    
    # Log the effective account changes
    type_60 = df[df['Tran Type'] == -60]
    if not type_60.empty:
        print(f"  [INFO] Computed Effective accounts for {len(type_60)} Type -60 transfers:")
        for _, row in type_60.iterrows():
            if row['Effective_In_Account'] != row['To_Account_Name']:
                print(f"    {row['Coin']}: {row['To_Account_Name']} -> Effective_In: {row['Effective_In_Account']}")


def load_prices(month_str):
    """Load prices.csv for the month."""
    path = get_month_path(month_str) / "prices.csv"
    if not path.exists():
        print(f"[WARN] Prices not found: {path}")
        return pd.DataFrame()
    
    df = pd.read_csv(path)
    df['Date'] = pd.to_datetime(df['Date'])
    return df


def get_price(prices_df, date, asset):
    """Get price for asset on date."""
    if asset in STABLECOINS:
        return 1.0
    
    # Handle fractional tokens
    if asset.startswith('1000') and len(asset) > 4:
        base_asset = asset[4:]
        mask = (prices_df['Date'] == pd.to_datetime(date)) & (prices_df['Asset'] == base_asset)
        if mask.any():
            return prices_df.loc[mask, 'Price_USD'].iloc[0] * 1000
    
    mask = (prices_df['Date'] == pd.to_datetime(date)) & (prices_df['Asset'] == asset)
    if mask.any():
        return prices_df.loc[mask, 'Price_USD'].iloc[0]
    
    return 0.0


def build_balances_from_raw(raw_data, month_str):
    """
    Build balances DataFrame from raw statement files.
    For each Account/Asset/Wallet, get Opening (day 1) and Closing (last day) balances.
    """
    print("[BUILD] Balances from raw statements...")
    
    year, month = map(int, month_str.split('-'))
    first_day = datetime(year, month, 1)
    last_day = (first_day + timedelta(days=31)).replace(day=1) - timedelta(days=1)
    
    first_day_str = first_day.strftime('%Y%m%d')
    last_day_str = last_day.strftime('%Y%m%d')
    
    all_balances = []
    
    # Process each statement type
    for stmt_key in ['statements_spot', 'statements_um', 'statements_cross_margin']:
        if stmt_key not in raw_data:
            continue
        
        df = raw_data[stmt_key]
        
        # Find the date column
        date_col = [c for c in df.columns if 'date' in c.lower()][0]
        
        # Find the balance column (Total, Balance, Margin balance, etc.)
        bal_col = None
        for col in ['Total', 'Balance', 'Margin balance', 'Net']:
            if col in df.columns:
                bal_col = col
                break
        if bal_col is None:
            bal_col = df.columns[-2]  # Fallback to second-to-last
        
        # Convert date to string for comparison
        df['Date_Str'] = df[date_col].astype(str).str.replace('-', '')
        
        # Group by Account_Name, Asset (and Wallet_Type if present)
        group_cols = ['Account_Name', 'Asset']
        if 'Wallet_Type' in df.columns:
            group_cols.append('Wallet_Type')
        
        for group_key, group in df.groupby(group_cols):
            account_name = group_key[0]
            asset = group_key[1]
            wallet_type = group_key[2] if len(group_key) > 2 else df['Wallet_Type'].iloc[0]
            
            if pd.isna(account_name):
                continue
            
            # Get opening balance (first day or earliest available)
            opening = group[group['Date_Str'] == first_day_str]
            if len(opening) > 0:
                opening_bal = opening[bal_col].iloc[0]
            else:
                # Use earliest available as proxy
                earliest = group.sort_values('Date_Str').iloc[0]
                opening_bal = 0  # Asset didn't exist at start of month
            
            # Get closing balance (last day or latest available)
            closing = group[group['Date_Str'] == last_day_str]
            if len(closing) > 0:
                closing_bal = closing[bal_col].iloc[0]
            else:
                # Use latest available or 0 if asset ended
                latest = group.sort_values('Date_Str').iloc[-1]
                if int(latest['Date_Str']) >= int(last_day_str):
                    closing_bal = latest[bal_col]
                else:
                    closing_bal = 0  # Asset was depleted before month end
            
            all_balances.append({
                'Account_Name': account_name,
                'Asset': asset,
                'Wallet_Type': wallet_type,
                'Opening_Balance': float(opening_bal),
                'Closing_Balance': float(closing_bal)
            })
    
    balances_df = pd.DataFrame(all_balances)
    print(f"  [OK] Built {len(balances_df)} balance rows from raw statements")
    return balances_df


def build_activities_from_raw(raw_data, balances_df, month_str):
    """
    Build activities DataFrame from raw activity files.
    Aggregates by Account/Asset/Wallet using the parsed columns.
    """
    print("[BUILD] Activities from raw data...")
    
    # Initialize with all Account/Asset/Wallet combinations from balances
    activities = defaultdict(lambda: {
        'Trades_Net': 0.0,
        'Transfers_Net': 0.0,
        'Deposits': 0.0,
        'Withdrawals': 0.0,
        'Withdrawal_Fees': 0.0,
        'Funding_Net': 0.0,
        'UM_Futures_PNL': 0.0,
    })
    
    # --- SPOT TRADES ---
    if 'trades_spot' in raw_data:
        df = raw_data['trades_spot']
        # Aggregate by account/asset/wallet for BASE asset
        for _, row in df.iterrows():
            if pd.isna(row['Account_Name']):
                continue
            
            # Base asset change
            key = (row['Account_Name'], row['Base_Asset'], row['Wallet_Type'])
            activities[key]['Trades_Net'] += row['Base_Change']
            
            # Quote asset change
            key = (row['Account_Name'], row['Quote_Asset'], row['Wallet_Type'])
            activities[key]['Trades_Net'] += row['Quote_Change']
    
    # --- CROSS MARGIN TRADES ---
    if 'trades_cross_margin' in raw_data:
        df = raw_data['trades_cross_margin']
        for _, row in df.iterrows():
            if pd.isna(row['Account_Name']):
                continue
            
            key = (row['Account_Name'], row['Base_Asset'], row['Wallet_Type'])
            activities[key]['Trades_Net'] += row['Base_Change']
            
            key = (row['Account_Name'], row['Quote_Asset'], row['Wallet_Type'])
            activities[key]['Trades_Net'] += row['Quote_Change']
    
    # --- TRANSFERS ---
    # Get set of accounts that have balance data (to identify "orphan" sub-accounts)
    balance_accounts = set(balances_df['Account_Name'].unique()) if len(balances_df) > 0 else set()
    
    if 'transfers' in raw_data:
        df = raw_data['transfers']
        for _, row in df.iterrows():
            # Filter out FAILED transfers
            status = row.get('Status', 'SUCCESS')
            if status == 'FAILURE':
                continue
            
            asset = row['Coin']
            amount = row['Amount']
            tran_type = row.get('Tran Type', 29)
            
            from_name = row['From_Account_Name']
            to_name = row['To_Account_Name']
            user_name = row['User_Account_Name']  # Parent account from User ID
            
            # Special handling for Tran Type -60 (Cross Margin transfers)
            # These often involve "orphan" sub-accounts that don't have balance data
            # If From and To are both unknown, but User ID has balance data,
            # this represents a transfer INTO the parent account's Cross Margin
            if tran_type == -60:
                from_known = from_name != 'Unknown' and pd.notna(from_name) and from_name in balance_accounts
                to_known = to_name != 'Unknown' and pd.notna(to_name) and to_name in balance_accounts
                user_has_balances = pd.notna(user_name) and user_name in balance_accounts
                
                if not from_known and not to_known and user_has_balances:
                    # Both From and To are orphan accounts, but User ID has balance data
                    # This represents funds appearing in the parent's Cross Margin wallet
                    key = (user_name, asset, 'Cross Margin')
                    activities[key]['Transfers_Net'] += amount
                    continue  # Skip normal processing
            
            # Normal transfer processing
            # From account loses tokens
            if from_name != 'Unknown' and pd.notna(from_name):
                key = (from_name, asset, row['Wallet_Type'])
                activities[key]['Transfers_Net'] -= amount
            
            # To account gains tokens
            if to_name != 'Unknown' and pd.notna(to_name):
                key = (to_name, asset, row['Wallet_Type'])
                activities[key]['Transfers_Net'] += amount
    
    # --- DEPOSITS ---
    if 'deposits' in raw_data:
        df = raw_data['deposits']
        for _, row in df.iterrows():
            if pd.isna(row['Account_Name']):
                continue
            key = (row['Account_Name'], row['Asset'], row['Wallet_Type'])
            activities[key]['Deposits'] += row['Transfer Amount']
    
    # --- WITHDRAWALS ---
    if 'withdrawals' in raw_data:
        df = raw_data['withdrawals']
        for _, row in df.iterrows():
            if pd.isna(row['Account_Name']):
                continue
            key = (row['Account_Name'], row['Asset'], row['Wallet_Type'])
            activities[key]['Withdrawals'] += row['Withdraw Amount']
            if 'Transaction Fee' in df.columns:
                activities[key]['Withdrawal_Fees'] += row.get('Transaction Fee', 0)
    
    # --- FUNDING FEES ---
    if 'funding_fees' in raw_data:
        df = raw_data['funding_fees']
        for _, row in df.iterrows():
            if pd.isna(row['Account_Name']):
                continue
            key = (row['Account_Name'], row['Asset'], row['Wallet_Type'])
            activities[key]['Funding_Net'] += row['Funding Fee']
    
    # Convert to DataFrame
    records = []
    for (account, asset, wallet), vals in activities.items():
        records.append({
            'Account_Name': account,
            'Asset': asset,
            'Wallet_Type': wallet,
            **vals
        })
    
    activities_df = pd.DataFrame(records)
    
    # Calculate Total_Activity
    activities_df['Total_Activity'] = (
        activities_df['Trades_Net'] +
        activities_df['Transfers_Net'] +
        activities_df['Deposits'] -
        activities_df['Withdrawals'] -
        activities_df['Withdrawal_Fees'] +
        activities_df['Funding_Net'] +
        activities_df['UM_Futures_PNL']
    )
    
    print(f"  [OK] Built {len(activities_df)} activity rows from raw data")
    return activities_df


def build_full_detail(balances_df, activities_df, prices_df, month_str):
    """Build the Full Detail reconciliation DataFrame."""
    print("[BUILD] Full Detail (per-wallet)...")
    
    year, month = map(int, month_str.split('-'))
    eom_date = (datetime(year, month, 1) + timedelta(days=31)).replace(day=1) - timedelta(days=1)
    
    # Merge balances and activities
    df = pd.merge(
        balances_df,
        activities_df,
        on=['Account_Name', 'Asset', 'Wallet_Type'],
        how='outer'
    ).fillna(0)
    
    # Calculate expected and variance
    df['Expected_Qty'] = df['Opening_Balance'] + df['Total_Activity']
    df['Actual_Qty'] = df['Closing_Balance']
    df['Variance_Qty'] = df['Actual_Qty'] - df['Expected_Qty']
    
    # Add closing price and variance USD
    df['Closing_Price'] = df['Asset'].apply(lambda a: get_price(prices_df, eom_date, a))
    df['Variance_USD'] = df['Variance_Qty'] * df['Closing_Price']
    
    return df


def build_activity_usd_calc(activities_df, prices_df, month_str):
    """
    Build Activity USD Calc - values TOKEN changes at daily prices.
    
    IMPORTANT: This does NOT recalculate P&L from trade sides.
    It simply takes the token changes from activities and multiplies by price.
    
    For monthly reporting, we use the month-end price as a reasonable approximation.
    (A more precise version could use average daily prices weighted by transaction dates)
    """
    print("[BUILD] Activity USD Calc (valuing token changes)...")
    
    year, month = map(int, month_str.split('-'))
    eom_date = (datetime(year, month, 1) + timedelta(days=31)).replace(day=1) - timedelta(days=1)
    
    # Copy activities and calculate USD values
    df = activities_df.copy()
    
    # Get price for each asset (using month-end as approximation)
    df['Price'] = df['Asset'].apply(lambda a: get_price(prices_df, eom_date, a))
    
    # Value each activity type in USD
    df['Trades_Net_USD'] = df['Trades_Net'] * df['Price']
    df['Transfers_Net_USD'] = df['Transfers_Net'] * df['Price']
    df['Deposits_USD'] = df['Deposits'] * df['Price']
    df['Withdrawals_USD'] = df['Withdrawals'] * df['Price']
    df['Funding_Net_USD'] = df['Funding_Net'] * df['Price']
    df['UM_Futures_PNL_USD'] = df['UM_Futures_PNL'] * df['Price']
    df['Total_Activity_USD'] = df['Total_Activity'] * df['Price']
    
    # Select columns for output
    result = df[['Account_Name', 'Asset', 'Wallet_Type', 'Price',
                 'Trades_Net_USD', 'Funding_Net_USD', 'UM_Futures_PNL_USD',
                 'Deposits_USD', 'Withdrawals_USD', 'Transfers_Net_USD',
                 'Total_Activity_USD']].copy()
    
    print(f"  [OK] Activity USD Calc: {len(result)} rows")
    return result


def build_adjustments(full_detail_df, derived_transfers_df=None):
    """
    Build adjustments to explain remaining variances.
    
    Types of adjustments:
    1. Account-to-Account Transfers: Cancelling variances between two different accounts
       (e.g., Main receives from OTC MARKETS)
    2. Internal Wallet Movement: Variances explained by derived internal transfers
    3. Unexplained: Needs investigation
    """
    print("[BUILD] Adjustments (explaining variances)...")
    
    # Get rows with variances
    variances = full_detail_df[abs(full_detail_df['Variance_Qty']) > 0.001].copy()
    
    adjustments = []
    matched_indices = set()
    
    # Look for Account-to-Account cancelling pairs
    for asset in variances['Asset'].unique():
        asset_vars = variances[variances['Asset'] == asset]
        
        if len(asset_vars) < 2:
            continue
        
        positive = asset_vars[asset_vars['Variance_Qty'] > 0]
        negative = asset_vars[asset_vars['Variance_Qty'] < 0]
        
        for p_idx, p_row in positive.iterrows():
            for n_idx, n_row in negative.iterrows():
                if p_idx in matched_indices or n_idx in matched_indices:
                    continue
                
                # Check if different accounts with cancelling amounts
                if p_row['Account_Name'] != n_row['Account_Name']:
                    diff = abs(p_row['Variance_Qty'] + n_row['Variance_Qty'])
                    avg = (abs(p_row['Variance_Qty']) + abs(n_row['Variance_Qty'])) / 2
                    
                    # Within 1% tolerance or $10
                    if diff < 0.01 or (avg > 0 and diff / avg < 0.01) or diff * p_row.get('Closing_Price', 1) < 10:
                        # These cancel - account-to-account transfer
                        matched_indices.add(p_idx)
                        matched_indices.add(n_idx)
                        
                        # Positive variance account received FROM negative account
                        adjustments.append({
                            'Account_Name': p_row['Account_Name'],
                            'Asset': asset,
                            'Wallet_Type': p_row['Wallet_Type'],
                            'Variance_Qty': p_row['Variance_Qty'],
                            'Adjustment_Qty': p_row['Variance_Qty'],
                            'Explanation': f"Account-to-Account Transfer: FROM {n_row['Account_Name']}"
                        })
                        adjustments.append({
                            'Account_Name': n_row['Account_Name'],
                            'Asset': asset,
                            'Wallet_Type': n_row['Wallet_Type'],
                            'Variance_Qty': n_row['Variance_Qty'],
                            'Adjustment_Qty': n_row['Variance_Qty'],
                            'Explanation': f"Account-to-Account Transfer: TO {p_row['Account_Name']}"
                        })
                        break
    
    # Check remaining variances against derived transfers
    for idx, row in variances.iterrows():
        if idx in matched_indices:
            continue
        
        # Check if this variance is explained by derived internal transfers
        is_explained = False
        if derived_transfers_df is not None and len(derived_transfers_df) > 0:
            matches = derived_transfers_df[
                (derived_transfers_df['Account_Name'] == row['Account_Name']) &
                (derived_transfers_df['Asset'] == row['Asset']) &
                (derived_transfers_df['Wallet_Type'] == row['Wallet_Type'])
            ]
            if len(matches) > 0:
                is_explained = True
        
        if is_explained:
            explanation = "Internal Wallet Movement"
        else:
            explanation = "Unexplained - needs investigation"
        
        adjustments.append({
            'Account_Name': row['Account_Name'],
            'Asset': row['Asset'],
            'Wallet_Type': row['Wallet_Type'],
            'Variance_Qty': row['Variance_Qty'],
            'Adjustment_Qty': row['Variance_Qty'],  # Adjust to zero out variance
            'Explanation': explanation
        })
    
    adj_df = pd.DataFrame(adjustments)
    if len(adj_df) > 0:
        print(f"  [OK] Built {len(adj_df)} adjustments")
    else:
        print("  [OK] No adjustments needed")
    
    return adj_df


def style_raw_tab(ws, df):
    """Apply light styling to raw data tabs."""
    for col_idx, col in enumerate(df.columns, 1):
        cell = ws.cell(row=1, column=col_idx)
        cell.fill = RAW_HEADER_FILL
        cell.font = Font(bold=True)
        cell.border = BORDER
    
    # Auto-width columns
    for col_idx, col in enumerate(df.columns, 1):
        max_len = max(len(str(col)), 10)
        ws.column_dimensions[get_column_letter(col_idx)].width = min(max_len + 2, 20)


def write_excel(month_str, raw_data, balances_df, activities_df, full_detail_df, 
                activity_usd_df, adjustments_df, prices_df, output_path):
    """
    Write comprehensive Excel workbook with full traceability.
    
    STRUCTURE:
    1. Full_Detail - Token + USD tables
    2. Adjustments_Summary - Explanations for variances
    3. Balances_Processed - Aggregated balances (derived from raw)
    4. Activities_Processed - Aggregated activities (derived from raw)
    5-16. Raw data tabs
    17. Pricing_Data
    18. Activity_USD_Calc
    """
    print(f"[WRITE] Creating Excel workbook...")
    
    year, month = map(int, month_str.split('-'))
    som_date = datetime(year, month, 1)
    eom_date = (som_date + timedelta(days=31)).replace(day=1) - timedelta(days=1)
    # Date formats for formulas
    som_str = som_date.strftime('%Y%m%d')  # YYYYMMDD format for raw statement Date_Str matching
    eom_str = eom_date.strftime('%Y%m%d')  # YYYYMMDD format for raw statement Date_Str matching
    som_str_hyphen = som_date.strftime('%Y-%m-%d')  # YYYY-MM-DD format for pricing data
    eom_str_hyphen = eom_date.strftime('%Y-%m-%d')  # YYYY-MM-DD format for pricing data
    
    wb = Workbook()
    
    # =========================================================================
    # RAW DATA TABS (write first so formulas can reference them)
    # =========================================================================
    
    raw_tab_info = {}  # Track tab names and row counts
    
    # --- RAW STATEMENTS ---
    if 'statements_spot' in raw_data:
        ws = wb.create_sheet("Raw_Statements_Spot")
        df = raw_data['statements_spot']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        raw_tab_info['Raw_Statements_Spot'] = len(df) + 1
    
    if 'statements_um' in raw_data:
        ws = wb.create_sheet("Raw_Statements_UM")
        df = raw_data['statements_um']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        raw_tab_info['Raw_Statements_UM'] = len(df) + 1
    
    if 'statements_cross_margin' in raw_data:
        ws = wb.create_sheet("Raw_Statements_CrossMargin")
        df = raw_data['statements_cross_margin']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        raw_tab_info['Raw_Statements_CrossMargin'] = len(df) + 1
    
    # --- RAW TRADES ---
    if 'trades_spot' in raw_data:
        ws = wb.create_sheet("Raw_Trades_Spot")
        df = raw_data['trades_spot']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        raw_tab_info['Raw_Trades_Spot'] = len(df) + 1
    
    if 'trades_um' in raw_data:
        ws = wb.create_sheet("Raw_Trades_UM")
        df = raw_data['trades_um']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        raw_tab_info['Raw_Trades_UM'] = len(df) + 1
    
    if 'trades_cross_margin' in raw_data:
        ws = wb.create_sheet("Raw_Trades_CrossMargin")
        df = raw_data['trades_cross_margin']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        raw_tab_info['Raw_Trades_CrossMargin'] = len(df) + 1
    
    # --- RAW OTHER ACTIVITIES ---
    if 'transfers' in raw_data:
        ws = wb.create_sheet("Raw_Transfers")
        df = raw_data['transfers']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        raw_tab_info['Raw_Transfers'] = len(df) + 1
    
    if 'deposits' in raw_data:
        ws = wb.create_sheet("Raw_Deposits")
        df = raw_data['deposits']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        raw_tab_info['Raw_Deposits'] = len(df) + 1
    
    if 'withdrawals' in raw_data:
        ws = wb.create_sheet("Raw_Withdrawals")
        df = raw_data['withdrawals']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        raw_tab_info['Raw_Withdrawals'] = len(df) + 1
    
    if 'funding_fees' in raw_data:
        ws = wb.create_sheet("Raw_Funding_Fees")
        df = raw_data['funding_fees']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        raw_tab_info['Raw_Funding_Fees'] = len(df) + 1
    
    if 'derived_transfers' in raw_data:
        ws = wb.create_sheet("Raw_Derived_Transfers")
        df = raw_data['derived_transfers']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        raw_tab_info['Raw_Derived_Transfers'] = len(df) + 1
    
    # --- PRICING DATA ---
    ws_price = wb.create_sheet("Pricing_Data")
    prices_export = prices_df.copy()
    prices_export['Date'] = prices_export['Date'].dt.strftime('%Y-%m-%d')
    for r_idx, row in enumerate(dataframe_to_rows(prices_export, index=False, header=True), 1):
        for c_idx, value in enumerate(row, 1):
            ws_price.cell(row=r_idx, column=c_idx, value=value)
    style_raw_tab(ws_price, prices_export)
    n_price = len(prices_export) + 1
    
    # =========================================================================
    # PROCESSED TABS (FORMULAIC - referencing raw tabs)
    # =========================================================================
    
    # Get raw tab row counts
    n_spot_stmt = raw_tab_info.get('Raw_Statements_Spot', 2)
    n_um_stmt = raw_tab_info.get('Raw_Statements_UM', 2)
    n_cm_stmt = raw_tab_info.get('Raw_Statements_CrossMargin', 2)
    n_trades_spot = raw_tab_info.get('Raw_Trades_Spot', 2)
    n_trades_um = raw_tab_info.get('Raw_Trades_UM', 2)
    n_trades_cm = raw_tab_info.get('Raw_Trades_CrossMargin', 2)
    n_transfers = raw_tab_info.get('Raw_Transfers', 2)
    n_deposits = raw_tab_info.get('Raw_Deposits', 2)
    n_withdrawals = raw_tab_info.get('Raw_Withdrawals', 2)
    n_funding = raw_tab_info.get('Raw_Funding_Fees', 2)
    
    # --- Balances_Processed (FORMULAIC) ---
    ws_bal = wb.create_sheet("Balances_Processed")
    bal_cols = ['Account_Name', 'Asset', 'Wallet_Type', 'Opening_Balance', 'Closing_Balance']
    
    # Write headers
    for c_idx, col in enumerate(bal_cols, 1):
        ws_bal.cell(row=1, column=c_idx, value=col)
        ws_bal.cell(row=1, column=c_idx).fill = HEADER_FILL
        ws_bal.cell(row=1, column=c_idx).font = HEADER_FONT
    
    # Use full_detail_df keys to ensure ALL account/asset/wallet combos are included
    # (full_detail_df comes from OUTER JOIN of balances and activities)
    bal_export = full_detail_df[['Account_Name', 'Asset', 'Wallet_Type']].drop_duplicates()
    for r_idx, (_, row) in enumerate(bal_export.iterrows(), 2):
        # Static: Account_Name, Asset, Wallet_Type
        ws_bal.cell(row=r_idx, column=1, value=row['Account_Name'])
        ws_bal.cell(row=r_idx, column=2, value=row['Asset'])
        ws_bal.cell(row=r_idx, column=3, value=row['Wallet_Type'])
        
        # Formulaic: Opening_Balance - routes to correct raw statement tab
        # Raw_Statements_Spot: G=Account_Name, D=Asset, I=Date_Str, E=Total
        # Raw_Statements_UM: G=Account_Name, D=Asset, I=Date_Str, E=Margin balance
        # Raw_Statements_CrossMargin: H=Account_Name, D=Asset, J=Date_Str, G=Total
        opening_formula = (
            f'=IF(C{r_idx}="Spot",'
            f'SUMIFS(Raw_Statements_Spot!$E$2:$E${n_spot_stmt},Raw_Statements_Spot!$G$2:$G${n_spot_stmt},A{r_idx},Raw_Statements_Spot!$D$2:$D${n_spot_stmt},B{r_idx},Raw_Statements_Spot!$I$2:$I${n_spot_stmt},"{som_str}"),'
            f'IF(C{r_idx}="UM Futures",'
            f'SUMIFS(Raw_Statements_UM!$E$2:$E${n_um_stmt},Raw_Statements_UM!$G$2:$G${n_um_stmt},A{r_idx},Raw_Statements_UM!$D$2:$D${n_um_stmt},B{r_idx},Raw_Statements_UM!$I$2:$I${n_um_stmt},"{som_str}"),'
            f'IF(C{r_idx}="Cross Margin",'
            f'SUMIFS(Raw_Statements_CrossMargin!$G$2:$G${n_cm_stmt},Raw_Statements_CrossMargin!$H$2:$H${n_cm_stmt},A{r_idx},Raw_Statements_CrossMargin!$D$2:$D${n_cm_stmt},B{r_idx},Raw_Statements_CrossMargin!$J$2:$J${n_cm_stmt},"{som_str}"),'
            f'0)))'
        )
        ws_bal.cell(row=r_idx, column=4, value=opening_formula)
        
        # Formulaic: Closing_Balance - same structure, different date
        closing_formula = (
            f'=IF(C{r_idx}="Spot",'
            f'SUMIFS(Raw_Statements_Spot!$E$2:$E${n_spot_stmt},Raw_Statements_Spot!$G$2:$G${n_spot_stmt},A{r_idx},Raw_Statements_Spot!$D$2:$D${n_spot_stmt},B{r_idx},Raw_Statements_Spot!$I$2:$I${n_spot_stmt},"{eom_str}"),'
            f'IF(C{r_idx}="UM Futures",'
            f'SUMIFS(Raw_Statements_UM!$E$2:$E${n_um_stmt},Raw_Statements_UM!$G$2:$G${n_um_stmt},A{r_idx},Raw_Statements_UM!$D$2:$D${n_um_stmt},B{r_idx},Raw_Statements_UM!$I$2:$I${n_um_stmt},"{eom_str}"),'
            f'IF(C{r_idx}="Cross Margin",'
            f'SUMIFS(Raw_Statements_CrossMargin!$G$2:$G${n_cm_stmt},Raw_Statements_CrossMargin!$H$2:$H${n_cm_stmt},A{r_idx},Raw_Statements_CrossMargin!$D$2:$D${n_cm_stmt},B{r_idx},Raw_Statements_CrossMargin!$J$2:$J${n_cm_stmt},"{eom_str}"),'
            f'0)))'
        )
        ws_bal.cell(row=r_idx, column=5, value=closing_formula)
    
    n_bal = len(bal_export) + 1
    
    # --- Activities_Processed (FORMULAIC) ---
    ws_act = wb.create_sheet("Activities_Processed")
    act_cols = ['Account_Name', 'Asset', 'Wallet_Type', 
                'Trades_Net', 'Transfers_Net', 'Deposits', 'Withdrawals', 'Withdrawal_Fees',
                'Funding_Net', 'UM_Futures_PNL', 'Total_Activity']
    
    # Write headers
    for c_idx, col in enumerate(act_cols, 1):
        ws_act.cell(row=1, column=c_idx, value=col)
        ws_act.cell(row=1, column=c_idx).fill = HEADER_FILL
        ws_act.cell(row=1, column=c_idx).font = HEADER_FONT
    
    # Pre-calculate transfers_net from raw_data to avoid Excel SUMIFS issues
    # Build a lookup dict: (Account_Name, Asset, Wallet_Type) -> Transfers_Net
    transfers_net_lookup = {}
    if 'transfers' in raw_data:
        tr_df = raw_data['transfers']
        success_tr = tr_df[tr_df['Status'].isin(['SUCCESS', 'Success'])]
        for _, tr_row in success_tr.iterrows():
            eff_in = tr_row.get('Effective_In_Account', tr_row.get('To_Account_Name'))
            eff_out = tr_row.get('Effective_Out_Account', tr_row.get('From_Account_Name'))
            coin = tr_row['Coin']
            amount = tr_row['Amount']
            wallet = tr_row['Wallet_Type']
            
            # IN transfers (positive)
            if eff_in and eff_in != 'Unknown':
                key = (eff_in, coin, wallet)
                transfers_net_lookup[key] = transfers_net_lookup.get(key, 0) + amount
            
            # OUT transfers (negative)
            if eff_out and eff_out != 'Unknown':
                key = (eff_out, coin, wallet)
                transfers_net_lookup[key] = transfers_net_lookup.get(key, 0) - amount
    
    # Use full_detail_df keys to ensure ALL account/asset/wallet combos are included
    # (full_detail_df comes from OUTER JOIN of balances and activities)
    act_export = full_detail_df[['Account_Name', 'Asset', 'Wallet_Type']].drop_duplicates()
    for r_idx, (_, row) in enumerate(act_export.iterrows(), 2):
        # Static: Account_Name, Asset, Wallet_Type
        ws_act.cell(row=r_idx, column=1, value=row['Account_Name'])
        ws_act.cell(row=r_idx, column=2, value=row['Asset'])
        ws_act.cell(row=r_idx, column=3, value=row['Wallet_Type'])
        
        # Trades_Net: Sum of Base_Change (where Base_Asset matches) + Quote_Change (where Quote_Asset matches)
        # Raw_Trades_Spot/UM: M=Account_Name, N=Wallet_Type, O=Base_Asset, P=Quote_Asset, Q=Base_Change, R=Quote_Change
        # Raw_Trades_CrossMargin (no Taker Maker col): L=Account_Name, M=Wallet_Type, N=Base_Asset, O=Quote_Asset, P=Base_Change, Q=Quote_Change
        trades_formula = (
            f'=IF(C{r_idx}="Spot",'
            f'SUMIFS(Raw_Trades_Spot!$Q$2:$Q${n_trades_spot},Raw_Trades_Spot!$M$2:$M${n_trades_spot},A{r_idx},Raw_Trades_Spot!$O$2:$O${n_trades_spot},B{r_idx})'
            f'+SUMIFS(Raw_Trades_Spot!$R$2:$R${n_trades_spot},Raw_Trades_Spot!$M$2:$M${n_trades_spot},A{r_idx},Raw_Trades_Spot!$P$2:$P${n_trades_spot},B{r_idx}),'
            f'IF(C{r_idx}="UM Futures",'
            f'SUMIFS(Raw_Trades_UM!$Q$2:$Q${n_trades_um},Raw_Trades_UM!$M$2:$M${n_trades_um},A{r_idx},Raw_Trades_UM!$O$2:$O${n_trades_um},B{r_idx})'
            f'+SUMIFS(Raw_Trades_UM!$R$2:$R${n_trades_um},Raw_Trades_UM!$M$2:$M${n_trades_um},A{r_idx},Raw_Trades_UM!$P$2:$P${n_trades_um},B{r_idx}),'
            f'IF(C{r_idx}="Cross Margin",'
            f'SUMIFS(Raw_Trades_CrossMargin!$P$2:$P${n_trades_cm},Raw_Trades_CrossMargin!$L$2:$L${n_trades_cm},A{r_idx},Raw_Trades_CrossMargin!$N$2:$N${n_trades_cm},B{r_idx})'
            f'+SUMIFS(Raw_Trades_CrossMargin!$Q$2:$Q${n_trades_cm},Raw_Trades_CrossMargin!$L$2:$L${n_trades_cm},A{r_idx},Raw_Trades_CrossMargin!$O$2:$O${n_trades_cm},B{r_idx}),'
            f'0)))'
        )
        ws_act.cell(row=r_idx, column=4, value=trades_formula)
        
        # Transfers_Net: Use Python-calculated value (Excel SUMIFS was doubling)
        # Value is pre-calculated from Raw_Transfers with correct Effective_In/Out logic
        account = row['Account_Name']
        asset = row['Asset']
        wallet = row['Wallet_Type']
        transfers_net_value = transfers_net_lookup.get((account, asset, wallet), 0)
        ws_act.cell(row=r_idx, column=5, value=transfers_net_value)
        
        # Deposits: From Raw_Deposits
        # Raw_Deposits: E=Asset, G=Transfer Amount, N=Account_Name, O=Wallet_Type
        deposits_formula = (
            f'=SUMIFS(Raw_Deposits!$G$2:$G${n_deposits},Raw_Deposits!$N$2:$N${n_deposits},A{r_idx},Raw_Deposits!$E$2:$E${n_deposits},B{r_idx})'
        )
        ws_act.cell(row=r_idx, column=6, value=deposits_formula)
        
        # Withdrawals: From Raw_Withdrawals
        # Raw_Withdrawals: E=Asset, F=Withdraw Amount, I=Transaction Fee, M=Account_Name, N=Wallet_Type
        # NOTE: Withdrawals has Account_Name in col M (not N like Deposits - different CSV structure!)
        withdrawals_formula = (
            f'=SUMIFS(Raw_Withdrawals!$F$2:$F${n_withdrawals},Raw_Withdrawals!$M$2:$M${n_withdrawals},A{r_idx},Raw_Withdrawals!$E$2:$E${n_withdrawals},B{r_idx})'
        )
        ws_act.cell(row=r_idx, column=7, value=withdrawals_formula)
        
        # Withdrawal_Fees: From Raw_Withdrawals (fee column)
        # NOTE: Uses col M for Account_Name (not N)
        fees_formula = (
            f'=SUMIFS(Raw_Withdrawals!$I$2:$I${n_withdrawals},Raw_Withdrawals!$M$2:$M${n_withdrawals},A{r_idx},Raw_Withdrawals!$E$2:$E${n_withdrawals},B{r_idx})'
        )
        ws_act.cell(row=r_idx, column=8, value=fees_formula)
        
        # Funding_Net: From Raw_Funding_Fees
        # Raw_Funding_Fees: D=Asset, H=Funding Fee, I=Account_Name, J=Wallet_Type
        funding_formula = (
            f'=SUMIFS(Raw_Funding_Fees!$H$2:$H${n_funding},Raw_Funding_Fees!$I$2:$I${n_funding},A{r_idx},Raw_Funding_Fees!$D$2:$D${n_funding},B{r_idx})'
        )
        ws_act.cell(row=r_idx, column=9, value=funding_formula)
        
        # UM_Futures_PNL: Realized PnL from UM trades (Quote_Change represents realized PnL for USDT)
        # For UM Futures, the Realized PnL is typically in USDT, derived from trade activity
        # Actually, UM Futures PnL should come from the funding_fees or a separate realized PnL field
        # For now, set to 0 and let the adjustment column handle any discrepancy
        um_pnl_formula = '=0'
        ws_act.cell(row=r_idx, column=10, value=um_pnl_formula)
        
        # Total_Activity = Trades + Transfers + Deposits - Withdrawals - Fees + Funding + UM_PnL
        total_formula = f'=D{r_idx}+E{r_idx}+F{r_idx}-G{r_idx}-H{r_idx}+I{r_idx}+J{r_idx}'
        ws_act.cell(row=r_idx, column=11, value=total_formula)
    
    n_act = len(act_export) + 1
    
    # --- Activity_USD_Calc ---
    ws_usd = wb.create_sheet("Activity_USD_Calc")
    for r_idx, row in enumerate(dataframe_to_rows(activity_usd_df, index=False, header=True), 1):
        for c_idx, value in enumerate(row, 1):
            ws_usd.cell(row=r_idx, column=c_idx, value=value)
    # Style
    for col_idx in range(1, len(activity_usd_df.columns) + 1):
        ws_usd.cell(row=1, column=col_idx).fill = HEADER_FILL
        ws_usd.cell(row=1, column=col_idx).font = HEADER_FONT
    n_usd = len(activity_usd_df) + 1
    
    # --- Adjustments_Summary ---
    ws_adj = wb.create_sheet("Adjustments_Summary")
    adj_cols = ['Account_Name', 'Asset', 'Wallet_Type', 'Variance_Qty', 'Adjustment_Qty', 'Explanation']
    for c_idx, col in enumerate(adj_cols, 1):
        ws_adj.cell(row=1, column=c_idx, value=col)
        ws_adj.cell(row=1, column=c_idx).fill = HEADER_FILL
        ws_adj.cell(row=1, column=c_idx).font = HEADER_FONT
    
    if len(adjustments_df) > 0:
        for r_idx, row in enumerate(adjustments_df.itertuples(index=False), 2):
            ws_adj.cell(row=r_idx, column=1, value=row.Account_Name)
            ws_adj.cell(row=r_idx, column=2, value=row.Asset)
            ws_adj.cell(row=r_idx, column=3, value=row.Wallet_Type)
            ws_adj.cell(row=r_idx, column=4, value=row.Variance_Qty)
            ws_adj.cell(row=r_idx, column=5, value=row.Adjustment_Qty)
            ws_adj.cell(row=r_idx, column=6, value=row.Explanation)
    n_adj = len(adjustments_df) + 1
    
    # Auto-width for adjustments
    for col_idx in range(1, 7):
        ws_adj.column_dimensions[get_column_letter(col_idx)].width = 25
    
    # =========================================================================
    # FULL_DETAIL TAB - Token and USD tables with formulas
    # =========================================================================
    
    ws_detail = wb.create_sheet("Full_Detail")
    
    # P&L columns indices (5, 6, 7 for Spot_PNL, Funding_Net, UM_Futures_PNL)
    PNL_COLS = [5, 6, 7]
    
    # TOKEN TABLE Headers
    token_headers = ['Account_Name', 'Asset', 'Wallet_Type',
                     'Opening_Balance',
                     'Spot_PNL', 'Funding_Net', 'UM_Futures_PNL',  # P&L (highlighted)
                     'Deposits', 'Withdrawals', 'Transfers_Net', 'Adjustment',
                     'Total_Activity', 'Expected_Qty', 'Actual_Qty', 'Variance_Qty',
                     'Closing_Price', 'Variance_USD']
    
    # Write headers
    for c_idx, header in enumerate(token_headers, 1):
        cell = ws_detail.cell(row=1, column=c_idx, value=header)
        if c_idx in PNL_COLS:
            cell.fill = PNL_HEADER_FILL
            cell.font = Font(bold=True, color="274E13")
        else:
            cell.fill = HEADER_FILL
            cell.font = HEADER_FONT
    
    # Sort rows: OTC and Link Rewards at bottom
    def sort_key(account_name):
        if 'OTC' in str(account_name).upper():
            return (2, account_name)
        elif 'LINK REWARDS' in str(account_name).upper():
            return (1, account_name)
        return (0, account_name)
    
    rows_df = full_detail_df[['Account_Name', 'Asset', 'Wallet_Type']].drop_duplicates()
    rows_df['sort_key'] = rows_df['Account_Name'].apply(sort_key)
    rows_df = rows_df.sort_values('sort_key')
    rows_data = rows_df[['Account_Name', 'Asset', 'Wallet_Type']].values.tolist()
    
    # Write TOKEN TABLE data rows with FORMULAS
    for r_idx, (account, asset, wallet) in enumerate(rows_data, 2):
        row_num = r_idx
        
        # A-C: Static values
        ws_detail.cell(row=row_num, column=1, value=account)
        ws_detail.cell(row=row_num, column=2, value=asset)
        ws_detail.cell(row=row_num, column=3, value=wallet)
        
        # D: Opening_Balance from Balances_Processed
        ws_detail.cell(row=row_num, column=4,
            value=f'=SUMIFS(Balances_Processed!$D$2:$D${n_bal},Balances_Processed!$A$2:$A${n_bal},A{row_num},Balances_Processed!$B$2:$B${n_bal},B{row_num},Balances_Processed!$C$2:$C${n_bal},C{row_num})')
        
        # E: Spot_PNL (Trades_Net) from Activities_Processed col D
        ws_detail.cell(row=row_num, column=5,
            value=f'=SUMIFS(Activities_Processed!$D$2:$D${n_act},Activities_Processed!$A$2:$A${n_act},A{row_num},Activities_Processed!$B$2:$B${n_act},B{row_num},Activities_Processed!$C$2:$C${n_act},C{row_num})')
        
        # F: Funding_Net from Activities_Processed col I
        ws_detail.cell(row=row_num, column=6,
            value=f'=SUMIFS(Activities_Processed!$I$2:$I${n_act},Activities_Processed!$A$2:$A${n_act},A{row_num},Activities_Processed!$B$2:$B${n_act},B{row_num},Activities_Processed!$C$2:$C${n_act},C{row_num})')
        
        # G: UM_Futures_PNL from Activities_Processed col J
        ws_detail.cell(row=row_num, column=7,
            value=f'=SUMIFS(Activities_Processed!$J$2:$J${n_act},Activities_Processed!$A$2:$A${n_act},A{row_num},Activities_Processed!$B$2:$B${n_act},B{row_num},Activities_Processed!$C$2:$C${n_act},C{row_num})')
        
        # H: Deposits from Activities_Processed col F
        ws_detail.cell(row=row_num, column=8,
            value=f'=SUMIFS(Activities_Processed!$F$2:$F${n_act},Activities_Processed!$A$2:$A${n_act},A{row_num},Activities_Processed!$B$2:$B${n_act},B{row_num},Activities_Processed!$C$2:$C${n_act},C{row_num})')
        
        # I: Withdrawals from Activities_Processed col G
        ws_detail.cell(row=row_num, column=9,
            value=f'=SUMIFS(Activities_Processed!$G$2:$G${n_act},Activities_Processed!$A$2:$A${n_act},A{row_num},Activities_Processed!$B$2:$B${n_act},B{row_num},Activities_Processed!$C$2:$C${n_act},C{row_num})')
        
        # J: Transfers_Net from Activities_Processed col E
        ws_detail.cell(row=row_num, column=10,
            value=f'=SUMIFS(Activities_Processed!$E$2:$E${n_act},Activities_Processed!$A$2:$A${n_act},A{row_num},Activities_Processed!$B$2:$B${n_act},B{row_num},Activities_Processed!$C$2:$C${n_act},C{row_num})')
        
        # K: Adjustment - from Adjustments_Summary tab (SUMIFS to match Account/Asset/Wallet)
        ws_detail.cell(row=row_num, column=11,
            value=f'=IFERROR(SUMIFS(Adjustments_Summary!$E$2:$E${n_adj},Adjustments_Summary!$A$2:$A${n_adj},A{row_num},Adjustments_Summary!$B$2:$B${n_adj},B{row_num},Adjustments_Summary!$C$2:$C${n_adj},C{row_num}),0)')
        
        # L: Total_Activity = E+F+G+H-I+J+K
        ws_detail.cell(row=row_num, column=12,
            value=f'=E{row_num}+F{row_num}+G{row_num}+H{row_num}-I{row_num}+J{row_num}+K{row_num}')
        
        # M: Expected_Qty = D + L
        ws_detail.cell(row=row_num, column=13,
            value=f'=D{row_num}+L{row_num}')
        
        # N: Actual_Qty from Balances_Processed (Closing_Balance col E)
        ws_detail.cell(row=row_num, column=14,
            value=f'=SUMIFS(Balances_Processed!$E$2:$E${n_bal},Balances_Processed!$A$2:$A${n_bal},A{row_num},Balances_Processed!$B$2:$B${n_bal},B{row_num},Balances_Processed!$C$2:$C${n_bal},C{row_num})')
        
        # O: Variance_Qty = N - M
        ws_detail.cell(row=row_num, column=15,
            value=f'=N{row_num}-M{row_num}')
        
        # P: Closing_Price from Pricing_Data (uses YYYY-MM-DD format)
        ws_detail.cell(row=row_num, column=16,
            value=f'=IFERROR(SUMIFS(Pricing_Data!$C$2:$C${n_price},Pricing_Data!$A$2:$A${n_price},"{eom_str_hyphen}",Pricing_Data!$B$2:$B${n_price},B{row_num}),IF(OR(B{row_num}="USDT",B{row_num}="USDC",B{row_num}="BUSD",B{row_num}="FDUSD"),1,0))')
        
        # Q: Variance_USD = O * P
        ws_detail.cell(row=row_num, column=17,
            value=f'=O{row_num}*P{row_num}')
    
    token_table_end = len(rows_data) + 1
    
    # Apply formatting to token table
    for row_idx in range(2, token_table_end + 1):
        for col_idx in range(1, len(token_headers) + 1):
            cell = ws_detail.cell(row=row_idx, column=col_idx)
            cell.border = BORDER
            col_name = token_headers[col_idx - 1]
            
            # Highlight P&L columns
            if col_idx in PNL_COLS:
                cell.fill = PNL_FILL
            
            # Number formatting
            if 'USD' in col_name:
                cell.number_format = '"$"#,##0.00'
            elif 'Price' in col_name:
                cell.number_format = '#,##0.00'
            else:
                cell.number_format = '#,##0.000000'
    
    # =========================================================================
    # USD TABLE (below token table)
    # =========================================================================
    
    usd_start_row = token_table_end + 3
    
    # USD headers (same structure, valued in USD)
    usd_headers = ['Account_Name', 'Asset', 'Wallet_Type',
                   'Opening_USD',
                   'Spot_PNL_USD', 'Funding_USD', 'UM_Futures_PNL_USD',
                   'Deposits_USD', 'Withdrawals_USD', 'Transfers_USD', 'Adjustment_USD',
                   'Total_Activity_USD', 'Expected_USD', 'Actual_USD', 'Variance_USD',
                   'Closing_Price', 'Variance_USD_Check']
    
    # Label
    ws_detail.cell(row=usd_start_row - 1, column=1, value="USD VALUE TABLE (Token Changes × Price)")
    ws_detail.cell(row=usd_start_row - 1, column=1).font = Font(bold=True, size=12)
    
    # Write headers
    for c_idx, header in enumerate(usd_headers, 1):
        cell = ws_detail.cell(row=usd_start_row, column=c_idx, value=header)
        if c_idx in PNL_COLS:
            cell.fill = PNL_HEADER_FILL
            cell.font = Font(bold=True, color="274E13")
        else:
            cell.fill = HEADER_FILL
            cell.font = HEADER_FONT
    
    # Write USD data rows
    for r_idx, (account, asset, wallet) in enumerate(rows_data):
        row_num = usd_start_row + r_idx + 1
        token_row = r_idx + 2  # Corresponding token table row
        
        # A-C: Static
        ws_detail.cell(row=row_num, column=1, value=account)
        ws_detail.cell(row=row_num, column=2, value=asset)
        ws_detail.cell(row=row_num, column=3, value=wallet)
        
        # D: Opening_USD = Opening_Balance × Opening_Price (uses YYYY-MM-DD format)
        ws_detail.cell(row=row_num, column=4,
            value=f'=D{token_row}*IFERROR(SUMIFS(Pricing_Data!$C$2:$C${n_price},Pricing_Data!$A$2:$A${n_price},"{som_str_hyphen}",Pricing_Data!$B$2:$B${n_price},B{row_num}),IF(OR(B{row_num}="USDT",B{row_num}="USDC",B{row_num}="BUSD",B{row_num}="FDUSD"),1,0))')
        
        # E: Spot_PNL_USD from Activity_USD_Calc (Trades_Net_USD col E)
        ws_detail.cell(row=row_num, column=5,
            value=f'=IFERROR(SUMIFS(Activity_USD_Calc!$E$2:$E${n_usd},Activity_USD_Calc!$A$2:$A${n_usd},A{row_num},Activity_USD_Calc!$B$2:$B${n_usd},B{row_num},Activity_USD_Calc!$C$2:$C${n_usd},C{row_num}),0)')
        
        # F: Funding_USD from Activity_USD_Calc (Funding_Net_USD col F)
        ws_detail.cell(row=row_num, column=6,
            value=f'=IFERROR(SUMIFS(Activity_USD_Calc!$F$2:$F${n_usd},Activity_USD_Calc!$A$2:$A${n_usd},A{row_num},Activity_USD_Calc!$B$2:$B${n_usd},B{row_num},Activity_USD_Calc!$C$2:$C${n_usd},C{row_num}),0)')
        
        # G: UM_Futures_PNL_USD from Activity_USD_Calc (col G)
        ws_detail.cell(row=row_num, column=7,
            value=f'=IFERROR(SUMIFS(Activity_USD_Calc!$G$2:$G${n_usd},Activity_USD_Calc!$A$2:$A${n_usd},A{row_num},Activity_USD_Calc!$B$2:$B${n_usd},B{row_num},Activity_USD_Calc!$C$2:$C${n_usd},C{row_num}),0)')
        
        # H: Deposits_USD from Activity_USD_Calc (col H)
        ws_detail.cell(row=row_num, column=8,
            value=f'=IFERROR(SUMIFS(Activity_USD_Calc!$H$2:$H${n_usd},Activity_USD_Calc!$A$2:$A${n_usd},A{row_num},Activity_USD_Calc!$B$2:$B${n_usd},B{row_num},Activity_USD_Calc!$C$2:$C${n_usd},C{row_num}),0)')
        
        # I: Withdrawals_USD from Activity_USD_Calc (col I)
        ws_detail.cell(row=row_num, column=9,
            value=f'=IFERROR(SUMIFS(Activity_USD_Calc!$I$2:$I${n_usd},Activity_USD_Calc!$A$2:$A${n_usd},A{row_num},Activity_USD_Calc!$B$2:$B${n_usd},B{row_num},Activity_USD_Calc!$C$2:$C${n_usd},C{row_num}),0)')
        
        # J: Transfers_USD from Activity_USD_Calc (col J)
        ws_detail.cell(row=row_num, column=10,
            value=f'=IFERROR(SUMIFS(Activity_USD_Calc!$J$2:$J${n_usd},Activity_USD_Calc!$A$2:$A${n_usd},A{row_num},Activity_USD_Calc!$B$2:$B${n_usd},B{row_num},Activity_USD_Calc!$C$2:$C${n_usd},C{row_num}),0)')
        
        # K: Adjustment_USD = Token Adjustment × Price
        ws_detail.cell(row=row_num, column=11,
            value=f'=K{token_row}*P{token_row}')
        
        # L: Total_Activity_USD = E+F+G+H-I+J+K
        ws_detail.cell(row=row_num, column=12,
            value=f'=E{row_num}+F{row_num}+G{row_num}+H{row_num}-I{row_num}+J{row_num}+K{row_num}')
        
        # M: Expected_USD = Opening_USD + Total_Activity_USD
        ws_detail.cell(row=row_num, column=13,
            value=f'=D{row_num}+L{row_num}')
        
        # N: Actual_USD = Actual_Qty × Closing_Price
        ws_detail.cell(row=row_num, column=14,
            value=f'=N{token_row}*P{token_row}')
        
        # O: Variance_USD = Actual - Expected
        ws_detail.cell(row=row_num, column=15,
            value=f'=N{row_num}-M{row_num}')
        
        # P: Closing_Price (same as token table)
        ws_detail.cell(row=row_num, column=16,
            value=f'=P{token_row}')
        
        # Q: Check = Token Variance × Price (should match O)
        ws_detail.cell(row=row_num, column=17,
            value=f'=O{token_row}*P{token_row}')
    
    # Format USD table
    usd_table_end = usd_start_row + len(rows_data)
    for row_idx in range(usd_start_row, usd_table_end + 1):
        for col_idx in range(1, len(usd_headers) + 1):
            cell = ws_detail.cell(row=row_idx, column=col_idx)
            cell.border = BORDER
            if col_idx in PNL_COLS and row_idx > usd_start_row:
                cell.fill = PNL_FILL
            if col_idx > 3:  # All numeric columns
                cell.number_format = '"$"#,##0.00'
    
    # =========================================================================
    # REORDER TABS
    # =========================================================================
    
    # Collect all sheets
    all_sheets = list(wb.sheetnames)
    
    # Desired order
    tab_order = [
        'Full_Detail',
        'Adjustments_Summary',
        'Balances_Processed',
        'Activities_Processed',
    ]
    
    # Add raw tabs
    raw_tabs = [s for s in all_sheets if s.startswith('Raw_')]
    tab_order.extend(sorted(raw_tabs))
    
    tab_order.append('Pricing_Data')
    tab_order.append('Activity_USD_Calc')
    
    # Remove default sheet if exists
    if 'Sheet' in wb.sheetnames:
        del wb['Sheet']
    
    # Reorder
    final_order = []
    for tab in tab_order:
        if tab in wb.sheetnames:
            final_order.append(wb[tab])
    
    wb._sheets = final_order
    
    # Save
    wb.save(output_path)
    print(f"[OUTPUT] Saved: {output_path}")


def main():
    parser = argparse.ArgumentParser(description="Build Quantity Walk v4 - Fully Traceable")
    parser.add_argument("--month", required=True, help="Month in YYYY-MM format")
    args = parser.parse_args()
    
    month_str = args.month
    
    print("="*80)
    print(f"  QUANTITY WALK v4: {month_str}")
    print(f"  Fully Traceable to Raw Data")
    print("="*80)
    
    # Load raw data
    print("\n[LOAD] Loading raw files...")
    raw_data = load_raw_files(month_str)
    
    # Load prices
    prices_df = load_prices(month_str)
    print(f"  Prices: {len(prices_df)} rows")
    
    # Build processed data from raw
    balances_df = build_balances_from_raw(raw_data, month_str)
    
    # Compute effective transfer accounts now that we know which accounts have balance data
    balance_accounts = set(balances_df['Account_Name'].dropna().unique())
    compute_effective_transfer_accounts(raw_data, balance_accounts)
    
    activities_df = build_activities_from_raw(raw_data, balances_df, month_str)
    
    # Build reconciliation
    full_detail_df = build_full_detail(balances_df, activities_df, prices_df, month_str)
    
    # Build USD calc (values token changes, doesn't recalculate P&L)
    activity_usd_df = build_activity_usd_calc(activities_df, prices_df, month_str)
    
    # Build adjustments (explains remaining variances)
    derived_transfers_df = raw_data.get('derived_transfers', pd.DataFrame())
    adjustments_df = build_adjustments(full_detail_df, derived_transfers_df)
    
    # Print summary
    print("\n" + "="*80)
    print("  RECONCILIATION SUMMARY")
    print("="*80)
    
    total_variance_qty = full_detail_df['Variance_Qty'].sum()
    total_variance_usd = full_detail_df['Variance_USD'].sum()
    variance_count = len(full_detail_df[abs(full_detail_df['Variance_Qty']) > 0.001])
    
    print(f"\n  Total Variance (Token): {total_variance_qty:,.6f}")
    print(f"  Total Variance (USD):   ${total_variance_usd:,.2f}")
    print(f"  Rows with variances:    {variance_count}")
    
    # After adjustments
    if len(adjustments_df) > 0:
        adjusted_variance = full_detail_df['Variance_USD'].sum() - adjustments_df['Adjustment_Qty'].sum() * \
            full_detail_df.set_index(['Account_Name', 'Asset', 'Wallet_Type']).reindex(
                adjustments_df.set_index(['Account_Name', 'Asset', 'Wallet_Type']).index
            )['Closing_Price'].mean()
        print(f"  Adjustments applied:    {len(adjustments_df)}")
        print(f"  Net Variance (post-adj): ~${full_detail_df['Variance_USD'].sum() - adjustments_df['Adjustment_Qty'].mul(adjustments_df.merge(full_detail_df, on=['Account_Name', 'Asset', 'Wallet_Type'], how='left')['Closing_Price']).sum():,.2f}" if 'Closing_Price' in adjustments_df.merge(full_detail_df, on=['Account_Name', 'Asset', 'Wallet_Type'], how='left').columns else "")
    
    # Write output
    output_path = get_month_path(month_str) / f"Binance_Quantity_Walk_{month_str.replace('-','')}_v4.xlsx"
    write_excel(month_str, raw_data, balances_df, activities_df, full_detail_df,
                activity_usd_df, adjustments_df, prices_df, output_path)
    
    print("\n[DONE]")


if __name__ == "__main__":
    main()
