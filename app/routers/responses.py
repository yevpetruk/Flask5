from flask import Blueprint, request, jsonify
from pydantic import ValidationError
from datetime import datetime

from app.models import db, Response, Question
from app.schemas.response import ResponseCreate, ResponseStatistic

responses_bp = Blueprint('responses', __name__, url_prefix='/responses')


@responses_bp.route('/', methods=['GET'])
def get_statistics():
    """Получение статистики по всем вопросам"""
    questions = Question.query.all()
    results = []

    for question in questions:
        agree_count = Response.query.filter_by(question_id=question.id, is_agree=True).count()
        disagree_count = Response.query.filter_by(question_id=question.id, is_agree=False).count()

        results.append({
            "question_id": question.id,
            "question_text": question.text[:100],  # Первые 100 символов
            "agree_count": agree_count,
            "disagree_count": disagree_count,
            "total": agree_count + disagree_count
        })

    return jsonify(results), 200


@responses_bp.route('/', methods=['POST'])
def create_response():
    """Создание нового ответа"""
    data = request.get_json()

    try:
        response_data = ResponseCreate(**data)
    except ValidationError as e:
        return jsonify({"error": "Ошибка валидации", "details": e.errors()}), 400

    # Проверяем существование вопроса
    question = Question.query.get(response_data.question_id)
    if not question:
        return jsonify({"error": f"Вопрос с ID {response_data.question_id} не найден"}), 404

    response = Response(
        question_id=response_data.question_id,
        is_agree=response_data.is_agree
    )

    db.session.add(response)
    db.session.commit()

    return jsonify({
        "message": "Ответ сохранен",
        "id": response.id,
        "question_id": response.question_id,
        "is_agree": response.is_agree
    }), 201


@responses_bp.route('/question/<int:question_id>', methods=['GET'])
def get_question_statistics(question_id):
    """Получение статистики по конкретному вопросу"""
    question = Question.query.get_or_404(question_id)

    agree_count = Response.query.filter_by(question_id=question_id, is_agree=True).count()
    disagree_count = Response.query.filter_by(question_id=question_id, is_agree=False).count()

    return jsonify({
        "question_id": question.id,
        "question_text": question.text,
        "agree_count": agree_count,
        "disagree_count": disagree_count,
        "total": agree_count + disagree_count,
        "agree_percentage": (agree_count / (agree_count + disagree_count) * 100) if (
                                                                                                agree_count + disagree_count) > 0 else 0
    }), 200