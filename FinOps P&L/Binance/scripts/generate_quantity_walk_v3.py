"""
Binance Quantity Walk Generator v3 - Fully Formulaic with Complete Audit Trail

Every value on the Full Detail tab is a formula referencing raw data tabs.
Raw data tabs include source file metadata for complete auditability.

Structure:
1. Full Detail Tab
   - Token Quantity Table (all formulas referencing raw tabs)
   - USD Value Table (formulas referencing token table + pricing tab)
   - P&L Reconciliation

2. Pricing Tab
   - CoinGecko API details
   - Historical prices with source URLs

3. Raw Data Tabs (each with source file metadata)
   - Raw - Statements (opening/closing balances)
   - Raw - Spot Trades
   - Raw - UM Trades  
   - Raw - Funding Fees
   - Raw - Transfers
   - Raw - Deposits
   - Raw - Withdrawals

Usage:
    python generate_quantity_walk_v3.py --month 2025-01

Author: XBTO AI Assistant
Date: 2025-01-22
"""

import pandas as pd
import numpy as np
import os
import json
import requests
import time
import argparse
from datetime import datetime, timedelta
from openpyxl import Workbook
from openpyxl.styles import Font, Border, Side, Alignment, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.formatting.rule import CellIsRule

# Configuration
BASE_PATH = r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025'
RAW_FILES = os.path.join(BASE_PATH, 'Raw Files')
LOCAL_BASE = r'C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Binance'

# CoinGecko API Config
COINGECKO_API_KEY = "CG-3smeUDquFfyYC6Zw8aE9Sm9J"
COINGECKO_BASE_URL = "https://pro-api.coingecko.com/api/v3"

# Price cache
PRICE_CACHE = {}
PRICE_CACHE_FILE = os.path.join(LOCAL_BASE, 'data', 'price_cache.json')

# Token to CoinGecko ID mapping
TOKEN_TO_COINGECKO = {
    'BTC': 'bitcoin', 'ETH': 'ethereum', 'USDT': 'tether', 'USDC': 'usd-coin',
    'BNB': 'binancecoin', 'SOL': 'solana', 'XRP': 'ripple', 'ADA': 'cardano',
    'DOGE': 'dogecoin', 'LINK': 'chainlink', 'AVAX': 'avalanche-2', 'DOT': 'polkadot',
    'MATIC': 'matic-network', 'UNI': 'uniswap', 'LTC': 'litecoin', 'ATOM': 'cosmos',
    'FIL': 'filecoin', 'APT': 'aptos', 'ARB': 'arbitrum', 'OP': 'optimism',
    'NEAR': 'near', 'AAVE': 'aave', 'MKR': 'maker', 'CRV': 'curve-dao-token',
    'LDO': 'lido-dao', 'RENDER': 'render-token', 'INJ': 'injective-protocol',
    'FET': 'fetch-ai', 'PYTH': 'pyth-network', 'JUP': 'jupiter-exchange-solana',
    'WOO': 'woo-network', 'ETHW': 'ethereum-pow-iou', 'USDP': 'paxos-standard',
    'FDUSD': 'first-digital-usd', 'BUSD': 'binance-usd', 'BCH': 'bitcoin-cash',
    'XLM': 'stellar', 'REZ': 'renzo', 'ERN': 'ethernity-chain', 'EDG': 'edgeless',
    'EOS': 'eos', 'TRX': 'tron', 'XMR': 'monero', 'ETC': 'ethereum-classic',
    'PEPE': 'pepe', 'SHIB': 'shiba-inu', 'BONK': 'bonk', 'WIF': 'dogwifcoin',
    'FLOKI': 'floki', 'SUI': 'sui', 'SEI': 'sei-network', 'TIA': 'celestia',
    'STX': 'blockstack', 'IMX': 'immutable-x', 'GRT': 'the-graph',
}

STABLECOINS = ['USDT', 'USDC', 'BUSD', 'FDUSD', 'USDP', 'DAI', 'TUSD']

# Account mappings
ACCOUNT_MAPPINGS = {
    35343395: 'Main', 40795201: 'Main USD Sub', 827604674: 'Link Rewards',
    840541806: 'OTC', 907085415: 'HFT hedge Account', 912184433: 'Strategy 2',
    942106028: 'Strategy 3', 948551508: 'Strategy 3 USD Sub', 950288990: 'Strategy 3 BTC Sub',
    962699097: 'Strategy 4 BTC Sub', 969344492: 'Strategy 4', 1017364010: 'Strategy 1',
    1023460964: 'DMM', 1089181156: 'Solana DMM', 1096823677: 'Solana DMM USD Sub',
}

# File paths with metadata
FILE_SOURCES = {
    'spot_statement': {
        'path': os.path.join(RAW_FILES, 'Account Statements', 'Account_Statement_Spot_20200101-20260120', 'statement_spot_20200101_20260120_1.csv'),
        'description': 'Binance Account Statement - Spot Wallet',
        'date_col': 'Date (UTC)',
        'date_format': '%Y%m%d',
    },
    'spot_trading': {
        'path': os.path.join(RAW_FILES, 'Trading Reports', 'Trading_Report_Spot_20200101-20260120', 'Trading_Report_Spot_Combined_20230313-20260113.csv'),
        'description': 'Binance Spot Trading Report',
        'date_col': 'Insert Time',
        'date_format': None,
    },
    'um_trading': {
        'path': os.path.join(RAW_FILES, 'Trading Reports', 'Trading_Report_UM_Futures_20200101-20260120', '69d67dea-f72c-11f0-959f-0a8dd44a981d-1.csv'),
        'description': 'Binance USD-M Futures Trading Report',
        'date_col': 'Insert Time',
        'date_format': None,
    },
    'funding_fees': {
        'path': os.path.join(RAW_FILES, 'Funding Fee Reports', 'Funding_Fee_All_20200101-20260120', '4ebffdc0-f735-11f0-969e-0e3291b69067-1.csv'),
        'description': 'Binance Funding Fee Report',
        'date_col': 'Datetime',
        'date_format': None,
    },
    'transfers': {
        'path': os.path.join(RAW_FILES, 'Transfer Reports', 'Transfer_Report_All_20200101-20260120', '5e0d014c-f712-11f0-af3e-0e3291b69067-1.csv'),
        'description': 'Binance Internal Transfer Report',
        'date_col': 'Tran Time',
        'date_format': None,
    },
    'deposits': {
        'path': os.path.join(RAW_FILES, 'Deposit Reports', 'Deposit_Report_Crypto_20200101-20260120', 'c7a0acf2-f713-11f0-89d6-0a8dd44a981d-1.csv'),
        'description': 'Binance Crypto Deposit Report',
        'date_col': 'Trans Time',
        'date_format': None,
    },
    'withdrawals': {
        'path': os.path.join(RAW_FILES, 'Withdrawal Reports', 'Withdraw_Crypto_20200101-20260122', 'ecef1e16-f7a5-11f0-a1d4-06a0ac25cdaf-1.csv'),
        'description': 'Binance Crypto Withdrawal Report',
        'date_col': 'Trans Time',
        'date_format': None,
    },
}


