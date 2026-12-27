#!/usr/bin/env python3
"""プロ音源（効果音）: 場面のかわり目や、曲のはじまりに使う音。上がっていく音（riser）とクラップは作らない（人間の好み）
使い方: make("名前", 秒, bpm) → 左右の音"""
import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import synth as W, kits, piano; from dsp import *; from dsp import plate as _plate
T = lambda s: np.arange(int(s * SR)) / SR
def _st(x): return x if x.ndim > 1 else np.stack([x, x], 1)
def _pad(L, n):
    o = np.zeros((n, 2), np.float32)
    for a, x in L: s = int(a * SR); x = _st(x); m = min(len(x), n - s); o[s:s + m] += x[:m]
    return o
def _nz(sec, seed, *f): x = np.random.default_rng(seed).standard_normal((int(sec * SR), 2)).astype(np.float32); return eq(x, *f) if f else x
def _drum(kit, inst, tune, k=-2): p = kits.Piece(kit, inst, tune); y = p.v[k]; return y[:, :1] * .7 + y[:, 1:3] * .7 + y[:, 3:5] * .5
def make(name, sec=6.0, bpm=100, seed=1): x = eq(_make(name, sec, bpm, seed), hpf(18)); return x * .89 / max(1e-9, float(np.abs(x).max()))
def _make(name, sec, bpm, seed):
    n = int(sec * SR); R = np.random.default_rng(seed)
    if name == "subdrop":
        t = T(3.2); f = 27 + 78 * np.exp(-t / .62); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-np.maximum(t - .25, 0) / 1.05) * np.minimum(1, t / .004); y = sat((y * .8).astype(np.float32), 2.2, .7, asym=.1); y[-3000:] *= np.linspace(1, 0, 3000); c = _drum("mul", "Kick", -2)[:int(.12 * SR)]; c = eq(c, hpf(900)) * .5; return _pad([(0, y * .9), (0, c)], n)
    if name == "impact":
        a = _drum("rus", "Kick", -5); b = _drum("rus", "Tom4", -7); c = _drum("frk", "S20", -6); t = T(1.6); s = np.sin(2 * np.pi * np.cumsum(38 + 60 * np.exp(-t / .07)) / SR) * np.exp(-t / .55); z = _nz(1.2, 3, hpf(300), lpf(5000)) * np.exp(-T(1.2) / .12)[:, None].astype(np.float32); x = _pad([(0, a), (.004, b * .9), (.006, c * .6), (0, s.astype(np.float32) * .55), (0, z * .06)], n); x = sat(x * 1.6, 1.6, .7) / 1.4; w = _plate(eq(x, hpf(90)), 4.6, 25, 70, 5200, 8); return x + w * 10 ** (-6 / 20)
    if name == "metalhit":
        a = _drum("rus", "China", -9, -1); b = _drum("mul", "China", -5, -1); s = np.zeros((int(3 * SR), 2), np.float32); t = T(3)
        for f, d, g in ((173, 1.6, .5), (291.7, 1.2, .35), (438.1, .9, .3), (661.3, .7, .22), (1043, .45, .15), (1597, .3, .1)): s += np.stack([np.sin(2 * np.pi * f * t), np.sin(2 * np.pi * f * 1.003 * t + 1)], 1).astype(np.float32) * (np.exp(-t / d) * g)[:, None].astype(np.float32)
        x = _pad([(0, eq(a, hpf(120)) * .5), (.003, eq(b, hpf(160)) * .4), (0, s * .28), (0, _drum("rus", "Kick", -3) * .7)], n); x = eq(sat(x * 1.4, 1.2, .5), hs(5000, -3)); return x + _plate(x, 3.8, 18, 180, 6000, 9) * 10 ** (-7 / 20)
    if name == "downer":
        t = T(2.6); m = len(t); z = _nz(2.6, 5); o = np.zeros((m, 2), np.float32); h = 1024; fc = 7200 * (180 / 7200) ** (t / 2.6)
        for i in range(0, m - 2 * h, h): o[i:i + 2 * h] += eq(np.concatenate([np.zeros((400, 2), np.float32), z[i:i + 2 * h]]) if i == 0 else z[max(0, i - 400):i + 2 * h], lpf(fc[i], 2.2), lpf(fc[i]))[-2 * h:] * np.hanning(2 * h)[:, None].astype(np.float32)
        f = 1150 * (62 / 1150) ** (t / 2.6) ; s = np.sin(2 * np.pi * np.cumsum(f) / SR) * .22; e = np.minimum(1, t / .03) * (1 - t / 2.6) ** .8; x = (o * .55 + s[:, None].astype(np.float32)) * e[:, None].astype(np.float32); x = _pad([(0, x)], n); return x + _plate(x, 2.4, 10, 250, 7000, 12) * 10 ** (-9 / 20)
    if name == "vinyl":
        x = _nz(sec, 6, hpf(500), lpf(5200)) * .012 + _nz(sec, 7, hpf(35), lpf(110)) * .05; k = np.zeros((n, 2), np.float32)
        for a in R.uniform(0, sec - .05, int(26 * sec)): i = int(a * SR); L = int(R.uniform(12, 60)); g = R.exponential(.05); k[i:i + L] += (R.standard_normal(L) * np.exp(-np.arange(L) / (L / 4)) * g)[:, None].astype(np.float32) * np.array([R.uniform(.5, 1), R.uniform(.5, 1)], np.float32)
        rot = .85 + .15 * np.sin(2 * np.pi * .556 * np.arange(n) / SR); return eq((x + eq(k, hpf(900), lpf(7500))) * rot[:, None].astype(np.float32), pk(2800, 2, .8))
    if name == "tapestop":
        b = 60 / bpm; ev = [(.05 + i * b / 2, b * .48, p, 88) for i in range(4) for p in ((50, 57, 60, 65, 69) if i % 2 == 0 else (57, 60, 65))]; x = piano.tone(piano.render(ev, 3.2, 1), "pop"); s = .05 + 1.75 * b; m = len(x); t = np.arange(m) / SR; r = np.where(t < s, 1, np.maximum(0, 1 - (t - s) / .95) ** 1.15); p = np.clip(np.cumsum(r), 0, m - 2); y = np.stack([np.interp(p, np.arange(m), x[:, c]) for c in range(2)], 1).astype(np.float32); y *= np.clip(r * 6, 0, 1)[:, None].astype(np.float32); return _pad([(0, W.verb(y, 1.0, -20))], n)
    if name == "revcym":      # 逆回しのシンバル: 本物のクラッシュを逆から鳴らす。終わりの時刻が、いちばん大きい所（＝次の場面の頭）
        y = _drum("mul", "Crash1", 0, -1)[:int(sec * SR)]; y = np.pad(y, ((0, n - len(y)), (0, 0))); t = np.arange(n) / SR; x = y[::-1] * ((t / sec) ** 1.3)[:, None].astype(np.float32); x[-int(.012 * SR):] *= np.linspace(1, 0, int(.012 * SR))[:, None].astype(np.float32); return eq(x, hpf(280), hs(7000, -3))
    if name == "air":      # 雑音を、和音の高さだけ通す。風が鳴っているような、かすかに音程のある空気
        t = T(sec); x = np.zeros((n, 2), np.float32)
        for k, (f, g) in enumerate(((146.8, .7), (220, .8), (293.7, .75), (440, .7), (587.3, .6), (659.3, .45), (880, .45), (1174.7, .3), (1760, .18), (2349, .1))): w = 2 * np.pi * f / SR; q = 38 + 6 * k; a = np.sin(w) / (2 * q); z = sosfilt(np.array([[a / (1 + a), 0, -a / (1 + a), 1, -2 * np.cos(w) / (1 + a), (1 - a) / (1 + a)]]), R.standard_normal((n, 2)), axis=0); z /= np.sqrt((z ** 2).mean()); m = .5 + .5 * np.sin(2 * np.pi * (.07 + .023 * k) * t + R.uniform(0, 6.28)); x += (z * (g * m)[:, None]).astype(np.float32) * .1
        x = x + _nz(sec, 9, hpf(2500), lpf(8000)) * .012; x = x * (np.minimum(1, t / 1.4) * np.minimum(1, (sec - t) / 1.6))[:, None].astype(np.float32); return x + _plate(x, 4.2, 20, 160, 8000, 3) * 10 ** (-4 / 20)
    if name == "glitch":
        b = 60 / bpm; src = _pad([(0, _drum("smd", "Snare", 2)), (b / 2, _drum("smd", "HatOpen", 2) * .5), (b * .75, _drum("mul", "Kick", 1))], int(b * 2 * SR)); o = np.zeros((n, 2), np.float32); st = b / 8; q = 0.0
        for k, (i, rep, rate) in enumerate(((0, 4, 1), (4, 3, 1.5), (0, 2, .5), (6, 6, 1), (2, 3, 2), (0, 8, 1), (4, 2, .75), (6, 4, 1.25))):
            L = st if rep < 6 else st / 2; m = int(L * SR); a = int(i * st * SR); p = a + np.arange(m) * rate; p = np.clip(p, 0, len(src) - 2); z = np.stack([np.interp(p, np.arange(len(src)), src[:, c]) for c in range(2)], 1).astype(np.float32); f = min(120, m // 4); z[-f:] *= np.linspace(1, 0, f)[:, None]; z[:30] *= np.linspace(0, 1, 30)[:, None]
            for r in range(rep):
                s = int(q * SR); w = min(m, n - s)
                if w > 0: o[s:s + w] += z[:w] * (1 - .09 * r) * np.array([1, .45] if (k + r) % 2 else [.45, 1], np.float32)
                q += L
        return W.verb(W.ott(o, .3), .8, -18)
    if name == "sparkle_fall":
        N = [96, 91, 89, 86, 84, 81, 79, 77, 74, 72, 69, 67, 65, 62, 60]; ev = []; q = 0.0
        for i, p in enumerate(N): ev.append((q, .5, p + int(R.choice([0, 0, 0, -12])), 104 - i * 3.5)); q += .062 + .0075 * i + R.uniform(-.01, .01)
        x = W.raw(dict(o1=dict(wt="sine", lev=.5, phr=0), o2=dict(wt="sine", lev=0, semi=21.69), fm=.08, fmEnv=.9, fmKey=.6, menv=(.001, 0, .3, 0, .2), filt=1, cut=9500, amp=(.001, 0, .8, 0, .7), velAmp=.8), ev, sec, 3, panr=.85); return W.shimmer(W.verb(eq(x, hs(6500, -2)), 3.4, -8), 4, -18)
ALL = ["subdrop", "impact", "metalhit", "downer", "vinyl", "tapestop", "air", "glitch", "sparkle_fall"]
