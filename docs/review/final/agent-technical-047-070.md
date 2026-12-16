# Independent final review: DMBOK 047–068 and 070

**Reviewed revision:** `f218f9f3fc734acee8e7b04a4746b27ec1496188` (`main`), with final shared-working-tree wording changes in 045, 050, and 068 rechecked afterward.

**Scope:** Articles 047–068 and 070 (23 articles; 069 is assigned to the separate mock-exam review). I read the posting comments, titles, article text, worked examples, all three questions and explanations, and closing dialogue for each assigned article. The current post-v4 dialogue/story changes in 047–058 and 068 were reviewed in the current HTML. No source article was edited.

## Findings

### Resolved during review: 050 worked-example heading described the wrong SCD view

At the initial review, `blog/posts/050-dmbok-scd.html:45` said `実務例：現在の住所で過去のイベントまで集計する`, while the section joined each event to the address valid on its date (EV001 on Nov 10 → ADDR-A; the Nov 20 events → ADDR-B). The heading therefore described a different SCD view from the worked example.

The shared working tree now says `実務例：イベント発生時の住所で集計する`. I rechecked the updated wording against the section and tables; it accurately describes the Type 2 event-time view. This finding is resolved.

I also rechecked the new 045 title, `【DMBOK】参照データ・コード体系・階層・有効期間｜コードの意味は元システムごとに違う！【045】`. It matches the article’s focus on source-specific mappings and versioned codes better than the prior country-code-specific title. In 068, the opening of Question 1 changed from asking for one number to asking for the scale of resident management; the revised stem remains consistent with the answer choices and key.

### Resolved during review: 057 posting metadata omitted a source file used by the article

At the initial review, the posting comment in `blog/posts/057-dmbok-impact-analysis.html:11` listed only `lineage.csv`, although the article uses the access matrix to state that ANALYST has `resident_masked` READ=1. The shared working tree now lists `lineage.csv, access_matrix.csv`; I confirmed both files support the data used in the article. This finding is resolved.

### Low: 049 Question 2 distractors are easy to eliminate

In `blog/posts/049-dmbok-facts-grain.html`, Question 2 correctly tests why daily distinct-person counts cannot simply be summed, but several distractors are far from that concept (for example, that a DWH cannot aggregate person/date rows or that quantities must be summed first). The key and explanation are correct; stronger near-miss distractors would better test understanding.

No Critical or High issue was found. I found no material data, calculation, timeline, or answer-key contradiction in the other assigned articles.

## Independent 100-point review scores

Scores are my current-review judgments, not the historical v4 scores. The overall rubric uses technical accuracy 20; coverage, clarity, story, timeline, and dialogue 10 each; character, integration, data, questions, Japanese, and HTML 5 each. The narrative rubric uses ten categories at 10 points each: hook, problem, development, scene, knowledge, agency, naturalness, variety, integration, and ending. Deductions below note the most visible remaining limitation; they are not a claim that unmentioned rubric categories are perfect.

