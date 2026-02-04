# Docker統合フルスタックアプリチュートリアル

## 学習目標

- Docker Composeでフルスタックアプリを構築できる
- マルチステージビルドでDockerイメージを最適化できる
- PostgreSQLデータベースをコンテナで運用できる
- 開発環境と本番環境を切り替えられる

## 前提知識

- [Docker環境構築チュートリアル](../01_environment/02_docker_setup.md)を完了していること
- [FastAPI + Reactフルスタックアプリチュートリアル](01_fastapi_react.md)を完了していること

## 1. 最終的なプロジェクト構成

```
fullstack-app/
├── docker-compose.yml          # 開発環境用
├── docker-compose.prod.yml     # 本番環境用
├── .env                        # 環境変数
├── backend/
│   ├── Dockerfile
│   ├── Dockerfile.prod
│   ├── main.py
│   ├── models.py
│   ├── auth.py
│   ├── requirements.txt
│   └── .dockerignore
├── frontend/
│   ├── Dockerfile
│   ├── Dockerfile.prod
│   ├── nginx.conf              # 本番用Nginx設定
│   ├── src/
│   ├── package.json
│   └── .dockerignore
└── db/
    └── init.sql               # DB初期化スクリプト
```

## 2. バックエンド用Dockerfile

### 開発用Dockerfile

`backend/Dockerfile` を作成：

```dockerfile
# 開発環境用Dockerfile
FROM python:3.12-slim

# 作業ディレクトリを設定
WORKDIR /app

# システム依存パッケージをインストール
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Pythonパッケージをインストール
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# アプリケーションコードをコピー
# 開発時はボリュームマウントで上書きするため、ここでのコピーは不要な場合もある
COPY . .

# アップロードディレクトリを作成
RUN mkdir -p /app/uploads/images

# 非rootユーザーで実行
RUN adduser --disabled-password --gecos '' appuser
RUN chown -R appuser:appuser /app
USER appuser

# ポートを公開
EXPOSE 8000

# 開発サーバーを起動（ホットリロード有効）
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
```

### requirements.txt

`backend/requirements.txt` を更新：

```txt
fastapi[standard]>=0.115.0
python-dotenv>=1.0.0
python-jose[cryptography]>=3.3.0
passlib[bcrypt]>=1.7.4
sqlalchemy>=2.0.0
psycopg2-binary>=2.9.9
alembic>=1.13.0
```

### 本番用Dockerfile（マルチステージビルド）

`backend/Dockerfile.prod` を作成：

```dockerfile
# 本番環境用Dockerfile（マルチステージビルド）

# ========================================
# ステージ1: ビルダー
# ========================================
FROM python:3.12-slim as builder

WORKDIR /app

# ビルドに必要なパッケージをインストール
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# 仮想環境を作成
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# 依存関係をインストール
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ========================================
# ステージ2: ランナー
# ========================================
FROM python:3.12-slim as runner

WORKDIR /app

# 実行に必要なパッケージのみインストール
RUN apt-get update && apt-get install -y \
    libpq5 \
    && rm -rf /var/lib/apt/lists/*

# 仮想環境をコピー
COPY --from=builder /opt/venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# アプリケーションコードをコピー
COPY . .

# アップロードディレクトリを作成
RUN mkdir -p /app/uploads/images

# 非rootユーザーで実行
RUN adduser --disabled-password --gecos '' appuser
RUN chown -R appuser:appuser /app
USER appuser

# ポートを公開
EXPOSE 8000

# Gunicornで本番サーバーを起動
CMD ["gunicorn", "main:app", "-w", "4", "-k", "uvicorn.workers.UvicornWorker", "-b", "0.0.0.0:8000"]
```

### .dockerignore

`backend/.dockerignore` を作成：

```
__pycache__
*.pyc
*.pyo
*.pyd
.Python
env
venv
.venv
pip-log.txt
pip-delete-this-directory.txt
.tox
.coverage
.coverage.*
.cache
nosetests.xml
coverage.xml
*.cover
*.log
.git
.gitignore
.env
.env.*
*.md
!README.md
uploads/
```

## 3. フロントエンド用Dockerfile

### 開発用Dockerfile

`frontend/Dockerfile` を作成：

```dockerfile
# 開発環境用Dockerfile
FROM node:20-slim

WORKDIR /app

# package.jsonとpackage-lock.jsonをコピー
COPY package*.json ./

# 依存関係をインストール
RUN npm install

# ソースコードはボリュームマウントで提供
# COPY . .

# ポートを公開
EXPOSE 5173

# 開発サーバーを起動
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]
```

