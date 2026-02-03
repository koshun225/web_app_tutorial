# Canvasインタラクティブ描画チュートリアル

## 学習目標

- マウスイベント（mousedown, mousemove, mouseup）を使った描画を実装できる
- getBoundingClientRect()でCanvas座標を正しく取得できる
- 自由曲線（フリーハンド）描画機能を実装できる
- タッチイベントでモバイル対応できる
- 描画ツールの切り替え機能を実装できる

## 前提知識

- [Canvas基本セットアップと図形描画チュートリアル](01_canvas_basics.md)を完了していること
- [DOM操作とイベント処理チュートリアル](../04_javascript/04_dom_events.md)を完了していること

## 1. マウスイベントの基礎

Canvasでインタラクティブな描画を行うには、マウスイベントを使用します。

### 主要なマウスイベント

| イベント | 発火タイミング |
|----------|----------------|
| mousedown | マウスボタンを押した時 |
| mousemove | マウスを動かした時 |
| mouseup | マウスボタンを離した時 |
| mouseenter | Canvas領域に入った時 |
| mouseleave | Canvas領域から出た時 |

### イベント登録の基本

```javascript
const canvas = document.querySelector("#myCanvas");
const ctx = canvas.getContext("2d");

canvas.addEventListener("mousedown", (event) => {
    console.log("マウスボタンが押されました");
});

canvas.addEventListener("mousemove", (event) => {
    console.log("マウスが動いています");
});

canvas.addEventListener("mouseup", (event) => {
    console.log("マウスボタンが離されました");
});
```

## 2. Canvas座標の取得

マウスイベントから取得できる座標は画面全体に対する座標のため、Canvas内の座標に変換する必要があります。

### getBoundingClientRect()を使用した座標変換

```javascript
function getCanvasCoordinates(canvas, event) {
    // Canvasの位置とサイズを取得
    const rect = canvas.getBoundingClientRect();

    // マウス位置からCanvasの左上位置を引く
    const x = event.clientX - rect.left;
    const y = event.clientY - rect.top;

    return { x, y };
}

canvas.addEventListener("mousemove", (event) => {
    const pos = getCanvasCoordinates(canvas, event);
    console.log(`Canvas座標: (${pos.x}, ${pos.y})`);
});
```

### なぜ座標変換が必要か

```javascript
// event.clientX/Yはブラウザウィンドウ全体に対する座標
// event.offsetX/Yも使えるが、ブラウザ互換性のためrect方式が確実

// ❌ 直接使うとCanvasの位置がずれる場合に不正確
canvas.addEventListener("click", (event) => {
    ctx.fillRect(event.clientX, event.clientY, 10, 10);  // ずれる可能性
});

// ✅ getBoundingClientRectで正確な座標を取得
canvas.addEventListener("click", (event) => {
    const rect = canvas.getBoundingClientRect();
    const x = event.clientX - rect.left;
    const y = event.clientY - rect.top;
    ctx.fillRect(x, y, 10, 10);  // 正確
});
```

### CSSスケーリング時の対応

```javascript
// CanvasがCSSでスケーリングされている場合の対応
function getCanvasCoordinates(canvas, event) {
    const rect = canvas.getBoundingClientRect();

    // CSSサイズと実際のCanvasサイズの比率を計算
    const scaleX = canvas.width / rect.width;
    const scaleY = canvas.height / rect.height;

    // スケーリングを考慮した座標を返す
    return {
        x: (event.clientX - rect.left) * scaleX,
        y: (event.clientY - rect.top) * scaleY
    };
}
```

## 3. 自由曲線（フリーハンド）描画の実装

ペンツールのような自由な線を描画する機能を実装します。

### 基本的な実装

