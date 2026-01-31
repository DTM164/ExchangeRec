"""
Binance Quantity Walk Generator

Generates a balance reconciliation report for a given month, verifying that:
Opening Balance + All Activity = Closing Balance

For each account and asset, tracks:
- Opening/Closing balances (from Account Statements)
- Realized P&L (from Trading Reports)
- Funding fees (from Funding Fee Reports)
- Trading fees (from Trading Reports)
- Internal transfers in/out (from Transfer Reports)
- External deposits (from Deposit Reports)
- External withdrawals (from Withdrawal Reports)
- Auto-conversions (from Transaction Records)
- Distributions (from Transaction Records)

Usage:
    python generate_quantity_walk.py --month 2025-01

Author: XBTO AI Assistant
Date: 2025-01-22
"""

import pandas as pd
import numpy as np
import os
import argparse
from datetime import datetime, timedelta
from openpyxl import Workbook
from openpyxl.styles import Font, Border, Side, Alignment, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.utils.dataframe import dataframe_to_rows

# Configuration
BASE_PATH = r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025'
RAW_FILES = os.path.join(BASE_PATH, 'Raw Files')

# Account mappings (UID -> Name)
ACCOUNT_MAPPINGS = {
    35343395: 'Main',
    40795201: 'Main USD Sub',
    827604674: 'Link Rewards',
    840541806: 'OTC',
    907085415: 'HFT hedge Account',
    912184433: 'Strategy 2',
    942106028: 'Strategy 3',
    948551508: 'Strategy 3 USD Sub',
    950288990: 'Strategy 3 BTC Sub',
    962699097: 'Strategy 4 BTC Sub',
    969344492: 'Strategy 4',
    1017364010: 'Strategy 1',
    1023460964: 'DMM',
    1089181156: 'Solana DMM',
    1096823677: 'Solana DMM USD Sub',
}

# File paths
PATHS = {
    'spot_statement': os.path.join(RAW_FILES, 'Account Statements', 'Account_Statement_Spot_20200101-20260120', 'statement_spot_20200101_20260120_1.csv'),
    'um_statement': os.path.join(RAW_FILES, 'Account Statements', 'Account_Statement_UM_Asset_20200101-20260120', 'statement_umasset_20200101_20260120_1.csv'),
    'funding_statement': os.path.join(RAW_FILES, 'Account Statements', 'Account_Statement_Funding_20200101-20260120', 'statement_funding_20200101_20260120_1.csv'),
    'spot_trading': os.path.join(RAW_FILES, 'Trading Reports', 'Trading_Report_Spot_20200101-20260120', 'Trading_Report_Spot_Combined_20230313-20260113.csv'),
    'um_trading': os.path.join(RAW_FILES, 'Trading Reports', 'Trading_Report_UM_Futures_20200101-20260120', '69d67dea-f72c-11f0-959f-0a8dd44a981d-1.csv'),
    'transfers': os.path.join(RAW_FILES, 'Transfer Reports', 'Transfer_Report_All_20200101-20260120', '5e0d014c-f712-11f0-af3e-0e3291b69067-1.csv'),
    'deposits': os.path.join(RAW_FILES, 'Deposit Reports', 'Deposit_Report_Crypto_20200101-20260120', 'c7a0acf2-f713-11f0-89d6-0a8dd44a981d-1.csv'),
    'withdrawals': os.path.join(RAW_FILES, 'Withdrawal Reports', 'Withdraw_Crypto_20200101-20260122', 'ecef1e16-f7a5-11f0-a1d4-06a0ac25cdaf-1.csv'),
    'funding_fees': os.path.join(RAW_FILES, 'Funding Fee Reports', 'Funding_Fee_All_20200101-20260120', '4ebffdc0-f735-11f0-969e-0e3291b69067-1.csv'),
    'auto_convert': r'C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Binance\data\raw\transaction_records\auto_convert\960b82f2-f736-11f0-81b3-0a8dd44a981d-0.csv',
    'distribution': r'C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Binance\data\raw\transaction_records\distribution\702eb130-f736-11f0-aa8b-0e3291b69067-1.csv',
}


def get_account_name(uid):
    """Get account name from UID."""
    return ACCOUNT_MAPPINGS.get(uid, f'Unknown ({uid})')


