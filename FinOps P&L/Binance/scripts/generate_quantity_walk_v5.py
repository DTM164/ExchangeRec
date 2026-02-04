"""
Binance Quantity Walk Generator v5
FULLY FORMULAIC with correct account mapping
"""

import os
import sys
import json
import time
import requests
import pandas as pd
from datetime import datetime
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

GDRIVE_BASE = r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025'
RAW_FILES_BASE = os.path.join(GDRIVE_BASE, 'Raw Files')

# Correct account mapping from config
ACCOUNT_MAPPING = {
    '35343395': 'Main',
    '1017364010': 'Strategy 1',
    '1023460964': 'Rust 2',
    '1089181156': 'Rust 3',
    '1089181292': 'Rust 4',
    '1089181306': 'Rust 5',
    '1089181430': 'Rust 6',
    '1089181447': 'Rust 7',
    '1133120674': 'TCA Test',
    '1157034741': 'Corimara XTS',
    '827604674': 'OTC MARKETS 2 XBTOI',
    '840541806': 'DMM',
    '907085415': 'HFT hedge Account',
    '912184433': 'Link Rewards',
    '942106028': 'Galevan',
    '969344492': 'Fund Strategies Test Account'
}

HEADER_FONT = Font(bold=True, color='FFFFFF')
HEADER_FILL = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
PNL_FILL = PatternFill(start_color='70AD47', end_color='70AD47', fill_type='solid')
THIN_BORDER = Border(left=Side(style='thin'), right=Side(style='thin'), top=Side(style='thin'), bottom=Side(style='thin'))

PRICE_CACHE_FILE = Path(__file__).parent.parent / 'data' / 'price_cache_v5.json'

