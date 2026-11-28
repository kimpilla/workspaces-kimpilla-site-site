# このリポジトリで作業するとき

## アプリを直したら、サイトと配るファイルをいっしょに直す(本人の指示、2026-11-28)

- サイト(GitHub Pages、`main`)のアプリのページと、配るファイル(`downloads/`)は、いつも同じ版にそろえる。
- 配るファイルがあるアプリ(`downloads/<app>.zip` があるもの。いまは noisedrum・chorusglitch・dubsiren と、その英語版 noisedrum-en・chorusglitch-en・dubsiren-en)を直したら:
  1. `apps/<app>/` を直す。画面や操作が変わったら `apps/<app>/MANUAL.md` も直す。
  2. `python3 tools/release.py <app>` を動かす(マニュアルPDF → zip → `downloads/` にコピー)。
  3. `apps/` と `downloads/` を同じ commit に入れて、`main` に入れる。
- ダウンロードのリンクは、アプリのページに `data-siteonly` を付けて置く(配る形の zip では、tools/bundle.py が外す)。

## 英語版(2026-11-28)

- 英語版は別のページ・別のダウンロード: `apps/<app>-en/index.html`(`<html lang="en">`)。プログラムは日本語版と同じ `apps/<app>/<app>.js` を使い、画面の文字は `T(日本語, 英語)` で切り替える。
- 日本語版を直したら、英語版のページ・マニュアル(`apps/<app>-en/MANUAL.md`)も同じように直し、`python3 tools/release.py <app> <app>-en` で両方作り直す。
