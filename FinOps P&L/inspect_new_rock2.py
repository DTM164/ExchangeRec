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

# USDT deposits (funding the OTC account)
usdt_transfers = usdt[usdt['action_desc'] == 'Subaccount Transfer'].copy()
usdt_transfers['USDT'] = usdt_transfers['change_amount'].apply(parse_amt)
print("USDT Subaccount Transfers (deposits into OTC):")
print(f"{'Date':<22} {'Amount':>18} {'Running Available'}")
for _, row in usdt_transfers.sort_values('time').iterrows():
    avail = parse_amt(row['amount'])
    print(f"  {row['time']!s:<22} {row['USDT']:>18,.2f}   Available: {avail:>14,.2f}")
print(f"\n  Total USDT deposited: {usdt_transfers['USDT'].sum():>18,.2f}")

# USDT buy-backs (buying USDT with ROCK? or refunds?)
usdt_buys = usdt[usdt['action_desc'] == 'Buy'].copy()
usdt_buys['USDT'] = usdt_buys['change_amount'].apply(parse_amt)
usdt_fees = usdt[usdt['action_desc'] == 'Trading Fees'].copy()
usdt_fees['USDT'] = usdt_fees['change_amount'].apply(parse_amt)

print(f"\nUSDT Buys (buying USDT back): {usdt_buys['USDT'].sum():>18,.2f} across {len(usdt_buys)} fills")
print(f"USDT Trading Fees:             {usdt_fees['USDT'].sum():>18,.6f} across {len(usdt_fees)} fills")

# ROCK subaccount transfer (Jul 8 withdrawal)
rock_transfers = rock[rock['action_desc'] == 'Subaccount Transfer'].copy()
rock_transfers['ROCK'] = rock_transfers['change_amount'].apply(parse_amt)
print(f"\nROCK Subaccount Transfers:")
for _, row in rock_transfers.iterrows():
    print(f"  {row['time']} | {parse_amt(row['change_amount']):>18,.2f} ROCK | {row['additional_info']}")

# Full ROCK balance walk
rock_buys_only = rock[rock['action_desc'] == 'Buy'].copy()
rock_buys_only['ROCK'] = rock_buys_only['change_amount'].apply(parse_amt)
rock_fees_only = rock[rock['action_desc'] == 'Trading Fees'].copy()
rock_fees_only['ROCK'] = rock_fees_only['change_amount'].apply(parse_amt)

print(f"\n{'='*70}")
print(f"COMPLETE ROCK BALANCE WALK (new data file)")
print(f"{'='*70}")
print(f"ROCK bought (gross):     {rock_buys_only['ROCK'].sum():>18,.2f}")
print(f"ROCK fees:               {rock_fees_only['ROCK'].sum():>18,.6f}")
print(f"ROCK transferred out:    {rock_transfers['ROCK'].sum():>18,.2f}")
net = rock_buys_only['ROCK'].sum() + rock_fees_only['ROCK'].sum() + rock_transfers['ROCK'].sum()
print(f"Net ROCK remaining:      {net:>18,.2f}")

# The latest Available Amount
latest = rock.sort_values('time', ascending=False).iloc[0]
print(f"Available at end:        {parse_amt(latest['amount']):>18,.2f}")

# Now combine with original data to get FULL picture
# Original data: Sep 4 - Oct 1 (but Sep 4 overlaps)
# New data: May 23 - Sep 4
# Need to use: New data pre-Sep 4 + Original data Sep 4 - Oct 1

print(f"\n{'='*70}")
print(f"COMBINED PROGRAM TOTALS")
print(f"{'='*70}")

# Pre-Sep 4 from new data (exclude Sep 4 to avoid double-counting)
pre_sep_rock_buys = rock_buys_only[rock_buys_only['time'].dt.date < dt_date(2025, 9, 4)]
pre_sep_usdt_sells = usdt[usdt['action_desc'] == 'Sell'].copy()
pre_sep_usdt_sells['USDT'] = pre_sep_usdt_sells['change_amount'].apply(parse_amt).abs()
pre_sep_usdt_sells = pre_sep_usdt_sells[pre_sep_usdt_sells['time'].dt.date < dt_date(2025, 9, 4)]

pre_sep_fees = rock_fees_only[rock_fees_only['time'].dt.date < dt_date(2025, 9, 4)]