def load_price_cache():
    if PRICE_CACHE_FILE.exists():
        with open(PRICE_CACHE_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_price_cache(cache):
    PRICE_CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(PRICE_CACHE_FILE, 'w') as f:
        json.dump(cache, f, indent=2)

CG_MAP = {
    'BTC': 'bitcoin', 'ETH': 'ethereum', 'USDT': 'tether', 'USDC': 'usd-coin', 'BNB': 'binancecoin',
    'SOL': 'solana', 'ADA': 'cardano', 'LINK': 'chainlink', 'XLM': 'stellar', 'LTC': 'litecoin',
    'XRP': 'ripple', 'DOGE': 'dogecoin', 'DOT': 'polkadot', 'NEAR': 'near', 'TRX': 'tron',
    'FDUSD': 'first-digital-usd', 'DAI': 'dai', 'BUSD': 'binance-usd'
}

def fetch_price(symbol, date_str, cache):
    key = f'{symbol}_{date_str}'
    if key in cache and cache[key] > 0:
        return cache[key]
    if symbol in ['USDT', 'USDC', 'FDUSD', 'DAI', 'BUSD']:
        cache[key] = 1.0
        return 1.0
    cg_id = CG_MAP.get(symbol)
    if not cg_id:
        cache[key] = 0.0
        return 0.0
    try:
        dt = datetime.strptime(date_str, '%Y-%m-%d')
        cg_date = dt.strftime('%d-%m-%Y')
        url = f'https://api.coingecko.com/api/v3/coins/{cg_id}/history?date={cg_date}'
        resp = requests.get(url, timeout=15)
        if resp.status_code == 200:
            price = resp.json().get('market_data', {}).get('current_price', {}).get('usd', 0) or 0
            cache[key] = price
            if price > 0:
                print(f'  {symbol}: ${price:,.2f}')
            time.sleep(0.5)
            return price
    except Exception as e:
        print(f'  Error fetching {symbol}: {e}')
    cache[key] = 0.0
    return 0.0

def load_raw_data(month_start, month_end):
    data = {}
    print('Loading Account Statements...')
    stmt_path = os.path.join(RAW_FILES_BASE, 'Account Statements', 'Account_Statement_Spot_20200101-20260120')
    if os.path.exists(stmt_path):
        for f in os.listdir(stmt_path):
            if f.endswith('.csv'):
                df = pd.read_csv(os.path.join(stmt_path, f))
                data['statements'] = pd.concat([data.get('statements', pd.DataFrame()), df], ignore_index=True)
    if 'statements' in data:
        print(f'   {len(data["statements"])} statement records')
    
    print('Loading Spot Trades...')
    spot_path = os.path.join(RAW_FILES_BASE, 'Trading Reports', 'Trading_Report_Spot_20200101-20260120')
    if os.path.exists(spot_path):
        for f in os.listdir(spot_path):
            if f.endswith('.csv'):
                df = pd.read_csv(os.path.join(spot_path, f))
                data['spot'] = pd.concat([data.get('spot', pd.DataFrame()), df], ignore_index=True)
    if 'spot' in data:
        data['spot']['DateTime'] = pd.to_datetime(data['spot']['Insert Time'])
        data['spot'] = data['spot'][(data['spot']['DateTime'] >= month_start) & (data['spot']['DateTime'] < month_end)]
        # Parse Symbol into Base and Quote assets
        # Common Binance quote currencies (order matters - check longer suffixes first)
        QUOTE_CURRENCIES = ['USDT', 'USDC', 'BUSD', 'FDUSD', 'USDP', 'TUSD', 'BTC', 'ETH', 'BNB', 'DAI']
        def parse_base_quote(symbol):
            for quote in QUOTE_CURRENCIES:
                if symbol.endswith(quote):
                    base = symbol[:-len(quote)]
                    return base, quote
            # Fallback: assume last 4 chars are quote if not found
            return symbol[:-4] if len(symbol) > 4 else symbol, symbol[-4:] if len(symbol) > 4 else ''
        parsed = data['spot']['Symbol'].apply(lambda s: pd.Series(parse_base_quote(s), index=['Base Asset', 'Quote Asset']))
        data['spot']['Base Asset'] = parsed['Base Asset']
        data['spot']['Quote Asset'] = parsed['Quote Asset']
        data['spot']['Base Change'] = data['spot'].apply(lambda r: r['Quantity'] if r['Side'] == 'BUY' else -r['Quantity'], axis=1)
        data['spot']['Quote Change'] = data['spot'].apply(lambda r: -r['Price']*r['Quantity'] if r['Side'] == 'BUY' else r['Price']*r['Quantity'], axis=1)
        print(f'   {len(data["spot"])} spot trades for month')
    
    print('Loading Transfers...')
    xfer_path = os.path.join(RAW_FILES_BASE, 'Transfer Reports', 'Transfer_Report_All_20200101-20260120')
    if os.path.exists(xfer_path):
        for f in os.listdir(xfer_path):
            if f.endswith('.csv'):
                df = pd.read_csv(os.path.join(xfer_path, f))
                data['transfers'] = pd.concat([data.get('transfers', pd.DataFrame()), df], ignore_index=True)
    if 'transfers' in data:
        data['transfers']['DateTime'] = pd.to_datetime(data['transfers']['Tran Time'])
        data['transfers'] = data['transfers'][(data['transfers']['DateTime'] >= month_start) & (data['transfers']['DateTime'] < month_end)]
        print(f'   {len(data["transfers"])} transfers for month')
    
    print('Loading Deposits...')
    dep_path = os.path.join(RAW_FILES_BASE, 'Deposit Reports', 'Deposit_Report_Crypto_20200101-20260120')
    if os.path.exists(dep_path):
        for f in os.listdir(dep_path):
            if f.endswith('.csv'):
                df = pd.read_csv(os.path.join(dep_path, f))
                data['deposits'] = pd.concat([data.get('deposits', pd.DataFrame()), df], ignore_index=True)
    if 'deposits' in data:
        data['deposits']['DateTime'] = pd.to_datetime(data['deposits']['Trans Time'])
        data['deposits'] = data['deposits'][(data['deposits']['DateTime'] >= month_start) & (data['deposits']['DateTime'] < month_end)]
        if 'Transfer Amount' in data['deposits'].columns:
            data['deposits']['Amount'] = data['deposits']['Transfer Amount']
        print(f'   {len(data["deposits"])} deposits for month')
    
    print('Loading Withdrawals...')
    wd_path = os.path.join(RAW_FILES_BASE, 'Withdrawal Reports', 'Withdraw_Crypto_20200101-20260122')
    if os.path.exists(wd_path):
        for f in os.listdir(wd_path):
            if f.endswith('.csv'):
                df = pd.read_csv(os.path.join(wd_path, f))
                data['withdrawals'] = pd.concat([data.get('withdrawals', pd.DataFrame()), df], ignore_index=True)
    if 'withdrawals' in data:
        data['withdrawals']['DateTime'] = pd.to_datetime(data['withdrawals']['Trans Time'])
        data['withdrawals'] = data['withdrawals'][(data['withdrawals']['DateTime'] >= month_start) & (data['withdrawals']['DateTime'] < month_end)]
        if 'Withdraw Amount' in data['withdrawals'].columns:
            data['withdrawals']['Amount'] = data['withdrawals']['Withdraw Amount']
        elif 'Transfer Amount' in data['withdrawals'].columns:
            data['withdrawals']['Amount'] = data['withdrawals']['Transfer Amount']
        print(f'   {len(data["withdrawals"])} withdrawals for month')
    
    return data

def get_combos(data, month_start, month_end):
    combos = set()
    if 'statements' not in data:
        return []
    s = int(month_start.strftime('%Y%m%d'))
    e = int(month_end.strftime('%Y%m%d'))
    for _, r in data['statements'].iterrows():
        d = int(r['Date (UTC)'])
        if d in [s, e]:
            uid = str(r['User ID'])
            if uid in ACCOUNT_MAPPING:
                combos.add((ACCOUNT_MAPPING[uid], r['Asset']))
    return sorted(combos)

def get_tokens(data):
    tokens = set()
    if 'statements' in data:
        tokens.update(data['statements']['Asset'].unique())
    return sorted([t for t in tokens if pd.notna(t)])

def create_pricing_tab(wb, tokens, month_start, month_end, cache):
    ws = wb.create_sheet('Pricing')
    ws['A1'] = 'PRICING DATA'
    ws['A1'].font = Font(bold=True, size=14)
    ws['A2'] = 'Source: CoinGecko API'
    dates = [month_start.strftime('%Y-%m-%d'), month_end.strftime('%Y-%m-%d')]
    row = 12
    for col, h in enumerate(['Token', 'CoinGecko ID'] + dates, 1):
        ws.cell(row=row, column=col, value=h).font = HEADER_FONT
        ws.cell(row=row, column=col).fill = HEADER_FILL
    row = 13
    for token in sorted(tokens):
        ws.cell(row=row, column=1, value=token)
        ws.cell(row=row, column=2, value=CG_MAP.get(token, 'N/A'))
        for col, d in enumerate(dates, 3):
            ws.cell(row=row, column=col, value=cache.get(f'{token}_{d}', 0))
            ws.cell(row=row, column=col).number_format = '#,##0.00'
        row += 1

def create_raw_tabs(wb, data, month_str):
    if 'statements' in data and len(data['statements']) > 0:
        ws = wb.create_sheet('Raw - Statements')
        ws['A1'] = f'SOURCE: Account_Statement_Spot | FILTERED TO: {month_str} | ROWS: {len(data["statements"])}'
        df = data['statements'].copy()
        df['Account Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        headers = ['User ID', 'Account Name', 'Date (UTC)', 'Asset', 'Total', 'Amount_BUSD']
        for col, h in enumerate(headers, 1):
            ws.cell(row=3, column=col, value=h).font = HEADER_FONT
            ws.cell(row=3, column=col).fill = HEADER_FILL
        row = 4
        for _, r in df.iterrows():
            ws.cell(row=row, column=1, value=r.get('User ID'))
            ws.cell(row=row, column=2, value=r.get('Account Name'))
            ws.cell(row=row, column=3, value=r.get('Date (UTC)'))
            ws.cell(row=row, column=4, value=r.get('Asset'))
            ws.cell(row=row, column=5, value=r.get('Total'))
            ws.cell(row=row, column=6, value=r.get('Amount_BUSD'))
            row += 1
    
    if 'spot' in data and len(data['spot']) > 0:
        ws = wb.create_sheet('Raw - Spot Trades')
        ws['A1'] = f'ROWS: {len(data["spot"])}'
        df = data['spot'].copy()
        df['Account Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        headers = ['User ID', 'Account Name', 'Insert Time', 'Symbol', 'Side', 'Price', 'Quantity', 'Base Asset', 'Quote Asset', 'Base Change', 'Quote Change', 'Commission', 'Commission Asset']
        for col, h in enumerate(headers, 1):
            ws.cell(row=3, column=col, value=h).font = HEADER_FONT
            ws.cell(row=3, column=col).fill = HEADER_FILL
        row = 4
        for _, r in df.iterrows():
            for col, h in enumerate(headers, 1):
                ws.cell(row=row, column=col, value=r.get(h))
            row += 1
    
    if 'transfers' in data and len(data['transfers']) > 0:
        ws = wb.create_sheet('Raw - Transfers')
        ws['A1'] = f'ROWS: {len(data["transfers"])}'
        df = data['transfers'].copy()
        df['From Name'] = df['From'].astype(str).map(ACCOUNT_MAPPING).fillna('External')
        df['To Name'] = df['To'].astype(str).map(ACCOUNT_MAPPING).fillna('External')
        headers = ['From', 'From Name', 'To', 'To Name', 'Tran Time', 'Coin', 'Amount']
        for col, h in enumerate(headers, 1):
            ws.cell(row=3, column=col, value=h).font = HEADER_FONT
            ws.cell(row=3, column=col).fill = HEADER_FILL
        row = 4
        for _, r in df.iterrows():
            for col, h in enumerate(headers, 1):
                ws.cell(row=row, column=col, value=r.get(h))
            row += 1
    
    if 'deposits' in data and len(data['deposits']) > 0:
        ws = wb.create_sheet('Raw - Deposits')
        ws['A1'] = f'ROWS: {len(data["deposits"])}'
        df = data['deposits'].copy()
        df['Account Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        headers = ['User ID', 'Account Name', 'Completion Time', 'Asset', 'Amount']
        for col, h in enumerate(headers, 1):
            ws.cell(row=3, column=col, value=h).font = HEADER_FONT
            ws.cell(row=3, column=col).fill = HEADER_FILL
        row = 4
        for _, r in df.iterrows():
            for col, h in enumerate(headers, 1):
                ws.cell(row=row, column=col, value=r.get(h))
            row += 1
    
    if 'withdrawals' in data and len(data['withdrawals']) > 0:
        ws = wb.create_sheet('Raw - Withdrawals')
        ws['A1'] = f'ROWS: {len(data["withdrawals"])}'
        df = data['withdrawals'].copy()
        df['Account Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)
        headers = ['User ID', 'Account Name', 'Completion Time', 'Asset', 'Amount']
        for col, h in enumerate(headers, 1):
            ws.cell(row=3, column=col, value=h).font = HEADER_FONT
            ws.cell(row=3, column=col).fill = HEADER_FILL
        row = 4
        for _, r in df.iterrows():
            for col, h in enumerate(headers, 1):
                ws.cell(row=row, column=col, value=r.get(h))
            row += 1

def create_full_detail(wb, combos, month_start, month_end):
    ws = wb.create_sheet('Full Detail')
    s = month_start.strftime('%Y%m%d')
    e = month_end.strftime('%Y%m%d')
    ep = month_end.strftime('%Y-%m-%d')
    ws['A1'] = 'BINANCE QUANTITY WALK'
    ws['A1'].font = Font(bold=True, size=16)
    ws['A2'] = f'Period: {month_start.strftime("%B %Y")}'
    ws['A3'] = f'Generated: {datetime.now().strftime("%Y-%m-%d %H:%M")}'
    ws['A5'] = 'TOKEN RECONCILIATION'
    ws['A5'].font = Font(bold=True, size=12)
    
    headers = ['Account', 'UID', 'Token', 'Opening', 'Deposits', 'Withdrawals', 'Xfer In', 'Xfer Out', 'Spot Buy', 'Spot Sell', 'Spot Fees', 'Expected', 'Actual', 'Variance', 'Variance USD']
    pnl_cols = [5, 6, 7, 8, 9, 10, 11]
    row = 7
    for col, h in enumerate(headers, 1):
        c = ws.cell(row=row, column=col, value=h)
        c.font = HEADER_FONT
        c.fill = PNL_FILL if col in pnl_cols else HEADER_FILL
        c.border = THIN_BORDER
    
    rev = {v: k for k, v in ACCOUNT_MAPPING.items()}
    row = 8
    for account, token in combos:
        uid = rev.get(account, '')
        ws.cell(row=row, column=1, value=account)
        ws.cell(row=row, column=2, value=uid)
        ws.cell(row=row, column=3, value=token)
        # D: Opening
        ws.cell(row=row, column=4).value = f"=SUMIFS('Raw - Statements'!$E$4:$E$50000,'Raw - Statements'!$B$4:$B$50000,A{row},'Raw - Statements'!$D$4:$D$50000,C{row},'Raw - Statements'!$C$4:$C$50000,{s})"
        # E: Deposits
        ws.cell(row=row, column=5).value = f"=SUMIFS('Raw - Deposits'!$E$4:$E$50000,'Raw - Deposits'!$B$4:$B$50000,A{row},'Raw - Deposits'!$D$4:$D$50000,C{row})"
        # F: Withdrawals (negative)
        ws.cell(row=row, column=6).value = f"=-SUMIFS('Raw - Withdrawals'!$E$4:$E$50000,'Raw - Withdrawals'!$B$4:$B$50000,A{row},'Raw - Withdrawals'!$D$4:$D$50000,C{row})"
        # G: Transfers In
        ws.cell(row=row, column=7).value = f"=SUMIFS('Raw - Transfers'!$G$4:$G$50000,'Raw - Transfers'!$D$4:$D$50000,A{row},'Raw - Transfers'!$F$4:$F$50000,C{row})"
        # H: Transfers Out (negative)
        ws.cell(row=row, column=8).value = f"=-SUMIFS('Raw - Transfers'!$G$4:$G$50000,'Raw - Transfers'!$B$4:$B$50000,A{row},'Raw - Transfers'!$F$4:$F$50000,C{row})"
        # I: Spot Buy
        ws.cell(row=row, column=9).value = f"=SUMIFS('Raw - Spot Trades'!$J$4:$J$50000,'Raw - Spot Trades'!$B$4:$B$50000,A{row},'Raw - Spot Trades'!$H$4:$H$50000,C{row},'Raw - Spot Trades'!$E$4:$E$50000,\"BUY\")+SUMIFS('Raw - Spot Trades'!$K$4:$K$50000,'Raw - Spot Trades'!$B$4:$B$50000,A{row},'Raw - Spot Trades'!$I$4:$I$50000,C{row},'Raw - Spot Trades'!$E$4:$E$50000,\"SELL\")"
        # J: Spot Sell
        ws.cell(row=row, column=10).value = f"=SUMIFS('Raw - Spot Trades'!$J$4:$J$50000,'Raw - Spot Trades'!$B$4:$B$50000,A{row},'Raw - Spot Trades'!$H$4:$H$50000,C{row},'Raw - Spot Trades'!$E$4:$E$50000,\"SELL\")+SUMIFS('Raw - Spot Trades'!$K$4:$K$50000,'Raw - Spot Trades'!$B$4:$B$50000,A{row},'Raw - Spot Trades'!$I$4:$I$50000,C{row},'Raw - Spot Trades'!$E$4:$E$50000,\"BUY\")"
        # K: Spot Fees
        ws.cell(row=row, column=11).value = f"=-SUMIFS('Raw - Spot Trades'!$L$4:$L$50000,'Raw - Spot Trades'!$B$4:$B$50000,A{row},'Raw - Spot Trades'!$M$4:$M$50000,C{row})"
        # L: Expected
        ws.cell(row=row, column=12).value = f'=SUM(D{row}:K{row})'
        # M: Actual
        ws.cell(row=row, column=13).value = f"=SUMIFS('Raw - Statements'!$E$4:$E$50000,'Raw - Statements'!$B$4:$B$50000,A{row},'Raw - Statements'!$D$4:$D$50000,C{row},'Raw - Statements'!$C$4:$C$50000,{e})"
        # N: Variance
        ws.cell(row=row, column=14).value = f'=M{row}-L{row}'
        # O: Variance USD
        ws.cell(row=row, column=15).value = f"=N{row}*IFERROR(VLOOKUP(C{row},Pricing!$A$13:$D$100,MATCH(\"{ep}\",Pricing!$A$12:$D$12,0),FALSE),0)"
        
        for col in range(4, 16):
            ws.cell(row=row, column=col).number_format = '#,##0.00000000' if col < 15 else '#,##0.00'
        row += 1
    
    for col in range(1, 16):
        ws.column_dimensions[get_column_letter(col)].width = 14
    ws.column_dimensions['A'].width = 20

def generate_quantity_walk(month_str):
    print(f'\n{"="*60}')
    print(f'GENERATING QUANTITY WALK v5 FOR {month_str}')
    print(f'{"="*60}')
    year, month = map(int, month_str.split('-'))
    month_start = datetime(year, month, 1)
    month_end = datetime(year, month + 1, 1) if month < 12 else datetime(year + 1, 1, 1)
    print(f'Period: {month_start.strftime("%Y-%m-%d")} to {month_end.strftime("%Y-%m-%d")}')
    
    print('\n1. Loading raw data...')
    data = load_raw_data(month_start, month_end)
    
    print('\n2. Getting account/token combinations...')
    combos = get_combos(data, month_start, month_end)
    print(f'   Found {len(combos)} combinations')
    
    print('\n3. Getting unique tokens...')
    tokens = get_tokens(data)
    print(f'   Found {len(tokens)} tokens')
    
    print('\n4. Fetching prices...')
    cache = load_price_cache()
    dates = [month_start.strftime('%Y-%m-%d'), month_end.strftime('%Y-%m-%d')]
    for token in tokens:
        for d in dates:
            if f'{token}_{d}' not in cache or cache.get(f'{token}_{d}', 0) == 0:
                fetch_price(token, d, cache)
    save_price_cache(cache)
    
    wb = Workbook()
    print('\n5. Creating Full Detail tab...')
    create_full_detail(wb, combos, month_start, month_end)
    print('\n6. Creating raw data tabs...')
    create_raw_tabs(wb, data, month_str)
    print('\n7. Creating Pricing tab...')
    create_pricing_tab(wb, tokens, month_start, month_end, cache)
    
    if 'Sheet' in wb.sheetnames:
        del wb['Sheet']
    
    month_folder = f'{month:02d}. {month_start.strftime("%B")}'
    output_dir = os.path.join(GDRIVE_BASE, month_folder)
    os.makedirs(output_dir, exist_ok=True)
    output_file = os.path.join(output_dir, f'Binance_Quantity_Walk_{month_start.strftime("%b%Y")}.xlsx')
    wb.save(output_file)
    
    print(f'\n{"="*60}')
    print(f'COMPLETE! Output saved to:')
    print(f'  {output_file}')
    print(f'{"="*60}')
    return output_file

if __name__ == '__main__':
    month = sys.argv[1] if len(sys.argv) > 1 else '2025-01'
    generate_quantity_walk(month)
