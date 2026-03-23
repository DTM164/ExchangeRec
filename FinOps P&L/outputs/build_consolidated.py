"""
Build consolidated Monetization of Management Fees 2025 workbook.
- Tab 1: Fees_Per_Fund (BIBLE) with formulas -> All Support
- Tab 2: All Support (all months stacked vertically)
"""
import json
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill, numbers
from openpyxl.utils import get_column_letter

SRC = r"C:\Users\DanPeterson\Downloads\Monetization of Management Fees 2025.xlsx"
OUT = r"c:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\outputs\Monetization_of_Management_Fees_2025_Consolidated.xlsx"

# ── Load source workbook (values) ──
wb_src = load_workbook(SRC, data_only=True)

# ── Styles ──
title_font = Font(bold=True, size=14)
sect_font = Font(bold=True, size=12)
hdr_font = Font(bold=True, size=11)
note_font = Font(size=10)
red_font = Font(bold=True, color="CC0000")
gray_font = Font(italic=True, color="808080")
thin = Border(left=Side(style='thin'), right=Side(style='thin'),
              top=Side(style='thin'), bottom=Side(style='thin'))
blue_fill = PatternFill(start_color="DCE6F1", end_color="DCE6F1", fill_type="solid")
yellow_fill = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")
green_fill = PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid")
ltblue_fill = PatternFill(start_color="D6EAF8", end_color="D6EAF8", fill_type="solid")
money_fmt = '#,##0.00'
qty_fmt = '0.00000000'
pct_fmt = '0.00%'

def style_row_border(ws, row, cols):
    for c in range(1, cols + 1):
        ws.cell(row=row, column=c).border = thin

def style_hdr_row(ws, row, cols, fill=blue_fill):
    for c in range(1, cols + 1):
        cell = ws.cell(row=row, column=c)
        cell.font = hdr_font
        cell.fill = fill
        cell.border = thin
        cell.alignment = Alignment(horizontal='center', wrap_text=True)

# ── Create new workbook ──
wb = Workbook()

# ═══════════════════════════════════════════════════════════════════════
# TAB 2: All Support (create first so we can track row positions)
# ═══════════════════════════════════════════════════════════════════════
ws = wb.active
ws.title = "All Support"

r = 1  # current row
ws.merge_cells(f"A{r}:H{r}")
ws.cell(row=r, column=1, value="XCOF Fee Monetisation 2025 — Consolidated Trade Support").font = title_font
r += 2

# Track allocation row positions for Fees_Per_Fund linkage
# Key: (fpf_row) -> (support_tab_row_for_amount, support_tab_row_for_usd)
alloc_map = {}  # fpf_row -> (alloc_row_in_support, col_for_amount, col_for_usd)

# ═══════════════════════════════════════════════════════════════════════
# Helper: copy a block from source tab to consolidated tab
# Returns dict of source_row -> dest_row mapping
# ═══════════════════════════════════════════════════════════════════════
def copy_block(src_ws, src_start, src_end, dest_ws, dest_start, max_col=None):
    """Copy rows from source worksheet to dest, returns row mapping."""
    mc = max_col or src_ws.max_column
    mapping = {}
    for sr in range(src_start, src_end + 1):
        dr = dest_start + (sr - src_start)
        mapping[sr] = dr
        for c in range(1, mc + 1):
            sv = src_ws.cell(row=sr, column=c).value
            if sv is not None:
                dest_ws.cell(row=dr, column=c, value=sv)
    return mapping

# ── Helper: write a section separator ──
def write_separator(ws, row, title, fill=blue_fill):
    ws.merge_cells(f"A{row}:H{row}")
    c = ws.cell(row=row, column=1, value=title)
    c.font = Font(bold=True, size=13, color="FFFFFF")
    c.fill = PatternFill(start_color="2F5496", end_color="2F5496", fill_type="solid")
    c.alignment = Alignment(horizontal='center')
    for col in range(1, 9):
        ws.cell(row=row, column=col).fill = PatternFill(start_color="2F5496", end_color="2F5496", fill_type="solid")
        ws.cell(row=row, column=col).border = thin
    return row + 1

# ══════════════════════════════════════════════
# PROCESS EACH MONTHLY SECTION
# ══════════════════════════════════════════════

