# Technical Design Document

## Overview

本フィーチャーは、Python経験者がJavaScriptとモダンなWebフレームワークを体系的に学習するための包括的なチュートリアル教材システムを提供する。学習者は段階的な実践プロジェクトを通じて、バックエンド開発（FastAPI/Django）、フロントエンド開発（React/Next.js）、Canvas APIを用いた画像処理、およびフルスタック統合の実装スキルを習得できる。

**Purpose**: Python開発者がモダンなフルスタックWeb開発技術を習得し、AIが生成したコードを評価・改善できるレベルに到達するための実践的な学習環境を構築する。

**Users**: Python経験者（JavaScript基礎レベル）がこの教材を利用し、段階的に初級→中級→上級のチュートリアルを進めることで、FastAPI、Django、React、Next.js、Canvas APIの実装能力を獲得する。

**Impact**: 既存のWeb開発学習リソースに対し、以下の差別化を実現:
- バックエンド（Python）とフロントエンド（JavaScript）の両方を統合的にカバー
- 実践的なコード例と詳細な解説による自己学習のサポート
- コード品質評価基準の明示（AIコードレビュー能力の育成）

### Goals

- Python経験者がFastAPI/Djangoを用いたREST API開発を習得する
- JavaScript（ES6+）からReact/Next.jsへの段階的な学習パスを提供する
- Canvas APIによるインタラクティブな画像処理機能の実装能力を獲得する
- バックエンドとフロントエンドを統合したフルスタックアプリケーションを構築できるようになる
- コード品質評価能力（セキュリティ、保守性、効率性）を育成する

### Non-Goals

- リアルタイム進捗追跡のためのインタラクティブWebプラットフォーム構築（Phase 2で検討）
- デプロイ自動化・CI/CDパイプラインの詳細構築（基本的なデプロイ手順のみ）
- 高度なマイクロサービスアーキテクチャやKubernetes運用（初学者向けスコープ外）
- モバイルアプリ開発（React Nativeなど）
- GraphQL、WebSocket、gRPCなどの高度な通信プロトコル（REST APIに集中）

## Architecture

### Architecture Pattern & Boundary Map

**選択パターン**: Modular Monolith（バックエンドAPI + SPAフロントエンド）

本チュートリアルシステムは、教育目的に最適化された関心の分離アーキテクチャを採用する。バックエンド（FastAPI/Django）とフロントエンド（React/Next.js）を明確に分離し、REST APIを介して通信する構成により、各技術スタックを独立して学習可能にする。

```mermaid
graph TB
    subgraph Frontend
        NextJS[Next.js App Router]
        ReactApp[React SPA]
        CanvasModule[Canvas Drawing Module]
    end

    subgraph Backend
        FastAPIApp[FastAPI Application]
        DjangoApp[Django Application]
        RESTAPI[REST API Layer]
    end

    subgraph Data
        SQLite[(SQLite/PostgreSQL)]
        FileStorage[File Storage]
    end

    subgraph TutorialContent
        Markdown[Markdown Documents]
        CodeSamples[Code Samples]
        Assets[Images & Assets]
    end

    NextJS --> RESTAPI
    ReactApp --> RESTAPI
    CanvasModule --> NextJS
    RESTAPI --> FastAPIApp
    RESTAPI --> DjangoApp
    FastAPIApp --> SQLite
    DjangoApp --> SQLite
    FastAPIApp --> FileStorage
    DjangoApp --> FileStorage

    Markdown --> NextJS
    CodeSamples --> NextJS
    Assets --> NextJS
```

**Architecture Integration**:

- **選択パターン**: Modular Monolith
  - バックエンドAPIサーバー（FastAPI/Django）とフロントエンドSPA（React/Next.js）の2層構成
  - REST APIを介したクライアント-サーバー通信
  - 各技術スタックを独立したモジュールとして扱い、段階的学習を実現

- **Domain/Feature Boundaries**:
  - **Tutorial Content Domain**: Markdownドキュメント、コードサンプル、学習リソース（静的コンテンツ）
  - **Backend API Domain**: FastAPI/Djangoによるエンドポイント、ビジネスロジック、データ永続化
  - **Frontend UI Domain**: React/Next.jsによるユーザーインターフェース、Canvas描画、クライアントサイド状態管理
  - **Integration Domain**: CORS設定、認証・認可、API契約

- **既存パターンの保持**: N/A（新規greenfield開発）

- **新規コンポーネントの根拠**:
  - **Tutorial Content Module**: 静的教材の配信（学習目標、コード例、解説）
  - **FastAPI/Django Backend**: Python開発者向けバックエンド学習環境
  - **React/Next.js Frontend**: JavaScript/TypeScript学習とモダンSPA開発環境
  - **Canvas Drawing Module**: インタラクティブ画像処理の実装学習

- **Steering Compliance**: ステアリングコンテキスト未定義のため、業界標準ベストプラクティスに準拠（FastAPI/Django/Next.jsの公式推奨構成）

### Technology Stack

| Layer | Choice / Version | Role in Feature | Notes |
|-------|------------------|-----------------|-------|
| **Backend - FastAPI** | FastAPI 0.115+ (Python 3.10+) | REST API開発、非同期処理、Pydanticバリデーション | 型安全、自動Swagger UI生成、ASGI準拠 |
| **Backend - Django** | Django 6.0+ (Python 3.10+) | フルスタックフレームワーク、ORM、管理画面 | MTV構造、Django REST Framework統合 |
| **Frontend - React** | React 18+ | UI コンポーネント、状態管理（Hooks） | JSX、useStateEffect、コンポーネント再利用 |
| **Frontend - Next.js** | Next.js 15/16 (App Router) | フルスタックReact、SSR/SSG、ファイルルーティング | React Server Components、Server Actions |
| **Data - Database** | SQLite (開発) / PostgreSQL (本番) | データ永続化、ORM統合 | SQLiteで開発簡易化、PostgreSQLで本番想定 |
| **Infrastructure** | Uvicorn (ASGI) / Node.js 18+ | FastAPIランタイム / Next.jsランタイム | 非同期サーバー、npm/pnpm パッケージ管理 |
| **Dev Tools** | Pydantic 2.x / TypeScript 5.x (optional) | データバリデーション / 型安全性 | FastAPIはPydantic必須、TSは段階的導入 |
| **CORS** | django-cors-headers / FastAPI CORSMiddleware | クロスオリジンリクエスト許可 | 開発環境でlocalhost間通信許可 |

**技術選定の根拠**:
- FastAPI: 2026年時点でPython非同期API開発の標準、型ヒント活用で学習効果高い（`research.md`参照）
- Next.js 15/16 App Router: React Server Componentsをサポート、2026年の新規プロジェクト推奨（Pages Routerは legacy）
- SQLite→PostgreSQL: 開発環境ではセットアップ不要のSQLite、本番はPostgreSQLで実務想定
- TypeScript: 段階的導入（JavaScript基礎→React→Next.jsでTS導入）で学習曲線を緩和

