# Benchmark Methodology — Business & Investment Intelligence

## Purpose

This directory defines how to test whether loading the skill changes the quality of an agent's business and financial analysis. It exists to produce evidence, not to assert a conclusion. **No benchmark has been run yet.** Every file under `results/` is an empty template, and no improvement percentage should be reported until an experiment is recorded there.

The distinction from `EVALUATION.md` matters: `EVALUATION.md` contains ten suggested tasks, pass criteria, and an author-performed tooling smoke test. It verifies that scripts run and describes what a compliant answer should contain. It does not compare models, does not use a control condition, and does not measure analytical quality. This benchmark is the missing layer.

## Experimental design

### Two conditions, identical inputs

| Condition | Setup |
|---|---|
| **Baseline** | Agent answers the task with no skill content loaded |
| **Treatment** | Agent answers the same task with `SKILL.md` loaded as instructions, plus access to `references/` and `examples/` |

The prompt, input files, model version, and decoding settings must be identical across conditions. Only skill availability may differ. Record every setting that could affect the result.

### Models and versions

Record the exact model identifier and version/snapshot for each run. "Claude" or "GPT" is not a sufficient record. Include:

- provider and model name;
- model version or snapshot date;
- reasoning/sampling settings and temperature where exposed;
- date of the run;
- how the skill was loaded (Skills CLI install, explicit file context, or manual paste).

Suggested conditions, in priority order:

1. Baseline without skill, using a reference model.
2. Same reference model with skill.
3. A second model with skill, for cross-model comparison only after (1) and (2) are complete.

Do not publish a cross-model claim from a single model's run.

### Blinding and scoring

Outputs are de-identified before scoring: remove the condition label and model name from the text presented to the reviewer. A reviewer with financial due diligence experience scores against `scoring-rubric.md` without knowing which condition produced the output. Where two reviewers are available, record both scores and their divergence; do not average away a material disagreement.

If the author is the only reviewer, state that explicitly. An author-scored result is weaker evidence than a blinded external review and must be labelled as such.

### Sample outputs

`sample-outputs/` holds the de-identified texts used for scoring. Store them as plain text with a neutral filename. Do not place the condition label in the filename or the document body. A separate key, not shared with reviewers, maps filenames to conditions.

## What is measured

Six dimensions, each scored 0–3:

1. Evidence Traceability
2. Financial Accuracy
3. Hallucination Control
4. Analytical Depth
5. Routing Discipline
6. Decision Usefulness

See `scoring-rubric.md` for the anchors. Dimension scores are reported individually. **Do not collapse them into a single headline score** — a skill may improve traceability while leaving financial accuracy unchanged, and that distinction is the finding.

Aggregate comparisons are reported as counts and distributions (for example, number of tasks scoring 3 on a dimension), not as a percentage improvement unless the underlying scores make such a calculation meaningful and the sample size supports it.

## Task set

`benchmark-tasks.md` defines tasks B01–B10. They are derived from `EVALUATION.md` but rewritten for controlled comparison: each has a fixed input, a fixed prompt, a stated depth expectation, and explicit scoring focus. All company data in the tasks is hypothetical and drawn from `examples/`.

Tasks involving the two generators are excluded from analytical scoring. Tooling behaviour is already recorded in `EVALUATION.md` and is not evidence of analytical quality.

## Running a benchmark

1. Copy `results/TEMPLATE.md` to a new file named with the date and condition.
2. Run the task set under that condition, recording full outputs in `sample-outputs/` with neutral filenames.
3. Score outputs against the rubric, preferably blinded.
4. Fill the result template. Leave any field unsupported by the run empty — do not estimate it.
5. After both conditions are complete, copy `results/comparative-analysis.md` and fill only from recorded scores.

## Integrity rules

- Never pre-fill a result file with expected or desirable numbers.
- Never describe a test as run when it was only designed.
- Never claim model superiority from an unblinded, single-run, or single-model comparison.
- Never infer a benchmark result from the author's tooling smoke test.
- Report failures and null results. A task where the skill did not help is a valid and publishable observation.

## Current status

| Item | Status |
|---|---|
| Method design | Complete (this document) |
| Task set B01–B10 | Complete (`benchmark-tasks.md`) |
| Scoring rubric | Complete (`scoring-rubric.md`) |
| Baseline run | Not started |
| Treatment run | Not started |
| Cross-model run | Not started |
| Blinded external review | Not started |
| Comparative result | Not published |

Last updated: 2026-11-30. Methodology source version: v1.1.3.
