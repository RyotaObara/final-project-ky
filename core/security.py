# 標準ライブラリ
import secrets
from datetime import datetime, timedelta
from typing import Optional

# サードパーティライブラリ
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin

# ローカルモジュール
from models.user import User


class UserLogin(UserMixin):
    """
    Flask-Login用のユーザークラス
    
    Attributes:
        user: Userモデルインスタンス
    """
    
    def __init__(self, user: User):
        """
        初期化
        
        Args:
            user: Userモデルインスタンス
        """
        self.user = user
    
    def get_id(self) -> str:
        """
        ユーザーIDを取得（Flask-Login用）
        
        Returns:
            ユーザーID（文字列）
        """
        return str(self.user.user_id)
    
    @property
    def user_id(self) -> int:
        """
        ユーザーIDを取得
        
        Returns:
            ユーザーID
        """
        return self.user.user_id
    
    @property
    def name(self) -> str:
        """
        ユーザー名を取得
        
        Returns:
            ユーザー名
        """
        return self.user.name
    
    @property
    def role_id(self) -> int:
        """
        ロールIDを取得
        
        Returns:
            ロールID
        """
        return self.user.role_id


def hash_password(password: str) -> str:
    """
    パスワードをハッシュ化
    
    Args:
        password: 平文パスワード
    
    Returns:
        ハッシュ化されたパスワード
    """
    return generate_password_hash(password)


def verify_password(password_hash: str, password: str) -> bool:
    """
    パスワードを検証
    
    Args:
        password_hash: ハッシュ化されたパスワード
        password: 平文パスワード
    
    Returns:
        検証結果（True: 一致、False: 不一致）
    """
    return check_password_hash(password_hash, password)


def generate_qr_code_data(user_id: int) -> str:
    """
    QRコードデータを生成
    
    Args:
        user_id: ユーザーID
    
    Returns:
        QRコードデータ（JSON文字列形式）
    """
    import json
    from datetime import datetime, timedelta
    
    expiry = datetime.now() + timedelta(minutes=5)  # 5分間有効
    
    data = {
        'user_id': user_id,
        'token': secrets.token_urlsafe(32),
        'expires_at': expiry.isoformat()
    }
    
    return json.dumps(data)


def verify_qr_code_data(qr_data: str) -> Optional[int]:
    """
    QRコードデータを検証
    
    Args:
        qr_data: QRコードデータ（JSON文字列形式）
    
    Returns:
        ユーザーID（検証成功時）、None（検証失敗時）
    """
    import json
    from datetime import datetime
    
    try:
        data = json.loads(qr_data)
        user_id = data.get('user_id')
        expires_at_str = data.get('expires_at')
        token = data.get('token')
        
        if not all([user_id, expires_at_str, token]):
            return None
        
        expires_at = datetime.fromisoformat(expires_at_str)
        
        if datetime.now() > expires_at:
            return None
        
        return int(user_id)
    
    except (json.JSONDecodeError, ValueError, KeyError):
        return None


def generate_pin_code() -> str:
    """
    PINコード（4桁）を生成
    
    Returns:
        4桁のPINコード
    """
    return f'{secrets.randbelow(10000):04d}'


def get_user_by_pin_code(pin_code: str) -> Optional[User]:
    """
    PINコードからユーザーを取得（簡易実装）
    
    注意: 本番環境では、PINコードとユーザーのマッピングを
    データベースやキャッシュで管理する必要があります。
    
    Args:
        pin_code: PINコード（4桁）
    
    Returns:
        Userオブジェクト、見つからない場合はNone
    """
    # TODO: PINコードとユーザーのマッピングを実装
    # 現在は簡易実装として、PINコードが'0000'の場合のみ
    # 最初のユーザーを返す（開発用）
    if pin_code == '0000':
        try:
            return User.select().first()
        except Exception:
            return None
    
    return None

