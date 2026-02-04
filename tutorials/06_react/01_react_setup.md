# React入門：プロジェクトセットアップチュートリアル

## 学習目標

- Reactとは何かを理解する
- Viteを使ってReactプロジェクトを作成できる
- プロジェクト構造を理解する
- 開発サーバーを起動して動作確認できる

## 前提知識

- [ES6+基本構文チュートリアル](../04_javascript/01_es6_basics.md)を完了していること
- [非同期処理とPromiseチュートリアル](../04_javascript/03_async_promise.md)を完了していること
- Node.jsがインストールされていること

## 1. Reactとは

### Reactの概要

React（リアクト）は、Facebookが開発したJavaScriptライブラリです。ユーザーインターフェース（UI）を構築するために使用されます。

### Reactの特徴

| 特徴 | 説明 |
|------|------|
| コンポーネントベース | UIを再利用可能な部品（コンポーネント）に分割 |
| 仮想DOM | 効率的なDOM更新で高速な描画を実現 |
| 宣言的UI | 「どうなるべきか」を記述、Reactが自動で更新 |
| 単方向データフロー | データの流れが明確で予測しやすい |

### なぜReactを学ぶのか

```
// 従来のJavaScript: DOMを直接操作
document.querySelector("#counter").textContent = count;
document.querySelector("#message").style.display = count > 0 ? "block" : "none";

// React: 状態に基づいてUIを宣言的に記述
function Counter() {
    const [count, setCount] = useState(0);
    return (
        <div>
            <span>{count}</span>
            {count > 0 && <p>カウントが増えました！</p>}
        </div>
    );
}
```

Reactを使うと、複雑なUIを管理しやすくなります。

## 2. Viteとは

### Viteの概要

Vite（ヴィート、フランス語で「速い」）は、モダンなフロントエンド開発ツールです。従来のツール（Create React App）よりも高速に動作します。

### ViteとCreate React Appの比較

| 項目 | Vite | Create React App |
|------|------|------------------|
| 起動速度 | 非常に高速 | 遅い |
| ホットリロード | 即座に反映 | 数秒かかる |
| ビルド速度 | 高速 | 遅い |
| 設定 | シンプル | 隠蔽されている |
| 現在の推奨 | ✅ 推奨 | 非推奨（メンテナンス終了） |

2024年以降、新規プロジェクトではViteが推奨されています。

## 3. プロジェクトの作成

### 3.1 Viteでプロジェクトを作成

ターミナルで以下のコマンドを実行します：

```bash
# プロジェクトを作成（my-react-appは任意の名前）
npm create vite@latest my-react-app -- --template react

# プロジェクトディレクトリに移動
cd my-react-app

# 依存関係をインストール
npm install
```

### 3.2 対話形式で作成する場合

テンプレートを指定せずに実行すると、対話形式で選択できます：

```bash
npm create vite@latest my-react-app
```

以下のように選択してください：

```
? Select a framework: › React
? Select a variant: › JavaScript
```

### 3.3 インストール完了の確認

```bash
# バージョン確認
npm --version   # 9.0.0以上
node --version  # 18.0.0以上
```

## 4. プロジェクト構造

作成されたプロジェクトの構造を確認しましょう：

```
my-react-app/
├── node_modules/      # インストールされたパッケージ
├── public/            # 静的ファイル（favicon等）
│   └── vite.svg
├── src/               # ソースコード
│   ├── assets/        # 画像等のアセット
│   │   └── react.svg
│   ├── App.css        # Appコンポーネントのスタイル
│   ├── App.jsx        # メインコンポーネント
│   ├── index.css      # グローバルスタイル
│   └── main.jsx       # エントリーポイント
├── .gitignore         # Git除外設定
├── index.html         # HTMLテンプレート
├── package.json       # プロジェクト設定
├── package-lock.json  # 依存関係のロックファイル
└── vite.config.js     # Vite設定
```

### 重要なファイルの説明

#### index.html

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" type="image/svg+xml" href="/vite.svg" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Vite + React</title>
  </head>
  <body>
    <!-- Reactアプリがマウントされる要素 -->
    <div id="root"></div>
    <!-- JavaScriptモジュールを読み込み -->
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>
```

#### src/main.jsx（エントリーポイント）

```jsx
import { StrictMode } from 'react'           // 開発時の警告を有効化
import { createRoot } from 'react-dom/client' // ReactをDOMにレンダリング
import './index.css'                          // グローバルスタイル
import App from './App.jsx'                   // メインコンポーネント