print(f"\nPhase 1: May 23 - Sep 3, 2025 (new data, pre-Sep 4)")
print(f"  ROCK bought (gross):   {pre_sep_rock_buys['ROCK'].sum():>18,.2f}")
print(f"  ROCK fees:             {pre_sep_fees['ROCK'].sum():>18,.6f}")
print(f"  USDT spent:            {pre_sep_usdt_sells['USDT'].sum():>18,.2f}")
if pre_sep_rock_buys['ROCK'].sum() > 0:
    print(f"  Avg price:             {pre_sep_usdt_sells['USDT'].sum()/pre_sep_rock_buys['ROCK'].sum():>18,.8f}")

print(f"\nPhase 1 sub-transfer: Jul 8, 2025")
print(f"  ROCK transferred out:  {rock_transfers['ROCK'].sum():>18,.2f}")

print(f"\nPhase 2: Sep 4 - Oct 1, 2025 (original CSV data)")
print(f"  ROCK bought (gross):   {'3,430,972.39':>18}")
print(f"  USDT spent:            {'101,654.81':>18}")
print(f"  Avg price:             {'0.02962857':>18}")

print(f"\nPhase 3: Dec 11, 2025 - Jan 2, 2026 (inferred from Main Account)")
print(f"  ROCK bought (est):     {'5,896,143.08':>18}")
print(f"  USDT spent:            unknown (no trade data)")

# USDT funding reconciliation
usdt_sells_all = usdt[usdt['action_desc'] == 'Sell'].copy()
usdt_sells_all['USDT'] = usdt_sells_all['change_amount'].apply(parse_amt).abs()

print(f"\n{'='*70}")
print(f"USDT FUNDING RECONCILIATION")
print(f"{'='*70}")
print(f"USDT deposited (subaccount transfers): {usdt_transfers['USDT'].sum():>14,.2f}")
print(f"USDT spent on ROCK (sells):            {usdt_sells_all['USDT'].sum():>14,.2f}")
print(f"USDT bought back:                      {usdt_buys['USDT'].sum():>14,.2f}")
print(f"USDT fees:                             {usdt_fees['USDT'].sum():>14,.6f}")
remaining = usdt_transfers['USDT'].sum() - usdt_sells_all['USDT'].sum() + usdt_buys['USDT'].sum() + usdt_fees['USDT'].sum()
print(f"USDT remaining (calc):                 {remaining:>14,.2f}")
print(f"USDT available (last row):             {parse_amt(usdt.sort_values('time', ascending=False).iloc[0]['amount']):>14,.2f}")

# Monthly breakdown for the full new dataset (pre-Sep 4 only)
pre_sep_rock_buys['month'] = pre_sep_rock_buys['time'].dt.to_period('M')
pre_sep_usdt_sells['month'] = pre_sep_usdt_sells['time'].dt.to_period('M')

m_rock = pre_sep_rock_buys.groupby('month')['ROCK'].sum()
m_usdt = pre_sep_usdt_sells.groupby('month')['USDT'].sum()
m_orders = pre_sep_rock_buys.groupby('month')['action_data'].nunique()
m_fills = pre_sep_rock_buys.groupby('month')['ROCK'].count()
monthly = pd.DataFrame({'ROCK': m_rock, 'USDT': m_usdt, 'Orders': m_orders, 'Fills': m_fills}).fillna(0)
monthly['Price'] = monthly['USDT'] / monthly['ROCK']

print(f"\n{'='*70}")
print(f"MONTHLY BREAKDOWN (Pre-Sep 4 new data)")
print(f"{'='*70}")
print(f"{'Month':<10} {'ROCK':>16} {'USDT':>14} {'Price':>12} {'Orders':>8} {'Fills':>8}")
for mo, row in monthly.iterrows():
    print(f"{str(mo):<10} {row['ROCK']:>16,.2f} {row['USDT']:>14,.2f} {row['Price']:>12,.6f} {row['Orders']:>8.0f} {row['Fills']:>8.0f}")
print(f"{'TOTAL':<10} {monthly['ROCK'].sum():>16,.2f} {monthly['USDT'].sum():>14,.2f} {monthly['USDT'].sum()/monthly['ROCK'].sum():>12,.6f} {monthly['Orders'].sum():>8.0f} {monthly['Fills'].sum():>8.0f}")
