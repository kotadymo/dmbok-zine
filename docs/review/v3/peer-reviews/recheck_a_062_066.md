# Recheck: episodes 062 and 066

Read the current complete HTML files and compared their quiz blocks with `HEAD`. No source files were edited.

## Episode 062 — visible whitespace in the comparison table

- **Finding addressed.** In `blog/posts/062-dmbok-cleansing.html:48`, the raw `name` value is now rendered inside `<code>` as `␠MEI␠`, followed by the text “（前後に空白）”; the candidate remains `MEI`. The visible symbols distinguish the original value even where HTML normally collapses whitespace. The paired explanation is consistent with the source value and the normalization rule.
- The article still has one `<article>` wrapper, 13 headings, two tables with captions, and two dialogue groups. `git diff --check` reported no whitespace errors.
- The full quiz block from 問題1 through the section before 参考資料 is byte-identical to `HEAD`: three questions, four choices each, keys B/D/A, with all three answer/explanation blocks preserved.

## Episode 066 — technical speaker identity

- **Avatar correction addressed.** The two `技術担当` lines (`blog/posts/066-dmbok-ai-data.html:25,29`) now use an inline generic human silhouette and `alt="技術担当者のアイコン"`, instead of the navigator's AI image and alt text. There is no longer an AI-avatar image on either technical-speaker line.
- **Residual presentation concern.** Both lines still carry `dialogue-line--ai`. In `blog/css/blogger-dialogue.css`, that class reverses the row and gives the bubble the blue AI styling. The image and alt now identify a human, but the layout still visually groups the technical speaker with the navigator. The dialogue container also retains the aria-label “馬木まきと支援ナビゲーターの会話” despite including a technical speaker. Thus the specific avatar/alt error is fixed, while speaker-role presentation is only partially corrected; a neutral/human class and a participant-accurate group label would close the remaining mismatch.
- The article still has one `<article>` wrapper, 13 headings, three tables with captions, one figure, and two dialogue groups. `git diff --check` reported no whitespace errors.
- The full quiz block from 問題1 through the section before 参考資料 is byte-identical to `HEAD`: three questions, four choices each, keys B/D/A, with all three answer/explanation blocks preserved.

## Scope and limitations

This was a source/structure comparison, not a browser render. The visible whitespace marker is present in the HTML source; rendered appearance and the updated inline avatar were not checked in Blogger or a browser. Quiz preservation was checked against repository `HEAD` at the time of review.

## Follow-up check: 066 guest style and group label

The updated 066 now assigns both `技術担当` turns the scoped `dialogue-line--guest` class (`blog/posts/066-dmbok-ai-data.html:25,29`). The class has its own neutral gray bubble and tail styles in `blog/css/blogger-dialogue.css:14-16,40-43,60-63`, and the mobile rule also positions its tail (`:83`). It does not inherit the AI bubble color selector, so the earlier AI-style role conflation is resolved in the stylesheet source. The dialogue group's `aria-label` now includes 馬木まき, 技術担当, and 支援ナビゲーター (`066:24`), resolving the prior group-label omission.

Small related residual: the visible `<h2>` immediately above the group still says only “馬木まきと支援ナビゲーターの会話” (`066:23`), omitting the technical speaker. This is a visible heading mismatch; the requested class and aria correction itself is in place. This check inspected the scoped CSS and HTML source, not a rendered browser/Blogger page. No repository files were changed.

## Final integration follow-up

The visible heading was subsequently changed to “馬木まき・技術担当・支援ナビゲーターの会話,” matching the three-speaker `aria-label`. The final Chromium run rendered all 70 articles at 375px and 1280px (140/140 passed), including article 066. This resolves the heading omission and provides a local rendering check; Blogger publication rendering remains unverified.
