# FastAPI非同期処理とデータベース連携

## 学習目標

- Pythonの非同期処理（async/await）の基本概念を理解できる
- SQLAlchemyを使ったデータベース接続を実装できる
- 非同期CRUD操作を実装できる
- データベースマイグレーション（Alembic）の基本を理解できる

## 前提知識

- [FastAPI CRUD APIチュートリアル](02_crud_api.md) を完了していること
- SQLの基本的な知識（SELECT, INSERT, UPDATE, DELETE）
- Pythonの型ヒント構文

## 1. 非同期処理（async/await）とは？

### 同期処理と非同期処理の違い

**同期処理（Synchronous）**:
```python
def get_data():
    result = slow_database_query()  # ここで待機（ブロッキング）
    return result
```

**非同期処理（Asynchronous）**:
```python
async def get_data():
    result = await slow_database_query()  # 待機中も他の処理を実行可能
    return result
```

### なぜ非同期処理が重要なのか？

```
同期処理（1リクエストずつ処理）:
リクエストA: [======DB待機======][処理]
リクエストB:                          [======DB待機======][処理]
リクエストC:                                                    [======DB待機======][処理]
→ 全体時間: 長い

非同期処理（待機中に他を処理）:
リクエストA: [======DB待機======][処理]
リクエストB:    [======DB待機======][処理]
リクエストC:       [======DB待機======][処理]
→ 全体時間: 短い
```

### async/awaitの基本構文

```python
import asyncio

# 非同期関数の定義
async def hello():
    print("Hello")
    await asyncio.sleep(1)  # 1秒待機（非同期）
    print("World")

# 非同期関数の呼び出し
asyncio.run(hello())  # メインスレッドから実行する場合
await hello()  # 別の非同期関数内から呼び出す場合
```

### コードの解説（行ごと）

```python
import asyncio  # Pythonの非同期処理ライブラリ

async def hello():  # async キーワードで非同期関数を定義
    print("Hello")
    await asyncio.sleep(1)  # await で非同期処理の完了を待機
    print("World")

# asyncio.run() でイベントループを開始し、非同期関数を実行
asyncio.run(hello())
```

**ポイント**:
- `async def`: 非同期関数（コルーチン）を定義
- `await`: 非同期処理の完了を待機（他の処理をブロックしない）
- `asyncio.run()`: イベントループを作成して非同期関数を実行

## 2. プロジェクト構成

### ディレクトリ構造

```
fastapi_async_db/
├── main.py           # FastAPIアプリケーション
├── database.py       # データベース接続設定
├── models.py         # SQLAlchemyモデル
├── schemas.py        # Pydanticスキーマ
├── crud.py           # CRUD操作
├── alembic/          # マイグレーション設定
│   ├── versions/     # マイグレーションファイル
│   └── env.py
├── alembic.ini       # Alembic設定
└── requirements.txt  # 依存パッケージ
```

### 必要なパッケージのインストール

```bash
pip install fastapi[standard] sqlalchemy aiosqlite alembic
```

**パッケージの説明**:
- `fastapi[standard]`: FastAPIフレームワーク + Uvicorn
- `sqlalchemy`: Python用ORM（Object-Relational Mapping）
- `aiosqlite`: SQLiteの非同期ドライバ
- `alembic`: SQLAlchemyのマイグレーションツール

## 3. データベース接続設定

### database.py

```python
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base

# SQLiteの非同期接続URL
DATABASE_URL = "sqlite+aiosqlite:///./items.db"

# 非同期エンジンの作成
engine = create_async_engine(
    DATABASE_URL,
    echo=True,  # SQLログを出力（開発時のみ）
)

# 非同期セッションファクトリー
AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

# モデルのベースクラス
Base = declarative_base()


async def get_db():
    """FastAPIのDependency Injectionで使用するDBセッション取得関数"""
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()
```

### コードの解説（行ごと）

