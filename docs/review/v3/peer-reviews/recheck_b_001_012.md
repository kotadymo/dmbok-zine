# Independent V3 Second-Edit Re-review: Episodes 001–012

- Baseline SHA: 09ceb2ed4d21919a63ea6fb66fe8ea3a41849b73.
- Current worktree HEAD: bcc22b4035d7649dea3ced19abcb0f3f039dd19e.
- Unchanged episodes (001, 003–008, 010–012) retain the full-text review recorded in `review_b_001_012.md`. After A’s second edit, I reread the complete changed current articles 002 and 009 from opening through references, quizzes, and endings, and rechecked all 12 question blocks against V2. No repository source edits.
- Baseline vectors/evidence are archived in docs/review/v3/article-scores.csv and docs/review/v3/narrative-scores.csv; V3 scores below are my independent scoring.
- `scripts/validate_articles.py` PASS (70 articles/307 questions); `scripts/validate_datasets.py` PASS. The quiz blocks are byte-identical to V2 for all 12 episodes. The latest changed blocks for 002 and 009 were manually rechecked: keys D/A/B and B/A/D, all four options and explanations consistent. Local Chromium render after the latest edits passed at 375px and 1280px for all 140 article/viewport pairs. Blogger theme/public rendering remains unverified.
- ReaderText length and HTML structure were checked by the current validator; the changed articles were reread in full.
- HTML=5 uses local Chromium evidence for 375px/1280px plus static validation. I ran the renderer after the latest edits: 140/140 viewport checks passed. Blogger theme/public rendering remains unverified.
- DMBOK canonical book text was not independently line-checked. Data facts/calculations in scope were checked against shared datasets and validators.

## Summary

| Episode | Article V2 → V3 | Narrative V2 → V3 | Blocking issue |
|---:|---:|---:|---|
| 001 | 88 → 90 | 70 → 86 | None observed |
| 002 | 90 → 90 | 62 → 81 | None observed |
| 003 | 89 → 89 | 62 → 86 | None observed |
| 004 | 90 → 90 | 67 → 84 | None observed |
| 005 | 88 → 88 | 70 → 84 | None observed |
| 006 | 90 → 90 | 68 → 84 | None observed |
| 007 | 90 → 90 | 67 → 88 | None observed |
| 008 | 90 → 90 | 64 → 86 | None observed |
| 009 | 90 → 90 | 70 → 87 | None observed |
| 010 | 91 → 90 | 75 → 86 | None observed |
| 011 | 92 → 92 | 71 → 91 | None observed |
| 012 | 92 → 92 | 66 → 90 | None observed |

Article-rubric average: V2 90.0; V3 90.1. Narrative-rubric average: V2 67.7; V3 86.1.

All 12 remain below 95 in both rubrics. No blocking case-data, identity-timing, approval/implementation, or character-knowledge contradiction was found in 001–012. The second edit resolves the clearest duplication in 002 and removes the repeated conflict summary in 009; both still use a formal alternating Q&A pattern.

## Per-episode scores and evidence

### 001 — 001-dmbok-introduction.html

Article rubric: baseline 88/100 vector 17,9,9,8,9,4,9,5,5,4,4,5; current 90/100 vector 17,9,9,9,10,4,9,5,5,4,4,5. Order: tech,coverage,clarity,story,timeline,character,dialogue,integration,data,questions,japanese,html.
**Current article-category evidence**
- 技術 17: DMBOK/CDMPと11知識領域。原典本文の逐項照合は未実施。
- 範囲 9: DMBOK/CDMPと11知識領域を解説し実例へ適用。
- 初学者の明瞭さ 9: 具体例/表で主要な区別を説明。DMBOK/CDMPと11知識領域。
- 物語構成 9: 初日、数字の不一致を見て修正ボタンへ伸ばした手を止める。
- 時系列 10: raw10行。R001/R003の人物同一性は未確定。 将来の本人確認結果を先取りしない。
- 人物 4: まきが行動を起こす。初日、数字の不一致を見て修正ボタンへ伸ばした手を止める。
- 会話 9: 仮説検証の交互応答だが説明型の質問が中心。
- 融合 5: 場面と実例がDMBOK/CDMPと11知識領域の説明を支える。
- データ 5: raw10行。R001/R003の人物同一性は未確定。 共通データ検証PASS。
- 設問 4: 3問・A-D全選択肢解説はV2と同一。全キーと選択肢を確認し不一致なし。
- 日本語 4: 日本語本文を通読。全体は明瞭だが専門用語が続く箇所あり。
- HTML 5: 静的検査と、最新稿のローカル375/1280px Chromium表示PASSを根拠に5。Blogger公開テーマ未検証。
Narrative rubric: baseline 70/100 vector 8,7,8,8,8,6,7,5,7,6; current 86/100 vector 9,9,9,9,10,9,8,7,8,8. Order: hook,problem,development,scene_timeline,knowledge_state,maki_agency_growth,dialogue_naturalness,dialogue_structure_variety,story_explanation_integration,next_episode_ending.
**Current narrative-category evidence**
- 冒頭の引き 9: 初日、数字の不一致を見て修正ボタンへ伸ばした手を止める。
- 問題設定 9: raw10行。R001/R003の人物同一性は未確定。 初日、数字の不一致を見て修正ボタンへ伸ばした手を止める。
- 展開/解決 9: 初日、数字の不一致を見て修正ボタンへ伸ばした手を止める。 事実と承認/実装を越える解決をしない。
- 場面/時系列 9: 当話で得た情報だけを使う。raw10行。R001/R003の人物同一性は未確定。
- 知識状態 10: raw10行。R001/R003の人物同一性は未確定。 人物同一性を早期確定しない。
- まきの主体性 9: まき自身が手を止める/整理する/提案する。初日、数字の不一致を見て修正ボタンへ伸ばした手を止める。
- 会話自然さ 8: 仮説検証の交互応答だが説明型の質問が中心。
- 会話構造多様性 7: 仮説検証の交互応答だが説明型の質問が中心。 構成は大半が交互Q&Aのため満点にしない。
- 物語/解説の融合 8: DMBOK/CDMPと11知識領域を当話の場面と実例へつなぐ。
- 次話接続 8: 次話で「10」が何を数えた値か利用者に確認。
Archived V2 evidence summary: tech:11領域を整理し人物数と記録数を区別（DMBOK原典未照合）; coverage:DMBOK/CDMPと管理目的; clarity:用語を住民例で説明; story:赴任初日の不一致; timeline:重複候補を未確定のまま保持; character:まきが問いAIが助言; dialogue:調査行動へ導く; integration:台帳問題から知識領域へ; data:raw10件と候補ペア; questions:3問・全選択肢解説、誤答は易しめ; japanese:読みやすいが情報量多め; html:現稿はChromium 375/1280pxで横溢れ・caption/header/alt/wrapper欠落なし、静的構造/レスポンシブ確認済み。Blogger公開テーマは未検証として別途留保（5点はローカル検証に基づく）。
Residual: 初回の動作と不一致が強化。11領域解説が長く、会話と実例が問いを重ねる。

