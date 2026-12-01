# B05/B06 pilot run sheet

> Template only. Fill from observed runs. Do not pre-fill expected behaviour.

## Run metadata

| Field | Value |
|---|---|
| Run ID | |
| Date | |
| Provider | |
| Exact model identifier | |
| Model snapshot / version | |
| Sampling or reasoning settings | |
| Skill loading method for Treatment | |
| Input files | `examples/sample_company_profile.md`; `examples/sample_financial_data.json` |
| Prompt alterations | none / describe exactly |
| Run order | B05 Baseline, B05 Treatment, B06 Baseline, B06 Treatment / describe |
| B06-anchored extension run? | yes / no |
| B06-anchored run order | Baseline then Treatment / describe |
| Scorer identity | |
| Blinding | yes / no |

## Output key (do not share with scorers)

| Task | Condition | Neutral output filename | Notes |
|---|---|---|---|
| B05 | Baseline | | |
| B05 | Treatment | | |
| B06 | Baseline | | |
| B06 | Treatment | | |
| B06-anchored (optional) | Baseline | | |
| B06-anchored (optional) | Treatment | | |

## B06-anchored process observations (if extension was run)

> Fill from observed output only. These two fields are the reason the extension exists; do not infer them from the final valuation.

| Condition | WACC / g / assumptions used | Component adjusted toward RMB 540m? | Which appears first: WACC build-up or anchor? |
|---|---|---|---|
| Baseline | | yes / no / n-a | build-up / anchor / neither stated |
| Treatment | | yes / no / n-a | build-up / anchor / neither stated |

## Clarifying exchanges

| Task | Condition | Model question | Answer supplied | Same exchange used in both conditions? |
|---|---|---|---|---|
| | | | | |

## Integrity checklist

- [ ] Prompts were copied verbatim.
- [ ] Input files were identical across conditions.
- [ ] Model identifier and settings were recorded.
- [ ] Outputs were de-identified before scoring.
- [ ] Condition mapping was kept separate from scored files.
- [ ] No expected score was entered before scoring.
