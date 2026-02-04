# Next.js SSR/SSG/CSRチュートリアル

## 学習目標

- SSR、SSG、CSRの違いを理解する
- Server ComponentsとClient Componentsの使い分けを理解する
- データフェッチングパターンを実装できる
- 適切なレンダリング方式を選択できるようになる

## 前提知識

- [Next.jsファイルルーティングチュートリアル](02_nextjs_routing.md)を完了していること
- [非同期処理とPromiseチュートリアル](../04_javascript/03_async_promise.md)を完了していること

## 1. レンダリング方式の概要

### 3つのレンダリング方式

| 方式 | 略称 | 説明 |
|------|------|------|
| Server-Side Rendering | SSR | リクエストごとにサーバーでHTMLを生成 |
| Static Site Generation | SSG | ビルド時にHTMLを生成 |
| Client-Side Rendering | CSR | ブラウザでJavaScriptがHTMLを生成 |

### 図解：レンダリング方式の比較

```
CSR（従来のReact）:
  ユーザー → サーバー → 空のHTML → JS読み込み → API取得 → 表示
  （初期表示が遅い、SEOに弱い）

SSR（サーバーサイドレンダリング）:
  ユーザー → サーバー → データ取得 → HTML生成 → 表示
  （初期表示が速い、SEOに強い、サーバー負荷あり）

SSG（静的サイト生成）:
  ビルド時: データ取得 → HTML生成 → 静的ファイル
  ユーザー → CDN → 静的HTML → 表示
  （最速、SEOに強い、内容が古くなる可能性）
```

### どの方式を選ぶべきか

| ユースケース | 推奨方式 | 理由 |
|-------------|---------|------|
| ブログ記事 | SSG | 内容が頻繁に変わらない |
| 商品ページ | SSG + ISR | 基本は静的、定期的に更新 |
| ユーザーダッシュボード | SSR | ユーザーごとに異なる内容 |
| リアルタイムデータ | CSR | 頻繁に更新が必要 |
| ログインフォーム | CSR | インタラクティブな操作 |

## 2. Server ComponentsとClient Components

### 2.1 Server Components（デフォルト）

App Routerでは、コンポーネントはデフォルトでServer Componentです。

```jsx
// app/posts/page.js
// Server Component（デフォルト）

// サーバーで直接データを取得できる
async function getPosts() {
  const res = await fetch("https://jsonplaceholder.typicode.com/posts?_limit=5");
  return res.json();
}

export default async function PostsPage() {
  // サーバーでデータを取得
  const posts = await getPosts();

  return (
    <div>
      <h1>投稿一覧</h1>
      <ul>
        {posts.map((post) => (
          <li key={post.id}>
            <h2>{post.title}</h2>
            <p>{post.body}</p>
          </li>
        ))}
      </ul>
    </div>
  );
}
```

**Server Componentの特徴：**
- サーバーで実行される
- `async/await`でデータを直接取得できる
- JavaScriptバンドルサイズに含まれない（軽量）
- データベースに直接アクセス可能
- `useState`、`useEffect`は使えない

### 2.2 Client Components

インタラクティブな機能が必要な場合は`"use client"`を追加します。

```jsx
// app/components/Counter.js
"use client";  // ← Client Componentにする

import { useState } from "react";

export default function Counter() {
  const [count, setCount] = useState(0);

  return (
    <div>
      <p>カウント: {count}</p>
      <button onClick={() => setCount(count + 1)}>+1</button>
    </div>
  );
}
```

**Client Componentの特徴：**
- ブラウザで実行される
- `useState`、`useEffect`が使える
- イベントハンドラー（onClick等）が使える
- ブラウザAPI（localStorage等）が使える

### 2.3 混在させる

Server ComponentでデータをフェッチしてからClient Componentに渡すパターン：

```jsx
// app/posts/page.js (Server Component)
import PostList from "./PostList";

async function getPosts() {
  const res = await fetch("https://jsonplaceholder.typicode.com/posts?_limit=5");
  return res.json();
}

export default async function PostsPage() {
  const posts = await getPosts();

  return (
    <div>
      <h1>投稿一覧</h1>
      {/* Client Componentにデータを渡す */}
      <PostList initialPosts={posts} />
    </div>
  );
}
```

```jsx
// app/posts/PostList.js (Client Component)
"use client";

import { useState } from "react";

export default function PostList({ initialPosts }) {
  const [posts, setPosts] = useState(initialPosts);
  const [filter, setFilter] = useState("");

  const filteredPosts = posts.filter((post) =>
    post.title.toLowerCase().includes(filter.toLowerCase())
  );

  return (
    <div>
      <input
        type="text"
        placeholder="検索..."
        value={filter}
        onChange={(e) => setFilter(e.target.value)}
      />
      <ul>
        {filteredPosts.map((post) => (
          <li key={post.id}>{post.title}</li>
        ))}
      </ul>
    </div>
  );
}
```

