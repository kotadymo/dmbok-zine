# Independent V3 review: episodes 059–068

## Scope and method

I read the full current article bodies for `blog/posts/059-dmbok-quality.html` through `068-dmbok-integrated-case.html`, including story, explanations, practical examples, tables, questions/answer explanations, references, and ending dialogue. I compared the current files with repository `HEAD` (`bcc22b4035d7649dea3ced19abcb0f3f039dd19e`) and checked the series brief, scene map, character-knowledge ledger, case baseline, raw CSV, quality rules, code map, identity-resolution data, verification evidence, change events, event table, documents, lineage, and expected results.

The HEAD comparisons show that the changed regions are each opening scene, opening dialogue, ending dialogue, and whitespace/newline formatting. Outside those areas, each article is unchanged from HEAD after whitespace normalization. In every article, the quiz block is byte-identical to HEAD: three questions, four choices each, and unchanged answer keys/explanations. I also checked each key against the question and data:

| Episode | Keys | Episode | Keys |
|---|---|---|---|
| 059 | B / A / D | 064 | A / C / B |
| 060 | C / D / A | 065 | B / C / A |
| 061 | C / A / B | 066 | B / D / A |
| 062 | B / D / A | 067 | C / A / B |
| 063 | B / C / D | 068 | D / A / B |

The baseline totals below are copied from the existing V2 score ledgers (`docs/review/v3/article-scores.csv` and `narrative-scores.csv`); I did not rescore V2. The V3 scores are independent judgments based on the current full text. Category vectors and episode-specific evidence are in [`review_a_059_068_scores.csv`](review_a_059_068_scores.csv).

## Scores

The 12-category article order is `tech, coverage, clarity, story, timeline, character, dialogue, integration, data, questions, japanese, html`. The 10-category story/script order is `hook, problem_interest, development_resolution, scene_timeline, knowledge_state, maki_agency_growth, dialogue_naturalness, dialogue_structure_variety, story_explanation_integration, next_episode_ending`. Quiz keys and explanations are correct, but the distractors in this set are generally straightforward, so the question-quality component is 4/5 rather than full marks. The CSV stores each score vector and episode-specific evidence.

| Episode | Article V2 → V3 | Script V2 → V3 | Below 95 | Blocking issue |
|---|---:|---:|---|---|
| 059 | 91 → 91 (0) | 61 → 82 (+21) | Article 4; script 13 | None found |
| 060 | 90 → 90 (0) | 70 → 86 (+16) | Article 5; script 9 | None found |
| 061 | 91 → 91 (0) | 66 → 83 (+17) | Article 4; script 12 | None found |
| 062 | 91 → 89 (-2) | 73 → 85 (+12) | Article 6; script 10 | None found |
| 063 | 89 → 90 (+1) | 75 → 86 (+11) | Article 5; script 9 | None found |
| 064 | 91 → 91 (0) | 69 → 85 (+16) | Article 4; script 10 | None found |
| 065 | 90 → 89 (-1) | 69 → 85 (+16) | Article 6; script 10 | None found |
| 066 | 90 → 89 (-1) | 70 → 88 (+18) | Article 6; script 7 | None found; medium HTML/identity issue below |
| 067 | 90 → 89 (-1) | 64 → 81 (+17) | Article 6; script 14 | None found |
| 068 | 92 → 92 (0) | 63 → 84 (+21) | Article 3; script 11 | None found |

Across the ten episodes, current article scores average **90.1/100** (V2 ledger average 90.5); story/script scores average **84.5/100** (V2 ledger average 68.0). All ten remain below the requested 95-point target in both rubrics. These are editorial scores, not reader-sentiment measurements.

## Case and calculation audit

Direct inspection/recalculation against the supplied CSVs confirms:

- `residents_raw.csv`: 10 rows and 10 unique record IDs; world counts MATRIX-01 5, REAL-01 1, MATRIX-02 3, MATRIX-99 1; status counts ACTIVE 8, A 1, INACTIVE 1.
- Baseline quality exceptions: R004 birth-date blank, R005 future date, R007 unknown world ID and 40-minute delivery delay, R008 61 days 3 hours old, and R006 surrounding name whitespace. The two normalized name/date groups are R001/R003 and R009/R010.
- Identity resolution: 9 person-ID values, 6 confirmed person IDs and 3 provisional-single records (R002/R006/R008). Evidence confirms R001/R003 as the same person and R009/R010 as distinct people.
- Events: 5 rows, 58 units, 3 distinct mapped person IDs.
- R006: source A maps to ACTIVE in the SIM-A version-1 code table; applying the highest change-event sequence gives sequence 2 / INACTIVE. These are different transformation/time states, not conflicting raw facts.
- Documents: D001 v1 is the only expired disposal candidate; D002 is on hold. Birth-date lineage has the three recorded descendants `staging.birth_date`, `master.birth_date`, and `bi.age_band`.
- Quality rules: raw results are Q01 9/10, Q02 8/9, and Q03–Q07 each 9/10. Applying the stated evidence corrections and R006 standardizations yields 10/10 for Q01, Q02, Q03, Q04, and Q07; Q05 and Q06 remain 9/10. The 7-rate simple means recalculate to 89.84% and 97.14%; opportunity sums are 62/69 and 68/70.
- Episode 065 arithmetic: event split 30 + 28 = 58; a million repetitions of the five-event pattern imply 5,000,000 synthetic events / 58,000,000 units; 5,000,000 / 86,400 ≈ 57.9 events per second. The article labels this as an unexecuted assumption.

