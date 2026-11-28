# このリポジトリで作業するとき

## アプリを直したら、サイトと配るファイルをいっしょに直す(本人の指示、2026-11-28)

- サイト(GitHub Pages、`main`)のアプリのページと、配るファイル(`downloads/`)は、いつも同じ版にそろえる。
- 配るファイルがあるアプリ(`downloads/<app>.zip` があるもの。いまは noisedrum・chorusglitch・dubsiren・spaceship と、英語版 noisedrum-en・chorusglitch-en・dubsiren-en。spaceship は画面が英語の1つだけで、マニュアルが日本語 MANUAL.md と英語 MANUAL_en.md の2つ。zip に両方入る)を直したら:
  1. `apps/<app>/` を直す。画面や操作が変わったら `apps/<app>/MANUAL.md` も直す。
  2. `python3 tools/release.py <app>` を動かす(マニュアルPDF → zip → `downloads/` にコピー)。
  3. `apps/` と `downloads/` を同じ commit に入れて、`main` に入れる。
- ダウンロードのリンクは、アプリのページに `data-siteonly` を付けて置く(配る形の zip では、tools/bundle.py が外す)。

## 英語版(2026-11-28)

- 英語版は別のページ・別のダウンロード: `apps/<app>-en/index.html`(`<html lang="en">`)。プログラムは日本語版と同じ `apps/<app>/<app>.js` を使い、画面の文字は `T(日本語, 英語)` で切り替える。
- 日本語版を直したら、英語版のページ・マニュアル(`apps/<app>-en/MANUAL.md`)も同じように直し、`python3 tools/release.py <app> <app>-en` で両方作り直す。

## 画面そのものがデザインになっているアプリには、説明文を足さない(本人の指示、2026-11-28)

- dubsiren(ピュンピュンマシーン)・spaceship(宇宙船シンセ)のように、機材の面などの見た目で世界観を作っているアプリは、ページの冒頭やつまみの面のまわりに説明文・注意書きを足さない(世界観が崩れる)。
- 足してよいのは、ダウンロードのリンクだけ(`data-siteonly` を付け、配る zip には入らない)。
- 使い方・注意・推奨環境などは、マニュアル(MANUAL.md)と itch.io のページの説明文に書く。

## 日本語版と英語版を切り替えるリンクは、まだ入れない(本人の指示、2026-11-28)

- 両方を公開するかは未確定。各アプリのページとアプリ一覧(apps.html)に、日本語版⇔英語版のリンクを置かない。必要になったら本人が言う。
- 英語版のページ(`apps/<app>-en/`)とダウンロード(`downloads/<app>-en.*`)は作って更新し続けてよい(リンクしないだけ)。
