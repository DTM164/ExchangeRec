"""
Method C Full Analysis: True Economic P&L for Pass-Through Accounts
Creates comprehensive Excel report with audit trail
"""

import pandas as pd
import requests
from datetime import datetime, timedelta
import json
import os
import time
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils.dataframe import dataframe_to_rows
from openpyxl.utils import get_column_letter
import shutil

# Configuration
ACCOUNT_MAPPINGS = {
    "35343395": "Main",
    "1017364010": "Strategy 1",
    "1023460964": "Rust 2",
    "1089181156": "Rust 3",
    "1089181292": "Rust 4",
    "1089181306": "Rust 5",
    "1089181430": "Rust 6",
    "1089181447": "Rust 7",
    "1089182373": "Dev Test",
    "1133120674": "TCA Test",
    "1157034741": "Corimara XTS",
    "827604674": "OTC MARKETS 2 XBTOI",
    "840541806": "DMM",
    "907085415": "HFT hedge Account",
    "912184433": "Link Rewards",
    "942106028": "Galevan",
    "969344492": "Fund Strategies Test Account"
}

OTC_UID = "827604674"
ORACLES_UID = "912184433"
PASS_THROUGH_UIDS = [OTC_UID, ORACLES_UID]
PASS_THROUGH_NAMES = ["OTC MARKETS 2 XBTOI", "Link Rewards"]

# Original Binance PDF P&L values for June 2025
ORIGINAL_PDF_PNL = {
    "Main": -5282.88,
    "Strategy 1": 0.47,
    "Rust 2": -15.22,
    "Rust 3": -27.98,
    "Rust 4": -0.04,
    "Rust 5": 11.67,
    "Rust 6": -153.40,
    "Rust 7": 0.00,
    "Dev Test": -0.46,
    "TCA Test": -1.13,
    "Corimara XTS": -12.85,
    "OTC MARKETS 2 XBTOI": -949847.87,
    "DMM": -0.86,
    "HFT hedge Account": 39604.13,
    "Link Rewards": -2261.28,
    "Galevan": -15.07,
    "Fund Strategies Test Account": -0.03
}

# CoinGecko API
COINGECKO_API_KEY = "CG-3smeUDquFfyYC6Zw8aE9Sm9J"
COINGECKO_BASE_URL = "https://pro-api.coingecko.com/api/v3"

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRANSFER_FILE = os.path.join(BASE_DIR, "data", "raw", "transfer_reports", "5e0d014c-f712-11f0-af3e-0e3291b69067-1.csv")
TRADING_FILE = os.path.join(BASE_DIR, "data", "raw", "trading_reports", "fa646a4e-f70d-11f0-91e9-069f3b29e123-1.csv")
PRICE_CACHE_DIR = os.path.join(BASE_DIR, "data", "price_cache")

# Google Drive output
GDRIVE_OUTPUT = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\06. June"
LOCAL_ARCHIVE = r"C:\Users\DanPeterson\Downloads"

# Token to CoinGecko ID mapping
TOKEN_TO_COINGECKO = {
    "AXL": "axelar",
    "ENA": "ethena",
    "USDT": "tether",
    "USDC": "usd-coin",
    "BTC": "bitcoin",
    "ETH": "ethereum",
    "LINK": "chainlink",
}