// #root要素にReactアプリをレンダリング
createRoot(document.getElementById('root')).render(
  <StrictMode>
    <App />
  </StrictMode>,
)
```

**コード解説：**
- `StrictMode`: 開発時に潜在的な問題を検出してくれるラッパー
- `createRoot`: React 18以降の新しいレンダリングAPI
- `<App />`: メインコンポーネントをJSX形式で記述

#### src/App.jsx（メインコンポーネント）

```jsx
import { useState } from 'react'  // 状態管理のためのフック
import reactLogo from './assets/react.svg'
import viteLogo from '/vite.svg'
import './App.css'

function App() {
  // countという状態変数を定義（初期値0）
  const [count, setCount] = useState(0)

  return (
    <>
      <div>
        <a href="https://vite.dev" target="_blank">
          <img src={viteLogo} className="logo" alt="Vite logo" />
        </a>
        <a href="https://react.dev" target="_blank">
          <img src={reactLogo} className="logo react" alt="React logo" />
        </a>
      </div>
      <h1>Vite + React</h1>
      <div className="card">
        <button onClick={() => setCount((count) => count + 1)}>
          count is {count}
        </button>
        <p>
          Edit <code>src/App.jsx</code> and save to see HMR
        </p>
      </div>
      <p className="read-the-docs">
        Click on the Vite and React logos to learn more
      </p>
    </>
  )
}

export default App
```

**コード解説：**
- `useState(0)`: 状態管理フック、countの初期値は0
- `setCount`: countを更新する関数
- `<> </>`: Fragment、複数要素をグループ化
- `onClick={() => setCount(...)}`: クリックイベントハンドラー
- `{count}`: JSX内でJavaScript変数を表示

## 5. 開発サーバーの起動

### 5.1 開発サーバーを起動

```bash
npm run dev
```

以下のような出力が表示されます：

```
  VITE v5.x.x  ready in xxx ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
  ➜  press h + enter to show help
```

### 5.2 ブラウザで確認

`http://localhost:5173/` にアクセスすると、Reactアプリが表示されます。

### 5.3 ホットリロード（HMR）を体験

1. ブラウザでページを開いたまま
2. `src/App.jsx`を編集
3. 保存すると、即座にブラウザに反映される

**試してみよう：**

`src/App.jsx`の`<h1>Vite + React</h1>`を`<h1>Hello React!</h1>`に変更して保存してみてください。

### 5.4 開発サーバーの停止

ターミナルで`Ctrl + C`を押すと停止します。

## 6. シンプルなReactコンポーネント

デフォルトのApp.jsxを、シンプルな内容に書き換えてみましょう：

```jsx
// src/App.jsx
function App() {
  return (
    <div>
      <h1>はじめてのReact</h1>
      <p>Reactへようこそ！</p>
    </div>
  )
}

export default App
```

**ポイント：**
- 関数コンポーネントは関数として定義
- `return`でJSXを返す
- JSXはHTMLに似た構文だが、JavaScriptの中で書く
- `export default`でコンポーネントを外部に公開

## 7. JSXの基本

### JSXとは

JSX（JavaScript XML）は、JavaScript内でHTMLのような構文を書ける拡張構文です。

```jsx
// JSXの例
const element = <h1>Hello, World!</h1>;

// 実際にはこのように変換される（Babelが処理）
const element = React.createElement('h1', null, 'Hello, World!');
```

### JSXのルール

#### 1. 単一のルート要素

```jsx
// ❌ 複数のルート要素はエラー
function Bad() {
  return (
    <h1>タイトル</h1>
    <p>本文</p>
  )
}

// ✅ 単一のルート要素で囲む
function Good() {
  return (
    <div>
      <h1>タイトル</h1>
      <p>本文</p>
    </div>
  )
}

// ✅ Fragmentを使う（余分なDOMを作らない）
function Better() {
  return (
    <>
      <h1>タイトル</h1>
      <p>本文</p>
    </>
  )
}
```

#### 2. className（classではない）

```jsx
// ❌ HTMLのclassは使えない
<div class="container">

// ✅ classNameを使う
<div className="container">
```

#### 3. キャメルケース

```jsx
// ❌ ハイフン区切りは使えない
<button onclick="..." tabindex="0">

// ✅ キャメルケースを使う
<button onClick={...} tabIndex={0}>
```

#### 4. 閉じタグが必須

```jsx
// ❌ 閉じタグ省略は不可
<img src="...">
<input type="text">

// ✅ 閉じタグが必要
<img src="..." />
<input type="text" />
```

### JavaScript式の埋め込み

```jsx
function Greeting() {
  const name = "Alice";
  const age = 25;
  const isLoggedIn = true;

  return (
    <div>
      {/* 変数の表示 */}
      <h1>Hello, {name}!</h1>

      {/* 計算式 */}
      <p>来年は{age + 1}歳です</p>

      {/* 条件分岐 */}
      {isLoggedIn && <p>ログイン中</p>}

      {/* 三項演算子 */}
      <p>{isLoggedIn ? "Welcome!" : "Please login"}</p>
    </div>
  )
}
```

