"""
Build Quantity Walk Report for Binance - v2
Matches original format: aggregated by Account+Asset (no wallet split)
Columns: Account, UID, Asset, Opening, Spot P&L, Spot Fees, UM Fees, Funding, 
         Trans In, Trans Out, Deposits, Withdrawals, Total Activity, Expected, Actual, Variance
"""
import pandas as pd
import numpy as np
import json
from datetime import datetime, timedelta
from pathlib import Path
import argparse
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.utils import get_column_letter

# --- Configuration ---
CONFIG_PATH = Path(__file__).resolve().parents[1] / "config" / "config.json"
with open(CONFIG_PATH, 'r') as f:
    config = json.load(f)

GDRIVE_BASE = Path(config["paths"]["gdrive_base"])
ACCOUNT_MAPPING = config["account_mapping"]
STABLECOINS = set(config["stablecoins"])

# Reverse mapping: Name -> UID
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
    if asset.startswith('1000') and len(asset) > 4:
        base_asset = asset[4:]
        return prices_dict.get(base_asset, 0.0) * 1000
    return prices_dict.get(asset, 0.0)


def load_and_aggregate_balances(month_str):
    """Load and aggregate balances by Account+Asset."""
    month_path = get_month_path(month_str)
    df = pd.read_csv(month_path / "balances.csv")
    
    # Aggregate by Account+Asset (sum across wallet types)
    df_agg = df.groupby(['Account_Name', 'Asset']).agg({
        'Opening_Balance': 'sum',
        'Closing_Balance': 'sum'
    }).reset_index()
    
    print(f"[BALANCES] {len(df)} rows -> {len(df_agg)} aggregated (Account+Asset)")
    return df_agg


def load_and_aggregate_activities(month_str):
    """
    Load and aggregate activities by Account+Asset.
    Split by type: Spot P&L, Spot Fees, UM Fees, Funding, Transfers, Deposits, Withdrawals
    """
    month_path = get_month_path(month_str)
    df = pd.read_csv(month_path / "activities.csv")
    
    # Create aggregated structure with proper column splits
    results = []
    
    for (account, asset), group in df.groupby(['Account_Name', 'Asset']):
        row = {
            'Account_Name': account,
            'Asset': asset,
            'Spot_PnL': 0.0,
            'Spot_Fees': 0.0,
            'UM_Fees': 0.0,
            'Funding': 0.0,
            'Trans_In': 0.0,
            'Trans_Out': 0.0,
            'Deposits': 0.0,
            'Withdrawals': 0.0,
        }
        
        for _, act in group.iterrows():
            wallet = act.get('Wallet_Type', '')
            
            # Split trades by wallet type
            # Note: Trades_Net already has fees deducted
            if wallet == 'Spot' or wallet == 'Cross Margin':
                row['Spot_PnL'] += act.get('Trades_Net', 0) or 0
                row['Spot_Fees'] += act.get('Trades_Fees', 0) or 0  # For display only
            elif wallet == 'UM Futures' or wallet == 'CM Futures':
                # Futures P&L gets added to Spot_PnL (it's all trading P&L)
                row['Spot_PnL'] += act.get('Trades_Net', 0) or 0
                row['UM_Fees'] += act.get('Trades_Fees', 0) or 0  # For display only
            
            # Funding is from futures
            row['Funding'] += act.get('Funding_Net', 0) or 0
            
            # Transfers, Deposits, Withdrawals
            row['Trans_In'] += act.get('Transfers_In', 0) or 0
            row['Trans_Out'] += act.get('Transfers_Out', 0) or 0
            row['Deposits'] += act.get('Deposits', 0) or 0
            row['Withdrawals'] += act.get('Withdrawals', 0) or 0
        
        results.append(row)
    
    df_agg = pd.DataFrame(results)
    print(f"[ACTIVITIES] {len(df)} rows -> {len(df_agg)} aggregated (Account+Asset)")
    return df_agg


