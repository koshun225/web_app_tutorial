# Implementation Plan

## Overview
本実装計画は、webapp-tutorialフィーチャーの技術設計を実行可能なタスクに分解する。各タスクは、Python経験者向けのフルスタックWeb開発学習教材システムの構築に必要な実装作業を定義する。

## Task List

### Phase 1: プロジェクト基盤とデータモデル

- [ ] 1. (P) データベーススキーマとモデル実装
- [ ] 1.1 (P) Userモデルとデータベーステーブルを作成する
  - ユーザー登録・認証に必要なフィールド（id, email, username, password_hash, is_active, created_at）を定義
  - メールアドレスのユニーク制約とインデックスを設定
  - パスワードハッシュ化処理（bcrypt）を実装
  - _Requirements: 8.2_
  - _Contracts: User Model (design.md Data Models)_

- [ ] 1.2 (P) Tutorialモデルとデータベーステーブルを作成する
  - チュートリアルメタデータ（id, title, level, category, estimated_minutes, created_at）を定義
  - levelとcategoryのenum制約（beginner/intermediate/advanced、backend/frontend/fullstack/tools）を設定
  - レベルとカテゴリのインデックスを作成
  - _Requirements: 1.1, 1.4_
  - _Contracts: Tutorial Model (design.md Data Models)_

- [ ] 1.3 (P) Progressモデルとデータベーステーブルを作成する
  - 進捗管理フィールド（id, user_id, tutorial_id, status, progress_percent, started_at, completed_at）を定義
  - 外部キー制約（User, Tutorial）とカスケード削除を設定
  - (user_id, tutorial_id)のユニーク制約とインデックスを作成
  - statusのenum制約（not_started/in_progress/completed）とprogress_percentの範囲チェック（0-100）を実装
  - _Requirements: 1.3_
  - _Contracts: Progress Model (design.md Data Models)_

- [ ] 1.4 (P) ContentモデルとTutorialPrerequisiteテーブルを作成する
  - Contentテーブル（id, tutorial_id, markdown_path, code_samples_path, metadata）を定義
  - TutorialPrerequisiteテーブル（tutorial_id, prerequisite_id）で前提条件の多対多関係を実装
  - 外部キー制約と参照整合性を設定
  - _Requirements: 1.2, 1.4_
  - _Contracts: Content Model, TutorialPrerequisite (design.md Data Models)_

- [ ] 1.5 データベースマイグレーションスクリプトを作成する
  - SQLiteおよびPostgreSQL対応のマイグレーションファイルを生成
  - テーブル作成、インデックス、制約の順序を定義
  - ロールバック用のダウンマイグレーションを実装
  - _Requirements: 3.6_

### Phase 2: FastAPIバックエンド基礎実装

- [ ] 2. (P) FastAPI基本プロジェクト構成とCRUD API実装
- [ ] 2.1 (P) FastAPIプロジェクトのセットアップとエントリーポイントを作成する
  - FastAPI依存関係（fastapi, uvicorn, pydantic, sqlalchemy）のインストール設定
  - アプリケーションエントリーポイント（main.py）とルーター構成を実装
  - CORSミドルウェアを設定（開発環境用localhost許可）
  - Swagger UI自動ドキュメント生成を有効化
  - _Requirements: 2.1, 2.5_
  - _Contracts: FastAPI Backend (design.md Components)_

- [ ] 2.2 Pydanticモデルとバリデーションスキーマを定義する
  - ItemCreate, ItemUpdate, Item, ErrorResponseのPydanticモデルを実装
  - フィールドバリデーション（email形式、非負数、文字列長制限）を設定
  - カスタムバリデーター（パスワード強度チェック等）を実装
  - _Requirements: 2.4_
  - _Contracts: Service Interface (design.md FastAPI Backend)_

- [ ] 2.3 FastAPI CRUDエンドポイント（Items API）を実装する
  - POST /api/items（作成）、GET /api/items/{id}（取得）、GET /api/items（一覧）、PUT /api/items/{id}（更新）、DELETE /api/items/{id}（削除）を実装
  - SQLAlchemyセッション管理とDependency Injectionを設定
  - HTTPエラーハンドリング（400, 404, 500）とエラーレスポンス形式を統一
  - _Requirements: 2.2_
  - _Contracts: API Contract (design.md FastAPI Backend)_

