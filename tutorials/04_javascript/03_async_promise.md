# 非同期処理とPromiseチュートリアル

## 学習目標

- 同期処理と非同期処理の違いを理解する
- Promiseの基本概念と使い方を習得する
- async/awaitを使った非同期処理を実装できる
- fetch APIを使ってHTTPリクエストを送信できる
- try-catchを使ったエラーハンドリングができる

## 前提知識

- [ES6+基本構文チュートリアル](01_es6_basics.md)を完了していること
- アロー関数、分割代入を理解していること

## 1. 同期処理 vs 非同期処理

### 同期処理（Synchronous）

同期処理では、コードは上から下へ順番に実行され、各処理が完了するまで次の処理に進みません。

```javascript
console.log("1番目");
console.log("2番目");
console.log("3番目");
// 出力: 1番目 → 2番目 → 3番目
```

### 非同期処理（Asynchronous）

非同期処理では、時間のかかる処理を待たずに次の処理に進みます。

```javascript
console.log("1番目");

setTimeout(() => {
    console.log("2番目（1秒後）");
}, 1000);

console.log("3番目");

// 出力: 1番目 → 3番目 → 2番目（1秒後）
```

### なぜ非同期処理が必要なのか？

JavaScript はシングルスレッドで動作します。以下のような処理を同期的に行うと、ブラウザが固まってしまいます：

- サーバーへのリクエスト（API呼び出し）
- ファイルの読み書き
- タイマー処理
- データベースへのアクセス

```javascript
// ❌ 同期的なAPI呼び出し（仮想コード）: ブラウザが数秒間固まる
const data = syncFetchAPI("https://api.example.com/data");  // 完了まで待機
console.log(data);

// ✅ 非同期的なAPI呼び出し: 他の処理を続行できる
asyncFetchAPI("https://api.example.com/data").then(data => {
    console.log(data);
});
console.log("API呼び出し中も他の処理が可能");
```

## 2. コールバック関数（従来の方法）

非同期処理の最も基本的な方法はコールバック関数です。

### 基本的なコールバック

```javascript
function fetchUserData(userId, callback) {
    setTimeout(() => {
        // 擬似的なAPI呼び出し
        const user = { id: userId, name: "Alice" };
        callback(user);
    }, 1000);
}

fetchUserData(1, (user) => {
    console.log(user);  // { id: 1, name: "Alice" }
});
```

### コールバック地獄（Callback Hell）

複数の非同期処理を連鎖させると、コードが深くネストしてしまいます。

```javascript
// ❌ コールバック地獄の例
fetchUser(1, (user) => {
    fetchPosts(user.id, (posts) => {
        fetchComments(posts[0].id, (comments) => {
            fetchReplies(comments[0].id, (replies) => {
                console.log(replies);
                // さらに深くなる...
            });
        });
    });
});
```

この問題を解決するために**Promise**が導入されました。

## 3. Promise: 非同期処理の約束

Promiseは「将来の値」を表すオブジェクトです。非同期処理が成功するか失敗するかを表現します。

### Promiseの3つの状態

1. **pending（保留中）**: 処理がまだ完了していない
2. **fulfilled（成功）**: 処理が成功し、結果値がある
3. **rejected（失敗）**: 処理が失敗し、エラーがある

```javascript
// Promiseの作成
const promise = new Promise((resolve, reject) => {
    const success = true;

    if (success) {
        resolve("成功しました！");  // fulfilledに移行
    } else {
        reject("エラーが発生しました");  // rejectedに移行
    }
});
```

### then / catch / finally

```javascript
const fetchData = () => new Promise((resolve, reject) => {
    setTimeout(() => {
        const success = Math.random() > 0.3;  // 70%で成功
        if (success) {
            resolve({ data: "取得したデータ" });
        } else {
            reject(new Error("データの取得に失敗しました"));
        }
    }, 1000);
});

fetchData()
    .then(result => {
        console.log("成功:", result.data);
    })
    .catch(error => {
        console.error("失敗:", error.message);
    })
    .finally(() => {
        console.log("処理完了（成功/失敗に関わらず実行）");
    });
```

### Promiseチェーン

`then`は新しいPromiseを返すため、チェーンできます。

