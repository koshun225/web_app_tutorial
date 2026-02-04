# Canvas機能付きフルスタックアプリチュートリアル

## 学習目標

- React CanvasコンポーネントをNext.jsに統合できる
- Canvas画像をバックエンドにアップロードできる
- 画像一覧表示機能を実装できる
- ファイルアップロードの基本を理解する

## 前提知識

- [Canvas APIチュートリアル](../05_canvas/01_canvas_basics.md)を完了していること
- [FastAPI + Reactフルスタックアプリチュートリアル](01_fastapi_react.md)を完了していること

## 1. 完成イメージ

このチュートリアルで作成するアプリケーションの機能：

1. **Canvas描画機能**: ブラウザ上でフリーハンド描画
2. **画像保存機能**: 描画した画像をサーバーに保存
3. **画像一覧表示**: 保存した画像のギャラリー表示
4. **画像ダウンロード**: 画像のローカル保存

```
[ブラウザ]                    [サーバー]                [ファイルシステム]
Canvas描画 → Base64変換 → POST /api/images → 画像ファイル保存
                                  ↓
画像一覧 ← GET /api/images ← 画像メタデータ
```

## 2. バックエンド実装

### ファイル構成

```
backend/
├── main.py
├── models.py
├── auth.py
├── .env
└── uploads/        # 画像保存ディレクトリ
    └── images/
```

### 画像モデルの追加

`models.py` に追加：

```python
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

# 既存のモデル...

class ImageCreate(BaseModel):
    """画像作成時のリクエストモデル"""
    filename: str
    image_data: str  # Base64エンコードされた画像データ
    title: Optional[str] = None


class Image(BaseModel):
    """画像のレスポンスモデル"""
    id: int
    filename: str
    title: Optional[str] = None
    url: str
    created_at: str
    created_by: int


class ImageList(BaseModel):
    """画像一覧のレスポンスモデル"""
    images: list[Image]
    total: int
```

### 画像エンドポイントの追加

`main.py` に追加：