### 002 — 002-dmbok-data-assets.html

Article rubric: baseline 90/100 vector 17,9,9,8,9,4,10,5,5,4,5,5; current 90/100 vector 17,9,9,9,9,4,9,5,5,4,5,5. Order: tech,coverage,clarity,story,timeline,character,dialogue,integration,data,questions,japanese,html.
**Current article-category evidence**
- 技術 17: データ/情報/知識、文脈、データ資産。原典本文の逐項照合は未実施。
- 範囲 9: データ/情報/知識、文脈、データ資産を解説し実例へ適用。
- 初学者の明瞭さ 9: 具体例/表で主要な区別を説明。データ/情報/知識、文脈、データ資産。
- 物語構成 9: 10件を人数として載せかけた相談から、単位・用途・見出し・未照合値の扱いへ進む。
- 時系列 9: 世界ID件数5/3/1/1、MATRIX-99は未照合。 将来の本人確認結果を先取りしない。
- 人物 4: まきが用途と単位を問い、人物数と原データ行数を分ける。
- 会話 9: 対話が用途確認から誤転用防止と報告表記へ進み、既存の確認質問を再演しなくなった。
- 融合 5: 場面と実例がデータ/情報/知識、文脈、データ資産の説明を支える。
- データ 5: 世界ID件数5/3/1/1、MATRIX-99は未照合。 共通データ検証PASS。
- 設問 4: 3問・A-D全選択肢解説はV2と同一。全キーと選択肢を確認し不一致なし。
- 日本語 5: 日本語本文を通読。全体は明瞭だが専門用語が続く箇所あり。
- HTML 5: 静的検査と、最新稿のローカル375/1280px Chromium表示PASSを根拠に5。Blogger公開テーマ未検証。
Narrative rubric: baseline 62/100 vector 6,7,6,7,8,7,5,4,6,6; current 81/100 vector 8,8,8,9,10,8,8,7,7,8. Order: hook,problem,development,scene_timeline,knowledge_state,maki_agency_growth,dialogue_naturalness,dialogue_structure_variety,story_explanation_integration,next_episode_ending.
**Current narrative-category evidence**
- 冒頭の引き 8: 10件の原記録を人数として報告しかける。
- 問題設定 8: 集計の単位・利用目的が誤解され、未照合値の扱いも残る。
- 展開/解決 8: 会話で報告名と用途制限を選び、人物数は別に定義・証拠を要すると整理する。依頼者の返答や人物数は創作しない。
- 場面/時系列 9: 当話で得た情報だけを使う。世界ID件数5/3/1/1、MATRIX-99は未照合。
- 知識状態 10: 世界ID件数5/3/1/1、MATRIX-99は未照合。 人物同一性を早期確定しない。
- まきの主体性 8: まきが依頼者へ単位を問い、用途と報告条件を自分で整理する。
- 会話自然さ 8: 報告の用途を詰めるが、支援役との応答はなお説明的。
- 会話構造多様性 7: 単位確認→誤転用防止→次の役割という進行だが、交互Q&A型は残る。
- 物語/解説の融合 7: データ/情報/知識、文脈、データ資産を当話の場面と実例へつなぐ。
- 次話接続 8: 次話で知識領域を用い担当者を整理。
Archived V2 evidence summary: tech:データ/情報/知識を学習整理と留保し資産と会計を区別（原典未照合）; coverage:文脈と再利用; clarity:数値10の具体例; story:意味不明の報告から調査; timeline:世界別5/3/1/1・合計10; character:学習者と支援役; dialogue:末尾説明を集計条件の保存へ具体化; integration:世界ID集計が例示; data:MATRIX-99を未補完; questions:3問・全解説、選択肢は単純; japanese:画像案/末尾会話を明瞭化; html:現稿はChromium 375/1280pxで横溢れ・caption/header/alt/wrapper欠落なし、静的構造/レスポンシブ確認済み。Blogger公開テーマは未検証として別途留保（5点はローカル検証に基づく）。
Residual: 依頼者の返答はまだ得ていないため人数は未算出。場面と会話はなお説明的な交互Q&Aだが、確認質問の同じ繰り返しは解消。

### 003 — 003-dmbok-knowledge-areas.html

Article rubric: baseline 89/100 vector 17,9,8,8,9,4,10,5,5,4,5,5; current 89/100 vector 17,9,8,9,9,4,9,5,5,4,5,5. Order: tech,coverage,clarity,story,timeline,character,dialogue,integration,data,questions,japanese,html.
**Current article-category evidence**
- 技術 17: 知識領域、文脈図、教材独自PDCO。原典本文の逐項照合は未実施。
- 範囲 9: 知識領域、文脈図、教材独自PDCOを解説し実例へ適用。
- 初学者の明瞭さ 8: 具体例/表で主要な区別を説明。知識領域、文脈図、教材独自PDCO。
- 物語構成 9: 三担当がR007を異なる問いで見て、まきが活動図を作る。
- 時系列 9: R007=MATRIX-99を未登録のまま保持。 将来の本人確認結果を先取りしない。
- 人物 4: まきが行動を起こす。三担当がR007を異なる問いで見て、まきが活動図を作る。
- 会話 9: 支援役から始まる共同調査型で変化がある。
- 融合 5: 場面と実例が知識領域、文脈図、教材独自PDCOの説明を支える。
- データ 5: R007=MATRIX-99を未登録のまま保持。 共通データ検証PASS。
- 設問 4: 3問・A-D全選択肢解説はV2と同一。全キーと選択肢を確認し不一致なし。
- 日本語 5: 日本語本文を通読。全体は明瞭だが専門用語が続く箇所あり。
- HTML 5: 静的検査と、最新稿のローカル375/1280px Chromium表示PASSを根拠に5。Blogger公開テーマ未検証。
Narrative rubric: baseline 62/100 vector 6,6,6,8,8,7,6,4,5,6; current 86/100 vector 8,8,8,9,10,8,9,8,9,9. Order: hook,problem,development,scene_timeline,knowledge_state,maki_agency_growth,dialogue_naturalness,dialogue_structure_variety,story_explanation_integration,next_episode_ending.
**Current narrative-category evidence**
- 冒頭の引き 8: 三担当がR007を異なる問いで見て、まきが活動図を作る。
- 問題設定 8: R007=MATRIX-99を未登録のまま保持。 三担当がR007を異なる問いで見て、まきが活動図を作る。
- 展開/解決 8: 三担当がR007を異なる問いで見て、まきが活動図を作る。 事実と承認/実装を越える解決をしない。
- 場面/時系列 9: 当話で得た情報だけを使う。R007=MATRIX-99を未登録のまま保持。
- 知識状態 10: R007=MATRIX-99を未登録のまま保持。 人物同一性を早期確定しない。
- まきの主体性 8: まき自身が手を止める/整理する/提案する。三担当がR007を異なる問いで見て、まきが活動図を作る。
- 会話自然さ 9: 支援役から始まる共同調査型で変化がある。
- 会話構造多様性 8: 支援役から始まる共同調査型で変化がある。 構成は大半が交互Q&Aのため満点にしない。
- 物語/解説の融合 9: 知識領域、文脈図、教材独自PDCOを当話の場面と実例へつなぐ。
- 次話接続 9: 次話でD001/D002の保存状態を確認。
Archived V2 evidence summary: tech:第1稿はPDCOを2024公式改訂情報と断定、第2稿は教材独自の補助枠と明記; coverage:11領域・文脈図・PDCO; clarity:概念数が多く密度高め; story:責任押し付け合いを相談先探索に改稿; timeline:後続ケースを先取りしない; character:聞き取りと整理; dialogue:補助分類の留保を末尾で反映; integration:担当者間の連携を図示; data:未登録世界ID; questions:3問・全解説; japanese:第1稿の画像案に文法崩れ、第2稿で修正; html:現稿はChromium 375/1280pxで横溢れ・caption/header/alt/wrapper欠落なし、静的構造/レスポンシブ確認済み。Blogger公開テーマは未検証として別途留保（5点はローカル検証に基づく）。
Residual: 複数担当の視点と、まきの活動図作成が有効。PDCOは教材整理と限定。