- [ ] 2.4 非同期処理（async/await）の実装例を追加する
  - 非同期データベースクエリ（asyncpg経由）のサンプルを実装
  - async/awaitパターンのCRUDメソッドを作成
  - 並行処理の利点と注意点を示すコード例を追加
  - _Requirements: 2.3_

- [ ] 2.5* FastAPI CRUDエンドポイントの単体テストを作成する
  - TestClientを用いた各エンドポイント（POST, GET, PUT, DELETE）のテストケースを実装
  - Pydanticバリデーションエラー、404エラーのテストを追加
  - モックデータベースを用いた独立テスト環境を構築
  - _Requirements: 2.2, 2.4_

### Phase 3: Djangoバックエンド基礎実装

- [ ] 3. (P) Djangoプロジェクト構成とDjango REST Framework統合
- [ ] 3.1 (P) Djangoプロジェクトとアプリケーションを作成する
  - Djangoプロジェクト初期化（django-admin startproject）とsettings.py設定
  - ItemアプリケーションとDjango REST Framework依存関係をインストール
  - django-cors-headersを追加しCORS設定を実装
  - _Requirements: 3.1, 8.3_
  - _Contracts: Django Backend (design.md Components)_

- [ ] 3.2 DjangoモデルとORM定義を実装する
  - Itemモデル（name, description, price, created_at）をmodels.pyに定義
  - フィールドバリデーション（max_length, DecimalField精度）を設定
  - __str__メソッドと管理画面表示のカスタマイズを実装
  - _Requirements: 3.2_
  - _Contracts: Service Interface (design.md Django Backend)_

- [ ] 3.3 マイグレーションファイルを生成し適用する
  - makemigrationsコマンドでマイグレーションファイルを生成
  - migrateコマンドでデータベーススキーマを作成
  - マイグレーションの順序とロールバック手順を確認
  - _Requirements: 3.6_

- [ ] 3.4 Django REST FrameworkのSerializerを定義する
  - ItemSerializerを実装（ModelSerializerベース）
  - 読み取り専用フィールド（id, created_at）とバリデーションルールを設定
  - カスタムバリデーター（フィールド間検証）を追加
  - _Requirements: 3.4_
  - _Contracts: Service Interface (design.md Django Backend)_

- [ ] 3.5 Django REST FrameworkのViewSetとルーターを実装する
  - ItemViewSet（ModelViewSetベース）でCRUD操作を実装
  - routers.DefaultRouterで自動URLパターン生成を設定
  - N+1クエリ対策（select_related/prefetch_related）を適用
  - _Requirements: 3.3, 3.4_
  - _Contracts: API Contract (design.md Django Backend)_

- [ ] 3.6 Django Admin管理画面をカスタマイズする
  - ItemAdmin設定でリスト表示フィールドを指定
  - 検索機能とフィルター機能を追加
  - 管理画面でのインライン編集を有効化
  - _Requirements: 3.5_

- [ ] 3.7* Django REST Framework APIの統合テストを作成する
  - APITestCaseを用いた各エンドポイント（POST, GET, PUT, DELETE）のテストを実装
  - Serializerバリデーションと404エラーのテストを追加
  - テストデータベース（SQLite）を用いた独立テスト環境を構築
  - _Requirements: 3.3, 3.4_

### Phase 4: 進捗管理サービスとAPI実装

- [ ] 4. 進捗追跡サービスとチュートリアル推奨ロジック実装
- [ ] 4.1 Progress Tracking Serviceの基本ロジックを実装する
  - 進捗状況更新メソッド（update_progress）を実装
  - ユーザー全体の進捗取得メソッド（get_user_progress）を実装
  - 進捗率計算ロジック（完了数/全体数 * 100）を実装
  - _Requirements: 1.3_
  - _Contracts: ProgressService (design.md Progress Tracking Service)_

- [ ] 4.2 前提条件チェックと次の推奨チュートリアルロジックを実装する
  - check_prerequisitesメソッドで未完了の前提チュートリアルを検証
  - get_next_tutorialメソッドで学習レベルと完了状況に基づく推奨チュートリアルを取得
  - 初級→中級→上級の段階的解放ロジックを実装
  - _Requirements: 1.2, 1.3_
  - _Contracts: ProgressService (design.md Progress Tracking Service)_

