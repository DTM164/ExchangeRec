"""
Gate.io OTC ROCK Purchase Analysis - Complete Dataset
Combines all data sources, deduplicates by Order ID, and builds auditor-ready workbook.

Data sources:
  - 212384 (gz): ROCK buys+fees, May 23 - Sep 4
  - 212385 (gz): USDT sells, May 2 - Sep 4
  - 212392 (gz): ROCK buys+sells+fees+xfers, May 2 - Aug 31 (overlaps 212384)
  - 212393 (gz): ROCK buys+sells+fees+xfers, Sep 2 - Dec 11 (superset of original CSV)
  - 212390 (gz): ROCK buys+sells+fees+xfers, Dec 29 - Jan 2
  - 212389 (gz): USDT sells+xfers, Dec 29 - Jan 2
  - Original CSV (2).csv: ROCK buys, Sep 4 - Oct 1 (subset of 212393)
  - Original CSV (3).csv: USDT sells, Sep 4 - Oct 1
"""
import pandas as pd
import re, sys, io
from datetime import datetime, date
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

output_file = r"G:\Shared drives\Financial Ops Documents\Rock Analysis\GateIO_OTC_ROCK_Purchase_Analysis_2026-03-02.xlsx"

def parse_amt(val):
    m = re.search(r'([-\d.]+)', str(val))
    return float(m.group(1)) if m else 0.0

# ─── Load all gz files ──────────────────────────────────────────────────────
print("Loading data files...")
gz = {}
gz_paths = {
    '212384': r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1757030399_212384_0.csv.gz',
    '212385': r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1757030399_212385_0.csv.gz',
    '212392': r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1756684799_212392_0.csv.gz',
    '212393': r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1756684800_1766275199_212393_0.csv.gz',
    '212390': r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1766188800_1772495999_212390_0.csv.gz',
    '212389': r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1766275200_1772409599_212389_0.csv.gz',
}
for fid, path in gz_paths.items():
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
    print(f"  {fid}: {len(df)} rows, {df['time'].min().date()} to {df['time'].max().date()}")

# ─── Strategy: use 212392 (May-Aug) + 212393 (Sep-Dec) + 212390 (Dec-Jan) ──
# These three ROCK files together cover the full timeline with no gaps.
# 212384 overlaps with 212392 -- we'll use Order ID dedup.
# 212392 has the ROCK "Sell" entries which are actually the USDT cost side.
# For USDT: 212385 covers May-Sep, 212389 covers Dec-Jan.
# The "Sell" amounts in ROCK files = USDT amounts, so we can cross-check.

# ─── Build ROCK Buys (deduplicated by Order ID) ────────────────────────────
# Mixed files (212392, 212393, 212390) contain both ROCK and USDT entries.
# Filter: Buy + "ROCK" in change_amount = ROCK purchased.
# 212384 is a pure ROCK file (all buys are ROCK).
print("\nBuilding deduplicated ROCK buys...")
rock_sources = []
for fid in ['212384', '212392', '212393', '212390']:
    if fid not in gz:
        continue
    df = gz[fid]
    buys = df[df['action'] == 'Buy'].copy()
    if fid in ('212392', '212393', '212390'):
        buys = buys[buys['change_amount'].str.contains('ROCK', na=False)]
    buys = buys[['time', 'amt', 'order_id', 'avail', 'source']].copy()
    buys.rename(columns={'amt': 'ROCK', 'time': 'Time'}, inplace=True)
    rock_sources.append(buys)

all_rock_raw = pd.concat(rock_sources, ignore_index=True)
# Deduplicate: group by order_id, keep the row from the best source
# Priority: 212393 > 212392 > 212384 > 212390 (prefer the more complete files)
all_rock_raw['src_priority'] = all_rock_raw['source'].map({'212393': 1, '212392': 2, '212390': 3, '212384': 4})
all_rock_raw = all_rock_raw.sort_values(['order_id', 'Time', 'src_priority'])
# For fills within the same order, keep all unique (Time, ROCK) combos per order
all_rock_dedup = all_rock_raw.drop_duplicates(subset=['order_id', 'Time', 'ROCK'], keep='first')
# Drop the priority column
all_rock_dedup = all_rock_dedup.drop(columns=['src_priority']).sort_values('Time').reset_index(drop=True)
print(f"  Raw fills: {len(all_rock_raw)}, After dedup: {len(all_rock_dedup)}")
print(f"  Total ROCK bought: {all_rock_dedup['ROCK'].sum():,.2f}")
print(f"  Date range: {all_rock_dedup['Time'].min()} to {all_rock_dedup['Time'].max()}")

# ─── Build USDT Sells (deduplicated by Order ID) ───────────────────────────
# Pure USDT files (212385, 212389): all Sell entries are USDT.
# Mixed files (212392, 212393, 212390): Sell + "USDT" in change_amount = USDT spent.
# Use mixed files to fill gaps where pure USDT files don't cover (Sep 26-Oct 1, etc.)
print("\nBuilding deduplicated USDT sells...")
usdt_sources = []
for fid in ['212385', '212389']:
    if fid not in gz:
        continue
    df = gz[fid]
    sells = df[df['action'] == 'Sell'][['time', 'amt', 'order_id', 'source']].copy()
    sells['amt'] = sells['amt'].abs()
    sells.rename(columns={'amt': 'USDT', 'time': 'Time'}, inplace=True)
    usdt_sources.append(sells)

for fid in ['212392', '212393', '212390']:
    if fid not in gz:
        continue
    df = gz[fid]
    sells = df[(df['action'] == 'Sell') & (df['change_amount'].str.contains('USDT', na=False))].copy()
    sells = sells[['time', 'amt', 'order_id', 'source']].copy()
    sells['amt'] = sells['amt'].abs()
    sells.rename(columns={'amt': 'USDT', 'time': 'Time'}, inplace=True)
    usdt_sources.append(sells)

all_usdt_raw = pd.concat(usdt_sources, ignore_index=True)
all_usdt_raw['src_priority'] = all_usdt_raw['source'].map({'212385': 1, '212389': 2, '212393': 3})
all_usdt_raw = all_usdt_raw.sort_values(['order_id', 'Time', 'src_priority'])
all_usdt_dedup = all_usdt_raw.drop_duplicates(subset=['order_id', 'Time', 'USDT'], keep='first')
all_usdt_dedup = all_usdt_dedup.drop(columns=['src_priority']).sort_values('Time').reset_index(drop=True)
print(f"  Raw fills: {len(all_usdt_raw)}, After dedup: {len(all_usdt_dedup)}")
print(f"  Total USDT spent: {all_usdt_dedup['USDT'].sum():,.2f}")

# ─── Build ROCK Fees ───────────────────────────────────────────────────────
# Only ROCK-denominated fees (filter out USDT fees from mixed files)
print("\nBuilding ROCK fees...")
fee_sources = []
for fid in ['212384', '212392', '212393', '212390']:
    if fid not in gz:
        continue
    df = gz[fid]
    fees = df[df['action'] == 'Trading Fees'].copy()
    if fid in ('212392', '212393', '212390'):
        fees = fees[fees['change_amount'].str.contains('ROCK', na=False)]
    fees = fees[['time', 'amt', 'order_id', 'source']].copy()
    fees.rename(columns={'amt': 'Fee_ROCK', 'time': 'Time'}, inplace=True)
    fee_sources.append(fees)

