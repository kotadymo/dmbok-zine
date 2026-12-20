# 執筆・表示・校閲ガイドライン v1.1

## 記事形式
Blogger用HTML。原則3,000〜6,000字（目標4,000〜5,000字）、069は100問模試のため例外。導入→物語→会話→専門解説→実務例・図解→理解度チェック→会話形式のまとめ・次回予告。各話単独でも理解できるよう前提を簡潔に補い、専門解説を会話だけで代替しない。

## まとめ・次回予告（全70話必須）
- h2「まとめ・次回予告」を設け、既存シリーズと同じ吹き出し形式で記載する。
- まきが当日の要点を自分の言葉で整理し、支援AIが重要な条件や注意点を補足。まきが次の疑問を投げかけ、AIが次話につなぐ。各話固有の表現を用い、同じ会話テンプレートの機械的な繰り返しを避ける。
- 箇条書きだけのまとめ、地の文だけの次回予告は不可。本文にない新しい技術内容をまとめで唐突に追加しない。
- 069は模試後の振り返り・次話への導線。070は「まとめ・これからの学び」とし、今後の実務・学習を会話で締める。

## 表示
先頭コメントに記事番号、【DMBOK】タイトル、ファイル名、拡張子なしパーマリンク、検索説明文、共通・固有ラベル、ステータス、画像案、画像登録状況。最初のh2直前にアイキャッチ（登録確認後のみ）。会話は dialogue、dialogue-line--maki、dialogue-line--ai、dialogue-avatar、dialogue-bubble、dialogue-message を使う。画像alt、話者名、表caption・th、図の説明、スマホ時の表スクロールを確認。固定目次の記事タイトルにGitHubや仮のBloggerリンクを設定しない。

## キャラクター画像・会話仕様（登録済み）
- 馬木まき：`https://raw.githubusercontent.com/kotadymo/blog-img/main/dmbok/icon/icon-maki.webp`（右向き、左側配置、alt="馬木まきのアイコン"）。
- データ管理支援AI：`https://raw.githubusercontent.com/kotadymo/blog-img/main/dmbok/icon/icon-ai.webp`（左向き、右側配置、alt="データ管理支援AIのアイコン"）。表示名は「支援ナビゲーター」に統一する。
- PNGのまま直接URLを使用し、画像の複製やbase64埋め込みはしない。既存シリーズの共通吹き出しCSSと同じクラス構造で、全70話の会話・末尾会話に使用する。
- アイキャッチでもまきの白い前髪・編み込み・頭上の普通の黒いサングラス、AIの金属オールバック・着用サングラス・機械装甲を維持する。両者の基準画像を参照し、別キャラクター化を避ける。
- HTML例（001試作で既存CSSとの互換性を確認する）：

```html
<div class="dialogue" role="group" aria-label="馬木まきと支援ナビゲーターの会話">
  <div class="dialogue-line dialogue-line--maki">
    <img class="dialogue-avatar" src="https://raw.githubusercontent.com/kotadymo/blog-img/main/dmbok/icon/icon-maki.webp" alt="馬木まきのアイコン" loading="lazy" decoding="async" />
    <div class="dialogue-bubble"><p class="dialogue-message"><strong>馬木まき：</strong>データをどう管理すればいいんですか？</p></div>
  </div>
  <div class="dialogue-line dialogue-line--ai">
    <img class="dialogue-avatar" src="https://raw.githubusercontent.com/kotadymo/blog-img/main/dmbok/icon/icon-ai.webp" alt="データ管理支援AIのアイコン" loading="lazy" decoding="async" />
    <div class="dialogue-bubble"><p class="dialogue-message"><strong>支援ナビゲーター：</strong>まず、何のために使うデータなのかを考えよう。</p></div>
  </div>
</div>
```

## 正確性・問題品質
DMBOK2 Revised Editionを正規資料から確認し、英語の専門用語を初出併記。公式範囲と現代的発展を区別する。SQL/Pythonは実行して入出力を検証し、図は本文とデータの整合を確認。データ倫理・プライバシーに配慮し、架空のデータを使う。公式問題を転載しない。通常3問、069は英語100問・日本語で全選択肢解説。正解位置の偏り、曖昧な条件、非現実的な誤答を監査。

## 校閲・公開ゲート
各話を執筆→独立技術校閲→修正→再確認。全話横断で重複、用語、ケースの時系列、文字数、学習範囲、図表・コード、HTMLを検査。権利・表示・公式範囲の未確認事項を記録し、公開承認とGitHub反映を区別する。映画から着想を得た非公式独立教材と明示する。
