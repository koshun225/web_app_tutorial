# Reactコンポーネントとpropsチュートリアル

## 学習目標

- 関数コンポーネントの基本構文を理解する
- JSXの書き方とHTMLとの違いを理解する
- propsを使ってデータを受け渡しできる
- コンポーネントを分割して再利用できる

## 前提知識

- [React入門：プロジェクトセットアップチュートリアル](01_react_setup.md)を完了していること
- ES6+の基本構文（アロー関数、分割代入）を理解していること

## 1. コンポーネントとは

### Reactコンポーネントの概念

コンポーネントとは、UIを構成する再利用可能な部品です。レゴブロックのように、小さな部品を組み合わせて大きなUIを構築します。

```
┌─────────────────────────────────────────┐
│  App（ページ全体）                        │
│  ┌───────────────────────────────────┐  │
│  │  Header（ヘッダー）                  │  │
│  │  ┌─────────┐ ┌─────────┐          │  │
│  │  │  Logo   │ │  Nav    │          │  │
│  │  └─────────┘ └─────────┘          │  │
│  └───────────────────────────────────┘  │
│  ┌───────────────────────────────────┐  │
│  │  Main（メインコンテンツ）            │  │
│  │  ┌─────────┐ ┌─────────┐          │  │
│  │  │  Card   │ │  Card   │          │  │
│  │  └─────────┘ └─────────┘          │  │
│  └───────────────────────────────────┘  │
│  ┌───────────────────────────────────┐  │
│  │  Footer（フッター）                  │  │
│  └───────────────────────────────────┘  │
└─────────────────────────────────────────┘
```

### コンポーネントのメリット

| メリット | 説明 |
|----------|------|
| 再利用性 | 同じコンポーネントを何度も使える |
| 保守性 | 変更が必要な場所が明確になる |
| 可読性 | コードが整理されて読みやすくなる |
| テスト性 | 小さな単位でテストできる |

## 2. 関数コンポーネントの基本

### 最小のコンポーネント

```jsx
// 関数コンポーネントの定義
function Greeting() {
  return <h1>Hello, World!</h1>;
}

// アロー関数でも書ける
const Greeting = () => {
  return <h1>Hello, World!</h1>;
};

// 1行なら省略形も可能
const Greeting = () => <h1>Hello, World!</h1>;
```

### コンポーネントのルール

```jsx
// ✅ コンポーネント名は大文字で始める（PascalCase）
function UserProfile() { ... }

// ❌ 小文字で始めるとHTMLタグと見なされる
function userProfile() { ... }  // 動作しない
```

### コンポーネントの使用

```jsx
// App.jsx
import Greeting from './Greeting';

function App() {
  return (
    <div>
      <Greeting />  {/* コンポーネントをHTMLタグのように使う */}
      <Greeting />  {/* 何度でも使える */}
    </div>
  );
}
```

## 3. 複数ファイルでのコンポーネント管理

### ファイル構造

```
src/
├── components/          # コンポーネントを格納
│   ├── Header.jsx
│   ├── Footer.jsx
│   └── Card.jsx
├── App.jsx
└── main.jsx
```

### コンポーネントファイルの作成

```jsx
// src/components/Header.jsx
function Header() {
  return (
    <header style={{ backgroundColor: '#333', color: 'white', padding: '10px' }}>
      <h1>My Website</h1>
    </header>
  );
}

export default Header;  // 外部からインポートできるようにする
```

```jsx
// src/components/Footer.jsx
function Footer() {
  const year = new Date().getFullYear();
  return (
    <footer style={{ backgroundColor: '#333', color: 'white', padding: '10px' }}>
      <p>&copy; {year} My Website</p>
    </footer>
  );
}

export default Footer;
```

### コンポーネントのインポートと使用

```jsx
// src/App.jsx
import Header from './components/Header';
import Footer from './components/Footer';

function App() {
  return (
    <div>
      <Header />
      <main style={{ padding: '20px' }}>
        <h2>コンテンツ</h2>
        <p>ここにメインコンテンツが入ります。</p>
      </main>
      <Footer />
    </div>
  );
}

export default App;
```

