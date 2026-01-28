# 画面設計書：KY-Boost（仮）

## 1. 画面一覧表

### 公開ページ（認証不要）

| 画面ID | 画面名 | ルート | 説明 |
|--------|--------|--------|------|
| P-001 | トップ／ログイン選択画面 | `/` | QRログイン起点（F-001）、PINログイン起点（F-002）、シンプルな3ステップログイン導線（F-003） |
| P-002 | 利用規約・プライバシーポリシー画面 | `/terms`, `/privacy` | 法令対応用の静的ページ |
| P-003 | メンテナンス／サーバーエラー画面 | `/maintenance`, `/error` | 障害時やバージョン非対応時の案内 |

### 認証必須ページ（ログイン後）

#### 共通（全ロール）

| 画面ID | 画面名 | ルート | 説明 |
|--------|--------|--------|------|
| A-001 | ホーム／ロール別メニュー画面 | `/home` | 作業員・班長・現場監督ごとの機能入口、未同期件数表示（F-023）、ログイン状態保持（F-004） |

#### 現場作業員向け

| 画面ID | 画面名 | ルート | 説明 |
|--------|--------|--------|------|
| A-010 | クイズ開始／写真アップロード画面 | `/quiz/start` | 写真アップロード（F-010）、オフライン可否表示 |
| A-011 | AIクイズ自動生成待機画面 | `/quiz/generate/{quiz_id}` | 生成ステータス表示（F-011） |
| A-012 | クイズ回答画面 | `/quiz/{quiz_id}/answer` | 4択クイズ表示（F-012）、危険箇所マーキング表示（F-013）、回答選択・送信（F-014）、回答時間計測（F-016）、オフライン回答（F-020）、ローカル保存（F-021） |
| A-013 | クイズ結果・解説画面 | `/quiz/{quiz_id}/result` | 正解／不正解表示＋簡易解説（F-015）、ポイント反映・レベル表示（F-040, F-042, F-045） |
| A-020 | 学習履歴一覧画面 | `/history` | 過去1年分の履歴一覧（F-030）、履歴検索・フィルタ（F-034） |
| A-021 | 学習詳細・グラフ画面 | `/history/{history_id}` | 正答率推移グラフ（F-031）、実施日のカレンダー表示（F-033）、間違えた問題の再チャレンジ（F-032） |
| A-022 | ポイント・ランキング画面（個人ビュー） | `/points`, `/ranking` | 自分のポイント・バッジ・レベル（F-040, F-044, F-045） |
| A-023 | 通知・リマインダー一覧画面 | `/notifications` | リマインダー受信表示（F-074） |
| A-024 | オフライン・同期ステータス画面 | `/sync/status` | 未同期データ件数表示（F-023）、同期進行・完了状態（F-022, F-024） |

#### 班長向け

| 画面ID | 画面名 | ルート | 説明 |
|--------|--------|--------|------|
| A-030 | 班ダッシュボード画面 | `/leader/dashboard` | 班員一覧と実施状況（F-060）、班単位の実施率（F-061）、班員ごとの正答率・実施回数（F-062）、未実施者フィルタ（F-063） |
| A-031 | 通知・リマインダー送信画面 | `/leader/reminder/send` | 班員一覧から対象者選択（F-070）、個別リマインダー送信（F-071）、複数班員への一括送信（F-072） |
| A-032 | リマインダー送信履歴画面 | `/leader/reminder/history` | 送信履歴確認（F-073） |
| A-033 | 共有用ダッシュボード画面（共有モード） | `/leader/dashboard/share` | 班平均正答率・ポイント・ランキング表示（F-100, F-101）、実施率グラフ（F-102）、大きな文字・シンプルUIの共有表示（F-103） |

#### 現場監督向け

