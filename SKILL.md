---
name: business-investment-due-diligence
description: 'Evidence-driven AI agent skill for business and investment intelligence. Use when strategy, finance, investment, or consulting teams assess a company, target, or sector from financials, filings, or data-room material: industry intelligence, business-model assessment, financial due diligence, earnings quality (QoE), working-capital peg, net debt, off-balance-sheet liabilities, manipulation red flags, FCF forecast, valuation, and investment decision. Six-stage workflow with depth-based routing; every material conclusion follows Finding/Evidence/Analysis/Risk Level/Financial Impact/Recommendation. Inputs may be figures, management reports, or scattered notes; full PDF not required. Triggers: due diligence, FDD, investment memo, investability, industry research, company research, business analysis, financial analysis, QoE, valuation, deal structure, M&A, risk register. Outputs: Word report, investment memo, QoE table, charts. Not for market data or stock recommendations.'
license: MIT
compatibility: 'Designed for Agent Skills-compatible clients. Authored and tested for Claude Code. Other agents require explicit loading of SKILL.md; auto-discovery is not verified. Optional DOCX/chart generators require a local Python runtime, the script files, and python-docx/matplotlib/numpy. Conversational ChatGPT cannot generate charts unless it has both the script files and a Python execution environment; generated PNGs are local artifacts and must be attached for display.'
metadata:
  author: QIAN QIAN (Alfred)
  version: "1.2.0"
  repository: https://github.com/AlfredQianQian/Business-Investment-Intelligence
---

<!-- Author: QIAN QIAN (Alfred). https://www.linkedin.com/in/qian-qian-alfred/ -->

# Business & Investment Intelligence

### An Evidence-Driven Agent Skill for Business Analysis and Investment Due Diligence

Turning professional business and financial analysis methodologies into reusable AI agent capabilities.

Every material conclusion must be traceable to evidence, analytical reasoning, and its implications for business performance or investment value. This is the methodological core of the skill — not generic SWOT generation, not ratio summarisation, but a connected chain from industry dynamics through business fundamentals and financial evidence to a decision.

## Four Intelligence Dimensions

- **Industry Intelligence** — industry attractiveness, competitive dynamics, value chains, profit-pool analysis.
- **Business Model Intelligence** — business rules, operating logic, value creation, revenue quality, unit economics.
- **Financial Intelligence** — financial due diligence, earnings quality, cash-flow analysis, risk identification.
- **Investment Intelligence** — valuation, risk assessment, deal structure, investment decision support.

## Positioning

Analysis at the **business-entity level**, for corporate strategy, finance, corporate-development, investment, and consulting teams. Out of scope: secondary-market data, technical indicators, and fund or stock recommendations.

## Output Language Rule

All headings, table headers, chart labels, and narrative text must follow the user's language. When the user's prompt is Chinese, output Chinese; when English, output English. Do not mix Chinese and English labels in the same chart, table, or section heading unless the user specifically requests bilingual output. `generate_charts.py` handles this through its `lang` parameter (`zh` / `en`); always pass the correct `lang` in every chart JSON spec.

## Depth-Based Routing (read this first)

The six-stage workflow is a menu, not a mandatory full run. Select the depth from the user's request:

| Depth | User intent | Stages to run |
|---|---|---|
| **Light** | "Analyse this industry" / "Assess the business model" / competitor scan | 1 → 2 → 3 |
| **Medium** | "Financial health check" / "Review these figures" / "Quality of earnings" | 1 → 4 → 5 (skip valuation if not asked) |
| **Full** | "Investment due diligence" / "Should we acquire this company" / "Investment memo" | 1 → 2 → 3 → 4 → 5 → 6 |
| **Targeted** | A specific question (e.g. receivables quality, net debt, red flags) | 1 → relevant module in 4 or 5 → 6 if a decision is requested |

State the chosen depth explicitly before starting. Do not run modules the user did not ask for, and do not silently skip a module that the chosen depth requires.

**Depth completion check (run before finalising).** List the stages the chosen depth requires and confirm each one is present in the output. If a stage is missing, either run it or state at the top of the output which stage was omitted and why — for example, data not available for valuation. A Full-depth request that returns only financial-statement analysis without a stated omission is a routing failure, not a proportionate answer. When the user's words match the Full row above (investment due diligence, acquisition question, investment memo, deep research report), Full is the default depth even if the user does not name it.

