# 第3稿 技術・教材品質の回帰レビュー

本文改稿前の基準値は第2稿の品質資料、共通ケース正本、期待結果に基づく。第3稿では物語・会話を中心に改稿し、技術説明・表・演習データ・設問は維持した。下表は最終HTMLと検証結果に基づく。

| 項目 | 第2稿基準 | 第3稿確認 | 結果・証拠 |
|---|---|---|---|
| 11知識領域・14出題分野 | `docs/syllabus-mapping.md` | PASS | 既存の範囲・14分野配分を維持。記事コメントと導入で扱うテーマも維持。 |
| 独自の71学習単位 | syllabus mapping / 70話レビュー | PASS（教材内対応維持） | 対応表は変更なし。第2稿の深度監査は71/71が4/4。第3稿で新たに正規書籍の逐項照合はしていない。 |
| 共通データと期待値 | `python scripts/validate_datasets.py` | PASS | raw、identity、quality、events、change events、documents、lineageを検証。 |
| 全307問・正答・全選択肢解説 | `validate_articles.py` とクイズ比較 | PASS | 全70話、307問。通常話の問題HTMLと069の100問・100解答/説明ブロックは基準版とバイト一致。 |
| 第069話の配分と正答キー | 配分表、難易度表、全文独立レビュー | PASS | 14分野の100問、A–D各25問、難易度30/40/30を既存確認結果と照合。 |
| 原本、仮説、確認済み証拠の区別 | case baseline / reviewer reports | PASS | 6確認済み・3暫定、R006 rawと後続sequence 2、候補と承認、本番運用と教材検算を分けた。 |
| SQL/Python等の実行主張 | 該当話のコード/例・独立レビュー | PASS（実行の限定明記） | SQL、製品ロード、復旧、AI評価、運用効果を実行済みと主張しない。035はCSV机上検算と実ETLログを明確に区別。 |

## 実行した回帰検証

- `python scripts/validate_articles.py` — PASS: 70記事、307問。記事在庫、文字数、設問構造、難易度区分、alt、表、コード横幅、会話末尾、CSSスコープを確認。
- `python scripts/validate_datasets.py` — PASS: raw、identity、quality、events、change events、documents、lineage。
- `python scripts/compare_quiz_blocks.py` — PASS: 09ceb2eとの比較で70話のクイズHTMLが一致。307問・069解答/解説100件。
- `git diff --check` — PASS。
- Chromiumローカル表示 — 375pxと1280pxで70話を描画、140/140 PASS。

DMBOK正規書籍との逐項照合、本番システムでのETL/SQL/復旧、Bloggerテーマ実機表示は未実施であり、完了と主張しない。
