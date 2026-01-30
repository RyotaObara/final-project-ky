# 標準ライブラリ
# （なし）

# サードパーティライブラリ
from flask_wtf import FlaskForm
from wtforms import SelectMultipleField, SelectField, BooleanField
from wtforms.validators import DataRequired

# ローカルモジュール
from models.report import ReportLayout


class ReportGenerateForm(FlaskForm):
    """
    PDF生成フォーム
    
    Attributes:
        session_ids: セッションID（複数選択可）
        report_layout_id: レポートレイアウトID
        include_signature: 電子署名を含めるか
    """
    session_ids = SelectMultipleField(
        'セッション',
        coerce=int,
        validators=[DataRequired(message='セッションを選択してください。')]
    )
    report_layout_id = SelectField(
        'レポートレイアウト',
        coerce=int,
        validators=[DataRequired(message='レポートレイアウトを選択してください。')]
    )
    include_signature = BooleanField(
        '電子署名を含める'
    )

