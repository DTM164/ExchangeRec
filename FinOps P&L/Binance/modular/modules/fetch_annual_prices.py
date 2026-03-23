"""
Annual Price Fetcher - Pull Full Year of Prices
================================================
Fetches all daily prices for Jan 2025 - Jan 2026 in bulk.
One API call per asset fetches ~400 days of prices.
Saves to master cache, then generates monthly price files.

Usage:
    python fetch_annual_prices.py --test          # Test API with one token
    python fetch_annual_prices.py --fetch         # Fetch all missing prices  
    python fetch_annual_prices.py --generate-monthly  # Generate monthly CSVs from cache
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

with open(CONFIG_PATH, 'r') as f:
    CONFIG = json.load(f)

COINGECKO_API_KEY = CONFIG['coingecko']['api_key']
COINGECKO_PRO_URL = CONFIG['coingecko']['pro_url']
TOKEN_TO_COINGECKO = CONFIG['token_to_coingecko']
STABLECOINS = set(CONFIG['stablecoins'])
FRACTIONAL_TOKENS = CONFIG.get('fractional_tokens', {})
NO_PRICE_TOKENS = set(CONFIG.get('no_price_tokens', []))

# Date range for full year
START_DATE = "2024-12-31"  # Include Dec 31 for opening balance
END_DATE = "2026-01-31"    # Include Jan 2026

# Paths
LOCAL_DATA = SCRIPT_DIR.parent / "data"
MASTER_CACHE_PATH = LOCAL_DATA / "master_price_cache.json"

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

# API Settings
API_TIMEOUT = 30  # seconds
API_RETRY_COUNT = 3
API_RETRY_DELAY = 5  # seconds between retries


def load_master_cache():
    """Load master price cache."""
    if MASTER_CACHE_PATH.exists():
        with open(MASTER_CACHE_PATH, 'r') as f:
            return json.load(f)
    return {}


def save_master_cache(cache):
    """Save master price cache."""
    LOCAL_DATA.mkdir(parents=True, exist_ok=True)
    with open(MASTER_CACHE_PATH, 'w') as f:
        json.dump(cache, f, indent=2, sort_keys=True)
    print(f"[CACHE] Saved {len(cache)} entries to master cache")


def load_existing_caches():
    """Load and merge all existing price caches."""
    cache = {}
    
    # Old Binance cache
    old_path = Path(r"C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Binance\data\price_cache.json")
    if old_path.exists():
        with open(old_path, 'r') as f:
            old = json.load(f)
        cg_to_token = {v: k for k, v in TOKEN_TO_COINGECKO.items()}
        for key, price in old.items():
            if price > 0:
                parts = key.rsplit('_', 1)
                if len(parts) == 2:
                    cg_id, date_str = parts
                    token = cg_to_token.get(cg_id)
                    if token:
                        try:
                            d = datetime.strptime(date_str, '%d-%m-%Y')
                            cache[f"{token}_{d.strftime('%Y-%m-%d')}"] = price
                        except:
                            pass
        print(f"[CACHE] Loaded {len(cache)} from old Binance cache")
    
    # Deribit cache (has great BTC/USDC/USDT daily data)
    deribit_path = Path(r"C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Deribit\data\price_cache\Imported_Cached_Price_Data.csv")
    if deribit_path.exists():
        df = pd.read_csv(deribit_path)
        before = len(cache)
        for _, row in df.iterrows():
            if row['PriceUSD'] > 0:
                cache[f"{row['Asset']}_{row['Date']}"] = row['PriceUSD']
        print(f"[CACHE] Added {len(cache) - before} from Deribit cache")
    
    # Master cache
    if MASTER_CACHE_PATH.exists():
        with open(MASTER_CACHE_PATH, 'r') as f:
            master = json.load(f)
        before = len(cache)
        cache.update(master)
        print(f"[CACHE] Added {len(cache) - before} from master cache")
    
    return cache


def test_api():
    """Test CoinGecko API with a simple request."""
    print("\n[TEST] Testing CoinGecko Pro API...")
    
    # Test 1: Simple ping
    try:
        url = f"{COINGECKO_PRO_URL}/ping"
        headers = {'x-cg-pro-api-key': COINGECKO_API_KEY}
        resp = requests.get(url, headers=headers, timeout=10)
        resp.raise_for_status()
        print(f"  [OK] Ping successful: {resp.json()}")
    except Exception as e:
        print(f"  [FAIL] Ping failed: {e}")
        return False
    
    # Test 2: Fetch BTC price for one day
    try:
        url = f"{COINGECKO_PRO_URL}/coins/bitcoin/history"
        params = {'date': '01-01-2025', 'localization': 'false'}
        headers = {'x-cg-pro-api-key': COINGECKO_API_KEY}
        resp = requests.get(url, params=params, headers=headers, timeout=API_TIMEOUT)
        resp.raise_for_status()
        data = resp.json()
        price = data.get('market_data', {}).get('current_price', {}).get('usd')
        print(f"  [OK] BTC on 2025-01-01: ${price:,.2f}")
    except Exception as e:
        print(f"  [FAIL] History fetch failed: {e}")
        return False
    
    # Test 3: Bulk fetch (market_chart/range)
    try:
        url = f"{COINGECKO_PRO_URL}/coins/bitcoin/market_chart/range"
        start_ts = int(datetime(2025, 1, 1).timestamp())
        end_ts = int(datetime(2025, 1, 5).timestamp())
        params = {'vs_currency': 'usd', 'from': start_ts, 'to': end_ts}
        headers = {'x-cg-pro-api-key': COINGECKO_API_KEY}
        resp = requests.get(url, params=params, headers=headers, timeout=API_TIMEOUT)
        resp.raise_for_status()
        data = resp.json()
        num_prices = len(data.get('prices', []))
        print(f"  [OK] Bulk fetch (5 days): got {num_prices} price points")
    except Exception as e:
        print(f"  [FAIL] Bulk fetch failed: {e}")
        return False
    
    print("\n[TEST] All API tests passed!")
    return True


def fetch_annual_prices_for_token(token, cache):
    """
    Fetch full year of daily prices for one token.
    Uses market_chart/range endpoint - ONE call gets ~400 days.
    Returns number of new prices added.
    """
    cg_id = TOKEN_TO_COINGECKO.get(token)
    if not cg_id:
        return 0, "no_mapping"
    
    start_ts = int(datetime.strptime(START_DATE, '%Y-%m-%d').timestamp())
    end_ts = int(datetime.strptime(END_DATE, '%Y-%m-%d').timestamp()) + 86400
    
    url = f"{COINGECKO_PRO_URL}/coins/{cg_id}/market_chart/range"
    params = {'vs_currency': 'usd', 'from': start_ts, 'to': end_ts}
    headers = {'x-cg-pro-api-key': COINGECKO_API_KEY}
    
    for attempt in range(API_RETRY_COUNT):
        try:
            resp = requests.get(url, params=params, headers=headers, timeout=API_TIMEOUT)
            
            if resp.status_code == 429:
                print(f"    [RATE LIMIT] Waiting 60s...")
                time.sleep(60)
                continue
            
            resp.raise_for_status()
            data = resp.json()
            
            if 'prices' not in data:
                return 0, "no_prices_in_response"
            
            new_count = 0
            for ts_ms, price in data['prices']:
                date = datetime.utcfromtimestamp(ts_ms / 1000).strftime('%Y-%m-%d')
                key = f"{token}_{date}"
                if key not in cache and price > 0:
                    cache[key] = price
                    new_count += 1
            
            return new_count, "success"
            
        except requests.exceptions.Timeout:
            print(f"    [TIMEOUT] Attempt {attempt+1}/{API_RETRY_COUNT}")
            if attempt < API_RETRY_COUNT - 1:
                time.sleep(API_RETRY_DELAY)
        except requests.exceptions.RequestException as e:
            print(f"    [ERROR] Attempt {attempt+1}: {e}")
            if attempt < API_RETRY_COUNT - 1:
                time.sleep(API_RETRY_DELAY)
    
    return 0, "failed_after_retries"


def extract_base_asset(symbol):
    """Extract base asset from pair (BTCUSDT -> BTC)."""
    if not symbol:
        return None
    symbol = str(symbol).upper()
    for quote in ['USDT', 'BUSD', 'USDC', 'USD', 'FDUSD', 'TUSD', 'BTC', 'ETH', 'BNB']:
        if symbol.endswith(quote) and len(symbol) > len(quote):
            return symbol[:-len(quote)]
    return symbol


def scan_all_months_for_assets():
    """Scan all 13 months to find all unique assets."""
    print("\n[SCAN] Scanning all months for unique assets...")
    
    all_assets = set()
    
    for month_str, (year, folder_name) in MONTH_FOLDERS.items():
        base = GDRIVE_BASE_2025 if year == '2025' else GDRIVE_BASE_2026
        folder_path = Path(base) / folder_name / "Raw Files"
        
        if not folder_path.exists():
            print(f"  [SKIP] {month_str}: folder not found")
            continue
        
        month_assets = set()
        for csv_file in folder_path.glob("*.csv"):
            try:
                df = pd.read_csv(csv_file, nrows=5000)
                for col in ['Asset', 'Coin', 'Symbol', 'Asset Bought', 'Asset Sold']:
                    if col in df.columns:
                        for val in df[col].dropna().unique():
                            base_asset = extract_base_asset(str(val))
                            if base_asset and len(base_asset) <= 10:
                                month_assets.add(base_asset)
            except:
                pass
        
        all_assets.update(month_assets)
        print(f"  [OK] {month_str}: {len(month_assets)} assets")
    
    print(f"\n[SCAN] Total unique assets: {len(all_assets)}")
    return all_assets


def fetch_all_missing_prices():
    """Fetch annual prices for all assets that need them."""
    print("\n" + "="*60)
    print("  ANNUAL PRICE FETCH")
    print("="*60)
    
    # Load existing cache
    cache = load_existing_caches()
    initial_size = len(cache)
    
    # Get all assets
    all_assets = scan_all_months_for_assets()
    
    # Categorize
    non_stable = all_assets - STABLECOINS
    stable = all_assets & STABLECOINS
    
    # Check which tokens need fetching (don't have full year cached)
    need_fetch = []
    unknown = []
    already_cached = []
    
    # Generate all dates we need
    all_dates = []
    current = datetime.strptime(START_DATE, '%Y-%m-%d')
    end = datetime.strptime(END_DATE, '%Y-%m-%d')
    while current <= end:
        all_dates.append(current.strftime('%Y-%m-%d'))
        current += timedelta(days=1)
    
    print(f"\n[INFO] Date range: {START_DATE} to {END_DATE} ({len(all_dates)} days)")
    print(f"[INFO] Non-stablecoin assets: {len(non_stable)}")
    print(f"[INFO] Stablecoins: {len(stable)}")
    
    for token in sorted(non_stable):
        # Skip tokens we know have no price
        if token in NO_PRICE_TOKENS:
            unknown.append(token)
            continue
        
        # Handle fractional tokens (1000BONK -> BONK)
        if token in FRACTIONAL_TOKENS:
            base_token = FRACTIONAL_TOKENS[token]['base']
            if base_token not in TOKEN_TO_COINGECKO:
                unknown.append(token)
                continue
            # Check if base token prices are cached
            missing = sum(1 for d in all_dates if f"{base_token}_{d}" not in cache)
            if missing > 50:
                need_fetch.append(base_token)  # Fetch base token
            continue  # Will compute fractional from base in generate step
        
        if token not in TOKEN_TO_COINGECKO:
            unknown.append(token)
            continue
        
        # Check how many dates we're missing
        missing = sum(1 for d in all_dates if f"{token}_{d}" not in cache)
        if missing > 50:  # If missing more than 50 days, fetch full year
            need_fetch.append(token)
        else:
            already_cached.append(token)
    
    print(f"\n[CACHE] Already have full year: {len(already_cached)}")
    print(f"[FETCH] Need to fetch: {len(need_fetch)}")
    if unknown:
        print(f"[WARN] No CoinGecko mapping: {unknown}")
    
    # Fetch missing
    if need_fetch:
        print(f"\n[FETCH] Fetching {len(need_fetch)} tokens (bulk annual data)...")
        print(f"        Each call fetches ~400 days of prices.\n")
        
        success = 0
        failed = []
        
        for i, token in enumerate(need_fetch):
            new_prices, status = fetch_annual_prices_for_token(token, cache)
            
            if status == "success":
                success += 1
                print(f"  [{i+1}/{len(need_fetch)}] {token}: +{new_prices} prices")
            else:
                failed.append((token, status))
                print(f"  [{i+1}/{len(need_fetch)}] {token}: FAILED ({status})")
            
            # Save every 10 tokens
            if (i + 1) % 10 == 0:
                save_master_cache(cache)
            
            time.sleep(1.5)  # Rate limit
        
        print(f"\n[FETCH] Complete: {success} success, {len(failed)} failed")
        if failed:
            print(f"[FAILED] {failed}")
        
        save_master_cache(cache)
    
    print(f"\n[SUMMARY] Cache grew from {initial_size} to {len(cache)} entries")
    return cache


def generate_monthly_csvs():
    """Generate prices.csv for each month from master cache."""
    print("\n" + "="*60)
    print("  GENERATE MONTHLY PRICE FILES")
    print("="*60)
    
    cache = load_master_cache()
    if not cache:
        print("[ERROR] No master cache found! Run --fetch first.")
        return
    
    # Get all assets from cache
    all_tokens = set()
    for key in cache.keys():
        token = key.rsplit('_', 1)[0]
        all_tokens.add(token)
    
    # Add stablecoins
    all_tokens.update(STABLECOINS)
    
    # Add fractional tokens
    all_tokens.update(FRACTIONAL_TOKENS.keys())
    
    print(f"[INFO] Found {len(all_tokens)} assets in cache")
    
    for month_str, (year, folder_name) in MONTH_FOLDERS.items():
        base = GDRIVE_BASE_2025 if year == '2025' else GDRIVE_BASE_2026
        month_folder = Path(base) / folder_name
        raw_files_path = month_folder / "Raw Files"
        
        if not month_folder.exists():
            print(f"[SKIP] {month_str}: folder not found")
            continue
        
        # Get dates for this month
        y, m = map(int, month_str.split('-'))
        dates = []
        
        # Add prior month's last day for opening balance
        if m == 1:
            dates.append(f"{y-1}-12-31")
        else:
            prev_month_last = datetime(y, m, 1) - timedelta(days=1)
            dates.append(prev_month_last.strftime('%Y-%m-%d'))
        
        # All days of the month
        start = datetime(y, m, 1)
        if m == 12:
            end = datetime(y, 12, 31)
        else:
            end = datetime(y, m + 1, 1) - timedelta(days=1)
        
        current = start
        while current <= end:
            dates.append(current.strftime('%Y-%m-%d'))
            current += timedelta(days=1)
        
        # Build DataFrame
        rows = []
        for token in sorted(all_tokens):
            for date in dates:
                key = f"{token}_{date}"
                if token in STABLECOINS:
                    price = 1.0
                    source = 'stablecoin'
                elif token in FRACTIONAL_TOKENS:
                    # Use base token price / divisor
                    base_token = FRACTIONAL_TOKENS[token]['base']
                    divisor = FRACTIONAL_TOKENS[token]['divisor']
                    base_key = f"{base_token}_{date}"
                    if base_key in cache:
                        price = cache[base_key] / divisor
                        source = f'fractional({base_token}/{divisor})'
                    else:
                        price = 0
                        source = 'fractional_missing'
                elif token in NO_PRICE_TOKENS:
                    price = 0
                    source = 'no_price_token'
                elif key in cache:
                    price = cache[key]
                    source = 'cached'
                else:
                    price = 0
                    source = 'missing'
                
                rows.append({
                    'Date': date,
                    'Asset': token,
                    'Price_USD': price,
                    'Source': source
                })
        
        df = pd.DataFrame(rows)
        
        # Stats
        priced = len(df[df['Price_USD'] > 0])
        total = len(df)
        
        # Save to monthly folder (not Raw Files)
        output_path = month_folder / "prices.csv"
        df.to_csv(output_path, index=False)
        
        print(f"[OK] {month_str}: {priced}/{total} prices ({100*priced/total:.0f}%) -> {output_path}")


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--test', action='store_true', help='Test API connectivity')
    parser.add_argument('--fetch', action='store_true', help='Fetch all missing annual prices')
    parser.add_argument('--generate-monthly', action='store_true', help='Generate monthly CSVs from cache')
    args = parser.parse_args()
    
    if args.test:
        test_api()
    elif args.fetch:
        fetch_all_missing_prices()
    elif args.generate_monthly:
        generate_monthly_csvs()
    else:
        print("Usage:")
        print("  python fetch_annual_prices.py --test            # Test API")
        print("  python fetch_annual_prices.py --fetch           # Fetch missing prices")
        print("  python fetch_annual_prices.py --generate-monthly  # Generate monthly CSVs")


if __name__ == "__main__":
    main()
