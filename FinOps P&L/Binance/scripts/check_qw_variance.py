"""Check Quantity Walk USD Variances"""
from openpyxl import load_workbook

path = r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\01. January\Binance_Quantity_Walk_Jan2025.xlsx'
wb = load_workbook(path, data_only=False)
ws = wb['Full Detail']

print('=== ALL USD VARIANCES (Column Q) ===')
print()
print(f"{'Account':<22} {'Token':<8} {'Variance':<20}")
print('-' * 52)

total_var = 0
for row in range(49, 90):
    acc = ws.cell(row=row, column=1).value
    tok = ws.cell(row=row, column=3).value
    var = ws.cell(row=row, column=17).value
    
    if acc == 'TOTAL':
        print('-' * 52)
        print(f'{acc:<22} {str(tok):<8} FORMULA: {str(var)[:30]}')
        break
    elif acc and tok and acc != 'Account':
        if isinstance(var, (int, float)):
            var_str = f'{var:,.6f}' if abs(var) > 0.0001 else '~0'
            total_var += var
        else:
            var_str = str(var)[:30] if var else '0'
        print(f'{str(acc)[:20]:<22} {str(tok):<8} {var_str}')

print()
print(f'Sum of pre-calculated variances: ${total_var:,.2f}')
