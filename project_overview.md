# プロジェクト基本情報：KY-Boost（仮）

## 【プロジェクト概要】

### プロジェクト名
**KY-Boost（仮）** - 現場を強くする安全教育・防衛アプリ

### 目的
- **AIクイズ生成による安全教育の「自分事化」と危険感受性の向上**
  - 現場写真からAIが危険箇所を自動特定し、即座に4択クイズを生成
  - その場の状況（天候・過去の事故）を考慮した問題作成
- **管理者を守るための「改ざん不能な教育証拠（エビデンス）」の自動生成**
  - 回答ログを秒単位で記録
  - 電子署名・タイムスタンプ・ハッシュ値による改ざん検知
  - PDF形式での教育実施証明書をワンクリック生成
- **事務負担の削減およびオフライン環境での利用対応**
  - オフライン環境でもクイズ回答・ヒヤリハット報告が可能
  - 通信復帰時の自動クラウド同期
  - バックグラウンドでの非同期処理

### ターゲットユーザー
- **現場作業員**: スマホ・タブレットでのクイズ回答、ヒヤリハット報告
- **班長**: 班員の進捗管理、リマインダー送信、班単位のダッシュボード表示
- **現場監督**: セッション管理、承認、レポート出力、全体監視
- **経営層**: レポート閲覧、データ分析

### 主要機能カテゴリ
1. **認証・ログイン機能**: QRコード/PINコードによる簡単ログイン
2. **クイズ生成・回答機能**: AI画像認識による自動クイズ生成、4択回答
3. **オフライン・同期機能**: オフライン対応、自動同期、同期状態可視化
4. **学習記録・履歴機能**: 過去1年間の履歴、正答率推移、再チャレンジ
5. **ゲーミフィケーション機能**: ポイント、ランキング、バッジ、レベル
6. **セッション管理機能**: セッション作成・編集、配信スケジュール、テンプレート再利用
7. **進捗管理・監視機能**: 実施状況表示、アラート、進捗バー
8. **通知・リマインダー機能**: 個別/一括リマインダー送信、送信履歴
9. **レポート・エビデンス生成機能**: PDF生成、電子署名、改ざん検知、CSV/Excel出力
10. **承認管理機能**: 一括承認、電子署名、承認コメント

---

## 【技術スタック】

### バックエンド
- **Language/Framework**: Python (FastAPI / Django) または Node.js
- **Database**: 
  - PostgreSQL (サーバー側・本番環境)
  - SQLite (クライアント側・オフライン用・開発環境)
- **ORM**: PeeWee
- **AI/ML**:
  - 画像認識: OpenAI Vision API / Google Cloud Vision API
  - クイズ生成: GPT-4等のLLM API
- **PDF Generation**: ReportLab / WeasyPrint / PDFKit
- **Authentication**: JWT / OAuth2
- **API**: RESTful API

### フロントエンド / モバイル
- **Web App**: React / Vue.js
- **Native App**: React Native / Flutter（検討）
- **Offline Support**: Service Worker (PWA) または ローカルDB（SQLite）

### インフラ・その他
- **Storage**: AWS S3等（現場写真などの保存）
- **Security**: TLS/SSL通信、データ暗号化
- **文字コード**: UTF-8

---

## 【ディレクトリ構造】

※「ルーティング一覧」および「エンティティ一覧」の内容に基づき、一般的な構成として推測・構築したもの

