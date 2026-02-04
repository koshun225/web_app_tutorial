# AIコードレビューチェックリスト

## 学習目標

- AI（Claude、ChatGPT等）が生成したコードを批判的に評価できる
- セキュリティ、保守性、効率性の観点からコードを検証できる
- AIコードの問題点を特定し、改善を依頼できる
- 「そのまま使える」コードと「修正が必要な」コードを見分けられる

## 前提知識

- 前のチュートリアル（可読性、アンチパターン、セキュリティ）を理解していること
- JavaScript/Pythonの基本文法

## はじめに

AIは強力なコード生成ツールですが、生成されたコードを**そのまま使ってはいけません**。

AIが生成するコードには以下のような問題がある可能性があります：

1. **セキュリティの脆弱性**: SQLインジェクション、XSSなど
2. **非効率な実装**: N+1クエリ、無駄なループ
3. **エッジケースの未考慮**: nullチェック漏れ、境界値エラー
4. **古い書き方**: 非推奨のAPIや古いパターン
5. **コンテキスト不足**: プロジェクトの規約に合わない

このチュートリアルでは、AIコードをレビューするための**実践的なチェックリスト**を提供します。

## 1. セキュリティチェック

### チェック項目

#### □ SQLクエリはパラメータ化されているか

```python
# ❌ 危険: AIがよく生成するパターン
def get_user(user_id):
    query = f"SELECT * FROM users WHERE id = {user_id}"
    return db.execute(query)

# ✅ 安全
def get_user(user_id):
    return db.execute("SELECT * FROM users WHERE id = ?", (user_id,))
```

#### □ ユーザー入力がエスケープされているか

```javascript
// ❌ 危険: XSS脆弱性
function displayMessage(message) {
    document.getElementById("output").innerHTML = message;
}

// ✅ 安全
function displayMessage(message) {
    document.getElementById("output").textContent = message;
}
```

#### □ 秘密情報がハードコードされていないか

```python
# ❌ 危険: APIキーがコードに含まれている
API_KEY = "sk-1234567890abcdef"

# ✅ 安全
import os
API_KEY = os.getenv("API_KEY")
```

#### □ パスワードが適切にハッシュ化されているか

```python
# ❌ 危険: MD5やSHA256を直接使用
password_hash = hashlib.sha256(password.encode()).hexdigest()

# ✅ 安全: bcryptを使用
password_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
```

#### □ 認証・認可のチェックがあるか

```python
# ❌ 危険: 認可チェックなし
@app.delete("/users/{user_id}")
async def delete_user(user_id: int):
    return await user_service.delete(user_id)

# ✅ 安全: 権限チェックあり
@app.delete("/users/{user_id}")
async def delete_user(user_id: int, current_user: User = Depends(get_current_user)):
    if not current_user.is_admin and current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Permission denied")
    return await user_service.delete(user_id)
```

### AIに追加で聞くべき質問

- 「このコードにセキュリティ上の問題はありますか？」
- 「SQLインジェクションやXSSの対策は十分ですか？」
- 「認証・認可のチェックを追加してください」

## 2. エラーハンドリングチェック

### チェック項目

#### □ nullやundefinedのチェックがあるか

```javascript
// ❌ 問題: nullチェックなし
function getUserName(user) {
    return user.profile.name;  // userやprofileがnullだとエラー
}

// ✅ 改善
function getUserName(user) {
    return user?.profile?.name ?? "Unknown";
}
```

#### □ 配列アクセスの境界チェックがあるか

```javascript
// ❌ 問題: 空配列でエラー
function getFirstItem(items) {
    return items[0].name;
}

// ✅ 改善
function getFirstItem(items) {
    if (!items || items.length === 0) {
        return null;
    }
    return items[0].name;
}
```

#### □ API呼び出しのエラーハンドリングがあるか

```javascript
// ❌ 問題: エラーハンドリングなし
async function fetchUser(userId) {
    const response = await fetch(`/api/users/${userId}`);
    return await response.json();
}

// ✅ 改善
async function fetchUser(userId) {
    try {
        const response = await fetch(`/api/users/${userId}`);

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        return await response.json();
    } catch (error) {
        console.error("Failed to fetch user:", error);
        throw error;  // または適切なデフォルト値を返す
    }
}
```

#### □ try-catchが適切に使われているか

