# V4 editorial pass: episodes 001–023

## Baseline and scope

- Baseline: `2895ca44f11ebe50575810c9dfb76012a9965276` (main at start of this pass).
- Assigned files: `blog/posts/001-dmbok-introduction.html` through `blog/posts/023-dmbok-model-case.html`.
- The pass checked the actual HTML for all 23 episodes, with a cross-episode read of each opening scene, both dialogue blocks, and each ending, plus relevant v3 character, timeline, scene-map, and review notes.
- Ten episodes received editorial changes: 001, 002, 005, 008, 009, 010, 011, 012, 019, and 020. Changes were limited to story openings and character dialogue. Technical explanations, data, code, figures, quizzes, and answers were left unchanged.
- Across those ten episodes, 90 dialogue messages changed. No quiz or answer block changed.

## Editorial decisions

| Episode | Change |
|---:|---|
| 001 | Added a clearer first-day scene in the virtual city; let Maki show surprise and admit that she almost edited before checking the evidence. The 10 source rows remain confirmed, while the screen's measure and timestamp remain unknown. |
| 002 | Recast the report-like exchange as a conversation about what the request means by “resident count.” Kept the row/person distinction and MATRIX-99 as an unresolved value. |
| 005 | Kept the original calculation and assumptions, but made Maki's reaction and the distinction between a hopeful estimate and measured benefit explicit. No benefit, budget, or implementation is treated as approved. |
| 008 | Made the difference between a comparison value and a write-back to the raw record concrete in speech. The internal space and missing-value cases remain separate. |
| 009 | Made the distinction between Q01 completeness and an analysis-use rate conversational, while retaining the OWNER approval path and proposal status. |
| 010 | Sharpened the exchange between central and city-level responsibilities. SIM-A's A-to-ACTIVE mapping remains source-specific and unapproved. |
| 011 | Removed the dialogue's “教材上” phrasing, added Maki's concern about the unchanged 90% result, and retained the distinction between activity and outcome measures. |
| 012 | Reworked the meeting exchange to sound less like minutes while preserving the unconfirmed values and the unapproved owner/date proposals. |
| 019 | Added a virtual-city model-review scene and made the key-versus-identity distinction more personal. R001/R003 and R009/R010 remain candidates awaiting evidence. |
| 020 | Removed the explicit “018” article-number reference. The navigator now points to the in-world person/address-history diagram. The ending turns toward the repeated world-name issue used in the following episode. |

## Verification

Commands run in the isolated worktree:

- `python scripts/validate_articles.py` — PASS; 70 articles, 307 questions, structure and length gates passed.
- `python scripts/validate_datasets.py` — PASS; raw, identity, quality, event, change-event, document, and lineage checks passed.
- `python scripts/analyze_dialogue.py` — completed; 70 articles, 140 dialogue blocks, 761 turns, no exact repeated lines or near-duplicate candidates under the script's threshold.
- `python scripts/compare_quiz_blocks.py --baseline 2895ca44f11ebe50575810c9dfb76012a9965276` — PASS; all 70 quiz sections are byte-identical to the starting main commit, with 307 question blocks and 100 mock-exam answer blocks.
- `git diff --check` — PASS.

This is the range editor's record, not an independent final review. An independent reviewer should re-read the changed full articles, especially the 001, 005, 009, and 019 dialogue changes, before final scoring.
