# 認証機能実装チュートリアル

## 学習目標

- JWTトークンによる認証の仕組みを理解する
- FastAPIで認証エンドポイントを実装できる
- Reactでトークン管理とProtected Routeを実装できる
- セキュリティのベストプラクティスを理解する

## 前提知識

- [FastAPI + Reactフルスタックアプリチュートリアル](01_fastapi_react.md)を完了していること
- HTTPヘッダーの基本（Authorization）

## 1. JWT認証の基礎

### JWTとは？

**JWT（JSON Web Token）** は、クライアントとサーバー間で安全に情報をやり取りするための標準規格（RFC 7519）です。

```
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c
```

### JWTの構造

JWTは3つの部分（`.`で区切られる）で構成されます：

| 部分 | 説明 | 例 |
|------|------|-----|
| Header | アルゴリズムとトークンタイプ | `{"alg": "HS256", "typ": "JWT"}` |
| Payload | ユーザー情報（Claims） | `{"sub": "user@example.com", "exp": 1234567890}` |
| Signature | 改ざん検知用の署名 | 秘密鍵で署名されたハッシュ |

### 認証フロー

```
1. ログイン
   Client → POST /auth/login (email, password) → Server
   Server → JWTを生成して返却 → Client

2. 認証付きリクエスト
   Client → GET /api/items (Authorization: Bearer <token>) → Server
   Server → トークンを検証 → レスポンス → Client

3. トークン期限切れ
   Client → リクエスト → Server → 401 Unauthorized
   Client → 再ログインまたはリフレッシュ
```

## 2. バックエンド実装

### 必要なパッケージのインストール

```bash
pip install python-jose[cryptography] passlib[bcrypt]
```

- `python-jose`: JWTの生成・検証
- `passlib`: パスワードのハッシュ化

### 認証設定ファイル

`auth.py` を作成：

```python
from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import BaseModel, EmailStr
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
import os

# ======================
# 設定
# ======================
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# パスワードハッシュの設定
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# OAuth2スキームの設定（トークンのエンドポイントを指定）
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


# ======================
# Pydanticモデル
# ======================
class UserCreate(BaseModel):
    """ユーザー登録用モデル"""
    email: EmailStr
    password: str
    username: str


class UserLogin(BaseModel):
    """ログイン用モデル"""
    email: EmailStr
    password: str


class User(BaseModel):
    """ユーザー情報モデル（パスワード除く）"""
    id: int
    email: EmailStr
    username: str
    is_active: bool = True


class UserInDB(User):
    """データベース保存用モデル（ハッシュ化パスワード含む）"""
    hashed_password: str


class Token(BaseModel):
    """トークンレスポンスモデル"""
    access_token: str
    token_type: str = "bearer"
    expires_in: int


class TokenData(BaseModel):
    """トークンのペイロードデータ"""
    email: Optional[str] = None


# ======================
# ユーザーデータストア（実際はDBを使用）
# ======================
fake_users_db: dict[str, dict] = {}
user_id_counter = 1


def init_sample_users():
    """サンプルユーザーを追加"""
    global user_id_counter
    # パスワード: "password123" のハッシュ
    hashed = get_password_hash("password123")
    fake_users_db["demo@example.com"] = {
        "id": user_id_counter,
        "email": "demo@example.com",
        "username": "demouser",
        "hashed_password": hashed,
        "is_active": True
    }
    user_id_counter += 1


# ======================
# パスワード関連
# ======================
def verify_password(plain_password: str, hashed_password: str) -> bool:
    """平文パスワードとハッシュを比較"""
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """パスワードをハッシュ化"""
    return pwd_context.hash(password)


# ======================
# ユーザー関連
# ======================
def get_user(email: str) -> Optional[UserInDB]:
    """メールアドレスでユーザーを取得"""
    if email in fake_users_db:
        user_dict = fake_users_db[email]
        return UserInDB(**user_dict)
    return None


def authenticate_user(email: str, password: str) -> Optional[UserInDB]:
    """メールアドレスとパスワードでユーザーを認証"""
    user = get_user(email)
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user


def create_user(user_create: UserCreate) -> User:
    """新規ユーザーを作成"""
    global user_id_counter

    # メールアドレスの重複チェック
    if user_create.email in fake_users_db:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    # パスワードをハッシュ化
    hashed_password = get_password_hash(user_create.password)

    # ユーザーを保存
    user_dict = {
        "id": user_id_counter,
        "email": user_create.email,
        "username": user_create.username,
        "hashed_password": hashed_password,
        "is_active": True
    }
    fake_users_db[user_create.email] = user_dict
    user_id_counter += 1

    return User(**user_dict)


# ======================
# JWT関連
# ======================
def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """アクセストークンを生成"""
    to_encode = data.copy()

    # 有効期限を設定
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


async def get_current_user(token: str = Depends(oauth2_scheme)) -> User:
    """トークンから現在のユーザーを取得"""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        # トークンをデコード
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
        token_data = TokenData(email=email)
    except JWTError:
        raise credentials_exception

    # ユーザーを取得
    user = get_user(token_data.email)
    if user is None:
        raise credentials_exception

    return User(**user.model_dump())


async def get_current_active_user(
    current_user: User = Depends(get_current_user)
) -> User:
    """アクティブなユーザーのみ許可"""
    if not current_user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Inactive user"
        )
    return current_user


# 初期化
init_sample_users()
```

