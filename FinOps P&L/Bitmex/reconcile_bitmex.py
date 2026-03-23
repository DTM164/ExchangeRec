#!/usr/bin/env python3
"""
Bitmex balance-based reconciliation generator.

Reads one or more Bitmex wallet history CSVs and produces:
  1) Audit summary sheet (modeled on the Bitmex example "Audit" tab)
  2) Raw export sheet with parsed numeric columns
  3) CSV values export of the audit summary
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Dict, Iterable, List, Tuple

import pandas as pd
from openpyxl.styles import Font, PatternFill, Alignment, numbers
from openpyxl.utils import get_column_letter
import requests


ACCOUNT_LABELS = {
    "EMM2": "SubAccount EMM2",
    "EMM3": "SubAccount EMM3",
    "EMM": "SubAccount EMM",
    "MAIN": "Main",
}

TOKEN_PRICE_ALIASES = {
    "USDt": "USDT",
    "USDT": "USDT",
    "USDc": "USDC",
    "USDC": "USDC",
    "XBt": "BTC",
    "BTC": "BTC",
}

TOKEN_SYMBOL_MAP = {
    "USDt": "USDT",
    "USDT": "USDT",
    "USDc": "USDC",
    "USDC": "USDC",
    "XBt": "BTC",
    "BTC": "BTC",
}

STABLECOINS = {"USDt", "USDT", "USDc", "USDC"}

COINGECKO_API_KEY = "CG-3smeUDquFfyYC6Zw8aE9Sm9J"
COINGECKO_BASE_URL = "https://pro-api.coingecko.com/api/v3"
COINGECKO_PUBLIC_URL = "https://api.coingecko.com/api/v3"

COINGECKO_IDS = {
    "BTC": "bitcoin",
    "USDT": "tether",
    "USDC": "usd-coin",
}

BALANCE_CACHE_NAME = "Bitmex_balance_cache.csv"
DELIVERABLE_BASE = "Bitmex Quantity Walk"
VERSION_TYPE = "manual"



@dataclass
class PriceLookup:
    btc_prices: pd.DataFrame
    btc_month_end_overrides: Dict[datetime.date, float] = field(default_factory=dict)

    def get_price(self, token: str, as_of: datetime) -> float | None:
        token_key = TOKEN_PRICE_ALIASES.get(token, token)
        if token_key in ("USDT", "USDC"):
            return 1.0
        if token_key == "BTC":
            override = self.btc_month_end_overrides.get(as_of.date())
            if override is not None:
                return override
            return self._price_from_cache(as_of)
        return None

    def _price_from_cache(self, as_of: datetime) -> float | None:
        if self.btc_prices.empty:
            return None
        df = self.btc_prices.copy()
        df = df[df["Date"] <= as_of.date()]
        if df.empty:
            return None
        return float(df.iloc[-1]["Price"])


def parse_value_and_token(raw: str | float | int | None) -> Tuple[float, str | None]:
    if raw is None or (isinstance(raw, float) and pd.isna(raw)):
        return 0.0, None
    value = str(raw).strip()
    if value in {"", "-"}:
        return 0.0, None
    parts = value.split()
    if not parts:
        return 0.0, None
    number_str = parts[0].replace(",", "")
    token = parts[1] if len(parts) > 1 else None
    try:
        return float(number_str), token
    except ValueError:
        return 0.0, token


def load_bitmex_csv(csv_path: Path, account_label: str) -> pd.DataFrame:
    df = pd.read_csv(csv_path, dtype=str)
    if df.empty:
        for col in ["transactTime", "amount", "fee", "walletBalance", "currency"]:
            if col not in df.columns:
                df[col] = pd.Series(dtype="object")
        df["transactTime"] = pd.to_datetime(
            df["transactTime"],
            format="%d %b %Y, %I:%M:%S %p",
            errors="coerce",
        )
        df["account_label"] = account_label
        df["amount_value"] = pd.Series(dtype="float")
        df["fee_value"] = pd.Series(dtype="float")
        df["wallet_balance_value"] = pd.Series(dtype="float")
        df["amount_token"] = pd.Series(dtype="object")
        df["fee_token"] = pd.Series(dtype="object")
        df["wallet_balance_token"] = pd.Series(dtype="object")
        df["token"] = df["currency"].fillna(df["amount_token"])
        return df
    df["transactTime"] = pd.to_datetime(
        df["transactTime"],
        format="%d %b %Y, %I:%M:%S %p",
        errors="coerce",
    )
    bad_dates = df["transactTime"].isna().sum()
    if bad_dates:
        df = df[df["transactTime"].notna()].copy().reset_index(drop=True)
    df["account_label"] = account_label

    amount_values, amount_tokens = zip(*df["amount"].map(parse_value_and_token))
    fee_values, fee_tokens = zip(*df["fee"].map(parse_value_and_token))
    wallet_values, wallet_tokens = zip(*df["walletBalance"].map(parse_value_and_token))

    df["amount_value"] = pd.to_numeric(pd.Series(amount_values), errors="coerce").fillna(0.0)
    df["fee_value"] = pd.to_numeric(pd.Series(fee_values), errors="coerce").fillna(0.0)
    df["wallet_balance_value"] = pd.to_numeric(pd.Series(wallet_values), errors="coerce").fillna(0.0)

    df["amount_token"] = amount_tokens
    df["fee_token"] = fee_tokens
    df["wallet_balance_token"] = wallet_tokens

    df["token"] = df["currency"].fillna(df["amount_token"])
    if "transactStatus" in df.columns:
        df = df[df["transactStatus"].eq("Completed")].copy()
    return df


def derive_account_label(csv_path: Path) -> str:
    name = csv_path.stem.upper()
    for key, label in ACCOUNT_LABELS.items():
        if key in name:
            return label
    return csv_path.stem


def resolve_base_dir(input_dir: Path) -> Path:
    resolved = input_dir.resolve()
    for parent in [resolved] + list(resolved.parents):
        if parent.name == "FinOps P&L":
            return parent
    raise RuntimeError("Could not locate FinOps P&L root from input dir.")


def resolve_bitmex_dir(input_dir: Path) -> Path:
    resolved = input_dir.resolve()
    for parent in [resolved] + list(resolved.parents):
        if parent.name == "Bitmex":
            return parent
    raise RuntimeError("Could not locate Bitmex folder from input dir.")


def load_balance_cache(cache_path: Path) -> pd.DataFrame:
    columns = ["Month", "Account", "Token", "BeginningBalance", "EndingBalance", "Source"]
    if cache_path.exists():
        df = pd.read_csv(cache_path, dtype={"Month": str, "Account": str, "Token": str, "Source": str})
        for col in columns:
            if col not in df.columns:
                df[col] = pd.Series(dtype="object")
        return df[columns]
    return pd.DataFrame(columns=columns)


def save_balance_cache(cache_path: Path, df: pd.DataFrame) -> None:
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(cache_path, index=False)


def infer_month_from_files(input_dir: Path) -> pd.Period:
    month_map = {
        "JAN": 1,
        "FEB": 2,
        "MAR": 3,
        "APR": 4,
        "MAY": 5,
        "JUN": 6,
        "JUL": 7,
        "AUG": 8,
        "SEP": 9,
        "OCT": 10,
        "NOV": 11,
        "DEC": 12,
    }
    for csv_path in sorted(input_dir.glob("*.csv")):
        stem = csv_path.stem.upper()
        for abbr, month_num in month_map.items():
            if abbr in stem:
                idx = stem.find(abbr)
                suffix = stem[idx + 3 : idx + 5]
                if suffix.isdigit():
                    year = 2000 + int(suffix)
                    return pd.Period(f"{year}-{month_num:02d}", freq="M")
    raise RuntimeError("Unable to infer month from input filenames.")


def infer_month_from_input_dir(input_dir: Path) -> pd.Period:
    name = input_dir.name.upper()
    month_map = {
        "JAN": 1,
        "FEB": 2,
        "MAR": 3,
        "APR": 4,
        "MAY": 5,
        "JUN": 6,
        "JUL": 7,
        "AUG": 8,
        "SEP": 9,
        "OCT": 10,
        "NOV": 11,
        "DEC": 12,
    }
    for abbr, month_num in month_map.items():
        if abbr in name:
            idx = name.find(abbr)
            suffix = name[idx + 3 : idx + 5]
            if suffix.isdigit():
                year = 2000 + int(suffix)
                return pd.Period(f"{year}-{month_num:02d}", freq="M")
    raise RuntimeError("Unable to infer month from input folder name.")


def next_deliverable_version(output_root: Path, month_label: str, version_type: str, legacy_dir: Path) -> int:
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
    if version_type == "manual" and legacy_dir.exists():
        for path in legacy_dir.glob("bitmex_monthly_reconciliation_v*_*.xlsx"):
            stem = path.stem
            try:
                v_part = stem.split("_v", 1)[1].split("_", 1)[0]
                version = max(version, int(v_part))
            except (IndexError, ValueError):
                continue
    return version + 1


def load_price_cache(base_dir: Path, btc_month_end_overrides: Dict[datetime.date, float]) -> PriceLookup:
    price_path = base_dir / "Deribit" / "data" / "price_cache" / "BTC_prices.csv"
    if price_path.exists():
        df = pd.read_csv(price_path)
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce").dt.date
        df = df.dropna(subset=["Date"]).sort_values("Date")
        return PriceLookup(
            btc_prices=df[["Date", "PriceUSD"]].rename(columns={"PriceUSD": "Price"}),
            btc_month_end_overrides=btc_month_end_overrides,
        )
    return PriceLookup(
        btc_prices=pd.DataFrame(columns=["Date", "Price"]),
        btc_month_end_overrides=btc_month_end_overrides,
    )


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


def date_ranges(dates: List[datetime.date]) -> List[Tuple[datetime.date, datetime.date]]:
    if not dates:
        return []
    dates = sorted(dates)
    ranges = []
    start = dates[0]
    end = dates[0]
    for d in dates[1:]:
        if d == end + timedelta(days=1):
            end = d
        else:
            ranges.append((start, end))
            start = d
            end = d
    ranges.append((start, end))
    return ranges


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


def categorize_amounts(group: pd.DataFrame) -> Dict[str, float]:
    buckets = {
        "realised_pnl": 0.0,
        "funding": 0.0,
        "fees": 0.0,
        "stipends": 0.0,
        "spot_trade": 0.0,
        "auto_conversion": 0.0,
        "loan_deposit": 0.0,
        "loan_withdrawal": 0.0,
        "deposits": 0.0,
        "withdrawals": 0.0,
        "transfer": 0.0,
    }

    realised = group[group["transactType"] == "RealisedPNL"]
    buckets["realised_pnl"] = (realised["amount_value"] - realised["fee_value"]).sum()
    buckets["funding"] = group.loc[group["transactType"] == "Funding", "amount_value"].sum()
    buckets["spot_trade"] = group.loc[group["transactType"] == "SpotTrade", "amount_value"].sum()
    buckets["transfer"] = group.loc[group["transactType"] == "Transfer", "amount_value"].sum()
    buckets["fees"] = group.loc[group["transactType"] != "Funding", "fee_value"].sum()
    buckets["withdrawals"] = group.loc[group["transactType"] == "Withdrawal", "amount_value"].sum()
    return buckets


def build_audit_summary(df: pd.DataFrame, price_lookup: PriceLookup) -> pd.DataFrame:
    if df.empty:
        return pd.DataFrame()

    df = df.sort_values("transactTime")
    target_month = df["transactTime"].max().to_period("M")
    df = df[df["transactTime"].dt.to_period("M") == target_month]
    month_end = target_month.end_time.to_pydatetime()

    rows: List[List[object]] = []
    for (account, token), group in df.groupby(["account_label", "token"], dropna=False):
        group = group.sort_values("transactTime")
        first_row = group.iloc[0]
        opening = first_row["wallet_balance_value"] - first_row["amount_value"] - first_row["fee_value"]
        closing = group.iloc[-1]["wallet_balance_value"]

        buckets = categorize_amounts(group)
        total_movement = sum(buckets.values())
        closing_calc = opening + total_movement
        token_movement_control = closing_calc - closing

        price = price_lookup.get_price(token, month_end)
        usd_discrepancy = token_movement_control * price if price is not None else None

        rows.append(
            [
                "",  # section label (filled later)
                "BITMEX",
                account,
                token,
                opening,
                buckets["realised_pnl"],
                buckets["funding"],
                buckets["fees"],
                buckets["stipends"],
                buckets["spot_trade"],
                buckets["auto_conversion"],
                buckets["loan_deposit"],
                buckets["loan_withdrawal"],
                buckets["deposits"],
                buckets["withdrawals"],
                buckets["transfer"],
                closing,
                token_movement_control,
                usd_discrepancy,
                price,
            ]
        )

    cols = [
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
    ]

    summary = pd.DataFrame(rows, columns=cols)
    if not summary.empty:
        summary.iloc[0, 0] = "Tokens"
    return summary


def add_carry_rows(
    summary: pd.DataFrame,
    carry_rows: List[Dict[str, object]],
) -> pd.DataFrame:
    if not carry_rows:
        return summary
    carry_df = pd.DataFrame(carry_rows, columns=summary.columns)
    combined = pd.concat([summary, carry_df], ignore_index=True)
    if not combined.empty:
        combined.iloc[0, 0] = "Tokens"
    return combined


def next_version(output_dir: Path, prefix: str, extension: str) -> int:
    existing = output_dir.glob(f"{prefix}_v*.{extension}")
    versions = []
    for path in existing:
        stem = path.stem
        parts = stem.split("_v")
        if len(parts) < 2:
            continue
        version_part = parts[-1].split("_")[0]
        try:
            versions.append(int(version_part))
        except ValueError:
            continue
    return max(versions, default=0) + 1


def generate_outputs(input_dir: Path, output_xlsx: Path | None, output_csv: Path | None) -> None:
    csv_files = sorted(input_dir.glob("*.csv"))
    empty_raw = pd.DataFrame(
        columns=[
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
    )

    raw_by_label: Dict[str, pd.DataFrame] = {}
    frames = []
    if not csv_files:
        raw_by_label["Main"] = empty_raw.copy()
        raw_by_label["SubAccount EMM"] = empty_raw.copy()
    else:
        for csv_path in csv_files:
            account_label = derive_account_label(csv_path)
            raw_by_label[account_label] = pd.read_csv(csv_path, dtype=str)
            frames.append(load_bitmex_csv(csv_path, account_label))

    if frames:
        df = pd.concat(frames, ignore_index=True)
    else:
        df = pd.DataFrame()
    btc_month_end_overrides = {datetime(2025, 1, 31).date(): 102402.79}
    base_dir = resolve_base_dir(input_dir)
    bitmex_dir = resolve_bitmex_dir(input_dir)
    if df.empty or df["transactTime"].isna().all():
        try:
            target_month = infer_month_from_files(input_dir)
        except RuntimeError:
            target_month = infer_month_from_input_dir(input_dir)
        df_month = df.copy()
    else:
        target_month = df["transactTime"].max().to_period("M")
        df_month = df[df["transactTime"].dt.to_period("M") == target_month]
    if "account_label" not in df_month.columns:
        df_month = pd.DataFrame(columns=["account_label", "token"])
    month_label = target_month.strftime("%b%y")
    month_key = target_month.strftime("%Y-%m")
    prev_month_key = (target_month - 1).strftime("%Y-%m")
    month_start = target_month.start_time.to_pydatetime().date()
    month_end_date = target_month.end_time.to_pydatetime().date()

    price_lookup = load_price_cache(base_dir, btc_month_end_overrides)
    summary = build_audit_summary(df, price_lookup)
    month_end = target_month.end_time.to_pydatetime()

    output_root = base_dir / "outputs"
    balance_cache_path = output_root / BALANCE_CACHE_NAME
    balance_cache = load_balance_cache(balance_cache_path)

    # --- Dynamic token_rows discovery ---
    # Canonical ordering for accounts and tokens so output is deterministic
    ACCOUNT_ORDER = ["Main", "SubAccount EMM", "SubAccount EMM2", "SubAccount EMM3"]
    TOKEN_ORDER = ["XBt", "USDt", "USDc", "USDC"]

    discovered_pairs: set = set()
    # Source 1: actual transaction data for this month
    if not df_month.empty:
        for _, row in df_month[["account_label", "token"]].drop_duplicates().iterrows():
            discovered_pairs.add((row["account_label"], row["token"]))
    # Source 2: all data (includes prior-month rows used for opening balances)
    if not df.empty:
        for _, row in df[["account_label", "token"]].drop_duplicates().iterrows():
            discovered_pairs.add((row["account_label"], row["token"]))
    # Source 3: balance cache (carry-forward pairs from prior months)
    if not balance_cache.empty:
        for _, row in balance_cache[["Account", "Token"]].drop_duplicates().iterrows():
            discovered_pairs.add((row["Account"], row["Token"]))

    def _sort_key(pair):
        acct, tok = pair
        a_idx = ACCOUNT_ORDER.index(acct) if acct in ACCOUNT_ORDER else len(ACCOUNT_ORDER)
        t_idx = TOKEN_ORDER.index(tok) if tok in TOKEN_ORDER else len(TOKEN_ORDER)
        return (a_idx, t_idx)

    token_rows = sorted(discovered_pairs, key=_sort_key)
    print(f"[info] Dynamic token_rows ({len(token_rows)} pairs): {token_rows}")

    missing = []
    for account, token in token_rows:
        if df_month[(df_month["account_label"] == account) & (df_month["token"] == token)].empty:
            missing.append(f"{account}-{token}")
    if missing:
        print(f"[warn] Missing in-month data for: {', '.join(missing)}")

    shared_cache_path = base_dir / "Deribit" / "data" / "price_cache" / "Imported_Cached_Price_Data.csv"
    cache_df = load_shared_cache(shared_cache_path)

    required_tokens = sorted(set(df_month["token"].unique()))
    required_symbols = {TOKEN_SYMBOL_MAP.get(token, token) for token in required_tokens}
    required_dates: List[datetime.date] = []
    if not df.empty and not df["transactTime"].isna().all():
        cache_min = cache_df["Date"].min() if not cache_df.empty else None
        start_date = df["transactTime"].min().date()
        if cache_min is not None:
            start_date = min(start_date, cache_min)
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
        start = min(missing_dates)
        end = max(missing_dates)
        for chunk_start, chunk_end in chunk_range(start, end):
            prices = fetch_coingecko_prices(asset_id, chunk_start, chunk_end)
            for day, price in prices.items():
                new_rows.append({"Date": day, "Asset": symbol, "PriceUSD": price})

    if new_rows:
        cache_df = pd.concat([cache_df, pd.DataFrame(new_rows)], ignore_index=True)
        save_shared_cache(shared_cache_path, cache_df)

    price_df = cache_df.copy()
    price_df = price_df.drop_duplicates(["Date", "Asset"], keep="last")
    price_df = price_df.sort_values(["Asset", "Date"])
    price_df_out = price_df[["Date", "Asset", "PriceUSD", "DateSerial"]].rename(columns={"Asset": "Symbol"})

    missing_prices = []
    if required_symbols and required_dates:
        for symbol in sorted(required_symbols):
            if symbol in STABLECOINS:
                continue
            cached_dates = set(price_df.loc[price_df["Asset"] == symbol, "Date"])
            for d in required_dates:
                if d not in cached_dates:
                    missing_prices.append(f"{symbol}-{d}")
        if missing_prices:
            raise RuntimeError(f"Missing Coingecko prices for: {', '.join(missing_prices[:10])}")

    month_output_dir = output_root / month_label
    month_output_dir.mkdir(parents=True, exist_ok=True)

    if output_csv is None or output_xlsx is None:
        version = next_deliverable_version(output_root, month_label, VERSION_TYPE, bitmex_dir / "outputs" / "excel")
        if output_csv is None:
            output_csv = month_output_dir / f"{DELIVERABLE_BASE} {month_label} -V{version} ({VERSION_TYPE}).csv"
        if output_xlsx is None:
            output_xlsx = month_output_dir / f"{DELIVERABLE_BASE} {month_label} -V{version} ({VERSION_TYPE}).xlsx"

    if df.empty:
        normalized = pd.DataFrame(
            columns=[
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
        )
    else:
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

    carry_balances: Dict[Tuple[str, str], float] = {}
    opening_values: Dict[Tuple[str, str], float] = {}
    carry_rows: List[Dict[str, object]] = []
    if not normalized.empty:
        normalized_dates = pd.to_datetime(normalized["Date"], errors="coerce")
        normalized = normalized.copy()
        normalized["Date"] = normalized_dates.dt.date
        for (account, token), group in normalized.groupby(["Account", "Token"], dropna=False):
            group = group.dropna(subset=["Date"]).sort_values("Date")
            if group.empty:
                opening_values[(account, token)] = 0.0
                continue
            before = group[group["Date"] < month_start]
            if not before.empty:
                opening = float(before.iloc[-1]["WalletBalanceValue"])
                opening_values[(account, token)] = opening
                continue
            in_month = group[(group["Date"] >= month_start) & (group["Date"] <= month_end_date)]
            if in_month.empty:
                opening_values[(account, token)] = 0.0
                continue
            first_row = in_month.iloc[0]
            opening = float(first_row["WalletBalanceValue"] - first_row["AmountValue"] - first_row["FeeValue"])
            opening_values[(account, token)] = opening

    for account, token in token_rows:
        has_data = not df_month[(df_month["account_label"] == account) & (df_month["token"] == token)].empty
        prev_match = balance_cache[
            (balance_cache["Month"] == prev_month_key)
            & (balance_cache["Account"] == account)
            & (balance_cache["Token"] == token)
        ]
        prev_end = float(prev_match.iloc[-1]["EndingBalance"]) if not prev_match.empty else None
        if has_data:
            opening = opening_values.get((account, token))
            continue
        # Fallback: if balance cache has no prior-month entry, use the opening
        # balance derived from historical data in the input files (pre-month
        # wallet balance).  This covers currencies with no in-month activity
        # whose prior months were never individually processed into the cache.
        if prev_end is None:
            hist_opening = opening_values.get((account, token))
            if hist_opening is not None and hist_opening != 0.0:
                prev_end = hist_opening
                print(f"[info] Using historical opening balance for carry: "
                      f"{account}/{token} = {prev_end}")
            else:
                continue
        carry_balances[(account, token)] = prev_end
        opening_values[(account, token)] = prev_end
        carry_rows.append(
            {
                "": "",
                "Exchange": "BITMEX",
                "Account ": account,
                "Token": token,
                "Opening Balance (Token)": prev_end,
                "Realised PNL (Tokens) ": 0.0,
                "Funding (included in Fee) ": 0.0,
                "Fees": 0.0,
                "Stipends": 0.0,
                "Spot Trade": 0.0,
                "Auto conversion": 0.0,
                "Loan Deposit ": 0.0,
                "Loan Withdrawal": 0.0,
                "Deposits": 0.0,
                "Withdrawals": 0.0,
                "Transfer": 0.0,
                "Closing Balance (Token)": prev_end,
                "Token Movement Control": 0.0,
                "USD Val of Discrepancy": 0.0,
                "Price @ Month end": price_lookup.get_price(token, month_end),
            }
        )

    if not summary.empty or carry_rows:
        summary = add_carry_rows(summary, carry_rows)

    with pd.ExcelWriter(output_xlsx, engine="openpyxl") as writer:
        for label, raw in raw_by_label.items():
            sheet_name = "Raw Main" if "MAIN" in label.upper() else "Raw EMM"
            raw.to_excel(writer, sheet_name=sheet_name, index=False)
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
                f"=IF(OR($B{row}=\"USDt\",$B{row}=\"USDT\",$B{row}=\"USDC\",$B{row}=\"USDc\"),1,"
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
        token_format_red = '#,##0.000000;[Red]-#,##0.000000'
        usd_format = "$#,##0.00;[Red]-$#,##0.00"
        usd_format_token = "$#,##0.000000;[Red]-$#,##0.000000"

        header_fill = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
        header_font = Font(bold=True)
        header_align = Alignment(horizontal="center", vertical="center", wrap_text=True)
        label_font = Font(bold=True)
        section_fill = PatternFill(start_color="D9E2F3", end_color="D9E2F3", fill_type="solid")
        section_font = Font(bold=True, size=11)
        sum_font = Font(bold=True)
        red_font = Font(color="FF0000")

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
            cell = audit.cell(row=header_row, column=col, value=value)
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = header_align

        data_start = header_row + 1
        for idx, (account, token) in enumerate(token_rows):
            r = data_start + idx
            c1 = audit.cell(row=r, column=1, value="Tokens" if idx == 0 else "")
            if idx == 0:
                c1.font = label_font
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
            withdrawals = (
                f"=SUMIFS({amt_col},{acct_col},{acct},{tok_col},{tok},{type_col},\"Withdrawal\",{date_col},\">=\"&{month_start},{date_col},\"<=\"&{month_end_cell})"
            )

            carry_key = (account, token)
            if carry_key in carry_balances:
                carry_value = carry_balances[carry_key]
                audit.cell(row=r, column=5, value=carry_value)
                audit.cell(row=r, column=6, value=0)
                audit.cell(row=r, column=7, value=0)
                audit.cell(row=r, column=8, value=0)
                audit.cell(row=r, column=9, value=0)
                audit.cell(row=r, column=10, value=0)
                audit.cell(row=r, column=11, value=0)
                audit.cell(row=r, column=12, value=0)
                audit.cell(row=r, column=13, value=0)
                audit.cell(row=r, column=14, value=0)
                audit.cell(row=r, column=15, value=0)
                audit.cell(row=r, column=16, value=0)
                audit.cell(row=r, column=17, value=carry_value)
                audit.cell(row=r, column=18, value=0)
            else:
                opening_value = opening_values.get(carry_key, 0.0)
                audit.cell(row=r, column=5, value=max(opening_value, 0.0))
                audit.cell(row=r, column=6, value=realised)
                audit.cell(row=r, column=7, value=funding)
                audit.cell(row=r, column=8, value=fees)
                audit.cell(row=r, column=9, value=0)
                audit.cell(row=r, column=10, value=spot)
                audit.cell(row=r, column=11, value=0)
                audit.cell(row=r, column=12, value=0)
                audit.cell(row=r, column=13, value=0)
                audit.cell(row=r, column=14, value=0)
                audit.cell(row=r, column=15, value=withdrawals)
                audit.cell(row=r, column=16, value=transfer)
                audit.cell(row=r, column=17, value=closing)

                token_movement = f"=IFERROR(E{r}+F{r}+G{r}+H{r}+I{r}+J{r}+K{r}+L{r}+M{r}+N{r}+O{r}+P{r}-Q{r},0)"
                audit.cell(row=r, column=18, value=token_movement)

            price_end_formula = (
                f"=IF(OR($D{r}=\"USDt\",$D{r}=\"USDT\",$D{r}=\"USDC\",$D{r}=\"USDc\"),1,"
                f"IFERROR(SUMIFS('Price Data'!$C:$C,'Price Data'!$A:$A,$E$1,"
                f"'Price Data'!$B:$B,IF($D{r}=\"XBt\",\"BTC\",$D{r})),NA()))"
            )
            price_start_formula = (
                f"=IF(OR($D{r}=\"USDt\",$D{r}=\"USDT\",$D{r}=\"USDC\",$D{r}=\"USDc\"),1,"
                f"IFERROR(SUMIFS('Price Data'!$C:$C,'Price Data'!$A:$A,$E$2,"
                f"'Price Data'!$B:$B,IF($D{r}=\"XBt\",\"BTC\",$D{r})),NA()))"
            )
            audit.cell(row=r, column=20, value=price_end_formula)
            audit.cell(row=r, column=21, value=price_start_formula)
            audit.cell(row=r, column=19, value=f"=IFERROR(R{r}*T{r},0)")

        usd_start = data_start + len(token_rows) + 2
        for col, value in enumerate(headers, start=1):
            cell = audit.cell(row=usd_start, column=col, value=value if col > 1 else "USD Values")
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = header_align

        usd_rows = []
        for idx, _ in enumerate(token_rows):
            src_row = data_start + idx
            r = usd_start + idx + 1
            audit.cell(row=r, column=2, value="BITMEX")
            audit.cell(row=r, column=3, value=f"=C{src_row}")
            audit.cell(row=r, column=4, value=f"=D{src_row}")
            audit.cell(row=r, column=5, value=f"=E{src_row}*$U{src_row}")
            audit.cell(row=r, column=6, value=f"=SUMIFS(Normalized!$N:$N,Normalized!$A:$A,$C{src_row},Normalized!$B:$B,$D{src_row},Normalized!$D:$D,\">=\"&$E$2,Normalized!$D:$D,\"<=\"&$E$1)")
            audit.cell(row=r, column=7, value=f"=SUMIFS(Normalized!$O:$O,Normalized!$A:$A,$C{src_row},Normalized!$B:$B,$D{src_row},Normalized!$D:$D,\">=\"&$E$2,Normalized!$D:$D,\"<=\"&$E$1)")
            audit.cell(row=r, column=8, value=f"=SUMIFS(Normalized!$P:$P,Normalized!$A:$A,$C{src_row},Normalized!$B:$B,$D{src_row},Normalized!$D:$D,\">=\"&$E$2,Normalized!$D:$D,\"<=\"&$E$1)")
            audit.cell(row=r, column=9, value=0)
            audit.cell(row=r, column=10, value=f"=SUMIFS(Normalized!$Q:$Q,Normalized!$A:$A,$C{src_row},Normalized!$B:$B,$D{src_row},Normalized!$D:$D,\">=\"&$E$2,Normalized!$D:$D,\"<=\"&$E$1)")
            audit.cell(row=r, column=11, value=0)
            audit.cell(row=r, column=12, value=0)
            audit.cell(row=r, column=13, value=0)
            audit.cell(row=r, column=14, value=0)
            audit.cell(row=r, column=15, value=0)
            audit.cell(row=r, column=16, value=f"=SUMIFS(Normalized!$R:$R,Normalized!$A:$A,$C{src_row},Normalized!$B:$B,$D{src_row},Normalized!$D:$D,\">=\"&$E$2,Normalized!$D:$D,\"<=\"&$E$1)")
            audit.cell(row=r, column=17, value=f"=Q{src_row}*$T{src_row}")
            audit.cell(row=r, column=18, value=f"=R{src_row}*$T{src_row}")
            audit.cell(row=r, column=19, value=f"=S{src_row}")
            audit.cell(row=r, column=20, value=f"=T{src_row}")
            audit.cell(row=r, column=21, value=f"=U{src_row}")
            usd_rows.append(r)

        usd_first = usd_start + 1
        usd_last = usd_start + len(token_rows)

        total_row = usd_last + 2
        audit.cell(row=total_row, column=3, value="Total PNL").font = sum_font
        total_pnl_cell = audit.cell(
            row=total_row,
            column=6,
            value=f"=SUM(F{usd_first}:F{usd_last})"
            f"+SUM(G{usd_first}:G{usd_last})"
            f"+SUM(H{usd_first}:H{usd_last})"
            f"+SUM(J{usd_first}:J{usd_last})",
        )
        total_pnl_cell.font = sum_font

        pnl_start = total_row + 2
        pnl_section_cell = audit.cell(row=pnl_start, column=3, value="PNL Analysis (USD)")
        pnl_section_cell.font = section_font
        pnl_section_cell.fill = section_fill
        for pc in range(1, 22):
            audit.cell(row=pnl_start, column=pc).fill = section_fill

        pnl_labels = [
            ("Opening Balance (USD)", f"=SUM(E{usd_first}:E{usd_last})"),
            ("Closing Balance (USD)", f"=SUM(Q{usd_first}:Q{usd_last})"),
            (
                "Net non-PNL flows (USD)",
                f"=SUM(K{usd_first}:K{usd_last})+SUM(L{usd_first}:L{usd_last})"
                f"+SUM(M{usd_first}:M{usd_last})+SUM(N{usd_first}:N{usd_last})"
                f"+SUM(O{usd_first}:O{usd_last})+SUM(P{usd_first}:P{usd_last})",
            ),
        ]
        for i, (label, formula) in enumerate(pnl_labels):
            audit.cell(row=pnl_start + 1 + i, column=3, value=label).font = label_font
            audit.cell(row=pnl_start + 1 + i, column=6, value=formula)

        pnl_sum_row = pnl_start + 4
        audit.cell(row=pnl_sum_row, column=3, value="Sum PNL (Pre M2M)").font = label_font
        audit.cell(row=pnl_sum_row, column=6, value=f"=F{total_row}")
        m2m_row = pnl_start + 5
        audit.cell(row=m2m_row, column=3, value="M2M (USD)").font = label_font
        audit.cell(
            row=m2m_row,
            column=6,
            value=f"=F{pnl_start+2}-F{pnl_start+1}-F{pnl_start+3}-F{pnl_sum_row}",
        )
        total_pnl_row = pnl_start + 6
        audit.cell(row=total_pnl_row, column=3, value="Total PNL (USD)").font = sum_font
        audit.cell(row=total_pnl_row, column=6, value=f"=F{pnl_sum_row}+F{m2m_row}").font = sum_font
        calc_closing_row = pnl_start + 7
        audit.cell(row=calc_closing_row, column=3, value="Calculated Closing (USD)").font = label_font
        audit.cell(
            row=calc_closing_row,
            column=6,
            value=f"=F{pnl_start+1}+F{total_pnl_row}+F{pnl_start+3}",
        )
        closing_diff_row = pnl_start + 8
        audit.cell(row=closing_diff_row, column=3, value="Closing Diff (USD)").font = label_font
        audit.cell(
            row=closing_diff_row,
            column=6,
            value=f"=F{pnl_start+2}-F{calc_closing_row}",
        )

        check_row = header_row - 1
        audit.cell(row=check_row, column=1, value="NA Check")
        audit.cell(
            row=check_row,
            column=2,
            value=f"=IF(SUMPRODUCT(--ISNA(E{data_start}:U{usd_last}))>0,\"FAIL\",\"PASS\")",
        )

        for r in usd_rows:
            for col in range(5, 19):
                audit.cell(row=r, column=col).number_format = usd_format
            audit.cell(row=r, column=20).number_format = token_format_red
            audit.cell(row=r, column=21).number_format = token_format_red
        audit.cell(row=total_row, column=6).number_format = usd_format
        for pnl_r in range(pnl_start + 1, closing_diff_row + 1):
            audit.cell(row=pnl_r, column=6).number_format = usd_format

        for r in range(data_start, data_start + len(token_rows)):
            for col in range(5, 19):
                audit.cell(row=r, column=col).number_format = token_format_red
            audit.cell(row=r, column=19).number_format = usd_format
            audit.cell(row=r, column=20).number_format = token_format_red
            audit.cell(row=r, column=21).number_format = token_format_red

        audit.column_dimensions["A"].width = 14
        audit.column_dimensions["B"].width = 12
        audit.column_dimensions["C"].width = 22
        audit.column_dimensions["D"].width = 10
        for col_idx in range(5, 22):
            audit.column_dimensions[get_column_letter(col_idx)].width = 20
        audit.freeze_panes = "E5"
        audit.sheet_properties.tabColor = "1F4E79"

    summary.to_csv(output_csv, index=False)

    cache_rows: List[Dict[str, object]] = []
    if not summary.empty:
        for _, row in summary.iterrows():
            account = row["Account "]
            token = row["Token"]
            source = "carry" if (account, token) in carry_balances else "data"
            cache_rows.append(
                {
                    "Month": month_key,
                    "Account": account,
                    "Token": token,
                    "BeginningBalance": row["Opening Balance (Token)"],
                    "EndingBalance": row["Closing Balance (Token)"],
                    "Source": source,
                }
            )
    if cache_rows:
        balance_cache = balance_cache[balance_cache["Month"] != month_key]
        balance_cache = pd.concat([balance_cache, pd.DataFrame(cache_rows)], ignore_index=True)
        save_balance_cache(balance_cache_path, balance_cache)

    print(f"[done] wrote {output_xlsx}")
    print(f"[info] wrote {output_csv}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Bitmex balance-based reconciliation")
    parser.add_argument(
        "--input-dir",
        type=Path,
        required=True,
        help="Folder containing Bitmex wallet history CSVs",
    )
    parser.add_argument("--output-xlsx", type=Path)
    parser.add_argument("--output-csv", type=Path)
    args = parser.parse_args()

    generate_outputs(args.input_dir, args.output_xlsx, args.output_csv)


if __name__ == "__main__":
    main()

