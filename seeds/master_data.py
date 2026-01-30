# 標準ライブラリ
from datetime import datetime

# サードパーティライブラリ
from peewee import IntegrityError

# ローカルモジュール
from models.user import Role, Site, Team
from models.gamification import PointRule, LevelMaster, BadgeMaster, RankingScopeMaster
from models.master import HazardCategory, LegalRegulationMaster
from models.notification import NotificationTemplate, ReminderTemplate
from models.report import ReportLayout, ApprovalStatusMaster
from models.quiz import QuizTemplate, QuestionTemplate
from models.session import SessionTemplate


def seed_roles():
    """
    ロールマスタデータを投入
    
    Returns:
        作成されたロールの辞書
    """
    roles_data = [
        {
            'role_name': 'WORKER',
            'description': '現場作業員'
        },
        {
            'role_name': 'TEAM_LEADER',
            'description': '班長'
        },
        {
            'role_name': 'SITE_MANAGER',
            'description': '現場監督'
        },
        {
            'role_name': 'ADMIN',
            'description': '管理者'
        }
    ]
    
    roles = {}
    for data in roles_data:
        try:
            role = Role.create(**data)
            roles[data['role_name']] = role
        except IntegrityError:
            role = Role.get(Role.role_name == data['role_name'])
            roles[data['role_name']] = role
    
    return roles


def seed_sites():
    """
    現場マスタデータを投入
    
    Returns:
        作成された現場のリスト
    """
    sites_data = [
        {
            'site_name': '東京建設現場A',
            'location': '東京都千代田区',
            'company_name': 'サンプル建設株式会社'
        },
        {
            'site_name': '大阪建設現場B',
            'location': '大阪府大阪市',
            'company_name': 'サンプル建設株式会社'
        }
    ]
    
    sites = []
    for data in sites_data:
        try:
            site = Site.create(**data)
            sites.append(site)
        except IntegrityError:
            site = Site.get(Site.site_name == data['site_name'])
            sites.append(site)
    
    return sites


def seed_point_rules():
    """
    ポイントルールマスタデータを投入
    
    Returns:
        作成されたポイントルールの辞書
    """
    rules_data = [
        {
            'rule_name': 'クイズ正解',
            'event_type': 'quiz_correct',
            'points': 10,
            'conditions_json': None
        },
        {
            'rule_name': 'クイズ完了',
            'event_type': 'quiz_complete',
            'points': 5,
            'conditions_json': None
        },
        {
            'rule_name': '連続正解',
            'event_type': 'streak_correct',
            'points': 20,
            'conditions_json': '{"streak_count": 5}'
        }
    ]
    
    rules = {}
    for data in rules_data:
        try:
            rule = PointRule.create(**data)
            rules[data['rule_name']] = rule
        except IntegrityError:
            rule = PointRule.get(PointRule.rule_name == data['rule_name'])
            rules[data['rule_name']] = rule
    
    return rules


def seed_level_masters():
    """
    レベルマスタデータを投入
    
    Returns:
        作成されたレベルマスタのリスト
    """
    levels_data = [
        {
            'level_name': 'レベル1',
            'min_experience': 0,
            'max_experience': 100
        },
        {
            'level_name': 'レベル2',
            'min_experience': 101,
            'max_experience': 300
        },
        {
            'level_name': 'レベル3',
            'min_experience': 301,
            'max_experience': 600
        },
        {
            'level_name': 'レベル4',
            'min_experience': 601,
            'max_experience': 1000
        },
        {
            'level_name': 'レベル5',
            'min_experience': 1001,
            'max_experience': 999999
        }
    ]
    
    levels = []
    for data in levels_data:
        try:
            level = LevelMaster.create(**data)
            levels.append(level)
        except IntegrityError:
            level = LevelMaster.get(LevelMaster.level_name == data['level_name'])
            levels.append(level)
    
    return levels


def seed_badge_masters():
    """
    バッジマスタデータを投入
    
    Returns:
        作成されたバッジマスタのリスト
    """
    badges_data = [
        {
            'badge_name': '初回クリア',
            'badge_description': '初めてクイズを完了しました',
            'badge_icon_path': 'static/images/badges/first_clear.png',
            'condition_json': '{"event_type": "quiz_complete", "count": 1}'
        },
        {
            'badge_name': '10回クリア',
            'badge_description': '10回クイズを完了しました',
            'badge_icon_path': 'static/images/badges/10_clear.png',
            'condition_json': '{"event_type": "quiz_complete", "count": 10}'
        },
        {
            'badge_name': 'パーフェクト',
            'badge_description': '全問正解でクイズを完了しました',
            'badge_icon_path': 'static/images/badges/perfect.png',
            'condition_json': '{"event_type": "quiz_perfect", "count": 1}'
        }
    ]
    
    badges = []
    for data in badges_data:
        try:
            badge = BadgeMaster.create(**data)
            badges.append(badge)
        except IntegrityError:
            badge = BadgeMaster.get(BadgeMaster.badge_name == data['badge_name'])
            badges.append(badge)
    
    return badges


