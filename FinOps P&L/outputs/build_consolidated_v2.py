"""
Build consolidated Monetization of Management Fees 2025 workbook (V2).
- Tab 1: Fees_Per_Fund (BIBLE) with formulas -> All Support
- Tabs 2-7: Fireblocks / RawTrade tabs (copied from source)
- Tab 8: All Support (all months stacked, formulas preserved, color-coded)
"""
import re
from copy import copy
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill, numbers
from openpyxl.utils import get_column_letter

SRC = r"C:\Users\DanPeterson\Downloads\Monetization of Management Fees 2025.xlsx"
OUT = r"c:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\outputs\Monetization_of_Management_Fees_2025_Consolidated_v2.xlsx"
BASE = r"c:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\outputs"

MONTHLY_FILES = {
    'JanFeb':  f"{BASE}\\JanFeb_Fees_Binance_Trade_Support.xlsx",
    'March':   f"{BASE}\\March_Fees_Binance_Trade_Support.xlsx",
    'April':   f"{BASE}\\April_Fees_Binance_Trade_Support.xlsx",
    'MayJune': f"{BASE}\\MayJune_Fees_Binance_Trade_Support.xlsx",
    'July':    f"{BASE}\\July_Fees_Binance_Trade_Support.xlsx",
    'AugNov':  f"{BASE}\\AugNov_Fees_Binance_Trade_Support.xlsx",
    'Dec':     f"{BASE}\\Dec_Fees_Binance_Trade_Support.xlsx",
}

# ═══════════════════════════════════════════════════════════════
# STYLES
# ═══════════════════════════════════════════════════════════════
thin = Border(left=Side('thin'), right=Side('thin'),
              top=Side('thin'), bottom=Side('thin'))
money_fmt = '#,##0.00'
qty_fmt = '0.00000000'

MONTH_BANNER_COLORS = {
    'JanFeb':  '2F5496',
    'March':   '1F6B5B',
    'April':   '4472C4',
    'MayJune': '548235',
    'July':    'BF8F00',
    'AugNov':  '7030A0',
    'Dec':     'C00000',
}

MONTH_HDR_COLORS = {
    'JanFeb':  ('DCE6F1', None),      # light blue bg, dark text
    'March':   ('DCE6F1', None),
    'April':   ('4472C4', 'FFFFFF'),   # dark blue bg, white text
    'MayJune': ('4472C4', 'FFFFFF'),
    'July':    ('4472C4', 'FFFFFF'),
    'AugNov':  ('DCE6F1', None),
    'Dec':     ('DCE6F1', None),
}

# ═══════════════════════════════════════════════════════════════
# HELPERS
# ═══════════════════════════════════════════════════════════════
ROW_REF = re.compile(r'(\$?)([A-Z]{1,3})(\$?)(\d+)')

def translate_formula(formula, offset, remove_sheet=None):
    """Shift non-absolute row references in formula by offset."""
    if not isinstance(formula, str) or not formula.startswith('='):
        return formula
    result = formula
    if remove_sheet:
        result = result.replace(f"{remove_sheet}!", "")
    def _shift(m):
        dollar_col = m.group(1)
        col = m.group(2)
        dollar_row = m.group(3)
        row = int(m.group(4))
        if dollar_row == '$':
            return m.group(0)
        return f"{dollar_col}{col}{dollar_row}{row + offset}"
    return ROW_REF.sub(_shift, result)


def copy_cell_style(src_cell, dst_cell):
    """Copy formatting from src to dst cell."""
    if src_cell.font:
        dst_cell.font = copy(src_cell.font)
    if src_cell.fill and src_cell.fill.fgColor and src_cell.fill.fgColor.rgb != '00000000':
        dst_cell.fill = copy(src_cell.fill)
    if src_cell.alignment:
        dst_cell.alignment = copy(src_cell.alignment)
    if src_cell.number_format:
        dst_cell.number_format = src_cell.number_format
    if src_cell.border:
        dst_cell.border = copy(src_cell.border)


def auto_number_format(cell, value):
    """Apply appropriate number format to numeric values."""
    if not isinstance(value, (int, float)):
        return
    av = abs(value)
    if av == 0:
        cell.number_format = money_fmt
    elif av > 100:
        cell.number_format = money_fmt
    elif av < 1:
        cell.number_format = qty_fmt
    else:
        cell.number_format = money_fmt


