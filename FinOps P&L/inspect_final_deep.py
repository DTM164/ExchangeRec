import pandas as pd
import sys, io, re
from datetime import date as dt_date

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def parse_amt(val):
    m = re.search(r'([-\d.]+)', str(val))
    return float(m.group(1)) if m else 0.0

# Load all ROCK-relevant files
f_212392 = pd.read_csv(r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1756684799_212392_0.csv.gz', compression='gzip')
f_212393 = pd.read_csv(r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1756684800_1766275199_212393_0.csv.gz', compression='gzip')
f_212390 = pd.read_csv(r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1766188800_1772495999_212390_0.csv.gz', compression='gzip')
f_212388 = pd.read_csv(r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1766275200_1772409599_212388_0.csv.gz', compression='gzip')
f_212389 = pd.read_csv(r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1766275200_1772409599_212389_0.csv.gz', compression='gzip')

for df in [f_212392, f_212393, f_212390, f_212388, f_212389]:
    df['time'] = pd.to_datetime(df['time'])
    df['amt'] = df['change_amount'].apply(parse_amt)

# 212392 is the big file -- it has ROCK buys AND sells
# The "Sell" entries in a ROCK file = selling ROCK back for USDT
print("="*80)
print("FILE 212392 (May-Aug): Understanding ROCK Sells")
print("="*80)
rock_sells_392 = f_212392[f_212392['action_desc'] == 'Sell']
rock_buys_392 = f_212392[f_212392['action_desc'] == 'Buy']
print(f"ROCK Buys:  {len(rock_buys_392)} rows, total: {rock_buys_392['amt'].sum():>18,.2f}")
print(f"ROCK Sells: {len(rock_sells_392)} rows, total: {rock_sells_392['amt'].abs().sum():>18,.2f}")
print(f"Net ROCK bought: {rock_buys_392['amt'].sum() - rock_sells_392['amt'].abs().sum():>18,.2f}")
print(f"\nROCK Sell sample (first 5):")
for _, row in rock_sells_392.head(5).iterrows():
    print(f"  {row['time']} | {row['change_amount']} | {row['amount']}")
print(f"\nROCK Sell date range: {rock_sells_392['time'].min()} to {rock_sells_392['time'].max()}")
rock_sells_392_daily = rock_sells_392.copy()
rock_sells_392_daily['date'] = rock_sells_392_daily['time'].dt.date
print(f"\nROCK Sells by date:")
for dt, grp in rock_sells_392_daily.groupby('date'):
    print(f"  {dt}: {grp['amt'].abs().sum():>14,.2f} ROCK sold ({len(grp)} fills)")

# 212393 (Sep-Dec): Same pattern
print(f"\n{'='*80}")
print("FILE 212393 (Sep-Dec): Understanding ROCK Sells")
print("="*80)
rock_sells_393 = f_212393[f_212393['action_desc'] == 'Sell']
rock_buys_393 = f_212393[f_212393['action_desc'] == 'Buy']
xfers_393 = f_212393[f_212393['action_desc'] == 'Subaccount Transfer']
print(f"ROCK Buys:  {len(rock_buys_393)} rows, total: {rock_buys_393['amt'].sum():>18,.2f}")
print(f"ROCK Sells: {len(rock_sells_393)} rows, total: {rock_sells_393['amt'].abs().sum():>18,.2f}")
print(f"Net ROCK bought: {rock_buys_393['amt'].sum() - rock_sells_393['amt'].abs().sum():>18,.2f}")
print(f"\nTransfers:")
for _, row in xfers_393.iterrows():
    print(f"  {row['time']} | {row['change_amount']} | {row['amount']}")
print(f"\nROCK Buys date range: {rock_buys_393['time'].min()} to {rock_buys_393['time'].max()}")
print(f"ROCK Sells date range: {rock_sells_393['time'].min()} to {rock_sells_393['time'].max()}")
rock_sells_393_daily = rock_sells_393.copy()
rock_sells_393_daily['date'] = rock_sells_393_daily['time'].dt.date
print(f"\nROCK Sells by date:")
for dt, grp in rock_sells_393_daily.groupby('date'):
    print(f"  {dt}: {grp['amt'].abs().sum():>14,.2f} ROCK sold ({len(grp)} fills)")

rock_buys_393_daily = rock_buys_393.copy()
rock_buys_393_daily['date'] = rock_buys_393_daily['time'].dt.date
print(f"\nROCK Buys by date:")
for dt, grp in rock_buys_393_daily.groupby('date'):
    print(f"  {dt}: {grp['amt'].sum():>14,.2f} ROCK bought ({len(grp)} fills)")

# 212390 (Dec 29 - Jan 2): ROCK file with buys AND sells
print(f"\n{'='*80}")
print("FILE 212390 (Dec 29 - Jan 2): ROCK buys + sells")
print("="*80)
rock_buys_390 = f_212390[f_212390['action_desc'] == 'Buy']
rock_sells_390 = f_212390[f_212390['action_desc'] == 'Sell']
xfers_390 = f_212390[f_212390['action_desc'] == 'Subaccount Transfer']
print(f"ROCK Buys:  {len(rock_buys_390)} rows, total: {rock_buys_390['amt'].sum():>18,.2f}")
print(f"ROCK Sells: {len(rock_sells_390)} rows, total: {rock_sells_390['amt'].abs().sum():>18,.2f}")
print(f"Net ROCK bought: {rock_buys_390['amt'].sum() - rock_sells_390['amt'].abs().sum():>18,.2f}")
print(f"\nTransfers:")
for _, row in xfers_390.iterrows():
    print(f"  {row['time']} | {row['change_amount']} | {row['amount']}")

rock_buys_390_daily = rock_buys_390.copy()
rock_buys_390_daily['date'] = rock_buys_390_daily['time'].dt.date
print(f"\nROCK Buys by date:")
for dt, grp in rock_buys_390_daily.groupby('date'):
    print(f"  {dt}: {grp['amt'].sum():>14,.2f} ROCK bought ({len(grp)} fills)")

rock_sells_390_daily = rock_sells_390.copy()
rock_sells_390_daily['date'] = rock_sells_390_daily['time'].dt.date
print(f"\nROCK Sells by date:")
for dt, grp in rock_sells_390_daily.groupby('date'):
    print(f"  {dt}: {grp['amt'].abs().sum():>14,.2f} ROCK sold ({len(grp)} fills)")

# 212389 (USDT file for Dec 29 - Jan 2)
print(f"\n{'='*80}")
print("FILE 212389 (Dec 29 - Jan 2): USDT sells")
print("="*80)
usdt_sells_389 = f_212389[f_212389['action_desc'] == 'Sell']
usdt_xfers_389 = f_212389[f_212389['action_desc'] == 'Subaccount Transfer']
print(f"USDT Sells: {len(usdt_sells_389)} rows, total: {usdt_sells_389['amt'].abs().sum():>18,.2f}")
print(f"\nUSDT Transfers:")
for _, row in usdt_xfers_389.iterrows():
    print(f"  {row['time']} | {row['change_amount']} | {row['amount']}")

usdt_sells_389_daily = usdt_sells_389.copy()
usdt_sells_389_daily['date'] = usdt_sells_389_daily['time'].dt.date
print(f"\nUSDT Sells by date:")
for dt, grp in usdt_sells_389_daily.groupby('date'):
    print(f"  {dt}: {grp['amt'].abs().sum():>14,.2f} USDT spent ({len(grp)} fills)")

# 212388 (ROCK buys + fees for Dec 29 - Jan 2) -- likely duplicates 212390 buys
print(f"\n{'='*80}")
print("FILE 212388 vs 212390: Overlap check")
print("="*80)
rock_buys_388 = f_212388[f_212388['action_desc'] == 'Buy']
print(f"212388 ROCK Buys: {len(rock_buys_388)} rows, total: {rock_buys_388['amt'].sum():>18,.2f}")
print(f"212390 ROCK Buys: {len(rock_buys_390)} rows, total: {rock_buys_390['amt'].sum():>18,.2f}")
print(f"Same total? {abs(rock_buys_388['amt'].sum() - rock_buys_390['amt'].sum()) < 0.01}")

# Check overlap between 212392 and previously loaded data (212384)
print(f"\n{'='*80}")
print("OVERLAP CHECK: 212392 vs 212384 (previously loaded)")
print("="*80)
prev_rock = pd.read_csv(r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1757030399_212384_0.csv.gz', compression='gzip')
prev_rock['time'] = pd.to_datetime(prev_rock['time'])
prev_buys = prev_rock[prev_rock['action_desc'] == 'Buy']
prev_buys_amt = prev_buys['change_amount'].apply(parse_amt).sum()
print(f"212384 (prev) ROCK Buys: {len(prev_buys)} rows, total: {prev_buys_amt:>18,.2f}")
print(f"212384 date range: {prev_rock['time'].min()} to {prev_rock['time'].max()}")
print(f"212392 (new)  ROCK Buys: {len(rock_buys_392)} rows, total: {rock_buys_392['amt'].sum():>18,.2f}")
print(f"212392 date range: {f_212392['time'].min()} to {f_212392['time'].max()}")

# Check if 212392 is a superset (contains different data or same)
# Compare order IDs
prev_orders = set(prev_buys['action_data'].astype(str).str.strip())
new_orders_392 = set(rock_buys_392['action_data'].astype(str).str.strip())
print(f"\n212384 unique order IDs: {len(prev_orders)}")
print(f"212392 unique order IDs: {len(new_orders_392)}")
print(f"Overlap: {len(prev_orders & new_orders_392)}")
print(f"Only in 212384: {len(prev_orders - new_orders_392)}")
print(f"Only in 212392: {len(new_orders_392 - prev_orders)}")

# Similarly check 212393 vs original CSV
print(f"\n{'='*80}")
print("OVERLAP CHECK: 212393 vs original CSV")
print("="*80)
orig_rock = pd.read_csv(r"c:\Users\DanPeterson\Downloads\unified_account_2026-03-02 (2).csv")
orig_rock.columns = orig_rock.columns.str.strip()
orig_rock['Time'] = pd.to_datetime(orig_rock['Time'].str.strip())
orig_buys = orig_rock[orig_rock['Action type'].str.strip() == 'Buy']
orig_orders = set(orig_buys['Order ID'].astype(str).str.strip())
new_orders_393 = set(rock_buys_393['action_data'].astype(str).str.strip())
print(f"Original CSV unique order IDs: {len(orig_orders)}")
print(f"212393 unique order IDs: {len(new_orders_393)}")
print(f"Overlap: {len(orig_orders & new_orders_393)}")
print(f"Only in original: {len(orig_orders - new_orders_393)}")
print(f"Only in 212393: {len(new_orders_393 - orig_orders)}")
