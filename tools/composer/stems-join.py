#!/usr/bin/env python3
"""分けて描いたステム（stems.mjs --only … --fixed-gain …）を1つの置き場にまとめ、ミックスで使える表（<名前>.stems.json）を作る（2026-12-25・U17-44 で作った）。

  1. 楽器を何組かに分けて描く（1組ずつ。2組を同時に描くと、メモリが足りずに止まる）:
     node tools/composer/stems.mjs 曲.json <書き出しの引数> --only piano-…,bass-… --fixed-gain -4.6 --out 置き場/g1
  2. まとめる:
     python3 tools/composer/stems-join.py 曲.json 置き場 --flags "<書き出しの引数>" --fixed-gain -4.6
  3. 歌がある曲は、歌だけを描く:
     python3 tools/singer/sing.py vocalraw 置き場/<名前>.vocals.json 置き場/<名前>-mix.wav 置き場/<名前>-stem-vocal.wav

--flags（--master・--space・--glue など）は、かならず書く。書かないと、混ぜるときに仕上げ（空間・まとめ・音量合わせ）がかからず、
ほかの曲より 3〜5dB 小さい曲になる（U17-44 のはじめの混ぜ方で起きた。全体の大きさを前の曲とくらべて見つけた）。"""
import argparse, glob, json, os, re, shutil
import numpy as np, soundfile as sf

ap = argparse.ArgumentParser(); ap.add_argument("song"); ap.add_argument("out"); ap.add_argument("--flags", required=True); ap.add_argument("--fixed-gain", type=float, required=True); a = ap.parse_args()
song = json.load(open(a.song)); name = re.sub(r"[^a-z0-9-]+", "-", re.sub(r"\.json$", "", os.path.basename(a.song)).lower()); out = os.path.abspath(a.out); stems = []; tot = None; sr = 44100
for f in sorted(glob.glob(f"{out}/*/{name}.only.json")):
    for s in json.load(open(f))["stems"]:
        g = f"{out}/" + os.path.basename(s["wav"])
        if os.path.exists(s["wav"]): shutil.move(s["wav"], g)
        x, sr = sf.read(g, always_2d=True); stems.append({**s, "wav": g}); n = max(len(x), 0 if tot is None else len(tot))
        tot = np.pad(x, ((0, n - len(x)), (0, 0))) + (0 if tot is None else np.pad(tot, ((0, n - len(tot)), (0, 0)))); print(f'{s["key"]:40s} {len(x) / sr:7.2f}秒 山 {np.abs(x).max():.3f}')
if not stems: raise SystemExit(f"× {out}/*/{name}.only.json がありません")
mix = f"{out}/{name}-mix.wav"; m = np.abs(tot).max(); sf.write(mix, tot * (0.9 / m if m > 0.9 else 1), sr, subtype="PCM_16")      # 足しただけの音（歌を描くときの、長さ合わせ用）
man = {"song": os.path.abspath(a.song), "name": name, "title": song.get("title"), "flags": a.flags, "gainDb": a.fixed_gain, "seconds": len(tot) / sr, "mix": mix, "stems": stems}
if song.get("vocals"):
    man["vocal"] = {"wav": f"{out}/{name}-stem-vocal.wav", "song": f"{out}/{name}.vocals.json"}
    json.dump({k: song.get(k) for k in ("bpm", "tempo", "beats", "title", "vocals", "vocalLevel", "vocalDuck", "vocalDouble", "vocalRide") if song.get(k) is not None}, open(man["vocal"]["song"], "w"), ensure_ascii=False)
json.dump(man, open(f"{out}/{name}.stems.json", "w"), ensure_ascii=False, indent=1); print(f"○ {len(stems)} 本・{len(tot) / sr:.2f} 秒: {out}/{name}.stems.json")
