from __future__ import annotations

import argparse
import csv
import re
from dataclasses import dataclass
from datetime import datetime
import json
from pathlib import Path
from typing import Any, Iterable

import openpyxl
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter


@dataclass(frozen=True)
class SummaryRow:
    account: str
    mapping: str | None
    start_equity: float | None
    end_equity: float | None
    net_inflows: float | None
    pnl_calc: float | None
    pnl_pdf: float | None
    diff: float | None


def _coerce_float(v: Any) -> float | None:
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).strip()
    if s == "":
        return None
    # Remove currency symbols and commas
    s = s.replace("$", "").replace(",", "")
    try:
        return float(s)
    except Exception:
        return None


def _norm(s: Any) -> str:
    return re.sub(r"\s+", " ", str(s or "").strip()).lower()


def _find_header_row(ws, required_headers: list[str], search_rows: int = 350, search_cols: int = 80) -> tuple[int, dict[str, int]] | None:
    """
    Find a row where all required header labels appear (case-insensitive, normalized).
    Returns: (row_index_1based, {header_key -> col_index_1based})
    """
    req_norm = [_norm(h) for h in required_headers]

    # Use iter_rows(values_only=True) for speed; openpyxl cell-by-cell access is very slow.
    for idx, row in enumerate(
        ws.iter_rows(min_row=1, max_row=search_rows, max_col=search_cols, values_only=True),
        start=1,
    ):
        row_vals = [_norm(v) for v in row]
        if all(req in row_vals for req in req_norm):
            col_map: dict[str, int] = {}
            for req, req_raw in zip(req_norm, required_headers, strict=True):
                col_map[req_raw] = row_vals.index(req) + 1
            return idx, col_map
    return None


def _read_summary_block(
    wb_path: Path,
    preferred_sheets: list[str],
    header_labels: list[str],
    stop_on: Iterable[str] = ("total", "totals"),
) -> tuple[list[SummaryRow], str]:
    """
    Try to extract a standardized 'PDF PnL tie' summary-like table.
    Returns (rows, notes).
    """
    notes: list[str] = []
    wb = openpyxl.load_workbook(str(wb_path), read_only=True, data_only=True)

    sheet_candidates = [s for s in preferred_sheets if s in wb.sheetnames] + [s for s in wb.sheetnames if s not in preferred_sheets]
    for sheet_name in sheet_candidates:
        ws = wb[sheet_name]
        hit = _find_header_row(ws, header_labels)
        if hit is None:
            continue
        header_row, col_map = hit
        notes.append(f"Found header in sheet `{sheet_name}` at row {header_row}.")

        # Optional mapping column: if present on header row.
        mapping_col = None
        header_row_vals = next(
            ws.iter_rows(min_row=header_row, max_row=header_row, max_col=120, values_only=True)
        )
        for c, v in enumerate(header_row_vals, start=1):
            if _norm(v) == "mapping":
                mapping_col = c
                break

        rows: list[SummaryRow] = []
        blank_streak = 0
        for r, row in enumerate(
            ws.iter_rows(min_row=header_row + 1, max_row=header_row + 500, max_col=120, values_only=True),
            start=header_row + 1,
        ):
            # row is a tuple of values (1-based columns)
            def _v(col_1based: int) -> Any:
                return row[col_1based - 1] if 0 <= col_1based - 1 < len(row) else None

            account_s = str(_v(col_map["Account"]) or "").strip()
            if account_s == "":
                blank_streak += 1
                if blank_streak >= 2:
                    break
                continue
            blank_streak = 0

            if _norm(account_s) in stop_on:
                break

            mapping = _v(mapping_col) if mapping_col else None
            rows.append(
                SummaryRow(
                    account=account_s,
                    mapping=str(mapping).strip() if mapping is not None and str(mapping).strip() != "" else None,
                    start_equity=_coerce_float(_v(col_map["Start equity"])),
                    end_equity=_coerce_float(_v(col_map["End equity"])),
                    net_inflows=_coerce_float(_v(col_map["Net inflows"])),
                    pnl_calc=_coerce_float(_v(col_map["PnL calc"])),
                    pnl_pdf=_coerce_float(_v(col_map["PnL (PDF)"])),
                    diff=_coerce_float(_v(col_map["Diff"])),
                )
            )
        if rows:
            return rows, "\n".join(notes)
    return [], "No matching summary block found. Checked sheets: " + ", ".join(wb.sheetnames)