```python
import base64
import os
import uuid
from pathlib import Path
from fastapi import FastAPI, HTTPException, status, Depends, UploadFile, File
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from datetime import datetime

from models import ImageCreate, Image, ImageList
from auth import User, get_current_active_user

# ======================
# 設定
# ======================
UPLOAD_DIR = Path("uploads/images")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

# 静的ファイルの配信設定
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

# インメモリの画像データストア
images_db: dict[int, dict] = {}
image_id_counter = 1


# ======================
# 画像エンドポイント
# ======================

@app.get("/api/images", response_model=ImageList)
async def list_images(current_user: User = Depends(get_current_active_user)):
    """
    画像一覧を取得

    - 認証ユーザーの画像のみを返す
    """
    user_images = [
        img for img in images_db.values()
        if img["created_by"] == current_user.id
    ]

    return ImageList(
        images=[Image(**img) for img in user_images],
        total=len(user_images)
    )


@app.get("/api/images/{image_id}", response_model=Image)
async def get_image(
    image_id: int,
    current_user: User = Depends(get_current_active_user)
):
    """指定IDの画像を取得"""
    if image_id not in images_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Image not found"
        )

    image = images_db[image_id]
    if image["created_by"] != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this image"
        )

    return Image(**image)


@app.post("/api/images", response_model=Image, status_code=status.HTTP_201_CREATED)
async def create_image(
    image_data: ImageCreate,
    current_user: User = Depends(get_current_active_user)
):
    """
    Canvas画像を保存

    - Base64エンコードされた画像データを受け取る
    - ファイルとして保存し、メタデータを返す
    """
    global image_id_counter

    try:
        # Base64データをデコード
        # "data:image/png;base64,..." の形式からデータ部分を抽出
        if "," in image_data.image_data:
            header, data = image_data.image_data.split(",", 1)
        else:
            data = image_data.image_data

        image_bytes = base64.b64decode(data)

        # ファイル名を生成（UUIDでユニークに）
        file_extension = ".png"
        unique_filename = f"{uuid.uuid4()}{file_extension}"
        file_path = UPLOAD_DIR / unique_filename

        # ファイルを保存
        with open(file_path, "wb") as f:
            f.write(image_bytes)

        # メタデータを保存
        now = datetime.now().isoformat()
        new_image = {
            "id": image_id_counter,
            "filename": unique_filename,
            "title": image_data.title or f"Drawing {image_id_counter}",
            "url": f"/uploads/images/{unique_filename}",
            "created_at": now,
            "created_by": current_user.id
        }
        images_db[image_id_counter] = new_image
        image_id_counter += 1

        return Image(**new_image)

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to process image: {str(e)}"
        )


@app.delete("/api/images/{image_id}")
async def delete_image(
    image_id: int,
    current_user: User = Depends(get_current_active_user)
):
    """画像を削除"""
    if image_id not in images_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Image not found"
        )

    image = images_db[image_id]
    if image["created_by"] != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this image"
        )

    # ファイルを削除
    file_path = UPLOAD_DIR / image["filename"]
    if file_path.exists():
        file_path.unlink()

    # メタデータを削除
    del images_db[image_id]

    return {"message": "Image deleted successfully"}


@app.post("/api/images/upload")
async def upload_image(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_active_user)
):
    """
    ファイルアップロードで画像を保存

    - マルチパートフォームデータで画像を受け取る
    - 対応形式: PNG, JPEG, GIF
    """
    global image_id_counter

    # ファイル形式のチェック
    allowed_types = ["image/png", "image/jpeg", "image/gif"]
    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File type not allowed. Allowed types: {', '.join(allowed_types)}"
        )

    # ファイルサイズのチェック（5MB制限）
    MAX_SIZE = 5 * 1024 * 1024
    contents = await file.read()
    if len(contents) > MAX_SIZE:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="File too large. Maximum size is 5MB"
        )

    # ファイル名を生成
    extension = Path(file.filename).suffix or ".png"
    unique_filename = f"{uuid.uuid4()}{extension}"
    file_path = UPLOAD_DIR / unique_filename

    # ファイルを保存
    with open(file_path, "wb") as f:
        f.write(contents)

    # メタデータを保存
    now = datetime.now().isoformat()
    new_image = {
        "id": image_id_counter,
        "filename": unique_filename,
        "title": file.filename,
        "url": f"/uploads/images/{unique_filename}",
        "created_at": now,
        "created_by": current_user.id
    }
    images_db[image_id_counter] = new_image
    image_id_counter += 1

    return Image(**new_image)
```

### コードの解説

#### Base64画像のデコード

```python
# Canvas.toDataURL()の出力形式
# "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAA..."

if "," in image_data.image_data:
    header, data = image_data.image_data.split(",", 1)
else:
    data = image_data.image_data

image_bytes = base64.b64decode(data)
```

#### 静的ファイルの配信

```python
from fastapi.staticfiles import StaticFiles

# /uploads パスで uploads ディレクトリを配信
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

# これにより http://localhost:8000/uploads/images/xxx.png でアクセス可能
```

#### ファイルアップロード

```python
from fastapi import UploadFile, File

@app.post("/api/images/upload")
async def upload_image(
    file: UploadFile = File(...),  # マルチパートフォームデータ
    current_user: User = Depends(get_current_active_user)
):
    contents = await file.read()  # ファイル内容を読み込み
    # ...
```

## 3. フロントエンド実装

### Canvasコンポーネント

`src/components/DrawingCanvas.jsx` を作成：

