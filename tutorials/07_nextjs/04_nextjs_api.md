# Next.js API RoutesとServer Actionsチュートリアル

## 学習目標

- API Routesを使ってバックエンドAPIを作成できる
- Server Actionsの基本的な使い方を理解する
- フォーム送信とServer Actionsを統合できる
- 適切なデータ操作パターンを選択できるようになる

## 前提知識

- [Next.js SSR/SSG/CSRチュートリアル](03_nextjs_rendering.md)を完了していること
- [FastAPI CRUD APIチュートリアル](../02_fastapi/02_crud_api.md)（REST APIの概念理解のため）

## 1. API Routesとは

### API Routesの概要

Next.jsのAPI Routesを使うと、同じプロジェクト内にバックエンドAPIを作成できます。

```
従来の構成:
  フロントエンド(Next.js) → バックエンド(FastAPI/Express) → データベース

Next.js API Routesの構成:
  Next.js(フロントエンド + API Routes) → データベース
```

### いつ使うか

| ユースケース | 推奨 |
|-------------|------|
| シンプルなAPI（CRUD） | API Routes ✅ |
| フォーム送信 | Server Actions ✅ |
| 外部サービスとの連携 | API Routes ✅ |
| Webhook受信 | API Routes ✅ |
| 複雑なビジネスロジック | 外部バックエンド（FastAPI等） |
| マイクロサービス | 外部バックエンド |

## 2. API Routesの基本

### 2.1 最初のAPIエンドポイント

```jsx
// app/api/hello/route.js
export async function GET(request) {
  return Response.json({ message: "Hello, API!" });
}
```

**URL**: `http://localhost:3000/api/hello`

**レスポンス**:
```json
{ "message": "Hello, API!" }
```

### 2.2 ファイル構造とルーティング

```
app/
└── api/
    ├── hello/
    │   └── route.js       → GET/POST /api/hello
    ├── users/
    │   ├── route.js       → GET/POST /api/users
    │   └── [id]/
    │       └── route.js   → GET/PUT/DELETE /api/users/[id]
    └── posts/
        └── route.js       → GET/POST /api/posts
```

### 2.3 HTTPメソッド

```jsx
// app/api/users/route.js

// GET /api/users
export async function GET(request) {
  const users = [
    { id: 1, name: "Alice" },
    { id: 2, name: "Bob" },
  ];
  return Response.json(users);
}

// POST /api/users
export async function POST(request) {
  const body = await request.json();

  // 新規ユーザー作成（実際はDBに保存）
  const newUser = {
    id: Date.now(),
    name: body.name,
  };

  return Response.json(newUser, { status: 201 });
}
```

## 3. CRUD APIの実装

### 3.1 データストア（メモリ）

簡単のため、メモリ上にデータを保持する例を示します：

```jsx
// app/api/todos/data.js
// 注意: 実際のアプリではデータベースを使用してください

let todos = [
  { id: 1, title: "買い物", completed: false },
  { id: 2, title: "掃除", completed: true },
];

export function getTodos() {
  return todos;
}

export function getTodoById(id) {
  return todos.find((todo) => todo.id === id);
}

export function addTodo(title) {
  const newTodo = {
    id: Date.now(),
    title,
    completed: false,
  };
  todos.push(newTodo);
  return newTodo;
}

export function updateTodo(id, updates) {
  const index = todos.findIndex((todo) => todo.id === id);
  if (index === -1) return null;

  todos[index] = { ...todos[index], ...updates };
  return todos[index];
}

export function deleteTodo(id) {
  const index = todos.findIndex((todo) => todo.id === id);
  if (index === -1) return false;

  todos.splice(index, 1);
  return true;
}
```

### 3.2 一覧取得と作成（/api/todos）

