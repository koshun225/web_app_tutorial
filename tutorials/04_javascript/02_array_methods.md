# 配列メソッドとオブジェクト操作チュートリアル

## 学習目標

- `map`, `filter`, `reduce`の使い方と違いを理解する
- 各メソッドの具体的なユースケースを実装できる
- スプレッド演算子（`...`）を使った配列/オブジェクト操作ができる
- メソッドチェーンで複雑なデータ変換ができる

## 前提知識

- [ES6+基本構文チュートリアル](01_es6_basics.md)を完了していること
- アロー関数の基本構文を理解していること

## 1. map: 配列の各要素を変換する

`map`は配列の各要素に対して処理を行い、**新しい配列を返す**メソッドです。

### 基本構文

```javascript
const newArray = array.map(callback(element, index, array));
```

### 基本的な使用例

```javascript
const numbers = [1, 2, 3, 4, 5];

// 各要素を2倍にする
const doubled = numbers.map(n => n * 2);
console.log(doubled);  // [2, 4, 6, 8, 10]

// 元の配列は変更されない（イミュータブル）
console.log(numbers);  // [1, 2, 3, 4, 5]
```

### よくあるユースケース

#### ユースケース1: オブジェクトから特定のプロパティを抽出

```javascript
const users = [
    { id: 1, name: "Alice", age: 25 },
    { id: 2, name: "Bob", age: 30 },
    { id: 3, name: "Charlie", age: 35 }
];

// 名前だけを抽出
const names = users.map(user => user.name);
console.log(names);  // ["Alice", "Bob", "Charlie"]

// IDと名前のオブジェクトに変換
const idNamePairs = users.map(user => ({
    id: user.id,
    displayName: user.name
}));
console.log(idNamePairs);
// [{ id: 1, displayName: "Alice" }, { id: 2, displayName: "Bob" }, ...]
```

#### ユースケース2: データの整形

```javascript
const products = [
    { name: "Apple", price: 150 },
    { name: "Banana", price: 80 },
    { name: "Cherry", price: 300 }
];

// 税込み価格を追加
const productsWithTax = products.map(product => ({
    ...product,  // 元のプロパティを維持
    priceWithTax: Math.round(product.price * 1.1)
}));
console.log(productsWithTax);
// [{ name: "Apple", price: 150, priceWithTax: 165 }, ...]
```

#### ユースケース3: インデックスを利用した変換

```javascript
const items = ["a", "b", "c"];

// インデックスを含むオブジェクトに変換
const indexedItems = items.map((item, index) => ({
    id: index + 1,
    value: item.toUpperCase()
}));
console.log(indexedItems);
// [{ id: 1, value: "A" }, { id: 2, value: "B" }, { id: 3, value: "C" }]
```

## 2. filter: 条件に合う要素を抽出する

`filter`は条件に合う要素だけを抽出して**新しい配列を返す**メソッドです。

### 基本構文

```javascript
const newArray = array.filter(callback(element, index, array));
```

コールバックが`true`を返した要素だけが新しい配列に含まれます。

### 基本的な使用例

```javascript
const numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];

// 偶数だけを抽出
const evens = numbers.filter(n => n % 2 === 0);
console.log(evens);  // [2, 4, 6, 8, 10]

// 5より大きい数を抽出
const greaterThanFive = numbers.filter(n => n > 5);
console.log(greaterThanFive);  // [6, 7, 8, 9, 10]
```

### よくあるユースケース

#### ユースケース1: 特定条件のオブジェクトを抽出

```javascript
const products = [
    { name: "Apple", price: 150, stock: 10 },
    { name: "Banana", price: 80, stock: 0 },
    { name: "Cherry", price: 300, stock: 5 }
];

// 在庫があるもの
const inStock = products.filter(p => p.stock > 0);
console.log(inStock);
// [{ name: "Apple", ... }, { name: "Cherry", ... }]

// 価格が200円以下のもの
const affordable = products.filter(p => p.price <= 200);
console.log(affordable);
// [{ name: "Apple", ... }, { name: "Banana", ... }]
```

#### ユースケース2: 複数条件でのフィルタリング

```javascript
const users = [
    { name: "Alice", age: 25, active: true },
    { name: "Bob", age: 17, active: true },
    { name: "Charlie", age: 30, active: false },
    { name: "Diana", age: 22, active: true }
];

// 成人かつアクティブなユーザー
const activeAdults = users.filter(user =>
    user.age >= 18 && user.active === true
);
console.log(activeAdults);
// [{ name: "Alice", ... }, { name: "Diana", ... }]
```