```python
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
# create_async_engine: 非同期対応のDBエンジンを作成
# AsyncSession: 非同期操作に対応したセッションクラス
# async_sessionmaker: 非同期セッションのファクトリー

from sqlalchemy.orm import declarative_base
# declarative_base: モデルクラスのベースを生成

DATABASE_URL = "sqlite+aiosqlite:///./items.db"
# sqlite+aiosqlite: 非同期SQLiteドライバを指定
# ./items.db: データベースファイルのパス

engine = create_async_engine(
    DATABASE_URL,
    echo=True,  # 実行されるSQLをログ出力（本番ではFalse）
)

AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,  # 非同期セッションを使用
    expire_on_commit=False,  # コミット後もオブジェクトを使用可能に
)

Base = declarative_base()  # 全モデルの親クラス


async def get_db():
    """Dependency Injection用のジェネレーター関数"""
    async with AsyncSessionLocal() as session:
        try:
            yield session  # セッションを提供
        finally:
            await session.close()  # 使用後は必ずクローズ
```

**ポイント**:
- `sqlite+aiosqlite:///`: 非同期SQLiteの接続URL形式
- `echo=True`: 開発時はSQLログが見えて便利（本番では`False`）
- `expire_on_commit=False`: コミット後もオブジェクトの属性にアクセス可能
- `yield`: FastAPIのDependency Injectionパターン

## 4. SQLAlchemyモデルの定義

### models.py

```python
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
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
```

### コードの解説（行ごと）

```python
from sqlalchemy import Column, Integer, String, Float, DateTime
# Column: テーブルのカラムを定義
# Integer, String, Float, DateTime: データ型

from sqlalchemy.sql import func
# func: SQL関数（NOW()など）を使用するため

from database import Base
# 作成したBaseクラスをインポート


class Item(Base):
    """SQLAlchemyモデル = データベーステーブルの定義"""
    __tablename__ = "items"  # テーブル名を指定

    id = Column(Integer, primary_key=True, index=True)
    # primary_key=True: 主キー
    # index=True: インデックスを作成（検索高速化）

    name = Column(String(100), nullable=False)
    # String(100): 最大100文字の文字列
    # nullable=False: NULL禁止（必須フィールド）

    description = Column(String(500), nullable=True)
    # nullable=True: NULL許可（オプショナルフィールド）

    price = Column(Float, nullable=False)
    # Float: 浮動小数点数

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    # server_default=func.now(): INSERT時にDBサーバー側で現在時刻を設定

    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    # onupdate=func.now(): UPDATE時に自動的に現在時刻を設定
```

**ポイント**:
- `__tablename__`: データベーステーブル名を明示的に指定
- `primary_key=True`: 自動採番される主キー
- `server_default`: データベース側で値を生成
- `onupdate`: 更新時に自動で値を設定

## 5. Pydanticスキーマの定義

### schemas.py

```python
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class ItemCreate(BaseModel):
    """アイテム作成用スキーマ"""
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    price: float = Field(..., gt=0)


class ItemUpdate(BaseModel):
    """アイテム更新用スキーマ"""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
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
```

### SQLAlchemyモデルとPydanticスキーマの違い

| 観点 | SQLAlchemy Model | Pydantic Schema |
|------|------------------|-----------------|
| **用途** | データベーステーブル定義 | APIリクエスト/レスポンス定義 |
| **バリデーション** | DB制約（NOT NULL等） | 入力バリデーション（長さ、範囲等） |
| **自動生成フィールド** | id, created_at等 | レスポンスに含める |
| **ファイル** | models.py | schemas.py |

## 6. 非同期CRUD操作

### crud.py

```python
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from typing import Optional, Sequence
from models import Item
from schemas import ItemCreate, ItemUpdate


async def create_item(db: AsyncSession, item: ItemCreate) -> Item:
    """新規アイテムを作成"""
    db_item = Item(
        name=item.name,
        description=item.description,
        price=item.price
    )
    db.add(db_item)
    await db.commit()
    await db.refresh(db_item)
    return db_item


async def get_item(db: AsyncSession, item_id: int) -> Optional[Item]:
    """指定IDのアイテムを取得"""
    result = await db.execute(select(Item).where(Item.id == item_id))
    return result.scalar_one_or_none()


async def get_items(
    db: AsyncSession,
    skip: int = 0,
    limit: int = 100
) -> Sequence[Item]:
    """アイテム一覧を取得"""
    result = await db.execute(
        select(Item)
        .offset(skip)
        .limit(limit)
        .order_by(Item.id)
    )
    return result.scalars().all()


async def update_item(
    db: AsyncSession,
    item_id: int,
    item: ItemUpdate
) -> Optional[Item]:
    """アイテムを更新"""
    db_item = await get_item(db, item_id)
    if db_item is None:
        return None

    update_data = item.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_item, key, value)

    await db.commit()
    await db.refresh(db_item)
    return db_item


async def delete_item(db: AsyncSession, item_id: int) -> bool:
    """アイテムを削除"""
    db_item = await get_item(db, item_id)
    if db_item is None:
        return False

    await db.delete(db_item)
    await db.commit()
    return True
```

