"""
Fetch Internal Wallet Transfers from Binance API
These are transfers between wallet types (Spot <-> Margin, Spot <-> Futures, etc.)
that are NOT captured in the standard export files.
"""
import json
import time
import hmac
import hashlib
from datetime import datetime, timedelta
from pathlib import Path
import requests
import pandas as pd

# --- Configuration ---
CONFIG_PATH = Path(__file__).resolve().parents[1] / "config" / "api_config.json"
MAIN_CONFIG_PATH = Path(__file__).resolve().parents[1] / "config" / "config.json"

with open(CONFIG_PATH, 'r') as f:
    api_config = json.load(f)

with open(MAIN_CONFIG_PATH, 'r') as f:
    main_config = json.load(f)

API_KEY = api_config["binance"]["api_key"]
API_SECRET = api_config["binance"]["api_secret"]
PROXY = api_config.get("proxy", {})
ACCOUNT_MAPPING = main_config["account_mapping"]

BASE_URL = "https://api.binance.com"

# Transfer types we want to fetch
# See: https://binance-docs.github.io/apidocs/spot/en/#user-universal-transfer-user_data
TRANSFER_TYPES = [
    "MAIN_MARGIN",      # Spot -> Cross Margin
    "MARGIN_MAIN",      # Cross Margin -> Spot
    "MAIN_UMFUTURE",    # Spot -> UM Futures
    "UMFUTURE_MAIN",    # UM Futures -> Spot
    "MAIN_CMFUTURE",    # Spot -> CM Futures
    "CMFUTURE_MAIN",    # CM Futures -> Spot
    "MARGIN_UMFUTURE",  # Cross Margin -> UM Futures
    "UMFUTURE_MARGIN",  # UM Futures -> Cross Margin
    "MAIN_FUNDING",     # Spot -> Funding
    "FUNDING_MAIN",     # Funding -> Spot
    "FUNDING_UMFUTURE", # Funding -> UM Futures
    "UMFUTURE_FUNDING", # UM Futures -> Funding
]


def sign_request(params):
    """Create HMAC SHA256 signature for Binance API."""
    query_string = "&".join([f"{k}={v}" for k, v in params.items()])
    signature = hmac.new(
        API_SECRET.encode('utf-8'),
        query_string.encode('utf-8'),
        hashlib.sha256
    ).hexdigest()
    return signature


