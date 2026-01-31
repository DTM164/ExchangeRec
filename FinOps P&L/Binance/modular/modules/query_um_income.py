"""
Query Binance UM Futures Income History
Includes: REALIZED_PNL, FUNDING_FEE, COMMISSION, TRANSFER, etc.
"""

import requests
import hmac
import hashlib
import time
import json
import pandas as pd
from datetime import datetime, timedelta
from pathlib import Path

# Load API config
config_path = Path(__file__).resolve().parents[1] / "config" / "api_config.json"
with open(config_path, 'r') as f:
    api_config = json.load(f)

def _pick_credentials():
    """
    Prefer the generic read-only key under `binance` for futures endpoints.
    Fallback to `binance_main` if needed.
    """
    if "binance" in api_config and api_config["binance"].get("api_key") and api_config["binance"].get("api_secret"):
        return api_config["binance"]["api_key"], api_config["binance"]["api_secret"]
    return api_config["binance_main"]["api_key"], api_config["binance_main"]["api_secret"]


API_KEY, API_SECRET = _pick_credentials()
PROXY = api_config.get("proxy", {})

# Load account mapping
main_config_path = Path(__file__).resolve().parents[1] / "config" / "config.json"
with open(main_config_path, 'r') as f:
    main_config = json.load(f)
ACCOUNT_MAPPING = main_config["account_mapping"]


def get_signature(query_string, secret):
    """Generate HMAC SHA256 signature."""
    return hmac.new(secret.encode('utf-8'), query_string.encode('utf-8'), hashlib.sha256).hexdigest()


def query_um_income(start_time, end_time, income_type=None, limit=1000):
    """
    Query UM Futures income history.
    
    Income types:
    - REALIZED_PNL: Realized profit/loss from closed positions
    - FUNDING_FEE: Funding fee payments
    - COMMISSION: Trading commission
    - TRANSFER: Transfers between wallets
    - WELCOME_BONUS: Welcome bonus
    - REFERRAL_KICKBACK: Referral rewards
    - etc.
    """
    base_url = "https://fapi.binance.com"
    endpoint = "/fapi/v1/income"
    
    timestamp = int(time.time() * 1000)
    
    params = {
        "startTime": start_time,
        "endTime": end_time,
        "limit": limit,
        "timestamp": timestamp
    }
    
    if income_type:
        params["incomeType"] = income_type
    
    query_string = "&".join([f"{k}={v}" for k, v in params.items()])
    signature = get_signature(query_string, API_SECRET)
    query_string += f"&signature={signature}"
    
    url = f"{base_url}{endpoint}?{query_string}"
    
    headers = {
        "X-MBX-APIKEY": API_KEY
    }
    
    proxies = None
    if PROXY:
        proxies = {"http": PROXY.get("http"), "https": PROXY.get("https")}
    
    try:
        response = requests.get(url, headers=headers, proxies=proxies, timeout=30)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"[ERROR] API request failed: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"Response: {e.response.text}")
        return None


def query_all_income_for_month(month_str):
    """
    Query all income types for a month.
    Returns DataFrame with all income records.
    """
    year, month = map(int, month_str.split('-'))
    
    # Start and end timestamps (in milliseconds)
    start_date = datetime(year, month, 1)
    if month == 12:
        end_date = datetime(year + 1, 1, 1) - timedelta(milliseconds=1)
    else:
        end_date = datetime(year, month + 1, 1) - timedelta(milliseconds=1)
    
    start_ms = int(start_date.timestamp() * 1000)
    end_ms = int(end_date.timestamp() * 1000)
    
    print(f"[QUERY] UM Income for {month_str}")
    print(f"  Start: {start_date} ({start_ms})")
    print(f"  End: {end_date} ({end_ms})")
    
    # Query all income types
    all_records = []
    income_types = [None]  # None = all types
    
    for income_type in income_types:
        type_name = income_type or "ALL"
        print(f"\n  Querying: {type_name}")
        
        # Paginate through results (max 1000 per request)
        current_start = start_ms
        page = 1
        
        while current_start < end_ms:
            result = query_um_income(current_start, end_ms, income_type, limit=1000)
            
            if result is None:
                print(f"    [ERROR] Failed to get data for page {page}")
                break
            
            if len(result) == 0:
                print(f"    Page {page}: 0 records (done)")
                break
            
            print(f"    Page {page}: {len(result)} records")
            all_records.extend(result)
            
            if len(result) < 1000:
                break
            
            # Get the last timestamp and add 1ms for next page
            last_time = max(r["time"] for r in result)
            current_start = last_time + 1
            page += 1
            
            time.sleep(0.5)  # Rate limit
    
    if not all_records:
        print("\n[WARN] No income records found")
        return pd.DataFrame()
    
    # Convert to DataFrame
    df = pd.DataFrame(all_records)
    df["datetime"] = pd.to_datetime(df["time"], unit="ms")
    df["income"] = df["income"].astype(float)
    
    # Add account name based on symbol/asset (using main account for now)
    df["Account_Name"] = "Main"  # This is main account API
    
    print(f"\n[RESULT] Total records: {len(df)}")
    print(f"  Income types: {df['incomeType'].unique().tolist()}")
    
    # Summary by income type
    print("\n  Summary by income type:")
    summary = df.groupby(['incomeType', 'asset'])['income'].sum().reset_index()
    for _, row in summary.iterrows():
        print(f"    {row['incomeType']:20} | {row['asset']:6} | {row['income']:15,.2f}")
    
    return df


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Query Binance UM Futures Income History")
    parser.add_argument("--month", required=True, help="Month in YYYY-MM format")
    parser.add_argument("--output", help="Output CSV path (optional)")
    args = parser.parse_args()
    
    df = query_all_income_for_month(args.month)
    
    if not df.empty and args.output:
        df.to_csv(args.output, index=False)
        print(f"\n[OUTPUT] Saved to: {args.output}")
    elif not df.empty:
        # Save to data folder
        output_path = Path(__file__).resolve().parents[1] / "data" / args.month / "activity_um_income_api.csv"
        output_path.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(output_path, index=False)
        print(f"\n[OUTPUT] Saved to: {output_path}")


if __name__ == "__main__":
    main()