| 画面ID | 画面名 | ルート | 説明 |
|--------|--------|--------|------|
| A-040 | セッション一覧画面 | `/supervisor/sessions` | 実施中・過去セッション表示（F-064） |
| A-041 | セッション作成・編集画面 | `/supervisor/sessions/create` | 新規作成（F-050）、クイズ追加（F-051, F-018）、過去セッションのテンプレ再利用（F-052）、配信スケジュール設定（F-053）、参加対象（班・個人）指定（F-054） |
| A-042 | セッション実施コントロール画面 | `/supervisor/sessions/{session_id}/control` | セッション開始・終了操作（F-055）、参加者数・回答済人数表示（F-065）、回答中・未回答者一覧（F-066）、全体回答進捗バー（F-067）、異常回答時間・未実施者アラート（F-068） |
| A-050 | 承認待ちセッション一覧画面 | `/supervisor/approvals/pending` | 承認待ち一覧（F-090）、チェックボックスで複数選択（F-091） |
| A-051 | セッション一括承認画面 | `/supervisor/approvals/bulk` | 一括承認（F-092）、承認コメントテンプレ使用（F-093）、電子署名一括適用（F-094） |
| A-060 | レポート・エビデンス生成画面 | `/supervisor/reports/generate` | 承認済みセッションからPDFワンクリック生成（F-080）、PDFへ実施日時・参加者一覧・回答ログ出力（F-081）、電子署名埋め込み（F-082）、改ざん検知情報出力（F-083）、複数セッションPDF一括生成（F-084） |
| A-061 | 詳細レポート出力画面 | `/supervisor/reports/detailed` | 現場別・日別レポート（F-085）、実施状況・正答率・ヒヤリハット状況レポート（F-086）、CSV/Excelエクスポート（F-087） |
| A-062 | 比較ダッシュボード画面 | `/supervisor/dashboard/compare` | 現場間・期間間の比較グラフ表示（F-104） |

---

## 2. 画面遷移図

