"""
Binance API Investigation Script
================================
Tests API connectivity and investigates available data for internal transfers
and realized P&L that might explain our quantity walk variances.
"""

import json
import time
import hmac
import hashlib
import requests
from pathlib import Path
from datetime import datetime, timedelta
from urllib.parse import urlencode

# Load API config
CONFIG_PATH = Path(__file__).parent.parent / "config" / "api_config.json"
with open(CONFIG_PATH, 'r') as f:
    API_CONFIG = json.load(f)['binance']

API_KEY = API_CONFIG['api_key']
API_SECRET = API_CONFIG['api_secret']
BASE_URL = API_CONFIG['base_url']
FUTURES_URL = API_CONFIG['futures_url']

# Proxy configuration (to bypass geo-restrictions)
PROXY_CONFIG = {
    'http': 'http://xbto:g3ddz40dsqFed8-5FFEEaEZdd8-444@proxy-http-bm.xbplatform.com:3128',
    'https': 'http://xbto:g3ddz40dsqFed8-5FFEEaEZdd8-444@proxy-http-bm.xbplatform.com:3128'
}

def get_signature(params):
    """Generate HMAC SHA256 signature."""
    query_string = urlencode(params)
    signature = hmac.new(
        API_SECRET.encode('utf-8'),
        query_string.encode('utf-8'),
        hashlib.sha256
    ).hexdigest()
    return signature

def api_request(endpoint, params=None, base_url=None, signed=True):
    """Make authenticated API request via proxy."""
    if base_url is None:
        base_url = BASE_URL
    
    if params is None:
        params = {}
    
    if signed:
        params['timestamp'] = int(time.time() * 1000)
        params['signature'] = get_signature(params)
    
    headers = {'X-MBX-APIKEY': API_KEY}
    url = f"{base_url}{endpoint}"
    
    try:
        response = requests.get(url, params=params, headers=headers, timeout=30, proxies=PROXY_CONFIG)
        return response.json(), response.status_code
    except Exception as e:
        return {'error': str(e)}, 500

def test_connection():
    """Test basic API connectivity."""
    print("=" * 70)
    print("  BINANCE API CONNECTION TEST")
    print("=" * 70)
    
    # Test 1: Server time (no auth needed)
    print("\n[TEST 1] Server Time (no auth)...")
    data, status = api_request('/api/v3/time', signed=False)
    if status == 200:
        server_time = datetime.fromtimestamp(data['serverTime'] / 1000)
        print(f"  [OK] Server time: {server_time}")
    else:
        print(f"  [FAIL] {data}")
        return False
    
    # Test 2: Account info (requires auth)
    print("\n[TEST 2] Account Info (auth required)...")
    data, status = api_request('/api/v3/account')
    if status == 200:
        print(f"  [OK] Account accessible")
        print(f"  Can Trade: {data.get('canTrade')}")
        print(f"  Can Withdraw: {data.get('canWithdraw')}")
        print(f"  Can Deposit: {data.get('canDeposit')}")
        # Count non-zero balances
        non_zero = [b for b in data.get('balances', []) if float(b['free']) > 0 or float(b['locked']) > 0]
        print(f"  Non-zero balances: {len(non_zero)} assets")
    else:
        print(f"  [FAIL] Status {status}: {data}")
        return False
    
    return True

def check_available_endpoints():
    """Check which endpoints are accessible with our API key."""
    print("\n" + "=" * 70)
    print("  CHECKING AVAILABLE ENDPOINTS")
    print("=" * 70)
    
    endpoints_to_check = [
        # Universal Transfer
        ('/sapi/v1/asset/transfer', 'Universal Transfer History'),
        # Sub-account
        ('/sapi/v1/sub-account/list', 'Sub-Account List'),
        ('/sapi/v1/sub-account/transfer/subUserHistory', 'Sub-Account Transfer History'),
        # Margin
        ('/sapi/v1/margin/transfer', 'Margin Transfer History'),
        ('/sapi/v1/margin/allAssets', 'Margin All Assets'),
        # Futures
        ('/fapi/v1/income', 'Futures Income History (fapi)'),
        ('/sapi/v1/futures/transfer', 'Futures Transfer History (sapi)'),
        # Capital
        ('/sapi/v1/capital/config/getall', 'Capital Config'),
    ]
    
    results = {}
    for endpoint, name in endpoints_to_check:
        base = FUTURES_URL if endpoint.startswith('/fapi') else BASE_URL
        data, status = api_request(endpoint, base_url=base)
        
        if status == 200:
            status_str = "[OK]"
            if isinstance(data, list):
                status_str += f" ({len(data)} items)"
            elif isinstance(data, dict) and 'rows' in data:
                status_str += f" ({len(data['rows'])} rows)"
        elif status == 400 and 'code' in data:
            # Some endpoints return 400 when no data, but are accessible
            if data.get('code') == -1102:  # Mandatory parameter missing
                status_str = "[OK] (needs params)"
            else:
                status_str = f"[BLOCKED] Code {data.get('code')}: {data.get('msg', '')[:50]}"
        else:
            status_str = f"[BLOCKED] Status {status}"
        
        print(f"  {name:40} {status_str}")
        results[endpoint] = (status, data)
    
    return results

