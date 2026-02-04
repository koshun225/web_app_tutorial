# よくあるエラーとトラブルシューティングガイド

## はじめに

プログラミング学習では、エラーに遭遇することは避けられません。しかし、エラーは「何かがおかしい」ことを教えてくれる大切なメッセージです。このガイドでは、各技術スタックでよく遭遇するエラーと、その解決方法を紹介します。

## 学習目標

このチュートリアルを完了すると、以下のことができるようになります：

- エラーメッセージを正しく読み、問題の原因を特定できる
- 各技術スタックでよくあるエラーに対処できる
- ブラウザ開発者ツールを使ってデバッグできる
- 効果的なトラブルシューティングの手順を身につける

---

## 1. エラーを読み解く基本

### エラーメッセージの構造

エラーメッセージには通常、以下の情報が含まれています：

```
エラーの種類: エラーの詳細メッセージ
    at 関数名 (ファイル名:行番号:列番号)
    at 呼び出し元の関数 (ファイル名:行番号:列番号)
    ...
```

### デバッグの基本ステップ

1. **エラーメッセージを読む** - 何が起きたのかを理解する
2. **スタックトレースを確認** - どこで起きたのかを特定する
3. **コードを確認** - 該当箇所のコードを見直す
4. **仮説を立てる** - 原因を推測する
5. **検証する** - console.logやデバッガーで確認する
6. **修正する** - 問題を解決する
7. **テストする** - 修正が正しく動作するか確認する

---

## 2. Python/バックエンドでよくあるエラー

### ModuleNotFoundError

```python
ModuleNotFoundError: No module named 'fastapi'
```

**原因**: 必要なパッケージがインストールされていない

**解決方法**:

```bash
# FastAPIの場合
pip install fastapi

# uvicornも必要な場合
pip install "fastapi[standard]"

# パッケージ一覧を確認
pip list
```

**確認ポイント**:
- 仮想環境が有効化されているか確認
- `pip list`でパッケージがインストールされているか確認
- Dockerを使っている場合、コンテナ内でインストールされているか確認

---

### ImportError

```python
ImportError: cannot import name 'xyz' from 'module_name'
```

**原因**:
- モジュールに指定した名前が存在しない
- 循環インポートが発生している

**解決方法**:

```python
# 正しいインポート名を確認
from fastapi import FastAPI  # 正しい
from fastapi import FASTAPI  # 間違い（大文字小文字に注意）

# 循環インポートの場合は、インポートの位置を変更
# または、関数内でインポートする
def my_function():
    from other_module import something
    return something()
```

---

### SyntaxError

```python
SyntaxError: invalid syntax
```

**よくある原因と解決方法**:

```python
# 1. コロンの忘れ
# 間違い
if x == 1
    print("one")

# 正しい
if x == 1:
    print("one")

# 2. インデントの問題
# 間違い
def my_function():
print("hello")  # インデントがない

# 正しい
def my_function():
    print("hello")

# 3. 括弧の閉じ忘れ
# 間違い
print("Hello"

# 正しい
print("Hello")
```

---

### TypeError

```python
TypeError: 'NoneType' object is not subscriptable
```

**原因**: Noneに対してインデックスアクセスしようとしている

**解決方法**:

```python
# 問題のあるコード
data = get_data()  # これがNoneを返している
value = data["key"]  # エラー！

# 修正版
data = get_data()
if data is not None:
    value = data["key"]
else:
    # エラーハンドリング
    value = "default"
```

---

### FastAPI 422 Unprocessable Entity

```json
{
  "detail": [
    {
      "loc": ["body", "name"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

**原因**: リクエストボディのバリデーションに失敗

**解決方法**:

```python
# Pydanticモデルを確認
from pydantic import BaseModel

class Item(BaseModel):
    name: str  # 必須フィールド
    price: float  # 必須フィールド
    description: str | None = None  # オプショナル

# リクエスト時は必須フィールドを含める
# 正しいリクエストボディ
{
    "name": "Item Name",
    "price": 100.0
}
```

---

### Django OperationalError

```python
django.db.utils.OperationalError: no such table: app_model
```

**原因**: マイグレーションが実行されていない

**解決方法**:

```bash
# マイグレーションファイルを作成
python manage.py makemigrations

# マイグレーションを実行
python manage.py migrate

# マイグレーション状態を確認
python manage.py showmigrations
```

---

## 3. JavaScript/フロントエンドでよくあるエラー

### ReferenceError

```javascript
ReferenceError: myVariable is not defined
```

**原因**: 変数が定義される前に使用しようとしている

**解決方法**:

```javascript
// 間違い
console.log(myVariable);  // エラー！
let myVariable = "hello";

