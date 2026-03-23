from openpyxl import load_workbook

wb = load_workbook(r'C:\Users\DanPeterson\Downloads\Monetization of Management Fees 2025.xlsx', data_only=False)

tabs_alloc = {
    'Jan - Support': {'rows': range(29, 41), 'cols': range(12, 18)},
    'March - Support': {'rows': range(6, 17), 'cols': range(11, 17)},
    'April - Support': {'rows': range(17, 24), 'cols': range(10, 17)},
    'May - June Support': {'rows': range(26, 41), 'cols': range(1, 14)},
    'July Trade Support': {'rows': range(5, 11), 'cols': range(13, 19)},
    'August - November': {'rows': range(46, 76), 'cols': range(10, 19)},
    'December Support': {'rows': range(21, 29), 'cols': range(12, 22)},
}

for tab, info in tabs_alloc.items():
    ws = wb[tab]
    print(f'\n=== {tab} allocation ===')
    for r in info['rows']:
        vals = []
        for c in info['cols']:
            v = ws.cell(row=r, column=c).value
            if v is not None:
                vals.append(f'C{c}={repr(v)[:50]}')
        if vals:
            print(f'  R{r}: {"  ".join(vals)}')
