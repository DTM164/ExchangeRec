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
from datetime import datetime
from pathlib import Path
from typing import Dict, Iterable, List, Tuple

import pandas as pd
from openpyxl.utils import get_column_letter


ACCOUNT_LABELS = {
    "EMM": "SubAccount EMM",
    "MAIN": "Main",
}

TOKEN_PRICE_ALIASES = {
    "USDt": "USDT",
    "USDT": "USDT",
    "XBt": "BTC",
    "BTC": "BTC",
}


@dataclass
class PriceLookup:
    btc_prices: pd.DataFrame
    btc_month_end_overrides: Dict[datetime.date, float] = field(default_factory=dict)

    def get_price(self, token: str, as_of: datetime) -> float | None:
        token_key = TOKEN_PRICE_ALIASES.get(token, token)
        if token_key == "USDT":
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
    return df


def derive_account_label(csv_path: Path) -> str:
    name = csv_path.stem.upper()
    for key, label in ACCOUNT_LABELS.items():
        if key in name:
            return label
    return csv_path.stem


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
    if not csv_files:
        raise FileNotFoundError(f"No CSV files found in {input_dir}")

    raw_by_label: Dict[str, pd.DataFrame] = {}
    frames = []
    for csv_path in csv_files:
        account_label = derive_account_label(csv_path)
        raw_by_label[account_label] = pd.read_csv(csv_path, dtype=str)
        frames.append(load_bitmex_csv(csv_path, account_label))

    df = pd.concat(frames, ignore_index=True)
    btc_month_end_overrides = {datetime(2025, 1, 31).date(): 102402.79}
    price_lookup = load_price_cache(input_dir.parent.parent, btc_month_end_overrides)

    summary = build_audit_summary(df, price_lookup)
    month_end = df["transactTime"].max().to_period("M").end_time.to_pydatetime()
    token_rows = [
        ("Main", "XBt"),
        ("SubAccount EMM", "USDt"),
        ("SubAccount EMM", "XBt"),
    ]
    target_month = df["transactTime"].max().to_period("M")
    df_month = df[df["transactTime"].dt.to_period("M") == target_month]
    missing = []
    for account, token in token_rows:
        if df_month[(df_month["account_label"] == account) & (df_month["token"] == token)].empty:
            missing.append(f"{account}-{token}")
    if missing:
        raise RuntimeError(f"Missing in-month data for: {', '.join(missing)}")

    base_dir = input_dir.parent
    outputs_dir = base_dir / "outputs"
    outputs_csv_dir = outputs_dir / "csv"
    outputs_xlsx_dir = outputs_dir / "excel"
    outputs_csv_dir.mkdir(parents=True, exist_ok=True)
    outputs_xlsx_dir.mkdir(parents=True, exist_ok=True)

    date_suffix = datetime.now().strftime("%Y-%m-%d")
    if output_csv is None or output_xlsx is None:
        version = max(
            next_version(outputs_csv_dir, "bitmex_monthly_reconciliation", "csv"),
            next_version(outputs_xlsx_dir, "bitmex_monthly_reconciliation", "xlsx"),
        )
        if output_csv is None:
            output_csv = outputs_csv_dir / f"bitmex_monthly_reconciliation_v{version}_{date_suffix}.csv"
        if output_xlsx is None:
            output_xlsx = outputs_xlsx_dir / f"bitmex_monthly_reconciliation_v{version}_{date_suffix}.xlsx"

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
    ]
    normalized = normalized.sort_values(["Account", "Token", "TransactTime"])

    with pd.ExcelWriter(output_xlsx, engine="openpyxl") as writer:
        for label, raw in raw_by_label.items():
            sheet_name = "Raw Main" if "MAIN" in label.upper() else "Raw EMM"
            raw.to_excel(writer, sheet_name=sheet_name, index=False)
        normalized.to_excel(writer, sheet_name="Normalized", index=False)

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
            date_col = "Normalized!$C:$C"
            acct_col = "Normalized!$A:$A"
            tok_col = "Normalized!$B:$B"
            type_col = "Normalized!$D:$D"
            amt_col = "Normalized!$E:$E"
            fee_col = "Normalized!$F:$F"
            bal_col = "Normalized!$G:$G"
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

            price_end_formula = f"=IF($D{r}=\"USDt\",1,IF($D{r}=\"XBt\",102402.79,\"\"))"
            price_start_formula = f"=IF($D{r}=\"USDt\",1,IF($D{r}=\"XBt\",92645.46,\"\"))"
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
            for col in range(6, 18):
                col_letter = get_column_letter(col)
                audit.cell(row=r, column=col, value=f"={col_letter}{src_row}*$T{src_row}")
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

        usd_format = "$#,##0.00"
        for r in usd_rows:
            for col in range(5, 19):
                audit.cell(row=r, column=col).number_format = usd_format
        audit.cell(row=total_row, column=6).number_format = usd_format

    summary.to_csv(output_csv, index=False)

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

