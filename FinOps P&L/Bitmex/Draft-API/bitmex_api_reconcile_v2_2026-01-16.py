#!/usr/bin/env python3
"""
Draft API workflow for Bitmex monthly reconciliation.

Pulls walletHistory for configured accounts, writes raw CSVs,
then generates the reconciliation workbook with pricing cache.
"""

from __future__ import annotations

import argparse
import hashlib
import hmac
import json
import time
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Dict, List, Tuple

import pandas as pd
import requests
from openpyxl.utils import get_column_letter


BITMEX_BASE_URL = "https://www.bitmex.com"

ACCOUNTS = {
    "Main": {
        "api_key": "PaK9DJ1mr1R6PrpoKp8tDYGJ",
        "api_secret": "FTIE2Xjx4CknDypFHKUkQq-PYna_uIBZz0ovLlW1dU04_K3J",
    },
    "SubAccount EMM": {
        "api_key": "GXGw6OnrR94gv735HD6RVZfB",
        "api_secret": "4M0FhJ_JLUhLvhaZI2bo4ndasRkf4yveTpC7cSkQMJmg3HQi",
    },
    "SubAccount EMM2": {
        "api_key": "oQMDzzNO3MFAKtq70rrBIyUV",
        "api_secret": "DivVfJ60pdfQIUAQW0jL7kPF-EcXLkygfC_P0GyzjJu9vftU",
    },
    "SubAccount EMM3": {
        "api_key": "WY2CS872AcNgWTepnNJZZ1OO",
        "api_secret": "tdApP6emayQV6bPcKGMoKl290zhs_Z-_CEWM851YMM4xTRhT",
    },
}

TOKEN_SYMBOL_MAP = {
    "USDt": "USDT",
    "USDT": "USDT",
    "USDC": "USDC",
    "XBt": "BTC",
    "BTC": "BTC",
}

STABLECOINS = {"USDt", "USDT", "USDC"}

COINGECKO_API_KEY = "CG-3smeUDquFfyYC6Zw8aE9Sm9J"
COINGECKO_BASE_URL = "https://pro-api.coingecko.com/api/v3"
COINGECKO_PUBLIC_URL = "https://api.coingecko.com/api/v3"

COINGECKO_IDS = {
    "BTC": "bitcoin",
    "USDT": "tether",
    "USDC": "usd-coin",
}

DELIVERABLE_BASE = "Bitmex Quantity Walk"
VERSION_TYPE = "api"


def bitmex_signature(api_secret: str, verb: str, path: str, expires: int, data: str) -> str:
    message = f"{verb}{path}{expires}{data}".encode()
    return hmac.new(api_secret.encode(), message, hashlib.sha256).hexdigest()


def resolve_base_dir(start: Path) -> Path:
    resolved = start.resolve()
    for parent in [resolved] + list(resolved.parents):
        if parent.name == "FinOps P&L":
            return parent
    raise RuntimeError("Could not locate FinOps P&L root.")


def next_deliverable_version(output_root: Path, month_label: str, version_type: str) -> int:
    version = 0
    month_dir = output_root / month_label
    if month_dir.exists():
        for path in month_dir.glob(f"{DELIVERABLE_BASE} {month_label} -V* ({version_type}).*"):
            stem = path.stem
            if "-V" in stem:
                try:
                    v_part = stem.split("-V", 1)[1].split(" ", 1)[0]
                    version = max(version, int(v_part))
                except ValueError:
                    continue
    return version + 1


def bitmex_request(api_key: str, api_secret: str, verb: str, endpoint: str, params: dict) -> list:
    path = endpoint if endpoint.startswith("/api/v1") else f"/api/v1{endpoint}"
    query = "&".join(f"{k}={params[k]}" for k in sorted(params))
    full_path = f"{path}?{query}" if query else path
    expires = int((datetime.now(timezone.utc) + timedelta(seconds=30)).timestamp())
    signature = bitmex_signature(api_secret, verb, full_path, expires, "")
    headers = {
        "api-key": api_key,
        "api-expires": str(expires),
        "api-signature": signature,
    }
    url = f"{BITMEX_BASE_URL}{full_path}"
    resp = requests.get(url, headers=headers, timeout=30)
    if resp.status_code != 200:
        raise RuntimeError(f"Bitmex API error {resp.status_code}: {resp.text}")
    return resp.json()


