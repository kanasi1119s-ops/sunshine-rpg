#!/usr/bin/env python3
"""プロ音源（グランドピアノ）の取り寄せ: Salamander Grand Piano V3（Alexander Holm。CC BY 3.0・クレジット必要）。ヤマハ C5 を2本のマイクで左右に録ったもの。
3半音ごとの30音 × 強さ16段（左右）と、鍵盤から指を離したときの音・弦の共鳴・ペダルの音。長さは、耳で聞こえなくなる所までに切る。
使い方: python3 -I tools/prosound/fetch_piano.py <出力の置き場>"""
import sys, json, io, time, urllib.parse, urllib.request, concurrent.futures as cf
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True); SR = 44100; BASE = "https://raw.githubusercontent.com/sfzinstruments/SalamanderGrandPiano/master/Samples/"
N = [(12 * (o + 1) + s, f"{n}{o}") for o in range(0, 9) for n, s in (("C", 0), ("D#", 3), ("F#", 6), ("A", 9)) if 21 <= 12 * (o + 1) + s <= 108]
def get(p):
    for t in range(5):
        try: x, sr = sf.read(io.BytesIO(urllib.request.urlopen(BASE + urllib.parse.quote(p), timeout=60).read()), always_2d=True, dtype="float32"); return (resample_poly(x, 147, 160, axis=0) if sr == 48000 else x).astype(np.float32)
        except Exception:
            if t == 4: raise
            time.sleep(1 + t)
ix = json.load(open(OUT / "piano.json")) if (OUT / "piano.json").exists() else {}
def pack(name, P, cap, floor=-62):
    """P: [(キー…, ファイル)]。1本の FLAC に、すきまなく並べて、始まりと長さを一覧に書く"""
    if name in ix: return
    w = sf.SoundFile(str(OUT / f"{name}.flac"), "w", SR, 2, "PCM_16"); at = 0; I = []; t0 = time.time()
    with cf.ThreadPoolExecutor(8) as ex:
        for p, x in zip(P, ex.map(lambda p: get(p[-1]), P)):
            pk = float(np.abs(x).max()) or 1; h = 2205; e = np.sqrt((x[:len(x) // h * h].reshape(-1, h, 2) ** 2).mean((1, 2))); k = np.nonzero(e > max(e.max() * 10 ** (floor / 20), 2e-5))[0]; n = min(len(x), int((k[-1] + 2) * h) if len(k) else h, int(cap(p) * SR)); y = x[:n] / pk * .95; f = min(n, int(.4 * SR)); y[-f:] *= (np.linspace(1, 0, f) ** 2)[:, None]; w.write(y); I.append([*p[:-1], at, n, pk / .95]); at += n
    w.close(); ix[name] = I; json.dump(ix, open(OUT / "piano.json", "w")); print(name, len(P), "録音", f"{at / SR:.0f}秒ぶん", f"{time.time() - t0:.0f}秒で", flush=True)
for v in range(1, 17): pack(f"v{v}", [(n, v, f"{s}v{v}.flac") for n, s in N], lambda p: float(np.interp(p[0], [21, 48, 72, 96, 108], [16, 14, 9, 4, 2])))
pack("rel", [(20 + k, 0, f"rel{k}.flac") for k in range(1, 89)], lambda p: 1.2)
pack("harm", [(n, i, f"harm{z}{s}.flac") for n, s in N if n <= 87 for i, z in enumerate(("S", "L"))], lambda p: 6.0)
pack("pedal", [(i, 0, f) for i, f in enumerate(("pedalD1.flac", "pedalD2.flac", "pedalU1.flac", "pedalU2.flac"))], lambda p: 3.0)
