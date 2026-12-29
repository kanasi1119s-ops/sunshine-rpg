#!/usr/bin/env python3
"""neo: 一から作り直した音の道具（2026-12-29 2:51 人間「全部一から作り直しましょう。多分、既存の物に引っ張られすぎてる」、2:54「深みが欲しいから、音源20種類ぐらい使うようにして」）
今までの見本帳（tools/prosound の 144 種類）・曲の型・和音の道具は使わない。1曲ごとに、録音した物の音（CC0）とテトの声を、切る・伸ばす・歪ませる・重ねるで、新しい音にする。
ここにあるのは「加工のしかた」だけ。音そのもの・リズム・旋律・流れは、曲ごとの台本に書く
  smp("bd_tek") / smp("Anvil/Anvil_Hit1_v3")   録音を読む（置き場: 環境変数 NEO_SRC。取り寄せ方は fetch.sh）
  spd 早回し・clip 歪み・ott 帯域ごとの圧縮・vocode 声の形を移す・tin せまい鉄の部屋・hall 広い響き・warp テープのゆれ・grain 粒にする・duck 低い太鼓でへこませる・far 遠くに置く
  Teto(...)                              歌の楽譜（秒）から、音程の線を1本ずつ手で書いて歌わせる。ささやき・低い怪物の声・ロボットにもなる"""
import os, sys, functools, contextlib, io, numpy as np, soundfile as sf
from scipy import signal
from numba import njit
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(H)); SRC = os.environ.get("NEO_SRC", "/home/claude/neo"); SR = 44100
F = np.float32; dB = lambda v: 10 ** (v / 20)
st = lambda x: x if x.ndim > 1 else np.stack([x, x], 1)
mono = lambda x: x.mean(1) if x.ndim > 1 else x
hz = lambda m: 440.0 * 2 ** ((m - 69) / 12)
NN = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
def n2m(s): i = 2 if len(s) > 2 and s[1] in "#b" else 1; return NN[s[0]] + {"#": 1, "b": -1}.get(s[1], 0) * (i == 2) + 12 * (int(s[i:]) + 1)
# ---------------- 読む・切る ----------------
@functools.lru_cache(None)
def _paths(): return [os.path.join(d, f) for r in (SRC + "/spi/etc/samples", SRC + "/vcsl") for d, _, fs in os.walk(r) for f in fs if f.endswith((".wav", ".flac"))]
@functools.lru_cache(None)
def smp(name, trim=-45):
    c = [p for p in _paths() if (p.endswith("/" + name + ".flac") or p.endswith("/" + name + ".wav") or name in p)]; assert c, name; c.sort(key=lambda p: (not p.endswith("/" + name + ".flac"), len(p))); x, sr = sf.read(c[0], dtype="float32", always_2d=True); x = st(x[:, 0]) if x.shape[1] == 1 else x[:, :2]
    if sr != SR: x = signal.resample_poly(x, SR, sr, axis=0).astype(F)
    a = np.abs(x).max(1); i = max(0, int(np.argmax(a > a.max() * dB(trim))) - 20); x = x[i:]; return (x / np.abs(x).max()).astype(F)
