## リレーションシップ設計：KY-Boost（仮）

本ファイルでは、`entities.md` で定義したエンティティ間のリレーションシップを、

- **1対1（One-to-One）**
- **1対多（One-to-Many）**
- **多対多（Many-to-Many + 中間テーブル）**

に分類し、**外部キー／削除制約（ON DELETE）／複合ユニーク制約**を整理する。

---

## 1. 共通方針

- **外部キー命名**: 原則 `参照先テーブル名_id`（例: `user_id`, `site_id`）
- **削除制約の基本方針**
  - **RESTRICT / NO ACTION**: エビデンス・履歴として残すべきトランザクション（回答、学習履歴、承認、レポート、各種報告 など）
  - **CASCADE**: 親と完全に運命共同体の一時的・付随的データ（セッション参加者、進捗、通知キュー等）
  - **SET NULL**: 親削除後も子レコード自体は残すが、参照は切りたい場合（ログのユーザー参照、班長参照など）
- **複合ユニーク制約**: 多対多の中間テーブルなどで「同一ペアの重複登録」を防ぐために設定

---

## 2. 1対1（One-to-One）リレーションシップ

### 2-1. 1対1 一覧

| 親エンティティ | 子エンティティ | 関係種別 | 外部キー定義 | 削除制約 (ON DELETE) | 複合ユニーク制約 |
|----------------|----------------|----------|--------------|----------------------|------------------|
| User | UserLevelStatus | 1対1（User 1 : 1 LevelStatus） | `UserLevelStatus.user_id` → `User.user_id`（NOT NULL, UNIQUE） | CASCADE（ユーザー削除時に最新レベル状態も削除） | `UNIQUE (user_id)` |
| Team | User（班長） | 1対1（Team 1 : 0..1 Leader） | `Team.leader_user_id` → `User.user_id`（NULL可） | SET NULL（班長削除時に `leader_user_id` を NULL） | なし（1ユーザーが複数班の班長にならないようにしたい場合は `UNIQUE (leader_user_id)` を追加検討） |

※ 1対1は主に「あるエンティティを論理的に分割している」か「役割の付与」を表現。

---

## 3. 1対多（One-to-Many）リレーションシップ

### 3-1. ユーザー・組織系マスタ

| 親エンティティ | 子エンティティ | 関係種別 | 外部キー定義 | 削除制約 (ON DELETE) | 複合ユニーク制約 |
|----------------|----------------|----------|--------------|----------------------|------------------|
| Role | User | 1対多（1ロールに複数ユーザー） | `User.role_id` → `Role.role_id` | RESTRICT（ユーザーが存在するロールは削除不可） | なし |
| Team | User | 1対多（1班に複数ユーザー） | `User.team_id` → `Team.team_id` | RESTRICT（ユーザーが存在する班は削除不可） | なし |
| Site | User | 1対多（1現場に複数ユーザー） | `User.site_id` → `Site.site_id` | RESTRICT（ユーザーが存在する現場は削除不可） | なし |
| Site | Team | 1対多（1現場に複数班） | `Team.site_id` → `Site.site_id` | RESTRICT（班が存在する現場は削除不可） | なし |

### 3-2. コンテンツ・教育素材マスタ

| 親エンティティ | 子エンティティ | 関係種別 | 外部キー定義 | 削除制約 (ON DELETE) | 複合ユニーク制約 |
|----------------|----------------|----------|--------------|----------------------|------------------|
| QuestionTemplate | Question | 1対多（1設問テンプレートから複数設問インスタンス生成） | `Question.question_template_id` → `QuestionTemplate.question_template_id`（NULL可） | RESTRICT（関連設問があるテンプレートは削除不可） | なし |
| HazardCategory | QuestionTemplateHazard（中間） | 1対多 | `QuestionTemplateHazard.hazard_category_id` → `HazardCategory.hazard_category_id` | RESTRICT | `UNIQUE (question_template_id, hazard_category_id)`（多対多側で定義） |
| HazardCategory | QuestionHazard（中間） | 1対多 | `QuestionHazard.hazard_category_id` → `HazardCategory.hazard_category_id` | RESTRICT | `UNIQUE (question_id, hazard_category_id)`（多対多側で定義） |

