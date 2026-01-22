"""
Spot check Main and Strategy 1 accounts for June 2025
"""
import pandas as pd

# UIDs
MAIN_UID = 35343395
STRATEGY1_UID = 1017364010

# PDF P&L values
PDF_MAIN = 7821.96
PDF_STRATEGY1 = -5860.63

print("=" * 80)
print("SPOT CHECK: MAIN & STRATEGY 1 - JUNE 2025")
print("=" * 80)

# Load all data sources
print("\nLoading data sources...")

# 1. Funding Fee
funding_df = pd.read_csv(r'C:\Users\DanPeterson\Downloads\funding_fee_temp\4ebffdc0-f735-11f0-969e-0e3291b69067-1.csv')
funding_df['Datetime'] = pd.to_datetime(funding_df['Datetime'])

# 2. UM Futures Trading
um_trading = pd.read_csv(r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\Raw Files\Trading Reports\Trading_Report_UM_Futures_20200101-20260120\69d67dea-f72c-11f0-959f-0a8dd44a981d-1.csv')
um_trading['Time'] = pd.to_datetime(um_trading['Insert Time'])

# 3. Spot Trading
spot_trading = pd.read_csv(r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\Raw Files\Trading Reports\Trading_Report_Spot_20200101-20260120\fa646a4e-f70d-11f0-91e9-069f3b29e123-1.csv')
spot_trading['Time'] = pd.to_datetime(spot_trading['Insert Time'])

# 4. Cross Margin Trading
cross_margin = pd.read_csv(r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\Raw Files\Trading Reports\Trading_Report_Cross_Margin_20200101-20260120\65b35e72-f72c-11f0-a59e-06a0ac25cdaf-1.csv')
cross_margin['Time'] = pd.to_datetime(cross_margin['Insert Time'])

print("Data loaded!")

def analyze_account(uid, account_name, pdf_pnl):
    print(f"\n{'='*80}")
    print(f"ACCOUNT: {account_name} (UID: {uid})")
    print(f"PDF P&L: ${pdf_pnl:,.2f}")
    print(f"{'='*80}")
    
    # Filter June 2025
    june_start = '2025-06-01'
    june_end = '2025-07-01'
    
    # 1. FUNDING
    acct_funding = funding_df[funding_df['User ID'] == uid]
    june_funding = acct_funding[(acct_funding['Datetime'] >= june_start) & (acct_funding['Datetime'] < june_end)]
    funding_total = june_funding['Funding Fee'].sum() if len(june_funding) > 0 else 0
    
    print(f"\n1. FUNDING PAYMENTS")
    print(f"   Records: {len(june_funding)}")
    print(f"   Total: ${funding_total:,.2f}")
    if len(june_funding) > 0:
        by_symbol = june_funding.groupby('Symbol')['Funding Fee'].sum()
        for sym, val in by_symbol.items():
            print(f"     {sym}: ${val:,.2f}")
    
    # 2. UM FUTURES TRADING
    acct_um = um_trading[um_trading['User ID'] == uid]
    june_um = acct_um[(acct_um['Time'] >= june_start) & (acct_um['Time'] < june_end)]
    um_fees = june_um['Fee'].sum() if len(june_um) > 0 else 0
    
    print(f"\n2. USD-M FUTURES TRADING")
    print(f"   Trades: {len(june_um)}")
    print(f"   Fees/Rebates: ${um_fees:,.2f}")
    if len(june_um) > 0:
        by_side = june_um.groupby('Side').agg({'Quantity': 'sum', 'Fee': 'sum'})
        print(f"   By Side:")
        for side, row in by_side.iterrows():
            print(f"     {side}: {row['Quantity']:,.2f} qty, ${row['Fee']:,.2f} fees")
    
    # 3. SPOT TRADING
    acct_spot = spot_trading[spot_trading['User ID'] == uid]
    june_spot = acct_spot[(acct_spot['Time'] >= june_start) & (acct_spot['Time'] < june_end)]
    spot_fees = june_spot['Fee'].sum() if len(june_spot) > 0 else 0
    
    print(f"\n3. SPOT TRADING")
    print(f"   Trades: {len(june_spot)}")
    print(f"   Fees: ${spot_fees:,.2f}")
    if len(june_spot) > 0:
        by_side = june_spot.groupby('Side').agg({'Quantity': 'sum', 'Fee': 'sum'})
        print(f"   By Side:")
        for side, row in by_side.iterrows():
            print(f"     {side}: {row['Quantity']:,.2f} qty, ${row['Fee']:,.2f} fees")
    
    # 4. CROSS MARGIN TRADING
    acct_cm = cross_margin[cross_margin['User ID'] == uid]
    june_cm = acct_cm[(acct_cm['Time'] >= june_start) & (acct_cm['Time'] < june_end)]
    cm_fees = june_cm['Fee'].sum() if len(june_cm) > 0 else 0
    
    print(f"\n4. CROSS MARGIN TRADING")
    print(f"   Trades: {len(june_cm)}")
    print(f"   Fees: ${cm_fees:,.2f}")
    
    # SUMMARY
    total_funding = funding_total
    total_fees = um_fees + spot_fees + cm_fees
    calculated = total_funding + total_fees
    
    print(f"\n{'='*60}")
    print(f"SUMMARY")
    print(f"{'='*60}")
    print(f"Funding:           ${total_funding:,.2f}")
    print(f"Trading Fees:      ${total_fees:,.2f}")
    print(f"                   ---------------")
    print(f"CALCULATED:        ${calculated:,.2f}")
    print(f"PDF P&L:           ${pdf_pnl:,.2f}")
    print(f"DIFFERENCE:        ${pdf_pnl - calculated:,.2f}")
    
    return {
        'funding': total_funding,
        'um_fees': um_fees,
        'spot_fees': spot_fees,
        'cm_fees': cm_fees,
        'calculated': calculated,
        'pdf': pdf_pnl,
        'diff': pdf_pnl - calculated
    }

# Analyze both accounts
main_result = analyze_account(MAIN_UID, "Main", PDF_MAIN)
strat1_result = analyze_account(STRATEGY1_UID, "Strategy 1", PDF_STRATEGY1)

print("\n" + "="*80)
print("OVERALL SUMMARY")
print("="*80)
print(f"\nMain:       Calculated ${main_result['calculated']:,.2f} vs PDF ${main_result['pdf']:,.2f} = Diff ${main_result['diff']:,.2f}")
print(f"Strategy 1: Calculated ${strat1_result['calculated']:,.2f} vs PDF ${strat1_result['pdf']:,.2f} = Diff ${strat1_result['diff']:,.2f}")
