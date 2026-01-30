# 標準ライブラリ
from datetime import datetime
from typing import Optional

# サードパーティライブラリ
from peewee import AutoField, DateTimeField, ForeignKeyField, IntegerField

# ローカルモジュール
from models.base import BaseModel


class QuizTemplateQuestion(BaseModel):
    """
    クイズテンプレート設問中間テーブルモデル
    
    Attributes:
        quiz_template_question_id: クイズテンプレート設問ID（主キー）
        quiz_template_id: クイズテンプレートID（外部キー）
        question_template_id: 設問テンプレートID（外部キー）
        display_order: 表示順序
        created_at: 作成日時
    """
    quiz_template_question_id = AutoField(primary_key=True)
    quiz_template_id = ForeignKeyField('QuizTemplate', backref='quiz_template_questions')
    question_template_id = ForeignKeyField('QuestionTemplate', backref='quiz_template_questions')
    display_order = IntegerField(default=0)
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'quiz_template_questions'
        indexes = (
            (('quiz_template_id',), False),
            (('question_template_id',), False),
            (('quiz_template_id', 'question_template_id'), True),  # UNIQUE制約
        )


class SessionTemplateQuiz(BaseModel):
    """
    セッションテンプレートクイズ中間テーブルモデル
    
    Attributes:
        session_template_quiz_id: セッションテンプレートクイズID（主キー）
        session_template_id: セッションテンプレートID（外部キー）
        quiz_template_id: クイズテンプレートID（外部キー）
        display_order: 表示順序
        created_at: 作成日時
    """
    session_template_quiz_id = AutoField(primary_key=True)
    session_template_id = ForeignKeyField('SessionTemplate', backref='session_template_quizzes')
    quiz_template_id = ForeignKeyField('QuizTemplate', backref='session_template_quizzes')
    display_order = IntegerField(default=0)
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'session_template_quizzes'
        indexes = (
            (('session_template_id',), False),
            (('quiz_template_id',), False),
            (('session_template_id', 'quiz_template_id'), True),  # UNIQUE制約
        )


class QuestionTemplateHazard(BaseModel):
    """
    設問テンプレート危険種別中間テーブルモデル
    
    Attributes:
        question_template_hazard_id: 設問テンプレート危険種別ID（主キー）
        question_template_id: 設問テンプレートID（外部キー）
        hazard_category_id: 危険種別ID（外部キー）
        created_at: 作成日時
    """
    question_template_hazard_id = AutoField(primary_key=True)
    question_template_id = ForeignKeyField('QuestionTemplate', backref='question_template_hazards')
    hazard_category_id = ForeignKeyField('HazardCategory', backref='question_template_hazards')
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'question_template_hazards'
        indexes = (
            (('question_template_id',), False),
            (('hazard_category_id',), False),
            (('question_template_id', 'hazard_category_id'), True),  # UNIQUE制約
        )


class QuestionHazard(BaseModel):
    """
    設問危険種別中間テーブルモデル
    
    Attributes:
        question_hazard_id: 設問危険種別ID（主キー）
        question_id: 設問ID（外部キー）
        hazard_category_id: 危険種別ID（外部キー）
        created_at: 作成日時
    """
    question_hazard_id = AutoField(primary_key=True)
    question_id = ForeignKeyField('Question', backref='question_hazards')
    hazard_category_id = ForeignKeyField('HazardCategory', backref='question_hazards')
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'question_hazards'
        indexes = (
            (('question_id',), False),
            (('hazard_category_id',), False),
            (('question_id', 'hazard_category_id'), True),  # UNIQUE制約
        )