def get_historical_price(token, date_str, cache=None):
    """Get historical price from CoinGecko with caching"""
    if cache is None:
        cache = {}
    
    cache_key = f"{token}_{date_str}"
    if cache_key in cache:
        return cache[cache_key]
    
    # Stablecoins
    if token.upper() in ["USDT", "USDC", "USD"]:
        cache[cache_key] = 1.0
        return 1.0
    
    # Check file cache
    cache_file = os.path.join(PRICE_CACHE_DIR, f"{token}_prices.json")
    if os.path.exists(cache_file):
        with open(cache_file, 'r') as f:
            file_cache = json.load(f)
            if date_str in file_cache:
                cache[cache_key] = file_cache[date_str]
                return file_cache[date_str]
    else:
        file_cache = {}
    
    # Get from API
    coingecko_id = TOKEN_TO_COINGECKO.get(token.upper(), token.lower())
    
    try:
        dt = datetime.strptime(date_str, "%Y-%m-%d")
        cg_date = dt.strftime("%d-%m-%Y")
        
        url = f"{COINGECKO_BASE_URL}/coins/{coingecko_id}/history"
        params = {"date": cg_date, "localization": "false"}
        headers = {"x-cg-pro-api-key": COINGECKO_API_KEY}
        
        response = requests.get(url, params=params, headers=headers)
        if response.status_code == 200:
            data = response.json()
            price = data.get("market_data", {}).get("current_price", {}).get("usd", None)
            if price:
                cache[cache_key] = price
                file_cache[date_str] = price
                os.makedirs(PRICE_CACHE_DIR, exist_ok=True)
                with open(cache_file, 'w') as f:
                    json.dump(file_cache, f, indent=2)
                return price
        
        print(f"Warning: Could not get price for {token} on {date_str}: {response.status_code}")
        time.sleep(0.5)
        
    except Exception as e:
        print(f"Error getting price for {token} on {date_str}: {e}")
    
    return None

def load_transfers():
    df = pd.read_csv(TRANSFER_FILE)
    df['Tran Time'] = pd.to_datetime(df['Tran Time'])
    df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')
    df['From'] = df['From'].astype(str)
    df['To'] = df['To'].astype(str)
    return df

def load_trades():
    df = pd.read_csv(TRADING_FILE)
    df['Insert Time'] = pd.to_datetime(df['Insert Time'])
    df['Price'] = pd.to_numeric(df['Price'], errors='coerce')
    df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')
    df['Fee'] = pd.to_numeric(df['Fee'], errors='coerce')
    df['User ID'] = df['User ID'].astype(str)
    return df

