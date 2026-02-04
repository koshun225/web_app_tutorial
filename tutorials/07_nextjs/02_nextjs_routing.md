# Next.jsファイルルーティングチュートリアル

## 学習目標

- ファイルベースルーティングの仕組みを理解する
- 静的ルートと動的ルートを実装できる
- layout.jsとpage.jsの役割を理解する
- Linkコンポーネントでページ遷移を実装できる

## 前提知識

- [Next.js入門チュートリアル](01_nextjs_setup.md)を完了していること

## 1. ファイルベースルーティングとは

### 従来のルーティング（React Router）

```jsx
// React Routerの場合（設定が必要）
import { BrowserRouter, Routes, Route } from "react-router-dom";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/about" element={<About />} />
        <Route path="/posts/:id" element={<Post />} />
      </Routes>
    </BrowserRouter>
  );
}
```

### Next.jsのファイルベースルーティング

```
app/
├── page.js          → /
├── about/
│   └── page.js      → /about
└── posts/
    └── [id]/
        └── page.js  → /posts/1, /posts/2, ...
```

**設定不要！** ファイルを置くだけでルーティングが完成します。

## 2. 基本的なルーティング

### 2.1 ルートページ（/）

```jsx
// app/page.js
export default function Home() {
  return (
    <div>
      <h1>ホームページ</h1>
      <p>ここはトップページです</p>
    </div>
  );
}
```

**URL**: `http://localhost:3000/`

### 2.2 静的ルート

aboutページを作成しましょう：

```jsx
// app/about/page.js
export default function About() {
  return (
    <div>
      <h1>About</h1>
      <p>このサイトについての説明です</p>
    </div>
  );
}
```

**URL**: `http://localhost:3000/about`

### 2.3 ネストされたルート

```
app/
├── page.js                    → /
├── blog/
│   ├── page.js               → /blog
│   └── first-post/
│       └── page.js           → /blog/first-post
```

```jsx
// app/blog/page.js
export default function Blog() {
  return (
    <div>
      <h1>ブログ一覧</h1>
    </div>
  );
}
```

```jsx
// app/blog/first-post/page.js
export default function FirstPost() {
  return (
    <div>
      <h1>最初の投稿</h1>
      <p>これは最初のブログ記事です</p>
    </div>
  );
}
```

## 3. 動的ルート

### 3.1 基本的な動的ルート

URLの一部を変数として扱いたい場合、角括弧`[param]`を使います。

```
app/
└── posts/
    └── [id]/
        └── page.js    → /posts/1, /posts/2, /posts/abc
```

```jsx
// app/posts/[id]/page.js
export default async function Post({ params }) {
  // paramsからidを取得
  const { id } = await params;

  return (
    <div>
      <h1>投稿 #{id}</h1>
      <p>この投稿のIDは {id} です</p>
    </div>
  );
}
```

**URL例**:
- `http://localhost:3000/posts/1` → id = "1"
- `http://localhost:3000/posts/hello` → id = "hello"

### 3.2 複数の動的パラメータ

```
app/
└── blog/
    └── [category]/
        └── [slug]/
            └── page.js
```

```jsx
// app/blog/[category]/[slug]/page.js
export default async function BlogPost({ params }) {
  const { category, slug } = await params;

  return (
    <div>
      <h1>カテゴリ: {category}</h1>
      <h2>記事: {slug}</h2>
    </div>
  );
}
```

**URL例**: `/blog/tech/nextjs-intro`
- category = "tech"
- slug = "nextjs-intro"

### 3.3 Catch-all ルート

`[...param]`を使うと、複数のセグメントをまとめてキャッチできます。

```
app/
└── docs/
    └── [...slug]/
        └── page.js
```

```jsx
// app/docs/[...slug]/page.js
export default async function Docs({ params }) {
  const { slug } = await params;
  // slugは配列になる

  return (
    <div>
      <h1>ドキュメント</h1>
      <p>パス: {slug.join(" / ")}</p>
    </div>
  );
}
```

**URL例**:
- `/docs/intro` → slug = ["intro"]
- `/docs/api/routes` → slug = ["api", "routes"]
- `/docs/api/routes/dynamic` → slug = ["api", "routes", "dynamic"]

