# 標準ライブラリ
import os
from datetime import datetime
from typing import Optional

# サードパーティライブラリ
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from peewee import DoesNotExist
from werkzeug.utils import secure_filename

# ローカルモジュール
from models.user import User, Role, Site
from models.incident import Photo
from models.quiz import GeneratedQuiz, Question
from forms.admin_forms import DailyWorkUploadForm

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')


def check_admin_permission():
    """
    管理者権限をチェック
    
    Returns:
        True: 管理者権限あり、False: 管理者権限なし
    """
    try:
        user = User.get(User.user_id == current_user.user_id)
        role = Role.get(Role.role_id == user.role_id)
        return role.role_name == 'ADMIN'
    except DoesNotExist:
        return False


@admin_bp.route('/dashboard', methods=['GET'])
@login_required
def dashboard():
    """
    管理者ダッシュボード画面を表示
    
    Returns:
        管理者ダッシュボード画面のHTML
    """
    if not check_admin_permission():
        flash('管理者権限が必要です。', 'error')
        return redirect(url_for('auth.home'))
    
    # 統計情報を取得
    total_users = User.select().count()
    total_sites = Site.select().count()
    
    # 最近アップロードされた作業情報を取得
    recent_photos = Photo.select().order_by(Photo.uploaded_at.desc()).limit(10)
    
    return render_template(
        'admin/dashboard.html',
        total_users=total_users,
        total_sites=total_sites,
        recent_photos=recent_photos
    )


@admin_bp.route('/work/upload', methods=['GET', 'POST'])
@login_required
def work_upload():
    """
    日次作業情報アップロード画面を表示・処理
    
    Returns:
        アップロード画面のHTMLまたはダッシュボードへのリダイレクト
    """
    if not check_admin_permission():
        flash('管理者権限が必要です。', 'error')
        return redirect(url_for('auth.home'))
    
    form = DailyWorkUploadForm()
    
    # 現場の選択肢を設定
    sites = Site.select()
    form.site_id.choices = [(site.site_id, site.site_name) for site in sites]
    
    if form.validate_on_submit():
        try:
            # 写真ファイルを保存
            photo_file = form.photo.data
            if photo_file:
                # アップロードディレクトリを作成
                upload_dir = os.path.join('static', 'uploads')
                os.makedirs(upload_dir, exist_ok=True)
                
                # ファイル名を生成
                filename = secure_filename(photo_file.filename)
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                filename = f'{timestamp}_{filename}'
                filepath = os.path.join(upload_dir, filename)
                
                # ファイルを保存
                photo_file.save(filepath)
                
                # Photoレコードを作成
                photo = Photo.create(
                    user_id=current_user.user_id,
                    site_id=form.site_id.data,
                    file_path=filepath,
                    uploaded_at=datetime.now()
                )
                
                # 作業情報を保存（簡易実装：実際には別テーブルに保存）
                # ここではPhotoのメタデータとして保存
                # 実際の実装では、DailyWorkInfoテーブルなどを作成することを推奨
                
                # クイズを生成（簡易実装）
                quiz = GeneratedQuiz.create(
                    photo_id=photo.photo_id,
                    title=f'{form.process_name.data} - {form.work_date.strftime("%Y年%m月%d日")}',
                    generated_at=datetime.now()
                )
                
                # 簡易的にサンプル問題を生成
                import json
                sample_questions = [
                    {
                        'question_text': f'{form.process_name.data}で最も注意すべき危険は何ですか？',
                        'option_0': '転落のリスク',
                        'option_1': '感電のリスク',
                        'option_2': '火災のリスク',
                        'option_3': '機械災害のリスク',
                        'correct_answer': 0,
                    },
                    {
                        'question_text': f'{form.work_content.data[:50]}...で適切な安全対策は？',
                        'option_0': '安全帯の着用',
                        'option_1': 'ヘルメットの着用',
                        'option_2': '工具の点検',
                        'option_3': 'すべて実施',
                        'correct_answer': 3,
                    }
                ]
                
                for q_data in sample_questions:
                    options = [
                        q_data['option_0'],
                        q_data['option_1'],
                        q_data['option_2'],
                        q_data['option_3']
                    ]
                    Question.create(
                        quiz_id=quiz.quiz_id,
                        question_text=q_data['question_text'],
                        options_json=json.dumps(options, ensure_ascii=False),
                        correct_answer=q_data['correct_answer']
                    )
                
                flash('作業情報と写真をアップロードしました。クイズを生成しました。', 'success')
                return redirect(url_for('admin.dashboard'))
        
        except Exception as e:
            flash(f'アップロードに失敗しました: {str(e)}', 'error')
            return redirect(url_for('admin.work_upload'))
    
    return render_template('admin/work_upload.html', form=form)


@admin_bp.route('/work/list', methods=['GET'])
@login_required
def work_list():
    """
    アップロード済み作業情報一覧画面を表示
    
    Returns:
        作業情報一覧画面のHTML
    """
    if not check_admin_permission():
        flash('管理者権限が必要です。', 'error')
        return redirect(url_for('auth.home'))
    
    # アップロード済みの写真とクイズを取得
    photos = Photo.select().order_by(Photo.uploaded_at.desc())
    
    return render_template('admin/work_list.html', photos=photos)


@admin_bp.route('/work/<int:photo_id>', methods=['GET'])
@login_required
def work_detail(photo_id: int):
    """
    作業情報詳細画面を表示
    
    Args:
        photo_id: 写真ID
    
    Returns:
        作業情報詳細画面のHTML
    """
    if not check_admin_permission():
        flash('管理者権限が必要です。', 'error')
        return redirect(url_for('auth.home'))
    
    try:
        photo = Photo.get(Photo.photo_id == photo_id)
        # 関連するクイズを取得
        quizzes = GeneratedQuiz.select().where(
            GeneratedQuiz.photo_id == photo_id
        )
        
        return render_template(
            'admin/work_detail.html',
            photo=photo,
            quizzes=quizzes
        )
    except DoesNotExist:
        flash('作業情報が見つかりません。', 'error')
        return redirect(url_for('admin.work_list'))


@admin_bp.route('/users', methods=['GET'])
@login_required
def user_list():
    """
    全ユーザー名簿画面を表示
    
    Returns:
        ユーザー名簿画面のHTML
    """
    if not check_admin_permission():
        flash('管理者権限が必要です。', 'error')
        return redirect(url_for('auth.home'))
    
    # 全ユーザーを取得（名前順）
    users = User.select().order_by(User.name)
    
    return render_template('admin/user_list.html', users=users)

