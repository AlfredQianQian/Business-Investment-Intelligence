# Business & Investment Intelligence

> **Current release: v1.0.1** — see [CHANGELOG.md](CHANGELOG.md) and the [v1.0.1 Release](https://github.com/AlfredQianQian/Business-Investment-Intelligence/releases/tag/v1.0.1).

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

> **Scope of v1.0.x:** the brand describes the long-term direction; this release covers industry research, business-model assessment, business & financial due diligence, and framework-level valuation and investment-memo support. Runnable sample inputs and generated outputs are in `examples/`; suggested test prompts and a recorded run are in `EVALUATION.md`.

## What this skill is — and is not

This is a **methodology-driven AI agent skill plus two local report/chart generators**. It instructs an agent how to reason, what evidence to require, and how to structure a decision-ready output. The scripts turn a structured JSON specification into a `.docx` report or PNG charts.

It is **not** an automated data-collection service, a financial-modeling engine, or an automated valuation tool. It does not fetch filings, populate financial models, or compute a valuation on its own. Figures must be supplied by the user or retrieved by the agent from permitted sources; valuation outputs are frameworks the agent fills in with independently estimated inputs. Risk thresholds are screening indicators, not universal accounting or investment standards.

For research and internal decision-making only — **not investment, legal, or audit advice**.

## Why it is different

- **Depth-based routing** — a full investment due diligence, a light industry scan, or a targeted receivables review each run only the modules the task needs.
- **Evidence-driven output** — every finding follows Finding / Evidence / Analysis / Risk Level / Financial Impact / Recommendation.
- **Practitioner-level diligence** — shareholder fund occupancy, implicit interest on shareholder loans, aged payables, social-insurance compliance, asset title and transferability.
- **Industry adaptation** — metric sets for SaaS, manufacturing, pharma, platforms, and insurance brokerage, selected by business model rather than a universal template.
- **Data integrity** — no fabricated figures; disclosed data, derived figures, and assumptions are labelled separately; every key conclusion traces to a source.
- **Non-circular valuation** — WACC, terminal growth, and cash flows are estimated independently; reverse-solving parameters to match a pre-set EV is explicitly prohibited.

## Directory structure

```
business-investment-intelligence/
├── SKILL.md                          # Entry point: routing, workflow, evidence standard
├── README.md
├── LICENSE                           # MIT License
├── CHANGELOG.md
├── requirements.txt                  # Python dependencies for the scripts
├── EVALUATION.md                     # Suggested evaluation tasks for agents
├── references/
│   ├── 01_industry_business.md       # Industry and business-model review
│   ├── 02_financial_checklist.md     # Author's original financial checklist
│   ├── 03_financial_deep_dive.md     # Financial deep-dive framework
│   ├── 04_data_discipline.md         # Data integrity, evidence tracing, writing standard
│   ├── 05_report_outline.md          # Report skeleton and chart specs
│   ├── 06_industry_playbook.md       # Industry-specific metric sets and threshold caveats
│   └── 07_investment_memo_template.md# Final investment memo template
├── examples/
│   ├── sample_company_profile.md     # Illustrative target-company brief
│   ├── sample_financial_data.json    # Illustrative figures for report generation
│   ├── sample_charts.json            # Runnable chart specification (all five types)
│   ├── sample_investment_memo.md     # Illustrative memo following the six-part standard
│   └── sample_output/                # Generated DOCX + charts for reference
└── scripts/
    ├── build_research_report.py      # JSON → DOCX (with --blank template)
    └── generate_charts.py            # JSON → PNG (5 chart types)
```

## Installation

### Install via Skills CLI (verified)

The repository root contains one discoverable skill, `business-investment-due-diligence`. The Skills CLI finds it and installs the complete package — `SKILL.md`, all references, both scripts, and `examples/`:

```bash
# Check what the CLI discovers before installing
npx skills add AlfredQianQian/Business-Investment-Intelligence --list

# Interactive install — choose the skill and target agent when prompted
npx skills add AlfredQianQian/Business-Investment-Intelligence

# Non-interactive example — Claude Code, project-level
npx skills add AlfredQianQian/Business-Investment-Intelligence \
  --skill business-investment-due-diligence --agent claude-code --yes
```

Add `-g` for a global (user-level) install. The Skills CLI can install to many supported agents — including Claude Code, Codex, Cursor, and others — but **only the Claude Code installation has been tested for this skill**. For other agents, load `SKILL.md` explicitly as project instructions; see the compatibility note below.

### Manual clone

The `SKILL.md` frontmatter follows the open Agent Skills convention used by Claude Code:

```bash
# Claude Code — personal (available across all projects)
git clone https://github.com/AlfredQianQian/Business-Investment-Intelligence.git \
  ~/.claude/skills/business-investment-due-diligence

# Claude Code — project-level (checked in with the project)
git clone https://github.com/AlfredQianQian/Business-Investment-Intelligence.git \
  .claude/skills/business-investment-due-diligence
```

Restart the session after installing. The skill triggers on "due diligence / FDD / investment memo / investability / industry research / business analysis / financial analysis / QoE / valuation / deal structure".

**Compatibility note.** Authored and tested as a Claude Code Agent Skill. Other agents (GPT / Codex, Grok, Gemini CLI) can use the same instructions by loading `SKILL.md` explicitly as project context or instructions — drop-in auto-discovery is **not verified** for those agents. If your agent does not auto-load `SKILL.md`, point it at that file before starting an engagement.

## Quick start

```bash
# 1. Install Python dependencies once per environment
python -m pip install -r requirements.txt

# 2. Generate a blank report template
python scripts/build_research_report.py --blank -o research_template.docx

# 3. Build a report from a structured JSON specification (demo input included)
python scripts/build_research_report.py examples/sample_financial_data.json \
  -o research_report.docx

# 4. Generate charts (revenue_profit / expense_ratios / balance_sheet /
#    waterfall / dcf_sensitivity) from the included runnable specification
python scripts/generate_charts.py examples/sample_charts.json -o charts
```

All figures in `examples/` are **illustrative and hypothetical** — they are provided to demonstrate the JSON format and script behaviour, not to describe a real company.

Ask at different depths — "assess the business model of company X" (light), "check the earnings quality of these figures" (medium), or "produce an investment memo for this target" (full). The skill selects stages accordingly. See `EVALUATION.md` for ten reproducible test prompts.

## Reproducible demo — verified output

`examples/` is a complete runnable case: a fictional target brief, the matching report specification, a chart specification, and the outputs generated from them. All figures are hypothetical.

![Illustrative revenue, cost and net-margin trend](examples/sample_output/charts/01_RevenueandProfitTrend.png)

The generated report is [`examples/sample_output/research_report.docx`](examples/sample_output/research_report.docx) — 27 paragraphs, 5 tables, and 2 embedded charts at 14 cm width. A representative finding from that report:

> Receivables grew 27.6% in FY2024 against revenue growth of 12.7% (gap 14.9pp), while operating cash flow fell to RMB 16.1m. **Risk Level: High.** **Financial Impact:** excess receivables = RMB 97.5m − (RMB 76.4m × 1.127) = RMB 11.4m; at 15% uncollectible, EBITDA is overstated by approximately RMB 1.7m. **Recommendation:** make a post-period collection test a completion condition, with a holdback or indemnity.

Recorded run (Python 3.13, 2026-11-30): report generation exited successfully; all five PNG charts were produced; both embedded images measured 14.0 cm; `validate_spec()` accepted the sample specification and rejected an invalid one with exit code 1. The full tooling record is in `EVALUATION.md`.

## Dependencies

Python 3.8+ with:

- `python-docx` — report generation
- `matplotlib` — chart rendering
- `numpy` — DCF sensitivity matrix

Install once with `python -m pip install -r requirements.txt` **inside a dedicated virtual environment**. On macOS, a hardened-runtime Python can reject the adhoc-signed `.so` files in matplotlib wheels (`dyld: code signature ... different Team IDs`); reinstalling does not help. An isolated interpreter, e.g. `uv venv --python 3.12 .venv`, avoids this. The scripts deliberately **do not** install packages or otherwise modify the Python environment; a missing dependency produces a clear error message instead.

## Boundaries

- Prefer annual reports, audit reports, exchange filings, and data-room material; public-search fallbacks must cite the outlet, the date, and be flagged "secondary / to be verified".
- Distinguish disclosed data, derived figures, and assumptions; state period, currency, and unit for every figure.
- Risk thresholds in `references/03` and `references/06` are screening indicators, not universal accounting or investment standards.
- Not for secondary-market data, technical indicators, or fund/stock recommendations.
- For research and internal decision-making only; **not investment, legal, or audit advice**.

## Related Research

### AI-Native Business Casebook

A companion collection of evidence-led case studies on AI-native startups, AI-enabled professional services, and small-team business models.

The casebook is the **research layer** behind this skill. Where this repository defines *how to think* — workflow, evidence standard, output structure — the casebook supplies *what to think about*: real companies, real unit economics, and real failure modes. Each case separates verified facts, company claims, and analytical hypotheses, and states explicitly what would change the author's assessment.

[Explore the Casebook](https://github.com/AlfredQianQian/ai-native-business-casebook)

## Feedback

The most useful signal is not an install count — it is a specific account of where the methodology held up and where it failed. If you tried this skill on a real or simulated engagement, please open a [GitHub Issue](https://github.com/AlfredQianQian/Business-Investment-Intelligence/issues) and include:

- **Agent and environment** — Claude Code / Codex / WorkBuddy / other, and how the skill was loaded.
- **Task and depth** — e.g. light industry scan, QoE review, full investment memo.
- **What worked** — one finding or output that was genuinely useful.
- **What broke** — a fabricated figure, a skipped module, an unsupported claim, a confusing instruction, or a script error.
- **Reproduction** — the input (redacted if needed) and the exact prompt, where possible.

Bug reports on the two generators in `scripts/` are equally welcome. For questions or broader discussion, open an issue and label it `question`.

If the skill was useful, a **Star** is the simplest way to signal that to others; installing it with `npx skills add` also helps the project appear in the open Agent Skills directory. Neither is required for feedback — a specific, thoughtful issue is more valuable than either.

## License

Released under the MIT License — see [LICENSE](LICENSE).
