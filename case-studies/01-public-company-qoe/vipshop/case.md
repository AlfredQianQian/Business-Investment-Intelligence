# Vipshop Holdings Limited — Public-Information-Based Quality of Earnings Screening

> **Status: ACTIVE.** This is a screening based on public filings only. It is not a Full QoE Due Diligence, an audit, a valuation, or a security recommendation.

## Case Metadata

| Field | Value |
|---|---|
| Case type | Public-Information-Based Quality of Earnings **Screening** |
| Company / ticker | Vipshop Holdings Limited — NYSE: VIPS |
| Country / industry | China / platform e-commerce and discount retail |
| Fiscal periods covered | FY2023–FY2025, year ended 31 December |
| Reporting currency / unit | CNY (RMB), millions |
| `event_period` | FY2023–FY2025; balance-sheet items at 31 December |
| `disclosure_date` | 2026-04-16 for FY2025 20-F |
| `accessed_date` | 2026-11-30 |
| `sources_last_checked` | 2026-11-30 |
| `case_created` | 2026-11-30 |
| `case_updated` | 2026-11-30 |
| `company_status` | Active |
| `verification_status` | Current as of sources_last_checked |
| Method | BII six-part output standard; canonical [Evidence Standard](../../../docs/evidence-standard.md) |
| Provenance | SEC-filed 20-F and SEC XBRL companyfacts; no data room or internal records |

## Scope and boundary

The 20-F provides consolidated balances and notes but not customer-level ageing, post-period collections, merchant-level settlement detail or cut-off testing. Therefore:

- Close alignment between revenue and receivable growth is **not** proof of high revenue quality.
- No uncollectible rate is supplied by default. Any rate passed at runtime is an explicit analyst assumption, not disclosed company data. The resulting sensitivity is illustrative and does not establish actual uncollectibility or a QoE adjustment.
- The Selected Working-Capital Days Proxy (Two Annual Observations) is historical, **not** a transaction peg.
- The net-liquidity bridge is historical, **not** a closing net-debt adjustment.
- No fraud, misstatement or investment conclusion is asserted.

## Quick Reference

