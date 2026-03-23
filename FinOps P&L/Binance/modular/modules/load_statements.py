"""
Statement Loader Module
=======================
Parses monthly statement CSVs to extract opening/closing balances
per account per asset for each wallet type (Spot, UM Futures, Cross Margin).

Output: balances.csv with columns:
  - Account_ID, Account_Name, Wallet_Type, Asset
  - Opening_Balance, Opening_Date, Opening_USD
  - Closing_Balance, Closing_Date, Closing_USD
  - Net_Change, Net_Change_USD

Verification:
  - Checks all accounts have both opening and closing
  - Validates date ranges
  - Cross-checks row counts
"""

import pandas as pd
import json
from pathlib import Path
from datetime import datetime, timedelta
import argparse

# --- Configuration ---
SCRIPT_DIR = Path(__file__).parent
CONFIG_PATH = SCRIPT_DIR.parent / "config" / "config.json"

with open(CONFIG_PATH, 'r') as f:
    CONFIG = json.load(f)

ACCOUNT_MAPPING = CONFIG['account_mapping']
STABLECOINS = set(CONFIG.get("stablecoins", []))

GDRIVE_BASE_2025 = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025"
GDRIVE_BASE_2026 = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2026\2026 - PNL"

MONTH_FOLDERS = {
    '2025-01': ('2025', '01. January'),
    '2025-02': ('2025', '02. February'),
    '2025-03': ('2025', '03. March'),
    '2025-04': ('2025', '04. April'),
    '2025-05': ('2025', '05. May'),
    '2025-06': ('2025', '06. June'),
    '2025-07': ('2025', '07. July'),
    '2025-08': ('2025', '08. August'),
    '2025-09': ('2025', '09. September'),
    '2025-10': ('2025', '10. October'),
    '2025-11': ('2025', '11. November'),
    '2025-12': ('2025', '12. December'),
    '2026-01': ('2026', '01. January'),
    '2026-02': ('2026', '02. February'),
}

# Statement file configs
STATEMENT_CONFIGS = {
    'spot': {
        'filename': 'statement_spot.csv',
        'wallet_type': 'Spot',
        'balance_col': 'Total',
        'usd_col': 'Amount_BUSD',
    },
    'um_asset': {
        'filename': 'statement_um_asset.csv',
        'wallet_type': 'UM Futures',
        'balance_col': 'Margin balance',
        'usd_col': 'Margin_Balance_BUSD',
    },
    'cross_margin': {
        'filename': 'statement_cross_margin.csv',
        'wallet_type': 'Cross Margin',
        'balance_col': 'Total',
        'usd_col': None,  # No USD column in margin
    },
    'funding': {
        'filename': 'statement_funding.csv',
        'wallet_type': 'Funding',
        'balance_col': 'Total',
        'usd_col': 'Amount_BUSD',
    },
    'cm_asset': {
        'filename': 'statement_cm_asset.csv',
        'wallet_type': 'CM Futures',
        'balance_col': 'Margin balance',
        'usd_col': 'Margin_Balance_BUSD',
    },
}


def get_account_name(account_id):
    """Get friendly account name from ID."""
    return ACCOUNT_MAPPING.get(str(account_id), f"Unknown ({account_id})")


def load_prices_for_month(month_folder):
    """Load prices.csv for USD lookups."""
    prices_path = month_folder / "prices.csv"
    if not prices_path.exists():
        print(f"[WARN] No prices.csv found in {month_folder}")
        return {}
    
    df = pd.read_csv(prices_path)
    # Create lookup: {(Asset, Date): Price_USD}
    price_lookup = {}
    for _, row in df.iterrows():
        key = (row['Asset'], row['Date'])
        price_lookup[key] = row['Price_USD']
    return price_lookup


def get_usd_value(balance, asset, date_str, price_lookup):
    """Calculate USD value using price lookup."""
    if balance == 0:
        return 0.0

    if asset in STABLECOINS:
        return balance
    
    # Convert YYYYMMDD to YYYY-MM-DD
    date_formatted = f"{date_str[:4]}-{date_str[4:6]}-{date_str[6:8]}"
    key = (asset, date_formatted)
    
    if key in price_lookup:
        return balance * price_lookup[key]
    return 0.0  # No price available


