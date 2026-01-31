"""Debug script to analyze transfer variances."""
import pandas as pd
import json
from pathlib import Path

CONFIG_PATH = Path('config/config.json')
with open(CONFIG_PATH, 'r') as f:
    config = json.load(f)

ACCOUNT_MAPPING = config['account_mapping']

transfers_path = Path(r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\01. January\Raw Files\activity_transfers.csv')
df = pd.read_csv(transfers_path)

df['From_Account_Name'] = df['From'].astype(str).map(ACCOUNT_MAPPING).fillna('Unknown')
df['To_Account_Name'] = df['To'].astype(str).map(ACCOUNT_MAPPING).fillna('Unknown')
df['User_Account_Name'] = df['User ID'].astype(str).map(ACCOUNT_MAPPING)

# Filter for USDT transfers only, excluding FAILURE
df_success = df[df['Status'] != 'FAILURE']
df_usdt = df_success[df_success['Coin'] == 'USDT']

print('=== USDT Transfers (SUCCESS only) ===')
for _, row in df_usdt.iterrows():
    print(f"{row['From_Account_Name']} -> {row['To_Account_Name']} | User: {row['User_Account_Name']} | Amount: {row['Amount']:.2f} | Type: {row['Tran Type']}")

# Calculate net for Main Spot
main_in = df_usdt[df_usdt['To_Account_Name'] == 'Main']['Amount'].sum()
main_out = df_usdt[df_usdt['From_Account_Name'] == 'Main']['Amount'].sum()
print(f'\nMain USDT: IN={main_in:.2f}, OUT={main_out:.2f}, NET={main_in - main_out:.2f}')

# Check Galevan Cross Margin (Type -60 transfers)
type_60 = df_usdt[df_usdt['Tran Type'] == -60]
print(f'\nType -60 transfers (should go to Galevan Cross Margin):')
total_type_60 = 0
for _, row in type_60.iterrows():
    print(f"  {row['From_Account_Name']} -> {row['To_Account_Name']} | User: {row['User_Account_Name']} | Amount: {row['Amount']:.2f}")
    total_type_60 += row['Amount']
print(f'  Total: {total_type_60:.2f}')

# Now check what the Excel formula WOULD calculate for Galevan USDT
galevan_in = df_usdt[df_usdt['To_Account_Name'] == 'Galevan']['Amount'].sum()
galevan_out = df_usdt[df_usdt['From_Account_Name'] == 'Galevan']['Amount'].sum()
print(f'\nGalevan USDT (Excel formula would see): IN={galevan_in:.2f}, OUT={galevan_out:.2f}, NET={galevan_in - galevan_out:.2f}')

# What the Python code calculates (includes Type -60 to orphan accounts)
galevan_python = galevan_in - galevan_out + total_type_60
print(f'Galevan USDT (Python code): NET={galevan_python:.2f}')
print(f'\nDifference (Python - Excel formula) = {total_type_60:.2f} <-- This is the variance!')
