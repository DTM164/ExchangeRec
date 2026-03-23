"""
Build a Deribit quantity walk summary (Coinbase-style formatting).

Monthly raw files (optional) created by split_deribit_raw_files_by_month.py:
  G:\\Shared drives\\Financial Ops Documents\\Dans Folder\\Quantity Walk\\Deribit\\PNL 2025\\<MM. Month>\\Raw Files\\<Account>\\
  G:\\Shared drives\\Financial Ops Documents\\Dans Folder\\Quantity Walk\\Deribit\\PNL 2026\\<MM. Month>\\Raw Files\\<Account>\\
"""

from __future__ import annotations

import argparse
import json
import re
from datetime import datetime
from pathlib import Path

import pandas as pd
import requests
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils.dataframe import dataframe_to_rows
from openpyxl.formatting.rule import CellIsRule


DEFAULT_DERIBIT_ROOT = Path(
    r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Deribit"
)
DEFAULT_RAW_ROOT = DEFAULT_DERIBIT_ROOT / "Raw Files"
DEFAULT_PRICE_CACHE = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "price_cache"
    / "Imported_Cached_Price_Data.csv"
)
DEFAULT_BINANCE_PRICES_ROOT = Path(
    r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance"
)
DEFAULT_COINGECKO_CONFIG = Path(
    r"C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Binance\modular\config\config.json"
)

EXCHANGE_NAME = "DERIBIT"

ACCOUNT_DISPLAY = {
    "Main": "XBTOI",
    "USDC_MM": "USDC_MM",
    "ExchangeTesting": "ExchangeTesting",
    "XBTOI_OTC": "XBTOI_OTC",
    "XBTOI_Strategy_1": "XBTOI_Strategy_1",
    "XBTOI_EMM": "XBTOI_EMM",
    "XBTOI_FIRM": "XBTOI_FIRM",
}

SUMMARY_HEADERS = [
    "Exchange",
    "Account",
    "Token",
    "Opening Balance (Token)",
    "Realised PNL (Tokens)",
    "Funding",
    "Fees",
    "Settlements/Deliveries",
    "Transfers",
    "Deposits",
    "Withdrawals",
    "Other Adjustments",
    "Closing Balance (Token)",
    "Token Movement Control",
]
USD_HEADERS = [h for h in SUMMARY_HEADERS if h != "Token Movement Control"]

RAW_COLUMNS = [
    "Exchange",
    "Account",
    "Token",
    "Date",
    "Type",
    "TypeLower",
    "Side",
    "Amount",
    "Base Amount",
    "Position",
    "Price",
    "Mark Price",
    "Index Price",
    "Settlement Price",
    "Cash Flow",
    "Funding",
    "Fee Charged",
    "Change",
    "Balance",
    "Trade ID",
    "Order ID",
    "Info",
    "Note",
    "RowNum",
    "Adj Change",
]

HEADER_FILL = PatternFill(start_color="CFE8D5", end_color="CFE8D5", fill_type="solid")
HEADER_FONT = Font(bold=True)


def _month_folder_name(year: int, month: int) -> str:
    return datetime(year, month, 1).strftime("%m. %B")


def _parse_uid_asset(filename: str) -> tuple[str | None, str | None]:
    match = re.match(r"transaction_log-(\d+)-([A-Z0-9]+)-", filename)
    if not match:
        return None, None
    return match.group(1), match.group(2)


def _collect_master_files(raw_root: Path) -> dict[tuple[str, str], list[Path]]:
    combos: dict[tuple[str, str], list[Path]] = {}
    for account_dir in sorted([p for p in raw_root.iterdir() if p.is_dir()]):
        for csv_path in account_dir.glob("*.csv"):
            _, asset = _parse_uid_asset(csv_path.name)
            if asset:
                combos.setdefault((account_dir.name, asset), []).append(csv_path)
    return combos


def _load_master_raw_data(master_raw_root: Path) -> pd.DataFrame:
    frames: list[pd.DataFrame] = []
    master_files = _collect_master_files(master_raw_root)
    for (account_name, asset), paths in sorted(
        master_files.items(), key=lambda x: (x[0][0], x[0][1])
    ):
        account_display = ACCOUNT_DISPLAY.get(account_name, account_name)
        for p in paths:
            df = pd.read_csv(p)
            df["Exchange"] = EXCHANGE_NAME
            df["Account"] = account_display
            df["Token"] = asset
            df["TypeLower"] = df.get("Type", "").astype(str).str.lower()
            df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
            sort_cols = ["Account", "Token", "Date"]
            if "UserSeq" in df.columns:
                sort_cols.append("UserSeq")
            elif "ID" in df.columns:
                sort_cols.append("ID")
            df = df.sort_values(sort_cols)
            for col in RAW_COLUMNS:
                if col not in df.columns:
                    df[col] = None
            df = df[RAW_COLUMNS]
            frames.append(df)

    if not frames:
        raise FileNotFoundError(f"No raw files found under {master_raw_root}")

    raw = pd.concat(frames, ignore_index=True)
    raw["Date"] = pd.to_datetime(raw["Date"], errors="coerce")
    raw = raw[raw["Date"].notna()]
    raw = raw.sort_values(["Account", "Token", "Date"]).reset_index(drop=True)
    raw["RowNum"] = raw.index + 2  # Excel row number (header is row 1)
    raw["Balance"] = pd.to_numeric(raw["Balance"], errors="coerce")
    raw["Change"] = pd.to_numeric(raw["Change"], errors="coerce")
    balance_diff = raw.groupby(["Account", "Token"])["Balance"].diff()
    adj_change = raw["Change"].copy()
    adj_change = adj_change.fillna(0)
    diff_mask = balance_diff.notna() & ((balance_diff - adj_change).abs() > 1e-12)
    adj_change.loc[diff_mask] = balance_diff.loc[diff_mask]
    raw["Adj Change"] = adj_change.fillna(0)
    return raw


def _load_coingecko_config(config_path: Path) -> dict:
    if not config_path.exists():
        raise FileNotFoundError(f"CoinGecko config not found: {config_path}")
    with open(config_path, "r", encoding="utf-8") as f:
        config = json.load(f)
    coingecko = config.get("coingecko", {})
    token_map = config.get("token_to_coingecko", {})
    stablecoins = set(config.get("stablecoins", []))
    token_map = {**token_map, "PAXG": "pax-gold"}
    return {
        "api_key": coingecko.get("api_key"),
        "pro_url": coingecko.get("pro_url"),
        "public_url": coingecko.get("public_url"),
        "rate_limit_delay_seconds": coingecko.get("rate_limit_delay_seconds", 1.5),
        "token_to_coingecko": token_map,
        "stablecoins": stablecoins,
    }


