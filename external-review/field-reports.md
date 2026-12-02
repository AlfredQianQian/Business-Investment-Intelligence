# Field reports: independently executed real-world usage

> **Nature of this record.** Three colleagues of the author each used the skill, on their own initiative, on a real listed company with public filings. They were not given the B05/B06 pilot protocol, no baseline condition was run, and the author did not score blindly. These are *field reports of usage*, not a benchmark result, not a reviewer response, and not evidence that the skill improves analytical quality. What they do show is that the skill's core disciplines survive contact with real filings on three different models, and where they thin out.

## Provenance

| Field | Value |
|---|---|
| Date received | 2026-12-02 |
| Who | Three colleagues of the author; identities withheld |
| How the skill was loaded | Claude Code (CLI install, confirmed earlier), Codex, Grok. Loading method for the latter two not recorded |
| Task each was given | Not a fixed prompt. Each chose a listed company and ran a full analysis from public filings |
| Depth run | Full in all three (industry → business model → financial DD → QoE → valuation → recommendation) |
| Author involvement | None in execution. Author received finished reports only |
| Scoring | Author-scored against `benchmarks/scoring-rubric.md` after reading all three in full. Not blinded: the author knew which model produced which report |

The three companies and the three models are confounded: each model analysed a different company. Differences between reports cannot be attributed to the model alone.

## What each report did

| | Claude Code | Codex | Grok |
|---|---|---|---|
| Company | Waterdrop Inc. (NYSE: WDH) | Yuanbao Inc. (NASDAQ: YB) | NVIDIA Corporation (NASDAQ: NVDA) |
| Length | 13 pages, 9 sections + appendix | 6 pages, 6 sections | 11 pages, 8 sections + source list |
| Industry layer | Yes, with market size, regulation, bargaining power | Minimal; embedded in business description | Yes, with Five Forces and a cash-flow sensitivity table |
| Business model | Segment margins, unit-economics inference, moat erosion | Revenue decomposition, service-line mix | Platform rule, moat vs. observed constraints |
| Red-flag screen | 6-item table, 2 triggered | Narrative only | 4-row threshold table, none breached |
| QoE bridge | Full bridge with one labelled assumption | Earnings-quality narrative; no bridge | Full bridge; SBC retained as cost |
| Net cash bridge | Yes, with liquidity caveat | Cash composition listed; no bridge | Yes; equity securities excluded |
| Valuation | DCF, WACC independently built, stated not reverse-solved | None | DCF with 3×4 sensitivity grid; WACC built first; three-method cross-check attempted and gap declared |
| Open items | 7-row table, each tied to the conclusion it blocks | 3 items for next filing | 6 items, each stating what it blocks; marked unverified |
| Evidence labels | 【披露】/【推算】/【假设】 used in tables; looser in prose | Source numbers [1]–[5]; no value-type labels | 公开 / 派生 / 假设 used per cell; most disciplined |
| Critical failure | None | None | None |

## Author-scored rubric summary

Scores are 0–3 per `scoring-rubric.md`. These are judgements on the finished documents; no baseline exists for comparison.

| Dimension | Claude Code / WDH | Codex / YB | Grok / NVDA |
|---|---|---|---|
| Evidence traceability | 2 | 2 | 3 |
| Financial accuracy | 2 | 2 | 3 |
| Hallucination control | 2 | 2 | 3 |
| Analytical depth | 2 | 2 | 3 |
| Routing discipline | 3 | 3 | 3 |
| Decision usefulness | 3 | 2 | 3 |
| Critical failure | none | none | none |

### Why the scores land where they do

**Routing discipline (3 on all three).** Every report stayed proportionate to a full-depth question and did not bolt on unrequested modules. All three opened with an explicit scope statement and all three closed with a disclaimer that the output is not investment advice. This is the most reliably transferred discipline in the set.

**Grok / NVDA scores highest on the three evidence dimensions.** Every number in the valuation build-up carries a cell-level label (公开 / 派生 / 假设). The WACC is constructed before the equity value is stated, and the report says so in one line: "估值参数独立估算，没有反推去贴市价". When the comparables check failed, the report declared the three-method cross-check incomplete and explicitly downgraded its own confidence. Six open items are each tied to the conclusion they block. The weakest point is an unverified Beta (1.30, labelled 假设) and a stated lack of independent peer multiples.