def load_account_statements():
    """Load all account statement files."""
    statements = {}
    
    # Spot statement
    if os.path.exists(PATHS['spot_statement']):
        df = pd.read_csv(PATHS['spot_statement'])
        df['Date'] = pd.to_datetime(df['Date (UTC)'], format='%Y%m%d')
        statements['spot'] = df
    
    # UM Asset statement
    if os.path.exists(PATHS['um_statement']):
        df = pd.read_csv(PATHS['um_statement'])
        df['Date'] = pd.to_datetime(df['Date (UTC)'], format='%Y%m%d')
        statements['um'] = df
    
    # Funding statement
    if os.path.exists(PATHS['funding_statement']):
        df = pd.read_csv(PATHS['funding_statement'])
        df['Date'] = pd.to_datetime(df['Date (UTC)'], format='%Y%m%d')
        statements['funding'] = df
    
    return statements


def get_balances_for_month(statements, month_start, month_end):
    """
    Get opening and closing balances for a given month.
    
    Opening balance = balance on last day of previous month (or earliest available)
    Closing balance = balance on last day of current month (or latest available)
    """
    prev_month_end = month_start - timedelta(days=1)
    
    balances = {}
    
    for stmt_type, df in statements.items():
        # Get balances around month boundaries
        # Opening: Use previous month end date or earliest date in month
        df_prev = df[df['Date'] == prev_month_end]
        df_month = df[(df['Date'] >= month_start) & (df['Date'] <= month_end)]
        
        # If no previous month data, use first day of month as opening
        if len(df_prev) == 0 and len(df_month) > 0:
            first_date = df_month['Date'].min()
            df_prev = df[df['Date'] == first_date]
        
        # Closing: Use last day of month
        if len(df_month) > 0:
            last_date = df_month['Date'].max()
            df_close = df[df['Date'] == last_date]
        else:
            df_close = pd.DataFrame()
        
        # Process balances
        for _, row in df_prev.iterrows():
            uid = row['User ID']
            asset = row['Asset']
            key = (uid, asset, stmt_type)
            if key not in balances:
                balances[key] = {'opening': 0, 'closing': 0}
            balances[key]['opening'] = row['Total']
        
        for _, row in df_close.iterrows():
            uid = row['User ID']
            asset = row['Asset']
            key = (uid, asset, stmt_type)
            if key not in balances:
                balances[key] = {'opening': 0, 'closing': 0}
            balances[key]['closing'] = row['Total']
    
    return balances


def load_activity_data(month_start, month_end):
    """Load all activity data for the month."""
    activity = {}
    
    # Spot trades
    if os.path.exists(PATHS['spot_trading']):
        df = pd.read_csv(PATHS['spot_trading'])
        df['Insert Time'] = pd.to_datetime(df['Insert Time'])
        df = df[(df['Insert Time'] >= month_start) & (df['Insert Time'] <= month_end)]
        activity['spot_trades'] = df
    
    # UM Futures trades
    if os.path.exists(PATHS['um_trading']):
        df = pd.read_csv(PATHS['um_trading'])
        df['Insert Time'] = pd.to_datetime(df['Insert Time'])
        df = df[(df['Insert Time'] >= month_start) & (df['Insert Time'] <= month_end)]
        activity['um_trades'] = df
    
    # Transfers
    if os.path.exists(PATHS['transfers']):
        df = pd.read_csv(PATHS['transfers'])
        df['Tran Time'] = pd.to_datetime(df['Tran Time'])
        df = df[(df['Tran Time'] >= month_start) & (df['Tran Time'] <= month_end)]
        df = df[df['Status'].isin(['Success', 'SUCCESS'])]  # Only successful transfers
        activity['transfers'] = df
    
    # Deposits
    if os.path.exists(PATHS['deposits']):
        df = pd.read_csv(PATHS['deposits'])
        df['Trans Time'] = pd.to_datetime(df['Trans Time'])
        df = df[(df['Trans Time'] >= month_start) & (df['Trans Time'] <= month_end)]
        df = df[df['Status'] == 1]  # Successful deposits
        activity['deposits'] = df
    
    # Withdrawals
    if os.path.exists(PATHS['withdrawals']):
        df = pd.read_csv(PATHS['withdrawals'])
        df['Trans Time'] = pd.to_datetime(df['Trans Time'])
        df = df[(df['Trans Time'] >= month_start) & (df['Trans Time'] <= month_end)]
        activity['withdrawals'] = df
    
    # Funding fees
    if os.path.exists(PATHS['funding_fees']):
        df = pd.read_csv(PATHS['funding_fees'])
        df['Datetime'] = pd.to_datetime(df['Datetime'])
        df = df[(df['Datetime'] >= month_start) & (df['Datetime'] <= month_end)]
        activity['funding_fees'] = df
    
    # Auto-convert
    if os.path.exists(PATHS['auto_convert']):
        df = pd.read_csv(PATHS['auto_convert'])
        if len(df) > 0 and 'Time' in df.columns:
            df['Time'] = pd.to_datetime(df['Time'])
            df = df[(df['Time'] >= month_start) & (df['Time'] <= month_end)]
            activity['auto_convert'] = df
    
    # Distribution
    if os.path.exists(PATHS['distribution']):
        df = pd.read_csv(PATHS['distribution'])
        if len(df) > 0:
            df['Time(UTC)'] = pd.to_datetime(df['Time(UTC)'])
            df = df[(df['Time(UTC)'] >= month_start) & (df['Time(UTC)'] <= month_end)]
            activity['distribution'] = df
    
    return activity


