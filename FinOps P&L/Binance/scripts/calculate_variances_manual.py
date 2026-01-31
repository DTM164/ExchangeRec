"""
Manually calculate what variances would appear when Excel evaluates formulas
"""
from openpyxl import load_workbook
import pandas as pd

path = r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\01. January\Binance_Quantity_Walk_Jan2025.xlsx'
wb = load_workbook(path, data_only=False)

# Load raw data into dataframes for calculation
print('Loading raw data...')

# Statements
ws_stmt = wb['Raw - Statements']
stmt_data = []
for row in range(4, ws_stmt.max_row + 1):
    stmt_data.append({
        'Account': ws_stmt.cell(row=row, column=2).value,
        'Date': str(ws_stmt.cell(row=row, column=3).value),
        'Asset': ws_stmt.cell(row=row, column=4).value,
        'Total': float(ws_stmt.cell(row=row, column=5).value or 0)
    })
stmt_df = pd.DataFrame(stmt_data)
print(f'  Statements: {len(stmt_df)} rows')

# Deposits
ws_dep = wb['Raw - Deposits']
dep_data = []
for row in range(4, ws_dep.max_row + 1):
    dep_data.append({
        'Account': ws_dep.cell(row=row, column=2).value,
        'Asset': ws_dep.cell(row=row, column=4).value,
        'Amount': float(ws_dep.cell(row=row, column=5).value or 0)
    })
dep_df = pd.DataFrame(dep_data)
print(f'  Deposits: {len(dep_df)} rows')

# Withdrawals  
ws_wd = wb['Raw - Withdrawals']
wd_data = []
for row in range(4, ws_wd.max_row + 1):
    wd_data.append({
        'Account': ws_wd.cell(row=row, column=2).value,
        'Asset': ws_wd.cell(row=row, column=4).value,
        'Amount': float(ws_wd.cell(row=row, column=5).value or 0)
    })
wd_df = pd.DataFrame(wd_data)
print(f'  Withdrawals: {len(wd_df)} rows')

# Transfers
ws_xfer = wb['Raw - Transfers']
xfer_data = []
for row in range(4, ws_xfer.max_row + 1):
    xfer_data.append({
        'From': ws_xfer.cell(row=row, column=2).value,  # From Name
        'To': ws_xfer.cell(row=row, column=4).value,    # To Name
        'Coin': ws_xfer.cell(row=row, column=6).value,
        'Amount': float(ws_xfer.cell(row=row, column=7).value or 0)
    })
xfer_df = pd.DataFrame(xfer_data)
print(f'  Transfers: {len(xfer_df)} rows')

# Spot Trades
ws_trade = wb['Raw - Spot Trades']
trade_data = []
for row in range(4, ws_trade.max_row + 1):
    trade_data.append({
        'Account': ws_trade.cell(row=row, column=2).value,
        'Base': ws_trade.cell(row=row, column=8).value,
        'Quote': ws_trade.cell(row=row, column=9).value,
        'BaseChange': float(ws_trade.cell(row=row, column=10).value or 0),
        'QuoteChange': float(ws_trade.cell(row=row, column=11).value or 0),
        'Commission': float(ws_trade.cell(row=row, column=12).value or 0),
        'CommissionAsset': ws_trade.cell(row=row, column=13).value
    })
trade_df = pd.DataFrame(trade_data)
print(f'  Spot Trades: {len(trade_df)} rows')

# Pricing
ws_price = wb['Pricing']
price_data = {}
for row in range(13, ws_price.max_row + 1):
    token = ws_price.cell(row=row, column=1).value
    price_feb1 = ws_price.cell(row=row, column=4).value  # Column D = 2025-02-01
    if token and price_feb1:
        price_data[token] = float(price_feb1)
print(f'  Prices: {len(price_data)} tokens')

# Get Full Detail combos
ws_detail = wb['Full Detail']
combos = []
for row in range(8, 40):
    acct = ws_detail.cell(row=row, column=1).value
    token = ws_detail.cell(row=row, column=3).value
    if acct and token:
        combos.append((acct, token))

print(f'\n{"="*100}')
print('MANUAL VARIANCE CALCULATION')
print('='*100)
print(f'\n{"Account":<25} {"Token":<8} {"Opening":>14} {"Deps":>12} {"Wdls":>12} {"XferIn":>12} {"XferOut":>12} {"SpotNet":>14} {"Expected":>14} {"Actual":>14} {"Variance":>14} {"VarUSD":>12}')
print('-'*165)