def get_universal_transfers(start_time=None, end_time=None, transfer_type=None):
    """
    Get Universal Transfer History.
    Types: MAIN_UMFUTURE, MAIN_CMFUTURE, MAIN_MARGIN, MAIN_FUNDING, etc.
    Query in 7-day chunks to avoid "range too large" error.
    """
    print("\n" + "=" * 70)
    print("  UNIVERSAL TRANSFER HISTORY (January 2025)")
    print("=" * 70)
    
    # Try different transfer types
    transfer_types = [
        'MAIN_UMFUTURE', 'UMFUTURE_MAIN',
        'MAIN_CMFUTURE', 'CMFUTURE_MAIN', 
        'MAIN_MARGIN', 'MARGIN_MAIN',
        'MAIN_FUNDING', 'FUNDING_MAIN',
        'MARGIN_UMFUTURE', 'UMFUTURE_MARGIN',
        'FUNDING_UMFUTURE', 'UMFUTURE_FUNDING',
    ]
    
    all_transfers = []
    
    # Query in 7-day chunks for January 2025
    jan_start = datetime(2025, 1, 1)
    jan_end = datetime(2025, 2, 1)
    
    for ttype in transfer_types:
        type_transfers = []
        current_start = jan_start
        
        while current_start < jan_end:
            current_end = min(current_start + timedelta(days=7), jan_end)
            
            params = {
                'type': ttype,
                'startTime': int(current_start.timestamp() * 1000),
                'endTime': int(current_end.timestamp() * 1000),
                'size': 100
            }
            
            data, status = api_request('/sapi/v1/asset/transfer', params)
            
            if status == 200 and 'rows' in data and len(data['rows']) > 0:
                type_transfers.extend(data['rows'])
            
            current_start = current_end
            time.sleep(0.2)  # Rate limit
        
        if type_transfers:
            print(f"\n  [{ttype}] Found {len(type_transfers)} transfers:")
            for row in type_transfers[:5]:  # Show first 5
                ts = datetime.fromtimestamp(row['timestamp'] / 1000)
                print(f"    {ts} | {row['asset']} {row['amount']} | Status: {row['status']}")
            if len(type_transfers) > 5:
                print(f"    ... and {len(type_transfers) - 5} more")
            all_transfers.extend(type_transfers)
        else:
            print(f"  [{ttype}] No transfers")
    
    return all_transfers

def get_sub_account_list():
    """Get list of sub-accounts."""
    print("\n" + "=" * 70)
    print("  SUB-ACCOUNT LIST")
    print("=" * 70)
    
    data, status = api_request('/sapi/v1/sub-account/list')
    
    if status == 200 and 'subAccounts' in data:
        print(f"  Found {len(data['subAccounts'])} sub-accounts:")
        for sub in data['subAccounts']:
            print(f"    Email: {sub.get('email', 'N/A')}")
        return data['subAccounts']
    else:
        print(f"  Could not get sub-account list: {data}")
        return []

def get_sub_account_assets():
    """Get assets/balances for all sub-accounts."""
    print("\n" + "=" * 70)
    print("  SUB-ACCOUNT ASSETS (Spot Balances)")
    print("=" * 70)
    
    # Try to get sub-account spot assets
    data, status = api_request('/sapi/v3/sub-account/assets')
    
    if status == 200:
        print(f"  Sub-account assets response: {json.dumps(data, indent=2)[:500]}")
        return data
    else:
        error_msg = data.get('msg', str(data))[:100] if isinstance(data, dict) else str(data)[:100]
        print(f"  Error getting sub-account assets: {error_msg}")
        
    # Try alternate endpoint
    print("\n  Trying /sapi/v1/sub-account/spotSummary...")
    data, status = api_request('/sapi/v1/sub-account/spotSummary')
    if status == 200:
        print(f"  Spot summary: {json.dumps(data, indent=2)[:500]}")
        return data
    else:
        error_msg = data.get('msg', str(data))[:100] if isinstance(data, dict) else str(data)[:100]
        print(f"  Error: {error_msg}")
    
    return None