## 4. Props（プロパティ）

### propsとは

propsは、親コンポーネントから子コンポーネントにデータを渡すための仕組みです。

```
┌─────────────────────┐
│  親コンポーネント     │
│                     │
│  <Greeting          │
│    name="Alice"  ───┼───► props.name = "Alice"
│  />                 │
└─────────────────────┘
         │
         ▼
┌─────────────────────┐
│  子コンポーネント     │
│                     │
│  function Greeting  │
│    ({ name }) {     │
│    return <h1>      │
│      Hello, {name}! │
│    </h1>            │
│  }                  │
└─────────────────────┘
```

### propsの基本的な使い方

```jsx
// 子コンポーネント: propsを受け取る
function Greeting(props) {
  return <h1>Hello, {props.name}!</h1>;
}

// 親コンポーネント: propsを渡す
function App() {
  return (
    <div>
      <Greeting name="Alice" />
      <Greeting name="Bob" />
      <Greeting name="Charlie" />
    </div>
  );
}
```

**出力結果：**
```
Hello, Alice!
Hello, Bob!
Hello, Charlie!
```

### 分割代入でpropsを受け取る

```jsx
// 方法1: 関数の引数で分割代入（推奨）
function Greeting({ name }) {
  return <h1>Hello, {name}!</h1>;
}

// 方法2: 関数内で分割代入
function Greeting(props) {
  const { name } = props;
  return <h1>Hello, {name}!</h1>;
}
```

### 複数のprops

```jsx
// 複数のpropsを受け取る
function UserCard({ name, age, email }) {
  return (
    <div style={{ border: '1px solid #ccc', padding: '15px', margin: '10px' }}>
      <h2>{name}</h2>
      <p>年齢: {age}歳</p>
      <p>メール: {email}</p>
    </div>
  );
}

// 使用例
function App() {
  return (
    <div>
      <UserCard name="Alice" age={25} email="alice@example.com" />
      <UserCard name="Bob" age={30} email="bob@example.com" />
    </div>
  );
}
```

**注意：** 数値は`{}`で囲み、文字列は`""`で囲みます。

### propsのデータ型

```jsx
function Example({
  text,      // 文字列: "hello"
  number,    // 数値: {42}
  flag,      // 真偽値: {true}
  items,     // 配列: {[1, 2, 3]}
  user,      // オブジェクト: {{ name: "Alice" }}
  onClick    // 関数: {() => console.log('clicked')}
}) {
  // ...
}

// 使用例
<Example
  text="hello"
  number={42}
  flag={true}
  items={[1, 2, 3]}
  user={{ name: "Alice", age: 25 }}
  onClick={() => console.log('clicked')}
/>
```

## 5. propsのデフォルト値

### デフォルト値の設定

```jsx
// 方法1: 分割代入でデフォルト値を設定（推奨）
function Greeting({ name = "ゲスト" }) {
  return <h1>Hello, {name}!</h1>;
}

// 方法2: defaultPropsを使用
function Greeting({ name }) {
  return <h1>Hello, {name}!</h1>;
}
Greeting.defaultProps = {
  name: "ゲスト"
};
```

```jsx
// 使用例
function App() {
  return (
    <div>
      <Greeting name="Alice" />  {/* Hello, Alice! */}
      <Greeting />               {/* Hello, ゲスト! */}
    </div>
  );
}
```

## 6. children props

### childrenとは

`children`は特殊なpropsで、コンポーネントの開始タグと終了タグの間に記述した内容を受け取ります。

```jsx
// Cardコンポーネント: childrenを受け取る
function Card({ title, children }) {
  return (
    <div style={{
      border: '1px solid #ddd',
      borderRadius: '8px',
      padding: '16px',
      margin: '10px'
    }}>
      <h3 style={{ marginTop: 0 }}>{title}</h3>
      <div>{children}</div>
    </div>
  );
}

// 使用例
function App() {
  return (
    <div>
      <Card title="お知らせ">
        <p>明日は祝日です。</p>
        <p>お休みをお楽しみください。</p>
      </Card>

      <Card title="注意事項">
        <ul>
          <li>パスワードは安全に管理してください</li>
          <li>定期的にバックアップを取りましょう</li>
        </ul>
      </Card>
    </div>
  );
}
```

