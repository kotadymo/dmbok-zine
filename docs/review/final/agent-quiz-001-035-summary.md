# Independent quiz rereview: DMBOK 001–035

- Questions examined: **105** (3 per article across 001–035).
- Result: **100 PASS**, **5 PASS_NOTE** (low-severity pedagogy/context notes); no blocking technical or answer-key defects found.
- Scope reread: each current article’s question stem, all four choices, keyed answer, and all four option explanations. The CSV preserves the actual text for audit and provides a per-question rationale.
- Case evidence checked where relevant: `docs/case-baseline.md`, `data/README.md`, `data/expected_results.json`, and pertinent `residents_raw.csv`, `worlds.csv`, `status_codes.csv`, `access_matrix.csv`, `audit_log.csv`, `lineage.csv`, `address_history.csv`, `quality_rules.csv`, and `change_events.csv`.
- Specific checks: 005-Q2 = 120 × 4 min = 8 h; 011-Q2 = 9/10 = 90% (Q02’s 8/9 is a separate indicator); 015-Q2 has three downstream fields; 020-Q3 follows the documented exclusive `valid_to` boundary; 025-Q1 = 57/60 = 95%; 026-Q2 is 45 minutes against 60-minute RTO; 034-Q2 = 9 ACTIVE after version-1 mapping; 035-Q2 = 8 ACTIVE in the reference-valid analysis set after R007 is quarantined.
- Special issue targets in this range were checked directly: 003-Q2 (教材独自PDCO label), 007-Q1 (article’s owner/steward responsibility model), 014-Q3 (raw preservation vs validated-layer referential integrity), 018-Q2 (domain vs implementation by reference table), 020-Q2 (history key/period constraints), 026-Q3 (restore test), 027-Q3 (concurrency control), and 030-Q3 (minimized age-band data/re-identification).
- Low notes: 008-Q2 and 012-Q3 have conspicuously weak distractors; 028-Q1 and 031-Q1 are uniquely keyed but easy terminology/interpretation checks; 027-Q2’s increment premise is established in the immediately preceding article example but omitted from the stem, making it mildly context-dependent. Its article context disambiguates it.
- Limit: I did not line-by-line validate against authoritative DMBOK2 Revised book text. This review checks current article wording, domain consistency, article context, and shared case data. External legal applicability and public-site rendering were not tested.
- Source articles were not edited.