```javascript
const canvas = document.querySelector("#myCanvas");
const ctx = canvas.getContext("2d");

// 描画状態を管理
let isDrawing = false;
let lastX = 0;
let lastY = 0;

// 座標取得関数
function getPos(event) {
    const rect = canvas.getBoundingClientRect();
    return {
        x: event.clientX - rect.left,
        y: event.clientY - rect.top
    };
}

// 描画開始
canvas.addEventListener("mousedown", (event) => {
    isDrawing = true;
    const pos = getPos(event);
    lastX = pos.x;
    lastY = pos.y;
});

// 描画中
canvas.addEventListener("mousemove", (event) => {
    if (!isDrawing) return;

    const pos = getPos(event);

    ctx.beginPath();
    ctx.moveTo(lastX, lastY);
    ctx.lineTo(pos.x, pos.y);
    ctx.stroke();

    lastX = pos.x;
    lastY = pos.y;
});

// 描画終了
canvas.addEventListener("mouseup", () => {
    isDrawing = false;
});

// Canvas外に出た場合も描画終了
canvas.addEventListener("mouseleave", () => {
    isDrawing = false;
});
```

### 線のスタイル設定

```javascript
// 線のスタイルを設定
ctx.strokeStyle = "#000000";  // 黒色
ctx.lineWidth = 3;            // 線の太さ
ctx.lineCap = "round";        // 線の端を丸くする
ctx.lineJoin = "round";       // 線の結合を丸くする
```

## 4. 描画アプリの完全実装

色や線幅を変更できる描画アプリを作成します。

```html
<!DOCTYPE html>
<html>
<head>
    <title>Canvas描画アプリ</title>
    <style>
        body {
            font-family: sans-serif;
            padding: 20px;
            background: #f5f5f5;
        }
        .container {
            max-width: 820px;
            margin: 0 auto;
        }
        canvas {
            border: 2px solid #333;
            background: white;
            cursor: crosshair;
            display: block;
        }
        .toolbar {
            display: flex;
            gap: 15px;
            align-items: center;
            padding: 15px;
            background: #fff;
            border: 1px solid #ddd;
            border-bottom: none;
        }
        .toolbar label {
            display: flex;
            align-items: center;
            gap: 5px;
        }
        button {
            padding: 8px 16px;
            cursor: pointer;
            background: #3498db;
            color: white;
            border: none;
            border-radius: 4px;
        }
        button:hover {
            background: #2980b9;
        }
        .color-btn {
            width: 30px;
            height: 30px;
            border: 2px solid #ccc;
            border-radius: 4px;
            cursor: pointer;
        }
        .color-btn.active {
            border-color: #333;
            box-shadow: 0 0 5px rgba(0,0,0,0.3);
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Canvas描画アプリ</h1>

        <div class="toolbar">
            <label>
                色:
                <input type="color" id="colorPicker" value="#000000">
            </label>

            <div id="colorPalette">
                <button class="color-btn active" data-color="#000000" style="background: #000000;"></button>
                <button class="color-btn" data-color="#e74c3c" style="background: #e74c3c;"></button>
                <button class="color-btn" data-color="#3498db" style="background: #3498db;"></button>
                <button class="color-btn" data-color="#2ecc71" style="background: #2ecc71;"></button>
                <button class="color-btn" data-color="#f1c40f" style="background: #f1c40f;"></button>
            </div>

            <label>
                太さ:
                <input type="range" id="lineWidth" min="1" max="30" value="3">
                <span id="lineWidthValue">3</span>px
            </label>

            <button id="clearBtn">クリア</button>
        </div>

        <canvas id="drawCanvas" width="800" height="500"></canvas>
    </div>

    <script>
        // Canvas要素とコンテキストを取得
        const canvas = document.querySelector("#drawCanvas");
        const ctx = canvas.getContext("2d");

        // ツールバーの要素を取得
        const colorPicker = document.querySelector("#colorPicker");
        const lineWidthInput = document.querySelector("#lineWidth");
        const lineWidthValue = document.querySelector("#lineWidthValue");
        const colorButtons = document.querySelectorAll(".color-btn");
        const clearBtn = document.querySelector("#clearBtn");

        // 描画状態
        let isDrawing = false;
        let lastX = 0;
        let lastY = 0;

        // 線のスタイル初期設定
        ctx.strokeStyle = "#000000";
        ctx.lineWidth = 3;
        ctx.lineCap = "round";
        ctx.lineJoin = "round";

        // 座標取得関数
        function getPos(event) {
            const rect = canvas.getBoundingClientRect();
            return {
                x: event.clientX - rect.left,
                y: event.clientY - rect.top
            };
        }

        // 描画開始
        canvas.addEventListener("mousedown", (event) => {
            isDrawing = true;
            const pos = getPos(event);
            lastX = pos.x;
            lastY = pos.y;
        });

        // 描画中
        canvas.addEventListener("mousemove", (event) => {
            if (!isDrawing) return;

            const pos = getPos(event);

            ctx.beginPath();
            ctx.moveTo(lastX, lastY);
            ctx.lineTo(pos.x, pos.y);
            ctx.stroke();

            lastX = pos.x;
            lastY = pos.y;
        });

        // 描画終了
        canvas.addEventListener("mouseup", () => {
            isDrawing = false;
        });

        canvas.addEventListener("mouseleave", () => {
            isDrawing = false;
        });

        // 色選択（カラーピッカー）
        colorPicker.addEventListener("input", (event) => {
            ctx.strokeStyle = event.target.value;

            // パレットの選択状態を解除
            colorButtons.forEach(btn => btn.classList.remove("active"));
        });

        // 色選択（パレット）
        colorButtons.forEach(btn => {
            btn.addEventListener("click", () => {
                const color = btn.dataset.color;
                ctx.strokeStyle = color;
                colorPicker.value = color;

                // 選択状態を更新
                colorButtons.forEach(b => b.classList.remove("active"));
                btn.classList.add("active");
            });
        });

        // 線幅変更
        lineWidthInput.addEventListener("input", (event) => {
            ctx.lineWidth = event.target.value;
            lineWidthValue.textContent = event.target.value;
        });

        // キャンバスクリア
        clearBtn.addEventListener("click", () => {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
        });
    </script>
</body>
</html>
```

