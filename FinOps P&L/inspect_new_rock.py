import pandas as pd
import sys, io, re
from datetime import date as dt_date

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

usdt_f = r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1757030399_212385_0.csv.gz'
rock_f = r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1757030399_212384_0.csv.gz'

usdt = pd.read_csv(usdt_f, compression='gzip')
rock = pd.read_csv(rock_f, compression='gzip')

def parse_amt(val):
    m = re.search(r'([-\d.]+)', str(val))
    return float(m.group(1)) if m else 0.0

usdt['time'] = pd.to_datetime(usdt['time'])
rock['time'] = pd.to_datetime(rock['time'])

print(f"USDT file: {len(usdt)} rows")
print(f"ROCK file: {len(rock)} rows")

print(f"\nUSDT action types: {dict(usdt['action_desc'].value_counts())}")
print(f"ROCK action types: {dict(rock['action_desc'].value_counts())}")

print(f"\nUSDT date range: {usdt['time'].min()} to {usdt['time'].max()}")
print(f"ROCK date range: {rock['time'].min()} to {rock['time'].max()}")

rock_buys = rock[rock['action_desc'] == 'Buy'].copy()
rock_fees = rock[rock['action_desc'] == 'Trading Fees'].copy()
usdt_sells = usdt[usdt['action_desc'] == 'Sell'].copy()
usdt_deposits = usdt[usdt['action_desc'] != 'Sell']

rock_buys['ROCK'] = rock_buys['change_amount'].apply(parse_amt)
rock_fees['ROCK_Fee'] = rock_fees['change_amount'].apply(parse_amt)
usdt_sells['USDT'] = usdt_sells['change_amount'].apply(parse_amt).abs()

print(f"\n{'='*70}")
print(f"TOTALS (entire new file)")
print(f"{'='*70}")
print(f"ROCK buys:  {rock_buys['ROCK'].sum():>18,.2f} ({len(rock_buys)} fills)")
print(f"ROCK fees:  {rock_fees['ROCK_Fee'].sum():>18,.6f} ({len(rock_fees)} entries)")
print(f"USDT sells: {usdt_sells['USDT'].sum():>18,.2f} ({len(usdt_sells)} fills)")
print(f"Avg price:  {usdt_sells['USDT'].sum() / rock_buys['ROCK'].sum():>18,.8f} USDT/ROCK")

if len(usdt_deposits) > 0:
    print(f"\nNon-sell USDT entries: {len(usdt_deposits)}")
    print(usdt_deposits.head(10).to_string())

rock_buys['date'] = rock_buys['time'].dt.date
usdt_sells['date'] = usdt_sells['time'].dt.date

sep4 = dt_date(2025, 9, 4)
pre_sep_rock = rock_buys[rock_buys['date'] < sep4]
on_sep4_rock = rock_buys[rock_buys['date'] == sep4]

pre_sep_usdt = usdt_sells[usdt_sells['date'] < sep4]
on_sep4_usdt = usdt_sells[usdt_sells['date'] == sep4]

print(f"\n{'='*70}")
print(f"SPLIT: Pre-Sep 4 vs Sep 4 (overlap check)")
print(f"{'='*70}")
print(f"Pre-Sep 4 ROCK buys: {pre_sep_rock['ROCK'].sum():>16,.2f} ({len(pre_sep_rock)} fills)")
print(f"Sep 4 ROCK buys:     {on_sep4_rock['ROCK'].sum():>16,.2f} ({len(on_sep4_rock)} fills)")
print(f"Pre-Sep 4 USDT:      {pre_sep_usdt['USDT'].sum():>16,.2f} ({len(pre_sep_usdt)} fills)")
print(f"Sep 4 USDT:          {on_sep4_usdt['USDT'].sum():>16,.2f} ({len(on_sep4_usdt)} fills)")

# Daily breakdown of new data
daily_rock = rock_buys.groupby('date')['ROCK'].sum()
daily_usdt = usdt_sells.groupby('date')['USDT'].sum()
daily = pd.DataFrame({'ROCK': daily_rock, 'USDT': daily_usdt}).fillna(0)
daily['Price'] = daily['USDT'] / daily['ROCK']
daily['Cum_ROCK'] = daily['ROCK'].cumsum()
daily['Cum_USDT'] = daily['USDT'].cumsum()

print(f"\n{'='*70}")
print(f"DAILY BREAKDOWN (new data)")
print(f"{'='*70}")
print(f"{'Date':<14} {'ROCK':>16} {'USDT':>14} {'Price':>12} {'Cum ROCK':>18} {'Cum USDT':>14}")
for dt, row in daily.iterrows():
    marker = " *overlap*" if dt >= sep4 else ""
    print(f"{str(dt):<14} {row['ROCK']:>16,.2f} {row['USDT']:>14,.2f} {row['Price']:>12,.6f} {row['Cum_ROCK']:>18,.2f} {row['Cum_USDT']:>14,.2f}{marker}")

# Check the Sep 4 overlap against original data
print(f"\n{'='*70}")
print(f"OVERLAP ANALYSIS")
print(f"{'='*70}")
print(f"Original data Sep 4 ROCK: 57,168.66 (from prior analysis)")
print(f"New data Sep 4 ROCK:      {on_sep4_rock['ROCK'].sum():,.2f}")
print(f"These likely overlap - need to deduplicate by Order ID")

# Check order IDs
on_sep4_rock_orders = set(on_sep4_rock['action_data'].astype(str).str.strip())
print(f"\nNew data Sep 4 unique Order IDs: {len(on_sep4_rock_orders)}")

# Available amount at earliest point
earliest = rock.sort_values('time').iloc[0]
print(f"\nEarliest row in new ROCK data:")
print(f"  Time: {earliest['time']}")
print(f"  Amount: {earliest['amount']}")

latest = rock.sort_values('time').iloc[-1]
print(f"\nLatest row in new ROCK data:")
print(f"  Time: {latest['time']}")
print(f"  Amount: {latest['amount']}")

# Check for any non-buy/fee actions in ROCK
other_rock = rock[~rock['action_desc'].isin(['Buy', 'Trading Fees'])]
if len(other_rock) > 0:
    print(f"\nOther ROCK actions: {dict(other_rock['action_desc'].value_counts())}")
    print(other_rock.head(10).to_string())

# Also check for Deposit in USDT
print(f"\nAll USDT action types: {dict(usdt['action_desc'].value_counts())}")
