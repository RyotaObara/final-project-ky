# 機能別画面設計：KY-Boost（仮）

## 1. 認証・ログイン機能

### 概要
現場作業員が簡単にログインできる機能。QRコードまたはPINコード（4桁）による認証、シンプルな3ステップ以内のログインフロー、ログイン状態の30分間保持を実現。

**関連機能**: F-001, F-002, F-003, F-004

**対象画面**:
- P-001: トップ／ログイン選択画面
- A-001: ホーム／ロール別メニュー画面

### ルーティング設計

| ルートパス | HTTPメソッド | ルート名 | ミドルウェア | 説明 |
|-----------|-------------|---------|------------|------|
| `/` | GET | `public.top` | - | トップ／ログイン選択画面表示 |
| `/login/qr` | GET | `public.login_qr` | - | QRコードログイン画面表示 |
| `/login/qr` | POST | `public.login_qr` | - | QRコード認証処理 |
| `/login/pin` | GET | `public.login_pin` | - | PINコードログイン画面表示 |
| `/login/pin` | POST | `public.login_pin` | - | PINコード認証処理 |
| `/home` | GET | `auth.home` | `auth`, `session_expiry` | ホーム／ロール別メニュー画面表示 |
| `/logout` | POST | `auth.logout` | `auth` | ログアウト処理 |

### 必要なフォーム

#### QRコードログインフォーム
- **フィールド**: QRコードデータ（カメラから取得）
- **バリデーション**: QRコード形式チェック、有効期限チェック

#### PINコードログインフォーム
- **フィールド**: PINコード（4桁数字）
- **バリデーション**: 4桁数字、存在チェック

### テンプレート

- `templates/public/top.html` - トップ／ログイン選択画面
- `templates/public/login_qr.html` - QRコードログイン画面
- `templates/public/login_pin.html` - PINコードログイン画面
- `templates/auth/home.html` - ホーム／ロール別メニュー画面

### 実装ファイル一覧

- `app/routers/public.py` - 公開ページルーティング
- `app/routers/auth.py` - 認証関連ルーティング
- `app/core/security.py` - 認証・セキュリティ処理
- `app/schemas/auth.py` - 認証スキーマ定義
- `app/services/auth_service.py` - 認証ビジネスロジック

---

## 2. クイズ生成・回答機能

### 概要
現場写真をアップロードし、AIが危険箇所を自動特定して4択クイズを生成。ユーザーが回答し、正解・解説を表示する機能。オフライン環境でも回答可能。

**関連機能**: F-010, F-011, F-012, F-013, F-014, F-015, F-016, F-017, F-018

**対象画面**:
- A-010: クイズ開始／写真アップロード画面
- A-011: AIクイズ自動生成待機画面
- A-012: クイズ回答画面
- A-013: クイズ結果・解説画面

### ルーティング設計

| ルートパス | HTTPメソッド | ルート名 | ミドルウェア | 説明 |
|-----------|-------------|---------|------------|------|
| `/quiz/start` | GET | `worker.quiz_start` | `auth`, `rbac`, `data_scope` | クイズ開始画面表示 |
| `/quiz/upload` | POST | `worker.quiz_upload` | `auth`, `rbac`, `data_scope`, `offline_check` | 写真アップロード処理 |
| `/quiz/generate/{quiz_id}` | GET | `worker.quiz_generate` | `auth`, `rbac`, `data_scope` | AIクイズ生成待機画面表示 |
| `/quiz/generate/{quiz_id}/status` | GET | `worker.quiz_generate_status` | `auth`, `rbac`, `data_scope` | 生成ステータス取得（ポーリング） |
| `/quiz/{quiz_id}/answer` | GET | `worker.quiz_answer` | `auth`, `rbac`, `data_scope`, `offline_check` | クイズ回答画面表示 |
| `/quiz/{quiz_id}/submit` | POST | `worker.quiz_submit` | `auth`, `rbac`, `data_scope`, `offline_check` | 回答送信処理 |
| `/quiz/{quiz_id}/result` | GET | `worker.quiz_result` | `auth`, `rbac`, `data_scope` | クイズ結果・解説画面表示 |

### 必要なフォーム

#### 写真アップロードフォーム
- **フィールド**: 
  - `photo`: ファイル（JPEG/PNG、10MB以下）
  - `site_id`: 現場ID（選択）
- **バリデーション**: ファイル形式、ファイルサイズ、現場ID存在チェック

