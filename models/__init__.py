# 標準ライブラリ
# （なし）

# サードパーティライブラリ
# （なし）

# ローカルモジュール
from models.base import BaseModel, database

# 循環参照を解決するために、モデルを個別にインポート
from models.user import Role, Site, Team, User
from models.quiz import QuizTemplate, QuestionTemplate, GeneratedQuiz, Question
from models.session import SessionTemplate, QuizSession, SessionParticipant, SessionProgress
from models.transaction import Answer, LearningHistory, OfflineAnswer, SyncJob
from models.gamification import (
    PointRule, LevelMaster, BadgeMaster, RankingScopeMaster,
    PointTransaction, UserLevelStatus, UserBadge, RankingSnapshot
)
from models.notification import (
    NotificationTemplate, ReminderTemplate, Notification, ReminderSendHistory
)
from models.report import ReportLayout, ApprovalStatusMaster, Report, Approval
from models.log import LoginSession, AuditLog, AccessLog
from models.master import HazardCategory, LegalRegulationMaster, Config
from models.incident import Photo, NearMissReport, IncidentReport
from models.relation import (
    QuizTemplateQuestion, SessionTemplateQuiz,
    QuestionTemplateHazard, QuestionHazard
)
from models.alert import Alert

# 循環参照を解決
from peewee import ForeignKeyField

# Team.leader_user_idをForeignKeyFieldに置き換え
if hasattr(Team, 'leader_user_id') and not isinstance(Team.leader_user_id, ForeignKeyField):
    Team._meta.remove_field('leader_user_id')
    Team.leader_user_id = ForeignKeyField(User, null=True, backref='led_teams')
    Team._meta.add_field('leader_user_id', Team.leader_user_id)

# User.team_idをForeignKeyFieldに置き換え
if hasattr(User, 'team_id') and not isinstance(User.team_id, ForeignKeyField):
    User._meta.remove_field('team_id')
    User.team_id = ForeignKeyField(Team, backref='members')
    User._meta.add_field('team_id', User.team_id)

# GeneratedQuiz.photo_idをForeignKeyFieldに置き換え
if hasattr(GeneratedQuiz, 'photo_id') and not isinstance(GeneratedQuiz.photo_id, ForeignKeyField):
    GeneratedQuiz._meta.remove_field('photo_id')
    GeneratedQuiz.photo_id = ForeignKeyField(Photo, null=True, backref='generated_quizzes')
    GeneratedQuiz._meta.add_field('photo_id', GeneratedQuiz.photo_id)

# GeneratedQuiz.session_idをForeignKeyFieldに置き換え
if hasattr(GeneratedQuiz, 'session_id') and not isinstance(GeneratedQuiz.session_id, ForeignKeyField):
    GeneratedQuiz._meta.remove_field('session_id')
    GeneratedQuiz.session_id = ForeignKeyField(QuizSession, null=True, backref='generated_quizzes')
    GeneratedQuiz._meta.add_field('session_id', GeneratedQuiz.session_id)

# QuizSessionの循環参照を解決
from models.user import Site, Team, User
if hasattr(QuizSession, 'site_id') and not isinstance(QuizSession.site_id, ForeignKeyField):
    QuizSession._meta.remove_field('site_id')
    QuizSession.site_id = ForeignKeyField(Site, backref='sessions')
    QuizSession._meta.add_field('site_id', QuizSession.site_id)

if hasattr(QuizSession, 'team_id') and not isinstance(QuizSession.team_id, ForeignKeyField):
    QuizSession._meta.remove_field('team_id')
    QuizSession.team_id = ForeignKeyField(Team, null=True, backref='sessions')
    QuizSession._meta.add_field('team_id', QuizSession.team_id)

if hasattr(QuizSession, 'created_by_user_id') and not isinstance(QuizSession.created_by_user_id, ForeignKeyField):
    QuizSession._meta.remove_field('created_by_user_id')
    QuizSession.created_by_user_id = ForeignKeyField(User, backref='created_sessions')
    QuizSession._meta.add_field('created_by_user_id', QuizSession.created_by_user_id)

# SessionProgressの循環参照を解決
if hasattr(SessionProgress, 'user_id') and not isinstance(SessionProgress.user_id, ForeignKeyField):
    SessionProgress._meta.remove_field('user_id')
    SessionProgress.user_id = ForeignKeyField(User, backref='session_progresses')
    SessionProgress._meta.add_field('user_id', SessionProgress.user_id)

