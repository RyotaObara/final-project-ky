# 標準ライブラリ
# （なし）

# サードパーティライブラリ
from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import IntegerField, SelectField
from wtforms.validators import DataRequired, NumberRange

# ローカルモジュール
from utils.validators import validate_file_size


class PhotoUploadForm(FlaskForm):
    """
    写真アップロードフォーム
    
    Attributes:
        photo: 写真ファイル
        site_id: 現場ID
    """
    photo = FileField(
        '写真',
        validators=[
            DataRequired(message='写真を選択してください。'),
            FileAllowed(['jpg', 'jpeg', 'png'], message='JPEGまたはPNG形式のファイルを選択してください。'),
            validate_file_size(max_size=10 * 1024 * 1024)  # 10MB
        ]
    )
    site_id = SelectField(
        '現場',
        coerce=int,
        validators=[DataRequired(message='現場を選択してください。')]
    )


class QuizAnswerForm(FlaskForm):
    """
    クイズ回答フォーム
    
    Attributes:
        question_id: 設問ID
        selected_option: 選択肢（0-3）
        answer_time: 回答時間（秒）
    """
    question_id = IntegerField(
        '設問ID',
        validators=[DataRequired(message='設問IDが必要です。')]
    )
    selected_option = IntegerField(
        '選択肢',
        validators=[
            DataRequired(message='選択肢を選択してください。'),
            NumberRange(min=0, max=3, message='選択肢は0-3の範囲です。')
        ]
    )
    answer_time = IntegerField(
        '回答時間（秒）',
        validators=[
            DataRequired(message='回答時間が必要です。'),
            NumberRange(min=0, message='回答時間は0以上です。')
        ]
    )

