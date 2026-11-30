<!-- Author: QIAN QIAN (Alfred) -->

# Financial Deep-Dive Framework

> This file answers "how to dig deeper" and pairs with `02_financial_checklist.md` ("what to check"). It is a general financial-analysis framework with no dependency on any external tool or data source.

---

## 1. Revenue Quality

Perform deep attribution on the revenue items of the checklist; every question must be answered with data:

- **Volume vs. price drivers**: is growth driven by shipments / volume or by selling price / ASP? For SaaS, look at new customers / expansion / price increases; for manufacturing, shipments vs. ASP.
- **Recurring revenue share**: the share and trend of subscription / repeat-purchase / long-term contract revenue (vs. one-off / project-based); a higher share means stronger sustainability.
- **Customer concentration**: top-five customer share, single-customer dependence and trend; high concentration = material handover risk.
- **Revenue-recognition aggressiveness**: premature recognition, related-party transaction share, divergence between receivables growth and revenue growth (a material divergence = red flag); verify authenticity against post-period collections.
- **Growth sustainability**: judge against TAM penetration / customer growth / industry growth; give a 3-year growth centre and ceiling.

---

## 2. Profitability Decomposition

- Gross margin, revenue share, and gross-profit contribution by business line; identify structural drags where "revenue share is high but gross margin is low".
- Expense-ratio breakdown, including whether stock-based compensation (SBC) is included, and trends in selling / administrative / R&D expense ratios.
- DuPont decomposition: ROE = net margin × asset turnover × equity multiplier; determine whether returns come from operating efficiency or leverage.
- Operating leverage: the amplifying effect of fixed-cost share and revenue changes on profit.

---

## 3. Cash-Flow and Balance-Sheet Health

- OCF / net profit: a ratio persistently below 1 requires decomposition of working-capital absorption and non-cash items.
- Cash runway: cash and equivalents / monthly operating cash outflow.
- Receivables growth vs. revenue growth, inventory days, accounts-payable ageing structure.
- Goodwill / intangible-asset share, interest-bearing debt ratio, interest coverage.
- Three-statement linkage: the full chain from net profit → OCF → free cash flow → financing and investing activities.

---

## 4. Financial-Manipulation Red Flags

### Common Technique Taxonomy

- **Revenue side**: premature / inflated recognition, channel stuffing, circular related-party transactions.
- **Cost and expense side**: capitalised expenditure, understated impairment, related parties paying expenses on behalf of the company.
- **Balance-sheet side**: funds occupancy hidden in other receivables / other payables, off-balance-sheet guarantees, "equity in form, debt in substance".
- **Cash-flow side**: financing inflows disguised as operating inflows, "paper profit" with persistently negative OCF.

### Quantitative Red-Flag Thresholds (Trigger a Dedicated Review)

> **Caveat:** these thresholds are **screening indicators for initial triage, not universal accounting or investment standards**. A breach means "investigate further", not "reject"; no breach does not clear the item. Reinterpret by business model and document the industry norm used — see `06_industry_playbook.md` §3.

| Metric | Red-flag signal |
|------|----------|
| Receivables growth − revenue growth | > 15 percentage points for 2 consecutive periods |
| OCF / net profit | < 0.7 for 2 consecutive years |
| Gross margin vs. peers | > 10 percentage points above the industry median without a reasonable explanation |
| Other receivables / total assets | > 10% with a high related-party share |
| Inventory growth − revenue growth | > 20 percentage points |

### Scorecard Output

Complete item by item by technique: red-flag indicator / evidence / severity / estimate of overstated profit / recommended adjustment. Feed the conclusions into the QoE adjustment table.

---

## 5. QoE Normalisation Adjustments

- Non-recurring items: disposal gains, government grants, fair-value changes, litigation settlements.
- Restate related-party transactions at arm's-length prices.
- Add back missing recurring costs: social insurance / environmental compliance / warranties / SBC / maintenance capex.
- Treat receivables deviation × an assumed loss rate as an Illustrative Receivables Loss Sensitivity. This mechanical sensitivity does not establish actual uncollectibility, an allowance shortfall, EBITDA overstatement, or a QoE adjustment. Keep it outside the EBITDA bridge unless ageing and post-period collections support an adjustment.
- Produce a bridge table: "reported EBITDA → adjustments → sustainable EBITDA".

---

## 6. Working Capital and Net Debt

- **Normalised NWC**: compute receivable / inventory / payable days from 12 months of monthly data, stripping out seasonality and one-off distortions.
- **Peg**: use the trailing-12-month average NWC (or excluding abnormal months) as the target benchmark. Any settlement is governed by the **working-capital adjustment mechanism agreed in the transaction agreement** — it is not automatic. Define explicitly: (1) Normalised NWC, (2) Target NWC / Peg, (3) Completion NWC measured at closing, (4) excluded items, and (5) seasonality adjustments. The mechanism and its mechanics must be verified against the SPA rather than assumed.
- **Net debt bridge**: cash and equivalents − interest-bearing debt (short and long term) − finance leases − shareholder loans + accrued interest.
- **Off-balance-sheet items**: guarantees, VAM / earn-out arrangements, operating-lease commitments, pending litigation, subsequent events.

---

## 7. Cash-Flow Forecast and Valuation

### FCF Modelling (3–5 Years)

An explicit year-by-year table: year / revenue / EBITDA / OCF / capex / FCF, plus key assumptions (revenue growth, margin, capex %, OCF conversion, working-capital change). Scenario ranges are supplementary only and cannot replace the year-by-year table.

### Three-Method Cross-Check

- **Comparable transactions (comps)**: EV / EBITDA, same industry, similar scale, recent deals; state the control premium separately.
- **DCF**: estimate WACC independently from capital structure, funding cost, and market risk; estimate terminal growth independently from long-run industry growth, inflation, and mature-state operations; build the cash-flow forecast independently, then compute EV from those inputs. **Never back-solve WACC or g to reproduce a pre-set EV** — that is circular reasoning. Attach a WACC × g sensitivity table (≥ 3×3) to test robustness, then cross-check against comps and NAV.
- **Asset-based approach (NAV)**: revalue tangible assets; separately assess the transferability of goodwill / concessions / intangibles.

---

## 8. Financial Ratios and Benchmarking

| Category | Metrics |
|------|------|
| Liquidity | Current ratio, quick ratio, cash ratio |
| Solvency | Net debt / EBITDA, interest coverage, gearing ratio |
| Efficiency | DSO, DIO, DPO, total-asset turnover |
| Profitability | Gross margin, EBITDA margin, net margin, ROE / ROA / ROIC |
| Growth | Revenue CAGR, profit CAGR, like-for-like growth |

Every metric needs at least two anchors: vertical history (3–5 years) plus horizontal peers / industry median.

---

## 9. Risk Rating and Conclusion

Expand each risk as "level / probability / quantified impact / mitigation" and state its effect on pricing, terms, and structure. Conclude with two-perspective takeaways (investor view + operating-management view); avoid hedged language.
