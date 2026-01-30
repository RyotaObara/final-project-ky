# 標準ライブラリ
# （なし）

# サードパーティライブラリ
from flask_wtf import FlaskForm
from wtforms import SelectMultipleField, SelectField, TextAreaField, BooleanField
from wtforms.validators import DataRequired, Optional, Length

# ローカルモジュール
from models.report import ApprovalStatusMaster


class BulkApprovalForm(FlaskForm):
    """
    一括承認フォーム
    
    Attributes:
        session_ids: セッションID（複数選択、10件以上）
        approval_status_id: 承認ステータスID
        comment: コメント（任意）
        comment_template_id: コメントテンプレートID（任意）
        apply_signature: 電子署名を適用するか
    """
    session_ids = SelectMultipleField(
        'セッション',
        coerce=int,
        validators=[DataRequired(message='セッションを選択してください。')]
    )
    approval_status_id = SelectField(
        '承認ステータス',
        coerce=int,
        validators=[DataRequired(message='承認ステータスを選択してください。')]
    )
    comment = TextAreaField(
        'コメント',
        validators=[Optional(), Length(max=1000, message='コメントは1000文字以内です。')]
    )
    apply_signature = BooleanField(
        '電子署名を適用する'
    )

