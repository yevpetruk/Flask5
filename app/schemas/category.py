from pydantic import BaseModel, Field
from typing import Optional


class CategoryCreate(BaseModel):
    """Схема для создания категории"""
    name: str = Field(..., min_length=2, max_length=100, description="Название категории")


class CategoryUpdate(BaseModel):
    """Схема для обновления категории"""
    name: Optional[str] = Field(None, min_length=2, max_length=100, description="Название категории")


class CategoryResponse(BaseModel):
    """Схема для ответа с категорией"""
    id: int
    name: str

    class Config:
        from_attributes = True
        orm_mode = True