# We'll read from source tabs (evaluated values) and write to consolidated.
# For each section we track:
# - summary_rows: {asset: row} for trade summary
# - trade_ranges: {asset: (start_row, end_row)} for trade detail
# - alloc_items: list of (fpf_row, alloc_dest_row) for linking

# ─── Fees_Per_Fund data (BIBLE) ───
fpf_src = wb_src["Fees_Per_Fund"]
fpf_data = []
for row_idx in range(1, fpf_src.max_row + 1):
    row_vals = []
    for c in range(1, fpf_src.max_column + 1):
        row_vals.append(fpf_src.cell(row=row_idx, column=c).value)
    fpf_data.append(row_vals)


# ══════════════════════════════════════════════════
# MONTH-BY-MONTH PROCESSING
# We process each source tab and write to consolidated
# ══════════════════════════════════════════════════

# For each month, we need to know:
# 1. Which FPF rows it feeds
# 2. Where the allocation columns are (amount + USD received)

def process_janfeb():
    """Jan-Feb combined section."""
    global r
    src = wb_src["Jan - Support"]
    
    r = write_separator(ws, r, "JANUARY & FEBRUARY 2025")
    r += 1
    
    # Copy entire source tab content (cols A-H for main content)
    # Rows 1-56
    block_start = r
    for sr in range(1, src.max_row + 1):
        has_content = any(src.cell(row=sr, column=c).value is not None for c in range(1, 9))
        if not has_content:
            # Write blank row
            r += 1
            continue
        for c in range(1, 9):
            v = src.cell(row=sr, column=c).value
            if v is not None:
                cell = ws.cell(row=r, column=c, value=v)
                # Format numbers
                if isinstance(v, float):
                    if abs(v) > 1000:
                        cell.number_format = money_fmt
                    elif abs(v) < 1 and v != 0:
                        cell.number_format = qty_fmt
                    elif 0 < abs(v) <= 1:
                        cell.number_format = pct_fmt if abs(v) < 2 else money_fmt
                style_row_border(ws, r, 8)
        r += 1
    
    # Now map the allocation rows (cols L-Q in source -> right side in consolidated)
    # Jan allocation: source rows 29-34 (cols L-Q = 12-17)
    # Feb allocation: source rows 35-40 (cols L-Q = 12-17)
    # FPF rows 2-7 = Jan, 8-13 = Feb
    
    # We need to write the allocation table on the RIGHT side (cols J-O)
    alloc_start = block_start  # We'll find the actual allocation rows
    
    # Find allocation rows by scanning source cols 12-17
    for sr in range(1, src.max_row + 1):
        dest_r = block_start + sr - 1
        for c in range(12, 18):
            v = src.cell(row=sr, column=c).value
            if v is not None:
                ws.cell(row=dest_r, column=c - 2, value=v)  # cols J-O (10-15)
                if isinstance(v, float):
                    if abs(v) > 100:
                        ws.cell(row=dest_r, column=c - 2).number_format = money_fmt
                    elif abs(v) < 10:
                        ws.cell(row=dest_r, column=c - 2).number_format = qty_fmt
    
    # Map FPF rows to dest allocation rows
    # Source rows 29-34 map to FPF rows 2-7 (Jan)
    # Source rows 35-40 map to FPF rows 8-13 (Feb)
    for fpf_r, src_r in [(2,29),(3,30),(4,31),(5,32),(6,33),(7,34),
                          (8,35),(9,36),(10,37),(11,38),(12,39),(13,40)]:
        dest_r = block_start + src_r - 1
        alloc_map[fpf_r] = (dest_r, 14, 15)  # cols N=14 (Amount), O=15 (USD Received)
    
    r += 1


