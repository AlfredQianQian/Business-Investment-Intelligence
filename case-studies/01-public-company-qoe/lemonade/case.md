# Lemonade, Inc. — Public-Information-Based Quality of Earnings Screening

> **Status: ACTIVE.** This is a screening based on public filings only. It is not a Full QoE Due Diligence, an audit, a valuation, or a security recommendation.

## Case Metadata

| Field | Value |
|---|---|
| Case type | Public-Information-Based Quality of Earnings **Screening** |
| Company / ticker | Lemonade, Inc. — NYSE: LMND |
| Country / industry | United States / internet insurance (insurtech) |
| Fiscal periods covered | FY2023–FY2025, year ended 31 December |
| Reporting currency / unit | USD, millions |
| `event_period` | FY2023–FY2025; balance-sheet items at 31 December |
| `disclosure_date` | 2026-02-25 for FY2025 10-K |
| `accessed_date` | 2026-11-30 |
| `sources_last_checked` | 2026-11-30 |
| `case_created` | 2026-11-30 |
| `case_updated` | 2026-11-30 |
| `company_status` | Active |
| `verification_status` | Current as of sources_last_checked |
| Method | BII six-part output standard; canonical [Evidence Standard](../../../docs/evidence-standard.md) |
| Provenance | SEC-filed 10-K and SEC XBRL companyfacts; no data room or internal records |

## Scope and boundary

The 10-K discloses premiums receivable and an allowance, but not policyholder-level ageing, post-period collections, or the operating ledger behind cash conversion. Insurance economics also do not support the same DSO+DIO−DPO framework used for product/platform businesses. Therefore:

- Premium-receivable growth below revenue growth is **not** proof of collection quality.
- The disclosed USD 4.1m allowance is an **accounting estimate**, not a disclosed uncollectible rate. No impairment sensitivity is calculated for the negative deviation.
- No uncollectible rate is supplied by default. Any rate passed at runtime is an **ASSUMPTION** and is not adopted as a finding.
- A Selected Working-Capital Days Proxy (Two Annual Observations) is **Not reasonably quantifiable based on available evidence**.
- No fraud, misstatement or investment conclusion is asserted.

## Quick Reference