- [ ] 4.3 Progress API エンドポイント（FastAPI/Django）を実装する
  - POST /api/progress（進捗更新）、GET /api/progress/{user_id}（進捗取得）、GET /api/progress/{user_id}/next（次の推奨取得）を実装
  - 前提条件未達の場合は403 Forbiddenエラーを返却
  - 冪等性保証（同一進捗の重複更新を防止）を実装
  - _Requirements: 1.3_
  - _Contracts: API Contract (design.md Progress Tracking Service)_

- [ ] 4.4* 進捗管理サービスの単体・統合テストを作成する
  - 進捗更新、前提条件チェック、次のチュートリアル推奨のテストケースを実装
  - 複数デバイス同時更新の競合テスト（楽観的ロック検証）を追加
  - 前提条件未達時の403エラーテストを実装
  - _Requirements: 1.2, 1.3_

### Phase 5: 認証・認可モジュール実装

- [ ] 5. 認証・認可サービスとJWT実装
- [ ] 5.1 ユーザー登録機能を実装する
  - POST /api/auth/registerエンドポイントを実装
  - パスワードハッシュ化（bcrypt cost factor 12）を適用
  - メールアドレス重複チェックと409 Conflictエラーを実装
  - パスワード強度バリデーション（8文字以上、大文字小文字数字含む）を追加
  - _Requirements: 8.2_
  - _Contracts: AuthService (design.md Auth Module)_

- [ ] 5.2 JWT認証ログイン機能を実装する
  - POST /api/auth/loginエンドポイントを実装
  - メール/パスワード検証とJWTトークン生成（HS256署名）を実装
  - アクセストークン（1時間有効期限）とリフレッシュトークン（7日間）を発行
  - 認証失敗時は401 Unauthorizedエラーを返却
  - _Requirements: 8.2_
  - _Contracts: API Contract (design.md Auth Module)_

- [ ] 5.3 JWT検証とユーザー取得ミドルウェアを実装する
  - GET /api/auth/meエンドポイントでJWTトークンから現在ユーザーを取得
  - Dependency Injection（FastAPI）またはMiddleware（Django）でJWT検証を実装
  - トークン期限切れと無効トークンのエラーハンドリングを追加
  - _Requirements: 8.2_
  - _Contracts: AuthService (design.md Auth Module)_

- [ ] 5.4* 認証APIの統合テストを作成する
  - ユーザー登録、ログイン、トークン検証、ログアウトのテストケースを実装
  - パスワード強度バリデーション、重複メール、無効トークンのエラーテストを追加
  - JWT秘密鍵のセキュリティテスト（環境変数管理確認）を実施
  - _Requirements: 8.2_

### Phase 6: JavaScript基礎チュートリアルコンテンツ作成

- [ ] 6. (P) JavaScript基礎チュートリアルMarkdownドキュメント作成
- [ ] 6.1 (P) ES6+構文チュートリアルを作成する
  - let/const、アロー関数、分割代入、テンプレートリテラルのコード例と解説を記述
  - 各構文の実用例とよくあるエラーを追加
  - _Requirements: 4.1_
  - _Contracts: Tutorial Content Module (design.md Content Layer)_

- [ ] 6.2 (P) 配列メソッドと非同期処理チュートリアルを作成する
  - map, filter, reduceの実践例（データ変換、フィルタリング、集計）を記述
  - Promise、async/awaitの基本パターンとエラーハンドリングを解説
  - fetch APIを用いたデータ取得例を追加
  - _Requirements: 4.2, 4.3_

- [ ] 6.3 (P) モジュールシステムとDOM操作チュートリアルを作成する
  - import/exportの基本構文とnamed/default exportの違いを解説
  - querySelector、addEventListener等の基本DOM操作例を記述
  - イベント処理とコールバック関数の概念図を追加
  - _Requirements: 4.4, 4.5, 4.6_

### Phase 7: Canvas APIチュートリアルコンテンツと実装例作成