```jsx
import { useRef, useState, useEffect } from 'react';

function DrawingCanvas({ onSave }) {
  const canvasRef = useRef(null);
  const [isDrawing, setIsDrawing] = useState(false);
  const [color, setColor] = useState('#000000');
  const [lineWidth, setLineWidth] = useState(3);
  const [tool, setTool] = useState('pen'); // 'pen' or 'eraser'

  // Canvasの初期化
  useEffect(() => {
    const canvas = canvasRef.current;
    const ctx = canvas.getContext('2d');

    // 背景を白で塗りつぶす
    ctx.fillStyle = '#ffffff';
    ctx.fillRect(0, 0, canvas.width, canvas.height);
  }, []);

  // マウス座標を取得
  const getCoordinates = (e) => {
    const canvas = canvasRef.current;
    const rect = canvas.getBoundingClientRect();
    const scaleX = canvas.width / rect.width;
    const scaleY = canvas.height / rect.height;

    return {
      x: (e.clientX - rect.left) * scaleX,
      y: (e.clientY - rect.top) * scaleY
    };
  };

  // 描画開始
  const startDrawing = (e) => {
    const { x, y } = getCoordinates(e);
    const ctx = canvasRef.current.getContext('2d');

    ctx.beginPath();
    ctx.moveTo(x, y);
    setIsDrawing(true);
  };

  // 描画中
  const draw = (e) => {
    if (!isDrawing) return;

    const { x, y } = getCoordinates(e);
    const ctx = canvasRef.current.getContext('2d');

    ctx.lineTo(x, y);
    ctx.strokeStyle = tool === 'eraser' ? '#ffffff' : color;
    ctx.lineWidth = tool === 'eraser' ? lineWidth * 3 : lineWidth;
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';
    ctx.stroke();
  };

  // 描画終了
  const stopDrawing = () => {
    setIsDrawing(false);
  };

  // Canvasをクリア
  const clearCanvas = () => {
    const canvas = canvasRef.current;
    const ctx = canvas.getContext('2d');
    ctx.fillStyle = '#ffffff';
    ctx.fillRect(0, 0, canvas.width, canvas.height);
  };

  // 画像として保存
  const handleSave = () => {
    const canvas = canvasRef.current;
    const imageData = canvas.toDataURL('image/png');
    onSave?.(imageData);
  };

  // 画像としてダウンロード
  const handleDownload = () => {
    const canvas = canvasRef.current;
    const link = document.createElement('a');
    link.download = `drawing-${Date.now()}.png`;
    link.href = canvas.toDataURL('image/png');
    link.click();
  };

  return (
    <div className="drawing-canvas">
      <div className="canvas-toolbar">
        <div className="tool-group">
          <label>ツール:</label>
          <button
            className={tool === 'pen' ? 'active' : ''}
            onClick={() => setTool('pen')}
          >
            ペン
          </button>
          <button
            className={tool === 'eraser' ? 'active' : ''}
            onClick={() => setTool('eraser')}
          >
            消しゴム
          </button>
        </div>

        <div className="tool-group">
          <label htmlFor="color">色:</label>
          <input
            type="color"
            id="color"
            value={color}
            onChange={(e) => setColor(e.target.value)}
          />
        </div>

        <div className="tool-group">
          <label htmlFor="lineWidth">太さ: {lineWidth}px</label>
          <input
            type="range"
            id="lineWidth"
            min="1"
            max="20"
            value={lineWidth}
            onChange={(e) => setLineWidth(parseInt(e.target.value))}
          />
        </div>

        <div className="tool-group actions">
          <button onClick={clearCanvas} className="clear">
            クリア
          </button>
          <button onClick={handleDownload} className="download">
            ダウンロード
          </button>
          <button onClick={handleSave} className="save">
            サーバーに保存
          </button>
        </div>
      </div>

      <div className="canvas-container">
        <canvas
          ref={canvasRef}
          width={800}
          height={600}
          onMouseDown={startDrawing}
          onMouseMove={draw}
          onMouseUp={stopDrawing}
          onMouseLeave={stopDrawing}
        />
      </div>
    </div>
  );
}

export default DrawingCanvas;
```

### 画像API

`src/api/imagesApi.js` を作成：