### 3.4 Optional Catch-all ルート

`[[...param]]`を使うと、パラメータがない場合も含めてマッチします。

```
app/
└── shop/
    └── [[...slug]]/
        └── page.js
```

**URL例**:
- `/shop` → slug = undefined
- `/shop/clothes` → slug = ["clothes"]
- `/shop/clothes/tops` → slug = ["clothes", "tops"]

## 4. layout.jsの役割

### 4.1 ルートレイアウト

`app/layout.js`はすべてのページに適用される共通レイアウトです。

```jsx
// app/layout.js
import Link from "next/link";

export default function RootLayout({ children }) {
  return (
    <html lang="ja">
      <body>
        {/* ヘッダー（全ページ共通） */}
        <header style={{ padding: "20px", backgroundColor: "#333", color: "#fff" }}>
          <nav>
            <Link href="/" style={{ color: "#fff", marginRight: "20px" }}>
              ホーム
            </Link>
            <Link href="/about" style={{ color: "#fff", marginRight: "20px" }}>
              About
            </Link>
            <Link href="/blog" style={{ color: "#fff" }}>
              ブログ
            </Link>
          </nav>
        </header>

        {/* メインコンテンツ（各ページ） */}
        <main style={{ padding: "20px" }}>
          {children}
        </main>

        {/* フッター（全ページ共通） */}
        <footer style={{ padding: "20px", backgroundColor: "#eee", marginTop: "40px" }}>
          <p>© 2026 My Site</p>
        </footer>
      </body>
    </html>
  );
}
```

### 4.2 ネストされたレイアウト

特定のセクションに専用のレイアウトを適用できます。

```
app/
├── layout.js          # ルートレイアウト（全ページ）
├── page.js
└── dashboard/
    ├── layout.js      # dashboardセクション専用レイアウト
    ├── page.js
    └── settings/
        └── page.js
```

```jsx
// app/dashboard/layout.js
export default function DashboardLayout({ children }) {
  return (
    <div style={{ display: "flex" }}>
      {/* サイドバー（dashboardセクション共通） */}
      <aside style={{ width: "200px", backgroundColor: "#f0f0f0", padding: "20px" }}>
        <h3>ダッシュボード</h3>
        <ul>
          <li><a href="/dashboard">概要</a></li>
          <li><a href="/dashboard/settings">設定</a></li>
        </ul>
      </aside>

      {/* メインコンテンツ */}
      <div style={{ flex: 1, padding: "20px" }}>
        {children}
      </div>
    </div>
  );
}
```

**レイアウトの入れ子構造**:

```
RootLayout（app/layout.js）
  └── DashboardLayout（app/dashboard/layout.js）
        └── Page（app/dashboard/page.js）
```

### 4.3 レイアウトとテンプレートの違い

| 特徴 | layout.js | template.js |
|------|-----------|-------------|
| 状態保持 | ページ遷移で状態を保持 | ページ遷移で再マウント |
| 用途 | 共通UI（ヘッダー、サイドバー） | ページ遷移アニメーション |

## 5. Linkコンポーネントによるナビゲーション

### 5.1 基本的な使い方

```jsx
import Link from "next/link";

export default function Navigation() {
  return (
    <nav>
      {/* 基本的なリンク */}
      <Link href="/">ホーム</Link>

      {/* 動的ルートへのリンク */}
      <Link href="/posts/1">投稿1</Link>

      {/* クエリパラメータ付き */}
      <Link href="/search?q=nextjs">検索</Link>
    </nav>
  );
}
```

### 5.2 aタグとの違い

```jsx
// ❌ aタグを使うと、ページ全体が再読み込みされる
<a href="/about">About</a>

// ✅ Linkコンポーネントは、必要な部分だけ更新（高速）
<Link href="/about">About</Link>
```

**Linkコンポーネントの特徴**:
- クライアントサイドナビゲーション（ページ全体を再読み込みしない）
- プリフェッチ（リンク先を先読み）
- 自動的に最適化

### 5.3 動的なリンク

