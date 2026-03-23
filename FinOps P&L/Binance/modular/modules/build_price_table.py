"""
Price Table Module for Binance Modular Quantity Walk
=====================================================
Scans monthly extracted data to find all unique assets and dates.
Fetches daily prices from CoinGecko Pro API.
Caches all prices in master cache for future use.
Outputs: prices.csv for each month.

Usage:
    python build_price_table.py --month 2025-01
    python build_price_table.py --month 2025-01 --dry-run  (preview only)
"""

import pandas as pd
import json
import os
import requests
import time
from datetime import datetime, timedelta
from pathlib import Path
import sys

# --- Configuration ---
SCRIPT_DIR = Path(__file__).parent
CONFIG_PATH = SCRIPT_DIR.parent / "config" / "config.json"

# Load config
with open(CONFIG_PATH, 'r') as f:
    CONFIG = json.load(f)

# CoinGecko settings
COINGECKO_API_KEY = CONFIG['coingecko']['api_key']
COINGECKO_PRO_URL = CONFIG['coingecko']['pro_url']
RATE_LIMIT_DELAY = CONFIG['coingecko'].get('rate_limit_delay_seconds', 1.5)

# Token mappings
TOKEN_TO_COINGECKO = CONFIG['token_to_coingecko']
STABLECOINS = set(CONFIG['stablecoins'])

# Paths
GDRIVE_BASE_2025 = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025"
GDRIVE_BASE_2026 = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2026\2026 - PNL"

# Local paths
LOCAL_DATA = SCRIPT_DIR.parent / "data"
MASTER_CACHE_PATH = LOCAL_DATA / "master_price_cache.json"

# Month folder names mapping
MONTH_FOLDER_MAP = {
    '2025-01': '01. January',
    '2025-02': '02. February',
    '2025-03': '03. March',
    '2025-04': '04. April',
    '2025-05': '05. May',
    '2025-06': '06. June',
    '2025-07': '07. July',
    '2025-08': '08. August',
    '2025-09': '09. September',
    '2025-10': '10. October',
    '2025-11': '11. November',
    '2025-12': '12. December',
    '2026-01': '01. January',
    '2026-02': '02. February',
}

# Asset columns to scan in different file types
ASSET_COLUMNS = {
    'statement_spot': ['Asset'],
    'statement_funding': ['Asset'],
    'statement_um_asset': ['Asset'],
    'statement_um_position': ['Symbol'],  # e.g., BTCUSDT
    'statement_cm_asset': ['Asset'],
    'statement_cross_margin': ['Asset'],
    'activity_trades_spot': ['Asset Bought', 'Asset Sold'],
    'activity_trades_um': ['Symbol'],  # e.g., BTCUSDT
    'activity_trades_cm': ['Symbol'],
    'activity_trades_cross_margin': ['Asset Bought', 'Asset Sold'],
    'activity_trades_isolated_margin': ['Asset Bought', 'Asset Sold'],
    'activity_transfers': ['Asset'],
    'activity_deposits_crypto': ['Coin'],
    'activity_deposits_fiat': ['Coin'],
    'activity_withdrawals_crypto': ['Coin'],
    'activity_withdrawals_fiat': ['Coin'],
    'activity_funding_fees': ['Asset'],
}

# Date columns to scan
DATE_COLUMNS = {
    'statement_spot': 'Date (UTC)',
    'statement_funding': 'Date (UTC)',
    'statement_um_asset': 'Date (UTC)',
    'statement_um_position': 'Date (UTC)',
    'statement_cm_asset': 'Date (UTC)',
    'statement_cross_margin': 'Date (UTC)',
    'activity_trades_spot': 'Insert Time',
    'activity_trades_um': 'Insert Time',
    'activity_trades_cm': 'Insert Time',
    'activity_trades_cross_margin': 'Insert Time',
    'activity_trades_isolated_margin': 'Insert Time',
    'activity_transfers': 'Tran Time',
    'activity_deposits_crypto': 'Trans Time',
    'activity_deposits_fiat': 'Trans Time',
    'activity_withdrawals_crypto': 'Trans Time',
    'activity_withdrawals_fiat': 'Trans Time',
    'activity_funding_fees': 'Income Time',
}


def load_master_cache():
    """Load the master price cache from JSON file."""
    if MASTER_CACHE_PATH.exists():
        with open(MASTER_CACHE_PATH, 'r') as f:
            return json.load(f)
    return {}


