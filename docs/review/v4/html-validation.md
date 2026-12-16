# HTML・表示検証

HTMLは既存のvalidate_articles.pyに加え、Chromiumで70話すべてを375pxと1280pxに設定してインライン表示した。結果は140/140 PASS。document/bodyの横幅が画面幅を超えたページ、記事ラッパー欠落、alt属性のない画像はなかった。会話CSSはblog/css/blogger-dialogue.cssを適用した。外部画像はレイアウト判定の再現性を保つためプレースホルダーに置換し、025、037、041、046、068、070の両幅でフルページ画像を保存して確認した。

この検証はローカルのHTMLとCSSの表示検査で、Bloggerへの投稿、Bloggerテーマ、公開ページ、実画像配信の確認ではない。`rendering-results.csv`に140行の結果を記録した。
