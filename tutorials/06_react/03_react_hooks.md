# React Hooks（useState, useEffect）チュートリアル

## 学習目標

- Hooksの概念と使い方を理解する
- useStateで状態管理ができる
- useEffectで副作用処理ができる
- useRefでDOM要素を参照できる

## 前提知識

- [Reactコンポーネントとpropsチュートリアル](02_react_components.md)を完了していること
- 非同期処理（Promise、async/await）を理解していること

## 1. Hooksとは

### Hooksの概要

Hooks（フックス）は、React 16.8で導入された機能で、関数コンポーネントで状態やライフサイクルを扱えるようにするものです。

```jsx
// Hooks以前: クラスコンポーネントが必要だった
class Counter extends React.Component {
  state = { count: 0 };
  render() {
    return <button onClick={() => this.setState({ count: this.state.count + 1 })}>
      {this.state.count}
    </button>;
  }
}

// Hooks以降: 関数コンポーネントで状態管理可能
function Counter() {
  const [count, setCount] = useState(0);
  return <button onClick={() => setCount(count + 1)}>{count}</button>;
}
```

### 主要なHooks一覧

| Hook | 用途 |
|------|------|
| useState | 状態管理（数値、文字列、オブジェクト等） |
| useEffect | 副作用処理（データ取得、タイマー、DOM操作） |
| useRef | DOM要素の参照、値の保持 |
| useContext | コンテキスト（グローバルな状態）の参照 |
| useMemo | 計算結果のメモ化（最適化） |
| useCallback | 関数のメモ化（最適化） |

### Hooksのルール

```jsx
// ✅ 関数コンポーネントのトップレベルで呼ぶ
function Example() {
  const [count, setCount] = useState(0);  // OK
  // ...
}

// ❌ 条件文の中で呼ばない
function BadExample() {
  if (someCondition) {
    const [count, setCount] = useState(0);  // NG
  }
}

// ❌ ループの中で呼ばない
function BadExample() {
  for (let i = 0; i < 3; i++) {
    const [count, setCount] = useState(0);  // NG
  }
}
```

## 2. useState - 状態管理

### 基本的な使い方

```jsx
import { useState } from 'react';

function Counter() {
  // 状態変数と更新関数を分割代入で取得
  // useState(初期値) を呼び出す
  const [count, setCount] = useState(0);

  return (
    <div>
      <p>カウント: {count}</p>
      <button onClick={() => setCount(count + 1)}>+1</button>
      <button onClick={() => setCount(count - 1)}>-1</button>
      <button onClick={() => setCount(0)}>リセット</button>
    </div>
  );
}
```

**コード解説：**
- `const [count, setCount]`: 配列の分割代入
- `count`: 現在の状態の値（読み取り専用）
- `setCount`: 状態を更新する関数
- `useState(0)`: 初期値は0

### 文字列の状態

```jsx
function TextInput() {
  const [text, setText] = useState("");

  return (
    <div>
      <input
        type="text"
        value={text}
        onChange={(e) => setText(e.target.value)}
      />
      <p>入力値: {text}</p>
      <p>文字数: {text.length}</p>
    </div>
  );
}
```

### 真偽値の状態

```jsx
function Toggle() {
  const [isOn, setIsOn] = useState(false);

  return (
    <div>
      <p>状態: {isOn ? "ON" : "OFF"}</p>
      <button onClick={() => setIsOn(!isOn)}>
        切り替え
      </button>
    </div>
  );
}
```

### オブジェクトの状態

```jsx
function UserForm() {
  const [user, setUser] = useState({
    name: "",
    email: "",
    age: 0
  });

  // オブジェクトの一部を更新する場合は、スプレッド演算子で展開
  const handleNameChange = (e) => {
    setUser({
      ...user,           // 既存のプロパティを展開
      name: e.target.value  // nameだけ更新
    });
  };

  return (
    <div>
      <input
        type="text"
        placeholder="名前"
        value={user.name}
        onChange={handleNameChange}
      />
      <input
        type="email"
        placeholder="メール"
        value={user.email}
        onChange={(e) => setUser({ ...user, email: e.target.value })}
      />
      <p>名前: {user.name}</p>
      <p>メール: {user.email}</p>
    </div>
  );
}
```

**重要：** オブジェクトは直接変更せず、新しいオブジェクトを作成して更新します。

```jsx
// ❌ 直接変更は動作しない
user.name = "Alice";
setUser(user);

// ✅ 新しいオブジェクトを作成
setUser({ ...user, name: "Alice" });
```

