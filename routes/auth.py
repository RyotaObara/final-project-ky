# 標準ライブラリ
# （なし）

# サードパーティライブラリ
from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user, logout_user

# ローカルモジュール
from models.user import User, Role

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/home', methods=['GET'])
@login_required
def home():
    """
    ホーム／ロール別メニュー画面を表示
    
    Returns:
        ホーム画面のHTML
    """
    # ユーザー情報を取得
    user = User.get(User.user_id == current_user.user_id)
    role = Role.get(Role.role_id == user.role_id)
    
    return render_template(
        'auth/home.html',
        user=user,
        role=role
    )


@auth_bp.route('/logout', methods=['POST'])
@login_required
def logout():
    """
    ログアウト処理
    
    Returns:
        トップ画面へのリダイレクト
    """
    logout_user()
    flash('ログアウトしました。', 'info')
    return redirect(url_for('public.top'))

