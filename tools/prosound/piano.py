#!/usr/bin/env python3
"""プロ音源（グランドピアノ）: Salamander の生録音（fetch_piano.py。30音 × 強さ16段・左右）を、人が弾くように鳴らす。
- 強さは 1段ずつ別の録音。段のあいだは大きさをつないで、弱い音から強い音まで、なめらかに音色が変わる
- 同じ音を続けて弾くときは、となりの段・となりの高さの録音を借りて、毎回ちがう音にする
- 指を離すと、弦を止める音と、止まりきらない弦の響きが小さく残る。ペダル（CC64、または --pedal）を踏んでいる間は、ほかの弦も一緒に鳴る（共鳴）
使い方: python3 tools/prosound/piano.py <MIDI> <出力.flac> [--ch 番号] [--style pop|natural|soft] [--pedal bar=秒] [--len 秒] [--seed n]"""
import sys, os, json
import numpy as np, soundfile as sf
from collections import OrderedDict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dsp import *
import midi
LIB = os.environ.get("PROSOUND", "/home/claude/pro") + "/piano/"; _c = {}
VEL = [26, 34, 36, 43, 46, 50, 56, 64, 73, 80, 87, 93, 99, 107, 115, 127]      # 強さ → 段の境（録音した人の SFZ と同じ）
def lib():
    if "ix" in _c: return _c["ix"], _c["m"]
    ix = json.load(open(LIB + "piano.json")); M = LIB + "piano-meta.json"
    if not os.path.exists(M):                                   # ハンマーが当たった瞬間と、大きさ（最初の1回だけ測る）
        o = {}
        for v in range(1, 17):
            f = sf.SoundFile(LIB + f"v{v}.flac")
            for k, _, at, n, pk in ix[f"v{v}"]: f.seek(at); y = f.read(min(n, 30000), dtype="float32"); e = np.convolve(np.abs(y).max(1), np.ones(44) / 44, "same"); on = int(np.argmax(e > .25 * e[:13000].max())); o[f"{k},{v}"] = [on, float(db(y[on:on + 13000] * pk))]
        json.dump(o, open(M, "w"))
    _c["ix"] = {k: ({(a, b): (at, n, pk) for a, b, at, n, pk in v}, sf.SoundFile(LIB + k + ".flac")) for k, v in ix.items()}; _c["m"] = {tuple(map(int, k.split(","))): v for k, v in json.load(open(M)).items()}; _c["buf"] = OrderedDict(); return _c["ix"], _c["m"]
def smp(name, key):
    ix, _ = lib(); I, f = ix[name]; b = _c["buf"]; q = (name, key)
    if q in b: b.move_to_end(q); return b[q]
    at, n, pk = I[key]; f.seek(at); y = f.read(n, dtype="float32") * pk; b[q] = y
    while len(b) > 90: b.popitem(last=False)
    return y
def play(x, r):
    if abs(r - 1) < 1e-5: return x
    n = int(len(x) / r) - 4; p = np.arange(n) * r; i = p.astype(np.int64); t = (p - i).astype(np.float32)[:, None]; y = np.vstack([x[:1], x, x[-3:]]); a, b, c, d = y[i], y[i + 1], y[i + 2], y[i + 3]; return b + .5 * t * (c - a + t * (2 * a - 5 * b + 4 * c - d + t * (3 * (b - c) + d - a)))
KEYS = [21 + 3 * i for i in range(30)]
def reso(x, sec=3.2, lo=33, hi=88, seed=3):
    """ペダルで止め具の上がった弦たちの共鳴（弦の倍音の高さだけが、うっすら鳴る）"""
    if "res" not in _c:
        n = int(sec * SR); t = np.arange(n) / SR; R = np.random.default_rng(seed); h = np.zeros((n, 2), np.float32)
        for k in range(lo, hi + 1):
            f0 = 440 * 2 ** ((k - 69) / 12) * 2 ** (R.normal(0, 1.2) / 1200)
            for q in range(1, 7):
                f = f0 * q * np.sqrt(1 + 2.5e-4 * q * q)
                if f > 5500: break
                tau = 1.9 * (220 / max(f, 90)) ** .42; e = np.exp(-t / tau) * (1 - np.exp(-t / .03)) / q ** .8 * (f0 / 220) ** -.25; h[:, 0] += (e * np.cos(2 * np.pi * f * t + R.uniform(0, 6.28))).astype(np.float32); h[:, 1] += (e * np.cos(2 * np.pi * f * t + R.uniform(0, 6.28))).astype(np.float32)
        h *= np.linspace(1, 0, n)[:, None] ** .5; _c["res"] = (h / np.sqrt((h ** 2).sum(0).mean())).astype(np.float32)
    from scipy.signal import oaconvolve; return oaconvolve(x, _c["res"], axes=0)[:len(x)].astype(np.float32)
def events(path, ch=None): R, N, P = midi.read(path); return [(t, d, p, v) for t, d, c, p, v, i in R if c != 9 and (ch is None or c == ch)]
def pedals(path, ch=None):
    """MIDI の CC64 → [(踏んだ秒, 離した秒)]"""
    o = []; dn = None
    for t, c, n, v in midi.controls(path):
        if n == 64 and (ch is None or c == ch):
            if v >= 64 and dn is None: dn = t
            elif v < 64 and dn is not None: o.append((dn, t)); dn = None
    return o + ([(dn, 1e9)] if dn is not None else [])
