"""Check MayJune and July left-side allocation data."""
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter

NEW = r'c:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\outputs\Monetization_of_Management_Fees_2025_Consolidated_v2.xlsx'
wb = load_workbook(NEW, data_only=False)
ws = wb['All Support']

print("=== MAYJUNE: Looking for allocation rows (218-391) ===")
for r in range(218, 392):
    a = str(ws.cell(row=r, column=1).value or '')
    if any(kw in a.lower() for kw in ['alloc', 'fee item', 'xcof', 'original', 'trend', 'dh btc', 'dh eth', 'total']):
        vals = {}
        for c in range(1, 10):
            v = ws.cell(row=r, column=c).value
            if v is not None:
                vals[get_column_letter(c)] = repr(v)[:60]
        if vals:
            print(f'  R{r}: {"  ".join(f"{k}={v}" for k, v in sorted(vals.items()))}')

# Also check summary rows
print("\n=== MAYJUNE: Summary rows ===")
for r in range(218, 240):
    vals = {}
    for c in range(1, 10):
        v = ws.cell(row=r, column=c).value
        if v is not None:
            vals[get_column_letter(c)] = repr(v)[:60]
    if vals:
        print(f'  R{r}: {"  ".join(f"{k}={v}" for k, v in sorted(vals.items()))}')

print("\n=== JULY: Full summary + allocation area (396-415) ===")
for r in range(396, 415):
    vals = {}
    for c in range(1, 10):
        v = ws.cell(row=r, column=c).value
        if v is not None:
            vals[get_column_letter(c)] = repr(v)[:60]
    if vals:
        label = ws.cell(row=r, column=1).value or ''
        print(f'  R{r}: {"  ".join(f"{k}={v}" for k, v in sorted(vals.items()))}')

# Check the BIBLE for MayJune source allocation
print("\n=== BIBLE: May-June Support allocation area ===")
BIBLE = r'C:\Users\DanPeterson\Downloads\Monetization of Management Fees 2025.xlsx'
wb_b = load_workbook(BIBLE, data_only=False)
wb_bv = load_workbook(BIBLE, data_only=True)
ws_mj = wb_b['May - June Support']
ws_mjv = wb_bv['May - June Support']
for r in range(1, 45):
    a = str(ws_mj.cell(row=r, column=1).value or '')
    if any(kw in a.lower() for kw in ['alloc', 'fee item', 'xcof', 'original', 'trend', 'asset', 'btc', 'summary', 'total', 'dh ']):
        vals = {}
        for c in range(1, 10):
            v = ws_mj.cell(row=r, column=c).value
            vv = ws_mjv.cell(row=r, column=c).value
            if v is not None:
                if isinstance(v, str) and v.startswith('='):
                    vals[get_column_letter(c)] = f'f:{v} v:{vv}'
                else:
                    vals[get_column_letter(c)] = repr(v)[:50]
        if vals:
            print(f'  R{r}: {"  ".join(f"{k}={v}" for k, v in sorted(vals.items()))}')
