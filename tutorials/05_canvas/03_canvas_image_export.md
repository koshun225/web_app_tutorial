# Canvas画像操作とエクスポートチュートリアル

## 学習目標

- 画像をCanvasに読み込んで表示できる
- drawImageで画像を描画・変形できる
- toDataURLでCanvas画像をBase64形式でエクスポートできる
- toBlobでCanvas画像をBlobとしてエクスポートできる
- requestAnimationFrameを使ったアニメーションの基礎を理解する

## 前提知識

- [Canvas基本セットアップと図形描画チュートリアル](01_canvas_basics.md)を完了していること
- [Canvasインタラクティブ描画チュートリアル](02_canvas_interactive.md)を完了していること

## 1. 画像の読み込み

Canvas上に画像を表示するには、まず`Image`オブジェクトで画像を読み込みます。

### 基本的な画像読み込み

```javascript
const canvas = document.querySelector("#myCanvas");
const ctx = canvas.getContext("2d");

// Imageオブジェクトを作成
const img = new Image();

// 画像読み込み完了時の処理
img.onload = () => {
    // Canvasに画像を描画
    ctx.drawImage(img, 0, 0);
    console.log("画像を描画しました");
};

// エラー処理
img.onerror = () => {
    console.error("画像の読み込みに失敗しました");
};

// 画像のURLを設定（この時点で読み込み開始）
img.src = "path/to/image.jpg";
```

### 重要なポイント

```javascript
// ❌ 読み込み前に描画しようとしても表示されない
const img = new Image();
img.src = "image.jpg";
ctx.drawImage(img, 0, 0);  // 画像がまだ読み込まれていない！

// ✅ onloadで読み込み完了を待ってから描画
const img = new Image();
img.onload = () => {
    ctx.drawImage(img, 0, 0);  // 正しく表示される
};
img.src = "image.jpg";
```

### CORSの考慮（外部画像の場合）

```javascript
const img = new Image();
img.crossOrigin = "anonymous";  // CORS対応
img.onload = () => {
    ctx.drawImage(img, 0, 0);
};
img.src = "https://example.com/image.jpg";
```

## 2. drawImageの使い方

`drawImage`メソッドには3つの使い方があります。

### 基本形（位置指定のみ）

```javascript
// drawImage(image, dx, dy)
// 画像を(dx, dy)の位置に元のサイズで描画

ctx.drawImage(img, 0, 0);      // 左上に配置
ctx.drawImage(img, 100, 50);   // (100, 50)の位置に配置
```

### サイズ指定

```javascript
// drawImage(image, dx, dy, dWidth, dHeight)
// 画像を指定サイズに拡大/縮小して描画

// 200x150のサイズで描画
ctx.drawImage(img, 0, 0, 200, 150);

// Canvasいっぱいに描画
ctx.drawImage(img, 0, 0, canvas.width, canvas.height);

// 50%のサイズで描画
ctx.drawImage(img, 0, 0, img.width / 2, img.height / 2);
```

### 切り抜き（トリミング）

```javascript
// drawImage(image, sx, sy, sWidth, sHeight, dx, dy, dWidth, dHeight)
// 元画像の一部を切り抜いて描画

// 元画像の(50, 50)から100x100の領域を切り抜き
// Canvasの(0, 0)に200x200で描画
ctx.drawImage(img, 50, 50, 100, 100, 0, 0, 200, 200);
```

### パラメータの図解

```
元画像                              Canvas
┌──────────────────┐               ┌──────────────────┐
│ (sx, sy)         │               │ (dx, dy)         │
│    ┌────────┐    │   ────→       │    ┌────────────┐│
│    │ sWidth │    │               │    │  dWidth    ││
│    │ sHeight│    │               │    │  dHeight   ││
│    └────────┘    │               │    └────────────┘│
└──────────────────┘               └──────────────────┘
```

## 3. ファイル選択から画像を読み込む

`<input type="file">`を使ってユーザーが選択した画像を読み込みます。