```javascript
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

function getToken() {
  return localStorage.getItem('token');
}

async function fetchApi(endpoint, options = {}) {
  const token = getToken();

  const headers = {
    ...options.headers,
  };

  if (token) {
    headers['Authorization'] = `Bearer ${token}`;
  }

  // Content-Typeがformの場合は設定しない（ブラウザが自動設定）
  if (!options.isFormData) {
    headers['Content-Type'] = 'application/json';
  }

  const response = await fetch(`${API_URL}${endpoint}`, {
    ...options,
    headers,
  });

  if (!response.ok) {
    if (response.status === 401) {
      localStorage.removeItem('token');
      window.location.href = '/';
    }
    const error = await response.json().catch(() => ({}));
    throw new Error(error.detail || `HTTP error! status: ${response.status}`);
  }

  return response.json();
}

/**
 * 画像一覧を取得
 */
export async function getImages() {
  return fetchApi('/api/images');
}

/**
 * Canvas画像をBase64で保存
 */
export async function saveCanvasImage(imageData, title = null) {
  return fetchApi('/api/images', {
    method: 'POST',
    body: JSON.stringify({
      filename: `drawing-${Date.now()}.png`,
      image_data: imageData,
      title: title
    }),
  });
}

/**
 * ファイルをアップロード
 */
export async function uploadImage(file) {
  const formData = new FormData();
  formData.append('file', file);

  return fetchApi('/api/images/upload', {
    method: 'POST',
    body: formData,
    isFormData: true,  // Content-Typeを設定しないフラグ
  });
}

/**
 * 画像を削除
 */
export async function deleteImage(imageId) {
  return fetchApi(`/api/images/${imageId}`, {
    method: 'DELETE',
  });
}
```

### 画像ギャラリーコンポーネント

`src/components/ImageGallery.jsx` を作成：

```jsx
import { useState, useEffect } from 'react';
import { getImages, deleteImage } from '../api/imagesApi';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

function ImageGallery({ refreshKey }) {
  const [images, setImages] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [selectedImage, setSelectedImage] = useState(null);

  // 画像一覧を取得
  useEffect(() => {
    const fetchImages = async () => {
      try {
        setLoading(true);
        const data = await getImages();
        setImages(data.images || []);
        setError(null);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchImages();
  }, [refreshKey]);

  // 画像を削除
  const handleDelete = async (imageId) => {
    if (!window.confirm('この画像を削除しますか？')) {
      return;
    }

    try {
      await deleteImage(imageId);
      setImages(images.filter(img => img.id !== imageId));
      if (selectedImage?.id === imageId) {
        setSelectedImage(null);
      }
    } catch (err) {
      alert(`削除に失敗しました: ${err.message}`);
    }
  };

  // 画像をダウンロード
  const handleDownload = (image) => {
    const link = document.createElement('a');
    link.href = `${API_URL}${image.url}`;
    link.download = image.title || image.filename;
    link.target = '_blank';
    link.click();
  };

  if (loading) {
    return <div className="loading">読み込み中...</div>;
  }

  if (error) {
    return <div className="error">エラー: {error}</div>;
  }

  if (images.length === 0) {
    return (
      <div className="gallery-empty">
        <p>保存された画像がありません</p>
        <p>Canvasで描画して保存してみましょう！</p>
      </div>
    );
  }

  return (
    <div className="image-gallery">
      <h2>保存した画像 ({images.length})</h2>

      <div className="gallery-grid">
        {images.map(image => (
          <div key={image.id} className="gallery-item">
            <img
              src={`${API_URL}${image.url}`}
              alt={image.title}
              onClick={() => setSelectedImage(image)}
            />
            <div className="gallery-item-info">
              <span className="title">{image.title}</span>
              <span className="date">
                {new Date(image.created_at).toLocaleDateString()}
              </span>
            </div>
            <div className="gallery-item-actions">
              <button onClick={() => handleDownload(image)}>
                ダウンロード
              </button>
              <button onClick={() => handleDelete(image.id)} className="delete">
                削除
              </button>
            </div>
          </div>
        ))}
      </div>

      {/* モーダルで画像を拡大表示 */}
      {selectedImage && (
        <div className="image-modal" onClick={() => setSelectedImage(null)}>
          <div className="modal-content" onClick={e => e.stopPropagation()}>
            <button className="close" onClick={() => setSelectedImage(null)}>
              ×
            </button>
            <img
              src={`${API_URL}${selectedImage.url}`}
              alt={selectedImage.title}
            />
            <div className="modal-info">
              <h3>{selectedImage.title}</h3>
              <p>作成日: {new Date(selectedImage.created_at).toLocaleString()}</p>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default ImageGallery;
```

