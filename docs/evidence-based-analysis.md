---
title: "Evidence-Based Analysis for AI Agents"
description: "How an AI agent separates disclosed data, derived figures, and assumptions, traces every material finding to a source, and declines conclusions the evidence cannot support."
status: published
published: "2026-11-30"
version: "1.1"
source_version: "1.1.9"
---

# Evidence-Based Analysis for AI Agents

**Question answered:** *How can an AI agent avoid fabricating financial figures and unsupported conclusions when assessing a company?*

The answer is a set of output constraints, not a prompt. An agent cannot be trusted to "be accurate" in the abstract. It can be required to show, for every material claim, what was observed, where the observation came from, what inference was drawn, how risky it is, what it does to value, and what should be done. If any of those six elements cannot be filled from available evidence, the agent must say so explicitly rather than complete the pattern with an invented number.

This page defines that discipline. It is the core of the Business & Investment Intelligence methodology and applies to every material finding — not only the final recommendation.

## The failure mode

A generic financial summary is fluent and unverifiable: "receivables grew faster than revenue, which is a risk." The sentence may be directionally correct, but it cannot be checked, priced, or acted on. It does not say which period, which currency, how much faster, whether the gap is material, what it does to earnings, or what a buyer should do about it.

The more serious failure is fabrication. When a required field is empty, language models tend to fill it with a plausible value. In financial due diligence a plausible value is worse than no value: it enters the valuation, gets repeated in the memo, and is treated as evidence by the next reader. The methodology therefore treats an unquantifiable field as a legitimate output, not a gap to be patched.

## The three data classes

Every number in an analysis must belong to exactly one of three classes. Mixing classes is the most common source of silent error.

| Class | Definition | Required label | Example sentence |
|---|---|---|---|
| **Disclosed data** | A figure stated in a source document | Source, period, currency, unit, consolidation scope | "FY2024 revenue was RMB 76.4m (FY2024 statements, consolidated, RMB, FY2024)." |
| **Derived figure** | A figure computed from disclosed data | The formula and the inputs used | "Excess receivables = RMB 97.5m − (RMB 76.4m × 1.127) = RMB 11.4m." |
| **Assumption** | An input chosen by the analyst, not observed | The basis for the choice and its uncertainty | "At an assumed 15% uncollectible rate, the illustrative receivables loss sensitivity is approximately RMB 1.7m. This mechanical result does not establish an allowance shortfall, EBITDA overstatement, or a QoE adjustment." |

These three data categories are one classification axis. They run alongside the three statement classes in the canonical [Evidence Standard](evidence-standard.md): Verified Fact, Company Claim and Analytical Hypothesis. A number can be a derived input and still support a Verified Fact when the arithmetic is reproducible. It becomes an Analytical Hypothesis when the calculation depends on a judgement about scope or cause. Evidence gap status is a third axis and is never written into `statement_class`.

The distinction matters because the axes carry different confidence. A disclosed figure can be verified against a filing. A derived figure can be recomputed. An assumption can only be defended, and must be labelled so a reviewer can replace it.

Two related rules apply before any number is compared:

- **Entity verification.** Confirm the legal entity, registration or listing code, subsidiary-to-parent relationship, and consolidation scope. Same-name companies and special-purpose vehicles are a recurring source of false comparisons.
- **Period verification.** Never compare a half-year report directly with a full year. Align cross-market statements on calendar quarters or trailing twelve months, or label the mismatch explicitly. State currency and unit for every figure.

## The six-part Evidence Output Standard

Every material finding is written in six parts. Tables may compress them into columns, but no field may be omitted.

1. **Finding** — what was observed. One sentence, specific, with the period attached.
2. **Evidence** — the data and its source, with period, currency, and unit. Prefer audited statements, filings, contracts, and data-room material. A public-search fallback must name the outlet and the date and be flagged "secondary / to be verified".
3. **Analysis** — why the evidence matters. This is the causal chain, not a restatement. "Receivables grew faster than revenue" is a finding; "the divergence suggests either premature recognition or collection deterioration" is analysis.
4. **Risk Level** — High / Medium / Low, classified consistently across the whole report. Inconsistent classification destroys comparability between findings.
5. **Financial Impact** — the quantified effect on EBITDA, free cash flow, working capital, or valuation. If the evidence does not support a defensible estimate, say so explicitly, name the missing data, explain why it blocks quantification, and state the follow-up diligence that would close the gap. The recommended wording is "Not reasonably quantifiable based on available evidence"; an equivalent statement in the output language is compliant.
6. **Recommendation** — the investment or management action, including the deal term where applicable: a post-period collection test as a completion condition, a holdback, an indemnity, a price adjustment, or a specific diligence request.