### レイアウトコンポーネント

childrenを使うと、レイアウトコンポーネントを作成できます：

```jsx
// Layoutコンポーネント
function Layout({ children }) {
  return (
    <div>
      <header style={{ backgroundColor: '#333', color: 'white', padding: '20px' }}>
        <h1>My App</h1>
      </header>
      <main style={{ padding: '20px', minHeight: '300px' }}>
        {children}
      </main>
      <footer style={{ backgroundColor: '#333', color: 'white', padding: '10px' }}>
        &copy; 2024 My App
      </footer>
    </div>
  );
}

// 使用例
function App() {
  return (
    <Layout>
      <h2>ようこそ</h2>
      <p>これはメインコンテンツです。</p>
    </Layout>
  );
}
```

## 7. コンポーネントの分割

### 分割前（大きなコンポーネント）

```jsx
function App() {
  const users = [
    { id: 1, name: "Alice", email: "alice@example.com" },
    { id: 2, name: "Bob", email: "bob@example.com" },
  ];

  return (
    <div>
      <header>
        <h1>ユーザー管理</h1>
        <nav>
          <a href="/">Home</a>
          <a href="/about">About</a>
        </nav>
      </header>
      <main>
        <h2>ユーザー一覧</h2>
        <ul>
          {users.map(user => (
            <li key={user.id}>
              <strong>{user.name}</strong>
              <span>{user.email}</span>
            </li>
          ))}
        </ul>
      </main>
      <footer>
        <p>&copy; 2024</p>
      </footer>
    </div>
  );
}
```

### 分割後（小さなコンポーネントに分割）

```jsx
// Header.jsx
function Header() {
  return (
    <header>
      <h1>ユーザー管理</h1>
      <nav>
        <a href="/">Home</a>
        <a href="/about">About</a>
      </nav>
    </header>
  );
}

// UserItem.jsx
function UserItem({ name, email }) {
  return (
    <li>
      <strong>{name}</strong>
      <span> - {email}</span>
    </li>
  );
}

// UserList.jsx
function UserList({ users }) {
  return (
    <main>
      <h2>ユーザー一覧</h2>
      <ul>
        {users.map(user => (
          <UserItem
            key={user.id}
            name={user.name}
            email={user.email}
          />
        ))}
      </ul>
    </main>
  );
}

// Footer.jsx
function Footer() {
  return (
    <footer>
      <p>&copy; 2024</p>
    </footer>
  );
}

// App.jsx
function App() {
  const users = [
    { id: 1, name: "Alice", email: "alice@example.com" },
    { id: 2, name: "Bob", email: "bob@example.com" },
  ];

  return (
    <div>
      <Header />
      <UserList users={users} />
      <Footer />
    </div>
  );
}
```

### 分割の基準

| 基準 | 説明 |
|------|------|
| 再利用性 | 他の場所でも使えそうか？ |
| 複雑さ | 1つのコンポーネントが大きすぎないか？ |
| 責任 | 1つのコンポーネントが複数の役割を持っていないか？ |
| テスト | 独立してテストできる単位か？ |

**目安：** 50〜100行を超えたら分割を検討しましょう。

## 8. 配列データの表示（mapとkey）

### mapで配列をレンダリング

```jsx
function FruitList() {
  const fruits = ["Apple", "Banana", "Cherry"];

  return (
    <ul>
      {fruits.map((fruit, index) => (
        <li key={index}>{fruit}</li>
      ))}
    </ul>
  );
}
```

### keyの重要性

```jsx
// ✅ 一意のIDをkeyに使用（推奨）
const users = [
  { id: 1, name: "Alice" },
  { id: 2, name: "Bob" },
];

<ul>
  {users.map(user => (
    <li key={user.id}>{user.name}</li>
  ))}
</ul>

// ⚠️ indexをkeyに使用（並び替えや削除がない場合のみ）
<ul>
  {items.map((item, index) => (
    <li key={index}>{item}</li>
  ))}
</ul>
```