## System Flows

### チュートリアル学習フロー

```mermaid
sequenceDiagram
    participant User as 学習者
    participant Frontend as Next.js Frontend
    participant Backend as FastAPI/Django Backend
    participant DB as Database
    participant Content as Tutorial Content

    User->>Frontend: チュートリアル一覧表示リクエスト
    Frontend->>Content: Markdownファイル読み込み
    Content-->>Frontend: チュートリアルメタデータ
    Frontend->>Backend: GET /api/tutorials
    Backend->>DB: 進捗状況取得
    DB-->>Backend: 学習履歴データ
    Backend-->>Frontend: チュートリアル一覧 + 進捗率
    Frontend-->>User: 学習ダッシュボード表示

    User->>Frontend: 特定チュートリアル選択
    Frontend->>Content: Markdown詳細取得
    Content-->>Frontend: チュートリアル本文 + コード例
    Frontend-->>User: チュートリアル詳細表示

    User->>Frontend: コード実装・動作確認
    Frontend->>Backend: POST /api/progress (完了報告)
    Backend->>DB: 進捗状況更新
    DB-->>Backend: 更新確認
    Backend-->>Frontend: 次の推奨ステップ
    Frontend-->>User: 次のチュートリアル提案
```

**フロー設計の判断**:
- チュートリアルコンテンツは静的ファイル（Markdown）として配信、ビルド時に埋め込み可能
- 進捗管理のみバックエンドAPIで永続化（学習履歴、完了フラグ）
- 学習者は手元の環境で実装・実行、完了後にフロントエンドから進捗報告

### Canvas描画インタラクションフロー

```mermaid
sequenceDiagram
    participant User as 学習者
    participant Browser as Browser Canvas
    participant Component as React Canvas Component
    participant State as Client State

    User->>Browser: マウスダウン（描画開始）
    Browser->>Component: onMouseDown イベント
    Component->>State: 描画モード: true
    Component->>Browser: Canvas座標取得（getBoundingClientRect）

    User->>Browser: マウス移動（描画中）
    Browser->>Component: onMouseMove イベント
    Component->>State: 座標履歴追加
    Component->>Browser: Canvas描画（lineTo, stroke）

    User->>Browser: マウスアップ（描画終了）
    Browser->>Component: onMouseUp イベント
    Component->>State: 描画モード: false
    Component->>Browser: 描画確定

    User->>Component: エクスポートボタンクリック
    Component->>Browser: canvas.toDataURL()
    Browser-->>Component: Base64画像データ
    Component->>State: 画像データ保存
    Component-->>User: ダウンロードリンク表示
```

**フロー設計の判断**:
- Canvas APIはブラウザネイティブ機能、バックエンド不要
- React useRefでCanvas要素参照、useStateで描画状態管理
- `requestAnimationFrame`による最適化は上級チュートリアルで導入
- 画像エクスポートはクライアントサイド完結（toDataURL/toBlob）

## Requirements Traceability

| Requirement | Summary | Components | Interfaces | Flows |
|-------------|---------|------------|------------|-------|
| 1.1, 1.2, 1.3, 1.4, 1.5 | チュートリアル構成と学習パス | Tutorial Content Module, Progress Tracking Service | Tutorial API, Progress API | Tutorial Learning Flow |
| 2.1, 2.2, 2.3, 2.4, 2.5, 2.6 | FastAPI基礎 | FastAPI Backend, CRUD Service, Pydantic Models | REST API (FastAPI), Swagger UI | CRUD Operation Flow |
| 3.1, 3.2, 3.3, 3.4, 3.5, 3.6 | Django基礎 | Django Backend, ORM Models, Django REST Framework | REST API (Django), Admin Interface | Django MTV Flow |
| 4.1, 4.2, 4.3, 4.4, 4.5, 4.6 | JavaScript基礎強化 | Tutorial Content (JS Module), Code Samples | N/A (静的コンテンツ) | N/A |
| 5.1, 5.2, 5.3, 5.4, 5.5, 5.6, 5.7 | Canvas API画像処理 | Canvas Drawing Module, React Canvas Component | Canvas API, Event Handlers | Canvas Interaction Flow |
| 6.1, 6.2, 6.3, 6.4, 6.5, 6.6, 6.7 | React基礎 | React Components, Hooks (useState, useEffect) | Component Props, State API | React Component Lifecycle |
| 7.1, 7.2, 7.3, 7.4, 7.5, 7.6 | Next.js基礎 | Next.js App Router, RSC, Server Actions | App Router API, API Routes | SSR/SSG Data Fetch Flow |
| 8.1, 8.2, 8.3, 8.4, 8.5, 8.6 | フルスタック統合 | Integration Layer, Auth Module, CORS Config | Full REST API, Auth API | End-to-End Integration Flow |
| 9.1, 9.2, 9.3, 9.4, 9.5, 9.6 | 開発環境とツール | Tutorial Content (DevTools), Setup Guides | N/A (ドキュメント) | N/A |
| 10.1, 10.2, 10.3, 10.4, 10.5, 10.6, 10.7 | コード品質評価 | Code Review Module, Quality Checklist | N/A (教育コンテンツ) | N/A |
| 11.1, 11.2, 11.3, 11.4, 11.5, 11.6 | ドキュメンテーション | Tutorial Content, Diagrams, Reference Links | N/A (静的コンテンツ) | N/A |

## Components and Interfaces

### コンポーネント概要

| Component | Domain/Layer | Intent | Req Coverage | Key Dependencies (P0/P1) | Contracts |
|-----------|--------------|--------|--------------|--------------------------|-----------|
| Tutorial Content Module | Content/Static | Markdownチュートリアル配信 | 1, 4, 9, 10, 11 | Next.js (P0) | State |
| FastAPI Backend | Backend/API | REST API、非同期処理 | 2 | Pydantic (P0), Uvicorn (P0) | Service, API |
| Django Backend | Backend/API | フルスタックフレームワーク、ORM | 3 | Django REST Framework (P0) | Service, API |
| Progress Tracking Service | Backend/Service | 学習進捗管理 | 1 | Database (P0), FastAPI/Django (P1) | Service, API |
| React Canvas Component | Frontend/UI | Canvas描画インターフェース | 5 | React (P0), Canvas API (P0) | State, Event |
| React Components | Frontend/UI | UI コンポーネント | 6 | React (P0) | State, Event |
| Next.js App | Frontend/Fullstack | SSR/SSG、ルーティング | 7, 8 | React (P0), Next.js (P0) | Service, API |
| Auth Module | Backend/Service | 認証・認可 | 8 | FastAPI/Django (P0), JWT (P1) | Service, API |
| CORS Configuration | Backend/Middleware | クロスオリジン許可 | 8 | django-cors-headers (P1), FastAPI CORSMiddleware (P1) | API |

### Backend Layer

#### FastAPI Backend

