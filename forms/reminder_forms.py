# 標準ライブラリ
# （なし）

# サードパーティライブラリ
from flask_wtf import FlaskForm
from wtforms import SelectMultipleField, SelectField, TextAreaField
from wtforms.validators import DataRequired, Optional

# ローカルモジュール
from models.notification import ReminderTemplate
from models.user import User


class ReminderSendForm(FlaskForm):
    """
    リマインダー送信フォーム
    
    Attributes:
        target_user_ids: 対象ユーザーID（複数選択可）
        reminder_template_id: リマインダーテンプレートID
        message: メッセージ（任意）
    """
    target_user_ids = SelectMultipleField(
        '対象ユーザー',
        coerce=int,
        validators=[DataRequired(message='対象ユーザーを選択してください。')]
    )
    reminder_template_id = SelectField(
        'リマインダーテンプレート',
        coerce=int,
        validators=[DataRequired(message='リマインダーテンプレートを選択してください。')]
    )
    message = TextAreaField(
        'メッセージ',
        validators=[Optional()]
    )

