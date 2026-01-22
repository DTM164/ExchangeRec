"""Show June 2025 P&L by account from PDF"""
import pandas as pd

xlsx_path = r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\06. June\6. Binance_PNL_Jun2025.xlsx'
summary = pd.read_excel(xlsx_path, sheet_name='Summary')

print('JUNE 2025 P&L BY ACCOUNT (FROM PDF)')
print('=' * 70)
print()
print(f'{"Account Name":<35} {"UID":>12}   {"PNL (USDT)":>15}')
print('-' * 70)

for idx, row in summary.iterrows():
    acct = row['Account Name']
    uid = row['UID']
    pnl = row['Total PNL (USDT)']
    if acct == 'TOTAL':
        print('-' * 70)
        print(f'{acct:<35} {"":>12}   {pnl:>15,.2f}')
    elif pd.notna(uid):
        print(f'{acct:<35} {int(uid):>12}   {pnl:>15,.2f}')
    else:
        print(f'{acct:<35} {"N/A":>12}   {pnl:>15,.2f}')
