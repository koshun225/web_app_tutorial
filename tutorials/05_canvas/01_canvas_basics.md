# Canvas基本セットアップと図形描画チュートリアル

## 学習目標

- HTML Canvas要素の基本的なセットアップ方法を理解する
- getContext('2d')を使って描画コンテキストを取得できる
- 基本図形（矩形、円、線）を描画できる
- fillStyleとstrokeStyleで色を設定できる
- 座標系とパスの概念を理解する

## 前提知識

- [DOM操作とイベント処理チュートリアル](../04_javascript/04_dom_events.md)を完了していること
- HTMLの基本的な構造を理解していること

## 1. Canvas要素とは

Canvas（キャンバス）は、HTML5で導入されたJavaScriptで図形を描画するための要素です。ゲーム、グラフ、画像編集など、動的なグラフィック表現に使用されます。

### Canvasの特徴

| 特徴 | 説明 |
|------|------|
| ピクセルベース | ビットマップ（ラスター）画像として描画 |
| JavaScript制御 | 全ての描画操作をJavaScriptで行う |
| 即時モード | 描画後は図形の情報を保持しない |
| 高速 | GPUアクセラレーション対応で高速描画 |

## 2. Canvas要素のセットアップ

### 基本的なHTMLとJavaScript

```html
<!DOCTYPE html>
<html>
<head>
    <title>Canvas基礎</title>
    <style>
        /* Canvasにボーダーを付けて見やすくする */
        canvas {
            border: 1px solid #333;
        }
    </style>
</head>
<body>
    <!-- Canvas要素の作成 -->
    <!-- width と height は属性で指定（CSSではなく） -->
    <canvas id="myCanvas" width="800" height="600"></canvas>

    <script>
        // 1. Canvas要素を取得
        const canvas = document.querySelector("#myCanvas");

        // 2. 2D描画コンテキストを取得
        const ctx = canvas.getContext("2d");

        // これでctxを使って描画できる
        console.log("Canvas準備完了:", canvas.width, "x", canvas.height);
    </script>
</body>
</html>
```

### 重要なポイント

```javascript
// Canvas要素の取得
const canvas = document.querySelector("#myCanvas");

// 描画コンテキストの取得
// "2d" は2次元描画用（他に "webgl" などがある）
const ctx = canvas.getContext("2d");

// Canvasのサイズ
console.log(canvas.width);   // 800（ピクセル）
console.log(canvas.height);  // 600（ピクセル）
```

### サイズ設定の注意点

```html
<!-- ❌ CSSでサイズを指定すると画像が引き伸ばされる -->
<canvas id="bad" style="width: 800px; height: 600px;"></canvas>

<!-- ✅ width/height属性で指定する -->
<canvas id="good" width="800" height="600"></canvas>
```

```javascript
// JavaScriptでサイズを変更する場合
canvas.width = 1024;
canvas.height = 768;
// 注意: サイズ変更でCanvas内容はクリアされる
```

## 3. 座標系

Canvasの座標系は左上が原点(0, 0)で、右と下に向かって値が増加します。

```
(0,0) ────────────────► X軸
  │
  │
  │    (100, 50)
  │         ●
  │
  │
  ▼ Y軸
```

```javascript
// 座標の例
const x = 100;  // 左から100ピクセル
const y = 50;   // 上から50ピクセル
```

## 4. 矩形（四角形）の描画

矩形は最もよく使う図形で、3つのメソッドがあります。

### fillRect - 塗りつぶし矩形

```javascript
// fillRect(x, y, width, height)
// 指定位置に塗りつぶした矩形を描画

// 塗りつぶしの色を設定
ctx.fillStyle = "blue";

// (50, 50)の位置に100x80の青い矩形を描画
ctx.fillRect(50, 50, 100, 80);
```

### strokeRect - 枠線矩形

```javascript
// strokeRect(x, y, width, height)
// 指定位置に枠線のみの矩形を描画

// 枠線の色を設定
ctx.strokeStyle = "red";

// 枠線の太さを設定
ctx.lineWidth = 3;

// (200, 50)の位置に100x80の赤枠矩形を描画
ctx.strokeRect(200, 50, 100, 80);
```

### clearRect - 矩形領域のクリア