def write_banner(ws, row, title, color, max_col=18):
    """Write a month section banner."""
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=max_col)
    cell = ws.cell(row=row, column=1, value=title)
    cell.font = Font(bold=True, size=13, color="FFFFFF")
    fill = PatternFill(start_color=color, end_color=color, fill_type="solid")
    cell.fill = fill
    cell.alignment = Alignment(horizontal='center')
    for c in range(1, max_col + 1):
        ws.cell(row=row, column=c).fill = fill
        ws.cell(row=row, column=c).border = thin
    return row + 1


# ═══════════════════════════════════════════════════════════════
# LOAD WORKBOOKS
# ═══════════════════════════════════════════════════════════════
print("Loading source workbook...")
wb_src_val = load_workbook(SRC, data_only=True)
wb_src_fml = load_workbook(SRC, data_only=False)

print("Loading individual monthly outputs...")
monthly_wb = {}
monthly_wb_val = {}
for key, path in MONTHLY_FILES.items():
    monthly_wb[key] = load_workbook(path, data_only=False)
    monthly_wb_val[key] = load_workbook(path, data_only=True)
    print(f"  {key}: {[s for s in monthly_wb[key].sheetnames]}")

# FPF BIBLE data
fpf_src = wb_src_val["Fees_Per_Fund"]
fpf_data = []
for row_idx in range(1, fpf_src.max_row + 1):
    fpf_data.append([fpf_src.cell(row=row_idx, column=c).value
                      for c in range(1, fpf_src.max_column + 1)])

# ═══════════════════════════════════════════════════════════════
# CREATE NEW WORKBOOK
# ═══════════════════════════════════════════════════════════════
wb = Workbook()
ws = wb.active
ws.title = "All Support"

r = 1  # current row on All Support
ws.merge_cells("A1:R1")
ws.cell(row=1, column=1,
        value="XCOF Fee Monetisation 2025 \u2014 Consolidated Trade Support").font = Font(bold=True, size=14)
r = 3

alloc_map = {}  # fpf_row -> (support_row, amount_col, usd_col)


# ═══════════════════════════════════════════════════════════════
# COPY INDIVIDUAL OUTPUT SECTION
# ═══════════════════════════════════════════════════════════════
def copy_individual_section(month_key, sheet_name, max_col_override=None):
    """Copy an individual output sheet to All Support, translating formulas.
    Returns (block_start_row, block_end_row, offset).
    """
    global r
    wb_fml = monthly_wb[month_key]
    wb_val = monthly_wb_val[month_key]
    ws_fml = wb_fml[sheet_name]
    ws_val = wb_val[sheet_name]
    mc = max_col_override or ws_fml.max_column

    block_start = r
    offset = block_start - 1  # row 1 in individual → block_start in consolidated

    for sr in range(1, ws_fml.max_row + 1):
        dr = block_start + sr - 1
        for c in range(1, mc + 1):
            fml_val = ws_fml.cell(row=sr, column=c).value
            eval_val = ws_val.cell(row=sr, column=c).value
            src_cell = ws_fml.cell(row=sr, column=c)

            if isinstance(fml_val, str) and fml_val.startswith('='):
                translated = translate_formula(fml_val, offset)
                ws.cell(row=dr, column=c, value=translated)
            elif eval_val is not None:
                ws.cell(row=dr, column=c, value=eval_val)
                auto_number_format(ws.cell(row=dr, column=c), eval_val)
            elif fml_val is not None:
                ws.cell(row=dr, column=c, value=fml_val)

            copy_cell_style(src_cell, ws.cell(row=dr, column=c))

        r = dr + 1

    return block_start, r - 1, offset


