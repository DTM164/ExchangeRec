"""
Investigate v5 formula dates and raw statement data
"""
from openpyxl import load_workbook

path = r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\01. January\Binance_Quantity_Walk_Jan2025.xlsx'
wb = load_workbook(path, data_only=False)
ws = wb['Full Detail']

print('FORMULA ANALYSIS - Row 8 (DMM/USDT)')
print('='*80)

# Opening formula (col 4)
opening = ws.cell(row=8, column=4).value
print(f'Opening (D8):\n  {opening}\n')

# Actual/Closing formula (col 13)
actual = ws.cell(row=8, column=13).value
print(f'Actual/Closing (M8):\n  {actual}\n')

# Check raw statements
ws_stmt = wb['Raw - Statements']
print('='*80)
print('RAW STATEMENTS - DMM/USDT rows')
print('='*80)

dmm_rows = []
for row in range(4, min(ws_stmt.max_row + 1, 31000)):
    acct = ws_stmt.cell(row=row, column=2).value
    date = ws_stmt.cell(row=row, column=3).value
    asset = ws_stmt.cell(row=row, column=4).value
    total = ws_stmt.cell(row=row, column=5).value
    
    if acct == 'DMM' and asset == 'USDT':
        dmm_rows.append({'row': row, 'date': date, 'total': total})

print(f'DMM/USDT statements found: {len(dmm_rows)}')
for r in sorted(dmm_rows, key=lambda x: str(x['date']))[:20]:
    print(f"  Row {r['row']}: Date={r['date']} Total={r['total']}")

# Check which combos have data for BOTH dates
print('\n' + '='*80)
print('DATE COVERAGE ANALYSIS')
print('='*80)

jan1_combos = set()
feb1_combos = set()

for row in range(4, min(ws_stmt.max_row + 1, 31000)):
    acct = ws_stmt.cell(row=row, column=2).value
    date = ws_stmt.cell(row=row, column=3).value
    asset = ws_stmt.cell(row=row, column=4).value
    
    date_str = str(date)
    if date_str == '20250101':
        jan1_combos.add((acct, asset))
    if date_str == '20250201':
        feb1_combos.add((acct, asset))

print(f'Combos with 20250101 data: {len(jan1_combos)}')
print(f'Combos with 20250201 data: {len(feb1_combos)}')
print(f'Combos with BOTH dates: {len(jan1_combos & feb1_combos)}')

missing_jan1 = feb1_combos - jan1_combos
missing_feb1 = jan1_combos - feb1_combos

if missing_jan1:
    print(f'\nCombos missing Jan 1 data (have Feb 1): {len(missing_jan1)}')
    for m in list(missing_jan1)[:10]:
        print(f'  {m}')

if missing_feb1:
    print(f'\nCombos missing Feb 1 data (have Jan 1): {len(missing_feb1)}')
    for m in list(missing_feb1)[:10]:
        print(f'  {m}')

# Check Full Detail combos vs statement combos
print('\n' + '='*80)
print('FULL DETAIL vs RAW STATEMENTS COMPARISON')
print('='*80)

full_detail_combos = []
for row in range(8, 40):
    acct = ws.cell(row=row, column=1).value
    token = ws.cell(row=row, column=3).value
    if acct and token:
        full_detail_combos.append((acct, token))

print(f'Full Detail combos: {len(full_detail_combos)}')
for combo in full_detail_combos:
    in_jan1 = combo in jan1_combos
    in_feb1 = combo in feb1_combos
    status = 'OK' if in_jan1 and in_feb1 else 'MISSING' 
    if not in_jan1 or not in_feb1:
        print(f'  {combo[0][:20]:<20} / {combo[1]:<6} Jan1={in_jan1} Feb1={in_feb1} -> {status}')

# Show a sample of statement data for Main/USDT to verify
print('\n' + '='*80)
print('SAMPLE: Main/USDT statements around Jan 2025')
print('='*80)

main_usdt = []
for row in range(4, min(ws_stmt.max_row + 1, 31000)):
    acct = ws_stmt.cell(row=row, column=2).value
    date = ws_stmt.cell(row=row, column=3).value
    asset = ws_stmt.cell(row=row, column=4).value
    total = ws_stmt.cell(row=row, column=5).value
    
    if acct == 'Main' and asset == 'USDT' and str(date).startswith('2025'):
        main_usdt.append({'date': date, 'total': total})

for r in sorted(main_usdt, key=lambda x: str(x['date']))[:20]:
    print(f"  Date={r['date']} Total={r['total']}")