def seed_ranking_scope_masters():
    """
    ランキングスコープマスタデータを投入
    
    Returns:
        作成されたランキングスコープマスタのリスト
    """
    scopes_data = [
        {
            'scope_name': '全体',
            'scope_description': '全ユーザー'
        },
        {
            'scope_name': '現場',
            'scope_description': '同一現場内'
        },
        {
            'scope_name': '班',
            'scope_description': '同一班内'
        }
    ]
    
    scopes = []
    for data in scopes_data:
        try:
            scope = RankingScopeMaster.create(**data)
            scopes.append(scope)
        except IntegrityError:
            scope = RankingScopeMaster.get(RankingScopeMaster.scope_name == data['scope_name'])
            scopes.append(scope)
    
    return scopes


def seed_hazard_categories():
    """
    危険カテゴリマスタデータを投入
    
    Returns:
        作成された危険カテゴリのリスト
    """
    categories_data = [
        {
            'category_name': '転落',
            'category_description': '高所作業での転落リスク'
        },
        {
            'category_name': '感電',
            'category_description': '電気作業での感電リスク'
        },
        {
            'category_name': '機械災害',
            'category_description': '機械操作での災害リスク'
        },
        {
            'category_name': '火災',
            'category_description': '火災発生リスク'
        }
    ]
    
    categories = []
    for data in categories_data:
        try:
            category = HazardCategory.create(**data)
            categories.append(category)
        except IntegrityError:
            category = HazardCategory.get(HazardCategory.category_name == data['category_name'])
            categories.append(category)
    
    return categories


def seed_approval_status_masters():
    """
    承認ステータスマスタデータを投入
    
    Returns:
        作成された承認ステータスマスタのリスト
    """
    statuses_data = [
        {
            'status_name': 'pending',
            'status_label': '承認待ち',
            'status_description': '承認待ち状態'
        },
        {
            'status_name': 'approved',
            'status_label': '承認済み',
            'status_description': '承認済み状態'
        },
        {
            'status_name': 'rejected',
            'status_label': '却下',
            'status_description': '却下状態'
        }
    ]
    
    statuses = []
    for data in statuses_data:
        try:
            status = ApprovalStatusMaster.create(**data)
            statuses.append(status)
        except IntegrityError:
            status = ApprovalStatusMaster.get(ApprovalStatusMaster.status_name == data['status_name'])
            statuses.append(status)
    
    return statuses


def seed_all_master_data():
    """
    すべてのマスタデータを投入
    
    Returns:
        投入されたマスタデータの辞書
    """
    print('マスタデータの投入を開始します...')
    
    roles = seed_roles()
    print(f'ロール: {len(roles)}件投入')
    
    sites = seed_sites()
    print(f'現場: {len(sites)}件投入')
    
    point_rules = seed_point_rules()
    print(f'ポイントルール: {len(point_rules)}件投入')
    
    levels = seed_level_masters()
    print(f'レベルマスタ: {len(levels)}件投入')
    
    badges = seed_badge_masters()
    print(f'バッジマスタ: {len(badges)}件投入')
    
    scopes = seed_ranking_scope_masters()
    print(f'ランキングスコープマスタ: {len(scopes)}件投入')
    
    categories = seed_hazard_categories()
    print(f'危険カテゴリ: {len(categories)}件投入')
    
    statuses = seed_approval_status_masters()
    print(f'承認ステータスマスタ: {len(statuses)}件投入')
    
    print('マスタデータの投入が完了しました。')
    
    return {
        'roles': roles,
        'sites': sites,
        'point_rules': point_rules,
        'levels': levels,
        'badges': badges,
        'scopes': scopes,
        'categories': categories,
        'statuses': statuses
    }


if __name__ == '__main__':
    import sys
    from pathlib import Path
    
    # プロジェクトルートをパスに追加
    project_root = Path(__file__).parent.parent
    sys.path.insert(0, str(project_root))
    
    from models.base import database
    
    database.connect()
    try:
        seed_all_master_data()
    finally:
        database.close()