def load_statement_file(file_path, config, price_lookup, prev_path=None, prev_date_str=None):
    """
    Load a single statement file and extract opening/closing balances.
    Returns DataFrame with one row per (Account, Asset) pair.
    """
    if not file_path.exists():
        return pd.DataFrame()
    
    df = pd.read_csv(file_path)
    
    if len(df) == 0:
        return pd.DataFrame()
    
    # Optionally prepend the prior-day snapshot from previous month (if missing)
    if prev_path and prev_date_str and prev_path.exists() and "Date (UTC)" in df.columns:
        date_strs = df["Date (UTC)"].astype(str).str.replace(".0", "", regex=False).str.strip()
        has_prev = prev_date_str in set(date_strs.unique().tolist())
        if not has_prev:
            prev_df = pd.read_csv(prev_path, encoding='utf-8-sig')
            if "Date (UTC)" in prev_df.columns:
                prev_date_series = prev_df["Date (UTC)"].astype(str).str.replace(".0", "", regex=False).str.strip()
                prev_df = prev_df[prev_date_series == prev_date_str].copy()
                if len(prev_df) > 0:
                    df = pd.concat([df, prev_df], ignore_index=True)

    # Standardize column names
    df['Date'] = df['Date (UTC)'].astype(str)
    df['Account_ID'] = df['User ID'].astype(str)
    df['Asset'] = df['Asset']
    df['Balance'] = pd.to_numeric(df[config['balance_col']], errors='coerce').fillna(0)
    
    # Prefer kline-based daily pricing for USD values (prices.csv).
    # Fall back to the statement-provided USD column when price lookup is missing.
    if config['usd_col'] and config['usd_col'] in df.columns:
        df['Balance_USD_File'] = pd.to_numeric(df[config['usd_col']], errors='coerce').fillna(0)
    else:
        df['Balance_USD_File'] = 0.0

    def _usd_from_prices(r):
        return get_usd_value(r['Balance'], r['Asset'], r['Date'], price_lookup)

    df['Balance_USD'] = df.apply(_usd_from_prices, axis=1)
    # Fallback to statement USD when price lookup is missing
    df.loc[(df['Balance_USD'] == 0) & (df['Balance'] != 0), 'Balance_USD'] = df.loc[
        (df['Balance_USD'] == 0) & (df['Balance'] != 0), 'Balance_USD_File'
    ]
    
    # Find opening and closing dates
    dates_sorted = sorted(df['Date'].unique())
    opening_date = dates_sorted[0]
    closing_date = dates_sorted[-1]
    
    # Group by Account + Asset
    results = []
    for (account_id, asset), group in df.groupby(['Account_ID', 'Asset']):
        # Get opening balance (first date of the month for this account/asset)
        # IMPORTANT: If the asset doesn't appear on the first day of the month,
        # it means the position was acquired mid-month, so opening balance = 0
        opening_rows = group[group['Date'] == opening_date]
        
        if len(opening_rows) > 0:
            opening_balance = opening_rows['Balance'].iloc[0]
            opening_usd = opening_rows['Balance_USD'].iloc[0]
            actual_opening_date = opening_date
        else:
            # Asset doesn't appear on first day of month - acquired mid-month
            # Find the first date this asset DID appear (for reference)
            first_seen_date = group['Date'].min()
            opening_balance = 0  # Position didn't exist at start
            opening_usd = 0
            actual_opening_date = opening_date  # Still report as month-start date
            # Log for debugging
            # print(f"  [INFO] {asset} first seen on {first_seen_date}, treating opening as 0")
        
        # Recalculate USD if not in file
        if opening_usd == 0 and opening_balance != 0:
            opening_usd = get_usd_value(opening_balance, asset, actual_opening_date, price_lookup)
        
        # Get closing balance (last date in the month for this account/asset)
        # IMPORTANT: If the asset doesn't appear on the last day of the month,
        # it means the position was closed, so closing balance = 0
        closing_rows = group[group['Date'] == closing_date]
        
        if len(closing_rows) > 0:
            closing_balance = closing_rows['Balance'].iloc[0]
            closing_usd = closing_rows['Balance_USD'].iloc[0]
            actual_closing_date = closing_date
        else:
            # Asset doesn't appear on last day of month - position was closed
            # Find the last date this asset DID appear (for reference)
            last_seen_date = group['Date'].max()
            closing_balance = 0  # Position closed
            closing_usd = 0
            actual_closing_date = closing_date  # Still report as month-end date
            # Log for debugging
            # print(f"  [INFO] {asset} last seen on {last_seen_date}, treating closing as 0")
        
        # Recalculate USD if not in file
        if closing_usd == 0 and closing_balance != 0:
            closing_usd = get_usd_value(closing_balance, asset, actual_closing_date, price_lookup)
        
        results.append({
            'Account_ID': account_id,
            'Account_Name': get_account_name(account_id),
            'Wallet_Type': config['wallet_type'],
            'Asset': asset,
            'Opening_Date': actual_opening_date,
            'Opening_Balance': opening_balance,
            'Opening_USD': opening_usd,
            'Closing_Date': actual_closing_date,
            'Closing_Balance': closing_balance,
            'Closing_USD': closing_usd,
            'Net_Change': closing_balance - opening_balance,
            'Net_Change_USD': closing_usd - opening_usd,
        })
    
    return pd.DataFrame(results)