// 正しい
let myVariable = "hello";
console.log(myVariable);

// スコープの問題
function outer() {
    let innerVar = "inner";
}
console.log(innerVar);  // エラー！関数の外からはアクセスできない
```

---

### TypeError: Cannot read properties of undefined

```javascript
TypeError: Cannot read properties of undefined (reading 'name')
```

**原因**: undefinedまたはnullのプロパティにアクセスしようとしている

**解決方法**:

```javascript
// 問題のあるコード
const user = undefined;
console.log(user.name);  // エラー！

// 修正版1: Optional chaining
console.log(user?.name);  // undefinedが返される（エラーにならない）

// 修正版2: 条件チェック
if (user && user.name) {
    console.log(user.name);
}

// 修正版3: デフォルト値
const name = user?.name ?? "Unknown";
```

---

### SyntaxError: Unexpected token

```javascript
SyntaxError: Unexpected token '<'
```

**よくある原因**:

1. **HTMLファイルを直接開いている** - ローカルファイルでJSモジュールを使用
2. **JSONパースエラー** - JSONとして解析しようとしているがHTMLが返ってきている
3. **構文エラー** - JSの文法が間違っている

**解決方法**:

```javascript
// JSON.parseでHTMLが返ってきた場合
async function fetchData() {
    const response = await fetch('/api/data');

    // レスポンスを確認
    if (!response.ok) {
        console.error('Error:', response.status);
        return;
    }

    // Content-Typeを確認
    const contentType = response.headers.get('Content-Type');
    if (!contentType?.includes('application/json')) {
        console.error('Expected JSON but got:', contentType);
        return;
    }

    const data = await response.json();
    return data;
}
```

---

### Uncaught (in promise) TypeError

```javascript
Uncaught (in promise) TypeError: Failed to fetch
```

**原因**:
- サーバーが起動していない
- URLが間違っている
- CORSエラー

**解決方法**:

```javascript
// エラーハンドリングを追加
async function fetchData() {
    try {
        const response = await fetch('http://localhost:8000/api/data');
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return await response.json();
    } catch (error) {
        console.error('Fetch error:', error);
        // ユーザーにエラーを表示するなどの処理
    }
}
```

---

## 4. React特有のエラー

### Invalid Hook Call

```
Error: Invalid hook call. Hooks can only be called inside of the body of a function component.
```

**原因**:
- クラスコンポーネント内でHooksを使用
- 条件分岐やループ内でHooksを呼び出している
- 通常の関数内でHooksを使用

**解決方法**:

```jsx
// 間違い - 条件分岐内
function MyComponent({ condition }) {
    if (condition) {
        const [value, setValue] = useState(0);  // エラー！
    }
    return <div />;
}

// 正しい - コンポーネントのトップレベル
function MyComponent({ condition }) {
    const [value, setValue] = useState(0);  // OK

    if (condition) {
        // valueを使う処理
    }
    return <div>{value}</div>;
}
```

---

### React does not recognize the prop

```
Warning: React does not recognize the `myCustomProp` prop on a DOM element.
```

**原因**: カスタムpropsをDOM要素に渡している

**解決方法**:

```jsx
// 間違い
function Button({ myCustomProp, ...props }) {
    // myCustomPropもspreadでdivに渡される
    return <div {...{ myCustomProp, ...props }}>Button</div>;
}

// 正しい
function Button({ myCustomProp, ...props }) {
    // myCustomPropは分離して、restだけをDOMに渡す
    return <div {...props}>Button</div>;
}
```

---

### Too many re-renders

```
Error: Too many re-renders. React limits the number of renders to prevent an infinite loop.
```

**原因**: レンダリング中に状態を更新している

**解決方法**:

```jsx
// 間違い
function Counter() {
    const [count, setCount] = useState(0);
    setCount(count + 1);  // レンダリング中に直接呼び出し！
    return <div>{count}</div>;
}

// 正しい - イベントハンドラー内で呼び出す
function Counter() {
    const [count, setCount] = useState(0);

    const increment = () => {
        setCount(count + 1);
    };

    return (
        <div>
            <p>{count}</p>
            <button onClick={increment}>+1</button>
        </div>
    );
}

// 正しい - useEffect内で呼び出す
function Counter() {
    const [count, setCount] = useState(0);

    useEffect(() => {
        const timer = setInterval(() => {
            setCount(c => c + 1);
        }, 1000);
        return () => clearInterval(timer);
    }, []);

    return <div>{count}</div>;
}
```

---

### Missing key prop

```
Warning: Each child in a list should have a unique "key" prop.
```

**原因**: リストのレンダリングでkey属性が設定されていない

**解決方法**:

```jsx
// 間違い
function ItemList({ items }) {
    return (
        <ul>
            {items.map(item => (
                <li>{item.name}</li>  // keyがない
            ))}
        </ul>
    );
}

