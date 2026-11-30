# SAP SE — Public-Information-Based Quality of Earnings Screening

> **Status: ACTIVE.** This is a screening based on public filings only. It is not a Full QoE Due Diligence, an audit, a valuation, or a security recommendation.

## Case Metadata

| Field | Value |
|---|---|
| Case type | Public-Information-Based Quality of Earnings **Screening** |
| Company / ticker | SAP SE — NYSE: SAP |
| Country / industry | Germany / enterprise software and SaaS |
| Fiscal periods covered | FY2023–FY2025, year ended 31 December |
| Reporting currency / unit | EUR, millions |
| `event_period` | FY2023–FY2025; balance-sheet items at 31 December |
| `disclosure_date` | 2026-02-26 for FY2025 20-F |
| `accessed_date` | 2026-11-30 |
| `sources_last_checked` | 2026-11-30 |
| `case_created` | 2026-11-30 |
| `case_updated` | 2026-11-30 |
| `company_status` | Active |
| `verification_status` | Current as of sources_last_checked |
| Method | BII six-part output standard; canonical [Evidence Standard](../../../docs/evidence-standard.md) |
| Provenance | SEC-filed 20-F and SEC XBRL companyfacts; no data room or internal records |

## Scope and boundary

The filing provides consolidated statements and notes, but not the general ledger, transaction-level records, customer-level receivables ageing, post-period collections, or revenue cut-off testing. Therefore:

- Receivables growth below revenue growth is **not** proof of high revenue quality; it is only the absence of one common adverse signal.
- No uncollectible rate is supplied by default. Any rate passed at runtime is an explicit analyst assumption, not disclosed company data. The resulting sensitivity is illustrative and does not establish actual uncollectibility or a QoE adjustment.
- `Selected Working-Capital Days Proxy (Two Annual Observations)` is a historical proxy, **not** a transaction peg.
- The net-liquidity bridge is historical, **not** a closing net-debt adjustment.
- No fraud, misstatement or investment conclusion is asserted.

## Quick Reference