```jsx
export default function PostList() {
  const posts = [
    { id: 1, title: "最初の投稿" },
    { id: 2, title: "2番目の投稿" },
    { id: 3, title: "3番目の投稿" },
  ];

  return (
    <ul>
      {posts.map((post) => (
        <li key={post.id}>
          <Link href={`/posts/${post.id}`}>
            {post.title}
          </Link>
        </li>
      ))}
    </ul>
  );
}
```

### 5.4 アクティブリンクのスタイル

```jsx
"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

export default function NavLink({ href, children }) {
  const pathname = usePathname();
  const isActive = pathname === href;

  return (
    <Link
      href={href}
      style={{
        color: isActive ? "red" : "blue",
        fontWeight: isActive ? "bold" : "normal",
      }}
    >
      {children}
    </Link>
  );
}
```

## 6. useRouterフック

### 6.1 プログラム的なナビゲーション

```jsx
"use client";

import { useRouter } from "next/navigation";

export default function LoginForm() {
  const router = useRouter();

  const handleSubmit = async (e) => {
    e.preventDefault();
    // ログイン処理...

    // ログイン成功後、ダッシュボードに遷移
    router.push("/dashboard");
  };

  return (
    <form onSubmit={handleSubmit}>
      <button type="submit">ログイン</button>
    </form>
  );
}
```

### 6.2 useRouterのメソッド

| メソッド | 説明 |
|---------|------|
| `push(url)` | 指定URLに遷移（履歴に追加） |
| `replace(url)` | 指定URLに遷移（履歴を置換） |
| `back()` | 前のページに戻る |
| `forward()` | 次のページに進む |
| `refresh()` | 現在のページを再読み込み |

```jsx
"use client";

import { useRouter } from "next/navigation";

export default function NavigationButtons() {
  const router = useRouter();

  return (
    <div>
      <button onClick={() => router.back()}>戻る</button>
      <button onClick={() => router.forward()}>進む</button>
      <button onClick={() => router.push("/")}>ホームへ</button>
      <button onClick={() => router.refresh()}>更新</button>
    </div>
  );
}
```

## 7. 特殊なファイル

### 7.1 loading.js（ローディング表示）

```jsx
// app/posts/loading.js
export default function Loading() {
  return (
    <div style={{ padding: "20px", textAlign: "center" }}>
      <p>読み込み中...</p>
      {/* スピナーアニメーションなど */}
    </div>
  );
}
```

ページの読み込み中に自動的に表示されます。

### 7.2 error.js（エラー表示）

```jsx
// app/posts/error.js
"use client";  // error.jsはClient Componentである必要がある

export default function Error({ error, reset }) {
  return (
    <div style={{ padding: "20px", color: "red" }}>
      <h2>エラーが発生しました</h2>
      <p>{error.message}</p>
      <button onClick={() => reset()}>再試行</button>
    </div>
  );
}
```

### 7.3 not-found.js（404ページ）

```jsx
// app/not-found.js
import Link from "next/link";

export default function NotFound() {
  return (
    <div style={{ padding: "40px", textAlign: "center" }}>
      <h1>404 - ページが見つかりません</h1>
      <p>お探しのページは存在しません</p>
      <Link href="/">ホームに戻る</Link>
    </div>
  );
}
```

### 7.4 ファイル階層と適用範囲

```
app/
├── layout.js        # 全ページに適用
├── loading.js       # 全ページのローディング
├── error.js         # 全ページのエラー
├── not-found.js     # 404ページ
├── page.js
└── posts/
    ├── layout.js    # /posts以下に適用
    ├── loading.js   # /posts以下のローディング
    ├── error.js     # /posts以下のエラー
    └── [id]/
        └── page.js
```

## 8. 実践演習

### 演習1: 基本的なルーティング

以下のページ構成を作成してください：

- `/` - ホームページ
- `/about` - Aboutページ
- `/contact` - お問い合わせページ

各ページにはタイトルと簡単な説明を表示してください。

<details>
<summary>解答例</summary>

```jsx
// app/page.js
export default function Home() {
  return (
    <div>
      <h1>ホーム</h1>
      <p>ようこそ！このサイトのホームページです。</p>
    </div>
  );
}
```

```jsx
// app/about/page.js
export default function About() {
  return (
    <div>
      <h1>About</h1>
      <p>このサイトについての説明ページです。</p>
    </div>
  );
}
```

