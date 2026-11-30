# Reviewer brief

## What this is

BII publishes three public-information Quality of Earnings screening cases for SAP SE, Lemonade, Inc. and Vipshop Holdings Limited. They use annual filings, a source register, a CSV input file, and a Python script that recomputes every derived figure.

We are asking for a professional review of calculation logic, accounting interpretation, and evidence presentation. We are not asking for an audit opinion, valuation, investment recommendation, or agreement with the author's judgement.

## What to review

Read these in order:

1. [`case.md`](../case-studies/01-public-company-qoe/case.md) for the cross-company comparison.
2. The three company cases under [`01-public-company-qoe/`](../case-studies/01-public-company-qoe/).
3. Each company's `source-register.md` and `financial-data.csv`.
4. [`calculations.py`](../case-studies/01-public-company-qoe/calculations.py).
5. [`Evidence Standard`](../docs/evidence-standard.md) and [`Quality of Earnings`](../docs/quality-of-earnings.md).

## Questions

Answer the questions in [`review-form.md`](review-form.md). Focus on:

- whether every figure traces to a source ID and period;
- whether IFRS and US GAAP line items are mapped correctly;
- whether the receivables/revenue growth gap is interpreted with the right caution;
- whether cash-conversion ratios are defined and bounded correctly;
- whether the working-capital days proxy is labelled honestly;
- whether the net-debt bridge treats unconfirmed liabilities correctly;
- whether any conclusion goes beyond public evidence;
- whether the case would mislead a busy investment professional.

## What we need from you

Please give specific findings with file, section, and line or claim ID. Mark severity as High, Medium, or Low. Where something is acceptable, say so. A short "no issue found" is useful.

You may decline any question outside your expertise. Disclose any conflict of interest. Your comments may be cited anonymously unless you ask to be named.

## Scope limit

The cases are screening exercises. They do not use general-ledger data, customer-level ageing, post-period collections, contracts, or any transaction agreement. Findings that depend on those items should be recorded as evidence gaps, not estimated.