def analyze_account_method_c(account_uid, account_name, transfers, trades, month_start, month_end, price_cache):
    """Analyze single account using Method C"""
    results = {
        'account_name': account_name,
        'account_uid': account_uid,
        'transfers_in': [],
        'transfers_out': [],
        'sales': [],
        'buys': [],
        'method_c_details': [],
        'total_method_c_pnl': 0
    }
    
    # Filter transfers
    acct_transfers_in = transfers[
        (transfers['To'] == account_uid) & 
        (transfers['Status'].isin(['Success', 'SUCCESS'])) &
        (transfers['Tran Time'] >= month_start) &
        (transfers['Tran Time'] <= month_end)
    ]
    acct_transfers_out = transfers[
        (transfers['From'] == account_uid) & 
        (transfers['Status'].isin(['Success', 'SUCCESS'])) &
        (transfers['Tran Time'] >= month_start) &
        (transfers['Tran Time'] <= month_end)
    ]
    
    # Filter trades
    acct_trades = trades[
        (trades['User ID'] == account_uid) &
        (trades['Insert Time'] >= month_start) &
        (trades['Insert Time'] <= month_end)
    ]
    
    acct_sells = acct_trades[acct_trades['Side'] == 'SELL']
    acct_buys = acct_trades[acct_trades['Side'] == 'BUY']
    
    # Store transfer details
    for _, row in acct_transfers_in.iterrows():
        transfer_date = row['Tran Time'].strftime("%Y-%m-%d")
        market_price = get_historical_price(row['Coin'], transfer_date, price_cache)
        results['transfers_in'].append({
            'date': transfer_date,
            'datetime': row['Tran Time'],
            'coin': row['Coin'],
            'amount': row['Amount'],
            'market_price': market_price,
            'market_value': row['Amount'] * market_price if market_price else 0
        })
    
    for _, row in acct_transfers_out.iterrows():
        transfer_date = row['Tran Time'].strftime("%Y-%m-%d")
        market_price = get_historical_price(row['Coin'], transfer_date, price_cache)
        results['transfers_out'].append({
            'date': transfer_date,
            'datetime': row['Tran Time'],
            'coin': row['Coin'],
            'amount': row['Amount'],
            'market_price': market_price,
            'market_value': row['Amount'] * market_price if market_price else 0
        })
    
    # Aggregate sales by symbol
    if len(acct_sells) > 0:
        sells_agg = acct_sells.groupby('Symbol').agg({
            'Quantity': 'sum',
            'Price': 'mean',
            'Fee': 'sum'
        }).reset_index()
        
        for _, row in sells_agg.iterrows():
            symbol = row['Symbol']
            qty = row['Quantity']
            avg_price = row['Price']
            fees = row['Fee']
            proceeds = qty * avg_price
            
            base_token = symbol.replace("USDT", "").replace("USD", "")
            
            # Find transfers in for this token
            token_transfers = [t for t in results['transfers_in'] if t['coin'] == base_token]
            
            if token_transfers:
                total_transferred = sum([t['amount'] for t in token_transfers])
                total_transfer_value = sum([t['market_value'] for t in token_transfers])
                avg_transfer_price = total_transfer_value / total_transferred if total_transferred > 0 else 0
            else:
                # Check pre-month transfers
                pre_month_transfers = transfers[
                    (transfers['To'] == account_uid) &
                    (transfers['Status'].isin(['Success', 'SUCCESS'])) &
                    (transfers['Tran Time'] < month_start) &
                    (transfers['Coin'] == base_token)
                ].sort_values('Tran Time', ascending=False)
                
                if len(pre_month_transfers) > 0:
                    latest = pre_month_transfers.iloc[0]
                    transfer_date = latest['Tran Time'].strftime("%Y-%m-%d")
                    avg_transfer_price = get_historical_price(base_token, transfer_date, price_cache) or 0
                else:
                    avg_transfer_price = 0
            
            # Method C calculation
            cost_at_transfer = qty * avg_transfer_price
            method_c_pnl = proceeds - cost_at_transfer - fees
            
            results['sales'].append({
                'symbol': symbol,
                'quantity': qty,
                'avg_sale_price': avg_price,
                'proceeds': proceeds,
                'fees': fees
            })
            
            results['method_c_details'].append({
                'symbol': symbol,
                'qty_sold': qty,
                'avg_sale_price': avg_price,
                'sale_proceeds': proceeds,
                'avg_transfer_price': avg_transfer_price,
                'cost_at_transfer': cost_at_transfer,
                'fees': fees,
                'method_c_pnl': method_c_pnl
            })
            
            results['total_method_c_pnl'] += method_c_pnl
    
    # Aggregate buys
    if len(acct_buys) > 0:
        buys_agg = acct_buys.groupby('Symbol').agg({
            'Quantity': 'sum',
            'Price': 'mean',
            'Fee': 'sum'
        }).reset_index()
        
        for _, row in buys_agg.iterrows():
            results['buys'].append({
                'symbol': row['Symbol'],
                'quantity': row['Quantity'],
                'avg_buy_price': row['Price'],
                'cost': row['Quantity'] * row['Price'],
                'fees': row['Fee']
            })
    
    return results

