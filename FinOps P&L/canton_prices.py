import requests
import json
import time
import pandas as pd
from datetime import datetime, timezone

COIN_ID = "canton-network"
VS = "usd"

# CoinGecko free API: /coins/{id}/market_chart/range
# gives daily data for ranges > 90 days
# Free tier: up to 365 days lookback

# Our reward dates: Oct 2024 through Jan 2026
# We need: 2024-10-01 to 2026-02-01
# That's ~16 months. Free API may limit to 365 days.
# Let's try two calls: one for 2024-10 to 2025-09, one for 2025-04 to 2026-02 (overlap is fine)

def fetch_prices(from_ts, to_ts, label):
    url = f"https://api.coingecko.com/api/v3/coins/{COIN_ID}/market_chart/range"
    params = {
        "vs_currency": VS,
        "from": from_ts,
        "to": to_ts,
    }
    print(f"Fetching {label}: {datetime.fromtimestamp(from_ts)} to {datetime.fromtimestamp(to_ts)}")
    resp = requests.get(url, params=params)
    print(f"  Status: {resp.status_code}")
    if resp.status_code != 200:
        print(f"  Error: {resp.text[:500]}")
        return None
    data = resp.json()
    prices = data.get("prices", [])
    print(f"  Got {len(prices)} price points")
    return prices

# Convert dates to unix timestamps
from_1 = int(datetime(2024, 10, 1, tzinfo=timezone.utc).timestamp())
to_1 = int(datetime(2025, 10, 1, tzinfo=timezone.utc).timestamp())

from_2 = int(datetime(2025, 4, 1, tzinfo=timezone.utc).timestamp())
to_2 = int(datetime(2026, 2, 23, tzinfo=timezone.utc).timestamp())

prices_1 = fetch_prices(from_1, to_1, "Oct 2024 - Sep 2025")
time.sleep(10)  # respect rate limit
prices_2 = fetch_prices(from_2, to_2, "Apr 2025 - Feb 2026")

# Combine and deduplicate
all_prices = {}
for source in [prices_1, prices_2]:
    if source:
        for ts_ms, price in source:
            dt = datetime.fromtimestamp(ts_ms / 1000, tz=timezone.utc)
            date_str = dt.strftime("%Y-%m-%d")
            all_prices[date_str] = price

# Sort by date
sorted_prices = sorted(all_prices.items())
print(f"\nTotal unique daily prices: {len(sorted_prices)}")
print(f"Date range: {sorted_prices[0][0]} to {sorted_prices[-1][0]}")

# Save to CSV
df = pd.DataFrame(sorted_prices, columns=["Date", "CC_Price_USD"])
output_path = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Entendre Reconciliation\Canton\CC_Daily_Prices_CoinGecko.csv"
df.to_csv(output_path, index=False)
print(f"\nSaved to: {output_path}")

# Also save locally
local_path = r"c:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\CC_Daily_Prices_CoinGecko.csv"
df.to_csv(local_path, index=False)
print(f"Saved locally: {local_path}")

# Print sample
print(f"\nFirst 10 prices:")
for d, p in sorted_prices[:10]:
    print(f"  {d}: ${p:.6f}")

print(f"\nLast 10 prices:")
for d, p in sorted_prices[-10:]:
    print(f"  {d}: ${p:.6f}")

# Monthly averages
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.to_period('M')
monthly = df.groupby('Month')['CC_Price_USD'].agg(['mean', 'min', 'max', 'count'])
print(f"\nMonthly Price Summary:")
print(f"{'Month':<10} {'Avg':>12} {'Min':>12} {'Max':>12} {'Days':>6}")
print("-"*55)
for period, row in monthly.iterrows():
    print(f"{str(period):<10} ${row['mean']:>11.6f} ${row['min']:>11.6f} ${row['max']:>11.6f} {int(row['count']):>6}")
