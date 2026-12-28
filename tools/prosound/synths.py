#!/usr/bin/env python3
"""プロ音源（新しいシンセいろいろ）: synth.c で計算した音に、広がり・帯ごとの圧縮・響きを付けて仕上げる
使い方: play([(秒, 長さ, 高さ, 強さ)], 長さ, "名前", bpm) → 左右の音。フルートやオカリナのような音・上がっていく効果音は作らない（人間の好み）"""
import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import synth as W; from dsp import *; from kits import match
S = lambda p, ev, dur, seed=3, **k: W.raw(p, ev, dur, seed, **k)
OPT = {}      # 曲の中で使うときの決めごと: pump=0（音の中の、拍ごとのへこみを付けない。へこませるのは、混ぜるときにキックに合わせて）・echo=0（やまびこを付けない）・close=1（超のこぎり: 当たった瞬間だけ明るく、すぐに閉じる。ほかの音の場所があく）
_pump = lambda x, bpm, dep, *a: W.pump(x, bpm, OPT.get("pump", dep), *a) if OPT.get("pump", dep) else x
_echo = lambda x, *a: W.echo(x, *a) if OPT.get("echo", 1) else x
VOW = dict(a=[(860, 95, 0), (1320, 120, -4), (2800, 190, -14), (3900, 260, -20)], i=[(330, 60, 0), (2450, 160, -13), (3150, 210, -15), (4100, 280, -20)], u=[(370, 60, 0), (900, 90, -9), (2600, 180, -26), (3500, 240, -30)], e=[(560, 75, 0), (1950, 150, -8), (2800, 200, -13), (3900, 270, -20)], o=[(500, 70, 0), (930, 95, -5), (2650, 180, -21), (3600, 240, -27)])
def bp(x, f, bw):
    w = 2 * np.pi * f / SR; q = f / bw; a = np.sin(w) / (2 * q); return sosfilt(np.array([[a / (1 + a), 0, -a / (1 + a), 1, -2 * np.cos(w) / (1 + a), (1 - a) / (1 + a)]]), x, axis=0).astype(np.float32)
def vowel(x, track, shift=1.0, keep=.06):
    """声の道（のど・口）の形: track=[(秒, 母音)] で、なめらかに変わる"""
    n = len(x); t = np.arange(n) / SR; o = eq(x, lpf(500)) * keep
    for v in sorted({v for _, v in track}):
        w = np.zeros(n, np.float32)
        for i, (a, u) in enumerate(track):
            if u != v: continue
            b = track[i + 1][0] if i + 1 < len(track) else 1e9; r = .045; w = np.maximum(w, np.clip((t - a) / r + .5, 0, 1) * np.clip((b - t) / r + .5, 0, 1) if i else np.clip((b - t) / r + .5, 0, 1))
        if w.max() <= 0: continue
        o = o + sum(bp(x, f * shift, b_) * 10 ** (g / 20) for f, b_, g in VOW[v]) * w[:, None]
    return o.astype(np.float32)
def gate(x, bpm, pat, t0=0.0, dep=1.0, sm=.012):
    """16分の型で、音を切ったり通したりする"""
    st = 60 / bpm / 4; n = len(x); t = np.arange(n) / SR - t0; i = np.floor(np.maximum(t, 0) / st).astype(int) % len(pat); P = np.array([{"o": 1, "x": .62, ".": 0, "-": .3}[c] for c in pat], np.float32); g = P[i]; k = int(sm * SR); g = np.convolve(g, np.hanning(k) / np.hanning(k).sum(), "same"); return x * (1 - dep * (1 - g))[:, None].astype(np.float32)
