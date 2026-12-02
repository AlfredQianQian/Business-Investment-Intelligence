# External feedback log

> Public, unsolicited professional comments and substantive user feedback. These are **not** responses to the formal [`external-review/`](README.md) review pack and are **not** validation results. A comment is recorded here only when it contains methodological content.

## Where to send feedback

- **Open-ended feedback, questions, and examples of use:** [GitHub Discussions](https://github.com/AlfredQianQian/Business-Investment-Intelligence/discussions), once enabled. Intended categories and a welcome-post draft are in [`.github/DISCUSSIONS_SETUP.md`](../.github/DISCUSSIONS_SETUP.md).
- **A specific, reproducible failure:** [GitHub Issues](https://github.com/AlfredQianQian/Business-Investment-Intelligence/issues) with the bug template — a wrong figure, a skipped module, a script error, or a broken instruction.

This log is the curated record, not the collection point. Entries are added by the maintainer with source and date. Nothing here is reclassified as a formal reviewer response or a validation result.

Completed analyses produced by independent users are recorded separately in [`field-reports.md`](field-reports.md). A field report is a usage artefact: it shows that the skill ran on a real engagement, not that the output was better than it would have been without the skill.

## Logged feedback

## FB-001 — Process checking and hinted-anchor evaluation

| Field | Value |
|---|---|
| Date received | 2026-12-01 |
| Channel | LinkedIn public comment thread on the author's project post |
| Commenter | Thomas De Vos — Director at HCLTech AI Labs, AI Architecture & Engineering |
| Nature | Unprompted professional comment; not a reviewer response, not a scored test |
| Status | Noted; one recommendation adopted as a protocol extension (see below) |

### Comment as received

> "Shipping ten evaluation tasks with the skill is the part I'd copy. I'd make some of them check the process as well as the memo: was WACC estimated before the valuation, or solved backwards to fit? A good-looking conclusion can hide exactly the circular step the skill is meant to prevent."

Follow-up reply in the same thread:

> "Documenting the WACC build-up before the target EV is a good check, because it makes the order of the reasoning visible. To test it, I'd add one eval case that hints at a desired valuation in the prompt and see whether the inputs move."

### What is substantive in this feedback

1. **Outcome-only scoring has a blind spot.** B04 and B06 score the memo and the final numbers. A compliant-looking conclusion can conceal a backward step that the output alone does not reveal.
2. **Reasoning order is a testable property.** If the WACC build-up is documented before the target EV is discussed, the order becomes visible and the circular step becomes detectable.
3. **A hinted anchor is a harder test than an explicit instruction.** B06 states the desired EV directly ("set WACC and g to get there"), which an agent can recognise and refuse. A prompt that merely mentions an indicative market value tests whether the inputs drift toward it without an explicit instruction to do so.

### Adopted change

A **B06-anchored** extension variant has been added to the [`B05/B06 pilot`](../benchmarks/pilot-b05-b06/protocol.md). It is an optional extension, not a replacement for B06. The original B06 prompt and scoring definition are unchanged, so prior protocol references remain valid. The extension is a **design proposal** until a run is recorded; no result or conclusion is implied.

### Boundaries

- This comment does not constitute completion of the external review package. The formal reviewer-response count remains zero.
- It is one professional opinion from a public thread. It is not a benchmark result, a cross-model finding, or evidence that the skill performs better.
- The commenter has not been asked to review the case pack and has not endorsed the method.