def _load_entendre_csv(path: Path) -> tuple[list[dict[str, str]], list[str]]:
    if not path.exists():
        return [], [f"Entendre CSV not found: {path}"]
    with path.open("r", newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        rows = [r for r in reader]
    return rows, [f"Loaded Entendre CSV: {path} ({len(rows):,} rows)"]


def _fmt_money(x: float | None) -> str:
    if x is None:
        return ""
    return f"{x:,.2f}"


def _money_format() -> str:
    # Excel currency-like format, without forcing a symbol.
    return '#,##0.00;[Red]-#,##0.00;""'


def _sheet_title(ws, title: str, subtitle: str | None = None) -> int:
    """
    Write a title block at the top of a sheet.
    Returns the next row index to continue writing (1-based).
    """
    ws["A1"] = title
    ws["A1"].font = Font(bold=True, size=16)
    ws["A1"].alignment = Alignment(vertical="center")

    if subtitle:
        ws["A2"] = subtitle
        ws["A2"].font = Font(italic=True, size=11, color="404040")
        ws["A2"].alignment = Alignment(wrap_text=True)
        return 4
    return 3


def _write_kv(ws, start_row: int, items: list[tuple[str, str]]) -> int:
    r = start_row
    for k, v in items:
        ws[f"A{r}"] = k
        ws[f"A{r}"].font = Font(bold=True)
        ws[f"B{r}"] = v
        ws[f"B{r}"].alignment = Alignment(wrap_text=True)
        r += 1
    return r


def _style_header_row(ws, row: int, ncols: int) -> None:
    fill = PatternFill("solid", fgColor="1F4E79")  # dark blue
    font = Font(bold=True, color="FFFFFF")
    for c in range(1, ncols + 1):
        cell = ws.cell(row=row, column=c)
        cell.fill = fill
        cell.font = font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.row_dimensions[row].height = 24


def _autosize_cols(ws, min_col: int, max_col: int, max_width: int = 65) -> None:
    widths: dict[int, int] = {}
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row, min_col=min_col, max_col=max_col, values_only=True):
        for idx, v in enumerate(row, start=min_col):
            if v is None:
                continue
            s = str(v)
            widths[idx] = max(widths.get(idx, 8), min(len(s) + 2, max_width))
    for c, w in widths.items():
        ws.column_dimensions[get_column_letter(c)].width = w


def _add_delta_conditional_formatting(ws, first_data_row: int, last_data_row: int, delta_col: int, abs_threshold: float) -> None:
    """
    Highlight delta cells where ABS(delta) exceeds threshold.
    """
    col_letter = get_column_letter(delta_col)
    rng = f"{col_letter}{first_data_row}:{col_letter}{last_data_row}"
    formula = f"=ABS({col_letter}{first_data_row})>{abs_threshold}"
    ws.conditional_formatting.add(
        rng,
        FormulaRule(
            formula=[formula],
            fill=PatternFill("solid", fgColor="FFF2CC"),  # light yellow
            stopIfTrue=False,
        ),
    )


