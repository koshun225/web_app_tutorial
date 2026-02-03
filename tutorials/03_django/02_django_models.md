# Djangoモデルとデータベース

## 学習目標

- Djangoモデル（`models.Model`）の定義方法を理解する
- フィールドタイプ（CharField, IntegerField, DateTimeFieldなど）を使いこなす
- `makemigrations`と`migrate`でデータベースを管理できる
- Django ORM を用いたCRUD操作を実装できる

## 前提知識

- Django入門チュートリアルの内容（プロジェクト作成、アプリ作成）
- SQLの基本的な概念（テーブル、カラム、行）

## 1. DjangoのORMとは？

**ORM（Object-Relational Mapping）** は、Pythonのオブジェクトとデータベースのテーブルを自動的に変換する仕組みです。SQLを直接書かなくても、Pythonコードでデータベース操作が可能になります。

### ORMのメリット

| メリット | 説明 |
|----------|------|
| **SQL不要** | Pythonコードだけでデータベース操作が可能 |
| **データベース非依存** | SQLite、PostgreSQL、MySQLなどを同じコードで扱える |
| **セキュリティ** | SQLインジェクション対策が組み込み |
| **型安全** | Pythonの型システムでデータ整合性を保証 |
| **生産性** | 少ないコードでCRUD操作が可能 |

### ORMの概念図

```
Python Model (クラス)     <--->    Database Table
----------------------------------------
class Item(models.Model)  <--->    items テーブル
    name                  <--->    name カラム
    price                 <--->    price カラム
    created_at            <--->    created_at カラム

Item オブジェクト          <--->    テーブルの1行
```

## 2. モデルの定義

### 基本的なモデル

```python
# items/models.py
from django.db import models

class Item(models.Model):
    """アイテムモデル"""
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    price = models.IntegerField()
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
```

### コードの解説（行ごと）

```python
from django.db import models  # Djangoのモデル機能をインポート

class Item(models.Model):  # models.Modelを継承してモデルを定義
    """アイテムモデル"""  # docstring（モデルの説明）

    # CharField: 文字列フィールド（max_length必須）
    name = models.CharField(max_length=200)

    # TextField: 長いテキスト用フィールド
    # blank=True: フォームで空欄OK
    # null=True: データベースでNULLを許可
    description = models.TextField(blank=True, null=True)

    # IntegerField: 整数フィールド
    price = models.IntegerField()

    # BooleanField: 真偽値フィールド
    # default=True: デフォルト値を設定
    is_available = models.BooleanField(default=True)

    # DateTimeField: 日時フィールド
    # auto_now_add=True: 作成時に自動で現在日時を設定
    created_at = models.DateTimeField(auto_now_add=True)

    # auto_now=True: 更新時に自動で現在日時を設定
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name  # 管理画面やシェルでの表示名
```

## 3. 主要なフィールドタイプ

### 文字列・テキスト系

| フィールド | 説明 | 主なオプション |
|-----------|------|---------------|
| `CharField` | 短い文字列 | `max_length`（必須） |
| `TextField` | 長いテキスト | - |
| `EmailField` | メールアドレス | `max_length`（デフォルト254） |
| `URLField` | URL | `max_length`（デフォルト200） |
| `SlugField` | URLスラッグ | `max_length`, `unique` |

### 数値系

| フィールド | 説明 | 主なオプション |
|-----------|------|---------------|
| `IntegerField` | 整数 | - |
| `FloatField` | 浮動小数点 | - |
| `DecimalField` | 正確な小数 | `max_digits`, `decimal_places` |
| `PositiveIntegerField` | 正の整数のみ | - |

### 日付・時刻系

| フィールド | 説明 | 主なオプション |
|-----------|------|---------------|
| `DateField` | 日付 | `auto_now`, `auto_now_add` |
| `TimeField` | 時刻 | `auto_now`, `auto_now_add` |
| `DateTimeField` | 日時 | `auto_now`, `auto_now_add` |

### その他

| フィールド | 説明 | 主なオプション |
|-----------|------|---------------|
| `BooleanField` | 真偽値 | `default` |
| `FileField` | ファイル | `upload_to` |
| `ImageField` | 画像 | `upload_to` |
| `ForeignKey` | 外部キー（多対1） | `on_delete` |
| `ManyToManyField` | 多対多 | - |

### フィールドの共通オプション

```python
# 全フィールドで使用可能なオプション
name = models.CharField(
    max_length=200,
    null=True,        # データベースでNULLを許可
    blank=True,       # フォームで空欄を許可
    default='名無し', # デフォルト値
    unique=True,      # 一意制約
    db_index=True,    # インデックス作成
    verbose_name='商品名',  # 管理画面での表示名
    help_text='商品の名前を入力してください',  # 説明文
)
```

## 4. マイグレーション（makemigrations / migrate）

### マイグレーションとは？

マイグレーションは、モデルの変更をデータベースに反映する仕組みです。

```
models.py の変更
       ↓
makemigrations (マイグレーションファイル生成)
       ↓
migrate (データベースに適用)
```