def _fetch_coingecko_daily_prices(
    token: str,
    coingecko_id: str,
    start_date: pd.Timestamp,
    end_date: pd.Timestamp,
    cfg: dict,
) -> pd.DataFrame:
    pro_url = cfg.get("pro_url")
    public_url = cfg.get("public_url")
    base_url = pro_url or public_url
    if not base_url:
        return pd.DataFrame(columns=["Date", "PriceUSD", "Asset"])
    api_key = cfg.get("api_key")
    headers = {"accept": "application/json"}
    start_ts = int(start_date.timestamp())
    end_ts = int((end_date + pd.Timedelta(days=1)).timestamp())

    def _request(url_root: str, use_key: bool) -> requests.Response:
        hdrs = dict(headers)
        if use_key and api_key:
            hdrs["x-cg-pro-api-key"] = api_key
        url = f"{url_root}/coins/{coingecko_id}/market_chart/range"
        params = {"vs_currency": "usd", "from": start_ts, "to": end_ts}
        return requests.get(url, params=params, headers=hdrs, timeout=30)

    try:
        resp = _request(base_url, use_key=("pro-api" in base_url))
        if resp.status_code in (401, 403) and public_url and public_url != base_url:
            resp = _request(public_url, use_key=False)
        resp.raise_for_status()
        prices = resp.json().get("prices", [])
    except Exception:
        prices = []
    if not prices:
        return _fetch_coingecko_month_end_prices(
            token, coingecko_id, start_date, end_date, cfg
        )

    df = pd.DataFrame(prices, columns=["ts", "PriceUSD"])
    df["Date"] = pd.to_datetime(df["ts"], unit="ms").dt.normalize()
    df = df.groupby("Date", as_index=False)["PriceUSD"].last()
    df["Asset"] = token
    return df[["Date", "PriceUSD", "Asset"]]


def _fetch_coingecko_month_end_prices(
    token: str,
    coingecko_id: str,
    start_date: pd.Timestamp,
    end_date: pd.Timestamp,
    cfg: dict,
) -> pd.DataFrame:
    pro_url = cfg.get("pro_url")
    public_url = cfg.get("public_url")
    base_url = pro_url or public_url
    if not base_url:
        return pd.DataFrame(columns=["Date", "PriceUSD", "Asset"])
    api_key = cfg.get("api_key")

    month_ends = pd.date_range(
        start=start_date, end=end_date, freq="M"
    ).normalize()
    if start_date.normalize() not in month_ends:
        pass

    rows = []
    for dt in month_ends:
        date_str = dt.strftime("%d-%m-%Y")
        url = f"{base_url}/coins/{coingecko_id}/history"
        params = {"date": date_str}
        headers = {"accept": "application/json"}
        if api_key and "pro-api" in base_url:
            headers["x-cg-pro-api-key"] = api_key
        try:
            resp = requests.get(url, params=params, headers=headers, timeout=30)
            if resp.status_code in (401, 403) and public_url and public_url != base_url:
                resp = requests.get(
                    f"{public_url}/coins/{coingecko_id}/history",
                    params=params,
                    headers={"accept": "application/json"},
                    timeout=30,
                )
            resp.raise_for_status()
            data = resp.json()
            price = (
                data.get("market_data", {})
                .get("current_price", {})
                .get("usd")
            )
            if price:
                rows.append({"Date": dt, "PriceUSD": price, "Asset": token})
        except Exception:
            continue

    if not rows:
        return pd.DataFrame(columns=["Date", "PriceUSD", "Asset"])
    return pd.DataFrame(rows)


def _load_price_data(
    price_cache: Path,
    binance_prices_root: Path | None,
    assets_needed: set[str],
    date_min: pd.Timestamp,
    date_max: pd.Timestamp,
    coingecko_config_path: Path,
) -> pd.DataFrame:
    if not price_cache.exists():
        raise FileNotFoundError(f"Price cache not found: {price_cache}")
    df = pd.read_csv(price_cache)
    df = df.rename(columns={"PriceUSD": "PriceUSD", "Asset": "Asset"})
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df[df["Date"].notna()][["Date", "PriceUSD", "Asset"]]

    missing_assets = assets_needed - set(df["Asset"].dropna().unique())
    if binance_prices_root and missing_assets:
        prices_files = []
        for year_folder in ["PNL 2025", "PNL 2026"]:
            base = binance_prices_root / year_folder
            if base.exists():
                prices_files.extend(list(base.rglob("prices.csv")))

        binance_frames: list[pd.DataFrame] = []
        for p in prices_files:
            try:
                bdf = pd.read_csv(p, usecols=["Date", "Asset", "Price_USD"])
            except Exception:
                continue
            bdf = bdf[bdf["Asset"].isin(missing_assets)]
            if bdf.empty:
                continue
            bdf = bdf.rename(columns={"Price_USD": "PriceUSD"})
            bdf["Date"] = pd.to_datetime(bdf["Date"], errors="coerce")
            bdf = bdf[bdf["Date"].notna()][["Date", "PriceUSD", "Asset"]]
            binance_frames.append(bdf)

        if binance_frames:
            df = pd.concat([df] + binance_frames, ignore_index=True)
            missing_assets = assets_needed - set(df["Asset"].dropna().unique())

    if missing_assets:
        cfg = _load_coingecko_config(coingecko_config_path)
        token_map = cfg.get("token_to_coingecko", {})
        stablecoins = cfg.get("stablecoins", set())
        fetch_assets = [a for a in missing_assets if a not in stablecoins]
        fetched = []
        for token in fetch_assets:
            cg_id = token_map.get(token)
            if not cg_id:
                continue
            fetched.append(
                _fetch_coingecko_daily_prices(token, cg_id, date_min, date_max, cfg)
            )
        if fetched:
            df = pd.concat([df] + fetched, ignore_index=True)

    df = df.drop_duplicates(subset=["Date", "Asset"], keep="last")
    return df


def _write_dataframe(ws, df: pd.DataFrame) -> None:
    for row in dataframe_to_rows(df, index=False, header=True):
        ws.append(row)


def _sumifs_expr(col_letter: str, row: int, type_filter: str | None = None) -> str:
    base = (
        f"SUMIFS('Raw Data'!${col_letter}$2:${col_letter}$1048576,"
        f"'Raw Data'!$B$2:$B$1048576,$B{row},"
        f"'Raw Data'!$C$2:$C$1048576,$C{row},"
        f"'Raw Data'!$D$2:$D$1048576,\">=\"&$B$2,"
        f"'Raw Data'!$D$2:$D$1048576,\"<\"&($B$1+1)"
    )
    if type_filter:
        base += f",'Raw Data'!$F$2:$F$1048576,\"{type_filter}\""
    return base + ")"


