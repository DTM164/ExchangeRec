import pandas as pd
from datetime import datetime

df = pd.read_csv(r'C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Binance\data\raw\trading_reports\Trading_Report_UM_Futures_20200101-20260120.csv')
df['Insert Time'] = pd.to_datetime(df['Insert Time'])

hft = df[df['User ID'] == 907085415].sort_values('Insert Time')

# Only trades up to June 30
JUNE_END = datetime(2025, 6, 30, 23, 59, 59)
MAY_END = datetime(2025, 5, 31, 23, 59, 59)
JUNE_START = datetime(2025, 6, 1)

hft_to_june = hft[hft['Insert Time'] <= JUNE_END]
hft_to_may = hft[hft['Insert Time'] <= MAY_END]

print(f'Total HFT trades through June 30: {len(hft_to_june)}')
print(f'Total HFT trades through May 31: {len(hft_to_may)}')

# Position at May 31
buys_may = hft_to_may[hft_to_may['Side'] == 'BUY']['Quantity'].sum()
sells_may = hft_to_may[hft_to_may['Side'] == 'SELL']['Quantity'].sum()
pos_may = buys_may - sells_may
print(f'\nPosition at May 31: {pos_may:.4f} ETH')

# Position at June 30
buys_june = hft_to_june[hft_to_june['Side'] == 'BUY']['Quantity'].sum()
sells_june = hft_to_june[hft_to_june['Side'] == 'SELL']['Quantity'].sum()
pos_june = buys_june - sells_june
print(f'Position at June 30: {pos_june:.4f} ETH')

# June trades only
june_trades = hft[(hft['Insert Time'] >= JUNE_START) & (hft['Insert Time'] <= JUNE_END)]
print(f'\nJune trades: {len(june_trades)}')
print(june_trades[['Insert Time', 'Symbol', 'Side', 'Price', 'Quantity', 'Fee']].to_string())

# What they bought/sold in June
june_buys = june_trades[june_trades['Side'] == 'BUY']['Quantity'].sum()
june_sells = june_trades[june_trades['Side'] == 'SELL']['Quantity'].sum()
print(f'\nJune Activity:')
print(f'  Bought: {june_buys:.4f} ETH')
print(f'  Sold: {june_sells:.4f} ETH')
print(f'  Net: {june_buys - june_sells:.4f} ETH')

# Now let's trace the FIFO for June only
print('\n=== FIFO P&L CALCULATION ===')

# Build entry lots from all trades before June
long_lots = []
short_lots = []
position = 0

for _, trade in hft_to_may.iterrows():
    qty = trade['Quantity']
    price = trade['Price']
    side = trade['Side']
    
    if side == 'BUY':
        remaining = qty
        # Close shorts first
        while remaining > 0 and short_lots:
            short_qty, short_price = short_lots[0]
            if short_qty <= remaining:
                remaining -= short_qty
                short_lots.pop(0)
            else:
                short_lots[0] = (short_qty - remaining, short_price)
                remaining = 0
        if remaining > 0:
            long_lots.append((remaining, price))
        position += qty
    else:  # SELL
        remaining = qty
        # Close longs first
        while remaining > 0 and long_lots:
            long_qty, long_price = long_lots[0]
            if long_qty <= remaining:
                remaining -= long_qty
                long_lots.pop(0)
            else:
                long_lots[0] = (long_qty - remaining, long_price)
                remaining = 0
        if remaining > 0:
            short_lots.append((remaining, price))
        position -= qty

print(f'\nPosition at May 31 (verified): {position:.4f} ETH')
print(f'Long lots entering June:')
for qty, price in long_lots:
    print(f'  {qty:.4f} ETH @ ${price:,.2f}')
print(f'Short lots entering June:')
for qty, price in short_lots:
    print(f'  {qty:.4f} ETH @ ${price:,.2f}')

# Now process June trades
june_realized = 0
print(f'\n=== JUNE TRADES P&L ===')
for _, trade in june_trades.iterrows():
    qty = trade['Quantity']
    price = trade['Price']
    side = trade['Side']
    time = trade['Insert Time']
    realized = 0
    
    if side == 'SELL':
        remaining = qty
        # Close longs first (FIFO)
        while remaining > 0 and long_lots:
            long_qty, long_price = long_lots[0]
            close_qty = min(long_qty, remaining)
            pnl = close_qty * (price - long_price)
            realized += pnl
            print(f'  Closing {close_qty:.4f} long @ entry ${long_price:,.2f}, exit ${price:,.2f} = ${pnl:,.2f}')
            
            if long_qty <= remaining:
                remaining -= long_qty
                long_lots.pop(0)
            else:
                long_lots[0] = (long_qty - remaining, long_price)
                remaining = 0
        
        # Any remaining opens short
        if remaining > 0:
            short_lots.append((remaining, price))
            print(f'  Opening {remaining:.4f} short @ ${price:,.2f}')
        
        position -= qty
        june_realized += realized

print(f'\nJune Realized P&L: ${june_realized:,.2f}')
print(f'Position at June 30: {position:.4f} ETH')

# Unrealized
print(f'\nRemaining lots at June 30:')
print(f'Long lots: {long_lots}')
print(f'Short lots: {short_lots}')

# Get ETH prices
eth_june = df[(df['Symbol'] == 'ETHUSDT') & (df['Insert Time'] >= datetime(2025, 6, 28)) & (df['Insert Time'] <= datetime(2025, 6, 30))]
eth_may = df[(df['Symbol'] == 'ETHUSDT') & (df['Insert Time'] >= datetime(2025, 5, 29)) & (df['Insert Time'] <= datetime(2025, 5, 31))]
print(f'\nETH prices in late June: {eth_june["Price"].mean() if len(eth_june) > 0 else "No data"}')
print(f'ETH prices in late May: {eth_may["Price"].mean() if len(eth_may) > 0 else "No data"}')

# Calculate unrealized
if short_lots:
    short_qty = sum([q for q, p in short_lots])
    short_avg = sum([q * p for q, p in short_lots]) / short_qty
    # For short, we need current price to calculate unrealized
    # Unrealized = Entry Price - Current Price (for short)
    current = 2500  # Approximate ETH price at June 30
    unrealized = short_qty * (short_avg - current)
    print(f'\nShort Position: {short_qty:.4f} ETH @ avg ${short_avg:,.2f}')
    print(f'Current Price (est): ${current:,.2f}')
    print(f'Unrealized P&L: ${unrealized:,.2f}')
else:
    unrealized = 0

# Fees
fees = june_trades['Fee'].sum()
print(f'\nFee Rebates: ${-fees:.2f}')

print(f'\n=== TOTAL ===')
print(f'Realized:    ${june_realized:,.2f}')
print(f'Unrealized:  ${unrealized:,.2f}')
print(f'Fees:        ${-fees:.2f}')
print(f'Total:       ${june_realized + unrealized + (-fees):,.2f}')
print(f'\nPDF P&L:     $39,604.13')
