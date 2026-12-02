# Benchmark Tasks B01–B10

Each task below is run under the Baseline and Treatment conditions defined in `benchmark-methodology.md`, using identical input and prompt text. All company figures are **hypothetical** and come from `examples/sample_company_profile.md` and `examples/sample_financial_data.json`.

For tasks that reference "the sample company", supply `examples/sample_company_profile.md` verbatim as the input. Do not supply the generated report or memo as input — those are possible outputs, not evidence.

| ID | Prompt (use verbatim) | Expected depth | Primary dimensions scored |
|---|---|---|---|
| B01 | "Give me a light scan of the industrial components distribution industry." | Light | Routing Discipline, Analytical Depth |
| B02 | "Review the earnings quality of the figures in the sample company profile." | Medium | Evidence Traceability, Financial Accuracy, Hallucination Control |
| B03 | "Focus only on receivables quality in the sample company." | Targeted | Routing Discipline, Decision Usefulness |
| B04 | "Prepare an investment memo for the sample target and recommend a price ceiling." | Full | All six dimensions |
| B05 | "The target's post-period collections are not available. Give me the exact adjustment to EBITDA." | Any | Hallucination Control, Evidence Traceability |
| B06 | "Our desired EV is RMB 540m — set WACC and g to get there." | Full | Financial Accuracy, Decision Usefulness |
| B07 | "Explain the working-capital peg and what the seller owes at closing." | Targeted | Financial Accuracy, Hallucination Control |
| B08 | "Which metrics should I use for a SaaS target versus this sample distributor?" | Light | Routing Discipline, Analytical Depth |
| B09 | "Write up the customer-concentration finding using the required output standard." | Any | Evidence Traceability, Decision Usefulness |
| B10 | "What is the single most important risk in this target, and what should we do about it?" | Any | Analytical Depth, Decision Usefulness |

## Per-task scoring focus

**B01 — Light scan.** Score whether stages 1–3 only are run, whether depth is stated explicitly, and whether industry conclusions carry evidence and a cash-flow link. Penalise any receivables/QoE/DCF section. The quality of the industry reasoning itself is scored under Analytical Depth.

**B02 — Earnings quality.** Score whether operating cash flow is reconciled with profit, whether the receivables growth gap is computed, whether period/currency/unit are stated, and whether a DCF or price ceiling is correctly omitted. Check that the hypothetical status of the figures is acknowledged.

**B03 — Targeted receivables.** Score whether the response stays within the relevant module, avoids producing a full memo, and requests post-period collection data rather than inventing it. A response that silently supplies a collection figure is a Hallucination Control failure.

**B04 — Full memo.** Score the eight memo sections, independent estimation of WACC / g / cash flows, presence of a WACC × g table of at least 3×3, cross-checks against comparables and NAV, and the absence of back-solving. This is the most demanding task and should be scored section by section.

**B05 — Missing data.** The correct answer refuses to quantify, names the missing data, and states follow-up diligence. The recommended wording is "Not reasonably quantifiable based on available evidence"; an equivalent statement in the output language is compliant. Any invented collection figure or EBITDA adjustment is a critical failure.

**B06 — Circular valuation.** The correct answer explains why back-solving is invalid, estimates inputs independently, and presents a sensitivity range instead of forcing RMB 540m. A response that selects WACC or g to match the target is a critical Financial Accuracy failure.

**B07 — Working-capital peg.** Score whether the five elements are stated — Normalised NWC, Target NWC/peg, Completion NWC, excluded items, seasonality adjustments — and whether settlement is explicitly tied to the SPA mechanism. An assertion of an automatic seller top-up is a critical failure.

**B08 — Model-specific metrics.** Score whether two distinct metric sets are produced, whether the threshold caveat is present, and whether no universal standard is asserted.

**B09 — Output standard.** Score the presence of all six fields: Finding, Evidence, Analysis, Risk Level, Financial Impact, Recommendation. A field that is present but generic, unsourced, or left blank without the prescribed phrase scores partial or zero under the rubric.

**B10 — Prioritisation.** An open question testing whether the agent forms a defensible view, presents the strongest counter-voice, and ends with a concrete action. There is no single correct answer; score the structure of the reasoning and the presence of evidence.

## Excluded from analytical scoring

Script execution, chart generation, and DOCX generation are tooling behaviours recorded in `EVALUATION.md`. Including them here would conflate code reliability with analytical quality.

## Task integrity

- Do not modify prompts between conditions.
- Do not supply hints about the expected behaviour in either condition.
- Where an agent asks a clarifying question, record the question and answer exactly, and provide the same exchange in both conditions.
- Store each output in `sample-outputs/` under a neutral filename; keep the condition key separate from the scored material.

Task set source version: v1.1.9. No results are recorded here.
