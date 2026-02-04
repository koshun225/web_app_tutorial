# アンチパターンとリファクタリング

## 学習目標

- 一般的なコードのアンチパターンを認識できる
- リファクタリングの基本テクニックを習得する
- DRY原則（Don't Repeat Yourself）を実践できる
- コードの品質を継続的に改善できるようになる

## 前提知識

- 前回の「可読性の高いコードの書き方」を理解していること
- JavaScript/Python の基本文法

## アンチパターンとは

アンチパターンとは、**一見正しく見えるが、実際には問題を引き起こすコードの書き方**のことです。これらを認識し、避けることで、保守性の高いコードが書けるようになります。

## 1. マジックナンバー / マジックストリング

### アンチパターン

コード中に意味不明な数値や文字列が直接書かれている状態。

```javascript
// ❌ マジックナンバー
function calculateDiscount(price, userType) {
    if (userType === 1) {
        return price * 0.9;  // 1って何？0.9って何？
    } else if (userType === 2) {
        return price * 0.8;
    } else if (userType === 3) {
        return price * 0.7;
    }
    return price;
}

// APIステータスコードも同様
if (response.status === 200) { ... }
else if (response.status === 401) { ... }
else if (response.status === 404) { ... }
```

### なぜ悪いのか

1. **意味がわからない**: `1`, `0.9` が何を表すか読者にはわからない
2. **修正が困難**: 割引率を変更するとき、全箇所を探して変更が必要
3. **タイポに気づきにくい**: `0.9` を `0.09` と書いても発見しにくい

### リファクタリング

```javascript
// ✅ 名前付き定数で意味を明確に
const USER_TYPE = {
    REGULAR: 1,
    PREMIUM: 2,
    VIP: 3
};

const DISCOUNT_RATE = {
    REGULAR: 0.10,    // 10% 割引
    PREMIUM: 0.20,    // 20% 割引
    VIP: 0.30         // 30% 割引
};

function calculateDiscount(price, userType) {
    switch (userType) {
        case USER_TYPE.REGULAR:
            return price * (1 - DISCOUNT_RATE.REGULAR);
        case USER_TYPE.PREMIUM:
            return price * (1 - DISCOUNT_RATE.PREMIUM);
        case USER_TYPE.VIP:
            return price * (1 - DISCOUNT_RATE.VIP);
        default:
            return price;
    }
}

// HTTPステータスコードも定数化
const HTTP_STATUS = {
    OK: 200,
    UNAUTHORIZED: 401,
    NOT_FOUND: 404,
    INTERNAL_ERROR: 500
};

if (response.status === HTTP_STATUS.OK) { ... }
else if (response.status === HTTP_STATUS.UNAUTHORIZED) { ... }
```

### Python での例

```python
# ❌ マジックナンバー
def calculate_shipping(weight):
    if weight < 5:
        return 500
    elif weight < 10:
        return 800
    else:
        return 1200

# ✅ 定数で意味を明確に
WEIGHT_THRESHOLDS = {
    'LIGHT': 5,   # 5kg未満
    'MEDIUM': 10  # 10kg未満
}

SHIPPING_COSTS = {
    'LIGHT': 500,
    'MEDIUM': 800,
    'HEAVY': 1200
}

def calculate_shipping(weight: float) -> int:
    if weight < WEIGHT_THRESHOLDS['LIGHT']:
        return SHIPPING_COSTS['LIGHT']
    elif weight < WEIGHT_THRESHOLDS['MEDIUM']:
        return SHIPPING_COSTS['MEDIUM']
    else:
        return SHIPPING_COSTS['HEAVY']
```

## 2. 深いネスト（Callback Hell / Pyramid of Doom）

### アンチパターン

条件分岐やコールバックが深くネストしている状態。