```javascript
const fetchUser = (userId) => new Promise((resolve) => {
    setTimeout(() => resolve({ id: userId, name: "Alice" }), 500);
});

const fetchPosts = (user) => new Promise((resolve) => {
    setTimeout(() => resolve([
        { id: 1, title: "Post 1", authorId: user.id },
        { id: 2, title: "Post 2", authorId: user.id }
    ]), 500);
});

// Promiseチェーン
fetchUser(1)
    .then(user => {
        console.log("ユーザー取得:", user.name);
        return fetchPosts(user);  // 次のPromiseを返す
    })
    .then(posts => {
        console.log("投稿取得:", posts.length, "件");
        return posts[0];  // 値を返すとPromise.resolve()で包まれる
    })
    .then(firstPost => {
        console.log("最初の投稿:", firstPost.title);
    })
    .catch(error => {
        // チェーン内のどこでエラーが発生しても捕捉
        console.error("エラー:", error.message);
    });
```

### Promise.all: 複数のPromiseを並列実行

```javascript
const fetchUser = () => new Promise(resolve =>
    setTimeout(() => resolve({ name: "Alice" }), 1000)
);
const fetchPosts = () => new Promise(resolve =>
    setTimeout(() => resolve(["Post 1", "Post 2"]), 800)
);
const fetchComments = () => new Promise(resolve =>
    setTimeout(() => resolve(["Comment 1"]), 600)
);

// 全てのPromiseが完了するのを待つ
Promise.all([fetchUser(), fetchPosts(), fetchComments()])
    .then(([user, posts, comments]) => {
        console.log("ユーザー:", user);
        console.log("投稿:", posts);
        console.log("コメント:", comments);
    });
// 全体の時間: 約1000ms（最も遅いものに合わせる）
```

### Promise.race: 最初に完了したものを採用

```javascript
const fast = new Promise(resolve =>
    setTimeout(() => resolve("fast"), 100)
);
const slow = new Promise(resolve =>
    setTimeout(() => resolve("slow"), 500)
);

Promise.race([fast, slow]).then(result => {
    console.log(result);  // "fast"
});
```

## 4. async/await: Promiseをより簡潔に

`async/await`はPromiseを同期的なコードのように書ける構文です。

### 基本構文

```javascript
// async関数を定義
async function fetchData() {
    // awaitでPromiseの完了を待つ
    const result = await somePromise();
    return result;
}

// アロー関数版
const fetchData = async () => {
    const result = await somePromise();
    return result;
};
```

### 基本的な使用例

```javascript
const fetchUser = (userId) => new Promise((resolve) => {
    setTimeout(() => resolve({ id: userId, name: "Alice" }), 500);
});

const fetchPosts = (userId) => new Promise((resolve) => {
    setTimeout(() => resolve([
        { id: 1, title: "Post 1" },
        { id: 2, title: "Post 2" }
    ]), 500);
});

// async/awaitを使った実装
async function getUserWithPosts(userId) {
    const user = await fetchUser(userId);
    console.log("ユーザー取得:", user.name);

    const posts = await fetchPosts(userId);
    console.log("投稿取得:", posts.length, "件");

    return { user, posts };
}

// 呼び出し
getUserWithPosts(1).then(result => {
    console.log("結果:", result);
});
```

### try-catch でエラーハンドリング

```javascript
async function fetchDataSafely() {
    try {
        const response = await fetch("https://api.example.com/data");

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();
        console.log("データ取得成功:", data);
        return data;

    } catch (error) {
        console.error("エラー発生:", error.message);
        // エラー時のフォールバック値を返す
        return null;

    } finally {
        console.log("処理完了");
    }
}
```

### 並列実行とawait

```javascript
// ❌ 直列実行（遅い）
async function fetchSequential() {
    const user = await fetchUser();       // 500ms待機
    const posts = await fetchPosts();     // さらに500ms待機
    const comments = await fetchComments(); // さらに500ms待機
    return { user, posts, comments };
    // 合計: 約1500ms
}

// ✅ 並列実行（速い）
async function fetchParallel() {
    const [user, posts, comments] = await Promise.all([
        fetchUser(),
        fetchPosts(),
        fetchComments()
    ]);
    return { user, posts, comments };
    // 合計: 約500ms（最も遅いものに合わせる）
}
```

## 5. fetch API: HTTPリクエスト

`fetch`はブラウザ標準のHTTPリクエストAPIです。Promiseを返します。

### GETリクエスト

