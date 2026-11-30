# Source Registers — Public-Information QoE Screening Case Set

> **Status: ACTIVE.** Source registers are maintained per company so that every source ID remains local to the case that uses it. This file is the index only.

| Company | Source register | Primary annual report | Accession | `sources_last_checked` |
|---|---|---|---|---|
| SAP SE | [SAP source register](sap/source-register.md) | [FY2025 20-F](https://www.sec.gov/Archives/edgar/data/1000184/000110465926020058/sap-20251231x20f.htm) | 0001104659-26-020058 | 2026-11-30 |
| Lemonade, Inc. | [Lemonade source register](lemonade/source-register.md) | [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1691421/000169142126000016/lmnd-20251231.htm) | 0001691421-26-000016 | 2026-11-30 |
| Vipshop Holdings Limited | [Vipshop source register](vipshop/source-register.md) | [FY2025 20-F](https://www.sec.gov/Archives/edgar/data/1529192/000110465926044015/vips-20251231x20f.htm) | 0001104659-26-044015 | 2026-11-30 |

## Evidence standard

All company registers follow the canonical [Evidence Standard](../../docs/evidence-standard.md): Verified Facts / Company Claims / Analytical Hypotheses, plus an independent Unknowns register and distinct date semantics.

## Integrity notes

- SEC XBRL companyfacts endpoints are machine-readable representations of the same filing, not independent corroboration.
- All figures used in the component cases are in the company-level `financial-data.csv` files.
- No root-level placeholder data file is used; company-level files are the single source of numerical inputs.