def load_price_cache():
    global PRICE_CACHE
    if os.path.exists(PRICE_CACHE_FILE):
        with open(PRICE_CACHE_FILE, 'r') as f:
            PRICE_CACHE = json.load(f)


def save_price_cache():
    os.makedirs(os.path.dirname(PRICE_CACHE_FILE), exist_ok=True)
    with open(PRICE_CACHE_FILE, 'w') as f:
        json.dump(PRICE_CACHE, f, indent=2)


def get_coingecko_price(token, date):
    if token in STABLECOINS:
        return 1.0, 'Stablecoin (pegged to USD)'
    
    if token not in TOKEN_TO_COINGECKO:
        return None, f'No CoinGecko mapping for {token}'
    
    coin_id = TOKEN_TO_COINGECKO[token]
    date_str = date.strftime('%d-%m-%Y')
    cache_key = f"{coin_id}_{date_str}"
    
    if cache_key in PRICE_CACHE:
        return PRICE_CACHE[cache_key], f'CoinGecko API (cached)'
    
    try:
        url = f"{COINGECKO_BASE_URL}/coins/{coin_id}/history"
        params = {'date': date_str, 'localization': 'false'}
        headers = {'x-cg-pro-api-key': COINGECKO_API_KEY}
        
        response = requests.get(url, params=params, headers=headers)
        
        if response.status_code == 200:
            data = response.json()
            if 'market_data' in data and 'current_price' in data['market_data']:
                price = data['market_data']['current_price'].get('usd', 0)
                PRICE_CACHE[cache_key] = price
                save_price_cache()
                time.sleep(0.1)
                return price, f'CoinGecko API: {COINGECKO_BASE_URL}/coins/{coin_id}/history?date={date_str}'
        
        return None, f'API error for {token}'
        
    except Exception as e:
        return None, f'Exception: {e}'


def get_account_name(uid):
    return ACCOUNT_MAPPINGS.get(uid, f'Unknown ({uid})')