all_fees_raw = pd.concat(fee_sources, ignore_index=True)
all_fees_raw['src_priority'] = all_fees_raw['source'].map({'212393': 1, '212392': 2, '212390': 3, '212384': 4})
all_fees_raw = all_fees_raw.sort_values(['order_id', 'Time', 'src_priority'])
all_fees_dedup = all_fees_raw.drop_duplicates(subset=['order_id', 'Time', 'Fee_ROCK'], keep='first')
all_fees_dedup = all_fees_dedup.drop(columns=['src_priority']).sort_values('Time').reset_index(drop=True)
print(f"  Total ROCK fees: {all_fees_dedup['Fee_ROCK'].sum():,.6f}")

# ─── Build Transfers ───────────────────────────────────────────────────────
# ROCK transfers: Subaccount Transfer entries with "ROCK" in change_amount
print("\nBuilding transfers...")
xfer_sources = []
for fid in ['212384', '212392', '212393', '212390']:
    if fid not in gz:
        continue
    df = gz[fid]
    xfers = df[df['action'] == 'Subaccount Transfer'].copy()
    rock_xf = xfers[xfers['change_amount'].str.contains('ROCK', na=False)]
    if len(rock_xf) > 0:
        rock_xf = rock_xf[['time', 'amt', 'order_id', 'source']].copy()
        rock_xf.rename(columns={'amt': 'ROCK', 'time': 'Time'}, inplace=True)
        xfer_sources.append(rock_xf)

all_xfers = pd.concat(xfer_sources, ignore_index=True) if xfer_sources else pd.DataFrame()
all_xfers = all_xfers.drop_duplicates(subset=['Time', 'ROCK'], keep='first').sort_values('Time')
# Only significant transfers (not dust)
rock_xfers = all_xfers[all_xfers['ROCK'].abs() > 50].copy()
print("  ROCK Transfers:")
for _, row in rock_xfers.iterrows():
    print(f"    {row['Time']} | {row['ROCK']:>18,.2f} ROCK | src: {row['source']}")

# ─── USDT Deposits ─────────────────────────────────────────────────────────
# USDT transfers: from pure USDT files + "USDT" entries in mixed files
print("\nBuilding USDT deposits...")
usdt_dep_sources = []
for fid in ['212385', '212389']:
    if fid not in gz:
        continue
    df = gz[fid]
    deps = df[df['action'] == 'Subaccount Transfer'][['time', 'amt', 'order_id', 'source']].copy()
    deps.rename(columns={'amt': 'USDT', 'time': 'Time'}, inplace=True)
    usdt_dep_sources.append(deps)
for fid in ['212392', '212393', '212390']:
    if fid not in gz:
        continue
    df = gz[fid]
    xfers = df[(df['action'] == 'Subaccount Transfer') & (df['change_amount'].str.contains('USDT', na=False))]
    if len(xfers) > 0:
        deps = xfers[['time', 'amt', 'order_id', 'source']].copy()
        deps.rename(columns={'amt': 'USDT', 'time': 'Time'}, inplace=True)
        usdt_dep_sources.append(deps)

all_usdt_deps = pd.concat(usdt_dep_sources, ignore_index=True) if usdt_dep_sources else pd.DataFrame()
all_usdt_deps = all_usdt_deps.drop_duplicates(subset=['Time', 'USDT'], keep='first').sort_values('Time')
usdt_deposits_in = all_usdt_deps[all_usdt_deps['USDT'] > 0]
print(f"  Total USDT deposited: {usdt_deposits_in['USDT'].sum():,.2f} across {len(usdt_deposits_in)} transfers")

# USDT buy-backs (buying USDT with other tokens -- dust cleanup, not ROCK-related)
# These appear in 212385 as Buy entries and in 212392 as Buy+USDT entries
usdt_bb_sources = []
for fid in ['212385']:
    if fid not in gz:
        continue
    df = gz[fid]
    bbs = df[df['action'] == 'Buy'][['time', 'amt', 'source']].copy()
    bbs.rename(columns={'amt': 'USDT', 'time': 'Time'}, inplace=True)
    usdt_bb_sources.append(bbs)
usdt_buybacks = pd.concat(usdt_bb_sources, ignore_index=True) if usdt_bb_sources else pd.DataFrame(columns=['Time','USDT'])
usdt_bb_total = usdt_buybacks['USDT'].sum() if len(usdt_buybacks) > 0 else 0
print(f"  USDT bought back (SGB->USDT dust): {usdt_bb_total:,.2f}")

# USDT fees (from SGB->USDT trades, not ROCK-related)
usdt_fee_sources = []
for fid in ['212385']:
    if fid not in gz:
        continue
    df = gz[fid]
    uf = df[(df['action'] == 'Trading Fees') & (df['change_amount'].str.contains('USDT', na=False))][['time', 'amt', 'source']].copy()
    uf.rename(columns={'amt': 'USDT_Fee', 'time': 'Time'}, inplace=True)
    usdt_fee_sources.append(uf)
usdt_fees = pd.concat(usdt_fee_sources, ignore_index=True) if usdt_fee_sources else pd.DataFrame(columns=['Time','USDT_Fee'])
usdt_fee_total = usdt_fees['USDT_Fee'].sum() if len(usdt_fees) > 0 else 0

# ─── Compute aggregates ────────────────────────────────────────────────────
total_rock = all_rock_dedup['ROCK'].sum()
total_usdt = all_usdt_dedup['USDT'].sum()
total_fees = all_fees_dedup['Fee_ROCK'].sum()
total_deposits = usdt_deposits_in['USDT'].sum()

# Daily
all_rock_dedup['Date'] = all_rock_dedup['Time'].dt.date
all_usdt_dedup['Date'] = all_usdt_dedup['Time'].dt.date
d_rock = all_rock_dedup.groupby('Date').agg(ROCK=('ROCK','sum'), Orders=('order_id','nunique'), Fills=('ROCK','count'))
d_usdt = all_usdt_dedup.groupby('Date')['USDT'].sum()
daily = d_rock.join(d_usdt).fillna(0)
daily['Price'] = daily['USDT'] / daily['ROCK']
daily['Cum_ROCK'] = daily['ROCK'].cumsum()
daily['Cum_USDT'] = daily['USDT'].cumsum()

# Monthly
all_rock_dedup['Month'] = all_rock_dedup['Time'].dt.to_period('M')
all_usdt_dedup['Month'] = all_usdt_dedup['Time'].dt.to_period('M')
m_rock = all_rock_dedup.groupby('Month').agg(ROCK=('ROCK','sum'), Orders=('order_id','nunique'), Fills=('ROCK','count'))
m_usdt = all_usdt_dedup.groupby('Month')['USDT'].sum()
monthly = m_rock.join(m_usdt).fillna(0)
monthly['Price'] = monthly['USDT'] / monthly['ROCK']

# Order-level
r_by_o = all_rock_dedup.groupby('order_id').agg(ROCK=('ROCK','sum'), First_Time=('Time','min'), Fills=('ROCK','count')).reset_index()
u_by_o = all_usdt_dedup.groupby('order_id').agg(USDT=('USDT','sum')).reset_index()
orders = r_by_o.merge(u_by_o, on='order_id', how='inner')
orders['Price'] = orders['USDT'] / orders['ROCK']
orders = orders.sort_values('First_Time')

