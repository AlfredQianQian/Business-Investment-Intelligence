#!/usr/bin/env python3
"""Recompute every derived figure for the Public-Information QoE Screening case.

Design rules:
- All input figures are read from financial-data.csv. No result is hard-coded.
- Missing values are reported as evidence gaps, never filled with estimates.
- The uncollectible rate is an explicit ASSUMPTION supplied at runtime, not data.
- Every derived figure prints the formula and the source IDs used.

Usage:
    python calculations.py --data financial-data.csv --uncollectible-rate 0.15

This script is a reproducibility device. It does not assess any real company.
"""

import argparse
import csv
import sys
from pathlib import Path

GAP_TEXT = "Not reasonably quantifiable based on available evidence"


def load_spec(path):
    rows = {}
    with open(path, newline="", encoding="utf-8-sig") as fh:
        for row in csv.DictReader(fh):
            key = (row["metric"].strip(), row["period"].strip())
            raw = (row["value"] or "").strip()
            rows[key] = {
                "value": float(raw) if raw else None,
                "currency": row["currency"].strip(),
                "unit": row["unit"].strip(),
                "source": row["source_id"].strip(),
                "statement_class": row["statement_class"].strip(),
            }
    return rows


def get(rows, metric, period):
    return rows.get((metric, period))


def value_of(rows, metric, period):
    rec = get(rows, metric, period)
    if rec is None or rec["value"] is None:
        return None
    return rec["value"]


def check_pair(rows, metric, period, gaps):
    rec = get(rows, metric, period)
    if rec is None or rec["value"] is None:
        gaps.append(f"{metric} {period}: no value entered (source {rec['source'] if rec else 'n/a'})")
        return False
    return True


def pct(x):
    return f"{x * 100:.1f}%"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data", default="financial-data.csv", help="Path to financial-data.csv")
    ap.add_argument("--uncollectible-rate", type=float, default=0.15,
                    help="ASSUMED uncollectible proportion (default 0.15). Not disclosed data.")
    args = ap.parse_args()

    if not 0 <= args.uncollectible_rate <= 1:
        ap.error("--uncollectible-rate must be between 0 and 1")

    data_path = Path(args.data)
    if not data_path.exists():
        sys.exit(f"ERROR: data file not found: {data_path}")

    rows = load_spec(data_path)
    gaps = []

    print("=" * 72)
    print("PUBLIC-INFORMATION QOE SCREENING — REPRODUCIBLE CALCULATIONS")
    print("=" * 72)
    print(f"Data file: {data_path}")
    print(f"ASSUMPTION: uncollectible rate = {pct(args.uncollectible_rate)} "
          "(supplied at runtime; NOT disclosed data)")
    print()

    # ---- 1. Revenue quality -------------------------------------------------
    print("[1] REVENUE QUALITY")
    need = [
        ("revenue", "FY2023"), ("revenue", "FY2024"),
        ("trade_receivables", "FY2023"), ("trade_receivables", "FY2024"),
    ]
    if all(check_pair(rows, m, p, gaps) for m, p in need):
        rev23, rev24 = value_of(rows, "revenue", "FY2023"), value_of(rows, "revenue", "FY2024")
        ar23, ar24 = value_of(rows, "trade_receivables", "FY2023"), value_of(rows, "trade_receivables", "FY2024")
        rev_growth = rev24 / rev23 - 1
        ar_growth = ar24 / ar23 - 1
        gap_pp = (ar_growth - rev_growth) * 100
        implied_ar = ar23 * (1 + rev_growth)
        excess_ar = ar24 - implied_ar
        overstatement = excess_ar * args.uncollectible_rate
        src = f"{get(rows, 'revenue', 'FY2024')['source']}, {get(rows, 'trade_receivables', 'FY2024')['source']}"
        unit = get(rows, "revenue", "FY2024")["unit"]
        cur = get(rows, "revenue", "FY2024")["currency"]
        print(f"  Revenue growth        = ({rev24}/{rev23}) - 1 = {pct(rev_growth)}")
        print(f"  Receivables growth    = ({ar24}/{ar23}) - 1 = {pct(ar_growth)}")
        print(f"  Gap                   = {gap_pp:.1f} pp")
        print(f"  Implied AR at revenue growth = {ar23} x (1 + {rev_growth:.3f}) = {implied_ar:.2f}")
        print(f"  Excess AR             = {ar24} - {implied_ar:.2f} = {excess_ar:.2f} {cur} {unit}")
        print(f"  Conditional EBITDA overstatement = {excess_ar:.2f} x {pct(args.uncollectible_rate)} "
              f"= {overstatement:.2f} {cur} {unit}  [ASSUMPTION-BASED]")
        print(f"  Sources: {src}")
        print("  Boundary: gap is a risk signal; it does not by itself prove a revenue-quality problem.")
    else:
        print(f"  {GAP_TEXT}. Missing: " + "; ".join(gaps[:4]))

    # ---- 2. Cash conversion -------------------------------------------------
    print()
    print("[2] CASH CONVERSION")
    ocf24 = value_of(rows, "operating_cash_flow", "FY2024")
    np24 = value_of(rows, "net_profit", "FY2024")
    if ocf24 is not None and np24 not in (None, 0):
        print(f"  OCF / net profit = {ocf24}/{np24} = {ocf24 / np24:.2f}")
        print("  A ratio persistently below 1 requires decomposition; public filings may be insufficient.")
    else:
        print(f"  {GAP_TEXT}. OCF or net profit not entered.")

    # ---- 3. Historical net debt bridge -------------------------------------
    print()
    print("[3] HISTORICAL NET DEBT BRIDGE")
    comps = [
        ("cash_and_equivalents", +1),
        ("interest_bearing_debt_short", -1),
        ("interest_bearing_debt_long", -1),
        ("finance_leases", -1),
        ("shareholder_loans", -1),
        ("accrued_interest", -1),
    ]
    total = 0.0
    complete = True
    for metric, sign in comps:
        v = value_of(rows, metric, "FY2024")
        if v is None:
            gaps.append(f"{metric} FY2024: no value entered")
            complete = False
            print(f"  {metric:32s} GAP")
        else:
            total += sign * v
            print(f"  {metric:32s} {sign:+d} {v:10.2f}")
    if complete:
        print(f"  {'Historical net debt':32s}   {total:10.2f}  [derived from disclosed balances]")
        print("  Boundary: NOT a closing net-debt adjustment; no SPA mechanism is available.")
    else:
        print(f"  {GAP_TEXT}. Bridge incomplete.")

    # ---- 4. Gap register ----------------------------------------------------
    print()
    print("[4] EVIDENCE GAPS (Unknowns)")
    known_gaps = ["Post-period collections: GAP-01 in case.md",
                  "Customer-level AR ageing: GAP-02 in case.md"]
    for g in known_gaps:
        print(f"  - {g}")
    for g in dict.fromkeys(gaps):
        print(f"  - CSV gap: {g}")

    print()
    print("=" * 72)
    print("End of calculations. All figures above are recomputed from input data;")
    print("no result is hard-coded. This is a screening, not an audit or valuation.")
    print("=" * 72)


if __name__ == "__main__":
    main()
