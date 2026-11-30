---
title: "The Six-Stage Analysis Workflow"
description: "A stage-by-stage guide to commercial and financial due diligence, with depth-based routing that runs only the modules the question requires."
status: published
published: "2026-11-30"
version: "1.1"
source_version: "1.1.5"
---

# The Six-Stage Analysis Workflow

**Question answered:** *How do you conduct a systematic commercial and financial due diligence engagement, and when should stages be skipped?*

The workflow is a menu with routing rules, not a mandatory six-stage run. Running a full investment due diligence for a light industry scan wastes effort and produces findings the user did not ask for. Omitting intake on a targeted question produces findings with no verified entity, period, or evidence base. The first decision in any engagement is therefore depth.

## Depth-based routing

| Depth | User intent | Stages to run |
|---|---|---|
| **Light** | "Analyse this industry" / "Assess the business model" / competitor scan | 1 → 2 → 3 |
| **Medium** | "Financial health check" / "Review these figures" / "Quality of earnings" | 1 → 4 → 5 (valuation omitted unless requested) |
| **Full** | "Investment due diligence" / "Should we acquire this company" / "Investment memo" | 1 → 2 → 3 → 4 → 5 → 6 |
| **Targeted** | A specific question — receivables quality, net debt, red flags | 1 → relevant module in 4 or 5 → 6 only if a decision is requested |

State the chosen depth explicitly before starting. Do not run modules the user did not ask for, and do not silently skip a module the chosen depth requires. An agent that produces a full DCF in response to "check the earnings quality of these figures" has failed the routing rule even if the numbers are correct.

## Stage 1 — Company & Deal Intake

Collect the target, sector, purpose, transaction type, investment horizon, available data, and the specific question. Identify the **business model** and select the matching metric set from [Industry-Specific Metrics](industry-specific-analysis.md).

Output of this stage: a scoped question, a verified entity and period, and an evidence plan. If the target spans multiple business models, analyse each material segment separately before consolidating. Intake is the stage most often skipped, and skipping it is the most common cause of unreliable later work.

## Stage 2 — Industry Attractiveness

Apply PESTLE, SWOT, Porter's Five Forces, value-chain positioning, and profit-pool analysis. The rule that distinguishes this from a generic macro survey: every conclusion must land on a concrete effect on cash flows over the next 3–5 years, with market growth, margin trend, and concentration quantified where data allow.

Collect market size and growth, share by player, concentration ratios, pricing and capacity data, policy timelines, and upstream/downstream structure. Where a figure is not disclosed, write "not disclosed / to be verified" and downgrade confidence on any conclusion that depends on it. A narrative cannot substitute for a missing number.

Identify both mismatches: a good company in a bad industry, and a bad company in a good industry. These are the cases where industry analysis changes the decision.

## Stage 3 — Business Model Assessment

Examine business rules, forward and reverse chains, unit economics, revenue quality, moat sustainability, and customer and supplier concentration. A claimed business rule must be reconciled with what the statements show — a company claiming direct sales only while reporting large distributor rebates is a red flag, not a footnote. See [Business Model Assessment](business-model-assessment.md).

## Stage 4 — Financial Due Diligence

Perform an item-by-item review of assets, liabilities, revenue, cost, and expenses. Practitioner-level checks include title and transferability of assets, shareholder fund occupancy, implicit interest on shareholder loans, aged payables, and social-insurance compliance. See [Financial Due Diligence](financial-due-diligence.md).

This stage answers "what to check". Stage 5 answers "how to dig deeper".

## Stage 5 — Financial Deep Dive & Valuation

Decompose revenue, profitability, cash flow, and red flags; perform [Quality of Earnings](quality-of-earnings.md) normalisation; derive the [NWC peg and net debt bridge](working-capital-and-net-debt.md); build a 3–5 year free cash flow forecast; construct a DCF from independently estimated WACC and terminal growth; and cross-check with comparables and an asset-based value. The non-circular rules are detailed in [Valuation Methodology](valuation-methodology.md).

A Medium-depth engagement stops after QoE and cash-flow review unless valuation was requested. A Targeted engagement runs only the relevant module.

## Stage 6 — Investment Decision

Synthesise into an investment memo: rating, valuation range, key risks, deal terms, and outstanding diligence questions. The eight-part memo structure is specified in `references/07_investment_memo_template.md`. Two-perspective conclusions — investor view and operating-management view — avoid hedged language while acknowledging what remains unknown.

## Handling missing and conflicting evidence

When data is insufficient: name the missing item, state the conclusion it blocks, and stop. A reasonable proxy may be used only if labelled as a derived figure, with its basis stated and confidence downgraded. Where sources conflict, present both, prefer the higher tier, and record the divergence. This rule applies at every stage and is described fully in [Evidence-Based Analysis](evidence-based-analysis.md).

## Common failure modes

- **Circular valuation** — parameters reverse-engineered to reproduce a pre-set enterprise value.
- **Missing sensitivity table** — the valuation chapter lacks a WACC × g table of at least 3×3 with units and EV basis.
- **Scenario-only cash-flow forecast** — no explicit year-by-year table of revenue, EBITDA, OCF, capex, and FCF.
- **Three-statement drill-down reduced to headings** — each section needs penetrating narrative plus ratio conclusions.
- **Depth drift** — running modules the user did not request, or omitting modules the chosen depth requires.

## Sources and version

Canonical implementation: `SKILL.md` § Depth-Based Routing and § The Six-Stage Workflow; `references/01_industry_business.md`; `references/02_financial_checklist.md`; `references/03_financial_deep_dive.md`; `references/04_data_discipline.md`; `references/06_industry_playbook.md`; `references/07_investment_memo_template.md`. Ten reproducible test prompts are in `EVALUATION.md`. Methodology source version: v1.1.5.

Companion pages: [Methodology Overview](methodology-overview.md) · [Evidence-Based Analysis](evidence-based-analysis.md) · [Limitations & Risk Boundaries](limitations-and-risk-boundaries.md)
