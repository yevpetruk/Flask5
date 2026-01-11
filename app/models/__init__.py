from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Импортируем все модели
from .category import Category
from .question import Question
from .response import Response

__all__ = ['db', 'Category', 'Question', 'Response']