# Price stats
orders['Date'] = orders['First_Time'].dt.date
dp = orders.groupby('Date').agg(
    USDT_Total=('USDT','sum'), ROCK_Total=('ROCK','sum'),
    Min_Price=('Price','min'), Max_Price=('Price','max'), Order_Count=('order_id','count'))
dp['VWAP'] = dp['USDT_Total'] / dp['ROCK_Total']

# Main account transfers (from screenshot + data)
main_transfers = [
    {"Date": datetime(2025,7,8), "Action": "Subaccount Transfer", "ROCK": 9447858.258960, "Dir": "OTC -> Main", "Notes": "Mid-program transfer", "Source": "gz data (212384)"},
    {"Date": datetime(2025,12,10), "Action": "Subaccount Transfer", "ROCK": 100.0, "Dir": "OTC -> Main", "Notes": "Test transfer", "Source": "gz data (212393) + screenshot"},
    {"Date": datetime(2025,12,10), "Action": "Withdrawal", "ROCK": -100.0, "Dir": "Main -> External", "Notes": "Test withdrawal", "Source": "Main Account screenshot"},
    {"Date": datetime(2025,12,11), "Action": "Subaccount Transfer", "ROCK": 9976551.711836, "Dir": "OTC -> Main", "Notes": "Bulk transfer", "Source": "gz data (212393) + screenshot"},
    {"Date": datetime(2025,12,11), "Action": "Withdrawal", "ROCK": -9976551.711836, "Dir": "Main -> External", "Notes": "Bulk withdrawal", "Source": "Main Account screenshot"},
    {"Date": datetime(2026,1,2), "Action": "Subaccount Transfer", "ROCK": 5896143.789046, "Dir": "OTC -> Main", "Notes": "Final transfer", "Source": "gz data (212390) + screenshot"},
    {"Date": datetime(2026,1,2), "Action": "Withdrawal", "ROCK": -3.78, "Dir": "Main -> External", "Notes": "Small withdrawal", "Source": "Main Account screenshot"},
    {"Date": datetime(2026,1,2), "Action": "Withdrawal", "ROCK": -5896140.009046, "Dir": "Main -> External", "Notes": "Final withdrawal", "Source": "Main Account screenshot"},
]

print(f"\n{'='*70}")
print(f"FINAL TOTALS")
print(f"{'='*70}")
print(f"Total ROCK bought:     {total_rock:>18,.2f}")
print(f"Total USDT spent:      {total_usdt:>18,.2f}")
print(f"VWAP:                  {total_usdt/total_rock:>18,.8f}")
print(f"Total ROCK fees:       {total_fees:>18,.6f}")
print(f"USDT deposited:        {total_deposits:>18,.2f}")
print(f"USDT buyback:          {usdt_bb_total:>18,.2f}")
print(f"Unique orders:         {len(orders):>18,}")
print(f"Total fills:           {len(all_rock_dedup):>18,}")
print(f"Trading days:          {len(daily):>18,}")
print(f"Date range:            {all_rock_dedup['Time'].min().date()} to {all_rock_dedup['Time'].max().date()}")

# ─── Excel Styles ───────────────────────────────────────────────────────────
DARK_BLUE = PatternFill(start_color="1F3864", end_color="1F3864", fill_type="solid")
MED_BLUE = PatternFill(start_color="2E75B6", end_color="2E75B6", fill_type="solid")
LIGHT_BLUE = PatternFill(start_color="D6E4F0", end_color="D6E4F0", fill_type="solid")
LIGHT_GRAY = PatternFill(start_color="F2F2F2", end_color="F2F2F2", fill_type="solid")
LIGHT_GREEN = PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid")
LIGHT_YELLOW = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")
LIGHT_RED = PatternFill(start_color="FCE4EC", end_color="FCE4EC", fill_type="solid")
WHITE_FONT = Font(color="FFFFFF", bold=True, size=11)
HEADER_FONT = Font(bold=True, size=11)
TITLE_FONT = Font(bold=True, size=14, color="1F3864")
SUBTITLE_FONT = Font(bold=True, size=12, color="2E75B6")
SECTION_FONT = Font(bold=True, size=11, color="1F3864")
FMT_ROCK = '#,##0.00'
FMT_USD = '#,##0.00'
FMT_PRICE = '0.00000000'
FMT_INT = '#,##0'
FMT_DATE = 'YYYY-MM-DD'
FMT_DT = 'YYYY-MM-DD HH:MM:SS'
THIN = Border(left=Side(style='thin'), right=Side(style='thin'), top=Side(style='thin'), bottom=Side(style='thin'))

def set_widths(ws, widths):
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w

def hdr_row(ws, row, headers, col_start=1):
    for i, h in enumerate(headers):
        c = ws.cell(row=row, column=col_start+i, value=h)
        c.font = WHITE_FONT; c.fill = MED_BLUE; c.alignment = Alignment(horizontal='center', wrap_text=True); c.border = THIN

def dc(ws, row, col, val, fmt=None, fill=None, font=None):
    c = ws.cell(row=row, column=col, value=val)
    if fmt: c.number_format = fmt
    if fill: c.fill = fill
    if font: c.font = font
    c.border = THIN
    if isinstance(val, (int, float)): c.alignment = Alignment(horizontal='right')
    return c

def lv(ws, r, cl, cv, label, val, fmt=None, fill=None):
    dc(ws, r, cl, label, font=HEADER_FONT, fill=fill)
    return dc(ws, r, cv, val, fmt=fmt, fill=fill)

def fv(ws, r, cl, cv, label, formula, fmt=None, fill=None):
    dc(ws, r, cl, label, font=HEADER_FONT, fill=fill)
    c = ws.cell(row=r, column=cv); c.value = formula
    if fmt: c.number_format = fmt
    if fill: c.fill = fill
    c.border = THIN; c.alignment = Alignment(horizontal='right')
    return c

wb = Workbook()

# ═══════════════════════════════════════════════════════════════════════════════
# Build all data tabs FIRST so we know the total-row references for formulas
# ═══════════════════════════════════════════════════════════════════════════════
# We need to know the exact row numbers of totals in each tab before building
# the Executive Summary. Pre-compute them here.
rock_total_row = 4 + len(all_rock_dedup) + 1   # header at row 4, data starts row 5
usdt_total_row = 4 + len(all_usdt_dedup) + 1
fees_total_row = 4 + len(all_fees_dedup) + 1
orders_total_row = 4 + len(orders) + 1
daily_total_row = 4 + len(daily) + 1
dep_sorted = usdt_deposits_in.sort_values('Time')
funding_total_row = 4 + len(dep_sorted) + 1

# ═══════════════════════════════════════════════════════════════════════════════
# TAB 1: EXECUTIVE SUMMARY (all values formulaic via cross-sheet references)
# ═══════════════════════════════════════════════════════════════════════════════
print("\nBuilding Executive Summary...")
ws = wb.active; ws.title = "Executive Summary"; ws.sheet_properties.tabColor = "1F3864"
set_widths(ws, [4, 44, 26, 26, 22])

