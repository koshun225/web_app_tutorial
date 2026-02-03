# Django Admin管理画面

## 学習目標

- `admin.py` でモデルを管理画面に登録できる
- `admin.site.register` の使い方を理解する
- `list_display` などのオプションで管理画面をカスタマイズできる
- `createsuperuser` でスーパーユーザーを作成できる

## 前提知識

- Djangoモデルチュートリアルの内容（モデル定義、マイグレーション）
- Django REST Frameworkチュートリアルの内容（基本的なCRUD操作）

## 1. Django Admin とは？

**Django Admin** は、Djangoに標準搭載されている強力な管理インターフェースです。データベースのCRUD操作をブラウザから簡単に行えます。

### Django Adminの主な特徴

| 特徴 | 説明 |
|------|------|
| **自動生成** | モデル登録だけでCRUD画面が自動生成 |
| **カスタマイズ可能** | 表示項目、検索、フィルターなど柔軟に設定可能 |
| **認証組み込み** | ユーザー認証・権限管理が標準搭載 |
| **バルク操作** | 複数レコードの一括編集・削除 |
| **履歴管理** | 変更履歴の自動記録 |

## 2. スーパーユーザーの作成（createsuperuser）

### スーパーユーザーとは？

スーパーユーザーは、Django管理画面へのフルアクセス権限を持つ管理者アカウントです。

### スーパーユーザーの作成

```bash
python manage.py createsuperuser
```

対話形式で以下の情報を入力：

```
Username (leave blank to use 'your_username'): admin
Email address: admin@example.com
Password: (入力しても表示されない)
Password (again): (確認用に再入力)
Superuser created successfully.
```

### パスワード要件

- 8文字以上
- 一般的すぎるパスワードは警告される
- ユーザー名に類似していないこと

### スクリプトでスーパーユーザーを作成（自動化用）

```bash
# 環境変数を使用（CI/CD向け）
DJANGO_SUPERUSER_USERNAME=admin \
DJANGO_SUPERUSER_EMAIL=admin@example.com \
DJANGO_SUPERUSER_PASSWORD=securepassword123 \
python manage.py createsuperuser --noinput
```

## 3. 管理画面へのアクセス

### マイグレーションの実行（初回のみ）

```bash
python manage.py migrate
```

### 開発サーバーを起動

```bash
python manage.py runserver
```

### 管理画面にアクセス

ブラウザで http://127.0.0.1:8000/admin/ にアクセスし、スーパーユーザーの認証情報でログインします。

### デフォルトで表示されるモデル

- Groups（グループ）: ユーザーグループの管理
- Users（ユーザー）: ユーザーアカウントの管理

## 4. モデルの登録（admin.site.register）

### 基本的な登録

```python
# items/admin.py
from django.contrib import admin
from .models import Item

admin.site.register(Item)
```

これだけで、管理画面にItemモデルが表示され、CRUD操作が可能になります。

### 複数モデルの登録

```python
# items/admin.py
from django.contrib import admin
from .models import Item, Category

admin.site.register(Item)
admin.site.register(Category)
```

## 5. 管理画面のカスタマイズ

### ModelAdmin クラスの使用

```python
# items/admin.py
from django.contrib import admin
from .models import Item

class ItemAdmin(admin.ModelAdmin):
    pass

admin.site.register(Item, ItemAdmin)
```

または、デコレーターを使用：

```python
# items/admin.py
from django.contrib import admin
from .models import Item

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    pass
```

### list_display（一覧表示のカラム）

```python
# items/admin.py
from django.contrib import admin
from .models import Item

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    # 一覧画面に表示するフィールド
    list_display = ['id', 'name', 'price', 'is_available', 'created_at']
```

**効果**: 一覧画面でID、名前、価格、利用可能フラグ、作成日時が表示されます。

### list_filter（フィルター）

```python
@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'is_available', 'created_at']
    # サイドバーにフィルターを追加
    list_filter = ['is_available', 'created_at']
```

**効果**: サイドバーに「利用可能」と「作成日時」のフィルターが表示されます。

### search_fields（検索）

```python
@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'is_available', 'created_at']
    list_filter = ['is_available', 'created_at']
    # 検索対象フィールド
    search_fields = ['name', 'description']
```

**効果**: 検索ボックスが表示され、名前と説明で検索できます。

### list_editable（一覧画面で直接編集）

```python
@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'is_available', 'created_at']
    # 一覧画面で直接編集可能なフィールド
    list_editable = ['price', 'is_available']
```

