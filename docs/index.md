---
title: "Documentation Home — Business & Investment Intelligence"
description: "Methodology hub for an evidence-driven agent skill covering commercial due diligence, financial due diligence, quality of earnings, working capital, net debt, business-model assessment, and valuation."
status: published
published: "2026-11-30"
version: "1.1"
source_version: "1.2.0"
---

# Business & Investment Intelligence — Documentation

> **Status: published methodology pages.** The set has ten core methodology articles and two support pages. All twelve are complete, with definitions, reasoning, worked examples, and explicit boundaries. Each records its `source_version`, so a claim can be checked against the framework release that implements it. Worked figures are hypothetical unless a page links to a public case study.

## What this knowledge base is for

Business & Investment Intelligence is a methodology for **business-entity-level analysis** using financial statements, company filings, management reports, and data-room material. It is designed for corporate strategy, finance, corporate development, investment, and consulting teams.

It exists in two forms:

- **As an Agent Skill** — `SKILL.md` plus `references/` instruct an AI agent how to reason, what evidence to require, and how to structure a decision-ready output. Installable via `npx skills add AlfredQianQian/Business-Investment-Intelligence`.
- **As a public methodology** — these documentation pages explain the concepts, reasoning, and boundaries in a form intended to be read, indexed, and cited independently of the skill installation.

The two forms share one source of truth: the `references/` files in the repository. Every page below maps to a specific reference file and version, so a citation can be checked against the code that implements it.

## Methodology map

| Layer | Core idea | Canonical source |
|---|---|---|
| Four Intelligence Dimensions | Industry, Business Model, Financial, and Investment Intelligence are analysed as one connected chain, not four standalone checklists | `SKILL.md` § Four Intelligence Dimensions |
| Depth-based routing | Light (1→2→3), Medium (1→4→5), Full (1→2→3→4→5→6), Targeted (relevant module only) | `SKILL.md` § Depth-Based Routing |
| Six-stage workflow | Intake → Industry → Business Model → Financial DD → Deep Dive & Valuation → Investment Decision | `SKILL.md` § The Six-Stage Workflow |
| Evidence Output Standard | Finding → Evidence → Analysis → Risk Level → Financial Impact → Recommendation | `references/04_data_discipline.md` §4 |
| Data integrity | Disclosed data / derived figures / assumptions labelled separately; no fabricated inputs | `references/04_data_discipline.md` §1–2 |
| Valuation discipline | WACC, g, and cash flows estimated independently; no back-solving to a pre-set EV | `SKILL.md` § Valuation Logic |

## Pages

| Page | Question it is built to answer | Status |
|---|---|---|
| [Methodology Overview](methodology-overview.md) | What is Business & Investment Intelligence, and how does it differ from generic business analysis? | published |
| [Six-Stage Analysis](six-stage-analysis.md) | How do you run a systematic commercial and financial due diligence engagement? | published |
| [Evidence-Based Analysis](evidence-based-analysis.md) | How do you stop an AI agent from inventing financial facts and unsupported conclusions? | published |
| [Business Model Assessment](business-model-assessment.md) | How do you assess business rules, unit economics, revenue quality, and moat durability? | published |
| [Financial Due Diligence](financial-due-diligence.md) | What does an item-by-item review of assets, liabilities, revenue, cost, and expenses cover? | published |
| [Quality of Earnings](quality-of-earnings.md) | How do you identify the gap between reported earnings and sustainable cash-generating earnings? | published |
| [Working Capital & Net Debt](working-capital-and-net-debt.md) | How do you analyse NWC peg, net debt, shareholder loans, and debt-like items? | published |
| [Industry-Specific Analysis](industry-specific-analysis.md) | Which metrics apply to SaaS, manufacturing, pharma, platforms, and insurance brokerage? | published |
| [Valuation Methodology](valuation-methodology.md) | How do you build a non-circular DCF and cross-check it against other methods? | published |
| [Limitations & Risk Boundaries](limitations-and-risk-boundaries.md) | What can and cannot be concluded from this methodology, and what does it explicitly exclude? | published |
| [Evidence Standard](evidence-standard.md) | How are facts, company claims, inferences, and unknowns labelled across BII and the Casebook? | published |
| [Crawler Access](crawler-access.md) | Where must robots.txt live for a GitHub Pages project site, and which crawlers are allowed? | published |

## Applied case studies