| Depth | Required stages | Confirm present |
|---|---|---|
| Light | 1, 2, 3 | ☐ Industry ☐ Business model |
| Medium | 1, 4, 5 | ☐ Financial DD ☐ Deep dive (valuation only if asked) |
| Full | 1, 2, 3, 4, 5, 6 | ☐ Industry ☐ Business model ☐ Financial DD ☐ Deep dive & valuation ☐ Investment memo |
| Targeted | 1, relevant module, 6 if a decision is asked | ☐ Named module ☐ Decision (if requested) |

**When data is insufficient**: name the missing item, state what conclusion it blocks, and stop rather than filling the gap with assumptions. If a reasonable proxy is used, label it as a derived figure, state the basis, and downgrade confidence accordingly. Where evidence conflicts, present both sources, prefer the higher-tier one, and record the divergence explicitly.

## The Six-Stage Workflow

1. **Company & Deal Intake** — target, sector, purpose, transaction type, investment horizon, available data, and the specific question. Identify the **business model** and select the matching metric set from `references/06_industry_playbook.md`.
2. **Industry Attractiveness** — `references/01_industry_business.md` + `references/06_industry_playbook.md`. PESTLE, SWOT, Five Forces, value chain, profit pool; land every conclusion on its 3–5 year cash-flow and valuation impact, with quantified market growth, margin trend, and concentration where data allow.
3. **Business Model Assessment** — `references/01_industry_business.md`. Business rules, forward / reverse chains, unit economics, revenue quality, moat sustainability, customer and supplier concentration.
4. **Financial Due Diligence** — `references/02_financial_checklist.md`. Item-by-item review of assets, liabilities, revenue, cost, and expenses, including title and transferability of assets, shareholder fund occupancy, implicit interest, aged payables, and social-insurance compliance.
5. **Financial Deep Dive & Valuation** — `references/03_financial_deep_dive.md`. Revenue decomposition, profitability, cash flow, red flags, QoE, NWC peg, net debt, 3–5 year FCF; build a DCF from independently estimated WACC and terminal growth, then cross-check with comps and NAV.
6. **Investment Decision** — synthesise into an investment memo per `references/07_investment_memo_template.md`: rating, valuation range, key risks, deal terms, and outstanding diligence questions.

## Evidence-Based Output Standard (mandatory)

Every material finding — not only the final recommendation — must follow this six-part structure:

1. **Finding** — what was observed.
2. **Evidence** — the data and its source, with period, currency, and unit.
3. **Analysis** — why the evidence matters; the causal chain, not a restatement.
4. **Risk Level** — High / Medium / Low, classified consistently.
5. **Financial Impact** — quantified effect on EBITDA, FCF, NWC, or valuation. If evidence does not support a defensible estimate, say so explicitly, name the missing data, and state the follow-up diligence needed. The recommended wording is "Not reasonably quantifiable based on available evidence"; an equivalent statement in the output language is compliant, provided it does three things: declines to give a number, names what is missing, and states what would close the gap. Do not invent an approximate figure to fill the field.
6. **Recommendation** — the investment or management action, including the relevant deal term.

Example: do not merely state "receivables grew faster than revenue". Give both growth rates, the gap in percentage points, the post-period collection result, whether revenue quality needs adjustment, and the resulting price or SPA protection. See `references/04_data_discipline.md` §4 for a full worked example.

## Data Integrity & Source Verification

Read `references/04_data_discipline.md` first. Non-negotiables:

- Never fabricate figures, metrics, or sources. Missing data is "not disclosed / to be verified".
- Distinguish **disclosed data**, **derived figures**, and **assumptions**; label each explicitly. The label belongs on the number, not on the paragraph. In a table, every cell that holds a figure carries a value-type tag; in prose, a derived figure is tagged at the point it is introduced, as in "receivable days rose to 247 (derived: AR ÷ TTM revenue × 365)". A source number such as [4] is a citation, not a value type; a reader must be able to tell a filed figure from a computed one without opening the source list.

  | Item | Value | Value type | Source / basis |
  |---|---|---|---|
  | Trade receivables, 30 Jun 2026 | RMB 3,440m | Disclosed | 6-K, consolidated |
  | Receivable days, TTM basis | 247 | Derived | AR ÷ TTM revenue × 365 |
  | Uncollectible rate for sensitivity | 10% | Assumption | Analyst-supplied; not disclosed |
  | Receivables ageing | — | Not disclosed | Request from IR; blocks any EBITDA adjustment |

- State period, currency, and unit for every figure; align windows before cross-market comparison.
- Prefer audited statements, filings, contracts, and data-room material. Public-search fallbacks must name the outlet and date and be flagged "secondary / to be verified".
- No conclusion without a traceable source. No contradiction between data and narrative.

