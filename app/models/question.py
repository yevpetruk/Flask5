from app.models import db


class Question(db.Model):
    """Модель вопроса"""
    __tablename__ = 'questions'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    text = db.Column(db.String(500), nullable=False)

    # НОВОЕ: Внешний ключ для категории
    category_id = db.Column(db.Integer, db.ForeignKey('categories.id'), nullable=True)

    # Ответы (существующая связь)
    responses = db.relationship('Response', backref='question', lazy=True, cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Question {self.text[:50]}...>'