```jsx
// app/api/todos/route.js
import { getTodos, addTodo } from "./data";

// GET /api/todos - 一覧取得
export async function GET(request) {
  const todos = getTodos();
  return Response.json(todos);
}

// POST /api/todos - 新規作成
export async function POST(request) {
  try {
    const body = await request.json();

    if (!body.title) {
      return Response.json(
        { error: "タイトルは必須です" },
        { status: 400 }
      );
    }

    const newTodo = addTodo(body.title);
    return Response.json(newTodo, { status: 201 });
  } catch (error) {
    return Response.json(
      { error: "リクエストの処理に失敗しました" },
      { status: 500 }
    );
  }
}
```

### 3.3 個別取得・更新・削除（/api/todos/[id]）

```jsx
// app/api/todos/[id]/route.js
import { getTodoById, updateTodo, deleteTodo } from "../data";

// GET /api/todos/[id] - 個別取得
export async function GET(request, { params }) {
  const { id } = await params;
  const todo = getTodoById(Number(id));

  if (!todo) {
    return Response.json(
      { error: "Todoが見つかりません" },
      { status: 404 }
    );
  }

  return Response.json(todo);
}

// PUT /api/todos/[id] - 更新
export async function PUT(request, { params }) {
  const { id } = await params;
  const body = await request.json();

  const updatedTodo = updateTodo(Number(id), body);

  if (!updatedTodo) {
    return Response.json(
      { error: "Todoが見つかりません" },
      { status: 404 }
    );
  }

  return Response.json(updatedTodo);
}

// DELETE /api/todos/[id] - 削除
export async function DELETE(request, { params }) {
  const { id } = await params;
  const success = deleteTodo(Number(id));

  if (!success) {
    return Response.json(
      { error: "Todoが見つかりません" },
      { status: 404 }
    );
  }

  return Response.json({ message: "削除しました" });
}
```

### 3.4 APIのテスト

ブラウザの開発者ツールやcurlでテストできます：

```bash
# 一覧取得
curl http://localhost:3000/api/todos

# 新規作成
curl -X POST http://localhost:3000/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "新しいタスク"}'

# 更新
curl -X PUT http://localhost:3000/api/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'

# 削除
curl -X DELETE http://localhost:3000/api/todos/1
```

## 4. リクエストの処理

### 4.1 リクエストボディの取得

```jsx
export async function POST(request) {
  // JSONボディを取得
  const body = await request.json();

  // フォームデータを取得
  // const formData = await request.formData();

  return Response.json({ received: body });
}
```

### 4.2 URLパラメータとクエリ文字列

```jsx
// app/api/search/route.js
export async function GET(request) {
  // URLオブジェクトを取得
  const { searchParams } = new URL(request.url);

  // クエリパラメータを取得
  const query = searchParams.get("q");         // ?q=...
  const page = searchParams.get("page") || "1"; // ?page=...
  const limit = searchParams.get("limit") || "10";

  return Response.json({
    query,
    page: Number(page),
    limit: Number(limit),
  });
}
```

**URL例**: `/api/search?q=nextjs&page=2&limit=20`

### 4.3 ヘッダーの操作

```jsx
export async function GET(request) {
  // リクエストヘッダーを取得
  const authHeader = request.headers.get("Authorization");

  // レスポンスヘッダーを設定
  return new Response(JSON.stringify({ data: "..." }), {
    status: 200,
    headers: {
      "Content-Type": "application/json",
      "Cache-Control": "no-store",
      "X-Custom-Header": "value",
    },
  });
}
```

### 4.4 エラーハンドリング

```jsx
export async function POST(request) {
  try {
    const body = await request.json();

    // バリデーション
    if (!body.email) {
      return Response.json(
        { error: "メールアドレスは必須です" },
        { status: 400 }
      );
    }

    // 処理...

    return Response.json({ success: true });
  } catch (error) {
    console.error("APIエラー:", error);

    return Response.json(
      { error: "サーバーエラーが発生しました" },
      { status: 500 }
    );
  }
}
```

## 5. Server Actionsとは

### Server Actionsの概要

Server Actionsは、サーバー上で実行される関数で、フォーム送信やデータ変更を簡単に実装できます。

