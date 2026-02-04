from __future__ import annotations

import argparse
import csv
import re
import shutil
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class MonthOut:
    month: str
    out_dir: Path
    out_csv: Path
    out_latest_csv: Path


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


def _infer_build_tag_from_filename(p: Path) -> str:
    # Expected pattern: pricing_transaction_time_binance_spot_1s_YYYYMMDD_HHMMSS.csv
    m = re.search(r"_([0-9]{8}_[0-9]{6})\.csv$", p.name)
    return m.group(1) if m else "unknown_build"


def split_tx_time_pricing_by_month(
    *,
    src_csv: Path,
    months: list[str],
    out_subdir_name: str = "Transaction-Time-Pricing",
) -> dict[str, int]:
    build_tag = _infer_build_tag_from_filename(src_csv)

    outs: dict[str, MonthOut] = {}
    for m in months:
        out_dir = _month_dir(m) / out_subdir_name
        out_dir.mkdir(parents=True, exist_ok=True)
        out_csv = out_dir / f"pricing_transaction_time_binance_spot_1s_{m}_{build_tag}.csv"
        out_latest = out_dir / "pricing_transaction_time_binance_spot_1s_latest.csv"
        outs[m] = MonthOut(month=m, out_dir=out_dir, out_csv=out_csv, out_latest_csv=out_latest)

    writers: dict[str, tuple[csv.writer, object]] = {}
    counts: dict[str, int] = {m: 0 for m in months}
    header: list[str] | None = None

    def _writer_for(month: str, hdr: list[str]) -> csv.writer:
        if month in writers:
            return writers[month][0]
        f = outs[month].out_csv.open("w", newline="", encoding="utf-8")
        w = csv.writer(f)
        w.writerow(hdr)
        writers[month] = (w, f)
        return w

    try:
        with src_csv.open("r", newline="", encoding="utf-8") as f:
            r = csv.DictReader(f)
            header = r.fieldnames
            if not header:
                raise ValueError("Source CSV missing header/fieldnames.")

            for row in r:
                rt = (row.get("rate_time") or "").strip()
                if len(rt) < 7:
                    continue
                key_month = rt[:7]  # YYYY-MM
                if key_month not in outs:
                    continue
                w = _writer_for(key_month, header)
                w.writerow([row.get(h, "") for h in header])
                counts[key_month] += 1
    finally:
        for _, fh in writers.values():
            try:
                fh.close()
            except Exception:
                pass

    # Write/overwrite "latest" convenience copies
    for m in months:
        src = outs[m].out_csv
        if src.exists():
            shutil.copy2(src, outs[m].out_latest_csv)

    return counts


def main() -> None:
    parser = argparse.ArgumentParser(description="Split full-year tx-time pricing CSV into monthly files under each month folder.")
    parser.add_argument(
        "--src-csv",
        default=r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\Transaction-Time-Pricing\pricing_transaction_time_binance_spot_1s_20260131_135357.csv",
        help="Full-year tx-time pricing CSV to split.",
    )
    parser.add_argument("--year", type=int, default=2025)
    parser.add_argument("--months", default="1-12", help="Month range, e.g., 1-12 or 4-6")
    args = parser.parse_args()

    if "-" in args.months:
        a, b = args.months.split("-", 1)
        month_ints = list(range(int(a), int(b) + 1))
    else:
        month_ints = [int(args.months)]

    months = [f"{args.year}-{m:02d}" for m in month_ints]
    src = Path(args.src_csv)
    if not src.exists():
        raise FileNotFoundError(f"Missing src-csv: {src}")

    print(f"[INFO] Source: {src}")
    print(f"[INFO] Months: {', '.join(months)}")
    counts = split_tx_time_pricing_by_month(src_csv=src, months=months)

    total = sum(counts.values())
    print(f"[DONE] total_rows_written={total:,}")
    for m in months:
        print(f"  - {m}: {counts[m]:,} rows")


if __name__ == "__main__":
    main()

