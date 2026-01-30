# 標準ライブラリ
from datetime import datetime
from typing import Optional

# サードパーティライブラリ
from peewee import AutoField, CharField, DateTimeField, ForeignKeyField, TextField

# ローカルモジュール
from models.base import BaseModel


class Photo(BaseModel):
    """
    現場写真モデル
    
    Attributes:
        photo_id: 写真ID（主キー）
        user_id: ユーザーID（外部キー）
        site_id: 現場ID（外部キー）
        file_path: ファイルパス
        taken_at: 撮影日時
        uploaded_at: アップロード日時
    """
    photo_id = AutoField(primary_key=True)
    user_id = ForeignKeyField('User', backref='photos')
    site_id = ForeignKeyField('Site', backref='photos')
    file_path = CharField(max_length=500)
    taken_at = DateTimeField(null=True)
    uploaded_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'photos'
        indexes = (
            (('user_id',), False),
            (('site_id',), False),
        )


class NearMissReport(BaseModel):
    """
    ヒヤリハット報告モデル
    
    Attributes:
        near_miss_id: ヒヤリハットID（主キー）
        user_id: ユーザーID（外部キー）
        site_id: 現場ID（外部キー）
        hazard_category_id: 危険種別ID（外部キー、NULL可）
        occurred_at: 発生日時
        location: 場所
        description: 状況説明
        reported_at: 報告日時
    """
    near_miss_id = AutoField(primary_key=True)
    user_id = ForeignKeyField('User', backref='near_miss_reports')
    site_id = ForeignKeyField('Site', backref='near_miss_reports')
    hazard_category_id = ForeignKeyField('HazardCategory', null=True, backref='near_miss_reports')
    occurred_at = DateTimeField()
    location = CharField(max_length=255, null=True)
    description = TextField()
    reported_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'near_miss_reports'
        indexes = (
            (('user_id',), False),
            (('site_id',), False),
            (('hazard_category_id',), False),
            (('reported_at',), False),
        )


class IncidentReport(BaseModel):
    """
    事故・インシデント報告モデル
    
    Attributes:
        incident_id: インシデントID（主キー）
        user_id: ユーザーID（外部キー）
        site_id: 現場ID（外部キー）
        severity: 重大度
        damage_description: 被害内容
        countermeasure: 対策内容
        occurred_at: 発生日時
        reported_at: 報告日時
    """
    incident_id = AutoField(primary_key=True)
    user_id = ForeignKeyField('User', backref='incident_reports')
    site_id = ForeignKeyField('Site', backref='incident_reports')
    severity = CharField(max_length=50)
    damage_description = TextField(null=True)
    countermeasure = TextField(null=True)
    occurred_at = DateTimeField()
    reported_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'incident_reports'
        indexes = (
            (('user_id',), False),
            (('site_id',), False),
            (('severity',), False),
            (('reported_at',), False),
        )