def spd(x, r): """早回し（r>1 で高く、短く）""" ; n = max(8, int(round(len(x) / r))); return signal.resample(x, n, axis=0).astype(F)
def semi(x, s): return spd(x, 2 ** (s / 12))
def fade(x, a=1.0, z=8.0):
    x = np.array(x, F); i, j = min(len(x) // 2, int(a * SR / 1000)), min(len(x) // 2, int(z * SR / 1000)); w = np.ones(len(x), F)
    if i > 1: w[:i] = np.sin(np.linspace(0, np.pi / 2, i)) ** 2
    if j > 1: w[-j:] *= np.cos(np.linspace(0, np.pi / 2, j)) ** 2
    return x * (w[:, None] if x.ndim > 1 else w)
def edges(x, a=1.2, z=5.0):
    """切り口が、いきなり始まる・いきなり終わる音だけ、ほんの少し丸める（「プチッ」をなくす。2026-12-29 小さな声の粒 tiny が、鳴るたびにプチッといっていた）"""
    if len(x) < 200: return x
    m = np.abs(x).max() + 1e-9; h, e = np.abs(x[:2]).max() > .03 * m, np.abs(x[-2:]).max() > .01 * m
    return fade(x, a if h else 0, z if e else 0) if h or e else x
def cut(x, sec, z=12.0, a=.5, off=0.0): i = int(off * SR); return fade(x[i:i + int(sec * SR)], a, z)
def dec(x, tau, hold=0.0): t = np.arange(len(x)) / SR; w = np.exp(-np.maximum(0, t - hold) / tau).astype(F); return x * (w[:, None] if x.ndim > 1 else w)
def norm(x, p=.9): return (x / (np.abs(x).max() + 1e-9) * p).astype(F)
def pad(x, n): return x[:n] if len(x) >= n else np.concatenate([x, np.zeros((n - len(x),) + x.shape[1:], F)])
def mixn(*L): n = max(len(x) for x in L); return sum(pad(st(x), n) for x in L)
def f0of(x, lo=60, hi=2000):
    import librosa; m = mono(x)[int(.03 * SR):int(1.2 * SR)]; f = librosa.yin(m.astype(np.float64), fmin=lo, fmax=hi, sr=SR, frame_length=4096); return float(np.median(f))
def to(x, note, f=None): """録音の高さを測って、note の高さにする""" ; f = f or f0of(x); return spd(x, hz(n2m(note) if isinstance(note, str) else note) / f)
@functools.lru_cache(None)
def _ld(p): x, sr = sf.read(p, dtype="float32", always_2d=True); x = x[:, :2] if x.shape[1] > 1 else x.repeat(2, 1); x = signal.resample_poly(x, SR, sr, axis=0).astype(F) if sr != SR else x; return norm(x)
@functools.lru_cache(None)
def _f0(p, lo=60, hi=2200): return f0of(_ld(p), lo, hi)
@functools.lru_cache(None)
def rec(key, m, lo=60, hi=2200):
    """key のフォルダの録音から、いちばん近い高さを選んで、m の高さに合わせる""" ; q = min([p for p in _paths() if key in p], key=lambda p: abs(np.log2(_f0(p, lo, hi) / hz(m)))); return to(_ld(q), m, _f0(q, lo, hi))
_PN = {}
def keys(name, m, v=.6, sec=1.6):
    """鍵盤の録音（/home/claude/pro/notes の knight など）を、1音だけ""" ; import json; D = os.environ.get("PROSOUND", "/home/claude/pro") + "/notes/" + name
    if name not in _PN: _PN[name] = (json.load(open(D + ".json"))["reg"], sf.read(D + "-reg.flac", dtype="float32", always_2d=True)[0])
    q, x = _PN[name]; k = len(q["layers"]); l = min(k - 1, int(v * k)); I = [i for i in q["items"] if i[1] == l] or q["items"]; i = min(I, key=lambda i: abs(i[0] - m)); y = x[i[3]:i[3] + i[4]]; return fade(norm(st(spd(y[:int(sec * 2 * SR)], 2 ** ((m - i[0] - i[7] / 100) / 12))))[:int(sec * SR)], .3, 260) * v
def look(J):
    """音ごとの、長さ・山・高さの帯のつりあいを、表にする"""
    for n, x in J.items(): X = np.abs(np.fft.rfft(mono(x), 1 << 17)) ** 2; f = np.fft.rfftfreq(1 << 17, 1 / SR); e = [10 * np.log10(X[(f >= a) & (f < b)].sum() + 1e-9) for a, b in ((25, 60), (60, 120), (120, 300), (300, 900), (900, 3000), (3000, 8000), (8000, 18000))]; m = max(e); print(f"{n:8s} {len(x) / SR * 1000:5.0f}ms 山{np.abs(x).max():.2f} " + " ".join(f"{v - m:5.0f}" for v in e), f"{f[X.argmax()]:.1f}Hz")
def ablate(M, vo, i, j, tone, name=""):
    """1つずつ抜いて、点の変わり方を見る（サンプル i〜j）"""
    sys.path.insert(0, ROOT + "/tools/prosound"); from score import score; S_ = sum(M[k][i:j] for k in M) + vo[i:j]; f = lambda y: score(master(y, log=lambda *k: None, tone=tone), SR); b = f(S_); print(f"{name} そのまま PQ {b['PQ']:.2f} CE {b['CE']:.2f}"); o = []
    for k in M:
        if lufs(M[k][i:j]) < -50: continue
        d = f(S_ - M[k][i:j]); o.append((d["PQ"] - b["PQ"] + .5 * (d["CE"] - b["CE"]), k, d["PQ"] - b["PQ"], d["CE"] - b["CE"]))
    for _, k, a, c in sorted(o, reverse=True): print(f"  {k:7s}なし PQ {a:+.2f} CE {c:+.2f}")
# ---------------- ふるい（EQ） ----------------
def _bq(b0, b1, b2, a0, a1, a2): return np.array([[b0 / a0, b1 / a0, b2 / a0, 1, a1 / a0, a2 / a0]])
def pk(f, g, q=1.0): A = 10 ** (g / 40); w = 2 * np.pi * f / SR; a = np.sin(w) / (2 * q); c = np.cos(w); return _bq(1 + a * A, -2 * c, 1 - a * A, 1 + a / A, -2 * c, 1 - a / A)
def _sh(f, g, s, hi):
    A = 10 ** (g / 40); w = 2 * np.pi * f / SR; c = np.cos(w); a = np.sin(w) / 2 * np.sqrt((A + 1 / A) * (1 / s - 1) + 2); r = 2 * np.sqrt(A) * a; k = -1 if hi else 1
    return _bq(A * ((A + 1) - k * (A - 1) * c + r), k * 2 * A * ((A - 1) - k * (A + 1) * c), A * ((A + 1) - k * (A - 1) * c - r), (A + 1) + k * (A - 1) * c + r, -k * 2 * ((A - 1) + k * (A + 1) * c), (A + 1) + k * (A - 1) * c - r)
ls = lambda f, g, s=.7: _sh(f, g, s, False)
hs = lambda f, g, s=.7: _sh(f, g, s, True)
hp = lambda f, o=2: signal.butter(o, f, "hp", fs=SR, output="sos")
lp = lambda f, o=2: signal.butter(o, min(f, SR * .49), "lp", fs=SR, output="sos")
bp = lambda a, b, o=2: signal.butter(o, [a, b], "bp", fs=SR, output="sos")
def eq(x, *s): return signal.sosfilt(np.vstack(s), x, axis=0).astype(F)
def sweep(x, f, kind="lp", q=.9, block=64):
    """通す高さが動くふるい。f＝拍ごとではなく、サンプルごとの高さ（Hz）の線"""
    y = st(x).astype(np.float64).copy(); g = np.tan(np.pi * np.clip(f, 20, SR * .45) / SR); _svf(y, np.broadcast_to(g, len(y)).astype(np.float64).copy(), 1 / q, {"lp": 0, "bp": 1, "hp": 2}[kind]); return y.astype(F)
@njit(cache=True, fastmath=True)
def _svf(x, g, k, m):
    for c in range(x.shape[1]):
        a = b = 0.0
        for i in range(len(x)):
            G = g[i]; h = 1 / (1 + G * (G + k)); v3 = x[i, c] - b; v1 = h * a + G * h * v3; v2 = b + G * h * a + G * G * h * v3; a = 2 * v1 - a; b = 2 * v2 - b; x[i, c] = v2 if m == 0 else (v1 if m == 1 else x[i, c] - k * v1 - v2)
# ---------------- 歪み・圧縮 ----------------
def clip(x, drive=6.0, knee=.6, asym=0.0, os_=4, out=0.0):
    """つぶす。knee 1＝やわらかい、0＝かたい（平らに切る）"""
    y = signal.resample_poly(x, os_, 1, axis=0) * dB(drive) + asym; s = 1 - knee; a = np.abs(y); z = np.where(a <= s, y, np.sign(y) * (s + knee * np.tanh((a - s) / max(knee, 1e-3)))) if knee > .02 else np.clip(y, -1, 1)
    z = signal.resample_poly(z - asym * .9, 1, os_, axis=0)[:len(x)]; return (z * dB(out)).astype(F)
def crush(x, bits=8, sr=11025): r = max(1, int(SR / sr)); y = np.repeat(x[::r], r, axis=0)[:len(x)]; q = 2 ** (bits - 1); return (np.round(y * q) / q).astype(F)
def ring(x, f): t = np.arange(len(x)) / SR; w = np.sin(2 * np.pi * f * t).astype(F); return x * (w[:, None] if x.ndim > 1 else w)
@njit(cache=True, fastmath=True)
def _env(k, a, r):
    e = 0.0; o = np.empty(len(k), np.float32)
    for i in range(len(k)): v = k[i]; c = a if v > e else r; e = c * e + (1 - c) * v; o[i] = e
    return o
def envf(x, a=1.0, r=80.0): return _env(np.abs(st(x)).max(1).astype(F), np.exp(-1 / (a * SR / 1000)), np.exp(-1 / (r * SR / 1000)))
def comp(x, thr=-20, ratio=4, a=5, r=90, make=0, mix=1.0, key=None):
    e = 20 * np.log10(envf(x if key is None else key, a, r) + 1e-7); g = np.minimum(0, (thr - e) * (1 - 1 / ratio)); g = dB(g + make).astype(F); return (x * (1 - mix) + x * (g[:, None] if x.ndim > 1 else g) * mix).astype(F)
def ott(x, d=.5, t=-26, up=.6, down=.7, xo=(120, 2500), g=(0, 0, 0)):
    """3つの帯に分けて、小さい音を持ち上げ、大きい音をおさえる（今の音の、つまった感じ）"""
    lo = eq(x, lp(xo[0], 4)); hi = eq(x, hp(xo[1], 4)); mid = x - lo - hi; o = 0
    for b, a, r, gg in ((lo, 25, 160, g[0]), (mid, 10, 110, g[1]), (hi, 4, 80, g[2])):
        e = 20 * np.log10(envf(b, a, r) + 1e-6); k = np.where(e > t, (t - e) * down, np.minimum((t - e) * up, 18) * np.clip((e + 72) / 18, 0, 1)); k = dB(k + gg).astype(F); o = o + b * (k[:, None] if x.ndim > 1 else k)
    return (x * (1 - d) + o * d).astype(F)
def punch(x, att=6.0, sus=0.0):
    """立ち上がりと余韻を、別々に上げ下げする"""
    f = envf(x, .3, 30); s = envf(x, 18, 30); g = np.clip(20 * np.log10((f + 1e-5) / (s + 1e-5)), 0, 12) / 12; f2 = envf(x, 2, 40); s2 = envf(x, 2, 320); h = np.clip(20 * np.log10((s2 + 1e-5) / (f2 + 1e-5)), 0, 12) / 12; k = dB(g * att + h * sus).astype(F); return (x * (k[:, None] if x.ndim > 1 else k)).astype(F)
def limit(x, ceil=-1.0, look=2.0, rel=60):
    p = np.abs(signal.resample_poly(st(x), 4, 1, axis=0)).max(1); p = p[:len(p) // 4 * 4].reshape(-1, 4).max(1); p = pad(p.astype(F), len(x)); c = dB(ceil); n = int(look * SR / 1000); m = signal.lfilter(np.ones(1), 1, p); from_ = np.lib.stride_tricks.sliding_window_view(np.pad(m, (0, 2 * n)), 2 * n + 1).max(1); g = np.minimum(1, c / np.maximum(from_, 1e-9)).astype(F); g = _rel(g, np.exp(-1 / (rel * SR / 1000))); w = np.hanning(n + 2)[1:-1]; g = np.convolve(np.pad(g, (n, 0), "edge"), w / w.sum(), "valid")[:len(x)]; y = st(x) * np.pad(g, (0, len(x) - len(g)), "edge")[:, None]; return np.clip(y, -c, c).astype(F), float(-20 * np.log10(g.min() + 1e-9))
@njit(cache=True, fastmath=True)
def _rel(g, r):
    o = g.copy(); e = 1.0
    for i in range(len(g)): e = min(g[i], 1 - (1 - e) * r); o[i] = e
    return o
def lufs(x):
    y = eq(st(x), hs(1500, 4), hp(38)); n = int(.4 * SR); h = n // 4; c = np.cumsum(np.vstack([np.zeros((1, 2)), y.astype(np.float64) ** 2]), 0); k = np.arange(0, max(1, len(y) - n), h); p = ((c[np.minimum(k + n, len(y))] - c[k]) / n).sum(1); L = -.691 + 10 * np.log10(p + 1e-12); a = p[L > -70]
    if not len(a): return -70.0
    g = -.691 + 10 * np.log10(a.mean()) - 10; b = p[(L > -70) & (L > g)]; return float(-.691 + 10 * np.log10(b.mean()))
# ---------------- 部屋 ----------------
@functools.lru_cache(None)
def _tin(size, sec, seed):
    R = np.random.default_rng(seed); n = int(.32 * SR); h = np.zeros((n, 2)); k = 140
    for c in range(2): d = (R.uniform(.35, 1, k) ** 1.6 * size * SR / 1000).astype(int) * R.integers(1, 9, k); d = d[d < n]; h[d, c] += R.choice([-1, 1], len(d)) * 10 ** (-3 * d / SR / sec) * R.uniform(.4, 1, len(d))
    h[0] = .6; h = signal.oaconvolve(h, h, axes=0)[:n]; h = signal.oaconvolve(h, h, axes=0)[:n]; h *= np.exp(-np.arange(n) / SR / (sec * .45))[:, None]; return (h / np.sqrt((h ** 2).sum(0).mean())).astype(F)
def tin(x, wet=.3, size=2.2, sec=.16, seed=3): """とてもせまい、鉄の部屋の響きを、重ねがけする""" ; y = signal.oaconvolve(st(x), _tin(size, sec, seed), axes=0).astype(F); return pad(st(x), len(y)) * (1 - wet * .5) + y * wet
@functools.lru_cache(None)
def _hall(sec, pre, lo, hi, seed):
    n = int(SR * sec * 1.2); t = np.arange(n) / SR; R = np.random.default_rng(seed); f = np.fft.rfftfreq(n, 1 / SR); h = np.zeros((n, 2)); B = [(0, 250, .9), (250, 500, 1.05), (500, 1000, 1), (1000, 2000, .9), (2000, 4000, .72), (4000, 8000, .5), (8000, SR, .3)]
    for c in range(2):
        X = np.fft.rfft(R.standard_normal(n))
        for a, b, m in B: h[:, c] += np.fft.irfft(X * ((f >= a) & (f < b)), n) * 10 ** (-3 * t / (sec * m))
    h *= (1 - np.exp(-t / .012))[:, None]; h = signal.sosfilt(np.vstack([hp(lo), lp(hi)]), h, axis=0); h = np.vstack([np.zeros((int(pre * SR / 1000), 2)), h]); return (h / np.sqrt((h ** 2).sum(0).mean())).astype(F)
def hall(x, sec=2.2, pre=18, lo=260, hi=8000, seed=5): """響きだけを返す""" ; return signal.oaconvolve(st(x), _hall(sec, pre, lo, hi, seed), axes=0).astype(F)
def shift(x, s):
    """長さを変えずに、高さだけを変える"""
    import pedalboard as pb; return pb.PitchShift(semitones=float(s))(st(x).T.astype(F), SR).T.astype(F)
def shimmer(x, sec=3.0, up=12, amt=.5, **k): a = hall(x, sec, **k); return a + pad(hall(shift(a, up), sec * .8, seed=9, lo=500), len(a)) * amt
# ---------------- 形を変える ----------------
def warp(x, cents=12, rate=.7, flut=3, seed=1):
    """テープのゆれ（ゆっくりのゆれ＋細かいふるえ）"""
    x = st(x); n = len(x); t = np.arange(n) / SR; R = np.random.default_rng(seed); r = 2 ** ((cents * np.sin(2 * np.pi * rate * t + R.uniform(0, 6)) * (1 + .4 * np.sin(2 * np.pi * rate * .37 * t)) + flut * np.sin(2 * np.pi * 7.3 * t + R.uniform(0, 6))) / 1200); p = np.cumsum(r) - 1; p = p[p < n - 2]; i = p.astype(int); f = (p - i)[:, None]; return (x[i] * (1 - f) + x[i + 1] * f).astype(F)
def glide(x, r0, r1, curve=1.0):
    """速さを r0 から r1 へ変えながら鳴らす（テープが止まる・動き出す）"""
    x = st(x); n = len(x); u = np.linspace(0, 1, n) ** curve; p = np.cumsum(r0 + (r1 - r0) * u); p = p[p < n - 2]; i = p.astype(int); f = (p - i)[:, None]; return (x[i] * (1 - f) + x[i + 1] * f).astype(F)
def vocode(mod, car, bands=28, lo=120, hi=11000, a=3, r=25, order=3):
    """mod（声・太鼓）の形を、car（和音・雑音）に移す"""
    m = mono(mod); c = st(car); n = min(len(m), len(c)); m, c = m[:n], c[:n]; E = np.geomspace(lo, hi, bands + 1); o = np.zeros((n, 2), F)
    for i in range(bands): s = bp(E[i], E[i + 1], order); e = envf(eq(m, s), a, r); q = eq(c, s); q = q / (np.sqrt(np.mean(q ** 2)) + 1e-6); o += q * e[:, None]
    return norm(o)
def grain(x, sec, size=.09, dens=40, pit=(0,), spread=1.0, seed=1, rev=.3, env=None):
    """音を細かい粒にして、空中にまく"""
    x = st(x); R = np.random.default_rng(seed); n = int(sec * SR); o = np.zeros((n + SR, 2), F); P = {p: semi(x, p) for p in set(pit)}
    for k in range(int(sec * dens)):
        q = P[pit[R.integers(len(pit))]]; L = int(size * R.uniform(.5, 1.6) * SR)
        if len(q) <= L + 1: continue
        i = R.integers(len(q) - L); g = q[i:i + L] * np.hanning(L)[:, None]; g = g[::-1] if R.random() < rev else g; t = R.integers(n); p = R.uniform(-spread, spread); o[t:t + L] += (mono(g)[:, None] * np.array([np.cos((p + 1) * np.pi / 4), np.sin((p + 1) * np.pi / 4)]) * (env(t / n) if env else 1)).astype(F)
    return o[:n]
def pan(x, p=0.0, w=1.0): x = st(x); m = x.mean(1, keepdims=True); s = (x[:, :1] - x[:, 1:]) / 2 * w; y = np.hstack([m + s, m - s]); return (y * np.array([np.cos((p + 1) * np.pi / 4), np.sin((p + 1) * np.pi / 4)]) * 2 ** .5).astype(F)
def far(x, d=.5, sec=1.8, seed=5):
    """遠くに置く: 高い音がへって、小さくなって、響きの割合がふえる（d 0＝目の前、1＝いちばん奥）"""
    x = st(x); y = eq(x, lp(16000 * (1 - d) + 2200 * d, 1), hp(60 + 160 * d)); w = hall(y, sec, pre=26 * (1 - d), hi=9000 - 4500 * d, seed=seed); return pad(y, len(w)) * dB(-9 * d) + w * (.12 + .75 * d) * .5
# ---------------- 曲の時間 ----------------
MEM = {"mode": "", "d": {}}      # 曲の一部だけを、全体と同じ大きさ・同じ音で作り直すための、おぼえ書き（"write"＝全体を作る時に、おぼえる・"read"＝一部を作る時に、使う）
def mem(key, f):
    """全体を作る時は f() の値をおぼえ、一部だけを作る時は、おぼえた値を使う"""
    if MEM["mode"] == "read" and key in MEM["d"]: v = MEM["d"][key]; return np.array(v) if isinstance(v, list) else v
    v = f()
    if MEM["mode"] == "write": MEM["d"][key] = v.tolist() if isinstance(v, np.ndarray) else float(v)
    return v
class Song:
    o = 0.0      # 一部だけを作る時の、はじまりの秒
    def __init__(s, bpm, bars, head=.12, tail=2.5, beats=4): s.bpm = bpm; s.b = 60 / bpm; s.beats = beats; s.head = head; s.n = int((head + bars * beats * s.b + tail) * SR); s.T = {}; s.K = []
    def t(s, bar, step=0.0): """小節と、16分の番号 → 秒""" ; return s.head + (bar * s.beats + step / 4) * s.b
    def put(s, tr, x, sec, g=0.0, p=None, w=1.0):
        T = s.T.setdefault(tr, np.zeros((s.n, 2), F)); x = edges(x); x = st(x) if p is None else pan(x, p, w); i = int(round((sec - s.o) * SR)); j = 0
        if i < 0: j, i = -i, 0
        m = min(len(x) - j, s.n - i)
        if m > 0: T[i:i + m] += x[j:j + m] * dB(g)
    def seq(s, tr, bar, pat, L, g=0.0, p=0.0, sw=0.0, jit=0.0, seed=1):
        """型: 文字ごとに、L の音を置く。O 強い・o ふつう・- 小さい・数字は L の番号"""
        R = np.random.default_rng(seed * 1000 + int(bar * 17)); pat = pat.replace(" ", ""); u = 16 * len(pat) // len(pat) / 16; q = s.beats * 4 / len(pat) if len(pat) % (s.beats * 4) else 1
        for i, c in enumerate(pat):
            if c == ".": continue
            x = L if not isinstance(L, (list, tuple)) else L[int(c) % len(L) if c.isdigit() else R.integers(len(L))]; v = {"O": 0, "o": -5, "-": -12}.get(c, -2) + R.normal(0, .5); s.put(tr, x, s.t(bar, i * q + (sw if i % 2 else 0)) + R.normal(0, jit), g + v, p if not isinstance(p, tuple) else R.uniform(*p))
    def duck(s, x, times, depth=.8, hold=.03, rel=.16, curve=2.0):
        """低い太鼓が鳴る瞬間だけ、へこませる"""
        g = np.ones(len(x), F); n = int((hold + rel) * SR); u = np.arange(n) / SR; w = 1 - depth * (1 - np.clip((u - hold) / rel, 0, 1) ** (1 / curve)); a = int(.004 * SR)
        for t in times:
            i = int((t - s.o) * SR)
            if 0 <= i < len(g): m = min(n, len(g) - i); g[i:i + m] = np.minimum(g[i:i + m], w[:m]); j = max(0, i - a); g[j:i] = np.minimum(g[j:i], np.linspace(1, 1 - depth, i - j)) if i > j else g[j:i]
        return x * g[:, None]
    def ramp(s, pts):
        """[(秒, dB)…] → サンプルごとの倍率"""
        return dB(np.interp(np.arange(s.n) / SR + s.o, [p[0] for p in pts], [p[1] for p in pts])).astype(F)[:, None]
# ---------------- つりあい（旭さんがほめた歌6曲の、帯ごとの大きさのまん中。2026-12-29 に測った。全体を0としたdB） ----------------
BANDS = ((30, 60), (60, 120), (120, 250), (250, 500), (500, 1000), (1000, 2000), (2000, 4000), (4000, 8000), (8000, 16000))
LIKED = (-8.9, -5.2, -7.6, -9.9, -9.5, -11.4, -14.1, -16.6, -18.9)      # ペンネーム v8・透過率100% v2・愛してるゲーム v12・同ロック版 v3・夜明けの窓口・眠れない辞書
def bands(x):
    f, P = signal.welch(mono(x), SR, nperseg=8192); T = P[(f >= 30) & (f < 16000)].sum() + 1e-20; return np.array([10 * np.log10(P[(f >= a) & (f < b)].sum() / T + 1e-9) for a, b in BANDS])
def width(x): f, P = signal.welch(mono(x), SR, nperseg=8192); _, Q = signal.welch((x[:, 0] - x[:, 1]) / 2, SR, nperseg=8192); return float(10 * np.log10(Q[f > 150].sum() / P[f > 150].sum() + 1e-9))
def match(x, tgt=LIKED, amt=.75, lim=4.0, log=print):
    """全体の高さのつりあいを、目標に近づける、ゆるやかなふるい（帯ごとに lim dB まで・amt の割合だけ）"""
    c = np.sqrt([a * b for a, b in BANDS])
    def gains(): d = np.asarray(tgt) - bands(x); d = d - np.average(d, weights=(.5, 1, 1, 1, 1, 1, 1, .7, .4)); g = np.clip(d * amt, -lim, lim); return np.convolve(np.pad(g, 1, "edge"), (.15, .7, .15), "valid")
    g = mem(f"match{amt}", gains); n = 4096; f = np.linspace(0, SR / 2, n + 1); H = dB(np.interp(np.log(np.maximum(f, 20)), np.log(c), g)); h = signal.minimum_phase(signal.firwin2(2 * n + 1, f / (SR / 2), np.r_[H[:-1], H[-2]] ** 2), half=True) if False else signal.firwin2(2 * n + 1, f / (SR / 2), H); y = signal.oaconvolve(st(x), h[:, None], axes=0)[n:n + len(x)].astype(F); log("  つりあい直し " + " ".join(f"{v:+.1f}" for v in g)); return y
def widen(x, tgt=-8.0, lo=220, most=1.7):
    """低い所はまん中のまま、上だけ、左右の差を広げる（目標の幅まで）"""
    k = float(mem("widen", lambda: float(np.clip(10 ** ((tgt - width(x)) / 20), 1, most)))); m = x.mean(1, keepdims=True); d = x - m; h = eq(d, hp(lo, 2)); return (m + d + h * (k - 1)).astype(F)
def body(x, g=1.0, lo=70, hi=270, n0=130):
    """低い音に、体の部分（70〜270Hz）を足す: 根の音から、倍の高さの音を作って重ねる（小さなスピーカーでも、低音の動きが聞こえる）"""
    y = eq(x, lp(n0, 4)); r = np.sqrt((y ** 2).mean()) + 1e-9; e = envf(y, 3, 60)[:, None] + 1e-6; z = clip(y / (np.abs(y).max() + 1e-9), 14, .75, asym=.35); z = eq(z, bp(lo, hi, 3)); z = z * np.minimum(1, e / (np.percentile(e, 90) + 1e-9)); return (x + z * (r / (np.sqrt((z ** 2).mean()) + 1e-9)) * g).astype(F)
def master(x, target=-13.5, pre=None, ceil=-1.0, tone=None, log=print, bal=None, wide=None):
    if bal is not None: x = match(x, bal, log=log); x = match(x, bal, .5, 2.0, log=log)
    if wide is not None: x = widen(x, wide)
    pre = float(os.environ.get("PRE", "-9")) if pre is None else pre      # つぶす前の大きさ。大きいほど、山が切れて、つまった音になる
    x = eq(x, hp(24)); x = comp(x, -14, 1.6, 28, 180, 0); x = x * mem("peak", lambda: 1 / np.abs(x).max())
    if tone is not None: x = eq(x, *tone)
    x = x * mem("pre", lambda: dB(pre - lufs(x))); x = clip(x, 0, .35, os_=4)                # 山だけを、やわらかく切る
    for k_ in range(3): x = x * mem(f"out{k_}", lambda: dB(target - lufs(x))); x, g = limit(x, ceil)
    log(f"大きさ {lufs(x):.1f}LUFS 山 {20 * np.log10(np.abs(x).max()):.2f}dB リミッター {g:.1f}dB"); return x
