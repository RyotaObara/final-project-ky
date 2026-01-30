# 標準ライブラリ
import io
import base64
from datetime import datetime

# サードパーティライブラリ
from flask import Blueprint, render_template, request, redirect, url_for, flash, session, Response
from flask_login import login_user, current_user
from peewee import DoesNotExist
import qrcode

# ローカルモジュール
from forms.auth_forms import QRCodeLoginForm, PINCodeLoginForm, SignupForm
from services.auth_service import (
    authenticate_by_qr_code,
    authenticate_by_pin_code,
    create_login_session
)
from core.security import generate_qr_code_data

public_bp = Blueprint('public', __name__)


@public_bp.route('/', methods=['GET'])
def top():
    """
    トップ／ログイン選択画面を表示
    
    Returns:
        トップ画面のHTML
    """
    # 既にログインしている場合はホームにリダイレクト
    if current_user.is_authenticated:
        return redirect(url_for('auth.home'))
    
    return render_template('public/top.html')


@public_bp.route('/login/qr', methods=['GET', 'POST'])
def login_qr():
    """
    QRコードログイン画面を表示・処理
    
    Returns:
        QRコードログイン画面のHTMLまたはホームへのリダイレクト
    """
    # 既にログインしている場合はホームにリダイレクト
    if current_user.is_authenticated:
        return redirect(url_for('auth.home'))
    
    form = QRCodeLoginForm()
    
    if form.validate_on_submit():
        qr_data = form.qr_data.data
        
        # QRコードで認証
        user_login = authenticate_by_qr_code(qr_data)
        
        if user_login:
            # ログインセッションを作成
            create_login_session(
                user_id=user_login.user_id,
                login_method='qr',
                client_info=request.headers.get('User-Agent')
            )
            
            # Flask-Loginでログイン
            login_user(user_login, remember=True)
            
            flash('ログインに成功しました。', 'success')
            return redirect(url_for('auth.home'))
        else:
            flash('QRコードが無効または期限切れです。', 'error')
    
    # 開発用: 最初のユーザーIDでQRコードを生成（本番環境では適切な方法でユーザーを選択）
    qr_data_str = None
    qr_image_base64 = None
    
    try:
        from models.user import User
        first_user = User.select().first()
        if first_user:
            # QRコードデータを生成
            qr_data_str = generate_qr_code_data(first_user.user_id)
            
            # QRコード画像を生成
            qr = qrcode.QRCode(version=1, box_size=10, border=5)
            qr.add_data(qr_data_str)
            qr.make(fit=True)
            
            img = qr.make_image(fill_color='black', back_color='white')
            
            # 画像をBase64エンコード
            img_buffer = io.BytesIO()
            img.save(img_buffer, format='PNG')
            img_buffer.seek(0)
            qr_image_base64 = base64.b64encode(img_buffer.getvalue()).decode('utf-8')
        else:
            flash('ユーザーが登録されていません。まずユーザーを作成してください。', 'warning')
    except Exception as e:
        flash(f'QRコード生成エラー: {str(e)}', 'error')
    
    return render_template(
        'public/login_qr.html',
        form=form,
        qr_data=qr_data_str,
        qr_image_base64=qr_image_base64
    )


@public_bp.route('/login/pin', methods=['GET', 'POST'])
def login_pin():
    """
    PINコードログイン画面を表示・処理
    
    Returns:
        PINコードログイン画面のHTMLまたはホームへのリダイレクト
    """
    # 既にログインしている場合はホームにリダイレクト
    if current_user.is_authenticated:
        return redirect(url_for('auth.home'))
    
    form = PINCodeLoginForm()
    
    if form.validate_on_submit():
        pin_code = form.pin_code.data
        
        # PINコードで認証
        user_login = authenticate_by_pin_code(pin_code)
        
        if user_login:
            # ログインセッションを作成
            create_login_session(
                user_id=user_login.user_id,
                login_method='pin',
                client_info=request.headers.get('User-Agent')
            )
            
            # Flask-Loginでログイン
            login_user(user_login, remember=True)
            
            flash('ログインに成功しました。', 'success')
            return redirect(url_for('auth.home'))
        else:
            flash('PINコードが正しくありません。', 'error')
    
    return render_template('public/login_pin.html', form=form)


