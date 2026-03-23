import pandas as pd
import sys, io, re
from datetime import date as dt_date

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def parse_amt(val):
    m = re.search(r'([-\d.]+)', str(val))
    return float(m.group(1)) if m else 0.0

f392 = pd.read_csv(r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1756684799_212392_0.csv.gz', compression='gzip')
f392['time'] = pd.to_datetime(f392['time'])

# Check what asset the Sell entries are in
sells = f392[f392['action_desc'] == 'Sell']
buys = f392[f392['action_desc'] == 'Buy']

# Check the actual text of change_amount for sells
sell_has_usdt = sells['change_amount'].str.contains('USDT', na=False)
sell_has_rock = sells['change_amount'].str.contains('ROCK', na=False)
print(f"Sells with USDT in change_amount: {sell_has_usdt.sum()}")
print(f"Sells with ROCK in change_amount: {sell_has_rock.sum()}")
print(f"Sells with neither: {(~sell_has_usdt & ~sell_has_rock).sum()}")

# Check buys
buy_has_rock = buys['change_amount'].str.contains('ROCK', na=False)
buy_has_usdt = buys['change_amount'].str.contains('USDT', na=False)
print(f"\nBuys with ROCK in change_amount: {buy_has_rock.sum()}")
print(f"Buys with USDT in change_amount: {buy_has_usdt.sum()}")

# So 212392 is a MIXED file - it has BOTH ROCK and USDT entries
# The "Buy" entries with ROCK = buying ROCK (the main program)
# The "Buy" entries with USDT = buying USDT back (the dust cleanup)
# The "Sell" entries with USDT = selling USDT to buy ROCK (the main program)
# The "Sell" entries with ROCK = selling ROCK to buy USDT (the reverse trades)

# May 16-18: these are ROCK sells (selling ROCK for USDT)
may16_18 = f392[(f392['time'].dt.date >= dt_date(2025,5,16)) & (f392['time'].dt.date <= dt_date(2025,5,18))]
print(f"\nMay 16-18 entries:")
for action in ['Buy', 'Sell', 'Trading Fees']:
    subset = may16_18[may16_18['action_desc'] == action]
    if len(subset) > 0:
        print(f"  {action}: {len(subset)} rows")
        print(f"    Sample: {subset.iloc[0]['change_amount']}")
        print(f"    Has ROCK: {subset['change_amount'].str.contains('ROCK', na=False).sum()}")
        print(f"    Has USDT: {subset['change_amount'].str.contains('USDT', na=False).sum()}")

# So for the ROCK purchase analysis, we need:
# - "Buy" entries where change_amount contains "ROCK" = ROCK purchased
# - "Sell" entries where change_amount contains "USDT" = USDT spent
# - Exclude "Buy" entries with USDT (those are USDT buybacks)
# - Exclude "Sell" entries with ROCK (those are ROCK sold back)

rock_buys = buys[buys['change_amount'].str.contains('ROCK', na=False)]
usdt_sells = sells[sells['change_amount'].str.contains('USDT', na=False)]
rock_sold = sells[sells['change_amount'].str.contains('ROCK', na=False)]
usdt_bought = buys[buys['change_amount'].str.contains('USDT', na=False)]

print(f"\n212392 CORRECT breakdown:")
print(f"  ROCK bought (Buy+ROCK): {len(rock_buys)} rows, {rock_buys['change_amount'].apply(parse_amt).sum():,.2f}")
print(f"  USDT spent (Sell+USDT): {len(usdt_sells)} rows, {usdt_sells['change_amount'].apply(parse_amt).abs().sum():,.2f}")
print(f"  ROCK sold back (Sell+ROCK): {len(rock_sold)} rows, {rock_sold['change_amount'].apply(parse_amt).abs().sum():,.2f}")
print(f"  USDT bought back (Buy+USDT): {len(usdt_bought)} rows, {usdt_bought['change_amount'].apply(parse_amt).sum():,.2f}")

# Now check 212393 and 212390
for fid, path in [('212393', r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1756684800_1766275199_212393_0.csv.gz'),
                   ('212390', r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1766188800_1772495999_212390_0.csv.gz')]:
    df = pd.read_csv(path, compression='gzip')
    df['time'] = pd.to_datetime(df['time'])
    buys = df[df['action_desc'] == 'Buy']
    sells = df[df['action_desc'] == 'Sell']
    rb = buys[buys['change_amount'].str.contains('ROCK', na=False)]
    us = sells[sells['change_amount'].str.contains('USDT', na=False)]
    rs = sells[sells['change_amount'].str.contains('ROCK', na=False)]
    ub = buys[buys['change_amount'].str.contains('USDT', na=False)]
    print(f"\n{fid}:")
    print(f"  ROCK bought: {len(rb)} rows, {rb['change_amount'].apply(parse_amt).sum():,.2f}")
    print(f"  USDT spent: {len(us)} rows, {us['change_amount'].apply(parse_amt).abs().sum():,.2f}")
    print(f"  ROCK sold: {len(rs)} rows, {rs['change_amount'].apply(parse_amt).abs().sum():,.2f}")
    print(f"  USDT bought: {len(ub)} rows, {ub['change_amount'].apply(parse_amt).sum():,.2f}")

# Now check 212384 (pure ROCK file)
f384 = pd.read_csv(r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1757030399_212384_0.csv.gz', compression='gzip')
buys384 = f384[f384['action_desc'] == 'Buy']
print(f"\n212384 (pure ROCK):")
print(f"  All buys have ROCK: {buys384['change_amount'].str.contains('ROCK', na=False).all()}")
print(f"  ROCK bought: {buys384['change_amount'].apply(parse_amt).sum():,.2f}")

# And 212385 (pure USDT file)
f385 = pd.read_csv(r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1757030399_212385_0.csv.gz', compression='gzip')
sells385 = f385[f385['action_desc'] == 'Sell']
print(f"\n212385 (pure USDT):")
print(f"  All sells have USDT: {sells385['change_amount'].str.contains('USDT', na=False).all()}")
print(f"  USDT spent: {sells385['change_amount'].apply(parse_amt).abs().sum():,.2f}")

# 212389 (USDT file for Dec-Jan)
f389 = pd.read_csv(r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1766275200_1772409599_212389_0.csv.gz', compression='gzip')
sells389 = f389[f389['action_desc'] == 'Sell']
print(f"\n212389 (pure USDT):")
print(f"  All sells have USDT: {sells389['change_amount'].str.contains('USDT', na=False).all()}")
print(f"  USDT spent: {sells389['change_amount'].apply(parse_amt).abs().sum():,.2f}")
