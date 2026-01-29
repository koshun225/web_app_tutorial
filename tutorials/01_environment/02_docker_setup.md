# Docker環境構築チュートリアル

## 学習目標

- Dockerの基本概念（コンテナ、イメージ、ボリューム）を理解する
- Dockerfileを作成してカスタムイメージをビルドできるようになる
- docker-composeを使ってマルチコンテナアプリケーションを構築できる
- Docker開発環境でのホットリロード設定ができる

## 前提知識

- コマンドライン（ターミナル）の基本操作
- テキストエディタの基本的な使い方

## 1. Dockerとは？

### Dockerの基本概念

**Docker**は、アプリケーションを**コンテナ**という独立した環境で実行するためのプラットフォームです。

#### コンテナのメリット

1. **環境の一貫性**: 「自分の環境では動くのに本番で動かない」問題を解決
2. **軽量**: 仮想マシンよりも起動が速く、リソース消費が少ない
3. **ポータビリティ**: どのマシンでも同じように動作する
4. **分離性**: 複数のアプリケーションが互いに干渉しない

### Dockerの3大要素

| 要素 | 説明 | 例 |
|------|------|-----|
| **コンテナ** | アプリケーションが実行される隔離環境 | Webサーバーが動作する環境 |
| **イメージ** | コンテナを作成するための設計図（テンプレート） | `python:3.11`, `node:18` |
| **ボリューム** | コンテナのデータを永続化するストレージ | データベースのデータ保存 |

```
[Dockerfile] → ビルド → [イメージ] → 実行 → [コンテナ]
```

## 2. Dockerのインストール

### Docker Desktopのインストール

#### macOS / Windows

1. 公式サイトからDocker Desktopをダウンロード：
   - https://www.docker.com/products/docker-desktop

2. インストーラーを実行してインストール

3. Docker Desktopを起動

#### Linux

```bash
# Ubuntu/Debian
sudo apt update
sudo apt install docker.io docker-compose

# dockerコマンドをsudoなしで実行できるようにする
sudo usermod -aG docker $USER
```

### インストール確認

```bash
# Dockerのバージョン確認
docker --version

# Docker Composeのバージョン確認
docker-compose --version

# 動作テスト
docker run hello-world
```

成功すると「Hello from Docker!」というメッセージが表示されます。

## 3. Docker Desktopの基本的な使い方

### ダッシュボード

Docker Desktopを起動すると、以下が確認できます：

- **Containers**: 実行中のコンテナ一覧
- **Images**: ローカルに保存されたイメージ一覧
- **Volumes**: データボリューム一覧
- **Dev Environments**: 開発環境（Docker Compose）

### 設定

- **Resources**: CPU、メモリの割り当て設定
- **Docker Engine**: Dockerデーモンの設定

## 4. Dockerfileの基本

### Dockerfileとは？

Dockerfileは、カスタムDockerイメージを作成するための設計書です。

### Dockerfile の基本構文

```dockerfile
# ベースイメージを指定
FROM python:3.11-slim

# 作業ディレクトリを設定
WORKDIR /app

# 必要なファイルをコピー
COPY requirements.txt .

# パッケージをインストール
RUN pip install --no-cache-dir -r requirements.txt

# アプリケーションコードをコピー
COPY . .

# コンテナ起動時に実行するコマンド
CMD ["python", "app.py"]
```

### 主要なDockerfile命令

| 命令 | 説明 | 例 |
|------|------|-----|
| `FROM` | ベースイメージを指定 | `FROM python:3.11` |
| `WORKDIR` | 作業ディレクトリを設定 | `WORKDIR /app` |
| `COPY` | ファイルをコンテナにコピー | `COPY . .` |
| `RUN` | ビルド時にコマンドを実行 | `RUN pip install -r requirements.txt` |
| `CMD` | コンテナ起動時のデフォルトコマンド | `CMD ["python", "app.py"]` |
| `EXPOSE` | 公開するポート番号を宣言 | `EXPOSE 8000` |
| `ENV` | 環境変数を設定 | `ENV DEBUG=False` |

## 5. Python（FastAPI/Django）用のDockerfile

### FastAPI用 Dockerfile