def calculate_activity_by_account_asset(activity, all_accounts):
    """
    Calculate activity totals by account and asset.
    Returns a dict: {(uid, asset): {activity_type: amount}}
    """
    results = {}
    
    def ensure_key(uid, asset):
        key = (uid, asset)
        if key not in results:
            results[key] = {
                'spot_pnl': 0,
                'spot_fees': 0,
                'um_pnl': 0,
                'um_fees': 0,
                'funding': 0,
                'transfers_in': 0,
                'transfers_out': 0,
                'deposits': 0,
                'withdrawals': 0,
                'auto_convert_in': 0,
                'auto_convert_out': 0,
                'distribution': 0,
            }
        return key
    
    # Process spot trades
    if 'spot_trades' in activity:
        df = activity['spot_trades']
        for uid in df['User ID'].unique():
            df_uid = df[df['User ID'] == uid]
            for _, trade in df_uid.iterrows():
                symbol = trade['Symbol']
                side = trade['Side']
                qty = trade['Quantity']
                price = trade['Price']
                fee = trade['Fee']
                fee_asset = trade['Commission Asset']  # Correct column name
                
                # Extract base and quote assets
                # Common patterns: BTCUSDT, ETHUSDC, etc.
                base_asset = None
                quote_asset = None
                for quote in ['USDT', 'USDC', 'BUSD', 'BTC', 'ETH', 'BNB']:
                    if symbol.endswith(quote):
                        base_asset = symbol[:-len(quote)]
                        quote_asset = quote
                        break
                
                if base_asset and quote_asset:
                    if side == 'BUY':
                        # Buy: +base, -quote
                        ensure_key(uid, base_asset)
                        results[(uid, base_asset)]['spot_pnl'] += qty
                        ensure_key(uid, quote_asset)
                        results[(uid, quote_asset)]['spot_pnl'] -= qty * price
                    else:  # SELL
                        # Sell: -base, +quote
                        ensure_key(uid, base_asset)
                        results[(uid, base_asset)]['spot_pnl'] -= qty
                        ensure_key(uid, quote_asset)
                        results[(uid, quote_asset)]['spot_pnl'] += qty * price
                    
                    # Fees
                    ensure_key(uid, fee_asset)
                    results[(uid, fee_asset)]['spot_fees'] -= abs(fee)  # Fees are always negative impact
    
    # Process UM Futures trades - Fees are in USDT (Commission Asset column)
    # Note: UM Futures trading report does not have Realized Profit column
    # P&L is realized through position changes, which is tracked via funding/position statements
    # Here we only track trading fees
    if 'um_trades' in activity:
        df = activity['um_trades']
        for uid in df['User ID'].unique():
            df_uid = df[df['User ID'] == uid]
            # Fee column - negative values are rebates (maker), positive are costs (taker)
            # For quantity walk, we track the actual fee impact on balance
            if 'Fee' in df_uid.columns:
                total_fees = df_uid['Fee'].sum()  # Can be negative (rebates) or positive (costs)
                fee_asset = df_uid['Commission Asset'].iloc[0] if len(df_uid) > 0 else 'USDT'
                ensure_key(uid, fee_asset)
                results[(uid, fee_asset)]['um_fees'] += total_fees  # Add as-is (negative = rebate = gain)
    
    # Process funding fees
    # Column is 'Funding Fee' (positive = received, negative = paid)
    if 'funding_fees' in activity:
        df = activity['funding_fees']
        for uid in df['User ID'].unique():
            df_uid = df[df['User ID'] == uid]
            if 'Funding Fee' in df_uid.columns:
                # Group by Asset (the margin asset, typically USDT)
                for asset in df_uid['Asset'].unique():
                    asset_df = df_uid[df_uid['Asset'] == asset]
                    total_funding = asset_df['Funding Fee'].sum()
                    ensure_key(uid, asset)
                    results[(uid, asset)]['funding'] += total_funding
    
    # Process transfers
    if 'transfers' in activity:
        df = activity['transfers']
        for _, transfer in df.iterrows():
            from_uid = transfer['From']
            to_uid = transfer['To']
            coin = transfer['Coin']
            amount = transfer['Amount']
            
            # Transfer out from source
            if from_uid in all_accounts:
                ensure_key(from_uid, coin)
                results[(from_uid, coin)]['transfers_out'] -= amount
            
            # Transfer in to destination
            if to_uid in all_accounts:
                ensure_key(to_uid, coin)
                results[(to_uid, coin)]['transfers_in'] += amount
    
    # Process deposits (external -> account)
    if 'deposits' in activity:
        df = activity['deposits']
        for _, deposit in df.iterrows():
            uid = deposit['User ID']
            asset = deposit['Asset']
            amount = deposit['Transfer Amount']
            ensure_key(uid, asset)
            results[(uid, asset)]['deposits'] += amount
    
    # Process withdrawals (account -> external)
    if 'withdrawals' in activity:
        df = activity['withdrawals']
        for _, withdrawal in df.iterrows():
            uid = withdrawal['User ID']
            asset = withdrawal['Asset']
            amount = withdrawal['Withdraw Amount']
            ensure_key(uid, asset)
            results[(uid, asset)]['withdrawals'] -= amount
    
    # Process auto-convert
    # Columns: 'Deduction Crypto', 'Receive Crypto' (format: "AMOUNT ASSET")
    if 'auto_convert' in activity:
        df = activity['auto_convert']
        for _, convert in df.iterrows():
            uid = convert['User ID']
            
            # Parse 'Deduction Crypto' (e.g., "100 USDT")
            deduction = str(convert.get('Deduction Crypto', ''))
            if deduction and deduction != 'nan':
                parts = deduction.split()
                if len(parts) >= 2:
                    from_amount = float(parts[0])
                    from_asset = parts[1]
                    ensure_key(uid, from_asset)
                    results[(uid, from_asset)]['auto_convert_out'] -= from_amount
            
            # Parse 'Receive Crypto' (e.g., "0.01 BTC")
            receive = str(convert.get('Receive Crypto', ''))
            if receive and receive != 'nan':
                parts = receive.split()
                if len(parts) >= 2:
                    to_amount = float(parts[0])
                    to_asset = parts[1]
                    ensure_key(uid, to_asset)
                    results[(uid, to_asset)]['auto_convert_in'] += to_amount
    
    # Process distributions
    # Columns: 'Coin', 'Amount'
    if 'distribution' in activity:
        df = activity['distribution']
        for _, dist in df.iterrows():
            uid = dist['User ID']
            asset = dist['Coin']  # Column is 'Coin' not 'Asset'
            amount = dist['Amount']
            ensure_key(uid, asset)
            results[(uid, asset)]['distribution'] += amount
    
    return results


