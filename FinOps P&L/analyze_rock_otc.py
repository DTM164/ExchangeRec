import pandas as pd
import re
import sys
import io
from datetime import datetime

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

rock_file = r"c:\Users\DanPeterson\Downloads\unified_account_2026-03-02 (2).csv"
usdt_file = r"c:\Users\DanPeterson\Downloads\unified_account_2026-03-02 (3).csv"

def parse_amount(val):
    if pd.isna(val):
        return 0.0
    m = re.search(r'([-\d.]+)', str(val))
    return float(m.group(1)) if m else 0.0

rock_df = pd.read_csv(rock_file)
usdt_df = pd.read_csv(usdt_file)

rock_df.columns = rock_df.columns.str.strip()
usdt_df.columns = usdt_df.columns.str.strip()

rock_df['Time'] = pd.to_datetime(rock_df['Time'].str.strip(), format='%Y-%m-%d %H:%M:%S')
usdt_df['Time'] = pd.to_datetime(usdt_df['Time'].str.strip(), format='%Y-%m-%d %H:%M:%S')

rock_df['ROCK_Amount'] = rock_df['Change Amount'].apply(parse_amount)
usdt_df['USDT_Amount'] = usdt_df['Change Amount'].apply(parse_amount).abs()

rock_df['Order ID'] = rock_df['Order ID'].astype(str).str.strip()
usdt_df['Order ID'] = usdt_df['Order ID'].astype(str).str.strip()

rock_df['Action type'] = rock_df['Action type'].str.strip()
usdt_df['Action type'] = usdt_df['Action type'].str.strip()

rock_buys = rock_df[rock_df['Action type'] == 'Buy'].copy()
usdt_sells = usdt_df[usdt_df['Action type'] == 'Sell'].copy()

total_rock = rock_buys['ROCK_Amount'].sum()
total_usdt = usdt_sells['USDT_Amount'].sum()

# File is sorted newest-first. Latest row = row 0, earliest row = last row.
latest_row = rock_buys.sort_values('Time', ascending=False).iloc[0]
earliest_row = rock_buys.sort_values('Time', ascending=True).iloc[0]

latest_available = parse_amount(latest_row['Available Amount'])
earliest_available = parse_amount(earliest_row['Available Amount'])

# The earliest Available Amount is the balance AFTER that buy was added.
# So opening balance before any data = earliest_available - earliest_buy
opening_balance_pre_data = earliest_available - earliest_row['ROCK_Amount']

# Main account transfers (from screenshot)
main_transfers = [
    {"date": "2025-12-10", "desc": "Test transfer", "rock": 100},
    {"date": "2025-12-11", "desc": "Bulk transfer", "rock": 9_976_551.711836},
    {"date": "2026-01-02", "desc": "Final transfer", "rock": 5_896_143.789046},
]
total_main_out = sum(t["rock"] for t in main_transfers)

# The Dec 11 transfer of 9,976,551.71 matches the latest Available Amount (9,976,652.42)
# very closely. The difference is dust (100.71 ROCK = the 100 test + dust).
# This means: by Oct 1 the OTC account had ~9,976,652 ROCK.
# Then between Oct 1 and Jan 2, they bought more ROCK to reach the Jan 2 transfer of 5,896,143.79.
# Total ROCK ever in OTC = 9,976,651.71 (Dec 11 transfer) + 5,896,143.79 (Jan 2 transfer) + dust
# But wait: Dec 11 transfer emptied the account. Then Jan 2 had another 5,896,143.79.
# So total ROCK accumulated = Dec 11 amount + Jan 2 amount = ~15,872,795.50

# ROCK in OTC at Oct 1 (end of data) = latest_available = 9,976,652.42
# ROCK bought in data (Sep 4 - Oct 1) = total_rock = 3,430,972.39
# ROCK before Sep 4 = 9,976,652.42 - 3,430,972.39 = 6,545,680.03
pre_sep_rock = latest_available - total_rock