```javascript
// clearRect(x, y, width, height)
// 指定領域を透明にする（消しゴム）

// 一部を消去
ctx.clearRect(60, 60, 30, 30);

// Canvas全体をクリア
ctx.clearRect(0, 0, canvas.width, canvas.height);
```

### 矩形描画の実践例

```javascript
// Canvas要素を取得
const canvas = document.querySelector("#myCanvas");
const ctx = canvas.getContext("2d");

// 青い塗りつぶし矩形
ctx.fillStyle = "#3498db";
ctx.fillRect(50, 50, 150, 100);

// 赤い枠線矩形
ctx.strokeStyle = "#e74c3c";
ctx.lineWidth = 4;
ctx.strokeRect(250, 50, 150, 100);

// 緑の塗りつぶし＋黒枠矩形
ctx.fillStyle = "#2ecc71";
ctx.strokeStyle = "#2c3e50";
ctx.lineWidth = 2;
ctx.fillRect(450, 50, 150, 100);
ctx.strokeRect(450, 50, 150, 100);
```

## 5. パスを使った描画

矩形以外の図形はパス（Path）を使って描画します。パスは一連の点を結んだ線です。

### パスの基本手順

```javascript
// 1. パスを開始
ctx.beginPath();

// 2. パスを構築（点を追加）
ctx.moveTo(100, 100);  // 開始点に移動
ctx.lineTo(200, 100);  // 線を引く
ctx.lineTo(150, 50);   // 次の点へ線を引く

// 3. パスを閉じる（オプション）
ctx.closePath();  // 最後の点から開始点に線を引く

// 4. 描画を実行
ctx.stroke();  // 線を描画
// または
ctx.fill();    // 塗りつぶし
```

### 三角形の描画

```javascript
// 三角形を描画
ctx.beginPath();
ctx.moveTo(300, 150);  // 頂点
ctx.lineTo(250, 250);  // 左下
ctx.lineTo(350, 250);  // 右下
ctx.closePath();       // パスを閉じる

// 塗りつぶし
ctx.fillStyle = "orange";
ctx.fill();

// 枠線
ctx.strokeStyle = "black";
ctx.lineWidth = 2;
ctx.stroke();
```

## 6. 円と円弧の描画

円弧は`arc`メソッドで描画します。

### arc メソッド

```javascript
// arc(x, y, radius, startAngle, endAngle, counterclockwise)
// x, y: 中心座標
// radius: 半径
// startAngle, endAngle: 開始角度と終了角度（ラジアン）
// counterclockwise: 反時計回りかどうか（省略可、デフォルトfalse）
```

### 円の描画

```javascript
// 完全な円（0から2πラジアン）
ctx.beginPath();
ctx.arc(150, 150, 50, 0, Math.PI * 2);

ctx.fillStyle = "purple";
ctx.fill();

ctx.strokeStyle = "black";
ctx.lineWidth = 2;
ctx.stroke();
```

### 半円と円弧

```javascript
// 半円（上半分）
ctx.beginPath();
ctx.arc(300, 150, 50, Math.PI, 0);  // πから0まで
ctx.closePath();
ctx.fillStyle = "cyan";
ctx.fill();

// 円弧（パイの一切れ）
ctx.beginPath();
ctx.moveTo(450, 150);  // 中心に移動
ctx.arc(450, 150, 50, 0, Math.PI / 2);  // 0から90度
ctx.closePath();
ctx.fillStyle = "yellow";
ctx.fill();
ctx.stroke();
```

### 角度の単位変換

```javascript
// 度数法からラジアンに変換
function degreesToRadians(degrees) {
    return degrees * Math.PI / 180;
}

// 例: 45度 → 0.785ラジアン
const angle45 = degreesToRadians(45);

// 90度の円弧
ctx.beginPath();
ctx.arc(150, 300, 50, degreesToRadians(0), degreesToRadians(90));
ctx.stroke();
```

## 7. 線の描画

### 直線

```javascript
ctx.beginPath();
ctx.moveTo(50, 400);   // 開始点
ctx.lineTo(200, 450);  // 終了点
ctx.stroke();
```

### 連続した線

