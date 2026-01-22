"""
Calculate Strategy 1's Realized P&L for June 2025 using FIFO
"""
import pandas as pd
from collections import defaultdict

# Load full UM Futures trading history
print("Loading trading data...")
um_trading = pd.read_csv(r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\Raw Files\Trading Reports\Trading_Report_UM_Futures_20200101-20260120\69d67dea-f72c-11f0-959f-0a8dd44a981d-1.csv')

STRATEGY1_UID = 1017364010

strat1 = um_trading[um_trading['User ID'] == STRATEGY1_UID].copy()
strat1['Time'] = pd.to_datetime(strat1['Insert Time'])
strat1 = strat1.sort_values('Time')

print(f'Strategy 1 total UM Futures trades: {len(strat1)}')
print(f'Date range: {strat1["Time"].min()} to {strat1["Time"].max()}')
print()

# Show all-time summary by symbol
by_symbol = strat1.groupby(['Symbol', 'Side']).agg({
    'Quantity': 'sum',
    'Trade ID': 'count'
}).rename(columns={'Trade ID': 'Trade Count'})

print('ALL-TIME TRADES BY SYMBOL AND SIDE:')
print(by_symbol.to_string())
print()

# Now calculate realized P&L using FIFO for June 2025 closures
print("=" * 70)
print("CALCULATING REALIZED P&L FOR JUNE 2025 (FIFO METHOD)")
print("=" * 70)

# Get trades before July 2025 (to build position) and June exits
pre_july = strat1[strat1['Time'] < '2025-07-01']

# Process per symbol
symbols = ['TAOUSDT', 'ARBUSDT', 'NEOUSDT', 'ETHUSDT']
total_realized_pnl = 0

for symbol in symbols:
    sym_trades = pre_july[pre_july['Symbol'] == symbol].copy()
    
    if len(sym_trades) == 0:
        continue
    
    print(f"\n{'='*60}")
    print(f"SYMBOL: {symbol}")
    print(f"{'='*60}")
    
    # FIFO queue: list of (qty, price) tuples for long positions
    fifo_queue = []
    realized_pnl = 0
    
    for _, trade in sym_trades.iterrows():
        qty = trade['Quantity']
        price = trade['Price']
        side = trade['Side']
        time = trade['Time']
        
        if side == 'BUY':
            # Opening/adding to long position
            fifo_queue.append({'qty': qty, 'price': price, 'time': time})
        
        elif side == 'SELL':
            # Closing long position - match with FIFO
            remaining_to_close = qty
            
            while remaining_to_close > 0 and fifo_queue:
                oldest_lot = fifo_queue[0]
                
                if oldest_lot['qty'] <= remaining_to_close:
                    # Close entire lot
                    pnl = (price - oldest_lot['price']) * oldest_lot['qty']
                    realized_pnl += pnl
                    
                    if time >= pd.Timestamp('2025-06-01'):
                        print(f"  CLOSE: {oldest_lot['qty']:.4f} @ {price:.4f} (entry: {oldest_lot['price']:.4f}) = ${pnl:,.2f}")
                    
                    remaining_to_close -= oldest_lot['qty']
                    fifo_queue.pop(0)
                else:
                    # Partial close
                    pnl = (price - oldest_lot['price']) * remaining_to_close
                    realized_pnl += pnl
                    
                    if time >= pd.Timestamp('2025-06-01'):
                        print(f"  CLOSE: {remaining_to_close:.4f} @ {price:.4f} (entry: {oldest_lot['price']:.4f}) = ${pnl:,.2f}")
                    
                    oldest_lot['qty'] -= remaining_to_close
                    remaining_to_close = 0
    
    # June realized only
    june_trades = sym_trades[(sym_trades['Time'] >= '2025-06-01') & (sym_trades['Side'] == 'SELL')]
    june_qty = june_trades['Quantity'].sum() if len(june_trades) > 0 else 0
    
    print(f"\n  {symbol} Summary:")
    print(f"    June exits: {june_qty:,.4f}")
    print(f"    Remaining position: {sum(lot['qty'] for lot in fifo_queue):,.4f}")
    
    total_realized_pnl += realized_pnl

print("\n" + "=" * 70)
print("TOTAL REALIZED P&L FROM JUNE CLOSURES")
print("=" * 70)

# Recalculate just for June
june_realized = 0
for symbol in symbols:
    sym_trades = pre_july[pre_july['Symbol'] == symbol].copy()
    
    if len(sym_trades) == 0:
        continue
    
    fifo_queue = []
    
    for _, trade in sym_trades.iterrows():
        qty = trade['Quantity']
        price = trade['Price']
        side = trade['Side']
        time = trade['Time']
        is_june = time >= pd.Timestamp('2025-06-01')
        
        if side == 'BUY':
            fifo_queue.append({'qty': qty, 'price': price})
        
        elif side == 'SELL':
            remaining = qty
            
            while remaining > 0 and fifo_queue:
                lot = fifo_queue[0]
                
                close_qty = min(lot['qty'], remaining)
                pnl = (price - lot['price']) * close_qty
                
                if is_june:
                    june_realized += pnl
                
                if lot['qty'] <= remaining:
                    remaining -= lot['qty']
                    fifo_queue.pop(0)
                else:
                    lot['qty'] -= remaining
                    remaining = 0

print(f"\nJune 2025 Realized P&L: ${june_realized:,.2f}")

# Add funding and fees
funding = -47.20
fees = -4.47  # negative = rebate

print(f"Funding Payments:       ${funding:,.2f}")
print(f"Fee Rebates:            ${fees:,.2f}")
print(f"                        ---------------")
total = june_realized + funding + fees
print(f"CALCULATED TOTAL:       ${total:,.2f}")
print(f"PDF P&L:                $-5,860.63")
print(f"DIFFERENCE:             ${-5860.63 - total:,.2f}")
