# [Company] — Public-Information-Based Quality of Earnings Screening

> **Status: TEMPLATE — target not yet selected.** Replace every bracketed placeholder. Do not publish this file with placeholder content. Selected target must pass all gates in [`../selection-criteria.md`](../selection-criteria.md).

## Case Metadata

| Field | Value |
|---|---|
| Case type | Public-Information-Based Quality of Earnings **Screening** (not full QoE due diligence) |
| Company / ticker | [Legal name; exchange and code] |
| Fiscal periods covered | [e.g. FY2022–FY2024, fiscal year end disclosed] |
| Reporting currency / unit | [e.g. RMB, millions] |
| `event_period` | [Period to which each figure applies] |
| `disclosure_date` | [Date each annual report was filed] |
| `accessed_date` | [Date the analyst retrieved it] |
| `sources_last_checked` | [YYYY-MM-DD — last date the cited set was actually re-checked] |
| `case_created` | [YYYY-MM-DD] |
| `case_updated` | [YYYY-MM-DD — not a re-check] |
| `company_status` | [Active / Acquired / Shut Down / Pivoted / Unknown] |
| `verification_status` | [Current / Needs Re-verification / Historical Snapshot] |
| Method | BII six-part output standard; canonical [Evidence Standard](../../docs/evidence-standard.md) |
| Provenance | Public filings only — no data room, no internal records |

## Scope and boundary — read before the findings

This case is a **screening based on public information**. Annual reports and exchange filings do not provide the general ledger, transaction-level records, customer-level receivables ageing, post-period collections, revenue cut-off testing, or the underlying contracts. Accordingly:

- **Do not call this a full QoE due diligence**, a valuation, or an audit.
- Receivables growth above revenue growth is a **risk signal that warrants investigation** — on its own it does **not** prove a revenue-quality problem.
- Any sustainable-EBITDA bridge is **conditional on stated assumptions** and must be labelled as derived/assumed under the Evidence Standard.
- A historical working-capital benchmark is a **Selected Working-Capital Days Proxy (Two Annual Observations)**. Label it Receivables + Payables Proxy, Inventory-inclusive Proxy, or Not Quantifiable. Full Operating NWC requires continuous 12-month evidence. It is **not** a transaction peg.
- A net-debt bridge is **historical**, built from disclosed balances — **not** a closing net-debt adjustment.
- No figure, source, or conclusion may assert fraud or misstatement.

## Quick Reference

- **Company:** [name and ticker]
- **Business model:** [single dominant model; map to `references/06` metric set]
- **Key screening signal:** [one or two sentences — a signal, not a verdict]
- **Evidence limitation:** [what public filings cannot establish]
- **Last source check:** [YYYY-MM-DD]
- **Canonical source:** [link + accession number]

## Screening read

Write this before the findings. Keep it to four short parts:

- **Read:** state the direction of the revenue and receivables signals, cash conversion, and the working-capital proxy in one or two sentences.
- **Strongest counter-explanation:** name the benign explanation a competent analyst would raise, such as invoice timing, currency translation, contract-asset reclassification, or growth-related cash outflows.
- **Decision use:** state what an investment committee may do with the screen and what it may not conclude from it.
- **Next evidence:** name the one or two documents that would change the read.

## 1. Revenue quality screening

### Finding 1 — [e.g. receivables growth versus revenue growth]

- **Finding:** [one sentence, with period and figures]
- **Evidence:** [source ID, filing, note number, period, currency, unit, consolidation scope]
- **Analysis:** [causal chain — what the divergence is consistent with; explicitly state what it is *not* proof of]
- **Risk Level:** [High / Medium / Low, with the classification basis]
- **Financial Impact:** [recompute from `financial-data.csv` via `calculations.py`; if not supportable, use the exact phrase "Not reasonably quantifiable based on available evidence" and record a GAP entry]
- **Recommendation:** [diligence step or deal protection, conditional on verification — e.g. obtain post-period collections before finalising any adjustment]

