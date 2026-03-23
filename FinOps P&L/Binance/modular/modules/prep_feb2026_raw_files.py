"""
Prep Feb 2026 Raw Files
=======================
Extracts Binance exports (ZIPs from G: drive), filters to Feb 2026,
and writes standardized CSVs into the Feb 2026 Raw Files folder.
"""

import pandas as pd
import zipfile
import io
from pathlib import Path
from datetime import datetime

SRC = Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Binance")
DST = Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2026\2026 - PNL\02. February\Raw Files")

FEB_START = datetime(2026, 2, 1)
FEB_END = datetime(2026, 2, 28, 23, 59, 59)

STATEMENT_MAP = {
    "Account Statement_Spot": "statement_spot.csv",
    "Account Statement_USD": "statement_um_asset.csv",  # USDⓈ-M Futures Asset
    "Account Statement_Cross Margin": "statement_cross_margin.csv",
    "Account Statement_Funding": "statement_funding.csv",
    "Account Statement_Coin-M Futures Asset": "statement_cm_asset.csv",
    "Account Statement_Coin-M Futures Position": "statement_cm_position.csv",
}

UM_POSITION_PREFIX = "Account Statement_USD"  # handled specially below

TRADING_MAP = {
    "Trading Report_Spot": "activity_trades_spot.csv",
    "Trading Report_USD": "activity_trades_um.csv",  # USDⓈ-M Futures
    "Trading Report_Cross Margin": "activity_trades_cross_margin.csv",
    "Trading Report_COIN-M Futures": "activity_trades_cm.csv",
}


def read_csvs_from_zip(zip_path: Path) -> pd.DataFrame:
    parts = []
    with zipfile.ZipFile(zip_path, "r") as z:
        for name in z.namelist():
            if name.lower().endswith(".csv"):
                raw = z.read(name)
                df = pd.read_csv(io.BytesIO(raw), encoding="utf-8-sig", low_memory=False)
                parts.append(df)
    if not parts:
        return pd.DataFrame()
    return pd.concat(parts, ignore_index=True)


def find_date_col(df: pd.DataFrame) -> str | None:
    candidates = ["Date (UTC)", "Date(UTC)", "UTC_Time", "Insert Time", "Tran Time",
                   "Trans Time", "Time", "Date", "Datetime"]
    for c in candidates:
        if c in df.columns:
            return c
    for c in df.columns:
        if "date" in c.lower() or "time" in c.lower():
            return c
    return None


def filter_feb(df: pd.DataFrame, date_col: str) -> pd.DataFrame:
    if pd.api.types.is_integer_dtype(df[date_col]):
        df["_dt"] = pd.to_datetime(df[date_col].astype(str), format="%Y%m%d", errors="coerce")
    else:
        df["_dt"] = pd.to_datetime(df[date_col], errors="coerce")
    filtered = df[df["_dt"].notna() & (df["_dt"] >= FEB_START) & (df["_dt"] <= FEB_END)].copy()
    filtered.drop(columns=["_dt"], inplace=True)
    return filtered


def process_zip(zip_path: Path, out_name: str, label: str):
    print(f"  Processing {label} -> {out_name} ...", end=" ")
    df = read_csvs_from_zip(zip_path)
    if df.empty:
        print(f"EMPTY ZIP")
        return
    date_col = find_date_col(df)
    if date_col is None:
        print(f"NO DATE COL (cols: {list(df.columns)[:5]})")
        return
    filtered = filter_feb(df, date_col)
    out_path = DST / out_name
    filtered.to_csv(out_path, index=False)
    print(f"{len(filtered)} rows")


def process_transaction_records(zip_path: Path):
    """Extract the master transaction records ZIP and filter to Feb 2026."""
    print(f"  Processing Transaction Records ...", end=" ")
    df = read_csvs_from_zip(zip_path)
    if df.empty:
        print("EMPTY")
        return
    if "UTC_Time" not in df.columns:
        print(f"NO UTC_Time column (cols: {list(df.columns)[:5]})")
        return
    df["UTC_Time"] = pd.to_datetime(df["UTC_Time"], errors="coerce")
    filtered = df[df["UTC_Time"].notna() & (df["UTC_Time"] >= FEB_START) & (df["UTC_Time"] <= FEB_END)].copy()
    out_path = DST / "activity_transaction_records_2026-02.csv"
    filtered.to_csv(out_path, index=False)
    # Also write legacy name
    filtered.to_csv(DST / "activity_transaction_records.csv", index=False)
    print(f"{len(filtered)} rows")


