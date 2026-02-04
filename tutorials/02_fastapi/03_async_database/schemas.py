from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class ItemCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    price: Optional[float] = Field(None, gt=0)


class ItemResponse(BaseModel):
    """アイテムレスポンス用スキーマ"""
    id: int
    name: str
    description: Optional[str]
    price: float
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