### 3-3. ゲーミフィケーションマスタ・実績系

| 親エンティティ | 子エンティティ | 関係種別 | 外部キー定義 | 削除制約 (ON DELETE) | 複合ユニーク制約 |
|----------------|----------------|----------|--------------|----------------------|------------------|
| PointRule | PointTransaction | 1対多（1ルールに複数ポイント履歴） | `PointTransaction.point_rule_id` → `PointRule.point_rule_id` | RESTRICT（履歴があるルールは削除不可） | なし |
| User | PointTransaction | 1対多（1ユーザーに複数ポイント履歴） | `PointTransaction.user_id` → `User.user_id` | RESTRICT（エビデンス保持のため、履歴があるユーザーは削除不可） | なし |
| LevelMaster | UserLevelStatus | 1対多（1レベルに複数ユーザー状態） | `UserLevelStatus.level_id` → `LevelMaster.level_id` | RESTRICT（状態が存在するレベルは削除不可） | なし |
| User | UserBadge | 1対多（1ユーザーに複数バッジ） | `UserBadge.user_id` → `User.user_id` | CASCADE（ユーザー削除時にバッジ履歴も削除） | 必要なら `UNIQUE (user_id, badge_id)` を検討 |
| BadgeMaster | UserBadge | 1対多（1バッジ定義に複数付与履歴） | `UserBadge.badge_id` → `BadgeMaster.badge_id` | RESTRICT（付与履歴があるバッジは削除不可） | なし |
| RankingScopeMaster | RankingSnapshot | 1対多 | `RankingSnapshot.ranking_scope_id` → `RankingScopeMaster.ranking_scope_id` | RESTRICT | なし |
| User | RankingSnapshot | 1対多 | `RankingSnapshot.user_id` → `User.user_id` | CASCADE（ユーザー削除時にランキングも削除） | なし |

### 3-4. ログイン・セッション系

| 親エンティティ | 子エンティティ | 関係種別 | 外部キー定義 | 削除制約 (ON DELETE) | 複合ユニーク制約 |
|----------------|----------------|----------|--------------|----------------------|------------------|
| User | LoginSession | 1対多（1ユーザーに複数ログインセッション） | `LoginSession.user_id` → `User.user_id` | CASCADE（ユーザー削除時にセッションも削除） | なし |
| User | AuditLog | 1対多（1ユーザーに複数監査ログ） | `AuditLog.user_id` → `User.user_id`（NULL可） | SET NULL（ユーザー削除時にユーザー参照のみNULL） | なし |
| User | AccessLog | 1対多（1ユーザーに複数アクセスログ） | `AccessLog.user_id` → `User.user_id`（NULL可） | SET NULL | なし |

### 3-5. クイズ・学習系