### コードの解説（関数ごと）

#### create_item（作成）

```python
async def create_item(db: AsyncSession, item: ItemCreate) -> Item:
    db_item = Item(
        name=item.name,
        description=item.description,
        price=item.price
    )
    db.add(db_item)  # セッションに追加（まだDBには書き込まれない）
    await db.commit()  # DBにコミット（ここで実際に書き込み）
    await db.refresh(db_item)  # DBから最新の状態を取得（id, created_atなど）
    return db_item
```

#### get_item（単一取得）

```python
async def get_item(db: AsyncSession, item_id: int) -> Optional[Item]:
    result = await db.execute(select(Item).where(Item.id == item_id))
    # select(Item): SELECT * FROM items
    # .where(Item.id == item_id): WHERE id = ?
    return result.scalar_one_or_none()
    # scalar_one_or_none(): 1件取得、なければNone
```

#### get_items（一覧取得）

```python
async def get_items(db: AsyncSession, skip: int = 0, limit: int = 100) -> Sequence[Item]:
    result = await db.execute(
        select(Item)
        .offset(skip)   # OFFSET ?（スキップ数）
        .limit(limit)   # LIMIT ?（取得件数）
        .order_by(Item.id)  # ORDER BY id
    )
    return result.scalars().all()
    # scalars(): 各行をモデルオブジェクトとして取得
    # all(): 全件をリストで返す
```

#### update_item（更新）

```python
async def update_item(db: AsyncSession, item_id: int, item: ItemUpdate) -> Optional[Item]:
    db_item = await get_item(db, item_id)
    if db_item is None:
        return None

    update_data = item.model_dump(exclude_unset=True)
    # exclude_unset=True: 明示的に設定されたフィールドのみ取得
    for key, value in update_data.items():
        setattr(db_item, key, value)  # 動的に属性を更新

    await db.commit()
    await db.refresh(db_item)  # updated_atの更新を反映
    return db_item
```

#### delete_item（削除）

```python
async def delete_item(db: AsyncSession, item_id: int) -> bool:
    db_item = await get_item(db, item_id)
    if db_item is None:
        return False

    await db.delete(db_item)  # 削除対象としてマーク
    await db.commit()  # 実際に削除
    return True
```

## 7. FastAPIアプリケーション

### main.py

```python
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager
from typing import List

from database import engine, Base, get_db
from schemas import ItemCreate, ItemUpdate, ItemResponse
import crud


@asynccontextmanager
async def lifespan(app: FastAPI):
    """アプリケーションのライフサイクル管理"""
    # 起動時: テーブルを作成
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # 終了時: 必要に応じてクリーンアップ処理


app = FastAPI(
    title="Async Items API",
    description="非同期CRUD API with SQLAlchemy",
    version="1.0.0",
    lifespan=lifespan,
)


@app.post("/items", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
async def create_item(item: ItemCreate, db: AsyncSession = Depends(get_db)):
    """新しいアイテムを作成"""
    return await crud.create_item(db, item)


@app.get("/items", response_model=List[ItemResponse])
async def list_items(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db)
):
    """アイテム一覧を取得"""
    return await crud.get_items(db, skip=skip, limit=limit)


@app.get("/items/{item_id}", response_model=ItemResponse)
async def get_item(item_id: int, db: AsyncSession = Depends(get_db)):
    """指定IDのアイテムを取得"""
    item = await crud.get_item(db, item_id)
    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found"
        )
    return item


@app.put("/items/{item_id}", response_model=ItemResponse)
async def update_item(
    item_id: int,
    item: ItemUpdate,
    db: AsyncSession = Depends(get_db)
):
    """アイテムを更新"""
    updated_item = await crud.update_item(db, item_id, item)
    if updated_item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found"
        )
    return updated_item


@app.delete("/items/{item_id}")
async def delete_item(item_id: int, db: AsyncSession = Depends(get_db)):
    """アイテムを削除"""
    success = await crud.delete_item(db, item_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found"
        )
    return {"message": "Item deleted successfully"}
```

