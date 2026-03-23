from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlencode, urljoin, urlparse
from urllib.request import Request, urlopen


DEFAULT_BASE_URL = "https://scan.sv-1.global.canton.network.sync.global/api/scan/v0"
DEFAULT_ENDPOINT = "/round-party-totals"
DEFAULT_TIMEOUT = 30
DEFAULT_PAGE_SIZE = 500

# Common key candidates observed across paginated APIs.
LIST_KEYS = ("data", "items", "results", "roundPartyTotals", "round_party_totals")
NEXT_URL_KEYS = ("next", "nextUrl", "next_url", "nextPageUrl", "next_page_url")
NEXT_TOKEN_KEYS = ("nextPageToken", "next_page_token", "cursor", "nextCursor", "next_cursor")
PARTY_KEYS = ("party", "partyId", "party_id", "validatorParty", "validator_party", "recipientParty")
ROUND_KEYS = ("round", "roundNumber", "round_number", "roundId", "round_id")
TIME_KEYS = (
    "roundCloseTime",
    "round_close_time",
    "closedAt",
    "closed_at",
    "timestamp",
    "time",
    "createdAt",
    "created_at",
)
DEFAULT_REWARD_FIELDS = (
    "issuancePerValidatorRewardCoupon",
    "optIssuancePerValidatorFaucetCoupon",
    "validatorReward",
    "livenessReward",
    "totalReward",
)


@dataclass
class ExtractedRecord:
    party: str
    round_id: str
    timestamp_raw: str
    month: str
    rewards: dict[str, Decimal]
    reward_total: Decimal
    raw: dict[str, Any]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Pull Canton Scan API round-party-totals and aggregate validator rewards by month."
    )
    parser.add_argument(
        "--party",
        required=True,
        help="Validator party identifier (e.g. xbto-validator-1::12209...).",
    )
    parser.add_argument(
        "--base-url",
        default=DEFAULT_BASE_URL,
        help=f"Scan API base URL (default: {DEFAULT_BASE_URL})",
    )
    parser.add_argument(
        "--endpoint",
        default=DEFAULT_ENDPOINT,
        help=f"Scan endpoint path (default: {DEFAULT_ENDPOINT})",
    )
    parser.add_argument(
        "--page-size",
        type=int,
        default=DEFAULT_PAGE_SIZE,
        help=f"Page size hint passed as query params (default: {DEFAULT_PAGE_SIZE})",
    )
    parser.add_argument(
        "--start-round",
        type=int,
        default=None,
        help="Optional minimum round filter (applied client-side if no server support).",
    )
    parser.add_argument(
        "--end-round",
        type=int,
        default=None,
        help="Optional maximum round filter (applied client-side if no server support).",
    )
    parser.add_argument(
        "--max-pages",
        type=int,
        default=0,
        help="Safety limit on pages (0 = unlimited).",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=DEFAULT_TIMEOUT,
        help=f"HTTP timeout seconds (default: {DEFAULT_TIMEOUT}).",
    )
    parser.add_argument(
        "--reward-fields",
        default=",".join(DEFAULT_REWARD_FIELDS),
        help=(
            "Comma-separated reward fields to sum first. If absent in payload, script also auto-detects numeric "
            "fields containing 'reward', 'issuance', or 'coupon'."
        ),
    )
    parser.add_argument(
        "--out-dir",
        default=".",
        help="Output directory for CSV files (default: current directory).",
    )
    parser.add_argument(
        "--prefix",
        default="canton_rewards",
        help="Output file prefix (default: canton_rewards).",
    )
    parser.add_argument(
        "--insecure-http",
        action="store_true",
        help="Allow non-HTTPS base URL.",
    )
    return parser.parse_args()


