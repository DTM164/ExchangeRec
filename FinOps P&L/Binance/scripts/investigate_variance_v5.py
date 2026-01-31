"""
Investigate Column O variances in January 2025 Quantity Walk v5
"""
from openpyxl import load_workbook
import os

path = r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\01. January\Binance_Quantity_Walk_Jan2025.xlsx'
wb = load_workbook(path, data_only=True)
ws = wb['Full Detail']

print('='*80)
print('COLUMN O VARIANCE ANALYSIS - January 2025 (v5 Script Output)')
print('='*80)

# Find header row
header_row = 7  # v5 script uses row 7 for headers

# Print headers
headers = []
for col in range(1, 20):
    val = ws.cell(row=header_row, column=col).value
    headers.append(str(val or ''))
    
print('\nHeaders found at row', header_row)
print(' | '.join([h[:15] for h in headers]))

print('\n' + '='*80)
print('ALL ROWS WITH DATA (showing variance column O = col 14 Variance)')
print('='*80)

# Assuming column layout from v5 script:
# A=Account, B=UID, C=Token, D=Opening, E=Deposits, F=Withdrawals, G=Xfer In, H=Xfer Out
# I=Spot Buy, J=Spot Sell, K=Spot Fees, L=Expected, M=Actual, N=Variance, O=Variance USD

variance_col = 14  # N = Variance (token qty)
variance_usd_col = 15  # O = Variance USD

total_rows = 0
variance_rows = []
for row in range(8, 100):
    account = ws.cell(row=row, column=1).value
    if account is None or account == '':
        break
    total_rows += 1
    variance = ws.cell(row=row, column=variance_col).value or 0
    variance_usd = ws.cell(row=row, column=variance_usd_col).value or 0
    
    token = ws.cell(row=row, column=3).value
    opening = ws.cell(row=row, column=4).value or 0
    deposits = ws.cell(row=row, column=5).value or 0
    withdrawals = ws.cell(row=row, column=6).value or 0
    xfer_in = ws.cell(row=row, column=7).value or 0
    xfer_out = ws.cell(row=row, column=8).value or 0
    spot_buy = ws.cell(row=row, column=9).value or 0
    spot_sell = ws.cell(row=row, column=10).value or 0
    spot_fees = ws.cell(row=row, column=11).value or 0
    expected = ws.cell(row=row, column=12).value or 0
    actual = ws.cell(row=row, column=13).value or 0
    
    if abs(float(variance or 0)) > 0.00001:
        variance_rows.append({
            'row': row,
            'account': account,
            'token': token,
            'opening': opening,
            'deposits': deposits,
            'withdrawals': withdrawals,
            'xfer_in': xfer_in,
            'xfer_out': xfer_out,
            'spot_buy': spot_buy,
            'spot_sell': spot_sell,
            'spot_fees': spot_fees,
            'expected': expected,
            'actual': actual,
            'variance': variance,
            'variance_usd': variance_usd
        })

print(f'\nTotal rows: {total_rows}')
print(f'Rows with variance > 0.00001: {len(variance_rows)}')
print()

print('-'*120)
print(f'{"Row":<5} {"Account":<25} {"Token":<8} {"Opening":>15} {"Expected":>15} {"Actual":>15} {"Variance":>15} {"Var USD":>12}')
print('-'*120)

for v in variance_rows:
    print(f'{v["row"]:<5} {str(v["account"])[:25]:<25} {v["token"]:<8} {float(v["opening"]):>15.6f} {float(v["expected"]):>15.6f} {float(v["actual"]):>15.6f} {float(v["variance"]):>15.8f} ${float(v["variance_usd"]):>10.2f}')

print('-'*120)
total_variance_usd = sum(float(v['variance_usd']) for v in variance_rows)
print(f'Total Variance USD: ${total_variance_usd:,.2f}')

# Now let's dig deeper into each variance
if variance_rows:
    print('\n' + '='*80)
    print('DETAILED BREAKDOWN OF EACH VARIANCE')
    print('='*80)
    
    for v in variance_rows[:15]:  # First 15 variances
        print(f'\n--- Row {v["row"]}: {v["account"]} / {v["token"]} ---')
        print(f'  Opening Balance:    {float(v["opening"]):>18.8f}')
        print(f'  + Deposits:         {float(v["deposits"]):>18.8f}')
        print(f'  - Withdrawals:      {float(v["withdrawals"]):>18.8f}')
        print(f'  + Xfer In:          {float(v["xfer_in"]):>18.8f}')
        print(f'  - Xfer Out:         {float(v["xfer_out"]):>18.8f}')
        print(f'  + Spot Buy:         {float(v["spot_buy"]):>18.8f}')
        print(f'  + Spot Sell:        {float(v["spot_sell"]):>18.8f}')
        print(f'  - Spot Fees:        {float(v["spot_fees"]):>18.8f}')
        print(f'  ---------------------------------')
        print(f'  = Expected:         {float(v["expected"]):>18.8f}')
        print(f'  vs Actual:          {float(v["actual"]):>18.8f}')
        print(f'  = VARIANCE:         {float(v["variance"]):>18.8f}')
        print(f'  = VARIANCE USD:     ${float(v["variance_usd"]):>17.2f}')