### Canvasページ

`src/pages/CanvasPage.jsx` を作成：

```jsx
import { useState } from 'react';
import DrawingCanvas from '../components/DrawingCanvas';
import ImageGallery from '../components/ImageGallery';
import { saveCanvasImage } from '../api/imagesApi';

function CanvasPage() {
  const [refreshKey, setRefreshKey] = useState(0);
  const [saving, setSaving] = useState(false);

  const handleSave = async (imageData) => {
    const title = window.prompt('画像のタイトルを入力してください:', `Drawing ${Date.now()}`);

    if (title === null) {
      return; // キャンセルされた
    }

    setSaving(true);

    try {
      await saveCanvasImage(imageData, title);
      alert('画像を保存しました！');
      setRefreshKey(prev => prev + 1); // ギャラリーを更新
    } catch (err) {
      alert(`保存に失敗しました: ${err.message}`);
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="canvas-page">
      <h1>Canvas描画アプリ</h1>

      <div className="canvas-section">
        <DrawingCanvas onSave={handleSave} />
        {saving && <div className="saving-overlay">保存中...</div>}
      </div>

      <div className="gallery-section">
        <ImageGallery refreshKey={refreshKey} />
      </div>
    </div>
  );
}

export default CanvasPage;
```

### スタイルの追加

`src/App.css` に追加：

```css
/* Canvasページ */
.canvas-page {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
}

.canvas-page h1 {
  text-align: center;
  margin-bottom: 30px;
  color: #333;
}

/* Canvas */
.drawing-canvas {
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
  padding: 20px;
  margin-bottom: 30px;
}

.canvas-toolbar {
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
  margin-bottom: 15px;
  padding-bottom: 15px;
  border-bottom: 1px solid #eee;
}

.tool-group {
  display: flex;
  align-items: center;
  gap: 8px;
}

.tool-group label {
  font-weight: 600;
  color: #555;
}

.tool-group button {
  padding: 8px 16px;
  border: 1px solid #ddd;
  border-radius: 4px;
  background: #f8f9fa;
  cursor: pointer;
  transition: all 0.2s;
}

.tool-group button:hover {
  background: #e9ecef;
}

.tool-group button.active {
  background: #667eea;
  color: white;
  border-color: #667eea;
}

.tool-group input[type="color"] {
  width: 40px;
  height: 32px;
  border: 1px solid #ddd;
  border-radius: 4px;
  cursor: pointer;
}

.tool-group input[type="range"] {
  width: 100px;
}

.tool-group.actions {
  margin-left: auto;
}

.tool-group.actions button.clear {
  background: #f8d7da;
  color: #721c24;
  border-color: #f5c6cb;
}

.tool-group.actions button.download {
  background: #d4edda;
  color: #155724;
  border-color: #c3e6cb;
}

.tool-group.actions button.save {
  background: #667eea;
  color: white;
  border-color: #667eea;
}

.canvas-container {
  display: flex;
  justify-content: center;
  background: #f8f9fa;
  padding: 20px;
  border-radius: 4px;
}

.canvas-container canvas {
  border: 1px solid #ddd;
  border-radius: 4px;
  cursor: crosshair;
  max-width: 100%;
  height: auto;
}

.saving-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-size: 24px;
  z-index: 100;
}

/* ギャラリー */
.image-gallery {
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
  padding: 20px;
}

.image-gallery h2 {
  margin-bottom: 20px;
  padding-bottom: 10px;
  border-bottom: 2px solid #667eea;
}

.gallery-empty {
  text-align: center;
  padding: 40px;
  color: #666;
}

.gallery-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 20px;
}

.gallery-item {
  border: 1px solid #eee;
  border-radius: 8px;
  overflow: hidden;
  transition: transform 0.2s, box-shadow 0.2s;
}

.gallery-item:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.gallery-item img {
  width: 100%;
  aspect-ratio: 4/3;
  object-fit: cover;
  cursor: pointer;
}

.gallery-item-info {
  padding: 10px;
  background: #f8f9fa;
}

.gallery-item-info .title {
  display: block;
  font-weight: 600;
  color: #333;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.gallery-item-info .date {
  display: block;
  font-size: 12px;
  color: #666;
  margin-top: 4px;
}

.gallery-item-actions {
  display: flex;
  padding: 10px;
  gap: 8px;
  background: #f8f9fa;
  border-top: 1px solid #eee;
}

.gallery-item-actions button {
  flex: 1;
  padding: 6px 12px;
  border: none;
  border-radius: 4px;
  font-size: 12px;
  cursor: pointer;
}

.gallery-item-actions button:not(.delete) {
  background: #3498db;
  color: white;
}

.gallery-item-actions button.delete {
  background: #e74c3c;
  color: white;
}

/* モーダル */
.image-modal {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.8);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.modal-content {
  position: relative;
  max-width: 90%;
  max-height: 90%;
  background: white;
  border-radius: 8px;
  overflow: hidden;
}

.modal-content img {
  max-width: 100%;
  max-height: 70vh;
  display: block;
}

.modal-content .close {
  position: absolute;
  top: 10px;
  right: 10px;
  width: 36px;
  height: 36px;
  border: none;
  border-radius: 50%;
  background: rgba(0, 0, 0, 0.5);
  color: white;
  font-size: 24px;
  cursor: pointer;
}

.modal-info {
  padding: 15px;
}

.modal-info h3 {
  margin-bottom: 5px;
}

.modal-info p {
  color: #666;
  font-size: 14px;
}
```

