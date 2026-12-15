# Dによる第2改稿後の独立再校閲・再採点：024–033

対象はCが第2改稿した024、027、028、029、031、032、033話。各話のHTML全文を読み、`docs/case-baseline.md`、`data/README.md`、該当ケースCSVと照合した。両ルーブリックは既存と同じ配点・カテゴリ順を使う。点数は編集上の再評価で、読者テストではない。カテゴリごとの点と短い根拠はCSVのJSON列に格納した。

## 結果

| 話 | 記事/100 | 脚本/100 | 第2改稿で改善した点 | 残る理由 |
|---:|---:|---:|---|---|
| 024 | 86 | 81 | 運用/分析の意見対立、担当別の負荷・保守条件依頼。 | 未測定試験の結果なし。専門語と交互問答が残る。 |
| 027 | 89 | 84 | 「成功」表示と業務期待を分け、実行履歴・待ち時間を試験条件へ。 | 仮定例で実際のDBMS動作は示さない。交互問答は継続。 |
| 028 | 90 | 84 | 全面停止/無問題の二択から、証拠保全・照会・責任者判断へ。 | 事故有無と暫定措置は未確定。問答型が残る。 |
| 029 | 90 | 85 | 集計/個別判断、項目/期間/提供先を申請へ追加する手順が明確。 | 申請は未承認で権限付与なし。誤答肢に極端表現。 |
| 031 | 90 | 85 | ログ原本・調査コピー・照会先・制限判断者を割り当てる。 | 調査/停止の実結果なし。固定交互構造。 |
| 032 | 88 | 84 | 統計と個別案内を別目的として審査し、必要項目/保持/根拠を要求。 | 適法性・利用承認は未判断。実利用結果なし。 |
| 033 | 89 | 84 | 属性を外すだけでは公平性を保証しないと反論し、影響調査を追加。 | 架空の二入力計算のみで影響実測なし。交互問答。 |

## ケース・設問の確認

- 重大なケース矛盾は見つからなかった。024の events.csv は5行、EV001/EV002はR001に属し、数量合計58。記事の粒度説明と実務例が一致する。
- 027の100→120→130/期待150は独立した仮定例として示され、共通データや特定DBMSの実動作と扱われていない。
- 028のL003はOPERATOR/resident_raw/WRITE/ALLOW。access_matrixではwrite=1/approve=0で、記事は変更完了や業務承認を断定しない。
- 029のANALYSTはresident_raw read=0、resident_masked read=1。L001 DENYとL002 ALLOWの記述が権限表と一致する。
- 031のL001/L002/L003の時刻・資源・判定はaudit_log.csvと一致し、操作完了、個人ID、承認を推測しない。
- 032は共通データの生年月日が未確定/欠損を含む点を尊重し、法的適法性・個別案内の承認を保留。
- 033の80点入力と世界B減点20点は架空の比較例と明記。実データの公平性評価や本番適用と誤認させない。
- 7話ともクイズブロックは基準コミット `bcc22b4035d7649dea3ced19abcb0f3f039dd19e` の同ブロックと文字列一致。3問・3解答detailsがあり、キーは024 BAD、027 CAD、028 BAD、029 CBA、031 BDA、032 BAD、033 BCA。選択肢別解説の正解ラベルもキーと一致する。

## 各話の短い根拠

### 024 — 記事 86/100、脚本 81/100

導入「検索と集計の要件が同じ会議に並ぶ」。会話「結果がそろうまでは選定しません」。会議の対立と追加条件で物語/脚本を上げたが、数値性能は未試験。

記事ベクトル (tech,coverage,clarity,story,timeline,character,dialogue,integration,data,questions,japanese,html): `17,9,8,8,9,4,9,5,5,4,4,4`

脚本ベクトル (hook,problem_interest,development_resolution,scene_timeline,knowledge_state,maki_agency_growth,dialogue_naturalness,dialogue_structure_variety,story_explanation_integration,next_episode_ending): `8,9,8,9,9,9,8,5,8,8`

### 027 — 記事 89/100、脚本 84/100

導入「画面にそれぞれ『成功』と出れば要件を満たす」。会話で読取値・書込順・コミット結果を照合。実務例の数値は技術節に残し、導入から除いた。

記事ベクトル (tech,coverage,clarity,story,timeline,character,dialogue,integration,data,questions,japanese,html): `18,9,9,8,10,4,9,5,5,4,4,4`

