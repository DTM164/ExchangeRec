#!/usr/bin/env python3
"""
Multi-asset Deribit reconciliation generator.

Builds on reconcile_deribit.py to process multiple files (multiple assets/accounts)
and generate a consolidated workbook with hierarchical summaries.

Filename format: transaction_log-{UID}-{ASSET}-{start_date}_{end_date}.csv
Example: transaction_log-306909-BTC-1_1_2025, 5_00_00 AM_1_14_2026, 7_39_30 PM.csv

Extracts:
- Account (UID): 306909
- Asset: BTC
- Exchange: Deribit (inferred from context or hardcoded)
"""

from __future__ import annotations

import argparse
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import pandas as pd
import requests
import os

# Import functions from the single-token script (DO NOT MODIFY THAT SCRIPT)
from reconcile_deribit import (
    attach_prices,
    build_normalized_formulas,
    build_summary_formulas,
    compute_values,
    fetch_daily_prices_coingecko,
    load_raw,
)

# Optional account label mapping (UID -> friendly name)
ACCOUNT_LABELS = {
    "306909": "XBTOI_OTC",
}

PRICE_CACHE_DIR = Path("data/price_cache")


def parse_filename(filename: str) -> Dict[str, str]:
    """
    Parse Deribit filename to extract Account (UID) and Asset.

    Format: transaction_log-{UID}-{ASSET}-{start_date}_{end_date}.csv
    Example: transaction_log-306909-BTC-1_1_2025, 5_00_00 AM_1_14_2026, 7_39_30 PM.csv

    Returns:
        dict with keys: 'exchange', 'account', 'asset'
    """
    # Remove extension
    base = Path(filename).stem

    # Pattern: transaction_log-{UID}-{ASSET}-{rest}
    # Match: transaction_log-{numbers}-{uppercase letters}-{rest}
    match = re.match(r"transaction_log-(\d+)-([A-Z]+)-", base)
    if not match:
        raise ValueError(f"Cannot parse filename: {filename}. Expected format: transaction_log-{{UID}}-{{ASSET}}-{{dates}}.csv")

    uid = match.group(1)
    asset = match.group(2)

    return {
        "exchange": "deribit",  # Hardcoded for Deribit files
        "account": uid,
        "asset": asset,
    }


def load_all_raw(csv_paths: List[Path]) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """
    Load all CSV files and combine, keeping Raw data unmodified.

    Returns:
        raw_combined: concatenated raw CSV rows (original columns only)
        meta: DataFrame with Exchange, Account, Asset for each row (aligned by index)
    """
    raw_dfs = []
    meta_rows = []

    for csv_path in csv_paths:
        print(f"[info] Loading {csv_path.name}...")
        metadata = parse_filename(csv_path.name)
        account_label = ACCOUNT_LABELS.get(metadata["account"], metadata["account"])
        df = load_raw(csv_path)

        # Record metadata separately to keep Raw sheet untouched
        meta_rows.extend(
            [
                {
                    "Exchange": metadata["exchange"],
                    "Account": account_label,
                    "Asset": metadata["asset"],
                }
            ]
            * len(df)
        )

        raw_dfs.append(df)

    raw_combined = pd.concat(raw_dfs, ignore_index=True)
    meta = pd.DataFrame(meta_rows)

    # Sort both by the same keys while keeping alignment
    sort_keys = ["Exchange", "Account", "Asset", "Date", "ID"]
    raw_combined["__sort_id"] = range(len(raw_combined))
    meta["__sort_id"] = range(len(meta))
    combined = pd.concat([meta, raw_combined], axis=1)
    combined = combined.sort_values(sort_keys).reset_index(drop=True)
    meta = combined[["Exchange", "Account", "Asset"]]
    raw_combined = combined.drop(columns=["Exchange", "Account", "Asset", "__sort_id"])

    print(f"[info] Combined {len(csv_paths)} files into {len(raw_combined)} total transactions")
    print(f"[info] Accounts: {sorted(meta['Account'].unique())}")
    print(f"[info] Assets: {sorted(meta['Asset'].unique())}")

    return raw_combined, meta