### コードの解説

#### パスワードハッシュ化

```python
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)  # "password" → "$2b$12$..."

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)
```

**ポイント:**
- パスワードは**絶対に平文で保存しない**
- bcryptは計算コストが高く、ブルートフォース攻撃に強い
- `verify`はタイミング攻撃を防ぐ安全な比較を行う

#### JWTの生成

```python
def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})  # 有効期限を追加
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt
```

**ペイロードの例:**
```json
{
  "sub": "user@example.com",  // subject（ユーザー識別子）
  "exp": 1234567890           // 有効期限（Unix timestamp）
}
```

#### 依存性注入による認証

```python
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

async def get_current_user(token: str = Depends(oauth2_scheme)) -> User:
    # tokenは Authorization: Bearer <token> ヘッダーから自動取得
    payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    # ...
```

### メインアプリケーションの更新

`main.py` を更新：

```python
from fastapi import FastAPI, HTTPException, status, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordRequestForm
from typing import List
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv

from models import ItemCreate, ItemUpdate, Item
from auth import (
    User, UserCreate, Token,
    authenticate_user, create_user, create_access_token,
    get_current_active_user, ACCESS_TOKEN_EXPIRE_MINUTES
)

load_dotenv()

APP_NAME = os.getenv("APP_NAME", "Items API")
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "http://localhost:5173").split(",")

app = FastAPI(title=APP_NAME)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# インメモリのデータストア
items_db: dict[int, dict] = {}
item_id_counter = 1


# ======================
# 認証エンドポイント
# ======================

@app.post("/auth/register", response_model=User)
async def register(user: UserCreate):
    """新規ユーザー登録"""
    return create_user(user)


@app.post("/auth/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    """
    ログイン（アクセストークンを取得）

    OAuth2標準に準拠するため、form_dataを使用
    - username: メールアドレス
    - password: パスワード
    """
    user = authenticate_user(form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email},
        expires_delta=access_token_expires
    )

    return Token(
        access_token=access_token,
        token_type="bearer",
        expires_in=ACCESS_TOKEN_EXPIRE_MINUTES * 60  # 秒単位
    )


@app.get("/auth/me", response_model=User)
async def read_users_me(current_user: User = Depends(get_current_active_user)):
    """現在のユーザー情報を取得"""
    return current_user


# ======================
# 保護されたAPIエンドポイント
# ======================

@app.get("/api/items", response_model=List[Item])
async def list_items(current_user: User = Depends(get_current_active_user)):
    """アイテム一覧を取得（認証必須）"""
    return [Item(**item) for item in items_db.values()]


@app.post("/api/items", response_model=Item, status_code=status.HTTP_201_CREATED)
async def create_item(
    item: ItemCreate,
    current_user: User = Depends(get_current_active_user)
):
    """新しいアイテムを作成（認証必須）"""
    global item_id_counter

    now = datetime.now().isoformat()
    new_item = {
        "id": item_id_counter,
        "name": item.name,
        "description": item.description,
        "price": item.price,
        "created_at": now,
        "created_by": current_user.id  # 作成者を記録
    }
    items_db[item_id_counter] = new_item
    item_id_counter += 1

    return Item(**new_item)


# ... その他のエンドポイント（PUT, DELETE）も同様に current_user を追加
```

### 動作確認（Swagger UI）

1. http://localhost:8000/docs にアクセス
2. `/auth/register` でユーザー登録
3. `/auth/login` でログイン（Authorizeボタンを使用）
4. トークン取得後、保護されたエンドポイントにアクセス

## 3. フロントエンド実装

### 認証コンテキストの作成