```python
# ❌ 問題: 例外を握りつぶしている
def save_data(data):
    try:
        db.save(data)
    except Exception:
        pass  # 何も起きなかったことにする

# ✅ 改善
def save_data(data):
    try:
        db.save(data)
    except DatabaseError as e:
        logger.error(f"Failed to save data: {e}")
        raise  # または適切なカスタム例外をraise
```

### AIに追加で聞くべき質問

- 「エラーケースはどう処理されますか？」
- 「nullやundefinedの場合はどうなりますか？」
- 「適切なエラーハンドリングを追加してください」

## 3. パフォーマンスチェック

### チェック項目

#### □ N+1クエリ問題がないか

```python
# ❌ 問題: N+1クエリ（ループ内でクエリ実行）
def get_orders_with_users():
    orders = db.query(Order).all()
    for order in orders:
        order.user_name = db.query(User).filter(User.id == order.user_id).first().name
    return orders

# ✅ 改善: JOINでまとめて取得
def get_orders_with_users():
    return db.query(Order).join(User).all()

# または eager loading
def get_orders_with_users():
    return db.query(Order).options(joinedload(Order.user)).all()
```

#### □ 不要なループがないか

```javascript
// ❌ 問題: 同じ配列を複数回ループ
function processUsers(users) {
    const activeUsers = users.filter(u => u.isActive);
    const names = users.filter(u => u.isActive).map(u => u.name);
    const emails = users.filter(u => u.isActive).map(u => u.email);
    return { activeUsers, names, emails };
}

// ✅ 改善: 1回のループで処理
function processUsers(users) {
    const result = { activeUsers: [], names: [], emails: [] };

    for (const user of users) {
        if (user.isActive) {
            result.activeUsers.push(user);
            result.names.push(user.name);
            result.emails.push(user.email);
        }
    }

    return result;
}
```

#### □ メモリを無駄に使っていないか

```javascript
// ❌ 問題: 巨大な配列をコピー
function processLargeArray(items) {
    const copy = [...items];  // 100万件のコピー
    return copy.filter(item => item.active);
}

// ✅ 改善: コピーせずにfilter（filterは新しい配列を作るが元配列のコピーはしない）
function processLargeArray(items) {
    return items.filter(item => item.active);
}
```

#### □ 非同期処理が適切か

```javascript
// ❌ 問題: 直列実行（遅い）
async function fetchAllData(ids) {
    const results = [];
    for (const id of ids) {
        const data = await fetchData(id);  // 1つずつ待つ
        results.push(data);
    }
    return results;
}

// ✅ 改善: 並列実行
async function fetchAllData(ids) {
    return await Promise.all(ids.map(id => fetchData(id)));
}
```

### AIに追加で聞くべき質問

- 「このコードにN+1クエリの問題はありますか？」
- 「パフォーマンスを改善できますか？」
- 「大量データの場合も動作しますか？」

## 4. 保守性チェック

### チェック項目

#### □ マジックナンバーがないか

```javascript
// ❌ 問題: マジックナンバー
if (user.type === 1) {
    discount = price * 0.1;
} else if (user.type === 2) {
    discount = price * 0.2;
}

// ✅ 改善: 定数化
const USER_TYPE = { REGULAR: 1, PREMIUM: 2 };
const DISCOUNT_RATE = { REGULAR: 0.1, PREMIUM: 0.2 };

if (user.type === USER_TYPE.REGULAR) {
    discount = price * DISCOUNT_RATE.REGULAR;
}
```

#### □ 関数が長すぎないか

```javascript
// ❌ 問題: 100行以上の関数
function processOrder(order) {
    // バリデーション（20行）
    // 在庫チェック（15行）
    // 価格計算（25行）
    // 支払い処理（20行）
    // メール送信（15行）
    // ログ記録（10行）
}

// ✅ 改善: 責任ごとに分割
function processOrder(order) {
    validateOrder(order);
    checkInventory(order.items);
    const total = calculateTotal(order);
    processPayment(order.paymentInfo, total);
    sendConfirmationEmail(order);
    logOrderCreated(order);
}
```

#### □ 変数名・関数名が適切か

```python
# ❌ 問題: 意味不明な名前
def f(d, x):
    return d.get(x, [])

# ✅ 改善: 意図が明確な名前
def get_user_permissions(permissions_dict, user_id):
    return permissions_dict.get(user_id, [])
```

#### □ コメントは適切か（多すぎず、少なすぎず）