def ensure_base_url(base_url: str, insecure_http: bool) -> str:
    normalized = base_url.rstrip("/")
    parsed = urlparse(normalized)
    if parsed.scheme not in ("http", "https"):
        raise ValueError(f"Unsupported URL scheme in base URL: {base_url}")
    if parsed.scheme == "http" and not insecure_http:
        raise ValueError("Refusing plain HTTP. Use --insecure-http to override.")
    return normalized


def to_decimal(value: Any) -> Decimal | None:
    if value is None:
        return None
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float, Decimal)):
        try:
            return Decimal(str(value))
        except InvalidOperation:
            return None
    if isinstance(value, str):
        raw = value.strip()
        if not raw:
            return None
        cleaned = raw.replace(",", "")
        try:
            return Decimal(cleaned)
        except InvalidOperation:
            return None
    return None


def parse_month(ts: str) -> str:
    value = (ts or "").strip()
    if not value:
        return "unknown"
    value = value.replace("Z", "+00:00")
    candidates = (value,)
    if "T" not in value and "+" not in value and " " in value:
        candidates += (value.replace(" ", "T"),)
    for item in candidates:
        try:
            dt = datetime.fromisoformat(item)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            return dt.astimezone(timezone.utc).strftime("%Y-%m")
        except ValueError:
            continue
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
        try:
            dt = datetime.strptime(value, fmt).replace(tzinfo=timezone.utc)
            return dt.strftime("%Y-%m")
        except ValueError:
            continue
    return "unknown"


def get_first(d: dict[str, Any], keys: tuple[str, ...]) -> Any:
    for key in keys:
        if key in d:
            return d[key]
    return None


def parse_page_payload(payload: Any) -> tuple[list[dict[str, Any]], str | None, str | None]:
    rows: list[dict[str, Any]] = []
    next_url: str | None = None
    next_token: str | None = None

    if isinstance(payload, list):
        rows = [x for x in payload if isinstance(x, dict)]
        return rows, None, None

    if not isinstance(payload, dict):
        return rows, None, None

    found = get_first(payload, LIST_KEYS)
    if isinstance(found, list):
        rows = [x for x in found if isinstance(x, dict)]
    elif isinstance(found, dict):
        # Some APIs wrap one level deeper.
        for key in LIST_KEYS:
            nested = found.get(key) if isinstance(found, dict) else None
            if isinstance(nested, list):
                rows = [x for x in nested if isinstance(x, dict)]
                break
    elif all(isinstance(v, dict) for v in payload.values()):
        # Fallback for map-like payloads.
        rows = [v for v in payload.values() if isinstance(v, dict)]

    candidate_next_url = get_first(payload, NEXT_URL_KEYS)
    if isinstance(candidate_next_url, str) and candidate_next_url.strip():
        next_url = candidate_next_url.strip()

    candidate_next_token = get_first(payload, NEXT_TOKEN_KEYS)
    if candidate_next_token is not None:
        next_token = str(candidate_next_token)

    return rows, next_url, next_token


def build_initial_url(base_url: str, endpoint: str, page_size: int) -> str:
    endpoint_path = endpoint if endpoint.startswith("/") else f"/{endpoint}"
    root = f"{base_url}{endpoint_path}"
    qs = urlencode({"page_size": page_size, "limit": page_size, "pageSize": page_size})
    return f"{root}?{qs}"


def inject_token(url_value: str, token: str, page_size: int) -> str:
    parsed = urlparse(url_value)
    query = parse_qs(parsed.query)
    query["cursor"] = [token]
    query.setdefault("page_size", [str(page_size)])
    query.setdefault("limit", [str(page_size)])
    query.setdefault("pageSize", [str(page_size)])
    encoded = urlencode({k: v[-1] for k, v in query.items()})
    return parsed._replace(query=encoded).geturl()