def grains(x, dur, seed=5, n_=900, lo=.05, hi=.19):
    """音をこまかいつぶに切って、ばらまく（高さは もと・1オクターブ上・下）"""
    R = np.random.default_rng(seed); o = np.zeros((int(dur * SR) + SR, 2), np.float32); m = x.mean(1); L = len(m)
    for _ in range(n_):
        t = R.uniform(0, dur - .3); g = int(R.uniform(lo, hi) * SR); r = R.choice([1, 1, 2, 2, .5], p=[.3, .2, .3, .1, .1]); s = int(np.clip(t * SR - R.uniform(0, .35) * SR, 0, L - g * r - 4)); p = s + np.arange(g) * r
        if p[-1] >= L - 1: continue
        z = np.interp(p, np.arange(int(p[0]) - 1 if p[0] > 1 else 0, int(p[-1]) + 3), m[int(p[0]) - 1 if p[0] > 1 else 0:int(p[-1]) + 3]) * np.hanning(g) * R.uniform(.4, 1); a = int(t * SR); w = R.uniform(-.95, .95); o[a:a + g] += z[:, None].astype(np.float32) * np.array([np.cos((w + 1) * np.pi / 4), np.sin((w + 1) * np.pi / 4)], np.float32)
    return o[:int(dur * SR)]
def string(ev, dur, bright=.5, dec=1.0, seed=3):
    """弦をはじく計算（はじいた波が、行ったり来たりしながら消えていく）。金属っぽさは bright"""
    out = np.zeros((int(dur * SR) + 4 * SR, 2), np.float32); R = np.random.default_rng(seed)
    for t, d, p, v in ev:
        f = 440 * 2 ** ((p - 69) / 12); n = int(2.6 * SR); N = SR / f; q = v / 127; k = np.arange(1, int(min(60, 15000 / f)) + 1); B = 2.2e-4 * (f / 220) ** .6; fk = f * k * np.sqrt(1 + B * k * k); pos = .17; a = np.abs(np.sin(np.pi * k * pos)) / k ** (1.35 - .55 * bright * q); tau = dec * 1.5 * (220 / f) ** .35 / (1 + .045 * k ** 1.25); tt = np.arange(n) / SR; y = np.zeros((n, 2), np.float32)
        for i in range(len(k)):
            if fk[i] > 16000: break
            e = np.exp(-tt / tau[i]); w = 2 * np.pi * fk[i] * tt; det = R.normal(0, .0004); y[:, 0] += (a[i] * e * np.sin(w * (1 + det))).astype(np.float32); y[:, 1] += (a[i] * e * np.sin(w * (1 - det) + .2)).astype(np.float32)
        y *= (.35 + .65 * q) * np.minimum(1, tt / .0008)[:, None].astype(np.float32); r = np.maximum(tt - d - .05, 0); y *= np.exp(-r / .18)[:, None].astype(np.float32); s = int(t * SR); m = min(n, len(out) - s); out[s:s + m] += y[:m]
    return out[:int(dur * SR)]
