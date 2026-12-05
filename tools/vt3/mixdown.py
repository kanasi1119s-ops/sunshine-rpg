#!/usr/bin/env python3
"""ミックスダウン（2026-12-05）。v3_stems.sh で書き出したステムを、パートごとに数値で測って、大きさを決める。
なぜ要るか: 人間の指示「ミックスダウンも今後必ず行うようにして」「各パートごとに音を数値化して調整し、最後にまとめて調整して」。
  demucs（音を分ける道具）は入れられないので、作曲ソフトが楽器のグループごとに書き出したステムを使う。

やること:
  1. 測る … ステムごとに「鳴っている所だけ」の大きさ（K特性に近い重み）・帯域（低 <120Hz / 低中 200-500 / 中 1-4k / 高 >6k）
  2. 目安とくらべて、パートごとの上げ下げ（dB）を決める（1回で動かすのは ±3dB まで）
       - 主役（lead、歌の曲は vocal）: 伴奏（keys・pad・guitar をまとめたもの）より、中域で +2dB 以上
       - ベース: ドラムの -3〜0dB（本人の好みでベースはやや大きめ）
       - 低中域（200-500Hz）のこもり: ベース以外の和音の楽器がベースより +3dB 以上なら、和音の楽器を下げる
       - 高域（6k 以上）のとがり: 1パートだけ高域がほかより +6dB 以上なら、そのパートを下げる
  3. 場面ごとの確認 … 8小節ごとに、主役が伴奏に埋もれていないか（-1dB 未満）を数える
使い方: python3 tools/vt3/mixdown.py <曲.stems.json> [--bpm 120] [--apply 新しい名前 曲名]
  --apply を付けると、決めた上げ下げで v3_remix.sh を実行し、もう一度測って結果を出す。"""
import json, sys, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt

def kw(x, sr):  # K特性に近い重み（低域を少し下げ、高域を少し上げる）
    x = sosfilt(butter(2, 60, "hp", fs=sr, output="sos"), x)
    return x + 0.4 * sosfilt(butter(1, 1500, "hp", fs=sr, output="sos"), x)

def band(x, sr, lo, hi):
    if lo and hi: s = butter(4, [lo, hi], "bp", fs=sr, output="sos")
    elif lo: s = butter(4, lo, "hp", fs=sr, output="sos")
    else: s = butter(4, hi, "lp", fs=sr, output="sos")
    return sosfilt(s, x)

def frames_db(x, sr, win=0.4):
    n = int(sr * win); m = len(x) // n
    e = (x[: m * n].reshape(m, n) ** 2).mean(1)
    return 10 * np.log10(e + 1e-12)

def active_db(fdb, gate=-60):  # 鳴っている所だけの平均（-60dB の門、さらに最大から -20dB の相対門）
    a = fdb[fdb > gate]
    if not len(a): return -99.0
    a = a[a > a.max() - 20]
    return float(10 * np.log10(np.mean(10 ** (a / 10))))

BANDS = {"低": (None, 120), "低中": (200, 500), "中": (1000, 4000), "高": (6000, None)}

def measure(stems_json):
    d = json.load(open(stems_json)); res = {}; sr0 = None
    for s in d["stems"]:
        wav = s["wav"]
        try: x, sr = sf.read(wav, dtype="float32")
        except Exception: continue
        if x.ndim > 1: x = x.mean(1)
        sr0 = sr
        r = {"全体": frames_db(kw(x, sr), sr)}
        for b, (lo, hi) in BANDS.items(): r[b] = frames_db(band(x, sr, lo, hi), sr)
        res[s["key"]] = r
    import os
    vw = stems_json.replace(".stems.json", "-stem-vocal.wav")
    if not os.path.exists(vw): vw = vw[:-4] + ".flac"
    try:
        x, sr = sf.read(vw, dtype="float32"); x = x.mean(1) if x.ndim > 1 else x
        r = {"全体": frames_db(kw(x, sr), sr)}
        for b, (lo, hi) in BANDS.items(): r[b] = frames_db(band(x, sr, lo, hi), sr)
        res["vocal"] = r
    except Exception: pass
    return d, res

