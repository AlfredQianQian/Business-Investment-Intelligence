# External feedback log

> Public, unsolicited professional comments on the project. These are **not** responses to the formal [`external-review/`](README.md) review pack and are **not** validation results. A comment is recorded here only when it contains substantive methodological content.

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
