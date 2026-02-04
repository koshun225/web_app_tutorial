# 可読性の高いコードの書き方

## 学習目標

- 良い命名規則を理解し、適切な変数名・関数名を付けられる
- 関数の責任分離（単一責任原則）を理解する
- 必要なコメントと不要なコメントを見分けられる
- 他人が読んでも理解しやすいコードを書けるようになる

## 前提知識

- JavaScript/TypeScriptの基本文法
- Python の基本文法
- 関数やクラスの概念

## はじめに

「動くコード」を書くことは最初の一歩です。しかし、プロフェッショナルな開発者には「読みやすいコード」を書く能力が求められます。

なぜ可読性が大切なのでしょうか？

1. **保守コストの削減**: コードを書く時間より読む時間の方が圧倒的に長い
2. **バグの早期発見**: 読みやすいコードは問題点を発見しやすい
3. **チーム開発の効率化**: 他の開発者がすぐに理解できる
4. **将来の自分のため**: 数ヶ月後の自分は「他人」と同じ

## 1. 命名規則

### 変数名のベストプラクティス

#### ❌ 悪い例：意味不明な名前

```javascript
// 何を表しているかわからない
const d = new Date();
const n = users.length;
const temp = user.email;
const data = fetchUserData();
const arr = [1, 2, 3];
const flag = true;
```

#### ✅ 良い例：意図が明確な名前

```javascript
// 何を表しているか一目でわかる
const currentDate = new Date();
const userCount = users.length;
const userEmail = user.email;
const userProfile = fetchUserData();
const itemIds = [1, 2, 3];
const isLoggedIn = true;
```

### 名前の付け方のルール

#### 1. 具体的な名前を使う

```javascript
// ❌ 抽象的すぎる
function process(data) { ... }
function handle(item) { ... }
function doSomething() { ... }

// ✅ 具体的
function validateUserInput(formData) { ... }
function formatPrice(priceInYen) { ... }
function sendWelcomeEmail(user) { ... }
```

#### 2. 略語を避ける

```javascript
// ❌ 略語は読みにくい
const usrNm = "Alice";
const btnEl = document.querySelector("button");
const custAddr = "東京都";
const maxPgSz = 100;

// ✅ 完全な単語を使う
const userName = "Alice";
const buttonElement = document.querySelector("button");
const customerAddress = "東京都";
const maxPageSize = 100;

// ただし、広く知られた略語は OK
const url = "https://example.com";  // URL は一般的
const id = 123;                      // ID も一般的
const api = new ApiClient();         // API も一般的
```

#### 3. 単数形/複数形を正しく使う

```javascript
// ❌ 混乱を招く
const user = [alice, bob, charlie];  // 配列なのに単数形
const items = { name: "Apple" };      // 単一オブジェクトなのに複数形

// ✅ 正しく使い分ける
const users = [alice, bob, charlie];  // 配列は複数形
const item = { name: "Apple" };       // 単一は単数形
const userList = [alice, bob];        // List を付けても OK
```

#### 4. ブール値は質問形式で

```javascript
// ❌ 状態がわかりにくい
const login = true;
const admin = false;
const visible = true;
const error = false;

// ✅ is/has/can/shouldで始める
const isLoggedIn = true;
const hasAdminRole = false;
const isVisible = true;
const hasError = false;
const canEdit = true;
const shouldRefresh = false;
```

### 関数名のベストプラクティス

#### 動詞 + 目的語で始める

```javascript
// ❌ 何をする関数かわからない
function user() { ... }
function data() { ... }
function validation() { ... }

// ✅ 動詞で始める（アクションが明確）
function getUser() { ... }          // 取得
function createUser() { ... }       // 作成
function updateUser() { ... }       // 更新
function deleteUser() { ... }       // 削除
function validateEmail() { ... }    // 検証
function formatDate() { ... }       // 整形
function calculateTotal() { ... }   // 計算
function sendNotification() { ... } // 送信
function checkPermission() { ... }  // 確認
```

#### よく使う動詞の使い分け

| 動詞 | 用途 | 例 |
|------|------|---|
| `get` | データの取得 | `getUser()`, `getConfig()` |
| `set` | データの設定 | `setTheme()`, `setLocale()` |
| `fetch` | 外部APIからの取得 | `fetchUsers()`, `fetchPosts()` |
| `create` | 新規作成 | `createOrder()`, `createAccount()` |
| `update` | 既存データの更新 | `updateProfile()`, `updateSettings()` |
| `delete` | 削除 | `deleteComment()`, `deleteFile()` |
| `validate` | 検証 | `validateInput()`, `validateToken()` |
| `format` | 整形・変換 | `formatDate()`, `formatCurrency()` |
| `parse` | 解析 | `parseJSON()`, `parseCSV()` |
| `calculate` | 計算 | `calculateTax()`, `calculateDiscount()` |
| `check` / `is` | 条件判定 | `checkAvailability()`, `isExpired()` |
| `handle` | イベント処理 | `handleClick()`, `handleSubmit()` |
| `render` | UI描画 | `renderList()`, `renderHeader()` |