```javascript
// ❌ 深いネスト
function processUser(userId) {
    getUser(userId, function(user) {
        if (user) {
            getOrders(user.id, function(orders) {
                if (orders && orders.length > 0) {
                    getOrderDetails(orders[0].id, function(details) {
                        if (details) {
                            calculateTotal(details, function(total) {
                                if (total > 1000) {
                                    applyDiscount(total, function(finalPrice) {
                                        console.log("Final price:", finalPrice);
                                    });
                                }
                            });
                        }
                    });
                }
            });
        }
    });
}

// 条件分岐のネストも同様
function validateForm(data) {
    if (data) {
        if (data.email) {
            if (data.email.includes("@")) {
                if (data.password) {
                    if (data.password.length >= 8) {
                        if (data.confirmPassword) {
                            if (data.password === data.confirmPassword) {
                                return true;
                            }
                        }
                    }
                }
            }
        }
    }
    return false;
}
```

### なぜ悪いのか

1. **読みにくい**: インデントが深すぎて追いにくい
2. **修正しにくい**: どの `}` がどの `{` に対応するかわからない
3. **テストしにくい**: 個別の条件をテストできない

### リファクタリング

```javascript
// ✅ async/await でフラットに（コールバック地獄の解消）
async function processUser(userId) {
    const user = await getUser(userId);
    if (!user) return;

    const orders = await getOrders(user.id);
    if (!orders || orders.length === 0) return;

    const details = await getOrderDetails(orders[0].id);
    if (!details) return;

    const total = await calculateTotal(details);
    if (total <= 1000) return;

    const finalPrice = await applyDiscount(total);
    console.log("Final price:", finalPrice);
}

// ✅ 早期リターンでフラットに（条件分岐のネスト解消）
function validateForm(data) {
    if (!data) return false;
    if (!data.email) return false;
    if (!data.email.includes("@")) return false;
    if (!data.password) return false;
    if (data.password.length < 8) return false;
    if (!data.confirmPassword) return false;
    if (data.password !== data.confirmPassword) return false;

    return true;
}

// さらに改善: 個別のバリデーション関数に分割
function validateForm(data) {
    return (
        isValidData(data) &&
        isValidEmail(data.email) &&
        isValidPassword(data.password) &&
        passwordsMatch(data.password, data.confirmPassword)
    );
}

function isValidData(data) {
    return data !== null && data !== undefined;
}

function isValidEmail(email) {
    return email && email.includes("@");
}

function isValidPassword(password) {
    return password && password.length >= 8;
}

function passwordsMatch(password, confirmPassword) {
    return confirmPassword && password === confirmPassword;
}
```

## 3. コードの重複（DRY原則違反）

### アンチパターン

同じようなコードが複数箇所に存在する状態。

```javascript
// ❌ コードの重複
function displayUserProfile(user) {
    const fullName = user.firstName + " " + user.lastName;
    const age = new Date().getFullYear() - new Date(user.birthDate).getFullYear();
    const formattedDate = user.createdAt.toLocaleDateString("ja-JP");
    console.log(`名前: ${fullName}, 年齢: ${age}歳, 登録日: ${formattedDate}`);
}

function displayUserCard(user) {
    const fullName = user.firstName + " " + user.lastName;
    const age = new Date().getFullYear() - new Date(user.birthDate).getFullYear();
    return `<div class="card"><h2>${fullName}</h2><p>${age}歳</p></div>`;
}

function sendUserEmail(user) {
    const fullName = user.firstName + " " + user.lastName;
    const age = new Date().getFullYear() - new Date(user.birthDate).getFullYear();
    sendEmail(user.email, `${fullName}様（${age}歳）、こんにちは！`);
}
```

### なぜ悪いのか

1. **修正漏れ**: 年齢計算のロジックを変更するとき、全箇所を修正する必要がある
2. **バグの増殖**: 1箇所を修正しても他の箇所に古いバグが残る
3. **コード量の増加**: 同じコードが複数あると全体が長くなる

### リファクタリング