| Field | Detail |
|-------|--------|
| Intent | Pythonによる型安全なREST API開発、非同期処理、Pydanticバリデーションの学習環境を提供 |
| Requirements | 2.1, 2.2, 2.3, 2.4, 2.5, 2.6 |
| Owner / Reviewers | Backend Tutorial Author |

**Responsibilities & Constraints**
- REST APIエンドポイント（CRUD操作）の実装と自動ドキュメント生成（Swagger UI）
- Pydanticモデルによる入力バリデーションとシリアライゼーション
- 非同期処理（async/await）の実践例提供
- CORSミドルウェア設定による フロントエンドとの統合
- データベース（SQLite/PostgreSQL）との接続とORM（SQLAlchemy）操作

**Dependencies**
- Outbound: Database（SQLite/PostgreSQL） — データ永続化 (P0)
- Outbound: Pydantic — データバリデーション (P0)
- External: Uvicorn — ASGIサーバー (P0)
- External: FastAPI CORSMiddleware — CORS処理 (P1)

**Contracts**: Service [x] / API [x] / Event [ ] / Batch [ ] / State [ ]

##### Service Interface

```python
from typing import List, Optional
from pydantic import BaseModel
from enum import Enum

class ItemBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float

class ItemCreate(ItemBase):
    pass

class ItemUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None

class Item(ItemBase):
    id: int
    created_at: str

    class Config:
        from_attributes = True

class ErrorResponse(BaseModel):
    detail: str
    error_code: str

class ItemService:
    """FastAPI CRUD サービスインターフェース"""

    async def create_item(self, item: ItemCreate) -> Item:
        """新規アイテム作成"""
        ...

    async def get_item(self, item_id: int) -> Optional[Item]:
        """アイテム取得"""
        ...

    async def list_items(self, skip: int = 0, limit: int = 100) -> List[Item]:
        """アイテム一覧取得"""
        ...

    async def update_item(self, item_id: int, item: ItemUpdate) -> Optional[Item]:
        """アイテム更新"""
        ...

    async def delete_item(self, item_id: int) -> bool:
        """アイテム削除"""
        ...
```

- Preconditions: データベース接続確立済み、Pydanticモデルバリデーション通過
- Postconditions: CRUD操作成功時はモデル返却、失敗時はHTTPException発生
- Invariants: item_idは正の整数、priceは非負の浮動小数点数

##### API Contract

| Method | Endpoint | Request | Response | Errors |
|--------|----------|---------|----------|--------|
| POST | /api/items | ItemCreate | Item | 400 (バリデーションエラー), 500 |
| GET | /api/items/{item_id} | Path: item_id (int) | Item | 404 (Not Found), 500 |
| GET | /api/items | Query: skip, limit | List[Item] | 500 |
| PUT | /api/items/{item_id} | Path: item_id, Body: ItemUpdate | Item | 400, 404, 500 |
| DELETE | /api/items/{item_id} | Path: item_id (int) | {"message": "deleted"} | 404, 500 |

**Implementation Notes**
- Integration: FastAPIのDependency Injectionでサービスレイヤーを注入、ルーターはビジネスロジックを委譲
- Validation: Pydanticモデルで自動バリデーション、カスタムバリデーターで複雑ルール実装
- Risks: 非同期処理の誤用（blocking I/O混入）、データベース接続プール枯渇

#### Django Backend

| Field | Detail |
|-------|--------|
| Intent | Djangoフルスタックフレームワークを用いたMTV、ORM、管理画面の学習環境を提供 |
| Requirements | 3.1, 3.2, 3.3, 3.4, 3.5, 3.6 |
| Owner / Reviewers | Backend Tutorial Author |

**Responsibilities & Constraints**
- Djangoプロジェクト・アプリケーション構造の実装
- モデル（Model）定義とマイグレーション管理
- Django ORMを用いたCRUD操作
- Django REST FrameworkによるAPI開発
- Django Admin管理画面のカスタマイズ
- CORS設定（django-cors-headers）によるフロントエンド統合

**Dependencies**
- Outbound: Database（SQLite/PostgreSQL） — Django ORM経由でデータ永続化 (P0)
- Outbound: Django REST Framework — シリアライザー、ビューセット (P0)
- External: django-cors-headers — CORS処理 (P1)

**Contracts**: Service [x] / API [x] / Event [ ] / Batch [ ] / State [ ]

##### Service Interface

```python
from typing import List, Optional
from django.db import models

# Django Model
class Item(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.name

# Django REST Framework Serializer
from rest_framework import serializers

class ItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = ['id', 'name', 'description', 'price', 'created_at']
        read_only_fields = ['id', 'created_at']

# ViewSet (Service Layer)
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status

class ItemViewSet(viewsets.ModelViewSet):
    """Django REST Framework ViewSet"""
    queryset = Item.objects.all()
    serializer_class = ItemSerializer

    # CRUD操作はModelViewSetが自動提供
    # カスタムアクションは @action デコレーターで追加
```

- Preconditions: Djangoマイグレーション実行済み、データベース接続確立
- Postconditions: ORM操作成功時はモデルインスタンス返却、失敗時は例外発生
- Invariants: モデルフィールドのバリデーション（max_length、DecimalFieldなど）

##### API Contract

| Method | Endpoint | Request | Response | Errors |
|--------|----------|---------|----------|--------|
| POST | /api/items/ | ItemSerializer | Item (JSON) | 400 (バリデーションエラー), 500 |
| GET | /api/items/{id}/ | Path: id (int) | Item (JSON) | 404, 500 |
| GET | /api/items/ | Query: page, page_size | {"results": [Item], "count": int} | 500 |
| PUT | /api/items/{id}/ | Path: id, Body: ItemSerializer | Item (JSON) | 400, 404, 500 |
| DELETE | /api/items/{id}/ | Path: id (int) | 204 No Content | 404, 500 |

**Implementation Notes**
- Integration: Django REST Frameworkのルーター自動生成、ViewSetがCRUDロジック提供
- Validation: Serializerで自動バリデーション、カスタムバリデーターでフィールド間検証
- Risks: N+1クエリ問題（select_related/prefetch_relatedで対策）、管理画面での大量データ表示

#### Progress Tracking Service

| Field | Detail |
|-------|--------|
| Intent | 学習者の進捗状況（完了フラグ、進捗率）を管理し、次の推奨ステップを提供 |
| Requirements | 1.1, 1.2, 1.3 |
| Owner / Reviewers | Backend Service Developer |

**Responsibilities & Constraints**
- 学習者ごとのチュートリアル完了状態を記録
- 進捗率計算（完了数/全体数）
- 次の推奨チュートリアルの提案ロジック
- 前提条件チェック（初級完了→中級解放）

**Dependencies**
- Inbound: Next.js Frontend — 進捗報告API呼び出し (P0)
- Outbound: Database — 学習履歴永続化 (P0)
- Outbound: FastAPI/Django Backend — API統合 (P1)

