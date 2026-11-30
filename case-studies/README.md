# BII Case Studies — Applied Methodology Demonstrations

This directory demonstrates the **Business & Investment Intelligence methodology applied to real, publicly documented situations**. It answers: *how does the analysis actually run, with traceable inputs, reproducible calculations, and explicit boundaries?*

## Relationship to the AI-Native Business Casebook

| Asset | Question it answers | What it supplies |
|---|---|---|
| **BII `case-studies/`** (this directory) | *How to analyze* with the BII method | Reproducible calculations, evidence registers, boundary statements |
| [AI-Native Business Casebook](https://github.com/AlfredQianQian/ai-native-business-casebook) | *What to analyze* — real companies, business models, economics | Researched company cases, taxonomy, cross-case analysis |

The two are complementary, not duplicative. A Casebook case describes a company and its economics. A BII case study shows the **analytical procedure** applied to public evidence, with every derived number recomputable.

## Evidence standard

All cases here use the canonical [Evidence Standard](../docs/evidence-standard.md): three statement classes (Verified Facts / Company Claims / Analytical Hypotheses) plus an independent **evidence-gap register** for Unknowns, with five distinct date semantics. The Casebook uses the same definition.

**Boundary rule for public-information cases:** a screening based on annual reports and filings is **not** a full due diligence. It cannot produce a transaction NWC peg, a closing adjustment, a verified sustainable EBITDA, or a conclusion of misstatement. See `01-public-company-qoe/` for the explicit boundary list.

## Planned cases

| # | Case | Status | Core method demonstrated |
|---|---|---|---|
| 01 | `01-public-company-qoe/` — Public-Information-Based QoE Screening | Template ready; target not yet selected | Six-part output standard, receivables/revenue gap, NWC indicative range, historical net debt, unquantifiable branch |
| 02 | `02-pharmaceutical-commercialization/` — Pharmaceutical commercialization | Planned | Channel governance, patient management, commercialization efficiency |
| 03 | `03-marketplace-saas-unit-economics/` — Marketplace / SaaS unit economics | Planned | CAC, LTV, contribution margin, retention, revenue quality |

Case 01 is built first because its figures can be independently checked against audited filings, it exercises the financial-analysis core of the skill, and its `calculations.py` can later supply test material for the benchmark.

## Directory conventions

Each case directory follows this structure where applicable:

```
01-public-company-qoe/
├── case.md              # The analysis, six-part findings, boundaries, falsifiability
├── source-register.md   # Numbered sources with claim IDs and Supports back-references
├── financial-data.csv   # Extracted figures with source/period/currency/unit/class tags
├── calculations.py      # Recomputes every derived figure from the CSV; no hard-coded results
└── charts/              # Generated visuals, with the generating command recorded
```

Cases 02 and 03 begin with `case.md` and `source-register.md`; data and calculation files are added as primary sources are verified.

## Integrity rules

- No fabricated figures, sources, or company names. Missing data is "not disclosed / to be verified".
- No real-company allegation of fraud or misstatement; a divergence is a risk signal requiring investigation.
- No improvement or benchmark claim sourced from these cases until a recorded experiment exists.
- All worked figures must be traceable to a source ID in `source-register.md`.
- Case status and source-check dates follow the canonical date semantics; a rewrite is not a re-check.

## Selection

Target selection uses [`selection-criteria.md`](selection-criteria.md). No company is selected yet.