## 5. タッチイベント対応（モバイル対応）

スマートフォンやタブレットでも描画できるようにします。

### タッチイベントの種類

| イベント | 対応するマウスイベント |
|----------|----------------------|
| touchstart | mousedown |
| touchmove | mousemove |
| touchend | mouseup |

### タッチ座標の取得

```javascript
function getTouchPos(event) {
    const rect = canvas.getBoundingClientRect();
    const touch = event.touches[0];  // 最初のタッチポイント

    return {
        x: touch.clientX - rect.left,
        y: touch.clientY - rect.top
    };
}
```

### マウスとタッチの両対応

```javascript
// 描画状態
let isDrawing = false;
let lastX = 0;
let lastY = 0;

// 座標取得（マウス/タッチ両対応）
function getPos(event) {
    const rect = canvas.getBoundingClientRect();
    let clientX, clientY;

    if (event.touches && event.touches.length > 0) {
        // タッチイベント
        clientX = event.touches[0].clientX;
        clientY = event.touches[0].clientY;
    } else {
        // マウスイベント
        clientX = event.clientX;
        clientY = event.clientY;
    }

    return {
        x: clientX - rect.left,
        y: clientY - rect.top
    };
}

// 描画開始
function startDrawing(event) {
    event.preventDefault();  // タッチ時のスクロールを防止
    isDrawing = true;
    const pos = getPos(event);
    lastX = pos.x;
    lastY = pos.y;
}

// 描画中
function draw(event) {
    if (!isDrawing) return;
    event.preventDefault();

    const pos = getPos(event);

    ctx.beginPath();
    ctx.moveTo(lastX, lastY);
    ctx.lineTo(pos.x, pos.y);
    ctx.stroke();

    lastX = pos.x;
    lastY = pos.y;
}

// 描画終了
function stopDrawing() {
    isDrawing = false;
}

// マウスイベント
canvas.addEventListener("mousedown", startDrawing);
canvas.addEventListener("mousemove", draw);
canvas.addEventListener("mouseup", stopDrawing);
canvas.addEventListener("mouseleave", stopDrawing);

// タッチイベント
canvas.addEventListener("touchstart", startDrawing);
canvas.addEventListener("touchmove", draw);
canvas.addEventListener("touchend", stopDrawing);
```

