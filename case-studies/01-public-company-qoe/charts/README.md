# Charts — Public-Information QoE Screening

Generated visuals for this case belong here. The three case companies have been selected and their figures verified against primary filings; no chart is committed yet because the current case set is fully reproducible from the CSV inputs and calculation output.

## Generation rule

Charts must be generated from `financial-data.csv` through the repository's chart generator, not drawn from figures typed directly into a script:

```bash
# From the repository root, after preparing a charts JSON from verified figures:
python scripts/generate_charts.py path/to/charts.json -o case-studies/01-public-company-qoe/charts
```

Record in this file, for each chart:

| Chart | Generated from | Command / spec | Date | Boundary note |
|---|---|---|---|---|
| *none yet* | | | | |

## Integrity rules

- Every plotted figure carries a source ID from `source-register.md`.
- Derived series are labelled as derived, with the formula stated.
- An assumption-driven series (e.g. an assumed uncollectible rate) is labelled "assumption" in the chart title or legend.
- No chart may present a screening signal as a finding of misstatement.
- Image width in documents must be ≤ 16 cm (the repository generator uses 14 cm).

**Current status:** no charts generated; verified source data and reproducible calculations are committed.
