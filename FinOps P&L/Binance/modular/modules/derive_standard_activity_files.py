"""
Derive Standard Activity Files from Transaction Records
========================================================
When separate Binance exports (Transfer Report, Deposit Report, etc.) are not
available, this script derives the standard-format CSVs from the master
Transaction Records export so the pipeline can consume them.

Reads: activity_transaction_records_2026-02.csv (Transaction Records format)
Writes: activity_transfers.csv, activity_deposits_crypto.csv,
        activity_withdrawals_crypto.csv, activity_funding_fees.csv
"""

import pandas as pd
from pathlib import Path

RAW = Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2026\2026 - PNL\02. February\Raw Files")
MAJOR_UID = "35343395"


def main():
    tx_path = RAW / "activity_transaction_records_2026-02.csv"
    if not tx_path.exists():
        print(f"[ERROR] Transaction records not found: {tx_path}")
        return

    print("Loading transaction records...")
    df = pd.read_csv(tx_path, low_memory=False)
    df["UTC_Time"] = pd.to_datetime(df["UTC_Time"], errors="coerce")
    df["Change"] = pd.to_numeric(df["Change"], errors="coerce")
    print(f"  Total rows: {len(df)}")
    print(f"  Operations: {df['Operation'].nunique()} unique")

    # --- TRANSFERS ---
    # Pipeline expects: Major User ID, User ID, Tran ID, Tran Time, Status, Tran Type, Coin, Amount, From, To
    transfer_ops = df[df["Operation"].str.contains("Transfer", case=False, na=False)].copy()
    if len(transfer_ops) > 0:
        # Group paired transfer rows (one negative = out, one positive = in for same timestamp+coin)
        # For the pipeline, we need From/To accounts. Transaction records don't have this directly,
        # so we'll create a simplified format that the pipeline can handle.
        transfers = []
        for _, row in transfer_ops.iterrows():
            change = float(row["Change"])
            transfers.append({
                "Major User ID": MAJOR_UID,
                "User ID": str(row["User_ID"]),
                "Tran ID": "",
                "Tran Time": row["UTC_Time"].strftime("%Y-%m-%d %H:%M:%S") if pd.notna(row["UTC_Time"]) else "",
                "Status": "SUCCESS",
                "Tran Type": 29,
                "Coin": row["Coin"],
                "Amount": abs(change),
                "From": str(row["User_ID"]) if change < 0 else MAJOR_UID,
                "To": MAJOR_UID if change < 0 else str(row["User_ID"]),
            })
        transfers_df = pd.DataFrame(transfers)
        transfers_df.to_csv(RAW / "activity_transfers.csv", index=False)
        print(f"[OK] activity_transfers.csv: {len(transfers_df)} rows")
    else:
        print("[SKIP] No transfer operations found")

    # --- DEPOSITS ---
    # Pipeline expects: Major User ID, User ID, Trans Id, Trans Time, Asset, Deposit Type, Transfer Amount, Status, ...
    deposit_ops = df[df["Operation"].str.contains("Deposit", case=False, na=False)].copy()
    if len(deposit_ops) > 0:
        deposits = []
        for _, row in deposit_ops.iterrows():
            change = float(row["Change"])
            if change > 0:
                deposits.append({
                    "Major User ID": MAJOR_UID,
                    "User ID": str(row["User_ID"]),
                    "Trans Id": "",
                    "Trans Time": row["UTC_Time"].strftime("%Y-%m-%d %H:%M:%S") if pd.notna(row["UTC_Time"]) else "",
                    "Asset": row["Coin"],
                    "Deposit Type": 1,
                    "Transfer Amount": change,
                    "Status": 1,
                    "Price(USDT)": "",
                    "Amount(USDT)": "",
                    "Source Address": "",
                    "Target Address": "",
                    "TX ID": "",
                })
        deposits_df = pd.DataFrame(deposits)
        deposits_df.to_csv(RAW / "activity_deposits_crypto.csv", index=False)
        print(f"[OK] activity_deposits_crypto.csv: {len(deposits_df)} rows")
    else:
        print("[SKIP] No deposit operations found")

    # --- WITHDRAWALS ---
    # Pipeline expects: Major User ID, User ID, Trans Id, Trans Time, Asset, Withdraw Amount, Transaction Fee, Status, ...
    withdrawal_ops = df[df["Operation"].str.contains("Withdraw", case=False, na=False)].copy()
    if len(withdrawal_ops) > 0:
        withdrawals = []
        for _, row in withdrawal_ops.iterrows():
            change = float(row["Change"])
            if change < 0:
                withdrawals.append({
                    "Major User ID": MAJOR_UID,
                    "User ID": str(row["User_ID"]),
                    "Trans Id": "",
                    "Trans Time": row["UTC_Time"].strftime("%Y-%m-%d %H:%M:%S") if pd.notna(row["UTC_Time"]) else "",
                    "Asset": row["Coin"],
                    "Withdraw Amount": abs(change),
                    "Transaction Fee": 0,
                    "Status": "Completed",
                })
        withdrawals_df = pd.DataFrame(withdrawals)
        withdrawals_df.to_csv(RAW / "activity_withdrawals_crypto.csv", index=False)
        print(f"[OK] activity_withdrawals_crypto.csv: {len(withdrawals_df)} rows")
    else:
        print("[SKIP] No withdrawal operations found")

    # --- FUNDING FEES ---
    # Pipeline expects: Major User ID, User ID, Funding Fee Type, Asset, Symbol, Transaction ID, Datetime, Funding Fee
    funding_ops = df[df["Operation"].str.contains("Funding Fee", case=False, na=False)].copy()
    if len(funding_ops) > 0:
        funding = []
        for _, row in funding_ops.iterrows():
            change = float(row["Change"])
            account = str(row.get("Account", ""))
            fee_type = "COIN-M Futures" if "COIN" in account.upper() else "USD-M Futures"
            funding.append({
                "Major User ID": MAJOR_UID,
                "User ID": str(row["User_ID"]),
                "Funding Fee Type": fee_type,
                "Asset": row["Coin"],
                "Symbol": "",
                "Transaction ID": "",
                "Datetime": row["UTC_Time"].strftime("%Y-%m-%d %H:%M:%S") if pd.notna(row["UTC_Time"]) else "",
                "Funding Fee": change,
            })
        funding_df = pd.DataFrame(funding)
        funding_df.to_csv(RAW / "activity_funding_fees.csv", index=False)
        print(f"[OK] activity_funding_fees.csv: {len(funding_df)} rows")
    else:
        print("[SKIP] No funding fee operations found")

    print("\nDone! All standard activity files derived.")


if __name__ == "__main__":
    main()