**Contracts**: Service [x] / API [x] / Event [ ] / Batch [ ] / State [x]

##### Service Interface

```python
from typing import List, Optional
from pydantic import BaseModel
from enum import Enum

class TutorialStatus(str, Enum):
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"

class ProgressRecord(BaseModel):
    user_id: int
    tutorial_id: str
    status: TutorialStatus
    progress_percent: int  # 0-100
    completed_at: Optional[str] = None

class ProgressSummary(BaseModel):
    total_tutorials: int
    completed_tutorials: int
    overall_progress: int  # 0-100
    current_level: str  # "beginner", "intermediate", "advanced"

class ProgressService:
    """進捗追跡サービスインターフェース"""

    async def update_progress(
        self, user_id: int, tutorial_id: str, status: TutorialStatus
    ) -> ProgressRecord:
        """進捗状況更新"""
        ...

    async def get_user_progress(self, user_id: int) -> ProgressSummary:
        """ユーザー全体の進捗取得"""
        ...

    async def get_next_tutorial(self, user_id: int) -> Optional[str]:
        """次の推奨チュートリアルID取得"""
        ...

    async def check_prerequisites(
        self, user_id: int, tutorial_id: str
    ) -> bool:
        """前提条件チェック（未完了の前提チュートリアルがないか）"""
        ...
```

- Preconditions: user_idが存在、tutorial_idが有効
- Postconditions: 進捗データ更新、次のステップ提案
- Invariants: progress_percentは0-100、completedチュートリアルは再度NOT_STARTEDに戻らない

##### API Contract

| Method | Endpoint | Request | Response | Errors |
|--------|----------|---------|----------|--------|
| POST | /api/progress | {"user_id": int, "tutorial_id": str, "status": str} | ProgressRecord | 400, 404, 500 |
| GET | /api/progress/{user_id} | Path: user_id | ProgressSummary | 404, 500 |
| GET | /api/progress/{user_id}/next | Path: user_id | {"tutorial_id": str} | 404, 500 |

##### State Management

- State model: ユーザーごとのチュートリアル完了マトリックス（user_id, tutorial_id, status, timestamp）
- Persistence & consistency: RDBMSトランザクション、進捗更新は冪等性保証
- Concurrency strategy: 楽観的ロック（最終更新タイムスタンプチェック）、同一ユーザーの同時更新は稀

**Implementation Notes**
- Integration: FastAPI/DjangoのエンドポイントからProgressServiceを呼び出し
- Validation: tutorial_idの存在確認、前提条件未達の場合は403 Forbidden返却
- Risks: 学習者が複数デバイスで同時進行（最終書き込み勝ち、ロストアップデート対策必要）

### Frontend Layer

#### React Canvas Component

| Field | Detail |
|-------|--------|
| Intent | Canvas APIを用いたインタラクティブな図形描画機能の実装と学習者への提供 |
| Requirements | 5.1, 5.2, 5.3, 5.4, 5.5, 5.6, 5.7 |
| Owner / Reviewers | Frontend Tutorial Author |

**Responsibilities & Constraints**
- HTML Canvasのセットアップとレンダリング
- マウスイベント（mousedown, mousemove, mouseup）によるインタラクティブ描画
- 基本図形（矩形、円、線）の描画メソッド提供
- 画像読み込み、Canvas上への表示
- Canvas画像のエクスポート（toDataURL, toBlob）
- アニメーション（requestAnimationFrame）の実装例

**Dependencies**
- Inbound: React Parent Component — props（width, height, onExport） (P0)
- Outbound: Browser Canvas API — 描画処理 (P0)
- Outbound: Client State (useState) — 描画モード、座標履歴 (P0)

**Contracts**: Service [ ] / API [ ] / Event [x] / Batch [ ] / State [x]

##### Event Contract

- Published events: onExport（Canvas画像データをBase64で親コンポーネントに通知）
- Subscribed events: マウスイベント（onMouseDown, onMouseMove, onMouseUp）、ボタンクリック（clearCanvas, exportImage）
- Ordering / delivery guarantees: イベントは順序保証、同期処理

##### State Management

```typescript
interface CanvasState {
  isDrawing: boolean;
  currentTool: 'pen' | 'rectangle' | 'circle' | 'line';
  strokeColor: string;
  lineWidth: number;
  coordinates: Array<{ x: number; y: number }>;
}

interface CanvasComponentProps {
  width: number;
  height: number;
  onExport?: (imageData: string) => void;
}

// React Component Interface (TypeScript)
const CanvasComponent: React.FC<CanvasComponentProps> = ({
  width,
  height,
  onExport,
}) => {
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const [canvasState, setCanvasState] = useState<CanvasState>({
    isDrawing: false,
    currentTool: 'pen',
    strokeColor: '#000000',
    lineWidth: 2,
    coordinates: [],
  });

  // Event handlers
  const handleMouseDown = (e: React.MouseEvent<HTMLCanvasElement>) => { /*...*/ };
  const handleMouseMove = (e: React.MouseEvent<HTMLCanvasElement>) => { /*...*/ };
  const handleMouseUp = () => { /*...*/ };

  const clearCanvas = () => { /*...*/ };
  const exportImage = () => {
    const canvas = canvasRef.current;
    if (canvas && onExport) {
      const dataURL = canvas.toDataURL('image/png');
      onExport(dataURL);
    }
  };

  return (
    <canvas
      ref={canvasRef}
      width={width}
      height={height}
      onMouseDown={handleMouseDown}
      onMouseMove={handleMouseMove}
      onMouseUp={handleMouseUp}
    />
  );
};
```

- State model: Reactローカル状態（useState）、Canvas描画はDOMに副作用
- Persistence: Canvas描画結果はcanvas要素に保持、エクスポート時のみBase64化
- Concurrency: シングルスレッド（ブラウザメインスレッド）、競合なし

**Implementation Notes**
- Integration: useRefでcanvas要素取得、useEffect内でCanvasコンテキスト初期化
- Validation: マウス座標はgetBoundingClientRect()でCanvas座標系に変換
- Risks: 大量の描画操作でパフォーマンス低下（requestAnimationFrameで最適化）、メモリリーク（useEffectクリーンアップ必須）

#### React Components (General UI)

| Field | Detail |
|-------|--------|
| Intent | Reactコンポーネント、Hooks（useState, useEffect）の基本実装と学習環境提供 |
| Requirements | 6.1, 6.2, 6.3, 6.4, 6.5, 6.6, 6.7 |
| Owner / Reviewers | Frontend Tutorial Author |

**Responsibilities & Constraints**
- コンポーネント分割と再利用性の実装
- Props、JSXの基本構文
- useState/useEffectによる状態管理と副作用処理
- イベントハンドリング（onClick, onChange等）
- フォーム処理とバリデーション
- APIデータ取得（fetch/axios）とReactでの表示

**Dependencies**
- Outbound: Backend REST API — データ取得（fetch/axios） (P1)
- Outbound: React Hooks — 状態管理、ライフサイクル (P0)