- [ ] 7. (P) Canvas APIチュートリアルと実装例作成
- [ ] 7.1 (P) Canvas基本セットアップとチュートリアルを作成する
  - HTML Canvasのセットアップ方法（width/height属性設定）を解説
  - 基本図形（矩形、円、線）の描画メソッド（fillRect, arc, lineTo）のコード例を記述
  - 画像読み込みとCanvas表示の実装例を追加
  - _Requirements: 5.1, 5.2, 5.3_
  - _Contracts: Tutorial Content Module (design.md Content Layer)_

- [ ] 7.2 (P) インタラクティブ描画チュートリアルとサンプルコードを作成する
  - マウスイベント（mousedown, mousemove, mouseup）の実装例を記述
  - getBoundingClientRect()による座標変換のコード例を追加
  - 座標変換とスタイル設定（strokeStyle, lineWidth）の解説を記述
  - _Requirements: 5.4, 5.5_

- [ ] 7.3 (P) Canvas画像エクスポートとアニメーションチュートリアルを作成する
  - toDataURL/toBlobによる画像エクスポートの実装例を記述
  - requestAnimationFrameを用いたアニメーションループのコード例を追加
  - パフォーマンス最適化（部分再描画、レイヤー分離）のベストプラクティスを解説
  - _Requirements: 5.6, 5.7_

### Phase 8: React基礎実装とチュートリアル作成

- [ ] 8. Reactプロジェクトセットアップと基礎コンポーネント実装
- [ ] 8.1 Reactプロジェクト（Vite）のセットアップチュートリアルを作成する
  - Viteを用いたReactプロジェクト作成手順を記述
  - package.json、vite.config.jsの設定解説を追加
  - プロジェクトディレクトリ構造（src/, public/, components/）を説明
  - _Requirements: 6.1_
  - _Contracts: React Components (design.md Frontend Layer)_

- [ ] 8.2 Reactコンポーネント基礎とJSXチュートリアルを作成する
  - 関数コンポーネントの基本構文とJSX記法を解説
  - Props（propsの受け渡し、children）の実装例を記述
  - コンポーネント分割と再利用の原則を示すサンプルコードを追加
  - _Requirements: 6.2, 6.6_

- [ ] 8.3 React Hooksの実装例とチュートリアルを作成する
  - useState（状態管理）とuseEffect（副作用処理）の基本パターンを解説
  - useRefを用いたDOM要素参照の実装例を追加
  - カスタムフック（useForm）の作成例を記述
  - _Requirements: 6.3, 6.4_

- [ ] 8.4 イベントハンドリングとフォーム処理の実装例を作成する
  - onClick, onChange等のイベントハンドラー実装を解説
  - フォームバリデーションとエラー表示の実装例を記述
  - APIデータ取得（fetch/axios）とReact表示の統合例を追加
  - _Requirements: 6.5, 6.7_

- [ ] 8.5* React基礎コンポーネントの単体テストを作成する
  - React Testing Libraryを用いたコンポーネントレンダリングテストを実装
  - useState/useEffectの動作検証テストを追加
  - イベントハンドラーとフォーム送信のテストケースを実装
  - _Requirements: 6.3, 6.4, 6.5_

### Phase 9: React Canvas Component実装

- [ ] 9. React Canvasコンポーネント実装
- [ ] 9.1 React CanvasコンポーネントのuseRefとuseState統合を実装する
  - useRefでcanvas要素を取得し、useEffectでCanvasコンテキスト初期化
  - useStateで描画状態（isDrawing, currentTool, strokeColor, lineWidth, coordinates）を管理
  - BaseUIPanelPropsインターフェースを定義（width, height, onExport）
  - _Requirements: 5.1, 5.4_
  - _Contracts: React Canvas Component (design.md Frontend Layer)_

- [ ] 9.2 マウスイベントハンドラーと描画ロジックを実装する
  - handleMouseDown, handleMouseMove, handleMouseUpで座標取得と描画処理
  - getBoundingClientRect()によるCanvas座標系変換を実装
  - 基本図形描画メソッド（drawRectangle, drawCircle, drawLine）を追加
  - _Requirements: 5.2, 5.4, 5.5_