`src/contexts/AuthContext.jsx` を作成：

```jsx
import { createContext, useContext, useState, useEffect } from 'react';

const AuthContext = createContext(null);

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [token, setToken] = useState(localStorage.getItem('token'));
  const [loading, setLoading] = useState(true);

  // 初期化時にトークンがあればユーザー情報を取得
  useEffect(() => {
    const initAuth = async () => {
      if (token) {
        try {
          const response = await fetch(`${API_URL}/auth/me`, {
            headers: {
              'Authorization': `Bearer ${token}`
            }
          });

          if (response.ok) {
            const userData = await response.json();
            setUser(userData);
          } else {
            // トークンが無効な場合はクリア
            localStorage.removeItem('token');
            setToken(null);
          }
        } catch (error) {
          console.error('Auth init error:', error);
          localStorage.removeItem('token');
          setToken(null);
        }
      }
      setLoading(false);
    };

    initAuth();
  }, [token]);

  // ログイン
  const login = async (email, password) => {
    const formData = new URLSearchParams();
    formData.append('username', email);  // OAuth2標準ではusernameフィールドを使用
    formData.append('password', password);

    const response = await fetch(`${API_URL}/auth/login`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded',
      },
      body: formData
    });

    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || 'ログインに失敗しました');
    }

    const data = await response.json();
    localStorage.setItem('token', data.access_token);
    setToken(data.access_token);

    return data;
  };

  // ユーザー登録
  const register = async (email, password, username) => {
    const response = await fetch(`${API_URL}/auth/register`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ email, password, username })
    });

    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || '登録に失敗しました');
    }

    return await response.json();
  };

  // ログアウト
  const logout = () => {
    localStorage.removeItem('token');
    setToken(null);
    setUser(null);
  };

  // 認証付きfetch
  const authFetch = async (url, options = {}) => {
    const headers = {
      ...options.headers,
      'Authorization': `Bearer ${token}`
    };

    const response = await fetch(url, { ...options, headers });

    // 401の場合は自動ログアウト
    if (response.status === 401) {
      logout();
      throw new Error('セッションが期限切れです。再度ログインしてください。');
    }

    return response;
  };

  const value = {
    user,
    token,
    loading,
    isAuthenticated: !!token,
    login,
    register,
    logout,
    authFetch
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
}
```

### ログインフォーム

`src/components/LoginForm.jsx` を作成：

```jsx
import { useState } from 'react';
import { useAuth } from '../contexts/AuthContext';

function LoginForm({ onSuccess, onSwitchToRegister }) {
  const { login } = useAuth();
  const [formData, setFormData] = useState({ email: '', password: '' });
  const [error, setError] = useState('');
  const [isSubmitting, setIsSubmitting] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setIsSubmitting(true);

    try {
      await login(formData.email, formData.password);
      onSuccess?.();
    } catch (err) {
      setError(err.message);
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData({ ...formData, [name]: value });
  };

  return (
    <div className="auth-form">
      <h2>ログイン</h2>

      {error && <div className="error-message">{error}</div>}

      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label htmlFor="email">メールアドレス</label>
          <input
            type="email"
            id="email"
            name="email"
            value={formData.email}
            onChange={handleChange}
            required
            disabled={isSubmitting}
          />
        </div>

        <div className="form-group">
          <label htmlFor="password">パスワード</label>
          <input
            type="password"
            id="password"
            name="password"
            value={formData.password}
            onChange={handleChange}
            required
            disabled={isSubmitting}
          />
        </div>

        <button type="submit" disabled={isSubmitting}>
          {isSubmitting ? 'ログイン中...' : 'ログイン'}
        </button>
      </form>

      <p className="auth-switch">
        アカウントをお持ちでない方は
        <button type="button" onClick={onSwitchToRegister}>
          新規登録
        </button>
      </p>

      <div className="demo-credentials">
        <p>デモアカウント:</p>
        <code>demo@example.com / password123</code>
      </div>
    </div>
  );
}

export default LoginForm;
```

### ユーザー登録フォーム

`src/components/RegisterForm.jsx` を作成：