### 本番用Dockerfile（マルチステージビルド）

`frontend/Dockerfile.prod` を作成：

```dockerfile
# 本番環境用Dockerfile（マルチステージビルド）

# ========================================
# ステージ1: ビルダー
# ========================================
FROM node:20-slim as builder

WORKDIR /app

# 依存関係のインストール
COPY package*.json ./
RUN npm ci --only=production=false

# ソースコードをコピー
COPY . .

# 環境変数を設定（ビルド時）
ARG VITE_API_URL
ENV VITE_API_URL=$VITE_API_URL

# プロダクションビルド
RUN npm run build

# ========================================
# ステージ2: ランナー（Nginx）
# ========================================
FROM nginx:alpine as runner

# Nginx設定をコピー
COPY nginx.conf /etc/nginx/conf.d/default.conf

# ビルド成果物をコピー
COPY --from=builder /app/dist /usr/share/nginx/html

# ポートを公開
EXPOSE 80

# Nginxを起動
CMD ["nginx", "-g", "daemon off;"]
```

### Nginx設定

`frontend/nginx.conf` を作成：

```nginx
server {
    listen 80;
    server_name localhost;
    root /usr/share/nginx/html;
    index index.html;

    # gzip圧縮
    gzip on;
    gzip_types text/plain text/css application/json application/javascript text/xml application/xml application/xml+rss text/javascript;

    # SPAのルーティング対応
    location / {
        try_files $uri $uri/ /index.html;
    }

    # 静的ファイルのキャッシュ
    location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg)$ {
        expires 1y;
        add_header Cache-Control "public, immutable";
    }

    # APIへのプロキシ（本番環境用）
    location /api {
        proxy_pass http://backend:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /auth {
        proxy_pass http://backend:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /uploads {
        proxy_pass http://backend:8000;
        proxy_set_header Host $host;
    }
}
```

### .dockerignore

`frontend/.dockerignore` を作成：

```
node_modules
dist
.git
.gitignore
*.md
!README.md
.env
.env.*
.vscode
.idea
```

## 4. Docker Compose設定

### 開発環境用

`docker-compose.yml` を作成：

```yaml
# 開発環境用 Docker Compose
version: '3.8'

services:
  # ======================
  # PostgreSQLデータベース
  # ======================
  db:
    image: postgres:16-alpine
    container_name: fullstack-db
    environment:
      POSTGRES_USER: ${DB_USER:-postgres}
      POSTGRES_PASSWORD: ${DB_PASSWORD:-postgres}
      POSTGRES_DB: ${DB_NAME:-fullstack_db}
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./db/init.sql:/docker-entrypoint-initdb.d/init.sql
    ports:
      - "5432:5432"
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${DB_USER:-postgres}"]
      interval: 5s
      timeout: 5s
      retries: 5

  # ======================
  # FastAPIバックエンド
  # ======================
  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    container_name: fullstack-backend
    environment:
      - DATABASE_URL=postgresql://${DB_USER:-postgres}:${DB_PASSWORD:-postgres}@db:5432/${DB_NAME:-fullstack_db}
      - SECRET_KEY=${SECRET_KEY:-dev-secret-key-change-in-production}
      - CORS_ORIGINS=http://localhost:5173,http://localhost:3000
      - DEBUG=true
    volumes:
      - ./backend:/app                    # ソースコードをマウント（ホットリロード用）
      - backend_uploads:/app/uploads      # アップロードファイルを永続化
    ports:
      - "8000:8000"
    depends_on:
      db:
        condition: service_healthy
    restart: unless-stopped

  # ======================
  # Reactフロントエンド
  # ======================
  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    container_name: fullstack-frontend
    environment:
      - VITE_API_URL=http://localhost:8000
    volumes:
      - ./frontend:/app                   # ソースコードをマウント（ホットリロード用）
      - /app/node_modules                 # node_modulesはコンテナ内のものを使用
    ports:
      - "5173:5173"
    depends_on:
      - backend
    restart: unless-stopped

volumes:
  postgres_data:
  backend_uploads:
```

### 本番環境用

`docker-compose.prod.yml` を作成：