### 004 — 004-dmbok-lifecycle.html

Article rubric: baseline 90/100 vector 17,9,9,8,9,4,10,5,5,4,5,5; current 90/100 vector 17,9,9,9,9,4,9,5,5,4,5,5. Order: tech,coverage,clarity,story,timeline,character,dialogue,integration,data,questions,japanese,html.
**Current article-category evidence**
- 技術 17: ライフサイクル、保存、保留、廃棄。原典本文の逐項照合は未実施。
- 範囲 9: ライフサイクル、保存、保留、廃棄を解説し実例へ適用。
- 初学者の明瞭さ 9: 具体例/表で主要な区別を説明。ライフサイクル、保存、保留、廃棄。
- 物語構成 9: 今日中の削除要請を前にまきが操作を止め、選択肢を比較する。
- 時系列 9: D001 v1のみ処分候補。D002は保留、廃棄実行なし。 将来の本人確認結果を先取りしない。
- 人物 4: まきが行動を起こす。今日中の削除要請を前にまきが操作を止め、選択肢を比較する。
- 会話 9: 選択比較を使い締切場面を進める。
- 融合 5: 場面と実例がライフサイクル、保存、保留、廃棄の説明を支える。
- データ 5: D001 v1のみ処分候補。D002は保留、廃棄実行なし。 共通データ検証PASS。
- 設問 4: 3問・A-D全選択肢解説はV2と同一。全キーと選択肢を確認し不一致なし。
- 日本語 5: 日本語本文を通読。全体は明瞭だが専門用語が続く箇所あり。
- HTML 5: 静的検査と、最新稿のローカル375/1280px Chromium表示PASSを根拠に5。Blogger公開テーマ未検証。
Narrative rubric: baseline 67/100 vector 7,7,8,8,8,7,6,4,6,6; current 84/100 vector 8,8,9,9,10,9,8,7,8,8. Order: hook,problem,development,scene_timeline,knowledge_state,maki_agency_growth,dialogue_naturalness,dialogue_structure_variety,story_explanation_integration,next_episode_ending.
**Current narrative-category evidence**
- 冒頭の引き 8: 今日中の削除要請を前にまきが操作を止め、選択肢を比較する。
- 問題設定 8: D001 v1のみ処分候補。D002は保留、廃棄実行なし。 今日中の削除要請を前にまきが操作を止め、選択肢を比較する。
- 展開/解決 9: 今日中の削除要請を前にまきが操作を止め、選択肢を比較する。 事実と承認/実装を越える解決をしない。
- 場面/時系列 9: 当話で得た情報だけを使う。D001 v1のみ処分候補。D002は保留、廃棄実行なし。
- 知識状態 10: D001 v1のみ処分候補。D002は保留、廃棄実行なし。 人物同一性を早期確定しない。
- まきの主体性 9: まき自身が手を止める/整理する/提案する。今日中の削除要請を前にまきが操作を止め、選択肢を比較する。
- 会話自然さ 8: 選択比較を使い締切場面を進める。
- 会話構造多様性 7: 選択比較を使い締切場面を進める。 構成は大半が交互Q&Aのため満点にしない。
- 物語/解説の融合 8: ライフサイクル、保存、保留、廃棄を当話の場面と実例へつなぐ。
- 次話接続 8: 次話で改善の価値と費用を試算。
Archived V2 evidence summary: tech:ライフサイクル・保留・廃棄候補/実行を区別、法域依存は留保; coverage:取得から廃棄; clarity:D001/D002で説明; story:廃棄依頼; timeline:D001 v1のみ候補、D002保留; character:まきが判断に慎重; dialogue:末尾に保留/要件/承認記録を明示; integration:文書ケースが保存要件を提示; data:共通文書値; questions:3問・全解説、易しめ; japanese:画像案を候補確認の自然な文へ; html:現稿はChromium 375/1280pxで横溢れ・caption/header/alt/wrapper欠落なし、静的構造/レスポンシブ確認済み。Blogger公開テーマは未検証として別途留保（5点はローカル検証に基づく）。
Residual: 締切圧力が具体化し、候補/廃棄の差が明瞭。

### 005 — 005-dmbok-strategy.html

