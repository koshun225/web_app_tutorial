# Research & Design Decisions

---
**Purpose**: 本ドキュメントは、webapp-tutorialの技術設計を裏付ける調査結果、アーキテクチャ評価、および設計判断の根拠を記録する。

**Usage**:
- ディスカバリーフェーズで実施した調査活動と成果を記録
- design.mdには収まらない詳細な技術判断のトレードオフを文書化
- 将来の監査や再利用のための参考情報とエビデンスを提供
---

## Summary
- **Feature**: `webapp-tutorial`
- **Discovery Scope**: New Feature (greenfield) - 完全な学習プラットフォームシステムの新規構築
- **Key Findings**:
  - FastAPI + Next.js App Routerの組み合わせが2026年のモダンフルスタック開発のベストプラクティス
  - チュートリアルシステムには進捗追跡、段階的学習パス、インタラクティブなコード例が必須
  - Canvas APIを用いた画像処理はブラウザネイティブ機能で実装可能、外部ライブラリ不要

## Research Log

### FastAPI アーキテクチャとベストプラクティス (2026)

- **Context**: Pythonバックエンドとして、FastAPIとDjangoの選択肢がある中で、チュートリアル教材として最適な構造を調査
- **Sources Consulted**:
  - [FastAPI Official Documentation](https://fastapi.tiangolo.com/)
  - [FastAPI Best Practices - GitHub](https://github.com/zhanymkanov/fastapi-best-practices)
  - [Structuring a FastAPI Project - DEV Community](https://dev.to/mohammad222pr/structuring-a-fastapi-project-best-practices-53l6)

- **Findings**:
  - FastAPIはPython 3.7+の型ヒントを活用し、開発時のバグ検出が容易
  - 公式推奨構造: `app/`パッケージ配下に`main.py`, `dependencies.py`, `routers/`サブパッケージ
  - Pydanticモデルによるデータバリデーションが標準装備
  - 自動生成されるSwagger UIドキュメント（OpenAPI仕様）が学習者の理解を助ける
  - ASGI準拠で非同期処理（async/await）がネイティブサポート
  - SOLID原則、DAO、Service Layer、Dependency Injectionパターンの適用が推奨される

- **Implications**:
  - FastAPIは型安全性と自己文書化機能により、教材として優れた選択肢
  - チュートリアルでは段階的に複雑度を上げる構成（基本→CRUD→非同期→DI）が効果的
  - CORSミドルウェアの設定が必須（フロントエンドとの統合のため）

### Next.js 15/16 App Router アーキテクチャ (2026)

- **Context**: React学習からNext.jsへの移行経路として、Pages RouterとApp Routerの選択を検討
- **Sources Consulted**:
  - [Next.js Official Site](https://nextjs.org)
  - [Next.js 15: App Router Senior Guide - Medium](https://medium.com/@livenapps/next-js-15-app-router-a-complete-senior-level-guide-0554a2b820f7)
  - [Next.js Architecture in 2026 - yogijs.tech](https://www.yogijs.tech/blog/nextjs-project-architecture-app-router)

- **Findings**:
  - Next.js 16が最新版、App Routerがデフォルト推奨アプローチ（2025-2026）
  - React Server Components (RSC)により、サーバーサイドでのコンポーネントレンダリングが可能
  - Server Actionsでクライアント-サーバー間のAPI層を省略可能
  - ファイルシステムベースのルーティング、nested layoutsが標準装備
  - SSR/SSG/ISRの柔軟なレンダリング戦略
  - Server-first、Client-islands パターンが主流（必要な部分のみクライアントハイドレーション）
  - Turbopack（Rustベース）による高速ビルド

- **Implications**:
  - 新規プロジェクトではApp Routerを採用すべき（Pages Routerは legacy）
  - チュートリアルでは、React基礎→Next.js App Router→RSC→Server Actionsの順で段階的に学習
  - 学習曲線: JavaScript基礎→React（コンポーネント、hooks）→Next.js App Router

### Canvas API とインタラクティブ描画 (2026)

- **Context**: 画像上に図形を描画するインタラクティブ機能の実装方法を調査
- **Sources Consulted**:
  - [Canvas API - MDN](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API)
  - [Canvas Tutorial - MDN](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial)
  - [Mastering 2D Drawing - Reintech](https://reintech.io/blog/mastering-2d-drawing-html5-canvas-api-tips)

- **Findings**:
  - Canvas APIはブラウザネイティブ機能、外部ライブラリ不要
  - デフォルトサイズ: 300x150px（width/height属性で明示的に設定すべき）
  - `getBoundingClientRect()`でマウス座標をCanvas座標系に変換
  - `requestAnimationFrame`を用いたアニメーション最適化
  - OffscreenCanvas APIによるWorkerスレッドでの非ブロッキング描画（advanced）
  - パフォーマンス最適化: 変更箇所のみ再描画、レイヤー分離

- **Implications**:
  - 初級: 基本図形描画（矩形、円、線）
  - 中級: マウスイベントによるインタラクティブ描画、座標変換
  - 上級: requestAnimationFrame、Canvas画像エクスポート（toDataURL/toBlob）
  - React/Next.jsとの統合: useRefでCanvas要素参照、useEffect内で描画処理

### Django REST Framework + React 統合とCORS (2026)

- **Context**: Django RESTフレームワークとReact/Next.jsフロントエンドの接続方法を調査
- **Sources Consulted**:
  - [Django REST Framework - CORS Documentation](https://www.django-rest-framework.org/topics/ajax-csrf-cors/)
  - [Django CORS Guide - StackHawk](https://www.stackhawk.com/blog/django-cors-guide/)
  - [Django and React Integration - Medium](https://priyanshuguptaofficial.medium.com/django-and-react-integration-b712321a5232)

- **Findings**:
  - `django-cors-headers`パッケージが業界標準のCORS解決策（2026年も継続メンテナンス）
  - 開発環境: React（localhost:3000/5173）とDjango（localhost:8000）間でCORS設定必要
  - 本番環境: `CORS_ALLOW_ALL_ORIGINS=True`はセキュリティリスク、nginx/Traefik等のリバースプロキシ経由で同一ドメイン化推奨
  - Django REST FrameworkのSerializerでデータバリデーション
  - 認証: Session Auth, Token Auth, JWT の選択肢

- **Implications**:
  - チュートリアルでは開発環境向けにdjango-cors-headersの基本設定を解説
  - セキュリティのベストプラクティス（CORS_ALLOWED_ORIGINS指定）を明記
  - 本番環境への移行時の注意点（リバースプロキシ構成）を補足

### 教育プラットフォーム アーキテクチャと進捗管理

- **Context**: チュートリアルシステムに必要な進捗追跡、段階的学習パスの設計パターンを調査
- **Sources Consulted**:
  - [E-learning Platform Architecture - Hygraph](https://hygraph.com/blog/elearning-platform-architecture)
  - [CBE Learning Platform Architecture](https://eliterate.us/cbe-learning-platform-architecture-white-paper/)
  - [Student Progress Tracking - Glance](https://thisisglance.com/learning-centre/how-do-i-track-student-progress-effectively-in-my-educational-app)

- **Findings**:
  - 学習者インターフェース: プロフィール、コース一覧、進捗追跡、コミュニケーション機能
  - 進捗追跡の粒度: レッスン、モジュール、クイズ、動画再生位置まで細かく記録
  - 分析機能: コース完了率、成績、学習者アクティビティのダッシュボード
  - Competency-Based Education (CBE): スキルツリーを第一級市民として扱う（コースを横断したスキル追跡）
  - エンゲージメント: 進捗表示、リーダーボード、バッチベースコホート、マイルストーン

- **Implications**:
  - チュートリアルシステムでは、各チュートリアルの完了状態、進捗率を記録
  - 学習パス: 初級→中級→上級の段階設計、前提条件チェック
  - 成果物の提出・確認機能（コード例の動作確認）
  - 今後の拡張: スキルベース管理、学習者分析ダッシュボード

## Architecture Pattern Evaluation

| Option | Description | Strengths | Risks / Limitations | Notes |
|--------|-------------|-----------|---------------------|-------|
| Monolithic (Django Fullstack) | Djangoでバックエンド+テンプレートでフロントエンド | シンプル、デプロイ容易 | React/Next.js学習に不向き、モダンSPA体験不足 | 要件外：モダンフロントエンド学習が必須 |
| Microservices | FastAPI, Django, Next.jsを独立サービス化 | 技術スタック多様性、スケーラビリティ | 初学者には複雑すぎる、運用コスト高 | オーバーエンジニアリング |
| **Modular Monolith (選択)** | FastAPI（またはDjango）バックエンド + Next.js SPA フロントエンド | 関心の分離、学習目標に合致、デプロイ単純 | バックエンド選択肢が複数（FastAPI/Django） | 段階的学習に最適：各技術を独立して学習可能 |
| Serverless (Vercel + Supabase) | Next.js API Routes + Supabase | インフラ管理不要、スケール自動 | バックエンドPython学習の機会喪失 | 要件外：Python学習が必須 |

**選択理由**: Modular Monolith（バックエンドAPI + SPAフロントエンド）
- バックエンド（FastAPI/Django）とフロントエンド（React/Next.js）を明確に分離
- REST APIを介した通信により、各技術スタックを独立して学習可能
- デプロイは2つのアプリケーション（バックエンドサーバー + フロントエンドSPA）として管理
- 初学者でも理解可能な複雑度、かつモダンな開発手法を体験

## Design Decisions

### Decision: バックエンドフレームワーク（FastAPI vs Django）

- **Context**: Python経験者向けチュートリアルで、FastAPIとDjangoの両方を扱うか、片方に絞るか
- **Alternatives Considered**:
  1. FastAPIのみに集中 — モダン、型安全、非同期処理、軽量API開発に最適
  2. Djangoのみに集中 — フルスタック、ORM強力、管理画面標準装備
  3. 両方を並行して教える — 技術選択の幅が広がるが、学習負荷増大

- **Selected Approach**: 両方を段階的に教える（FastAPI基礎→Django基礎→統合プロジェクトで選択）
  - FastAPIチュートリアル: REST API、非同期処理、Pydantic、Swagger UI
  - Djangoチュートリアル: MTV、ORM、管理画面、Django REST Framework
  - 統合プロジェクトでは学習者が好みのバックエンドを選択

- **Rationale**:
  - 要件11種類のうちRequirement 2（FastAPI）とRequirement 3（Django）が明示的に存在
  - 両方を学ぶことで、軽量API（FastAPI）とフルスタック（Django）の使い分けを理解
  - 実務では両方の知識が役立つ場面が多い

- **Trade-offs**:
  - メリット: 技術選択の判断基準を習得、実務での適応力向上
  - デメリット: 学習時間増加、チュートリアルコンテンツ量増大

- **Follow-up**: 学習者のフィードバックを元に、FastAPI優先/Django優先の推奨経路を明確化

### Decision: Next.js App Router vs Pages Router

- **Context**: React学習後のNext.js導入で、Pages RouterとApp Routerのどちらを教えるか
- **Alternatives Considered**:
  1. Pages Router — レガシーだが情報量多い、学習リソース豊富
  2. App Router — 2026年の標準、React Server Components対応

- **Selected Approach**: App Router一択（Pages Routerは触れない）
  - Next.js 15/16のApp Router、React Server Components、Server Actions
  - ファイルシステムルーティング、nested layouts、データフェッチングパターン

- **Rationale**:
  - Next.js公式が2025-2026にApp Routerをデフォルト推奨
  - 新規プロジェクトではApp Routerが業界標準
  - Server Componentsは今後のReact開発の主流

- **Trade-offs**:
  - メリット: 最新のベストプラクティス習得、将来性
  - デメリット: 既存のPages Router情報との混在リスク（学習者が混乱する可能性）

- **Follow-up**: チュートリアル内で「App Router vs Pages Router」の違いを簡潔に説明し、学習者の判断をサポート

### Decision: チュートリアル構成（Markdown vs インタラクティブプラットフォーム）

- **Context**: 教材の提供形式として、静的ドキュメントか動的Webアプリか
- **Alternatives Considered**:
  1. Markdownベースの静的ドキュメント — シンプル、GitHub/Docsサイトで公開容易
  2. インタラクティブWebプラットフォーム — 進捗追跡、コードエディタ統合、リアルタイムフィードバック

- **Selected Approach**: Markdownベースドキュメント + 参考実装コード + 動作確認手順
  - 各チュートリアルはMarkdownドキュメント（README.md）
  - サンプルコードはGitHubリポジトリで提供
  - 学習者は手元の環境で実装・実行
  - 将来的にインタラクティブ化の余地を残す（requirements.mdの進捗追跡要件）

- **Rationale**:
  - 初期実装の複雑度を抑える（インタラクティブプラットフォームは大規模開発）
  - Markdownは読みやすく、GitHubで管理しやすい
  - 学習者は実際の開発環境（VSCode等）で手を動かす体験を重視

- **Trade-offs**:
  - メリット: 実装コスト低、保守容易、Gitでバージョン管理
  - デメリット: 進捗追跡やリアルタイムフィードバック機能なし（将来拡張で対応）

- **Follow-up**: Phase 2でインタラクティブプラットフォーム版を検討（進捗管理DB、コードエディタ統合）

### Decision: 型安全性の方針（TypeScript vs JavaScript）

- **Context**: フロントエンド学習でTypeScriptを導入するか、JavaScriptのみか
- **Alternatives Considered**:
  1. JavaScript（ES6+）のみ — 学習曲線緩やか、React基礎に集中
  2. TypeScriptを初期から導入 — 型安全性、実務での標準

- **Selected Approach**: 段階的TypeScript導入
  - JavaScript基礎（Requirement 4）ではJavaScript（ES6+）
  - React基礎（Requirement 6）でもまずJavaScript
  - Next.js（Requirement 7）でTypeScriptを導入（オプション扱い）
  - 統合プロジェクト（Requirement 8）ではTypeScript推奨

- **Rationale**:
  - JavaScript初学者には、まず動的型付けで基本を理解
  - Reactの概念（コンポーネント、props、state）を型の複雑さなしで習得
  - Next.jsではTypeScriptがデフォルトサポート、自然な移行タイミング

- **Trade-offs**:
  - メリット: 段階的学習、挫折リスク低減
  - デメリット: 実務ではTypeScript前提のプロジェクトが多く、早期導入も一案

- **Follow-up**: TypeScript入門チュートリアルを別途作成（型定義、インターフェース、ジェネリクス）

## Risks & Mitigations

- **Risk 1: 学習範囲の広さによる挫折** — 11要件すべてをカバーすると学習時間が膨大
  - Mitigation: 必須パス（FastAPI→JavaScript→React→統合）とオプション（Django、Next.js）に分離、学習者が選択可能に

- **Risk 2: 技術スタックのバージョン陳腐化** — 2026年時点の最新技術が1-2年後には古くなる
  - Mitigation: ドキュメント冒頭に「執筆時点バージョン」を明記、定期的なアップデート計画

- **Risk 3: 環境構築の失敗** — Python仮想環境、Node.js、パッケージ依存関係のトラブル
  - Mitigation: 詳細なセットアップガイド、Dockerイメージ提供、トラブルシューティングセクション

- **Risk 4: コード品質評価の主観性** — 「良いコード」の基準が学習者によって異なる
  - Mitigation: 具体的なチェックリスト、ESLint/Prettier設定例、コードレビューのベストプラクティス文書化

## References

### Official Documentation
- [FastAPI Official Documentation](https://fastapi.tiangolo.com/) — FastAPIの公式ドキュメント、チュートリアル、API仕様
- [Django Project](https://www.djangoproject.com/) — Django公式サイト、バージョン情報
- [Django REST Framework](https://www.django-rest-framework.org/) — DRF公式ドキュメント、CORS設定ガイド
- [Next.js Official Site](https://nextjs.org) — Next.js公式サイト、App Routerドキュメント
- [React Documentation](https://react.dev/) — React公式ドキュメント（2023リニューアル版）
- [Canvas API - MDN](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API) — MDNのCanvas API リファレンス

### Best Practices & Guides
- [FastAPI Best Practices - GitHub](https://github.com/zhanymkanov/fastapi-best-practices) — スタートアップでの実践的FastAPIパターン集
- [Next.js 15 App Router Senior Guide - Medium](https://medium.com/@livenapps/next-js-15-app-router-a-complete-senior-level-guide-0554a2b820f7) — 上級者向けApp Routerガイド
- [Next.js Architecture 2026 - yogijs.tech](https://www.yogijs.tech/blog/nextjs-project-architecture-app-router) — Server-first、Client-islands パターン解説
- [Django CORS Guide - StackHawk](https://www.stackhawk.com/blog/django-cors-guide/) — Django CORSセキュリティガイド

### Educational Platform Architecture
- [E-learning Platform Architecture - Hygraph](https://hygraph.com/blog/elearning-platform-architecture) — 教育プラットフォームの設計パターン
- [CBE Learning Platform Architecture](https://eliterate.us/cbe-learning-platform-architecture-white-paper/) — Competency-Based Educationアーキテクチャ
- [Student Progress Tracking - Glance](https://thisisglance.com/learning-centre/how-do-i-track-student-progress-effectively-in-my-educational-app) — 進捗追跡のベストプラクティス