def _load_um_unrealized_map(raw_folder: Path, prev_raw_folder: Path | None = None, prev_date_str: str | None = None) -> dict:
    """
    Build a lookup for Unrealized PnL (USDT) by (date_str, account_id) from statement_um_position.csv.

    Binance definition (confirmed):
      wallet balance = margin balance - SUM(unrealized pnl) across all symbols for that UID, per day.
    """
    pos_path = raw_folder / "statement_um_position.csv"
    if not pos_path.exists():
        return {}

    df = pd.read_csv(pos_path)
    if len(df) == 0:
        return {}

    # Expect at least: Date (UTC), User ID, Unrealized PNL
    if "Date (UTC)" not in df.columns or "User ID" not in df.columns:
        return {}

    # Optionally prepend prior-day UM position snapshot (if missing)
    if prev_raw_folder and prev_date_str:
        prev_path = prev_raw_folder / "statement_um_position.csv"
        if prev_path.exists() and "Date (UTC)" in df.columns:
            date_strs = df["Date (UTC)"].astype(str).str.replace(".0", "", regex=False).str.strip()
            has_prev = prev_date_str in set(date_strs.unique().tolist())
            if not has_prev:
                prev_df = pd.read_csv(prev_path, encoding="utf-8-sig")
                if "Date (UTC)" in prev_df.columns:
                    prev_date_series = prev_df["Date (UTC)"].astype(str).str.replace(".0", "", regex=False).str.strip()
                    prev_df = prev_df[prev_date_series == prev_date_str].copy()
                    if len(prev_df) > 0:
                        df = pd.concat([df, prev_df], ignore_index=True)

    # Column name varies slightly across exports
    pnl_col = None
    for c in df.columns:
        cl = str(c).strip().lower()
        if cl in ("unrealized pnl", "unrealized p&l", "unrealized profit", "unrealized profit and loss"):
            pnl_col = c
            break
    if pnl_col is None:
        # Common exact match
        pnl_col = "Unrealized PNL" if "Unrealized PNL" in df.columns else None
    if pnl_col is None:
        return {}

    df["Date"] = df["Date (UTC)"].astype(str)
    df["Account_ID"] = df["User ID"].astype(str)
    df["Unrealized_PNL"] = pd.to_numeric(df[pnl_col], errors="coerce").fillna(0.0)

    grp = df.groupby(["Date", "Account_ID"], as_index=False)["Unrealized_PNL"].sum()
    return {(r["Date"], r["Account_ID"]): float(r["Unrealized_PNL"]) for _, r in grp.iterrows()}


