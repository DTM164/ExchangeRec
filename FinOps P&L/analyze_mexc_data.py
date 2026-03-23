"""Analyze MEXC SubAccount data and produce audit-ready XLSX report."""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, numbers
from openpyxl.utils import get_column_letter
from collections import defaultdict
from datetime import datetime
import os

TRANSFER_FILE = r"c:\Users\DanPeterson\Downloads\Telegram Desktop\202603050039_SubAccount_Transfer.xlsx"
ORDERS_FILE = r"c:\Users\DanPeterson\Downloads\Telegram Desktop\202603050039_Subaccount_Filled_Spot_Orders.xlsx"
OUTPUT_DIR = r"c:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\outputs"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "MEXC_SubAccount_Activity_Audit_2026-03-10.xlsx")

# ── Styles ──────────────────────────────────────────────────────────────
HEADER_FONT = Font(bold=True, color="FFFFFF", size=11)
HEADER_FILL = PatternFill(start_color="2F5496", end_color="2F5496", fill_type="solid")
SECTION_FILL = PatternFill(start_color="D6E4F0", end_color="D6E4F0", fill_type="solid")
SECTION_FONT = Font(bold=True, size=11)
WARN_FILL = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")
ALERT_FILL = PatternFill(start_color="FCE4EC", end_color="FCE4EC", fill_type="solid")
THIN_BORDER = Border(
    left=Side(style="thin"), right=Side(style="thin"),
    top=Side(style="thin"), bottom=Side(style="thin")
)
NUM_FMT = '#,##0.00'
NUM_FMT_LONG = '#,##0.00000000'
NUM_FMT_USD = '$#,##0.00'


def style_header(ws, row, max_col):
    for c in range(1, max_col + 1):
        cell = ws.cell(row=row, column=c)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(horizontal="center", wrap_text=True)
        cell.border = THIN_BORDER


def style_data_row(ws, row, max_col, fill=None):
    for c in range(1, max_col + 1):
        cell = ws.cell(row=row, column=c)
        cell.border = THIN_BORDER
        if fill:
            cell.fill = fill


def auto_width(ws, max_col, max_row):
    for c in range(1, max_col + 1):
        max_len = 0
        for r in range(1, min(max_row + 1, 200)):
            val = ws.cell(row=r, column=c).value
            if val is not None:
                max_len = max(max_len, len(str(val)))
        ws.column_dimensions[get_column_letter(c)].width = min(max_len + 3, 40)


# ── Load Data ───────────────────────────────────────────────────────────
print("Loading transfers...")
wb_t = openpyxl.load_workbook(TRANSFER_FILE, read_only=True)
t_rows = list(wb_t.active.iter_rows(values_only=True))
t_header = t_rows[0]
t_data = t_rows[1:]
wb_t.close()

print("Loading spot orders...")
wb_o = openpyxl.load_workbook(ORDERS_FILE, read_only=True)
o_rows = list(wb_o.active.iter_rows(values_only=True))
o_header = o_rows[0]
o_data = o_rows[1:]
wb_o.close()

print(f"Transfers: {len(t_data)} rows, Spot Orders: {len(o_data)} rows")

# ── Analysis ────────────────────────────────────────────────────────────
# Transfer analysis
transfer_accounts = defaultdict(lambda: defaultdict(lambda: {"IN": 0.0, "OUT": 0.0, "IN_count": 0, "OUT_count": 0, "dates": []}))
for r in t_data:
    uid, member_id, vcoin_id, coin, trans_time, amount, direction, trans_no, scene = r
    amt = float(amount)
    d = transfer_accounts[uid][coin]
    d[direction] += amt
    d[f"{direction}_count"] += 1
    d["dates"].append(trans_time)

# Spot orders analysis by symbol
spot_by_symbol = defaultdict(lambda: {
    "buy_qty": 0.0, "sell_qty": 0.0,
    "buy_usdt": 0.0, "sell_usdt": 0.0,
    "fees_usdt": 0.0, "fills": 0,
    "first_date": None, "last_date": None,
    "sources": set(), "liquidity": set()
})
spot_by_uid = defaultdict(lambda: defaultdict(lambda: {
    "buy_qty": 0.0, "sell_qty": 0.0,
    "buy_usdt": 0.0, "sell_usdt": 0.0,
    "fees_usdt": 0.0, "fills": 0
}))