def render(ev, dur, seed=1, ped=(), vel=1.0, rel=-11.0, harm=-17.0, res=-26.0, lat=.003, soft=0):
    """→ (直の音, ペダル中だけ共鳴へ送る音)。ev: (秒, 長さ, 高さ, 強さ 0〜127)。soft: 段を下げて、やわらかい音色にする"""
    ix, m = lib(); rnd = np.random.default_rng(seed); n = int(dur * SR) + SR; out = np.zeros((n, 2), np.float32); snd = np.zeros((n, 2), np.float32); last = {}; ev = sorted(ev); nxt = {}; P = sorted(ped)
    for i in range(len(ev) - 1, -1, -1): t, d, p, v = ev[i]; ev[i] = (t, d, p, v, nxt.get(p, 1e9)); nxt[p] = t
    for t, d, p, v, nx in ev:
        if t >= dur or not 21 <= p <= 108: continue
        v = float(np.clip(v * vel + rnd.normal(0, 1.5), 1, 127)); l = int(np.searchsorted(VEL, v)) + 1 - soft; l = min(16, max(1, l)); C = sorted(KEYS, key=lambda k: abs(k - p) + rnd.uniform(0, .6))[:2]; K = [(C[0], l)] + [(C[0], l + q) for q in (-1, 1) if 1 <= l + q <= 16] + ([(C[1], l)] if abs(C[1] - p) <= 2 else []); K = [k for k in K if k not in last.get(p, [])] or K[:1]; k = K[0] if not last.get(p) else K[rnd.integers(len(K))]; last[p] = (last.get(p, []) + [k])[-2:]
        a_, b_ = (0 if l == 1 else VEL[l - 2]), VEL[l - 1]; L = lambda q: m[(k[0], min(16, max(1, q)))][1]; w = (min(b_, v) - a_) / (b_ - a_) if soft == 0 else .5; want = L(l) + (w - .5) * (L(l + 1) - L(l - 1)) * .5; g = 10 ** ((want - m[k][1]) / 20); on = m[k][0]; r = 2 ** ((p - k[0]) / 12)
        off = t + d; pd = next((b for a, b in P if a <= off < b), None); hold = off if pd is None else pd; hold = min(hold, nx + .02); a0 = int((t + lat) * SR) - int(on / r); y = play(smp(f"v{k[1]}", k), r) * g; y[:130] *= np.linspace(0, 1, 130)[:, None]; f = int(SR * (.16 if p < 45 else .11 if p < 70 else .08)) if p < 90 else int(1.5 * SR); q = max(int((hold + lat) * SR) - a0, 600)
        if q + 4 * f < len(y): y = y[:q + 4 * f].copy(); y[q:] *= np.exp(-np.arange(4 * f) / f)[:, None] * (np.linspace(1, 0, 4 * f) ** .5)[:, None]
        s = max(0, -a0); a0 = max(0, a0); o = min(len(y) - s, n - a0); out[a0:a0 + o] += y[s:s + o]
        for a, b in P:                                          # ペダル中に鳴っている部分だけ、共鳴へ
            u, z = max(a0, int(a * SR)), min(a0 + o, int(min(b, dur) * SR))
            if z > u: snd[u:z] += y[s + u - a0:s + z - a0]
        if hold < nx - .03 and p < 90:                          # 鍵盤が上がる音と、弦を止めたときの響き
            q = int((hold + lat) * SR); z = smp("rel", (p, 0)) * 10 ** ((rel + (v - 80) * .05) / 20); o = min(len(z), n - q); 
            if o > 0: out[q:q + o] += z[:o]
            h = min((k_ for k_, z_ in ix["harm"][0]), key=lambda k_: abs(k_ - p)); z = play(smp("harm", (h, int(v > 70))), 2 ** ((p - h) / 12)) * 10 ** ((harm + (v - 90) * .12 - 5 * (hold - t)) / 20); z[:300] *= np.linspace(0, 1, 300)[:, None] ** 2; o = min(len(z), n - q)
            if o > 0 and hold - t < 6: out[q:q + o] += z[:o]
    N = int(dur * SR); out, snd = out[:N], snd[:N]
    if len(P): out = out + reso(snd) * 10 ** (res / 20)
    return out
def tone(x, style="pop", tgt=None, show=False):
    if db(x) < -110: return x
    x = x * 10 ** ((-20 - db(x[np.abs(x).max(1) > 1e-4])) / 20)
    if style == "pop": x = eq(x, hpf(45), pk(240, -2.5, .9), pk(3200, 2, .8), hs(7500, 3)); x = comp(x, -20, 2.6, 18, 160, 8, 2, rms=4, hp=80, show=show and "ピアノ"); x = sat(x, .9, .4)
    elif style == "soft": x = eq(x, hpf(40), pk(300, -1.5, .9), hs(5000, -2)); x = comp(x, -24, 2, 25, 220, 8, 2, rms=6, hp=80)
    else: x = eq(x, hpf(32))
    return x * .5 / np.abs(x).max()
if __name__ == "__main__":
    A = sys.argv[1:]; opt = lambda k, d=None: A[A.index(k) + 1] if k in A else d; c = opt("--ch"); c = int(c) if c else None; ev = events(A[0], c); L = float(opt("--len", max(t + d for t, d, *_ in ev) + 4)); ped = pedals(A[0], c)
    if opt("--pedal"): b = float(opt("--pedal").split("=")[-1]); ped = [(i * b + .06, (i + 1) * b) for i in range(int(L / b) + 1)]
    y = tone(render([e for e in ev if e[0] < L], L, int(opt("--seed", 1)), ped), opt("--style", "pop"), show=True); sf.write(A[1], y, SR, subtype="PCM_24"); print(len(ev), "音 ペダル", len(ped), "回 高さごと", np.round(ltas(y) - ltas(y).max()).astype(int))