### Python での命名規則

Python ではスネークケースが標準です：

```python
# ❌ JavaScript風（PythonではNG）
userName = "Alice"
getUserData()
isLoggedIn = True

# ✅ Pythonの命名規則
user_name = "Alice"
get_user_data()
is_logged_in = True

# クラス名はパスカルケース
class UserProfile:
    pass

# 定数は大文字スネークケース
MAX_RETRY_COUNT = 3
API_BASE_URL = "https://api.example.com"
```

## 2. 関数の責任分離

### 単一責任原則（Single Responsibility Principle）

1つの関数は1つのことだけをする。

#### ❌ 悪い例：複数の責任を持つ関数

```javascript
// この関数は多くのことをしすぎている
async function processUserRegistration(userData) {
    // 1. バリデーション
    if (!userData.email || !userData.email.includes("@")) {
        throw new Error("Invalid email");
    }
    if (!userData.password || userData.password.length < 8) {
        throw new Error("Password too short");
    }

    // 2. パスワードのハッシュ化
    const salt = crypto.randomBytes(16).toString("hex");
    const hash = crypto.pbkdf2Sync(
        userData.password, salt, 1000, 64, "sha512"
    ).toString("hex");

    // 3. データベースへの保存
    const user = await db.users.create({
        email: userData.email,
        passwordHash: hash,
        salt: salt
    });

    // 4. ウェルカムメールの送信
    const transporter = nodemailer.createTransport({
        host: "smtp.example.com",
        port: 587,
        auth: { user: "noreply@example.com", pass: "password" }
    });
    await transporter.sendMail({
        to: userData.email,
        subject: "Welcome!",
        text: `Welcome to our service, ${user.email}!`
    });

    // 5. ログの記録
    console.log(`New user registered: ${user.email}`);
    await db.logs.create({
        action: "user_registration",
        userId: user.id,
        timestamp: new Date()
    });

    return user;
}
```

#### ✅ 良い例：責任を分離した関数

```javascript
// 各関数は1つの責任のみ持つ

// バリデーション
function validateUserData(userData) {
    if (!userData.email || !userData.email.includes("@")) {
        throw new Error("Invalid email");
    }
    if (!userData.password || userData.password.length < 8) {
        throw new Error("Password too short");
    }
}

// パスワードのハッシュ化
function hashPassword(password) {
    const salt = crypto.randomBytes(16).toString("hex");
    const hash = crypto.pbkdf2Sync(
        password, salt, 1000, 64, "sha512"
    ).toString("hex");
    return { hash, salt };
}

// データベースへの保存
async function saveUser(email, passwordHash, salt) {
    return await db.users.create({
        email,
        passwordHash,
        salt
    });
}

// ウェルカムメールの送信
async function sendWelcomeEmail(email) {
    const transporter = createEmailTransporter();
    await transporter.sendMail({
        to: email,
        subject: "Welcome!",
        text: `Welcome to our service!`
    });
}

// ログの記録
async function logUserRegistration(userId) {
    await db.logs.create({
        action: "user_registration",
        userId,
        timestamp: new Date()
    });
}

// メイン処理（各関数を組み合わせる）
async function registerUser(userData) {
    validateUserData(userData);

    const { hash, salt } = hashPassword(userData.password);
    const user = await saveUser(userData.email, hash, salt);

    await sendWelcomeEmail(user.email);
    await logUserRegistration(user.id);

    return user;
}
```

### 分離の利点

1. **テストしやすい**: 各関数を個別にテストできる
2. **再利用しやすい**: `hashPassword` は他でも使える
3. **修正しやすい**: メール送信の方法を変えても他に影響しない
4. **理解しやすい**: `registerUser` を見れば全体の流れがわかる

### 関数の長さの目安

```javascript
// ❌ 長すぎる関数（50行以上は危険信号）
function doEverything() {
    // 50行以上のコード...
    // 何をしているか追いにくい
}

// ✅ 適切な長さ（10-20行が目安）
function calculateOrderTotal(items) {
    const subtotal = calculateSubtotal(items);
    const tax = calculateTax(subtotal);
    const shipping = calculateShipping(items);
    return subtotal + tax + shipping;
}

function calculateSubtotal(items) {
    return items.reduce((sum, item) => sum + item.price * item.quantity, 0);
}

function calculateTax(amount) {
    const TAX_RATE = 0.1;
    return amount * TAX_RATE;
}

function calculateShipping(items) {
    const totalWeight = items.reduce((sum, item) => sum + item.weight, 0);
    return totalWeight > 5 ? 1000 : 500;
}
```