Article rubric: baseline 88/100 vector 16,9,9,8,9,4,10,5,4,4,5,5; current 88/100 vector 16,9,9,9,9,4,9,5,4,4,5,5. Order: tech,coverage,clarity,story,timeline,character,dialogue,integration,data,questions,japanese,html.
**Current article-category evidence**
- 技術 16: データ戦略、価値/費用/リスク、ROI仮説。原典本文の逐項照合は未実施。
- 範囲 9: データ戦略、価値/費用/リスク、ROI仮説を解説し実例へ適用。
- 初学者の明瞭さ 9: 具体例/表で主要な区別を説明。データ戦略、価値/費用/リスク、ROI仮説。
- 物語構成 9: 予算審査で実績を問われ、まきが仮説計算と測定案を提示。
- 時系列 9: 計算は教材仮定。実測/採用/承認と混同しない。 将来の本人確認結果を先取りしない。
- 人物 4: まきが行動を起こす。予算審査で実績を問われ、まきが仮説計算と測定案を提示。
- 会話 9: まきが計算と仮定を出し会話を主導。
- 融合 5: 場面と実例がデータ戦略、価値/費用/リスク、ROI仮説の説明を支える。
- データ 4: 計算は教材仮定。実測/採用/承認と混同しない。 共通データ検証PASS。
- 設問 4: 3問・A-D全選択肢解説はV2と同一。全キーと選択肢を確認し不一致なし。
- 日本語 5: 日本語本文を通読。全体は明瞭だが専門用語が続く箇所あり。
- HTML 5: 静的検査と、最新稿のローカル375/1280px Chromium表示PASSを根拠に5。Blogger公開テーマ未検証。
Narrative rubric: baseline 70/100 vector 7,8,7,8,8,7,6,5,7,7; current 84/100 vector 8,8,8,9,10,8,8,7,9,9. Order: hook,problem,development,scene_timeline,knowledge_state,maki_agency_growth,dialogue_naturalness,dialogue_structure_variety,story_explanation_integration,next_episode_ending.
**Current narrative-category evidence**
- 冒頭の引き 8: 予算審査で実績を問われ、まきが仮説計算と測定案を提示。
- 問題設定 8: 計算は教材仮定。実測/採用/承認と混同しない。 予算審査で実績を問われ、まきが仮説計算と測定案を提示。
- 展開/解決 8: 予算審査で実績を問われ、まきが仮説計算と測定案を提示。 事実と承認/実装を越える解決をしない。
- 場面/時系列 9: 当話で得た情報だけを使う。計算は教材仮定。実測/採用/承認と混同しない。
- 知識状態 10: 計算は教材仮定。実測/採用/承認と混同しない。 人物同一性を早期確定しない。
- まきの主体性 8: まき自身が手を止める/整理する/提案する。予算審査で実績を問われ、まきが仮説計算と測定案を提示。
- 会話自然さ 8: まきが計算と仮定を出し会話を主導。
- 会話構造多様性 7: まきが計算と仮定を出し会話を主導。 構成は大半が交互Q&Aのため満点にしない。
- 物語/解説の融合 9: データ戦略、価値/費用/リスク、ROI仮説を当話の場面と実例へつなぐ。
- 次話接続 9: 次話で判断責任の経路を確認。
Archived V2 evidence summary: tech:ROI算術と価値/費用/リスクの区別、計算は仮定で現場妥当性未検証; coverage:戦略と投資評価; clarity:数値例; story:予算審査; timeline:仮説を実績と混同しない; character:まきが提案; dialogue:末尾に担当/資源/測定を実行計画へ; integration:投資判断で学習; data:独立仮定値; questions:3問・全解説; japanese:画像案を仮定試算の説明へ; html:現稿はChromium 375/1280pxで横溢れ・caption/header/alt/wrapper欠落なし、静的構造/レスポンシブ確認済み。Blogger公開テーマは未検証として別途留保（5点はローカル検証に基づく）。
Residual: 仮説計算から測定提案へ。数字を実績/承認としない。

### 006 — 006-dmbok-governance.html

Article rubric: baseline 90/100 vector 17,9,9,8,9,4,10,5,5,4,5,5; current 90/100 vector 17,9,9,9,9,4,9,5,5,4,5,5. Order: tech,coverage,clarity,story,timeline,character,dialogue,integration,data,questions,japanese,html.
**Current article-category evidence**
- 技術 17: ガバナンスと課題管理。原典本文の逐項照合は未実施。
- 範囲 9: ガバナンスと課題管理を解説し実例へ適用。
- 初学者の明瞭さ 9: 具体例/表で主要な区別を説明。ガバナンスと課題管理。
- 物語構成 9: 依頼が窓口/運用/分析を巡り、まきが事実/仮説/証拠に分ける。
- 時系列 9: R004欠損のみ確認。値/原因/正式担当は未知。 将来の本人確認結果を先取りしない。
- 人物 4: まきが行動を起こす。依頼が窓口/運用/分析を巡り、まきが事実/仮説/証拠に分ける。
- 会話 9: 証拠と役割を問い、課題票の整理へ進む。
- 融合 5: 場面と実例がガバナンスと課題管理の説明を支える。
- データ 5: R004欠損のみ確認。値/原因/正式担当は未知。 共通データ検証PASS。
- 設問 4: 3問・A-D全選択肢解説はV2と同一。全キーと選択肢を確認し不一致なし。
- 日本語 5: 日本語本文を通読。全体は明瞭だが専門用語が続く箇所あり。
- HTML 5: 静的検査と、最新稿のローカル375/1280px Chromium表示PASSを根拠に5。Blogger公開テーマ未検証。
Narrative rubric: baseline 68/100 vector 7,7,7,8,8,7,6,5,7,6; current 84/100 vector 8,8,8,9,10,8,8,7,9,9. Order: hook,problem,development,scene_timeline,knowledge_state,maki_agency_growth,dialogue_naturalness,dialogue_structure_variety,story_explanation_integration,next_episode_ending.
**Current narrative-category evidence**
- 冒頭の引き 8: 依頼が窓口/運用/分析を巡り、まきが事実/仮説/証拠に分ける。
- 問題設定 8: R004欠損のみ確認。値/原因/正式担当は未知。 依頼が窓口/運用/分析を巡り、まきが事実/仮説/証拠に分ける。
- 展開/解決 8: 依頼が窓口/運用/分析を巡り、まきが事実/仮説/証拠に分ける。 事実と承認/実装を越える解決をしない。
- 場面/時系列 9: 当話で得た情報だけを使う。R004欠損のみ確認。値/原因/正式担当は未知。
- 知識状態 10: R004欠損のみ確認。値/原因/正式担当は未知。 人物同一性を早期確定しない。
- まきの主体性 8: まき自身が手を止める/整理する/提案する。依頼が窓口/運用/分析を巡り、まきが事実/仮説/証拠に分ける。
- 会話自然さ 8: 証拠と役割を問い、課題票の整理へ進む。
- 会話構造多様性 7: 証拠と役割を問い、課題票の整理へ進む。 構成は大半が交互Q&Aのため満点にしない。
- 物語/解説の融合 9: ガバナンスと課題管理を当話の場面と実例へつなぐ。
- 次話接続 9: 次話で役割と権限の分担を整理。
Archived V2 evidence summary: tech:ガバナンスと実行管理、判断/実装を区別（原典未照合）; coverage:目的/監督/責任; clarity:R004で説明; story:修正依頼の行き先; timeline:R004を未解決のまま保持; character:まきが即時修正を控える; dialogue:末尾に対象/影響/判断先を記録; integration:責任分担の必要が場面から出る; data:raw欠損保持; questions:3問・全解説; japanese:画像案の助詞欠落を修正; html:現稿はChromium 375/1280pxで横溢れ・caption/header/alt/wrapper欠落なし、静的構造/レスポンシブ確認済み。Blogger公開テーマは未検証として別途留保（5点はローカル検証に基づく）。
Residual: 担当間を巡る困り事を課題票へ。正式担当者は決めた扱いにしない。

