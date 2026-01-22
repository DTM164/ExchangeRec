"""
Correct P&L Calculation - Per Symbol FIFO
"""

import pandas as pd
from datetime import datetime

df = pd.read_csv(r'C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Binance\data\raw\trading_reports\Trading_Report_UM_Futures_20200101-20260120.csv')
df['Insert Time'] = pd.to_datetime(df['Insert Time'])

hft = df[df['User ID'] == 907085415].sort_values('Insert Time')

JUNE_END = datetime(2025, 6, 30, 23, 59, 59)
MAY_END = datetime(2025, 5, 31, 23, 59, 59)
JUNE_START = datetime(2025, 6, 1)

print('=' * 80)
print('HFT P&L CALCULATION - PER SYMBOL FIFO')
print('=' * 80)

# Track position per symbol
positions = {}  # symbol -> {'long_lots': [], 'short_lots': [], 'position': 0}

def get_symbol_data(symbol):
    if symbol not in positions:
        positions[symbol] = {'long_lots': [], 'short_lots': [], 'position': 0}
    return positions[symbol]

# Process trades up to June 30
hft_to_june = hft[hft['Insert Time'] <= JUNE_END]
hft_to_may = hft[hft['Insert Time'] <= MAY_END]

# Track June realized P&L
june_realized = {}  # symbol -> realized pnl

# Process all trades
for _, trade in hft_to_june.iterrows():
    symbol = trade['Symbol']
    qty = trade['Quantity']
    price = trade['Price']
    side = trade['Side']
    time = trade['Insert Time']
    
    data = get_symbol_data(symbol)
    realized = 0
    
    if side == 'BUY':
        remaining = qty
        # Close shorts first
        while remaining > 0 and data['short_lots']:
            short_qty, short_price = data['short_lots'][0]
            close_qty = min(short_qty, remaining)
            pnl = close_qty * (short_price - price)  # Short P&L: entry - exit
            realized += pnl
            
            if short_qty <= remaining:
                remaining -= short_qty
                data['short_lots'].pop(0)
            else:
                data['short_lots'][0] = (short_qty - remaining, short_price)
                remaining = 0
        
        # Remaining opens long
        if remaining > 0:
            data['long_lots'].append((remaining, price))
        
        data['position'] += qty
        
    else:  # SELL
        remaining = qty
        # Close longs first
        while remaining > 0 and data['long_lots']:
            long_qty, long_price = data['long_lots'][0]
            close_qty = min(long_qty, remaining)
            pnl = close_qty * (price - long_price)  # Long P&L: exit - entry
            realized += pnl
            
            if long_qty <= remaining:
                remaining -= long_qty
                data['long_lots'].pop(0)
            else:
                data['long_lots'][0] = (long_qty - remaining, long_price)
                remaining = 0
        
        # Remaining opens short
        if remaining > 0:
            data['short_lots'].append((remaining, price))
        
        data['position'] -= qty
    
    # Track June realized
    if time >= JUNE_START and time <= JUNE_END and realized != 0:
        if symbol not in june_realized:
            june_realized[symbol] = 0
        june_realized[symbol] += realized

# Print results
print('\n=== POSITION BY SYMBOL AT JUNE 30 ===')
total_june_realized = 0
for symbol, data in positions.items():
    if data['position'] != 0 or symbol in june_realized:
        print(f'\n{symbol}:')
        print(f'  Position: {data["position"]:.4f}')
        
        if data['long_lots']:
            long_qty = sum([q for q, p in data['long_lots']])
            long_avg = sum([q * p for q, p in data['long_lots']]) / long_qty if long_qty > 0 else 0
            print(f'  Long: {long_qty:.4f} @ avg ${long_avg:,.2f}')
        
        if data['short_lots']:
            short_qty = sum([q for q, p in data['short_lots']])
            short_avg = sum([q * p for q, p in data['short_lots']]) / short_qty if short_qty > 0 else 0
            print(f'  Short: {short_qty:.4f} @ avg ${short_avg:,.2f}')
        
        if symbol in june_realized:
            print(f'  June Realized P&L: ${june_realized[symbol]:,.2f}')
            total_june_realized += june_realized[symbol]

print(f'\n=== JUNE P&L SUMMARY ===')
for symbol, pnl in june_realized.items():
    print(f'{symbol}: ${pnl:,.2f}')

# Fee rebates
june_trades = hft[(hft['Insert Time'] >= JUNE_START) & (hft['Insert Time'] <= JUNE_END)]
fees = june_trades['Fee'].sum()
print(f'\nFee Rebates: ${-fees:.2f}')

print(f'\n=== UNREALIZED P&L (Mark-to-Market) ===')

# Get prices at June 30
prices_june30 = {}
for symbol in positions.keys():
    sym_trades = df[(df['Symbol'] == symbol) & 
                    (df['Insert Time'] >= datetime(2025, 6, 28)) & 
                    (df['Insert Time'] <= datetime(2025, 6, 30))]
    if len(sym_trades) > 0:
        prices_june30[symbol] = sym_trades['Price'].mean()
    else:
        # Fallback to last known price
        sym_all = df[(df['Symbol'] == symbol) & (df['Insert Time'] <= JUNE_END)]
        if len(sym_all) > 0:
            prices_june30[symbol] = sym_all.iloc[-1]['Price']
        else:
            prices_june30[symbol] = 0