def fetch_wallet_history(api_key: str, api_secret: str, start_time: str, end_time: str, currency: str | None) -> List[dict]:
    rows = []
    start = 0
    while True:
        params = {
            "count": 100,
            "start": start,
            "startTime": start_time,
            "endTime": end_time,
        }
        if currency:
            params["currency"] = currency
        batch = None
        for attempt in range(3):
            try:
                batch = bitmex_request(api_key, api_secret, "GET", "/user/walletHistory", params)
                break
            except Exception as exc:  # noqa: BLE001
                if attempt == 2:
                    raise
                wait = 2 ** attempt
                time.sleep(wait)
        if not batch:
            break
        rows.extend(batch)
        start += len(batch)
    return rows


def normalize_wallet_history(rows: List[dict], account_label: str) -> pd.DataFrame:
    df = pd.DataFrame(rows)
    if df.empty:
        return df
    for col in ["currency", "transactType", "transactTime", "amount", "fee", "address", "text", "walletBalance", "transactID", "transactStatus"]:
        if col not in df.columns:
            df[col] = None
    df["transactTime"] = pd.to_datetime(df["transactTime"], errors="coerce")
    if hasattr(df["transactTime"].dt, "tz_localize"):
        df["transactTime"] = df["transactTime"].dt.tz_localize(None)
    xbt_mask = df["currency"].eq("XBt")
    for col in ["amount", "fee", "walletBalance"]:
        if col not in df.columns:
            df[col] = None
        df[col] = pd.to_numeric(df[col], errors="coerce").astype(float)
        df.loc[xbt_mask, col] = df.loc[xbt_mask, col] / 1e8

    def format_value(val: float | None, currency: str) -> str | None:
        if val is None or pd.isna(val):
            return None
        if currency == "XBt":
            return f"{val:.8f} BTC"
        if currency in {"USDt", "USDT", "USDC"}:
            return f"{val:,.2f} {currency}"
        return f"{val} {currency}"

    df["amount"] = df.apply(lambda r: format_value(r["amount"], r["currency"]), axis=1)
    df["fee"] = df.apply(lambda r: format_value(r["fee"], r["currency"]), axis=1)
    df["walletBalance"] = df.apply(lambda r: format_value(r["walletBalance"], r["currency"]), axis=1)
    df["account"] = account_label
    df["tx"] = df.get("transactID")
    return df[
        [
            "currency",
            "transactType",
            "transactTime",
            "amount",
            "fee",
            "address",
            "text",
            "walletBalance",
            "transactID",
            "transactStatus",
            "tx",
            "account",
        ]
    ]


def load_shared_cache(cache_path: Path) -> pd.DataFrame:
    if cache_path.exists():
        df = pd.read_csv(cache_path)
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce").dt.date
        df = df.dropna(subset=["Date", "Asset", "PriceUSD"])
        return df
    return pd.DataFrame(columns=["Date", "PriceUSD", "Asset", "DateSerial"])


def save_shared_cache(cache_path: Path, df: pd.DataFrame) -> None:
    df = df.sort_values(["Asset", "Date"]).drop_duplicates(["Date", "Asset"], keep="last")
    df["DateSerial"] = (pd.to_datetime(df["Date"]) - pd.Timestamp("1899-12-30")).dt.days
    df.to_csv(cache_path, index=False)


def chunk_range(start: datetime.date, end: datetime.date, max_days: int = 90) -> List[Tuple[datetime.date, datetime.date]]:
    chunks = []
    cur = start
    while cur <= end:
        chunk_end = min(cur + timedelta(days=max_days - 1), end)
        chunks.append((cur, chunk_end))
        cur = chunk_end + timedelta(days=1)
    return chunks