```javascript
// ✅ 共通処理をユーティリティ関数に抽出
function getFullName(user) {
    return `${user.firstName} ${user.lastName}`;
}

function calculateAge(birthDate) {
    const today = new Date();
    const birth = new Date(birthDate);
    let age = today.getFullYear() - birth.getFullYear();
    const monthDiff = today.getMonth() - birth.getMonth();
    if (monthDiff < 0 || (monthDiff === 0 && today.getDate() < birth.getDate())) {
        age--;
    }
    return age;
}

function formatDate(date) {
    return date.toLocaleDateString("ja-JP");
}

// 各関数は共通処理を呼び出すだけ
function displayUserProfile(user) {
    const fullName = getFullName(user);
    const age = calculateAge(user.birthDate);
    const formattedDate = formatDate(user.createdAt);
    console.log(`名前: ${fullName}, 年齢: ${age}歳, 登録日: ${formattedDate}`);
}

function displayUserCard(user) {
    const fullName = getFullName(user);
    const age = calculateAge(user.birthDate);
    return `<div class="card"><h2>${fullName}</h2><p>${age}歳</p></div>`;
}

function sendUserEmail(user) {
    const fullName = getFullName(user);
    const age = calculateAge(user.birthDate);
    sendEmail(user.email, `${fullName}様（${age}歳）、こんにちは！`);
}
```

### 注意: 過度な抽象化は避ける

DRYを意識しすぎて、似ているだけで本質的に異なるコードを無理に共通化するのも問題です。

```javascript
// ❌ 過度な抽象化（やりすぎ）
function processEntity(entity, type) {
    if (type === "user") {
        // ユーザー固有の処理
    } else if (type === "order") {
        // 注文固有の処理
    } else if (type === "product") {
        // 商品固有の処理
    }
    // ... 結局 if文 だらけになる
}

// ✅ 類似しているが本質的に異なるものは分けたままで OK
function processUser(user) { ... }
function processOrder(order) { ... }
function processProduct(product) { ... }
```

**Rule of Three（3回ルール）**: 同じコードが3回出てきたら抽象化を検討する

## 4. 長すぎる関数

### アンチパターン

1つの関数が100行以上ある状態。

```javascript
// ❌ 長すぎる関数（150行以上）
function createInvoice(order) {
    // 1. 注文データのバリデーション（20行）
    // 2. ユーザー情報の取得（15行）
    // 3. 商品情報の取得（20行）
    // 4. 税金の計算（25行）
    // 5. 割引の適用（20行）
    // 6. 送料の計算（15行）
    // 7. 請求書データの生成（20行）
    // 8. PDFの生成（30行）
    // 9. メール送信（15行）
    // ... 合計180行
}
```

### なぜ悪いのか

1. **理解に時間がかかる**: 全体を把握するのが困難
2. **テストしにくい**: 部分的なテストができない
3. **再利用できない**: 税金計算だけ使いたくても使えない
4. **変更が影響範囲を広げる**: 1箇所の変更が思わぬ影響を与える

### リファクタリング

```javascript
// ✅ 責任ごとに関数を分割
async function createInvoice(order) {
    // メイン処理はステップの呼び出しのみ
    validateOrder(order);

    const user = await fetchUserData(order.userId);
    const products = await fetchProductData(order.productIds);

    const subtotal = calculateSubtotal(products, order.quantities);
    const tax = calculateTax(subtotal);
    const discount = calculateDiscount(subtotal, user.membershipLevel);
    const shipping = calculateShipping(products);

    const total = subtotal + tax + shipping - discount;

    const invoice = generateInvoiceData({
        order, user, products, subtotal, tax, discount, shipping, total
    });

    const pdf = await generatePDF(invoice);
    await sendInvoiceEmail(user.email, pdf);

    return invoice;
}

// 各関数は10-20行程度
function validateOrder(order) {
    if (!order) throw new Error("Order is required");
    if (!order.userId) throw new Error("User ID is required");
    if (!order.productIds || order.productIds.length === 0) {
        throw new Error("At least one product is required");
    }
}

function calculateSubtotal(products, quantities) {
    return products.reduce((sum, product, index) => {
        return sum + product.price * quantities[index];
    }, 0);
}

function calculateTax(subtotal) {
    const TAX_RATE = 0.10;
    return Math.floor(subtotal * TAX_RATE);
}

// ... 他の関数も同様に分割
```

## 5. 神オブジェクト（God Object）

### アンチパターン

1つのクラスが多くの責任を持ちすぎている状態。