#### ユースケース3: 重複の除去（ユニークな値の抽出）

```javascript
const numbers = [1, 2, 2, 3, 3, 3, 4, 4, 5];

// filterとindexOfを組み合わせて重複除去
const unique = numbers.filter((value, index, array) =>
    array.indexOf(value) === index
);
console.log(unique);  // [1, 2, 3, 4, 5]

// Set を使う方法（より簡潔）
const uniqueSet = [...new Set(numbers)];
console.log(uniqueSet);  // [1, 2, 3, 4, 5]
```

## 3. reduce: 配列を1つの値に集約する

`reduce`は配列の要素を**1つの値に集約する**メソッドです。合計、平均、オブジェクトへの変換など様々な用途に使えます。

### 基本構文

```javascript
const result = array.reduce(callback(accumulator, currentValue, index, array), initialValue);
```

- `accumulator`: 累積値（前回のコールバックの戻り値）
- `currentValue`: 現在処理中の要素
- `initialValue`: 初期値（省略可能だが、指定推奨）

### 基本的な使用例

```javascript
const numbers = [1, 2, 3, 4, 5];

// 合計を計算
const sum = numbers.reduce((acc, n) => acc + n, 0);
console.log(sum);  // 15

// 処理の流れ:
// 初期値: acc = 0
// 1回目: acc = 0 + 1 = 1
// 2回目: acc = 1 + 2 = 3
// 3回目: acc = 3 + 3 = 6
// 4回目: acc = 6 + 4 = 10
// 5回目: acc = 10 + 5 = 15

// 最大値を取得
const max = numbers.reduce((acc, n) => (n > acc ? n : acc), numbers[0]);
console.log(max);  // 5
```

### よくあるユースケース

#### ユースケース1: 配列からオブジェクトへの変換

```javascript
const users = [
    { id: 1, name: "Alice" },
    { id: 2, name: "Bob" },
    { id: 3, name: "Charlie" }
];

// IDをキーとしたオブジェクトに変換
const usersById = users.reduce((acc, user) => {
    acc[user.id] = user;
    return acc;
}, {});

console.log(usersById);
// { 1: { id: 1, name: "Alice" }, 2: { id: 2, name: "Bob" }, ... }

// 特定のIDのユーザーを取得
console.log(usersById[2]);  // { id: 2, name: "Bob" }
```

#### ユースケース2: グループ化

```javascript
const students = [
    { name: "Alice", grade: "A" },
    { name: "Bob", grade: "B" },
    { name: "Charlie", grade: "A" },
    { name: "Diana", grade: "B" },
    { name: "Eve", grade: "C" }
];

// 成績でグループ化
const groupedByGrade = students.reduce((acc, student) => {
    const grade = student.grade;
    if (!acc[grade]) {
        acc[grade] = [];
    }
    acc[grade].push(student);
    return acc;
}, {});

console.log(groupedByGrade);
// { A: [{name: "Alice", ...}, {name: "Charlie", ...}], B: [...], C: [...] }
```

#### ユースケース3: 平坦化（flatten）

```javascript
const nested = [[1, 2], [3, 4], [5, 6]];

// 2次元配列を1次元に平坦化
const flat = nested.reduce((acc, arr) => [...acc, ...arr], []);
console.log(flat);  // [1, 2, 3, 4, 5, 6]

// flatメソッドを使う方法（より簡潔）
const flatAlt = nested.flat();
console.log(flatAlt);  // [1, 2, 3, 4, 5, 6]
```

#### ユースケース4: 統計計算

```javascript
const scores = [80, 95, 72, 88, 65];

// 平均点を計算
const average = scores.reduce((acc, score, index, array) => {
    acc += score;
    // 最後の要素の時に平均を計算して返す
    if (index === array.length - 1) {
        return acc / array.length;
    }
    return acc;
}, 0);
console.log(average);  // 80

// より読みやすい方法
const total = scores.reduce((acc, score) => acc + score, 0);
const avg = total / scores.length;
console.log(avg);  // 80
```

## 4. メソッドチェーン: map, filter, reduceの組み合わせ

複数の配列メソッドを連結して、複雑なデータ変換を行えます。

### 基本的なチェーン