## 6. 消しゴム機能の実装

描画した線を消す機能を追加します。

### destination-out合成モードを使用

```javascript
let tool = "pen";  // "pen" または "eraser"

function setTool(newTool) {
    tool = newTool;

    if (tool === "eraser") {
        // 消しゴムモード
        ctx.globalCompositeOperation = "destination-out";
        ctx.lineWidth = 20;  // 消しゴムは太めに
    } else {
        // ペンモード
        ctx.globalCompositeOperation = "source-over";
        ctx.lineWidth = lineWidthInput.value;
    }
}
```

### ツールボタンの追加

```html
<button id="penBtn" class="active">ペン</button>
<button id="eraserBtn">消しゴム</button>
```

```javascript
document.querySelector("#penBtn").addEventListener("click", () => {
    setTool("pen");
    document.querySelector("#penBtn").classList.add("active");
    document.querySelector("#eraserBtn").classList.remove("active");
});

document.querySelector("#eraserBtn").addEventListener("click", () => {
    setTool("eraser");
    document.querySelector("#eraserBtn").classList.add("active");
    document.querySelector("#penBtn").classList.remove("active");
});
```

## 7. 図形描画ツールの実装

直線や矩形、円を描画するツールを追加します。

```javascript
let currentTool = "pen";  // "pen", "line", "rect", "circle"
let startX, startY;

// 描画用の一時Canvasを用意（プレビュー用）
const tempCanvas = document.createElement("canvas");
tempCanvas.width = canvas.width;
tempCanvas.height = canvas.height;
const tempCtx = tempCanvas.getContext("2d");

function startDrawing(event) {
    isDrawing = true;
    const pos = getPos(event);
    startX = pos.x;
    startY = pos.y;
    lastX = pos.x;
    lastY = pos.y;
}

function draw(event) {
    if (!isDrawing) return;
    const pos = getPos(event);

    if (currentTool === "pen") {
        // フリーハンド描画
        ctx.beginPath();
        ctx.moveTo(lastX, lastY);
        ctx.lineTo(pos.x, pos.y);
        ctx.stroke();
        lastX = pos.x;
        lastY = pos.y;
    } else {
        // 図形のプレビュー描画
        // メインCanvasをクリアして再描画
        tempCtx.clearRect(0, 0, tempCanvas.width, tempCanvas.height);
        tempCtx.drawImage(canvas, 0, 0);  // 元の状態を保存

        // プレビュー描画
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        ctx.drawImage(tempCanvas, 0, 0);

        drawShape(ctx, startX, startY, pos.x, pos.y);
    }
}

function stopDrawing(event) {
    if (!isDrawing) return;
    isDrawing = false;

    if (currentTool !== "pen") {
        const pos = getPos(event);
        // 最終的な図形を描画
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        ctx.drawImage(tempCanvas, 0, 0);
        drawShape(ctx, startX, startY, pos.x, pos.y);

        // 一時Canvasを更新
        tempCtx.clearRect(0, 0, tempCanvas.width, tempCanvas.height);
        tempCtx.drawImage(canvas, 0, 0);
    }
}

function drawShape(context, x1, y1, x2, y2) {
    context.beginPath();

    switch (currentTool) {
        case "line":
            context.moveTo(x1, y1);
            context.lineTo(x2, y2);
            context.stroke();
            break;

        case "rect":
            const width = x2 - x1;
            const height = y2 - y1;
            context.strokeRect(x1, y1, width, height);
            break;

        case "circle":
            const radius = Math.sqrt(Math.pow(x2 - x1, 2) + Math.pow(y2 - y1, 2));
            context.arc(x1, y1, radius, 0, Math.PI * 2);
            context.stroke();
            break;
    }
}
```