### マイグレーションの実行

#### 1. マイグレーションファイルの生成

```bash
python manage.py makemigrations
```

出力例：

```
Migrations for 'items':
  items/migrations/0001_initial.py
    - Create model Item
```

#### 2. マイグレーションの適用

```bash
python manage.py migrate
```

出力例：

```
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, items, sessions
Running migrations:
  Applying items.0001_initial... OK
```

### マイグレーションの確認

```bash
# マイグレーション状態を表示
python manage.py showmigrations

# 出力例:
# items
#  [X] 0001_initial  # [X]は適用済み
```

### マイグレーションファイルの内容

```python
# items/migrations/0001_initial.py（自動生成）
from django.db import migrations, models

class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='Item',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=200)),
                ('description', models.TextField(blank=True, null=True)),
                ('price', models.IntegerField()),
                ('is_available', models.BooleanField(default=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
        ),
    ]
```

### モデル変更時のマイグレーション

```python
# items/models.py（フィールドを追加）
class Item(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    price = models.IntegerField()
    is_available = models.BooleanField(default=True)
    category = models.CharField(max_length=100, default='未分類')  # 新規追加
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
```

```bash
python manage.py makemigrations
# 出力:
#   - Add field category to item

python manage.py migrate
# データベースにcategoryカラムが追加される
```

## 5. Django ORM によるCRUD操作

### Djangoシェルの起動

```bash
python manage.py shell
```

### Create（作成）

```python
# 方法1: save()メソッド
from items.models import Item

item = Item(name="商品A", price=1000)
item.save()

# 方法2: create()メソッド（推奨）
item = Item.objects.create(name="商品B", price=2000)

# 方法3: get_or_create()（存在しない場合のみ作成）
item, created = Item.objects.get_or_create(
    name="商品C",
    defaults={"price": 3000}
)
print(created)  # True: 新規作成、False: 既存取得
```

### Read（取得）

```python
# 全件取得
items = Item.objects.all()
print(items)  # <QuerySet [<Item: 商品A>, <Item: 商品B>]>

# 1件取得（主キーで）
item = Item.objects.get(id=1)
print(item.name)  # "商品A"

# フィルタリング
cheap_items = Item.objects.filter(price__lte=1000)  # 1000円以下
expensive_items = Item.objects.filter(price__gte=2000)  # 2000円以上
available_items = Item.objects.filter(is_available=True)

# 除外
not_available = Item.objects.exclude(is_available=True)

# 複数条件（AND）
items = Item.objects.filter(price__gte=1000, is_available=True)

# 順序指定
items = Item.objects.order_by('price')  # 昇順
items = Item.objects.order_by('-price')  # 降順

# 最初の1件
item = Item.objects.first()

# 最後の1件
item = Item.objects.last()

# 件数
count = Item.objects.count()
```

### フィルタリングのルックアップ

```python
# 完全一致
Item.objects.filter(name='商品A')

# 部分一致（大文字小文字区別）
Item.objects.filter(name__contains='商品')

# 部分一致（大文字小文字無視）
Item.objects.filter(name__icontains='商品')

# 前方一致
Item.objects.filter(name__startswith='商品')

# 後方一致
Item.objects.filter(name__endswith='A')

# 範囲指定
Item.objects.filter(price__range=(1000, 3000))

# IN句
Item.objects.filter(id__in=[1, 2, 3])

# NULLチェック
Item.objects.filter(description__isnull=True)

# 日付比較
from datetime import date
Item.objects.filter(created_at__date=date.today())
Item.objects.filter(created_at__year=2026)
```

### Update（更新）

```python
# 方法1: インスタンスを取得して更新
item = Item.objects.get(id=1)
item.price = 1500
item.save()

# 方法2: update()メソッド（一括更新）
Item.objects.filter(is_available=False).update(price=0)

# 方法3: 特定フィールドのみ保存
item = Item.objects.get(id=1)
item.price = 1500
item.save(update_fields=['price'])  # priceのみ更新
```

### Delete（削除）

```python
# 方法1: インスタンスを削除
item = Item.objects.get(id=1)
item.delete()

# 方法2: 一括削除
Item.objects.filter(is_available=False).delete()

# 全件削除（注意！）
Item.objects.all().delete()
```

## 6. リレーション（関連）

### 外部キー（多対1）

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
    # 多対1のリレーション
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,  # カテゴリ削除時にアイテムも削除
        related_name='items'       # 逆参照用の名前
    )

    def __str__(self):
        return self.name
```

```python
# 使用例
category = Category.objects.create(name="食品")
item = Item.objects.create(name="りんご", price=100, category=category)

# 正参照（アイテム → カテゴリ）
print(item.category.name)  # "食品"

