## データベース設計書：KY-Boost（仮）

本書は、KY-Boost（仮）の **マスタ系テーブル** を対象に、以下を整理する。

- **カラム定義**
- **インデックス**
- **バリデーションルール（DB／アプリ側）**
- **シーダーデータ概要（本番用マスタ初期値があるもの）**

対象テーブルは以下。

- ユーザー・組織系: `User`, `Role`, `Team`, `Site`
- コンテンツ・教育素材系: `QuizTemplate`, `QuestionTemplate`, `SessionTemplate`, `HazardCategory`
- ゲーミフィケーション系: `PointRule`, `LevelMaster`, `BadgeMaster`, `RankingScopeMaster`
- 通知・承認・レポート・システム系: `NotificationTemplate`, `ReminderTemplate`, `ReportLayout`, `ApprovalStatusMaster`, `Config`, `LegalRegulationMaster`

---

## 0. 共通ルール

- **ID系**
  - `*_id` は `bigserial` / `bigint` の **PK**, `NOT NULL`
- **日時**
  - `created_at`: `timestamptz NOT NULL DEFAULT now()`
  - `updated_at`: 必要なテーブルのみ `timestamptz NOT NULL DEFAULT now()`
- **外部キー**
  - 原則 `NOT NULL`
  - 設計上「NULL可」とした列のみ `NULL` 許可

---

## 1. ユーザー・組織系マスタ

### 1-1. `User` テーブル

#### カラム定義

| カラム名 | 型 | NULL可 | デフォルト | 制約 | 説明 |
|---------|----|--------|-----------|------|------|
| user_id | bigserial | NOT NULL | - | PK | ユーザーID |
| name | varchar(100) | NOT NULL | - | - | 氏名 |
| email | varchar(255) | NOT NULL | - | UNIQUE | メールアドレス |
| password_hash | varchar(255) | NOT NULL | - | - | パスワードハッシュ |
| role_id | bigint | NOT NULL | - | FK→Role(role_id) | ロールID |
| team_id | bigint | NOT NULL | - | FK→Team(team_id) | 班ID |
| site_id | bigint | NOT NULL | - | FK→Site(site_id) | 現場ID |
| account_status | varchar(50) | NOT NULL | 'active' | CHECK (account_status IN ('active','inactive','locked')) | アカウント状態 |
| created_at | timestamptz | NOT NULL | now() | - | 作成日時 |
| updated_at | timestamptz | NOT NULL | now() | - | 更新日時 |

#### インデックス

- **自動作成**
  - PK: `PRIMARY KEY (user_id)`
  - UNIQUE: `UNIQUE (email)`
- **推奨インデックス**
  - `idx_user_role_id (role_id)`：ロール別一覧・JOIN高速化
  - `idx_user_team_id (team_id)`：班別一覧・JOIN高速化
  - `idx_user_site_id (site_id)`：現場別一覧・JOIN高速化
  - `idx_user_account_status (account_status)`：状態別フィルタ用
  - `idx_user_site_id_team_id (site_id, team_id)`：現場×班での抽出・並び替え

#### バリデーションルール

- **name**: 必須、1〜100文字、前後空白トリム、空文字禁止
- **email**: 必須、5〜255文字、メール形式（`@` 含む）、一意、小文字正規化
- **password_hash**: 必須、想定ハッシュ長（例: 60文字前後）であること
- **role_id / team_id / site_id**: 必須、正の整数、存在するマスタから選択（FK整合）
- **account_status**: 必須、`active / inactive / locked` のみ（UIはセレクト固定）
- **created_at / updated_at**: アプリ側では自動設定、ユーザー入力不可

#### シーダーデータ概要

- **代表例**
  - 管理者: `admin@example.com`（role: ADMIN）
  - 班長・作業員ユーザー: 各現場・班に数名

---

### 1-2. `Role` テーブル

#### カラム定義

| カラム名 | 型 | NULL可 | デフォルト | 制約 | 説明 |
|---------|----|--------|-----------|------|------|
| role_id | bigserial | NOT NULL | - | PK | ロールID |
| role_name | varchar(50) | NOT NULL | - | UNIQUE | ロール名 |
| description | text | NULL | - | - | 説明 |
| created_at | timestamptz | NOT NULL | now() | - | 作成日時 |

