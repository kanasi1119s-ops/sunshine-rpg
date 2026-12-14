#!/usr/bin/env python3
"""音色の調整（2026-12-14）。人間「ミックスダウンもだけど、音の音色も調整をして欲しいんだよね。今後は。プロがつくるような曲にしたいんだよね。」

ミックスダウン（mixdown.py）は「大きさ」だけを決める。ここでは、パートごとの「音色」（EQ とコンプ）を、ステムを測って決める。
調べたこと（Guitar Center / Produce Like A Pro（Owsinski の Mixing Engineer's Handbook より）/ Sound On Sound / iZotope / Premier Guitar など）:
  - まず、要らない低い所をハイパスで切る（低い所はヘッドルームを食う。ベースが低音を受け持つなら、ギターなどの低い所は切ってベースを聞こえやすく）
  - こもり（200〜500Hz）は、上げるより先にけずる。ギター・鍵盤・パッドで起きやすい
  - ベース: 50〜150Hz が力、250〜400Hz はふくらみ（けずる所）、700Hz〜1.5kHz が「うなり」（輪郭）
  - 主役（リードのシンセ・歌）: 1〜5kHz が前に出る所。2.5〜6kHz の一部だけが出すぎると耳が疲れる（細くけずる）。6kHz より上は空気、出すぎるととがる
  - パッド: 高い所をローパス・ハイシェルフで丸めて、やわらかく
  - コンプ: ベースは 3:1〜4:1、アタック遅め（音の頭を残す）、リリース速め。クリーンのギターは 2:1〜3:1、アタック 25〜30ms、リリース 200ms くらい
やること:
  1. ステムごとに、鳴っている所だけで 1/3 オクターブの帯の大きさと、短い区間の大きさのばらつき（p90−p10）を測る
  2. パートの種類（ベース・ギター・主役・鍵盤・パッド・FX・ドラム）ごとの目安とくらべて、EQ（peq・hshelf・ハイパス）とコンプを決める
  3. 決めたものを <名前>.tone.json に書く。曲の台本が tone_lib.apply() で読み、そのパートの fx の先頭に入れる → 書き出し直して、もう一度測る
使い方: python3 tools/vt3/tone_shape.py <曲.stems.json> [--prev 前の.tone.json]（--prev を付けると、前に決めたものに足して書く）
"""
import json, sys, os, numpy as np, soundfile as sf

EDGES = [25 * 2 ** (i / 3) for i in range(30)]          # 25Hz〜約 12.8kHz（1/3 オクターブ）
CENT = [np.sqrt(EDGES[i] * EDGES[i + 1]) for i in range(len(EDGES) - 1)]

def kind(key):
    k = key.lower()
    if k == "drums": return "drums"
    if "sub808" in k or "kick808" in k: return "sub"                 # 鼓動などの低い 808（低い所が音そのものなので切らない）
    if "reverse" in k or "swell" in k: return "fx"
    if k.startswith("bass"): return "bass"
    if k.startswith("guitar"): return "guitar"
    if k.startswith("lead"): return "lead"
    if k.startswith("piano") or k.startswith("keys-surgekeys"): return "keys"
    if k.startswith("pad-fx") or "transition" in k or "filterdive" in k or "bells" in k or "riser" in k: return "fx"
    if k.startswith("pad"): return "pad"
    if k.startswith("keys"): return "keys"
    return "other"

HP = {"sub": 25, "bass": 35, "guitar": 110, "lead": 180, "keys": 70, "pad": 200, "fx": 350, "drums": 30, "other": 80}
MUD = {"guitar": 5.0, "keys": 5.0, "pad": 7.0, "lead": 3.0, "other": 6.0}      # 低中域(200-500) − 中域(1k-4k) の上限
HARSH = {"guitar": 4.0, "keys": 4.0, "pad": 2.5, "lead": 3.0, "fx": 4.0, "other": 4.0}   # 2.5-6k の一番高い帯 − 1-2.5k の平均 の上限
AIR = {"lead": -9.0, "keys": -8.0, "pad": -12.0, "guitar": -9.0, "fx": -4.0}    # 8k より上 − 1-4k の上限

