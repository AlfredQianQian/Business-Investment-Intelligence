# Source Register — Vipshop Holdings Limited Public-Information QoE Screening

> **Status: ACTIVE.** All source IDs cited in `case.md` and `financial-data.csv` are listed here. Date semantics follow the canonical [Evidence Standard](../../../docs/evidence-standard.md).

## Evidence standard

All reported figures are **Verified Facts** as filed. Value Type and Statement Class are recorded as separate columns. Company statements about liquidity are **Company Claims**; our interpretation of working-capital days is an **Analytical Hypothesis**. Unknowns are kept in a separate gap register.

`event_period`: FY2023–FY2025, year ended 31 December.  
`disclosure_date`: 2026-04-16 for the FY2025 20-F.  
`accessed_date`: 2026-11-30.  
`sources_last_checked`: 2026-11-30.

## Numbered sources

| ID | Source title | Publisher / filing | `disclosure_date` | `accessed_date` | Primary? | Supports |
|---|---|---|---|---|---|---|
| S001 | [Vipshop Holdings Limited 2025 Form 20-F](https://www.sec.gov/Archives/edgar/data/1529192/000110465926044015/vips-20251231x20f.htm) | SEC EDGAR; accession 0001104659-26-044015; primary document `vips-20251231x20f.htm` | 2026-04-16 | 2026-11-30 | Yes | C001–C012 |
| S002 | [SEC XBRL companyfacts for CIK 1529192](https://data.sec.gov/api/xbrl/companyfacts/CIK0001529192.json) | SEC; machine-readable representation of filings | Continuous, values cited from 2026-04-16 filing | 2026-11-30 | Yes — same filing, machine-readable cross-check | C001–C008, C010 |
| S003 | [SEC submissions metadata for CIK 1529192](https://data.sec.gov/submissions/CIK0001529192.json) | SEC | Continuous | 2026-11-30 | Yes — identity/exchange metadata | C012 |

## Claim → source map

| Claim ID | Claim | Value Type | Statement Class | Evidence Gap | Source ID | Note |
|---|---|---|---|---|
| C001 | FY2025 revenue = CNY 105,919.546m; FY2024 = CNY 108,420.832m | Disclosed | Verified Fact | Closed | S001, S002 | `us-gaap:RevenueFromContractWithCustomerExcludingAssessedTax`; consolidated |
| C002 | FY2025 net trade receivables = CNY 889.220m; FY2024 = CNY 915.158m | Disclosed | Verified Fact | Closed | S001, S002 | `us-gaap:AccountsReceivableNetCurrent` |
| C003 | Revenue growth = −2.3%; receivable growth = −2.8%; gap = −0.5 pp | Derived | Verified Fact | Closed | S001, S002 | Formula in `../calculations.py` |
| C004 | FY2025 operating cash flow = CNY 7,454.245m | Disclosed | Verified Fact | Closed | S001, S002 | `us-gaap:NetCashProvidedByUsedInOperatingActivities` |
| C005 | FY2025 net profit = CNY 7,242.490m | Disclosed | Verified Fact | Closed | S001, S002 | `us-gaap:NetIncomeLoss` |
| C006 | OCF / net profit = 1.03 | Derived | Verified Fact | Closed | S001, S002 | Formula in `../calculations.py` |
| C007 | Selected Working-Capital Days Proxy (Two Annual Observations) = −45.1d to −36.2d | Derived | Analytical Hypothesis | Closed | S001, S002 | Inventory-inclusive Proxy; two-year average-balance proxy for DSO + DIO − DPO |
| C008 | Partial historical net liquidity = CNY 22,318.628m | Derived | Verified Fact | Closed | S001, S002 | Cash + short-term investments − short-term loans − operating lease liabilities |
| C009 | Company states cash, equivalents and anticipated cash flows are sufficient for working-capital requirements | Disclosed | Company Claim | Closed | S001 | Statement verified; assertion not independently verified |
| C010 | No uncollectible rate is supplied by default; an optional rate is an ASSUMPTION, not disclosed data | Assumption | Analytical Hypothesis | Closed | S001, S002; runtime input | Sensitivity is calculated only for a positive receivables deviation; this mechanical result does not establish actual uncollectibility, an allowance shortfall, EBITDA overstatement, or a QoE adjustment |
| C011 | Restricted cash of CNY 1,132.729m is excluded from the bridge | Disclosed | Verified Fact | Closed | S001, S002 | Treatment recorded explicitly |
| C012 | Vipshop is listed on NYSE under ticker VIPS and files 20-F | Disclosed | Verified Fact | Closed | S003 | SEC submissions metadata |

## Conflicts and limitations

| Topic | Source A | Source B | Treatment |
|---|---|---|---|
| Revenue translation | CNY reporting currency | USD convenience translation | Use CNY for all calculations and comparisons; do not mix currencies |
| Debt-like items | No long-term debt on selected balance sheet | Contractual obligations include short-term debt and leases | Use balance-sheet balances; contractual obligations are not treated as closing adjustments |
| EBITDA | Not selected as a reported line | No comparable XBRL input | Left blank; no EBITDA proxy asserted |

## Evidence gaps

| Gap ID | Missing item | Source needed | Status |
|---|---|---|---|
| GAP-01 | Post-period cash collections | Collection records after 2025-12-31 | Open |
| GAP-02 | Customer-level trade-receivable ageing | Internal aged schedule | Open |
| GAP-03 | Shareholder loans and accrued interest detail | Related-party and debt note detail | Open |
| GAP-04 | Seasonality and excluded items for a transaction NWC peg | SPA / transaction agreement | Not available by design |

## Integrity notes

- SEC XBRL companyfacts is a machine-readable representation of the same filing, not independent corroboration.
- The Selected Working-Capital Days Proxy (Two Annual Observations) is historical and is not a transaction peg.
- No fraud, misstatement or investment conclusion is asserted.
- The bridge is historical and is not a closing net-debt adjustment.