def process_march():
    """March section."""
    global r
    src = wb_src["March - Support"]
    
    r = write_separator(ws, r, "MARCH 2025")
    r += 1
    
    block_start = r
    for sr in range(1, src.max_row + 1):
        has_content = any(src.cell(row=sr, column=c).value is not None for c in range(1, 9))
        if not has_content:
            r += 1
            continue
        for c in range(1, 9):
            v = src.cell(row=sr, column=c).value
            if v is not None:
                cell = ws.cell(row=r, column=c, value=v)
                if isinstance(v, float):
                    if abs(v) > 1000:
                        cell.number_format = money_fmt
                    elif abs(v) < 1 and v != 0:
                        cell.number_format = qty_fmt
                style_row_border(ws, r, 8)
        r += 1
    
    # Right-side allocation (cols K-P in source = 11-16)
    for sr in range(1, src.max_row + 1):
        dest_r = block_start + sr - 1
        for c in range(11, 17):
            v = src.cell(row=sr, column=c).value
            if v is not None:
                ws.cell(row=dest_r, column=c - 1, value=v)  # cols J-O (10-15)
                if isinstance(v, float):
                    if abs(v) > 100:
                        ws.cell(row=dest_r, column=c - 1).number_format = money_fmt
                    elif abs(v) < 10:
                        ws.cell(row=dest_r, column=c - 1).number_format = qty_fmt
    
    # FPF rows 14-24 = March (source rows 6-16 in right-side)
    for fpf_r, src_r in [(14,6),(15,7),(16,8),(17,9),(18,10),(19,11),
                          (20,12),(21,13),(22,14),(23,15),(24,16)]:
        dest_r = block_start + src_r - 1
        alloc_map[fpf_r] = (dest_r, 14, 15)  # cols N=14 (Amount), O=15 (USD)
    
    r += 1


def process_april():
    """April section."""
    global r
    src = wb_src["April - Support"]
    
    r = write_separator(ws, r, "APRIL 2025")
    r += 1
    
    block_start = r
    for sr in range(1, src.max_row + 1):
        has_content = any(src.cell(row=sr, column=c).value is not None for c in range(1, 9))
        if not has_content:
            r += 1
            continue
        for c in range(1, 9):
            v = src.cell(row=sr, column=c).value
            if v is not None:
                cell = ws.cell(row=r, column=c, value=v)
                if isinstance(v, float):
                    if abs(v) > 1000:
                        cell.number_format = money_fmt
                    elif abs(v) < 1 and v != 0:
                        cell.number_format = qty_fmt
                style_row_border(ws, r, 8)
        r += 1
    
    # Right-side allocation (cols O-P in source = 15-16)
    # April: source rows 17-23, cols O-P
    for sr in range(1, src.max_row + 1):
        dest_r = block_start + sr - 1
        for c in range(10, 17):  # cols J-P in source
            v = src.cell(row=sr, column=c).value
            if v is not None:
                ws.cell(row=dest_r, column=c, value=v)
                if isinstance(v, float):
                    if abs(v) > 100:
                        ws.cell(row=dest_r, column=c).number_format = money_fmt
                    elif abs(v) < 10:
                        ws.cell(row=dest_r, column=c).number_format = qty_fmt
    
    # FPF rows 25-31 = April (source allocation rows 17-23 in right-side cols O,P)
    for fpf_r, src_r in [(25,17),(26,18),(27,19),(28,20),(29,21),(30,22),(31,23)]:
        dest_r = block_start + src_r - 1
        alloc_map[fpf_r] = (dest_r, 15, 16)  # O=15 (Amount), P=16 (USD)
    
    r += 1


def process_mayjune():
    """May-June section."""
    global r
    src = wb_src["May - June Support"]
    
    r = write_separator(ws, r, "MAY & JUNE 2025")
    r += 1
    
    block_start = r
    
    # This tab has Fireblocks transfers (rows 2-9), then allocation (rows 25-40),
    # then trade summaries and details (rows 43-216)
    # Copy all rows
    for sr in range(1, src.max_row + 1):
        has_content = any(src.cell(row=sr, column=c).value is not None for c in range(1, 14))
        if not has_content:
            r += 1
            continue
        for c in range(1, 14):
            v = src.cell(row=sr, column=c).value
            if v is not None:
                cell = ws.cell(row=r, column=c, value=v)
                if isinstance(v, float):
                    if abs(v) > 1000:
                        cell.number_format = money_fmt
                    elif abs(v) < 1 and v != 0:
                        cell.number_format = qty_fmt
                style_row_border(ws, r, 13)
        r += 1
    
    # FPF rows 32-46 = May/June
    # May-June allocation is in cols F-G (6-7), source rows 26-40
    # But in the consolidated we shifted cols - data is already in correct columns
    for fpf_r, src_r in [(32,26),(33,27),(34,28),(35,29),(36,30),(37,31),(38,32),
                          (39,33),(40,34),(41,35),(42,36),(43,37),(44,38),
                          (45,39),(46,40)]:
        dest_r = block_start + src_r - 1
        alloc_map[fpf_r] = (dest_r, 6, 7)  # F=6 (Amount), G=7 (USD)
    
    r += 1


