# 第053話 再確認メモ

## R006の状態・時刻

改稿後の地の文、会話、実務表を `data/residents_raw.csv`、`data/status_codes.csv`、`data/change_events.csv` と照合した。

- `residents_raw.csv` のR006はsource_system=`SIM-A`、raw `status=A`、`updated_at=2026-12-01T09:00:00Z`、`received_at=2026-12-01T09:06:00Z`。
- `status_codes.csv` はSIM-AのAを版1でACTIVEへ対応付ける。改稿の「rawのAはACTIVE」はこの対応表の意味を説明している。
- `change_events.csv` ではR006のsequence=1が10:00 UTCのACTIVE、sequence=2が10:05 UTCのINACTIVE。MSG002/sequence=2の同一行は再送分として重複しているが、最新sequenceの状態値はINACTIVE。
- 改稿は09:00のrawスナップショット、09:06の受取、10:05の後続sequence=2イベントを地の文と表で「別の記録」と明記。会話もrawのAを最新状態と呼ばず、後続イベントを明示している。変換実行時刻が未記録という説明とも矛盾しない。

**判定:** raw snapshotのコード解釈と後続状態イベントの違いは正確で、今回の懸念は解消されている。追加修正は不要。

## クイズ保持

レビュー時ベースライン `09ceb2ed4d21919a63ea6fb66fe8ea3a41849b73` のHTMLと、改稿後の`<h2>理解度チェック</h2>`から`<h2>参考資料</h2>`直前までを比較した。ブロックは完全一致し、両方とも問題1〜3の3問を含む。

## 範囲

この記事の再確認のみ実施。ソースHTML・データ・他ファイルは変更していない。Blogger実表示やDMBOK正規本文の照合は行っていない。