## 8. Undo/Redo機能の実装

描画履歴を保存して元に戻す機能を実装します。

```javascript
// 履歴管理
const history = [];
const redoStack = [];
const MAX_HISTORY = 20;

// 現在の状態を履歴に保存
function saveState() {
    // 履歴が最大数を超えたら古いものを削除
    if (history.length >= MAX_HISTORY) {
        history.shift();
    }

    // 現在のCanvas状態を保存
    history.push(canvas.toDataURL());

    // Redoスタックをクリア
    redoStack.length = 0;
}

// Undo
function undo() {
    if (history.length === 0) return;

    // 現在の状態をRedoスタックに保存
    redoStack.push(canvas.toDataURL());

    // 1つ前の状態を取得
    const previousState = history.pop();

    // Canvasに復元
    restoreState(previousState);
}

// Redo
function redo() {
    if (redoStack.length === 0) return;

    // 現在の状態を履歴に保存
    history.push(canvas.toDataURL());

    // Redoスタックから状態を取得
    const nextState = redoStack.pop();

    // Canvasに復元
    restoreState(nextState);
}

// 状態を復元
function restoreState(dataUrl) {
    const img = new Image();
    img.onload = () => {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        ctx.drawImage(img, 0, 0);
    };
    img.src = dataUrl;
}

// 描画終了時に状態を保存
canvas.addEventListener("mouseup", () => {
    if (isDrawing) {
        saveState();
    }
    isDrawing = false;
});

// キーボードショートカット
document.addEventListener("keydown", (event) => {
    if (event.ctrlKey || event.metaKey) {
        if (event.key === "z") {
            event.preventDefault();
            if (event.shiftKey) {
                redo();  // Ctrl+Shift+Z: Redo
            } else {
                undo();  // Ctrl+Z: Undo
            }
        }
    }
});
```

## 9. 実践演習

### 演習1: 座標表示機能

マウス位置の座標をCanvas上にリアルタイムで表示する機能を実装してください。

<details>
<summary>解答例</summary>

```javascript
const canvas = document.querySelector("#myCanvas");
const ctx = canvas.getContext("2d");

// 座標表示用の変数
let mouseX = 0;
let mouseY = 0;

function getPos(event) {
    const rect = canvas.getBoundingClientRect();
    return {
        x: event.clientX - rect.left,
        y: event.clientY - rect.top
    };
}

canvas.addEventListener("mousemove", (event) => {
    const pos = getPos(event);
    mouseX = Math.round(pos.x);
    mouseY = Math.round(pos.y);

    // Canvasを再描画
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // 十字線を描画
    ctx.strokeStyle = "#ccc";
    ctx.beginPath();
    ctx.moveTo(mouseX, 0);
    ctx.lineTo(mouseX, canvas.height);
    ctx.moveTo(0, mouseY);
    ctx.lineTo(canvas.width, mouseY);
    ctx.stroke();

    // 座標を表示
    ctx.fillStyle = "#333";
    ctx.font = "14px monospace";
    ctx.fillText(`(${mouseX}, ${mouseY})`, mouseX + 10, mouseY - 10);
});
```

</details>

### 演習2: 点描画ツール

クリックした位置に円を描画するツールを実装してください。

<details>
<summary>解答例</summary>

