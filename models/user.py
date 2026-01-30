# 標準ライブラリ
from datetime import datetime
from typing import Optional

# サードパーティライブラリ
from peewee import AutoField, CharField, DateTimeField, ForeignKeyField, IntegerField, TextField

# ローカルモジュール
from models.base import BaseModel


class Role(BaseModel):
    """
    ロールモデル
    
    Attributes:
        role_id: ロールID（主キー）
        role_name: ロール名（ユニーク）
        description: 説明
        created_at: 作成日時
    """
    role_id = AutoField(primary_key=True)
    role_name = CharField(max_length=50, unique=True)
    description = TextField(null=True)
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'roles'


class Site(BaseModel):
    """
    現場モデル
    
    Attributes:
        site_id: 現場ID（主キー）
        site_name: 現場名
        location: 所在地
        company_name: 企業・事業所名
        created_at: 作成日時
    """
    site_id = AutoField(primary_key=True)
    site_name = CharField(max_length=100)
    location = CharField(max_length=255, null=True)
    company_name = CharField(max_length=255, null=True)
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'sites'


class Team(BaseModel):
    """
    班モデル
    
    Attributes:
        team_id: 班ID（主キー）
        team_name: 班名
        site_id: 所属現場ID（外部キー）
        leader_user_id: 班長ユーザーID（外部キー、NULL可）
        created_at: 作成日時
    """
    team_id = AutoField(primary_key=True)
    team_name = CharField(max_length=100)
    site_id = ForeignKeyField(Site, backref='teams')
    leader_user_id = IntegerField(null=True)  # 後でForeignKeyFieldに置き換え
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'teams'
        indexes = (
            (('site_id',), False),
            (('leader_user_id',), False),
        )


class User(BaseModel):
    """
    ユーザーモデル
    
    Attributes:
        user_id: ユーザーID（主キー）
        name: 氏名
        email: メールアドレス（ユニーク）
        password_hash: パスワードハッシュ
        role_id: ロールID（外部キー）
        team_id: 班ID（外部キー）
        site_id: 現場ID（外部キー）
        account_status: アカウント状態（デフォルト: 'active'）
        created_at: 作成日時
        updated_at: 更新日時
    """
    user_id = AutoField(primary_key=True)
    name = CharField(max_length=100)
    email = CharField(max_length=255, unique=True)
    password_hash = CharField(max_length=255)
    role_id = ForeignKeyField(Role, backref='users')
    team_id = IntegerField()
    site_id = ForeignKeyField(Site, backref='users')
    account_status = CharField(max_length=50, default='active')
    created_at = DateTimeField(default=datetime.now)
    updated_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'users'
        indexes = (
            (('role_id',), False),
            (('team_id',), False),
            (('site_id',), False),
            (('account_status',), False),
        )


# 循環参照を解決するために、モデル定義後にForeignKeyFieldを設定
# PeeWeeでは、循環参照を解決するために、モデル定義後にForeignKeyFieldを設定する必要があります
def _resolve_circular_refs():
    """循環参照を解決する"""
    # Team.leader_user_idをForeignKeyFieldに置き換え
    Team._meta.remove_field('leader_user_id')
    Team.leader_user_id = ForeignKeyField(User, null=True, backref='led_teams')
    Team._meta.add_field('leader_user_id', Team.leader_user_id)
    
    # User.team_idをForeignKeyFieldに置き換え
    User._meta.remove_field('team_id')
    User.team_id = ForeignKeyField(Team, null=True, backref='members')  # null=Trueを追加（管理者は班に所属しない場合があるため）
    User._meta.add_field('team_id', User.team_id)

# モデル定義後に循環参照を解決
_resolve_circular_refs()

