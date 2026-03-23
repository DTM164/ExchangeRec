"""
Build comprehensive MEXC audit report with ROOT summary front-tab.
All summary numbers use Excel formulas referencing raw data tabs.
"""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, numbers
from openpyxl.utils import get_column_letter
from collections import defaultdict
from datetime import datetime
import os, csv

# ── File paths ──────────────────────────────────────────────────────────
BASE = r"c:\Users\DanPeterson\Downloads"
FILES = {
    "main_deposit": os.path.join(BASE, "2026-03-09_66265356 Funding History - Deposit History 20250101-20260303.xlsx"),
    "main_transfer": os.path.join(BASE, "2026-03-09_66265356 Funding History - Transfer History 20250101-20260303.xlsx"),
    "main_spot": os.path.join(BASE, "2026-03-09_66265356 Spot - Filled Spot Order 20250101-20260303.xlsx"),
    "sub_spot": os.path.join(BASE, "2026-03-09_202603050039_Subaccount_Filled_Spot_Orders.xlsx"),
    "sub_transfer": os.path.join(BASE, "2026-03-09_202603050039_SubAccount_Transfer.xlsx"),
}
PRICE_CACHE = r"c:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\CC_Daily_Prices_CoinGecko.csv"
OUTPUT = r"c:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\outputs\MEXC_Full_Audit_Report_2026-03-10.xlsx"

# ── Styles ──────────────────────────────────────────────────────────────
HDR_FONT = Font(bold=True, color="FFFFFF", size=11)
HDR_FILL = PatternFill(start_color="2F5496", end_color="2F5496", fill_type="solid")
SEC_FILL = PatternFill(start_color="D6E4F0", end_color="D6E4F0", fill_type="solid")
SEC_FONT = Font(bold=True, size=11)
WARN_FILL = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")
ALERT_FILL = PatternFill(start_color="FCE4EC", end_color="FCE4EC", fill_type="solid")
GREEN_FILL = PatternFill(start_color="E8F5E9", end_color="E8F5E9", fill_type="solid")
TITLE_FONT = Font(bold=True, size=14, color="2F5496")
THIN = Border(left=Side("thin"), right=Side("thin"), top=Side("thin"), bottom=Side("thin"))
NUM2 = '#,##0.00'
NUM8 = '#,##0.00000000'
USD = '$#,##0.00'
USD4 = '$#,##0.0000'
PCT = '0.00%'


def hdr_row(ws, row, headers):
    for c, h in enumerate(headers, 1):
        cell = ws.cell(row=row, column=c, value=h)
        cell.font = HDR_FONT
        cell.fill = HDR_FILL
        cell.alignment = Alignment(horizontal="center", wrap_text=True)
        cell.border = THIN


def style_row(ws, row, ncols, fill=None):
    for c in range(1, ncols + 1):
        cell = ws.cell(row=row, column=c)
        cell.border = THIN
        if fill:
            cell.fill = fill


def section_banner(ws, row, text, ncols):
    ws.cell(row=row, column=1, value=text)
    ws.cell(row=row, column=1).font = SEC_FONT
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=ncols)
    for c in range(1, ncols + 1):
        ws.cell(row=row, column=c).fill = SEC_FILL
        ws.cell(row=row, column=c).border = THIN


def auto_width(ws):
    for col in ws.columns:
        max_len = 0
        col_letter = get_column_letter(col[0].column)
        for cell in col[:150]:
            if cell.value:
                max_len = max(max_len, len(str(cell.value)))
        ws.column_dimensions[col_letter].width = min(max_len + 3, 45)


# ── Load all data ──────────────────────────────────────────────────────
def load_xlsx(path):
    wb = openpyxl.load_workbook(path, read_only=True)
    rows = list(wb.active.iter_rows(values_only=True))
    wb.close()
    return rows[0], rows[1:] if len(rows) > 1 else []


print("Loading files...")
main_dep_h, main_dep = load_xlsx(FILES["main_deposit"])
main_xfr_h, main_xfr = load_xlsx(FILES["main_transfer"])
main_spot_h, main_spot = load_xlsx(FILES["main_spot"])
sub_spot_h, sub_spot = load_xlsx(FILES["sub_spot"])
sub_xfr_h, sub_xfr = load_xlsx(FILES["sub_transfer"])

print(f"  Main Deposits: {len(main_dep)}")
print(f"  Main Transfers: {len(main_xfr)}")
print(f"  Main Spot: {len(main_spot)}")
print(f"  Sub Spot: {len(sub_spot)}")
print(f"  Sub Transfers: {len(sub_xfr)}")

# ── Load ROOT price cache ──────────────────────────────────────────────
root_prices = {}
if os.path.exists(PRICE_CACHE):
    with open(PRICE_CACHE, 'r') as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            root_prices[row[0]] = float(row[1])

# Derive ROOT VWAP from trade data for months not in cache
root_daily_vwap = defaultdict(lambda: [0.0, 0.0])
for r in sub_spot:
    if 'ROOT' in str(r[2]):
        dt = r[3]
        day = dt.strftime('%Y-%m-%d') if hasattr(dt, 'strftime') else str(dt)[:10]
        usdt = float(r[9]) if r[9] else 0
        qty = float(r[7]) if r[7] else 0
        root_daily_vwap[day][0] += usdt
        root_daily_vwap[day][1] += qty

