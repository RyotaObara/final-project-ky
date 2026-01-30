# 標準ライブラリ
from datetime import datetime
from typing import Optional

# サードパーティライブラリ
from peewee import AutoField, CharField, DateTimeField, ForeignKeyField, IntegerField, TextField

# ローカルモジュール
from models.base import BaseModel


class Alert(BaseModel):
    """
    アラートモデル
    
    Attributes:
        alert_id: アラートID（主キー）
        user_id: ユーザーID（外部キー、NULL可）
        session_id: セッションID（外部キー、NULL可）
        alert_type: アラート種別
        message: メッセージ
        status: ステータス（デフォルト: 'active'）
        occurred_at: 発生時刻
    """
    alert_id = AutoField(primary_key=True)
    user_id = IntegerField(null=True)  # 後でForeignKeyFieldに置き換え
    session_id = IntegerField(null=True)  # 後でForeignKeyFieldに置き換え
    alert_type = CharField(max_length=50)
    message = TextField()
    status = CharField(max_length=50, default='active')
    occurred_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'alerts'
        indexes = (
            (('user_id',), False),
            (('session_id',), False),
            (('status',), False),
            (('occurred_at',), False),
        )

