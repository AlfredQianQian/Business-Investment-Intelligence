---
title: "Industry-Specific Metrics in Business Analysis"
description: "How to select metric sets by business model — SaaS, manufacturing, pharma, platforms, insurance brokerage, and asset-heavy businesses — and why a universal financial template fails."
status: published
published: "2026-11-30"
version: "1.1"
source_version: "1.1.2"
---

# Industry-Specific Metrics in Business Analysis

**Question answered:** *Which metrics should be used for a SaaS target versus a manufacturer, and why should a single universal financial template not be applied across business models?*

Metric selection follows business-model classification. Revenue recognition and cost structure differ fundamentally between a subscription business, a manufacturer, a marketplace, and an insurance broker. A ratio computed across those models compares unlike quantities. The first step is therefore to classify the target explicitly at intake; the second is to select the matching metric set; only then are common cash-flow and leverage measures added.

## Metric sets by business model

| Business model | Primary metrics | Diagnostic question |
|---|---|---|
| **SaaS / subscription** | ARR, NRR, gross and net churn, CAC payback, LTV/CAC, gross margin, deferred revenue, Rule of 40 | Is growth from new logos, expansion, or price? Is churn masked by gross-versus-net definitions? Is capitalised software cost inflating margin? |
| **Manufacturing** | ASP, volume, capacity utilisation, yield, DIO, DSO, capex intensity, depreciation burden, fixed/variable cost split | Is volume or price driving growth? Is capex being deferred? Does the cost base scale with the cycle? |
| **Pharma / life sciences** | Pipeline stage and probability of success, regulatory approvals, patent cliff, R&D capitalisation, commercialisation capability, sales-force productivity | How much revenue depends on a single asset or approval? Is R&D capitalised aggressively? Is the sales infrastructure in place? |
| **Internet platform / marketplace** | Take rate, GMV, retention / repeat rate, CAC, contribution margin per order, unit economics, network effects, regulatory exposure | Is growth bought through subsidies? Is take rate sustainable? Are network effects real or asserted? |
| **Insurance brokerage** | Premium volume, commission rate, renewal / persistence rate, channel cost, lapse ratio, regulatory capital | Is commission revenue recurring or one-off? Are renewals stable? Is channel cost rising faster than premium? |
| **General / asset-heavy** | ROIC, asset turnover, leverage, interest coverage, maintenance vs. growth capex, collateral headroom | Is return driven by operations or leverage? What is the true maintenance capex requirement? |

These sets prioritise the model-specific view; they do not replace the common checklist in `references/02_financial_checklist.md` or the deep-dive framework in `references/03_financial_deep_dive.md`. A strong ARR trend does not offset weak cash conversion, and high capacity utilisation does not offset hidden maintenance capex.

## Using the sets

1. At intake, classify the target into one or more models and state the classification explicitly.
2. At the financial stages, prioritise the listed metrics alongside the universal checklist.
3. Where a metric is not disclosed, write "not disclosed / to be verified". Do not infer it from a comparable without labelling the inference as a derived figure.
4. Reconcile the model-specific view with the universal analysis.

Where a target spans multiple models, analyse each material segment separately before consolidating. Do not average ratios across incompatible revenue-recognition structures.

## Threshold caveat

The quantitative red-flag thresholds in the framework are **screening indicators for initial triage, not universal accounting or investment standards**. They are deliberately simple triggers that call for deeper work. They are not pass/fail tests and not conclusions.

- A threshold breach means **investigate**, not **reject**. A company may legitimately exceed it because of its business model, growth stage, or industry structure.
- A threshold that is not breached does not clear the item. Absence of a signal is not evidence of absence of risk.
- Reinterpret thresholds in light of the business model. Receivables growth naturally outpaces revenue in a fast-growing subscription business with annual prepayments; high inventory days may be normal in pharma; low reported margins are structural in a marketplace that recognises revenue net.
- Document the industry norm used, its source, and why the target's deviation is or is not justified. Carry the result into the six-part evidence structure described in [Evidence-Based Analysis](evidence-based-analysis.md).

## Peer benchmarking worksheet

The metric sets are designed to be copied into a comparison table, not merely read. Use one row per metric, selecting rows from the target's model set plus common cash-flow and leverage measures:

| Metric | Definition / period | Target | Peer A | Peer B | Industry norm | Source + date | Verdict |
|---|---|---|---|---|---|---|---|
| *e.g. NRR* | *TTM, gross retention excluded* | *not disclosed* | *118%* | *106%* | *110–120% (source X)* | *Peer A filing, FY2025* | *Not comparable* |

Rules for filling it in:

1. **Fix the definition before reading any number.** "ARR", "take rate", "capacity utilisation", and "renewal rate" differ between companies. Write the definition and period in the second column and apply it to every peer.
2. **Align period, currency, and unit.** Trailing twelve months against fiscal year, consolidated against segment, or RMB against USD makes the row non-comparable. Label it rather than converting silently.
3. **Use "not disclosed / to be verified" instead of a blank.** A blank is easily mistaken for zero or for an omitted check.
4. **Separate disclosed, derived, and assumed values.** Mark derived figures with the formula and assumptions with the input used. The norm column must always name its source and date.
5. **Use only these verdicts:** `Better`, `In line`, `Weaker`, `Not comparable`. Do not write a verdict where the target value is undisclosed or definitions differ.
6. **Carry the row into the six-part evidence structure.** A benchmark gap is a Finding only once the norm's source, the target's definition, and the cash-flow or valuation consequence are stated.

The worksheet is a selection and presentation device, not a source of industry norms. It supplies no benchmark values; every norm must be sourced independently.

## Cross-model comparison

When a peer set mixes models or a target spans them: do not average ratios; compare each segment against peers with the same revenue-recognition and cost structure; state the comparison basis explicitly; and flag any conclusion that depends on a cross-model comparison as lower confidence.

## Sources and version

Canonical implementation: `references/06_industry_playbook.md` §1–5; `references/01_industry_business.md` §4a (data inputs and quantified industry conclusions). Methodology source version: v1.1.2.

Companion pages: [Business Model Assessment](business-model-assessment.md) · [Six-Stage Analysis](six-stage-analysis.md) · [Limitations & Risk Boundaries](limitations-and-risk-boundaries.md)
