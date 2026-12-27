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
def sf3(font, name):
    """作曲ソフトの音源（SF3）の中の録音を、1つ取り出す（モノラル・44.1kHz）"""
    import struct, io, soundfile as sf; b = open(f"{os.path.dirname(os.path.abspath(__file__))}/../../assets-src/soundfont/extra/{font}.sf3", "rb").read(); C = {}
    def walk(a, z):
        while a + 8 <= z:
            t, n = b[a:a + 4], struct.unpack("<I", b[a + 4:a + 8])[0]; walk(a + 12, a + 8 + n) if t == b"LIST" else C.__setitem__(t, (a + 8, n)); a += 8 + n + (n & 1)
    walk(12, len(b)); s0 = C[b"smpl"][0]; h, n = C[b"shdr"]
    for k in range(n // 46):
        q = b[h + 46 * k:h + 46 * k + 46]
        if q[:20].split(b"\0")[0].decode("latin1").startswith(name): st, en = struct.unpack("<II", q[20:28]); x, r = sf.read(io.BytesIO(b[s0 + st:s0 + en]), dtype="float32"); return x if r == SR else resample_poly(x, SR, r).astype(np.float32)
    raise KeyError(name)
def make(name, sec=6.0, bpm=100, seed=1, root=35): x = eq(_make(name, sec, bpm, seed, root), hpf(18)); return x * .89 / max(1e-9, float(np.abs(x).max()))
def _make(name, sec, bpm, seed, root=35):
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
    if name == "onehit":      # 全員の一撃: 下げたギター・ベース・ドラム・落ちる低音を、1つの大きな音に。root＝ギターのいちばん低い音（ベースはその1オクターブ下）
        import guitars, basses; d = min(sec, 5.0); r = root; o = max(0, r - 35); S_ = {6: [(.02, 1.9, r, 120)], 5: [(.022, 1.9, r + 7, 118)], 4: [(.024, 1.9, r + 12, 116)]}; g = guitars.play(S_, d, "dropriff", seed); bs = basses.play([(.02, 1.9, r - 12, 118)], d, "dropgrit", seed); st = kits.STYLE["core"]; k = kits.play([(.02, "Kick", 126), (.02, "Crash1", 118), (.02, "China", 104), (.022, "Snare", 116)], d, "core", seed); t = T(2.2); f = 440 * 2 ** ((r - 12 - 69) / 12); w = np.sin(2 * np.pi * np.cumsum(f + 70 * np.exp(-t / .05)) / SR) * np.exp(-np.maximum(t - .2, 0) / .7) * np.minimum(1, t / .004); w[-2000:] *= np.linspace(1, 0, 2000); lv = lambda x, y: x * 10 ** ((y - db(x[:int(.6 * SR)])) / 20)
        x = lv(k, -17) + lv(g, -18) + lv(bs, -20); x = x + _pad([(.02, w.astype(np.float32) * .16)], len(x)); x = comp(x, -16, 3, 12, 160, 6, 1, rms=3, hp=90); x = sat(x / .5, .9, .5) * .5; x = x + _plate(eq(x, hpf(160)), 3.4, 26, 170, 6500, 8) * 10 ** (-10 / 20); return _pad([(0, x)], n)
    if name == "pickscrape":      # ピックで、巻いた弦をこすり下ろす（EG-IPT の本物の録音）。読む速さをだんだん遅くして、下へ落ちるように聞かせる（上がる音にはしない）。左右は別の録音
        import amp; m = int(min(sec, 1.7) * SR); t = np.arange(m) / SR; L = []
        for k, q in enumerate(("scratch-card_172-65", "scratch-card_172-52")):
            y = sf3("guitar-fx-egipt", q); y = np.concatenate([y, y[::-1]]); r = 1.45 * (.62 / 1.45) ** (t / t[-1]) * (1 + .02 * np.sin(2 * np.pi * (2.3 + k) * t + k)); p = np.cumsum(r) + (.12 + .1 * k) * SR; y = np.interp(p, np.arange(len(y)), y).astype(np.float32); y = eq(y, hpf(180), pk(1800, 4, .7)); e = np.minimum(1, t / .02) * np.minimum(1, (t[-1] - t) / .10); y = (y * e).astype(np.float32); y = y * 10 ** ((-26 - db(y)) / 20); u = resample_poly(y * .16, 160, 147).astype(np.float32); z = amp.cab(amp.nam(u, "darkdays-ss-highgain-di"), "jester-dyne/greenback-4x12-01+darkdays/v30-2x12-cone-1in" if k == 0 else "jester-dyne/greenback-4x12-05+darkdays/v30-2x12-edge-1in"); z = resample_poly(z, 147, 160).astype(np.float32); z = np.pad(z, (0, max(0, m - len(z))))[:m]; z = eq((z * np.minimum(1, (t[-1] - t) / .08)).astype(np.float32), hpf(150), hs(5500, -2)); L.append(z * 10 ** ((-20 - db(z)) / 20))
        x = np.stack([L[0] + .3 * L[1], L[1] + .3 * L[0]], 1).astype(np.float32); x = x / np.abs(x).max(); x = _pad([(.02, x)], n); return x + _plate(x, 2.0, 18, 300, 6500, 14) * 10 ** (-13 / 20)
    if name == "sparkle_fall":
        N = [96, 91, 89, 86, 84, 81, 79, 77, 74, 72, 69, 67, 65, 62, 60]; ev = []; q = 0.0
        for i, p in enumerate(N): ev.append((q, .5, p + int(R.choice([0, 0, 0, -12])), 104 - i * 3.5)); q += .062 + .0075 * i + R.uniform(-.01, .01)
        x = W.raw(dict(o1=dict(wt="sine", lev=.5, phr=0), o2=dict(wt="sine", lev=0, semi=21.69), fm=.08, fmEnv=.9, fmKey=.6, menv=(.001, 0, .3, 0, .2), filt=1, cut=9500, amp=(.001, 0, .8, 0, .7), velAmp=.8), ev, sec, 3, panr=.85); return W.shimmer(W.verb(eq(x, hs(6500, -2)), 3.4, -8), 4, -18)
ALL = ["subdrop", "impact", "metalhit", "downer", "vinyl", "tapestop", "air", "glitch", "sparkle_fall", "onehit", "pickscrape"]