```mermaid
graph TD

    %% ======================
    %% 公開ページ
    %% ======================
    subgraph Public[公開ページ（認証不要）]
        P001[ P-001 トップ／ログイン選択<br/>・QRログイン起点（F-001）<br/>・PINログイン起点（F-002）<br/>・シンプル3ステップ導線（F-003） ]
        P002[ P-002 利用規約・プライバシーポリシー ]
        P003[ P-003 メンテナンス／サーバーエラー ]
    end

    %% ======================
    %% 認証後 共通
    %% ======================
    subgraph Auth[認証必須ページ（ログイン後）]
        A001[ A-001 ホーム／ロール別メニュー<br/>・作業員／班長／現場監督メニュー<br/>・未同期件数表示（F-023） ]

        %% ---------- 現場作業員 ----------
        subgraph Worker[現場作業員向け]
            A010[ A-010 クイズ開始／写真アップロード<br/>・写真アップロード（F-010）<br/>・オフライン可否表示 ]
            A011[ A-011 AIクイズ自動生成待機<br/>・生成ステータス表示（F-011） ]
            A012[ A-012 クイズ回答<br/>・4択表示（F-012）<br/>・危険箇所マーキング（F-013）<br/>・回答送信（F-014）<br/>・回答時間計測（F-016）<br/>・オフライン回答保存（F-020, F-021） ]
            A013[ A-013 クイズ結果・解説<br/>・正解表示＋解説（F-015）<br/>・ポイント・レベル表示（F-040, F-042, F-045） ]

            A020[ A-020 学習履歴一覧<br/>・1年分履歴（F-030）<br/>・検索・フィルタ（F-034） ]
            A021[ A-021 学習詳細・グラフ<br/>・正答率推移グラフ（F-031）<br/>・カレンダー（F-033）<br/>・再チャレンジ（F-032） ]

            A022[ A-022 ポイント・ランキング（個人）<br/>・ポイント・バッジ・レベル（F-040, F-044, F-045） ]
            A023[ A-023 通知・リマインダー一覧<br/>・リマインダー表示（F-074） ]
            A024[ A-024 オフライン・同期ステータス<br/>・未同期件数（F-023）<br/>・同期状態（F-022, F-024） ]
        end

        %% ---------- 班長 ----------
        subgraph Leader[班長向け]
            A030[ A-030 班ダッシュボード<br/>・班員一覧・実施状況（F-060）<br/>・班実施率（F-061）<br/>・個人正答率・回数（F-062）<br/>・未実施者フィルタ（F-063） ]
            A031[ A-031 通知・リマインダー送信<br/>・班員選択（F-070）<br/>・個別／一括送信（F-071, F-072） ]
            A032[ A-032 リマインダー送信履歴<br/>・送信履歴確認（F-073） ]
            A033[ A-033 共有用ダッシュボード<br/>・班平均正答率・ポイント（F-100, F-101）<br/>・実施率グラフ（F-102）<br/>・共有モードUI（F-103） ]
        end

        %% ---------- 現場監督 ----------
        subgraph Supervisor[現場監督向け]
            A040[ A-040 セッション一覧<br/>・実施中／過去セッション（F-064） ]
            A041[ A-041 セッション作成・編集<br/>・新規作成（F-050）<br/>・クイズ追加（F-051, F-018）<br/>・テンプレ再利用（F-052）<br/>・配信スケジュール（F-053）<br/>・参加対象指定（F-054） ]
            A042[ A-042 セッション実施コントロール<br/>・開始・終了（F-055）<br/>・参加者数・回答済人数（F-065）<br/>・回答中／未回答一覧（F-066）<br/>・進捗バー（F-067）<br/>・異常時間・未実施アラート（F-068） ]

            A050[ A-050 承認待ちセッション一覧<br/>・承認待ち一覧（F-090）<br/>・複数選択（F-091） ]
            A051[ A-051 セッション一括承認<br/>・一括承認（F-092）<br/>・承認コメントテンプレ（F-093）<br/>・電子署名一括適用（F-094） ]

            A060[ A-060 レポート・エビデンス生成<br/>・PDFワンクリック生成（F-080）<br/>・日時・参加者・ログ出力（F-081）<br/>・電子署名埋め込み（F-082）<br/>・改ざん検知情報（F-083）<br/>・複数PDF一括生成（F-084） ]
            A061[ A-061 詳細レポート出力<br/>・現場別・日別レポート（F-085）<br/>・実施・正答率・ヒヤリハット（F-086）<br/>・CSV/Excel出力（F-087） ]
            A062[ A-062 比較ダッシュボード<br/>・現場間・期間間の比較グラフ（F-104） ]
        end
    end

    %% ======================
    %% 公開 → 認証後 遷移
    %% ======================
    P001 -->|QRログイン成功| A001
    P001 -->|PINログイン成功| A001
    P001 -->|利用規約リンク| P002
    P001 -->|障害発生時| P003

    P002 -->|戻る| P001
    P003 -->|再試行／復旧後| P001

    %% ======================
    %% ホーム → 各機能入口
    %% ======================
    A001 -->|作業員メニュー| A010
    A001 -->|作業員メニュー| A020
    A001 -->|作業員メニュー| A022
    A001 -->|作業員メニュー| A023
    A001 -->|作業員メニュー| A024

    A001 -->|班長メニュー| A030
    A001 -->|班長メニュー| A031
    A001 -->|班長メニュー| A033

    A001 -->|現場監督メニュー| A040
    A001 -->|現場監督メニュー| A050
    A001 -->|現場監督メニュー| A060
    A001 -->|現場監督メニュー| A062

    %% ======================
    %% 現場作業員フロー
    %% ======================
    A010 -->|写真アップロード| A011
    A011 -->|AIクイズ生成完了| A012
    A012 -->|回答送信| A013
    A013 -->|次のクイズ| A010
    A013 -->|ホームへ| A001

    A020 -->|履歴選択| A021
    A021 -->|再チャレンジ開始| A012
    A021 -->|一覧へ戻る| A020

    A022 -->|ホームへ| A001
    A023 -->|通知からクイズ開始| A010
    A023 -->|ホームへ| A001
    A024 -->|同期実行| A024
    A024 -->|ホームへ| A001

    %% ======================
    %% 班長フロー
    %% ======================
    A030 -->|リマインダー送信へ| A031
    A030 -->|共有表示へ| A033

    A031 -->|送信実行| A032
    A031 -->|班ダッシュボードへ戻る| A030
    A032 -->|詳細確認後戻る| A031

    A033 -->|通常表示に戻る| A030

    %% ======================
    %% 現場監督フロー
    %% ======================
    A040 -->|新規セッション作成| A041
    A040 -->|セッション選択して実施管理| A042
    A040 -->|レポート生成| A060
    A040 -->|比較ダッシュボードへ| A062

    A041 -->|保存／一覧へ戻る| A040
    A042 -->|実施終了後一覧へ| A040

    A050 -->|セッション選択して承認| A051
    A051 -->|承認完了後| A050

    A060 -->|詳細レポートへ| A061
    A061 -->|レポート条件変更／再出力| A061
    A061 -->|一覧・他レポートへ| A060

    A062 -->|条件変更／再表示| A062
    A062 -->|一覧・他レポートへ| A040

    %% ======================
    %% エラー遷移（例）
    %% ======================
    A010 -->|重大エラー| P003
    A012 -->|通信エラー時（復旧不可）| P003
```