- **Business model:** platform/discount retail; product revenue plus marketplace/other revenue.
- **Key screening signal:** FY2025 revenue fell **2.3%** and net trade receivables fell **2.8%**, a **−0.5 pp** deviation; OCF / net profit = **1.03**.
- **Working capital:** Selected Working-Capital Days Proxy (Two Annual Observations) **−45.1d to −36.2d** (Inventory-inclusive Proxy).
- **Historical net liquidity:** **CNY 22,318.628m**, including short-term investments and excluding restricted cash.
- **Last source check:** 2026-11-30.
- **Canonical source:** [FY2025 20-F, accession 0001104659-26-044015](https://www.sec.gov/Archives/edgar/data/1529192/000110465926044015/vips-20251231x20f.htm).

## Screening read

Revenue and receivables moved together in FY2025: revenue fell 2.3% and net trade receivables fell 2.8%, a 0.5pp gap. Operating cash flow of CNY 7,454.245m covered net profit of CNY 7,242.490m by 1.03 times. The inventory-inclusive working-capital days proxy is −45.1d to −36.2d.

Rapid platform settlement can keep receivable days low. That explanation needs merchant-level settlement evidence before it can be treated as proven.

The screen supports a low priority for receivables diligence and a closer look at inventory and payables. It does not establish revenue quality or support a QoE adjustment. The next documents are merchant settlement records, inventory movements, and post-period collections.

## 1. Revenue quality screening

### Finding 1 — receivables growth versus revenue growth

- **Finding:** FY2025 revenue decreased from CNY 108,420.832m to CNY 105,919.546m (**−2.3%**); net trade receivables decreased from CNY 915.158m to CNY 889.220m (**−2.8%**), a **−0.5 pp** deviation. (C001–C003)
- **Evidence:** S001 consolidated income statement and balance sheet; S002 `us-gaap:RevenueFromContractWithCustomerExcludingAssessedTax` and `us-gaap:AccountsReceivableNetCurrent`; CNY millions; consolidated; FY2024–FY2025.
- **Analysis:** The close alignment is consistent with receivables moving with sales, but it does not validate cut-off, customer concentration or collectability. Platform settlement timing can also compress receivable days. (C002, C003, GAP-01, GAP-02)
- **Risk Level:** **Low** for the specific growth-gap signal; classification is based on the small deviation, not on a broader conclusion about revenue quality.
- **Financial Impact:** No Illustrative Receivables Loss Sensitivity is calculated. The FY2025 deviation is negative, so there is no positive receivables excess to test under the revenue-growth proxy. A positive deviation with an explicitly supplied rate would produce an **Illustrative Receivables Loss Sensitivity**, not an EBITDA adjustment. This mechanical sensitivity does not establish actual uncollectibility, an allowance shortfall, EBITDA overstatement, or a QoE adjustment. (C010)
- **Recommendation:** Obtain post-period collections and merchant/customer-level ageing before considering any adjustment.

### Finding 2 — profit versus operating cash flow

- **Finding:** FY2025 OCF was CNY 7,454.245m and net profit was CNY 7,242.490m; OCF / net profit = **1.03**. (C004–C006)
- **Evidence:** S001 consolidated cash-flow statement and income statement; S002 `us-gaap:NetCashProvidedByUsedInOperatingActivities` and `us-gaap:NetIncomeLoss`; FY2025; consolidated.
- **Analysis:** Cash generation modestly exceeds reported profit. The filing shows working-capital movements including receivables, inventory and payables; decomposition to a sustainable measure requires internal records. (C004–C006)
- **Risk Level:** **Low** for this screening ratio.
- **Financial Impact:** Not reasonably quantifiable based on available evidence for any sustainability adjustment.
- **Recommendation:** Reconcile working-capital movements and non-cash items before forming a view on sustainable earnings.

## 2. Profitability and earnings-quality bridge

| Line | Effect on EBITDA | Basis | Statement class |
|---|---|---|---|
| Reported EBITDA | Not available | No reported EBITDA line selected as an input | Evidence gap |
| Operating profit | CNY 8,135.946m | S001, FY2025 income statement | Verified Fact |
| Net profit | CNY 7,242.490m | S001; S002 `us-gaap:NetIncomeLoss` | Verified Fact |
| OCF | CNY 7,454.245m | S001; S002 | Verified Fact |
| Receivables-based sensitivity | Not calculated | Negative deviation; no rate supplied | Evidence gap — not an adjustment |
| Conditional sustainable EBITDA | **Not reasonably quantifiable based on available evidence** | Public filings cannot validate the uncollectible rate or post-period collections | Evidence gap |

**Bridge caveat:** no EBITDA proxy is asserted. The sensitivity line is not an adjustment.

## 3. Selected working capital days proxy

| Component | Method | Result | Boundary |
|---|---|---|---|
| Receivable days | Average net trade receivables / revenue × 365 | FY2024 2.9d; FY2025 3.1d | Annual-balance proxy |
| Inventory days | Average inventory / cost of revenue × 365 | FY2024 23.5d; FY2025 22.8d | Annual-balance proxy |
| Payable days | Average accounts payable / cost of revenue × 365 | FY2024 71.4d; FY2025 62.1d | Annual-balance proxy |
| **Selected Working-Capital Days Proxy (Two Annual Observations)** | Two-year distribution of DSO + DIO − DPO; Inventory-inclusive Proxy | **−45.1d to −36.2d** | **Not full operating NWC. Not a transaction peg. No SPA mechanism is available.** |

Explicit statement: *A real NWC peg, excluded items, seasonality adjustments and any closing settlement are governed by the transaction agreement, which is not part of public filings. This case does not compute one.*

## 4. Historical net-liquidity bridge

| Component | Sign | Amount (CNY m) | Source ID | Statement class |
|---|---|---:|---|---|
| Cash and equivalents | + | 22,990.435 | S001, S002 | Verified Fact |
| Short-term investments | + | 5,777.222 | S001, S002 | Verified Fact |
| Short-term loans | − | 5,844.620 | S001, S002 | Verified Fact |
| Operating lease liabilities, current + non-current | − | 604.409 | S001, S002 | Verified Fact |
| Long-term debt | — | not confirmed | S001 | Evidence gap |
| Shareholder loans | — | not confirmed | S001 | Evidence gap |
| Accrued interest | — | not confirmed | S001 | Evidence gap |
| **Partial historical net liquidity** | | **22,318.628** | Derived from disclosed balances | Verified Fact |

Restricted cash of CNY 1,132.729m is excluded. The bridge is historical and is not a closing net-debt adjustment.

## 5. Evidence gaps — independent Unknowns register

| Gap ID | Missing item | Blocks which conclusion | Current treatment | Closure action | Status |
|---|---|---|---|---|---|
| GAP-01 | Post-period collections | Final EBITDA adjustment | Not reasonably quantifiable based on available evidence | Obtain collection records | Open |
| GAP-02 | Merchant/customer-level AR ageing | Receivables-quality verdict | Signal only, no verdict | Obtain aged schedule | Open |
| GAP-03 | Long-term debt / shareholder loans / accrued interest | Complete bridge | Excluded from partial bridge | Obtain note detail | Open |
| GAP-04 | Seasonality and excluded items for NWC peg | Transaction NWC conclusion | Not computed by design | Obtain transaction agreement | Not available |

## 6. What would change this assessment

- **Strengthen an adverse signal:** post-period collections materially below year-end receivables, or a rise in receivable days while revenue declines in later periods.
- **Remove concern:** evidence that low receivable days reflect rapid platform settlement rather than aggressive cut-off.
- **Convert screening to full QoE:** merchant-level settlement records, cut-off testing, post-period collections and a management sustainable-EBITDA bridge. None is available in public filings.

## Reproduction

From `../`:

```bash
python calculations.py --company "Vipshop Holdings Limited" --data vipshop/financial-data.csv \
  --period FY2025 --receivables-metric trade_receivables
```


## Screening risk register

| Signal | Severity | Evidence | Financial boundary | Next check |
|---|---|---|---|---|
| Receivables versus revenue | Low | −0.5pp gap; C003 | Close alignment; no cut-off testing | Merchant settlement records and post-period collections |
| Cash conversion | Low | OCF/net profit 1.03; C006 | Annual ratio only | OCF decomposition by inventory, payables and non-cash items |
| Working-capital scope | Medium | −45.1d to −36.2d; Inventory-inclusive Proxy; C007 | Two annual observations; not normalised NWC | Monthly balances and seasonality schedule |

Analyst-set monitoring triggers: DSO rising while revenue falls, DIO rising without a matching sales change, or OCF/profit falling below 1.0. These are follow-up prompts, not accounting standards.

## Reproduction checks

The following lines are read by `tests/test_case_calculations.py` and compared with the calculator output.

```text
Revenue growth       = (105919.546/108420.832) - 1 = -2.3%
Receivables growth   = (889.22/915.158) - 1 = -2.8%
Gap                  = -0.5 pp
No positive receivables excess under this revenue-growth proxy. Illustrative Receivables Loss Sensitivity: N/A.
OCF / net profit = 7454.245/7242.49 = 1.03
Selected Working-Capital Days Proxy (Two Annual Observations) = -45.1d to -36.2d (average-balance proxy; Inventory-inclusive Proxy)
Partial historical net liquidity = 22318.63 CNY million
```

## Sources

See [`source-register.md`](source-register.md). Every figure above carries a source ID; every source ID has a numbered source with `Supports` back-references.
