#!/usr/bin/env python3
"""今あるドラムの音源（SF3）から、キックとスネアの1打だけを作りかえた、新しいドラムの音源を書き出す（2026-12-26）。
  1打ずつの録音に、高さの直し・帯の直し（EQ）・減り方の直し（胴の鳴りを長くする）をかけて、もう一度しまう。ほかの太鼓とシンバルは、そのまま。
  スネアは、「打ってからの時間 × 高さ」の表（synth）どおりに、一から作ることもできる（胴は1つの波、ざらつきは、べつの音源 Muldjord Kit〔CC BY 4.0〕のスネアと、乱数の雑音）。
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
            # 2026-12-26 作り直し（人間「スネアの音はもっと原曲の音に近づけなきゃダメ」）: 参考の録音のスネア 187打を、頭をぴったりそろえて、
            #   直前が静かな打だけから「打ってからの時間 × 高さ（1/3オクターブ）」の大きさを、10ミリ秒ごとに読んだ。分かったこと: ①胴は 220〜228Hz の1つの音で、20ミリ秒だけ太く鳴って、すぐ切れる
            #   ②1.2〜16kHz のざらつきが、打った瞬間から 0.12秒まで、ほとんど同じ大きさで続く（強く押しつぶした音）③左右に広がる（両わきは、まん中より 3〜4dB 小さいだけ）
            #   前の作り方は、6kHz から上が 10〜20dB 足りず、胴の鳴りが 30〜50ミリ秒の所で 9〜15dB 長かった。
            #   作り方: 胴は1つの波で作る。ざらつきは、Muldjord Kit の SnareRest（本物のスネア）を帯ごとに平らにしたものと、乱数の雑音を混ぜて、この表の大きさにする。録音の音は使っていない（数字だけ）
            synth=dict(take=("assets-src/soundfont/extra/drums-rock.sf3", "SnareRest"), t=[0, 5, 10, 20, 30, 40, 50, 60, 80, 100, 120, 140, 170, 200, 240, 300, 380], f=[125, 157, 198, 250, 315, 397, 500, 630, 794, 1000, 1260, 1587, 2000, 2520, 3175, 4000, 5040, 6350, 8000, 10079, 12699, 16000],
                body=dict(t=[-3, 0, 2, 8, 12, 16, 20, 26, 32, 40, 60, 90, 140, 220], a=[-37.0, -11.0, 0.0, 3.0, 2.0, -1.0, -5.0, -8.0, -12.0, -16.0, -22.0, -28.0, -39.0, -67.0], f=[216, 216, 216, 226, 227, 224, 221, 222, 222, 221, 220, 219, 219, 219]),
                mid=[[-60, -60, -60, -60, -5, -9, -14, -5, -9, -8, -30, -20, -21, -25, -18, -18, -19, -24, -27, -26, -24, -17],
                [-60, -60, -60, -60, -9, -12, -13, -10, -10, -12, -30, -22, -22, -23, -20, -19, -19, -24, -27, -25, -23, -16],
                [-60, -60, -60, -60, -18, -14, -12, -14, -11, -15, -26, -22, -21, -22, -20, -19, -19, -22, -23, -22, -21, -13],
                [-60, -60, -60, -60, -15, -13, -15, -13, -15, -16, -24, -21, -18, -20, -17, -16, -16, -20, -19, -19, -18, -11],
                [-60, -60, -60, -60, -13, -14, -16, -16, -16, -18, -21, -19, -17, -17, -17, -16, -16, -17, -17, -19, -18, -12],
                [-60, -60, -60, -60, -16, -17, -15, -16, -19, -24, -24, -19, -18, -17, -15, -16, -17, -17, -18, -18, -19, -13],
                [-60, -60, -60, -60, -18, -20, -21, -19, -21, -25, -34, -22, -20, -18, -17, -18, -17, -17, -19, -19, -19, -14],
                [-60, -60, -60, -60, -20, -25, -17, -21, -23, -28, -33, -24, -21, -19, -18, -19, -18, -19, -19, -20, -21, -16],
                [-60, -60, -60, -60, -24, -23, -26, -25, -27, -31, -26, -25, -24, -21, -20, -20, -20, -20, -21, -22, -23, -18],
                [-60, -60, -60, -60, -30, -28, -31, -29, -30, -31, -27, -29, -23, -22, -22, -20, -22, -21, -23, -25, -26, -22],
                [-60, -60, -60, -60, -35, -33, -33, -34, -33, -30, -28, -28, -22, -23, -23, -23, -24, -23, -26, -28, -30, -28],
                [-60, -60, -60, -60, -37, -38, -37, -33, -38, -37, -29, -30, -23, -25, -26, -27, -26, -26, -28, -30, -34, -31],
                [-60, -60, -60, -60, -41, -44, -41, -42, -44, -40, -33, -32, -26, -27, -29, -31, -28, -28, -31, -35, -39, -35],
                [-60, -60, -60, -60, -46, -47, -47, -45, -47, -49, -33, -36, -28, -31, -35, -36, -31, -31, -34, -39, -44, -40],
                [-60, -60, -60, -60, -54, -54, -53, -55, -53, -57, -38, -38, -33, -33, -39, -42, -33, -34, -37, -44, -50, -46],
                [-60, -60, -60, -60, -63, -63, -63, -63, -62, -66, -43, -43, -37, -37, -48, -51, -38, -39, -44, -51, -61, -54],
                [-60, -60, -60, -60, -83, -75, -76, -75, -77, -79, -50, -50, -45, -45, -66, -69, -45, -45, -52, -62, -75, -67]],
                side=[[-47, -48, -28, -36, -15, -17, -19, -21, -22, -22, -27, -24, -23, -26, -23, -22, -25, -26, -27, -26, -26, -21],
                [-40, -45, -25, -32, -16, -18, -17, -20, -21, -22, -28, -26, -26, -26, -24, -24, -25, -27, -28, -27, -26, -19],
                [-34, -42, -22, -24, -17, -19, -13, -21, -19, -20, -31, -28, -26, -25, -23, -24, -24, -27, -27, -26, -25, -16],
                [-25, -31, -18, -18, -20, -21, -20, -22, -22, -21, -29, -24, -23, -23, -21, -20, -22, -23, -25, -23, -21, -14],
                [-27, -33, -20, -18, -17, -19, -18, -22, -19, -19, -23, -22, -20, -21, -20, -20, -20, -21, -21, -22, -21, -14],
                [-26, -35, -19, -17, -13, -18, -19, -23, -20, -19, -21, -19, -22, -21, -20, -19, -20, -19, -22, -21, -21, -14],
                [-34, -42, -21, -22, -19, -20, -24, -25, -23, -23, -23, -21, -23, -21, -18, -20, -19, -20, -21, -20, -20, -15],
                [-40, -44, -22, -22, -19, -20, -26, -24, -23, -23, -21, -22, -22, -21, -21, -19, -20, -20, -22, -23, -22, -16],
                [-36, -41, -31, -24, -26, -23, -27, -26, -22, -24, -23, -25, -25, -24, -22, -21, -22, -22, -23, -24, -24, -19],
                [-39, -47, -26, -30, -31, -30, -27, -28, -24, -29, -25, -27, -26, -25, -26, -24, -23, -25, -25, -27, -27, -23],
                [-45, -45, -31, -35, -28, -33, -30, -29, -30, -34, -29, -28, -27, -27, -24, -26, -26, -26, -27, -30, -32, -28],
                [-48, -48, -35, -36, -33, -34, -33, -31, -32, -34, -32, -31, -29, -29, -27, -27, -28, -29, -30, -31, -35, -31],
                [-53, -53, -42, -40, -36, -37, -37, -36, -36, -37, -37, -32, -31, -31, -30, -30, -30, -31, -32, -34, -39, -37],
                [-58, -58, -46, -46, -42, -43, -42, -41, -40, -42, -43, -37, -33, -33, -32, -32, -32, -34, -35, -38, -45, -43],
                [-64, -64, -52, -52, -49, -49, -48, -46, -45, -48, -49, -39, -37, -36, -35, -34, -35, -37, -38, -43, -50, -50],
                [-74, -74, -62, -62, -58, -58, -57, -55, -54, -57, -60, -44, -41, -41, -40, -39, -41, -43, -43, -49, -60, -62],
                [-87, -87, -75, -75, -70, -70, -69, -67, -66, -69, -75, -53, -48, -47, -48, -46, -47, -50, -51, -58, -73, -77]])),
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
def synth(c, vel, seed, src, sr=44100):
    """表（打ってからの時間 × 高さ）どおりのスネアを1打作る。vel: 弱い打は、高い所を小さく・短く。src: ざらつきの元にする録音 (n, 2)"""
    from scipy.signal import sosfiltfilt
    from scipy.interpolate import PchipInterpolator
    T, F = np.array(c["t"], float), np.array(c["f"], float); rng = np.random.default_rng(seed); pre, n, pad = int(0.004 * sr), int(0.46 * sr), 4000; tt = (np.arange(n) - pre) / sr * 1000; soft = 1 - min(vel, 110) / 110
    bp = lambda x, f: sosfiltfilt(butter(3, [f * 2 ** (-1 / 6), min(f * 2 ** (1 / 6), 21000)], "bp", fs=sr, output="sos"), x); w = np.hanning(int(0.012 * sr)); w /= w.sum()
    def rough(x):
        e = np.convolve(np.abs(x), np.ones(44) / 44, "same"); a = int(np.argmax(e > e.max() * 0.25)) - pre; q = x[max(0, a):][:n + pad - max(0, -a)]; z = np.zeros(n + 2 * pad); z[pad + max(0, -a):][:len(q)] = q; z[:pad + pre - 30] = 1e-5 * rng.standard_normal(pad + pre - 30); g = rng.standard_normal(n + 2 * pad); o = []
        m = np.interp((np.arange(n + 2 * pad) - pad - pre) / sr * 1000, [0, 60, 140], [0.7, 0.7, 0])
        for f in F: u, v = bp(g, f), bp(z, f); v /= np.sqrt(np.convolve(v ** 2, w, "same")) + 1e-7; o.append((u / u.std() * np.sqrt(1 - m ** 2) + v * m)[pad:pad + n])
        return o
    def level(G, j): return 10 ** ((PchipInterpolator(T * (1 - 0.35 * soft), np.array(G, float)[:, j])(np.clip(tt, 0, T[-1] * (1 - 0.35 * soft))) - 9 * soft * max(0, np.log2(F[j] / 1000)) / 4) / 20) * np.interp(tt, [-1.2, 0.3], [0, 1]) * np.interp(tt, [380, 450], [1, 0])
    M, S = rough(src.mean(1)), rough(src[:, 0] - src[:, 1]); mid = sum(x * level(c["mid"], j) for j, x in enumerate(M)); side = sum(x * level(c["side"], j) for j, x in enumerate(S))
    b = c["body"]; ph = 2 * np.pi * np.cumsum(np.interp(tt, b["t"], b["f"])) / sr; mid = mid + np.sqrt(2) * 10 ** (np.interp(tt, b["t"], b["a"]) / 20) * (tt >= -3) * np.sin(ph - ph[int(0.001 * sr)])
    return np.stack([mid + side, mid - side], 1)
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
    LV = sorted({int(m[1]) for h in H[:-1] if rec(nm(h)) and "synth" in rec(nm(h)) and (m := re.search(r" v(\d+)", nm(h)))}); TK = {}
    for i, h in enumerate(H[:-1]):
        r = rec(nm(h))
        if r and i not in done:
            j = h[8] if h[9] & 6 and h[8] < len(H) - 1 and rec(nm(H[h[8]])) else i; xs = [sf.read(io.BytesIO(raw(H[k])), dtype="float32", always_2d=True)[0][:, 0] for k in dict.fromkeys((i, j))]; n = min(map(len, xs)); y = shape(np.stack([x[:n] for x in xs], 1).astype(float), h[5], r)
            if "synth" in r:                                                                  # 表から作ったスネアに取りかえる。大きさは、上の作り方のスネアとそろえる。同じ強さの段でも、1本ずつちがうざらつきにする
                c = r["synth"]; Q = TK.setdefault(c["take"], other(*c["take"])); v_ = int(re.search(r" v(\d+)", nm(h))[1]); k = LV.index(v_); q = Q[max(0, min(len(Q) - 1, k * len(Q) // len(LV)) - k % 2)]; assert q[1] == h[5]; z = synth(c, v_, 326 + k, q[0]); w = int(0.1 * h[5])
                if len(xs) == 1: z = z[:, :1]
                elif nm(h).endswith("R"): z = z[:, ::-1]
                y = z * np.sqrt((y[:w] ** 2).mean() / (z[:w] ** 2).mean())
            top = np.abs(y).max(); y = (np.sign(y) * np.where(np.abs(y) > 0.6, 0.6 + 0.37 * np.tanh((np.abs(y) - 0.6) / 0.37), np.abs(y)) if "synth" in r else y / top * 0.97) if top > 0.97 else y; st.setdefault(re.sub(r" v.*", "", nm(h)), []).append(top)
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