def build_quantity_walk(month_str):
    """Build the quantity walk matching original format."""
    print(f"\n{'='*80}")
    print(f"  QUANTITY WALK v2: {month_str}")
    print(f"{'='*80}")
    
    # Load data
    start_prices, end_prices = load_prices(month_str)
    df_bal = load_and_aggregate_balances(month_str)
    df_act = load_and_aggregate_activities(month_str)
    
    # Merge balances and activities
    df = pd.merge(
        df_bal, df_act,
        on=['Account_Name', 'Asset'],
        how='outer'
    )
    
    # Fill NaN with 0
    fill_cols = ['Opening_Balance', 'Closing_Balance', 'Spot_PnL', 'Spot_Fees', 
                 'UM_Fees', 'Funding', 'Trans_In', 'Trans_Out', 'Deposits', 'Withdrawals']
    for col in fill_cols:
        if col in df.columns:
            df[col] = df[col].fillna(0)
    
    # Add UID
    df['UID'] = df['Account_Name'].map(NAME_TO_UID)
    
    # Calculate Total Activity 
    # NOTE: Spot_PnL (Trades_Net) already has fees deducted, so DON'T subtract fees again
    # Fees columns are for DISPLAY ONLY to show breakdown
    # Formula: Trades_Net + Trans_In - Trans_Out + Deposits - Withdrawals + Funding
    df['Total_Activity'] = (
        df['Spot_PnL'] + df['Funding'] +  # Spot_PnL is net (fees already deducted)
        df['Trans_In'] - df['Trans_Out'] + df['Deposits'] - df['Withdrawals']
    )
    
    # Expected = Opening + Total Activity
    df['Expected'] = df['Opening_Balance'] + df['Total_Activity']
    df['Actual'] = df['Closing_Balance']
    df['Variance'] = df['Actual'] - df['Expected']
    
    # Sort by Account, then Asset
    df = df.sort_values(['Account_Name', 'Asset'])
    
    # Summary
    print(f"\n[SUMMARY]")
    print(f"  Total rows: {len(df)}")
    print(f"  Accounts: {df['Account_Name'].nunique()}")
    print(f"  Assets: {df['Asset'].nunique()}")
    
    variance_rows = df[abs(df['Variance']) > 0.001]
    print(f"\n[VARIANCES] {len(variance_rows)} rows with |variance| > 0.001")
    if len(variance_rows) > 0:
        print(variance_rows[['Account_Name', 'Asset', 'Opening_Balance', 'Total_Activity', 
                            'Expected', 'Actual', 'Variance']].to_string())
    
    return df, start_prices, end_prices


