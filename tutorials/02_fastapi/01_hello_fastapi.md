# FastAPI入門：最初のREST APIを作る

## 学習目標

- FastAPIとUvicornをインストールできる
- 最小限のREST APIを実装できる
- Swagger UIで自動生成されたAPIドキュメントを確認できる
- uvicornコマンドでAPIサーバーを起動できる

## 前提知識

- Pythonの基本的な構文（関数定義、import文）
- ターミナルでのコマンド実行

## 1. FastAPIとは？

**FastAPI**は、Pythonで書かれたモダンで高速なWebフレームワークです。

### FastAPIの主な特徴

| 特徴 | 説明 |
|------|------|
| **高速** | NodeJS並みのパフォーマンス（Starlette + Pydantic） |
| **型安全** | Pythonの型ヒントを活用した自動バリデーション |
| **自動ドキュメント生成** | Swagger UI / ReDocが自動生成される |
| **非同期サポート** | async/await による非同期処理に対応 |
| **開発効率** | 少ないコードで多機能なAPIを構築可能 |

## 2. FastAPIのインストール

### 仮想環境の作成（推奨）

```bash
# 仮想環境を作成
python -m venv venv

# 仮想環境を有効化
# macOS/Linux:
source venv/bin/activate

# Windows:
venv\Scripts\activate
```

### FastAPIとUvicornのインストール

```bash
pip install "fastapi[standard]"
```

`fastapi[standard]` には以下が含まれます：
- **FastAPI**: フレームワーク本体
- **Uvicorn**: ASGIサーバー（FastAPIを動かすためのサーバー）
- **Pydantic**: データバリデーションライブラリ

インストール確認：

```bash
pip list | grep fastapi
```

## 3. 最初のFastAPI アプリケーション

### main.py を作成

プロジェクトディレクトリに `main.py` を作成します：

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}
```

### コードの解説（行ごと）

```python
from fastapi import FastAPI  # FastAPIクラスをインポート

app = FastAPI()  # FastAPIアプリケーションのインスタンスを作成

@app.get("/")  # GETリクエストのルート（/）を定義するデコレーター
async def root():  # 非同期関数を定義（asyncは非同期処理を示す）
    return {"message": "Hello World"}  # 辞書形式でJSONレスポンスを返す
```

**ポイント**：
- `app = FastAPI()`: アプリケーションのエントリーポイント
- `@app.get("/")`: ルートパス（`/`）へのGETリクエストを処理
- `async def`: 非同期関数（`def`でも動作するが、非同期推奨）
- `return {"message": ...}`: 辞書を返すと自動的にJSONに変換される

## 4. サーバーの起動

### uvicornコマンドでサーバーを起動

```bash
uvicorn main:app --reload
```

**コマンドの説明**：
- `main`: Pythonファイル名（`main.py`）
- `app`: ファイル内のFastAPIインスタンス変数名
- `--reload`: ファイル変更時に自動リロード（開発用）

### 起動成功の確認

ターミナルに以下のように表示されます：

```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [xxxxx] using StatReload
INFO:     Started server process [xxxxx]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

## 5. APIの動作確認

### ブラウザでアクセス

ブラウザで http://127.0.0.1:8000 を開くと、以下のJSON応答が表示されます：

```json
{
  "message": "Hello World"
}
```

### curlコマンドでアクセス

ターミナルから以下のコマンドでも確認できます：

```bash
curl http://127.0.0.1:8000
```

### Pythonのrequestsライブラリでアクセス

```python
import requests

response = requests.get("http://127.0.0.1:8000")
print(response.json())  # {'message': 'Hello World'}
```

## 6. Swagger UIで自動生成されたドキュメントを確認

FastAPIの最大の特徴の1つが**自動ドキュメント生成**です。

### Swagger UIにアクセス

ブラウザで http://127.0.0.1:8000/docs を開くと、以下が表示されます：

- **エンドポイント一覧**: 定義したすべてのAPIパス
- **Try it out機能**: ブラウザから直接APIをテスト可能
- **リクエスト/レスポンスの型情報**: Pydanticモデルに基づく自動生成

### Swagger UIの使い方

1. `GET /` をクリックして展開
2. 「Try it out」ボタンをクリック
3. 「Execute」ボタンをクリック
4. レスポンスが表示される

### ReDoc形式のドキュメント

http://127.0.0.1:8000/redoc でReDoc形式のドキュメントも確認できます。

## 7. 複数のエンドポイントを追加

### main.py に追加のエンドポイントを定義

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/items/{item_id}")
async def read_item(item_id: int):
    return {"item_id": item_id}

@app.get("/users/me")
async def read_user_me():
    return {"user_id": "the current user"}

@app.get("/users/{user_id}")
async def read_user(user_id: str):
    return {"user_id": user_id}
```

### パスパラメータの解説

```python
@app.get("/items/{item_id}")
async def read_item(item_id: int):
    return {"item_id": item_id}
```

- `{item_id}`: パスパラメータ（URL内の変数）
- `item_id: int`: 型ヒントで`int`型を指定
- FastAPIが自動的に型変換とバリデーションを実行

### 動作確認

```bash
# 正常なリクエスト
curl http://127.0.0.1:8000/items/42
# レスポンス: {"item_id": 42}

