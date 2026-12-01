# Discussions setup reference

> Maintainer note. GitHub Discussions is **not enabled yet** as of 2026-12-01. This file records the intended category structure so it can be created consistently when enabled. It is not user-facing documentation.

## Enable first

Repository → Settings → General → Features → check **Discussions**. Then create the categories below in Discussions settings. Keep the default "Announcements" category if GitHub creates it; it is useful for release notes.

## Categories

| Category | Purpose | Format | Guidelines note |
|---|---|---|---|
| Announcements | Release notes and methodology changes | Announcement | Only maintainers can post; others can comment |
| Feedback | What held up, what failed, where the methodology was unclear | Discussion | "Be specific: task, depth, what worked, what failed." Open-ended feedback goes here, not in Issues |
| Q&A | Installation, scope, compatibility, interpretation questions | Question | "Mark the answer that resolved your question." Answerable by maintainers or other users |
| Show and tell | Analyses and artefacts built with the skill | Discussion | "State the input, depth, and which modules you ran. Redact confidential data." |

## Pinned welcome post (draft)

Post this in Announcements and pin it:

> Welcome. This is the feedback and question area for Business & Investment Intelligence.
>
> - **Feedback** — tell us where the methodology held up and where it failed. Include the task, depth, and what you observed.
> - **Q&A** — installation, scope, compatibility, and how to interpret an output.
> - **Show and tell** — analyses you built with the skill. Redact confidential inputs.
>
> Use **Issues** only for a specific, reproducible failure (a wrong figure, a skipped module, a script error). That separation keeps bug fixes traceable and keeps open discussion visible.
>
> This is a developing methodology. Quantitative thresholds are screening indicators, not standards; outputs are for research and internal decision-making, not investment, legal, or audit advice.

## Relationship to `feedback-log.md`

`external-review/feedback-log.md` is the curated record of substantive feedback, not the collection point. Material that arrives in Discussions, Issues, or public channels can be summarised there with its source and date. A comment is never reclassified as a formal reviewer response or a validation result.
