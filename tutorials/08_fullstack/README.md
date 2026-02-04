# フルスタック統合

## 学習目標

- バックエンドとフロントエンドを統合できる
- 認証機能を実装できる
- Canvas機能をフルスタックアプリに組み込める
- Docker Composeでフルスタックアプリを構築できる

## 概要

このセクションでは、これまで学んだ技術を統合して実践的なフルスタックアプリケーションを構築します。
FastAPIバックエンド、Reactフロントエンド、PostgreSQLデータベースを組み合わせた本格的なWebアプリケーションを作成します。

## チュートリアル一覧

| チュートリアル | 内容 | 前提知識 |
|--------------|------|---------|
| [01_fastapi_react.md](01_fastapi_react.md) | FastAPI + React連携の基礎、CORS設定、環境変数管理 | FastAPI基礎、React基礎 |
| [02_authentication.md](02_authentication.md) | JWT認証、ユーザー登録/ログイン、トークン管理 | 01_fastapi_react.md |
| [03_canvas_fullstack.md](03_canvas_fullstack.md) | Canvas描画、画像アップロード、ギャラリー機能 | 02_authentication.md、Canvas基礎 |
| [04_docker_fullstack.md](04_docker_fullstack.md) | Docker Compose、マルチステージビルド、本番環境構築 | 03_canvas_fullstack.md、Docker基礎 |

## 学習の流れ

```
1. FastAPI + React連携
   ↓
2. JWT認証機能追加
   ↓
3. Canvas機能統合
   ↓
4. Docker化
```

## このセクションで作成するもの

- **アイテム管理アプリ**: CRUD操作ができるWebアプリケーション
- **認証機能**: ユーザー登録、ログイン、ログアウト
- **Canvas描画アプリ**: ブラウザで描画し、サーバーに保存
- **画像ギャラリー**: 保存した画像の一覧表示とダウンロード

## 技術スタック

| レイヤー | 技術 |
|---------|------|
| フロントエンド | React / Vite |
| バックエンド | FastAPI / Python |
| データベース | PostgreSQL |
| 認証 | JWT (python-jose) |
| コンテナ | Docker / Docker Compose |
| Webサーバー | Nginx (本番環境) |

## 前提条件

以下のチュートリアルを完了していることを推奨します：

- [FastAPI基礎チュートリアル](../02_fastapi/)
- [React基礎チュートリアル](../06_react/)
- [Canvas APIチュートリアル](../05_canvas/)
- [Docker環境構築チュートリアル](../01_environment/02_docker_setup.md)