def save_master_cache(cache):
    """Save the master price cache to JSON file."""
    LOCAL_DATA.mkdir(parents=True, exist_ok=True)
    with open(MASTER_CACHE_PATH, 'w') as f:
        json.dump(cache, f, indent=2, sort_keys=True)
    print(f"[CACHE] Saved master cache with {len(cache)} entries to {MASTER_CACHE_PATH}")


def load_existing_caches():
    """
    Load and merge all existing price caches from the project.
    Returns a unified cache dict: { "BTC_2025-01-15": 96574.07, ... }
    """
    cache = {}
    
    # 1. Load from price_cache.json (CoinGecko ID format: "bitcoin_01-01-2025")
    old_cache_path = Path(r"C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Binance\data\price_cache.json")
    if old_cache_path.exists():
        with open(old_cache_path, 'r') as f:
            old_cache = json.load(f)
        
        # Convert to our format
        coingecko_to_token = {v: k for k, v in TOKEN_TO_COINGECKO.items()}
        for key, price in old_cache.items():
            if price > 0:  # Skip zeros
                parts = key.rsplit('_', 1)
                if len(parts) == 2:
                    cg_id, date_str = parts
                    token = coingecko_to_token.get(cg_id)
                    if token:
                        # Convert date from DD-MM-YYYY to YYYY-MM-DD
                        try:
                            d = datetime.strptime(date_str, '%d-%m-%Y')
                            new_key = f"{token}_{d.strftime('%Y-%m-%d')}"
                            cache[new_key] = price
                        except:
                            pass
        print(f"[CACHE] Loaded {len(cache)} prices from price_cache.json")
    
    # 2. Load from Deribit Imported_Cached_Price_Data.csv (excellent daily data)
    deribit_cache_path = Path(r"C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Deribit\data\price_cache\Imported_Cached_Price_Data.csv")
    if deribit_cache_path.exists():
        df = pd.read_csv(deribit_cache_path)
        count_before = len(cache)
        for _, row in df.iterrows():
            if row['PriceUSD'] > 0:
                key = f"{row['Asset']}_{row['Date']}"
                cache[key] = row['PriceUSD']
        print(f"[CACHE] Added {len(cache) - count_before} prices from Deribit cache")
    
    # 3. Load master cache if it exists (from previous runs)
    if MASTER_CACHE_PATH.exists():
        with open(MASTER_CACHE_PATH, 'r') as f:
            master = json.load(f)
        count_before = len(cache)
        cache.update(master)
        print(f"[CACHE] Added {len(cache) - count_before} prices from master cache")
    
    return cache


def extract_base_asset(symbol):
    """
    Extract base asset from trading pair symbol.
    e.g., BTCUSDT -> BTC, ETHBUSD -> ETH
    """
    if not symbol:
        return None
    symbol = str(symbol).upper()
    
    # Common quote assets to strip
    quotes = ['USDT', 'BUSD', 'USDC', 'USD', 'BTC', 'ETH', 'BNB', 'FDUSD', 'TUSD']
    for quote in quotes:
        if symbol.endswith(quote) and len(symbol) > len(quote):
            return symbol[:-len(quote)]
    return symbol


def get_month_folder_path(month_str):
    """Get the G: Drive path for a specific month."""
    year = month_str.split('-')[0]
    folder_name = MONTH_FOLDER_MAP.get(month_str)
    if not folder_name:
        raise ValueError(f"Unknown month: {month_str}")
    
    if year == '2025':
        return Path(GDRIVE_BASE_2025) / folder_name / "Raw Files"
    else:
        return Path(GDRIVE_BASE_2026) / folder_name / "Raw Files"


