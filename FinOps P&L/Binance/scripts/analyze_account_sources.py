"""
Analyze whether each account's P&L comes from:
- Exchange trades only (Binance PDF is accurate)
- Transfers only (Economic P&L needed)
- Mixed (needs review)
"""

import pandas as pd
from datetime import datetime

# Load data
BASE_DIR = r"C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Binance"
transfers = pd.read_csv(f"{BASE_DIR}/data/raw/transfer_reports/5e0d014c-f712-11f0-af3e-0e3291b69067-1.csv")
trades = pd.read_csv(f"{BASE_DIR}/data/raw/trading_reports/fa646a4e-f70d-11f0-91e9-069f3b29e123-1.csv")

transfers['Tran Time'] = pd.to_datetime(transfers['Tran Time'])
trades['Insert Time'] = pd.to_datetime(trades['Insert Time'])
transfers['From'] = transfers['From'].astype(str)
transfers['To'] = transfers['To'].astype(str)
trades['User ID'] = trades['User ID'].astype(str)

june_start = datetime(2025, 6, 1)
june_end = datetime(2025, 6, 30, 23, 59, 59)

ACCOUNTS = {
    '35343395': 'Main',
    '1017364010': 'Strategy 1',
    '1023460964': 'Rust 2',
    '1089181156': 'Rust 3',
    '1089181292': 'Rust 4',
    '1089181306': 'Rust 5',
    '1089181430': 'Rust 6',
    '1089181447': 'Rust 7',
    '1089182373': 'Dev Test',
    '1133120674': 'TCA Test',
    '1157034741': 'Corimara XTS',
    '827604674': 'OTC',
    '840541806': 'DMM',
    '907085415': 'HFT hedge',
    '912184433': 'Link Rewards',
    '942106028': 'Galevan',
    '969344492': 'Fund Strategies'
}

print("=" * 100)
print("JUNE 2025 - TRANSFER vs TRADE ANALYSIS")
print("Purpose: Determine if Binance PDF P&L is accurate or needs Economic P&L adjustment")
print("=" * 100)
print()
print(f"{'Account':<20} {'Xfers IN':<10} {'Xfers OUT':<10} {'Buys':<8} {'Sells':<8} {'Source of Inventory'}")
print("-" * 100)

transfer_only = []
exchange_only = []
mixed = []
no_activity = []

for uid, name in sorted(ACCOUNTS.items(), key=lambda x: x[1]):
    # June transfers
    xfers_in = transfers[(transfers['To'] == uid) & 
                         (transfers['Status'].isin(['Success', 'SUCCESS'])) &
                         (transfers['Tran Time'] >= june_start) & 
                         (transfers['Tran Time'] <= june_end)]
    xfers_out = transfers[(transfers['From'] == uid) & 
                          (transfers['Status'].isin(['Success', 'SUCCESS'])) &
                          (transfers['Tran Time'] >= june_start) & 
                          (transfers['Tran Time'] <= june_end)]
    
    # June trades
    acct_trades = trades[(trades['User ID'] == uid) &
                         (trades['Insert Time'] >= june_start) &
                         (trades['Insert Time'] <= june_end)]
    buys = acct_trades[acct_trades['Side'] == 'BUY']
    sells = acct_trades[acct_trades['Side'] == 'SELL']
    
    # Determine source
    has_xfers_in = len(xfers_in) > 0
    has_buys = len(buys) > 0
    has_sells = len(sells) > 0
    
    if has_xfers_in and not has_buys:
        source = "TRANSFER-ONLY"
        transfer_only.append(name)
    elif has_xfers_in and has_buys:
        source = "MIXED"
        mixed.append(name)
    elif has_buys or has_sells:
        source = "EXCHANGE-ONLY"
        exchange_only.append(name)
    else:
        source = "No activity"
        no_activity.append(name)
    
    print(f"{name:<20} {len(xfers_in):<10} {len(xfers_out):<10} {len(buys):<8} {len(sells):<8} {source}")

print()
print("=" * 100)
print("CONCLUSION")
print("=" * 100)
print()
print("TRANSFER-ONLY accounts (Economic P&L REQUIRED - tokens came from transfers, not purchases):")
for name in transfer_only:
    print(f"  - {name}")
print()
print("EXCHANGE-ONLY accounts (Binance PDF is ACCURATE - all inventory bought on exchange):")
for name in exchange_only:
    print(f"  - {name}")
print()
print("MIXED accounts (May need review - some transfers + some buys):")
for name in mixed:
    print(f"  - {name}")
print()
print("No activity accounts:")
for name in no_activity:
    print(f"  - {name}")
print()
print("=" * 100)
print("KEY INSIGHT")
print("=" * 100)
print("""
For EXCHANGE-ONLY accounts:
  - Binance PDF P&L is ACCURATE because:
  - They BUY on Binance -> sell on Binance
  - Cost basis = their actual purchase price
  - No adjustment needed

For TRANSFER-ONLY accounts (OTC, Link Rewards):
  - Binance PDF P&L is MISLEADING because:
  - Tokens TRANSFERRED IN (not bought)
  - Binance uses historical cost basis from wherever token was originally acquired
  - Could be from years ago at very different prices
  - Economic P&L uses market price at transfer time (accurate)

For MIXED accounts:
  - Need to analyze what portion came from transfers vs buys
  - May need partial Economic P&L adjustment
""")