- [ ] 9.3 Canvas画像エクスポートとクリア機能を実装する
  - exportImageメソッドでtoDataURL()を呼び出しBase64画像データを取得
  - onExportコールバックで親コンポーネントに画像データを通知
  - clearCanvasメソッドでcanvas全体をクリア
  - _Requirements: 5.6_

- [ ] 9.4* React Canvas Componentのインタラクションテストを作成する
  - マウスイベント（mousedown, mousemove, mouseup）のシミュレーションテストを実装
  - 描画状態（isDrawing, coordinates）の遷移検証テストを追加
  - 画像エクスポート機能のテストケースを実装
  - _Requirements: 5.4, 5.6_

### Phase 10: Next.jsプロジェクト構成とApp Router実装

- [ ] 10. Next.js App Routerプロジェクト構成とSSR/SSG実装
- [ ] 10.1 Next.jsプロジェクトのセットアップチュートリアルを作成する
  - create-next-appを用いたプロジェクト作成手順を記述
  - App Routerディレクトリ構造（app/, layout.tsx, page.tsx）を解説
  - next.config.jsとTypeScript設定を説明
  - _Requirements: 7.1_
  - _Contracts: Next.js App (design.md Frontend Layer)_

- [ ] 10.2 App Routerのファイルルーティング実装例を作成する
  - 静的ルート（/dashboard）と動的ルート（/tutorials/[id]）の実装例を記述
  - layout.tsx（Root Layout、nested layouts）の役割を解説
  - loading.tsx、error.tsx等のspecial filesの使用方法を追加
  - _Requirements: 7.2_

- [ ] 10.3 React Server Components（RSC）とClient Componentsの実装例を作成する
  - Server Componentsでのデータフェッチ（async component）を実装
  - 'use client'ディレクティブによるClient Componentsの定義を解説
  - RSCとClient Componentsの使い分け基準を記述
  - _Requirements: 7.3_

- [ ] 10.4 SSR/SSG/CSRのレンダリング方式チュートリアルを作成する
  - SSR（Server Side Rendering）の実装例（dynamic page）を記述
  - SSG（Static Site Generation）の実装例（generateStaticParams）を追加
  - ISR（Incremental Static Regeneration）とrevalidateの設定を解説
  - _Requirements: 7.3, 7.6_

- [ ] 10.5 Next.js API RoutesとServer Actions実装例を作成する
  - API Routes（/app/api/tutorials/route.ts）の実装例を記述
  - Server Actionsによるサーバーサイドロジック実行（'use server'）を解説
  - revalidatePathによるキャッシュ更新の実装例を追加
  - _Requirements: 7.4_

- [ ] 10.6 next/imageと画像最適化チュートリアルを作成する
  - next/imageコンポーネントの基本使用方法を解説
  - width/height指定と自動最適化の動作を記述
  - メタデータ管理（Metadata API）の実装例を追加
  - _Requirements: 7.5_

### Phase 11: Next.jsフロントエンド統合とチュートリアル一覧表示

- [ ] 11. Next.jsフロントエンドとバックエンドAPI統合
- [ ] 11.1 チュートリアルコンテンツのMarkdown読み込みとレンダリングを実装する
  - next-mdx-remoteまたはremarkでMarkdownファイルを読み込み
  - Frontmatterパース（title, level, prerequisites, estimated_time）を実装
  - MarkdownをReactコンポーネントに変換してレンダリング
  - _Requirements: 1.4, 1.5, 11.1_
  - _Contracts: Next.js App, Tutorial Content Module (design.md)_

- [ ] 11.2 チュートリアル一覧ページ（SSG）を実装する
  - /tutorialsページでチュートリアル一覧をSSGで生成
  - バックエンドAPI（GET /api/tutorials）からメタデータを取得
  - 初級・中級・上級のフィルタリング機能を追加
  - _Requirements: 1.1, 1.4_

- [ ] 11.3 チュートリアル詳細ページ（動的ルート）を実装する
  - /tutorials/[id]ページでSSRまたはSSGで詳細を表示
  - Markdownコンテンツ本文とコードサンプルをレンダリング
  - 前提知識と学習目標を表示
  - _Requirements: 1.2, 1.4, 11.4_

