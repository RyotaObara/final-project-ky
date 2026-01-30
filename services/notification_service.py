# 標準ライブラリ
from datetime import datetime
from typing import List, Optional

# サードパーティライブラリ
from peewee import DoesNotExist

# ローカルモジュール
from models.notification import Notification, ReminderSendHistory, ReminderTemplate
from models.user import User


def send_reminder(
    sender_user_id: int,
    target_user_ids: List[int],
    reminder_template_id: int,
    message: Optional[str] = None
) -> List[ReminderSendHistory]:
    """
    リマインダーを送信
    
    Args:
        sender_user_id: 送信者ユーザーID
        target_user_ids: 対象ユーザーIDリスト
        reminder_template_id: リマインダーテンプレートID
        message: メッセージ（任意）
    
    Returns:
        リマインダー送信履歴リスト
    """
    template = ReminderTemplate.get(
        ReminderTemplate.reminder_template_id == reminder_template_id
    )
    
    histories = []
    
    for target_user_id in target_user_ids:
        # 通知を作成
        notification = Notification.create(
            user_id=target_user_id,
            notification_template_id=None,  # TODO: テンプレートから生成
            title=template.title_template,
            body=message or template.body_template,
            is_read=0,
            sent_at=datetime.now()
        )
        
        # 送信履歴を作成
        history = ReminderSendHistory.create(
            sender_user_id=sender_user_id,
            reminder_template_id=reminder_template_id,
            target_user_id=target_user_id,
            send_result='success',
            sent_at=datetime.now()
        )
        
        histories.append(history)
    
    return histories


def send_bulk_reminder(
    sender_user_id: int,
    target_user_ids: List[int],
    reminder_template_id: int,
    message: Optional[str] = None
) -> List[ReminderSendHistory]:
    """
    一括リマインダーを送信
    
    Args:
        sender_user_id: 送信者ユーザーID
        target_user_ids: 対象ユーザーIDリスト
        reminder_template_id: リマインダーテンプレートID
        message: メッセージ（任意）
    
    Returns:
        リマインダー送信履歴リスト
    """
    return send_reminder(sender_user_id, target_user_ids, reminder_template_id, message)