// 正しい
function ItemList({ items }) {
    return (
        <ul>
            {items.map(item => (
                <li key={item.id}>{item.name}</li>  // 一意のkeyを指定
            ))}
        </ul>
    );
}
```

---

## 5. CORSエラー

```
Access to fetch at 'http://localhost:8000/api' from origin 'http://localhost:3000'
has been blocked by CORS policy
```

**原因**: バックエンドがフロントエンドからのリクエストを許可していない

**解決方法**:

### FastAPIの場合

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# CORS設定
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Djangoの場合

```python
# settings.py
INSTALLED_APPS = [
    # ...
    'corsheaders',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',  # 最初に配置
    'django.middleware.common.CommonMiddleware',
    # ...
]

CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:5173",
]
```

---

## 6. ブラウザ開発者ツールの使い方

### 開発者ツールを開く

| OS | ショートカット |
|---|---|
| Windows/Linux | `F12` または `Ctrl + Shift + I` |
| Mac | `Cmd + Option + I` |

### 主要なタブ

#### 1. Console（コンソール）
JavaScript のエラーやログを確認します。

```javascript
// デバッグに便利なconsoleメソッド
console.log("通常のログ", variable);
console.error("エラーログ");
console.warn("警告ログ");
console.table(array);  // 配列をテーブル表示
console.dir(object);   // オブジェクトの構造を表示
console.time("処理名");  // 処理時間計測開始
console.timeEnd("処理名");  // 処理時間計測終了
```

#### 2. Network（ネットワーク）
HTTPリクエスト/レスポンスを確認します。

**確認ポイント**:
- Status: 200, 404, 500などのステータスコード
- Response: APIのレスポンスデータ
- Headers: リクエスト/レスポンスヘッダー
- Timing: リクエストの時間

#### 3. Elements（要素）
DOM構造を確認・編集します。

**確認ポイント**:
- HTML構造
- 適用されているCSS
- イベントリスナー

#### 4. Sources（ソース）
ブレークポイントを設定してデバッグします。

**使い方**:
1. ソースコードを開く
2. 行番号をクリックしてブレークポイントを設定
3. コードを実行するとブレークポイントで停止
4. 変数の値を確認、ステップ実行

---

## 7. Docker関連のエラー

### Port already in use

```
Error: bind: address already in use
```

**原因**: 指定したポートが既に使用されている

**解決方法**:

```bash
# 使用中のポートを確認（macOS/Linux）
lsof -i :8000

# プロセスを終了
kill -9 <PID>

# または、別のポートを使用
docker run -p 8001:8000 myapp
```

---

### Permission denied

```
Error: EACCES: permission denied
```

**原因**: ファイルやディレクトリへのアクセス権限がない

**解決方法**:

```bash
# ボリュームマウントの権限問題
# docker-compose.yml で user を指定
services:
  app:
    user: "${UID}:${GID}"
    volumes:
      - ./:/app

# 実行時に環境変数を設定
UID=$(id -u) GID=$(id -g) docker-compose up
```

---

### Container exited with code 1

**原因**: コンテナ内でエラーが発生

**解決方法**:

```bash
# ログを確認
docker logs <container_name>

# 対話モードで実行して確認
docker run -it <image_name> /bin/bash

# docker-compose の場合
docker-compose logs <service_name>
```

---

## 8. よくあるエラーパターンと心構え

### 1. タイポ（スペルミス）
最も多いエラーの原因です。変数名、関数名、ファイル名を再確認しましょう。

### 2. 大文字/小文字
JavaScript、Python、ファイル名は大文字小文字を区別します。

### 3. パスの問題
相対パスと絶対パスの違い、スラッシュの向きに注意。

### 4. バージョンの不一致
ライブラリのバージョンによってAPIが変わることがあります。公式ドキュメントで確認しましょう。

### 5. キャッシュの問題
「変更したはずなのに反映されない」場合は、ブラウザのキャッシュをクリアするか、ハードリロード（`Ctrl + Shift + R`）を試してください。

---

## まとめ

| エラータイプ | まず確認すること |
|---|---|
| ModuleNotFoundError | パッケージがインストールされているか |
| SyntaxError | コロン、括弧、インデントを確認 |
| TypeError | 変数の型と値を確認 |
| CORS Error | バックエンドのCORS設定 |
| 422 Unprocessable Entity | リクエストボディの形式 |
| Docker Error | ログを確認、ポート/権限を確認 |

## 次のステップ

- [公式ドキュメントと追加リソースリンク集](./02_resources.md)
- [学習ロードマップと進捗確認チェックリスト](./03_roadmap.md)
