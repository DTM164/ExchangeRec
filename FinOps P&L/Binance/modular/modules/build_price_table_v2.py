"""
Price Table Module v2 - Simplified
==================================
Instead of scanning files for specific dates, just fetch ALL days in the month.
Uses CoinGecko's /market_chart/range endpoint for bulk fetches (1 call per asset).

Usage:
    python build_price_table_v2.py --month 2025-01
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

# Token mappings
TOKEN_TO_COINGECKO = CONFIG['token_to_coingecko']
STABLECOINS = set(CONFIG['stablecoins'])

# Paths
GDRIVE_BASE_2025 = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025"
GDRIVE_BASE_2026 = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2026\2026 - PNL"

LOCAL_DATA = SCRIPT_DIR.parent / "data"
MASTER_CACHE_PATH = LOCAL_DATA / "master_price_cache.json"

MONTH_FOLDER_MAP = {
    '2025-01': '01. January', '2025-02': '02. February', '2025-03': '03. March',
    '2025-04': '04. April', '2025-05': '05. May', '2025-06': '06. June',
    '2025-07': '07. July', '2025-08': '08. August', '2025-09': '09. September',
    '2025-10': '10. October', '2025-11': '11. November', '2025-12': '12. December',
    '2026-01': '01. January',
    '2026-02': '02. February',
}


def load_master_cache():
    """Load master cache."""
    if MASTER_CACHE_PATH.exists():
        with open(MASTER_CACHE_PATH, 'r') as f:
            return json.load(f)
    return {}


def save_master_cache(cache):
    """Save master cache."""
    LOCAL_DATA.mkdir(parents=True, exist_ok=True)
    with open(MASTER_CACHE_PATH, 'w') as f:
        json.dump(cache, f, indent=2, sort_keys=True)
    print(f"[CACHE] Saved {len(cache)} entries")


def load_existing_caches():
    """Load and merge all existing caches."""
    cache = {}
    
    # Load from old price_cache.json
    old_cache_path = Path(r"C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Binance\data\price_cache.json")
    if old_cache_path.exists():
        with open(old_cache_path, 'r') as f:
            old_cache = json.load(f)
        coingecko_to_token = {v: k for k, v in TOKEN_TO_COINGECKO.items()}
        for key, price in old_cache.items():
            if price > 0:
                parts = key.rsplit('_', 1)
                if len(parts) == 2:
                    cg_id, date_str = parts
                    token = coingecko_to_token.get(cg_id)
                    if token:
                        try:
                            d = datetime.strptime(date_str, '%d-%m-%Y')
                            cache[f"{token}_{d.strftime('%Y-%m-%d')}"] = price
                        except:
                            pass
        print(f"[CACHE] Loaded {len(cache)} from price_cache.json")
    
    # Load from Deribit cache (excellent daily BTC data)
    deribit_path = Path(r"C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Deribit\data\price_cache\Imported_Cached_Price_Data.csv")
    if deribit_path.exists():
        df = pd.read_csv(deribit_path)
        before = len(cache)
        for _, row in df.iterrows():
            if row['PriceUSD'] > 0:
                cache[f"{row['Asset']}_{row['Date']}"] = row['PriceUSD']
        print(f"[CACHE] Added {len(cache) - before} from Deribit cache")
    
    # Load master cache
    if MASTER_CACHE_PATH.exists():
        with open(MASTER_CACHE_PATH, 'r') as f:
            master = json.load(f)
        before = len(cache)
        cache.update(master)
        print(f"[CACHE] Added {len(cache) - before} from master cache")
    
    return cache


def get_month_dates(month_str):
    """Get all dates in a month plus Dec 31 of prior year if January."""
    year, month = map(int, month_str.split('-'))
    
    # First day of month
    start = datetime(year, month, 1)
    
    # Last day of month
    if month == 12:
        end = datetime(year, 12, 31)
    else:
        end = datetime(year, month + 1, 1) - timedelta(days=1)
    
    dates = []
    
    # Add Dec 31 of prior year if January (for opening balance)
    if month == 1:
        dates.append(datetime(year - 1, 12, 31).strftime('%Y-%m-%d'))
    
    # Add all days of the month
    current = start
    while current <= end:
        dates.append(current.strftime('%Y-%m-%d'))
        current += timedelta(days=1)
    
    return dates


def get_month_folder_path(month_str):
    """Get G: Drive path for month."""
    year = month_str.split('-')[0]
    folder_name = MONTH_FOLDER_MAP.get(month_str)
    if not folder_name:
        raise ValueError(f"Unknown month: {month_str}")
    
    base = GDRIVE_BASE_2025 if year == '2025' else GDRIVE_BASE_2026
    return Path(base) / folder_name / "Raw Files"


def extract_base_asset(symbol):
    """Extract base asset from trading pair (BTCUSDT -> BTC)."""
    if not symbol:
        return None
    symbol = str(symbol).upper()
    quotes = ['USDT', 'BUSD', 'USDC', 'USD', 'BTC', 'ETH', 'BNB', 'FDUSD', 'TUSD']
    for quote in quotes:
        if symbol.endswith(quote) and len(symbol) > len(quote):
            return symbol[:-len(quote)]
    return symbol


def scan_for_assets(month_str):
    """Quick scan to find unique assets in the month's data."""
    folder_path = get_month_folder_path(month_str)
    assets = set()
    
    print(f"\n[SCAN] Scanning {folder_path} for assets...")
    
    for csv_file in folder_path.glob("*.csv"):
        try:
            df = pd.read_csv(csv_file, nrows=5000)  # First 5000 rows is enough
            
            # Check common asset columns
            for col in ['Asset', 'Coin', 'Symbol', 'Asset Bought', 'Asset Sold']:
                if col in df.columns:
                    for val in df[col].dropna().unique():
                        base = extract_base_asset(str(val))
                        if base and len(base) <= 10:
                            assets.add(base)
        except:
            pass
    
    print(f"[SCAN] Found {len(assets)} unique assets")
    return assets