**Contracts**: Service [ ] / API [ ] / Event [x] / Batch [ ] / State [x]

**BaseUIPanelProps**（共通インターフェース）:

```typescript
interface BaseUIPanelProps {
  title: string;
  className?: string;
  children?: React.ReactNode;
}

// 個別コンポーネントはBaseUIPanelPropsを拡張
interface TutorialCardProps extends BaseUIPanelProps {
  tutorialId: string;
  progress: number;
  onStart: () => void;
}

interface FormInputProps {
  label: string;
  value: string;
  onChange: (value: string) => void;
  error?: string;
}
```

**Implementation Notes**
- Integration: コンポーネントツリーでprops経由のデータフロー、Context APIで深いprops回避
- Validation: フォーム入力はカスタムフック（useForm）で集約、リアルタイムバリデーション
- Risks: 過度なコンポーネント分割で可読性低下、useEffectの依存配列誤設定で無限ループ

#### Next.js App

| Field | Detail |
|-------|--------|
| Intent | Next.js App Routerを用いたSSR/SSG、ファイルルーティング、React Server Componentsの学習環境 |
| Requirements | 7.1, 7.2, 7.3, 7.4, 7.5, 7.6, 8.1, 8.5 |
| Owner / Reviewers | Frontend Tutorial Author, Integration Developer |

**Responsibilities & Constraints**
- App Routerによるファイルシステムベースルーティング
- React Server Components（RSC）とClient Componentsの使い分け
- SSR（Server Side Rendering）、SSG（Static Site Generation）、ISR（Incremental Static Regeneration）の実装
- Server Actionsによるサーバーサイドロジック実行
- API Routes（/app/api）によるバックエンド統合
- next/imageによる画像最適化

**Dependencies**
- Inbound: Tutorial Content Module — Markdownコンテンツ配信 (P0)
- Outbound: Backend REST API（FastAPI/Django） — データ取得 (P0)
- Outbound: React Components — UI部品 (P0)
- External: Next.js Framework — ルーティング、レンダリング (P0)

**Contracts**: Service [x] / API [x] / Event [ ] / Batch [ ] / State [x]

##### Service Interface (Server Actions)

```typescript
// Server Action (app/actions.ts)
'use server';

import { revalidatePath } from 'next/cache';

export async function updateProgress(
  userId: number,
  tutorialId: string,
  status: string
): Promise<{ success: boolean; message: string }> {
  try {
    const response = await fetch(`${process.env.API_URL}/api/progress`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ user_id: userId, tutorial_id: tutorialId, status }),
    });

    if (!response.ok) {
      throw new Error('Failed to update progress');
    }

    revalidatePath('/dashboard');
    return { success: true, message: 'Progress updated' };
  } catch (error) {
    return { success: false, message: error.message };
  }
}
```

##### API Contract (Next.js API Routes)

| Method | Endpoint | Request | Response | Errors |
|--------|----------|---------|----------|--------|
| GET | /api/tutorials | Query: level (optional) | {"tutorials": Array<Tutorial>} | 500 |
| GET | /api/tutorials/[id] | Path: id | Tutorial | 404, 500 |

**App Router Structure**:

```
app/
├── layout.tsx          # Root Layout
├── page.tsx            # Home Page (SSR/SSG)
├── dashboard/
│   ├── page.tsx        # Dashboard (RSC)
│   └── layout.tsx
├── tutorials/
│   ├── [id]/
│   │   └── page.tsx    # Dynamic Route (SSR)
│   └── page.tsx        # Tutorials List (SSG)
├── api/
│   ├── tutorials/
│   │   └── route.ts    # API Route
│   └── progress/
│       └── route.ts
└── components/         # Client Components
    ├── CanvasComponent.tsx
    └── TutorialCard.tsx
```

##### State Management

- State model: React Server Components（サーバー状態）とClient Components（クライアント状態）の分離
- Persistence: サーバーサイドはバックエンドAPIに永続化、クライアントはuseStateで一時保持
- Concurrency: RSCはサーバーで並列レンダリング、Client Componentsはクライアントでハイドレーション

**Implementation Notes**
- Integration: Server ActionsでAPI層省略、直接バックエンドにfetch、revalidatePathでキャッシュ更新
- Validation: Server Actions内でzod等のスキーマバリデーション、クライアント側でもフォームバリデーション
- Risks: RSCとClient Components混在での誤用（'use client'ディレクティブ忘れ）、過度なServer Actions使用でサーバー負荷増

### Integration Layer

#### Auth Module

| Field | Detail |
|-------|--------|
| Intent | フルスタック統合プロジェクトにおける認証・認可の基本実装を提供 |
| Requirements | 8.2 |
| Owner / Reviewers | Backend Developer, Security Reviewer |

**Responsibilities & Constraints**
- ユーザー登録・ログイン機能
- JWT（JSON Web Token）またはSession認証
- パスワードハッシュ化（bcrypt/argon2）
- 認証ミドルウェア（保護されたエンドポイント）
- ロール・権限管理（管理者、学習者）

**Dependencies**
- Inbound: Next.js Frontend — ログイン/ログアウトリクエスト (P0)
- Outbound: Database — ユーザー情報永続化 (P0)
- Outbound: FastAPI/Django Backend — 認証ミドルウェア統合 (P0)
- External: JWT Library（PyJWT/jose） — トークン生成・検証 (P1)

**Contracts**: Service [x] / API [x] / Event [ ] / Batch [ ] / State [ ]

##### Service Interface

```python
from typing import Optional
from pydantic import BaseModel, EmailStr

class UserRegister(BaseModel):
    email: EmailStr
    password: str  # 平文（ハッシュ化前）
    username: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int  # seconds

class User(BaseModel):
    id: int
    email: EmailStr
    username: str
    is_active: bool

class AuthService:
    """認証サービスインターフェース"""

    async def register_user(self, user: UserRegister) -> User:
        """新規ユーザー登録（パスワードハッシュ化）"""
        ...

    async def authenticate(self, credentials: UserLogin) -> Optional[TokenResponse]:
        """認証（メール/パスワード検証、JWT発行）"""
        ...

    async def get_current_user(self, token: str) -> Optional[User]:
        """JWTトークンから現在のユーザー取得"""
        ...

    async def revoke_token(self, token: str) -> bool:
        """トークン無効化（ログアウト）"""
        ...
```

- Preconditions: パスワードは8文字以上、メールアドレス形式妥当
- Postconditions: 登録時はハッシュ化パスワード保存、認証成功時はJWT返却
- Invariants: パスワード平文は永続化しない、JWTは署名検証必須

##### API Contract

| Method | Endpoint | Request | Response | Errors |
|--------|----------|---------|----------|--------|
| POST | /api/auth/register | UserRegister | User | 400 (バリデーション), 409 (重複メール), 500 |
| POST | /api/auth/login | UserLogin | TokenResponse | 401 (認証失敗), 500 |
| GET | /api/auth/me | Header: Authorization: Bearer <token> | User | 401 (無効トークン), 500 |
| POST | /api/auth/logout | Header: Authorization: Bearer <token> | {"message": "logged out"} | 401, 500 |

