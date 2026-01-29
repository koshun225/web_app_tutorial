"""
FastAPI Hello World Example

このサンプルコードは、FastAPIの最もシンプルな実装例を示しています。

実行方法:
    uvicorn 01_hello_world:app --reload

アクセス:
    http://127.0.0.1:8000
    http://127.0.0.1:8000/docs (Swagger UI)
"""

from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    """
    ルートエンドポイント

    Returns:
        dict: "Hello World" メッセージを含む辞書
    """
    return {"message": "Hello World"}


@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str | None = None):
    """
    アイテム取得エンドポイント

    Args:
        item_id (int): アイテムID（パスパラメータ）
        q (str | None): 検索クエリ（クエリパラメータ、オプション）

    Returns:
        dict: アイテムIDと検索クエリを含む辞書
    """
    return {"item_id": item_id, "q": q}
