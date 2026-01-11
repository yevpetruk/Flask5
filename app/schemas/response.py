from pydantic import BaseModel, Field


class ResponseCreate(BaseModel):
    """Схема для создания ответа"""
    question_id: int = Field(..., description="ID вопроса")
    is_agree: bool = Field(..., description="Согласие (True) или несогласие (False)")


class ResponseStatistic(BaseModel):
    """Схема для статистики ответов"""
    question_id: int
    agree_count: int
    disagree_count: int
    total: int

    class Config:
        from_attributes = True
        orm_mode = True