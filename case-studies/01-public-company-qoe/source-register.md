# Source Register — [Company] Public-Information QoE Screening

> **Status: TEMPLATE.** Every source ID used in `case.md` and `financial-data.csv` must appear here with a retrievable reference. Do not publish with placeholders.

## Evidence standard

Sources are classified by the canonical [Evidence Standard](../../docs/evidence-standard.md): Verified Facts / Company Claims / Analytical Hypotheses, with an independent gap register. Date semantics follow the five-field definition: `event_period`, `disclosure_date`, `accessed_date`, `sources_last_checked`, `case_created`/`case_updated`.

## Numbered sources

| ID | Source title | Publisher / filing | `disclosure_date` | `accessed_date` | Primary? | Supports (claim IDs) |
|---|---|---|---|---|---|---|
| S001 | [Annual report — FY20XX] | [Exchange / issuer] | [YYYY-MM-DD] | [YYYY-MM-DD] | Yes | C001, C002 |
| S002 | [Receivables note / annex] | [same report, note X] | [YYYY-MM-DD] | [YYYY-MM-DD] | Yes | C003 |
| S003 | [Cash-flow statement] | [same report] | [YYYY-MM-DD] | [YYYY-MM-DD] | Yes | C004 |
| S004 | [Regulator disclosure / announcement] | [regulator] | [YYYY-MM-DD] | [YYYY-MM-DD] | Yes | C005 |
| S005 | [Secondary article — if used] | [outlet] | [YYYY-MM-DD] | [YYYY-MM-DD] | No — flag "secondary / to be verified" | C00X |

## Claim → source map

| Claim ID | Claim | Statement class | Source ID | Note |
|---|---|---|---|---|
| C001 | [e.g. FY2024 revenue = X] | Verified Fact | S001 | Consolidated, RMB m |
| C002 | [e.g. FY2024 trade receivables = Y] | Verified Fact | S001 | Note X |
| C003 | [derived: receivables growth − revenue growth = Z pp] | Derived (formula in `calculations.py`) | S001, S002 | Formula recorded |
| C004 | [company statement about collection capability] | Company Claim | S001 | Statement verified; capability not |
| C005 | [our inference about cause] | Analytical Hypothesis | S001–S004 | Falsifier in case.md §6 |

## Conflicts

| Topic | Source A | Source B | Treatment |
|---|---|---|---|
| [e.g. reported growth figure] | [value + source] | [value + source] | Shown side by side; not averaged |

## Evidence gaps (link to case.md §5)

| Gap ID | Missing item | Source needed | Status |
|---|---|---|---|
| GAP-01 | Post-period collections | [specific document] | Open |
| GAP-02 | Customer-level AR ageing | [specific note] | Open |

## Integrity notes

- Confirming a company page states a number verifies the **statement**, not the underlying capability.
- No figure is entered into `financial-data.csv` without a source ID here.
- Secondary sources are flagged and never used where a primary filing exists.
- Record the exact URL or accession path for each source so a reader can retrieve it.