def build_quantity_walk(month_str):
    """
    Build the quantity walk for a given month.
    
    Args:
        month_str: Month in format 'YYYY-MM' (e.g., '2025-01')
    
    Returns:
        DataFrame with quantity walk data
    """
    # Parse month
    year, month = map(int, month_str.split('-'))
    month_start = pd.Timestamp(year=year, month=month, day=1)
    if month == 12:
        month_end = pd.Timestamp(year=year+1, month=1, day=1) - timedelta(days=1)
    else:
        month_end = pd.Timestamp(year=year, month=month+1, day=1) - timedelta(days=1)
    month_end = month_end.replace(hour=23, minute=59, second=59)
    
    print(f"Building Quantity Walk for {month_str}")
    print(f"  Period: {month_start.date()} to {month_end.date()}")
    print()
    
    # Load data
    print("Loading account statements...")
    statements = load_account_statements()
    
    print("Getting opening and closing balances...")
    balances = get_balances_for_month(statements, month_start, month_end)
    
    print("Loading activity data...")
    activity = load_activity_data(month_start, month_end)
    
    # Get all unique accounts from statements
    all_accounts = set()
    for stmt in statements.values():
        all_accounts.update(stmt['User ID'].unique())
    
    print("Calculating activity by account and asset...")
    activity_by_acct = calculate_activity_by_account_asset(activity, all_accounts)
    
    # Build the quantity walk DataFrame
    rows = []
    
    # Get all unique (account, asset) combinations
    all_keys = set()
    for key in balances.keys():
        uid, asset, stmt_type = key
        all_keys.add((uid, asset))
    for key in activity_by_acct.keys():
        all_keys.add(key)
    
    for uid, asset in sorted(all_keys, key=lambda x: (get_account_name(x[0]), x[1])):
        # Get balances (aggregate across statement types)
        opening = 0
        closing = 0
        for stmt_type in ['spot', 'um', 'funding']:
            key = (uid, asset, stmt_type)
            if key in balances:
                opening += balances[key]['opening']
                closing += balances[key]['closing']
        
        # Get activity
        act = activity_by_acct.get((uid, asset), {})
        
        spot_pnl = act.get('spot_pnl', 0)
        spot_fees = act.get('spot_fees', 0)
        um_pnl = act.get('um_pnl', 0)
        um_fees = act.get('um_fees', 0)
        funding = act.get('funding', 0)
        transfers_in = act.get('transfers_in', 0)
        transfers_out = act.get('transfers_out', 0)
        deposits = act.get('deposits', 0)
        withdrawals = act.get('withdrawals', 0)
        auto_in = act.get('auto_convert_in', 0)
        auto_out = act.get('auto_convert_out', 0)
        distribution = act.get('distribution', 0)
        
        # Calculate total activity
        total_activity = (spot_pnl + spot_fees + um_pnl + um_fees + funding +
                         transfers_in + transfers_out + deposits + withdrawals +
                         auto_in + auto_out + distribution)
        
        # Calculate expected closing and variance
        expected_closing = opening + total_activity
        variance = closing - expected_closing
        
        rows.append({
            'Account': get_account_name(uid),
            'UID': uid,
            'Asset': asset,
            'Opening Balance': opening,
            'Spot P&L': spot_pnl,
            'Spot Fees': spot_fees,
            'UM Futures P&L': um_pnl,
            'UM Futures Fees': um_fees,
            'Funding': funding,
            'Transfers In': transfers_in,
            'Transfers Out': transfers_out,
            'Deposits': deposits,
            'Withdrawals': withdrawals,
            'Auto-Convert In': auto_in,
            'Auto-Convert Out': auto_out,
            'Distributions': distribution,
            'Total Activity': total_activity,
            'Expected Closing': expected_closing,
            'Actual Closing': closing,
            'Variance': variance,
        })
    
    df = pd.DataFrame(rows)
    
    # Filter out rows with all zeros
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    df = df[df[numeric_cols].abs().sum(axis=1) > 0.01]
    
    return df


