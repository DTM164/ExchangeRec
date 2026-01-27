"""
Quantity Walk v3 - Complete Reconciliation with Total Entitlement
==================================================================
Creates a comprehensive Excel workbook with:

TAB ORDER:
1. Full_Detail - Per-wallet reconciliation (FIRST TAB)
2. Total_Entitlement - Aggregated view (internal transfers cancel)
3. Variances - Rows with non-zero variances  
4. Internal_Transfers - Implied wallet movements
5. Raw_Balances - Source balance data
6. Raw_Activities - Source activity data
7. Pricing_Data - Daily prices (LAST TAB)

Format changes per user request:
- Full_Detail is FIRST tab (most important)
- Only Variance_USD column (removed other USD columns)
- Added Internal_Transfer column to explain cancelling variances
- Renamed "Raw_Prices" to "Pricing_Data" and moved to END

All numbers tie back to source data.
"""

# -------------------------------------------------------------------
# DEPRECATION NOTICE (2026-01-27)
#
# This script is legacy and is NOT the canonical “recreate any month” runner.
# Fresh chats should use:
#   FinOps P&L/Binance/modular/modules/run_quantity_walk_pipeline.py
#
# Guardrail: prevent accidental use unless explicitly overridden.
# -------------------------------------------------------------------
if __name__ == "__main__":
    import sys

    if "--i-know-what-im-doing" not in sys.argv:
        print(
            "\n[DEPRECATED] build_quantity_walk_v3.py is legacy.\n"
            "Use the canonical runner instead:\n"
            '  cd \"FinOps P&L/Binance/modular/modules\"\\n'
            "  python run_quantity_walk_pipeline.py --month 2025-06 --out-version 13 --force-tx-slice\n\n"
            "If you truly need v3 for historical comparison, re-run with:\n"
            "  --i-know-what-im-doing\n"
        )
        raise SystemExit(2)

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

# --- Configuration ---
CONFIG_PATH = Path(__file__).resolve().parents[1] / "config" / "config.json"
with open(CONFIG_PATH, 'r') as f:
    config = json.load(f)

GDRIVE_BASE = Path(config["paths"]["gdrive_base"])
STABLECOINS = set(config["stablecoins"])
ACCOUNT_MAPPING = config["account_mapping"]

# --- Styling ---
HEADER_FILL = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
HEADER_FONT = Font(bold=True, color="FFFFFF")
VARIANCE_FILL = PatternFill(start_color="FFE6E6", end_color="FFE6E6", fill_type="solid")
GOOD_FILL = PatternFill(start_color="E6FFE6", end_color="E6FFE6", fill_type="solid")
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


def load_prices(month_str):
    """Load prices.csv for the month."""
    path = get_month_path(month_str) / "prices.csv"
    if not path.exists():
        print(f"[WARN] Prices not found: {path}")
        return pd.DataFrame()
    
    df = pd.read_csv(path)
    df['Date'] = pd.to_datetime(df['Date'])
    return df


def load_balances(month_str):
    """Load balances.csv for the month."""
    path = get_month_path(month_str) / "balances.csv"
    if not path.exists():
        print(f"[WARN] Balances not found: {path}")
        return pd.DataFrame()
    
    return pd.read_csv(path)


def load_activities(month_str):
    """Load activities.csv for the month."""
    path = get_month_path(month_str) / "activities.csv"
    if not path.exists():
        print(f"[WARN] Activities not found: {path}")
        return pd.DataFrame()
    
    return pd.read_csv(path)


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