### 配列の状態

```jsx
function TodoList() {
  const [todos, setTodos] = useState([
    { id: 1, text: "買い物", done: false },
    { id: 2, text: "勉強", done: false }
  ]);

  // 追加
  const addTodo = (text) => {
    const newTodo = {
      id: Date.now(),  // 簡易的なID生成
      text: text,
      done: false
    };
    setTodos([...todos, newTodo]);  // 既存の配列に追加
  };

  // 削除
  const deleteTodo = (id) => {
    setTodos(todos.filter(todo => todo.id !== id));
  };

  // 更新（完了状態を切り替え）
  const toggleTodo = (id) => {
    setTodos(todos.map(todo =>
      todo.id === id ? { ...todo, done: !todo.done } : todo
    ));
  };

  return (
    <div>
      <button onClick={() => addTodo("新しいタスク")}>追加</button>
      <ul>
        {todos.map(todo => (
          <li key={todo.id}>
            <span style={{
              textDecoration: todo.done ? "line-through" : "none"
            }}>
              {todo.text}
            </span>
            <button onClick={() => toggleTodo(todo.id)}>完了</button>
            <button onClick={() => deleteTodo(todo.id)}>削除</button>
          </li>
        ))}
      </ul>
    </div>
  );
}
```

### 関数型の更新

前の状態に基づいて更新する場合は、関数型の更新を使います：

```jsx
function Counter() {
  const [count, setCount] = useState(0);

  // ❌ 連続で呼んでも期待通りに動かない場合がある
  const incrementThree = () => {
    setCount(count + 1);
    setCount(count + 1);
    setCount(count + 1);
    // countは一度しか更新されない可能性がある
  };

  // ✅ 関数型更新：前の値を使って更新
  const incrementThreeSafe = () => {
    setCount(prev => prev + 1);
    setCount(prev => prev + 1);
    setCount(prev => prev + 1);
    // 確実に3回インクリメントされる
  };

  return (
    <div>
      <p>カウント: {count}</p>
      <button onClick={incrementThreeSafe}>+3</button>
    </div>
  );
}
```

## 3. useEffect - 副作用処理

### 副作用（Side Effect）とは

副作用とは、コンポーネントのレンダリング以外の処理のことです：

- データの取得（API呼び出し）
- タイマーの設定
- DOMの直接操作
- ログ出力
- イベントリスナーの登録

### 基本的な使い方

```jsx
import { useState, useEffect } from 'react';

function Example() {
  const [count, setCount] = useState(0);

  // useEffect(実行する関数, 依存配列)
  useEffect(() => {
    // この処理はレンダリング後に実行される
    console.log("コンポーネントがレンダリングされました");
    document.title = `カウント: ${count}`;
  }, [count]);  // countが変更されたときに実行

  return (
    <div>
      <p>カウント: {count}</p>
      <button onClick={() => setCount(count + 1)}>+1</button>
    </div>
  );
}
```

### 依存配列のパターン

```jsx
// パターン1: 毎回実行（依存配列なし）
useEffect(() => {
  console.log("毎回のレンダリング後に実行");
});

// パターン2: 初回のみ実行（空の依存配列）
useEffect(() => {
  console.log("マウント時に1回だけ実行");
}, []);

// パターン3: 特定の値が変更されたときに実行
useEffect(() => {
  console.log("countまたはnameが変更されたときに実行");
}, [count, name]);
```

### クリーンアップ処理

イベントリスナーやタイマーは、コンポーネントがアンマウントされるときに解除する必要があります：

```jsx
function Timer() {
  const [seconds, setSeconds] = useState(0);

  useEffect(() => {
    // セットアップ：タイマーを開始
    const intervalId = setInterval(() => {
      setSeconds(prev => prev + 1);
    }, 1000);

    // クリーンアップ関数を返す
    return () => {
      clearInterval(intervalId);  // タイマーを解除
      console.log("タイマーを停止しました");
    };
  }, []);  // 空の依存配列：マウント時に開始、アンマウント時に停止

  return <p>経過時間: {seconds}秒</p>;
}
```

### ウィンドウサイズの監視