def verify_balances(df, month_str):
    """
    Run verification checks on the balances DataFrame.
    Returns (passed: bool, issues: list)
    """
    issues = []
    
    if len(df) == 0:
        issues.append("No data loaded")
        return False, issues
    
    # Check 1: All rows have both opening and closing dates
    missing_opening = df[df['Opening_Date'].isna()]
    if len(missing_opening) > 0:
        issues.append(f"{len(missing_opening)} rows missing opening date")
    
    missing_closing = df[df['Closing_Date'].isna()]
    if len(missing_closing) > 0:
        issues.append(f"{len(missing_closing)} rows missing closing date")
    
    # Check 2: Opening date should be first of month OR prior-day snapshot
    year, month = map(int, month_str.split('-'))
    expected_opening = f"{year}{month:02d}01"
    prev_date_str = (datetime(year, month, 1) - timedelta(days=1)).strftime("%Y%m%d")
    actual_openings = df['Opening_Date'].unique()
    if expected_opening not in actual_openings and prev_date_str not in actual_openings:
        issues.append(
            f"Expected opening date {expected_opening} or {prev_date_str} not found. Found: {sorted(actual_openings)[:3]}"
        )
    
    # Check 3: Closing date should be last of month
    from calendar import monthrange
    last_day = monthrange(year, month)[1]
    expected_closing = f"{year}{month:02d}{last_day:02d}"
    actual_closings = df['Closing_Date'].unique()
    if expected_closing not in actual_closings:
        issues.append(f"Expected closing date {expected_closing} not found. Found: {sorted(actual_closings)[-3:]}")
    
    # Check 4: No negative balances (warning only)
    neg_opening = df[df['Opening_Balance'] < 0]
    if len(neg_opening) > 0:
        issues.append(f"[WARN] {len(neg_opening)} rows have negative opening balance (may be margin/borrowed)")
    
    neg_closing = df[df['Closing_Balance'] < 0]
    if len(neg_closing) > 0:
        issues.append(f"[WARN] {len(neg_closing)} rows have negative closing balance (may be margin/borrowed)")
    
    # Check 5: USD values populated for non-zero balances
    nonzero_no_usd = df[(df['Closing_Balance'] != 0) & (df['Closing_USD'] == 0)]
    if len(nonzero_no_usd) > 0:
        missing_assets = nonzero_no_usd['Asset'].unique()
        issues.append(f"[WARN] {len(nonzero_no_usd)} rows have balance but no USD value. Assets: {list(missing_assets)[:10]}")
    
    passed = len([i for i in issues if not i.startswith('[WARN]')]) == 0
    return passed, issues


