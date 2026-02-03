# Django入門：プロジェクト作成

## 学習目標

- Djangoをインストールできる
- `django-admin startproject`でプロジェクトを作成できる
- プロジェクトのディレクトリ構造（settings.py, urls.py, wsgi.py）を理解する
- `python manage.py runserver`で開発サーバーを起動できる

## 前提知識

- Pythonの基本的な構文（関数定義、import文）
- ターミナルでのコマンド実行
- 仮想環境の作成と有効化（venvまたはDocker）

## 1. Djangoとは？

**Django**は、Pythonで書かれたフルスタックWebフレームワークです。「バッテリー同梱（Batteries Included）」の思想に基づき、Web開発に必要な機能が標準で含まれています。

### Djangoの主な特徴

| 特徴 | 説明 |
|------|------|
| **フルスタック** | ORM、認証、管理画面、フォーム処理など全て含む |
| **MTV構造** | Model-Template-View（MVC変形）アーキテクチャ |
| **ORM** | SQLを書かずにデータベース操作が可能 |
| **管理画面** | 自動生成される強力な管理インターフェース |
| **セキュリティ** | CSRF、XSS、SQLインジェクション対策が組み込み |

### FastAPIとの違い

| 比較項目 | Django | FastAPI |
|----------|--------|---------|
| 用途 | フルスタックWebアプリ | API特化（マイクロサービス） |
| 学習曲線 | やや長い | 短い |
| 機能 | 全部入り | 最小限（必要なものを追加） |
| 非同期 | Django 3.1以降でサポート | ネイティブ対応 |
| 管理画面 | 標準搭載 | なし（別途構築必要） |

## 2. Djangoのインストール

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

### Djangoのインストール

```bash
pip install django
```

インストール確認：

```bash
python -m django --version
# 出力例: 5.1.5
```

または：

```bash
pip list | grep Django
# 出力例: Django 5.1.5
```

## 3. プロジェクトの作成（startproject）

### django-adminコマンドでプロジェクトを作成

```bash
django-admin startproject myproject
```

**コマンドの説明**：
- `django-admin`: Djangoの管理コマンド
- `startproject`: 新しいプロジェクトを作成するサブコマンド
- `myproject`: プロジェクト名（任意の名前を指定可能）

### 作成されるディレクトリ構造

```
myproject/
├── manage.py          # プロジェクト管理用コマンドラインツール
└── myproject/         # プロジェクト設定ディレクトリ
    ├── __init__.py    # Pythonパッケージとして認識させる
    ├── settings.py    # プロジェクト全体の設定ファイル
    ├── urls.py        # URLルーティング設定
    ├── asgi.py        # ASGI対応サーバー用エントリーポイント
    └── wsgi.py        # WSGI対応サーバー用エントリーポイント
```

### 各ファイルの役割

#### manage.py

```python
#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys

def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
    # ...
```

`manage.py`は以下のコマンドを実行するために使用します：
- `python manage.py runserver`: 開発サーバー起動
- `python manage.py migrate`: データベースマイグレーション
- `python manage.py createsuperuser`: 管理者ユーザー作成
- `python manage.py startapp`: 新しいアプリケーション作成

#### settings.py

```python
# myproject/settings.py（主要な設定項目）

# セキュリティ設定
SECRET_KEY = 'django-insecure-...'  # 本番では環境変数から取得

# デバッグモード（本番ではFalseに設定）
DEBUG = True

# 許可するホスト名
ALLOWED_HOSTS = []

# インストールされているアプリケーション
INSTALLED_APPS = [
    'django.contrib.admin',      # 管理画面
    'django.contrib.auth',       # 認証システム
    'django.contrib.contenttypes',
    'django.contrib.sessions',   # セッション管理
    'django.contrib.messages',
    'django.contrib.staticfiles', # 静的ファイル配信
]

# ミドルウェア設定
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# データベース設定（デフォルトはSQLite）
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# 言語とタイムゾーン
LANGUAGE_CODE = 'ja'  # 日本語
TIME_ZONE = 'Asia/Tokyo'  # 日本時間
```

#### urls.py

```python
# myproject/urls.py
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),  # 管理画面へのルーティング
]
```

#### wsgi.py / asgi.py

```python
# myproject/wsgi.py（WSGI: Web Server Gateway Interface）
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
application = get_wsgi_application()
```

```python
# myproject/asgi.py（ASGI: Asynchronous Server Gateway Interface）
import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
application = get_asgi_application()
```

- **WSGI**: 同期処理用のインターフェース（Gunicorn等で使用）
- **ASGI**: 非同期処理対応のインターフェース（Uvicorn, Daphne等で使用）

## 4. 開発サーバーの起動（runserver）

### サーバーを起動

```bash
cd myproject
python manage.py runserver
```

### 起動成功の確認

ターミナルに以下のように表示されます：

```
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).

You have 18 unapplied migration(s). Your project may not work properly until you apply the migrations for app(s): admin, auth, contenttypes, sessions.
Run 'python manage.py migrate' to apply them.
January 29, 2026 - 10:00:00
Django version 5.1.5, using settings 'myproject.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.
```

### ブラウザでアクセス

ブラウザで http://127.0.0.1:8000 を開くと、Djangoのウェルカムページが表示されます。

「The install worked successfully! Congratulations!」というメッセージが表示されれば成功です。

### ポート番号を変更する

```bash
# 別のポート（8080）で起動
python manage.py runserver 8080

# 全てのネットワークインターフェースでリッスン
python manage.py runserver 0.0.0.0:8000
```

## 5. 最初のアプリケーションを作成

Djangoでは、プロジェクト内に複数の「アプリケーション」を作成します。

### アプリケーションの作成

```bash
python manage.py startapp items
```