### 007 — 007-dmbok-roles.html

Article rubric: baseline 90/100 vector 17,9,9,8,9,4,10,5,5,4,5,5; current 90/100 vector 17,9,9,9,9,4,9,5,5,4,5,5. Order: tech,coverage,clarity,story,timeline,character,dialogue,integration,data,questions,japanese,html.
**Current article-category evidence**
- 技術 17: 役割、RACI、アクセス権限。原典本文の逐項照合は未実施。
- 範囲 9: 役割、RACI、アクセス権限を解説し実例へ適用。
- 初学者の明瞭さ 9: 具体例/表で主要な区別を説明。役割、RACI、アクセス権限。
- 物語構成 9: 技術担当が入力を止め、まきが曖昧な依頼を自ら修正。
- 時系列 9: OPERATORはresident_raw書込可だが承認不可。OWNER権限はquality_rulesに限定。 将来の本人確認結果を先取りしない。
- 人物 4: まきが行動を起こす。技術担当が入力を止め、まきが曖昧な依頼を自ら修正。
- 会話 9: まきの自己訂正が具体的。
- 融合 5: 場面と実例が役割、RACI、アクセス権限の説明を支える。
- データ 5: OPERATORはresident_raw書込可だが承認不可。OWNER権限はquality_rulesに限定。 共通データ検証PASS。
- 設問 4: 3問・A-D全選択肢解説はV2と同一。全キーと選択肢を確認し不一致なし。
- 日本語 5: 日本語本文を通読。全体は明瞭だが専門用語が続く箇所あり。
- HTML 5: 静的検査と、最新稿のローカル375/1280px Chromium表示PASSを根拠に5。Blogger公開テーマ未検証。
Narrative rubric: baseline 67/100 vector 7,7,7,8,8,7,6,4,7,6; current 88/100 vector 8,8,9,9,10,9,9,8,9,9. Order: hook,problem,development,scene_timeline,knowledge_state,maki_agency_growth,dialogue_naturalness,dialogue_structure_variety,story_explanation_integration,next_episode_ending.
**Current narrative-category evidence**
- 冒頭の引き 8: 技術担当が入力を止め、まきが曖昧な依頼を自ら修正。
- 問題設定 8: OPERATORはresident_raw書込可だが承認不可。OWNER権限はquality_rulesに限定。 技術担当が入力を止め、まきが曖昧な依頼を自ら修正。
- 展開/解決 9: 技術担当が入力を止め、まきが曖昧な依頼を自ら修正。 事実と承認/実装を越える解決をしない。
- 場面/時系列 9: 当話で得た情報だけを使う。OPERATORはresident_raw書込可だが承認不可。OWNER権限はquality_rulesに限定。
- 知識状態 10: OPERATORはresident_raw書込可だが承認不可。OWNER権限はquality_rulesに限定。 人物同一性を早期確定しない。
- まきの主体性 9: まき自身が手を止める/整理する/提案する。技術担当が入力を止め、まきが曖昧な依頼を自ら修正。
- 会話自然さ 9: まきの自己訂正が具体的。
- 会話構造多様性 8: まきの自己訂正が具体的。 構成は大半が交互Q&Aのため満点にしない。
- 物語/解説の融合 9: 役割、RACI、アクセス権限を当話の場面と実例へつなぐ。
- 次話接続 9: 次話でR006の空白処理条件を検討。
Archived V2 evidence summary: tech:owner/steward/custodianと技術実行を区別、組織適用は調整要; coverage:役割/RACI; clarity:責任表の例; story:技術担当に訂正判断が来る; timeline:証拠と承認を分離; character:まきが担当像を修正; dialogue:末尾で役割差を次話へ; integration:責任混乱から役割説明; data:値を勝手に更新しない; questions:3問・全解説; japanese:画像案を自然な文へ; html:現稿はChromium 375/1280pxで横溢れ・caption/header/alt/wrapper欠落なし、静的構造/レスポンシブ確認済み。Blogger公開テーマは未検証として別途留保（5点はローカル検証に基づく）。
Residual: まきが依頼を修正。技術権限と業務承認の境界が整合。

### 008 — 008-dmbok-policies.html

Article rubric: baseline 90/100 vector 17,9,9,8,9,4,10,5,5,4,5,5; current 90/100 vector 17,9,9,9,9,4,9,5,5,4,5,5. Order: tech,coverage,clarity,story,timeline,character,dialogue,integration,data,questions,japanese,html.
**Current article-category evidence**
- 技術 17: 方針/標準/手順と例外。原典本文の逐項照合は未実施。
- 範囲 9: 方針/標準/手順と例外を解説し実例へ適用。
- 初学者の明瞭さ 9: 具体例/表で主要な区別を説明。方針/標準/手順と例外。
- 物語構成 9: 書戻し設定の危険を見つけ、比較用値と原本を分ける。
- 時系列 9: R006比較値だけ整形。原本とQ07=9/10維持。 将来の本人確認結果を先取りしない。
- 人物 4: まきが行動を起こす。書戻し設定の危険を見つけ、比較用値と原本を分ける。
- 会話 9: 失敗発見を短い応酬で特定。
- 融合 5: 場面と実例が方針/標準/手順と例外の説明を支える。
- データ 5: R006比較値だけ整形。原本とQ07=9/10維持。 共通データ検証PASS。
- 設問 4: 3問・A-D全選択肢解説はV2と同一。全キーと選択肢を確認し不一致なし。
- 日本語 5: 日本語本文を通読。全体は明瞭だが専門用語が続く箇所あり。
- HTML 5: 静的検査と、最新稿のローカル375/1280px Chromium表示PASSを根拠に5。Blogger公開テーマ未検証。
Narrative rubric: baseline 64/100 vector 5,6,7,8,9,7,6,4,6,6; current 86/100 vector 8,8,8,9,10,9,8,8,9,9. Order: hook,problem,development,scene_timeline,knowledge_state,maki_agency_growth,dialogue_naturalness,dialogue_structure_variety,story_explanation_integration,next_episode_ending.
**Current narrative-category evidence**
- 冒頭の引き 8: 書戻し設定の危険を見つけ、比較用値と原本を分ける。
- 問題設定 8: R006比較値だけ整形。原本とQ07=9/10維持。 書戻し設定の危険を見つけ、比較用値と原本を分ける。
- 展開/解決 8: 書戻し設定の危険を見つけ、比較用値と原本を分ける。 事実と承認/実装を越える解決をしない。
- 場面/時系列 9: 当話で得た情報だけを使う。R006比較値だけ整形。原本とQ07=9/10維持。
- 知識状態 10: R006比較値だけ整形。原本とQ07=9/10維持。 人物同一性を早期確定しない。
- まきの主体性 9: まき自身が手を止める/整理する/提案する。書戻し設定の危険を見つけ、比較用値と原本を分ける。
- 会話自然さ 8: 失敗発見を短い応酬で特定。
- 会話構造多様性 8: 失敗発見を短い応酬で特定。 構成は大半が交互Q&Aのため満点にしない。
- 物語/解説の融合 9: 方針/標準/手順と例外を当話の場面と実例へつなぐ。
- 次話接続 9: 次話で品質ルールの承認先を確認。
Archived V2 evidence summary: tech:方針/標準/手順と例外を区別; coverage:運用ルール設計; clarity:氏名空白の具体例; story:変換をめぐる相談; timeline:R006の派生値だけ整形しraw保持; character:まきが標準と実装を整理; dialogue:末尾を話題固有に明確化; integration:空白処理が概念を導く; data:原本不変; questions:3問・全解説; japanese:画像案で前後/内部空白を明示; html:現稿はChromium 375/1280pxで横溢れ・caption/header/alt/wrapper欠落なし、静的構造/レスポンシブ確認済み。Blogger公開テーマは未検証として別途留保（5点はローカル検証に基づく）。
Residual: 原本書戻しの危険を発見し派生値へ限定。本人確認とは区別。

