# 標準ライブラリ
from datetime import datetime, timedelta
from typing import Optional

# サードパーティライブラリ
from peewee import DoesNotExist

# ローカルモジュール
from models.user import User
from models.log import LoginSession
from core.security import (
    verify_qr_code_data,
    get_user_by_pin_code,
    UserLogin
)


def authenticate_by_qr_code(qr_data: str) -> Optional[UserLogin]:
    """
    QRコードで認証（デモ用：どんなQRコードデータでも最初のユーザーとしてログイン可能）
    
    Args:
        qr_data: QRコードデータ（JSON文字列形式）
    
    Returns:
        UserLoginオブジェクト（認証成功時）、None（認証失敗時）
    """
    # デモ用：QRコードデータの検証をスキップし、最初のユーザーを返す
    try:
        user = User.select().first()
        if user is None:
            return None
        
        # アカウント状態チェック
        if user.account_status != 'active':
            return None
        
        return UserLogin(user)
    
    except Exception:
        return None


def authenticate_by_pin_code(pin_code: str) -> Optional[UserLogin]:
    """
    PINコードで認証
    
    Args:
        pin_code: PINコード（4桁）
    
    Returns:
        UserLoginオブジェクト（認証成功時）、None（認証失敗時）
    """
    user = get_user_by_pin_code(pin_code)
    if user is None:
        return None
    
    # アカウント状態チェック
    if user.account_status != 'active':
        return None
    
    return UserLogin(user)


def create_login_session(
    user_id: int,
    login_method: str,
    client_info: Optional[str] = None
) -> LoginSession:
    """
    ログインセッションを作成
    
    Args:
        user_id: ユーザーID
        login_method: ログイン方法（'qr' または 'pin'）
        client_info: クライアント情報
    
    Returns:
        LoginSessionオブジェクト
    """
    started_at = datetime.now()
    expires_at = started_at + timedelta(minutes=30)
    
    session = LoginSession.create(
        user_id=user_id,
        login_method=login_method,
        client_info=client_info,
        started_at=started_at,
        expires_at=expires_at
    )
    
    return session


def get_user_by_id(user_id: int) -> Optional[User]:
    """
    ユーザーIDからユーザーを取得
    
    Args:
        user_id: ユーザーID
    
    Returns:
        Userオブジェクト、存在しない場合はNone
    """
    try:
        return User.get(User.user_id == user_id)
    except DoesNotExist:
        return None