def fetch_coingecko_prices(asset_id: str, start: datetime.date, end: datetime.date) -> Dict[datetime.date, float]:
    params = {
        "vs_currency": "usd",
        "from": int(datetime.combine(start, datetime.min.time(), tzinfo=timezone.utc).timestamp()),
        "to": int(datetime.combine(end + timedelta(days=1), datetime.min.time(), tzinfo=timezone.utc).timestamp()),
    }
    url = f"{COINGECKO_BASE_URL}/coins/{asset_id}/market_chart/range"
    pro_params = {**params, "x_cg_pro_api_key": COINGECKO_API_KEY}
    resp = requests.get(url, params=pro_params, timeout=30)
    if resp.status_code == 401:
        public_url = f"{COINGECKO_PUBLIC_URL}/coins/{asset_id}/market_chart/range"
        resp = requests.get(public_url, params=params, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    prices = data.get("prices", [])
    if not prices:
        return {}
    df = pd.DataFrame(prices, columns=["ts_ms", "price"])
    df["Date"] = pd.to_datetime(df["ts_ms"], unit="ms", utc=True).dt.date
    daily = df.groupby("Date")["price"].last()
    return {day: float(price) for day, price in daily.items()}


def reconcile_from_csv(input_dir: Path, output_xlsx: Path, output_csv: Path, cache_path: Path) -> None:
    csv_files = sorted(input_dir.glob("*.csv"))
    frames = []
    for csv_path in csv_files:
        try:
            if csv_path.stat().st_size == 0:
                continue
            df = pd.read_csv(csv_path, dtype=str)
        except pd.errors.EmptyDataError:
            continue
        df["transactTime"] = pd.to_datetime(df["transactTime"], errors="coerce")
        df["account_label"] = csv_path.stem.split(" - ")[0]
        amount_values = df["amount"].str.replace(",", "", regex=False).str.split().str[0]
        fee_values = df["fee"].str.replace(",", "", regex=False).str.split().str[0]
        wallet_values = df["walletBalance"].str.replace(",", "", regex=False).str.split().str[0]
        df["amount_value"] = pd.to_numeric(amount_values, errors="coerce").fillna(0.0)
        df["fee_value"] = pd.to_numeric(fee_values, errors="coerce").fillna(0.0)
        df["wallet_balance_value"] = pd.to_numeric(wallet_values, errors="coerce").fillna(0.0)
        df["token"] = df["currency"]
        frames.append(df)
    df = pd.concat(frames, ignore_index=True)

    target_month = df["transactTime"].max().to_period("M")
    df_month = df[df["transactTime"].dt.to_period("M") == target_month]
    if df_month.empty:
        raise RuntimeError("No in-month data found for reconciliation.")

    cache_df = load_shared_cache(cache_path)
    required_symbols = {TOKEN_SYMBOL_MAP.get(token, token) for token in df_month["token"].unique()}
    start_date = df["transactTime"].min().date()
    end_date = datetime.now().date()
    required_dates = sorted(pd.date_range(start_date, end_date, freq="D").date)

    new_rows = []
    for symbol in sorted(required_symbols):
        if symbol in STABLECOINS:
            for d in required_dates:
                new_rows.append({"Date": d, "Asset": symbol, "PriceUSD": 1.0})
            continue
        asset_id = COINGECKO_IDS.get(symbol)
        if asset_id is None:
            continue
        cached_dates = set(cache_df.loc[cache_df["Asset"] == symbol, "Date"])
        missing_dates = [d for d in required_dates if d not in cached_dates]
        if not missing_dates:
            continue
        for chunk_start, chunk_end in chunk_range(min(missing_dates), max(missing_dates)):
            prices = fetch_coingecko_prices(asset_id, chunk_start, chunk_end)
            for day, price in prices.items():
                new_rows.append({"Date": day, "Asset": symbol, "PriceUSD": price})
    if new_rows:
        cache_df = pd.concat([cache_df, pd.DataFrame(new_rows)], ignore_index=True)
        save_shared_cache(cache_path, cache_df)

    price_df = cache_df.drop_duplicates(["Date", "Asset"], keep="last").sort_values(["Asset", "Date"])
    price_df_out = price_df[["Date", "Asset", "PriceUSD", "DateSerial"]].rename(columns={"Asset": "Symbol"})

    normalized = df[
        [
            "account_label",
            "token",
            "transactTime",
            "transactType",
            "amount_value",
            "fee_value",
            "wallet_balance_value",
            "amount",
            "fee",
            "walletBalance",
        ]
    ].copy()
    normalized["Date"] = normalized["transactTime"].dt.date
    normalized.columns = [
        "Account",
        "Token",
        "TransactTime",
        "TransactType",
        "AmountValue",
        "FeeValue",
        "WalletBalanceValue",
        "AmountRaw",
        "FeeRaw",
        "WalletBalanceRaw",
        "Date",
    ]
    normalized = normalized[
        [
            "Account",
            "Token",
            "TransactTime",
            "Date",
            "TransactType",
            "AmountValue",
            "FeeValue",
            "WalletBalanceValue",
            "AmountRaw",
            "FeeRaw",
            "WalletBalanceRaw",
        ]
    ].sort_values(["Account", "Token", "TransactTime"])

    accounts_order = ["Main", "SubAccount EMM", "SubAccount EMM2", "SubAccount EMM3"]
    token_rows = []
    for account in accounts_order:
        for token in ["USDt", "XBt", "USDC"]:
            if not df_month[(df_month["account_label"] == account) & (df_month["token"] == token)].empty:
                token_rows.append((account, token))

    month_end = target_month.end_time.to_pydatetime()

    with pd.ExcelWriter(output_xlsx, engine="openpyxl") as writer:
        for account, raw_df in df.groupby("account_label"):
            raw_df[
                [
                    "currency",
                    "transactType",
                    "transactTime",
                    "amount",
                    "fee",
                    "address",
                    "text",
                    "walletBalance",
                    "transactID",
                    "transactStatus",
                    "tx",
                    "account",
                ]
            ].to_excel(writer, sheet_name=f"Raw {account}", index=False)
        normalized.to_excel(writer, sheet_name="Normalized", index=False)
        price_df_out.to_excel(writer, sheet_name="Price Data", index=False)

        norm_sheet = writer.book["Normalized"]
        base_rows = len(normalized) + 1
        norm_sheet.cell(row=1, column=12, value="Symbol")
        norm_sheet.cell(row=1, column=13, value="PriceUSD")
        norm_sheet.cell(row=1, column=14, value="RealisedPNL_USD")
        norm_sheet.cell(row=1, column=15, value="Funding_USD")
        norm_sheet.cell(row=1, column=16, value="Fees_USD")
        norm_sheet.cell(row=1, column=17, value="SpotTrade_USD")
        norm_sheet.cell(row=1, column=18, value="Transfer_USD")

        for row in range(2, base_rows + 1):
            symbol_formula = f"=IF($B{row}=\"XBt\",\"BTC\",$B{row})"
            price_formula = (
                f"=IF(OR($B{row}=\"USDt\",$B{row}=\"USDT\",$B{row}=\"USDC\"),1,"
                f"SUMIFS('Price Data'!$C:$C,'Price Data'!$A:$A,$D{row},'Price Data'!$B:$B,$L{row}))"
            )
            realised_usd = f"=IF($E{row}=\"RealisedPNL\",($F{row}-$G{row})*$M{row},0)"
            funding_usd = f"=IF($E{row}=\"Funding\",$F{row}*$M{row},0)"
            fees_usd = f"=IF($E{row}<>\"Funding\",$G{row}*$M{row},0)"
            spot_usd = f"=IF($E{row}=\"SpotTrade\",$F{row}*$M{row},0)"
            transfer_usd = f"=IF($E{row}=\"Transfer\",$F{row}*$M{row},0)"

            norm_sheet.cell(row=row, column=12, value=symbol_formula)
            norm_sheet.cell(row=row, column=13, value=price_formula)
            norm_sheet.cell(row=row, column=14, value=realised_usd)
            norm_sheet.cell(row=row, column=15, value=funding_usd)
            norm_sheet.cell(row=row, column=16, value=fees_usd)
            norm_sheet.cell(row=row, column=17, value=spot_usd)
            norm_sheet.cell(row=row, column=18, value=transfer_usd)

        token_format = "0.000000"
        usd_format = "$#,##0.000000"
        for row in range(2, base_rows + 1):
            for col in range(6, 9):
                norm_sheet.cell(row=row, column=col).number_format = token_format
            for col in range(13, 19):
                norm_sheet.cell(row=row, column=col).number_format = usd_format

        price_sheet = writer.book["Price Data"]
        price_rows = len(price_df_out) + 1
        for row in range(2, price_rows + 1):
            price_sheet.cell(row=row, column=3).number_format = token_format

        audit = writer.book.create_sheet("Audit", 0)
        audit.cell(row=1, column=5, value=month_end.date())
        audit.cell(row=2, column=5, value="=EOMONTH(E1,-1)+1")

        headers = [
            "",
            "Exchange",
            "Account ",
            "Token",
            "Opening Balance (Token)",
            "Realised PNL (Tokens) ",
            "Funding (included in Fee) ",
            "Fees",
            "Stipends",
            "Spot Trade",
            "Auto conversion",
            "Loan Deposit ",
            "Loan Withdrawal",
            "Deposits",
            "Withdrawals",
            "Transfer",
            "Closing Balance (Token)",
            "Token Movement Control",
            "USD Val of Discrepancy",
            "Price @ Month end",
            "Price @ Month start",
        ]
        header_row = 4
        for col, value in enumerate(headers, start=1):
            audit.cell(row=header_row, column=col, value=value)

        data_start = header_row + 1
        for idx, (account, token) in enumerate(token_rows):
            r = data_start + idx
            audit.cell(row=r, column=1, value="Tokens" if idx == 0 else "")
            audit.cell(row=r, column=2, value="BITMEX")
            audit.cell(row=r, column=3, value=account)
            audit.cell(row=r, column=4, value=token)

            acct = f"$C{r}"
            tok = f"$D{r}"
            date_col = "Normalized!$D:$D"
            acct_col = "Normalized!$A:$A"
            tok_col = "Normalized!$B:$B"
            type_col = "Normalized!$E:$E"
            amt_col = "Normalized!$F:$F"
            fee_col = "Normalized!$G:$G"
            bal_col = "Normalized!$H:$H"
            month_start = "$E$2"
            month_end_cell = "$E$1"

            prev_date = (
                f"LOOKUP(2,1/(({acct_col}={acct})*({tok_col}={tok})*({date_col}<{month_start})),{date_col})"
            )
            first_date = (
                f"AGGREGATE(15,6,{date_col}/(({acct_col}={acct})*({tok_col}={tok})"
                f"*({date_col}>={month_start})*({date_col}<={month_end_cell})),1)"
            )

            opening = (
                f"=IFERROR("
                f"LOOKUP(2,1/(({acct_col}={acct})*({tok_col}={tok})*({date_col}<{month_start})),{bal_col}),"
                f"IFERROR("
                f"LOOKUP(2,1/(({acct_col}={acct})*({tok_col}={tok})*({date_col}={first_date})),{bal_col})"
                f"-LOOKUP(2,1/(({acct_col}={acct})*({tok_col}={tok})*({date_col}={first_date})),{amt_col})"
                f"-LOOKUP(2,1/(({acct_col}={acct})*({tok_col}={tok})*({date_col}={first_date})),{fee_col}),"
                f"0"
                f")"
                f")"
            )
            closing = (
                f"=IFERROR(LOOKUP(2,1/(({acct_col}={acct})*({tok_col}={tok})"
                f"*({date_col}>={month_start})*({date_col}<={month_end_cell})),{bal_col}),0)"
            )

            realised = (
                f"=SUMIFS({amt_col},{acct_col},{acct},{tok_col},{tok},{type_col},\"RealisedPNL\",{date_col},\">=\"&{month_start},{date_col},\"<=\"&{month_end_cell})"
                f"-SUMIFS({fee_col},{acct_col},{acct},{tok_col},{tok},{type_col},\"RealisedPNL\",{date_col},\">=\"&{month_start},{date_col},\"<=\"&{month_end_cell})"
            )
            funding = (
                f"=SUMIFS({amt_col},{acct_col},{acct},{tok_col},{tok},{type_col},\"Funding\",{date_col},\">=\"&{month_start},{date_col},\"<=\"&{month_end_cell})"
            )
            fees = (
                f"=SUMIFS({fee_col},{acct_col},{acct},{tok_col},{tok},{type_col},\"<>Funding\",{date_col},\">=\"&{month_start},{date_col},\"<=\"&{month_end_cell})"
            )
            spot = (
                f"=SUMIFS({amt_col},{acct_col},{acct},{tok_col},{tok},{type_col},\"SpotTrade\",{date_col},\">=\"&{month_start},{date_col},\"<=\"&{month_end_cell})"
            )
            transfer = (
                f"=SUMIFS({amt_col},{acct_col},{acct},{tok_col},{tok},{type_col},\"Transfer\",{date_col},\">=\"&{month_start},{date_col},\"<=\"&{month_end_cell})"
            )

            audit.cell(row=r, column=5, value=opening)
            audit.cell(row=r, column=6, value=realised)
            audit.cell(row=r, column=7, value=funding)
            audit.cell(row=r, column=8, value=fees)
            audit.cell(row=r, column=9, value=0)
            audit.cell(row=r, column=10, value=spot)
            audit.cell(row=r, column=11, value=0)
            audit.cell(row=r, column=12, value=0)
            audit.cell(row=r, column=13, value=0)
            audit.cell(row=r, column=14, value=0)
            audit.cell(row=r, column=15, value=0)
            audit.cell(row=r, column=16, value=transfer)
            audit.cell(row=r, column=17, value=closing)

            token_movement = f"=IFERROR(E{r}+F{r}+G{r}+H{r}+I{r}+J{r}+K{r}+L{r}+M{r}+N{r}+O{r}+P{r}-Q{r},0)"
            audit.cell(row=r, column=18, value=token_movement)

            price_end_formula = (
                f"=IF(OR($D{r}=\"USDt\",$D{r}=\"USDT\",$D{r}=\"USDC\"),1,"
                f"IFERROR(SUMIFS('Price Data'!$C:$C,'Price Data'!$A:$A,$E$1,"
                f"'Price Data'!$B:$B,IF($D{r}=\"XBt\",\"BTC\",$D{r})),NA()))"
            )
            price_start_formula = (
                f"=IF(OR($D{r}=\"USDt\",$D{r}=\"USDT\",$D{r}=\"USDC\"),1,"
                f"IFERROR(SUMIFS('Price Data'!$C:$C,'Price Data'!$A:$A,$E$2,"
                f"'Price Data'!$B:$B,IF($D{r}=\"XBt\",\"BTC\",$D{r})),NA()))"
            )
            audit.cell(row=r, column=20, value=price_end_formula)
            audit.cell(row=r, column=21, value=price_start_formula)
            audit.cell(row=r, column=19, value=f"=IFERROR(R{r}*T{r},0)")

        usd_start = data_start + len(token_rows) + 2
        audit.cell(row=usd_start, column=1, value="USD Values")

        usd_rows = []
        for idx, _ in enumerate(token_rows):
            src_row = data_start + idx
            r = usd_start + idx + 1
            audit.cell(row=r, column=2, value="BITMEX")
            audit.cell(row=r, column=3, value=f"=C{src_row}")
            audit.cell(row=r, column=4, value=f"=D{src_row}")
            audit.cell(row=r, column=5, value=f"=E{src_row}*$U{src_row}")
            audit.cell(row=r, column=6, value=f"=SUMIFS(Normalized!$N:$N,{acct_col},$C{src_row},{tok_col},$D{src_row},{date_col},\">=\"&{month_start},{date_col},\"<=\"&{month_end_cell})")
            audit.cell(row=r, column=7, value=f"=SUMIFS(Normalized!$O:$O,{acct_col},$C{src_row},{tok_col},$D{src_row},{date_col},\">=\"&{month_start},{date_col},\"<=\"&{month_end_cell})")
            audit.cell(row=r, column=8, value=f"=SUMIFS(Normalized!$P:$P,{acct_col},$C{src_row},{tok_col},$D{src_row},{date_col},\">=\"&{month_start},{date_col},\"<=\"&{month_end_cell})")
            audit.cell(row=r, column=9, value=0)
            audit.cell(row=r, column=10, value=f"=SUMIFS(Normalized!$Q:$Q,{acct_col},$C{src_row},{tok_col},$D{src_row},{date_col},\">=\"&{month_start},{date_col},\"<=\"&{month_end_cell})")
            audit.cell(row=r, column=11, value=0)
            audit.cell(row=r, column=12, value=0)
            audit.cell(row=r, column=13, value=0)
            audit.cell(row=r, column=14, value=0)
            audit.cell(row=r, column=15, value=0)
            audit.cell(row=r, column=16, value=f"=SUMIFS(Normalized!$R:$R,{acct_col},$C{src_row},{tok_col},$D{src_row},{date_col},\">=\"&{month_start},{date_col},\"<=\"&{month_end_cell})")
            audit.cell(row=r, column=17, value=f"=Q{src_row}*$T{src_row}")
            audit.cell(row=r, column=18, value=f"=R{src_row}*$T{src_row}")
            audit.cell(row=r, column=19, value=f"=S{src_row}")
            audit.cell(row=r, column=20, value=f"=T{src_row}")
            audit.cell(row=r, column=21, value=f"=U{src_row}")
            usd_rows.append(r)

        total_row = usd_start + len(token_rows) + 2
        audit.cell(row=total_row, column=3, value="Total PNL")
        audit.cell(
            row=total_row,
            column=6,
            value=f"=SUM(F{usd_start+1}:F{usd_start+len(token_rows)})"
            f"+SUM(G{usd_start+1}:G{usd_start+len(token_rows)})"
            f"+SUM(H{usd_start+1}:H{usd_start+len(token_rows)})"
            f"+SUM(J{usd_start+1}:J{usd_start+len(token_rows)})",
        )

        check_row = header_row - 1
        audit.cell(row=check_row, column=1, value="NA Check")
        audit.cell(
            row=check_row,
            column=2,
            value=f"=IF(SUMPRODUCT(--ISNA(E{data_start}:U{usd_start+len(token_rows)}))>0,\"FAIL\",\"PASS\")",
        )

        for r in usd_rows:
            for col in range(5, 19):
                audit.cell(row=r, column=col).number_format = usd_format
        audit.cell(row=total_row, column=6).number_format = usd_format

        for r in range(data_start, data_start + len(token_rows)):
            for col in range(5, 19):
                audit.cell(row=r, column=col).number_format = token_format
            audit.cell(row=r, column=19).number_format = usd_format
            audit.cell(row=r, column=20).number_format = token_format
            audit.cell(row=r, column=21).number_format = token_format

    df.to_csv(output_csv, index=False)


def main() -> None:
    parser = argparse.ArgumentParser(description="Bitmex API reconciliation draft")
    parser.add_argument("--month", required=True, help="Month in YYYY-MM format")
    parser.add_argument("--output-root", type=Path)
    args = parser.parse_args()

    base_dir = resolve_base_dir(Path.cwd())
    month_start = datetime.strptime(args.month, "%Y-%m").replace(tzinfo=timezone.utc)
    next_month = (month_start.replace(day=28) + timedelta(days=4)).replace(day=1)
    month_end = next_month - timedelta(seconds=1)

    month_label = month_start.strftime("%b%y")
    output_root = args.output_root if args.output_root else base_dir / "outputs"
    month_output_dir = output_root / month_label
    raw_dir = month_output_dir / "Raw File Inputs"
    raw_dir.mkdir(parents=True, exist_ok=True)
    errors = []
    currencies = ["XBt", "USDt"]
    for account_label, creds in ACCOUNTS.items():
        try:
            rows = []
            for currency in currencies:
                try:
                    rows.extend(
                        fetch_wallet_history(
                            creds["api_key"],
                            creds["api_secret"],
                            month_start.isoformat().replace("+00:00", "Z"),
                            month_end.isoformat().replace("+00:00", "Z"),
                            currency,
                        )
                    )
                except Exception as exc:  # noqa: BLE001
                    errors.append(f"{account_label} ({currency}): {exc}")
            if rows:
                rows = list({r.get("transactID"): r for r in rows if r.get("transactID")}.values())
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{account_label}: {exc}")
            continue
        df = normalize_wallet_history(rows, account_label)
        df.to_csv(raw_dir / f"{account_label} - {args.month}.csv", index=False)

    if errors:
        raise RuntimeError("Bitmex API errors:\\n" + "\\n".join(errors))

    version = next_deliverable_version(output_root, month_label, VERSION_TYPE)
    outputs_xlsx = month_output_dir / f"{DELIVERABLE_BASE} {month_label} -V{version} ({VERSION_TYPE}).xlsx"
    outputs_csv = month_output_dir / f"{DELIVERABLE_BASE} {month_label} -V{version} ({VERSION_TYPE}).csv"

    cache_path = base_dir / "Deribit" / "data" / "price_cache" / "Imported_Cached_Price_Data.csv"
    reconcile_from_csv(raw_dir, outputs_xlsx, outputs_csv, cache_path)


if __name__ == "__main__":
    main()

