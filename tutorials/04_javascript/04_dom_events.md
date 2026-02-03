# DOM操作とイベント処理チュートリアル

## 学習目標

- DOMの基本概念を理解する
- querySelectorを使って要素を取得できる
- addEventListenerでイベントを登録できる
- click、input、submitイベントを処理できる
- 要素の作成・追加・削除ができる

## 前提知識

- [ES6+基本構文チュートリアル](01_es6_basics.md)を完了していること
- HTMLの基本的な構造を理解していること

## 1. DOMとは

DOM（Document Object Model）は、HTMLドキュメントをJavaScriptから操作するためのAPIです。HTMLをツリー構造のオブジェクトとして扱います。

```html
<!DOCTYPE html>
<html>
<head>
    <title>DOM Example</title>
</head>
<body>
    <div id="app">
        <h1>Hello World</h1>
        <p class="content">This is a paragraph.</p>
    </div>
</body>
</html>
```

```
document
  └── html
       ├── head
       │    └── title
       │         └── "DOM Example"
       └── body
            └── div#app
                 ├── h1
                 │    └── "Hello World"
                 └── p.content
                      └── "This is a paragraph."
```

## 2. 要素の取得

### querySelector / querySelectorAll

CSSセレクタを使って要素を取得します。最もよく使う方法です。

```javascript
// 単一の要素を取得（最初にマッチしたもの）
const app = document.querySelector("#app");          // IDで取得
const title = document.querySelector("h1");          // タグ名で取得
const content = document.querySelector(".content");  // クラスで取得
const nested = document.querySelector("#app > p");   // 子要素

// 複数の要素を取得（NodeListを返す）
const paragraphs = document.querySelectorAll("p");
const items = document.querySelectorAll(".item");

// NodeListの操作
paragraphs.forEach(p => {
    console.log(p.textContent);
});

// 配列に変換
const itemsArray = Array.from(items);
// または
const itemsArray2 = [...items];
```

### その他の取得メソッド

```javascript
// IDで取得（querySelector("#id")と同等）
const app = document.getElementById("app");

// クラス名で取得（HTMLCollectionを返す）
const items = document.getElementsByClassName("item");

// タグ名で取得（HTMLCollectionを返す）
const divs = document.getElementsByTagName("div");
```

**推奨**: `querySelector`/`querySelectorAll`を使う（CSSセレクタが使えて柔軟）

## 3. 要素の操作

### テキストの取得・設定

```javascript
const title = document.querySelector("h1");

// テキストの取得
console.log(title.textContent);  // "Hello World"

// テキストの設定
title.textContent = "New Title";

// innerHTMLはHTMLタグを解釈する
title.innerHTML = "<span style='color: red'>Red Title</span>";

// textContentはHTMLタグをエスケープする（セキュリティ上推奨）
title.textContent = "<script>alert('XSS')</script>";  // そのまま表示される
```

### 属性の取得・設定

```javascript
const link = document.querySelector("a");

// 属性の取得
const href = link.getAttribute("href");
const target = link.getAttribute("target");

// 属性の設定
link.setAttribute("href", "https://example.com");
link.setAttribute("target", "_blank");

// プロパティとして直接アクセス
link.href = "https://example.com";
link.target = "_blank";
link.id = "main-link";

// 属性の削除
link.removeAttribute("target");

// 属性の存在チェック
if (link.hasAttribute("target")) {
    console.log("target属性があります");
}
```

### クラスの操作

```javascript
const element = document.querySelector(".box");

// クラスの追加
element.classList.add("active");
element.classList.add("highlight", "visible");  // 複数追加

// クラスの削除
element.classList.remove("active");

// クラスの切り替え（あれば削除、なければ追加）
element.classList.toggle("active");

// クラスの存在チェック
if (element.classList.contains("active")) {
    console.log("activeクラスがあります");
}

// クラスの置換
element.classList.replace("old-class", "new-class");
```

### スタイルの操作

```javascript
const box = document.querySelector(".box");

// インラインスタイルの設定
box.style.backgroundColor = "red";
box.style.fontSize = "20px";
box.style.marginTop = "10px";

// ハイフン区切りはキャメルケースに変換
// background-color → backgroundColor
// font-size → fontSize

// 複数のスタイルを一度に設定
box.style.cssText = "color: white; background: blue; padding: 10px;";

// 計算されたスタイルの取得
const computedStyle = window.getComputedStyle(box);
console.log(computedStyle.backgroundColor);
```