```javascript
// ❌ 問題: 不要なコメント
// カウンターを1増やす
counter++;  // カウンターをインクリメント

// ✅ 改善: 「なぜ」を説明するコメント
// レート制限を回避するため100ms待機
await sleep(100);
```

### AIに追加で聞くべき質問

- 「この関数を小さな関数に分割できますか？」
- 「変数名をより分かりやすくできますか？」
- 「マジックナンバーを定数に置き換えてください」

## 5. ベストプラクティスチェック

### チェック項目

#### □ 非推奨のAPIを使っていないか

```javascript
// ❌ 問題: 非推奨のAPI
// Node.js
const url = require("url").parse(urlString);

// ✅ 改善: 新しいAPI
const url = new URL(urlString);
```

```python
# ❌ 問題: 非推奨の書き方
# Python 2スタイルのprint
print "Hello"

# ✅ 改善: Python 3
print("Hello")
```

#### □ 最新の言語機能を活用しているか

```javascript
// ❌ 古い書き方
var self = this;
setTimeout(function() {
    console.log(self.name);
}, 1000);

// ✅ 改善: アロー関数
setTimeout(() => {
    console.log(this.name);
}, 1000);
```

#### □ コードスタイルが一貫しているか

```javascript
// ❌ 問題: スタイルが混在
function getUser(id) {
    return db.find(id)
}
const getProduct = (id) => {
    return db.find(id);
};

// ✅ 改善: スタイルを統一
const getUser = (id) => {
    return db.find(id);
};

const getProduct = (id) => {
    return db.find(id);
};
```

#### □ プロジェクトの規約に従っているか

AIはプロジェクト固有の規約を知りません：

- ファイル構造
- 命名規則（PascalCase vs camelCase）
- インポートの順序
- エラーハンドリングのパターン
- ログの形式

**必ず確認し、プロジェクトに合わせて修正してください。**

### AIに追加で聞くべき質問

- 「最新のES6+の書き方で書き直してください」
- 「TypeScriptの型を追加してください」
- 「このAPIは非推奨ではありませんか？」

## 6. 実践：AIコードレビュー演習

### 演習1: 以下のAI生成コードの問題点を指摘してください

```python
# AIが生成したユーザー認証コード
import hashlib

def authenticate(username, password):
    query = f"SELECT * FROM users WHERE username = '{username}'"
    user = db.execute(query).fetchone()

    if user:
        password_hash = hashlib.md5(password.encode()).hexdigest()
        if user['password'] == password_hash:
            return True
    return False

def create_user(username, password):
    password_hash = hashlib.md5(password.encode()).hexdigest()
    query = f"INSERT INTO users (username, password) VALUES ('{username}', '{password_hash}')"
    db.execute(query)
```

<details>
<summary>問題点の解答</summary>

**セキュリティの問題:**
1. **SQLインジェクション脆弱性**: f-stringで直接クエリを構築している
2. **MD5の使用**: パスワードハッシュにMD5は不適切（レインボーテーブル攻撃に弱い）
3. **ソルトなし**: 同じパスワードは同じハッシュになる
4. **パスワードをpassword列に保存**: 列名が推測しやすい（password_hash推奨）

**改善コード:**

```python
import bcrypt

def authenticate(username: str, password: str) -> bool:
    user = db.execute(
        "SELECT * FROM users WHERE username = ?",
        (username,)
    ).fetchone()

    if user:
        return bcrypt.checkpw(
            password.encode("utf-8"),
            user["password_hash"].encode("utf-8")
        )
    return False

def create_user(username: str, password: str):
    password_hash = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt(rounds=12)
    ).decode("utf-8")

    db.execute(
        "INSERT INTO users (username, password_hash) VALUES (?, ?)",
        (username, password_hash)
    )
```

</details>

### 演習2: 以下のAI生成コードの問題点を指摘してください

```javascript
// AIが生成した商品検索API
async function searchProducts(req, res) {
    const keyword = req.query.keyword;
    const products = await db.query(`SELECT * FROM products WHERE name LIKE '%${keyword}%'`);

    let result = [];
    for (let i = 0; i < products.length; i++) {
        const product = products[i];
        const category = await db.query(`SELECT * FROM categories WHERE id = ${product.category_id}`);
        result.push({
            ...product,
            category: category[0]
        });
    }

    res.send(`<h1>検索結果</h1><div>${result.map(p => `<p>${p.name}: ${p.category.name}</p>`).join('')}</div>`);
}
```

