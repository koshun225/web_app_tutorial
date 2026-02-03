# FastAPI CRUD APIチュートリアル

## 学習目標

- Pydanticモデルを使ったデータバリデーションを実装できる
- 基本的なCRUD（Create, Read, Update, Delete）エンドポイントを作成できる
- HTTPステータスコードとエラーハンドリングを理解できる
- メモリ内データストアを使ったAPI開発の流れを理解できる

## 前提知識

- [FastAPI入門：最初のREST APIを作る](01_hello_fastapi.md) を完了していること
- Pythonの基本的な型ヒント構文
- HTTP GETとPOSTの違い

## 1. CRUDとは？

**CRUD**は、データ操作の基本4機能を表す頭字語です：

| 操作 | 英語 | HTTPメソッド | 説明 |
|------|------|--------------|------|
| **C**reate | 作成 | POST | 新しいデータを作成 |
| **R**ead | 読み取り | GET | データを取得 |
| **U**pdate | 更新 | PUT / PATCH | 既存データを更新 |
| **D**elete | 削除 | DELETE | データを削除 |

これらの操作は、ほとんどのWebアプリケーションの基礎となります。

## 2. Pydanticモデルの定義

### モデルの基本構造

まず、データの形式を定義する**Pydanticモデル**を作成します。

`models.py` を作成：

```python
from pydantic import BaseModel
from typing import Optional

# 新規作成時に使うモデル（idは不要）
class ItemCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float

# 更新時に使うモデル（すべてのフィールドがオプショナル）
class ItemUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None

# レスポンス用モデル（idとcreated_atを含む）
class Item(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    price: float
    created_at: str

    class Config:
        from_attributes = True
```

### コードの解説（行ごと）

```python
from pydantic import BaseModel  # Pydanticのベースクラスをインポート
from typing import Optional  # オプショナル型のために使用

class ItemCreate(BaseModel):  # 作成用モデル
    name: str  # 必須フィールド: 文字列型
    description: Optional[str] = None  # オプショナル: 文字列またはNone
    price: float  # 必須フィールド: 浮動小数点数

class ItemUpdate(BaseModel):  # 更新用モデル
    name: Optional[str] = None  # 更新時はすべてオプショナル
    description: Optional[str] = None
    price: Optional[float] = None

class Item(BaseModel):  # レスポンス用モデル
    id: int  # サーバー側で自動生成されるID
    name: str
    description: Optional[str] = None
    price: float
    created_at: str  # 作成日時

    class Config:
        from_attributes = True  # ORMモデルからの変換を許可
```

**ポイント**：
- `ItemCreate`: クライアントがデータ作成時に送信するフィールドのみ
- `ItemUpdate`: 部分更新（PATCH）に対応するため全フィールドをオプショナルに
- `Item`: IDや作成日時を含む完全なデータ（レスポンス用）

## 3. CRUD APIの実装

### メインアプリケーションファイル

`main.py` を作成：

```python
from fastapi import FastAPI, HTTPException, status
from typing import List
from datetime import datetime
from models import ItemCreate, ItemUpdate, Item

app = FastAPI(
    title="Items API",
    description="シンプルなCRUD API",
    version="1.0.0"
)

# インメモリのデータストア（実際のアプリではデータベースを使用）
items_db: dict[int, dict] = {}
item_id_counter = 1


@app.post("/items", response_model=Item, status_code=status.HTTP_201_CREATED)
async def create_item(item: ItemCreate) -> Item:
    """新しいアイテムを作成する"""
    global item_id_counter

    now = datetime.now().isoformat()
    new_item = {
        "id": item_id_counter,
        "name": item.name,
        "description": item.description,
        "price": item.price,
        "created_at": now
    }
    items_db[item_id_counter] = new_item
    item_id_counter += 1

    return Item(**new_item)


@app.get("/items", response_model=List[Item])
async def list_items(skip: int = 0, limit: int = 100) -> List[Item]:
    """アイテム一覧を取得する"""
    items = list(items_db.values())
    return [Item(**item) for item in items[skip : skip + limit]]


@app.get("/items/{item_id}", response_model=Item)
async def get_item(item_id: int) -> Item:
    """指定IDのアイテムを取得する"""
    if item_id not in items_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found"
        )
    return Item(**items_db[item_id])


@app.put("/items/{item_id}", response_model=Item)
async def update_item(item_id: int, item: ItemUpdate) -> Item:
    """指定IDのアイテムを更新する"""
    if item_id not in items_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found"
        )

    stored_item = items_db[item_id]
    update_data = item.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        stored_item[key] = value

    items_db[item_id] = stored_item
    return Item(**stored_item)


@app.delete("/items/{item_id}")
async def delete_item(item_id: int) -> dict:
    """指定IDのアイテムを削除する"""
    if item_id not in items_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found"
        )

    del items_db[item_id]
    return {"message": "Item deleted successfully"}
```