def _write_summary_sheet(
    ws,
    combos: list[tuple[str, str]],
    month_end: datetime,
    raw_last_row: int,
) -> None:
    ws["A1"] = "Month End"
    ws["B1"] = month_end
    ws["A2"] = "Month Start"
    ws["B2"] = "=EOMONTH($B$1,-1)+1"

    ws["A4"] = "Tokens"
    header_row = 5
    for col_idx, header in enumerate(SUMMARY_HEADERS, start=1):
        cell = ws.cell(row=header_row, column=col_idx, value=header)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(horizontal="center")

    token_start = header_row + 1
    for i, (account, token) in enumerate(combos):
        r = token_start + i
        ws.cell(row=r, column=1, value=EXCHANGE_NAME)
        ws.cell(row=r, column=2, value=account)
        ws.cell(row=r, column=3, value=token)

        raw_b = f"'Raw Data'!$B$2:$B${raw_last_row}"
        raw_c = f"'Raw Data'!$C$2:$C${raw_last_row}"
        raw_d = f"'Raw Data'!$D$2:$D${raw_last_row}"
        raw_s = f"'Raw Data'!$S$2:$S${raw_last_row}"
        raw_x = f"'Raw Data'!$X$2:$X${raw_last_row}"
        lookup_open = (
            f"LOOKUP(2,1/(("
            f"{raw_b}=$B{r})*({raw_c}=$C{r})*({raw_d}<$B$2)"
            f"),{raw_s})"
        )
        lookup_close = (
            f"LOOKUP(2,1/(("
            f"{raw_b}=$B{r})*({raw_c}=$C{r})*({raw_d}<($B$1+1))"
            f"),{raw_s})"
        )
        opening = (
            f"=IFERROR(INDEX({raw_s},"
            f"MAXIFS({raw_x},{raw_b},$B{r},{raw_c},$C{r},{raw_d},\"<\"&$B$2)-1"
            f"),IFERROR({lookup_open},0))"
        )
        closing = (
            f"=IFERROR(INDEX({raw_s},"
            f"MAXIFS({raw_x},{raw_b},$B{r},{raw_c},$C{r},{raw_d},\"<\"&($B$1+1))-1"
            f"),IFERROR({lookup_close},D{r}))"
        )

        ws.cell(row=r, column=4, value=opening)
        ws.cell(row=r, column=5, value=f"={_sumifs_expr('O', r, 'trade')}")
        ws.cell(row=r, column=6, value=f"={_sumifs_expr('P', r)}")
        ws.cell(row=r, column=7, value=f"={_sumifs_expr('Q', r)}")
        change_col = "Y"
        ws.cell(
            row=r,
            column=8,
            value=(
                f"={_sumifs_expr(change_col, r, '*settlement*')}+"
                f"{_sumifs_expr(change_col, r, '*delivery*')}"
            ),
        )
        ws.cell(row=r, column=9, value=f"={_sumifs_expr(change_col, r, 'transfer')}")
        ws.cell(row=r, column=10, value=f"={_sumifs_expr(change_col, r, 'deposit')}")
        ws.cell(row=r, column=11, value=f"={_sumifs_expr(change_col, r, 'withdrawal')}")
        ws.cell(
            row=r,
            column=12,
            value=f"={_sumifs_expr(change_col, r)}-(E{r}+F{r}+G{r}+H{r}+I{r}+J{r}+K{r})",
        )
        ws.cell(row=r, column=13, value=closing)
        ws.cell(
            row=r,
            column=14,
            value=f"=D{r}+E{r}+F{r}+G{r}+H{r}+I{r}+J{r}+K{r}+L{r}-M{r}",
        )

    token_end = token_start + len(combos) - 1
    token_sum = token_end + 1
    ws.cell(row=token_sum, column=3, value="SUM")
    for col_idx in range(4, 15):
        col_letter = chr(64 + col_idx)
        ws.cell(row=token_sum, column=col_idx, value=f"=SUM({col_letter}{token_start}:{col_letter}{token_end})")

    usd_label_row = token_sum + 2
    usd_header_row = usd_label_row + 1
    usd_start = usd_header_row + 1
    usd_end = usd_start + len(combos) - 1
    usd_sum = usd_end + 1

    ws.cell(row=usd_label_row, column=1, value="USD Values")
    for col_idx, header in enumerate(USD_HEADERS, start=1):
        cell = ws.cell(row=usd_header_row, column=col_idx, value=header)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(horizontal="center")

    for i, _ in enumerate(combos):
        r_usd = usd_start + i
        r_token = token_start + i
        ws.cell(row=r_usd, column=1, value=f"=A{r_token}")
        ws.cell(row=r_usd, column=2, value=f"=B{r_token}")
        ws.cell(row=r_usd, column=3, value=f"=C{r_token}")

        price_expr = (
            f"IF(OR($C{r_usd}=\"USDC\",$C{r_usd}=\"USDT\"),1,"
            f"IFERROR(LOOKUP(2,1/(('Price Data'!$C$2:$C$1048576=$C{r_usd})*"
            f"('Price Data'!$A$2:$A$1048576<=$B$1)),'Price Data'!$B$2:$B$1048576),0))"
        )

        ws.cell(row=r_usd, column=4, value=f"=D{r_token}*({price_expr})")
        ws.cell(row=r_usd, column=5, value=f"=E{r_token}*({price_expr})")
        ws.cell(row=r_usd, column=6, value=f"=F{r_token}*({price_expr})")
        ws.cell(row=r_usd, column=7, value=f"=G{r_token}*({price_expr})")
        ws.cell(row=r_usd, column=8, value=f"=H{r_token}*({price_expr})")
        ws.cell(row=r_usd, column=9, value=f"=I{r_token}*({price_expr})")
        ws.cell(row=r_usd, column=10, value=f"=J{r_token}*({price_expr})")
        ws.cell(row=r_usd, column=11, value=f"=K{r_token}*({price_expr})")
        ws.cell(row=r_usd, column=12, value=f"=L{r_token}*({price_expr})")
        ws.cell(row=r_usd, column=13, value=f"=M{r_token}*({price_expr})")
        # USD section excludes Token Movement Control column

    ws.cell(row=usd_sum, column=3, value="SUM")
    for col_idx in range(4, 14):
        col_letter = chr(64 + col_idx)
        ws.cell(row=usd_sum, column=col_idx, value=f"=SUM({col_letter}{usd_start}:{col_letter}{usd_end})")

    # Currency formatting for USD section
    for r in range(usd_start, usd_sum + 1):
        for c in range(4, 14):
            ws.cell(row=r, column=c).number_format = "$#,##0.00"

    # Negative values in red (Tokens + USD + PNL Analysis)
    neg_rule = CellIsRule(operator="lessThan", formula=["0"], font=Font(color="9C0006"))
    ws.conditional_formatting.add(f"D{token_start}:N{token_sum}", neg_rule)
    ws.conditional_formatting.add(f"D{usd_start}:M{usd_sum}", neg_rule)

    # PNL Analysis (USD)
    pnl_start = usd_sum + 2
    ws.cell(row=pnl_start, column=2, value="PNL Analysis (USD)")
    labels = [
        "Opening Balance (USD)",
        "Closing Balance (USD)",
        "Net Transfers (USD)",
        "Realised PNL (USD)",
        "Funding (USD)",
        "Fees (USD)",
        "Settlements/Deliveries (USD)",
        "Other Adjustments (USD)",
        "Total PNL (USD)",
        "Calculated Closing (USD)",
        "Closing Diff (USD)",
    ]
    values = [
        f"=D{usd_sum}",
        f"=M{usd_sum}",
        f"=I{usd_sum}+J{usd_sum}+K{usd_sum}",
        f"=E{usd_sum}",
        f"=F{usd_sum}",
        f"=G{usd_sum}",
        f"=H{usd_sum}",
        f"=L{usd_sum}",
        None,  # Total PNL (computed below)
        None,  # Calculated Closing (computed below)
        None,  # Closing Diff (computed below)
    ]

    for i, label in enumerate(labels):
        row = pnl_start + 1 + i
        ws.cell(row=row, column=2, value=label)
        if values[i]:
            ws.cell(row=row, column=4, value=values[i])

    total_pnl_row = pnl_start + 1 + labels.index("Total PNL (USD)")
    calc_close_row = pnl_start + 1 + labels.index("Calculated Closing (USD)")
    close_diff_row = pnl_start + 1 + labels.index("Closing Diff (USD)")

    ws.cell(
        row=total_pnl_row,
        column=4,
        value=f"=D{pnl_start + 4}+D{pnl_start + 5}+D{pnl_start + 6}+D{pnl_start + 7}+D{pnl_start + 8}",
    )
    ws.cell(
        row=calc_close_row,
        column=4,
        value=f"=D{pnl_start + 1}+D{pnl_start + 3}+D{total_pnl_row}",
    )
    ws.cell(
        row=close_diff_row,
        column=4,
        value=f"=D{pnl_start + 2}-D{calc_close_row}",
    )

    for r in range(pnl_start + 1, close_diff_row + 1):
        ws.cell(row=r, column=4).number_format = "$#,##0.00"
    ws.conditional_formatting.add(f"D{pnl_start + 1}:D{close_diff_row}", neg_rule)

    # Bold sum rows
    for c in range(1, 15):
        ws.cell(row=token_sum, column=c).font = Font(bold=True)
    for c in range(1, 14):
        ws.cell(row=usd_sum, column=c).font = Font(bold=True)