def fetch_json(url_value: str, timeout: int) -> Any:
    req = Request(url_value, headers={"Accept": "application/json", "User-Agent": "xbto-canton-rewards/1.0"})
    try:
        with urlopen(req, timeout=timeout) as resp:
            body = resp.read().decode("utf-8")
    except HTTPError as exc:
        hint = ""
        if exc.code == 403:
            hint = " (likely IP not whitelisted for this Scan environment)"
        raise RuntimeError(f"HTTP {exc.code} calling {url_value}{hint}") from exc
    except URLError as exc:
        raise RuntimeError(f"Network error calling {url_value}: {exc}") from exc
    try:
        return json.loads(body)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"Non-JSON response from {url_value}: {exc}") from exc


def detect_reward_fields(row: dict[str, Any], configured: tuple[str, ...]) -> list[str]:
    candidates: list[str] = []
    for field in configured:
        if field in row:
            candidates.append(field)
    if candidates:
        return candidates

    for key, value in row.items():
        if not isinstance(key, str):
            continue
        key_lower = key.lower()
        if not re.search(r"(reward|issuance|coupon)", key_lower):
            continue
        if to_decimal(value) is not None:
            candidates.append(key)
    return sorted(set(candidates))


def extract_record(
    row: dict[str, Any],
    target_party: str,
    configured_reward_fields: tuple[str, ...],
) -> ExtractedRecord | None:
    party = get_first(row, PARTY_KEYS)
    if party is None:
        return None
    party = str(party)
    if party != target_party:
        return None

    round_id_raw = get_first(row, ROUND_KEYS)
    round_id = str(round_id_raw) if round_id_raw is not None else ""

    timestamp_raw = ""
    ts_val = get_first(row, TIME_KEYS)
    if ts_val is not None:
        timestamp_raw = str(ts_val)
    month = parse_month(timestamp_raw)

    reward_fields = detect_reward_fields(row, configured_reward_fields)
    rewards: dict[str, Decimal] = {}
    reward_total = Decimal("0")
    for key in reward_fields:
        dec = to_decimal(row.get(key))
        if dec is None:
            continue
        rewards[key] = dec
        reward_total += dec

    return ExtractedRecord(
        party=party,
        round_id=round_id,
        timestamp_raw=timestamp_raw,
        month=month,
        rewards=rewards,
        reward_total=reward_total,
        raw=row,
    )


def in_round_range(round_id: str, start_round: int | None, end_round: int | None) -> bool:
    if start_round is None and end_round is None:
        return True
    try:
        value = int(round_id)
    except (TypeError, ValueError):
        return False
    if start_round is not None and value < start_round:
        return False
    if end_round is not None and value > end_round:
        return False
    return True


def write_monthly_csv(path: Path, monthly: dict[str, Decimal], monthly_rounds: dict[str, set[str]], monthly_rows: dict[str, int]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["month_utc", "reward_total", "row_count", "unique_round_count"])
        for month in sorted(monthly):
            writer.writerow(
                [
                    month,
                    f"{monthly[month]:f}",
                    monthly_rows.get(month, 0),
                    len(monthly_rounds.get(month, set())),
                ]
            )


