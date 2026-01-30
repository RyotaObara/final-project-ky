# 標準ライブラリ
from datetime import datetime
from typing import Optional

# サードパーティライブラリ
# （なし）

# ローカルモジュール
# （なし）


def format_datetime(dt: datetime, format_str: str = '%Y-%m-%d %H:%M:%S') -> str:
    """
    日時をフォーマット
    
    Args:
        dt: 日時オブジェクト
        format_str: フォーマット文字列
    
    Returns:
        フォーマットされた日時文字列
    """
    if dt is None:
        return ''
    
    return dt.strftime(format_str)


def calculate_correct_rate(correct_answers: int, total_questions: int) -> float:
    """
    正答率を計算
    
    Args:
        correct_answers: 正解数
        total_questions: 総設問数
    
    Returns:
        正答率（0.0-1.0）
    """
    if total_questions == 0:
        return 0.0
    
    return correct_answers / total_questions