def create_excel_report(df, month_str, output_path):
    """Create formatted Excel report with formulas for full traceability."""
    wb = Workbook()
    
    # Styles
    header_font = Font(bold=True)
    header_fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
    header_font_white = Font(bold=True, color='FFFFFF')
    number_format = '#,##0.00'
    number_format_qty = '#,##0.00000000'
    thin_border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    green_fill = PatternFill(start_color='C6EFCE', end_color='C6EFCE', fill_type='solid')
    red_fill = PatternFill(start_color='FFC7CE', end_color='FFC7CE', fill_type='solid')
    yellow_fill = PatternFill(start_color='FFEB9C', end_color='FFEB9C', fill_type='solid')
    
    # =========================================================================
    # FULL DETAIL SHEET (Create first - Summary will reference it)
    # =========================================================================
    ws_detail = wb.active
    ws_detail.title = 'Full Detail'
    
    # Column mapping for formulas
    # A=Account, B=UID, C=Asset, D=Opening, E=Spot P&L, F=Spot Fees, G=UM P&L, H=UM Fees,
    # I=Funding, J=Transfers In, K=Transfers Out, L=Deposits, M=Withdrawals,
    # N=Auto-In, O=Auto-Out, P=Distributions, Q=Total Activity, R=Expected Closing,
    # S=Actual Closing, T=Variance
    
    headers = ['Account', 'UID', 'Asset', 'Opening Balance', 'Spot P&L', 'Spot Fees', 
               'UM Futures P&L', 'UM Futures Fees', 'Funding', 'Transfers In', 'Transfers Out',
               'Deposits', 'Withdrawals', 'Auto-Convert In', 'Auto-Convert Out', 
               'Distributions', 'Total Activity', 'Expected Closing', 'Actual Closing', 'Variance']
    
    # Write headers (row 1)
    for col, header in enumerate(headers, 1):
        cell = ws_detail.cell(row=1, column=col, value=header)
        cell.font = header_font_white
        cell.fill = header_fill
        cell.border = thin_border
    
    # Write data with formulas (starting row 2)
    data_start_row = 2
    for row_idx, row_data in enumerate(df.itertuples(index=False), data_start_row):
        excel_row = row_idx
        
        # A: Account (text)
        ws_detail.cell(row=excel_row, column=1, value=row_data[0]).border = thin_border
        # B: UID (number)
        ws_detail.cell(row=excel_row, column=2, value=row_data[1]).border = thin_border
        # C: Asset (text)
        ws_detail.cell(row=excel_row, column=3, value=row_data[2]).border = thin_border
        
        # D: Opening Balance (value)
        cell_d = ws_detail.cell(row=excel_row, column=4, value=row_data[3])
        cell_d.number_format = number_format_qty
        cell_d.border = thin_border
        
        # E-P: Activity columns (values) - columns 5-16
        for col_idx in range(4, 16):  # indices 4-15 in row_data
            cell = ws_detail.cell(row=excel_row, column=col_idx + 1, value=row_data[col_idx])
            cell.number_format = number_format_qty
            cell.border = thin_border
        
        # Q: Total Activity = SUM(E:P) - FORMULA
        cell_q = ws_detail.cell(row=excel_row, column=17)
        cell_q.value = f'=SUM(E{excel_row}:P{excel_row})'
        cell_q.number_format = number_format_qty
        cell_q.border = thin_border
        
        # R: Expected Closing = Opening + Total Activity - FORMULA
        cell_r = ws_detail.cell(row=excel_row, column=18)
        cell_r.value = f'=D{excel_row}+Q{excel_row}'
        cell_r.number_format = number_format_qty
        cell_r.border = thin_border
        
        # S: Actual Closing (value)
        cell_s = ws_detail.cell(row=excel_row, column=19, value=row_data[18])
        cell_s.number_format = number_format_qty
        cell_s.border = thin_border
        
        # T: Variance = Actual - Expected - FORMULA
        cell_t = ws_detail.cell(row=excel_row, column=20)
        cell_t.value = f'=S{excel_row}-R{excel_row}'
        cell_t.number_format = number_format_qty
        cell_t.border = thin_border
    
    data_end_row = data_start_row + len(df) - 1
    
    # Add conditional formatting for variance column
    from openpyxl.formatting.rule import CellIsRule
    red_font = Font(color='9C0006')
    red_fill_cf = PatternFill(start_color='FFC7CE', end_color='FFC7CE', fill_type='solid')
    green_font = Font(color='006100')
    green_fill_cf = PatternFill(start_color='C6EFCE', end_color='C6EFCE', fill_type='solid')
    
    # Variance < -1 = red
    ws_detail.conditional_formatting.add(
        f'T{data_start_row}:T{data_end_row}',
        CellIsRule(operator='lessThan', formula=['-1'], fill=red_fill_cf, font=red_font)
    )
    # Variance > 1 = yellow (warning)
    ws_detail.conditional_formatting.add(
        f'T{data_start_row}:T{data_end_row}',
        CellIsRule(operator='greaterThan', formula=['1'], fill=yellow_fill)
    )
    
    # Add totals row
    totals_row = data_end_row + 2
    ws_detail.cell(row=totals_row, column=1, value='TOTAL').font = Font(bold=True)
    for col in range(4, 21):  # D through T
        col_letter = get_column_letter(col)
        cell = ws_detail.cell(row=totals_row, column=col)
        cell.value = f'=SUM({col_letter}{data_start_row}:{col_letter}{data_end_row})'
        cell.number_format = number_format
        cell.font = Font(bold=True)
        cell.border = thin_border
    
    # Auto-fit columns
    col_widths = [18, 12, 8, 16, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 14, 16, 16, 14]
    for col, width in enumerate(col_widths, 1):
        ws_detail.column_dimensions[get_column_letter(col)].width = width
    
    # =========================================================================
    # SUMMARY SHEET (References Full Detail with SUMIFS formulas)
    # =========================================================================
    ws_summary = wb.create_sheet('Summary', 0)  # Insert at beginning
    
    # Title
    ws_summary['A1'] = f'Binance Quantity Walk - {month_str}'
    ws_summary['A1'].font = Font(bold=True, size=14)
    ws_summary.merge_cells('A1:F1')
    
    ws_summary['A2'] = 'All calculations are formulaic and reference the Full Detail tab'
    ws_summary['A2'].font = Font(italic=True, color='666666')
    
    # Summary by Account section
    ws_summary['A4'] = 'Summary by Account (USDT Only)'
    ws_summary['A4'].font = Font(bold=True, size=12)
    
    # Get unique accounts
    accounts = sorted(df['Account'].unique())
    
    # Headers (row 6)
    summary_headers = ['Account', 'Opening Balance', 'Total Activity', 'Expected Closing', 
                       'Actual Closing', 'Variance']
    for col, header in enumerate(summary_headers, 1):
        cell = ws_summary.cell(row=6, column=col, value=header)
        cell.font = header_font_white
        cell.fill = header_fill
        cell.border = thin_border
    
    # Data rows with SUMIFS formulas (rows 7+)
    summary_data_start = 7
    for idx, account in enumerate(accounts):
        row = summary_data_start + idx
        
        # A: Account name
        ws_summary.cell(row=row, column=1, value=account).border = thin_border
        
        # B: Opening Balance = SUMIFS(Full Detail!D:D, Full Detail!A:A, account, Full Detail!C:C, "USDT")
        cell_b = ws_summary.cell(row=row, column=2)
        cell_b.value = f'=SUMIFS(\'Full Detail\'!D:D,\'Full Detail\'!A:A,A{row},\'Full Detail\'!C:C,"USDT")'
        cell_b.number_format = number_format
        cell_b.border = thin_border
        
        # C: Total Activity = SUMIFS on column Q
        cell_c = ws_summary.cell(row=row, column=3)
        cell_c.value = f'=SUMIFS(\'Full Detail\'!Q:Q,\'Full Detail\'!A:A,A{row},\'Full Detail\'!C:C,"USDT")'
        cell_c.number_format = number_format
        cell_c.border = thin_border
        
        # D: Expected Closing = B + C (formula)
        cell_d = ws_summary.cell(row=row, column=4)
        cell_d.value = f'=B{row}+C{row}'
        cell_d.number_format = number_format
        cell_d.border = thin_border
        
        # E: Actual Closing = SUMIFS on column S
        cell_e = ws_summary.cell(row=row, column=5)
        cell_e.value = f'=SUMIFS(\'Full Detail\'!S:S,\'Full Detail\'!A:A,A{row},\'Full Detail\'!C:C,"USDT")'
        cell_e.number_format = number_format
        cell_e.border = thin_border
        
        # F: Variance = E - D (formula)
        cell_f = ws_summary.cell(row=row, column=6)
        cell_f.value = f'=E{row}-D{row}'
        cell_f.number_format = number_format
        cell_f.border = thin_border
    
    summary_data_end = summary_data_start + len(accounts) - 1
    
    # Totals row
    totals_row = summary_data_end + 1
    ws_summary.cell(row=totals_row, column=1, value='TOTAL').font = Font(bold=True)
    for col in range(2, 7):
        col_letter = get_column_letter(col)
        cell = ws_summary.cell(row=totals_row, column=col)
        cell.value = f'=SUM({col_letter}{summary_data_start}:{col_letter}{summary_data_end})'
        cell.number_format = number_format
        cell.font = Font(bold=True)
        cell.border = thin_border
    
    # Add conditional formatting for variance
    ws_summary.conditional_formatting.add(
        f'F{summary_data_start}:F{totals_row}',
        CellIsRule(operator='lessThan', formula=['-1'], fill=red_fill_cf, font=red_font)
    )
    ws_summary.conditional_formatting.add(
        f'F{summary_data_start}:F{totals_row}',
        CellIsRule(operator='greaterThan', formula=['1'], fill=yellow_fill)
    )
    
    # Auto-fit columns
    for col in range(1, 7):
        ws_summary.column_dimensions[get_column_letter(col)].width = 18
    
    # =========================================================================
    # SUMMARY BY ASSET SECTION (All tokens, not just USDT)
    # =========================================================================
    asset_section_start = totals_row + 3
    ws_summary.cell(row=asset_section_start, column=1, value='Summary by Asset (All Tokens)').font = Font(bold=True, size=12)
    
    # Get unique assets
    assets = sorted(df['Asset'].unique())
    
    # Headers
    asset_header_row = asset_section_start + 2
    for col, header in enumerate(['Asset', 'Opening', 'Activity', 'Expected', 'Actual', 'Variance'], 1):
        cell = ws_summary.cell(row=asset_header_row, column=col, value=header)
        cell.font = header_font_white
        cell.fill = header_fill
        cell.border = thin_border
    
    # Data rows
    asset_data_start = asset_header_row + 1
    for idx, asset in enumerate(assets):
        row = asset_data_start + idx
        
        ws_summary.cell(row=row, column=1, value=asset).border = thin_border
        
        # Opening
        cell = ws_summary.cell(row=row, column=2)
        cell.value = f'=SUMIF(\'Full Detail\'!C:C,A{row},\'Full Detail\'!D:D)'
        cell.number_format = number_format_qty
        cell.border = thin_border
        
        # Activity
        cell = ws_summary.cell(row=row, column=3)
        cell.value = f'=SUMIF(\'Full Detail\'!C:C,A{row},\'Full Detail\'!Q:Q)'
        cell.number_format = number_format_qty
        cell.border = thin_border
        
        # Expected = Opening + Activity
        cell = ws_summary.cell(row=row, column=4)
        cell.value = f'=B{row}+C{row}'
        cell.number_format = number_format_qty
        cell.border = thin_border
        
        # Actual
        cell = ws_summary.cell(row=row, column=5)
        cell.value = f'=SUMIF(\'Full Detail\'!C:C,A{row},\'Full Detail\'!S:S)'
        cell.number_format = number_format_qty
        cell.border = thin_border
        
        # Variance
        cell = ws_summary.cell(row=row, column=6)
        cell.value = f'=E{row}-D{row}'
        cell.number_format = number_format_qty
        cell.border = thin_border
    
    # =========================================================================
    # METHODOLOGY SECTION
    # =========================================================================
    method_row = asset_data_start + len(assets) + 3
    ws_summary.cell(row=method_row, column=1, value='Methodology').font = Font(bold=True, size=12)
    
    notes = [
        'Opening Balance: Balance from Account Statement at end of previous month',
        'Total Activity = Spot P&L + Spot Fees + UM Fees + Funding + Transfers In/Out + Deposits + Withdrawals + Auto-Convert + Distributions',
        'Expected Closing = Opening Balance + Total Activity',
        'Variance = Actual Closing - Expected Closing',
        '',
        'All formulas reference the Full Detail tab for complete traceability.',
        'Negative variance indicates unexplained outflow; Positive variance indicates unexplained inflow.',
    ]
    
    for i, note in enumerate(notes):
        ws_summary.cell(row=method_row + 1 + i, column=1, value=note).font = Font(italic=True, size=10)
    
    # Save
    wb.save(output_path)
    print(f"Report saved to: {output_path}")