**なぜkeyが必要？**

Reactはkeyを使って、どの要素が変更・追加・削除されたかを効率的に判断します。

```jsx
// keyがないと警告が出る
// Warning: Each child in a list should have a unique "key" prop.
```

### オブジェクト配列のレンダリング

```jsx
function ProductList() {
  const products = [
    { id: 1, name: "ノートPC", price: 80000 },
    { id: 2, name: "マウス", price: 3000 },
    { id: 3, name: "キーボード", price: 8000 },
  ];

  return (
    <div>
      <h2>商品一覧</h2>
      {products.map(product => (
        <div key={product.id} style={{
          border: '1px solid #ddd',
          padding: '10px',
          margin: '5px'
        }}>
          <h3>{product.name}</h3>
          <p>価格: ¥{product.price.toLocaleString()}</p>
        </div>
      ))}
    </div>
  );
}
```

## 9. 条件付きレンダリング

### 論理AND演算子（&&）

```jsx
function Notification({ count }) {
  return (
    <div>
      {count > 0 && <p>{count}件の通知があります</p>}
    </div>
  );
}
```

### 三項演算子

```jsx
function LoginStatus({ isLoggedIn }) {
  return (
    <div>
      {isLoggedIn ? (
        <p>ログイン中です</p>
      ) : (
        <p>ログインしてください</p>
      )}
    </div>
  );
}
```

### 早期return

```jsx
function UserProfile({ user }) {
  // userがnullの場合は早期return
  if (!user) {
    return <p>ユーザーが見つかりません</p>;
  }

  return (
    <div>
      <h2>{user.name}</h2>
      <p>{user.email}</p>
    </div>
  );
}
```

## 10. スタイリング

### インラインスタイル

```jsx
function StyledComponent() {
  const style = {
    backgroundColor: '#3498db',
    color: 'white',
    padding: '20px',
    borderRadius: '8px'
  };

  return (
    <div style={style}>
      インラインスタイル
    </div>
  );
}
```

**注意：** CSSのプロパティ名はキャメルケースで書きます。

| CSS | JSX |
|-----|-----|
| background-color | backgroundColor |
| font-size | fontSize |
| border-radius | borderRadius |

### CSSファイルのインポート

```jsx
// App.css
// .card {
//   background-color: #f0f0f0;
//   padding: 20px;
//   border-radius: 8px;
// }

// App.jsx
import './App.css';

function App() {
  return <div className="card">CSSクラスを適用</div>;
}
```

### 動的なスタイル

```jsx
function Button({ isPrimary }) {
  const baseStyle = {
    padding: '10px 20px',
    border: 'none',
    borderRadius: '4px',
    cursor: 'pointer'
  };

  const primaryStyle = {
    ...baseStyle,
    backgroundColor: '#3498db',
    color: 'white'
  };

  const secondaryStyle = {
    ...baseStyle,
    backgroundColor: '#ecf0f1',
    color: '#333'
  };

  return (
    <button style={isPrimary ? primaryStyle : secondaryStyle}>
      ボタン
    </button>
  );
}
```

## 11. 実践演習

### 演習1: プロフィールカードコンポーネント

以下の要件でプロフィールカードを作成してください：
- props: `name`, `job`, `bio`
- カードのスタイルを適用

<details>
<summary>解答例</summary>

```jsx
function ProfileCard({ name, job, bio }) {
  const cardStyle = {
    border: '1px solid #ddd',
    borderRadius: '8px',
    padding: '20px',
    maxWidth: '300px',
    boxShadow: '0 2px 4px rgba(0,0,0,0.1)'
  };

  return (
    <div style={cardStyle}>
      <h2 style={{ marginTop: 0 }}>{name}</h2>
      <p style={{ color: '#666' }}>{job}</p>
      <p>{bio}</p>
    </div>
  );
}

// 使用例
function App() {
  return (
    <div style={{ padding: '20px' }}>
      <ProfileCard
        name="Alice"
        job="Frontend Developer"
        bio="Reactが大好きです。"
      />
    </div>
  );
}
```

