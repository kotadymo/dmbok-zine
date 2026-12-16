# 修正後の最終回帰検証

現行記事の修正を完了してから、既存の検証基準を緩めずに全検証を再実行した。実行環境はLinux、Python 3.12、Chromium/Playwright。

| 検証 | 終了コード | 結果 | 実績 |
|---|---:|---|---|
| python scripts/validate_articles.py | 0 | PASS | 70話、307問。通常話3509〜5870文字、第069話61258文字。構造・問題・alt・表・コード横幅・会話・CSS検査。 |
| python scripts/validate_datasets.py | 0 | PASS | raw、identity、quality、events、change events、documents、lineage。 |
| python scripts/compare_quiz_blocks_v4.py --baseline 84c6b0388679342a58cb1af37c4f850ccbf9cb26 --manifest docs/review/final/quiz-hash-manifest-final.csv | 0 | PASS | 70話、307問、模試解答100、承認差分115、実差分115、不一致0。 |
| python scripts/analyze_dialogue.py（最終CSV出力・v4会話値と比較） | 0 | PASS | 70話、140ブロック、745ターン、完全重複0、近似候補0。 |
| python scripts/audit_dialogue_patterns.py（最終CSV出力・基準84c比較） | 0 | PASS | メタ候補0、報告調末尾候補0、基準との差0。 |
| python scripts/validate_rendering.py --output docs/review/final/rendering-results-final.csv | 0 | PASS | 375px/1280pxで140/140表示、失敗0。 |

ソースとQA資料を含むコミット9b0fa7bfe66c2f9bab85b9a7e2e63c1f26af75b0をpush後、git diff --check 84c6b0388679342a58cb1af37c4f850ccbf9cb26 HEADを実行し終了コード0、指摘0を確認した。git ls-remote origin refs/heads/mainも同じSHAを返し、リモート反映を確認した。

## 差分・改行検査

ステージ後の初回 git diff --cached --check は、9個の生成CSVに残っていたCRLF改行のCRを空白として報告した。CSV内容は変えずにLF改行へ正規化した後、同じコマンドを再実行し、終了コード0・指摘0を確認した。
