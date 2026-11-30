# BII Case Studies — Applied Methodology Demonstrations

This directory demonstrates the **Business & Investment Intelligence methodology applied to real, publicly documented situations**. It answers: *how does the analysis actually run, with traceable inputs, reproducible calculations, and explicit boundaries?*

## Scope split with the AI-Native Business Casebook

| Asset | Entity type | Question it answers |
|---|---|---|
| **BII `case-studies/`** (this directory) | Listed and established companies analysed from public filings | How to apply the BII method to financial evidence, with reproducible calculations and explicit boundaries |
| [AI-Native Business Casebook](https://github.com/AlfredQianQian/ai-native-business-casebook) | AI-native startups, one-person companies, and small-team ventures | How an emerging business model works and whether it can scale |

The Casebook is a separate startup-stage research project. It is not this skill's applied-case layer and it is not a database beneath BII. Both projects use the same Evidence Standard, but they study different company populations and evidence environments.

## Evidence standard

All cases here use the canonical [Evidence Standard](../docs/evidence-standard.md): three statement classes (Verified Facts / Company Claims / Analytical Hypotheses) plus an independent **evidence-gap register** for Unknowns, with five distinct date semantics. The Casebook uses the same definition.

**Boundary rule for public-information cases:** a screening based on annual reports and filings is **not** a full due diligence. It cannot produce a transaction NWC peg, a closing adjustment, a verified sustainable EBITDA, or a conclusion of misstatement. See `01-public-company-qoe/` for the explicit boundary list.

## Active and planned cases

| # | Case | Status | Core method demonstrated |
|---|---|---|---|
| 01 | `01-public-company-qoe/` — Public-Information-Based QoE Screening | **Completed for three NYSE-listed companies**: SAP SE, Lemonade, Inc., Vipshop Holdings Limited | Screening read, risk register, six-part output standard, receivables/revenue gap, Selected Working-Capital Days Proxy (Two Annual Observations), historical net liquidity, unquantifiable branch |
| 02 | `02-pharmaceutical-commercialization/` — Pharmaceutical commercialization | Planned | Channel governance, patient management, commercialization efficiency |
| 03 | `03-marketplace-saas-unit-economics/` — Marketplace / SaaS unit economics | Planned | CAC, LTV, contribution margin, retention, revenue quality |

Case 01 mixes IFRS and US GAAP, SaaS, insurance and platform economics, and positive and negative revenue growth. Its figures can be independently checked against audited SEC filings, and its `calculations.py` can later supply test material for the benchmark.

## Directory conventions

Each case directory follows this structure where applicable:

```
01-public-company-qoe/
├── case.md              # Cross-company synthesis and selection record
├── calculations.py      # Shared recomputation engine; no hard-coded results
├── case-template.md     # Preserved blank template for future cases
├── sap/                 # case.md, source-register.md, financial-data.csv
├── lemonade/            # case.md, source-register.md, financial-data.csv
├── vipshop/             # case.md, source-register.md, financial-data.csv
└── charts/              # Reserved for generated visuals
```

Cases 02 and 03 begin with `case.md` and `source-register.md`; data and calculation files are added as primary sources are verified.

## Integrity rules

- No fabricated figures, sources, or company names. Missing data is "not disclosed / to be verified".
- No real-company allegation of fraud or misstatement; a divergence is a risk signal requiring investigation.
- No improvement or benchmark claim sourced from these cases until a recorded experiment exists.
- All worked figures must be traceable to a source ID in `source-register.md`.
- `../tests/test_case_calculations.py` recomputes every case and checks the printed figures against the values stated in `case.md`; GitHub Actions runs it on push and pull request.
- Case status and source-check dates follow the canonical date semantics; a rewrite is not a re-check.

## Selection

Target selection uses [`selection-criteria.md`](selection-criteria.md). The completed candidate record and scores are in that file; the selected set is SAP SE, Lemonade, Inc. and Vipshop Holdings Limited.
