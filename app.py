# 標準ライブラリ
# （なし）

# サードパーティライブラリ
from flask import Flask
from flask_login import LoginManager

# ローカルモジュール
from config import Config
from models.base import database
from models import (
    User, Role, Team, Site,
    QuizTemplate, QuestionTemplate, GeneratedQuiz, Question,
    SessionTemplate, QuizSession, SessionParticipant, SessionProgress,
    Answer, LearningHistory, OfflineAnswer, SyncJob,
    PointRule, LevelMaster, BadgeMaster, RankingScopeMaster,
    PointTransaction, UserLevelStatus, UserBadge, RankingSnapshot,
    NotificationTemplate, ReminderTemplate, Notification, ReminderSendHistory,
    ReportLayout, ApprovalStatusMaster, Report, Approval,
    LoginSession, AuditLog, AccessLog,
    HazardCategory, LegalRegulationMaster, Config as ConfigModel,
    Photo, NearMissReport, IncidentReport,
    QuizTemplateQuestion, SessionTemplateQuiz,
    QuestionTemplateHazard, QuestionHazard,
    Alert
)
from core.security import UserLogin
from services.auth_service import get_user_by_id
from routes.public import public_bp
from routes.auth import auth_bp

# Flaskアプリケーション作成
app = Flask(__name__)
app.config.from_object(Config)

# データベース初期化
database.connect()
database.create_tables([
    Role, Site, Team, User,
    QuizTemplate, QuestionTemplate, SessionTemplate, HazardCategory,
    PointRule, LevelMaster, BadgeMaster, RankingScopeMaster,
    NotificationTemplate, ReminderTemplate, ReportLayout, ApprovalStatusMaster,
    ConfigModel, LegalRegulationMaster,
    LoginSession, AuditLog, AccessLog,
    Photo, GeneratedQuiz, Question, Answer,
    OfflineAnswer, SyncJob, LearningHistory,
    QuizSession, SessionParticipant, SessionProgress, Alert,
    ReminderSendHistory, Notification,
    PointTransaction, UserLevelStatus, UserBadge, RankingSnapshot,
    Approval, Report,
    NearMissReport, IncidentReport,
    QuizTemplateQuestion, SessionTemplateQuiz,
    QuestionTemplateHazard, QuestionHazard,
], safe=True)

# Flask-Login設定
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'public.top'
login_manager.login_message = 'ログインが必要です。'
login_manager.login_message_category = 'info'


@login_manager.user_loader
def load_user(user_id: str):
    """
    ユーザーをロード（Flask-Login用）
    
    Args:
        user_id: ユーザーID（文字列）
    
    Returns:
        UserLoginオブジェクト、存在しない場合はNone
    """
    try:
        user = get_user_by_id(int(user_id))
        if user:
            return UserLogin(user)
        return None
    except (ValueError, TypeError):
        return None


# Blueprint登録
app.register_blueprint(public_bp)
app.register_blueprint(auth_bp)


@app.teardown_appcontext
def close_db(error):
    """
    リクエスト終了時にデータベース接続を閉じる
    
    Args:
        error: エラー（あれば）
    """
    if not database.is_closed():
        database.close()


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

