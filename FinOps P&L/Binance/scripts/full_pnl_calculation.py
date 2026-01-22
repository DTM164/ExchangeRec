"""
Full P&L Calculation for HFT Hedge Account - June 2025
Using FIFO method to calculate realized P&L
"""

import pandas as pd
from datetime import datetime

# Load all futures trades
df = pd.read_csv(r'C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Binance\data\raw\trading_reports\Trading_Report_UM_Futures_20200101-20260120.csv')
df['Insert Time'] = pd.to_datetime(df['Insert Time'])
df['Trade Value'] = df['Price'] * df['Quantity']

# HFT only, sorted by time
hft = df[df['User ID'] == 907085415].sort_values('Insert Time').copy()

print('=' * 80)
print('FULL P&L RECONSTRUCTION - HFT HEDGE ACCOUNT')
print('Using FIFO (First In, First Out) Method')
print('=' * 80)

# Track position using FIFO
position = 0
long_lots = []  # List of (qty, price) for long positions
short_lots = []  # List of (qty, price) for short positions

# June boundaries
JUNE_START = datetime(2025, 6, 1)
JUNE_END = datetime(2025, 6, 30, 23, 59, 59)
MAY_END = datetime(2025, 5, 31, 23, 59, 59)

june_realized_pnl = 0
pre_june_realized_pnl = 0
position_at_may_end = 0
entry_cost_at_may_end = 0

print('\n=== TRADE-BY-TRADE RECONSTRUCTION ===\n')

for idx, (_, trade) in enumerate(hft.iterrows()):
    qty = trade['Quantity']
    price = trade['Price']
    side = trade['Side']
    time = trade['Insert Time']
    symbol = trade['Symbol']
    
    realized = 0
    
    if side == 'BUY':
        # Buying - either closing shorts or opening longs
        remaining = qty
        
        # First, close any short positions (FIFO)
        while remaining > 0 and short_lots:
            short_qty, short_price = short_lots[0]
            
            if short_qty <= remaining:
                # Close entire short lot
                realized += short_qty * (short_price - price)  # Short P&L: entry - exit
                remaining -= short_qty
                short_lots.pop(0)
            else:
                # Partial close
                realized += remaining * (short_price - price)
                short_lots[0] = (short_qty - remaining, short_price)
                remaining = 0
        
        # Any remaining qty opens new long position
        if remaining > 0:
            long_lots.append((remaining, price))
        
        position += qty
        
    else:  # SELL
        # Selling - either closing longs or opening shorts
        remaining = qty
        
        # First, close any long positions (FIFO)
        while remaining > 0 and long_lots:
            long_qty, long_price = long_lots[0]
            
            if long_qty <= remaining:
                # Close entire long lot
                realized += long_qty * (price - long_price)  # Long P&L: exit - entry
                remaining -= long_qty
                long_lots.pop(0)
            else:
                # Partial close
                realized += remaining * (price - long_price)
                long_lots[0] = (long_qty - remaining, long_price)
                remaining = 0
        
        # Any remaining qty opens new short position
        if remaining > 0:
            short_lots.append((remaining, price))
        
        position -= qty
    
    # Track by period
    if time <= MAY_END:
        pre_june_realized_pnl += realized
        position_at_may_end = position
    elif time <= JUNE_END:
        june_realized_pnl += realized
        
        # Print June trades
        print(f'{time.strftime("%Y-%m-%d %H:%M")} | {side:4} | {qty:8.4f} {symbol[:3]} @ ${price:>10,.2f} | Realized: ${realized:>12,.2f} | Position: {position:>8.4f}')

# Position at end of June
position_at_june_end = position

# Calculate unrealized P&L
# We need actual prices - let's get them from the trade data if possible
# For ETH, use the last June trade price and estimate June 30 price

# Get ETH price at June 30 (approximate from data)
eth_trades_late_june = df[(df['Symbol'] == 'ETHUSDT') & 
                          (df['Insert Time'] >= datetime(2025, 6, 28)) & 
                          (df['Insert Time'] <= datetime(2025, 6, 30))]
if len(eth_trades_late_june) > 0:
    eth_june_30 = eth_trades_late_june['Price'].mean()