```javascript
// 基本的なGETリクエスト
async function getUsers() {
    try {
        const response = await fetch("https://jsonplaceholder.typicode.com/users");

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const users = await response.json();
        console.log("ユーザー一覧:", users);
        return users;

    } catch (error) {
        console.error("取得エラー:", error.message);
        return [];
    }
}

getUsers();
```

### POSTリクエスト

```javascript
async function createUser(userData) {
    try {
        const response = await fetch("https://jsonplaceholder.typicode.com/users", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(userData)
        });

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const createdUser = await response.json();
        console.log("作成されたユーザー:", createdUser);
        return createdUser;

    } catch (error) {
        console.error("作成エラー:", error.message);
        return null;
    }
}

// 使用例
createUser({
    name: "John Doe",
    email: "john@example.com"
});
```

### PUT/DELETE リクエスト

```javascript
// PUTリクエスト（更新）
async function updateUser(userId, updateData) {
    const response = await fetch(`https://api.example.com/users/${userId}`, {
        method: "PUT",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(updateData)
    });
    return response.json();
}

// DELETEリクエスト（削除）
async function deleteUser(userId) {
    const response = await fetch(`https://api.example.com/users/${userId}`, {
        method: "DELETE"
    });
    return response.ok;
}
```

### 実践的なAPIクライアント

```javascript
// 再利用可能なAPIクライアント
const api = {
    baseURL: "https://jsonplaceholder.typicode.com",

    async request(endpoint, options = {}) {
        const url = `${this.baseURL}${endpoint}`;
        const config = {
            headers: {
                "Content-Type": "application/json",
                ...options.headers
            },
            ...options
        };

        try {
            const response = await fetch(url, config);

            if (!response.ok) {
                const error = new Error(`HTTP ${response.status}`);
                error.status = response.status;
                throw error;
            }

            return await response.json();

        } catch (error) {
            console.error(`API Error (${endpoint}):`, error.message);
            throw error;
        }
    },

    // 便利メソッド
    get(endpoint) {
        return this.request(endpoint);
    },

    post(endpoint, data) {
        return this.request(endpoint, {
            method: "POST",
            body: JSON.stringify(data)
        });
    },

    put(endpoint, data) {
        return this.request(endpoint, {
            method: "PUT",
            body: JSON.stringify(data)
        });
    },

    delete(endpoint) {
        return this.request(endpoint, { method: "DELETE" });
    }
};

// 使用例
async function main() {
    // ユーザー一覧取得
    const users = await api.get("/users");
    console.log("ユーザー数:", users.length);

    // 新規ユーザー作成
    const newUser = await api.post("/users", {
        name: "Test User",
        email: "test@example.com"
    });
    console.log("作成したユーザー:", newUser);
}

main();
```

## 6. よくあるエラーパターンと対処法

### エラー1: awaitをasync関数外で使用

```javascript
// ❌ エラー: await is only valid in async functions
const data = await fetch("/api/data");

// ✅ 正しい方法1: async関数内で使用
async function getData() {
    const data = await fetch("/api/data");
    return data.json();
}

// ✅ 正しい方法2: 即時実行関数
(async () => {
    const data = await fetch("/api/data");
    console.log(await data.json());
})();

// ✅ 正しい方法3: thenを使用
fetch("/api/data")
    .then(response => response.json())
    .then(data => console.log(data));
```

### エラー2: try-catchの忘れ

```javascript
// ❌ エラーハンドリングなし（クラッシュの可能性）
async function fetchUser(id) {
    const response = await fetch(`/api/users/${id}`);
    return response.json();
}

// ✅ try-catchでエラーハンドリング
async function fetchUser(id) {
    try {
        const response = await fetch(`/api/users/${id}`);
        if (!response.ok) throw new Error("User not found");
        return response.json();
    } catch (error) {
        console.error("Error fetching user:", error);
        return null;
    }
}
```

### エラー3: response.json()の二重呼び出し

```javascript
// ❌ エラー: bodyは一度しか読めない
const response = await fetch("/api/data");
const data1 = await response.json();
const data2 = await response.json();  // エラー！

// ✅ 一度取得したデータを再利用
const response = await fetch("/api/data");
const data = await response.json();
console.log(data);
console.log(data);  // OK
```

### エラー4: ネットワークエラーの未処理

```javascript
// ❌ ネットワークエラーを想定していない
async function fetchData() {
    const response = await fetch("/api/data");
    return response.json();
}

