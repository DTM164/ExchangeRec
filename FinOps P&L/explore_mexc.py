"""Quick exploration of all 5 MEXC files."""
import openpyxl
from collections import defaultdict

# Deposits
wb = openpyxl.load_workbook(
    r'c:\Users\DanPeterson\Downloads\2026-03-09_66265356 Funding History - Deposit History 20250101-20260303.xlsx',
    read_only=True)
rows = list(wb.active.iter_rows(values_only=True))
data = rows[1:]
print("=== DEPOSITS (Main Account 66265356) ===")
by_coin = defaultdict(lambda: [0, 0.0, [], []])
for r in data:
    coin = r[3]
    amt = float(r[5])
    by_coin[coin][0] += 1
    by_coin[coin][1] += amt
    by_coin[coin][2].append(r[2])
for coin in sorted(by_coin.keys()):
    d = by_coin[coin]
    print(f"  {coin}: {d[0]} deposits, total={d[1]:,.2f}")
wb.close()

# Main spot orders
print("\n=== MAIN ACCOUNT SPOT ORDERS (66265356) ===")
wb2 = openpyxl.load_workbook(
    r'c:\Users\DanPeterson\Downloads\2026-03-09_66265356 Spot - Filled Spot Order 20250101-20260303.xlsx',
    read_only=True)
rows2 = list(wb2.active.iter_rows(values_only=True))
data2 = rows2[1:]
print(f"  Total fills: {len(data2)}")
for r in data2:
    print(f"  {r[3]} | {r[4]:4s} | {r[2]:12s} | qty={r[7]} | price={r[8]} | usdt={r[9]} | fee_usdt={r[12]}")
wb2.close()

# Sub transfers - deeper look at ROOT
print("\n=== SUB TRANSFERS - ROOT DETAIL ===")
wb3 = openpyxl.load_workbook(
    r'c:\Users\DanPeterson\Downloads\2026-03-09_202603050039_SubAccount_Transfer.xlsx',
    read_only=True)
rows3 = list(wb3.active.iter_rows(values_only=True))
data3 = rows3[1:]
for r in sorted(data3, key=lambda x: x[4]):
    if r[3] == 'ROOT':
        print(f"  {r[4]} | acct={r[0]} | {r[6]:3s} | {float(r[5]):>15,.2f} ROOT")
wb3.close()

# Sub spot orders - ROOT trades
print("\n=== SUB SPOT ORDERS - ROOT TRADES ===")
wb4 = openpyxl.load_workbook(
    r'c:\Users\DanPeterson\Downloads\2026-03-09_202603050039_Subaccount_Filled_Spot_Orders.xlsx',
    read_only=True)
rows4 = list(wb4.active.iter_rows(values_only=True))
data4 = rows4[1:]
root_buys = 0.0
root_sells_qty = 0.0
root_sells_usdt = 0.0
root_buys_usdt = 0.0
root_count = 0
for r in data4:
    if 'ROOT' in str(r[2]):
        root_count += 1
        qty = float(r[7])
        usdt = float(r[9])
        if r[4] == 'BUY':
            root_buys += qty
            root_buys_usdt += usdt
        else:
            root_sells_qty += qty
            root_sells_usdt += usdt

print(f"  ROOT fills: {root_count}")
print(f"  BUY:  {root_buys:,.2f} ROOT (${root_buys_usdt:,.2f})")
print(f"  SELL: {root_sells_qty:,.2f} ROOT (${root_sells_usdt:,.2f})")
print(f"  Net qty: {root_buys - root_sells_qty:,.2f}")
print(f"  Net USDT: ${root_sells_usdt - root_buys_usdt:,.2f}")

# Check all unique symbols in sub orders
symbols = set()
for r in data4:
    symbols.add(r[2])
print(f"\n  All sub-account symbols: {sorted(symbols)}")

# Check for withdrawal data
print("\n=== WITHDRAWAL DATA ===")
print("  No withdrawal file provided - only deposits available")

wb4.close()

# Check cached prices
print("\n=== CHECKING CACHED PRICES ===")
import os
price_path = r'c:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\CC_Daily_Prices_CoinGecko.csv'
if os.path.exists(price_path):
    with open(price_path, 'r') as f:
        header = f.readline().strip()
        print(f"  Price cache exists: {price_path}")
        print(f"  Header: {header[:200]}")
        lines = f.readlines()
        print(f"  Total rows: {len(lines)}")
        if lines:
            print(f"  Last row: {lines[-1][:200]}")
else:
    print("  No cached price file found")

# Check Deribit price cache
deribit_path = r'c:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Deribit\data\price_cache\Imported_Cached_Price_Data.csv'
if os.path.exists(deribit_path):
    with open(deribit_path, 'r') as f:
        header = f.readline().strip()
        print(f"\n  Deribit price cache: {deribit_path}")
        print(f"  Header: {header[:200]}")