def sum_db(arrs):
    L = min(len(a) for a in arrs)
    return 10 * np.log10(sum(10 ** (a[:L] / 10) for a in arrs) + 1e-12)

def plan(res, gains=None):
    g = dict(gains or {}); out = []
    def lv(k, b="全体"): return active_db(res[k][b] + 20 * np.log10(10 ** (g.get(k, 0) / 20)))
    star = "vocal" if "vocal" in res else ("lead" if "lead" in res else None)
    acc = [k for k in ("keys", "pad", "guitar") if k in res]
    out.append("パートごとの大きさ（鳴っている所だけ・dB）: " + "  ".join(f"{k} {lv(k):.1f}" for k in res))
    if star and acc:
        accm = active_db(sum_db([res[k]["中"] + g.get(k, 0) for k in acc]))
        diff = lv(star, "中") - accm
        out.append(f"主役（{star}）の中域 − 伴奏の中域 = {diff:+.1f}dB（目安 +2 以上）")
        if diff < 2: g[star] = g.get(star, 0) + min(3, round(2 - diff + 0.5, 1))
        elif diff > 7: g[star] = g.get(star, 0) - min(3, round(diff - 6, 1))
    if "bass" in res and "drums" in res:
        diff = lv("bass") - lv("drums")
        out.append(f"ベース − ドラム = {diff:+.1f}dB（目安 -3〜0）")
        if diff < -3: g["bass"] = g.get("bass", 0) + min(3, round(-3 - diff + 0.5, 1))
        elif diff > 0.5: g["bass"] = g.get("bass", 0) - min(3, round(diff, 1))
    if "bass" in res and acc:
        lm = active_db(sum_db([res[k]["低中"] + g.get(k, 0) for k in acc])) - lv("bass", "低中")
        out.append(f"和音の楽器の低中域 − ベースの低中域 = {lm:+.1f}dB（+3 を超えるとこもる）")
        if lm > 3:
            for k in acc:
                if k != star: g[k] = g.get(k, 0) - min(2, round((lm - 3) / 2, 1))
    hi = {k: lv(k, "高") for k in res if k != "drums"}
    if len(hi) >= 3:
        med = float(np.median(list(hi.values())))
        for k, v in hi.items():
            if v - med > 6 and k != star:
                out.append(f"高域のとがり: {k} が ほかより {v - med:+.1f}dB"); g[k] = g.get(k, 0) - min(2, round((v - med - 6) / 2 + 0.5, 1))
    return g, out, star, acc

def per_section(res, g, star, acc, bpm, beats=4):
    if not (star and acc): return []
    fr = 0.4; bar = 60 / bpm * beats; n8 = max(1, int(round(8 * bar / fr)))
    s = res[star]["中"] + g.get(star, 0); a = sum_db([res[k]["中"] + g.get(k, 0) for k in acc])
    L = min(len(s), len(a)); bad = []
    for i in range(0, L, n8):
        ss, aa = s[i:i + n8], a[i:i + n8]
        on = ss > ss.max() - 25 if len(ss) else ss
        if on.sum() < 3 or ss.max() < -60: continue
        dd = active_db(ss[on]) - active_db(aa[on])
        if dd < -1: bad.append(f"{int(i * fr // bar) + 1}小節目から: 主役が伴奏より {dd:+.1f}dB")
    return bad

if __name__ == "__main__":
    a = sys.argv[1:]; sj = a[0]; bpm = 120.0; app = None
    if "--bpm" in a: bpm = float(a[a.index("--bpm") + 1])
    if "--apply" in a: i = a.index("--apply"); app = (a[i + 1], a[i + 2])
    d, res = measure(sj)
    g, lines, star, acc = plan(res)
    print("\n".join(lines))
    g = {k: round(v, 1) for k, v in g.items() if abs(v) >= 0.3}
    print("決めた上げ下げ(dB):", g or "なし（目安の中）")
    for b in per_section(res, g, star, acc, bpm): print("  埋もれ:", b)
    if app:
        args = []
        for k, v in g.items(): args += ["--gain", f"{k}={v:+.1f}"]
        src = d["name"]
        subprocess.run(["bash", "tools/vt3/v3_remix.sh", src, app[0], app[1], *args], check=True)
        print("ミックスダウンした版:", app[0], args)