for r in o_data:
    uid, order_id, symbol, create_time, side, source, currency, quantity, price, amount_usdt, fee_currency, fee, fee_usdt, liquidity, trade_type = r
    qty = float(quantity) if quantity else 0
    usdt = float(amount_usdt) if amount_usdt else 0
    f_usdt = float(fee_usdt) if fee_usdt else 0

    s = spot_by_symbol[symbol]
    s["fills"] += 1
    s["fees_usdt"] += f_usdt
    s["sources"].add(source)
    s["liquidity"].add(liquidity)
    if s["first_date"] is None or create_time < s["first_date"]:
        s["first_date"] = create_time
    if s["last_date"] is None or create_time > s["last_date"]:
        s["last_date"] = create_time

    u = spot_by_uid[uid][symbol]
    u["fills"] += 1
    u["fees_usdt"] += f_usdt

    if side == "BUY":
        s["buy_qty"] += qty
        s["buy_usdt"] += usdt
        u["buy_qty"] += qty
        u["buy_usdt"] += usdt
    else:
        s["sell_qty"] += qty
        s["sell_usdt"] += usdt
        u["sell_qty"] += qty
        u["sell_usdt"] += usdt

# ROOT-specific analysis
root_transfers = []
for r in t_data:
    if r[3] == "ROOT":
        root_transfers.append(r)

root_orders = []
for r in o_data:
    if "ROOT" in str(r[2]):
        root_orders.append(r)

# ── Build Output XLSX ───────────────────────────────────────────────────
print("Building audit report...")
wb = openpyxl.Workbook()

# ═══ Sheet 1: Executive Summary ═══
ws = wb.active
ws.title = "Executive Summary"
row = 1

ws.cell(row=row, column=1, value="MEXC SubAccount Activity Audit Report")
ws.cell(row=row, column=1).font = Font(bold=True, size=14)
row += 1
ws.cell(row=row, column=1, value=f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
ws.cell(row=row, column=1).font = Font(italic=True, size=10)
row += 2

# Account overview
ws.cell(row=row, column=1, value="ACCOUNT OVERVIEW")
ws.cell(row=row, column=1).font = SECTION_FONT
ws.cell(row=row, column=1).fill = SECTION_FILL
ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=6)
for c in range(1, 7):
    ws.cell(row=row, column=c).fill = SECTION_FILL
row += 1

headers = ["Account (digital_id)", "Type", "Transfer Count", "Spot Fill Count", "Coins Traded", "Date Range"]
for c, h in enumerate(headers, 1):
    ws.cell(row=row, column=c, value=h)
style_header(ws, row, 6)
row += 1

all_uids = sorted(set(r[0] for r in t_data) | set(r[0] for r in o_data))
for uid in all_uids:
    t_count = sum(1 for r in t_data if r[0] == uid)
    o_count = sum(1 for r in o_data if r[0] == uid)
    coins = set()
    dates = []
    for r in t_data:
        if r[0] == uid:
            coins.add(r[3])
            dates.append(r[4])
    for r in o_data:
        if r[0] == uid:
            coins.add(r[2].split("-")[0])
            dates.append(r[3])
    date_range = f"{min(dates).strftime('%Y-%m-%d')} to {max(dates).strftime('%Y-%m-%d')}" if dates else "N/A"
    acct_type = "Primary Sub-Account" if uid == 32273811 else "Secondary Sub-Account"

    ws.cell(row=row, column=1, value=uid)
    ws.cell(row=row, column=2, value=acct_type)
    ws.cell(row=row, column=3, value=t_count)
    ws.cell(row=row, column=4, value=o_count)
    ws.cell(row=row, column=5, value=", ".join(sorted(coins)))
    ws.cell(row=row, column=6, value=date_range)
    style_data_row(ws, row, 6)
    row += 1

row += 1

# Data coverage flags
ws.cell(row=row, column=1, value="DATA COVERAGE & GAPS")
ws.cell(row=row, column=1).font = SECTION_FONT
ws.cell(row=row, column=1).fill = SECTION_FILL
ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=6)
for c in range(1, 7):
    ws.cell(row=row, column=c).fill = SECTION_FILL
row += 1