def build_activity_usd_calc(prices_df, month_str):
    """
    Build Activity_USD_Calc - calculates USD values for all activities using DAILY prices.
    
    For each transaction:
    1. Get the transaction date
    2. Look up the daily price for that asset on that date
    3. Calculate USD value = Amount × Daily Price
    4. Aggregate to Account/Asset/Wallet level
    
    Also extracts trading fees (commissions) as a separate column.
    """
    print("[BUILD] Activity USD Calc (daily-priced)...")
    
    # Get month path
    month_path = get_month_path(month_str)
    raw_folder = month_path / "Raw Files"
    
    from collections import defaultdict
    
    # Structure: {(Account_Name, Asset, Wallet_Type): {column: USD_value}}
    activity_usd = defaultdict(lambda: {
        'Spot_PNL_USD': 0.0,
        'Transfers_USD': 0.0,
        'Deposits_USD': 0.0,
        'Withdrawals_USD': 0.0,
        'Funding_USD': 0.0,
        'UM_Futures_PNL_USD': 0.0,
        'Fees_USD': 0.0,  # Trading commissions
    })
    
    # Helper to get daily price
    def get_daily_price(date_val, asset):
        if asset in STABLECOINS:
            return 1.0
        try:
            date_only = pd.to_datetime(date_val).normalize()
            return get_price(prices_df, date_only, asset)
        except:
            return 0.0
    
    # --- SPOT TRADES ---
    spot_path = raw_folder / "activity_trades_spot.csv"
    if spot_path.exists():
        df = pd.read_csv(spot_path)
        if len(df) > 0:
            for _, row in df.iterrows():
                user_id = str(row['User ID'])
                account_name = ACCOUNT_MAPPING.get(user_id, f"Unknown_{user_id}")
                
                # Parse symbol to get base/quote assets
                symbol = row['Symbol']
                # Common quote assets
                quote_assets = ['USDT', 'USDC', 'BUSD', 'BTC', 'ETH', 'BNB', 'FDUSD']
                base_asset = symbol
                quote_asset = 'USDT'
                for qa in quote_assets:
                    if symbol.endswith(qa):
                        base_asset = symbol[:-len(qa)]
                        quote_asset = qa
                        break
                
                date_val = row['Insert Time']
                side = row['Side']
                qty = float(row['Quantity'])
                price = float(row['Price'])
                fee = float(row.get('Fee', 0))
                fee_asset = row.get('Commission Asset', quote_asset)
                
                # Get daily price for base asset
                daily_price = get_daily_price(date_val, base_asset)
                
                # Calculate trade P&L in USD
                # BUY: +base_asset, SELL: -base_asset
                if side == 'BUY':
                    trade_usd = qty * daily_price
                else:
                    trade_usd = -qty * daily_price
                
                key = (account_name, base_asset, 'Spot')
                activity_usd[key]['Spot_PNL_USD'] += trade_usd
                
                # Fees (convert to USD if not already)
                fee_price = get_daily_price(date_val, fee_asset)
                fee_usd = fee * fee_price
                activity_usd[key]['Fees_USD'] += fee_usd
            
            print(f"  [OK] Spot trades: {len(df)} transactions processed")
    
    # --- UM FUTURES TRADES ---
    um_path = raw_folder / "activity_trades_um.csv"
    if um_path.exists():
        df = pd.read_csv(um_path)
        if len(df) > 0:
            for _, row in df.iterrows():
                user_id = str(row['User ID'])
                account_name = ACCOUNT_MAPPING.get(user_id, f"Unknown_{user_id}")
                
                # UM Futures - typically USDT-margined
                symbol = row['Symbol']
                # Remove USDT suffix for base asset
                base_asset = symbol.replace('USDT', '') if symbol.endswith('USDT') else symbol
                
                date_val = row['Insert Time']
                side = row['Side']
                qty = float(row['Quantity'])
                price = float(row['Price'])
                fee = float(row.get('Fee', 0))
                fee_asset = row.get('Commission Asset', 'USDT')
                
                # Get daily price for the contract
                daily_price = get_daily_price(date_val, base_asset)
                
                # For futures, realized PNL is calculated differently
                # Here we record the notional value
                if side == 'BUY':
                    trade_usd = qty * daily_price
                else:
                    trade_usd = -qty * daily_price
                
                key = (account_name, base_asset, 'UM Futures')
                activity_usd[key]['UM_Futures_PNL_USD'] += trade_usd
                
                # Fees
                fee_price = get_daily_price(date_val, fee_asset)
                fee_usd = fee * fee_price
                activity_usd[key]['Fees_USD'] += fee_usd
            
            print(f"  [OK] UM Futures trades: {len(df)} transactions processed")
    
    # --- TRANSFERS ---
    transfers_path = raw_folder / "activity_transfers.csv"
    if transfers_path.exists():
        df = pd.read_csv(transfers_path)
        if len(df) > 0:
            for _, row in df.iterrows():
                from_account = str(row['From'])
                to_account = str(row['To'])
                user_id = str(row['User ID'])
                asset = row['Coin']
                amount = float(row['Amount'])
                date_val = row['Tran Time']
                
                daily_price = get_daily_price(date_val, asset)
                usd_value = amount * daily_price
                
                # Transfer out from source
                from_name = ACCOUNT_MAPPING.get(from_account, f"Unknown_{from_account}")
                to_name = ACCOUNT_MAPPING.get(to_account, f"Unknown_{to_account}")
                
                # Determine wallet type based on tran type
                tran_type = row.get('Tran Type', 29)
                wallet = 'UM Futures' if tran_type == -60 else 'Spot'
                
                if from_account in ACCOUNT_MAPPING:
                    key = (from_name, asset, wallet)
                    activity_usd[key]['Transfers_USD'] -= usd_value
                
                if to_account in ACCOUNT_MAPPING:
                    key = (to_name, asset, wallet)
                    activity_usd[key]['Transfers_USD'] += usd_value
            
            print(f"  [OK] Transfers: {len(df)} transactions processed")
    
    # --- DEPOSITS ---
    deposits_path = raw_folder / "activity_deposits.csv"
    if deposits_path.exists():
        df = pd.read_csv(deposits_path)
        if len(df) > 0:
            date_col = [c for c in df.columns if 'time' in c.lower() or 'date' in c.lower()]
            date_col = date_col[0] if date_col else None
            
            for _, row in df.iterrows():
                user_id = str(row.get('User ID', row.get('User_ID', '')))
                account_name = ACCOUNT_MAPPING.get(user_id, f"Unknown_{user_id}")
                asset = row.get('Coin', row.get('Asset', ''))
                amount = float(row.get('Amount', row.get('Quantity', 0)))
                date_val = row[date_col] if date_col else month_str + '-15'
                
                daily_price = get_daily_price(date_val, asset)
                usd_value = amount * daily_price
                
                key = (account_name, asset, 'Spot')
                activity_usd[key]['Deposits_USD'] += usd_value
            
            print(f"  [OK] Deposits: {len(df)} transactions processed")
    
    # --- WITHDRAWALS ---
    withdrawals_path = raw_folder / "activity_withdrawals.csv"
    if withdrawals_path.exists():
        df = pd.read_csv(withdrawals_path)
        if len(df) > 0:
            date_col = [c for c in df.columns if 'time' in c.lower() or 'date' in c.lower()]
            date_col = date_col[0] if date_col else None
            
            for _, row in df.iterrows():
                user_id = str(row.get('User ID', row.get('User_ID', '')))
                account_name = ACCOUNT_MAPPING.get(user_id, f"Unknown_{user_id}")
                asset = row.get('Coin', row.get('Asset', ''))
                amount = float(row.get('Amount', row.get('Quantity', 0)))
                date_val = row[date_col] if date_col else month_str + '-15'
                
                daily_price = get_daily_price(date_val, asset)
                usd_value = amount * daily_price
                
                key = (account_name, asset, 'Spot')
                activity_usd[key]['Withdrawals_USD'] += usd_value
            
            print(f"  [OK] Withdrawals: {len(df)} transactions processed")
    
    # --- FUNDING FEES ---
    funding_path = raw_folder / "activity_funding_fee.csv"
    if funding_path.exists():
        df = pd.read_csv(funding_path)
        if len(df) > 0:
            date_col = [c for c in df.columns if 'time' in c.lower() or 'date' in c.lower()]
            date_col = date_col[0] if date_col else None
            
            for _, row in df.iterrows():
                user_id = str(row.get('User ID', row.get('User_ID', '')))
                account_name = ACCOUNT_MAPPING.get(user_id, f"Unknown_{user_id}")
                asset = row.get('Asset', row.get('Coin', 'USDT'))
                amount = float(row.get('Funding Fee', row.get('Amount', 0)))
                date_val = row[date_col] if date_col else month_str + '-15'
                
                daily_price = get_daily_price(date_val, asset)
                usd_value = amount * daily_price
                
                key = (account_name, asset, 'UM Futures')
                activity_usd[key]['Funding_USD'] += usd_value
            
            print(f"  [OK] Funding fees: {len(df)} transactions processed")
    
    # Convert to DataFrame
    rows = []
    for (account, asset, wallet), values in activity_usd.items():
        rows.append({
            'Account_Name': account,
            'Asset': asset,
            'Wallet_Type': wallet,
            **values
        })
    
    df = pd.DataFrame(rows) if rows else pd.DataFrame(columns=[
        'Account_Name', 'Asset', 'Wallet_Type',
        'Spot_PNL_USD', 'Transfers_USD', 'Deposits_USD', 'Withdrawals_USD',
        'Funding_USD', 'UM_Futures_PNL_USD', 'Fees_USD'
    ])
    
    print(f"  [OK] Activity USD Calc: {len(df)} rows")
    return df


def build_full_detail(balances_df, activities_df, prices_df, month_str):
    """
    Build per-wallet detail reconciliation.
    Shows Opening + Activity = Expected vs Actual = Variance for each wallet type.
    """
    print("[BUILD] Full Detail (per-wallet)...")
    
    # Get month dates
    year, month = map(int, month_str.split('-'))
    som_date = datetime(year, month, 1)
    eom_date = (som_date + timedelta(days=31)).replace(day=1) - timedelta(days=1)
    
    # Aggregate activities by Account, Asset, Wallet_Type
    activity_cols = ['Trades_Net', 'Transfers_Net', 'Deposits', 'Withdrawals', 'Funding_Net', 'UM_Futures_PNL']
    for col in activity_cols:
        if col not in activities_df.columns:
            activities_df[col] = 0.0
    
    # Use the pre-calculated Total_Activity from activities.csv 
    # (which correctly handles Withdrawals as negative)
    # Don't recalculate - the loader already computed this correctly
    if 'Total_Activity' not in activities_df.columns:
        # Fallback: Calculate if not present
        # Note: Withdrawals is stored as POSITIVE, so we SUBTRACT it
        activities_df['Total_Activity'] = (
            activities_df['Trades_Net'] +
            activities_df['Transfers_Net'] +
            activities_df['Deposits'] -
            activities_df['Withdrawals'] +  # SUBTRACT withdrawals!
            activities_df['Funding_Net'] +
            activities_df['UM_Futures_PNL']
        )
    
    act_agg = activities_df.groupby(['Account_Name', 'Asset', 'Wallet_Type']).agg({
        'Trades_Net': 'sum',
        'Transfers_Net': 'sum',
        'Deposits': 'sum',
        'Withdrawals': 'sum',
        'Funding_Net': 'sum',
        'UM_Futures_PNL': 'sum',
        'Total_Activity': 'sum'
    }).reset_index()
    
    # Merge with balances
    df = pd.merge(
        balances_df[['Account_Name', 'Asset', 'Wallet_Type', 'Opening_Balance', 'Closing_Balance']],
        act_agg,
        on=['Account_Name', 'Asset', 'Wallet_Type'],
        how='outer'
    ).fillna(0)
    
    # Calculate expected and variance (Token side)
    df['Expected_Qty'] = df['Opening_Balance'] + df['Total_Activity']
    df['Actual_Qty'] = df['Closing_Balance']
    df['Variance_Qty'] = df['Actual_Qty'] - df['Expected_Qty']
    
    # Add Closing Price and Variance_USD (only USD column needed per user request)
    df['Closing_Price'] = df['Asset'].apply(lambda a: get_price(prices_df, eom_date, a))
    df['Variance_USD'] = df['Variance_Qty'] * df['Closing_Price']
    
    return df


