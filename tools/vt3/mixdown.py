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

def grain(x):  # 聞こえない大きさ（−240dB）のざらつき。長い無音にフィルタをかけると計算が 10〜30倍おそくなるのを防ぐ（mix_engine.py の grain と同じ）
    return x + np.random.default_rng(1).standard_normal(len(x), dtype=np.float32) * np.float32(1e-12)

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
    global BASS_OVER
    d = json.load(open(stems_json)); res = {}; sr0 = None; BASS_OVER = float(d.get("bassOver", 0))
    for s in d["stems"]:
        wav = s["wav"]
        try: x, sr = sf.read(wav, dtype="float32")
        except Exception: continue
        if x.ndim > 1: x = x.mean(1)
        x = grain(x); sr0 = sr
        r = {"全体": frames_db(kw(x, sr), sr)}
        for b, (lo, hi) in BANDS.items(): r[b] = frames_db(band(x, sr, lo, hi), sr)
        res[s["key"]] = r
    import os
    vw = stems_json.replace(".stems.json", "-stem-vocal.wav")
    if not os.path.exists(vw): vw = vw[:-4] + ".flac"
    try:
        x, sr = sf.read(vw, dtype="float32"); x = grain(x.mean(1) if x.ndim > 1 else x)
        r = {"全体": frames_db(kw(x, sr), sr)}
        for b, (lo, hi) in BANDS.items(): r[b] = frames_db(band(x, sr, lo, hi), sr)
        res["vocal"] = r
    except Exception: pass
    return d, res

def sum_db(arrs):
    L = min(len(a) for a in arrs)
    return 10 * np.log10(sum(10 ** (a[:L] / 10) for a in arrs) + 1e-12)