# 逆参照（カテゴリ → アイテム）
print(category.items.all())  # <QuerySet [<Item: りんご>]>
```

### on_deleteオプション

| オプション | 説明 |
|-----------|------|
| `CASCADE` | 親削除時に子も削除 |
| `PROTECT` | 親削除を防止（IntegrityError） |
| `SET_NULL` | 親削除時にNULLを設定（`null=True`必要） |
| `SET_DEFAULT` | 親削除時にデフォルト値を設定 |
| `DO_NOTHING` | 何もしない（データベース制約に依存） |

### 多対多

```python
# items/models.py
class Tag(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Item(models.Model):
    name = models.CharField(max_length=200)
    price = models.IntegerField()
    tags = models.ManyToManyField(Tag, related_name='items')

    def __str__(self):
        return self.name
```

```python
# 使用例
tag1 = Tag.objects.create(name="セール")
tag2 = Tag.objects.create(name="新商品")
item = Item.objects.create(name="商品A", price=1000)

# タグを追加
item.tags.add(tag1, tag2)

# タグを取得
print(item.tags.all())  # <QuerySet [<Tag: セール>, <Tag: 新商品>]>

# タグから商品を取得
print(tag1.items.all())  # <QuerySet [<Item: 商品A>]>

# タグを削除
item.tags.remove(tag1)
```

## 7. クエリの最適化

### N+1問題と解決策

```python
# N+1問題（非効率）
items = Item.objects.all()
for item in items:
    print(item.category.name)  # 各アイテムでSQLが実行される

# select_related（外部キー用）
items = Item.objects.select_related('category').all()
for item in items:
    print(item.category.name)  # 1回のSQLで取得済み

# prefetch_related（多対多用）
items = Item.objects.prefetch_related('tags').all()
for item in items:
    print(item.tags.all())  # 2回のSQLで取得済み
```

### 生SQLの実行（必要な場合のみ）

```python
from django.db import connection

# 生SQL実行
with connection.cursor() as cursor:
    cursor.execute("SELECT * FROM items_item WHERE price > %s", [1000])
    rows = cursor.fetchall()
```

## 8. よくあるエラーと対処法

### エラー1: "No migrations to apply"

**原因**: マイグレーションが既に適用されている

**対処法**:
```bash
# マイグレーション状態を確認
python manage.py showmigrations
```

### エラー2: "UNIQUE constraint failed"

**原因**: 一意制約に違反するデータを挿入しようとした

**対処法**:
```python
# get_or_create を使用
item, created = Item.objects.get_or_create(
    name="商品A",
    defaults={"price": 1000}
)
```

### エラー3: "Item matching query does not exist"

**原因**: `get()`で存在しないレコードを取得しようとした

**対処法**:
```python
# 方法1: filter().first() を使用
item = Item.objects.filter(id=999).first()  # 存在しない場合はNone

# 方法2: get_object_or_404 を使用（ビューで）
from django.shortcuts import get_object_or_404
item = get_object_or_404(Item, id=999)  # 404エラーを返す

# 方法3: try-except
try:
    item = Item.objects.get(id=999)
except Item.DoesNotExist:
    item = None
```

### エラー4: "Field 'xxx' doesn't have a default value"

**原因**: NOT NULL制約のフィールドに値を指定していない

**対処法**:
```python
# モデルにデフォルト値を設定
class Item(models.Model):
    name = models.CharField(max_length=200, default='名無し')
    # または
    name = models.CharField(max_length=200, blank=True, null=True)
```

## 9. 実践演習

### 演習1: ブログ記事モデルを作成

以下の要件でブログ記事モデルを作成してください：

- タイトル（最大200文字）
- 本文（長いテキスト）
- 公開フラグ（デフォルトFalse）
- 作成日時（自動設定）
- 更新日時（自動設定）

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
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
```

```bash
python manage.py makemigrations
python manage.py migrate
```

</details>

### 演習2: ORMを使ったCRUD操作

Djangoシェルで以下の操作を実行してください：

1. 3件の記事を作成
2. 公開フラグがTrueの記事のみ取得
3. 最初の記事のタイトルを変更
4. 最後の記事を削除

<details>
<summary>解答例</summary>

```python
# python manage.py shell

from blog.models import Post

# 1. 3件の記事を作成
Post.objects.create(title="記事1", content="内容1", is_published=True)
Post.objects.create(title="記事2", content="内容2", is_published=False)
Post.objects.create(title="記事3", content="内容3", is_published=True)

# 2. 公開フラグがTrueの記事のみ取得
published_posts = Post.objects.filter(is_published=True)
print(published_posts)

# 3. 最初の記事のタイトルを変更
first_post = Post.objects.first()
first_post.title = "更新された記事1"
first_post.save()

# 4. 最後の記事を削除
last_post = Post.objects.last()
last_post.delete()
```

</details>

## 次のステップ

次のチュートリアルでは、Django REST Frameworkを使ったAPI開発を学びます：
- [Django REST Framework](03_django_rest_framework.md)

## 参考リソース

- [Djangoモデル公式ドキュメント](https://docs.djangoproject.com/ja/5.1/topics/db/models/)
- [Djangoクエリセット公式ドキュメント](https://docs.djangoproject.com/ja/5.1/ref/models/querysets/)
- [Djangoフィールドリファレンス](https://docs.djangoproject.com/ja/5.1/ref/models/fields/)