def build_total_entitlement(full_detail_df, prices_df, month_str, derived_transfers_df=None):
    """
    Build aggregated view where internal transfers cancel out.
    Sums across all wallet types for each Account + Asset.
    Uses derived_transfers_df (from raw_derived_internal_transfers.csv) to support adjustments.
    """
    print("[BUILD] Total Entitlement (aggregated)...")
    
    # Get month dates
    year, month = map(int, month_str.split('-'))
    som_date = datetime(year, month, 1)
    eom_date = (som_date + timedelta(days=31)).replace(day=1) - timedelta(days=1)
    
    # Aggregate across wallet types
    df = full_detail_df.groupby(['Account_Name', 'Asset']).agg({
        'Opening_Balance': 'sum',
        'Trades_Net': 'sum',
        'Transfers_Net': 'sum',
        'Deposits': 'sum',
        'Withdrawals': 'sum',
        'Funding_Net': 'sum',
        'UM_Futures_PNL': 'sum',
        'Total_Activity': 'sum',
        'Closing_Balance': 'sum',
        'Variance_Qty': 'sum',  # This should net to zero for internal transfers
    }).reset_index()
    
    df.rename(columns={
        'Opening_Balance': 'Opening_Qty',
        'Closing_Balance': 'Closing_Qty'
    }, inplace=True)
    
    # Recalculate expected and variance
    df['Expected_Qty'] = df['Opening_Qty'] + df['Total_Activity']
    df['Actual_Qty'] = df['Closing_Qty']
    df['Variance_Qty'] = df['Actual_Qty'] - df['Expected_Qty']
    
    # Add closing price and Variance_USD (only USD column needed)
    df['Closing_Price'] = df['Asset'].apply(lambda a: get_price(prices_df, eom_date, a))
    df['Variance_USD'] = df['Variance_Qty'] * df['Closing_Price']
    
    # Identify cancelling variances (Internal Transfers)
    # Look for pairs of accounts with equal and opposite variances for the same asset
    df['Internal_Transfer'] = ''
    
    for asset in df['Asset'].unique():
        asset_df = df[(df['Asset'] == asset) & (abs(df['Variance_Qty']) > 0.01)]
        
        if len(asset_df) < 2:
            continue
        
        # Look for pairs that cancel (within tolerance)
        positive = asset_df[asset_df['Variance_Qty'] > 0]
        negative = asset_df[asset_df['Variance_Qty'] < 0]
        
        matched_p = set()
        matched_n = set()
        for p_idx, p_row in positive.iterrows():
            for n_idx, n_row in negative.iterrows():
                if p_idx in matched_p or n_idx in matched_n:
                    continue
                # Check if these two rows cancel (within 1% tolerance or $1)
                diff = abs(p_row['Variance_Qty'] + n_row['Variance_Qty'])
                avg = (abs(p_row['Variance_Qty']) + abs(n_row['Variance_Qty'])) / 2
                
                if diff < 0.01 or (avg > 0 and diff / avg < 0.01):
                    # These cancel - mark as internal transfer
                    if df.loc[p_idx, 'Internal_Transfer'] == '':
                        df.loc[p_idx, 'Internal_Transfer'] = f"FROM {n_row['Account_Name']}"
                        matched_p.add(p_idx)
                    if df.loc[n_idx, 'Internal_Transfer'] == '':
                        df.loc[n_idx, 'Internal_Transfer'] = f"TO {p_row['Account_Name']}"
                        matched_n.add(n_idx)
    
    # Mark remaining unexplained variances using derived transfers file
    # These are supported by the raw_derived_internal_transfers.csv file
    if derived_transfers_df is not None and not derived_transfers_df.empty:
        # Build lookup from derived transfers
        derived_lookup = {}
        for _, dt_row in derived_transfers_df.iterrows():
            key = (dt_row['Account_Name'], dt_row['Asset'], dt_row['Wallet_Type'])
            derived_lookup[key] = dt_row['Derived_Internal_Transfer']
        
        for idx, row in df.iterrows():
            if abs(row['Variance_Qty']) > 0.001 and not row['Internal_Transfer']:
                # Check if we have derived data to support this variance
                # Try to match by account/asset (aggregated across wallets)
                account = row['Account_Name']
                asset = row['Asset']
                
                # Sum derived transfers for this account/asset across all wallet types
                total_derived = 0
                has_derived = False
                for key, val in derived_lookup.items():
                    if key[0] == account and key[1] == asset:
                        total_derived += val
                        has_derived = True
                
                if has_derived and abs(total_derived) > 0.001:
                    df.at[idx, 'Internal_Transfer'] = 'Derived from Balance (see Raw_Derived_Transfers)'
                else:
                    df.at[idx, 'Internal_Transfer'] = 'Wallet Movement (unmatched)'
    else:
        # No derived data - mark as unexplained
        for idx, row in df.iterrows():
            if abs(row['Variance_Qty']) > 0.001 and not row['Internal_Transfer']:
                df.at[idx, 'Internal_Transfer'] = 'Unexplained (run derive_internal_transfers.py)'
    
    return df


def build_implied_internal_transfers(full_detail_df):
    """
    Calculate implied internal transfers from per-wallet variances that net to zero.
    """
    print("[BUILD] Implied Internal Transfers...")
    
    # Find per-wallet variances
    variances = full_detail_df[abs(full_detail_df['Variance_Qty']) > 0.001].copy()
    
    if variances.empty:
        return pd.DataFrame(columns=['Account_Name', 'Asset', 'From_Wallet', 'To_Wallet', 'Amount', 'Note'])
    
    # Group by Account + Asset and check if variances net to zero
    grouped = variances.groupby(['Account_Name', 'Asset'])
    
    transfers = []
    
    for (account, asset), group in grouped:
        total_variance = group['Variance_Qty'].sum()
        
        if abs(total_variance) < 0.01:  # Variances net to approximately zero
            # This indicates internal transfers
            outflows = group[group['Variance_Qty'] < 0].copy()
            inflows = group[group['Variance_Qty'] > 0].copy()
            
            for _, out_row in outflows.iterrows():
                for _, in_row in inflows.iterrows():
                    # Match the smaller of the two
                    amount = min(abs(out_row['Variance_Qty']), in_row['Variance_Qty'])
                    if amount > 0.001:
                        transfers.append({
                            'Account_Name': account,
                            'Asset': asset,
                            'From_Wallet': out_row['Wallet_Type'],
                            'To_Wallet': in_row['Wallet_Type'],
                            'Amount': amount,
                            'Amount_USD': amount * out_row['Closing_Price'],
                            'Note': 'Implied from offsetting balance changes'
                        })
        else:
            # Non-netting variance - real discrepancy
            for _, row in group.iterrows():
                transfers.append({
                    'Account_Name': account,
                    'Asset': asset,
                    'From_Wallet': row['Wallet_Type'] if row['Variance_Qty'] < 0 else 'UNKNOWN',
                    'To_Wallet': row['Wallet_Type'] if row['Variance_Qty'] > 0 else 'UNKNOWN',
                    'Amount': abs(row['Variance_Qty']),
                    'Amount_USD': abs(row['Variance_Qty']) * row['Closing_Price'],
                    'Note': 'UNRESOLVED - Does not net to zero'
                })
    
    return pd.DataFrame(transfers)


