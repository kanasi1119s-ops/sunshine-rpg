#!/usr/bin/env python3
"""プロ音源（新しいシンセ）: 波形の表から音を作る計算（synth.c）と、仕上げの道具（広がり・帯ごとの圧縮・響き・ポンプ・テープのゆれ）
使い方: play(patch, [(秒, 長さ, 高さ, 強さ)], 長さ) → 左右の音（44.1kHz）"""
import os, sys, ctypes as C, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dsp import *; from dsp import plate as _plate
from scipy.signal import oaconvolve
H = os.path.dirname(os.path.abspath(__file__)); so = "/tmp/prosound-synth.so"
if not os.path.exists(so) or os.path.getmtime(so) < os.path.getmtime(H + "/synth.c"): subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", "-o", so, H + "/synth.c", "-lm"], check=True)
_l = C.CDLL(so); TN, NOCT, FS = 2048, 11, 88200
def _mip(sp):
    """倍音の表（複素数。[1]＝基音）→ オクターブごとに、高すぎる倍音を切った波形"""
    o = []
    for k in range(NOCT):
        top = 20.0 * 2 ** k; m = max(1, int(21000 / top)); F = np.zeros(TN // 2 + 1, complex); n = min(len(sp) - 1, m, TN // 2 - 1); F[1:n + 1] = sp[1:n + 1] * np.minimum(1, (m + 1 - np.arange(1, n + 1)) / max(1, m * .12)); y = np.fft.irfft(F * TN / 2, TN); o.append(np.concatenate([y[-1:], y, y[:3]]))
    return np.array(o, np.float32)
h_ = np.arange(1025); hh = np.maximum(h_, 1)
def _sp(a, ph=None): z = a * np.exp(1j * (-np.pi / 2 + (0 if ph is None else ph))); z[0] = 0; return z
def _norm(f): y = [_mip(s) for s in f]; g = max(np.sqrt((t[0] ** 2).mean()) for t in y); return np.array(y) / g * .5
def _form(f0, F, tilt=1.0):
    """声の形の倍音（F = [(Hz, 幅Hz, 強さ)]。f0 は作るときの高さ）"""
    f = h_ * f0; a = sum(g / (1 + ((f - c) / w) ** 2) for c, w, g in F) + .004; return _sp(a / hh ** tilt, np.random.default_rng(4).uniform(-.6, .6, 1025))
def tables():
    saw = _sp(1 / hh); sq = _sp((h_ % 2) / hh); tri = _sp((h_ % 2) / hh ** 2.0 * np.where((h_ // 2) % 2, -1, 1)); sin = _sp((h_ == 1) * 1.0); R = np.random.default_rng(8); T = {}
    T["sine"] = _norm([sin]); T["saw"] = _norm([saw]); T["square"] = _norm([sq]); T["tri"] = _norm([tri]); T["round"] = _norm([sin, _sp((h_ > 0) / hh ** 3.0), _sp((h_ > 0) / hh ** 2.2), _sp((h_ > 0) / hh ** 1.5), saw])      # 丸い → のこぎり
    T["pulse"] = _norm([_sp(np.abs(np.sin(np.pi * h_ * w)) / hh, np.where(np.sin(np.pi * h_ * w) < 0, np.pi, 0)) for w in (.5, .4, .3, .2, .12, .06)])                                                   # 幅が変わる
    T["glass"] = _norm([_sp((np.isin(h_, [1, 2, 5, 9]) * 1.0) / hh ** .8), _sp((np.isin(h_, [1, 3, 7, 11, 16]) * 1.0) / hh ** .6), _sp((np.isin(h_, [1, 4, 6, 13, 19, 27]) * 1.0) / hh ** .5)])
    T["organ"] = _norm([_sp(np.isin(h_, [1, 2, 3]) * np.array([0, 1, .8, .6] + [0] * 1021)), _sp(sum((h_ == k) * a for k, a in ((1, 1), (2, .9), (3, .7), (4, .5), (6, .4), (8, .3)))), _sp(sum((h_ == k) * a for k, a in ((1, .8), (2, .6), (4, .9), (8, .6), (12, .35), (16, .3))))])
    T["digital"] = _norm([_sp(np.exp(-((h_ - c) / w) ** 2) + (h_ == 1) * .8 + (h_ == 2) * .3, R.uniform(0, 6.28, 1025)) for c, w in ((3, 2), (6, 2.5), (10, 3), (15, 4), (22, 6), (30, 8))])                       # 山が動く
    T["voice"] = _norm([_form(220, F, .5) for F in ([(320, 60, 1), (800, 90, .35), (2400, 160, .12), (3300, 220, .06)], [(480, 70, 1), (900, 100, .7), (2500, 170, .14), (3400, 220, .08)], [(780, 90, 1), (1250, 110, .75), (2650, 180, .25), (3700, 240, .12)], [(560, 80, 1), (1900, 140, .55), (2650, 190, .35), (3800, 240, .14)], [(300, 60, 1), (2300, 150, .5), (3050, 200, .4), (4000, 260, .16)])])    # う→お→あ→え→い
    T["growl"] = _norm([_sp(1 / hh * (1 + 5 * np.exp(-((h_ - c) / (c * .22 + 1)) ** 2) + 3 * np.exp(-((h_ - c * 2.6) / (c * .3 + 1)) ** 2)) * np.where(h_ > c * 4, .25, 1), (h_ * .7) % 6.28) for c in (3, 5, 8, 12, 18, 26, 36)])
    T["reed"] = _norm([_sp((h_ % 2 + .35) / hh ** 1.2 * (1 + 2 * np.exp(-((h_ - 7) / 3) ** 2))), _sp((h_ % 2 + .6) / hh ** .9 * (1 + 2 * np.exp(-((h_ - 11) / 5) ** 2)))])
    return T
_T = tables(); NM = list(_T); _W = np.concatenate([_T[n].reshape(-1) for n in NM]).astype(np.float32); _Fr = np.array([len(_T[n]) for n in NM], np.int32); _Of = np.cumsum([0] + [_T[n].size for n in NM][:-1]).astype(np.int64)
OSC = dict(wt="saw", pos=0, posEnv=0, posLfo=0, lev=0, semi=0, cent=0, uni=1, det=0, spr=0, phr=1)
DEF = dict(o1={}, o2={}, o3={}, fm=0, fmEnv=0, fmVel=0, fmKey=0, noise=0, noiseHp=3000, noiseEnv=0, filt=2, cut=8000, res=.1, cEnv=0, cKey=.3, cVel=0, cLfo=0, drive=0, amp=(.003, 0, .5, .6, .08), fenv=(.002, 0, .3, .0, .1), menv=(.001, 0, .15, 0, .1), lfoR=2, lfoS=0, lfoFade=0, lfoGlob=1, pEnv=0, vib=0, vibR=5.2, vibD=.3, glide=0, velAmp=.6, drift=1.5, aLfo=0, sat=0)
def pack(p):
    q = {**DEF, **p}; o = []
    for k in ("o1", "o2", "o3"): z = {**OSC, **q[k]}; o += [NM.index(z["wt"]), z["pos"], z["posEnv"], z["posLfo"], z["lev"], z["semi"], z["cent"], z["uni"], z["det"], z["spr"], z["phr"]]
    o += [q["fm"], q["fmEnv"], q["fmVel"], q["fmKey"], q["noise"], q["noiseHp"], q["noiseEnv"], q["filt"], q["cut"], q["res"], q["cEnv"], q["cKey"], q["cVel"], q["cLfo"], q["drive"], *q["amp"], *q["fenv"], *q["menv"], q["lfoR"], q["lfoS"], q["lfoFade"], q["lfoGlob"], q["pEnv"], q["vib"], q["vibR"], q["vibD"], q["glide"], q["velAmp"], q["drift"], q["aLfo"], q["sat"]]; return np.array(o, float)
def raw(p, ev, dur, seed=1, mono=False, panr=0.0):
    """音の並びを鳴らす。mono＝1音ずつ（重なった音は、つなげてすべらせる）"""
    ev = sorted(ev); V = []; Pt = []; R = np.random.default_rng(seed)
    if mono:
        i = 0
        while i < len(ev):
            j = i; pt = [(ev[i][0], ev[i][2])]; e = ev[i][0] + ev[i][1]
            while j + 1 < len(ev) and ev[j + 1][0] < e + .004: j += 1; pt.append((ev[j][0], ev[j][2])); e = ev[j][0] + ev[j][1]
            V.append([ev[i][0], e, ev[i][3] / 127, len(Pt), len(pt), 0]); Pt += pt; i = j + 1
    else:
        for t, d, n, v in ev: V.append([t, t + d, v / 127, len(Pt), 1, R.uniform(-panr, panr)]); Pt.append((t, n))
    N = int(dur * FS) + 64; out = np.zeros(2 * N, np.float32); V = np.array(V, float); Pt = np.array(Pt, float); P = pack(p); f = lambda a, t: a.ctypes.data_as(C.POINTER(t))
    _l.synth_run(f(_W, C.c_float), f(_Fr, C.c_int), f(_Of, C.c_long), f(P, C.c_double), f(V, C.c_double), len(V), f(Pt, C.c_double), f(out, C.c_float), C.c_long(N), C.c_double(FS), C.c_long(seed)); return resample_poly(out.reshape(-1, 2), 1, 2, axis=0)[:int(dur * SR)].astype(np.float32)
# ---- 仕上げの道具 ----
def width(x, w): m = x.mean(1, keepdims=True); return m + (x - m) * w
def monolow(x, f=140):
    """低い所はまん中へ（左右でぶつからない）"""
    lo = eq(x, lpf(f), lpf(f)); hi = x - lo; return hi + lo.mean(1, keepdims=True)
def monobass(x, f=130):
    """低い所を、しっかりまん中へ: 左右の差の音から、f より下を急に切る（monolow は f の近くに左右の差が残る。前の曲の音を変えないために、別の道具にした）"""
    m = x.mean(1, keepdims=True); d = eq((x[:, :1] - x[:, 1:]) * .5, hpf(f, .541), hpf(f, 1.307)); return np.concatenate([m + d, m - d], 1).astype(np.float32)
def ott(x, amt=.35, up=1.0):
    """帯ごとに、大きい所をおさえ、小さい所を持ち上げる（今の電子音楽の、つまった明るさ）"""
    o = 0; a = eq(x, lpf(160), lpf(160)); c = eq(x, hpf(2600), hpf(2600)); b = x - a - c
    for q, g in ((a, 0), (b, 0), (c, 1.5)):
        L = db(q[np.abs(q).max(1) > 1e-5]) if (np.abs(q) > 1e-5).any() else -90; y = comp(q.copy(), L - 4, 4, 12, 110, 8, 4, rms=6); par = comp(q.copy(), L - 26, 6, 3, 90, 8, 0, rms=3); par *= 10 ** ((L - db(par[np.abs(par).max(1) > 1e-5]) if (np.abs(par) > 1e-5).any() else 0) / 20); o = o + (y * .6 + par * .5 * up) * 10 ** (g / 20)
    return x * (1 - amt) + o * amt
def pump(x, bpm, depth=.7, rel=.32, step=1.0, t0=0.0):
    """キックに合わせて、音がへこんでもどる（step 拍ごと）"""
    t = np.arange(len(x)) / SR - t0; b = 60 / bpm * step; p = np.mod(t, b); k = np.clip(p / (b * rel * 2.2), 0, 1); g = 1 - depth * (1 - k ** 1.6 * (2 - k)) * (t >= -1e-3); return x * g[:, None].astype(np.float32)
def verb(x, sec, lv, pre=18, lo=260, hi=9000, seed=3): return x + _plate(x, sec, pre, lo, hi, seed) * 10 ** (lv / 20)
def shimmer(x, sec=4, lv=-14, seed=3):
    """響きの中に、1オクターブ上の光るような響きを足す"""
    w = _plate(x, sec, 40, 500, 8000, seed); n = len(w); g = 4096; hop = 1024; W = np.hanning(g); o = np.zeros((n + g, 2)); 
    for i in range(0, n // 2 - g, hop // 2): s = w[2 * i:2 * i + 2 * g:2][:g]; k = 2 * i; m = min(g, len(s)); o[k:k + m] += s[:m] * W[:m, None] * .5
    return x + _plate(o[:n].astype(np.float32), sec * .8, 10, 700, 9000, seed + 1) * 10 ** (lv / 20)
def echo(x, bpm, beats=.75, fb=.35, lv=-14, lo=400, hi=5000):
    """やまびこ（左右交互・うすく）"""
    d = int(60 / bpm * beats * SR); y = eq(x.mean(1, keepdims=True) * np.ones(2, np.float32), hpf(lo), lpf(hi)); o = np.zeros_like(x); g = 1.0
    for k in range(1, 7):
        if k * d >= len(x) or g < .02: break
        z = y[:len(x) - k * d] * g; o[k * d:] += z * np.array([1.0, .35] if k % 2 else [.35, 1.0], np.float32); g *= fb
    return x + o * 10 ** (lv / 20)
def ens(x, dep=.0022, rate=.6, mix=.4):
    """ゆっくりした、うすい広がり（シンセ用。ギターには使わない）"""
    n = len(x); t = np.arange(n) / SR; o = np.zeros_like(x)
    for c in range(2):
        for ph in (0, 2.1, 4.2): d = (.011 + dep * np.sin(2 * np.pi * rate * t + ph + c * 1.3)) * SR; o[:, c] += np.interp(np.arange(n) - d, np.arange(n), x[:, c], left=0) / 1.8
    return (x * (1 - mix * .5) + o * mix).astype(np.float32)
def tape(x, wow=.0016, drive=1.4, lp=9000, noise=-70, seed=9):
    n = len(x); t = np.arange(n) / SR; w = wow * SR * (np.sin(2 * np.pi * .47 * t) + .3 * np.sin(2 * np.pi * 3.7 * t + 1) + .5 * np.sin(2 * np.pi * .19 * t + 2)) / (2 * np.pi * .47) * .5; p = np.clip(np.arange(n) - w - w.min(), 0, n - 1); y = np.stack([np.interp(p, np.arange(n), x[:, c]) for c in range(2)], 1).astype(np.float32); R = np.random.default_rng(seed); return eq(sat(y / .4, drive, .8) * .4, lpf(lp), pk(180, 1.5, .8)) + eq(R.normal(0, 1, y.shape).astype(np.float32), hpf(500), lpf(6000)) * 10 ** (noise / 20)
def norm(x, rms=-18): q = x[np.abs(x).max(1) > 1e-4]; return x * 10 ** ((rms - (db(q) if len(q) else 0)) / 20)