BASS_OVER = 0.0
def plan(res, gains=None):
    g = dict(gains or {}); out = []
    def lv(k, b="全体"): return active_db(res[k][b] + 20 * np.log10(10 ** (g.get(k, 0) / 20)))
    star = "vocal" if "vocal" in res else ("lead" if "lead" in res else ("leadguitar" if "leadguitar" in res else None))   # 2026-12-09 インストのギターの曲は、旋律のギターが主役
    acc = [k for k in res if k not in (star, "bass", "drums", "vocal", "backing")]
    out.append("パートごとの大きさ（鳴っている所だけ・dB）: " + "  ".join(f"{k} {lv(k):.1f}" for k in res))
    if star and acc:
        accm = active_db(sum_db([res[k]["中"] + g.get(k, 0) for k in acc]))
        diff = lv(star, "中") - accm
        out.append(f"主役（{star}）の中域 − 伴奏の中域 = {diff:+.1f}dB（目安 +2 以上）")
        if diff < 2: g[star] = g.get(star, 0) + min(3, round(2 - diff + 0.5, 1))
        elif diff > 7:
            cut = min(10, round(diff - 6, 1))
            # 2026-12-14 人間「緋色声小さいかな」: 和音の楽器が小さい曲（歪みギターを下げた曲）では、中域だけでくらべると歌が大きく見え、-9.2dB 下げて小さすぎた。
            #   → 歌は、ドラム・ベースのうち大きいほうより 2dB 下までしか下げない
            rh = [lv(k) for k in ("drums", "bass") if k in res]
            if rh: cut = max(0.0, min(cut, round(lv(star) - (max(rh) - 2), 1)))
            if cut > 0: g[star] = g.get(star, 0) - cut   # 2026-12-14: 歌が +12dB 大きい曲で -3dB までしか下げられなかった → 6dB まで → 歪みギターの曲で +15dB が残った → 10dB まで（人間「伴奏に対して声を大きくしすぎない」）
    if "bass" in res and "drums" in res:
        diff = lv("bass") - lv("drums")
        out.append(f"ベース − ドラム = {diff:+.1f}dB（目安 -3〜0）")
        if diff < -3: g["bass"] = g.get("bass", 0) + min(3, round(-3 - diff + 0.5, 1))
        elif diff > (BASS_OVER or 0.5): g["bass"] = g.get("bass", 0) - min(3, round(diff - (BASS_OVER or 0), 1))      # stems.json の bassOver（dB）: ベースがドラムより大きくてよい分（バンドの曲。人間の好みは、ベース大きめ）
    if "bass" in res and "drums" not in res and acc:
        # 2026-12-09 人間「ベースはもうちょい低音でギターが表に出るように」: ドラムのない曲で、ベースが和音の楽器ぜんぶより 9dB 大きかった（GB03）。
        #   調べたこと: ギター中心の曲では、ベースは土台で、和音・旋律の楽器より下に置く（Sound On Sound「Mixing Bass」ほか）→ 目安 -6〜-3dB
        accl = active_db(sum_db([res[k]["全体"] + g.get(k, 0) for k in acc]))
        diff = lv("bass") - accl
        out.append(f"ベース − 和音・旋律の楽器ぜんぶ = {diff:+.1f}dB（ドラムのない曲の目安 -6〜-3。ギターなどが表に出るように）")
        if diff > -3: g["bass"] = g.get("bass", 0) - min(9, round(diff + 4.5, 1))
        elif diff < -6: g["bass"] = g.get("bass", 0) + min(3, round(-4.5 - diff, 1))
    if "bass" in res and "drums" not in res and acc:
        # ドラムのない曲で、ベースを低く（E1〜）置くと、ベースの低中域はもともと小さい。ベースと比べるとギターを下げる答えになり、
        #   「ギターを表に出す」とぶつかる（2026-12-09 GB03）。だから、和音の楽器の低中域を、その楽器自身の中域と比べる。上げ下げはせず、EQ でけずるよう知らせる
        lmself = active_db(sum_db([res[k]["低中"] for k in acc])) - active_db(sum_db([res[k]["中"] for k in acc]))
        out.append(f"和音の楽器の低中域 − 同じ楽器の中域 = {lmself:+.1f}dB（+6 を超えるとこもる → 200〜500Hz を EQ でけずる。大きさは変えない）")
    elif "bass" in res and acc:
        lm = active_db(sum_db([res[k]["低中"] + g.get(k, 0) for k in acc])) - lv("bass", "低中")
        out.append(f"和音の楽器の低中域 − ベースの低中域 = {lm:+.1f}dB（+3 を超えるとこもる）")
        if lm > 3:
            for k in acc:
                if k != star: g[k] = g.get(k, 0) - min(2, round((lm - 3) / 2, 1))
    hi = {k: lv(k, "高") for k in res if k != "drums" and lv(k, "高") > -80}          # 高域がほとんど無いパートは比べない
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
        ss, aa = s[i:min(L, i + n8)], a[i:min(L, i + n8)]                              # 歌と伴奏の長さがちがう曲でも、最後まで測れるように
        on = ss > ss.max() - 25 if len(ss) else ss
        if on.sum() < 3 or ss.max() < -60: continue
        dd = active_db(ss[on]) - active_db(aa[on])
        if dd < -1: bad.append(f"{int(i * fr // bar) + 1}小節目から: 主役が伴奏より {dd:+.1f}dB")
    return bad

# ---- ステムを書き出せない曲（チャンネルが 15 をこえる）: グループごとに一部分を書き出して測る ----
DRUMS = ("kick", "snare", "hihat", "tom", "crash", "ride", "openhat", "clap", "perc")
def group_of(p, star_words):
    r, i = p["role"], p["instrument"]
    if i in DRUMS or p["notes"].startswith("g:"): return "drums"
    if i in ("bass", "slap", "sub808"): return "bass"
    if any(w in r for w in star_words): return "lead"
    for k, ws in (("leadguitar", ("リードギター",)), ("kfb", ("KFB", "チョップ", "プラック")), ("guitar_wall", ("壁", "Lギター", "Rギター")), ("piano", ("ピアノ",)), ("bell", ("鈴", "オルゴール", "ベル"))):
        if any(w in r for w in ws):
            return "guitar_clean" if k == "guitar_wall" and "クリーン" in r else k
    return "pad_fx"