## 3. コメントの書き方

### 不要なコメント

コードを読めばわかることはコメントしない。

```javascript
// ❌ 不要なコメント（コードを読めばわかる）

// カウンターを1増やす
counter++;

// ユーザー名を取得
const userName = user.name;

// 配列をループ
for (const item of items) {
    // アイテムを処理
    processItem(item);
}

// nullチェック
if (user !== null) {
    // ユーザーが存在する場合
    console.log(user.name);
}
```

### 必要なコメント

「なぜ」そうしているかを説明する。

```javascript
// ✅ 必要なコメント（コードだけでは意図がわからない）

// レートリミットを回避するため、リクエスト間に100ms待機
await sleep(100);

// IE11のバグ対応: flexboxがネストすると高さ計算が壊れる
const height = element.offsetHeight || element.scrollHeight;

// ビジネス要件: 合計金額が10,000円以上で送料無料
const shipping = total >= 10000 ? 0 : 500;

// TODO: パフォーマンス改善が必要。大量データ時にO(n²)になる
function findDuplicates(items) { ... }

// FIXME: 一時的な対応。APIの修正後に削除予定
const normalizedData = data.map(item => ({
    ...item,
    id: String(item.id)  // APIがidを数値で返すバグ
}));
```

### ドキュメントコメント（JSDoc）

公開API や複雑な関数にはドキュメントコメントを書く。

```javascript
/**
 * ユーザーの年齢に基づいて料金を計算する
 *
 * @param {number} basePrice - 基本料金（円）
 * @param {number} age - ユーザーの年齢
 * @returns {number} 計算後の料金（円）
 *
 * @example
 * calculatePrice(1000, 15);  // 500（子供割引）
 * calculatePrice(1000, 70);  // 800（シニア割引）
 * calculatePrice(1000, 30);  // 1000（通常料金）
 */
function calculatePrice(basePrice, age) {
    if (age < 18) {
        return basePrice * 0.5;  // 子供割引: 50%
    }
    if (age >= 65) {
        return basePrice * 0.8;  // シニア割引: 20%
    }
    return basePrice;
}
```

### Python のdocstring

```python
def calculate_price(base_price: int, age: int) -> int:
    """
    ユーザーの年齢に基づいて料金を計算する。

    Args:
        base_price: 基本料金（円）
        age: ユーザーの年齢

    Returns:
        計算後の料金（円）

    Examples:
        >>> calculate_price(1000, 15)
        500
        >>> calculate_price(1000, 70)
        800
    """
    if age < 18:
        return int(base_price * 0.5)
    if age >= 65:
        return int(base_price * 0.8)
    return base_price
```

## 4. コードの構造化

### 早期リターン（Early Return）

深いネストを避けて読みやすくする。

```javascript
// ❌ 深いネスト（読みにくい）
function processOrder(order) {
    if (order) {
        if (order.items && order.items.length > 0) {
            if (order.user && order.user.isActive) {
                if (order.total > 0) {
                    // 実際の処理
                    return submitOrder(order);
                } else {
                    throw new Error("Invalid total");
                }
            } else {
                throw new Error("User not active");
            }
        } else {
            throw new Error("No items");
        }
    } else {
        throw new Error("No order");
    }
}

// ✅ 早期リターン（読みやすい）
function processOrder(order) {
    if (!order) {
        throw new Error("No order");
    }

    if (!order.items || order.items.length === 0) {
        throw new Error("No items");
    }

    if (!order.user || !order.user.isActive) {
        throw new Error("User not active");
    }

    if (order.total <= 0) {
        throw new Error("Invalid total");
    }

    // ここまで来たら全ての条件をクリア
    return submitOrder(order);
}
```

### 関連するコードをグループ化

```javascript
// ❌ 関連するコードがバラバラ
const userName = "Alice";
const productName = "Apple";
const userAge = 25;
const productPrice = 500;
const userEmail = "alice@example.com";
const productStock = 100;

// ✅ 関連するコードをまとめる
const user = {
    name: "Alice",
    age: 25,
    email: "alice@example.com"
};

const product = {
    name: "Apple",
    price: 500,
    stock: 100
};
```

### 定数の定義

マジックナンバーを避ける（詳しくは次のチュートリアルで解説）。