---

## 3. アクセス権限マトリックス

| 画面ID | 画面名 | ゲスト | 現場作業員 | 班長 | 現場監督 |
|--------|--------|--------|-----------|------|----------|
| **公開ページ（認証不要）** |
| P-001 | トップ／ログイン選択 | ✅ | ✅ | ✅ | ✅ |
| P-002 | 利用規約・プライバシーポリシー | ✅ | ✅ | ✅ | ✅ |
| P-003 | メンテナンス／サーバーエラー | ✅ | ✅ | ✅ | ✅ |
| **認証必須ページ（ログイン後）** |
| **共通（全ロール）** |
| A-001 | ホーム／ロール別メニュー | ❌ | ✅ | ✅ | ✅ |
| **現場作業員向け** |
| A-010 | クイズ開始／写真アップロード | ❌ | ✅ | ❌ | ❌ |
| A-011 | AIクイズ自動生成待機 | ❌ | ✅ | ❌ | ❌ |
| A-012 | クイズ回答 | ❌ | ✅ | ❌ | ❌ |
| A-013 | クイズ結果・解説 | ❌ | ✅ | ❌ | ❌ |
| A-020 | 学習履歴一覧 | ❌ | ✅（自分のみ） | ❌ | ❌ |
| A-021 | 学習詳細・グラフ | ❌ | ✅（自分のみ） | ❌ | ❌ |
| A-022 | ポイント・ランキング（個人） | ❌ | ✅（自分のみ） | ❌ | ❌ |
| A-023 | 通知・リマインダー一覧 | ❌ | ✅（自分のみ） | ❌ | ❌ |
| A-024 | オフライン・同期ステータス | ❌ | ✅（自分のみ） | ❌ | ❌ |
| **班長向け** |
| A-030 | 班ダッシュボード | ❌ | ❌ | ✅（自分の班のみ） | ❌ |
| A-031 | 通知・リマインダー送信 | ❌ | ❌ | ✅（自分の班のみ） | ❌ |
| A-032 | リマインダー送信履歴 | ❌ | ❌ | ✅（自分の班のみ） | ❌ |
| A-033 | 共有用ダッシュボード | ❌ | ❌ | ✅（自分の班のみ） | ❌ |
| **現場監督向け** |
| A-040 | セッション一覧 | ❌ | ❌ | ❌ | ✅（担当現場のみ） |
| A-041 | セッション作成・編集 | ❌ | ❌ | ❌ | ✅（担当現場のみ） |
| A-042 | セッション実施コントロール | ❌ | ❌ | ❌ | ✅（担当現場のみ） |
| A-050 | 承認待ちセッション一覧 | ❌ | ❌ | ❌ | ✅（担当現場のみ） |
| A-051 | セッション一括承認 | ❌ | ❌ | ❌ | ✅（担当現場のみ） |
| A-060 | レポート・エビデンス生成 | ❌ | ❌ | ❌ | ✅（担当現場のみ） |
| A-061 | 詳細レポート出力 | ❌ | ❌ | ❌ | ✅（担当現場のみ） |
| A-062 | 比較ダッシュボード | ❌ | ❌ | ❌ | ✅（担当現場のみ） |