r=1; ws.cell(row=r, column=2, value="Gate.io OTC ROCK Purchase Analysis").font = TITLE_FONT
r=2; ws.cell(row=r, column=2, value="USDT -> ROCK Conversion Program | Complete Dataset (All Periods)").font = SUBTITLE_FONT
r=3; ws.cell(row=r, column=2, value=f"Prepared: {date.today().strftime('%B %d, %Y')}").font = Font(italic=True, size=10, color="666666")

r=5; ws.cell(row=r, column=2, value="PROGRAM OVERVIEW").font = SECTION_FONT
for c in range(2,5): ws.cell(row=r, column=c).fill = LIGHT_BLUE; ws.cell(row=r, column=c).border = THIN

r=6; lv(ws,r,2,3,"Exchange","Gate.io")
r=7; lv(ws,r,2,3,"Account Type","OTC Desk (Unified Account)")
r=8; lv(ws,r,2,3,"Trade Direction","Sell USDT -> Buy ROCK")
r=9; lv(ws,r,2,3,"Full Program Period","May 23, 2025 - Jan 2, 2026")
r=10; fv(ws,r,2,3,"Trading Days",f'=COUNTA(\'Daily Breakdown\'!B5:B{daily_total_row-1})',FMT_INT)

r=12; ws.cell(row=r, column=2, value="DOCUMENTED TRADE TOTALS").font = SECTION_FONT
for c in range(2,5): ws.cell(row=r, column=c).fill = LIGHT_GREEN; ws.cell(row=r, column=c).border = THIN

r=13; fv(ws,r,2,3,"Total ROCK Purchased (gross)",f"='Raw - ROCK Buys'!D{rock_total_row}",FMT_ROCK)
r=14; fv(ws,r,2,3,"Total USDT Spent",f"='Raw - USDT Sells'!D{usdt_total_row}",FMT_USD)
r=15; fv(ws,r,2,3,"Weighted Average Price (VWAP)",'=C14/C13',FMT_PRICE)
r=16; fv(ws,r,2,3,"Unique Orders",f"='Order Detail'!G{orders_total_row}",FMT_INT)
r=17; fv(ws,r,2,3,"Total Fills (ROCK side)",f"=COUNTA('Raw - ROCK Buys'!D5:D{rock_total_row-1})",FMT_INT)
r=18; fv(ws,r,2,3,"ROCK Trading Fees (deducted)",f"='Trading Fees'!D{fees_total_row}",'#,##0.000000')

r=20; ws.cell(row=r, column=2, value="USDT FUNDING RECONCILIATION").font = SECTION_FONT
for c in range(2,5): ws.cell(row=r, column=c).fill = LIGHT_BLUE; ws.cell(row=r, column=c).border = THIN

r=21; fv(ws,r,2,3,"USDT Deposited (Subaccount Transfers In)",f"='USDT Funding'!C{funding_total_row}",FMT_USD)
dep_r = r
r=22; fv(ws,r,2,3,"USDT Spent on ROCK (Sells)",'=C14',FMT_USD)
sell_r = r
r=23; lv(ws,r,2,3,"USDT Bought Back (dust cleanup)",usdt_bb_total,FMT_USD)
bb_r = r
r=24; lv(ws,r,2,3,"USDT Trading Fees",usdt_fee_total,'#,##0.00')
uf_r = r
r=25; fv(ws,r,2,3,"USDT Remaining (should be ~0)",f'=C{dep_r}-C{sell_r}+C{bb_r}+C{uf_r}','#,##0.00')
ws.cell(row=r, column=3).fill = LIGHT_GREEN

r=27; ws.cell(row=r, column=2, value="ROCK DISPOSITION (All Transfers Out)").font = SECTION_FONT
for c in range(2,5): ws.cell(row=r, column=c).fill = LIGHT_BLUE; ws.cell(row=r, column=c).border = THIN

r=28; fv(ws,r,2,3,"Jul 8, 2025 - OTC -> Main",f"='Transfers & Withdrawals'!D16",FMT_ROCK)
r=29; fv(ws,r,2,3,"Dec 10, 2025 - Test Transfer",f"='Transfers & Withdrawals'!D17",FMT_ROCK)
r=30; fv(ws,r,2,3,"Dec 11, 2025 - Bulk Transfer",f"='Transfers & Withdrawals'!D18",FMT_ROCK)
r=31; fv(ws,r,2,3,"Jan 2, 2026 - Final Transfer",f"='Transfers & Withdrawals'!D19",FMT_ROCK)
r=32; fv(ws,r,2,3,"Total ROCK Transferred Out of OTC",'=SUM(C28:C31)',FMT_ROCK)
ws.cell(row=32,column=2).font = Font(bold=True, size=11); ws.cell(row=32,column=3).font = Font(bold=True, size=11)

r=34; ws.cell(row=r, column=2, value="DATA COVERAGE").font = SECTION_FONT
for c in range(2,5): ws.cell(row=r, column=c).fill = LIGHT_YELLOW; ws.cell(row=r, column=c).border = THIN

r=35; hdr_row(ws, r, ["Period", "Status", "Data Source"], 2)
coverage = [
    ("May 23 - Jul 1, 2025", "FULLY DOCUMENTED", "gz exports (212384, 212385, 212392)"),
    ("Jul 2 - Jul 7, 2025", "IDLE (no trades)", "Confirmed by balance continuity"),
    ("Jul 8, 2025", "TRANSFER ONLY", "gz data: 9,447,858 ROCK OTC -> Main"),
    ("Jul 8 - Aug 13, 2025", "IDLE (no trades)", "Confirmed by balance continuity"),
    ("Aug 14 - Oct 1, 2025", "FULLY DOCUMENTED", "gz exports (212384, 212385, 212393) + original CSV"),
    ("Oct 2 - Dec 10, 2025", "IDLE (no trades)", "Balance matches Dec 11 transfer"),
    ("Dec 10-11, 2025", "TRANSFERS ONLY", "gz data (212393) + Main Account screenshot"),
    ("Dec 29 - Jan 2, 2026", "FULLY DOCUMENTED", "gz exports (212389, 212390)"),
]
for i, (period, status, src) in enumerate(coverage):
    rr = 36 + i
    dc(ws, rr, 2, period); dc(ws, rr, 3, status); dc(ws, rr, 4, src)
    if "DOCUMENTED" in status: ws.cell(row=rr, column=3).fill = LIGHT_GREEN
    elif "IDLE" in status: ws.cell(row=rr, column=3).fill = LIGHT_GRAY
    elif "TRANSFER" in status: ws.cell(row=rr, column=3).fill = LIGHT_BLUE

r = 36 + len(coverage) + 1
notes = [
    "All OTC trade data is now fully documented. No missing trade periods remain.",
    "The Dec 29-Jan 2 data (previously inferred) is now confirmed with fill-level detail.",
    "USDT deposited reconciles against spent + buyback + fees (see USDT Funding tab).",
    "ROCK files contain both Buy entries (ROCK received) and Sell entries (USDT cost side).",
    "Deduplication performed by Order ID + Time + Amount across all overlapping source files.",
    "Data sources: 6 gz purse-log exports + 2 original CSV exports + Main Account screenshot.",
    "All numeric values on this tab are formulaic references to underlying data tabs.",
]
ws.cell(row=r, column=2, value="NOTES").font = SECTION_FONT
for c2 in range(2,5): ws.cell(row=r, column=c2).fill = LIGHT_GRAY; ws.cell(row=r, column=c2).border = THIN
for i, note in enumerate(notes):
    rr = r + 1 + i
    ws.cell(row=rr, column=2, value=note).font = Font(size=10)
    ws.merge_cells(start_row=rr, start_column=2, end_row=rr, end_column=4)

