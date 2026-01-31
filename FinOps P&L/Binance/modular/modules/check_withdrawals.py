"""Check Main account withdrawals"""
import pandas as pd

wth = pd.read_csv(r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\01. January\Raw Files\activity_withdrawals_crypto.csv')
main_wth = wth[wth['User ID'] == 35343395]
print('=== MAIN ACCOUNT WITHDRAWALS (RAW FILE) ===')
print(f'Total rows: {len(main_wth)}')
for _, row in main_wth.iterrows():
    print(f"  {row['Asset']:6} {row['Withdraw Amount']:>15,.6f}")
print()
print(f"USDC total: {main_wth[main_wth['Asset']=='USDC']['Withdraw Amount'].sum():,.6f}")
print(f"USDT total: {main_wth[main_wth['Asset']=='USDT']['Withdraw Amount'].sum():,.6f}")
print(f"ETH total:  {main_wth[main_wth['Asset']=='ETH']['Withdraw Amount'].sum():,.6f}")
print(f"BNB total:  {main_wth[main_wth['Asset']=='BNB']['Withdraw Amount'].sum():,.6f}")
print(f"SOL total:  {main_wth[main_wth['Asset']=='SOL']['Withdraw Amount'].sum():,.6f}")
