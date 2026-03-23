"""
Binance price table builder (daily close from /api/v3/klines)
============================================================

Purpose
-------
Generate `prices.csv` for a given month folder, using Binance Spot daily klines (1d)
close price for AssetUSDT (fallback to other USD quotes when needed).

This aligns `Pricing_Data` in the Quantity Walk workbook to Binance's own pricing
convention (daily snapshot in UTC; close price for each UTC day).

Output format (must remain stable for the workbook formulas):
  Date,Asset,Price_USD,Source

Usage
-----
  python build_price_table_binance.py --month 2025-06
"""

from __future__ import annotations

import json
import io
import time
import zipfile
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Iterable

import pandas as pd
import requests


SCRIPT_DIR = Path(__file__).resolve().parent
CONFIG_PATH = SCRIPT_DIR.parent / "config" / "config.json"

with open(CONFIG_PATH, "r") as f:
    CONFIG = json.load(f)

GDRIVE_BASE = Path(CONFIG["paths"]["gdrive_base"])
STABLECOINS = set(CONFIG.get("stablecoins", []))
FRACTIONAL_TOKENS: dict[str, dict] = CONFIG.get("fractional_tokens", {})
NO_PRICE_TOKENS = set(CONFIG.get("no_price_tokens", []))

BINANCE_VISION_BASE_URL = "https://data.binance.vision"

API_CONFIG_PATH = SCRIPT_DIR.parent / "config" / "api_config.json"

# Prefer USD-like quotes first, then common alternates if needed.
QUOTE_PREFERENCE = ["USDT", "USDC", "FDUSD", "BUSD", "TUSD"]

# Local caches (avoid re-fetching across months).
LOCAL_DATA_DIR = SCRIPT_DIR.parent / "data"
PRICE_CACHE_PATH = LOCAL_DATA_DIR / "binance_price_cache.json"
SYMBOL_CACHE_PATH = LOCAL_DATA_DIR / "binance_symbol_cache.json"


def get_month_path(month_str: str) -> Path:
    year = month_str.split("-")[0]
    month_folder = datetime.strptime(month_str, "%Y-%m").strftime("%m. %B")
    if year == "2026":
        return GDRIVE_BASE.parent / "PNL 2026" / "2026 - PNL" / month_folder
    return GDRIVE_BASE / month_folder


def _utc_ms(dt: datetime) -> int:
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return int(dt.timestamp() * 1000)


def _month_dates_with_prior_eod(month_str: str) -> list[str]:
    y, m = map(int, month_str.split("-"))
    start = datetime(y, m, 1, tzinfo=timezone.utc)
    prior = start - timedelta(days=1)
    end = (start + pd.offsets.MonthEnd(1)).to_pydatetime().replace(tzinfo=timezone.utc)

    dates: list[str] = [prior.strftime("%Y-%m-%d")]
    cur = start
    while cur <= end:
        dates.append(cur.strftime("%Y-%m-%d"))
        cur += timedelta(days=1)
    return dates


def _extract_base_asset(symbol: str | None) -> str | None:
    if not symbol:
        return None
    symbol = str(symbol).upper().strip()
    for quote in QUOTE_PREFERENCE + ["BTC", "ETH", "BNB", "EUR", "TRY"]:
        if symbol.endswith(quote) and len(symbol) > len(quote):
            return symbol[: -len(quote)]
    return symbol


def _scan_month_for_assets(month_path: Path) -> set[str]:
    """
    Light scan over Raw Files CSVs to infer the set of base assets present.
    We cap reads per file to keep this fast and avoid loading huge exports.
    """
    raw_dir = month_path / "Raw Files"
    if not raw_dir.exists():
        return set()

    assets: set[str] = set()
    asset_cols = ["Asset", "Coin", "Symbol", "Asset Bought", "Asset Sold", "Commission Asset"]

    for csv_path in sorted(raw_dir.glob("*.csv")):
        try:
            df = pd.read_csv(csv_path, nrows=25_000, low_memory=False)
        except Exception:
            continue

        for col in asset_cols:
            if col not in df.columns:
                continue
            for v in df[col].dropna().unique().tolist():
                base = _extract_base_asset(str(v))
                if base and 1 <= len(base) <= 15:
                    assets.add(base)

    return assets


def _load_json(path: Path) -> dict:
    if path.exists():
        try:
            with open(path, "r") as f:
                return json.load(f)
        except Exception:
            return {}
    return {}


def _save_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        json.dump(data, f, indent=2, sort_keys=True)