</details>

### 演習2: 商品一覧コンポーネント

商品データを受け取り、一覧表示するコンポーネントを作成してください：

```jsx
const products = [
  { id: 1, name: "MacBook Pro", price: 200000, inStock: true },
  { id: 2, name: "iPad", price: 80000, inStock: false },
  { id: 3, name: "AirPods", price: 25000, inStock: true },
];
```

要件：
- 在庫ありの商品は緑色、なしの商品は赤色で表示
- 価格は3桁区切りで表示

<details>
<summary>解答例</summary>

```jsx
function ProductItem({ name, price, inStock }) {
  const style = {
    padding: '15px',
    margin: '10px',
    border: '1px solid #ddd',
    borderRadius: '8px',
    backgroundColor: inStock ? '#e8f5e9' : '#ffebee'
  };

  return (
    <div style={style}>
      <h3>{name}</h3>
      <p>価格: ¥{price.toLocaleString()}</p>
      <p style={{ color: inStock ? 'green' : 'red' }}>
        {inStock ? '在庫あり' : '在庫なし'}
      </p>
    </div>
  );
}

function ProductList({ products }) {
  return (
    <div>
      <h2>商品一覧</h2>
      {products.map(product => (
        <ProductItem
          key={product.id}
          name={product.name}
          price={product.price}
          inStock={product.inStock}
        />
      ))}
    </div>
  );
}

function App() {
  const products = [
    { id: 1, name: "MacBook Pro", price: 200000, inStock: true },
    { id: 2, name: "iPad", price: 80000, inStock: false },
    { id: 3, name: "AirPods", price: 25000, inStock: true },
  ];

  return (
    <div style={{ padding: '20px' }}>
      <ProductList products={products} />
    </div>
  );
}
```

</details>

### 演習3: Layoutコンポーネント

childrenを使ったLayoutコンポーネントを作成し、複数のページで共通のレイアウトを適用してください。

<details>
<summary>解答例</summary>

```jsx
function Layout({ children, title }) {
  return (
    <div style={{ minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
      <header style={{
        backgroundColor: '#2c3e50',
        color: 'white',
        padding: '15px 20px'
      }}>
        <h1 style={{ margin: 0 }}>{title}</h1>
      </header>
      <main style={{ flex: 1, padding: '20px' }}>
        {children}
      </main>
      <footer style={{
        backgroundColor: '#34495e',
        color: 'white',
        padding: '10px 20px',
        textAlign: 'center'
      }}>
        &copy; 2024 My App
      </footer>
    </div>
  );
}

function HomePage() {
  return (
    <Layout title="ホーム">
      <h2>ようこそ</h2>
      <p>これはホームページです。</p>
    </Layout>
  );
}

function AboutPage() {
  return (
    <Layout title="このサイトについて">
      <h2>About</h2>
      <p>Reactを学習中です。</p>
    </Layout>
  );
}

function App() {
  return <HomePage />;
}
```

</details>

## まとめ

| 概念 | 説明 |
|------|------|
| コンポーネント | 再利用可能なUI部品 |
| props | 親→子へのデータ受け渡し |
| children | タグ間のコンテンツを受け取る |
| key | 配列要素の識別子（必須） |
| 条件付きレンダリング | &&や三項演算子で表示制御 |

### ベストプラクティス

1. **コンポーネント名は大文字で始める**（PascalCase）
2. **propsは分割代入で受け取る**
3. **keyには一意のIDを使う**（indexは最終手段）
4. **大きなコンポーネントは分割する**
5. **単一責任の原則を意識する**

## 次のステップ

次のチュートリアルでは、Hooks（useState、useEffect）を使った状態管理を学びます：
- [React Hooks（useState, useEffect）チュートリアル](03_react_hooks.md)

## 参考リソース

- [React公式: コンポーネントとprops](https://ja.react.dev/learn/passing-props-to-a-component)
- [React公式: 条件付きレンダリング](https://ja.react.dev/learn/conditional-rendering)
- [React公式: リストとkey](https://ja.react.dev/learn/rendering-lists)
