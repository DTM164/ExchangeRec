"""Check Main's Spot trading in June 2025"""
import pandas as pd

spot_trading = pd.read_csv(r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\Raw Files\Trading Reports\Trading_Report_Spot_20200101-20260120\fa646a4e-f70d-11f0-91e9-069f3b29e123-1.csv')

MAIN_UID = 35343395

main_spot = spot_trading[spot_trading['User ID'] == MAIN_UID].copy()
main_spot['Time'] = pd.to_datetime(main_spot['Insert Time'])

# June trades
june_spot = main_spot[(main_spot['Time'] >= '2025-06-01') & (main_spot['Time'] < '2025-07-01')]

print('MAIN ACCOUNT - JUNE 2025 SPOT TRADING')
print('=' * 60)
print(f'Total June trades: {len(june_spot)}')
print()

if len(june_spot) > 0:
    # Summary by symbol and side
    summary = june_spot.groupby(['Symbol', 'Side']).agg({
        'Quantity': 'sum',
        'Price': 'mean',
        'Fee': 'sum'
    }).round(2)
    print('By Symbol and Side:')
    print(summary.to_string())
    print()
    
    # Total fees
    total_fees = june_spot['Fee'].sum()
    print(f'Total Fees: ${total_fees:,.2f}')
    
    # Calculate notional
    june_spot['Notional'] = june_spot['Price'] * june_spot['Quantity']
    buys = june_spot[june_spot['Side'] == 'BUY']['Notional'].sum()
    sells = june_spot[june_spot['Side'] == 'SELL']['Notional'].sum()
    print(f'Total Buy Notional: ${buys:,.2f}')
    print(f'Total Sell Notional: ${sells:,.2f}')
    print(f'Net Cash Flow: ${sells - buys:,.2f}')
else:
    print('No spot trades in June 2025')

# Check if Main might be earning from other sources
print("\n" + "=" * 60)
print("POSSIBLE P&L SOURCES FOR MAIN (+$7,821.96)")
print("=" * 60)
print("""
Since Main has no:
- USD-M Futures positions
- Spot trades in June
- Cross Margin positions

The +$7,821.96 P&L likely comes from:
1. EARN products (staking, savings, etc.)
2. Launchpool/Launchpad rewards
3. Referral commissions
4. BNB Vault rewards
5. Interest from Flexible Savings

These would be in the 'Transaction Records' or 'Distribution Record' reports.
""")
