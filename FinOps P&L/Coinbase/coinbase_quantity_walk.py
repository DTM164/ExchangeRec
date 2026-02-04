#!/usr/bin/env python
"""
Generate Coinbase quantity walk workbook (token + USD tables) with raw data tabs.

One-line example:
  python "FinOps P&L/Coinbase/coinbase_quantity_walk.py" ^
    --pnl "C:/Users/DanPeterson/Downloads/XBTODEC_PNL (1).csv" ^
    --nonpnl "C:/Users/DanPeterson/Downloads/XBTODEC_NONPNL.csv" ^
    --open-balance "C:/Users/DanPeterson/Downloads/XBTODecBalance.csv" ^
    --close-balance "C:/Users/DanPeterson/Downloads/XBTOBalanceJan.csv"
"""
from __future__ import annotations

import argparse
import json
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Iterable

import numpy as np
import pandas as pd
import requests


DEFAULT_EXCHANGE = "COINBASE_DERIVATIVES"
DEFAULT_STIPEND_UUID = "018a5152-b4e1-72fd-af7a-2825da678e94"
DEFAULT_STIPEND_DISPLAY_NAME = "XBTO International Ltd.Portfolio"
DEFAULT_STIPEND_ASSET = "USDC"

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT_DIR = SCRIPT_DIR.parent
CONFIG_PATH = ROOT_DIR / "Binance" / "modular" / "config" / "config.json"
MASTER_CACHE_PATH = ROOT_DIR / "Binance" / "modular" / "data" / "master_price_cache.json"
DERIBIT_CACHE_PATH = ROOT_DIR / "Deribit" / "data" / "price_cache" / "Imported_Cached_Price_Data.csv"


def _parse_calculated_at(value: str) -> datetime | None:
    for fmt in (
        "%d/%m/%Y %H:%M:%S",
        "%m/%d/%Y %H:%M:%S",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%dT%H:%M:%S.%fZ",
    ):
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    return None


def month_end_from_close_balance(close_df: pd.DataFrame) -> datetime:
    if "calculated_at" not in close_df.columns:
        raise ValueError("Close balance file missing calculated_at column")
    raw_value = str(close_df["calculated_at"].dropna().iloc[0])
    dt = _parse_calculated_at(raw_value)
    if dt is None:
        raise ValueError(f"Unable to parse calculated_at: {raw_value}")
    return dt - timedelta(days=1)


def detect_stipend_amount(
    nonpnl_df: pd.DataFrame,
    stipend_uuid: str,
    stipend_asset: str,
) -> float | None:
    for col in ("EVENT_TYPE", "BALANCE_DELTA", "UUID", "ASSET"):
        if col not in nonpnl_df.columns:
            return None
    transfers = nonpnl_df[nonpnl_df["EVENT_TYPE"].isin(
        ["TRANSFER_DEPOSIT", "TRANSFER_WITHDRAW", "TRANSFER_PLACE_HOLD"]
    )].copy()
    transfers["UUID"] = transfers["UUID"].astype(str)
    transfers["ASSET"] = transfers["ASSET"].astype(str).str.upper()
    transfers["BALANCE_DELTA"] = pd.to_numeric(transfers["BALANCE_DELTA"], errors="coerce")
    filtered = transfers[
        (transfers["UUID"] == stipend_uuid)
        & (transfers["ASSET"] == stipend_asset.upper())
    ]
    if filtered.empty:
        return None
    return float(filtered["BALANCE_DELTA"].abs().max())


def load_config() -> dict:
    with open(CONFIG_PATH, "r") as f:
        return json.load(f)


def load_price_cache(master_cache_path: Path, deribit_cache_path: Path) -> dict:
    cache: dict[str, float] = {}
    if master_cache_path.exists():
        try:
            with open(master_cache_path, "r") as f:
                cache.update(json.load(f))
        except Exception:
            pass

    if deribit_cache_path.exists():
        try:
            df_der = pd.read_csv(deribit_cache_path)
            for _, row in df_der.iterrows():
                price = float(row.get("PriceUSD", 0) or 0)
                if price > 0:
                    asset = str(row.get("Asset", "")).upper()
                    date = str(row.get("Date", ""))
                    if asset and date:
                        cache[f"{asset}_{date}"] = price
        except Exception:
            pass
    return cache


