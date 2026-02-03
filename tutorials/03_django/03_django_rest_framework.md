# Django REST Framework

## 学習目標

- Django REST Framework（DRF）をインストールして設定できる
- Serializer を定義してモデルをJSON変換できる
- ViewSet と Router を使ってAPIエンドポイントを実装できる
- CORS 設定を行いフロントエンドと連携できる

## 前提知識

- Djangoモデルチュートリアルの内容（モデル定義、ORM操作）
- REST APIの基本概念（GET, POST, PUT, DELETE）

## 1. Django REST Framework とは？

**Django REST Framework（DRF）** は、DjangoでRESTful APIを構築するための強力なツールキットです。

### DRFの主な特徴

| 特徴 | 説明 |
|------|------|
| **Serializer** | モデル⇔JSON変換を自動化 |
| **ViewSet** | CRUD操作のビューを自動生成 |
| **Router** | URLルーティングを自動設定 |
| **認証/権限** | 認証・認可機能が組み込み |
| **ブラウザAPI** | ブラウザから直接APIをテスト可能 |
| **ページネーション** | 大量データの分割取得を自動化 |

### DRFのアーキテクチャ

```
リクエスト → Router → ViewSet → Serializer → Model
                                    ↓
レスポンス ← Router ← ViewSet ← Serializer ← Database
```

## 2. DRFのインストール

### パッケージのインストール

```bash
pip install djangorestframework
```

### settings.py に追加

```python
# myproject/settings.py
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',  # 追加
    'items',
]
```

### DRFの基本設定（オプション）

```python
# myproject/settings.py
REST_FRAMEWORK = {
    # デフォルトの権限設定（全てのビューに適用）
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.AllowAny',  # 全員許可（開発用）
        # 'rest_framework.permissions.IsAuthenticated',  # 認証必須
    ],
    # ページネーション設定
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 10,
}
```

## 3. Serializer の定義

### Serializerとは？

Serializerは、Djangoモデルのインスタンスを辞書/JSON形式に変換（シリアライズ）し、逆にJSONデータをモデルインスタンスに変換（デシリアライズ）する機能を提供します。

### 基本的なSerializer

```python
# items/serializers.py（新規作成）
from rest_framework import serializers
from .models import Item

class ItemSerializer(serializers.ModelSerializer):
    """アイテムシリアライザー"""

    class Meta:
        model = Item
        fields = ['id', 'name', 'description', 'price', 'is_available', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
```

### コードの解説

```python
from rest_framework import serializers  # DRFのserializersをインポート
from .models import Item  # 対象のモデルをインポート

class ItemSerializer(serializers.ModelSerializer):
    """アイテムシリアライザー"""

    class Meta:
        model = Item  # 対象のモデルを指定

        # シリアライズするフィールドを指定
        fields = ['id', 'name', 'description', 'price', 'is_available', 'created_at', 'updated_at']
        # または全フィールド
        # fields = '__all__'

        # 読み取り専用フィールド（作成・更新時に無視）
        read_only_fields = ['id', 'created_at', 'updated_at']
```

### Serializerの動作確認

```python
# Djangoシェルで確認
# python manage.py shell

from items.models import Item
from items.serializers import ItemSerializer

# 1. モデル → 辞書（シリアライズ）
item = Item.objects.create(name="商品A", price=1000)
serializer = ItemSerializer(item)
print(serializer.data)
# {'id': 1, 'name': '商品A', 'description': None, 'price': 1000, ...}

# 2. 辞書 → モデル（デシリアライズ）
data = {'name': '商品B', 'price': 2000}
serializer = ItemSerializer(data=data)
if serializer.is_valid():
    item = serializer.save()  # データベースに保存
    print(item.name)  # '商品B'

# 3. バリデーションエラー
data = {'name': '', 'price': 'invalid'}
serializer = ItemSerializer(data=data)
print(serializer.is_valid())  # False
print(serializer.errors)
# {'name': ['This field may not be blank.'], 'price': ['A valid integer is required.']}
```