## 4. イベント処理

### addEventListener の基本

```javascript
const button = document.querySelector("#myButton");

// クリックイベントを登録
button.addEventListener("click", function(event) {
    console.log("ボタンがクリックされました");
    console.log("クリックされた要素:", event.target);
});

// アロー関数で書く
button.addEventListener("click", (event) => {
    console.log("ボタンがクリックされました");
});

// 名前付き関数を使う（後で削除可能）
function handleClick(event) {
    console.log("クリックされました");
}

button.addEventListener("click", handleClick);

// イベントリスナーの削除
button.removeEventListener("click", handleClick);
```

### clickイベント

```javascript
// HTML
// <button id="counter-btn">カウント: 0</button>

const button = document.querySelector("#counter-btn");
let count = 0;

button.addEventListener("click", () => {
    count++;
    button.textContent = `カウント: ${count}`;
});
```

### inputイベント（リアルタイム入力）

```javascript
// HTML
// <input type="text" id="name-input">
// <p id="preview"></p>

const input = document.querySelector("#name-input");
const preview = document.querySelector("#preview");

// inputイベント: 入力のたびに発火
input.addEventListener("input", (event) => {
    const value = event.target.value;
    preview.textContent = `入力中: ${value}`;
});

// changeイベント: フォーカスが外れた時に発火
input.addEventListener("change", (event) => {
    console.log("入力確定:", event.target.value);
});
```

### submitイベント（フォーム送信）

```javascript
// HTML
// <form id="my-form">
//     <input type="text" name="username" required>
//     <input type="email" name="email" required>
//     <button type="submit">送信</button>
// </form>

const form = document.querySelector("#my-form");

form.addEventListener("submit", (event) => {
    // デフォルトの送信動作を防止（ページリロードを防ぐ）
    event.preventDefault();

    // フォームデータの取得
    const formData = new FormData(form);
    const data = {
        username: formData.get("username"),
        email: formData.get("email")
    };

    console.log("送信データ:", data);

    // APIに送信（例）
    // fetch("/api/submit", {
    //     method: "POST",
    //     body: JSON.stringify(data)
    // });
});
```

### その他のよく使うイベント

```javascript
// マウスイベント
element.addEventListener("mouseenter", () => console.log("マウスが入った"));
element.addEventListener("mouseleave", () => console.log("マウスが出た"));
element.addEventListener("dblclick", () => console.log("ダブルクリック"));

// キーボードイベント
document.addEventListener("keydown", (event) => {
    console.log("押されたキー:", event.key);
    if (event.key === "Enter") {
        console.log("Enterキーが押されました");
    }
    if (event.ctrlKey && event.key === "s") {
        event.preventDefault();  // ブラウザの保存ダイアログを防止
        console.log("Ctrl+Sが押されました");
    }
});

// スクロールイベント
window.addEventListener("scroll", () => {
    console.log("スクロール位置:", window.scrollY);
});

// ページ読み込み完了
window.addEventListener("DOMContentLoaded", () => {
    console.log("DOM読み込み完了");
});

window.addEventListener("load", () => {
    console.log("全リソース読み込み完了");
});
```

## 5. イベントの伝播

### バブリングとキャプチャリング

```html
<div id="outer">
    <div id="inner">
        <button id="btn">Click</button>
    </div>
</div>
```

```javascript
// イベントは子から親へ伝播する（バブリング）
document.querySelector("#outer").addEventListener("click", () => {
    console.log("outer clicked");
});

document.querySelector("#inner").addEventListener("click", () => {
    console.log("inner clicked");
});

document.querySelector("#btn").addEventListener("click", () => {
    console.log("button clicked");
});

// ボタンをクリックすると:
// "button clicked"
// "inner clicked"
// "outer clicked"
```

### 伝播を止める

```javascript
document.querySelector("#btn").addEventListener("click", (event) => {
    event.stopPropagation();  // 親要素への伝播を止める
    console.log("button clicked");
});

// ボタンをクリックすると:
// "button clicked" のみ
```

### イベント委譲（Event Delegation）

動的に追加される要素にもイベントを適用するテクニックです。

```html
<ul id="todo-list">
    <li>タスク1</li>
    <li>タスク2</li>
    <li>タスク3</li>
</ul>
```