### 権限の補足説明

- **現場作業員**: 自分のデータのみアクセス可能
- **班長**: 自分の班の班員データにアクセス可能（自分の個人データも閲覧可能）
- **現場監督**: 担当現場の全データにアクセス可能（必要に応じて全現場も可）

---

## 4. ルーティング一覧

### 公開ページ（認証不要）

| 画面ID | ルートパス | HTTPメソッド | ルート名 | ミドルウェア |
|--------|-----------|-------------|---------|------------|
| P-001 | `/` | GET | `public.top` | - |
| P-001 | `/login/qr` | GET, POST | `public.login_qr` | - |
| P-001 | `/login/pin` | GET, POST | `public.login_pin` | - |
| P-002 | `/terms` | GET | `public.terms` | - |
| P-002 | `/privacy` | GET | `public.privacy` | - |
| P-003 | `/maintenance` | GET | `public.maintenance` | - |
| P-003 | `/error` | GET | `public.error` | - |

### 認証必須ページ（ログイン後）

#### 共通（全ロール）

| 画面ID | ルートパス | HTTPメソッド | ルート名 | ミドルウェア |
|--------|-----------|-------------|---------|------------|
| A-001 | `/home` | GET | `auth.home` | `auth`, `session_expiry` |
| A-001 | `/logout` | POST | `auth.logout` | `auth` |

#### 現場作業員向け

| 画面ID | ルートパス | HTTPメソッド | ルート名 | ミドルウェア |
|--------|-----------|-------------|---------|------------|
| A-010 | `/quiz/start` | GET | `worker.quiz_start` | `auth`, `rbac`, `data_scope` |
| A-010 | `/quiz/upload` | POST | `worker.quiz_upload` | `auth`, `rbac`, `data_scope`, `offline_check` |
| A-011 | `/quiz/generate/{quiz_id}` | GET | `worker.quiz_generate` | `auth`, `rbac`, `data_scope` |
| A-011 | `/quiz/generate/{quiz_id}/status` | GET | `worker.quiz_generate_status` | `auth`, `rbac`, `data_scope` |
| A-012 | `/quiz/{quiz_id}/answer` | GET | `worker.quiz_answer` | `auth`, `rbac`, `data_scope`, `offline_check` |
| A-012 | `/quiz/{quiz_id}/submit` | POST | `worker.quiz_submit` | `auth`, `rbac`, `data_scope`, `offline_check` |
| A-013 | `/quiz/{quiz_id}/result` | GET | `worker.quiz_result` | `auth`, `rbac`, `data_scope` |
| A-020 | `/history` | GET | `worker.history_list` | `auth`, `rbac`, `data_scope` |
| A-020 | `/history/search` | GET | `worker.history_search` | `auth`, `rbac`, `data_scope` |
| A-021 | `/history/{history_id}` | GET | `worker.history_detail` | `auth`, `rbac`, `data_scope` |
| A-021 | `/history/{history_id}/retry` | POST | `worker.history_retry` | `auth`, `rbac`, `data_scope` |
| A-022 | `/points` | GET | `worker.points` | `auth`, `rbac`, `data_scope` |
| A-022 | `/ranking` | GET | `worker.ranking` | `auth`, `rbac`, `data_scope` |
| A-023 | `/notifications` | GET | `worker.notifications` | `auth`, `rbac`, `data_scope` |
| A-023 | `/notifications/{notification_id}/read` | POST | `worker.notification_read` | `auth`, `rbac`, `data_scope` |
| A-024 | `/sync/status` | GET | `worker.sync_status` | `auth`, `rbac`, `data_scope` |
| A-024 | `/sync/execute` | POST | `worker.sync_execute` | `auth`, `rbac`, `data_scope` |

