# Requirements Document

## Project Description (Input)
ウェブアプリ開発の教材をあなたに作ってほしい。簡単なウェブアプリ開発を通じて、私にウェブアプリ開発に必要な知識を教えて。
私はpythonは普段から使用している。Javascriptは基礎の基礎くらいは知っている程度。
Javascriptとpythonを使ったwebアプリ開発をしたい。
Django, FastAPIあたりを扱ってみたい。
また、画像上に図形を書いたりする処理をjavascriptで実装したい。
他にもチュートリアルを通じてJavascriptの知識をつけ、自身で実装したり、claude codeが書いたコードを評価できるようになりたい。
reactとかNext.jsとかを扱ってみたい。(詳細は全く知らないけど、よく聞くからやってみたいだけ)
他にも必要な知識があれば教えてほしい。

## Introduction
本ドキュメントは、Python経験者がJavaScriptとモダンなWebフレームワークを学習するための実践的なチュートリアル教材の要件を定義する。教材は段階的な学習体験を提供し、バックエンド(Django/FastAPI)、フロントエンド(React/Next.js)、およびCanvas APIを用いた画像処理の実装を通じて、フルスタックWeb開発の基礎を習得できる内容とする。

## Requirements

### Requirement 1: チュートリアル構成と学習パス
**Objective:** As a 学習者, I want 段階的に難易度が上がるチュートリアル構成, so that 基礎から応用まで体系的にWeb開発スキルを習得できる

#### Acceptance Criteria
1. The チュートリアルシステム shall 初級・中級・上級の3段階の学習パスを提供する
2. When 学習者がチュートリアルを開始する, the チュートリアルシステム shall 前提知識(Python基礎、JavaScript基礎)を明示する
3. When 学習者が各チュートリアルを完了する, the チュートリアルシステム shall 次のステップへの推奨経路を提示する
4. The チュートリアルシステム shall 各チュートリアルに学習目標と期待される成果物を含める
5. The チュートリアルシステム shall コード例、実装手順、および解説を含む完全な教材を提供する

### Requirement 2: Pythonバックエンド開発(FastAPI)
**Objective:** As a Python経験者, I want FastAPIを使った基本的なREST APIの実装方法を学ぶ, so that モダンなPythonバックエンドの開発手法を習得できる

#### Acceptance Criteria
1. The FastAPIチュートリアル shall プロジェクトのセットアップから実行までの手順を含む
2. When 学習者がFastAPIチュートリアルを実施する, the チュートリアル shall CRUDエンドポイントの実装例を提供する
3. The FastAPIチュートリアル shall 非同期処理(async/await)の基本的な使用方法を解説する
4. The FastAPIチュートリアル shall Pydanticを用いたデータバリデーションの実装例を含む
5. The FastAPIチュートリアル shall CORS設定とフロントエンドとの統合方法を解説する
6. When 学習者がAPIエンドポイントを実装する, the チュートリアル shall 自動生成されるSwagger UIドキュメントの活用方法を示す

### Requirement 3: Pythonバックエンド開発(Django)
**Objective:** As a Python経験者, I want Djangoを使ったWebアプリケーションの基礎を学ぶ, so that フルスタックフレームワークでの開発手法を理解できる

#### Acceptance Criteria
1. The Djangoチュートリアル shall プロジェクトとアプリケーションの作成手順を含む
2. The Djangoチュートリアル shall モデル、ビュー、テンプレートの基本構造を解説する
3. When 学習者がDjangoでデータベース操作を学ぶ, the チュートリアル shall ORMを用いたCRUD操作の実装例を提供する
4. The Djangoチュートリアル shall Django REST Frameworkを用いたAPI開発の基礎を含む
5. The Djangoチュートリアル shall 管理画面(Django Admin)の活用方法を示す
6. The Djangoチュートリアル shall マイグレーション管理の基本を解説する