- [ ] 11.4 ユーザー進捗ダッシュボードページを実装する
  - /dashboardページでユーザーの学習進捗を表示（RSC）
  - バックエンドAPI（GET /api/progress/{user_id}）から進捗データを取得
  - 完了率、現在のレベル、次の推奨チュートリアルを表示
  - _Requirements: 1.3_

### Phase 12: フルスタック統合とCORS設定

- [ ] 12. フルスタック統合機能の実装
- [ ] 12.1 フロントエンドからバックエンドAPIへの接続を実装する
  - API Client（fetch/axios）の設定と環境変数管理（NEXT_PUBLIC_API_URL）を実装
  - Server ActionsからバックエンドAPIを呼び出すロジックを追加
  - エラーハンドリング（401, 403, 500）とリトライロジックを実装
  - _Requirements: 8.1_
  - _Contracts: Integration Layer (design.md)_

- [ ] 12.2 CORS設定の検証と調整を実施する
  - FastAPI CORSMiddlewareとdjango-cors-headersの設定を確認
  - 開発環境（localhost:3000 ↔ localhost:8000）でのPreflight（OPTIONS）リクエスト動作を検証
  - 本番環境向けのリバースプロキシ構成ガイドを追加
  - _Requirements: 2.5, 8.3_
  - _Contracts: CORS Configuration (design.md Integration Layer)_

- [ ] 12.3 認証フローのフロントエンド統合を実装する
  - ログインページ（/login）とJWTトークン保存（localStorage/Cookie）を実装
  - 認証ミドルウェア（Next.js middleware.ts）で保護ルートを設定
  - JWTトークンをAPIリクエストヘッダー（Authorization: Bearer）に付与
  - _Requirements: 8.2_

- [ ] 12.4 Canvas機能をNext.jsに統合しフルスタックデモを実装する
  - React Canvas ComponentをNext.jsページ（/canvas-demo）に統合
  - Canvas画像エクスポート後、バックエンドAPI（POST /api/canvas-images）にアップロード
  - アップロード画像の一覧表示機能を追加
  - _Requirements: 8.5_

- [ ] 12.5* フルスタック統合のE2Eテストを作成する
  - Playwright/Cypressで新規登録→ログイン→チュートリアル閲覧→進捗報告のE2Eテストを実装
  - Canvas描画→エクスポート→アップロードのE2Eテストを追加
  - CORS設定とPreflight処理の動作確認テストを実施
  - _Requirements: 8.1, 8.5_

### Phase 13: 開発環境とツールチュートリアル作成

- [ ] 13. (P) 開発環境セットアップチュートリアル作成
- [ ] 13.1 (P) Node.jsとPython環境構築チュートリアルを作成する
  - Node.jsインストール方法とnpm/yarn/pnpmの使い分けを解説
  - Python仮想環境（venv/virtualenv）の作成と有効化手順を記述
  - pip/poetryを用いたパッケージ管理のベストプラクティスを追加
  - _Requirements: 9.1, 9.2_
  - _Contracts: Tutorial Content Module (design.md Content Layer)_

- [ ] 13.2 (P) Gitバージョン管理とブラウザ開発者ツールチュートリアルを作成する
  - Git基本コマンド（init, add, commit, push, pull, branch, merge）を解説
  - .gitignoreファイルの設定例を追加
  - ブラウザ開発者ツール（Elements, Console, Network, Sources）の使用方法を記述
  - _Requirements: 9.3, 9.4_

- [ ] 13.3 (P) ESLint/Prettierとコード品質ツールチュートリアルを作成する
  - ESLint設定ファイル（.eslintrc.json）の作成と推奨ルールを記述
  - Prettier設定（.prettierrc）とVSCode統合を解説
  - 環境変数管理（.envファイル）とdotenv使用方法を追加
  - _Requirements: 9.5, 9.6_

### Phase 14: コード品質評価チュートリアル作成

- [ ] 14. (P) コード品質とベストプラクティスチュートリアル作成
- [ ] 14.1 (P) 可読性とアンチパターンチュートリアルを作成する
  - 命名規則（変数名、関数名、クラス名）のベストプラクティスを解説
  - 関数の責任分離とSingle Responsibility Principleの実例を記述
  - 一般的なアンチパターン（マジックナンバー、深いネスト、グローバル変数乱用）と改善方法を追加
  - _Requirements: 10.1, 10.2_
  - _Contracts: Tutorial Content Module (design.md Content Layer)_

