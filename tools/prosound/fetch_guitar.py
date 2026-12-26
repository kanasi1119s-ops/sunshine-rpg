#!/usr/bin/env python3
"""プロ音源（エレキギター）の取り寄せ: Black And Green Guitars（Karoryfer Samples、録音 Brian Wood、2022。CC0・クレジット不要）。
2本のちがうギター（green＝箱の空いた明るいギター、black＝丸い音のギター）を、アンプを通さず線で直に録ったもの。半音ごと（47音）× 強さ3段 × くり返し2〜4通り。左右で別のギターを弾かせると、本物の「ダブル」（同じ伴奏を2回弾いて左右に置く録り方）になる。
使い方: python3 -I tools/prosound/fetch_guitar.py <ファイル名の一覧.txt> <出力の置き場>"""
import sys, re, json, io, time, urllib.parse, urllib.request, concurrent.futures as cf
from pathlib import Path
import numpy as np, soundfile as sf
LS, OUT = sys.argv[1], Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True); SR = 44100; BASE = "https://raw.githubusercontent.com/sfzinstruments/karoryfer.black-and-green-guitars/master/"
F = [l.strip() for l in open(LS)]; PC = dict(c=0, db=1, d=2, eb=3, e=4, f=5, gb=6, g=7, ab=8, a=9, bb=10, b=11)
def get(p):
    for t in range(5):
        try: x, sr = sf.read(io.BytesIO(urllib.request.urlopen(BASE + urllib.parse.quote(p), timeout=40).read()), always_2d=True, dtype="float32"); assert sr == SR; return x.mean(1)
        except Exception:
            if t == 4: raise
            time.sleep(1 + t)
ix = json.load(open(OUT / "guitar.json")) if (OUT / "guitar.json").exists() else {}
for g in ("green", "black"):
    for kind, sec in (("ord", 6.0), ("stac", 0.8), ("rel", 0.5), ("hammer", 3.0)):
        P = []
        for f in F:
            m = re.match(rf"Samples/{g}/{kind}/\w+?_([a-g]b?)(\d)_(?:(\w+)_)?rr(\d)\.wav$", f)
            if m: P.append((12 * int(m[2]) + PC[m[1]], m[3] or "f", int(m[4]), f))      # 元の名前は1オクターブ上の書き方（e3＝いちばん低い弦＝MIDI 40）
        if not P or f"{g}-{kind}" in ix: continue
        P.sort(); L = int(sec * SR); M = []; t0 = time.time(); w = sf.SoundFile(str(OUT / f"{g}-{kind}.flac"), "w", SR, 1, "PCM_16")
        with cf.ThreadPoolExecutor(10) as ex:
            for (n, v, r, f), x in zip(P, ex.map(lambda p: get(p[3]), P)):
                y = np.zeros(L, np.float32); y[:min(L, len(x))] = x[:L]; e = int((.5 if sec > 2 else .05) * SR); y[-e:] *= np.linspace(1, 0, e) ** 2; pk = float(np.abs(y).max()) or 1; w.write(y / pk * .95); M.append([n, v, r, pk / .95])
        w.close(); ix[f"{g}-{kind}"] = dict(slot=L, items=M); json.dump(ix, open(OUT / "guitar.json", "w")); print(g, kind, len(P), "録音", f"{time.time() - t0:.0f}秒", "音域", P[0][0], P[-1][0], flush=True)
