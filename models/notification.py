# 標準ライブラリ
from datetime import datetime
from typing import Optional

# サードパーティライブラリ
from peewee import AutoField, CharField, DateTimeField, ForeignKeyField, IntegerField, TextField

# ローカルモジュール
from models.base import BaseModel


class NotificationTemplate(BaseModel):
    """
    通知テンプレートモデル
    
    Attributes:
        notification_template_id: 通知テンプレートID（主キー）
        title_template: タイトルテンプレート
        body_template: 本文テンプレート
        created_at: 作成日時
    """
    notification_template_id = AutoField(primary_key=True)
    title_template = CharField(max_length=200)
    body_template = TextField()
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'notification_templates'
        indexes = (
            (('title_template',), False),
        )


class ReminderTemplate(BaseModel):
    """
    リマインダーテンプレートモデル
    
    Attributes:
        reminder_template_id: リマインダーテンプレートID（主キー）
        title_template: タイトルテンプレート
        body_template: 本文テンプレート
        timing_condition: 送信タイミング条件
        created_at: 作成日時
    """
    reminder_template_id = AutoField(primary_key=True)
    title_template = CharField(max_length=200)
    body_template = TextField()
    timing_condition = TextField()
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'reminder_templates'


class Notification(BaseModel):
    """
    通知モデル
    
    Attributes:
        notification_id: 通知ID（主キー）
        user_id: ユーザーID（外部キー）
        session_id: セッションID（外部キー、NULL可）
        notification_template_id: 通知テンプレートID（外部キー、NULL可）
        title: タイトル
        body: 本文
        is_read: 既読フラグ（0/1）
        sent_at: 送信日時
        read_at: 既読日時
    """
    notification_id = AutoField(primary_key=True)
    user_id = ForeignKeyField('User', backref='notifications')
    session_id = ForeignKeyField('QuizSession', null=True, backref='notifications')
    notification_template_id = ForeignKeyField(NotificationTemplate, null=True, backref='notifications')
    title = CharField(max_length=200)
    body = TextField()
    is_read = IntegerField(default=0)  # 0=False, 1=True
    sent_at = DateTimeField(default=datetime.now)
    read_at = DateTimeField(null=True)
    
    class Meta:
        table_name = 'notifications'
        indexes = (
            (('user_id',), False),
            (('session_id',), False),
            (('is_read',), False),
            (('sent_at',), False),
        )


class ReminderSendHistory(BaseModel):
    """
    リマインダー送信履歴モデル
    
    Attributes:
        reminder_send_id: リマインダー送信ID（主キー）
        sender_user_id: 送信者ユーザーID（外部キー）
        reminder_template_id: リマインダーテンプレートID（外部キー）
        target_user_id: 対象ユーザーID（外部キー、NULL可）
        send_result: 送信結果
        sent_at: 送信日時
    """
    reminder_send_id = AutoField(primary_key=True)
    sender_user_id = ForeignKeyField('User', backref='sent_reminders')
    reminder_template_id = ForeignKeyField(ReminderTemplate, backref='send_histories')
    target_user_id = ForeignKeyField('User', null=True, backref='received_reminders')
    send_result = CharField(max_length=50)
    sent_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'reminder_send_histories'
        indexes = (
            (('sender_user_id',), False),
            (('reminder_template_id',), False),
            (('target_user_id',), False),
        )