def create_excel_report(otc_results, oracles_results, month_name, year):
    """Create comprehensive Excel report with full audit trail"""
    wb = Workbook()
    
    # Styles
    header_font = Font(bold=True, size=12)
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    header_font_white = Font(bold=True, size=12, color="FFFFFF")
    money_format = '#,##0.00'
    pct_format = '0.00%'
    yellow_fill = PatternFill(start_color="FFFF00", end_color="FFFF00", fill_type="solid")
    green_fill = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
    red_fill = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")
    thin_border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    
    # ==================== SHEET 1: EXECUTIVE SUMMARY ====================
    ws1 = wb.active
    ws1.title = "Executive Summary"
    
    # Title
    ws1['A1'] = f"BINANCE P&L ANALYSIS - {month_name.upper()} {year}"
    ws1['A1'].font = Font(bold=True, size=16)
    ws1.merge_cells('A1:F1')
    
    ws1['A2'] = "Method C: True Economic P&L (Market Price at Transfer)"
    ws1['A2'].font = Font(italic=True, size=11)
    
    # Summary table
    ws1['A4'] = "PERFORMANCE SUMMARY"
    ws1['A4'].font = header_font
    
    headers = ['Category', 'Binance PDF P&L', 'Method C P&L', 'Adjustment', 'Notes']
    for col, header in enumerate(headers, 1):
        cell = ws1.cell(row=5, column=col, value=header)
        cell.font = header_font_white
        cell.fill = header_fill
        cell.border = thin_border
    
    # Calculate totals
    trading_accounts = [k for k in ORIGINAL_PDF_PNL.keys() if k not in PASS_THROUGH_NAMES]
    trading_pnl = sum([ORIGINAL_PDF_PNL[k] for k in trading_accounts])
    
    otc_original = ORIGINAL_PDF_PNL.get("OTC MARKETS 2 XBTOI", 0)
    oracles_original = ORIGINAL_PDF_PNL.get("Link Rewards", 0)
    
    otc_method_c = otc_results['total_method_c_pnl']
    oracles_method_c = oracles_results['total_method_c_pnl']
    
    data_rows = [
        ("Trading Accounts (EMM, DMM, AM, DEV)", trading_pnl, trading_pnl, 0, "No change - actual trading"),
        ("OTC MARKETS 2 XBTOI*", otc_original, otc_method_c, otc_method_c - otc_original, "Pass-through: Method C applied"),
        ("Link Rewards (Oracles)*", oracles_original, oracles_method_c, oracles_method_c - oracles_original, "Pass-through: Method C applied"),
        ("", "", "", "", ""),
        ("TOTAL (All Accounts)", 
         trading_pnl + otc_original + oracles_original,
         trading_pnl + otc_method_c + oracles_method_c,
         (otc_method_c - otc_original) + (oracles_method_c - oracles_original),
         ""),
        ("", "", "", "", ""),
        ("TRUE TRADING PERFORMANCE", trading_pnl, trading_pnl, 0, "Excludes pass-through"),
        ("PASS-THROUGH ADJUSTED", otc_original + oracles_original, otc_method_c + oracles_method_c, 
         (otc_method_c + oracles_method_c) - (otc_original + oracles_original), "OTC + Oracles with Method C"),
    ]
    
    for row_idx, row_data in enumerate(data_rows, 6):
        for col_idx, value in enumerate(row_data, 1):
            cell = ws1.cell(row=row_idx, column=col_idx, value=value)
            cell.border = thin_border
            if col_idx in [2, 3, 4] and isinstance(value, (int, float)):
                cell.number_format = money_format
            if row_data[0] in ["TOTAL (All Accounts)", "TRUE TRADING PERFORMANCE", "PASS-THROUGH ADJUSTED"]:
                cell.font = Font(bold=True)
            if "OTC" in str(row_data[0]) or "Oracles" in str(row_data[0]) or "Link Rewards" in str(row_data[0]):
                cell.fill = yellow_fill
    
    # Key insight
    ws1['A16'] = "KEY INSIGHT"
    ws1['A16'].font = header_font
    ws1['A17'] = f"Method C adjustment: ${(otc_method_c - otc_original) + (oracles_method_c - oracles_original):,.2f}"
    ws1['A18'] = "Pass-through accounts show cost-basis 'losses' that don't reflect actual economic performance."
    ws1['A19'] = "Method C values tokens at market price when transferred in, showing true spread/fee income."
    
    # Adjust column widths
    ws1.column_dimensions['A'].width = 35
    ws1.column_dimensions['B'].width = 18
    ws1.column_dimensions['C'].width = 18
    ws1.column_dimensions['D'].width = 18
    ws1.column_dimensions['E'].width = 40
    
    # ==================== SHEET 2: OTC DETAIL ====================
    ws2 = wb.create_sheet("OTC Detail")
    
    ws2['A1'] = "OTC MARKETS 2 XBTOI - METHOD C ANALYSIS"
    ws2['A1'].font = Font(bold=True, size=14)
    
    ws2['A3'] = "ORIGINAL (Binance PDF)"
    ws2['A3'].font = header_font
    ws2['B3'] = otc_original
    ws2['B3'].number_format = money_format
    ws2['B3'].fill = red_fill
    
    ws2['A4'] = "METHOD C P&L"
    ws2['A4'].font = header_font
    ws2['B4'] = otc_method_c
    ws2['B4'].number_format = money_format
    ws2['B4'].fill = green_fill
    
    ws2['A5'] = "ADJUSTMENT"
    ws2['A5'].font = header_font
    ws2['B5'] = f"=B4-B3"
    ws2['B5'].number_format = money_format
    
    # Transfers In
    ws2['A7'] = "TRANSFERS INTO OTC"
    ws2['A7'].font = header_font
    
    transfer_headers = ['Date', 'Coin', 'Amount', 'Market Price', 'Market Value']
    for col, header in enumerate(transfer_headers, 1):
        cell = ws2.cell(row=8, column=col, value=header)
        cell.font = header_font_white
        cell.fill = header_fill
        cell.border = thin_border
    
    row = 9
    for t in otc_results['transfers_in']:
        ws2.cell(row=row, column=1, value=t['date']).border = thin_border
        ws2.cell(row=row, column=2, value=t['coin']).border = thin_border
        ws2.cell(row=row, column=3, value=t['amount']).number_format = '#,##0.00'
        ws2.cell(row=row, column=3).border = thin_border
        ws2.cell(row=row, column=4, value=t['market_price']).number_format = '$#,##0.0000'
        ws2.cell(row=row, column=4).border = thin_border
        ws2.cell(row=row, column=5, value=t['market_value']).number_format = money_format
        ws2.cell(row=row, column=5).border = thin_border
        row += 1
    
    # Total transfers
    ws2.cell(row=row, column=1, value="TOTAL").font = Font(bold=True)
    ws2.cell(row=row, column=5, value=sum([t['market_value'] for t in otc_results['transfers_in']])).number_format = money_format
    ws2.cell(row=row, column=5).font = Font(bold=True)
    row += 2
    
    # Sales
    ws2.cell(row=row, column=1, value="SALES FROM OTC").font = header_font
    row += 1
    
    sale_headers = ['Symbol', 'Qty Sold', 'Avg Sale Price', 'Sale Proceeds', 'Avg Transfer Price', 'Cost at Transfer', 'Fees', 'Method C P&L']
    for col, header in enumerate(sale_headers, 1):
        cell = ws2.cell(row=row, column=col, value=header)
        cell.font = header_font_white
        cell.fill = header_fill
        cell.border = thin_border
    row += 1
    
    for d in otc_results['method_c_details']:
        ws2.cell(row=row, column=1, value=d['symbol']).border = thin_border
        ws2.cell(row=row, column=2, value=d['qty_sold']).number_format = '#,##0.00'
        ws2.cell(row=row, column=2).border = thin_border
        ws2.cell(row=row, column=3, value=d['avg_sale_price']).number_format = '$#,##0.0000'
        ws2.cell(row=row, column=3).border = thin_border
        ws2.cell(row=row, column=4, value=d['sale_proceeds']).number_format = money_format
        ws2.cell(row=row, column=4).border = thin_border
        ws2.cell(row=row, column=5, value=d['avg_transfer_price']).number_format = '$#,##0.0000'
        ws2.cell(row=row, column=5).border = thin_border
        ws2.cell(row=row, column=6, value=d['cost_at_transfer']).number_format = money_format
        ws2.cell(row=row, column=6).border = thin_border
        ws2.cell(row=row, column=7, value=d['fees']).number_format = money_format
        ws2.cell(row=row, column=7).border = thin_border
        ws2.cell(row=row, column=8, value=d['method_c_pnl']).number_format = money_format
        ws2.cell(row=row, column=8).border = thin_border
        row += 1
    
    # Total
    ws2.cell(row=row, column=1, value="TOTAL").font = Font(bold=True)
    ws2.cell(row=row, column=8, value=otc_results['total_method_c_pnl']).number_format = money_format
    ws2.cell(row=row, column=8).font = Font(bold=True)
    ws2.cell(row=row, column=8).fill = green_fill
    
    # Adjust column widths
    for col in range(1, 9):
        ws2.column_dimensions[get_column_letter(col)].width = 18
    
    # ==================== SHEET 3: ORACLES DETAIL ====================
    ws3 = wb.create_sheet("Oracles Detail")
    
    ws3['A1'] = "LINK REWARDS (ORACLES) - METHOD C ANALYSIS"
    ws3['A1'].font = Font(bold=True, size=14)
    
    ws3['A3'] = "ORIGINAL (Binance PDF)"
    ws3['A3'].font = header_font
    ws3['B3'] = oracles_original
    ws3['B3'].number_format = money_format
    ws3['B3'].fill = red_fill
    
    ws3['A4'] = "METHOD C P&L"
    ws3['A4'].font = header_font
    ws3['B4'] = oracles_method_c
    ws3['B4'].number_format = money_format
    if oracles_method_c > oracles_original:
        ws3['B4'].fill = green_fill
    
    ws3['A5'] = "ADJUSTMENT"
    ws3['A5'].font = header_font
    ws3['B5'] = f"=B4-B3"
    ws3['B5'].number_format = money_format
    
    # Transfers In
    ws3['A7'] = "TRANSFERS INTO ORACLES"
    ws3['A7'].font = header_font
    
    for col, header in enumerate(transfer_headers, 1):
        cell = ws3.cell(row=8, column=col, value=header)
        cell.font = header_font_white
        cell.fill = header_fill
        cell.border = thin_border
    
    row = 9
    for t in oracles_results['transfers_in']:
        ws3.cell(row=row, column=1, value=t['date']).border = thin_border
        ws3.cell(row=row, column=2, value=t['coin']).border = thin_border
        ws3.cell(row=row, column=3, value=t['amount']).number_format = '#,##0.00'
        ws3.cell(row=row, column=3).border = thin_border
        ws3.cell(row=row, column=4, value=t['market_price']).number_format = '$#,##0.0000'
        ws3.cell(row=row, column=4).border = thin_border
        ws3.cell(row=row, column=5, value=t['market_value']).number_format = money_format
        ws3.cell(row=row, column=5).border = thin_border
        row += 1
    
    if not oracles_results['transfers_in']:
        ws3.cell(row=row, column=1, value="No transfers in this month")
        row += 1
    
    # Total transfers
    ws3.cell(row=row, column=1, value="TOTAL").font = Font(bold=True)
    ws3.cell(row=row, column=5, value=sum([t['market_value'] for t in oracles_results['transfers_in']])).number_format = money_format
    ws3.cell(row=row, column=5).font = Font(bold=True)
    row += 2
    
    # Sales
    ws3.cell(row=row, column=1, value="SALES FROM ORACLES").font = header_font
    row += 1
    
    for col, header in enumerate(sale_headers, 1):
        cell = ws3.cell(row=row, column=col, value=header)
        cell.font = header_font_white
        cell.fill = header_fill
        cell.border = thin_border
    row += 1
    
    for d in oracles_results['method_c_details']:
        ws3.cell(row=row, column=1, value=d['symbol']).border = thin_border
        ws3.cell(row=row, column=2, value=d['qty_sold']).number_format = '#,##0.00'
        ws3.cell(row=row, column=2).border = thin_border
        ws3.cell(row=row, column=3, value=d['avg_sale_price']).number_format = '$#,##0.0000'
        ws3.cell(row=row, column=3).border = thin_border
        ws3.cell(row=row, column=4, value=d['sale_proceeds']).number_format = money_format
        ws3.cell(row=row, column=4).border = thin_border
        ws3.cell(row=row, column=5, value=d['avg_transfer_price']).number_format = '$#,##0.0000'
        ws3.cell(row=row, column=5).border = thin_border
        ws3.cell(row=row, column=6, value=d['cost_at_transfer']).number_format = money_format
        ws3.cell(row=row, column=6).border = thin_border
        ws3.cell(row=row, column=7, value=d['fees']).number_format = money_format
        ws3.cell(row=row, column=7).border = thin_border
        ws3.cell(row=row, column=8, value=d['method_c_pnl']).number_format = money_format
        ws3.cell(row=row, column=8).border = thin_border
        row += 1
    
    if not oracles_results['method_c_details']:
        ws3.cell(row=row, column=1, value="No sales this month")
        row += 1
    
    # Total
    ws3.cell(row=row, column=1, value="TOTAL").font = Font(bold=True)
    ws3.cell(row=row, column=8, value=oracles_results['total_method_c_pnl']).number_format = money_format
    ws3.cell(row=row, column=8).font = Font(bold=True)
    
    for col in range(1, 9):
        ws3.column_dimensions[get_column_letter(col)].width = 18
    
    # ==================== SHEET 4: METHODOLOGY ====================
    ws4 = wb.create_sheet("Methodology")
    
    methodology_text = [
        ("METHODOLOGY: Method C - True Economic P&L", True, 14),
        ("", False, 11),
        ("OVERVIEW", True, 12),
        ("Binance P&L reports use cost-basis accounting. When tokens are transferred between accounts,", False, 11),
        ("they carry their original acquisition cost. This creates misleading P&L for pass-through accounts", False, 11),
        ("like OTC and Oracles, which show large 'losses' even when actual cash flow is positive.", False, 11),
        ("", False, 11),
        ("Method C calculates P&L using market price at the time tokens are transferred IN,", False, 11),
        ("providing a true measure of economic performance (spread/fee income).", False, 11),
        ("", False, 11),
        ("CALCULATION", True, 12),
        ("Method C P&L = Sale Proceeds - (Quantity Sold × Market Price at Transfer) - Fees", False, 11),
        ("", False, 11),
        ("Where:", False, 11),
        ("  • Sale Proceeds = Quantity Sold × Average Sale Price", False, 11),
        ("  • Market Price at Transfer = CoinGecko historical price on transfer date", False, 11),
        ("  • Fees = Trading fees from exchange", False, 11),
        ("", False, 11),
        ("DATA SOURCES", True, 12),
        ("  • Binance P&L PDF: Original cost-basis P&L", False, 11),
        ("  • Transfer Report: Token movements between accounts with timestamps", False, 11),
        ("  • Trading Report: All buy/sell trades with prices and quantities", False, 11),
        ("  • CoinGecko API: Historical market prices (Pro API with caching)", False, 11),
        ("", False, 11),
        ("PASS-THROUGH ACCOUNTS", True, 12),
        ("  • OTC MARKETS 2 XBTOI: Client assets traded; actual income = spread/fees", False, 11),
        ("  • Link Rewards (Oracles): Validator rewards converted; actual income = conversion margin", False, 11),
        ("", False, 11),
        ("These accounts marked with * throughout report.", False, 11),
        ("", False, 11),
        ("AUDIT TRAIL", True, 12),
        ("  • All transfer dates and amounts documented in Detail sheets", False, 11),
        ("  • Market prices sourced from CoinGecko with date stamps", False, 11),
        ("  • Original Binance PDF values preserved for reconciliation", False, 11),
        ("  • Formulas show calculation methodology", False, 11),
    ]
    
    for row_idx, (text, is_bold, font_size) in enumerate(methodology_text, 1):
        cell = ws4.cell(row=row_idx, column=1, value=text)
        cell.font = Font(bold=is_bold, size=font_size)
    
    ws4.column_dimensions['A'].width = 100
    
    return wb