@public_bp.route('/login/admin', methods=['GET', 'POST'])
def login_admin():
    """
    管理者ログイン画面を表示・処理
    
    Returns:
        管理者ログイン画面のHTMLまたはホームへのリダイレクト
    """
    # 既にログインしている場合はホームにリダイレクト
    if current_user.is_authenticated:
        return redirect(url_for('auth.home'))
    
    from forms.admin_forms import AdminLoginForm
    from models.user import User, Role
    from core.security import UserLogin, verify_password
    from services.auth_service import create_login_session
    
    form = AdminLoginForm()
    
    if form.validate_on_submit():
        # デモ用：どんなメールアドレス・パスワードでも管理者としてログイン可能
        try:
            # ADMINロールを取得
            admin_role = Role.get(Role.role_name == 'ADMIN')
            
            # 入力されたメールアドレスで既存の管理者ユーザーを検索
            admin_user = User.select().where(
                (User.role_id == admin_role.role_id) &
                (User.email == form.email.data)
            ).first()
            
            # 既存の管理者ユーザーが存在しない場合は新規作成
            if admin_user is None:
                from core.security import hash_password
                from models.user import Site
                site = Site.select().first()
                if site is None:
                    site = Site.create(
                        site_name='デフォルト現場',
                        location='未設定',
                        company_name='未設定'
                    )
                
                admin_user = User.create(
                    name=f'管理者（{form.email.data}）',
                    email=form.email.data,
                    password_hash=hash_password(form.password.data),
                    role_id=admin_role.role_id,
                    team_id=None,
                    site_id=site.site_id,
                    account_status='active'
                )
            
            # ログインセッションを作成
            create_login_session(
                user_id=admin_user.user_id,
                login_method='admin',
                client_info=request.headers.get('User-Agent')
            )
            
            # Flask-Loginでログイン
            user_login = UserLogin(admin_user)
            login_user(user_login, remember=True)
            
            flash('ログインに成功しました（デモモード）。', 'success')
            return redirect(url_for('auth.home'))
        
        except Exception as e:
            import traceback
            traceback.print_exc()
            flash(f'ログインエラー: {str(e)}', 'error')
    
    return render_template('public/login_admin.html', form=form)


@public_bp.route('/signup', methods=['GET', 'POST'])
def signup():
    """
    サインアップ画面を表示・処理
    
    Returns:
        サインアップ画面のHTMLまたはホームへのリダイレクト
    """
    # 既にログインしている場合はホームにリダイレクト
    if current_user.is_authenticated:
        return redirect(url_for('auth.home'))
    
    from models.user import User, Role, Site, Team
    from core.security import UserLogin, hash_password
    from services.auth_service import create_login_session
    
    form = SignupForm()
    
    if form.validate_on_submit():
        try:
            # デモ用：メールアドレスが入力されている場合のみ重複チェック
            if form.email.data:
                existing_user = User.select().where(User.email == form.email.data).first()
                if existing_user:
                    # デモ用：重複していてもエラーにしない（既存ユーザーでログインするように促す）
                    flash('このメールアドレスは既に登録されています。別のメールアドレスを使用するか、ログインしてください。', 'warning')
                    # エラーにせず、続行
            
            # デフォルトの現場を取得（存在しない場合は作成）
            site = Site.select().first()
            if site is None:
                site = Site.create(
                    site_name='デフォルト現場',
                    location='未設定',
                    company_name='未設定'
                )
            
            # デフォルトの班を取得（存在しない場合は作成）
            # デモ用：管理者も一般ユーザーも必ず班に所属させる（データベース制約回避）
            team = Team.select().where(Team.site_id == site.site_id).first()
            if team is None:
                team = Team.create(
                    team_name=f'{site.site_name} - デフォルト班',
                    site_id=site.site_id
                )
            
            # 選択されたアカウントタイプに応じてロールを取得
            try:
                if form.account_type.data == 'admin':
                    selected_role = Role.get(Role.role_name == 'ADMIN')
                else:
                    selected_role = Role.get(Role.role_name == 'WORKER')
            except DoesNotExist:
                # デモ用：ロールが存在しない場合はWORKERロールを作成
                selected_role = Role.create(
                    role_name='WORKER',
                    description='現場作業員'
                )
            
            # ユーザー作成データを準備（デモ用：必ずteam_idを設定）
            user_data = {
                'name': form.name.data or 'ユーザー',
                'email': form.email.data or f'user_{datetime.now().timestamp()}@demo.com',
                'password_hash': hash_password(form.password.data or 'demo123'),
                'role_id': selected_role.role_id,
                'team_id': team.team_id,  # 必ずteam_idを設定
                'site_id': site.site_id,
                'account_status': 'active'
            }
            
            # ユーザーを作成
            new_user = User.create(**user_data)
            
            # ログインセッションを作成
            create_login_session(
                user_id=new_user.user_id,
                login_method='signup',
                client_info=request.headers.get('User-Agent')
            )
            
            # Flask-Loginでログイン
            user_login = UserLogin(new_user)
            login_user(user_login, remember=True)
            
            flash('アカウントを作成し、ログインしました。', 'success')
            return redirect(url_for('auth.home'))
        
        except Exception as e:
            import traceback
            traceback.print_exc()
            flash(f'アカウント作成エラー: {str(e)}', 'error')
    
    return render_template('public/signup.html', form=form)