#### クイズ回答フォーム
- **フィールド**: 
  - `question_id`: 設問ID
  - `selected_option`: 選択肢インデックス（0-3）
  - `answer_time`: 回答時間（秒）
- **バリデーション**: 設問ID存在チェック、選択肢範囲チェック

### テンプレート

- `templates/worker/quiz_start.html` - クイズ開始／写真アップロード画面
- `templates/worker/quiz_generate.html` - AIクイズ自動生成待機画面
- `templates/worker/quiz_answer.html` - クイズ回答画面
- `templates/worker/quiz_result.html` - クイズ結果・解説画面

### 実装ファイル一覧

- `app/routers/worker.py` - 現場作業員向けルーティング
- `app/services/ai_service.py` - AI画像認識・クイズ生成処理
- `app/services/quiz_service.py` - クイズビジネスロジック
- `app/schemas/quiz.py` - クイズスキーマ定義
- `app/models/contents.py` - クイズ関連モデル

---

## 3. オフライン・同期機能

### 概要
オフライン環境でもクイズ回答が可能で、回答データをローカルに保存。通信復帰時に自動的にクラウドへ同期する機能。未同期データ件数を表示。

**関連機能**: F-020, F-021, F-022, F-023, F-024

**対象画面**:
- A-024: オフライン・同期ステータス画面

### ルーティング設計

| ルートパス | HTTPメソッド | ルート名 | ミドルウェア | 説明 |
|-----------|-------------|---------|------------|------|
| `/sync/status` | GET | `worker.sync_status` | `auth`, `rbac`, `data_scope` | 同期ステータス画面表示 |
| `/sync/execute` | POST | `worker.sync_execute` | `auth`, `rbac`, `data_scope` | 同期実行処理 |

### 必要なフォーム

#### 同期実行フォーム
- **フィールド**: なし（自動実行）
- **バリデーション**: なし

### テンプレート

- `templates/worker/sync_status.html` - オフライン・同期ステータス画面

### 実装ファイル一覧

- `app/routers/worker.py` - 現場作業員向けルーティング
- `app/core/offline_sync.py` - オフライン同期ロジック
- `app/services/sync_service.py` - 同期処理ビジネスロジック
- `app/models/transaction.py` - OfflineAnswer, SyncJobモデル

---

## 4. 学習記録・履歴機能

### 概要
過去1年間のクイズ履歴を一覧表示し、正答率推移グラフ、実施日のカレンダー表示、間違えた問題の再チャレンジ機能を提供。

**関連機能**: F-030, F-031, F-032, F-033, F-034

**対象画面**:
- A-020: 学習履歴一覧画面
- A-021: 学習詳細・グラフ画面

### ルーティング設計

| ルートパス | HTTPメソッド | ルート名 | ミドルウェア | 説明 |
|-----------|-------------|---------|------------|------|
| `/history` | GET | `worker.history_list` | `auth`, `rbac`, `data_scope` | 学習履歴一覧画面表示 |
| `/history/search` | GET | `worker.history_search` | `auth`, `rbac`, `data_scope` | 履歴検索・フィルタ処理 |
| `/history/{history_id}` | GET | `worker.history_detail` | `auth`, `rbac`, `data_scope` | 学習詳細・グラフ画面表示 |
| `/history/{history_id}/retry` | POST | `worker.history_retry` | `auth`, `rbac`, `data_scope` | 再チャレンジ開始処理 |

### 必要なフォーム

#### 履歴検索・フィルタフォーム
- **フィールド**: 
  - `start_date`: 開始日
  - `end_date`: 終了日
  - `keyword`: キーワード（任意）
  - `correct_rate_min`: 最低正答率（任意）
- **バリデーション**: 日付形式、日付範囲チェック

### テンプレート

- `templates/worker/history_list.html` - 学習履歴一覧画面
- `templates/worker/history_detail.html` - 学習詳細・グラフ画面

### 実装ファイル一覧

- `app/routers/worker.py` - 現場作業員向けルーティング
- `app/services/history_service.py` - 学習履歴ビジネスロジック
- `app/schemas/history.py` - 履歴スキーマ定義
- `app/models/transaction.py` - LearningHistoryモデル

---

## 5. ゲーミフィケーション機能

### 概要
クイズ正答によるポイント付与、連続実施日数・正答率に応じたバッジ付与、ユーザーごとのレベル（経験値）表示、個人・班・現場ランキング表示を提供。