## 8. package.jsonの理解

```json
{
  "name": "my-react-app",
  "private": true,
  "version": "0.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "lint": "eslint .",
    "preview": "vite preview"
  },
  "dependencies": {
    "react": "^18.3.1",
    "react-dom": "^18.3.1"
  },
  "devDependencies": {
    "@eslint/js": "^9.13.0",
    "@types/react": "^18.3.12",
    "@types/react-dom": "^18.3.1",
    "@vitejs/plugin-react": "^4.3.3",
    "eslint": "^9.13.0",
    "eslint-plugin-react": "^7.37.2",
    "eslint-plugin-react-hooks": "^5.0.0",
    "eslint-plugin-react-refresh": "^0.4.14",
    "globals": "^15.11.0",
    "vite": "^5.4.10"
  }
}
```

### npm scripts

| スクリプト | 説明 | コマンド |
|-----------|------|----------|
| dev | 開発サーバー起動 | `npm run dev` |
| build | 本番用ビルド | `npm run build` |
| preview | ビルド結果をプレビュー | `npm run preview` |
| lint | コード品質チェック | `npm run lint` |

### dependencies vs devDependencies

- **dependencies**: 本番環境で必要（react, react-dom）
- **devDependencies**: 開発時のみ必要（vite, eslint）

## 9. ビルドと本番環境

### 本番用ビルド

```bash
npm run build
```

`dist/`ディレクトリに最適化されたファイルが生成されます：

```
dist/
├── assets/
│   ├── index-xxxxxx.css
│   └── index-xxxxxx.js
└── index.html
```

### ビルド結果のプレビュー

```bash
npm run preview
```

`http://localhost:4173/`でビルド結果を確認できます。

## 10. 実践演習

### 演習1: プロジェクトを作成して起動

1. 新しいReactプロジェクトを作成してください
2. 開発サーバーを起動してください
3. ブラウザでカウンターボタンをクリックしてみてください

### 演習2: App.jsxをカスタマイズ

`src/App.jsx`を以下の内容に書き換えて、自己紹介ページを作成してください：

```jsx
function App() {
  const name = "あなたの名前";
  const hobby = "趣味";
  const year = new Date().getFullYear();

  return (
    <div style={{ padding: "20px", fontFamily: "sans-serif" }}>
      <h1>自己紹介</h1>
      <p>名前: {name}</p>
      <p>趣味: {hobby}</p>
      <p>現在の年: {year}</p>
    </div>
  )
}

export default App
```

### 演習3: 条件分岐を追加

以下の条件に基づいてメッセージを表示するコンポーネントを作成してください：
- 朝（5-11時）: おはようございます
- 昼（12-17時）: こんにちは
- 夜（18-4時）: こんばんは

<details>
<summary>ヒント</summary>

```jsx
const hour = new Date().getHours();
// hourを使って条件分岐
```

</details>

<details>
<summary>解答例</summary>

```jsx
function App() {
  const hour = new Date().getHours();

  let greeting;
  if (hour >= 5 && hour < 12) {
    greeting = "おはようございます";
  } else if (hour >= 12 && hour < 18) {
    greeting = "こんにちは";
  } else {
    greeting = "こんばんは";
  }

  return (
    <div style={{ padding: "20px" }}>
      <h1>{greeting}</h1>
      <p>現在時刻: {hour}時</p>
    </div>
  )
}

export default App
```

</details>

## まとめ

| 項目 | 内容 |
|------|------|
| React | UIを構築するためのJavaScriptライブラリ |
| Vite | 高速な開発ツール（推奨） |
| JSX | JavaScript内でHTMLを書ける構文 |
| コンポーネント | 再利用可能なUI部品 |
| npm run dev | 開発サーバー起動 |
| npm run build | 本番用ビルド |

### 覚えておくべきこと

1. **Viteを使ってプロジェクトを作成する**
2. **src/main.jsx がエントリーポイント**
3. **JSXはHTMLに似ているが、classNameを使うなど違いがある**
4. **{}で JavaScript式を埋め込める**

## 次のステップ

次のチュートリアルでは、コンポーネントとpropsについて学びます：
- [Reactコンポーネントとpropsチュートリアル](02_react_components.md)

## 参考リソース

- [React公式ドキュメント](https://ja.react.dev/)
- [Vite公式ドキュメント](https://ja.vite.dev/)
- [React Tutorial (公式)](https://ja.react.dev/learn)
