# ES6+基本構文チュートリアル

## 学習目標

- `let`/`const`とvarの違いを理解し、適切に使い分けられる
- アロー関数の書き方と使い所を理解する
- 分割代入を使ってコードを簡潔に書ける
- テンプレートリテラルを活用できる

## 前提知識

- プログラミングの基本概念（変数、関数、条件分岐）
- Pythonなどの他言語での経験があると理解しやすい

## 1. let/const vs var

### varの問題点

従来の`var`には以下の問題がありました：

```javascript
// 問題1: 関数スコープのみ（ブロックスコープがない）
if (true) {
    var x = 10;
}
console.log(x);  // 10 (アクセス可能！)

// 問題2: 再宣言が可能
var name = "Alice";
var name = "Bob";  // エラーにならない
console.log(name);  // "Bob"

// 問題3: 巻き上げ（hoisting）
console.log(y);  // undefined（エラーにならない）
var y = 5;
```

### let: 再代入可能な変数

```javascript
let count = 0;
count = 1;  // OK: 再代入可能

if (true) {
    let blockVar = 10;
    console.log(blockVar);  // 10
}
// console.log(blockVar);  // Error: blockVarはブロック外で参照不可
```

**使い所**:
- ループカウンタ
- 値が変わる変数

```javascript
// forループのカウンタ
for (let i = 0; i < 5; i++) {
    console.log(i);
}
// console.log(i);  // Error: iはブロック外で参照不可
```

### const: 再代入不可の定数

```javascript
const API_URL = "https://api.example.com";
// API_URL = "https://other.com";  // Error: 再代入不可

const user = { name: "Alice", age: 25 };
user.age = 26;  // OK: オブジェクトのプロパティは変更可能
// user = { name: "Bob" };  // Error: 変数自体の再代入は不可
```

**使い所**:
- 設定値や定数
- 基本的にすべての変数（デフォルトで`const`を使い、必要な時だけ`let`）

### 使い分けのベストプラクティス

```javascript
// ✅ 推奨: デフォルトはconst
const username = "Alice";
const items = [1, 2, 3];

// ✅ 必要な時だけlet
let counter = 0;
for (let i = 0; i < 5; i++) {
    counter += i;
}

// ❌ varは使わない
var oldStyle = "avoid this";
```

## 2. アロー関数

### 基本構文

```javascript
// 従来の関数宣言
function add(a, b) {
    return a + b;
}

// アロー関数
const add = (a, b) => {
    return a + b;
};

// さらに省略（1行の場合はreturnと{}を省略可能）
const add = (a, b) => a + b;
```

### 引数が1つの場合

```javascript
// 引数が1つの場合、()を省略可能
const square = x => x * x;

// 複数行の場合は{}が必要
const greet = name => {
    const message = `Hello, ${name}!`;
    return message;
};
```

### 引数がない場合

```javascript
// 引数がない場合、空の()が必要
const getRandom = () => Math.random();
```

### オブジェクトを返す場合

```javascript
// ❌ これはエラー（{}が関数本体と解釈される）
// const makePerson = (name, age) => { name: name, age: age };

// ✅ ()で囲む
const makePerson = (name, age) => ({ name: name, age: age });

// さらに省略（プロパティ名と変数名が同じ場合）
const makePerson = (name, age) => ({ name, age });
```

### アロー関数の使い所

#### 配列メソッド（map, filter, reduce）

```javascript
const numbers = [1, 2, 3, 4, 5];

// map: 各要素を変換
const doubled = numbers.map(n => n * 2);
console.log(doubled);  // [2, 4, 6, 8, 10]

// filter: 条件に合う要素のみ抽出
const evens = numbers.filter(n => n % 2 === 0);
console.log(evens);  // [2, 4]

// reduce: 配列を1つの値に集約
const sum = numbers.reduce((acc, n) => acc + n, 0);
console.log(sum);  // 15
```

#### コールバック関数

```javascript
// setTimeout
setTimeout(() => {
    console.log("3秒後に実行");
}, 3000);

// イベントリスナー
button.addEventListener('click', () => {
    console.log("ボタンがクリックされました");
});
```

### thisの扱い（重要な違い）