```
従来の方法:
  フォーム送信 → API Route → データ更新 → レスポンス → 状態更新

Server Actions:
  フォーム送信 → Server Action（直接実行）→ 自動再検証
```

### Server Actionsの利点

- API Routeを別途作成する必要がない
- TypeScriptの型安全性
- フォームと密接に統合
- プログレッシブエンハンスメント（JavaScript無効でも動作）

## 6. Server Actionsの基本

### 6.1 インラインServer Action

```jsx
// app/contact/page.js

export default function ContactPage() {
  // Server Actionをインラインで定義
  async function submitForm(formData) {
    "use server";  // ← これでServer Actionになる

    const name = formData.get("name");
    const email = formData.get("email");
    const message = formData.get("message");

    // サーバーサイドの処理（DB保存、メール送信など）
    console.log("受信:", { name, email, message });

    // 実際はDBに保存するなど
  }

  return (
    <div style={{ padding: "20px" }}>
      <h1>お問い合わせ</h1>
      <form action={submitForm}>
        <div style={{ marginBottom: "10px" }}>
          <label>
            名前:
            <input type="text" name="name" required />
          </label>
        </div>
        <div style={{ marginBottom: "10px" }}>
          <label>
            メール:
            <input type="email" name="email" required />
          </label>
        </div>
        <div style={{ marginBottom: "10px" }}>
          <label>
            メッセージ:
            <textarea name="message" required />
          </label>
        </div>
        <button type="submit">送信</button>
      </form>
    </div>
  );
}
```

### 6.2 別ファイルでServer Actionsを定義

```jsx
// app/actions.js
"use server";  // ファイル全体がServer Actionsになる

export async function createTodo(formData) {
  const title = formData.get("title");

  // バリデーション
  if (!title || title.trim() === "") {
    return { error: "タイトルを入力してください" };
  }

  // データベースに保存（実際の実装）
  // await db.todos.create({ title });

  console.log("Todo作成:", title);

  return { success: true };
}

export async function deleteTodo(id) {
  // データベースから削除
  // await db.todos.delete({ where: { id } });

  console.log("Todo削除:", id);

  return { success: true };
}
```

```jsx
// app/todos/page.js
import { createTodo } from "../actions";

export default function TodosPage() {
  return (
    <div style={{ padding: "20px" }}>
      <h1>Todoリスト</h1>
      <form action={createTodo}>
        <input
          type="text"
          name="title"
          placeholder="新しいTodo..."
          style={{ padding: "10px", width: "300px" }}
        />
        <button type="submit" style={{ marginLeft: "10px" }}>
          追加
        </button>
      </form>
    </div>
  );
}
```

### 6.3 引数付きServer Action

```jsx
// app/actions.js
"use server";

export async function updateTodo(id, formData) {
  const title = formData.get("title");
  const completed = formData.get("completed") === "on";

  // 更新処理
  console.log("Todo更新:", { id, title, completed });

  return { success: true };
}
```

```jsx
// app/todos/[id]/edit/page.js
import { updateTodo } from "../../../actions";

export default async function EditTodoPage({ params }) {
  const { id } = await params;

  // bind()で引数を固定
  const updateTodoWithId = updateTodo.bind(null, id);

  return (
    <form action={updateTodoWithId}>
      <input type="text" name="title" defaultValue="既存のタイトル" />
      <label>
        <input type="checkbox" name="completed" />
        完了
      </label>
      <button type="submit">更新</button>
    </form>
  );
}
```

## 7. Server Actionsと再検証

### 7.1 revalidatePath

Server Action実行後にページを再検証（更新）できます：

```jsx
// app/actions.js
"use server";

import { revalidatePath } from "next/cache";

export async function createPost(formData) {
  const title = formData.get("title");
  const content = formData.get("content");

  // DBに保存
  // await db.posts.create({ title, content });

  // /postsページのキャッシュを無効化
  revalidatePath("/posts");

  return { success: true };
}
```

### 7.2 revalidateTag

特定のタグが付いたデータを再検証：

