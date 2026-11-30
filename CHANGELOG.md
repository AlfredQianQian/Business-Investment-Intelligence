# Changelog

All notable changes to this project are documented here. Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-11-30

First public release. The project brand describes the long-term direction; this release honestly covers industry research, business-model assessment, and business & financial due diligence.

### Added

- Six-stage workflow with depth-based routing (Light / Medium / Full / Targeted).
- Evidence-driven output standard: Finding / Evidence / Analysis / Risk Level / Financial Impact / Recommendation.
- `references/01_industry_business.md` — PESTLE / SWOT / Five Forces / value chain, plus a data-input checklist and quantified-conclusion requirement.
- `references/02_financial_checklist.md` — author's original financial checklist, extended with asset title, transferability, and effective-control checks.
- `references/03_financial_deep_dive.md` — revenue quality, profitability, cash flow, red flags, QoE, NWC, net debt, valuation.
- `references/04_data_discipline.md` — data integrity, source verification, evidence standard with a worked example.
- `references/05_report_outline.md` — report skeleton and chart specifications.
- `references/06_industry_playbook.md` — industry-specific metric sets and threshold caveats.
- `references/07_investment_memo_template.md` — final investment memo structure.
- `scripts/build_research_report.py` — JSON → DOCX, with `--blank` template and risk-table colouring.
- `scripts/generate_charts.py` — five chart types including a DCF sensitivity heatmap.

### Changed

- Project brand renamed to **Business & Investment Intelligence**; GitHub repository `business-investment-intelligence`.
- Core skill named `business-investment-due-diligence` — the product is defined by current capability, not by the broader brand.
- DCF logic corrected: WACC, terminal growth, and cash flows are estimated independently before computing EV; reverse-solving parameters to a pre-set EV is explicitly prohibited.
- NWC peg reframed as a transaction-agreement mechanism with five defined elements, not an automatic seller top-up.
- Threshold table marked as screening indicators, not universal standards.

### Fixed

- `generate_charts.py` now accepts the documented nested JSON form `{"type": ..., "cfg": {...}}` as well as a flat form. Previously it read configuration keys only from the top level, so specifications written exactly as documented failed with `KeyError` for all five chart types.

### Notes

- Author: Alfred QIAN QIAN — https://www.linkedin.com/in/qqian/
- Out of scope: secondary-market data, technical indicators, and fund or stock recommendations.
- For research and internal decision-making only; not investment, legal, or audit advice.