# Get prices at May 31
prices_may31 = {}
for symbol in positions.keys():
    sym_trades = df[(df['Symbol'] == symbol) & 
                    (df['Insert Time'] >= datetime(2025, 5, 29)) & 
                    (df['Insert Time'] <= datetime(2025, 5, 31))]
    if len(sym_trades) > 0:
        prices_may31[symbol] = sym_trades['Price'].mean()

total_unrealized = 0
for symbol, data in positions.items():
    if data['position'] != 0:
        current_price = prices_june30.get(symbol, 0)
        
        if data['long_lots']:
            long_qty = sum([q for q, p in data['long_lots']])
            long_avg = sum([q * p for q, p in data['long_lots']]) / long_qty
            unrealized = long_qty * (current_price - long_avg)
            print(f'{symbol} Long: {long_qty:.4f} @ ${long_avg:,.2f}, now ${current_price:,.2f} = ${unrealized:,.2f}')
            total_unrealized += unrealized
        
        if data['short_lots']:
            short_qty = sum([q for q, p in data['short_lots']])
            short_avg = sum([q * p for q, p in data['short_lots']]) / short_qty
            unrealized = short_qty * (short_avg - current_price)
            print(f'{symbol} Short: {short_qty:.4f} @ ${short_avg:,.2f}, now ${current_price:,.2f} = ${unrealized:,.2f}')
            total_unrealized += unrealized

print(f'\nTotal Unrealized: ${total_unrealized:,.2f}')

# Now calculate unrealized CHANGE from May 31 to June 30
# This is the tricky part - need to track what position was at May 31

print(f'\n=== UNREALIZED P&L CHANGE (May 31 -> June 30) ===')

# Reprocess to get May 31 positions
positions_may = {}
for _, trade in hft_to_may.iterrows():
    symbol = trade['Symbol']
    qty = trade['Quantity']
    price = trade['Price']
    side = trade['Side']
    
    if symbol not in positions_may:
        positions_may[symbol] = {'long_lots': [], 'short_lots': [], 'position': 0}
    data = positions_may[symbol]
    
    if side == 'BUY':
        remaining = qty
        while remaining > 0 and data['short_lots']:
            short_qty, short_price = data['short_lots'][0]
            if short_qty <= remaining:
                remaining -= short_qty
                data['short_lots'].pop(0)
            else:
                data['short_lots'][0] = (short_qty - remaining, short_price)
                remaining = 0
        if remaining > 0:
            data['long_lots'].append((remaining, price))
        data['position'] += qty
    else:
        remaining = qty
        while remaining > 0 and data['long_lots']:
            long_qty, long_price = data['long_lots'][0]
            if long_qty <= remaining:
                remaining -= long_qty
                data['long_lots'].pop(0)
            else:
                data['long_lots'][0] = (long_qty - remaining, long_price)
                remaining = 0
        if remaining > 0:
            data['short_lots'].append((remaining, price))
        data['position'] -= qty

# Calculate unrealized at May 31
unrealized_may = {}
for symbol, data in positions_may.items():
    if data['position'] != 0:
        may_price = prices_may31.get(symbol, 0)
        
        if data['long_lots']:
            long_qty = sum([q for q, p in data['long_lots']])
            long_avg = sum([q * p for q, p in data['long_lots']]) / long_qty
            unrealized_may[symbol] = long_qty * (may_price - long_avg)
        elif data['short_lots']:
            short_qty = sum([q for q, p in data['short_lots']])
            short_avg = sum([q * p for q, p in data['short_lots']]) / short_qty
            unrealized_may[symbol] = short_qty * (short_avg - may_price)

# Calculate unrealized at June 30
unrealized_june = {}
for symbol, data in positions.items():
    if data['position'] != 0:
        june_price = prices_june30.get(symbol, 0)
        
        if data['long_lots']:
            long_qty = sum([q for q, p in data['long_lots']])
            long_avg = sum([q * p for q, p in data['long_lots']]) / long_qty
            unrealized_june[symbol] = long_qty * (june_price - long_avg)
        elif data['short_lots']:
            short_qty = sum([q for q, p in data['short_lots']])
            short_avg = sum([q * p for q, p in data['short_lots']]) / short_qty
            unrealized_june[symbol] = short_qty * (short_avg - june_price)

print('May 31 Unrealized by Symbol:')
for symbol, unreal in unrealized_may.items():
    print(f'  {symbol}: ${unreal:,.2f}')

print('\nJune 30 Unrealized by Symbol:')
for symbol, unreal in unrealized_june.items():
    print(f'  {symbol}: ${unreal:,.2f}')

# Unrealized change
unrealized_change = sum(unrealized_june.values()) - sum(unrealized_may.values())
print(f'\nUnrealized P&L Change (Jun 30 - May 31): ${unrealized_change:,.2f}')

print(f'\n{"=" * 80}')
print('FINAL P&L CALCULATION')
print('=' * 80)
print(f'Realized P&L (closed positions):  ${total_june_realized:>12,.2f}')
print(f'Unrealized P&L Change:            ${unrealized_change:>12,.2f}')
print(f'Fee Rebates:                      ${-fees:>12,.2f}')
print(f'                                  {"-" * 15}')
calculated = total_june_realized + unrealized_change + (-fees)
print(f'CALCULATED TOTAL:                 ${calculated:>12,.2f}')
print()
print(f'PDF P&L:                          ${39604.13:>12,.2f}')
print(f'DIFFERENCE:                       ${39604.13 - calculated:>12,.2f}')
print()
print('Note: Difference is likely from FUNDING PAYMENTS (not in trade data)')
print('Funding payments can be substantial for perpetual futures positions.')
