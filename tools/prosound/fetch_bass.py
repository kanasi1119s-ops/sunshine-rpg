#!/usr/bin/env python3
"""プロ音源（ベース）の取り寄せ: Black And Blue Basses（Karoryfer Samples、2023。CC0・クレジット不要）の「darkblack」＝5弦ベースの指弾き。
半音ごと（42音）× 強さ4段 × くり返し4通りの生録音を、使う長さに切ってまとめる。離す音・弱い空打ち（ゴースト）・短く止めた音も入れる。
使い方: python3 -I tools/prosound/fetch_bass.py <git（--filter=blob:none で clone）> <出力の置き場>"""
import sys, re, json, io, time, subprocess, urllib.parse, urllib.request, concurrent.futures as cf
from pathlib import Path
import numpy as np, soundfile as sf
REPO, OUT = sys.argv[1], Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True); SR = 44100; BASE = "https://raw.githubusercontent.com/sfzinstruments/karoryfer.black-and-blue-basses/master/"
F = subprocess.run(["git", "-C", REPO, "ls-tree", "-r", "--name-only", "HEAD"], capture_output=True, text=True).stdout.split("\n"); PC = dict(c=0, db=1, d=2, eb=3, e=4, f=5, gb=6, g=7, ab=8, a=9, bb=10, b=11)
def get(p):
    for t in range(5):
        try: x, sr = sf.read(io.BytesIO(urllib.request.urlopen(BASE + urllib.parse.quote(p), timeout=40).read()), always_2d=True, dtype="float32"); return x.mean(1) if x.shape[1] > 1 else x[:, 0], sr
        except Exception:
            if t == 4: raise
            time.sleep(1 + t)
ix = json.load(open(OUT / "bass.json")) if (OUT / "bass.json").exists() else {}
for kind, sec in (("reg", 5.5), ("stac", 1.2), ("ghost", 0.6), ("rel", 0.6)):
    if kind in ix: continue
    P = []
    for f in F:
        m = re.match(rf"Samples/darkblack/{kind}/darkblack_([a-g]b?)(\d)(?:_{kind})?(?:_([a-z]+))?(?:_rr(\d))?\.wav$", f)
        if m: P.append((12 * int(m[2]) + PC[m[1]], m[3] or "f", int(m[4] or 1), f))      # 元の名前は1オクターブ上の書き方なので、12 下げる（低い B ＝ 23）
    if not P: print(kind, "なし", [f for f in F if f"/darkblack/{kind}/" in f][:3]); continue
    P.sort(); L = int(sec * SR); X = []; M = []; t0 = time.time()
    with cf.ThreadPoolExecutor(10) as ex:
        for (n, v, r, f), (x, sr) in zip(P, ex.map(lambda p: get(p[3]), P)):
            assert sr == SR, (f, sr); y = np.zeros(L, np.float32); y[:min(L, len(x))] = x[:L]; e = int(0.1 * SR); y[-e:] *= np.linspace(1, 0, e) ** 2; pk = float(np.abs(y).max()) or 1; X.append((y / pk * 0.95)); M.append([n, v, r, pk / 0.95])
    sf.write(OUT / f"bass-{kind}.flac", np.concatenate(X), SR, subtype="PCM_16"); ix[kind] = dict(slot=L, items=M); print(kind, len(P), "録音", f"{time.time() - t0:.0f}秒", "音域", min(p[0] for p in P), max(p[0] for p in P), sorted({p[1] for p in P}), flush=True)
json.dump(ix, open(OUT / "bass.json", "w"))