# SessionParticipantの循環参照を解決
if hasattr(SessionParticipant, 'user_id') and not isinstance(SessionParticipant.user_id, ForeignKeyField):
    SessionParticipant._meta.remove_field('user_id')
    SessionParticipant.user_id = ForeignKeyField(User, backref='session_participations')
    SessionParticipant._meta.add_field('user_id', SessionParticipant.user_id)

# Answerの循環参照を解決
if hasattr(Answer, 'user_id') and not isinstance(Answer.user_id, ForeignKeyField):
    Answer._meta.remove_field('user_id')
    Answer.user_id = ForeignKeyField(User, backref='answers')
    Answer._meta.add_field('user_id', Answer.user_id)

if hasattr(Answer, 'question_id') and not isinstance(Answer.question_id, ForeignKeyField):
    Answer._meta.remove_field('question_id')
    Answer.question_id = ForeignKeyField(Question, backref='answers')
    Answer._meta.add_field('question_id', Answer.question_id)

# OfflineAnswerの循環参照を解決
if hasattr(OfflineAnswer, 'user_id') and not isinstance(OfflineAnswer.user_id, ForeignKeyField):
    OfflineAnswer._meta.remove_field('user_id')
    OfflineAnswer.user_id = ForeignKeyField(User, backref='offline_answers')
    OfflineAnswer._meta.add_field('user_id', OfflineAnswer.user_id)

if hasattr(OfflineAnswer, 'question_id') and not isinstance(OfflineAnswer.question_id, ForeignKeyField):
    OfflineAnswer._meta.remove_field('question_id')
    OfflineAnswer.question_id = ForeignKeyField(Question, backref='offline_answers')
    OfflineAnswer._meta.add_field('question_id', OfflineAnswer.question_id)

# SyncJobの循環参照を解決
if hasattr(SyncJob, 'user_id') and not isinstance(SyncJob.user_id, ForeignKeyField):
    SyncJob._meta.remove_field('user_id')
    SyncJob.user_id = ForeignKeyField(User, backref='sync_jobs')
    SyncJob._meta.add_field('user_id', SyncJob.user_id)

# LearningHistoryの循環参照を解決
if hasattr(LearningHistory, 'user_id') and not isinstance(LearningHistory.user_id, ForeignKeyField):
    LearningHistory._meta.remove_field('user_id')
    LearningHistory.user_id = ForeignKeyField(User, backref='learning_histories')
    LearningHistory._meta.add_field('user_id', LearningHistory.user_id)

if hasattr(LearningHistory, 'session_id') and not isinstance(LearningHistory.session_id, ForeignKeyField):
    LearningHistory._meta.remove_field('session_id')
    LearningHistory.session_id = ForeignKeyField(QuizSession, null=True, backref='learning_histories')
    LearningHistory._meta.add_field('session_id', LearningHistory.session_id)

# PointTransactionの循環参照を解決
if hasattr(PointTransaction, 'user_id') and not isinstance(PointTransaction.user_id, ForeignKeyField):
    PointTransaction._meta.remove_field('user_id')
    PointTransaction.user_id = ForeignKeyField(User, backref='point_transactions')
    PointTransaction._meta.add_field('user_id', PointTransaction.user_id)

# UserLevelStatusの循環参照を解決
if hasattr(UserLevelStatus, 'user_id') and not isinstance(UserLevelStatus.user_id, ForeignKeyField):
    UserLevelStatus._meta.remove_field('user_id')
    UserLevelStatus.user_id = ForeignKeyField(User, unique=True, backref='level_status')
    UserLevelStatus._meta.add_field('user_id', UserLevelStatus.user_id)

# UserBadgeの循環参照を解決
if hasattr(UserBadge, 'user_id') and not isinstance(UserBadge.user_id, ForeignKeyField):
    UserBadge._meta.remove_field('user_id')
    UserBadge.user_id = ForeignKeyField(User, backref='user_badges')
    UserBadge._meta.add_field('user_id', UserBadge.user_id)