// ✅ ネットワークエラーも含めてハンドリング
async function fetchData() {
    try {
        const response = await fetch("/api/data");

        if (!response.ok) {
            throw new Error(`Server error: ${response.status}`);
        }

        return await response.json();

    } catch (error) {
        if (error.name === "TypeError") {
            // ネットワークエラー（オフライン等）
            console.error("Network error:", error.message);
        } else {
            // その他のエラー
            console.error("Fetch error:", error.message);
        }
        throw error;
    }
}
```

## 7. 実践演習

### 演習1: 基本的なasync/await

以下の関数を実装して、ユーザー情報を取得してください。

```javascript
// JSONPlaceholderのAPIを使用
// GET https://jsonplaceholder.typicode.com/users/1

async function getUser(userId) {
    // ここに実装
}

// テスト
getUser(1).then(user => console.log(user.name));  // "Leanne Graham"
```

<details>
<summary>解答例</summary>

```javascript
async function getUser(userId) {
    try {
        const response = await fetch(
            `https://jsonplaceholder.typicode.com/users/${userId}`
        );

        if (!response.ok) {
            throw new Error(`User not found: ${response.status}`);
        }

        return await response.json();

    } catch (error) {
        console.error("Error:", error.message);
        return null;
    }
}
```

</details>

### 演習2: 複数APIの並列呼び出し

ユーザーとその投稿を並列に取得する関数を実装してください。

```javascript
async function getUserWithPosts(userId) {
    // ここに実装
    // Promise.allを使って並列に取得
}

// テスト
getUserWithPosts(1).then(result => {
    console.log("User:", result.user.name);
    console.log("Posts:", result.posts.length);
});
```

<details>
<summary>解答例</summary>

```javascript
async function getUserWithPosts(userId) {
    try {
        const [user, posts] = await Promise.all([
            fetch(`https://jsonplaceholder.typicode.com/users/${userId}`)
                .then(res => res.json()),
            fetch(`https://jsonplaceholder.typicode.com/posts?userId=${userId}`)
                .then(res => res.json())
        ]);

        return { user, posts };

    } catch (error) {
        console.error("Error:", error.message);
        return { user: null, posts: [] };
    }
}
```

</details>

### 演習3: ローディング状態の管理

データ取得中のローディング状態を管理する関数を実装してください。

```javascript
async function fetchWithLoading(url) {
    // isLoading, data, error を返す
    // ここに実装
}

// 使用例
const result = await fetchWithLoading("https://jsonplaceholder.typicode.com/users");
console.log(result);  // { isLoading: false, data: [...], error: null }
```

<details>
<summary>解答例</summary>

```javascript
async function fetchWithLoading(url) {
    const state = {
        isLoading: true,
        data: null,
        error: null
    };

    try {
        const response = await fetch(url);

        if (!response.ok) {
            throw new Error(`HTTP error: ${response.status}`);
        }

        state.data = await response.json();

    } catch (error) {
        state.error = error.message;

    } finally {
        state.isLoading = false;
    }

    return state;
}

// 使用例
(async () => {
    const result = await fetchWithLoading(
        "https://jsonplaceholder.typicode.com/users"
    );
    console.log(result);
    // { isLoading: false, data: [...], error: null }
})();
```

</details>

## まとめ

| 概念 | 説明 |
|------|------|
| Promise | 非同期処理の結果を表すオブジェクト |
| async | 関数をPromiseを返す非同期関数にする |
| await | Promiseの完了を待つ（async関数内でのみ使用可） |
| fetch | HTTPリクエストを送信するAPI |
| try-catch | エラーハンドリング |
| Promise.all | 複数のPromiseを並列実行 |

### ベストプラクティス

1. **必ずエラーハンドリングを行う**（try-catch）
2. **独立した処理はPromise.allで並列化**
3. **response.okでHTTPステータスをチェック**
4. **ネットワークエラーも考慮する**

## 次のステップ

次のチュートリアルでは、DOM操作とイベント処理を学びます：
- [DOM操作とイベント処理チュートリアル](04_dom_events.md)

## 参考リソース

- [MDN Promise](https://developer.mozilla.org/ja/docs/Web/JavaScript/Reference/Global_Objects/Promise)
- [MDN async/await](https://developer.mozilla.org/ja/docs/Learn/JavaScript/Asynchronous/Promises)
- [MDN fetch API](https://developer.mozilla.org/ja/docs/Web/API/Fetch_API)
- [JavaScript.info 非同期処理](https://ja.javascript.info/async)