```html
<input type="file" id="imageInput" accept="image/*">
<canvas id="myCanvas" width="800" height="600"></canvas>
```

```javascript
const canvas = document.querySelector("#myCanvas");
const ctx = canvas.getContext("2d");
const imageInput = document.querySelector("#imageInput");

imageInput.addEventListener("change", (event) => {
    const file = event.target.files[0];

    if (!file) return;

    // FileReaderでファイルを読み込む
    const reader = new FileReader();

    reader.onload = (e) => {
        const img = new Image();

        img.onload = () => {
            // Canvasをクリアして画像を描画
            ctx.clearRect(0, 0, canvas.width, canvas.height);

            // アスペクト比を維持してCanvasに収める
            const scale = Math.min(
                canvas.width / img.width,
                canvas.height / img.height
            );
            const width = img.width * scale;
            const height = img.height * scale;
            const x = (canvas.width - width) / 2;
            const y = (canvas.height - height) / 2;

            ctx.drawImage(img, x, y, width, height);
        };

        img.src = e.target.result;  // Data URL
    };

    reader.readAsDataURL(file);
});
```

### ドラッグ&ドロップで画像を読み込む

```javascript
const canvas = document.querySelector("#myCanvas");
const ctx = canvas.getContext("2d");

// ドラッグオーバー時
canvas.addEventListener("dragover", (event) => {
    event.preventDefault();
    canvas.style.borderColor = "#3498db";  // ハイライト
});

// ドラッグ離脱時
canvas.addEventListener("dragleave", () => {
    canvas.style.borderColor = "#333";
});

// ドロップ時
canvas.addEventListener("drop", (event) => {
    event.preventDefault();
    canvas.style.borderColor = "#333";

    const file = event.dataTransfer.files[0];

    if (!file || !file.type.startsWith("image/")) {
        alert("画像ファイルをドロップしてください");
        return;
    }

    const reader = new FileReader();
    reader.onload = (e) => {
        const img = new Image();
        img.onload = () => {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
        };
        img.src = e.target.result;
    };
    reader.readAsDataURL(file);
});
```

## 4. toDataURLによるエクスポート

`toDataURL`メソッドでCanvas内容をBase64エンコードされた画像データに変換できます。

### 基本的な使い方

```javascript
// PNG形式でエクスポート（デフォルト）
const dataURL = canvas.toDataURL();
// 結果: "data:image/png;base64,iVBORw0KGgo..."

// JPEG形式でエクスポート
const jpegDataURL = canvas.toDataURL("image/jpeg");

// JPEG形式で品質指定（0.0〜1.0）
const lowQualityJpeg = canvas.toDataURL("image/jpeg", 0.5);  // 50%品質
const highQualityJpeg = canvas.toDataURL("image/jpeg", 0.9);  // 90%品質

// WebP形式（対応ブラウザのみ）
const webpDataURL = canvas.toDataURL("image/webp", 0.8);
```

### 画像としてダウンロード

```javascript
function downloadCanvasAsImage(filename = "canvas-image.png") {
    // PNG形式のData URLを取得
    const dataURL = canvas.toDataURL("image/png");

    // ダウンロード用リンクを作成
    const link = document.createElement("a");
    link.download = filename;
    link.href = dataURL;

    // リンクをクリックしてダウンロード
    link.click();
}

// 使用例
document.querySelector("#downloadBtn").addEventListener("click", () => {
    downloadCanvasAsImage("my-drawing.png");
});
```

### imgタグに表示

```javascript
// Canvasの内容をimgタグに表示
const dataURL = canvas.toDataURL("image/png");
document.querySelector("#preview").src = dataURL;
```

## 5. toBlobによるエクスポート

`toBlob`メソッドは、Canvasの内容をBlobオブジェクトとして非同期で取得します。大きな画像やサーバーへのアップロードに適しています。

### 基本的な使い方

```javascript
// PNG形式でBlobを取得
canvas.toBlob((blob) => {
    console.log("Blob size:", blob.size, "bytes");
    console.log("Blob type:", blob.type);
}, "image/png");

// JPEG形式で品質指定
canvas.toBlob((blob) => {
    console.log("JPEG Blob:", blob);
}, "image/jpeg", 0.9);
```