def _write_summary_values(
    ws,
    raw_df: pd.DataFrame,
    price_df: pd.DataFrame,
    combos: list[tuple[str, str]],
    month_end: datetime,
) -> None:
    month_start = (pd.Timestamp(month_end) + pd.offsets.MonthEnd(-1) + pd.Timedelta(days=1)).normalize()
    month_end_ts = pd.Timestamp(month_end).normalize()
    month_end_exclusive = month_end_ts + pd.Timedelta(days=1)

    ws["A1"] = "Month End"
    ws["B1"] = month_end_ts
    ws["A2"] = "Month Start"
    ws["B2"] = month_start

    ws["A4"] = "Tokens"
    header_row = 5
    for col_idx, header in enumerate(SUMMARY_HEADERS, start=1):
        cell = ws.cell(row=header_row, column=col_idx, value=header)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(horizontal="center")

    raw = raw_df.copy()
    raw["Date"] = pd.to_datetime(raw["Date"], errors="coerce")
    raw = raw[raw["Date"].notna()]
    raw["TypeLower"] = raw.get("TypeLower", raw.get("Type", "")).astype(str).str.lower()

    price = price_df.copy()
    price["Date"] = pd.to_datetime(price["Date"], errors="coerce")
    price = price[price["Date"].notna()]

    def month_end_price(asset: str) -> float:
        if asset in {"USDC", "USDT"}:
            return 1.0
        subset = price[(price["Asset"] == asset) & (price["Date"] <= month_end_ts)]
        if subset.empty:
            return 0.0
        return float(subset.sort_values("Date").iloc[-1]["PriceUSD"])

    token_rows = []
    for account, token in combos:
        subset = raw[(raw["Account"] == account) & (raw["Token"] == token)]
        opening = subset[subset["Date"] < month_start]["Balance"].iloc[-1] if not subset[subset["Date"] < month_start].empty else 0.0
        closing = subset[subset["Date"] < month_end_exclusive]["Balance"].iloc[-1] if not subset[subset["Date"] < month_end_exclusive].empty else opening
        in_month = subset[(subset["Date"] >= month_start) & (subset["Date"] < month_end_exclusive)]

        realized = in_month.loc[in_month["TypeLower"] == "trade", "Cash Flow"].sum()
        funding = in_month["Funding"].sum()
        fees = in_month["Fee Charged"].sum()
        settlements = in_month.loc[
            in_month["TypeLower"].str.contains("settlement|delivery", regex=True),
            "Adj Change",
        ].sum()
        transfers = in_month.loc[in_month["TypeLower"] == "transfer", "Adj Change"].sum()
        deposits = in_month.loc[in_month["TypeLower"] == "deposit", "Adj Change"].sum()
        withdrawals = in_month.loc[in_month["TypeLower"] == "withdrawal", "Adj Change"].sum()
        other = in_month["Adj Change"].sum() - (
            realized + funding + fees + settlements + transfers + deposits + withdrawals
        )
        tmc = opening + realized + funding + fees + settlements + transfers + deposits + withdrawals + other - closing

        token_rows.append(
            [
                EXCHANGE_NAME,
                account,
                token,
                float(opening),
                float(realized),
                float(funding),
                float(fees),
                float(settlements),
                float(transfers),
                float(deposits),
                float(withdrawals),
                float(other),
                float(closing),
                float(tmc),
            ]
        )

    start_row = header_row + 1
    for i, row in enumerate(token_rows):
        for j, val in enumerate(row, start=1):
            ws.cell(row=start_row + i, column=j, value=val)

    token_end = start_row + len(token_rows) - 1
    token_sum = token_end + 1
    ws.cell(row=token_sum, column=3, value="SUM")
    for col_idx in range(4, 15):
        col_letter = chr(64 + col_idx)
        ws.cell(row=token_sum, column=col_idx, value=f"=SUM({col_letter}{start_row}:{col_letter}{token_end})")

    usd_label_row = token_sum + 2
    usd_header_row = usd_label_row + 1
    usd_start = usd_header_row + 1
    usd_end = usd_start + len(token_rows) - 1
    usd_sum = usd_end + 1

    ws.cell(row=usd_label_row, column=1, value="USD Values")
    for col_idx, header in enumerate(USD_HEADERS, start=1):
        cell = ws.cell(row=usd_header_row, column=col_idx, value=header)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(horizontal="center")

    usd_rows = []
    for i, row in enumerate(token_rows):
        price_val = month_end_price(row[2])
        usd_row = [
            row[0],
            row[1],
            row[2],
            row[3] * price_val,
            row[4] * price_val,
            row[5] * price_val,
            row[6] * price_val,
            row[7] * price_val,
            row[8] * price_val,
            row[9] * price_val,
            row[10] * price_val,
            row[11] * price_val,
            row[12] * price_val,
        ]
        usd_rows.append(usd_row)
        for j, val in enumerate(usd_row, start=1):
            ws.cell(row=usd_start + i, column=j, value=val)

    ws.cell(row=usd_sum, column=3, value="SUM")
    for col_idx in range(4, 14):
        col_letter = chr(64 + col_idx)
        ws.cell(row=usd_sum, column=col_idx, value=f"=SUM({col_letter}{usd_start}:{col_letter}{usd_end})")

    # Currency formatting for USD section
    for r in range(usd_start, usd_sum + 1):
        for c in range(4, 14):
            ws.cell(row=r, column=c).number_format = "$#,##0.00"

    neg_rule = CellIsRule(operator="lessThan", formula=["0"], font=Font(color="9C0006"))
    ws.conditional_formatting.add(f"D{start_row}:N{token_sum}", neg_rule)
    ws.conditional_formatting.add(f"D{usd_start}:M{usd_sum}", neg_rule)

    # PNL Analysis (USD) values
    pnl_start = usd_sum + 2
    ws.cell(row=pnl_start, column=2, value="PNL Analysis (USD)")
    opening_usd = sum(row[3] for row in usd_rows)
    closing_usd = sum(row[12] for row in usd_rows)
    net_transfers = sum(row[8] + row[9] + row[10] for row in usd_rows)
    realized_usd = sum(row[4] for row in usd_rows)
    funding_usd = sum(row[5] for row in usd_rows)
    fees_usd = sum(row[6] for row in usd_rows)
    settle_usd = sum(row[7] for row in usd_rows)
    other_usd = sum(row[11] for row in usd_rows)
    total_pnl = realized_usd + funding_usd + fees_usd + settle_usd + other_usd
    calc_close = opening_usd + net_transfers + total_pnl
    close_diff = closing_usd - calc_close

    labels_vals = [
        ("Opening Balance (USD)", opening_usd),
        ("Closing Balance (USD)", closing_usd),
        ("Net Transfers (USD)", net_transfers),
        ("Realised PNL (USD)", realized_usd),
        ("Funding (USD)", funding_usd),
        ("Fees (USD)", fees_usd),
        ("Settlements/Deliveries (USD)", settle_usd),
        ("Other Adjustments (USD)", other_usd),
        ("Total PNL (USD)", total_pnl),
        ("Calculated Closing (USD)", calc_close),
        ("Closing Diff (USD)", close_diff),
    ]

    for i, (label, val) in enumerate(labels_vals):
        row = pnl_start + 1 + i
        ws.cell(row=row, column=2, value=label)
        ws.cell(row=row, column=4, value=val)
        ws.cell(row=row, column=4).number_format = "$#,##0.00"
    close_diff_row = pnl_start + 1 + labels_vals.index(("Closing Diff (USD)", close_diff))
    ws.conditional_formatting.add(f"D{pnl_start + 1}:D{close_diff_row}", neg_rule)

    for c in range(1, 15):
        ws.cell(row=token_sum, column=c).font = Font(bold=True)
    for c in range(1, 14):
        ws.cell(row=usd_sum, column=c).font = Font(bold=True)


