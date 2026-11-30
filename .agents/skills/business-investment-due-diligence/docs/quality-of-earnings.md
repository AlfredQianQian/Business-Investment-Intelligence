---
title: "Quality of Earnings (QoE) in Financial Due Diligence"
description: "How to identify the gap between reported EBITDA and sustainable EBITDA, with adjustment categories, a reproducible bridge calculation, and explicit limits on what can be concluded."
status: published
published: "2026-11-30"
version: "1.1"
source_version: "1.1.4"
---

# Quality of Earnings (QoE) in Financial Due Diligence

**Question answered:** *How should an AI agent assess quality of earnings during financial due diligence?*

Quality of Earnings (QoE) is an assessment of whether reported earnings are recurring, cash-backed, and attributable to the operating business. Its objective is a defensible sustainable earnings base for pricing and deal structuring. It is not a restatement of accounts and not an audit opinion.

The practical problem QoE solves is that reported EBITDA is a defined accounting number, not an economic one. It can include disposal gains, government grants, related-party pricing, and costs that were never recorded. A buyer who prices on reported EBITDA without testing these items is pricing on a number that may not repeat.

## Reported EBITDA versus adjusted or sustainable EBITDA

| | Reported EBITDA | Adjusted / sustainable EBITDA |
|---|---|---|
| Source | The figure disclosed by the company | Reported EBITDA plus itemised adjustments |
| Definition | Set by the company's reporting policy | Set by the analyst, with each adjustment documented |
| Reliability | Verifiable against the filing | Depends on the quality of the adjustment evidence |
| Use | Starting point | Pricing basis and deal-structuring input |

"Adjusted EBITDA" is meaningless without an itemised bridge. A single adjustment figure with no components cannot be reviewed, challenged, or reversed. The required output is a bridge table: **reported EBITDA → itemised adjustments → sustainable EBITDA**, where each adjustment links to a six-part finding in the [Evidence Output Standard](evidence-based-analysis.md).

## Adjustment taxonomy

Adjustments fall into three groups. Each answers a different question.

**1. Remove non-recurring gains.** Disposal gains, government grants, fair-value changes, and litigation settlements. The diagnostic question: would this item recur in the same form in the forecast period? If not, it does not belong in a sustainable earnings base.

**2. Restate related-party transactions at arm's length.** Transactions with shareholders, affiliates, or entities controlled by the same parties. The diagnostic question: would an unrelated counterparty have agreed the same price and terms? Any restatement must state the benchmark basis.

**3. Add back missing recurring costs.** Social insurance, environmental compliance, warranties, share-based compensation, and maintenance capital expenditure. The diagnostic question: is a real recurring cost of operating the business absent from reported EBITDA? If so, reported earnings are overstated regardless of whether the accounting is technically correct.

## Diagnostic checks that feed the bridge

**Receivables and revenue recognition.** Compare receivables growth with revenue growth for the same period and entity. A material divergence is a red-flag trigger requiring investigation, not a conclusion. Verify against post-period collections; where those are unavailable, withhold the adjustment. Examine cut-off, premature recognition, and the share of related-party revenue.

**Revenue quality.** Separate volume from price or ASP growth. For a subscription business, separate new customers, expansion, and price increases; for manufacturing, shipments from ASP. Determine the recurring revenue share and its trend, and the top-five customer concentration. These checks are described in [Business Model Assessment](business-model-assessment.md) and [Industry-Specific Metrics](industry-specific-analysis.md).

**One-off gains and fair-value items.** Identify each item, its amount, its cash consequence, and whether a comparable item appeared in prior periods.

**Related-party flows.** Map transactions, loans, and payments made on behalf of the company. Funds occupancy hidden in other receivables and interest-free shareholder loans are common sources of understated cost.

**Cost completeness.** Check whether social insurance, environmental obligations, warranty provisions, and maintenance capex are fully reflected. An understated cost base produces the same economic error as an overstated revenue line.