```javascript
ctx.beginPath();
ctx.moveTo(250, 400);
ctx.lineTo(300, 450);
ctx.lineTo(350, 420);
ctx.lineTo(400, 480);
ctx.lineTo(450, 400);
ctx.stroke();
```

### 線のスタイル

```javascript
// 線の太さ
ctx.lineWidth = 5;

// 線の終端スタイル
ctx.lineCap = "round";  // "butt"(デフォルト), "round", "square"

// 線の結合スタイル
ctx.lineJoin = "round";  // "miter"(デフォルト), "round", "bevel"

// 点線
ctx.setLineDash([10, 5]);  // [線の長さ, 隙間の長さ]

// 点線をリセット
ctx.setLineDash([]);
```

## 8. 色とスタイル

### fillStyle と strokeStyle

```javascript
// 色の指定方法

// 色名
ctx.fillStyle = "red";
ctx.fillStyle = "blue";

// 16進数
ctx.fillStyle = "#FF0000";
ctx.fillStyle = "#3498db";

// RGB
ctx.fillStyle = "rgb(255, 0, 0)";

// RGBA（透明度付き）
ctx.fillStyle = "rgba(255, 0, 0, 0.5)";  // 50%透明な赤

// strokeStyleも同様
ctx.strokeStyle = "rgba(0, 0, 255, 0.7)";
```

### グラデーション

```javascript
// 線形グラデーション
const linearGrad = ctx.createLinearGradient(0, 0, 200, 0);
linearGrad.addColorStop(0, "red");
linearGrad.addColorStop(0.5, "yellow");
linearGrad.addColorStop(1, "green");

ctx.fillStyle = linearGrad;
ctx.fillRect(50, 500, 200, 50);

// 円形グラデーション
const radialGrad = ctx.createRadialGradient(350, 525, 10, 350, 525, 60);
radialGrad.addColorStop(0, "white");
radialGrad.addColorStop(1, "blue");

ctx.fillStyle = radialGrad;
ctx.beginPath();
ctx.arc(350, 525, 60, 0, Math.PI * 2);
ctx.fill();
```

## 9. テキストの描画

```javascript
// フォント設定（CSSと同じ形式）
ctx.font = "24px Arial";

// テキストの配置
ctx.textAlign = "center";     // "left", "center", "right"
ctx.textBaseline = "middle";  // "top", "middle", "bottom"

// 塗りつぶしテキスト
ctx.fillStyle = "black";
ctx.fillText("Hello Canvas!", 400, 300);

// 枠線テキスト
ctx.strokeStyle = "blue";
ctx.strokeText("Outline Text", 400, 350);
```

## 10. 状態の保存と復元

複数の描画を行う際、設定（色、線幅など）を保存・復元できます。

```javascript
// 現在の状態を保存
ctx.save();

// 設定を変更して描画
ctx.fillStyle = "red";
ctx.fillRect(100, 100, 50, 50);

// 保存した状態を復元
ctx.restore();

// 元の設定で描画
ctx.fillRect(200, 100, 50, 50);  // 元のfillStyleで描画される
```

## 11. 実践例: 図形描画アプリ

HTMLとJavaScriptを組み合わせた図形描画の実装例です。