### Promiseでラップする

```javascript
function canvasToBlob(canvas, type = "image/png", quality = 1.0) {
    return new Promise((resolve, reject) => {
        canvas.toBlob((blob) => {
            if (blob) {
                resolve(blob);
            } else {
                reject(new Error("Failed to create blob"));
            }
        }, type, quality);
    });
}

// 使用例
async function saveImage() {
    try {
        const blob = await canvasToBlob(canvas, "image/jpeg", 0.8);
        console.log("Blob created:", blob.size, "bytes");
    } catch (error) {
        console.error("Error:", error);
    }
}
```

### サーバーへのアップロード

```javascript
async function uploadCanvasImage() {
    // BlobをPromiseで取得
    const blob = await canvasToBlob(canvas, "image/png");

    // FormDataを作成
    const formData = new FormData();
    formData.append("image", blob, "canvas-image.png");

    // サーバーにアップロード
    const response = await fetch("/api/upload", {
        method: "POST",
        body: formData
    });

    const result = await response.json();
    console.log("Upload result:", result);
}
```

### Blobからダウンロード

```javascript
function downloadBlob(blob, filename) {
    // BlobからURLを作成
    const url = URL.createObjectURL(blob);

    // ダウンロード
    const link = document.createElement("a");
    link.download = filename;
    link.href = url;
    link.click();

    // URLを解放（メモリリーク防止）
    URL.revokeObjectURL(url);
}

// 使用例
canvas.toBlob((blob) => {
    downloadBlob(blob, "my-image.png");
}, "image/png");
```

## 6. toDataURL vs toBlob

| 特徴 | toDataURL | toBlob |
|------|-----------|--------|
| 戻り値 | 文字列（Base64） | Blobオブジェクト |
| 処理 | 同期 | 非同期（コールバック） |
| メモリ効率 | Base64で約33%増加 | 効率的 |
| 用途 | 小さな画像、プレビュー | 大きな画像、アップロード |
| 即座に使用 | 可能 | コールバック後 |

## 7. requestAnimationFrameによるアニメーション

`requestAnimationFrame`は、ブラウザの描画タイミングに同期してアニメーションを実行するAPIです。

### setIntervalとの比較

```javascript
// ❌ setIntervalはブラウザの描画と同期しない
setInterval(() => {
    // アニメーション処理
}, 16);  // 約60fpsを目指す

// ✅ requestAnimationFrameはブラウザの描画と同期
function animate() {
    // アニメーション処理
    requestAnimationFrame(animate);  // 次のフレームを予約
}
animate();  // アニメーション開始
```

### 基本的なアニメーションパターン

```javascript
const canvas = document.querySelector("#myCanvas");
const ctx = canvas.getContext("2d");

let x = 0;

function animate() {
    // 1. Canvasをクリア
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // 2. 描画
    ctx.fillStyle = "blue";
    ctx.fillRect(x, 100, 50, 50);

    // 3. 状態を更新
    x += 2;
    if (x > canvas.width) {
        x = -50;  // 画面外に出たら左端に戻る
    }

    // 4. 次のフレームを予約
    requestAnimationFrame(animate);
}

// アニメーション開始
animate();
```

### アニメーションの停止

```javascript
let animationId;

function animate() {
    // アニメーション処理...
    animationId = requestAnimationFrame(animate);
}

function startAnimation() {
    animate();
}

function stopAnimation() {
    cancelAnimationFrame(animationId);
}
```

### 時間ベースのアニメーション

```javascript
let lastTime = 0;

function animate(currentTime) {
    // 前フレームからの経過時間を計算
    const deltaTime = currentTime - lastTime;
    lastTime = currentTime;

    // 経過時間に基づいて移動（フレームレートに依存しない）
    const speed = 0.2;  // ピクセル/ミリ秒
    x += speed * deltaTime;

    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.fillStyle = "blue";
    ctx.fillRect(x, 100, 50, 50);

    if (x > canvas.width) {
        x = -50;
    }

    requestAnimationFrame(animate);
}

requestAnimationFrame(animate);  // 最初のフレーム
```

