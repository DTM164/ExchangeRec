from __future__ import annotations

import argparse
import csv
import os
import re
import shutil
import subprocess
import time
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

GDRIVE_BASE = Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025")

# .../FinOps P&L/Binance/scripts -> repo root
REPO_ROOT = Path(__file__).resolve().parents[3]
RUN_QW_PS1 = REPO_ROOT / "FinOps P&L" / "Binance" / "modular" / "modules" / "run_qw.ps1"
BUILD_BN_PY = REPO_ROOT / "FinOps P&L" / "Binance" / "scripts" / "build_pricing_data_bn_from_tx_time.py"

MONTH_FOLDERS = {
    "2025-01": "01. January",
    "2025-02": "02. February",
    "2025-03": "03. March",
    "2025-04": "04. April",
    "2025-05": "05. May",
    "2025-06": "06. June",
    "2025-07": "07. July",
    "2025-08": "08. August",
    "2025-09": "09. September",
    "2025-10": "10. October",
    "2025-11": "11. November",
    "2025-12": "12. December",
}

QW_STABLECOINS_HARDCODED = {"USDT", "USDC", "BUSD", "FDUSD"}


@dataclass(frozen=True)
class MonthRun:
    month: str
    prior_v: int | None
    new_v: int | None
    pricing_rows: int | None
    appended_zero_price_rows: int
    out_xlsx: Path | None
    notes: str


def _month_dir(month: str) -> Path:
    return GDRIVE_BASE / MONTH_FOLDERS[month]


def _latest_qw_version(month: str) -> int | None:
    d = _month_dir(month)
    pat = re.compile(rf"^Binance_Quantity_Walk_{month.replace('-', '')}_v(\d+)\.xlsx$", re.I)
    best: int | None = None
    for fn in os.listdir(d):
        m = pat.match(fn)
        if not m:
            continue
        v = int(m.group(1))
        if best is None or v > best:
            best = v
    return best


def _run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True)


def _count_rows(path: Path) -> int:
    with path.open("r", newline="", encoding="utf-8") as f:
        r = csv.reader(f)
        next(r, None)
        return sum(1 for _ in r)