### コードの解説（エンドポイントごと）

#### CREATE（POST /items）

```python
@app.post("/items", response_model=Item, status_code=status.HTTP_201_CREATED)
async def create_item(item: ItemCreate) -> Item:
```

- `@app.post`: POSTメソッドのエンドポイントを定義
- `response_model=Item`: レスポンスの型を指定（Swagger UIにも反映）
- `status_code=status.HTTP_201_CREATED`: 成功時のステータスコード（201 Created）
- `item: ItemCreate`: リクエストボディを`ItemCreate`モデルでバリデーション

#### READ（GET /items, GET /items/{item_id}）

```python
@app.get("/items", response_model=List[Item])
async def list_items(skip: int = 0, limit: int = 100) -> List[Item]:
```

- `skip`と`limit`: ページネーション用のクエリパラメータ
- デフォルト値が設定されているため、パラメータなしでも呼び出し可能

```python
@app.get("/items/{item_id}", response_model=Item)
async def get_item(item_id: int) -> Item:
```

- `{item_id}`: パスパラメータ（URL内の変数部分）
- `item_id: int`: 型ヒントにより自動的に整数に変換・バリデーション

#### UPDATE（PUT /items/{item_id}）

```python
update_data = item.model_dump(exclude_unset=True)
```

- `model_dump(exclude_unset=True)`: リクエストで明示的に送られたフィールドのみを辞書として取得
- これにより部分更新（送られていないフィールドは変更しない）が可能

#### DELETE（DELETE /items/{item_id}）

```python
@app.delete("/items/{item_id}")
async def delete_item(item_id: int) -> dict:
```

- `response_model`を省略すると、返り値の型チェックは行われない
- 削除成功時は確認メッセージを返す

## 4. HTTPステータスコードとエラーハンドリング

### HTTPExceptionの使い方

```python
from fastapi import HTTPException, status

if item_id not in items_db:
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Item with id {item_id} not found"
    )
```

### よく使うステータスコード

| コード | 定数 | 意味 |
|--------|------|------|
| 200 | HTTP_200_OK | 成功 |
| 201 | HTTP_201_CREATED | リソース作成成功 |
| 204 | HTTP_204_NO_CONTENT | 成功（レスポンスボディなし） |
| 400 | HTTP_400_BAD_REQUEST | リクエストが不正 |
| 404 | HTTP_404_NOT_FOUND | リソースが見つからない |
| 422 | HTTP_422_UNPROCESSABLE_ENTITY | バリデーションエラー |
| 500 | HTTP_500_INTERNAL_SERVER_ERROR | サーバー内部エラー |

### Pydanticによる自動バリデーション

Pydanticは、以下のバリデーションを自動で行います：

```python
# 不正なリクエスト例
{
    "name": 123,       # 型エラー: strが必要
    "price": "invalid" # 型エラー: floatが必要
}
```

FastAPIは自動的に422エラーを返します：

```json
{
    "detail": [
        {
            "type": "string_type",
            "loc": ["body", "name"],
            "msg": "Input should be a valid string",
            "input": 123
        }
    ]
}
```

## 5. 動作確認

### サーバーの起動

```bash
uvicorn main:app --reload
```

### curlコマンドでの確認

#### アイテム作成（POST）

```bash
curl -X POST "http://127.0.0.1:8000/items" \
  -H "Content-Type: application/json" \
  -d '{"name": "Sample Item", "price": 100.0, "description": "A sample item"}'
```

**レスポンス例**:
```json
{
  "id": 1,
  "name": "Sample Item",
  "description": "A sample item",
  "price": 100.0,
  "created_at": "2026-01-29T10:30:00.123456"
}
```

#### アイテム一覧取得（GET）

```bash
curl "http://127.0.0.1:8000/items"
```

#### 特定アイテム取得（GET）

```bash
curl "http://127.0.0.1:8000/items/1"
```

#### アイテム更新（PUT）

```bash
curl -X PUT "http://127.0.0.1:8000/items/1" \
  -H "Content-Type: application/json" \
  -d '{"price": 150.0}'
```