def main():
    print("="*60)
    print("METHOD C FULL ANALYSIS - JUNE 2025")
    print("="*60)
    
    # Load data
    print("\n1. Loading data...")
    transfers = load_transfers()
    trades = load_trades()
    
    june_start = datetime(2025, 6, 1)
    june_end = datetime(2025, 6, 30, 23, 59, 59)
    
    price_cache = {}
    
    # Analyze OTC
    print("\n2. Analyzing OTC (Method C)...")
    otc_results = analyze_account_method_c(
        OTC_UID, "OTC MARKETS 2 XBTOI", 
        transfers, trades, june_start, june_end, price_cache
    )
    print(f"   OTC Method C P&L: ${otc_results['total_method_c_pnl']:,.2f}")
    
    # Analyze Oracles
    print("\n3. Analyzing Oracles (Method C)...")
    oracles_results = analyze_account_method_c(
        ORACLES_UID, "Link Rewards",
        transfers, trades, june_start, june_end, price_cache
    )
    print(f"   Oracles Method C P&L: ${oracles_results['total_method_c_pnl']:,.2f}")
    
    # Create Excel report
    print("\n4. Creating Excel report...")
    wb = create_excel_report(otc_results, oracles_results, "June", 2025)
    
    # Archive old file if exists
    output_filename = "6. Binance_PNL_Jun2025_Analysis.xlsx"
    gdrive_path = os.path.join(GDRIVE_OUTPUT, output_filename)
    
    if os.path.exists(gdrive_path):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        archive_name = f"ARCHIVE_6_Binance_PNL_Jun2025_Analysis_{timestamp}.xlsx"
        archive_path = os.path.join(LOCAL_ARCHIVE, archive_name)
        print(f"\n5. Archiving old version to: {archive_path}")
        shutil.copy(gdrive_path, archive_path)
    
    # Save new file to Google Drive
    print(f"\n6. Saving to Google Drive: {gdrive_path}")
    wb.save(gdrive_path)
    
    # Also save locally
    local_output = os.path.join(BASE_DIR, "outputs", output_filename)
    wb.save(local_output)
    print(f"   Also saved locally: {local_output}")
    
    # Summary
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    
    otc_original = ORIGINAL_PDF_PNL.get("OTC MARKETS 2 XBTOI", 0)
    oracles_original = ORIGINAL_PDF_PNL.get("Link Rewards", 0)
    
    print(f"\nOTC:")
    print(f"  Original (PDF): ${otc_original:,.2f}")
    print(f"  Method C:       ${otc_results['total_method_c_pnl']:,.2f}")
    print(f"  Adjustment:     ${otc_results['total_method_c_pnl'] - otc_original:,.2f}")
    
    print(f"\nOracles:")
    print(f"  Original (PDF): ${oracles_original:,.2f}")
    print(f"  Method C:       ${oracles_results['total_method_c_pnl']:,.2f}")
    print(f"  Adjustment:     ${oracles_results['total_method_c_pnl'] - oracles_original:,.2f}")
    
    total_adjustment = (otc_results['total_method_c_pnl'] - otc_original) + (oracles_results['total_method_c_pnl'] - oracles_original)
    print(f"\nTOTAL ADJUSTMENT: ${total_adjustment:,.2f}")
    
    print("\n✅ Complete!")

if __name__ == "__main__":
    main()
