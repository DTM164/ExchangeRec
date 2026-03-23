"""Precise ROCK balance walk: bought + fees + transfers = ?"""
import pandas as pd, re

def parse_amt(val):
    m = re.search(r'([-\d.]+)', str(val))
    return float(m.group(1)) if m else 0.0

gz = {}
paths = {
    '212384': r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1757030399_212384_0.csv.gz',
    '212392': r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1756684799_212392_0.csv.gz',
    '212393': r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1756684800_1766275199_212393_0.csv.gz',
    '212390': r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1766188800_1772495999_212390_0.csv.gz',
}
for fid, path in paths.items():
    df = pd.read_csv(path, compression='gzip')
    if len(df) == 0:
        continue
    df['time'] = pd.to_datetime(df['time'])
    df['amt'] = df['change_amount'].apply(parse_amt)
    df['order_id'] = df['action_data'].astype(str).str.strip()
    df['action'] = df['action_desc'].str.strip()
    df['avail'] = df['amount'].apply(parse_amt)
    df['source'] = fid
    gz[fid] = df

# ROCK buys (deduplicated)
rock_src = []
for fid in ['212384', '212392', '212393', '212390']:
    df = gz[fid]
    buys = df[df['action'] == 'Buy'].copy()
    if fid in ('212392', '212393', '212390'):
        buys = buys[buys['change_amount'].str.contains('ROCK', na=False)]
    rock_src.append(buys[['time', 'amt', 'order_id', 'source']])
all_rock = pd.concat(rock_src, ignore_index=True)
all_rock = all_rock.drop_duplicates(subset=['time', 'amt', 'order_id'], keep='first')

# ROCK fees (deduplicated)
fee_src = []
for fid in ['212384', '212392', '212393', '212390']:
    df = gz[fid]
    fees = df[(df['action'] == 'Trading Fees') & (df['change_amount'].str.contains('ROCK', na=False))].copy()
    fee_src.append(fees[['time', 'amt', 'order_id', 'source']])
all_fees = pd.concat(fee_src, ignore_index=True)
all_fees = all_fees.drop_duplicates(subset=['time', 'amt', 'order_id'], keep='first')

# ROCK transfers (deduplicated)
xfer_src = []
for fid in ['212384', '212392', '212393', '212390']:
    df = gz[fid]
    xfers = df[(df['action'] == 'Subaccount Transfer') & (df['change_amount'].str.contains('ROCK', na=False))].copy()
    xfer_src.append(xfers[['time', 'amt', 'order_id', 'source', 'avail']])
all_xfers = pd.concat(xfer_src, ignore_index=True)
all_xfers = all_xfers.drop_duplicates(subset=['time', 'amt'], keep='first')

bought = all_rock['amt'].sum()
fees = all_fees['amt'].sum()
xferred = all_xfers['amt'].sum()

print(f"ROCK bought (precise):    {bought:>22,.6f}")
print(f"ROCK fees (precise):      {fees:>22,.6f}")
print(f"ROCK transfers (precise): {xferred:>22,.6f}")
print(f"Balance = bought+fees+xfers: {bought + fees + xferred:>22,.6f}")
print()

print("Transfer detail:")
for _, r in all_xfers.sort_values('time').iterrows():
    print(f"  {r['time']}  amt={r['amt']:>18,.6f}  avail_after={r['avail']:>14,.6f}  src={r['source']}")

# Check: what does the 'avail' (running balance) field show after the last transfer?
print("\n--- Last entries in each file (checking running balance) ---")
for fid in ['212384', '212393', '212390']:
    df = gz[fid]
    rock_entries = df[df['change_amount'].str.contains('ROCK', na=False)].sort_values('time')
    last = rock_entries.tail(3)
    print(f"\n{fid} - last 3 ROCK entries:")
    for _, r in last.iterrows():
        print(f"  {r['time']}  {r['action']:>20s}  amt={r['amt']:>16,.6f}  avail={r['avail']:>16,.6f}")

# Also check: are there any ROCK 'Sell' entries that represent actual ROCK sold (not USDT cost)?
print("\n--- Checking for ROCK Sell entries (ROCK leaving via sells, not transfers) ---")
for fid in ['212384', '212392', '212393', '212390']:
    df = gz[fid]
    sells = df[(df['action'] == 'Sell') & (df['change_amount'].str.contains('ROCK', na=False))]
    if len(sells) > 0:
        total = sells['amt'].sum()
        print(f"  {fid}: {len(sells)} ROCK Sell entries, total = {total:,.6f}")
    else:
        print(f"  {fid}: No ROCK Sell entries")