flags = [
    ("Deposits/Withdrawals (on-chain)", "NOT INCLUDED", "Only sub-account transfers provided. No deposit/withdrawal history from main or sub accounts.", True),
    ("Main Account Activity", "NOT INCLUDED", "No main account spot orders or balances provided. Cannot verify main account trading.", True),
    ("Futures/Margin Activity", "NOT INCLUDED", "Only spot orders provided. No futures, margin, or derivatives data.", True),
    ("Account Balances (Current)", "NOT INCLUDED", "No current balance snapshot. Cannot verify ending positions.", True),
    ("Sub-Account 46763825", "MINIMAL DATA", "Only 2 SPONSTAR transfers (1 IN, 1 OUT). No spot orders. May have activity on other exchanges or be dormant.", False),
    ("Transfer Counterparty", "UNKNOWN", "Transfers show IN/OUT but not the counterparty (main account vs other sub-account).", False),
    ("Date Range", "2025-01-01 to 2025-10-28", "~10 months of data. Verify if account was active before Jan 2025 or after Oct 2025.", False),
]

headers = ["Item", "Status", "Notes", ""]
for c, h in enumerate(headers[:3], 1):
    ws.cell(row=row, column=c, value=h)
style_header(ws, row, 3)
row += 1

for item, status, note, is_alert in flags:
    ws.cell(row=row, column=1, value=item)
    ws.cell(row=row, column=2, value=status)
    ws.cell(row=row, column=3, value=note)
    fill = ALERT_FILL if is_alert else WARN_FILL
    style_data_row(ws, row, 3, fill=fill)
    row += 1

row += 1

# Volume summary
ws.cell(row=row, column=1, value="TOTAL TRADING VOLUME SUMMARY")
ws.cell(row=row, column=1).font = SECTION_FONT
ws.cell(row=row, column=1).fill = SECTION_FILL
ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=6)
for c in range(1, 7):
    ws.cell(row=row, column=c).fill = SECTION_FILL
row += 1

total_buy_usdt = sum(s["buy_usdt"] for s in spot_by_symbol.values())
total_sell_usdt = sum(s["sell_usdt"] for s in spot_by_symbol.values())
total_fees = sum(s["fees_usdt"] for s in spot_by_symbol.values())

summary_items = [
    ("Total Spot Fills", f"{len(o_data):,}"),
    ("Total Buy Volume (USDT)", f"${total_buy_usdt:,.2f}"),
    ("Total Sell Volume (USDT)", f"${total_sell_usdt:,.2f}"),
    ("Net Trading P&L (USDT, Sell - Buy)", f"${total_sell_usdt - total_buy_usdt:,.2f}"),
    ("Total Fees (USDT)", f"${total_fees:,.4f}"),
    ("Unique Trading Pairs", f"{len(spot_by_symbol)}"),
    ("Total Sub-Account Transfers", f"{len(t_data)}"),
]
for label, val in summary_items:
    ws.cell(row=row, column=1, value=label)
    ws.cell(row=row, column=2, value=val)
    ws.cell(row=row, column=1).font = Font(bold=True)
    style_data_row(ws, row, 2)
    row += 1

auto_width(ws, 6, row)

# ═══ Sheet 2: ROOT Focus ═══
ws2 = wb.create_sheet("ROOT Activity Detail")
row = 1

ws2.cell(row=row, column=1, value="ROOT TOKEN - COMPLETE ACTIVITY")
ws2.cell(row=row, column=1).font = Font(bold=True, size=14)
row += 2

# ROOT transfers
ws2.cell(row=row, column=1, value="ROOT SUB-ACCOUNT TRANSFERS")
ws2.cell(row=row, column=1).font = SECTION_FONT
ws2.cell(row=row, column=1).fill = SECTION_FILL
ws2.merge_cells(start_row=row, start_column=1, end_row=row, end_column=7)
for c in range(1, 8):
    ws2.cell(row=row, column=c).fill = SECTION_FILL
row += 1

headers = ["Date", "Account", "Direction", "Amount (ROOT)", "Trans No", "Scene", "Notes"]
for c, h in enumerate(headers, 1):
    ws2.cell(row=row, column=c, value=h)
style_header(ws2, row, 7)
row += 1

