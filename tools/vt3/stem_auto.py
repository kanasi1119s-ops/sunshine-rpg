#!/usr/bin/env python3
"""ステムの大きさを、場面ごとに上げ下げする（2026-12-16）。書き出し直さずに、ミックスダウンの前に使う。
なぜ要るか: 自作のシンセ（弾き方にこたえるシンセ）は、小節ごとの強さ（barGain）で大きさを変えると、鳴る段（音色）まで変わってしまう。
  大きさだけを場面ごとに動かしたい時は、書き出したステムの音にじかに掛ける（ミックスのフェーダーを動かすのと同じ）。
使い方: python3 tools/vt3/stem_auto.py <曲.stems.json> <計画.json> --bpm 162
  計画: {"ステムの key": [[はじめの小節, おわりの小節（含まない）, dB], …]}。小節は 0 から。[null, null, dB] は曲全体。境目は 40 ミリ秒でなめらかにつなぐ。
  同じ計画を2回かけないよう、かけたら <曲>.auto-applied.json を置く（もう一度かけるには、ステムを書き出し直す）。"""
import json, sys, os
import numpy as np, soundfile as sf
a = sys.argv[1:]; sj, pj = a[0], a[1]; bpm = float(a[a.index("--bpm") + 1]); beats = 4
man = json.load(open(sj)); plan = json.load(open(pj)); d = os.path.dirname(sj); mark = sj.replace(".stems.json", ".auto-applied.json")
if os.path.exists(mark): print("× もうかけてあります:", mark); sys.exit(1)
bar = beats * 60 / bpm
for st in man["stems"]:
    key = st["key"]
    if key not in plan: continue
    f = st["wav"]
    x, sr = sf.read(f, always_2d=True); info = sf.info(f); g = np.zeros(len(x)); fade = int(0.04 * sr)
    for b0, b1, db in plan[key]:
        i0 = 0 if b0 is None else int(b0 * bar * sr); i1 = len(x) if b1 is None else min(len(x), int(b1 * bar * sr))
        seg = np.full(i1 - i0, float(db))
        if b0 is not None: seg[:fade] = np.linspace(0, db, min(fade, len(seg)))[:len(seg[:fade])]
        if b1 is not None: seg[-fade:] = np.linspace(db, 0, min(fade, len(seg)))[-len(seg[-fade:]):]
        g[i0:i1] += seg
    y = x * (10 ** (g / 20))[:, None]
    sf.write(f, y, sr, subtype=info.subtype, format=info.format)
    print(f"  {key}: {plan[key]} 山 {np.abs(x).max():.2f} → {np.abs(y).max():.2f}")
json.dump(plan, open(mark, "w"), ensure_ascii=False)