def main():
    parser = argparse.ArgumentParser(description='Generate Binance Quantity Walk')
    parser.add_argument('--month', type=str, required=True, help='Month in YYYY-MM format (e.g., 2025-01)')
    parser.add_argument('--output', type=str, help='Output file path (optional)')
    
    args = parser.parse_args()
    
    # Validate month format
    try:
        datetime.strptime(args.month, '%Y-%m')
    except ValueError:
        print(f"Error: Invalid month format '{args.month}'. Use YYYY-MM format.")
        return
    
    # Build quantity walk
    df = build_quantity_walk(args.month)
    
    # Determine output path
    if args.output:
        output_path = args.output
    else:
        # Default: save to monthly folder in Google Drive
        month_num = int(args.month.split('-')[1])
        month_names = ['January', 'February', 'March', 'April', 'May', 'June',
                      'July', 'August', 'September', 'October', 'November', 'December']
        month_name = month_names[month_num - 1]
        
        month_folder = os.path.join(BASE_PATH, f'{month_num:02d}. {month_name}')
        os.makedirs(month_folder, exist_ok=True)
        
        output_path = os.path.join(month_folder, f'Binance_Quantity_Walk_{month_name[:3]}{args.month[:4]}.xlsx')
    
    # Create report
    create_excel_report(df, args.month, output_path)
    
    # Print summary
    print()
    print("=" * 60)
    print("QUANTITY WALK SUMMARY")
    print("=" * 60)
    
    total_variance = df['Variance'].sum()
    print(f"Total Variance: ${total_variance:,.2f}")
    
    if abs(total_variance) < 100:
        print("Status: RECONCILED (within $100)")
    else:
        print("Status: VARIANCE DETECTED - Review required")
        print()
        print("Accounts with variance > $100:")
        variance_accounts = df[abs(df['Variance']) > 100].groupby('Account')['Variance'].sum()
        for account, var in variance_accounts.items():
            print(f"  {account}: ${var:,.2f}")


if __name__ == '__main__':
    main()
