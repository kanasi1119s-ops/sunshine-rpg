#!/usr/bin/env python3
"""プロ音源（アコギ）の取り寄せ: Shinyguitar の acoustic（Karoryfer Samples、D. Smolken、2015。CC0・クレジット不要）。鉄の弦を張った箱のギターを、マイクで録ったもの。3半音ごとの17音 × 強さ4段 × くり返し4通りと、弦を離す音・押さえた弦をはじく音。
使い方: python3 -I tools/prosound/fetch_acoustic.py <ファイル名の一覧.txt> <出力の置き場（guitar.json がある所）>"""
import sys, re, json, io, time, urllib.parse, urllib.request, concurrent.futures as cf
from pathlib import Path
import numpy as np, soundfile as sf
LS, OUT = sys.argv[1], Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True); SR = 44100; BASE = "https://raw.githubusercontent.com/sfzinstruments/karoryfer.shinyguitar/master/"
F = [l.strip() for l in open(LS)]; PC = dict(c=0, db=1, d=2, eb=3, e=4, f=5, gb=6, g=7, ab=8, a=9, bb=10, b=11)
def get(p):
    for t in range(5):
        try: x, sr = sf.read(io.BytesIO(urllib.request.urlopen(BASE + urllib.parse.quote(p), timeout=40).read()), always_2d=True, dtype="float32"); assert sr == SR, sr; return x.mean(1)
        except Exception:
            if t == 4: raise
            time.sleep(1 + t)
ix = json.load(open(OUT / "guitar.json")) if (OUT / "guitar.json").exists() else {}
for kind, sec, pat in (("ord", 6.0, r"([a-g]b?)(\d)_vl(\d)_rr(\d)_1\.wav$"), ("rel", .6, r"([a-g]b?)(\d)_(release)_rr(\d)_1\.wav$"), ("mute", .5, r"(mute_string)(\d)()_rr(\d)_1\.wav$")):
    if f"aco-{kind}" in ix: continue
    P = []
    for f in F:
        m = re.search("/" + pat, f)
        if m: P.append((12 * (int(m[2]) + 1) + PC[m[1]] if m[1] in PC else {1: 64, 2: 59, 3: 55, 4: 50, 5: 45, 6: 40}[int(m[2])], "f" if kind != "ord" else m[3], int(m[4]), f))
    P.sort(); L = int(sec * SR); M = []; t0 = time.time(); w = sf.SoundFile(str(OUT / f"aco-{kind}.flac"), "w", SR, 1, "PCM_16")
    with cf.ThreadPoolExecutor(10) as ex:
        for (n, v, r, f), x in zip(P, ex.map(lambda p: get(p[3]), P)):
            y = np.zeros(L, np.float32); y[:min(L, len(x))] = x[:L]; e = int((.5 if sec > 2 else .05) * SR); y[-e:] *= np.linspace(1, 0, e) ** 2; pk = float(np.abs(y).max()) or 1; w.write(y / pk * .95); M.append([n, v, r, pk / .95])
    w.close(); ix[f"aco-{kind}"] = dict(slot=L, items=M); json.dump(ix, open(OUT / "guitar.json", "w")); print("aco", kind, len(P), "録音", f"{time.time() - t0:.0f}秒", P[0][0], P[-1][0], flush=True)