total_variance_usd = 0
variance_rows = []

for acct, token in combos:
    # Opening balance (Jan 1)
    opening = stmt_df[(stmt_df['Account'] == acct) & (stmt_df['Asset'] == token) & (stmt_df['Date'] == '20250101')]['Total'].sum()
    
    # Closing/Actual balance (Feb 1)
    actual = stmt_df[(stmt_df['Account'] == acct) & (stmt_df['Asset'] == token) & (stmt_df['Date'] == '20250201')]['Total'].sum()
    
    # Deposits
    deposits = dep_df[(dep_df['Account'] == acct) & (dep_df['Asset'] == token)]['Amount'].sum()
    
    # Withdrawals (negative)
    withdrawals = wd_df[(wd_df['Account'] == acct) & (wd_df['Asset'] == token)]['Amount'].sum()
    
    # Transfers In
    xfer_in = xfer_df[(xfer_df['To'] == acct) & (xfer_df['Coin'] == token)]['Amount'].sum()
    
    # Transfers Out
    xfer_out = xfer_df[(xfer_df['From'] == acct) & (xfer_df['Coin'] == token)]['Amount'].sum()
    
    # Spot trades - base asset
    base_change = trade_df[(trade_df['Account'] == acct) & (trade_df['Base'] == token)]['BaseChange'].sum()
    # Spot trades - quote asset
    quote_change = trade_df[(trade_df['Account'] == acct) & (trade_df['Quote'] == token)]['QuoteChange'].sum()
    # Fees
    fees = trade_df[(trade_df['Account'] == acct) & (trade_df['CommissionAsset'] == token)]['Commission'].sum()
    
    spot_net = base_change + quote_change - fees
    
    # Expected = Opening + Deposits - Withdrawals + XferIn - XferOut + SpotNet
    expected = opening + deposits - withdrawals + xfer_in - xfer_out + spot_net
    
    # Variance
    variance = actual - expected
    
    # Price
    price = price_data.get(token, 0)
    if token in ['USDT', 'USDC', 'BUSD', 'FDUSD']:
        price = 1.0
    
    variance_usd = variance * price
    total_variance_usd += variance_usd
    
    if abs(variance) > 0.00001:
        variance_rows.append({
            'acct': acct, 'token': token, 'opening': opening, 'deposits': deposits,
            'withdrawals': withdrawals, 'xfer_in': xfer_in, 'xfer_out': xfer_out,
            'spot_net': spot_net, 'expected': expected, 'actual': actual,
            'variance': variance, 'variance_usd': variance_usd
        })
    
    # Only print rows with variance
    if abs(variance) > 0.00001:
        print(f'{acct:<25} {token:<8} {opening:>14.6f} {deposits:>12.6f} {withdrawals:>12.6f} {xfer_in:>12.6f} {xfer_out:>12.6f} {spot_net:>14.6f} {expected:>14.6f} {actual:>14.6f} {variance:>14.8f} ${variance_usd:>10.2f}')

print('-'*165)
print(f'\nTotal Variance USD: ${total_variance_usd:,.2f}')
print(f'Rows with variance: {len(variance_rows)}')

# Detailed breakdown for variances
if variance_rows:
    print('\n' + '='*100)
    print('DETAILED VARIANCE ANALYSIS')
    print('='*100)
    
    for v in variance_rows:
        print(f'\n--- {v["acct"]} / {v["token"]} ---')
        print(f'  Opening (Jan 1):     {v["opening"]:>18.8f}')
        print(f'  + Deposits:          {v["deposits"]:>18.8f}')
        print(f'  - Withdrawals:       {v["withdrawals"]:>18.8f}')
        print(f'  + Transfers In:      {v["xfer_in"]:>18.8f}')
        print(f'  - Transfers Out:     {v["xfer_out"]:>18.8f}')
        print(f'  + Spot Net:          {v["spot_net"]:>18.8f}')
        print(f'  ------------------------------------------')
        print(f'  = Expected:          {v["expected"]:>18.8f}')
        print(f'  vs Actual (Feb 1):   {v["actual"]:>18.8f}')
        print(f'  = VARIANCE:          {v["variance"]:>18.8f}')
        print(f'  = VARIANCE USD:      ${v["variance_usd"]:>17.2f}')