- **Business model:** digital insurance; revenue, premiums receivable and loss/treaty dynamics govern the screen.
- **Key screening signal:** FY2025 revenue grew **40.2%** while premiums receivable grew **33.6%**, a **−6.6 pp** deviation; OCF remained negative.
- **Cash conversion:** OCF / net-loss magnitude = **0.10**; not a conventional cash-conversion ratio.
- **Working capital:** full range not quantifiable from public filing.
- **Historical net liquidity, partial:** **USD 200.6m**.
- **Last source check:** 2026-11-30.
- **Canonical source:** [FY2025 10-K, accession 0001691421-26-000016](https://www.sec.gov/Archives/edgar/data/1691421/000169142126000016/lmnd-20251231.htm).

## 1. Revenue quality screening

### Finding 1 — premiums receivable versus revenue

- **Finding:** FY2025 revenue increased from USD 526.5m to USD 737.9m (**40.2%**); premiums receivable increased from USD 301.2m to USD 402.3m (**33.6%**), a **−6.6 pp** deviation. The allowance was USD 4.1m at 2025-12-31. (C001–C004)
- **Evidence:** S001 consolidated statements and Note 4 accounting policies; S002 `us-gaap:Revenues`, `us-gaap:PremiumsReceivableAtCarryingValue` and allowance tag; USD millions; consolidated; FY2024–FY2025.
- **Analysis:** The receivable balance grew more slowly than revenue, which does not support the common adverse signal of receivables outrunning revenue. However, the absolute receivable balance is large relative to quarterly revenue and the allowance is an estimate; without ageing and subsequent receipts, no collection-quality verdict is supportable. (C002–C004, GAP-01, GAP-02)
- **Risk Level:** **Medium** for evidence sufficiency; the direction of the ratio is not adverse, but the insurance-specific receivable and negative OCF require separate evidence.
- **Financial Impact:** No Illustrative Receivables Loss Sensitivity is calculated. The FY2025 deviation is negative, so there is no positive receivables excess to test under the revenue-growth proxy. A positive deviation with an explicitly supplied rate would produce an **Illustrative Receivables Loss Sensitivity**, not an EBITDA adjustment. This mechanical sensitivity does not establish actual uncollectibility, an allowance shortfall, EBITDA overstatement, or a QoE adjustment. The disclosed allowance is not used as a loss rate. (C010)
- **Recommendation:** Obtain policyholder-level ageing, subsequent collection history and the allowance roll-forward before any earnings-quality adjustment.

### Finding 2 — net loss versus operating cash flow

- **Finding:** FY2025 operating cash outflow was USD 16.5m and net loss was USD 165.5m; OCF / net-loss magnitude = **0.10**. (C005–C007)
- **Evidence:** S001 consolidated cash-flow statement and statement of operations; S002 `us-gaap:NetCashProvidedByUsedInOperatingActivities` and `us-gaap:NetIncomeLoss`; FY2025; consolidated.
- **Analysis:** Both figures are negative, so the ratio is not a conventional cash-conversion measure. The smaller cash outflow relative to net loss is consistent with non-cash expenses and working-capital movements, but the filing alone does not support a sustainable-EBITDA conclusion. (C005–C007)
- **Risk Level:** **Medium** — the company remains cash-flow negative despite revenue growth; this is a screening signal, not a solvency or fraud conclusion.
- **Financial Impact:** Not reasonably quantifiable based on available evidence.
- **Recommendation:** Decompose the cash-flow bridge into share-based compensation, loss/treaty liabilities, deferred acquisition costs and premiums receivable before forming any view on earnings quality.

## 2. Profitability and earnings-quality bridge

| Line | Effect on EBITDA | Basis | Statement class |
|---|---|---|---|
| Reported EBITDA | Not available | No reported EBITDA line selected as an input | Evidence gap |
| Net loss | USD −165.5m | S001; S002 `us-gaap:NetIncomeLoss` | Verified Fact |
| Operating cash outflow | USD −16.5m | S001; S002 | Verified Fact |
| Premiums-receivable sensitivity | Not calculated | Negative deviation; no rate supplied | Evidence gap — not an adjustment |
| Conditional sustainable EBITDA | **Not reasonably quantifiable based on available evidence** | Public filings cannot validate the uncollectible rate or collection timing | Evidence gap |

**Bridge caveat:** the allowance of USD 4.1m is a disclosed estimate, not an inferred uncollectible rate. No sustainable EBITDA is claimed.

## 3. Selected working capital days proxy

| Component | Method | Result | Boundary |
|---|---|---|---|
| Receivable days | Average premiums receivable / revenue × 365 | Not quantifiable from the selected comparable-input set | Insurance receivable is not a direct analogue of trade receivables |
| Inventory days | Not applicable | n/a | Insurance business |
| Payable days | Not applicable | n/a | No comparable trade-payable balance selected |
| **Selected Working-Capital Days Proxy (Two Annual Observations)** | Not Quantifiable | **Not reasonably quantifiable based on available evidence** | **Not a transaction peg. No SPA mechanism is available.** |

Explicit statement: *A real NWC peg, excluded items, seasonality adjustments and any closing settlement are governed by the transaction agreement, which is not part of public filings. This case does not compute one.*

## 4. Historical net-liquidity bridge

| Component | Sign | Amount (USD m) | Source ID | Statement class |
|---|---|---:|---|---|
| Cash and equivalents | + | 385.0 | S001, S002 | Verified Fact |
| Current investments | — | not selected | S001 | Treatment choice |
| Line of credit / financing agreement | − | 158.1 | S001, S002 | Verified Fact |
| Operating lease liability | − | 24.0 | S001, S002 | Verified Fact — lease-like obligation |
| Accrued interest | − | 2.3 | S001, S002 | Verified Fact |
| Shareholder loans | — | not confirmed | S001 | Evidence gap |
| Long-term debt | — | not confirmed | S001 | Evidence gap |
| **Partial historical net liquidity** | | **200.6** | Derived from disclosed balances | Verified Fact |

Restricted cash of USD 11.8m is excluded. The bridge is historical and is not a closing net-debt adjustment.

## 5. Evidence gaps — independent Unknowns register

| Gap ID | Missing item | Blocks which conclusion | Current treatment | Closure action | Status |
|---|---|---|---|---|---|
| GAP-01 | Post-period premium collections | Final EBITDA adjustment | Not reasonably quantifiable based on available evidence | Obtain collection records | Open |
| GAP-02 | Policyholder-level ageing | Receivables-quality verdict | Signal only, no verdict | Obtain aged schedule | Open |
| GAP-03 | Comparable insurance-specific cost/payable inputs | Working capital days proxy | Not reasonably quantifiable based on available evidence | Obtain operating schedule | Open |
| GAP-04 | Long-term debt / shareholder loans | Complete bridge | Excluded from partial bridge | Obtain financing note detail | Open |

## 6. What would change this assessment

- **Strengthen the adverse cash signal:** sustained negative OCF while premiums receivable grows faster than revenue across subsequent periods.
- **Remove the signal:** evidence that negative OCF reflects growth-related acquisition costs rather than collection weakness, with post-period receipts supporting the year-end balance.
- **Convert screening to full QoE:** policy-level ageing, allowance roll-forward, post-period collections and the operating cash-flow bridge. None is available in public filings.

## Reproduction

From `../`:

```bash
python calculations.py --company "Lemonade, Inc." --data lemonade/financial-data.csv \
  --period FY2025 --receivables-metric premiums_receivable
```

## Sources

See [`source-register.md`](source-register.md). Every figure above carries a source ID; every source ID has a numbered source with `Supports` back-references.
