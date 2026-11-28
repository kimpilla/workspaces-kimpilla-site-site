# itch.io ページの下書き: コーラス重ね(日本語版)

英語版は `apps/chorusglitch-en/ITCH.md`。itch.io では、日本語版と英語版を別のページとして出す。

## 上げるファイル
- `downloads/chorusglitch.zip`(`python3 tools/release.py chorusglitch` で作る)
- アップロード時に「This file will be played in the browser」にチェック

## 設定
| 項目 | 値 |
|---|---|
| Title | コーラス重ね |
| Kind of project | HTML |
| Classification | Tools |
| Embed options | 横 1000 × 縦 900 くらい(右に揺れの図が出る幅)/ 「Mobile friendly」「Scrollbars」「Fullscreen button」をオン |
| Tags | music, audio, effects, chorus, glitch, sound-design, japanese |
| Language | Japanese |
| Pricing | (本人が決める) |

## Short description
コーラスを64段まで重ねて、音がグリッチノイズに崩れていくのを試す。

## 本文
コーラスを1〜64段まで直列につなぎ、どこまで重ねたら音が崩れてグリッチノイズになるかを試すブラウザアプリです。

**⚠ 段数やフィードバックを上げると、音が急に大きくなることがあります。最初は端末の音量を下げてください。**

**できること**
- 元の音は、内蔵の音(サイン波・和音・くり返し・ノイズ)か、自分の音のファイル
- 段数 1〜64。1段はふつうのコーラス、重ねるほど音程がよれて輪郭が溶ける
- 段ごとのばらつき(速さ・深さ・遅れ・出だし)で、DAWでコーラスを別々の設定で重ねたような不揃いを作る
- マクロで全段をまとめて動かす。自動で往復させることもできる
- 揺れの波を最大6つ重ねて、テープのような「うねり」と「ザラつき」を同時に
- フィードバック、ディレイ、トレモロ、OTT風3帯域圧縮、コンプ
- 段ごとの揺れを図で見ながら調整できる

**音を録る**
このページの上で鳴らした音を、端末の画面収録や録音で録って使ってください。WAVでの保存もありますが、おまけの機能で、動作確認が十分ではありません。

**推奨環境**
- パソコン(Windows・Mac)の Google Chrome・Microsoft Edge 最新版、横幅1000px以上。動作確認は Chromium 系のブラウザでのみ行っています
- Safari・Firefox・スマホ/タブレットの実機は未確認です
- 段数を増やすほど処理が重くなります。古い端末では音が途切れることがあります

**ダウンロード版**
- zip を展開してから `index.html` を開くと、ネットなしで動きます
- 操作マニュアル(PDF)同梱: 全ボタン・全つまみの説明、推奨環境、動作確認の状況

読み込んだ音のファイルは端末の中だけで使い、どこにも送りません。

English version: (英語版のページのURLを入れる)

## スクリーンショット
- `apps/chorusglitch/manual_screen.png`