Apply the structure to risk-register entries, red-flag findings, and each major section conclusion. A finding without evidence or a stated impact is incomplete, even if the narrative around it is well written.

## Worked example: weak versus compliant

All figures below are **hypothetical** and illustrate format, not a real company.

> *Incomplete:* "Receivables grew faster than revenue, which is a risk."

> *Compliant:* "Receivables grew 27.6% in FY2024 against revenue growth of 12.7%, a gap of 14.9 percentage points, while operating cash flow fell to RMB 16.1m (source: FY2024 financial statements, consolidated, RMB). Excess receivables = RMB 97.5m − (RMB 76.4m × 1.127) = RMB 11.4m. At an explicitly assumed 15% uncollectible rate, the Illustrative Receivables Loss Sensitivity is approximately RMB 1.7m. This mechanical sensitivity does not establish actual uncollectibility, an allowance shortfall, EBITDA overstatement, or a QoE adjustment (**Risk Level: High; Financial Impact**). Require a post-period collection test as a completion condition, with a holdback or indemnity (**Recommendation**). The 15% rate is an assumption, not disclosed data. No EBITDA adjustment is recorded until ageing and collection evidence are verified."

The compliant version is five sentences longer, but it is checkable: the reader can recompute the gap, recompute the excess receivables, replace the assumption, and act on the recommendation.

## When quantification is not supportable

A defensible economic impact needs an input that links the observation to cash. If that input is missing, the correct output is a refusal plus a diligence request:

> "Not reasonably quantifiable based on available evidence. Post-period collection results and the year-end receivables age profile were not provided. Without them, the uncollectible proportion cannot be estimated and no EBITDA adjustment should be made. Follow-up diligence: obtain collection records through the completion date and a customer-level ageing schedule; recompute the adjustment before pricing."

This is not a failure of the method. It is the method preventing a fabricated adjustment from entering the price. Specific conclusions that must be withheld in this situation include the EBITDA adjustment amount, a corresponding price reduction, and any claim of systematic revenue inflation.

## Conflicting and lower-tier evidence

When two sources disagree, do not average them and do not silently choose the convenient one. Present both, prefer the higher-tier source — articles of association, audit report, exchange announcement, annual report, contract — and record the divergence explicitly. Where only secondary material is available, name the outlet and date and lower confidence on every conclusion that depends on it.

A figure that is not disclosed is written "not disclosed / source not covered, further verification required". It is never replaced by an estimate sourced from a comparable company unless that estimate is explicitly labelled as a derived figure with its basis stated.

## Proportionality

These rules are operating constraints, not a word quota. Report length and analytical depth scale with engagement scope, materiality, and available evidence. A targeted question may be answered correctly in one well-evidenced paragraph; a full due diligence engagement needs detailed sections with supporting tables. Benchmarks are never invented to fill space, and a universal ratio template is not applied across incompatible business models.

## Pre-output checklist

An agent can use the following before finalising any analysis:

1. Every figure has a source, period, currency, and unit — or is labelled "not disclosed".
2. Disclosed, derived, and assumed values are visibly distinguished.
3. Every material finding has all six parts.
4. No Financial Impact field contains an invented approximation.
5. Risk levels are used consistently across findings.
6. Entity, period, and consolidation scope have been verified.
7. Conflicting sources are recorded, not reconciled away.
8. Length matches the requested depth and the available evidence.

## Limitations

The standard structures claims; it does not verify them. An agent following every rule can still be wrong if the supplied documents are wrong or incomplete. It does not detect fraud, and it is not an audit opinion. No cross-model benchmark of the standard has been published, and no measured reduction in hallucination should be claimed. Its value is that errors become visible and revisable: a sourced figure can be checked, a formula can be recomputed, and an assumption can be replaced.

## Sources and version

Canonical implementation: `references/04_data_discipline.md` (data red lines §1, entity and period verification §2, narrative proportionality §3, Evidence Output Standard §4, analytical discipline §5), with routing and data-integrity rules in `SKILL.md`. All worked figures come from `examples/` and are hypothetical. Methodology source version: v1.1.9.

Companion pages: [Six-Stage Analysis](six-stage-analysis.md) · [Quality of Earnings](quality-of-earnings.md) · [Limitations & Risk Boundaries](limitations-and-risk-boundaries.md)