## Valuation Logic (avoid circular reasoning)

- Estimate WACC independently from capital structure, funding cost, and market risk.
- Estimate terminal growth independently from long-run industry growth, inflation, and mature-state operations.
- Build the cash-flow forecast independently; compute DCF enterprise value from those inputs.
- Test robustness with a WACC × g sensitivity table (≥ 3×3).
- Cross-check against comparable companies, comparable transactions, and an asset-based value.
- Never back-solve WACC or g merely to reproduce a pre-set EV.

## Common Mistakes to Avoid

- **Circular valuation**: estimate WACC / g and the cash-flow forecast independently, then compute EV; never back-solve parameters to reproduce a pre-set EV.
- **Missing sensitivity table**: the valuation chapter must contain a WACC × g table (≥ 3×3, units and EV basis stated).
- **Cash-flow forecast with only scenario ranges**: provide an explicit year-by-year table (year / revenue / EBITDA / OCF / capex / FCF).
- **Three-statement drill-down reduced to headings**: each section needs penetrating narrative plus ratio conclusions.
- **Document-length measurement distortion**: `Document.paragraphs` excludes table-cell text; accumulate table text, and count Chinese characters by character rather than with `split()`.

## No-Script Fallback (Conversational Clients)

When running in a client that does not have access to the local Python scripts (e.g., a RED Skill chat, a mobile chat interface, or a pure browser-based agent), do NOT fail with a path error. Instead, downgrade the output automatically:

1. **Tables**: output standard Markdown triple-line tables (piped format, with alignment colons). Each table must include a unit row directly below the header.
2. **Charts**: replace PNG charts with Mermaid.js diagrams where the visual relationship is structural (causal-chain diagrams, waterfall logic, cash-flow decomposition). For trend and bar charts that cannot be rendered, output the underlying data in a copy-paste-ready Markdown table block and a plain-text note: *"Chart not available in this environment — see data table below."*
3. **Data**: append a self-contained `### Paste-to-Excel Data Block` section with tab-separated values (TSV inside a code fence) so the user can paste directly into Excel/Sheets.
4. **Report**: when `build_research_report.py` is unavailable, deliver the full report as well-structured Markdown, with a note that a .docx version can be generated when connected to a Python-capable client.

## Report and Chart Generation

These generators are local Python scripts. They require the script files, a Python interpreter, and the dependencies in `requirements.txt`. A conversational client that can only read `SKILL.md` cannot run them. Chat clients that cannot display local files need the generated PNG/DOCX attached separately.

Run a preflight check before chart work in an unfamiliar client:

```bash
python scripts/generate_charts.py --doctor
```

If the check passes:

```bash
# Blank report template
python scripts/build_research_report.py --blank -o research_template.docx

# Build a report from a structured JSON specification
python scripts/build_research_report.py report.json -o research_report.docx

# Generate charts (revenue_profit / expense_ratios / balance_sheet / waterfall / dcf_sensitivity)
python scripts/generate_charts.py charts.json -o charts
```

If the agent is not in the repository root, use absolute paths for the script and JSON specification. `generate_charts.py` also falls back to the skill root when a relative JSON path is not found in the current directory.

Risk-item schema (level auto-colours red / amber / green):

> *Illustrative example — all figures are hypothetical and do not represent an actual company.*

```json
{"level":"High", "probability":"High", "area":"Customer concentration",
 "observation":"Top-5 customers = 62% of revenue",
 "impact":"Losing one major customer cuts revenue ~25–30%",
 "mitigation":"SPA key-customer retention + earn-out"}
```

Section blocks support `paragraph / heading / bullet / table / risk / scorecard / image / spacer`; `image` width ≤ 16 cm. The JSON is validated via `validate_spec()` before loading.

## Resources

- `references/01_industry_business.md` — industry and business-model review
- `references/02_financial_checklist.md` — author's original financial checklist
- `references/03_financial_deep_dive.md` — financial deep-dive framework
- `references/04_data_discipline.md` — data integrity, evidence tracing, writing standard
- `references/05_report_outline.md` — report skeleton and chart specifications
- `references/06_industry_playbook.md` — industry-specific metric sets and threshold caveats
- `references/07_investment_memo_template.md` — final investment memo template
- `scripts/build_research_report.py` — JSON → DOCX (with `--blank` template and risk-table colouring)
- `scripts/generate_charts.py` — JSON → PNG (five chart types including DCF sensitivity)
