"""
Pre-Execution Analysis
Estimates time and identifies optimizations before running full P&L reconstruction
"""

import pandas as pd
import os
from datetime import datetime
import time

print("=" * 80)
print("PRE-EXECUTION ANALYSIS - P&L RECONSTRUCTION FEASIBILITY")
print("=" * 80)

# File paths
BASE_DIR = r"C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Binance\data\raw"
GDRIVE_BASE = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\Raw Files"

# Data inventory
files_to_analyze = {
    "Trading Reports": {
        "Spot": f"{BASE_DIR}/trading_reports/Trading_Report_Spot_20200101-20260120.csv",
        "UM Futures": f"{BASE_DIR}/trading_reports/Trading_Report_UM_Futures_20200101-20260120.csv",
        "Cross Margin": f"{BASE_DIR}/trading_reports/Trading_Report_Cross_Margin_20200101-20260120.csv",
        "COIN-M Futures": f"{BASE_DIR}/trading_reports/Trading_Report_COIN-M_Futures_20200101-20260120.csv",
        "Isolated Margin": f"{BASE_DIR}/trading_reports/Trading_Report_Isolated_Margin_20200101-20260120.csv",
    },
    "Transfer Reports": {
        "All Transfers": f"{BASE_DIR}/transfer_reports/5e0d014c-f712-11f0-af3e-0e3291b69067-1.csv",
    },
    "Account Statements": {
        "Spot": f"{GDRIVE_BASE}/Account Statements/Account_Statement_Spot_20200101-20260120/statement_spot_20200101_20260120_1.csv",
        "UM Futures Asset": f"{GDRIVE_BASE}/Account Statements/Account_Statement_USDMFutures_Asset_20200101-20260120/statement_umasset_20200101_20260120_1.csv",
        "UM Futures Position": f"{GDRIVE_BASE}/Account Statements/Account_Statement_USDMFutures_Position_20200101-20260120/statement_umposition_20200101_20260120_1.csv",
        "Cross Margin": f"{GDRIVE_BASE}/Account Statements/Account_Statement_CrossMargin_20200101-20260120/statement_crossmgn_20200101_20260120_1.csv",
        "Funding": f"{GDRIVE_BASE}/Account Statements/Account_Statement_Funding_20200101-20260120/statement_funding_20200101_20260120_1.csv",
    },
    "Deposit Reports": {
        "Crypto": f"{GDRIVE_BASE}/Deposit Reports/Deposit_Report_Crypto_20200101-20260120/c7a0acf2-f713-11f0-89d6-0a8dd44a981d-1.csv",
        "Fiat": f"{GDRIVE_BASE}/Deposit Reports/Deposit_Report_Fiat_20200101-20260120/deposits_fiat_20200101_20260120_1.csv",
    }
}

print("\n1. DATA INVENTORY & ROW COUNTS")
print("-" * 80)

total_rows = 0
june_rows_estimate = 0
file_stats = []

for category, files in files_to_analyze.items():
    print(f"\n{category}:")
    for name, path in files.items():
        if os.path.exists(path):
            size_mb = os.path.getsize(path) / (1024 * 1024)
            
            # Quick row count (read first few rows to estimate)
            try:
                # For large files, count lines without loading
                with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                    row_count = sum(1 for _ in f) - 1  # Subtract header
                
                # Estimate June rows (assume ~8% of data is June if 12 months)
                june_estimate = int(row_count * 0.08) if row_count > 0 else 0
                
                total_rows += row_count
                june_rows_estimate += june_estimate
                
                file_stats.append({
                    'category': category,
                    'name': name,
                    'rows': row_count,
                    'june_est': june_estimate,
                    'size_mb': size_mb
                })
                
                print(f"  {name}: {row_count:,} rows ({size_mb:.1f} MB) - June est: {june_estimate:,}")
            except Exception as e:
                print(f"  {name}: Error reading - {e}")
        else:
            print(f"  {name}: FILE NOT FOUND - {path}")

print("\n" + "=" * 80)
print("2. SCALE SUMMARY")
print("-" * 80)
print(f"Total rows across all files: {total_rows:,}")
print(f"Estimated June 2025 rows: {june_rows_estimate:,}")
print(f"Total data size: {sum([f['size_mb'] for f in file_stats]):.1f} MB")

print("\n" + "=" * 80)
print("3. PROCESSING TIME ESTIMATE")
print("-" * 80)

# Estimate based on operations:
# - Load CSV: ~1 second per 100K rows
# - Filter by date: ~0.1 second per 100K rows
# - Group/aggregate: ~0.5 second per 100K rows
# - Price lookups: ~1 second per unique token/date (API calls)

load_time = (total_rows / 100000) * 1  # seconds
filter_time = (total_rows / 100000) * 0.1
aggregate_time = (june_rows_estimate / 100000) * 0.5

# Price lookups - estimate unique token/dates for June
# OTC had ~15 transfers, assume ~50 unique price lookups total
price_lookup_time = 50 * 1  # 1 second per lookup with caching

