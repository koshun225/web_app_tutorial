# Webアプリ開発チュートリアル

Python経験者向けのフルスタックWeb開発学習教材

## 概要

このリポジトリは、Pythonを普段から使用している開発者が、JavaScriptとモダンなWebフレームワークを段階的に学習するための実践的なチュートリアル教材です。

### 対象者

- Pythonの基本的な使い方を理解している
- JavaScriptは基礎レベル（変数、関数、条件分岐程度）
- フルスタックWeb開発に興味がある
- AIが生成したコードを評価・改善できるようになりたい

### 学習内容

- **バックエンド**: FastAPI、Django
- **フロントエンド**: JavaScript（ES6+）、React、Next.js
- **画像処理**: Canvas API
- **開発環境**: Docker、Git
- **コード品質**: セキュリティ、保守性、効率性の評価基準

## チュートリアル構成

### Phase 1: 開発環境セットアップ

- [01. Gitとエディタ設定](tutorials/01_environment/01_git_and_editor.md) ✅
- [02. Docker環境構築](tutorials/01_environment/02_docker_setup.md) ✅
- [03. ローカル環境セットアップ（オプション）](tutorials/01_environment/03_local_setup.md)

### Phase 2: FastAPI基礎

- [01. FastAPI入門：最初のREST API](tutorials/02_fastapi/01_hello_fastapi.md) ✅
- [02. CRUD API実装](tutorials/02_fastapi/02_crud_api.md)
- [03. 非同期処理とデータベース連携](tutorials/02_fastapi/03_async_database.md)

### Phase 3: Django基礎

- [01. Django入門：プロジェクト作成](tutorials/03_django/01_django_intro.md)
- [02. Djangoモデルとデータベース](tutorials/03_django/02_models_database.md)
- [03. Django REST Framework](tutorials/03_django/03_rest_framework.md)
- [04. Django Admin管理画面](tutorials/03_django/04_admin.md)

### Phase 4: JavaScript基礎

- [01. ES6+基本構文](tutorials/04_javascript/01_es6_basics.md) ✅
- [02. 配列メソッドとオブジェクト操作](tutorials/04_javascript/02_array_methods.md)
- [03. 非同期処理とPromise](tutorials/04_javascript/03_async_promises.md)
- [04. DOM操作とイベント処理](tutorials/04_javascript/04_dom_events.md)

### Phase 5: Canvas API

- [01. Canvas基本セットアップと図形描画](tutorials/05_canvas/01_canvas_basics.md)
- [02. Canvasインタラクティブ描画](tutorials/05_canvas/02_interactive_drawing.md)
- [03. Canvas画像操作とエクスポート](tutorials/05_canvas/03_image_export.md)

### Phase 6: React基礎

- [01. React入門：プロジェクトセットアップ](tutorials/06_react/01_react_intro.md)
- [02. Reactコンポーネントとprops](tutorials/06_react/02_components_props.md)
- [03. React Hooks（useState, useEffect）](tutorials/06_react/03_hooks.md)
- [04. Reactイベント処理とフォーム](tutorials/06_react/04_events_forms.md)

### Phase 7: Next.js基礎

- [01. Next.js入門：プロジェクトセットアップ](tutorials/07_nextjs/01_nextjs_intro.md)
- [02. Next.jsファイルルーティング](tutorials/07_nextjs/02_routing.md)
- [03. Next.js SSR/SSG/CSR](tutorials/07_nextjs/03_rendering.md)
- [04. Next.js API RoutesとServer Actions](tutorials/07_nextjs/04_api_server_actions.md)

### Phase 8: フルスタック統合

- [01. FastAPI + Reactフルスタックアプリ](tutorials/08_fullstack/01_fastapi_react.md)
- [02. 認証機能実装](tutorials/08_fullstack/02_authentication.md)
- [03. Canvas機能付きフルスタックアプリ](tutorials/08_fullstack/03_canvas_integration.md)
- [04. Docker統合フルスタックアプリ](tutorials/08_fullstack/04_docker_fullstack.md)

### Phase 9: コード品質とベストプラクティス

- [01. 可読性の高いコードの書き方](tutorials/09_code_quality/01_readable_code.md)
- [02. アンチパターンとリファクタリング](tutorials/09_code_quality/02_refactoring.md)
- [03. セキュリティ基礎](tutorials/09_code_quality/03_security.md)
- [04. AIコードレビューチェックリスト](tutorials/09_code_quality/04_ai_code_review.md)

### Phase 10: 学習リソース

- [01. よくあるエラーとトラブルシューティング](tutorials/10_resources/01_troubleshooting.md)
- [02. 公式ドキュメントと追加リソース](tutorials/10_resources/02_resources.md)
- [03. 学習ロードマップと進捗確認](tutorials/10_resources/03_roadmap.md)

## プロジェクト構造

```
web_app_tutorial/
├── README.md                   # このファイル
├── requirements.txt            # Python依存関係
├── tutorials/                  # チュートリアルドキュメント
│   ├── 01_environment/
│   ├── 02_fastapi/
│   ├── 03_django/
│   ├── 04_javascript/
│   ├── 05_canvas/
│   ├── 06_react/
│   ├── 07_nextjs/
│   ├── 08_fullstack/
│   ├── 09_code_quality/
│   └── 10_resources/
├── code_samples/               # サンプルコード
│   ├── fastapi/
│   ├── django/
│   ├── javascript/
│   ├── react/
│   └── nextjs/
└── tests/                      # テストコード
    └── test_tutorial_docs.py
```

## セットアップ

### Python環境

```bash
# 仮想環境を作成
python -m venv venv

# 仮想環境を有効化
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# 依存関係をインストール
pip install -r requirements.txt
```

### テストの実行

```bash
# チュートリアルドキュメントの品質検証テスト
pytest tests/test_tutorial_docs.py -v
```

## 学習の進め方

1. **順序通りに学習**: Phase 1から順番に進めることを推奨
2. **実際に手を動かす**: コードを写経するだけでなく、自分で変更を加えて実験する
3. **エラーを恐れない**: エラーメッセージを読み、トラブルシューティングの練習をする
4. **公式ドキュメントを活用**: 各チュートリアルの参考リソースを確認

## 推奨する学習パス

### 初級者（3-4週間）

1. 開発環境セットアップ
2. FastAPI基礎
3. JavaScript基礎
4. Canvas API

### 中級者（4-6週間）

1. Django基礎
2. React基礎
3. フルスタック統合（FastAPI + React）

### 上級者（6-8週間）

1. Next.js基礎
2. フルスタック統合（Docker統合）
3. コード品質とベストプラクティス

## コントリビューション

改善提案やバグ報告は、GitHubのIssueで受け付けています。

## ライセンス

このプロジェクトはMITライセンスの下で公開されています。

## 参考リソース

### 公式ドキュメント

- [FastAPI](https://fastapi.tiangolo.com/)
- [Django](https://docs.djangoproject.com/)
- [React](https://react.dev/)
- [Next.js](https://nextjs.org/docs)
- [MDN Web Docs](https://developer.mozilla.org/)

### 開発ツール

- [Docker](https://docs.docker.com/)
- [Git](https://git-scm.com/doc)
- [VS Code](https://code.visualstudio.com/docs)

## 作成者

AI Development Life Cycle (AI-DLC) プロジェクト
Kiro-style Spec Driven Development
