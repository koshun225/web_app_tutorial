/**
 * ES6+ 基本構文サンプルコード
 *
 * このファイルは、モダンなJavaScript（ES6+）の基本構文を実例で示しています。
 *
 * 実行方法:
 *     node 01_es6_basics.js
 */

// ========================================
// 1. let/const の使い分け
// ========================================

// const: 再代入不可（デフォルトでこちらを使う）
const API_URL = "https://api.example.com";
const user = { name: "Alice", age: 25 };

// let: 再代入が必要な場合のみ
let counter = 0;
for (let i = 0; i < 5; i++) {
    counter += i;
}
console.log("Counter:", counter);  // 10


// ========================================
// 2. アロー関数
// ========================================

// 通常の関数宣言
function add(a, b) {
    return a + b;
}

// アロー関数（簡潔な書き方）
const multiply = (a, b) => a * b;
const square = x => x * x;  // 引数が1つの場合は()省略可能
const getRandom = () => Math.random();  // 引数なしの場合は()必須

console.log("Add:", add(3, 5));  // 8
console.log("Multiply:", multiply(3, 5));  // 15
console.log("Square:", square(4));  // 16


// ========================================
// 3. 配列メソッド（map, filter, reduce）
// ========================================

const numbers = [1, 2, 3, 4, 5];

// map: 各要素を変換
const doubled = numbers.map(n => n * 2);
console.log("Doubled:", doubled);  // [2, 4, 6, 8, 10]

// filter: 条件に合う要素のみ抽出
const evens = numbers.filter(n => n % 2 === 0);
console.log("Evens:", evens);  // [2, 4]

// reduce: 配列を1つの値に集約
const sum = numbers.reduce((acc, n) => acc + n, 0);
console.log("Sum:", sum);  // 15


// ========================================
// 4. 分割代入
// ========================================

// 配列の分割代入
const [first, second, ...rest] = [1, 2, 3, 4, 5];
console.log("First:", first);  // 1
console.log("Rest:", rest);  // [3, 4, 5]

// オブジェクトの分割代入
const person = { name: "Alice", age: 25, country: "Japan" };
const { name, age } = person;
console.log("Name:", name);  // "Alice"
console.log("Age:", age);  // 25

// 関数の引数での分割代入
function greet({ name, age }) {
    return `Hello, ${name}! You are ${age} years old.`;
}
console.log(greet(person));  // "Hello, Alice! You are 25 years old."


// ========================================
// 5. テンプレートリテラル
// ========================================

const userName = "Bob";
const userAge = 30;

// 文字列埋め込み
const message = `Hello, ${userName}! You are ${userAge} years old.`;
console.log(message);

// 複数行文字列
const html = `
<div>
  <h1>${userName}</h1>
  <p>Age: ${userAge}</p>
</div>
`;
console.log(html);


// ========================================
// 6. スプレッド演算子
// ========================================

// 配列のスプレッド
const arr1 = [1, 2, 3];
const arr2 = [4, 5, 6];
const combined = [...arr1, ...arr2];
console.log("Combined:", combined);  // [1, 2, 3, 4, 5, 6]

// オブジェクトのスプレッド
const baseUser = { name: "Alice", age: 25 };
const address = { city: "Tokyo", country: "Japan" };
const fullUser = { ...baseUser, ...address };
console.log("Full User:", fullUser);
// { name: "Alice", age: 25, city: "Tokyo", country: "Japan" }


// ========================================
// 7. 実践例: ユーザーデータの処理
// ========================================

const users = [
    { id: 1, name: "Alice", age: 25, active: true },
    { id: 2, name: "Bob", age: 30, active: false },
    { id: 3, name: "Charlie", age: 35, active: true }
];

// アクティブなユーザーの名前のみ取得
const activeUserNames = users
    .filter(user => user.active)
    .map(user => user.name);

console.log("Active Users:", activeUserNames);  // ["Alice", "Charlie"]

// ユーザーの平均年齢を計算
const averageAge = users.reduce((sum, user) => sum + user.age, 0) / users.length;
console.log("Average Age:", averageAge);  // 30
