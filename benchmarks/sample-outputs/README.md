# Sample Outputs

This directory holds the de-identified agent outputs used for scoring. It is currently **empty**.

## Storage rules

- One plain-text file per task per condition, named neutrally (for example, `B02_run01.txt`).
- Do not put the condition name, model name, or reviewer name in the filename or document body.
- Keep the mapping from filenames to conditions in a separate key that is not shared with the reviewer.
- Store the exact prompt and input alongside each output, or reference `benchmark-tasks.md` if verbatim prompts were used.
- Preserve outputs as generated. Do not edit an output to improve its score.

## Why the outputs are not committed with a condition label

Blinding is a precondition for any comparative claim. A reviewer who knows which condition produced an output is likely to score it differently. The condition key is maintained outside the scored material.

## Current status

No outputs recorded. No runs completed.
