from flask import Flask
from app.models import db
from app.routers.questions import questions_bp
from app.routers.categories import categories_bp  # НОВЫЙ ИМПОРТ
from app.routers.responses import responses_bp


def create_app(config_class='config.DevelopmentConfig'):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Инициализация базы данных
    db.init_app(app)

    # Регистрация Blueprints
    app.register_blueprint(questions_bp)
    app.register_blueprint(categories_bp)  # НОВАЯ РЕГИСТРАЦИЯ
    app.register_blueprint(responses_bp)

    return app
