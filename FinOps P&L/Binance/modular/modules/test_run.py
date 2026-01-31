"""Simple test script to run build_quantity_walk_v3.py and write output to file"""
import subprocess
import sys
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

result = subprocess.run(
    [sys.executable, "build_quantity_walk_v3.py", "--month", "2025-01"],
    capture_output=True,
    text=True
)

with open("test_output.txt", "w") as f:
    f.write("=== STDOUT ===\n")
    f.write(result.stdout)
    f.write("\n=== STDERR ===\n")
    f.write(result.stderr)
    f.write(f"\n=== RETURN CODE: {result.returncode} ===\n")

# Also try to open the Excel and verify Adjustments_Summary
try:
    from openpyxl import load_workbook
    path = r'G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\01. January\Binance_Quantity_Walk_202501_v3.xlsx'
    wb = load_workbook(path)
    
    with open("test_output.txt", "a") as f:
        f.write("\n\n=== ADJUSTMENTS_SUMMARY TAB ===\n")
        ws = wb['Adjustments_Summary']
        for row in range(1, 15):
            cells = [str(ws.cell(row=row, column=c).value or '')[:30] for c in range(1, 6)]
            f.write(" | ".join(cells) + "\n")
        
        f.write("\n\n=== VARIANCES TAB (should be near-zero) ===\n")
        ws2 = wb['Variances']
        for row in range(1, 10):
            cells = [str(ws2.cell(row=row, column=c).value or '')[:18] for c in range(1, 10)]
            f.write(" | ".join(cells) + "\n")
except Exception as e:
    with open("test_output.txt", "a") as f:
        f.write(f"\n\nError reading Excel: {e}\n")
