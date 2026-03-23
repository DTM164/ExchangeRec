import pandas as pd
import sys, io, re

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def parse_amt(val):
    m = re.search(r'([-\d.]+)', str(val))
    return float(m.group(1)) if m else 0.0

gz_paths = {
    '212384': r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1757030399_212384_0.csv.gz',
    '212385': r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1757030399_212385_0.csv.gz',
    '212392': r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1756684799_212392_0.csv.gz',
    '212393': r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1756684800_1766275199_212393_0.csv.gz',
    '212390': r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1766188800_1772495999_212390_0.csv.gz',
    '212389': r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1766275200_1772409599_212389_0.csv.gz',
}
gz = {}
for fid, path in gz_paths.items():
    df = pd.read_csv(path, compression='gzip')
    if len(df) == 0: continue
    df['time'] = pd.to_datetime(df['time'])
    df['amt'] = df['change_amount'].apply(parse_amt)
    df['order_id'] = df['action_data'].astype(str).str.strip()
    df['action'] = df['action_desc'].str.strip()
    gz[fid] = df

# Build ROCK buys (filtered)
rock_sources = []
for fid in ['212384', '212392', '212393', '212390']:
    df = gz[fid]
    buys = df[df['action'] == 'Buy'].copy()
    if fid in ('212392', '212393', '212390'):
        buys = buys[buys['change_amount'].str.contains('ROCK', na=False)]
    buys = buys[['time', 'amt', 'order_id']].copy()
    buys['source'] = fid
    rock_sources.append(buys)

all_rock = pd.concat(rock_sources, ignore_index=True)
all_rock['src_priority'] = all_rock['source'].map({'212393': 1, '212392': 2, '212390': 3, '212384': 4})
all_rock = all_rock.sort_values(['order_id', 'time', 'src_priority'])
rock_dedup = all_rock.drop_duplicates(subset=['order_id', 'time', 'amt'], keep='first')

# Build USDT sells (filtered)
usdt_sources = []
for fid in ['212385', '212389']:
    df = gz[fid]
    sells = df[df['action'] == 'Sell'].copy()
    sells = sells[['time', 'amt', 'order_id']].copy()
    sells['amt'] = sells['amt'].abs()
    sells['source'] = fid
    usdt_sources.append(sells)
for fid in ['212392', '212393', '212390']:
    df = gz[fid]
    sells = df[(df['action'] == 'Sell') & (df['change_amount'].str.contains('USDT', na=False))].copy()
    sells = sells[['time', 'amt', 'order_id']].copy()
    sells['amt'] = sells['amt'].abs()
    sells['source'] = fid
    usdt_sources.append(sells)

all_usdt = pd.concat(usdt_sources, ignore_index=True)
all_usdt['src_priority'] = all_usdt['source'].map({'212385': 1, '212389': 2, '212393': 3, '212392': 4, '212390': 5})
all_usdt = all_usdt.sort_values(['order_id', 'time', 'src_priority'])
usdt_dedup = all_usdt.drop_duplicates(subset=['order_id', 'time', 'amt'], keep='first')

print(f"ROCK fills: {len(rock_dedup)}")
print(f"USDT fills: {len(usdt_dedup)}")

# Find orders in USDT but not in ROCK
rock_orders = set(rock_dedup['order_id'].unique())
usdt_orders = set(usdt_dedup['order_id'].unique())
only_usdt = usdt_orders - rock_orders
only_rock = rock_orders - usdt_orders

print(f"\nOrders only in USDT: {len(only_usdt)}")
for oid in sorted(only_usdt):
    rows = usdt_dedup[usdt_dedup['order_id'] == oid]
    print(f"  {oid}: {len(rows)} fills, {rows['amt'].sum():,.2f} USDT, {rows['time'].min()}, src: {rows['source'].unique()}")

print(f"\nOrders only in ROCK: {len(only_rock)}")
for oid in sorted(only_rock):
    rows = rock_dedup[rock_dedup['order_id'] == oid]
    print(f"  {oid}: {len(rows)} fills, {rows['amt'].sum():,.2f} ROCK, {rows['time'].min()}, src: {rows['source'].unique()}")

# ROCK balance walk
total_rock_bought = rock_dedup['amt'].sum()
total_xfer_out = 9447858.258960 + 100.0 + 9976551.711836 + 5896143.789046
fees = 21189.860460
remaining = total_rock_bought - total_xfer_out - fees
print(f"\nROCK Balance Walk:")
print(f"  Bought:       {total_rock_bought:>18,.2f}")
print(f"  Transferred:  {total_xfer_out:>18,.2f}")
print(f"  Fees:         {fees:>18,.6f}")
print(f"  Remaining:    {remaining:>18,.2f}")

# USDT balance walk
total_usdt_spent = usdt_dedup['amt'].sum()
total_usdt_in = 998400.00
usdt_bb = 15658.53
remaining_usdt = total_usdt_in - total_usdt_spent + usdt_bb
print(f"\nUSDT Balance Walk:")
print(f"  Deposited:    {total_usdt_in:>18,.2f}")
print(f"  Spent:        {total_usdt_spent:>18,.2f}")
print(f"  Buyback:      {usdt_bb:>18,.2f}")
print(f"  Remaining:    {remaining_usdt:>18,.2f}")