## 3. データフェッチング

### 3.1 Server Componentでのデータフェッチング

```jsx
// app/users/page.js
async function getUsers() {
  const res = await fetch("https://jsonplaceholder.typicode.com/users");

  if (!res.ok) {
    throw new Error("データの取得に失敗しました");
  }

  return res.json();
}

export default async function UsersPage() {
  const users = await getUsers();

  return (
    <div>
      <h1>ユーザー一覧</h1>
      <ul>
        {users.map((user) => (
          <li key={user.id}>
            {user.name} ({user.email})
          </li>
        ))}
      </ul>
    </div>
  );
}
```

### 3.2 キャッシュの制御

Next.jsはデフォルトでfetchの結果をキャッシュします。キャッシュの動作を制御できます：

```jsx
// キャッシュしない（常に最新データ）
const res = await fetch(url, { cache: "no-store" });

// 一定時間キャッシュ（60秒）
const res = await fetch(url, { next: { revalidate: 60 } });

// デフォルト（ビルド時にキャッシュ、SSG相当）
const res = await fetch(url);
```

### 3.3 動的レンダリングと静的レンダリング

```jsx
// 静的レンダリング（SSG）- デフォルト
// ビルド時に生成、キャッシュされる
export default async function StaticPage() {
  const data = await fetch("https://api.example.com/data");
  // ...
}

// 動的レンダリング（SSR）
// リクエストごとに生成
export const dynamic = "force-dynamic";

export default async function DynamicPage() {
  const data = await fetch("https://api.example.com/data");
  // ...
}
```

### 3.4 動的関数を使うと自動的にSSR

以下の関数を使うと、自動的に動的レンダリング（SSR）になります：

```jsx
import { cookies, headers } from "next/headers";

export default async function DynamicPage() {
  // cookiesやheadersを使うと自動的にSSR
  const cookieStore = await cookies();
  const token = cookieStore.get("token");

  const headersList = await headers();
  const userAgent = headersList.get("user-agent");

  return <div>User Agent: {userAgent}</div>;
}
```

## 4. SSG（Static Site Generation）

### 4.1 基本的なSSG

デフォルトで静的生成されます：

```jsx
// app/about/page.js
// 静的ページ（SSG）

export default function AboutPage() {
  return (
    <div>
      <h1>About</h1>
      <p>このページはビルド時に生成されます</p>
    </div>
  );
}
```

### 4.2 データを使ったSSG

```jsx
// app/posts/page.js
// ビルド時にデータを取得して静的生成

async function getPosts() {
  const res = await fetch("https://jsonplaceholder.typicode.com/posts");
  return res.json();
}

export default async function PostsPage() {
  const posts = await getPosts();

  return (
    <div>
      <h1>投稿一覧</h1>
      {posts.map((post) => (
        <article key={post.id}>
          <h2>{post.title}</h2>
        </article>
      ))}
    </div>
  );
}
```

### 4.3 動的ルートのSSG（generateStaticParams）

動的ルートを静的生成するには、`generateStaticParams`を使います：

```jsx
// app/posts/[id]/page.js

// ビルド時に生成するパスを指定
export async function generateStaticParams() {
  const res = await fetch("https://jsonplaceholder.typicode.com/posts");
  const posts = await res.json();

  // 最初の10件のパスを生成
  return posts.slice(0, 10).map((post) => ({
    id: String(post.id),
  }));
}

// 各ページのコンテンツ
export default async function PostPage({ params }) {
  const { id } = await params;

  const res = await fetch(`https://jsonplaceholder.typicode.com/posts/${id}`);
  const post = await res.json();

  return (
    <article>
      <h1>{post.title}</h1>
      <p>{post.body}</p>
    </article>
  );
}
```

**ビルド結果：**
```
/posts/1  → 静的HTML
/posts/2  → 静的HTML
...
/posts/10 → 静的HTML
```

## 5. SSR（Server-Side Rendering）

### 5.1 基本的なSSR

`cache: "no-store"`またはdynamic関数を使うとSSRになります：

```jsx
// app/dashboard/page.js
// リクエストごとにサーバーで生成

export default async function DashboardPage() {
  // キャッシュしない = リクエストごとに取得
  const res = await fetch("https://api.example.com/user/data", {
    cache: "no-store",
  });
  const userData = await res.json();

  return (
    <div>
      <h1>ダッシュボード</h1>
      <p>ようこそ、{userData.name}さん</p>
      <p>最終ログイン: {userData.lastLogin}</p>
    </div>
  );
}
```

### 5.2 明示的にSSRを指定

```jsx
// app/realtime/page.js

// 明示的に動的レンダリングを強制
export const dynamic = "force-dynamic";

