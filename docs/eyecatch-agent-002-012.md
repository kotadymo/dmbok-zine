# DMBOK Eyecatch Production Report: Episodes 002–012

- Range: 11 articles, 11 independently generated illustrations.
- Output: `/workspace/work/blog-img/dmbok/images/dmbok-NNN.png`.
- All final files are PNG, 1672×941 (16:9), opaque RGB.
- Each generated base image was opened and visually reviewed, then received legible exact Japanese text overlays. The standard overlay used a dark translucent panel, neon-green outline, white title text, green episode label, and short catch line.
- Character fidelity was checked visually against the Maki/AI reference assets. Maki appears in all eleven images. AI appears where marked below.
- Regenerations: 0. Episodes 002 and 003 received text-overlay corrections only: its badge was changed to the required exact form `【DMBOK】002`; its generated illustration was not regenerated. Episode 003 changed `11知識領域` to the more natural `11の知識領域`; its generated illustration was not regenerated.
- All final PNG SHA-256 values differ; no identical file reuse was found in this range.

| Episode | Source article | Learning theme | Main title | Catch copy | Scene and Maki pose | AI | Output | Generation / visual QA |
|---|---|---|---|---|---|---|---|---|
| 002 | `002-dmbok-data-assets.html` | Data, information, knowledge; data assets; report context | データ・情報・知識 | 「10」だけでは人数はわからない | Data control room; Maki checks a report showing only 10 against a resident ledger and world-ID list, pointing at an unmatched ID. | Yes, secondary at right | `dmbok-002.png` | One independent generation; passed after exact episode-badge text correction. |
| 003 | `003-dmbok-knowledge-areas.html` | 11 knowledge areas and PDCO activity classification | 11の知識領域 / PDCOで活動を整理 | R007の相談先は一つじゃない | Maki presents evidence cards beside eleven connected nodes and three activity streams; analytical expression. | Yes, small | `dmbok-003.png` | One independent generation; passed. |
| 004 | `004-dmbok-lifecycle.html` | Lifecycle, retention, hold, disposal approval | データライフサイクル / 保存・保留・廃棄 | 期限切れでも即削除はしない | Archive with versioned records; Maki raises a stop hand while comparing an expired candidate and a protected hold record. | No | `dmbok-004.png` | One independent generation; passed. |
| 005 | `005-dmbok-strategy.html` | Strategy, value, costs, risks; assumptions versus observed results | データ戦略と価値 / 費用・価値・リスク | 試算は実績と分けて伝える | Budget-review display with benefit/cost-risk balance and a dotted forecast beside a measured trend; Maki weighs the assumptions thoughtfully. | No | `dmbok-005.png` | One independent generation; passed. |
| 006 | `006-dmbok-governance.html` | Governance purpose, decision accountability, evidence | データガバナンス / 責任と判断の仕組み | 正しい値を決める人は誰？ | Maki points to a blank birth-date field and separates fact, impact hypothesis, and evidence cards without inventing a value. | Yes, small at left | `dmbok-006.png` | One independent generation; passed. |
| 007 | `007-dmbok-roles.html` | Owner, steward, custodian responsibilities | データの役割分担 / 三つの役割 | 操作できても正解は決められない | Maki distinguishes an authority seal, quality clipboard, and technical server key; careful explanatory pose. | No | `dmbok-007.png` | One independent generation; passed. |
| 008 | `008-dmbok-policies.html` | Policy, standard, procedure, exception; preserving source data | データの管理ルール / 方針・標準・手順 | 原本を書き換える前に確認！ | Close-up review of raw name spacing versus a comparison preview; Maki holds a hand up before saving while the source is locked. | No | `dmbok-008.png` | One independent generation; passed. |
| 009 | `009-dmbok-decision-rights.html` | Decision rights, council, exception approval | 誰が変更を決める？ / 意思決定権と承認経路 | 使いやすさと品質は別指標 | Medium-wide side view at a round meeting table; Maki separates the official quality rule and analysis-use metric while a proposed change remains locked. | No | `dmbok-009.png` | One independent generation; passed. |
| 010 | `010-dmbok-operating-model.html` | Centralized, decentralized, federated operating models | 三つの運営モデル / 集中・分散・連邦 | 共通化と中央集権は別 | Wide city model with a shared backbone and three distinct local districts; Maki mediates with open hands. | Yes, small at lower left | `dmbok-010.png` | One independent generation; passed. |
| 011 | `011-dmbok-governance-kpi.html` | Activity versus outcome measures; KPI design | 活動と成果を測る / KPI・成果指標の設計 | 会議の回数だけで判断しない | Analytics observatory compares meeting activity icons with a quality gauge and separate target; Maki points out the distinction. | No | `dmbok-011.png` | One independent generation; passed. |
| 012 | `012-dmbok-governance-case.html` | Governance adoption, issue management, prioritization, next actions | ガバナンス導入ケース / 課題管理と定着 | 優先順位は証拠を見て決める | Wide council-table scene; Maki facilitates issue cards for a missing field, unmatched reference, and transformation rule, with open evidence/decision lanes. | Yes, small projection at left | `dmbok-012.png` | One independent generation; passed. |

## File verification

All eleven target files were opened as valid PNG images at 1672×941 pixels. SHA-256 hashes were computed and are distinct. The common overlay tool crop-fits generated bases to the target dimensions without stretching.

## 形式変換追記（最終保存版）

担当範囲 002–012 の完成画像は、リポジトリ内の `convert_to_webp.py` を使い品質90でWebPへ変換し、変換後にPNGを削除した。最終保存先は `blog-img/dmbok/images/dmbok-NNN.webp`。この記録中の生成時PNG、サイズ検査、SHA-256値は変換前の制作ログであり、現在の最終ファイル形式はWebP。
