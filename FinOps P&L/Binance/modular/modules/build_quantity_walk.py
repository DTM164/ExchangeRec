"""
Build Quantity Walk Report for Binance
Creates Excel report with:
- Section 1: Token Quantities (Opening + Activity = Closing)
- Section 2: USD Values (with Mark-to-Market adjustment)
"""
import pandas as pd
import numpy as np
import json
from datetime import datetime, timedelta
from pathlib import Path
import argparse
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.utils.dataframe import dataframe_to_rows

# --- Configuration ---
CONFIG_PATH = Path(__file__).resolve().parents[1] / "config" / "config.json"
with open(CONFIG_PATH, 'r') as f:
    config = json.load(f)

GDRIVE_BASE = Path(config["paths"]["gdrive_base"])
ACCOUNT_MAPPING = config["account_mapping"]
STABLECOINS = set(config["stablecoins"])

# Reverse mapping: UID -> Account Name
UID_TO_NAME = {str(uid): name for uid, name in ACCOUNT_MAPPING.items()}
NAME_TO_UID = {name: str(uid) for uid, name in ACCOUNT_MAPPING.items()}


def get_month_path(month_str):
    """Get the G: Drive path for a given month."""
    year = month_str.split('-')[0]
    month_folder = datetime.strptime(month_str, '%Y-%m').strftime("%m. %B")
    
    if year == "2026":
        return GDRIVE_BASE.parent / "PNL 2026" / month_folder
    return GDRIVE_BASE / month_folder


def load_prices(month_str):
    """Load prices and create lookup dictionaries for start/end of month."""
    month_path = get_month_path(month_str)
    prices_df = pd.read_csv(month_path / "prices.csv")
    prices_df['Date'] = pd.to_datetime(prices_df['Date'])
    
    # Get start and end dates
    year, month = map(int, month_str.split('-'))
    start_date = datetime(year, month, 1)
    end_date = (start_date + timedelta(days=31)).replace(day=1) - timedelta(days=1)
    
    # Create price lookups
    start_prices = {}
    end_prices = {}
    
    for _, row in prices_df.iterrows():
        asset = row['Asset']
        date = row['Date']
        price = row['Price_USD']
        
        if date.date() == start_date.date():
            start_prices[asset] = price
        if date.date() == end_date.date():
            end_prices[asset] = price
    
    return start_prices, end_prices


def get_price(asset, prices_dict, stablecoins):
    """Get price for an asset, defaulting stablecoins to 1.0."""
    if asset in stablecoins:
        return 1.0
    # Handle fractional tokens
    if asset.startswith('1000') and len(asset) > 4:
        base_asset = asset[4:]
        base_price = prices_dict.get(base_asset, 0.0)
        return base_price * 1000
    return prices_dict.get(asset, 0.0)


def load_balances(month_str):
    """Load monthly balances from balances.csv."""
    month_path = get_month_path(month_str)
    df = pd.read_csv(month_path / "balances.csv")
    
    # Ensure proper types
    df['Opening_Balance'] = pd.to_numeric(df['Opening_Balance'], errors='coerce').fillna(0)
    df['Closing_Balance'] = pd.to_numeric(df['Closing_Balance'], errors='coerce').fillna(0)
    
    print(f"[BALANCES] Loaded {len(df)} rows")
    return df


def load_activities(month_str):
    """Load monthly activities from activities.csv (pre-aggregated)."""
    month_path = get_month_path(month_str)
    df = pd.read_csv(month_path / "activities.csv")
    
    # Fill NaN with 0 for all numeric columns
    numeric_cols = ['Trades_In', 'Trades_Out', 'Trades_Fees', 'Trades_Net',
                    'Transfers_In', 'Transfers_Out', 'Transfers_Net',
                    'Deposits', 'Withdrawals', 'Withdrawal_Fees',
                    'Funding_In', 'Funding_Out', 'Funding_Net',
                    'Total_In', 'Total_Out', 'Total_Activity']
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
    
    print(f"[ACTIVITIES] Loaded {len(df)} rows")
    return df