### コードの解説（重要ポイント）

#### lifespanによるアプリ起動/終了時の処理

```python
@asynccontextmanager
async def lifespan(app: FastAPI):
    # 起動時の処理
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        # run_sync: 同期関数を非同期コンテキストで実行
        # create_all: 全テーブルを作成（存在しない場合のみ）
    yield  # ここでアプリケーションが実行される
    # 終了時の処理（必要に応じて）
```

#### Dependency Injection

```python
@app.get("/items/{item_id}")
async def get_item(item_id: int, db: AsyncSession = Depends(get_db)):
    # db = Depends(get_db): get_db()を自動的に呼び出し、セッションを注入
    # リクエスト終了時に自動でセッションがクローズされる
```

## 8. データベースマイグレーション（Alembic）

### なぜマイグレーションが必要か？

開発中にモデルを変更した場合、直接`create_all`を使うと：
- 既存のカラムを変更できない
- データが失われる可能性がある
- チーム開発でDB構造の同期が困難

**Alembic**を使うと：
- モデルの変更を追跡
- 変更内容をスクリプト化（バージョン管理）
- 安全にスキーマを更新/ロールバック

### Alembicの初期設定

```bash
# Alembicを初期化（非同期モード）
alembic init -t async alembic
```

このコマンドで以下が生成されます：
- `alembic/`: マイグレーション設定ディレクトリ
- `alembic.ini`: 設定ファイル

### alembic.ini の編集

```ini
# alembic.ini
sqlalchemy.url = sqlite+aiosqlite:///./items.db
```

### alembic/env.py の編集

```python
# alembic/env.py
import asyncio
from logging.config import fileConfig
from sqlalchemy import pool
from sqlalchemy.ext.asyncio import async_engine_from_config
from alembic import context

# モデルをインポート
from database import Base
from models import Item  # 全モデルをインポート

config = context.config
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata  # マイグレーション対象のメタデータ


def run_migrations_offline() -> None:
    """オフラインモードでマイグレーションを実行"""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection):
    context.configure(connection=connection, target_metadata=target_metadata)
    with context.begin_transaction():
        context.run_migrations()


async def run_async_migrations() -> None:
    """非同期モードでマイグレーションを実行"""
    connectable = async_engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)
    await connectable.dispose()


def run_migrations_online() -> None:
    """オンラインモードでマイグレーションを実行"""
    asyncio.run(run_async_migrations())


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
```

### マイグレーションの実行

#### 1. マイグレーションファイルの自動生成

```bash
# モデルの変更を検出し、マイグレーションファイルを作成
alembic revision --autogenerate -m "create items table"
```

生成されるファイル例（`alembic/versions/xxxx_create_items_table.py`）:

```python
"""create items table

Revision ID: xxxx
Revises:
Create Date: 2026-01-29 10:00:00.000000
"""
from alembic import op
import sqlalchemy as sa

revision = 'xxxx'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        'items',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(length=100), nullable=False),
        sa.Column('description', sa.String(length=500), nullable=True),
        sa.Column('price', sa.Float(), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('(CURRENT_TIMESTAMP)'), nullable=True),
        sa.Column('updated_at', sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_items_id'), 'items', ['id'], unique=False)


def downgrade() -> None:
    op.drop_index(op.f('ix_items_id'), table_name='items')
    op.drop_table('items')
```

#### 2. マイグレーションの適用

```bash
# 最新バージョンまでマイグレーション
alembic upgrade head
```

#### 3. マイグレーションのロールバック

```bash
# 1つ前のバージョンに戻す
alembic downgrade -1

# 特定のバージョンに戻す
alembic downgrade <revision_id>
```

