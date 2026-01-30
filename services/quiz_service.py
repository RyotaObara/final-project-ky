# 標準ライブラリ
from datetime import datetime
from typing import Optional, Dict

# サードパーティライブラリ
from peewee import DoesNotExist

# ローカルモジュール
from models.transaction import Answer
from models.quiz import Question
from utils.helpers import calculate_correct_rate


def submit_answer(answer_data: Dict) -> Answer:
    """
    回答を送信
    
    Args:
        answer_data: 回答データ（user_id, question_id, selected_option, answer_time）
    
    Returns:
        Answerオブジェクト
    """
    question = Question.get(Question.question_id == answer_data['question_id'])
    
    # 正解かどうかを判定
    is_correct = 1 if answer_data['selected_option'] == question.correct_answer else 0
    
    answer = Answer.create(
        user_id=answer_data['user_id'],
        question_id=answer_data['question_id'],
        selected_option=answer_data['selected_option'],
        is_correct=is_correct,
        answer_time_seconds=answer_data['answer_time'],
        answered_at=datetime.now()
    )
    
    return answer


def calculate_score(user_id: int, quiz_id: int) -> Dict:
    """
    スコアを計算
    
    Args:
        user_id: ユーザーID
        quiz_id: クイズID
    
    Returns:
        スコア情報の辞書
    """
    from models.quiz import GeneratedQuiz, Question
    
    quiz = GeneratedQuiz.get(GeneratedQuiz.quiz_id == quiz_id)
    questions = Question.select().where(Question.quiz_id == quiz_id)
    
    total_questions = questions.count()
    answers = Answer.select().where(
        Answer.user_id == user_id,
        Answer.question_id.in_([q.question_id for q in questions])
    )
    
    correct_answers = sum(1 for answer in answers if answer.is_correct == 1)
    correct_rate = calculate_correct_rate(correct_answers, total_questions)
    
    return {
        'total_questions': total_questions,
        'correct_answers': correct_answers,
        'correct_rate': correct_rate
    }