def fetch_daily_prices_binance(symbol: str, start: datetime, end: datetime) -> pd.Series:
    """
    Fetch daily closes from Binance public klines API (no key required).
    Returns a Series indexed by date with close prices.
    """
    url = "https://api.binance.com/api/v3/klines"
    params = {
        "symbol": symbol.upper(),
        "interval": "1d",
        "startTime": int(start.timestamp() * 1000),
        "endTime": int(end.timestamp() * 1000),
        "limit": 1500,
    }
    resp = requests.get(url, params=params, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    if not data:
        raise RuntimeError("No klines returned from Binance.")
    df = pd.DataFrame(
        data,
        columns=[
            "open_time",
            "open",
            "high",
            "low",
            "close",
            "volume",
            "close_time",
            "quote_asset_volume",
            "number_of_trades",
            "taker_buy_base_asset_volume",
            "taker_buy_quote_asset_volume",
            "ignore",
        ],
    )
    df["Date"] = pd.to_datetime(df["open_time"], unit="ms").dt.date
    df["price"] = df["close"].astype(float)
    daily = df.groupby("Date")["price"].last()
    return daily


def load_price_cache(asset: str) -> Optional[pd.Series]:
    cache_file = PRICE_CACHE_DIR / f"{asset.upper()}_prices.csv"
    if not cache_file.exists():
        return None
    df = pd.read_csv(cache_file, parse_dates=["Date"])
    if "PriceUSD" not in df.columns:
        return None
    df["Date"] = df["Date"].dt.date
    return pd.Series(df["PriceUSD"].values, index=df["Date"])


def save_price_cache(asset: str, series: pd.Series, source: str) -> None:
    PRICE_CACHE_DIR.mkdir(parents=True, exist_ok=True)
    df = series.reset_index()
    df.columns = ["Date", "PriceUSD"]
    df["Source"] = source
    df.to_csv(PRICE_CACHE_DIR / f"{asset.upper()}_prices.csv", index=False)


def build_normalized_formulas_multi(raw_len: int, meta: pd.DataFrame) -> pd.DataFrame:
    """
    Build normalized formulas with Exchange/Account/Asset columns at the start.

    Raw Data columns (original Deribit layout, unmodified):
    A ID, B UserSeq, C Date, D Instrument, E Type, F Side, G Amount,
    H Base Amount, I Position, J Price, K Mark Price, L Index Price,
    M Settlement Price, N Cash Flow, O Funding, P Fee Rate, Q Fee Charged,
    R Fee Balance, S Change, T Balance, U Equity, V Trade ID, W Order ID,
    X Info, Y Note
    """
    rows: List[List[str]] = []

    for i in range(raw_len):
        r = i + 2  # Excel row (header on row 1)
        rows.append(
            [
                meta.iloc[i]["Exchange"],  # Exchange (literal value)
                meta.iloc[i]["Account"],  # Account (literal value)
                meta.iloc[i]["Asset"],  # Asset (literal value)
                f"=TEXT('Raw Data'!C{r},\"yyyy-mm\")",  # Month (Raw Date col C)
                f"='Raw Data'!C{r}",  # Date
                f"='Raw Data'!E{r}",  # Type
                f"=LOWER(F{r})",  # TypeLower (lowercase Type)
                f"='Raw Data'!N{r}",  # Cash Flow
                f"='Raw Data'!O{r}",  # Funding
                f"='Raw Data'!Q{r}",  # Fee Charged
                f"='Raw Data'!S{r}",  # Change
                f"='Raw Data'!T{r}",  # Balance
                # Settle/Delivery Change if type contains settlement or delivery
                f"=IF(OR(ISNUMBER(SEARCH(\"settlement\",G{r})),ISNUMBER(SEARCH(\"delivery\",G{r}))),L{r},0)",
                # Price from Price Data using serial dates, filtered by Asset (last on/before date)
                f"=IFERROR(LOOKUP(2,1/(( 'Price Data'!$C:$C=C{r})*( 'Price Data'!$D:$D<=INT(VALUE(E{r})))), 'Price Data'!$B:$B),\"\")",
                f"=H{r}*N{r}",  # Cash Flow USD
                f"=I{r}*N{r}",  # Funding USD
                f"=J{r}*N{r}",  # Fee Charged USD
                f"=K{r}*N{r}",  # Change USD
                f"=M{r}*N{r}",  # Settle/Delivery USD
                f"=L{r}*N{r}",  # Balance USD
            ]
        )

    cols = [
        "Exchange",
        "Account",
        "Asset",
        "Month",
        "Date",
        "Type",
        "TypeLower",
        "Cash Flow",
        "Funding",
        "Fee Charged",
        "Change",
        "Balance",
        "Settle/Delivery Change",
        "PriceUSD",
        "Cash Flow USD",
        "Funding USD",
        "Fee Charged USD",
        "Change USD",
        "Settle/Delivery USD",
        "Balance USD",
    ]
    return pd.DataFrame(rows, columns=cols)


def build_summary_by_asset(
    df_raw: pd.DataFrame,
    tolerance: float,
    opening_balances: Dict[Tuple[str, str, str], float],
) -> pd.DataFrame:
    """
    Build summary formulas grouped by Exchange/Account/Asset combination.

    Returns DataFrame with formulas for monthly summary per asset.
    """
    # Get unique combinations
    combinations = df_raw[["Account", "Asset"]].drop_duplicates().sort_values(["Account", "Asset"])
    months = sorted(df_raw["Date"].dt.to_period("M").astype(str).unique().tolist())
    first_month = months[0]

    rows: List[List[str]] = []

    for _, combo in combinations.iterrows():
        account = combo["Account"]
        asset = combo["Asset"]
        combo_key = ("deribit", account, asset)  # single exchange context

        # Filter months that have data for this combination
        combo_data = df_raw[(df_raw["Account"] == account) & (df_raw["Asset"] == asset)]
        combo_months = sorted(combo_data["Date"].dt.to_period("M").astype(str).unique().tolist())

        for i, m in enumerate(combo_months):
            r = len(rows) + 2  # Excel row (header on row 1)
            opening_bal = opening_balances.get(combo_key, 0.0)

            rows.append(
                [
                    account,  # Account
                    m,  # Month
                    asset,  # Asset
                    # Beginning Balance: first month = opening_balance, else prior month's ending observed
                    f'=IF($B{r}="{first_month}",{opening_bal}, L{r-1})' if i == 0 else f"=L{r-1}",
                    f"=SUMIFS(Normalized!$H:$H,Normalized!$B:$B,$A{r},Normalized!$C:$C,$C{r},Normalized!$D:$D,$B{r})",  # Total Cash Flow
                    f"=SUMIFS(Normalized!$I:$I,Normalized!$B:$B,$A{r},Normalized!$C:$C,$C{r},Normalized!$D:$D,$B{r})",  # Total Funding
                    f"=SUMIFS(Normalized!$J:$J,Normalized!$B:$B,$A{r},Normalized!$C:$C,$C{r},Normalized!$D:$D,$B{r})",  # Total Fees
                    f"=SUMIFS(Normalized!$M:$M,Normalized!$B:$B,$A{r},Normalized!$C:$C,$C{r},Normalized!$D:$D,$B{r})",  # Total Settlements/Deliveries
                    f"=SUMIFS(Normalized!$K:$K,Normalized!$B:$B,$A{r},Normalized!$C:$C,$C{r},Normalized!$D:$D,$B{r})-(E{r}+F{r}+G{r}+H{r})",  # Other Adjustments
                    f"=E{r}+F{r}+G{r}+H{r}+I{r}-E{r}",  # Total P&L (token) = Net - Cash
                    f"=E{r}+F{r}+G{r}+H{r}+I{r}",  # Net Activity (token)
                    f"=LOOKUP(2,1/((Normalized!$B:$B=$A{r})*(Normalized!$C:$C=$C{r})*(Normalized!$D:$D=$B{r})),Normalized!$L:$L)",  # Ending Balance (Observed)
                    f"=D{r}+K{r}",  # Ending Balance (Calculated)
                    f"=M{r}-L{r}",  # Reconciliation Difference
                    f'=IF(ABS(N{r})<={tolerance},"PASS","FAIL")',  # CHECK (Token)
                    "",  # spacer between token and USD sides
                    # USD side (similar structure, referencing USD columns in Normalized)
                    f"=IFERROR(LOOKUP(2,1/(( 'Price Data'!$C:$C=$C{r})*( 'Price Data'!$D:$D<=INT(EOMONTH(DATEVALUE($B{r}&\"-01\"),0)))), 'Price Data'!$B:$B),\"\")",  # Month-End Price USD -> column Q (last on/before month-end)
                    f"=IF($B{r}=\"{first_month}\",{opening_bal}*Q{r},IFERROR(LOOKUP(2,1/(( 'Price Data'!$C:$C=$C{r})*( 'Price Data'!$D:$D<=INT(EOMONTH(DATEVALUE($B{r}&\"-01\"),-1)))), 'Price Data'!$B:$B),\"\")*D{r})",  # Beginning Balance USD -> column R (prior month-end price on/before)
                    f"=SUMIFS(Normalized!$O:$O,Normalized!$B:$B,$A{r},Normalized!$C:$C,$C{r},Normalized!$D:$D,$B{r})",  # Total Cash Flow USD -> column S
                    f"=SUMIFS(Normalized!$P:$P,Normalized!$B:$B,$A{r},Normalized!$C:$C,$C{r},Normalized!$D:$D,$B{r})",  # Total Funding USD -> column T
                    f"=SUMIFS(Normalized!$Q:$Q,Normalized!$B:$B,$A{r},Normalized!$C:$C,$C{r},Normalized!$D:$D,$B{r})",  # Total Fees USD -> column U
                    f"=SUMIFS(Normalized!$T:$T,Normalized!$B:$B,$A{r},Normalized!$C:$C,$C{r},Normalized!$D:$D,$B{r})",  # Total Settlements/Deliveries USD -> column V
                    f"=SUMIFS(Normalized!$R:$R,Normalized!$B:$B,$A{r},Normalized!$C:$C,$C{r},Normalized!$D:$D,$B{r})-(S{r}+T{r}+U{r}+V{r})",  # Other Adjustments USD -> column W
                    f"=T{r}+U{r}+V{r}+W{r}",  # Total P&L USD -> column X
                    f"=L{r}*Q{r}",  # Ending Balance (Observed) USD -> column Y
                    f"=M{r}*Q{r}",  # Ending Balance (Calculated) USD -> column Z
                    f"=Z{r}-Y{r}",  # Reconciliation Difference USD -> column AA
                    f"=N{r}*Q{r}",  # USD Diff = Token Diff * Month-End Price -> column AB
                    f'=IF(ABS(AB{r})<={tolerance}*Q{r},"PASS","FAIL")',  # CHECK (USD) -> column AC
                ]
            )

    cols = [
        "Account",
        "Month",
        "Asset",
        "Beginning Balance",
        "Total Cash Flow",
        "Total Funding",
        "Total Fees",
        "Total Settlements/Deliveries",
        "Other Balance-Impacting Adjustments",
        "Total P&L (Token)",
        "Net Activity",
        "Ending Balance (Observed)",
        "Ending Balance (Calculated)",
        "Reconciliation Difference",
        "CHECK (Token)",
        "",  # spacer between token and USD sides
        "Month-End Price USD",
        "Beginning Balance USD",
        "Total Cash Flow USD",
        "Total Funding USD",
        "Total Fees USD",
        "Total Settlements/Deliveries USD",
        "Other Balance-Impacting Adjustments USD",
        "Total P&L USD",
        "Ending Balance (Observed) USD",
        "Ending Balance (Calculated) USD",
        "Reconciliation Difference USD",
        "USD Diff = Token Diff * Month-End Price",
        "CHECK (USD)",
    ]
    return pd.DataFrame(rows, columns=cols)


def generate_workbook_multi(
    csv_paths: List[Path],
    tolerance: float,
    opening_balances: Dict[Tuple[str, str, str], float],
    out_xlsx: Path,
    out_csv: Path,
    coingecko_ids: Dict[str, str],  # Asset -> Coingecko ID mapping
    quote_currency: str,
    skip_prices: bool,
) -> None:
    """
    Generate consolidated workbook from multiple CSV files.
    """
    # Load all files and combine (raw unchanged; metadata separate)
    raw_combined, meta = load_all_raw(csv_paths)
    df_with_meta = pd.concat([meta, raw_combined], axis=1)

    # Fetch prices for all unique assets
    price_series_all: Dict[str, pd.Series] = {}
    price_df_all: List[pd.DataFrame] = []

    if not skip_prices:
        assets = sorted(df_with_meta["Asset"].unique())
        start = raw_combined["Date"].min().normalize() - pd.Timedelta(days=1)
        end = raw_combined["Date"].max().normalize() + pd.Timedelta(days=1)

        for asset in assets:
            coingecko_id = coingecko_ids.get(asset, "bitcoin")  # Default to bitcoin if not specified
            price_series = None
            source_label = ""

            # 0) Cache first
            cache_series = load_price_cache(asset)
            if cache_series is not None:
                price_series = cache_series
                source_label = "Cache"
                print(f"[info] Using cached prices for {asset} ({len(price_series)} days)")

            # 1) Coingecko if no cache
            if price_series is None:
                try:
                    price_series = fetch_daily_prices_coingecko(coingecko_id, quote_currency, start, end)
                    source_label = "Coingecko"
                    save_price_cache(asset, price_series, source_label)
                except Exception as exc_coingecko:  # noqa: BLE001
                    print(f"[warn] Coingecko price fetch failed for {asset} ({exc_coingecko}); trying Binance...", file=sys.stderr)

            # 2) Binance fallback
            if price_series is None:
                symbol = f"{asset}USDT"
                try:
                    price_series = fetch_daily_prices_binance(symbol, start, end)
                    source_label = "Binance"
                    save_price_cache(asset, price_series, source_label)
                except Exception as exc_binance:  # noqa: BLE001
                    print(f"[warn] Binance price fetch failed for {asset} ({exc_binance}); checking stablecoin fallback...", file=sys.stderr)

            # 3) Stablecoin fallback to 1.0
            if price_series is None:
                if asset.upper() in ["USDC", "USDT"]:
                    dates = pd.date_range(start=start, end=end, freq="D")
                    price_series = pd.Series(1.0, index=dates.date)
                    source_label = "Fallback:1.0"
                    save_price_cache(asset, price_series, source_label)
                    print(f"[info] Using 1.0 fallback for stablecoin {asset}")
                else:
                    print(f"[warn] No prices for {asset}; USD conversions will be blank.", file=sys.stderr)

            if price_series is not None:
                price_series_all[asset] = price_series
                price_df = price_series.reset_index()
                price_df.columns = ["Date", "PriceUSD"]
                price_df["Asset"] = asset
                price_df["DateSerial"] = (pd.to_datetime(price_df["Date"]) - pd.Timestamp("1899-12-30")).dt.days
                price_df["Source"] = source_label
                price_df_all.append(price_df)
                print(f"[info] Fetched {len(price_series)} daily {quote_currency} prices for {asset} ({source_label})")

    # Combine price dataframes
    if price_df_all:
        price_df_combined = pd.concat(price_df_all, ignore_index=True)
    else:
        price_df_combined = pd.DataFrame(columns=["Date", "PriceUSD", "Asset", "DateSerial", "Source"])

    # Attach prices to raw data (asset-specific)
    if price_series_all:
        raw_with_prices_list = []
        for asset in df_with_meta["Asset"].unique():
            asset_data = df_with_meta[df_with_meta["Asset"] == asset].copy()
            if asset in price_series_all:
                asset_data = attach_prices(asset_data, price_series_all[asset], quote_currency)
            else:
                asset_data["PriceUSD"] = float("nan")
            raw_with_prices_list.append(asset_data)
        df_with_meta = pd.concat(raw_with_prices_list, ignore_index=True)
    else:
        df_with_meta["PriceUSD"] = float("nan")

    # Build formulas (use metadata-aligned frame)
    meta_for_norm = df_with_meta[["Exchange", "Account", "Asset"]].reset_index(drop=True)
    norm = build_normalized_formulas_multi(len(df_with_meta), meta_for_norm)
    summary_by_asset = build_summary_by_asset(df_with_meta, tolerance, opening_balances)

    # Write workbook
    with pd.ExcelWriter(out_xlsx, engine="openpyxl") as writer:
        raw_combined.to_excel(writer, index=False, sheet_name="Raw Data")
        if not price_df_combined.empty:
            price_df_combined.to_excel(writer, index=False, sheet_name="Price Data")
        else:
            pd.DataFrame(columns=["Date", "PriceUSD", "Asset", "DateSerial", "Source"]).to_excel(writer, index=False, sheet_name="Price Data")
        norm.to_excel(writer, index=False, sheet_name="Normalized")
        summary_by_asset.to_excel(writer, index=False, sheet_name="Summary by Asset")

        # Adjust Summary by Asset column widths to 10 for readability
        ws = writer.sheets["Summary by Asset"]
        for col_cells in ws.columns:
            col_letter = col_cells[0].column_letter
            ws.column_dimensions[col_letter].width = 10

    # Write CSV (summary only)
    summary_by_asset.to_csv(out_csv, index=False)

    print(f"[done] Multi-asset reconciliation: wrote {out_xlsx}")
    print(f"[info] Summary CSV: {out_csv}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Multi-asset Deribit balance-based monthly reconciliation")
    parser.add_argument("--csv", required=True, nargs="+", type=Path, help="Path(s) to Deribit transaction CSV(s)")
    parser.add_argument("--tolerance", type=float, default=0.003, help="Pass threshold for reconciliation difference")
    parser.add_argument(
        "--opening-balance",
        type=str,
        default="",
        help="Opening balances as 'Exchange:Account:Asset=balance' (comma-separated, e.g., 'deribit:306909:BTC=0,deribit:306909:ETH=0')",
    )
    parser.add_argument(
        "--coingecko-id",
        type=str,
        default="",
        help="Coingecko asset IDs as 'Asset=id' (comma-separated, e.g., 'BTC=bitcoin,ETH=ethereum')",
    )
    parser.add_argument("--quote-currency", default="usd", help="Quote currency for pricing (default usd)")
    parser.add_argument("--no-prices", action="store_true", help="Skip price fetch and USD conversions")
    parser.add_argument("--output-xlsx", type=Path, default=Path("deribit_multi_reconciliation.xlsx"))
    parser.add_argument("--output-csv", type=Path, default=Path("deribit_multi_reconciliation.csv"))
    args = parser.parse_args()

    # Parse opening balances
    opening_balances: Dict[Tuple[str, str, str], float] = {}
    if args.opening_balance:
        for entry in args.opening_balance.split(","):
            key, value = entry.split("=")
            exchange, account, asset = key.split(":")
            opening_balances[(exchange, account, asset)] = float(value)

    # Parse Coingecko IDs
    coingecko_ids: Dict[str, str] = {}
    if args.coingecko_id:
        for entry in args.coingecko_id.split(","):
            asset, coingecko_id = entry.split("=")
            coingecko_ids[asset] = coingecko_id

    generate_workbook_multi(
        csv_paths=args.csv,
        tolerance=args.tolerance,
        opening_balances=opening_balances,
        out_xlsx=args.output_xlsx,
        out_csv=args.output_csv,
        coingecko_ids=coingecko_ids,
        quote_currency=args.quote_currency,
        skip_prices=args.no_prices,
    )


if __name__ == "__main__":
    main()

