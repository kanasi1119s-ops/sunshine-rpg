# 音色の調整（tools/vt3/tone_shape.py が決めた EQ・コンプ）を、曲の JSON のパートに入れる（2026-12-14）
# ステムの名前（key）は stems.mjs と同じ決め方: ドラムは drums、ほかは「楽器-音色」（音色がなければ楽器）。
import json, os, copy
from vt3x_lib import load, save
DRUMS = {"kick", "snare", "hihat", "crash", "tom", "cowbell", "rotoTom", "cajon", "drums"}

def key_of(p):
    if p.get("instrument") in DRUMS: return "drums"
    return f"{p['instrument']}-{p['patch']}" if p.get("patch") else p["instrument"]

def apply(path, plan_file):
    """plan_file が無ければ何もしない。あれば、そのパートの fx の先頭（残響より前）に EQ・コンプを入れる"""
    if not plan_file or not os.path.exists(plan_file): return 0
    plan = json.load(open(plan_file)); js = load(path); n = 0
    for p in js["parts"]:
        fx = plan.get(key_of(p)) or plan.get(p.get("instrument", ""))
        if not fx: continue
        own = [f for f in p.get("fx", []) if not (f.get("type") == "filter" and f.get("kind") == "highpass")]   # 元のハイパスは、決めたハイパスに置きかえる
        hp = [f for f in p.get("fx", []) if f.get("type") == "filter" and f.get("kind") == "highpass"]
        new = copy.deepcopy(fx)                                                  # パートごとに別の写しにする（同じものを書きかえると、ほかのパートにもうつる）
        if hp and any(f.get("kind") == "highpass" for f in new):                                            # 高いほうのハイパスを残す
            mine = next(f for f in new if f.get("kind") == "highpass"); mine["freq"] = max(mine["freq"], max(h.get("freq", 0) for h in hp))
        for f in new:                                                           # コンプの自動の持ち上げ（-threshold×0.25 dB）を、パートの大きさで打ち消す（大きさはミックスダウンで決める）
            if f.get("type") == "compressor": p["gainDb"] = round(p.get("gainDb", 0) - min(12, -f.get("threshold", -24) * 0.25), 2)
        p["fx"] = new + own; n += 1
    save(path, js)
    print(f"  音色の調整を入れた: {n} パート（{os.path.basename(plan_file)}）")
    return n
