---
title: "What Is Business & Investment Intelligence?"
description: "A definition of business-entity-level, evidence-driven analysis and how four intelligence dimensions connect industry dynamics, business fundamentals, financial evidence, and investment decisions."
status: published
published: "2026-11-30"
version: "1.1"
source_version: "1.1.8"
---

# What Is Business & Investment Intelligence?

**Question answered:** *What is Business & Investment Intelligence, and how does it differ from a generic SWOT analysis or a financial-ratio summary?*

Business & Investment Intelligence is a methodology for **business-entity-level analysis** using financial statements, company filings, management reports, and data-room material. It is designed for corporate strategy, finance, corporate development, investment, and consulting teams. It produces a decision: a rating, a valuation range, key risks, deal terms, and outstanding diligence questions.

It is not a collection of frameworks applied in sequence for their own sake. Its defining property is that industry dynamics constrain business-model choices, business-model choices generate financial evidence, and financial evidence determines the investment decision. A conclusion in one layer must be traceable to the layer before it.

## The four Intelligence Dimensions

| Dimension | What it examines | The question it hands to the next layer |
|---|---|---|
| **Industry Intelligence** | Industry attractiveness, competitive dynamics, value chains, profit-pool analysis | Which structural conditions does this business operate under? |
| **Business Model Intelligence** | Business rules, operating logic, value creation, revenue quality, unit economics | How does the company convert those conditions into cash? |
| **Financial Intelligence** | Financial due diligence, earnings quality, cash-flow analysis, risk identification | Does the reported financial evidence support the claimed operating logic? |
| **Investment Intelligence** | Valuation, risk assessment, deal structure, investment decision support | At what price and with which protections is this exposure acceptable? |

A strong ARR trend does not offset weak cash conversion; high capacity utilisation does not offset hidden maintenance capex. The dimensions are connected precisely so that these contradictions surface rather than being averaged away.

## What "evidence-driven" means in practice

Every material finding follows the same six-part structure: **Finding → Evidence → Analysis → Risk Level → Financial Impact → Recommendation**. Disclosed data, derived figures, and assumptions are labelled separately; every figure carries a source, period, currency, and unit; and a conclusion that cannot be supported is withheld rather than filled with a plausible number.

The difference is concrete. A generic analysis writes: "Receivables grew faster than revenue, which is a risk." The evidence-driven version gives both growth rates, the gap in percentage points, the excess-receivables calculation, an explicitly supplied uncollectible rate labelled as an **assumption**, and a specific deal protection. If a loss sensitivity is calculated, it is labelled as illustrative and excluded from the EBITDA bridge until ageing and collection evidence support an adjustment. The second version can be checked and acted on. The first cannot.

The full standard is defined in [Evidence-Based Analysis](evidence-based-analysis.md).

## How the methodology is organised

The [Six-Stage Analysis](six-stage-analysis.md) workflow sequences the work: intake, industry, business model, financial due diligence, deep dive and valuation, investment decision. Depth-based routing runs only the modules the question requires:

- **Light** — industry or business-model scan (stages 1–3)
- **Medium** — financial health or earnings-quality review (stages 1, 4, 5)
- **Full** — investment due diligence and memo (all six stages)
- **Targeted** — one specific question, with the relevant module only

The stages are a menu. Declaring the depth before starting prevents both over-analysis and silent omission.

## What this methodology is not

- **Not automated data collection.** It does not fetch filings or populate financial models. Figures are supplied by the user or retrieved by the agent from permitted sources.
- **Not an automated valuation engine.** Valuation outputs are frameworks filled with independently estimated inputs, not computed results.
- **Not for secondary-market analysis.** Technical indicators, fund recommendations, and stock recommendations are out of scope.
- **Not an accounting standard.** Red-flag thresholds are screening indicators for triage, not universal standards or pass/fail tests.
- **Not investment, legal, or audit advice.** Outputs are for research and internal decision-making.

The complete boundary statement is in [Limitations & Risk Boundaries](limitations-and-risk-boundaries.md).

## Two forms of one methodology

The methodology exists as an installable Agent Skill and as this public documentation. The skill — `SKILL.md` plus seven reference frameworks, two local generators, and reproducible examples — is the **executable form**. These documentation pages are the **citable form**, written to be read and indexed without installing anything.

Both forms share the same source of truth: the `references/` files in the repository. Every documentation page records its `source_version`, so a claim can be checked against the version of the framework that implements it.

## Who uses it, and at which depth

Investment professionals typically run Full or Medium depth. Corporate strategy teams run Light or Targeted analysis of industries and business models. Consultants and business researchers use the evidence standard independently of the full workflow. An AI agent developer uses the [Evidence-Based Analysis](evidence-based-analysis.md) page and `SKILL.md` as the implementation entry point.

## Sources and version

Canonical implementation: `SKILL.md` § Four Intelligence Dimensions, § Positioning, § Depth-Based Routing; `README.md` § What this skill is — and is not. Methodology source version: v1.1.8.

Companion pages: [Documentation home](index.md) · [Six-Stage Analysis](six-stage-analysis.md) · [Evidence-Based Analysis](evidence-based-analysis.md)
