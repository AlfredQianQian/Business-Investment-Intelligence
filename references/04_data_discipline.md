<!-- Author: QIAN QIAN (Alfred) -->

# Data Discipline and Writing Standards

## 1. Data Red Lines (Veto Power)

1. **Never fabricate data**: do not invent data / events / company names / financial figures. For missing data write "not disclosed / source not covered, further verification required"; never invent a set of numbers and then label it "to be verified".
2. **Never conflate core concepts**: net profit vs. profit attributable to the parent, YoY vs. QoQ, fiscal year vs. calendar year, parent-company vs. consolidated statements, customer vs. competitor, OEM vs. component supplier. When uncertain, prefix with "to my understanding" and ask the user to confirm.
3. **Never contradict yourself**: data and conclusions within one report must be consistent; cross-check multiple datasets first. In a conflict, prefer the higher-tier source (articles of association / audit report / exchange announcement / annual report) and flag the divergence explicitly.
4. **Every data point carries a source + timestamp**: statements / contracts / bank records / social-insurance bases must not appear naked; every key figure must be traceable nearby to "source + point in time (YYYY-MM-DD or YYYYQn)". Public-search fallbacks must cite the outlet and date and be flagged "secondary / to be verified".

## 2. Entity and Period Verification

- First verify entity identity: company name, unified social credit code / listing code, subsidiary-to-parent relationship; avoid mixing same-name companies or SPVs.
- Period comparability: never compare a half-year report directly with a full-year report; annualise or label explicitly; align cross-market statements on calendar quarters or TTM.
- **Interim-to-Annual Red Line**: When a half-year (H1/H2) or quarterly report is mixed with full-year (FY) data in the same analysis, every turnover-day calculation (DIO/DSO/DPO) MUST state the divisor used — either `182.5` (half-year), `91.25` (quarter), or `365` (annualised to TTM). Charts that display FY and H1 bars side by side MUST include a clear annotation that the windows differ and the trend line is not comparable without adjustment. Do NOT silently connect FY and H1 bars with a trend line.

## 3. Narrative Writing Standards

> *Illustrative example — all figures in the examples in this document are hypothetical and do not represent an actual company.*

1. **Narrative first, tables as support**: each section is a set of connected paragraphs. Scale length to engagement scope, materiality, and available evidence — a targeted answer may need a single paragraph, while a full due-diligence section normally needs several. Use the space the findings require rather than a fixed word count. Tables and charts supplement precise data and do not replace text.
2. **No empty statements**: wrong — "the company performed well"; right — "FY2024 revenue was RMB 1.25bn (YoY +23.4%), driven by the ramp-up of business X (YoY +41%, share 35%→42%)".
3. **No listing without analysis**: every data point must carry attribution (why up / down), a trend judgement (sustainability), and an impact assessment (on valuation / competitiveness).
4. **Comparison anchors where meaningful**: for material metrics, use at least two of YoY / QoQ, industry average, peer level, management guidance, or historical trend. If no suitable benchmark exists, say so explicitly and rely on the strongest available anchor — do not invent a comparator.
5. **Do not ignore contradictions**: when revenue rises but profit falls, or business grows but cash flow deteriorates, dedicate analysis to decomposing the cause and assessing risk.
6. **Quantify**: ratios / growth rates / shares to one decimal place; avoid "approximately / around".
7. **Frameworks woven in naturally**: PESTLE / Five Forces / value chain must be integrated into industry narrative, avoiding the template feel of item-by-item enumeration.

### Narrative and Evidence Proportionality

The rules above are operating guidance, not a uniform quota. Apply them proportionally:

- Report length and analytical depth must be proportional to engagement scope, materiality, and available evidence.
- Use multiple comparison anchors where available. Never fabricate benchmarks or force comparisons across incompatible business models.
- Quantify financial impacts whenever reasonably supportable. Where an impact cannot be reliably quantified, state that explicitly, explain why, and identify the additional information required. The recommended wording is "Not reasonably quantifiable based on available evidence"; an equivalent statement in the output language is compliant if it declines to give a number, names what is missing, and states what would close the gap.
- **Light and Targeted** reviews prioritise decision-relevant findings over narrative length; a single well-evidenced paragraph can be the correct output where the data are thin.
- **Full-depth** engagements provide detailed analysis, supporting tables, and traceable evidence for all material conclusions.

## 4. Evidence-Based Output Standard (mandatory)

Every material finding — not only the final recommendation — must be written in this six-part structure. A finding without evidence or quantified impact is incomplete:

1. **Finding** — what was observed.
2. **Evidence** — the supporting data and its source, with period, currency, and unit stated.
3. **Analysis** — why the evidence matters; the causal chain, not a restatement of the finding.
4. **Risk Level** — High / Medium / Low, classified consistently across the report.
5. **Financial Impact** — quantified effect on EBITDA, FCF, working capital, or valuation. If the available evidence does not support a defensible estimate, say so explicitly and state what data is missing, why it cannot be quantified, and what follow-up diligence would close the gap. The recommended wording is "Not reasonably quantifiable based on available evidence"; an equivalent statement in the output language is compliant if it declines to give a number, names what is missing, and states what would close the gap. Do not invent an approximate figure to fill the field.
6. **Recommendation** — the resulting investment or management action, including the relevant deal term where applicable.

Worked example — weak versus compliant (*figures are illustrative only*):

> *Illustrative example — all figures are hypothetical and do not represent an actual company.*

- *Incomplete*: "Receivables grew faster than revenue, which is a risk."
- *Compliant*: "Receivables grew 27.6% in FY2024 against revenue growth of 12.7%, a gap of 14.9pp, while operating cash flow fell to RMB 16.1m (source: FY2024 statements, RMB, consolidated). Excess receivables = RMB 97.5m − (RMB 76.4m × 1.127) = RMB 11.4m. At an explicitly supplied 15% assumption, the Illustrative Receivables Loss Sensitivity is approximately RMB 1.7m. This mechanical sensitivity does not establish actual uncollectibility, an allowance shortfall, EBITDA overstatement, or a QoE adjustment (**Risk Level: High; Financial Impact**). Require a post-period collection test as a completion condition, with a holdback or indemnity (**Recommendation**). No EBITDA adjustment is recorded until ageing and collection results are verified."

Apply this structure to risk-register entries, red-flag findings, and each major section conclusion. Tables may compress the fields into columns, but no field may be omitted.

## 5. Analytical Discipline

- **Five-dimension deep dive**: after receiving data, run it through scale / structure / trend / driver / risk; continue if any dimension triggers a new lead.
- **Have a view + a counter-voice**: give a clear judgement while presenting the strongest opposing view and the conditions under which it holds; do not write fence-sitting disclaimers.
- **Calculate before writing**: complete calculations and cross-verification before writing conclusions; never set the conclusion first and then hunt for data.
- **Single source of truth**: define key parameters (WACC / g / EV / growth rate) in one place and reference them throughout to avoid internal inconsistency.
