# 標準ライブラリ
# （なし）

# サードパーティライブラリ
from wtforms.validators import ValidationError

# ローカルモジュール
from config import Config


def validate_file_size(max_size: int = None):
    """
    ファイルサイズバリデーター
    
    Args:
        max_size: 最大ファイルサイズ（バイト）
    
    Returns:
        バリデーター関数
    """
    if max_size is None:
        max_size = Config.MAX_FILE_SIZE
    
    def _validate(form, field):
        """
        ファイルサイズを検証
        
        Args:
            form: フォーム
            field: フィールド
        
        Raises:
            ValidationError: ファイルサイズが大きすぎる場合
        """
        if field.data:
            file_size = len(field.data.read())
            field.data.seek(0)  # ファイルポインタをリセット
            
            if file_size > max_size:
                raise ValidationError(
                    f'ファイルサイズが大きすぎます。最大: {max_size / (1024 * 1024):.1f}MB'
                )
    
    return _validate


def validate_answer_time(answer_time: int) -> bool:
    """
    回答時間を検証
    
    Args:
        answer_time: 回答時間（秒）
    
    Returns:
        検証結果（True: 有効、False: 無効）
    """
    if answer_time < 0:
        return False
    
    # 最大回答時間は1時間（3600秒）
    if answer_time > 3600:
        return False
    
    return True