def copy_source_allocation(src_tab_name, alloc_rows, alloc_cols, block_start, dest_cols_start):
    """Copy source tab allocation table to right side of All Support."""
    ws_fml = wb_src_fml[src_tab_name]
    ws_val = wb_src_val[src_tab_name]
    offset = block_start - 1

    for sr in alloc_rows:
        dr = block_start + sr - 1
        for i, sc in enumerate(alloc_cols):
            dc = dest_cols_start + i
            fml_val = ws_fml.cell(row=sr, column=sc).value
            eval_val = ws_val.cell(row=sr, column=sc).value

            if isinstance(fml_val, str) and fml_val.startswith('='):
                translated = translate_formula(fml_val, offset)
                ws.cell(row=dr, column=dc, value=translated)
            elif eval_val is not None:
                ws.cell(row=dr, column=dc, value=eval_val)
                auto_number_format(ws.cell(row=dr, column=dc), eval_val)
            elif fml_val is not None:
                ws.cell(row=dr, column=dc, value=fml_val)

            if fml_val == "NOT SENT":
                ws.cell(row=dr, column=dc).font = Font(bold=True, color="CC0000")


# ═══════════════════════════════════════════════════════════════
# PROCESS EACH MONTH
# ═══════════════════════════════════════════════════════════════

# ─── JAN-FEB ───────────────────────────────────────────────────
print("\nProcessing JanFeb...")
r = write_banner(ws, r, "JANUARY & FEBRUARY 2025", MONTH_BANNER_COLORS['JanFeb'])
r += 1
block_start, block_end, offset = copy_individual_section('JanFeb', 'Jan-Feb Fees Support')

copy_source_allocation('Jan - Support',
                       range(29, 41), range(12, 18),
                       block_start, dest_cols_start=12)

for fpf_r, src_r in [(2,29),(3,30),(4,31),(5,32),(6,33),(7,34),
                      (8,35),(9,36),(10,37),(11,38),(12,39),(13,40)]:
    dr = block_start + src_r - 1
    alloc_map[fpf_r] = (dr, 16, 17)  # P=16 (Amount), Q=17 (USD)

r += 2
print(f"  JanFeb: rows {block_start}-{block_end}, offset={offset}")

# ─── MARCH ─────────────────────────────────────────────────────
print("Processing March...")
r = write_banner(ws, r, "MARCH 2025", MONTH_BANNER_COLORS['March'])
r += 1
block_start, block_end, offset = copy_individual_section('March', 'March Fees Support')

copy_source_allocation('March - Support',
                       range(6, 17), range(11, 17),
                       block_start, dest_cols_start=11)

for fpf_r, src_r in [(14,6),(15,7),(16,8),(17,9),(18,10),(19,11),
                      (20,12),(21,13),(22,14),(23,15),(24,16)]:
    dr = block_start + src_r - 1
    alloc_map[fpf_r] = (dr, 15, 16)  # O=15 (Amount), P=16 (USD)

r += 2
print(f"  March: rows {block_start}-{block_end}, offset={offset}")

# ─── APRIL ─────────────────────────────────────────────────────
print("Processing April...")
r = write_banner(ws, r, "APRIL 2025", MONTH_BANNER_COLORS['April'])
r += 1
block_start, block_end, offset = copy_individual_section('April', 'April Fees Support')

copy_source_allocation('April - Support',
                       range(17, 24), range(10, 17),
                       block_start, dest_cols_start=10)

for fpf_r, src_r in [(25,17),(26,18),(27,19),(28,20),(29,21),(30,22),(31,23)]:
    dr = block_start + src_r - 1
    alloc_map[fpf_r] = (dr, 15, 16)  # O=15 (Amount), P=16 (USD)

r += 2
print(f"  April: rows {block_start}-{block_end}, offset={offset}")

# ─── MAY-JUNE ──────────────────────────────────────────────────
print("Processing MayJune...")
r = write_banner(ws, r, "MAY & JUNE 2025", MONTH_BANNER_COLORS['MayJune'])
r += 1
block_start, block_end, offset = copy_individual_section('MayJune', 'May-June Fees Support')

# MayJune: Source allocation is inline (cols A-H, rows 26-40)
# The individual output already contains this data. We need to find where the
# per-fund allocation values are. In the source, allocation is at rows 26-40 cols B-H.
# The individual output has this same data (same row count won't match exactly).
# Use source tab allocation for FPF linkage, placing in dedicated right-side columns.
src_ws_val = wb_src_val["May - June Support"]
src_ws_fml = wb_src_fml["May - June Support"]

