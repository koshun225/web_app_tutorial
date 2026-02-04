# Next.js基礎

## 学習目標

- Next.jsのApp Routerを理解する
- SSR/SSGの使い分けができるようになる
- Server Actionsを実装できる
- フルスタックWebアプリケーションの基礎を習得する

## 概要

このセクションでは、ReactベースのフルスタックフレームワークNext.jsを学びます。Next.jsは、Vercel社が開発したReactフレームワークで、サーバーサイドレンダリング（SSR）、静的サイト生成（SSG）、API Routes、Server Actionsなどの機能を標準で提供します。

## チュートリアル一覧

### 1. [Next.js入門：プロジェクトセットアップ](01_nextjs_setup.md)
- Next.jsとは何か
- create-next-appでプロジェクト作成
- App Routerのディレクトリ構造
- Server ComponentsとClient Components

### 2. [Next.jsファイルルーティング](02_nextjs_routing.md)
- ファイルベースルーティングの仕組み
- 静的ルートと動的ルート
- layout.jsとpage.jsの役割
- Linkコンポーネントによるナビゲーション

### 3. [Next.js SSR/SSG/CSR](03_nextjs_rendering.md)
- SSR、SSG、CSRの違い
- Server ComponentsとClient Componentsの使い分け
- データフェッチングパターン
- ISR（Incremental Static Regeneration）

### 4. [Next.js API RoutesとServer Actions](04_nextjs_api.md)
- API Routesの基本
- CRUD APIの実装
- Server Actionsの基本
- フォーム送信とServer Actionsの統合

## 前提知識

このセクションを始める前に、以下のチュートリアルを完了していることを推奨します：

- [React基礎チュートリアル](../06_react/README.md)
  - コンポーネントとprops
  - Hooks（useState, useEffect）
  - イベント処理とフォーム

- [JavaScript基礎チュートリアル](../04_javascript/README.md)
  - ES6+基本構文
  - 非同期処理とPromise

## 学習の流れ

```
1. Next.js入門
   └── プロジェクト作成、基本構造を理解

2. ファイルルーティング
   └── ページ構造とナビゲーション

3. SSR/SSG/CSR
   └── レンダリング方式の使い分け

4. API RoutesとServer Actions
   └── バックエンド機能の実装
```

## Next.jsとReactの比較

| 項目 | React（Vite） | Next.js |
|------|--------------|---------|
| 種類 | ライブラリ | フレームワーク |
| ルーティング | 別途ライブラリが必要 | ファイルベースで自動 |
| レンダリング | クライアントサイドのみ | SSR/SSG/CSR選択可能 |
| API開発 | 別サーバーが必要 | API Routes内蔵 |
| SEO | 難しい（追加設定必要） | 標準でSEO対応 |

## 次のステップ

Next.js基礎を習得したら、フルスタック統合プロジェクトを学びましょう：
- [フルスタック統合チュートリアル](../08_fullstack/README.md)

## 参考リソース

- [Next.js公式ドキュメント](https://nextjs.org/docs)
- [Next.js Learn（公式チュートリアル）](https://nextjs.org/learn)
- [Vercel公式サイト](https://vercel.com/)
