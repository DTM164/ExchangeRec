import pandas as pd

base = r"G:\Shared drives\Financial Ops Documents\Dans Folder\Entendre Reconciliation\Canton"

# Inspect Dec 2024 (slightly larger) to see more templates
file = f"{base}\\CANTON-REWARDS-2024-12.xlsx"
print(f"=== Inspecting: CANTON-REWARDS-2024-12.xlsx ===\n")

df_raw = pd.read_excel(file, sheet_name='RAW_DATA')
print(f"RAW_DATA shape: {df_raw.shape}")
print(f"Columns: {list(df_raw.columns)}")
print(f"\nTemplate value counts:")
print(df_raw['Template'].value_counts())
print(f"\nDate range: {df_raw['Date'].min()} to {df_raw['Date'].max()}")
print(f"Total Amount (CC): {df_raw['Amount (CC)'].sum():,.4f}")

df_walk = pd.read_excel(file, sheet_name='QUANTITY_WALK')
print(f"\n--- QUANTITY_WALK ---")
print(df_walk.to_string())

# Now inspect Jan 2025
print("\n\n" + "="*80)
file2 = f"{base}\\CANTON-REWARDS-2025-01.xlsx"
print(f"=== Inspecting: CANTON-REWARDS-2025-01.xlsx ===\n")

df_raw2 = pd.read_excel(file2, sheet_name='RAW_DATA')
print(f"RAW_DATA shape: {df_raw2.shape}")
print(f"Columns: {list(df_raw2.columns)}")
print(f"\nTemplate value counts:")
print(df_raw2['Template'].value_counts())
print(f"\nDate range: {df_raw2['Date'].min()} to {df_raw2['Date'].max()}")
print(f"Total Amount (CC): {df_raw2['Amount (CC)'].sum():,.4f}")

df_walk2 = pd.read_excel(file2, sheet_name='QUANTITY_WALK')
print(f"\n--- QUANTITY_WALK ---")
print(df_walk2.to_string())