# RankingSnapshotの循環参照を解決
if hasattr(RankingSnapshot, 'user_id') and not isinstance(RankingSnapshot.user_id, ForeignKeyField):
    RankingSnapshot._meta.remove_field('user_id')
    RankingSnapshot.user_id = ForeignKeyField(User, backref='ranking_snapshots')
    RankingSnapshot._meta.add_field('user_id', RankingSnapshot.user_id)

# Notificationの循環参照を解決
if hasattr(Notification, 'user_id') and not isinstance(Notification.user_id, ForeignKeyField):
    Notification._meta.remove_field('user_id')
    Notification.user_id = ForeignKeyField(User, backref='notifications')
    Notification._meta.add_field('user_id', Notification.user_id)

if hasattr(Notification, 'session_id') and not isinstance(Notification.session_id, ForeignKeyField):
    Notification._meta.remove_field('session_id')
    Notification.session_id = ForeignKeyField(QuizSession, null=True, backref='notifications')
    Notification._meta.add_field('session_id', Notification.session_id)

# ReminderSendHistoryの循環参照を解決
if hasattr(ReminderSendHistory, 'sender_user_id') and not isinstance(ReminderSendHistory.sender_user_id, ForeignKeyField):
    ReminderSendHistory._meta.remove_field('sender_user_id')
    ReminderSendHistory.sender_user_id = ForeignKeyField(User, backref='sent_reminders')
    ReminderSendHistory._meta.add_field('sender_user_id', ReminderSendHistory.sender_user_id)

if hasattr(ReminderSendHistory, 'target_user_id') and not isinstance(ReminderSendHistory.target_user_id, ForeignKeyField):
    ReminderSendHistory._meta.remove_field('target_user_id')
    ReminderSendHistory.target_user_id = ForeignKeyField(User, null=True, backref='received_reminders')
    ReminderSendHistory._meta.add_field('target_user_id', ReminderSendHistory.target_user_id)

# LoginSessionの循環参照を解決
if hasattr(LoginSession, 'user_id') and not isinstance(LoginSession.user_id, ForeignKeyField):
    LoginSession._meta.remove_field('user_id')
    LoginSession.user_id = ForeignKeyField(User, backref='login_sessions')
    LoginSession._meta.add_field('user_id', LoginSession.user_id)

# AuditLogの循環参照を解決
if hasattr(AuditLog, 'user_id') and not isinstance(AuditLog.user_id, ForeignKeyField):
    AuditLog._meta.remove_field('user_id')
    AuditLog.user_id = ForeignKeyField(User, backref='audit_logs')
    AuditLog._meta.add_field('user_id', AuditLog.user_id)

# AccessLogの循環参照を解決
if hasattr(AccessLog, 'user_id') and not isinstance(AccessLog.user_id, ForeignKeyField):
    AccessLog._meta.remove_field('user_id')
    AccessLog.user_id = ForeignKeyField(User, null=True, backref='access_logs')
    AccessLog._meta.add_field('user_id', AccessLog.user_id)

# Alertの循環参照を解決
if hasattr(Alert, 'user_id') and not isinstance(Alert.user_id, ForeignKeyField):
    Alert._meta.remove_field('user_id')
    Alert.user_id = ForeignKeyField(User, null=True, backref='alerts')
    Alert._meta.add_field('user_id', Alert.user_id)

if hasattr(Alert, 'session_id') and not isinstance(Alert.session_id, ForeignKeyField):
    Alert._meta.remove_field('session_id')
    Alert.session_id = ForeignKeyField(QuizSession, null=True, backref='alerts')
    Alert._meta.add_field('session_id', Alert.session_id)

# Photoの循環参照を解決
if hasattr(Photo, 'user_id') and not isinstance(Photo.user_id, ForeignKeyField):
    Photo._meta.remove_field('user_id')
    Photo.user_id = ForeignKeyField(User, backref='photos')
    Photo._meta.add_field('user_id', Photo.user_id)

if hasattr(Photo, 'site_id') and not isinstance(Photo.site_id, ForeignKeyField):
    Photo._meta.remove_field('site_id')
    Photo.site_id = ForeignKeyField(Site, backref='photos')
    Photo._meta.add_field('site_id', Photo.site_id)