root_in_total = 0.0
root_out_total = 0.0
for r in sorted(root_transfers, key=lambda x: x[4]):
    uid, member_id, vcoin_id, coin, trans_time, amount, direction, trans_no, scene = r
    amt = float(amount)
    ws2.cell(row=row, column=1, value=trans_time)
    ws2.cell(row=row, column=1).number_format = 'YYYY-MM-DD HH:MM:SS'
    ws2.cell(row=row, column=2, value=uid)
    ws2.cell(row=row, column=3, value=direction)
    ws2.cell(row=row, column=4, value=amt)
    ws2.cell(row=row, column=4).number_format = NUM_FMT
    ws2.cell(row=row, column=5, value=trans_no)
    ws2.cell(row=row, column=6, value=scene)
    if direction == "IN":
        root_in_total += amt
    else:
        root_out_total += amt
    style_data_row(ws2, row, 7)
    row += 1

# Totals
ws2.cell(row=row, column=1, value="TOTAL")
ws2.cell(row=row, column=1).font = Font(bold=True)
ws2.cell(row=row, column=3, value="IN")
ws2.cell(row=row, column=4, value=root_in_total)
ws2.cell(row=row, column=4).number_format = NUM_FMT
ws2.cell(row=row, column=4).font = Font(bold=True)
style_data_row(ws2, row, 7, fill=SECTION_FILL)
row += 1
ws2.cell(row=row, column=3, value="OUT")
ws2.cell(row=row, column=4, value=root_out_total)
ws2.cell(row=row, column=4).number_format = NUM_FMT
ws2.cell(row=row, column=4).font = Font(bold=True)
style_data_row(ws2, row, 7, fill=SECTION_FILL)
row += 1
ws2.cell(row=row, column=3, value="NET")
ws2.cell(row=row, column=4, value=root_in_total - root_out_total)
ws2.cell(row=row, column=4).number_format = NUM_FMT
ws2.cell(row=row, column=4).font = Font(bold=True, color="FF0000" if root_in_total - root_out_total < 0 else "008000")
style_data_row(ws2, row, 7, fill=SECTION_FILL)
row += 2

# ROOT spot orders summary
ws2.cell(row=row, column=1, value="ROOT SPOT TRADING SUMMARY")
ws2.cell(row=row, column=1).font = SECTION_FONT
ws2.cell(row=row, column=1).fill = SECTION_FILL
ws2.merge_cells(start_row=row, start_column=1, end_row=row, end_column=7)
for c in range(1, 8):
    ws2.cell(row=row, column=c).fill = SECTION_FILL
row += 1

root_symbols = sorted([s for s in spot_by_symbol if "ROOT" in s])
if root_symbols:
    headers = ["Pair", "Fills", "Buy Qty", "Buy USDT", "Sell Qty", "Sell USDT", "Net USDT"]
    for c, h in enumerate(headers, 1):
        ws2.cell(row=row, column=c, value=h)
    style_header(ws2, row, 7)
    row += 1

    for sym in root_symbols:
        d = spot_by_symbol[sym]
        net = d["sell_usdt"] - d["buy_usdt"]
        ws2.cell(row=row, column=1, value=sym)
        ws2.cell(row=row, column=2, value=d["fills"])
        ws2.cell(row=row, column=3, value=d["buy_qty"])
        ws2.cell(row=row, column=3).number_format = NUM_FMT
        ws2.cell(row=row, column=4, value=d["buy_usdt"])
        ws2.cell(row=row, column=4).number_format = NUM_FMT_USD
        ws2.cell(row=row, column=5, value=d["sell_qty"])
        ws2.cell(row=row, column=5).number_format = NUM_FMT
        ws2.cell(row=row, column=6, value=d["sell_usdt"])
        ws2.cell(row=row, column=6).number_format = NUM_FMT_USD
        ws2.cell(row=row, column=7, value=net)
        ws2.cell(row=row, column=7).number_format = NUM_FMT_USD
        style_data_row(ws2, row, 7)
        row += 1
else:
    ws2.cell(row=row, column=1, value="No ROOT spot orders found in data")
    ws2.cell(row=row, column=1).font = Font(italic=True, color="FF0000")
    row += 1

auto_width(ws2, 7, row)

# ═══ Sheet 3: All Transfers ═══
ws3 = wb.create_sheet("All Transfers")
row = 1

