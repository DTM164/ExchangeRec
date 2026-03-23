import pandas as pd
import sys

base = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Entendre Reconciliation\Canton"

# Start with the smallest file to understand structure
file = f"{base}\\CANTON-REWARDS-2024-10.xlsx"
print(f"=== Inspecting: CANTON-REWARDS-2024-10.xlsx (smallest file) ===\n")

xl = pd.ExcelFile(file)
print(f"Sheet names: {xl.sheet_names}\n")

for sheet in xl.sheet_names:
    df = pd.read_excel(file, sheet_name=sheet)
    print(f"--- Sheet: {sheet} ---")
    print(f"Shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    print(f"Dtypes:\n{df.dtypes}")
    print(f"\nFirst 5 rows:")
    print(df.head().to_string())
    print(f"\nLast 3 rows:")
    print(df.tail(3).to_string())
    print("\n")