#### 4. マイグレーション履歴の確認

```bash
# 適用済みマイグレーションを表示
alembic history

# 現在のバージョンを表示
alembic current
```

### モデル変更時のワークフロー

1. `models.py` でモデルを変更（例: カラム追加）
2. `alembic revision --autogenerate -m "add category column"`
3. 生成されたマイグレーションファイルを確認
4. `alembic upgrade head` で適用

```python
# models.py にカテゴリカラムを追加
class Item(Base):
    __tablename__ = "items"
    # ... 既存のカラム
    category = Column(String(50), nullable=True)  # 新しいカラム
```

## 9. 動作確認

### サーバーの起動

```bash
uvicorn main:app --reload
```

### curlコマンドでの確認

#### アイテム作成

```bash
curl -X POST "http://127.0.0.1:8000/items" \
  -H "Content-Type: application/json" \
  -d '{"name": "Async Item", "price": 99.99, "description": "非同期で作成"}'
```

**期待されるレスポンス**:
```json
{
  "id": 1,
  "name": "Async Item",
  "description": "非同期で作成",
  "price": 99.99,
  "created_at": "2026-01-29T10:30:00.123456+00:00",
  "updated_at": null
}
```

#### アイテム一覧取得

```bash
curl "http://127.0.0.1:8000/items"
```

#### アイテム更新

```bash
curl -X PUT "http://127.0.0.1:8000/items/1" \
  -H "Content-Type: application/json" \
  -d '{"price": 149.99}'
```

#### アイテム削除

```bash
curl -X DELETE "http://127.0.0.1:8000/items/1"
```

### SQLログの確認

`echo=True` を設定しているため、ターミナルにSQLが出力されます：

```sql
2026-01-29 10:30:00,123 INFO sqlalchemy.engine.Engine BEGIN (implicit)
2026-01-29 10:30:00,124 INFO sqlalchemy.engine.Engine INSERT INTO items (name, description, price) VALUES (?, ?, ?)
2026-01-29 10:30:00,124 INFO sqlalchemy.engine.Engine [generated in 0.00010s] ('Async Item', '非同期で作成', 99.99)
2026-01-29 10:30:00,125 INFO sqlalchemy.engine.Engine COMMIT
```

## 10. PostgreSQLへの移行

SQLiteは開発に便利ですが、本番環境ではPostgreSQLを使用することが一般的です。

### 必要なパッケージ

```bash
pip install asyncpg  # PostgreSQLの非同期ドライバ
```

### database.py の変更

```python
# SQLite（開発）
# DATABASE_URL = "sqlite+aiosqlite:///./items.db"

# PostgreSQL（本番）
DATABASE_URL = "postgresql+asyncpg://user:password@localhost:5432/dbname"
```

### 環境変数での管理（推奨）

```python
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite+aiosqlite:///./items.db"  # デフォルト値
)
```

`.env` ファイル:
```
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/mydb
```

## 11. よくあるエラーと対処法

### エラー1: "greenlet_spawn has not been called"

**原因**: 非同期セッションで同期的なアクセスを行った

**対処法**:
```python
# 悪い例（同期的アクセス）
item.name  # セッション外でアクセス

# 良い例（refresh後にアクセス）
await db.refresh(item)
item.name
```

### エラー2: "Instance is not bound to a Session"

**原因**: コミット後にセッションからデタッチされたオブジェクトにアクセス

**対処法**:
```python
# expire_on_commit=False を設定（database.pyで設定済み）
AsyncSessionLocal = async_sessionmaker(
    engine,
    expire_on_commit=False,  # これが重要
)
```

### エラー3: "database is locked" (SQLite)

**原因**: 複数の書き込み操作が同時に発生

**対処法**:
- 本番環境ではPostgreSQLを使用
- 開発時は同時アクセスを制限

### エラー4: Alembicで "Target database is not up to date"

**原因**: マイグレーションの適用状態が不整合

**対処法**:
```bash
# 現在の状態を確認
alembic current

# 強制的にheadにマーク（データは変更されない）
alembic stamp head
```

## 12. 実践演習