def fetch_daily_prices_bulk(token, start_date, end_date, cache):
    """
    Fetch daily prices for a date range using /market_chart/range endpoint.
    ONE API call fetches ALL days for one token!
    Returns number of new prices added.
    """
    cg_id = TOKEN_TO_COINGECKO.get(token)
    if not cg_id:
        return 0
    
    # Convert dates to Unix timestamps
    start_ts = int(datetime.strptime(start_date, '%Y-%m-%d').timestamp())
    end_ts = int(datetime.strptime(end_date, '%Y-%m-%d').timestamp()) + 86400  # Include end day
    
    url = f"{COINGECKO_PRO_URL}/coins/{cg_id}/market_chart/range"
    params = {
        'vs_currency': 'usd',
        'from': start_ts,
        'to': end_ts,
    }
    headers = {'x-cg-pro-api-key': COINGECKO_API_KEY}
    
    try:
        response = requests.get(url, params=params, headers=headers, timeout=30)
        response.raise_for_status()
        data = response.json()
        
        if 'prices' not in data:
            return 0
        
        # Parse prices - data comes as [[timestamp_ms, price], ...]
        new_count = 0
        for ts_ms, price in data['prices']:
            date = datetime.utcfromtimestamp(ts_ms / 1000).strftime('%Y-%m-%d')
            key = f"{token}_{date}"
            if key not in cache and price > 0:
                cache[key] = price
                new_count += 1
        
        return new_count
        
    except Exception as e:
        print(f"    [ERROR] {token}: {e}")
        return 0


def build_price_table(month_str):
    """Build complete price table for a month."""
    print(f"\n{'='*60}")
    print(f"  PRICE TABLE v2: {month_str}")
    print(f"{'='*60}")
    
    # Load caches
    cache = load_existing_caches()
    
    # Get all dates for the month
    dates = get_month_dates(month_str)
    print(f"\n[INFO] {len(dates)} dates to price ({dates[0]} to {dates[-1]})")
    
    # Scan for assets
    assets = scan_for_assets(month_str)
    
    # Separate stablecoins
    non_stable = assets - STABLECOINS
    stable = assets & STABLECOINS
    unknown = set()
    
    print(f"[INFO] {len(non_stable)} non-stablecoin assets")
    print(f"[INFO] {len(stable)} stablecoins (default $1)")
    
    # Check what we already have cached
    need_fetch = []
    for token in sorted(non_stable):
        if token not in TOKEN_TO_COINGECKO:
            unknown.add(token)
            continue
        
        # Check if we have ALL dates for this token
        missing_dates = [d for d in dates if f"{token}_{d}" not in cache]
        if missing_dates:
            need_fetch.append(token)
    
    print(f"\n[CACHE] Tokens fully cached: {len(non_stable) - len(need_fetch) - len(unknown)}")
    print(f"[FETCH] Tokens needing fetch: {len(need_fetch)}")
    if unknown:
        print(f"[WARN] Unknown tokens (no mapping): {sorted(unknown)}")
    
    # Fetch missing prices - ONE API call per token!
    if need_fetch:
        print(f"\n[FETCH] Fetching {len(need_fetch)} tokens (bulk daily prices)...")
        start_date = dates[0]
        end_date = dates[-1]
        
        for i, token in enumerate(need_fetch):
            new_prices = fetch_daily_prices_bulk(token, start_date, end_date, cache)
            print(f"    [{i+1}/{len(need_fetch)}] {token}: +{new_prices} prices")
            time.sleep(1.0)  # Rate limit between tokens
        
        save_master_cache(cache)
    
    # Build output DataFrame
    rows = []
    
    # Non-stablecoins
    for token in sorted(non_stable):
        for date in dates:
            key = f"{token}_{date}"
            price = cache.get(key, 0)
            source = 'cached' if price > 0 else 'unknown'
            rows.append({'Date': date, 'Asset': token, 'Price_USD': price, 'Source': source})
    
    # Stablecoins
    for token in sorted(stable):
        for date in dates:
            rows.append({'Date': date, 'Asset': token, 'Price_USD': 1.0, 'Source': 'stablecoin'})
    
    # Unknown tokens
    for token in sorted(unknown):
        for date in dates:
            rows.append({'Date': date, 'Asset': token, 'Price_USD': 0, 'Source': 'unknown'})
    
    df = pd.DataFrame(rows)
    
    # Summary
    total = len(df)
    priced = len(df[df['Price_USD'] > 0])
    unpriced = len(df[df['Price_USD'] == 0])
    
    print(f"\n[SUMMARY]")
    print(f"  Total: {total} price points")
    print(f"  Priced: {priced} ({100*priced/total:.1f}%)")
    print(f"  Unpriced: {unpriced}")
    
    if unpriced > 0:
        unpriced_assets = df[df['Price_USD'] == 0]['Asset'].unique()
        print(f"  Unpriced assets: {list(unpriced_assets)}")
    
    return df


def save_prices(df, month_str):
    """Save prices.csv to month folder."""
    folder_path = get_month_folder_path(month_str)
    output_path = folder_path / "prices.csv"
    df.to_csv(output_path, index=False)
    print(f"\n[SAVED] {output_path}")


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--month', required=True, help='YYYY-MM format')
    args = parser.parse_args()
    
    df = build_price_table(args.month)
    if df is not None:
        save_prices(df, args.month)
        print("\n[DONE] Price table complete!")


if __name__ == "__main__":
    main()