- **Business model:** subscription cloud, licence and support revenue; software metrics apply.
- **Key screening signal:** FY2025 revenue grew **7.7%** while current trade receivables fell **7.1%**, a **−14.8 pp** deviation.
- **Cash conversion:** OCF / profit = **1.25**.
- **Working capital:** indicative receivable-plus-payable days **−21.2d to −9.8d**; inventory is not separately disclosed/applicable.
- **Historical net liquidity including leases:** **EUR 1,697m**.
- **Last source check:** 2026-11-30.
- **Canonical source:** [FY2025 20-F, accession 0001104659-26-020058](https://www.sec.gov/Archives/edgar/data/1000184/000110465926020058/sap-20251231x20f.htm).

## Screening read

FY2025 shows no adverse receivables-growth signal. Revenue grew 7.7% while current trade receivables fell 7.1%, a 14.8pp gap in the favourable direction. Operating cash flow of EUR 9,156m covered profit of EUR 7,326m by 1.25 times. The selected working-capital days proxy is −21.2d to −9.8d, based on receivables and payables only.

Currency translation, earlier cash receipts, invoice timing, and contract-asset reclassification can all reduce year-end receivables. The filing cannot separate these explanations.

An investment committee can use this screen to deprioritise receivables and cash-conversion diligence. It cannot use it to conclude that revenue is high quality or to record a QoE adjustment. The next documents are customer-level ageing and post-period collections.

## 1. Revenue quality screening

### Finding 1 — receivables growth versus revenue growth

- **Finding:** FY2025 revenue increased from EUR 34,176m to EUR 36,800m (**7.7%**); current trade receivables decreased from EUR 6,231m to EUR 5,790m (**−7.1%**), producing a **−14.8 pp** deviation. (C001–C003)
- **Evidence:** S001 consolidated income statement and balance sheet; S002 `ifrs-full:Revenue` and `ifrs-full:CurrentTradeReceivables`; EUR millions; consolidated; FY2024–FY2025.
- **Analysis:** The divergence is consistent with stronger collection, timing of invoicing, currency translation, or mix. Without customer-level ageing and post-period receipts, it is **not** evidence of a revenue-quality problem. A negative deviation also does not establish understatement. (C003, GAP-01, GAP-02)
- **Risk Level:** **Low** for the specific receivables-growth signal; the classification is based on the direction and size of the deviation, not on a conclusion about reported revenue.
- **Financial Impact:** No Illustrative Receivables Loss Sensitivity is calculated. The FY2025 deviation is negative, so there is no positive receivables excess to test under the revenue-growth proxy. A positive deviation with an explicitly supplied rate would produce an **Illustrative Receivables Loss Sensitivity**, not an EBITDA adjustment. This mechanical sensitivity does not establish actual uncollectibility, an allowance shortfall, EBITDA overstatement, or a QoE adjustment. Any final adjustment still requires post-period collections and a supportable loss rate: *Not reasonably quantifiable based on available evidence*. (C010)
- **Recommendation:** Obtain post-period collections and a customer-level ageing schedule before any EBITDA adjustment is considered. Confirm whether invoice timing, currency translation or contract-asset reclassification explains the movement.

### Finding 2 — profit versus operating cash flow

- **Finding:** FY2025 OCF was EUR 9,156m and profit was EUR 7,326m, giving OCF / profit = **1.25**. (C004–C006)
- **Evidence:** S001 consolidated cash-flow statement and income statement; S002 `ifrs-full:CashFlowsFromUsedInOperatingActivities` and `ifrs-full:ProfitLoss`; FY2025; consolidated.
- **Analysis:** Cash conversion above 1 is consistent with non-cash charges and favourable working-capital movement. SAP’s cash-flow note reports increases in trade and other receivables and contract liabilities; public data do not permit full decomposition by customer or contract. (S001, C004–C006)
- **Risk Level:** **Low** for this screening ratio; no adverse divergence is present.
- **Financial Impact:** No adjustment quantified. The exact gap phrase applies to any claim of sustainable EBITDA: *Not reasonably quantifiable based on available evidence*.
- **Recommendation:** If this were a transaction context, reconcile non-cash items, share-based payment, restructuring and contract-liability movements before forming any sustainability view.

## 2. Profitability and earnings-quality bridge

| Line | Effect on EBITDA | Basis | Statement class |
|---|---|---|---|
| Reported EBITDA | Not available | No reported EBITDA line selected as an input | Evidence gap |
| Operating profit | EUR 9,617m | S001, FY2025 income statement | Verified Fact |
| Profit | EUR 7,326m | S001; S002 `ifrs-full:ProfitLoss` | Verified Fact |
| OCF | EUR 9,156m | S001; S002 | Verified Fact |
| Receivables-based sensitivity | Not calculated | Negative deviation; no rate supplied | Evidence gap — not an adjustment |
| Conditional sustainable EBITDA | **Not reasonably quantifiable based on available evidence** | Public filings cannot validate the uncollectible rate or post-period collections | Evidence gap |

**Bridge caveat:** no rate is supplied by default; any rate passed at runtime is assumption data. No bridge line is treated as verified EBITDA.

## 3. Selected working capital days proxy

| Component | Method | Result | Boundary |
|---|---|---|---|
| Receivable days | Average current trade receivables / revenue × 365 | FY2024 64.7d; FY2025 59.6d | Annual-balance proxy |
| Inventory days | Not applicable | n/a | No separate inventory balance in the selected filing |
| Payable days | Average trade and other current payables / cost of sales × 365 | FY2024 74.5d; FY2025 80.8d | Broad payables proxy |
| **Selected Working-Capital Days Proxy (Two Annual Observations)** | Two-year distribution of DSO − DPO; Receivables + Payables Proxy | **−21.2d to −9.8d** | **Not full operating NWC. Not a transaction peg. No SPA mechanism is available.** |

Explicit statement: *A real NWC peg, excluded items, seasonality adjustments and any closing settlement are governed by the transaction agreement, which is not part of public filings. This case does not compute one.*

## 4. Historical net-liquidity bridge

| Component | Sign | Amount (EUR m) | Source ID | Statement class |
|---|---|---:|---|---|
| Cash and equivalents | + | 8,220 | S001, S002 | Verified Fact |
| Current time deposits and debt securities | + | 1,311 | S001 | Verified Fact |
| Current financial debt | − | 1,600 | S001, S002 | Verified Fact |
| Non-current financial debt | − | 4,550 | S001, S002 | Verified Fact |
| Lease liabilities | − | 1,684 | S001, S002 | Verified Fact |
| Shareholder loans | — | not confirmed | S001 | Evidence gap |
| Accrued interest | — | not confirmed | S001 | Evidence gap |
| **Partial historical net liquidity** | | **1,697** | Derived from disclosed balances | Verified Fact |

This reconciles to SAP’s disclosed "net liquidity/net debt including lease liabilities" of EUR 1,697m in the FY2025 20-F liquidity table. It remains a historical bridge, not a closing adjustment.

## 5. Evidence gaps — independent Unknowns register

| Gap ID | Missing item | Blocks which conclusion | Current treatment | Closure action | Status |
|---|---|---|---|---|---|
| GAP-01 | Post-period collections | Final EBITDA adjustment | Not reasonably quantifiable based on available evidence | Obtain collection records to completion date | Open |
| GAP-02 | Customer-level AR ageing | Receivables-quality verdict | Signal only, no verdict | Obtain aged schedule | Open |
| GAP-03 | Separate inventory balance | Full DSO+DIO−DPO range | DIO shown as n/a | Obtain internal inventory schedule if relevant | Open |
| GAP-04 | Shareholder loans / accrued interest detail | Complete net-debt bridge | Excluded from partial bridge | Obtain financial-debt note detail | Open |

## 6. What would change this assessment

- **Strengthen the signal:** customer-level ageing showing a material overdue balance after FY2025, or post-period collections materially below the year-end balance.
- **Remove the signal:** evidence that the receivables decline reflects earlier cash receipts without a change in invoicing or revenue-recognition timing.
- **Convert screening to full QoE:** general ledger, contract-level cut-off testing, post-period collections and management bridge to sustainable EBITDA. None is available in public filings.

## Reproduction

From `../`:

```bash
python calculations.py --company "SAP SE" --data sap/financial-data.csv \
  --period FY2025 --receivables-metric trade_receivables
```


## Screening risk register

| Signal | Severity | Evidence | Financial boundary | Next check |
|---|---|---|---|---|
| Receivables lag revenue | Low | −14.8pp gap; C003 | Favourable direction only; no quality verdict | Customer-level ageing and post-period collections |
| Cash conversion | Low | OCF/profit 1.25; C006 | Annual ratio; no decomposition of non-cash items | Operating cash-flow reconciliation |
| Working-capital scope | Medium | −21.2d to −9.8d; Receivables + Payables Proxy; C007 | No separate inventory balance; not normalised NWC | Monthly receivables, inventory and payables |

Analyst-set monitoring triggers: a positive receivables-deviation gap above 5pp for two consecutive periods, OCF/profit below 1.0, or a material jump in DSO. These are follow-up prompts, not accounting standards.

## Reproduction checks

The following lines are read by `tests/test_case_calculations.py` and compared with the calculator output.

```text
Revenue growth       = (36800.0/34176.0) - 1 = 7.7%
Receivables growth   = (5790.0/6231.0) - 1 = -7.1%
Gap                  = -14.8 pp
No positive receivables excess under this revenue-growth proxy. Illustrative Receivables Loss Sensitivity: N/A.
OCF / net profit = 9156.0/7326.0 = 1.25
Selected Working-Capital Days Proxy (Two Annual Observations) = -21.2d to -9.8d (average-balance proxy; Receivables + Payables Proxy)
Partial historical net liquidity = 1697.00 EUR million
```

## Sources

See [`source-register.md`](source-register.md). Every figure above carries a source ID; every source ID has a numbered source with `Supports` back-references.