| 親エンティティ | 子エンティティ | 関係種別 | 外部キー定義 | 削除制約 (ON DELETE) | 複合ユニーク制約 |
|----------------|----------------|----------|--------------|----------------------|------------------|
| User | Photo | 1対多（1ユーザーに複数写真） | `Photo.user_id` → `User.user_id` | RESTRICT（エビデンス保持のため、写真があるユーザーは削除不可） | なし |
| Site | Photo | 1対多（1現場に複数写真） | `Photo.site_id` → `Site.site_id` | RESTRICT（写真がある現場は削除不可） | なし |
| Photo | GeneratedQuiz | 1対多（1写真から複数クイズ） | `GeneratedQuiz.photo_id` → `Photo.photo_id`（NULL可） | RESTRICT（クイズがある写真は削除不可） | なし |
| QuizTemplate | GeneratedQuiz | 1対多（1テンプレートから複数クイズ） | `GeneratedQuiz.quiz_template_id` → `QuizTemplate.quiz_template_id`（NULL可） | RESTRICT（クイズがあるテンプレートは削除不可） | なし |
| QuizSession | GeneratedQuiz | 1対多（1セッションに複数クイズ） | `GeneratedQuiz.session_id` → `QuizSession.session_id`（NULL可） | RESTRICT（クイズがあるセッションは削除不可） | なし |
| GeneratedQuiz | Question | 1対多（1クイズに複数設問） | `Question.quiz_id` → `GeneratedQuiz.quiz_id` | CASCADE（クイズ削除時に設問も削除） | なし |
| Question | Answer | 1対多（1設問に複数回答） | `Answer.question_id` → `Question.question_id` | RESTRICT（エビデンス保持のため、回答がある設問は削除不可） | なし |
| User | Answer | 1対多（1ユーザーに複数回答） | `Answer.user_id` → `User.user_id` | RESTRICT（エビデンス保持のため、回答があるユーザーは削除不可） | なし |
| User | OfflineAnswer | 1対多 | `OfflineAnswer.user_id` → `User.user_id` | CASCADE（ユーザー削除時に一時キューも削除） | なし |
| Question | OfflineAnswer | 1対多 | `OfflineAnswer.question_id` → `Question.question_id` | CASCADE | なし |
| User | SyncJob | 1対多 | `SyncJob.user_id` → `User.user_id` | CASCADE | なし |
| User | LearningHistory | 1対多 | `LearningHistory.user_id` → `User.user_id` | RESTRICT（エビデンス保持のため、履歴があるユーザーは削除不可） | なし |
| QuizSession | LearningHistory | 1対多 | `LearningHistory.session_id` → `QuizSession.session_id`（NULL可） | RESTRICT | なし |

### 3-6. セッション・進捗管理系

| 親エンティティ | 子エンティティ | 関係種別 | 外部キー定義 | 削除制約 (ON DELETE) | 複合ユニーク制約 |
|----------------|----------------|----------|--------------|----------------------|------------------|
| Site | QuizSession | 1対多（1現場に複数セッション） | `QuizSession.site_id` → `Site.site_id` | RESTRICT（セッションがある現場は削除不可） | なし |
| Team | QuizSession | 1対多（1班に複数セッション） | `QuizSession.team_id` → `Team.team_id`（NULL可） | RESTRICT（セッションがある班は削除不可） | なし |
| User（作成者） | QuizSession | 1対多 | `QuizSession.created_by_user_id` → `User.user_id` | RESTRICT（セッションがある作成者は削除不可） | なし |
| SessionTemplate | QuizSession | 1対多 | `QuizSession.session_template_id` → `SessionTemplate.session_template_id`（NULL可） | RESTRICT | なし |
| QuizSession | SessionParticipant | 1対多 | `SessionParticipant.session_id` → `QuizSession.session_id` | CASCADE（セッション削除時に参加者レコードも削除） | `UNIQUE (session_id, user_id)`（同じセッションに同一ユーザーを重複登録しない） |
| User | SessionParticipant | 1対多 | `SessionParticipant.user_id` → `User.user_id` | RESTRICT（参加者レコードがあるユーザーは削除不可） | 上記と同じ複合UNIQUE |
| QuizSession | SessionProgress | 1対多 | `SessionProgress.session_id` → `QuizSession.session_id` | CASCADE（セッション削除時に進捗も削除） | `UNIQUE (session_id, user_id)`（1ユーザー1セッションにつき1行） |
| User | SessionProgress | 1対多 | `SessionProgress.user_id` → `User.user_id` | RESTRICT（進捗があるユーザーは削除不可） | 上記と同じ複合UNIQUE |
| QuizSession | Alert | 1対多 | `Alert.session_id` → `QuizSession.session_id`（NULL可） | CASCADE | なし |
| User | Alert | 1対多 | `Alert.user_id` → `User.user_id` | CASCADE | なし |

### 3-7. 通知・リマインダー系

