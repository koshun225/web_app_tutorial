# Reactイベント処理とフォームチュートリアル

## 学習目標

- Reactでのイベント処理の基本を理解する
- 制御コンポーネントでフォームを扱える
- フォームバリデーションを実装できる
- fetch/axiosを使ってAPIからデータを取得できる

## 前提知識

- [React Hooks（useState, useEffect）チュートリアル](03_react_hooks.md)を完了していること
- [非同期処理とPromiseチュートリアル](../04_javascript/03_async_promise.md)を完了していること

## 1. イベント処理の基本

### ReactのイベントとHTMLの違い

```jsx
// HTMLの書き方
<button onclick="handleClick()">クリック</button>

// Reactの書き方
<button onClick={handleClick}>クリック</button>
```

| 違い | HTML | React |
|------|------|-------|
| 属性名 | onclick | onClick（キャメルケース） |
| 値 | 文字列 | 関数の参照 |
| 実行 | "handleClick()" | {handleClick}（括弧なし） |

### イベントハンドラーの定義

```jsx
function ClickExample() {
  // 方法1: 関数を定義
  const handleClick = () => {
    console.log("クリックされました");
  };

  // 方法2: インラインで記述
  return (
    <div>
      <button onClick={handleClick}>方法1</button>
      <button onClick={() => console.log("インライン")}>方法2</button>
    </div>
  );
}
```

### イベントオブジェクト

```jsx
function EventExample() {
  const handleClick = (event) => {
    console.log("イベントタイプ:", event.type);  // "click"
    console.log("ターゲット:", event.target);    // <button>要素
    console.log("現在のターゲット:", event.currentTarget);
  };

  return <button onClick={handleClick}>クリック</button>;
}
```

### よく使うイベント

```jsx
function EventHandlers() {
  return (
    <div>
      {/* クリック */}
      <button onClick={() => console.log("クリック")}>
        クリック
      </button>

      {/* ダブルクリック */}
      <button onDoubleClick={() => console.log("ダブルクリック")}>
        ダブルクリック
      </button>

      {/* マウスイベント */}
      <div
        onMouseEnter={() => console.log("マウスが入った")}
        onMouseLeave={() => console.log("マウスが出た")}
      >
        マウスオーバー
      </div>

      {/* キーボードイベント */}
      <input
        onKeyDown={(e) => console.log("キーダウン:", e.key)}
        onKeyUp={(e) => console.log("キーアップ:", e.key)}
      />

      {/* フォーカスイベント */}
      <input
        onFocus={() => console.log("フォーカス取得")}
        onBlur={() => console.log("フォーカス喪失")}
      />
    </div>
  );
}
```

### イベントハンドラーに引数を渡す

```jsx
function ArgumentExample() {
  const handleItemClick = (id, name) => {
    console.log(`ID: ${id}, 名前: ${name}`);
  };

  const items = [
    { id: 1, name: "Apple" },
    { id: 2, name: "Banana" }
  ];

  return (
    <ul>
      {items.map(item => (
        <li key={item.id}>
          {/* アロー関数で引数を渡す */}
          <button onClick={() => handleItemClick(item.id, item.name)}>
            {item.name}
          </button>
        </li>
      ))}
    </ul>
  );
}
```

### デフォルト動作の防止

```jsx
function FormExample() {
  const handleSubmit = (event) => {
    event.preventDefault();  // フォーム送信によるページ遷移を防止
    console.log("フォーム送信処理");
  };

  const handleLinkClick = (event) => {
    event.preventDefault();  // リンク遷移を防止
    console.log("リンククリック処理");
  };

  return (
    <div>
      <form onSubmit={handleSubmit}>
        <button type="submit">送信</button>
      </form>
      <a href="https://example.com" onClick={handleLinkClick}>
        リンク（遷移しない）
      </a>
    </div>
  );
}
```

## 2. 制御コンポーネント

### 制御コンポーネントとは

制御コンポーネントとは、フォームの値をReactの状態（state）で管理するコンポーネントです。

```jsx
function ControlledInput() {
  const [value, setValue] = useState("");

  return (
    <input
      type="text"
      value={value}                         // Reactの状態を値として使用
      onChange={(e) => setValue(e.target.value)}  // 変更を状態に反映
    />
  );
}
```

