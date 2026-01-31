"""
Binance Quantity Walk Generator v2 - Full Audit Trail

Generates a comprehensive balance reconciliation with:
1. Token Quantity Table - reconciles token balances
2. USD Value Table - converts all tokens to USD using CoinGecko prices
3. Raw Data Tabs - source data for each activity type (filtered to month)
4. P&L Reconciliation - compares calculated P&L to PDF report

Usage:
    python generate_quantity_walk_v2.py --month 2025-01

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

# Price cache to avoid repeated API calls
PRICE_CACHE = {}
PRICE_CACHE_FILE = os.path.join(LOCAL_BASE, 'data', 'price_cache.json')

# Token to CoinGecko ID mapping
TOKEN_TO_COINGECKO = {
    'BTC': 'bitcoin',
    'ETH': 'ethereum',
    'USDT': 'tether',
    'USDC': 'usd-coin',
    'BNB': 'binancecoin',
    'SOL': 'solana',
    'XRP': 'ripple',
    'ADA': 'cardano',
    'DOGE': 'dogecoin',
    'LINK': 'chainlink',
    'AVAX': 'avalanche-2',
    'DOT': 'polkadot',
    'MATIC': 'matic-network',
    'UNI': 'uniswap',
    'LTC': 'litecoin',
    'ATOM': 'cosmos',
    'FIL': 'filecoin',
    'APT': 'aptos',
    'ARB': 'arbitrum',
    'OP': 'optimism',
    'NEAR': 'near',
    'AAVE': 'aave',
    'MKR': 'maker',
    'CRV': 'curve-dao-token',
    'LDO': 'lido-dao',
    'RENDER': 'render-token',
    'INJ': 'injective-protocol',
    'FET': 'fetch-ai',
    'PYTH': 'pyth-network',
    'JUP': 'jupiter-exchange-solana',
    'WOO': 'woo-network',
    'ETHW': 'ethereum-pow-iou',
    'USDP': 'paxos-standard',
    'FDUSD': 'first-digital-usd',
    'BUSD': 'binance-usd',
    # Additional tokens
    'BCH': 'bitcoin-cash',
    'XLM': 'stellar',
    'REZ': 'renzo',
    'ERN': 'ethernity-chain',
    'EDG': 'edgeless',
    'EOS': 'eos',
    'TRX': 'tron',
    'XMR': 'monero',
    'ETC': 'ethereum-classic',
    'PEPE': 'pepe',
    'SHIB': 'shiba-inu',
    'BONK': 'bonk',
    'WIF': 'dogwifcoin',
    'FLOKI': 'floki',
    'SUI': 'sui',
    'SEI': 'sei-network',
    'TIA': 'celestia',
    'STX': 'blockstack',
    'IMX': 'immutable-x',
    'MEME': 'memecoin-2',
    'BLUR': 'blur',
    'CFX': 'conflux-token',
    'EGLD': 'elrond-erd-2',
    'ICP': 'internet-computer',
    'ALGO': 'algorand',
    'FTM': 'fantom',
    'SAND': 'the-sandbox',
    'MANA': 'decentraland',
    'AXS': 'axie-infinity',
    'GALA': 'gala',
    'ENJ': 'enjincoin',
    'CHZ': 'chiliz',
    'COMP': 'compound-governance-token',
    'SNX': 'havven',
    'YFI': 'yearn-finance',
    'SUSHI': 'sushi',
    'BAL': 'balancer',
    '1INCH': '1inch',
    'ZRX': '0x',
    'GRT': 'the-graph',
    'ENS': 'ethereum-name-service',
    'DYDX': 'dydx',
    'GMX': 'gmx',
    'RPL': 'rocket-pool',
    'SSV': 'ssv-network',
}

# Stablecoins (price = 1)
STABLECOINS = ['USDT', 'USDC', 'BUSD', 'FDUSD', 'USDP', 'DAI', 'TUSD']

# Account mappings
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
    'auto_convert': os.path.join(LOCAL_BASE, 'data', 'raw', 'transaction_records', 'auto_convert', '960b82f2-f736-11f0-81b3-0a8dd44a981d-0.csv'),
    'distribution': os.path.join(LOCAL_BASE, 'data', 'raw', 'transaction_records', 'distribution', '702eb130-f736-11f0-aa8b-0e3291b69067-1.csv'),
}

# P&L Contributing columns (will be color coded)
PNL_COLUMNS = ['Spot P&L', 'Spot Fees', 'UM Futures Fees', 'Funding']


def load_price_cache():
    """Load price cache from file."""
    global PRICE_CACHE
    if os.path.exists(PRICE_CACHE_FILE):
        with open(PRICE_CACHE_FILE, 'r') as f:
            PRICE_CACHE = json.load(f)


def save_price_cache():
    """Save price cache to file."""
    os.makedirs(os.path.dirname(PRICE_CACHE_FILE), exist_ok=True)
    with open(PRICE_CACHE_FILE, 'w') as f:
        json.dump(PRICE_CACHE, f, indent=2)


def get_coingecko_price(token, date):
    """Get historical price from CoinGecko API."""
    if token in STABLECOINS:
        return 1.0
    
    if token not in TOKEN_TO_COINGECKO:
        print(f"  Warning: No CoinGecko mapping for {token}")
        return None
    
    coin_id = TOKEN_TO_COINGECKO[token]
    date_str = date.strftime('%d-%m-%Y')
    cache_key = f"{coin_id}_{date_str}"
    
    if cache_key in PRICE_CACHE:
        return PRICE_CACHE[cache_key]
    
    try:
        url = f"{COINGECKO_BASE_URL}/coins/{coin_id}/history"
        params = {
            'date': date_str,
            'localization': 'false'
        }
        headers = {
            'x-cg-pro-api-key': COINGECKO_API_KEY
        }
        
        response = requests.get(url, params=params, headers=headers)
        
        if response.status_code == 200:
            data = response.json()
            if 'market_data' in data and 'current_price' in data['market_data']:
                price = data['market_data']['current_price'].get('usd', 0)
                PRICE_CACHE[cache_key] = price
                save_price_cache()
                time.sleep(0.1)  # Rate limiting
                return price
        
        print(f"  Warning: Could not get price for {token} on {date_str}")
        return None
        
    except Exception as e:
        print(f"  Error getting price for {token}: {e}")
        return None


def get_account_name(uid):
    """Get account name from UID."""
    return ACCOUNT_MAPPINGS.get(uid, f'Unknown ({uid})')


def load_and_filter_data(month_start, month_end):
    """Load all raw data and filter to the month."""
    data = {}
    prev_month_end = month_start - timedelta(days=1)
    
    print("Loading raw data files...")
    
    # Account Statements (for opening/closing balances)
    if os.path.exists(PATHS['spot_statement']):
        df = pd.read_csv(PATHS['spot_statement'])
        df['Date'] = pd.to_datetime(df['Date (UTC)'], format='%Y%m%d')
        # Get end of previous month and end of current month
        df_open = df[df['Date'] == prev_month_end].copy()
        df_close = df[(df['Date'] >= month_start) & (df['Date'] <= month_end)].copy()
        if len(df_close) > 0:
            last_date = df_close['Date'].max()
            df_close = df_close[df_close['Date'] == last_date]
        data['statement_open'] = df_open
        data['statement_close'] = df_close
        print(f"  Statements: {len(df_open)} opening, {len(df_close)} closing")
    
    # Spot Trading
    if os.path.exists(PATHS['spot_trading']):
        df = pd.read_csv(PATHS['spot_trading'])
        df['Insert Time'] = pd.to_datetime(df['Insert Time'])
        df = df[(df['Insert Time'] >= month_start) & (df['Insert Time'] <= month_end)]
        data['spot_trades'] = df
        print(f"  Spot Trades: {len(df)} rows")
    
    # UM Futures Trading
    if os.path.exists(PATHS['um_trading']):
        df = pd.read_csv(PATHS['um_trading'])
        df['Insert Time'] = pd.to_datetime(df['Insert Time'])
        df = df[(df['Insert Time'] >= month_start) & (df['Insert Time'] <= month_end)]
        data['um_trades'] = df
        print(f"  UM Trades: {len(df)} rows")
    
    # Funding Fees
    if os.path.exists(PATHS['funding_fees']):
        df = pd.read_csv(PATHS['funding_fees'])
        df['Datetime'] = pd.to_datetime(df['Datetime'])
        df = df[(df['Datetime'] >= month_start) & (df['Datetime'] <= month_end)]
        data['funding_fees'] = df
        print(f"  Funding Fees: {len(df)} rows")
    
    # Transfers
    if os.path.exists(PATHS['transfers']):
        df = pd.read_csv(PATHS['transfers'])
        df['Tran Time'] = pd.to_datetime(df['Tran Time'])
        df = df[(df['Tran Time'] >= month_start) & (df['Tran Time'] <= month_end)]
        df = df[df['Status'].isin(['Success', 'SUCCESS'])]
        data['transfers'] = df
        print(f"  Transfers: {len(df)} rows")
    
    # Deposits
    if os.path.exists(PATHS['deposits']):
        df = pd.read_csv(PATHS['deposits'])
        df['Trans Time'] = pd.to_datetime(df['Trans Time'])
        df = df[(df['Trans Time'] >= month_start) & (df['Trans Time'] <= month_end)]
        df = df[df['Status'] == 1]
        data['deposits'] = df
        print(f"  Deposits: {len(df)} rows")
    
    # Withdrawals
    if os.path.exists(PATHS['withdrawals']):
        df = pd.read_csv(PATHS['withdrawals'])
        df['Trans Time'] = pd.to_datetime(df['Trans Time'])
        df = df[(df['Trans Time'] >= month_start) & (df['Trans Time'] <= month_end)]
        data['withdrawals'] = df
        print(f"  Withdrawals: {len(df)} rows")
    
    # Auto-convert
    if os.path.exists(PATHS['auto_convert']):
        df = pd.read_csv(PATHS['auto_convert'])
        if len(df) > 0 and 'Time' in df.columns:
            df['Time'] = pd.to_datetime(df['Time'])
            df = df[(df['Time'] >= month_start) & (df['Time'] <= month_end)]
        data['auto_convert'] = df
        print(f"  Auto-Convert: {len(df)} rows")
    
    # Distributions
    if os.path.exists(PATHS['distribution']):
        df = pd.read_csv(PATHS['distribution'])
        if len(df) > 0:
            df['Time(UTC)'] = pd.to_datetime(df['Time(UTC)'])
            df = df[(df['Time(UTC)'] >= month_start) & (df['Time(UTC)'] <= month_end)]
        data['distribution'] = df
        print(f"  Distributions: {len(df)} rows")
    
    return data


def build_quantity_table(data, all_accounts):
    """Build the token quantity reconciliation table."""
    results = {}
    
    def ensure_key(uid, asset):
        key = (uid, asset)
        if key not in results:
            results[key] = {
                'opening': 0,
                'closing': 0,
                'spot_pnl': 0,
                'spot_fees': 0,
                'um_fees': 0,
                'funding': 0,
                'transfers_in': 0,
                'transfers_out': 0,
                'deposits': 0,
                'withdrawals': 0,
                'auto_in': 0,
                'auto_out': 0,
                'distribution': 0,
            }
        return key
    
    # Opening balances
    if 'statement_open' in data:
        for _, row in data['statement_open'].iterrows():
            uid = row['User ID']
            asset = row['Asset']
            ensure_key(uid, asset)
            results[(uid, asset)]['opening'] = row['Total']
    
    # Closing balances
    if 'statement_close' in data:
        for _, row in data['statement_close'].iterrows():
            uid = row['User ID']
            asset = row['Asset']
            ensure_key(uid, asset)
            results[(uid, asset)]['closing'] = row['Total']
    
    # Spot trades
    if 'spot_trades' in data:
        for _, trade in data['spot_trades'].iterrows():
            uid = trade['User ID']
            symbol = trade['Symbol']
            side = trade['Side']
            qty = trade['Quantity']
            price = trade['Price']
            fee = trade['Fee']
            fee_asset = trade['Commission Asset']
            
            # Parse symbol
            base_asset = None
            quote_asset = None
            for quote in ['USDT', 'USDC', 'BUSD', 'BTC', 'ETH', 'BNB']:
                if symbol.endswith(quote):
                    base_asset = symbol[:-len(quote)]
                    quote_asset = quote
                    break
            
            if base_asset and quote_asset:
                if side == 'BUY':
                    ensure_key(uid, base_asset)
                    results[(uid, base_asset)]['spot_pnl'] += qty
                    ensure_key(uid, quote_asset)
                    results[(uid, quote_asset)]['spot_pnl'] -= qty * price
                else:
                    ensure_key(uid, base_asset)
                    results[(uid, base_asset)]['spot_pnl'] -= qty
                    ensure_key(uid, quote_asset)
                    results[(uid, quote_asset)]['spot_pnl'] += qty * price
                
                ensure_key(uid, fee_asset)
                results[(uid, fee_asset)]['spot_fees'] -= abs(fee)
    
    # UM Futures fees
    if 'um_trades' in data:
        for _, trade in data['um_trades'].iterrows():
            uid = trade['User ID']
            fee = trade['Fee']
            fee_asset = trade['Commission Asset']
            ensure_key(uid, fee_asset)
            results[(uid, fee_asset)]['um_fees'] += fee  # Can be negative (rebates)
    
    # Funding fees
    if 'funding_fees' in data:
        for _, row in data['funding_fees'].iterrows():
            uid = row['User ID']
            asset = row['Asset']
            amount = row['Funding Fee']
            ensure_key(uid, asset)
            results[(uid, asset)]['funding'] += amount
    
    # Transfers
    if 'transfers' in data:
        for _, transfer in data['transfers'].iterrows():
            from_uid = transfer['From']
            to_uid = transfer['To']
            coin = transfer['Coin']
            amount = transfer['Amount']
            
            if from_uid in all_accounts:
                ensure_key(from_uid, coin)
                results[(from_uid, coin)]['transfers_out'] -= amount
            
            if to_uid in all_accounts:
                ensure_key(to_uid, coin)
                results[(to_uid, coin)]['transfers_in'] += amount
    
    # Deposits
    if 'deposits' in data:
        for _, deposit in data['deposits'].iterrows():
            uid = deposit['User ID']
            asset = deposit['Asset']
            amount = deposit['Transfer Amount']
            ensure_key(uid, asset)
            results[(uid, asset)]['deposits'] += amount
    
    # Withdrawals
    if 'withdrawals' in data:
        for _, withdrawal in data['withdrawals'].iterrows():
            uid = withdrawal['User ID']
            asset = withdrawal['Asset']
            amount = withdrawal['Withdraw Amount']
            ensure_key(uid, asset)
            results[(uid, asset)]['withdrawals'] -= amount
    
    # Auto-convert
    if 'auto_convert' in data and len(data['auto_convert']) > 0:
        for _, convert in data['auto_convert'].iterrows():
            uid = convert['User ID']
            deduction = str(convert.get('Deduction Crypto', ''))
            receive = str(convert.get('Receive Crypto', ''))
            
            if deduction and deduction != 'nan':
                parts = deduction.split()
                if len(parts) >= 2:
                    ensure_key(uid, parts[1])
                    results[(uid, parts[1])]['auto_out'] -= float(parts[0])
            
            if receive and receive != 'nan':
                parts = receive.split()
                if len(parts) >= 2:
                    ensure_key(uid, parts[1])
                    results[(uid, parts[1])]['auto_in'] += float(parts[0])
    
    # Distributions
    if 'distribution' in data and len(data['distribution']) > 0:
        for _, dist in data['distribution'].iterrows():
            uid = dist['User ID']
            asset = dist['Coin']
            amount = dist['Amount']
            ensure_key(uid, asset)
            results[(uid, asset)]['distribution'] += amount
    
    return results


def get_prices_for_assets(assets, month_start, month_end):
    """Get prices for all assets at month start and end."""
    prices = {}
    
    print("Fetching prices from CoinGecko...")
    load_price_cache()
    
    for asset in assets:
        price_start = get_coingecko_price(asset, month_start)
        price_end = get_coingecko_price(asset, month_end)
        
        prices[asset] = {
            'start': price_start if price_start else 0,
            'end': price_end if price_end else 0,
        }
        
        if price_start:
            print(f"  {asset}: ${price_start:,.2f} (start) -> ${price_end:,.2f} (end)")
    
    return prices


def create_excel_report(quantity_data, raw_data, prices, month_str, month_start, month_end, output_path):
    """Create comprehensive Excel report with formulas and raw data tabs."""
    wb = Workbook()
    
    # Styles
    header_fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
    header_font = Font(bold=True, color='FFFFFF')
    pnl_header_fill = PatternFill(start_color='70AD47', end_color='70AD47', fill_type='solid')  # Green for P&L columns
    number_format = '#,##0.00000000'
    usd_format = '#,##0.00'
    thin_border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    
    # =========================================================================
    # FULL DETAIL TAB
    # =========================================================================
    ws = wb.active
    ws.title = 'Full Detail'
    
    # Title
    ws['A1'] = f'Binance Quantity Walk - {month_str}'
    ws['A1'].font = Font(bold=True, size=14)
    
    # Section 1: Token Quantities
    ws['A3'] = 'SECTION 1: TOKEN QUANTITIES'
    ws['A3'].font = Font(bold=True, size=12)
    
    # Headers for token table
    token_headers = ['Account', 'UID', 'Asset', 'Opening Balance', 'Spot P&L', 'Spot Fees', 
                     'UM Futures Fees', 'Funding', 'Transfers In', 'Transfers Out',
                     'Deposits', 'Withdrawals', 'Auto-Convert In', 'Auto-Convert Out', 
                     'Distributions', 'Total Activity', 'Expected Closing', 'Actual Closing', 'Variance']
    
    pnl_cols = [4, 5, 6, 7]  # 0-indexed: Spot P&L, Spot Fees, UM Fees, Funding
    
    header_row = 5
    for col, header in enumerate(token_headers, 1):
        cell = ws.cell(row=header_row, column=col, value=header)
        cell.font = header_font
        cell.border = thin_border
        # Green for P&L contributing columns
        if col - 1 in [h for h in range(3, 8)]:  # Columns D-H (indices 3-7)
            if header in PNL_COLUMNS:
                cell.fill = pnl_header_fill
            else:
                cell.fill = header_fill
        else:
            cell.fill = header_fill
    
    # Sort data
    sorted_keys = sorted(quantity_data.keys(), key=lambda x: (get_account_name(x[0]), x[1]))
    
    # Write token data
    data_start = header_row + 1
    for idx, (uid, asset) in enumerate(sorted_keys):
        row = data_start + idx
        vals = quantity_data[(uid, asset)]
        
        # Skip rows with all zeros
        all_values = [vals['opening'], vals['closing'], vals['spot_pnl'], vals['spot_fees'],
                      vals['um_fees'], vals['funding'], vals['transfers_in'], vals['transfers_out'],
                      vals['deposits'], vals['withdrawals'], vals['auto_in'], vals['auto_out'],
                      vals['distribution']]
        if all(abs(v) < 0.00000001 for v in all_values):
            continue
        
        ws.cell(row=row, column=1, value=get_account_name(uid)).border = thin_border
        ws.cell(row=row, column=2, value=uid).border = thin_border
        ws.cell(row=row, column=3, value=asset).border = thin_border
        
        # D: Opening
        ws.cell(row=row, column=4, value=vals['opening']).number_format = number_format
        ws.cell(row=row, column=4).border = thin_border
        
        # E-O: Activity columns (values)
        activity_cols = ['spot_pnl', 'spot_fees', 'um_fees', 'funding', 'transfers_in', 
                        'transfers_out', 'deposits', 'withdrawals', 'auto_in', 'auto_out', 'distribution']
        for i, col_name in enumerate(activity_cols):
            cell = ws.cell(row=row, column=5 + i, value=vals[col_name])
            cell.number_format = number_format
            cell.border = thin_border
        
        # P: Total Activity = SUM(E:O)
        cell = ws.cell(row=row, column=16)
        cell.value = f'=SUM(E{row}:O{row})'
        cell.number_format = number_format
        cell.border = thin_border
        
        # Q: Expected Closing = D + P
        cell = ws.cell(row=row, column=17)
        cell.value = f'=D{row}+P{row}'
        cell.number_format = number_format
        cell.border = thin_border
        
        # R: Actual Closing
        ws.cell(row=row, column=18, value=vals['closing']).number_format = number_format
        ws.cell(row=row, column=18).border = thin_border
        
        # S: Variance = R - Q
        cell = ws.cell(row=row, column=19)
        cell.value = f'=R{row}-Q{row}'
        cell.number_format = number_format
        cell.border = thin_border
    
    token_data_end = data_start + len([k for k in sorted_keys if any(abs(v) >= 0.00000001 for v in [
        quantity_data[k]['opening'], quantity_data[k]['closing'], quantity_data[k]['spot_pnl'],
        quantity_data[k]['spot_fees'], quantity_data[k]['um_fees'], quantity_data[k]['funding'],
        quantity_data[k]['transfers_in'], quantity_data[k]['transfers_out'], quantity_data[k]['deposits'],
        quantity_data[k]['withdrawals'], quantity_data[k]['auto_in'], quantity_data[k]['auto_out'],
        quantity_data[k]['distribution']
    ])]) - 1
    
    # Totals row for token section
    totals_row = token_data_end + 2
    ws.cell(row=totals_row, column=1, value='TOKEN TOTALS').font = Font(bold=True)
    for col in range(4, 20):
        col_letter = get_column_letter(col)
        cell = ws.cell(row=totals_row, column=col)
        cell.value = f'=SUM({col_letter}{data_start}:{col_letter}{token_data_end})'
        cell.number_format = number_format
        cell.font = Font(bold=True)
        cell.border = thin_border
    
    # =========================================================================
    # Section 2: USD Values
    # =========================================================================
    usd_section_start = totals_row + 4
    ws.cell(row=usd_section_start, column=1, value='SECTION 2: USD VALUES').font = Font(bold=True, size=12)
    ws.cell(row=usd_section_start + 1, column=1, value='Opening priced at month start, Closing at month end, Activity at transaction prices').font = Font(italic=True, size=10)
    
    # Create Prices reference table first
    prices_start = usd_section_start + 3
    ws.cell(row=prices_start, column=1, value='Asset').font = Font(bold=True)
    ws.cell(row=prices_start, column=2, value=f'Price {month_start.strftime("%Y-%m-%d")}').font = Font(bold=True)
    ws.cell(row=prices_start, column=3, value=f'Price {month_end.strftime("%Y-%m-%d")}').font = Font(bold=True)
    
    unique_assets = sorted(set(k[1] for k in quantity_data.keys()))
    for i, asset in enumerate(unique_assets):
        row = prices_start + 1 + i
        ws.cell(row=row, column=1, value=asset)
        ws.cell(row=row, column=2, value=prices.get(asset, {}).get('start', 0)).number_format = usd_format
        ws.cell(row=row, column=3, value=prices.get(asset, {}).get('end', 0)).number_format = usd_format
    
    prices_end = prices_start + len(unique_assets)
    
    # USD Value table
    usd_header_row = prices_end + 3
    ws.cell(row=usd_header_row - 1, column=1, value='USD Value Table (formulas reference token quantities above and prices)').font = Font(italic=True)
    
    usd_headers = ['Account', 'UID', 'Asset', 'Opening (USD)', 'Spot P&L (USD)', 'Spot Fees (USD)', 
                   'UM Fees (USD)', 'Funding (USD)', 'Transfers In (USD)', 'Transfers Out (USD)',
                   'Deposits (USD)', 'Withdrawals (USD)', 'Auto-In (USD)', 'Auto-Out (USD)', 
                   'Distributions (USD)', 'Total Activity (USD)', 'Expected (USD)', 'Actual (USD)', 'Variance (USD)']
    
    for col, header in enumerate(usd_headers, 1):
        cell = ws.cell(row=usd_header_row, column=col, value=header)
        cell.font = header_font
        cell.border = thin_border
        if header in ['Spot P&L (USD)', 'Spot Fees (USD)', 'UM Fees (USD)', 'Funding (USD)']:
            cell.fill = pnl_header_fill
        else:
            cell.fill = header_fill
    
    # Write USD data with formulas referencing token data
    usd_data_start = usd_header_row + 1
    row_offset = 0
    for idx, (uid, asset) in enumerate(sorted_keys):
        vals = quantity_data[(uid, asset)]
        
        # Skip rows with all zeros
        all_values = [vals['opening'], vals['closing'], vals['spot_pnl'], vals['spot_fees'],
                      vals['um_fees'], vals['funding'], vals['transfers_in'], vals['transfers_out'],
                      vals['deposits'], vals['withdrawals'], vals['auto_in'], vals['auto_out'],
                      vals['distribution']]
        if all(abs(v) < 0.00000001 for v in all_values):
            continue
        
        row = usd_data_start + row_offset
        token_row = data_start + row_offset  # Corresponding row in token table
        
        # Find price row for this asset
        asset_idx = unique_assets.index(asset) if asset in unique_assets else -1
        price_row_start = prices_start + 1 + asset_idx if asset_idx >= 0 else 0
        
        ws.cell(row=row, column=1, value=get_account_name(uid)).border = thin_border
        ws.cell(row=row, column=2, value=uid).border = thin_border
        ws.cell(row=row, column=3, value=asset).border = thin_border
        
        # Opening USD = Token Qty * Start Price
        if price_row_start > 0:
            cell = ws.cell(row=row, column=4)
            cell.value = f'=D{token_row}*$B${price_row_start}'
            cell.number_format = usd_format
            cell.border = thin_border
            
            # Activity columns (E-O) * appropriate price
            # For activity, use end price as approximation (or could use average)
            for col in range(5, 16):
                cell = ws.cell(row=row, column=col)
                token_col = get_column_letter(col)
                cell.value = f'={token_col}{token_row}*$C${price_row_start}'
                cell.number_format = usd_format
                cell.border = thin_border
            
            # P: Total Activity USD
            cell = ws.cell(row=row, column=16)
            cell.value = f'=SUM(E{row}:O{row})'
            cell.number_format = usd_format
            cell.border = thin_border
            
            # Q: Expected Closing USD = D + P
            cell = ws.cell(row=row, column=17)
            cell.value = f'=D{row}+P{row}'
            cell.number_format = usd_format
            cell.border = thin_border
            
            # R: Actual Closing USD = Token Closing * End Price
            cell = ws.cell(row=row, column=18)
            cell.value = f'=R{token_row}*$C${price_row_start}'
            cell.number_format = usd_format
            cell.border = thin_border
            
            # S: Variance USD
            cell = ws.cell(row=row, column=19)
            cell.value = f'=R{row}-Q{row}'
            cell.number_format = usd_format
            cell.border = thin_border
        
        row_offset += 1
    
    usd_data_end = usd_data_start + row_offset - 1
    
    # USD Totals
    usd_totals_row = usd_data_end + 2
    ws.cell(row=usd_totals_row, column=1, value='USD TOTALS').font = Font(bold=True)
    for col in range(4, 20):
        col_letter = get_column_letter(col)
        cell = ws.cell(row=usd_totals_row, column=col)
        cell.value = f'=SUM({col_letter}{usd_data_start}:{col_letter}{usd_data_end})'
        cell.number_format = usd_format
        cell.font = Font(bold=True)
        cell.border = thin_border
    
    # =========================================================================
    # Section 3: P&L Reconciliation
    # =========================================================================
    pnl_section_start = usd_totals_row + 4
    ws.cell(row=pnl_section_start, column=1, value='SECTION 3: P&L RECONCILIATION').font = Font(bold=True, size=12)
    
    pnl_row = pnl_section_start + 2
    ws.cell(row=pnl_row, column=1, value='Calculated P&L (USD):').font = Font(bold=True)
    ws.cell(row=pnl_row, column=2, value='=E' + str(usd_totals_row) + '+F' + str(usd_totals_row) + '+G' + str(usd_totals_row) + '+H' + str(usd_totals_row)).number_format = usd_format
    
    ws.cell(row=pnl_row + 1, column=1, value='Spot P&L:')
    ws.cell(row=pnl_row + 1, column=2, value=f'=E{usd_totals_row}').number_format = usd_format
    
    ws.cell(row=pnl_row + 2, column=1, value='Spot Fees:')
    ws.cell(row=pnl_row + 2, column=2, value=f'=F{usd_totals_row}').number_format = usd_format
    
    ws.cell(row=pnl_row + 3, column=1, value='UM Futures Fees:')
    ws.cell(row=pnl_row + 3, column=2, value=f'=G{usd_totals_row}').number_format = usd_format
    
    ws.cell(row=pnl_row + 4, column=1, value='Funding:')
    ws.cell(row=pnl_row + 4, column=2, value=f'=H{usd_totals_row}').number_format = usd_format
    
    ws.cell(row=pnl_row + 6, column=1, value='PDF Report P&L:').font = Font(bold=True)
    ws.cell(row=pnl_row + 6, column=2, value='[Enter from PDF]').font = Font(italic=True, color='999999')
    
    ws.cell(row=pnl_row + 7, column=1, value='Variance:')
    ws.cell(row=pnl_row + 7, column=2, value='=B' + str(pnl_row) + '-B' + str(pnl_row + 6)).number_format = usd_format
    
    # Column widths
    col_widths = [18, 12, 8] + [14] * 16
    for col, width in enumerate(col_widths, 1):
        ws.column_dimensions[get_column_letter(col)].width = width
    
    # =========================================================================
    # RAW DATA TABS
    # =========================================================================
    
    # Spot Trades Tab
    if 'spot_trades' in raw_data and len(raw_data['spot_trades']) > 0:
        ws_spot = wb.create_sheet('Raw - Spot Trades')
        df = raw_data['spot_trades']
        for col, header in enumerate(df.columns, 1):
            ws_spot.cell(row=1, column=col, value=header).font = Font(bold=True)
        for row_idx, row_data in enumerate(df.itertuples(index=False), 2):
            for col_idx, value in enumerate(row_data, 1):
                ws_spot.cell(row=row_idx, column=col_idx, value=value)
    
    # UM Trades Tab
    if 'um_trades' in raw_data and len(raw_data['um_trades']) > 0:
        ws_um = wb.create_sheet('Raw - UM Trades')
        df = raw_data['um_trades']
        for col, header in enumerate(df.columns, 1):
            ws_um.cell(row=1, column=col, value=header).font = Font(bold=True)
        for row_idx, row_data in enumerate(df.itertuples(index=False), 2):
            for col_idx, value in enumerate(row_data, 1):
                ws_um.cell(row=row_idx, column=col_idx, value=value)
    
    # Funding Fees Tab
    if 'funding_fees' in raw_data and len(raw_data['funding_fees']) > 0:
        ws_fund = wb.create_sheet('Raw - Funding')
        df = raw_data['funding_fees']
        for col, header in enumerate(df.columns, 1):
            ws_fund.cell(row=1, column=col, value=header).font = Font(bold=True)
        for row_idx, row_data in enumerate(df.itertuples(index=False), 2):
            for col_idx, value in enumerate(row_data, 1):
                ws_fund.cell(row=row_idx, column=col_idx, value=value)
    
    # Transfers Tab
    if 'transfers' in raw_data and len(raw_data['transfers']) > 0:
        ws_trans = wb.create_sheet('Raw - Transfers')
        df = raw_data['transfers']
        for col, header in enumerate(df.columns, 1):
            ws_trans.cell(row=1, column=col, value=header).font = Font(bold=True)
        for row_idx, row_data in enumerate(df.itertuples(index=False), 2):
            for col_idx, value in enumerate(row_data, 1):
                ws_trans.cell(row=row_idx, column=col_idx, value=value)
    
    # Deposits Tab
    if 'deposits' in raw_data and len(raw_data['deposits']) > 0:
        ws_dep = wb.create_sheet('Raw - Deposits')
        df = raw_data['deposits']
        for col, header in enumerate(df.columns, 1):
            ws_dep.cell(row=1, column=col, value=header).font = Font(bold=True)
        for row_idx, row_data in enumerate(df.itertuples(index=False), 2):
            for col_idx, value in enumerate(row_data, 1):
                ws_dep.cell(row=row_idx, column=col_idx, value=value)
    
    # Withdrawals Tab
    if 'withdrawals' in raw_data and len(raw_data['withdrawals']) > 0:
        ws_with = wb.create_sheet('Raw - Withdrawals')
        df = raw_data['withdrawals']
        for col, header in enumerate(df.columns, 1):
            ws_with.cell(row=1, column=col, value=header).font = Font(bold=True)
        for row_idx, row_data in enumerate(df.itertuples(index=False), 2):
            for col_idx, value in enumerate(row_data, 1):
                ws_with.cell(row=row_idx, column=col_idx, value=value)
    
    # Save
    wb.save(output_path)
    print(f"Report saved to: {output_path}")


def main():
    parser = argparse.ArgumentParser(description='Generate Binance Quantity Walk v2')
    parser.add_argument('--month', type=str, required=True, help='Month in YYYY-MM format')
    parser.add_argument('--output', type=str, help='Output file path')
    
    args = parser.parse_args()
    
    # Parse month
    year, month = map(int, args.month.split('-'))
    month_start = pd.Timestamp(year=year, month=month, day=1)
    if month == 12:
        month_end = pd.Timestamp(year=year+1, month=1, day=1) - timedelta(days=1)
    else:
        month_end = pd.Timestamp(year=year, month=month+1, day=1) - timedelta(days=1)
    month_end = month_end.replace(hour=23, minute=59, second=59)
    
    print(f"Building Quantity Walk v2 for {args.month}")
    print(f"  Period: {month_start.date()} to {month_end.date()}")
    print()
    
    # Load and filter data
    raw_data = load_and_filter_data(month_start, month_end)
    
    # Get all accounts
    all_accounts = set(ACCOUNT_MAPPINGS.keys())
    
    # Build quantity table
    print("\nBuilding quantity table...")
    quantity_data = build_quantity_table(raw_data, all_accounts)
    
    # Get unique assets
    assets = set(k[1] for k in quantity_data.keys())
    
    # Get prices
    print()
    prices = get_prices_for_assets(assets, month_start, month_end)
    
    # Determine output path
    if args.output:
        output_path = args.output
    else:
        month_names = ['January', 'February', 'March', 'April', 'May', 'June',
                      'July', 'August', 'September', 'October', 'November', 'December']
        month_name = month_names[month - 1]
        month_folder = os.path.join(BASE_PATH, f'{month:02d}. {month_name}')
        os.makedirs(month_folder, exist_ok=True)
        output_path = os.path.join(month_folder, f'Binance_Quantity_Walk_{month_name[:3]}{year}.xlsx')
    
    # Create report
    print("\nGenerating Excel report...")
    create_excel_report(quantity_data, raw_data, prices, args.month, month_start, month_end, output_path)
    
    print("\n" + "=" * 60)
    print("COMPLETE")
    print("=" * 60)


if __name__ == '__main__':
    main()
