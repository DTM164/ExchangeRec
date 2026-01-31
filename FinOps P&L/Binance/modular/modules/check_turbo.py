import pandas as pd

stmt = pd.read_csv(r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\01. January\Raw Files\statement_cross_margin.csv')
turbo = stmt[stmt['Asset'] == 'TURBO']
print('TURBO in Cross Margin Statement:')
print(turbo.to_string())
print(f'\nTotal TURBO rows: {len(turbo)}')
dates = sorted(turbo['Date (UTC)'].unique())
print(f'Unique dates: {dates}')