### 非制御コンポーネントとの比較

```jsx
// 制御コンポーネント: Reactが値を管理
function Controlled() {
  const [value, setValue] = useState("");
  return (
    <input
      value={value}
      onChange={(e) => setValue(e.target.value)}
    />
  );
}

// 非制御コンポーネント: DOMが値を管理
function Uncontrolled() {
  const inputRef = useRef();
  const handleSubmit = () => {
    console.log(inputRef.current.value);  // 送信時にDOMから値を取得
  };
  return (
    <div>
      <input ref={inputRef} />
      <button onClick={handleSubmit}>送信</button>
    </div>
  );
}
```

**推奨:** 基本的には制御コンポーネントを使いましょう。

## 3. 各種フォーム要素

### テキスト入力

```jsx
function TextInputs() {
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");

  return (
    <div>
      <input
        type="text"
        value={name}
        onChange={(e) => setName(e.target.value)}
        placeholder="名前"
      />
      <input
        type="email"
        value={email}
        onChange={(e) => setEmail(e.target.value)}
        placeholder="メールアドレス"
      />
    </div>
  );
}
```

### テキストエリア

```jsx
function TextAreaExample() {
  const [message, setMessage] = useState("");

  return (
    <div>
      <textarea
        value={message}
        onChange={(e) => setMessage(e.target.value)}
        placeholder="メッセージを入力"
        rows={5}
      />
      <p>文字数: {message.length}</p>
    </div>
  );
}
```

### セレクトボックス

```jsx
function SelectExample() {
  const [country, setCountry] = useState("japan");

  return (
    <div>
      <select value={country} onChange={(e) => setCountry(e.target.value)}>
        <option value="">選択してください</option>
        <option value="japan">日本</option>
        <option value="usa">アメリカ</option>
        <option value="uk">イギリス</option>
      </select>
      <p>選択された国: {country}</p>
    </div>
  );
}
```

### チェックボックス

```jsx
function CheckboxExample() {
  const [isAgreed, setIsAgreed] = useState(false);

  return (
    <div>
      <label>
        <input
          type="checkbox"
          checked={isAgreed}
          onChange={(e) => setIsAgreed(e.target.checked)}
        />
        利用規約に同意する
      </label>
      <p>{isAgreed ? "同意しました" : "同意してください"}</p>
    </div>
  );
}
```

### 複数のチェックボックス

```jsx
function MultiCheckbox() {
  const [selectedItems, setSelectedItems] = useState([]);

  const items = ["Apple", "Banana", "Cherry"];

  const handleChange = (item) => {
    if (selectedItems.includes(item)) {
      // すでに選択されていたら削除
      setSelectedItems(selectedItems.filter(i => i !== item));
    } else {
      // 選択されていなければ追加
      setSelectedItems([...selectedItems, item]);
    }
  };

  return (
    <div>
      {items.map(item => (
        <label key={item} style={{ display: "block" }}>
          <input
            type="checkbox"
            checked={selectedItems.includes(item)}
            onChange={() => handleChange(item)}
          />
          {item}
        </label>
      ))}
      <p>選択: {selectedItems.join(", ") || "なし"}</p>
    </div>
  );
}
```

### ラジオボタン

```jsx
function RadioExample() {
  const [gender, setGender] = useState("");

  return (
    <div>
      <label>
        <input
          type="radio"
          name="gender"
          value="male"
          checked={gender === "male"}
          onChange={(e) => setGender(e.target.value)}
        />
        男性
      </label>
      <label>
        <input
          type="radio"
          name="gender"
          value="female"
          checked={gender === "female"}
          onChange={(e) => setGender(e.target.value)}
        />
        女性
      </label>
      <label>
        <input
          type="radio"
          name="gender"
          value="other"
          checked={gender === "other"}
          onChange={(e) => setGender(e.target.value)}
        />
        その他
      </label>
      <p>選択: {gender || "未選択"}</p>
    </div>
  );
}
```

## 4. フォームの送信

### 基本的なフォーム