def measure(wav):
    x, sr = sf.read(wav, dtype="float32", always_2d=True); m = x.mean(1)
    n = 4096; hop = 2048; frames = []; rms = []
    for i in range(0, len(m) - n, hop):
        f = m[i:i + n]; r = np.sqrt(np.mean(f * f) + 1e-12); rms.append(r); frames.append(i)
    rms = np.array(rms); top = np.percentile(rms, 99) if len(rms) else 0
    if top <= 1e-6: return None
    act = [frames[k] for k in range(len(frames)) if rms[k] > top * 10 ** (-30 / 20)]
    if len(act) < 20: return None
    win = np.hanning(n); acc = np.zeros(n // 2 + 1)
    for i in act[:: max(1, len(act) // 600)]:
        acc += np.abs(np.fft.rfft(m[i:i + n] * win)) ** 2
    fr = np.fft.rfftfreq(n, 1 / sr); bands = []
    for a, b in zip(EDGES[:-1], EDGES[1:]):
        sel = (fr >= a) & (fr < b); bands.append(10 * np.log10(acc[sel].sum() + 1e-12) if sel.any() else -200)
    ar = rms[rms > top * 10 ** (-30 / 20)]; lv = 20 * np.log10(ar + 1e-9)
    return {"bands": bands, "spread": float(np.percentile(lv, 90) - np.percentile(lv, 10))}

def avg(b, lo, hi):
    v = [b[i] for i, c in enumerate(CENT) if lo <= c < hi]; return 10 * np.log10(np.mean([10 ** (x / 10) for x in v])) if v else -200
def peak(b, lo, hi):
    v = [(b[i], CENT[i]) for i, c in enumerate(CENT) if lo <= c < hi]; return max(v) if v else (-200, lo)

def plan_one(key, r):
    k = kind(key); b = r["bands"]; fx = []; why = []
    fx.append({"type": "filter", "kind": "highpass", "freq": HP[k], "q": 0.7}); why.append(f"ハイパス {HP[k]}Hz")
    if k in ("drums", "sub"): return fx, why
    mid = avg(b, 1000, 4000)
    if k == "bass":
        low = avg(b, 60, 120); bump, bf = peak(b, 220, 450); e = bump - low + 3
        if e > 0: g = -round(min(5, e), 1); fx.append({"type": "peq", "freq": round(bf), "gain": g, "q": 1.3}); why.append(f"ふくらみ {round(bf)}Hz {g}dB")
        art = avg(b, 700, 1300) - low
        if art < -18: fx.append({"type": "peq", "freq": 900, "gain": 2.0, "q": 0.9}); why.append(f"輪郭 900Hz +2dB（{art:.1f}）")
        if avg(b, 3500, 12000) - low > -24: fx.append({"type": "filter", "kind": "lowpass", "freq": 4000, "q": 0.6}); why.append("4kHz より上を切る（ほかの邪魔をしない）")
        if r["spread"] > 6: fx.append({"type": "compressor", "threshold": -20, "ratio": 3.5, "attack": 0.03, "release": 0.12}); why.append(f"コンプ 3.5:1（ばらつき {r['spread']:.1f}dB）")
        return fx, why
    if k in MUD:
        m_, mf = peak(b, 200, 500); e = avg(b, 200, 500) - mid - MUD[k]
        if e > 0: g = -round(min(5, e), 1); fx.append({"type": "peq", "freq": round(mf), "gain": g, "q": 1.2}); why.append(f"こもり {round(mf)}Hz {g}dB")
    if k in HARSH:
        h, hf = peak(b, 2500, 6000); e = h - avg(b, 1000, 2500) - HARSH[k]
        if e > 0: g = -round(min(4, e), 1); fx.append({"type": "peq", "freq": round(hf), "gain": g, "q": 2.0}); why.append(f"とがり {round(hf)}Hz {g}dB")
    if k in AIR:
        e = avg(b, 8000, 13000) - mid - AIR[k]
        if e > 0: g = -round(min(5, e), 1); fx.append({"type": "hshelf", "freq": 7000, "gain": g}); why.append(f"高い所を丸める 7kHz〜 {g}dB")
    if k == "lead":
        d = avg(b, 2000, 5000) - avg(b, 500, 1000)
        if d < -12: fx.append({"type": "peq", "freq": 2500, "gain": 2.0, "q": 0.9}); why.append(f"前に出す 2.5kHz +2dB（{d:.1f}）")
        if r["spread"] > 9: fx.append({"type": "compressor", "threshold": -18, "ratio": 2.5, "attack": 0.01, "release": 0.15}); why.append(f"コンプ 2.5:1（ばらつき {r['spread']:.1f}dB）")
    if k == "guitar" and r["spread"] > 8:
        fx.append({"type": "compressor", "threshold": -20, "ratio": 2.5, "attack": 0.027, "release": 0.2}); why.append(f"コンプ 2.5:1（ばらつき {r['spread']:.1f}dB）")
    return fx, why

if __name__ == "__main__":
    a = sys.argv[1:]; sj = a[0]; man = json.load(open(sj))
    prev = json.load(open(a[a.index("--prev") + 1])) if "--prev" in a else {}
    out = {}; lines = []
    for s in man["stems"]:
        r = measure(s["wav"])
        if not r: continue
        fx, why = plan_one(s["key"], r)
        if prev.get(s["key"]):                                             # 2回め: 前に入れた EQ の上に、残った分だけ足す（ハイパスは前のまま）
            fx = prev[s["key"]] + [f for f in fx if not (f["type"] == "filter" and f.get("kind") == "highpass") and f["type"] != "compressor"]
            why = [w for w in why if not w.startswith("ハイパス") and not w.startswith("コンプ")] or ["（足すものなし）"]
        out[s["key"]] = fx; lines.append(f"  {s['key']}（{kind(s['key'])}）: " + "・".join(why))
    f = sj.replace(".stems.json", ".tone.json"); json.dump(out, open(f, "w"), ensure_ascii=False, indent=1)
    rec = f"/mnt/user-data/outputs/vt3/tone/{man['name']}.txt"; os.makedirs(os.path.dirname(rec), exist_ok=True)
    open(rec, "w").write("音色の調整（パートごと）\n" + "\n".join(lines) + "\n")
    print("音色の調整（パートごと）:"); print("\n".join(lines)); print("→", f)
