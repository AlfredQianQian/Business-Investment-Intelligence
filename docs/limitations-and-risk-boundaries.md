---
title: "Limitations and Risk Boundaries"
description: "What this methodology and skill do not do: scope exclusions, screening-threshold caveats, evidence constraints, tooling-only verification status, and agent compatibility limits."
status: published
published: "2026-11-30"
version: "1.1"
source_version: "1.1.9"
---

# Limitations and Risk Boundaries

This page states what Business & Investment Intelligence cannot establish, what the current evidence base does and does not show, and which agent integrations are verified. It is written without promotional language because the credibility of every other page depends on it.

## Scope exclusions

The methodology operates at the **business-entity level**. It analyses a company, target, or business unit using financial statements, filings, management reports, and data-room material.

Out of scope:

- secondary-market data and technical indicators;
- fund, stock, or investment recommendations to the public;
- automated data collection — the skill does not fetch filings or populate financial models;
- autonomous valuation — figures are supplied by the user or retrieved by the agent from permitted sources, and valuation frameworks are filled with independently estimated inputs.

Outputs are for research and internal decision-making only. They are **not investment, legal, or audit advice**.

## Thresholds are screening indicators

The quantitative red-flag thresholds in `references/03_financial_deep_dive.md` and `references/06_industry_playbook.md` are simple triggers for initial triage. They are not universal accounting or investment standards and not pass/fail tests.

A breach means **investigate further**, not reject. A company may legitimately exceed a threshold because of its business model, growth stage, or industry structure. A threshold that is not breached does not clear the item: absence of a signal is not evidence of absence of risk. Each signal must be reinterpreted against the business model, and the industry norm used must be documented with its source.

## Evidence limits

No conclusion is stated without a traceable source. Missing data is written "not disclosed / to be verified", never filled with an invented figure. Disclosed data, derived figures, and assumptions are labelled separately. Where sources conflict, both are presented, the higher-tier source is preferred, and the divergence is recorded.

When the evidence does not support a quantified impact, the correct output is an explicit statement that the impact cannot be quantified (recommended wording: "Not reasonably quantifiable based on available evidence"), followed by the missing item and the follow-up diligence. This is a valid result, not a failure of the analysis. The method structures claims and exposes gaps; it does not verify the supplied documents and is not fraud detection.

## Current state of verification

`EVALUATION.md` contains ten suggested evaluation tasks with Expected Behaviour and Pass Criteria, plus a recorded run performed by the author on 2026-11-30 (Python 3.13, Windows). The recorded run covers report generation, chart generation, legacy field aliases, input validation, and eleven field-fix checks.

That record is explicitly a **tooling smoke test**, not an evaluation of agent-generated analytical quality, and **not independently reproduced by external reviewers**. The ten analytical tasks still require manual scoring.

There is no baseline-versus-skill benchmark, no cross-model comparison, and no independent reproduction of the analysis. No improvement percentage, accuracy figure, or hallucination-reduction claim is supported by the current evidence base. Any such claim should be treated as unsupported until a recorded experiment exists.

## Agent compatibility

| Environment | Status |
|---|---|
| Claude Code | Tested — Skills CLI install and manual clone verified |
| OpenAI Codex | Install path verified; in-agent execution not independently tested — load `SKILL.md` explicitly |
| Cursor | Not independently tested — load `SKILL.md` explicitly |
| Other skills-compatible agents | Not independently tested — load `SKILL.md` explicitly |
| ChatGPT (conversational) | Requires the skill content and script files to be supplied in the conversation; **not** automatic discovery. Chart/DOCX generation requires a Python runtime with the declared dependencies, and generated files must be attached for display |

Public availability of a GitHub repository does not make its contents discoverable to a conversational model. ChatGPT as a conversational product and Codex as a skills-capable coding agent are distinct and must not be conflated. The skill is now listed on [skills.sh](https://www.skills.sh/alfredqianqian/business-investment-intelligence/business-investment-due-diligence) under its skill-name URL; earlier checks against the repository-name URL returned 404. Listing means discoverability only — it is not an install count, a quality endorsement, or evidence of conversational-model citation. Directory rankings depend on anonymous CLI install data.

The analytical instructions in `SKILL.md` are portable across agents. The two generators are not: they are local Python programs that need script files, a Python interpreter, `python-docx`, `matplotlib` and `numpy`. A client that cannot execute Python cannot create PNG or DOCX outputs. A client that cannot display local files needs the generated artifact attached. `python scripts/generate_charts.py --doctor` reports the runtime and dependency state before chart work.

## Citation and permanence

`CITATION.cff` provides machine-readable citation metadata and enables GitHub's "Cite this repository" entry. A Zenodo archive and DOI for permanent version citation are planned but **not yet issued**; no DOI should be assumed until it appears in the release notes. Methodology pages in `docs/` are citable for specific claims once their `status` field is `published` and their `source_version` is recorded.

## Using the output responsibly

Treat an output as a structured argument with visible evidence, not as a conclusion that removes human judgement. Retain the outstanding-diligence list. Replace assumptions with verified inputs before pricing. Where the methodology says a figure is not reasonably quantifiable, do not convert it into a number elsewhere in the document.

## Sources and version

Canonical implementation: `README.md` § What this skill is — and is not, § Boundaries, § Compatibility; `EVALUATION.md` scoring notes and recorded runs; `references/06_industry_playbook.md` §3; `references/04_data_discipline.md` §1–3. Methodology source version: v1.1.9.

Companion pages: [Documentation home](index.md) · [Evidence-Based Analysis](evidence-based-analysis.md) · [Quality of Earnings](quality-of-earnings.md)
