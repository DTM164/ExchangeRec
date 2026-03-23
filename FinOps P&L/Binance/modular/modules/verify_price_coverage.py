"""
Verify Price Coverage - Month by Month Check
============================================
For each month:
1. Scan extracted data files to find which assets are actually used
2. Check if prices.csv has prices for all those assets
3. Report any gaps
"""

import pandas as pd
from pathlib import Path
import json

GDRIVE_BASE_2025 = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025"
GDRIVE_BASE_2026 = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2026\2026 - PNL"

MONTHS = [
    ('2025-01', '2025', '01. January'),
    ('2025-02', '2025', '02. February'),
    ('2025-03', '2025', '03. March'),
    ('2025-04', '2025', '04. April'),
    ('2025-05', '2025', '05. May'),
    ('2025-06', '2025', '06. June'),
    ('2025-07', '2025', '07. July'),
    ('2025-08', '2025', '08. August'),
    ('2025-09', '2025', '09. September'),
    ('2025-10', '2025', '10. October'),
    ('2025-11', '2025', '11. November'),
    ('2025-12', '2025', '12. December'),
    ('2026-01', '2026', '01. January'),
    ('2026-02', '2026', '02. February'),
]

STABLECOINS = {'USDT', 'USDC', 'BUSD', 'DAI', 'TUSD', 'FDUSD'}


def extract_base_asset(symbol):
    """Extract base asset from pair (BTCUSDT -> BTC)."""
    if not symbol:
        return None
    symbol = str(symbol).upper()
    for quote in ['USDT', 'BUSD', 'USDC', 'USD', 'FDUSD', 'TUSD', 'BTC', 'ETH', 'BNB']:
        if symbol.endswith(quote) and len(symbol) > len(quote):
            return symbol[:-len(quote)]
    return symbol


def get_assets_from_data_files(folder_path):
    """Scan all CSV files in a month to find unique assets."""
    assets = set()
    
    for csv_file in folder_path.glob("*.csv"):
        if csv_file.name == "prices.csv":
            continue  # Skip the prices file itself
        
        try:
            df = pd.read_csv(csv_file)
            for col in ['Asset', 'Coin', 'Symbol', 'Asset Bought', 'Asset Sold']:
                if col in df.columns:
                    for val in df[col].dropna().unique():
                        base = extract_base_asset(str(val))
                        if base and len(base) <= 10:
                            assets.add(base)
        except:
            pass
    
    return assets


def get_priced_assets(folder_path):
    """Get assets that have prices > 0 in prices.csv."""
    prices_path = folder_path / "prices.csv"
    if not prices_path.exists():
        return set(), set()
    
    df = pd.read_csv(prices_path)
    
    # Assets with at least one price > 0
    priced = set(df[df['Price_USD'] > 0]['Asset'].unique())
    
    # All assets in the file
    all_assets = set(df['Asset'].unique())
    
    return priced, all_assets


def main():
    print("=" * 70)
    print("  MONTH-BY-MONTH PRICE COVERAGE VERIFICATION")
    print("=" * 70)
    
    all_gaps = {}
    
    for month_str, year, folder_name in MONTHS:
        base = GDRIVE_BASE_2025 if year == '2025' else GDRIVE_BASE_2026
        folder_path = Path(base) / folder_name / "Raw Files"
        
        if not folder_path.exists():
            print(f"\n[SKIP] {month_str}: folder not found")
            continue
        
        # Get assets from data files
        data_assets = get_assets_from_data_files(folder_path)
        
        # Get priced assets
        priced_assets, price_file_assets = get_priced_assets(folder_path)
        
        # Find gaps (assets in data but not priced)
        # Exclude stablecoins (they're always $1)
        non_stable_data = data_assets - STABLECOINS
        gaps = non_stable_data - priced_assets
        
        print(f"\n{month_str}:")
        print(f"  Data files have: {len(data_assets)} unique assets ({len(non_stable_data)} non-stablecoin)")
        print(f"  Prices.csv has: {len(priced_assets)} priced assets")
        
        if gaps:
            print(f"  [GAP] Missing prices for: {sorted(gaps)}")
            all_gaps[month_str] = sorted(gaps)
        else:
            print(f"  [OK] All assets have prices!")
    
    # Summary
    print("\n" + "=" * 70)
    print("  SUMMARY")
    print("=" * 70)
    
    if all_gaps:
        print("\nMonths with gaps:")
        for month, gaps in all_gaps.items():
            print(f"  {month}: {gaps}")
    else:
        print("\n[SUCCESS] All months have complete price coverage!")
    
    # Also list unique assets across all months
    print("\n\nUnique assets by month:")
    for month_str, year, folder_name in MONTHS:
        base = GDRIVE_BASE_2025 if year == '2025' else GDRIVE_BASE_2026
        folder_path = Path(base) / folder_name / "Raw Files"
        if folder_path.exists():
            assets = get_assets_from_data_files(folder_path)
            print(f"  {month_str}: {len(assets)} assets")


if __name__ == "__main__":
    main()