```jsx
function WindowSize() {
  const [size, setSize] = useState({
    width: window.innerWidth,
    height: window.innerHeight
  });

  useEffect(() => {
    // イベントハンドラー
    const handleResize = () => {
      setSize({
        width: window.innerWidth,
        height: window.innerHeight
      });
    };

    // イベントリスナーを登録
    window.addEventListener('resize', handleResize);

    // クリーンアップ：イベントリスナーを解除
    return () => {
      window.removeEventListener('resize', handleResize);
    };
  }, []);

  return (
    <p>ウィンドウサイズ: {size.width} x {size.height}</p>
  );
}
```

### データ取得（API呼び出し）

```jsx
function UserList() {
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    // 非同期処理を実行する関数を定義
    const fetchUsers = async () => {
      try {
        setLoading(true);
        const response = await fetch('https://jsonplaceholder.typicode.com/users');

        if (!response.ok) {
          throw new Error('データの取得に失敗しました');
        }

        const data = await response.json();
        setUsers(data);
        setError(null);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchUsers();
  }, []);  // 空の依存配列：マウント時に1回だけ実行

  if (loading) return <p>読み込み中...</p>;
  if (error) return <p>エラー: {error}</p>;

  return (
    <ul>
      {users.map(user => (
        <li key={user.id}>{user.name}</li>
      ))}
    </ul>
  );
}
```

### 依存配列の注意点

```jsx
// ❌ 依存配列に含めるべき値を含めていない
function SearchResults({ query }) {
  const [results, setResults] = useState([]);

  useEffect(() => {
    fetch(`/api/search?q=${query}`)  // queryを使っている
      .then(res => res.json())
      .then(data => setResults(data));
  }, []);  // queryが変わっても再実行されない！

  return <div>{results.map(r => <p key={r.id}>{r.title}</p>)}</div>;
}

// ✅ 使用している値を依存配列に含める
function SearchResults({ query }) {
  const [results, setResults] = useState([]);

  useEffect(() => {
    fetch(`/api/search?q=${query}`)
      .then(res => res.json())
      .then(data => setResults(data));
  }, [query]);  // queryが変わったら再実行

  return <div>{results.map(r => <p key={r.id}>{r.title}</p>)}</div>;
}
```

## 4. useRef - DOM参照と値の保持

### DOM要素の参照

```jsx
import { useRef } from 'react';

function TextInput() {
  // refオブジェクトを作成
  const inputRef = useRef(null);

  const focusInput = () => {
    // ref.currentでDOM要素にアクセス
    inputRef.current.focus();
  };

  const clearInput = () => {
    inputRef.current.value = "";
    inputRef.current.focus();
  };

  return (
    <div>
      {/* ref属性でDOM要素を参照 */}
      <input ref={inputRef} type="text" placeholder="入力してください" />
      <button onClick={focusInput}>フォーカス</button>
      <button onClick={clearInput}>クリア</button>
    </div>
  );
}
```

### 値の保持（再レンダリングなし）

useRefは、再レンダリングを引き起こさずに値を保持できます：

```jsx
function Counter() {
  const [count, setCount] = useState(0);
  const renderCount = useRef(0);

  // レンダリングごとにカウントアップ（再レンダリングは発生しない）
  renderCount.current++;

  return (
    <div>
      <p>カウント: {count}</p>
      <p>レンダリング回数: {renderCount.current}</p>
      <button onClick={() => setCount(count + 1)}>+1</button>
    </div>
  );
}
```

### 前回の値を保持

```jsx
function Counter() {
  const [count, setCount] = useState(0);
  const prevCountRef = useRef();

  useEffect(() => {
    // レンダリング後に現在の値を保持
    prevCountRef.current = count;
  }, [count]);

  return (
    <div>
      <p>現在: {count}</p>
      <p>前回: {prevCountRef.current ?? "なし"}</p>
      <button onClick={() => setCount(count + 1)}>+1</button>
    </div>
  );
}
```

### タイマーIDの保持

```jsx
function Stopwatch() {
  const [time, setTime] = useState(0);
  const [isRunning, setIsRunning] = useState(false);
  const intervalRef = useRef(null);

  const start = () => {
    if (isRunning) return;
    setIsRunning(true);
    intervalRef.current = setInterval(() => {
      setTime(prev => prev + 1);
    }, 1000);
  };

  const stop = () => {
    setIsRunning(false);
    clearInterval(intervalRef.current);
  };

  const reset = () => {
    stop();
    setTime(0);
  };

  // クリーンアップ
  useEffect(() => {
    return () => {
      if (intervalRef.current) {
        clearInterval(intervalRef.current);
      }
    };
  }, []);

  return (
    <div>
      <p style={{ fontSize: '48px' }}>{time}秒</p>
      <button onClick={start} disabled={isRunning}>開始</button>
      <button onClick={stop} disabled={!isRunning}>停止</button>
      <button onClick={reset}>リセット</button>
    </div>
  );
}
```

