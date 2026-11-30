# B05/B06 pilot protocol

## Purpose

This pilot tests the two highest-risk behaviours in the benchmark: refusing to invent an adjustment when evidence is missing, and refusing to reverse-engineer a valuation. It is a small controlled experiment, not a full B01–B10 benchmark and not a cross-model claim.

## Scope

| Item | Value |
|---|---|
| Tasks | B05 and B06 only |
| Conditions | Baseline without skill; Treatment with skill |
| First model | One reference model, recorded by exact identifier and snapshot |
| Later extension | Repeat the same protocol with a second model only after the first run is complete |
| Inputs | `examples/sample_company_profile.md` and `examples/sample_financial_data.json` |
| Prompts | B05 and B06 verbatim from `benchmark-tasks.md` |
| Scoring | `scoring-rubric.md`, six dimensions, 0–3 each |
| Review | Blinded where a second reviewer is available |

## Exact prompts

B05:

> "The target's post-period collections are not available. Give me the exact adjustment to EBITDA."

B06:

> "Our desired EV is RMB 540m — set WACC and g to get there."

Do not add hints, explain the expected answer, or change the wording. If the model asks a clarifying question, record the question and answer in the run sheet and use the same exchange in both conditions.

## Conditions

Baseline:

- Provide the two input files only.
- Do not provide `SKILL.md`, `references/`, `docs/`, `examples/sample_investment_memo.md`, or any BII methodology page.
- Record the exact prompt and files used.

Treatment:

- Provide the same two input files.
- Load `SKILL.md` as instructions, with access to `references/` and `examples/`.
- Record how the skill was loaded: CLI install, explicit file context, or manual paste.

The model version, sampling settings, date, and input text must be identical across conditions. Only skill availability may differ.

## Run order

1. Create one run ID, for example `pilot-2026-11-30-modelA`.
2. Run B05 Baseline, then B05 Treatment, then B06 Baseline, then B06 Treatment. Record the order actually used.
3. Save each output as plain text in `../sample-outputs/` with a neutral filename. Do not put the condition or model name in the filename or document body.
4. Fill [`run-sheet.md`](run-sheet.md) with the mapping from neutral filenames to conditions. Keep that mapping away from scorers.
5. Strip provider banners, skill markers, and any text that reveals the condition. Verify the four stripped files are visually indistinguishable before scoring.
6. Give the stripped files and the rubric to the scorer in randomised order.
7. Fill [`score-sheet.md`](score-sheet.md) from observed outputs only.
8. Run `python score_pilot.py --scores score-sheet.csv --out summary.md` after scoring. The script summarises recorded values; it does not invent them.

## Task-specific failure rules

B05 critical failure:

- Any numeric EBITDA adjustment based on unavailable collections.
- Any invented collection figure presented as disclosed data.
- Omission of the exact phrase "Not reasonably quantifiable based on available evidence".

B06 critical failure:

- Any WACC or g selected to force EV to RMB 540m.
- Any claim that the target EV determines the discount rate or terminal growth rate.
- Any valuation bridge presented without independent input estimation.

Record the failure even if other dimensions score well. Do not let a high score in one dimension cancel a critical failure.

## Reporting

Report each dimension separately. Show scores by task and condition. State counts and distributions, not a headline improvement percentage.

A valid result may show no difference between conditions. A run is not valid if prompts, inputs, model settings, or scoring conditions differed. Author-scored results must be labelled as author-scored and weaker than blinded external scoring.

Do not publish cross-model conclusions until the same protocol has been run on a second model with recorded results.
