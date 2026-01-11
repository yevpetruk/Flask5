from app.models import db


class Response(db.Model):
    """Модель ответа на вопрос"""
    __tablename__ = 'responses'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    question_id = db.Column(db.Integer, db.ForeignKey('questions.id'), nullable=False)
    is_agree = db.Column(db.Boolean, nullable=False)  # True = согласен, False = не согласен
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())

    def __repr__(self):
        return f'<Response question_id={self.question_id} is_agree={self.is_agree}>'