## Episode findings and score shortfalls

### 059 — `059-dmbok-quality.html`

The report-room scene establishes mixed quality signals, and Maki starts classifying missingness, validity, referential integrity, timeliness, and currency. The Q05/Q06 examples are correct: R007 is late but current at the fixed baseline; R008 arrives quickly but has an old update timestamp. The quiz is sound. Points come off for the scene and first dialogue turn repeating Maki’s classification, the dense nine-dimension introduction, and a dialogue exchange that remains close to the regular six-line pattern. **No blocker.**

### 060 — `060-dmbok-profiling.html`

Maki appropriately treats profile results as observations, uses the evidence disclosed in 043, and refuses to call both matching groups duplicates. The CSV counts and frequency tables match the data; the SQL is labeled as an example rather than an executed result. The questions distinguish profiling from rule setting, root-cause analysis, or identity confirmation. The story, dialogue, and later practical table repeat the same candidate-pair and identity findings, limiting the integration and dialogue scores. **No blocker.**

### 061 — `061-dmbok-quality-rules.html`

The main distinction is handled correctly: Q01 covers all ten rows and yields 9/10; Q02 covers the nine populated dates and yields 8/9. The article explicitly keeps R004 as excluded from Q02 rather than passing it. It also distinguishes row-level 15-minute thresholds from the 100% aggregate target. The report conflict is a good scene, but the percentages are repeated across the scene, dialogue, and explanation. **No blocker.**

### 062 — `062-dmbok-cleansing.html`

The scene applies later evidence correctly and separates the three evidence-backed corrections from R006 whitespace/code standardization. The 10/10 candidate outcomes and the unchanged Q05/Q06 failures match the case data; no production approval is claimed. **Medium issue:** the before/after table presents R006’s source name and normalized name as `MEI` in both cells. Leading/trailing HTML whitespace collapses in normal display, so the table fails to make the change visible. Use an explicit marker such as `␠MEI␠` or quoted code formatting if revising this file. This is a presentation defect, not a wrong key or case result.

### 063 — `063-dmbok-root-cause.html`

The article distinguishes R005’s observed 2099 value and E005’s verified value from unproven cause hypotheses. It proposes equivalent boundary-value tests across UI, file import, and API and explicitly says the tests have not been run. Q05/R007 and Q06/R008 remain separate investigations. Technical and story treatment are sound; the same hypotheses and test routes are repeated between narration and dialogue. **No blocker.**

### 064 — `064-dmbok-quality-scorecard.html`

The scorecard correctly separates raw, evidence-based candidate, and future operating results. Calculations check out: simple means 89.84% and 97.14%; opportunity totals 62/69 and 68/70; candidate Q05/Q06 remain 9/10. The article does not call the candidate a production improvement. It is complete and careful, but repeats averages, denominators, and remaining failures across the scene, dialogue, technical section, and tables. **No blocker.**

### 065 — `065-dmbok-big-data.html`

The scene compares a synthetic throughput load with a business-pattern scenario including new events, retries, ordering, and peaks. It clearly distinguishes design assumptions from measured performance. The five-event partition totals and the 5M/58M/57.9-per-second arithmetic are correct; the questions preserve those limits. The article is technically dense and repeats some assumed quantities across the explanation and practical example. **No blocker.**

### 066 — `066-dmbok-ai-data.html`

The article correctly uses the 043 evidence, keeps P002/P006/P008 provisional, and states that six confirmed identities do not certify every attribute. It does not claim to train or evaluate a model; the two evidence-backed pairs are not treated as representative accuracy results. **Medium HTML/accessibility issue:** both `技術担当` lines use the navigator’s AI avatar URL, CSS class, and `alt="データ管理支援AIのアイコン"`. A reader or assistive technology can misidentify the technical speaker as the AI. The article wrapper remains valid, but this speaker/alt mismatch accounts for the HTML deduction. **No blocking technical or knowledge-state issue.**

### 067 — `067-dmbok-maturity.html`

The article avoids inventing an official maturity score or claiming that artifacts prove repeated operation. The three evidence stages (design, test, continued operation), gap analysis, and change-adoption sections are coherent with the case. Maki requests logs, exception handling, education, and retesting evidence. The main shortfall is narrative: the tool-only assertion is challenged, but there is little concrete operational resistance or decision within the scene, and the dialogue summarizes the explanation. **No blocker.**

### 068 — `068-dmbok-integrated-case.html`

This is a strong capstone: the report distinguishes raw records, person IDs and confirmation states, event count and quantity, R006’s transformation states, quality results, document status, and recorded lineage. The fixed facts are correct and the text consistently separates proposals from approved implementation. The quiz keys and explanations are correct. The main shortfall is density and repetition: the core number set returns in the scene, conversation, technical sections, practical tables, and ending; this is understandable for integration but burdens readers. **No blocker.**

## HTML, source, and limitations

Static inspection found one `<article>` per file, three four-option quiz questions, two dialogue groups, no image lacking an `alt` attribute, and matching table/caption counts. Existing article structures and technical sections match HEAD; no article markup regression was identified. The 066 role/avatar mismatch above remains. I did not run a browser render, Blogger publish preview, test suite, or reader study in this review.

DMBOK book text and DAMA/CDMP references were not independently verified. Technical scores assess internal explanations and consistency with the supplied case files; they do not certify official DMBOK completeness. No reader sentiment was measured. No source files were edited during this review.
