import pandas as pd
import sys, io, re

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def parse_amt(val):
    m = re.search(r'([-\d.]+)', str(val))
    return float(m.group(1)) if m else 0.0

# Load 212385 (pure USDT file) to get exact USDT reconciliation
f385 = pd.read_csv(r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1757030399_212385_0.csv.gz', compression='gzip')
f385['time'] = pd.to_datetime(f385['time'])
f385['amt'] = f385['change_amount'].apply(parse_amt)

print("212385 (USDT file) - Complete breakdown:")
for action in f385['action_desc'].unique():
    subset = f385[f385['action_desc'] == action]
    total = subset['amt'].sum()
    print(f"  {action}: {len(subset)} rows, total: {total:,.4f}")

# Check the USDT fees more carefully
fees = f385[f385['action_desc'] == 'Trading Fees']
print(f"\nUSDT Fees detail:")
print(f"  Total: {fees['amt'].sum():,.6f}")
print(f"  Has USDT in change: {fees['change_amount'].str.contains('USDT', na=False).sum()}")
print(f"  Has SGB in change: {fees['change_amount'].str.contains('SGB', na=False).sum()}")
print(f"  Sample: {fees.head(3)['change_amount'].tolist()}")

# Check the USDT buys (buybacks)
buys = f385[f385['action_desc'] == 'Buy']
print(f"\nUSDT Buys (buybacks):")
print(f"  Total: {buys['amt'].sum():,.6f}")
print(f"  Sample: {buys.head(3)['change_amount'].tolist()}")

# Check USDT deposits
deps = f385[f385['action_desc'] == 'Subaccount Transfer']
print(f"\nUSDT Deposits:")
for _, row in deps.iterrows():
    print(f"  {row['time']} | {row['change_amount']} | bal: {row['amount']}")

# Now check 212389 (USDT file for Dec-Jan)
f389 = pd.read_csv(r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1766275200_1772409599_212389_0.csv.gz', compression='gzip')
f389['time'] = pd.to_datetime(f389['time'])
f389['amt'] = f389['change_amount'].apply(parse_amt)

print(f"\n212389 (USDT file Dec-Jan) - Complete breakdown:")
for action in f389['action_desc'].unique():
    subset = f389[f389['action_desc'] == action]
    total = subset['amt'].sum()
    print(f"  {action}: {len(subset)} rows, total: {total:,.4f}")

# USDT deposits from 212389
deps389 = f389[f389['action_desc'] == 'Subaccount Transfer']
print(f"\n212389 USDT Deposits:")
for _, row in deps389.iterrows():
    print(f"  {row['time']} | {row['change_amount']} | bal: {row['amount']}")

# Now check USDT deposits from mixed files
for fid, path in [
    ('212392', r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1756684799_212392_0.csv.gz'),
    ('212393', r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1756684800_1766275199_212393_0.csv.gz'),
    ('212390', r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1766188800_1772495999_212390_0.csv.gz'),
]:
    df = pd.read_csv(path, compression='gzip')
    df['time'] = pd.to_datetime(df['time'])
    xfers = df[(df['action_desc'] == 'Subaccount Transfer') & (df['change_amount'].str.contains('USDT', na=False))]
    if len(xfers) > 0:
        print(f"\n{fid} USDT transfers:")
        for _, row in xfers.iterrows():
            print(f"  {row['time']} | {row['change_amount']} | bal: {row['amount']}")

# Full USDT reconciliation using 212385 balance
# Last entry in 212385 should show final balance
last_385 = f385.sort_values('time').iloc[-1]
first_385 = f385.sort_values('time').iloc[0]
print(f"\n212385 first entry: {first_385['time']} | {first_385['change_amount']} | bal: {first_385['amount']}")
print(f"212385 last entry: {last_385['time']} | {last_385['change_amount']} | bal: {last_385['amount']}")

# 212389 balance
last_389 = f389.sort_values('time').iloc[-1]
first_389 = f389.sort_values('time').iloc[0]
print(f"\n212389 first entry: {first_389['time']} | {first_389['change_amount']} | bal: {first_389['amount']}")
print(f"212389 last entry: {last_389['time']} | {last_389['change_amount']} | bal: {last_389['amount']}")
