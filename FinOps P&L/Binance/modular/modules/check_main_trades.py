"""Check if Main account has spot trades"""
import pandas as pd

trades = pd.read_csv(r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\01. January\Raw Files\activity_trades_spot.csv')
main_trades = trades[trades['User ID'] == 35343395]
print(f'Main spot trades: {len(main_trades)} rows')
if len(main_trades) > 0:
    print(main_trades[['Symbol', 'Side', 'Quantity', 'Price']].head(20))
else:
    print(f'All User IDs in spot trades: {trades["User ID"].unique()}')