### バウンドするボール

```javascript
const canvas = document.querySelector("#myCanvas");
const ctx = canvas.getContext("2d");

// ボールの状態
const ball = {
    x: 100,
    y: 100,
    radius: 20,
    vx: 3,   // X方向の速度
    vy: 2,   // Y方向の速度
    color: "#e74c3c"
};

function animate() {
    // Canvasをクリア
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // ボールを描画
    ctx.beginPath();
    ctx.arc(ball.x, ball.y, ball.radius, 0, Math.PI * 2);
    ctx.fillStyle = ball.color;
    ctx.fill();

    // 位置を更新
    ball.x += ball.vx;
    ball.y += ball.vy;

    // 壁でバウンド
    if (ball.x - ball.radius < 0 || ball.x + ball.radius > canvas.width) {
        ball.vx *= -1;  // X方向を反転
    }
    if (ball.y - ball.radius < 0 || ball.y + ball.radius > canvas.height) {
        ball.vy *= -1;  // Y方向を反転
    }

    requestAnimationFrame(animate);
}

animate();
```

## 8. 画像フィルターの適用

`getImageData`と`putImageData`を使って画像のピクセルを操作できます。

### グレースケールフィルター

```javascript
function applyGrayscale() {
    // ピクセルデータを取得
    const imageData = ctx.getImageData(0, 0, canvas.width, canvas.height);
    const data = imageData.data;  // RGBA配列

    // 各ピクセルを処理
    for (let i = 0; i < data.length; i += 4) {
        const r = data[i];
        const g = data[i + 1];
        const b = data[i + 2];
        // α(data[i + 3])は変更しない

        // グレースケール値を計算
        const gray = r * 0.299 + g * 0.587 + b * 0.114;

        data[i] = gray;      // R
        data[i + 1] = gray;  // G
        data[i + 2] = gray;  // B
    }

    // 変更したデータを戻す
    ctx.putImageData(imageData, 0, 0);
}
```

### セピアフィルター

```javascript
function applySepia() {
    const imageData = ctx.getImageData(0, 0, canvas.width, canvas.height);
    const data = imageData.data;

    for (let i = 0; i < data.length; i += 4) {
        const r = data[i];
        const g = data[i + 1];
        const b = data[i + 2];

        // セピア変換
        data[i] = Math.min(255, r * 0.393 + g * 0.769 + b * 0.189);
        data[i + 1] = Math.min(255, r * 0.349 + g * 0.686 + b * 0.168);
        data[i + 2] = Math.min(255, r * 0.272 + g * 0.534 + b * 0.131);
    }

    ctx.putImageData(imageData, 0, 0);
}
```

### 明度調整

```javascript
function adjustBrightness(value) {
    // value: -255〜255
    const imageData = ctx.getImageData(0, 0, canvas.width, canvas.height);
    const data = imageData.data;

    for (let i = 0; i < data.length; i += 4) {
        data[i] = Math.max(0, Math.min(255, data[i] + value));
        data[i + 1] = Math.max(0, Math.min(255, data[i + 1] + value));
        data[i + 2] = Math.max(0, Math.min(255, data[i + 2] + value));
    }

    ctx.putImageData(imageData, 0, 0);
}
```

## 9. 完全な画像編集アプリ