```jsx
function SimpleForm() {
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");

  const handleSubmit = (event) => {
    event.preventDefault();  // ページ遷移を防止

    // 送信処理
    console.log("送信データ:", { name, email });

    // フォームをリセット
    setName("");
    setEmail("");
  };

  return (
    <form onSubmit={handleSubmit}>
      <div>
        <label>名前:</label>
        <input
          type="text"
          value={name}
          onChange={(e) => setName(e.target.value)}
        />
      </div>
      <div>
        <label>メール:</label>
        <input
          type="email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
        />
      </div>
      <button type="submit">送信</button>
    </form>
  );
}
```

### 複数の入力をオブジェクトで管理

```jsx
function ObjectForm() {
  const [formData, setFormData] = useState({
    name: "",
    email: "",
    message: ""
  });

  const handleChange = (event) => {
    const { name, value } = event.target;
    setFormData({
      ...formData,
      [name]: value  // 動的にプロパティを更新
    });
  };

  const handleSubmit = (event) => {
    event.preventDefault();
    console.log("送信データ:", formData);
  };

  return (
    <form onSubmit={handleSubmit}>
      <input
        name="name"       // nameを指定
        value={formData.name}
        onChange={handleChange}
        placeholder="名前"
      />
      <input
        name="email"
        value={formData.email}
        onChange={handleChange}
        placeholder="メール"
      />
      <textarea
        name="message"
        value={formData.message}
        onChange={handleChange}
        placeholder="メッセージ"
      />
      <button type="submit">送信</button>
    </form>
  );
}
```

## 5. フォームバリデーション

### 基本的なバリデーション

```jsx
function ValidationForm() {
  const [email, setEmail] = useState("");
  const [error, setError] = useState("");

  const validateEmail = (value) => {
    if (!value) {
      return "メールアドレスを入力してください";
    }
    if (!value.includes("@")) {
      return "正しいメールアドレス形式で入力してください";
    }
    return "";  // エラーなし
  };

  const handleChange = (e) => {
    const value = e.target.value;
    setEmail(value);
    setError(validateEmail(value));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    const validationError = validateEmail(email);
    if (validationError) {
      setError(validationError);
      return;
    }
    console.log("送信:", email);
  };

  return (
    <form onSubmit={handleSubmit}>
      <input
        type="email"
        value={email}
        onChange={handleChange}
        placeholder="メールアドレス"
        style={{ borderColor: error ? "red" : "#ccc" }}
      />
      {error && <p style={{ color: "red" }}>{error}</p>}
      <button type="submit" disabled={!!error}>送信</button>
    </form>
  );
}
```

### 複数フィールドのバリデーション

```jsx
function RegistrationForm() {
  const [formData, setFormData] = useState({
    username: "",
    email: "",
    password: "",
    confirmPassword: ""
  });
  const [errors, setErrors] = useState({});
  const [isSubmitting, setIsSubmitting] = useState(false);

  const validate = (data) => {
    const newErrors = {};

    // ユーザー名
    if (!data.username) {
      newErrors.username = "ユーザー名は必須です";
    } else if (data.username.length < 3) {
      newErrors.username = "ユーザー名は3文字以上で入力してください";
    }

    // メール
    if (!data.email) {
      newErrors.email = "メールアドレスは必須です";
    } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(data.email)) {
      newErrors.email = "正しいメールアドレス形式で入力してください";
    }

    // パスワード
    if (!data.password) {
      newErrors.password = "パスワードは必須です";
    } else if (data.password.length < 8) {
      newErrors.password = "パスワードは8文字以上で入力してください";
    }

    // パスワード確認
    if (data.password !== data.confirmPassword) {
      newErrors.confirmPassword = "パスワードが一致しません";
    }

    return newErrors;
  };

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData({ ...formData, [name]: value });
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    const validationErrors = validate(formData);
    setErrors(validationErrors);

    if (Object.keys(validationErrors).length === 0) {
      setIsSubmitting(true);
      console.log("送信:", formData);
      // API呼び出しなど
    }
  };

  return (
    <form onSubmit={handleSubmit} style={{ maxWidth: "400px" }}>
      <div style={{ marginBottom: "15px" }}>
        <label>ユーザー名</label>
        <input
          name="username"
          value={formData.username}
          onChange={handleChange}
          style={{ width: "100%", padding: "8px" }}
        />
        {errors.username && <p style={{ color: "red", margin: "5px 0" }}>{errors.username}</p>}
      </div>

      <div style={{ marginBottom: "15px" }}>
        <label>メールアドレス</label>
        <input
          name="email"
          type="email"
          value={formData.email}
          onChange={handleChange}
          style={{ width: "100%", padding: "8px" }}
        />
        {errors.email && <p style={{ color: "red", margin: "5px 0" }}>{errors.email}</p>}
      </div>

      <div style={{ marginBottom: "15px" }}>
        <label>パスワード</label>
        <input
          name="password"
          type="password"
          value={formData.password}
          onChange={handleChange}
          style={{ width: "100%", padding: "8px" }}
        />
        {errors.password && <p style={{ color: "red", margin: "5px 0" }}>{errors.password}</p>}
      </div>

      <div style={{ marginBottom: "15px" }}>
        <label>パスワード（確認）</label>
        <input
          name="confirmPassword"
          type="password"
          value={formData.confirmPassword}
          onChange={handleChange}
          style={{ width: "100%", padding: "8px" }}
        />
        {errors.confirmPassword && <p style={{ color: "red", margin: "5px 0" }}>{errors.confirmPassword}</p>}
      </div>

      <button type="submit" disabled={isSubmitting} style={{ padding: "10px 20px" }}>
        {isSubmitting ? "送信中..." : "登録"}
      </button>
    </form>
  );
}
```

