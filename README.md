# Business & Investment Intelligence

### Open-Source AI Agent Skill for Business Analysis, Industry Research, Investment Analysis, and Financial Due Diligence

**Evidence-driven workflows for competitive analysis, business model assessment, revenue quality, cash flow, risk analysis, and valuation — turning professional frameworks into traceable, decision-ready insights.**

Business & Investment Intelligence is an open-source AI agent skill for business analysis, industry research, investment analysis, and financial due diligence. It helps AI agents conduct structured, evidence-driven work across four interconnected dimensions:

- **Industry Intelligence** — industry attractiveness, competitive dynamics, value chains, and profit-pool analysis.
- **Business Model Intelligence** — business model assessment, operating logic, value creation, and revenue quality.
- **Financial Intelligence** — financial due diligence, earnings quality, cash-flow analysis, and financial risk identification.
- **Investment Intelligence** — valuation, risk assessment, deal structure, and investment decision support.

Rather than generating generic SWOT analyses or summarising financial ratios, this framework connects industry dynamics, business fundamentals, and financial evidence to support more rigorous business and investment decisions. Every material conclusion is traceable to evidence, analytical reasoning, and its implications for business performance or investment value.

**Designed for:** Investment professionals, corporate strategy teams, M&A analysts, consultants, and business researchers.

**Created by:** Alfred QIAN QIAN — [LinkedIn](https://www.linkedin.com/in/qqian/)

> **Scope of v0.1.0:** the brand describes the long-term direction; this first release honestly covers industry research, business-model assessment, and business & financial due diligence. Valuation, deal structuring, and the industry playbook are present as frameworks but will be extended in later versions.

## Why it is different

- **Depth-based routing** — a full investment due diligence, a light industry scan, or a targeted receivables review each run only the modules the task needs.
- **Evidence-driven output** — every finding follows Finding / Evidence / Analysis / Risk Level / Financial Impact / Recommendation.
- **Practitioner-level diligence** — shareholder fund occupancy, implicit interest on shareholder loans, aged payables, social-insurance compliance, asset title and transferability.
- **Industry adaptation** — metric sets for SaaS, manufacturing, pharma, platforms, and insurance brokerage, selected by business model rather than a universal template.
- **Data integrity** — no fabricated figures; disclosed data, derived figures, and assumptions are labelled separately; every key conclusion traces to a source.

## Directory structure

```
business-investment-intelligence/
├── SKILL.md                          # Entry point: routing, workflow, evidence standard
├── README.md
├── LICENSE                           # MIT License
├── CHANGELOG.md
├── references/
│   ├── 01_industry_business.md       # Industry and business-model review
│   ├── 02_financial_checklist.md     # Author's original financial checklist
│   ├── 03_financial_deep_dive.md     # Financial deep-dive framework
│   ├── 04_data_discipline.md         # Data integrity, evidence tracing, writing standard
│   ├── 05_report_outline.md          # Report skeleton and chart specs
│   ├── 06_industry_playbook.md       # Industry-specific metric sets and threshold caveats
│   └── 07_investment_memo_template.md# Final investment memo template
└── scripts/
    ├── build_research_report.py      # JSON → DOCX (with --blank template)
    └── generate_charts.py            # JSON → PNG (5 chart types)
```

## Installation

```bash
# Core skill — Claude Code, personal (available across all projects)
git clone <repo-url> ~/.claude/skills/business-investment-due-diligence

# Claude Code — project-level (checked in with the project)
git clone <repo-url> .claude/skills/business-investment-due-diligence
```

Restart the session after installing. The skill triggers on "due diligence / FDD / investment memo / investability / industry research / business analysis / financial analysis / QoE / valuation / deal structure".

## Usage

```bash
# Blank report template
python scripts/build_research_report.py --blank -o research_template.docx

# Build a report from a structured JSON specification
python scripts/build_research_report.py report.json -o research_report.docx

# Generate charts
python scripts/generate_charts.py charts.json -o charts
```

Ask at different depths — "assess the business model of company X" (light), "check the earnings quality of these figures" (medium), or "produce an investment memo for this target" (full). The skill selects stages accordingly.

Depends on `python-docx` / `matplotlib`; the scripts auto-install from a PyPI mirror if missing.

## Boundaries

- Prefer annual reports, audit reports, exchange filings, and data-room material; public-search fallbacks must cite the outlet, the date, and be flagged "secondary / to be verified".
- Distinguish disclosed data, derived figures, and assumptions; state period, currency, and unit for every figure.
- Risk thresholds in `references/03` are screening indicators, not universal accounting or investment standards.
- This material is for research and internal decision-making only; it is **not investment, legal, or audit advice**.

## License

Released under the MIT License — see [LICENSE](LICENSE).
