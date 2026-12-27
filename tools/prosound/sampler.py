"""プロ音源（音の高さがある楽器いろいろ）の弾き手: fetch_notes.py でまとめた録音を、人が弾くように並べる。
- mono(): ベースのように1音ずつ弾く楽器。次の音の前で前の音が止まり、間があくと指を離す音が鳴る
- poly(): 鍵盤・和音。ペダル（音をのばす区間）と、離したときの消え方つき
- 録音ごとの高さのずれ・大きさのむらは、測った値で直す。同じ録音は続けて使わない。強さで録音そのものが変わる"""
import os, sys, json, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dsp import *
D = os.environ.get("PROSOUND", "/home/claude/pro") + "/notes/"; _L = {}; STRETCH = {"steinway", "yamahaC3", "knight", "yupright", "cp80", "osiris"}
def play(x, rate, n=None):
    """x（n×ch）を rate（1＝もとの速さ。数か、時間ごとの列）で読む。2倍の細かさにしてから、なめらかな曲線でつなぐ"""
    x = x if x.ndim > 1 else x[:, None]
    if np.isscalar(rate): m = int(len(x) / rate) - 4; m = min(m, n) if n else m; pos = np.arange(max(m, 0)) * rate
    else: pos = np.cumsum(rate) - rate[0]; pos = pos[pos < len(x) - 4]
    if not len(pos): return np.zeros((0, x.shape[1]), np.float32)
    x = x[:int(pos[-1]) + 8]; y = np.concatenate([np.zeros((2, x.shape[1]), np.float32), resample_poly(x, 2, 1, axis=0).astype(np.float32), np.zeros((6, x.shape[1]), np.float32)]); p = pos * 2 + 2; i = p.astype(np.int64); t = (p - i).astype(np.float32)[:, None]; a, b, c, d = y[i - 1], y[i], y[i + 1], y[i + 2]
    return b + .5 * t * (c - a + t * (2 * a - 5 * b + 4 * c - d + t * (3 * (b - c) + d - a)))
class Lib:
    def __init__(s, name):
        ix = json.load(open(D + name + ".json")); s.name = name; s.A = {}
        for a, q in ix.items():
            if a[0] == "_": continue
            I = [dict(n=m[0], l=m[1], r=m[2], at=m[3], len=m[4], pk=m[5], on=m[6], c=m[7], lv=m[8], q=m[9], g=m[10] if len(m) > 10 else 0.0, skip=m[11] if len(m) > 11 else 0) for m in q["items"]]; k = len(q["layers"]); L = [np.median([i["lv"] for i in I if i["l"] == j]) for j in range(k)]
            # 強さの段ごとに、高さによる大きさのちがいをなめらかな線で表す（録音のむらだけを直すため）
            F = [np.polyfit([i["n"] for i in I if i["l"] == j], [i["lv"] for i in I if i["l"] == j], 2) if sum(i["l"] == j for i in I) > 6 else np.array([0, 0, L[j]]) for j in range(k)]; s.A[a] = dict(I=I, k=k, lv=L, fit=F, by={}, notes=sorted({i["n"] for i in I}))
            for j, i in enumerate(I):
                if not i["skip"]: s.A[a]["by"].setdefault((i["n"], i["l"]), []).append(j)
            s.A[a]["notes"] = sorted({n for n, _ in s.A[a]["by"]})
            if s.name in STRETCH:      # ピアノは、低い音を少し低く・高い音を少し高く調律してある。そのゆるやかな曲線は残して、1本ごとのずれだけを直す
                G = [i for i in I if i["q"] > .55]; k = np.polyfit([i["n"] for i in G], [i["c"] for i in G], 3)
                for i in I: i["c"] -= float(np.polyval(k, i["n"])); i["g"] = 0.0
        s.last = {}
    def get(s, art, i):
        q = s.A[art]["I"][i]
        if "x" not in s.A[art]: s.A[art]["x"] = sf.read(f"{D}{s.name}-{art}.flac", dtype="int16", always_2d=True)[0]
        return s.A[art]["x"][q["at"]:q["at"] + q["len"]].astype(np.float32) * (q["pk"] / 32768), q
    def pick(s, art, p, l, R, keep=5, near=1):
        """高さ p・強さの段 l に近い録音を選ぶ。となりの半音の録音も借りる"""
        A = s.A[art]; N = A["notes"]; d0 = min(abs(n - p) for n in N); C = []
        for n in N:
            if abs(n - p) <= max(d0, min(near, 2)) + (0 if d0 else 0):
                for dl in (0, 1, -1, 2, -2, 3, -3):
                    c = A["by"].get((n, l + dl))
                    if c: C += [(abs(n - p) * .6 + abs(dl) * 9, i) for i in c]; break
        o = s.last.setdefault(art, []); F = [(w, i) for w, i in C if i not in o] or C; w = np.exp(-np.array([a for a, _ in F])); i = F[int(R.choice(len(F), p=w / w.sum()))][1]; s.last[art] = (o + [i])[-keep:]; return i
