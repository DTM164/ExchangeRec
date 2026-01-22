"""Check account to group mappings."""
import pandas as pd

fpath = r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\06. June\6. Binance_PNL_Jun2025_Analysis.xlsx'
df = pd.read_excel(fpath, sheet_name='Summary', header=3)
print('Account Name -> Group -> Economic P&L:')
for idx, row in df.iterrows():
    if pd.notna(row['Account Name']) and row['Account Name'] not in ['TOTAL', 'KEY INSIGHT']:
        group = row.get('Group', 'N/A')
        epnl = row.get('Economic P&L (USDT)', 0)
        if pd.notna(group):
            print(f"  {row['Account Name']:30} | {group:10} | {epnl:>12,.2f}")