**Implementation Notes**
- Integration: FastAPI Dependency InjectionでJWT検証、Djangoはrest_framework.authtoken
- Validation: パスワード強度チェック（大文字小文字数字記号）、メール重複確認
- Risks: JWT秘密鍵漏洩（環境変数管理）、パスワードハッシュ化アルゴリズム脆弱性（bcrypt推奨）、CSRF攻撃（SameSite Cookie属性）

#### CORS Configuration

| Field | Detail |
|-------|--------|
| Intent | フロントエンド（localhost:3000/5173）とバックエンド（localhost:8000）間のクロスオリジンリクエスト許可 |
| Requirements | 8.3 |
| Owner / Reviewers | Backend Developer, Security Reviewer |

**Responsibilities & Constraints**
- 開発環境でのCORS許可（django-cors-headers / FastAPI CORSMiddleware）
- 本番環境でのリバースプロキシ構成推奨
- セキュリティ設定（CORS_ALLOW_ALL_ORIGINS=False、許可オリジンリスト）
- Preflight（OPTIONS）リクエスト処理

**Dependencies**
- Inbound: Next.js Frontend — fetch/axiosリクエスト (P0)
- Outbound: FastAPI/Django Backend — ミドルウェア統合 (P0)
- External: django-cors-headers / FastAPI CORSMiddleware (P1)