The [`case-studies/`](https://github.com/AlfredQianQian/Business-Investment-Intelligence/tree/main/case-studies) directory applies the methodology to listed and established companies using public filings. The [AI-Native Business Casebook](https://github.com/AlfredQianQian/ai-native-business-casebook) is a separate empirical research project on AI products and businesses as carriers of AI capability, covering their organisational configurations, business models, and value-capture mechanisms. It is not this skill's applied-case layer.

| Case | Status | Method demonstrated |
|---|---|---|
| [Public-Information-Based QoE Screening](https://github.com/AlfredQianQian/Business-Investment-Intelligence/tree/main/case-studies/01-public-company-qoe) | Completed for SAP SE, Lemonade, Inc. and Vipshop Holdings Limited | Six-part findings, receivables/revenue gap, Selected Working-Capital Days Proxy (Two Annual Observations), historical net liquidity, unquantifiable branch |
| Pharmaceutical Commercialization | Planned | Channel governance, patient management, revenue realization |
| Marketplace / SaaS Unit Economics | Planned | CAC/LTV, contribution margin, retention, revenue quality |

Target selection uses [`case-studies/selection-criteria.md`](https://github.com/AlfredQianQian/Business-Investment-Intelligence/blob/main/case-studies/selection-criteria.md). The selected companies are documented under `01-public-company-qoe/`. Each case applies the methodology to public filings only and asserts no finding of misstatement.

## Validation in progress

- [External case review](https://github.com/AlfredQianQian/Business-Investment-Intelligence/tree/main/external-review) asks finance professionals to check calculations, accounting mappings, and evidence boundaries. No reviewer response has been recorded. A public professional comment is logged separately in `external-review/feedback-log.md`; it is not a reviewer response.
- [Field reports](https://github.com/AlfredQianQian/Business-Investment-Intelligence/blob/main/external-review/field-reports.md) record three full public-filing analyses that independent users produced with the skill on Claude Code, Codex, and Grok. They show the skill's disciplines surviving on real engagements; they are not a benchmark and carry no baseline.
- [B05/B06 pilot](https://github.com/AlfredQianQian/Business-Investment-Intelligence/tree/main/benchmarks/pilot-b05-b06) defines the first controlled baseline-versus-treatment run for missing-data refusal and circular-valuation refusal, plus an optional B06-anchored extension that tests a hinted valuation anchor and reasoning order. No run or score has been recorded.

These are prepared protocols. They are not completed tests.

## Suggested reading paths

- **Investor / M&A team** — Methodology Overview → Six-Stage Analysis → Financial Due Diligence → Quality of Earnings → Working Capital & Net Debt → Valuation Methodology → Limitations.
- **Corporate strategy team** — Methodology Overview → Six-Stage Analysis → Business Model Assessment → Industry-Specific Analysis → Limitations.
- **AI agent developer** — Evidence-Based Analysis → Six-Stage Analysis → the `SKILL.md` entry point → `references/04_data_discipline.md` → Limitations.
- **Reviewer / auditor of an AI-generated report** — Evidence-Based Analysis → Limitations & Risk Boundaries → Quality of Earnings.

## Scope boundary

This methodology operates at the **business-entity level**. It is not for secondary-market data, technical indicators, or fund/stock recommendations. It does not fetch filings, build financial models, or compute valuations autonomously: figures are supplied by the user or retrieved by the agent from permitted sources, and valuation frameworks are filled with independently estimated inputs.

Risk thresholds in `references/03_financial_deep_dive.md` and `references/06_industry_playbook.md` are **screening indicators**, not universal accounting or investment standards. Outputs are for research and internal decision-making only — not investment, legal, or audit advice.

## How to cite

The repository provides a machine-readable [`CITATION.cff`](https://github.com/AlfredQianQian/Business-Investment-Intelligence/blob/main/CITATION.cff). Cite the software release for the analytical capability, and cite an individual documentation page for a specific methodological claim; every page in `docs/` currently carries `status: published`. Version v1.2.0 is the current release; its Zenodo archive is [10.5281/zenodo.25231296](https://doi.org/10.5281/zenodo.25231296). The v1.1.9 archive is [10.5281/zenodo.24739474](https://doi.org/10.5281/zenodo.24739474), v1.1.8 is [10.5281/zenodo.24707188](https://doi.org/10.5281/zenodo.24707188), and v1.1.7 remains at [10.5281/zenodo.24681412](https://doi.org/10.5281/zenodo.24681412). The concept DOI [10.5281/zenodo.24681411](https://doi.org/10.5281/zenodo.24681411) resolves to the latest archived version.

## Related assets

- [Skill entry point](https://github.com/AlfredQianQian/Business-Investment-Intelligence/blob/main/SKILL.md) — routing, workflow, and evidence standard
- [Reference frameworks](https://github.com/AlfredQianQian/Business-Investment-Intelligence/tree/main/references) — the seven source documents
- [Evaluation tasks](https://github.com/AlfredQianQian/Business-Investment-Intelligence/blob/main/EVALUATION.md) — ten reproducible prompts and a recorded tooling run
- [Reproducible examples](https://github.com/AlfredQianQian/Business-Investment-Intelligence/tree/main/examples) — illustrative inputs and verified generated outputs
- [AI-Native Business Casebook](https://github.com/AlfredQianQian/ai-native-business-casebook) — separate empirical research collection on AI products and businesses ([documentation](https://alfredqianqian.github.io/ai-native-business-casebook/))
- [llms.txt](https://alfredqianqian.github.io/Business-Investment-Intelligence/llms.txt) — compact navigation index for AI systems and documentation tools
