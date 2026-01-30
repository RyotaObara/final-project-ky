# 標準ライブラリ
from datetime import datetime
from typing import Optional

# サードパーティライブラリ
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from peewee import DoesNotExist

# ローカルモジュール
from models.quiz import GeneratedQuiz, Question
from models.transaction import Answer, LearningHistory, OfflineAnswer
from models.session import QuizSession, SessionProgress
from models.notification import Notification
from models.incident import Photo
from forms.quiz_forms import QuizAnswerForm
from services.quiz_service import submit_answer, calculate_score
from utils.validators import validate_answer_time

worker_bp = Blueprint('worker', __name__, url_prefix='/worker')


@worker_bp.route('/quiz/start', methods=['GET'])
@login_required
def quiz_start():
    """
    クイズ開始画面を表示（管理者がアップロードしたクイズ一覧）
    
    Returns:
        クイズ開始画面のHTML
    """
    # 管理者がアップロードしたクイズを取得
    quizzes = GeneratedQuiz.select().where(
        GeneratedQuiz.photo_id.is_null(False)
    ).order_by(GeneratedQuiz.generated_at.desc()).limit(20)
    
    return render_template('worker/quiz_start.html', quizzes=quizzes)


# 一般ユーザーは写真アップロード機能を使用しない
# 管理者がアップロードしたクイズから選択する


@worker_bp.route('/quiz/generate/<int:quiz_id>', methods=['GET'])
@login_required
def quiz_generate(quiz_id: int):
    """
    AIクイズ生成待機画面を表示
    
    Args:
        quiz_id: クイズID
    
    Returns:
        クイズ生成待機画面のHTML
    """
    try:
        quiz = GeneratedQuiz.get(GeneratedQuiz.quiz_id == quiz_id)
        return render_template('worker/quiz_generate.html', quiz=quiz)
    except DoesNotExist:
        flash('クイズが見つかりません。', 'error')
        return redirect(url_for('worker.quiz_start'))


@worker_bp.route('/quiz/generate/<int:quiz_id>/status', methods=['GET'])
@login_required
def quiz_generate_status(quiz_id: int):
    """
    生成ステータス取得（ポーリング）
    
    Args:
        quiz_id: クイズID
    
    Returns:
        JSON形式のステータス情報
    """
    try:
        quiz = GeneratedQuiz.get(GeneratedQuiz.quiz_id == quiz_id)
        # TODO: 実際の生成ステータスを返す
        return jsonify({
            'status': 'completed',
            'quiz_id': quiz_id
        })
    except DoesNotExist:
        return jsonify({'error': 'クイズが見つかりません。'}), 404


@worker_bp.route('/quiz/<int:quiz_id>/answer', methods=['GET', 'POST'])
@login_required
def quiz_answer(quiz_id: int):
    """
    クイズ回答画面を表示・処理
    
    Args:
        quiz_id: クイズID
    
    Returns:
        クイズ回答画面のHTMLまたは結果画面へのリダイレクト
    """
    try:
        quiz = GeneratedQuiz.get(GeneratedQuiz.quiz_id == quiz_id)
        questions = Question.select().where(Question.quiz_id == quiz_id)
        
        form = QuizAnswerForm()
        
        if form.validate_on_submit():
            answer_data = {
                'user_id': current_user.user_id,
                'question_id': form.question_id.data,
                'selected_option': form.selected_option.data,
                'answer_time': form.answer_time.data
            }
            
            # バリデーション
            if not validate_answer_time(answer_data['answer_time']):
                flash('回答時間が無効です。', 'error')
                return redirect(url_for('worker.quiz_answer', quiz_id=quiz_id))
            
            # 回答を保存
            submit_answer(answer_data)
            
            flash('回答を送信しました。', 'success')
            return redirect(url_for('worker.quiz_result', quiz_id=quiz_id))
        
        # クエリセットをリストに変換
        questions_list = list(questions)
        
        return render_template(
            'worker/quiz_answer.html',
            quiz=quiz,
            questions=questions_list,
            form=form
        )
    
    except DoesNotExist:
        flash('クイズが見つかりません。', 'error')
        return redirect(url_for('worker.quiz_start'))


@worker_bp.route('/quiz/<int:quiz_id>/submit', methods=['POST'])
@login_required
def quiz_submit(quiz_id: int):
    """
    回答送信処理
    
    Args:
        quiz_id: クイズID
    
    Returns:
        結果画面へのリダイレクト
    """
    try:
        quiz = GeneratedQuiz.get(GeneratedQuiz.quiz_id == quiz_id)
        questions = Question.select().where(Question.quiz_id == quiz_id)
        
        # 回答を保存
        for question in questions:
            answer_key = f'question_{question.question_id}'
            selected_option = request.form.get(answer_key)
            answer_time_key = f'answer_time_{question.question_id}'
            answer_time = request.form.get(answer_time_key, 0)
            
            if selected_option is not None:
                answer_data = {
                    'user_id': current_user.user_id,
                    'question_id': question.question_id,
                    'selected_option': int(selected_option),
                    'answer_time': int(answer_time)
                }
                submit_answer(answer_data)
        
        # 学習履歴を作成
        from models.transaction import LearningHistory
        score = calculate_score(current_user.user_id, quiz_id)
        
        LearningHistory.create(
            user_id=current_user.user_id,
            quiz_id=quiz_id,
            correct_count=score['correct_answers'],
            total_count=score['total_questions'],
            correct_rate=score['correct_rate'],
            completed_at=datetime.now()
        )
        
        flash('回答を送信しました。', 'success')
        return redirect(url_for('worker.quiz_result', quiz_id=quiz_id))
    
    except DoesNotExist:
        flash('クイズが見つかりません。', 'error')
        return redirect(url_for('worker.quiz_start'))
    except Exception as e:
        flash(f'回答の送信に失敗しました: {str(e)}', 'error')
        return redirect(url_for('worker.quiz_answer', quiz_id=quiz_id))


