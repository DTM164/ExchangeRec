"""
Module 1: Monthly Data Extractor

Purpose: Extract single-month data from multi-month raw files.
This creates smaller, focused files that are easier to process and verify.

Input: Large multi-month CSV files from G: Drive
Output: Month-specific CSV files in modular/data/{YYYY-MM}/

Usage:
    python extract_monthly_data.py --month 2025-01
    python extract_monthly_data.py --month 2025-01 --dry-run
"""

import pandas as pd
import os
import sys
import json
import argparse
from datetime import datetime
from pathlib import Path

# Add parent directory to path for config access
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Load configuration
CONFIG_PATH = os.path.join(os.path.dirname(__file__), '..', 'config', 'config.json')
with open(CONFIG_PATH, 'r') as f:
    CONFIG = json.load(f)

GDRIVE_BASE = CONFIG['paths']['gdrive_base']
RAW_FILES_BASE = os.path.join(GDRIVE_BASE, 'Raw Files')
OUTPUT_BASE = os.path.join(os.path.dirname(__file__), '..', 'data')

# Statement folder mappings
STATEMENT_FOLDERS = {
    'spot': 'Account Statements/Account_Statement_Spot_20200101-20260120',
    'funding': 'Account Statements/Account_Statement_Funding_20200101-20260120',
    'um_asset': 'Account Statements/Account_Statement_USDMFutures_Asset_20200101-20260120',
    'um_position': 'Account Statements/Account_Statement_USDMFutures_Position_20200101-20260120',
    'cm_asset': 'Account Statements/Account_Statement_CoinMFutures_Asset_20200101-20260120',
    'cross_margin': 'Account Statements/Account_Statement_CrossMargin_20200101-20260120',
}

# Activity folder mappings (actual Binance export folder names)
ACTIVITY_FOLDERS = {
    # Trading Reports
    'trades_spot': 'Trading Reports/Trading_Report_Spot_20200101-20260120',
    'trades_um': 'Trading Reports/Trading_Report_UM_Futures_20200101-20260120',
    'trades_cm': 'Trading Reports/Trading_Report_COIN-M_Futures_20200101-20260120',
    'trades_cross_margin': 'Trading Reports/Trading_Report_Cross_Margin_20200101-20260120',
    'trades_isolated_margin': 'Trading Reports/Trading_Report_Isolated_Margin_20200101-20260120',
    # Transfers
    'transfers': 'Transfer Reports/Transfer_Report_All_20200101-20260120',
    # Deposits
    'deposits_crypto': 'Deposit Reports/Deposit_Report_Crypto_20200101-20260120',
    'deposits_fiat': 'Deposit Reports/Deposit_Report_Fiat_20200101-20260120',
    # Withdrawals
    'withdrawals_crypto': 'Withdrawal Reports/Withdraw_Crypto_20200101-20260122',
    'withdrawals_fiat': 'Withdrawal Reports/Withdraw_Fiat_20200101-20260122',
    # Funding Fees (for futures P&L)
    'funding_fees': 'Funding Fee Reports/Funding_Fee_All_20200101-20260120',
}

# Date column names by file type (Binance uses different column names)
# We'll try multiple common patterns if the specified one doesn't work
DATE_COLUMNS = {
    # Statements use "Date (UTC)" with space
    'spot': 'Date (UTC)',
    'funding': 'Date (UTC)',
    'um_asset': 'Date (UTC)',
    'um_position': 'Date (UTC)',
    'cm_asset': 'Date (UTC)',
    'cross_margin': 'Date (UTC)',
    # Activity reports - try common patterns
    'trades_spot': 'Date(UTC)',
    'trades_um': 'Date(UTC)',
    'trades_cm': 'Date(UTC)',
    'trades_cross_margin': 'Date(UTC)',
    'trades_isolated_margin': 'Date(UTC)',
    'transfers': 'Date(UTC)',
    'deposits_crypto': 'Date(UTC)',
    'deposits_fiat': 'Date(UTC)',
    'withdrawals_crypto': 'Date(UTC)',
    'withdrawals_fiat': 'Date(UTC)',
    'funding_fees': 'Date(UTC)',
}

# Fallback date column patterns to try if primary doesn't work
DATE_COLUMN_PATTERNS = [
    'Date(UTC)', 'Date (UTC)', 'Time', 'Date', 'Datetime', 'UTC_Time',
    'Insert Time',  # Trade reports
    'Tran Time',    # Transfer reports
    'Trans Time',   # Deposit/Withdrawal reports
]


def find_csv_files(folder_path):
    """Find all CSV files in a folder."""
    if not os.path.exists(folder_path):
        return []
    return [os.path.join(folder_path, f) for f in os.listdir(folder_path) if f.endswith('.csv')]