| Episode | Overall | Narrative | Main deduction rationale |
|---:|---:|---:|---|
| 047 | 92 | 84 | Useful requester interaction and sound event totals; the scene still resolves mainly through explanation and ends at a proposal. |
| 048 | 92 | 84 | The source-world/location distinction is clear; the conflict is narrow and the review ends without broader stakeholder response. |
| 049 | 91 | 85 | Strong wrong-report interruption; repeated 5/58 and 8/103 figures across scene, dialogue, and example reduce narrative economy; Q2 distractors are weak. |
| 050 | 92 | 83 | The corrected heading now matches the accurate Type 2 date-boundary analysis; the scene remains mostly technical dialogue and ends without an approval outcome. |
| 051 | 92 | 83 | Metrics and times are carefully qualified; the same counts recur across the scene, dialogue, and table, and KPI approval remains open. |
| 052 | 91 | 82 | The two-role disagreement makes the lake design concrete; the scene remains a planning meeting with no implementation result. |
| 053 | 92 | 84 | Good separation of raw update, receipt, change event, and unrecorded execution time; the scene mostly teaches through explanation. |
| 054 | 90 | 80 | Strong grain and definition distinctions; the workshop does not resolve a responsible owner or approval, leaving modest scene development. |
| 055 | 93 | 85 | Permission uncertainty leads to a sensible pause; the scene ends with a request for confirmation rather than a decision. |
| 056 | 94 | 87 | Maki clearly refuses to invent execution history and asks for trace evidence; the task appropriately remains pending. |
| 057 | 93 | 88 | Separating access limitation from raw deletion gives Maki clear agency; the approval outcome is intentionally still open. |
| 058 | 93 | 83 | The metadata responsibilities and synchronization tradeoffs are correct; the review meeting repeats case counts and stays largely explanatory. |
| 059 | 93 | 82 | Timeliness and currency are distinguished accurately; the scene has limited interpersonal change beyond clarifying the two measures. |
| 060 | 93 | 82 | Profiling is correctly separated from identity decisions; the management conflict is resolved as a report design rather than an action. |
| 061 | 94 | 83 | Denominators and target thresholds are well handled; the outcome remains a definition proposal, with repeated numeric framing. |
| 062 | 93 | 82 | Evidence-based correction and rule-based standardization are well separated; the copy-only exercise is technically sound but scene-light. |
| 063 | 93 | 85 | Competing cause hypotheses lead to a useful test plan; there is no test result because the inputs and logs are unavailable. |
| 064 | 94 | 83 | The mean and pooled-rate calculations are correct and qualified; the scorecard meeting is more report-driven than dramatic. |
| 065 | 94 | 85 | Good split between performance and business correctness, with transparent 5M/day assumptions; the workload plan remains unexecuted. |
| 066 | 95 | 87 | Strong label, leakage, and human-review caveats; technical density and the absence of any model or evaluation result limit the scene. |
| 067 | 94 | 84 | Evidence-based maturity reasoning is sound; the meeting identifies gaps but cannot establish an organization-level rating. |
| 068 | 96 | 92 | Strong integration of shared state and Maki’s growth; the case is information-dense and intentionally ends with approval and operation still pending. |
| 070 | 97 | 95 | Effective return to the opening “stop before correcting” moment and a satisfying handoff; the comprehensive recap is necessarily long. |

Assigned-range means: **93.09 overall** and **84.70 narrative** across these 23 articles. These figures are independent reviewer estimates for this range only and do not include article 069.

## Checks performed

- Read `docs/case-baseline.md`, `docs/editorial-guidelines.md`, `docs/story-bible.md`, `docs/syllabus-mapping.md`, the v4 technical/editorial reports, and `docs/review/v4/addendum-quality-report.md`.
- Cross-checked the shared data for event totals, identity status, address validity, R006 change sequence, quality results, evidence, documents, and birth-date lineage. The article values agreed with the data and stated assumptions.
- Reviewed the 060 SQL example and executed its four statements in an ephemeral SQLite database populated from `residents_raw.csv` and `worlds.csv`. Results matched the article: world frequencies 5/3/1/1, one missing birth date, two name/date candidate groups, and R007 as the missing world reference.
- Ran `python scripts/validate_articles.py`: PASS for all 70 files, 307 questions, length and HTML structure, image alt text, table captions/headers, code overflow, ending dialogue, and CSS scope.
- Ran `python scripts/validate_datasets.py`: PASS for raw, identity, quality, events, change events, documents, and lineage.
- Ran `python scripts/validate_rendering.py --output /tmp/agent-rendering-047-070.csv`: 140/140 page-width renders passed at 375px and 1280px; assigned articles passed 28/28. Remote images were replaced with one-pixel placeholders, so this is a local HTML/CSS check, not a live Blogger-theme review.
- `git diff --check` for the assigned article files against the v4 baseline produced no whitespace errors.
- After the final shared wording updates to 045, 050, and 068, re-ran `python scripts/validate_articles.py`: PASS. `git diff --check` on those changed files was clean, and I rechecked the updated 045 title, 050 heading, and 068 question stem against their body content.

## Limits and blockers

- The full DAMA-DMBOK2 Revised Edition was not checked line by line in this review; the repository’s v4/addendum records also mark that as pending. This prevents claiming canonical-text equivalence.
- Article 070’s date-sensitive CDMP requirements cite official pages. The project syllabus records a public-source review dated 2026-12-15; I did not independently refresh those pages during this sub-review.
- No production system, real AI model, or Blogger live theme was exercised. The articles explicitly distinguish proposals and local dataset checks from production results.
- Article 069 is outside this technical sub-review and should be merged from the separate mock-exam reviewer’s findings and score.
