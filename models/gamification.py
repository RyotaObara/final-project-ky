# 標準ライブラリ
import json
from datetime import datetime
from typing import Optional, Dict

# サードパーティライブラリ
from peewee import AutoField, CharField, DateTimeField, ForeignKeyField, IntegerField, TextField

# ローカルモジュール
from models.base import BaseModel


class PointRule(BaseModel):
    """
    ポイントルールモデル
    
    Attributes:
        point_rule_id: ポイントルールID（主キー）
        rule_name: ルール名（ユニーク）
        event_type: イベント種別
        points: ポイント数
        conditions_json: 条件式（JSON文字列）
        created_at: 作成日時
    """
    point_rule_id = AutoField(primary_key=True)
    rule_name = CharField(max_length=100, unique=True)
    event_type = CharField(max_length=50)
    points = IntegerField(default=0)
    conditions_json = TextField(null=True)
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'point_rules'


class LevelMaster(BaseModel):
    """
    レベルマスタモデル
    
    Attributes:
        level_id: レベルID（主キー）
        level_name: レベル名（ユニーク）
        min_experience: 最小経験値
        max_experience: 最大経験値
        created_at: 作成日時
    """
    level_id = AutoField(primary_key=True)
    level_name = CharField(max_length=50, unique=True)
    min_experience = IntegerField(default=0)
    max_experience = IntegerField()
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'level_masters'


class BadgeMaster(BaseModel):
    """
    バッジマスタモデル
    
    Attributes:
        badge_id: バッジID（主キー）
        badge_name: バッジ名（ユニーク）
        icon_path: アイコンパス
        condition_json: 付与条件式（JSON文字列）
        created_at: 作成日時
    """
    badge_id = AutoField(primary_key=True)
    badge_name = CharField(max_length=100, unique=True)
    icon_path = CharField(max_length=255, null=True)
    condition_json = TextField(null=True)  # JSON文字列として保存
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'badge_masters'
    
    def get_condition(self) -> Dict:
        """
        JSON文字列を辞書に変換
        
        Returns:
            条件の辞書
        """
        return json.loads(self.condition_json) if self.condition_json else {}
    
    def set_condition(self, condition: Dict) -> None:
        """
        辞書をJSON文字列に変換
        
        Args:
            condition: 条件の辞書
        """
        self.condition_json = json.dumps(condition, ensure_ascii=False)


class RankingScopeMaster(BaseModel):
    """
    ランキングスコープマスタモデル
    
    Attributes:
        ranking_scope_id: ランキングスコープID（主キー）
        scope_name: スコープ名（ユニーク）
        description: 説明
        created_at: 作成日時
    """
    ranking_scope_id = AutoField(primary_key=True)
    scope_name = CharField(max_length=50, unique=True)
    description = TextField(null=True)
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'ranking_scope_masters'


class PointTransaction(BaseModel):
    """
    ポイント取引モデル
    
    Attributes:
        point_tx_id: ポイント取引ID（主キー）
        user_id: ユーザーID（外部キー）
        point_rule_id: ポイントルールID（外部キー）
        points: ポイント数
        reason: 理由
        created_at: 作成日時
    """
    point_tx_id = AutoField(primary_key=True)
    user_id = ForeignKeyField('User', backref='point_transactions')
    point_rule_id = ForeignKeyField(PointRule, backref='transactions')
    points = IntegerField(default=0)
    reason = CharField(max_length=255, null=True)
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'point_transactions'
        indexes = (
            (('user_id',), False),
            (('point_rule_id',), False),
            (('created_at',), False),
        )


class UserLevelStatus(BaseModel):
    """
    ユーザーレベル状態モデル
    
    Attributes:
        user_level_status_id: ユーザーレベル状態ID（主キー）
        user_id: ユーザーID（外部キー、ユニーク）
        level_id: レベルID（外部キー）
        experience_points: 経験値
        updated_at: 更新日時
    """
    user_level_status_id = AutoField(primary_key=True)
    user_id = ForeignKeyField('User', unique=True, backref='level_status')
    level_id = ForeignKeyField(LevelMaster, backref='user_statuses')
    experience_points = IntegerField(default=0)
    updated_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'user_level_statuses'


class UserBadge(BaseModel):
    """
    ユーザーバッジモデル
    
    Attributes:
        user_badge_id: ユーザーバッジID（主キー）
        user_id: ユーザーID（外部キー）
        badge_id: バッジID（外部キー）
        awarded_at: 付与日時
        achievement_condition: 達成条件
    """
    user_badge_id = AutoField(primary_key=True)
    user_id = ForeignKeyField('User', backref='user_badges')
    badge_id = ForeignKeyField(BadgeMaster, backref='user_badges')
    awarded_at = DateTimeField(default=datetime.now)
    achievement_condition = TextField(null=True)
    
    class Meta:
        table_name = 'user_badges'
        indexes = (
            (('user_id',), False),
            (('badge_id',), False),
            (('user_id', 'badge_id'), True),  # UNIQUE制約
        )


class RankingSnapshot(BaseModel):
    """
    ランキングスナップショットモデル
    
    Attributes:
        ranking_snapshot_id: ランキングスナップショットID（主キー）
        user_id: ユーザーID（外部キー）
        ranking_scope_id: ランキングスコープID（外部キー）
        rank: 順位
        score: スコア
        snapshot_date: スナップショット日時
    """
    ranking_snapshot_id = AutoField(primary_key=True)
    user_id = ForeignKeyField('User', backref='ranking_snapshots')
    ranking_scope_id = ForeignKeyField(RankingScopeMaster, backref='snapshots')
    rank = IntegerField()
    score = IntegerField(default=0)
    snapshot_date = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'ranking_snapshots'
        indexes = (
            (('user_id',), False),
            (('ranking_scope_id',), False),
            (('snapshot_date',), False),
        )