### カスタムバリデーション

```python
# items/serializers.py
from rest_framework import serializers
from .models import Item

class ItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = ['id', 'name', 'description', 'price', 'is_available', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_price(self, value):
        """価格のバリデーション"""
        if value < 0:
            raise serializers.ValidationError("価格は0以上である必要があります")
        return value

    def validate(self, data):
        """複数フィールドを使ったバリデーション"""
        if data.get('name') and data['name'].startswith('禁止'):
            raise serializers.ValidationError("'禁止'で始まる名前は使用できません")
        return data
```

## 4. ViewSet の実装

### ViewSetとは？

ViewSetは、関連するビュー（list, create, retrieve, update, destroy）をまとめて1つのクラスで定義できる機能です。

### 基本的なViewSet

```python
# items/views.py
from rest_framework import viewsets
from .models import Item
from .serializers import ItemSerializer

class ItemViewSet(viewsets.ModelViewSet):
    """
    アイテムAPIのViewSet

    提供されるエンドポイント:
    - GET /items/ - 一覧取得
    - POST /items/ - 新規作成
    - GET /items/{id}/ - 詳細取得
    - PUT /items/{id}/ - 更新
    - PATCH /items/{id}/ - 部分更新
    - DELETE /items/{id}/ - 削除
    """
    queryset = Item.objects.all()
    serializer_class = ItemSerializer
```

### コードの解説

```python
from rest_framework import viewsets  # ViewSetをインポート
from .models import Item
from .serializers import ItemSerializer

class ItemViewSet(viewsets.ModelViewSet):
    # ModelViewSet: CRUD操作のすべてを提供
    # 他のViewSetオプション:
    # - ReadOnlyModelViewSet: list, retrieveのみ
    # - GenericViewSet: カスタム実装用

    queryset = Item.objects.all()  # 対象のクエリセット
    serializer_class = ItemSerializer  # 使用するシリアライザー
```

### カスタムアクションの追加

```python
# items/views.py
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Item
from .serializers import ItemSerializer

class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer

    @action(detail=False, methods=['get'])
    def available(self, request):
        """利用可能なアイテムのみ取得: GET /items/available/"""
        available_items = Item.objects.filter(is_available=True)
        serializer = self.get_serializer(available_items, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def toggle_available(self, request, pk=None):
        """利用可能フラグをトグル: POST /items/{id}/toggle_available/"""
        item = self.get_object()
        item.is_available = not item.is_available
        item.save()
        serializer = self.get_serializer(item)
        return Response(serializer.data)
```

### フィルタリングの追加

```python
# items/views.py
from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Item
from .serializers import ItemSerializer

class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer

    # フィルタリングバックエンド
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]

    # DjangoFilterBackend: ?is_available=true
    filterset_fields = ['is_available', 'price']

    # SearchFilter: ?search=商品
    search_fields = ['name', 'description']

    # OrderingFilter: ?ordering=-price
    ordering_fields = ['price', 'created_at']
    ordering = ['-created_at']  # デフォルトの順序
```

```bash
# django-filterのインストール（フィルタリングを使う場合）
pip install django-filter
```

```python
# settings.py に追加
INSTALLED_APPS = [
    # ...
    'django_filters',
]
```

## 5. Router の設定

### Routerとは？

Routerは、ViewSetに基づいてURLパターンを自動生成する機能です。

### 基本的なRouter設定

```python
# items/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ItemViewSet

router = DefaultRouter()
router.register(r'items', ItemViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]
```

### プロジェクトのurls.pyに接続

```python
# myproject/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('items.urls')),  # items アプリのURLを追加
]
```

### 生成されるURLパターン

```
GET    /api/items/          - 一覧取得（list）
POST   /api/items/          - 新規作成（create）
GET    /api/items/{id}/     - 詳細取得（retrieve）
PUT    /api/items/{id}/     - 更新（update）
PATCH  /api/items/{id}/     - 部分更新（partial_update）
DELETE /api/items/{id}/     - 削除（destroy）

# カスタムアクション（@action decorator）
GET    /api/items/available/         - 利用可能アイテム一覧
POST   /api/items/{id}/toggle_available/  - フラグトグル
```