# 型エラー（文字列を渡す）
curl http://127.0.0.1:8000/items/foo
# レスポンス: {"detail": [{"loc": ["path", "item_id"], "msg": "value is not a valid integer", ...}]}
```

## 8. クエリパラメータの追加

### クエリパラメータの実装

```python
from fastapi import FastAPI

app = FastAPI()

fake_items_db = [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}]

@app.get("/items/")
async def read_items(skip: int = 0, limit: int = 10):
    return fake_items_db[skip : skip + limit]
```

### クエリパラメータの解説

- `skip: int = 0`: デフォルト値0を持つクエリパラメータ
- `limit: int = 10`: デフォルト値10を持つクエリパラメータ
- URL例: `/items/?skip=0&limit=2`

### 動作確認

```bash
# デフォルト値を使用
curl http://127.0.0.1:8000/items/
# レスポンス: [{"item_name":"Foo"},{"item_name":"Bar"},{"item_name":"Baz"}]

# クエリパラメータを指定
curl http://127.0.0.1:8000/items/?skip=1&limit=1
# レスポンス: [{"item_name":"Bar"}]
```

## 9. POSTリクエストの実装

### Pydanticモデルの定義

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None

@app.post("/items/")
async def create_item(item: Item):
    return {"item_name": item.name, "total": item.price + (item.tax or 0)}
```

### Pydanticモデルの解説

```python
class Item(BaseModel):
    name: str  # 必須フィールド
    description: str | None = None  # オプショナル（デフォルトNone）
    price: float  # 必須フィールド
    tax: float | None = None  # オプショナル
```

- `BaseModel`: Pydanticのベースクラス
- 型ヒントにより自動バリデーション
- `str | None` はPython 3.10+の構文（3.9以前は`Optional[str]`）

### POSTリクエストの送信

#### curlコマンド

```bash
curl -X POST "http://127.0.0.1:8000/items/" \
  -H "Content-Type: application/json" \
  -d '{"name": "Sample Item", "price": 42.0, "tax": 3.2}'
```

#### Pythonのrequests

```python
import requests

item_data = {
    "name": "Sample Item",
    "price": 42.0,
    "tax": 3.2
}

response = requests.post("http://127.0.0.1:8000/items/", json=item_data)
print(response.json())  # {'item_name': 'Sample Item', 'total': 45.2}
```

#### Swagger UIから送信

1. http://127.0.0.1:8000/docs にアクセス
2. `POST /items/` を展開
3. 「Try it out」をクリック
4. リクエストボディを編集
5. 「Execute」をクリック

## 10. よくあるエラーと対処法

### エラー1: "ModuleNotFoundError: No module named 'fastapi'"

**原因**: FastAPIがインストールされていない

**対処法**:
```bash
pip install "fastapi[standard]"
```

### エラー2: "Address already in use"

**原因**: 8000番ポートが既に使用されている

**対処法**:
```bash
# ポート番号を変更して起動
uvicorn main:app --reload --port 8001
```

### エラー3: "ImportError: cannot import name 'FastAPI'"

**原因**: ファイル名が`fastapi.py`になっている（ライブラリ名と衝突）

**対処法**:
```bash
# ファイル名を変更
mv fastapi.py main.py
```

### エラー4: コード変更が反映されない

**原因**: `--reload` オプションが指定されていない

**対処法**:
```bash
uvicorn main:app --reload  # --reloadを追加
```

## 11. 実践演習

### 演習1: シンプルな計算APIを作成

以下のエンドポイントを実装してください：

1. `GET /add?a=10&b=5` → `{"result": 15}`
2. `GET /multiply/{x}/{y}` → `{"result": x * y}`

<details>
<summary>解答例</summary>

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/add")
async def add(a: float, b: float):
    return {"result": a + b}

@app.get("/multiply/{x}/{y}")
async def multiply(x: float, y: float):
    return {"result": x * y}
```

</details>

### 演習2: ユーザー登録APIを作成

以下の仕様でユーザー登録APIを実装してください：

- エンドポイント: `POST /users`
- リクエストボディ: `{"name": "Alice", "email": "alice@example.com", "age": 25}`
- レスポンス: `{"id": 1, "name": "Alice", "email": "alice@example.com", "age": 25}`

<details>
<summary>解答例</summary>

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name: str
    email: str
    age: int

user_id_counter = 1

@app.post("/users")
async def create_user(user: User):
    global user_id_counter
    response = {"id": user_id_counter, **user.dict()}
    user_id_counter += 1
    return response
```

</details>

## 次のステップ

次のチュートリアルでは、CRUD操作を実装してデータベースと連携します：
- [FastAPI CRUD APIチュートリアル](02_crud_api.md)

## 参考リソース

- [FastAPI公式ドキュメント](https://fastapi.tiangolo.com/)
- [FastAPI公式チュートリアル（日本語）](https://fastapi.tiangolo.com/ja/)
- [Pydanticドキュメント](https://docs.pydantic.dev/)