### メインアプリケーションの更新

`src/App.jsx` を更新してCanvasページを追加：

```jsx
import { useState } from 'react';
import { AuthProvider, useAuth } from './contexts/AuthContext';
import AuthPage from './pages/AuthPage';
import CanvasPage from './pages/CanvasPage';
import ItemList from './components/ItemList';
import ItemForm from './components/ItemForm';
import './App.css';

function AppContent() {
  const { isAuthenticated, loading, user, logout } = useAuth();
  const [currentPage, setCurrentPage] = useState('items'); // 'items' or 'canvas'
  const [editItem, setEditItem] = useState(null);
  const [refreshKey, setRefreshKey] = useState(0);

  if (loading) {
    return <div className="loading">読み込み中...</div>;
  }

  if (!isAuthenticated) {
    return <AuthPage />;
  }

  return (
    <div className="app">
      <header>
        <div className="header-content">
          <div>
            <h1>フルスタックアプリ</h1>
          </div>
          <nav className="main-nav">
            <button
              className={currentPage === 'items' ? 'active' : ''}
              onClick={() => setCurrentPage('items')}
            >
              アイテム管理
            </button>
            <button
              className={currentPage === 'canvas' ? 'active' : ''}
              onClick={() => setCurrentPage('canvas')}
            >
              Canvas描画
            </button>
          </nav>
          <div className="user-info">
            <span>ようこそ、{user?.username}さん</span>
            <button onClick={logout} className="logout-button">
              ログアウト
            </button>
          </div>
        </div>
      </header>

      <main>
        {currentPage === 'items' ? (
          <div className="items-layout">
            <ItemForm
              editItem={editItem}
              onSuccess={() => {
                setEditItem(null);
                setRefreshKey(prev => prev + 1);
              }}
              onCancel={() => setEditItem(null)}
            />
            <ItemList onEdit={setEditItem} refreshKey={refreshKey} />
          </div>
        ) : (
          <CanvasPage />
        )}
      </main>
    </div>
  );
}

function App() {
  return (
    <AuthProvider>
      <AppContent />
    </AuthProvider>
  );
}

export default App;
```

ナビゲーションのスタイルを追加：