```jsx
// app/contact/page.js
export default function Contact() {
  return (
    <div>
      <h1>お問い合わせ</h1>
      <p>お問い合わせはこちらからどうぞ。</p>
    </div>
  );
}
```

</details>

### 演習2: 共通レイアウトの作成

`app/layout.js`を編集して、以下の要件を満たす共通レイアウトを作成してください：

- ヘッダーにナビゲーションリンク（ホーム、About、Contact）
- フッターに著作権表示

<details>
<summary>解答例</summary>

```jsx
// app/layout.js
import Link from "next/link";

export const metadata = {
  title: "My Site",
  description: "Next.jsで作成したサイト",
};

export default function RootLayout({ children }) {
  return (
    <html lang="ja">
      <body style={{ margin: 0, fontFamily: "sans-serif" }}>
        <header style={{
          padding: "15px 20px",
          backgroundColor: "#0070f3",
          color: "white"
        }}>
          <nav style={{ display: "flex", gap: "20px" }}>
            <Link href="/" style={{ color: "white", textDecoration: "none" }}>
              ホーム
            </Link>
            <Link href="/about" style={{ color: "white", textDecoration: "none" }}>
              About
            </Link>
            <Link href="/contact" style={{ color: "white", textDecoration: "none" }}>
              Contact
            </Link>
          </nav>
        </header>

        <main style={{ padding: "20px", minHeight: "70vh" }}>
          {children}
        </main>

        <footer style={{
          padding: "20px",
          backgroundColor: "#f5f5f5",
          textAlign: "center"
        }}>
          <p>© 2026 My Site. All rights reserved.</p>
        </footer>
      </body>
    </html>
  );
}
```

</details>

### 演習3: 動的ルートの実装

ブログ機能を実装してください：

- `/blog` - ブログ一覧ページ
- `/blog/[slug]` - 個別記事ページ

一覧ページには3つの記事へのリンクを表示し、個別ページではslugを表示してください。

<details>
<summary>解答例</summary>

```jsx
// app/blog/page.js
import Link from "next/link";

export default function BlogList() {
  const posts = [
    { slug: "hello-world", title: "Hello World" },
    { slug: "nextjs-intro", title: "Next.js入門" },
    { slug: "react-tips", title: "React Tips" },
  ];

  return (
    <div>
      <h1>ブログ一覧</h1>
      <ul>
        {posts.map((post) => (
          <li key={post.slug}>
            <Link href={`/blog/${post.slug}`}>{post.title}</Link>
          </li>
        ))}
      </ul>
    </div>
  );
}
```

```jsx
// app/blog/[slug]/page.js
export default async function BlogPost({ params }) {
  const { slug } = await params;

  return (
    <div>
      <h1>ブログ記事: {slug}</h1>
      <p>この記事のslugは「{slug}」です。</p>
      <Link href="/blog">← ブログ一覧に戻る</Link>
    </div>
  );
}
```

</details>

## まとめ

| 項目 | 内容 |
|------|------|
| ファイルルーティング | ファイル構造がURLに対応 |
| `page.js` | ページコンポーネント |
| `layout.js` | 共通レイアウト |
| `[param]` | 動的ルート |
| `[...param]` | Catch-all ルート |
| `Link` | クライアントサイドナビゲーション |
| `useRouter` | プログラム的なナビゲーション |

### 覚えておくべきこと

1. **`app/`内のフォルダ構造がURLパスになる**
2. **`page.js`があるフォルダだけがルートになる**
3. **`layout.js`は子ページすべてに適用される**
4. **ナビゲーションには`Link`コンポーネントを使う**

## 次のステップ

次のチュートリアルでは、SSR/SSG/CSRの違いとデータフェッチングを学びます：
- [Next.js SSR/SSG/CSRチュートリアル](03_nextjs_rendering.md)

## 参考リソース

- [Next.js Routing（公式）](https://nextjs.org/docs/app/building-your-application/routing)
- [Dynamic Routes（公式）](https://nextjs.org/docs/app/building-your-application/routing/dynamic-routes)
- [Link Component（公式）](https://nextjs.org/docs/app/api-reference/components/link)
