# 標準ライブラリ
from datetime import datetime
from typing import Optional

# サードパーティライブラリ
from peewee import AutoField, DateTimeField, ForeignKeyField, FloatField, IntegerField

# ローカルモジュール
from models.base import BaseModel


class Answer(BaseModel):
    """
    回答モデル
    
    Attributes:
        answer_id: 回答ID（主キー）
        user_id: ユーザーID（外部キー）
        question_id: 設問ID（外部キー）
        selected_option: 選択肢
        is_correct: 正解フラグ（0/1）
        answer_time_seconds: 回答時間（秒）
        answered_at: 回答日時
    """
    answer_id = AutoField(primary_key=True)
    user_id = ForeignKeyField('User', backref='answers')
    question_id = ForeignKeyField('Question', backref='answers')
    selected_option = IntegerField()
    is_correct = IntegerField(default=0)  # 0=False, 1=True
    answer_time_seconds = IntegerField(default=0)
    answered_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'answers'
        indexes = (
            (('user_id',), False),
            (('question_id',), False),
            (('answered_at',), False),
        )


class OfflineAnswer(BaseModel):
    """
    オフライン回答モデル
    
    Attributes:
        offline_answer_id: オフライン回答ID（主キー）
        user_id: ユーザーID（外部キー）
        question_id: 設問ID（外部キー）
        selected_option: 選択肢
        saved_at: 保存日時
        synced_at: 同期日時
    """
    offline_answer_id = AutoField(primary_key=True)
    user_id = ForeignKeyField('User', backref='offline_answers')
    question_id = ForeignKeyField('Question', backref='offline_answers')
    selected_option = IntegerField()
    saved_at = DateTimeField(default=datetime.now)
    synced_at = DateTimeField(null=True)
    
    class Meta:
        table_name = 'offline_answers'
        indexes = (
            (('user_id',), False),
            (('question_id',), False),
            (('synced_at',), False),
        )


class SyncJob(BaseModel):
    """
    同期ジョブモデル
    
    Attributes:
        sync_job_id: 同期ジョブID（主キー）
        user_id: ユーザーID（外部キー）
        job_type: ジョブ種別
        status: ステータス（デフォルト: 'pending'）
        record_count: レコード数
        started_at: 開始時刻
        completed_at: 完了時刻
    """
    sync_job_id = AutoField(primary_key=True)
    user_id = ForeignKeyField('User', backref='sync_jobs')
    job_type = CharField(max_length=50)
    status = CharField(max_length=50, default='pending')
    record_count = IntegerField(default=0)
    started_at = DateTimeField(null=True)
    completed_at = DateTimeField(null=True)
    
    class Meta:
        table_name = 'sync_jobs'
        indexes = (
            (('user_id',), False),
            (('status',), False),
        )


class LearningHistory(BaseModel):
    """
    学習履歴モデル
    
    Attributes:
        learning_history_id: 学習履歴ID（主キー）
        user_id: ユーザーID（外部キー）
        session_id: セッションID（外部キー、NULL可）
        total_questions: 総設問数
        correct_answers: 正解数
        correct_rate: 正答率
        completed_at: 完了日時
    """
    learning_history_id = AutoField(primary_key=True)
    user_id = ForeignKeyField('User', backref='learning_histories')
    session_id = ForeignKeyField('QuizSession', null=True, backref='learning_histories')
    total_questions = IntegerField(default=0)
    correct_answers = IntegerField(default=0)
    correct_rate = FloatField(default=0.0)
    completed_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'learning_histories'
        indexes = (
            (('user_id',), False),
            (('session_id',), False),
            (('completed_at',), False),
        )

