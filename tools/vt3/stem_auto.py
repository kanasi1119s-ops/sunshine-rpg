#!/usr/bin/env python3
"""ステムの大きさを、場面ごとに上げ下げする（2026-12-16）。書き出し直さずに、ミックスダウンの前に使う。
なぜ要るか: 自作のシンセ（弾き方にこたえるシンセ）は、小節ごとの強さ（barGain）で大きさを変えると、鳴る段（音色）まで変わってしまう。
  大きさだけを場面ごとに動かしたい時は、書き出したステムの音にじかに掛ける（ミックスのフェーダーを動かすのと同じ）。
使い方: python3 tools/vt3/stem_auto.py <曲.stems.json> <計画.json> --bpm 162
  計画: {"ステムの key": [[はじめの小節, おわりの小節（含まない）, dB], …]}。小節は 0 から。[null, null, dB] は曲全体。境目は 40 ミリ秒でなめらかにつなぐ。
  同じ計画を2回かけないよう、かけたら ステムのフォルダに <計画の名前>.applied を置く（別の名前の計画は、あとから足せる）。
  計画の値が {"eq": [["hshelf", Hz, dB], ["peak", Hz, Q, dB]], "gain": [[…]]} の形なら、EQ（ステムの音色）もかける。
  2026-12-17: "lowpass": [[はじめの小節, おわりの小節, Hz, 入りの小節数, 出の小節数]] ＝ その場面だけ、高い所を切る（水の中にもぐったように、こもらせる）。入りと出は、元の音となめらかに入れかえる。
  key "*" は全部のステムにかける（"skip": ["vocal", …] に書いた key は除く）。"*" と、そのステムの計画の両方がある時は、両方かける。"""
import json, sys, os
import numpy as np, soundfile as sf
a = sys.argv[1:]; sj, pj = a[0], a[1]; bpm = float(a[a.index("--bpm") + 1]); beats = 4
man = json.load(open(sj)); plan = json.load(open(pj)); d = os.path.dirname(sj); mark = os.path.join(d, os.path.basename(pj) + ".applied")          # 計画ごとに印を置く（同じ計画を2回かけない。別の計画は足せる）
if os.path.exists(mark): print("× もうかけてあります:", mark); sys.exit(1)
bar = beats * 60 / bpm
bad = False
for st in man["stems"] + ([{"key": "vocal", "wav": man["vocal"]["wav"]}] if man.get("vocal") else []):      # 歌のステムは key「vocal」
    key = st["key"]
    star = plan.get("*") if key not in (plan.get("*") or {}).get("skip", []) else None
    if key not in plan and not star: continue
    f = st["wav"]
    x, sr = sf.read(f, always_2d=True); info = sf.info(f); g = np.zeros(len(x)); fade = int(0.04 * sr); x0 = x
    spec = plan.get(key, {}); spec = spec if isinstance(spec, dict) else {"gain": spec}
    eqs = spec.get("eq", []) + (star or {}).get("eq", []); gains = spec.get("gain", []) + (star or {}).get("gain", []); lows = spec.get("lowpass", []) + (star or {}).get("lowpass", [])
    for e in eqs:                                                               # RBJ の式（ハイシェルフ・ピーク）
        kind, f0 = e[0], float(e[1]); q = 0.7 if kind == "hshelf" else float(e[2]); dbv = float(e[-1]); A = 10 ** (dbv / 40); w = 2 * np.pi * f0 / sr; al = np.sin(w) / (2 * q); c = np.cos(w)
        if kind == "hshelf":
            sq = 2 * np.sqrt(A) * al; bb = [A * ((A + 1) + (A - 1) * c + sq), -2 * A * ((A - 1) + (A + 1) * c), A * ((A + 1) + (A - 1) * c - sq)]; aa = [(A + 1) - (A - 1) * c + sq, 2 * ((A - 1) - (A + 1) * c), (A + 1) - (A - 1) * c - sq]
        else: bb = [1 + al * A, -2 * c, 1 - al * A]; aa = [1 + al / A, -2 * c, 1 - al / A]
        from scipy.signal import lfilter
        x = lfilter(np.array(bb) / aa[0], np.array(aa) / aa[0], x, axis=0)
    for b0, b1, db in gains:
        i0 = 0 if b0 is None else int(b0 * bar * sr); i1 = len(x) if b1 is None else min(len(x), int(b1 * bar * sr))
        seg = np.full(i1 - i0, float(db))
        if b0 is not None: seg[:fade] = np.linspace(0, db, min(fade, len(seg)))[:len(seg[:fade])]
        if b1 is not None: seg[-fade:] = np.linspace(db, 0, min(fade, len(seg)))[-len(seg[-fade:]):]
        g[i0:i1] += seg
    for b0, b1, hz, fin, fout in lows:                                            # 場面だけのローパス（4次）。1秒前から回して、フィルターの立ち上がりを場面の外に出す
        from scipy.signal import butter, sosfilt
        i0 = int(b0 * bar * sr); i1 = len(x) if b1 is None else min(len(x), int(b1 * bar * sr))
        if i1 <= i0: continue
        a0 = max(0, i0 - sr); lp = sosfilt(butter(4, float(hz), "lowpass", fs=sr, output="sos"), x[a0:i1], axis=0)[i0 - a0:]
        w = np.ones(i1 - i0); nf = min(len(w), int(fin * bar * sr)); no = min(len(w), int(fout * bar * sr))
        nf = max(nf, min(len(w) // 2, int(0.02 * sr))); no = max(no, min(len(w) // 2, int(0.02 * sr)))     # 入りと出は、0 と書いても 20 ミリ秒はかけて入れかえる（急に切りかえると「プチッ」と鳴る。2026-12-17）
        w[:nf] = np.linspace(0, 1, nf); w[-no:] = np.minimum(w[-no:], np.linspace(1, 0, no))
        x = np.array(x); x[i0:i1] = x[i0:i1] * (1 - w)[:, None] + lp * w[:, None]
    y = x * (10 ** (g / 20))[:, None]
    if np.abs(y).max() > 0.999 and "FLOAT" not in info.subtype:               # 整数の形式（WAV 16bit・FLAC）は 1.0 で切れて音が割れる。書かずに知らせる（2026-12-17: 歌のステムで起きた）
        print(f"× {key}: 山が {np.abs(y).max():.2f} になり、音が割れます（{info.subtype}）。このステムは書きかえていません。上げる量をへらすか、先にステム全体を下げてください"); bad = True; continue
    sf.write(f, y, sr, subtype=info.subtype, format=info.format)
    print(f"  {key}: {json.dumps({**spec, **({'*': True} if star else {})}, ensure_ascii=False)[:150]} 山 {np.abs(x0).max():.2f} → {np.abs(y).max():.2f}")
json.dump(plan, open(mark, "w"), ensure_ascii=False)
if bad: sys.exit(2)
