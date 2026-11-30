# Public-Information-Based Quality of Earnings Screening — Cross-Market Case Set

> **Status: ACTIVE — three company screens completed.** This case set demonstrates the BII procedure on three NYSE-listed companies from Europe, the United States and China. It is not a Full QoE Due Diligence, an audit, a valuation, or a security recommendation.

## Case Metadata

| Field | Value |
|---|---|
| Case type | Public-Information-Based Quality of Earnings **Screening** |
| Companies | SAP SE (NYSE: SAP); Lemonade, Inc. (NYSE: LMND); Vipshop Holdings Limited (NYSE: VIPS) |
| Countries / industries | Germany / enterprise SaaS; United States / internet insurance; China / platform commerce |
| Fiscal periods covered | FY2023–FY2025, year ended 31 December |
| `disclosure_date` | 2026-02-26 (SAP), 2026-02-25 (Lemonade), 2026-04-16 (Vipshop) |
| `accessed_date` | 2026-11-30 |
| `sources_last_checked` | 2026-11-30 |
| `case_created` | 2026-11-30 |
| `case_updated` | 2026-11-30 |
| Method | BII six-part output standard; canonical [Evidence Standard](../../docs/evidence-standard.md) |
| Provenance | SEC-filed annual reports and SEC XBRL companyfacts only |

## Why these three companies

All three pass the mandatory gates in [`../selection-criteria.md`](../selection-criteria.md): regulated exchange listing, at least three years of audited annual reports, clear period/currency/consolidation scope, receivable disclosure, no dependency on non-public data, and no live transaction context.

| Candidate | Exchange / ticker | G1–G6 | F1 | F2 | F3 | F4 | F5 | F6 | Total | Selected |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| SAP SE | NYSE: SAP | Pass | 2 | 1 | 2 | 2 | 2 | 2 | 11 | Yes |
| Lemonade, Inc. | NYSE: LMND | Pass | 1 | 2 | 2 | 2 | 2 | 2 | 11 | Yes |
| Vipshop Holdings Limited | NYSE: VIPS | Pass | 2 | 2 | 2 | 2 | 2 | 2 | 12 | Yes |

The set intentionally mixes IFRS and US GAAP, SaaS, insurance and platform economics, and positive and negative revenue growth. That prevents a single template from being mistaken for a universal conclusion.

## Cross-company screening results

| Metric | SAP SE (EUR m) | Lemonade (USD m) | Vipshop (CNY m) |
|---|---:|---:|---:|
| FY2025 revenue | 36,800.00 | 737.90 | 105,919.546 |
| FY2024 → FY2025 revenue growth | +7.7% | +40.2% | −2.3% |
| Receivable growth | −7.1% | +33.6% | −2.8% |
| Receivable–revenue gap | −14.8 pp | −6.6 pp | −0.5 pp |
| OCF / profit | 1.25 | 0.10* | 1.03 |
| Selected Working-Capital Days Proxy (Two Annual Observations) | −21.2d to −9.8d† | Not Quantifiable | −45.1d to −36.2d |
| Partial historical net liquidity | 1,697.00 | 200.60 | 22,318.628 |
| Primary screening read | No adverse receivable signal | Cash-flow negative despite growth; evidence gaps remain | Close alignment; cash covers profit |

\* Both OCF and net profit are negative; this is the OCF/net-loss magnitude ratio, not a conventional cash-conversion ratio.
† Receivables + Payables Proxy (DSO − DPO); no separate inventory balance is presented in the selected filing. Vipshop uses an Inventory-inclusive Proxy (DSO + DIO − DPO).

## What the comparison demonstrates

1. **The six-part standard travels across accounting systems.** IFRS `CurrentTradeReceivables`, US GAAP `PremiumsReceivableAtCarryingValue` and `AccountsReceivableNetCurrent` are each mapped to a defined screening metric rather than silently treated as identical.
2. **A ratio signal is not a verdict.** None of the three receivables/revenue deviations supports a conclusion about misstatement. Each requires post-period collection evidence and customer-level ageing.
3. **The unquantifiable branch matters.** Lemonade cannot support a conventional NWC range; SAP cannot support a full DSO+DIO−DPO range; all three leave EBITDA sustainability unquantified.
4. **Net liquidity is not closing net debt.** Every bridge is built from disclosed balances and excludes unconfirmed debt-like items.

## Component cases

- [SAP SE — SaaS / enterprise software](sap/case.md) · [source register](sap/source-register.md) · [data](sap/financial-data.csv)
- [Lemonade, Inc. — internet insurance](lemonade/case.md) · [source register](lemonade/source-register.md) · [data](lemonade/financial-data.csv)
- [Vipshop Holdings Limited — platform commerce](vipshop/case.md) · [source register](vipshop/source-register.md) · [data](vipshop/financial-data.csv)

## Reproduction

Run each company screen from this directory:

```bash
python calculations.py --company "SAP SE" --data sap/financial-data.csv \
  --period FY2025 --receivables-metric trade_receivables

python calculations.py --company "Lemonade, Inc." --data lemonade/financial-data.csv \
  --period FY2025 --receivables-metric premiums_receivable

python calculations.py --company "Vipshop Holdings Limited" --data vipshop/financial-data.csv \
  --period FY2025 --receivables-metric trade_receivables
```

No uncollectible rate is supplied by default. The optional rate is a runtime **ASSUMPTION**, not disclosed data and not an adopted finding; the script calculates an Illustrative Receivables Loss Sensitivity only for a positive receivables deviation. All derived figures in the component cases are recomputed from the CSV inputs by [`calculations.py`](calculations.py); no result is hard-coded.

## Boundary statement

*A real NWC peg, excluded items, seasonality adjustments, closing net-debt mechanics, sustainable EBITDA and any conclusion of misstatement require transaction documents or internal records. They are deliberately outside this case set.*

The original blank case structure is preserved at [`case-template.md`](case-template.md).