**FastAPI CORS設定例**:

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# 開発環境のCORS設定
origins = [
    "http://localhost:3000",  # Next.js dev server
    "http://localhost:5173",  # Vite dev server
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # 本番では特定ドメインのみ許可
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**Django CORS設定例**:

```python
# settings.py
INSTALLED_APPS = [
    # ...
    'corsheaders',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.common.CommonMiddleware',
    # ...
]

# 開発環境
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:5173",
]

# 本番環境では CORS_ALLOW_ALL_ORIGINS = False 必須
```

**Implementation Notes**
- Integration: ミドルウェアをアプリケーション起動時に登録、全エンドポイントに適用
- Validation: 許可オリジンリストを環境変数で管理、本番では厳格に制限
- Risks: CORS_ALLOW_ALL_ORIGINS=Trueで本番デプロイ（セキュリティリスク大）、Preflight失敗でブラウザエラー

### Content Layer

#### Tutorial Content Module

| Field | Detail |
|-------|--------|
| Intent | Markdownベースのチュートリアルドキュメント、コードサンプル、アセットの配信 |
| Requirements | 1, 4, 9, 10, 11 |
| Owner / Reviewers | Content Author, Tutorial Designer |

**Responsibilities & Constraints**
- Markdownファイル（README.md形式）でチュートリアル本文を記述
- コードサンプルをGitHubリポジトリで管理
- チュートリアルメタデータ（タイトル、難易度、前提条件、学習目標）をJSON/Frontmatterで定義
- 概念図・アーキテクチャ図（Mermaid）の埋め込み
- 公式ドキュメントや外部リソースへのリンク

**Dependencies**
- Inbound: Next.js App — Markdown読み込み、レンダリング (P0)
- Outbound: File System / CDN — 静的ファイル配信 (P0)

**Contracts**: State [x]

**Markdownファイル構造例**:

```markdown
---
title: "FastAPI基礎: REST APIの作成"
level: "beginner"
prerequisites: ["python-basics"]
estimated_time: "2 hours"
---

# FastAPI基礎: REST APIの作成

## 学習目標
- FastAPIプロジェクトのセットアップ
- Pydanticモデルによるバリデーション
- CRUDエンドポイントの実装

## セットアップ
\`\`\`bash
pip install "fastapi[standard]"
\`\`\`

## コード例
\`\`\`python
from fastapi import FastAPI
app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}
\`\`\`

## 動作確認
...
```

**Implementation Notes**
- Integration: Next.jsの`next-mdx-remote`または`remark`でMarkdownをReactコンポーネントに変換
- Validation: Frontmatterスキーマ検証（title必須、levelはenum）
- Risks: Markdownパース失敗、コードブロックのシンタックスハイライト不具合

## Data Models

### Domain Model

本システムのドメインモデルは、**Tutorial（チュートリアル）**、**User（学習者）**、**Progress（進捗）**、**Content（コンテンツ）** の4つの主要エンティティで構成される。

```mermaid
erDiagram
    User ||--o{ Progress : tracks
    Tutorial ||--o{ Progress : recorded_in
    Tutorial ||--|| Content : contains
    Tutorial }o--o{ Tutorial : prerequisites

    User {
        int id PK
        string email UK
        string username
        string password_hash
        boolean is_active
        datetime created_at
    }

    Tutorial {
        string id PK
        string title
        string level
        string category
        int estimated_minutes
        datetime created_at
    }

    Progress {
        int id PK
        int user_id FK
        string tutorial_id FK
        string status
        int progress_percent
        datetime started_at
        datetime completed_at
    }

    Content {
        int id PK
        string tutorial_id FK
        string markdown_path
        string code_samples_path
        json metadata
    }
```

**Aggregates and Transactional Boundaries**:
- **User Aggregate**: Userエンティティとその認証情報、Progress履歴を集約
- **Tutorial Aggregate**: Tutorialエンティティ、Content、前提条件関係を集約
- トランザクション境界: Progressの更新は単一トランザクション、Tutorial作成はContent含む1トランザクション

**Business Rules & Invariants**:
- Userのemailは一意、パスワードは必ずハッシュ化保存
- Progressのstatusは"not_started" → "in_progress" → "completed"の順でのみ遷移
- Tutorial前提条件未達の場合、Progressは"not_started"から変更不可
- progress_percentは0-100の範囲内、completedステータス時は100

### Logical Data Model

**Structure Definition**:

**User（学習者）**
- id (int, PK, auto_increment)
- email (string, unique, NOT NULL)
- username (string, NOT NULL)
- password_hash (string, NOT NULL)
- is_active (boolean, default=true)
- created_at (datetime, default=now)

**Tutorial（チュートリアル）**
- id (string, PK)  # 例: "fastapi-basics", "react-hooks"
- title (string, NOT NULL)
- level (enum: "beginner", "intermediate", "advanced")
- category (enum: "backend", "frontend", "fullstack", "tools")
- estimated_minutes (int)
- created_at (datetime, default=now)

**Progress（進捗）**
- id (int, PK, auto_increment)
- user_id (int, FK → User.id, NOT NULL)
- tutorial_id (string, FK → Tutorial.id, NOT NULL)
- status (enum: "not_started", "in_progress", "completed")
- progress_percent (int, 0-100)
- started_at (datetime, nullable)
- completed_at (datetime, nullable)
- Unique constraint: (user_id, tutorial_id)

**TutorialPrerequisite（前提条件）**
- tutorial_id (string, FK → Tutorial.id)
- prerequisite_id (string, FK → Tutorial.id)
- Primary key: (tutorial_id, prerequisite_id)

**Content（コンテンツ）**
- id (int, PK, auto_increment)
- tutorial_id (string, FK → Tutorial.id, unique)
- markdown_path (string, NOT NULL)
- code_samples_path (string, nullable)
- metadata (json, nullable)  # {tags, author, last_updated, etc.}

**Consistency & Integrity**:
- Foreign keyでUser-Progress、Tutorial-Progress、Tutorial-Content関係を保証
- Cascade delete: Tutorial削除時はProgress、Content、TutorialPrerequisiteも削除
- Temporal aspects: created_at（作成日時）、completed_at（完了日時）でタイムスタンプ記録

### Physical Data Model

**For Relational Databases (SQLite/PostgreSQL)**:

```sql
-- User Table
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,  -- PostgreSQLではSERIAL
    email VARCHAR(255) UNIQUE NOT NULL,
    username VARCHAR(100) NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_email (email)
);

-- Tutorial Table
CREATE TABLE tutorials (
    id VARCHAR(100) PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    level VARCHAR(20) CHECK (level IN ('beginner', 'intermediate', 'advanced')),
    category VARCHAR(20) CHECK (category IN ('backend', 'frontend', 'fullstack', 'tools')),
    estimated_minutes INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_level (level),
    INDEX idx_category (category)
);

-- Progress Table
CREATE TABLE progress (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    tutorial_id VARCHAR(100) NOT NULL,
    status VARCHAR(20) CHECK (status IN ('not_started', 'in_progress', 'completed')),
    progress_percent INTEGER CHECK (progress_percent BETWEEN 0 AND 100),
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (tutorial_id) REFERENCES tutorials(id) ON DELETE CASCADE,
    UNIQUE (user_id, tutorial_id),
    INDEX idx_user_status (user_id, status)
);

-- TutorialPrerequisite Table
CREATE TABLE tutorial_prerequisites (
    tutorial_id VARCHAR(100) NOT NULL,
    prerequisite_id VARCHAR(100) NOT NULL,
    PRIMARY KEY (tutorial_id, prerequisite_id),
    FOREIGN KEY (tutorial_id) REFERENCES tutorials(id) ON DELETE CASCADE,
    FOREIGN KEY (prerequisite_id) REFERENCES tutorials(id) ON DELETE CASCADE
);

-- Content Table
CREATE TABLE contents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tutorial_id VARCHAR(100) UNIQUE NOT NULL,
    markdown_path VARCHAR(500) NOT NULL,
    code_samples_path VARCHAR(500),
    metadata JSON,
    FOREIGN KEY (tutorial_id) REFERENCES tutorials(id) ON DELETE CASCADE
);
```

**Indexes and Performance Optimizations**:
- `idx_email` on users: ログイン時の高速検索
- `idx_level`, `idx_category` on tutorials: チュートリアル一覧のフィルタリング
- `idx_user_status` on progress: ユーザーごとの進捗状況集計
- Unique constraint (user_id, tutorial_id): 重複進捗レコード防止

**Partitioning Strategy for Scale**:
- 現段階では不要（数千〜数万ユーザー規模想定）
- 将来的にprogressテーブルをuser_idでパーティショニング（数百万レコード超）

### Data Contracts & Integration

**API Data Transfer (JSON)**:

```typescript
// Tutorial API Response
interface TutorialDTO {
  id: string;
  title: string;
  level: 'beginner' | 'intermediate' | 'advanced';
  category: 'backend' | 'frontend' | 'fullstack' | 'tools';
  estimated_minutes: number;
  progress?: {
    status: 'not_started' | 'in_progress' | 'completed';
    progress_percent: number;
  };
}

// Progress Update Request
interface ProgressUpdateRequest {
  user_id: number;
  tutorial_id: string;
  status: 'not_started' | 'in_progress' | 'completed';
}

// Auth Token Response
interface AuthTokenResponse {
  access_token: string;
  token_type: 'bearer';
  expires_in: number;
}
```

**Validation Rules**:
- email: RFC 5322形式、最大255文字
- password: 最低8文字、大文字小文字数字含む（登録時のみ）
- tutorial_id: 小文字英数字とハイフンのみ、最大100文字
- progress_percent: 0-100の整数

**Serialization Format**: JSON (Content-Type: application/json)

**Cross-Service Data Management**:
- Distributed transaction patterns: 不使用（単一データベース、RESTful APIはステートレス）
- Data synchronization: フロントエンドキャッシュは短期（60秒TTL）、進捗更新時はrevalidate
- Eventual consistency: N/A（単一DB、同期処理）

## Error Handling

### Error Strategy

本システムでは、**3層エラーハンドリング戦略** を採用する:

1. **バリデーションエラー（4xx）**: ユーザー入力の検証失敗、Pydantic/Serializerで自動検出
2. **システムエラー（5xx）**: データベース接続エラー、外部API障害、予期しない例外
3. **ビジネスロジックエラー（422）**: 前提条件未達、リソース競合

### Error Categories and Responses

**User Errors (4xx)**:
- **400 Bad Request**: Pydanticバリデーション失敗、不正なJSON
  - Response: `{"detail": "Validation error", "errors": [{"field": "email", "message": "Invalid email format"}]}`
- **401 Unauthorized**: JWT無効、認証失敗
  - Response: `{"detail": "Invalid credentials"}`、WWW-Authenticateヘッダー
- **403 Forbidden**: 前提条件未達、権限不足
  - Response: `{"detail": "Prerequisites not met", "required": ["python-basics"]}`
- **404 Not Found**: Tutorial/User存在しない
  - Response: `{"detail": "Tutorial not found", "resource": "tutorial", "id": "invalid-id"}`

**System Errors (5xx)**:
- **500 Internal Server Error**: データベース接続エラー、予期しない例外
  - Response: `{"detail": "Internal server error", "error_code": "DB_CONNECTION_FAILED"}`
  - ログ: スタックトレース、リクエストID
- **503 Service Unavailable**: データベースメンテナンス中
  - Response: `{"detail": "Service temporarily unavailable", "retry_after": 60}`

**Business Logic Errors (422)**:
- **422 Unprocessable Entity**: 前提条件未達、ステータス遷移不正
  - Response: `{"detail": "Cannot start advanced tutorial without completing prerequisites", "current_progress": {"completed": ["fastapi-basics"], "missing": ["django-basics"]}}`

**Error Response Schema (TypeScript)**:

```typescript
interface ErrorResponse {
  detail: string;
  error_code?: string;
  errors?: Array<{ field: string; message: string }>;
  required?: string[];  // 前提条件リスト
  retry_after?: number;  // 503エラー時のリトライ秒数
}
```

### Monitoring

- **Error Tracking**: Sentry/Rollbar等の例外トラッキングツール統合（本番環境）
- **Logging**: 構造化ログ（JSON形式）、ログレベル（DEBUG/INFO/WARNING/ERROR/CRITICAL）
- **Health Check Endpoint**: `/health`（データベース接続確認、200 OK / 503）
- **Metrics**: エラー率、レスポンスタイム、データベースクエリ時間（Prometheus/Grafana）

## Testing Strategy

### Unit Tests

**FastAPI Backend**:
- Pydanticモデルバリデーション（無効データでValidationError発生確認）
- ServiceレイヤーのCRUD操作（モックDB使用）
- JWT生成・検証ロジック（有効/無効トークンテスト）

**Django Backend**:
- Modelのsave/updateメソッド
- Serializerバリデーション
- ORM クエリ（select_related, prefetch_related）

**React Components**:
- Hooksの状態遷移（useState, useEffect）
- イベントハンドラー（onClick, onChange）
- Propsバリデーション

**Coverage Target**: 80%以上（コアロジック）

### Integration Tests

**API Integration**:
- FastAPI ↔ Database: CRUDエンドポイントの実データベーステスト（SQLiteテストDB）
- Django ↔ DRF: ViewSet動作確認、認証ミドルウェア
- Next.js ↔ Backend API: Server Actionsからの実API呼び出し（モックサーバー使用）

**CORS Configuration**:
- Preflightリクエスト（OPTIONS）が正しく処理されるか
- 許可オリジンからのリクエスト成功、未許可オリジンは403

**Coverage**: 主要フロー（チュートリアル取得→進捗更新→次のステップ取得）

### E2E/UI Tests

**Critical User Paths**:
- 新規ユーザー登録→ログイン→チュートリアル一覧表示
- チュートリアル選択→コンテンツ表示→完了報告
- Canvas描画（図形描画→エクスポート→ダウンロード）
- 前提条件未達の上級チュートリアルアクセス→403エラー表示

**Tools**: Playwright / Cypress

**Coverage**: クリティカルパス5-7ケース

### Performance/Load (optional)

**Concurrency Tests**:
- 100同時ユーザーの進捗更新（データベース競合確認）
- チュートリアル一覧取得（1000件）のレスポンスタイム < 200ms

**Canvas Performance**:
- 1000個の図形描画時のフレームレート（requestAnimationFrame最適化検証）

**Tools**: Locust / k6

## Optional Sections

### Security Considerations

**Authentication & Authorization**:
- パスワードハッシュ化: bcrypt（cost factor 12）またはargon2
- JWT署名: HS256（開発）、RS256（本番）推奨、秘密鍵は環境変数
- Session Management: JWTの有効期限（1時間）、Refresh Token（7日間）

**Data Protection**:
- HTTPS必須（本番環境）
- SQLインジェクション対策: ORM使用（生SQLの禁止）
- XSS対策: Reactの自動エスケープ、dangerouslySetInnerHTMLの禁止
- CSRF対策: SameSite Cookie属性、Server ActionsのCSRFトークン

**Compliance**:
- GDPR: ユーザーデータ削除リクエスト対応（/api/users/{id} DELETE）
- パスワードポリシー: 最低8文字、大文字小文字数字含む

### Performance & Scalability

**Target Metrics**:
- API Latency: P95 < 200ms（チュートリアル取得）
- Database Query: N+1問題回避（select_related/prefetch_related）
- Canvas Rendering: 60fps維持（requestAnimationFrame使用）

**Caching Strategies**:
- Tutorial Content: Next.jsビルド時に静的生成（SSG）、60秒ISR
- Progress API: Redis等のキャッシュ不使用（リアルタイム性優先）

**Scaling Approaches**:
- Horizontal: Next.jsフロントエンド、FastAPI/Djangoバックエンドそれぞれスケール
- Database: 読み取りレプリカ（PostgreSQL）、書き込みはプライマリDB
- CDN: 静的アセット（画像、CSS、JS）配信

### Migration Strategy

本システムは新規greenfield開発のため、既存システムからの移行は不要。

**Initial Deployment**:
1. データベーススキーマ作成（マイグレーション実行）
2. 初期Tutorialデータ投入（seed script）
3. バックエンドAPIサーバー起動（FastAPI/Django）
4. フロントエンドNext.jsアプリケーションデプロイ
5. Health Check確認、E2Eテスト実行

**Rollback Strategy**: デプロイ失敗時は前バージョンに切り戻し、データベースはバックアップから復元

## Supporting References

### TypeScript型定義（詳細）

```typescript
// API Client Types
export interface ApiClient {
  get<T>(url: string, config?: RequestConfig): Promise<T>;
  post<T>(url: string, data: unknown, config?: RequestConfig): Promise<T>;
  put<T>(url: string, data: unknown, config?: RequestConfig): Promise<T>;
  delete<T>(url: string, config?: RequestConfig): Promise<T>;
}

// Tutorial Metadata
export interface TutorialMetadata {
  id: string;
  title: string;
  level: 'beginner' | 'intermediate' | 'advanced';
  category: 'backend' | 'frontend' | 'fullstack' | 'tools';
  estimated_minutes: number;
  prerequisites: string[];
  learning_objectives: string[];
  tags: string[];
  created_at: string;
  updated_at: string;
}

// Progress Types
export type ProgressStatus = 'not_started' | 'in_progress' | 'completed';

export interface ProgressDetail {
  id: number;
  user_id: number;
  tutorial_id: string;
  status: ProgressStatus;
  progress_percent: number;
  started_at?: string;
  completed_at?: string;
}

export interface ProgressSummary {
  total_tutorials: number;
  completed_tutorials: number;
  overall_progress: number;
  current_level: 'beginner' | 'intermediate' | 'advanced';
  next_recommended: string[];
}
```

### FastAPI Dependency Injection パターン

```python
from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session

# Database Dependency
def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Current User Dependency
async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
) -> User:
    credentials_exception = HTTPException(
        status_code=401,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: int = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise credentials_exception
    return user

# Route with Dependency Injection
@app.get("/api/progress/{user_id}")
async def get_progress(
    user_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> ProgressSummary:
    if current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Forbidden")
    # ... ビジネスロジック
```

### Canvas Performance Optimization

```typescript
// requestAnimationFrame による描画最適化
const CanvasAnimationComponent: React.FC = () => {
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const animationIdRef = useRef<number>();

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    let x = 0;

    const animate = () => {
      // Clear canvas
      ctx.clearRect(0, 0, canvas.width, canvas.height);

      // Draw frame
      ctx.fillStyle = 'blue';
      ctx.fillRect(x, 100, 50, 50);

      x = (x + 2) % canvas.width;

      // Request next frame
      animationIdRef.current = requestAnimationFrame(animate);
    };

    animate();

    // Cleanup
    return () => {
      if (animationIdRef.current) {
        cancelAnimationFrame(animationIdRef.current);
      }
    };
  }, []);

  return <canvas ref={canvasRef} width={800} height={600} />;
};
```
