# itch.io ページの下書き: ノイズドラム(日本語版)

英語版は `apps/noisedrum-en/ITCH.md`。itch.io では、日本語版と英語版を別のページとして出す。

## 上げるファイル
- `downloads/noisedrum.zip`(`python3 tools/release.py noisedrum` で作る)
- アップロード時に「This file will be played in the browser」にチェック

## 設定
| 項目 | 値 |
|---|---|
| Title | ノイズドラム |
| Kind of project | HTML |
| Classification | Tools |
| Embed options | 横 820 × 縦 900 くらい / 「Mobile friendly」「Scrollbars」「Fullscreen button」をオン |
| Tags | music, audio, synthesizer, drums, sound-design, japanese |
| Language | Japanese |
| Pricing | (本人が決める) |

## Short description
ホワイトノイズだけを素材に、ドラムの音を作る。

## 本文
ホワイトノイズだけを素材に、ドラムの音を作るブラウザアプリです。

**⚠ 音が大きいので、最初は端末の音量を下げてください。**

**できること**
- ひな形(クラップ・スネア・ハイハット・キック)を選んで、つまみで崩していく
- フィルター(スイープつき)、エンベロープ、リトリガー、歪み、2バンドEQ、コンプ
- つまみを動かすと、波形がすぐ描き直される
- `でたらめにする` で、音量をそろえたまま思いがけない音を探す
- 設定をテキストで書き出して、あとで読み込み直せる

**音を録る**
このページの上で鳴らした音を、端末の画面収録や録音で録って使ってください。WAVでの保存もありますが、おまけの機能で、動作確認が十分ではありません。

**推奨環境**
- パソコン(Windows・Mac)の Google Chrome・Microsoft Edge 最新版。動作確認は Chromium 系のブラウザでのみ行っています
- Safari・Firefox・スマホ/タブレットの実機は未確認です
- ヘッドホンかモニタースピーカー推奨(キックの低音はノートPCのスピーカーではほぼ聞こえません)

**ダウンロード版**
- zip を展開してから `index.html` を開くと、ネットなしで動きます
- 操作マニュアル(PDF)同梱: 全ボタン・全つまみの説明、ひな形の作り方、推奨環境、動作確認の状況

音はすべてブラウザの中で計算して作っています。録音素材は使っていません。

English version: (英語版のページのURLを入れる)

## スクリーンショット
- `apps/noisedrum/manual_screen.png`