def _normalize_version_tag(version: str) -> str:
    v = str(version or "").strip()
    if not v:
        return "V1"
    if not v.upper().startswith("V"):
        v = f"V{v}"
    return v.upper()


def _parse_version_from_name(path: Path) -> int:
    match = re.search(r"-V(\d+)", path.name, flags=re.IGNORECASE)
    if match:
        return int(match.group(1))
    return 0


def _parse_month_from_folder(folder_name: str) -> int | None:
    match = re.match(r"^(\d{2})\.", folder_name)
    if not match:
        return None
    return int(match.group(1))


def _find_latest_month_files(deribit_root: Path, year: int) -> dict[int, Path]:
    month_root = deribit_root / f"PNL {year}"
    month_files: dict[int, Path] = {}
    if not month_root.exists():
        return month_files

    for month_dir in sorted([p for p in month_root.iterdir() if p.is_dir()]):
        month_num = _parse_month_from_folder(month_dir.name)
        if not month_num:
            continue
        files = [
            f
            for f in month_dir.iterdir()
            if f.is_file()
            and f.suffix.lower() == ".xlsx"
            and f.name.startswith("Deribit Quantity Walk")
        ]
        if not files:
            continue

        final_files = [f for f in files if " FINAL" in f.name]
        candidates = final_files or files
        latest = sorted(
            candidates, key=lambda p: (_parse_version_from_name(p), p.stat().st_mtime)
        )[-1]
        month_files[month_num] = latest
    return month_files