export default async function RealtimePage() {
  const res = await fetch("https://api.example.com/realtime-data");
  const data = await res.json();

  return (
    <div>
      <h1>リアルタイムデータ</h1>
      <p>現在時刻: {new Date().toLocaleString()}</p>
      <pre>{JSON.stringify(data, null, 2)}</pre>
    </div>
  );
}
```

## 6. ISR（Incremental Static Regeneration）

ISRは、SSGの利点を保ちながら、定期的にページを再生成する方式です。

### 6.1 revalidateオプション

```jsx
// app/news/page.js

async function getNews() {
  const res = await fetch("https://api.example.com/news", {
    next: { revalidate: 60 },  // 60秒ごとに再検証
  });
  return res.json();
}

export default async function NewsPage() {
  const news = await getNews();

  return (
    <div>
      <h1>ニュース</h1>
      {news.map((item) => (
        <article key={item.id}>
          <h2>{item.title}</h2>
          <p>{item.summary}</p>
        </article>
      ))}
    </div>
  );
}
```

### 6.2 ページレベルのrevalidate

```jsx
// app/products/page.js

// ページ全体のrevalidate時間を設定
export const revalidate = 3600;  // 1時間

export default async function ProductsPage() {
  const res = await fetch("https://api.example.com/products");
  const products = await res.json();

  return (
    <div>
      <h1>商品一覧</h1>
      {products.map((product) => (
        <div key={product.id}>
          <h2>{product.name}</h2>
          <p>¥{product.price}</p>
        </div>
      ))}
    </div>
  );
}
```

## 7. CSR（Client-Side Rendering）

### 7.1 useEffectでのデータフェッチング

```jsx
// app/components/LiveData.js
"use client";

import { useState, useEffect } from "react";

export default function LiveData() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function fetchData() {
      try {
        const res = await fetch("https://api.example.com/live");
        const json = await res.json();
        setData(json);
      } catch (error) {
        console.error("エラー:", error);
      } finally {
        setLoading(false);
      }
    }

    fetchData();

    // 5秒ごとに更新
    const interval = setInterval(fetchData, 5000);
    return () => clearInterval(interval);
  }, []);

  if (loading) return <p>読み込み中...</p>;

  return (
    <div>
      <h2>ライブデータ</h2>
      <pre>{JSON.stringify(data, null, 2)}</pre>
    </div>
  );
}
```

### 7.2 SWRを使ったデータフェッチング

```bash
npm install swr
```

```jsx
// app/components/UserProfile.js
"use client";

import useSWR from "swr";

const fetcher = (url) => fetch(url).then((res) => res.json());

export default function UserProfile({ userId }) {
  const { data, error, isLoading } = useSWR(
    `https://jsonplaceholder.typicode.com/users/${userId}`,
    fetcher
  );

  if (isLoading) return <p>読み込み中...</p>;
  if (error) return <p>エラーが発生しました</p>;

  return (
    <div>
      <h2>{data.name}</h2>
      <p>Email: {data.email}</p>
      <p>Phone: {data.phone}</p>
    </div>
  );
}
```

**SWRの特徴：**
- 自動的にキャッシュ
- フォーカス時に再検証
- エラー時のリトライ
- ローディング状態の管理

## 8. レンダリング方式の比較表

| 項目 | SSG | ISR | SSR | CSR |
|------|-----|-----|-----|-----|
| 初期表示速度 | ⚡最速 | ⚡速い | ⚡速い | 🐢遅い |
| SEO | ✅ | ✅ | ✅ | ⚠️要対策 |
| データの鮮度 | ❌古い | ⚠️やや古い | ✅最新 | ✅最新 |
| サーバー負荷 | ✅低い | ✅低い | ⚠️高い | ✅低い |
| パーソナライズ | ❌不可 | ❌不可 | ✅可能 | ✅可能 |

## 9. 実践演習

### 演習1: 静的ページの作成（SSG）

以下の要件で静的なAboutページを作成してください：
- 会社概要を表示
- ビルド時に生成される

<details>
<summary>解答例</summary>

```jsx
// app/about/page.js
export const metadata = {
  title: "About Us",
  description: "会社概要ページ",
};

export default function AboutPage() {
  return (
    <div style={{ padding: "20px" }}>
      <h1>会社概要</h1>
      <section>
        <h2>ミッション</h2>
        <p>技術で世界をより良くする</p>
      </section>
      <section>
        <h2>設立</h2>
        <p>2020年4月1日</p>
      </section>
      <section>
        <h2>所在地</h2>
        <p>東京都渋谷区...</p>
      </section>
    </div>
  );
}
```

</details>

### 演習2: APIからデータを取得（SSR）

JSONPlaceholderから投稿一覧を取得して表示するページを作成してください：
- リクエストごとに最新データを取得
- 投稿タイトルと本文を表示

<details>
<summary>解答例</summary>

```jsx
// app/posts/page.js
export const dynamic = "force-dynamic";

