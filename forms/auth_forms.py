# 標準ライブラリ
# （なし）

# サードパーティライブラリ
from flask_wtf import FlaskForm
from wtforms import StringField, HiddenField, SelectField
from wtforms.validators import DataRequired, Length, ValidationError, Optional

# ローカルモジュール
# （デモ用のため、検証関数のインポートは不要）


class QRCodeLoginForm(FlaskForm):
    """
    QRコードログインフォーム
    
    Attributes:
        qr_data: QRコードデータ
    """
    qr_data = HiddenField(
        'QRコードデータ',
        validators=[
            DataRequired(message='QRコードを読み取ってください。')
        ]
    )
    
    def validate_qr_data(self, field):
        """
        QRコードデータのバリデーション（デモ用：検証をスキップ）
        
        Args:
            field: QRコードデータフィールド
        
        Raises:
            ValidationError: QRコードが無効な場合
        """
        # デモ用：QRコードデータがあればOK
        if not field.data:
            raise ValidationError('QRコードを読み取ってください。')


class PINCodeLoginForm(FlaskForm):
    """
    PINコードログインフォーム
    
    Attributes:
        pin_code: PINコード（4桁）
    """
    pin_code = StringField(
        'PINコード',
        validators=[
            DataRequired(message='PINコードを入力してください。'),
            Length(min=4, max=4, message='PINコードは4桁の数字です。')
        ],
        render_kw={
            'placeholder': '0000',
            'maxlength': '4',
            'pattern': '[0-9]{4}'
        }
    )
    
    def validate_pin_code(self, field):
        """
        PINコードのバリデーション（デモ用：4桁の数字であればOK）
        
        Args:
            field: PINコードフィールド
        
        Raises:
            ValidationError: PINコードが無効な場合
        """
        if not field.data:
            raise ValidationError('PINコードを入力してください。')
        
        if not field.data.isdigit():
            raise ValidationError('PINコードは4桁の数字です。')
        
        if len(field.data) != 4:
            raise ValidationError('PINコードは4桁の数字です。')
        
        # デモ用：4桁の数字であれば検証OK（ユーザー取得の検証はスキップ）


class SignupForm(FlaskForm):
    """
    サインアップフォーム
    
    Attributes:
        name: 氏名
        email: メールアドレス
        password: パスワード
        password_confirm: パスワード確認
        account_type: アカウントタイプ（管理者/一般ユーザー）
    """
    name = StringField(
        '氏名（任意）',
        validators=[
            Optional(),  # デモ用：任意入力
            Length(max=100, message='氏名は100文字以内です。')
        ],
        render_kw={'placeholder': '任意（未入力可）'}
    )
    email = StringField(
        'メールアドレス（任意）',
        validators=[
            Optional(),  # デモ用：任意入力
            Length(max=255, message='メールアドレスは255文字以内です。')
        ],
        render_kw={'placeholder': '任意（未入力可）', 'type': 'email'}
    )
    password = StringField(
        'パスワード（任意）',
        validators=[
            Optional(),  # デモ用：任意入力
        ],
        render_kw={'type': 'password', 'placeholder': '任意（未入力可）'}
    )
    password_confirm = StringField(
        'パスワード確認（任意）',
        validators=[
            Optional()  # デモ用：任意入力
        ],
        render_kw={'type': 'password', 'placeholder': '任意（未入力可）'}
    )
    account_type = SelectField(
        'アカウントタイプ',
        choices=[
            ('worker', '一般ユーザー（現場作業員）'),
            ('admin', '管理者')
        ],
        validators=[
            DataRequired(message='アカウントタイプを選択してください。')
        ],
        default='worker'
    )
    
    def validate_password_confirm(self, field):
        """
        パスワード確認のバリデーション（デモ用：検証を緩和）
        
        Args:
            field: パスワード確認フィールド
        
        Raises:
            ValidationError: パスワードが一致しない場合
        """
        # デモ用：パスワードが入力されている場合のみ検証
        if self.password.data and field.data and self.password.data != field.data:
            raise ValidationError('パスワードが一致しません。')

