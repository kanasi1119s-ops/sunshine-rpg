#!/usr/bin/env python3
"""プロ音源（ベース）: 生の指弾きベースの録音（fetch_bass.py。半音ごと × 強さ4段 × くり返し4通り）を、人が弾くように並べ、アンプと卓の音に仕上げる。
- 音の頭は、弦をはじいた瞬間を測って合わせる（指が弦にふれる小さな音は、その前に鳴る）
- 同じ録音を続けて使わない（となりの半音の録音も、高さを直して借りる）。録音ごとの高さのずれと大きさのむらは、測って直す
- 続く音の前では、次の指が弦にふれて前の音が止まる。間があくときは、指を離す音が小さく鳴る
使い方: python3 tools/prosound/bass.py <MIDI> <出力.flac> [--len 秒] [--style pop|jrock|clean|loud] [--seed n]"""
import sys, os, json, zlib
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dsp import *
import midi
LIB = os.environ.get("PROSOUND", "/home/claude/pro") + "/bass/"
LAY = ["p", "mp", "mf", "f"]; EDGE = [46, 74, 103]          # 強さ（ふつうの音＝94）→ どの強さの録音を使うか
_ix = None
def lib():
    global _ix
    if _ix: return _ix
    ix = json.load(open(LIB + "bass.json")); D = {}
    for k, v in ix.items(): D[k] = (sf.read(LIB + f"bass-{k}.flac", dtype="float32")[0], v["slot"], {(n, l, r): (i, pk) for i, (n, l, r, pk) in enumerate(v["items"])})
    M = LIB + "bass-meta.json"
    if not os.path.exists(M):                                   # 録音ごとに、はじいた瞬間・高さのずれ・大きさを測る（最初の1回だけ）
        x, s, I = D["reg"]; o = {}
        for (n, l, r), (i, pk) in I.items():
            y = x[i * s:(i + 1) * s]; f = 440 * 2 ** ((n - 69) / 12); k = 88; e = np.convolve(np.abs(y), np.ones(k) / k, "same"); on = int(np.argmax(e > .3 * e[:SR // 4].max())); z = y[on + 6600:on + 6600 + SR]; T = SR / f
            Y = np.fft.rfft(z * np.hanning(len(z)), 4 * len(z)); ac = np.fft.irfft(np.abs(Y) ** 2)[:len(z)]; q = max(1, min(8, int(.35 * SR / T))); a = int(q * T - T * min(.45, .03 * q)); b = int(q * T + T * min(.45, .03 * q)) + 2; j = a + int(np.argmax(ac[a:b])); p = (ac[j - 1] - ac[j + 1]) / (2 * (ac[j - 1] - 2 * ac[j] + ac[j + 1]))
            o[f"{n},{l},{r}"] = [on, float(1200 * np.log2(SR * q / (j + p) / f)), float(db(y[on:on + int(.4 * SR)] * pk))]
        json.dump(o, open(M, "w"))
    m = {tuple(int(t) if t.isdigit() else t for t in k.split(",")): v for k, v in json.load(open(M)).items()}
    lv = {l: np.median([v[2] for k, v in m.items() if k[1] == l and 28 <= k[0] <= 45]) for l in LAY}; _ix = (D, m, lv); return _ix
def play(x, rate):
    """x を rate（1＝もとの速さ。数か、時間ごとの列）で読む。2倍の細かさにしてから、なめらかな曲線でつなぐ"""
    if np.isscalar(rate): n = int(len(x) / rate) - 4; pos = np.arange(n) * rate
    else: pos = np.cumsum(rate) - rate[0]; pos = pos[pos < len(x) - 4]
    y = np.concatenate([np.zeros(2, np.float32), resample_poly(x, 2, 1).astype(np.float32), np.zeros(6, np.float32)]); p = pos * 2 + 2; i = p.astype(np.int64); t = (p - i).astype(np.float32); a, b, c, d = y[i - 1], y[i], y[i + 1], y[i + 2]
    return b + .5 * t * (c - a + t * (2 * a - 5 * b + 4 * c - d + t * (3 * (b - c) + d - a)))
def events(path, ch=None):
    R, N, P = midi.read(path); R = [r for r in R if r[2] != 9 and (ch is None or r[2] == ch)]; m = np.median([r[4] for r in R]); return [(t, d, p, v * 94 / m) for t, d, c, p, v, i in R]
def render(ev, dur, seed=1, even=.8, rel=-9.0, ghost=0.0):
    D, m, lv = lib(); x, s, I = D["reg"]; xr, sr_, Ir = D["rel"]; xg, sg, Ig = D["ghost"]; rnd = np.random.default_rng(seed); n = int(dur * SR) + SR; out = np.zeros(n, np.float32); last = []; ev = sorted(ev)
    for i, (t, d, p, v) in enumerate(ev):
        while p < 23: p += 12
        while p > 64: p -= 12
        nx = ev[i + 1][0] if i + 1 < len(ev) else 1e9; l = LAY[int(np.searchsorted(EDGE, v + rnd.normal(0, 2.5)))]
        C = [(p + q, l, r) for q in (0, 0, -1, 1) for r in (1, 2, 3, 4) if 23 <= p + q <= 64 and (p + q, l, r) not in last]; k = C[rnd.integers(len(C))]; last = (last + [k])[-5:]; j, pk = I[k]; on, cents, L = m[k]
        rate = 2 ** (((p - k[0]) * 100 - cents + rnd.normal(0, 1.2)) / 1200); y = play(x[j * s:(j + 1) * s], rate) * pk; y[:220] *= np.linspace(0, 1, 220) ** 2
        g = 10 ** ((even * (lv[l] - L) + (v - 94) * .085) / 20) * 10 ** (np.interp(LAY.index(l), range(4), [6, 3.2, 0, -2.6]) / 20)      # 録音のむらをならし、段のちがいは音色で残して大きさは近づける
        st = int(round(t * SR)) - int(on / rate); e = min(t + d, nx); gap = nx - (t + d); f = .014 if gap < .07 else .045; e = nx - .002 if gap < .07 else e; a = int(round((e - f) * SR)) - st; b = a + int(f * SR)
        if b < len(y): a = max(a, 0); y = y[:b]; w = np.linspace(0, 1, b - a); y[a:b] *= np.cos(w * np.pi / 2) ** 2
        if st < 0: y = y[-st:]; st = 0
        o = min(len(y), n - st); out[st:st + o] += y[:o] * g
        if gap > .09 and rel > -40 and d < 4:
            r = int(rnd.integers(1, 5)); j, pk = Ir[(p, "rel", r)]; z = xr[j * sr_:(j + 1) * sr_] * pk * g * 10 ** ((rel - 4 * d) / 20); z[:400] *= np.linspace(0, 1, 400) ** 2; q = int((t + d - .034) * SR); o = min(len(z), n - q); out[q:q + o] += z[:o]          # 録音は、鳴っている途中から始まるので、なめらかに入れる
    return out
def tone(x, style="pop", drive=1.0, bright=0.0, low=0.0, mid=0.0, show=True):
    """直の音（線でつないだ音）とアンプの音をまぜて、卓で整える。pop は歪みをほとんど入れない（2026-12-27: 歪ませるほど、ベースだけの点も、曲の点も下がった。7.25 → 7.70）"""
    x = eq(x, hpf(34)); x = x * 10 ** ((-20 - db(x[np.abs(x) > 1e-4])) / 20)
    x = comp(x, -22, 3.5, 14, 110, 8, 4, rms=2, show=show and "はじめ")                                                  # 指の強さのむらをならす
    lo = eq(x, lpf(190), lpf(190)); hi = eq(x, hpf(190), hpf(190)); lo = comp(lo, -25, 5, 25, 160, 8, 3, rms=8, show=show and "低い所")   # 低い所は、いつも同じ大きさに
    A = {"pop": (.15, .12, -14, -3), "jrock": (2.4, .62, -5, 0), "clean": (1.1, .35, -8, 0), "loud": (5.0, .8, -2, 0)}[style]; amp = eq(x, hpf(70), pk(750, 5, .7), hs(1800, 5)); amp = sat(amp * 7, A[0] * drive, 1, asym=.12, os_=4) / 7; amp = eq(amp, hpf(60), pk(110, 2.5, .9), pk(380, -4, .9), pk(1500, 3, .8), lpf(4300, .8), lpf(5200))    # アンプ（真空管）と箱（スピーカー）
    amp = amp * 10 ** ((db(hi) - db(eq(amp, hpf(190)))) / 20); d = eq(hi, pk(300, -3, .9), pk(2600, 3, .8), hs(5000, 2)); h = d * (1 - A[1]) + eq(amp, hpf(150)) * A[1]
    y = lo + h * 10 ** (1.5 / 20); y = eq(y, pk(700, A[2], .45), pk(160, A[3], 1.2), pk(75, 1.5 + low, .8), pk(260, -2.5, 1.0), pk(900, 2 + mid, .8), hs(2200, 1.5 + bright))
    y = comp(y, -19, 3, 6, 80, 6, 2, rms=1, hp=60, show=show and "まとめ"); return y * .5 / np.abs(y).max()
if __name__ == "__main__":
    A = [a for a in sys.argv[1:]]; opt = lambda k, d=None: A[A.index(k) + 1] if k in A else d; ev = events(A[0]); L = float(opt("--len", max(t + d for t, d, *_ in ev) + 2)); ev = [e for e in ev if e[0] < L]
    y = tone(render(ev, L, int(opt("--seed", 1))), opt("--style", "pop"))[:int(L * SR)]; sf.write(A[1], np.stack([y, y], 1), SR, subtype="PCM_24"); print(len(ev), "音", "高さごと(dB)", np.round(ltas(y) - ltas(y).max(), 1))
