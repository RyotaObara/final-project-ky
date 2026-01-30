# 標準ライブラリ
from datetime import datetime
from typing import Optional

# サードパーティライブラリ
from peewee import AutoField, CharField, DateTimeField, TextField

# ローカルモジュール
from models.base import BaseModel


class HazardCategory(BaseModel):
    """
    危険種別マスタモデル
    
    Attributes:
        hazard_category_id: 危険種別ID（主キー）
        category_name: 危険種別名（ユニーク）
        description: 説明
        created_at: 作成日時
    """
    hazard_category_id = AutoField(primary_key=True)
    category_name = CharField(max_length=100, unique=True)
    description = TextField(null=True)
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'hazard_categories'


class LegalRegulationMaster(BaseModel):
    """
    法令・規制マスタモデル
    
    Attributes:
        regulation_id: 規制ID（主キー）
        regulation_name: 法令名（ユニーク）
        description: 説明
        created_at: 作成日時
    """
    regulation_id = AutoField(primary_key=True)
    regulation_name = CharField(max_length=200, unique=True)
    description = TextField(null=True)
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'legal_regulation_masters'


class Config(BaseModel):
    """
    システム設定モデル
    
    Attributes:
        config_key: 設定キー（主キー）
        config_value: 設定値
        description: 説明
        updated_at: 更新日時
    """
    config_key = CharField(max_length=100, primary_key=True)
    config_value = TextField()
    description = TextField(null=True)
    updated_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'configs'

