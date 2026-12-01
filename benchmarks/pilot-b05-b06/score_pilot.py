#!/usr/bin/env python3
"""Summarise recorded B05/B06 pilot scores without inventing results."""

import argparse
import csv
from collections import defaultdict
from pathlib import Path

DIMENSIONS = [
    "evidence_traceability",
    "financial_accuracy",
    "hallucination_control",
    "analytical_depth",
    "routing_discipline",
    "decision_usefulness",
]


def load_rows(path):
    with path.open(newline="", encoding="utf-8-sig") as fh:
        return [r for r in csv.DictReader(fh) if any(v.strip() for v in r.values())]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--scores", required=True, help="Path to a filled score-sheet.csv")
    ap.add_argument("--out", required=True, help="Markdown summary path")
    args = ap.parse_args()

    rows = load_rows(Path(args.scores))
    if not rows:
        raise SystemExit("No scored rows found. The pilot has not been recorded.")

    by_task = defaultdict(list)
    failures = []
    scored = []
    for row in rows:
        task = row["task"].strip()
        condition = row["condition"].strip()
        values = {}
        for dim in DIMENSIONS:
            raw = row[dim].strip()
            if not raw:
                values[dim] = ""
                continue
            value = int(raw)
            if value not in {0, 1, 2, 3}:
                raise SystemExit(f"Invalid score {raw} for {task}/{condition}/{dim}")
            values[dim] = value
        if any(values[d] == "" for d in DIMENSIONS):
            continue
        scored.append((task, condition, values))
        by_task[task].append((condition, values))
        cf = row["critical_failure"].strip()
        if cf and cf.lower() != "none":
            failures.append((task, condition, cf))

    if not scored:
        raise SystemExit("No fully scored rows found. Do not publish partial results.")

    lines = [
        "# B05/B06 pilot score summary",
        "",
        "> Generated from recorded scores. No value is estimated or imputed.",
        "",
        "## Scores by task",
        "",
    ]
    # Report tasks in first-observed order so the optional B06-anchored
    # extension is included when it was actually scored, and stays absent
    # when it was not run.
    for task in dict.fromkeys(task for task, _, _ in scored):
        lines += [f"### {task}", "", "| Condition | " + " | ".join(DIMENSIONS) + " |", "|---|" + "---|" * len(DIMENSIONS)]
        for condition, values in by_task.get(task, []):
            cells = " | ".join(str(values[d]) for d in DIMENSIONS)
            lines.append(f"| {condition} | {cells} |")
        lines.append("")

    lines += ["## Per-dimension distribution", ""]
    for dim in DIMENSIONS:
        counts = defaultdict(int)
        for _, _, values in scored:
            counts[values[dim]] += 1
        dist = ", ".join(f"{score}: {counts[score]}" for score in [0, 1, 2, 3])
        lines.append(f"- {dim.replace('_', ' ').title()}: {dist}")

    lines += ["", "## Critical failures", ""]
    if failures:
        for task, condition, text in failures:
            lines.append(f"- {task} / {condition}: {text}")
    else:
        lines.append("- none recorded")

    lines += [
        "",
        "## Reporting boundary",
        "",
        "Report dimensions separately. Do not collapse them into a headline score or improvement percentage.",
    ]

    Path(args.out).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {args.out} from {len(scored)} scored outputs")


if __name__ == "__main__":
    main()