# NearMissReportの循環参照を解決
if hasattr(NearMissReport, 'user_id') and not isinstance(NearMissReport.user_id, ForeignKeyField):
    NearMissReport._meta.remove_field('user_id')
    NearMissReport.user_id = ForeignKeyField(User, backref='near_miss_reports')
    NearMissReport._meta.add_field('user_id', NearMissReport.user_id)

if hasattr(NearMissReport, 'site_id') and not isinstance(NearMissReport.site_id, ForeignKeyField):
    NearMissReport._meta.remove_field('site_id')
    NearMissReport.site_id = ForeignKeyField(Site, backref='near_miss_reports')
    NearMissReport._meta.add_field('site_id', NearMissReport.site_id)

if hasattr(NearMissReport, 'hazard_category_id') and not isinstance(NearMissReport.hazard_category_id, ForeignKeyField):
    NearMissReport._meta.remove_field('hazard_category_id')
    NearMissReport.hazard_category_id = ForeignKeyField(HazardCategory, null=True, backref='near_miss_reports')
    NearMissReport._meta.add_field('hazard_category_id', NearMissReport.hazard_category_id)

# IncidentReportの循環参照を解決
if hasattr(IncidentReport, 'user_id') and not isinstance(IncidentReport.user_id, ForeignKeyField):
    IncidentReport._meta.remove_field('user_id')
    IncidentReport.user_id = ForeignKeyField(User, backref='incident_reports')
    IncidentReport._meta.add_field('user_id', IncidentReport.user_id)

if hasattr(IncidentReport, 'site_id') and not isinstance(IncidentReport.site_id, ForeignKeyField):
    IncidentReport._meta.remove_field('site_id')
    IncidentReport.site_id = ForeignKeyField(Site, backref='incident_reports')
    IncidentReport._meta.add_field('site_id', IncidentReport.site_id)

# Reportの循環参照を解決
if hasattr(Report, 'session_id') and not isinstance(Report.session_id, ForeignKeyField):
    Report._meta.remove_field('session_id')
    Report.session_id = ForeignKeyField(QuizSession, null=True, backref='reports')
    Report._meta.add_field('session_id', Report.session_id)

if hasattr(Report, 'site_id') and not isinstance(Report.site_id, ForeignKeyField):
    Report._meta.remove_field('site_id')
    Report.site_id = ForeignKeyField(Site, null=True, backref='reports')
    Report._meta.add_field('site_id', Report.site_id)

if hasattr(Report, 'regulation_id') and not isinstance(Report.regulation_id, ForeignKeyField):
    Report._meta.remove_field('regulation_id')
    Report.regulation_id = ForeignKeyField(LegalRegulationMaster, null=True, backref='reports')
    Report._meta.add_field('regulation_id', Report.regulation_id)

# Approvalの循環参照を解決
if hasattr(Approval, 'session_id') and not isinstance(Approval.session_id, ForeignKeyField):
    Approval._meta.remove_field('session_id')
    Approval.session_id = ForeignKeyField(QuizSession, backref='approvals')
    Approval._meta.add_field('session_id', Approval.session_id)

if hasattr(Approval, 'approver_user_id') and not isinstance(Approval.approver_user_id, ForeignKeyField):
    Approval._meta.remove_field('approver_user_id')
    Approval.approver_user_id = ForeignKeyField(User, backref='approvals')
    Approval._meta.add_field('approver_user_id', Approval.approver_user_id)

# QuizTemplateQuestionの循環参照を解決
if hasattr(QuizTemplateQuestion, 'quiz_template_id') and not isinstance(QuizTemplateQuestion.quiz_template_id, ForeignKeyField):
    QuizTemplateQuestion._meta.remove_field('quiz_template_id')
    QuizTemplateQuestion.quiz_template_id = ForeignKeyField(QuizTemplate, backref='quiz_template_questions')
    QuizTemplateQuestion._meta.add_field('quiz_template_id', QuizTemplateQuestion.quiz_template_id)

if hasattr(QuizTemplateQuestion, 'question_template_id') and not isinstance(QuizTemplateQuestion.question_template_id, ForeignKeyField):
    QuizTemplateQuestion._meta.remove_field('question_template_id')
    QuizTemplateQuestion.question_template_id = ForeignKeyField(QuestionTemplate, backref='quiz_template_questions')
    QuizTemplateQuestion._meta.add_field('question_template_id', QuizTemplateQuestion.question_template_id)