def cut(notes, b0, nb, beats):
    import re
    if notes.startswith("g:"): return "g:" + notes[2:][b0 * 16:(b0 + nb) * 16]
    t0, t1 = b0 * beats, (b0 + nb) * beats; o = []; t = 0.0
    for tok in notes.split():
        m = re.match(r"^(.+?):([0-9.]+)(.*)$", tok)
        if not m: continue
        L = float(m[2]); a, b = max(t, t0), min(t + L, t1)
        if b - a > 1e-6: o.append(f"R:{b - a:g}" if (t < t0 and not m[1].startswith("R")) else f"{m[1]}:{b - a:g}{m[3]}")
        t += L
        if t >= t1: break
    return " ".join(o) or f"R:{nb * beats}"

def render_groups(src, b0, nb, work, star_words=("主役",)):
    """一部分（b0 から nb 小節）を、グループごとに書き出す。最後に目印の A4 を1小節鳴らし、その大きさで割って「本当の大きさ」にそろえる"""
    import os, copy
    os.makedirs(work, exist_ok=True)
    js = json.load(open(src)); beats = js.get("beats", 4); flags = open(src + ".flags").read().split() if os.path.exists(src + ".flags") else []
    # 測るときは、仕上げ（音圧の圧縮・リミッター）を外す。外さないと、グループごとに大きい音ほど押しつぶされて、つり合いが読めない（2026-12-05 に確かめた）
    fl = []; it = iter(flags)
    for f in it:
        if f in ("--master", "--master-preset", "--widen"): next(it, None); continue
        if f != "--wav": fl.append(f)
    flags = fl
    bar = 60 / js["bpm"] * beats; js["vocals"] = []; js.pop("lyrics", None)
    ch = js["chords"].split(); js["chords"] = " ".join(ch[b0:b0 + nb] + [ch[b0 + nb - 1]] * max(4, nb))
    js.pop("sections", None); js["fadeOut"] = 0
    for p in js["parts"]:
        p["_g"] = group_of(p, star_words); p["notes"] = cut(p["notes"], b0, nb, beats)
        p["notes"] += "." * 16 * max(4, nb) if p["notes"].startswith("g:") else f" R:{beats * max(4, nb)}"
        if "barGain" in p: p["barGain"] = list(p["barGain"])[b0:b0 + nb] + [1] * max(4, nb)
        p.pop("phrase", None)
    # 目印は大きく長く鳴らす: 書き出しの「大きさ合わせ」（全体を -16LUFS へ上げ下げし、0.78 をこえる山はやわらかく押さえる）が、
    # 目印で決まるようにして、測るパートの山が押さえられないようにする（小さいパートほど持ち上げられて山がつぶれ、上げ下げが数字に出なかった。2026-12-05）
    PL = max(4, nb)
    pilot = {"role": "目印", "instrument": "lead", "patch": "squareLead", "volume": 0.22, "gainDb": 12, "pan": 0, "notes": f"R:{nb * beats} " + " ".join([f"A4:{beats}"] * PL)}
    out = {}
    for g in sorted({p["_g"] for p in js["parts"]}):
        j = copy.deepcopy(js); j["parts"] = [{k: v for k, v in p.items() if k != "_g"} for p in j["parts"] if p["_g"] == g] + [pilot]; j["title"] = "mixd"
        if not any(p["notes"].replace("R:", "").replace(".", "").replace("g:", "").strip(" 0123456789.") for p in j["parts"][:-1]):
            print("  （この範囲では弾いていない）:", g); continue
        f = os.path.join(work, "mixd.json"); json.dump(j, open(f, "w"), ensure_ascii=False)
        if os.path.exists(os.path.join(work, "mixd.wav")): os.remove(os.path.join(work, "mixd.wav"))
        subprocess.run(["node", "tools/composer/song.mjs", "build", f, "--wav", *flags, "--out", work], stdout=open(os.path.join(work, "mixd.log"), "w"), stderr=subprocess.STDOUT)
        if not os.path.exists(os.path.join(work, "mixd.wav")): print("  × 書き出せなかった:", g, open(os.path.join(work, "mixd.log")).read()[-300:]); continue
        y, sr = sf.read(os.path.join(work, "mixd.wav"), dtype="float32"); m = y.mean(1) if y.ndim > 1 else y
        pl = m[int((nb + 1) * bar * sr):int((nb + max(4, nb) - 1) * bar * sr)]; ref = np.sqrt(np.mean(pl ** 2)) + 1e-9
        if np.abs(m[:int(nb * bar * sr)]).max() > 0.7: print("  △ 山が大きい（大きさ合わせで押さえられたかも）:", g)
        sf.write(os.path.join(work, f"{g}.wav"), m[:int(nb * bar * sr)] / ref * 0.1, sr); out[g] = os.path.join(work, f"{g}.wav")
        print("  書き出した:", g, flush=True)
    return out