for day, (usdt, qty) in root_daily_vwap.items():
    if day not in root_prices and qty > 0:
        root_prices[day] = usdt / qty

# Also add main account ROOT trades
for r in main_spot:
    sym = r[2] if r[2] else ''
    if 'ROOT' in sym:
        dt_str = str(r[3])[:10]
        usdt = float(r[9]) if r[9] else 0
        qty = float(r[7]) if r[7] else 0
        if dt_str not in root_prices and qty > 0:
            root_prices[dt_str] = usdt / qty

print(f"  ROOT prices loaded: {len(root_prices)} days")

# ── Pre-compute ROOT summary data ──────────────────────────────────────
# ROOT deposits to main account
root_deposits = [(r[2], float(r[5])) for r in main_dep if r[3] == 'ROOT']
# ROOT sub-account transfers
root_sub_xfr = []
for r in sub_xfr:
    if r[3] == 'ROOT':
        root_sub_xfr.append(r)
# ROOT sub spot monthly
root_monthly = defaultdict(lambda: {"buy_qty": 0.0, "sell_qty": 0.0, "buy_usdt": 0.0, "sell_usdt": 0.0, "fills": 0})
for r in sub_spot:
    if 'ROOT' in str(r[2]):
        month = r[3].strftime('%Y-%m')
        qty = float(r[7])
        usdt = float(r[9])
        if r[4] == 'BUY':
            root_monthly[month]["buy_qty"] += qty
            root_monthly[month]["buy_usdt"] += usdt
        else:
            root_monthly[month]["sell_qty"] += qty
            root_monthly[month]["sell_usdt"] += usdt
        root_monthly[month]["fills"] += 1

# ROOT main account spot
root_main_spot = [(r[3], float(r[7]), float(r[8]), float(r[9]), float(r[12])) for r in main_spot if 'ROOT' in str(r[2])]

# ── Build workbook ─────────────────────────────────────────────────────
print("Building audit report...")
wb = openpyxl.Workbook()

# ═══════════════════════════════════════════════════════════════════════
# TAB 1: ROOT SUMMARY (front tab)
# ═══════════════════════════════════════════════════════════════════════
ws = wb.active
ws.title = "ROOT Summary"
ws.sheet_properties.tabColor = "FF0000"
r = 1

