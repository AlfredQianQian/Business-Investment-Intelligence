---
title: "Financial Due Diligence: An Item-by-Item Framework"
description: "A practitioner-level checklist covering assets, liabilities, revenue, cost, and expenses, including title and transferability, shareholder fund occupancy, aged payables, and compliance gaps."
status: published
published: "2026-11-30"
version: "1.1"
source_version: "1.1.6"
---

# Financial Due Diligence: An Item-by-Item Framework

**Question answered:** *What does financial due diligence actually examine, item by item, beyond a ratio review?*

Financial due diligence in this methodology is a structured pass over each balance-sheet and profit-and-loss line. Ratio analysis is the output of that pass, not a substitute for it. The framework pairs "what to check" (`references/02_financial_checklist.md`) with "how to dig deeper" (`references/03_financial_deep_dive.md`).

The distinguishing feature is practitioner-level items that do not appear in standard ratio screens: title and transferability of assets, shareholder fund occupancy, implicit interest on shareholder loans, aged payables, and social-insurance compliance. These are the items that frequently determine the price adjustment or the deal protection.

## General considerations

Before examining any line, verify entity identity, consolidation scope, period, currency, and unit. Confirm the relationship between parent and subsidiaries and the presence of special-purpose vehicles. Map related parties. These steps are described in [Evidence-Based Analysis](evidence-based-analysis.md); skipping them invalidates the comparison even when the arithmetic is correct.

## Assets

For each material asset class, examine:

- **Ownership and title** — is the asset legally owned by the target, or held by an affiliate or individual?
- **Transferability** — can it be transferred in the proposed transaction? Goodwill, concessions, and intangibles require separate assessment, because a licence that cannot transfer is not value the buyer receives.
- **Capitalisation policy** — is expenditure capitalised aggressively, and does the amortisation period reflect economic life?
- **Impairment** — are carrying values supported by current conditions?
- **Maintenance versus growth capex** — the true recurring capital requirement is often hidden in this split.

## Liabilities

Examine interest-bearing debt (short and long term), finance leases, shareholder loans and accrued interest, guarantees, earn-out or VAM arrangements, operating-lease commitments, pending litigation, and subsequent events. Off-balance-sheet items are a standard source of unpriced exposure; see [Working Capital & Net Debt](working-capital-and-net-debt.md) for the complete bridge.

**Shareholder fund occupancy** — funds of the target held by shareholders or related parties — must be assessed for recovery, duration, and implicit interest. An interest-free shareholder loan is an economic cost to the business even when no interest expense appears in the accounts. Where an arm's-length benchmark is available, the implied interest can be quantified as a derived figure; where it is not, the item is written "not reasonably quantifiable" with the missing benchmark named.

## Revenue

Examine recognition policy, cut-off, channel and related-party revenue, recurring versus one-off composition, and collectibility. Split volume from price or ASP growth. Determine the share of subscription, repeat-purchase, or long-term contract revenue and its trend. Test customer concentration — top-five share and single-customer dependence — and quantify the cash-flow consequence of losing a major customer. See [Business Model Assessment](business-model-assessment.md).

Revenue recognition aggressiveness is tested against the divergence between receivables growth and revenue growth, and verified with post-period collection data. A material gap is a trigger for dedicated review, not a conclusion.

## Cost

Examine cost-base structure, the fixed/variable split, supplier concentration, and capitalised costs. Identify business lines with high revenue share but low gross margin — these are structural drags that a consolidated margin conceals. Assess whether the cost base scales with the industry cycle and whether capitalised software or development costs are inflating reported margin.

## Expenses

Test completeness of recurring costs. The specific items are social insurance, environmental compliance, warranties, share-based compensation, and maintenance capital expenditure. A recurring cost that is absent from reported EBITDA overstates sustainable earnings regardless of whether the accounting treatment is technically correct. These omissions feed directly into the [QoE adjustment bridge](quality-of-earnings.md).

## Converting a checklist item into a finding

A checklist item becomes a material finding only when written in the six-part structure. Illustrative figures below are **hypothetical**.

> **Finding.** A shareholder loan of RMB 20m has been outstanding for two years with no interest charged (FY2023–FY2024 statements, note 14, RMB, consolidated).
>
> **Evidence.** Loan balance and terms from the FY2024 statement note; no interest payment recorded in the cash-flow statement.
>
> **Analysis.** The business has used an interest-free financing source from a related party. Reported EBITDA does not bear a cost that an unrelated lender would have charged.
>
> **Risk Level.** Medium pending benchmark verification.
>
> **Financial Impact.** Not reasonably quantifiable based on available evidence. No arm's-length borrowing rate for a comparable borrower and term was provided. Follow-up diligence: obtain the group's external borrowing cost and a comparable-rate source, then compute implied interest as a derived figure.
>
> **Recommendation.** Require the rate benchmark as a completion condition; restate sustainable EBITDA once quantified; treat the loan as debt-like in the net debt bridge.

This is the correct output when the benchmark is missing. Inventing a rate to fill the field would be a fabrication.

## Three-statement drill-down discipline

Each section requires penetrating narrative plus ratio conclusions — not headings with tables attached. Link net profit through operating cash flow to free cash flow, then to financing and investing activities. Explain contradictions: when revenue rises but profit falls, or the business grows but cash flow deteriorates, the cause must be decomposed and the risk assessed rather than left as a coincidence.

Every material ratio needs at least two anchors: vertical history of 3–5 years, plus horizontal peers or the industry median, with the business model taken into account. Do not force a comparison across incompatible revenue-recognition structures.

## Sources and version

Canonical implementation: `references/02_financial_checklist.md` §0–5; practitioner-level items in `SKILL.md` § The Six-Stage Workflow stage 4; deeper modules in `references/03_financial_deep_dive.md` §1–9; evidence format in `references/04_data_discipline.md` §4. Methodology source version: v1.1.6.

Companion pages: [Six-Stage Analysis](six-stage-analysis.md) · [Quality of Earnings](quality-of-earnings.md) · [Working Capital & Net Debt](working-capital-and-net-debt.md)