- [ ] 14.2 (P) セキュリティとエラーハンドリングチュートリアルを作成する
  - XSS、CSRF、SQLインジェクション対策の基本を解説
  - パスワードハッシュ化、JWT管理のベストプラクティスを記述
  - try-catchブロック、エラーログ出力、ユーザー向けエラーメッセージの実装例を追加
  - _Requirements: 10.3, 10.4_

- [ ] 14.3 (P) パフォーマンスとテストチュートリアルを作成する
  - パフォーマンス最適化（データベースクエリ最適化、キャッシング、遅延ロード）の基本を解説
  - 単体テスト（pytest, jest）と統合テストの概念を記述
  - AIコードレビューのチェックリスト（セキュリティ、保守性、効率性）を追加
  - _Requirements: 10.5, 10.6, 10.7_

### Phase 15: ドキュメンテーションとリソースリンク追加

- [ ] 15. (P) 全チュートリアルのドキュメント品質向上
- [ ] 15.1 (P) コード例の行ごと解説とコメントを追加する
  - 各チュートリアルのコードブロックに行ごとのコメント解説を追加
  - 複雑なロジックには概念図（Mermaidシーケンス図、フローチャート）を挿入
  - _Requirements: 11.1, 11.4_
  - _Contracts: Tutorial Content Module (design.md Content Layer)_

- [ ] 15.2 (P) よくあるエラーとトラブルシューティングセクションを追加する
  - 各チュートリアルに「よくあるエラー」セクションを追加
  - エラーメッセージと解決方法を具体的に記述
  - トラブルシューティングフローチャートを挿入
  - _Requirements: 11.2_

- [ ] 15.3 (P) 公式ドキュメントと追加学習リソースリンクを追加する
  - FastAPI、Django、React、Next.js、Canvas APIの公式ドキュメントリンクを各チュートリアルに追加
  - 関連ブログ記事、Stack Overflowのよくある質問リンクを追加
  - 次のステップ推奨と関連チュートリアルへのリンクを挿入
  - _Requirements: 11.3_

- [ ] 15.4 (P) 動作確認手順とまとめセクションを追加する
  - 各チュートリアルに「動作確認」セクション（実行コマンド、期待される出力）を追加
  - 「このチュートリアルで学んだこと」まとめセクションを記述
  - クイズまたはチェックリストで理解度確認項目を追加
  - _Requirements: 11.5, 11.6_

### Phase 16: 初期データ投入とシステム統合テスト

- [ ] 16. 初期データ投入と統合テスト
- [ ] 16.1 初期チュートリアルデータのseedスクリプトを作成する
  - TutorialテーブルとContentテーブルに初期データを投入するスクリプト（seed.py/seed.sql）を実装
  - 11個の要件に対応するチュートリアル（fastapi-basics, django-basics, javascript-basics, canvas-api, react-basics, nextjs-basics, fullstack-integration, dev-tools, code-quality）を登録
  - TutorialPrerequisiteテーブルで前提条件関係を設定
  - _Requirements: 1.1, 1.2, 1.4_

- [ ] 16.2 エンドツーエンドのシステム統合テストを実施する
  - ユーザー登録→ログイン→チュートリアル一覧取得→詳細表示→進捗報告のフロー全体を検証
  - 前提条件チェック（初級未完了で上級アクセス不可）の動作を確認
  - Canvas描画→エクスポート→アップロード→取得のフローを検証
  - _Requirements: 1.2, 1.3, 8.1, 8.5_

- [ ] 16.3 パフォーマンステストとボトルネック検証を実施する
  - 100同時ユーザーの進捗更新負荷テスト（Locust/k6）を実行
  - チュートリアル一覧取得（1000件）のレスポンスタイム測定
  - データベースクエリのスロークエリログ確認
  - _Requirements: 該当なし（non-functional requirement）_

### Phase 17: デプロイ準備とチュートリアル最終調整