```css
/* ナビゲーション */
.main-nav {
  display: flex;
  gap: 10px;
}

.main-nav button {
  padding: 8px 20px;
  border: none;
  border-radius: 4px;
  background: rgba(255, 255, 255, 0.2);
  color: white;
  cursor: pointer;
  transition: background-color 0.2s;
}

.main-nav button:hover {
  background: rgba(255, 255, 255, 0.3);
}

.main-nav button.active {
  background: rgba(255, 255, 255, 0.4);
  font-weight: 600;
}

.items-layout {
  display: grid;
  grid-template-columns: 1fr 2fr;
  gap: 20px;
}

@media (max-width: 768px) {
  .items-layout {
    grid-template-columns: 1fr;
  }
}
```

## 4. タッチデバイス対応

タッチデバイスでも描画できるようにする：

```jsx
// DrawingCanvas.jsx に追加

// タッチイベントのハンドラー
const handleTouchStart = (e) => {
  e.preventDefault();
  const touch = e.touches[0];
  startDrawing({
    clientX: touch.clientX,
    clientY: touch.clientY
  });
};

const handleTouchMove = (e) => {
  e.preventDefault();
  const touch = e.touches[0];
  draw({
    clientX: touch.clientX,
    clientY: touch.clientY
  });
};

// canvasに追加
<canvas
  ref={canvasRef}
  width={800}
  height={600}
  onMouseDown={startDrawing}
  onMouseMove={draw}
  onMouseUp={stopDrawing}
  onMouseLeave={stopDrawing}
  onTouchStart={handleTouchStart}
  onTouchMove={handleTouchMove}
  onTouchEnd={stopDrawing}
/>
```

## 5. よくあるエラーと対処法

### エラー1: 画像が表示されない（CORS）

**症状:** 画像URLにアクセスできない、またはCORSエラー

**対処法:**
```python
# StaticFilesのCORSは自動で許可されないため、
# 別途ミドルウェアの設定が必要な場合がある

# または、画像URLを直接返すのではなく、
# APIエンドポイント経由で画像を返す
@app.get("/api/images/{image_id}/file")
async def get_image_file(image_id: int):
    image = images_db.get(image_id)
    if not image:
        raise HTTPException(status_code=404)
    return FileResponse(UPLOAD_DIR / image["filename"])
```

### エラー2: Base64デコードエラー

**症状:** `Invalid base64` エラー

**対処法:**
```python
# Data URIスキームの処理を確実に行う
def decode_base64_image(image_data: str) -> bytes:
    # "data:image/png;base64," の部分を除去
    if image_data.startswith("data:"):
        # "data:image/png;base64,..."
        parts = image_data.split(",", 1)
        if len(parts) == 2:
            image_data = parts[1]

    # パディングの修正
    padding = 4 - len(image_data) % 4
    if padding != 4:
        image_data += "=" * padding

    return base64.b64decode(image_data)
```

### エラー3: ファイルサイズ超過

**症状:** 413 Request Entity Too Large

**対処法:**
```python
# FastAPIの設定でサイズ制限を変更
from fastapi import FastAPI

app = FastAPI(
    # ...
)

# uvicornの起動時に設定
# uvicorn main:app --limit-max-request-body-size 10485760  # 10MB
```

## 6. まとめ

このチュートリアルで学んだこと：

| トピック | 内容 |
|----------|------|
| Canvas統合 | ReactコンポーネントでのCanvas描画 |
| Base64画像 | Canvas→Base64変換とサーバー保存 |
| ファイルアップロード | マルチパートフォームデータ処理 |
| 静的ファイル配信 | FastAPIでの画像配信 |
| 画像ギャラリー | 一覧表示とモーダル拡大表示 |

## 次のステップ

フルスタックアプリをDockerで構築してみましょう：
- [Docker統合フルスタックアプリチュートリアル](04_docker_fullstack.md)

## 参考リソース

- [Canvas API - MDN](https://developer.mozilla.org/ja/docs/Web/API/Canvas_API)
- [FastAPI Static Files](https://fastapi.tiangolo.com/tutorial/static-files/)
- [FastAPI File Upload](https://fastapi.tiangolo.com/tutorial/request-files/)
