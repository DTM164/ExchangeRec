"""Compare V14 (larger, better formatting) with V15 (current output) to find differences."""
import pandas as pd

v14_path = r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Bitmex\PNL 2026\1. Bitmex - Jan\Bitmex Quantity Walk Jan26 -V14 (manual).xlsx'
v18_path = r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Bitmex\PNL 2026\1. Bitmex - Jan\Bitmex Quantity Walk Jan26 -V18 (manual).xlsx'
v15_path = r'c:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\outputs\Jan26\Bitmex Quantity Walk Jan26 -V15 (manual).xlsx'

for label, path in [("V14 (bigger)", v14_path), ("V18 (biggest)", v18_path), ("V15 (ours)", v15_path)]:
    print(f"\n{'='*60}")
    print(f" {label}")
    print(f"{'='*60}")
    xls = pd.ExcelFile(path)
    print(f"Sheets: {xls.sheet_names}")
    for sheet in xls.sheet_names:
        df = pd.read_excel(path, sheet_name=sheet, header=None, dtype=str)
        print(f"\n  [{sheet}] shape: {df.shape}")
        # Show first 25 rows for Audit
        if sheet == 'Audit':
            print(f"  --- First 25 rows ---")
            for i in range(min(25, len(df))):
                row_vals = [str(v) if pd.notna(v) else '' for v in df.iloc[i]]
                compact = ' | '.join(v for v in row_vals if v)
                if compact:
                    print(f"    Row {i}: {compact[:200]}")
            # Check for summary section (rows after main data)
            print(f"  --- Last 25 rows ---")
            for i in range(max(0, len(df)-25), len(df)):
                row_vals = [str(v) if pd.notna(v) else '' for v in df.iloc[i]]
                compact = ' | '.join(v for v in row_vals if v)
                if compact:
                    print(f"    Row {i}: {compact[:200]}")
