from flask import Blueprint, request, jsonify
from pydantic import ValidationError

from app.models import db, Question, Category
from app.schemas.question import QuestionCreate, QuestionUpdate, QuestionResponse, QuestionWithCategoryResponse

questions_bp = Blueprint('questions', __name__, url_prefix='/questions')


@questions_bp.route('/', methods=['GET'])
def get_questions():
    """Получение списка всех вопросов с категориями"""
    questions = Question.query.all()
    results = []

    for question in questions:
        question_dict = QuestionWithCategoryResponse.from_orm(question).model_dump()
        # Добавляем информацию о категории, если она есть
        if question.category:
            from app.schemas.category import CategoryResponse
            question_dict['category'] = CategoryResponse.from_orm(question.category).model_dump()
        results.append(question_dict)

    return jsonify(results), 200


@questions_bp.route('/', methods=['POST'])
def create_question():
    """Создание нового вопроса"""
    data = request.get_json()

    try:
        question_data = QuestionCreate(**data)
    except ValidationError as e:
        return jsonify({"error": "Ошибка валидации", "details": e.errors()}), 400

    # Проверяем существование категории, если указана
    if question_data.category_id is not None:
        category = Category.query.get(question_data.category_id)
        if not category:
            return jsonify({"error": f"Категория с ID {question_data.category_id} не найдена"}), 404

    question = Question(
        text=question_data.text,
        category_id=question_data.category_id
    )

    db.session.add(question)
    db.session.commit()

    return jsonify(QuestionResponse.from_orm(question).model_dump()), 201


@questions_bp.route('/<int:question_id>', methods=['PUT'])
def update_question(question_id):
    """Обновление вопроса"""
    question = Question.query.get_or_404(question_id)
    data = request.get_json()

    try:
        question_update = QuestionUpdate(**data)
    except ValidationError as e:
        return jsonify({"error": "Ошибка валидации", "details": e.errors()}), 400

    if question_update.text is not None:
        question.text = question_update.text

    if question_update.category_id is not None:
        # Если передано None - убираем категорию
        if question_update.category_id == 0:
            question.category_id = None
        else:
            # Проверяем существование категории
            category = Category.query.get(question_update.category_id)
            if not category:
                return jsonify({"error": f"Категория с ID {question_update.category_id} не найдена"}), 404
            question.category_id = question_update.category_id
    elif 'category_id' in data and data['category_id'] is None:
        # Явное указание на удаление категории
        question.category_id = None

    db.session.commit()

    return jsonify(QuestionResponse.from_orm(question).model_dump()), 200


@questions_bp.route('/by-category/<int:category_id>', methods=['GET'])
def get_questions_by_category(category_id):
    """Получение вопросов по категории"""
    category = Category.query.get_or_404(category_id)
    questions = Question.query.filter_by(category_id=category_id).all()

    results = [QuestionResponse.from_orm(question).model_dump() for question in questions]

    return jsonify({
        "category": CategoryResponse.from_orm(category).model_dump(),
        "questions": results,
        "count": len(results)
    }), 200