```javascript
// ❌ 各要素にイベントを登録（動的に追加した要素には効かない）
document.querySelectorAll("#todo-list li").forEach(li => {
    li.addEventListener("click", () => {
        console.log("クリック:", li.textContent);
    });
});

// ✅ 親要素でイベントを受け取る（イベント委譲）
document.querySelector("#todo-list").addEventListener("click", (event) => {
    if (event.target.tagName === "LI") {
        console.log("クリック:", event.target.textContent);
    }
});

// 後から追加した要素もクリックイベントが動作する
const newItem = document.createElement("li");
newItem.textContent = "タスク4";
document.querySelector("#todo-list").appendChild(newItem);
```

## 6. 要素の作成・追加・削除

### 要素の作成と追加

```javascript
// 要素の作成
const newDiv = document.createElement("div");
newDiv.id = "new-element";
newDiv.className = "box";
newDiv.textContent = "新しい要素";

// スタイルの設定
newDiv.style.backgroundColor = "lightblue";
newDiv.style.padding = "10px";

// 親要素に追加
const container = document.querySelector("#container");
container.appendChild(newDiv);  // 末尾に追加

// 特定の位置に追加
const firstChild = container.firstElementChild;
container.insertBefore(newDiv, firstChild);  // 最初に追加
```

### 複数要素の効率的な追加

```javascript
// ❌ 非効率（毎回DOMが更新される）
const list = document.querySelector("#list");
for (let i = 0; i < 100; i++) {
    const li = document.createElement("li");
    li.textContent = `Item ${i}`;
    list.appendChild(li);
}

// ✅ DocumentFragmentを使う（1回のDOM更新で済む）
const fragment = document.createDocumentFragment();
for (let i = 0; i < 100; i++) {
    const li = document.createElement("li");
    li.textContent = `Item ${i}`;
    fragment.appendChild(li);
}
list.appendChild(fragment);

// ✅ innerHTMLを使う（文字列からHTML生成）
const items = Array.from({ length: 100 }, (_, i) =>
    `<li>Item ${i}</li>`
).join("");
list.innerHTML = items;
```

### 要素の削除

```javascript
// 要素を取得
const element = document.querySelector("#target");

// 削除方法1: remove()
element.remove();

// 削除方法2: 親からremoveChild()
element.parentNode.removeChild(element);

// 全ての子要素を削除
const container = document.querySelector("#container");
container.innerHTML = "";

// または
while (container.firstChild) {
    container.removeChild(container.firstChild);
}
```

## 7. 実践例: Todoリスト

HTMLとJavaScriptを組み合わせたTodoリストの実装例です。

```html
<!DOCTYPE html>
<html>
<head>
    <title>Todo List</title>
    <style>
        .done { text-decoration: line-through; color: gray; }
        .todo-item { cursor: pointer; padding: 5px; }
        .todo-item:hover { background-color: #f0f0f0; }
        .delete-btn { margin-left: 10px; color: red; cursor: pointer; }
    </style>
</head>
<body>
    <h1>Todo List</h1>
    <form id="todo-form">
        <input type="text" id="todo-input" placeholder="タスクを入力" required>
        <button type="submit">追加</button>
    </form>
    <ul id="todo-list"></ul>

    <script>
        // DOM要素の取得
        const form = document.querySelector("#todo-form");
        const input = document.querySelector("#todo-input");
        const list = document.querySelector("#todo-list");

        // Todoを追加する関数
        function addTodo(text) {
            // li要素を作成
            const li = document.createElement("li");
            li.className = "todo-item";

            // テキストを設定
            const textSpan = document.createElement("span");
            textSpan.textContent = text;
            li.appendChild(textSpan);

            // 削除ボタンを追加
            const deleteBtn = document.createElement("span");
            deleteBtn.textContent = "×";
            deleteBtn.className = "delete-btn";
            li.appendChild(deleteBtn);

            // リストに追加
            list.appendChild(li);
        }

        // フォーム送信イベント
        form.addEventListener("submit", (event) => {
            event.preventDefault();
            const text = input.value.trim();
            if (text) {
                addTodo(text);
                input.value = "";
                input.focus();
            }
        });

        // リストのクリックイベント（イベント委譲）
        list.addEventListener("click", (event) => {
            const target = event.target;

            // 削除ボタンがクリックされた場合
            if (target.classList.contains("delete-btn")) {
                target.parentElement.remove();
                return;
            }

            // テキストがクリックされた場合（完了切り替え）
            if (target.tagName === "SPAN" && !target.classList.contains("delete-btn")) {
                target.classList.toggle("done");
            }
        });
    </script>
</body>
</html>
```

