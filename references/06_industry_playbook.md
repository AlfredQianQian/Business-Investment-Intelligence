<!-- Author: QIAN QIAN (Alfred) -->

# Industry Playbook — Metric Selection and Threshold Caveats

Identify the **business model first**, then select the corresponding metric set. Do not apply a single universal financial template across different models. If the target spans multiple models, analyse each material segment separately before consolidating.

## 1. Metric Sets by Business Model

| Business model | Primary metrics | Diagnostic questions |
|---|---|---|
| **SaaS / subscription** | ARR, NRR, gross and net churn, CAC payback, LTV/CAC, gross margin, deferred revenue, Rule of 40 | Is growth from new logos, expansion, or price? Is churn masked by gross-vs-net definitions? Is capitalised software cost inflating margin? |
| **Manufacturing** | ASP, volume, capacity utilisation, yield, DIO, DSO, capex intensity, depreciation burden, fixed/variable cost split | Is volume or price driving growth? Is capex being deferred? Does the cost base scale with the cycle? |
| **Pharma / life sciences** | Pipeline stage and probability of success, regulatory approvals, patent cliff, R&D capitalisation, commercialisation capability, sales-force productivity | How much revenue depends on a single asset or approval? Is R&D expense capitalised aggressively? Is the sales infrastructure in place? |
| **Internet platform / marketplace** | Take rate, GMV, retention / repeat rate, CAC, contribution margin per order, unit economics, network effects, regulatory exposure | Is growth bought through subsidies? Is take rate sustainable? Are network effects real or asserted? |
| **Insurance brokerage** | Premium volume, commission rate, renewal / persistence rate, channel cost, lapse ratio, regulatory capital | Is commission revenue recurring or one-off? Are renewals stable? Is channel cost rising faster than premium? |
| **General / asset-heavy** | ROIC, asset turnover, leverage, interest coverage, maintenance vs. growth capex, collateral headroom | Is return driven by operations or leverage? What is the true maintenance capex requirement? |
| **Brand retail / IP consumer** | SSSG (same-store sales growth), store-level four-wall margin, DIO and inventory ageing by SKU/season, single-brand / single-IP / top-5-SKU concentration, overseas vs. domestic gross-margin gap, franchise vs. direct-sales mix | Is growth store-driven or SSSG-driven? Is one IP or SKU line carrying the portfolio? Is raw-material or finished-goods ageing hiding a write-down? Is the overseas margin premium structural or temporary? |
| **Consumer / AI hardware** | BOM gross margin, channel inventory (sell-in vs. sell-through), return / repair rate, hardware + subscription recurring revenue, unit-level <br/>LTV/CAC, semiconductor lead-time exposure, tariff and supply-chain geography | Is reported margin inflated by channel fill? Is the return rate disclosed and stable? Does the hardware unlock a recurring-revenue stream, or is it a one-off sale? |

## 2. How to Use This File

1. At Stage 1 (Company & Deal Intake), classify the target into one or more models above and state the classification explicitly.
2. At Stages 4–5, prioritise the listed metrics in addition to the common checklist in `02_financial_checklist.md` and the framework in `03_financial_deep_dive.md`.
3. Where a metric is not disclosed, write "not disclosed / to be verified" — do not infer it from a comparable company without labelling the inference.
4. Reconcile the model-specific view with the universal analysis: a strong ARR trend does not offset weak cash conversion, and high capacity utilisation does not offset hidden maintenance capex.

## 3. Threshold Caveat (important)

The quantitative red-flag thresholds in `references/03_financial_deep_dive.md` are **screening indicators for initial triage, not universal accounting or investment standards**. They are deliberately simple triggers that call for deeper work; they are not pass/fail tests and not conclusions.

- A threshold breach means **investigate**, not **reject**. A company may legitimately exceed it because of its business model, growth stage, or industry structure.
- A threshold that is not breached does not clear the item. Absence of a signal is not evidence of absence of risk.
- Always reinterpret thresholds in light of the business model: receivables growth naturally outpaces revenue in a fast-growing subscription business with annual prepayments; high inventory days may be normal in pharma; low reported margins are structural in a marketplace that recognises revenue net.
- Document the industry norm used, the source of that norm, and why the target's deviation is or is not justified. Feed the result into the six-part evidence structure in `04_data_discipline.md`.

## 4. Cross-Model Comparison

When a target spans multiple models or a peer set mixes them:

- Do not average ratios across incompatible models.
- Compare each segment against peers with the same revenue-recognition and cost structure.
- State the basis of comparison explicitly (TTM vs. fiscal year, consolidated vs. segment, currency and unit).
- Flag any conclusion that depends on a cross-model comparison as lower confidence.

## 5. Benchmarking Worksheet (direct use for peer comparison)

The metric sets in Section 1 are designed to be copied into a benchmarking table, not just read. Use the following skeleton for group-level industry comparison. One row per metric; select the rows from the target's business-model set plus the common cash-flow and leverage metrics.

| Metric | Definition / period | Target | Peer A | Peer B | Industry norm | Source + date | Verdict |
|---|---|---|---|---|---|---|---|
| *e.g. NRR* | *TTM, gross retention excluded* | *not disclosed* | *118%* | *106%* | *110–120% (source X)* | *Peer A filing, FY2025* | *In line / not verifiable for target* |

Rules for filling it in:

1. **Fix the definition before reading any number.** "ARR", "take rate", "capacity utilisation" and "renewal rate" differ between companies. Write the definition and the period in the second column and apply it to every peer.
2. **Align period, currency and unit.** TTM against fiscal year, consolidated against segment, or RMB against USD makes the row non-comparable; label it as such instead of converting silently.
3. **Use `not disclosed / to be verified`** rather than a blank cell. A blank is easily mistaken for zero or for an omitted check.
4. **Separate disclosed, derived and assumed values.** Mark derived figures with the formula (e.g. `DSO = AR / revenue × days`) and assumptions with the input used. The norm column must always name its source and date.
5. **Verdict vocabulary:** `Better`, `In line`, `Weaker`, or `Not comparable`. Do not write a verdict where the target value is undisclosed or the definitions differ.
6. **Carry the row into the six-part evidence structure** in `04_data_discipline.md`: a benchmark gap is a Finding only once the norm's source, the target's definition, and the cash-flow / valuation consequence are stated.

This worksheet is a selection and presentation device, not a source of industry norms. It does not supply benchmark values; every norm must be sourced independently.
