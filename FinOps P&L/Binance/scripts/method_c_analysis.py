"""
Method C Analysis: True Economic P&L for OTC/Pass-Through Accounts
Calculates P&L using market price at transfer time (not original cost basis)
"""

import pandas as pd
import requests
from datetime import datetime, timedelta
import json
import os
import time

# Configuration
OTC_UID = "827604674"
ORACLES_UID = "912184433"
PASS_THROUGH_UIDS = [OTC_UID, ORACLES_UID]

# CoinGecko API
COINGECKO_API_KEY = "CG-3smeUDquFfyYC6Zw8aE9Sm9J"
COINGECKO_BASE_URL = "https://pro-api.coingecko.com/api/v3"

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRANSFER_FILE = os.path.join(BASE_DIR, "data", "raw", "transfer_reports", "5e0d014c-f712-11f0-af3e-0e3291b69067-1.csv")
TRADING_FILE = os.path.join(BASE_DIR, "data", "raw", "trading_reports", "fa646a4e-f70d-11f0-91e9-069f3b29e123-1.csv")
PRICE_CACHE_DIR = os.path.join(BASE_DIR, "data", "price_cache")

# Token to CoinGecko ID mapping
TOKEN_TO_COINGECKO = {
    "AXL": "axelar",
    "AXLUSDT": "axelar",
    "ENA": "ethena",
    "ENAUSDT": "ethena",
    "USDT": "tether",
    "USDC": "usd-coin",
    "BTC": "bitcoin",
    "ETH": "ethereum",
    "LINK": "chainlink",
}

def get_historical_price(token, date_str, cache=None):
    """Get historical price from CoinGecko with caching"""
    if cache is None:
        cache = {}
    
    cache_key = f"{token}_{date_str}"
    if cache_key in cache:
        return cache[cache_key]
    
    # Check file cache
    cache_file = os.path.join(PRICE_CACHE_DIR, f"{token}_prices.json")
    if os.path.exists(cache_file):
        with open(cache_file, 'r') as f:
            file_cache = json.load(f)
            if date_str in file_cache:
                cache[cache_key] = file_cache[date_str]
                return file_cache[date_str]
    else:
        file_cache = {}
    
    # Get from API
    coingecko_id = TOKEN_TO_COINGECKO.get(token.upper().replace("USDT", "").replace("USD", ""), token.lower())
    
    # Stablecoins
    if token.upper() in ["USDT", "USDC", "USD"]:
        cache[cache_key] = 1.0
        return 1.0
    
    try:
        # Format date for CoinGecko (dd-mm-yyyy)
        dt = datetime.strptime(date_str, "%Y-%m-%d")
        cg_date = dt.strftime("%d-%m-%Y")
        
        url = f"{COINGECKO_BASE_URL}/coins/{coingecko_id}/history"
        params = {"date": cg_date, "localization": "false"}
        headers = {"x-cg-pro-api-key": COINGECKO_API_KEY}
        
        response = requests.get(url, params=params, headers=headers)
        if response.status_code == 200:
            data = response.json()
            price = data.get("market_data", {}).get("current_price", {}).get("usd", None)
            if price:
                cache[cache_key] = price
                # Save to file cache
                file_cache[date_str] = price
                os.makedirs(PRICE_CACHE_DIR, exist_ok=True)
                with open(cache_file, 'w') as f:
                    json.dump(file_cache, f, indent=2)
                return price
        
        print(f"Warning: Could not get price for {token} on {date_str}: {response.status_code}")
        time.sleep(0.5)  # Rate limiting
        
    except Exception as e:
        print(f"Error getting price for {token} on {date_str}: {e}")
    
    return None

def load_transfers():
    """Load and parse transfer report"""
    df = pd.read_csv(TRANSFER_FILE)
    df['Tran Time'] = pd.to_datetime(df['Tran Time'])
    df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')
    df['From'] = df['From'].astype(str)
    df['To'] = df['To'].astype(str)
    return df

def load_trades():
    """Load and parse trading report"""
    df = pd.read_csv(TRADING_FILE)
    df['Insert Time'] = pd.to_datetime(df['Insert Time'])
    df['Price'] = pd.to_numeric(df['Price'], errors='coerce')
    df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')
    df['Fee'] = pd.to_numeric(df['Fee'], errors='coerce')
    df['User ID'] = df['User ID'].astype(str)
    return df

