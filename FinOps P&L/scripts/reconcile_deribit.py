#!/usr/bin/env python3
"""
Deribit monthly balance-based reconciliation generator.

Outputs a 4-tab Excel workbook:
  1) Raw Data (as-provided CSV)
  2) Price Data (daily prices from Coingecko unless skipped)
  3) Normalized (formulas referencing Raw Data + Price Data)
  4) Monthly Summary (formulas that roll-forward balances; tolerance 0.003; BTC and USD sides)

Also writes a values-only CSV copy of the summary.

Assumptions:
- Base asset is as provided (e.g., BTC); balances are in that asset.
- First observed month starts at zero balance (override with --opening-balance).
- CHECK passes when |reconciliation difference| <= tolerance (default 0.003).

Planned extensions (hooks included):
- Multi-asset Deribit extracts (pass --asset to label outputs).
- Additional exchanges: add new normalizers and summaries in this folder.
- USD equivalents: supported when price sourcing is enabled (Coingecko market_chart_range).
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional

import pandas as pd
import requests


def load_raw(csv_path: Path) -> pd.DataFrame:
    df = pd.read_csv(csv_path, na_values=["null"])
    # Normalize dates before parsing:
    # - Strip whitespace
    # - Replace "Sept" with "Sep" so pandas can parse
    date_str = df["Date"].astype(str).str.strip().str.replace("Sept", "Sep", regex=False)
    df["Date"] = pd.to_datetime(date_str, dayfirst=True, errors="coerce")
    if df["Date"].isna().any():
        bad = df[df["Date"].isna()]
        print(f"[warn] {len(bad)} rows have unparseable dates; dropping them.")
        print(bad.head())
        df = df[df["Date"].notna()]
    df = df.sort_values(["Date", "ID"]).reset_index(drop=True)
    return df


def build_normalized_formulas(raw_len: int) -> pd.DataFrame:
    """
    Return a DataFrame of formulas that reference the Raw Data sheet.

    Raw Data column letters (1-indexed):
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
                f"=TEXT('Raw Data'!C{r},\"yyyy-mm\")",  # Month
                f"='Raw Data'!C{r}",  # Date
                f"='Raw Data'!E{r}",  # Type
                f"=LOWER(C{r})",  # TypeLower (lowercase Type)
                f"='Raw Data'!N{r}",  # Cash Flow
                f"='Raw Data'!O{r}",  # Funding
                f"='Raw Data'!Q{r}",  # Fee Charged
                f"='Raw Data'!S{r}",  # Change
                f"='Raw Data'!T{r}",  # Balance
                # Settle/Delivery Change if type contains settlement or delivery
                f"=IF(OR(ISNUMBER(SEARCH(\"settlement\",D{r})),ISNUMBER(SEARCH(\"delivery\",D{r}))),H{r},0)",
                # Price from Price Data using serial dates (Price Data column C holds serials)
                f"=LOOKUP(INT(VALUE(B{r})),'Price Data'!$C:$C,'Price Data'!$B:$B)",
                f"=E{r}*K{r}",  # Cash Flow USD
                f"=F{r}*K{r}",  # Funding USD
                f"=G{r}*K{r}",  # Fee Charged USD
                f"=H{r}*K{r}",  # Change USD
                f"=J{r}*K{r}",  # Settle/Delivery USD
                f"=I{r}*K{r}",  # Balance USD
            ]
        )

    cols = [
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


def build_summary_formulas(
    months: List[str],
    first_month: str,
    tolerance: float,
) -> pd.DataFrame:
    rows: List[List[str]] = []
    start_row = 2
    for i, m in enumerate(months):
        r = start_row + i
        rows.append(
            [
                m,  # Month label as plain text
                # Beginning Balance: first month = 0, else prior month's ending observed
                f'=IF($A{r}="{first_month}",0, J{r-1})',
                f"=SUMIFS(Normalized!$E:$E,Normalized!$A:$A,$A{r})",  # Total Cash Flow
                f"=SUMIFS(Normalized!$F:$F,Normalized!$A:$A,$A{r})",  # Total Funding
                f"=SUMIFS(Normalized!$G:$G,Normalized!$A:$A,$A{r})",  # Total Fees
                f"=SUMIFS(Normalized!$J:$J,Normalized!$A:$A,$A{r})",  # Total Settlements/Deliveries
                f"=SUMIFS(Normalized!$H:$H,Normalized!$A:$A,$A{r})-(C{r}+D{r}+E{r}+F{r})",  # Other Adjustments
                f"=C{r}+D{r}+E{r}+F{r}+G{r}-C{r}",  # Total P&L (BTC) = Net - Cash
                f"=C{r}+D{r}+E{r}+F{r}+G{r}",  # Net Activity (token)
                f"=LOOKUP(2,1/(Normalized!$A:$A=$A{r}),Normalized!$I:$I)",  # Ending Balance (Observed)
                f"=B{r}+I{r}",  # Ending Balance (Calculated)
                f"=K{r}-J{r}",  # Reconciliation Difference
                f'=IF(ABS(L{r})<={tolerance},"PASS","FAIL")',  # CHECK (Token)
                " ",  # spacer
                f"=LOOKUP(INT(EOMONTH(DATEVALUE($A{r}&\"-01\"),0)),'Price Data'!$C:$C,'Price Data'!$B:$B)",  # Month-End Price USD (last on/before month end using serials)
                f"=IF($A{r}=\"{first_month}\",0,LOOKUP(INT(EOMONTH(DATEVALUE($A{r}&\"-01\"),-1)),'Price Data'!$C:$C,'Price Data'!$B:$B)*B{r})",  # Beginning Balance USD (prior month-end price * begin tokens; first month => 0)
                f"=SUMIFS(Normalized!$L:$L,Normalized!$A:$A,$A{r})",  # Total Cash Flow USD
                f"=SUMIFS(Normalized!$M:$M,Normalized!$A:$A,$A{r})",  # Total Funding USD
                f"=SUMIFS(Normalized!$N:$N,Normalized!$A:$A,$A{r})",  # Total Fees USD
                f"=SUMIFS(Normalized!$P:$P,Normalized!$A:$A,$A{r})",  # Total Settlements/Deliveries USD
                f"=SUMIFS(Normalized!$O:$O,Normalized!$A:$A,$A{r})-(Q{r}+R{r}+S{r}+T{r})",  # Other Adjustments USD
                f"=Q{r}+R{r}+S{r}+T{r}+U{r}-Q{r}",  # Total P&L USD = Net USD - Cash USD
                " ",  # Net Activity USD removed per request
                f"=J{r}*O{r}",  # Ending Balance (Observed) USD = token ending observed * month-end price
                f"=K{r}*O{r}",  # Ending Balance (Calculated) USD = token ending calc * month-end price
                f"=Z{r}-Y{r}",  # Reconciliation Difference USD (calc - obs)
                f"=L{r}*O{r}",  # USD Diff via token diff * month-end price
                f'=IF(ABS(AA{r})<={tolerance}*O{r},"PASS","FAIL")',  # CHECK (USD)
            ]
        )

    cols = [
        "Month",
        "Beginning Balance",
        "Total Cash Flow",
        "Total Funding",
        "Total Fees",
        "Total Settlements/Deliveries",
        "Other Balance-Impacting Adjustments",
        "Total P&L (BTC)",
        "Net Activity",
        "Ending Balance (Observed)",
        "Ending Balance (Calculated)",
        "Reconciliation Difference",
        "CHECK (Token)",
        " ",  # spacer
        "Month-End Price USD",
        "Beginning Balance USD",
        "Total Cash Flow USD",
        "Total Funding USD",
        "Total Fees USD",
        "Total Settlements/Deliveries USD",
        "Other Balance-Impacting Adjustments USD",
        "Total P&L USD",
        " ",  # Net Activity USD removed placeholder
        "Ending Balance (Observed) USD",
        "Ending Balance (Calculated) USD",
        "Reconciliation Difference USD",
        "USD Diff = Token Diff * Month-End Price",
        "CHECK (USD)",
    ]
    return pd.DataFrame(rows, columns=cols)


def compute_values(
    df_raw: pd.DataFrame,
    tolerance: float,
    opening_balance: float | None,
    price_series: Optional[pd.Series] = None,
) -> pd.DataFrame:
    df = df_raw.copy()
    num_cols = ["Cash Flow", "Funding", "Fee Charged", "Fee Balance", "Change", "Balance", "Equity"]
    for col in num_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    df["Month"] = df["Date"].dt.to_period("M").astype(str)

    months = sorted(df["Month"].unique().tolist())
    first_month = months[0]
    settle_mask = df["Type"].str.contains("settlement|delivery", case=False, na=False)
    # month-end price lookup if available
    price_end_by_month: Dict[str, float] = {}
    if price_series is not None:
        price_end_by_month = (
            pd.Series(price_series)
            .groupby(pd.Series(price_series).index.to_series().astype("datetime64[ns]").dt.to_period("M").astype(str))
            .last()
            .to_dict()
        )

    rows = []
    prev_end = opening_balance if opening_balance is not None else None
    for i, m in enumerate(months):
        g = df[df["Month"] == m]
        g_bal = g.dropna(subset=["Balance"])
        # Beginning = prior month's ending observed, else first balance in month if None
        if i == 0:
            begin = opening_balance if opening_balance is not None else (g_bal.iloc[0]["Balance"] if not g_bal.empty else float("nan"))
        else:
            begin = prev_end if prev_end is not None else (g_bal.iloc[0]["Balance"] if not g_bal.empty else float("nan"))

        end = g_bal.iloc[-1]["Balance"] if not g_bal.empty else float("nan")
        cash = g["Cash Flow"].fillna(0).sum()
        funding = g["Funding"].fillna(0).sum()
        fees = g["Fee Charged"].fillna(0).sum()
        settlements = g.loc[settle_mask, "Change"].fillna(0).sum()
        net = g["Change"].fillna(0).sum()
        other = net - (cash + funding + fees + settlements)
        pnl = funding + fees + settlements + other  # matches summary row logic
        net_activity = cash + funding + fees + settlements + other
        calc_end = begin + net_activity
        diff = calc_end - end
        check_token = "PASS" if abs(diff) <= tolerance else "FAIL"

        month_end_price = price_end_by_month.get(m, float("nan"))
        # USD conversions if present
        if "PriceUSD" in df.columns:
            cash_usd = (g["Cash Flow USD"].fillna(0).sum()) if "Cash Flow USD" in g else float("nan")
            funding_usd = (g["Funding USD"].fillna(0).sum()) if "Funding USD" in g else float("nan")
            fees_usd = (g["Fee Charged USD"].fillna(0).sum()) if "Fee Charged USD" in g else float("nan")
            settlements_usd = (g["Settle/Delivery USD"].fillna(0).sum()) if "Settle/Delivery USD" in g else float("nan")
            net_usd = (g["Change USD"].fillna(0).sum()) if "Change USD" in g else float("nan")
            other_usd = net_usd - (cash_usd + funding_usd + fees_usd + settlements_usd)
            pnl_usd = funding_usd + fees_usd + settlements_usd + other_usd
            net_activity_usd = cash_usd + funding_usd + fees_usd + settlements_usd + other_usd
            end_usd = (end * month_end_price) if pd.notna(end) and pd.notna(month_end_price) else float("nan")
            calc_end_usd = (calc_end * month_end_price) if pd.notna(calc_end) and pd.notna(month_end_price) else float("nan")
            diff_usd = calc_end_usd - end_usd if pd.notna(calc_end_usd) and pd.notna(end_usd) else float("nan")
            diff_usd_token_scaled = diff * month_end_price if pd.notna(diff) and pd.notna(month_end_price) else float("nan")
            check_usd = "PASS" if (pd.notna(diff_usd_token_scaled) and abs(diff_usd_token_scaled) <= tolerance * month_end_price) else "FAIL"
        else:
            cash_usd = funding_usd = fees_usd = settlements_usd = net_usd = other_usd = pnl_usd = end_usd = calc_end_usd = diff_usd = month_end_price = net_activity_usd = float("nan")
            check_usd = "FAIL"

        rows.append(
            [
                m,
                begin,
                cash,
                funding,
                fees,
                settlements,
                other,
                pnl,
                net_activity,
                end,
                calc_end,
                diff,
                check_token,
                month_end_price,
                cash_usd,
                funding_usd,
                fees_usd,
                settlements_usd,
                other_usd,
                pnl_usd,
                end_usd,
                calc_end_usd,
                diff_usd,
                check_usd,
            ]
        )

        prev_end = end

    cols = [
        "Month",
        "Beginning Balance",
        "Total Cash Flow",
        "Total Funding",
        "Total Fees",
        "Total Settlements/Deliveries",
        "Other Balance-Impacting Adjustments",
        "Total P&L (BTC)",
        "Net Activity",
        "Ending Balance (Observed)",
        "Ending Balance (Calculated)",
        "Reconciliation Difference",
        "CHECK (Token)",
        "Month-End Price USD",
        "Total Cash Flow USD",
        "Total Funding USD",
        "Total Fees USD",
        "Total Settlements/Deliveries USD",
        "Other Balance-Impacting Adjustments USD",
        "Total P&L USD",
        "Ending Balance (Observed) USD",
        "Ending Balance (Calculated) USD",
        "Reconciliation Difference USD",
        "CHECK (USD)",
    ]
    return pd.DataFrame(rows, columns=cols)


def fetch_daily_prices_coingecko(asset_id: str, vs_currency: str, start: datetime, end: datetime) -> pd.Series:
    url = f"https://api.coingecko.com/api/v3/coins/{asset_id}/market_chart/range"
    params = {
        "vs_currency": vs_currency.lower(),
        "from": int(start.replace(tzinfo=timezone.utc).timestamp()),
        "to": int(end.replace(tzinfo=timezone.utc).timestamp()),
    }
    resp = requests.get(url, params=params, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    prices = data.get("prices", [])
    if not prices:
        raise RuntimeError("No prices returned from Coingecko.")
    df = pd.DataFrame(prices, columns=["ts_ms", "price"])
    df["Date"] = pd.to_datetime(df["ts_ms"], unit="ms", utc=True).dt.tz_convert(None).dt.date
    daily = df.groupby("Date")["price"].last()
    return daily


def attach_prices(df: pd.DataFrame, price_series: pd.Series, quote: str) -> pd.DataFrame:
    df = df.copy()
    df["PriceUSD"] = df["Date"].dt.date.map(price_series)
    # forward/backward fill if gaps
    df["PriceUSD"] = df["PriceUSD"].ffill().bfill()
    settle_mask = df["Type"].str.contains("settlement|delivery", case=False, na=False)
    df["Settle/Delivery Change"] = df["Change"].where(settle_mask, 0)
    # USD conversions
    df["Cash Flow USD"] = df["Cash Flow"] * df["PriceUSD"]
    df["Funding USD"] = df["Funding"] * df["PriceUSD"]
    df["Fee Charged USD"] = df["Fee Charged"] * df["PriceUSD"]
    df["Change USD"] = df["Change"] * df["PriceUSD"]
    df["Settle/Delivery USD"] = df["Settle/Delivery Change"] * df["PriceUSD"]
    return df


def generate_workbook(
    csv_path: Path,
    asset: str,
    tolerance: float,
    opening_balance: float | None,
    out_xlsx: Path,
    out_csv: Path,
    coingecko_id: Optional[str],
    quote_currency: str,
    skip_prices: bool,
) -> None:
    raw_source = load_raw(csv_path)
    raw = raw_source.copy()

    price_series = None
    price_df = None
    # Price enrichment (optional)
    if not skip_prices and coingecko_id:
        # pad start/end by 1 day to ensure boundary coverage (time zones, missing early ticks)
        start = raw["Date"].min().normalize() - pd.Timedelta(days=1)
        end = raw["Date"].max().normalize() + pd.Timedelta(days=1)
        try:
            price_series = fetch_daily_prices_coingecko(coingecko_id, quote_currency, start, end)
            print(f"[info] fetched {len(price_series)} daily {quote_currency} prices from Coingecko for {coingecko_id}")
            price_df = price_series.reset_index()
            price_df.columns = ["Date", "PriceUSD"]
            # Excel serial for robust LOOKUP
            price_df["DateSerial"] = (pd.to_datetime(price_df["Date"]) - pd.Timestamp("1899-12-30")).dt.days
        except Exception as exc:  # noqa: BLE001
            print(f"[warn] price fetch failed ({exc}); continuing without USD conversions.", file=sys.stderr)
            price_series = None
    if price_series is not None:
        raw = attach_prices(raw, price_series, quote_currency)
    else:
        raw["PriceUSD"] = float("nan")

    norm = build_normalized_formulas(len(raw))
    months = raw["Date"].dt.to_period("M").astype(str).unique().tolist()
    first_month = months[0]
    summary = build_summary_formulas(months, first_month=first_month, tolerance=tolerance)
    values_df = compute_values(raw, tolerance=tolerance, opening_balance=opening_balance, price_series=price_series)

    with pd.ExcelWriter(out_xlsx, engine="openpyxl") as writer:
        raw_source.to_excel(writer, index=False, sheet_name="Raw Data")
        if price_df is not None:
            price_df.to_excel(writer, index=False, sheet_name="Price Data")
        else:
            # still write empty header for consistency
            pd.DataFrame(columns=["Date", "PriceUSD", "DateSerial"]).to_excel(writer, index=False, sheet_name="Price Data")
        norm.to_excel(writer, index=False, sheet_name="Normalized")
        summary.to_excel(writer, index=False, sheet_name="Monthly Summary")

        # Optional: add a values-only sheet for quick inspection
        values_df.to_excel(writer, index=False, sheet_name="Values (for reference)")

    values_df.to_csv(out_csv, index=False)

    print(f"[done] {asset}: wrote {out_xlsx}")
    print(f"[info] values CSV: {out_csv}")
    token_col = "CHECK (Token)"
    usd_col = "CHECK (USD)"
    failing = values_df[(values_df[token_col] != "PASS") | (values_df[usd_col] != "PASS")]
    if not failing.empty:
        print("[warn] Some months FAIL reconciliation:")
        print(failing)
    else:
        print("[ok] All months PASS under tolerance.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Deribit balance-based monthly reconciliation")
    parser.add_argument("--csv", required=True, type=Path, help="Path to Deribit transaction CSV")
    parser.add_argument("--asset", default="BTC", help="Asset label for logs (does not affect math)")
    parser.add_argument("--tolerance", type=float, default=0.003, help="Pass threshold for reconciliation difference")
    parser.add_argument("--opening-balance", type=float, default=0.0, help="Assumed opening balance for the first month")
    parser.add_argument("--coingecko-id", default="bitcoin", help="Coingecko asset id for pricing (set blank to skip)")
    parser.add_argument("--quote-currency", default="usd", help="Quote currency for pricing (default usd)")
    parser.add_argument("--no-prices", action="store_true", help="Skip price fetch and USD conversions")
    parser.add_argument("--output-xlsx", type=Path, default=Path("deribit_monthly_reconciliation.xlsx"))
    parser.add_argument("--output-csv", type=Path, default=Path("deribit_monthly_reconciliation.csv"))
    args = parser.parse_args()

    generate_workbook(
        csv_path=args.csv,
        asset=args.asset,
        tolerance=args.tolerance,
        opening_balance=args.opening_balance,
        out_xlsx=args.output_xlsx,
        out_csv=args.output_csv,
        coingecko_id=None if args.no_prices else args.coingecko_id,
        quote_currency=args.quote_currency,
        skip_prices=args.no_prices,
    )


if __name__ == "__main__":
    main()
