# 標準ライブラリ
from datetime import datetime
from typing import Optional

# サードパーティライブラリ
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from peewee import DoesNotExist

# ローカルモジュール
from models.user import User, Team
from models.session import QuizSession, SessionProgress
from models.notification import ReminderSendHistory, ReminderTemplate
from forms.reminder_forms import ReminderSendForm
from services.notification_service import send_reminder, send_bulk_reminder

leader_bp = Blueprint('leader', __name__, url_prefix='/leader')


@leader_bp.route('/dashboard', methods=['GET'])
@login_required
def dashboard():
    """
    班ダッシュボード画面を表示
    
    Returns:
        班ダッシュボード画面のHTML
    """
    # TODO: 班員の進捗情報を取得
    return render_template('leader/dashboard.html')


@leader_bp.route('/members', methods=['GET'])
@login_required
def members():
    """
    班員一覧取得（API）
    
    Returns:
        JSON形式の班員一覧
    """
    try:
        user = User.get(User.user_id == current_user.user_id)
        team = Team.get(Team.team_id == user.team_id)
        
        members = User.select().where(User.team_id == team.team_id)
        
        members_data = [{
            'user_id': member.user_id,
            'name': member.name,
            'email': member.email
        } for member in members]
        
        return jsonify({'members': members_data})
    except DoesNotExist:
        return jsonify({'error': '班が見つかりません。'}), 404


@leader_bp.route('/members/filter', methods=['GET'])
@login_required
def members_filter():
    """
    班員フィルタ処理
    
    Returns:
        JSON形式のフィルタ結果
    """
    # TODO: フィルタ処理を実装
    return jsonify({'members': []})


@leader_bp.route('/dashboard/share', methods=['GET'])
@login_required
def dashboard_share():
    """
    共有用ダッシュボード画面を表示
    
    Returns:
        共有用ダッシュボード画面のHTML
    """
    # TODO: 共有用ダッシュボード情報を取得
    return render_template('leader/dashboard_share.html')


@leader_bp.route('/reminder/send', methods=['GET', 'POST'])
@login_required
def reminder_send():
    """
    リマインダー送信画面を表示・処理
    
    Returns:
        リマインダー送信画面のHTMLまたは送信履歴へのリダイレクト
    """
    from models.notification import ReminderTemplate
    
    form = ReminderSendForm()
    
    # 班員の選択肢を設定
    try:
        user = User.get(User.user_id == current_user.user_id)
        team = Team.get(Team.team_id == user.team_id)
        members = User.select().where(User.team_id == team.team_id)
        form.target_user_ids.choices = [(member.user_id, member.name) for member in members]
    except DoesNotExist:
        form.target_user_ids.choices = []
    
    # リマインダーテンプレートの選択肢を設定
    templates = ReminderTemplate.select()
    form.reminder_template_id.choices = [(t.reminder_template_id, t.title_template) for t in templates]
    
    if form.validate_on_submit():
        target_user_ids = form.target_user_ids.data
        reminder_template_id = form.reminder_template_id.data
        message = form.message.data
        
        # リマインダー送信
        send_reminder(
            sender_user_id=current_user.user_id,
            target_user_ids=target_user_ids,
            reminder_template_id=reminder_template_id,
            message=message
        )
        
        flash('リマインダーを送信しました。', 'success')
        return redirect(url_for('leader.reminder_history'))
    
    return render_template('leader/reminder_send.html', form=form)


@leader_bp.route('/reminder/send/bulk', methods=['POST'])
@login_required
def reminder_send_bulk():
    """
    一括リマインダー送信処理
    
    Returns:
        JSON形式のレスポンス
    """
    # TODO: 一括送信処理を実装
    return jsonify({'success': True})


@leader_bp.route('/reminder/history', methods=['GET'])
@login_required
def reminder_history():
    """
    リマインダー送信履歴画面を表示
    
    Returns:
        リマインダー送信履歴画面のHTML
    """
    histories = ReminderSendHistory.select().where(
        ReminderSendHistory.sender_user_id == current_user.user_id
    ).order_by(ReminderSendHistory.sent_at.desc())
    
    return render_template('leader/reminder_history.html', histories=histories)

