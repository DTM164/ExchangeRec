"""
Discovery Script: Examine Binance Statement File Structures

Purpose: Understand what columns exist in each statement type and how
unrealized P&L is reported before building extraction logic.

Run this to see the structure of each statement type.
"""

import pandas as pd
import os
import sys
from pathlib import Path

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

# Google Drive path to raw files
GDRIVE_BASE = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\Raw Files"

# Statement file paths (based on earlier analysis)
# Including ALL statement types where Asset vs Position / Unrealized P&L may be relevant
STATEMENT_PATHS = {
    # SPOT & FUNDING (Simple - just balances, no positions)
    "Statement_Spot": "Account Statements/Account_Statement_Spot_20200101-20260120",
    "Statement_Funding": "Account Statements/Account_Statement_Funding_20200101-20260120",
    
    # USD-M FUTURES (Has both Asset and Position - CRITICAL to understand)
    "Statement_UM_Asset": "Account Statements/Account_Statement_USDMFutures_Asset_20200101-20260120",
    "Statement_UM_Position": "Account Statements/Account_Statement_USDMFutures_Position_20200101-20260120",
    
    # COIN-M FUTURES (Inverse contracts - also has Asset and Position)
    "Statement_CM_Asset": "Account Statements/Account_Statement_COINMFutures_Asset_20200101-20260120",
    "Statement_CM_Position": "Account Statements/Account_Statement_COINMFutures_Position_20200101-20260120",
    
    # MARGIN (Could have unrealized P&L from open positions)
    "Statement_CrossMargin": "Account Statements/Account_Statement_CrossMargin_20200101-20260120",
    "Statement_IsolatedMargin": "Account Statements/Account_Statement_IsolatedMargin_20200101-20260120",
}

# Also scan for any other statement folders we might have missed
ACCOUNT_STATEMENTS_DIR = "Account Statements"

def find_csv_in_folder(folder_path):
    """Find the first CSV file in a folder."""
    if not os.path.exists(folder_path):
        return None
    for f in os.listdir(folder_path):
        if f.endswith('.csv'):
            return os.path.join(folder_path, f)
    return None

def analyze_statement(name, relative_path):
    """Analyze a statement file's structure."""
    full_path = os.path.join(GDRIVE_BASE, relative_path)
    csv_file = find_csv_in_folder(full_path)
    
    print(f"\n{'='*80}")
    print(f"  {name}")
    print(f"{'='*80}")
    
    if not csv_file:
        print(f"  [X] Folder not found or no CSV: {full_path}")
        return None
    
    print(f"  [FILE] {os.path.basename(csv_file)}")
    
    try:
        # Read just first 1000 rows for analysis
        df = pd.read_csv(csv_file, nrows=1000)
        
        print(f"  [INFO] Total columns: {len(df.columns)}")
        print(f"  [INFO] Sample rows read: {len(df)}")
        print()
        
        # Show all columns
        print("  COLUMNS:")
        print("  " + "-"*40)
        for i, col in enumerate(df.columns):
            dtype = df[col].dtype
            sample = df[col].iloc[0] if len(df) > 0 else "N/A"
            # Truncate long samples
            sample_str = str(sample)[:40] + "..." if len(str(sample)) > 40 else str(sample)
            print(f"  {i+1:2}. {col:<30} ({dtype}) -> {sample_str}")
        
        print()
        
        # Show numeric columns specifically (these are the balance/value columns)
        numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns.tolist()
        if numeric_cols:
            print("  NUMERIC COLUMNS (likely balances/values):")
            print("  " + "-"*40)
            for col in numeric_cols:
                print(f"      - {col}")
        
        # Look for key columns
        print()
        print("  KEY OBSERVATIONS:")
        print("  " + "-"*40)
        
        # Check for common column names
        col_lower = [c.lower() for c in df.columns]
        
        if any('unrealized' in c for c in col_lower):
            print("      [YES] Has 'unrealized' column - P&L may be separate")
        if any('pnl' in c or 'p&l' in c for c in col_lower):
            print("      [YES] Has 'PNL' column")
        if any('balance' in c for c in col_lower):
            print("      [YES] Has 'balance' column")
        if any('wallet' in c for c in col_lower):
            print("      [YES] Has 'wallet' column")
        if any('equity' in c for c in col_lower):
            print("      [YES] Has 'equity' column")
        if any('margin' in c for c in col_lower):
            print("      [YES] Has 'margin' column")
        if any('asset' in c for c in col_lower):
            print("      [YES] Has 'asset' column")
        if any('position' in c for c in col_lower):
            print("      [YES] Has 'position' column")
            
        return df
        
    except Exception as e:
        print(f"  [ERROR] Error reading file: {e}")
        return None

