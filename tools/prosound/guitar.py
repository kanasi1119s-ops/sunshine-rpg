#!/usr/bin/env python3
"""プロ音源（エレキギター）: 2本の本物のギターの生録音（fetch_guitar.py。半音ごと × 強さ3段 × くり返し2〜4通り）を、弦1本ごとに弾き、弦をぜんぶ合わせてから、学習式アンプ（NAM）と録音のスピーカーに通す。
- 読むのは、弦1本を1パートに書いたギターの JSON（band_lib.Guitars が書くもの。かき鳴らしの弦ごとのずれ・強さが入っている）
- 同じ弦の次の音で、前の音が止まる。同じ録音を続けて使わない（となりの半音の録音も借りる）。左は green、右は black（ちがうギター）
- すべりこみ（//@拍）は、フレットを1つずつ上がるように音の高さを動かす。ビブラートは付けない
- いちばん低い録音はミ（40）。それより低い音（弦を下げたギター。ドロップB なら 35 まで）は、ミの録音を、アンプの前で低く読みかえる（本物のバンドが使う「弦を下げるペダル」と同じやり方）"""
import sys, os, re, json
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dsp import *
from amp import nam, cab, FS
LIB = os.environ.get("PROSOUND", "/home/claude/pro") + "/guitar/"; PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}; _c = {}
LAYS = {"green": (["p", "mf", "f"], [68, 97], [7, 1.5, -1.5]), "black": (["p", "mf", "f"], [68, 97], [7, 1.5, -1.5]), "aco": (["1", "2", "3", "4"], [60, 80, 102], [8, 4, 1, -1.5])}      # 録音の強さの段・境・段のあいだの大きさの直し
def lib(g):
    if g in _c: return _c[g]
    ix = json.load(open(LIB + "guitar.json")); D = {}; M = LIB + f"guitar-meta-{g}.json"
    for k in ("ord", "stac", "rel", "hammer", "mute"):
        if f"{g}-{k}" in ix: v = ix[f"{g}-{k}"]; D[k] = (sf.read(LIB + f"{g}-{k}.flac", dtype="float32")[0], v["slot"], {(n, l, r): (i, pk) for i, (n, l, r, pk) in enumerate(v["items"])})
    if not os.path.exists(M):                                   # はじいた瞬間・高さのずれ・大きさを測る（最初の1回だけ）
        o = {}
        for kd in D:
            x, s, I = D[kd]
            for (n, l, r), (i, pk) in I.items():
                y = x[i * s:(i + 1) * s]; f = 440 * 2 ** ((n - 69) / 12); e = np.convolve(np.abs(y), np.ones(44) / 44, "same"); on = int(np.argmax(e > .3 * e[:SR // 5].max())); c = 0.0
                if kd in ("ord", "hammer"):
                    z = y[on + 5300:on + 5300 + int(.8 * SR)]; T = SR / f; Y = np.fft.rfft(z * np.hanning(len(z)), 4 * len(z)); ac = np.fft.irfft(np.abs(Y) ** 2)[:len(z)]; q = max(1, min(12, int(.25 * SR / T))); a = int(q * T - T * min(.45, .035 * q)); b = int(q * T + T * min(.45, .035 * q)) + 2; j = a + int(np.argmax(ac[a:b])); p = (ac[j - 1] - ac[j + 1]) / (2 * (ac[j - 1] - 2 * ac[j] + ac[j + 1])); c = float(1200 * np.log2(SR * q / (j + p) / f))
                o[f"{kd},{n},{l},{r}"] = [on, c, float(db(y[on:on + int(.3 * SR)] * pk))]
        json.dump(o, open(M, "w"))
    m = {}
    for k, v in json.load(open(M)).items(): kd, n, l, r = k.split(","); m[kd, int(n), l, int(r)] = v
    lv = {l: np.median([v[2] for k, v in m.items() if k[0] == "ord" and k[2] == l and 45 <= k[1] <= 69]) for l in LAYS[g][0]}; _c[g] = (D, m, lv); return _c[g]
_h = {}
def hiss(g):
    """線で直に録ったギターの、弱くはじいた録音のうち、録音機の「サー」が目立つもの（のびている所で、9kHz より上が、全体から −26dB より近い）。使わない（green の高い音の弱い段に多い）"""
    if g not in _h:
        f = LIB + f"guitar-hiss-{g}.json"
        if g == "aco": _h[g] = set(); return _h[g]      # マイクで録った鉄の弦は、高い所が鳴るのがふつうなので、見ない
        if not os.path.exists(f):
            x, s, I = lib(g)[0]["ord"]; o = []
            for (n, l, r), (i, _) in I.items(): y = x[i * s + int(.35 * SR):i * s + int(1.6 * SR)]; h = eq(y, *[hpf(9000)] * 3)[500:]; (db(h) - db(y) > -26) and o.append([n, l, r])
            json.dump(o, open(f, "w"))
        _h[g] = {tuple(k) for k in json.load(open(f))}
    return _h[g]
def play(x, rate):
    """x（44.1kHz）を 48kHz の列に読みかえる。rate は高さの比（数か列）"""
    r = np.asarray(rate, np.float64) * SR / FS
    pos = np.arange(int(len(x) / r) - 6) * r if r.ndim == 0 else np.cumsum(r) - r[0]; pos = pos[pos < len(x) - 6]
    y = np.concatenate([np.zeros(2, np.float32), resample_poly(x, 2, 1).astype(np.float32), np.zeros(6, np.float32)]); p = pos * 2 + 2; i = p.astype(np.int64); t = (p - i).astype(np.float32); a, b, c, d = y[i - 1], y[i], y[i + 1], y[i + 2]
    return b + .5 * t * (c - a + t * (2 * a - 5 * b + 4 * c - d + t * (3 * (b - c) + d - a)))
def parse(path, bpm=None):
    """→ [dict(stem, pan, role, k（音づくりの設定）, notes=[(始まり秒, 長さ秒, 高さ, 強さ, しゃくりの半音, しゃくりの秒, 止める音か)])]（弦1本ごと）"""
    j = json.load(open(path)); q = 60 / (bpm or j["bpm"]); O = []
    for p in j["parts"]:
        t = 0; N = []
        for x in p["notes"].split():
            n, r = x.split(":"); m = re.match(r"([\d.]+)([^%]*)(?:%(\d+))?", r); d = float(m[1])
            if n != "R":
                a = PC[n[0]] + (n[1] == "#") - (n[1] == "b"); a += 12 * (int(re.search(r"-?\d$", n)[0]) + 1); s = re.search(r"(/+)(?:@([\d.]+))?", m[2]); v = float(m[3] or 100) * (1.3 if "!" in m[2] else 1) * (.7 if "," in m[2] else 1)
                N.append((t * q, d * q, a, v, len(s[1]) if s else 0, float(s[2] or .2) * q if s else 0, "'" in m[2]))
            t += d
        O.append(dict(stem=p["stem"], pan=p.get("pan", 0), role=p["role"], k={k: v for k, v in p.items() if k not in ("notes", "role", "stem", "pan")}, notes=N))
    return O
def string(N, dur, g="green", seed=1, even=.55, vs=.09, rel=-7.0, trans=0, lat=.003):
    """弦1本の、直の音（48kHz）"""
    D, m, lv = lib(g); x, s, I = D["ord"]; xs, ss, Is = D.get("stac") or D["mute"]; xr, sr_, Ir = D["rel"]; rnd = np.random.default_rng(seed); n = int(dur * FS) + FS; out = np.zeros(n, np.float32); last = []
    for i, (t, d, p, v, sl, st_, mute) in enumerate(N):
        if t >= dur: break
        nx = N[i + 1][0] if i + 1 < len(N) else 1e9; w0 = min(86, p + trans); p = max(40, w0); LAY, EDGE, TRIM = LAYS[g]; l = LAY[int(np.searchsorted(EDGE, v + rnd.normal(0, 3)))]; kd = "stac" if mute else "ord"; T = Is if mute else I; bad = () if mute else hiss(g); up = 0.0
        if bad:                                                     # きれいな録音がない弱い段は、1つ強い段を、そのぶん小さく鳴らす
            while l != LAY[-1] and not any((p + q, l, r) in T and (p + q, l, r) not in bad for q in (0, -1, 1) for r in (1, 2, 3, 4)): z = LAY.index(l); l = LAY[z + 1]; up += lv[l] + TRIM[z + 1] - lv[LAY[z]] - TRIM[z]
        C = [(p + q, "f" if mute else l, r) for q in (0, 0, 0, -1, 1) for r in (1, 2, 3, 4) if (p + q, "f" if mute else l, r) in T and (p + q, r) not in last and (p + q, l, r) not in bad]; C = C if g != "aco" else sorted([k for k in T if k[1] == ("f" if mute else l) and (k[0], k[2]) not in last], key=lambda k: abs(k[0] - p) + rnd.uniform(0, 1.2))[:4]; C = C or [k for k in T if k[0] == p and k not in bad and k[1] == ('f' if mute else l)] or [k for k in T if k[0] == p]; k = C[rnd.integers(len(C))]; last = (last + [(k[0], k[2])])[-4:]; j, pk = T[k]; on, cents, L = m[(kd, *k)]
        base = 2 ** (((w0 - k[0]) * 100 - cents + rnd.normal(0, 1.5)) / 1200); src = (xs if mute else x)[j * (ss if mute else s):(j + 1) * (ss if mute else s)]
        if sl:                                                      # すべりこみ: 下のフレットではじいて、フレットを1つずつ上がる
            M = int(len(src) / base * FS / SR) + FS; tt = (np.arange(M) - on * FS / SR) / FS; u = np.clip(tt / st_, 0, 1); stp = u * sl; fr = np.floor(stp + 1e-9); w = np.clip((stp - fr) / .45, 0, 1); q = np.minimum(fr + w * w * (3 - 2 * w), sl); rate = base * 2 ** ((q - sl) / 12)
            y = play(src, rate)
        else: y = play(src, base)
        G = 10 ** ((even * (lv[l] - L) + (v - 92) * vs + TRIM[LAY.index(l)] - up) / 20) * pk; y = y * G; q = int(np.clip(on * .8, 10, 240)); y[:q] *= np.linspace(0, 1, q) ** 2; a0 = int(round((t + lat) * FS)) - int(on / base * FS / SR); e = min(t + d, nx); gap = nx - (t + d); f = .008 if gap < .03 else .03; e = (nx - .001 if gap < .03 else e) + lat; a = int(round((e - f) * FS)) - a0; b = a + int(f * FS)
        if b < len(y): a = max(a, 0); y = y[:b]; w = np.linspace(0, 1, b - a); y[a:b] *= np.cos(w * np.pi / 2) ** 2
        if a0 < 0: y = y[-a0:]; a0 = 0
        o = min(len(y), n - a0); 
        if o > 0: out[a0:a0 + o] += y[:o]
        if gap > .05 and d < 6 and rel > -40:                       # 弦を止める音
            h = min({q for q, _, _ in Ir}, key=lambda q: abs(q - p)); C = [r for q, _, r in Ir if q == h]; r = C[rnd.integers(len(C))]; j, pk = Ir[h, "f", r]; z = play(xr[j * sr_:(j + 1) * sr_], 2 ** ((w0 - h) / 12)) * pk * 10 ** ((rel - 3 * d + (v - 92) * vs) / 20); z[:400] *= np.linspace(0, 1, 400) ** 2; q = int((e - .016) * FS); o = min(len(z), n - q); out[q:q + o] += z[:o]
    return out[:int(dur * FS)]
# ── 音づくり: 弦 → (前の EQ) → 学習式アンプ → スピーカー（マイク2本まで）→ 後ろの EQ ──
A_ = "adventure-kid/"; J_ = "jester-dyne/"; D_ = "darkdays/"
# tgt: めざす明るさ（高さごとの量。dsp.BANDS の区切り）。人間が聞いて決めた前の音（ラブオールの音色 running-wall・ringing-arp・singing-sustain）を測ったもの
# アコギ（マイクで録った弦の音。アンプは通さない）
MIX1 = J_ + "greenback-4x12-01+" + D_ + "v30-2x12-cone-1in"; MIX5 = J_ + "greenback-4x12-05+" + D_ + "v30-2x12-edge-1in"
TONES = {
    "wall": dict(amp="marshall-jvm-g2", drive=.4, cab=J_ + "greenback-4x12-01", pre=[(hpf, 70)], post=[pk(400, 1.5, .8), pk(850, 2, .9), lpf(7500)], tgt=[-50, -14, -1.8, -1.4, -1.9, -.6, 0, -6.7, -33]),          # 走る壁・左（マーシャル系の浅い歪み）
    "wallR": dict(amp="marshall-jvm-g2", drive=.25, cab=J_ + "greenback-4x12-02", pre=[(hpf, 70)], post=[pk(450, 2, .8), pk(1200, 5, .7), lpf(7500)], tgt=[-53, -18, -8.7, -6.8, -1.3, -3.1, 0, -7, -35]),     # 走る壁・右
    # ラウドロック用（弦を下げたギター）。左右で、アンプの前の音づくり・箱・マイクを変える。低い弦のにごりは、アンプの前の hpf で切る（切りすぎると軽くなる）
    "loudL": dict(amp="darkdays-ss-highgain-di", drive=.13, cab=J_ + "greenback-4x12-01+" + D_ + "v30-2x12-cone-1in", pre=[(hpf, 90), (pk, 750, 3, .8)], post=[pk(380, -1.5, .9), pk(2700, 1.5, .9), lpf(9500)], tgt=[-42, -9, -1.0, -1.7, -2.8, -1.4, -.4, -7.6, -28]),
    "loudR": dict(amp="darkdays-ss-highgain-di", drive=.10, cab=J_ + "greenback-4x12-05+" + D_ + "v30-2x12-edge-1in", pre=[(hpf, 95), (pk, 900, 3, .8)], post=[pk(420, -2, .9), pk(3200, 1.5, .9), lpf(9500)], tgt=[-42, -10.5, -1.8, -2.4, -2.2, -.8, -.4, -7.2, -28]),
    "openL": dict(amp="marshall-jvm-g2", drive=.15, cab=J_ + "greenback-4x12-01+" + D_ + "v30-2x12-cone-1in", pre=[(hpf, 85)], post=[pk(400, .5, .8), lpf(9000)], tgt=[-46, -11.5, -1.2, -1.4, -1.9, -.9, -.4, -7.4, -30]),
    "openR": dict(amp="marshall-jvm-g2", drive=.11, cab=J_ + "greenback-4x12-02+" + D_ + "v30-2x12-edge-1in", pre=[(hpf, 90)], post=[pk(500, .5, .8), pk(1200, 1.5, .7), lpf(9000)], tgt=[-48, -13, -2.8, -3.0, -1.2, -1.2, -.4, -7.4, -30]),
    "crunch": dict(amp="marshall-jvm-g2", drive=.12, cab=J_ + "greenback-4x12-01", pre=[(hpf, 80), (hs, 2500, 3)], post=[pk(300, -1.5, .9)], tgt=None),
    "lead": dict(amp="darkdays-ss-highgain-di", drive=.14, cab=MIX1, pre=[(hpf, 110), (pk, 900, 3, .7)], post=[pk(4000, -2, .9)], tgt=[-58, -29, -19.5, -12.8, -5.7, 0, -1.6, -9.1, -28]),                     # 歌うリード（左）
    "leadR": dict(amp="darkdays-ss-highgain-di", drive=.14, cab=MIX5, pre=[(hpf, 110), (pk, 700, 4, .7), (hs, 3000, -2)], post=[pk(4000, -2, .9)], tgt=[-58, -24, -19.5, -13, 0, -5, -4.5, -11, -36]),          # 歌うリード（右。少し丸い）
    "ring": dict(amp="darkdays-ss-highgain-di", drive=1.0, cab=J_ + "brutal-4x12-11", pre=[(hpf, 110), (hs, 2500, 3)], post=[pk(300, 2, .8), pk(3500, -3, .9)], tgt=[-50, -20, -11.7, -5.1, -4.7, 0, -1, -7.7, -27]),
    "clean": dict(amp=None, drive=.3, cab=J_ + "greenback-4x12-03", pre=[(hpf, 75), (pk, 2500, 3, .7), (hs, 5000, 4)], post=[pk(280, -2.5, .9), hs(4500, 4)], tgt=[-61, -16, 0, -1, -5.8, -11.7, -15, -31, -46]),   # 澄んだ音（歪みなし）
    # アコギ: 目標は、マーティンのアコギの録音16個（Discord GM Bank の 026）を、同じ高さの割合でならべて測った明るさ。soft は、高い所を少しおさえた、やわらかい版
    "acoustic": dict(amp="mic", pre=[(hpf, 75)], post=[pk(230, -3, 1.0), pk(2600, -2, .8)], tgt=[-65, -3.7, 0, -1.9, -8.5, -11.9, -11.9, -20.7, -34.9]),
    "acoustic-soft": dict(amp="mic", pre=[(hpf, 75)], post=[pk(230, -3, 1.0), pk(2600, -2, .8)], tgt=[-65, -3.7, 0, -1.9, -8.5, -13, -15, -24, -38]),
    "strum": dict(amp=None, drive=.5, cab=J_ + "greenback-4x12-01+" + D_ + "v30-2x12-cone-1in", pre=[(hpf, 90), (pk, 2500, 3, .7), (hs, 5000, 4)], post=[hs(4000, 3)], tgt=[-45, -16, -4, -3, -3, -6, -9, -20, -40]),    # 澄んだかき鳴らし（歪みの壁に重ねて、和音の1音ずつを聞かせる）
}
def fft_eq(x, tgt, sr=SR, lim=7.0, tilt=0.0):
    """9つの帯の大きさ（ltas と同じ区切り）を tgt に近づける、なめらかな線形位相の EQ"""
    c = np.sqrt([a * b for a, b in BANDS]); g = np.asarray(tgt) - np.max(tgt) - (ltas(x, sr) - ltas(x, sr).max()); w = 10 ** (np.asarray(tgt) / 10); g = g - np.average(g, weights=w); g = np.clip(g, -lim, lim); f = np.fft.rfftfreq(4096, 1 / sr); G = np.interp(np.log2(np.maximum(f, 20)), np.log2(c), g) + tilt * np.log2(np.maximum(f, 60) / 800).clip(-3, 3)
    h = np.fft.irfft(10 ** (G / 20)); h = np.roll(h, 2048) * np.hanning(4096); from scipy.signal import oaconvolve; y = oaconvolve(x, h[:, None] if x.ndim > 1 else h, axes=0)[2048:2048 + len(x)]; return y.astype(np.float32), g
def tone(x, name, drive=None, tgt=0, show=False, **k):
    """弦の直の音（48kHz・1本）→ 仕上げた音（44.1kHz・1本）"""
    T = {**TONES[name], **k}; tgt = T["tgt"] if isinstance(tgt, int) else tgt; act = x[np.abs(x) > 1e-4]
    if len(act) < 1000: return np.zeros(int(len(x) * SR / FS) + 1, np.float32)
    x = eq(x, *[f(*a, sr=FS) for f, *a in T["pre"]]); x = x * 10 ** ((-26 - db(act)) / 20); d = T.get("drive", 1.0) if drive is None else drive
    if T["amp"] == "mic": y = resample_poly(x, 147, 160).astype(np.float32); y = eq(y, *T["post"]); y = comp(y, db(y[np.abs(y) > 1e-4]) + 4, 2.5, 12, 120, 8, 0, rms=2); return fft_eq(y, tgt, lim=14)[0] if tgt is not None else y
    if T["amp"]: y = nam(x * d, T["amp"])
    else: y = sat(x * 4 * d, 1.0, 1, asym=.15, os_=2) / 4
    y = cab(y, T["cab"]); y = resample_poly(y, 147, 160).astype(np.float32); y = eq(y, *T["post"])
    if tgt is not None: y, g = fft_eq(y, tgt); show and print("   明るさの直し", name, np.round(g, 1))
    return y
def pan(x, p): a = (np.clip(p, -1, 1) + 1) * np.pi / 4; return np.stack([x * np.cos(a), x * np.sin(a)], 1).astype(np.float32)