```javascript
// 従来の関数: thisは呼び出し元に依存
function Counter() {
    this.count = 0;
    setInterval(function() {
        this.count++;  // thisはグローバルオブジェクトを指す（意図しない動作）
        console.log(this.count);
    }, 1000);
}

// アロー関数: thisは定義時のスコープを継承
function Counter() {
    this.count = 0;
    setInterval(() => {
        this.count++;  // thisはCounterインスタンスを指す
        console.log(this.count);
    }, 1000);
}
```

## 3. 分割代入

### 配列の分割代入

```javascript
// 従来の方法
const arr = [1, 2, 3];
const first = arr[0];
const second = arr[1];

// 分割代入
const [first, second, third] = [1, 2, 3];
console.log(first);  // 1
console.log(second);  // 2

// 一部をスキップ
const [a, , c] = [1, 2, 3];
console.log(a);  // 1
console.log(c);  // 3

// 残りの要素をまとめて取得
const [head, ...rest] = [1, 2, 3, 4, 5];
console.log(head);  // 1
console.log(rest);  // [2, 3, 4, 5]

// デフォルト値
const [x, y, z = 0] = [1, 2];
console.log(z);  // 0
```

### オブジェクトの分割代入

```javascript
// 従来の方法
const user = { name: "Alice", age: 25, email: "alice@example.com" };
const name = user.name;
const age = user.age;

// 分割代入
const { name, age } = { name: "Alice", age: 25, email: "alice@example.com" };
console.log(name);  // "Alice"
console.log(age);  // 25

// 変数名を変更
const { name: userName, age: userAge } = user;
console.log(userName);  // "Alice"

// デフォルト値
const { name, country = "Japan" } = { name: "Alice" };
console.log(country);  // "Japan"

// ネストしたオブジェクト
const response = {
    data: {
        user: {
            id: 1,
            name: "Alice"
        }
    }
};
const { data: { user: { name } } } = response;
console.log(name);  // "Alice"
```

### 関数の引数での分割代入

```javascript
// オブジェクトの分割代入（よく使うパターン）
function greet({ name, age }) {
    console.log(`Hello, ${name}! You are ${age} years old.`);
}

greet({ name: "Alice", age: 25 });
// "Hello, Alice! You are 25 years old."

// デフォルト値付き
function createUser({ name, age = 18, country = "Japan" }) {
    return { name, age, country };
}

console.log(createUser({ name: "Bob" }));
// { name: "Bob", age: 18, country: "Japan" }
```

### 実用例: API レスポンスのパース

```javascript
// Pythonの辞書展開に似た使い方
const apiResponse = {
    status: 200,
    data: {
        id: 1,
        name: "Alice",
        email: "alice@example.com"
    },
    message: "Success"
};

const { status, data: { name, email } } = apiResponse;
console.log(status);  // 200
console.log(name);  // "Alice"
console.log(email);  // "alice@example.com"
```

## 4. テンプレートリテラル

### 基本構文

```javascript
// 従来の文字列連結
const name = "Alice";
const age = 25;
const message = "Hello, " + name + "! You are " + age + " years old.";

// テンプレートリテラル（バッククォート `）
const message = `Hello, ${name}! You are ${age} years old.`;
console.log(message);  // "Hello, Alice! You are 25 years old."
```

### 複数行文字列

```javascript
// 従来の方法
const html = '<div>\n' +
             '  <h1>Title</h1>\n' +
             '  <p>Paragraph</p>\n' +
             '</div>';

// テンプレートリテラル
const html = `
<div>
  <h1>Title</h1>
  <p>Paragraph</p>
</div>
`;
```

### 式の埋め込み

```javascript
const a = 10;
const b = 20;

console.log(`${a} + ${b} = ${a + b}`);  // "10 + 20 = 30"

// 関数呼び出しも可能
const getName = () => "Alice";
console.log(`User: ${getName()}`);  // "User: Alice"

// 三項演算子
const age = 17;
console.log(`You are ${age >= 18 ? 'an adult' : 'a minor'}`);
// "You are a minor"
```

### 実用例: HTML テンプレート

```javascript
const users = [
    { id: 1, name: "Alice", age: 25 },
    { id: 2, name: "Bob", age: 30 }
];