```
ky_boost_project/
├── app/
│   ├── main.py                 # アプリケーションエントリーポイント
│   ├── config.py               # 設定ファイル（Configテーブル対応）
│   ├── core/                   # コア機能
│   │   ├── security.py         # 認証・セキュリティ（JWT/OAuth2）
│   │   ├── offline_sync.py     # オフライン同期ロジック
│   │   └── middleware.py       # ミドルウェア（auth, rbac, data_scope, offline_check）
│   ├── models/                 # データベースモデル定義（PeeWee）
│   │   ├── __init__.py
│   │   ├── base.py             # BaseModel定義
│   │   ├── users.py            # User, Role, Team, Site
│   │   ├── contents.py        # QuizTemplate, QuestionTemplate, GeneratedQuiz, Question
│   │   ├── sessions.py         # QuizSession, SessionProgress, SessionTemplate
│   │   ├── gamification.py    # PointRule, LevelMaster, BadgeMaster, UserBadge, RankingSnapshot
│   │   ├── transaction.py      # Answer, LearningHistory, OfflineAnswer, SyncJob
│   │   ├── notification.py    # Notification, ReminderSendHistory, NotificationTemplate, ReminderTemplate
│   │   ├── report.py          # Report, Approval, ReportLayout, ApprovalStatusMaster
│   │   ├── log.py             # AuditLog, AccessLog, LoginSession
│   │   ├── master.py          # HazardCategory, RankingScopeMaster, LegalRegulationMaster
│   │   └── incident.py        # NearMissReport, IncidentReport, Photo
│   ├── schemas/                # APIスキーマ定義 (Pydantic等)
│   │   ├── auth.py
│   │   ├── quiz.py
│   │   ├── session.py
│   │   └── report.py
│   ├── routers/                # ルーティング定義
│   │   ├── __init__.py
│   │   ├── public.py          # 公開ページ（認証不要）
│   │   │                       # - /, /login/qr, /login/pin, /terms, /privacy
│   │   ├── auth.py            # 認証関連
│   │   │                       # - /home, /logout
│   │   ├── worker.py          # 現場作業員向け
│   │   │                       # - /quiz/*, /history/*, /points, /ranking, /notifications, /sync/*
│   │   ├── leader.py          # 班長向け
│   │   │                       # - /leader/dashboard, /leader/reminder/*
│   │   └── supervisor.py     # 現場監督向け
│   │                           # - /supervisor/sessions/*, /supervisor/approvals/*, /supervisor/reports/*
│   ├── services/               # ビジネスロジック
│   │   ├── ai_service.py      # AI画像認識・クイズ生成
│   │   ├── pdf_service.py     # エビデンスPDF生成
│   │   ├── notification.py   # リマインダー・通知処理
│   │   ├── sync_service.py   # オフライン同期処理
│   │   └── gamification.py   # ポイント・バッジ・ランキング計算
│   ├── utils/                  # ユーティリティ
│   │   ├── validators.py      # バリデーション関数
│   │   └── helpers.py         # ヘルパー関数
│   └── templates/              # レポート用テンプレート等
│       └── pdf/
├── migrations/                 # DBマイグレーションファイル
├── seeds/                      # シーダーデータ
│   ├── master_data.py         # マスタデータ
│   └── test_data.py           # テストデータ
├── tests/                      # テストコード
│   ├── unit/
│   ├── integration/
│   └── e2e/
├── docs/                       # ドキュメント
│   ├── database_design.md
│   ├── er_diagram.md
│   ├── relationships.md
│   └── api_documentation.md
├── requirements.txt           # 依存パッケージ
├── .env.example               # 環境変数テンプレート
├── .gitignore
└── static/                     # 静的ファイル
    ├── images/                # バッジアイコン等
    └── uploads/               # 現場写真アップロード先
```

---

## 【データベース設計概要】

### テーブル分類
- **マスタテーブル（11テーブル）**: User, Role, Team, Site, QuizTemplate, QuestionTemplate, HazardCategory, BadgeMaster, RankingScopeMaster, NotificationTemplate, ReminderTemplate, ReportLayout, ApprovalStatusMaster, Config, LegalRegulationMaster
- **トランザクションテーブル（25テーブル）**: QuizSession, GeneratedQuiz, Question, Answer, LearningHistory, SessionProgress, Photo, OfflineAnswer, SyncJob, Alert, Notification, ReminderSendHistory, UserBadge, RankingSnapshot, Approval, Report, NearMissReport, IncidentReport, LoginSession, AuditLog, AccessLog
- **中間テーブル（4テーブル）**: QuizTemplateQuestion, SessionTemplateQuiz, QuestionTemplateHazard, QuestionHazard