#### アイテム削除（DELETE）

```bash
curl -X DELETE "http://127.0.0.1:8000/items/1"
```

### Swagger UIでの確認

http://127.0.0.1:8000/docs にアクセスして、インタラクティブにAPIをテストできます。

## 6. よくあるエラーと対処法

### エラー1: 422 Unprocessable Entity

**原因**: リクエストボディの形式が不正

**対処法**:
- 必須フィールドが含まれているか確認
- フィールドの型が正しいか確認
- Content-Typeヘッダーが`application/json`か確認

```bash
# 悪い例（Content-Typeがない）
curl -X POST "http://127.0.0.1:8000/items" -d '{"name": "Test"}'

# 良い例
curl -X POST "http://127.0.0.1:8000/items" \
  -H "Content-Type: application/json" \
  -d '{"name": "Test", "price": 10.0}'
```

### エラー2: 404 Not Found

**原因**: 指定したIDのアイテムが存在しない

**対処法**:
- GET /items で存在するIDを確認
- IDが正しい整数か確認

### エラー3: "price" フィールドがバリデーションエラー

**原因**: 負の値やゼロを渡している場合（カスタムバリデーションがある場合）

**対処法**:
```python
# models.py でバリデーションを追加する場合
from pydantic import BaseModel, Field

class ItemCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float = Field(..., gt=0)  # 0より大きい値のみ許可
```

### エラー4: datetime関連のエラー

**原因**: `created_at`フィールドの形式が不正

**対処法**:
- ISO 8601形式（`YYYY-MM-DDTHH:MM:SS`）を使用
- `datetime.now().isoformat()`で自動生成

## 7. 実践演習

### 演習1: バリデーション付きモデルの作成

以下の仕様でモデルを改良してください：

- `name`は1文字以上50文字以下
- `price`は0より大きい値
- `description`は最大200文字

<details>
<summary>解答例</summary>

```python
from pydantic import BaseModel, Field
from typing import Optional

class ItemCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=50)
    description: Optional[str] = Field(None, max_length=200)
    price: float = Field(..., gt=0)
```

</details>

### 演習2: カテゴリ機能の追加

以下の機能を追加してください：

1. Itemに`category`フィールド（必須、文字列）を追加
2. GET /items にカテゴリでフィルタリングするクエリパラメータを追加

<details>
<summary>解答例</summary>

```python
# models.py
class ItemCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    category: str  # 追加

class Item(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    price: float
    category: str  # 追加
    created_at: str

# main.py
@app.get("/items", response_model=List[Item])
async def list_items(
    skip: int = 0,
    limit: int = 100,
    category: Optional[str] = None  # フィルタリングパラメータ
) -> List[Item]:
    items = list(items_db.values())

    # カテゴリでフィルタリング
    if category:
        items = [item for item in items if item["category"] == category]

    return [Item(**item) for item in items[skip : skip + limit]]
```

</details>

### 演習3: 検索機能の追加

`name`フィールドで部分一致検索できるエンドポイントを追加してください：

- エンドポイント: `GET /items/search?q=keyword`
- 大文字小文字を区別しない検索

<details>
<summary>解答例</summary>

```python
@app.get("/items/search", response_model=List[Item])
async def search_items(q: str) -> List[Item]:
    """アイテム名で検索する"""
    items = list(items_db.values())
    results = [
        item for item in items
        if q.lower() in item["name"].lower()
    ]
    return [Item(**item) for item in results]
```

</details>

## 8. まとめ

このチュートリアルで学んだこと：

1. **Pydanticモデル**: 入力バリデーションとレスポンス型定義
2. **CRUD操作**: POST（作成）、GET（読み取り）、PUT（更新）、DELETE（削除）
3. **HTTPException**: エラーハンドリングとステータスコード
4. **response_model**: Swagger UIへの型情報の反映
5. **クエリパラメータ**: ページネーションとフィルタリング

## 次のステップ

次のチュートリアルでは、非同期処理とデータベース連携を学びます：
- [FastAPI非同期処理とデータベース連携](03_async_database.md)

## 参考リソース

- [FastAPI公式ドキュメント - リクエストボディ](https://fastapi.tiangolo.com/ja/tutorial/body/)
- [FastAPI公式ドキュメント - エラーハンドリング](https://fastapi.tiangolo.com/ja/tutorial/handling-errors/)
- [Pydantic公式ドキュメント - Field バリデーション](https://docs.pydantic.dev/latest/concepts/fields/)
