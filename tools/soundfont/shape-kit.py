#!/usr/bin/env python3
"""今あるドラムの音源（SF3）から、キックとスネアの1打だけを作りかえた、新しいドラムの音源を書き出す（2026-12-26）。
  1打ずつの録音に、高さの直し・帯の直し（EQ）・減り方の直し（胴の鳴りを長くする）をかけて、もう一度しまう。ほかの太鼓とシンバルは、そのまま。
  スネアは、べつの音源（Muldjord Kit。CC BY 4.0）の1打に取りかえて、「打ってからの時間 × 高さ」の表（grid）どおりに大きさを直すこともできる。
  参考の録音の音は使っていない（測った数値に合わせるだけ。CLAUDE.md 1-1）。
使い方: python3 tools/soundfont/shape-kit.py <元.sf3> <出力.sf3> <作り方の名前>"""
import struct, io, sys, re
import numpy as np, soundfile as sf
from scipy.signal import sosfilt, butter
from math import gcd
def biq(kind, sr, f, g, q=0.8):
    A = 10 ** (g / 40); w = 2 * np.pi * f / sr; c, s = np.cos(w), np.sin(w); al = s / (2 * q)
    if kind == "pk": b = [1 + al * A, -2 * c, 1 - al * A]; a = [1 + al / A, -2 * c, 1 - al / A]
    else:
        z = 2 * np.sqrt(A) * al; k = 1 if kind == "ls" else -1
        b = [A * ((A + 1) - k * (A - 1) * c + z), k * 2 * A * ((A - 1) - k * (A + 1) * c), A * ((A + 1) - k * (A - 1) * c - z)]; a = [(A + 1) + k * (A - 1) * c + z, -k * 2 * ((A - 1) + k * (A + 1) * c), (A + 1) + k * (A - 1) * c - z]
    return np.array([[v / a[0] for v in b] + [1.0, a[1] / a[0], a[2] / a[0]]])
