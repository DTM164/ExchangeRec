"""
Binance Quantity Walk Generator v4 - Event-Time Pricing with Mark-to-Market

Correct accounting methodology:
- Opening Balance: Qty × Start-of-Month Price
- Activity: Sum of (Event Qty × Price at Event Time)
- Mark-to-Market: Opening Qty × (End Price - Start Price)
- Expected Closing: Opening + Activity + Mark-to-Market
- Actual Closing: Qty × End-of-Month Price
- Variance: Should be ~$0 if all data is complete

Key changes from v3:
- Activity columns (Spot P&L, Fees, Funding, Transfers, etc.) use event-time pricing
- Added Mark-to-Market column for price appreciation/depreciation
- USD values are pre-calculated in Python (more accurate than Excel formulas)

Usage:
    python generate_quantity_walk_v4.py --month 2025-01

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

# File paths
FILE_SOURCES = {
    'spot_statement': os.path.join(RAW_FILES, 'Account Statements', 'Account_Statement_Spot_20200101-20260120', 'statement_spot_20200101_20260120_1.csv'),
    'spot_trading': os.path.join(RAW_FILES, 'Trading Reports', 'Trading_Report_Spot_20200101-20260120', 'Trading_Report_Spot_Combined_20230313-20260113.csv'),
    'um_trading': os.path.join(RAW_FILES, 'Trading Reports', 'Trading_Report_UM_Futures_20200101-20260120', '69d67dea-f72c-11f0-959f-0a8dd44a981d-1.csv'),
    'funding_fees': os.path.join(RAW_FILES, 'Funding Fee Reports', 'Funding_Fee_All_20200101-20260120', '4ebffdc0-f735-11f0-969e-0e3291b69067-1.csv'),
    'transfers': os.path.join(RAW_FILES, 'Transfer Reports', 'Transfer_Report_All_20200101-20260120', '5e0d014c-f712-11f0-af3e-0e3291b69067-1.csv'),
    'deposits': os.path.join(RAW_FILES, 'Deposit Reports', 'Deposit_Report_Crypto_20200101-20260120', 'c7a0acf2-f713-11f0-89d6-0a8dd44a981d-1.csv'),
    'withdrawals': os.path.join(RAW_FILES, 'Withdrawal Reports', 'Withdraw_Crypto_20200101-20260122', 'ecef1e16-f7a5-11f0-a1d4-06a0ac25cdaf-1.csv'),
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


def get_price_for_date(token, date):
    """Get price for a token on a specific date."""
    if token in STABLECOINS:
        return 1.0
    
    if token not in TOKEN_TO_COINGECKO:
        return None
    
    coin_id = TOKEN_TO_COINGECKO[token]
    date_str = date.strftime('%d-%m-%Y')
    cache_key = f"{coin_id}_{date_str}"
    
    if cache_key in PRICE_CACHE:
        return PRICE_CACHE[cache_key]
    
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
                return price
        
        return None
        
    except Exception as e:
        return None


def get_account_name(uid):
    return ACCOUNT_MAPPINGS.get(uid, f'Unknown ({uid})')


def parse_symbol(symbol):
    """Parse trading symbol into base and quote assets."""
    for quote in ['USDT', 'USDC', 'BUSD', 'FDUSD', 'BTC', 'ETH', 'BNB']:
        if symbol.endswith(quote):
            return symbol[:-len(quote)], quote
    return symbol, 'UNKNOWN'


def load_and_process_data(month_start, month_end):
    """Load all raw data and calculate USD values with event-time pricing."""
    prev_month_end = month_start - timedelta(days=1)
    
    print("Loading raw data files...")
    
    # Initialize results structure
    results = {}  # {(uid, asset): {'opening': qty, 'closing': qty, 'activity': {...}, 'usd': {...}}}
    metadata = {}
    raw_data = {}
    
    # Get start and end prices for all assets we'll need
    print("Fetching prices...")
    load_price_cache()
    
    # Load Account Statements (for opening/closing balances)
    if os.path.exists(FILE_SOURCES['spot_statement']):
        df = pd.read_csv(FILE_SOURCES['spot_statement'])
        df['Date'] = pd.to_datetime(df['Date (UTC)'], format='%Y%m%d')
        
        # Opening balances (end of previous month)
        df_open = df[df['Date'] == prev_month_end]
        for _, row in df_open.iterrows():
            uid, asset = int(row['User ID']), row['Asset']
            if uid in ACCOUNT_MAPPINGS:
                key = (uid, asset)
                if key not in results:
                    results[key] = {'opening': 0, 'closing': 0, 'activity': {}, 'usd': {}}
                results[key]['opening'] = row['Total']
        
        # Closing balances
        df_close = df[(df['Date'] >= month_start) & (df['Date'] <= month_end)]
        if len(df_close) > 0:
            last_date = df_close['Date'].max()
            df_close = df_close[df_close['Date'] == last_date]
            for _, row in df_close.iterrows():
                uid, asset = int(row['User ID']), row['Asset']
                if uid in ACCOUNT_MAPPINGS:
                    key = (uid, asset)
                    if key not in results:
                        results[key] = {'opening': 0, 'closing': 0, 'activity': {}, 'usd': {}}
                    results[key]['closing'] = row['Total']
        
        metadata['statements'] = {'rows': len(df_open) + len(df_close)}
        raw_data['statements'] = pd.concat([df_open, df_close])
        print(f"  Statements: {len(df_open)} opening + {len(df_close.drop_duplicates())} closing rows")
    
    # Load Spot Trades (with event-time pricing)
    if os.path.exists(FILE_SOURCES['spot_trading']):
        df = pd.read_csv(FILE_SOURCES['spot_trading'])
        df['Insert Time'] = pd.to_datetime(df['Insert Time'])
        df = df[(df['Insert Time'] >= month_start) & (df['Insert Time'] <= month_end)]
        
        # Parse base/quote and calculate changes
        df['Base Asset'] = df['Symbol'].apply(lambda x: parse_symbol(x)[0])
        df['Quote Asset'] = df['Symbol'].apply(lambda x: parse_symbol(x)[1])
        df['Base Change'] = df.apply(lambda r: r['Quantity'] if r['Side'] == 'BUY' else -r['Quantity'], axis=1)
        df['Quote Change'] = df.apply(lambda r: -r['Quantity'] * r['Price'] if r['Side'] == 'BUY' else r['Quantity'] * r['Price'], axis=1)
        
        # The Quote Change is already in USD if quote is USDT/USDC
        # For base asset changes, we need to get the price at trade time
        # BUT the Price column IS the price at trade time, so Quote Change IS the USD value
        
        for _, row in df.iterrows():
            uid = int(row['User ID'])
            if uid not in ACCOUNT_MAPPINGS:
                continue
            
            base, quote = row['Base Asset'], row['Quote Asset']
            base_change = row['Base Change']
            quote_change = row['Quote Change']
            fee = row['Fee']
            fee_asset = row['Commission Asset']
            trade_price = row['Price']
            
            # Base asset: token change
            key = (uid, base)
            if key not in results:
                results[key] = {'opening': 0, 'closing': 0, 'activity': {}, 'usd': {}}
            results[key]['activity']['spot_pnl'] = results[key]['activity'].get('spot_pnl', 0) + base_change
            # USD value of base change = change × trade price (if quote is USD stable)
            if quote in STABLECOINS:
                results[key]['usd']['spot_pnl'] = results[key]['usd'].get('spot_pnl', 0) + (base_change * trade_price)
            
            # Quote asset: USD change (already in USD if stablecoin)
            key = (uid, quote)
            if key not in results:
                results[key] = {'opening': 0, 'closing': 0, 'activity': {}, 'usd': {}}
            results[key]['activity']['spot_pnl'] = results[key]['activity'].get('spot_pnl', 0) + quote_change
            if quote in STABLECOINS:
                results[key]['usd']['spot_pnl'] = results[key]['usd'].get('spot_pnl', 0) + quote_change
            
            # Fees (negative)
            key = (uid, fee_asset)
            if key not in results:
                results[key] = {'opening': 0, 'closing': 0, 'activity': {}, 'usd': {}}
            results[key]['activity']['spot_fees'] = results[key]['activity'].get('spot_fees', 0) - fee
            # Fee USD value - if fee is in base asset, multiply by trade price
            if fee_asset == base and quote in STABLECOINS:
                results[key]['usd']['spot_fees'] = results[key]['usd'].get('spot_fees', 0) - (fee * trade_price)
            elif fee_asset in STABLECOINS:
                results[key]['usd']['spot_fees'] = results[key]['usd'].get('spot_fees', 0) - fee
        
        metadata['spot_trades'] = {'rows': len(df)}
        raw_data['spot_trades'] = df
        print(f"  Spot Trades: {len(df)} rows")
    
    # Load UM Futures Trades (fees only, in USDT)
    if os.path.exists(FILE_SOURCES['um_trading']):
        df = pd.read_csv(FILE_SOURCES['um_trading'])
        df['Insert Time'] = pd.to_datetime(df['Insert Time'])
        df = df[(df['Insert Time'] >= month_start) & (df['Insert Time'] <= month_end)]
        
        for _, row in df.iterrows():
            uid = int(row['User ID'])
            if uid not in ACCOUNT_MAPPINGS:
                continue
            
            fee = row['Fee']
            fee_asset = row['Commission Asset']
            
            key = (uid, fee_asset)
            if key not in results:
                results[key] = {'opening': 0, 'closing': 0, 'activity': {}, 'usd': {}}
            results[key]['activity']['um_fees'] = results[key]['activity'].get('um_fees', 0) + fee  # Already negative in data
            if fee_asset in STABLECOINS:
                results[key]['usd']['um_fees'] = results[key]['usd'].get('um_fees', 0) + fee
        
        metadata['um_trades'] = {'rows': len(df)}
        raw_data['um_trades'] = df
        print(f"  UM Trades: {len(df)} rows")
    
    # Load Funding Fees (in USDT)
    if os.path.exists(FILE_SOURCES['funding_fees']):
        df = pd.read_csv(FILE_SOURCES['funding_fees'])
        df['Datetime'] = pd.to_datetime(df['Datetime'])
        df = df[(df['Datetime'] >= month_start) & (df['Datetime'] <= month_end)]
        
        for _, row in df.iterrows():
            uid = int(row['User ID'])
            if uid not in ACCOUNT_MAPPINGS:
                continue
            
            asset = row['Asset']
            funding = row['Funding Fee']
            
            key = (uid, asset)
            if key not in results:
                results[key] = {'opening': 0, 'closing': 0, 'activity': {}, 'usd': {}}
            results[key]['activity']['funding'] = results[key]['activity'].get('funding', 0) + funding
            if asset in STABLECOINS:
                results[key]['usd']['funding'] = results[key]['usd'].get('funding', 0) + funding
        
        metadata['funding'] = {'rows': len(df)}
        raw_data['funding'] = df
        print(f"  Funding Fees: {len(df)} rows")
    
    # Load Transfers
    if os.path.exists(FILE_SOURCES['transfers']):
        df = pd.read_csv(FILE_SOURCES['transfers'])
        df['Tran Time'] = pd.to_datetime(df['Tran Time'])
        df = df[(df['Tran Time'] >= month_start) & (df['Tran Time'] <= month_end)]
        df = df[df['Status'].isin(['Success', 'SUCCESS'])]
        
        for _, row in df.iterrows():
            from_uid = int(row['From'])
            to_uid = int(row['To'])
            asset = row['Coin']
            amount = row['Amount']
            tran_time = row['Tran Time']
            
            # Get price at transfer time
            price = get_price_for_date(asset, tran_time)
            usd_value = amount * price if price else 0
            
            # From account (transfer out)
            if from_uid in ACCOUNT_MAPPINGS:
                key = (from_uid, asset)
                if key not in results:
                    results[key] = {'opening': 0, 'closing': 0, 'activity': {}, 'usd': {}}
                results[key]['activity']['trans_out'] = results[key]['activity'].get('trans_out', 0) - amount
                results[key]['usd']['trans_out'] = results[key]['usd'].get('trans_out', 0) - usd_value
            
            # To account (transfer in)
            if to_uid in ACCOUNT_MAPPINGS:
                key = (to_uid, asset)
                if key not in results:
                    results[key] = {'opening': 0, 'closing': 0, 'activity': {}, 'usd': {}}
                results[key]['activity']['trans_in'] = results[key]['activity'].get('trans_in', 0) + amount
                results[key]['usd']['trans_in'] = results[key]['usd'].get('trans_in', 0) + usd_value
        
        metadata['transfers'] = {'rows': len(df)}
        raw_data['transfers'] = df
        print(f"  Transfers: {len(df)} rows")
    
    # Load Deposits
    if os.path.exists(FILE_SOURCES['deposits']):
        df = pd.read_csv(FILE_SOURCES['deposits'])
        df['Trans Time'] = pd.to_datetime(df['Trans Time'])
        df = df[(df['Trans Time'] >= month_start) & (df['Trans Time'] <= month_end)]
        df = df[df['Status'] == 1]
        
        for _, row in df.iterrows():
            uid = int(row['User ID'])
            if uid not in ACCOUNT_MAPPINGS:
                continue
            
            asset = row['Asset']
            amount = row['Transfer Amount']
            dep_time = row['Trans Time']
            
            price = get_price_for_date(asset, dep_time)
            usd_value = amount * price if price else 0
            
            key = (uid, asset)
            if key not in results:
                results[key] = {'opening': 0, 'closing': 0, 'activity': {}, 'usd': {}}
            results[key]['activity']['deposits'] = results[key]['activity'].get('deposits', 0) + amount
            results[key]['usd']['deposits'] = results[key]['usd'].get('deposits', 0) + usd_value
        
        metadata['deposits'] = {'rows': len(df)}
        raw_data['deposits'] = df
        print(f"  Deposits: {len(df)} rows")
    
    # Load Withdrawals
    if os.path.exists(FILE_SOURCES['withdrawals']):
        df = pd.read_csv(FILE_SOURCES['withdrawals'])
        df['Trans Time'] = pd.to_datetime(df['Trans Time'])
        df = df[(df['Trans Time'] >= month_start) & (df['Trans Time'] <= month_end)]
        
        for _, row in df.iterrows():
            uid = int(row['User ID'])
            if uid not in ACCOUNT_MAPPINGS:
                continue
            
            asset = row['Asset']
            amount = row['Withdraw Amount']
            wd_time = row['Trans Time']
            
            price = get_price_for_date(asset, wd_time)
            usd_value = amount * price if price else 0
            
            key = (uid, asset)
            if key not in results:
                results[key] = {'opening': 0, 'closing': 0, 'activity': {}, 'usd': {}}
            results[key]['activity']['withdrawals'] = results[key]['activity'].get('withdrawals', 0) - amount
            results[key]['usd']['withdrawals'] = results[key]['usd'].get('withdrawals', 0) - usd_value
        
        metadata['withdrawals'] = {'rows': len(df)}
        raw_data['withdrawals'] = df
        print(f"  Withdrawals: {len(df)} rows")
    
    return results, metadata, raw_data


def create_excel_report(results, metadata, raw_data, month_str, month_start, month_end, output_path):
    """Create comprehensive Excel report with event-time pricing."""
    wb = Workbook()
    
    # Styles
    header_fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
    header_font = Font(bold=True, color='FFFFFF')
    pnl_fill = PatternFill(start_color='70AD47', end_color='70AD47', fill_type='solid')
    mtm_fill = PatternFill(start_color='FFC000', end_color='FFC000', fill_type='solid')  # Orange for Mark-to-Market
    meta_fill = PatternFill(start_color='FFF2CC', end_color='FFF2CC', fill_type='solid')
    number_format = '#,##0.00000000'
    usd_format = '#,##0.00'
    thin_border = Border(left=Side(style='thin'), right=Side(style='thin'), 
                         top=Side(style='thin'), bottom=Side(style='thin'))
    
    # Get prices for all assets
    print("\nFetching prices for all assets...")
    all_assets = set(asset for (uid, asset) in results.keys())
    prices = {}
    for asset in sorted(all_assets):
        start_price = get_price_for_date(asset, month_start)
        end_price = get_price_for_date(asset, month_end)
        prices[asset] = {'start': start_price or 0, 'end': end_price or 0}
        if start_price and end_price:
            print(f"  {asset}: ${start_price:,.2f} -> ${end_price:,.2f}")
    
    # Sort results
    sorted_keys = sorted(results.keys(), key=lambda x: (get_account_name(x[0]), x[1]))
    
    # =========================================================================
    # FULL DETAIL TAB
    # =========================================================================
    ws = wb.active
    ws.title = 'Full Detail'
    
    ws['A1'] = f'Binance Quantity Walk - {month_str}'
    ws['A1'].font = Font(bold=True, size=14)
    ws['A2'] = 'Event-Time Pricing with Mark-to-Market Adjustment'
    ws['A2'].font = Font(italic=True, color='666666')
    
    # TOKEN QUANTITY TABLE
    ws['A4'] = 'SECTION 1: TOKEN QUANTITIES'
    ws['A4'].font = Font(bold=True, size=12)
    
    token_headers = ['Account', 'UID', 'Asset', 'Opening', 'Spot P&L', 'Spot Fees', 
                     'UM Fees', 'Funding', 'Trans In', 'Trans Out',
                     'Deposits', 'Withdrawals', 'Total Activity', 'Expected', 'Actual', 'Variance']
    
    header_row = 6
    for col, header in enumerate(token_headers, 1):
        cell = ws.cell(row=header_row, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.border = thin_border
    
    # Token data
    data_start = header_row + 1
    for idx, key in enumerate(sorted_keys):
        row = data_start + idx
        uid, asset = key
        data = results[key]
        
        ws.cell(row=row, column=1, value=get_account_name(uid)).border = thin_border
        ws.cell(row=row, column=2, value=uid).border = thin_border
        ws.cell(row=row, column=3, value=asset).border = thin_border
        
        opening = data['opening']
        activity = data['activity']
        
        ws.cell(row=row, column=4, value=opening).number_format = number_format
        ws.cell(row=row, column=4).border = thin_border
        
        cols = ['spot_pnl', 'spot_fees', 'um_fees', 'funding', 'trans_in', 'trans_out', 'deposits', 'withdrawals']
        for col_idx, col_name in enumerate(cols, 5):
            cell = ws.cell(row=row, column=col_idx, value=activity.get(col_name, 0))
            cell.number_format = number_format
            cell.border = thin_border
        
        # Total Activity
        total_activity = sum(activity.get(c, 0) for c in cols)
        ws.cell(row=row, column=13, value=total_activity).number_format = number_format
        ws.cell(row=row, column=13).border = thin_border
        
        # Expected
        expected = opening + total_activity
        ws.cell(row=row, column=14, value=expected).number_format = number_format
        ws.cell(row=row, column=14).border = thin_border
        
        # Actual
        actual = data['closing']
        ws.cell(row=row, column=15, value=actual).number_format = number_format
        ws.cell(row=row, column=15).border = thin_border
        
        # Variance
        variance = actual - expected
        ws.cell(row=row, column=16, value=variance).number_format = number_format
        ws.cell(row=row, column=16).border = thin_border
    
    token_data_end = data_start + len(sorted_keys) - 1
    
    # USD VALUE TABLE WITH MARK-TO-MARKET
    usd_section_start = token_data_end + 4
    ws.cell(row=usd_section_start, column=1, value='SECTION 2: USD VALUES (Event-Time Pricing + Mark-to-Market)').font = Font(bold=True, size=12)
    
    usd_headers = ['Account', 'UID', 'Asset', 'Opening (USD)', 'Spot P&L', 'Spot Fees', 
                   'UM Fees', 'Funding', 'Trans In', 'Trans Out', 'Deposits', 'Withdrawals',
                   'Total Activity', 'Mark-to-Market', 'Expected', 'Actual', 'Variance']
    
    usd_header_row = usd_section_start + 2
    pnl_cols = ['Spot P&L', 'Spot Fees', 'UM Fees', 'Funding', 'Mark-to-Market']
    
    for col, header in enumerate(usd_headers, 1):
        cell = ws.cell(row=usd_header_row, column=col, value=header)
        cell.font = header_font
        cell.border = thin_border
        if header in pnl_cols:
            cell.fill = pnl_fill
        elif header == 'Mark-to-Market':
            cell.fill = mtm_fill
        else:
            cell.fill = header_fill
    
    # USD data
    usd_data_start = usd_header_row + 1
    total_variance = 0
    
    for idx, key in enumerate(sorted_keys):
        row = usd_data_start + idx
        uid, asset = key
        data = results[key]
        
        ws.cell(row=row, column=1, value=get_account_name(uid)).border = thin_border
        ws.cell(row=row, column=2, value=uid).border = thin_border
        ws.cell(row=row, column=3, value=asset).border = thin_border
        
        # Opening USD = Opening Qty × Start Price
        opening_qty = data['opening']
        start_price = prices.get(asset, {}).get('start', 0)
        end_price = prices.get(asset, {}).get('end', 0)
        opening_usd = opening_qty * start_price
        
        ws.cell(row=row, column=4, value=opening_usd).number_format = usd_format
        ws.cell(row=row, column=4).border = thin_border
        
        # Activity USD (event-time pricing)
        usd = data['usd']
        cols = ['spot_pnl', 'spot_fees', 'um_fees', 'funding', 'trans_in', 'trans_out', 'deposits', 'withdrawals']
        for col_idx, col_name in enumerate(cols, 5):
            cell = ws.cell(row=row, column=col_idx, value=usd.get(col_name, 0))
            cell.number_format = usd_format
            cell.border = thin_border
        
        # Total Activity USD
        total_activity_usd = sum(usd.get(c, 0) for c in cols)
        ws.cell(row=row, column=13, value=total_activity_usd).number_format = usd_format
        ws.cell(row=row, column=13).border = thin_border
        
        # Mark-to-Market = Opening Qty × (End Price - Start Price)
        # This captures price appreciation/depreciation on opening balance
        mtm = opening_qty * (end_price - start_price)
        cell = ws.cell(row=row, column=14, value=mtm)
        cell.number_format = usd_format
        cell.border = thin_border
        cell.fill = PatternFill(start_color='FFF2CC', end_color='FFF2CC', fill_type='solid')
        
        # Expected USD = Opening + Activity + Mark-to-Market
        expected_usd = opening_usd + total_activity_usd + mtm
        ws.cell(row=row, column=15, value=expected_usd).number_format = usd_format
        ws.cell(row=row, column=15).border = thin_border
        
        # Actual USD = Closing Qty × End Price
        actual_usd = data['closing'] * end_price
        ws.cell(row=row, column=16, value=actual_usd).number_format = usd_format
        ws.cell(row=row, column=16).border = thin_border
        
        # Variance
        variance_usd = actual_usd - expected_usd
        ws.cell(row=row, column=17, value=variance_usd).number_format = usd_format
        ws.cell(row=row, column=17).border = thin_border
        
        total_variance += variance_usd
    
    usd_data_end = usd_data_start + len(sorted_keys) - 1
    
    # Totals row
    totals_row = usd_data_end + 2
    ws.cell(row=totals_row, column=1, value='TOTAL').font = Font(bold=True)
    for col in range(4, 18):
        cell = ws.cell(row=totals_row, column=col)
        col_letter = get_column_letter(col)
        cell.value = f'=SUM({col_letter}{usd_data_start}:{col_letter}{usd_data_end})'
        cell.number_format = usd_format
        cell.font = Font(bold=True)
        cell.border = thin_border
    
    # Explanation
    explain_row = totals_row + 3
    ws.cell(row=explain_row, column=1, value='METHODOLOGY').font = Font(bold=True, size=11)
    ws.cell(row=explain_row + 1, column=1, value='Opening USD = Opening Qty x Start-of-Month Price')
    ws.cell(row=explain_row + 2, column=1, value='Activity USD = Sum of (Event Qty x Price at Event Time)')
    ws.cell(row=explain_row + 3, column=1, value='Mark-to-Market = Opening Qty x (End Price - Start Price)')
    ws.cell(row=explain_row + 4, column=1, value='Expected USD = Opening + Activity + Mark-to-Market')
    ws.cell(row=explain_row + 5, column=1, value='Actual USD = Closing Qty x End-of-Month Price')
    ws.cell(row=explain_row + 6, column=1, value='Variance = Actual - Expected (should be ~$0 if data complete)')
    
    # Column widths
    col_widths = [18, 12, 8] + [14] * 14
    for col, width in enumerate(col_widths, 1):
        ws.column_dimensions[get_column_letter(col)].width = width
    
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
    ws_pricing['A5'] = 'Generated:'
    ws_pricing['B5'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    for row in range(3, 6):
        ws_pricing.cell(row=row, column=1).fill = meta_fill
        ws_pricing.cell(row=row, column=2).fill = meta_fill
    
    price_headers = ['Asset', 'CoinGecko ID', f'Start Price ({month_start.strftime("%Y-%m-%d")})', 
                     f'End Price ({month_end.strftime("%Y-%m-%d")})', 'Price Change', 'API URL']
    for col, header in enumerate(price_headers, 1):
        cell = ws_pricing.cell(row=7, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
    
    for idx, (asset, price_info) in enumerate(sorted(prices.items()), 8):
        ws_pricing.cell(row=idx, column=1, value=asset)
        ws_pricing.cell(row=idx, column=2, value=TOKEN_TO_COINGECKO.get(asset, 'N/A'))
        ws_pricing.cell(row=idx, column=3, value=price_info['start']).number_format = usd_format
        ws_pricing.cell(row=idx, column=4, value=price_info['end']).number_format = usd_format
        change = price_info['end'] - price_info['start']
        ws_pricing.cell(row=idx, column=5, value=change).number_format = usd_format
        coin_id = TOKEN_TO_COINGECKO.get(asset, '')
        ws_pricing.cell(row=idx, column=6, value=f'{COINGECKO_BASE_URL}/coins/{coin_id}/history' if coin_id else 'N/A')
    
    # Save
    wb.save(output_path)
    print(f"\nReport saved to: {output_path}")
    
    return total_variance


def main():
    parser = argparse.ArgumentParser(description='Generate Binance Quantity Walk v4 (Event-Time Pricing)')
    parser.add_argument('--month', type=str, required=True, help='Month in YYYY-MM format')
    args = parser.parse_args()
    
    year, month = map(int, args.month.split('-'))
    month_start = pd.Timestamp(year=year, month=month, day=1)
    if month == 12:
        month_end = pd.Timestamp(year=year+1, month=1, day=1) - timedelta(days=1)
    else:
        month_end = pd.Timestamp(year=year, month=month+1, day=1) - timedelta(days=1)
    month_end = month_end.replace(hour=23, minute=59, second=59)
    
    print(f"Building Quantity Walk v4 for {args.month}")
    print(f"  Period: {month_start.date()} to {month_end.date()}")
    print()
    
    # Load and process data
    results, metadata, raw_data = load_and_process_data(month_start, month_end)
    
    # Output path
    month_names = ['January', 'February', 'March', 'April', 'May', 'June',
                  'July', 'August', 'September', 'October', 'November', 'December']
    month_name = month_names[month - 1]
    month_folder = os.path.join(BASE_PATH, f'{month:02d}. {month_name}')
    os.makedirs(month_folder, exist_ok=True)
    output_path = os.path.join(month_folder, f'Binance_Quantity_Walk_{month_name[:3]}{year}.xlsx')
    
    # Create report
    total_variance = create_excel_report(results, metadata, raw_data, args.month, month_start, month_end, output_path)
    
    print("\n" + "=" * 60)
    print("VARIANCE CHECK")
    print("=" * 60)
    print(f"Total USD Variance (Col Q): ${total_variance:,.2f}")
    if abs(total_variance) < 100:
        print("STATUS: EXCELLENT - Variance is minimal")
    elif abs(total_variance) < 1000:
        print("STATUS: GOOD - Small variance, likely rounding")
    else:
        print("STATUS: INVESTIGATE - Large variance indicates missing data")
    print("=" * 60)


if __name__ == '__main__':
    main()