## 6. API データ取得

### fetch API を使った基本的なデータ取得

```jsx
function UserList() {
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchUsers = async () => {
      try {
        const response = await fetch('https://jsonplaceholder.typicode.com/users');
        if (!response.ok) {
          throw new Error('データの取得に失敗しました');
        }
        const data = await response.json();
        setUsers(data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchUsers();
  }, []);

  if (loading) return <p>読み込み中...</p>;
  if (error) return <p>エラー: {error}</p>;

  return (
    <ul>
      {users.map(user => (
        <li key={user.id}>
          <strong>{user.name}</strong> - {user.email}
        </li>
      ))}
    </ul>
  );
}
```

### POST リクエスト（データ送信）

```jsx
function CreatePost() {
  const [title, setTitle] = useState("");
  const [body, setBody] = useState("");
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [result, setResult] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setIsSubmitting(true);

    try {
      const response = await fetch('https://jsonplaceholder.typicode.com/posts', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          title: title,
          body: body,
          userId: 1
        }),
      });

      if (!response.ok) {
        throw new Error('送信に失敗しました');
      }

      const data = await response.json();
      setResult(data);
      setTitle("");
      setBody("");
    } catch (error) {
      console.error("エラー:", error);
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          placeholder="タイトル"
          style={{ width: "100%", padding: "8px", marginBottom: "10px" }}
        />
        <textarea
          value={body}
          onChange={(e) => setBody(e.target.value)}
          placeholder="本文"
          rows={5}
          style={{ width: "100%", padding: "8px", marginBottom: "10px" }}
        />
        <button type="submit" disabled={isSubmitting}>
          {isSubmitting ? "送信中..." : "投稿"}
        </button>
      </form>

      {result && (
        <div style={{ marginTop: "20px", padding: "10px", backgroundColor: "#e8f5e9" }}>
          <h3>投稿成功！</h3>
          <p>ID: {result.id}</p>
          <p>タイトル: {result.title}</p>
        </div>
      )}
    </div>
  );
}
```

### 検索機能（API連携）

```jsx
function SearchUsers() {
  const [query, setQuery] = useState("");
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(false);

  // 検索実行（デバウンス処理付き）
  useEffect(() => {
    if (!query.trim()) {
      setUsers([]);
      return;
    }

    const timeoutId = setTimeout(async () => {
      setLoading(true);
      try {
        const response = await fetch(`https://jsonplaceholder.typicode.com/users`);
        const data = await response.json();
        // クライアントサイドでフィルタリング
        const filtered = data.filter(user =>
          user.name.toLowerCase().includes(query.toLowerCase())
        );
        setUsers(filtered);
      } catch (error) {
        console.error(error);
      } finally {
        setLoading(false);
      }
    }, 300);  // 300ms後に実行（デバウンス）

    return () => clearTimeout(timeoutId);
  }, [query]);

  return (
    <div>
      <input
        type="text"
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        placeholder="ユーザー名で検索..."
        style={{ width: "100%", padding: "10px", fontSize: "16px" }}
      />

      {loading && <p>検索中...</p>}

      <ul>
        {users.map(user => (
          <li key={user.id}>{user.name} - {user.email}</li>
        ))}
      </ul>

      {!loading && query && users.length === 0 && (
        <p>「{query}」に一致するユーザーが見つかりませんでした</p>
      )}
    </div>
  );
}
```

## 7. axios を使ったデータ取得

### axios のインストール

```bash
npm install axios
```

### axios の基本的な使い方

```jsx
import axios from 'axios';