def scan_month_for_assets_and_dates(month_str):
    """
    Scan all CSV files in a month's Raw Files folder.
    Returns: (set of assets, set of dates as strings YYYY-MM-DD)
    """
    folder_path = get_month_folder_path(month_str)
    
    if not folder_path.exists():
        print(f"[ERROR] Folder not found: {folder_path}")
        return set(), set()
    
    assets = set()
    dates = set()
    
    print(f"\n[SCAN] Scanning {folder_path}")
    
    for csv_file in folder_path.glob("*.csv"):
        file_key = csv_file.stem  # e.g., "statement_spot"
        
        try:
            df = pd.read_csv(csv_file)
        except Exception as e:
            print(f"  [WARN] Could not read {csv_file.name}: {e}")
            continue
        
        # Find asset columns
        asset_cols = ASSET_COLUMNS.get(file_key, [])
        for col in asset_cols:
            if col in df.columns:
                for val in df[col].dropna().unique():
                    # Extract base asset (handles BTCUSDT -> BTC)
                    base = extract_base_asset(str(val))
                    if base and len(base) <= 10:  # Sanity check
                        assets.add(base)
        
        # Find date column
        date_col = DATE_COLUMNS.get(file_key)
        if date_col and date_col in df.columns:
            df['_date'] = pd.to_datetime(df[date_col], errors='coerce')
            for d in df['_date'].dropna():
                # Skip invalid dates (before 2020 or after 2030)
                if d.year >= 2020 and d.year <= 2030:
                    dates.add(d.strftime('%Y-%m-%d'))
        
        print(f"  [OK] {csv_file.name}: found {len(df)} rows")
    
    # Add month start and end dates (for opening/closing balances)
    year, month = map(int, month_str.split('-'))
    start_date = datetime(year, month, 1)
    
    # Get last day of month
    if month == 12:
        end_date = datetime(year + 1, 1, 1) - timedelta(days=1)
    else:
        end_date = datetime(year, month + 1, 1) - timedelta(days=1)
    
    dates.add(start_date.strftime('%Y-%m-%d'))
    dates.add(end_date.strftime('%Y-%m-%d'))
    
    # Also add Dec 31 of prior year if this is January (for opening balance)
    if month == 1:
        dates.add(datetime(year - 1, 12, 31).strftime('%Y-%m-%d'))
    
    print(f"\n[SCAN] Found {len(assets)} unique assets, {len(dates)} unique dates")
    return assets, dates


def fetch_price_from_coingecko(token, date_str, cache):
    """
    Fetch a single price from CoinGecko Pro API.
    date_str format: YYYY-MM-DD
    Returns price or None if failed.
    """
    cache_key = f"{token}_{date_str}"
    
    # Check cache first
    if cache_key in cache:
        return cache[cache_key]
    
    # Stablecoin handling
    if token in STABLECOINS:
        cache[cache_key] = 1.0
        return 1.0
    
    # Get CoinGecko ID
    cg_id = TOKEN_TO_COINGECKO.get(token)
    if not cg_id:
        return None
    
    # Format date for API (DD-MM-YYYY)
    try:
        d = datetime.strptime(date_str, '%Y-%m-%d')
        api_date = d.strftime('%d-%m-%Y')
    except:
        return None
    
    # API call
    url = f"{COINGECKO_PRO_URL}/coins/{cg_id}/history"
    params = {
        'date': api_date,
        'localization': 'false',
    }
    headers = {
        'x-cg-pro-api-key': COINGECKO_API_KEY,
    }
    
    try:
        response = requests.get(url, params=params, headers=headers, timeout=30)
        response.raise_for_status()
        data = response.json()
        
        if 'market_data' in data and 'current_price' in data['market_data']:
            price = data['market_data']['current_price'].get('usd')
            if price:
                cache[cache_key] = price
                return price
    except Exception as e:
        print(f"    [API ERROR] {token} {date_str}: {e}")
    
    return None