### 009 — 009-dmbok-decision-rights.html

Article rubric: baseline 90/100 vector 17,9,9,8,9,4,10,5,5,4,5,5; current 90/100 vector 17,9,9,9,9,4,9,5,5,4,5,5. Order: tech,coverage,clarity,story,timeline,character,dialogue,integration,data,questions,japanese,html.
**Current article-category evidence**
- 技術 17: 意思決定権、評議会、変更管理。原典本文の逐項照合は未実施。
- 範囲 9: 意思決定権、評議会、変更管理を解説し実例へ適用。
- 初学者の明瞭さ 9: 具体例/表で主要な区別を説明。意思決定権、評議会、変更管理。
- 物語構成 9: 分析/業務担当の懸念がぶつかり、まきが指標と承認を分ける。
- 時系列 9: Q01=9/10。用途別指標と共通品質ルールを区別。 将来の本人確認結果を先取りしない。
- 人物 4: まきが行動を起こす。分析/業務担当の懸念がぶつかり、まきが指標と承認を分ける。
- 会話 9: 会話が提案の分離、誤読防止条件、承認者確認、OWNERへの未承認提案と段階化。専門家問答の調子は残る。
- 融合 5: 場面と実例が意思決定権、評議会、変更管理の説明を支える。
- データ 5: Q01=9/10。用途別指標と共通品質ルールを区別。 共通データ検証PASS。
- 設問 4: 3問・A-D全選択肢解説はV2と同一。全キーと選択肢を確認し不一致なし。
- 日本語 5: 日本語本文を通読。全体は明瞭だが専門用語が続く箇所あり。
- HTML 5: 静的検査と、最新稿のローカル375/1280px Chromium表示PASSを根拠に5。Blogger公開テーマ未検証。
Narrative rubric: baseline 70/100 vector 7,7,8,8,8,7,7,5,7,6; current 87/100 vector 8,8,9,9,10,9,9,8,8,9. Order: hook,problem,development,scene_timeline,knowledge_state,maki_agency_growth,dialogue_naturalness,dialogue_structure_variety,story_explanation_integration,next_episode_ending.
**Current narrative-category evidence**
- 冒頭の引き 8: 分析/業務担当の懸念がぶつかり、まきが指標と承認を分ける。
- 問題設定 8: Q01=9/10。用途別指標と共通品質ルールを区別。 分析/業務担当の懸念がぶつかり、まきが指標と承認を分ける。
- 展開/解決 9: まきが別指標案から承認経路まで整える。提案中のまま渡し、承認済みとはしない。
- 場面/時系列 9: 当話で得た情報だけを使う。Q01=9/10。用途別指標と共通品質ルールを区別。
- 知識状態 10: Q01=9/10。用途別指標と共通品質ルールを区別。 人物同一性を早期確定しない。
- まきの主体性 9: まきが既存ルールを守り、分母条件・承認権・提案先を自分で整理する。
- 会話自然さ 9: 対話が分母・権限・引継ぎを順番に詰めるが、実在の承認者との交渉は描かれない。
- 会話構造多様性 8: 提案→誤読条件→権限確認→未承認の提案先へ展開し、場面の対立を再要約しない。交互進行は残る。
- 物語/解説の融合 8: 意思決定権、評議会、変更管理を当話の場面と実例へつなぐ。
- 次話接続 9: 次話で各世界と中央の責任境界を検討。
Archived V2 evidence summary: tech:提案/協議/承認/例外の権限を区別; coverage:決定権と評議会; clarity:変更案の例; story:標準変更が横断判断を生む; timeline:提案を承認済み事実としない; character:まきが中央集約を問い直す; dialogue:末尾で評議会/現場の境界を具体化; integration:会議判断から概念へ; data:未承認状態を維持; questions:3問・全解説; japanese:画像案に影響範囲/決裁者; html:現稿はChromium 375/1280pxで横溢れ・caption/header/alt/wrapper欠落なし、静的構造/レスポンシブ確認済み。Blogger公開テーマは未検証として別途留保（5点はローカル検証に基づく）。
Residual: 用途別分析とQ01を分け、提案/承認を区別。場面の対立はやや説明的。

### 010 — 010-dmbok-operating-model.html