def _read_daily_prices(month: str) -> dict[tuple[str, str], float]:
    """
    Mapping: (asset, yyyy-mm-dd) -> price_usd from month prices.csv.
    """
    p = _month_dir(month) / "prices.csv"
    if not p.exists():
        return {}
    out: dict[tuple[str, str], float] = {}
    with p.open("r", newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        for row in r:
            asset = (row.get("Asset") or "").strip().upper()
            dt = (row.get("Date") or "").strip()[:10]
            if not asset or not dt:
                continue
            try:
                out[(asset, dt)] = float(row.get("Price_USD") or 0.0)
            except Exception:
                out[(asset, dt)] = 0.0
    return out


def _iter_tx_keys(month: str) -> dict[str, set[str]]:
    """
    Needed keys for Pricing_Data_BN: coin -> set(rate_time_str).
    """
    tx = _month_dir(month) / "Raw Files" / f"activity_transaction_records_{month}.csv"
    if not tx.exists():
        raise FileNotFoundError(f"Missing Transaction Records monthly file: {tx}")
    needed: dict[str, set[str]] = defaultdict(set)
    with tx.open("r", newline="", encoding="utf-8-sig") as f:
        r = csv.DictReader(f)
        for row in r:
            coin = (row.get("Coin") or "").strip().upper()
            rt = (row.get("UTC_Time") or "").strip()[:19]
            if not coin or not rt:
                continue
            needed[coin].add(rt)
    return needed


def _iter_bn_keys(pricing_bn_csv: Path) -> dict[str, set[str]]:
    present: dict[str, set[str]] = defaultdict(set)
    with pricing_bn_csv.open("r", newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        for row in r:
            coin = (row.get("base_asset") or "").strip().upper()
            rt = (row.get("rate_time") or "").strip()[:19]
            if not coin or not rt:
                continue
            present[coin].add(rt)
    return present


def _append_zero_rows_for_daily_missing(month: str, pricing_bn_csv: Path) -> int:
    """
    If a (coin, second) is missing from pricing_data_bn.csv *and* the daily price is also missing/0,
    append a 0.0 row so the missing pricing is explicit.
    """
    daily = _read_daily_prices(month)
    needed = _iter_tx_keys(month)
    present = _iter_bn_keys(pricing_bn_csv)

    for sc in list(needed.keys()):
        if sc in QW_STABLECOINS_HARDCODED:
            needed.pop(sc, None)

    to_append: list[list[str | float]] = []
    for coin, ts_set in needed.items():
        miss = ts_set - present.get(coin, set())
        for rt in miss:
            dt = rt[:10]
            if daily.get((coin, dt), 0.0) == 0.0:
                to_append.append([coin, "USDT", 0.0, rt, dt])

    if not to_append:
        return 0

    with pricing_bn_csv.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        for row in sorted(to_append, key=lambda r: (str(r[0]), str(r[3]))):
            w.writerow(row)
    return len(to_append)


def main() -> None:
    parser = argparse.ArgumentParser(description="Refresh 2025 Quantity Walk month files using transaction-time pricing (pricing-only change).")
    parser.add_argument("--year", type=int, default=2025)
    parser.add_argument("--months", default="1-12", help="Month range, e.g., 1-12 or 1-5")
    parser.add_argument("--skip-month", action="append", default=[], help="Month to skip (YYYY-MM). Can be repeated.")
    args = parser.parse_args()

    if "-" in args.months:
        a, b = args.months.split("-", 1)
        month_ints = list(range(int(a), int(b) + 1))
    else:
        month_ints = [int(args.months)]

    months = [f"{args.year}-{m:02d}" for m in month_ints]
    skips = set(args.skip_month or [])

    if not RUN_QW_PS1.exists():
        raise FileNotFoundError(f"Missing: {RUN_QW_PS1}")
    if not BUILD_BN_PY.exists():
        raise FileNotFoundError(f"Missing: {BUILD_BN_PY}")

    runs: list[MonthRun] = []
    started = time.time()

    for month in months:
        if month in skips:
            runs.append(MonthRun(month=month, prior_v=_latest_qw_version(month), new_v=None, pricing_rows=None, appended_zero_price_rows=0, out_xlsx=None, notes="SKIPPED"))
            continue

        prior_v = _latest_qw_version(month)
        if prior_v is None:
            runs.append(MonthRun(month=month, prior_v=None, new_v=None, pricing_rows=None, appended_zero_price_rows=0, out_xlsx=None, notes="NO_PRIOR_QW_FOUND"))
            continue

        new_v = prior_v + 1
        month_dir = _month_dir(month)
        pricing_bn = month_dir / "pricing_data_bn.csv"

        print(f"\n[MONTH] {month} | prior_v={prior_v} -> new_v={new_v}")

        if pricing_bn.exists():
            backup = month_dir / f"pricing_data_bn_backup_tx_time_{time.strftime('%Y%m%d_%H%M%S')}.csv"
            shutil.copy2(pricing_bn, backup)

        _run(["python", "-u", str(BUILD_BN_PY), "--month", month])

        pricing_rows_pre = _count_rows(pricing_bn) if pricing_bn.exists() else 0
        appended = _append_zero_rows_for_daily_missing(month, pricing_bn)
        pricing_rows_final = _count_rows(pricing_bn) if pricing_bn.exists() else 0

        _run(
            [
                "powershell",
                "-NoProfile",
                "-ExecutionPolicy",
                "Bypass",
                "-File",
                str(RUN_QW_PS1),
                "-Month",
                month,
                "-OutVersion",
                str(new_v),
            ]
        )

        out_xlsx = month_dir / f"Binance_Quantity_Walk_{month.replace('-', '')}_v{new_v}.xlsx"
        runs.append(
            MonthRun(
                month=month,
                prior_v=prior_v,
                new_v=new_v,
                pricing_rows=pricing_rows_final,
                appended_zero_price_rows=appended,
                out_xlsx=out_xlsx if out_xlsx.exists() else None,
                notes=f"pricing_rows_pre_append={pricing_rows_pre:,} pricing_rows_final={pricing_rows_final:,}",
            )
        )

    elapsed = time.time() - started
    print("\n====================")
    print(f"[DONE] months={len(months)} elapsed_minutes={elapsed/60:,.1f}")
    print("====================")
    for r in runs:
        print(
            f"{r.month} prior_v={r.prior_v} new_v={r.new_v} pricing_rows={r.pricing_rows} "
            f"appended_zeros={r.appended_zero_price_rows} out={r.out_xlsx} notes={r.notes}"
        )


if __name__ == "__main__":
    main()