```javascript
// ❌ 神オブジェクト
class ApplicationManager {
    constructor() {
        this.users = [];
        this.products = [];
        this.orders = [];
        this.cart = [];
        this.settings = {};
    }

    // ユーザー管理
    addUser(user) { ... }
    deleteUser(userId) { ... }
    updateUser(userId, data) { ... }
    authenticateUser(email, password) { ... }

    // 商品管理
    addProduct(product) { ... }
    updateProduct(productId, data) { ... }
    deleteProduct(productId) { ... }
    searchProducts(query) { ... }

    // カート管理
    addToCart(productId, quantity) { ... }
    removeFromCart(productId) { ... }
    clearCart() { ... }

    // 注文管理
    createOrder(userId) { ... }
    cancelOrder(orderId) { ... }
    getOrderHistory(userId) { ... }

    // 設定管理
    updateSettings(newSettings) { ... }
    getSettings() { ... }

    // レポート生成
    generateSalesReport() { ... }
    generateUserReport() { ... }

    // メール送信
    sendWelcomeEmail(user) { ... }
    sendOrderConfirmation(order) { ... }

    // ... 500行以上のクラス
}
```

### なぜ悪いのか

1. **変更の影響が大きい**: どこを変更しても他に影響する可能性
2. **テストが困難**: 全ての依存関係をモックする必要がある
3. **理解が困難**: クラスの全体像を把握できない
4. **再利用できない**: 商品管理だけ使いたくても全部付いてくる

### リファクタリング

```javascript
// ✅ 責任ごとにクラスを分割
class UserService {
    constructor(userRepository, emailService) {
        this.userRepository = userRepository;
        this.emailService = emailService;
    }

    async createUser(userData) {
        const user = await this.userRepository.create(userData);
        await this.emailService.sendWelcome(user);
        return user;
    }

    async authenticate(email, password) { ... }
    async updateUser(userId, data) { ... }
    async deleteUser(userId) { ... }
}

class ProductService {
    constructor(productRepository) {
        this.productRepository = productRepository;
    }

    async addProduct(productData) { ... }
    async searchProducts(query) { ... }
    async updateProduct(productId, data) { ... }
}

class CartService {
    constructor(cartRepository, productService) {
        this.cartRepository = cartRepository;
        this.productService = productService;
    }

    async addItem(userId, productId, quantity) { ... }
    async removeItem(userId, productId) { ... }
    async getCart(userId) { ... }
}

class OrderService {
    constructor(orderRepository, cartService, emailService) {
        this.orderRepository = orderRepository;
        this.cartService = cartService;
        this.emailService = emailService;
    }

    async createOrder(userId) {
        const cart = await this.cartService.getCart(userId);
        const order = await this.orderRepository.create(userId, cart);
        await this.emailService.sendOrderConfirmation(order);
        return order;
    }
}
```

## 6. ハードコーディング

### アンチパターン

設定値やURLなどが直接コードに書かれている状態。

```javascript
// ❌ ハードコーディング
async function fetchUsers() {
    const response = await fetch("https://api.production.example.com/users", {
        headers: {
            "Authorization": "Bearer sk-1234567890abcdef",
            "X-API-Key": "my-secret-api-key"
        }
    });
    return response.json();
}

// メールアドレスも直書き
function sendErrorNotification(error) {
    sendEmail("admin@example.com", "Error occurred", error.message);
}

// データベース接続情報も直書き
const db = mysql.createConnection({
    host: "192.168.1.100",
    user: "root",
    password: "admin123",
    database: "production_db"
});
```

### なぜ悪いのか

1. **セキュリティリスク**: 認証情報がコードに残る
2. **環境切り替えが困難**: 開発/本番で値を変えられない
3. **設定変更にデプロイが必要**: URLを変えるだけで再デプロイ

### リファクタリング

```javascript
// ✅ 環境変数と設定ファイルを使用

// .env ファイル（.gitignore に追加！）
// API_BASE_URL=https://api.production.example.com
// API_KEY=sk-1234567890abcdef
// ADMIN_EMAIL=admin@example.com

// config.js
const config = {
    api: {
        baseUrl: process.env.API_BASE_URL,
        key: process.env.API_KEY
    },
    email: {
        adminAddress: process.env.ADMIN_EMAIL
    },
    db: {
        host: process.env.DB_HOST,
        user: process.env.DB_USER,
        password: process.env.DB_PASSWORD,
        database: process.env.DB_NAME
    }
};

export default config;

// 使用側
import config from "./config.js";

async function fetchUsers() {
    const response = await fetch(`${config.api.baseUrl}/users`, {
        headers: {
            "Authorization": `Bearer ${config.api.key}`
        }
    });
    return response.json();
}

function sendErrorNotification(error) {
    sendEmail(config.email.adminAddress, "Error occurred", error.message);
}
```