def load_raw_data_with_metadata(month_start, month_end):
    """Load all raw data and return with metadata for audit trail."""
    data = {}
    metadata = {}
    prev_month_end = month_start - timedelta(days=1)
    
    print("Loading raw data files...")
    
    # Account Statements (for opening/closing)
    source = FILE_SOURCES['spot_statement']
    if os.path.exists(source['path']):
        df_full = pd.read_csv(source['path'])
        original_rows = len(df_full)
        df_full['Date'] = pd.to_datetime(df_full[source['date_col']], format=source['date_format'])
        
        # Get opening (end of previous month) and closing (end of current month)
        df_open = df_full[df_full['Date'] == prev_month_end].copy()
        df_open['Balance Type'] = 'Opening'
        
        df_close = df_full[(df_full['Date'] >= month_start) & (df_full['Date'] <= month_end)].copy()
        if len(df_close) > 0:
            last_date = df_close['Date'].max()
            df_close = df_close[df_close['Date'] == last_date]
        df_close['Balance Type'] = 'Closing'
        
        df_statements = pd.concat([df_open, df_close], ignore_index=True)
        
        data['statements'] = df_statements
        metadata['statements'] = {
            'source_file': source['path'],
            'description': source['description'],
            'original_rows': original_rows,
            'extracted_rows': len(df_statements),
            'filter_criteria': f"Opening: {prev_month_end.date()}, Closing: Last date in {month_start.date()} to {month_end.date()}",
        }
        print(f"  Statements: {len(df_statements)} rows (Opening + Closing)")
    
    # Spot Trading
    source = FILE_SOURCES['spot_trading']
    if os.path.exists(source['path']):
        df_full = pd.read_csv(source['path'])
        original_rows = len(df_full)
        df_full[source['date_col']] = pd.to_datetime(df_full[source['date_col']])
        df = df_full[(df_full[source['date_col']] >= month_start) & (df_full[source['date_col']] <= month_end)].copy()
        
        data['spot_trades'] = df
        metadata['spot_trades'] = {
            'source_file': source['path'],
            'description': source['description'],
            'original_rows': original_rows,
            'extracted_rows': len(df),
            'filter_criteria': f"{month_start.date()} to {month_end.date()}",
        }
        print(f"  Spot Trades: {len(df)} rows (from {original_rows:,} total)")
    
    # UM Futures Trading
    source = FILE_SOURCES['um_trading']
    if os.path.exists(source['path']):
        df_full = pd.read_csv(source['path'])
        original_rows = len(df_full)
        df_full[source['date_col']] = pd.to_datetime(df_full[source['date_col']])
        df = df_full[(df_full[source['date_col']] >= month_start) & (df_full[source['date_col']] <= month_end)].copy()
        
        data['um_trades'] = df
        metadata['um_trades'] = {
            'source_file': source['path'],
            'description': source['description'],
            'original_rows': original_rows,
            'extracted_rows': len(df),
            'filter_criteria': f"{month_start.date()} to {month_end.date()}",
        }
        print(f"  UM Trades: {len(df)} rows (from {original_rows:,} total)")
    
    # Funding Fees
    source = FILE_SOURCES['funding_fees']
    if os.path.exists(source['path']):
        df_full = pd.read_csv(source['path'])
        original_rows = len(df_full)
        df_full[source['date_col']] = pd.to_datetime(df_full[source['date_col']])
        df = df_full[(df_full[source['date_col']] >= month_start) & (df_full[source['date_col']] <= month_end)].copy()
        
        data['funding_fees'] = df
        metadata['funding_fees'] = {
            'source_file': source['path'],
            'description': source['description'],
            'original_rows': original_rows,
            'extracted_rows': len(df),
            'filter_criteria': f"{month_start.date()} to {month_end.date()}",
        }
        print(f"  Funding Fees: {len(df)} rows (from {original_rows:,} total)")
    
    # Transfers
    source = FILE_SOURCES['transfers']
    if os.path.exists(source['path']):
        df_full = pd.read_csv(source['path'])
        original_rows = len(df_full)
        df_full[source['date_col']] = pd.to_datetime(df_full[source['date_col']])
        df = df_full[(df_full[source['date_col']] >= month_start) & (df_full[source['date_col']] <= month_end)].copy()
        df = df[df['Status'].isin(['Success', 'SUCCESS'])]
        
        data['transfers'] = df
        metadata['transfers'] = {
            'source_file': source['path'],
            'description': source['description'],
            'original_rows': original_rows,
            'extracted_rows': len(df),
            'filter_criteria': f"{month_start.date()} to {month_end.date()}, Status=Success",
        }
        print(f"  Transfers: {len(df)} rows (from {original_rows:,} total)")
    
    # Deposits
    source = FILE_SOURCES['deposits']
    if os.path.exists(source['path']):
        df_full = pd.read_csv(source['path'])
        original_rows = len(df_full)
        df_full[source['date_col']] = pd.to_datetime(df_full[source['date_col']])
        df = df_full[(df_full[source['date_col']] >= month_start) & (df_full[source['date_col']] <= month_end)].copy()
        df = df[df['Status'] == 1]
        
        data['deposits'] = df
        metadata['deposits'] = {
            'source_file': source['path'],
            'description': source['description'],
            'original_rows': original_rows,
            'extracted_rows': len(df),
            'filter_criteria': f"{month_start.date()} to {month_end.date()}, Status=1",
        }
        print(f"  Deposits: {len(df)} rows (from {original_rows:,} total)")
    
    # Withdrawals
    source = FILE_SOURCES['withdrawals']
    if os.path.exists(source['path']):
        df_full = pd.read_csv(source['path'])
        original_rows = len(df_full)
        df_full[source['date_col']] = pd.to_datetime(df_full[source['date_col']])
        df = df_full[(df_full[source['date_col']] >= month_start) & (df_full[source['date_col']] <= month_end)].copy()
        
        data['withdrawals'] = df
        metadata['withdrawals'] = {
            'source_file': source['path'],
            'description': source['description'],
            'original_rows': original_rows,
            'extracted_rows': len(df),
            'filter_criteria': f"{month_start.date()} to {month_end.date()}",
        }
        print(f"  Withdrawals: {len(df)} rows (from {original_rows:,} total)")
    
    return data, metadata


def get_unique_account_assets(data):
    """Get all unique account/asset combinations from the data."""
    combinations = set()
    
    # From statements
    if 'statements' in data:
        for _, row in data['statements'].iterrows():
            combinations.add((row['User ID'], row['Asset']))
    
    # From spot trades
    if 'spot_trades' in data:
        for _, row in data['spot_trades'].iterrows():
            uid = row['User ID']
            symbol = row['Symbol']
            # Parse base/quote
            for quote in ['USDT', 'USDC', 'BUSD', 'BTC', 'ETH', 'BNB']:
                if symbol.endswith(quote):
                    base = symbol[:-len(quote)]
                    combinations.add((uid, base))
                    combinations.add((uid, quote))
                    break
            # Fee asset
            combinations.add((uid, row['Commission Asset']))
    
    # From UM trades (fee asset)
    if 'um_trades' in data:
        for _, row in data['um_trades'].iterrows():
            combinations.add((row['User ID'], row['Commission Asset']))
    
    # From funding fees
    if 'funding_fees' in data:
        for _, row in data['funding_fees'].iterrows():
            combinations.add((row['User ID'], row['Asset']))
    
    # From transfers
    if 'transfers' in data:
        for _, row in data['transfers'].iterrows():
            combinations.add((row['From'], row['Coin']))
            combinations.add((row['To'], row['Coin']))
    
    # From deposits
    if 'deposits' in data:
        for _, row in data['deposits'].iterrows():
            combinations.add((row['User ID'], row['Asset']))
    
    # From withdrawals
    if 'withdrawals' in data:
        for _, row in data['withdrawals'].iterrows():
            combinations.add((row['User ID'], row['Asset']))
    
    # Filter to known accounts
    known_accounts = set(ACCOUNT_MAPPINGS.keys())
    return sorted([c for c in combinations if c[0] in known_accounts], key=lambda x: (get_account_name(x[0]), x[1]))


