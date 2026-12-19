#!/usr/bin/env python3
"""曲の JSON の、名前で選んだパートの音符を Surge XT（tools/surge/surgelive.py）に弾かせて、1本のステム（WAV）にする（2026-12-19）。
人間「作曲ソフトに surge つなげました」「確認して曲調整してみて」。書き出し済みのステムの1本を、Surge の音に入れかえるときに使う。
使い方: python3 tools/vt3/surge_stem.py <曲.json> <パートの名前の頭（, で複数）> <Surge の設定.json> <出力.wav> [--oct 0] [--sr 44100]
  Surge の設定: {"patch": "hyper-pluck", "params": {...}, "mods": [...], "sync": {...}, "human_ms": 3, "tail": 3}
  音符の印: _ ＝つなげる（長さそのまま）・' ＝短く（半分）・%NN ＝強さ"""
import json, sys, os, re, subprocess, tempfile
a = sys.argv[1:]; song, roles, spec, out = a[0], a[1].split(","), json.load(open(a[2])), a[3]
oct_ = int(a[a.index("--oct") + 1]) if "--oct" in a else 0; sr = int(a[a.index("--sr") + 1]) if "--sr" in a else 44100
js = json.load(open(song)); NOTE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
ev = []
for p in js["parts"]:
    if not any(p.get("role", "").startswith(r) for r in roles): continue
    t = 0.0
    for tok in p.get("notes", "").split():
        m = re.match(r"^([^:]+):([0-9.]+)([^%]*)(?:%(\d+))?", tok); name, dur, mk, vel = m.group(1), float(m.group(2)), m.group(3), int(m.group(4) or 80)
        if name != "R":
            n = re.match(r"^([A-G])([#b]?)(-?\d+)$", name); k = 12 * (int(n.group(3)) + 1) + NOTE[n.group(1)] + {"#": 1, "b": -1, "": 0}[n.group(2)] + 12 * oct_
            g = 0.5 if "'" in mk else 1.0
            ev.append({"t": t, "dur": max(0.03, dur * g), "midi": k, "vel": max(1, min(127, vel))})
        t += dur
inp = dict(sr=sr, bpm=js["bpm"], patch=spec.get("patch"), params=spec.get("params", {}), mods=spec.get("mods", []), sync=spec.get("sync", {}),
           events=sorted(ev, key=lambda e: e["t"]), human_ms=spec.get("human_ms", 3), tail=spec.get("tail", 3), seed=spec.get("seed", 1219))
fd, jin = tempfile.mkstemp(suffix=".json"); os.close(fd); json.dump(inp, open(jin, "w"))
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
o = subprocess.run(["python3", os.path.join(root, "tools/surge/surgelive.py"), "render", jin, out], capture_output=True, text=True); os.remove(jin)
print(o.stdout.strip().splitlines()[-1] if o.stdout.strip() else o.stderr[-800:], f"音符 {len(ev)}")
