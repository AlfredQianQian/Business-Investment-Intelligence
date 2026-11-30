# Source Register — Lemonade, Inc. Public-Information QoE Screening

> **Status: ACTIVE.** All source IDs cited in `case.md` and `financial-data.csv` are listed here. Date semantics follow the canonical [Evidence Standard](../../../docs/evidence-standard.md).

## Evidence standard

All reported figures are **Verified Facts** as filed. Value Type and Statement Class are recorded as separate columns. The premium-receivable allowance is a disclosed estimate; our inference about cash conversion is an **Analytical Hypothesis**. Unknowns are kept in a separate gap register.

`event_period`: FY2023–FY2025, year ended 31 December.  
`disclosure_date`: 2026-02-25 for the FY2025 10-K.  
`accessed_date`: 2026-11-30.  
`sources_last_checked`: 2026-11-30.

## Numbered sources

| ID | Source title | Publisher / filing | `disclosure_date` | `accessed_date` | Primary? | Supports |
|---|---|---|---|---|---|---|
| S001 | [Lemonade, Inc. 2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/1691421/000169142126000016/lmnd-20251231.htm) | SEC EDGAR; accession 0001691421-26-000016; primary document `lmnd-20251231.htm` | 2026-02-25 | 2026-11-30 | Yes | C001–C012 |
| S002 | [SEC XBRL companyfacts for CIK 1691421](https://data.sec.gov/api/xbrl/companyfacts/CIK0001691421.json) | SEC; machine-readable representation of filings | Continuous, values cited from 2026-02-25 filing | 2026-11-30 | Yes — same filing, machine-readable cross-check | C001–C008, C010 |
| S003 | [SEC submissions metadata for CIK 1691421](https://data.sec.gov/submissions/CIK0001691421.json) | SEC | Continuous | 2026-11-30 | Yes — identity/exchange metadata | C012 |

## Claim → source map

| Claim ID | Claim | Value Type | Statement Class | Evidence Gap | Source ID | Note |
|---|---|---|---|---|
| C001 | FY2025 revenue = USD 737.9m; FY2024 = USD 526.5m | Disclosed | Verified Fact | Closed | S001, S002 | `us-gaap:Revenues`; consolidated |
| C002 | FY2025 premiums receivable = USD 402.3m; FY2024 = USD 301.2m | Disclosed | Verified Fact | Closed | S001, S002 | `us-gaap:PremiumsReceivableAtCarryingValue` |
| C003 | Revenue growth = 40.2%; receivable growth = 33.6%; gap = −6.6 pp | Derived | Verified Fact | Closed | S001, S002 | Formula in `../calculations.py` |
| C004 | Premium-receivable allowance = USD 4.1m at 2025-12-31 | Disclosed | Verified Fact | Closed | S001, S002 | Disclosed accounting estimate |
| C005 | FY2025 operating cash outflow = USD 16.5m | Disclosed | Verified Fact | Closed | S001, S002 | `us-gaap:NetCashProvidedByUsedInOperatingActivities` |
| C006 | FY2025 net loss = USD 165.5m | Disclosed | Verified Fact | Closed | S001, S002 | `us-gaap:NetIncomeLoss` |
| C007 | OCF / net-loss magnitude = 0.10 | Derived | Verified Fact | Closed | S001, S002 | Not a conventional cash-conversion ratio |
| C008 | Partial historical net liquidity = USD 200.6m | Derived | Verified Fact | Closed | S001, S002 | Cash − line of credit − lease liabilities − accrued interest |
| C009 | Premium receivable is reported net of allowance; allowance review considers outstanding amounts, collection period and creditworthiness | Disclosed | Company Claim | Closed | S001 | Accounting-policy statement; capability not independently verified |
| C010 | No uncollectible rate is supplied by default; an optional rate is an ASSUMPTION, not disclosed data | Assumption | Analytical Hypothesis | Closed | S001, S002; runtime input | Sensitivity is calculated only for a positive receivables deviation; this mechanical result does not establish actual uncollectibility, an allowance shortfall, EBITDA overstatement, or a QoE adjustment |
| C011 | Working-capital day range is not quantifiable from the selected filing | Unknown | Evidence Gap Register | Open | S001 | No comparable cost-of-sales/inventory/trade-payable set |
| C012 | Lemonade, Inc. is listed on NYSE under ticker LMND and files 10-K | Disclosed | Verified Fact | Closed | S003 | SEC submissions metadata |

## Conflicts and limitations

| Topic | Source A | Source B | Treatment |
|---|---|---|---|
| Receivable allowance | USD 2.5m / 2.8m / 4.1m at 2023/2024/2025 | No independent collection-rate disclosure | Use disclosed allowance; do not infer an uncollectible rate |
| Cash-like investments | Investment portfolio disclosed | Not treated as cash-like in this conservative bridge | Excluded from bridge; recorded as a boundary |
| EBITDA | Not selected as a reported line | No comparable XBRL input | Left blank; no EBITDA proxy asserted |

## Evidence gaps

| Gap ID | Missing item | Source needed | Status |
|---|---|---|---|
| GAP-01 | Post-period premium collections | Collection records after 2025-12-31 | Open |
| GAP-02 | Policyholder-level premium-receivable ageing | Internal aged schedule | Open |
| GAP-03 | Comparable cost-of-sales, inventory and trade-payable balances | Insurance-specific operating schedule | Open / not applicable as presented |
| GAP-04 | Long-term debt and shareholder loans | Financing-agreement note detail | Open |

## Integrity notes

- SEC XBRL companyfacts is a machine-readable representation of the same filing, not independent corroboration.
- The premium-receivable allowance is not used as a disclosed uncollectible rate for the sensitivity.
- No fraud, misstatement or investment conclusion is asserted.
- The bridge is historical and is not a closing net-debt adjustment.