headers = ["Date", "Account (digital_id)", "Coin", "Direction", "Amount", "Trans No", "Scene"]
for c, h in enumerate(headers, 1):
    ws3.cell(row=row, column=c, value=h)
style_header(ws3, row, 7)
row += 1

for r in sorted(t_data, key=lambda x: (x[3], x[4])):
    uid, member_id, vcoin_id, coin, trans_time, amount, direction, trans_no, scene = r
    ws3.cell(row=row, column=1, value=trans_time)
    ws3.cell(row=row, column=1).number_format = 'YYYY-MM-DD HH:MM:SS'
    ws3.cell(row=row, column=2, value=uid)
    ws3.cell(row=row, column=3, value=coin)
    ws3.cell(row=row, column=4, value=direction)
    ws3.cell(row=row, column=5, value=float(amount))
    ws3.cell(row=row, column=5).number_format = NUM_FMT
    ws3.cell(row=row, column=6, value=trans_no)
    ws3.cell(row=row, column=7, value=scene)
    style_data_row(ws3, row, 7)
    row += 1

auto_width(ws3, 7, row)

# ═══ Sheet 4: Transfer Summary by Coin ═══
ws4 = wb.create_sheet("Transfer Summary by Coin")
row = 1

headers = ["Coin", "Account", "Transfers IN", "Amount IN", "Transfers OUT", "Amount OUT", "Net Amount"]
for c, h in enumerate(headers, 1):
    ws4.cell(row=row, column=c, value=h)
style_header(ws4, row, 7)
row += 1

for uid in sorted(transfer_accounts.keys()):
    for coin in sorted(transfer_accounts[uid].keys()):
        d = transfer_accounts[uid][coin]
        net = d["IN"] - d["OUT"]
        ws4.cell(row=row, column=1, value=coin)
        ws4.cell(row=row, column=2, value=uid)
        ws4.cell(row=row, column=3, value=d["IN_count"])
        ws4.cell(row=row, column=4, value=d["IN"])
        ws4.cell(row=row, column=4).number_format = NUM_FMT
        ws4.cell(row=row, column=5, value=d["OUT_count"])
        ws4.cell(row=row, column=6, value=d["OUT"])
        ws4.cell(row=row, column=6).number_format = NUM_FMT
        ws4.cell(row=row, column=7, value=net)
        ws4.cell(row=row, column=7).number_format = NUM_FMT
        fill = None
        if coin == "ROOT":
            fill = WARN_FILL
        style_data_row(ws4, row, 7, fill=fill)
        row += 1

auto_width(ws4, 7, row)

# ═══ Sheet 5: Spot Trading by Symbol ═══
ws5 = wb.create_sheet("Spot Trading by Symbol")
row = 1

headers = ["Symbol", "Fills", "Buy Qty", "Buy USDT", "Sell Qty", "Sell USDT", "Net USDT (Sell-Buy)", "Fees USDT", "First Trade", "Last Trade", "Sources", "Liquidity"]
for c, h in enumerate(headers, 1):
    ws5.cell(row=row, column=c, value=h)
style_header(ws5, row, 12)
row += 1

grand_buy = 0
grand_sell = 0
grand_fees = 0
for sym in sorted(spot_by_symbol.keys()):
    d = spot_by_symbol[sym]
    net = d["sell_usdt"] - d["buy_usdt"]
    grand_buy += d["buy_usdt"]
    grand_sell += d["sell_usdt"]
    grand_fees += d["fees_usdt"]

    ws5.cell(row=row, column=1, value=sym)
    ws5.cell(row=row, column=2, value=d["fills"])
    ws5.cell(row=row, column=3, value=d["buy_qty"])
    ws5.cell(row=row, column=3).number_format = NUM_FMT
    ws5.cell(row=row, column=4, value=d["buy_usdt"])
    ws5.cell(row=row, column=4).number_format = NUM_FMT_USD
    ws5.cell(row=row, column=5, value=d["sell_qty"])
    ws5.cell(row=row, column=5).number_format = NUM_FMT
    ws5.cell(row=row, column=6, value=d["sell_usdt"])
    ws5.cell(row=row, column=6).number_format = NUM_FMT_USD
    ws5.cell(row=row, column=7, value=net)
    ws5.cell(row=row, column=7).number_format = NUM_FMT_USD
    ws5.cell(row=row, column=8, value=d["fees_usdt"])
    ws5.cell(row=row, column=8).number_format = NUM_FMT_USD
    ws5.cell(row=row, column=9, value=d["first_date"])
    ws5.cell(row=row, column=9).number_format = 'YYYY-MM-DD'
    ws5.cell(row=row, column=10, value=d["last_date"])
    ws5.cell(row=row, column=10).number_format = 'YYYY-MM-DD'
    ws5.cell(row=row, column=11, value=", ".join(sorted(str(s) for s in d["sources"] if s)))
    ws5.cell(row=row, column=12, value=", ".join(sorted(str(s) for s in d["liquidity"] if s)))

    fill = WARN_FILL if "ROOT" in sym else None
    style_data_row(ws5, row, 12, fill=fill)
    row += 1