```jsx
import { useState } from 'react';
import { useAuth } from '../contexts/AuthContext';

function RegisterForm({ onSuccess, onSwitchToLogin }) {
  const { register, login } = useAuth();
  const [formData, setFormData] = useState({
    email: '',
    username: '',
    password: '',
    confirmPassword: ''
  });
  const [errors, setErrors] = useState({});
  const [isSubmitting, setIsSubmitting] = useState(false);

  const validate = () => {
    const newErrors = {};

    if (!formData.email) {
      newErrors.email = 'メールアドレスを入力してください';
    } else if (!/\S+@\S+\.\S+/.test(formData.email)) {
      newErrors.email = '正しいメールアドレス形式で入力してください';
    }

    if (!formData.username) {
      newErrors.username = 'ユーザー名を入力してください';
    } else if (formData.username.length < 3) {
      newErrors.username = 'ユーザー名は3文字以上で入力してください';
    }

    if (!formData.password) {
      newErrors.password = 'パスワードを入力してください';
    } else if (formData.password.length < 8) {
      newErrors.password = 'パスワードは8文字以上で入力してください';
    }

    if (formData.password !== formData.confirmPassword) {
      newErrors.confirmPassword = 'パスワードが一致しません';
    }

    return newErrors;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    const validationErrors = validate();
    if (Object.keys(validationErrors).length > 0) {
      setErrors(validationErrors);
      return;
    }

    setIsSubmitting(true);
    setErrors({});

    try {
      // ユーザー登録
      await register(formData.email, formData.password, formData.username);

      // 登録成功後、自動ログイン
      await login(formData.email, formData.password);

      onSuccess?.();
    } catch (err) {
      setErrors({ submit: err.message });
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData({ ...formData, [name]: value });
    if (errors[name]) {
      setErrors({ ...errors, [name]: '' });
    }
  };

  return (
    <div className="auth-form">
      <h2>新規登録</h2>

      {errors.submit && <div className="error-message">{errors.submit}</div>}

      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label htmlFor="email">メールアドレス</label>
          <input
            type="email"
            id="email"
            name="email"
            value={formData.email}
            onChange={handleChange}
            disabled={isSubmitting}
          />
          {errors.email && <span className="field-error">{errors.email}</span>}
        </div>

        <div className="form-group">
          <label htmlFor="username">ユーザー名</label>
          <input
            type="text"
            id="username"
            name="username"
            value={formData.username}
            onChange={handleChange}
            disabled={isSubmitting}
          />
          {errors.username && <span className="field-error">{errors.username}</span>}
        </div>

        <div className="form-group">
          <label htmlFor="password">パスワード</label>
          <input
            type="password"
            id="password"
            name="password"
            value={formData.password}
            onChange={handleChange}
            disabled={isSubmitting}
          />
          {errors.password && <span className="field-error">{errors.password}</span>}
        </div>

        <div className="form-group">
          <label htmlFor="confirmPassword">パスワード（確認）</label>
          <input
            type="password"
            id="confirmPassword"
            name="confirmPassword"
            value={formData.confirmPassword}
            onChange={handleChange}
            disabled={isSubmitting}
          />
          {errors.confirmPassword && (
            <span className="field-error">{errors.confirmPassword}</span>
          )}
        </div>

        <button type="submit" disabled={isSubmitting}>
          {isSubmitting ? '登録中...' : '登録'}
        </button>
      </form>

      <p className="auth-switch">
        すでにアカウントをお持ちの方は
        <button type="button" onClick={onSwitchToLogin}>
          ログイン
        </button>
      </p>
    </div>
  );
}

export default RegisterForm;
```

### 認証ページ

`src/pages/AuthPage.jsx` を作成：

```jsx
import { useState } from 'react';
import LoginForm from '../components/LoginForm';
import RegisterForm from '../components/RegisterForm';

function AuthPage() {
  const [isLogin, setIsLogin] = useState(true);

  const handleSuccess = () => {
    // ログイン/登録成功時の処理
    // App.jsxでuseAuthを使っているため、自動的にリダイレクトされる
  };

  return (
    <div className="auth-page">
      <div className="auth-container">
        <div className="auth-header">
          <h1>アイテム管理アプリ</h1>
          <p>FastAPI + React フルスタックデモ</p>
        </div>

        {isLogin ? (
          <LoginForm
            onSuccess={handleSuccess}
            onSwitchToRegister={() => setIsLogin(false)}
          />
        ) : (
          <RegisterForm
            onSuccess={handleSuccess}
            onSwitchToLogin={() => setIsLogin(true)}
          />
        )}
      </div>
    </div>
  );
}

export default AuthPage;
```

### APIクライアントの更新

`src/api/itemsApi.js` を更新して認証に対応：