### 主要リレーションシップ
- **1対1**: User ↔ UserLevelStatus
- **1対多**: 
  - Role → User
  - Team → User
  - Site → User
  - QuizSession → GeneratedQuiz
  - GeneratedQuiz → Question
  - Question → Answer
- **多対多**: 
  - QuizTemplate ↔ QuestionTemplate（中間テーブル: QuizTemplateQuestion）
  - SessionTemplate ↔ QuizTemplate（中間テーブル: SessionTemplateQuiz）
  - QuestionTemplate ↔ HazardCategory（中間テーブル: QuestionTemplateHazard）

### 詳細設計
- 詳細なカラム定義、インデックス、バリデーションルール、シーダーデータは `database_design.md` を参照
- ER図は `er_diagram.md` を参照
- リレーションシップ設計は `relationships.md` を参照

---

## 【画面構成概要】

### 公開ページ（認証不要）
- **P-001**: トップ／ログイン選択画面（`/`）
- **P-002**: 利用規約・プライバシーポリシー画面（`/terms`, `/privacy`）
- **P-003**: メンテナンス／サーバーエラー画面（`/maintenance`, `/error`）

### 認証必須ページ（ログイン後）

#### 共通（全ロール）
- **A-001**: ホーム／ロール別メニュー画面（`/home`）

#### 現場作業員向け（10画面）
- **A-010**: クイズ開始／写真アップロード（`/quiz/start`）
- **A-011**: AIクイズ自動生成待機（`/quiz/generate/{quiz_id}`）
- **A-012**: クイズ回答（`/quiz/{quiz_id}/answer`）
- **A-013**: クイズ結果・解説（`/quiz/{quiz_id}/result`）
- **A-020**: 学習履歴一覧（`/history`）
- **A-021**: 学習詳細・グラフ（`/history/{history_id}`）
- **A-022**: ポイント・ランキング（個人）（`/points`, `/ranking`）
- **A-023**: 通知・リマインダー一覧（`/notifications`）
- **A-024**: オフライン・同期ステータス（`/sync/status`）

#### 班長向け（4画面）
- **A-030**: 班ダッシュボード（`/leader/dashboard`）
- **A-031**: 通知・リマインダー送信（`/leader/reminder/send`）
- **A-032**: リマインダー送信履歴（`/leader/reminder/history`）
- **A-033**: 共有用ダッシュボード（`/leader/dashboard/share`）

#### 現場監督向け（9画面）
- **A-040**: セッション一覧（`/supervisor/sessions`）
- **A-041**: セッション作成・編集（`/supervisor/sessions/create`）
- **A-042**: セッション実施コントロール（`/supervisor/sessions/{session_id}/control`）
- **A-050**: 承認待ちセッション一覧（`/supervisor/approvals/pending`）
- **A-051**: セッション一括承認（`/supervisor/approvals/bulk`）
- **A-060**: レポート・エビデンス生成（`/supervisor/reports/generate`）
- **A-061**: 詳細レポート出力（`/supervisor/reports/detailed`）
- **A-062**: 比較ダッシュボード（`/supervisor/dashboard/compare`）

### 詳細設計
- 画面設計の詳細は `screens.md` を参照
- ルーティング一覧は `screens.md` の「4. ルーティング一覧」を参照

---

## 【主要機能一覧】

### 認証・ログイン機能（4機能）
- F-001: QRコードによる簡単ログイン
- F-002: PINコード（4桁）によるログイン
- F-003: シンプルなログインフロー（3ステップ以内）
- F-004: ログイン状態の一定時間保持（30分）

### クイズ生成・回答機能（8機能）
- F-010: 現場写真アップロード（JPEG/PNG、10MB以下）
- F-011: 写真からのAIクイズ自動生成（5秒以内）
- F-012: 4択形式クイズ表示
- F-013: 写真上の危険箇所マーキング表示
- F-014: クイズ回答選択・送信
- F-015: 回答後の正解表示と簡易解説表示
- F-016: 回答時間（秒単位）の記録
- F-017: カスタムクイズの手動作成
- F-018: 自動生成クイズのセッションへの追加