## 7. 例外の握りつぶし

### アンチパターン

エラーをキャッチしても何もしない、または不適切に処理する状態。

```javascript
// ❌ 例外の握りつぶし
async function fetchData() {
    try {
        const response = await fetch("/api/data");
        return await response.json();
    } catch (error) {
        // 何もしない（最悪）
    }
}

// ❌ console.logだけ
async function saveUser(userData) {
    try {
        await db.users.create(userData);
    } catch (error) {
        console.log(error);  // 握りつぶしとほぼ同じ
    }
}

// ❌ 詳細を失う
async function processOrder(order) {
    try {
        await validateOrder(order);
        await saveOrder(order);
        await sendNotification(order);
    } catch (error) {
        throw new Error("注文処理に失敗しました");  // 元のエラー情報が消える
    }
}
```

### なぜ悪いのか

1. **バグの発見が遅れる**: エラーが起きても気づけない
2. **原因特定が困難**: どこで何が起きたかわからない
3. **データ不整合**: 処理が中途半端な状態で終わる

### リファクタリング

```javascript
// ✅ 適切なエラーハンドリング

// 1. リカバリー可能な場合: 代替値を返す
async function fetchDataWithFallback() {
    try {
        const response = await fetch("/api/data");
        return await response.json();
    } catch (error) {
        console.error("API fetch failed, using cached data:", error);
        return getCachedData();  // キャッシュを返す
    }
}

// 2. リカバリー不可能な場合: エラーを再スロー
async function saveUser(userData) {
    try {
        await db.users.create(userData);
    } catch (error) {
        console.error("Failed to save user:", error);
        // 監視ツールに通知
        Sentry.captureException(error);
        // 元のエラー情報を保持して再スロー
        throw error;
    }
}

// 3. カスタムエラーでラップする場合
class OrderProcessingError extends Error {
    constructor(message, originalError, step) {
        super(message);
        this.name = "OrderProcessingError";
        this.originalError = originalError;
        this.step = step;
    }
}

async function processOrder(order) {
    try {
        await validateOrder(order);
    } catch (error) {
        throw new OrderProcessingError(
            "注文の検証に失敗しました",
            error,
            "validation"
        );
    }

    try {
        await saveOrder(order);
    } catch (error) {
        throw new OrderProcessingError(
            "注文の保存に失敗しました",
            error,
            "save"
        );
    }
}
```

## 8. 実践演習

### 演習1: マジックナンバーの排除

以下のコードからマジックナンバーを排除してください。

```javascript
// ❌ 改善前
function calculateFinalPrice(price, memberType) {
    let discount = 0;
    if (memberType === 1) {
        discount = price * 0.05;
    } else if (memberType === 2) {
        discount = price * 0.10;
    } else if (memberType === 3) {
        discount = price * 0.15;
    }

    const tax = price * 0.10;
    const shipping = price > 5000 ? 0 : 500;

    return price - discount + tax + shipping;
}
```

<details>
<summary>解答例</summary>

```javascript
// ✅ 改善後
const MEMBER_TYPE = {
    REGULAR: 1,
    SILVER: 2,
    GOLD: 3
};

const DISCOUNT_RATES = {
    [MEMBER_TYPE.REGULAR]: 0.05,
    [MEMBER_TYPE.SILVER]: 0.10,
    [MEMBER_TYPE.GOLD]: 0.15
};

const TAX_RATE = 0.10;
const FREE_SHIPPING_THRESHOLD = 5000;
const SHIPPING_FEE = 500;

function calculateDiscount(price, memberType) {
    const rate = DISCOUNT_RATES[memberType] || 0;
    return price * rate;
}

function calculateTax(price) {
    return price * TAX_RATE;
}

function calculateShipping(price) {
    return price > FREE_SHIPPING_THRESHOLD ? 0 : SHIPPING_FEE;
}

function calculateFinalPrice(price, memberType) {
    const discount = calculateDiscount(price, memberType);
    const tax = calculateTax(price);
    const shipping = calculateShipping(price);

    return price - discount + tax + shipping;
}
```

