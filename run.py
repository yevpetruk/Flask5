import os
from app import create_app
from app.models import db
from flask_migrate import Migrate

app = create_app()

# Инициализация миграций
migrate = Migrate(app, db)


@app.cli.command("create-db")
def create_db():
    """Создание таблиц базы данных"""
    with app.app_context():
        db.create_all()
    print("Таблицы созданы!")


@app.cli.command("seed-categories")
def seed_categories():
    """Заполнение базы данных тестовыми категориями"""
    from app.models import Category

    categories = [
        "Технологии",
        "Политика",
        "Образование",
        "Здоровье",
        "Спорт",
        "Развлечения",
        "Экономика",
        "Наука"
    ]

    with app.app_context():
        for cat_name in categories:
            category = Category.query.filter_by(name=cat_name).first()
            if not category:
                category = Category(name=cat_name)
                db.session.add(category)

        db.session.commit()
        print(f"Добавлено {len(categories)} категорий")


if __name__ == '__main__':
    app.run(debug=True)
