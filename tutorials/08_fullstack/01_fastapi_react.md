# FastAPI + Reactフルスタックアプリチュートリアル

## 学習目標

- FastAPIバックエンドとReactフロントエンドを接続できる
- CORSの設定方法を理解する
- 環境変数を使った設定管理ができる
- フロントエンドからバックエンドAPIを呼び出せる

## 前提知識

- [FastAPI CRUD APIチュートリアル](../02_fastapi/02_crud_api.md)を完了していること
- [Reactイベント処理とフォームチュートリアル](../06_react/04_react_events_forms.md)を完了していること

## 1. フルスタックアプリの構成

### プロジェクト構成

フルスタックアプリケーションでは、バックエンドとフロントエンドを別々のプロジェクトとして管理します。

```
fullstack-app/
├── backend/           # FastAPIバックエンド
│   ├── main.py
│   ├── models.py
│   ├── requirements.txt
│   └── .env
└── frontend/          # Reactフロントエンド
    ├── src/
    │   ├── App.jsx
    │   └── components/
    ├── package.json
    └── .env
```

### 通信の流れ

```
[React フロントエンド]  ←→  [FastAPI バックエンド]  ←→  [データベース]
   (localhost:5173)          (localhost:8000)           (SQLite)
         ↓                         ↓
    ブラウザで実行              サーバーで実行
```

## 2. バックエンドの準備

### FastAPIプロジェクトの作成

```bash
mkdir -p fullstack-app/backend
cd fullstack-app/backend
```

### 必要なパッケージのインストール

```bash
pip install "fastapi[standard]" python-dotenv
```

### 環境変数ファイルの作成

`.env` ファイルを作成：

```env
# .env
APP_NAME="Items API"
CORS_ORIGINS=http://localhost:5173,http://localhost:3000
DEBUG=true
```

### Pydanticモデルの定義

`models.py` を作成：

```python
from pydantic import BaseModel, Field
from typing import Optional

class ItemCreate(BaseModel):
    """アイテム作成時のリクエストモデル"""
    name: str = Field(..., min_length=1, max_length=100, description="アイテム名")
    description: Optional[str] = Field(None, max_length=500, description="説明")
    price: float = Field(..., gt=0, description="価格（0より大きい値）")

class ItemUpdate(BaseModel):
    """アイテム更新時のリクエストモデル"""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    price: Optional[float] = Field(None, gt=0)

class Item(BaseModel):
    """アイテムのレスポンスモデル"""
    id: int
    name: str
    description: Optional[str] = None
    price: float
    created_at: str

    class Config:
        from_attributes = True
```

### メインアプリケーション

`main.py` を作成：

```python
from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from datetime import datetime
import os
from dotenv import load_dotenv

from models import ItemCreate, ItemUpdate, Item

# .envファイルを読み込む
load_dotenv()

# 環境変数から設定を取得
APP_NAME = os.getenv("APP_NAME", "Items API")
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "http://localhost:5173").split(",")
DEBUG = os.getenv("DEBUG", "false").lower() == "true"

app = FastAPI(
    title=APP_NAME,
    description="フルスタックアプリのバックエンドAPI",
    version="1.0.0",
    debug=DEBUG
)

# ======================
# CORS設定（重要！）
# ======================
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,  # フロントエンドのオリジンを許可
    allow_credentials=True,       # Cookieの送受信を許可
    allow_methods=["*"],          # すべてのHTTPメソッドを許可
    allow_headers=["*"],          # すべてのヘッダーを許可
)

# インメモリのデータストア
items_db: dict[int, dict] = {}
item_id_counter = 1

# サンプルデータを追加
def init_sample_data():
    global item_id_counter
    sample_items = [
        {"name": "ノートパソコン", "description": "高性能なラップトップPC", "price": 120000},
        {"name": "ワイヤレスマウス", "description": "Bluetooth対応", "price": 3500},
        {"name": "USBハブ", "description": "4ポート USB 3.0", "price": 2000},
    ]
    for item in sample_items:
        now = datetime.now().isoformat()
        items_db[item_id_counter] = {
            "id": item_id_counter,
            **item,
            "created_at": now
        }
        item_id_counter += 1

init_sample_data()


# ======================
# APIエンドポイント
# ======================

@app.get("/")
async def root():
    """ヘルスチェック用エンドポイント"""
    return {"message": "API is running", "app_name": APP_NAME}


@app.get("/api/items", response_model=List[Item])
async def list_items():
    """アイテム一覧を取得"""
    return [Item(**item) for item in items_db.values()]


@app.get("/api/items/{item_id}", response_model=Item)
async def get_item(item_id: int):
    """指定IDのアイテムを取得"""
    if item_id not in items_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found"
        )
    return Item(**items_db[item_id])


@app.post("/api/items", response_model=Item, status_code=status.HTTP_201_CREATED)
async def create_item(item: ItemCreate):
    """新しいアイテムを作成"""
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


@app.put("/api/items/{item_id}", response_model=Item)
async def update_item(item_id: int, item: ItemUpdate):
    """指定IDのアイテムを更新"""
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


@app.delete("/api/items/{item_id}")
async def delete_item(item_id: int):
    """指定IDのアイテムを削除"""
    if item_id not in items_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found"
        )

    del items_db[item_id]
    return {"message": "Item deleted successfully"}
```

