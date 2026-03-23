"""Deep trace of July allocation mapping."""
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter

BIBLE = r'C:\Users\DanPeterson\Downloads\Monetization of Management Fees 2025.xlsx'
NEW = r'c:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\outputs\Monetization_of_Management_Fees_2025_Consolidated_v2.xlsx'

# Load BIBLE with formulas
wb_f = load_workbook(BIBLE, data_only=False)
ws_jul_f = wb_f['July Trade Support']

# Load BIBLE with values
wb_v = load_workbook(BIBLE, data_only=True)
ws_jul_v = wb_v['July Trade Support']

print("=== BIBLE 'July Trade Support' - RIGHT SIDE ALLOCATION (formula mode) ===")
print("Checking columns L(12) through S(19), rows 1-50")
for r in range(1, 50):
    vals = []
    for c in range(12, 20):
        vf = ws_jul_f.cell(row=r, column=c).value
        vv = ws_jul_v.cell(row=r, column=c).value
        if vf is not None or vv is not None:
            col_letter = get_column_letter(c)
            if isinstance(vf, str) and vf.startswith('='):
                vals.append(f'{col_letter}= formula:{vf} val:{vv}')
            elif vf is not None:
                vals.append(f'{col_letter}= {repr(vf)[:40]}')
    if vals:
        row_label = ws_jul_f.cell(row=r, column=1).value
        print(f'  R{r} [{str(row_label)[:25]:25s}]: {"  |  ".join(vals)}')

# Also check what the July source tab has on the LEFT side (cols A-I) around rows 1-50
print()
print("=== BIBLE 'July Trade Support' - LEFT SIDE summary (formula mode) rows 1-15 ===")
for r in range(1, 16):
    vals = []
    for c in range(1, 10):
        vf = ws_jul_f.cell(row=r, column=c).value
        vv = ws_jul_v.cell(row=r, column=c).value
        if vf is not None:
            col_letter = get_column_letter(c)
            if isinstance(vf, str) and vf.startswith('='):
                vals.append(f'{col_letter}= f:{vf} v:{vv}')
            else:
                vals.append(f'{col_letter}= {repr(vf)[:40]}')
    if vals:
        print(f'  R{r}: {"  |  ".join(vals)}')

# Check All Support columns L-S for July area
print()
wb_new = load_workbook(NEW, data_only=False)
ws_sup = wb_new['All Support']
print("=== NEW 'All Support' - RIGHT SIDE for July area (rows 395-420, cols L-S) ===")
for r in range(395, 420):
    vals = []
    for c in range(12, 20):
        v = ws_sup.cell(row=r, column=c).value
        if v is not None:
            col_letter = get_column_letter(c)
            vals.append(f'{col_letter}= {repr(v)[:60]}')
    if vals:
        row_label = ws_sup.cell(row=r, column=1).value or ''
        print(f'  R{r} [{str(row_label)[:25]:25s}]: {"  |  ".join(vals)}')

# Also check FPF formulas for July rows (R46-R52)
print()
ws_fpf = wb_new['Fees_Per_Fund']
print("=== FPF July rows (R46-R52) ===")
for r in range(46, 53):
    month = ws_fpf.cell(row=r, column=1).value
    fund = ws_fpf.cell(row=r, column=3).value
    amt = ws_fpf.cell(row=r, column=5).value
    usd = ws_fpf.cell(row=r, column=6).value
    if month:
        print(f'  R{r}: {month} | {fund} | amt={amt} | usd={usd}')