def create_excel_report(data, metadata, prices_data, month_str, month_start, month_end, output_path):
    """Create comprehensive Excel report with all formulas referencing raw data."""
    wb = Workbook()
    
    # Styles
    header_fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
    header_font = Font(bold=True, color='FFFFFF')
    pnl_fill = PatternFill(start_color='70AD47', end_color='70AD47', fill_type='solid')
    meta_fill = PatternFill(start_color='FFF2CC', end_color='FFF2CC', fill_type='solid')
    number_format = '#,##0.00000000'
    usd_format = '#,##0.00'
    thin_border = Border(left=Side(style='thin'), right=Side(style='thin'), 
                         top=Side(style='thin'), bottom=Side(style='thin'))
    
    # Get all unique account/asset combinations
    account_assets = get_unique_account_assets(data)
    
    # =========================================================================
    # RAW DATA TABS (Create first so Full Detail can reference them)
    # =========================================================================
    
    # Raw - Statements
    if 'statements' in data and len(data['statements']) > 0:
        ws_stmt = wb.create_sheet('Raw - Statements')
        meta = metadata['statements']
        
        # Metadata header
        ws_stmt['A1'] = 'SOURCE FILE METADATA'
        ws_stmt['A1'].font = Font(bold=True, size=12)
        ws_stmt['A2'] = 'Source File:'
        ws_stmt['B2'] = meta['source_file']
        ws_stmt['A3'] = 'Description:'
        ws_stmt['B3'] = meta['description']
        ws_stmt['A4'] = 'Original File Rows:'
        ws_stmt['B4'] = meta['original_rows']
        ws_stmt['A5'] = 'Extracted Rows:'
        ws_stmt['B5'] = meta['extracted_rows']
        ws_stmt['A6'] = 'Filter Criteria:'
        ws_stmt['B6'] = meta['filter_criteria']
        
        for row in range(1, 7):
            ws_stmt.cell(row=row, column=1).fill = meta_fill
            ws_stmt.cell(row=row, column=2).fill = meta_fill
        
        # Data headers (row 8)
        df = data['statements']
        cols_to_include = ['User ID', 'Asset', 'Total', 'Balance Type', 'Date']
        header_row = 8
        for col, header in enumerate(cols_to_include, 1):
            cell = ws_stmt.cell(row=header_row, column=col, value=header)
            cell.font = header_font
            cell.fill = header_fill
            cell.border = thin_border
        
        # Data
        for row_idx, row_data in enumerate(df.itertuples(index=False), header_row + 1):
            ws_stmt.cell(row=row_idx, column=1, value=row_data.User_ID if hasattr(row_data, 'User_ID') else getattr(row_data, 'User ID', None)).border = thin_border
            ws_stmt.cell(row=row_idx, column=2, value=row_data.Asset).border = thin_border
            ws_stmt.cell(row=row_idx, column=3, value=row_data.Total).number_format = number_format
            ws_stmt.cell(row=row_idx, column=3).border = thin_border
            ws_stmt.cell(row=row_idx, column=4, value=row_data.Balance_Type if hasattr(row_data, 'Balance_Type') else getattr(row_data, 'Balance Type', None)).border = thin_border
            ws_stmt.cell(row=row_idx, column=5, value=row_data.Date).border = thin_border
        
        ws_stmt.column_dimensions['A'].width = 15
        ws_stmt.column_dimensions['B'].width = 80
    
    # Helper function for other raw tabs
    def create_raw_tab(sheet_name, data_key, columns_to_include):
        if data_key not in data or len(data[data_key]) == 0:
            return None
        
        ws = wb.create_sheet(sheet_name)
        meta = metadata[data_key]
        df = data[data_key]
        
        # Metadata
        ws['A1'] = 'SOURCE FILE METADATA'
        ws['A1'].font = Font(bold=True, size=12)
        ws['A2'] = 'Source File:'
        ws['B2'] = meta['source_file']
        ws['A3'] = 'Description:'
        ws['B3'] = meta['description']
        ws['A4'] = 'Original File Rows:'
        ws['B4'] = f"{meta['original_rows']:,}"
        ws['A5'] = 'Extracted Rows:'
        ws['B5'] = meta['extracted_rows']
        ws['A6'] = 'Filter Criteria:'
        ws['B6'] = meta['filter_criteria']
        
        for row in range(1, 7):
            ws.cell(row=row, column=1).fill = meta_fill
            ws.cell(row=row, column=2).fill = meta_fill
        
        # Headers (row 8)
        header_row = 8
        actual_cols = [c for c in columns_to_include if c in df.columns]
        for col, header in enumerate(actual_cols, 1):
            cell = ws.cell(row=header_row, column=col, value=header)
            cell.font = header_font
            cell.fill = header_fill
            cell.border = thin_border
        
        # Data
        for row_idx, row_data in enumerate(df[actual_cols].itertuples(index=False), header_row + 1):
            for col_idx, value in enumerate(row_data, 1):
                cell = ws.cell(row=row_idx, column=col_idx, value=value)
                cell.border = thin_border
                if isinstance(value, (int, float)) and col_idx > 1:
                    cell.number_format = number_format
        
        ws.column_dimensions['A'].width = 15
        ws.column_dimensions['B'].width = 80
        
        return header_row
    
    # Create Spot Trades tab with pre-parsed base/quote columns
    if 'spot_trades' in data and len(data['spot_trades']) > 0:
        ws_spot = wb.create_sheet('Raw - Spot Trades')
        meta = metadata['spot_trades']
        df = data['spot_trades'].copy()
        
        # Parse base and quote assets from symbol
        def parse_symbol(symbol):
            for quote in ['USDT', 'USDC', 'BUSD', 'FDUSD', 'BTC', 'ETH', 'BNB']:
                if symbol.endswith(quote):
                    return symbol[:-len(quote)], quote
            return symbol, 'UNKNOWN'
        
        df['Base Asset'] = df['Symbol'].apply(lambda x: parse_symbol(x)[0])
        df['Quote Asset'] = df['Symbol'].apply(lambda x: parse_symbol(x)[1])
        
        # Calculate token changes: BUY = +base, -quote*price; SELL = -base, +quote*price
        df['Base Change'] = df.apply(lambda r: r['Quantity'] if r['Side'] == 'BUY' else -r['Quantity'], axis=1)
        df['Quote Change'] = df.apply(lambda r: -r['Quantity'] * r['Price'] if r['Side'] == 'BUY' else r['Quantity'] * r['Price'], axis=1)
        
        # Metadata
        ws_spot['A1'] = 'SOURCE FILE METADATA'
        ws_spot['A1'].font = Font(bold=True, size=12)
        ws_spot['A2'] = 'Source File:'
        ws_spot['B2'] = meta['source_file']
        ws_spot['A3'] = 'Description:'
        ws_spot['B3'] = meta['description']
        ws_spot['A4'] = 'Original File Rows:'
        ws_spot['B4'] = f"{meta['original_rows']:,}"
        ws_spot['A5'] = 'Extracted Rows:'
        ws_spot['B5'] = meta['extracted_rows']
        ws_spot['A6'] = 'Filter Criteria:'
        ws_spot['B6'] = meta['filter_criteria']
        
        for row in range(1, 7):
            ws_spot.cell(row=row, column=1).fill = meta_fill
            ws_spot.cell(row=row, column=2).fill = meta_fill
        
        # Headers with new columns
        spot_cols = ['User ID', 'Symbol', 'Side', 'Quantity', 'Price', 'Fee', 'Commission Asset', 
                     'Base Asset', 'Quote Asset', 'Base Change', 'Quote Change', 'Insert Time']
        for col, header in enumerate(spot_cols, 1):
            cell = ws_spot.cell(row=8, column=col, value=header)
            cell.font = header_font
            cell.fill = header_fill
            cell.border = thin_border
        
        # Data
        for row_idx, row_data in enumerate(df[spot_cols].itertuples(index=False), 9):
            for col_idx, value in enumerate(row_data, 1):
                cell = ws_spot.cell(row=row_idx, column=col_idx, value=value)
                cell.border = thin_border
                if isinstance(value, (int, float)) and col_idx > 1:
                    cell.number_format = number_format
        
        ws_spot.column_dimensions['A'].width = 15
        ws_spot.column_dimensions['B'].width = 80
    
    # Create other raw tabs (not spot)
    um_header = create_raw_tab('Raw - UM Trades', 'um_trades',
                                ['User ID', 'Symbol', 'Side', 'Quantity', 'Price', 'Fee', 'Commission Asset', 'Insert Time'])
    funding_header = create_raw_tab('Raw - Funding', 'funding_fees',
                                     ['User ID', 'Asset', 'Funding Fee', 'Datetime'])
    transfer_header = create_raw_tab('Raw - Transfers', 'transfers',
                                      ['From', 'To', 'Coin', 'Amount', 'Tran Time', 'Status'])
    deposit_header = create_raw_tab('Raw - Deposits', 'deposits',
                                     ['User ID', 'Asset', 'Transfer Amount', 'Trans Time', 'Status'])
    withdraw_header = create_raw_tab('Raw - Withdrawals', 'withdrawals',
                                      ['User ID', 'Asset', 'Withdraw Amount', 'Trans Time'])
    
    # =========================================================================
    # PRICING TAB
    # =========================================================================
    ws_pricing = wb.create_sheet('Pricing')
    
    ws_pricing['A1'] = 'PRICING DATA'
    ws_pricing['A1'].font = Font(bold=True, size=14)
    
    ws_pricing['A3'] = 'API Source:'
    ws_pricing['B3'] = 'CoinGecko Pro API'
    ws_pricing['A4'] = 'Base URL:'
    ws_pricing['B4'] = COINGECKO_BASE_URL
    ws_pricing['A5'] = 'Documentation:'
    ws_pricing['B5'] = 'https://www.coingecko.com/en/api/documentation'
    ws_pricing['A6'] = 'Generated:'
    ws_pricing['B6'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    for row in range(3, 7):
        ws_pricing.cell(row=row, column=1).fill = meta_fill
        ws_pricing.cell(row=row, column=2).fill = meta_fill
    
    # Price table headers (row 8)
    price_headers = ['Asset', 'CoinGecko ID', f'Price {month_start.strftime("%Y-%m-%d")}', 
                     f'Price {month_end.strftime("%Y-%m-%d")}', 'Source']
    for col, header in enumerate(price_headers, 1):
        cell = ws_pricing.cell(row=8, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.border = thin_border
    
    # Price data (starting row 9)
    price_data_start = 9
    for idx, (asset, price_info) in enumerate(sorted(prices_data.items())):
        row = price_data_start + idx
        ws_pricing.cell(row=row, column=1, value=asset).border = thin_border
        ws_pricing.cell(row=row, column=2, value=TOKEN_TO_COINGECKO.get(asset, 'N/A')).border = thin_border
        ws_pricing.cell(row=row, column=3, value=price_info['start']).number_format = usd_format
        ws_pricing.cell(row=row, column=3).border = thin_border
        ws_pricing.cell(row=row, column=4, value=price_info['end']).number_format = usd_format
        ws_pricing.cell(row=row, column=4).border = thin_border
        ws_pricing.cell(row=row, column=5, value=price_info['source']).border = thin_border
    
    price_data_end = price_data_start + len(prices_data) - 1
    
    for col in [1, 2, 3, 4, 5]:
        ws_pricing.column_dimensions[get_column_letter(col)].width = [10, 25, 18, 18, 60][col-1]
    
    # =========================================================================
    # FULL DETAIL TAB (All formulas)
    # =========================================================================
    ws = wb.active
    ws.title = 'Full Detail'
    
    # Title
    ws['A1'] = f'Binance Quantity Walk - {month_str}'
    ws['A1'].font = Font(bold=True, size=14)
    
    ws['A2'] = 'All values are formulas referencing Raw Data tabs and Pricing tab'
    ws['A2'].font = Font(italic=True, color='666666')
    
    # Token table headers (row 4)
    token_headers = ['Account', 'UID', 'Asset', 'Opening Balance', 'Spot P&L', 'Spot Fees', 
                     'UM Futures Fees', 'Funding', 'Transfers In', 'Transfers Out',
                     'Deposits', 'Withdrawals', 'Total Activity', 'Expected Closing', 
                     'Actual Closing', 'Variance']
    
    pnl_cols = ['Spot P&L', 'Spot Fees', 'UM Futures Fees', 'Funding']
    
    header_row = 4
    for col, header in enumerate(token_headers, 1):
        cell = ws.cell(row=header_row, column=col, value=header)
        cell.font = header_font
        cell.border = thin_border
        cell.fill = pnl_fill if header in pnl_cols else header_fill
    
    # Data rows with formulas
    data_start = header_row + 1
    stmt_data_start = 9  # Row where statement data starts
    spot_data_start = 9
    um_data_start = 9
    funding_data_start = 9
    transfer_data_start = 9
    deposit_data_start = 9
    withdraw_data_start = 9
    
    for idx, (uid, asset) in enumerate(account_assets):
        row = data_start + idx
        account_name = get_account_name(uid)
        
        # A: Account (value)
        ws.cell(row=row, column=1, value=account_name).border = thin_border
        
        # B: UID (value)
        ws.cell(row=row, column=2, value=uid).border = thin_border
        
        # C: Asset (value)
        ws.cell(row=row, column=3, value=asset).border = thin_border
        
        # D: Opening Balance = SUMIFS from Statements where UID matches, Asset matches, Type=Opening
        cell = ws.cell(row=row, column=4)
        cell.value = f'=SUMIFS(\'Raw - Statements\'!$C$9:$C$1000, \'Raw - Statements\'!$A$9:$A$1000, B{row}, \'Raw - Statements\'!$B$9:$B$1000, C{row}, \'Raw - Statements\'!$D$9:$D$1000, "Opening")'
        cell.number_format = number_format
        cell.border = thin_border
        
        # E: Spot P&L - Uses pre-parsed columns: Base Change (J), Quote Change (K)
        # Base Asset column = H, Quote Asset column = I
        cell = ws.cell(row=row, column=5)
        # Sum of Base Change where UID matches and Base Asset matches
        # PLUS Sum of Quote Change where UID matches and Quote Asset matches
        cell.value = (
            f'=SUMIFS(\'Raw - Spot Trades\'!$J$9:$J$1000, '
            f'\'Raw - Spot Trades\'!$A$9:$A$1000, B{row}, '
            f'\'Raw - Spot Trades\'!$H$9:$H$1000, C{row})'
            f'+SUMIFS(\'Raw - Spot Trades\'!$K$9:$K$1000, '
            f'\'Raw - Spot Trades\'!$A$9:$A$1000, B{row}, '
            f'\'Raw - Spot Trades\'!$I$9:$I$1000, C{row})'
        )
        cell.number_format = number_format
        cell.border = thin_border
        
        # F: Spot Fees = SUMIFS from Spot Trades where Commission Asset matches
        cell = ws.cell(row=row, column=6)
        cell.value = f'=-SUMIFS(\'Raw - Spot Trades\'!$F$9:$F$5000, \'Raw - Spot Trades\'!$A$9:$A$5000, B{row}, \'Raw - Spot Trades\'!$G$9:$G$5000, C{row})'
        cell.number_format = number_format
        cell.border = thin_border
        
        # G: UM Futures Fees = SUMIFS from UM Trades
        cell = ws.cell(row=row, column=7)
        cell.value = f'=SUMIFS(\'Raw - UM Trades\'!$F$9:$F$50000, \'Raw - UM Trades\'!$A$9:$A$50000, B{row}, \'Raw - UM Trades\'!$G$9:$G$50000, C{row})'
        cell.number_format = number_format
        cell.border = thin_border
        
        # H: Funding = SUMIFS from Funding tab
        cell = ws.cell(row=row, column=8)
        cell.value = f'=SUMIFS(\'Raw - Funding\'!$C$9:$C$10000, \'Raw - Funding\'!$A$9:$A$10000, B{row}, \'Raw - Funding\'!$B$9:$B$10000, C{row})'
        cell.number_format = number_format
        cell.border = thin_border
        
        # I: Transfers In = SUMIFS from Transfers where To = UID
        cell = ws.cell(row=row, column=9)
        cell.value = f'=SUMIFS(\'Raw - Transfers\'!$D$9:$D$1000, \'Raw - Transfers\'!$B$9:$B$1000, B{row}, \'Raw - Transfers\'!$C$9:$C$1000, C{row})'
        cell.number_format = number_format
        cell.border = thin_border
        
        # J: Transfers Out = SUMIFS from Transfers where From = UID (negative)
        cell = ws.cell(row=row, column=10)
        cell.value = f'=-SUMIFS(\'Raw - Transfers\'!$D$9:$D$1000, \'Raw - Transfers\'!$A$9:$A$1000, B{row}, \'Raw - Transfers\'!$C$9:$C$1000, C{row})'
        cell.number_format = number_format
        cell.border = thin_border
        
        # K: Deposits = SUMIFS from Deposits
        cell = ws.cell(row=row, column=11)
        cell.value = f'=SUMIFS(\'Raw - Deposits\'!$C$9:$C$1000, \'Raw - Deposits\'!$A$9:$A$1000, B{row}, \'Raw - Deposits\'!$B$9:$B$1000, C{row})'
        cell.number_format = number_format
        cell.border = thin_border
        
        # L: Withdrawals = SUMIFS from Withdrawals (negative)
        cell = ws.cell(row=row, column=12)
        cell.value = f'=-SUMIFS(\'Raw - Withdrawals\'!$C$9:$C$1000, \'Raw - Withdrawals\'!$A$9:$A$1000, B{row}, \'Raw - Withdrawals\'!$B$9:$B$1000, C{row})'
        cell.number_format = number_format
        cell.border = thin_border
        
        # M: Total Activity = SUM(E:L)
        cell = ws.cell(row=row, column=13)
        cell.value = f'=SUM(E{row}:L{row})'
        cell.number_format = number_format
        cell.border = thin_border
        
        # N: Expected Closing = D + M
        cell = ws.cell(row=row, column=14)
        cell.value = f'=D{row}+M{row}'
        cell.number_format = number_format
        cell.border = thin_border
        
        # O: Actual Closing = SUMIFS from Statements where Type=Closing
        cell = ws.cell(row=row, column=15)
        cell.value = f'=SUMIFS(\'Raw - Statements\'!$C$9:$C$1000, \'Raw - Statements\'!$A$9:$A$1000, B{row}, \'Raw - Statements\'!$B$9:$B$1000, C{row}, \'Raw - Statements\'!$D$9:$D$1000, "Closing")'
        cell.number_format = number_format
        cell.border = thin_border
        
        # P: Variance = O - N
        cell = ws.cell(row=row, column=16)
        cell.value = f'=O{row}-N{row}'
        cell.number_format = number_format
        cell.border = thin_border
    
    token_data_end = data_start + len(account_assets) - 1
    
    # =========================================================================
    # USD VALUE SECTION
    # =========================================================================
    usd_section_start = token_data_end + 3
    ws.cell(row=usd_section_start, column=1, value='USD VALUES (formulas reference Token table above and Pricing tab)').font = Font(bold=True, size=12)
    
    usd_header_row = usd_section_start + 2
    usd_headers = ['Account', 'UID', 'Asset', 'Opening (USD)', 'Spot P&L (USD)', 'Spot Fees (USD)', 
                   'UM Fees (USD)', 'Funding (USD)', 'Trans In (USD)', 'Trans Out (USD)',
                   'Deposits (USD)', 'Withdrawals (USD)', 'Total Activity (USD)', 'Expected (USD)', 
                   'Actual (USD)', 'Variance (USD)']
    
    for col, header in enumerate(usd_headers, 1):
        cell = ws.cell(row=usd_header_row, column=col, value=header)
        cell.font = header_font
        cell.border = thin_border
        cell.fill = pnl_fill if 'P&L' in header or 'Fees' in header or 'Funding' in header else header_fill
    
    usd_data_start = usd_header_row + 1
    for idx, (uid, asset) in enumerate(account_assets):
        row = usd_data_start + idx
        token_row = data_start + idx
        
        ws.cell(row=row, column=1, value=get_account_name(uid)).border = thin_border
        ws.cell(row=row, column=2, value=uid).border = thin_border
        ws.cell(row=row, column=3, value=asset).border = thin_border
        
        # D: Opening USD = Token Opening * Start Price (VLOOKUP from Pricing tab)
        cell = ws.cell(row=row, column=4)
        cell.value = f'=D{token_row}*IFERROR(VLOOKUP(C{row},Pricing!$A$9:$C$100,3,FALSE),0)'
        cell.number_format = usd_format
        cell.border = thin_border
        
        # E-L: Activity USD = Token Activity * End Price
        for col in range(5, 13):
            cell = ws.cell(row=row, column=col)
            token_col = get_column_letter(col)
            cell.value = f'={token_col}{token_row}*IFERROR(VLOOKUP(C{row},Pricing!$A$9:$D$100,4,FALSE),0)'
            cell.number_format = usd_format
            cell.border = thin_border
        
        # M: Total Activity USD = SUM(E:L)
        cell = ws.cell(row=row, column=13)
        cell.value = f'=SUM(E{row}:L{row})'
        cell.number_format = usd_format
        cell.border = thin_border
        
        # N: Expected USD = D + M
        cell = ws.cell(row=row, column=14)
        cell.value = f'=D{row}+M{row}'
        cell.number_format = usd_format
        cell.border = thin_border
        
        # O: Actual USD = Token Actual * End Price
        cell = ws.cell(row=row, column=15)
        cell.value = f'=O{token_row}*IFERROR(VLOOKUP(C{row},Pricing!$A$9:$D$100,4,FALSE),0)'
        cell.number_format = usd_format
        cell.border = thin_border
        
        # P: Variance USD = O - N
        cell = ws.cell(row=row, column=16)
        cell.value = f'=O{row}-N{row}'
        cell.number_format = usd_format
        cell.border = thin_border
    
    usd_data_end = usd_data_start + len(account_assets) - 1
    
    # USD Totals
    usd_totals_row = usd_data_end + 2
    ws.cell(row=usd_totals_row, column=1, value='USD TOTALS').font = Font(bold=True)
    for col in range(4, 17):
        col_letter = get_column_letter(col)
        cell = ws.cell(row=usd_totals_row, column=col)
        cell.value = f'=SUM({col_letter}{usd_data_start}:{col_letter}{usd_data_end})'
        cell.number_format = usd_format
        cell.font = Font(bold=True)
        cell.border = thin_border
    
    # =========================================================================
    # P&L RECONCILIATION SECTION
    # =========================================================================
    pnl_section = usd_totals_row + 3
    ws.cell(row=pnl_section, column=1, value='P&L RECONCILIATION').font = Font(bold=True, size=12)
    
    ws.cell(row=pnl_section + 2, column=1, value='Calculated P&L (USD):').font = Font(bold=True)
    ws.cell(row=pnl_section + 2, column=2, value=f'=E{usd_totals_row}+F{usd_totals_row}+G{usd_totals_row}+H{usd_totals_row}').number_format = usd_format
    
    ws.cell(row=pnl_section + 3, column=1, value='  Spot P&L:')
    ws.cell(row=pnl_section + 3, column=2, value=f'=E{usd_totals_row}').number_format = usd_format
    
    ws.cell(row=pnl_section + 4, column=1, value='  Spot Fees:')
    ws.cell(row=pnl_section + 4, column=2, value=f'=F{usd_totals_row}').number_format = usd_format
    
    ws.cell(row=pnl_section + 5, column=1, value='  UM Futures Fees:')
    ws.cell(row=pnl_section + 5, column=2, value=f'=G{usd_totals_row}').number_format = usd_format
    
    ws.cell(row=pnl_section + 6, column=1, value='  Funding:')
    ws.cell(row=pnl_section + 6, column=2, value=f'=H{usd_totals_row}').number_format = usd_format
    
    ws.cell(row=pnl_section + 8, column=1, value='PDF Report P&L:').font = Font(bold=True)
    ws.cell(row=pnl_section + 8, column=2, value='[Enter from PDF]').font = Font(italic=True, color='999999')
    
    ws.cell(row=pnl_section + 9, column=1, value='Variance:')
    ws.cell(row=pnl_section + 9, column=2, value=f'=B{pnl_section + 2}-B{pnl_section + 8}').number_format = usd_format
    
    # Column widths
    col_widths = [18, 12, 8] + [14] * 13
    for col, width in enumerate(col_widths, 1):
        ws.column_dimensions[get_column_letter(col)].width = width
    
    # Move Full Detail to first position
    wb.move_sheet(ws, offset=-len(wb.sheetnames)+1)
    
    # Save
    wb.save(output_path)
    print(f"Report saved to: {output_path}")


def main():
    parser = argparse.ArgumentParser(description='Generate Binance Quantity Walk v3 (Fully Formulaic)')
    parser.add_argument('--month', type=str, required=True, help='Month in YYYY-MM format')
    
    args = parser.parse_args()
    
    # Parse month
    year, month = map(int, args.month.split('-'))
    month_start = pd.Timestamp(year=year, month=month, day=1)
    if month == 12:
        month_end = pd.Timestamp(year=year+1, month=1, day=1) - timedelta(days=1)
    else:
        month_end = pd.Timestamp(year=year, month=month+1, day=1) - timedelta(days=1)
    month_end = month_end.replace(hour=23, minute=59, second=59)
    
    print(f"Building Quantity Walk v3 for {args.month}")
    print(f"  Period: {month_start.date()} to {month_end.date()}")
    print()
    
    # Load data with metadata
    data, metadata = load_raw_data_with_metadata(month_start, month_end)
    
    # Get unique assets for pricing
    account_assets = get_unique_account_assets(data)
    unique_assets = sorted(set(aa[1] for aa in account_assets))
    
    # Get prices
    print("\nFetching prices from CoinGecko...")
    load_price_cache()
    prices_data = {}
    for asset in unique_assets:
        price_start, source_start = get_coingecko_price(asset, month_start)
        price_end, source_end = get_coingecko_price(asset, month_end)
        prices_data[asset] = {
            'start': price_start if price_start else 0,
            'end': price_end if price_end else 0,
            'source': source_end if source_end else 'Unknown',
        }
        if price_start:
            print(f"  {asset}: ${price_start:,.2f} -> ${price_end:,.2f}")
    
    # Output path
    month_names = ['January', 'February', 'March', 'April', 'May', 'June',
                  'July', 'August', 'September', 'October', 'November', 'December']
    month_name = month_names[month - 1]
    month_folder = os.path.join(BASE_PATH, f'{month:02d}. {month_name}')
    os.makedirs(month_folder, exist_ok=True)
    output_path = os.path.join(month_folder, f'Binance_Quantity_Walk_{month_name[:3]}{year}.xlsx')
    
    # Create report
    print("\nGenerating Excel report...")
    create_excel_report(data, metadata, prices_data, args.month, month_start, month_end, output_path)
    
    # Variance check - load workbook and calculate totals
    print("\n" + "=" * 60)
    print("VARIANCE CHECK (Col P = Variance USD)")
    print("=" * 60)
    
    from openpyxl import load_workbook as load_wb
    wb_check = load_wb(output_path, data_only=False)
    ws_check = wb_check['Full Detail']
    
    # Find USD data section
    usd_start = None
    usd_end = None
    for row in range(1, ws_check.max_row + 1):
        val = ws_check.cell(row=row, column=1).value
        if val == 'Account' and ws_check.cell(row=row, column=4).value == 'Opening (USD)':
            usd_start = row + 1
        if val == 'USD TOTALS':
            usd_end = row - 1
            break
    
    if usd_start and usd_end:
        print(f"USD data rows: {usd_start} to {usd_end}")
        
        # The workbook contains formulas, not values yet
        # We need to provide calculated variances from our data
        print("\nTo see calculated variances, open the Excel file.")
        print("Excel will evaluate all formulas automatically.")
        print(f"\nReport: {output_path}")
        
        # Check key metrics from raw data for validation
        total_deposits = data.get('deposits', pd.DataFrame()).get('Transfer Amount', pd.Series()).sum()
        total_withdrawals = data.get('withdrawals', pd.DataFrame()).get('Withdraw Amount', pd.Series()).sum()
        total_funding = data.get('funding_fees', pd.DataFrame()).get('Funding Fee', pd.Series()).sum()
        
        print(f"\n--- RAW DATA TOTALS (for validation) ---")
        print(f"Total Deposits:    {total_deposits:,.2f}")
        print(f"Total Withdrawals: {total_withdrawals:,.2f}")
        print(f"Total Funding:     {total_funding:,.2f}")
        
        if 'spot_trades' in data and len(data['spot_trades']) > 0:
            df_spot = data['spot_trades']
            total_spot_fees = df_spot['Fee'].sum()
            print(f"Total Spot Fees:   {total_spot_fees:,.6f}")
        
        if 'um_trades' in data and len(data['um_trades']) > 0:
            df_um = data['um_trades']
            total_um_fees = df_um['Fee'].sum()
            print(f"Total UM Fees:     {total_um_fees:,.6f}")
    
    print("\n" + "=" * 60)
    print("COMPLETE - All values are formulaic!")
    print("=" * 60)
    print("\nOpen the Excel file to see calculated variances.")
    print("Large variances in Col P indicate missing/incorrect data.")


if __name__ == '__main__':
    main()