# Source allocation rows 26-40, cols A-H = 1-8
# Place at cols 15-22 (right side) in consolidated
alloc_dest_col = 15
for sr in range(26, 41):
    dr = block_start + sr - 1  # source row position in individual output differs!
    # For MayJune, source has 216 rows, individual has 174.
    # Source rows 26-40 = allocation. We need to place these at specific rows.
    # Since the individual output's allocation is at rows 20-30 (approx), and
    # the source's allocation is at rows 26-40, we can't directly overlay.
    # Instead, place the allocation at a FIXED position in consolidated.
    pass

# MayJune: Different approach - the individual output already has the allocation
# formulas built in (rows 21-30 with formulas like =D21/B6).
# For FPF linkage, we use the source allocation values directly.
# Place source allocation at dedicated right-side columns.
alloc_dest_col = 15
alloc_header_r = block_start + 18  # ~row 19 in individual = notes/alloc area
for i, sr in enumerate(range(26, 41)):
    dr = alloc_header_r + i
    for j, sc in enumerate(range(2, 9)):
        dc = alloc_dest_col + j
        fml_val = src_ws_fml.cell(row=sr, column=sc).value
        eval_val = src_ws_val.cell(row=sr, column=sc).value
        if eval_val is not None:
            ws.cell(row=dr, column=dc, value=eval_val)
            auto_number_format(ws.cell(row=dr, column=dc), eval_val)
        elif fml_val is not None:
            ws.cell(row=dr, column=dc, value=fml_val)
        if fml_val == "NOT SENT":
            ws.cell(row=dr, column=dc).font = Font(bold=True, color="CC0000")

# FPF mapping: FPF rows 32-46
for fpf_i, fpf_r in enumerate(range(32, 47)):
    dr = alloc_header_r + fpf_i
    alloc_map[fpf_r] = (dr, alloc_dest_col + 4, alloc_dest_col + 5)  # F(Amount), G(USD)

r += 2
print(f"  MayJune: rows {block_start}-{block_end}, offset={offset}")

# ─── JULY ──────────────────────────────────────────────────────
print("Processing July...")
r = write_banner(ws, r, "JULY 2025", MONTH_BANNER_COLORS['July'])
r += 1

# July has 2 sheets: Summary (8 rows) and Support (40 rows of trades)
# We'll put Summary first, then the trade detail.
# Summary formulas reference Support! sheet - translate to same-sheet refs.
wb_july_fml = monthly_wb['July']
wb_july_val = monthly_wb_val['July']

summary_ws_fml = wb_july_fml['Summary']
summary_ws_val = wb_july_val['Summary']
support_ws_fml = wb_july_fml['Support']
support_ws_val = wb_july_val['Support']

july_block_start = r
summary_rows = summary_ws_fml.max_row  # 8
support_rows = support_ws_fml.max_row  # 40

# The Summary sheet's formulas reference Support!C2:C40 etc.
# In consolidated, Support data will start after Summary + 2 blank rows.
support_start_in_consol = july_block_start + summary_rows + 2
# Support row 1 (header) → support_start_in_consol
# Support row 2 → support_start_in_consol + 1
# So offset for Support refs: support_start_in_consol - 1

# Summary: translate formulas removing "Support!" and adjusting row refs
summary_offset = july_block_start - 1
support_ref_offset = support_start_in_consol - 1

for sr in range(1, summary_rows + 1):
    dr = july_block_start + sr - 1
    mc = summary_ws_fml.max_column
    for c in range(1, mc + 1):
        fml_val = summary_ws_fml.cell(row=sr, column=c).value
        eval_val = summary_ws_val.cell(row=sr, column=c).value
        src_cell = summary_ws_fml.cell(row=sr, column=c)

        if isinstance(fml_val, str) and fml_val.startswith('='):
            if 'Support!' in fml_val:
                translated = translate_formula(fml_val, support_ref_offset, remove_sheet='Support')
            else:
                translated = translate_formula(fml_val, summary_offset)
            ws.cell(row=dr, column=c, value=translated)
        elif eval_val is not None:
            ws.cell(row=dr, column=c, value=eval_val)
            auto_number_format(ws.cell(row=dr, column=c), eval_val)
        elif fml_val is not None:
            ws.cell(row=dr, column=c, value=fml_val)

        copy_cell_style(src_cell, ws.cell(row=dr, column=c))