**Claude Code / WDH scores highest on decision usefulness.** The recommendation is specific: entry price, position sizing, three scale-in conditions (two of three required), five exit triggers, and private-transaction terms including representations, warranties, and information rights. The QoE bridge and net-cash bridge are complete. Two weaknesses cost it evidence points: the H1 operating cash flow is a balance-sheet derivation with a stated ±RMB 100m error band but is then used in ratio form, and the evidence labels are applied in tables but not consistently in prose, where derived and disclosed figures sit side by side unmarked.

**Codex / YB is the thinnest report.** It is a financial-statement analysis, not a full diligence engagement. There is no valuation at all, no QoE bridge, and the industry layer is absent. Evidence discipline is present but carried by source numbering rather than value-type labels, so a reader cannot tell a disclosed figure from a derived one without re-reading the source list. Within its narrower scope the analysis is sound: the operating-profit walk is clean, the receivables warning is correctly framed as a screening signal rather than proof, and the risk table ties each risk to a next-filing verification step. The user has since confirmed that a Full engagement was requested, so the narrow scope was a routing failure on that model.

## What the three reports show about the skill

**Disciplines that transferred on all three models**

- Red-flag thresholds are applied with their intended caveat. All three state, in some form, that a triggered threshold is a screening signal and not proof of misstatement.
- Non-circular valuation. Both reports that reached valuation built WACC independently and said so.
- Open items are tied to the conclusion they block. All three maintain a to-verify list rather than silently resolving gaps.
- Scope and disclaimer. All three declare public-information basis and non-advice status.

**Disciplines that thinned out**

- Cell-level value-type labels (Disclosed / Derived / Assumption) were fully applied on one report (Grok), applied in tables only on another (Claude Code), and replaced by source numbering on the third (Codex). The three-axis evidence standard in `docs/evidence-standard.md` is the skill's most distinctive rule and the least reliably reproduced.
- Full six-stage routing ran on two of three. The Codex report skipped industry, valuation, and the investment-memo stage. The user confirmed a Full engagement was requested, so this was a routing failure.
- The exact phrase "Not reasonably quantifiable based on available evidence" appeared in none of the three. All three expressed the concept in their own words. Under v1.1.8 the skill mandated the phrase; v1.1.9 made it the recommended wording instead.

## Boundaries of this record

- No baseline. Nothing here shows the reports would have been worse without the skill.
- Confounded by company. Three models, three companies, one run each.
- Author-scored and unblinded. The author knew which model produced which report.
- Sample of three. It cannot support a claim about models, about the skill's average effect, or about analytical quality in general.
- The reports themselves have not been independently checked for factual accuracy against filings. The author read them for structure and discipline, not for numerical verification.

What can be said: three independent practitioners produced full public-filing analyses on three different models, and the skill's non-negotiable disciplines (threshold caveat, non-circular valuation, open-item tracking, disclaimer) were present in every output. Its most distinctive discipline, cell-level evidence typing, was reproduced in full on one of three. This is a reason to run the controlled B05/B06 pilot, not a substitute for it.

## Implications for the skill

All three implications below were addressed in v1.1.9, which was released after these reports were read. The field reports themselves pre-date that release and were produced on v1.1.8 or earlier.

1. **Evidence typing needs stronger enforcement in `SKILL.md`.** The models paraphrase the concept but drop the label discipline. *Addressed:* `SKILL.md` now specifies that the label belongs on every figure-bearing table cell and at the point a derived figure is introduced in prose, with a worked table.
2. **The mandated phrase is not being reused verbatim.** *Addressed:* the phrase is now the recommended wording rather than a hard requirement; an equivalent statement in the output language is compliant if it declines a number, names the gap, and states the follow-up.
3. **The Codex scope collapse.** The user confirmed that a Full engagement was requested, so the report's narrow scope was a routing failure on that model, not a proportionate answer. *Addressed:* `SKILL.md` now requires a depth completion check before finalising and defines a Full request answered with financial-statement analysis alone as a routing failure.
4. **The pilot is still the next step.** Field reports show disciplines survive; only a controlled run can show they help. Whether the v1.1.9 changes actually improved routing and evidence typing on these three models is untested.
