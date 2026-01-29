# Gitとエディタ設定チュートリアル

## 学習目標

- Gitの基本的なコマンド（init, add, commit, push, pull）を理解し使えるようになる
- .gitignoreファイルの役割と設定方法を学ぶ
- VS Codeの推奨設定と便利な拡張機能を使いこなせるようになる

## 前提知識

- コマンドライン（ターミナル）の基本的な操作
- テキストエディタの基本的な使い方

## 1. Gitの基本

### Gitとは？

Gitは**バージョン管理システム**です。コードの変更履歴を記録し、以下のことができます：

- コードの変更履歴を追跡する
- 過去のバージョンに戻す
- 複数人で同じプロジェクトを共同編集する
- 実験的な変更を安全に試す（ブランチ機能）

### Gitのインストール確認

ターミナルで以下のコマンドを実行してGitがインストールされているか確認します：

```bash
git --version
```

バージョン番号が表示されればインストール済みです。未インストールの場合は公式サイトからインストールしてください：
- macOS: Homebrewで `brew install git`
- Windows: https://git-scm.com/download/win
- Linux: `sudo apt install git`（Debian/Ubuntu系）

### Gitの初期設定

Gitを初めて使う場合、ユーザー名とメールアドレスを設定します：

```bash
git config --global user.name "あなたの名前"
git config --global user.email "your.email@example.com"
```

設定を確認：

```bash
git config --list
```

## 2. Gitの基本コマンド

### 2.1 新しいリポジトリの作成（git init）

プロジェクトディレクトリで以下を実行すると、Gitリポジトリが初期化されます：

```bash
# プロジェクトディレクトリに移動
cd my-project

# Gitリポジトリを初期化
git init
```

これにより `.git` フォルダが作成され、このディレクトリがGitで管理されるようになります。

### 2.2 ファイルをステージングエリアに追加（git add）

変更したファイルを「次のコミットに含める」ために、ステージングエリアに追加します：

```bash
# 特定のファイルを追加
git add index.html

# 複数のファイルを追加
git add index.html style.css

# すべての変更をまとめて追加
git add .
```

**注意**: `git add .` は便利ですが、意図しないファイル（パスワードや秘密鍵など）を誤って追加しないよう注意してください。

### 2.3 変更を記録（git commit）

ステージングエリアに追加したファイルの変更を、履歴として記録します：

```bash
# コミットメッセージを指定して記録
git commit -m "最初のコミット：index.htmlを追加"
```

**良いコミットメッセージの書き方**：
- ✅ 「ログイン機能を追加」
- ✅ 「ユーザー登録APIのバグを修正」
- ❌ 「修正」（何を修正したか不明）
- ❌ 「色々変更した」（具体性がない）

### 2.4 変更状況の確認（git status）

現在のファイルの状態を確認します：

```bash
git status
```

出力例：
```
On branch main
Changes not staged for commit:
  modified:   index.html

Untracked files:
  new-file.txt
```

### 2.5 変更内容の確認（git diff）

まだコミットしていない変更内容を確認します：

```bash
# ステージング前の変更を確認
git diff

# ステージング済みの変更を確認
git diff --staged
```

### 2.6 コミット履歴の確認（git log）

過去のコミット履歴を表示します：

```bash
# 詳細な履歴
git log

# 1行で簡潔に表示
git log --oneline

# 最近の3件のみ表示
git log -3
```

### 2.7 リモートリポジトリの操作

#### リモートリポジトリの追加

GitHubなどのリモートリポジトリをローカルに紐付けます：

```bash
git remote add origin https://github.com/yourusername/your-repo.git
```

#### リモートへのプッシュ（git push）

ローカルのコミットをリモートリポジトリに送信します：

```bash
# 初回プッシュ（mainブランチを追跡）
git push -u origin main

# 2回目以降
git push
```

#### リモートからのプル（git pull）

リモートリポジトリの最新変更をローカルに取り込みます：

```bash
git pull origin main
```

## 3. .gitignoreファイルの設定

### .gitignoreとは？

Git管理から除外したいファイルを指定するファイルです。以下のようなファイルは通常Git管理しません：

- 一時ファイル（`*.log`, `*.tmp`）
- 依存関係（`node_modules/`, `__pycache__/`）
- 環境変数ファイル（`.env`）
- ビルド成果物（`dist/`, `build/`）
- エディタ設定ファイル（`.vscode/`, `.idea/`）

### .gitignoreファイルの作成

プロジェクトルートに `.gitignore` ファイルを作成します：

```bash
# macOS/Linux
touch .gitignore

# Windows
type nul > .gitignore
```

### Python/JavaScript プロジェクト用の .gitignore例

```gitignore
# Python
__pycache__/
*.py[cod]
*.so
.Python
venv/
env/
ENV/

# Node.js
node_modules/
npm-debug.log*
yarn-debug.log*
yarn-error.log*

# 環境変数
.env
.env.local

# エディタ
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# ビルド成果物
dist/
build/
*.egg-info/

# ログファイル
*.log
```