```dockerfile
# ベースイメージ: Python 3.11
FROM python:3.11-slim

# 作業ディレクトリを設定
WORKDIR /app

# 依存関係ファイルをコピー
COPY requirements.txt .

# パッケージをインストール
RUN pip install --no-cache-dir -r requirements.txt

# アプリケーションコードをコピー
COPY . .

# ポート8000を公開
EXPOSE 8000

# FastAPIサーバーを起動
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
```

**ポイント**：
- `--host 0.0.0.0`: コンテナ外からアクセス可能にする
- `--reload`: コード変更時に自動リロード（開発用）

### Django用 Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# 依存関係インストール
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# アプリケーションコードをコピー
COPY . .

# ポート8000を公開
EXPOSE 8000

# Djangoサーバーを起動
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
```

## 6. Node.js（React/Next.js）用のDockerfile

### React（Vite）用 Dockerfile

```dockerfile
# ベースイメージ: Node.js 18
FROM node:18-alpine

# 作業ディレクトリを設定
WORKDIR /app

# package.jsonとpackage-lock.jsonをコピー
COPY package*.json ./

# 依存関係をインストール
RUN npm install

# アプリケーションコードをコピー
COPY . .

# ポート5173を公開（Viteのデフォルトポート）
EXPOSE 5173

# 開発サーバーを起動
CMD ["npm", "run", "dev", "--", "--host"]
```

**ポイント**：
- `node:18-alpine`: 軽量なAlpine Linuxベース
- `--host`: コンテナ外からアクセス可能にする

### Next.js用 Dockerfile（開発環境）

```dockerfile
FROM node:18-alpine

WORKDIR /app

# 依存関係インストール
COPY package*.json ./
RUN npm install

# アプリケーションコードをコピー
COPY . .

# ポート3000を公開
EXPOSE 3000

# Next.js開発サーバーを起動
CMD ["npm", "run", "dev"]
```

## 7. docker-compose.yml の基本

### docker-composeとは？

**Docker Compose**は、複数のコンテナを定義・管理するツールです。

1つのYAMLファイル（`docker-compose.yml`）で、バックエンド、フロントエンド、データベースなどを一括管理できます。

### docker-compose.yml の基本構文

```yaml
version: '3.8'

services:
  # サービス名1
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    volumes:
      - ./backend:/app
    environment:
      - DEBUG=True

  # サービス名2
  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    volumes:
      - ./frontend:/app
    depends_on:
      - backend
```

### 主要なdocker-compose設定

| 項目 | 説明 | 例 |
|------|------|-----|
| `build` | Dockerfileのパスを指定 | `build: ./backend` |
| `image` | 既存のイメージを使用 | `image: postgres:14` |
| `ports` | ホスト:コンテナのポートマッピング | `"8000:8000"` |
| `volumes` | ホストとコンテナ間のディレクトリ共有 | `./backend:/app` |
| `environment` | 環境変数を設定 | `DEBUG=True` |
| `depends_on` | 依存関係（起動順序）を指定 | `depends_on: - db` |

## 8. マルチコンテナ構成の実装例

### FastAPI + React + PostgreSQL

プロジェクト構造：

```
my-fullstack-app/
├── docker-compose.yml
├── backend/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── main.py
├── frontend/
│   ├── Dockerfile
│   ├── package.json
│   └── src/
└── postgres/
    └── init.sql
```

### docker-compose.yml（フルスタック構成）

```yaml
version: '3.8'

services:
  # PostgreSQLデータベース
  db:
    image: postgres:14
    environment:
      POSTGRES_USER: user
      POSTGRES_PASSWORD: password
      POSTGRES_DB: mydb
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./postgres/init.sql:/docker-entrypoint-initdb.d/init.sql
    ports:
      - "5432:5432"

  # FastAPIバックエンド
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    volumes:
      - ./backend:/app
    environment:
      DATABASE_URL: postgresql://user:password@db:5432/mydb
    depends_on:
      - db
    command: uvicorn main:app --host 0.0.0.0 --port 8000 --reload

  # Reactフロントエンド
  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    volumes:
      - ./frontend:/app
      - /app/node_modules  # node_modulesはコンテナ内で管理
    environment:
      REACT_APP_API_URL: http://localhost:8000
    depends_on:
      - backend

volumes:
  postgres_data:  # 永続化ボリューム