## 6. APIの動作確認

### 開発サーバーを起動

```bash
python manage.py runserver
```

### ブラウザでAPIを確認（DRFのブラウザAPI）

http://127.0.0.1:8000/api/items/ にアクセスすると、DRFの対話的なAPIインターフェースが表示されます。

### curlコマンドでテスト

```bash
# 一覧取得
curl http://127.0.0.1:8000/api/items/

# 新規作成
curl -X POST http://127.0.0.1:8000/api/items/ \
  -H "Content-Type: application/json" \
  -d '{"name": "新商品", "price": 1500}'

# 詳細取得
curl http://127.0.0.1:8000/api/items/1/

# 更新
curl -X PUT http://127.0.0.1:8000/api/items/1/ \
  -H "Content-Type: application/json" \
  -d '{"name": "更新商品", "price": 2000}'

# 部分更新
curl -X PATCH http://127.0.0.1:8000/api/items/1/ \
  -H "Content-Type: application/json" \
  -d '{"price": 2500}'

# 削除
curl -X DELETE http://127.0.0.1:8000/api/items/1/
```

### Pythonのrequestsでテスト

```python
import requests

BASE_URL = "http://127.0.0.1:8000/api/items/"

# 一覧取得
response = requests.get(BASE_URL)
print(response.json())

# 新規作成
data = {"name": "新商品", "price": 1500}
response = requests.post(BASE_URL, json=data)
print(response.json())

# 詳細取得
response = requests.get(f"{BASE_URL}1/")
print(response.json())

# 更新
data = {"name": "更新商品", "price": 2000}
response = requests.put(f"{BASE_URL}1/", json=data)
print(response.json())

# 削除
response = requests.delete(f"{BASE_URL}1/")
print(response.status_code)  # 204
```

## 7. CORS の設定

### CORSとは？

**CORS（Cross-Origin Resource Sharing）** は、異なるオリジン（ドメイン、ポート）間のリソース共有を制御する仕組みです。

フロントエンド（例: http://localhost:3000）からバックエンド（例: http://localhost:8000）にアクセスする場合、CORSの設定が必要です。

### django-cors-headersのインストール

```bash
pip install django-cors-headers
```

### settings.py の設定

```python
# myproject/settings.py

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'corsheaders',  # 追加
    'rest_framework',
    'items',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',  # 最上部に追加
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# CORS設定（開発環境用）
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",    # Next.js
    "http://localhost:5173",    # Vite (React)
    "http://127.0.0.1:3000",
    "http://127.0.0.1:5173",
]

# または、全てのオリジンを許可（開発用のみ）
# CORS_ALLOW_ALL_ORIGINS = True  # 本番では使わないこと！

# CORSで許可するHTTPメソッド
CORS_ALLOW_METHODS = [
    "DELETE",
    "GET",
    "OPTIONS",
    "PATCH",
    "POST",
    "PUT",
]

# CORSで許可するヘッダー
CORS_ALLOW_HEADERS = [
    "accept",
    "accept-encoding",
    "authorization",
    "content-type",
    "dnt",
    "origin",
    "user-agent",
    "x-csrftoken",
    "x-requested-with",
]
```

### 本番環境用の設定

```python
# myproject/settings.py（本番環境）

# 環境変数から許可オリジンを取得
import os

CORS_ALLOWED_ORIGINS = os.environ.get('CORS_ALLOWED_ORIGINS', '').split(',')
# 例: CORS_ALLOWED_ORIGINS=https://example.com,https://www.example.com

# 本番では絶対に以下を使わない
# CORS_ALLOW_ALL_ORIGINS = True
```

## 8. 完全なサンプルコード

### ファイル構成