# 作り方: 高さ（半音）・EQ・減り方の目標（打った山からの ms: dB。ここまでは持ち上げる。上げすぎは max まで）
RECIPES = {
    "warm": {   # 参考の録音7: キックは 45〜65Hz が長くのび、カチッは小さい。スネアは胴が 220Hz、長めに鳴って、ざらっとした高い所もある
        r"^KDrum": dict(semi=0.0, eq=[("hs", 2300, -11.0), ("pk", 90, -1.5, 1.0)], tail={0: 0, 30: -5, 60: -7, 100: -12, 160: -17, 260: -26, 400: -42}, max=9.0),
        r"^Snare(?!Rim v)": dict(semi=2.5, eq=[("hs", 420, 10.0), ("pk", 1100, 2.5, 0.8), ("hs", 5500, -4.0), ("pk", 170, 2.0, 1.4)], tail={0: 0, 20: -4, 60: -9, 100: -12, 150: -16, 220: -23, 350: -38}, max=9.0,
            # 2026-12-26 精度を上げる直し: 上の作り方だと、打った瞬間のざらっとした音（400Hz〜4kHz）が参考より 10〜25dB 小さく、40ミリ秒おくれて出ていた。
            # 手持ちのスネア全部を参考の表（高さ×時間）とくらべて、いちばん近かった Muldjord Kit の SnareRest に取りかえ、残りの差を grid で直す（打ってから 140ミリ秒までのずれ 6.0dB → 1.7dB）。大きさは、上の作り方のスネアとそろえる
            take=("assets-src/soundfont/extra/drums-rock.sf3", "SnareRest"), grid=([7, 27, 60, 110, 180, 270, 400], [198, 250, 315, 397, 500, 630, 794, 1000, 1260, 1587, 2000, 2520, 3175, 4000, 5040, 6350], [
            [-4.6, -2.3, -3.6, -5.6, -11.4, -11, -5.9, -5.1, -3.5, 0.6, 7.8, 6.1, 4.7, 5.2, 0.8, -8.7],
            [-12.1, -6.3, -1.5, -3.1, -6.6, -8.2, -4.6, 0, 4.6, 4.3, 6, 2.6, 4.3, 5.5, -1.7, -12.1],
            [-5.9, -0.1, 4.6, 0.1, -5.2, 2.8, 6, -2, -0.1, 2, 7.3, 8, 7.6, 7, 5.4, -0.3],
            [-12.1, -11, -8.9, -2.6, -1.5, -3.5, -6.2, -8, -2.8, 6.6, 11.9, 11.5, 7.9, 7.1, 7.1, 5.7],
            [-7.8, -7.2, -5.8, -1.7, -1, -2.3, -4, -5.2, -1.9, 4.3, 7.8, 7.4, 5.1, 4.6, 4.6, 3.7],
            [-3.6, -3.3, -2.7, -0.8, -0.4, -1, -1.8, -2.4, -0.9, 2, 3.6, 3.4, 2.4, 2.1, 2.1, 1.7],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]])),
    },
}
def shape(x, sr, r):
    """x: (n, 2) か (n, 1)。左右は同じ動きにする"""
    if r["semi"]:
        from scipy.signal import resample_poly
        p = 1000; q = int(round(p * 2 ** (r["semi"] / 12))); g = gcd(p, q); x = resample_poly(x, p // g, q // g, axis=0)
    for e in r["eq"]: x = sosfilt(biq(e[0], sr, e[1], e[2], e[3] if len(e) > 3 else 0.707), x, axis=0)
    h = max(1, int(0.004 * sr)); m = np.sqrt((x ** 2).mean(1)); e = np.sqrt(np.convolve(m ** 2, np.ones(3 * h) / (3 * h), "same")); pk = int(e[:int(0.06 * sr)].argmax()); t = (np.arange(len(x)) - pk) / sr * 1000
    want = np.interp(np.maximum(t, 0), list(r["tail"]), list(r["tail"].values())); have = 20 * np.log10(e / e[pk] + 1e-5); g = np.clip(want - have, 0, r["max"]); g[t < 8] = 0
    k = int(0.02 * sr); g = np.convolve(np.pad(g, (k, k), mode="edge"), np.hanning(2 * k + 1) / np.hanning(2 * k + 1).sum(), "same")[k:-k]; g *= np.interp(t, [0, 8, 30, 260, 420], [0, 0, 1, 1, 0])
    return x * (10 ** (g / 20))[:, None]
def on_grid(x, sr, grid):
    """x: (n, 2)。打ってからの時間（ミリ秒）× 高さ（Hz）の表の dB を、短い窓でなめらかにかける"""
    import warnings
    from scipy.signal import stft, istft
    T, F, G = (np.array(v, float) for v in grid); e = np.convolve(np.abs(x.mean(1)), np.ones(44) / 44, "same"); on = int(np.argmax(e > e.max() * 0.25)); n, hop, out = 768, 96, []
    for c in range(x.shape[1]):
        with warnings.catch_warnings():
            warnings.simplefilter("ignore"); f, t, Z = stft(np.r_[np.zeros(n), x[:, c], np.zeros(n)], sr, nperseg=n, noverlap=n - hop, boundary=None); ms = ((t * sr - n) - on) / sr * 1000
            gt = np.stack([np.interp(ms, T, G[:, k]) for k in range(len(F))], 1); g = np.stack([np.interp(np.log2(np.maximum(f, 20)), np.log2(F), r) for r in gt], 1); _, z = istft(Z * 10 ** (g / 20), sr, nperseg=n, noverlap=n - hop, boundary=None)
        out.append(np.pad(z, (0, max(0, n + len(x) - len(z))))[n:n + len(x)])
    return np.stack(out, 1)
def other(path, name):
    """べつの SF3 から、名前が「name v強さ L/R」の録音を、弱い順に [(n, 2), …] で読む"""
    d = open(path, "rb").read(); i = d.index(b"shdr"); n = struct.unpack("<I", d[i + 4:i + 8])[0]; b = d.index(b"smpl") + 8; o = {}
    for a in range(i + 8, i + 8 + n - 46, 46):
        h = struct.unpack_from("<20sIIIIIBbHH", d, a); m = re.match(name + r" v(\d+) ([LR])$", h[0].split(b"\0")[0].decode("latin1"))
        if m: o.setdefault(int(m[1]), {})[m[2]] = (sf.read(io.BytesIO(d[b + h[1]:b + h[2]]), dtype="float32", always_2d=True)[0][:, 0], h[5])
    return [(np.stack([v["L"][0], v["R"][0]], 1).astype(float), v["L"][1]) for _, v in sorted(o.items())]
def main(src, dst, name):
    d = open(src, "rb").read(); R = RECIPES[name]
    def chunks(a, z):
        while a + 8 <= z:
            n = struct.unpack("<I", d[a + 4:a + 8])[0]; yield d[a:a + 4], a, a + 8, n; a += 8 + n + (n & 1)
    L = {d[b:b + 4]: (a, b, n) for t, a, b, n in chunks(12, len(d)) if t == b"LIST"}; S = {t: (b, n) for t, a, b, n in chunks(L[b"sdta"][1] + 4, L[b"sdta"][1] + L[b"sdta"][2])}; P = {t: (b, n) for t, a, b, n in chunks(L[b"pdta"][1] + 4, L[b"pdta"][1] + L[b"pdta"][2])}
    sb, sn = S[b"smpl"]; hb, hn = P[b"shdr"]; H = [list(struct.unpack_from("<20sIIIIIBbHH", d, hb + i)) for i in range(0, hn, 46)]; done = {}; out = bytearray(); st = {}
    nm = lambda h: h[0].split(b"\0")[0].decode("latin1"); rec = lambda n: next((r for k, r in R.items() if re.search(k, n)), None)
    def raw(h): return d[sb + h[1]:sb + h[2]]
    LV = sorted({int(m[1]) for h in H[:-1] if rec(nm(h)) and "take" in rec(nm(h)) and (m := re.search(r" v(\d+)", nm(h)))}); TK = {}
    for i, h in enumerate(H[:-1]):
        r = rec(nm(h))
        if r and i not in done:
            j = h[8] if h[9] & 6 and h[8] < len(H) - 1 and rec(nm(H[h[8]])) else i; xs = [sf.read(io.BytesIO(raw(H[k])), dtype="float32", always_2d=True)[0][:, 0] for k in dict.fromkeys((i, j))]; n = min(map(len, xs)); y = shape(np.stack([x[:n] for x in xs], 1).astype(float), h[5], r)
            if "take" in r:                                                                   # べつのキットの1打に取りかえる。強さの段は、弱い方から順に当て、同じ段の2本には、となりの録音を使う（同じ音が続かないように）
                Q = TK.setdefault(r["take"], other(*r["take"])); k = LV.index(int(re.search(r" v(\d+)", nm(h))[1])); q = min(len(Q) - 1, k * len(Q) // len(LV)); z, sr2 = Q[q - 1 if k % 2 and q else q]; assert sr2 == h[5]; z = on_grid(z, sr2, r["grid"]); w = int(0.1 * sr2)
                if len(xs) == 1: z = z[:, :1]
                elif nm(h).endswith("R"): z = z[:, ::-1]
                y = z * np.sqrt((y[:w] ** 2).mean() / (z[:w] ** 2).mean())
            top = np.abs(y).max(); y = (np.sign(y) * np.where(np.abs(y) > 0.7, 0.7 + 0.27 * np.tanh((np.abs(y) - 0.7) / 0.27), np.abs(y)) if "take" in r else y / top * 0.97) if top > 0.97 else y; st.setdefault(re.sub(r" v.*", "", nm(h)), []).append(top)
            for c, k in enumerate(dict.fromkeys((i, j))): b = io.BytesIO(); sf.write(b, y[:, c].astype("float32"), h[5], format="OGG", subtype="VORBIS", compression_level=0.1); done[k] = b.getvalue()
    for i, h in enumerate(H[:-1]):
        b = done.get(i) or raw(h); a = len(out); out += b; h[1], h[2] = a, a + len(b)
        if len(out) & 1: out += b"\0"
    sm = b"smpl" + struct.pack("<I", len(out)) + bytes(out) + (b"\0" if len(out) & 1 else b""); oth = b"".join(t + struct.pack("<I", n) + d[b:b + n] + (b"\0" if n & 1 else b"") for t, (b, n) in S.items() if t != b"smpl"); sd = b"sdta" + sm + oth
    pd = bytearray(d[L[b"pdta"][1]:L[b"pdta"][1] + L[b"pdta"][2]]); o = hb - L[b"pdta"][1]
    for i, h in enumerate(H): struct.pack_into("<20sIIIIIBbHH", pd, o + i * 46, *h)
    inf = d[L[b"INFO"][1]:L[b"INFO"][1] + L[b"INFO"][2]]; lst = lambda b: b"LIST" + struct.pack("<I", len(b)) + b + (b"\0" if len(b) & 1 else b""); body = b"sfbk" + lst(inf) + lst(sd) + lst(bytes(pd)); open(dst, "wb").write(b"RIFF" + struct.pack("<I", len(body)) + body)
    print("○", dst, f"{len(body) / 1e6:.1f}MB・作りかえた録音 {len(done)} 本／", "・".join(f"{k} いちばん大きい山 {max(v):.2f}" for k, v in st.items()))
main(*sys.argv[1:4])
