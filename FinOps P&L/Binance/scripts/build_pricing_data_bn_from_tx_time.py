from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path


STABLECOINS_1P0_FOR_QW = {"TUSD", "USDP", "DAI"}  # QW already hardcodes USDT/USDC/BUSD/FDUSD


@dataclass(frozen=True)
class BuildResult:
    month: str
    tx_rows_scanned: int
    unique_keys_needed: int
    rows_written: int
    keys_missing_after_match: int


def _month_dir(month: str) -> Path:
    month_names = {
        "01": "01. January",
        "02": "02. February",
        "03": "03. March",
        "04": "04. April",
        "05": "05. May",
        "06": "06. June",
        "07": "07. July",
        "08": "08. August",
        "09": "09. September",
        "10": "10. October",
        "11": "11. November",
        "12": "12. December",
    }
    yyyy, mm = month.split("-", 1)
    base = Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025")
    return base / month_names[mm]


def _find_latest_tx_time_pricing_csv(tx_time_dir: Path) -> Path:
    cands = sorted(tx_time_dir.glob("pricing_transaction_time_binance_spot_1s_*.csv"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not cands:
        raise FileNotFoundError(f"No tx-time pricing CSVs found in: {tx_time_dir}")
    return cands[0]


def build_pricing_data_bn_from_tx_time(
    *,
    month: str,
    tx_records_csv: Path,
    tx_time_pricing_csv: Path,
    out_pricing_data_bn_csv: Path,
) -> BuildResult:
    # Build needed keys: (asset -> set[rate_time_str])
    needed: dict[str, set[str]] = defaultdict(set)
    tx_rows = 0
    with tx_records_csv.open("r", newline="", encoding="utf-8-sig") as f:
        r = csv.DictReader(f)
        for row in r:
            tx_rows += 1
            coin = (row.get("Coin") or "").strip().upper()
            rt = (row.get("UTC_Time") or "").strip()
            if not coin or not rt:
                continue
            # Only keep "YYYY-MM-DD HH:MM:SS"
            if len(rt) >= 19:
                rt = rt[:19]
            needed[coin].add(rt)

    unique_needed = sum(len(v) for v in needed.values())

    out_pricing_data_bn_csv.parent.mkdir(parents=True, exist_ok=True)

    # Stream tx-time pricing and write only needed rows into a minimal QW-compatible schema.
    rows_written = 0
    with (
        tx_time_pricing_csv.open("r", newline="", encoding="utf-8") as src,
        out_pricing_data_bn_csv.open("w", newline="", encoding="utf-8") as out,
    ):
        rr = csv.DictReader(src)
        w = csv.writer(out)
        w.writerow(["base_asset", "quote_asset", "exchange_rate", "rate_time", "dt"])

        # Optional: include 1.0 pricing for stablecoins that QW does NOT hardcode.
        for sc in sorted(STABLECOINS_1P0_FOR_QW):
            for rt in sorted(needed.get(sc, set())):
                w.writerow([sc, "USDT", 1.0, rt, rt[:10]])
                rows_written += 1
            needed.pop(sc, None)

        for row in rr:
            base_asset = (row.get("base_asset") or "").strip().upper()
            rate_time = (row.get("rate_time") or "").strip()
            rate = (row.get("rate") or "").strip()
            if not base_asset or not rate_time:
                continue
            if len(rate_time) >= 19:
                rate_time = rate_time[:19]
            bucket = needed.get(base_asset)
            if not bucket or rate_time not in bucket:
                continue
            if rate == "":
                # Do not emit blank-rate rows (QW formulas can interpret missing matches poorly).
                continue

            w.writerow([base_asset, "USDT", float(rate), rate_time, rate_time[:10]])
            rows_written += 1
            bucket.remove(rate_time)
            if not bucket:
                needed.pop(base_asset, None)

    missing = sum(len(v) for v in needed.values())
    return BuildResult(
        month=month,
        tx_rows_scanned=tx_rows,
        unique_keys_needed=unique_needed,
        rows_written=rows_written,
        keys_missing_after_match=missing,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Build month pricing_data_bn.csv from transaction-time pricing output.")
    parser.add_argument("--month", required=True, help="Month in YYYY-MM (e.g., 2025-06)")
    parser.add_argument(
        "--tx-time-pricing-csv",
        default=None,
        help="Optional tx-time pricing CSV to source from. If omitted, uses month-local Raw Files/Transaction-Time-Pricing if present, else falls back to the year-root Transaction-Time-Pricing folder.",
    )
    args = parser.parse_args()

    month_dir = _month_dir(args.month)
    tx_records_csv = month_dir / "Raw Files" / f"activity_transaction_records_{args.month}.csv"
    if not tx_records_csv.exists():
        raise FileNotFoundError(f"Missing month tx records CSV: {tx_records_csv}")

    if args.tx_time_pricing_csv:
        tx_time_pricing_csv = Path(args.tx_time_pricing_csv)
    else:
        # Prefer month-local split file (much smaller than full-year).
        month_local = month_dir / "Raw Files" / "Transaction-Time-Pricing" / "pricing_transaction_time_binance_spot_1s_latest.csv"
        if month_local.exists():
            tx_time_pricing_csv = month_local
        else:
            # Fallback to full-year folder.
            tx_time_dir = _month_dir("2025-01").parent / "Transaction-Time-Pricing"
            tx_time_pricing_csv = _find_latest_tx_time_pricing_csv(tx_time_dir)

    out_pricing_data_bn_csv = month_dir / "pricing_data_bn.csv"

    print(f"[INFO] Month: {args.month}")
    print(f"[INFO] Tx records: {tx_records_csv}")
    print(f"[INFO] Tx-time pricing source: {tx_time_pricing_csv}")
    print(f"[INFO] Output pricing_data_bn.csv: {out_pricing_data_bn_csv}")

    res = build_pricing_data_bn_from_tx_time(
        month=args.month,
        tx_records_csv=tx_records_csv,
        tx_time_pricing_csv=tx_time_pricing_csv,
        out_pricing_data_bn_csv=out_pricing_data_bn_csv,
    )

    print(
        "[DONE] "
        + f"tx_rows_scanned={res.tx_rows_scanned:,} "
        + f"unique_keys_needed={res.unique_keys_needed:,} "
        + f"rows_written={res.rows_written:,} "
        + f"keys_missing_after_match={res.keys_missing_after_match:,}"
    )


if __name__ == "__main__":
    main()

