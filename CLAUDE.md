# このリポジトリで作業するとき

## アプリを直したら、サイトと配るファイルをいっしょに直す(本人の指示、2026-11-28)

- サイト(GitHub Pages、`main`)のアプリのページと、配るファイル(`downloads/`)は、いつも同じ版にそろえる。
- 配るファイルがあるアプリ(`downloads/<app>.zip` があるもの。いまは noisedrum・chorusglitch)を直したら:
  1. `apps/<app>/` を直す。画面や操作が変わったら `apps/<app>/MANUAL.md` も直す。
  2. `python3 tools/release.py <app>` を動かす(マニュアルPDF → zip → `downloads/` にコピー)。
  3. `apps/` と `downloads/` を同じ commit に入れて、`main` に入れる。
- ダウンロードのリンクは、アプリのページに `data-siteonly` を付けて置く(配る形の zip では、tools/bundle.py が外す)。