#### 班長向け

| 画面ID | ルートパス | HTTPメソッド | ルート名 | ミドルウェア |
|--------|-----------|-------------|---------|------------|
| A-030 | `/leader/dashboard` | GET | `leader.dashboard` | `auth`, `rbac`, `data_scope` |
| A-030 | `/leader/members` | GET | `leader.members` | `auth`, `rbac`, `data_scope` |
| A-030 | `/leader/members/filter` | GET | `leader.members_filter` | `auth`, `rbac`, `data_scope` |
| A-031 | `/leader/reminder/send` | GET, POST | `leader.reminder_send` | `auth`, `rbac`, `data_scope` |
| A-031 | `/leader/reminder/send/bulk` | POST | `leader.reminder_send_bulk` | `auth`, `rbac`, `data_scope` |
| A-032 | `/leader/reminder/history` | GET | `leader.reminder_history` | `auth`, `rbac`, `data_scope` |
| A-033 | `/leader/dashboard/share` | GET | `leader.dashboard_share` | `auth`, `rbac`, `data_scope` |

#### 現場監督向け

| 画面ID | ルートパス | HTTPメソッド | ルート名 | ミドルウェア |
|--------|-----------|-------------|---------|------------|
| A-040 | `/supervisor/sessions` | GET | `supervisor.sessions` | `auth`, `rbac`, `data_scope` |
| A-041 | `/supervisor/sessions/create` | GET, POST | `supervisor.session_create` | `auth`, `rbac`, `data_scope` |
| A-041 | `/supervisor/sessions/{session_id}/edit` | GET, PUT | `supervisor.session_edit` | `auth`, `rbac`, `data_scope` |
| A-041 | `/supervisor/sessions/{session_id}/quizzes` | POST, DELETE | `supervisor.session_quizzes` | `auth`, `rbac`, `data_scope` |
| A-041 | `/supervisor/sessions/template/{template_id}` | GET | `supervisor.session_template` | `auth`, `rbac`, `data_scope` |
| A-042 | `/supervisor/sessions/{session_id}/control` | GET | `supervisor.session_control` | `auth`, `rbac`, `data_scope` |
| A-042 | `/supervisor/sessions/{session_id}/start` | POST | `supervisor.session_start` | `auth`, `rbac`, `data_scope` |
| A-042 | `/supervisor/sessions/{session_id}/end` | POST | `supervisor.session_end` | `auth`, `rbac`, `data_scope` |
| A-042 | `/supervisor/sessions/{session_id}/progress` | GET | `supervisor.session_progress` | `auth`, `rbac`, `data_scope` |
| A-050 | `/supervisor/approvals/pending` | GET | `supervisor.approvals_pending` | `auth`, `rbac`, `data_scope` |
| A-051 | `/supervisor/approvals/bulk` | POST | `supervisor.approvals_bulk` | `auth`, `rbac`, `data_scope`, `audit_log` |
| A-060 | `/supervisor/reports/generate` | GET, POST | `supervisor.reports_generate` | `auth`, `rbac`, `data_scope` |
| A-060 | `/supervisor/reports/generate/bulk` | POST | `supervisor.reports_generate_bulk` | `auth`, `rbac`, `data_scope` |
| A-060 | `/supervisor/reports/{report_id}/download` | GET | `supervisor.report_download` | `auth`, `rbac`, `data_scope` |
| A-061 | `/supervisor/reports/detailed` | GET, POST | `supervisor.reports_detailed` | `auth`, `rbac`, `data_scope` |
| A-061 | `/supervisor/reports/export` | POST | `supervisor.reports_export` | `auth`, `rbac`, `data_scope` |
| A-062 | `/supervisor/dashboard/compare` | GET | `supervisor.dashboard_compare` | `auth`, `rbac`, `data_scope` |

