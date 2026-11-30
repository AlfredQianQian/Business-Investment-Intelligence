---
title: "Non-Circular Valuation: DCF Discipline and Cross-Checks"
description: "How to estimate WACC, terminal growth, and cash flows independently, test robustness with a sensitivity table, and cross-check DCF against comparables and an asset-based value."
status: published
published: "2026-11-30"
version: "1.1"
source_version: "1.0.1"
---

# Non-Circular Valuation: DCF Discipline and Cross-Checks

**Question answered:** *How do you avoid circular reasoning in a DCF, and how should the result be tested?*

A discounted cash flow calculation is useful only if its inputs are independent of its output. If WACC or terminal growth is adjusted until the resulting enterprise value matches a desired number, the calculation no longer estimates value; it rationalises a decision already made. This is circular reasoning, and the methodology prohibits it explicitly.

## The circularity problem

Suppose a buyer wants a RMB 540m enterprise value. Raising the terminal growth rate or lowering WACC will produce that number. The resulting DCF appears rigorous — it has a model, a sensitivity table, and a value — but every input was selected to force the answer. The exercise contains no information the buyer did not already have.

The discipline that prevents this has three parts: estimate each input independently, compute the value from those inputs, and report a range that shows how sensitive the result is to uncertainty. If the resulting range does not contain the buyer's target, that is a finding, not a problem to be engineered away.

## Independent estimation rules

**WACC.** Estimate from capital structure, funding cost, and market risk. State the source of the risk-free rate, equity risk premium, beta, and cost of debt. If market data for a private target is unavailable, state the proxy used and the reason; do not select a WACC because it produces a convenient value.

**Terminal growth (g).** Estimate from long-run industry growth, inflation, and the mature state of the operations. A perpetuity growth rate that exceeds the long-run growth of the economy in which the business operates requires explicit justification. The mature-state constraint matters: a high-growth business at forecast year five should not automatically carry that growth into perpetuity.

**Cash-flow forecast.** Build the forecast independently of both discount-rate decisions. Start from the [QoE-adjusted EBITDA](quality-of-earnings.md) and the [normalised working capital](working-capital-and-net-debt.md) established in earlier stages, then state the growth, margin, capex intensity, OCF conversion, and working-capital change assumptions that produce the cash flows.

The order is fixed: inputs first, value second.

## The explicit forecast table

A valuation must contain a year-by-year table for the 3–5 year forecast period:

| Year | Revenue | EBITDA | OCF | Capex | FCF |
|---|---|---|---|---|---|

Each column carries its assumption: revenue growth, EBITDA margin, OCF conversion, capex as a percentage of revenue, and working-capital change. Scenario ranges are supplementary and cannot replace the explicit table. A valuation chapter that contains only "bear / base / bull ranges" has not performed the required analysis.

For the chart generator in this repository, `wacc` and `g` are entered as **fractions** (for example, `0.09`), not percentages. The script warns when values look like percentages. Units and the EV basis must be stated on the table itself.

## Sensitivity testing

Attach a WACC × g sensitivity table of at least 3×3. Its purpose is to show the range of values produced by reasonable uncertainty in the two most influential assumptions, and to reveal whether the investment conclusion depends on a narrow corner of that range.

A skeleton (illustrative, not a recommendation):

| WACC \ g | g₁ | g₂ | g₃ |
|---|---|---|---|
| WACC₁ | EV | EV | EV |
| WACC₂ | EV | EV | EV |
| WACC₃ | EV | EV | EV |

The table must state the EV basis (enterprise value, not equity value), the currency, and the units. A missing sensitivity table is treated as an incomplete valuation, not a stylistic omission.

## Three-method cross-check

A DCF is one estimate, not a conclusion. Cross-check it against two other approaches:

- **Comparable transactions.** EV / EBITDA multiples from the same industry, similar scale, and recent deals. State the control premium separately; mixing a control-price multiple with a minority value creates a hidden inconsistency.
- **Asset-based value (NAV).** Revalue tangible assets and separately assess the transferability of goodwill, concessions, and intangibles. In asset-heavy businesses this often sets a floor that a cash-flow method alone does not reveal.

Divergence between methods is reported, not hidden. If the DCF sits materially above the comparable range, the reason must be explained in terms of cash flows, not discount rates chosen after the fact.

## Reporting the conclusion

The investment memo states a rating, a valuation range, key risks, deal terms, and outstanding diligence questions. Two ranges must be kept distinct:

- the **DCF-only sensitivity span**, produced by the WACC × g table; and
- the **preliminary triangulated range**, which incorporates the cross-checks.

Presenting the triangulated range as if it were the DCF output — or vice versa — misstates the basis of the conclusion. In the repository's illustrative case, the DCF-only span is RMB 433–570m and the preliminary triangulated range is RMB 470–538m. All figures are **hypothetical**.

## When inputs cannot be estimated

If the inputs required for a defensible DCF are unavailable — no reliable funding cost, no basis for terminal growth, no forecastable cash flows — name the missing input and withhold the enterprise value conclusion. Do not substitute convenient assumptions and present the result as a range. A framework-level valuation with explicit gaps is more useful to a decision-maker than a precise-looking number built on invented inputs.

## Limitations

- This methodology does not compute a valuation autonomously. The scripts in the repository generate reports and charts from specifications; the inputs must be supplied or independently estimated.
- A sensitivity table shows mechanical sensitivity, not the probability of each scenario.
- Cross-checks reduce dependence on a single method; they do not prove correctness.
- The illustrative figures are hypothetical and describe no real company.
- No comparative accuracy of DCF versus other methods is claimed, and no cross-model benchmark of this procedure has been published.

## Sources and version

Canonical implementation: `SKILL.md` § Valuation Logic; `references/03_financial_deep_dive.md` §7 (FCF modelling, three-method cross-check, back-solving prohibition); `references/05_report_outline.md` (report skeleton and fraction warning); `references/07_investment_memo_template.md` §5–8. Illustrative ranges from `examples/sample_investment_memo.md`. Methodology source version: v1.0.1.

Companion pages: [Quality of Earnings](quality-of-earnings.md) · [Working Capital & Net Debt](working-capital-and-net-debt.md) · [Limitations & Risk Boundaries](limitations-and-risk-boundaries.md)
