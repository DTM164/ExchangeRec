"""
Quantity Walk v7 - FULLY FORMULAIC
==================================
GOLDEN RULE: ALL cells in summary tabs must have formulas.
- Full_Detail: ALL values are SUMIFS/formulas referencing raw data tabs
- Condensed: SUMIFS referencing Full_Detail

NO EXCEPTIONS. NO HARD-CODED VALUES.

Tab Order:
1. Condensed - Account × Asset (formulas → Full_Detail)
2. Full_Detail - Account × Asset × Wallet (formulas → Raw tabs)
3-N. Raw data tabs (source of truth)
N+1. Pricing_Data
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

# Quote assets for parsing trade symbols
QUOTE_ASSETS = ['USDT', 'USDC', 'BUSD', 'BTC', 'ETH', 'BNB', 'FDUSD', 'EUR', 'TRY', 'TUSD']

# --- Styling ---
HEADER_FILL = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
HEADER_FONT = Font(bold=True, color="FFFFFF")
CONDENSED_HEADER_FILL = PatternFill(start_color="2E7D32", end_color="2E7D32", fill_type="solid")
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
    
    # Spot Trades - need to calculate Base_Change and Quote_Change
    spot_trades_path = raw_folder / "activity_trades_spot.csv"
    if spot_trades_path.exists():
        df = pd.read_csv(spot_trades_path)
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'Spot'
        parsed = df['Symbol'].apply(parse_trade_symbol)
        df['Base_Asset'] = [p[0] for p in parsed]
        df['Quote_Asset'] = [p[1] for p in parsed]
        # For SUMIFS, we need separate columns for buy/sell
        df['Base_Buy_Qty'] = df.apply(lambda r: r['Quantity'] if r['Side'] == 'BUY' else 0, axis=1)
        df['Base_Sell_Qty'] = df.apply(lambda r: r['Quantity'] if r['Side'] == 'SELL' else 0, axis=1)
        df['Quote_Spent'] = df.apply(lambda r: r['Quantity'] * r['Price'] if r['Side'] == 'BUY' else 0, axis=1)
        df['Quote_Received'] = df.apply(lambda r: r['Quantity'] * r['Price'] if r['Side'] == 'SELL' else 0, axis=1)
        raw_data['trades_spot'] = df
        print(f"  [OK] Trades Spot: {len(df)} rows")
    
    # Cross Margin Trades
    cm_trades_path = raw_folder / "activity_trades_cross_margin.csv"
    if cm_trades_path.exists():
        df = pd.read_csv(cm_trades_path)
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'Cross Margin'
        parsed = df['Symbol'].apply(parse_trade_symbol)
        df['Base_Asset'] = [p[0] for p in parsed]
        df['Quote_Asset'] = [p[1] for p in parsed]
        df['Base_Buy_Qty'] = df.apply(lambda r: r['Quantity'] if r['Side'] == 'BUY' else 0, axis=1)
        df['Base_Sell_Qty'] = df.apply(lambda r: r['Quantity'] if r['Side'] == 'SELL' else 0, axis=1)
        df['Quote_Spent'] = df.apply(lambda r: r['Quantity'] * r['Price'] if r['Side'] == 'BUY' else 0, axis=1)
        df['Quote_Received'] = df.apply(lambda r: r['Quantity'] * r['Price'] if r['Side'] == 'SELL' else 0, axis=1)
        raw_data['trades_cross_margin'] = df
        print(f"  [OK] Trades Cross Margin: {len(df)} rows")
    
    # Transfers
    transfers_path = raw_folder / "activity_transfers.csv"
    if transfers_path.exists():
        df = pd.read_csv(transfers_path)
        df['From_Account_Name'] = df['From'].astype(str).map(ACCOUNT_MAPPING).fillna('Unknown')
        df['To_Account_Name'] = df['To'].astype(str).map(ACCOUNT_MAPPING).fillna('Unknown')
        df['User_Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = df['Tran Type'].apply(lambda t: 'Cross Margin' if t == -60 else 'Spot')
        raw_data['transfers'] = df
        print(f"  [OK] Transfers: {len(df)} rows")
    
    # Deposits
    deposits_path = raw_folder / "activity_deposits_crypto.csv"
    if deposits_path.exists():
        df = pd.read_csv(deposits_path)
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'Spot'
        raw_data['deposits'] = df
        print(f"  [OK] Deposits: {len(df)} rows")
    
    # Withdrawals
    withdrawals_path = raw_folder / "activity_withdrawals_crypto.csv"
    if withdrawals_path.exists():
        df = pd.read_csv(withdrawals_path)
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'Spot'
        raw_data['withdrawals'] = df
        print(f"  [OK] Withdrawals: {len(df)} rows")
    
    # Funding Fees
    funding_path = raw_folder / "activity_funding_fees.csv"
    if funding_path.exists():
        df = pd.read_csv(funding_path)
        df['Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        df['Wallet_Type'] = 'UM Futures'
        raw_data['funding_fees'] = df
        print(f"  [OK] Funding Fees: {len(df)} rows")
    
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


def get_unique_rows(raw_data, month_str):
    """
    Get all unique Account × Asset × Wallet combinations from statements.
    """
    year, month = map(int, month_str.split('-'))
    first_day = datetime(year, month, 1)
    last_day = (first_day + timedelta(days=31)).replace(day=1) - timedelta(days=1)
    first_day_str = first_day.strftime('%Y%m%d')
    last_day_str = last_day.strftime('%Y%m%d')
    
    all_rows = set()
    
    for stmt_key in ['statements_spot', 'statements_um', 'statements_cross_margin']:
        if stmt_key not in raw_data:
            continue
        
        df = raw_data[stmt_key]
        date_col = [c for c in df.columns if 'date' in c.lower()][0]
        df['Date_Str'] = df[date_col].astype(str).str.replace('-', '')
        
        # Filter to just opening and closing dates
        period_df = df[(df['Date_Str'] == first_day_str) | (df['Date_Str'] == last_day_str)]
        
        for _, row in period_df.iterrows():
            account = row.get('Account_Name')
            asset = row.get('Asset')
            wallet = row.get('Wallet_Type')
            if pd.notna(account) and pd.notna(asset):
                all_rows.add((account, asset, wallet))
    
    return sorted(all_rows, key=lambda x: (x[0], x[1], x[2]))


def style_raw_tab(ws, df):
    """Apply light styling to raw data tabs."""
    for col_idx, col in enumerate(df.columns, 1):
        cell = ws.cell(row=1, column=col_idx)
        cell.fill = RAW_HEADER_FILL
        cell.font = Font(bold=True)
        cell.border = BORDER
    
    for col_idx in range(1, len(df.columns) + 1):
        ws.column_dimensions[get_column_letter(col_idx)].width = 15


def write_excel(month_str, raw_data, prices_df, output_path):
    """
    Write comprehensive Excel workbook with ALL FORMULAS.
    """
    print(f"[WRITE] Creating Excel workbook with formulas...")
    
    year, month = map(int, month_str.split('-'))
    som_date = datetime(year, month, 1)
    eom_date = (som_date + timedelta(days=31)).replace(day=1) - timedelta(days=1)
    som_str = som_date.strftime('%Y%m%d')
    eom_str = eom_date.strftime('%Y%m%d')
    eom_str_hyphen = eom_date.strftime('%Y-%m-%d')
    
    wb = Workbook()
    
    # Track column mappings for each raw tab
    col_maps = {}
    raw_tab_rows = {}
    
    # =========================================================================
    # RAW DATA TABS FIRST (so formulas can reference them)
    # =========================================================================
    
    # --- Raw_Statements_Spot ---
    if 'statements_spot' in raw_data:
        ws = wb.create_sheet("Raw_Stmt_Spot")
        df = raw_data['statements_spot']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        raw_tab_rows['Raw_Stmt_Spot'] = len(df) + 1
        # Map columns
        col_maps['Raw_Stmt_Spot'] = {col: get_column_letter(i+1) for i, col in enumerate(df.columns)}
        print(f"  Raw_Stmt_Spot columns: {col_maps['Raw_Stmt_Spot']}")
    
    # --- Raw_Statements_UM ---
    if 'statements_um' in raw_data:
        ws = wb.create_sheet("Raw_Stmt_UM")
        df = raw_data['statements_um']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        raw_tab_rows['Raw_Stmt_UM'] = len(df) + 1
        col_maps['Raw_Stmt_UM'] = {col: get_column_letter(i+1) for i, col in enumerate(df.columns)}
        print(f"  Raw_Stmt_UM columns: {col_maps['Raw_Stmt_UM']}")
    
    # --- Raw_Statements_CrossMargin ---
    if 'statements_cross_margin' in raw_data:
        ws = wb.create_sheet("Raw_Stmt_CM")
        df = raw_data['statements_cross_margin']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        raw_tab_rows['Raw_Stmt_CM'] = len(df) + 1
        col_maps['Raw_Stmt_CM'] = {col: get_column_letter(i+1) for i, col in enumerate(df.columns)}
        print(f"  Raw_Stmt_CM columns: {col_maps['Raw_Stmt_CM']}")
    
    # --- Raw_Trades_Spot ---
    if 'trades_spot' in raw_data:
        ws = wb.create_sheet("Raw_Trades_Spot")
        df = raw_data['trades_spot']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        raw_tab_rows['Raw_Trades_Spot'] = len(df) + 1
        col_maps['Raw_Trades_Spot'] = {col: get_column_letter(i+1) for i, col in enumerate(df.columns)}
        print(f"  Raw_Trades_Spot columns: {col_maps['Raw_Trades_Spot']}")
    
    # --- Raw_Trades_CM ---
    if 'trades_cross_margin' in raw_data:
        ws = wb.create_sheet("Raw_Trades_CM")
        df = raw_data['trades_cross_margin']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        raw_tab_rows['Raw_Trades_CM'] = len(df) + 1
        col_maps['Raw_Trades_CM'] = {col: get_column_letter(i+1) for i, col in enumerate(df.columns)}
        print(f"  Raw_Trades_CM columns: {col_maps['Raw_Trades_CM']}")
    
    # --- Raw_Transfers ---
    if 'transfers' in raw_data:
        ws = wb.create_sheet("Raw_Transfers")
        df = raw_data['transfers']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        raw_tab_rows['Raw_Transfers'] = len(df) + 1
        col_maps['Raw_Transfers'] = {col: get_column_letter(i+1) for i, col in enumerate(df.columns)}
        print(f"  Raw_Transfers columns: {col_maps['Raw_Transfers']}")
    
    # --- Raw_Deposits ---
    if 'deposits' in raw_data:
        ws = wb.create_sheet("Raw_Deposits")
        df = raw_data['deposits']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        raw_tab_rows['Raw_Deposits'] = len(df) + 1
        col_maps['Raw_Deposits'] = {col: get_column_letter(i+1) for i, col in enumerate(df.columns)}
        print(f"  Raw_Deposits columns: {col_maps['Raw_Deposits']}")
    
    # --- Raw_Withdrawals ---
    if 'withdrawals' in raw_data:
        ws = wb.create_sheet("Raw_Withdrawals")
        df = raw_data['withdrawals']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        raw_tab_rows['Raw_Withdrawals'] = len(df) + 1
        col_maps['Raw_Withdrawals'] = {col: get_column_letter(i+1) for i, col in enumerate(df.columns)}
        print(f"  Raw_Withdrawals columns: {col_maps['Raw_Withdrawals']}")
    
    # --- Raw_Funding ---
    if 'funding_fees' in raw_data:
        ws = wb.create_sheet("Raw_Funding")
        df = raw_data['funding_fees']
        for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
            for c_idx, value in enumerate(row, 1):
                ws.cell(row=r_idx, column=c_idx, value=value)
        style_raw_tab(ws, df)
        raw_tab_rows['Raw_Funding'] = len(df) + 1
        col_maps['Raw_Funding'] = {col: get_column_letter(i+1) for i, col in enumerate(df.columns)}
        print(f"  Raw_Funding columns: {col_maps['Raw_Funding']}")
    
    # --- Pricing_Data ---
    ws_price = wb.create_sheet("Pricing_Data")
    prices_export = prices_df.copy()
    prices_export['Date'] = prices_export['Date'].dt.strftime('%Y-%m-%d')
    for r_idx, row in enumerate(dataframe_to_rows(prices_export, index=False, header=True), 1):
        for c_idx, value in enumerate(row, 1):
            ws_price.cell(row=r_idx, column=c_idx, value=value)
    style_raw_tab(ws_price, prices_export)
    n_price = len(prices_export) + 1
    col_maps['Pricing_Data'] = {col: get_column_letter(i+1) for i, col in enumerate(prices_export.columns)}
    
    # =========================================================================
    # Get row counts and column letters
    # =========================================================================
    n_spot = raw_tab_rows.get('Raw_Stmt_Spot', 2)
    n_um = raw_tab_rows.get('Raw_Stmt_UM', 2)
    n_cm = raw_tab_rows.get('Raw_Stmt_CM', 2)
    n_trades_spot = raw_tab_rows.get('Raw_Trades_Spot', 2)
    n_trades_cm = raw_tab_rows.get('Raw_Trades_CM', 2)
    n_transfers = raw_tab_rows.get('Raw_Transfers', 2)
    n_deposits = raw_tab_rows.get('Raw_Deposits', 2)
    n_withdrawals = raw_tab_rows.get('Raw_Withdrawals', 2)
    n_funding = raw_tab_rows.get('Raw_Funding', 2)
    
    # =========================================================================
    # FULL_DETAIL TAB - ALL FORMULAS
    # =========================================================================
    
    ws_detail = wb.create_sheet("Full_Detail")
    
    detail_headers = ['Account_Name', 'Asset', 'Wallet_Type',
                      'Opening_Bal', 'Trades_Net', 'Funding_Net',
                      'Deposits', 'Withdrawals', 'Transfers_In', 'Transfers_Out',
                      'Total_Activity', 'Expected_Qty', 'Closing_Bal', 'Variance_Qty',
                      'Closing_Price', 'Variance_USD']
    
    for c_idx, header in enumerate(detail_headers, 1):
        cell = ws_detail.cell(row=1, column=c_idx, value=header)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.border = BORDER
    
    # Get unique rows from statements
    unique_rows = get_unique_rows(raw_data, month_str)
    print(f"  Unique Account×Asset×Wallet combinations: {len(unique_rows)}")
    
    # Build formulas for each row
    for r_idx, (account, asset, wallet) in enumerate(unique_rows, 2):
        row_num = r_idx
        
        # A: Account_Name (text)
        ws_detail.cell(row=row_num, column=1, value=account)
        
        # B: Asset (text)
        ws_detail.cell(row=row_num, column=2, value=asset)
        
        # C: Wallet_Type (text)
        ws_detail.cell(row=row_num, column=3, value=wallet)
        
        # D: Opening_Bal - SUMIFS from appropriate statement tab for SOM date
        if wallet == 'Spot' and 'Raw_Stmt_Spot' in col_maps:
            cm = col_maps['Raw_Stmt_Spot']
            date_col = cm.get('Date (UTC)', 'A')
            acct_col = cm.get('Account_Name', 'G')
            asset_col = cm.get('Asset', 'D')
            bal_col = cm.get('Total', 'E')
            opening_formula = f'=SUMIFS(Raw_Stmt_Spot!${bal_col}$2:${bal_col}${n_spot},Raw_Stmt_Spot!${acct_col}$2:${acct_col}${n_spot},A{row_num},Raw_Stmt_Spot!${asset_col}$2:${asset_col}${n_spot},B{row_num},Raw_Stmt_Spot!${date_col}$2:${date_col}${n_spot},{som_str})'
        elif wallet == 'UM Futures' and 'Raw_Stmt_UM' in col_maps:
            cm = col_maps['Raw_Stmt_UM']
            date_col = cm.get('Date', cm.get('Snapshot Date', 'A'))
            acct_col = cm.get('Account_Name', 'H')
            asset_col = cm.get('Asset', 'D')
            bal_col = cm.get('Margin balance', cm.get('Total', 'E'))
            opening_formula = f'=SUMIFS(Raw_Stmt_UM!${bal_col}$2:${bal_col}${n_um},Raw_Stmt_UM!${acct_col}$2:${acct_col}${n_um},A{row_num},Raw_Stmt_UM!${asset_col}$2:${asset_col}${n_um},B{row_num},Raw_Stmt_UM!${date_col}$2:${date_col}${n_um},{som_str})'
        elif wallet == 'Cross Margin' and 'Raw_Stmt_CM' in col_maps:
            cm = col_maps['Raw_Stmt_CM']
            date_col = cm.get('Date (UTC)', cm.get('Date', 'A'))
            acct_col = cm.get('Account_Name', 'G')
            asset_col = cm.get('Asset', 'D')
            bal_col = cm.get('Net', cm.get('Total', 'E'))
            opening_formula = f'=SUMIFS(Raw_Stmt_CM!${bal_col}$2:${bal_col}${n_cm},Raw_Stmt_CM!${acct_col}$2:${acct_col}${n_cm},A{row_num},Raw_Stmt_CM!${asset_col}$2:${asset_col}${n_cm},B{row_num},Raw_Stmt_CM!${date_col}$2:${date_col}${n_cm},{som_str})'
        else:
            opening_formula = '=0'
        ws_detail.cell(row=row_num, column=4, value=opening_formula)
        
        # E: Trades_Net - Buy minus Sell for base asset, OR Quote received minus spent
        # For Spot trades: Base_Buy_Qty - Base_Sell_Qty (if asset is base) + Quote_Received - Quote_Spent (if asset is quote)
        if wallet == 'Spot' and 'Raw_Trades_Spot' in col_maps:
            cm = col_maps['Raw_Trades_Spot']
            acct_col = cm.get('Account_Name', 'L')
            base_col = cm.get('Base_Asset', 'M')
            quote_col = cm.get('Quote_Asset', 'N')
            buy_col = cm.get('Base_Buy_Qty', 'O')
            sell_col = cm.get('Base_Sell_Qty', 'P')
            spent_col = cm.get('Quote_Spent', 'Q')
            rcvd_col = cm.get('Quote_Received', 'R')
            # Sum buy qty if base asset matches, minus sell qty if base asset matches
            # Plus quote received if quote asset matches, minus quote spent if quote asset matches
            trades_formula = (
                f'=SUMIFS(Raw_Trades_Spot!${buy_col}$2:${buy_col}${n_trades_spot},Raw_Trades_Spot!${acct_col}$2:${acct_col}${n_trades_spot},A{row_num},Raw_Trades_Spot!${base_col}$2:${base_col}${n_trades_spot},B{row_num})'
                f'-SUMIFS(Raw_Trades_Spot!${sell_col}$2:${sell_col}${n_trades_spot},Raw_Trades_Spot!${acct_col}$2:${acct_col}${n_trades_spot},A{row_num},Raw_Trades_Spot!${base_col}$2:${base_col}${n_trades_spot},B{row_num})'
                f'+SUMIFS(Raw_Trades_Spot!${rcvd_col}$2:${rcvd_col}${n_trades_spot},Raw_Trades_Spot!${acct_col}$2:${acct_col}${n_trades_spot},A{row_num},Raw_Trades_Spot!${quote_col}$2:${quote_col}${n_trades_spot},B{row_num})'
                f'-SUMIFS(Raw_Trades_Spot!${spent_col}$2:${spent_col}${n_trades_spot},Raw_Trades_Spot!${acct_col}$2:${acct_col}${n_trades_spot},A{row_num},Raw_Trades_Spot!${quote_col}$2:${quote_col}${n_trades_spot},B{row_num})'
            )
        elif wallet == 'Cross Margin' and 'Raw_Trades_CM' in col_maps:
            cm = col_maps['Raw_Trades_CM']
            acct_col = cm.get('Account_Name', 'L')
            base_col = cm.get('Base_Asset', 'M')
            quote_col = cm.get('Quote_Asset', 'N')
            buy_col = cm.get('Base_Buy_Qty', 'O')
            sell_col = cm.get('Base_Sell_Qty', 'P')
            spent_col = cm.get('Quote_Spent', 'Q')
            rcvd_col = cm.get('Quote_Received', 'R')
            trades_formula = (
                f'=SUMIFS(Raw_Trades_CM!${buy_col}$2:${buy_col}${n_trades_cm},Raw_Trades_CM!${acct_col}$2:${acct_col}${n_trades_cm},A{row_num},Raw_Trades_CM!${base_col}$2:${base_col}${n_trades_cm},B{row_num})'
                f'-SUMIFS(Raw_Trades_CM!${sell_col}$2:${sell_col}${n_trades_cm},Raw_Trades_CM!${acct_col}$2:${acct_col}${n_trades_cm},A{row_num},Raw_Trades_CM!${base_col}$2:${base_col}${n_trades_cm},B{row_num})'
                f'+SUMIFS(Raw_Trades_CM!${rcvd_col}$2:${rcvd_col}${n_trades_cm},Raw_Trades_CM!${acct_col}$2:${acct_col}${n_trades_cm},A{row_num},Raw_Trades_CM!${quote_col}$2:${quote_col}${n_trades_cm},B{row_num})'
                f'-SUMIFS(Raw_Trades_CM!${spent_col}$2:${spent_col}${n_trades_cm},Raw_Trades_CM!${acct_col}$2:${acct_col}${n_trades_cm},A{row_num},Raw_Trades_CM!${quote_col}$2:${quote_col}${n_trades_cm},B{row_num})'
            )
        else:
            trades_formula = '=0'
        ws_detail.cell(row=row_num, column=5, value=trades_formula)
        
        # F: Funding_Net - from Raw_Funding
        if wallet == 'UM Futures' and 'Raw_Funding' in col_maps:
            cm = col_maps['Raw_Funding']
            acct_col = cm.get('Account_Name', 'I')
            asset_col = cm.get('Asset', 'D')
            fee_col = cm.get('Funding Fee', 'H')
            funding_formula = f'=SUMIFS(Raw_Funding!${fee_col}$2:${fee_col}${n_funding},Raw_Funding!${acct_col}$2:${acct_col}${n_funding},A{row_num},Raw_Funding!${asset_col}$2:${asset_col}${n_funding},B{row_num})'
        else:
            funding_formula = '=0'
        ws_detail.cell(row=row_num, column=6, value=funding_formula)
        
        # G: Deposits - from Raw_Deposits (Spot only)
        if wallet == 'Spot' and 'Raw_Deposits' in col_maps:
            cm = col_maps['Raw_Deposits']
            acct_col = cm.get('Account_Name', 'N')
            asset_col = cm.get('Asset', 'E')
            amt_col = cm.get('Transfer Amount', 'G')
            deposits_formula = f'=SUMIFS(Raw_Deposits!${amt_col}$2:${amt_col}${n_deposits},Raw_Deposits!${acct_col}$2:${acct_col}${n_deposits},A{row_num},Raw_Deposits!${asset_col}$2:${asset_col}${n_deposits},B{row_num})'
        else:
            deposits_formula = '=0'
        ws_detail.cell(row=row_num, column=7, value=deposits_formula)
        
        # H: Withdrawals - from Raw_Withdrawals (Spot only)
        if wallet == 'Spot' and 'Raw_Withdrawals' in col_maps:
            cm = col_maps['Raw_Withdrawals']
            acct_col = cm.get('Account_Name', 'M')
            asset_col = cm.get('Asset', 'E')
            amt_col = cm.get('Withdraw Amount', 'F')
            withdrawals_formula = f'=SUMIFS(Raw_Withdrawals!${amt_col}$2:${amt_col}${n_withdrawals},Raw_Withdrawals!${acct_col}$2:${acct_col}${n_withdrawals},A{row_num},Raw_Withdrawals!${asset_col}$2:${asset_col}${n_withdrawals},B{row_num})'
        else:
            withdrawals_formula = '=0'
        ws_detail.cell(row=row_num, column=8, value=withdrawals_formula)
        
        # I: Transfers_In - from Raw_Transfers where To_Account_Name matches
        if 'Raw_Transfers' in col_maps:
            cm = col_maps['Raw_Transfers']
            to_col = cm.get('To_Account_Name', 'L')
            coin_col = cm.get('Coin', 'E')
            amt_col = cm.get('Amount', 'F')
            wallet_col = cm.get('Wallet_Type', 'M')
            transfers_in_formula = f'=SUMIFS(Raw_Transfers!${amt_col}$2:${amt_col}${n_transfers},Raw_Transfers!${to_col}$2:${to_col}${n_transfers},A{row_num},Raw_Transfers!${coin_col}$2:${coin_col}${n_transfers},B{row_num},Raw_Transfers!${wallet_col}$2:${wallet_col}${n_transfers},C{row_num})'
        else:
            transfers_in_formula = '=0'
        ws_detail.cell(row=row_num, column=9, value=transfers_in_formula)
        
        # J: Transfers_Out - from Raw_Transfers where From_Account_Name matches
        if 'Raw_Transfers' in col_maps:
            cm = col_maps['Raw_Transfers']
            from_col = cm.get('From_Account_Name', 'K')
            coin_col = cm.get('Coin', 'E')
            amt_col = cm.get('Amount', 'F')
            wallet_col = cm.get('Wallet_Type', 'M')
            transfers_out_formula = f'=SUMIFS(Raw_Transfers!${amt_col}$2:${amt_col}${n_transfers},Raw_Transfers!${from_col}$2:${from_col}${n_transfers},A{row_num},Raw_Transfers!${coin_col}$2:${coin_col}${n_transfers},B{row_num},Raw_Transfers!${wallet_col}$2:${wallet_col}${n_transfers},C{row_num})'
        else:
            transfers_out_formula = '=0'
        ws_detail.cell(row=row_num, column=10, value=transfers_out_formula)
        
        # K: Total_Activity = Trades + Funding + Deposits - Withdrawals + Transfers_In - Transfers_Out
        total_activity_formula = f'=E{row_num}+F{row_num}+G{row_num}-H{row_num}+I{row_num}-J{row_num}'
        ws_detail.cell(row=row_num, column=11, value=total_activity_formula)
        
        # L: Expected_Qty = Opening + Total_Activity
        expected_formula = f'=D{row_num}+K{row_num}'
        ws_detail.cell(row=row_num, column=12, value=expected_formula)
        
        # M: Closing_Bal - SUMIFS from appropriate statement tab for EOM date
        if wallet == 'Spot' and 'Raw_Stmt_Spot' in col_maps:
            cm = col_maps['Raw_Stmt_Spot']
            date_col = cm.get('Date (UTC)', 'A')
            acct_col = cm.get('Account_Name', 'G')
            asset_col = cm.get('Asset', 'D')
            bal_col = cm.get('Total', 'E')
            closing_formula = f'=SUMIFS(Raw_Stmt_Spot!${bal_col}$2:${bal_col}${n_spot},Raw_Stmt_Spot!${acct_col}$2:${acct_col}${n_spot},A{row_num},Raw_Stmt_Spot!${asset_col}$2:${asset_col}${n_spot},B{row_num},Raw_Stmt_Spot!${date_col}$2:${date_col}${n_spot},{eom_str})'
        elif wallet == 'UM Futures' and 'Raw_Stmt_UM' in col_maps:
            cm = col_maps['Raw_Stmt_UM']
            date_col = cm.get('Date', cm.get('Snapshot Date', 'A'))
            acct_col = cm.get('Account_Name', 'H')
            asset_col = cm.get('Asset', 'D')
            bal_col = cm.get('Margin balance', cm.get('Total', 'E'))
            closing_formula = f'=SUMIFS(Raw_Stmt_UM!${bal_col}$2:${bal_col}${n_um},Raw_Stmt_UM!${acct_col}$2:${acct_col}${n_um},A{row_num},Raw_Stmt_UM!${asset_col}$2:${asset_col}${n_um},B{row_num},Raw_Stmt_UM!${date_col}$2:${date_col}${n_um},{eom_str})'
        elif wallet == 'Cross Margin' and 'Raw_Stmt_CM' in col_maps:
            cm = col_maps['Raw_Stmt_CM']
            date_col = cm.get('Date (UTC)', cm.get('Date', 'A'))
            acct_col = cm.get('Account_Name', 'G')
            asset_col = cm.get('Asset', 'D')
            bal_col = cm.get('Net', cm.get('Total', 'E'))
            closing_formula = f'=SUMIFS(Raw_Stmt_CM!${bal_col}$2:${bal_col}${n_cm},Raw_Stmt_CM!${acct_col}$2:${acct_col}${n_cm},A{row_num},Raw_Stmt_CM!${asset_col}$2:${asset_col}${n_cm},B{row_num},Raw_Stmt_CM!${date_col}$2:${date_col}${n_cm},{eom_str})'
        else:
            closing_formula = '=0'
        ws_detail.cell(row=row_num, column=13, value=closing_formula)
        
        # N: Variance_Qty = Closing - Expected
        variance_formula = f'=M{row_num}-L{row_num}'
        ws_detail.cell(row=row_num, column=14, value=variance_formula)
        
        # O: Closing_Price - from Pricing_Data
        price_formula = f'=IFERROR(SUMIFS(Pricing_Data!$C$2:$C${n_price},Pricing_Data!$A$2:$A${n_price},"{eom_str_hyphen}",Pricing_Data!$B$2:$B${n_price},B{row_num}),IF(OR(B{row_num}="USDT",B{row_num}="USDC",B{row_num}="BUSD",B{row_num}="FDUSD"),1,0))'
        ws_detail.cell(row=row_num, column=15, value=price_formula)
        
        # P: Variance_USD = Variance × Price
        variance_usd_formula = f'=N{row_num}*O{row_num}'
        ws_detail.cell(row=row_num, column=16, value=variance_usd_formula)
    
    n_detail = len(unique_rows) + 1
    
    # Format Full_Detail
    for row_idx in range(2, n_detail + 1):
        for col_idx in range(1, len(detail_headers) + 1):
            cell = ws_detail.cell(row=row_idx, column=col_idx)
            cell.border = BORDER
            if col_idx >= 4:
                if col_idx == 15:
                    cell.number_format = '#,##0.00'
                elif col_idx == 16:
                    cell.number_format = '"$"#,##0.00'
                else:
                    cell.number_format = '#,##0.000000'
    
    for col_idx in range(1, len(detail_headers) + 1):
        ws_detail.column_dimensions[get_column_letter(col_idx)].width = 15
    ws_detail.column_dimensions['A'].width = 30
    
    # =========================================================================
    # CONDENSED TAB - SUMIFS referencing Full_Detail
    # =========================================================================
    
    ws_cond = wb.create_sheet("Condensed")
    
    cond_headers = ['Account_Name', 'Asset',
                    'Opening_Bal', 'Trades_Net', 'Funding_Net',
                    'Deposits', 'Withdrawals', 'Transfers_In', 'Transfers_Out',
                    'Total_Activity', 'Expected_Qty', 'Closing_Bal', 'Variance_Qty',
                    'Closing_Price', 'Variance_USD']
    
    for c_idx, header in enumerate(cond_headers, 1):
        cell = ws_cond.cell(row=1, column=c_idx, value=header)
        cell.fill = CONDENSED_HEADER_FILL
        cell.font = HEADER_FONT
        cell.border = BORDER
    
    # Get unique Account × Asset combinations
    condensed_keys = list(set((r[0], r[1]) for r in unique_rows))
    condensed_keys.sort(key=lambda x: (x[0], x[1]))
    
    for r_idx, (account, asset) in enumerate(condensed_keys, 2):
        row_num = r_idx
        
        ws_cond.cell(row=row_num, column=1, value=account)
        ws_cond.cell(row=row_num, column=2, value=asset)
        
        # C-L: SUMIFS from Full_Detail
        ws_cond.cell(row=row_num, column=3,
            value=f'=SUMIFS(Full_Detail!$D$2:$D${n_detail},Full_Detail!$A$2:$A${n_detail},A{row_num},Full_Detail!$B$2:$B${n_detail},B{row_num})')
        ws_cond.cell(row=row_num, column=4,
            value=f'=SUMIFS(Full_Detail!$E$2:$E${n_detail},Full_Detail!$A$2:$A${n_detail},A{row_num},Full_Detail!$B$2:$B${n_detail},B{row_num})')
        ws_cond.cell(row=row_num, column=5,
            value=f'=SUMIFS(Full_Detail!$F$2:$F${n_detail},Full_Detail!$A$2:$A${n_detail},A{row_num},Full_Detail!$B$2:$B${n_detail},B{row_num})')
        ws_cond.cell(row=row_num, column=6,
            value=f'=SUMIFS(Full_Detail!$G$2:$G${n_detail},Full_Detail!$A$2:$A${n_detail},A{row_num},Full_Detail!$B$2:$B${n_detail},B{row_num})')
        ws_cond.cell(row=row_num, column=7,
            value=f'=SUMIFS(Full_Detail!$H$2:$H${n_detail},Full_Detail!$A$2:$A${n_detail},A{row_num},Full_Detail!$B$2:$B${n_detail},B{row_num})')
        ws_cond.cell(row=row_num, column=8,
            value=f'=SUMIFS(Full_Detail!$I$2:$I${n_detail},Full_Detail!$A$2:$A${n_detail},A{row_num},Full_Detail!$B$2:$B${n_detail},B{row_num})')
        ws_cond.cell(row=row_num, column=9,
            value=f'=SUMIFS(Full_Detail!$J$2:$J${n_detail},Full_Detail!$A$2:$A${n_detail},A{row_num},Full_Detail!$B$2:$B${n_detail},B{row_num})')
        
        # Total Activity = recalculate from components
        ws_cond.cell(row=row_num, column=10,
            value=f'=D{row_num}+E{row_num}+F{row_num}-G{row_num}+H{row_num}-I{row_num}')
        
        # Expected = Opening + Total_Activity
        ws_cond.cell(row=row_num, column=11,
            value=f'=C{row_num}+J{row_num}')
        
        # Closing = SUM from Full_Detail
        ws_cond.cell(row=row_num, column=12,
            value=f'=SUMIFS(Full_Detail!$M$2:$M${n_detail},Full_Detail!$A$2:$A${n_detail},A{row_num},Full_Detail!$B$2:$B${n_detail},B{row_num})')
        
        # Variance = Closing - Expected
        ws_cond.cell(row=row_num, column=13,
            value=f'=L{row_num}-K{row_num}')
        
        # Price
        ws_cond.cell(row=row_num, column=14,
            value=f'=IFERROR(SUMIFS(Pricing_Data!$C$2:$C${n_price},Pricing_Data!$A$2:$A${n_price},"{eom_str_hyphen}",Pricing_Data!$B$2:$B${n_price},B{row_num}),IF(OR(B{row_num}="USDT",B{row_num}="USDC",B{row_num}="BUSD",B{row_num}="FDUSD"),1,0))')
        
        # Variance_USD
        ws_cond.cell(row=row_num, column=15,
            value=f'=M{row_num}*N{row_num}')
    
    n_cond = len(condensed_keys) + 1
    
    # Format Condensed
    for row_idx in range(2, n_cond + 1):
        for col_idx in range(1, len(cond_headers) + 1):
            cell = ws_cond.cell(row=row_idx, column=col_idx)
            cell.border = BORDER
            if col_idx >= 3:
                if col_idx == 14:
                    cell.number_format = '#,##0.00'
                elif col_idx == 15:
                    cell.number_format = '"$"#,##0.00'
                else:
                    cell.number_format = '#,##0.000000'
    
    for col_idx in range(1, len(cond_headers) + 1):
        ws_cond.column_dimensions[get_column_letter(col_idx)].width = 15
    ws_cond.column_dimensions['A'].width = 30
    
    # =========================================================================
    # Reorder tabs
    # =========================================================================
    if 'Sheet' in wb.sheetnames:
        del wb['Sheet']
    
    tab_order = ['Condensed', 'Full_Detail']
    raw_tabs = [s for s in wb.sheetnames if s.startswith('Raw_')]
    tab_order.extend(sorted(raw_tabs))
    tab_order.append('Pricing_Data')
    
    final_order = [wb[t] for t in tab_order if t in wb.sheetnames]
    wb._sheets = final_order
    
    wb.save(output_path)
    print(f"[OUTPUT] Saved: {output_path}")
    
    return n_detail, n_cond


def main():
    parser = argparse.ArgumentParser(description="Build Quantity Walk v7 - Fully Formulaic")
    parser.add_argument("--month", required=True, help="Month in YYYY-MM format")
    args = parser.parse_args()
    
    month_str = args.month
    
    print("=" * 80)
    print(f"  QUANTITY WALK v7: {month_str}")
    print(f"  FULLY FORMULAIC - All cells reference raw data")
    print("=" * 80)
    
    print("\n[LOAD] Loading raw files...")
    raw_data = load_raw_files(month_str)
    
    prices_df = load_prices(month_str)
    print(f"  Prices: {len(prices_df)} rows")
    
    output_path = get_month_path(month_str) / f"Binance_Quantity_Walk_{month_str.replace('-','')}_v7.xlsx"
    write_excel(month_str, raw_data, prices_df, output_path)
    
    print("\n[DONE] Open in Excel/Google Sheets to see calculated values.")


if __name__ == "__main__":
    main()