function AxiosExample() {
  const [posts, setPosts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchPosts = async () => {
      try {
        // GET リクエスト
        const response = await axios.get('https://jsonplaceholder.typicode.com/posts');
        setPosts(response.data);  // axiosは自動でJSONをパース
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchPosts();
  }, []);

  if (loading) return <p>読み込み中...</p>;
  if (error) return <p>エラー: {error}</p>;

  return (
    <ul>
      {posts.slice(0, 5).map(post => (
        <li key={post.id}>{post.title}</li>
      ))}
    </ul>
  );
}
```

### axios でのPOST リクエスト

```jsx
const createPost = async (title, body) => {
  try {
    const response = await axios.post('https://jsonplaceholder.typicode.com/posts', {
      title: title,
      body: body,
      userId: 1
    });
    return response.data;
  } catch (error) {
    throw error;
  }
};
```

### fetch と axios の比較

| 機能 | fetch | axios |
|------|-------|-------|
| インストール | 不要（ブラウザ標準） | 必要（npm install） |
| JSONパース | 手動（.json()） | 自動 |
| エラーハンドリング | response.okを確認 | 自動で例外をthrow |
| リクエストのキャンセル | AbortController | CancelToken |
| タイムアウト | 手動で実装 | 設定で指定可能 |

## 8. 実践例：お問い合わせフォーム

すべての概念を組み合わせた実践的な例：

```jsx
import { useState } from 'react';

function ContactForm() {
  const [formData, setFormData] = useState({
    name: "",
    email: "",
    category: "",
    message: "",
    agree: false
  });
  const [errors, setErrors] = useState({});
  const [status, setStatus] = useState({ type: "", message: "" });
  const [isSubmitting, setIsSubmitting] = useState(false);

  const categories = [
    { value: "general", label: "一般的なお問い合わせ" },
    { value: "support", label: "サポート" },
    { value: "feedback", label: "フィードバック" }
  ];

  const validate = () => {
    const newErrors = {};
    if (!formData.name.trim()) newErrors.name = "名前を入力してください";
    if (!formData.email.trim()) {
      newErrors.email = "メールアドレスを入力してください";
    } else if (!/\S+@\S+\.\S+/.test(formData.email)) {
      newErrors.email = "正しいメールアドレスを入力してください";
    }
    if (!formData.category) newErrors.category = "カテゴリを選択してください";
    if (!formData.message.trim()) {
      newErrors.message = "メッセージを入力してください";
    } else if (formData.message.length < 10) {
      newErrors.message = "メッセージは10文字以上で入力してください";
    }
    if (!formData.agree) newErrors.agree = "同意が必要です";
    return newErrors;
  };

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData({
      ...formData,
      [name]: type === "checkbox" ? checked : value
    });
    // 入力時にエラーをクリア
    if (errors[name]) {
      setErrors({ ...errors, [name]: "" });
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const validationErrors = validate();
    setErrors(validationErrors);

    if (Object.keys(validationErrors).length > 0) {
      return;
    }

    setIsSubmitting(true);
    setStatus({ type: "", message: "" });

    try {
      // API呼び出しをシミュレート
      await new Promise(resolve => setTimeout(resolve, 1500));

      // 実際のAPIコール例
      // await axios.post('/api/contact', formData);

      setStatus({
        type: "success",
        message: "お問い合わせを受け付けました。ありがとうございます！"
      });
      setFormData({
        name: "",
        email: "",
        category: "",
        message: "",
        agree: false
      });
    } catch (error) {
      setStatus({
        type: "error",
        message: "送信に失敗しました。もう一度お試しください。"
      });
    } finally {
      setIsSubmitting(false);
    }
  };

  const inputStyle = {
    width: "100%",
    padding: "10px",
    fontSize: "16px",
    border: "1px solid #ccc",
    borderRadius: "4px"
  };

  const errorStyle = {
    color: "red",
    fontSize: "14px",
    marginTop: "5px"
  };

  return (
    <div style={{ maxWidth: "500px", margin: "0 auto", padding: "20px" }}>
      <h2>お問い合わせ</h2>

      {status.message && (
        <div style={{
          padding: "15px",
          marginBottom: "20px",
          borderRadius: "4px",
          backgroundColor: status.type === "success" ? "#d4edda" : "#f8d7da",
          color: status.type === "success" ? "#155724" : "#721c24"
        }}>
          {status.message}
        </div>
      )}

      <form onSubmit={handleSubmit}>
        <div style={{ marginBottom: "20px" }}>
          <label style={{ display: "block", marginBottom: "5px" }}>名前 *</label>
          <input
            type="text"
            name="name"
            value={formData.name}
            onChange={handleChange}
            style={{
              ...inputStyle,
              borderColor: errors.name ? "red" : "#ccc"
            }}
          />
          {errors.name && <p style={errorStyle}>{errors.name}</p>}
        </div>

        <div style={{ marginBottom: "20px" }}>
          <label style={{ display: "block", marginBottom: "5px" }}>メールアドレス *</label>
          <input
            type="email"
            name="email"
            value={formData.email}
            onChange={handleChange}
            style={{
              ...inputStyle,
              borderColor: errors.email ? "red" : "#ccc"
            }}
          />
          {errors.email && <p style={errorStyle}>{errors.email}</p>}
        </div>

        <div style={{ marginBottom: "20px" }}>
          <label style={{ display: "block", marginBottom: "5px" }}>カテゴリ *</label>
          <select
            name="category"
            value={formData.category}
            onChange={handleChange}
            style={{
              ...inputStyle,
              borderColor: errors.category ? "red" : "#ccc"
            }}
          >
            <option value="">選択してください</option>
            {categories.map(cat => (
              <option key={cat.value} value={cat.value}>{cat.label}</option>
            ))}
          </select>
          {errors.category && <p style={errorStyle}>{errors.category}</p>}
        </div>

        <div style={{ marginBottom: "20px" }}>
          <label style={{ display: "block", marginBottom: "5px" }}>メッセージ *</label>
          <textarea
            name="message"
            value={formData.message}
            onChange={handleChange}
            rows={5}
            style={{
              ...inputStyle,
              borderColor: errors.message ? "red" : "#ccc",
              resize: "vertical"
            }}
          />
          {errors.message && <p style={errorStyle}>{errors.message}</p>}
          <p style={{ fontSize: "12px", color: "#666" }}>
            {formData.message.length}/500文字
          </p>
        </div>

        <div style={{ marginBottom: "20px" }}>
          <label style={{ display: "flex", alignItems: "center" }}>
            <input
              type="checkbox"
              name="agree"
              checked={formData.agree}
              onChange={handleChange}
              style={{ marginRight: "10px" }}
            />
            プライバシーポリシーに同意する *
          </label>
          {errors.agree && <p style={errorStyle}>{errors.agree}</p>}
        </div>

        <button
          type="submit"
          disabled={isSubmitting}
          style={{
            width: "100%",
            padding: "15px",
            fontSize: "16px",
            backgroundColor: isSubmitting ? "#ccc" : "#007bff",
            color: "white",
            border: "none",
            borderRadius: "4px",
            cursor: isSubmitting ? "not-allowed" : "pointer"
          }}
        >
          {isSubmitting ? "送信中..." : "送信する"}
        </button>
      </form>
    </div>
  );
}

export default ContactForm;
```

## 9. 実践演習

### 演習1: ログインフォーム

以下の機能を持つログインフォームを作成してください：
- メールアドレスとパスワードの入力
- バリデーション（必須チェック、メール形式）
- 送信ボタン

<details>
<summary>解答例</summary>

```jsx
function LoginForm() {
  const [formData, setFormData] = useState({ email: "", password: "" });
  const [errors, setErrors] = useState({});

  const validate = () => {
    const newErrors = {};
    if (!formData.email) newErrors.email = "メールアドレスを入力してください";
    else if (!/\S+@\S+\.\S+/.test(formData.email)) newErrors.email = "正しい形式で入力してください";
    if (!formData.password) newErrors.password = "パスワードを入力してください";
    return newErrors;
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    const validationErrors = validate();
    setErrors(validationErrors);
    if (Object.keys(validationErrors).length === 0) {
      console.log("ログイン:", formData);
    }
  };

  return (
    <form onSubmit={handleSubmit} style={{ maxWidth: "300px" }}>
      <div style={{ marginBottom: "15px" }}>
        <input
          type="email"
          placeholder="メールアドレス"
          value={formData.email}
          onChange={(e) => setFormData({ ...formData, email: e.target.value })}
          style={{ width: "100%", padding: "10px" }}
        />
        {errors.email && <p style={{ color: "red" }}>{errors.email}</p>}
      </div>
      <div style={{ marginBottom: "15px" }}>
        <input
          type="password"
          placeholder="パスワード"
          value={formData.password}
          onChange={(e) => setFormData({ ...formData, password: e.target.value })}
          style={{ width: "100%", padding: "10px" }}
        />
        {errors.password && <p style={{ color: "red" }}>{errors.password}</p>}
      </div>
      <button type="submit" style={{ width: "100%", padding: "10px" }}>ログイン</button>
    </form>
  );
}
```

</details>

### 演習2: ユーザー詳細表示

JSONPlaceholderのAPIから特定のユーザー情報を取得して表示するコンポーネントを作成してください：
- ユーザーIDを入力できる
- 入力されたIDのユーザー情報を取得して表示

<details>
<summary>解答例</summary>

```jsx
function UserDetail() {
  const [userId, setUserId] = useState("");
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const fetchUser = async () => {
    if (!userId) return;
    setLoading(true);
    setError(null);
    try {
      const response = await fetch(`https://jsonplaceholder.typicode.com/users/${userId}`);
      if (!response.ok) throw new Error("ユーザーが見つかりません");
      const data = await response.json();
      setUser(data);
    } catch (err) {
      setError(err.message);
      setUser(null);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <div style={{ marginBottom: "20px" }}>
        <input
          type="number"
          value={userId}
          onChange={(e) => setUserId(e.target.value)}
          placeholder="ユーザーID (1-10)"
          style={{ padding: "8px", marginRight: "10px" }}
        />
        <button onClick={fetchUser}>取得</button>
      </div>

      {loading && <p>読み込み中...</p>}
      {error && <p style={{ color: "red" }}>{error}</p>}
      {user && (
        <div style={{ border: "1px solid #ddd", padding: "15px" }}>
          <h3>{user.name}</h3>
          <p>Email: {user.email}</p>
          <p>Phone: {user.phone}</p>
          <p>Website: {user.website}</p>
        </div>
      )}
    </div>
  );
}
```

</details>

## まとめ

| 概念 | 説明 |
|------|------|
| イベント処理 | onClick, onChangeなどでユーザー操作を処理 |
| 制御コンポーネント | フォームの値をReactの状態で管理 |
| フォームバリデーション | 入力値の検証とエラー表示 |
| APIデータ取得 | fetch/axiosでサーバーと通信 |

### ベストプラクティス

1. **制御コンポーネントを使う**（値をstateで管理）
2. **event.preventDefault()でデフォルト動作を防止**
3. **バリデーションは送信前と入力時の両方で行う**
4. **ローディング状態とエラー状態を管理する**
5. **非同期処理はtry-catchでエラーハンドリング**

## 次のステップ

Reactの基礎を習得したら、Next.jsでより本格的なアプリケーション開発を学びましょう：
- [Next.js入門チュートリアル](../07_nextjs/01_nextjs_setup.md)

## 参考リソース

- [React公式: イベント](https://ja.react.dev/learn/responding-to-events)
- [React公式: フォーム](https://ja.react.dev/reference/react-dom/components/input)
- [MDN: Fetch API](https://developer.mozilla.org/ja/docs/Web/API/Fetch_API)
- [axios GitHub](https://github.com/axios/axios)