### ミドルウェア説明

| ミドルウェア名 | 説明 |
|--------------|------|
| `auth` | 認証チェック（セッション/トークン検証） |
| `session_expiry` | セッション有効期限チェック（30分） |
| `rbac` | ロールベースアクセス制御 |
| `data_scope` | データスコープ制限（自分のデータ/班のデータ/現場のデータ） |
| `offline_check` | オフライン環境対応チェック |
| `audit_log` | 監査ログ記録（重要操作） |

---

## 5. ミドルウェア構成

### ミドルウェア実行順序

```
1. エラーハンドリング（P-003表示判定）
2. 認証ミドルウェア（セッション検証）
3. セッション有効期限ミドルウェア（タイムアウトチェック）
4. 認可ミドルウェア（ロールチェック）
5. データスコープミドルウェア（データ範囲制限）
6. オフラインチェックミドルウェア（通信状態）
7. 監査ログミドルウェア（ログ記録）
8. リクエスト処理
```

### 各ミドルウェアの役割

1. **認証ミドルウェア（Authentication Middleware）**
   - セッション/トークン検証
   - ログイン状態保持（30分）チェック
   - 未認証ユーザーはP-001へリダイレクト

2. **認可ミドルウェア（Authorization Middleware）**
   - ロールベースアクセス制御（RBAC）
   - ユーザーロール取得
   - 画面IDとロールのマッピングチェック
   - 権限なしは403エラーまたはホームへリダイレクト

3. **データスコープミドルウェア（Data Scope Middleware）**
   - データアクセス範囲の制限
   - 現場作業員: 自分のuser_idのみ
   - 班長: 自分の班の班員データのみ
   - 現場監督: 担当現場のデータのみ
   - クエリパラメータに自動フィルタ追加

4. **オフラインチェックミドルウェア（Offline Check Middleware）**
   - 通信状態チェック
   - オフライン時はローカルストレージ使用
   - 同期フラグ設定

5. **セッション有効期限ミドルウェア（Session Expiry Middleware）**
   - セッション管理
   - 最終アクセス時刻記録
   - 30分経過で自動ログアウト
   - 警告表示（残り5分）

6. **監査ログミドルウェア（Audit Log Middleware）**
   - アクセスログ記録
   - 画面アクセス記録
   - 重要操作（承認、レポート生成等）の記録
   - タイムスタンプ・ユーザー情報記録

---

## 6. 補足事項

### ルーティング命名規則

- 公開ページ: `public.{機能名}`
- 認証必須ページ: `auth.{機能名}`
- 現場作業員向け: `worker.{機能名}`
- 班長向け: `leader.{機能名}`
- 現場監督向け: `supervisor.{機能名}`

### データスコープの詳細

- **現場作業員**: 自分のuser_idでフィルタされたデータのみアクセス可能
- **班長**: 自分の班（team_id）に所属する班員のデータにアクセス可能
- **現場監督**: 担当現場（site_id）の全データにアクセス可能

### エラーハンドリング

- 認証エラー: P-001（ログイン画面）へリダイレクト
- 認可エラー: 403エラーまたはA-001（ホーム）へリダイレクト
- サーバーエラー: P-003（エラー画面）へリダイレクト
- メンテナンス中: P-003（メンテナンス画面）へリダイレクト