脚本ベクトル (hook,problem_interest,development_resolution,scene_timeline,knowledge_state,maki_agency_growth,dialogue_naturalness,dialogue_structure_variety,story_explanation_integration,next_episode_ending): `8,9,8,9,9,9,8,6,9,9`

### 028 — 記事 90/100、脚本 84/100

導入「事故か安全かを急いで決めない」。会話で「原ログを保全」「責任者に決めてもらいます」。L003は許可の記録であり事故の証明でない。

記事ベクトル (tech,coverage,clarity,story,timeline,character,dialogue,integration,data,questions,japanese,html): `18,9,9,9,10,4,9,5,5,4,4,4`

脚本ベクトル (hook,problem_interest,development_resolution,scene_timeline,knowledge_state,maki_agency_growth,dialogue_naturalness,dialogue_structure_variety,story_explanation_integration,next_episode_ending): `8,9,9,9,9,9,8,6,8,9`

### 029 — 記事 90/100、脚本 85/100

導入は「利用目的の欄が空いたまま」。会話で「問いと出力の粒度」「項目ごとの必要性」を申請へ戻す。権限表は申請根拠と切り離した。

記事ベクトル (tech,coverage,clarity,story,timeline,character,dialogue,integration,data,questions,japanese,html): `18,9,9,9,10,4,9,5,5,4,4,4`

脚本ベクトル (hook,problem_interest,development_resolution,scene_timeline,knowledge_state,maki_agency_growth,dialogue_naturalness,dialogue_structure_variety,story_explanation_integration,next_episode_ending): `8,9,9,9,9,9,8,6,9,9`

### 031 — 記事 90/100、脚本 85/100

導入「事実と結論の間に線を引く」。会話で元ログと調査用コピーを分け、主体/処理/承認を照会。誰かのアクセス停止は責任者判断。

記事ベクトル (tech,coverage,clarity,story,timeline,character,dialogue,integration,data,questions,japanese,html): `18,9,9,9,10,4,9,5,5,4,4,4`

脚本ベクトル (hook,problem_interest,development_resolution,scene_timeline,knowledge_state,maki_agency_growth,dialogue_naturalness,dialogue_structure_variety,story_explanation_integration,next_episode_ending): `8,9,9,9,9,9,8,6,9,9`

### 032 — 記事 88/100、脚本 84/100

導入で「統計と個別案内が一つの依頼書に混在」。会話で二成果物と目的を分離。実務例も新利用の承認とは扱わない。

記事ベクトル (tech,coverage,clarity,story,timeline,character,dialogue,integration,data,questions,japanese,html): `17,9,9,9,9,4,9,5,5,4,4,4`

脚本ベクトル (hook,problem_interest,development_resolution,scene_timeline,knowledge_state,maki_agency_growth,dialogue_naturalness,dialogue_structure_variety,story_explanation_integration,next_episode_ending): `8,9,8,9,9,9,8,6,9,9`

### 033 — 記事 89/100、脚本 84/100

導入で世界Bの減点案と記録機会への反論を置く。会話「属性一つを外した後に点差が消えても…別に調べる」。計算から影響評価へ進むが採否は保留。

記事ベクトル (tech,coverage,clarity,story,timeline,character,dialogue,integration,data,questions,japanese,html): `17,9,9,9,10,4,9,5,5,4,4,4`

脚本ベクトル (hook,problem_interest,development_resolution,scene_timeline,knowledge_state,maki_agency_growth,dialogue_naturalness,dialogue_structure_variety,story_explanation_integration,next_episode_ending): `8,9,8,9,9,9,8,6,9,9`


## 残る所見と制約

- 高重要度の技術・データ・正答キーの不整合なし。第2改稿は会議中の確認や担当整理を増やしたが、性能試験、インシデント調査、権限付与、個別利用、影響評価の実結果は追加していない。
- 全話の導入会話はまき/AIの交互発話構造を保つ。質問と説明以外の行為は増えたが、形式の多様性は脚本点の主な上限。
- 低優先の設問所見は残る。024-Q1/Q2、028-Q3、029-Q3、032-Q1、033-Q1/Q3は誤答の一部が極端で、知識なしでも消去できる可能性がある。今回クイズHTMLは不変。
- DAMA-DMBOK正規本文の逐項照合、公式試験との対応、読者理解の実測、Blogger/Chromiumの公開描画は未確認。HTMLは静的構造のみ確認したため4/5。

カテゴリ別の全根拠は同梱CSVの `article_evidence_json` と `story_evidence_json` を参照。