**関連機能**: F-040, F-041, F-042, F-043, F-044, F-045

**対象画面**:
- A-022: ポイント・ランキング画面（個人ビュー）

### ルーティング設計

| ルートパス | HTTPメソッド | ルート名 | ミドルウェア | 説明 |
|-----------|-------------|---------|------------|------|
| `/points` | GET | `worker.points` | `auth`, `rbac`, `data_scope` | ポイント画面表示 |
| `/ranking` | GET | `worker.ranking` | `auth`, `rbac`, `data_scope` | ランキング画面表示 |

### 必要なフォーム

なし（表示のみ）

### テンプレート

- `templates/worker/points.html` - ポイント画面
- `templates/worker/ranking.html` - ランキング画面

### 実装ファイル一覧

- `app/routers/worker.py` - 現場作業員向けルーティング
- `app/services/gamification.py` - ポイント・バッジ・ランキング計算
- `app/models/gamification.py` - PointRule, LevelMaster, BadgeMaster, UserBadge, RankingSnapshotモデル

---

## 6. セッション管理機能

### 概要
現場監督がクイズセッションを新規作成・編集し、クイズを追加、過去セッションのテンプレート再利用、配信スケジュール設定、参加対象（班・個人）指定、セッションの開始・終了操作を行う機能。

**関連機能**: F-050, F-051, F-052, F-053, F-054, F-055

**対象画面**:
- A-040: セッション一覧画面
- A-041: セッション作成・編集画面
- A-042: セッション実施コントロール画面

### ルーティング設計

| ルートパス | HTTPメソッド | ルート名 | ミドルウェア | 説明 |
|-----------|-------------|---------|------------|------|
| `/supervisor/sessions` | GET | `supervisor.sessions` | `auth`, `rbac`, `data_scope` | セッション一覧画面表示 |
| `/supervisor/sessions/create` | GET | `supervisor.session_create` | `auth`, `rbac`, `data_scope` | セッション作成画面表示 |
| `/supervisor/sessions/create` | POST | `supervisor.session_create` | `auth`, `rbac`, `data_scope` | セッション作成処理 |
| `/supervisor/sessions/{session_id}/edit` | GET | `supervisor.session_edit` | `auth`, `rbac`, `data_scope` | セッション編集画面表示 |
| `/supervisor/sessions/{session_id}/edit` | PUT | `supervisor.session_edit` | `auth`, `rbac`, `data_scope` | セッション編集処理 |
| `/supervisor/sessions/{session_id}/quizzes` | POST | `supervisor.session_quizzes` | `auth`, `rbac`, `data_scope` | セッションへのクイズ追加 |
| `/supervisor/sessions/{session_id}/quizzes` | DELETE | `supervisor.session_quizzes` | `auth`, `rbac`, `data_scope` | セッションからのクイズ削除 |
| `/supervisor/sessions/template/{template_id}` | GET | `supervisor.session_template` | `auth`, `rbac`, `data_scope` | テンプレート取得 |
| `/supervisor/sessions/{session_id}/control` | GET | `supervisor.session_control` | `auth`, `rbac`, `data_scope` | セッション実施コントロール画面表示 |
| `/supervisor/sessions/{session_id}/start` | POST | `supervisor.session_start` | `auth`, `rbac`, `data_scope` | セッション開始処理 |
| `/supervisor/sessions/{session_id}/end` | POST | `supervisor.session_end` | `auth`, `rbac`, `data_scope` | セッション終了処理 |
| `/supervisor/sessions/{session_id}/progress` | GET | `supervisor.session_progress` | `auth`, `rbac`, `data_scope` | セッション進捗取得（ポーリング） |

### 必要なフォーム

#### セッション作成・編集フォーム
- **フィールド**: 
  - `session_name`: セッション名
  - `description`: 説明（任意）
  - `scheduled_start_at`: 配信開始日時（任意）
  - `scheduled_end_at`: 配信終了日時（任意）
  - `target_teams`: 対象班IDリスト（複数選択可）
  - `target_users`: 対象ユーザーIDリスト（複数選択可）
- **バリデーション**: セッション名必須、日時形式、日時範囲チェック

#### クイズ追加フォーム
- **フィールド**: 
  - `quiz_template_id`: クイズテンプレートID
  - `display_order`: 表示順序
- **バリデーション**: クイズテンプレートID存在チェック

### テンプレート

