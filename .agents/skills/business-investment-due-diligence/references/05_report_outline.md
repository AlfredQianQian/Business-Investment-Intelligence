<!-- Author: QIAN QIAN (Alfred) -->

# Report Skeleton and Chart Specifications

## Report Sections (18 + Appendix)

| Section | Title | Key points |
|----|------|------|
| 1–2 | Executive summary / core conclusions | Rating or judgement, three reasons, biggest risk, recommended action |
| 3 | Entity and scope definition | Subject, period, data sources, basis of presentation |
| 4 | Industry and competitive structure | PESTLE, SWOT, Five Forces, value-chain positioning |
| 5 | Business model and product | Business rules, forward / reverse chains, unit economics |
| 6 | Revenue quality | Volume/price split, recurring share, concentration, recognition aggressiveness |
| 7 | Cost and expense structure | Materials–labour–overhead, fixed / variable, payroll and subsidies, entertainment-expense matching |
| 8 | Asset quality | Receivables and post-period collections, construction in progress, intangibles and goodwill |
| 9 | Debt structure and hidden liabilities | Aged payables, shareholder-loan interest, social-insurance base, pledges and covenants |
| 10 | Cash-flow and balance-sheet health | OCF / net profit, cash runway, turnover, leverage |
| 11 | Earnings quality (QoE) | Adjustment bridge, sustainable EBITDA |
| 12 | Working capital and net debt | Normalised NWC, peg, net-debt bridge, off-balance-sheet items |
| 13 | Financial-manipulation risk | Techniques / red flags / evidence / severity / overstated-profit estimate |
| 14 | Legal and compliance | Litigation, IP, environmental, labour, antitrust, legacy agreements, data compliance |
| 15 | Cash-flow forecast | 3–5 year year-by-year FCF table + key assumptions + scenario ranges |
| 16 | Valuation reasonableness | Comps / DCF (WACC × g sensitivity) / NAV triangulation |
| 17 | Risk register | Level / probability / quantified impact / mitigation |
| 18 | Conclusions and recommendations | Two-perspective takeaways, pricing and terms implications |
| Appendix | Data and sources | Key data tables, source list, timestamps, basis of presentation, disclaimer |

## Chart Specifications

Chart JSON structure: `{"charts": [{"type": "...", "cfg": {...}, "title": "..."}]}`

| type | Purpose | Key cfg fields |
|------|------|--------------|
| `revenue_profit` | Revenue-cost bars + net-margin line | `periods` / `revenue` / `cost` / `net_margin` |
| `expense_ratios` | Multi-line expense-ratio trends | `periods` / `series` |
| `balance_sheet` | Asset/liability bars + gearing line | `periods` / `assets` / `liabilities` / `leverage` |
| `waterfall` | P&L waterfall bridge | `steps`: list of `{"label": ..., "value": ..., "total": true}` |
| `dcf_sensitivity` | DCF sensitivity heatmap | `wacc` / `g` / `ev` 2-D arrays; optional `base: [row, col]`, `unit` |

`wacc` and `g` are **fractions**: pass `0.09` for 9%, not `9.0`. Values above 1 emit a warning because the axis would otherwise show 900%. Heatmap labels switch to white on dark cells (`im.norm(value) > 0.60`) so high-EV cells stay readable.

Aliases accepted for backward compatibility: `years` → `periods`, `margin` → `net_margin`, `ratio` → `leverage`, and `labels` + `values` (parallel arrays) → `steps`. Both the nested `{"type", "cfg", "title"}` form and a flat form work. See `examples/sample_charts.json` for a runnable specification.

## Report JSON Block Types

Blocks appear in `sections[].blocks[]` and `appendix[].blocks[]`. Unknown types fail `validate_spec()`.

| type | Key fields | Notes |
|---|---|---|
| `paragraph` | `text`, `size`, `bold` | `**bold**` inline markup supported |
| `heading` | `text`, `level` | |
| `bullet` | `text` | |
| `table` | `headers`, `rows`, `col_widths` | `col_widths` is in **inches**; fixed layout and `tblGrid` are written so Word / LibreOffice honour it |
| `risk` | `level`, `area`, `observation`, `impact`, `mitigation`, … | Legacy single-risk block; multiple consecutive blocks repeat the header |
| `risk_list` | `risks`: array of risk objects (`items` accepted as alias) | **Preferred for a risk register** — one table, one header, colour-coded rows |
| `scorecard` | `rows`, `headers` | Severity column is colour-coded |
| `image` | `path`, `width_cm`, `caption` | `width_cm` capped at 16 cm |
| `spacer` | — | |

## Rendering Constraints

- Control image width with `Cm()`, **≤ 16 cm** (usable page width ≈ 16 cm); never pass the number to `Inches()` as if it were inches.
- Use a consistent CJK font (Microsoft YaHei) for Chinese text; use Calibri / Arial for Latin text.
- Charts must call `tight_layout()`; leave 10–15% headroom on the y-axis for data labels; keep diagram card text ≤ 6 characters per line so text stays inside the box.
- Validate with `validate_spec()` before generating a report: section structure, block-type whitelist, unique section ids; an invalid spec aborts with an error rather than silently producing an incomplete report.
- Risk levels accept "high / medium / low", "High / Medium / Low", "H / M / L", and their Chinese equivalents; they are normalised and colour-coded automatically; unrecognised values warn but do not interrupt rendering.