```javascript
const products = [
    { name: "Apple", price: 150, category: "fruit" },
    { name: "Banana", price: 80, category: "fruit" },
    { name: "Carrot", price: 120, category: "vegetable" },
    { name: "Cherry", price: 300, category: "fruit" },
    { name: "Daikon", price: 100, category: "vegetable" }
];

// フルーツのみの価格を合計
const fruitTotal = products
    .filter(p => p.category === "fruit")  // フルーツのみ抽出
    .map(p => p.price)                    // 価格のみ抽出
    .reduce((acc, price) => acc + price, 0);  // 合計

console.log(fruitTotal);  // 530 (150 + 80 + 300)
```

### 実践的な例: データの変換と集約

```javascript
const orders = [
    { id: 1, customer: "Alice", items: ["apple", "banana"], total: 500 },
    { id: 2, customer: "Bob", items: ["cherry"], total: 300 },
    { id: 3, customer: "Alice", items: ["banana", "cherry"], total: 700 },
    { id: 4, customer: "Charlie", items: ["apple"], total: 200 }
];

// 顧客ごとの合計金額を計算
const customerTotals = orders
    .reduce((acc, order) => {
        if (!acc[order.customer]) {
            acc[order.customer] = 0;
        }
        acc[order.customer] += order.total;
        return acc;
    }, {});

console.log(customerTotals);
// { Alice: 1200, Bob: 300, Charlie: 200 }

// 500円以上の注文をした顧客名のリスト（重複なし）
const highValueCustomers = [...new Set(
    orders
        .filter(order => order.total >= 500)
        .map(order => order.customer)
)];

console.log(highValueCustomers);  // ["Alice", "Bob"]
```

## 5. スプレッド演算子（...）の活用

スプレッド演算子は配列やオブジェクトを展開する演算子です。

### 配列でのスプレッド演算子

```javascript
// 配列の結合
const arr1 = [1, 2, 3];
const arr2 = [4, 5, 6];
const combined = [...arr1, ...arr2];
console.log(combined);  // [1, 2, 3, 4, 5, 6]

// 配列のコピー（シャローコピー）
const original = [1, 2, 3];
const copy = [...original];
copy.push(4);
console.log(original);  // [1, 2, 3]（影響なし）
console.log(copy);      // [1, 2, 3, 4]

// 配列の先頭・末尾に要素を追加
const numbers = [2, 3, 4];
const withFirst = [1, ...numbers];      // [1, 2, 3, 4]
const withLast = [...numbers, 5];       // [2, 3, 4, 5]
const withBoth = [1, ...numbers, 5];    // [1, 2, 3, 4, 5]
```

### オブジェクトでのスプレッド演算子

```javascript
// オブジェクトのコピーとマージ
const user = { name: "Alice", age: 25 };
const address = { city: "Tokyo", country: "Japan" };

const userWithAddress = { ...user, ...address };
console.log(userWithAddress);
// { name: "Alice", age: 25, city: "Tokyo", country: "Japan" }

// プロパティの上書き（後から指定したものが優先）
const updatedUser = { ...user, age: 26 };
console.log(updatedUser);  // { name: "Alice", age: 26 }

// 特定のプロパティを除外（分割代入と組み合わせ）
const { age, ...userWithoutAge } = user;
console.log(userWithoutAge);  // { name: "Alice" }
```

### イミュータブルな更新パターン

React等でよく使われる、状態を変更せずに更新する方法です。

```javascript
// 配列の更新
const todos = [
    { id: 1, text: "Task 1", done: false },
    { id: 2, text: "Task 2", done: false }
];

// 特定のIDのtodoを完了にする（イミュータブル）
const updatedTodos = todos.map(todo =>
    todo.id === 1
        ? { ...todo, done: true }
        : todo
);
console.log(updatedTodos);
// [{ id: 1, text: "Task 1", done: true }, { id: 2, text: "Task 2", done: false }]

// 新しいtodoを追加
const newTodo = { id: 3, text: "Task 3", done: false };
const withNewTodo = [...todos, newTodo];

// 特定のtodoを削除
const withoutTodo1 = todos.filter(todo => todo.id !== 1);
```

## 6. その他の便利な配列メソッド

### find / findIndex: 条件に合う要素を探す

```javascript
const users = [
    { id: 1, name: "Alice" },
    { id: 2, name: "Bob" },
    { id: 3, name: "Charlie" }
];

// findは条件に合う最初の要素を返す
const bob = users.find(user => user.name === "Bob");
console.log(bob);  // { id: 2, name: "Bob" }

// findIndexは条件に合う最初の要素のインデックスを返す
const bobIndex = users.findIndex(user => user.name === "Bob");
console.log(bobIndex);  // 1
```