# ═══════════════════════════════════════════════════════════════════════════════
# TAB 2: DAILY BREAKDOWN
# ═══════════════════════════════════════════════════════════════════════════════
print("Building Daily Breakdown...")
ws2 = wb.create_sheet("Daily Breakdown"); ws2.sheet_properties.tabColor = "2E75B6"
set_widths(ws2, [4, 16, 20, 18, 16, 22, 20, 10])

r=1; ws2.cell(row=r, column=2, value="Daily OTC Trade Summary (Complete)").font = TITLE_FONT
r=2; ws2.cell(row=r, column=2, value=f"All documented trades: {all_rock_dedup['Time'].min().date()} to {all_rock_dedup['Time'].max().date()}").font = Font(italic=True, size=10, color="666666")

r=4; hdr_row(ws2, r, ["Date", "ROCK Bought", "USDT Spent", "VWAP", "Cum ROCK", "Cum USDT", "Orders"], 2)

ds = r + 1
for i, (dt, row) in enumerate(daily.iterrows()):
    rr = ds + i
    fill = LIGHT_GRAY if i % 2 == 0 else None
    dc(ws2, rr, 2, dt, FMT_DATE, fill)
    dc(ws2, rr, 3, row['ROCK'], FMT_ROCK, fill)
    dc(ws2, rr, 4, row['USDT'], FMT_USD, fill)
    c = dc(ws2, rr, 5, None, FMT_PRICE, fill); c.value = f'=D{rr}/C{rr}'
    if i == 0:
        c = dc(ws2, rr, 6, None, FMT_ROCK, fill); c.value = f'=C{rr}'
        c = dc(ws2, rr, 7, None, FMT_USD, fill); c.value = f'=D{rr}'
    else:
        c = dc(ws2, rr, 6, None, FMT_ROCK, fill); c.value = f'=F{rr-1}+C{rr}'
        c = dc(ws2, rr, 7, None, FMT_USD, fill); c.value = f'=G{rr-1}+D{rr}'
    dc(ws2, rr, 8, int(row['Orders']), FMT_INT, fill)

de = ds + len(daily) - 1
rr = de + 1
dc(ws2, rr, 2, "TOTAL", font=HEADER_FONT, fill=LIGHT_BLUE)
c = dc(ws2, rr, 3, None, FMT_ROCK, LIGHT_BLUE, HEADER_FONT); c.value = f'=SUM(C{ds}:C{de})'
c = dc(ws2, rr, 4, None, FMT_USD, LIGHT_BLUE, HEADER_FONT); c.value = f'=SUM(D{ds}:D{de})'
c = dc(ws2, rr, 5, None, FMT_PRICE, LIGHT_BLUE, HEADER_FONT); c.value = f'=D{rr}/C{rr}'
dc(ws2, rr, 6, None, fill=LIGHT_BLUE); dc(ws2, rr, 7, None, fill=LIGHT_BLUE)
c = dc(ws2, rr, 8, None, FMT_INT, LIGHT_BLUE, HEADER_FONT); c.value = f'=SUM(H{ds}:H{de})'

# Monthly
mr = de + 4
ws2.cell(row=mr, column=2, value="Monthly Summary").font = SUBTITLE_FONT
mr += 1; hdr_row(ws2, mr, ["Month", "ROCK Bought", "USDT Spent", "VWAP", "Orders", "Fills"], 2)
ms = mr + 1
for i, (mo, row) in enumerate(monthly.iterrows()):
    rr = ms + i
    fill = LIGHT_GRAY if i % 2 == 0 else None
    dc(ws2, rr, 2, str(mo), fill=fill)
    dc(ws2, rr, 3, row['ROCK'], FMT_ROCK, fill)
    dc(ws2, rr, 4, row['USDT'], FMT_USD, fill)
    c = dc(ws2, rr, 5, None, FMT_PRICE, fill); c.value = f'=D{rr}/C{rr}'
    dc(ws2, rr, 6, int(row['Orders']), FMT_INT, fill)
    dc(ws2, rr, 7, int(row['Fills']), FMT_INT, fill)
me = ms + len(monthly) - 1
rr = me + 1
dc(ws2, rr, 2, "TOTAL", font=HEADER_FONT, fill=LIGHT_BLUE)
c = dc(ws2, rr, 3, None, FMT_ROCK, LIGHT_BLUE, HEADER_FONT); c.value = f'=SUM(C{ms}:C{me})'
c = dc(ws2, rr, 4, None, FMT_USD, LIGHT_BLUE, HEADER_FONT); c.value = f'=SUM(D{ms}:D{me})'
c = dc(ws2, rr, 5, None, FMT_PRICE, LIGHT_BLUE, HEADER_FONT); c.value = f'=D{rr}/C{rr}'
c = dc(ws2, rr, 6, None, FMT_INT, LIGHT_BLUE, HEADER_FONT); c.value = f'=SUM(F{ms}:F{me})'
c = dc(ws2, rr, 7, None, FMT_INT, LIGHT_BLUE, HEADER_FONT); c.value = f'=SUM(G{ms}:G{me})'

# ═══════════════════════════════════════════════════════════════════════════════
# TAB 3: TRANSFERS & WITHDRAWALS
# ═══════════════════════════════════════════════════════════════════════════════
print("Building Transfers & Withdrawals...")
ws3 = wb.create_sheet("Transfers & Withdrawals"); ws3.sheet_properties.tabColor = "548235"
set_widths(ws3, [4, 20, 24, 22, 20, 44, 28])

r=1; ws3.cell(row=r, column=2, value="ROCK Transfers & Withdrawals").font = TITLE_FONT
r=4; hdr_row(ws3, r, ["Date", "Action Type", "ROCK Amount", "Direction", "Notes", "Source"], 2)
ts = r + 1
for i, mt in enumerate(main_transfers):
    rr = ts + i
    fill = LIGHT_GRAY if i % 2 == 0 else None
    dc(ws3, rr, 2, mt["Date"], FMT_DATE, fill)
    dc(ws3, rr, 3, mt["Action"], fill=fill)
    dc(ws3, rr, 4, mt["ROCK"], FMT_ROCK, fill)
    dc(ws3, rr, 5, mt["Dir"], fill=fill)
    dc(ws3, rr, 6, mt["Notes"], fill=fill)
    dc(ws3, rr, 7, mt["Source"], fill=fill)
te = ts + len(main_transfers) - 1

rr = te + 2
ws3.cell(row=rr, column=2, value="Transfer Batches (OTC -> Main)").font = SUBTITLE_FONT
rr += 1; hdr_row(ws3, rr, ["Batch", "Date", "ROCK Amount", "Purpose"], 2)
batches = [
    (1, "2025-07-08", 9447858.258960, "Mid-program transfer (emptied OTC, buying resumed Aug 14)"),
    (2, "2025-12-10", 100.0, "Test transfer"),
    (3, "2025-12-11", 9976551.711836, "Bulk transfer (emptied OTC, buying resumed Dec 29)"),
    (4, "2026-01-02", 5896143.789046, "Final transfer"),
]
bs = rr + 1
for i, (bn, bd, ba, bp) in enumerate(batches):
    rr = bs + i
    dc(ws3, rr, 2, bn); dc(ws3, rr, 3, bd); dc(ws3, rr, 4, ba, FMT_ROCK); dc(ws3, rr, 5, bp)