#### インデックス

- 自動: `PRIMARY KEY (role_id)`, `UNIQUE (role_name)`
- 追加インデックス: 不要（少量マスタ想定）

#### バリデーションルール

- **role_name**: 必須、1〜50文字、一意、UI上は候補固定（ADMIN / SITE_MANAGER / TEAM_LEADER / WORKER 等）
- **description**: 任意、最大数千文字

#### シーダーデータ概要

- `ADMIN`, `SITE_MANAGER`, `TEAM_LEADER`, `WORKER` など4種想定。

---

### 1-3. `Team` テーブル

#### カラム定義

| カラム名 | 型 | NULL可 | デフォルト | 制約 | 説明 |
|---------|----|--------|-----------|------|------|
| team_id | bigserial | NOT NULL | - | PK | 班ID |
| team_name | varchar(100) | NOT NULL | - | - | 班名 |
| site_id | bigint | NOT NULL | - | FK→Site(site_id) | 所属現場ID |
| leader_user_id | bigint | NULL | - | FK→User(user_id) | 班長ユーザーID |
| created_at | timestamptz | NOT NULL | now() | - | 作成日時 |

#### インデックス

- 自動: `PRIMARY KEY (team_id)`
- 推奨:
  - `idx_team_site_id (site_id)`：現場別班一覧・JOIN用
  - `idx_team_leader_user_id (leader_user_id)`：ユーザー→担当班の逆引き

#### バリデーションルール

- **team_name**: 必須、1〜100文字、空文字禁止
- **site_id**: 必須、存在する `Site` から選択
- **leader_user_id**: 任意、指定時は同一現場など業務ルールに合うことをアプリ側で確認

#### シーダーデータ概要

- 各 `Site` ごとに 1〜3 班程度（例: 「A現場 第1班」「B現場 夜勤班」）。

---

### 1-4. `Site` テーブル

#### カラム定義

| カラム名 | 型 | NULL可 | デフォルト | 制約 | 説明 |
|---------|----|--------|-----------|------|------|
| site_id | bigserial | NOT NULL | - | PK | 現場ID |
| site_name | varchar(100) | NOT NULL | - | - | 現場名 |
| location | varchar(255) | NULL | - | - | 所在地 |
| company_name | varchar(255) | NULL | - | - | 企業・事業所名 |
| created_at | timestamptz | NOT NULL | now() | - | 作成日時 |

#### インデックス

- 自動: `PRIMARY KEY (site_id)`
- 任意:
  - `idx_site_site_name (site_name)`：名称検索・補完用

#### バリデーションルール

- **site_name**: 必須、1〜100文字
- **location / company_name**: 任意、最大255文字、空文字はNULLに正規化してもよい

#### シーダーデータ概要

- 例: 「A工事現場（本社）」「B工事現場（支店）」など数件。

---

## 2. コンテンツ・教育素材マスタ

### 2-1. `QuizTemplate` テーブル

#### カラム定義

| カラム名 | 型 | NULL可 | デフォルト | 制約 | 説明 |
|---------|----|--------|-----------|------|------|
| quiz_template_id | bigserial | NOT NULL | - | PK | クイズテンプレートID |
| title | varchar(200) | NOT NULL | - | - | タイトル |
| description | text | NULL | - | - | 説明 |
| created_at | timestamptz | NOT NULL | now() | - | 作成日時 |

#### インデックス

- 自動: `PRIMARY KEY (quiz_template_id)`
- 任意:
  - `idx_quiz_template_title (title)`：タイトル検索・一覧ソート用

#### バリデーションルール

- **title**: 必須、1〜200文字、空文字禁止
- **description**: 任意、0〜4000文字程度

#### シーダーデータ概要

- 例:
  - 「足場点検の基本」
  - 「フォークリフト周辺の安全」

---

### 2-2. `QuestionTemplate` テーブル

#### カラム定義

| カラム名 | 型 | NULL可 | デフォルト | 制約 | 説明 |
|---------|----|--------|-----------|------|------|
| question_template_id | bigserial | NOT NULL | - | PK | 設問テンプレートID |
| question_text | text | NOT NULL | - | - | 設問文 |
| options_json | jsonb | NOT NULL | - | - | 選択肢定義 |
| correct_answer | int | NOT NULL | - | - | 正解インデックス／ID |
| explanation | text | NULL | - | - | 解説 |
| created_at | timestamptz | NOT NULL | now() | - | 作成日時 |