### Requirement 4: JavaScript基礎強化
**Objective:** As a JavaScript初学者, I want モダンなJavaScript(ES6+)の基本文法と概念を学ぶ, so that React/Next.jsなどのフレームワークを理解するための基礎を身につける

#### Acceptance Criteria
1. The JavaScript基礎チュートリアル shall let/const、アロー関数、分割代入などのES6+構文を解説する
2. The JavaScript基礎チュートリアル shall 配列メソッド(map, filter, reduce)の実用的な例を提供する
3. The JavaScript基礎チュートリアル shall 非同期処理(Promise, async/await)の基本を実例とともに解説する
4. The JavaScript基礎チュートリアル shall モジュールシステム(import/export)の使用方法を示す
5. When 学習者がJavaScriptの基本を学ぶ, the チュートリアル shall DOM操作の基礎的な例を含む
6. The JavaScript基礎チュートリアル shall イベント処理とコールバック関数の概念を解説する

### Requirement 5: Canvas APIと画像処理
**Objective:** As a 学習者, I want Canvas APIを使った画像上への図形描画を実装する方法を学ぶ, so that インタラクティブな画像処理機能を開発できる

#### Acceptance Criteria
1. The Canvas APIチュートリアル shall HTML Canvasの基本的なセットアップ方法を解説する
2. When 学習者がCanvas描画を学ぶ, the チュートリアル shall 基本図形(矩形、円、線)の描画方法を実例で示す
3. The Canvas APIチュートリアル shall 画像の読み込みとCanvas上への表示方法を含む
4. The Canvas APIチュートリアル shall マウスイベントを用いたインタラクティブな描画機能の実装例を提供する
5. When 学習者が図形描画を実装する, the チュートリアル shall 座標変換とスタイル設定(色、線幅など)の方法を解説する
6. The Canvas APIチュートリアル shall Canvas画像のエクスポート(toDataURL, toBlob)の方法を示す
7. The Canvas APIチュートリアル shall アニメーションの基礎(requestAnimationFrame)を含む

### Requirement 6: React基礎
**Objective:** As a JavaScript学習者, I want Reactの基本概念とコンポーネント開発を学ぶ, so that モダンなフロントエンド開発の基礎を習得できる

#### Acceptance Criteria
1. The Reactチュートリアル shall Reactプロジェクトのセットアップ方法(Vite/Create React App)を解説する
2. The Reactチュートリアル shall コンポーネント、JSX、propsの基本概念を実例とともに説明する
3. When 学習者がReactの状態管理を学ぶ, the チュートリアル shall useStateフックの使用方法と実装例を提供する
4. The Reactチュートリアル shall useEffectフックを用いた副作用処理の基礎を解説する
5. The Reactチュートリアル shall イベントハンドリングとフォーム処理の実装例を含む
6. When 学習者がReactコンポーネントを作成する, the チュートリアル shall コンポーネントの分割と再利用の基本原則を示す
7. The Reactチュートリアル shall APIからのデータ取得(fetch/axios)とReactでの表示方法を含む

### Requirement 7: Next.js基礎
**Objective:** As a React学習者, I want Next.jsのファイルベースルーティングとSSRの基礎を学ぶ, so that 本番環境を想定したモダンなWebアプリケーションを構築できる

#### Acceptance Criteria
1. The Next.jsチュートリアル shall Next.jsプロジェクトの作成とディレクトリ構造を解説する
2. The Next.jsチュートリアル shall App RouterまたはPages Routerを用いたルーティングの基礎を含む
3. When 学習者がNext.jsのレンダリング方式を学ぶ, the チュートリアル shall SSR、SSG、CSRの違いと使い分けを解説する
4. The Next.jsチュートリアル shall APIルート(API Routes)を用いたバックエンド統合の基礎を示す
5. The Next.jsチュートリアル shall 画像最適化(next/image)とメタデータ管理の基本を含む
6. When 学習者がNext.jsアプリケーションを構築する, the チュートリアル shall データフェッチングパターン(getServerSideProps, getStaticProps等)の基礎を解説する