@dataclass(frozen=True)
class KlineResult:
    symbol: str
    closes_by_date: dict[str, float]


def _download_bytes(url: str, timeout_s: float = 30.0) -> bytes | None:
    try:
        resp = requests.get(url, timeout=timeout_s)
        if resp.status_code != 200:
            return None
        return resp.content
    except Exception:
        return None


def _parse_klines_1d_zip(zip_bytes: bytes) -> dict[str, float] | None:
    """
    Parse Binance Vision klines ZIP bytes.
    Returns dict: { "YYYY-MM-DD": close_price }
    """
    try:
        with zipfile.ZipFile(io.BytesIO(zip_bytes), "r") as z:
            csv_names = [n for n in z.namelist() if n.lower().endswith(".csv")]
            if not csv_names:
                return None
            with z.open(csv_names[0], "r") as f:
                raw = f.read().decode("utf-8", "replace").strip()
    except Exception:
        return None

    out: dict[str, float] = {}
    if not raw:
        return out
    for line in raw.splitlines():
        parts = line.split(",")
        if len(parts) < 5:
            continue
        try:
            open_ts = int(float(parts[0]))
            close_px = float(parts[4])
            # Binance Vision klines timestamps may appear in microseconds (1e15) or milliseconds (1e12).
            # Normalize to seconds for datetime conversion.
            if open_ts > 10_000_000_000_000:  # >= ~1e13 → microseconds in practice
                ts_seconds = open_ts / 1_000_000
            else:
                ts_seconds = open_ts / 1_000
            d = datetime.fromtimestamp(ts_seconds, tz=timezone.utc).strftime("%Y-%m-%d")
            out[d] = close_px
        except Exception:
            continue
    return out


def _fetch_monthly_vision_klines(symbol: str, year_month: str) -> dict[str, float] | None:
    """
    Fetch Binance Vision monthly klines ZIP for one symbol and YYYY-MM.
    Example URL:
      https://data.binance.vision/data/spot/monthly/klines/AXLUSDT/1d/AXLUSDT-1d-2025-06.zip
    """
    url = (
        f"{BINANCE_VISION_BASE_URL}/data/spot/monthly/klines/{symbol}/1d/"
        f"{symbol}-1d-{year_month}.zip"
    )
    b = _download_bytes(url, timeout_s=8.0)
    if b is None:
        return None
    return _parse_klines_1d_zip(b)


def _load_api_session() -> tuple[requests.Session, str]:
    """Load API config and return a session with proxy + base_url."""
    cfg = json.loads(API_CONFIG_PATH.read_text(encoding="utf-8"))
    proxy = cfg.get("proxy") or None
    base_url = ((cfg.get("binance_main") or cfg.get("binance") or {}).get("base_url") or "https://api.binance.com").rstrip("/")
    s = requests.Session()
    if proxy:
        s.proxies.update(proxy)
    s.headers.update({"User-Agent": "xbto-finops-price-table/1.0"})
    return s, base_url


def _fetch_daily_klines_api(
    symbol: str,
    start_date: datetime,
    end_date: datetime,
    session: requests.Session | None = None,
    base_url: str = "https://api.binance.com",
    delay_s: float = 0.2,
) -> dict[str, float] | None:
    """
    Fetch daily (1d) klines from live Binance Spot API for a date range.
    Returns dict: { "YYYY-MM-DD": close_price } or None on failure.
    """
    if session is None:
        session, base_url = _load_api_session()

    start_ms = _utc_ms(start_date)
    end_ms = _utc_ms(end_date + timedelta(hours=23, minutes=59, seconds=59))
    closes: dict[str, float] = {}

    try:
        resp = session.get(
            f"{base_url}/api/v3/klines",
            params={
                "symbol": symbol,
                "interval": "1d",
                "startTime": start_ms,
                "endTime": end_ms,
                "limit": 1000,
            },
            timeout=30,
        )
        if resp.status_code != 200:
            return None
        data = resp.json()
        if not data:
            return None
        for k in data:
            try:
                open_ms = int(k[0])
                close_px = float(k[4])
                d = datetime.fromtimestamp(open_ms / 1000, tz=timezone.utc).strftime("%Y-%m-%d")
                closes[d] = close_px
            except Exception:
                continue
        time.sleep(delay_s)
        return closes if closes else None
    except Exception:
        return None


def _choose_symbol_for_asset(asset: str, symbol_cache: dict) -> str | None:
    cached = symbol_cache.get(asset)
    if isinstance(cached, str) and cached.strip():
        return cached.strip().upper()

    for quote in QUOTE_PREFERENCE:
        return f"{asset}{quote}"
    return None