| 親エンティティ | 子エンティティ | 関係種別 | 外部キー定義 | 削除制約 (ON DELETE) | 複合ユニーク制約 |
|----------------|----------------|----------|--------------|----------------------|------------------|
| User（送信者） | ReminderSendHistory | 1対多 | `ReminderSendHistory.sender_user_id` → `User.user_id` | RESTRICT（送信履歴がある送信者は削除不可） | なし |
| ReminderTemplate | ReminderSendHistory | 1対多 | `ReminderSendHistory.reminder_template_id` → `ReminderTemplate.reminder_template_id` | RESTRICT | なし |
| User | Notification | 1対多 | `Notification.user_id` → `User.user_id` | CASCADE（ユーザー削除時に通知も削除） | なし |
| QuizSession | Notification | 1対多 | `Notification.session_id` → `QuizSession.session_id`（NULL可） | CASCADE | なし |
| NotificationTemplate | Notification | 1対多 | `Notification.notification_template_id` → `NotificationTemplate.notification_template_id`（NULL可） | RESTRICT | なし |

### 3-8. 承認・レポート系

| 親エンティティ | 子エンティティ | 関係種別 | 外部キー定義 | 削除制約 (ON DELETE) | 複合ユニーク制約 |
|----------------|----------------|----------|--------------|----------------------|------------------|
| ApprovalStatusMaster | Approval | 1対多 | `Approval.approval_status_id` → `ApprovalStatusMaster.approval_status_id` | RESTRICT | なし |
| QuizSession | Approval | 1対多 | `Approval.session_id` → `QuizSession.session_id` | RESTRICT（エビデンス保持のため、承認があるセッションは削除不可） | なし |
| User（承認者） | Approval | 1対多 | `Approval.approver_user_id` → `User.user_id` | RESTRICT（承認履歴がある承認者は削除不可） | なし |
| ReportLayout | Report | 1対多 | `Report.report_layout_id` → `ReportLayout.report_layout_id` | RESTRICT | なし |
| QuizSession | Report | 1対多 | `Report.session_id` → `QuizSession.session_id`（NULL可） | RESTRICT（レポートがあるセッションは削除不可） | なし |
| Site | Report | 1対多 | `Report.site_id` → `Site.site_id`（NULL可） | RESTRICT（レポートがある現場は削除不可） | なし |
| LegalRegulationMaster | Report | 1対多 | `Report.regulation_id` → `LegalRegulationMaster.regulation_id`（NULL可） | RESTRICT | なし |

### 3-9. リスク・インシデント系

| 親エンティティ | 子エンティティ | 関係種別 | 外部キー定義 | 削除制約 (ON DELETE) | 複合ユニーク制約 |
|----------------|----------------|----------|--------------|----------------------|------------------|
| User | NearMissReport | 1対多 | `NearMissReport.user_id` → `User.user_id` | RESTRICT（エビデンス保持のため、報告があるユーザーは削除不可） | なし |
| Site | NearMissReport | 1対多 | `NearMissReport.site_id` → `Site.site_id` | RESTRICT | なし |
| HazardCategory | NearMissReport | 1対多 | `NearMissReport.hazard_category_id` → `HazardCategory.hazard_category_id` | RESTRICT | なし |
| User | IncidentReport | 1対多 | `IncidentReport.user_id` → `User.user_id` | RESTRICT | なし |
| Site | IncidentReport | 1対多 | `IncidentReport.site_id` → `Site.site_id` | RESTRICT | なし |

---

## 4. 多対多（Many-to-Many）リレーションシップ

多対多はすべて **中間テーブル** で表現し、`(親側ID, 子側ID)` の **複合UNIQUE制約** を設定して重複登録を防ぐ。

### 4-1. QuizTemplate ↔ QuestionTemplate