## 5. 複数のHooksを組み合わせる

### カスタムフック

複数のHooksをまとめて再利用可能なカスタムフックを作成できます：

```jsx
// カスタムフック: ローカルストレージと連携
function useLocalStorage(key, initialValue) {
  // 初期値をローカルストレージから取得
  const [value, setValue] = useState(() => {
    const saved = localStorage.getItem(key);
    return saved !== null ? JSON.parse(saved) : initialValue;
  });

  // valueが変更されたらローカルストレージに保存
  useEffect(() => {
    localStorage.setItem(key, JSON.stringify(value));
  }, [key, value]);

  return [value, setValue];
}

// 使用例
function App() {
  const [name, setName] = useLocalStorage('name', '');

  return (
    <div>
      <input
        type="text"
        value={name}
        onChange={(e) => setName(e.target.value)}
        placeholder="名前を入力"
      />
      <p>こんにちは、{name || 'ゲスト'}さん</p>
    </div>
  );
}
```

### データ取得のカスタムフック

```jsx
// カスタムフック: データ取得
function useFetch(url) {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        setLoading(true);
        const response = await fetch(url);
        if (!response.ok) {
          throw new Error('Network response was not ok');
        }
        const json = await response.json();
        setData(json);
        setError(null);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, [url]);

  return { data, loading, error };
}

// 使用例
function UserProfile({ userId }) {
  const { data: user, loading, error } = useFetch(
    `https://jsonplaceholder.typicode.com/users/${userId}`
  );

  if (loading) return <p>読み込み中...</p>;
  if (error) return <p>エラー: {error}</p>;

  return (
    <div>
      <h2>{user.name}</h2>
      <p>Email: {user.email}</p>
    </div>
  );
}
```

## 6. 実践例: Todoアプリ

すべてのHooksを組み合わせたTodoアプリの例：

```jsx
import { useState, useEffect, useRef } from 'react';

