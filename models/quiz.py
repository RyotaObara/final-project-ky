# 標準ライブラリ
import json
from datetime import datetime
from typing import Optional, List, Dict

# サードパーティライブラリ
from peewee import AutoField, CharField, DateTimeField, ForeignKeyField, IntegerField, TextField

# ローカルモジュール
from models.base import BaseModel


class QuizTemplate(BaseModel):
    """
    クイズテンプレートモデル
    
    Attributes:
        quiz_template_id: クイズテンプレートID（主キー）
        title: タイトル
        description: 説明
        created_at: 作成日時
    """
    quiz_template_id = AutoField(primary_key=True)
    title = CharField(max_length=200)
    description = TextField(null=True)
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'quiz_templates'


class QuestionTemplate(BaseModel):
    """
    設問テンプレートモデル
    
    Attributes:
        question_template_id: 設問テンプレートID（主キー）
        question_text: 設問文
        options_json: 選択肢定義（JSON文字列）
        correct_answer: 正解インデックス
        explanation: 解説
        created_at: 作成日時
    """
    question_template_id = AutoField(primary_key=True)
    question_text = TextField()
    options_json = TextField()  # JSON文字列として保存
    correct_answer = IntegerField()
    explanation = TextField(null=True)
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'question_templates'
    
    def get_options(self) -> List[Dict]:
        """
        JSON文字列を辞書に変換
        
        Returns:
            選択肢のリスト
        """
        return json.loads(self.options_json) if self.options_json else []
    
    def set_options(self, options: List[Dict]) -> None:
        """
        辞書をJSON文字列に変換
        
        Args:
            options: 選択肢のリスト
        """
        self.options_json = json.dumps(options, ensure_ascii=False)


class GeneratedQuiz(BaseModel):
    """
    生成クイズモデル
    
    Attributes:
        quiz_id: クイズID（主キー）
        photo_id: 写真ID（外部キー、NULL可）
        quiz_template_id: クイズテンプレートID（外部キー、NULL可）
        session_id: セッションID（外部キー、NULL可）
        title: タイトル
        generated_at: 生成日時
        created_at: 作成日時
    """
    quiz_id = AutoField(primary_key=True)
    photo_id = ForeignKeyField('Photo', null=True, backref='generated_quizzes')
    quiz_template_id = ForeignKeyField(QuizTemplate, null=True, backref='generated_quizzes')
    session_id = ForeignKeyField('QuizSession', null=True, backref='generated_quizzes')
    title = CharField(max_length=200)
    generated_at = DateTimeField(default=datetime.now)
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'generated_quizzes'
        indexes = (
            (('photo_id',), False),
            (('quiz_template_id',), False),
            (('session_id',), False),
        )


class Question(BaseModel):
    """
    設問インスタンスモデル
    
    Attributes:
        question_id: 設問ID（主キー）
        quiz_id: クイズID（外部キー）
        question_template_id: 設問テンプレートID（外部キー、NULL可）
        question_text: 設問文
        options_json: 選択肢定義（JSON文字列）
        correct_answer: 正解インデックス
        created_at: 作成日時
    """
    question_id = AutoField(primary_key=True)
    quiz_id = ForeignKeyField(GeneratedQuiz, backref='questions')
    question_template_id = ForeignKeyField(QuestionTemplate, null=True, backref='questions')
    question_text = TextField()
    options_json = TextField()  # JSON文字列として保存
    correct_answer = IntegerField()
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        table_name = 'questions'
        indexes = (
            (('quiz_id',), False),
            (('question_template_id',), False),
        )
    
    def get_options(self) -> List[Dict]:
        """
        JSON文字列を辞書に変換
        
        Returns:
            選択肢のリスト
        """
        return json.loads(self.options_json) if self.options_json else []
    
    def set_options(self, options: List[Dict]) -> None:
        """
        辞書をJSON文字列に変換
        
        Args:
            options: 選択肢のリスト
        """
        self.options_json = json.dumps(options, ensure_ascii=False)

