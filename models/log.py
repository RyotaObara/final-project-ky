# 標準ライブラリ
import json
from datetime import datetime
from typing import Optional, Dict

# サードパーティライブラリ
from peewee import AutoField, CharField, DateTimeField, ForeignKeyField, IntegerField, TextField

# ローカルモジュール
from models.base import BaseModel


class LoginSession(BaseModel):
    """
    ログインセッションモデル
    
    Attributes:
        session_id: セッションID（主キー）
        user_id: ユーザーID（外部キー）
        login_method: ログイン方法
        client_info: クライアント情報
        started_at: 開始時刻
        expires_at: 有効期限
        created_at: 作成日時
    """
    session_id = AutoField(primary_key=True)
    user_id = ForeignKeyField('User', backref='login_sessions')
    login_method = CharField(max_length=50)
    client_info = CharField(max_length=255, null=True)
    started_at = DateTimeField()
    expires_at = DateTimeField()
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'login_sessions'
        indexes = (
            (('user_id',), False),
            (('expires_at',), False),
        )


class AuditLog(BaseModel):
    """
    監査ログモデル
    
    Attributes:
        audit_log_id: 監査ログID（主キー）
        user_id: ユーザーID（外部キー）
        operation_type: 操作種別
        target_resource: 対象リソース
        details_json: 詳細情報（JSON文字列）
        created_at: 作成日時
    """
    audit_log_id = AutoField(primary_key=True)
    user_id = ForeignKeyField('User', backref='audit_logs')
    operation_type = CharField(max_length=50)
    target_resource = CharField(max_length=255, null=True)
    details_json = TextField(null=True)  # JSON文字列として保存
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'audit_logs'
        indexes = (
            (('user_id',), False),
            (('operation_type',), False),
            (('created_at',), False),
        )
    
    def get_details(self) -> Dict:
        """
        JSON文字列を辞書に変換
        
        Returns:
            詳細情報の辞書
        """
        return json.loads(self.details_json) if self.details_json else {}
    
    def set_details(self, details: Dict) -> None:
        """
        辞書をJSON文字列に変換
        
        Args:
            details: 詳細情報の辞書
        """
        self.details_json = json.dumps(details, ensure_ascii=False)


class AccessLog(BaseModel):
    """
    アクセスログモデル
    
    Attributes:
        access_log_id: アクセスログID（主キー）
        user_id: ユーザーID（外部キー、NULL可）
        url: URL
        method: HTTPメソッド
        response_code: 応答コード
        duration_ms: 所要時間（ミリ秒）
        created_at: 作成日時
    """
    access_log_id = AutoField(primary_key=True)
    user_id = ForeignKeyField('User', null=True, backref='access_logs')
    url = CharField(max_length=500)
    method = CharField(max_length=10)
    response_code = IntegerField()
    duration_ms = IntegerField(default=0)
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'access_logs'
        indexes = (
            (('user_id',), False),
            (('created_at',), False),
        )

