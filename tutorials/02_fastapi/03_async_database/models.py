from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from database import Base

class Item(Base):
    """アイテムテーブルのモデル定義"""
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(String(500), nullable=True)
    price = Column(Float, nullable=False)
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
        )
    # server_default=func.now(): INSERT時にDBサーバー側で現在時刻を設定

    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    # onupdate=func.now(): UPDATE時に自動的に現在時刻を設定