def style_worksheet(ws, df, header_row=1, usd_as_currency=False):
    """Apply consistent styling to worksheet."""
    # Style headers
    for col_idx, col in enumerate(df.columns, 1):
        cell = ws.cell(row=header_row, column=col_idx)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(horizontal='center')
        cell.border = BORDER
    
    # Auto-width columns
    for col_idx, col in enumerate(df.columns, 1):
        max_length = max(
            len(str(col)),
            df[col].astype(str).str.len().max() if len(df) > 0 else 0
        )
        ws.column_dimensions[get_column_letter(col_idx)].width = min(max_length + 2, 30)
    
    # Format numbers
    for row_idx in range(2, len(df) + 2):
        for col_idx, col in enumerate(df.columns, 1):
            cell = ws.cell(row=row_idx, column=col_idx)
            cell.border = BORDER
            
            # Number formatting
            if 'USD' in col:
                if usd_as_currency:
                    cell.number_format = '"$"#,##0.00'  # Dollar sign
                else:
                    cell.number_format = '#,##0.00'
            elif 'Price' in col:
                cell.number_format = '#,##0.00'
            elif 'Qty' in col or 'Balance' in col or 'Activity' in col or 'Amount' in col or 'Movement' in col:
                cell.number_format = '#,##0.000000'
            
            # Highlight variances
            if 'Variance' in col or 'Adjusted' in col:
                try:
                    val = float(cell.value) if cell.value else 0
                    if abs(val) > 0.01:
                        cell.fill = VARIANCE_FILL
                    else:
                        cell.fill = GOOD_FILL
                except:
                    pass


