"""MIDI（tools/composer/song.mjs build が書くもの。人間らしいずれと強さが入っている）を読む"""
import struct
def _vl(b, q):
    d = 0
    while True:
        c = b[q]; q += 1; d = d << 7 | c & 127
        if c < 128: return d, q
def controls(path): read(path); return sorted(_cc)
_cc = []
def read(path):
    """→ [(始まり秒, 長さ秒, チャンネル, 高さ, 強さ, トラック番号)], {トラック番号: 名前}, [(秒, チャンネル, ベンド -1〜1)]"""
    b = open(path, "rb").read(); div = struct.unpack(">H", b[12:14])[0]; o = 14; E = []; T = []; N = {}; P = []; ti = 0
    while o < len(b):
        n = struct.unpack(">I", b[o + 4:o + 8])[0]; q = o + 8; e = q + n; t = 0; rs = 0
        while q < e:
            d, q = _vl(b, q); t += d; s = b[q]
            if s == 0xFF:
                ty = b[q + 1]; l, q = _vl(b, q + 2)
                if ty == 0x51: T.append((t, int.from_bytes(b[q:q + 3], "big")))
                if ty == 3: N[ti] = b[q:q + l].decode("utf8", "replace")
                q += l; continue
            if s in (0xF0, 0xF7): l, q = _vl(b, q + 1); q += l; continue
            if s & 0x80: rs = s; q += 1
            k = rs >> 4
            if k in (12, 13): E.append((t, k, rs & 15, b[q], 0, ti)); q += 1
            else: E.append((t, k, rs & 15, b[q], b[q + 1], ti)); q += 2
        o = e; ti += 1
    T.sort(); T = T or [(0, 500000)]
    def sec(t):
        s = 0; pt, pv = 0, T[0][1]
        for a, v in T:
            if a >= t: break
            s += (a - pt) * pv / 1e6 / div; pt, pv = a, v
        return s + (t - pt) * pv / 1e6 / div
    on = {}; R = []; _cc.clear()
    for t, k, c, a, v, i in sorted(E, key=lambda x: (x[0], x[1] == 9 and x[4] > 0)):
        if k == 9 and v > 0: on.setdefault((i, c, a), []).append((t, v))
        elif k == 8 or (k == 9 and v == 0):
            if on.get((i, c, a)): t0, v0 = on[i, c, a].pop(0); R.append((sec(t0), sec(t) - sec(t0), c, a, v0, i))
        elif k == 11: _cc.append((sec(t), c, a, v))
        elif k == 14: P.append((sec(t), c, ((v << 7 | a) - 8192) / 8192))
    return sorted(R), N, P