Article rubric: baseline 91/100 vector 17,9,9,9,9,4,10,5,5,4,5,5; current 90/100 vector 17,9,9,9,9,4,9,5,5,4,5,5. Order: tech,coverage,clarity,story,timeline,character,dialogue,integration,data,questions,japanese,html.
**Current article-category evidence**
- 技術 17: 集中/分散/連邦型運営。原典本文の逐項照合は未実施。
- 範囲 9: 集中/分散/連邦型運営を解説し実例へ適用。
- 初学者の明瞭さ 9: 具体例/表で主要な区別を説明。集中/分散/連邦型運営。
- 物語構成 9: 都市Bの代表が中央案に反論し、まきが意味/保存/承認に分解。
- 時系列 9: SIM-A A→ACTIVEはsource限定。原本上書きや承認済み決定なし。 将来の本人確認結果を先取りしない。
- 人物 4: まきが行動を起こす。都市Bの代表が中央案に反論し、まきが意味/保存/承認に分解。
- 会話 9: 地域の反論を受け責任案を整理。
- 融合 5: 場面と実例が集中/分散/連邦型運営の説明を支える。
- データ 5: SIM-A A→ACTIVEはsource限定。原本上書きや承認済み決定なし。 共通データ検証PASS。
- 設問 4: 3問・A-D全選択肢解説はV2と同一。全キーと選択肢を確認し不一致なし。
- 日本語 5: 日本語本文を通読。全体は明瞭だが専門用語が続く箇所あり。
- HTML 5: 静的検査と、最新稿のローカル375/1280px Chromium表示PASSを根拠に5。Blogger公開テーマ未検証。
Narrative rubric: baseline 75/100 vector 7,8,8,8,9,8,7,6,8,6; current 86/100 vector 9,9,8,9,10,8,8,7,9,9. Order: hook,problem,development,scene_timeline,knowledge_state,maki_agency_growth,dialogue_naturalness,dialogue_structure_variety,story_explanation_integration,next_episode_ending.
**Current narrative-category evidence**
- 冒頭の引き 9: 都市Bの代表が中央案に反論し、まきが意味/保存/承認に分解。
- 問題設定 9: SIM-A A→ACTIVEはsource限定。原本上書きや承認済み決定なし。 都市Bの代表が中央案に反論し、まきが意味/保存/承認に分解。
- 展開/解決 8: 都市Bの代表が中央案に反論し、まきが意味/保存/承認に分解。 事実と承認/実装を越える解決をしない。
- 場面/時系列 9: 当話で得た情報だけを使う。SIM-A A→ACTIVEはsource限定。原本上書きや承認済み決定なし。
- 知識状態 10: SIM-A A→ACTIVEはsource限定。原本上書きや承認済み決定なし。 人物同一性を早期確定しない。
- まきの主体性 8: まき自身が手を止める/整理する/提案する。都市Bの代表が中央案に反論し、まきが意味/保存/承認に分解。
- 会話自然さ 8: 地域の反論を受け責任案を整理。
- 会話構造多様性 7: 地域の反論を受け責任案を整理。 構成は大半が交互Q&Aのため満点にしない。
- 物語/解説の融合 9: 集中/分散/連邦型運営を当話の場面と実例へつなぐ。
- 次話接続 9: 次話で活動と品質結果を測定。
Archived V2 evidence summary: tech:集中/分散/連邦とコード対応を説明、組織依存は残る; coverage:3モデルと判断範囲; clarity:SIM-A例; story:現場の懸念と統一案、第2稿見出しを問い返しに修正; timeline:独自コードは将来仮定; character:まきが中央案を再考; dialogue:末尾で中央定義/各世界運用を具体化; integration:反論がモデル選択を生む; data:未登録値をACTIVEへ補完しない; questions:3問・全解説; japanese:第1稿画像案の文法崩れを修正; html:現稿はChromium 375/1280pxで横溢れ・caption/header/alt/wrapper欠落なし、静的構造/レスポンシブ確認済み。Blogger公開テーマは未検証として別途留保（5点はローカル検証に基づく）。
Residual: 地域の反論から共通/現場の責任案へ。SIM-Aの範囲を維持。

### 011 — 011-dmbok-governance-kpi.html

Article rubric: baseline 92/100 vector 18,9,9,8,10,4,10,5,5,4,5,5; current 92/100 vector 18,9,9,9,10,4,9,5,5,4,5,5. Order: tech,coverage,clarity,story,timeline,character,dialogue,integration,data,questions,japanese,html.
**Current article-category evidence**
- 技術 18: KPI、活動/成果、基準値/目標。原典本文の逐項照合は未実施。
- 範囲 9: KPI、活動/成果、基準値/目標を解説し実例へ適用。
- 初学者の明瞭さ 9: 具体例/表で主要な区別を説明。KPI、活動/成果、基準値/目標。
- 物語構成 9: 会議数とQ01測定カードを並べ、まきが因果を問い直す。
- 時系列 10: Q01=9/10、Q02=8/9。条件/分母を別にする。 将来の本人確認結果を先取りしない。
- 人物 4: まきが行動を起こす。会議数とQ01測定カードを並べ、まきが因果を問い直す。
- 会話 9: 仮説と測定条件を見直す会話。
- 融合 5: 場面と実例がKPI、活動/成果、基準値/目標の説明を支える。
- データ 5: Q01=9/10、Q02=8/9。条件/分母を別にする。 共通データ検証PASS。
- 設問 4: 3問・A-D全選択肢解説はV2と同一。全キーと選択肢を確認し不一致なし。
- 日本語 5: 日本語本文を通読。全体は明瞭だが専門用語が続く箇所あり。
- HTML 5: 静的検査と、最新稿のローカル375/1280px Chromium表示PASSを根拠に5。Blogger公開テーマ未検証。
Narrative rubric: baseline 71/100 vector 6,7,8,8,9,8,6,4,8,7; current 91/100 vector 9,9,9,10,10,9,9,8,9,9. Order: hook,problem,development,scene_timeline,knowledge_state,maki_agency_growth,dialogue_naturalness,dialogue_structure_variety,story_explanation_integration,next_episode_ending.
**Current narrative-category evidence**
- 冒頭の引き 9: 会議数とQ01測定カードを並べ、まきが因果を問い直す。
- 問題設定 9: Q01=9/10、Q02=8/9。条件/分母を別にする。 会議数とQ01測定カードを並べ、まきが因果を問い直す。
- 展開/解決 9: 会議数とQ01測定カードを並べ、まきが因果を問い直す。 事実と承認/実装を越える解決をしない。
- 場面/時系列 10: 当話で得た情報だけを使う。Q01=9/10、Q02=8/9。条件/分母を別にする。
- 知識状態 10: Q01=9/10、Q02=8/9。条件/分母を別にする。 人物同一性を早期確定しない。
- まきの主体性 9: まき自身が手を止める/整理する/提案する。会議数とQ01測定カードを並べ、まきが因果を問い直す。
- 会話自然さ 9: 仮説と測定条件を見直す会話。
- 会話構造多様性 8: 仮説と測定条件を見直す会話。 構成は大半が交互Q&Aのため満点にしない。
- 物語/解説の融合 9: KPI、活動/成果、基準値/目標を当話の場面と実例へつなぐ。
- 次話接続 9: 次話で未解決課題の優先順位と担当を持ち寄る。
Archived V2 evidence summary: tech:活動/成果、先行/遅行、完全性/正確性を区別（原典未照合）; coverage:KPI定義から評価; clarity:90%基準/100%目標; story:会議数だけ増え品質不変; timeline:Q01=9/10、Q02=8/9; character:まきが分母操作に気付く; dialogue:第2稿で90%は正確性/業務成果でないと明確化; integration:測定値が判断へ結び付く; data:指標別分母維持; questions:3問・全解説; japanese:第1稿画像案の助詞不足を修正; html:現稿はChromium 375/1280pxで横溢れ・caption/header/alt/wrapper欠落なし、静的構造/レスポンシブ確認済み。Blogger公開テーマは未検証として別途留保（5点はローカル検証に基づく）。
Residual: 会議数と測定結果を対置。活動/成果と分母が正確。

