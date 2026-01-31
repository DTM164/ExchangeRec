"""
Quantity Walk v6 - CONDENSED VIEW (No Wallet Type)
==================================================
Key change: Adds a "Condensed" tab that aggregates by Account + Asset ONLY
(removing Wallet_Type dimension). This clears up variances caused by
internal wallet movements (Spot <-> UM Futures <-> Cross Margin).

TAB ORDER:
1. Condensed - Account × Asset (no wallet type) - TRUE variance view
2. Full_Detail - Account × Asset × Wallet (per-wallet detail)
3. Adjustments_Summary
4-17. Raw data tabs
18. Pricing_Data
19. Activity_USD_Calc

The Condensed tab uses SUMIF formulas referencing Full_Detail,
so it stays formulaic and traceable.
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

# Reverse mapping: Account_Name -> Account_ID
ACCOUNT_NAME_TO_ID = {v: k for k, v in ACCOUNT_MAPPING.items()}

# Quote assets for parsing trade symbols
QUOTE_ASSETS = ['USDT', 'USDC', 'BUSD', 'BTC', 'ETH', 'BNB', 'FDUSD', 'EUR', 'TRY', 'TUSD']

# --- Styling ---
HEADER_FILL = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
HEADER_FONT = Font(bold=True, color="FFFFFF")
CONDENSED_HEADER_FILL = PatternFill(start_color="2E7D32", end_color="2E7D32", fill_type="solid")  # Green for condensed
VARIANCE_FILL = PatternFill(start_color="FFE6E6", end_color="FFE6E6", fill_type="solid")
GOOD_FILL = PatternFill(start_color="E6FFE6", end_color="E6FFE6", fill_type="solid")
PNL_FILL = PatternFill(start_color="D9EAD3", end_color="D9EAD3", fill_type="solid")
PNL_HEADER_FILL = PatternFill(start_color="B6D7A8", end_color="B6D7A8", fill_type="solid")
RAW_HEADER_FILL = PatternFill(start_color="E6F2FF", end_color="E6F2FF", fill_type="solid")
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
    return symbol, 'USDT'


def load_raw_files(month_str):
    """Load all raw CSV files for the month."""
    raw_folder = get_month_path(month_str) / "Raw Files"
    raw_data = {}
    
    # --- STATEMENT FILES ---
    spot_stmt_path = raw_folder / "statement_spot.csv"
    if spot_stmt_path.exists():
        df = pd.read_csv(spot_stmt_path)
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'Spot'
        raw_data['statements_spot'] = df
        print(f"  [OK] Statements Spot: {len(df)} rows")
    
    um_stmt_path = raw_folder / "statement_um_asset.csv"
    if um_stmt_path.exists():
        df = pd.read_csv(um_stmt_path, encoding='utf-8-sig')
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'UM Futures'
        raw_data['statements_um'] = df
        print(f"  [OK] Statements UM: {len(df)} rows")
    
    cm_stmt_path = raw_folder / "statement_cross_margin.csv"
    if cm_stmt_path.exists():
        df = pd.read_csv(cm_stmt_path, encoding='utf-8-sig')
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'Cross Margin'
        raw_data['statements_cross_margin'] = df
        print(f"  [OK] Statements Cross Margin: {len(df)} rows")
    
    # --- ACTIVITY FILES ---
    spot_trades_path = raw_folder / "activity_trades_spot.csv"
    if spot_trades_path.exists():
        df = pd.read_csv(spot_trades_path)
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'Spot'
        parsed = df['Symbol'].apply(parse_trade_symbol)
        df['Base_Asset'] = [p[0] for p in parsed]
        df['Quote_Asset'] = [p[1] for p in parsed]
        df['Base_Change'] = df.apply(
            lambda r: r['Quantity'] if r['Side'] == 'BUY' else -r['Quantity'], axis=1
        )
        df['Quote_Change'] = df.apply(
            lambda r: -r['Quantity'] * r['Price'] if r['Side'] == 'BUY' else r['Quantity'] * r['Price'], axis=1
        )
        raw_data['trades_spot'] = df
        print(f"  [OK] Trades Spot: {len(df)} rows")
    
    um_trades_path = raw_folder / "activity_trades_um.csv"
    if um_trades_path.exists():
        df = pd.read_csv(um_trades_path)
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'UM Futures'
        parsed = df['Symbol'].apply(parse_trade_symbol)
        df['Base_Asset'] = [p[0] for p in parsed]
        df['Quote_Asset'] = [p[1] for p in parsed]
        df['Base_Change'] = df.apply(
            lambda r: r['Quantity'] if r['Side'] == 'BUY' else -r['Quantity'], axis=1
        )
        df['Quote_Change'] = 0
        raw_data['trades_um'] = df
        print(f"  [OK] Trades UM: {len(df)} rows")
    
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
        print(f"  [OK] Trades Cross Margin: {len(df)} rows")
    
    transfers_path = raw_folder / "activity_transfers.csv"
    if transfers_path.exists():
        df = pd.read_csv(transfers_path)
        df['From_Account_Name'] = df['From'].astype(str).map(ACCOUNT_MAPPING).fillna('Unknown')
        df['To_Account_Name'] = df['To'].astype(str).map(ACCOUNT_MAPPING).fillna('Unknown')
        df['User_Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = df['Tran Type'].apply(lambda t: 'Cross Margin' if t == -60 else 'Spot')
        raw_data['transfers'] = df
        print(f"  [OK] Transfers: {len(df)} rows")
    
    deposits_path = raw_folder / "activity_deposits_crypto.csv"
    if deposits_path.exists():
        df = pd.read_csv(deposits_path)
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'Spot'
        raw_data['deposits'] = df
        print(f"  [OK] Deposits: {len(df)} rows")
    
    withdrawals_path = raw_folder / "activity_withdrawals_crypto.csv"
    if withdrawals_path.exists():
        df = pd.read_csv(withdrawals_path)
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'Spot'
        raw_data['withdrawals'] = df
        print(f"  [OK] Withdrawals: {len(df)} rows")
    
    funding_path = raw_folder / "activity_funding_fees.csv"
    if funding_path.exists():
        df = pd.read_csv(funding_path)
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'UM Futures'
        raw_data['funding_fees'] = df
        print(f"  [OK] Funding Fees: {len(df)} rows")
    
    derived_path = raw_folder / "raw_derived_internal_transfers.csv"
    if derived_path.exists():
        df = pd.read_csv(derived_path)
        raw_data['derived_transfers'] = df
        print(f"  [OK] Derived Transfers: {len(df)} rows")
    
    return raw_data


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
    """Build balances DataFrame from raw statement files."""
    print("[BUILD] Balances from raw statements...")
    
    year, month = map(int, month_str.split('-'))
    first_day = datetime(year, month, 1)
    last_day = (first_day + timedelta(days=31)).replace(day=1) - timedelta(days=1)
    
    first_day_str = first_day.strftime('%Y%m%d')
    last_day_str = last_day.strftime('%Y%m%d')
    
    all_balances = []
    
    for stmt_key in ['statements_spot', 'statements_um', 'statements_cross_margin']:
        if stmt_key not in raw_data:
            continue
        
        df = raw_data[stmt_key]
        date_col = [c for c in df.columns if 'date' in c.lower()][0]
        
        bal_col = None
        for col in ['Total', 'Balance', 'Margin balance', 'Net']:
            if col in df.columns:
                bal_col = col
                break
        if bal_col is None:
            bal_col = df.columns[-2]
        
        df['Date_Str'] = df[date_col].astype(str).str.replace('-', '')
        
        group_cols = ['Account_Name', 'Asset']
        if 'Wallet_Type' in df.columns:
            group_cols.append('Wallet_Type')
        
        for group_key, group in df.groupby(group_cols):
            account_name = group_key[0]
            asset = group_key[1]
            wallet_type = group_key[2] if len(group_key) > 2 else df['Wallet_Type'].iloc[0]
            
            if pd.isna(account_name):
                continue
            
            opening = group[group['Date_Str'] == first_day_str]
            if len(opening) > 0:
                opening_bal = opening[bal_col].iloc[0]
            else:
                opening_bal = 0
            
            closing = group[group['Date_Str'] == last_day_str]
            if len(closing) > 0:
                closing_bal = closing[bal_col].iloc[0]
            else:
                latest = group.sort_values('Date_Str').iloc[-1]
                if int(latest['Date_Str']) >= int(last_day_str):
                    closing_bal = latest[bal_col]
                else:
                    closing_bal = 0
            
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
    """Build activities DataFrame from raw activity files."""
    print("[BUILD] Activities from raw data...")
    
    activities = defaultdict(lambda: {
        'Trades_Net': 0.0,
        'Transfers_Net': 0.0,
        'Deposits': 0.0,
        'Withdrawals': 0.0,
        'Withdrawal_Fees': 0.0,
        'Funding_Net': 0.0,
        'UM_Futures_PNL': 0.0,
    })
    
    # SPOT TRADES
    if 'trades_spot' in raw_data:
        df = raw_data['trades_spot']
        for _, row in df.iterrows():
            if pd.isna(row['Account_Name']):
                continue
            key = (row['Account_Name'], row['Base_Asset'], row['Wallet_Type'])
            activities[key]['Trades_Net'] += row['Base_Change']
            key = (row['Account_Name'], row['Quote_Asset'], row['Wallet_Type'])
            activities[key]['Trades_Net'] += row['Quote_Change']
    
    # CROSS MARGIN TRADES
    if 'trades_cross_margin' in raw_data:
        df = raw_data['trades_cross_margin']
        for _, row in df.iterrows():
            if pd.isna(row['Account_Name']):
                continue
            key = (row['Account_Name'], row['Base_Asset'], row['Wallet_Type'])
            activities[key]['Trades_Net'] += row['Base_Change']
            key = (row['Account_Name'], row['Quote_Asset'], row['Wallet_Type'])
            activities[key]['Trades_Net'] += row['Quote_Change']
    
    # TRANSFERS - Track at wallet level for Full_Detail, but they cancel at account level
    balance_accounts = set(balances_df['Account_Name'].dropna().unique()) if len(balances_df) > 0 else set()
    
    if 'transfers' in raw_data:
        df = raw_data['transfers']
        for _, row in df.iterrows():
            status = row.get('Status', 'SUCCESS')
            if status == 'FAILURE':
                continue
            
            asset = row['Coin']
            amount = row['Amount']
            tran_type = row.get('Tran Type', 29)
            
            from_name = row['From_Account_Name']
            to_name = row['To_Account_Name']
            user_name = row['User_Account_Name']
            
            if tran_type == -60:
                from_known = from_name != 'Unknown' and pd.notna(from_name) and from_name in balance_accounts
                to_known = to_name != 'Unknown' and pd.notna(to_name) and to_name in balance_accounts
                user_has_balances = pd.notna(user_name) and user_name in balance_accounts
                
                if not from_known and not to_known and user_has_balances:
                    key = (user_name, asset, 'Cross Margin')
                    activities[key]['Transfers_Net'] += amount
                    continue
            
            if from_name != 'Unknown' and pd.notna(from_name):
                key = (from_name, asset, row['Wallet_Type'])
                activities[key]['Transfers_Net'] -= amount
            
            if to_name != 'Unknown' and pd.notna(to_name):
                key = (to_name, asset, row['Wallet_Type'])
                activities[key]['Transfers_Net'] += amount
    
    # DEPOSITS
    if 'deposits' in raw_data:
        df = raw_data['deposits']
        for _, row in df.iterrows():
            if pd.isna(row['Account_Name']):
                continue
            key = (row['Account_Name'], row['Asset'], row['Wallet_Type'])
            activities[key]['Deposits'] += row['Transfer Amount']
    
    # WITHDRAWALS
    if 'withdrawals' in raw_data:
        df = raw_data['withdrawals']
        for _, row in df.iterrows():
            if pd.isna(row['Account_Name']):
                continue
            key = (row['Account_Name'], row['Asset'], row['Wallet_Type'])
            activities[key]['Withdrawals'] += row['Withdraw Amount']
            if 'Transaction Fee' in df.columns:
                activities[key]['Withdrawal_Fees'] += row.get('Transaction Fee', 0)
    
    # FUNDING FEES
    if 'funding_fees' in raw_data:
        df = raw_data['funding_fees']
        for _, row in df.iterrows():
            if pd.isna(row['Account_Name']):
                continue
            key = (row['Account_Name'], row['Asset'], row['Wallet_Type'])
            activities[key]['Funding_Net'] += row['Funding Fee']
    
    records = []
    for (account, asset, wallet), vals in activities.items():
        records.append({
            'Account_Name': account,
            'Asset': asset,
            'Wallet_Type': wallet,
            **vals
        })
    
    activities_df = pd.DataFrame(records)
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
    """Build the Full Detail reconciliation DataFrame (per-wallet)."""
    print("[BUILD] Full Detail (per-wallet)...")
    
    year, month = map(int, month_str.split('-'))
    eom_date = (datetime(year, month, 1) + timedelta(days=31)).replace(day=1) - timedelta(days=1)
    
    df = pd.merge(
        balances_df,
        activities_df,
        on=['Account_Name', 'Asset', 'Wallet_Type'],
        how='outer'
    ).fillna(0)
    
    df['Expected_Qty'] = df['Opening_Balance'] + df['Total_Activity']
    df['Actual_Qty'] = df['Closing_Balance']
    df['Variance_Qty'] = df['Actual_Qty'] - df['Expected_Qty']
    
    df['Closing_Price'] = df['Asset'].apply(lambda a: get_price(prices_df, eom_date, a))
    df['Variance_USD'] = df['Variance_Qty'] * df['Closing_Price']
    
    return df


def style_raw_tab(ws, df):
    """Apply light styling to raw data tabs."""
    for col_idx, col in enumerate(df.columns, 1):
        cell = ws.cell(row=1, column=col_idx)
        cell.fill = RAW_HEADER_FILL
        cell.font = Font(bold=True)
        cell.border = BORDER
    
    for col_idx, col in enumerate(df.columns, 1):
        max_len = max(len(str(col)), 10)
        ws.column_dimensions[get_column_letter(col_idx)].width = min(max_len + 2, 20)


def write_excel(month_str, raw_data, balances_df, activities_df, full_detail_df, 
                prices_df, output_path):
    """
    Write comprehensive Excel workbook with CONDENSED view first.
    """
    print(f"[WRITE] Creating Excel workbook...")
    
    year, month = map(int, month_str.split('-'))
    som_date = datetime(year, month, 1)
    eom_date = (som_date + timedelta(days=31)).replace(day=1) - timedelta(days=1)
    som_str = som_date.strftime('%Y%m%d')
    eom_str = eom_date.strftime('%Y%m%d')
    som_str_hyphen = som_date.strftime('%Y-%m-%d')
    eom_str_hyphen = eom_date.strftime('%Y-%m-%d')
    
    wb = Workbook()
    
    # =========================================================================
    # RAW DATA TABS (write first so formulas can reference them)
    # =========================================================================
    raw_tab_info = {}
    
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
    
    # PRICING DATA
    ws_price = wb.create_sheet("Pricing_Data")
    prices_export = prices_df.copy()
    prices_export['Date'] = prices_export['Date'].dt.strftime('%Y-%m-%d')
    for r_idx, row in enumerate(dataframe_to_rows(prices_export, index=False, header=True), 1):
        for c_idx, value in enumerate(row, 1):
            ws_price.cell(row=r_idx, column=c_idx, value=value)
    style_raw_tab(ws_price, prices_export)
    n_price = len(prices_export) + 1
    
    # Get raw tab row counts
    n_spot_stmt = raw_tab_info.get('Raw_Statements_Spot', 2)
    n_um_stmt = raw_tab_info.get('Raw_Statements_UM', 2)
    n_cm_stmt = raw_tab_info.get('Raw_Statements_CrossMargin', 2)
    n_trades_spot = raw_tab_info.get('Raw_Trades_Spot', 2)
    n_trades_cm = raw_tab_info.get('Raw_Trades_CrossMargin', 2)
    n_deposits = raw_tab_info.get('Raw_Deposits', 2)
    n_withdrawals = raw_tab_info.get('Raw_Withdrawals', 2)
    n_funding = raw_tab_info.get('Raw_Funding_Fees', 2)
    
    # =========================================================================
    # FULL_DETAIL TAB (per-wallet view) - Write first so Condensed can reference it
    # =========================================================================
    
    ws_detail = wb.create_sheet("Full_Detail")
    
    # Headers for Full_Detail
    detail_headers = ['Account_Name', 'Asset', 'Wallet_Type',
                      'Opening_Balance', 'Spot_PNL', 'Funding_Net', 'UM_Futures_PNL',
                      'Deposits', 'Withdrawals', 'Transfers_Net',
                      'Total_Activity', 'Expected_Qty', 'Actual_Qty', 'Variance_Qty',
                      'Closing_Price', 'Variance_USD']
    
    for c_idx, header in enumerate(detail_headers, 1):
        cell = ws_detail.cell(row=1, column=c_idx, value=header)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
    
    # Sort rows
    def sort_key(account_name):
        if 'OTC' in str(account_name).upper():
            return (2, account_name)
        elif 'LINK REWARDS' in str(account_name).upper():
            return (1, account_name)
        return (0, account_name)
    
    rows_df = full_detail_df[['Account_Name', 'Asset', 'Wallet_Type']].drop_duplicates()
    rows_df['sort_key'] = rows_df['Account_Name'].apply(sort_key)
    rows_df = rows_df.sort_values(['sort_key', 'Account_Name', 'Asset', 'Wallet_Type'])
    rows_data = rows_df[['Account_Name', 'Asset', 'Wallet_Type']].values.tolist()
    
    # Build transfers lookup (pre-calculated from raw data)
    transfers_net_lookup = {}
    if 'transfers' in raw_data:
        tr_df = raw_data['transfers']
        success_tr = tr_df[tr_df['Status'].isin(['SUCCESS', 'Success'])]
        balance_accounts = set(balances_df['Account_Name'].dropna().unique())
        
        for _, tr_row in success_tr.iterrows():
            from_name = tr_row['From_Account_Name']
            to_name = tr_row['To_Account_Name']
            user_name = tr_row['User_Account_Name']
            coin = tr_row['Coin']
            amount = tr_row['Amount']
            wallet = tr_row['Wallet_Type']
            tran_type = tr_row.get('Tran Type', 29)
            
            # Handle Type -60 orphan accounts
            if tran_type == -60:
                from_known = from_name != 'Unknown' and pd.notna(from_name) and from_name in balance_accounts
                to_known = to_name != 'Unknown' and pd.notna(to_name) and to_name in balance_accounts
                user_has_balances = pd.notna(user_name) and user_name in balance_accounts
                
                if not from_known and not to_known and user_has_balances:
                    key = (user_name, coin, 'Cross Margin')
                    transfers_net_lookup[key] = transfers_net_lookup.get(key, 0) + amount
                    continue
            
            if to_name != 'Unknown' and pd.notna(to_name):
                key = (to_name, coin, wallet)
                transfers_net_lookup[key] = transfers_net_lookup.get(key, 0) + amount
            
            if from_name != 'Unknown' and pd.notna(from_name):
                key = (from_name, coin, wallet)
                transfers_net_lookup[key] = transfers_net_lookup.get(key, 0) - amount
    
    # Write Full_Detail data rows with values (not formulas for this version)
    for r_idx, (account, asset, wallet) in enumerate(rows_data, 2):
        row_num = r_idx
        
        ws_detail.cell(row=row_num, column=1, value=account)
        ws_detail.cell(row=row_num, column=2, value=asset)
        ws_detail.cell(row=row_num, column=3, value=wallet)
        
        # Get data from full_detail_df
        mask = (full_detail_df['Account_Name'] == account) & \
               (full_detail_df['Asset'] == asset) & \
               (full_detail_df['Wallet_Type'] == wallet)
        
        if mask.any():
            row_data = full_detail_df[mask].iloc[0]
            opening = row_data.get('Opening_Balance', 0)
            trades = row_data.get('Trades_Net', 0)
            funding = row_data.get('Funding_Net', 0)
            um_pnl = row_data.get('UM_Futures_PNL', 0)
            deposits = row_data.get('Deposits', 0)
            withdrawals = row_data.get('Withdrawals', 0)
            transfers = row_data.get('Transfers_Net', 0)
            total_act = row_data.get('Total_Activity', 0)
            expected = row_data.get('Expected_Qty', 0)
            actual = row_data.get('Actual_Qty', 0)
            variance = row_data.get('Variance_Qty', 0)
            price = row_data.get('Closing_Price', 0)
            var_usd = row_data.get('Variance_USD', 0)
        else:
            opening = trades = funding = um_pnl = deposits = withdrawals = transfers = 0
            total_act = expected = actual = variance = price = var_usd = 0
        
        ws_detail.cell(row=row_num, column=4, value=opening)
        ws_detail.cell(row=row_num, column=5, value=trades)
        ws_detail.cell(row=row_num, column=6, value=funding)
        ws_detail.cell(row=row_num, column=7, value=um_pnl)
        ws_detail.cell(row=row_num, column=8, value=deposits)
        ws_detail.cell(row=row_num, column=9, value=withdrawals)
        ws_detail.cell(row=row_num, column=10, value=transfers)
        ws_detail.cell(row=row_num, column=11, value=total_act)
        ws_detail.cell(row=row_num, column=12, value=expected)
        ws_detail.cell(row=row_num, column=13, value=actual)
        ws_detail.cell(row=row_num, column=14, value=variance)
        ws_detail.cell(row=row_num, column=15, value=price)
        ws_detail.cell(row=row_num, column=16, value=var_usd)
    
    n_detail = len(rows_data) + 1
    
    # Format Full_Detail
    for row_idx in range(2, n_detail + 1):
        for col_idx in range(1, len(detail_headers) + 1):
            cell = ws_detail.cell(row=row_idx, column=col_idx)
            cell.border = BORDER
            
            # Number formatting
            if col_idx >= 4:
                if col_idx in [15]:  # Price
                    cell.number_format = '#,##0.00'
                elif col_idx == 16:  # USD
                    cell.number_format = '"$"#,##0.00'
                else:
                    cell.number_format = '#,##0.000000'
    
    # Auto-width columns
    for col_idx in range(1, len(detail_headers) + 1):
        ws_detail.column_dimensions[get_column_letter(col_idx)].width = 15
    ws_detail.column_dimensions['A'].width = 30
    
    # =========================================================================
    # CONDENSED TAB (Account × Asset only - no Wallet_Type)
    # Uses SUMIF formulas to aggregate from Full_Detail
    # =========================================================================
    
    ws_cond = wb.create_sheet("Condensed")
    
    # Condensed headers (no Wallet_Type column)
    cond_headers = ['Account_Name', 'Asset',
                    'Opening_Balance', 'Spot_PNL', 'Funding_Net', 'UM_Futures_PNL',
                    'Deposits', 'Withdrawals', 'Transfers_Net',
                    'Total_Activity', 'Expected_Qty', 'Actual_Qty', 'Variance_Qty',
                    'Closing_Price', 'Variance_USD']
    
    for c_idx, header in enumerate(cond_headers, 1):
        cell = ws_cond.cell(row=1, column=c_idx, value=header)
        cell.fill = CONDENSED_HEADER_FILL
        cell.font = HEADER_FONT
    
    # Get unique Account × Asset combinations
    condensed_keys = full_detail_df[['Account_Name', 'Asset']].drop_duplicates()
    condensed_keys['sort_key'] = condensed_keys['Account_Name'].apply(sort_key)
    condensed_keys = condensed_keys.sort_values(['sort_key', 'Account_Name', 'Asset'])
    condensed_data = condensed_keys[['Account_Name', 'Asset']].values.tolist()
    
    # Write Condensed data rows with SUMIF formulas referencing Full_Detail
    for r_idx, (account, asset) in enumerate(condensed_data, 2):
        row_num = r_idx
        
        ws_cond.cell(row=row_num, column=1, value=account)
        ws_cond.cell(row=row_num, column=2, value=asset)
        
        # C: Opening_Balance = SUMIFS(Full_Detail!D, Full_Detail!A, A, Full_Detail!B, B)
        ws_cond.cell(row=row_num, column=3,
            value=f'=SUMIFS(Full_Detail!$D$2:$D${n_detail},Full_Detail!$A$2:$A${n_detail},A{row_num},Full_Detail!$B$2:$B${n_detail},B{row_num})')
        
        # D: Spot_PNL
        ws_cond.cell(row=row_num, column=4,
            value=f'=SUMIFS(Full_Detail!$E$2:$E${n_detail},Full_Detail!$A$2:$A${n_detail},A{row_num},Full_Detail!$B$2:$B${n_detail},B{row_num})')
        
        # E: Funding_Net
        ws_cond.cell(row=row_num, column=5,
            value=f'=SUMIFS(Full_Detail!$F$2:$F${n_detail},Full_Detail!$A$2:$A${n_detail},A{row_num},Full_Detail!$B$2:$B${n_detail},B{row_num})')
        
        # F: UM_Futures_PNL
        ws_cond.cell(row=row_num, column=6,
            value=f'=SUMIFS(Full_Detail!$G$2:$G${n_detail},Full_Detail!$A$2:$A${n_detail},A{row_num},Full_Detail!$B$2:$B${n_detail},B{row_num})')
        
        # G: Deposits
        ws_cond.cell(row=row_num, column=7,
            value=f'=SUMIFS(Full_Detail!$H$2:$H${n_detail},Full_Detail!$A$2:$A${n_detail},A{row_num},Full_Detail!$B$2:$B${n_detail},B{row_num})')
        
        # H: Withdrawals
        ws_cond.cell(row=row_num, column=8,
            value=f'=SUMIFS(Full_Detail!$I$2:$I${n_detail},Full_Detail!$A$2:$A${n_detail},A{row_num},Full_Detail!$B$2:$B${n_detail},B{row_num})')
        
        # I: Transfers_Net (should net to ~0 for internal wallet moves!)
        ws_cond.cell(row=row_num, column=9,
            value=f'=SUMIFS(Full_Detail!$J$2:$J${n_detail},Full_Detail!$A$2:$A${n_detail},A{row_num},Full_Detail!$B$2:$B${n_detail},B{row_num})')
        
        # J: Total_Activity = C + D + E + F + G - H + I (recalculated, not summed)
        ws_cond.cell(row=row_num, column=10,
            value=f'=D{row_num}+E{row_num}+F{row_num}+G{row_num}-H{row_num}+I{row_num}')
        
        # K: Expected_Qty = Opening + Total_Activity
        ws_cond.cell(row=row_num, column=11,
            value=f'=C{row_num}+J{row_num}')
        
        # L: Actual_Qty = SUM of Closing balances across all wallets
        ws_cond.cell(row=row_num, column=12,
            value=f'=SUMIFS(Full_Detail!$M$2:$M${n_detail},Full_Detail!$A$2:$A${n_detail},A{row_num},Full_Detail!$B$2:$B${n_detail},B{row_num})')
        
        # M: Variance_Qty = Actual - Expected
        ws_cond.cell(row=row_num, column=13,
            value=f'=L{row_num}-K{row_num}')
        
        # N: Closing_Price (from Pricing_Data)
        ws_cond.cell(row=row_num, column=14,
            value=f'=IFERROR(SUMIFS(Pricing_Data!$C$2:$C${n_price},Pricing_Data!$A$2:$A${n_price},"{eom_str_hyphen}",Pricing_Data!$B$2:$B${n_price},B{row_num}),IF(OR(B{row_num}="USDT",B{row_num}="USDC",B{row_num}="BUSD",B{row_num}="FDUSD"),1,0))')
        
        # O: Variance_USD = Variance_Qty × Price
        ws_cond.cell(row=row_num, column=15,
            value=f'=M{row_num}*N{row_num}')
    
    n_cond = len(condensed_data) + 1
    
    # Format Condensed tab
    for row_idx in range(2, n_cond + 1):
        for col_idx in range(1, len(cond_headers) + 1):
            cell = ws_cond.cell(row=row_idx, column=col_idx)
            cell.border = BORDER
            
            if col_idx >= 3:
                if col_idx == 14:  # Price
                    cell.number_format = '#,##0.00'
                elif col_idx == 15:  # USD
                    cell.number_format = '"$"#,##0.00'
                else:
                    cell.number_format = '#,##0.000000'
    
    # Auto-width columns
    for col_idx in range(1, len(cond_headers) + 1):
        ws_cond.column_dimensions[get_column_letter(col_idx)].width = 15
    ws_cond.column_dimensions['A'].width = 30
    
    # =========================================================================
    # REORDER TABS: Condensed first, then Full_Detail, then raw tabs
    # =========================================================================
    
    if 'Sheet' in wb.sheetnames:
        del wb['Sheet']
    
    tab_order = ['Condensed', 'Full_Detail']
    raw_tabs = [s for s in wb.sheetnames if s.startswith('Raw_')]
    tab_order.extend(sorted(raw_tabs))
    tab_order.append('Pricing_Data')
    
    final_order = []
    for tab in tab_order:
        if tab in wb.sheetnames:
            final_order.append(wb[tab])
    
    wb._sheets = final_order
    
    # Save
    wb.save(output_path)
    print(f"[OUTPUT] Saved: {output_path}")
    
    return n_cond, n_detail


def main():
    parser = argparse.ArgumentParser(description="Build Quantity Walk v6 - Condensed View")
    parser.add_argument("--month", required=True, help="Month in YYYY-MM format")
    args = parser.parse_args()
    
    month_str = args.month
    
    print("=" * 80)
    print(f"  QUANTITY WALK v6: {month_str}")
    print(f"  Condensed View (Account x Asset - No Wallet Type)")
    print("=" * 80)
    
    print("\n[LOAD] Loading raw files...")
    raw_data = load_raw_files(month_str)
    
    prices_df = load_prices(month_str)
    print(f"  Prices: {len(prices_df)} rows")
    
    balances_df = build_balances_from_raw(raw_data, month_str)
    activities_df = build_activities_from_raw(raw_data, balances_df, month_str)
    full_detail_df = build_full_detail(balances_df, activities_df, prices_df, month_str)
    
    # Print summary
    print("\n" + "=" * 80)
    print("  RECONCILIATION SUMMARY")
    print("=" * 80)
    
    # Per-wallet variances
    total_variance_qty = full_detail_df['Variance_Qty'].sum()
    total_variance_usd = full_detail_df['Variance_USD'].sum()
    variance_count = len(full_detail_df[abs(full_detail_df['Variance_Qty']) > 0.001])
    
    print(f"\n  Per-Wallet Variances (Full_Detail):")
    print(f"    Total Variance (Token): {total_variance_qty:,.6f}")
    print(f"    Total Variance (USD):   ${total_variance_usd:,.2f}")
    print(f"    Rows with variances:    {variance_count}")
    
    # Condensed variances (aggregated by Account × Asset)
    condensed_df = full_detail_df.groupby(['Account_Name', 'Asset']).agg({
        'Opening_Balance': 'sum',
        'Closing_Balance': 'sum',
        'Total_Activity': 'sum',
        'Variance_Qty': 'sum',
        'Variance_USD': 'sum',
    }).reset_index()
    
    # Recalculate variance for condensed
    condensed_df['Expected_Qty'] = condensed_df['Opening_Balance'] + condensed_df['Total_Activity']
    condensed_df['Variance_Qty_Recalc'] = condensed_df['Closing_Balance'] - condensed_df['Expected_Qty']
    
    condensed_variance_qty = condensed_df['Variance_Qty_Recalc'].sum()
    condensed_variance_count = len(condensed_df[abs(condensed_df['Variance_Qty_Recalc']) > 0.001])
    
    print(f"\n  Condensed Variances (Account x Asset):")
    print(f"    Total Variance (Token): {condensed_variance_qty:,.6f}")
    print(f"    Rows with variances:    {condensed_variance_count}")
    
    # Show top condensed variances
    top_variances = condensed_df[abs(condensed_df['Variance_Qty_Recalc']) > 0.001].sort_values(
        'Variance_Qty_Recalc', key=abs, ascending=False
    ).head(10)
    
    if len(top_variances) > 0:
        print(f"\n  Top Condensed Variances:")
        for _, row in top_variances.iterrows():
            print(f"    {row['Account_Name']:25} {row['Asset']:8} Var: {row['Variance_Qty_Recalc']:>15.6f}")
    else:
        print(f"\n  [OK] No significant variances in Condensed view!")
    
    # Write output
    output_path = get_month_path(month_str) / f"Binance_Quantity_Walk_{month_str.replace('-','')}_v6.xlsx"
    write_excel(month_str, raw_data, balances_df, activities_df, full_detail_df,
                prices_df, output_path)
    
    print("\n[DONE]")


if __name__ == "__main__":
    main()
