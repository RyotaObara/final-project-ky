# 標準ライブラリ
from datetime import datetime
from typing import Optional

# サードパーティライブラリ
from peewee import AutoField, CharField, DateTimeField, ForeignKeyField, FloatField, IntegerField, TextField

# ローカルモジュール
from models.base import BaseModel


class SessionTemplate(BaseModel):
    """
    セッションテンプレートモデル
    
    Attributes:
        session_template_id: セッションテンプレートID（主キー）
        template_name: テンプレート名
        description: 説明
        created_at: 作成日時
    """
    session_template_id = AutoField(primary_key=True)
    template_name = CharField(max_length=200)
    description = TextField(null=True)
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'session_templates'
        indexes = (
            (('template_name',), False),
        )


class QuizSession(BaseModel):
    """
    クイズセッションモデル
    
    Attributes:
        session_id: セッションID（主キー）
        site_id: 現場ID（外部キー）
        team_id: 班ID（外部キー、NULL可）
        created_by_user_id: 作成者ユーザーID（外部キー）
        session_template_id: セッションテンプレートID（外部キー、NULL可）
        session_name: セッション名
        status: 状態（デフォルト: 'pending'）
        start_date: 開始日時
        end_date: 終了日時
        created_at: 作成日時
    """
    session_id = AutoField(primary_key=True)
    site_id = ForeignKeyField('Site', backref='sessions')
    team_id = ForeignKeyField('Team', null=True, backref='sessions')
    created_by_user_id = ForeignKeyField('User', backref='created_sessions')
    session_template_id = ForeignKeyField(SessionTemplate, null=True, backref='sessions')
    session_name = CharField(max_length=200)
    status = CharField(max_length=50, default='pending')
    start_date = DateTimeField()
    end_date = DateTimeField()
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'quiz_sessions'
        indexes = (
            (('site_id',), False),
            (('team_id',), False),
            (('created_by_user_id',), False),
            (('status',), False),
        )


class SessionParticipant(BaseModel):
    """
    セッション参加者モデル（中間テーブル）
    
    Attributes:
        session_participant_id: セッション参加者ID（主キー）
        session_id: セッションID（外部キー）
        user_id: ユーザーID（外部キー）
        participation_type: 参加種別
        invitation_status: 招待状態
        created_at: 作成日時
    """
    session_participant_id = AutoField(primary_key=True)
    session_id = ForeignKeyField(QuizSession, backref='participants')
    user_id = ForeignKeyField('User', backref='session_participations')
    participation_type = CharField(max_length=50, null=True)
    invitation_status = CharField(max_length=50, null=True)
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'session_participants'
        indexes = (
            (('session_id', 'user_id'), True),  # UNIQUE制約
        )


class SessionProgress(BaseModel):
    """
    セッション進捗モデル
    
    Attributes:
        session_progress_id: セッション進捗ID（主キー）
        session_id: セッションID（外部キー）
        user_id: ユーザーID（外部キー）
        completion_status: 完了状態（デフォルト: 'not_started'）
        answered_count: 回答数
        correct_rate: 正答率
        last_answered_at: 最終回答時刻
        created_at: 作成日時
    """
    session_progress_id = AutoField(primary_key=True)
    session_id = ForeignKeyField(QuizSession, backref='progresses')
    user_id = ForeignKeyField('User', backref='session_progresses')
    completion_status = CharField(max_length=50, default='not_started')
    answered_count = IntegerField(default=0)
    correct_rate = FloatField(default=0.0)
    last_answered_at = DateTimeField(null=True)
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'session_progresses'
        indexes = (
            (('session_id',), False),
            (('user_id',), False),
            (('session_id', 'user_id'), True),  # UNIQUE制約
        )