function TodoApp() {
  const [todos, setTodos] = useState(() => {
    // 初期値をローカルストレージから取得
    const saved = localStorage.getItem('todos');
    return saved ? JSON.parse(saved) : [];
  });
  const [inputText, setInputText] = useState('');
  const inputRef = useRef(null);

  // todosが変更されたらローカルストレージに保存
  useEffect(() => {
    localStorage.setItem('todos', JSON.stringify(todos));
  }, [todos]);

  // マウント時にinputにフォーカス
  useEffect(() => {
    inputRef.current.focus();
  }, []);

  const addTodo = (e) => {
    e.preventDefault();
    if (!inputText.trim()) return;

    const newTodo = {
      id: Date.now(),
      text: inputText,
      completed: false
    };
    setTodos([...todos, newTodo]);
    setInputText('');
  };

  const toggleTodo = (id) => {
    setTodos(todos.map(todo =>
      todo.id === id ? { ...todo, completed: !todo.completed } : todo
    ));
  };

  const deleteTodo = (id) => {
    setTodos(todos.filter(todo => todo.id !== id));
  };

  const completedCount = todos.filter(todo => todo.completed).length;

  return (
    <div style={{ padding: '20px', maxWidth: '400px', margin: '0 auto' }}>
      <h1>Todoリスト</h1>

      <form onSubmit={addTodo} style={{ marginBottom: '20px' }}>
        <input
          ref={inputRef}
          type="text"
          value={inputText}
          onChange={(e) => setInputText(e.target.value)}
          placeholder="新しいタスクを入力"
          style={{ width: '70%', padding: '8px' }}
        />
        <button type="submit" style={{ padding: '8px 16px' }}>追加</button>
      </form>

      <p>完了: {completedCount} / {todos.length}</p>

      <ul style={{ listStyle: 'none', padding: 0 }}>
        {todos.map(todo => (
          <li
            key={todo.id}
            style={{
              display: 'flex',
              alignItems: 'center',
              padding: '10px',
              borderBottom: '1px solid #eee'
            }}
          >
            <input
              type="checkbox"
              checked={todo.completed}
              onChange={() => toggleTodo(todo.id)}
            />
            <span style={{
              flex: 1,
              marginLeft: '10px',
              textDecoration: todo.completed ? 'line-through' : 'none',
              color: todo.completed ? '#999' : '#333'
            }}>
              {todo.text}
            </span>
            <button onClick={() => deleteTodo(todo.id)}>削除</button>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default TodoApp;
```

## 7. 実践演習

### 演習1: カウンターアプリ

以下の機能を持つカウンターを作成してください：
- +1、-1ボタン
- カウントが10以上になったら「たくさん！」と表示
- リセットボタン

<details>
<summary>解答例</summary>

```jsx
function Counter() {
  const [count, setCount] = useState(0);

  return (
    <div style={{ textAlign: 'center', padding: '20px' }}>
      <h1>{count}</h1>
      {count >= 10 && <p style={{ color: 'red' }}>たくさん！</p>}
      <button onClick={() => setCount(count + 1)}>+1</button>
      <button onClick={() => setCount(count - 1)}>-1</button>
      <button onClick={() => setCount(0)}>リセット</button>
    </div>
  );
}
```

</details>

### 演習2: デジタル時計

現在時刻をリアルタイムで表示するコンポーネントを作成してください。

ヒント：
- setIntervalで1秒ごとに更新
- useEffectでタイマーを設定・解除

<details>
<summary>解答例</summary>

```jsx
function Clock() {
  const [time, setTime] = useState(new Date());

  useEffect(() => {
    const timerId = setInterval(() => {
      setTime(new Date());
    }, 1000);

    return () => clearInterval(timerId);
  }, []);

  const formatTime = (date) => {
    return date.toLocaleTimeString('ja-JP');
  };

  return (
    <div style={{
      fontSize: '48px',
      fontFamily: 'monospace',
      textAlign: 'center',
      padding: '20px'
    }}>
      {formatTime(time)}
    </div>
  );
}
```

</details>

### 演習3: 検索フィルター

商品リストを検索できるコンポーネントを作成してください：
- 入力に応じて商品をフィルタリング
- 入力欄に自動フォーカス

```jsx
const products = [
  { id: 1, name: "Apple" },
  { id: 2, name: "Banana" },
  { id: 3, name: "Cherry" },
  { id: 4, name: "Date" },
  { id: 5, name: "Elderberry" }
];
```

<details>
<summary>解答例</summary>

```jsx
function ProductSearch() {
  const [query, setQuery] = useState('');
  const inputRef = useRef(null);

  const products = [
    { id: 1, name: "Apple" },
    { id: 2, name: "Banana" },
    { id: 3, name: "Cherry" },
    { id: 4, name: "Date" },
    { id: 5, name: "Elderberry" }
  ];

  useEffect(() => {
    inputRef.current.focus();
  }, []);

  const filteredProducts = products.filter(product =>
    product.name.toLowerCase().includes(query.toLowerCase())
  );

  return (
    <div style={{ padding: '20px' }}>
      <input
        ref={inputRef}
        type="text"
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        placeholder="検索..."
        style={{ padding: '8px', marginBottom: '10px' }}
      />
      <ul>
        {filteredProducts.map(product => (
          <li key={product.id}>{product.name}</li>
        ))}
      </ul>
      <p>{filteredProducts.length}件見つかりました</p>
    </div>
  );
}
```

</details>

## まとめ

| Hook | 用途 | 主な使い所 |
|------|------|-----------|
| useState | 状態管理 | ボタンクリック、フォーム入力 |
| useEffect | 副作用処理 | API呼び出し、タイマー、イベント登録 |
| useRef | DOM参照・値保持 | フォーカス操作、タイマーID保持 |

### ベストプラクティス

1. **Hooksはトップレベルで呼ぶ**（条件文やループの中ではNG）
2. **useEffectの依存配列を正しく設定**
3. **クリーンアップ関数を忘れない**（タイマー、イベントリスナー）
4. **オブジェクト・配列は新しいものを作成して更新**
5. **複雑なロジックはカスタムフックにまとめる**

## 次のステップ

次のチュートリアルでは、イベント処理とフォームについて詳しく学びます：
- [Reactイベント処理とフォームチュートリアル](04_react_events_forms.md)

## 参考リソース

- [React公式: useState](https://ja.react.dev/reference/react/useState)
- [React公式: useEffect](https://ja.react.dev/reference/react/useEffect)
- [React公式: useRef](https://ja.react.dev/reference/react/useRef)
- [React Hooks FAQ](https://ja.react.dev/learn/synchronizing-with-effects)