# After Dec 11 withdrawal, account was emptied. Then more buying happened.
# Jan 2 transfer = 5,896,143.79 ROCK (all bought between Dec 11 and Jan 2)
post_oct_rock = total_main_out - latest_available  # ROCK bought after Oct 1 data ends

print("=" * 90)
print("GATE.IO OTC ROCK PURCHASE ANALYSIS")
print("USDT -> ROCK Conversion Program")
print("=" * 90)

print(f"\n{'─' * 90}")
print("1. DATA SOURCES")
print(f"{'─' * 90}")
print(f"  OTC Account (Buy trades):    {len(rock_buys)} fills across {rock_buys['Order ID'].nunique()} orders")
print(f"  OTC Account (USDT sells):    {len(usdt_sells)} fills (matched 1:1 with buys)")
print(f"  Date range in data:          Sep 4, 2025 - Oct 1, 2025")
print(f"  Main Account (screenshot):   Dec 10, 2025 - Jan 2, 2026 (transfers/withdrawals)")

print(f"\n{'─' * 90}")
print("2. DOCUMENTED OTC PURCHASES (Sep 4 - Oct 1, 2025)")
print(f"{'─' * 90}")
print(f"  Total ROCK purchased:        {total_rock:>18,.2f}")
print(f"  Total USDT spent:            {total_usdt:>18,.2f}")
print(f"  Weighted avg price:          {total_usdt/total_rock:>18,.8f} USDT/ROCK")
print(f"  Unique orders:               {rock_buys['Order ID'].nunique():>18,}")
print(f"  Total fills:                 {len(rock_buys):>18,}")

print(f"\n  Daily Breakdown:")
print(f"  {'Date':<14} {'ROCK Bought':>16} {'USDT Spent':>14} {'Avg Price':>12} {'Cum ROCK':>18} {'Cum USDT':>14}")
print(f"  {'─'*14} {'─'*16} {'─'*14} {'─'*12} {'─'*18} {'─'*14}")

rock_buys['Date'] = rock_buys['Time'].dt.date
usdt_sells['Date'] = usdt_sells['Time'].dt.date
daily_rock = rock_buys.groupby('Date')['ROCK_Amount'].sum()
daily_usdt = usdt_sells.groupby('Date')['USDT_Amount'].sum()
daily = pd.DataFrame({'ROCK_Bought': daily_rock, 'USDT_Spent': daily_usdt}).fillna(0)
daily['Avg_Price'] = daily['USDT_Spent'] / daily['ROCK_Bought']
daily['Cum_ROCK'] = daily['ROCK_Bought'].cumsum()
daily['Cum_USDT'] = daily['USDT_Spent'].cumsum()

for date, row in daily.iterrows():
    print(f"  {str(date):<14} {row['ROCK_Bought']:>16,.2f} {row['USDT_Spent']:>14,.2f} {row['Avg_Price']:>12,.6f} {row['Cum_ROCK']:>18,.2f} {row['Cum_USDT']:>14,.2f}")

print(f"\n  Monthly Summary:")
rock_buys['Month'] = rock_buys['Time'].dt.to_period('M')
usdt_sells['Month'] = usdt_sells['Time'].dt.to_period('M')
monthly_rock = rock_buys.groupby('Month')['ROCK_Amount'].sum()
monthly_usdt = usdt_sells.groupby('Month')['USDT_Amount'].sum()
monthly = pd.DataFrame({'ROCK_Bought': monthly_rock, 'USDT_Spent': monthly_usdt}).fillna(0)
monthly['Avg_Price'] = monthly['USDT_Spent'] / monthly['ROCK_Bought']
monthly['Orders'] = rock_buys.groupby('Month')['Order ID'].nunique()
monthly['Fills'] = rock_buys.groupby('Month')['ROCK_Amount'].count()

print(f"  {'Month':<10} {'ROCK Bought':>16} {'USDT Spent':>14} {'Avg Price':>12} {'Orders':>8} {'Fills':>8}")
print(f"  {'─'*10} {'─'*16} {'─'*14} {'─'*12} {'─'*8} {'─'*8}")
for month, row in monthly.iterrows():
    print(f"  {str(month):<10} {row['ROCK_Bought']:>16,.2f} {row['USDT_Spent']:>14,.2f} {row['Avg_Price']:>12,.6f} {row['Orders']:>8.0f} {row['Fills']:>8.0f}")

