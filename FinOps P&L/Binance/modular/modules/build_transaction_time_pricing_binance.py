from __future__ import annotations

import argparse
import csv
import json
import sqlite3
import threading
import time
import shutil
from dataclasses import dataclass
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Iterable

import openpyxl
import requests


STABLECOINS_USD_EQUIV = {
    "USDT",
    "USDC",
    "FDUSD",
    "TUSD",
    "BUSD",
    "USDP",
    "DAI",
}


def _dt_utc_from_str(s: str) -> datetime:
    # "2025-06-02 15:51:40" (UTC)
    return datetime.strptime(s, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)


def _epoch_sec(dt: datetime) -> int:
    return int(dt.timestamp())


def _window_15m_start_sec(t: int) -> int:
    return (t // 900) * 900


@dataclass(frozen=True)
class Route:
    """
    How to compute USD price for an asset at time t.
    - direct_symbol: e.g., LINKUSDT (quote is USD-like)
    - hop_symbol: e.g., LINKBTC and BTCUSDT (multiply)
    """

    kind: str  # "stable", "direct", "hop"
    symbol_a: str | None = None
    symbol_b: str | None = None
    note: str | None = None


class RateLimiter:
    """
    Simple global rate limiter for QPS (requests per second) across threads.
    """

    def __init__(self, qps: float) -> None:
        self._qps = max(0.2, float(qps))
        self._lock = threading.Lock()
        self._next_allowed = 0.0

    def acquire(self) -> None:
        with self._lock:
            now = time.monotonic()
            if now < self._next_allowed:
                time.sleep(self._next_allowed - now)
            self._next_allowed = time.monotonic() + (1.0 / self._qps)


def _load_api_cfg() -> dict:
    # Keep all credential handling upstream; do not print secrets.
    p = Path(__file__).resolve().parents[1] / "config" / "api_config.json"
    return json.loads(p.read_text(encoding="utf-8"))


def _make_session(proxy: dict | None) -> requests.Session:
    s = requests.Session()
    if proxy:
        s.proxies.update(proxy)
    s.headers.update(
        {
            "User-Agent": "xbto-finops-transaction-time-pricing/1.0",
        }
    )
    return s


def _get_exchange_symbols(session: requests.Session, base_url: str) -> set[str]:
    r = session.get(f"{base_url}/api/v3/exchangeInfo", timeout=60)
    r.raise_for_status()
    data = r.json()
    out: set[str] = set()
    for s in data.get("symbols", []):
        if s.get("status") != "TRADING":
            continue
        sym = s.get("symbol")
        if sym:
            out.add(sym)
    return out


def _resolve_route(asset: str, exchange_symbols: set[str]) -> Route:
    a = asset.upper().strip()
    if a in STABLECOINS_USD_EQUIV:
        return Route(kind="stable", note="stablecoin=1.0")

    # Prefer USD-quote markets
    for q in ("USDT", "USDC", "BUSD"):
        sym = f"{a}{q}"
        if sym in exchange_symbols:
            return Route(kind="direct", symbol_a=sym, note=f"direct {sym}")

    # Hop via BTC/ETH if needed
    if f"{a}BTC" in exchange_symbols and "BTCUSDT" in exchange_symbols:
        return Route(kind="hop", symbol_a=f"{a}BTC", symbol_b="BTCUSDT", note=f"hop {a}BTC * BTCUSDT")
    if f"{a}ETH" in exchange_symbols and "ETHUSDT" in exchange_symbols:
        return Route(kind="hop", symbol_a=f"{a}ETH", symbol_b="ETHUSDT", note=f"hop {a}ETH * ETHUSDT")

    return Route(kind="direct", symbol_a=None, note="unpriced (no route found)")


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
    if year == 2026:
        base = Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2026\2026 - PNL")
    else:
        base = Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025")
    return base / month_names[month] / "Raw Files" / f"activity_transaction_records_{year}-{mm}.csv"


def _month_raw_dir(year: int, month: int) -> Path:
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
    if year == 2026:
        base = Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2026\2026 - PNL")
    else:
        base = Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025")
    return base / month_names[month] / "Raw Files"


def _iter_statement_assets(year: int, month: int, include_prev: bool = True) -> set[str]:
    """
    Collect unique assets from statement exports for the month (and optionally prior month).
    This is used to ensure we have midnight pricing for daily snapshot equity.
    """
    assets: set[str] = set()
    raw_dirs = [_month_raw_dir(year, month)]
    if include_prev and month > 1:
        raw_dirs.append(_month_raw_dir(year, month - 1))

    stmt_files = [
        "statement_spot.csv",
        "statement_funding.csv",
        "statement_um_asset.csv",
        "statement_cross_margin.csv",
    ]
    for raw_dir in raw_dirs:
        for fname in stmt_files:
            p = raw_dir / fname
            if not p.exists():
                continue
            with p.open("r", newline="", encoding="utf-8-sig") as f:
                reader = csv.DictReader(f)
                if "Asset" not in reader.fieldnames:
                    continue
                for row in reader:
                    asset = (row.get("Asset") or "").strip().upper()
                    if asset:
                        assets.add(asset)
    return assets


def _iter_tx_asset_seconds(year: int, months: Iterable[int]) -> Iterable[tuple[str, int]]:
    """
    Yield (asset, epoch_sec) from Transaction Records monthlies.
    """
    for m in months:
        p = _month_tx_file(year, m)
        if not p.exists():
            continue
        with p.open("r", newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            for row in reader:
                coin = (row.get("Coin") or "").strip().upper()
                ts = (row.get("UTC_Time") or "").strip()
                if not coin or not ts:
                    continue
                try:
                    t = _epoch_sec(_dt_utc_from_str(ts))
                except Exception:
                    continue
                yield coin, t


_DB_LOCAL = threading.local()


def _open_db_con(db_path: Path) -> sqlite3.Connection:
    # One connection per thread (avoid cross-thread SQLite usage).
    con = getattr(_DB_LOCAL, "con", None)
    if con is not None:
        return con

    con = sqlite3.connect(str(db_path), timeout=60)
    con.execute("PRAGMA journal_mode=WAL;")
    con.execute("PRAGMA synchronous=NORMAL;")
    con.execute("PRAGMA temp_store=MEMORY;")
    con.execute("PRAGMA cache_size=-200000;")  # ~200MB page cache (best-effort)
    _DB_LOCAL.con = con
    return con


def _init_db(db_path: Path) -> None:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(str(db_path), timeout=60)
    con.execute("PRAGMA journal_mode=WAL;")
    con.execute("PRAGMA synchronous=NORMAL;")
    con.execute("PRAGMA temp_store=MEMORY;")
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS symbol_prices (
          symbol TEXT NOT NULL,
          epoch_sec INTEGER NOT NULL,
          close REAL,
          PRIMARY KEY(symbol, epoch_sec)
        )
        """
    )
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS windows_done (
          symbol TEXT NOT NULL,
          window_start_sec INTEGER NOT NULL,
          PRIMARY KEY(symbol, window_start_sec)
        )
        """
    )
    con.execute("CREATE INDEX IF NOT EXISTS ix_symbol_prices_symbol ON symbol_prices(symbol)")
    con.commit()
    con.close()


def _window_done(db_path: Path, symbol: str, window_start_sec: int) -> bool:
    con = _open_db_con(db_path)
    row = con.execute(
        "SELECT 1 FROM windows_done WHERE symbol=? AND window_start_sec=? LIMIT 1",
        (symbol, window_start_sec),
    ).fetchone()
    return row is not None


def _mark_window_done(db_path: Path, symbol: str, window_start_sec: int) -> None:
    con = _open_db_con(db_path)
    con.execute(
        "INSERT OR IGNORE INTO windows_done(symbol, window_start_sec) VALUES(?,?)",
        (symbol, window_start_sec),
    )


def _upsert_symbol_prices(db_path: Path, symbol: str, rows: list[tuple[int, float | None]]) -> None:
    con = _open_db_con(db_path)
    con.executemany(
        "INSERT OR REPLACE INTO symbol_prices(symbol, epoch_sec, close) VALUES(?,?,?)",
        [(symbol, t, v) for (t, v) in rows],
    )


def _fetch_klines_1s_window(
    session: requests.Session,
    base_url: str,
    symbol: str,
    window_start_sec: int,
    limiter: RateLimiter,
) -> list[list]:
    """
    Fetch 1-second klines for a 15-minute window.
    """
    start_ms = window_start_sec * 1000
    end_ms = (window_start_sec + 899) * 1000
    limiter.acquire()
    r = session.get(
        f"{base_url}/api/v3/klines",
        params={
            "symbol": symbol,
            "interval": "1s",
            "startTime": start_ms,
            "endTime": end_ms,
            "limit": 1000,
        },
        timeout=90,
    )
    r.raise_for_status()
    return r.json()  # list of klines


def build_pricing_db(
    year: int,
    months: list[int],
    db_path: Path,
    qps: float,
    max_workers: int,
) -> None:
    api_cfg = _load_api_cfg()
    proxy = api_cfg.get("proxy") or None
    base_url = ((api_cfg.get("binance_main") or {}).get("base_url") or "https://api.binance.com").rstrip("/")
    session = _make_session(proxy=proxy)

    # Exchange symbols for route resolution
    print("[STAGE] Loading Binance exchangeInfo (symbols list)...")
    exchange_symbols = _get_exchange_symbols(session, base_url=base_url)
    print(f"[OK] Loaded exchange symbols: {len(exchange_symbols):,}")

    # Build the required asset-second set
    print("[STAGE] Scanning Transaction Records to build (asset, epoch_sec) keyset...")
    asset_seconds: set[tuple[str, int]] = set()
    scanned_rows = 0
    for coin, t in _iter_tx_asset_seconds(year, months):
        scanned_rows += 1
        asset_seconds.add((coin, t))
        if scanned_rows % 500_000 == 0:
            print(f"[PROGRESS] tx_rows_scanned={scanned_rows:,} unique_asset_seconds={len(asset_seconds):,}")
    # Add daily snapshot midnight keys (prev day + month end) for statement assets.
    print("[STAGE] Adding daily snapshot midnight keys from statements...")
    for m in months:
        assets = _iter_statement_assets(year, m, include_prev=True)
        if not assets:
            continue
        som = datetime(year, m, 1, tzinfo=timezone.utc)
        eom = (som + timedelta(days=31)).replace(day=1) - timedelta(days=1)
        prev_day = som - timedelta(days=1)
        for d in (prev_day, eom):
            t0 = _epoch_sec(d)
            # Add a 60s window at midnight so we can fall back if 00:00:00 has no trade
            for off in range(0, 60):
                t = t0 + off
                for coin in assets:
                    asset_seconds.add((coin, t))

    print(f"[OK] Built asset_seconds: {len(asset_seconds):,} unique keys from ~{scanned_rows:,} tx rows (+ midnight snapshots)")

    # Resolve routes and required symbol-second keys
    print("[STAGE] Resolving pricing routes and required symbol-time keys...")
    asset_route: dict[str, Route] = {}
    symbol_seconds: dict[str, set[int]] = {}

    for coin, t in asset_seconds:
        if coin not in asset_route:
            asset_route[coin] = _resolve_route(coin, exchange_symbols)
        route = asset_route[coin]
        if route.kind == "stable":
            continue
        if route.kind == "direct" and route.symbol_a:
            symbol_seconds.setdefault(route.symbol_a, set()).add(t)
        if route.kind == "hop" and route.symbol_a and route.symbol_b:
            symbol_seconds.setdefault(route.symbol_a, set()).add(t)
            symbol_seconds.setdefault(route.symbol_b, set()).add(t)

    # Expand symbol->windows
    print("[STAGE] Expanding required seconds into 15-minute symbol windows...")
    symbol_windows: list[tuple[str, int]] = []
    for sym, times in symbol_seconds.items():
        for t in times:
            symbol_windows.append((sym, _window_15m_start_sec(t)))
    # Dedup windows
    symbol_windows = sorted(set(symbol_windows), key=lambda x: (x[0], x[1]))
    print(f"[OK] Required windows: {len(symbol_windows):,} across symbols: {len(symbol_seconds):,}")

    _init_db(db_path)

    limiter = RateLimiter(qps=qps)

    # Precompute needed seconds per (symbol, window) to avoid O(N^2) scans inside workers.
    # This also keeps worker logic simple and deterministic.
    symbol_window_needed: dict[tuple[str, int], list[int]] = {}
    for sym, times in symbol_seconds.items():
        for t in times:
            key = (sym, _window_15m_start_sec(t))
            symbol_window_needed.setdefault(key, []).append(t)

    # Worker: fetch a window and store needed seconds
    def work(item: tuple[str, int]) -> None:
        sym, wstart = item
        if _window_done(db_path, sym, wstart):
            return

        needed = symbol_window_needed.get((sym, wstart), [])
        if not needed:
            # Should not happen (symbol_windows comes from the same keyset), but keep logic safe.
            con = _open_db_con(db_path)
            _mark_window_done(db_path, sym, wstart)
            con.commit()
            return

        try:
            klines = _fetch_klines_1s_window(session, base_url, sym, wstart, limiter)
        except Exception:
            # Mark done but store nulls for needed secs so downstream can quantify missing coverage.
            con = _open_db_con(db_path)
            _upsert_symbol_prices(db_path, sym, [(t, None) for t in sorted(needed)])
            _mark_window_done(db_path, sym, wstart)
            con.commit()
            return

        found: list[tuple[int, float | None]] = []
        # kline fields: [openTime, open, high, low, close, volume, ...]
        for k in klines:
            try:
                open_ms = int(k[0])
                close_s = float(k[4])
            except Exception:
                continue
            t_sec = open_ms // 1000
            if t_sec in needed:
                found.append((t_sec, close_s))

        # For any needed seconds not returned, store None so we have explicit gaps.
        found_map = {t: v for (t, v) in found}
        rows = [(t, found_map.get(t)) for t in sorted(needed)]

        con = _open_db_con(db_path)
        _upsert_symbol_prices(db_path, sym, rows)
        _mark_window_done(db_path, sym, wstart)
        con.commit()

    # Run in parallel
    from concurrent.futures import ThreadPoolExecutor, as_completed

    total = len(symbol_windows)
    done = 0
    started = time.time()
    print(f"[STAGE] Fetching 1-second klines (15-minute windows). total_windows={total:,} qps={qps} workers={max_workers}")
    with ThreadPoolExecutor(max_workers=max_workers) as ex:
        futs = [ex.submit(work, it) for it in symbol_windows]
        for fut in as_completed(futs):
            # IMPORTANT: propagate worker exceptions (otherwise failures get silently ignored).
            fut.result()
            done += 1
            if done % 250 == 0:
                elapsed = time.time() - started
                print(f"[PROGRESS] windows_done={done:,}/{total:,} elapsed_minutes={elapsed/60:,.1f}")


def write_final_pricing_outputs(
    year: int,
    months: list[int],
    db_path: Path,
    out_csv: Path,
    out_summary_xlsx: Path,
) -> None:
    con = sqlite3.connect(str(db_path), timeout=60)
    con.row_factory = sqlite3.Row

    # Rebuild asset-second set (streaming, then sort)
    asset_seconds: set[tuple[str, int]] = set()
    for coin, t in _iter_tx_asset_seconds(year, months):
        asset_seconds.add((coin, t))
    # Include daily snapshot midnight keys in final export as well
    for m in months:
        assets = _iter_statement_assets(year, m, include_prev=True)
        if not assets:
            continue
        som = datetime(year, m, 1, tzinfo=timezone.utc)
        eom = (som + timedelta(days=31)).replace(day=1) - timedelta(days=1)
        prev_day = som - timedelta(days=1)
        for d in (prev_day, eom):
            t = _epoch_sec(d)
            for coin in assets:
                asset_seconds.add((coin, t))

    # Use exchangeInfo to resolve routes (again; deterministic)
    api_cfg = _load_api_cfg()
    proxy = api_cfg.get("proxy") or None
    base_url = ((api_cfg.get("binance_main") or {}).get("base_url") or "https://api.binance.com").rstrip("/")
    session = _make_session(proxy=proxy)
    exchange_symbols = _get_exchange_symbols(session, base_url=base_url)

    routes = {coin: _resolve_route(coin, exchange_symbols) for (coin, _) in asset_seconds}

    def sym_price(symbol: str, t: int) -> float | None:
        row = con.execute(
            "SELECT close FROM symbol_prices WHERE symbol=? AND epoch_sec=?",
            (symbol, t),
        ).fetchone()
        if row is None:
            return None
        v = row["close"]
        return float(v) if v is not None else None

    def sym_price_with_midnight_fallback(symbol: str, t: int) -> float | None:
        v = sym_price(symbol, t)
        if v is not None:
            return v
        # If exact 00:00:00 has no trade, use the first available second in that minute.
        dt = datetime.utcfromtimestamp(t)
        if dt.hour == 0 and dt.minute == 0 and dt.second == 0:
            for off in range(1, 60):
                v = sym_price(symbol, t + off)
                if v is not None:
                    return v
        return None

    out_csv.parent.mkdir(parents=True, exist_ok=True)
    out_summary_xlsx.parent.mkdir(parents=True, exist_ok=True)

    # Write CSV (finalized consumption artifact)
    # Columns shaped similarly to Pricing_Data_BN, but with USD as quote_asset.
    with out_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(
            [
                "base_asset",
                "quote_asset",
                "rate_time",
                "rate",
                "price_source",
                "price_method",
                "route",
            ]
        )

        # Summary stats
        stats: dict[str, dict[str, int]] = {}

        for coin, t in sorted(asset_seconds, key=lambda x: (x[0], x[1])):
            route = routes[coin]
            stats.setdefault(coin, {"rows": 0, "priced": 0, "missing": 0})
            stats[coin]["rows"] += 1

            if route.kind == "stable":
                px = 1.0
                route_s = "stablecoin=1.0"
                method = "STABLECOIN_1P0"
            elif route.kind == "direct" and route.symbol_a:
                px = sym_price_with_midnight_fallback(route.symbol_a, t)
                route_s = route.symbol_a
                method = "BINANCE_SPOT_KLINES_1S_CLOSE"
            elif route.kind == "hop" and route.symbol_a and route.symbol_b:
                a = sym_price_with_midnight_fallback(route.symbol_a, t)
                b = sym_price_with_midnight_fallback(route.symbol_b, t)
                px = (a * b) if (a is not None and b is not None) else None
                route_s = f"{route.symbol_a} * {route.symbol_b}"
                method = "BINANCE_SPOT_KLINES_1S_CLOSE_HOP"
            else:
                px = None
                route_s = "NO_ROUTE"
                method = "NO_ROUTE"

            if px is None:
                stats[coin]["missing"] += 1
            else:
                stats[coin]["priced"] += 1

            dt = datetime.fromtimestamp(t, tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
            w.writerow([coin, "USD", dt, px if px is not None else "", "BINANCE_SPOT_API", method, route_s])

    # Write a compact summary XLSX (review artifact)
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Coverage_Summary"
    ws.append(["Asset", "Rows", "Priced", "Missing", "Pct Priced"])
    for coin, s in sorted(stats.items(), key=lambda kv: kv[0]):
        rows = s["rows"]
        priced = s["priced"]
        missing = s["missing"]
        pct = (priced / rows) if rows else 0.0
        ws.append([coin, rows, priced, missing, pct])
    for cell in ws[1]:
        cell.font = openpyxl.styles.Font(bold=True)
    ws.freeze_panes = "A2"
    ws.column_dimensions["A"].width = 14
    ws.column_dimensions["B"].width = 12
    ws.column_dimensions["C"].width = 12
    ws.column_dimensions["D"].width = 12
    ws.column_dimensions["E"].width = 12
    for r in range(2, ws.max_row + 1):
        ws[f"E{r}"].number_format = "0.00%"
    wb.save(str(out_summary_xlsx))
    con.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Build Binance spot transaction-time pricing (1-second klines) for 2025 activity.")
    parser.add_argument("--year", type=int, default=2025)
    parser.add_argument("--months", default="1-12", help="Month range, e.g., 1-12 or 4-6")
    parser.add_argument(
        "--db-path",
        default=str(Path(r"C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\Binance\modular\data\tx_time_pricing\binance_spot_1s_2025.sqlite")),
        help="SQLite cache DB path (resume-friendly).",
    )
    parser.add_argument("--qps", type=float, default=8.0, help="Max requests per second.")
    parser.add_argument("--max-workers", type=int, default=8, help="Thread workers for window fetching.")
    parser.add_argument(
        "--out-csv",
        default=str(
            Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\Transaction-Time-Pricing")
            / f"pricing_transaction_time_binance_spot_1s_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        ),
        help="Output CSV path (finalized pricing artifact).",
    )
    parser.add_argument(
        "--out-summary-xlsx",
        default=str(
            Path(r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\Transaction-Time-Pricing")
            / f"pricing_transaction_time_binance_spot_1s_{datetime.now().strftime('%Y%m%d_%H%M%S')}_summary.xlsx"
        ),
        help="Output XLSX path (coverage summary).",
    )
    parser.add_argument(
        "--mirror-entendre-dir",
        default=r"G:\Shared drives\Financial Ops Documents\Dans Folder\Entendre Reconciliation\Binance\Transaction-Time-Pricing",
        help="If set, also copy finalized outputs into this folder.",
    )
    parser.add_argument("--build-db-only", action="store_true", help="Only build/update the SQLite cache; do not write final outputs.")
    args = parser.parse_args()

    if "-" in args.months:
        a, b = args.months.split("-", 1)
        months = list(range(int(a), int(b) + 1))
    else:
        months = [int(args.months)]

    db_path = Path(args.db_path)
    build_pricing_db(
        year=args.year,
        months=months,
        db_path=db_path,
        qps=args.qps,
        max_workers=args.max_workers,
    )

    if args.build_db_only:
        print(f"[OK] Built pricing cache DB: {db_path}")
        return

    out_csv = Path(args.out_csv)
    out_summary = Path(args.out_summary_xlsx)
    write_final_pricing_outputs(
        year=args.year,
        months=months,
        db_path=db_path,
        out_csv=out_csv,
        out_summary_xlsx=out_summary,
    )
    print(f"[OK] Wrote pricing CSV: {out_csv}")
    print(f"[OK] Wrote summary XLSX: {out_summary}")

    if args.mirror_entendre_dir:
        mirror_dir = Path(args.mirror_entendre_dir)
        mirror_dir.mkdir(parents=True, exist_ok=True)
        mirror_csv = mirror_dir / out_csv.name
        mirror_xlsx = mirror_dir / out_summary.name
        shutil.copy2(out_csv, mirror_csv)
        shutil.copy2(out_summary, mirror_xlsx)
        print(f"[OK] Mirrored pricing CSV: {mirror_csv}")
        print(f"[OK] Mirrored summary XLSX: {mirror_xlsx}")


if __name__ == "__main__":
    main()

