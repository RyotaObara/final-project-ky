# 標準ライブラリ
import json
from datetime import datetime
from typing import Optional, Dict

# サードパーティライブラリ
from peewee import AutoField, CharField, DateTimeField, ForeignKeyField, TextField

# ローカルモジュール
from models.base import BaseModel


class ReportLayout(BaseModel):
    """
    レポートレイアウトモデル
    
    Attributes:
        report_layout_id: レポートレイアウトID（主キー）
        layout_name: レイアウト名（ユニーク）
        output_format: 出力形式（デフォルト: 'pdf'）
        layout_config_json: レイアウト設定（JSON文字列）
        created_at: 作成日時
    """
    report_layout_id = AutoField(primary_key=True)
    layout_name = CharField(max_length=100, unique=True)
    output_format = CharField(max_length=20, default='pdf')
    layout_config_json = TextField()  # JSON文字列として保存
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'report_layouts'
        indexes = (
            (('output_format',), False),
        )
    
    def get_layout_config(self) -> Dict:
        """
        JSON文字列を辞書に変換
        
        Returns:
            レイアウト設定の辞書
        """
        return json.loads(self.layout_config_json) if self.layout_config_json else {}
    
    def set_layout_config(self, config: Dict) -> None:
        """
        辞書をJSON文字列に変換
        
        Args:
            config: レイアウト設定の辞書
        """
        self.layout_config_json = json.dumps(config, ensure_ascii=False)


class ApprovalStatusMaster(BaseModel):
    """
    承認ステータスマスタモデル
    
    Attributes:
        approval_status_id: 承認ステータスID（主キー）
        status_name: ステータス名（ユニーク）
        description: 説明
        created_at: 作成日時
    """
    approval_status_id = AutoField(primary_key=True)
    status_name = CharField(max_length=50, unique=True)
    description = TextField(null=True)
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'approval_status_masters'


class Report(BaseModel):
    """
    レポートモデル
    
    Attributes:
        report_id: レポートID（主キー）
        session_id: セッションID（外部キー、NULL可）
        site_id: 現場ID（外部キー、NULL可）
        report_layout_id: レポートレイアウトID（外部キー）
        regulation_id: 規制ID（外部キー、NULL可）
        file_path: ファイルパス
        output_format: 出力形式（デフォルト: 'pdf'）
        generated_at: 生成日時
    """
    report_id = AutoField(primary_key=True)
    session_id = ForeignKeyField('QuizSession', null=True, backref='reports')
    site_id = ForeignKeyField('Site', null=True, backref='reports')
    report_layout_id = ForeignKeyField(ReportLayout, backref='reports')
    regulation_id = ForeignKeyField('LegalRegulationMaster', null=True, backref='reports')
    file_path = CharField(max_length=500)
    output_format = CharField(max_length=20, default='pdf')
    generated_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'reports'
        indexes = (
            (('session_id',), False),
            (('site_id',), False),
            (('report_layout_id',), False),
        )


class Approval(BaseModel):
    """
    承認モデル
    
    Attributes:
        approval_id: 承認ID（主キー）
        session_id: セッションID（外部キー）
        approver_user_id: 承認者ユーザーID（外部キー）
        approval_status_id: 承認ステータスID（外部キー）
        comment: コメント
        digital_signature: 電子署名
        hash_value: ハッシュ値
        approved_at: 承認日時
    """
    approval_id = AutoField(primary_key=True)
    session_id = ForeignKeyField('QuizSession', backref='approvals')
    approver_user_id = ForeignKeyField('User', backref='approvals')
    approval_status_id = ForeignKeyField(ApprovalStatusMaster, backref='approvals')
    comment = TextField(null=True)
    digital_signature = CharField(max_length=500, null=True)
    hash_value = CharField(max_length=255, null=True)
    approved_at = DateTimeField(null=True)
    
    class Meta:
        table_name = 'approvals'
        indexes = (
            (('session_id',), False),
            (('approver_user_id',), False),
            (('approval_status_id',), False),
        )