</details>

### 演習2: 深いネストの解消

以下のコードを早期リターンでリファクタリングしてください。

```javascript
// ❌ 改善前
function canAccessContent(user, content) {
    if (user) {
        if (user.isActive) {
            if (content) {
                if (content.isPublished) {
                    if (content.accessLevel === "public") {
                        return true;
                    } else {
                        if (user.subscription) {
                            if (user.subscription.isValid) {
                                return true;
                            }
                        }
                    }
                }
            }
        }
    }
    return false;
}
```

<details>
<summary>解答例</summary>

```javascript
// ✅ 改善後
function canAccessContent(user, content) {
    // 基本的なチェック
    if (!user) return false;
    if (!user.isActive) return false;
    if (!content) return false;
    if (!content.isPublished) return false;

    // 公開コンテンツは誰でもアクセス可能
    if (content.accessLevel === "public") return true;

    // 非公開コンテンツは有効なサブスクリプションが必要
    if (!user.subscription) return false;
    if (!user.subscription.isValid) return false;

    return true;
}
```

</details>

### 演習3: コード重複の排除

以下のコードの重複を排除してください。

```javascript
// ❌ 改善前
function formatUserForDisplay(user) {
    const displayName = user.firstName + " " + user.lastName;
    const initial = user.firstName[0].toUpperCase() + user.lastName[0].toUpperCase();
    const email = user.email.toLowerCase();
    return { displayName, initial, email };
}

function formatUserForExport(user) {
    const displayName = user.firstName + " " + user.lastName;
    const initial = user.firstName[0].toUpperCase() + user.lastName[0].toUpperCase();
    const email = user.email.toLowerCase();
    return `${displayName},${initial},${email}`;
}

function formatUserForEmail(user) {
    const displayName = user.firstName + " " + user.lastName;
    const email = user.email.toLowerCase();
    return `${displayName} <${email}>`;
}
```

<details>
<summary>解答例</summary>

```javascript
// ✅ 改善後: 共通処理を抽出
function getDisplayName(user) {
    return `${user.firstName} ${user.lastName}`;
}

function getInitials(user) {
    return user.firstName[0].toUpperCase() + user.lastName[0].toUpperCase();
}

function getNormalizedEmail(user) {
    return user.email.toLowerCase();
}

function formatUserForDisplay(user) {
    return {
        displayName: getDisplayName(user),
        initial: getInitials(user),
        email: getNormalizedEmail(user)
    };
}

function formatUserForExport(user) {
    const displayName = getDisplayName(user);
    const initial = getInitials(user);
    const email = getNormalizedEmail(user);
    return `${displayName},${initial},${email}`;
}

function formatUserForEmail(user) {
    const displayName = getDisplayName(user);
    const email = getNormalizedEmail(user);
    return `${displayName} <${email}>`;
}
```

</details>

## まとめ

| アンチパターン | 問題点 | 解決策 |
|---------------|--------|--------|
| マジックナンバー | 意味不明、変更困難 | 名前付き定数を使う |
| 深いネスト | 読みにくい、テストしにくい | 早期リターン、関数分割 |
| コード重複 | 修正漏れ、バグ増殖 | 共通関数に抽出（DRY） |
| 長すぎる関数 | 理解困難、再利用不可 | 責任ごとに関数を分割 |
| 神オブジェクト | 変更影響大、テスト困難 | 責任ごとにクラスを分割 |
| ハードコーディング | 環境切替不可、セキュリティリスク | 環境変数、設定ファイル |
| 例外の握りつぶし | バグ発見遅延、原因不明 | 適切なログと再スロー |

## 次のステップ

次のチュートリアルでは、セキュリティの基礎について学びます：
- [セキュリティ基礎](03_security_basics.md)

## 参考リソース

- [リファクタリング（第2版）](https://www.amazon.co.jp/dp/4274224546)
- [レガシーコード改善ガイド](https://www.amazon.co.jp/dp/4798116831)
- [Code Smells（Martin Fowler）](https://refactoring.guru/refactoring/smells)