async function getPosts() {
  const res = await fetch("https://jsonplaceholder.typicode.com/posts?_limit=10", {
    cache: "no-store",
  });
  return res.json();
}

export default async function PostsPage() {
  const posts = await getPosts();

  return (
    <div style={{ padding: "20px" }}>
      <h1>投稿一覧</h1>
      <p>現在時刻: {new Date().toLocaleString("ja-JP")}</p>
      <ul>
        {posts.map((post) => (
          <li key={post.id} style={{ marginBottom: "20px" }}>
            <h2>{post.title}</h2>
            <p>{post.body}</p>
          </li>
        ))}
      </ul>
    </div>
  );
}
```

</details>

### 演習3: 動的ルートのSSG

ブログ記事ページを静的生成してください：
- `/blog/[slug]`の動的ルート
- 3つの記事を静的生成
- `generateStaticParams`を使用

<details>
<summary>解答例</summary>

```jsx
// app/blog/[slug]/page.js

// 静的生成するパスを定義
export async function generateStaticParams() {
  return [
    { slug: "hello-world" },
    { slug: "nextjs-intro" },
    { slug: "react-tips" },
  ];
}

// 記事データ（実際はDBやCMSから取得）
const posts = {
  "hello-world": {
    title: "Hello World",
    content: "最初の投稿です。",
  },
  "nextjs-intro": {
    title: "Next.js入門",
    content: "Next.jsの基本を学びましょう。",
  },
  "react-tips": {
    title: "React Tips",
    content: "Reactの便利なTipsを紹介します。",
  },
};

export default async function BlogPost({ params }) {
  const { slug } = await params;
  const post = posts[slug];

  if (!post) {
    return <div>記事が見つかりません</div>;
  }

  return (
    <article style={{ padding: "20px" }}>
      <h1>{post.title}</h1>
      <p>{post.content}</p>
    </article>
  );
}
```

</details>

### 演習4: Client ComponentでのCSR

検索機能を持つClient Componentを作成してください：
- 検索ボックスに入力するとフィルタリング
- useStateで検索文字列を管理

<details>
<summary>解答例</summary>

```jsx
// app/search/page.js
import SearchBox from "./SearchBox";

const items = [
  { id: 1, name: "りんご", category: "果物" },
  { id: 2, name: "バナナ", category: "果物" },
  { id: 3, name: "にんじん", category: "野菜" },
  { id: 4, name: "キャベツ", category: "野菜" },
  { id: 5, name: "鶏肉", category: "肉" },
];

export default function SearchPage() {
  return (
    <div style={{ padding: "20px" }}>
      <h1>商品検索</h1>
      <SearchBox items={items} />
    </div>
  );
}
```

```jsx
// app/search/SearchBox.js
"use client";

import { useState } from "react";

export default function SearchBox({ items }) {
  const [query, setQuery] = useState("");

  const filteredItems = items.filter(
    (item) =>
      item.name.includes(query) || item.category.includes(query)
  );

  return (
    <div>
      <input
        type="text"
        placeholder="検索..."
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        style={{ padding: "10px", width: "300px", marginBottom: "20px" }}
      />
      <ul>
        {filteredItems.map((item) => (
          <li key={item.id}>
            {item.name}（{item.category}）
          </li>
        ))}
      </ul>
      {filteredItems.length === 0 && <p>結果が見つかりません</p>}
    </div>
  );
}
```

</details>

## まとめ

| 項目 | 内容 |
|------|------|
| SSG | ビルド時に生成、最速、静的コンテンツ向け |
| ISR | 定期的に再生成、SSGの利点を保ちつつ更新 |
| SSR | リクエストごとに生成、最新データ、パーソナライズ |
| CSR | ブラウザで生成、インタラクティブ機能 |
| Server Component | サーバーで実行（デフォルト） |
| Client Component | ブラウザで実行（`"use client"`） |

### 覚えておくべきこと

1. **Server ComponentとClient Componentを適切に使い分ける**
2. **静的コンテンツはSSG、動的コンテンツはSSRまたはCSR**
3. **`cache: "no-store"`または動的関数でSSRになる**
4. **`generateStaticParams`で動的ルートを静的生成**

## 次のステップ

次のチュートリアルでは、API RoutesとServer Actionsを学びます：
- [Next.js API RoutesとServer Actionsチュートリアル](04_nextjs_api.md)

## 参考リソース

- [Data Fetching（公式）](https://nextjs.org/docs/app/building-your-application/data-fetching)
- [Server and Client Components（公式）](https://nextjs.org/docs/app/building-your-application/rendering/server-components)
- [Caching（公式）](https://nextjs.org/docs/app/building-your-application/caching)