r = july_block_start + summary_rows + 1

# Blank row + Support header
ws.cell(row=r, column=1, value="TRADE DETAILS").font = Font(bold=True, size=11)
r += 1

# Support data (trade details)
support_block_start = r
support_offset = support_block_start - 1

for sr in range(1, support_rows + 1):
    dr = support_block_start + sr - 1
    mc = support_ws_fml.max_column
    for c in range(1, mc + 1):
        fml_val = support_ws_fml.cell(row=sr, column=c).value
        eval_val = support_ws_val.cell(row=sr, column=c).value
        src_cell = support_ws_fml.cell(row=sr, column=c)

        if isinstance(fml_val, str) and fml_val.startswith('='):
            translated = translate_formula(fml_val, support_offset)
            ws.cell(row=dr, column=c, value=translated)
        elif eval_val is not None:
            ws.cell(row=dr, column=c, value=eval_val)
            auto_number_format(ws.cell(row=dr, column=c), eval_val)
        elif fml_val is not None:
            ws.cell(row=dr, column=c, value=fml_val)

        copy_cell_style(src_cell, ws.cell(row=dr, column=c))

    r = dr + 1

# Verify Summary formulas point to correct Support range
# Support row 1 (header) is at support_block_start
# Support row 2 (first data) is at support_block_start + 1
# In Summary, "Support!C2:C40" should become "C{support_block_start+1}:C{support_block_start+39}"
print(f"  July Summary formulas now reference Support data at rows {support_block_start+1}-{support_block_start+39}")

# July source allocation (cols M-R = 13-18, rows 5-10)
# NOTE: BIBLE rows 12-13 have intermediate allocation-split calculations
# (H12=G5*(Q6/B5), H13=G5*(1-Q6/B5)) that don't exist in the consolidated.
# For allocation formulas referencing those rows, we reconstruct the calculation
# using consolidated cell positions.
src_july = wb_src_fml["July Trade Support"]
src_july_v = wb_src_val["July Trade Support"]
july_alloc_dest_col = 14  # right side
btc_summary_row = july_block_start + 4  # BIBLE R5 (BTC) -> consolidated position

for sr in range(5, 11):
    dr = july_block_start + sr - 1  # Same row mapping as summary
    for j, sc in enumerate(range(13, 19)):
        dc = july_alloc_dest_col + j
        fml_val = src_july.cell(row=sr, column=sc).value
        eval_val = src_july_v.cell(row=sr, column=sc).value
        if isinstance(fml_val, str) and fml_val.startswith('='):
            # Formulas =H12 and =H13 reference calculation rows that don't exist
            # in the consolidated. Reconstruct as: Net_BTC * (Fund_Qty / Total_BTC_Qty)
            if sr == 6 and sc == 18:  # DH BTC USD (was =H12)
                new_formula = f"=G{btc_summary_row}*(R{dr}/B{btc_summary_row})"
                ws.cell(row=dr, column=dc, value=new_formula)
            elif sr == 8 and sc == 18:  # Trend BTC USD (was =H13)
                new_formula = f"=G{btc_summary_row}*(R{dr}/B{btc_summary_row})"
                ws.cell(row=dr, column=dc, value=new_formula)
            else:
                translated = translate_formula(fml_val, july_block_start - 1)
                ws.cell(row=dr, column=dc, value=translated)
        elif eval_val is not None:
            ws.cell(row=dr, column=dc, value=eval_val)
            auto_number_format(ws.cell(row=dr, column=dc), eval_val)
        elif fml_val is not None:
            ws.cell(row=dr, column=dc, value=fml_val)

for fpf_r, src_r in [(47,5),(48,6),(49,7),(50,8),(51,9),(52,10)]:
    dr = july_block_start + src_r - 1
    alloc_map[fpf_r] = (dr, july_alloc_dest_col + 4, july_alloc_dest_col + 5)  # Q=17, R=18

r += 2
print(f"  July: rows {july_block_start}-{r-3}")

# ─── AUG-NOV ──────────────────────────────────────────────────
print("Processing AugNov...")
r = write_banner(ws, r, "AUGUST \u2013 NOVEMBER 2025", MONTH_BANNER_COLORS['AugNov'])
r += 1
block_start, block_end, offset = copy_individual_section('AugNov', 'Aug-Nov Fees Support')