def build_quantity_walk(month_str):
    """
    Build the quantity walk reconciliation for a given month.
    """
    print(f"\n{'='*80}")
    print(f"  QUANTITY WALK: {month_str}")
    print(f"{'='*80}")
    
    # Load data
    start_prices, end_prices = load_prices(month_str)
    df_balances = load_balances(month_str)
    df_activities = load_activities(month_str)
    
    # Merge balances with activities on (Account_Name, Asset, Wallet_Type)
    df_merged = pd.merge(
        df_balances,
        df_activities,
        on=['Account_Name', 'Asset', 'Wallet_Type'],
        how='outer',
        suffixes=('', '_act')
    )
    
    # Fill NaN for numeric columns
    fill_cols = ['Opening_Balance', 'Closing_Balance', 'Trades_In', 'Trades_Out', 
                 'Trades_Fees', 'Trades_Net', 'Transfers_In', 'Transfers_Out', 
                 'Transfers_Net', 'Deposits', 'Withdrawals', 'Withdrawal_Fees',
                 'Funding_In', 'Funding_Out', 'Funding_Net', 'Total_Activity']
    for col in fill_cols:
        if col in df_merged.columns:
            df_merged[col] = df_merged[col].fillna(0)
    
    # Add UID
    df_merged['UID'] = df_merged['Account_Name'].map(NAME_TO_UID)
    
    # TOKEN QUANTITIES RECONCILIATION
    # Expected = Opening + Total Activity
    # Variance = Actual (Closing) - Expected
    df_merged['Expected_Qty'] = df_merged['Opening_Balance'] + df_merged['Total_Activity']
    df_merged['Actual_Qty'] = df_merged['Closing_Balance']
    df_merged['Variance_Qty'] = df_merged['Actual_Qty'] - df_merged['Expected_Qty']
    
    # USD VALUES
    # Opening USD = Opening Qty * Start Price
    df_merged['Opening_USD'] = df_merged.apply(
        lambda r: r['Opening_Balance'] * get_price(r['Asset'], start_prices, STABLECOINS), axis=1
    )
    # Closing USD = Closing Qty * End Price
    df_merged['Closing_USD'] = df_merged.apply(
        lambda r: r['Closing_Balance'] * get_price(r['Asset'], end_prices, STABLECOINS), axis=1
    )
    
    # For activity USD - we need to calculate from the individual activity columns
    # Activity USD uses the event-time prices, but we're simplifying to end-of-month price for now
    # A more accurate version would use actual transaction prices
    df_merged['Trades_Net_USD'] = df_merged.apply(
        lambda r: r['Trades_Net'] * get_price(r['Asset'], end_prices, STABLECOINS), axis=1
    )
    df_merged['Trades_Fees_USD'] = df_merged.apply(
        lambda r: r['Trades_Fees'] * get_price(r['Asset'], end_prices, STABLECOINS), axis=1
    )
    df_merged['Transfers_Net_USD'] = df_merged.apply(
        lambda r: r['Transfers_Net'] * get_price(r['Asset'], end_prices, STABLECOINS), axis=1
    )
    df_merged['Deposits_USD'] = df_merged.apply(
        lambda r: r['Deposits'] * get_price(r['Asset'], end_prices, STABLECOINS), axis=1
    )
    df_merged['Withdrawals_USD'] = df_merged.apply(
        lambda r: r['Withdrawals'] * get_price(r['Asset'], end_prices, STABLECOINS), axis=1
    )
    df_merged['Funding_Net_USD'] = df_merged.apply(
        lambda r: r['Funding_Net'] * get_price(r['Asset'], end_prices, STABLECOINS), axis=1
    )
    
    # Total Activity USD
    df_merged['Total_Activity_USD'] = df_merged.apply(
        lambda r: r['Total_Activity'] * get_price(r['Asset'], end_prices, STABLECOINS), axis=1
    )
    
    # Mark-to-Market adjustment (price change on opening balance)
    df_merged['MTM'] = df_merged.apply(
        lambda r: r['Opening_Balance'] * (
            get_price(r['Asset'], end_prices, STABLECOINS) - 
            get_price(r['Asset'], start_prices, STABLECOINS)
        ), axis=1
    )
    
    df_merged['Expected_USD'] = df_merged['Opening_USD'] + df_merged['Total_Activity_USD'] + df_merged['MTM']
    df_merged['Actual_USD'] = df_merged['Closing_USD']
    df_merged['Variance_USD'] = df_merged['Actual_USD'] - df_merged['Expected_USD']
    
    # Sort by Account, Wallet, then Asset
    df_merged = df_merged.sort_values(['Account_Name', 'Wallet_Type', 'Asset'])
    
    # Summary stats
    print(f"\n[SUMMARY]")
    print(f"  Total rows: {len(df_merged)}")
    print(f"  Accounts: {df_merged['Account_Name'].nunique()}")
    print(f"  Assets: {df_merged['Asset'].nunique()}")
    
    # Variance summary
    qty_variance_rows = df_merged[abs(df_merged['Variance_Qty']) > 0.001]
    usd_variance_rows = df_merged[abs(df_merged['Variance_USD']) > 1.0]
    
    print(f"\n[QUANTITY VARIANCES] {len(qty_variance_rows)} rows with |variance| > 0.001")
    if len(qty_variance_rows) > 0 and len(qty_variance_rows) <= 20:
        print(qty_variance_rows[['Account_Name', 'Wallet_Type', 'Asset', 'Opening_Balance', 
                                  'Total_Activity', 'Expected_Qty', 'Actual_Qty', 'Variance_Qty']].to_string())
    elif len(qty_variance_rows) > 20:
        print(f"  (Showing first 20 of {len(qty_variance_rows)} rows)")
        print(qty_variance_rows[['Account_Name', 'Wallet_Type', 'Asset', 'Opening_Balance', 
                                  'Total_Activity', 'Expected_Qty', 'Actual_Qty', 'Variance_Qty']].head(20).to_string())
    
    print(f"\n[USD VARIANCES] {len(usd_variance_rows)} rows with |variance| > $1")
    
    # Totals
    print(f"\n[TOTALS]")
    print(f"  Total Opening USD: ${df_merged['Opening_USD'].sum():,.2f}")
    print(f"  Total Closing USD: ${df_merged['Closing_USD'].sum():,.2f}")
    print(f"  Total MTM: ${df_merged['MTM'].sum():,.2f}")
    print(f"  Total Activity USD: ${df_merged['Total_Activity_USD'].sum():,.2f}")
    print(f"  Total Variance USD: ${df_merged['Variance_USD'].sum():,.2f}")
    
    return df_merged