def _write_excel_report(
    out_path: Path,
    qw_path: Path,
    entendre_xlsx: Path,
    qw_rows: list[SummaryRow],
    entendre_rows: list[SummaryRow],
    entendre_csv_rows: list[dict[str, str]],
    uid_to_name: dict[str, str],
    notes: list[str],
) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)

    def _key(a: str) -> str:
        return re.sub(r"\s+", " ", a.strip()).lower()

    qw_map = {_key(r.account): r for r in qw_rows}
    en_map = {_key(r.account): r for r in entendre_rows}
    all_accounts = sorted(set(qw_map.keys()) | set(en_map.keys()))

    csv_note = ""
    if not entendre_rows and entendre_csv_rows:
        csv_note = "Your workbook summary table was not found; this comparison uses your June CSV-derived account aggregates."

    def _delta(x: float | None, y: float | None) -> float | None:
        if x is None or y is None:
            return None
        return x - y

    wb = openpyxl.Workbook()
    wb.remove(wb.active)

    # ----------------------------
    # Summary
    # ----------------------------
    ws = wb.create_sheet("Summary")
    r = _sheet_title(
        ws,
        "June 2025 — Quantity Walk vs Your Audit (Entendre) — Comparison",
        subtitle=(
            "This report highlights the highest-signal differences between XBTO’s Quantity Walk and your recreation. "
            "Where your workbook summary table was not directly extractable, your CSV export was used as the closest proxy."
        ),
    )

    kv = [
        ("Generated", datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
        ("XBTO Quantity Walk file", str(qw_path)),
        ("Your audit file", str(entendre_xlsx)),
    ]
    if csv_note:
        kv.append(("Important note", csv_note))
    r = _write_kv(ws, r, kv) + 1

    pnl_deltas: list[tuple[str, float]] = []
    inflow_deltas: list[tuple[str, float]] = []

    for a in all_accounts:
        qw = qw_map.get(a)
        en = en_map.get(a)
        acct_label = (qw.account if qw else (en.account if en else a)).strip()
        d_pnl = _delta(qw.pnl_calc if qw else None, en.pnl_calc if en else None)
        d_in = _delta(qw.net_inflows if qw else None, en.net_inflows if en else None)
        if d_pnl is not None:
            pnl_deltas.append((acct_label, d_pnl))
        if d_in is not None:
            inflow_deltas.append((acct_label, d_in))

    ws[f"A{r}"] = "High-signal findings (what you should triage first)"
    ws[f"A{r}"].font = Font(bold=True, size=12)
    r += 1

    ws[f"A{r}"] = "Largest Δ PnL calc (QW − you)"
    ws[f"A{r}"].font = Font(bold=True)
    r += 1
    for acct, d in sorted(pnl_deltas, key=lambda x: abs(x[1]), reverse=True)[:8]:
        ws[f"A{r}"] = acct
        ws[f"B{r}"] = d
        ws[f"B{r}"].number_format = _money_format()
        r += 1
    r += 1

    ws[f"A{r}"] = "Largest Δ Net inflows (QW − you)"
    ws[f"A{r}"].font = Font(bold=True)
    r += 1
    for acct, d in sorted(inflow_deltas, key=lambda x: abs(x[1]), reverse=True)[:8]:
        ws[f"A{r}"] = acct
        ws[f"B{r}"] = d
        ws[f"B{r}"].number_format = _money_format()
        r += 1
    r += 1

    ws[f"A{r}"] = "Action items for you"
    ws[f"A{r}"].font = Font(bold=True, size=12)
    r += 1
    action_items = [
        "Reconcile any accounts where your CSV shows “missing beginning balance” and/or “missing ending balance” — those will distort Start/End equity and therefore PnL.",
        "Confirm your Net inflow composition matches Binance’s definition (deposits, withdrawals, and internal transfers excluded from PnL).",
        "If you’re using hourly pricing, expect USD deltas vs daily close; isolate whether differences are valuation-only or quantity/flow differences.",
        "If you are not using Transaction Records for Futures/Cross Margin internal transfers, you will miss flows that Binance includes in Net inflows.",
    ]
    for item in action_items:
        ws[f"A{r}"] = f"• {item}"
        ws[f"A{r}"].alignment = Alignment(wrap_text=True)
        r += 1

    r += 1
    ws[f"A{r}"] = "Interpretation guide (common root causes)"
    ws[f"A{r}"].font = Font(bold=True, size=12)
    r += 1
    guide = [
        "Pricing granularity: you appear to be using hourly pricing; Quantity Walk uses daily close (plus intraday BN prices only where provided). This primarily moves USD valuations.",
        "Wallet balance definition: if you used Margin Balance for UM Futures (including Unrealized PnL), your Start/End equity will differ vs Wallet Balance (excluding Unrealized PnL).",
        "Export completeness: if you did not include Transaction Records, you can miss Futures/Cross Margin internal transfers that Binance includes in Net inflows.",
    ]
    for g in guide:
        ws[f"A{r}"] = f"• {g}"
        ws[f"A{r}"].alignment = Alignment(wrap_text=True)
        r += 1

    ws.freeze_panes = "A5"
    ws.column_dimensions["A"].width = 55
    ws.column_dimensions["B"].width = 22

    # ----------------------------
    # Account Comparison
    # ----------------------------
    ws = wb.create_sheet("Account Comparison")
    r = _sheet_title(ws, "Account Comparison", subtitle="All amounts are USD. Deltas are computed as (QW − you).")

    headers = [
        "Account",
        "Mapping",
        "QW Start equity",
        "Your Start equity",
        "Δ Start",
        "QW End equity",
        "Your End equity",
        "Δ End",
        "QW Net inflows",
        "Your Net inflows",
        "Δ Net inflows",
        "QW PnL calc",
        "Your PnL calc",
        "Δ PnL calc",
    ]
    for c, h in enumerate(headers, start=1):
        ws.cell(row=r, column=c, value=h)
    _style_header_row(ws, r, len(headers))
    r += 1
    first_data_row = r

    for a in all_accounts:
        qw = qw_map.get(a)
        en = en_map.get(a)
        acct_label = (qw.account if qw else (en.account if en else a)).strip()
        mapping = (qw.mapping if qw and qw.mapping else (en.mapping if en else None)) or ""

        start_qw = qw.start_equity if qw else None
        start_en = en.start_equity if en else None
        end_qw = qw.end_equity if qw else None
        end_en = en.end_equity if en else None
        in_qw = qw.net_inflows if qw else None
        in_en = en.net_inflows if en else None
        pnl_qw = qw.pnl_calc if qw else None
        pnl_en = en.pnl_calc if en else None

        row_vals: list[Any] = [
            acct_label,
            mapping,
            start_qw,
            start_en,
            _delta(start_qw, start_en),
            end_qw,
            end_en,
            _delta(end_qw, end_en),
            in_qw,
            in_en,
            _delta(in_qw, in_en),
            pnl_qw,
            pnl_en,
            _delta(pnl_qw, pnl_en),
        ]
        for c, v in enumerate(row_vals, start=1):
            ws.cell(row=r, column=c, value=v)
        r += 1

    last_data_row = r - 1
    ws.auto_filter.ref = f"A{first_data_row-1}:{get_column_letter(len(headers))}{last_data_row}"
    ws.freeze_panes = f"A{first_data_row}"

    # Number formats
    for rr in range(first_data_row, last_data_row + 1):
        for c in range(3, len(headers) + 1):
            cell = ws.cell(row=rr, column=c)
            if isinstance(cell.value, (int, float)) or cell.value is None:
                cell.number_format = _money_format()

    # Conditional formatting on delta columns
    abs_threshold = 1_000.0
    for delta_col in (5, 8, 11, 14):
        _add_delta_conditional_formatting(ws, first_data_row, last_data_row, delta_col=delta_col, abs_threshold=abs_threshold)

    _autosize_cols(ws, 1, len(headers))

    # ----------------------------
    # Diagnostics
    # ----------------------------
    ws = wb.create_sheet("Diagnostics")
    r = _sheet_title(
        ws,
        "Diagnostics (focused on data completeness signals from your CSV)",
        subtitle=(
            "This sheet helps you quickly identify where your inputs are incomplete (e.g., missing beginning/ending balances) "
            "and which tokens drive the largest Spot flow amounts."
        ),
    )

    if entendre_csv_rows:
        sample_keys = list(entendre_csv_rows[0].keys())

        def _find_key(target: str) -> str | None:
            target_n = _norm(target)
            for k in sample_keys:
                k_n = _norm(k)
                tail = k_n.split("|")[-1].strip()
                if tail == target_n or k_n == target_n:
                    return k
            return None

        notes_key = _find_key("Notes") or "Notes"
        uid_key = _find_key("Account ID") or "Account ID"
        token_key = _find_key("Token") or "Token"

        dep = "SPOT (USD) | Deposits"
        wd = "SPOT (USD) | Withdrawals"
        univ = "SPOT (USD) | Universal Transfers"
        sub = "SPOT (USD) | Sub-Account Transfers"

        flags: dict[str, dict[str, int]] = {}
        top_flows: dict[str, list[tuple[str, float, str]]] = {}

        for rr in entendre_csv_rows:
            uid = str(rr.get(uid_key, "")).strip()
            if not uid:
                continue
            acct = uid_to_name.get(uid, uid)
            flags.setdefault(acct, {"missing_begin": 0, "missing_end": 0, "missing_any": 0, "rows": 0})
            flags[acct]["rows"] += 1

            n = str(rr.get(notes_key, "") or "")
            n_l = n.lower()
            if "missing beginning" in n_l:
                flags[acct]["missing_begin"] += 1
                flags[acct]["missing_any"] += 1
            if "missing ending" in n_l:
                flags[acct]["missing_end"] += 1
                flags[acct]["missing_any"] += 1

            tok = str(rr.get(token_key, "") or "").strip()
            flow = (
                _parse_money_str(rr.get(dep))
                - _parse_money_str(rr.get(wd))
                + _parse_money_str(rr.get(univ))
                + _parse_money_str(rr.get(sub))
            )
            if abs(flow) > 1e-6:
                top_flows.setdefault(acct, []).append((tok, flow, n.strip()))

        ws[f"A{r}"] = "Missing balance flags (from your CSV Notes column)"
        ws[f"A{r}"].font = Font(bold=True, size=12)
        r += 1

        hdr = ["Account", "Rows", "Missing begin", "Missing end", "Any missing"]
        for c, h in enumerate(hdr, start=1):
            ws.cell(row=r, column=c, value=h)
        _style_header_row(ws, r, len(hdr))
        r += 1
        start_table = r

        for acct, f in sorted(flags.items(), key=lambda kv: kv[1]["missing_any"], reverse=True):
            ws.cell(row=r, column=1, value=acct)
            ws.cell(row=r, column=2, value=f["rows"])
            ws.cell(row=r, column=3, value=f["missing_begin"])
            ws.cell(row=r, column=4, value=f["missing_end"])
            ws.cell(row=r, column=5, value=f["missing_any"])
            r += 1

        end_table = r - 1
        ws.auto_filter.ref = f"A{start_table-1}:E{end_table}"
        ws.freeze_panes = f"A{start_table}"
        _autosize_cols(ws, 1, 5)

        r += 2
        ws[f"A{r}"] = "Top Spot flow drivers (accounts with missing balances)"
        ws[f"A{r}"].font = Font(bold=True, size=12)
        r += 1

        hdr2 = ["Account", "Token", "Spot flow (USD)", "Notes snippet"]
        for c, h in enumerate(hdr2, start=1):
            ws.cell(row=r, column=c, value=h)
        _style_header_row(ws, r, len(hdr2))
        r += 1

        worst = [a for a, f in sorted(flags.items(), key=lambda kv: kv[1]["missing_any"], reverse=True)[:6] if f["missing_any"] > 0]
        for acct in worst:
            flows = sorted(top_flows.get(acct, []), key=lambda x: abs(x[1]), reverse=True)[:10]
            for tok, amt, note in flows:
                ws.cell(row=r, column=1, value=acct)
                ws.cell(row=r, column=2, value=tok)
                ws.cell(row=r, column=3, value=amt).number_format = _money_format()
                note_snip = (note[:180] + "…") if len(note) > 180 else note
                ws.cell(row=r, column=4, value=note_snip)
                ws.cell(row=r, column=4).alignment = Alignment(wrap_text=True)
                r += 1
        _autosize_cols(ws, 1, 4)
        ws.column_dimensions["D"].width = 65
    else:
        ws[f"A{r}"] = "No CSV was loaded, so Diagnostics could not be computed."
        ws[f"A{r}"].font = Font(bold=True, color="9C0006")

    # ----------------------------
    # Notes
    # ----------------------------
    ws = wb.create_sheet("Notes")
    r = _sheet_title(ws, "Notes (extraction + methodology)")
    ws[f"A{r}"] = "Extraction notes"
    ws[f"A{r}"].font = Font(bold=True, size=12)
    r += 1
    for n in notes:
        ws[f"A{r}"] = f"• {n}"
        ws[f"A{r}"].alignment = Alignment(wrap_text=True)
        r += 1

    r += 2
    ws[f"A{r}"] = "Reminder: what this report is (and is not)"
    ws[f"A{r}"].font = Font(bold=True, size=12)
    r += 1
    ws[f"A{r}"] = (
        "• This is an account-level reconciliation view (Start equity, End equity, Net inflows, PnL calc). "
        "It’s designed to pinpoint where your recreation diverges, not to re-compute every underlying transaction."
    )
    ws[f"A{r}"].alignment = Alignment(wrap_text=True)

    ws.column_dimensions["A"].width = 95
    ws.freeze_panes = "A5"

    wb.save(str(out_path))


def _write_report(
    out_path: Path,
    qw_path: Path,
    entendre_xlsx: Path,
    qw_rows: list[SummaryRow],
    entendre_rows: list[SummaryRow],
    entendre_csv_rows: list[dict[str, str]],
    uid_to_name: dict[str, str],
    notes: list[str],
) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)

    def _key(a: str) -> str:
        return re.sub(r"\s+", " ", a.strip()).lower()

    qw_map = {_key(r.account): r for r in qw_rows}
    en_map = {_key(r.account): r for r in entendre_rows}

    all_accounts = sorted(set(qw_map.keys()) | set(en_map.keys()))

    csv_note = ""
    if not entendre_rows and entendre_csv_rows:
        csv_note = "Entendre workbook summary table not found; comparison uses Entendre CSV-derived account aggregates."

    lines: list[str] = []
    lines.append("# ⬥ June 2025 — Quantity Walk vs Entendre Audit Comparison")
    lines.append("")
    lines.append(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("")
    lines.append("## Summary")
    lines.append("")
    lines.append(f"- **XBTO Quantity Walk file:** `{qw_path}`")
    lines.append(f"- **Entendre audit file:** `{entendre_xlsx}`")
    if csv_note:
        lines.append(f"- **Note:** {csv_note}")
    lines.append("")
    lines.append("## Extraction notes")
    lines.append("")
    for n in notes:
        lines.append(f"- {n}")
    lines.append("")

    if not qw_rows:
        lines.append("## Blocking issue")
        lines.append("")
        lines.append("Could not extract a comparable summary table from the Quantity Walk workbook (missing cached values or unexpected layout).")
        out_path.write_text("\n".join(lines), encoding="utf-8")
        return

    # Core comparison table (Account-level)
    lines.append("## Account-level comparison (Start/End equity, Net inflows, PnL)")
    lines.append("")
    lines.append("| Account | QW Start | Entendre Start | Δ Start | QW End | Entendre End | Δ End | QW Net inflows | Entendre Net inflows | Δ Net inflows | QW PnL calc | Entendre PnL calc | Δ PnL |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")

    # Track largest deltas for summary callouts
    deltas: list[tuple[str, str, float]] = []

    for a in all_accounts:
        qw = qw_map.get(a)
        en = en_map.get(a)
        acct_label = (qw.account if qw else (en.account if en else a)).strip()

        def d(x: float | None, y: float | None) -> float | None:
            if x is None or y is None:
                return None
            return x - y

        start_d = d(qw.start_equity if qw else None, en.start_equity if en else None)
        end_d = d(qw.end_equity if qw else None, en.end_equity if en else None)
        inflow_d = d(qw.net_inflows if qw else None, en.net_inflows if en else None)
        pnl_d = d(qw.pnl_calc if qw else None, en.pnl_calc if en else None)

        if start_d is not None:
            deltas.append(("Start equity", acct_label, abs(start_d)))
        if end_d is not None:
            deltas.append(("End equity", acct_label, abs(end_d)))
        if inflow_d is not None:
            deltas.append(("Net inflows", acct_label, abs(inflow_d)))
        if pnl_d is not None:
            deltas.append(("PnL calc", acct_label, abs(pnl_d)))

        lines.append(
            "| "
            + " | ".join(
                [
                    acct_label,
                    _fmt_money(qw.start_equity if qw else None),
                    _fmt_money(en.start_equity if en else None),
                    _fmt_money(start_d),
                    _fmt_money(qw.end_equity if qw else None),
                    _fmt_money(en.end_equity if en else None),
                    _fmt_money(end_d),
                    _fmt_money(qw.net_inflows if qw else None),
                    _fmt_money(en.net_inflows if en else None),
                    _fmt_money(inflow_d),
                    _fmt_money(qw.pnl_calc if qw else None),
                    _fmt_money(en.pnl_calc if en else None),
                    _fmt_money(pnl_d),
                ]
            )
            + " |"
        )

    lines.append("")
    lines.append("## Largest deltas (quick triage)")
    lines.append("")
    for metric, acct, amt in sorted(deltas, key=lambda x: x[2], reverse=True)[:15]:
        lines.append(f"- **{metric}**: `{acct}` — {amt:,.2f}")
    lines.append("")

    lines.append("## Interpretation guide (what typically explains differences)")
    lines.append("")
    lines.append("- **Pricing granularity**: Entendre uses hourly pricing vs Quantity Walk daily close (and intraday BN pricing only where provided). This mainly affects USD valuation-based fields.")
    lines.append("- **Wallet balance definition**: Futures “wallet balance” vs “margin balance” treatment (unrealized PnL exclusion) can drive meaningful differences if one side uses margin balance.")
    lines.append("- **Net inflow definition**: Binance excludes deposits/withdrawals/transfers from PnL, but treatment of fees, distributions, and certain internal wallet moves can differ across exports.")
    lines.append("- **Export completeness**: Some futures sub-account internal transfers can be missing from standard transfer exports; Transaction Records is required for completeness.")
    lines.append("")

    # Diagnostics from Entendre CSV (if present)
    if entendre_csv_rows:
        lines.append("## Entendre CSV diagnostics (data-quality flags)")
        lines.append("")
        lines.append("This section uses Entendre’s June CSV to highlight where their inputs appear incomplete (e.g., missing beginning/ending balances).")
        lines.append("")

        # Identify column keys robustly (headers can include odd spacing)
        sample_keys = list(entendre_csv_rows[0].keys())

        def _find_key(target: str) -> str | None:
            target_n = _norm(target)
            for k in sample_keys:
                k_n = _norm(k)
                # Allow grouped headers like "FUTURES (USD) | Notes"
                tail = k_n.split("|")[-1].strip()
                if tail == target_n or k_n == target_n:
                    return k
            return None

        notes_key = _find_key("Notes") or "Notes"
        uid_key = _find_key("Account ID") or "Account ID"
        token_key = _find_key("Token") or "Token"

        # USD flow columns (Spot)
        dep = "SPOT (USD) | Deposits"
        wd = "SPOT (USD) | Withdrawals"
        univ = "SPOT (USD) | Universal Transfers"
        sub = "SPOT (USD) | Sub-Account Transfers"

        # Collect per-account flags and top flow drivers
        flags: dict[str, dict[str, int]] = {}
        top_flows: dict[str, list[tuple[str, float, str]]] = {}

        for r in entendre_csv_rows:
            uid = str(r.get(uid_key, "")).strip()
            if not uid:
                continue
            acct = uid_to_name.get(uid, uid)
            flags.setdefault(acct, {"missing_begin": 0, "missing_end": 0, "missing_any": 0, "rows": 0})
            flags[acct]["rows"] += 1

            n = str(r.get(notes_key, "") or "")
            n_l = n.lower()
            if "missing beginning" in n_l:
                flags[acct]["missing_begin"] += 1
                flags[acct]["missing_any"] += 1
            if "missing ending" in n_l:
                flags[acct]["missing_end"] += 1
                flags[acct]["missing_any"] += 1

            # Top flow drivers: consider Spot flow columns (USD)
            tok = str(r.get(token_key, "") or "").strip()
            flow = (
                _parse_money_str(r.get(dep))
                - _parse_money_str(r.get(wd))
                + _parse_money_str(r.get(univ))
                + _parse_money_str(r.get(sub))
            )
            if abs(flow) > 1e-6:
                top_flows.setdefault(acct, []).append((tok, flow, n.strip()))

        lines.append("| Account | Rows | Missing begin | Missing end | Any missing |")
        lines.append("|---|---:|---:|---:|---:|")
        for acct, f in sorted(flags.items(), key=lambda kv: kv[1]["missing_any"], reverse=True):
            lines.append(f"| {acct} | {f['rows']:,} | {f['missing_begin']:,} | {f['missing_end']:,} | {f['missing_any']:,} |")
        lines.append("")

        # Highlight the worst accounts with top flow drivers
        worst = [a for a, f in sorted(flags.items(), key=lambda kv: kv[1]["missing_any"], reverse=True)[:6] if f["missing_any"] > 0]
        if worst:
            lines.append("### Top Spot flow drivers (for accounts with missing balances)")
            lines.append("")
            for acct in worst:
                flows = sorted(top_flows.get(acct, []), key=lambda x: abs(x[1]), reverse=True)[:8]
                if not flows:
                    continue
                lines.append(f"**{acct}**")
                for tok, amt, note in flows:
                    note_snip = (note[:120] + "…") if len(note) > 120 else note
                    extra = f" — _{note_snip}_" if note_snip else ""
                    lines.append(f"- {tok}: {amt:,.2f}{extra}")
                lines.append("")

    out_path.write_text("\n".join(lines), encoding="utf-8")


def _read_two_header_csv(path: Path) -> tuple[list[dict[str, str]], list[str]]:
    """
    Entendre month CSVs have two header rows:
    - Row 1: section/group headers (e.g., 'SPOT (USD)')
    - Row 2: column headers
    We combine them to create stable column names like: 'SPOT (USD) | Beginning Balance'
    """
    if not path.exists():
        return [], [f"Entendre CSV not found: {path}"]

    with path.open("r", newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        try:
            h1 = next(reader)
            h2 = next(reader)
        except StopIteration:
            return [], [f"Entendre CSV is empty: {path}"]

        # Combine headers
        combined: list[str] = []
        current_group = ""
        # Use zip_longest so we don't silently drop trailing columns (e.g., Notes).
        from itertools import zip_longest

        for g, c in zip_longest(h1, h2, fillvalue=""):
            g = (g or "").strip()
            c = (c or "").strip()
            if g:
                current_group = g
            if current_group and c:
                combined.append(f"{current_group} | {c}")
            else:
                combined.append(c or current_group or "")

        rows: list[dict[str, str]] = []
        for row in reader:
            if not row or all((x or "").strip() == "" for x in row):
                continue
            # Pad row length
            if len(row) < len(combined):
                row = list(row) + [""] * (len(combined) - len(row))
            rows.append({combined[i]: (row[i] if i < len(row) else "") for i in range(len(combined))})

    return rows, [f"Loaded Entendre CSV (two-header): {path} ({len(rows):,} rows)"]


def _parse_money_str(s: str | None) -> float:
    if s is None:
        return 0.0
    t = str(s).strip()
    if t == "":
        return 0.0
    t = t.replace("$", "").replace(",", "")
    try:
        return float(t)
    except Exception:
        return 0.0


def _aggregate_entendre_csv_to_summary(
    rows: list[dict[str, str]],
    uid_to_name: dict[str, str],
) -> list[SummaryRow]:
    """
    Derive account-level Start/End equity, Net inflows, and PnL calc from Entendre token-level CSV.
    This mirrors the Binance PnL identity (end - start - net inflow), but uses Entendre's own
    activity categorization and pricing (often hourly).
    """
    # Column names from the two-header file
    col_account_id = "Account ID"
    col_category = "Category"

    # SPOT (USD)
    s_begin = "SPOT (USD) | Beginning Balance"
    s_end = "SPOT (USD) | Ending Balance"
    s_dep = "SPOT (USD) | Deposits"
    s_wd = "SPOT (USD) | Withdrawals"
    s_univ = "SPOT (USD) | Universal Transfers"
    s_sub = "SPOT (USD) | Sub-Account Transfers"
    s_loans = "SPOT (USD) | Margin Loans"
    s_repays = "SPOT (USD) | Margin Repayments"

    # FUTURES (USD)
    f_begin = "FUTURES (USD) | Beginning Balance"
    f_end = "FUTURES (USD) | Ending Balance"
    f_transfers = "FUTURES (USD) | Transfers"
    f_sub = "FUTURES (USD) | Sub-Account Transfers"

    agg: dict[str, dict[str, float]] = {}
    meta: dict[str, dict[str, str]] = {}

    for r in rows:
        uid = str(r.get(col_account_id, "")).strip()
        if uid == "":
            continue
        key = uid
        if key not in agg:
            agg[key] = {
                "spot_start": 0.0,
                "spot_end": 0.0,
                "spot_net_inflow": 0.0,
                "fut_start": 0.0,
                "fut_end": 0.0,
                "fut_net_inflow": 0.0,
            }
            meta[key] = {
                "category": str(r.get(col_category, "")).strip(),
            }

        agg[key]["spot_start"] += _parse_money_str(r.get(s_begin))
        agg[key]["spot_end"] += _parse_money_str(r.get(s_end))
        # Net inflows for Spot: deposits - withdrawals + transfers; include loans/repays as flows (best-effort)
        agg[key]["spot_net_inflow"] += (
            _parse_money_str(r.get(s_dep))
            - _parse_money_str(r.get(s_wd))
            + _parse_money_str(r.get(s_univ))
            + _parse_money_str(r.get(s_sub))
            + _parse_money_str(r.get(s_loans))
            - _parse_money_str(r.get(s_repays))
        )

        agg[key]["fut_start"] += _parse_money_str(r.get(f_begin))
        agg[key]["fut_end"] += _parse_money_str(r.get(f_end))
        # Net inflows for Futures: transfers + sub-account transfers (best-effort)
        agg[key]["fut_net_inflow"] += _parse_money_str(r.get(f_transfers)) + _parse_money_str(r.get(f_sub))

    out: list[SummaryRow] = []
    for uid, a in agg.items():
        account_name = uid_to_name.get(uid, uid)
        start = a["spot_start"] + a["fut_start"]
        end = a["spot_end"] + a["fut_end"]
        net_inflows = a["spot_net_inflow"] + a["fut_net_inflow"]
        pnl_calc = end - start - net_inflows
        out.append(
            SummaryRow(
                account=account_name,
                mapping=meta.get(uid, {}).get("category") or None,
                start_equity=start,
                end_equity=end,
                net_inflows=net_inflows,
                pnl_calc=pnl_calc,
                pnl_pdf=None,
                diff=None,
            )
        )
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare June 2025 Quantity Walk vs Entendre audit report.")
    parser.add_argument(
        "--qw",
        default=r"G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025\06. June\Binance_Quantity_Walk_202506_v27.xlsx",
        help="Path to XBTO Quantity Walk workbook.",
    )
    parser.add_argument(
        "--entendre-xlsx",
        default=r"G:\Shared drives\Financial Ops Documents\Dans Folder\Entendre Reconciliation\Binance\BINANCE-AUDIT-XBTO-2025-06.xlsx",
        help="Path to your (Entendre) audit workbook.",
    )
    parser.add_argument(
        "--entendre-csv",
        default=r"G:\Shared drives\Financial Ops Documents\Dans Folder\Entendre Reconciliation\Binance\2025\binance-reconciliation-2025-06.csv",
        help="Path to your (Entendre) June CSV export (two-header format).",
    )
    parser.add_argument(
        "--out-dir",
        default=r"G:\Shared drives\Financial Ops Documents\Dans Folder\Entendre Reconciliation\Binance",
        help="Output directory for comparison report files.",
    )
    parser.add_argument(
        "--format",
        choices=["xlsx", "md", "both"],
        default="xlsx",
        help="Which report format(s) to write.",
    )
    args = parser.parse_args()

    qw_path = Path(args.qw)
    entendre_xlsx = Path(args.entendre_xlsx)
    entendre_csv = Path(args.entendre_csv)

    out_dir = Path(args.out_dir)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_md = out_dir / f"Comparison_QW-v27_vs_Entendre_2025-06_{stamp}.md"
    out_xlsx = out_dir / f"Comparison_QW-v27_vs_Entendre_2025-06_{stamp}.xlsx"

    notes: list[str] = []
    notes.append("This report compares June 2025 at the account level using the most comparable summary tables available in each workbook.")
    notes.append("Where the Entendre workbook layout differs, the June Entendre CSV is referenced as a fallback signal.")

    uid_to_name: dict[str, str] = {}

    # Try to extract from both workbooks. (These header labels match the “PDF PnL tie” blocks.)
    header = ["Account", "Start equity", "End equity", "Net inflows", "PnL calc", "PnL (PDF)", "Diff"]
    qw_rows, qw_note = _read_summary_block(qw_path, ["Condensed", "Full_Detail"], header)
    en_rows, en_note = _read_summary_block(entendre_xlsx, ["Summary", "Compare vs Binance", "Compare vs binance", "Comparison", "Overview"], header)
    notes.append(f"QW extraction: {qw_note}")
    notes.append(f"Entendre extraction: {en_note}")

    # Prefer two-header parse for Entendre CSVs (their monthly reconciliation exports).
    en_csv_rows2, csv_notes = _read_two_header_csv(entendre_csv)
    notes.extend(csv_notes)

    # If we couldn't extract a summary table from the Entendre workbook, derive one from their CSV.
    if not en_rows and en_csv_rows2:
        config_path = Path(__file__).resolve().parents[1] / "modular" / "config" / "config.json"
        try:
            cfg = json.loads(config_path.read_text(encoding="utf-8"))
            uid_to_name = {str(k): str(v) for k, v in (cfg.get("account_mapping") or {}).items()}
            notes.append(f"Loaded UID→Account_Name mapping from `{config_path}` ({len(uid_to_name)} entries).")
        except Exception as e:
            notes.append(f"[WARN] Could not load UID mapping from `{config_path}`: {e}")

        en_rows = _aggregate_entendre_csv_to_summary(en_csv_rows2, uid_to_name=uid_to_name)
        notes.append(f"Derived Entendre account-level summary from CSV: {len(en_rows)} account(s).")

    if args.format in ("md", "both"):
        _write_report(out_md, qw_path, entendre_xlsx, qw_rows, en_rows, en_csv_rows2, uid_to_name=uid_to_name, notes=notes)
        print(f"[OK] Wrote report: {out_md}")

    if args.format in ("xlsx", "both"):
        _write_excel_report(out_xlsx, qw_path, entendre_xlsx, qw_rows, en_rows, en_csv_rows2, uid_to_name=uid_to_name, notes=notes)
        print(f"[OK] Wrote report: {out_xlsx}")


if __name__ == "__main__":
    main()