```javascript
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api';

// トークンを取得する関数
function getToken() {
  return localStorage.getItem('token');
}

async function fetchApi(endpoint, options = {}) {
  const url = `${API_URL}${endpoint}`;
  const token = getToken();

  const defaultHeaders = {
    'Content-Type': 'application/json',
  };

  // トークンがあれば認証ヘッダーを追加
  if (token) {
    defaultHeaders['Authorization'] = `Bearer ${token}`;
  }

  const response = await fetch(url, {
    ...options,
    headers: {
      ...defaultHeaders,
      ...options.headers,
    },
  });

  if (!response.ok) {
    // 401の場合はトークンをクリア
    if (response.status === 401) {
      localStorage.removeItem('token');
      window.location.href = '/';  // ログインページにリダイレクト
    }

    const error = await response.json().catch(() => ({}));
    throw new Error(error.detail || `HTTP error! status: ${response.status}`);
  }

  const text = await response.text();
  return text ? JSON.parse(text) : null;
}

// 以下のCRUD関数は変更なし
export async function getItems() {
  return fetchApi('/items');
}

export async function getItem(id) {
  return fetchApi(`/items/${id}`);
}

export async function createItem(item) {
  return fetchApi('/items', {
    method: 'POST',
    body: JSON.stringify(item),
  });
}

export async function updateItem(id, item) {
  return fetchApi(`/items/${id}`, {
    method: 'PUT',
    body: JSON.stringify(item),
  });
}

export async function deleteItem(id) {
  return fetchApi(`/items/${id}`, {
    method: 'DELETE',
  });
}
```

### メインアプリケーションの更新

`src/App.jsx` を更新：

```jsx
import { useState } from 'react';
import { AuthProvider, useAuth } from './contexts/AuthContext';
import AuthPage from './pages/AuthPage';
import ItemList from './components/ItemList';
import ItemForm from './components/ItemForm';
import './App.css';

function AppContent() {
  const { isAuthenticated, loading, user, logout } = useAuth();
  const [editItem, setEditItem] = useState(null);
  const [refreshKey, setRefreshKey] = useState(0);

  // 読み込み中
  if (loading) {
    return <div className="loading">読み込み中...</div>;
  }

  // 未認証の場合はログインページを表示
  if (!isAuthenticated) {
    return <AuthPage />;
  }

  // 認証済みの場合はメインコンテンツを表示
  return (
    <div className="app">
      <header>
        <div className="header-content">
          <div>
            <h1>アイテム管理アプリ</h1>
            <p>FastAPI + React フルスタックデモ</p>
          </div>
          <div className="user-info">
            <span>ようこそ、{user?.username}さん</span>
            <button onClick={logout} className="logout-button">
              ログアウト
            </button>
          </div>
        </div>
      </header>

      <main>
        <ItemForm
          editItem={editItem}
          onSuccess={() => {
            setEditItem(null);
            setRefreshKey(prev => prev + 1);
          }}
          onCancel={() => setEditItem(null)}
        />
        <ItemList
          onEdit={setEditItem}
          refreshKey={refreshKey}
        />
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

### スタイルの追加

`src/App.css` に追加：

```css
/* 認証ページ */
.auth-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.auth-container {
  width: 100%;
  max-width: 400px;
  padding: 20px;
}

.auth-header {
  text-align: center;
  color: white;
  margin-bottom: 30px;
}

.auth-header h1 {
  margin-bottom: 10px;
}

.auth-form {
  background: white;
  padding: 30px;
  border-radius: 8px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.2);
}

.auth-form h2 {
  margin-bottom: 20px;
  text-align: center;
  color: #333;
}

.auth-form .form-group {
  margin-bottom: 15px;
}

.auth-form label {
  display: block;
  margin-bottom: 5px;
  color: #555;
}

.auth-form input {
  width: 100%;
  padding: 12px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 14px;
}

.auth-form input:focus {
  outline: none;
  border-color: #667eea;
}

.auth-form button[type="submit"] {
  width: 100%;
  padding: 12px;
  background-color: #667eea;
  color: white;
  border: none;
  border-radius: 4px;
  font-size: 16px;
  cursor: pointer;
  margin-top: 10px;
}

.auth-form button[type="submit"]:hover {
  background-color: #5a6fd6;
}

.auth-form button[type="submit"]:disabled {
  background-color: #ccc;
  cursor: not-allowed;
}

.error-message {
  background-color: #f8d7da;
  color: #721c24;
  padding: 10px;
  border-radius: 4px;
  margin-bottom: 15px;
}

.field-error {
  color: #e74c3c;
  font-size: 12px;
  margin-top: 5px;
  display: block;
}

.auth-switch {
  text-align: center;
  margin-top: 20px;
  color: #666;
}