```

## 9. Docker開発環境でのホットリロード設定

### ボリュームマウントによるホットリロード

`volumes` を使うことで、ホストのファイル変更がコンテナに即座に反映されます。

#### Python（FastAPI）

```yaml
services:
  backend:
    build: ./backend
    volumes:
      - ./backend:/app  # ホストのbackendディレクトリをコンテナの/appにマウント
    command: uvicorn main:app --host 0.0.0.0 --reload  # --reloadオプション
```

#### Node.js（React/Next.js）

```yaml
services:
  frontend:
    build: ./frontend
    volumes:
      - ./frontend:/app
      - /app/node_modules  # node_modulesはコンテナ内のものを使用
    command: npm run dev
```

**ポイント**：
- `/app/node_modules` を別途指定することで、ホストの `node_modules` とコンテナの `node_modules` を分離
- これにより、OS間の互換性問題を回避

### ファイル変更の検知設定

#### Vite（React）の場合

`vite.config.js` に以下を追加：

```javascript
export default {
  server: {
    host: true,  // 0.0.0.0でリッスン
    watch: {
      usePolling: true  # Dockerでのファイル変更検知
    }
  }
}
```

#### Next.jsの場合

デフォルトでホットリロードが有効です。`next.config.js` で調整可能：

```javascript
module.exports = {
  webpack: (config) => {
    config.watchOptions = {
      poll: 1000,  // 1秒ごとにポーリング
      aggregateTimeout: 300,
    }
    return config
  },
}
```

## 10. よく使うDockerコマンド

### コンテナ管理

```bash
# コンテナ一覧表示（実行中）
docker ps

# すべてのコンテナ表示（停止中も含む）
docker ps -a

# コンテナを起動
docker start <container_id>

# コンテナを停止
docker stop <container_id>

# コンテナを削除
docker rm <container_id>

# すべての停止中コンテナを削除
docker container prune
```

### イメージ管理

```bash
# イメージ一覧表示
docker images

# イメージをビルド
docker build -t my-app:latest .

# イメージを削除
docker rmi <image_id>

# 未使用イメージを削除
docker image prune
```

### Docker Composeコマンド

```bash
# すべてのサービスを起動（バックグラウンド）
docker-compose up -d

# ログを表示
docker-compose logs -f

# 特定のサービスのログのみ表示
docker-compose logs -f backend

# サービスを停止
docker-compose stop

# サービスを停止してコンテナを削除
docker-compose down

# ボリュームも削除
docker-compose down -v

# 特定のサービスのみ再ビルド
docker-compose build backend

# サービスを再起動
docker-compose restart backend
```

### コンテナ内でのコマンド実行

```bash
# コンテナ内でシェルを起動
docker exec -it <container_name> /bin/bash

# コンテナ内で単一コマンドを実行
docker exec <container_name> ls /app

# Docker Compose環境の場合
docker-compose exec backend /bin/bash

# パッケージインストール（コンテナ内）
docker-compose exec backend pip install requests
docker-compose exec frontend npm install axios
```

## 11. コンテナ内でのパッケージインストール方法

### Python（FastAPI/Django）

#### requirements.txtに追加して再ビルド（推奨）

```bash
# 1. requirements.txtに追加
echo "requests==2.31.0" >> backend/requirements.txt

# 2. イメージを再ビルド
docker-compose build backend

# 3. コンテナを再起動
docker-compose up -d backend
```

#### コンテナ内で直接インストール（一時的）

```bash
# コンテナ内でインストール
docker-compose exec backend pip install requests

# ただし、コンテナ再作成時に失われる
```

### Node.js（React/Next.js）

#### package.jsonに追加して再インストール（推奨）

```bash
# 1. ホストでパッケージを追加
cd frontend
npm install axios

# 2. コンテナを再起動（自動的に反映）
docker-compose restart frontend
```

#### コンテナ内で直接インストール

```bash
docker-compose exec frontend npm install axios
```

## 12. Docker環境でのトラブルシューティング

### エラー1: ポート競合

**症状**: 「Bind for 0.0.0.0:8000 failed: port is already allocated」

**原因**: ホストの8000番ポートが既に使用されている

**対処法**:
```bash
# 1. 使用中のポートを確認
lsof -i :8000  # macOS/Linux
netstat -ano | findstr :8000  # Windows