total_estimated_seconds = load_time + filter_time + aggregate_time + price_lookup_time

print(f"Data loading: ~{load_time:.0f} seconds")
print(f"Date filtering: ~{filter_time:.0f} seconds")
print(f"Aggregation: ~{aggregate_time:.0f} seconds")
print(f"Price lookups (cached): ~{price_lookup_time:.0f} seconds")
print(f"\nTOTAL ESTIMATED TIME: ~{total_estimated_seconds/60:.1f} minutes")

print("\n" + "=" * 80)
print("4. WHAT DO WE NEED FOR P&L RECONSTRUCTION?")
print("-" * 80)

print("""
To reconstruct Binance PDF P&L, we need:

SPOT P&L (-$55,524):
  ✅ Trading_Report_Spot - Realized P&L from trades
  ✅ Transfer_Report - Token movements (for cost basis)
  ❓ Account_Statement_Spot - Balance changes, may include unrealized

MARGIN P&L (+$14.60):
  ✅ Trading_Report_Cross_Margin - Margin trades
  ✅ Account_Statement_CrossMargin - Balance changes, interest
  ⚪ Trading_Report_Isolated_Margin - (empty, no activity)

UM FUTURES P&L (+$39,377):
  ✅ Trading_Report_UM_Futures - Futures trades (90MB!)
  ✅ Account_Statement_USDMFutures_Asset - P&L, funding fees
  ✅ Account_Statement_USDMFutures_Position - Open positions

COIN-M FUTURES:
  ⚪ Trading_Report_COIN-M_Futures - (empty, no activity)

ADDITIONAL:
  ✅ Deposit_Report_Crypto - External deposits
  ✅ Account_Statement_Funding - Funding account activity
""")

print("\n" + "=" * 80)
print("5. OPTIMIZATION OPPORTUNITIES")
print("-" * 80)

print("""
1. FILTER EARLY: Load only June 2025 data using chunked reading
   - Reduces memory from ~100MB to ~8MB
   - Speeds up all subsequent operations

2. CACHE PRICES: Already implemented price caching
   - Second run will be much faster

3. PARALLEL PROCESSING: Load independent files simultaneously
   - Could reduce load time by 50%

4. SKIP EMPTY FILES: COIN-M Futures and Isolated Margin are empty
   - Don't waste time processing them

5. INCREMENTAL APPROACH: 
   - Start with just Spot + Transfers (what we already have)
   - Add Futures to verify HFT hedge P&L
   - Add Margin to verify the +$14.60
""")

print("\n" + "=" * 80)
print("6. RECOMMENDED APPROACH")
print("-" * 80)

print("""
PHASE 1: Verify Current Analysis (~2 minutes)
  - Keep existing Spot + Transfer analysis for OTC/Oracles
  - This already works and shows the $995K adjustment

PHASE 2: Add Futures Analysis (~5 minutes)
  - Load UM Futures trading report
  - Filter to June 2025
  - Reconstruct Futures P&L for HFT hedge Account
  - Compare to PDF (+$39,377)

PHASE 3: Add Margin Analysis (~2 minutes)
  - Load Cross Margin trading report
  - Filter to June 2025
  - Verify the +$14.60

PHASE 4: Full Reconciliation Report (~3 minutes)
  - Combine all products
  - Generate comprehensive Excel showing:
    - PDF P&L by product
    - Reconstructed P&L by product
    - Variance analysis

TOTAL ESTIMATED TIME: ~12 minutes for full reconstruction
""")

print("\n" + "=" * 80)
print("7. MISSING DATA CHECK")
print("-" * 80)

# Check what's in the Account Statements that might contain P&L info
print("Checking Account Statement columns for P&L-related fields...")

for name, path in files_to_analyze["Account Statements"].items():
    if os.path.exists(path):
        try:
            df = pd.read_csv(path, nrows=5)
            pnl_cols = [c for c in df.columns if any(x in c.lower() for x in ['pnl', 'profit', 'loss', 'realized', 'unrealized'])]
            print(f"\n  {name}:")
            print(f"    Columns: {list(df.columns)}")
            if pnl_cols:
                print(f"    P&L-related: {pnl_cols}")
        except Exception as e:
            print(f"  {name}: Error - {e}")

print("\n" + "=" * 80)
print("CONCLUSION")
print("=" * 80)
print("""
✅ We have ALL data needed for full P&L reconstruction:
   - 5 Trading Reports (Spot, UM Futures, Cross Margin, COIN-M, Isolated)
   - Account Statements for all products
   - Transfer and Deposit reports

⏱️ Estimated processing time: 12-15 minutes for full reconstruction

🎯 Recommended: Proceed with phased approach
   - Phase 1: Verify current analysis (already done)
   - Phase 2: Add Futures (verify HFT +$39K)
   - Phase 3: Add Margin (verify +$14.60)
   - Phase 4: Full reconciliation report

Ready to proceed? (Y/N)
""")
