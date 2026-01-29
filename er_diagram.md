## KY-Boost（仮）ER図（Mermaid）

```mermaid
erDiagram
    %% ============================================
    %% エンティティ定義
    %% ============================================

    User {
        int user_id PK
        string name
        string email
        string password_hash
        int role_id FK
        int team_id FK
        int site_id FK
        string account_status
        datetime created_at
        datetime updated_at
    }

    Role {
        int role_id PK
        string role_name
        string description
        datetime created_at
    }

    Team {
        int team_id PK
        string team_name
        int site_id FK
        int leader_user_id FK
        datetime created_at
    }

    Site {
        int site_id PK
        string site_name
        string location
        string company_name
        datetime created_at
    }

    QuizTemplate {
        int quiz_template_id PK
        string title
        string description
        datetime created_at
    }

    QuestionTemplate {
        int question_template_id PK
        string question_text
        string options_json
        int correct_answer
        string explanation
        datetime created_at
    }

    SessionTemplate {
        int session_template_id PK
        string template_name
        string description
        datetime created_at
    }

    HazardCategory {
        int hazard_category_id PK
        string category_name
        string description
        datetime created_at
    }

    PointRule {
        int point_rule_id PK
        string rule_name
        string event_type
        int points
        string conditions_json
        datetime created_at
    }

    LevelMaster {
        int level_id PK
        string level_name
        int min_experience
        int max_experience
        datetime created_at
    }

    BadgeMaster {
        int badge_id PK
        string badge_name
        string icon_path
        string condition_json
        datetime created_at
    }

    RankingScopeMaster {
        int ranking_scope_id PK
        string scope_name
        string description
        datetime created_at
    }

    NotificationTemplate {
        int notification_template_id PK
        string title_template
        string body_template
        datetime created_at
    }

    ReminderTemplate {
        int reminder_template_id PK
        string title_template
        string body_template
        string timing_condition
        datetime created_at
    }

    ReportLayout {
        int report_layout_id PK
        string layout_name
        string output_format
        string layout_config_json
        datetime created_at
    }

    ApprovalStatusMaster {
        int approval_status_id PK
        string status_name
        string description
        datetime created_at
    }

    Config {
        string config_key PK
        string config_value
        string description
        datetime updated_at
    }

    LegalRegulationMaster {
        int regulation_id PK
        string regulation_name
        string description
        datetime created_at
    }

    LoginSession {
        int session_id PK
        int user_id FK
        string login_method
        string client_info
        datetime started_at
        datetime expires_at
        datetime created_at
    }

    AuditLog {
        int audit_log_id PK
        int user_id FK
        string operation_type
        string target_resource
        string details_json
        datetime created_at
    }

    AccessLog {
        int access_log_id PK
        int user_id FK
        string url
        string method
        int response_code
        int duration_ms
        datetime created_at
    }

    Photo {
        int photo_id PK
        int user_id FK
        int site_id FK
        string file_path
        datetime taken_at
        datetime uploaded_at
    }

    GeneratedQuiz {
        int quiz_id PK
        int photo_id FK
        int quiz_template_id FK
        int session_id FK
        string title
        datetime generated_at
        datetime created_at
    }

    Question {
        int question_id PK
        int quiz_id FK
        int question_template_id FK
        string question_text
        string options_json
        int correct_answer
        datetime created_at
    }

    Answer {
        int answer_id PK
        int user_id FK
        int question_id FK
        int selected_option
        boolean is_correct
        int answer_time_seconds
        datetime answered_at
    }

    OfflineAnswer {
        int offline_answer_id PK
        int user_id FK
        int question_id FK
        int selected_option
        datetime saved_at
        datetime synced_at
    }

    SyncJob {
        int sync_job_id PK
        int user_id FK
        string job_type
        string status
        int record_count
        datetime started_at
        datetime completed_at
    }

    LearningHistory {
        int learning_history_id PK
        int user_id FK
        int session_id FK
        int total_questions
        int correct_answers
        float correct_rate
        datetime completed_at
    }

    QuizSession {
        int session_id PK
        int site_id FK
        int team_id FK
        int created_by_user_id FK
        int session_template_id FK
        string session_name
        string status
        datetime start_date
        datetime end_date
        datetime created_at
    }

    SessionParticipant {
        int session_participant_id PK
        int session_id FK
        int user_id FK
        string participation_type
        string invitation_status
        datetime created_at
    }

    SessionProgress {
        int session_progress_id PK
        int session_id FK
        int user_id FK
        string completion_status
        int answered_count
        float correct_rate
        datetime last_answered_at
        datetime created_at
    }

    Alert {
        int alert_id PK
        int user_id FK
        int session_id FK
        string alert_type
        string message
        string status
        datetime occurred_at
    }

    ReminderSendHistory {
        int reminder_send_id PK
        int sender_user_id FK
        int reminder_template_id FK
        int target_user_id FK
        string send_result
        datetime sent_at
    }

    Notification {
        int notification_id PK
        int user_id FK
        int session_id FK
        int notification_template_id FK
        string title
        string body
        boolean is_read
        datetime sent_at
        datetime read_at
    }

    PointTransaction {
        int point_tx_id PK
        int user_id FK
        int point_rule_id FK
        int points
        string reason
        datetime created_at
    }

    UserLevelStatus {
        int user_level_status_id PK
        int user_id FK
        int level_id FK
        int experience_points
        datetime updated_at
    }

    UserBadge {
        int user_badge_id PK
        int user_id FK
        int badge_id FK
        datetime awarded_at
        string achievement_condition
    }

    RankingSnapshot {
        int ranking_snapshot_id PK
        int user_id FK
        int ranking_scope_id FK
        int rank
        int score
        datetime snapshot_date
    }

    Approval {
        int approval_id PK
        int session_id FK
        int approver_user_id FK
        int approval_status_id FK
        string comment
        string digital_signature
        string hash_value
        datetime approved_at
    }

    Report {
        int report_id PK
        int session_id FK
        int site_id FK
        int report_layout_id FK
        int regulation_id FK
        string file_path
        string output_format
        datetime generated_at
    }

    NearMissReport {
        int near_miss_id PK
        int user_id FK
        int site_id FK
        int hazard_category_id FK
        datetime occurred_at
        string location
        string description
        datetime reported_at
    }

    IncidentReport {
        int incident_id PK
        int user_id FK
        int site_id FK
        string severity
        string damage_description
        string countermeasure
        datetime occurred_at
        datetime reported_at
    }

    QuizTemplateQuestion {
        int quiz_template_question_id PK
        int quiz_template_id FK
        int question_template_id FK
        int display_order
        datetime created_at
    }

    SessionTemplateQuiz {
        int session_template_quiz_id PK
        int session_template_id FK
        int quiz_template_id FK
        int display_order
        datetime created_at
    }

    QuestionTemplateHazard {
        int question_template_hazard_id PK
        int question_template_id FK
        int hazard_category_id FK
        datetime created_at
    }

    QuestionHazard {
        int question_hazard_id PK
        int question_id FK
        int hazard_category_id FK
        datetime created_at
    }

    %% ============================================
    %% リレーションシップ定義
    %% （削除制約・UNIQUEはコメントで補足）
    %% ============================================

    %% --- 1対1 ---
    %% UserLevelStatus.user_id → User.user_id (ON DELETE CASCADE, UNIQUE)
    User ||--|| UserLevelStatus : "has_level_status"
    %% Team.leader_user_id → User.user_id (ON DELETE SET NULL, nullable)
    Team ||--o| User : "leader"

    %% --- 1対多：ユーザー・組織系マスタ ---
    Role ||--o{ User : "has_users"
    Team ||--o{ User : "has_members"
    Site ||--o{ User : "has_users"
    Site ||--o{ Team : "has_teams"

    %% --- 1対多：コンテンツ・教育素材マスタ ---
    QuestionTemplate ||--o{ Question : "generates_questions"
    HazardCategory ||--o{ QuestionTemplateHazard : "has_qt_links"
    HazardCategory ||--o{ QuestionHazard : "has_q_links"

    %% --- 1対多：ゲーミフィケーションマスタ・実績系 ---
    PointRule ||--o{ PointTransaction : "rule_points"
    User ||--o{ PointTransaction : "user_points"
    LevelMaster ||--o{ UserLevelStatus : "level_states"
    BadgeMaster ||--o{ UserBadge : "badge_history"
    User ||--o{ UserBadge : "user_badges"
    RankingScopeMaster ||--o{ RankingSnapshot : "scope_rankings"
    User ||--o{ RankingSnapshot : "user_rankings"

    %% --- 1対多：ログイン・セッション系 ---
    User ||--o{ LoginSession : "login_sessions"
    User ||--o{ AuditLog : "audit_logs"
    User ||--o{ AccessLog : "access_logs"

    %% --- 1対多：クイズ・学習系 ---
    User ||--o{ Photo : "photos"
    Site ||--o{ Photo : "site_photos"
    Photo ||--o{ GeneratedQuiz : "from_photo"
    QuizTemplate ||--o{ GeneratedQuiz : "from_template"
    QuizSession ||--o{ GeneratedQuiz : "session_quizzes"
    GeneratedQuiz ||--o{ Question : "questions"
    Question ||--o{ Answer : "answers"
    User ||--o{ Answer : "user_answers"
    User ||--o{ OfflineAnswer : "offline_answers"
    Question ||--o{ OfflineAnswer : "offline_q_answers"
    User ||--o{ SyncJob : "sync_jobs"
    User ||--o{ LearningHistory : "learning_histories"
    QuizSession ||--o{ LearningHistory : "session_histories"

    %% --- 1対多：セッション・進捗管理系 ---
    Site ||--o{ QuizSession : "site_sessions"
    Team ||--o{ QuizSession : "team_sessions"
    User ||--o{ QuizSession : "created_sessions"
    SessionTemplate ||--o{ QuizSession : "template_sessions"
    QuizSession ||--o{ SessionParticipant : "participants"
    User ||--o{ SessionParticipant : "session_participations"
    QuizSession ||--o{ SessionProgress : "progresses"
    User ||--o{ SessionProgress : "user_progresses"
    QuizSession ||--o{ Alert : "alerts"
    User ||--o{ Alert : "user_alerts"

    %% --- 1対多：通知・リマインダー系 ---
    %% 送信者
    User ||--o{ ReminderSendHistory : "sent_reminders"
    ReminderTemplate ||--o{ ReminderSendHistory : "template_sends"
    %% 対象ユーザー（target_user_id）
    User ||--o{ ReminderSendHistory : "reminder_targets"

    User ||--o{ Notification : "notifications"
    QuizSession ||--o{ Notification : "session_notifications"
    NotificationTemplate ||--o{ Notification : "template_notifications"

    %% --- 1対多：承認・レポート系 ---
    ApprovalStatusMaster ||--o{ Approval : "status_approvals"
    QuizSession ||--o{ Approval : "session_approvals"
    User ||--o{ Approval : "user_approvals"
    ReportLayout ||--o{ Report : "layout_reports"
    QuizSession ||--o{ Report : "session_reports"
    Site ||--o{ Report : "site_reports"
    LegalRegulationMaster ||--o{ Report : "regulation_reports"

    %% --- 1対多：リスク・インシデント系 ---
    User ||--o{ NearMissReport : "near_miss_reports"
    Site ||--o{ NearMissReport : "site_near_misses"
    HazardCategory ||--o{ NearMissReport : "categorized_near_misses"
    User ||--o{ IncidentReport : "incident_reports"
    Site ||--o{ IncidentReport : "site_incidents"

    %% --- 多対多：中間テーブル経由 ---
    %% QuizTemplate ↔ QuestionTemplate （中間: QuizTemplateQuestion）
    %% QuizTemplateQuestion: UNIQUE (quiz_template_id, question_template_id)
    QuizTemplate ||--o{ QuizTemplateQuestion : "contains_qt"
    QuestionTemplate ||--o{ QuizTemplateQuestion : "used_in_quiz"

    %% SessionTemplate ↔ QuizTemplate （中間: SessionTemplateQuiz）
    %% SessionTemplateQuiz: UNIQUE (session_template_id, quiz_template_id)
    SessionTemplate ||--o{ SessionTemplateQuiz : "contains_quiz"
    QuizTemplate ||--o{ SessionTemplateQuiz : "used_in_session"

    %% QuestionTemplate ↔ HazardCategory （中間: QuestionTemplateHazard）
    %% QuestionTemplateHazard: UNIQUE (question_template_id, hazard_category_id)
    QuestionTemplate ||--o{ QuestionTemplateHazard : "qt_hazards"
    HazardCategory ||--o{ QuestionTemplateHazard : "hazard_qts"

    %% Question ↔ HazardCategory （中間: QuestionHazard）
    %% QuestionHazard: UNIQUE (question_id, hazard_category_id)
    Question ||--o{ QuestionHazard : "q_hazards"
    HazardCategory ||--o{ QuestionHazard : "hazard_qs"

    %% QuizSession ↔ User （中間: SessionParticipant）
    %% SessionParticipant: UNIQUE (session_id, user_id)
    QuizSession ||--o{ SessionParticipant : "sp_participants"
    User ||--o{ SessionParticipant : "sp_sessions"
```