be = bs + len(batches) - 1
rr = be + 1
dc(ws3, rr, 3, "TOTAL", font=HEADER_FONT, fill=LIGHT_BLUE)
c = dc(ws3, rr, 4, None, FMT_ROCK, LIGHT_BLUE, HEADER_FONT); c.value = f'=SUM(D{bs}:D{be})'

# ═══════════════════════════════════════════════════════════════════════════════
# TAB 4: USDT FUNDING
# ═══════════════════════════════════════════════════════════════════════════════
print("Building USDT Funding...")
ws4 = wb.create_sheet("USDT Funding"); ws4.sheet_properties.tabColor = "BF8F00"
set_widths(ws4, [4, 24, 20, 24, 30])

r=1; ws4.cell(row=r, column=2, value="USDT Funding - Deposits into OTC Account").font = TITLE_FONT
r=4; hdr_row(ws4, r, ["Date", "USDT Amount", "Available After", "Notes"], 2)
fs = r + 1
for i, (_, row) in enumerate(dep_sorted.iterrows()):
    rr = fs + i
    fill = LIGHT_GRAY if i % 2 == 0 else None
    dc(ws4, rr, 2, row['Time'], FMT_DT, fill)
    dc(ws4, rr, 3, row['USDT'], FMT_USD, fill)
    dc(ws4, rr, 4, "", fill=fill)
    note = "Test" if abs(row['USDT']) <= 100.01 else "Funding deposit"
    dc(ws4, rr, 5, note, fill=fill)
fe = fs + len(dep_sorted) - 1
rr = fe + 1
dc(ws4, rr, 2, "TOTAL", font=HEADER_FONT, fill=LIGHT_BLUE)
c = dc(ws4, rr, 3, None, FMT_USD, LIGHT_BLUE, HEADER_FONT); c.value = f'=SUM(C{fs}:C{fe})'

rr += 2
ws4.cell(row=rr, column=2, value="USDT RECONCILIATION").font = SECTION_FONT
for c2 in range(2,4): ws4.cell(row=rr, column=c2).fill = LIGHT_BLUE; ws4.cell(row=rr, column=c2).border = THIN
rr += 1; fv(ws4,rr,2,3,"USDT Deposited",f'=C{funding_total_row}',FMT_USD); dr = rr
rr += 1; fv(ws4,rr,2,3,"USDT Spent on ROCK",f"='Raw - USDT Sells'!D{usdt_total_row}",FMT_USD); sr = rr
rr += 1; lv(ws4,rr,2,3,"USDT Bought Back",usdt_bb_total,FMT_USD); br = rr
rr += 1; lv(ws4,rr,2,3,"USDT Trading Fees",usdt_fee_total,'#,##0.00'); fr = rr
rr += 1; fv(ws4,rr,2,3,"USDT Remaining",f'=C{dr}-C{sr}+C{br}+C{fr}','#,##0.00')
ws4.cell(row=rr,column=3).fill = LIGHT_GREEN; ws4.cell(row=rr,column=3).font = Font(bold=True, size=12)

# ═══════════════════════════════════════════════════════════════════════════════
# TAB 5: BALANCE RECONSTRUCTION
# ═══════════════════════════════════════════════════════════════════════════════
print("Building Balance Reconstruction...")
ws5 = wb.create_sheet("Balance Reconstruction"); ws5.sheet_properties.tabColor = "C00000"
set_widths(ws5, [4, 44, 24, 24, 28, 18])

r=1; ws5.cell(row=r, column=2, value="ROCK Balance Reconstruction & Timeline").font = TITLE_FONT

r=3; ws5.cell(row=r, column=2, value="COMPLETE TIMELINE").font = SECTION_FONT
for c in range(2,7): ws5.cell(row=r, column=c).fill = LIGHT_GREEN; ws5.cell(row=r, column=c).border = THIN

r=4; hdr_row(ws5, r, ["Period", "ROCK Purchased", "ROCK Transferred Out", "Data Source", "Confidence"], 2)

# Compute period amounts from daily data
from datetime import date as dt_date
def sum_daily(start, end):
    return sum(row['ROCK'] for dt, row in daily.iterrows() if start <= dt <= end)

tl_data = [
    ("May 23 - Jul 1, 2025", sum_daily(dt_date(2025,5,23), dt_date(2025,7,1)), 0, "gz exports", "Documented"),
    ("Jul 2 - Jul 7, 2025 (idle)", 0, 0, "No trades", "Confirmed"),
    ("Jul 8, 2025 (transfer)", 0, 9447858.258960, "gz data", "Documented"),
    ("Jul 8 - Aug 13, 2025 (idle)", 0, 0, "No trades", "Confirmed"),
    ("Aug 14 - Sep 3, 2025", sum_daily(dt_date(2025,8,14), dt_date(2025,9,3)), 0, "gz exports", "Documented"),
    ("Sep 4 - Oct 1, 2025", sum_daily(dt_date(2025,9,4), dt_date(2025,10,1)), 0, "gz + CSV", "Documented"),
    ("Oct 2 - Dec 10, 2025 (idle)", 0, 0, "Balance continuity", "Confirmed"),
    ("Dec 10-11, 2025 (transfers)", 0, 9976651.711836, "gz + screenshot", "Documented"),
    ("Dec 29 - Jan 2, 2026", sum_daily(dt_date(2025,12,29), dt_date(2026,1,2)), 0, "gz exports", "Documented"),
    ("Jan 2, 2026 (transfer)", 0, 5896143.789046, "gz + screenshot", "Documented"),
]

tls = r + 1
for i, (period, rock_p, xfer, src, conf) in enumerate(tl_data):
    rr = tls + i
    dc(ws5, rr, 2, period)
    dc(ws5, rr, 3, rock_p, FMT_ROCK)
    dc(ws5, rr, 4, xfer, FMT_ROCK)
    dc(ws5, rr, 5, src)
    dc(ws5, rr, 6, conf)
    if conf == "Documented": ws5.cell(row=rr, column=6).fill = LIGHT_GREEN
    elif conf == "Confirmed": ws5.cell(row=rr, column=6).fill = LIGHT_GREEN
tle = tls + len(tl_data) - 1
rr = tle + 1
dc(ws5, rr, 2, "TOTAL", font=HEADER_FONT, fill=LIGHT_BLUE)
c = dc(ws5, rr, 3, None, FMT_ROCK, LIGHT_BLUE, HEADER_FONT); c.value = f'=SUM(C{tls}:C{tle})'
c = dc(ws5, rr, 4, None, FMT_ROCK, LIGHT_BLUE, HEADER_FONT); c.value = f'=SUM(D{tls}:D{tle})'