### some / every: 条件チェック

```javascript
const numbers = [1, 2, 3, 4, 5];

// someは1つでも条件を満たせばtrue
const hasEven = numbers.some(n => n % 2 === 0);
console.log(hasEven);  // true

// everyはすべてが条件を満たせばtrue
const allPositive = numbers.every(n => n > 0);
console.log(allPositive);  // true

const allEven = numbers.every(n => n % 2 === 0);
console.log(allEven);  // false
```

### includes: 要素の存在チェック

```javascript
const fruits = ["apple", "banana", "cherry"];

console.log(fruits.includes("banana"));  // true
console.log(fruits.includes("grape"));   // false
```

## 7. 実践演習

### 演習1: 商品データの集計

以下の商品データから、カテゴリごとの合計価格を計算してください。

```javascript
const products = [
    { name: "iPhone", price: 100000, category: "electronics" },
    { name: "MacBook", price: 200000, category: "electronics" },
    { name: "T-shirt", price: 3000, category: "clothing" },
    { name: "Jeans", price: 8000, category: "clothing" },
    { name: "AirPods", price: 30000, category: "electronics" }
];

// ここに実装
```

<details>
<summary>解答例</summary>

```javascript
const categoryTotals = products.reduce((acc, product) => {
    const { category, price } = product;
    acc[category] = (acc[category] || 0) + price;
    return acc;
}, {});

console.log(categoryTotals);
// { electronics: 330000, clothing: 11000 }
```

</details>

### 演習2: ユーザーデータの変換

以下のユーザーリストから、成人（18歳以上）のメールアドレスリストを作成してください。

```javascript
const users = [
    { name: "Alice", age: 25, email: "alice@example.com" },
    { name: "Bob", age: 17, email: "bob@example.com" },
    { name: "Charlie", age: 30, email: "charlie@example.com" },
    { name: "Diana", age: 15, email: "diana@example.com" }
];

// ここに実装
```

<details>
<summary>解答例</summary>

```javascript
const adultEmails = users
    .filter(user => user.age >= 18)
    .map(user => user.email);

console.log(adultEmails);
// ["alice@example.com", "charlie@example.com"]
```

</details>

### 演習3: イミュータブルな更新

以下のTodoリストで、ID=2のタスクを完了状態にし、新しいタスクを追加してください（元の配列は変更しない）。

```javascript
const todos = [
    { id: 1, text: "Buy groceries", done: false },
    { id: 2, text: "Clean room", done: false },
    { id: 3, text: "Do laundry", done: false }
];

// ここに実装
```

<details>
<summary>解答例</summary>

```javascript
// ID=2を完了にする
const updatedTodos = todos.map(todo =>
    todo.id === 2 ? { ...todo, done: true } : todo
);

// 新しいタスクを追加
const newTodo = { id: 4, text: "Study JavaScript", done: false };
const finalTodos = [...updatedTodos, newTodo];

console.log(finalTodos);
// [
//   { id: 1, text: "Buy groceries", done: false },
//   { id: 2, text: "Clean room", done: true },  // 更新された
//   { id: 3, text: "Do laundry", done: false },
//   { id: 4, text: "Study JavaScript", done: false }  // 追加された
// ]

// 元の配列は変更されていない
console.log(todos[1].done);  // false
```

</details>

## まとめ

| メソッド | 用途 | 戻り値 |
|---------|------|--------|
| `map` | 各要素を変換 | 新しい配列 |
| `filter` | 条件に合う要素を抽出 | 新しい配列 |
| `reduce` | 配列を1つの値に集約 | 任意の値 |
| `find` | 条件に合う最初の要素 | 要素 or undefined |
| `some` | 1つでも条件を満たすか | boolean |
| `every` | すべてが条件を満たすか | boolean |

### ベストプラクティス

1. **元の配列を変更しない**（イミュータブル）
2. **メソッドチェーンで可読性を高める**
3. **複雑なロジックは関数に切り出す**
4. **reduceの初期値は明示的に指定する**

## 次のステップ

次のチュートリアルでは、JavaScriptの非同期処理を学びます：
- [非同期処理とPromiseチュートリアル](03_async_promise.md)

## 参考リソース

- [MDN Array メソッド](https://developer.mozilla.org/ja/docs/Web/JavaScript/Reference/Global_Objects/Array)
- [JavaScript.info 配列のメソッド](https://ja.javascript.info/array-methods)