### Finding 2 — [profit versus operating cash flow]

[Same six-part structure. Note: OCF/profit divergence is a screening signal; decomposition requires data the public filings may not provide.]

## 2. Profitability and earnings-quality bridge

| Line | Effect on EBITDA | Basis | Statement class |
|---|---|---|---|
| Reported EBITDA | starting point | [source ID, period] | Verified Fact |
| [Adjustment 1 — e.g. disclosed non-recurring item] | [amount] | [note; formula] | Verified Fact |
| [Adjustment 2 — assumed rate] | [amount] | **[assumption — basis stated]** | Analytical Hypothesis |
| **Conditional sustainable EBITDA** | **[result]** | all lines traceable | Verified Fact or Analytical Hypothesis, by line |

**Bridge caveat:** each adjustment is conditional. An uncollectible rate is optional, must be supplied explicitly, and must be labelled as an assumption. Calculate an Illustrative Receivables Loss Sensitivity only for a positive receivables deviation; never treat it as disclosed data or an EBITDA adjustment. If a rate cannot be defended from public evidence, the line is not quantified and a GAP entry is opened.

## 3. Selected working capital days proxy

| Component | Method | Result | Boundary |
|---|---|---|---|
| Receivable days | 12-month data where available; annual average otherwise | [value] | [annual data is a proxy — label as derived] |
| Inventory days | [method] | [value] | [same] |
| Payable days | [method] | [value] | [same] |
| **Selected Working-Capital Days Proxy (Two Annual Observations)** | [historical distribution] | **[range]** | **Label the proxy scope. Not a transaction peg. No SPA mechanism is available.** |

Explicit statement: *A real NWC peg, excluded items, seasonality adjustments, and any closing settlement are governed by the transaction agreement, which is not part of public filings. This case does not compute one.*

## 4. Historical net-debt bridge

| Component | Sign | Amount | Source ID | Statement class |
|---|---|---|---|---|
| Cash and equivalents | + | | | |
| Interest-bearing debt (short/long) | − | | | |
| Finance leases | − | | | |
| Shareholder loans | − | | | |
| Accrued interest | − | | | |
| **Historical net debt** | | | | Verified Fact |

Debt-like items that cannot be confirmed from public data — guarantees, VAM/earn-out, pending litigation — are recorded in the gap register, not estimated.

## 5. Evidence gaps (Unknowns — independent register)

| Gap ID | Missing item | Blocks which conclusion | Current treatment | Closure action | Status |
|---|---|---|---|---|---|
| GAP-01 | Post-period collections | Final EBITDA adjustment | "Not reasonably quantifiable based on available evidence" | Obtain collection records to completion date | Open |
| GAP-02 | Customer-level AR ageing | Receivables-quality verdict | Signal only, no verdict | Obtain aged schedule | Open |

## 6. What would change this assessment (falsifiability)

- [Specific evidence that would strengthen the screening signal]
- [Specific evidence that would remove it]
- [Data that would convert a screening into a full QoE conclusion — and why it is not currently available]

## Screening risk register

Rank the signals raised by the case. A screening severity is a diligence priority, not a finding of misstatement.

| Signal | Severity | Evidence | Financial boundary | Next check |
|---|---|---|---|---|
| [e.g. receivables versus revenue] | [Low / Medium / High] | [value, period, source ID] | [what cannot be concluded] | [specific document or test] |
| [cash conversion] | [Low / Medium / High] | [value, period, source ID] | [what cannot be concluded] | [specific document or test] |
| [working-capital scope] | [Low / Medium / High] | [proxy label and values] | [why it is not a normalised NWC] | [monthly balances or operating schedule] |

State monitoring triggers separately and label them as analyst-set thresholds. They guide follow-up; they are not accounting or investment standards.

## Sources

See [`source-register.md`](source-register.md). Every figure above carries a source ID; every source ID has a numbered source with `Supports` back-references.
