"""Quick check: why 42,130 USDT fills vs 42,123 ROCK fills?"""
import pandas as pd, re

def parse_amt(val):
    m = re.search(r'([-\d.]+)', str(val))
    return float(m.group(1)) if m else 0.0

gz = {}
paths = {
    '212384': r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1757030399_212384_0.csv.gz',
    '212385': r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1757030399_212385_0.csv.gz',
    '212392': r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1756684799_212392_0.csv.gz',
    '212393': r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1756684800_1766275199_212393_0.csv.gz',
    '212390': r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1766188800_1772495999_212390_0.csv.gz',
    '212389': r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1766275200_1772409599_212389_0.csv.gz',
}
for fid, path in paths.items():
    df = pd.read_csv(path, compression='gzip')
    if len(df) == 0:
        continue
    df['time'] = pd.to_datetime(df['time'])
    df['amt'] = df['change_amount'].apply(parse_amt)
    df['order_id'] = df['action_data'].astype(str).str.strip()
    df['action'] = df['action_desc'].str.strip()
    df['source'] = fid
    gz[fid] = df

# Build ROCK buys (same logic as workbook)
rock_src = []
for fid in ['212384', '212392', '212393', '212390']:
    df = gz[fid]
    buys = df[df['action'] == 'Buy'].copy()
    if fid in ('212392', '212393', '212390'):
        buys = buys[buys['change_amount'].str.contains('ROCK', na=False)]
    rock_src.append(buys[['time', 'amt', 'order_id', 'source']])
all_rock = pd.concat(rock_src, ignore_index=True)
all_rock = all_rock.drop_duplicates(subset=['time', 'amt', 'order_id'], keep='first')

# Build USDT sells (same logic as workbook)
usdt_src = []
for fid in ['212385', '212389']:
    df = gz[fid]
    sells = df[df['action'] == 'Sell'][['time', 'amt', 'order_id', 'source']].copy()
    sells['amt'] = sells['amt'].abs()
    usdt_src.append(sells)
for fid in ['212392', '212393', '212390']:
    df = gz[fid]
    sells = df[(df['action'] == 'Sell') & (df['change_amount'].str.contains('USDT', na=False))].copy()
    if len(sells) > 0:
        sells = sells[['time', 'amt', 'order_id', 'source']].copy()
        sells['amt'] = sells['amt'].abs()
        usdt_src.append(sells)
all_usdt = pd.concat(usdt_src, ignore_index=True)
all_usdt = all_usdt.drop_duplicates(subset=['time', 'amt', 'order_id'], keep='first')

print(f"ROCK fills: {len(all_rock)}")
print(f"USDT fills: {len(all_usdt)}")
print(f"Difference: {len(all_usdt) - len(all_rock)}")

rock_oids = set(all_rock['order_id'].unique())
usdt_oids = set(all_usdt['order_id'].unique())
print(f"\nROCK unique orders: {len(rock_oids)}")
print(f"USDT unique orders: {len(usdt_oids)}")
print(f"Orders in USDT but not ROCK: {len(usdt_oids - rock_oids)}")
print(f"Orders in ROCK but not USDT: {len(rock_oids - usdt_oids)}")

extra_usdt_oids = usdt_oids - rock_oids
if extra_usdt_oids:
    print(f"\n--- Extra USDT-only order IDs ---")
    extra_rows = all_usdt[all_usdt['order_id'].isin(extra_usdt_oids)].sort_values('time')
    for _, r in extra_rows.iterrows():
        print(f"  {r['time']}  USDT={r['amt']:.2f}  oid={r['order_id']}  src={r['source']}")

# Check shared orders with different fill counts
rock_fills = all_rock.groupby('order_id').size()
usdt_fills = all_usdt.groupby('order_id').size()
shared = rock_oids & usdt_oids
mismatch = []
for oid in shared:
    rc = rock_fills.get(oid, 0)
    uc = usdt_fills.get(oid, 0)
    if rc != uc:
        mismatch.append((oid, rc, uc))

print(f"\nShared orders with different fill counts: {len(mismatch)}")
total_extra = sum(uc - rc for _, rc, uc in mismatch)
print(f"Net extra USDT fills from mismatches: {total_extra}")

if mismatch:
    mismatch.sort(key=lambda x: x[2] - x[1], reverse=True)
    print("\nTop mismatches (USDT has more fills):")
    for oid, rc, uc in mismatch[:20]:
        print(f"  oid={oid}  ROCK={rc}  USDT={uc}  diff={uc-rc}")
