"""
Analyze which transfer destination accounts have balance data
Root cause: Transfers to sub-accounts without balance data create variances
"""
from openpyxl import load_workbook

path = r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\01. January\Binance_Quantity_Walk_Jan2025.xlsx'
wb = load_workbook(path, data_only=False)

# Get all accounts that have balance data in statements
stmt_accounts = set()
ws_stmt = wb['Raw - Statements']
for row in range(4, ws_stmt.max_row + 1):
    acct = ws_stmt.cell(row=row, column=2).value
    if acct:
        stmt_accounts.add(acct)

print('ACCOUNTS WITH BALANCE DATA (from Raw - Statements):')
print('='*60)
for acct in sorted(stmt_accounts):
    print(f'  {acct}')

# Get all transfer destinations
ws_xfer = wb['Raw - Transfers']
print('\n' + '='*60)
print('TRANSFER ANALYSIS')
print('='*60)

missing_balance_transfers = []
for row in range(4, ws_xfer.max_row + 1):
    from_acct = ws_xfer.cell(row=row, column=2).value
    to_acct = ws_xfer.cell(row=row, column=4).value
    coin = ws_xfer.cell(row=row, column=6).value
    amount = ws_xfer.cell(row=row, column=7).value
    
    from_has_balance = from_acct in stmt_accounts
    to_has_balance = to_acct in stmt_accounts
    
    status = 'OK' if (from_has_balance or from_acct == 'External') and (to_has_balance or to_acct == 'External') else 'ISSUE'
    
    if status == 'ISSUE':
        missing_balance_transfers.append({
            'from': from_acct, 'to': to_acct, 'coin': coin, 'amount': amount,
            'from_has_bal': from_has_balance, 'to_has_bal': to_has_balance
        })
    
    print(f'{from_acct:<30} -> {to_acct:<30} {coin:<6} {float(amount):>12.6f}')
    print(f'    From has balance: {from_has_balance}, To has balance: {to_has_balance} [{status}]')

print('\n' + '='*60)
print('TRANSFERS WHERE DESTINATION HAS NO BALANCE DATA')
print('='*60)
print('These transfers are counted as "in" but the destination account')
print('has no closing balance in our data -> creates variance!')
print()

for t in missing_balance_transfers:
    if not t['to_has_bal'] and t['to'] != 'External':
        print(f'{t["from"]:<30} -> {t["to"]:<30}')
        print(f'    {t["coin"]} {float(t["amount"]):>15.6f}')
        print(f'    ISSUE: Destination "{t["to"]}" has no balance data!')
        print()

# Check the reverse - transfers FROM accounts without balance data
print('\n' + '='*60)
print('TRANSFERS WHERE SOURCE HAS NO BALANCE DATA')
print('='*60)
for t in missing_balance_transfers:
    if not t['from_has_bal'] and t['from'] != 'External':
        print(f'{t["from"]:<30} -> {t["to"]:<30}')
        print(f'    {t["coin"]} {float(t["amount"]):>15.6f}')
        print(f'    ISSUE: Source "{t["from"]}" has no balance data!')
        print()