def find_date_column(df, preferred_col):
    """
    Find the date column in a dataframe.
    First tries the preferred column, then falls back to common patterns.
    """
    # Try preferred column first
    if preferred_col in df.columns:
        return preferred_col
    
    # Try fallback patterns
    for pattern in DATE_COLUMN_PATTERNS:
        if pattern in df.columns:
            return pattern
    
    # Try case-insensitive match
    col_lower = {c.lower(): c for c in df.columns}
    for pattern in DATE_COLUMN_PATTERNS:
        if pattern.lower() in col_lower:
            return col_lower[pattern.lower()]
    
    return None


def parse_date_column(df, date_col):
    """
    Parse date column - handles both integer dates (20250101) and string dates.
    Returns a datetime column.
    """
    if date_col not in df.columns:
        raise ValueError(f"Date column '{date_col}' not found. Available: {df.columns.tolist()}")
    
    sample = df[date_col].iloc[0] if len(df) > 0 else None
    
    # Integer format: 20250101
    if pd.api.types.is_integer_dtype(df[date_col]):
        df['_parsed_date'] = pd.to_datetime(df[date_col].astype(str), format='%Y%m%d', errors='coerce')
    # String format: various
    else:
        df['_parsed_date'] = pd.to_datetime(df[date_col], errors='coerce')
    
    return df


def filter_to_month(df, year_month):
    """
    Filter dataframe to a specific month.
    year_month: string like '2025-01'
    """
    if '_parsed_date' not in df.columns:
        raise ValueError("DataFrame must have '_parsed_date' column. Call parse_date_column first.")
    
    target_period = pd.Period(year_month, freq='M')
    mask = df['_parsed_date'].dt.to_period('M') == target_period
    
    return df[mask].drop(columns=['_parsed_date'])


def extract_statement_data(statement_type, year_month, dry_run=False):
    """
    Extract a single month of data from a statement type.
    
    Returns: (row_count, output_path) or (0, None) if no data
    """
    if statement_type not in STATEMENT_FOLDERS:
        print(f"  [ERROR] Unknown statement type: {statement_type}")
        return 0, None
    
    folder_path = os.path.join(RAW_FILES_BASE, STATEMENT_FOLDERS[statement_type])
    csv_files = find_csv_files(folder_path)
    
    if not csv_files:
        print(f"  [SKIP] No CSV files found for {statement_type}")
        return 0, None
    
    date_col = DATE_COLUMNS.get(statement_type, 'Date (UTC)')
    
    # Load and combine all CSV files for this statement type
    all_data = []
    for csv_file in csv_files:
        try:
            df = pd.read_csv(csv_file)
            all_data.append(df)
        except Exception as e:
            print(f"  [WARN] Error reading {csv_file}: {e}")
    
    if not all_data:
        print(f"  [SKIP] No readable data for {statement_type}")
        return 0, None
    
    combined = pd.concat(all_data, ignore_index=True)
    
    # Parse dates and filter
    try:
        combined = parse_date_column(combined, date_col)
        filtered = filter_to_month(combined, year_month)
    except Exception as e:
        print(f"  [ERROR] Date parsing failed for {statement_type}: {e}")
        return 0, None
    
    if len(filtered) == 0:
        print(f"  [SKIP] No data for {statement_type} in {year_month}")
        return 0, None
    
    # Output path
    output_dir = os.path.join(OUTPUT_BASE, year_month)
    output_file = os.path.join(output_dir, f"statement_{statement_type}.csv")
    
    if dry_run:
        print(f"  [DRY-RUN] Would save {len(filtered)} rows to {output_file}")
        return len(filtered), output_file
    
    # Create directory and save
    os.makedirs(output_dir, exist_ok=True)
    filtered.to_csv(output_file, index=False)
    print(f"  [OK] Saved {len(filtered)} rows to {output_file}")
    
    return len(filtered), output_file