```html
<!DOCTYPE html>
<html>
<head>
    <title>Canvas画像エディタ</title>
    <style>
        body {
            font-family: sans-serif;
            padding: 20px;
            background: #f5f5f5;
        }
        .container {
            max-width: 900px;
            margin: 0 auto;
        }
        .toolbar {
            display: flex;
            gap: 10px;
            margin-bottom: 10px;
            flex-wrap: wrap;
        }
        button {
            padding: 8px 16px;
            cursor: pointer;
        }
        canvas {
            border: 2px solid #333;
            background: white;
            display: block;
        }
        .drop-zone {
            border: 3px dashed #ccc;
            padding: 20px;
            text-align: center;
            margin-bottom: 10px;
            background: white;
        }
        .drop-zone.dragover {
            border-color: #3498db;
            background: #ebf5fb;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Canvas画像エディタ</h1>

        <div class="drop-zone" id="dropZone">
            <p>画像をドラッグ&ドロップ または</p>
            <input type="file" id="imageInput" accept="image/*">
        </div>

        <div class="toolbar">
            <button id="grayscaleBtn">グレースケール</button>
            <button id="sepiaBtn">セピア</button>
            <button id="brightnessUpBtn">明るく</button>
            <button id="brightnessDownBtn">暗く</button>
            <button id="invertBtn">色反転</button>
            <button id="resetBtn">リセット</button>
            <button id="downloadBtn">ダウンロード</button>
        </div>

        <canvas id="canvas" width="800" height="600"></canvas>
    </div>

    <script>
        const canvas = document.querySelector("#canvas");
        const ctx = canvas.getContext("2d");
        const dropZone = document.querySelector("#dropZone");
        const imageInput = document.querySelector("#imageInput");

        let originalImageData = null;  // リセット用に元画像を保存

        // 画像を読み込む関数
        function loadImage(file) {
            const reader = new FileReader();
            reader.onload = (e) => {
                const img = new Image();
                img.onload = () => {
                    // Canvasサイズを画像に合わせる（最大800x600）
                    const scale = Math.min(
                        800 / img.width,
                        600 / img.height,
                        1  // 拡大はしない
                    );
                    canvas.width = img.width * scale;
                    canvas.height = img.height * scale;

                    ctx.drawImage(img, 0, 0, canvas.width, canvas.height);

                    // 元の状態を保存
                    originalImageData = ctx.getImageData(0, 0, canvas.width, canvas.height);
                };
                img.src = e.target.result;
            };
            reader.readAsDataURL(file);
        }

        // ファイル選択
        imageInput.addEventListener("change", (e) => {
            if (e.target.files[0]) {
                loadImage(e.target.files[0]);
            }
        });

        // ドラッグ&ドロップ
        dropZone.addEventListener("dragover", (e) => {
            e.preventDefault();
            dropZone.classList.add("dragover");
        });

        dropZone.addEventListener("dragleave", () => {
            dropZone.classList.remove("dragover");
        });

        dropZone.addEventListener("drop", (e) => {
            e.preventDefault();
            dropZone.classList.remove("dragover");
            const file = e.dataTransfer.files[0];
            if (file && file.type.startsWith("image/")) {
                loadImage(file);
            }
        });

        // グレースケール
        document.querySelector("#grayscaleBtn").addEventListener("click", () => {
            const imageData = ctx.getImageData(0, 0, canvas.width, canvas.height);
            const data = imageData.data;
            for (let i = 0; i < data.length; i += 4) {
                const gray = data[i] * 0.299 + data[i + 1] * 0.587 + data[i + 2] * 0.114;
                data[i] = data[i + 1] = data[i + 2] = gray;
            }
            ctx.putImageData(imageData, 0, 0);
        });

        // セピア
        document.querySelector("#sepiaBtn").addEventListener("click", () => {
            const imageData = ctx.getImageData(0, 0, canvas.width, canvas.height);
            const data = imageData.data;
            for (let i = 0; i < data.length; i += 4) {
                const r = data[i], g = data[i + 1], b = data[i + 2];
                data[i] = Math.min(255, r * 0.393 + g * 0.769 + b * 0.189);
                data[i + 1] = Math.min(255, r * 0.349 + g * 0.686 + b * 0.168);
                data[i + 2] = Math.min(255, r * 0.272 + g * 0.534 + b * 0.131);
            }
            ctx.putImageData(imageData, 0, 0);
        });

        // 明るく
        document.querySelector("#brightnessUpBtn").addEventListener("click", () => {
            const imageData = ctx.getImageData(0, 0, canvas.width, canvas.height);
            const data = imageData.data;
            for (let i = 0; i < data.length; i += 4) {
                data[i] = Math.min(255, data[i] + 30);
                data[i + 1] = Math.min(255, data[i + 1] + 30);
                data[i + 2] = Math.min(255, data[i + 2] + 30);
            }
            ctx.putImageData(imageData, 0, 0);
        });

        // 暗く
        document.querySelector("#brightnessDownBtn").addEventListener("click", () => {
            const imageData = ctx.getImageData(0, 0, canvas.width, canvas.height);
            const data = imageData.data;
            for (let i = 0; i < data.length; i += 4) {
                data[i] = Math.max(0, data[i] - 30);
                data[i + 1] = Math.max(0, data[i + 1] - 30);
                data[i + 2] = Math.max(0, data[i + 2] - 30);
            }
            ctx.putImageData(imageData, 0, 0);
        });

        // 色反転
        document.querySelector("#invertBtn").addEventListener("click", () => {
            const imageData = ctx.getImageData(0, 0, canvas.width, canvas.height);
            const data = imageData.data;
            for (let i = 0; i < data.length; i += 4) {
                data[i] = 255 - data[i];
                data[i + 1] = 255 - data[i + 1];
                data[i + 2] = 255 - data[i + 2];
            }
            ctx.putImageData(imageData, 0, 0);
        });

        // リセット
        document.querySelector("#resetBtn").addEventListener("click", () => {
            if (originalImageData) {
                ctx.putImageData(originalImageData, 0, 0);
            }
        });

        // ダウンロード
        document.querySelector("#downloadBtn").addEventListener("click", () => {
            const link = document.createElement("a");
            link.download = "edited-image.png";
            link.href = canvas.toDataURL("image/png");
            link.click();
        });
    </script>
</body>
</html>
```

