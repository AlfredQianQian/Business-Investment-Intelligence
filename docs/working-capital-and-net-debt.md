---
title: "Working Capital, Net Debt, and Debt-Like Items"
description: "How to derive a normalised NWC peg, verify the working-capital adjustment mechanism against the SPA, and build a net-debt bridge that includes shareholder loans and off-balance-sheet obligations."
status: published
published: "2026-11-30"
version: "1.1"
source_version: "1.1.9"
---

# Working Capital, Net Debt, and Debt-Like Items

**Question answered:** *How do you derive a normalised working-capital benchmark and a complete net-debt bridge, and why does the transaction agreement govern settlement?*

Reported working capital is an accounting balance at a point in time. A deal benchmark is a negotiated number defined by a contract. Treating the first as the second is a common source of post-completion disputes. This page defines the five quantities that must be stated before any settlement calculation, and the bridge that captures debt-like obligations.

## Normalised working capital

Normalised NWC is derived from **12 months of monthly data**, not from a year-end balance. Receivable days, inventory days, and payable days are computed from the monthly series, with seasonality and one-off distortions stripped out. The purpose is to establish what working capital the business normally requires to operate, rather than what it happened to hold on the reporting date.

If monthly data is unavailable, the correct output is "not disclosed / to be verified" plus a statement of which conclusion the absence blocks. A year-end balance can be reported, but it cannot be presented as a normalised benchmark.

## Five definitions before any settlement

1. **Normalised NWC** — the seasonality-adjusted operating requirement derived from monthly data.
2. **Target NWC / peg** — the benchmark, typically the trailing-12-month average NWC or an average excluding abnormal months.
3. **Completion NWC** — working capital measured at closing.
4. **Excluded items** — balances carved out of the mechanism by agreement.
5. **Seasonality adjustments** — the agreed treatment of seasonal variation.

Every one of these must be stated explicitly. A peg without a definition of excluded items is not a usable benchmark.

## The SPA governs settlement

Any working-capital settlement is governed by the **adjustment mechanism agreed in the transaction agreement**. It is not automatic, and it must be verified against the SPA rather than assumed from market convention. The mechanism specifies how the peg is calculated, which items are excluded, how completion NWC is measured, and whether a top-up or clawback is due.

An analyst who asserts that "the seller owes the difference" without reading the mechanism has made a legal claim from an accounting observation. The correct formulation is conditional: *if the agreed mechanism defines the peg as X and excludes Y, then a closing NWC below X produces a payment to the buyer of the amount specified by that mechanism.*

## Net debt bridge

The bridge is constructed line by line, with period, currency, and unit stated:

| Component | Sign |
|---|---|
| Cash and equivalents | + |
| Interest-bearing debt, short and long term | − |
| Finance leases | − |
| Shareholder loans | − |
| Accrued interest | − |
| **Net debt** | **result** |

Shareholder loans belong in the bridge even when they carry no interest: they represent a claim on the business that ranks with debt. Accrued interest is included so the bridge is not understated by unpaid obligations.

## Debt-like and off-balance-sheet items

Beyond the bridge, examine:

- guarantees given to third parties or affiliates;
- VAM / earn-out arrangements that create future payment obligations;
- operating-lease commitments;
- pending litigation and its potential settlement amount;
- subsequent events between the reporting date and completion.

Each item requires the evidence needed to quantify it and a statement of what happens if that evidence is unavailable. Where quantification is not supportable, state that explicitly (recommended wording: "Not reasonably quantifiable based on available evidence"), name the missing document, and state the follow-up diligence.

## A worked finding

Illustrative figures below are **hypothetical**.

> **Finding.** Closing working capital is below the trailing-12-month average by RMB 8m (monthly management accounts, RMB, FY2024).
>
> **Evidence.** Twelve months of receivable, inventory, and payable balances; agreed peg definition in the draft SPA, section 4.2.
>
> **Analysis.** The gap is consistent with a seasonal trough rather than a structural change in the operating requirement, but the mechanism's seasonality adjustment has not been confirmed.
>
> **Risk Level.** Medium.
>
> **Financial Impact.** Not reasonably quantifiable based on available evidence. The final SPA mechanism, the excluded-item list, and the completion-date measurement rules were not provided in the executed form. No seller payment amount should be asserted.
>
> **Recommendation.** Obtain the executed SPA schedule before completion; recompute Normalised NWC and Completion NWC under its definitions; include a specific working-capital statement as a completion condition.

## Common errors

- Applying a generic peg without reading the SPA mechanism.
- Mixing trailing-twelve-month and fiscal-year figures, or consolidated and segment balances.
- Treating a blank cell as zero rather than as "not disclosed".
- Omitting finance leases or accrued interest from the net debt bridge.
- Presenting a year-end balance as a normalised benchmark.

## Sources and version

Canonical implementation: `references/03_financial_deep_dive.md` §6 (normalised NWC, peg, net debt bridge, off-balance-sheet items); `references/02_financial_checklist.md` §2 (liabilities); `references/04_data_discipline.md` §2 (entity and period discipline). Methodology source version: v1.1.9.

Companion pages: [Financial Due Diligence](financial-due-diligence.md) · [Quality of Earnings](quality-of-earnings.md) · [Valuation Methodology](valuation-methodology.md)
