# 標準ライブラリ
from datetime import datetime

# サードパーティライブラリ
from peewee import IntegrityError

# ローカルモジュール
from models.user import User, Role, Site, Team
from core.security import hash_password
from seeds.master_data import seed_all_master_data


def seed_teams(sites, roles):
    """
    班データを投入
    
    Args:
        sites: 現場リスト
        roles: ロール辞書
    
    Returns:
        作成された班のリスト
    """
    teams = []
    
    # 各現場に2つの班を作成
    for site in sites:
        for i in range(1, 3):
            team_data = {
                'team_name': f'{site.site_name} - 班{i}',
                'site_id': site.site_id
            }
            
            try:
                team = Team.create(**team_data)
                teams.append(team)
            except IntegrityError:
                team = Team.get(
                    (Team.team_name == team_data['team_name']) &
                    (Team.site_id == site.site_id)
                )
                teams.append(team)
    
    return teams


def seed_users(roles, sites, teams):
    """
    テストユーザーデータを投入
    
    Args:
        roles: ロール辞書
        sites: 現場リスト
        teams: 班リスト
    
    Returns:
        作成されたユーザーのリスト
    """
    # デフォルトパスワードハッシュ（開発用）
    default_password_hash = hash_password('password123')
    
    users_data = [
        # 現場作業員（PIN: 0000でログイン可能）
        {
            'name': '田中 太郎',
            'email': 'tanaka@example.com',
            'password_hash': default_password_hash,
            'role_id': roles['WORKER'].role_id,
            'team_id': teams[0].team_id if teams else None,
            'site_id': sites[0].site_id if sites else None,
            'account_status': 'active'
        },
        {
            'name': '佐藤 花子',
            'email': 'sato@example.com',
            'password_hash': default_password_hash,
            'role_id': roles['WORKER'].role_id,
            'team_id': teams[0].team_id if teams else None,
            'site_id': sites[0].site_id if sites else None,
            'account_status': 'active'
        },
        {
            'name': '鈴木 一郎',
            'email': 'suzuki@example.com',
            'password_hash': default_password_hash,
            'role_id': roles['WORKER'].role_id,
            'team_id': teams[1].team_id if len(teams) > 1 else None,
            'site_id': sites[0].site_id if sites else None,
            'account_status': 'active'
        },
        # 班長
        {
            'name': '山田 班長',
            'email': 'yamada@example.com',
            'password_hash': default_password_hash,
            'role_id': roles['TEAM_LEADER'].role_id,
            'team_id': teams[0].team_id if teams else None,
            'site_id': sites[0].site_id if sites else None,
            'account_status': 'active'
        },
        {
            'name': '中村 班長',
            'email': 'nakamura@example.com',
            'password_hash': default_password_hash,
            'role_id': roles['TEAM_LEADER'].role_id,
            'team_id': teams[1].team_id if len(teams) > 1 else None,
            'site_id': sites[0].site_id if sites else None,
            'account_status': 'active'
        },
        # 現場監督
        {
            'name': '高橋 監督',
            'email': 'takahashi@example.com',
            'password_hash': default_password_hash,
            'role_id': roles['SITE_MANAGER'].role_id,
            'team_id': None,
            'site_id': sites[0].site_id if sites else None,
            'account_status': 'active'
        },
        {
            'name': '伊藤 監督',
            'email': 'ito@example.com',
            'password_hash': default_password_hash,
            'role_id': roles['SITE_MANAGER'].role_id,
            'team_id': None,
            'site_id': sites[1].site_id if len(sites) > 1 else None,
            'account_status': 'active'
        },
        # 管理者
        {
            'name': '管理者',
            'email': 'admin@example.com',
            'password_hash': default_password_hash,
            'role_id': roles['ADMIN'].role_id,
            'team_id': None,
            'site_id': sites[0].site_id if sites else None,
            'account_status': 'active'
        }
    ]
    
    users = []
    for data in users_data:
        try:
            user = User.create(**data)
            users.append(user)
        except IntegrityError:
            user = User.get(User.email == data['email'])
            # 既存ユーザーの情報を更新
            for key, value in data.items():
                if key != 'email':
                    setattr(user, key, value)
            user.save()
            users.append(user)
    
    # 班長を班のリーダーに設定
    if len(teams) > 0 and len(users) > 3:
        team_leader1 = next((u for u in users if u.role_id == roles['TEAM_LEADER'].role_id and u.team_id == teams[0].team_id), None)
        if team_leader1:
            teams[0].leader_user_id = team_leader1.user_id
            teams[0].save()
    
    if len(teams) > 1 and len(users) > 4:
        team_leader2 = next((u for u in users if u.role_id == roles['TEAM_LEADER'].role_id and u.team_id == teams[1].team_id), None)
        if team_leader2:
            teams[1].leader_user_id = team_leader2.user_id
            teams[1].save()
    
    return users


def seed_all_test_data():
    """
    すべてのテストデータを投入
    
    Returns:
        投入されたテストデータの辞書
    """
    print('テストデータの投入を開始します...')
    
    # マスタデータを先に投入
    master_data = seed_all_master_data()
    
    # 班データを投入
    teams = seed_teams(master_data['sites'], master_data['roles'])
    print(f'班: {len(teams)}件投入')
    
    # ユーザーデータを投入
    users = seed_users(master_data['roles'], master_data['sites'], teams)
    print(f'ユーザー: {len(users)}件投入')
    
    print('テストデータの投入が完了しました。')
    print('')
    print('=== ログイン情報 ===')
    print('PINコード: 0000 (最初のユーザーでログイン可能)')
    print('メールアドレス: tanaka@example.com')
    print('パスワード: password123')
    print('')
    
    return {
        'master_data': master_data,
        'teams': teams,
        'users': users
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
        seed_all_test_data()
    finally:
        database.close()