### 012 — 012-dmbok-governance-case.html

Article rubric: baseline 92/100 vector 18,9,9,8,10,4,10,5,5,4,5,5; current 92/100 vector 18,9,9,9,10,4,9,5,5,4,5,5. Order: tech,coverage,clarity,story,timeline,character,dialogue,integration,data,questions,japanese,html.
**Current article-category evidence**
- 技術 18: ガバナンス導入、課題、教育/定着。原典本文の逐項照合は未実施。
- 範囲 9: ガバナンス導入、課題、教育/定着を解説し実例へ適用。
- 初学者の明瞭さ 9: 具体例/表で主要な区別を説明。ガバナンス導入、課題、教育/定着。
- 物語構成 9: 課題カードの会議でまきが影響/証拠/依存の比較軸を作る。
- 時系列 10: R004/R007未確定。Q01/Q03=9/10。担当案は未承認。 将来の本人確認結果を先取りしない。
- 人物 4: まきが行動を起こす。課題カードの会議でまきが影響/証拠/依存の比較軸を作る。
- 会話 9: 決められる範囲と次の作業に焦点。
- 融合 5: 場面と実例がガバナンス導入、課題、教育/定着の説明を支える。
- データ 5: R004/R007未確定。Q01/Q03=9/10。担当案は未承認。 共通データ検証PASS。
- 設問 4: 3問・A-D全選択肢解説はV2と同一。全キーと選択肢を確認し不一致なし。
- 日本語 5: 日本語本文を通読。全体は明瞭だが専門用語が続く箇所あり。
- HTML 5: 静的検査と、最新稿のローカル375/1280px Chromium表示PASSを根拠に5。Blogger公開テーマ未検証。
Narrative rubric: baseline 66/100 vector 6,6,7,8,8,8,6,4,6,7; current 90/100 vector 9,9,9,9,10,9,9,8,9,9. Order: hook,problem,development,scene_timeline,knowledge_state,maki_agency_growth,dialogue_naturalness,dialogue_structure_variety,story_explanation_integration,next_episode_ending.
**Current narrative-category evidence**
- 冒頭の引き 9: 課題カードの会議でまきが影響/証拠/依存の比較軸を作る。
- 問題設定 9: R004/R007未確定。Q01/Q03=9/10。担当案は未承認。 課題カードの会議でまきが影響/証拠/依存の比較軸を作る。
- 展開/解決 9: 課題カードの会議でまきが影響/証拠/依存の比較軸を作る。 事実と承認/実装を越える解決をしない。
- 場面/時系列 9: 当話で得た情報だけを使う。R004/R007未確定。Q01/Q03=9/10。担当案は未承認。
- 知識状態 10: R004/R007未確定。Q01/Q03=9/10。担当案は未承認。 人物同一性を早期確定しない。
- まきの主体性 9: まき自身が手を止める/整理する/提案する。課題カードの会議でまきが影響/証拠/依存の比較軸を作る。
- 会話自然さ 9: 決められる範囲と次の作業に焦点。
- 会話構造多様性 8: 決められる範囲と次の作業に焦点。 構成は大半が交互Q&Aのため満点にしない。
- 物語/解説の融合 9: ガバナンス導入、課題、教育/定着を当話の場面と実例へつなぐ。
- 次話接続 9: 次話でbirth_date/world_idの現行データ流を追う。
Archived V2 evidence summary: tech:課題管理/証拠/承認経路/教育を説明（原典未照合）; coverage:導入から定着; clarity:台帳/ロードマップ表; story:未解決課題の会議; timeline:R004/R007を043–044の証拠開示へ保留; character:即時解決から次行動へ成長; dialogue:第2稿で未解決でも調査担当/時期が進捗と明確化; integration:会議の判断が学習; data:Q01/Q03とも9/10、raw保持; questions:3問・全解説; japanese:第1稿画像案を具体化; html:現稿はChromium 375/1280pxで横溢れ・caption/header/alt/wrapper欠落なし、静的構造/レスポンシブ確認済み。Blogger公開テーマは未検証として別途留保（5点はローカル検証に基づく）。
Residual: 会議の成果を判断条件/調査案に限定。次話接続が明確。

## Blocking review

- Major narration/dialogue contradiction: none observed.
- Knowledge-state or identity-time contradiction: none observed. R001/R003 remain unresolved through episode 012.
- Shared-case checks: raw count 10; world grouping 5/3/1/1 with one unregistered MATRIX-99; D001 v1 candidate and D002 hold; ROI values marked as assumptions; R004 remains unknown; R006 comparison does not update raw; Q01=9/10, Q02=8/9, Q03=9/10; SIM-A A→ACTIVE remains source-scoped. Dataset validator passed.
- Quiz checks: unchanged V2 blocks and no key/explanation mismatch among 36 prompts.
- Limits: canonical DMBOK alignment and live Blogger public-page rendering remain unverified.
- Current residual: episode 002 leaves requester feedback pending and uses an explanatory Q&A cadence, but the second-edit dialogue now asks only about row-versus-person grain and adds purpose limits rather than repeating the former count breakdown. Episode 009 makes the indicator/approval handoff concrete, although the final navigator line echoes Maki’s stated next step.

## Second-edit findings for 002 and 009

- **002:** The revised full conversation asks whether a “record” means a row or a person, then sets a purpose-specific heading and says that a person count needs its own definition and evidence. It no longer restates the scene’s count breakdown; the dialogue advances to safe use and next-step role identification. The requester’s reply is still pending, which matches the scene’s blank measurement unit/time. Updated article score 90 (dialogue 9); narrative score 81 (development 8, dialogue naturalness 8, structure 7). Residual: the scene and conversation still use an explanatory alternating Q&A format.
- **009:** The revised dialogue no longer re-summarizes the meeting conflict. Maki separates the existing completeness rule from a purpose-specific analysis measure, clarifies denominator/context, confirms the OWNER approval path, and presents an unapproved proposal. This is consistent with the access table and Q01=9/10. Updated article score 90 (dialogue 9); narrative score 87 (development 9, agency 9, naturalness 9, structure 8). Residual: no OWNER response occurs on-page, and the last navigator line repeats Maki’s announced next step.
- In both episodes, article titles/permalinks and technical sections are retained. No new quiz, data, timeline, approval, or implementation conflict was found. Scores remain below 95; they reflect editorial judgment, not reader-test results or canonical DMBOK line-by-line validation.