### コードの解説

#### CORS設定

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,  # 許可するオリジン（フロントエンドのURL）
    allow_credentials=True,       # Cookie/認証情報の送受信を許可
    allow_methods=["*"],          # GET, POST, PUT, DELETE等すべて許可
    allow_headers=["*"],          # すべてのヘッダーを許可
)
```

**CORSとは？**

- Cross-Origin Resource Sharing（オリジン間リソース共有）
- ブラウザのセキュリティ機能
- 異なるオリジン間のリクエストを制限
- フロントエンド（localhost:5173）からバックエンド（localhost:8000）へのアクセスに必要

#### 環境変数の使用

```python
from dotenv import load_dotenv
import os

load_dotenv()  # .envファイルを読み込む
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "http://localhost:5173").split(",")
```

**ポイント:**
- `.env`ファイルで設定を管理
- 本番環境と開発環境で異なる値を使用可能
- 秘密情報（APIキー等）をコードに直接書かない

### バックエンドの起動

```bash
cd backend
uvicorn main:app --reload --port 8000
```

http://localhost:8000/docs でSwagger UIを確認できます。

## 3. フロントエンドの準備

### Reactプロジェクトの作成

```bash
cd fullstack-app
npm create vite@latest frontend -- --template react
cd frontend
npm install
```

### 環境変数ファイルの作成

`.env` ファイルを作成：

```env
VITE_API_URL=http://localhost:8000/api
```

**注意:** Viteでは環境変数の接頭辞に `VITE_` が必要です。

### APIクライアントの作成

`src/api/itemsApi.js` を作成：

```javascript
// API基底URL
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api';

/**
 * APIリクエストのラッパー関数
 * @param {string} endpoint - APIエンドポイント
 * @param {object} options - fetchオプション
 * @returns {Promise<any>} - レスポンスデータ
 */
async function fetchApi(endpoint, options = {}) {
  const url = `${API_URL}${endpoint}`;

  const defaultHeaders = {
    'Content-Type': 'application/json',
  };

  const response = await fetch(url, {
    ...options,
    headers: {
      ...defaultHeaders,
      ...options.headers,
    },
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({}));
    throw new Error(error.detail || `HTTP error! status: ${response.status}`);
  }

  // DELETEリクエストの場合、ボディがない可能性がある
  const text = await response.text();
  return text ? JSON.parse(text) : null;
}

/**
 * アイテム一覧を取得
 * @returns {Promise<Array>} - アイテムの配列
 */
export async function getItems() {
  return fetchApi('/items');
}

/**
 * 指定IDのアイテムを取得
 * @param {number} id - アイテムID
 * @returns {Promise<object>} - アイテムオブジェクト
 */
export async function getItem(id) {
  return fetchApi(`/items/${id}`);
}

/**
 * 新しいアイテムを作成
 * @param {object} item - 作成するアイテムデータ
 * @returns {Promise<object>} - 作成されたアイテム
 */
export async function createItem(item) {
  return fetchApi('/items', {
    method: 'POST',
    body: JSON.stringify(item),
  });
}

/**
 * アイテムを更新
 * @param {number} id - アイテムID
 * @param {object} item - 更新データ
 * @returns {Promise<object>} - 更新されたアイテム
 */
export async function updateItem(id, item) {
  return fetchApi(`/items/${id}`, {
    method: 'PUT',
    body: JSON.stringify(item),
  });
}

/**
 * アイテムを削除
 * @param {number} id - アイテムID
 * @returns {Promise<object>} - 削除結果
 */