def process_july():
    """July section."""
    global r
    src = wb_src["July Trade Support"]
    
    r = write_separator(ws, r, "JULY 2025")
    r += 1
    
    block_start = r
    for sr in range(1, src.max_row + 1):
        has_content = any(src.cell(row=sr, column=c).value is not None for c in range(1, 19))
        if not has_content:
            r += 1
            continue
        for c in range(1, 19):
            v = src.cell(row=sr, column=c).value
            if v is not None:
                cell = ws.cell(row=r, column=c, value=v)
                if isinstance(v, float):
                    if abs(v) > 1000:
                        cell.number_format = money_fmt
                    elif abs(v) < 1 and v != 0:
                        cell.number_format = qty_fmt
                style_row_border(ws, r, 18)
        r += 1
    
    # FPF rows 47-52 = July
    # July allocation cols Q-R (17-18), source rows 5-10
    for fpf_r, src_r in [(47,5),(48,6),(49,7),(50,8),(51,9),(52,10)]:
        dest_r = block_start + src_r - 1
        alloc_map[fpf_r] = (dest_r, 17, 18)  # Q=17 (Amount), R=18 (USD)
    
    r += 1


def process_augnov():
    """August-November section."""
    global r
    src = wb_src["August - November"]
    
    r = write_separator(ws, r, "AUGUST – NOVEMBER 2025")
    r += 1
    
    block_start = r
    for sr in range(1, src.max_row + 1):
        has_content = any(src.cell(row=sr, column=c).value is not None for c in range(1, 19))
        if not has_content:
            r += 1
            continue
        for c in range(1, 19):
            v = src.cell(row=sr, column=c).value
            if v is not None:
                cell = ws.cell(row=r, column=c, value=v)
                if isinstance(v, float):
                    if abs(v) > 1000:
                        cell.number_format = money_fmt
                    elif abs(v) < 1 and v != 0:
                        cell.number_format = qty_fmt
                style_row_border(ws, r, 18)
        r += 1
    
    # FPF rows 53-82 = Aug-Nov
    # Aug-Nov allocation cols N-O (14-15), source rows 46-75
    for fpf_r, src_r in zip(range(53, 83), range(46, 76)):
        dest_r = block_start + src_r - 1
        alloc_map[fpf_r] = (dest_r, 14, 15)  # N=14 (Amount), O=15 (USD)
    
    r += 1


def process_december():
    """December section."""
    global r
    src = wb_src["December Support"]
    
    r = write_separator(ws, r, "DECEMBER 2025")
    r += 1
    
    block_start = r
    for sr in range(1, src.max_row + 1):
        has_content = any(src.cell(row=sr, column=c).value is not None for c in range(1, 22))
        if not has_content:
            r += 1
            continue
        for c in range(1, 22):
            v = src.cell(row=sr, column=c).value
            if v is not None:
                cell = ws.cell(row=r, column=c, value=v)
                if isinstance(v, float):
                    if abs(v) > 1000:
                        cell.number_format = money_fmt
                    elif abs(v) < 1 and v != 0:
                        cell.number_format = qty_fmt
                style_row_border(ws, r, 21)
        r += 1
    
    # FPF rows 83-90 = December
    # Dec allocation cols P-Q (16-17), source rows 21-28
    for fpf_r, src_r in [(83,21),(84,22),(85,23),(86,24),(87,25),(88,26),(89,27),(90,28)]:
        dest_r = block_start + src_r - 1
        alloc_map[fpf_r] = (dest_r, 16, 17)  # P=16 (Amount), Q=17 (USD)
    
    r += 1


# ── Process all months ──
process_janfeb()
process_march()
process_april()
process_mayjune()
process_july()
process_augnov()
process_december()

print(f"All Support tab: {r} rows written")
print(f"Allocation mappings: {len(alloc_map)} FPF rows mapped")

# ── Set column widths for All Support ──
col_widths = {1: 35, 2: 14, 3: 14, 4: 14, 5: 18, 6: 18, 7: 18, 8: 18,
              9: 4, 10: 12, 11: 14, 12: 14, 13: 14, 14: 18, 15: 22,
              16: 18, 17: 22, 18: 18}
for c, w in col_widths.items():
    ws.column_dimensions[get_column_letter(c)].width = w


