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

**動かし方**
- このページでそのまま遊べます（スペースキーで鳴らす、Escで止める）
- ダウンロード版は `index.html` を開くだけ。ネットなしで動きます
- 操作マニュアル（PDF）同梱

音はすべてブラウザの中で計算して作っています。録音素材は使っていません。

元の考え: きりたんのDTM解説「ホワイトノイズを使って、自分だけのドラムを作ろう！」 https://youtu.be/4PoSb3SraKA

※ 音が大きいので、最初は音量を下げてから鳴らしてください。

## スクリーンショット
- `apps/noisedrum/manual_screen.png`
