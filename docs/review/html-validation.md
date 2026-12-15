# HTML・CSS・公開形式レビュー

## 静的検査と修正

- 70記事すべてに `dmbok-series-article` ラッパー、画像alt、表caption・`th`見出し、まとめ見出し、練習問題を確認した。
- 共通CSSが存在しない `.qc-series-article` を対象にしていたため、`.dmbok-series-article` に修正した。
- `scripts/validate_articles.py` はファイル数、本文字数、307問、回答キーと正解表示、選択肢説明、alt、表caption/`th`、横スクロール指定のない`pre`、末尾見出し、CSSスコープを検査する。
- ローカルChromiumでUTF-8本文と共通CSSを読み込み、375pxと1280pxで70記事を最終稿描画した。第060話のSQLブロックに`overflow-x:auto`を追加。最終確認は140回の描画で横はみ出し・記事ラッパー異常が0件。表caption/`th`・alt・記事構造も静的検査でPASS。
- 馬木まきと支援AIのアイコンURLはHTTP HEADでどちらも200、`image/png`を返すことを確認した。

## 未確認事項

Bloggerの実投稿ページ、BloggerテーマのCSS、公開後canonical/permalink、SEO説明の反映、外部画像のブラウザー読み込み、アイキャッチ70枚、SVGの画素単位の文字切れ・重なりは未確認。ローカルChromium描画はBlogger実機と同じ表示を保証しない。