def make_request(endpoint, params):
    """Make authenticated request to Binance API."""
    params['timestamp'] = int(time.time() * 1000)
    params['signature'] = sign_request(params)
    
    headers = {'X-MBX-APIKEY': API_KEY}
    url = f"{BASE_URL}{endpoint}"
    
    try:
        response = requests.get(
            url,
            params=params,
            headers=headers,
            proxies=PROXY,
            timeout=30
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"[ERROR] API request failed: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"[ERROR] Response: {e.response.text}")
        return None


def fetch_universal_transfers(transfer_type, start_time, end_time):
    """Fetch universal transfers for a specific type and time range."""
    all_transfers = []
    current_page = 1
    
    while True:
        params = {
            'type': transfer_type,
            'startTime': start_time,
            'endTime': end_time,
            'current': current_page,
            'size': 100,  # Max per page
            'recvWindow': 60000
        }
        
        result = make_request('/sapi/v1/asset/transfer', params)
        
        if result is None:
            break
            
        rows = result.get('rows', [])
        if not rows:
            break
            
        all_transfers.extend(rows)
        print(f"  [OK] {transfer_type}: Page {current_page}, got {len(rows)} transfers")
        
        # Check if more pages
        total = result.get('total', 0)
        if len(all_transfers) >= total:
            break
            
        current_page += 1
        time.sleep(0.5)  # Rate limit
    
    return all_transfers


def fetch_all_internal_transfers(month_str):
    """Fetch all internal wallet transfers for a given month."""
    print(f"\n{'='*80}")
    print(f"  FETCH INTERNAL WALLET TRANSFERS: {month_str}")
    print(f"{'='*80}")
    
    # Parse month
    year, month = map(int, month_str.split('-'))
    start_date = datetime(year, month, 1)
    end_date = (start_date + timedelta(days=31)).replace(day=1) - timedelta(days=1)
    
    print(f"[INFO] Date range: {start_date.date()} to {end_date.date()}")
    print(f"[INFO] Fetching {len(TRANSFER_TYPES)} transfer types...")
    print(f"[INFO] Using 7-day chunks to avoid API limits...")
    
    all_transfers = []
    
    for transfer_type in TRANSFER_TYPES:
        print(f"\n[FETCH] {transfer_type}...")
        type_transfers = []
        
        # Query in 7-day chunks (Binance API limit)
        chunk_start = start_date
        while chunk_start <= end_date:
            chunk_end = min(chunk_start + timedelta(days=6), end_date)
            
            start_ms = int(chunk_start.timestamp() * 1000)
            end_ms = int((chunk_end + timedelta(days=1)).timestamp() * 1000) - 1
            
            transfers = fetch_universal_transfers(transfer_type, start_ms, end_ms)
            
            for t in transfers:
                t['transferType'] = transfer_type
                type_transfers.append(t)
            
            chunk_start = chunk_end + timedelta(days=1)
            time.sleep(0.3)  # Rate limit between chunks
        
        all_transfers.extend(type_transfers)
        
        if type_transfers:
            print(f"  [OK] Found {len(type_transfers)} transfers")
        else:
            print(f"  [OK] No transfers found")
        
        time.sleep(0.5)  # Rate limit between types
    
    print(f"\n[SUMMARY] Total internal transfers found: {len(all_transfers)}")
    
    if all_transfers:
        df = pd.DataFrame(all_transfers)
        
        # Convert timestamp to datetime
        if 'timestamp' in df.columns:
            df['datetime'] = pd.to_datetime(df['timestamp'], unit='ms')
        
        # Show sample
        print("\n[SAMPLE] First 10 transfers:")
        if 'datetime' in df.columns:
            print(df[['datetime', 'asset', 'amount', 'transferType']].head(10).to_string())
        else:
            print(df.head(10).to_string())
        
        # Save to file
        output_path = Path(__file__).parent.parent / "data" / f"internal_transfers_{month_str}.csv"
        output_path.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(output_path, index=False)
        print(f"\n[OUTPUT] Saved to: {output_path}")
        
        return df
    
    return pd.DataFrame()


def test_api_connection():
    """Test API connection and permissions."""
    print("\n" + "="*80)
    print("  TESTING BINANCE API CONNECTION")
    print("="*80)
    
    print(f"[INFO] Using proxy: {bool(PROXY)}")
    
    # Test 1: Account info
    print("\n[TEST 1] Fetching account info...")
    params = {'recvWindow': 60000}
    result = make_request('/api/v3/account', params)
    
    if result:
        print(f"  [OK] Account accessible")
        print(f"  [OK] Can trade: {result.get('canTrade')}")
        print(f"  [OK] Can withdraw: {result.get('canWithdraw')}")
        print(f"  [OK] Can deposit: {result.get('canDeposit')}")
        
        # Show non-zero balances
        balances = [b for b in result.get('balances', []) if float(b['free']) > 0 or float(b['locked']) > 0]
        print(f"  [OK] Non-zero balances: {len(balances)}")
        return True
    else:
        print("  [FAIL] Could not access account")
        return False


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Fetch internal wallet transfers from Binance API")
    parser.add_argument("--test", action="store_true", help="Test API connection only")
    parser.add_argument("--month", default="2025-01", help="Month in YYYY-MM format")
    args = parser.parse_args()
    
    if args.test:
        test_api_connection()
    else:
        # First test connection
        if test_api_connection():
            # Then fetch transfers
            fetch_all_internal_transfers(args.month)
        else:
            print("\n[ERROR] API connection test failed. Cannot proceed.")
