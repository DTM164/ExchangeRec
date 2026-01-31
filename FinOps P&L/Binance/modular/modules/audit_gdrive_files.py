"""
Audit G: Drive files to check what's been uploaded for each month.
"""
import os
from pathlib import Path

GDRIVE_2025 = Path(r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025')
GDRIVE_2026 = Path(r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2026')

MONTHS_2025 = ['01. January', '02. February', '03. March', '04. April', '05. May', '06. June', 
               '07. July', '08. August', '09. September', '10. October', '11. November', '12. December']
MONTHS_2026 = ['01. January']

def check_month(base_path, month_name):
    month_path = base_path / month_name
    raw_files_path = month_path / 'Raw Files'
    
    result = {
        'folder_exists': month_path.exists(),
        'raw_files_exists': raw_files_path.exists(),
        'raw_file_count': 0,
        'prices_exists': (month_path / 'prices.csv').exists(),
        'balances_exists': (month_path / 'balances.csv').exists(),
        'activities_exists': (month_path / 'activities.csv').exists()
    }
    
    if raw_files_path.exists():
        result['raw_file_count'] = len(list(raw_files_path.glob('*.csv')))
    
    return result

def main():
    print('=' * 90)
    print('  G: DRIVE FILE AUDIT - Binance Quantity Walk')
    print('=' * 90)
    
    print('\n2025 MONTHS:')
    print('-' * 90)
    header = f"{'Month':<15} {'Folder':<8} {'Raw Files':<12} {'#CSVs':<8} {'prices':<10} {'balances':<10} {'activities':<10}"
    print(header)
    print('-' * 90)
    
    missing_raw = []
    missing_prices = []
    missing_balances = []
    missing_activities = []
    
    for month in MONTHS_2025:
        r = check_month(GDRIVE_2025, month)
        folder = 'YES' if r['folder_exists'] else 'NO'
        raw = 'YES' if r['raw_files_exists'] else 'NO'
        csvs = str(r['raw_file_count']) if r['raw_files_exists'] else '-'
        prices = 'YES' if r['prices_exists'] else 'NO'
        balances = 'YES' if r['balances_exists'] else 'NO'
        activities = 'YES' if r['activities_exists'] else 'NO'
        print(f'{month:<15} {folder:<8} {raw:<12} {csvs:<8} {prices:<10} {balances:<10} {activities:<10}')
        
        if not r['raw_files_exists'] or r['raw_file_count'] == 0:
            missing_raw.append(('2025', month))
        if not r['prices_exists']:
            missing_prices.append(('2025', month))
        if not r['balances_exists']:
            missing_balances.append(('2025', month))
        if not r['activities_exists']:
            missing_activities.append(('2025', month))
    
    print('\n2026 MONTHS:')
    print('-' * 90)
    for month in MONTHS_2026:
        r = check_month(GDRIVE_2026, month)
        folder = 'YES' if r['folder_exists'] else 'NO'
        raw = 'YES' if r['raw_files_exists'] else 'NO'
        csvs = str(r['raw_file_count']) if r['raw_files_exists'] else '-'
        prices = 'YES' if r['prices_exists'] else 'NO'
        balances = 'YES' if r['balances_exists'] else 'NO'
        activities = 'YES' if r['activities_exists'] else 'NO'
        print(f'{month:<15} {folder:<8} {raw:<12} {csvs:<8} {prices:<10} {balances:<10} {activities:<10}')
        
        if not r['raw_files_exists'] or r['raw_file_count'] == 0:
            missing_raw.append(('2026', month))
        if not r['prices_exists']:
            missing_prices.append(('2026', month))
        if not r['balances_exists']:
            missing_balances.append(('2026', month))
        if not r['activities_exists']:
            missing_activities.append(('2026', month))
    
    print('\n' + '=' * 90)
    print('  GAPS TO FILL')
    print('=' * 90)
    
    if missing_raw:
        print(f'\nMissing Raw Files ({len(missing_raw)} months):')
        for year, month in missing_raw:
            print(f'  - {year}/{month}')
    else:
        print('\nRaw Files: All months have data')
    
    if missing_prices:
        print(f'\nMissing prices.csv ({len(missing_prices)} months):')
        for year, month in missing_prices:
            print(f'  - {year}/{month}')
    else:
        print('\nPrices: All months have data')
    
    if missing_balances:
        print(f'\nMissing balances.csv ({len(missing_balances)} months):')
        for year, month in missing_balances:
            print(f'  - {year}/{month}')
    else:
        print('\nBalances: All months have data')
    
    if missing_activities:
        print(f'\nMissing activities.csv ({len(missing_activities)} months):')
        for year, month in missing_activities:
            print(f'  - {year}/{month}')
    else:
        print('\nActivities: All months have data')

if __name__ == "__main__":
    main()
