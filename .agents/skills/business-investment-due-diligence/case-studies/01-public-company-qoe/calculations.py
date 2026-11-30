#!/usr/bin/env python3
"""Recompute every derived figure for a public-information QoE screening case.

Design rules:
- All input figures are read from a company financial-data.csv. No result is hard-coded.
- CSV rows carry three independent axes: value_type, statement_class and evidence_gap.
- Missing values are reported as evidence gaps, never filled with estimates.
- The uncollectible rate is an explicit ASSUMPTION supplied at runtime, not data.
- A positive receivables deviation may produce an illustrative receivables loss
  sensitivity. It never becomes an EBITDA adjustment without ageing and collection evidence.
- Every derived figure prints the formula, source IDs and statement classes used.
- This is a screening device. It is not an audit, valuation or full QoE diligence.

Usage:
    python calculations.py --company SAP --data sap/financial-data.csv \
        --period FY2025 --receivables-metric trade_receivables

    python calculations.py --company Lemonade --data lemonade/financial-data.csv \
        --period FY2025 --receivables-metric premiums_receivable

    The optional --uncollectible-rate activates an illustrative receivables loss
    sensitivity, and only when the receivables deviation is positive.
"""

import argparse
import csv
import re
import sys
from pathlib import Path

GAP_TEXT = "Not reasonably quantifiable based on available evidence"
VALUE_TYPES = {"", "Disclosed", "Derived", "Assumption"}
STATEMENT_CLASSES = {"", "Verified Fact", "Company Claim", "Analytical Hypothesis"}
GAP_STATUSES = {"", "Open", "Closed", "Not obtainable"}