### .gitignoreの追加と反映

```bash
git add .gitignore
git commit -m ".gitignoreファイルを追加"
```

## 4. VS Code（Visual Studio Code）の設定

### VS Codeのインストール

公式サイトからダウンロードしてインストール：
- https://code.visualstudio.com/

### 基本的な使い方

#### プロジェクトを開く

```bash
# ターミナルからVS Codeでプロジェクトを開く
code .
```

または、VS Code の「File → Open Folder」からプロジェクトを開きます。

### 推奨設定

VS Code の設定は `settings.json` で管理できます（「Preferences → Settings → JSON」で開く）。

推奨設定例：

```json
{
  "editor.fontSize": 14,
  "editor.tabSize": 2,
  "editor.formatOnSave": true,
  "editor.codeActionsOnSave": {
    "source.organizeImports": true
  },
  "files.autoSave": "afterDelay",
  "files.autoSaveDelay": 1000,
  "terminal.integrated.fontSize": 13,
  "workbench.colorTheme": "Dark+ (default dark)"
}
```

**設定の説明**：
- `formatOnSave`: ファイル保存時に自動フォーマット
- `autoSave`: 自動保存を有効化
- `organizeImports`: 保存時に不要なインポート削除

### おすすめ拡張機能

#### 必須拡張機能

1. **Python** (Microsoft)
   - Python開発の基本機能（デバッグ、Linting、IntelliSense）

2. **Pylance** (Microsoft)
   - Python用の高速な型チェックと補完

3. **JavaScript (ES6) code snippets**
   - JavaScriptのコード補完

4. **ESLint**
   - JavaScriptコードの静的解析

5. **Prettier - Code formatter**
   - コードの自動フォーマット

6. **GitLens**
   - Gitの履歴を可視化、コミット情報をインライン表示

7. **Docker** (Microsoft)
   - Dockerfileの編集支援、コンテナ管理

#### 便利な拡張機能

8. **Auto Rename Tag**
   - HTMLタグの開始/終了タグを自動リネーム

9. **Path Intellisense**
   - ファイルパスの自動補完

10. **Better Comments**
    - コメントを色分けして見やすくする

### Docker拡張機能の使い方

Docker拡張機能をインストールすると、以下ができます：

1. **Dockerfileの編集支援**
   - 構文ハイライト
   - コマンドの補完
   - エラー検出

2. **コンテナの管理**
   - サイドバーから実行中のコンテナを確認
   - コンテナの起動・停止・削除
   - コンテナ内のシェルに接続

3. **イメージの管理**
   - ビルド済みイメージの確認
   - イメージの削除

4. **docker-compose.ymlの編集支援**
   - YAML構文チェック
   - サービス定義の補完

#### Docker拡張機能の基本操作

```bash
# VS Codeのサイドバーから「Docker」アイコンをクリック
# または Cmd+Shift+P (Ctrl+Shift+P) → "Docker" で検索
```

- **Containers**: 実行中のコンテナ一覧
- **Images**: ローカルのイメージ一覧
- **Networks**: Dockerネットワーク一覧
- **Volumes**: ボリューム一覧

## 5. 実践演習

以下の手順で実際にGitを使ってみましょう：

### 演習1: 最初のGitリポジトリを作成

```bash
# 1. 新しいプロジェクトディレクトリを作成
mkdir my-first-git-project
cd my-first-git-project

# 2. Gitリポジトリを初期化
git init

# 3. READMEファイルを作成
echo "# My First Git Project" > README.md

# 4. .gitignoreファイルを作成
echo "*.log" > .gitignore

# 5. ファイルをステージング
git add README.md .gitignore

# 6. 最初のコミット
git commit -m "Initial commit: Add README and .gitignore"

# 7. ログを確認
git log
```

### 演習2: 変更を加えてコミット

```bash
# 1. READMEを編集
echo "This is a practice project for learning Git." >> README.md

# 2. 変更を確認
git diff

# 3. 変更をステージング
git add README.md

# 4. コミット
git commit -m "Update README with project description"

# 5. 履歴を確認
git log --oneline
```

## よくあるエラーと対処法

### エラー1: "fatal: not a git repository"

**原因**: 現在のディレクトリがGitリポジトリではない

**対処法**:
```bash
git init  # リポジトリを初期化
```

### エラー2: "nothing added to commit"

**原因**: ステージングエリアにファイルが追加されていない

**対処法**:
```bash
git add .  # ファイルをステージング
```

### エラー3: "Your branch is ahead of 'origin/main'"

**意味**: ローカルのコミットがリモートにプッシュされていない

**対処法**:
```bash
git push origin main
```

## 次のステップ

次のチュートリアルでは、Dockerを使った開発環境の構築方法を学びます：
- [Docker環境構築チュートリアル](02_docker_setup.md)

## 参考リソース

- [Git公式ドキュメント](https://git-scm.com/doc)
- [VS Code公式ドキュメント](https://code.visualstudio.com/docs)
- [Gitの使い方入門（日本語）](https://qiita.com/tags/git)