```yaml
# 本番環境用 Docker Compose
version: '3.8'

services:
  # ======================
  # PostgreSQLデータベース
  # ======================
  db:
    image: postgres:16-alpine
    container_name: fullstack-db-prod
    environment:
      POSTGRES_USER: ${DB_USER}
      POSTGRES_PASSWORD: ${DB_PASSWORD}
      POSTGRES_DB: ${DB_NAME}
    volumes:
      - postgres_data_prod:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${DB_USER}"]
      interval: 10s
      timeout: 5s
      retries: 5
    restart: always
    # 本番ではポートを公開しない（内部ネットワークのみ）

  # ======================
  # FastAPIバックエンド
  # ======================
  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile.prod
    container_name: fullstack-backend-prod
    environment:
      - DATABASE_URL=postgresql://${DB_USER}:${DB_PASSWORD}@db:5432/${DB_NAME}
      - SECRET_KEY=${SECRET_KEY}
      - CORS_ORIGINS=${CORS_ORIGINS}
      - DEBUG=false
    volumes:
      - backend_uploads_prod:/app/uploads
    depends_on:
      db:
        condition: service_healthy
    restart: always
    # 本番ではポートを公開しない（Nginx経由）

  # ======================
  # フロントエンド（Nginx）
  # ======================
  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile.prod
      args:
        VITE_API_URL: ${VITE_API_URL:-}
    container_name: fullstack-frontend-prod
    ports:
      - "80:80"
    depends_on:
      - backend
    restart: always

volumes:
  postgres_data_prod:
  backend_uploads_prod:
```

### 環境変数ファイル

`.env` を作成（gitignore推奨）：

```env
# データベース設定
DB_USER=postgres
DB_PASSWORD=your_secure_password_here
DB_NAME=fullstack_db

# アプリケーション設定
SECRET_KEY=your_very_long_and_secure_secret_key_here
CORS_ORIGINS=http://localhost:5173,http://localhost:3000

# フロントエンド設定
VITE_API_URL=http://localhost:8000
```

## 5. データベース初期化スクリプト

`db/init.sql` を作成：

```sql
-- データベース初期化スクリプト

-- ユーザーテーブル
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    username VARCHAR(100) NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- アイテムテーブル
CREATE TABLE IF NOT EXISTS items (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    price DECIMAL(10, 2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by INTEGER REFERENCES users(id) ON DELETE SET NULL
);

-- 画像テーブル
CREATE TABLE IF NOT EXISTS images (
    id SERIAL PRIMARY KEY,
    filename VARCHAR(255) NOT NULL,
    title VARCHAR(255),
    url VARCHAR(500) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by INTEGER REFERENCES users(id) ON DELETE SET NULL
);

-- インデックス
CREATE INDEX IF NOT EXISTS idx_items_created_by ON items(created_by);
CREATE INDEX IF NOT EXISTS idx_images_created_by ON images(created_by);
CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);

-- サンプルデータ（開発用）
-- INSERT INTO users (email, username, hashed_password) VALUES
-- ('demo@example.com', 'demouser', '$2b$12$...');
```

## 6. 起動方法

### 開発環境

```bash
# 初回起動（イメージのビルド込み）
docker compose up --build

# バックグラウンドで起動
docker compose up -d

# ログを確認
docker compose logs -f

# 個別サービスのログ
docker compose logs -f backend

# 停止
docker compose down

# ボリュームも削除して停止
docker compose down -v
```

### 本番環境

```bash
# 本番環境用の設定で起動
docker compose -f docker-compose.prod.yml up --build -d

# 停止
docker compose -f docker-compose.prod.yml down
```

### 個別コマンド

```bash
# コンテナ内でコマンドを実行
docker compose exec backend python -c "print('Hello')"

# DBマイグレーション（Alembic使用時）
docker compose exec backend alembic upgrade head

# シェルに入る
docker compose exec backend bash
docker compose exec db psql -U postgres -d fullstack_db
```

## 7. PostgreSQL対応のバックエンド更新

### database.py

`backend/database.py` を作成：

```python
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@localhost:5432/fullstack_db"
)

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """データベースセッションを取得"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

### models_db.py（SQLAlchemyモデル）

`backend/models_db.py` を作成：

```python
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    username = Column(String(100), nullable=False)
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    items = relationship("Item", back_populates="owner")
    images = relationship("Image", back_populates="owner")