def build_price_table_for_month(month_str, dry_run=False):
    """
    Build complete price table for a month.
    Returns: DataFrame with columns [Date, Asset, Price_USD, Source]
    """
    print(f"\n{'='*60}")
    print(f"  PRICE TABLE: {month_str}")
    print(f"{'='*60}")
    
    # Load all existing caches
    cache = load_existing_caches()
    initial_cache_size = len(cache)
    
    # Scan month for assets and dates
    assets, dates = scan_month_for_assets_and_dates(month_str)
    
    if not assets or not dates:
        print("[ERROR] No assets or dates found!")
        return None
    
    # Remove stablecoins from fetch list (we'll add them with $1)
    non_stable_assets = assets - STABLECOINS
    stable_assets = assets & STABLECOINS
    
    print(f"\n[INFO] Non-stablecoin assets: {sorted(non_stable_assets)}")
    print(f"[INFO] Stablecoin assets: {sorted(stable_assets)}")
    print(f"[INFO] Dates to price: {len(dates)}")
    
    # Calculate total prices needed
    total_needed = len(non_stable_assets) * len(dates)
    print(f"\n[INFO] Total non-stablecoin prices needed: {total_needed}")
    
    # Check what's already cached
    cached_count = 0
    missing = []
    unknown_tokens = set()
    
    for asset in sorted(non_stable_assets):
        for date in sorted(dates):
            key = f"{asset}_{date}"
            if key in cache:
                cached_count += 1
            elif asset in TOKEN_TO_COINGECKO:
                missing.append((asset, date))
            else:
                unknown_tokens.add(asset)
    
    print(f"[CACHE] Already cached: {cached_count}/{total_needed}")
    print(f"[FETCH] Need to fetch: {len(missing)}")
    if unknown_tokens:
        print(f"[WARN] Unknown tokens (no CoinGecko mapping): {sorted(unknown_tokens)}")
    
    if dry_run:
        print("\n[DRY RUN] Would fetch prices for:")
        for asset, date in missing[:20]:
            print(f"    {asset} @ {date}")
        if len(missing) > 20:
            print(f"    ... and {len(missing) - 20} more")
        return None
    
    # Fetch missing prices
    if missing:
        print(f"\n[FETCH] Fetching {len(missing)} prices from CoinGecko Pro...")
        fetch_count = 0
        fail_count = 0
        
        for i, (asset, date) in enumerate(missing):
            price = fetch_price_from_coingecko(asset, date, cache)
            
            if price:
                fetch_count += 1
            else:
                fail_count += 1
            
            # Progress update every 10 fetches
            if (i + 1) % 10 == 0:
                print(f"    Progress: {i+1}/{len(missing)} ({fetch_count} success, {fail_count} failed)")
                # Save cache every 50 fetches for safety
                if (i + 1) % 50 == 0:
                    save_master_cache(cache)
            
            # Rate limiting
            time.sleep(RATE_LIMIT_DELAY)
        
        print(f"\n[FETCH] Complete: {fetch_count} fetched, {fail_count} failed")
        
        # Save final cache
        save_master_cache(cache)
    
    # Build output DataFrame
    rows = []
    
    # Add non-stablecoin prices
    for asset in sorted(non_stable_assets):
        for date in sorted(dates):
            key = f"{asset}_{date}"
            price = cache.get(key, 0)
            source = 'cached' if key in cache and price > 0 else 'unknown'
            rows.append({
                'Date': date,
                'Asset': asset,
                'Price_USD': price,
                'Source': source
            })
    
    # Add stablecoin prices (always $1)
    for asset in sorted(stable_assets):
        for date in sorted(dates):
            rows.append({
                'Date': date,
                'Asset': asset,
                'Price_USD': 1.0,
                'Source': 'stablecoin'
            })
    
    # Add unknown tokens with $0
    for asset in sorted(unknown_tokens):
        for date in sorted(dates):
            rows.append({
                'Date': date,
                'Asset': asset,
                'Price_USD': 0,
                'Source': 'unknown'
            })
    
    df = pd.DataFrame(rows)
    
    # Summary stats
    total_prices = len(df)
    priced = len(df[df['Price_USD'] > 0])
    unpriced = len(df[df['Price_USD'] == 0])
    
    print(f"\n[SUMMARY] Price Table for {month_str}:")
    print(f"  Total prices: {total_prices}")
    print(f"  Priced (>$0): {priced} ({100*priced/total_prices:.1f}%)")
    print(f"  Unpriced (=$0): {unpriced}")
    
    if unpriced > 0:
        unpriced_assets = df[df['Price_USD'] == 0]['Asset'].unique()
        print(f"  Unpriced assets: {list(unpriced_assets)}")
    
    return df


def save_prices_to_month_folder(df, month_str):
    """Save prices.csv to the month's Raw Files folder on G: Drive."""
    folder_path = get_month_folder_path(month_str)
    output_path = folder_path / "prices.csv"
    
    df.to_csv(output_path, index=False)
    print(f"\n[SAVED] {output_path}")
    print(f"        {len(df)} rows, {len(df['Asset'].unique())} assets, {len(df['Date'].unique())} dates")


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description='Build price table for a month')
    parser.add_argument('--month', required=True, help='Month in YYYY-MM format (e.g., 2025-01)')
    parser.add_argument('--dry-run', action='store_true', help='Preview only, no fetching')
    args = parser.parse_args()
    
    # Validate month format
    try:
        datetime.strptime(args.month, '%Y-%m')
    except:
        print(f"[ERROR] Invalid month format: {args.month}. Use YYYY-MM.")
        sys.exit(1)
    
    # Build price table
    df = build_price_table_for_month(args.month, dry_run=args.dry_run)
    
    if df is not None and not args.dry_run:
        save_prices_to_month_folder(df, args.month)
        print("\n[DONE] Price table complete!")


if __name__ == "__main__":
    main()