def lib(n):
    if n not in _L: _L[n] = Lib(n)
    return _L[n]
def layer(A, v, edges=None):
    k = A["k"]; e = edges or {1: [], 2: [84], 3: [60, 98], 4: [44, 74, 104], 5: [36, 58, 82, 106]}.get(k, list(np.linspace(20, 120, k + 1)[1:-1])); return int(min(k - 1, np.searchsorted(e, v)))
def level(A, l, v, p, dyn):
    """この強さで、ほしい大きさ（dB）。段のちがいは音色で残し、大きさは dyn の割合だけ残す"""
    top = np.polyval(A["fit"][-1], np.clip(p, A["notes"][0], A["notes"][-1])); return top + dyn * 20 * np.log10(max(v, 4) / 110)
def mono(ev, dur, name, art="reg", seed=1, even=.8, dyn=1.0, rel=-9.0, edges=None, near=1, rng=(23, 64), stop=.045, glide=None, oct_=0, short=None, settle=.8, lat=0.0, vib=None):
    """ev=[(秒, 長さ, 高さ, 強さ)] → モノラル。glide={音の番号: (何半音下から, 秒)}（すべらせて入る。マイナスなら上から）。vib＝(何秒後から, 1秒に何回, 深さセント, この長さより長い音だけ)。short＝この長さ（秒）より短い音は、別の弾き方（stac）で"""
    B = lib(name); A = B.A[art]; R = np.random.default_rng(seed); n = int(dur * SR) + SR; out = np.zeros(n, np.float32); ev = sorted(ev)
    for i, (t, d, p, v) in enumerate(ev):
        p += 12 * oct_
        while p < rng[0]: p += 12
        while p > rng[1]: p -= 12
        nx = ev[i + 1][0] if i + 1 < len(ev) else 1e9; a_ = "stac" if short and d < short and "stac" in B.A else art; A_ = B.A[a_]; l = layer(A_, v + R.normal(0, 2.5), edges if a_ == art else None); x, q = B.get(a_, B.pick(a_, p, l, R, near=near)); r = 2 ** (((p - q["n"]) * 100 - q["c"] + R.normal(0, 1.2)) / 1200); want = level(A, l, v, p, dyn); g = 10 ** ((even * (want - q["lv"]) + (1 - even) * (want - np.polyval(A_["fit"][l], np.clip(q["n"], A_["notes"][0], A_["notes"][-1])))) / 20)
        rate = r
        if q["g"] > 6: k = np.arange(int(len(x) / r) + 10) / SR - q["on"] / SR; rate = r * 2 ** (-q["g"] * settle * np.exp(-np.maximum(k, 0) / .25) / 1200)      # 強くはじいた音の、はじめの高い分を、ほとんどなくす
        if glide and i in glide: s_, sec = glide[i]; m = int(sec * SR); rate = np.full(int(len(x) / r) + 10, r) if np.isscalar(rate) else rate; w = np.linspace(0, 1, m); rate[:m] = rate[:m] * 2 ** (-s_ * (1 - (3 * w ** 2 - 2 * w ** 3)) / 12)
        if vib and d >= vib[3]: rate = np.full(int(len(x) / r) + 10, r) if np.isscalar(rate) else rate; k = np.arange(len(rate)) / SR - q["on"] / r / SR - vib[0]; rate = rate * 2 ** (vib[2] * R.uniform(.85, 1.15) * np.clip(k / .35, 0, 1) * np.sin(2 * np.pi * vib[1] * R.uniform(.94, 1.06) * np.maximum(k, 0)) / 1200)
        y = play(x, rate)[:, 0]; y[:200] *= np.linspace(0, 1, 200) ** 2; st = int(round((t - lat) * SR)) - int(q["on"] / r); e = min(t + d, nx); gap = nx - (t + d); f = .013 if gap < .07 else stop; e = nx - .002 if gap < .07 else e; a = int(round((e - f) * SR)) - st; b = a + int(f * SR)
        if b < len(y) and b > 0: a = max(a, 0); y = y[:b]; w = np.linspace(0, 1, b - a); y[a:b] *= np.cos(w * np.pi / 2) ** 2
        if st < 0: y = y[-st:]; st = 0
        o = min(len(y), n - st)
        if o > 0: out[st:st + o] += y[:o] * g
        if gap > .09 and rel > -40 and "rel" in B.A and d < 4:
            z, q2 = B.get("rel", B.pick("rel", p, 0, R)); z = play(z, 2 ** ((p - q2["n"]) / 12))[:, 0]; z = z / (np.sqrt((z ** 2).mean()) + 1e-9) * 10 ** ((want + rel - 8 - 4 * d) / 20); z[:400] *= np.linspace(0, 1, 400) ** 2; s2 = int((t + d - .034) * SR); o = min(len(z), n - s2)
            if o > 0: out[s2:s2 + o] += z[:o]
    return out[:int(dur * SR)]