def scan_for_all_statements():
    """Scan the Account Statements folder for ALL statement types."""
    statements_dir = os.path.join(GDRIVE_BASE, ACCOUNT_STATEMENTS_DIR)
    
    print("\n" + "="*80)
    print("  SCANNING FOR ALL STATEMENT FOLDERS")
    print("="*80)
    
    if not os.path.exists(statements_dir):
        print(f"  [X] Account Statements folder not found: {statements_dir}")
        return []
    
    folders = []
    for item in os.listdir(statements_dir):
        item_path = os.path.join(statements_dir, item)
        if os.path.isdir(item_path):
            folders.append(item)
            print(f"  [FOLDER] {item}")
    
    print(f"\n  Total statement folders found: {len(folders)}")
    return folders

def main():
    print("\n" + "="*80)
    print("  BINANCE STATEMENT STRUCTURE DISCOVERY")
    print("  Examining file structures to understand how balances are reported")
    print("  FOCUS: Asset vs Position reports and unrealized P&L handling")
    print("="*80)
    
    # First, scan for all available statement folders
    all_folders = scan_for_all_statements()
    
    results = {}
    
    # Analyze each known statement type
    for name, path in STATEMENT_PATHS.items():
        df = analyze_statement(name, path)
        results[name] = df
    
    # Special analysis for Asset vs Position pairs
    print("\n" + "="*80)
    print("  CRITICAL ANALYSIS: ASSET vs POSITION STATEMENTS")
    print("="*80)
    print("""
    For each product type, we need to understand:
    
    +------------------------------------------------------------------+
    |  ASSET STATEMENT: What does "balance" include?                   |
    |  ----------------------------------------------------------------|
    |  Option A: Wallet Balance only (deposits + realized P&L)         |
    |  Option B: Total Equity (wallet + unrealized P&L)                |
    +------------------------------------------------------------------+
    
    +------------------------------------------------------------------+
    |  POSITION STATEMENT: What does it report?                        |
    |  ----------------------------------------------------------------|
    |  - Position size (notional exposure)                             |
    |  - Entry price                                                   |
    |  - Unrealized P&L (mark-to-market)                               |
    +------------------------------------------------------------------+
    
    IF Asset = Wallet Balance only:
        => Total Entitlement = Asset Balance + Unrealized P&L from Position
    
    IF Asset = Total Equity (includes unrealized):
        => Total Entitlement = Asset Balance only (Position is reference only)
        => Adding Position unrealized would DOUBLE COUNT!
    """)
    
    # Product-specific analysis
    products = [
        ("USD-M Futures", "Statement_UM_Asset", "Statement_UM_Position"),
        ("COIN-M Futures", "Statement_CM_Asset", "Statement_CM_Position"),
        ("Cross Margin", "Statement_CrossMargin", None),
        ("Isolated Margin", "Statement_IsolatedMargin", None),
    ]
    
    print("\n  PRODUCT-BY-PRODUCT ANALYSIS:")
    print("  " + "-"*60)
    
    for product_name, asset_key, position_key in products:
        print(f"\n  {product_name}:")
        
        if asset_key in results and results[asset_key] is not None:
            df = results[asset_key]
            cols = [c.lower() for c in df.columns]
            
            # Check for unrealized P&L in asset statement
            has_unrealized = any('unrealized' in c or 'pnl' in c for c in cols)
            has_wallet = any('wallet' in c for c in cols)
            has_equity = any('equity' in c or 'total' in c for c in cols)
            
            if has_unrealized:
                print(f"      [WARN] Asset statement HAS unrealized/PNL columns - may include unrealized!")
            if has_wallet and not has_equity:
                print(f"      [OK] Asset statement has 'wallet' but no 'equity' - likely wallet balance only")
            if has_equity:
                print(f"      [WARN] Asset statement has 'equity'/'total' - may include unrealized!")
        else:
            print(f"      [X] No data for {asset_key}")
        
        if position_key and position_key in results and results[position_key] is not None:
            df = results[position_key]
            cols = [c.lower() for c in df.columns]
            has_unrealized = any('unrealized' in c or 'pnl' in c for c in cols)
            if has_unrealized:
                print(f"      [OK] Position statement has unrealized P&L column")
        elif position_key:
            print(f"      [X] No data for {position_key}")
    
    print("\n" + "="*80)
    print("  SUMMARY: COLUMNS TO LOOK FOR")
    print("="*80)
    print("""
    In ASSET statements, look for these column patterns:
    
    WALLET BALANCE ONLY (don't include unrealized):
        - "Wallet Balance"
        - "Available Balance"  
        - "Balance" (without equity/total)
    
    INCLUDES UNREALIZED (already has P&L baked in):
        - "Total Equity"
        - "Margin Balance" (often includes unrealized)
        - "Account Balance" (may include unrealized)
        - Any column with "Unrealized" in the name
    
    In POSITION statements:
        - "Unrealized PNL" / "Unrealized Profit"
        - "Position Amount" / "Position Size"
        - "Entry Price"
        - "Mark Price"
    """)
    
    print("\n" + "="*80)
    print("  NEXT STEPS")
    print("="*80)
    print("""
    1. Review the column names shown above for each statement type
    2. For each Asset statement: Does it include unrealized P&L or not?
    3. Document the finding for each product type
    4. Build extraction logic accordingly to avoid double-counting
    """)

if __name__ == "__main__":
    main()