### オフライン・同期機能（5機能）
- F-020: オフライン環境でのクイズ回答
- F-021: オフライン回答データのローカル保存
- F-022: 通信復帰時の自動クラウド同期
- F-023: 未同期データ件数の画面表示
- F-024: 同期後の回答履歴整合性保証

### その他主要機能
- **学習記録・履歴機能**: 5機能
- **ゲーミフィケーション機能**: 6機能
- **セッション管理機能**: 6機能
- **進捗管理・監視機能**: 9機能
- **通知・リマインダー機能**: 5機能
- **レポート・エビデンス生成機能**: 8機能
- **承認管理機能**: 5機能
- **ダッシュボード・共有表示機能**: 5機能

### 詳細設計
- 全機能の詳細は `features.md` を参照

---

## 【非機能要件】

### パフォーマンス
- **クイズ生成時間**: 写真アップロード後5秒以内
- **同期処理**: バックグラウンドで非同期実行
- **PDF生成時間**: 30秒以内

### 可用性
- **オフライン動作**: 完全なオフライン環境でも基本機能が動作
- **同期の信頼性**: データ損失なし

### セキュリティ
- **認証**: ユーザー認証機能（ログイン）
- **権限管理**: 管理者と一般ユーザーの権限分離
- **データ保護**: 個人情報の暗号化
- **改ざん防止**: エビデンスデータの改ざん検知機能（電子署名・タイムスタンプ・ハッシュ値）

### 使いやすさ（UX）
- **操作性**: デバイス操作に不慣れなユーザーでも直感的に操作可能
- **UI**: シンプルで分かりやすいインターフェース
- **レスポンシブ**: スマホ・タブレット両対応

### 互換性
- **OS**: iOS, Android対応
- **ブラウザ**: 主要ブラウザ対応（Webアプリの場合）
- **デバイス**: スマホ、タブレット対応

### データ保持
- **保存期間**: 法的要件に基づく期間（例: 3年間）
- **バックアップ**: 定期的な自動バックアップ

---

## 【開発フェーズ（案）】

### フェーズ1: MVP（最小機能）
- 写真アップロード
- AI危険箇所特定
- クイズ生成・回答
- 基本的なオフライン対応

### フェーズ2: エビデンス機能
- 回答ログ記録
- PDF生成
- 管理者承認機能

### フェーズ3: 管理機能
- ダッシュボード
- ユーザー管理
- ヒヤリハット報告

### フェーズ4: 高度な機能
- データ分析・可視化
- 通知機能
- レポート自動送信

---

## 【成功指標（KPI）】

### ユーザー指標
- 月間アクティブユーザー数
- クイズ実施回数
- 平均回答時間

### 品質指標
- クイズ正答率
- ヒヤリハット報告数
- エビデンス生成数

### ビジネス指標
- 事務作業時間削減率
- 法的リスク低減（事故発生率）

---

## 【関連ドキュメント】

- **要件定義書**: `requirements.md`
- **機能一覧**: `features.md`
- **画面設計書**: `screens.md`
- **ユーザーストーリー**: `user_stories.md`
- **データベース設計書**: `database_design.md`
- **ER図**: `er_diagram.md`
- **リレーションシップ設計**: `relationships.md`
- **エンティティ一覧**: `entities.md`
- **データベースルール**: `.cursor/rules/database.mdc`

---

## 【補足】

- 本プロジェクトは「現場を強くする安全教育・防衛アプリ」として、AI技術を活用した安全教育の「自分事化」と、改ざん不能な教育証拠の自動生成を実現することを目的としています。
- オフライン環境での利用を前提としており、通信復帰時の自動同期機能が重要です。
- 開発環境ではSQLite、本番環境ではPostgreSQLを使用します。
- ORMはPeeWeeを使用し、データベース設計の詳細は `.cursor/rules/database.mdc` を参照してください。