```javascript
// ❌ マジックナンバー
if (status === 1) { ... }
if (retryCount > 3) { ... }
const tax = price * 0.1;

// ✅ 名前付き定数
const STATUS_ACTIVE = 1;
const MAX_RETRY_COUNT = 3;
const TAX_RATE = 0.1;

if (status === STATUS_ACTIVE) { ... }
if (retryCount > MAX_RETRY_COUNT) { ... }
const tax = price * TAX_RATE;
```

## 5. 実践演習

### 演習1: 関数名の改善

以下の関数名をより良い名前に変更してください。

```javascript
// ❌ 改善前
function func1(x) {
    return x * 2;
}

function doIt(arr) {
    return arr.filter(item => item.active);
}

function check(email) {
    return email.includes("@");
}
```

<details>
<summary>解答例</summary>

```javascript
// ✅ 改善後
function doubleNumber(number) {
    return number * 2;
}

function filterActiveItems(items) {
    return items.filter(item => item.active);
}

function isValidEmail(email) {
    return email.includes("@");
}
```

</details>

### 演習2: 関数の分割

以下の長い関数を複数の関数に分割してください。

```javascript
// ❌ 改善前
function generateReport(salesData) {
    // 1. データの検証
    if (!salesData || salesData.length === 0) {
        throw new Error("No data");
    }

    // 2. 合計売上の計算
    let totalSales = 0;
    for (const sale of salesData) {
        totalSales += sale.amount;
    }

    // 3. 平均売上の計算
    const averageSale = totalSales / salesData.length;

    // 4. 最高売上の特定
    let maxSale = salesData[0];
    for (const sale of salesData) {
        if (sale.amount > maxSale.amount) {
            maxSale = sale;
        }
    }

    // 5. レポートの生成
    return {
        total: totalSales,
        average: averageSale,
        topSale: maxSale,
        count: salesData.length
    };
}
```

<details>
<summary>解答例</summary>

```javascript
// ✅ 改善後
function validateSalesData(salesData) {
    if (!salesData || salesData.length === 0) {
        throw new Error("No data");
    }
}

function calculateTotalSales(salesData) {
    return salesData.reduce((sum, sale) => sum + sale.amount, 0);
}

function calculateAverageSale(totalSales, count) {
    return totalSales / count;
}

function findTopSale(salesData) {
    return salesData.reduce((max, sale) =>
        sale.amount > max.amount ? sale : max
    );
}

function generateReport(salesData) {
    validateSalesData(salesData);

    const totalSales = calculateTotalSales(salesData);
    const averageSale = calculateAverageSale(totalSales, salesData.length);
    const topSale = findTopSale(salesData);

    return {
        total: totalSales,
        average: averageSale,
        topSale: topSale,
        count: salesData.length
    };
}
```

</details>

### 演習3: コメントの改善

以下のコードのコメントを改善してください（不要なコメントを削除し、必要なコメントを追加）。

```javascript
// ❌ 改善前
// ユーザーリストをループ
for (const user of users) {
    // ユーザーが管理者かチェック
    if (user.role === "admin") {
        // 管理者の場合
        adminCount++; // カウンターを増やす
    }
}

// スリープ関数
function sleep(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}

// APIを呼び出し
async function fetchData() {
    await sleep(100);
    return await api.getData();
}
```

<details>
<summary>解答例</summary>

```javascript
// ✅ 改善後

// コードを見ればわかるのでコメント不要
for (const user of users) {
    if (user.role === "admin") {
        adminCount++;
    }
}

function sleep(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}

async function fetchData() {
    // レートリミットを回避するため、リクエスト前に100ms待機
    await sleep(100);
    return await api.getData();
}
```

</details>

## まとめ

| ポイント | 悪い例 | 良い例 |
|----------|--------|--------|
| 変数名 | `d`, `temp`, `data` | `currentDate`, `userEmail`, `orderItems` |
| 関数名 | `process()`, `doIt()` | `validateEmail()`, `calculateTotal()` |
| ブール値 | `login`, `admin` | `isLoggedIn`, `hasAdminRole` |
| 関数の責任 | 1つの関数で全部やる | 責任ごとに関数を分ける |
| コメント | 何をしているか説明 | なぜそうしているか説明 |
| ネスト | 深いif文のネスト | 早期リターンでフラットに |

## 次のステップ

次のチュートリアルでは、よくあるアンチパターンとそのリファクタリング方法を学びます：
- [アンチパターンとリファクタリング](02_antipatterns.md)

## 参考リソース

- [Clean Code（書籍）](https://www.amazon.co.jp/dp/4048930591)
- [リーダブルコード（書籍）](https://www.amazon.co.jp/dp/4873115655)
- [Google JavaScript Style Guide](https://google.github.io/styleguide/jsguide.html)
- [PEP 8 -- Style Guide for Python Code](https://pep8-ja.readthedocs.io/ja/latest/)
