from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path


@dataclass(frozen=True)
class ScanStats:
    rows: int
    unique_assets: int
    unique_asset_seconds: int
    unique_symbols_estimate: int
    unique_symbol_windows_15m_estimate: int


def _parse_utc_time_to_epoch_sec(s: str) -> int | None:
    s = (s or "").strip()
    if not s:
        return None
    # Example: "2025-06-02 15:51:40" (UTC)
    dt = datetime.strptime(s, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
    return int(dt.timestamp())


def _month_tx_file(year: int, month: int) -> Path:
    mm = f"{month:02d}"
    month_names = {
        1: "01. January",
        2: "02. February",
        3: "03. March",
        4: "04. April",
        5: "05. May",
        6: "06. June",
        7: "07. July",
        8: "08. August",
        9: "09. September",
        10: "10. October",
        11: "11. November",
        12: "12. December",
    }
    base = Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025")
    return base / month_names[month] / "Raw Files" / f"activity_transaction_records_{year}-{mm}.csv"


def scan_2025_transaction_records() -> ScanStats:
    rows = 0
    assets: set[str] = set()
    asset_seconds: set[tuple[str, int]] = set()

    # Rough estimate helpers for downstream API sizing:
    # If we price each asset via one symbol (USDT pair), then symbol ~ asset.
    # 15-minute windows: floor(epoch_sec / 900).
    symbol_windows_15m: set[tuple[str, int]] = set()

    for month in range(1, 13):
        p = _month_tx_file(2025, month)
        if not p.exists():
            continue
        print(f"[SCAN] {p}")
        with p.open("r", newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            for r in reader:
                rows += 1
                coin = (r.get("Coin") or "").strip().upper()
                if not coin:
                    continue
                t = _parse_utc_time_to_epoch_sec((r.get("UTC_Time") or "").strip())
                if t is None:
                    continue
                assets.add(coin)
                asset_seconds.add((coin, t))
                symbol_windows_15m.add((coin, t // 900))
                if rows % 200_000 == 0:
                    print(f"[PROGRESS] rows={rows:,} unique_asset_seconds={len(asset_seconds):,} unique_assets={len(assets):,}")

    return ScanStats(
        rows=rows,
        unique_assets=len(assets),
        unique_asset_seconds=len(asset_seconds),
        unique_symbols_estimate=len(assets),
        unique_symbol_windows_15m_estimate=len(symbol_windows_15m),
    )


def main() -> None:
    s = scan_2025_transaction_records()
    print("ScanStats:")
    print(f"- rows: {s.rows:,}")
    print(f"- unique_assets: {s.unique_assets:,}")
    print(f"- unique_asset_seconds: {s.unique_asset_seconds:,}")
    print(f"- unique_symbols_estimate: {s.unique_symbols_estimate:,}")
    print(f"- unique_symbol_windows_15m_estimate: {s.unique_symbol_windows_15m_estimate:,}")


if __name__ == "__main__":
    main()