@worker_bp.route('/quiz/<int:quiz_id>/result', methods=['GET'])
@login_required
def quiz_result(quiz_id: int):
    """
    クイズ結果・解説画面を表示
    
    Args:
        quiz_id: クイズID
    
    Returns:
        クイズ結果画面のHTML
    """
    try:
        quiz = GeneratedQuiz.get(GeneratedQuiz.quiz_id == quiz_id)
        questions = Question.select().where(Question.quiz_id == quiz_id)
        
        # スコアを計算
        score = calculate_score(current_user.user_id, quiz_id)
        
        # 回答を取得
        user_answers = {}
        for question in questions:
            try:
                answer = Answer.get(
                    Answer.user_id == current_user.user_id,
                    Answer.question_id == question.question_id
                )
                user_answers[question.question_id] = answer
            except DoesNotExist:
                pass
        
        return render_template(
            'worker/quiz_result.html',
            quiz=quiz,
            questions=questions,
            score=score,
            get_user_answer=lambda user_id, question_id: user_answers.get(question_id),
            calculate_score=calculate_score
        )
    
    except DoesNotExist:
        flash('クイズが見つかりません。', 'error')
        return redirect(url_for('worker.quiz_start'))


@worker_bp.route('/history', methods=['GET'])
@login_required
def history_list():
    """
    学習履歴一覧画面を表示
    
    Returns:
        学習履歴一覧画面のHTML
    """
    histories = LearningHistory.select().where(
        LearningHistory.user_id == current_user.user_id
    ).order_by(LearningHistory.completed_at.desc())
    
    return render_template('worker/history_list.html', histories=histories)


@worker_bp.route('/history/<int:history_id>', methods=['GET'])
@login_required
def history_detail(history_id: int):
    """
    学習詳細・グラフ画面を表示
    
    Args:
        history_id: 学習履歴ID
    
    Returns:
        学習詳細画面のHTML
    """
    try:
        history = LearningHistory.get(
            LearningHistory.learning_history_id == history_id,
            LearningHistory.user_id == current_user.user_id
        )
        return render_template('worker/history_detail.html', history=history)
    except DoesNotExist:
        flash('学習履歴が見つかりません。', 'error')
        return redirect(url_for('worker.history_list'))


@worker_bp.route('/points', methods=['GET'])
@login_required
def points():
    """
    ポイント画面を表示
    
    Returns:
        ポイント画面のHTML
    """
    from models.gamification import PointTransaction, UserLevelStatus, UserBadge
    
    # 総ポイントを計算
    total_points = sum(
        pt.points for pt in PointTransaction.select().where(
            PointTransaction.user_id == current_user.user_id
        )
    )
    
    # 現在のレベルを取得
    try:
        level_status = UserLevelStatus.get(UserLevelStatus.user_id == current_user.user_id)
        current_level = level_status.level_name if hasattr(level_status, 'level_name') else 'レベル1'
    except DoesNotExist:
        current_level = 'レベル1'
    
    # 獲得バッジ数を取得
    badge_count = UserBadge.select().where(
        UserBadge.user_id == current_user.user_id
    ).count()
    
    return render_template(
        'worker/points.html',
        total_points=total_points,
        current_level=current_level,
        badge_count=badge_count
    )


@worker_bp.route('/ranking', methods=['GET'])
@login_required
def ranking():
    """
    ランキング画面を表示
    
    Returns:
        ランキング画面のHTML
    """
    from models.gamification import PointTransaction
    from models.user import User
    
    # ユーザーごとの総ポイントを計算
    user_points = {}
    for pt in PointTransaction.select():
        if pt.user_id not in user_points:
            user_points[pt.user_id] = 0
        user_points[pt.user_id] += pt.points
    
    # ユーザー情報とポイントを結合
    rankings_data = []
    for user_id, points in user_points.items():
        try:
            user = User.get(User.user_id == user_id)
            rankings_data.append({
                'user_id': user.user_id,
                'name': user.name,
                'points': points
            })
        except DoesNotExist:
            pass
    
    # ポイントでソート
    rankings_data.sort(key=lambda x: x['points'], reverse=True)
    
    # 順位を付与
    rankings = [(i + 1, data) for i, data in enumerate(rankings_data[:100])]  # 上位100名
    
    return render_template('worker/ranking.html', rankings=rankings)


@worker_bp.route('/notifications', methods=['GET'])
@login_required
def notifications():
    """
    通知・リマインダー一覧画面を表示
    
    Returns:
        通知一覧画面のHTML
    """
    notifications_list = Notification.select().where(
        Notification.user_id == current_user.user_id
    ).order_by(Notification.sent_at.desc())
    
    return render_template('worker/notifications.html', notifications=notifications_list)


@worker_bp.route('/notifications/<int:notification_id>/read', methods=['POST'])
@login_required
def notification_read(notification_id: int):
    """
    通知既読処理
    
    Args:
        notification_id: 通知ID
    
    Returns:
        JSON形式のレスポンス
    """
    try:
        notification = Notification.get(
            Notification.notification_id == notification_id,
            Notification.user_id == current_user.user_id
        )
        notification.is_read = 1
        notification.read_at = datetime.now()
        notification.save()
        
        return jsonify({'success': True})
    except DoesNotExist:
        return jsonify({'error': '通知が見つかりません。'}), 404


@worker_bp.route('/sync/status', methods=['GET'])
@login_required
def sync_status():
    """
    同期ステータス画面を表示
    
    Returns:
        同期ステータス画面のHTML
    """
    # TODO: 同期ステータスを取得
    return render_template('worker/sync_status.html')