copy_source_allocation('August - November',
                       range(46, 76), range(10, 19),
                       block_start, dest_cols_start=10)

for fpf_r, src_r in zip(range(53, 83), range(46, 76)):
    dr = block_start + src_r - 1
    alloc_map[fpf_r] = (dr, 14, 15)  # N=14 (Amount), O=15 (USD)

r += 2
print(f"  AugNov: rows {block_start}-{block_end}, offset={offset}")

# ─── DECEMBER ──────────────────────────────────────────────────
print("Processing December...")
r = write_banner(ws, r, "DECEMBER 2025", MONTH_BANNER_COLORS['Dec'])
r += 1
block_start, block_end, offset = copy_individual_section('Dec', 'Dec Fees Support')

copy_source_allocation('December Support',
                       range(21, 29), range(12, 22),
                       block_start, dest_cols_start=12)

for fpf_r, src_r in [(83,21),(84,22),(85,23),(86,24),(87,25),(88,26),(89,27),(90,28)]:
    dr = block_start + src_r - 1
    alloc_map[fpf_r] = (dr, 16, 17)  # P=16 (Amount), Q=17 (USD)

r += 2
print(f"  December: rows {block_start}-{block_end}, offset={offset}")

# ═══════════════════════════════════════════════════════════════
# SET COLUMN WIDTHS FOR ALL SUPPORT
# ═══════════════════════════════════════════════════════════════
widths = {1:35, 2:14, 3:14, 4:14, 5:18, 6:18, 7:18, 8:18,
          9:4, 10:12, 11:14, 12:14, 13:14, 14:18, 15:22,
          16:18, 17:22, 18:18, 19:18, 20:18, 21:18, 22:18}
for c, w in widths.items():
    ws.column_dimensions[get_column_letter(c)].width = w

print(f"\nAll Support: {r} rows total, {len(alloc_map)} FPF mappings")

# ═══════════════════════════════════════════════════════════════
# COPY FIREBLOCKS TABS (from source with cleaned names)
# ═══════════════════════════════════════════════════════════════
print("\nCopying Fireblocks tabs...")
FB_TABS = [
    ('Support_FB1_XCOF_to_XBTOI',     'FB1 - XCOF to XBTOI'),
    ('Support_FB2_XBTOI_to_BinMain',   'FB2 - XBTOI to Binance Main'),
    ('Support_FB3_BinMain_to_Sub',      'FB3 - Binance Main to Sub'),
    ('Support_FB4_Sub_to_BinMain',      'FB4 - Sub to Binance Main'),
    ('Support_FB5_BinMain_to_XBTOI',    'FB5 - Binance Main to XBTOI'),
    ('Support_RawTrade_Daily',          'Raw Trade Daily'),
]

for src_name, dest_name in FB_TABS:
    src_ws = wb_src_val[src_name]
    dest_ws = wb.create_sheet(dest_name)
    print(f"  {src_name} -> {dest_name} ({src_ws.max_row}r x {src_ws.max_column}c)")

    for sr in range(1, src_ws.max_row + 1):
        for c in range(1, src_ws.max_column + 1):
            val = src_ws.cell(row=sr, column=c).value
            if val is not None:
                dest_ws.cell(row=sr, column=c, value=val)
                auto_number_format(dest_ws.cell(row=sr, column=c), val)

            # Copy formatting from source
            src_cell = wb_src_fml[src_name].cell(row=sr, column=c)
            copy_cell_style(src_cell, dest_ws.cell(row=sr, column=c))

    # Header row formatting
    hdr_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    for c in range(1, src_ws.max_column + 1):
        cell = dest_ws.cell(row=1, column=c)
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = hdr_fill
        cell.border = thin

    # Column widths
    for c in range(1, src_ws.max_column + 1):
        max_len = max(len(str(src_ws.cell(row=rr, column=c).value or ''))
                      for rr in range(1, min(20, src_ws.max_row + 1)))
        dest_ws.column_dimensions[get_column_letter(c)].width = min(max(max_len + 2, 10), 40)

    dest_ws.freeze_panes = "A2"