```jsx
// app/actions.js
"use server";

import { revalidateTag } from "next/cache";

export async function updateProduct(id, formData) {
  // 更新処理...

  // "products"タグが付いたfetchを再検証
  revalidateTag("products");

  return { success: true };
}
```

```jsx
// データフェッチ時にタグを付ける
const products = await fetch("https://api.example.com/products", {
  next: { tags: ["products"] },
});
```

### 7.3 redirect

Server Action後にリダイレクト：

```jsx
// app/actions.js
"use server";

import { redirect } from "next/navigation";

export async function createPost(formData) {
  const title = formData.get("title");

  // 保存処理...
  const newPostId = 123;

  // 作成後、新しい投稿ページにリダイレクト
  redirect(`/posts/${newPostId}`);
}
```

## 8. Client ComponentでのServer Actions

### 8.1 useFormStatus

フォームの送信状態を取得：

```jsx
// app/components/SubmitButton.js
"use client";

import { useFormStatus } from "react-dom";

export default function SubmitButton() {
  const { pending } = useFormStatus();

  return (
    <button type="submit" disabled={pending}>
      {pending ? "送信中..." : "送信"}
    </button>
  );
}
```

```jsx
// app/contact/page.js
import SubmitButton from "../components/SubmitButton";

async function submitForm(formData) {
  "use server";
  // 処理...
}

export default function ContactPage() {
  return (
    <form action={submitForm}>
      <input type="text" name="name" required />
      <SubmitButton />
    </form>
  );
}
```

### 8.2 useActionState（React 19）

Server Actionの結果を状態として管理：

```jsx
// app/login/LoginForm.js
"use client";

import { useActionState } from "react";
import { login } from "../actions";

export default function LoginForm() {
  const [state, formAction, isPending] = useActionState(login, null);

  return (
    <form action={formAction}>
      <input type="email" name="email" required />
      <input type="password" name="password" required />

      {state?.error && (
        <p style={{ color: "red" }}>{state.error}</p>
      )}

      <button type="submit" disabled={isPending}>
        {isPending ? "ログイン中..." : "ログイン"}
      </button>
    </form>
  );
}
```

```jsx
// app/actions.js
"use server";

export async function login(prevState, formData) {
  const email = formData.get("email");
  const password = formData.get("password");

  // 認証処理
  if (email !== "test@example.com" || password !== "password") {
    return { error: "メールアドレスまたはパスワードが正しくありません" };
  }

  // 成功
  return { success: true };
}
```

## 9. API RoutesとServer Actionsの使い分け

| ユースケース | 推奨 |
|-------------|------|
| フォーム送信 | Server Actions ✅ |
| データ作成/更新/削除 | Server Actions ✅ |
| 外部からのAPI呼び出し | API Routes ✅ |
| Webhook受信 | API Routes ✅ |
| ファイルアップロード | API Routes ✅ |
| 認証API | API Routes ✅ |
| 第三者向けAPI公開 | API Routes ✅ |

## 10. 実践演習

### 演習1: シンプルなAPI Route

GET `/api/time` で現在時刻を返すAPIを作成してください。

<details>
<summary>解答例</summary>

```jsx
// app/api/time/route.js
export async function GET() {
  const now = new Date().toLocaleString("ja-JP", {
    timeZone: "Asia/Tokyo",
  });

  return Response.json({
    time: now,
    timestamp: Date.now(),
  });
}
```

</details>

### 演習2: CRUD APIの作成

メモを管理するAPIを作成してください：
- GET `/api/notes` - 一覧取得
- POST `/api/notes` - 新規作成
- DELETE `/api/notes/[id]` - 削除

<details>
<summary>解答例</summary>

```jsx
// app/api/notes/route.js
let notes = [
  { id: 1, content: "最初のメモ", createdAt: new Date().toISOString() },
];

export async function GET() {
  return Response.json(notes);
}

export async function POST(request) {
  const body = await request.json();

  if (!body.content) {
    return Response.json({ error: "内容を入力してください" }, { status: 400 });
  }

  const newNote = {
    id: Date.now(),
    content: body.content,
    createdAt: new Date().toISOString(),
  };

  notes.push(newNote);
  return Response.json(newNote, { status: 201 });
}
```