# ═══════════════════════════════════════════════════════════════════════
# TAB 1: Fees_Per_Fund (BIBLE) with formulas -> All Support
# ═══════════════════════════════════════════════════════════════════════
ws_fpf = wb.create_sheet("Fees_Per_Fund", 0)  # Insert as first tab

# Headers
hdrs = ["Month", "Fee Type", "Fund", "Currency", "Amount (Token Units)", "USD Received (Allocated)", "Fee Source Path"]
for i, h in enumerate(hdrs, 1):
    ws_fpf.cell(row=1, column=i, value=h)
style_hdr_row(ws_fpf, 1, 7)

# Data rows
for fpf_r in range(2, len(fpf_data) + 1):
    row_data = fpf_data[fpf_r - 1]
    if not any(v is not None for v in row_data):
        continue
    
    # Cols A-D: hardcoded values (Month, Fee Type, Fund, Currency)
    for c in range(1, 5):
        v = row_data[c - 1]
        if v is not None:
            ws_fpf.cell(row=fpf_r, column=c, value=v)
    
    # Col E (Amount) and Col F (USD Received): formula -> All Support if mapped
    if fpf_r in alloc_map:
        dest_r, amt_col, usd_col = alloc_map[fpf_r]
        amt_ref = f"='All Support'!{get_column_letter(amt_col)}{dest_r}"
        usd_val = row_data[5] if len(row_data) > 5 else None
        
        # Amount (Token Units) - formula
        ws_fpf.cell(row=fpf_r, column=5, value=amt_ref)
        ws_fpf.cell(row=fpf_r, column=5).number_format = qty_fmt
        
        # USD Received - formula or hardcoded for NOT SENT
        if usd_val == "NOT SENT":
            ws_fpf.cell(row=fpf_r, column=6, value="NOT SENT")
            ws_fpf.cell(row=fpf_r, column=6).font = red_font
        elif isinstance(usd_val, str) and "MISSING" in str(usd_val):
            ws_fpf.cell(row=fpf_r, column=6, value=usd_val)
            ws_fpf.cell(row=fpf_r, column=6).font = red_font
        else:
            usd_ref = f"='All Support'!{get_column_letter(usd_col)}{dest_r}"
            ws_fpf.cell(row=fpf_r, column=6, value=usd_ref)
            ws_fpf.cell(row=fpf_r, column=6).number_format = money_fmt
    else:
        # Fallback: hardcoded from BIBLE
        for c in [5, 6]:
            v = row_data[c - 1] if len(row_data) > c - 1 else None
            if v is not None:
                cell = ws_fpf.cell(row=fpf_r, column=c, value=v)
                if isinstance(v, float):
                    cell.number_format = money_fmt if abs(v) > 10 else qty_fmt
                elif v == "NOT SENT":
                    cell.font = red_font
    
    # Col G: Fee Source Path
    if len(row_data) > 6 and row_data[6] is not None:
        ws_fpf.cell(row=fpf_r, column=7, value=row_data[6])
        ws_fpf.cell(row=fpf_r, column=7).font = Font(size=9, color="666666")
    
    style_row_border(ws_fpf, fpf_r, 7)

# Format Fees_Per_Fund columns
fpf_widths = {1: 12, 2: 14, 3: 20, 4: 10, 5: 22, 6: 26, 7: 60}
for c, w in fpf_widths.items():
    ws_fpf.column_dimensions[get_column_letter(c)].width = w

# Freeze panes
ws_fpf.freeze_panes = "A2"

# ── Save ──
wb.save(OUT)
print(f"\nSaved to: {OUT}")
print(f"Fees_Per_Fund: {len(fpf_data)} rows")
print(f"All Support: {r} rows total")
print(f"Allocation links: {len(alloc_map)} formulas connecting FPF -> All Support")

# Verify key mappings
print("\nSample allocation mappings (FPF row -> Support row):")
for fpf_r in [2, 14, 25, 32, 47, 53, 83]:
    if fpf_r in alloc_map:
        dr, ac, uc = alloc_map[fpf_r]
        month = fpf_data[fpf_r - 1][0]
        fund = fpf_data[fpf_r - 1][2]
        print(f"  FPF R{fpf_r} ({month} {fund}) -> Support R{dr}, cols {get_column_letter(ac)}/{get_column_letter(uc)}")