- `templates/supervisor/sessions_list.html` - セッション一覧画面
- `templates/supervisor/session_create.html` - セッション作成・編集画面
- `templates/supervisor/session_control.html` - セッション実施コントロール画面

### 実装ファイル一覧

- `app/routers/supervisor.py` - 現場監督向けルーティング
- `app/services/session_service.py` - セッション管理ビジネスロジック
- `app/schemas/session.py` - セッションスキーマ定義
- `app/models/sessions.py` - QuizSession, SessionProgress, SessionTemplateモデル

---

## 7. 進捗管理・監視機能

### 概要
班長が班員の実施状況を監視し、班単位の実施率、班員ごとの正答率・実施回数を表示。現場監督がセッションごとの参加者数・回答済み人数、回答中・未回答者一覧、全体回答進捗バー、異常回答時間・未実施者へのアラートを表示。

**関連機能**: F-060, F-061, F-062, F-063, F-064, F-065, F-066, F-067, F-068, F-100, F-101, F-102, F-103

**対象画面**:
- A-030: 班ダッシュボード画面（班長）
- A-033: 共有用ダッシュボード画面（班長）
- A-042: セッション実施コントロール画面（現場監督）

### ルーティング設計

| ルートパス | HTTPメソッド | ルート名 | ミドルウェア | 説明 |
|-----------|-------------|---------|------------|------|
| `/leader/dashboard` | GET | `leader.dashboard` | `auth`, `rbac`, `data_scope` | 班ダッシュボード画面表示 |
| `/leader/members` | GET | `leader.members` | `auth`, `rbac`, `data_scope` | 班員一覧取得（API） |
| `/leader/members/filter` | GET | `leader.members_filter` | `auth`, `rbac`, `data_scope` | 班員フィルタ処理 |
| `/leader/dashboard/share` | GET | `leader.dashboard_share` | `auth`, `rbac`, `data_scope` | 共有用ダッシュボード画面表示 |
| `/supervisor/sessions/{session_id}/control` | GET | `supervisor.session_control` | `auth`, `rbac`, `data_scope` | セッション実施コントロール画面表示 |
| `/supervisor/sessions/{session_id}/progress` | GET | `supervisor.session_progress` | `auth`, `rbac`, `data_scope` | セッション進捗取得（ポーリング） |

### 必要なフォーム

#### 班員フィルタフォーム
- **フィールド**: 
  - `status`: 実施状況（all/completed/not_started）
  - `session_id`: セッションID（任意）
- **バリデーション**: ステータス値チェック

### テンプレート

- `templates/leader/dashboard.html` - 班ダッシュボード画面
- `templates/leader/dashboard_share.html` - 共有用ダッシュボード画面
- `templates/supervisor/session_control.html` - セッション実施コントロール画面

### 実装ファイル一覧

- `app/routers/leader.py` - 班長向けルーティング
- `app/routers/supervisor.py` - 現場監督向けルーティング
- `app/services/progress_service.py` - 進捗管理ビジネスロジック
- `app/models/sessions.py` - SessionProgressモデル

---

## 8. 通知・リマインダー機能

### 概要
班長が班員一覧から対象者を選択し、個別または複数班員への一括リマインダー送信、送信履歴確認を行う機能。班員側でリマインダー通知を表示。

**関連機能**: F-070, F-071, F-072, F-073, F-074

**対象画面**:
- A-023: 通知・リマインダー一覧画面（作業員）
- A-031: 通知・リマインダー送信画面（班長）
- A-032: リマインダー送信履歴画面（班長）

### ルーティング設計

| ルートパス | HTTPメソッド | ルート名 | ミドルウェア | 説明 |
|-----------|-------------|---------|------------|------|
| `/notifications` | GET | `worker.notifications` | `auth`, `rbac`, `data_scope` | 通知・リマインダー一覧画面表示（作業員） |
| `/notifications/{notification_id}/read` | POST | `worker.notification_read` | `auth`, `rbac`, `data_scope` | 通知既読処理 |
| `/leader/reminder/send` | GET | `leader.reminder_send` | `auth`, `rbac`, `data_scope` | リマインダー送信画面表示 |
| `/leader/reminder/send` | POST | `leader.reminder_send` | `auth`, `rbac`, `data_scope` | 個別リマインダー送信処理 |
| `/leader/reminder/send/bulk` | POST | `leader.reminder_send_bulk` | `auth`, `rbac`, `data_scope` | 一括リマインダー送信処理 |
| `/leader/reminder/history` | GET | `leader.reminder_history` | `auth`, `rbac`, `data_scope` | リマインダー送信履歴画面表示 |

