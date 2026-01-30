# 標準ライブラリ
# （なし）

# サードパーティライブラリ
from flask_wtf import FlaskForm
from wtforms import StringField, HiddenField
from wtforms.validators import DataRequired, Length, ValidationError

# ローカルモジュール
from core.security import verify_qr_code_data, get_user_by_pin_code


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
        QRコードデータのバリデーション
        
        Args:
            field: QRコードデータフィールド
        
        Raises:
            ValidationError: QRコードが無効な場合
        """
        if not field.data:
            raise ValidationError('QRコードを読み取ってください。')
        
        user_id = verify_qr_code_data(field.data)
        if user_id is None:
            raise ValidationError('QRコードが無効または期限切れです。')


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
        PINコードのバリデーション
        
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
        
        user = get_user_by_pin_code(field.data)
        if user is None:
            raise ValidationError('PINコードが正しくありません。')