| 項目 | 内容 |
|------|------|
| 関係種別 | 多対多 |
| 中間テーブル | `QuizTemplateQuestion` |
| 外部キー1 | `QuizTemplateQuestion.quiz_template_id` → `QuizTemplate.quiz_template_id`（ON DELETE CASCADE） |
| 外部キー2 | `QuizTemplateQuestion.question_template_id` → `QuestionTemplate.question_template_id`（ON DELETE RESTRICT） |
| 複合ユニーク制約 | `UNIQUE (quiz_template_id, question_template_id)` |
| 補足 | 1つのクイズテンプレートに複数設問テンプレートを紐づける。テンプレート側の削除は慎重に扱うため RESTRICT。 |

### 4-2. SessionTemplate ↔ QuizTemplate

| 項目 | 内容 |
|------|------|
| 関係種別 | 多対多 |
| 中間テーブル | `SessionTemplateQuiz` |
| 外部キー1 | `SessionTemplateQuiz.session_template_id` → `SessionTemplate.session_template_id`（ON DELETE CASCADE） |
| 外部キー2 | `SessionTemplateQuiz.quiz_template_id` → `QuizTemplate.quiz_template_id`（ON DELETE RESTRICT） |
| 複合ユニーク制約 | `UNIQUE (session_template_id, quiz_template_id)` |
| 補足 | セッションテンプレートに対して複数クイズテンプレートを紐づける。 |

### 4-3. QuestionTemplate ↔ HazardCategory

| 項目 | 内容 |
|------|------|
| 関係種別 | 多対多 |
| 中間テーブル | `QuestionTemplateHazard` |
| 外部キー1 | `QuestionTemplateHazard.question_template_id` → `QuestionTemplate.question_template_id`（ON DELETE CASCADE） |
| 外部キー2 | `QuestionTemplateHazard.hazard_category_id` → `HazardCategory.hazard_category_id`（ON DELETE RESTRICT） |
| 複合ユニーク制約 | `UNIQUE (question_template_id, hazard_category_id)` |
| 補足 | 設問テンプレートに複数の危険種別を付与。危険種別マスタは他にも参照されるため RESTRICT。 |

### 4-4. Question ↔ HazardCategory

| 項目 | 内容 |
|------|------|
| 関係種別 | 多対多 |
| 中間テーブル | `QuestionHazard` |
| 外部キー1 | `QuestionHazard.question_id` → `Question.question_id`（ON DELETE CASCADE） |
| 外部キー2 | `QuestionHazard.hazard_category_id` → `HazardCategory.hazard_category_id`（ON DELETE RESTRICT） |
| 複合ユニーク制約 | `UNIQUE (question_id, hazard_category_id)` |
| 補足 | 実際のクイズ設問に対する危険種別の紐づけ。クイズ削除時に自動的に中間テーブルも削除される。 |

### 4-5. QuizSession ↔ User（参加者）

実体として `SessionParticipant` をすでにエンティティ一覧に含めている多対多。

| 項目 | 内容 |
|------|------|
| 関係種別 | 多対多（QuizSession 多 ↔ 多 User） |
| 中間テーブル | `SessionParticipant` |
| 外部キー1 | `SessionParticipant.session_id` → `QuizSession.session_id`（ON DELETE CASCADE） |
| 外部キー2 | `SessionParticipant.user_id` → `User.user_id`（ON DELETE RESTRICT） |
| 複合ユニーク制約 | `UNIQUE (session_id, user_id)` |
| 補足 | セッション削除時に参加者行も削除。ユーザーが過去に参加していた事実は、別途 `SessionProgress` や `Answer` でエビデンスとして残る。 |

---

## 5. 実装時の注意点

- **インデックス**: すべての外部キー列にインデックスを付与し、JOIN性能と参照整合性チェックを最適化する。
- **論理削除との併用**: エビデンス保持のために物理削除ではなく「論理削除（`deleted_at`, `is_active` など）」を採用する場合、ON DELETE 制約を実運用上ほとんど発火させない設計もあり得る。
- **マスタの削除運用**: `RESTRICT` を設定しているマスタ（ロール、危険種別、レベルマスタなど）は、運用上「無効化フラグ」を設けて削除ではなく非アクティブ化する運用を推奨する。


