from __future__ import annotations

import csv
from pathlib import Path

import openpyxl


def main() -> None:
    qw_path = Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\06. June\Binance_Quantity_Walk_202506_v27.xlsx")
    stmt_spot = Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\06. June\Raw Files\statement_spot.csv")

    rust3_uid = "1089181156"
    asset = "USDC"

    print(f"[INPUT] QW: {qw_path}")
    print(f"[INPUT] Spot statement: {stmt_spot}")
    print(f"[TARGET] Rust 3 UID={rust3_uid}, Asset={asset}")

    # ---- Check statement coverage (spot) ----
    n = 0
    dates: list[str] = []
    totals: list[str] = []
    with stmt_spot.open("r", newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if (row.get("User ID") or "").strip() != rust3_uid:
                continue
            if (row.get("Asset") or "").strip().upper() != asset:
                continue
            n += 1
            dates.append((row.get("Date (UTC)") or "").strip())
            totals.append((row.get("Total") or "").strip())

    print(f"[STATEMENT] Rust3/USDC rows in June statement_spot.csv: {n}")
    if n:
        dmin = min(dates)
        dmax = max(dates)
        # show the last observed total as a quick sanity check
        last_total = None
        for d, t in sorted(zip(dates, totals), key=lambda x: x[0]):
            last_total = t
        print(f"[STATEMENT] Date range: {dmin} .. {dmax}")
        print(f"[STATEMENT] Last observed Total: {last_total}")
    else:
        print("[STATEMENT] No USDC rows for Rust 3 appear in June spot statements.")

    # ---- Check Quantity Walk opening balance cell (Full_Detail) ----
    wb = openpyxl.load_workbook(str(qw_path), data_only=False, read_only=True)
    ws = wb["Full_Detail"]

    # Find the Full_Detail header row and key columns
    header_row = None
    col_account = col_asset = col_wallet = col_open = None
    for r_idx, row in enumerate(ws.iter_rows(min_row=1, max_row=400, max_col=120, values_only=True), start=1):
        norm = [str(v).strip().lower() if v is not None else "" for v in row]
        if "account_name" in norm and "asset" in norm and "opening_bal" in norm:
            header_row = r_idx
            col_account = norm.index("account_name") + 1
            col_asset = norm.index("asset") + 1
            col_open = norm.index("opening_bal") + 1
            col_wallet = (norm.index("wallet") + 1) if "wallet" in norm else None
            break

    print(f"[QW] Full_Detail header_row={header_row} cols account={col_account} asset={col_asset} wallet={col_wallet} opening={col_open}")
    if header_row is None:
        raise RuntimeError("Could not locate Full_Detail header row")

    # Use iter_rows(values_only=True) for speed; ws.cell() in a big loop is very slow.
    hits = []
    max_scan_rows = 250000
    for r_idx, row in enumerate(
        ws.iter_rows(min_row=header_row + 1, max_row=header_row + max_scan_rows, max_col=max(col_open, col_asset, col_account), values_only=True),
        start=header_row + 1,
    ):
        acct = row[col_account - 1] if col_account - 1 < len(row) else None
        sym = row[col_asset - 1] if col_asset - 1 < len(row) else None
        if acct is None and sym is None:
            continue
        if (str(acct or "").strip().lower() == "rust 3") and (str(sym or "").strip().upper() == asset):
            opening_val = row[col_open - 1] if col_open - 1 < len(row) else None
            wallet_val = row[col_wallet - 1] if col_wallet and (col_wallet - 1 < len(row)) else None
            hits.append(
                {
                    "row": r_idx,
                    "wallet": str(wallet_val).strip() if wallet_val is not None else "",
                    "opening": opening_val,
                }
            )
            if len(hits) >= 20:
                break

    print(f"[QW] Rust3/USDC rows found in Full_Detail: {len(hits)}")
    for h in hits[:10]:
        print(f"  - row={h['row']}, wallet={h['wallet']!r}, opening_cell={h['opening']!r}")


if __name__ == "__main__":
    main()