#### インデックス

- 自動: `PRIMARY KEY (question_template_id)`
- 任意:
  - `idx_question_template_created_at (created_at)`：新着順一覧

#### バリデーションルール

- **question_text**: 必須、1〜4000文字
- **options_json**: 必須、JSON配列（2〜10件程度）、各要素に `id`・`text` 等が存在すること
- **correct_answer**: 必須、整数、`options_json` 内の有効ID／インデックスであること

#### シーダーデータ概要

- 足場・フォークリフト・感電対策など代表的な安全クイズ数問。

---

### 2-3. `SessionTemplate` テーブル

#### カラム定義

| カラム名 | 型 | NULL可 | デフォルト | 制約 | 説明 |
|---------|----|--------|-----------|------|------|
| session_template_id | bigserial | NOT NULL | - | PK | セッションテンプレートID |
| template_name | varchar(200) | NOT NULL | - | - | テンプレ名 |
| description | text | NULL | - | - | 説明 |
| created_at | timestamptz | NOT NULL | now() | - | 作成日時 |

#### インデックス

- 自動: `PRIMARY KEY (session_template_id)`
- 任意:
  - `idx_session_template_name (template_name)`：名称検索用

#### バリデーションルール

- **template_name**: 必須、1〜200文字
- **description**: 任意

#### シーダーデータ概要

- 「朝礼前5分クイズ」「週次安全ミーティング用」など。

---

### 2-4. `HazardCategory` テーブル

#### カラム定義

| カラム名 | 型 | NULL可 | デフォルト | 制約 | 説明 |
|---------|----|--------|-----------|------|------|
| hazard_category_id | bigserial | NOT NULL | - | PK | 危険種別ID |
| category_name | varchar(100) | NOT NULL | - | UNIQUE | 危険種別名 |
| description | text | NULL | - | - | 説明 |
| created_at | timestamptz | NOT NULL | now() | - | 作成日時 |

#### インデックス

- 自動: `PRIMARY KEY (hazard_category_id)`, `UNIQUE (category_name)`

#### バリデーションルール

- **category_name**: 必須、一意、1〜100文字

#### シーダーデータ概要

- 「転倒」「墜落・転落」「挟まれ・巻き込まれ」「感電」「火災・爆発」「有害物質」等。

---

## 3. ゲーミフィケーションマスタ

### 3-1. `PointRule` テーブル

#### カラム定義

| カラム名 | 型 | NULL可 | デフォルト | 制約 | 説明 |
|---------|----|--------|-----------|------|------|
| point_rule_id | bigserial | NOT NULL | - | PK | ルールID |
| rule_name | varchar(100) | NOT NULL | - | UNIQUE | ルール名 |
| event_type | varchar(50) | NOT NULL | - | - | 対象イベント種別 |
| points | int | NOT NULL | 0 | CHECK (points >= 0) など | 付与ポイント |
| conditions_json | jsonb | NULL | - | - | 条件式 |
| created_at | timestamptz | NOT NULL | now() | - | 作成日時 |

#### インデックス

- 自動: `PRIMARY KEY (point_rule_id)`, `UNIQUE (rule_name)`
- 任意:
  - `idx_point_rule_event_type (event_type)`：イベント種別ごとのルール一覧

#### バリデーションルール

- **rule_name**: 必須、一意、1〜100文字
- **event_type**: 必須、定義済みコード（`QUIZ_CORRECT`, `NEAR_MISS_REPORT` 等）のみ
- **points**: 必須、0以上の整数（減点を許す場合は下限も定義）
- **conditions_json**: 任意、有効なJSON構造

#### シーダーデータ概要

- 「クイズ正解: +10pt」「全問正解ボーナス: +50pt」「ヒヤリハット報告: +30pt」など。

---

### 3-2. `LevelMaster` テーブル

#### カラム定義

