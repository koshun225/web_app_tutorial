# 公式ドキュメントと追加リソースリンク集

## はじめに

プログラミング学習において、公式ドキュメントは最も信頼性の高い情報源です。また、良質なチュートリアルやコミュニティリソースを活用することで、学習効率を大きく向上させることができます。

このガイドでは、本チュートリアルシリーズで扱った技術の公式ドキュメントと、おすすめの追加学習リソースを紹介します。

## 学習目標

このチュートリアルを完了すると、以下のことができるようになります：

- 各技術の公式ドキュメントを活用できる
- 問題解決に役立つリソースを知っている
- 継続的な学習のための情報源を持っている

---

## 1. Python/バックエンド

### FastAPI

| リソース | URL | 説明 |
|---|---|---|
| 公式ドキュメント | https://fastapi.tiangolo.com/ | 日本語訳もあり、非常に丁寧 |
| チュートリアル | https://fastapi.tiangolo.com/tutorial/ | ステップバイステップのガイド |
| GitHub | https://github.com/tiangolo/fastapi | ソースコード、Issue |

**特に読んでおくべきセクション**:
- [First Steps](https://fastapi.tiangolo.com/tutorial/first-steps/) - 基本的な使い方
- [Path Parameters](https://fastapi.tiangolo.com/tutorial/path-params/) - パスパラメータ
- [Request Body](https://fastapi.tiangolo.com/tutorial/body/) - リクエストボディとPydantic

### Django

| リソース | URL | 説明 |
|---|---|---|
| 公式ドキュメント | https://docs.djangoproject.com/ | 網羅的なドキュメント |
| チュートリアル | https://docs.djangoproject.com/en/5.1/intro/tutorial01/ | 公式チュートリアル |
| Django Girls | https://tutorial.djangogirls.org/ja/ | 初心者向け日本語チュートリアル |

**特に読んでおくべきセクション**:
- [Writing your first Django app](https://docs.djangoproject.com/en/5.1/intro/tutorial01/) - 公式チュートリアル
- [Models](https://docs.djangoproject.com/en/5.1/topics/db/models/) - モデルの詳細
- [QuerySet API reference](https://docs.djangoproject.com/en/5.1/ref/models/querysets/) - ORMの使い方

### Django REST Framework

| リソース | URL | 説明 |
|---|---|---|
| 公式ドキュメント | https://www.django-rest-framework.org/ | APIリファレンス |
| チュートリアル | https://www.django-rest-framework.org/tutorial/quickstart/ | クイックスタート |

### Pydantic

| リソース | URL | 説明 |
|---|---|---|
| 公式ドキュメント | https://docs.pydantic.dev/ | FastAPIの内部でも使用 |
| バリデーション | https://docs.pydantic.dev/latest/concepts/validators/ | カスタムバリデーション |

### Python全般

| リソース | URL | 説明 |
|---|---|---|
| 公式ドキュメント | https://docs.python.org/ja/3/ | 日本語版あり |
| Real Python | https://realpython.com/ | 高品質な英語チュートリアル |
| Python Tutor | https://pythontutor.com/ | コードの動きを可視化 |

---

## 2. JavaScript

### JavaScript基礎

| リソース | URL | 説明 |
|---|---|---|
| MDN Web Docs | https://developer.mozilla.org/ja/docs/Web/JavaScript | 最も信頼性の高いリファレンス |
| JavaScript.info | https://ja.javascript.info/ | 体系的な日本語チュートリアル |
| TC39 Proposals | https://github.com/tc39/proposals | 新機能の提案状況 |

**MDNで特に読んでおくべきページ**:
- [JavaScript ガイド](https://developer.mozilla.org/ja/docs/Web/JavaScript/Guide) - 基礎から応用まで
- [JavaScript リファレンス](https://developer.mozilla.org/ja/docs/Web/JavaScript/Reference) - 組み込みオブジェクト、関数
- [Array](https://developer.mozilla.org/ja/docs/Web/JavaScript/Reference/Global_Objects/Array) - 配列メソッド
- [Promise](https://developer.mozilla.org/ja/docs/Web/JavaScript/Reference/Global_Objects/Promise) - 非同期処理

### TypeScript

| リソース | URL | 説明 |
|---|---|---|
| 公式ドキュメント | https://www.typescriptlang.org/docs/ | 公式ハンドブック |
| TypeScript Deep Dive | https://basarat.gitbook.io/typescript/ | 詳細な解説（英語） |
| サバイバルTypeScript | https://typescriptbook.jp/ | 日本語の実践ガイド |

---

## 3. React

### React

| リソース | URL | 説明 |
|---|---|---|
| 公式ドキュメント | https://react.dev/ | 2023年にリニューアル |
| チュートリアル | https://react.dev/learn | 公式チュートリアル |
| API リファレンス | https://react.dev/reference | Hooks、コンポーネントAPI |

**特に読んでおくべきページ**:
- [Thinking in React](https://react.dev/learn/thinking-in-react) - Reactの考え方
- [useState](https://react.dev/reference/react/useState) - 状態管理の基本
- [useEffect](https://react.dev/reference/react/useEffect) - 副作用の処理
- [Rules of Hooks](https://react.dev/reference/rules/rules-of-hooks) - Hooksのルール

### React関連ライブラリ

| ライブラリ | URL | 用途 |
|---|---|---|
| React Router | https://reactrouter.com/ | ルーティング |
| React Query (TanStack Query) | https://tanstack.com/query | データフェッチング |
| Zustand | https://zustand-demo.pmnd.rs/ | シンプルな状態管理 |
| React Hook Form | https://react-hook-form.com/ | フォーム管理 |

---

## 4. Next.js

| リソース | URL | 説明 |
|---|---|---|
| 公式ドキュメント | https://nextjs.org/docs | 網羅的なドキュメント |
| Learn Next.js | https://nextjs.org/learn | 公式インタラクティブチュートリアル |
| App Router | https://nextjs.org/docs/app | App Routerの使い方 |

**特に読んでおくべきページ**:
- [Routing Fundamentals](https://nextjs.org/docs/app/building-your-application/routing) - ルーティングの基本
- [Data Fetching](https://nextjs.org/docs/app/building-your-application/data-fetching) - データ取得パターン
- [Server Components](https://nextjs.org/docs/app/building-your-application/rendering/server-components) - サーバーコンポーネント

---

## 5. Canvas API / Web API

| リソース | URL | 説明 |
|---|---|---|
| MDN Canvas API | https://developer.mozilla.org/ja/docs/Web/API/Canvas_API | Canvas APIリファレンス |
| Canvas チュートリアル | https://developer.mozilla.org/ja/docs/Web/API/Canvas_API/Tutorial | 基礎からのチュートリアル |
| Fetch API | https://developer.mozilla.org/ja/docs/Web/API/Fetch_API | HTTPリクエスト |

---

## 6. 開発ツール

### Git

| リソース | URL | 説明 |
|---|---|---|
| Pro Git | https://git-scm.com/book/ja/v2 | 無料の日本語書籍 |
| GitHub Docs | https://docs.github.com/ja | GitHub公式ドキュメント |
| Learn Git Branching | https://learngitbranching.js.org/?locale=ja | インタラクティブ学習 |

### Docker

| リソース | URL | 説明 |
|---|---|---|
| 公式ドキュメント | https://docs.docker.com/ | Docker公式 |
| Docker Curriculum | https://docker-curriculum.com/ | 初心者向けチュートリアル |
| Play with Docker | https://labs.play-with-docker.com/ | ブラウザでDocker体験 |

### VS Code

| リソース | URL | 説明 |
|---|---|---|
| 公式ドキュメント | https://code.visualstudio.com/docs | VS Code公式 |
| 便利な拡張機能 | https://marketplace.visualstudio.com/ | 拡張機能マーケット |

---

## 7. コミュニティ・Q&Aサイト

### 質問サイト

| サイト | URL | 説明 |
|---|---|---|
| Stack Overflow | https://stackoverflow.com/ | 世界最大のQ&Aサイト |
| Qiita | https://qiita.com/ | 日本語の技術情報共有 |
| Zenn | https://zenn.dev/ | 日本語の技術情報・書籍 |
| teratail | https://teratail.com/ | 日本語のQ&Aサイト |

### コミュニティ

| コミュニティ | URL | 説明 |
|---|---|---|
| Reddit r/webdev | https://reddit.com/r/webdev | Web開発コミュニティ |
| Reddit r/reactjs | https://reddit.com/r/reactjs | Reactコミュニティ |
| Discord (各プロジェクト) | - | 公式Discordサーバー |

---

## 8. おすすめのYouTubeチャンネル・学習プラットフォーム

### 日本語チャンネル

| チャンネル | 説明 |
|---|---|
| しまぶーのIT大学 | Web開発全般、わかりやすい解説 |
| トラハック | プログラミング、Web開発 |
| たにぐちまこと | JavaScript、React |

### 英語チャンネル

| チャンネル | 説明 |
|---|---|
| Fireship | 短時間で技術を解説、トレンド情報 |
| Traversy Media | Web開発チュートリアル |
| Web Dev Simplified | JavaScript、React |
| The Net Ninja | 幅広い技術のチュートリアル |
| Theo - t3.gg | Next.js、TypeScript、モダンWeb開発 |

### 学習プラットフォーム

| プラットフォーム | URL | 説明 |
|---|---|---|
| freeCodeCamp | https://www.freecodecamp.org/ | 無料の学習プラットフォーム |
| Codecademy | https://www.codecademy.com/ | インタラクティブな学習 |
| Udemy | https://www.udemy.com/ | 有料コース（セール時お得） |
| Progate | https://prog-8.com/ | 日本語、初心者向け |

---

## 9. 次のステップとして学ぶべき技術

本チュートリアルシリーズを完了した後、以下の技術を学ぶことをおすすめします：

### フロントエンド

| 技術 | 説明 | 学習リソース |
|---|---|---|
| TypeScript | 型安全なJavaScript | https://typescriptbook.jp/ |
| Tailwind CSS | ユーティリティファーストCSS | https://tailwindcss.com/docs |
| Vite | 高速ビルドツール | https://vitejs.dev/ |

### バックエンド

| 技術 | 説明 | 学習リソース |
|---|---|---|
| SQLAlchemy | Python ORM | https://www.sqlalchemy.org/ |
| Alembic | データベースマイグレーション | https://alembic.sqlalchemy.org/ |
| Celery | 非同期タスクキュー | https://docs.celeryq.dev/ |

### インフラ・DevOps

| 技術 | 説明 | 学習リソース |
|---|---|---|
| AWS / GCP / Azure | クラウドプラットフォーム | 各公式ドキュメント |
| Vercel | Next.jsのデプロイ | https://vercel.com/docs |
| GitHub Actions | CI/CD | https://docs.github.com/ja/actions |

### データベース

| 技術 | 説明 | 学習リソース |
|---|---|---|
| PostgreSQL | リレーショナルDB | https://www.postgresql.org/docs/ |
| Redis | インメモリDB、キャッシュ | https://redis.io/docs/ |
| MongoDB | NoSQL DB | https://www.mongodb.com/docs/ |

### その他

| 技術 | 説明 | 学習リソース |
|---|---|---|
| GraphQL | クエリ言語 | https://graphql.org/learn/ |
| WebSocket | リアルタイム通信 | MDN WebSocket API |
| Testing | テスト（Jest, Pytest） | 各公式ドキュメント |

---

## 10. 効果的なドキュメントの読み方

### 1. 公式ドキュメントを読む習慣をつける

- **最新情報**は常に公式ドキュメントにある
- **正確な情報**は公式が最も信頼できる
- 英語が苦手でも、コード例は理解しやすい

### 2. 段階的に読む

1. **Getting Started** - まず動かしてみる
2. **Tutorial** - 基本的な使い方を学ぶ
3. **Guides** - 特定のトピックを深く学ぶ
4. **API Reference** - 詳細な仕様を確認

### 3. 検索を活用する

- 公式ドキュメント内検索
- `site:docs.djangoproject.com キーワード` でGoogle検索
- バージョンに注意（古い情報に注意）

### 4. コード例を実際に動かす

- コピペで終わらせない
- 少し変更して挙動を確認
- 自分のプロジェクトに応用

---

## まとめ

| 目的 | 最初に見るべきリソース |
|---|---|
| 基本的な使い方を知りたい | 公式チュートリアル |
| APIの詳細を知りたい | 公式APIリファレンス |
| エラーを解決したい | Stack Overflow、公式Issue |
| トレンドを知りたい | YouTube、Reddit、Zenn |
| 実践的なプロジェクトを見たい | GitHub |

## 次のステップ

- [学習ロードマップと進捗確認チェックリスト](./03_roadmap.md)
- [トラブルシューティングガイド](./01_troubleshooting.md)
