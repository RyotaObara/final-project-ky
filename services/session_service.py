# 標準ライブラリ
from datetime import datetime
from typing import Dict, Optional

# サードパーティライブラリ
from peewee import DoesNotExist

# ローカルモジュール
from models.session import QuizSession


def create_session(session_data: Dict) -> QuizSession:
    """
    セッションを作成
    
    Args:
        session_data: セッションデータ
    
    Returns:
        QuizSessionオブジェクト
    """
    session = QuizSession.create(
        site_id=session_data['site_id'],
        team_id=session_data.get('team_id'),
        created_by_user_id=session_data['created_by_user_id'],
        session_template_id=session_data.get('session_template_id'),
        session_name=session_data['session_name'],
        status='pending',
        start_date=session_data['start_date'],
        end_date=session_data['end_date'],
        created_at=datetime.now()
    )
    
    return session


def update_session(session_id: int, session_data: Dict) -> QuizSession:
    """
    セッションを更新
    
    Args:
        session_id: セッションID
        session_data: セッションデータ
    
    Returns:
        QuizSessionオブジェクト
    """
    session = QuizSession.get(QuizSession.session_id == session_id)
    
    session.session_name = session_data.get('session_name', session.session_name)
    session.start_date = session_data.get('scheduled_start_at', session.start_date)
    session.end_date = session_data.get('scheduled_end_at', session.end_date)
    session.save()
    
    return session