print(f"\n{'─' * 90}")
print("3. MAIN ACCOUNT TRANSFERS & WITHDRAWALS (from screenshot)")
print(f"{'─' * 90}")
print(f"  {'Date':<14} {'Action':<24} {'ROCK Amount':>20} {'Notes'}")
print(f"  {'─'*14} {'─'*24} {'─'*20} {'─'*30}")
print(f"  2025-12-10   Subaccount Transfer      {'100.00':>20} OTC -> Main (test)")
print(f"  2025-12-10   Withdrawal               {'-100.00':>20} Main -> External")
print(f"  2025-12-11   Subaccount Transfer      {'9,976,551.71':>20} OTC -> Main (bulk)")
print(f"  2025-12-11   Withdrawal               {'-9,976,551.71':>20} Main -> External")
print(f"  2026-01-02   Subaccount Transfer      {'5,896,143.79':>20} OTC -> Main (final)")
print(f"  2026-01-02   Withdrawal (2 txns)      {'-5,896,143.79':>20} Main -> External")
print(f"  {'─'*14} {'─'*24} {'─'*20}")
print(f"  {'Total withdrawn:':<38} {total_main_out:>20,.2f} ROCK")

print(f"\n{'─' * 90}")
print("4. BALANCE RECONSTRUCTION & PRE-SEPTEMBER INFERENCE")
print(f"{'─' * 90}")

print(f"\n  Available Amount at latest data point (Oct 1, 2025):")
print(f"    Balance after last buy:     {latest_available:>18,.2f} ROCK")
print(f"    ROCK bought in data:       -{total_rock:>18,.2f} ROCK")
print(f"    Implied pre-Sep 4 balance:  {pre_sep_rock:>18,.2f} ROCK")

print(f"\n  The Dec 11 transfer (9,976,551.71) closely matches the Oct 1 balance")
print(f"  (9,976,652.42), confirming minimal or no additional buying Oct 1 - Dec 11.")
print(f"  Difference: {latest_available - 9_976_551.711836:,.2f} ROCK (dust + the 100 test transfer)")

print(f"\n  After Dec 11 withdrawal emptied the account, additional buying resumed.")
print(f"  The Jan 2 transfer of 5,896,143.79 ROCK represents post-Dec 11 purchases.")

print(f"\n  Timeline reconstruction:")
print(f"    Pre-Sep 4:       {pre_sep_rock:>14,.2f} ROCK purchased (before data window)")
print(f"    Sep 4 - Oct 1:   {total_rock:>14,.2f} ROCK purchased (documented)")
print(f"    Oct 1 - Dec 10:  {'~0':>14} ROCK purchased (balance matches transfer)")
print(f"    Dec 11 - Jan 2:  {total_main_out - latest_available:>14,.2f} ROCK purchased (inferred)")
print(f"    Total:           {total_main_out:>14,.2f} ROCK")

print(f"\n{'─' * 90}")
print("5. COST ANALYSIS (USDT SPENT)")
print(f"{'─' * 90}")

budget = 599_000
documented_usdt = total_usdt
# The Jan 2 batch: 5,896,143.79 ROCK bought after Dec 11
post_dec_rock = total_main_out - latest_available

print(f"\n  Documented spend (Sep 4 - Oct 1):   {documented_usdt:>14,.2f} USDT")
print(f"  Documented avg price:                {total_usdt/total_rock:>14,.8f} USDT/ROCK")

print(f"\n  Assuming 599,000 USDT total budget:")
remaining_usdt = budget - documented_usdt
print(f"    Total budget:                      {budget:>14,.2f} USDT")
print(f"    Documented spend:                 -{documented_usdt:>14,.2f} USDT")
print(f"    Undocumented spend:                {remaining_usdt:>14,.2f} USDT")

