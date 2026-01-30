# 標準ライブラリ
from datetime import datetime
from typing import List, Optional

# サードパーティライブラリ
from peewee import DoesNotExist

# ローカルモジュール
from models.report import Approval, ApprovalStatusMaster
from models.session import QuizSession


def bulk_approve(
    approver_user_id: int,
    session_ids: List[int],
    approval_status_id: int,
    comment: Optional[str] = None
) -> List[Approval]:
    """
    セッションを一括承認
    
    Args:
        approver_user_id: 承認者ユーザーID
        session_ids: セッションIDリスト
        approval_status_id: 承認ステータスID
        comment: コメント（任意）
    
    Returns:
        承認リスト
    """
    approvals = []
    
    for session_id in session_ids:
        approval = Approval.create(
            session_id=session_id,
            approver_user_id=approver_user_id,
            approval_status_id=approval_status_id,
            comment=comment,
            approved_at=datetime.now()
        )
        
        approvals.append(approval)
    
    return approvals