export async function deleteItem(id) {
  return fetchApi(`/items/${id}`, {
    method: 'DELETE',
  });
}
```

### アイテム一覧コンポーネント

`src/components/ItemList.jsx` を作成：

```jsx
import { useState, useEffect } from 'react';
import { getItems, deleteItem } from '../api/itemsApi';

function ItemList({ onEdit, refreshKey }) {
  const [items, setItems] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  // アイテム一覧を取得
  useEffect(() => {
    const fetchItems = async () => {
      try {
        setLoading(true);
        const data = await getItems();
        setItems(data);
        setError(null);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchItems();
  }, [refreshKey]);  // refreshKeyが変わると再取得

  // アイテムを削除
  const handleDelete = async (id) => {
    if (!window.confirm('このアイテムを削除しますか？')) {
      return;
    }

    try {
      await deleteItem(id);
      setItems(items.filter(item => item.id !== id));
    } catch (err) {
      alert(`削除に失敗しました: ${err.message}`);
    }
  };

  if (loading) {
    return <div className="loading">読み込み中...</div>;
  }

  if (error) {
    return <div className="error">エラー: {error}</div>;
  }

  if (items.length === 0) {
    return <div className="empty">アイテムがありません</div>;
  }

  return (
    <div className="item-list">
      <h2>アイテム一覧</h2>
      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>名前</th>
            <th>説明</th>
            <th>価格</th>
            <th>操作</th>
          </tr>
        </thead>
        <tbody>
          {items.map(item => (
            <tr key={item.id}>
              <td>{item.id}</td>
              <td>{item.name}</td>
              <td>{item.description || '-'}</td>
              <td>¥{item.price.toLocaleString()}</td>
              <td>
                <button onClick={() => onEdit(item)}>編集</button>
                <button onClick={() => handleDelete(item.id)} className="delete">
                  削除
                </button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default ItemList;
```

### アイテムフォームコンポーネント

`src/components/ItemForm.jsx` を作成：

```jsx
import { useState, useEffect } from 'react';
import { createItem, updateItem } from '../api/itemsApi';

function ItemForm({ editItem, onSuccess, onCancel }) {
  const [formData, setFormData] = useState({
    name: '',
    description: '',
    price: ''
  });
  const [errors, setErrors] = useState({});
  const [isSubmitting, setIsSubmitting] = useState(false);

  // 編集モードの場合、フォームに値をセット
  useEffect(() => {
    if (editItem) {
      setFormData({
        name: editItem.name,
        description: editItem.description || '',
        price: editItem.price.toString()
      });
    } else {
      setFormData({ name: '', description: '', price: '' });
    }
    setErrors({});
  }, [editItem]);

  // バリデーション
  const validate = () => {
    const newErrors = {};

    if (!formData.name.trim()) {
      newErrors.name = '名前は必須です';
    } else if (formData.name.length > 100) {
      newErrors.name = '名前は100文字以内で入力してください';
    }

    if (formData.description && formData.description.length > 500) {
      newErrors.description = '説明は500文字以内で入力してください';
    }

    if (!formData.price) {
      newErrors.price = '価格は必須です';
    } else if (isNaN(parseFloat(formData.price)) || parseFloat(formData.price) <= 0) {
      newErrors.price = '価格は0より大きい数値を入力してください';
    }

    return newErrors;
  };

  // 入力変更ハンドラー
  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData({ ...formData, [name]: value });

    // 入力時にエラーをクリア
    if (errors[name]) {
      setErrors({ ...errors, [name]: '' });
    }
  };

  // 送信ハンドラー
  const handleSubmit = async (e) => {
    e.preventDefault();

    const validationErrors = validate();
    if (Object.keys(validationErrors).length > 0) {
      setErrors(validationErrors);
      return;
    }

    setIsSubmitting(true);

    try {
      const itemData = {
        name: formData.name.trim(),
        description: formData.description.trim() || null,
        price: parseFloat(formData.price)
      };

      if (editItem) {
        await updateItem(editItem.id, itemData);
      } else {
        await createItem(itemData);
      }

      onSuccess();
      setFormData({ name: '', description: '', price: '' });
    } catch (err) {
      alert(`保存に失敗しました: ${err.message}`);
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="item-form">
      <h2>{editItem ? 'アイテムを編集' : '新しいアイテムを追加'}</h2>

      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label htmlFor="name">名前 *</label>
          <input
            type="text"
            id="name"
            name="name"
            value={formData.name}
            onChange={handleChange}
            disabled={isSubmitting}
          />
          {errors.name && <span className="error">{errors.name}</span>}
        </div>

        <div className="form-group">
          <label htmlFor="description">説明</label>
          <textarea
            id="description"
            name="description"
            value={formData.description}
            onChange={handleChange}
            rows={3}
            disabled={isSubmitting}
          />
          {errors.description && <span className="error">{errors.description}</span>}
        </div>

        <div className="form-group">
          <label htmlFor="price">価格 *</label>
          <input
            type="number"
            id="price"
            name="price"
            value={formData.price}
            onChange={handleChange}
            step="0.01"
            min="0"
            disabled={isSubmitting}
          />
          {errors.price && <span className="error">{errors.price}</span>}
        </div>

        <div className="form-actions">
          <button type="submit" disabled={isSubmitting}>
            {isSubmitting ? '保存中...' : (editItem ? '更新' : '作成')}
          </button>
          {editItem && (
            <button type="button" onClick={onCancel} disabled={isSubmitting}>
              キャンセル
            </button>
          )}
        </div>
      </form>
    </div>
  );
}

export default ItemForm;
```

### メインアプリケーション

`src/App.jsx` を更新：

```jsx
import { useState } from 'react';
import ItemList from './components/ItemList';
import ItemForm from './components/ItemForm';
import './App.css';

function App() {
  const [editItem, setEditItem] = useState(null);
  const [refreshKey, setRefreshKey] = useState(0);

  // 編集開始
  const handleEdit = (item) => {
    setEditItem(item);
  };

  // 保存成功時
  const handleSuccess = () => {
    setEditItem(null);
    setRefreshKey(prev => prev + 1);  // 一覧を再取得
  };

  // 編集キャンセル
  const handleCancel = () => {
    setEditItem(null);
  };

  return (
    <div className="app">
      <header>
        <h1>アイテム管理アプリ</h1>
        <p>FastAPI + React フルスタックデモ</p>
      </header>

      <main>
        <ItemForm
          editItem={editItem}
          onSuccess={handleSuccess}
          onCancel={handleCancel}
        />
        <ItemList
          onEdit={handleEdit}
          refreshKey={refreshKey}
        />
      </main>
    </div>
  );
}

export default App;
```

### スタイルシート

`src/App.css` を更新：

```css
* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  background-color: #f5f5f5;
  color: #333;
  line-height: 1.6;
}

.app {
  max-width: 1000px;
  margin: 0 auto;
  padding: 20px;
}

header {
  text-align: center;
  margin-bottom: 30px;
  padding: 20px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border-radius: 8px;
}

header h1 {
  margin-bottom: 10px;
}

main {
  display: grid;
  grid-template-columns: 1fr 2fr;
  gap: 20px;
}

@media (max-width: 768px) {
  main {
    grid-template-columns: 1fr;
  }
}

/* フォームスタイル */
.item-form {
  background: white;
  padding: 20px;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}

.item-form h2 {
  margin-bottom: 20px;
  padding-bottom: 10px;
  border-bottom: 2px solid #667eea;
}

.form-group {
  margin-bottom: 15px;
}

.form-group label {
  display: block;
  margin-bottom: 5px;
  font-weight: 600;
}

.form-group input,
.form-group textarea {
  width: 100%;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 14px;
}

.form-group input:focus,
.form-group textarea:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 2px rgba(102, 126, 234, 0.2);
}

.form-group .error {
  display: block;
  color: #e74c3c;
  font-size: 12px;
  margin-top: 5px;
}

.form-actions {
  display: flex;
  gap: 10px;
  margin-top: 20px;
}

.form-actions button {
  flex: 1;
  padding: 12px;
  border: none;
  border-radius: 4px;
  font-size: 14px;
  cursor: pointer;
  transition: background-color 0.2s;
}

.form-actions button[type="submit"] {
  background-color: #667eea;
  color: white;
}

.form-actions button[type="submit"]:hover {
  background-color: #5a6fd6;
}

.form-actions button[type="button"] {
  background-color: #95a5a6;
  color: white;
}

.form-actions button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

/* リストスタイル */
.item-list {
  background: white;
  padding: 20px;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}

.item-list h2 {
  margin-bottom: 20px;
  padding-bottom: 10px;
  border-bottom: 2px solid #667eea;
}

.item-list table {
  width: 100%;
  border-collapse: collapse;
}

.item-list th,
.item-list td {
  padding: 12px;
  text-align: left;
  border-bottom: 1px solid #eee;
}

.item-list th {
  background-color: #f8f9fa;
  font-weight: 600;
}

.item-list tr:hover {
  background-color: #f8f9fa;
}

.item-list button {
  padding: 6px 12px;
  margin-right: 5px;
  border: none;
  border-radius: 4px;
  font-size: 12px;
  cursor: pointer;
  transition: background-color 0.2s;
}

.item-list button:not(.delete) {
  background-color: #3498db;
  color: white;
}

.item-list button:not(.delete):hover {
  background-color: #2980b9;
}

.item-list button.delete {
  background-color: #e74c3c;
  color: white;
}

.item-list button.delete:hover {
  background-color: #c0392b;
}

/* 状態表示 */
.loading,
.error,
.empty {
  text-align: center;
  padding: 40px;
  color: #7f8c8d;
}

.error {
  color: #e74c3c;
}
```

## 4. アプリケーションの起動

### 1. バックエンドを起動

```bash
cd fullstack-app/backend
uvicorn main:app --reload --port 8000
```

### 2. フロントエンドを起動

新しいターミナルで：

```bash
cd fullstack-app/frontend
npm run dev
```

### 3. 動作確認

1. http://localhost:5173 にアクセス
2. アイテム一覧が表示されることを確認
3. 新しいアイテムを追加してみる
4. アイテムを編集・削除してみる

## 5. よくあるエラーと対処法

### エラー1: CORSエラー

**症状:** ブラウザコンソールに以下のようなエラーが表示される

```
Access to fetch at 'http://localhost:8000/api/items' from origin 'http://localhost:5173'
has been blocked by CORS policy
```

**対処法:**
- バックエンドのCORS設定を確認
- `allow_origins`にフロントエンドのURLが含まれているか確認
- バックエンドを再起動

```python
# 開発環境では広めに許可することも可能（本番では厳密に）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # すべてのオリジンを許可（開発時のみ）
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### エラー2: Network Error / 接続拒否

**症状:** `TypeError: Failed to fetch` または `net::ERR_CONNECTION_REFUSED`

**対処法:**
- バックエンドサーバーが起動しているか確認
- ポート番号が正しいか確認
- 環境変数 `VITE_API_URL` が正しく設定されているか確認

### エラー3: 422 Unprocessable Entity

**症状:** POSTリクエスト時に422エラー

**対処法:**
- リクエストボディの形式を確認
- Content-Typeが`application/json`か確認
- 必須フィールドが含まれているか確認

### エラー4: 環境変数が読み込まれない

**症状:** `import.meta.env.VITE_API_URL` が `undefined`

**対処法:**
- 変数名が `VITE_` で始まっているか確認
- `.env`ファイルがfrontendディレクトリのルートにあるか確認
- 開発サーバーを再起動

## 6. ベストプラクティス

### 環境変数の管理

```env
# .env.development（開発環境）
VITE_API_URL=http://localhost:8000/api

# .env.production（本番環境）
VITE_API_URL=https://api.example.com/api
```

### APIエラーハンドリング

```javascript
// より詳細なエラーハンドリング
async function fetchApi(endpoint, options = {}) {
  try {
    const response = await fetch(`${API_URL}${endpoint}`, options);

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));

      // エラータイプに応じた処理
      switch (response.status) {
        case 400:
          throw new Error(errorData.detail || 'リクエストが不正です');
        case 401:
          throw new Error('認証が必要です');
        case 404:
          throw new Error('リソースが見つかりません');
        case 500:
          throw new Error('サーバーエラーが発生しました');
        default:
          throw new Error(errorData.detail || 'エラーが発生しました');
      }
    }

    return response.json();
  } catch (error) {
    if (error.name === 'TypeError') {
      throw new Error('サーバーに接続できません');
    }
    throw error;
  }
}
```

## 7. まとめ

このチュートリアルで学んだこと：

| トピック | 内容 |
|----------|------|
| CORS設定 | フロントエンドからのリクエストを許可する設定 |
| 環境変数 | 開発/本番で異なる設定を管理 |
| APIクライアント | フロントエンドからバックエンドを呼び出す共通処理 |
| コンポーネント設計 | リスト・フォームの分離と状態管理 |

## 次のステップ

フルスタックアプリの基本ができたら、認証機能を追加してみましょう：
- [認証機能実装チュートリアル](02_authentication.md)

## 参考リソース

- [FastAPI CORS](https://fastapi.tiangolo.com/ja/tutorial/cors/)
- [Vite 環境変数](https://vitejs.dev/guide/env-and-mode.html)
- [React Hooks](https://ja.react.dev/reference/react/hooks)