```javascript
const canvas = document.querySelector("#myCanvas");
const ctx = canvas.getContext("2d");

let dotRadius = 10;
let dotColor = "#3498db";

function getPos(event) {
    const rect = canvas.getBoundingClientRect();
    return {
        x: event.clientX - rect.left,
        y: event.clientY - rect.top
    };
}

canvas.addEventListener("click", (event) => {
    const pos = getPos(event);

    ctx.beginPath();
    ctx.arc(pos.x, pos.y, dotRadius, 0, Math.PI * 2);
    ctx.fillStyle = dotColor;
    ctx.fill();
});

// 右クリックで色をランダムに変更
canvas.addEventListener("contextmenu", (event) => {
    event.preventDefault();
    dotColor = `hsl(${Math.random() * 360}, 70%, 50%)`;
});

// ホイールでサイズを変更
canvas.addEventListener("wheel", (event) => {
    event.preventDefault();
    dotRadius += event.deltaY > 0 ? -2 : 2;
    dotRadius = Math.max(2, Math.min(50, dotRadius));  // 2-50の範囲
});
```

</details>

### 演習3: スプレー（エアブラシ）ツール

スプレーのようにランダムな点を散布するツールを実装してください。

<details>
<summary>解答例</summary>

```javascript
const canvas = document.querySelector("#myCanvas");
const ctx = canvas.getContext("2d");

let isDrawing = false;
let sprayDensity = 30;
let sprayRadius = 20;

function getPos(event) {
    const rect = canvas.getBoundingClientRect();
    return {
        x: event.clientX - rect.left,
        y: event.clientY - rect.top
    };
}

function spray(x, y) {
    ctx.fillStyle = "rgba(0, 0, 0, 0.3)";

    for (let i = 0; i < sprayDensity; i++) {
        // ランダムな角度と距離
        const angle = Math.random() * Math.PI * 2;
        const distance = Math.random() * sprayRadius;

        // 極座標から直交座標に変換
        const dotX = x + Math.cos(angle) * distance;
        const dotY = y + Math.sin(angle) * distance;

        ctx.beginPath();
        ctx.arc(dotX, dotY, 1, 0, Math.PI * 2);
        ctx.fill();
    }
}

canvas.addEventListener("mousedown", (event) => {
    isDrawing = true;
    const pos = getPos(event);
    spray(pos.x, pos.y);
});

canvas.addEventListener("mousemove", (event) => {
    if (!isDrawing) return;
    const pos = getPos(event);
    spray(pos.x, pos.y);
});

canvas.addEventListener("mouseup", () => {
    isDrawing = false;
});

canvas.addEventListener("mouseleave", () => {
    isDrawing = false;
});
```

</details>

## まとめ

| 操作 | 方法 |
|------|------|
| Canvas座標取得 | `getBoundingClientRect()` + `event.clientX/Y` |
| 描画開始検知 | `mousedown` / `touchstart` |
| 描画中検知 | `mousemove` / `touchmove` |
| 描画終了検知 | `mouseup` / `touchend` |
| フリーハンド | `moveTo` → `lineTo` を繰り返す |
| 消しゴム | `globalCompositeOperation = "destination-out"` |
| 状態保存 | `canvas.toDataURL()` |
| 状態復元 | `ctx.drawImage(img, 0, 0)` |

### ベストプラクティス

1. **座標変換は必ず行う**（getBoundingClientRectを使用）
2. **isDrawingフラグで描画状態を管理する**
3. **lineCap/lineJoinをroundに設定**（滑らかな線）
4. **mouseleaveでも描画を終了する**
5. **タッチイベントでモバイル対応する**
6. **event.preventDefault()でスクロールを防止**

## 次のステップ

インタラクティブ描画を習得したら、画像操作とエクスポートを学びましょう：
- [Canvas画像操作とエクスポートチュートリアル](03_canvas_image_export.md)

## 参考リソース

- [MDN Mouse Events](https://developer.mozilla.org/ja/docs/Web/API/MouseEvent)
- [MDN Touch Events](https://developer.mozilla.org/ja/docs/Web/API/Touch_events)
- [MDN getBoundingClientRect](https://developer.mozilla.org/ja/docs/Web/API/Element/getBoundingClientRect)
