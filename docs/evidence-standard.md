---
title: "Evidence Standard — Statement Classes, Gaps, and Date Semantics"
description: "The canonical evidence standard shared by Business & Investment Intelligence and the AI-Native Business Casebook: three statement classes, an independent evidence-gap register, and unified date semantics."
status: published
published: "2026-11-30"
version: "1.3"
source_version: "1.1.5"
---

# Evidence Standard — Statement Classes, Gaps, and Date Semantics

**Question answered:** *How should a business analysis label what is fact, what is a company's claim, what is our inference, and what is simply unknown?*

This page is the **canonical definition** of the Evidence Standard shared by two repositories:

- [Business & Investment Intelligence](https://github.com/AlfredQianQian/Business-Investment-Intelligence) — methodology and execution rules
- [AI-Native Business Casebook](https://github.com/AlfredQianQian/ai-native-business-casebook) — AI-native startup and small-team cases

Neither repository extends the definitions independently. Both link to this page. When a definition changes, it changes here first.

## 1. The core distinction: statements versus gaps

There are **three statement classes** — things a report asserts — and **one separate register** for things it does not know. They are not four equivalent kinds of claim. Conflating them is a common error: writing "unknown" in the same column as "verified fact" invites a reader to treat absence of evidence as a weaker kind of evidence.

| Kind | Name | What it is |
|---|---|---|
| Statement class | **Verified Fact** | Confirmable from a primary or reputable public source |
| Statement class | **Company Claim** | Reported by the company, founder, or investor; not independently verified |
| Statement class | **Analytical Hypothesis** | Our inference from available evidence |
| Gap register | **Unknown / Evidence Gap** | Not obtained, not disclosed, or not verifiable — **not a statement at all** |

Every assertion in a case or report belongs to exactly one of the three statement classes. Items that cannot be asserted are recorded in the evidence-gap register with the specific data needed to close them.

## 2. Three independent evidence axes

Every input uses three separate fields. They answer different questions and must not be merged into one column.

| Axis | Field | Allowed values | Purpose |
|---|---|---|---|
| Value Type | `value_type` | `Disclosed` / `Derived` / `Assumption` | Nature of the number |
| Statement Class | `statement_class` | `Verified Fact` / `Company Claim` / `Analytical Hypothesis` | Nature of the assertion |
| Evidence Gap | `evidence_gap` | `Open` / `Closed` / `Not obtainable` | Status of the evidence needed to support it |

`Derived` is a value type. It is never a statement class. `Unknown` is an evidence gap, never a fourth statement class. A row that carries no number leaves `value_type` and `statement_class` blank and records its status in `evidence_gap`.

| Example | Value Type | Statement Class | Evidence Gap |
|---|---|---|---|
| Revenue disclosed in an annual report | Disclosed | Verified Fact | Closed |
| Revenue growth computed from two filed figures | Derived | Verified Fact | Closed |
| Working-capital days proxy using broad payables | Derived | Analytical Hypothesis | Closed |
| Analyst-supplied uncollectible rate | Assumption | Analytical Hypothesis | Closed |
| Inventory balance not disclosed in the filing | blank | blank | Open |
| Inventory not applicable to an insurance business | blank | blank | Not obtainable |

## 3. The three statement classes

### Verified Fact

Confirmable from primary or reputable public sources — filings, audit reports, regulator disclosures, published interviews, exchange announcements. A narrow but important special case: *the fact that a company page states something on a given date* is itself a verified fact, even when the underlying claim is not verified.

- **Treatment:** state as fact, with source and date.
- **Verification boundary:** confirming that a website says "300+ integrations" verifies the **statement**, not the **capability**. Unless independently demonstrated, the capability remains a Company Claim. The same applies to SOC 2 / ISO status and published efficiency figures.

### Company Claim

A capability, certification, metric, plan, or figure reported by the company, its founders, or its investors.

- **Treatment:** label as a claim; never silently upgrade to fact.
- **Common trap:** processing volume, transaction volume, invoices processed, registrations, and ARR are four different things. ARR is a run rate, not audited revenue. A number without a denominator (accuracy, retention, efficiency) is quoted with the company's definition, or marked "definition not disclosed".

### Analytical Hypothesis

An inference drawn from public information — a causal interpretation, a risk judgement, a forward view.

- **Treatment:** label as inference; state what would support or falsify it.
- **Requirement:** every case includes a falsifiability check — *What Would Change My Assessment?* — so a judgement can be revised rather than defended.

## 4. The evidence-gap register (Unknowns)

Unknowns are recorded **separately** from the statement classes, in a dedicated register. An entry contains:

| Field | Content |
|---|---|
| Gap ID | Stable identifier (e.g. `GAP-01`) |
| Missing item | The specific data or document not obtained |
| Why it matters | Which conclusion it blocks |
| Current treatment | What the report says instead (e.g. "Not reasonably quantifiable based on available evidence") |
| Closure action | The diligence step that would close it |
| Status | `Open` / `Closed` / `Not obtainable` |

Rules:

- Never fill an Unknown with an estimate presented as disclosed data.
- A derived proxy may be used only if labelled as such, with its basis stated and confidence downgraded.
- "Not reasonably quantifiable based on available evidence" is a valid output, not a failure.
- Group-level figures are not attributed to a subsidiary; an undisclosed segment figure stays an Unknown.

## 5. Date semantics — five distinct concepts

A rewrite is not a fact check. The following fields describe different events and must not be collapsed:

| Field | Meaning |
|---|---|
| `event_date` / `event_period` | When the underlying event occurred or the figure applies (e.g. FY2024, 2025-03-31) |
| `disclosure_date` | When the source was published or filed |
| `accessed_date` | When the analyst actually read/retrieved the source |
| `sources_last_checked` | When the cited source set was last re-verified — **not** the rewrite date |
| `case_created` | When research on the entity first began |
| `case_updated` | When the case file was last substantively revised |

Two status fields describe the entity and the research, not the document:

| Field | Values |
|---|---|
| `company_status` | `Active` / `Acquired` / `Shut Down` / `Pivoted` / `Unknown` |
| `verification_status` | `Current` / `Needs Re-verification` / `Historical Snapshot` |

Where only part of the source set was re-checked, say which part, and update `sources_last_checked` only for that scope. Where a company has two entities with different outcomes, record both statuses explicitly rather than merging them.

## 6. Cross-repository operating rules

These apply in both the Casebook and BII case studies:

1. **Source hierarchy** — audited statements, filings, contracts, and data-room material first; public-search fallbacks name the outlet and date and are flagged "secondary / to be verified".
2. **Conflicts shown side by side** — where a founding year, metric definition, or price differs between sources, record the conflict; do not average or reconcile by guesswork.
3. **Denominator rule** — a meaningful number without a denominator is not a result.
4. **Entity rule** — group-level figures are not unit-level figures.
5. **Falsifiability** — every case states what would change the assessment.
6. **Provenance** — public and internal sources labelled separately; author working notes marked "not publicly distributed" document provenance but are not inspectable evidence.
7. **No commercial relationship** — state it explicitly when one exists; label paid or sponsored sources as such.

## 7. Relationship to the six-part output standard

The Evidence Standard governs **how a claim is labelled**. The [six-part Evidence Output Standard](evidence-based-analysis.md) governs **how a material finding is written** — Finding / Evidence / Analysis / Risk Level / Financial Impact / Recommendation. They are complementary: a compliant finding uses the Evidence Standard to mark each of its inputs and the gap register to handle what it cannot quantify.

## Sources and version

Canonical definition: this page. Applied in Casebook `README.md` § Evidence standard and `CASE_TEMPLATE.md`; applied in BII `references/04_data_discipline.md` and `docs/evidence-based-analysis.md`. Standard version: 1.2, aligned to BII methodology source v1.1.5.