- [ ] 17. デプロイ準備とチュートリアル最終調整
- [ ] 17.1 本番環境用の設定ファイルと環境変数管理を実装する
  - FastAPI/Djangoの本番設定（SECRET_KEY, DATABASE_URL, CORS_ALLOWED_ORIGINS）を環境変数化
  - Next.jsの環境変数（NEXT_PUBLIC_API_URL）とnext.config.jsを本番用に調整
  - .env.exampleファイルを作成し必要な環境変数をドキュメント化
  - _Requirements: 8.3, 9.6_

- [ ] 17.2 Dockerfileとdocker-compose.ymlを作成する
  - バックエンド（FastAPI/Django）用Dockerfileを作成
  - フロントエンド（Next.js）用Dockerfileを作成
  - docker-compose.ymlでバックエンド、フロントエンド、PostgreSQLの3サービスを定義
  - _Requirements: 8.6_

- [ ] 17.3 デプロイ手順チュートリアルを作成する
  - 開発環境から本番環境への移行手順（環境変数設定、データベースマイグレーション、静的ファイルビルド）を記述
  - Vercel（Next.js）、Railway/Render（FastAPI/Django）、Supabase/PostgreSQL（Database）へのデプロイ例を解説
  - Health Checkエンドポイント（/health）とモニタリング設定を追加
  - _Requirements: 8.6_

## Requirements Coverage Summary

全11要件（Requirement 1-11）の受入基準が以下のタスクでカバーされていることを確認:

- **Requirement 1 (チュートリアル構成と学習パス)**: Tasks 1.2, 1.3, 1.4, 4.1, 4.2, 4.3, 11.2, 11.3, 11.4, 16.1
- **Requirement 2 (FastAPI基礎)**: Tasks 2.1, 2.2, 2.3, 2.4, 2.5
- **Requirement 3 (Django基礎)**: Tasks 1.5, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7
- **Requirement 4 (JavaScript基礎強化)**: Tasks 6.1, 6.2, 6.3
- **Requirement 5 (Canvas API画像処理)**: Tasks 7.1, 7.2, 7.3, 9.1, 9.2, 9.3, 9.4
- **Requirement 6 (React基礎)**: Tasks 8.1, 8.2, 8.3, 8.4, 8.5
- **Requirement 7 (Next.js基礎)**: Tasks 10.1, 10.2, 10.3, 10.4, 10.5, 10.6
- **Requirement 8 (フルスタック統合)**: Tasks 1.1, 3.1, 5.1, 5.2, 5.3, 5.4, 12.1, 12.2, 12.3, 12.4, 12.5, 16.2, 17.1, 17.2, 17.3
- **Requirement 9 (開発環境とツール)**: Tasks 13.1, 13.2, 13.3, 17.1
- **Requirement 10 (コード品質評価)**: Tasks 14.1, 14.2, 14.3
- **Requirement 11 (ドキュメンテーション)**: Tasks 11.1, 11.3, 15.1, 15.2, 15.3, 15.4

**全要件の受入基準がタスクに網羅的にマッピングされている。**

## Task Dependencies and Parallel Execution

### Parallel Execution Groups (Phase 1-3, 6-7, 13-15):
- **Phase 1（データモデル）**: Tasks 1.1, 1.2, 1.3, 1.4は相互依存なし、並行実行可能
- **Phase 2（FastAPI）**: Task 2.1完了後、2.2-2.4は並行実行可能
- **Phase 3（Django）**: Task 3.1完了後、3.2-3.6は並行実行可能
- **Phase 6-7（JSチュートリアル）**: Tasks 6.1-6.3, 7.1-7.3はMarkdown作成のみ、並行実行可能
- **Phase 13-15（ツール・品質チュートリアル）**: Tasks 13.1-13.3, 14.1-14.3, 15.1-15.4は並行実行可能

### Sequential Dependencies:
- Phase 4（進捗管理）はPhase 1（データモデル）完了が前提
- Phase 5（認証）はPhase 1（Userモデル）完了が前提
- Phase 9（React Canvas）はPhase 8（React基礎）完了が前提
- Phase 11（Next.js統合）はPhase 10（Next.js基礎）完了が前提
- Phase 12（フルスタック統合）はPhase 2-3, 5, 11完了が前提
- Phase 16-17（統合テスト・デプロイ）は全Phase完了が前提