<details>
<summary>問題点の解答</summary>

**セキュリティの問題:**
1. **SQLインジェクション**: keywordをそのままクエリに埋め込んでいる
2. **XSS脆弱性**: 商品名をエスケープせずにHTMLに埋め込んでいる

**パフォーマンスの問題:**
3. **N+1クエリ**: ループ内でカテゴリを取得している

**エラーハンドリングの問題:**
4. **nullチェックなし**: keywordが未定義、productsが空、categoryが取得できない場合の考慮なし

**改善コード:**

```javascript
async function searchProducts(req, res) {
    try {
        const keyword = req.query.keyword;

        if (!keyword || typeof keyword !== 'string') {
            return res.status(400).json({ error: "keyword is required" });
        }

        // JOINでN+1を解消、パラメータ化クエリでSQLインジェクション対策
        const products = await db.query(
            `SELECT p.*, c.name as category_name
             FROM products p
             LEFT JOIN categories c ON p.category_id = c.id
             WHERE p.name LIKE ?`,
            [`%${keyword}%`]
        );

        // JSONで返す（XSS対策）
        res.json({
            count: products.length,
            products: products.map(p => ({
                id: p.id,
                name: p.name,
                categoryName: p.category_name || "未分類"
            }))
        });
    } catch (error) {
        console.error("Search failed:", error);
        res.status(500).json({ error: "Internal server error" });
    }
}
```

</details>

## 7. AIコードレビュー完全チェックリスト

以下のチェックリストを使って、AI生成コードを評価してください。

### セキュリティ
- [ ] SQLクエリはパラメータ化されている
- [ ] ユーザー入力はエスケープ/サニタイズされている
- [ ] 秘密情報（APIキー、パスワード）がハードコードされていない
- [ ] パスワードはbcrypt/argon2でハッシュ化されている
- [ ] 認証・認可のチェックがある
- [ ] CSRFトークンが使われている（フォーム）

### エラーハンドリング
- [ ] null/undefinedのチェックがある
- [ ] 配列アクセスの境界チェックがある
- [ ] API呼び出しのエラーハンドリングがある
- [ ] try-catchが適切に使われている（握りつぶしていない）

### パフォーマンス
- [ ] N+1クエリ問題がない
- [ ] 不要なループ/コピーがない
- [ ] 非同期処理が適切（並列化できるものは並列化）

### 保守性
- [ ] マジックナンバーが定数化されている
- [ ] 関数が適切な長さ（20行以下が目安）
- [ ] 変数名・関数名が意図を表している
- [ ] コメントが「なぜ」を説明している

### ベストプラクティス
- [ ] 非推奨のAPIを使っていない
- [ ] 最新の言語機能を活用している
- [ ] コードスタイルが一貫している
- [ ] プロジェクトの規約に従っている

### テスト可能性
- [ ] 関数が単一責任である
- [ ] 依存関係が注入可能（DI）
- [ ] 副作用が分離されている

## まとめ

| カテゴリ | 主なチェック項目 |
|----------|------------------|
| セキュリティ | SQLインジェクション、XSS、認証・認可 |
| エラー処理 | nullチェック、例外処理 |
| パフォーマンス | N+1問題、不要なループ |
| 保守性 | 命名、関数の長さ、マジックナンバー |
| ベストプラクティス | 非推奨API、最新機能 |

## AIとの効果的なやり取り

1. **最初のコード生成後に確認する**
   - 「セキュリティの問題はありますか？」
   - 「パフォーマンスの問題はありますか？」

2. **問題を指摘して修正を依頼する**
   - 「SQLインジェクション対策を追加してください」
   - 「N+1クエリを解消してください」

3. **コンテキストを与える**
   - 「このコードはNode.js 18で動作します」
   - 「TypeScriptで型を追加してください」
   - 「プロジェクトではcamelCaseを使用しています」

4. **テストを依頼する**
   - 「このコードのユニットテストを書いてください」
   - 「エッジケースのテストも追加してください」

## 参考リソース

- [OWASP Code Review Guide](https://owasp.org/www-project-code-review-guide/)
- [Google Engineering Practices - Code Review](https://google.github.io/eng-practices/review/)
- [The Art of Readable Code](https://www.amazon.co.jp/dp/4873115655)
