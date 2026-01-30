# 標準ライブラリ
from datetime import datetime
from typing import Optional

# サードパーティライブラリ
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from peewee import DoesNotExist

# ローカルモジュール
from models.session import QuizSession, SessionProgress, SessionTemplate
from models.report import Approval, ApprovalStatusMaster, Report, ReportLayout
from forms.session_forms import SessionCreateForm, SessionEditForm
from forms.approval_forms import BulkApprovalForm
from forms.report_forms import ReportGenerateForm
from services.session_service import create_session, update_session
from services.approval_service import bulk_approve
from services.report_service import generate_report

supervisor_bp = Blueprint('supervisor', __name__, url_prefix='/supervisor')


@supervisor_bp.route('/sessions', methods=['GET'])
@login_required
def sessions():
    """
    セッション一覧画面を表示
    
    Returns:
        セッション一覧画面のHTML
    """
    sessions_list = QuizSession.select().order_by(QuizSession.created_at.desc())
    return render_template('supervisor/sessions_list.html', sessions=sessions_list)


@supervisor_bp.route('/sessions/create', methods=['GET', 'POST'])
@login_required
def session_create():
    """
    セッション作成画面を表示・処理
    
    Returns:
        セッション作成画面のHTMLまたはセッション一覧へのリダイレクト
    """
    from models.user import Site, Team
    from models.session import SessionTemplate
    
    form = SessionCreateForm()
    
    # 現場の選択肢を設定
    sites = Site.select()
    form.site_id.choices = [(site.site_id, site.site_name) for site in sites]
    
    # 班の選択肢を設定
    teams = Team.select()
    form.team_id.choices = [(team.team_id, team.team_name) for team in teams]
    form.team_id.choices.insert(0, (0, '選択なし'))
    
    # セッションテンプレートの選択肢を設定
    templates = SessionTemplate.select()
    form.session_template_id.choices = [(t.session_template_id, t.template_name) for t in templates]
    form.session_template_id.choices.insert(0, (0, '選択なし'))
    
    if form.validate_on_submit():
        session_data = {
            'site_id': form.site_id.data,
            'team_id': form.team_id.data if form.team_id.data else None,
            'created_by_user_id': current_user.user_id,
            'session_template_id': form.session_template_id.data if form.session_template_id.data else None,
            'session_name': form.session_name.data,
            'start_date': form.scheduled_start_at.data,
            'end_date': form.scheduled_end_at.data
        }
        
        session = create_session(session_data)
        
        flash('セッションを作成しました。', 'success')
        return redirect(url_for('supervisor.sessions'))
    
    return render_template('supervisor/session_create.html', form=form)


@supervisor_bp.route('/sessions/<int:session_id>/edit', methods=['GET', 'PUT'])
@login_required
def session_edit(session_id: int):
    """
    セッション編集画面を表示・処理
    
    Args:
        session_id: セッションID
    
    Returns:
        セッション編集画面のHTMLまたはセッション一覧へのリダイレクト
    """
    try:
        session = QuizSession.get(QuizSession.session_id == session_id)
        form = SessionEditForm(obj=session)
        
        if form.validate_on_submit():
            update_session(session_id, form.data)
            flash('セッションを更新しました。', 'success')
            return redirect(url_for('supervisor.sessions'))
        
        return render_template('supervisor/session_edit.html', session=session, form=form)
    except DoesNotExist:
        flash('セッションが見つかりません。', 'error')
        return redirect(url_for('supervisor.sessions'))


@supervisor_bp.route('/sessions/<int:session_id>/control', methods=['GET'])
@login_required
def session_control(session_id: int):
    """
    セッション実施コントロール画面を表示
    
    Args:
        session_id: セッションID
    
    Returns:
        セッション実施コントロール画面のHTML
    """
    try:
        session = QuizSession.get(QuizSession.session_id == session_id)
        # TODO: 進捗情報を取得
        return render_template('supervisor/session_control.html', session=session)
    except DoesNotExist:
        flash('セッションが見つかりません。', 'error')
        return redirect(url_for('supervisor.sessions'))


@supervisor_bp.route('/sessions/<int:session_id>/start', methods=['POST'])
@login_required
def session_start(session_id: int):
    """
    セッション開始処理
    
    Args:
        session_id: セッションID
    
    Returns:
        JSON形式のレスポンス
    """
    try:
        session = QuizSession.get(QuizSession.session_id == session_id)
        session.status = 'active'
        session.save()
        
        return jsonify({'success': True})
    except DoesNotExist:
        return jsonify({'error': 'セッションが見つかりません。'}), 404


