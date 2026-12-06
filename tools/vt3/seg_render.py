#!/usr/bin/env python3
"""曲の一部分（小節の範囲）だけを、歌も含めて書き出して採点する（2026-12-07）。
全体の書き出し（約8分）を待たずに、場面ごとに直し方を試すための道具。
使い方: python3 tools/vt3/seg_render.py <曲の json> <始まりの小節（0から）> <小節の数> <出力の wav> [--mute 役の言葉,...] [--gain 役の言葉=dB,...]
  --mute: 役（role）にその言葉が入るパートを鳴らさない（比べるため）。"歌" で歌を外す
  --gain: 役にその言葉が入るパートの gainDb を足す。"歌=dB" で歌の音量（volume）を dB で動かす
仕上げ（--master など）は曲の .flags のまま。最後に PQ などの点数を出す。
"""
import json, os, re, subprocess, sys, tempfile, shutil
sys.path.insert(0, os.path.dirname(__file__))
from mixdown import cut

src, b0, nb, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
opt = dict(zip(sys.argv[5::2], sys.argv[6::2]))
mute = [w for w in opt.get("--mute", "").split(",") if w]
gain = {k: float(v) for k, v in (x.split("=") for x in opt.get("--gain", "").split(",") if "=" in x)}
js = json.load(open(src)); beats = js.get("beats", 4); t0 = b0 * beats
flags = open(src + ".flags").read().split() if os.path.exists(src + ".flags") else []
ch = js["chords"].split(); js["chords"] = " ".join(ch[b0:b0 + nb])
if "--sections" in opt and opt["--sections"] == "1":                  # 場面の情報も残す（その範囲に合わせて切る）
    out_s, acc = [], 0
    for sec in js.get("sections", []):
        L = sec.get("bars", 0); a_, b_ = max(acc, b0), min(acc + L, b0 + nb)
        if b_ > a_: out_s.append({**sec, "bars": b_ - a_})
        acc += L
    js["sections"] = out_s
else: js.pop("sections", None)
js["fadeOut"] = 0
keep = []
for p in js["parts"]:
    if any(w in p["role"] for w in mute): continue
    p["notes"] = cut(p["notes"], b0, nb, beats)
    if "barGain" in p: p["barGain"] = list(p["barGain"])[b0:b0 + nb]
    for k, v in gain.items():
        if k in p["role"]: p["gainDb"] = round(p.get("gainDb", 0) + v, 2)
    keep.append(p)
js["parts"] = keep
vs = []
if "歌" not in mute:
    for v in js.get("vocals", []):
        v["notes"] = cut(v["notes"], b0, nb, beats)
        for key in ("dynamics", "vibratoMap"):
            if isinstance(v.get(key), list):
                v[key] = [[a - t0, b] for a, b in v[key] if t0 - 8 <= a <= t0 + nb * beats + 8]
        vs.append(v)
js["vocals"] = vs
if "歌" in gain: js["vocalLevel"] = round(float(js.get("vocalLevel", 0.6)) * 10 ** (gain["歌"] / 20), 4)   # 歌の大きさは vocalLevel で動かす（vocals の volume は効かない）
work = tempfile.mkdtemp(prefix="seg_"); f = os.path.join(work, "seg.json")
json.dump(js, open(f, "w"), ensure_ascii=False)
fl = [x for x in flags if x != "--wav"]
r = subprocess.run(["node", "tools/composer/song.mjs", "build", f, "--wav", *fl, "--out", work], capture_output=True, text=True)
wav = os.path.join(work, "seg.wav")
if not os.path.exists(wav):
    print(r.stdout[-1500:], r.stderr[-800:]); sys.exit(1)
print("\n".join(l for l in r.stdout.splitlines() if "チャンネル" in l))
shutil.move(wav, out); shutil.rmtree(work, ignore_errors=True)
s = subprocess.run(["python3", "tools/audio-check/aes-score-lowmem.py", out], capture_output=True, text=True, env={**os.environ, "HF_HOME": "/tmp/hf"})
print(out, (s.stdout.strip().splitlines() or ["?"])[-1])