### 演習1: ユーザーモデルの追加

以下の仕様でUserモデルを追加してください：

- テーブル名: `users`
- カラム: id, email (unique), name, created_at
- 対応するPydanticスキーマとCRUD操作を実装

<details>
<summary>解答例</summary>

```python
# models.py
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    name = Column(String(100), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# schemas.py
class UserCreate(BaseModel):
    email: str = Field(..., pattern=r"^[\w\.-]+@[\w\.-]+\.\w+$")
    name: str = Field(..., min_length=1, max_length=100)

class UserResponse(BaseModel):
    id: int
    email: str
    name: str
    created_at: datetime

    class Config:
        from_attributes = True


# crud.py
async def create_user(db: AsyncSession, user: UserCreate) -> User:
    db_user = User(email=user.email, name=user.name)
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    return db_user

async def get_user_by_email(db: AsyncSession, email: str) -> Optional[User]:
    result = await db.execute(select(User).where(User.email == email))
    return result.scalar_one_or_none()
```

</details>

### 演習2: ItemとUserのリレーション

ItemにUserへの外部キーを追加し、「誰が作成したか」を記録してください。

<details>
<summary>解答例</summary>

```python
# models.py
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship

class Item(Base):
    __tablename__ = "items"
    # ... 既存のカラム
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    owner = relationship("User", back_populates="items")

class User(Base):
    __tablename__ = "users"
    # ... 既存のカラム
    items = relationship("Item", back_populates="owner")


# schemas.py
class ItemResponse(BaseModel):
    # ... 既存のフィールド
    owner_id: Optional[int]

# crud.py
async def create_item(db: AsyncSession, item: ItemCreate, owner_id: int) -> Item:
    db_item = Item(
        name=item.name,
        description=item.description,
        price=item.price,
        owner_id=owner_id
    )
    # ...
```

</details>

### 演習3: トランザクション処理

複数のアイテムを一括作成し、1つでも失敗したらすべてロールバックする処理を実装してください。

<details>
<summary>解答例</summary>

```python
# crud.py
async def create_items_batch(
    db: AsyncSession,
    items: List[ItemCreate]
) -> List[Item]:
    """複数アイテムを一括作成（トランザクション）"""
    try:
        db_items = []
        for item in items:
            db_item = Item(
                name=item.name,
                description=item.description,
                price=item.price
            )
            db.add(db_item)
            db_items.append(db_item)

        await db.commit()

        for db_item in db_items:
            await db.refresh(db_item)

        return db_items
    except Exception as e:
        await db.rollback()  # エラー時はロールバック
        raise e


# main.py
@app.post("/items/batch", response_model=List[ItemResponse])
async def create_items_batch(
    items: List[ItemCreate],
    db: AsyncSession = Depends(get_db)
):
    """複数アイテムを一括作成"""
    return await crud.create_items_batch(db, items)
```

</details>

## 13. まとめ

このチュートリアルで学んだこと：

1. **非同期処理（async/await）**: 同時リクエストを効率的に処理
2. **SQLAlchemy非同期モード**: `AsyncSession`、`async_sessionmaker`
3. **非同期CRUD操作**: `await db.execute()`、`await db.commit()`
4. **Alembicマイグレーション**: モデル変更を安全にDBに反映
5. **Dependency Injection**: `Depends(get_db)` でセッションを注入

## 次のステップ

次のチュートリアルでは、FastAPIとフロントエンドの統合を学びます：
- [FastAPI + Reactフルスタックアプリ](../08_fullstack/01_fastapi_react.md)

または、Djangoでのバックエンド開発を学ぶ場合：
- [Django入門：プロジェクト作成](../03_django/01_project_setup.md)

## 参考リソース

- [FastAPI公式ドキュメント - 非同期SQL（Async）](https://fastapi.tiangolo.com/ja/advanced/async-sql-databases/)
- [SQLAlchemy公式ドキュメント - 非同期I/O](https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html)
- [Alembic公式ドキュメント](https://alembic.sqlalchemy.org/en/latest/)
- [aiosqlite GitHub](https://github.com/omnilib/aiosqlite)
- [asyncpg GitHub](https://github.com/MagicStack/asyncpg)
