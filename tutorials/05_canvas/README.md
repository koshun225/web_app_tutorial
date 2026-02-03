# Canvas API

## 学習目標

- Canvas APIの基本的な使い方を理解する
- インタラクティブな図形描画を実装できる
- Canvas画像のエクスポート機能を実装できる
- requestAnimationFrameを使ったアニメーションを実装できる

## 概要

このセクションでは、HTML5 Canvas APIを使った画像処理とインタラクティブな描画機能を学びます。ゲーム開発、画像編集、データビジュアライゼーションなど、幅広い用途で活用できるスキルを身につけます。

## 前提知識

- [JavaScript基礎チュートリアル](../04_javascript/README.md)を完了していること
- 特に[DOM操作とイベント処理](../04_javascript/04_dom_events.md)の理解が必要

## チュートリアル一覧

### 1. [Canvas基本セットアップと図形描画](01_canvas_basics.md)

Canvas要素のセットアップと基本的な図形描画を学びます。

**学習内容:**
- Canvas要素のセットアップ（width/height属性）
- getContext('2d')の使い方
- 矩形、円、線などの基本図形描画
- fillStyle/strokeStyleによる色設定
- グラデーションとテキスト描画

### 2. [Canvasインタラクティブ描画](02_canvas_interactive.md)

マウスイベントを使ったインタラクティブな描画機能を実装します。

**学習内容:**
- マウスイベント（mousedown, mousemove, mouseup）の処理
- getBoundingClientRect()による座標変換
- フリーハンド描画の実装
- タッチイベント対応（モバイル対応）
- 消しゴム・図形描画ツールの実装
- Undo/Redo機能

### 3. [Canvas画像操作とエクスポート](03_canvas_image_export.md)

画像の読み込み、加工、エクスポート、アニメーションを学びます。

**学習内容:**
- 画像の読み込みと表示（drawImage）
- ファイル選択・ドラッグ&ドロップからの画像読み込み
- toDataURL/toBlobによるエクスポート
- 画像フィルター（グレースケール、セピアなど）
- requestAnimationFrameによるアニメーション

## 学習の流れ

```
01_canvas_basics.md
     ↓
02_canvas_interactive.md
     ↓
03_canvas_image_export.md
```

各チュートリアルは前のチュートリアルの知識を前提としています。順番に進めることをお勧めします。

## 完成後に作れるもの

このセクションを完了すると、以下のようなアプリケーションを作成できます：

- お絵かきアプリ
- 画像編集ツール
- 簡単なゲーム（バウンドボール、シューティングなど）
- データビジュアライゼーション（棒グラフ、円グラフ）
- アニメーションエフェクト

## 次のステップ

Canvas APIを習得したら、Reactを学びましょう：
- [React入門](../06_react/README.md)

または、フルスタック統合でCanvas機能を活用することもできます：
- [フルスタック統合プロジェクト](../08_fullstack/README.md)

## 参考リソース

- [MDN Canvas Tutorial](https://developer.mozilla.org/ja/docs/Web/API/Canvas_API/Tutorial)
- [MDN CanvasRenderingContext2D](https://developer.mozilla.org/ja/docs/Web/API/CanvasRenderingContext2D)
- [HTML5 Canvas Deep Dive](https://joshondesign.com/p/books/canvasdeepdive/toc.html)
