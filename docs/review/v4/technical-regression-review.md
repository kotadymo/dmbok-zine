# 技術品質・回帰レビュー

## 実施した検証

- scripts/validate_articles.py — PASS。全70話、307問、構造、文字数、画像alt、表、コード、会話終端を確認。
- scripts/validate_datasets.py — PASS。raw、identity、quality、events、change events、documents、lineageを確認。
- scripts/compare_quiz_blocks_v4.py --baseline 2895ca44f11ebe50575810c9dfb76012a9965276 — PASS。307問、模試100解答、変更差分はQ077の2コンポーネントだけ。変更前後SHA-256を照合。
- scripts/analyze_dialogue.py — 70話・140会話ブロック・745ターン。完全一致する重複台詞0、類似度閾値0.82の候補0。
- scripts/audit_dialogue_patterns.py — 開始時にメタ候補21件・報告調末尾候補17件、最終稿は各0件。
- scripts/validate_rendering.py — 全70話をChromiumで375px・1280pxに描画、140/140 PASS。幅はみ出し、記事ラッパー欠落、画像alt欠落なし。描画用CSSは共通CSSを埋め込み、外部画像だけ1pxプレースホルダーに置換。
- git diff --check — 最終コミット前に再実行。

各範囲担当者は共有データと既知の値、タイムライン、解答を本文と照合した。独立再校閲では重大・高重要度の計算、データ、解答キー、時系列の矛盾は報告されていない。DMBOK2正規本文との逐項照合は別途未実施。
