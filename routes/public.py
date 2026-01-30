# 標準ライブラリ
# （なし）

# サードパーティライブラリ
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from flask_login import login_user, current_user

# ローカルモジュール
from forms.auth_forms import QRCodeLoginForm, PINCodeLoginForm
from services.auth_service import (
    authenticate_by_qr_code,
    authenticate_by_pin_code,
    create_login_session
)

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
    
    return render_template('public/login_qr.html', form=form)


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