def analyze_otc_june_2025():
    """Analyze OTC account for June 2025 using Method C"""
    print("="*60)
    print("METHOD C ANALYSIS: OTC Account - June 2025")
    print("="*60)
    
    # Load data
    print("\n1. Loading data...")
    transfers = load_transfers()
    trades = load_trades()
    
    # Filter for OTC account
    otc_transfers_in = transfers[
        (transfers['To'] == OTC_UID) & 
        (transfers['Status'].isin(['Success', 'SUCCESS']))
    ]
    otc_transfers_out = transfers[
        (transfers['From'] == OTC_UID) & 
        (transfers['Status'].isin(['Success', 'SUCCESS']))
    ]
    otc_trades = trades[trades['User ID'] == OTC_UID]
    
    # Filter for June 2025
    june_start = datetime(2025, 6, 1)
    june_end = datetime(2025, 6, 30, 23, 59, 59)
    
    june_transfers_in = otc_transfers_in[
        (otc_transfers_in['Tran Time'] >= june_start) & 
        (otc_transfers_in['Tran Time'] <= june_end)
    ]
    june_transfers_out = otc_transfers_out[
        (otc_transfers_out['Tran Time'] >= june_start) & 
        (otc_transfers_out['Tran Time'] <= june_end)
    ]
    june_trades = otc_trades[
        (otc_trades['Insert Time'] >= june_start) & 
        (otc_trades['Insert Time'] <= june_end)
    ]
    
    print(f"\n2. June 2025 OTC Activity:")
    print(f"   - Transfers IN: {len(june_transfers_in)} transactions")
    print(f"   - Transfers OUT: {len(june_transfers_out)} transactions")
    print(f"   - Trades: {len(june_trades)} trades")
    
    # Analyze transfers IN by token
    print(f"\n3. Transfers INTO OTC in June 2025:")
    transfers_in_summary = june_transfers_in.groupby('Coin').agg({
        'Amount': 'sum',
        'Tran Time': ['min', 'max', 'count']
    }).round(2)
    print(transfers_in_summary)
    
    # Analyze sales
    print(f"\n4. OTC Sales in June 2025:")
    june_sells = june_trades[june_trades['Side'] == 'SELL']
    june_buys = june_trades[june_trades['Side'] == 'BUY']
    
    sells_summary = june_sells.groupby('Symbol').agg({
        'Quantity': 'sum',
        'Price': 'mean',
        'Fee': 'sum'
    }).round(4)
    
    # Calculate sale proceeds
    june_sells_copy = june_sells.copy()
    june_sells_copy['Proceeds'] = june_sells_copy['Quantity'] * june_sells_copy['Price']
    sells_summary['Total Proceeds'] = june_sells_copy.groupby('Symbol')['Proceeds'].sum()
    print(sells_summary)
    
    # Calculate buys (USDC purchased)
    print(f"\n5. OTC Buys in June 2025:")
    buys_summary = june_buys.groupby('Symbol').agg({
        'Quantity': 'sum',
        'Price': 'mean',
        'Fee': 'sum'
    }).round(4)
    june_buys_copy = june_buys.copy()
    june_buys_copy['Cost'] = june_buys_copy['Quantity'] * june_buys_copy['Price']
    buys_summary['Total Cost'] = june_buys_copy.groupby('Symbol')['Cost'].sum()
    print(buys_summary)
    
    # METHOD C CALCULATION
    print(f"\n" + "="*60)
    print("METHOD C P&L CALCULATION")
    print("="*60)
    
    price_cache = {}
    
    # For each token sold, find transfers in and calculate P&L
    results = []
    
    for symbol in sells_summary.index:
        base_token = symbol.replace("USDT", "").replace("USD", "")
        
        # Get all transfers in for this token
        token_transfers = june_transfers_in[june_transfers_in['Coin'] == base_token]
        
        total_transferred_in = token_transfers['Amount'].sum() if len(token_transfers) > 0 else 0
        total_sold = sells_summary.loc[symbol, 'Quantity']
        avg_sale_price = sells_summary.loc[symbol, 'Price']
        total_proceeds = sells_summary.loc[symbol, 'Total Proceeds']
        fees = sells_summary.loc[symbol, 'Fee']
        
        print(f"\n{symbol}:")
        print(f"  - Transferred IN (June): {total_transferred_in:,.2f} {base_token}")
        print(f"  - Sold: {total_sold:,.2f}")
        print(f"  - Avg Sale Price: ${avg_sale_price:.4f}")
        print(f"  - Total Proceeds: ${total_proceeds:,.2f}")
        print(f"  - Fees: ${fees:,.2f}")
        
        # Get market prices at transfer dates
        if len(token_transfers) > 0:
            transfer_values = []
            for _, row in token_transfers.iterrows():
                transfer_date = row['Tran Time'].strftime("%Y-%m-%d")
                transfer_amount = row['Amount']
                market_price = get_historical_price(base_token, transfer_date, price_cache)
                if market_price:
                    value = transfer_amount * market_price
                    transfer_values.append({
                        'date': transfer_date,
                        'amount': transfer_amount,
                        'price': market_price,
                        'value': value
                    })
                    print(f"    Transfer on {transfer_date}: {transfer_amount:,.2f} @ ${market_price:.4f} = ${value:,.2f}")
            
            total_transfer_value = sum([t['value'] for t in transfer_values])
            avg_transfer_price = total_transfer_value / total_transferred_in if total_transferred_in > 0 else 0
            
            print(f"  - Total Transfer-In Value (at market price): ${total_transfer_value:,.2f}")
            print(f"  - Avg Transfer-In Price: ${avg_transfer_price:.4f}")
            
            # Calculate Method C P&L
            # For the quantity SOLD, compare sale proceeds to transfer-in value
            # Use weighted average transfer price for sold quantity
            sold_at_transfer_value = total_sold * avg_transfer_price
            method_c_pnl = total_proceeds - sold_at_transfer_value - fees
            
            print(f"  - Value at Transfer Price (for qty sold): ${sold_at_transfer_value:,.2f}")
            print(f"  - Method C P&L: ${method_c_pnl:,.2f}")
            
            results.append({
                'Symbol': symbol,
                'Qty Sold': total_sold,
                'Avg Sale Price': avg_sale_price,
                'Sale Proceeds': total_proceeds,
                'Qty Transferred In': total_transferred_in,
                'Avg Transfer Price': avg_transfer_price,
                'Transfer-In Value (for sold qty)': sold_at_transfer_value,
                'Fees': fees,
                'Method C P&L': method_c_pnl
            })
        else:
            # No transfers in - tokens might have been there from before June
            # Check transfers before June
            pre_june_transfers = otc_transfers_in[
                (otc_transfers_in['Tran Time'] < june_start) &
                (otc_transfers_in['Coin'] == base_token)
            ]
            print(f"  - No June transfers. Pre-June transfers: {len(pre_june_transfers)}")
            
            if len(pre_june_transfers) > 0:
                # Use most recent transfer price
                latest_transfer = pre_june_transfers.sort_values('Tran Time').iloc[-1]
                transfer_date = latest_transfer['Tran Time'].strftime("%Y-%m-%d")
                market_price = get_historical_price(base_token, transfer_date, price_cache)
                
                if market_price:
                    sold_at_transfer_value = total_sold * market_price
                    method_c_pnl = total_proceeds - sold_at_transfer_value - fees
                    
                    print(f"    Using pre-June transfer on {transfer_date}: price ${market_price:.4f}")
                    print(f"  - Value at Transfer Price: ${sold_at_transfer_value:,.2f}")
                    print(f"  - Method C P&L: ${method_c_pnl:,.2f}")
                    
                    results.append({
                        'Symbol': symbol,
                        'Qty Sold': total_sold,
                        'Avg Sale Price': avg_sale_price,
                        'Sale Proceeds': total_proceeds,
                        'Qty Transferred In': 0,
                        'Avg Transfer Price': market_price,
                        'Transfer-In Value (for sold qty)': sold_at_transfer_value,
                        'Fees': fees,
                        'Method C P&L': method_c_pnl,
                        'Note': f'Used pre-June transfer price from {transfer_date}'
                    })
    
    # Handle USDC buys (net cash flow)
    if 'USDCUSDT' in buys_summary.index:
        usdc_bought = buys_summary.loc['USDCUSDT', 'Quantity']
        usdc_cost = buys_summary.loc['USDCUSDT', 'Total Cost']
        usdc_fees = buys_summary.loc['USDCUSDT', 'Fee']
        print(f"\nUSDC Purchased:")
        print(f"  - Quantity: {usdc_bought:,.2f}")
        print(f"  - Cost: ${usdc_cost:,.2f}")
        print(f"  - Fees: ${usdc_fees:,.2f}")
    
    # Summary
    print(f"\n" + "="*60)
    print("SUMMARY: OTC June 2025 Method C P&L")
    print("="*60)
    
    results_df = pd.DataFrame(results)
    if len(results_df) > 0:
        total_method_c_pnl = results_df['Method C P&L'].sum()
        total_proceeds = results_df['Sale Proceeds'].sum()
        total_transfer_value = results_df['Transfer-In Value (for sold qty)'].sum()
        total_fees = results_df['Fees'].sum()
        
        print(f"\nTotal Sale Proceeds: ${total_proceeds:,.2f}")
        print(f"Total Transfer-In Value: ${total_transfer_value:,.2f}")
        print(f"Total Fees: ${total_fees:,.2f}")
        print(f"\n>>> METHOD C P&L (OTC): ${total_method_c_pnl:,.2f} <<<")
        print(f"\n(Compare to Binance cost-basis P&L: -$949,847.87)")
        
        # Save results
        output_file = os.path.join(BASE_DIR, "outputs", "OTC_June2025_MethodC_Analysis.csv")
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        results_df.to_csv(output_file, index=False)
        print(f"\nResults saved to: {output_file}")
    
    return results_df

if __name__ == "__main__":
    results = analyze_otc_june_2025()
