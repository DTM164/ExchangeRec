"""
Quantity Walk Reconciliation Module
===================================
Combines balances.csv and activities.csv to verify:
  Opening_Balance + Total_Activity = Closing_Balance

For each Account/Asset, checks if the equation holds.
Flags discrepancies with variance analysis.

Output: quantity_walk.csv with columns:
  - Account_ID, Account_Name, Wallet_Type, Asset
  - Opening_Balance, Total_Activity, Expected_Closing, Actual_Closing
  - Variance, Variance_Pct, Status (OK/VARIANCE/MISSING)
"""

import pandas as pd
import json
from pathlib import Path
import argparse

# --- Configuration ---
SCRIPT_DIR = Path(__file__).parent
CONFIG_PATH = SCRIPT_DIR.parent / "config" / "config.json"

with open(CONFIG_PATH, 'r') as f:
    CONFIG = json.load(f)

ACCOUNT_MAPPING = CONFIG['account_mapping']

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

# Tolerance for variance (due to rounding, timing, etc.)
VARIANCE_THRESHOLD = 0.01  # 1 cent or 0.01 token


def get_account_name(account_id):
    """Get friendly account name from ID."""
    return ACCOUNT_MAPPING.get(str(account_id), f"Unknown ({account_id})")


def load_balances(month_folder):
    """Load balances.csv for the month."""
    balances_path = month_folder / "balances.csv"
    if not balances_path.exists():
        print(f"[ERROR] balances.csv not found in {month_folder}")
        return None
    return pd.read_csv(balances_path)


def load_activities(month_folder):
    """Load activities.csv for the month."""
    activities_path = month_folder / "activities.csv"
    if not activities_path.exists():
        print(f"[WARN] activities.csv not found - assuming no activity")
        return pd.DataFrame()
    return pd.read_csv(activities_path)