def save_master_cache(cache: dict, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        json.dump(cache, f, indent=2, sort_keys=True)


def fetch_prices_for_token(
    token: str,
    start_date: datetime,
    end_date: datetime,
    token_to_cg: dict,
    api_key: str,
    base_url: str,
    retry_count: int = 3,
    retry_delay: float = 5.0,
) -> dict[str, float]:
    cg_id = token_to_cg.get(token)
    if not cg_id or not api_key or not base_url:
        return {}

    url = f"{base_url}/coins/{cg_id}/market_chart/range"
    params = {
        "vs_currency": "usd",
        "from": int(start_date.timestamp()),
        "to": int(end_date.timestamp()) + 86400,
    }
    headers = {"x-cg-pro-api-key": api_key}

    for attempt in range(retry_count):
        try:
            resp = requests.get(url, params=params, headers=headers, timeout=30)
            if resp.status_code == 429:
                time.sleep(60)
                continue
            resp.raise_for_status()
            data = resp.json()
            out: dict[str, float] = {}
            for ts_ms, price in data.get("prices", []):
                if price and price > 0:
                    date_str = datetime.utcfromtimestamp(ts_ms / 1000).strftime("%Y-%m-%d")
                    out[date_str] = float(price)
            return out
        except Exception:
            if attempt < retry_count - 1:
                time.sleep(retry_delay)
            else:
                return {}
    return {}


def build_price_data(
    tokens: Iterable[str],
    start_date: datetime,
    end_date: datetime,
    config: dict,
    write_cache: bool,
) -> pd.DataFrame:
    cache = load_price_cache(MASTER_CACHE_PATH, DERIBIT_CACHE_PATH)
    stablecoins = set(t.upper() for t in config.get("stablecoins", []))
    token_to_cg = config.get("token_to_coingecko", {})
    api_key = config.get("coingecko", {}).get("api_key", "")
    base_url = config.get("coingecko", {}).get("pro_url", "")
    rate_delay = float(config.get("coingecko", {}).get("rate_limit_delay_seconds", 1.5))

    all_dates = pd.date_range(start_date, end_date, freq="D")
    date_strs = [d.strftime("%Y-%m-%d") for d in all_dates]

    for token in tokens:
        token_u = token.upper()
        if token_u in stablecoins:
            continue
        missing = [d for d in date_strs if f"{token_u}_{d}" not in cache]
        if missing:
            fetched = fetch_prices_for_token(token_u, start_date, end_date, token_to_cg, api_key, base_url)
            for date_str, price in fetched.items():
                cache[f"{token_u}_{date_str}"] = price
            time.sleep(rate_delay)

    if write_cache:
        save_master_cache(cache, MASTER_CACHE_PATH)

    excel_epoch = datetime(1899, 12, 30)
    rows: list[dict] = []
    for d in all_dates:
        date_str = d.strftime("%Y-%m-%d")
        date_serial = (d - excel_epoch).days
        for token in tokens:
            token_u = token.upper()
            if token_u in stablecoins:
                price = 1.0
            else:
                price = float(cache.get(f"{token_u}_{date_str}", 0) or 0)
            rows.append(
                {
                    "Date": d,
                    "Symbol": token_u,
                    "PriceUSD": price,
                    "DateSerial": date_serial,
                }
            )
    return pd.DataFrame(rows, columns=["Date", "Symbol", "PriceUSD", "DateSerial"])


def build_keys(
    open_raw: pd.DataFrame,
    close_raw: pd.DataFrame,
    pnl_raw: pd.DataFrame,
    nonpnl_raw: pd.DataFrame,
) -> pd.DataFrame:
    open_keys = open_raw[["display_name", "asset"]].drop_duplicates().copy()
    open_keys["order"] = np.arange(len(open_keys))

    other_keys = pd.concat(
        [
            close_raw[["display_name", "asset"]],
            pnl_raw[["DISPLAY_NAME", "ASSET"]].rename(columns={"DISPLAY_NAME": "display_name", "ASSET": "asset"}),
            nonpnl_raw[["DISPLAY_NAME", "ASSET"]].rename(columns={"DISPLAY_NAME": "display_name", "ASSET": "asset"}),
        ],
        ignore_index=True,
    ).drop_duplicates()
    other_keys = other_keys.merge(open_keys[["display_name", "asset"]], on=["display_name", "asset"], how="left", indicator=True)
    other_keys = other_keys[other_keys["_merge"] == "left_only"][["display_name", "asset"]]
    if len(other_keys):
        start_order = open_keys["order"].max() + 1 if len(open_keys) else 0
        other_keys["order"] = np.arange(start_order, start_order + len(other_keys))
        keys = pd.concat([open_keys, other_keys], ignore_index=True)
    else:
        keys = open_keys.copy()
    return keys.sort_values("order").reset_index(drop=True)


def write_workbook(
    output_path: Path,
    month_end: datetime,
    keys: pd.DataFrame,
    pnl_raw: pd.DataFrame,
    nonpnl_raw: pd.DataFrame,
    open_raw: pd.DataFrame,
    close_raw: pd.DataFrame,
    price_df: pd.DataFrame,
    stipend_uuid: str,
    stipend_display_name: str,
    stipend_asset: str,
    stipend_amount: float,
) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with pd.ExcelWriter(output_path, engine="xlsxwriter", datetime_format="yyyy-mm-dd") as writer:
        pnl_raw.to_excel(writer, sheet_name="Raw_PNL", index=False)
        nonpnl_raw.to_excel(writer, sheet_name="Raw_NONPNL", index=False)
        open_raw.to_excel(writer, sheet_name="Raw_Balance_Open", index=False)
        close_raw.to_excel(writer, sheet_name="Raw_Balance_Close", index=False)
        price_df.to_excel(writer, sheet_name="Price Data", index=False)

        workbook = writer.book
        audit_ws = workbook.add_worksheet("Audit")
        writer.sheets["Audit"] = audit_ws

        config_ws = workbook.add_worksheet("Config")
        writer.sheets["Config"] = config_ws

        header_fmt = workbook.add_format({"bold": True, "bg_color": "#C6EFCE", "align": "center", "valign": "vcenter"})
        label_fmt = workbook.add_format({"bold": True})
        num_fmt = workbook.add_format({"num_format": "#,##0.########"})
        usd_num_fmt = workbook.add_format({"num_format": "$#,##0.00;[Red]$#,##0.00"})
        usd_sum_fmt = workbook.add_format({"num_format": "$#,##0.00;[Red]$#,##0.00", "bold": True})
        date_fmt = workbook.add_format({"num_format": "mm/dd/yyyy"})

        # Config sheet
        config_ws.write(0, 0, "Key", header_fmt)
        config_ws.write(0, 1, "Value", header_fmt)
        config_ws.write(1, 0, "stipend_uuid")
        config_ws.write(1, 1, stipend_uuid)
        config_ws.write(2, 0, "stipend_display_name")
        config_ws.write(2, 1, stipend_display_name)
        config_ws.write(3, 0, "stipend_asset")
        config_ws.write(3, 1, stipend_asset)
        config_ws.write(4, 0, "stipend_amount")
        config_ws.write(4, 1, stipend_amount)
        config_ws.write(5, 0, "stipend_amount_neg")
        config_ws.write_formula(5, 1, "=-B5")

        uuid_cell = "Config!$B$2"
        name_cell = "Config!$B$3"
        amount_cell = "Config!$B$5"
        neg_amount_cell = "Config!$B$6"

        audit_ws.write_datetime(0, 4, month_end, date_fmt)

        headers = [
            "Exchange",
            "Account",
            "Token",
            "Opening Balance (Token)",
            "Realised PNL (Tokens)",
            "Funding",
            "Fees",
            "Stipends",
            "Auto conversion",
            "Loan Deposit",
            "Loan Withdrawal",
            "Deposits",
            "Withdrawals",
            "Closing Balance (Token)",
            "Token Movement Control",
        ]

        header_row = 3
        start_row = header_row + 1

        for col_idx, header in enumerate(headers, start=1):
            audit_ws.write(header_row, col_idx, header, header_fmt)

        audit_ws.write(start_row, 0, "Tokens", label_fmt)

        for i, row in keys.iterrows():
            r = start_row + i
            excel_row = r + 1
            audit_ws.write(r, 1, DEFAULT_EXCHANGE)
            audit_ws.write(r, 2, row["display_name"])
            audit_ws.write(r, 3, row["asset"])

            audit_ws.write_formula(
                r,
                4,
                f"=IFERROR(SUMIFS(Raw_Balance_Open!$F:$F,Raw_Balance_Open!$C:$C,$C{excel_row},Raw_Balance_Open!$E:$E,$D{excel_row}),0)",
                num_fmt,
            )
            audit_ws.write_formula(
                r,
                5,
                f"=IFERROR(SUMIFS(Raw_PNL!$D:$D,Raw_PNL!$E:$E,$C{excel_row},Raw_PNL!$G:$G,$D{excel_row}),0)",
                num_fmt,
            )
            audit_ws.write_formula(
                r,
                6,
                f"=IFERROR(SUMIFS(Raw_NONPNL!$D:$D,Raw_NONPNL!$C:$C,\"FUNDING\",Raw_NONPNL!$E:$E,$C{excel_row},Raw_NONPNL!$G:$G,$D{excel_row}),0)",
                num_fmt,
            )
            audit_ws.write_formula(
                r,
                7,
                f"=IFERROR(SUMIFS(Raw_NONPNL!$D:$D,Raw_NONPNL!$C:$C,\"TRADING_FEE\",Raw_NONPNL!$E:$E,$C{excel_row},Raw_NONPNL!$G:$G,$D{excel_row}),0)",
                num_fmt,
            )

            dep = (
                f"IFERROR(SUMIFS(Raw_NONPNL!$D:$D,Raw_NONPNL!$C:$C,\"TRANSFER_DEPOSIT\","
                f"Raw_NONPNL!$E:$E,$C{excel_row},Raw_NONPNL!$F:$F,{uuid_cell},Raw_NONPNL!$G:$G,$D{excel_row},"
                f"Raw_NONPNL!$D:$D,{amount_cell}),0)"
            )
            wd = (
                f"IFERROR(SUMIFS(Raw_NONPNL!$D:$D,Raw_NONPNL!$C:$C,\"TRANSFER_WITHDRAW\","
                f"Raw_NONPNL!$E:$E,$C{excel_row},Raw_NONPNL!$F:$F,{uuid_cell},Raw_NONPNL!$G:$G,$D{excel_row},"
                f"Raw_NONPNL!$D:$D,{neg_amount_cell}),0)"
            )
            hold = (
                f"IFERROR(SUMIFS(Raw_NONPNL!$D:$D,Raw_NONPNL!$C:$C,\"TRANSFER_PLACE_HOLD\","
                f"Raw_NONPNL!$E:$E,$C{excel_row},Raw_NONPNL!$F:$F,{uuid_cell},Raw_NONPNL!$G:$G,$D{excel_row},"
                f"Raw_NONPNL!$D:$D,{neg_amount_cell}),0)"
            )
            audit_ws.write_formula(r, 8, f"=MAX(ABS({dep}),ABS({wd}),ABS({hold}))", num_fmt)

            audit_ws.write_formula(r, 9, "=0", num_fmt)

            audit_ws.write_formula(
                r,
                10,
                f"=IFERROR(SUMIFS(Raw_NONPNL!$D:$D,Raw_NONPNL!$C:$C,\"INTRA_ORG_PORTFOLIO_BALANCE_DEPOSIT\",Raw_NONPNL!$E:$E,$C{excel_row},Raw_NONPNL!$G:$G,$D{excel_row}),0)",
                num_fmt,
            )
            audit_ws.write_formula(
                r,
                11,
                f"=IFERROR(SUMIFS(Raw_NONPNL!$D:$D,Raw_NONPNL!$C:$C,\"INTRA_ORG_PORTFOLIO_BALANCE_WITHDRAW\",Raw_NONPNL!$E:$E,$C{excel_row},Raw_NONPNL!$G:$G,$D{excel_row}),0)",
                num_fmt,
            )

            deposit_regular = (
                f"IFERROR(SUMIFS(Raw_NONPNL!$D:$D,Raw_NONPNL!$C:$C,\"TRANSFER_DEPOSIT\","
                f"Raw_NONPNL!$E:$E,$C{excel_row},Raw_NONPNL!$G:$G,$D{excel_row}),0)"
            )
            deposit_excluding_stipend = (
                f"IFERROR(SUMIFS(Raw_NONPNL!$D:$D,Raw_NONPNL!$C:$C,\"TRANSFER_DEPOSIT\","
                f"Raw_NONPNL!$E:$E,$C{excel_row},Raw_NONPNL!$G:$G,$D{excel_row},"
                f"Raw_NONPNL!$D:$D,\"<>\"&{amount_cell}),0)"
            )
            audit_ws.write_formula(
                r,
                12,
                f"=IF($C{excel_row}={name_cell},{deposit_excluding_stipend},{deposit_regular})",
                num_fmt,
            )

            withdraw_regular = (
                f"IFERROR(SUMIFS(Raw_NONPNL!$D:$D,Raw_NONPNL!$C:$C,\"TRANSFER_WITHDRAW\","
                f"Raw_NONPNL!$E:$E,$C{excel_row},Raw_NONPNL!$G:$G,$D{excel_row}),0)"
                f"+IFERROR(SUMIFS(Raw_NONPNL!$D:$D,Raw_NONPNL!$C:$C,\"TRANSFER_PLACE_HOLD\","
                f"Raw_NONPNL!$E:$E,$C{excel_row},Raw_NONPNL!$G:$G,$D{excel_row}),0)"
            )
            audit_ws.write_formula(
                r,
                13,
                f"={withdraw_regular}",
                num_fmt,
            )

            audit_ws.write_formula(
                r,
                14,
                f"=IFERROR(SUMIFS(Raw_Balance_Close!$F:$F,Raw_Balance_Close!$C:$C,$C{excel_row},Raw_Balance_Close!$E:$E,$D{excel_row}),0)",
                num_fmt,
            )
            audit_ws.write_formula(
                r,
                15,
                f"=E{excel_row}+F{excel_row}+G{excel_row}+H{excel_row}+I{excel_row}+J{excel_row}+K{excel_row}+L{excel_row}+M{excel_row}+N{excel_row}-O{excel_row}",
                num_fmt,
            )

        sum_row = start_row + len(keys)
        audit_ws.write(sum_row, 3, "SUM", label_fmt)
        for col in range(4, 16):
            col_letter = chr(ord("A") + col)
            audit_ws.write_formula(sum_row, col, f"=SUM({col_letter}{start_row+1}:{col_letter}{sum_row})", label_fmt)

        usd_label_row = sum_row + 2
        audit_ws.write(usd_label_row, 0, "USD Values", label_fmt)
        usd_header_row = usd_label_row + 1
        usd_start_row = usd_header_row + 1

        for col_idx, header in enumerate(headers, start=1):
            audit_ws.write(usd_header_row, col_idx, header, header_fmt)

        for i, _ in keys.iterrows():
            r = usd_start_row + i
            token_row = start_row + i + 1
            audit_ws.write(r, 1, DEFAULT_EXCHANGE)
            audit_ws.write(r, 2, keys.loc[i, "display_name"])
            audit_ws.write(r, 3, keys.loc[i, "asset"])

            price_formula = f"IFERROR(SUMIFS('Price Data'!$C:$C,'Price Data'!$A:$A,$E$1,'Price Data'!$B:$B,$D{token_row}),0)"
            audit_ws.write_formula(r, 4, f"=E{token_row}*{price_formula}", usd_num_fmt)
            audit_ws.write_formula(r, 5, f"=F{token_row}*{price_formula}", usd_num_fmt)
            audit_ws.write_formula(r, 6, f"=G{token_row}*{price_formula}", usd_num_fmt)
            audit_ws.write_formula(r, 7, f"=H{token_row}*{price_formula}", usd_num_fmt)
            audit_ws.write_formula(r, 8, f"=I{token_row}*{price_formula}", usd_num_fmt)
            audit_ws.write_formula(r, 9, f"=J{token_row}*{price_formula}", usd_num_fmt)
            audit_ws.write_formula(r, 10, f"=K{token_row}*{price_formula}", usd_num_fmt)
            audit_ws.write_formula(r, 11, f"=L{token_row}*{price_formula}", usd_num_fmt)
            audit_ws.write_formula(r, 12, f"=M{token_row}*{price_formula}", usd_num_fmt)
            audit_ws.write_formula(r, 13, f"=N{token_row}*{price_formula}", usd_num_fmt)
            audit_ws.write_formula(r, 14, f"=O{token_row}*{price_formula}", usd_num_fmt)
            audit_ws.write_formula(r, 15, f"=P{token_row}*{price_formula}", usd_num_fmt)

        usd_sum_row = usd_start_row + len(keys)
        audit_ws.write(usd_sum_row, 3, "SUM", label_fmt)
        for col in range(4, 16):
            col_letter = chr(ord("A") + col)
            audit_ws.write_formula(usd_sum_row, col, f"=SUM({col_letter}{usd_start_row+1}:{col_letter}{usd_sum_row})", usd_sum_fmt)

        pnl_label_row = usd_sum_row + 2
        pnl_start_row = pnl_label_row + 1
        audit_ws.write(pnl_label_row, 1, "PNL Analysis (USD)", label_fmt)

        usd_sum_excel_row = usd_sum_row + 1
        opening_cell = f"E{usd_sum_excel_row}"
        closing_cell = f"O{usd_sum_excel_row}"
        net_transfers = f"(K{usd_sum_excel_row}+L{usd_sum_excel_row}+M{usd_sum_excel_row}+N{usd_sum_excel_row})"
        realised_cell = f"F{usd_sum_excel_row}"
        funding_cell = f"G{usd_sum_excel_row}"
        fees_cell = f"H{usd_sum_excel_row}"
        stipends_cell = f"I{usd_sum_excel_row}"
        auto_cell = f"J{usd_sum_excel_row}"
        m2m_expr = f"{closing_cell}-{opening_cell}-{net_transfers}-{realised_cell}-{funding_cell}-{fees_cell}-{stipends_cell}-{auto_cell}"
        sum_pnl_expr = f"{realised_cell}+{funding_cell}+{fees_cell}+{auto_cell}"
        total_pnl_expr = f"{sum_pnl_expr}+{m2m_expr}"

        pnl_rows = [
            ("Opening Balance (USD)", f"={opening_cell}"),
            ("Closing Balance (USD)", f"={closing_cell}"),
            ("Net Transfers (USD)", f"={net_transfers}"),
            ("Stipends (USD)", f"={stipends_cell}"),
            ("Auto conversion (USD)", f"={auto_cell}"),
            ("Sum PNL (Pre M2M)", f"={sum_pnl_expr}"),
            ("M2M (USD)", f"={m2m_expr}"),
            ("Total PNL (USD)", ""),
            ("Calculated Closing (USD)", ""),
            ("Closing Diff (USD)", ""),
        ]

        sum_pnl_index = next(i for i, (label, _) in enumerate(pnl_rows) if label == "Sum PNL (Pre M2M)")
        m2m_index = next(i for i, (label, _) in enumerate(pnl_rows) if label == "M2M (USD)")
        total_index = next(i for i, (label, _) in enumerate(pnl_rows) if label == "Total PNL (USD)")
        opening_index = next(i for i, (label, _) in enumerate(pnl_rows) if label == "Opening Balance (USD)")
        closing_index = next(i for i, (label, _) in enumerate(pnl_rows) if label == "Closing Balance (USD)")
        net_transfers_index = next(i for i, (label, _) in enumerate(pnl_rows) if label == "Net Transfers (USD)")
        stipends_index = next(i for i, (label, _) in enumerate(pnl_rows) if label == "Stipends (USD)")
        calc_close_index = next(i for i, (label, _) in enumerate(pnl_rows) if label == "Calculated Closing (USD)")
        diff_index = next(i for i, (label, _) in enumerate(pnl_rows) if label == "Closing Diff (USD)")

        for i, (label, formula) in enumerate(pnl_rows):
            r = pnl_start_row + i
            audit_ws.write(r, 1, label)
            if formula:
                audit_ws.write_formula(r, 4, formula, usd_num_fmt)

        sum_pnl_row = pnl_start_row + sum_pnl_index + 1
        m2m_row = pnl_start_row + m2m_index + 1
        total_row = pnl_start_row + total_index + 1
        opening_row = pnl_start_row + opening_index + 1
        closing_row = pnl_start_row + closing_index + 1
        net_transfers_row = pnl_start_row + net_transfers_index + 1
        stipends_row = pnl_start_row + stipends_index + 1
        calc_close_row = pnl_start_row + calc_close_index + 1
        diff_row = pnl_start_row + diff_index + 1
        audit_ws.write_formula(total_row - 1, 4, f"=E{sum_pnl_row}+E{m2m_row}", usd_num_fmt)
        audit_ws.write_formula(
            calc_close_row - 1,
            4,
            f"=E{opening_row}+E{net_transfers_row}+E{stipends_row}+E{total_row}",
            usd_num_fmt,
        )
        audit_ws.write_formula(diff_row - 1, 4, f"=E{closing_row}-E{calc_close_row}", usd_num_fmt)

        audit_ws.set_column(0, 0, 14)
        audit_ws.set_column(1, 1, 22)
        audit_ws.set_column(2, 2, 32)
        audit_ws.set_column(3, 3, 10)
        audit_ws.set_column(4, 15, 18)
        audit_ws.freeze_panes(4, 4)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate Coinbase quantity walk workbook")
    parser.add_argument("--pnl", required=True, help="Path to PNL CSV (XBTODEC_PNL...)")
    parser.add_argument("--nonpnl", required=True, help="Path to NONPNL CSV (XBTODEC_NONPNL...)")
    parser.add_argument("--open-balance", required=True, help="Path to opening balance CSV")
    parser.add_argument("--close-balance", required=True, help="Path to closing balance CSV")
    parser.add_argument("--output-dir", default="", help="Override output directory")
    parser.add_argument("--version", type=int, default=1, help="Version number for output filename")
    parser.add_argument("--write-cache", action="store_true", help="Persist fetched prices to master cache")
    parser.add_argument("--stipend-uuid", default=DEFAULT_STIPEND_UUID, help="UUID for stipend account")
    parser.add_argument("--stipend-display-name", default=DEFAULT_STIPEND_DISPLAY_NAME, help="Display name for stipend account")
    parser.add_argument("--stipend-asset", default=DEFAULT_STIPEND_ASSET, help="Asset for stipend detection")
    parser.add_argument("--stipend-amount", type=float, default=None, help="Override stipend amount")
    args = parser.parse_args()

    pnl_raw = pd.read_csv(args.pnl)
    nonpnl_raw = pd.read_csv(args.nonpnl)
    open_raw = pd.read_csv(args.open_balance)
    close_raw = pd.read_csv(args.close_balance)

    month_end = month_end_from_close_balance(close_raw)
    month_label = month_end.strftime("%b%y")
    output_dir = Path(args.output_dir) if args.output_dir else SCRIPT_DIR / "outputs" / month_label
    output_path = output_dir / f"Coinbase Quantity Walk {month_label} -V{args.version} (manual).xlsx"

    keys = build_keys(open_raw, close_raw, pnl_raw, nonpnl_raw)
    tokens = sorted(set(keys["asset"].dropna().astype(str).str.upper().tolist()))

    stipend_amount = args.stipend_amount
    if stipend_amount is None:
        stipend_amount = detect_stipend_amount(nonpnl_raw, args.stipend_uuid, args.stipend_asset)
    stipend_amount = float(stipend_amount or 0)

    config = load_config()
    start_date = month_end - timedelta(days=370)
    end_date = month_end + timedelta(days=35)
    price_df = build_price_data(tokens, start_date, end_date, config, write_cache=args.write_cache)

    write_workbook(
        output_path=output_path,
        month_end=month_end,
        keys=keys,
        pnl_raw=pnl_raw,
        nonpnl_raw=nonpnl_raw,
        open_raw=open_raw,
        close_raw=close_raw,
        price_df=price_df,
        stipend_uuid=args.stipend_uuid,
        stipend_display_name=args.stipend_display_name,
        stipend_asset=args.stipend_asset,
        stipend_amount=stipend_amount,
    )

    print(f"[DONE] Wrote {output_path}")


if __name__ == "__main__":
    main()
