# 初回回帰検証結果

## 実行環境と開始状態

Linux実行環境、Python 3.12、作業ディレクトリ work/dmbok-zine。開始前に git fetch origin main を実行し、HEAD と origin/main がともに f218f9f3fc734acee8e7b04a4746b27ec1496188 で、作業ツリーが clean であることを確認した。

## 結果

| コマンド | 終了コード | 結果 | 内容 |
|---|---:|---|---|
| python scripts/validate_articles.py | 0 | PASS | 70話、307問。通常話の文字数3509〜5870、第069話61243。構造、問題、alt、表、コードオーバーフロー、会話終端、CSS範囲を確認。 |
| python scripts/validate_datasets.py | 0 | PASS | raw、identity、quality、events、change events、documents、lineage。 |
| python scripts/compare_quiz_blocks_v4.py --baseline 84c6b0388679342a58cb1af37c4f850ccbf9cb26 --manifest docs/review/v4/addendum-quiz-hash-manifest.csv | 0 | PASS | 70話、307問、模試解答100、承認済み106構成要素と実差分106、失敗0。最終校閲中の追加修正前の結果。 |
| python scripts/analyze_dialogue.py --output docs/review/final/dialogue-metrics.csv --baseline docs/review/v4/dialogue-metrics-v4.csv | 0 | PASS | 70話、140会話ブロック、745ターン。完全一致0、類似度0.82以上候補0。v4比ターン・ブロック数の増減なし。 |
| python scripts/audit_dialogue_patterns.py --baseline 84c6b0388679342a58cb1af37c4f850ccbf9cb26 --output docs/review/final/dialogue-pattern-candidates.csv --baseline-output docs/review/final/dialogue-pattern-candidates-baseline.csv | 1 | FAIL（出力パス処理のみ） | 現行・基準時とも候補0を表示した後、相対Pathに対するrelative_to(ROOT)で例外。 |
| python scripts/audit_dialogue_patterns.py --baseline 84c6b0388679342a58cb1af37c4f850ccbf9cb26 --output /workspace/work/dmbok-zine/docs/review/final/dialogue-pattern-candidates.csv --baseline-output /workspace/work/dmbok-zine/docs/review/final/dialogue-pattern-candidates-baseline.csv | 0 | PASS（再実行） | 現行・基準時ともメタ候補0、報告調末尾候補0、差分0。 |
| python scripts/validate_rendering.py --output docs/review/final/rendering-results.csv | 0 | PASS | Chromiumで70話を375px・1280pxに表示、140/140。 |
| git diff --check 84c6b0388679342a58cb1af37c4f850ccbf9cb26 HEAD | 0 | PASS | 初回のコミット差分に空白エラーなし。 |

## 初回に発生した実行エラー

会話監査の初回だけ、--output と --baseline-output に相対パスを渡して終了コード1となった。スクリプトが最後に Path.relative_to(ROOT) を使うのに対し、渡した相対Pathが絶対ROOTの子と判定されなかったための出力パス処理エラーである。監査結果自体は現行70話・基準70話とも0候補だった。出力を絶対パスに変更して再実行し、終了コード0、同じ0候補、CSV作成を確認した。原稿・判定基準の不備ではない。

修正内容: スクリプトは変更していない。出力指定のみを絶対パスにした。
