"""Debug script to show variance details."""
import pandas as pd
import numpy as np
import json
from pathlib import Path
from modules.build_quantity_walk_v4 import (
    load_raw_files, load_prices, build_balances_from_raw, 
    build_activities_from_raw, build_full_detail, compute_effective_transfer_accounts
)

# Load data
raw_data = load_raw_files('2025-01')
prices_df = load_prices('2025-01')

# Build balances and activities
balances_df = build_balances_from_raw(raw_data, '2025-01')

# Compute effective accounts
balance_accounts = set(balances_df['Account_Name'].dropna().unique())
compute_effective_transfer_accounts(raw_data, balance_accounts)

activities_df = build_activities_from_raw(raw_data, balances_df, '2025-01')

# Build full detail
full_detail_df = build_full_detail(balances_df, activities_df, prices_df, '2025-01')

# Show variances
print('=== Rows with Variance_Qty != 0 ===')
variances = full_detail_df[abs(full_detail_df['Variance_Qty']) > 0.001]
for _, row in variances.iterrows():
    print(f"{row['Account_Name']} / {row['Asset']} / {row['Wallet_Type']} : Variance: {row['Variance_Qty']:.6f}")

print(f'\nTotal Variance: {variances["Variance_Qty"].sum():.6f}')
print(f'Count: {len(variances)}')

# Check Galevan USDT specifically
print('\n=== Galevan USDT Details ===')
galevan_usdt = full_detail_df[(full_detail_df['Account_Name'] == 'Galevan') & (full_detail_df['Asset'] == 'USDT')]
for _, row in galevan_usdt.iterrows():
    print(f"Wallet: {row['Wallet_Type']}")
    print(f"  Opening: {row['Opening_Balance']:.2f}")
    print(f"  Transfers_Net: {row['Transfers_Net']:.2f}")
    print(f"  Total_Activity: {row['Total_Activity']:.2f}")
    print(f"  Expected_Qty: {row['Expected_Qty']:.2f}")
    print(f"  Actual_Qty: {row['Actual_Qty']:.2f}")
    print(f"  Variance: {row['Variance_Qty']:.6f}")
    print()