### 作成されるディレクトリ構造

```
items/
├── __init__.py
├── admin.py       # 管理画面の設定
├── apps.py        # アプリケーション設定
├── migrations/    # データベースマイグレーション
│   └── __init__.py
├── models.py      # データモデル定義
├── tests.py       # テストコード
└── views.py       # ビュー（リクエスト処理）
```

### アプリケーションをプロジェクトに登録

`settings.py`の`INSTALLED_APPS`にアプリケーションを追加：

```python
# myproject/settings.py
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'items',  # 追加
]
```

## 6. 最初のビューを作成

### views.py にビューを定義

```python
# items/views.py
from django.http import HttpResponse

def index(request):
    return HttpResponse("Hello, Django!")
```

**コードの解説**：
- `from django.http import HttpResponse`: HTTPレスポンスを返すためのクラス
- `def index(request)`: ビュー関数（requestオブジェクトを受け取る）
- `HttpResponse("...")`: テキストをHTTPレスポンスとして返す

### アプリケーションのURLを設定

`items`ディレクトリに`urls.py`を新規作成：

```python
# items/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
]
```

### プロジェクトのURLに接続

```python
# myproject/urls.py
from django.contrib import admin
from django.urls import path, include  # includeを追加

urlpatterns = [
    path('admin/', admin.site.urls),
    path('items/', include('items.urls')),  # 追加
]
```

### 動作確認

```bash
python manage.py runserver
```

ブラウザで http://127.0.0.1:8000/items/ にアクセスすると、「Hello, Django!」と表示されます。

## 7. JSONレスポンスを返す

REST API的な使い方をする場合、JSONを返すこともできます：

```python
# items/views.py
from django.http import JsonResponse

def api_items(request):
    items = [
        {"id": 1, "name": "Item 1"},
        {"id": 2, "name": "Item 2"},
        {"id": 3, "name": "Item 3"},
    ]
    return JsonResponse({"items": items})
```

```python
# items/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('api/', views.api_items, name='api_items'),  # 追加
]
```

http://127.0.0.1:8000/items/api/ にアクセスすると、JSONが返されます：

```json
{
    "items": [
        {"id": 1, "name": "Item 1"},
        {"id": 2, "name": "Item 2"},
        {"id": 3, "name": "Item 3"}
    ]
}
```

## 8. よくあるエラーと対処法

### エラー1: "ModuleNotFoundError: No module named 'django'"

**原因**: Djangoがインストールされていない、または仮想環境が有効化されていない

**対処法**:
```bash
# 仮想環境を有効化
source venv/bin/activate  # macOS/Linux
# または
venv\Scripts\activate  # Windows

# Djangoをインストール
pip install django
```

### エラー2: "CommandError: 'myproject' conflicts with the name of an existing Python module"

**原因**: プロジェクト名が既存のPythonモジュール名と衝突している

**対処法**:
```bash
# 別の名前でプロジェクトを作成
django-admin startproject mysite
```

### エラー3: "DisallowedHost at /"

**原因**: `ALLOWED_HOSTS`に許可されていないホスト名でアクセスしている

**対処法**:
```python
# settings.py
ALLOWED_HOSTS = ['localhost', '127.0.0.1', 'yourdomain.com']
# または開発環境では
ALLOWED_HOSTS = ['*']  # 本番環境では使わないこと
```

### エラー4: "You have 18 unapplied migration(s)."

**原因**: データベースマイグレーションが適用されていない

**対処法**:
```bash
python manage.py migrate
```

## 9. 実践演習

### 演習1: 新しいアプリケーションを作成

以下の手順で新しいアプリケーションを作成してください：

1. `products`という名前のアプリケーションを作成
2. `settings.py`に登録
3. `/products/`にアクセスすると「Products Page」と表示されるビューを作成

<details>
<summary>解答例</summary>

```bash
# 1. アプリケーション作成
python manage.py startapp products
```

```python
# 2. settings.py に追加
INSTALLED_APPS = [
    # ...
    'products',
]
```

```python
# 3. products/views.py
from django.http import HttpResponse

def index(request):
    return HttpResponse("Products Page")
```

```python
# 4. products/urls.py（新規作成）
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
]
```

```python
# 5. myproject/urls.py
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('products/', include('products.urls')),
]
```

</details>

### 演習2: 複数のエンドポイントを作成

`products`アプリに以下のエンドポイントを追加してください：

1. `/products/list/` → JSON形式で製品リストを返す
2. `/products/<int:id>/` → 指定されたIDの製品情報を返す

<details>
<summary>解答例</summary>

```python
# products/views.py
from django.http import HttpResponse, JsonResponse

products_db = [
    {"id": 1, "name": "Product A", "price": 100},
    {"id": 2, "name": "Product B", "price": 200},
    {"id": 3, "name": "Product C", "price": 300},
]

def index(request):
    return HttpResponse("Products Page")

def product_list(request):
    return JsonResponse({"products": products_db})

def product_detail(request, id):
    for product in products_db:
        if product["id"] == id:
            return JsonResponse(product)
    return JsonResponse({"error": "Product not found"}, status=404)
```

```python
# products/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('list/', views.product_list, name='product_list'),
    path('<int:id>/', views.product_detail, name='product_detail'),
]
```

</details>

## 次のステップ

次のチュートリアルでは、Djangoのモデルとデータベース操作を学びます：
- [Djangoモデルとデータベース](02_django_models.md)

## 参考リソース

- [Django公式ドキュメント](https://docs.djangoproject.com/)
- [Django公式チュートリアル（日本語）](https://docs.djangoproject.com/ja/5.1/intro/tutorial01/)
- [Django Girls Tutorial（日本語）](https://tutorial.djangogirls.org/ja/)