## 8. 実践演習

### 演習1: カウンターアプリ

「+」と「-」ボタンでカウントを増減するアプリを実装してください。

```html
<div id="counter-app">
    <button id="decrement">-</button>
    <span id="count">0</span>
    <button id="increment">+</button>
</div>
```

<details>
<summary>解答例</summary>

```javascript
const countDisplay = document.querySelector("#count");
const incrementBtn = document.querySelector("#increment");
const decrementBtn = document.querySelector("#decrement");
let count = 0;

incrementBtn.addEventListener("click", () => {
    count++;
    countDisplay.textContent = count;
});

decrementBtn.addEventListener("click", () => {
    count--;
    countDisplay.textContent = count;
});
```

</details>

### 演習2: 検索フィルター

入力に応じてリストをフィルタリングする機能を実装してください。

```html
<input type="text" id="search-input" placeholder="検索...">
<ul id="item-list">
    <li>Apple</li>
    <li>Banana</li>
    <li>Cherry</li>
    <li>Date</li>
    <li>Elderberry</li>
</ul>
```

<details>
<summary>解答例</summary>

```javascript
const searchInput = document.querySelector("#search-input");
const items = document.querySelectorAll("#item-list li");

searchInput.addEventListener("input", (event) => {
    const query = event.target.value.toLowerCase();

    items.forEach(item => {
        const text = item.textContent.toLowerCase();
        if (text.includes(query)) {
            item.style.display = "";  // 表示
        } else {
            item.style.display = "none";  // 非表示
        }
    });
});
```

</details>

### 演習3: タブ切り替え

クリックでタブを切り替えるUIを実装してください。

```html
<div class="tabs">
    <button class="tab-btn active" data-tab="tab1">Tab 1</button>
    <button class="tab-btn" data-tab="tab2">Tab 2</button>
    <button class="tab-btn" data-tab="tab3">Tab 3</button>
</div>
<div class="tab-content">
    <div id="tab1" class="tab-pane active">Content 1</div>
    <div id="tab2" class="tab-pane">Content 2</div>
    <div id="tab3" class="tab-pane">Content 3</div>
</div>

<style>
    .tab-pane { display: none; }
    .tab-pane.active { display: block; }
    .tab-btn.active { font-weight: bold; }
</style>
```

<details>
<summary>解答例</summary>

```javascript
const tabButtons = document.querySelectorAll(".tab-btn");
const tabPanes = document.querySelectorAll(".tab-pane");

tabButtons.forEach(button => {
    button.addEventListener("click", () => {
        // 全てのボタンからactiveを削除
        tabButtons.forEach(btn => btn.classList.remove("active"));
        // クリックされたボタンにactiveを追加
        button.classList.add("active");

        // 全てのペインからactiveを削除
        tabPanes.forEach(pane => pane.classList.remove("active"));
        // 対応するペインにactiveを追加
        const tabId = button.dataset.tab;
        document.querySelector(`#${tabId}`).classList.add("active");
    });
});
```

</details>

## まとめ

| 操作 | メソッド |
|------|---------|
| 要素取得（単一） | `querySelector(selector)` |
| 要素取得（複数） | `querySelectorAll(selector)` |
| テキスト設定 | `element.textContent = "text"` |
| クラス操作 | `element.classList.add/remove/toggle()` |
| イベント登録 | `addEventListener("event", handler)` |
| 要素作成 | `document.createElement("tag")` |
| 要素追加 | `parent.appendChild(element)` |
| 要素削除 | `element.remove()` |

### ベストプラクティス

1. **querySelectorを使う**（柔軟性が高い）
2. **イベント委譲を活用する**（動的な要素に対応）
3. **textContentを使う**（XSS対策）
4. **DOMContentLoadedで初期化する**

## 次のステップ

JavaScript基礎を習得したら、Canvas APIを学びましょう：
- [Canvas基本セットアップと図形描画チュートリアル](../05_canvas/01_canvas_basics.md)

または、Reactに進むこともできます：
- [React入門：プロジェクトセットアップチュートリアル](../06_react/01_react_setup.md)

## 参考リソース

- [MDN DOM](https://developer.mozilla.org/ja/docs/Web/API/Document_Object_Model)
- [MDN Event Reference](https://developer.mozilla.org/ja/docs/Web/Events)
- [JavaScript.info DOM](https://ja.javascript.info/document)