**注意**: `list_editable` に含めるフィールドは `list_display` にも含まれている必要があります。また、最初のフィールド（通常はリンク）は `list_editable` に含められません。

### ordering（デフォルトの並び順）

```python
@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'is_available', 'created_at']
    # デフォルトの並び順（-は降順）
    ordering = ['-created_at']
```

### list_per_page（ページあたりの表示件数）

```python
@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'is_available', 'created_at']
    # 1ページあたりの表示件数
    list_per_page = 25
```

## 6. 詳細画面のカスタマイズ

### fields（表示フィールドの指定）

```python
@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'is_available', 'created_at']
    # 詳細画面で表示するフィールド
    fields = ['name', 'description', 'price', 'is_available']
```

### exclude（除外フィールド）

```python
@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'is_available', 'created_at']
    # 詳細画面で非表示にするフィールド
    exclude = ['created_at', 'updated_at']
```

### readonly_fields（読み取り専用フィールド）

```python
@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'is_available', 'created_at']
    # 読み取り専用（編集不可）
    readonly_fields = ['created_at', 'updated_at']
```

### fieldsets（フィールドのグループ化）

```python
@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'is_available', 'created_at']

    fieldsets = [
        ('基本情報', {
            'fields': ['name', 'description']
        }),
        ('販売情報', {
            'fields': ['price', 'is_available']
        }),
        ('システム情報', {
            'fields': ['created_at', 'updated_at'],
            'classes': ['collapse']  # 折りたたみ可能
        }),
    ]

    readonly_fields = ['created_at', 'updated_at']
```

## 7. カスタムアクション

### アクションの追加

```python
# items/admin.py
from django.contrib import admin
from .models import Item

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'is_available', 'created_at']
    actions = ['make_available', 'make_unavailable']

    @admin.action(description='選択したアイテムを「利用可能」にする')
    def make_available(self, request, queryset):
        count = queryset.update(is_available=True)
        self.message_user(request, f'{count}件のアイテムを「利用可能」にしました。')

    @admin.action(description='選択したアイテムを「利用不可」にする')
    def make_unavailable(self, request, queryset):
        count = queryset.update(is_available=False)
        self.message_user(request, f'{count}件のアイテムを「利用不可」にしました。')
```

**使い方**:
1. 一覧画面でアイテムを選択（チェックボックス）
2. アクションドロップダウンから選択
3. 「Go」ボタンをクリック

## 8. インライン編集（関連モデル）

### 外部キーで関連するモデルをインライン編集

```python
# items/models.py
from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Item(models.Model):
    name = models.CharField(max_length=200)
    price = models.IntegerField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='items')

    def __str__(self):
        return self.name
```

```python
# items/admin.py
from django.contrib import admin
from .models import Category, Item

class ItemInline(admin.TabularInline):
    model = Item
    extra = 1  # 空のフォーム数

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']
    inlines = [ItemInline]

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'category']
    list_filter = ['category']
```

**効果**: Category の編集画面で、関連する Item を直接編集できます。

### インラインのオプション

```python
class ItemInline(admin.TabularInline):
    model = Item
    extra = 1            # デフォルトの空フォーム数
    min_num = 0          # 最小数
    max_num = 10         # 最大数
    can_delete = True    # 削除可能か
    show_change_link = True  # 詳細画面へのリンク表示
```

- `TabularInline`: テーブル形式（横並び）
- `StackedInline`: スタック形式（縦並び）

## 9. 管理画面のカスタマイズ（全体設定）

### サイトタイトルの変更

```python
# items/admin.py または myproject/admin.py
from django.contrib import admin

admin.site.site_header = 'My Project 管理画面'
admin.site.site_title = 'My Project'
admin.site.index_title = 'ダッシュボード'
```

### admin.pyの配置（推奨）

プロジェクト全体の設定は `myproject/admin.py` に記述し、`urls.py` でインポートする方法もあります：

```python
# myproject/admin.py
from django.contrib import admin

admin.site.site_header = 'My Project 管理画面'
admin.site.site_title = 'My Project'
admin.site.index_title = 'ダッシュボード'
```

```python
# myproject/urls.py
from django.contrib import admin
from django.urls import path, include
from . import admin as admin_config  # 管理画面設定を読み込み

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('items.urls')),
]
```

## 10. 完全なサンプルコード

### items/admin.py

