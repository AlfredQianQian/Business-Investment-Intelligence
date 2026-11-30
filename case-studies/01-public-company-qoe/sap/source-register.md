# Source Register — SAP SE Public-Information QoE Screening

> **Status: ACTIVE.** All source IDs cited in `case.md` and `financial-data.csv` are listed here. Date semantics follow the canonical [Evidence Standard](../../../docs/evidence-standard.md).

## Evidence standard

All reported figures are **Verified Facts** as filed. Value Type and Statement Class are recorded as separate columns. No company statement is treated as verification of the underlying capability. Unknowns are kept in a separate gap register.

`event_period`: FY2023–FY2025, year ended 31 December.  
`disclosure_date`: 2026-02-26 for the FY2025 20-F.  
`accessed_date`: 2026-11-30.  
`sources_last_checked`: 2026-11-30.

## Numbered sources

| ID | Source title | Publisher / filing | `disclosure_date` | `accessed_date` | Primary? | Supports |
|---|---|---|---|---|---|---|
| S001 | [SAP SE 2025 Form 20-F](https://www.sec.gov/Archives/edgar/data/1000184/000110465926020058/sap-20251231x20f.htm) | SEC EDGAR; accession 0001104659-26-020058; primary document `sap-20251231x20f.htm` | 2026-02-26 | 2026-11-30 | Yes | C001–C011 |
| S002 | [SEC XBRL companyfacts for CIK 1000184](https://data.sec.gov/api/xbrl/companyfacts/CIK0001000184.json) | SEC; machine-readable representation of filings | Continuous, values cited from 2026-02-26 filing | 2026-11-30 | Yes — same filing, machine-readable cross-check | C001–C008, C010 |
| S003 | [SEC submissions metadata for CIK 1000184](https://data.sec.gov/submissions/CIK0001000184.json) | SEC | Continuous | 2026-11-30 | Yes — identity/exchange metadata | C011 |

## Claim → source map

| Claim ID | Claim | Value Type | Statement Class | Evidence Gap | Source ID | Note |
|---|---|---|---|---|
| C001 | FY2025 revenue = EUR 36,800m; FY2024 = EUR 34,176m | Disclosed | Verified Fact | Closed | S001, S002 | `ifrs-full:Revenue`; consolidated |
| C002 | FY2025 current trade receivables = EUR 5,790m; FY2024 = EUR 6,231m | Disclosed | Verified Fact | Closed | S001, S002 | `ifrs-full:CurrentTradeReceivables` |
| C003 | Revenue growth = 7.7%; receivables growth = −7.1%; gap = −14.8 pp | Derived | Verified Fact | Closed | S001, S002 | Formula in `../calculations.py` |
| C004 | FY2025 operating cash flow = EUR 9,156m | Disclosed | Verified Fact | Closed | S001, S002 | `ifrs-full:CashFlowsFromUsedInOperatingActivities` |
| C005 | FY2025 profit = EUR 7,326m | Disclosed | Verified Fact | Closed | S001, S002 | `ifrs-full:ProfitLoss` |
| C006 | OCF / profit = 1.25 | Derived | Verified Fact | Closed | S001, S002 | Formula in `../calculations.py` |
| C007 | Selected Working-Capital Days Proxy (Two Annual Observations): −21.2d to −9.8d | Derived | Analytical Hypothesis | Closed | S001, S002 | Receivables + Payables Proxy; two-year average-balance proxy; inventory not separately disclosed |
| C008 | Historical net liquidity including leases = EUR 1,697m | Derived | Verified Fact | Closed | S001, S002 | Cash + current investments − financial debt − lease liabilities |
| C009 | SAP applies a simplified ECL approach using a provision matrix | Disclosed | Company Claim | Closed | S001 | Accounting-policy statement; not a verification of collection outcomes |
| C010 | No uncollectible rate is supplied by default; an optional rate is an ASSUMPTION, not disclosed data | Assumption | Analytical Hypothesis | Closed | S001, S002; runtime input | Sensitivity is calculated only for a positive receivables deviation; this mechanical result does not establish actual uncollectibility, an allowance shortfall, EBITDA overstatement, or a QoE adjustment |
| C011 | SAP SE is listed on NYSE under ticker SAP and files 20-F | Disclosed | Verified Fact | Closed | S003 | SEC submissions metadata |

## Conflicts and restatements

| Topic | Source A | Source B | Treatment |
|---|---|---|---|
| FY2023 OCF | 2023 20-F reported EUR 6,332m | 2025 20-F comparative restated to EUR 6,246m | Use the latest 20-F comparative; the restatement relates to cash-flow classification. Do not average. |
| FY2024 financial debt | 2024 20-F reported EUR 9,385m | 2025 20-F comparative EUR 9,385m | No conflict. |
| EBITDA | Not selected as a reported line | No comparable XBRL input | Left blank; no EBITDA proxy is asserted. |

## Evidence gaps

| Gap ID | Missing item | Source needed | Status |
|---|---|---|---|
| GAP-01 | Post-period cash collections | Collection records after 2025-12-31 | Open |
| GAP-02 | Customer-level trade-receivable ageing | Internal aged schedule | Open |
| GAP-03 | Separate inventory balance | Annual report note or internal schedule | Open / not applicable to software model as presented |
| GAP-04 | Shareholder loans and accrued interest detail | Financial-debt note detail | Open |

## Integrity notes

- SEC XBRL companyfacts is a machine-readable representation of the same filing, not independent corroboration.
- A negative receivables deviation is not interpreted as understatement.
- No fraud, misstatement or investment conclusion is asserted.
- The bridge is historical and is not a closing net-debt adjustment.
