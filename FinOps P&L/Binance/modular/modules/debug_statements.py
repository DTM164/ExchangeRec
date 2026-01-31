"""
Debug Statements - Check date ranges in statement files
"""

import pandas as pd
from pathlib import Path
from datetime import datetime
import json

CONFIG_PATH = Path(__file__).parent.parent / "config" / "config.json"
with open(CONFIG_PATH, 'r') as f:
    config = json.load(f)

GDRIVE_BASE = Path(config["paths"]["gdrive_base"])

def check_statement_dates(month_str):
    """Check the date range in statement files."""
    year = month_str.split('-')[0]
    month_folder = datetime.strptime(month_str, '%Y-%m').strftime("%m. %B")
    if year == "2026":
        month_path = GDRIVE_BASE.parent / "PNL 2026" / month_folder
    else:
        month_path = GDRIVE_BASE / month_folder
    
    raw_path = month_path / "Raw Files"
    
    print(f"\n{'='*80}")
    print(f"  STATEMENT DATE CHECK FOR {month_str}")
    print(f"  Raw Files: {raw_path}")
    print(f"{'='*80}")
    
    for f in sorted(raw_path.glob("statement*.csv")):
        df = pd.read_csv(f)
        print(f"\n--- {f.name} ---")
        print(f"Columns: {list(df.columns)}")
        
        # Find date column
        date_col = None
        for col in df.columns:
            if 'date' in col.lower():
                date_col = col
                break
        
        if date_col:
            dates = df[date_col].unique()
            print(f"Date column: {date_col}")
            print(f"Unique dates: {sorted(dates)[:10]}... (showing first 10)")
            print(f"Total unique dates: {len(dates)}")
            print(f"Min date: {df[date_col].min()}")
            print(f"Max date: {df[date_col].max()}")
        else:
            print("No date column found!")
        
        print(f"Total rows: {len(df)}")

def check_raw_statement_file(month_str, filename):
    """Look at a specific raw statement file."""
    year = month_str.split('-')[0]
    month_folder = datetime.strptime(month_str, '%Y-%m').strftime("%m. %B")
    if year == "2026":
        month_path = GDRIVE_BASE.parent / "PNL 2026" / month_folder
    else:
        month_path = GDRIVE_BASE / month_folder
    
    raw_path = month_path / "Raw Files" / filename
    
    print(f"\n{'='*80}")
    print(f"  RAW FILE: {filename}")
    print(f"{'='*80}")
    
    if not raw_path.exists():
        print(f"File not found: {raw_path}")
        return
    
    df = pd.read_csv(raw_path)
    print(f"\nColumns: {list(df.columns)}")
    print(f"Shape: {df.shape}")
    print(f"\nFirst 10 rows:")
    print(df.head(10).to_string())
    print(f"\nLast 10 rows:")
    print(df.tail(10).to_string())
    
    return df

def check_original_source_files():
    """Check what the original source files look like before monthly extraction."""
    source_path = GDRIVE_BASE.parent.parent / "Raw Data"  # Adjust this path
    print(f"\n{'='*80}")
    print(f"  CHECKING ORIGINAL SOURCE FILES")
    print(f"  Source: {source_path}")
    print(f"{'='*80}")
    
    # Also check the local modular data path
    local_path = Path(__file__).parent.parent / "data"
    print(f"\nLocal data path: {local_path}")
    
    if local_path.exists():
        for f in sorted(local_path.glob("*.csv"))[:5]:
            df = pd.read_csv(f)
            print(f"\n{f.name}: {len(df)} rows")
            for col in df.columns:
                if 'date' in col.lower():
                    print(f"  {col}: {df[col].min()} to {df[col].max()}")

def check_balances_csv(month_str):
    """Check the generated balances.csv file."""
    year = month_str.split('-')[0]
    month_folder = datetime.strptime(month_str, '%Y-%m').strftime("%m. %B")
    if year == "2026":
        month_path = GDRIVE_BASE.parent / "PNL 2026" / month_folder
    else:
        month_path = GDRIVE_BASE / month_folder
    
    balances_path = month_path / "balances.csv"
    
    print(f"\n{'='*80}")
    print(f"  BALANCES.CSV CHECK FOR {month_str}")
    print(f"{'='*80}")
    
    df = pd.read_csv(balances_path)
    print(f"\nColumns: {list(df.columns)}")
    print(f"Total rows: {len(df)}")
    
    # Check date columns
    print(f"\nOpening_Date values: {sorted(df['Opening_Date'].unique())}")
    print(f"Closing_Date values: {sorted(df['Closing_Date'].unique())}")
    
    # Count rows where opening == closing
    same_date = df[df['Opening_Date'] == df['Closing_Date']]
    print(f"\nRows where Opening_Date == Closing_Date: {len(same_date)} / {len(df)}")
    
    # Show examples
    print(f"\nFirst 20 rows:")
    print(df.head(20).to_string())

if __name__ == "__main__":
    month = "2025-01"
    
    # Check statement dates
    check_statement_dates(month)
    
    # Check balances.csv
    check_balances_csv(month)
    
    # Check the cross margin statement specifically
    print("\n\n")
    check_raw_statement_file(month, "statement_cross_margin.csv")