def poly(ev, dur, name, art="reg", seed=1, dyn=1.0, even=.7, ped=(), rel=.09, relart=None, relg=-14, edges=None, near=0, width=1.0, maxlen=None, strum=0.0):
    """鍵盤・和音。ped=[(秒, 秒)]（この間は、離しても音がのびる）。strum＝同時の音を、低い方から何秒ずつずらすか"""
    B = lib(name); A = B.A[art]; R = np.random.default_rng(seed); n = int(dur * SR) + SR; nc = 2 if B.get(art, 0)[0].shape[1] > 1 else 1; out = np.zeros((n, nc), np.float32); lo, hi = A["notes"][0], A["notes"][-1]; ev = sorted(ev, key=lambda e: (e[0], e[2])); next_same = {}
    for i in range(len(ev) - 1, -1, -1): t, d, p, v = ev[i]; ev[i] = (t, d, p, v, next_same.get(p, 1e9)); next_same[p] = t
    for t, d, p, v, nx in ev:
        e = t + d
        for a, b in ped:
            if a <= e < b or a <= t < b: e = max(e, b)
        e = min(e, nx - .004); l = layer(A, v + R.normal(0, 1.5), edges); x, q = B.get(art, B.pick(art, p, l, R, near=near)); r = 2 ** (((p - q["n"]) * 100 - q["c"]) / 1200); want = level(A, l, v, p, dyn); g = 10 ** ((even * (want - q["lv"]) + (1 - even) * (want - np.polyval(A["fit"][l], np.clip(q["n"], lo, hi)))) / 20); y = play(x, r, int((e - t + rel * 4 + .1) * SR) if e < 1e8 else None); y[:120] *= (np.linspace(0, 1, 120) ** 2)[:, None]
        st = int(round(t * SR)) - int(q["on"] / r); k = np.arange(len(y)) / SR - (e - t) - q["on"] / r / SR; y = y * np.exp(-np.maximum(k, 0) / (rel * (1.6 if p < 48 else 1 if p < 76 else .8)))[:, None].astype(np.float32); m = min(400, len(y)); y[-m:] *= np.linspace(1, 0, m)[:, None]
        if st < 0: y = y[-st:]; st = 0
        o = min(len(y), n - st)
        if o > 0: out[st:st + o] += y[:o] * g
        if relart and relart in B.A and e < dur:
            z, q2 = B.get(relart, B.pick(relart, p, 0, R)); z = play(z, 2 ** ((p - q2["n"]) / 12)); z = z / (np.sqrt((z ** 2).mean()) + 1e-9) * 10 ** ((want + relg - 3 * min(3, e - t)) / 20); z[:300] *= (np.linspace(0, 1, 300) ** 2)[:, None]; s2 = int(e * SR); o = min(len(z), n - s2)
            if o > 0: out[s2:s2 + o] += z[:o]
    out = out[:int(dur * SR)]
    if nc == 2 and width != 1: m = out.mean(1, keepdims=True); out = m + (out - m) * width
    return out