def build_annual_report(year: int, deribit_root: Path) -> Path:
    month_files = _find_latest_month_files(deribit_root, year)
    if not month_files:
        raise FileNotFoundError(f"No monthly files found for {year}.")

    months = [
        (1, "Jan"),
        (2, "Feb"),
        (3, "Mar"),
        (4, "Apr"),
        (5, "May"),
        (6, "Jun"),
        (7, "Jul"),
        (8, "Aug"),
        (9, "Sep"),
        (10, "Oct"),
        (11, "Nov"),
        (12, "Dec"),
    ]

    def extract_usd_rows(path: Path) -> list[dict]:
        wb = load_workbook(path, data_only=True)
        ws = wb["Summary Values"]
        usd_label_row = None
        for r in range(1, ws.max_row + 1):
            if ws[f"A{r}"].value == "USD Values":
                usd_label_row = r
                break
        if usd_label_row is None:
            return []
        header_row = usd_label_row + 1
        data_rows: list[dict] = []
        r = header_row + 1
        while True:
            account = ws.cell(row=r, column=2).value
            token = ws.cell(row=r, column=3).value
            if account is None or token is None:
                break
            if str(token).strip().upper() == "SUM":
                break
            data_rows.append(
                {
                    "row": r,
                    "exchange": ws.cell(row=r, column=1).value,
                    "account": account,
                    "token": token,
                }
            )
            r += 1
        return data_rows

    source_rows: list[dict] = []
    accounts: set[str] = set()
    tokens: set[str] = set()
    account_token_pairs: set[tuple[str, str]] = set()
    sources: list[dict] = []

    for month_num, label in months:
        month_file = month_files.get(month_num)
        if not month_file:
            continue
        sources.append({"Month": label, "File": str(month_file)})
        rows = extract_usd_rows(month_file)
        for row in rows:
            source_rows.append(
                {
                    "month_num": month_num,
                    "month_label": label,
                    "file": month_file,
                    "row": row["row"],
                    "account": row["account"],
                    "token": row["token"],
                }
            )
            accounts.add(row["account"])
            tokens.add(row["token"])
            account_token_pairs.add((row["account"], row["token"]))

    if not source_rows:
        raise ValueError("No USD Summary Values data found.")

    accounts_sorted = sorted(accounts)
    tokens_sorted = sorted(tokens)
    account_token_sorted = sorted(account_token_pairs, key=lambda x: (x[0], x[1]))

    wb = Workbook()
    header_fill = PatternFill(start_color="CFE8D5", end_color="CFE8D5", fill_type="solid")
    header_font = Font(bold=True)
    neg_rule = CellIsRule(operator="lessThan", formula=["0"], font=Font(color="9C0006"))

    def apply_header(ws, headers: list[str]) -> None:
        for idx, header in enumerate(headers, start=1):
            cell = ws.cell(row=1, column=idx, value=header)
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = Alignment(horizontal="center")

    # Source Data (formulaic)
    ws_source = wb.active
    ws_source.title = "Source Data"
    source_headers = [
        "Month Num",
        "Month",
        "Exchange",
        "Account",
        "Token",
        "Opening Balance (USD)",
        "Realised PNL (USD)",
        "Funding",
        "Fees",
        "Settlements/Deliveries",
        "Transfers",
        "Deposits",
        "Withdrawals",
        "Other Adjustments",
        "Closing Balance (USD)",
        "Net Transfers (USD)",
        "Total PNL (USD)",
    ]
    apply_header(ws_source, source_headers)

    for idx, row in enumerate(source_rows, start=2):
        month_file = row["file"]
        sheet_ref = f"'{month_file.parent}\\[{month_file.name}]Summary Values'"
        ws_source.cell(row=idx, column=1, value=row["month_num"])
        ws_source.cell(row=idx, column=2, value=row["month_label"])
        ws_source.cell(row=idx, column=3, value=f"={sheet_ref}!A{row['row']}")
        ws_source.cell(row=idx, column=4, value=f"={sheet_ref}!B{row['row']}")
        ws_source.cell(row=idx, column=5, value=f"={sheet_ref}!C{row['row']}")
        ws_source.cell(row=idx, column=6, value=f"={sheet_ref}!D{row['row']}")
        ws_source.cell(row=idx, column=7, value=f"={sheet_ref}!E{row['row']}")
        ws_source.cell(row=idx, column=8, value=f"={sheet_ref}!F{row['row']}")
        ws_source.cell(row=idx, column=9, value=f"={sheet_ref}!G{row['row']}")
        ws_source.cell(row=idx, column=10, value=f"={sheet_ref}!H{row['row']}")
        ws_source.cell(row=idx, column=11, value=f"={sheet_ref}!I{row['row']}")
        ws_source.cell(row=idx, column=12, value=f"={sheet_ref}!J{row['row']}")
        ws_source.cell(row=idx, column=13, value=f"={sheet_ref}!K{row['row']}")
        ws_source.cell(row=idx, column=14, value=f"={sheet_ref}!L{row['row']}")
        ws_source.cell(row=idx, column=15, value=f"={sheet_ref}!M{row['row']}")
        ws_source.cell(row=idx, column=16, value=f"=K{idx}+L{idx}+M{idx}")
        ws_source.cell(row=idx, column=17, value=f"=G{idx}+H{idx}+I{idx}+J{idx}+N{idx}")

        for col in range(6, 18):
            ws_source.cell(row=idx, column=col).number_format = "$#,##0.00"

    source_last = len(source_rows) + 1

    def sumifs_range(sum_col: str, criteria_col: str, criteria_val: str, extra_col: str | None = None, extra_val: str | None = None) -> str:
        base = (
            f"SUMIFS('Source Data'!${sum_col}$2:${sum_col}${source_last},"
            f"'Source Data'!${criteria_col}$2:${criteria_col}${source_last},{criteria_val}"
        )
        if extra_col and extra_val:
            base += f",'Source Data'!${extra_col}$2:${extra_col}${source_last},{extra_val}"
        return base + ")"

    # PNL by Account
    ws_account = wb.create_sheet("PNL by Account (USD)")
    account_headers = ["Account"] + [m[1] for m in months] + ["YTD"]
    apply_header(ws_account, account_headers)
    for r_idx, account in enumerate(accounts_sorted, start=2):
        ws_account.cell(row=r_idx, column=1, value=account)
        for c_idx, (month_num, _) in enumerate(months, start=2):
            formula = f"={sumifs_range('Q','D',f'$A{r_idx}','A',str(month_num))}"
            cell = ws_account.cell(row=r_idx, column=c_idx, value=formula)
            cell.number_format = "$#,##0.00"
        ytd_col = 2 + len(months)
        end_letter = chr(64 + ytd_col - 1)
        ws_account.cell(row=r_idx, column=ytd_col, value=f"=SUM(B{r_idx}:{end_letter}{r_idx})").number_format = "$#,##0.00"

    total_row = len(accounts_sorted) + 2
    ws_account.cell(row=total_row, column=1, value="TOTAL").font = Font(bold=True)
    for c_idx in range(2, 2 + len(months) + 1):
        col_letter = chr(64 + c_idx)
        cell = ws_account.cell(row=total_row, column=c_idx, value=f"=SUM({col_letter}2:{col_letter}{total_row-1})")
        cell.font = Font(bold=True)
        cell.number_format = "$#,##0.00"

    # PNL by Token
    ws_token = wb.create_sheet("PNL by Token (USD)")
    token_headers = ["Token"] + [m[1] for m in months] + ["YTD"]
    apply_header(ws_token, token_headers)
    for r_idx, token in enumerate(tokens_sorted, start=2):
        ws_token.cell(row=r_idx, column=1, value=token)
        for c_idx, (month_num, _) in enumerate(months, start=2):
            formula = f"={sumifs_range('Q','E',f'$A{r_idx}','A',str(month_num))}"
            cell = ws_token.cell(row=r_idx, column=c_idx, value=formula)
            cell.number_format = "$#,##0.00"
        ytd_col = 2 + len(months)
        end_letter = chr(64 + ytd_col - 1)
        ws_token.cell(row=r_idx, column=ytd_col, value=f"=SUM(B{r_idx}:{end_letter}{r_idx})").number_format = "$#,##0.00"

    total_row = len(tokens_sorted) + 2
    ws_token.cell(row=total_row, column=1, value="TOTAL").font = Font(bold=True)
    for c_idx in range(2, 2 + len(months) + 1):
        col_letter = chr(64 + c_idx)
        cell = ws_token.cell(row=total_row, column=c_idx, value=f"=SUM({col_letter}2:{col_letter}{total_row-1})")
        cell.font = Font(bold=True)
        cell.number_format = "$#,##0.00"

    # Account-Token PNL
    ws_acct_token = wb.create_sheet("Account-Token PNL")
    apply_header(ws_acct_token, ["Account", "Token", "Total PNL (USD)"])
    for r_idx, (account, token) in enumerate(account_token_sorted, start=2):
        ws_acct_token.cell(row=r_idx, column=1, value=account)
        ws_acct_token.cell(row=r_idx, column=2, value=token)
        formula = (
            f"={sumifs_range('Q','D',f'$A{r_idx}','E',f'$B{r_idx}')}"
        )
        ws_acct_token.cell(row=r_idx, column=3, value=formula).number_format = "$#,##0.00"

    # Account Monthly Breakdown with Month Num
    ws_breakout = wb.create_sheet("Account Monthly Breakdown")
    breakdown_headers = [
        "Month Num",
        "Month",
        "Account",
        "Opening Balance (USD)",
        "Realised PNL (USD)",
        "Funding",
        "Fees",
        "Settlements/Deliveries",
        "Net Transfers (USD)",
        "Other Adjustments",
        "Total PNL (USD)",
        "Closing Balance (USD)",
    ]
    apply_header(ws_breakout, breakdown_headers)
    row_idx = 2
    for month_num, label in months:
        for account in accounts_sorted:
            ws_breakout.cell(row=row_idx, column=1, value=month_num)
            ws_breakout.cell(row=row_idx, column=2, value=label)
            ws_breakout.cell(row=row_idx, column=3, value=account)
            ws_breakout.cell(row=row_idx, column=4, value=f"={sumifs_range('F','D',f'$C{row_idx}','A',str(month_num))}")
            ws_breakout.cell(row=row_idx, column=5, value=f"={sumifs_range('G','D',f'$C{row_idx}','A',str(month_num))}")
            ws_breakout.cell(row=row_idx, column=6, value=f"={sumifs_range('H','D',f'$C{row_idx}','A',str(month_num))}")
            ws_breakout.cell(row=row_idx, column=7, value=f"={sumifs_range('I','D',f'$C{row_idx}','A',str(month_num))}")
            ws_breakout.cell(row=row_idx, column=8, value=f"={sumifs_range('J','D',f'$C{row_idx}','A',str(month_num))}")
            ws_breakout.cell(row=row_idx, column=9, value=f"={sumifs_range('P','D',f'$C{row_idx}','A',str(month_num))}")
            ws_breakout.cell(row=row_idx, column=10, value=f"={sumifs_range('N','D',f'$C{row_idx}','A',str(month_num))}")
            ws_breakout.cell(row=row_idx, column=11, value=f"={sumifs_range('Q','D',f'$C{row_idx}','A',str(month_num))}")
            ws_breakout.cell(row=row_idx, column=12, value=f"={sumifs_range('O','D',f'$C{row_idx}','A',str(month_num))}")
            for col in range(4, 13):
                ws_breakout.cell(row=row_idx, column=col).number_format = "$#,##0.00"
            row_idx += 1

    # Monthly Totals
    ws_monthly = wb.create_sheet("Monthly Totals")
    apply_header(ws_monthly, ["Month Num", "Month", "Total PNL (USD)", "3M Avg (USD)"])
    for r_idx, (month_num, label) in enumerate(months, start=2):
        ws_monthly.cell(row=r_idx, column=1, value=month_num)
        ws_monthly.cell(row=r_idx, column=2, value=label)
        ws_monthly.cell(row=r_idx, column=3, value=f"={sumifs_range('Q','A',str(month_num))}").number_format = "$#,##0.00"
        if r_idx < 4:
            ws_monthly.cell(row=r_idx, column=4, value=f"=AVERAGE(C$2:C{r_idx})").number_format = "$#,##0.00"
        else:
            ws_monthly.cell(row=r_idx, column=4, value=f"=AVERAGE(C{r_idx-2}:C{r_idx})").number_format = "$#,##0.00"

    # Account Averages
    ws_account_avg = wb.create_sheet("Account Averages")
    apply_header(ws_account_avg, ["Account", "Avg Monthly PNL (USD)"])
    for r_idx, account in enumerate(accounts_sorted, start=2):
        ws_account_avg.cell(row=r_idx, column=1, value=account)
        ws_account_avg.cell(
            row=r_idx,
            column=2,
            value=f"=AVERAGEIFS('Source Data'!$Q$2:$Q${source_last},'Source Data'!$D$2:$D${source_last},$A{r_idx})",
        ).number_format = "$#,##0.00"

    # Token Averages
    ws_token_avg = wb.create_sheet("Token Averages")
    apply_header(ws_token_avg, ["Token", "Avg Monthly PNL (USD)"])
    for r_idx, token in enumerate(tokens_sorted, start=2):
        ws_token_avg.cell(row=r_idx, column=1, value=token)
        ws_token_avg.cell(
            row=r_idx,
            column=2,
            value=f"=AVERAGEIFS('Source Data'!$Q$2:$Q${source_last},'Source Data'!$E$2:$E${source_last},$A{r_idx})",
        ).number_format = "$#,##0.00"

    # Account PNL Components
    ws_account_comp = wb.create_sheet("Account PNL Components")
    apply_header(
        ws_account_comp,
        [
            "Account",
            "Realised PNL (USD)",
            "Funding",
            "Fees",
            "Settlements/Deliveries",
            "Other Adjustments",
            "Net Transfers (USD)",
            "Total PNL (USD)",
        ],
    )
    for r_idx, account in enumerate(accounts_sorted, start=2):
        ws_account_comp.cell(row=r_idx, column=1, value=account)
        ws_account_comp.cell(row=r_idx, column=2, value=f"={sumifs_range('G','D',f'$A{r_idx}')}")
        ws_account_comp.cell(row=r_idx, column=3, value=f"={sumifs_range('H','D',f'$A{r_idx}')}")
        ws_account_comp.cell(row=r_idx, column=4, value=f"={sumifs_range('I','D',f'$A{r_idx}')}")
        ws_account_comp.cell(row=r_idx, column=5, value=f"={sumifs_range('J','D',f'$A{r_idx}')}")
        ws_account_comp.cell(row=r_idx, column=6, value=f"={sumifs_range('N','D',f'$A{r_idx}')}")
        ws_account_comp.cell(row=r_idx, column=7, value=f"={sumifs_range('P','D',f'$A{r_idx}')}")
        ws_account_comp.cell(row=r_idx, column=8, value=f"={sumifs_range('Q','D',f'$A{r_idx}')}")
        for col in range(2, 9):
            ws_account_comp.cell(row=r_idx, column=col).number_format = "$#,##0.00"

    # Token PNL Components
    ws_token_comp = wb.create_sheet("Token PNL Components")
    apply_header(
        ws_token_comp,
        [
            "Token",
            "Realised PNL (USD)",
            "Funding",
            "Fees",
            "Settlements/Deliveries",
            "Other Adjustments",
            "Net Transfers (USD)",
            "Total PNL (USD)",
        ],
    )
    for r_idx, token in enumerate(tokens_sorted, start=2):
        ws_token_comp.cell(row=r_idx, column=1, value=token)
        ws_token_comp.cell(row=r_idx, column=2, value=f"={sumifs_range('G','E',f'$A{r_idx}')}")
        ws_token_comp.cell(row=r_idx, column=3, value=f"={sumifs_range('H','E',f'$A{r_idx}')}")
        ws_token_comp.cell(row=r_idx, column=4, value=f"={sumifs_range('I','E',f'$A{r_idx}')}")
        ws_token_comp.cell(row=r_idx, column=5, value=f"={sumifs_range('J','E',f'$A{r_idx}')}")
        ws_token_comp.cell(row=r_idx, column=6, value=f"={sumifs_range('N','E',f'$A{r_idx}')}")
        ws_token_comp.cell(row=r_idx, column=7, value=f"={sumifs_range('P','E',f'$A{r_idx}')}")
        ws_token_comp.cell(row=r_idx, column=8, value=f"={sumifs_range('Q','E',f'$A{r_idx}')}")
        for col in range(2, 9):
            ws_token_comp.cell(row=r_idx, column=col).number_format = "$#,##0.00"

    # Sources
    ws_sources = wb.create_sheet("Sources")
    apply_header(ws_sources, ["Month", "File"])
    for r_idx, source in enumerate(sources, start=2):
        ws_sources.cell(row=r_idx, column=1, value=source["Month"])
        ws_sources.cell(row=r_idx, column=2, value=source["File"])
    ws_sources.column_dimensions["A"].width = 12
    ws_sources.column_dimensions["B"].width = 120

    wb.calculation.calcMode = "auto"
    wb.calculation.fullCalcOnLoad = True

    for sheet_name in [
        "Source Data",
        "PNL by Account (USD)",
        "PNL by Token (USD)",
        "Account-Token PNL",
        "Account Monthly Breakdown",
        "Monthly Totals",
        "Account Averages",
        "Token Averages",
        "Account PNL Components",
        "Token PNL Components",
    ]:
        ws = wb[sheet_name]
        if ws.max_row > 1 and ws.max_column > 1:
            ws.conditional_formatting.add(
                f"B2:{chr(64+ws.max_column)}{ws.max_row}", neg_rule
            )

    annual_dir = deribit_root / "Annual"
    annual_dir.mkdir(parents=True, exist_ok=True)
    annual_path = annual_dir / f"Deribit Annual Performance {year} - FINAL.xlsx"
    wb.save(annual_path)
    return annual_path


