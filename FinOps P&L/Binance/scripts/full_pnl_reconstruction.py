"""
Full P&L Reconstruction from Raw Data
Compares reconstructed P&L against Binance PDF values
"""

import pandas as pd
import numpy as np
from datetime import datetime
import os
import time
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import warnings
warnings.filterwarnings('ignore')

print("=" * 80)
print("FULL P&L RECONSTRUCTION - JUNE 2025")
print("=" * 80)

start_time = time.time()

# Paths
BASE_DIR = r"C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Binance\data\raw"
GDRIVE_BASE = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\Raw Files"

# Account mappings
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

# Original Binance PDF P&L values for June 2025
PDF_PNL_BY_ACCOUNT = {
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

PDF_PNL_BY_PRODUCT = {
    "Spot": -55524.27,
    "Margin": 14.60,
    "UM Futures": 39376.80
}

# June 2025 date range
JUNE_START = datetime(2025, 6, 1)
JUNE_END = datetime(2025, 6, 30, 23, 59, 59)

# Results storage
results = {
    'by_account': {},
    'by_product': {'Spot': 0, 'Margin': 0, 'UM Futures': 0}
}

def get_account_name(uid):
    return ACCOUNT_MAPPINGS.get(str(uid), f"Unknown ({uid})")

# =============================================================================
# PHASE 1: SPOT TRADING
# =============================================================================
print("\n[1/4] Loading Spot Trading data...")
phase1_start = time.time()

spot_file = f"{BASE_DIR}/trading_reports/Trading_Report_Spot_20200101-20260120.csv"
spot_df = pd.read_csv(spot_file)
spot_df['Insert Time'] = pd.to_datetime(spot_df['Insert Time'])
spot_df['User ID'] = spot_df['User ID'].astype(str)

# Filter to June 2025
spot_june = spot_df[(spot_df['Insert Time'] >= JUNE_START) & (spot_df['Insert Time'] <= JUNE_END)]
print(f"   Spot trades in June: {len(spot_june):,} rows")

# Calculate Spot P&L by account
# P&L = (Sell Value - Buy Value) - Fees
spot_pnl = {}
for uid in spot_june['User ID'].unique():
    acct_trades = spot_june[spot_june['User ID'] == uid]
    
    # Calculate buy/sell values
    buys = acct_trades[acct_trades['Side'] == 'BUY']
    sells = acct_trades[acct_trades['Side'] == 'SELL']
    
    buy_value = (buys['Price'] * buys['Quantity']).sum()
    sell_value = (sells['Price'] * sells['Quantity']).sum()
    fees = acct_trades['Fee'].sum()
    
    # For spot, P&L is tricky - depends on cost basis
    # Realized P&L = Sell proceeds - Cost of goods sold
    # This is where Binance's cost basis accounting comes in
    # For now, we'll track gross activity
    
    acct_name = get_account_name(uid)
    spot_pnl[acct_name] = {
        'buy_value': buy_value,
        'sell_value': sell_value,
        'fees': fees,
        'buy_count': len(buys),
        'sell_count': len(sells),
        'net_cash_flow': sell_value - buy_value - fees  # Not true P&L, but cash flow
    }

print(f"   Spot phase complete: {time.time() - phase1_start:.1f}s")

# =============================================================================
# PHASE 2: UM FUTURES TRADING
# =============================================================================
print("\n[2/4] Loading UM Futures Trading data...")
phase2_start = time.time()

futures_file = f"{BASE_DIR}/trading_reports/Trading_Report_UM_Futures_20200101-20260120.csv"
futures_df = pd.read_csv(futures_file)
futures_df['Time'] = pd.to_datetime(futures_df['Time'])
futures_df['User ID'] = futures_df['User ID'].astype(str)

# Filter to June 2025
futures_june = futures_df[(futures_df['Time'] >= JUNE_START) & (futures_df['Time'] <= JUNE_END)]
print(f"   Futures trades in June: {len(futures_june):,} rows")

# Check columns
print(f"   Futures columns: {list(futures_june.columns)}")

# Calculate Futures P&L by account
# Futures has Realized Profit column directly
futures_pnl = {}
if 'Realized Profit' in futures_june.columns:
    for uid in futures_june['User ID'].unique():
        acct_trades = futures_june[futures_june['User ID'] == uid]
        
        realized_pnl = pd.to_numeric(acct_trades['Realized Profit'], errors='coerce').sum()
        commission = pd.to_numeric(acct_trades['Commission'], errors='coerce').sum() if 'Commission' in acct_trades.columns else 0
        
        acct_name = get_account_name(uid)
        futures_pnl[acct_name] = {
            'realized_pnl': realized_pnl,
            'commission': commission,
            'net_pnl': realized_pnl - abs(commission),
            'trade_count': len(acct_trades)
        }
else:
    print("   WARNING: No 'Realized Profit' column found in Futures data")
    # Check what columns exist
    print(f"   Available columns: {list(futures_june.columns)}")

print(f"   Futures phase complete: {time.time() - phase2_start:.1f}s")

# =============================================================================
# PHASE 3: MARGIN TRADING
# =============================================================================
print("\n[3/4] Loading Cross Margin Trading data...")
phase3_start = time.time()

margin_file = f"{BASE_DIR}/trading_reports/Trading_Report_Cross_Margin_20200101-20260120.csv"
margin_df = pd.read_csv(margin_file)

# Check what date column exists
date_cols = [c for c in margin_df.columns if 'time' in c.lower() or 'date' in c.lower()]
print(f"   Date columns found: {date_cols}")

if date_cols:
    date_col = date_cols[0]
    margin_df[date_col] = pd.to_datetime(margin_df[date_col])
    margin_june = margin_df[(margin_df[date_col] >= JUNE_START) & (margin_df[date_col] <= JUNE_END)]
    print(f"   Margin trades in June: {len(margin_june):,} rows")
    print(f"   Margin columns: {list(margin_june.columns)}")
else:
    margin_june = pd.DataFrame()
    print("   WARNING: No date column found in Margin data")

# Calculate Margin P&L
margin_pnl = {}
if len(margin_june) > 0 and 'User ID' in margin_june.columns:
    margin_june['User ID'] = margin_june['User ID'].astype(str)
    for uid in margin_june['User ID'].unique():
        acct_trades = margin_june[margin_june['User ID'] == uid]
        
        # Check for P&L columns
        pnl_cols = [c for c in acct_trades.columns if 'pnl' in c.lower() or 'profit' in c.lower()]
        
        acct_name = get_account_name(uid)
        if pnl_cols:
            realized_pnl = pd.to_numeric(acct_trades[pnl_cols[0]], errors='coerce').sum()
            margin_pnl[acct_name] = {'realized_pnl': realized_pnl, 'trade_count': len(acct_trades)}
        else:
            # Calculate from trades
            if 'Side' in acct_trades.columns:
                buys = acct_trades[acct_trades['Side'] == 'BUY']
                sells = acct_trades[acct_trades['Side'] == 'SELL']
                buy_value = (buys['Price'] * buys['Quantity']).sum() if 'Price' in buys.columns else 0
                sell_value = (sells['Price'] * sells['Quantity']).sum() if 'Price' in sells.columns else 0
                margin_pnl[acct_name] = {'buy_value': buy_value, 'sell_value': sell_value, 'trade_count': len(acct_trades)}

print(f"   Margin phase complete: {time.time() - phase3_start:.1f}s")

# =============================================================================
# PHASE 4: ACCOUNT STATEMENTS (for Funding Fees, Interest, etc.)
# =============================================================================
print("\n[4/4] Loading Account Statements for additional P&L components...")
phase4_start = time.time()

# UM Futures Asset Statement (contains funding fees, realized P&L)
um_asset_file = f"{GDRIVE_BASE}/Account Statements/Account_Statement_USDMFutures_Asset_20200101-20260120/statement_umasset_20200101_20260120_1.csv"
if os.path.exists(um_asset_file):
    um_asset_df = pd.read_csv(um_asset_file)
    print(f"   UM Futures Asset columns: {list(um_asset_df.columns)}")
    
    # Check for date column
    date_cols = [c for c in um_asset_df.columns if 'time' in c.lower() or 'date' in c.lower()]
    if date_cols:
        um_asset_df[date_cols[0]] = pd.to_datetime(um_asset_df[date_cols[0]])
        um_asset_june = um_asset_df[(um_asset_df[date_cols[0]] >= JUNE_START) & (um_asset_df[date_cols[0]] <= JUNE_END)]
        print(f"   UM Asset entries in June: {len(um_asset_june):,}")
        
        # Look for funding fee entries
        if 'Type' in um_asset_june.columns:
            types = um_asset_june['Type'].value_counts()
            print(f"   Transaction types: {dict(types)}")

print(f"   Account statements phase complete: {time.time() - phase4_start:.1f}s")

# =============================================================================
# COMPILE RESULTS
# =============================================================================
print("\n" + "=" * 80)
print("RECONSTRUCTION RESULTS")
print("=" * 80)

# Aggregate by account
all_accounts = set(list(spot_pnl.keys()) + list(futures_pnl.keys()) + list(margin_pnl.keys()) + list(PDF_PNL_BY_ACCOUNT.keys()))

print("\n{:<30} {:>15} {:>15} {:>15} {:>12}".format(
    "Account", "PDF P&L", "Reconstructed", "Variance", "Notes"))
print("-" * 90)

reconstruction_results = []
total_pdf = 0
total_reconstructed = 0

for acct_name in sorted(all_accounts):
    pdf_pnl = PDF_PNL_BY_ACCOUNT.get(acct_name, 0)
    
    # Sum reconstructed P&L from all products
    reconstructed = 0
    notes = []
    
    # Spot
    if acct_name in spot_pnl:
        spot_data = spot_pnl[acct_name]
        # For spot, net cash flow is an approximation
        notes.append(f"Spot:{spot_data['sell_count']}S/{spot_data['buy_count']}B")
    
    # Futures
    if acct_name in futures_pnl:
        fut_data = futures_pnl[acct_name]
        reconstructed += fut_data.get('net_pnl', 0)
        notes.append(f"Fut:{fut_data.get('net_pnl', 0):,.0f}")
    
    # Margin
    if acct_name in margin_pnl:
        mgn_data = margin_pnl[acct_name]
        notes.append(f"Mgn:{mgn_data.get('trade_count', 0)} trades")
    
    variance = reconstructed - pdf_pnl if reconstructed != 0 else "N/A"
    
    reconstruction_results.append({
        'account': acct_name,
        'pdf_pnl': pdf_pnl,
        'reconstructed': reconstructed,
        'variance': variance if isinstance(variance, str) else variance,
        'notes': ', '.join(notes) if notes else 'No trading activity'
    })
    
    total_pdf += pdf_pnl
    total_reconstructed += reconstructed
    
    var_str = f"{variance:>15,.2f}" if isinstance(variance, (int, float)) else f"{variance:>15}"
    notes_str = ', '.join(notes) if notes else 'No trading data'
    
    print(f"{acct_name:<30} {pdf_pnl:>15,.2f} {reconstructed:>15,.2f} {var_str} {notes_str[:30]}")

print("-" * 90)
print(f"{'TOTAL':<30} {total_pdf:>15,.2f} {total_reconstructed:>15,.2f}")

# =============================================================================
# BY PRODUCT COMPARISON
# =============================================================================
print("\n" + "=" * 80)
print("P&L BY PRODUCT")
print("=" * 80)

# Spot total
spot_total = sum([d.get('net_cash_flow', 0) for d in spot_pnl.values()])
# Futures total
futures_total = sum([d.get('net_pnl', 0) for d in futures_pnl.values()])
# Margin total
margin_total = sum([d.get('realized_pnl', 0) for d in margin_pnl.values() if 'realized_pnl' in d])

print("\n{:<20} {:>15} {:>15} {:>15}".format("Product", "PDF P&L", "Reconstructed", "Notes"))
print("-" * 70)
print(f"{'Spot':<20} {PDF_PNL_BY_PRODUCT['Spot']:>15,.2f} {spot_total:>15,.2f} {'Cash flow only'}")
print(f"{'UM Futures':<20} {PDF_PNL_BY_PRODUCT['UM Futures']:>15,.2f} {futures_total:>15,.2f} {'Realized P&L'}")
print(f"{'Margin':<20} {PDF_PNL_BY_PRODUCT['Margin']:>15,.2f} {margin_total:>15,.2f} {'Trade data'}")

# =============================================================================
# KEY FINDINGS
# =============================================================================
print("\n" + "=" * 80)
print("KEY FINDINGS")
print("=" * 80)

# Check HFT hedge specifically
if "HFT hedge Account" in futures_pnl:
    hft_pdf = PDF_PNL_BY_ACCOUNT["HFT hedge Account"]
    hft_reconstructed = futures_pnl["HFT hedge Account"].get('net_pnl', 0)
    hft_variance = hft_reconstructed - hft_pdf
    hft_pct = (hft_variance / abs(hft_pdf) * 100) if hft_pdf != 0 else 0
    
    print(f"\nHFT hedge Account (key Futures account):")
    print(f"  PDF P&L:          ${hft_pdf:>15,.2f}")
    print(f"  Reconstructed:    ${hft_reconstructed:>15,.2f}")
    print(f"  Variance:         ${hft_variance:>15,.2f} ({hft_pct:.1f}%)")
    
    if abs(hft_pct) < 5:
        print("  STATUS: MATCH (within 5%)")
    else:
        print("  STATUS: VARIANCE - needs investigation")

print(f"\nTotal execution time: {time.time() - start_time:.1f} seconds")

# =============================================================================
# SAVE DETAILED RESULTS
# =============================================================================
output_file = r"C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Binance\outputs\June2025_PNL_Reconstruction.xlsx"

from openpyxl import Workbook
wb = Workbook()

# Summary sheet
ws = wb.active
ws.title = "Reconstruction Summary"

ws['A1'] = "P&L RECONSTRUCTION ANALYSIS - JUNE 2025"
ws['A1'].font = Font(bold=True, size=14)

ws['A3'] = "Account"
ws['B3'] = "PDF P&L"
ws['C3'] = "Reconstructed"
ws['D3'] = "Variance"
ws['E3'] = "Notes"

for col in range(1, 6):
    ws.cell(row=3, column=col).font = Font(bold=True)

row = 4
for r in reconstruction_results:
    ws.cell(row=row, column=1, value=r['account'])
    ws.cell(row=row, column=2, value=r['pdf_pnl'])
    ws.cell(row=row, column=3, value=r['reconstructed'])
    ws.cell(row=row, column=4, value=r['variance'] if isinstance(r['variance'], (int, float)) else 0)
    ws.cell(row=row, column=5, value=r['notes'])
    row += 1

wb.save(output_file)
print(f"\nResults saved to: {output_file}")
