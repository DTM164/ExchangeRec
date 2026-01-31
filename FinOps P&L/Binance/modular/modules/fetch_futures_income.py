"""
Fetch Futures Income History from Binance API
This includes Realized PnL, Funding Fees, Commissions, etc.
"""
import json
import time
import hmac
import hashlib
import requests
from pathlib import Path
from datetime import datetime, timedelta
from urllib.parse import urlencode

# Load config
CONFIG_PATH = Path(__file__).parent.parent / "config" / "api_config.json"
with open(CONFIG_PATH, 'r') as f:
    cfg = json.load(f)

API_KEY = cfg['binance']['api_key']
API_SECRET = cfg['binance']['api_secret']
PROXY = cfg['proxy']

FUTURES_URL = "https://fapi.binance.com"

def sign(params):
    query = urlencode(params)
    sig = hmac.new(API_SECRET.encode(), query.encode(), hashlib.sha256).hexdigest()
    return query + '&signature=' + sig

def fetch_futures_income(income_type=None, start_time=None, end_time=None, limit=1000):
    """
    Fetch futures income history.
    income_type: TRANSFER, WELCOME_BONUS, REALIZED_PNL, FUNDING_FEE, COMMISSION, etc.
    """
    params = {
        'timestamp': int(time.time() * 1000),
        'limit': limit
    }
    
    if income_type:
        params['incomeType'] = income_type
    if start_time:
        params['startTime'] = int(start_time.timestamp() * 1000)
    if end_time:
        params['endTime'] = int(end_time.timestamp() * 1000)
    
    url = f"{FUTURES_URL}/fapi/v1/income?" + sign(params)
    headers = {'X-MBX-APIKEY': API_KEY}
    
    resp = requests.get(url, headers=headers, proxies=PROXY, timeout=30)
    
    if resp.status_code != 200:
        print(f"[ERROR] Status {resp.status_code}: {resp.text}")
        return []
    
    return resp.json()

def main():
    print("="*70)
    print("  FUTURES INCOME HISTORY")
    print("="*70)
    
    # First, fetch recent data (no date filter) to see what's there
    print("\n[1] Fetching recent futures income (all types)...")
    data = fetch_futures_income(limit=100)
    
    if not data:
        print("  No data found")
        return
    
    print(f"  Found {len(data)} entries")
    
    # Show date range
    if data:
        timestamps = [int(d.get('time', 0)) for d in data]
        min_ts = min(timestamps)
        max_ts = max(timestamps)
        min_date = datetime.fromtimestamp(min_ts / 1000)
        max_date = datetime.fromtimestamp(max_ts / 1000)
        print(f"  Date range: {min_date.strftime('%Y-%m-%d')} to {max_date.strftime('%Y-%m-%d')}")
    
    # Count by type
    types = {}
    for item in data:
        t = item.get('incomeType', 'UNKNOWN')
        types[t] = types.get(t, 0) + 1
    
    print("\n  By Income Type:")
    for t, c in sorted(types.items(), key=lambda x: -x[1]):
        print(f"    {t}: {c}")
    
    # Show sample entries
    print("\n  Sample entries (first 10):")
    for item in data[:10]:
        ts = int(item.get('time', 0))
        dt = datetime.fromtimestamp(ts / 1000).strftime('%Y-%m-%d %H:%M')
        itype = item.get('incomeType', 'N/A')
        asset = item.get('asset', 'N/A')
        income = item.get('income', 'N/A')
        symbol = item.get('symbol', 'N/A')
        print(f"    {dt} | {itype:15} | {symbol:12} | {asset:5} | {income}")
    
    # Now fetch January 2025 specifically
    print("\n" + "="*70)
    print("[2] Fetching January 2025 futures income...")
    start = datetime(2025, 1, 1)
    end = datetime(2025, 1, 31, 23, 59, 59)
    
    jan_data = fetch_futures_income(start_time=start, end_time=end, limit=1000)
    
    if not jan_data:
        print("  No data found for January 2025")
    else:
        print(f"  Found {len(jan_data)} entries")
        
        # Count by type
        jan_types = {}
        for item in jan_data:
            t = item.get('incomeType', 'UNKNOWN')
            jan_types[t] = jan_types.get(t, 0) + 1
        
        print("\n  By Income Type:")
        for t, c in sorted(jan_types.items(), key=lambda x: -x[1]):
            print(f"    {t}: {c}")
        
        # Calculate totals by asset
        print("\n  Total by Asset (REALIZED_PNL only):")
        pnl_by_asset = {}
        for item in jan_data:
            if item.get('incomeType') == 'REALIZED_PNL':
                asset = item.get('asset', 'UNKNOWN')
                income = float(item.get('income', 0))
                pnl_by_asset[asset] = pnl_by_asset.get(asset, 0) + income
        
        for asset, total in sorted(pnl_by_asset.items()):
            print(f"    {asset}: {total:,.4f}")

if __name__ == "__main__":
    main()