### 必要なフォーム

#### リマインダー送信フォーム
- **フィールド**: 
  - `target_user_ids`: 対象ユーザーIDリスト（複数選択可）
  - `reminder_template_id`: リマインダーテンプレートID
  - `message`: メッセージ（任意、テンプレートを上書き）
- **バリデーション**: 対象ユーザーID必須、テンプレートID存在チェック

### テンプレート

- `templates/worker/notifications.html` - 通知・リマインダー一覧画面
- `templates/leader/reminder_send.html` - 通知・リマインダー送信画面
- `templates/leader/reminder_history.html` - リマインダー送信履歴画面

### 実装ファイル一覧

- `app/routers/worker.py` - 現場作業員向けルーティング
- `app/routers/leader.py` - 班長向けルーティング
- `app/services/notification.py` - リマインダー・通知処理
- `app/schemas/notification.py` - 通知スキーマ定義
- `app/models/notification.py` - Notification, ReminderSendHistory, ReminderTemplateモデル

---

## 9. レポート・エビデンス生成機能

### 概要
承認済みセッションからPDFワンクリック生成、実施日時・参加者一覧・回答ログ出力、管理者電子署名埋め込み、タイムスタンプ・ハッシュ値による改ざん検知、複数セッションPDF一括生成、現場別・日別レポート生成、CSV/Excel形式でのレポートエクスポートを提供。

**関連機能**: F-080, F-081, F-082, F-083, F-084, F-085, F-086, F-087

**対象画面**:
- A-060: レポート・エビデンス生成画面
- A-061: 詳細レポート出力画面

### ルーティング設計

| ルートパス | HTTPメソッド | ルート名 | ミドルウェア | 説明 |
|-----------|-------------|---------|------------|------|
| `/supervisor/reports/generate` | GET | `supervisor.reports_generate` | `auth`, `rbac`, `data_scope` | レポート・エビデンス生成画面表示 |
| `/supervisor/reports/generate` | POST | `supervisor.reports_generate` | `auth`, `rbac`, `data_scope` | PDF生成処理 |
| `/supervisor/reports/generate/bulk` | POST | `supervisor.reports_generate_bulk` | `auth`, `rbac`, `data_scope` | 複数セッションPDF一括生成処理 |
| `/supervisor/reports/{report_id}/download` | GET | `supervisor.report_download` | `auth`, `rbac`, `data_scope` | レポートダウンロード |
| `/supervisor/reports/detailed` | GET | `supervisor.reports_detailed` | `auth`, `rbac`, `data_scope` | 詳細レポート出力画面表示 |
| `/supervisor/reports/detailed` | POST | `supervisor.reports_detailed` | `auth`, `rbac`, `data_scope` | 詳細レポート生成処理 |
| `/supervisor/reports/export` | POST | `supervisor.reports_export` | `auth`, `rbac`, `data_scope` | CSV/Excelエクスポート処理 |

### 必要なフォーム

#### PDF生成フォーム
- **フィールド**: 
  - `session_ids`: セッションIDリスト（複数選択可）
  - `report_layout_id`: レポートレイアウトID
  - `include_signature`: 電子署名を含める（チェックボックス）
- **バリデーション**: セッションID必須、レイアウトID存在チェック

#### 詳細レポート生成フォーム
- **フィールド**: 
  - `site_id`: 現場ID（任意）
  - `start_date`: 開始日
  - `end_date`: 終了日
  - `report_type`: レポート種別（summary/detailed/incident）
  - `output_format`: 出力形式（pdf/csv/excel）
- **バリデーション**: 日付形式、日付範囲チェック

### テンプレート

- `templates/supervisor/reports_generate.html` - レポート・エビデンス生成画面
- `templates/supervisor/reports_detailed.html` - 詳細レポート出力画面
- `templates/pdf/report_template.html` - PDFレポートテンプレート

### 実装ファイル一覧

- `app/routers/supervisor.py` - 現場監督向けルーティング
- `app/services/pdf_service.py` - エビデンスPDF生成処理
- `app/services/report_service.py` - レポート生成ビジネスロジック
- `app/schemas/report.py` - レポートスキーマ定義
- `app/models/report.py` - Report, ReportLayoutモデル

---

## 10. 承認管理機能

