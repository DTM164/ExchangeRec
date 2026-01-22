"""
Scan all available Binance reports to understand data structure
and identify what's missing for P&L reconstruction
"""

import pandas as pd
import os

GDRIVE_BASE = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\Raw Files"

print("=" * 100)
print("BINANCE REPORT INVENTORY & STRUCTURE ANALYSIS")
print("=" * 100)

# Define all report paths
reports = {
    # Trading Reports
    "Trading_Spot": f"{GDRIVE_BASE}/Trading Reports/Trading_Report_Spot_20200101-20260120/fa646a4e-f70d-11f0-91e9-069f3b29e123-1.csv",
    "Trading_UM_Futures": f"{GDRIVE_BASE}/Trading Reports/Trading_Report_UM_Futures_20200101-20260120/69d67dea-f72c-11f0-959f-0a8dd44a981d-1.csv",
    "Trading_COIN-M_Futures": f"{GDRIVE_BASE}/Trading Reports/Trading_Report_COIN-M_Futures_20200101-20260120/a4659fd6-f72c-11f0-b159-0e46123b8bdd-0.csv",
    "Trading_Cross_Margin": f"{GDRIVE_BASE}/Trading Reports/Trading_Report_Cross_Margin_20200101-20260120/65b35e72-f72c-11f0-a59e-06a0ac25cdaf-1.csv",
    "Trading_Isolated_Margin": f"{GDRIVE_BASE}/Trading Reports/Trading_Report_Isolated_Margin_20200101-20260120/6783d790-f72c-11f0-8359-0e3291b69067-0.csv",
    
    # Account Statements
    "Statement_Funding": f"{GDRIVE_BASE}/Account Statements/Account_Statement_Funding_20200101-20260120/statement_funding_20200101_20260120_1.csv",
    "Statement_Spot": f"{GDRIVE_BASE}/Account Statements/Account_Statement_Spot_20200101-20260120/statement_spot_20200101_20260120_1.csv",
    "Statement_UM_Asset": f"{GDRIVE_BASE}/Account Statements/Account_Statement_USDMFutures_Asset_20200101-20260120/statement_umasset_20200101_20260120_1.csv",
    "Statement_UM_Position": f"{GDRIVE_BASE}/Account Statements/Account_Statement_USDMFutures_Position_20200101-20260120/statement_umposition_20200101_20260120_1.csv",
    "Statement_CrossMargin": f"{GDRIVE_BASE}/Account Statements/Account_Statement_CrossMargin_20200101-20260120/statement_crossmgn_20200101_20260120_1.csv",
    "Statement_CM_Asset": f"{GDRIVE_BASE}/Account Statements/Account_Statement_CoinMFutures_Asset_20200101-20260120/statement_cmasset_20200101_20260120_1.csv",
    
    # Transfer Reports
    "Transfers": f"{GDRIVE_BASE}/Transfer Reports/Transfer_Report_All_20200101-20260120/5e0d014c-f712-11f0-af3e-0e3291b69067-1.csv",
    
    # Deposit Reports
    "Deposits_Fiat": f"{GDRIVE_BASE}/Deposit Reports/Deposit_Report_Fiat_20200101-20260120/deposits_fiat_20200101_20260120_1.csv",
    "Deposits_Crypto": f"{GDRIVE_BASE}/Deposit Reports/Deposit_Report_Crypto_20200101-20260120/c7a0acf2-f713-11f0-89d6-0a8dd44a981d-1.csv",
    
    # Master Data
    "Master_Monthly": f"{GDRIVE_BASE}/Master_Monthly_Data.csv",
}

print("\n" + "=" * 100)
print("REPORT STRUCTURE ANALYSIS")
print("=" * 100)

for name, path in reports.items():
    print(f"\n{'='*80}")
    print(f"REPORT: {name}")
    print(f"{'='*80}")
    
    if not os.path.exists(path):
        print(f"  FILE NOT FOUND: {path}")
        continue
    
    try:
        # Read first few rows
        df = pd.read_csv(path, nrows=1000)
        
        print(f"  File: {os.path.basename(path)}")
        print(f"  Size: {os.path.getsize(path) / 1024 / 1024:.2f} MB")
        print(f"  Rows (sample): {len(df)}")
        print(f"\n  COLUMNS:")
        for col in df.columns:
            sample = df[col].iloc[0] if len(df) > 0 else "N/A"
            dtype = df[col].dtype
            print(f"    - {col}: {dtype} (sample: {str(sample)[:50]})")
        
        # Look for funding-related columns
        funding_keywords = ['funding', 'rate', 'interest', 'fee', 'payment', 'settlement', 'pnl', 'profit', 'loss', 'realized']
        found_keywords = []
        for col in df.columns:
            for kw in funding_keywords:
                if kw.lower() in col.lower():
                    found_keywords.append(col)
        
        if found_keywords:
            print(f"\n  POTENTIAL P&L/FUNDING COLUMNS: {found_keywords}")
        
        # Check for Operation column (common in Binance statements)
        if 'Operation' in df.columns:
            print(f"\n  OPERATION TYPES:")
            ops = df['Operation'].value_counts()
            for op, count in ops.head(15).items():
                print(f"    - {op}: {count}")
                
    except Exception as e:
        print(f"  ERROR reading file: {e}")

print("\n\n" + "=" * 100)
print("SUMMARY: DATA AVAILABILITY FOR P&L RECONSTRUCTION")
print("=" * 100)

print("""
WHAT WE HAVE:
-------------
1. TRADING REPORTS (5 types):
   - Spot trades (buys/sells with price, qty, fee)
   - USD-M Futures trades (buys/sells with price, qty, fee)
   - COIN-M Futures trades (likely empty based on earlier analysis)
   - Cross Margin trades
   - Isolated Margin trades

2. ACCOUNT STATEMENTS (6 types):
   - Funding wallet snapshots
   - Spot wallet snapshots  
   - USD-M Futures asset snapshots
   - USD-M Futures position snapshots
   - Cross Margin snapshots
   - COIN-M Futures asset snapshots

3. TRANSFER REPORTS:
   - Internal transfers between accounts/wallets

4. DEPOSIT REPORTS:
   - Fiat deposits
   - Crypto deposits

WHAT WE NEED FOR FULL P&L:
--------------------------
For USD-M Perpetual Futures (HFT's primary product):

1. ✅ Trade Execution Data - HAVE IT (Trading_UM_Futures)
   - Entry/exit prices for realized P&L calculation
   
2. ✅ Position Snapshots - HAVE IT (Statement_UM_Position)
   - Position size and unrealized P&L at point in time
   
3. ❓ FUNDING PAYMENTS - NEED TO CHECK
   - 8-hourly funding rate payments
   - Could be in "Statement_Funding" or need separate "Income History" export

4. ✅ Fees - HAVE IT (in trading reports)

DERIVATIVES SETTLEMENT COMPLEXITY:
----------------------------------
- USD-M Futures: Quoted in USD, settled in USDT
  - P&L in USDT regardless of base asset (BTC, ETH, etc.)
  
- COIN-M Futures: Inverse contracts, settled in the coin
  - P&L in the underlying coin (BTC, ETH, etc.)
  - More complex because coin value changes

- For HFT: Trades BTCUSDT and ETHUSDT (USD-M)
  - All P&L settles in USDT
  - Funding payments also in USDT
""")