## 10. 実践演習

### 演習1: 回転アニメーション

正方形が中心を軸に回転するアニメーションを実装してください。

<details>
<summary>解答例</summary>

```javascript
const canvas = document.querySelector("#myCanvas");
const ctx = canvas.getContext("2d");

let angle = 0;

function animate() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // Canvasの中心に座標系を移動
    ctx.save();
    ctx.translate(canvas.width / 2, canvas.height / 2);

    // 回転
    ctx.rotate(angle);

    // 中心に正方形を描画（原点を中心に）
    ctx.fillStyle = "#3498db";
    ctx.fillRect(-50, -50, 100, 100);

    ctx.restore();

    // 角度を更新（ラジアン）
    angle += 0.02;

    requestAnimationFrame(animate);
}

animate();
```

</details>

### 演習2: パーティクルシステム

クリックした位置からパーティクルが発生するエフェクトを実装してください。

<details>
<summary>解答例</summary>

```javascript
const canvas = document.querySelector("#myCanvas");
const ctx = canvas.getContext("2d");

const particles = [];

class Particle {
    constructor(x, y) {
        this.x = x;
        this.y = y;
        this.vx = (Math.random() - 0.5) * 6;
        this.vy = (Math.random() - 0.5) * 6;
        this.radius = Math.random() * 5 + 2;
        this.color = `hsl(${Math.random() * 360}, 70%, 50%)`;
        this.life = 1;  // 1 → 0
    }

    update() {
        this.x += this.vx;
        this.y += this.vy;
        this.vy += 0.1;  // 重力
        this.life -= 0.02;
    }

    draw() {
        ctx.globalAlpha = this.life;
        ctx.beginPath();
        ctx.arc(this.x, this.y, this.radius, 0, Math.PI * 2);
        ctx.fillStyle = this.color;
        ctx.fill();
        ctx.globalAlpha = 1;
    }
}

canvas.addEventListener("click", (e) => {
    const rect = canvas.getBoundingClientRect();
    const x = e.clientX - rect.left;
    const y = e.clientY - rect.top;

    // 20個のパーティクルを生成
    for (let i = 0; i < 20; i++) {
        particles.push(new Particle(x, y));
    }
});

function animate() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // パーティクルを更新・描画
    for (let i = particles.length - 1; i >= 0; i--) {
        particles[i].update();
        particles[i].draw();

        // 寿命が尽きたら削除
        if (particles[i].life <= 0) {
            particles.splice(i, 1);
        }
    }

    requestAnimationFrame(animate);
}

animate();
```