def _resolve_asset_klines(
    asset: str,
    start_dt_utc: datetime,
    end_dt_utc: datetime,
    symbol_cache: dict,
    price_cache: dict,
    request_delay_s: float = 0.15,
    api_session: requests.Session | None = None,
    api_base_url: str = "https://api.binance.com",
) -> KlineResult | None:
    """
    Resolve a usable Binance symbol for the asset, then fetch klines once for the full range.
    Uses local caches for both symbol selection and per-day close prices.
    Falls back to live Binance Spot API when Vision archives are unavailable.
    """
    if asset in STABLECOINS:
        return None
    if asset in NO_PRICE_TOKENS:
        return None

    # If we already have cached closes for ALL days for a cached symbol, use that.
    cached_symbol = symbol_cache.get(asset)
    if isinstance(cached_symbol, str) and cached_symbol.strip():
        sym = cached_symbol.strip().upper()
        closes: dict[str, float] = {}
        all_days: list[str] = []
        cur = start_dt_utc
        while cur <= end_dt_utc:
            all_days.append(cur.strftime("%Y-%m-%d"))
            cur += timedelta(days=1)
        for d in all_days:
            key = f"{sym}|{d}"
            if key in price_cache:
                closes[d] = float(price_cache[key])
        if len(closes) == len(all_days):
            return KlineResult(symbol=sym, closes_by_date=closes)

    # Try preferred quotes in order.
    start_ym = start_dt_utc.strftime("%Y-%m")
    end_ym = end_dt_utc.strftime("%Y-%m")
    for quote in QUOTE_PREFERENCE:
        symbol = f"{asset}{quote}"
        closes: dict[str, float] = {}
        # Fetch the month-end month first to validate the symbol quickly.
        part_end = _fetch_monthly_vision_klines(symbol, end_ym)
        if part_end:
            closes.update(part_end)
        # Add the prior-month data only after symbol is confirmed.
        if closes and start_ym != end_ym:
            part_start = _fetch_monthly_vision_klines(symbol, start_ym)
            if part_start:
                closes.update(part_start)
        time.sleep(request_delay_s)

        # If Vision returned nothing, fall back to live API
        if not closes and api_session:
            api_closes = _fetch_daily_klines_api(
                symbol, start_dt_utc, end_dt_utc,
                session=api_session, base_url=api_base_url,
                delay_s=request_delay_s,
            )
            if api_closes:
                closes.update(api_closes)

        if len(closes) == 0:
            continue

        symbol_cache[asset] = symbol
        for d, px in closes.items():
            price_cache[f"{symbol}|{d}"] = float(px)
        return KlineResult(symbol=symbol, closes_by_date=closes)

    return None


