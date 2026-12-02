---
title: "Target Selection Criteria — Public-Information QoE Screening"
description: "How to choose listed companies for the BII public-company case set: disclosure completeness, data comparability, analytical teaching value, and reproducibility."
status: active
version: "1.0"
---

# Target Selection Criteria — Public-Information QoE Screening

**Purpose:** select listed companies for `01-public-company-qoe` so that the case is independently verifiable, reproducible, and genuinely tests the BII methodology — rather than being a narrative that happens to contain financial figures.

**Naming discipline:** this case is a **Public-Information-Based Quality of Earnings Screening**, not a Full QoE Due Diligence. Public filings do not provide the general ledger, transaction-level records, customer-level receivables ageing, post-period collections, revenue cut-off testing, or the underlying contracts. Any conclusion that would require those inputs must be withheld or recorded as an Unknown.

## 1. Mandatory gates (a candidate failing any one is excluded)

| Gate | Requirement | Why |
|---|---|---|
| **G1 — Listed and filed** | Listed on a regulated exchange with statutory annual reports publicly available | Ensures a primary source exists that a reader can independently retrieve |
| **G2 — Disclosure completeness** | At least 3 consecutive years of audited annual reports, including balance sheet, income statement, cash-flow statement, and notes | Required for trend analysis, NWC days, and the net-debt bridge |
| **G3 — Period and currency clarity** | Consistent fiscal year, stated reporting currency, consolidated scope disclosed | Period/Currency/Unit is a non-negotiable label in the Evidence Standard |
| **G4 — Receivables disclosure** | Trade receivables disclosed with an ageing note or impairment/provision note | Revenue-quality screening depends on receivables evidence, not inference |
| **G5 — No dependency on non-public data** | The entire screening must be executable from public documents alone | The case is a public demonstration; it cannot rely on a data room |
| **G6 — No live transaction context** | Not currently subject to an announced acquisition where a real SPA mechanism would be relevant | Prevents implying a real NWC peg or closing adjustment can be derived from filings |

## 2. Scoring factors (score 0–2 each; rank candidates by total)

| Factor | 0 | 1 | 2 |
|---|---|---|---|
| **F1 — Data granularity** | Headline figures only | Segment or product-line split | Segment split plus receivables ageing and related-party notes |
| **F2 — Analytical tension** | Clean, uncontroversial numbers | One detectable divergence | Receivables/revenue gap + OCF/profit divergence + related-party or one-off items |
| **F3 — Business-model clarity** | Conglomerate, multiple incompatible models | Single dominant model | Single model with a documented metric set in `references/06` |
| **F4 — Teaching value** | No transferable lesson | One reusable technique | Demonstrates the six-part output standard *and* the "not quantifiable" branch |
| **F5 — Reproducibility** | Figures scattered across sources | Figures in one annual report | Figures in one report with a machine-readable filing or consistent table structure |
| **F6 — Boundary demonstration** | Nothing to disclose | Minor caveats | Clear opportunity to show where public data cannot support a Full QoE conclusion |

**Selection rule:** pass all six gates first, then build a case set that covers different accounting frameworks, business models, growth directions, and quantifiability boundaries. A candidate is selected when it adds coverage the set does not already have. Where two candidates add similar coverage, prefer the higher F2 and F4 scores so the case exercises the methodology.

## 3. Explicit exclusions

- **No real-company allegation.** The case must not assert fraud, misstatement, or earnings manipulation. Receivables growth above revenue growth is a **risk signal**, not proof of a revenue-quality problem.
- **No full-diligence language.** Do not use "Full QoE", "closing NWC adjustment", "true peg", or "verified EBITDA". Use "screening", "indicative reference range", "historical bridge", and "sustainable-EBITDA bridge subject to assumptions".
- **No stock recommendation.** The case is a methodology demonstration; it does not rate a security or give investment advice.
- **No anonymous or inaccessible sources.** Every figure must trace to a document a reader can retrieve.

## 4. What the case set is designed to produce

1. A `financial-data.csv` containing only figures extracted from public filings, each tagged with source ID, period, currency, unit, and statement class.
2. A `calculations.py` that recomputes every derived figure from that CSV — no hard-coded results — and prints the formula used.
3. A `case.md` in which every material finding follows the six-part standard and every unquantifiable item is recorded as a GAP entry.
4. A `Selected Working-Capital Days Proxy (Two Annual Observations)` derived from historical data, labelled as Partial AR/AP, Inventory-inclusive, or Full Operating NWC according to the evidence. It is never presented as a transaction peg.
5. A historical net-debt bridge, with all debt-like items that cannot be confirmed from public data recorded as Unknowns.

## 5. Candidate record template

Record candidates below with a source and date. A candidate is not "selected" until all gates pass and scores are recorded.

| Candidate | Exchange / ticker | G1 | G2 | G3 | G4 | G5 | G6 | F1 | F2 | F3 | F4 | F5 | F6 | Total | Source + accessed date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SAP SE | NYSE: SAP | Pass | Pass | Pass | Pass | Pass | Pass | 2 | 1 | 2 | 2 | 2 | 2 | 11 | FY2025 20-F, accession 0001104659-26-020058; SEC submissions; accessed 2026-11-30 |
| Lemonade, Inc. | NYSE: LMND | Pass | Pass | Pass | Pass | Pass | Pass | 1 | 2 | 2 | 2 | 2 | 2 | 11 | FY2025 10-K, accession 0001691421-26-000016; SEC submissions; accessed 2026-11-30 |
| Vipshop Holdings Limited | NYSE: VIPS | Pass | Pass | Pass | Pass | Pass | Pass | 2 | 2 | 2 | 2 | 2 | 2 | 12 | FY2025 20-F, accession 0001104659-26-044015; SEC submissions; accessed 2026-11-30 |

**Current status:** all three candidates passed every mandatory gate and were selected on 2026-11-30. They are implemented as separate company screens under `01-public-company-qoe/`. Scores reflect the evidence actually available in the cited primary filings; no candidate was preferred because of a desired conclusion.

## Evidence boundary

This selection standard uses the canonical [Evidence Standard](../docs/evidence-standard.md): three statement classes, separate Value Type and Statement Class fields, and an independent evidence-gap register, with distinct date semantics. Source version: BII v1.1.9.
