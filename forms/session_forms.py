# 標準ライブラリ
# （なし）

# サードパーティライブラリ
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, DateTimeField, SelectField
from wtforms.validators import DataRequired, Optional, Length

# ローカルモジュール
from models.session import SessionTemplate
from models.user import Site, Team


class SessionCreateForm(FlaskForm):
    """
    セッション作成フォーム
    
    Attributes:
        session_name: セッション名
        description: 説明
        scheduled_start_at: 開始日時
        scheduled_end_at: 終了日時
        site_id: 現場ID
        team_id: 班ID
        target_users: 対象ユーザー（複数選択可）
        session_template_id: セッションテンプレートID
    """
    session_name = StringField(
        'セッション名',
        validators=[
            DataRequired(message='セッション名を入力してください。'),
            Length(max=200, message='セッション名は200文字以内です。')
        ]
    )
    description = TextAreaField(
        '説明',
        validators=[Optional(), Length(max=1000, message='説明は1000文字以内です。')]
    )
    scheduled_start_at = DateTimeField(
        '開始日時',
        validators=[DataRequired(message='開始日時を入力してください。')],
        format='%Y-%m-%d %H:%M'
    )
    scheduled_end_at = DateTimeField(
        '終了日時',
        validators=[DataRequired(message='終了日時を入力してください。')],
        format='%Y-%m-%d %H:%M'
    )
    site_id = SelectField(
        '現場',
        coerce=int,
        validators=[DataRequired(message='現場を選択してください。')]
    )
    team_id = SelectField(
        '班',
        coerce=int,
        validators=[Optional()]
    )
    session_template_id = SelectField(
        'セッションテンプレート',
        coerce=int,
        validators=[Optional()]
    )


class SessionEditForm(FlaskForm):
    """
    セッション編集フォーム
    
    Attributes:
        session_name: セッション名
        description: 説明
        scheduled_start_at: 開始日時
        scheduled_end_at: 終了日時
    """
    session_name = StringField(
        'セッション名',
        validators=[
            DataRequired(message='セッション名を入力してください。'),
            Length(max=200, message='セッション名は200文字以内です。')
        ]
    )
    description = TextAreaField(
        '説明',
        validators=[Optional(), Length(max=1000, message='説明は1000文字以内です。')]
    )
    scheduled_start_at = DateTimeField(
        '開始日時',
        validators=[DataRequired(message='開始日時を入力してください。')],
        format='%Y-%m-%d %H:%M'
    )
    scheduled_end_at = DateTimeField(
        '終了日時',
        validators=[DataRequired(message='終了日時を入力してください。')],
        format='%Y-%m-%d %H:%M'
    )

