# itch.io ページの下書き: ノイズドラム

## 上げるファイル
- `dist/noisedrum/noisedrum.zip`（`python3 tools/manual.py noisedrum && python3 tools/bundle.py noisedrum` で作る）
- アップロード時に「This file will be played in the browser」にチェック

## 設定
| 項目 | 値 |
|---|---|
| Title | ノイズドラム (Noise Drum) |
| Kind of project | HTML |
| Classification | Tools |
| Embed options | 横 820 × 縦 900 くらい / 「Mobile friendly」「Scrollbars」「Fullscreen button」をオン |
| Tags | music, audio, synthesizer, drums, sound-design, dtm, japanese |
| Pricing | （本人が決める） |

## Short description
ホワイトノイズだけから、つまみでドラムの音を作ってWAVで書き出す。

## 本文
ザーッというホワイトノイズだけを素材に、つまみでクラップ・スネア・ハイハット・キックを作るブラウザアプリです。
作った音はWAV（44.1kHz・16bit）で保存して、そのまま曲の素材に使えます。

**できること**
- ひな形（クラップ・スネア・ハイハット・キック）から崩していく
- フィルター（スイープつき）、エンベロープ、リトリガー、歪み、2バンドEQ、コンプ
- つまみを動かすと、書き出される音の波形がすぐ描き直される
- `でたらめにする` で、音量をそろえたまま思いがけない音を探す
- 設定をテキストで書き出して、あとで読み込み直せる

**推奨環境**
- パソコン（Windows・Mac）の Google Chrome・Microsoft Edge 最新版。動作確認は Chromium 系のブラウザでのみ行っています
- Safari・Firefox・スマホ／タブレットの実機は未確認です
- ヘッドホンかモニタースピーカー推奨（キックの低音はノートPCのスピーカーではほぼ聞こえません）

**使い方**
- 基本は、このページの上で鳴らして使ってください。音を素材にしたいときは、端末の画面収録や録音で録ってください
- WAVでの保存は、おまけの機能です。動作確認が十分ではありません

**ダウンロード版の注意**
- zip を展開してから `index.html` を開いてください
- 設定はページを閉じると消えます（テキストで書き出して保存できます）
- 音量つまみを上げすぎると、書き出したWAVも音割れします（リミッターなし）
- このページ上からWAVを保存できるかは未確認です。保存できない場合はダウンロード版を使ってください

**動かし方**
- このページでそのまま遊べます（スペースキーで鳴らす、Escで止める）
- ダウンロード版は `index.html` を開くだけ。ネットなしで動きます
- 操作マニュアル（PDF）同梱：全ボタン・全パラメーターの説明、推奨環境、動作確認の状況

音はすべてブラウザの中で計算して作っています。録音素材は使っていません。

※ 音が大きいので、最初は音量を下げてから鳴らしてください。

## スクリーンショット
- `apps/noisedrum/manual_screen.png`