### 概要
承認待ちセッション一覧表示、複数セッションのチェックボックス選択、セッションの一括承認（10件以上）、承認コメントテンプレートの利用、電子署名の一括適用を提供。

**関連機能**: F-090, F-091, F-092, F-093, F-094

**対象画面**:
- A-050: 承認待ちセッション一覧画面
- A-051: セッション一括承認画面

### ルーティング設計

| ルートパス | HTTPメソッド | ルート名 | ミドルウェア | 説明 |
|-----------|-------------|---------|------------|------|
| `/supervisor/approvals/pending` | GET | `supervisor.approvals_pending` | `auth`, `rbac`, `data_scope` | 承認待ちセッション一覧画面表示 |
| `/supervisor/approvals/bulk` | POST | `supervisor.approvals_bulk` | `auth`, `rbac`, `data_scope`, `audit_log` | セッション一括承認処理 |

### 必要なフォーム

#### 一括承認フォーム
- **フィールド**: 
  - `session_ids`: セッションIDリスト（複数選択、10件以上）
  - `approval_status_id`: 承認ステータスID
  - `comment`: 承認コメント（任意）
  - `comment_template_id`: 承認コメントテンプレートID（任意）
  - `apply_signature`: 電子署名を適用する（チェックボックス）
- **バリデーション**: セッションID必須（10件以上）、ステータスID存在チェック

### テンプレート

- `templates/supervisor/approvals_pending.html` - 承認待ちセッション一覧画面
- `templates/supervisor/approvals_bulk.html` - セッション一括承認画面

### 実装ファイル一覧

- `app/routers/supervisor.py` - 現場監督向けルーティング
- `app/services/approval_service.py` - 承認管理ビジネスロジック
- `app/schemas/approval.py` - 承認スキーマ定義
- `app/models/report.py` - Approval, ApprovalStatusMasterモデル

---

## 11. ダッシュボード・共有表示機能

### 概要
班長が班単位平均正答率、班単位ポイント・ランキング、班ごとの実施率グラフを表示し、共有モード（大きな文字・シンプルUI）で表示。現場監督が現場間・期間間の比較グラフを表示。

**関連機能**: F-100, F-101, F-102, F-103, F-104

**対象画面**:
- A-033: 共有用ダッシュボード画面（班長）
- A-062: 比較ダッシュボード画面（現場監督）

### ルーティング設計

| ルートパス | HTTPメソッド | ルート名 | ミドルウェア | 説明 |
|-----------|-------------|---------|------------|------|
| `/leader/dashboard/share` | GET | `leader.dashboard_share` | `auth`, `rbac`, `data_scope` | 共有用ダッシュボード画面表示 |
| `/supervisor/dashboard/compare` | GET | `supervisor.dashboard_compare` | `auth`, `rbac`, `data_scope` | 比較ダッシュボード画面表示 |

### 必要なフォーム

#### 比較ダッシュボードフィルタフォーム
- **フィールド**: 
  - `site_ids`: 現場IDリスト（複数選択可）
  - `start_date`: 開始日
  - `end_date`: 終了日
  - `compare_type`: 比較種別（site/period）
- **バリデーション**: 日付形式、日付範囲チェック

### テンプレート

- `templates/leader/dashboard_share.html` - 共有用ダッシュボード画面
- `templates/supervisor/dashboard_compare.html` - 比較ダッシュボード画面

### 実装ファイル一覧

- `app/routers/leader.py` - 班長向けルーティング
- `app/routers/supervisor.py` - 現場監督向けルーティング
- `app/services/dashboard_service.py` - ダッシュボードビジネスロジック
- `app/services/gamification.py` - ランキング計算

---

## 補足：共通機能

### 静的ページ

#### 利用規約・プライバシーポリシー画面
- **ルート**: `/terms`, `/privacy`
- **HTTPメソッド**: GET
- **テンプレート**: `templates/public/terms.html`, `templates/public/privacy.html`

#### メンテナンス／サーバーエラー画面
- **ルート**: `/maintenance`, `/error`
- **HTTPメソッド**: GET
- **テンプレート**: `templates/public/maintenance.html`, `templates/public/error.html`

### 共通実装ファイル

- `app/core/middleware.py` - ミドルウェア（auth, rbac, data_scope, offline_check, audit_log）
- `app/utils/validators.py` - バリデーション関数
- `app/utils/helpers.py` - ヘルパー関数