def extract_activity_data(activity_type, year_month, dry_run=False):
    """
    Extract a single month of data from an activity type (trades, transfers, etc.)
    
    Returns: (row_count, output_path) or (0, None) if no data
    """
    if activity_type not in ACTIVITY_FOLDERS:
        print(f"  [ERROR] Unknown activity type: {activity_type}")
        return 0, None
    
    folder_path = os.path.join(RAW_FILES_BASE, ACTIVITY_FOLDERS[activity_type])
    csv_files = find_csv_files(folder_path)
    
    if not csv_files:
        print(f"  [SKIP] No CSV files found for {activity_type}")
        return 0, None
    
    preferred_date_col = DATE_COLUMNS.get(activity_type, 'Date(UTC)')
    
    # Load and combine all CSV files
    all_data = []
    for csv_file in csv_files:
        try:
            df = pd.read_csv(csv_file)
            all_data.append(df)
        except Exception as e:
            print(f"  [WARN] Error reading {csv_file}: {e}")
    
    if not all_data:
        print(f"  [SKIP] No readable data for {activity_type}")
        return 0, None
    
    combined = pd.concat(all_data, ignore_index=True)
    
    # Find the actual date column
    date_col = find_date_column(combined, preferred_date_col)
    if date_col is None:
        print(f"  [ERROR] No date column found for {activity_type}. Columns: {combined.columns.tolist()}")
        return 0, None
    
    # Parse dates and filter
    try:
        combined = parse_date_column(combined, date_col)
        filtered = filter_to_month(combined, year_month)
    except Exception as e:
        print(f"  [ERROR] Date parsing failed for {activity_type}: {e}")
        return 0, None
    
    if len(filtered) == 0:
        print(f"  [SKIP] No data for {activity_type} in {year_month}")
        return 0, None
    
    # Output path
    output_dir = os.path.join(OUTPUT_BASE, year_month)
    output_file = os.path.join(output_dir, f"activity_{activity_type}.csv")
    
    if dry_run:
        print(f"  [DRY-RUN] Would save {len(filtered)} rows to {output_file}")
        return len(filtered), output_file
    
    # Create directory and save
    os.makedirs(output_dir, exist_ok=True)
    filtered.to_csv(output_file, index=False)
    print(f"  [OK] Saved {len(filtered)} rows to {output_file}")
    
    return len(filtered), output_file


def extract_all_for_month(year_month, dry_run=False):
    """
    Extract all data types for a given month.
    """
    print("\n" + "="*80)
    print(f"  MONTHLY DATA EXTRACTION: {year_month}")
    print(f"  {'DRY RUN - No files will be created' if dry_run else 'Creating output files'}")
    print("="*80)
    
    results = {
        'month': year_month,
        'statements': {},
        'activities': {},
        'total_rows': 0,
    }
    
    # Extract all statement types
    print("\n--- STATEMENTS ---")
    for stmt_type in STATEMENT_FOLDERS.keys():
        row_count, output_path = extract_statement_data(stmt_type, year_month, dry_run)
        results['statements'][stmt_type] = {
            'rows': row_count,
            'file': output_path,
        }
        results['total_rows'] += row_count
    
    # Extract all activity types
    print("\n--- ACTIVITIES ---")
    for act_type in ACTIVITY_FOLDERS.keys():
        row_count, output_path = extract_activity_data(act_type, year_month, dry_run)
        results['activities'][act_type] = {
            'rows': row_count,
            'file': output_path,
        }
        results['total_rows'] += row_count
    
    # Summary
    print("\n" + "="*80)
    print("  EXTRACTION SUMMARY")
    print("="*80)
    print(f"  Month: {year_month}")
    print(f"  Total rows extracted: {results['total_rows']}")
    print()
    print("  Statements:")
    for stmt_type, data in results['statements'].items():
        status = f"{data['rows']} rows" if data['rows'] > 0 else "No data"
        print(f"    - {stmt_type}: {status}")
    print()
    print("  Activities:")
    for act_type, data in results['activities'].items():
        status = f"{data['rows']} rows" if data['rows'] > 0 else "No data"
        print(f"    - {act_type}: {status}")
    
    if not dry_run:
        output_dir = os.path.join(OUTPUT_BASE, year_month)
        print(f"\n  Output directory: {output_dir}")
    
    return results


def main():
    parser = argparse.ArgumentParser(description='Extract monthly data from Binance raw files')
    parser.add_argument('--month', required=True, help='Target month (YYYY-MM format, e.g., 2025-01)')
    parser.add_argument('--dry-run', action='store_true', help='Preview extraction without creating files')
    parser.add_argument('--type', help='Extract only a specific type (e.g., spot, um_asset, spot_trades)')
    
    args = parser.parse_args()
    
    # Validate month format
    try:
        datetime.strptime(args.month, '%Y-%m')
    except ValueError:
        print(f"[ERROR] Invalid month format: {args.month}. Use YYYY-MM (e.g., 2025-01)")
        sys.exit(1)
    
    # Single type extraction
    if args.type:
        if args.type in STATEMENT_FOLDERS:
            extract_statement_data(args.type, args.month, args.dry_run)
        elif args.type in ACTIVITY_FOLDERS:
            extract_activity_data(args.type, args.month, args.dry_run)
        else:
            print(f"[ERROR] Unknown type: {args.type}")
            print(f"Valid statement types: {list(STATEMENT_FOLDERS.keys())}")
            print(f"Valid activity types: {list(ACTIVITY_FOLDERS.keys())}")
            sys.exit(1)
    else:
        # Full extraction
        extract_all_for_month(args.month, args.dry_run)


if __name__ == "__main__":
    main()