def get_internal_transfer_history():
    """Get internal transfer history between master and sub-accounts."""
    print("\n" + "=" * 70)
    print("  INTERNAL TRANSFERS (Master <-> Sub-accounts)")
    print("=" * 70)
    
    # Query in 7-day chunks for January 2025
    jan_start = datetime(2025, 1, 1)
    jan_end = datetime(2025, 2, 1)
    
    all_transfers = []
    current_start = jan_start
    
    while current_start < jan_end:
        current_end = min(current_start + timedelta(days=7), jan_end)
        
        params = {
            'startTime': int(current_start.timestamp() * 1000),
            'endTime': int(current_end.timestamp() * 1000),
            'limit': 500
        }
        
        # Try sub-account universal transfer
        data, status = api_request('/sapi/v1/sub-account/universalTransfer', params)
        
        if status == 200 and isinstance(data, list) and len(data) > 0:
            all_transfers.extend(data)
        elif status == 200 and 'result' in data and len(data['result']) > 0:
            all_transfers.extend(data['result'])
        
        current_start = current_end
        time.sleep(0.2)
    
    if all_transfers:
        print(f"  Found {len(all_transfers)} internal transfers:")
        for t in all_transfers[:10]:
            print(f"    {t}")
    else:
        print("  No internal transfers found (or endpoint not accessible)")
    
    return all_transfers

def get_futures_income(start_time=None, end_time=None):
    """Get Futures Income History (includes realized PnL)."""
    print("\n" + "=" * 70)
    print("  FUTURES INCOME HISTORY (Realized PnL)")
    print("=" * 70)
    
    if start_time is None:
        start_time = int(datetime(2025, 1, 1).timestamp() * 1000)
    if end_time is None:
        end_time = int(datetime(2025, 2, 1).timestamp() * 1000)
    
    # Income types: REALIZED_PNL, FUNDING_FEE, COMMISSION, etc.
    income_types = ['REALIZED_PNL', 'FUNDING_FEE', 'COMMISSION', 'TRANSFER']
    
    all_income = []
    
    for itype in income_types:
        params = {
            'incomeType': itype,
            'startTime': start_time,
            'endTime': end_time,
            'limit': 1000
        }
        
        data, status = api_request('/fapi/v1/income', params, base_url=FUTURES_URL)
        
        if status == 200 and isinstance(data, list) and len(data) > 0:
            total = sum(float(d['income']) for d in data)
            print(f"\n  [{itype}] Found {len(data)} entries, Total: {total:.4f}")
            # Show sample
            for row in data[:3]:
                ts = datetime.fromtimestamp(int(row['time']) / 1000)
                print(f"    {ts} | {row['asset']} {float(row['income']):+.4f} | {row.get('symbol', 'N/A')}")
            if len(data) > 3:
                print(f"    ... and {len(data) - 3} more")
            all_income.extend(data)
        elif status == 200:
            print(f"  [{itype}] No data")
        else:
            error_msg = data.get('msg', str(data))[:60] if isinstance(data, dict) else str(data)[:60]
            print(f"  [{itype}] Error: {error_msg}")
    
    return all_income

def main():
    print("\n" + "=" * 70)
    print("  BINANCE API INVESTIGATION")
    print("  Looking for internal transfers and realized PnL")
    print("=" * 70)
    
    # Step 1: Test connection
    if not test_connection():
        print("\n[ABORT] Connection test failed")
        return
    
    # Step 2: Check available endpoints
    check_available_endpoints()
    
    # Step 3: Get sub-account list
    sub_accounts = get_sub_account_list()
    
    # Step 4: Get sub-account assets
    get_sub_account_assets()
    
    # Step 5: Get universal transfers for January 2025 (wallet-to-wallet)
    transfers = get_universal_transfers()
    
    # Step 6: Get internal transfers (master <-> sub-account)
    internal_transfers = get_internal_transfer_history()
    
    # Step 7: Get futures income (realized PnL) - likely blocked without Futures permission
    income = get_futures_income()
    
    # Summary
    print("\n" + "=" * 70)
    print("  SUMMARY")
    print("=" * 70)
    print(f"  Sub-accounts found: {len(sub_accounts)}")
    print(f"  Universal transfers (wallet-to-wallet): {len(transfers)}")
    print(f"  Internal transfers (master<->sub): {len(internal_transfers)}")
    print(f"  Futures income entries: {len(income)}")
    
    if transfers:
        print("\n  [GOOD] Universal Transfer data available - can explain internal wallet movements!")
        # Aggregate by asset
        asset_totals = {}
        for t in transfers:
            asset = t.get('asset', 'UNKNOWN')
            amt = float(t.get('amount', 0))
            asset_totals[asset] = asset_totals.get(asset, 0) + amt
        print("\n  Transfer totals by asset:")
        for asset, total in sorted(asset_totals.items(), key=lambda x: -abs(x[1]))[:10]:
            print(f"    {asset}: {total:,.4f}")
    else:
        print("\n  [WARN] No Universal Transfer data found in January 2025")
    
    if income:
        print("\n  [GOOD] Futures Income data available - can get realized PnL!")
    else:
        print("\n  [WARN] No Futures Income data - need Futures read permission enabled on API key")

if __name__ == "__main__":
    main()