def write_excel(month_str, balances_df, activities_df, prices_df, 
                full_detail_df, total_entitlement_df, transfers_df, derived_transfers_df,
                activity_usd_df, output_path):
    """
    Write comprehensive Excel workbook - FULLY FORMULAIC VERSION
    
    STRUCTURE (per user request 2025-01-23):
    - Full_Detail tab has TWO tables:
      1. TOKEN TABLE (rows 1-N): Quantities with P&L columns grouped together
      2. USD TABLE (rows N+3 onwards): Dollar values using daily-priced activities
    
    All numbers reference raw data tabs via Excel formulas.
    P&L columns (Spot_PNL, Funding_Net, Fees, UM_Futures_PNL) are grouped and highlighted.
    
    Tab Order:
    1. Full_Detail - Token table + USD table (FIRST TAB)
    2. Activity_USD_Calc - Daily-priced USD values for activities
    3. Adjustments_Summary - explanations for each adjustment
    4. Total_Entitlement - aggregated view
    5. Variances - unexplained variances
    6. Internal_Transfers - implied wallet movements
    7. Balances_Processed - source data
    8. Activities_Processed - source data
    9. Pricing_Data - source data (LAST TAB)
    """
    print(f"[WRITE] Creating Excel workbook...")
    
    # Get month end date for price lookup
    year, month = map(int, month_str.split('-'))
    eom_date = (datetime(year, month, 1) + timedelta(days=31)).replace(day=1) - timedelta(days=1)
    eom_str = eom_date.strftime('%Y-%m-%d')
    
    wb = Workbook()
    
    # =========================================================================
    # STEP 1: Write RAW DATA TABS FIRST (so formulas can reference them)
    # =========================================================================
    
    # --- Raw_Balances ---
    ws_bal = wb.create_sheet("Balances_Processed")
    bal_cols = ['Account_ID', 'Account_Name', 'Asset', 'Wallet_Type', 
                'Opening_Balance', 'Closing_Balance']
    bal_export = balances_df[[c for c in bal_cols if c in balances_df.columns]].copy()
    for r_idx, row in enumerate(dataframe_to_rows(bal_export, index=False, header=True), 1):
        for c_idx, value in enumerate(row, 1):
            ws_bal.cell(row=r_idx, column=c_idx, value=value)
    style_worksheet(ws_bal, bal_export)
    n_bal = len(bal_export) + 1  # Last row number
    
    # --- Raw_Activities ---
    ws_act = wb.create_sheet("Activities_Processed")
    act_cols = ['Account_ID', 'Account_Name', 'Asset', 'Wallet_Type',
                'Trades_Net', 'Transfers_Net', 'Deposits', 'Withdrawals', 'Withdrawal_Fees',
                'Funding_Net', 'UM_Futures_PNL', 'Total_Activity']
    act_export = activities_df[[c for c in act_cols if c in activities_df.columns]].copy()
    for c in act_cols:
        if c not in act_export.columns:
            act_export[c] = 0
    for r_idx, row in enumerate(dataframe_to_rows(act_export, index=False, header=True), 1):
        for c_idx, value in enumerate(row, 1):
            ws_act.cell(row=r_idx, column=c_idx, value=value)
    style_worksheet(ws_act, act_export)
    n_act = len(act_export) + 1
    
    # --- Pricing_Data ---
    ws_price = wb.create_sheet("Pricing_Data")
    prices_export = prices_df.copy()
    prices_export['Date'] = prices_export['Date'].dt.strftime('%Y-%m-%d')
    for r_idx, row in enumerate(dataframe_to_rows(prices_export, index=False, header=True), 1):
        for c_idx, value in enumerate(row, 1):
            ws_price.cell(row=r_idx, column=c_idx, value=value)
    style_worksheet(ws_price, prices_export)
    n_price = len(prices_export) + 1
    
    # --- Activity_USD_Calc (NEW) - Daily-priced USD values ---
    ws_act_usd = wb.create_sheet("Activity_USD_Calc")
    act_usd_cols = ['Account_Name', 'Asset', 'Wallet_Type',
                    'Spot_PNL_USD', 'Transfers_USD', 'Deposits_USD', 'Withdrawals_USD',
                    'Funding_USD', 'UM_Futures_PNL_USD', 'Fees_USD']
    act_usd_export = activity_usd_df[[c for c in act_usd_cols if c in activity_usd_df.columns]].copy()
    for c in act_usd_cols:
        if c not in act_usd_export.columns:
            act_usd_export[c] = 0
    for r_idx, row in enumerate(dataframe_to_rows(act_usd_export, index=False, header=True), 1):
        for c_idx, value in enumerate(row, 1):
            ws_act_usd.cell(row=r_idx, column=c_idx, value=value)
    style_worksheet(ws_act_usd, act_usd_export, usd_as_currency=True)
    n_act_usd = len(act_usd_export) + 1
    
    # =========================================================================
    # STEP 2: Adjustments_Summary - Source of truth for adjustment explanations
    # NOW BUILT PER-WALLET (from full_detail_df) so SUMIFS can match on Wallet_Type
    # =========================================================================
    ws_adj = wb.create_sheet("Adjustments_Summary")
    
    # Build adjustment explanations lookup from aggregated data (for explanations only)
    explanation_lookup = {}
    for _, row in total_entitlement_df.iterrows():
        key = (row['Account_Name'], row['Asset'])
        internal_xfer = str(row.get('Internal_Transfer', ''))
        if 'FROM' in internal_xfer or 'TO' in internal_xfer:
            explanation_lookup[key] = f"Account-to-Account Transfer: {internal_xfer}"
        elif 'Derived' in internal_xfer:
            explanation_lookup[key] = "Internal Wallet Movement"
        else:
            # Check derived transfers
            if derived_transfers_df is not None and not derived_transfers_df.empty:
                match = derived_transfers_df[
                    (derived_transfers_df['Account_Name'] == row['Account_Name']) & 
                    (derived_transfers_df['Asset'] == row['Asset'])
                ]
                if not match.empty:
                    derived_note = match.iloc[0]['Note'] if 'Note' in match.columns else "Derived from balance"
                    explanation_lookup[key] = f"Internal Wallet Movement: {derived_note}"
    
    # Build adjustments data from full_detail_df (PER-WALLET level)
    # Each wallet row gets its own adjustment equal to its variance
    adj_data = []
    for _, row in full_detail_df.iterrows():
        if abs(row['Variance_Qty']) > 0.001:
            key = (row['Account_Name'], row['Asset'])
            
            # Get explanation from aggregated lookup
            explanation = explanation_lookup.get(key, "Unexplained - needs investigation")
            
            # IMPORTANT: Adjustment = +Variance_Qty
            # When added to Total_Activity: new Expected = Opening + Activity + Adjustment
            # New Variance = Actual - new Expected = old Variance - Adjustment = 0
            adj_value = row['Variance_Qty']
            
            # Only adjust if we have an explanation (otherwise it's truly unexplained)
            if "Unexplained" in explanation:
                adj_value = 0
            
            adj_data.append({
                'Account_Name': row['Account_Name'],
                'Asset': row['Asset'],
                'Wallet_Type': row['Wallet_Type'],  # NOW INCLUDES WALLET_TYPE
                'Variance_Qty': row['Variance_Qty'],
                'Adjustment_Qty': adj_value,
                'Explanation': explanation
            })
    
    adj_df = pd.DataFrame(adj_data) if adj_data else pd.DataFrame(
        columns=['Account_Name', 'Asset', 'Wallet_Type', 'Variance_Qty', 'Adjustment_Qty', 'Explanation'])
    
    # Write Adjustments_Summary (NOW WITH WALLET_TYPE)
    adj_headers = ['Account_Name', 'Asset', 'Wallet_Type', 'Variance_Qty', 'Adjustment_Qty', 'Explanation']
    for c_idx, header in enumerate(adj_headers, 1):
        ws_adj.cell(row=1, column=c_idx, value=header)
        ws_adj.cell(row=1, column=c_idx).fill = HEADER_FILL
        ws_adj.cell(row=1, column=c_idx).font = HEADER_FONT
    
    for r_idx, row in enumerate(adj_df.itertuples(), 2):
        ws_adj.cell(row=r_idx, column=1, value=row.Account_Name)
        ws_adj.cell(row=r_idx, column=2, value=row.Asset)
        ws_adj.cell(row=r_idx, column=3, value=row.Wallet_Type)
        ws_adj.cell(row=r_idx, column=4, value=row.Variance_Qty)
        ws_adj.cell(row=r_idx, column=5, value=row.Adjustment_Qty)
        ws_adj.cell(row=r_idx, column=6, value=row.Explanation)
    
    style_worksheet(ws_adj, adj_df)
    n_adj = len(adj_df) + 1
    
    # Build a lookup for adjustments (now per-wallet)
    adjustment_lookup = {}
    for _, row in adj_df.iterrows():
        key = (row['Account_Name'], row['Asset'], row['Wallet_Type'])
        adjustment_lookup[key] = row['Adjustment_Qty']
    
    # =========================================================================
    # STEP 3: Full_Detail - FORMULAIC (references data tabs)
    # =========================================================================
    ws_detail = wb.active
    ws_detail.title = "Full_Detail"
    
    # Get month dates for price lookups
    year, month_num = map(int, month_str.split('-'))
    som_date = datetime(year, month_num, 1)
    som_str = som_date.strftime('%Y-%m-%d')
    
    # ==========================================================================
    # TOKEN TABLE (Rows 1 to N) - P&L columns grouped together and highlighted
    # Column order: Identity | Opening | P&L (highlighted) | Movements | Totals
    # ==========================================================================
    
    # P&L FILL for highlighting (LIGHT GREEN per user request)
    from openpyxl.styles import PatternFill
    PNL_FILL = PatternFill(start_color="D9EAD3", end_color="D9EAD3", fill_type="solid")  # Light green
    PNL_HEADER_FILL = PatternFill(start_color="B6D7A8", end_color="B6D7A8", fill_type="solid")  # Darker green header
    
    # TOKEN TABLE Headers - NEW ORDER per user request:
    # Opening_Balance, Spot_PNL, Funding_Net, UM_Futures_PNL, Deposits, Withdrawals, Transfers_Net, Adjustment, 
    # Total_Activity, Expected_Qty, Actual_Qty, Variance_Qty, Closing_Price, Variance_USD
    # Activities_Processed columns: E=Trades_Net, F=Transfers_Net, G=Deposits, H=Withdrawals, 
    #                               I=Withdrawal_Fees, J=Funding_Net, K=UM_Futures_PNL
    token_headers = ['Account_Name', 'Asset', 'Wallet_Type', 
                     'Opening_Balance',                                    # D - Opening
                     'Spot_PNL', 'Funding_Net', 'UM_Futures_PNL',          # E-G - P&L (HIGHLIGHTED)
                     'Deposits', 'Withdrawals', 'Transfers_Net', 'Adjustment',  # H-K - Movements
                     'Total_Activity', 'Expected_Qty', 'Actual_Qty', 'Variance_Qty',  # L-O - Totals
                     'Closing_Price', 'Variance_USD']                      # P-Q - USD
    
    # P&L columns are now E, F, G (columns 5, 6, 7)
    PNL_COLS = [5, 6, 7]
    
    # Write TOKEN TABLE headers
    for c_idx, header in enumerate(token_headers, 1):
        cell = ws_detail.cell(row=1, column=c_idx, value=header)
        if c_idx in PNL_COLS:
            cell.fill = PNL_HEADER_FILL
            cell.font = Font(bold=True, color="274E13")  # Dark green text
        else:
            cell.fill = HEADER_FILL
            cell.font = HEADER_FONT
    
    # Build unique rows from full_detail_df - SORT to put OTC/Link Rewards at bottom
    rows_df = full_detail_df[['Account_Name', 'Asset', 'Wallet_Type']].drop_duplicates()
    
    # Sort: OTC MARKETS and Link Rewards at bottom (passthrough accounts)
    def sort_key(account_name):
        if 'OTC' in str(account_name).upper():
            return (2, account_name)  # OTC at bottom
        elif 'LINK REWARDS' in str(account_name).upper():
            return (1, account_name)  # Link Rewards second to bottom
        else:
            return (0, account_name)  # Others at top
    
    rows_df['sort_key'] = rows_df['Account_Name'].apply(sort_key)
    rows_df = rows_df.sort_values('sort_key')
    rows_data = rows_df[['Account_Name', 'Asset', 'Wallet_Type']].values.tolist()
    
    # Write TOKEN TABLE data rows with FORMULAS
    # NEW COLUMN ORDER: Opening | P&L | Movements | Totals
    for r_idx, (account, asset, wallet) in enumerate(rows_data, 2):
        row_num = r_idx
        
        # A: Account_Name (static)
        ws_detail.cell(row=row_num, column=1, value=account)
        
        # B: Asset (static)
        ws_detail.cell(row=row_num, column=2, value=asset)
        
        # C: Wallet_Type (static)
        ws_detail.cell(row=row_num, column=3, value=wallet)
        
        # D: Opening_Balance = SUMIFS from Balances_Processed (column E)
        ws_detail.cell(row=row_num, column=4, 
            value=f'=SUMIFS(Balances_Processed!$E$2:$E${n_bal},Balances_Processed!$B$2:$B${n_bal},A{row_num},Balances_Processed!$C$2:$C${n_bal},B{row_num},Balances_Processed!$D$2:$D${n_bal},C{row_num})')
        
        # --- P&L (HIGHLIGHTED - columns E, F, G) ---
        # E: Spot_PNL = Activities_Processed column E (Trades_Net)
        ws_detail.cell(row=row_num, column=5,
            value=f'=SUMIFS(Activities_Processed!$E$2:$E${n_act},Activities_Processed!$B$2:$B${n_act},A{row_num},Activities_Processed!$C$2:$C${n_act},B{row_num},Activities_Processed!$D$2:$D${n_act},C{row_num})')
        
        # F: Funding_Net = Activities_Processed column J
        ws_detail.cell(row=row_num, column=6,
            value=f'=SUMIFS(Activities_Processed!$J$2:$J${n_act},Activities_Processed!$B$2:$B${n_act},A{row_num},Activities_Processed!$C$2:$C${n_act},B{row_num},Activities_Processed!$D$2:$D${n_act},C{row_num})')
        
        # G: UM_Futures_PNL = Activities_Processed column K
        ws_detail.cell(row=row_num, column=7,
            value=f'=SUMIFS(Activities_Processed!$K$2:$K${n_act},Activities_Processed!$B$2:$B${n_act},A{row_num},Activities_Processed!$C$2:$C${n_act},B{row_num},Activities_Processed!$D$2:$D${n_act},C{row_num})')
        
        # --- MOVEMENTS (columns H, I, J, K) ---
        # H: Deposits = Activities_Processed column G
        ws_detail.cell(row=row_num, column=8,
            value=f'=SUMIFS(Activities_Processed!$G$2:$G${n_act},Activities_Processed!$B$2:$B${n_act},A{row_num},Activities_Processed!$C$2:$C${n_act},B{row_num},Activities_Processed!$D$2:$D${n_act},C{row_num})')
        
        # I: Withdrawals = Activities_Processed column H
        ws_detail.cell(row=row_num, column=9,
            value=f'=SUMIFS(Activities_Processed!$H$2:$H${n_act},Activities_Processed!$B$2:$B${n_act},A{row_num},Activities_Processed!$C$2:$C${n_act},B{row_num},Activities_Processed!$D$2:$D${n_act},C{row_num})')
        
        # J: Transfers_Net = Activities_Processed column F
        ws_detail.cell(row=row_num, column=10,
            value=f'=SUMIFS(Activities_Processed!$F$2:$F${n_act},Activities_Processed!$B$2:$B${n_act},A{row_num},Activities_Processed!$C$2:$C${n_act},B{row_num},Activities_Processed!$D$2:$D${n_act},C{row_num})')
        
        # K: Adjustment = Adjustments_Summary column E
        ws_detail.cell(row=row_num, column=11,
            value=f'=IFERROR(SUMIFS(Adjustments_Summary!$E$2:$E${n_adj},Adjustments_Summary!$A$2:$A${n_adj},A{row_num},Adjustments_Summary!$B$2:$B${n_adj},B{row_num},Adjustments_Summary!$C$2:$C${n_adj},C{row_num}),0)')
        
        # --- TOTALS (columns L, M, N, O) ---
        # L: Total_Activity = Spot_PNL + Funding + UM_PNL + Deposits - Withdrawals + Transfers + Adjustment
        ws_detail.cell(row=row_num, column=12,
            value=f'=E{row_num}+F{row_num}+G{row_num}+H{row_num}-I{row_num}+J{row_num}+K{row_num}')
        
        # M: Expected_Qty = Opening + Total_Activity
        ws_detail.cell(row=row_num, column=13,
            value=f'=D{row_num}+L{row_num}')
        
        # N: Actual_Qty = Balances_Processed column F (Closing_Balance)
        ws_detail.cell(row=row_num, column=14,
            value=f'=SUMIFS(Balances_Processed!$F$2:$F${n_bal},Balances_Processed!$B$2:$B${n_bal},A{row_num},Balances_Processed!$C$2:$C${n_bal},B{row_num},Balances_Processed!$D$2:$D${n_bal},C{row_num})')
        
        # O: Variance_Qty = Actual - Expected
        ws_detail.cell(row=row_num, column=15,
            value=f'=N{row_num}-M{row_num}')
        
        # P: Closing_Price = Pricing_Data (month-end)
        ws_detail.cell(row=row_num, column=16,
            value=f'=IFERROR(SUMIFS(Pricing_Data!$C$2:$C${n_price},Pricing_Data!$A$2:$A${n_price},"{eom_str}",Pricing_Data!$B$2:$B${n_price},B{row_num}),IF(OR(B{row_num}="USDT",B{row_num}="USDC",B{row_num}="BUSD",B{row_num}="FDUSD"),1,0))')
        
        # Q: Variance_USD = Variance_Qty * Closing_Price
        ws_detail.cell(row=row_num, column=17,
            value=f'=O{row_num}*P{row_num}')
    
    # Calculate token table end row
    token_table_end = len(rows_data) + 1
    
    # Apply TOKEN TABLE formatting
    for col_idx, col in enumerate(token_headers, 1):
        ws_detail.column_dimensions[get_column_letter(col_idx)].width = 16
    
    for row_idx in range(2, token_table_end + 1):
        for col_idx in range(1, len(token_headers) + 1):
            cell = ws_detail.cell(row=row_idx, column=col_idx)
            cell.border = BORDER
            col_name = token_headers[col_idx - 1]
            
            # HIGHLIGHT P&L COLUMNS (5=Spot_PNL, 6=Funding_Net, 7=UM_Futures_PNL)
            if col_idx in PNL_COLS:  # [5, 6, 7]
                cell.fill = PNL_FILL
            
            # Number formatting
            if 'USD' in col_name:
                cell.number_format = '"$"#,##0.00'
            elif 'Price' in col_name:
                cell.number_format = '#,##0.00'
            elif col_name in ['Opening_Balance', 'Deposits', 'Withdrawals', 'Transfers_Net', 'Adjustment',
                              'Spot_PNL', 'Funding_Net', 'UM_Futures_PNL', 'Total_Activity', 
                              'Expected_Qty', 'Actual_Qty', 'Variance_Qty']:
                cell.number_format = '#,##0.000000'
    
    # ==========================================================================
    # USD TABLE (Below TOKEN TABLE) - Same structure, USD values
    # Uses Opening Price for opening, Closing Price for closing, Daily prices for activities
    # ==========================================================================
    
    usd_start_row = token_table_end + 3  # Leave 2 blank rows
    
    # USD TABLE Headers (same structure as token table - P&L columns grouped)
    usd_headers = ['Account_Name', 'Asset', 'Wallet_Type',
                   'Opening_USD',
                   'Spot_PNL_USD', 'Funding_USD', 'UM_Futures_PNL_USD',         # P&L (columns E, F, G)
                   'Deposits_USD', 'Withdrawals_USD', 'Transfers_USD', 'Adjustment_USD',  # Movements (H, I, J, K)
                   'Total_Activity_USD', 'Expected_USD', 'Actual_USD', 'Variance_USD',    # Totals (L, M, N, O)
                   'Closing_Price', 'Variance_USD_Check']                                  # USD (P, Q)
    
    # Write USD TABLE section label
    label_cell = ws_detail.cell(row=usd_start_row - 1, column=1, value="USD VALUE TABLE (Daily-Priced Activities)")
    label_cell.font = Font(bold=True, size=12)
    
    # Write USD TABLE headers - P&L columns are 5, 6, 7 (same as token table)
    for c_idx, header in enumerate(usd_headers, 1):
        cell = ws_detail.cell(row=usd_start_row, column=c_idx, value=header)
        if c_idx in PNL_COLS:  # [5, 6, 7] - P&L columns
            cell.fill = PNL_HEADER_FILL
            cell.font = Font(bold=True, color="274E13")  # Dark green text
        else:
            cell.fill = HEADER_FILL
            cell.font = HEADER_FONT
    
    # Write USD TABLE data rows with FORMULAS
    # NEW COLUMN ORDER: Opening | P&L | Movements | Totals (matches token table)
    for r_idx, (account, asset, wallet) in enumerate(rows_data):
        row_num = usd_start_row + r_idx + 1
        token_row = r_idx + 2  # Corresponding row in token table
        
        # A: Account_Name (static)
        ws_detail.cell(row=row_num, column=1, value=account)
        
        # B: Asset (static)
        ws_detail.cell(row=row_num, column=2, value=asset)
        
        # C: Wallet_Type (static)
        ws_detail.cell(row=row_num, column=3, value=wallet)
        
        # D: Opening_USD = Opening_Balance × Opening_Price
        # Opening_Price from Pricing_Data for first day of month
        ws_detail.cell(row=row_num, column=4,
            value=f'=D{token_row}*IFERROR(SUMIFS(Pricing_Data!$C$2:$C${n_price},Pricing_Data!$A$2:$A${n_price},"{som_str}",Pricing_Data!$B$2:$B${n_price},B{row_num}),IF(OR(B{row_num}="USDT",B{row_num}="USDC",B{row_num}="BUSD",B{row_num}="FDUSD"),1,0))')
        
        # --- P&L (HIGHLIGHTED - columns E, F, G) ---
        # Activity_USD_Calc columns: A=Account, B=Asset, C=Wallet, D=Spot_PNL_USD, E=Transfers_USD, 
        #                            F=Deposits_USD, G=Withdrawals_USD, H=Funding_USD, I=UM_Futures_PNL_USD, J=Fees_USD
        
        # E: Spot_PNL_USD = Activity_USD_Calc column D
        ws_detail.cell(row=row_num, column=5,
            value=f'=IFERROR(SUMIFS(Activity_USD_Calc!$D$2:$D${n_act_usd},Activity_USD_Calc!$A$2:$A${n_act_usd},A{row_num},Activity_USD_Calc!$B$2:$B${n_act_usd},B{row_num},Activity_USD_Calc!$C$2:$C${n_act_usd},C{row_num}),0)')
        
        # F: Funding_USD = Activity_USD_Calc column H
        ws_detail.cell(row=row_num, column=6,
            value=f'=IFERROR(SUMIFS(Activity_USD_Calc!$H$2:$H${n_act_usd},Activity_USD_Calc!$A$2:$A${n_act_usd},A{row_num},Activity_USD_Calc!$B$2:$B${n_act_usd},B{row_num},Activity_USD_Calc!$C$2:$C${n_act_usd},C{row_num}),0)')
        
        # G: UM_Futures_PNL_USD = Activity_USD_Calc column I
        ws_detail.cell(row=row_num, column=7,
            value=f'=IFERROR(SUMIFS(Activity_USD_Calc!$I$2:$I${n_act_usd},Activity_USD_Calc!$A$2:$A${n_act_usd},A{row_num},Activity_USD_Calc!$B$2:$B${n_act_usd},B{row_num},Activity_USD_Calc!$C$2:$C${n_act_usd},C{row_num}),0)')
        
        # --- MOVEMENTS (columns H, I, J, K) ---
        # H: Deposits_USD = Activity_USD_Calc column F
        ws_detail.cell(row=row_num, column=8,
            value=f'=IFERROR(SUMIFS(Activity_USD_Calc!$F$2:$F${n_act_usd},Activity_USD_Calc!$A$2:$A${n_act_usd},A{row_num},Activity_USD_Calc!$B$2:$B${n_act_usd},B{row_num},Activity_USD_Calc!$C$2:$C${n_act_usd},C{row_num}),0)')
        
        # I: Withdrawals_USD = Activity_USD_Calc column G
        ws_detail.cell(row=row_num, column=9,
            value=f'=IFERROR(SUMIFS(Activity_USD_Calc!$G$2:$G${n_act_usd},Activity_USD_Calc!$A$2:$A${n_act_usd},A{row_num},Activity_USD_Calc!$B$2:$B${n_act_usd},B{row_num},Activity_USD_Calc!$C$2:$C${n_act_usd},C{row_num}),0)')
        
        # J: Transfers_USD = Activity_USD_Calc column E
        ws_detail.cell(row=row_num, column=10,
            value=f'=IFERROR(SUMIFS(Activity_USD_Calc!$E$2:$E${n_act_usd},Activity_USD_Calc!$A$2:$A${n_act_usd},A{row_num},Activity_USD_Calc!$B$2:$B${n_act_usd},B{row_num},Activity_USD_Calc!$C$2:$C${n_act_usd},C{row_num}),0)')
        
        # K: Adjustment_USD = Token Adjustment (column K) × Closing Price (column P)
        ws_detail.cell(row=row_num, column=11,
            value=f'=K{token_row}*P{token_row}')
        
        # --- TOTALS (columns L, M, N, O) ---
        # L: Total_Activity_USD = Spot_PNL + Funding + UM_PNL + Deposits - Withdrawals + Transfers + Adjustment
        #    NEW ORDER: E + F + G + H - I + J + K
        ws_detail.cell(row=row_num, column=12,
            value=f'=E{row_num}+F{row_num}+G{row_num}+H{row_num}-I{row_num}+J{row_num}+K{row_num}')
        
        # M: Expected_USD = Opening_USD + Total_Activity_USD
        ws_detail.cell(row=row_num, column=13,
            value=f'=D{row_num}+L{row_num}')
        
        # N: Actual_USD = Actual_Qty × Closing_Price (from token table)
        ws_detail.cell(row=row_num, column=14,
            value=f'=N{token_row}*P{token_row}')
        
        # O: Variance_USD = Actual_USD - Expected_USD
        ws_detail.cell(row=row_num, column=15,
            value=f'=N{row_num}-M{row_num}')
        
        # P: Closing_Price (same as token table)
        ws_detail.cell(row=row_num, column=16,
            value=f'=P{token_row}')
        
        # Q: Variance_USD_Check = Token Variance × Closing Price (should match O)
        ws_detail.cell(row=row_num, column=17,
            value=f'=O{token_row}*P{token_row}')
    
    # Apply USD TABLE formatting
    usd_table_end = usd_start_row + len(rows_data)
    for row_idx in range(usd_start_row, usd_table_end + 1):
        for col_idx in range(1, len(usd_headers) + 1):
            cell = ws_detail.cell(row=row_idx, column=col_idx)
            cell.border = BORDER
            col_name = usd_headers[col_idx - 1] if col_idx <= len(usd_headers) else ""
            
            # HIGHLIGHT P&L COLUMNS (5=Spot_PNL_USD, 6=Funding_USD, 7=UM_Futures_PNL_USD)
            if col_idx in PNL_COLS and row_idx > usd_start_row:  # [5, 6, 7]
                cell.fill = PNL_FILL
            
            # All USD columns get dollar formatting
            if col_idx not in [1, 2, 3]:  # Skip identity columns
                cell.number_format = '"$"#,##0.00'
    
    # Store headers for later reference (for style_worksheet compatibility)
    headers = token_headers  # Use token headers for compatibility
    
    # =========================================================================
    # STEP 4: Total_Entitlement - aggregated with Adjustment
    # =========================================================================
    ws_total = wb.create_sheet("Total_Entitlement")
    
    # Add Adjustment column to total_entitlement_df based on adj_df
    total_entitlement_df['Adjustment'] = 0.0
    for idx, row in total_entitlement_df.iterrows():
        key = (row['Account_Name'], row['Asset'])
        if key in adjustment_lookup:
            total_entitlement_df.at[idx, 'Adjustment'] = adjustment_lookup[key]
    
    # IMPORTANT: Do NOT recalculate Total_Activity from components!
    # The original Total_Activity from activities.csv already includes withdrawal fees.
    # Just ADD the Adjustment to the existing Total_Activity.
    total_entitlement_df['Total_Activity'] = total_entitlement_df['Total_Activity'] + total_entitlement_df['Adjustment']
    
    # Recalculate Expected and Variance (adjustment is now baked into Total_Activity)
    total_entitlement_df['Expected_Qty'] = total_entitlement_df['Opening_Qty'] + total_entitlement_df['Total_Activity']
    total_entitlement_df['Variance_Qty'] = total_entitlement_df['Actual_Qty'] - total_entitlement_df['Expected_Qty']
    total_entitlement_df['Variance_USD'] = total_entitlement_df['Variance_Qty'] * total_entitlement_df['Closing_Price']
    
    # Columns: Adjustment BEFORE Total_Activity, ONE Variance column
    total_cols = ['Account_Name', 'Asset',
                  'Opening_Qty', 'Trades_Net', 'Transfers_Net', 'Deposits', 'Withdrawals',
                  'Funding_Net', 'UM_Futures_PNL', 'Adjustment', 'Total_Activity',
                  'Expected_Qty', 'Actual_Qty', 'Variance_Qty',
                  'Closing_Price', 'Variance_USD']
    total_export = total_entitlement_df[[c for c in total_cols if c in total_entitlement_df.columns]].copy()
    for r_idx, row in enumerate(dataframe_to_rows(total_export, index=False, header=True), 1):
        for c_idx, value in enumerate(row, 1):
            ws_total.cell(row=r_idx, column=c_idx, value=value)
    style_worksheet(ws_total, total_export, usd_as_currency=True)
    
    # =========================================================================
    # STEP 4: Variances - should show ~0 after adjustments
    # =========================================================================
    ws_var = wb.create_sheet("Variances")
    # Show only rows where Variance_Qty is NOT zero (unexplained after adjustment is baked in)
    variances_export = total_entitlement_df[abs(total_entitlement_df['Variance_Qty']) > 0.001].copy()
    variances_export = variances_export.sort_values('Variance_USD', key=abs, ascending=False)
    if not variances_export.empty:
        var_cols = ['Account_Name', 'Asset', 'Opening_Qty', 'Trades_Net', 'Transfers_Net',
                    'Deposits', 'Withdrawals', 'Funding_Net', 'UM_Futures_PNL', 'Adjustment',
                    'Total_Activity', 'Expected_Qty', 'Actual_Qty', 'Variance_Qty',
                    'Closing_Price', 'Variance_USD']
        variances_export = variances_export[[c for c in var_cols if c in variances_export.columns]]
        for r_idx, row in enumerate(dataframe_to_rows(variances_export, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws_var.cell(row=r_idx, column=c_idx, value=value)
        style_worksheet(ws_var, variances_export, usd_as_currency=True)
    else:
        ws_var['A1'] = "No significant variances - all reconciled!"
        ws_var['A1'].font = Font(bold=True, color="00AA00")
    
    # =========================================================================
    # STEP 5: Internal_Transfers
    # =========================================================================
    ws_transfers = wb.create_sheet("Internal_Transfers")
    if not transfers_df.empty:
        for r_idx, row in enumerate(dataframe_to_rows(transfers_df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws_transfers.cell(row=r_idx, column=c_idx, value=value)
        style_worksheet(ws_transfers, transfers_df)
    else:
        ws_transfers['A1'] = "No implied internal transfers detected"
    
    # =========================================================================
    # RAW: Derived Internal Transfers (supporting data for variances)
    # =========================================================================
    ws_derived = wb.create_sheet("Raw_Derived_Transfers")
    if derived_transfers_df is not None and not derived_transfers_df.empty:
        for r_idx, row in enumerate(dataframe_to_rows(derived_transfers_df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws_derived.cell(row=r_idx, column=c_idx, value=value)
        style_worksheet(ws_derived, derived_transfers_df)
    else:
        ws_derived['A1'] = "No derived transfers - run derive_internal_transfers.py"
    
    # =========================================================================
    # Reorder tabs: Full_Detail first, Activity_USD_Calc at the very end
    # Per user request: Activity_USD_Calc after Pricing_Data
    # =========================================================================
    wb._sheets = [
        wb['Full_Detail'],
        wb['Adjustments_Summary'],
        wb['Total_Entitlement'],
        wb['Variances'],
        wb['Internal_Transfers'],
        wb['Raw_Derived_Transfers'],
        wb['Balances_Processed'],
        wb['Activities_Processed'],
        wb['Pricing_Data'],
        wb['Activity_USD_Calc']  # At very end, past Pricing_Data
    ]
    
    # Save
    wb.save(output_path)
    print(f"[OUTPUT] Saved: {output_path}")


def load_derived_transfers(month_str):
    """Load derived internal transfers (raw supporting data for variances)."""
    raw_folder = get_month_path(month_str) / "Raw Files"
    derived_file = raw_folder / "raw_derived_internal_transfers.csv"
    
    if derived_file.exists():
        return pd.read_csv(derived_file)
    else:
        print("  [WARN] raw_derived_internal_transfers.csv not found")
        print("         Run derive_internal_transfers.py first to generate supporting data")
        return pd.DataFrame()


def main():
    parser = argparse.ArgumentParser(description="Build Quantity Walk v3 with Total Entitlement")
    parser.add_argument("--month", required=True, help="Month in YYYY-MM format")
    parser.add_argument("--dry_run", action="store_true", help="Don't save output")
    args = parser.parse_args()
    
    month_str = args.month
    
    print("="*80)
    print(f"  QUANTITY WALK v3: {month_str}")
    print(f"  Total Entitlement Reconciliation")
    print("="*80)
    
    # Load data
    print("\n[LOAD] Loading source data...")
    balances_df = load_balances(month_str)
    activities_df = load_activities(month_str)
    prices_df = load_prices(month_str)
    derived_transfers_df = load_derived_transfers(month_str)
    
    if balances_df.empty or activities_df.empty or prices_df.empty:
        print("[ERROR] Missing required data files. Aborting.")
        return
    
    print(f"  Balances: {len(balances_df)} rows")
    print(f"  Activities: {len(activities_df)} rows")
    print(f"  Prices: {len(prices_df)} rows")
    print(f"  Derived Transfers: {len(derived_transfers_df)} rows")
    
    # Build sheets
    full_detail_df = build_full_detail(balances_df, activities_df, prices_df, month_str)
    total_entitlement_df = build_total_entitlement(full_detail_df, prices_df, month_str, derived_transfers_df)
    transfers_df = build_implied_internal_transfers(full_detail_df)
    activity_usd_df = build_activity_usd_calc(prices_df, month_str)  # NEW: Daily-priced USD values
    
    # Print summary
    print("\n" + "="*80)
    print("  RECONCILIATION SUMMARY")
    print("="*80)
    
    total_variance_qty = total_entitlement_df['Variance_Qty'].sum()
    total_variance_usd = total_entitlement_df['Variance_USD'].sum()
    variance_count = len(total_entitlement_df[abs(total_entitlement_df['Variance_Qty']) > 0.001])
    
    print(f"\n  Total Variance (Token): {total_variance_qty:,.6f}")
    print(f"  Total Variance (USD):   ${total_variance_usd:,.2f}")
    print(f"  Rows with variances:    {variance_count}")
    print(f"  Implied internal xfers: {len(transfers_df)}")
    
    if variance_count > 0:
        print("\n  Top 10 Variances (by USD):")
        top_var = total_entitlement_df.nlargest(10, 'Variance_USD', keep='first')
        for _, row in top_var.iterrows():
            if abs(row['Variance_USD']) > 0.01:
                print(f"    {row['Account_Name']:<20} {row['Asset']:<6} Var: {row['Variance_Qty']:>15,.4f} (${row['Variance_USD']:>12,.2f})")
    
    # Write output
    if not args.dry_run:
        output_path = get_month_path(month_str) / f"Binance_Quantity_Walk_{month_str.replace('-','')}_v3.xlsx"
        write_excel(month_str, balances_df, activities_df, prices_df,
                    full_detail_df, total_entitlement_df, transfers_df, derived_transfers_df, 
                    activity_usd_df, output_path)  # Added activity_usd_df
    else:
        print("\n[DRY RUN] Would save to G: Drive")
    
    print("\n[DONE]")


if __name__ == "__main__":
    main()