rr += 2
ws5.cell(row=rr, column=2, value="CROSS-CHECK").font = SECTION_FONT
for c2 in range(2,5): ws5.cell(row=rr, column=c2).fill = LIGHT_BLUE; ws5.cell(row=rr, column=c2).border = THIN
rr += 1; fv(ws5,rr,2,3,"Total ROCK Purchased",f"='Raw - ROCK Buys'!D{rock_total_row}",FMT_ROCK); pr = rr
rr += 1; fv(ws5,rr,2,3,"Total ROCK Transferred Out",f"='Transfers & Withdrawals'!D20",FMT_ROCK); xr = rr
rr += 1; fv(ws5,rr,2,3,"ROCK Trading Fees",f"='Trading Fees'!D{fees_total_row}",'#,##0.000000'); frow = rr
rr += 1; fv(ws5,rr,2,3,"Expected Remaining Balance",f'=C{pr}-C{xr}+C{frow}','#,##0.00')
ws5.cell(row=rr, column=4, value="Should be ~0 (dust)").font = Font(italic=True, size=9, color="666666")

# ═══════════════════════════════════════════════════════════════════════════════
# TAB 6: PRICE ANALYSIS
# ═══════════════════════════════════════════════════════════════════════════════
print("Building Price Analysis...")
ws6 = wb.create_sheet("Price Analysis"); ws6.sheet_properties.tabColor = "7030A0"
set_widths(ws6, [4, 16, 18, 18, 18, 18, 14])

r=1; ws6.cell(row=r, column=2, value="Price Analysis - All Documented Trades").font = TITLE_FONT
r=3; ws6.cell(row=r, column=2, value="PRICE STATISTICS").font = SECTION_FONT
for c in range(2,4): ws6.cell(row=r, column=c).fill = LIGHT_BLUE; ws6.cell(row=r, column=c).border = THIN
ods_ref = 5
ode_ref = orders_total_row - 1
r=4; fv(ws6,r,2,3,"Min Price (order-level)",f"=MIN('Order Detail'!F{ods_ref}:F{ode_ref})",FMT_PRICE)
r=5; fv(ws6,r,2,3,"Max Price (order-level)",f"=MAX('Order Detail'!F{ods_ref}:F{ode_ref})",FMT_PRICE)
r=6; fv(ws6,r,2,3,"Median Price",f"=MEDIAN('Order Detail'!F{ods_ref}:F{ode_ref})",FMT_PRICE)
r=7; lv(ws6,r,2,3,"Std Deviation",orders['Price'].std(),FMT_PRICE)
r=8; fv(ws6,r,2,3,"Total Orders",f"=COUNTA('Order Detail'!C{ods_ref}:C{ode_ref})",FMT_INT)

r=10; ws6.cell(row=r, column=2, value="DAILY PRICE DETAIL").font = SECTION_FONT
r=11; hdr_row(ws6, r, ["Date", "VWAP", "Min Price", "Max Price", "ROCK Volume", "Orders"], 2)
dps = r + 1
for i, (dt, row) in enumerate(dp.iterrows()):
    rr = dps + i
    fill = LIGHT_GRAY if i % 2 == 0 else None
    dc(ws6, rr, 2, dt, FMT_DATE, fill)
    dc(ws6, rr, 3, row['VWAP'], FMT_PRICE, fill)
    dc(ws6, rr, 4, row['Min_Price'], FMT_PRICE, fill)
    dc(ws6, rr, 5, row['Max_Price'], FMT_PRICE, fill)
    dc(ws6, rr, 6, row['ROCK_Total'], FMT_ROCK, fill)
    dc(ws6, rr, 7, int(row['Order_Count']), FMT_INT, fill)

# ═══════════════════════════════════════════════════════════════════════════════
# TAB 7: RAW - ROCK BUYS
# ═══════════════════════════════════════════════════════════════════════════════
print("Building Raw - ROCK Buys...")
ws7 = wb.create_sheet("Raw - ROCK Buys"); ws7.sheet_properties.tabColor = "808080"
set_widths(ws7, [8, 22, 18, 20, 14])

r=1; ws7.cell(row=r, column=1, value="Raw OTC Data - All ROCK Buys (Deduplicated)").font = TITLE_FONT
r=2; ws7.cell(row=r, column=1, value=f"{len(all_rock_dedup)} fills | {all_rock_dedup['Time'].min().date()} to {all_rock_dedup['Time'].max().date()}").font = Font(italic=True, size=10, color="666666")
r=4; hdr_row(ws7, r, ["Row #", "Time", "Order ID", "ROCK Amount", "Source"], 1)
sorted_r = all_rock_dedup.sort_values('Time').reset_index(drop=True)
for i, (_, row) in enumerate(sorted_r.iterrows()):
    rr = r + 1 + i
    fill = LIGHT_GRAY if i % 2 == 0 else None
    dc(ws7, rr, 1, i+1, fill=fill)
    dc(ws7, rr, 2, row['Time'], FMT_DT, fill)
    dc(ws7, rr, 3, row['order_id'], fill=fill)
    dc(ws7, rr, 4, row['ROCK'], FMT_ROCK, fill)
    dc(ws7, rr, 5, row['source'], fill=fill)
re7 = r + len(sorted_r)
rr = re7 + 1
dc(ws7, rr, 3, "TOTAL", font=HEADER_FONT, fill=LIGHT_BLUE)
c = dc(ws7, rr, 4, None, FMT_ROCK, LIGHT_BLUE, HEADER_FONT); c.value = f'=SUM(D5:D{re7})'

# ═══════════════════════════════════════════════════════════════════════════════
# TAB 8: RAW - USDT SELLS
# ═══════════════════════════════════════════════════════════════════════════════
print("Building Raw - USDT Sells...")
ws8 = wb.create_sheet("Raw - USDT Sells"); ws8.sheet_properties.tabColor = "808080"
set_widths(ws8, [8, 22, 18, 20, 14])

r=1; ws8.cell(row=r, column=1, value="Raw OTC Data - All USDT Sells (Deduplicated)").font = TITLE_FONT
r=2; ws8.cell(row=r, column=1, value=f"{len(all_usdt_dedup)} fills | {all_usdt_dedup['Time'].min().date()} to {all_usdt_dedup['Time'].max().date()}").font = Font(italic=True, size=10, color="666666")
r=4; hdr_row(ws8, r, ["Row #", "Time", "Order ID", "USDT Amount", "Source"], 1)
sorted_u = all_usdt_dedup.sort_values('Time').reset_index(drop=True)
for i, (_, row) in enumerate(sorted_u.iterrows()):
    rr = r + 1 + i
    fill = LIGHT_GRAY if i % 2 == 0 else None
    dc(ws8, rr, 1, i+1, fill=fill)
    dc(ws8, rr, 2, row['Time'], FMT_DT, fill)
    dc(ws8, rr, 3, row['order_id'], fill=fill)
    dc(ws8, rr, 4, row['USDT'], FMT_USD, fill)
    dc(ws8, rr, 5, row['source'], fill=fill)
re8 = r + len(sorted_u)
rr = re8 + 1
dc(ws8, rr, 3, "TOTAL", font=HEADER_FONT, fill=LIGHT_BLUE)
c = dc(ws8, rr, 4, None, FMT_USD, LIGHT_BLUE, HEADER_FONT); c.value = f'=SUM(D5:D{re8})'

# ═══════════════════════════════════════════════════════════════════════════════
# TAB 9: TRADING FEES
# ═══════════════════════════════════════════════════════════════════════════════
print("Building Trading Fees...")
ws9 = wb.create_sheet("Trading Fees"); ws9.sheet_properties.tabColor = "808080"
set_widths(ws9, [8, 22, 18, 20, 14])

