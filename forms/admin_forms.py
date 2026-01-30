# 標準ライブラリ
# （なし）

# サードパーティライブラリ
from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, TextAreaField, SelectField, DateField
from wtforms.validators import DataRequired, Optional, Length

# ローカルモジュール
from utils.validators import validate_file_size


class AdminLoginForm(FlaskForm):
    """
    管理者ログインフォーム（デモ用：バリデーションを緩和）
    
    Attributes:
        email: メールアドレス
        password: パスワード
    """
    email = StringField(
        'メールアドレス',
        validators=[
            DataRequired(message='メールアドレスを入力してください。'),
            Length(max=255, message='メールアドレスは255文字以内です。')
        ],
        render_kw={'placeholder': '任意のメールアドレス（デモ用）'}
    )
    password = StringField(
        'パスワード',
        validators=[
            DataRequired(message='パスワードを入力してください。')
            # デモ用：パスワードの最小長制限を削除
        ],
        render_kw={'type': 'password', 'placeholder': '任意のパスワード（デモ用）'}
    )


class DailyWorkUploadForm(FlaskForm):
    """
    日次作業情報アップロードフォーム
    
    Attributes:
        work_date: 作業日
        site_id: 現場ID
        process_name: 工程名
        work_content: 作業内容
        photo: 写真ファイル
    """
    work_date = DateField(
        '作業日',
        validators=[DataRequired(message='作業日を選択してください。')],
        format='%Y-%m-%d'
    )
    site_id = SelectField(
        '現場',
        coerce=int,
        validators=[DataRequired(message='現場を選択してください。')]
    )
    process_name = StringField(
        '工程名',
        validators=[
            DataRequired(message='工程名を入力してください。'),
            Length(max=200, message='工程名は200文字以内です。')
        ]
    )
    work_content = TextAreaField(
        '作業内容',
        validators=[
            DataRequired(message='作業内容を入力してください。'),
            Length(max=2000, message='作業内容は2000文字以内です。')
        ],
        render_kw={'rows': 5}
    )
    photo = FileField(
        '写真',
        validators=[
            DataRequired(message='写真を選択してください。'),
            FileAllowed(['jpg', 'jpeg', 'png'], message='JPEGまたはPNG形式のファイルを選択してください。'),
            validate_file_size(max_size=10 * 1024 * 1024)  # 10MB
        ]
    )