def measure_wavs(wavs):
    res = {}
    for k, w in wavs.items():
        x, sr = sf.read(w, dtype="float32")
        r = {"全体": frames_db(kw(x, sr), sr)}
        for b, (lo, hi) in BANDS.items(): r[b] = frames_db(band(x, sr, lo, hi), sr)
        res[k] = r
    return res

if __name__ == "__main__" and "--json" in sys.argv:
    a = sys.argv[1:]; src = a[a.index("--json") + 1]; b0, nb = map(int, a[a.index("--bars") + 1].split("+")); bpm = float(a[a.index("--bpm") + 1]) if "--bpm" in a else 120
    work = a[a.index("--work") + 1] if "--work" in a else "/tmp/mixd"
    res = measure_wavs(render_groups(src, b0, nb, work))
    g, lines, star, acc = plan(res); print("\n".join(lines)); g = {k: round(v, 1) for k, v in g.items() if abs(v) >= 0.3}
    print("決めた上げ下げ(dB):", g or "なし（目安の中）")
    for x in per_section(res, g, star, acc, bpm): print("  埋もれ:", x)
    import os, datetime                                  # 2026-12-09 一部分を測った時も、記録を残す（song_check.py が確かめる）
    nm_ = os.path.basename(src)[:-5]; os.makedirs("/mnt/user-data/outputs/vt3/mixdown", exist_ok=True)
    open(f"/mnt/user-data/outputs/vt3/mixdown/{nm_}.txt", "a").write(f"{datetime.datetime.now():%Y-%m-%d %H:%M}（{b0 + 1}小節めから {nb} 小節）\n" + "\n".join(lines) + f"\n決めた上げ下げ(dB): {g or 'なし'}\n")
    sys.exit(0)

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
    # 2026-12-09 ミックスダウンをしたかを曲のチェック（song_check.py）が確かめられるように、記録を残す（人間「ミックスダウンを調べて必ず行うようにして」）
    import os, datetime
    os.makedirs("/mnt/user-data/outputs/vt3/mixdown", exist_ok=True)
    for nm_ in [d["name"]] + ([app[0]] if app else []):
        open(f"/mnt/user-data/outputs/vt3/mixdown/{nm_}.txt", "w").write(f"{datetime.datetime.now():%Y-%m-%d %H:%M}\n" + "\n".join(lines) + f"\n決めた上げ下げ(dB): {g or 'なし'}\n")
    if app:
        args = []
        for k, v in g.items(): args += ["--gain", f"{k}={v:+.1f}"]
        src = d["name"]
        subprocess.run(["bash", "tools/vt3/v3_remix.sh", src, app[0], app[1], *args], check=True)
        print("ミックスダウンした版:", app[0], args)