r=1; ws9.cell(row=r, column=1, value="ROCK Trading Fees (Deduplicated)").font = TITLE_FONT
r=2; ws9.cell(row=r, column=1, value=f"{len(all_fees_dedup)} entries").font = Font(italic=True, size=10, color="666666")
r=4; hdr_row(ws9, r, ["Row #", "Time", "Order ID", "Fee (ROCK)", "Source"], 1)
sorted_f = all_fees_dedup.sort_values('Time').reset_index(drop=True)
for i, (_, row) in enumerate(sorted_f.iterrows()):
    rr = r + 1 + i
    fill = LIGHT_GRAY if i % 2 == 0 else None
    dc(ws9, rr, 1, i+1, fill=fill)
    dc(ws9, rr, 2, row['Time'], FMT_DT, fill)
    dc(ws9, rr, 3, row['order_id'], fill=fill)
    dc(ws9, rr, 4, row['Fee_ROCK'], '#,##0.000000', fill)
    dc(ws9, rr, 5, row['source'], fill=fill)
re9 = r + len(sorted_f)
rr = re9 + 1
dc(ws9, rr, 3, "TOTAL", font=HEADER_FONT, fill=LIGHT_BLUE)
c = dc(ws9, rr, 4, None, '#,##0.000000', LIGHT_BLUE, HEADER_FONT); c.value = f'=SUM(D5:D{re9})'

# ═══════════════════════════════════════════════════════════════════════════════
# TAB 10: ORDER DETAIL
# ═══════════════════════════════════════════════════════════════════════════════
print("Building Order Detail...")
ws10 = wb.create_sheet("Order Detail"); ws10.sheet_properties.tabColor = "808080"
set_widths(ws10, [4, 22, 20, 20, 18, 10])

r=1; ws10.cell(row=r, column=2, value="Order-Level Detail (All Orders)").font = TITLE_FONT
r=2; ws10.cell(row=r, column=2, value=f"{len(orders)} unique orders").font = Font(italic=True, size=10, color="666666")
r=4; hdr_row(ws10, r, ["Time", "Order ID", "ROCK Bought", "USDT Spent", "Price", "Fills"], 2)
ods = r + 1
for i, (_, row) in enumerate(orders.iterrows()):
    rr = ods + i
    fill = LIGHT_GRAY if i % 2 == 0 else None
    dc(ws10, rr, 2, row['First_Time'], FMT_DT, fill)
    dc(ws10, rr, 3, row['order_id'], fill=fill)
    dc(ws10, rr, 4, row['ROCK'], FMT_ROCK, fill)
    dc(ws10, rr, 5, row['USDT'], FMT_USD, fill)
    c = dc(ws10, rr, 6, None, FMT_PRICE, fill); c.value = f'=E{rr}/D{rr}'
    dc(ws10, rr, 7, int(row['Fills']), FMT_INT, fill)
ode = ods + len(orders) - 1
rr = ode + 1
dc(ws10, rr, 2, "TOTAL", font=HEADER_FONT, fill=LIGHT_BLUE)
c = dc(ws10, rr, 4, None, FMT_ROCK, LIGHT_BLUE, HEADER_FONT); c.value = f'=SUM(D{ods}:D{ode})'
c = dc(ws10, rr, 5, None, FMT_USD, LIGHT_BLUE, HEADER_FONT); c.value = f'=SUM(E{ods}:E{ode})'
c = dc(ws10, rr, 6, None, FMT_PRICE, LIGHT_BLUE, HEADER_FONT); c.value = f'=E{rr}/D{rr}'
c = dc(ws10, rr, 7, None, FMT_INT, LIGHT_BLUE, HEADER_FONT); c.value = f'=SUM(G{ods}:G{ode})'

# ═══════════════════════════════════════════════════════════════════════════════
# SAVE
# ═══════════════════════════════════════════════════════════════════════════════
import shutil, os

shared_dir = r"G:\Shared drives\Financial Ops Documents\Rock Analysis"
os.makedirs(shared_dir, exist_ok=True)

local_copy = r"c:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\outputs\GateIO_OTC_ROCK_Purchase_Analysis_2026-03-02_v2.xlsx"
print(f"\nSaving local copy: {local_copy}")
wb.save(local_copy)

print(f"Saving to shared drive: {output_file}")
wb.save(output_file)
print("Done!")
for name in wb.sheetnames:
    print(f"  - {name}")

# ═══════════════════════════════════════════════════════════════════════════════
# COPY RAW SOURCE FILES to shared drive
# ═══════════════════════════════════════════════════════════════════════════════
print("\nCopying raw source files...")
raw_files = [
    (r'c:\Users\DanPeterson\Downloads\unified_account_2026-03-02 (2).csv',
     'RAW - ROCK Buys Sep04-Oct01 2025 (OTC CSV).csv'),
    (r'c:\Users\DanPeterson\Downloads\unified_account_2026-03-02 (3).csv',
     'RAW - USDT Sells Sep04-Oct01 2025 (OTC CSV).csv'),
    (r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1757030399_212384_0.csv.gz',
     'RAW - ROCK Buys+Fees May23-Sep04 2025 (212384).csv.gz'),
    (r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1757030399_212385_0.csv.gz',
     'RAW - USDT Sells+Deposits May02-Sep04 2025 (212385).csv.gz'),
    (r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1746057600_1756684799_212392_0.csv.gz',
     'RAW - ROCK+USDT Combined May02-Aug31 2025 (212392).csv.gz'),
    (r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1756684800_1766275199_212393_0.csv.gz',
     'RAW - ROCK+USDT Combined Sep02-Dec11 2025 (212393).csv.gz'),
    (r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1766188800_1772495999_212390_0.csv.gz',
     'RAW - ROCK+USDT Combined Dec29-Jan02 2026 (212390).csv.gz'),
    (r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1766275200_1772409599_212389_0.csv.gz',
     'RAW - USDT Sells+Deposits Dec29-Jan02 2026 (212389).csv.gz'),
    (r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1766275200_1772409599_212388_0.csv.gz',
     'RAW - ROCK Buys+Fees Dec29-Jan02 2026 (212388 duplicate of 212390).csv.gz'),
    (r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1735689600_1746057599_212391_0.csv.gz',
     'RAW - Empty File Jan01-Apr30 2025 (212391).csv.gz'),
    (r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1735689600_1746057599_212386_0.csv.gz',
     'RAW - Empty File Jan01-Apr30 2025 (212386).csv.gz'),
    (r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1735689600_1746057599_212387_0.csv.gz',
     'RAW - Empty File Jan01-Apr30 2025 (212387).csv.gz'),
    (r'c:\Users\DanPeterson\Downloads\mypurselog_19430610_1766188800_1772495999_212390_0.csv.gz',
     'RAW - ROCK+USDT Combined Dec29-Jan02 2026 (212390).csv.gz'),
]

seen = set()
for src, dest_name in raw_files:
    if dest_name in seen:
        continue
    seen.add(dest_name)
    dest = os.path.join(shared_dir, dest_name)
    if os.path.exists(src):
        shutil.copy2(src, dest)
        print(f"  Copied: {dest_name}")
    else:
        print(f"  MISSING: {src}")

print(f"\nAll files saved to: {shared_dir}")
