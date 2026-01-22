#!/usr/bin/env python3
"""
Wrapper script to run Deribit reconciliation without PowerShell dependency.

This script executes reconcile_deribit.py directly, avoiding PowerShell wrapper
that triggers Windows Defender.
"""

import subprocess
import sys
from pathlib import Path

# Get script directory
SCRIPT_DIR = Path(__file__).parent
PROJECT_ROOT = SCRIPT_DIR.parent

# Default paths
CSV_PATH = PROJECT_ROOT / "data" / "raw" / "transaction_log-306909-BTC-1_1_2025_5_00_00_AM_1_14_2026_7_39_30_PM.csv"
OUTPUT_XLSX = PROJECT_ROOT / "outputs" / "excel" / "deribit_btc_monthly_reconciliation_2025-12-30.xlsx"
OUTPUT_CSV = PROJECT_ROOT / "outputs" / "csv" / "deribit_monthly_reconciliation_2025-12-30.csv"

def main():
    """Run reconciliation script directly."""
    reconcile_script = SCRIPT_DIR / "reconcile_deribit.py"
    
    if not reconcile_script.exists():
        print(f"Error: {reconcile_script} not found")
        sys.exit(1)
    
    if not CSV_PATH.exists():
        print(f"Error: Input CSV not found: {CSV_PATH}")
        sys.exit(1)
    
    # Build command
    cmd = [
        sys.executable,  # Use same Python interpreter
        str(reconcile_script),
        "--csv", str(CSV_PATH),
        "--asset", "BTC",
        "--opening-balance", "0",
        "--tolerance", "0.003",
        "--coingecko-id", "bitcoin",
        "--quote-currency", "usd",
        "--output-xlsx", str(OUTPUT_XLSX),
        "--output-csv", str(OUTPUT_CSV),
    ]
    
    print(f"Running: {' '.join(cmd)}")
    print()
    
    # Execute directly (no shell wrapper)
    result = subprocess.run(cmd, cwd=str(PROJECT_ROOT))
    
    sys.exit(result.returncode)

if __name__ == "__main__":
    main()