```
myproject/
├── manage.py
├── myproject/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── items/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── migrations/
    ├── models.py
    ├── serializers.py  # 新規作成
    ├── tests.py
    ├── urls.py         # 新規作成
    └── views.py
```

### items/models.py

```python
from django.db import models

class Item(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    price = models.IntegerField()
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
```

### items/serializers.py

```python
from rest_framework import serializers
from .models import Item

class ItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = ['id', 'name', 'description', 'price', 'is_available', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_price(self, value):
        if value < 0:
            raise serializers.ValidationError("価格は0以上である必要があります")
        return value
```

### items/views.py

```python
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Item
from .serializers import ItemSerializer

class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer

    @action(detail=False, methods=['get'])
    def available(self, request):
        available_items = Item.objects.filter(is_available=True)
        serializer = self.get_serializer(available_items, many=True)
        return Response(serializer.data)
```

### items/urls.py

```python
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ItemViewSet

router = DefaultRouter()
router.register(r'items', ItemViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]
```

### myproject/urls.py

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('items.urls')),
]
```

## 9. よくあるエラーと対処法

### エラー1: "CORS policy: No 'Access-Control-Allow-Origin' header"

**原因**: CORSが正しく設定されていない

**対処法**:
```python
# settings.py
# CorsMiddlewareがMIDDLEWAREの最上部にあることを確認
MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',  # 最上部
    # ...
]

# 許可オリジンを確認
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
]
```

### エラー2: "Serializer not found"

**原因**: SerializerがViewSetに正しく設定されていない

**対処法**:
```python
class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer  # 必ず指定する
```

### エラー3: "Router URL patterns not included"

**原因**: Routerのurlpatternsがプロジェクトのurls.pyに含まれていない

**対処法**:
```python
# myproject/urls.py
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('items.urls')),  # 追加を忘れない
]
```

## 10. 実践演習

### 演習1: カテゴリAPI を作成

以下の要件でカテゴリAPIを作成してください：

1. Categoryモデル（name, description）を作成
2. CategorySerializerを作成
3. CategoryViewSetを作成
4. `/api/categories/`でCRUD操作が可能

<details>
<summary>解答例</summary>

```python
# items/models.py（追加）
class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

# items/serializers.py（追加）
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description']

# items/views.py（追加）
from .models import Category
from .serializers import CategorySerializer

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

# items/urls.py
router.register(r'categories', CategoryViewSet)
```

```bash
python manage.py makemigrations
python manage.py migrate
```

</details>

### 演習2: 検索・フィルタリング機能を追加

ItemViewSetに以下の機能を追加してください：

1. 名前で検索（`?search=商品`）
2. 価格でフィルタリング（`?min_price=1000&max_price=5000`）
3. 価格順でソート（`?ordering=price`または`?ordering=-price`）

<details>
<summary>解答例</summary>

```bash
pip install django-filter
```

```python
# settings.py
INSTALLED_APPS = [
    # ...
    'django_filters',
]

# items/views.py
from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from django_filters import rest_framework as django_filters
from .models import Item
from .serializers import ItemSerializer

class ItemFilter(django_filters.FilterSet):
    min_price = django_filters.NumberFilter(field_name='price', lookup_expr='gte')
    max_price = django_filters.NumberFilter(field_name='price', lookup_expr='lte')

    class Meta:
        model = Item
        fields = ['is_available', 'min_price', 'max_price']

class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = ItemFilter
    search_fields = ['name', 'description']
    ordering_fields = ['price', 'created_at']
    ordering = ['-created_at']
```

</details>

## 次のステップ

次のチュートリアルでは、Django Admin管理画面のカスタマイズを学びます：
- [Django Admin管理画面](04_django_admin.md)

## 参考リソース

- [Django REST Framework公式ドキュメント](https://www.django-rest-framework.org/)
- [django-cors-headers公式ドキュメント](https://github.com/adamchainz/django-cors-headers)
- [django-filter公式ドキュメント](https://django-filter.readthedocs.io/)