# SessionTemplateQuizの循環参照を解決
if hasattr(SessionTemplateQuiz, 'session_template_id') and not isinstance(SessionTemplateQuiz.session_template_id, ForeignKeyField):
    SessionTemplateQuiz._meta.remove_field('session_template_id')
    SessionTemplateQuiz.session_template_id = ForeignKeyField(SessionTemplate, backref='session_template_quizzes')
    SessionTemplateQuiz._meta.add_field('session_template_id', SessionTemplateQuiz.session_template_id)

if hasattr(SessionTemplateQuiz, 'quiz_template_id') and not isinstance(SessionTemplateQuiz.quiz_template_id, ForeignKeyField):
    SessionTemplateQuiz._meta.remove_field('quiz_template_id')
    SessionTemplateQuiz.quiz_template_id = ForeignKeyField(QuizTemplate, backref='session_template_quizzes')
    SessionTemplateQuiz._meta.add_field('quiz_template_id', SessionTemplateQuiz.quiz_template_id)

# QuestionTemplateHazardの循環参照を解決
if hasattr(QuestionTemplateHazard, 'question_template_id') and not isinstance(QuestionTemplateHazard.question_template_id, ForeignKeyField):
    QuestionTemplateHazard._meta.remove_field('question_template_id')
    QuestionTemplateHazard.question_template_id = ForeignKeyField(QuestionTemplate, backref='question_template_hazards')
    QuestionTemplateHazard._meta.add_field('question_template_id', QuestionTemplateHazard.question_template_id)

if hasattr(QuestionTemplateHazard, 'hazard_category_id') and not isinstance(QuestionTemplateHazard.hazard_category_id, ForeignKeyField):
    QuestionTemplateHazard._meta.remove_field('hazard_category_id')
    QuestionTemplateHazard.hazard_category_id = ForeignKeyField(HazardCategory, backref='question_template_hazards')
    QuestionTemplateHazard._meta.add_field('hazard_category_id', QuestionTemplateHazard.hazard_category_id)

# QuestionHazardの循環参照を解決
if hasattr(QuestionHazard, 'question_id') and not isinstance(QuestionHazard.question_id, ForeignKeyField):
    QuestionHazard._meta.remove_field('question_id')
    QuestionHazard.question_id = ForeignKeyField(Question, backref='question_hazards')
    QuestionHazard._meta.add_field('question_id', QuestionHazard.question_id)

if hasattr(QuestionHazard, 'hazard_category_id') and not isinstance(QuestionHazard.hazard_category_id, ForeignKeyField):
    QuestionHazard._meta.remove_field('hazard_category_id')
    QuestionHazard.hazard_category_id = ForeignKeyField(HazardCategory, backref='question_hazards')
    QuestionHazard._meta.add_field('hazard_category_id', QuestionHazard.hazard_category_id)

__all__ = [
    'BaseModel',
    'database',
    # ユーザー・組織系
    'User',
    'Role',
    'Team',
    'Site',
    # クイズ・学習系
    'QuizTemplate',
    'QuestionTemplate',
    'GeneratedQuiz',
    'Question',
    'Answer',
    'LearningHistory',
    'OfflineAnswer',
    'SyncJob',
    # セッション・進捗管理系
    'SessionTemplate',
    'QuizSession',
    'SessionParticipant',
    'SessionProgress',
    'Alert',
    # ゲーミフィケーション系
    'PointRule',
    'LevelMaster',
    'BadgeMaster',
    'RankingScopeMaster',
    'PointTransaction',
    'UserLevelStatus',
    'UserBadge',
    'RankingSnapshot',
    # 通知・リマインダー系
    'NotificationTemplate',
    'ReminderTemplate',
    'Notification',
    'ReminderSendHistory',
    # レポート・承認系
    'ReportLayout',
    'ApprovalStatusMaster',
    'Report',
    'Approval',
    # ログ系
    'LoginSession',
    'AuditLog',
    'AccessLog',
    # マスタ系
    'HazardCategory',
    'LegalRegulationMaster',
    'Config',
    # インシデント系
    'Photo',
    'NearMissReport',
    'IncidentReport',
    # 中間テーブル
    'QuizTemplateQuestion',
    'SessionTemplateQuiz',
    'QuestionTemplateHazard',
    'QuestionHazard',
]
