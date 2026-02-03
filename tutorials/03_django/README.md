# Django基礎

## 学習目標

- Djangoのプロジェクト構造を理解する
- ORMを使ったデータベース操作をマスターする
- Django REST Frameworkを使ったAPI開発ができるようになる
- Django Admin管理画面をカスタマイズできるようになる

## 概要

このセクションでは、Pythonのフルスタックフレームワーク Djangoを学びます。

## チュートリアル一覧

### 1. [Django入門：プロジェクト作成](01_django_intro.md)
- Djangoのインストール
- `django-admin startproject`でプロジェクト作成
- プロジェクト構造（settings.py, urls.py, wsgi.py）の理解
- `python manage.py runserver`で開発サーバーを起動

### 2. [Djangoモデルとデータベース](02_django_models.md)
- `models.Model`を継承したモデル定義
- フィールドタイプ（CharField, IntegerField, DateTimeField）
- `makemigrations`と`migrate`によるマイグレーション管理
- Django ORMを用いたCRUD操作

### 3. [Django REST Framework](03_django_rest_framework.md)
- Django REST Frameworkのインストールと設定
- Serializerの定義
- ViewSetとRouterを用いたAPI実装
- django-cors-headersによるCORS設定

### 4. [Django Admin管理画面](04_django_admin.md)
- `admin.site.register`でモデルを登録
- `list_display`, `search_fields`などのカスタマイズ
- `createsuperuser`でスーパーユーザーを作成
- カスタムアクションとインライン編集

## 前提知識

- Pythonの基本的な構文
- ターミナルでのコマンド実行
- REST APIの基本概念（GET, POST, PUT, DELETE）

## 推奨学習順序

1. Django入門 → 2. モデルとデータベース → 3. REST Framework → 4. Admin管理画面

## 参考リソース

- [Django公式ドキュメント](https://docs.djangoproject.com/)
- [Django REST Framework公式ドキュメント](https://www.django-rest-framework.org/)