```python
from django.contrib import admin
from .models import Category, Item

# サイト設定
admin.site.site_header = 'My Project 管理画面'
admin.site.site_title = 'My Project'
admin.site.index_title = 'ダッシュボード'

class ItemInline(admin.TabularInline):
    model = Item
    extra = 1
    show_change_link = True

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']
    search_fields = ['name']
    inlines = [ItemInline]

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'is_available', 'category', 'created_at']
    list_filter = ['is_available', 'category', 'created_at']
    search_fields = ['name', 'description']
    list_editable = ['price', 'is_available']
    ordering = ['-created_at']
    list_per_page = 25

    fieldsets = [
        ('基本情報', {
            'fields': ['name', 'description', 'category']
        }),
        ('販売情報', {
            'fields': ['price', 'is_available']
        }),
        ('システム情報', {
            'fields': ['created_at', 'updated_at'],
            'classes': ['collapse']
        }),
    ]

    readonly_fields = ['created_at', 'updated_at']
    actions = ['make_available', 'make_unavailable']

    @admin.action(description='選択したアイテムを「利用可能」にする')
    def make_available(self, request, queryset):
        count = queryset.update(is_available=True)
        self.message_user(request, f'{count}件のアイテムを「利用可能」にしました。')

    @admin.action(description='選択したアイテムを「利用不可」にする')
    def make_unavailable(self, request, queryset):
        count = queryset.update(is_available=False)
        self.message_user(request, f'{count}件のアイテムを「利用不可」にしました。')
```

## 11. よくあるエラーと対処法

### エラー1: "You don't have permission to view or edit anything"

**原因**: ログインユーザーに権限がない

**対処法**:
```bash
# スーパーユーザーを作成
python manage.py createsuperuser
```

### エラー2: "ModuleNotFoundError: No module named 'items'"

**原因**: アプリがINSTALLED_APPSに登録されていない

**対処法**:
```python
# settings.py
INSTALLED_APPS = [
    # ...
    'items',  # 追加
]
```

### エラー3: モデルが管理画面に表示されない

**原因**: admin.pyでモデルが登録されていない

**対処法**:
```python
# items/admin.py
from django.contrib import admin
from .models import Item

admin.site.register(Item)
```

### エラー4: "CSRF verification failed"

**原因**: CSRFトークンの問題

**対処法**:
- ブラウザのCookieをクリア
- シークレットモードで再試行

## 12. 実践演習

### 演習1: ブログ記事の管理画面を作成

以下の要件で管理画面を設定してください：

1. Post モデル（title, content, is_published, created_at）を作成
2. 一覧に title, is_published, created_at を表示
3. is_published でフィルター可能
4. title と content で検索可能
5. is_published を一覧で直接編集可能

<details>
<summary>解答例</summary>

```python
# blog/models.py
from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
```

```python
# blog/admin.py
from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'is_published', 'created_at']
    list_filter = ['is_published', 'created_at']
    search_fields = ['title', 'content']
    list_editable = ['is_published']
    ordering = ['-created_at']
```

</details>

### 演習2: 一括公開・非公開アクションを追加

PostAdminに以下のカスタムアクションを追加してください：

1. 選択した記事を「公開」にする
2. 選択した記事を「非公開」にする

<details>
<summary>解答例</summary>

```python
# blog/admin.py
from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'is_published', 'created_at']
    list_filter = ['is_published', 'created_at']
    search_fields = ['title', 'content']
    list_editable = ['is_published']
    ordering = ['-created_at']
    actions = ['publish', 'unpublish']

    @admin.action(description='選択した記事を公開する')
    def publish(self, request, queryset):
        count = queryset.update(is_published=True)
        self.message_user(request, f'{count}件の記事を公開しました。')

    @admin.action(description='選択した記事を非公開にする')
    def unpublish(self, request, queryset):
        count = queryset.update(is_published=False)
        self.message_user(request, f'{count}件の記事を非公開にしました。')
```

</details>

## 次のステップ

Djangoの基礎チュートリアルは以上で完了です。次は以下のトピックに進みましょう：

- [JavaScript基礎](../04_javascript/01_es6_basics.md)
- [React基礎](../06_react/README.md)
- [フルスタック統合プロジェクト](../08_fullstack/README.md)

## 参考リソース

- [Django Admin公式ドキュメント](https://docs.djangoproject.com/ja/5.1/ref/contrib/admin/)
- [Django Admin Cookbook](https://books.agiliq.com/projects/django-admin-cookbook/)
- [Django ModelAdmin オプション一覧](https://docs.djangoproject.com/ja/5.1/ref/contrib/admin/#modeladmin-options)