# ═══════════════════════════════════════════════════════════════
# FEES_PER_FUND TAB (BIBLE with formulas -> All Support)
# ═══════════════════════════════════════════════════════════════
print("\nBuilding Fees_Per_Fund tab...")
ws_fpf = wb.create_sheet("Fees_Per_Fund", 0)

hdrs = ["Month", "Fee Type", "Fund", "Currency",
        "Amount (Token Units)", "USD Received (Allocated)", "Fee Source Path"]
hdr_fill = PatternFill(start_color="2F5496", end_color="2F5496", fill_type="solid")
for i, h in enumerate(hdrs, 1):
    cell = ws_fpf.cell(row=1, column=i, value=h)
    cell.font = Font(bold=True, color="FFFFFF", size=11)
    cell.fill = hdr_fill
    cell.border = thin
    cell.alignment = Alignment(horizontal='center', wrap_text=True)

red_font = Font(bold=True, color="CC0000")

for fpf_r in range(2, len(fpf_data) + 1):
    row_data = fpf_data[fpf_r - 1]
    if not any(v is not None for v in row_data):
        continue

    for c in range(1, 5):
        v = row_data[c - 1]
        if v is not None:
            ws_fpf.cell(row=fpf_r, column=c, value=v)

    if fpf_r in alloc_map:
        dest_r, amt_col, usd_col = alloc_map[fpf_r]
        amt_ref = f"='All Support'!{get_column_letter(amt_col)}{dest_r}"
        usd_val = row_data[5] if len(row_data) > 5 else None

        ws_fpf.cell(row=fpf_r, column=5, value=amt_ref)
        ws_fpf.cell(row=fpf_r, column=5).number_format = qty_fmt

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
        for c in [5, 6]:
            v = row_data[c - 1] if len(row_data) > c - 1 else None
            if v is not None:
                cell = ws_fpf.cell(row=fpf_r, column=c, value=v)
                if isinstance(v, float):
                    cell.number_format = money_fmt if abs(v) > 10 else qty_fmt
                elif v == "NOT SENT":
                    cell.font = red_font

    if len(row_data) > 6 and row_data[6] is not None:
        ws_fpf.cell(row=fpf_r, column=7, value=row_data[6])
        ws_fpf.cell(row=fpf_r, column=7).font = Font(size=9, color="666666")

    for c in range(1, 8):
        ws_fpf.cell(row=fpf_r, column=c).border = thin

fpf_widths = {1:12, 2:14, 3:20, 4:10, 5:22, 6:26, 7:60}
for c, w in fpf_widths.items():
    ws_fpf.column_dimensions[get_column_letter(c)].width = w
ws_fpf.freeze_panes = "A2"

# ═══════════════════════════════════════════════════════════════
# REORDER TABS: FPF, FB1-5, RawTrade, All Support
# ═══════════════════════════════════════════════════════════════
desired_order = [
    "Fees_Per_Fund",
    "FB1 - XCOF to XBTOI",
    "FB2 - XBTOI to Binance Main",
    "FB3 - Binance Main to Sub",
    "FB4 - Sub to Binance Main",
    "FB5 - Binance Main to XBTOI",
    "Raw Trade Daily",
    "All Support",
]
for i, name in enumerate(desired_order):
    idx = wb.sheetnames.index(name)
    wb.move_sheet(name, offset=i - idx)

# ═══════════════════════════════════════════════════════════════
# SAVE
# ═══════════════════════════════════════════════════════════════
wb.save(OUT)
print(f"\nSaved to: {OUT}")
print(f"Tabs: {wb.sheetnames}")
print(f"Fees_Per_Fund: {len(fpf_data)} rows")
print(f"All Support: {r} rows")
print(f"Allocation links: {len(alloc_map)} formulas")

print("\nSample mappings:")
for fpf_r in [2, 14, 25, 32, 47, 53, 83]:
    if fpf_r in alloc_map:
        dr, ac, uc = alloc_map[fpf_r]
        month = fpf_data[fpf_r - 1][0]
        fund = fpf_data[fpf_r - 1][2]
        print(f"  FPF R{fpf_r} ({month} {fund}) -> Support R{dr}, "
              f"cols {get_column_letter(ac)}/{get_column_letter(uc)}")
