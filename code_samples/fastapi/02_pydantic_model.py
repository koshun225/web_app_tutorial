"""
FastAPI with Pydantic Model Example

このサンプルコードは、Pydanticモデルを使ったリクエストボディのバリデーションを示しています。

実行方法:
    uvicorn 02_pydantic_model:app --reload

POSTリクエスト例:
    curl -X POST "http://127.0.0.1:8000/items/" \
         -H "Content-Type: application/json" \
         -d '{"name": "Sample Item", "price": 42.0, "tax": 3.2}'
"""

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    """
    アイテムモデル

    Attributes:
        name (str): アイテム名（必須）
        description (str | None): アイテムの説明（オプション）
        price (float): 価格（必須）
        tax (float | None): 税金（オプション）
    """
    name: str
    description: str | None = None
    price: float
    tax: float | None = None


@app.post("/items/")
async def create_item(item: Item):
    """
    アイテム作成エンドポイント

    Args:
        item (Item): アイテムデータ（Pydanticモデル）

    Returns:
        dict: 作成されたアイテムの情報と合計金額
    """
    item_dict = item.dict()
    if item.tax:
        total = item.price + item.tax
        item_dict.update({"total": total})
    return item_dict


@app.get("/items/{item_id}")
async def read_item(item_id: int):
    """
    アイテム取得エンドポイント

    Args:
        item_id (int): アイテムID

    Returns:
        dict: アイテムID
    """
    return {"item_id": item_id}
