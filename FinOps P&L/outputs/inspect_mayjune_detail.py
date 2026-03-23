"""Full MayJune allocation table and July allocation from BIBLE."""
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter

NEW = r'c:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\outputs\Monetization_of_Management_Fees_2025_Consolidated_v2.xlsx'
wb = load_workbook(NEW, data_only=False)
wbv = load_workbook(NEW, data_only=True)
ws = wb['All Support']
wsv = wbv['All Support']

print("=== MAYJUNE ALLOCATION TABLE (R236-250) ===")
for r in range(236, 250):
    vals = {}
    for c in range(1, 12):
        v = ws.cell(row=r, column=c).value
        vv = wsv.cell(row=r, column=c).value
        if v is not None:
            key = get_column_letter(c)
            if isinstance(v, str) and v.startswith('='):
                vals[key] = f'f:{v} (={vv})'
            else:
                vals[key] = repr(v)[:50]
    if vals:
        print(f'  R{r}: {"  ".join(f"{k}={v}" for k, v in sorted(vals.items()))}')

# Also check right-side MayJune allocation
print("\n=== MAYJUNE RIGHT-SIDE (cols L-S, R236-250) ===")
for r in range(234, 252):
    vals = {}
    for c in range(12, 22):
        v = ws.cell(row=r, column=c).value
        if v is not None:
            vals[get_column_letter(c)] = repr(v)[:50]
    if vals:
        print(f'  R{r}: {"  ".join(f"{k}={v}" for k, v in sorted(vals.items()))}')

# Check FPF BIBLE values for MayJune
BIBLE = r'C:\Users\DanPeterson\Downloads\Monetization of Management Fees 2025.xlsx'
wb_b = load_workbook(BIBLE, data_only=True)
ws_b = wb_b['Fees_Per_Fund']
print("\n=== BIBLE FPF: MayJune rows ===")
for r in range(32, 47):
    vals = {}
    for c in range(1, 8):
        v = ws_b.cell(row=r, column=c).value
        if v is not None:
            vals[get_column_letter(c)] = repr(v)[:50]
    if vals:
        print(f'  R{r}: {"  ".join(f"{k}={v}" for k, v in sorted(vals.items()))}')

# Check BIBLE FPF for July
print("\n=== BIBLE FPF: July rows ===")
for r in range(47, 53):
    vals = {}
    for c in range(1, 8):
        v = ws_b.cell(row=r, column=c).value
        if v is not None:
            vals[get_column_letter(c)] = repr(v)[:50]
    if vals:
        print(f'  R{r}: {"  ".join(f"{k}={v}" for k, v in sorted(vals.items()))}')

# July right-side allocation
print("\n=== JULY RIGHT-SIDE (cols N-S, R396-410) ===")
for r in range(396, 410):
    vals = {}
    for c in range(14, 22):
        v = ws.cell(row=r, column=c).value
        if v is not None:
            vals[get_column_letter(c)] = repr(v)[:50]
    if vals:
        print(f'  R{r}: {"  ".join(f"{k}={v}" for k, v in sorted(vals.items()))}')