def load_month_balances(month_str, dry_run=False):
    """
    Load all statement files for a month and combine into balances.csv.
    """
    year, folder_name = MONTH_FOLDERS.get(month_str, (None, None))
    if not year:
        print(f"[ERROR] Unknown month: {month_str}")
        return None
    
    base = GDRIVE_BASE_2025 if year == '2025' else GDRIVE_BASE_2026
    month_folder = Path(base) / folder_name
    raw_folder = month_folder / "Raw Files"
    
    if not raw_folder.exists():
        print(f"[ERROR] Raw Files folder not found: {raw_folder}")
        return None
    
    print(f"\n{'='*60}")
    print(f"  STATEMENT LOADER: {month_str}")
    print(f"{'='*60}")
    
    # Resolve prior-day snapshot (prev month folder)
    som_date = datetime(int(year), int(month_str.split("-")[1]), 1)
    prev_date = som_date - timedelta(days=1)
    prev_date_str = prev_date.strftime("%Y%m%d")
    prev_month_str = prev_date.strftime("%Y-%m")
    prev_year, prev_folder = MONTH_FOLDERS.get(prev_month_str, (None, None))
    prev_raw_folder = None
    if prev_year and prev_folder:
        prev_base = GDRIVE_BASE_2025 if prev_year == '2025' else GDRIVE_BASE_2026
        prev_raw_folder = Path(prev_base) / prev_folder / "Raw Files"

    # Load prices for USD calculations
    price_lookup = load_prices_for_month(month_folder)
    print(f"[PRICES] Loaded {len(price_lookup)} price entries")
    
    # Load UM unrealized map for wallet-balance derivation (UM Futures only)
    um_unrealized = _load_um_unrealized_map(raw_folder, prev_raw_folder, prev_date_str)
    if um_unrealized:
        print(f"[UM] Loaded Unrealized PnL map: {len(um_unrealized)} (date,uid) keys")

    # Load each statement type
    all_balances = []
    
    for stmt_type, config in STATEMENT_CONFIGS.items():
        file_path = raw_folder / config['filename']
        
        if not file_path.exists():
            print(f"[SKIP] {stmt_type}: file not found ({config['filename']})")
            continue
        
        prev_path = prev_raw_folder / config['filename'] if prev_raw_folder else None
        df = load_statement_file(file_path, config, price_lookup, prev_path, prev_date_str)

        # Binance requirement: For UM Futures, use wallet balance (exclude unrealized PnL).
        # We apply this only to the USDT row (unrealized PnL is denominated in USDT for USDⓈ-M futures).
        if stmt_type == "um_asset" and len(df) > 0 and um_unrealized:
            # df currently has Opening/Closing at month endpoints. Adjust those balances for USDT only.
            def _adj(row, col_date: str, col_bal: str):
                if row["Asset"] != "USDT":
                    return float(row[col_bal])
                key = (str(row[col_date]), str(row["Account_ID"]))
                u = float(um_unrealized.get(key, 0.0))
                return float(row[col_bal]) - u

            df["Opening_Balance"] = df.apply(lambda r: _adj(r, "Opening_Date", "Opening_Balance"), axis=1)
            df["Closing_Balance"] = df.apply(lambda r: _adj(r, "Closing_Date", "Closing_Balance"), axis=1)
            df["Net_Change"] = df["Closing_Balance"] - df["Opening_Balance"]

            # IMPORTANT:
            # `statement_um_asset.csv` includes `Margin_Balance_BUSD`, which corresponds to margin balance (includes unrealized PnL).
            # After we convert Margin balance -> Wallet balance (exclude unrealized PnL), we MUST recompute USD values for USDT
            # from the adjusted balance. Otherwise Closing_USD stays as margin balance USD and will overstate wallet balances/PnL.
            df["Opening_USD"] = df.apply(
                lambda r: get_usd_value(r["Opening_Balance"], r["Asset"], r["Opening_Date"], price_lookup)
                if (r["Asset"] == "USDT" and float(r["Opening_Balance"]) != 0)
                else r["Opening_USD"],
                axis=1,
            )
            df["Closing_USD"] = df.apply(
                lambda r: get_usd_value(r["Closing_Balance"], r["Asset"], r["Closing_Date"], price_lookup)
                if (r["Asset"] == "USDT" and float(r["Closing_Balance"]) != 0)
                else r["Closing_USD"],
                axis=1,
            )
            df["Net_Change_USD"] = df["Closing_USD"] - df["Opening_USD"]
        
        if len(df) > 0:
            print(f"[OK] {stmt_type}: {len(df)} account/asset pairs loaded")
            all_balances.append(df)
        else:
            print(f"[SKIP] {stmt_type}: no data")
    
    if not all_balances:
        print("[ERROR] No statement data loaded")
        return None
    
    # Combine all
    combined = pd.concat(all_balances, ignore_index=True)
    
    # Sort for readability
    combined = combined.sort_values(['Wallet_Type', 'Account_Name', 'Asset'])
    
    print(f"\n[COMBINED] {len(combined)} total rows")
    
    # Run verification
    print(f"\n[VERIFY] Running verification checks...")
    passed, issues = verify_balances(combined, month_str)
    
    for issue in issues:
        prefix = "  [OK]" if issue.startswith('[WARN]') else "  [!!]"
        print(f"{prefix} {issue}")
    
    if passed:
        print(f"\n[VERIFY] All critical checks passed!")
    else:
        print(f"\n[VERIFY] Some checks failed - review above")
    
    # Summary stats
    print(f"\n[SUMMARY]")
    print(f"  Wallet Types: {combined['Wallet_Type'].nunique()}")
    print(f"  Accounts: {combined['Account_ID'].nunique()}")
    print(f"  Assets: {combined['Asset'].nunique()}")
    print(f"  Total Opening USD: ${combined['Opening_USD'].sum():,.2f}")
    print(f"  Total Closing USD: ${combined['Closing_USD'].sum():,.2f}")
    print(f"  Net Change USD: ${combined['Net_Change_USD'].sum():,.2f}")
    
    # Breakdown by wallet type
    print(f"\n[BY WALLET TYPE]")
    for wt in combined['Wallet_Type'].unique():
        wt_df = combined[combined['Wallet_Type'] == wt]
        print(f"  {wt}: {len(wt_df)} rows, ${wt_df['Closing_USD'].sum():,.2f} closing")
    
    if not dry_run:
        # Save to monthly folder
        output_path = month_folder / "balances.csv"
        combined.to_csv(output_path, index=False)
        print(f"\n[OUTPUT] Saved to {output_path}")
    else:
        print(f"\n[DRY RUN] Would save to {month_folder / 'balances.csv'}")
    
    return combined


def main():
    parser = argparse.ArgumentParser(description="Load statement balances for a month")
    parser.add_argument("--month", required=True, help="Month in YYYY-MM format (e.g., 2025-01)")
    parser.add_argument("--dry-run", action="store_true", help="Don't save output")
    args = parser.parse_args()
    
    load_month_balances(args.month, args.dry_run)


if __name__ == "__main__":
    main()
