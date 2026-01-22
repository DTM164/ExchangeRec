"""
Binance P&L Analysis - Economic P&L (Transfer-Date Valuation)
Creates comprehensive Excel report with full audit trail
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

GROUPINGS = {
    "EMM": ["Main", "HFT hedge Account", "Rust 2", "Rust 3", "Rust 4", "Rust 5", "Rust 6", "Rust 7", "TCA Test"],
    "OTC": ["OTC MARKETS 2 XBTOI"],
    "DMM": ["DMM"],
    "Oracles": ["Link Rewards"],
    "AM": ["Galevan", "Fund Strategies Test Account", "Strategy 1", "Corimara XTS"],
    "DEV": ["Dev Test"]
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

# Product breakdown from PDF (June 2025)
ORIGINAL_PDF_BY_PRODUCT = {
    "Spot": -55524.27,
    "Margin": 14.60,
    "UM Futures": 39376.80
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
GDRIVE_PDF_PATH = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\06. June\6. Jun.pdf"
LOCAL_ARCHIVE = r"C:\Users\DanPeterson\Downloads"

# Token to CoinGecko ID mapping (expanded)
TOKEN_TO_COINGECKO = {
    "AXL": "axelar",
    "ENA": "ethena",
    "USDT": "tether",
    "USDC": "usd-coin",
    "BTC": "bitcoin",
    "ETH": "ethereum",
    "LINK": "chainlink",
    "ALGO": "algorand",
    "WOO": "woo-network",
    "ETHW": "ethereum-pow-iou",
    "BCH": "bitcoin-cash",
    "SOL": "solana",
    "XLM": "stellar",
    "LTC": "litecoin",
    "ADA": "cardano",
    "DOGE": "dogecoin",
    "XRP": "ripple",
    "DOT": "polkadot",
    "AVAX": "avalanche-2",
    "MATIC": "matic-network",
    "SHIB": "shiba-inu",
    "TRX": "tron",
    "UNI": "uniswap",
    "ATOM": "cosmos",
    "ETC": "ethereum-classic",
    "FIL": "filecoin",
    "NEAR": "near",
    "APT": "aptos",
    "ARB": "arbitrum",
    "OP": "optimism",
}

# Store all prices used for Pricing tab
PRICES_USED = []

def get_historical_price(token, date_str, cache=None):
    """Get historical price from CoinGecko with caching"""
    global PRICES_USED
    
    if cache is None:
        cache = {}
    
    cache_key = f"{token}_{date_str}"
    if cache_key in cache:
        return cache[cache_key]
    
    # Stablecoins
    if token.upper() in ["USDT", "USDC", "USD", "BUSD", "DAI", "TUSD"]:
        cache[cache_key] = 1.0
        PRICES_USED.append({'Token': token, 'Date': date_str, 'Price': 1.0, 'Source': 'Stablecoin (pegged)'})
        return 1.0
    
    # Check file cache
    cache_file = os.path.join(PRICE_CACHE_DIR, f"{token}_prices.json")
    if os.path.exists(cache_file):
        with open(cache_file, 'r') as f:
            file_cache = json.load(f)
            if date_str in file_cache:
                cache[cache_key] = file_cache[date_str]
                PRICES_USED.append({'Token': token, 'Date': date_str, 'Price': file_cache[date_str], 'Source': 'CoinGecko (cached)'})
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
                PRICES_USED.append({'Token': token, 'Date': date_str, 'Price': price, 'Source': 'CoinGecko API'})
                return price
        
        print(f"Warning: Could not get price for {token} ({coingecko_id}) on {date_str}: {response.status_code}")
        PRICES_USED.append({'Token': token, 'Date': date_str, 'Price': None, 'Source': f'API Error: {response.status_code}'})
        time.sleep(0.5)
        
    except Exception as e:
        print(f"Error getting price for {token} on {date_str}: {e}")
        PRICES_USED.append({'Token': token, 'Date': date_str, 'Price': None, 'Source': f'Error: {str(e)}'})
    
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

def analyze_account_economic_pnl(account_uid, account_name, transfers, trades, month_start, month_end, price_cache):
    """Analyze single account using Economic P&L (Transfer-Date Valuation)"""
    results = {
        'account_name': account_name,
        'account_uid': account_uid,
        'transfers_in': [],
        'transfers_out': [],
        'sales': [],
        'buys': [],
        'economic_pnl_details': [],
        'total_economic_pnl': 0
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
            
            base_token = symbol.replace("USDT", "").replace("USD", "").replace("USDC", "")
            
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
            
            # Economic P&L calculation
            cost_at_transfer = qty * avg_transfer_price
            economic_pnl = proceeds - cost_at_transfer - fees
            
            results['sales'].append({
                'symbol': symbol,
                'quantity': qty,
                'avg_sale_price': avg_price,
                'proceeds': proceeds,
                'fees': fees
            })
            
            results['economic_pnl_details'].append({
                'symbol': symbol,
                'qty_sold': qty,
                'avg_sale_price': avg_price,
                'sale_proceeds': proceeds,
                'avg_transfer_price': avg_transfer_price,
                'cost_at_transfer': cost_at_transfer,
                'fees': fees,
                'economic_pnl': economic_pnl
            })
            
            results['total_economic_pnl'] += economic_pnl
    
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

def get_account_group(account_name):
    """Get the group for an account"""
    for group, accounts in GROUPINGS.items():
        if account_name in accounts:
            return group
    return "Other"

def create_excel_report(otc_results, oracles_results, month_name, year):
    """Create comprehensive Excel report with full audit trail"""
    wb = Workbook()
    
    # Styles
    header_font = Font(bold=True, size=12)
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    header_font_white = Font(bold=True, size=12, color="FFFFFF")
    money_format = '#,##0.00'
    price_format = '$#,##0.0000'
    yellow_fill = PatternFill(start_color="FFFF00", end_color="FFFF00", fill_type="solid")
    green_fill = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
    red_fill = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")
    gray_fill = PatternFill(start_color="D9D9D9", end_color="D9D9D9", fill_type="solid")
    thin_border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    
    # ==================== SHEET 1: REPORT INFO ====================
    ws_info = wb.active
    ws_info.title = "Report Info"
    
    info_data = [
        ("Field", "Value"),
        ("Report Type", "Binance P&L Analysis"),
        ("Period", f"{month_name} {year}"),
        ("Generated On", datetime.now().strftime("%d %b %Y %H:%M:%S")),
        ("Master User ID", "35343395"),
        ("User Name", "XBTO International Ltd."),
        ("Data Period", f"01 {month_name} {year} to 30 {month_name} {year}"),
        ("", ""),
        ("Analysis Type", "Economic P&L (Transfer-Date Valuation)"),
        ("Description", "P&L calculated using market price at time of transfer, not original cost basis"),
        ("", ""),
        ("Source PDF", GDRIVE_PDF_PATH),
    ]
    
    for row_idx, (field, value) in enumerate(info_data, 1):
        ws_info.cell(row=row_idx, column=1, value=field).font = Font(bold=True) if row_idx == 1 else Font()
        ws_info.cell(row=row_idx, column=2, value=value)
        if row_idx == 1:
            ws_info.cell(row=row_idx, column=1).fill = header_fill
            ws_info.cell(row=row_idx, column=1).font = header_font_white
            ws_info.cell(row=row_idx, column=2).fill = header_fill
            ws_info.cell(row=row_idx, column=2).font = header_font_white
    
    ws_info.column_dimensions['A'].width = 20
    ws_info.column_dimensions['B'].width = 80
    
    # ==================== SHEET 2: EXECUTIVE SUMMARY ====================
    ws_summary = wb.create_sheet("Summary")
    
    ws_summary['A1'] = f"BINANCE P&L SUMMARY - {month_name.upper()} {year}"
    ws_summary['A1'].font = Font(bold=True, size=16)
    ws_summary.merge_cells('A1:F1')
    
    ws_summary['A3'] = "P&L BY ACCOUNT"
    ws_summary['A3'].font = header_font
    
    # Headers
    headers = ['Account Name', 'UID', 'Group', 'Binance PDF P&L (USDT)', 'Economic P&L (USDT)', 'Adjustment', 'Notes']
    for col, header in enumerate(headers, 1):
        cell = ws_summary.cell(row=4, column=col, value=header)
        cell.font = header_font_white
        cell.fill = header_fill
        cell.border = thin_border
    
    # All accounts individually
    row = 5
    total_pdf = 0
    total_economic = 0
    
    # Sort accounts by group for better organization
    sorted_accounts = sorted(ORIGINAL_PDF_PNL.items(), key=lambda x: (get_account_group(x[0]), x[0]))
    
    for account_name, pdf_pnl in sorted_accounts:
        account_uid = [uid for uid, name in ACCOUNT_MAPPINGS.items() if name == account_name]
        account_uid = account_uid[0] if account_uid else ""
        group = get_account_group(account_name)
        
        # Get economic P&L
        if account_name == "OTC MARKETS 2 XBTOI":
            economic_pnl = otc_results['total_economic_pnl']
            notes = "* Pass-through: Economic P&L applied"
        elif account_name == "Link Rewards":
            economic_pnl = oracles_results['total_economic_pnl']
            notes = "* Pass-through: Economic P&L applied"
        else:
            economic_pnl = pdf_pnl  # No adjustment for trading accounts
            notes = ""
        
        adjustment = economic_pnl - pdf_pnl
        
        ws_summary.cell(row=row, column=1, value=account_name).border = thin_border
        ws_summary.cell(row=row, column=2, value=account_uid).border = thin_border
        ws_summary.cell(row=row, column=3, value=group).border = thin_border
        
        cell_pdf = ws_summary.cell(row=row, column=4, value=pdf_pnl)
        cell_pdf.number_format = money_format
        cell_pdf.border = thin_border
        
        cell_econ = ws_summary.cell(row=row, column=5, value=economic_pnl)
        cell_econ.number_format = money_format
        cell_econ.border = thin_border
        
        cell_adj = ws_summary.cell(row=row, column=6, value=adjustment)
        cell_adj.number_format = money_format
        cell_adj.border = thin_border
        
        ws_summary.cell(row=row, column=7, value=notes).border = thin_border
        
        # Highlight pass-through accounts
        if account_name in PASS_THROUGH_NAMES:
            for col in range(1, 8):
                ws_summary.cell(row=row, column=col).fill = yellow_fill
        
        total_pdf += pdf_pnl
        total_economic += economic_pnl
        row += 1
    
    # Total row
    row += 1
    ws_summary.cell(row=row, column=1, value="TOTAL").font = Font(bold=True)
    ws_summary.cell(row=row, column=1).fill = gray_fill
    ws_summary.cell(row=row, column=2).fill = gray_fill
    ws_summary.cell(row=row, column=3).fill = gray_fill
    
    cell_total_pdf = ws_summary.cell(row=row, column=4, value=total_pdf)
    cell_total_pdf.number_format = money_format
    cell_total_pdf.font = Font(bold=True)
    cell_total_pdf.fill = gray_fill
    
    cell_total_econ = ws_summary.cell(row=row, column=5, value=total_economic)
    cell_total_econ.number_format = money_format
    cell_total_econ.font = Font(bold=True)
    cell_total_econ.fill = gray_fill
    
    cell_total_adj = ws_summary.cell(row=row, column=6, value=total_economic - total_pdf)
    cell_total_adj.number_format = money_format
    cell_total_adj.font = Font(bold=True)
    cell_total_adj.fill = gray_fill
    
    ws_summary.cell(row=row, column=7).fill = gray_fill
    
    # Key insight
    row += 3
    ws_summary.cell(row=row, column=1, value="KEY INSIGHT").font = header_font
    row += 1
    ws_summary.cell(row=row, column=1, value=f"Total adjustment from Economic P&L valuation: ${total_economic - total_pdf:,.2f}")
    row += 1
    ws_summary.cell(row=row, column=1, value="* Pass-through accounts (OTC, Oracles) show cost-basis 'losses' that don't reflect actual trading performance.")
    row += 1
    ws_summary.cell(row=row, column=1, value="  Economic P&L values tokens at market price when transferred in, showing true spread/fee income.")
    
    # Adjust column widths
    ws_summary.column_dimensions['A'].width = 30
    ws_summary.column_dimensions['B'].width = 15
    ws_summary.column_dimensions['C'].width = 12
    ws_summary.column_dimensions['D'].width = 22
    ws_summary.column_dimensions['E'].width = 22
    ws_summary.column_dimensions['F'].width = 15
    ws_summary.column_dimensions['G'].width = 35
    
    # ==================== SHEET 3: PIVOT TABLES ====================
    ws_pivot = wb.create_sheet("Pivot Tables")
    
    # P&L by Account (sorted by performance)
    ws_pivot['A1'] = "P&L BY ACCOUNT"
    ws_pivot['A1'].font = header_font
    
    ws_pivot['A2'] = "Account Name"
    ws_pivot['B2'] = "Economic P&L (USDT)"
    ws_pivot['A2'].font = header_font_white
    ws_pivot['A2'].fill = header_fill
    ws_pivot['B2'].font = header_font_white
    ws_pivot['B2'].fill = header_fill
    
    # Sort by P&L descending
    account_pnl = []
    for account_name, pdf_pnl in ORIGINAL_PDF_PNL.items():
        if account_name == "OTC MARKETS 2 XBTOI":
            economic_pnl = otc_results['total_economic_pnl']
        elif account_name == "Link Rewards":
            economic_pnl = oracles_results['total_economic_pnl']
        else:
            economic_pnl = pdf_pnl
        account_pnl.append((account_name, economic_pnl))
    
    account_pnl.sort(key=lambda x: x[1], reverse=True)
    
    row = 3
    for account_name, pnl in account_pnl:
        ws_pivot.cell(row=row, column=1, value=account_name).border = thin_border
        cell = ws_pivot.cell(row=row, column=2, value=pnl)
        cell.number_format = money_format
        cell.border = thin_border
        if pnl > 0:
            cell.fill = green_fill
        elif pnl < 0:
            cell.fill = red_fill
        row += 1
    
    # Total
    ws_pivot.cell(row=row, column=1, value="TOTAL").font = Font(bold=True)
    ws_pivot.cell(row=row, column=2, value=sum([p[1] for p in account_pnl])).number_format = money_format
    ws_pivot.cell(row=row, column=2).font = Font(bold=True)
    
    # P&L by Product (from original PDF)
    ws_pivot['D1'] = "P&L BY PRODUCT"
    ws_pivot['D1'].font = header_font
    
    ws_pivot['D2'] = "Product"
    ws_pivot['E2'] = "Total PNL (USDT)"
    ws_pivot['D2'].font = header_font_white
    ws_pivot['D2'].fill = header_fill
    ws_pivot['E2'].font = header_font_white
    ws_pivot['E2'].fill = header_fill
    
    row = 3
    for product, pnl in ORIGINAL_PDF_BY_PRODUCT.items():
        ws_pivot.cell(row=row, column=4, value=product).border = thin_border
        cell = ws_pivot.cell(row=row, column=5, value=pnl)
        cell.number_format = money_format
        cell.border = thin_border
        if pnl > 0:
            cell.fill = green_fill
        elif pnl < 0:
            cell.fill = red_fill
        row += 1
    
    ws_pivot.cell(row=row, column=4, value="TOTAL").font = Font(bold=True)
    ws_pivot.cell(row=row, column=5, value=sum(ORIGINAL_PDF_BY_PRODUCT.values())).number_format = money_format
    ws_pivot.cell(row=row, column=5).font = Font(bold=True)
    
    # P&L by Group
    ws_pivot['G1'] = "P&L BY GROUP"
    ws_pivot['G1'].font = header_font
    
    ws_pivot['G2'] = "Group"
    ws_pivot['H2'] = "Economic P&L (USDT)"
    ws_pivot['G2'].font = header_font_white
    ws_pivot['G2'].fill = header_fill
    ws_pivot['H2'].font = header_font_white
    ws_pivot['H2'].fill = header_fill
    
    group_pnl = {}
    for account_name, pdf_pnl in ORIGINAL_PDF_PNL.items():
        group = get_account_group(account_name)
        if account_name == "OTC MARKETS 2 XBTOI":
            economic_pnl = otc_results['total_economic_pnl']
        elif account_name == "Link Rewards":
            economic_pnl = oracles_results['total_economic_pnl']
        else:
            economic_pnl = pdf_pnl
        group_pnl[group] = group_pnl.get(group, 0) + economic_pnl
    
    row = 3
    for group, pnl in sorted(group_pnl.items(), key=lambda x: x[1], reverse=True):
        ws_pivot.cell(row=row, column=7, value=group).border = thin_border
        cell = ws_pivot.cell(row=row, column=8, value=pnl)
        cell.number_format = money_format
        cell.border = thin_border
        if pnl > 0:
            cell.fill = green_fill
        elif pnl < 0:
            cell.fill = red_fill
        row += 1
    
    ws_pivot.cell(row=row, column=7, value="TOTAL").font = Font(bold=True)
    ws_pivot.cell(row=row, column=8, value=sum(group_pnl.values())).number_format = money_format
    ws_pivot.cell(row=row, column=8).font = Font(bold=True)
    
    ws_pivot.column_dimensions['A'].width = 30
    ws_pivot.column_dimensions['B'].width = 20
    ws_pivot.column_dimensions['D'].width = 15
    ws_pivot.column_dimensions['E'].width = 20
    ws_pivot.column_dimensions['G'].width = 15
    ws_pivot.column_dimensions['H'].width = 20
    
    # ==================== SHEET 4: OTC DETAIL ====================
    ws_otc = wb.create_sheet("OTC Detail")
    
    ws_otc['A1'] = "OTC MARKETS 2 XBTOI - ECONOMIC P&L ANALYSIS"
    ws_otc['A1'].font = Font(bold=True, size=14)
    
    ws_otc['A3'] = "COMPARISON"
    ws_otc['A3'].font = header_font
    
    ws_otc['A4'] = "Original (Binance PDF - Cost Basis)"
    ws_otc['B4'] = ORIGINAL_PDF_PNL.get("OTC MARKETS 2 XBTOI", 0)
    ws_otc['B4'].number_format = money_format
    ws_otc['B4'].fill = red_fill
    
    ws_otc['A5'] = "Economic P&L (Transfer-Date Valuation)"
    ws_otc['B5'] = otc_results['total_economic_pnl']
    ws_otc['B5'].number_format = money_format
    ws_otc['B5'].fill = green_fill
    
    ws_otc['A6'] = "ADJUSTMENT"
    ws_otc['A6'].font = Font(bold=True)
    ws_otc['B6'] = f"=B5-B4"
    ws_otc['B6'].number_format = money_format
    ws_otc['B6'].font = Font(bold=True)
    
    # Explanation
    ws_otc['A8'] = "WHY THE DIFFERENCE?"
    ws_otc['A8'].font = header_font
    ws_otc['A9'] = "Binance PDF uses original cost basis (when tokens were first acquired anywhere)."
    ws_otc['A10'] = "Economic P&L uses market price when tokens transferred INTO this account."
    ws_otc['A11'] = "This shows the actual spread/fee earned by OTC desk, not historical cost basis loss."
    
    # Transfers In
    ws_otc['A13'] = "TRANSFERS INTO OTC (June 2025)"
    ws_otc['A13'].font = header_font
    
    transfer_headers = ['Date', 'Coin', 'Amount', 'Market Price (USD)', 'Market Value (USD)']
    for col, header in enumerate(transfer_headers, 1):
        cell = ws_otc.cell(row=14, column=col, value=header)
        cell.font = header_font_white
        cell.fill = header_fill
        cell.border = thin_border
    
    row = 15
    for t in otc_results['transfers_in']:
        ws_otc.cell(row=row, column=1, value=t['date']).border = thin_border
        ws_otc.cell(row=row, column=2, value=t['coin']).border = thin_border
        ws_otc.cell(row=row, column=3, value=t['amount']).number_format = '#,##0.00'
        ws_otc.cell(row=row, column=3).border = thin_border
        ws_otc.cell(row=row, column=4, value=t['market_price']).number_format = price_format
        ws_otc.cell(row=row, column=4).border = thin_border
        ws_otc.cell(row=row, column=5, value=t['market_value']).number_format = money_format
        ws_otc.cell(row=row, column=5).border = thin_border
        row += 1
    
    ws_otc.cell(row=row, column=1, value="TOTAL").font = Font(bold=True)
    ws_otc.cell(row=row, column=5, value=sum([t['market_value'] for t in otc_results['transfers_in']])).number_format = money_format
    ws_otc.cell(row=row, column=5).font = Font(bold=True)
    row += 2
    
    # Sales
    ws_otc.cell(row=row, column=1, value="SALES FROM OTC (June 2025)").font = header_font
    row += 1
    
    sale_headers = ['Symbol', 'Qty Sold', 'Avg Sale Price', 'Sale Proceeds', 'Avg Transfer Price', 'Cost at Transfer', 'Fees', 'Economic P&L']
    for col, header in enumerate(sale_headers, 1):
        cell = ws_otc.cell(row=row, column=col, value=header)
        cell.font = header_font_white
        cell.fill = header_fill
        cell.border = thin_border
    row += 1
    
    for d in otc_results['economic_pnl_details']:
        ws_otc.cell(row=row, column=1, value=d['symbol']).border = thin_border
        ws_otc.cell(row=row, column=2, value=d['qty_sold']).number_format = '#,##0.00'
        ws_otc.cell(row=row, column=2).border = thin_border
        ws_otc.cell(row=row, column=3, value=d['avg_sale_price']).number_format = price_format
        ws_otc.cell(row=row, column=3).border = thin_border
        ws_otc.cell(row=row, column=4, value=d['sale_proceeds']).number_format = money_format
        ws_otc.cell(row=row, column=4).border = thin_border
        ws_otc.cell(row=row, column=5, value=d['avg_transfer_price']).number_format = price_format
        ws_otc.cell(row=row, column=5).border = thin_border
        ws_otc.cell(row=row, column=6, value=d['cost_at_transfer']).number_format = money_format
        ws_otc.cell(row=row, column=6).border = thin_border
        ws_otc.cell(row=row, column=7, value=d['fees']).number_format = money_format
        ws_otc.cell(row=row, column=7).border = thin_border
        ws_otc.cell(row=row, column=8, value=d['economic_pnl']).number_format = money_format
        ws_otc.cell(row=row, column=8).border = thin_border
        row += 1
    
    ws_otc.cell(row=row, column=1, value="TOTAL").font = Font(bold=True)
    ws_otc.cell(row=row, column=8, value=otc_results['total_economic_pnl']).number_format = money_format
    ws_otc.cell(row=row, column=8).font = Font(bold=True)
    ws_otc.cell(row=row, column=8).fill = green_fill
    
    for col in range(1, 9):
        ws_otc.column_dimensions[get_column_letter(col)].width = 18
    
    # ==================== SHEET 5: ORACLES DETAIL ====================
    ws_oracles = wb.create_sheet("Oracles Detail")
    
    ws_oracles['A1'] = "LINK REWARDS (ORACLES) - ECONOMIC P&L ANALYSIS"
    ws_oracles['A1'].font = Font(bold=True, size=14)
    
    ws_oracles['A3'] = "COMPARISON"
    ws_oracles['A3'].font = header_font
    
    ws_oracles['A4'] = "Original (Binance PDF - Cost Basis)"
    ws_oracles['B4'] = ORIGINAL_PDF_PNL.get("Link Rewards", 0)
    ws_oracles['B4'].number_format = money_format
    ws_oracles['B4'].fill = red_fill
    
    ws_oracles['A5'] = "Economic P&L (Transfer-Date Valuation)"
    ws_oracles['B5'] = oracles_results['total_economic_pnl']
    ws_oracles['B5'].number_format = money_format
    
    ws_oracles['A6'] = "ADJUSTMENT"
    ws_oracles['A6'].font = Font(bold=True)
    ws_oracles['B6'] = f"=B5-B4"
    ws_oracles['B6'].number_format = money_format
    ws_oracles['B6'].font = Font(bold=True)
    
    ws_oracles['A8'] = "ACTIVITY"
    ws_oracles['A8'].font = header_font
    ws_oracles['A9'] = f"Transfers In: {len(oracles_results['transfers_in'])}"
    ws_oracles['A10'] = f"Sales: {len(oracles_results['economic_pnl_details'])}"
    
    if not oracles_results['economic_pnl_details']:
        ws_oracles['A12'] = "No sales activity from this account in June 2025."
        ws_oracles['A13'] = "The -$2,261 in the PDF is likely unrealized/mark-to-market accounting."
    
    for col in range(1, 9):
        ws_oracles.column_dimensions[get_column_letter(col)].width = 18
    
    # ==================== SHEET 6: FULL DETAIL ====================
    ws_full = wb.create_sheet("Full Detail")
    
    ws_full['A1'] = "FULL ACCOUNT DETAIL"
    ws_full['A1'].font = Font(bold=True, size=14)
    
    headers = ['Account Name', 'UID', 'Group', 'Product', 'Binance PDF P&L', 'Economic P&L', 'Adjustment', 'Pass-Through?']
    for col, header in enumerate(headers, 1):
        cell = ws_full.cell(row=3, column=col, value=header)
        cell.font = header_font_white
        cell.fill = header_fill
        cell.border = thin_border
    
    row = 4
    for account_name, pdf_pnl in sorted(ORIGINAL_PDF_PNL.items()):
        account_uid = [uid for uid, name in ACCOUNT_MAPPINGS.items() if name == account_name]
        account_uid = account_uid[0] if account_uid else ""
        group = get_account_group(account_name)
        is_pass_through = "Yes" if account_name in PASS_THROUGH_NAMES else "No"
        
        if account_name == "OTC MARKETS 2 XBTOI":
            economic_pnl = otc_results['total_economic_pnl']
        elif account_name == "Link Rewards":
            economic_pnl = oracles_results['total_economic_pnl']
        else:
            economic_pnl = pdf_pnl
        
        ws_full.cell(row=row, column=1, value=account_name).border = thin_border
        ws_full.cell(row=row, column=2, value=account_uid).border = thin_border
        ws_full.cell(row=row, column=3, value=group).border = thin_border
        ws_full.cell(row=row, column=4, value="All").border = thin_border
        ws_full.cell(row=row, column=5, value=pdf_pnl).number_format = money_format
        ws_full.cell(row=row, column=5).border = thin_border
        ws_full.cell(row=row, column=6, value=economic_pnl).number_format = money_format
        ws_full.cell(row=row, column=6).border = thin_border
        ws_full.cell(row=row, column=7, value=economic_pnl - pdf_pnl).number_format = money_format
        ws_full.cell(row=row, column=7).border = thin_border
        ws_full.cell(row=row, column=8, value=is_pass_through).border = thin_border
        
        if is_pass_through == "Yes":
            for col in range(1, 9):
                ws_full.cell(row=row, column=col).fill = yellow_fill
        
        row += 1
    
    # Totals
    row += 1
    ws_full.cell(row=row, column=1, value="TOTAL").font = Font(bold=True)
    ws_full.cell(row=row, column=5, value=sum(ORIGINAL_PDF_PNL.values())).number_format = money_format
    ws_full.cell(row=row, column=5).font = Font(bold=True)
    
    total_economic = sum([
        otc_results['total_economic_pnl'] if name == "OTC MARKETS 2 XBTOI" else
        oracles_results['total_economic_pnl'] if name == "Link Rewards" else
        pnl for name, pnl in ORIGINAL_PDF_PNL.items()
    ])
    ws_full.cell(row=row, column=6, value=total_economic).number_format = money_format
    ws_full.cell(row=row, column=6).font = Font(bold=True)
    ws_full.cell(row=row, column=7, value=total_economic - sum(ORIGINAL_PDF_PNL.values())).number_format = money_format
    ws_full.cell(row=row, column=7).font = Font(bold=True)
    
    # PDF Link
    row += 3
    ws_full.cell(row=row, column=1, value="SOURCE PDF:").font = Font(bold=True)
    ws_full.cell(row=row, column=2, value=GDRIVE_PDF_PATH)
    
    for col in range(1, 9):
        ws_full.column_dimensions[get_column_letter(col)].width = 20
    
    # ==================== SHEET 7: PRICING ====================
    ws_pricing = wb.create_sheet("Pricing")
    
    ws_pricing['A1'] = "HISTORICAL PRICES USED"
    ws_pricing['A1'].font = Font(bold=True, size=14)
    
    ws_pricing['A2'] = "All prices sourced from CoinGecko API (Pro)"
    ws_pricing['A2'].font = Font(italic=True)
    
    headers = ['Token', 'Date', 'Price (USD)', 'Source']
    for col, header in enumerate(headers, 1):
        cell = ws_pricing.cell(row=4, column=col, value=header)
        cell.font = header_font_white
        cell.fill = header_fill
        cell.border = thin_border
    
    # Remove duplicates and sort
    unique_prices = {}
    for p in PRICES_USED:
        key = f"{p['Token']}_{p['Date']}"
        if key not in unique_prices:
            unique_prices[key] = p
    
    row = 5
    for p in sorted(unique_prices.values(), key=lambda x: (x['Token'], x['Date'])):
        ws_pricing.cell(row=row, column=1, value=p['Token']).border = thin_border
        ws_pricing.cell(row=row, column=2, value=p['Date']).border = thin_border
        if p['Price']:
            ws_pricing.cell(row=row, column=3, value=p['Price']).number_format = price_format
        else:
            ws_pricing.cell(row=row, column=3, value="N/A")
        ws_pricing.cell(row=row, column=3).border = thin_border
        ws_pricing.cell(row=row, column=4, value=p['Source']).border = thin_border
        row += 1
    
    # Add pricing logic explanation
    row += 2
    ws_pricing.cell(row=row, column=1, value="PRICING LOGIC").font = Font(bold=True, size=12)
    row += 1
    
    explanations = [
        "Why different dates?",
        "  Prices are pulled for the SPECIFIC DATE of each token transfer.",
        "  Example: If OTC received AXL transfers on June 10, 11, 12, and 16,",
        "  we pull the market price for each of those dates.",
        "",
        "Why this approach?",
        "  Economic P&L = Sale Price - Market Price at Transfer Time",
        "  We need the price when the token arrived, not a single month-end price.",
        "",
        "Data source:",
        "  CoinGecko Pro API with local file caching for performance.",
        "  Stablecoins (USDT, USDC) are pegged at $1.00.",
        "",
        "Missing prices:",
        "  Some minor/delisted tokens may show 'N/A' if CoinGecko has no data.",
        "  These are typically small amounts with negligible P&L impact.",
    ]
    
    for exp in explanations:
        ws_pricing.cell(row=row, column=1, value=exp)
        row += 1
    
    ws_pricing.column_dimensions['A'].width = 80
    ws_pricing.column_dimensions['B'].width = 15
    ws_pricing.column_dimensions['C'].width = 18
    ws_pricing.column_dimensions['D'].width = 25
    
    # ==================== SHEET 8: METHODOLOGY ====================
    ws_method = wb.create_sheet("Methodology")
    
    methodology_text = [
        ("METHODOLOGY: Economic P&L (Transfer-Date Valuation)", True, 14),
        ("", False, 11),
        ("OVERVIEW", True, 12),
        ("Binance P&L reports use cost-basis accounting. When tokens are transferred between accounts,", False, 11),
        ("they carry their original acquisition cost. This creates misleading P&L for pass-through accounts", False, 11),
        ("like OTC and Oracles, which show large 'losses' even when actual cash flow is positive.", False, 11),
        ("", False, 11),
        ("Economic P&L calculates performance using market price at the time tokens are transferred IN,", False, 11),
        ("providing a true measure of economic performance (spread/fee income).", False, 11),
        ("", False, 11),
        ("CALCULATION", True, 12),
        ("Economic P&L = Sale Proceeds - (Quantity Sold x Market Price at Transfer) - Fees", False, 11),
        ("", False, 11),
        ("Where:", False, 11),
        ("  - Sale Proceeds = Quantity Sold x Average Sale Price", False, 11),
        ("  - Market Price at Transfer = CoinGecko historical price on transfer date", False, 11),
        ("  - Fees = Trading fees from exchange", False, 11),
        ("", False, 11),
        ("DATA SOURCES", True, 12),
        ("  - Binance P&L PDF: Original cost-basis P&L (source of truth for trading accounts)", False, 11),
        ("  - Transfer Report: Token movements between accounts with timestamps", False, 11),
        ("  - Trading Report: All buy/sell trades with prices and quantities", False, 11),
        ("  - CoinGecko API: Historical market prices (Pro API with caching)", False, 11),
        ("", False, 11),
        ("PASS-THROUGH ACCOUNTS", True, 12),
        ("  - OTC MARKETS 2 XBTOI: Client assets traded; actual income = spread/fees", False, 11),
        ("  - Link Rewards (Oracles): Validator rewards converted; actual income = conversion margin", False, 11),
        ("", False, 11),
        ("These accounts marked with * and highlighted in yellow throughout report.", False, 11),
        ("Trading accounts use PDF P&L unchanged (no adjustment needed).", False, 11),
        ("", False, 11),
        ("AUDIT TRAIL", True, 12),
        ("  - All transfer dates and amounts documented in Detail sheets", False, 11),
        ("  - Market prices sourced from CoinGecko with date stamps (see Pricing tab)", False, 11),
        ("  - Original Binance PDF values preserved for reconciliation", False, 11),
        ("  - Formulas show calculation methodology", False, 11),
    ]
    
    for row_idx, (text, is_bold, font_size) in enumerate(methodology_text, 1):
        cell = ws_method.cell(row=row_idx, column=1, value=text)
        cell.font = Font(bold=is_bold, size=font_size)
    
    ws_method.column_dimensions['A'].width = 100
    
    return wb

def main():
    global PRICES_USED
    PRICES_USED = []  # Reset prices
    
    print("=" * 60)
    print("BINANCE P&L ANALYSIS - JUNE 2025")
    print("Economic P&L (Transfer-Date Valuation)")
    print("=" * 60)
    
    # Load data
    print("\n1. Loading data...")
    transfers = load_transfers()
    trades = load_trades()
    
    june_start = datetime(2025, 6, 1)
    june_end = datetime(2025, 6, 30, 23, 59, 59)
    
    price_cache = {}
    
    # Analyze OTC
    print("\n2. Analyzing OTC...")
    otc_results = analyze_account_economic_pnl(
        OTC_UID, "OTC MARKETS 2 XBTOI", 
        transfers, trades, june_start, june_end, price_cache
    )
    print(f"   OTC Economic P&L: ${otc_results['total_economic_pnl']:,.2f}")
    
    # Analyze Oracles
    print("\n3. Analyzing Oracles...")
    oracles_results = analyze_account_economic_pnl(
        ORACLES_UID, "Link Rewards",
        transfers, trades, june_start, june_end, price_cache
    )
    print(f"   Oracles Economic P&L: ${oracles_results['total_economic_pnl']:,.2f}")
    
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
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    
    otc_original = ORIGINAL_PDF_PNL.get("OTC MARKETS 2 XBTOI", 0)
    oracles_original = ORIGINAL_PDF_PNL.get("Link Rewards", 0)
    
    print(f"\nOTC:")
    print(f"  Original (PDF): ${otc_original:,.2f}")
    print(f"  Economic P&L:   ${otc_results['total_economic_pnl']:,.2f}")
    print(f"  Adjustment:     ${otc_results['total_economic_pnl'] - otc_original:,.2f}")
    
    print(f"\nOracles:")
    print(f"  Original (PDF): ${oracles_original:,.2f}")
    print(f"  Economic P&L:   ${oracles_results['total_economic_pnl']:,.2f}")
    print(f"  Adjustment:     ${oracles_results['total_economic_pnl'] - oracles_original:,.2f}")
    
    total_adjustment = (otc_results['total_economic_pnl'] - otc_original) + (oracles_results['total_economic_pnl'] - oracles_original)
    print(f"\nTOTAL ADJUSTMENT: ${total_adjustment:,.2f}")
    
    print("\nComplete!")

if __name__ == "__main__":
    main()
