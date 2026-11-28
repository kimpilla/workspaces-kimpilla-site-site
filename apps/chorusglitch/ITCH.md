# itch.io ページの下書き: コーラス重ね

## 上げるファイル
- `dist/chorusglitch/chorusglitch.zip`（`python3 tools/manual.py chorusglitch && python3 tools/bundle.py chorusglitch` で作る）
- アップロード時に「This file will be played in the browser」にチェック

## 設定
| 項目 | 値 |
|---|---|
| Title | コーラス重ね (Chorus Stack) |
| Kind of project | HTML |
| Classification | Tools |
| Embed options | 横 1000 × 縦 900 くらい（右に波の図が出る幅）/ 「Mobile friendly」「Scrollbars」「Fullscreen button」をオン |
| Tags | music, audio, effects, chorus, glitch, sound-design, dtm, japanese |
| Pricing | （本人が決める） |

## Short description
コーラスを64段まで重ねて、音がグリッチノイズに崩れていくのを試すエフェクト。

## 本文
コーラスを何十段も直列につないで、どこまで重ねたら音が崩れてグリッチノイズになるかを試すブラウザアプリです。
自分の音のファイルにもかけられて、結果はWAV（44.1kHz・ステレオ・16bit）で書き出せます。長さは自動（自分の音ならその1回分）・5・10・30秒から選べて、フィードバックやディレイの響きが消えるまで書き出します。

**できること**
- 段数 1〜64。1段はふつうのコーラス、重ねるほど音程がよれて輪郭が溶ける
- 段ごとのばらつき（速さ・深さ・遅れ・出だし）で、DAWでコーラスを別々の設定で重ねたような不揃いを作る
- マクロで全段をまとめて動かす。自動で往復させることもできる
- 揺れの波を最大6つ重ねて、テープのような「うねり」と「ザラつき」を同時に
- フィードバック、ディレイ、トレモロ、OTT風3帯域圧縮、コンプ
- 段ごとの揺れを図で見ながら調整できる

**推奨環境**
- パソコン（Windows・Mac）の Google Chrome・Microsoft Edge 最新版、横幅1000px以上。動作確認は Chromium 系のブラウザでのみ行っています
- Safari・Firefox・スマホ／タブレットの実機は未確認です
- 段数を増やすほど処理が重くなります。古い端末では音が途切れることがあります

**ダウンロード版の注意**
- zip を展開してから `index.html` を開いてください
- 設定はページを閉じると消えます（設定の保存機能はありません）
- 段数・フィードバックが大きいと、書き出したWAVのピークが0dBFSに届くことがあります
- このページ上からWAVを保存できるかは未確認です。保存できない場合はダウンロード版を使ってください

**動かし方**
- このページでそのまま遊べます
- ダウンロード版は `index.html` を開くだけ。ネットなしで動きます
- 操作マニュアル（PDF）同梱：全ボタン・全パラメーターの説明、推奨環境、動作確認の状況

読み込んだ音のファイルは端末の中だけで使い、どこにも送りません。

※ 段数やフィードバックを上げると音が大きくなることがあります。最初は音量を下げてから。

## スクリーンショット
- `apps/chorusglitch/manual_screen.png`