def reconcile_month(month_str, dry_run=False):
    """
    Perform quantity walk reconciliation for a month.
    
    The equation: Opening + Activity = Closing
    
    Approach:
    1. For each (Account, Asset) in balances, find corresponding activity
    2. Calculate expected closing = opening + activity
    3. Compare with actual closing
    4. Flag variances
    """
    year, folder_name = MONTH_FOLDERS.get(month_str, (None, None))
    if not year:
        print(f"[ERROR] Unknown month: {month_str}")
        return None
    
    base = GDRIVE_BASE_2025 if year == '2025' else GDRIVE_BASE_2026
    month_folder = Path(base) / folder_name
    
    print(f"\n{'='*70}")
    print(f"  QUANTITY WALK RECONCILIATION: {month_str}")
    print(f"{'='*70}")
    
    # Load data
    balances = load_balances(month_folder)
    if balances is None:
        return None
    
    activities = load_activities(month_folder)
    
    print(f"[DATA] Loaded {len(balances)} balance rows")
    print(f"[DATA] Loaded {len(activities)} activity rows")
    
    # Create activity lookup: {(Account_ID, Asset, Wallet_Type): Total_Activity}
    activity_lookup = {}
    if len(activities) > 0:
        for _, row in activities.iterrows():
            key = (str(row['Account_ID']), row['Asset'], row['Wallet_Type'])
            activity_lookup[key] = row['Total_Activity']
    
    # Reconcile each balance row
    results = []
    
    for _, bal_row in balances.iterrows():
        account_id = str(bal_row['Account_ID'])
        asset = bal_row['Asset']
        wallet_type = bal_row['Wallet_Type']
        
        opening = bal_row['Opening_Balance']
        closing_actual = bal_row['Closing_Balance']
        opening_date = bal_row['Opening_Date']
        closing_date = bal_row['Closing_Date']
        
        # Get activity (default to 0 if none) - match by wallet type
        key = (account_id, asset, wallet_type)
        total_activity = activity_lookup.get(key, 0.0)
        
        # Calculate expected closing
        expected_closing = opening + total_activity
        
        # Calculate variance
        variance = closing_actual - expected_closing
        variance_pct = (variance / closing_actual * 100) if closing_actual != 0 else 0
        
        # Determine status
        if abs(variance) <= VARIANCE_THRESHOLD:
            status = 'OK'
        elif closing_actual == 0 and opening == 0:
            status = 'ZERO_BALANCE'
        elif abs(variance_pct) > 50:
            status = 'LARGE_VARIANCE'
        else:
            status = 'VARIANCE'
        
        # Check for date issues (asset didn't exist full month)
        year_month = month_str.replace('-', '')
        expected_opening_date = f"{year_month}01"
        expected_closing_date = f"{year_month}31" if month_str.endswith(('01','03','05','07','08','10','12')) else f"{year_month}30"
        if month_str == '2025-02':
            expected_closing_date = f"{year_month}28"
        
        has_opening_gap = str(opening_date) != expected_opening_date
        has_closing_gap = str(closing_date) != expected_closing_date
        
        if has_opening_gap or has_closing_gap:
            if abs(variance) > VARIANCE_THRESHOLD:
                status = f'DATA_GAP (O:{opening_date} C:{closing_date})'
            else:
                status = f'MID_MONTH ({opening_date}-{closing_date})'
        
        results.append({
            'Account_ID': account_id,
            'Account_Name': get_account_name(account_id),
            'Wallet_Type': wallet_type,
            'Asset': asset,
            'Opening_Date': opening_date,
            'Opening_Balance': opening,
            'Total_Activity': total_activity,
            'Expected_Closing': expected_closing,
            'Closing_Date': closing_date,
            'Actual_Closing': closing_actual,
            'Variance': variance,
            'Variance_Pct': variance_pct,
            'Status': status,
        })
    
    df = pd.DataFrame(results)
    
    # Summary statistics
    ok_count = len(df[df['Status'] == 'OK'])
    variance_count = len(df[df['Status'].str.contains('VARIANCE', na=False)])
    mid_month_count = len(df[df['Status'].str.contains('MID_MONTH', na=False)])
    zero_count = len(df[df['Status'] == 'ZERO_BALANCE'])
    
    print(f"\n[RECONCILIATION RESULTS]")
    print(f"  Total rows: {len(df)}")
    print(f"  [OK] Balanced: {ok_count}")
    print(f"  [!!] Variance: {variance_count}")
    print(f"  [..] Mid-month start: {mid_month_count}")
    print(f"  [--] Zero balance: {zero_count}")
    
    # Show variances if any
    variances = df[df['Status'].str.contains('VARIANCE', na=False)]
    if len(variances) > 0:
        print(f"\n[VARIANCES DETAIL]")
        for _, row in variances.iterrows():
            print(f"  {row['Account_Name']:20} {row['Wallet_Type']:12} {row['Asset']:8} "
                  f"Open:{row['Opening_Balance']:12.4f} + Act:{row['Total_Activity']:12.4f} "
                  f"= Exp:{row['Expected_Closing']:12.4f} vs Act:{row['Actual_Closing']:12.4f} "
                  f"(Var: {row['Variance']:+.4f})")
    
    # Show mid-month starts
    mid_month = df[df['Status'].str.contains('MID_MONTH', na=False)]
    if len(mid_month) > 0:
        print(f"\n[MID-MONTH STARTS] (asset appeared/disappeared during month)")
        for _, row in mid_month.iterrows():
            print(f"  {row['Account_Name']:20} {row['Wallet_Type']:12} {row['Asset']:8} "
                  f"First seen: {row['Opening_Date']} Last seen: {row['Closing_Date']}")
    
    # Aggregate by wallet type
    print(f"\n[SUMMARY BY WALLET TYPE]")
    for wt in df['Wallet_Type'].unique():
        wt_df = df[df['Wallet_Type'] == wt]
        wt_ok = len(wt_df[wt_df['Status'] == 'OK'])
        wt_var = len(wt_df[wt_df['Status'].str.contains('VARIANCE', na=False)])
        total_var = wt_df['Variance'].sum()
        print(f"  {wt:15} OK: {wt_ok:3} | Variance: {wt_var:3} | Total Var: {total_var:+.4f}")
    
    # Sort for output
    df = df.sort_values(['Wallet_Type', 'Account_Name', 'Asset'])
    
    if not dry_run:
        output_path = month_folder / "quantity_walk.csv"
        df.to_csv(output_path, index=False)
        print(f"\n[OUTPUT] Saved to {output_path}")
    else:
        print(f"\n[DRY RUN] Would save to {month_folder / 'quantity_walk.csv'}")
    
    return df


def main():
    parser = argparse.ArgumentParser(description="Reconcile quantity walk for a month")
    parser.add_argument("--month", required=True, help="Month in YYYY-MM format (e.g., 2025-01)")
    parser.add_argument("--dry-run", action="store_true", help="Don't save output")
    args = parser.parse_args()
    
    reconcile_month(args.month, args.dry_run)


if __name__ == "__main__":
    main()