```html
<!DOCTYPE html>
<html>
<head>
    <title>Canvas図形描画</title>
    <style>
        body {
            font-family: sans-serif;
            padding: 20px;
        }
        canvas {
            border: 2px solid #333;
            display: block;
            margin: 20px 0;
        }
        .controls {
            margin-bottom: 10px;
        }
        button {
            padding: 8px 16px;
            margin-right: 5px;
            cursor: pointer;
        }
    </style>
</head>
<body>
    <h1>Canvas基礎 - 図形描画</h1>

    <div class="controls">
        <button id="drawRect">矩形を描画</button>
        <button id="drawCircle">円を描画</button>
        <button id="drawTriangle">三角形を描画</button>
        <button id="drawLine">線を描画</button>
        <button id="clearCanvas">クリア</button>
    </div>

    <div class="controls">
        <label>
            塗りつぶし色:
            <input type="color" id="fillColor" value="#3498db">
        </label>
        <label>
            枠線色:
            <input type="color" id="strokeColor" value="#2c3e50">
        </label>
        <label>
            線幅:
            <input type="range" id="lineWidth" min="1" max="20" value="2">
            <span id="lineWidthValue">2</span>px
        </label>
    </div>

    <canvas id="myCanvas" width="800" height="400"></canvas>

    <script>
        // Canvas要素とコンテキストを取得
        const canvas = document.querySelector("#myCanvas");
        const ctx = canvas.getContext("2d");

        // コントロール要素を取得
        const fillColorInput = document.querySelector("#fillColor");
        const strokeColorInput = document.querySelector("#strokeColor");
        const lineWidthInput = document.querySelector("#lineWidth");
        const lineWidthValue = document.querySelector("#lineWidthValue");

        // 線幅の表示を更新
        lineWidthInput.addEventListener("input", () => {
            lineWidthValue.textContent = lineWidthInput.value;
        });

        // ランダムな位置を生成
        function randomPosition() {
            const padding = 100;
            return {
                x: padding + Math.random() * (canvas.width - 2 * padding),
                y: padding + Math.random() * (canvas.height - 2 * padding)
            };
        }

        // スタイルを適用
        function applyStyles() {
            ctx.fillStyle = fillColorInput.value;
            ctx.strokeStyle = strokeColorInput.value;
            ctx.lineWidth = lineWidthInput.value;
        }

        // 矩形を描画
        document.querySelector("#drawRect").addEventListener("click", () => {
            const pos = randomPosition();
            const width = 50 + Math.random() * 100;
            const height = 50 + Math.random() * 100;

            applyStyles();
            ctx.fillRect(pos.x, pos.y, width, height);
            ctx.strokeRect(pos.x, pos.y, width, height);
        });

        // 円を描画
        document.querySelector("#drawCircle").addEventListener("click", () => {
            const pos = randomPosition();
            const radius = 25 + Math.random() * 50;

            applyStyles();
            ctx.beginPath();
            ctx.arc(pos.x, pos.y, radius, 0, Math.PI * 2);
            ctx.fill();
            ctx.stroke();
        });

        // 三角形を描画
        document.querySelector("#drawTriangle").addEventListener("click", () => {
            const pos = randomPosition();
            const size = 50 + Math.random() * 50;

            applyStyles();
            ctx.beginPath();
            ctx.moveTo(pos.x, pos.y - size);          // 頂点
            ctx.lineTo(pos.x - size, pos.y + size);   // 左下
            ctx.lineTo(pos.x + size, pos.y + size);   // 右下
            ctx.closePath();
            ctx.fill();
            ctx.stroke();
        });

        // 線を描画
        document.querySelector("#drawLine").addEventListener("click", () => {
            const start = randomPosition();
            const end = randomPosition();

            applyStyles();
            ctx.beginPath();
            ctx.moveTo(start.x, start.y);
            ctx.lineTo(end.x, end.y);
            ctx.stroke();
        });

        // キャンバスをクリア
        document.querySelector("#clearCanvas").addEventListener("click", () => {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
        });
    </script>
</body>
</html>
```

## 12. 実践演習

### 演習1: 顔を描く

円と弧を使って、シンプルな顔（スマイリー）を描いてください。

<details>
<summary>解答例</summary>

```javascript
const canvas = document.querySelector("#myCanvas");
const ctx = canvas.getContext("2d");

// 顔の輪郭（黄色い円）
ctx.beginPath();
ctx.arc(200, 200, 100, 0, Math.PI * 2);
ctx.fillStyle = "#FFEB3B";
ctx.fill();
ctx.strokeStyle = "#333";
ctx.lineWidth = 3;
ctx.stroke();

// 左目
ctx.beginPath();
ctx.arc(160, 170, 15, 0, Math.PI * 2);
ctx.fillStyle = "#333";
ctx.fill();

// 右目
ctx.beginPath();
ctx.arc(240, 170, 15, 0, Math.PI * 2);
ctx.fill();

// 口（笑顔の弧）
ctx.beginPath();
ctx.arc(200, 200, 60, 0.2 * Math.PI, 0.8 * Math.PI);
ctx.strokeStyle = "#333";
ctx.lineWidth = 5;
ctx.lineCap = "round";
ctx.stroke();
```

</details>

### 演習2: チェッカーボード

8x8のチェッカーボード（市松模様）を描いてください。

<details>
<summary>解答例</summary>

