"""Debug Main USDT variance calculation"""
import pandas as pd
import json
from pathlib import Path

# Load config
CONFIG_PATH = Path(__file__).parent.parent / "config" / "config.json"
with open(CONFIG_PATH, 'r') as f:
    config = json.load(f)

GDRIVE_BASE = Path(config['paths']['gdrive_base'])

month_str = "2025-01"
year, month = 2025, 1
# G: Drive structure: PNL 2025 / 01. January / ...
month_names = {1: "01. January", 2: "02. February", 3: "03. March", 4: "04. April",
               5: "05. May", 6: "06. June", 7: "07. July", 8: "08. August",
               9: "09. September", 10: "10. October", 11: "11. November", 12: "12. December"}
month_path = GDRIVE_BASE / month_names[month]

# Load data
print("="*80)
print("DEBUG: Main USDT Variance Calculation")
print("="*80)

balances_df = pd.read_csv(month_path / "balances.csv")
activities_df = pd.read_csv(month_path / "activities.csv")

print("\n1. BALANCES for Main USDT:")
main_usdt_bal = balances_df[(balances_df['Account_Name'] == 'Main') & (balances_df['Asset'] == 'USDT')]
print(main_usdt_bal.to_string())

print("\n2. ACTIVITIES for Main USDT:")
main_usdt_act = activities_df[(activities_df['Account_Name'] == 'Main') & (activities_df['Asset'] == 'USDT')]
print(main_usdt_act.to_string())

# Calculate totals across wallet types
print("\n3. AGGREGATED VALUES for Main USDT:")
opening_qty = main_usdt_bal['Opening_Balance'].sum()
actual_qty = main_usdt_bal['Closing_Balance'].sum()
trades_net = main_usdt_act['Trades_Net'].sum() if 'Trades_Net' in main_usdt_act.columns else 0
transfers_net = main_usdt_act['Transfers_Net'].sum() if 'Transfers_Net' in main_usdt_act.columns else 0
deposits = main_usdt_act['Deposits'].sum() if 'Deposits' in main_usdt_act.columns else 0
withdrawals = main_usdt_act['Withdrawals'].sum() if 'Withdrawals' in main_usdt_act.columns else 0
funding_net = main_usdt_act['Funding_Net'].sum() if 'Funding_Net' in main_usdt_act.columns else 0
um_futures_pnl = main_usdt_act['UM_Futures_PNL'].sum() if 'UM_Futures_PNL' in main_usdt_act.columns else 0

print(f"  Opening_Qty:    {opening_qty:>15.6f}")
print(f"  Actual_Qty:     {actual_qty:>15.6f}")
print(f"  Trades_Net:     {trades_net:>15.6f}")
print(f"  Transfers_Net:  {transfers_net:>15.6f}")
print(f"  Deposits:       {deposits:>15.6f}")
print(f"  Withdrawals:    {withdrawals:>15.6f}")
print(f"  Funding_Net:    {funding_net:>15.6f}")
print(f"  UM_Futures_PNL: {um_futures_pnl:>15.6f}")

total_activity = trades_net + transfers_net + deposits - withdrawals + funding_net + um_futures_pnl
expected_qty = opening_qty + total_activity
variance_qty = actual_qty - expected_qty

print(f"\n  Total_Activity: {total_activity:>15.6f}")
print(f"  Expected_Qty:   {expected_qty:>15.6f}")
print(f"  Variance_Qty:   {variance_qty:>15.6f}")

# What adjustment would we add?
adjustment = variance_qty  # Same sign to cancel out
print(f"\n4. ADJUSTMENT (same sign as variance): {adjustment:>15.6f}")

# New calculation WITH adjustment
new_total_activity = total_activity + adjustment
new_expected_qty = opening_qty + new_total_activity
new_variance_qty = actual_qty - new_expected_qty

print(f"\n5. RECALCULATED WITH ADJUSTMENT:")
print(f"  New_Total_Activity: {new_total_activity:>15.6f}")
print(f"  New_Expected_Qty:   {new_expected_qty:>15.6f}")
print(f"  New_Variance_Qty:   {new_variance_qty:>15.6f}")

print("\n6. MATH CHECK:")
print(f"  Original Variance: {variance_qty:>15.6f}")
print(f"  Adjustment:        {adjustment:>15.6f}")
print(f"  Expected New Var:  {variance_qty - adjustment:>15.6f} (should be ~0)")
print(f"  Actual New Var:    {new_variance_qty:>15.6f}")