**Red-flag thresholds as triage.** The framework uses screening signals — for example, receivables growth exceeding revenue growth by more than 15 percentage points for two consecutive periods, or operating cash flow below 0.7× net profit for two consecutive years. These are triggers for dedicated review, **not** accounting standards, pass/fail tests, or evidence of misstatement. A breach means investigate; no breach does not clear the item. Interpret each signal against the business model and document the industry norm and its source.

## From anomaly to adjustment

An anomalous figure becomes an adjustment only after it is written in the six-part structure. Consider the illustrative case below. All figures are **hypothetical**.

> **Finding.** Receivables grew 27.6% in FY2024 against revenue growth of 12.7%, a gap of 14.9 percentage points, while operating cash flow fell to RMB 16.1m.
>
> **Evidence.** FY2024 financial statements, consolidated, RMB. Receivables RMB 97.5m; revenue RMB 76.4m.
>
> **Analysis.** The divergence is consistent with either premature recognition or deterioration in collection. Both are material to the sustainability of reported earnings.
>
> **Risk Level.** High.
>
> **Financial Impact.** Excess receivables = RMB 97.5m − (RMB 76.4m × 1.127) = RMB 11.4m. At an explicitly assumed 15% uncollectible rate, the Illustrative Receivables Loss Sensitivity is approximately RMB 1.7m. This mechanical sensitivity does not establish actual uncollectibility, an allowance shortfall, EBITDA overstatement, or a QoE adjustment. The 15% is an assumption, not disclosed data.
>
> **Recommendation.** Make a post-period collection test a completion condition; price with a holdback or indemnity. Do not record an EBITDA adjustment until ageing and collection results are verified.

The arithmetic is reproducible: the reader can substitute a different assumption without discarding the screening observation.

## Complete bridge structure

A bridge presents the reconciled result in one table. Using the hypothetical figures above, with additional illustrative adjustments:

| Line | Effect on EBITDA | Basis |
|---|---|---|
| Reported EBITDA | starting point | FY2024 statements, RMB, consolidated |
| Less: non-recurring disposal gain | negative | itemised from statement notes |
| Illustrative Receivables Loss Sensitivity (scenario only; excluded from bridge) | n/a | 15% assumption; not an adjustment |
| Add: missing social-insurance cost | negative to sustainable EBITDA | compliance review; source required |
| Add: understated maintenance capex | negative to sustainable EBITDA | asset condition review |
| **Sustainable EBITDA** | **result** | each line traceable to a finding |

The table does not create the analysis; it compresses findings already written in full. No line may appear without a source and a finding.

## When quantification is not supportable

If post-period collections, the receivables age profile, contract terms, or an arm's-length benchmark are missing, the correct output is:

> "Not reasonably quantifiable based on available evidence. Post-period collection records and a customer-level ageing schedule were not provided; the uncollectible proportion cannot therefore be estimated and no EBITDA adjustment should be made. Follow-up diligence: obtain collection records through completion and the ageing schedule, then recompute."

Conclusions that must be withheld in that situation: the EBITDA adjustment amount, any corresponding price reduction, and any assertion of systematic revenue inflation. Writing "approximately" in front of an invented figure does not make it supportable.

## Limitations

- QoE relies on the completeness of supplied data. A bridge is a framework filled with independent estimates, not a computed result produced by a tool.
- Adjustments are judgements. They must be reversible by exposing the source and formula behind each line.
- Red-flag thresholds are screening indicators. The absence of a signal is not evidence of absence of risk.
- A QoE assessment is not fraud detection and not an audit opinion. It does not establish legal compliance.
- No measured accuracy improvement or cross-model benchmark for this procedure has been published.

## Sources and version

Canonical implementation: `references/03_financial_deep_dive.md` §1 (revenue quality), §4 (red flags and thresholds), §5 (QoE normalisation adjustments); `references/04_data_discipline.md` §4 (Evidence Output Standard). Illustrative figures from `examples/sample_financial_data.json`, `examples/sample_investment_memo.md`, and the README demo extract. Methodology source version: v1.1.4.

Companion pages: [Evidence-Based Analysis](evidence-based-analysis.md) · [Working Capital & Net Debt](working-capital-and-net-debt.md) · [Valuation Methodology](valuation-methodology.md)