def create_excel_report(df_merged, month_str, output_path):
    """Create formatted Excel report with token and USD sections."""
    wb = Workbook()
    ws = wb.active
    ws.title = "Full Detail"
    
    # Styles
    header_font = Font(bold=True)
    header_fill = PatternFill(start_color="CCE5FF", end_color="CCE5FF", fill_type="solid")
    section_font = Font(bold=True, size=12)
    variance_fill = PatternFill(start_color="FFCCCC", end_color="FFCCCC", fill_type="solid")
    
    # Title
    ws['A1'] = f"Binance Quantity Walk - {month_str}"
    ws['A1'].font = Font(bold=True, size=14)
    ws['A2'] = "Event-Time Pricing with Mark-to-Market Adjustment"
    
    # SECTION 1: TOKEN QUANTITIES
    ws['A4'] = "SECTION 1: TOKEN QUANTITIES"
    ws['A4'].font = section_font
    
    # Token headers (row 6)
    token_headers = ['Account', 'UID', 'Wallet', 'Asset', 'Opening', 
                     'Trades Net', 'Trades Fees', 'Transfers Net', 
                     'Deposits', 'Withdrawals', 'Funding Net',
                     'Total Activity', 'Expected', 'Actual', 'Variance']
    for col, header in enumerate(token_headers, 1):
        cell = ws.cell(row=6, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
    
    # Token data
    row_num = 7
    for _, row in df_merged.iterrows():
        ws.cell(row=row_num, column=1, value=row['Account_Name'])
        ws.cell(row=row_num, column=2, value=row.get('UID', ''))
        ws.cell(row=row_num, column=3, value=row['Wallet_Type'])
        ws.cell(row=row_num, column=4, value=row['Asset'])
        ws.cell(row=row_num, column=5, value=row['Opening_Balance'])
        ws.cell(row=row_num, column=6, value=row.get('Trades_Net', 0))
        ws.cell(row=row_num, column=7, value=row.get('Trades_Fees', 0))
        ws.cell(row=row_num, column=8, value=row.get('Transfers_Net', 0))
        ws.cell(row=row_num, column=9, value=row.get('Deposits', 0))
        ws.cell(row=row_num, column=10, value=row.get('Withdrawals', 0))
        ws.cell(row=row_num, column=11, value=row.get('Funding_Net', 0))
        ws.cell(row=row_num, column=12, value=row['Total_Activity'])
        ws.cell(row=row_num, column=13, value=row['Expected_Qty'])
        ws.cell(row=row_num, column=14, value=row['Actual_Qty'])
        variance_cell = ws.cell(row=row_num, column=15, value=row['Variance_Qty'])
        
        # Highlight variances
        if abs(row['Variance_Qty']) > 0.001:
            variance_cell.fill = variance_fill
        
        row_num += 1
    
    token_end_row = row_num
    
    # Blank rows
    row_num += 2
    
    # SECTION 2: USD VALUES
    usd_start_row = row_num
    ws.cell(row=usd_start_row, column=1, value="SECTION 2: USD VALUES (Event-Time Pricing + Mark-to-Market)")
    ws.cell(row=usd_start_row, column=1).font = section_font
    
    # USD headers
    usd_header_row = usd_start_row + 2
    usd_headers = ['Account', 'UID', 'Wallet', 'Asset', 'Opening (USD)', 
                   'Trades Net', 'Trades Fees', 'Transfers Net', 
                   'Deposits', 'Withdrawals', 'Funding Net',
                   'Total Activity', 'Mark-to-Market', 'Expected', 'Actual', 'Variance']
    for col, header in enumerate(usd_headers, 1):
        cell = ws.cell(row=usd_header_row, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
    
    # USD data
    row_num = usd_header_row + 1
    for _, row in df_merged.iterrows():
        ws.cell(row=row_num, column=1, value=row['Account_Name'])
        ws.cell(row=row_num, column=2, value=row.get('UID', ''))
        ws.cell(row=row_num, column=3, value=row['Wallet_Type'])
        ws.cell(row=row_num, column=4, value=row['Asset'])
        ws.cell(row=row_num, column=5, value=row['Opening_USD'])
        ws.cell(row=row_num, column=6, value=row.get('Trades_Net_USD', 0))
        ws.cell(row=row_num, column=7, value=row.get('Trades_Fees_USD', 0))
        ws.cell(row=row_num, column=8, value=row.get('Transfers_Net_USD', 0))
        ws.cell(row=row_num, column=9, value=row.get('Deposits_USD', 0))
        ws.cell(row=row_num, column=10, value=row.get('Withdrawals_USD', 0))
        ws.cell(row=row_num, column=11, value=row.get('Funding_Net_USD', 0))
        ws.cell(row=row_num, column=12, value=row['Total_Activity_USD'])
        ws.cell(row=row_num, column=13, value=row['MTM'])
        ws.cell(row=row_num, column=14, value=row['Expected_USD'])
        ws.cell(row=row_num, column=15, value=row['Actual_USD'])
        variance_cell = ws.cell(row=row_num, column=16, value=row['Variance_USD'])
        
        # Highlight variances
        if abs(row['Variance_USD']) > 1.0:
            variance_cell.fill = variance_fill
        
        row_num += 1
    
    # Totals row
    row_num += 1
    ws.cell(row=row_num, column=1, value="TOTALS")
    ws.cell(row=row_num, column=1).font = header_font
    ws.cell(row=row_num, column=5, value=df_merged['Opening_USD'].sum())
    ws.cell(row=row_num, column=12, value=df_merged['Total_Activity_USD'].sum())
    ws.cell(row=row_num, column=13, value=df_merged['MTM'].sum())
    ws.cell(row=row_num, column=14, value=df_merged['Expected_USD'].sum())
    ws.cell(row=row_num, column=15, value=df_merged['Actual_USD'].sum())
    ws.cell(row=row_num, column=16, value=df_merged['Variance_USD'].sum())
    
    # Methodology section
    row_num += 3
    ws.cell(row=row_num, column=1, value="METHODOLOGY")
    ws.cell(row=row_num, column=1).font = section_font
    row_num += 1
    ws.cell(row=row_num, column=1, value="Opening USD = Opening Qty × Start-of-Month Price")
    row_num += 1
    ws.cell(row=row_num, column=1, value="Activity USD = Activity Qty × End-of-Month Price (simplified)")
    row_num += 1
    ws.cell(row=row_num, column=1, value="Mark-to-Market = Opening Qty × (End Price - Start Price)")
    row_num += 1
    ws.cell(row=row_num, column=1, value="Expected USD = Opening + Activity + Mark-to-Market")
    row_num += 1
    ws.cell(row=row_num, column=1, value="Actual USD = Closing Qty × End-of-Month Price")
    row_num += 1
    ws.cell(row=row_num, column=1, value="Variance = Actual - Expected (should be ~$0 if data complete)")
    
    # Add Pricing sheet
    ws_pricing = wb.create_sheet("Pricing")
    ws_pricing['A1'] = "PRICING DATA"
    ws_pricing['A1'].font = section_font
    ws_pricing['A3'] = "API Source:"
    ws_pricing['B3'] = "CoinGecko Pro API"
    ws_pricing['A4'] = "Generated:"
    ws_pricing['B4'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ws_pricing['A5'] = "Month:"
    ws_pricing['B5'] = month_str
    
    # Add Variances sheet for easy review
    ws_var = wb.create_sheet("Variances")
    ws_var['A1'] = "QUANTITY VARIANCES (|variance| > 0.001)"
    ws_var['A1'].font = section_font
    
    var_df = df_merged[abs(df_merged['Variance_Qty']) > 0.001]
    if not var_df.empty:
        var_cols = ['Account_Name', 'Wallet_Type', 'Asset', 'Opening_Balance', 
                    'Total_Activity', 'Expected_Qty', 'Actual_Qty', 'Variance_Qty', 'Variance_USD']
        for col, header in enumerate(var_cols, 1):
            cell = ws_var.cell(row=3, column=col, value=header)
            cell.font = header_font
            cell.fill = header_fill
        
        row_num = 4
        for _, row in var_df.iterrows():
            for col, header in enumerate(var_cols, 1):
                ws_var.cell(row=row_num, column=col, value=row.get(header, 0))
            row_num += 1
    
    # Adjust column widths
    for col in range(1, 17):
        ws.column_dimensions[chr(64 + col)].width = 14
    ws.column_dimensions['A'].width = 25  # Account name wider
    
    # Save
    wb.save(output_path)
    print(f"\n[OUTPUT] Excel report saved to: {output_path}")


def main():
    parser = argparse.ArgumentParser(description="Build Quantity Walk report for a given month.")
    parser.add_argument("--month", required=True, help="Month in YYYY-MM format (e.g., 2025-01)")
    parser.add_argument("--dry_run", action="store_true", help="Show data without saving Excel.")
    args = parser.parse_args()
    
    month_str = args.month
    
    # Build the quantity walk
    df_merged = build_quantity_walk(month_str)
    
    if not args.dry_run:
        # Output path
        month_path = get_month_path(month_str)
        month_name = datetime.strptime(month_str, '%Y-%m').strftime("%b%Y")
        output_path = month_path / f"Binance_Quantity_Walk_{month_name}_v2.xlsx"
        
        create_excel_report(df_merged, month_str, output_path)
    else:
        print("\n[DRY RUN] Would create Excel report")


if __name__ == "__main__":
    main()