# 2. docker-compose.ymlのポートを変更
ports:
  - "8001:8000"  # ホスト側を8001に変更
```

### エラー2: ボリューム権限問題

**症状**: Permission deniedエラー

**原因**: ホストとコンテナのユーザーID不一致

**対処法**:
```dockerfile
# Dockerfileでユーザーを指定
FROM python:3.11-slim

# 非rootユーザーを作成
RUN useradd -m -u 1000 appuser
USER appuser

WORKDIR /home/appuser/app
```

### エラー3: ホットリロードが動作しない

**症状**: ファイルを変更してもコンテナに反映されない

**対処法**:

1. ボリュームマウントを確認
```yaml
volumes:
  - ./backend:/app  # 正しくマウントされているか
```

2. ポーリングを有効化（Vite/Webpack）
```javascript
// vite.config.js
watch: {
  usePolling: true
}
```

### エラー4: コンテナ起動失敗

**症状**: コンテナがすぐに終了する

**対処法**:
```bash
# ログを確認
docker-compose logs backend

# コンテナ内で直接デバッグ
docker-compose run backend /bin/bash
```

### エラー5: イメージビルド失敗

**症状**: 「ERROR [internal] load metadata for docker.io/library/python:3.11」

**原因**: ネットワーク接続問題

**対処法**:
```bash
# Dockerデーモンを再起動
# macOS: Docker Desktopを再起動
# Linux:
sudo systemctl restart docker
```

## 13. .dockerignoreファイルの設定

### .dockerignoreとは？

Dockerイメージに含めたくないファイルを指定します（.gitignoreのDocker版）。

### .dockerignore例

```
# Python
__pycache__/
*.pyc
*.pyo
*.pyd
.Python
env/
venv/

# Node.js
node_modules/
npm-debug.log

# Git
.git/
.gitignore

# IDE
.vscode/
.idea/

# 環境変数
.env

# ログ・キャッシュ
*.log
.cache/

# テスト・ドキュメント
tests/
docs/
README.md
```

**効果**：
- ビルド時間の短縮
- イメージサイズの削減
- 不要なファイル（秘密鍵など）の混入防止

## 14. 実践演習

### 演習1: FastAPI + PostgreSQLをDocker Composeで起動

```bash
# 1. プロジェクトディレクトリ作成
mkdir fastapi-postgres-docker
cd fastapi-postgres-docker

# 2. backend/ ディレクトリ作成
mkdir backend
cd backend

# 3. requirements.txt作成
cat > requirements.txt << 'EOF'
fastapi[standard]>=0.115.0
sqlalchemy>=2.0.0
psycopg2-binary>=2.9.0
EOF

# 4. Dockerfile作成
cat > Dockerfile << 'EOF'
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
EOF

# 5. main.py作成
cat > main.py << 'EOF'
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello from FastAPI in Docker!"}
EOF

cd ..

# 6. docker-compose.yml作成
cat > docker-compose.yml << 'EOF'
version: '3.8'

services:
  db:
    image: postgres:14
    environment:
      POSTGRES_USER: user
      POSTGRES_PASSWORD: password
      POSTGRES_DB: mydb
    ports:
      - "5432:5432"

  backend:
    build: ./backend
    ports:
      - "8000:8000"
    volumes:
      - ./backend:/app
    depends_on:
      - db
EOF

# 7. 起動
docker-compose up -d

# 8. 動作確認
curl http://localhost:8000
```

### 演習2: ログを確認してデバッグ

```bash
# すべてのログを表示
docker-compose logs

# バックエンドのログのみ表示（リアルタイム）
docker-compose logs -f backend

# エラーを探す
docker-compose logs backend | grep -i error
```

## 次のステップ

次のチュートリアルでは、Dockerを使わないローカル環境でのセットアップ方法を学びます（オプション）：
- [ローカル環境セットアップチュートリアル](03_local_setup.md)

または、FastAPIの実装に進む：
- [FastAPI入門チュートリアル](../02_fastapi/01_hello_fastapi.md)

## 参考リソース

- [Docker公式ドキュメント](https://docs.docker.com/)
- [Docker Compose公式ドキュメント](https://docs.docker.com/compose/)
- [Dockerfile リファレンス](https://docs.docker.com/engine/reference/builder/)