def main():
    print("=" * 70)
    print("  PREP FEB 2026 RAW FILES")
    print("=" * 70)

    zips = list(SRC.glob("*.zip"))
    print(f"Found {len(zips)} ZIP files in source folder\n")

    # --- Statements ---
    print("--- STATEMENTS ---")
    for z in zips:
        name = z.stem
        if "Account Statement_Spot" in name:
            process_zip(z, "statement_spot.csv", "Spot Statement")
        elif "Account Statement_Funding" in name:
            process_zip(z, "statement_funding.csv", "Funding Statement")
        elif "Account Statement_Cross Margin" in name:
            process_zip(z, "statement_cross_margin.csv", "Cross Margin Statement")
        elif "Account Statement_Coin-M Futures Asset" in name:
            process_zip(z, "statement_cm_asset.csv", "CM Futures Asset Statement")
        elif "Account Statement_Coin-M Futures Position" in name:
            process_zip(z, "statement_cm_position.csv", "CM Futures Position Statement")
        elif "Futures Asset" in name and "USD" in name and "Position" not in name:
            process_zip(z, "statement_um_asset.csv", "UM Futures Asset Statement")
        elif "Futures Position" in name and "USD" in name:
            process_zip(z, "statement_um_position.csv", "UM Futures Position Statement")

    # --- Trading Reports ---
    print("\n--- TRADING REPORTS ---")
    for z in zips:
        name = z.stem
        if "Trading Report_Spot" in name:
            process_zip(z, "activity_trades_spot.csv", "Spot Trades")
        elif "Trading Report_Cross Margin" in name:
            process_zip(z, "activity_trades_cross_margin.csv", "Cross Margin Trades")
        elif "Trading Report_COIN-M" in name:
            process_zip(z, "activity_trades_cm.csv", "CM Futures Trades")
        elif "Trading Report_USD" in name:
            process_zip(z, "activity_trades_um.csv", "UM Futures Trades")

    # --- Transaction Records (master ZIP) ---
    print("\n--- TRANSACTION RECORDS ---")
    master_zip = SRC / "202603091327_66d5b417.zip"
    if master_zip.exists():
        process_transaction_records(master_zip)
    else:
        print(f"  [SKIP] Master ZIP not found: {master_zip.name}")

    # --- Transfer, Deposit, Withdrawal, Funding Fees ---
    # These are inside the master transaction records ZIP or separate exports.
    # The master ZIP contains the full transaction records. For transfers, deposits,
    # withdrawals, and funding fees we need to check if they're in separate ZIPs
    # or extract from the master transaction records.
    print("\n--- CHECKING FOR SEPARATE ACTIVITY EXPORTS ---")

    # The master ZIP (202603091327_66d5b417.zip) is the Transaction Records export.
    # Transfer, Deposit, Withdrawal reports are typically separate exports.
    # Let's check what's available and extract from the master TX records if needed.

    # Extract transfers, deposits, withdrawals, funding fees from transaction records
    print("\n--- DERIVING ACTIVITY FILES FROM TRANSACTION RECORDS ---")
    tx_path = DST / "activity_transaction_records_2026-02.csv"
    if tx_path.exists():
        tx_df = pd.read_csv(tx_path, low_memory=False)
        tx_df["UTC_Time"] = pd.to_datetime(tx_df["UTC_Time"], errors="coerce")

        # Transfers
        transfer_ops = tx_df[tx_df["Operation"].str.contains("Transfer", case=False, na=False)].copy()
        if len(transfer_ops) > 0:
            transfer_ops.to_csv(DST / "activity_transfers_from_tx.csv", index=False)
            print(f"  Transfers from TX records: {len(transfer_ops)} rows")

        # Deposits
        deposit_ops = tx_df[tx_df["Operation"].str.contains("Deposit", case=False, na=False)].copy()
        if len(deposit_ops) > 0:
            deposit_ops.to_csv(DST / "activity_deposits_from_tx.csv", index=False)
            print(f"  Deposits from TX records: {len(deposit_ops)} rows")

        # Withdrawals
        withdrawal_ops = tx_df[tx_df["Operation"].str.contains("Withdraw", case=False, na=False)].copy()
        if len(withdrawal_ops) > 0:
            withdrawal_ops.to_csv(DST / "activity_withdrawals_from_tx.csv", index=False)
            print(f"  Withdrawals from TX records: {len(withdrawal_ops)} rows")

        # Funding fees
        funding_ops = tx_df[tx_df["Operation"].str.contains("Funding Fee", case=False, na=False)].copy()
        if len(funding_ops) > 0:
            funding_ops.to_csv(DST / "activity_funding_from_tx.csv", index=False)
            print(f"  Funding fees from TX records: {len(funding_ops)} rows")

    print("\n--- SUMMARY ---")
    out_files = sorted(DST.glob("*.csv"))
    for f in out_files:
        try:
            n = sum(1 for _ in open(f, encoding="utf-8-sig")) - 1
        except Exception:
            n = "?"
        print(f"  {f.name}: {n} rows")

    print(f"\nOutput folder: {DST}")
    print("Done!")


if __name__ == "__main__":
    main()
