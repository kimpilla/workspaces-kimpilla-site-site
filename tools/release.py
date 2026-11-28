#!/usr/bin/env python3
"""配る形を作り直して、サイトのダウンロードに置く: マニュアルPDF → 配る形(zip) → downloads/ にコピー。

使い方(リポジトリ直下で):
    python3 tools/release.py noisedrum chorusglitch

できるもの(downloads/ は git に入れる。サイトのアプリのページからリンクしている):
    downloads/<app>.zip         配る形一式(tools/bundle.py の zip と同じ)
    downloads/<app>_manual.pdf  操作マニュアル(apps/<app>/MANUAL.md があるときだけ)

アプリを直したら、サイトのページと配るファイルを必ずいっしょに直す: このスクリプトを動かし、apps/ と downloads/ を同じ commit に入れる。
"""
import glob, os, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DL = os.path.join(ROOT, 'downloads')

if len(sys.argv) < 2:
    sys.exit(__doc__)
os.makedirs(DL, exist_ok=True)
ok = True
for app in sys.argv[1:]:
    out = os.path.join(ROOT, 'dist', app)
    for old in glob.glob(os.path.join(out, '*.pdf')):   # 前のPDF(名前が変わったものも)が zip に混ざらないように
        os.remove(old)
    if os.path.isfile(os.path.join(ROOT, 'apps', app, 'MANUAL.md')):
        subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'manual.py'), app], check=True)
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'bundle.py'), app], capture_output=True, text=True)
    print(r.stdout, end='')
    if '警告' in r.stdout or r.returncode:
        ok = False
    shutil.copy(os.path.join(out, app + '.zip'), os.path.join(DL, app + '.zip'))
    pdfs = sorted(glob.glob(os.path.join(out, '*.pdf')))
    for pdf in pdfs:   # 英語のマニュアル(ファイル名が _Manual.pdf)は <app>_manual_en.pdf、日本語は <app>_manual.pdf
        dst = app + ('_manual_en.pdf' if pdf.endswith('_Manual.pdf') and not app.endswith('-en') else '_manual.pdf')
        shutil.copy(pdf, os.path.join(DL, dst))
        print('%s: downloads/%s' % (app, dst))
    print('%s: downloads/%s.zip' % (app, app))
if not ok:
    print('警告が出たアプリがある。配る前に直す')
