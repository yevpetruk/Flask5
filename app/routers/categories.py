from flask import Blueprint, request, jsonify
from pydantic import ValidationError

from app.models import db, Category
from app.schemas.category import CategoryCreate, CategoryUpdate, CategoryResponse

categories_bp = Blueprint('categories', __name__, url_prefix='/categories')


@categories_bp.route('/', methods=['GET'])
def get_categories():
    """Получение списка всех категорий"""
    categories = Category.query.all()
    result = [CategoryResponse.from_orm(category).model_dump() for category in categories]
    return jsonify(result), 200


@categories_bp.route('/<int:category_id>', methods=['GET'])
def get_category(category_id):
    """Получение категории по ID"""
    category = Category.query.get_or_404(category_id)
    return jsonify(CategoryResponse.from_orm(category).model_dump()), 200


@categories_bp.route('/', methods=['POST'])
def create_category():
    """Создание новой категории"""
    data = request.get_json()

    try:
        category_data = CategoryCreate(**data)
    except ValidationError as e:
        return jsonify({"error": "Ошибка валидации", "details": e.errors()}), 400

    # Проверяем, не существует ли уже категория с таким именем
    existing = Category.query.filter_by(name=category_data.name).first()
    if existing:
        return jsonify({"error": "Категория с таким именем уже существует"}), 409

    category = Category(name=category_data.name)
    db.session.add(category)
    db.session.commit()

    return jsonify(CategoryResponse.from_orm(category).model_dump()), 201


@categories_bp.route('/<int:category_id>', methods=['PUT'])
def update_category(category_id):
    """Обновление категории"""
    category = Category.query.get_or_404(category_id)
    data = request.get_json()

    try:
        category_update = CategoryUpdate(**data)
    except ValidationError as e:
        return jsonify({"error": "Ошибка валидации", "details": e.errors()}), 400

    if category_update.name is not None:
        # Проверяем уникальность имени
        if category_update.name != category.name:
            existing = Category.query.filter_by(name=category_update.name).first()
            if existing:
                return jsonify({"error": "Категория с таким именем уже существует"}), 409
        category.name = category_update.name

    db.session.commit()

    return jsonify(CategoryResponse.from_orm(category).model_dump()), 200


@categories_bp.route('/<int:category_id>', methods=['DELETE'])
def delete_category(category_id):
    """Удаление категории"""
    category = Category.query.get_or_404(category_id)

    # Проверяем, есть ли вопросы в этой категории
    if category.questions:
        # Можно либо запретить удаление, либо установить category_id в NULL у вопросов
        # Здесь установим category_id в NULL у всех вопросов этой категории
        for question in category.questions:
            question.category_id = None

    db.session.delete(category)
    db.session.commit()

    return jsonify({"message": "Категория удалена"}), 200