else:
    eth_june_30 = 3500  # Estimate

# Get ETH price at May 31
eth_trades_late_may = df[(df['Symbol'] == 'ETHUSDT') & 
                         (df['Insert Time'] >= datetime(2025, 5, 29)) & 
                         (df['Insert Time'] <= datetime(2025, 5, 31))]
if len(eth_trades_late_may) > 0:
    eth_may_31 = eth_trades_late_may['Price'].mean()
else:
    eth_may_31 = 2500  # Estimate

print('\n' + '=' * 80)
print('P&L SUMMARY')
print('=' * 80)

print(f'\n=== POSITION TRACKING ===')
print(f'Position at May 31:  {position_at_may_end:>10.4f} ETH')
print(f'Position at June 30: {position_at_june_end:>10.4f} ETH')
print(f'Net Change:          {position_at_june_end - position_at_may_end:>10.4f} ETH')

print(f'\n=== REALIZED P&L (from closed positions) ===')
print(f'June Realized P&L:   ${june_realized_pnl:>12,.2f}')

print(f'\n=== UNREALIZED P&L (mark-to-market) ===')
print(f'ETH Price May 31:    ${eth_may_31:>12,.2f}')
print(f'ETH Price June 30:   ${eth_june_30:>12,.2f}')

# Calculate unrealized at each month end
# May 31: position_at_may_end ETH valued at eth_may_31
# June 30: position_at_june_end ETH valued at eth_june_30

# For long positions at May 31
if long_lots:
    long_qty = sum([q for q, p in long_lots])
    long_avg_entry = sum([q * p for q, p in long_lots]) / long_qty if long_qty > 0 else 0
    unrealized_long = long_qty * (eth_june_30 - long_avg_entry)
    print(f'Long Position:       {long_qty:>10.4f} ETH @ avg ${long_avg_entry:,.2f}')
    print(f'Unrealized Long P&L: ${unrealized_long:>12,.2f}')
else:
    unrealized_long = 0
    print(f'Long Position:       None')

if short_lots:
    short_qty = sum([q for q, p in short_lots])
    short_avg_entry = sum([q * p for q, p in short_lots]) / short_qty if short_qty > 0 else 0
    unrealized_short = short_qty * (short_avg_entry - eth_june_30)  # Short P&L: entry - current
    print(f'Short Position:      {short_qty:>10.4f} ETH @ avg ${short_avg_entry:,.2f}')
    print(f'Unrealized Short P&L: ${unrealized_short:>12,.2f}')
else:
    unrealized_short = 0
    print(f'Short Position:      None')

total_unrealized = unrealized_long + unrealized_short

# Fees
june_fees = hft[(hft['Insert Time'] >= JUNE_START) & (hft['Insert Time'] <= JUNE_END)]['Fee'].sum()

print(f'\n=== FEE REBATES ===')
print(f'June Fee Rebates:    ${-june_fees:>12,.2f}')

print(f'\n=== TOTAL CALCULATED P&L ===')
calculated_pnl = june_realized_pnl + total_unrealized + (-june_fees)
print(f'Realized P&L:        ${june_realized_pnl:>12,.2f}')
print(f'Unrealized Change:   ${total_unrealized:>12,.2f}')
print(f'Fee Rebates:         ${-june_fees:>12,.2f}')
print(f'                     {"-" * 15}')
print(f'CALCULATED TOTAL:    ${calculated_pnl:>12,.2f}')

print(f'\n=== COMPARISON TO PDF ===')
pdf_pnl = 39604.13
print(f'PDF P&L:             ${pdf_pnl:>12,.2f}')
print(f'Calculated P&L:      ${calculated_pnl:>12,.2f}')
print(f'Difference:          ${pdf_pnl - calculated_pnl:>12,.2f}')

if abs(pdf_pnl - calculated_pnl) < 1000:
    print(f'\nSTATUS: CLOSE MATCH - Difference likely due to:')
    print(f'  - Funding payments (not in trade data)')
    print(f'  - Price estimation differences')
else:
    print(f'\nSTATUS: SIGNIFICANT DIFFERENCE - Needs investigation')
    print(f'  - Funding payments may be substantial')
    print(f'  - Price data may need verification')