@supervisor_bp.route('/sessions/<int:session_id>/end', methods=['POST'])
@login_required
def session_end(session_id: int):
    """
    セッション終了処理
    
    Args:
        session_id: セッションID
    
    Returns:
        JSON形式のレスポンス
    """
    try:
        session = QuizSession.get(QuizSession.session_id == session_id)
        session.status = 'completed'
        session.save()
        
        return jsonify({'success': True})
    except DoesNotExist:
        return jsonify({'error': 'セッションが見つかりません。'}), 404


@supervisor_bp.route('/sessions/<int:session_id>/progress', methods=['GET'])
@login_required
def session_progress(session_id: int):
    """
    セッション進捗取得（ポーリング）
    
    Args:
        session_id: セッションID
    
    Returns:
        JSON形式の進捗情報
    """
    try:
        session = QuizSession.get(QuizSession.session_id == session_id)
        progresses = SessionProgress.select().where(
            SessionProgress.session_id == session_id
        )
        
        progress_data = [{
            'user_id': p.user_id,
            'completion_status': p.completion_status,
            'answered_count': p.answered_count,
            'correct_rate': p.correct_rate
        } for p in progresses]
        
        return jsonify({'progress': progress_data})
    except DoesNotExist:
        return jsonify({'error': 'セッションが見つかりません。'}), 404


@supervisor_bp.route('/approvals/pending', methods=['GET'])
@login_required
def approvals_pending():
    """
    承認待ちセッション一覧画面を表示
    
    Returns:
        承認待ちセッション一覧画面のHTML
    """
    # TODO: 承認待ちセッションを取得
    return render_template('supervisor/approvals_pending.html')


@supervisor_bp.route('/approvals/bulk', methods=['POST'])
@login_required
def approvals_bulk():
    """
    セッション一括承認処理
    
    Returns:
        JSON形式のレスポンス
    """
    form = BulkApprovalForm()
    
    if form.validate_on_submit():
        session_ids = form.session_ids.data
        approval_status_id = form.approval_status_id.data
        comment = form.comment.data
        
        bulk_approve(
            approver_user_id=current_user.user_id,
            session_ids=session_ids,
            approval_status_id=approval_status_id,
            comment=comment
        )
        
        return jsonify({'success': True})
    
    return jsonify({'error': 'バリデーションエラー'}), 400


@supervisor_bp.route('/reports/generate', methods=['GET', 'POST'])
@login_required
def reports_generate():
    """
    レポート・エビデンス生成画面を表示・処理
    
    Returns:
        レポート生成画面のHTMLまたはレポートダウンロードへのリダイレクト
    """
    form = ReportGenerateForm()
    
    if form.validate_on_submit():
        session_ids = form.session_ids.data
        report_layout_id = form.report_layout_id.data
        
        report = generate_report(
            session_ids=session_ids,
            report_layout_id=report_layout_id
        )
        
        flash('レポートを生成しました。', 'success')
        return redirect(url_for('supervisor.report_download', report_id=report.report_id))
    
    return render_template('supervisor/reports_generate.html', form=form)


@supervisor_bp.route('/reports/<int:report_id>/download', methods=['GET'])
@login_required
def report_download(report_id: int):
    """
    レポートダウンロード
    
    Args:
        report_id: レポートID
    
    Returns:
        レポートファイル
    """
    try:
        report = Report.get(Report.report_id == report_id)
        # TODO: ファイルダウンロード処理を実装
        return redirect(url_for('supervisor.reports_generate'))
    except DoesNotExist:
        flash('レポートが見つかりません。', 'error')
        return redirect(url_for('supervisor.reports_generate'))


@supervisor_bp.route('/reports/detailed', methods=['GET', 'POST'])
@login_required
def reports_detailed():
    """
    詳細レポート出力画面を表示・処理
    
    Returns:
        詳細レポート出力画面のHTML
    """
    # TODO: 詳細レポート生成処理を実装
    return render_template('supervisor/reports_detailed.html')


@supervisor_bp.route('/dashboard/compare', methods=['GET'])
@login_required
def dashboard_compare():
    """
    比較ダッシュボード画面を表示
    
    Returns:
        比較ダッシュボード画面のHTML
    """
    # TODO: 比較ダッシュボード情報を取得
    return render_template('supervisor/dashboard_compare.html')

