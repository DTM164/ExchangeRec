"""Inspect left-side allocation structure for each month in consolidated."""
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter

NEW = r'c:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\outputs\Monetization_of_Management_Fees_2025_Consolidated_v2.xlsx'
wb = load_workbook(NEW, data_only=False)
ws = wb['All Support']

# Known month section starts from the build script
sections = {
    'JanFeb':  (5, 60),
    'March':   (65, 130),
    'April':   (135, 213),
    'MayJune': (218, 391),
    'July':    (396, 445),
    'AugNov':  (450, 665),
    'Dec':     (670, 722),
}

for month, (start, end) in sections.items():
    print(f'\n{"="*70}')
    print(f'{month} (rows {start}-{end})')
    print(f'{"="*70}')

    # Find allocation/summary rows - look for "Fee Qty", "Allocated", fund names
    for r in range(start, min(end + 1, start + 80)):
        row_vals = {}
        for c in range(1, 22):
            v = ws.cell(row=r, column=c).value
            if v is not None:
                row_vals[get_column_letter(c)] = repr(v)[:50]

        if not row_vals:
            continue

        # Print rows that look like allocation headers or data
        a_val = str(ws.cell(row=r, column=1).value or '')
        interesting = any(kw in str(row_vals).lower() for kw in
                         ['fee qty', 'allocated', 'xcof', '% of', 'fund',
                          'original', 'trend', 'dh btc', 'dh eth',
                          'gross', 'net', 'token', 'management'])
        if interesting or r < start + 5:
            vals_str = '  '.join(f'{k}={v}' for k, v in sorted(row_vals.items()))
            print(f'  R{r}: {vals_str}')

    # Also show the right-side allocation area to identify what to remove
    print(f'\n  --- RIGHT SIDE (cols L-S) ---')
    for r in range(start, min(end + 1, start + 50)):
        right_vals = {}
        for c in range(12, 22):
            v = ws.cell(row=r, column=c).value
            if v is not None:
                right_vals[get_column_letter(c)] = repr(v)[:50]
        if right_vals:
            print(f'  R{r}: {"  ".join(f"{k}={v}" for k, v in sorted(right_vals.items()))}')