Z = dict(o1={}, o2={}, o3={})
def build(name, ev, dur, bpm, grid=None):
    b = 60 / bpm; T0 = min(e[0] for e in ev) if grid is None else grid; hi = [e for e in ev if e[2] >= 48]
    if name == "supersaw":
        x = S(dict(o1=dict(wt="saw", lev=.5, uni=9, det=21, spr=1), o2=dict(wt="saw", lev=.26, uni=7, det=13, spr=1, semi=12), o3=dict(wt="saw", lev=.2, uni=3, det=6, spr=.35, semi=-12), noise=.02, noiseHp=6000, **(dict(filt=2, cut=1600, cKey=.2, cEnv=2.5, fenv=(.004, 0, .14, .4, .2), amp=(.004, 0, .45, .65, .10)) if OPT.get("close") else dict(filt=1, cut=8500, cKey=.2, cEnv=.6, fenv=(.004, 0, .5, .4, .2), amp=(.004, 0, 1.4, .85, .14))), velAmp=.3), ev, dur); x = W.ott(W.norm(eq(x, hpf(140), pk(420, -2, .9)), -20), .3); x = W.verb(x, 1.9, -15); return _pump(W.monolow(x, 200), bpm, .72, .34, 1, T0)
    if name == "hardsaw":      # ラウド系: 深く歪ませて、前へ押し出すスーパーソー（低い所はギターにゆずる）
        x = S(dict(o1=dict(wt="saw", lev=.5, uni=9, det=26, spr=1), o2=dict(wt="saw", lev=.3, uni=5, det=16, spr=.9, semi=12), o3=dict(wt="growl", pos=.3, lev=.28, uni=3, det=10, spr=.6, semi=-12), filt=1, cut=7200, cKey=.2, cEnv=.8, fenv=(.002, 0, .3, .5, .1), amp=(.002, 0, 1.2, .9, .05), velAmp=.3), ev, dur); x = W.norm(eq(x, hpf(150)), -20); x = sat(x * 5, 2.4, .85, os_=4) / 5; x = W.ott(eq(x, pk(420, -2.5, .9), pk(2200, 1.5, .7), hs(7500, -3)), .4); return W.monolow(W.verb(x, 1.3, -16), 200)
    if name == "glimmer":      # ラウド系: 歪みの壁のうしろで光る和音。壁とぶつかる 350Hz から下を切り、左右に広げて、8分でゆっくりまたたく
        x = S(dict(o1=dict(wt="saw", lev=.28, uni=7, det=12, spr=1), o2=dict(wt="glass", pos=.1, posLfo=.2, lev=.34, semi=12, uni=3, det=7, spr=1), o3=dict(wt="sine", lev=.16, semi=24), noise=.02, noiseHp=5000, filt=2, cut=5200, cKey=.2, cLfo=.5, lfoR=1 / (b * 8), amp=(.10, 0, 3, .95, 1.0), velAmp=.25), ev, dur); x = gate(eq(W.norm(x, -20), hpf(330), hpf(260), pk(2600, 1.5, .8), hs(5000, 4)), bpm, "ooxxooxxooxxooxx", T0, .5, .05); return W.shimmer(W.verb(W.width(x, 1.25), 4.8, -7), 4.4, -15)
    if name == "wobble":      # ラウド系: 拍に合わせて、口をあけしめするようにうなる低音。ev の5つめに「1拍に何回」を書ける（なければ 2・3・4… と変わる）
        E4 = [tuple(e[:4]) for e in ev]; q = W.norm(S(dict(o1=dict(wt="growl", pos=.25, lev=.5, uni=3, det=9, spr=.6), o2=dict(wt="saw", lev=.3, uni=3, det=14, spr=.8), filt=0, amp=(.003, 0, 2, .95, .03), velAmp=.2, glide=.02), E4, dur, mono=True), -20); q = sat(q * 5, 2.0, .85, os_=4) / 5; t = np.arange(len(q)) / SR; c = np.zeros(len(q)); L = sorted(ev, key=lambda e: e[0])
        for i, e in enumerate(L): r = e[4] if len(e) > 4 else (2, 3, 4, 2, 6, 3)[i % 6]; i0 = int(e[0] * SR); i1 = int((L[i + 1][0] if i + 1 < len(L) else dur) * SR); c[i0:i1] = (.5 + .5 * np.cos(2 * np.pi * r * (t[i0:i1] - e[0]) / b)) ** 1.3
        k = int(.004 * SR); c = np.convolve(c, np.ones(k) / k, "same"); F = (170, 340, 700, 1400, 2600, 4200); pos = c * (len(F) - 1); o = np.zeros_like(q)
        for i, f in enumerate(F): o += eq(q, lpf(f, 1.5), lpf(f * 1.25)) * np.maximum(0, 1 - np.abs(pos - i))[:, None].astype(np.float32)
        s_ = W.norm(S(dict(o1=dict(wt="sine", lev=.9, phr=0), filt=0, amp=(.003, 0, 2, .95, .04), velAmp=.2, glide=.02), E4, dur, mono=True), -20); return W.monolow(W.ott(W.norm(eq(o, hpf(110)), -18), .35) + s_ * .42, 200)
    if name == "popchord":      # 当たった瞬間だけ明るく、0.1秒でやわらかくなる（広げすぎない重ね）。へこみは付けない（曲のキックに合わせて、混ぜるときに作る）
        x = S(dict(o1=dict(wt="saw", lev=.5, uni=7, det=10, spr=1), o2=dict(wt="saw", lev=.28, uni=5, det=6, spr=1, semi=12), o3=dict(wt="sine", lev=.22, semi=-12), filt=2, cut=1400, res=.08, cKey=.3, cEnv=3.8, cVel=.6, fenv=(.003, 0, .10, .22, .12), amp=(.004, 0, 1.4, .85, .12), velAmp=.3), ev, dur); x = W.ott(W.norm(eq(x, hpf(140), pk(420, -1.5, .9)), -20), .15); return W.monolow(W.verb(x, 1.9, -14), 200)
    if name == "futurechord":
        x = S(dict(o1=dict(wt="saw", lev=.45, uni=9, det=19, spr=1), o2=dict(wt="pulse", pos=.3, lev=.2, uni=5, det=12, spr=.9), o3=dict(wt="sine", lev=.2, semi=-12), filt=2, cut=1300, res=.12, cKey=.25, cEnv=2.3, fenv=(.16, 0, .55, .45, .2), cLfo=.9, lfoS=0, lfoR=1 / (b / 3), lfoGlob=1, lfoFade=.12, amp=(.075, 0, 1.2, .9, .1), velAmp=.25), ev, dur); x = W.ott(W.norm(eq(x, hpf(120)), -20), .4); return W.monolow(W.verb(x, 1.6, -16), 180)
    if name == "glasspluck":
        x = S(dict(o1=dict(wt="sine", lev=.7, phr=0), o2=dict(wt="sine", lev=0, semi=19.02, phr=0), o3=dict(wt="glass", lev=.22, pos=.2, posEnv=.6, uni=2, det=5, spr=.9), fm=.05, fmEnv=1.5, fmVel=.8, fmKey=.4, menv=(.0008, 0, .11, 0, .1), filt=1, cut=8500, amp=(.001, 0, .42, 0, .28), velAmp=.7), ev, dur, panr=.35); return W.verb(_echo(eq(W.norm(x, -20), hpf(180)), bpm, .75, .3, -19), 1.8, -13)
    if name == "softpluck":
        x = S(dict(o1=dict(wt="round", pos=.5, posEnv=.3, lev=.6, uni=2, det=5, spr=.6), o3=dict(wt="sine", lev=.2, semi=-12, phr=0), menv=(.001, 0, .07, 0, .05), filt=2, cut=620, cKey=.55, cEnv=2.4, cVel=1.6, fenv=(.001, 0, .085, .05, .08), amp=(.0015, 0, .34, .0, .16), velAmp=.65), ev, dur, panr=.2); return W.verb(W.norm(eq(x, hpf(120)), -20), 1.5, -15)
    if name == "bell":
        x = S(dict(o1=dict(wt="sine", lev=.6, phr=0), o2=dict(wt="sine", lev=0, semi=21.69, phr=0), o3=dict(wt="sine", lev=.12, semi=29.2, phr=0), fm=.12, fmEnv=1.1, fmVel=.8, fmKey=.5, menv=(.0008, 0, .5, .15, .3), filt=1, cut=9000, amp=(.0012, 0, 1.3, 0, 1.0), velAmp=.75), ev, dur, panr=.5); return W.shimmer(W.verb(eq(W.norm(x, -20), hpf(260), hs(6000, -2)), 3.2, -10), 4, -20)
    if name == "airpad":
        x = S(dict(o1=dict(wt="saw", lev=.24, uni=7, det=17, spr=1), o2=dict(wt="sine", lev=.3, semi=12, uni=2, det=4, spr=1), noise=.13, noiseHp=2400, filt=1, cut=3800, cKey=.2, cLfo=.5, lfoR=.17, amp=(.45, 0, 3, .9, 1.1), velAmp=.3), ev, dur); return W.verb(W.width(eq(W.norm(x, -20), hpf(260), hs(5000, 2)), .85), 4.8, -8)
    if name == "deeppad":
        x = S(dict(o1=dict(wt="round", pos=.72, lev=.5, uni=5, det=10, spr=.9), o2=dict(wt="saw", lev=.2, uni=3, det=7, spr=.5, semi=-12), filt=2, cut=520, cKey=.35, res=.15, cLfo=.7, lfoR=.13, cEnv=.8, fenv=(.8, 0, 1.6, .5, .8), amp=(.5, 0, 3, .95, 1.3), velAmp=.3), ev, dur); return W.monolow(W.verb(sat(W.norm(x, -20) * 3, .8, .6) / 3, 3.4, -12), 200)
    if name == "choirpad":
        x = S(dict(o1=dict(wt="saw", lev=.4, uni=7, det=15, spr=1), o2=dict(wt="pulse", pos=.4, lev=.2, uni=3, det=9, spr=.8), noise=.03, noiseHp=2000, filt=1, cut=7000, amp=(.22, 0, 3, .95, .8), velAmp=.25), ev, dur); s = sorted({round(e[0], 2) for e in ev}); x = vowel(x, [(t, "aoaueo"[i % 6]) for i, t in enumerate(s)], 1.08, .25); return W.verb(eq(W.norm(x, -20), hpf(150), pk(3000, -2, .9)), 3.8, -9)
    if name == "vocalchop":
        x = S(dict(o1=dict(wt="saw", lev=.4, uni=2, det=5, spr=.5), o2=dict(wt="pulse", pos=.55, lev=.25), noise=.035, noiseHp=2500, filt=1, cut=7500, pEnv=-2.2, menv=(.0005, 0, .032, 0, .05), glide=.045, amp=(.007, .03, .5, .55, .05), velAmp=.4, drift=5), ev, dur, mono=True); s = sorted(ev); x = vowel(x, [(e[0], "aeouaioe"[i % 8]) for i, e in enumerate(s)], 1.14, .04); x = W.ott(W.norm(eq(x, hpf(190)), -20), .3); return W.verb(_echo(x, bpm, .75, .25, -20), 1.7, -13)
    if name == "voicelead":
        x = S(dict(o1=dict(wt="saw", lev=.4, uni=2, det=4, spr=.35), o2=dict(wt="round", pos=.6, lev=.3), noise=.03, noiseHp=2500, filt=1, cut=6500, glide=.075, amp=(.03, 0, 3, .92, .09), velAmp=.35, drift=6), ev, dur, mono=True); s = sorted(ev); x = vowel(x, [(e[0], "uoaoueou"[i % 8]) for i, e in enumerate(s)], 1.1, .12); return W.verb(W.norm(eq(x, hpf(160)), -20), 2.4, -11)
    if name == "silklead":
        x = S(dict(o1=dict(wt="round", pos=.3, lev=.55, uni=2, det=3, spr=.4), o2=dict(wt="sine", lev=.16, semi=12), filt=1, cut=4200, cKey=.4, cVel=1, glide=.06, amp=(.012, 0, 3, .9, .1), velAmp=.45), ev, dur, mono=True); return W.verb(_echo(sat(W.norm(x, -20) * 4, 1.4, .7) / 4, bpm, .75, .3, -20), 1.9, -13)
    if name == "glasslead":
        x = S(dict(o1=dict(wt="glass", pos=.15, lev=.35, uni=3, det=6, spr=.8), o2=dict(wt="round", pos=.25, lev=.45), o3=dict(wt="sine", lev=.16, semi=12), filt=1, cut=4200, cKey=.4, cVel=1, glide=.06, amp=(.012, 0, 3, .9, .1), velAmp=.45, vib=.16, vibR=5.4, vibD=.32), ev, dur, mono=True); return W.verb(W.norm(x, -20), 1.9, -13)
    if name == "sawlead":
        x = S(dict(o1=dict(wt="saw", lev=.45, uni=5, det=11, spr=.7), o2=dict(wt="pulse", pos=.3, lev=.25, semi=-12), o3=dict(wt="saw", lev=.1, semi=12, uni=2, det=8, spr=.8), filt=2, cut=3600, res=.12, cEnv=1.1, fenv=(.004, 0, .4, .5, .1), drive=.4, glide=.05, amp=(.005, 0, 3, .92, .07), velAmp=.3), ev, dur, mono=True); x = W.ott(W.norm(eq(x, hpf(150), pk(3200, -1.5, 1)), -20), .3); return W.verb(_echo(x, bpm, .75, .3, -19), 1.5, -15)
    if name == "octjump":
        x = S(dict(o1=dict(wt="pulse", pos=.45, posEnv=.3, lev=.5, uni=2, det=5, spr=.7), o2=dict(wt="saw", lev=.18, uni=2, det=9, spr=.9), menv=(.001, 0, .09, 0, .05), filt=1, cut=3400, cKey=.3, cEnv=1.3, cVel=1.4, fenv=(.001, 0, .1, .15, .05), amp=(.0015, 0, .15, .3, .05), velAmp=.6), ev, dur, panr=.25); return W.verb(W.norm(eq(x, hpf(170), hs(6000, 1)), -20), 1.3, -17)
    if name == "gatepad":
        x = S(dict(o1=dict(wt="saw", lev=.4, uni=7, det=15, spr=1), o2=dict(wt="pulse", pos=.2, posLfo=.3, lev=.3, uni=3, det=9, spr=.8), filt=2, cut=2600, res=.15, cLfo=.9, lfoR=1 / (b * 16), amp=(.02, 0, 3, 1, .1), velAmp=.2), ev, dur); x = gate(eq(W.norm(x, -20), hpf(160)), bpm, "o.xo.xo.o.xo.oxo", T0); return W.verb(x, 1.6, -14)
    if name == "digikey":
        x = S(dict(o1=dict(wt="digital", pos=.12, posEnv=.45, lev=.42, uni=2, det=4, spr=.7), o2=dict(wt="sine", lev=.3, phr=0), menv=(.001, 0, .22, 0, .15), filt=1, cut=5200, cVel=1.2, cEnv=.8, fenv=(.001, 0, .3, .2, .1), amp=(.002, 0, .9, .25, .16), velAmp=.6), ev, dur, panr=.15); return W.verb(W.norm(eq(x, hpf(120)), -20), 1.5, -15)
    if name == "tapekeys":
        x = S(dict(o1=dict(wt="round", pos=.55, lev=.45, uni=2, det=9, spr=.6), o2=dict(wt="tri", lev=.25, semi=12, cent=6), filt=1, cut=2100, cVel=1.2, cEnv=.7, fenv=(.002, 0, .4, .2, .1), amp=(.006, 0, 1.3, .3, .22), velAmp=.55, drift=4), ev, dur); return W.verb(W.tape(W.norm(eq(x, hpf(110)), -20), .0042, 1.8, 5200, -60), 1.3, -16)
    if name == "stab":
        x = S(dict(o1=dict(wt="saw", lev=.45, uni=3, det=9, spr=.8), o2=dict(wt="pulse", pos=.35, lev=.3, uni=2, det=7, spr=.7), o3=dict(wt="sine", lev=.15, semi=-12), filt=2, cut=560, res=.22, cKey=.2, cEnv=3.1, cVel=1.2, fenv=(.001, .01, .12, .04, .08), drive=.6, amp=(.001, .01, .22, .1, .09), velAmp=.5), ev, dur); return W.verb(W.norm(eq(x, hpf(130)), -20), 1.3, -13, 12)
    if name == "grain":
        x = S(dict(o1=dict(wt="glass", pos=.1, posLfo=.2, lev=.4, uni=3, det=8, spr=1), o2=dict(wt="round", pos=.3, lev=.35), lfoR=.2, filt=1, cut=5000, amp=(.08, 0, 3, .9, .9), velAmp=.3), ev, dur); y = grains(x, dur, 5, int(95 * dur)); return W.verb(W.norm(eq(y, hpf(220), hs(7000, -2)), -20) + W.norm(x, -30), 4.2, -8)
    if name == "seq":
        x = S(dict(o1=dict(wt="saw", lev=.42, uni=2, det=6, spr=.5), o2=dict(wt="pulse", pos=.2, lev=.3), filt=2, cut=1150, res=.42, cKey=.3, cEnv=1.6, cVel=2.2, fenv=(.001, 0, .09, .05, .05), cLfo=1.1, lfoS=0, lfoR=1 / (b * 16), drive=.8, amp=(.001, 0, .16, .2, .04), velAmp=.5), ev, dur, panr=.2); return W.verb(_echo(W.norm(eq(x, hpf(120)), -20), bpm, .75, .25, -20), 1.0, -18)
    if name == "hyper":
        x = S(dict(o1=dict(wt="growl", pos=.35, posEnv=.4, lev=.4, uni=3, det=10, spr=.7), o2=dict(wt="saw", lev=.3, uni=3, det=14, spr=.9), menv=(.002, 0, .2, .3, .1), filt=1, cut=5600, drive=1.2, glide=.018, amp=(.002, 0, 2, .85, .04), velAmp=.25), ev, dur, mono=True); x = sat(W.norm(x, -20) * 5, 2.2, .85, os_=4) / 5; x = W.ott(eq(x, hpf(190), hs(7500, -4)), .4); return W.verb(x, 1.0, -17)
    if name == "wire":
        x = string(ev, dur, .75, 1.0); x = x + S(dict(o1=dict(wt="sine", lev=.3, phr=0), filt=0, amp=(.001, 0, .5, 0, .2), velAmp=.7), ev, dur) * .5; return W.verb(W.norm(eq(x, hpf(110), pk(900, -1.5, .8)), -20), 1.9, -14)
    if name == "warmkeys":
        x = S(dict(o1=dict(wt="saw", lev=.36, uni=2, det=6, spr=.8), o2=dict(wt="pulse", pos=.25, posLfo=.2, lev=.28, uni=2, det=5, spr=.7), o3=dict(wt="sine", lev=.15, semi=-12), lfoR=.35, filt=2, cut=980, res=.12, cKey=.3, cEnv=1.9, cVel=1.3, fenv=(.004, 0, .45, .3, .2), amp=(.006, 0, 1.2, .65, .2), velAmp=.45), ev, dur); return W.verb(W.ens(W.norm(eq(x, hpf(90)), -20), .0018, .5, .3), 1.7, -16)
    if name == "arpglow":
        x = S(dict(o1=dict(wt="glass", pos=.05, lev=.35, uni=2, det=5, spr=1), o2=dict(wt="sine", lev=.4, phr=0), filt=1, cut=4600, cVel=1.5, amp=(.004, 0, .5, .0, .5), velAmp=.7), ev, dur, panr=.8); return W.shimmer(W.verb(W.norm(eq(x, hpf(200)), -20), 3.8, -8), 4.2, -17)