def build_quantity_walk_xlsx(
    month_str: str,
    deribit_root: Path,
    master_raw_root: Path,
    price_cache: Path,
    binance_prices_root: Path | None,
    version_tag: str,
) -> Path:
    year, month = map(int, month_str.split("-"))
    month_folder = _month_folder_name(year, month)
    month_root = deribit_root / f"PNL {year}" / month_folder
    month_root.mkdir(parents=True, exist_ok=True)

    raw_df = _load_master_raw_data(master_raw_root)
    assets_needed = set(raw_df["Token"].dropna().unique())
    date_min = raw_df["Date"].min().normalize()
    date_max = raw_df["Date"].max().normalize()
    price_df = _load_price_data(
        price_cache,
        binance_prices_root,
        assets_needed,
        date_min,
        date_max,
        DEFAULT_COINGECKO_CONFIG,
    )
    combos = (
        raw_df[["Account", "Token"]]
        .drop_duplicates()
        .sort_values(["Account", "Token"])
        .itertuples(index=False, name=None)
    )
    combos_list = list(combos)

    wb = Workbook()
    ws_summary = wb.active
    ws_summary.title = "Summary"

    ws_raw = wb.create_sheet("Raw Data")
    _write_dataframe(ws_raw, raw_df)

    ws_price = wb.create_sheet("Price Data")
    _write_dataframe(ws_price, price_df)

    month_end = datetime(year, month, 1) + pd.offsets.MonthEnd(0)
    raw_last_row = len(raw_df) + 1
    _write_summary_sheet(
        ws_summary,
        combos_list,
        month_end.to_pydatetime(),
        raw_last_row,
    )

    ws_values = wb.create_sheet("Summary Values")
    _write_summary_values(ws_values, raw_df, price_df, combos_list, month_end.to_pydatetime())

    # Format date columns
    ws_raw.column_dimensions["D"].width = 20
    for cell in ws_raw["D"][1:]:
        cell.number_format = "yyyy-mm-dd hh:mm:ss"

    ws_price.column_dimensions["A"].width = 15
    for cell in ws_price["A"][1:]:
        cell.number_format = "yyyy-mm-dd"

    ws_summary.column_dimensions["B"].width = 18
    ws_summary.column_dimensions["C"].width = 12
    ws_values.column_dimensions["B"].width = 18
    ws_values.column_dimensions["C"].width = 12

    wb.calculation.calcMode = "auto"
    wb.calculation.fullCalcOnLoad = True

    month_tag = datetime(year, month, 1).strftime("%b%y")
    version_tag = _normalize_version_tag(version_tag)
    default_name = f"Deribit Quantity Walk {month_tag} -{version_tag} (manual).xlsx"
    add_excel_note = True
    base_name = f"Deribit Quantity Walk {month_tag} -{version_tag} (manual) (open in excel).xlsx"
    xlsx_path = month_root / base_name
    legacy_path = month_root / default_name
    if (
        add_excel_note
        and version_tag == "V1"
        and legacy_path.exists()
        and legacy_path != xlsx_path
        and not xlsx_path.exists()
    ):
        legacy_path.replace(xlsx_path)
    wb.save(xlsx_path)
    return xlsx_path


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build Deribit quantity walk (Coinbase-style summary)."
    )
    parser.add_argument("--annual-report", action="store_true", help="Build annual report.")
    parser.add_argument("--year", type=int, default=2025, help="Year for annual report.")
    parser.add_argument("--month", help="Month in YYYY-MM format.")
    parser.add_argument(
        "--deribit-root",
        type=Path,
        default=DEFAULT_DERIBIT_ROOT,
        help="Deribit root folder containing PNL 2025/2026.",
    )
    parser.add_argument(
        "--raw-root",
        type=Path,
        default=DEFAULT_RAW_ROOT,
        help="Master Deribit raw files root (account subfolders).",
    )
    parser.add_argument(
        "--price-cache",
        type=Path,
        default=DEFAULT_PRICE_CACHE,
        help="CSV price cache with Date, PriceUSD, Asset.",
    )
    parser.add_argument(
        "--binance-prices-root",
        type=Path,
        default=DEFAULT_BINANCE_PRICES_ROOT,
        help="Binance root containing PNL 2025/2026 prices.csv files.",
    )
    parser.add_argument(
        "--version",
        default="V1",
        help="Version tag for output filename (e.g., V1, V2).",
    )
    args = parser.parse_args()

    if args.annual_report:
        annual_path = build_annual_report(args.year, args.deribit_root)
        print(f"Wrote {annual_path}")
        return

    if not args.month:
        raise ValueError("--month is required unless --annual-report is set.")

    xlsx_path = build_quantity_walk_xlsx(
        args.month,
        args.deribit_root,
        args.raw_root,
        args.price_cache,
        args.binance_prices_root,
        args.version,
    )
    print(f"Wrote {xlsx_path}")


if __name__ == "__main__":
    main()
