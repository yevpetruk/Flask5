from pydantic import BaseModel, Field
from typing import Optional


class QuestionCreate(BaseModel):
    """Схема для создания вопроса"""
    text: str = Field(..., min_length=10, max_length=500)
    category_id: Optional[int] = Field(None, description="ID категории (опционально)")


class QuestionUpdate(BaseModel):
    """Схема для обновления вопроса"""
    text: Optional[str] = Field(None, min_length=10, max_length=500)
    category_id: Optional[int] = Field(None, description="ID категории")


class QuestionResponse(BaseModel):
    """Схема для ответа с вопросом"""
    id: int
    text: str
    category_id: Optional[int] = None

    class Config:
        from_attributes = True
        orm_mode = True


class QuestionWithCategoryResponse(BaseModel):
    """Схема для ответа с вопросом и деталями категории"""
    id: int
    text: str
    category: Optional['CategoryResponse'] = None

    class Config:
        from_attributes = True
        orm_mode = True