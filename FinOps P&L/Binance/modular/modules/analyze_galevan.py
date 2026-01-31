"""Analyze Galevan variances to understand internal wallet transfers."""
import pandas as pd
from pathlib import Path

bal = pd.read_csv(r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\01. January\balances.csv')
act = pd.read_csv(r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\01. January\activities.csv')

# Galevan Cross Margin analysis
gal_bal_cm = bal[(bal['Account_Name'] == 'Galevan') & (bal['Wallet_Type'] == 'Cross Margin')]
gal_act_cm = act[(act['Account_Name'] == 'Galevan') & (act['Wallet_Type'] == 'Cross Margin')]

# Merge
merged = gal_bal_cm.merge(gal_act_cm[['Asset', 'Total_Activity']], on='Asset', how='left')
merged['Total_Activity'] = merged['Total_Activity'].fillna(0)
merged['Expected'] = merged['Opening_Balance'] + merged['Total_Activity']
merged['Variance'] = merged['Closing_Balance'] - merged['Expected']

print('=== GALEVAN CROSS MARGIN RECONCILIATION ===')
cols = ['Asset', 'Opening_Balance', 'Total_Activity', 'Expected', 'Closing_Balance', 'Variance']
print(merged[cols].to_string())

print('\n=== VARIANCE SUMMARY ===')
large_variance = merged[abs(merged['Variance']) > 100]
print(f'Large variances (>100): {len(large_variance)}')
print(f'Total variance: {merged["Variance"].sum():,.2f}')

# Check: Do these all look like internal transfers?
print('\n=== TOKENS WITH LARGE VARIANCES (Likely Internal Wallet Transfers) ===')
for _, row in large_variance.iterrows():
    if abs(row['Variance']) > 1000:
        print(f"  {row['Asset']:6s}: Opening={row['Opening_Balance']:>12,.0f}, Activity={row['Total_Activity']:>12,.0f}, Expected={row['Expected']:>12,.0f}, Actual={row['Closing_Balance']:>12,.0f}, Gap={row['Variance']:>12,.0f}")

# Total gap - this is the amount of tokens that moved via internal wallet transfers
print(f'\n=== TOTAL UNEXPLAINED MOVEMENT ===')
total_gap = merged['Variance'].sum()
print(f'Total variance across all tokens: {total_gap:,.2f}')
print('\nNote: These variances likely represent internal wallet transfers (e.g., Cross Margin <-> Spot)')
print('      that are NOT captured in the Binance export files.')
print('      These would need to be fetched via the Binance API.')
