"""
Run Spot FIFO PnL across all available months (analysis-only).

Outputs:
- Per-month daily-by-symbol rollup (manageable, audit-friendly)
- Per-month account summary

Location (user requested):
G:\\...\\PNL 2025\\SPOT PNL\\  (one level above month folders)
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

from spot_fifo_pnl import DailyClosePrices, FIFOInventory, compute_spot_fifo_for_month
from build_quantity_walk_v8 import QUOTE_ASSETS  # reuse parsing quote list


def _month_folders_2025(gdrive_base: Path) -> list[Path]:
    # PNL 2025 folders are named "01. January", "02. February", ...
    folders = [p for p in gdrive_base.iterdir() if p.is_dir() and p.name[:2].isdigit() and ". " in p.name]
    return sorted(folders, key=lambda p: p.name[:2])


def _month_str_from_folder(folder: Path) -> str:
    # folder name is like "04. April"
    mm = int(folder.name[:2])
    return f"2025-{mm:02d}"


def main() -> None:
    parser = argparse.ArgumentParser(description="Spot FIFO realized PnL (analysis-only)")
    parser.add_argument("--start", default="2025-01", help="Start month YYYY-MM (default 2025-01)")
    parser.add_argument("--end", default=None, help="End month YYYY-MM (inclusive); default = last available")
    args = parser.parse_args()

    # Load config
    config_path = Path(__file__).resolve().parents[1] / "config" / "config.json"
    cfg = json.loads(config_path.read_text(encoding="utf-8"))
    gdrive_base = Path(cfg["paths"]["gdrive_base"])
    account_mapping = cfg["account_mapping"]

    # Output folder: PNL 2025/SPOT PNL/
    out_root = gdrive_base / "SPOT PNL"
    out_root.mkdir(parents=True, exist_ok=True)

    folders = _month_folders_2025(gdrive_base)
    month_pairs = [(f, _month_str_from_folder(f)) for f in folders]

    # Filter to requested range
    start = args.start
    end = args.end
    month_pairs = [(f, m) for (f, m) in month_pairs if m >= start and (end is None or m <= end)]
    if not month_pairs:
        raise SystemExit("No month folders found in requested range.")

    inv = FIFOInventory()
    all_month_summaries = []

    for month_folder, month_str in month_pairs:
        prices_df = pd.read_csv(month_folder / "prices.csv")
        prices = DailyClosePrices(prices_df)

        daily_df, summary_df = compute_spot_fifo_for_month(
            month_folder=month_folder,
            month_str=month_str,
            account_mapping=account_mapping,
            quote_assets=QUOTE_ASSETS,
            prices=prices,
            inv=inv,
        )

        # Write per-month artifacts
        if len(daily_df) > 0:
            daily_out = out_root / f"spot_fifo_daily_symbol_{month_str}.csv"
            daily_df.to_csv(daily_out, index=False)

        if len(summary_df) > 0:
            summary_out = out_root / f"spot_fifo_summary_{month_str}.csv"
            summary_df.to_csv(summary_out, index=False)
            all_month_summaries.append(summary_df)

    if all_month_summaries:
        combined = pd.concat(all_month_summaries, ignore_index=True)
        combined_out = out_root / "spot_fifo_summary_ALL_2025.csv"
        combined.to_csv(combined_out, index=False)

    print(f"[DONE] Spot FIFO PnL outputs written to: {out_root}")


if __name__ == "__main__":
    main()