NAMES = ["supersaw", "futurechord", "glasspluck", "softpluck", "bell", "airpad", "deeppad", "choirpad", "vocalchop", "voicelead", "silklead", "sawlead", "octjump", "gatepad", "digikey", "tapekeys", "stab", "grain", "seq", "hyper", "wire", "warmkeys", "arpglow", "glasslead", "popchord", "hardsaw", "glimmer", "wobble"]
# 明るさの手本（高い所が尖らないように、上をおさえた線）
TS = dict(wide=[-40, -16, -6, -2, 0, -2, -5, -9, -15], lead=[-50, -24, -9, -2, 0, -2, -5, -11, -20], soft=[-40, -14, -3, 0, -3, -9, -16, -24, -34], pad=[-36, -12, -3, 0, -2, -6, -11, -17, -25], hard=[-40, -18, -6, -2, 0, -1, -3.5, -8, -15], wob=[-1, 0, -3, -4.5, -6, -7, -9, -13, -21])
TG = dict(supersaw="wide", futurechord="wide", gatepad="wide", airpad=None, sawlead="lead", hyper="lead", stab="wide", seq="wide", warmkeys="soft", deeppad="pad", hardsaw="hard", wobble="wob")
def play(ev, dur, name, bpm=120, grid=None, opt=None):
    """grid＝拍の頭の秒（曲の中で使うとき。へこみや刻みを、拍に合わせるため）"""
    OPT.clear(); OPT.update(opt or {}); x = build(name, ev, dur, bpm, grid); OPT.clear(); t = TG.get(name)
    if t: x, _ = match(x, TS[t], 6 if name in ("hardsaw", "wobble") else 3.5)
    return x * .5 / (np.abs(x).max() + 1e-9)