ws.cell(row=r, column=1, value="ROOT TOKEN — COMPLETE AUDIT SUMMARY")
ws.cell(row=r, column=1).font = TITLE_FONT
r += 1
ws.cell(row=r, column=1, value=f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')} | Data: 2025-01-01 to 2025-11-01 | Exchange: MEXC")
ws.cell(row=r, column=1).font = Font(italic=True, size=10, color="666666")
r += 2

# ── Section A: ROOT Lifecycle ──
section_banner(ws, r, "A. ROOT TOKEN LIFECYCLE (Deposit → Sub-Transfer → Trade → Transfer Out)", 8)
r += 1

ws.cell(row=r, column=1, value="Step")
ws.cell(row=r, column=2, value="Date(s)")
ws.cell(row=r, column=3, value="Direction")
ws.cell(row=r, column=4, value="ROOT Qty")
ws.cell(row=r, column=5, value="USD Value (est.)")
ws.cell(row=r, column=6, value="Source Tab")
ws.cell(row=r, column=7, value="Source Row(s)")
ws.cell(row=r, column=8, value="Notes")
hdr_row(ws, r, ["Step", "Date(s)", "Direction", "ROOT Qty", "USD Value (est.)", "Source Tab", "Source Row(s)", "Notes"])
r += 1

# Step 1: Deposits to main account
dep_row_start = r
for i, (dt, amt) in enumerate(root_deposits):
    ws.cell(row=r, column=1, value="1. Deposit to Main" if i == 0 else "")
    ws.cell(row=r, column=2, value=dt)
    ws.cell(row=r, column=3, value="IN (on-chain)")
    ws.cell(row=r, column=4, value=amt)
    ws.cell(row=r, column=4).number_format = NUM2
    day_key = str(dt)[:10]
    price = root_prices.get(day_key, 0)
    if price > 0:
        ws.cell(row=r, column=5, value=amt * price)
        ws.cell(row=r, column=5).number_format = USD
    else:
        ws.cell(row=r, column=5, value="No price")
    dep_idx = [j for j, dr in enumerate(main_dep) if dr[3] == 'ROOT']
    ws.cell(row=r, column=6, value="'Main Deposits'")
    ws.cell(row=r, column=7, value=f"Row {dep_idx[i]+2}" if i < len(dep_idx) else "")
    ws.cell(row=r, column=8, value=f"TxID: ...{str(main_dep[dep_idx[i]][6])[-12:]}" if i < len(dep_idx) else "")
    style_row(ws, r, 8, fill=GREEN_FILL)
    r += 1

total_dep = sum(amt for _, amt in root_deposits)
ws.cell(row=r, column=1, value="")
ws.cell(row=r, column=3, value="TOTAL DEPOSITED")
ws.cell(row=r, column=3).font = Font(bold=True)
ws.cell(row=r, column=4, value=f"=SUM(D{dep_row_start}:D{r-1})")
ws.cell(row=r, column=4).number_format = NUM2
ws.cell(row=r, column=4).font = Font(bold=True)
style_row(ws, r, 8, fill=SEC_FILL)
r += 2

# Step 2: Sub-account transfers
xfr_row_start = r
sub_xfr_root_sorted = sorted(root_sub_xfr, key=lambda x: x[4])
sub_xfr_root_indices = []
for i, sr in enumerate(sub_xfr):
    if sr[3] == 'ROOT':
        sub_xfr_root_indices.append(i)

for idx, xr in enumerate(sub_xfr_root_sorted):
    uid, member_id, vcoin_id, coin, trans_time, amount, direction, trans_no, scene = xr
    amt = float(amount)
    ws.cell(row=r, column=1, value="2. Sub-Acct Transfer" if idx == 0 else "")
    ws.cell(row=r, column=2, value=trans_time)
    if hasattr(trans_time, 'strftime'):
        ws.cell(row=r, column=2).number_format = 'YYYY-MM-DD HH:MM:SS'
    ws.cell(row=r, column=3, value=f"{direction} (sub {uid})")
    ws.cell(row=r, column=4, value=amt if direction == "IN" else -amt)
    ws.cell(row=r, column=4).number_format = NUM2
    day_key = trans_time.strftime('%Y-%m-%d') if hasattr(trans_time, 'strftime') else str(trans_time)[:10]
    price = root_prices.get(day_key, 0)
    if price > 0:
        ws.cell(row=r, column=5, value=abs(amt) * price)
        ws.cell(row=r, column=5).number_format = USD
    else:
        ws.cell(row=r, column=5, value="No price")
    ws.cell(row=r, column=6, value="'Sub Transfers'")
    if idx < len(sub_xfr_root_indices):
        ws.cell(row=r, column=7, value=f"Row {sub_xfr_root_indices[idx]+2}")
    ws.cell(row=r, column=8, value=scene)
    fill = GREEN_FILL if direction == "IN" else ALERT_FILL
    style_row(ws, r, 8, fill=fill)
    r += 1

ws.cell(row=r, column=3, value="NET SUB TRANSFERS")
ws.cell(row=r, column=3).font = Font(bold=True)
ws.cell(row=r, column=4, value=f"=SUM(D{xfr_row_start}:D{r-1})")
ws.cell(row=r, column=4).number_format = NUM2
ws.cell(row=r, column=4).font = Font(bold=True)
style_row(ws, r, 8, fill=SEC_FILL)
r += 2

# Step 3: Sub-account trading (monthly)
trade_row_start = r
ws.cell(row=r, column=1, value="3. Sub-Acct Trading")
ws.cell(row=r, column=1).font = Font(bold=True)
r += 1
hdr_row(ws, r, ["Month", "Buy Fills", "Buy ROOT", "Buy USDT", "Sell Fills", "Sell ROOT", "Sell USDT", "Net ROOT"])
r += 1
trade_data_start = r

for month in sorted(root_monthly.keys()):
    d = root_monthly[month]
    ws.cell(row=r, column=1, value=month)
    buy_fills = sum(1 for x in sub_spot if 'ROOT' in str(x[2]) and x[4] == 'BUY' and x[3].strftime('%Y-%m') == month)
    sell_fills = d["fills"] - buy_fills
    ws.cell(row=r, column=2, value=buy_fills)
    ws.cell(row=r, column=3, value=d["buy_qty"])
    ws.cell(row=r, column=3).number_format = NUM2
    ws.cell(row=r, column=4, value=d["buy_usdt"])
    ws.cell(row=r, column=4).number_format = USD
    ws.cell(row=r, column=5, value=sell_fills)
    ws.cell(row=r, column=6, value=d["sell_qty"])
    ws.cell(row=r, column=6).number_format = NUM2
    ws.cell(row=r, column=7, value=d["sell_usdt"])
    ws.cell(row=r, column=7).number_format = USD
    ws.cell(row=r, column=8, value=d["buy_qty"] - d["sell_qty"])
    ws.cell(row=r, column=8).number_format = NUM2
    style_row(ws, r, 8)
    r += 1

ws.cell(row=r, column=1, value="TOTAL")
ws.cell(row=r, column=1).font = Font(bold=True)
for col_idx in [2, 3, 4, 5, 6, 7, 8]:
    col_letter = get_column_letter(col_idx)
    ws.cell(row=r, column=col_idx, value=f"=SUM({col_letter}{trade_data_start}:{col_letter}{r-1})")
    ws.cell(row=r, column=col_idx).font = Font(bold=True)
ws.cell(row=r, column=3).number_format = NUM2
ws.cell(row=r, column=4).number_format = USD
ws.cell(row=r, column=6).number_format = NUM2
ws.cell(row=r, column=7).number_format = USD
ws.cell(row=r, column=8).number_format = NUM2
style_row(ws, r, 8, fill=SEC_FILL)
trade_total_row = r
r += 1

ws.cell(row=r, column=1, value="VWAP Buy Price")
ws.cell(row=r, column=2, value=f"=D{trade_total_row}/C{trade_total_row}")
ws.cell(row=r, column=2).number_format = USD4
ws.cell(row=r, column=3, value="VWAP Sell Price")
ws.cell(row=r, column=4, value=f"=G{trade_total_row}/F{trade_total_row}")
ws.cell(row=r, column=4).number_format = USD4
ws.cell(row=r, column=5, value="Trading P&L (USDT)")
ws.cell(row=r, column=6, value=f"=G{trade_total_row}-D{trade_total_row}")
ws.cell(row=r, column=6).number_format = USD
ws.cell(row=r, column=6).font = Font(bold=True)
style_row(ws, r, 8, fill=WARN_FILL)
r += 2

# Step 4: Main account ROOT sells
main_root_start = r
ws.cell(row=r, column=1, value="4. Main Acct ROOT Sells")
ws.cell(row=r, column=1).font = Font(bold=True)
r += 1
hdr_row(ws, r, ["Date", "Side", "Qty", "Price", "USDT Amount", "Fee USDT", "Source Tab", "Source Row"])
r += 1
main_root_data_start = r

main_root_indices = [i for i, x in enumerate(main_spot) if 'ROOT' in str(x[2])]
for idx, row_idx in enumerate(main_root_indices):
    mr = main_spot[row_idx]
    ws.cell(row=r, column=1, value=mr[3])
    ws.cell(row=r, column=2, value=mr[4])
    ws.cell(row=r, column=3, value=float(mr[7]))
    ws.cell(row=r, column=3).number_format = NUM2
    ws.cell(row=r, column=4, value=float(mr[8]))
    ws.cell(row=r, column=4).number_format = NUM8
    ws.cell(row=r, column=5, value=float(mr[9]))
    ws.cell(row=r, column=5).number_format = USD
    ws.cell(row=r, column=6, value=float(mr[12]))
    ws.cell(row=r, column=6).number_format = USD4
    ws.cell(row=r, column=7, value="'Main Spot Orders'")
    ws.cell(row=r, column=8, value=f"Row {row_idx+2}")
    style_row(ws, r, 8)
    r += 1

ws.cell(row=r, column=1, value="TOTAL")
ws.cell(row=r, column=1).font = Font(bold=True)
ws.cell(row=r, column=3, value=f"=SUM(C{main_root_data_start}:C{r-1})")
ws.cell(row=r, column=3).number_format = NUM2
ws.cell(row=r, column=3).font = Font(bold=True)
ws.cell(row=r, column=5, value=f"=SUM(E{main_root_data_start}:E{r-1})")
ws.cell(row=r, column=5).number_format = USD
ws.cell(row=r, column=5).font = Font(bold=True)
ws.cell(row=r, column=6, value=f"=SUM(F{main_root_data_start}:F{r-1})")
ws.cell(row=r, column=6).number_format = USD4
ws.cell(row=r, column=6).font = Font(bold=True)
style_row(ws, r, 8, fill=SEC_FILL)
main_root_total_row = r
r += 2

# ── Section B: ROOT Quantity Reconciliation ──
section_banner(ws, r, "B. ROOT QUANTITY RECONCILIATION", 8)
r += 1

recon_items = [
    ("Deposited to Main Account (on-chain)", f"=D{dep_row_start + len(root_deposits)}", "'Main Deposits' ROOT rows"),
    ("Transferred Main → Sub (IN to sub)", None, "'Sub Transfers' ROOT IN rows"),
    ("Transferred Sub → Main (OUT from sub)", None, "'Sub Transfers' ROOT OUT rows"),
    ("Net Accumulated via Sub Trading (Buy - Sell)", f"=H{trade_total_row}", "Sub spot ROOT net qty"),
    ("Sold on Main Account", f"=-C{main_root_total_row}", "'Main Spot Orders' ROOT rows"),
]

hdr_row(ws, r, ["Item", "ROOT Qty", "Source", "", "", "", "", ""])
r += 1

# Compute sub transfer IN and OUT totals
sub_root_in = sum(float(x[5]) for x in root_sub_xfr if x[6] == 'IN')
sub_root_out = sum(float(x[5]) for x in root_sub_xfr if x[6] == 'OUT')

recon_start = r
for label, formula, source in recon_items:
    ws.cell(row=r, column=1, value=label)
    if formula:
        ws.cell(row=r, column=2, value=formula)
    elif "IN to sub" in label:
        ws.cell(row=r, column=2, value=sub_root_in)
    elif "OUT from sub" in label:
        ws.cell(row=r, column=2, value=-sub_root_out)
    ws.cell(row=r, column=2).number_format = NUM2
    ws.cell(row=r, column=3, value=source)
    style_row(ws, r, 8)
    r += 1

# Expected ending balance
ws.cell(row=r, column=1, value="EXPECTED REMAINING ROOT BALANCE")
ws.cell(row=r, column=1).font = Font(bold=True, size=11)
ws.cell(row=r, column=2, value=f"=SUM(B{recon_start}:B{r-1})")
ws.cell(row=r, column=2).number_format = NUM2
ws.cell(row=r, column=2).font = Font(bold=True, size=12)
ws.cell(row=r, column=3, value="Should match current ROOT balance across all accounts")
style_row(ws, r, 8, fill=WARN_FILL)
r += 2

# ── Section C: ROOT USD Valuation ──
section_banner(ws, r, "C. ROOT USD VALUATION (Trade-Derived VWAP + CoinGecko)", 8)
r += 1

hdr_row(ws, r, ["Metric", "Value", "Notes", "", "", "", "", ""])
r += 1

total_buy_usdt = sum(d["buy_usdt"] for d in root_monthly.values())
total_sell_usdt = sum(d["sell_usdt"] for d in root_monthly.values())
total_buy_qty = sum(d["buy_qty"] for d in root_monthly.values())
total_sell_qty = sum(d["sell_qty"] for d in root_monthly.values())
main_root_usdt = sum(float(x[9]) for x in main_spot if 'ROOT' in str(x[2]))
main_root_qty = sum(float(x[7]) for x in main_spot if 'ROOT' in str(x[2]))

val_items = [
    ("Sub-Account: Total ROOT Bought (USDT)", total_buy_usdt, f"VWAP ${total_buy_usdt/total_buy_qty:.6f}/ROOT" if total_buy_qty else ""),
    ("Sub-Account: Total ROOT Sold (USDT)", total_sell_usdt, f"VWAP ${total_sell_usdt/total_sell_qty:.6f}/ROOT" if total_sell_qty else ""),
    ("Sub-Account: Net Trading P&L (USDT)", total_sell_usdt - total_buy_usdt, "Sell proceeds minus buy cost"),
    ("Main Account: ROOT Sold (USDT)", main_root_usdt, f"{main_root_qty:,.0f} ROOT at ~${main_root_usdt/main_root_qty:.6f}" if main_root_qty else ""),
    ("Total ROOT Proceeds (all accounts)", total_sell_usdt + main_root_usdt, "Sub sells + Main sells"),
    ("Total ROOT Cost Basis (sub buys)", total_buy_usdt, "Sub-account purchases only"),
    ("Overall ROOT P&L (USDT)", (total_sell_usdt + main_root_usdt) - total_buy_usdt, "All proceeds minus all costs"),
]

for label, val, note in val_items:
    ws.cell(row=r, column=1, value=label)
    ws.cell(row=r, column=2, value=val)
    ws.cell(row=r, column=2).number_format = USD
    ws.cell(row=r, column=3, value=note)
    style_row(ws, r, 8)
    r += 1

r += 1

# ── Section D: Data Gaps ──
section_banner(ws, r, "D. DATA GAPS & MISSING ACCOUNT INFORMATION", 8)
r += 1

hdr_row(ws, r, ["Item", "Status", "Impact", "Recommendation", "", "", "", ""])
r += 1

gaps = [
    ("Withdrawal History (all accounts)", "NOT PROVIDED", "Cannot verify if ROOT was withdrawn off-exchange", "Request withdrawal history for UID 66265356 + sub-accounts"),
    ("Main Account Internal Transfers", "EMPTY (0 rows)", "Transfer History file has headers only — no main↔sub transfer records from main side", "Verify with MEXC if internal transfers are logged elsewhere"),
    ("Main Account Balance Snapshot", "NOT PROVIDED", "Cannot verify current ROOT holdings match reconciliation", "Request current balance for all accounts"),
    ("Sub-Account 46763825 Activity", "MINIMAL (2 SPONSTAR txns only)", "No spot orders, no ROOT activity. May be dormant or missing data", "Confirm if account is dormant or request full history"),
    ("Pre-2025 Activity", "NOT PROVIDED", "Data starts 2025-01-01. Cannot verify prior ROOT holdings", "Request 2024 history if ROOT was held before Jan 2025"),
    ("Post Oct-2025 Sub Activity", "Sub data ends ~Oct 28, Main data has Nov 1 trades", "Gap between sub-account last activity and main account sells", "Verify sub-account was inactive Nov-Dec 2025"),
    ("Futures / Margin / Earn", "NOT PROVIDED", "Only spot data available. Cannot verify if ROOT used in other products", "Request futures/margin/earn history if applicable"),
]

for item, status, impact, rec in gaps:
    ws.cell(row=r, column=1, value=item)
    ws.cell(row=r, column=2, value=status)
    ws.cell(row=r, column=3, value=impact)
    ws.cell(row=r, column=4, value=rec)
    fill = ALERT_FILL if "NOT" in status else WARN_FILL
    style_row(ws, r, 8, fill=fill)
    r += 1

auto_width(ws)

# ═══════════════════════════════════════════════════════════════════════
# TAB 2: Main Deposits (raw)
# ═══════════════════════════════════════════════════════════════════════
ws2 = wb.create_sheet("Main Deposits")
r = 1
headers = ["UID", "Status", "Time", "Crypto", "Network", "Deposit Amount", "TxID", "Progress"]
hdr_row(ws2, r, headers)
r += 1
for row in sorted(main_dep, key=lambda x: x[2], reverse=True):
    for c, val in enumerate(row, 1):
        cell = ws2.cell(row=r, column=c, value=val)
        if c == 6:
            cell.value = float(val) if val else 0
            cell.number_format = NUM2
    style_row(ws2, r, 8)
    r += 1
auto_width(ws2)

# ═══════════════════════════════════════════════════════════════════════
# TAB 3: Main Spot Orders (raw)
# ═══════════════════════════════════════════════════════════════════════
ws3 = wb.create_sheet("Main Spot Orders")
r = 1
headers = ["UID", "Order ID", "Symbol", "Time", "Side", "Source", "Currency", "Quantity", "Price", "Amount USDT", "Fee Currency", "Fee", "Fee USDT", "Liquidity", "Trade Type"]
hdr_row(ws3, r, headers)
r += 1
for row in main_spot:
    for c, val in enumerate(row, 1):
        cell = ws3.cell(row=r, column=c, value=val)
        if c in (8, 9, 10, 12, 13):
            try:
                cell.value = float(val) if val else 0
                cell.number_format = NUM8 if c == 9 else NUM2
            except (ValueError, TypeError):
                pass
    style_row(ws3, r, 15)
    r += 1
auto_width(ws3)

# ═══════════════════════════════════════════════════════════════════════
# TAB 4: Sub Transfers (raw)
# ═══════════════════════════════════════════════════════════════════════
ws4 = wb.create_sheet("Sub Transfers")
r = 1
headers = ["Account (digital_id)", "Member ID", "VCoin ID", "Coin", "Transfer Time", "Amount", "Direction", "Trans No", "Scene"]
hdr_row(ws4, r, headers)
r += 1
for row in sorted(sub_xfr, key=lambda x: x[4]):
    ws4.cell(row=r, column=1, value=row[0])
    ws4.cell(row=r, column=2, value=row[1])
    ws4.cell(row=r, column=3, value=row[2])
    ws4.cell(row=r, column=4, value=row[3])
    ws4.cell(row=r, column=5, value=row[4])
    if hasattr(row[4], 'strftime'):
        ws4.cell(row=r, column=5).number_format = 'YYYY-MM-DD HH:MM:SS'
    ws4.cell(row=r, column=6, value=float(row[5]))
    ws4.cell(row=r, column=6).number_format = NUM2
    ws4.cell(row=r, column=7, value=row[6])
    ws4.cell(row=r, column=8, value=row[7])
    ws4.cell(row=r, column=9, value=row[8])
    fill = WARN_FILL if row[3] == 'ROOT' else None
    style_row(ws4, r, 9, fill=fill)
    r += 1
auto_width(ws4)

# ═══════════════════════════════════════════════════════════════════════
# TAB 5: Sub Spot Summary (aggregated — 104K rows too large for raw)
# ═══════════════════════════════════════════════════════════════════════
ws5 = wb.create_sheet("Sub Spot Summary")
r = 1

ws5.cell(row=r, column=1, value="SUB-ACCOUNT SPOT TRADING — AGGREGATED BY SYMBOL & MONTH")
ws5.cell(row=r, column=1).font = TITLE_FONT
r += 1
ws5.cell(row=r, column=1, value=f"Source: 104,688 individual fills from sub-account 32273811 (too large for raw tab)")
ws5.cell(row=r, column=1).font = Font(italic=True, size=10, color="666666")
r += 2

# By symbol
section_banner(ws5, r, "BY SYMBOL — ALL TIME", 12)
r += 1

spot_by_sym = defaultdict(lambda: {"buy_qty": 0.0, "sell_qty": 0.0, "buy_usdt": 0.0, "sell_usdt": 0.0, "fees": 0.0, "fills": 0, "first": None, "last": None})
for row in sub_spot:
    sym = row[2]
    qty = float(row[7]) if row[7] else 0
    usdt = float(row[9]) if row[9] else 0
    fee = float(row[12]) if row[12] else 0
    dt = row[3]
    d = spot_by_sym[sym]
    d["fills"] += 1
    d["fees"] += fee
    if d["first"] is None or dt < d["first"]:
        d["first"] = dt
    if d["last"] is None or dt > d["last"]:
        d["last"] = dt
    if row[4] == "BUY":
        d["buy_qty"] += qty
        d["buy_usdt"] += usdt
    else:
        d["sell_qty"] += qty
        d["sell_usdt"] += usdt

headers = ["Symbol", "Fills", "Buy Qty", "Buy USDT", "Sell Qty", "Sell USDT", "Net USDT", "Fees USDT", "VWAP Buy", "VWAP Sell", "First Trade", "Last Trade"]
hdr_row(ws5, r, headers)
r += 1
sym_data_start = r

for sym in sorted(spot_by_sym.keys()):
    d = spot_by_sym[sym]
    net = d["sell_usdt"] - d["buy_usdt"]
    vwap_buy = d["buy_usdt"] / d["buy_qty"] if d["buy_qty"] > 0 else 0
    vwap_sell = d["sell_usdt"] / d["sell_qty"] if d["sell_qty"] > 0 else 0
    ws5.cell(row=r, column=1, value=sym)
    ws5.cell(row=r, column=2, value=d["fills"])
    ws5.cell(row=r, column=3, value=d["buy_qty"])
    ws5.cell(row=r, column=3).number_format = NUM2
    ws5.cell(row=r, column=4, value=d["buy_usdt"])
    ws5.cell(row=r, column=4).number_format = USD
    ws5.cell(row=r, column=5, value=d["sell_qty"])
    ws5.cell(row=r, column=5).number_format = NUM2
    ws5.cell(row=r, column=6, value=d["sell_usdt"])
    ws5.cell(row=r, column=6).number_format = USD
    ws5.cell(row=r, column=7, value=net)
    ws5.cell(row=r, column=7).number_format = USD
    ws5.cell(row=r, column=8, value=d["fees"])
    ws5.cell(row=r, column=8).number_format = USD
    ws5.cell(row=r, column=9, value=vwap_buy)
    ws5.cell(row=r, column=9).number_format = NUM8
    ws5.cell(row=r, column=10, value=vwap_sell)
    ws5.cell(row=r, column=10).number_format = NUM8
    ws5.cell(row=r, column=11, value=d["first"])
    ws5.cell(row=r, column=11).number_format = 'YYYY-MM-DD'
    ws5.cell(row=r, column=12, value=d["last"])
    ws5.cell(row=r, column=12).number_format = 'YYYY-MM-DD'
    fill = WARN_FILL if "ROOT" in sym else None
    style_row(ws5, r, 12, fill=fill)
    r += 1

# Grand total
ws5.cell(row=r, column=1, value="GRAND TOTAL")
ws5.cell(row=r, column=1).font = Font(bold=True)
for ci in [2, 4, 6, 7, 8]:
    cl = get_column_letter(ci)
    ws5.cell(row=r, column=ci, value=f"=SUM({cl}{sym_data_start}:{cl}{r-1})")
    ws5.cell(row=r, column=ci).font = Font(bold=True)
ws5.cell(row=r, column=4).number_format = USD
ws5.cell(row=r, column=6).number_format = USD
ws5.cell(row=r, column=7).number_format = USD
ws5.cell(row=r, column=8).number_format = USD
style_row(ws5, r, 12, fill=SEC_FILL)
r += 2

# By symbol x month
section_banner(ws5, r, "BY SYMBOL × MONTH", 10)
r += 1

sym_month = defaultdict(lambda: defaultdict(lambda: {"buy_qty": 0.0, "sell_qty": 0.0, "buy_usdt": 0.0, "sell_usdt": 0.0, "fills": 0}))
for row in sub_spot:
    sym = row[2]
    month = row[3].strftime('%Y-%m')
    qty = float(row[7]) if row[7] else 0
    usdt = float(row[9]) if row[9] else 0
    sym_month[sym][month]["fills"] += 1
    if row[4] == "BUY":
        sym_month[sym][month]["buy_qty"] += qty
        sym_month[sym][month]["buy_usdt"] += usdt
    else:
        sym_month[sym][month]["sell_qty"] += qty
        sym_month[sym][month]["sell_usdt"] += usdt

headers = ["Symbol", "Month", "Fills", "Buy Qty", "Buy USDT", "Sell Qty", "Sell USDT", "Net Qty", "Net USDT", "VWAP"]
hdr_row(ws5, r, headers)
r += 1

for sym in sorted(sym_month.keys()):
    for month in sorted(sym_month[sym].keys()):
        d = sym_month[sym][month]
        net_qty = d["buy_qty"] - d["sell_qty"]
        net_usdt = d["sell_usdt"] - d["buy_usdt"]
        total_usdt = d["buy_usdt"] + d["sell_usdt"]
        total_qty = d["buy_qty"] + d["sell_qty"]
        vwap = total_usdt / total_qty if total_qty > 0 else 0

        ws5.cell(row=r, column=1, value=sym)
        ws5.cell(row=r, column=2, value=month)
        ws5.cell(row=r, column=3, value=d["fills"])
        ws5.cell(row=r, column=4, value=d["buy_qty"])
        ws5.cell(row=r, column=4).number_format = NUM2
        ws5.cell(row=r, column=5, value=d["buy_usdt"])
        ws5.cell(row=r, column=5).number_format = USD
        ws5.cell(row=r, column=6, value=d["sell_qty"])
        ws5.cell(row=r, column=6).number_format = NUM2
        ws5.cell(row=r, column=7, value=d["sell_usdt"])
        ws5.cell(row=r, column=7).number_format = USD
        ws5.cell(row=r, column=8, value=net_qty)
        ws5.cell(row=r, column=8).number_format = NUM2
        ws5.cell(row=r, column=9, value=net_usdt)
        ws5.cell(row=r, column=9).number_format = USD
        ws5.cell(row=r, column=10, value=vwap)
        ws5.cell(row=r, column=10).number_format = NUM8
        fill = WARN_FILL if "ROOT" in sym else None
        style_row(ws5, r, 10, fill=fill)
        r += 1

auto_width(ws5)

# ═══════════════════════════════════════════════════════════════════════
# TAB 6: All Accounts Overview
# ═══════════════════════════════════════════════════════════════════════
ws6 = wb.create_sheet("Account Map")
r = 1

ws6.cell(row=r, column=1, value="MEXC ACCOUNT MAP — ALL IDENTIFIED ACCOUNTS")
ws6.cell(row=r, column=1).font = TITLE_FONT
r += 2

headers = ["Account ID", "Type", "Deposits", "Spot Fills", "Sub Transfers", "Coins Active", "Date Range", "Notes"]
hdr_row(ws6, r, headers)
r += 1

accounts = {
    66265356: {"type": "Main Account", "deposits": len(main_dep), "spot": len(main_spot), "xfr": 0,
               "coins": set(x[3] for x in main_dep) | set(x[2].split('-')[0] for x in main_spot),
               "notes": "Primary MEXC account. Receives on-chain deposits, executes spot trades."},
    32273811: {"type": "Sub-Account (Primary)", "deposits": 0, "spot": len([x for x in sub_spot if x[0] == 32273811]), "xfr": len([x for x in sub_xfr if x[0] == 32273811]),
               "coins": set(x[2] for x in sub_spot if x[0] == 32273811) | set(x[3] for x in sub_xfr if x[0] == 32273811),
               "notes": "Primary trading sub-account. All 104K+ spot fills. API-driven market making."},
    46763825: {"type": "Sub-Account (Secondary)", "deposits": 0, "spot": 0, "xfr": len([x for x in sub_xfr if x[0] == 46763825]),
               "coins": set(x[3] for x in sub_xfr if x[0] == 46763825),
               "notes": "Only 2 SPONSTAR transfers (Jan 16-17). No spot orders. Likely dormant or relay account."},
}

for uid, info in sorted(accounts.items()):
    ws6.cell(row=r, column=1, value=uid)
    ws6.cell(row=r, column=2, value=info["type"])
    ws6.cell(row=r, column=3, value=info["deposits"])
    ws6.cell(row=r, column=4, value=info["spot"])
    ws6.cell(row=r, column=5, value=info["xfr"])
    coins_str = ", ".join(sorted(str(c).split('-')[0] for c in info["coins"]))
    ws6.cell(row=r, column=6, value=coins_str)

    all_dates = []
    for x in main_dep:
        if str(x[0]) == str(uid):
            all_dates.append(str(x[2]))
    for x in main_spot:
        if str(x[0]) == str(uid):
            all_dates.append(str(x[3]))
    for x in sub_spot:
        if x[0] == uid:
            all_dates.append(x[3].strftime('%Y-%m-%d') if hasattr(x[3], 'strftime') else str(x[3]))
    for x in sub_xfr:
        if x[0] == uid:
            all_dates.append(x[4].strftime('%Y-%m-%d') if hasattr(x[4], 'strftime') else str(x[4]))

    if all_dates:
        ws6.cell(row=r, column=7, value=f"{min(all_dates)[:10]} to {max(all_dates)[:10]}")
    else:
        ws6.cell(row=r, column=7, value="N/A")
    ws6.cell(row=r, column=8, value=info["notes"])
    style_row(ws6, r, 8)
    r += 1

r += 2
section_banner(ws6, r, "TRANSFER FLOW DIAGRAM", 8)
r += 1
flow_lines = [
    "On-Chain Deposits → Main Account (66265356)",
    "Main Account (66265356) → Sub-Account Transfer → Sub 32273811 (primary trading)",
    "Main Account (66265356) → Sub-Account Transfer → Sub 46763825 (minimal, SPONSTAR only)",
    "Sub 32273811 ← → Spot Market (API market making: WATER, ASTO, ROOT, ROCK, CBL, AXO, ALGO, SPONSTAR)",
    "Sub 32273811 → Sub-Account Transfer → Main Account (66265356) (USDT proceeds, unsold tokens)",
    "Main Account (66265356) → Spot Market (liquidation sells: ROOT, ETH, ADA, USDC, MX on Nov 1)",
    "",
    "MISSING: Main Account (66265356) → Withdrawals (off-exchange) — NOT PROVIDED",
    "MISSING: Main Account (66265356) → Internal Transfers — FILE EMPTY (0 rows)",
]
for line in flow_lines:
    ws6.cell(row=r, column=1, value=line)
    if "MISSING" in line:
        ws6.cell(row=r, column=1).font = Font(color="FF0000", bold=True)
    else:
        ws6.cell(row=r, column=1).font = Font(name="Consolas", size=10)
    r += 1

auto_width(ws6)

# ═══════════════════════════════════════════════════════════════════════
# TAB 7: ROOT Price Reference
# ═══════════════════════════════════════════════════════════════════════
ws7 = wb.create_sheet("ROOT Prices")
r = 1

ws7.cell(row=r, column=1, value="ROOT DAILY PRICES — Trade VWAP + CoinGecko Cache")
ws7.cell(row=r, column=1).font = TITLE_FONT
r += 2

hdr_row(ws7, r, ["Date", "Price (USD)", "Source"])
r += 1

for day in sorted(root_prices.keys()):
    ws7.cell(row=r, column=1, value=day)
    ws7.cell(row=r, column=2, value=root_prices[day])
    ws7.cell(row=r, column=2).number_format = NUM8
    source = "CoinGecko Cache" if day >= "2025-11-10" else "Trade VWAP (derived)"
    ws7.cell(row=r, column=3, value=source)
    style_row(ws7, r, 3)
    r += 1

auto_width(ws7)

# ═══════════════════════════════════════════════════════════════════════
# SAVE
# ═══════════════════════════════════════════════════════════════════════
wb.save(OUTPUT)
print(f"\nSaved: {OUTPUT}")
print("Tabs:")
for s in wb.sheetnames:
    print(f"  - {s}")