| カラム名 | 型 | NULL可 | デフォルト | 制約 | 説明 |
|---------|----|--------|-----------|------|------|
| level_id | bigserial | NOT NULL | - | PK | レベルID |
| level_name | varchar(50) | NOT NULL | - | UNIQUE | レベル名 |
| min_experience | int | NOT NULL | 0 | - | 最小経験値 |
| max_experience | int | NOT NULL | - | - | 最大経験値 |
| created_at | timestamptz | NOT NULL | now() | - | 作成日時 |

#### インデックス

- 自動: `PRIMARY KEY (level_id)`, `UNIQUE (level_name)`
- 任意:
  - `idx_level_master_min_max_exp (min_experience, max_experience)`：経験値からレベル判定

#### バリデーションルール

- **level_name**: 必須、一意
- **min_experience**: 必須、0以上
- **max_experience**: 必須、`max_experience > min_experience`
- レベル間で経験値レンジが重複しないことをアプリ側でチェック

#### シーダーデータ概要

- Lv1〜Lv5 など段階的なレベルレンジ。

---

### 3-3. `BadgeMaster` テーブル

#### カラム定義

| カラム名 | 型 | NULL可 | デフォルト | 制約 | 説明 |
|---------|----|--------|-----------|------|------|
| badge_id | bigserial | NOT NULL | - | PK | バッジID |
| badge_name | varchar(100) | NOT NULL | - | UNIQUE | バッジ名 |
| icon_path | varchar(255) | NULL | - | - | アイコンパス |
| condition_json | jsonb | NULL | - | - | 付与条件式 |
| created_at | timestamptz | NOT NULL | now() | - | 作成日時 |

#### インデックス

- 自動: `PRIMARY KEY (badge_id)`, `UNIQUE (badge_name)`

#### バリデーションルール

- **badge_name**: 必須、一意、1〜100文字
- **icon_path**: 任意、255文字以内、拡張子チェックなど簡易な形式検証
- **condition_json**: 任意、有効なJSON構造

#### シーダーデータ概要

- 「初回クイズクリア」「連続3日実施」「正答率80%以上」など。

---

### 3-4. `RankingScopeMaster` テーブル

#### カラム定義

| カラム名 | 型 | NULL可 | デフォルト | 制約 | 説明 |
|---------|----|--------|-----------|------|------|
| ranking_scope_id | bigserial | NOT NULL | - | PK | ランキングスコープID |
| scope_name | varchar(50) | NOT NULL | - | UNIQUE | スコープ名 |
| description | text | NULL | - | - | 説明 |
| created_at | timestamptz | NOT NULL | now() | - | 作成日時 |

#### インデックス

- 自動: `PRIMARY KEY (ranking_scope_id)`, `UNIQUE (scope_name)`

#### バリデーションルール

- **scope_name**: 必須、一意、`USER / TEAM / SITE` など定義済みのみに制限

#### シーダーデータ概要

- USER / TEAM / SITE の3スコープ。

---

## 4. 通知・承認・レポート・システムマスタ

### 4-1. `NotificationTemplate` テーブル

#### カラム定義

| カラム名 | 型 | NULL可 | デフォルト | 制約 | 説明 |
|---------|----|--------|-----------|------|------|
| notification_template_id | bigserial | NOT NULL | - | PK | 通知テンプレID |
| title_template | varchar(200) | NOT NULL | - | - | タイトルテンプレ |
| body_template | text | NOT NULL | - | - | 本文テンプレ |
| created_at | timestamptz | NOT NULL | now() | - | 作成日時 |

#### インデックス

- 自動: `PRIMARY KEY (notification_template_id)`
- 任意: `idx_notification_template_title (title_template)`

#### バリデーションルール

- **title_template / body_template**: 必須、プレースホルダー形式（`{{name}}` 等）を簡易チェック

#### シーダーデータ概要

- 本日のクイズ公開通知、未実施者通知など2〜3件。

---

### 4-2. `ReminderTemplate` テーブル

#### カラム定義

| カラム名 | 型 | NULL可 | デフォルト | 制約 | 説明 |
|---------|----|--------|-----------|------|------|
| reminder_template_id | bigserial | NOT NULL | - | PK | リマインダーテンプレID |
| title_template | varchar(200) | NOT NULL | - | - | タイトルテンプレ |
| body_template | text | NOT NULL | - | - | 本文テンプレ |
| timing_condition | text | NOT NULL | - | - | 送信タイミング条件 |
| created_at | timestamptz | NOT NULL | now() | - | 作成日時 |