def build_prices_csv(month_str: str, request_delay_s: float = 0.15) -> pd.DataFrame:
    month_path = get_month_path(month_str)
    dates = _month_dates_with_prior_eod(month_str)

    # Define fetch window as [prior_day 00:00, month_end 23:59:59.999]
    y, m = map(int, month_str.split("-"))
    month_start = datetime(y, m, 1, tzinfo=timezone.utc)
    prior_day = month_start - timedelta(days=1)
    month_end = (month_start + pd.offsets.MonthEnd(1)).to_pydatetime().replace(tzinfo=timezone.utc)
    end_dt = month_end + timedelta(hours=23, minutes=59, seconds=59)

    symbol_cache = _load_json(SYMBOL_CACHE_PATH)
    price_cache = _load_json(PRICE_CACHE_PATH)

    # Prefer deriving the asset universe from an existing prices backup (fast, stable),
    # falling back to scanning Raw Files if no prior prices exist.
    assets: set[str] = set()
    try:
        backups = sorted(
            month_path.glob("prices_prebinance_backup_*.csv"),
            key=lambda p: p.stat().st_mtime,
            reverse=True,
        )
        if backups:
            df_prev = pd.read_csv(backups[0], usecols=["Asset"])
            assets = set(str(a).upper() for a in df_prev["Asset"].dropna().unique().tolist())
    except Exception:
        assets = set()
    if not assets:
        assets = _scan_month_for_assets(month_path)
    # Include explicit stablecoins if absent in scan.
    assets.update(STABLECOINS)
    # Include fractional tokens if present.
    assets.update(FRACTIONAL_TOKENS.keys())

    # Ensure base tokens for fractional tokens are fetched.
    base_tokens_for_fractional = set()
    for t, spec in FRACTIONAL_TOKENS.items():
        base = (spec or {}).get("base")
        if base:
            base_tokens_for_fractional.add(str(base).upper())
    assets.update(base_tokens_for_fractional)

    rows: list[dict] = []

    # Fetch closes per (non-stable, non-fractional) base asset.
    fetched: dict[str, KlineResult] = {}
    non_fetch_assets = set(STABLECOINS) | set(FRACTIONAL_TOKENS.keys()) | NO_PRICE_TOKENS
    fetch_list = sorted(a for a in assets if a and a.upper() == a and a not in non_fetch_assets)

    # Initialize live API session for fallback when Vision archives are unavailable
    api_session, api_base_url = None, "https://api.binance.com"
    if API_CONFIG_PATH.exists():
        try:
            api_session, api_base_url = _load_api_session()
            print(f"  [OK] Live API session initialized (fallback for missing Vision data)")
        except Exception as e:
            print(f"  [WARN] Could not init API session: {e}")

    for i, asset in enumerate(fetch_list, start=1):
        res = _resolve_asset_klines(
            asset,
            prior_day,
            end_dt,
            symbol_cache,
            price_cache,
            request_delay_s=max(0.0, float(request_delay_s)),
            api_session=api_session,
            api_base_url=api_base_url,
        )
        if res is not None:
            fetched[asset] = res

    # Persist caches (best-effort).
    _save_json(SYMBOL_CACHE_PATH, symbol_cache)
    _save_json(PRICE_CACHE_PATH, price_cache)

    # Build rows in stable workbook order: Date, Asset, Price_USD, Source
    for asset in sorted(assets):
        asset = str(asset).upper()
        if asset in STABLECOINS:
            for d in dates:
                rows.append({"Date": d, "Asset": asset, "Price_USD": 1.0, "Source": "stablecoin"})
            continue

        if asset in NO_PRICE_TOKENS:
            for d in dates:
                rows.append({"Date": d, "Asset": asset, "Price_USD": 0.0, "Source": "no_price_token"})
            continue

        if asset in FRACTIONAL_TOKENS:
            spec = FRACTIONAL_TOKENS.get(asset, {})
            base = str(spec.get("base", "")).upper().strip()
            divisor = float(spec.get("divisor", 1) or 1)
            base_res = fetched.get(base)
            base_symbol = base_res.symbol if base_res else (symbol_cache.get(base) or "")
            for d in dates:
                px = 0.0
                if base_res and d in base_res.closes_by_date and divisor != 0:
                    px = float(base_res.closes_by_date[d]) / divisor
                rows.append(
                    {
                        "Date": d,
                        "Asset": asset,
                        "Price_USD": round(px, 8),
                        "Source": f"fractional({base}/{int(divisor)}) binance_vision_klines_1d_close:{base_symbol}" if px > 0 else "fractional_missing",
                    }
                )
            continue

        res = fetched.get(asset)
        symbol = res.symbol if res else (symbol_cache.get(asset) or "")
        for d in dates:
            px = float(res.closes_by_date.get(d, 0.0)) if res else 0.0
            rows.append(
                {
                    "Date": d,
                    "Asset": asset,
                    "Price_USD": round(px, 8),
                    "Source": f"binance_vision_klines_1d_close:{symbol}" if px > 0 and symbol else "missing_binance",
                }
            )

    df = pd.DataFrame(rows, columns=["Date", "Asset", "Price_USD", "Source"])
    return df


def write_prices_csv(month_str: str, request_delay_s: float = 0.15) -> Path:
    month_path = get_month_path(month_str)
    out_path = month_path / "prices.csv"
    if out_path.exists():
        ts = datetime.now().strftime("%Y%m%d%H%M%S")
        backup = month_path / f"prices_prebinance_backup_{ts}.csv"
        try:
            backup.write_bytes(out_path.read_bytes())
        except Exception:
            # Best-effort backup only; continue to write new prices.csv.
            pass
    df = build_prices_csv(month_str, request_delay_s=request_delay_s)
    df.to_csv(out_path, index=False)
    return out_path


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="Build prices.csv from Binance daily klines close price (UTC)")
    parser.add_argument("--month", required=True, help="Month in YYYY-MM format (e.g., 2025-06)")
    parser.add_argument("--sleep", type=float, default=0.15, help="Delay between Binance requests (seconds)")
    args = parser.parse_args()

    out = write_prices_csv(args.month, request_delay_s=float(args.sleep))
    print(f"[DONE] Wrote {out}")


if __name__ == "__main__":
    main()