def create_excel_report(df, month_str, start_prices, end_prices, output_path):
    """Create Excel report matching original format."""
    wb = Workbook()
    ws = wb.active
    ws.title = "Full Detail"
    
    # Styles
    header_font = Font(bold=True)
    header_fill = PatternFill(start_color="CCE5FF", end_color="CCE5FF", fill_type="solid")
    section_font = Font(bold=True, size=12)
    variance_fill = PatternFill(start_color="FFCCCC", end_color="FFCCCC", fill_type="solid")
    number_format = '#,##0.00000000'
    
    # Title
    ws['A1'] = f"Binance Quantity Walk - {month_str}"
    ws['A1'].font = Font(bold=True, size=14)
    ws['A2'] = "Event-Time Pricing with Mark-to-Market Adjustment"
    
    # SECTION 1: TOKEN QUANTITIES
    ws['A4'] = "SECTION 1: TOKEN QUANTITIES"
    ws['A4'].font = section_font
    
    # Headers (row 6)
    headers = ['Account', 'UID', 'Asset', 'Opening', 'Spot P&L', 'Spot Fees', 
               'UM Fees', 'Funding', 'Trans In', 'Trans Out', 'Deposits', 
               'Withdrawals', 'Total Activity', 'Expected', 'Actual', 'Variance']
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=6, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
    
    # Data rows
    row_num = 7
    for _, row in df.iterrows():
        ws.cell(row=row_num, column=1, value=row['Account_Name'])
        ws.cell(row=row_num, column=2, value=row.get('UID', ''))
        ws.cell(row=row_num, column=3, value=row['Asset'])
        ws.cell(row=row_num, column=4, value=row['Opening_Balance']).number_format = number_format
        ws.cell(row=row_num, column=5, value=row['Spot_PnL']).number_format = number_format
        ws.cell(row=row_num, column=6, value=row['Spot_Fees']).number_format = number_format
        ws.cell(row=row_num, column=7, value=row['UM_Fees']).number_format = number_format
        ws.cell(row=row_num, column=8, value=row['Funding']).number_format = number_format
        ws.cell(row=row_num, column=9, value=row['Trans_In']).number_format = number_format
        ws.cell(row=row_num, column=10, value=row['Trans_Out']).number_format = number_format
        ws.cell(row=row_num, column=11, value=row['Deposits']).number_format = number_format
        ws.cell(row=row_num, column=12, value=row['Withdrawals']).number_format = number_format
        ws.cell(row=row_num, column=13, value=row['Total_Activity']).number_format = number_format
        ws.cell(row=row_num, column=14, value=row['Expected']).number_format = number_format
        ws.cell(row=row_num, column=15, value=row['Actual']).number_format = number_format
        var_cell = ws.cell(row=row_num, column=16, value=row['Variance'])
        var_cell.number_format = number_format
        if abs(row['Variance']) > 0.001:
            var_cell.fill = variance_fill
        row_num += 1
    
    token_end_row = row_num
    row_num += 3
    
    # SECTION 2: USD VALUES
    ws.cell(row=row_num, column=1, value="SECTION 2: USD VALUES (Event-Time Pricing + Mark-to-Market)")
    ws.cell(row=row_num, column=1).font = section_font
    row_num += 2
    
    # USD Headers
    usd_headers = ['Account', 'UID', 'Asset', 'Opening (USD)', 'Spot P&L', 'Spot Fees', 
                   'UM Fees', 'Funding', 'Trans In', 'Trans Out', 'Deposits', 
                   'Withdrawals', 'Total Activity', 'Mark-to-Market', 'Expected', 'Actual', 'Variance']
    for col, header in enumerate(usd_headers, 1):
        cell = ws.cell(row=row_num, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
    row_num += 1
    
    usd_format = '$#,##0.00'
    
    # USD Data
    for _, row in df.iterrows():
        asset = row['Asset']
        start_price = get_price(asset, start_prices, STABLECOINS)
        end_price = get_price(asset, end_prices, STABLECOINS)
        
        opening_usd = row['Opening_Balance'] * start_price
        spot_pnl_usd = row['Spot_PnL'] * end_price
        spot_fees_usd = row['Spot_Fees'] * end_price
        um_fees_usd = row['UM_Fees'] * end_price
        funding_usd = row['Funding'] * end_price
        trans_in_usd = row['Trans_In'] * end_price
        trans_out_usd = row['Trans_Out'] * end_price
        deposits_usd = row['Deposits'] * end_price
        withdrawals_usd = row['Withdrawals'] * end_price
        total_activity_usd = row['Total_Activity'] * end_price
        mtm = row['Opening_Balance'] * (end_price - start_price)
        expected_usd = opening_usd + total_activity_usd + mtm
        actual_usd = row['Closing_Balance'] * end_price
        variance_usd = actual_usd - expected_usd
        
        ws.cell(row=row_num, column=1, value=row['Account_Name'])
        ws.cell(row=row_num, column=2, value=row.get('UID', ''))
        ws.cell(row=row_num, column=3, value=row['Asset'])
        ws.cell(row=row_num, column=4, value=opening_usd).number_format = usd_format
        ws.cell(row=row_num, column=5, value=spot_pnl_usd).number_format = usd_format
        ws.cell(row=row_num, column=6, value=spot_fees_usd).number_format = usd_format
        ws.cell(row=row_num, column=7, value=um_fees_usd).number_format = usd_format
        ws.cell(row=row_num, column=8, value=funding_usd).number_format = usd_format
        ws.cell(row=row_num, column=9, value=trans_in_usd).number_format = usd_format
        ws.cell(row=row_num, column=10, value=trans_out_usd).number_format = usd_format
        ws.cell(row=row_num, column=11, value=deposits_usd).number_format = usd_format
        ws.cell(row=row_num, column=12, value=withdrawals_usd).number_format = usd_format
        ws.cell(row=row_num, column=13, value=total_activity_usd).number_format = usd_format
        ws.cell(row=row_num, column=14, value=mtm).number_format = usd_format
        ws.cell(row=row_num, column=15, value=expected_usd).number_format = usd_format
        ws.cell(row=row_num, column=16, value=actual_usd).number_format = usd_format
        var_cell = ws.cell(row=row_num, column=17, value=variance_usd)
        var_cell.number_format = usd_format
        if abs(variance_usd) > 1.0:
            var_cell.fill = variance_fill
        row_num += 1
    
    # Methodology
    row_num += 3
    ws.cell(row=row_num, column=1, value="METHODOLOGY").font = section_font
    row_num += 1
    methodology = [
        "Opening USD = Opening Qty × Start-of-Month Price",
        "Activity USD = Sum of (Event Qty × Price at Event Time)",
        "Mark-to-Market = Opening Qty × (End Price - Start Price)",
        "Expected USD = Opening + Activity + Mark-to-Market",
        "Actual USD = Closing Qty × End-of-Month Price",
        "Variance = Actual - Expected (should be ~$0 if data complete)"
    ]
    for line in methodology:
        ws.cell(row=row_num, column=1, value=line)
        row_num += 1
    
    # Pricing sheet
    ws_pricing = wb.create_sheet("Pricing")
    ws_pricing['A1'] = "PRICING DATA"
    ws_pricing['A1'].font = section_font
    ws_pricing['A3'] = "API Source:"
    ws_pricing['B3'] = "CoinGecko Pro API"
    ws_pricing['A4'] = "Generated:"
    ws_pricing['B4'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Adjust column widths
    for col in range(1, 18):
        ws.column_dimensions[get_column_letter(col)].width = 16
    ws.column_dimensions['A'].width = 22
    
    wb.save(output_path)
    print(f"\n[OUTPUT] Excel saved to: {output_path}")


def main():
    parser = argparse.ArgumentParser(description="Build Quantity Walk v2 (original format)")
    parser.add_argument("--month", required=True, help="Month in YYYY-MM format (e.g., 2025-01)")
    parser.add_argument("--dry_run", action="store_true", help="Don't save Excel")
    args = parser.parse_args()
    
    df, start_prices, end_prices = build_quantity_walk(args.month)
    
    if not args.dry_run:
        month_path = get_month_path(args.month)
        month_name = datetime.strptime(args.month, '%Y-%m').strftime("%b%Y")
        output_path = month_path / f"Binance_Quantity_Walk_{month_name}_v2.xlsx"
        create_excel_report(df, args.month, start_prices, end_prices, output_path)


if __name__ == "__main__":
    main()