class Item(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    price = Column(Float, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    created_by = Column(Integer, ForeignKey("users.id"), nullable=True)

    owner = relationship("User", back_populates="items")


class Image(Base):
    __tablename__ = "images"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String(255), nullable=False)
    title = Column(String(255), nullable=True)
    url = Column(String(500), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    created_by = Column(Integer, ForeignKey("users.id"), nullable=True)

    owner = relationship("User", back_populates="images")
```

## 8. よくあるエラーと対処法

### エラー1: ポートが使用中

**症状:** `Bind for 0.0.0.0:5432 failed: port is already allocated`

**対処法:**
```bash
# 使用中のポートを確認
lsof -i :5432

# 競合するコンテナを停止
docker stop <container_id>

# または、docker-compose.ymlでポートを変更
ports:
  - "5433:5432"  # ホスト側を5433に
```

### エラー2: データベース接続エラー

**症状:** `Connection refused` または `FATAL: password authentication failed`

**対処法:**
```bash
# データベースが起動完了しているか確認
docker compose logs db

# healthcheckが通っているか確認
docker compose ps

# 環境変数が正しく設定されているか確認
docker compose exec backend env | grep DATABASE
```

### エラー3: ボリュームマウントの権限問題

**症状:** `Permission denied` でファイルが書き込めない

**対処法:**
```dockerfile
# Dockerfileで適切な権限を設定
RUN chown -R appuser:appuser /app/uploads
```

または

```yaml
# docker-compose.ymlでユーザーを指定
services:
  backend:
    user: "1000:1000"  # ホストのUIDに合わせる
```

### エラー4: ホットリロードが効かない

**症状:** ファイルを変更してもアプリが再起動しない

**対処法:**
```yaml
# docker-compose.ymlでボリュームマウントを確認
volumes:
  - ./backend:/app                    # 正しくマウントされているか
  - /app/__pycache__                  # キャッシュは除外

environment:
  - WATCHFILES_FORCE_POLLING=true     # ポーリングモードを有効化
```

### エラー5: フロントエンドのAPIアクセスエラー

**症状:** CORS エラーまたは接続できない

**対処法:**
```yaml
# 開発環境では、フロントエンドからバックエンドへのURLを確認
environment:
  - VITE_API_URL=http://localhost:8000  # ホストマシンからアクセスする場合

# コンテナ間通信の場合は
  - VITE_API_URL=http://backend:8000    # サービス名でアクセス
```

## 9. 便利なコマンド集

```bash
# ========================================
# 起動・停止
# ========================================
docker compose up -d              # バックグラウンド起動
docker compose down               # 停止
docker compose restart backend    # 個別サービス再起動

# ========================================
# ログ・監視
# ========================================
docker compose logs -f            # 全サービスのログをフォロー
docker compose logs -f backend    # 特定サービスのログ
docker compose ps                 # サービス状態確認
docker compose top                # プロセス一覧

# ========================================
# デバッグ
# ========================================
docker compose exec backend bash              # シェルに入る
docker compose exec db psql -U postgres       # DBに接続
docker compose exec backend python -c "..."   # Pythonコマンド実行

# ========================================
# クリーンアップ
# ========================================
docker compose down -v            # ボリュームも削除
docker system prune -a            # 未使用のイメージを削除
docker volume prune               # 未使用のボリュームを削除

# ========================================
# 本番環境
# ========================================
docker compose -f docker-compose.prod.yml build
docker compose -f docker-compose.prod.yml up -d
docker compose -f docker-compose.prod.yml logs -f
```

## 10. まとめ

このチュートリアルで学んだこと：

| トピック | 内容 |
|----------|------|
| Docker Compose | 複数コンテナの連携管理 |
| マルチステージビルド | イメージサイズの最適化 |
| PostgreSQL | コンテナでのDB運用 |
| ボリューム | データの永続化 |
| 環境分離 | 開発/本番の設定切り替え |
| Nginx | 静的ファイル配信とリバースプロキシ |

## 次のステップ

これでフルスタックアプリケーションの開発環境が整いました。次のステップとして以下を検討してみてください：

1. **CI/CDパイプライン**: GitHub ActionsでのDocker自動ビルド
2. **クラウドデプロイ**: AWS ECS、GCP Cloud Run、Herokuなど
3. **監視・ロギング**: Prometheus、Grafana、ELKスタック

## 参考リソース

- [Docker Compose公式ドキュメント](https://docs.docker.com/compose/)
- [PostgreSQL Docker Hub](https://hub.docker.com/_/postgres)
- [Nginx公式ドキュメント](https://nginx.org/en/docs/)
- [FastAPI Docker](https://fastapi.tiangolo.com/deployment/docker/)
