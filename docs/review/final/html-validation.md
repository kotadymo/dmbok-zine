# HTMLと表示検証

## 構造検証

最終修正後に python scripts/validate_articles.py を実行し、終了コード0でPASS。70記事・307問、通常記事文字数3509〜5870、第069話61258文字を確認した。記事構造、問題数、画像alt、表のcaption/header、コード横幅、会話終端、CSS適用範囲に検証失敗はない。

## Chromium表示

python scripts/validate_rendering.py --output docs/review/final/rendering-results-final.csv を実行した。各記事を375pxと1280pxで描画し、140/140 PASS、失敗0。document/bodyの横幅、記事ラッパー、画像altを確認した。

検査を再現しやすくするため、外部画像は1pxのプレースホルダーに置き換えている。これはローカルHTMLと共通CSSの幅検査であり、Blogger公開テーマ、実画像配信、公開URLの表示を確認したものではない。個々の見た目の完全なデザイン評価や人間読者の使いやすさも証明しない。