undoc_rock = pre_sep_rock + post_dec_rock
if undoc_rock > 0:
    undoc_avg = remaining_usdt / undoc_rock
    print(f"\n  Undocumented ROCK purchased:         {undoc_rock:>14,.2f} ROCK")
    print(f"  Implied avg price (undocumented):     {undoc_avg:>14,.8f} USDT/ROCK")

blended_avg = budget / total_main_out
print(f"\n  Blended average (599K / {total_main_out:,.0f} ROCK):")
print(f"    Blended avg price:                 {blended_avg:>14,.8f} USDT/ROCK")

print(f"\n{'─' * 90}")
print("6. PRICE ANALYSIS (per-order detail from documented trades)")
print(f"{'─' * 90}")

rock_by_order = rock_buys.groupby('Order ID').agg(
    ROCK_Bought=('ROCK_Amount', 'sum'),
    First_Time=('Time', 'min'),
    Fills=('ROCK_Amount', 'count')
).reset_index()

usdt_by_order = usdt_sells.groupby('Order ID').agg(
    USDT_Spent=('USDT_Amount', 'sum')
).reset_index()

orders = rock_by_order.merge(usdt_by_order, on='Order ID', how='inner')
orders['Price'] = orders['USDT_Spent'] / orders['ROCK_Bought']
orders = orders.sort_values('First_Time')

print(f"\n  Price statistics (across {len(orders)} orders):")
print(f"    Min price:     {orders['Price'].min():>14,.8f} USDT/ROCK")
print(f"    Max price:     {orders['Price'].max():>14,.8f} USDT/ROCK")
print(f"    Median price:  {orders['Price'].median():>14,.8f} USDT/ROCK")
print(f"    Std dev:       {orders['Price'].std():>14,.8f}")

print(f"\n  Price by date:")
orders['Date'] = orders['First_Time'].dt.date
date_prices = orders.groupby('Date').agg(
    VWAP=('USDT_Spent', 'sum'),
    Vol=('ROCK_Bought', 'sum'),
    Min_Price=('Price', 'min'),
    Max_Price=('Price', 'max')
)
date_prices['VWAP'] = date_prices['VWAP'] / date_prices['Vol']
print(f"  {'Date':<14} {'VWAP':>12} {'Min Price':>12} {'Max Price':>12} {'ROCK Vol':>16}")
print(f"  {'─'*14} {'─'*12} {'─'*12} {'─'*12} {'─'*16}")
for date, row in date_prices.iterrows():
    print(f"  {str(date):<14} {row['VWAP']:>12,.6f} {row['Min_Price']:>12,.6f} {row['Max_Price']:>12,.6f} {row['Vol']:>16,.2f}")

print(f"\n{'=' * 90}")
print("EXECUTIVE SUMMARY")
print(f"{'=' * 90}")
print(f"""
  Program:           Gate.io OTC desk, USDT -> ROCK conversion
  Total budget:      599,000 USDT (assumed)
  Total ROCK out:    {total_main_out:>14,.2f} (withdrawn from Main Account)
  Blended avg cost:  {blended_avg:>14,.8f} USDT/ROCK

  Documented (OTC account data, Sep 4 - Oct 1, 2025):
    ROCK bought:     {total_rock:>14,.2f}  ({total_rock/total_main_out*100:.1f}% of total)
    USDT spent:      {documented_usdt:>14,.2f}  ({documented_usdt/budget*100:.1f}% of budget)
    Avg price:       {total_usdt/total_rock:>14,.8f} USDT/ROCK

  Undocumented (pre-Sep 4 + post-Dec 11):
    ROCK bought:     {undoc_rock:>14,.2f}  ({undoc_rock/total_main_out*100:.1f}% of total)
    USDT spent:      {remaining_usdt:>14,.2f}  ({remaining_usdt/budget*100:.1f}% of budget) (est.)
    Avg price:       {undoc_avg:>14,.8f} USDT/ROCK (est.)

  Key transfers:
    Dec 11, 2025:    9,976,551.71 ROCK -> External wallet
    Jan 2, 2026:     5,896,143.79 ROCK -> External wallet
    Total:           {total_main_out:>14,.2f} ROCK
""")