def load_spec(path):
    rows = {}
    with open(path, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        required = {"metric", "period", "value", "currency", "unit", "source_id",
                    "value_type", "statement_class", "evidence_gap"}
        missing_cols = required - set(reader.fieldnames or [])
        if missing_cols:
            sys.exit(f"ERROR: CSV missing columns: {', '.join(sorted(missing_cols))}")
        for row in reader:
            key = (row["metric"].strip(), row["period"].strip())
            raw = (row["value"] or "").strip()
            value_type = row["value_type"].strip()
            statement_class = row["statement_class"].strip()
            gap_status = row["evidence_gap"].strip()
            if value_type not in VALUE_TYPES:
                sys.exit(f"ERROR: invalid value_type {value_type!r} at {key}")
            if statement_class not in STATEMENT_CLASSES:
                sys.exit(f"ERROR: invalid statement_class {statement_class!r} at {key}")
            if gap_status not in GAP_STATUSES:
                sys.exit(f"ERROR: invalid evidence_gap {gap_status!r} at {key}")
            if raw and (value_type != "Disclosed" or statement_class != "Verified Fact"):
                sys.exit(f"ERROR: populated row {key} must be Disclosed / Verified Fact")
            if not raw and statement_class:
                sys.exit(f"ERROR: unquantified row {key} must not carry a statement class")
            rows[key] = {
                "value": float(raw) if raw else None,
                "currency": row["currency"].strip(),
                "unit": row["unit"].strip(),
                "scope": row["consolidation_scope"].strip(),
                "source": row["source_id"].strip(),
                "value_type": value_type,
                "statement_class": statement_class,
                "evidence_gap": gap_status,
                "notes": row.get("notes", "").strip(),
            }
    return rows


def prior_period(period):
    match = re.fullmatch(r"FY(\d{4})", period)
    if not match:
        raise ValueError(f"Unsupported period label: {period}")
    return f"FY{int(match.group(1)) - 1}"


def get(rows, metric, period):
    return rows.get((metric, period))


def value_of(rows, metric, period):
    rec = get(rows, metric, period)
    return None if rec is None else rec["value"]


def check_pair(rows, metrics, periods, gaps, label):
    missing = []
    for metric in metrics:
        for period in periods:
            rec = get(rows, metric, period)
            if rec is None or rec["value"] is None:
                missing.append(f"{metric} {period} (source {rec['source'] if rec else 'n/a'})")
    if missing:
        gaps.append(f"{label}: " + "; ".join(missing))
        return False
    return True


def provenance(rows, metrics, period):
    parts = []
    for metric in metrics:
        rec = get(rows, metric, period)
        if rec:
            parts.append(f"{metric}={rec['source']} [{rec['statement_class']}]")
    return ", ".join(dict.fromkeys(parts)) if parts else "n/a"


def pct(x):
    return f"{x * 100:.1f}%"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--company", required=True, help="Company label for the report header")
    ap.add_argument("--data", required=True, help="Path to the company financial-data.csv")
    ap.add_argument("--period", default="FY2025", help="Current fiscal period (default FY2025)")
    ap.add_argument("--receivables-metric", default="trade_receivables",
                    help="Receivables metric to screen (e.g. premiums_receivable)")
    ap.add_argument("--uncollectible-rate", type=float, default=None,
                    help="Optional ASSUMED uncollectible proportion. Not disclosed data. "
                         "Sensitivity is calculated only for a positive receivables deviation.")
    args = ap.parse_args()

    if args.uncollectible_rate is not None and not 0 <= args.uncollectible_rate <= 1:
        ap.error("--uncollectible-rate must be between 0 and 1")

    data_path = Path(args.data)
    if not data_path.exists():
        sys.exit(f"ERROR: data file not found: {data_path}")

    rows = load_spec(data_path)
    cur, prev = args.period, prior_period(args.period)
    gaps = []

    ref = get(rows, "revenue", cur)
    if ref is None:
        sys.exit(f"ERROR: revenue {cur} not present in {data_path}")
    currency, unit = ref["currency"], ref["unit"]

    print("=" * 78)
    print("PUBLIC-INFORMATION QOE SCREENING — REPRODUCIBLE CALCULATIONS")
    print("=" * 78)
    print(f"Company: {args.company}")
    print(f"Data file: {data_path}")
    print(f"Periods: {prev} -> {cur}; reporting basis {currency} {unit}")
    if args.uncollectible_rate is None:
        print("ASSUMPTION: no uncollectible rate supplied; impairment sensitivity is not calculated")
    else:
        print(f"ASSUMPTION: uncollectible rate = {pct(args.uncollectible_rate)} "
              "(supplied at runtime; NOT disclosed data)")
    print()

    # ---- 1. Receivables / revenue screen -----------------------------------
    print("[1] RECEIVABLES / REVENUE SCREEN")
    rec_metric = args.receivables_metric
    need = [("revenue", cur), ("revenue", prev), (rec_metric, cur), (rec_metric, prev)]
    if check_pair(rows, [x[0] for x in need], [x[1] for x in need], gaps, "Receivables screen"):
        rev_prev, rev_cur = value_of(rows, "revenue", prev), value_of(rows, "revenue", cur)
        ar_prev, ar_cur = value_of(rows, rec_metric, prev), value_of(rows, rec_metric, cur)
        rev_growth = rev_cur / rev_prev - 1
        ar_growth = ar_cur / ar_prev - 1
        gap_pp = (ar_growth - rev_growth) * 100
        implied_ar = ar_prev * (1 + rev_growth)
        receivables_deviation = ar_cur - implied_ar
        print(f"  Revenue growth       = ({rev_cur}/{rev_prev}) - 1 = {pct(rev_growth)}")
        print(f"  Receivables growth   = ({ar_cur}/{ar_prev}) - 1 = {pct(ar_growth)}")
        print(f"  Gap                  = {gap_pp:.1f} pp")
        print(f"  Implied receivables  = {ar_prev} x (1 + {rev_growth:.4f}) = {implied_ar:.2f}")
        print(f"  Deviation            = {ar_cur} - {implied_ar:.2f} = "
              f"{receivables_deviation:.2f} {currency} {unit}")
        if receivables_deviation > 0:
            print(f"  Positive receivables deviation: {receivables_deviation:.2f} {currency} {unit}")
            if args.uncollectible_rate is None:
                print("  Illustrative Receivables Loss Sensitivity: NOT CALCULATED. "
                      "An explicit assumption is required.")
            else:
                sensitivity = receivables_deviation * args.uncollectible_rate
                print(f"  Illustrative Receivables Loss Sensitivity = "
                      f"{receivables_deviation:.2f} x {pct(args.uncollectible_rate)} = "
                      f"{sensitivity:.2f} {currency} {unit} "
                      "[illustrative scenario under the selected assumption]")
            print("  This mechanical sensitivity does not establish actual uncollectibility, "
                  "an allowance shortfall, EBITDA overstatement, or a QoE adjustment.")
        else:
            print("  No positive receivables excess under this revenue-growth proxy. "
                  "Illustrative Receivables Loss Sensitivity: N/A.")
        print(f"  Provenance: {provenance(rows, ['revenue', rec_metric], cur)}; "
              f"prior period {provenance(rows, ['revenue', rec_metric], prev)}")
        print("  Boundary: a positive deviation is a screening signal; a negative deviation is a "
              "trend observation. Neither proves a revenue-quality problem.")
    else:
        print(f"  {GAP_TEXT}. Missing: " + "; ".join(gaps[-1].split("; ")[:4]))

    # ---- 2. Cash conversion ------------------------------------------------
    print()
    print("[2] CASH CONVERSION")
    ocf = value_of(rows, "operating_cash_flow", cur)
    profit = value_of(rows, "net_profit", cur)
    if ocf is None or profit is None or profit == 0:
        gaps.append(f"Cash conversion {cur}: OCF or net profit not entered")
        print(f"  {GAP_TEXT}. OCF or net profit not entered.")
    else:
        ratio = ocf / profit
        print(f"  OCF / net profit = {ocf}/{profit} = {ratio:.2f}")
        if profit < 0 and ocf < 0:
            print(f"  Both figures are negative; {ratio:.2f} is the OCF/net-loss magnitude ratio, "
                  "not a conventional cash-conversion ratio.")
        elif profit < 0:
            print("  Net loss with positive OCF; ratio is not a conventional cash-conversion measure.")
        elif ratio < 1:
            print("  A ratio persistently below 1 requires decomposition; public filings may be insufficient.")
        else:
            print("  Cash generation meets or exceeds profit in this annual observation.")
        print(f"  Provenance: {provenance(rows, ['operating_cash_flow', 'net_profit'], cur)}")

    # ---- 3. Indicative working-capital days --------------------------------
    print()
    print("[3] SELECTED WORKING CAPITAL DAYS PROXY")
    wc_years = [prev, cur]
    wc_needed = [
        ("revenue", wc_years), ("cost_of_sales", wc_years),
        (rec_metric, wc_years + [prior_period(prev)]),
    ]
    if all(get(rows, m, p) and get(rows, m, p)["value"] is not None
           for m, ps in wc_needed for p in ps):
        observations = []
        has_dio = all(value_of(rows, "inventory", y) is not None and value_of(rows, "cost_of_sales", y)
                      for y in wc_years + [prior_period(prev)])
        has_dpo = all(value_of(rows, "accounts_payable", y) is not None and value_of(rows, "cost_of_sales", y)
                      for y in wc_years + [prior_period(prev)])
        if has_dio and has_dpo:
            proxy_label = "Inventory-inclusive Proxy"
        elif has_dpo:
            proxy_label = "Receivables + Payables Proxy"
        else:
            proxy_label = "Not Quantifiable"
        for year in wc_years:
            base = prior_period(year)
            avg_ar = (value_of(rows, rec_metric, base) + value_of(rows, rec_metric, year)) / 2
            dso = avg_ar / value_of(rows, "revenue", year) * 365
            parts = [f"DSO={dso:.1f}d"]
            nwc_days = dso
            inv_prev, inv_cur = value_of(rows, "inventory", base), value_of(rows, "inventory", year)
            ap_prev, ap_cur = value_of(rows, "accounts_payable", base), value_of(rows, "accounts_payable", year)
            cogs = value_of(rows, "cost_of_sales", year)
            if inv_prev is not None and inv_cur is not None and cogs:
                dio = ((inv_prev + inv_cur) / 2) / cogs * 365
                parts.append(f"DIO={dio:.1f}d")
                nwc_days += dio
            else:
                parts.append("DIO=n/a (inventory not disclosed/applicable)")
            if ap_prev is not None and ap_cur is not None and cogs:
                dpo = ((ap_prev + ap_cur) / 2) / cogs * 365
                parts.append(f"DPO={dpo:.1f}d")
                nwc_days -= dpo
            else:
                parts.append("DPO=n/a (comparable trade payables not disclosed/applicable)")
            observations.append((year, nwc_days, parts))
            print(f"  {year}: " + "; ".join(parts) + f"; selected days={nwc_days:.1f}d")
        vals = [x[1] for x in observations]
        print(f"  Selected Working-Capital Days Proxy (Two Annual Observations) = "
              f"{min(vals):.1f}d to {max(vals):.1f}d "
              f"(average-balance proxy; {proxy_label})")
        print("  Boundary: this is a public-data screening proxy, not a Normalised NWC Reference. "
              "Normalisation requires continuous 12-month data with seasonality and one-off "
              "adjustments. It is NOT a transaction peg; no SPA mechanism or closing settlement "
              "is available.")
        print(f"  Provenance: {provenance(rows, ['revenue', 'cost_of_sales', rec_metric], cur)}")
    else:
        gaps.append(f"Selected Working-Capital Days Proxy {cur}: required annual inputs incomplete")
        print("  Selected Working-Capital Days Proxy (Two Annual Observations): Not Quantifiable")
        print(f"  {GAP_TEXT}. Required revenue/COGS/receivable/payable balances are incomplete or not applicable.")

    # ---- 4. Historical net-debt / net-liquidity bridge ---------------------
    print()
    print("[4] HISTORICAL NET-DEBT / NET-LIQUIDITY BRIDGE")
    components = [
        ("cash_and_equivalents", +1, "cash and equivalents"),
        ("current_investments", +1, "current investments"),
        ("interest_bearing_debt_short", -1, "short-term interest-bearing debt"),
        ("interest_bearing_debt_long", -1, "long-term interest-bearing debt"),
        ("lease_liabilities", -1, "lease liabilities"),
        ("shareholder_loans", -1, "shareholder loans"),
        ("accrued_interest", -1, "accrued interest"),
    ]
    total = 0.0
    incomplete = []
    for metric, sign, label in components:
        rec = get(rows, metric, cur)
        if rec is None or rec["value"] is None:
            incomplete.append(metric)
            print(f"  {label:42s} NOT CONFIRMED — {GAP_TEXT}")
        else:
            total += sign * rec["value"]
            print(f"  {label:42s} {sign:+d} {rec['value']:12.2f}  [{rec['source']}]")
    sign_word = "net liquidity" if total >= 0 else "net debt"
    print(f"  Partial historical {sign_word} = {total:.2f} {currency} {unit}")
    if incomplete:
        print("  Unconfirmed items excluded: " + ", ".join(incomplete))
        print("  This is a partial bridge built only from confirmed public balances; "
              "it is NOT a closing net-debt adjustment.")
    else:
        print("  Boundary: historical bridge from disclosed balances; "
              "NOT a closing net-debt adjustment.")

    # ---- 5. Evidence gaps --------------------------------------------------
    print()
    print("[5] EVIDENCE GAPS (UNKNOWNS)")
    standard_gaps = [
        "Post-period collections / cash receipts",
        "Customer- or policyholder-level receivable ageing",
        "Transaction NWC peg, excluded items and seasonality agreement",
        "Closing net-debt mechanism and debt-like items",
    ]
    for g in standard_gaps:
        print(f"  - {g}")
    for g in dict.fromkeys(gaps):
        print(f"  - CSV gap: {g}")

    print()
    print("=" * 78)
    print("End of calculations. All figures above are recomputed from input data;")
    print("no result is hard-coded. This is a screening, not an audit or valuation.")
    print("=" * 78)


if __name__ == "__main__":
    main()