</details>

### 演習3: 画像モザイク化

画像にモザイク（ピクセル化）エフェクトを適用する機能を実装してください。

<details>
<summary>解答例</summary>

```javascript
function applyMosaic(blockSize = 10) {
    const imageData = ctx.getImageData(0, 0, canvas.width, canvas.height);
    const data = imageData.data;
    const width = canvas.width;
    const height = canvas.height;

    // ブロックごとに処理
    for (let y = 0; y < height; y += blockSize) {
        for (let x = 0; x < width; x += blockSize) {
            // ブロック内の平均色を計算
            let r = 0, g = 0, b = 0, count = 0;

            for (let by = 0; by < blockSize && y + by < height; by++) {
                for (let bx = 0; bx < blockSize && x + bx < width; bx++) {
                    const i = ((y + by) * width + (x + bx)) * 4;
                    r += data[i];
                    g += data[i + 1];
                    b += data[i + 2];
                    count++;
                }
            }

            r = Math.round(r / count);
            g = Math.round(g / count);
            b = Math.round(b / count);

            // ブロック内を平均色で塗りつぶす
            for (let by = 0; by < blockSize && y + by < height; by++) {
                for (let bx = 0; bx < blockSize && x + bx < width; bx++) {
                    const i = ((y + by) * width + (x + bx)) * 4;
                    data[i] = r;
                    data[i + 1] = g;
                    data[i + 2] = b;
                }
            }
        }
    }

    ctx.putImageData(imageData, 0, 0);
}

// 使用例: 10pxブロックでモザイク
applyMosaic(10);
```

</details>

## まとめ

| 操作 | メソッド |
|------|---------|
| 画像読み込み | `new Image()` + `img.onload` |
| 画像描画 | `ctx.drawImage(img, x, y)` |
| サイズ変更描画 | `ctx.drawImage(img, x, y, w, h)` |
| トリミング描画 | `ctx.drawImage(img, sx, sy, sw, sh, dx, dy, dw, dh)` |
| Base64エクスポート | `canvas.toDataURL(type, quality)` |
| Blobエクスポート | `canvas.toBlob(callback, type, quality)` |
| アニメーション | `requestAnimationFrame(callback)` |
| アニメーション停止 | `cancelAnimationFrame(id)` |
| ピクセルデータ取得 | `ctx.getImageData(x, y, w, h)` |
| ピクセルデータ書き込み | `ctx.putImageData(imageData, x, y)` |

### ベストプラクティス

1. **画像読み込みは必ずonloadを使う**
2. **CORSが必要な場合はcrossOrigin属性を設定**
3. **大きな画像はtoBlobを使う**（メモリ効率）
4. **アニメーションはrequestAnimationFrameを使う**
5. **URL.createObjectURLの後はrevokeObjectURLで解放**
6. **getImageDataは重い処理なので必要時のみ使用**

## 次のステップ

Canvas APIを習得したら、Reactでの実装を学びましょう：
- [React入門：プロジェクトセットアップチュートリアル](../06_react/01_react_setup.md)

## 参考リソース

- [MDN drawImage](https://developer.mozilla.org/ja/docs/Web/API/CanvasRenderingContext2D/drawImage)
- [MDN toDataURL](https://developer.mozilla.org/ja/docs/Web/API/HTMLCanvasElement/toDataURL)
- [MDN toBlob](https://developer.mozilla.org/ja/docs/Web/API/HTMLCanvasElement/toBlob)
- [MDN requestAnimationFrame](https://developer.mozilla.org/ja/docs/Web/API/Window/requestAnimationFrame)
- [MDN ImageData](https://developer.mozilla.org/ja/docs/Web/API/ImageData)