const html = users.map(user => `
    <div class="user-card">
        <h2>${user.name}</h2>
        <p>Age: ${user.age}</p>
    </div>
`).join('');

console.log(html);
```

### タグ付きテンプレート（高度）

```javascript
function highlight(strings, ...values) {
    return strings.reduce((result, str, i) => {
        return result + str + (values[i] ? `<strong>${values[i]}</strong>` : '');
    }, '');
}

const name = "Alice";
const age = 25;
const message = highlight`User ${name} is ${age} years old.`;
console.log(message);
// "User <strong>Alice</strong> is <strong>25</strong> years old."
```

## 5. スプレッド演算子（...）

### 配列のスプレッド

```javascript
const arr1 = [1, 2, 3];
const arr2 = [4, 5, 6];

// 配列の結合
const combined = [...arr1, ...arr2];
console.log(combined);  // [1, 2, 3, 4, 5, 6]

// 配列のコピー
const copy = [...arr1];
console.log(copy);  // [1, 2, 3]

// 配列に要素を追加
const extended = [...arr1, 4, 5];
console.log(extended);  // [1, 2, 3, 4, 5]
```

### オブジェクトのスプレッド

```javascript
const user = { name: "Alice", age: 25 };
const address = { city: "Tokyo", country: "Japan" };

// オブジェクトのマージ
const userWithAddress = { ...user, ...address };
console.log(userWithAddress);
// { name: "Alice", age: 25, city: "Tokyo", country: "Japan" }

// プロパティの上書き
const updatedUser = { ...user, age: 26 };
console.log(updatedUser);  // { name: "Alice", age: 26 }
```

### 関数の引数でのスプレッド

```javascript
const numbers = [1, 5, 3, 9, 2];

// Math.maxは配列を直接受け取れない
console.log(Math.max(numbers));  // NaN

// スプレッド演算子で展開
console.log(Math.max(...numbers));  // 9
```

## 6. 実践演習

### 演習1: アロー関数で配列操作

以下の配列から、価格が1000円以上の商品名のリストを作成してください。

```javascript
const products = [
    { name: "Apple", price: 500 },
    { name: "Banana", price: 300 },
    { name: "Cherry", price: 1500 },
    { name: "Date", price: 2000 }
];

// ここに実装
```

<details>
<summary>解答例</summary>

```javascript
const expensiveProducts = products
    .filter(p => p.price >= 1000)
    .map(p => p.name);

console.log(expensiveProducts);  // ["Cherry", "Date"]
```

</details>

### 演習2: 分割代入とテンプレートリテラル

以下のユーザー情報から、自己紹介文を生成する関数を作成してください。

```javascript
const user = {
    name: "Alice",
    age: 25,
    country: "Japan",
    hobbies: ["reading", "coding", "traveling"]
};

// introduce(user) → "Hello! I'm Alice, 25 years old from Japan. I like reading, coding, and traveling."
```

<details>
<summary>解答例</summary>

```javascript
function introduce({ name, age, country, hobbies }) {
    const hobbiesList = hobbies.join(", ");
    return `Hello! I'm ${name}, ${age} years old from ${country}. I like ${hobbiesList}.`;
}

console.log(introduce(user));
```

</details>

## まとめ

| 機能 | 使い所 |
|------|--------|
| `const`/`let` | デフォルトは`const`、再代入が必要な時のみ`let` |
| アロー関数 | 配列メソッド、コールバック関数 |
| 分割代入 | API レスポンスのパース、関数の引数 |
| テンプレートリテラル | 文字列の埋め込み、複数行文字列 |
| スプレッド演算子 | 配列/オブジェクトのコピー、マージ |

## 次のステップ

次のチュートリアルでは、配列メソッド（map, filter, reduce）をさらに詳しく学びます：
- [配列メソッドとオブジェクト操作チュートリアル](02_array_methods.md)

## 参考リソース

- [MDN JavaScript リファレンス](https://developer.mozilla.org/ja/docs/Web/JavaScript)
- [JavaScript.info](https://ja.javascript.info/)
- [ES6 Features](https://github.com/lukehoban/es6features)