# Grand total
ws5.cell(row=row, column=1, value="GRAND TOTAL")
ws5.cell(row=row, column=1).font = Font(bold=True)
ws5.cell(row=row, column=2, value=len(o_data))
ws5.cell(row=row, column=4, value=grand_buy)
ws5.cell(row=row, column=4).number_format = NUM_FMT_USD
ws5.cell(row=row, column=6, value=grand_sell)
ws5.cell(row=row, column=6).number_format = NUM_FMT_USD
ws5.cell(row=row, column=7, value=grand_sell - grand_buy)
ws5.cell(row=row, column=7).number_format = NUM_FMT_USD
ws5.cell(row=row, column=8, value=grand_fees)
ws5.cell(row=row, column=8).number_format = NUM_FMT_USD
for c in range(1, 13):
    ws5.cell(row=row, column=c).font = Font(bold=True)
style_data_row(ws5, row, 12, fill=SECTION_FILL)

auto_width(ws5, 12, row)

# ═══ Sheet 6: Monthly Breakdown ═══
ws6 = wb.create_sheet("Monthly Breakdown")
row = 1

monthly = defaultdict(lambda: {"buy_usdt": 0.0, "sell_usdt": 0.0, "fees_usdt": 0.0, "fills": 0, "symbols": set()})
for r in o_data:
    create_time = r[3]
    month_key = create_time.strftime("%Y-%m")
    usdt = float(r[9]) if r[9] else 0
    f_usdt = float(r[12]) if r[12] else 0
    side = r[4]
    monthly[month_key]["fills"] += 1
    monthly[month_key]["fees_usdt"] += f_usdt
    monthly[month_key]["symbols"].add(r[2])
    if side == "BUY":
        monthly[month_key]["buy_usdt"] += usdt
    else:
        monthly[month_key]["sell_usdt"] += usdt

headers = ["Month", "Fills", "Buy USDT", "Sell USDT", "Net USDT", "Fees USDT", "Symbols Traded"]
for c, h in enumerate(headers, 1):
    ws6.cell(row=row, column=c, value=h)
style_header(ws6, row, 7)
row += 1

for month in sorted(monthly.keys()):
    d = monthly[month]
    net = d["sell_usdt"] - d["buy_usdt"]
    ws6.cell(row=row, column=1, value=month)
    ws6.cell(row=row, column=2, value=d["fills"])
    ws6.cell(row=row, column=3, value=d["buy_usdt"])
    ws6.cell(row=row, column=3).number_format = NUM_FMT_USD
    ws6.cell(row=row, column=4, value=d["sell_usdt"])
    ws6.cell(row=row, column=4).number_format = NUM_FMT_USD
    ws6.cell(row=row, column=5, value=net)
    ws6.cell(row=row, column=5).number_format = NUM_FMT_USD
    ws6.cell(row=row, column=6, value=d["fees_usdt"])
    ws6.cell(row=row, column=6).number_format = NUM_FMT_USD
    ws6.cell(row=row, column=7, value=len(d["symbols"]))
    style_data_row(ws6, row, 7)
    row += 1

auto_width(ws6, 7, row)

# ═══ Save ═══
wb.save(OUTPUT_FILE)
print(f"\nAudit report saved: {OUTPUT_FILE}")
print("Sheets: Executive Summary | ROOT Activity Detail | All Transfers | Transfer Summary by Coin | Spot Trading by Symbol | Monthly Breakdown")
