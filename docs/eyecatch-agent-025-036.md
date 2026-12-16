# DMBOK eye-catch production report: 025–036

All 12 assigned articles were read before image generation. Each illustration was generated independently with the image generation tool, then paired with a precise Japanese text overlay. The final PNGs were opened and visually checked. No image was regenerated; 035 received a layout adjustment so the panel would not obscure Maki's face.

| Episode | Source article | Learning theme | Main title | Catchphrase | Scene and Maki's pose | AI | Image | Generation / visual QA | Regens | GitHub |
|---:|---|---|---|---|---|---|---|---|---:|---|
| 025 | `025-dmbok-operations.html` | Availability, performance, monitoring, incident response | 可用性と性能／運用監視・障害対応 | 返事があるのに、待たされる？ | Maki pauses before restarting and compares a slow response with service availability, CPU, and lock-wait indicators. | Yes | `dmbok-025.png` | Generated / PASS | 0 | Pending parent push |
| 026 | `026-dmbok-recovery.html` | Backup, restore, recovery, RPO and RTO | バックアップと復旧／RPOとRTO | データはどこまで戻せる？ | Maki draws separate timelines for recoverable data and service resumption in a recovery drill. | Yes | `dmbok-026.png` | Generated / PASS | 0 | Pending parent push |
| 027 | `027-dmbok-transactions.html` | Transactions, ACID, isolation, concurrent updates | トランザクションとACID／更新喪失を防ぐ | 「成功」でも、結果は同じ？ | Maki points out two concurrent updates that both report success while one update overwrites the other. | Yes | `dmbok-027.png` | Generated / PASS | 0 | Pending parent push |
| 028 | `028-dmbok-security.html` | Confidentiality, integrity, availability and security risk | データセキュリティ／三つの基本特性 | 許可記録だけで決めつけない | Maki preserves an audit record and weighs a three-part CIA shield while keeping the service running. | Yes | `dmbok-028.png` | Generated / PASS | 0 | Pending parent push |
| 029 | `029-dmbok-access-control.html` | Authentication, authorization, RBAC, ABAC, least privilege | アクセス制御／認証と認可 | ログインできても、全部は見せない | Maki reviews a data-access request and distinguishes authenticated identity from a limited authorization matrix. | Yes | `dmbok-029.png` | Generated / PASS | 0 | Pending parent push |
| 030 | `030-dmbok-protection.html` | Encryption, masking, pseudonymization, anonymization | 機密データの保護／暗号化・マスキング | 分析に必要な分だけ渡す | Maki compares protected raw personal data with a minimized age-band aggregate and checks re-identification risk. | Yes | `dmbok-030.png` | Generated / PASS | 0 | Pending parent push |
| 031 | `031-dmbok-audit.html` | Audit logs, evidence preservation, investigation | 監査ログと証跡／事実と推測を分ける | ログだけで侵入は断定できない | Maki compares original logs with an access-rights matrix and leaves unverified conclusions open. | Yes | `dmbok-031.png` | Generated / PASS | 0 | Pending parent push |
| 032 | `032-dmbok-privacy.html` | Privacy, purpose limitation, minimization, retention | プライバシーと目的限定／最小化・保持 | 取得済みでも、自由には使えない | Maki separates an aggregate-analysis request from individual outreach and leaves purpose and retention fields pending. | Yes | `dmbok-032.png` | Generated / PASS | 0 | Pending parent push |
| 033 | `033-dmbok-ethics.html` | Ethics, fairness, bias, accountability | データ倫理と公平性／バイアス・説明責任 | 計算できても、採用は保留 | Maki pauses a proposed rule that penalizes a world with fewer records and calls for impact evidence. | Yes | `dmbok-033.png` | Generated / PASS | 0 | Pending parent push |
| 034 | `034-dmbok-integration.html` | Data integration and syntactic/semantic interoperability | データ統合・相互運用性／形式と意味をそろえる | 同じコードでも、意味は別かも | Maki maps one source-specific status code while retaining the raw value and separating an unresolved world reference. | Yes | `dmbok-034.png` | Generated / PASS | 0 | Pending parent push |
| 035 | `035-dmbok-etl-elt.html` | ETL/ELT, transformation, quarantine, reconciliation | ETL・ELT／変換・隔離・件数照合 | 例外は消さず、理由を残す | Maki diverts one unmatched record into an exception capsule while valid records continue; panel shifted right to protect her face. | Yes | `dmbok-035.png` | Generated / PASS after panel adjustment | 0 | Pending parent push |
| 036 | `036-dmbok-streaming.html` | Streaming, API, CDC, idempotency, event order | ストリーミング連携／重複と順序逆転を防ぐ | 到着順だけで適用しない | Maki compares parallel arrival and sequence tracks, rejecting a duplicate and an older change from overwriting the latest state. | Yes | `dmbok-036.png` | Generated / PASS | 0 | Pending parent push |

## File verification

- All 12 files are valid, non-transparent RGB PNGs at 1672 × 941 (16:9).
- SHA-256 values are unique across all 12 outputs; no duplicate image was found.
- Each final image was rendered for visual review. Maki is present in every image, and the support AI remains secondary.
- Independent generation output files are in `/workspace/generated_images/` and remain untouched.
- Git commit and push are intentionally left to the parent agent.

| Episode | SHA-256 |
|---:|---|
| 025 | `03c80ecdcbd3daa2197064d0858af476ba7ec4729f8be36287df9c29212a7503` |
| 026 | `a57f3cb73ee11a0594e714de84f9ab96bcea7911d8a2f066a897f8f9471ab66a` |
| 027 | `5b08dffb8e41cc1cf1a8b7659885010c6439c10a6f4cc3b7bf395eff855f508c` |
| 028 | `3eaae557b2fad6599d17b0714dda8cd8347fbf4242978adc63870f4e55b84463` |
| 029 | `56e0b34869788e794650e2a688ffc79d9ed46c7856372de991e63d23fc601fe3` |
| 030 | `49b6f0f30a9faf2897ce272af577cd2ebb1c401abc4e8aa40213af453293acd3` |
| 031 | `ebff421943b4b84268dd6a4272bd75939eb91818d032af45f4964c5f5127fd23` |
| 032 | `448390431c58d37fdf0d5a33f8239ff2b8221f01342434a13edb7242a0d975a0` |
| 033 | `a62aadc48e672d3a8d3b3202a0ffd1dcacd8fffc53d40b8ceb2c3a9f3f4e8839` |
| 034 | `bccbe540217e68026a2487de7c9d386b5f5ca6756ac5710e3a8434e86b572398` |
| 035 | `516c543adbbf377656126804b75a9d013d5954f85d54a1dfc4a965db2c0b56b7` |
| 036 | `12bfec3b063526bb0eff38b3d261c9826b03edc6ec8802fc7dd738e6708aa736` |

## 形式変換追記（最終保存版）

担当範囲 025–036 の完成画像は、リポジトリ内の `convert_to_webp.py` を使い品質90でWebPへ変換し、変換後にPNGを削除した。最終保存先は `blog-img/dmbok/images/dmbok-NNN.webp`。この記録中の生成時PNG、サイズ検査、SHA-256値は変換前の制作ログであり、現在の最終ファイル形式はWebP。