### Requirement 8: フルスタック統合プロジェクト
**Objective:** As a 学習者, I want バックエンド(FastAPI/Django)とフロントエンド(React/Next.js)を統合した実践的なプロジェクトを構築する, so that 学習した技術を総合的に活用できる

#### Acceptance Criteria
1. The 統合プロジェクトチュートリアル shall FastAPIまたはDjangoバックエンドとReact/Next.jsフロントエンドの接続方法を示す
2. When 学習者がフルスタックアプリを構築する, the チュートリアル shall 認証・認可の基本実装例を含む
3. The 統合プロジェクトチュートリアル shall 環境変数管理とCORS設定の実践的な方法を解説する
4. The 統合プロジェクトチュートリアル shall データベース(SQLite/PostgreSQL)との連携を含む
5. The 統合プロジェクトチュートリアル shall Canvas機能を含むインタラクティブなUIコンポーネントの実装例を提供する
6. When 学習者がアプリケーションをデプロイする, the チュートリアル shall 基本的なデプロイメント手順(開発環境から本番環境への移行)を示す

### Requirement 9: 開発環境とツール
**Objective:** As a 学習者, I want モダンなWeb開発で使用される標準的なツールとワークフローを理解する, so that 効率的な開発環境を構築できる

#### Acceptance Criteria
1. The 開発環境チュートリアル shall Node.jsとnpm/yarnの基本的な使用方法を解説する
2. The 開発環境チュートリアル shall Python仮想環境(venv/virtualenv)とパッケージ管理(pip/poetry)の基礎を含む
3. The 開発環境チュートリアル shall Gitを用いた基本的なバージョン管理ワークフローを示す
4. The 開発環境チュートリアル shall ブラウザ開発者ツールの基本的な使用方法を解説する
5. When 学習者が開発環境を構築する, the チュートリアル shall ESLint/Prettierなどのコード品質ツールの導入方法を含む
6. The 開発環境チュートリアル shall 環境変数の管理方法(.envファイル)を解説する

### Requirement 10: コード品質評価とベストプラクティス
**Objective:** As a 学習者, I want 良いコードと悪いコードを判断する基準を学ぶ, so that AIが生成したコードを評価し、自身でも品質の高いコードを書けるようになる

#### Acceptance Criteria
1. The コード品質チュートリアル shall 可読性の高いコードの特徴(命名規則、関数の責任分離など)を実例で示す
2. The コード品質チュートリアル shall 一般的なアンチパターンとその改善方法を解説する
3. When 学習者がコードレビューを学ぶ, the チュートリアル shall セキュリティの基本(XSS、CSRF、SQLインジェクション対策)を含む
4. The コード品質チュートリアル shall エラーハンドリングとログ出力のベストプラクティスを示す
5. The コード品質チュートリアル shall パフォーマンスの基本的な考慮事項を解説する
6. The コード品質チュートリアル shall テストの基礎(単体テスト、統合テストの概念)を含む
7. When 学習者がAI生成コードを評価する, the チュートリアル shall チェックすべき観点(セキュリティ、保守性、効率性)を明示する

### Requirement 11: ドキュメンテーションと学習サポート
**Objective:** As a 学習者, I want 各チュートリアルに詳細な解説と参考リソースが含まれる, so that 独学で深く理解を進められる

#### Acceptance Criteria
1. The 各チュートリアル shall コード例に対する行ごとの詳細な解説を含む
2. The 各チュートリアル shall よくあるエラーとその解決方法を記載する
3. When 学習者がトピックを深く学びたい場合, the チュートリアル shall 公式ドキュメントや追加学習リソースへのリンクを提供する
4. The 各チュートリアル shall 概念図やアーキテクチャ図を含み、視覚的な理解を助ける
5. The 各チュートリアル shall 実装した機能の動作確認方法を明確に示す
6. When 学習者がチュートリアルを進める, the ドキュメントシステム shall 各ステップで学んだ内容のまとめを提供する