```javascript
const canvas = document.querySelector("#myCanvas");
const ctx = canvas.getContext("2d");

const boardSize = 8;
const squareSize = 50;

for (let row = 0; row < boardSize; row++) {
    for (let col = 0; col < boardSize; col++) {
        // 交互に色を変える
        if ((row + col) % 2 === 0) {
            ctx.fillStyle = "#FFFFFF";
        } else {
            ctx.fillStyle = "#333333";
        }
        ctx.fillRect(col * squareSize, row * squareSize, squareSize, squareSize);
    }
}

// 枠線
ctx.strokeStyle = "#000";
ctx.lineWidth = 2;
ctx.strokeRect(0, 0, boardSize * squareSize, boardSize * squareSize);
```

</details>

### 演習3: 棒グラフ

データを棒グラフで表示してください。

```javascript
const data = [30, 70, 45, 90, 60, 25, 80];
const labels = ["月", "火", "水", "木", "金", "土", "日"];
```

<details>
<summary>解答例</summary>

```javascript
const canvas = document.querySelector("#myCanvas");
const ctx = canvas.getContext("2d");

const data = [30, 70, 45, 90, 60, 25, 80];
const labels = ["月", "火", "水", "木", "金", "土", "日"];
const colors = ["#e74c3c", "#3498db", "#2ecc71", "#f1c40f", "#9b59b6", "#1abc9c", "#e67e22"];

const barWidth = 60;
const spacing = 20;
const maxValue = Math.max(...data);
const chartHeight = 300;
const startX = 50;
const startY = 350;

// 棒グラフを描画
data.forEach((value, index) => {
    const x = startX + index * (barWidth + spacing);
    const barHeight = (value / maxValue) * chartHeight;
    const y = startY - barHeight;

    // 棒
    ctx.fillStyle = colors[index];
    ctx.fillRect(x, y, barWidth, barHeight);

    // 値のラベル
    ctx.fillStyle = "#333";
    ctx.font = "14px Arial";
    ctx.textAlign = "center";
    ctx.fillText(value, x + barWidth / 2, y - 10);

    // 曜日ラベル
    ctx.fillText(labels[index], x + barWidth / 2, startY + 20);
});

// Y軸
ctx.beginPath();
ctx.moveTo(startX - 10, startY - chartHeight - 20);
ctx.lineTo(startX - 10, startY);
ctx.lineTo(startX + data.length * (barWidth + spacing), startY);
ctx.strokeStyle = "#333";
ctx.lineWidth = 2;
ctx.stroke();
```

</details>

## まとめ

| 操作 | メソッド |
|------|---------|
| コンテキスト取得 | `canvas.getContext("2d")` |
| 塗りつぶし矩形 | `ctx.fillRect(x, y, w, h)` |
| 枠線矩形 | `ctx.strokeRect(x, y, w, h)` |
| 矩形クリア | `ctx.clearRect(x, y, w, h)` |
| パス開始 | `ctx.beginPath()` |
| 移動 | `ctx.moveTo(x, y)` |
| 線を引く | `ctx.lineTo(x, y)` |
| 円弧 | `ctx.arc(x, y, r, start, end)` |
| パスを閉じる | `ctx.closePath()` |
| 塗りつぶし | `ctx.fill()` |
| 線を描画 | `ctx.stroke()` |
| テキスト | `ctx.fillText(text, x, y)` |

### ベストプラクティス

1. **width/height属性でサイズを指定する**（CSSではなく）
2. **beginPath()を忘れない**（新しい図形を描く前に）
3. **save()/restore()を活用する**（スタイル変更時）
4. **clearRect()でキャンバスをクリアする**（アニメーション時）

## 次のステップ

Canvas基礎を習得したら、インタラクティブな描画を学びましょう：
- [Canvasインタラクティブ描画チュートリアル](02_canvas_interactive.md)

## 参考リソース

- [MDN Canvas Tutorial](https://developer.mozilla.org/ja/docs/Web/API/Canvas_API/Tutorial)
- [MDN CanvasRenderingContext2D](https://developer.mozilla.org/ja/docs/Web/API/CanvasRenderingContext2D)
- [HTML5 Canvas Reference](https://www.w3schools.com/tags/ref_canvas.asp)