#### インデックス

- 自動: `PRIMARY KEY (reminder_template_id)`

#### バリデーションルール

- **timing_condition**: 必須、内部フォーマット（例: `D0T-01:00` 等）に合致するか正規表現で検証

#### シーダーデータ概要

- 朝礼前リマインド用／締切前リマインド用など。

---

### 4-3. `ReportLayout` テーブル

#### カラム定義

| カラム名 | 型 | NULL可 | デフォルト | 制約 | 説明 |
|---------|----|--------|-----------|------|------|
| report_layout_id | bigserial | NOT NULL | - | PK | レポートレイアウトID |
| layout_name | varchar(100) | NOT NULL | - | UNIQUE | レイアウト名 |
| output_format | varchar(20) | NOT NULL | 'pdf' | - | 出力形式 |
| layout_config_json | jsonb | NOT NULL | - | - | レイアウト設定 |
| created_at | timestamptz | NOT NULL | now() | - | 作成日時 |

#### インデックス

- 自動: `PRIMARY KEY (report_layout_id)`, `UNIQUE (layout_name)`
- 任意: `idx_report_layout_output_format (output_format)`

#### バリデーションルール

- **output_format**: 必須、`pdf / csv / xlsx` 等の定義済みのみ
- **layout_config_json**: 必須、有効なJSON構造（項目定義などをスキーマチェック）

#### シーダーデータ概要

- 「個人結果サマリPDF」「現場別実施状況CSV」など。

---

### 4-4. `ApprovalStatusMaster` テーブル

#### カラム定義

| カラム名 | 型 | NULL可 | デフォルト | 制約 | 説明 |
|---------|----|--------|-----------|------|------|
| approval_status_id | bigserial | NOT NULL | - | PK | 承認ステータスID |
| status_name | varchar(50) | NOT NULL | - | UNIQUE | ステータス名 |
| description | text | NULL | - | - | 説明 |
| created_at | timestamptz | NOT NULL | now() | - | 作成日時 |

#### インデックス

- 自動: `PRIMARY KEY (approval_status_id)`, `UNIQUE (status_name)`

#### バリデーションルール

- **status_name**: 必須、一意、`PENDING / APPROVED / REJECTED` 等のみに制限

#### シーダーデータ概要

- PENDING / APPROVED / REJECTED の3状態。

---

### 4-5. `Config` テーブル

#### カラム定義

| カラム名 | 型 | NULL可 | デフォルト | 制約 | 説明 |
|---------|----|--------|-----------|------|------|
| config_key | varchar(100) | NOT NULL | - | PK | 設定キー |
| config_value | text | NOT NULL | - | - | 設定値 |
| description | text | NULL | - | - | 説明 |
| updated_at | timestamptz | NOT NULL | now() | - | 更新日時 |

#### インデックス

- 自動: `PRIMARY KEY (config_key)`

#### バリデーションルール

- **config_key**: 必須、1〜100文字、英大文字＋アンダースコアなどの形式
- **config_value**: 必須、キーごとに型（数値・真偽値等）をアプリ側で検証

#### シーダーデータ概要

- SESSION_TIMEOUT_MINUTES, QUIZ_EXECUTION_DEADLINE_HOURS, DATA_RETENTION_YEARS 等の初期値。

---

### 4-6. `LegalRegulationMaster` テーブル

#### カラム定義

| カラム名 | 型 | NULL可 | デフォルト | 制約 | 説明 |
|---------|----|--------|-----------|------|------|
| regulation_id | bigserial | NOT NULL | - | PK | 規制ID |
| regulation_name | varchar(200) | NOT NULL | - | UNIQUE | 法令名 |
| description | text | NULL | - | - | 説明 |
| created_at | timestamptz | NOT NULL | now() | - | 作成日時 |

#### インデックス

- 自動: `PRIMARY KEY (regulation_id)`, `UNIQUE (regulation_name)`

#### バリデーションルール

- **regulation_name**: 必須、一意、1〜200文字

#### シーダーデータ概要

- 「労働安全衛生法」「労働基準法」など代表的な規制。

---

※ トランザクション系テーブル（回答・セッション・ポイント履歴など）は別途拡張予定。本書はまずマスタテーブルの詳細設計にフォーカスしている。