```jsx
// app/api/notes/[id]/route.js
export async function DELETE(request, { params }) {
  const { id } = await params;

  // 実際はDBから削除
  return Response.json({ message: `Note ${id} を削除しました` });
}
```

</details>

### 演習3: Server Actionでフォーム処理

お問い合わせフォームをServer Actionで実装してください：
- 名前、メール、メッセージを入力
- 送信ボタンをクリックでServer Actionを実行
- 送信中は「送信中...」と表示

<details>
<summary>解答例</summary>

```jsx
// app/actions.js
"use server";

export async function submitContact(formData) {
  const name = formData.get("name");
  const email = formData.get("email");
  const message = formData.get("message");

  // バリデーション
  if (!name || !email || !message) {
    return { error: "すべての項目を入力してください" };
  }

  // 実際はDBに保存やメール送信
  console.log("お問い合わせ受信:", { name, email, message });

  // 処理に時間がかかることをシミュレート
  await new Promise((resolve) => setTimeout(resolve, 1000));

  return { success: true };
}
```

```jsx
// app/contact/page.js
import ContactForm from "./ContactForm";

export default function ContactPage() {
  return (
    <div style={{ padding: "20px" }}>
      <h1>お問い合わせ</h1>
      <ContactForm />
    </div>
  );
}
```

```jsx
// app/contact/ContactForm.js
"use client";

import { useActionState } from "react";
import { submitContact } from "../actions";

export default function ContactForm() {
  const [state, formAction, isPending] = useActionState(submitContact, null);

  return (
    <form action={formAction}>
      <div style={{ marginBottom: "10px" }}>
        <label>
          名前:
          <input type="text" name="name" required style={{ marginLeft: "10px" }} />
        </label>
      </div>
      <div style={{ marginBottom: "10px" }}>
        <label>
          メール:
          <input type="email" name="email" required style={{ marginLeft: "10px" }} />
        </label>
      </div>
      <div style={{ marginBottom: "10px" }}>
        <label>
          メッセージ:
          <textarea name="message" required style={{ marginLeft: "10px" }} />
        </label>
      </div>

      {state?.error && <p style={{ color: "red" }}>{state.error}</p>}
      {state?.success && <p style={{ color: "green" }}>送信しました！</p>}

      <button type="submit" disabled={isPending}>
        {isPending ? "送信中..." : "送信"}
      </button>
    </form>
  );
}
```

</details>

## まとめ

| 項目 | 内容 |
|------|------|
| API Routes | `app/api/*/route.js`でAPIエンドポイントを作成 |
| HTTPメソッド | GET, POST, PUT, DELETE等を関数としてexport |
| Server Actions | `"use server"`でサーバー実行関数を定義 |
| フォーム統合 | `<form action={serverAction}>` |
| 再検証 | `revalidatePath()`, `revalidateTag()` |
| リダイレクト | `redirect()` |
| 送信状態 | `useFormStatus`, `useActionState` |

### 覚えておくべきこと

1. **API Routesはapp/api/内にroute.jsを作成**
2. **Server Actionsは`"use server"`ディレクティブで定義**
3. **フォーム送信にはServer Actionsが便利**
4. **外部からのAPI呼び出しにはAPI Routes**

## 次のステップ

Next.js基礎チュートリアルはこれで完了です。次はフルスタック統合プロジェクトに進みましょう：
- [フルスタック統合チュートリアル](../08_fullstack/README.md)

## 参考リソース

- [API Routes（公式）](https://nextjs.org/docs/app/building-your-application/routing/route-handlers)
- [Server Actions（公式）](https://nextjs.org/docs/app/building-your-application/data-fetching/server-actions-and-mutations)
- [Forms（公式）](https://nextjs.org/docs/app/building-your-application/data-fetching/forms)
