"""Trace July mismatches and verify unresolved formula chains."""
from openpyxl import load_workbook
from openpyxl.utils import column_index_from_string

NEW = r'c:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\outputs\Monetization_of_Management_Fees_2025_Consolidated_v2.xlsx'
BIBLE = r'C:\Users\DanPeterson\Downloads\Monetization of Management Fees 2025.xlsx'

wb = load_workbook(NEW, data_only=False)
ws_fpf = wb['Fees_Per_Fund']
ws_sup = wb['All Support']

wb_bible = load_workbook(BIBLE, data_only=True)
ws_bible_jul = wb_bible['July Trade Support']

print("=== JULY VALUE_MISMATCH TRACE ===")
print()

for fpf_row, label in [(48, 'R48 DH BTC'), (50, 'R50 Trend BTC')]:
    fpf_formula = ws_fpf.cell(row=fpf_row, column=6).value
    print(f'{label}: FPF formula = {fpf_formula}')
    
    # The formula is ='All Support'!H407 or similar
    # Parse it
    if "All Support" in str(fpf_formula):
        import re
        m = re.match(r"='All Support'!([A-Z]+)(\d+)", fpf_formula)
        if m:
            col_str = m.group(1)
            row = int(m.group(2))
            col = column_index_from_string(col_str)
            sup_val = ws_sup.cell(row=row, column=col).value
            print(f'  -> All Support {col_str}{row} = {sup_val}')
            
            # If it's a formula like =F407*G407, trace both operands
            if isinstance(sup_val, str) and sup_val.startswith('='):
                m2 = re.match(r'=([A-Z]+)(\d+)([\+\-\*/])([A-Z]+)(\d+)', sup_val)
                if m2:
                    lc, lr = m2.group(1), int(m2.group(2))
                    op = m2.group(3)
                    rc, rr = m2.group(4), int(m2.group(5))
                    lv = ws_sup.cell(row=lr, column=column_index_from_string(lc)).value
                    rv = ws_sup.cell(row=rr, column=column_index_from_string(rc)).value
                    print(f'  -> {lc}{lr} = {lv}')
                    print(f'  -> {rc}{rr} = {rv}')
                    if isinstance(lv, (int, float)) and isinstance(rv, (int, float)):
                        if op == '*': print(f'  -> computed = {lv * rv}')
                        if op == '-': print(f'  -> computed = {lv - rv}')
    print()

# Check what the BIBLE Jul-Support tab has in the allocation area
print("=== BIBLE Jul-Support allocation area ===")
for r in range(28, 42):
    vals = []
    for c in range(5, 10):
        v = ws_bible_jul.cell(row=r, column=c).value
        if v is not None:
            from openpyxl.utils import get_column_letter
            vals.append(f'{get_column_letter(c)}{r}={v}')
    if vals:
        print(f'  R{r}: {"  ".join(vals)}')

# Also check what's in All Support around rows 395-410
print()
print("=== All Support rows 395-415 (July area) ===")
for r in range(395, 415):
    vals = []
    for c in [5, 6, 7, 8]:
        v = ws_sup.cell(row=r, column=c).value
        if v is not None:
            from openpyxl.utils import get_column_letter
            vals.append(f'{get_column_letter(c)}={repr(v)[:60]}')
    if vals:
        label = ws_sup.cell(row=r, column=1).value or ''
        print(f'  R{r} [{str(label)[:30]:30s}]: {"  ".join(vals)}')

# Verify the unresolved formulas have valid SUM structures beneath
print()
print("=== VERIFY UNRESOLVED FORMULA CHAINS (spot check) ===")
for sup_row in [34, 41, 80, 497, 523, 533, 692]:
    e_val = ws_sup.cell(row=sup_row, column=5).value
    f_val = ws_sup.cell(row=sup_row, column=6).value
    g_val = ws_sup.cell(row=sup_row, column=7).value
    print(f'  All Support R{sup_row}: E={repr(str(e_val))[:60]} F={repr(str(f_val))[:60]} G={repr(str(g_val))[:60]}')
