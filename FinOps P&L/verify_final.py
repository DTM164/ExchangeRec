import pandas as pd
import sys, io, re
from datetime import date as dt_date

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def parse_amt(val):
    m = re.search(r'([-\d.]+)', str(val))
    return float(m.group(1)) if m else 0.0

# Load key files
f392 = pd.read_csv(r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1756684799_212392_0.csv.gz', compression='gzip')
f392['time'] = pd.to_datetime(f392['time'])
f392['amt'] = f392['change_amount'].apply(parse_amt)

# 212392 has ROCK Buys AND Sells
# The "Sell" in a ROCK file: what does it mean?
# Looking at the amounts: Sell amounts are small (matching USDT amounts from the USDT file)
# This means the ROCK file is a COMBINED ledger showing both sides of the trade

# Let's check: do the "Sell" amounts in 212392 match USDT amounts?
rock_sells = f392[f392['action_desc'] == 'Sell']
rock_buys = f392[f392['action_desc'] == 'Buy']

# The Sell amounts in ROCK file: are they USDT values or ROCK values?
print("212392 ROCK file 'Sell' entries - checking what they represent:")
print(f"  Sample sells:")
for _, row in rock_sells.head(10).iterrows():
    print(f"    {row['time']} | change: {row['change_amount']} | balance: {row['amount']}")

# The change_amount for sells shows USDT values (e.g., "-27.16007360 USDT")
# The balance (amount) also shows USDT (e.g., "29737.72911200 USDT")
# So 212392 is a MIXED ledger: ROCK buys show ROCK, sells show USDT cost

print(f"\n  Sell change_amount contains 'USDT': {rock_sells['change_amount'].str.contains('USDT').all()}")
print(f"  Buy change_amount contains 'ROCK': {rock_buys['change_amount'].str.contains('ROCK').all()}")

# So the "Buy" entries in 212392 are ROCK amounts
# The "Sell" entries in 212392 are USDT amounts (the cost side)
# This means 212392 is the COMPLETE ledger for the OTC account

# Now check: does 212392 Buy total match 212384 Buy total for overlapping period?
f384 = pd.read_csv(r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1757030399_212384_0.csv.gz', compression='gzip')
f384['time'] = pd.to_datetime(f384['time'])
f384['amt'] = f384['change_amount'].apply(parse_amt)
f384_buys = f384[f384['action_desc'] == 'Buy']

print(f"\n212384 ROCK Buys: {f384_buys['amt'].sum():,.2f} (May 23 - Sep 4)")
print(f"212392 ROCK Buys: {rock_buys['amt'].sum():,.2f} (May 2 - Aug 31)")

# 212392 ends Aug 31, 212384 goes to Sep 4
# So 212384 has Sep 1-4 data that 212392 doesn't
# And 212392 has May 2-22 data that 212384 doesn't (but 212384 starts May 23)

# Check: does 212392 have May 16-18 buys?
early_buys = rock_buys[rock_buys['time'].dt.date < dt_date(2025, 5, 23)]
print(f"\n212392 buys before May 23: {len(early_buys)} rows, {early_buys['amt'].sum():,.2f} ROCK")
for dt in sorted(early_buys['time'].dt.date.unique()):
    day = early_buys[early_buys['time'].dt.date == dt]
    print(f"  {dt}: {day['amt'].sum():,.2f} ROCK ({len(day)} fills)")

# These May 16-18 buys are REAL buys (before the main program started May 23)
# The sells on those dates are the USDT cost

# Now let's check 212393 more carefully
f393 = pd.read_csv(r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1756684800_1766275199_212393_0.csv.gz', compression='gzip')
f393['time'] = pd.to_datetime(f393['time'])
f393['amt'] = f393['change_amount'].apply(parse_amt)
f393_buys = f393[f393['action_desc'] == 'Buy']
f393_sells = f393[f393['action_desc'] == 'Sell']

print(f"\n212393 Buy change_amount contains 'ROCK': {f393_buys['change_amount'].str.contains('ROCK').all()}")
print(f"212393 Sell change_amount contains 'USDT': {f393_sells['change_amount'].str.contains('USDT').all()}")

# Check Sep 26 - Oct 1 data (new orders not in original CSV)
f393_buys_late = f393_buys[f393_buys['time'].dt.date >= dt_date(2025, 9, 26)]
f393_sells_late = f393_sells[f393_sells['time'].dt.date >= dt_date(2025, 9, 26)]
print(f"\n212393 Sep 26 - Oct 1 ROCK Buys: {f393_buys_late['amt'].sum():,.2f}")
print(f"212393 Sep 26 - Oct 1 USDT Sells: {f393_sells_late['amt'].abs().sum():,.2f}")

# These are the orders that were in 212393 but not in original CSV
# Original CSV had 802 orders, 212393 has 2045 -- the extra 1243 are Sep 2-3 + Sep 26 - Oct 1

# Now compute the CORRECT grand totals
# ROCK buys: 212392 (May 2 - Aug 31) + 212384 (Sep 1-4 only, not in 212392) + 212393 (Sep 2 - Oct 1, dedup with 212384) + 212390 (Dec 29 - Jan 2)

# Actually the simplest approach: use all files, dedup by (order_id, time, amount)
# The "Buy" action in ROCK files = ROCK purchased
# The "Sell" action in ROCK files = USDT spent (NOT ROCK sold)

print(f"\n{'='*70}")
print("CORRECT INTERPRETATION:")
print(f"{'='*70}")
print("In the ROCK purse-log files:")
print("  'Buy' entries = ROCK received (positive ROCK amounts)")
print("  'Sell' entries = USDT paid (shown as USDT amounts, NOT ROCK)")
print("  'Trading Fees' = ROCK fees deducted")
print("  'Subaccount Transfer' = ROCK or USDT transfers")
print()
print("The 'Sell' entries in ROCK files are NOT selling ROCK back.")
print("They are the USDT cost side of the same OTC trade.")
print("Each trade has: Buy (ROCK in) + Sell (USDT out) + Fee (ROCK deducted)")

# Verify: for a given order, Buy ROCK amount and Sell USDT amount should match
# the USDT file's Sell amount
sample_order = f393_buys.iloc[0]['action_data']
print(f"\nSample order: {sample_order}")
buy_row = f393_buys[f393_buys['action_data'] == sample_order].iloc[0]
sell_row = f393_sells[f393_sells['action_data'] == sample_order].iloc[0]
print(f"  Buy: {buy_row['change_amount']}")
print(f"  Sell: {sell_row['change_amount']}")

# Load USDT file for same period
f385 = pd.read_csv(r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1757030399_212385_0.csv.gz', compression='gzip')
f385['time'] = pd.to_datetime(f385['time'])
f385_sells = f385[f385['action_desc'] == 'Sell']
# Check if this order exists in USDT file
usdt_match = f385_sells[f385_sells['action_data'].astype(str).str.strip() == str(sample_order).strip()]
if len(usdt_match) > 0:
    print(f"  USDT file match: {usdt_match.iloc[0]['change_amount']}")
else:
    print(f"  Not in USDT file (212385 ends before this order)")