def write_details_csv(path: Path, records: list[ExtractedRecord], reward_columns: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        fieldnames = ["month_utc", "round_id", "timestamp_raw", "party", "reward_total"] + reward_columns
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for rec in records:
            row = {
                "month_utc": rec.month,
                "round_id": rec.round_id,
                "timestamp_raw": rec.timestamp_raw,
                "party": rec.party,
                "reward_total": f"{rec.reward_total:f}",
            }
            for col in reward_columns:
                row[col] = f"{rec.rewards.get(col, Decimal('0')):f}"
            writer.writerow(row)


def main() -> None:
    args = parse_args()
    try:
        base_url = ensure_base_url(args.base_url, args.insecure_http)
    except ValueError as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        raise SystemExit(2) from exc

    configured_reward_fields = tuple(x.strip() for x in args.reward_fields.split(",") if x.strip())

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    monthly_path = out_dir / f"{args.prefix}_monthly.csv"
    details_path = out_dir / f"{args.prefix}_details.csv"

    url_value = build_initial_url(base_url, args.endpoint, args.page_size)
    total_pages = 0
    total_rows_seen = 0
    matched_rows = 0
    unknown_party_rows = 0
    records: list[ExtractedRecord] = []
    reward_columns_seen: set[str] = set()
    monthly: dict[str, Decimal] = defaultdict(lambda: Decimal("0"))
    monthly_rounds: dict[str, set[str]] = defaultdict(set)
    monthly_rows: dict[str, int] = defaultdict(int)

    print(f"[INFO] Base URL: {base_url}")
    print(f"[INFO] Endpoint: {args.endpoint}")
    print(f"[INFO] Party: {args.party}")
    print(f"[INFO] Writing outputs to: {out_dir.resolve()}")

    while url_value:
        total_pages += 1
        if args.max_pages and total_pages > args.max_pages:
            print(f"[WARN] Reached --max-pages={args.max_pages}, stopping early.")
            break

        print(f"[FETCH] page={total_pages} url={url_value}")
        try:
            payload = fetch_json(url_value, timeout=args.timeout)
        except RuntimeError as exc:
            print(f"[ERROR] {exc}", file=sys.stderr)
            print("[ERROR] Stopping before writing incomplete results.", file=sys.stderr)
            raise SystemExit(1) from exc
        rows, next_url, next_token = parse_page_payload(payload)
        total_rows_seen += len(rows)
        print(f"[FETCH] page={total_pages} rows={len(rows)} total_rows_seen={total_rows_seen}")

        for row in rows:
            party_value = get_first(row, PARTY_KEYS)
            if party_value is None:
                unknown_party_rows += 1
                continue

            rec = extract_record(
                row=row,
                target_party=args.party,
                configured_reward_fields=configured_reward_fields,
            )
            if rec is None:
                continue
            if not in_round_range(rec.round_id, args.start_round, args.end_round):
                continue

            matched_rows += 1
            records.append(rec)
            monthly[rec.month] += rec.reward_total
            monthly_rows[rec.month] += 1
            if rec.round_id:
                monthly_rounds[rec.month].add(rec.round_id)
            reward_columns_seen.update(rec.rewards.keys())

        if next_url:
            if next_url.startswith("http://") or next_url.startswith("https://"):
                url_value = next_url
            else:
                url_value = urljoin(f"{base_url}/", next_url.lstrip("/"))
            continue

        if next_token:
            url_value = inject_token(url_value, next_token, args.page_size)
            continue

        # If there is no explicit pagination hint, stop.
        url_value = ""

    reward_columns = sorted(reward_columns_seen)
    write_monthly_csv(monthly_path, monthly, monthly_rounds, monthly_rows)
    write_details_csv(details_path, records, reward_columns)

    grand_total = sum(monthly.values(), Decimal("0"))
    print("")
    print("[DONE] Scan complete")
    print(f"[DONE] Pages fetched: {total_pages}")
    print(f"[DONE] Rows seen: {total_rows_seen}")
    print(f"[DONE] Rows missing party field: {unknown_party_rows}")
    print(f"[DONE] Matched rows for party: {matched_rows}")
    print(f"[DONE] Reward fields used: {reward_columns if reward_columns else 'none detected'}")
    print(f"[DONE] Grand total reward: {grand_total:f}")
    print(f"[DONE] Monthly output: {monthly_path}")
    print(f"[DONE] Details output: {details_path}")
    print("")
    print("Example:")
    print(
        "python \"FinOps P&L/canton_scan_rewards.py\" "
        "--party \"xbto-validator-1::12209b9741b4de98a57f93948b5f4a2911aa13a789b822eb215ef4c4b54060b0e0d3\" "
        "--out-dir \"FinOps P&L\" --prefix \"xbto_validator_1\""
    )


if __name__ == "__main__":
    main()
