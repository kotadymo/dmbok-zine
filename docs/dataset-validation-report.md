# 共通データ検算記録

2026-12-15。参照コミット f91d81234d1df7958adffe08a867b06fef55f7d6。GitHubのCSV8種とexpected_results.jsonを取得し、Python検証スクリプトの主要条件を独立したJavaScript処理で再計算。23比較が一致。Pythonスクリプト自体の実行は未実施。

- 原データ10件、記録ID一意、ID対応の網羅10件。
- 候補2組、確認済み同一1組・別人1組、暫定単独3件、人物ID9件。証拠IDと人物IDの対応一致。
- Q01 9/10、Q02 8/9、Q03〜Q07 9/10。
- イベント5件（ID一意）、数量58、人物3件。
- R006の最新sequence=2・INACTIVE。D001:1のみ廃棄候補。birth_date下流3項目。
- 第001話用のデータ抜粋は原データの先頭5件と一致。原データは変更なし。

この検算は教材用データの期待値の一致確認であり、全ての制約や原典の正確性を保証するものではない。当時はPython実行が未完了だったが、下記の第2稿校閲で実行した。

## 2026-12-15 第2稿校閲での再実行

上記の過去記録にある「Pythonスクリプト未実施」を解消するため、作業開始SHA `6c928f47dae90413dfd6db21f567c84304b97ff2` の `python scripts/validate_datasets.py` を実行した。

```text
PASS: raw, identity, quality, events, change events, documents, lineage
```

この結果は同スクリプトが実装している各期待値との一致を示す。住所履歴の時点結合、日別・人物別の集計、CSV列構造や全外部キーの包括的な検証は、別途のレビュー結果を `docs/review/data-validation.md` に記録する。raw、期待値ファイルは変更していない。