.auth-switch button {
  background: none;
  border: none;
  color: #667eea;
  cursor: pointer;
  text-decoration: underline;
  margin-left: 5px;
}

.demo-credentials {
  margin-top: 20px;
  padding: 10px;
  background-color: #f8f9fa;
  border-radius: 4px;
  text-align: center;
  font-size: 14px;
}

.demo-credentials code {
  display: block;
  margin-top: 5px;
  color: #667eea;
}

/* ヘッダー */
.header-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.user-info {
  display: flex;
  align-items: center;
  gap: 15px;
}

.logout-button {
  padding: 8px 16px;
  background-color: rgba(255, 255, 255, 0.2);
  color: white;
  border: 1px solid rgba(255, 255, 255, 0.5);
  border-radius: 4px;
  cursor: pointer;
}

.logout-button:hover {
  background-color: rgba(255, 255, 255, 0.3);
}
```

## 4. セキュリティのベストプラクティス

### 1. 秘密鍵の管理

```python
# 本番環境では必ず強力な秘密鍵を使用
# 環境変数から取得し、デフォルト値は開発用のみ
SECRET_KEY = os.getenv("SECRET_KEY")
if not SECRET_KEY:
    raise ValueError("SECRET_KEY environment variable is required")
```

### 2. トークンの有効期限

```python
# アクセストークン: 短め（15-60分）
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# 将来的にはリフレッシュトークンを実装
# リフレッシュトークン: 長め（7-30日）
REFRESH_TOKEN_EXPIRE_DAYS = 7
```

### 3. パスワードのバリデーション

```python
from pydantic import BaseModel, validator
import re

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    username: str

    @validator('password')
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError('パスワードは8文字以上で入力してください')
        if not re.search(r'[A-Z]', v):
            raise ValueError('大文字を1文字以上含めてください')
        if not re.search(r'[a-z]', v):
            raise ValueError('小文字を1文字以上含めてください')
        if not re.search(r'\d', v):
            raise ValueError('数字を1文字以上含めてください')
        return v
```

### 4. トークンの安全な保存

```javascript
// ブラウザでのトークン保存
// localStorageは便利だがXSS攻撃に弱い

// より安全な方法: HttpOnly Cookieを使用
// サーバー側でSet-Cookieヘッダーを設定
response.set_cookie(
    key="access_token",
    value=token,
    httponly=True,  # JavaScriptからアクセス不可
    secure=True,    # HTTPSのみ
    samesite="strict"  # CSRF対策
)
```

### 5. HTTPSの使用

本番環境では必ずHTTPSを使用してください。トークンが平文で送信されると、中間者攻撃のリスクがあります。

## 5. よくあるエラーと対処法

### エラー1: 401 Unauthorized

**原因:**
- トークンが期限切れ
- トークンが無効
- Authorizationヘッダーがない

**対処法:**
- トークンの有効期限を確認
- 再ログインを促す
- ヘッダーの形式を確認（`Bearer <token>`）

### エラー2: トークンがlocalStorageに保存されない

**原因:**
- プライベートブラウジングモード
- localStorageが無効化されている

**対処法:**
```javascript
// localStorageの利用可否をチェック
function isLocalStorageAvailable() {
  try {
    localStorage.setItem('test', 'test');
    localStorage.removeItem('test');
    return true;
  } catch (e) {
    return false;
  }
}
```

### エラー3: CORSエラー（認証付き）

**原因:**
- `allow_credentials=True`と`allow_origins=["*"]`の組み合わせは不可

**対処法:**
```python
# 具体的なオリジンを指定
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # "*"ではなく具体的に
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## 6. まとめ

このチュートリアルで学んだこと：

| トピック | 内容 |
|----------|------|
| JWT認証 | トークンの生成・検証・有効期限管理 |
| パスワードセキュリティ | bcryptによるハッシュ化 |
| 認証エンドポイント | 登録・ログイン・ユーザー情報取得 |
| Reactでの認証管理 | Context API、トークン保存、Protected Route |
| セキュリティ | ベストプラクティスと注意点 |

## 次のステップ

認証機能ができたら、Canvas機能を追加してみましょう：
- [Canvas機能付きフルスタックアプリチュートリアル](03_canvas_fullstack.md)

## 参考リソース

- [FastAPI Security](https://fastapi.tiangolo.com/tutorial/security/)
- [JWT.io](https://jwt.io/) - JWTのデバッグ・確認ツール
- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [React Context](https://ja.react.dev/reference/react/createContext)
