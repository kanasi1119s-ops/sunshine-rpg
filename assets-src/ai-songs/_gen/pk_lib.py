"""プロ音源だけで書く曲（tools/prosound/songkit.py）の、共通の道具。曲の中身（旋律・型・音色）は、ここには置かない。曲ごとに台本で書く。
  k = Kit(128, [("前奏", 8), …], {"前奏": "intro", …}, "/tmp/song63", seed=63, swing=0, sw16=0)   # sw16: 16分の裏のおくれ
  k.chords({"前奏": ["Am9", "F G", …]})             # 小節ごとの和音。空白で区切ると、1小節に2つ（3つ・4つも書ける）
  k.comp("pad", 小節, "O_______", v=80, reg="hi")    # 和音の型。音の置き方は、前の和音の近くへ自動で（声部ごとに小さく動く・半音のとなりを作らない）
  k.bl("bass", 小節, "r-.R..57R.r.7.i.")             # 低音の型
  k.strum(ギター, 小節, "D..uD.xu", v)               # ギターの形も、和音の名前から自動で（4フレットの中・根音がいちばん下）
  k.cut / quiet / shut / held・k.sung（歌の楽譜）・k.para（ハモリ）・k.dyn（強弱の流れ）"""
import sys, os, re, itertools
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); sys.path[:0] = [ROOT + "/tools/prosound", ROOT + "/tools/composer"]
from songkit import *; import songkit, songrun, songvoc, gtr as GT
QUAL = {"": (0, 4, 7), "m": (0, 3, 7), "5": (0, 7), "6": (0, 4, 7, 9), "69": (0, 4, 7, 9, 2), "add9": (0, 4, 7, 2), "madd9": (0, 3, 7, 2), "maj7": (0, 4, 7, 11), "maj9": (0, 4, 7, 11, 2), "maj7#11": (0, 4, 7, 11, 6), "maj9#11": (0, 4, 7, 11, 2, 6), "7": (0, 4, 7, 10), "9": (0, 4, 7, 10, 2), "13": (0, 4, 7, 10, 9), "7b9": (0, 4, 7, 10, 1), "7#9": (0, 4, 7, 10, 3), "7#5": (0, 4, 8, 10), "7#11": (0, 4, 7, 10, 6), "7b13": (0, 4, 10, 8), "sus4": (0, 5, 7), "sus2": (0, 2, 7), "7sus4": (0, 5, 7, 10), "9sus4": (0, 5, 7, 10, 2), "m6": (0, 3, 7, 9), "m7": (0, 3, 7, 10), "m9": (0, 3, 7, 10, 2), "m11": (0, 3, 7, 10, 5), "mmaj7": (0, 3, 7, 11), "m7b5": (0, 3, 6, 10), "dim7": (0, 3, 6, 9), "aug": (0, 4, 8), "add11": (0, 4, 7, 5)}
ESS = {"add9": (4, 2), "madd9": (3, 2), "6": (4, 9), "69": (4, 9), "maj7": (4, 11), "maj9": (4, 11), "maj7#11": (4, 11, 6), "maj9#11": (4, 11, 6), "7": (4, 10), "9": (4, 10), "13": (4, 10, 9), "7b9": (4, 10, 1), "7#9": (4, 10, 3), "7#5": (4, 10, 8), "7#11": (4, 10, 6), "7b13": (4, 10, 8), "sus4": (5, 7), "sus2": (2, 7), "7sus4": (5, 10), "9sus4": (5, 10), "m6": (3, 9), "m7": (3, 10), "m9": (3, 10), "m11": (3, 10, 5), "mmaj7": (3, 11), "m7b5": (3, 6, 10), "dim7": (3, 6, 9), "aug": (4, 8), "add11": (4, 5)}      # 抜いてはいけない音
NOTE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
def split_(c):
    m = re.match(r"([A-G][#b]?)([^/]*)(?:/([A-G][#b]?))?$", c); assert m and m[2] in QUAL, c; f = lambda x: (NOTE[x[0]] + {"#": 1, "b": -1}.get(x[1:], 0)) % 12
    return f(m[1]), QUAL[m[2]], m[2], f(m[3]) if m[3] else f(m[1])
def pcs(c): r, q, _, b = split_(c); return [(r + x) % 12 for x in q]
class Kit:
    def __init__(k, bpm, SC, KIND, work, seed=1, swing=0.0, sw16=0.0, pre=1, tail=5.0, low=28):
        k.SC = SC; k.KIND = KIND; k.AT = {}; b = 0
        for n, l in SC: k.AT[n] = b; b += l
        k.BARS = b; k.LEN = dict(SC); k.low = low; k.s = s = Song(bpm, b, os.environ.get("WORK", work), swing=swing, pre=pre, tail=tail, seed=seed); k.CH = s.CH; k._v = {}; k._sh = {}; k.TU = None; k.LD = []
        if sw16:
            def sec(x): i = np.floor(x * 2 + 1e-9) / 2; f = (x - i) * 2; w = f * (.5 + sw16) / .5 if f < .5 else .5 + sw16 + (f - .5) * (.5 - sw16) / .5; return s.t0 + (i + w / 2) * s.b
            s.sec = sec
    def lead(k, N, d=.75):
        """歌（主役）の音を先に渡しておくと、comp の和音が、長くのばす歌の音と半音でぶつからない形になる"""
        k.LD = [(b, b + L, p) for b, L, p, *_ in N if L >= d]
    def FIN(k, n): return (k.AT[n] + k.LEN[n]) * 4
    def z(k, n, a=0, e=None): return ((k.AT[n] + a) * 4, (k.AT[n] + (k.LEN[n] if e is None else e)) * 4)
    def chords(k, D):
        for n, c in D.items(): c = c.split("|") if isinstance(c, str) else c; assert len(c) == k.LEN[n], (n, len(c), k.LEN[n]); k.s.chords(k.AT[n], [x.strip() for x in c])
        [split_(x) for v in k.CH.values() for x in v.split()]
    def cs(k, b): return k.CH[min(k.BARS - 1, max(0, int(b + 1e-6)))].split()
    def at(k, beat):
        """その拍の和音"""
        q = k.cs(beat // 4 + 1e-9); return q[min(len(q) - 1, int((beat % 4) * len(q) / 4 + 1e-6))]
    def ch(k, b, i=0): q = k.cs(b); return q[min(i, len(q) - 1)]
    def rt(k, c, lo=None): r = split_(c)[3]; lo = k.low if lo is None else lo; return lo + (r - lo) % 12
    # ---- 和音の置き方（前の和音の近くへ） ----
    def voice(k, c, reg="mid", lo=55, hi=74, n=4, root=False, avoid=()):
        """和音の名前 → 高さの並び。reg ごとに、前の置き方を覚えていて、いちばん動きの小さいものを選ぶ。avoid＝いま鳴っている旋律の音（半音でぶつからないように）"""
        r, q, nm, bs = split_(c); key = (reg, c, lo, hi, n, root, tuple(sorted(x % 12 for x in avoid))); pv = k._v.get(reg)
        ess = [(r + x) % 12 for x in ESS.get(nm, q[1:] if len(q) > 1 else q)]; P = [(r + x) % 12 for x in q]; pool = [p for p in range(lo, hi + 1) if p % 12 in P and not any((p - a) % 12 in (1, 11) for a in avoid)]; best = None
        for m in range(min(n, len(P) + 1), 1, -1):
            for C in itertools.combinations(pool, m):
                S = {x % 12 for x in C}; iv = [y - x for x, y in zip(C, C[1:])]
                if any(i == 1 or i > 9 for i in iv) or any(y - x == 13 for x in C for y in C): continue
                cost = 6 * sum(e not in S for e in ess) + 3 * (len(C) - len(S)) + (2.5 if not root and r in S and len(q) > 3 else 0) + 1.5 * sum(i == 2 for i in iv) + abs(np.mean(C) - (lo + hi) / 2) * .25
                if pv: cost += .55 * sum(min(abs(x - y) for y in pv) for x in C) + .3 * abs(np.mean(C) - np.mean(pv))
                if best is None or cost < best[0]: best = (cost, C)
            if best and best[0] < 14: break
        if not best and avoid: return k.voice(c, reg, lo, hi, n, root, tuple(sorted(avoid))[1:])
        assert best, (c, lo, hi, avoid); k._v[reg] = best[1]; return list(best[1])
    def comp(k, st, b, pat, v=88, reg=None, lo=55, hi=74, n=4, root=False, gate=.96, tr=0, avoid=(), roll=0.0, **o):
        """16分（12・8・24 も可）の型を、小節の中の和音ごとに置く"""
        pat = pat.replace(" ", ""); N = len(pat); q = k.cs(b); w = N // len(q)
        for i, c in enumerate(q):
            p = "." * (i * w) + pat[i * w:(i + 1) * w]
            if set(p) <= {".", "_"}: continue
            a, e = b * 4 + i * w * 4 / N, b * 4 + (i + 1) * w * 4 / N; av = set(avoid) | {p_ % 12 for x, y, p_ in k.LD if min(y, e) - max(x, a) > .4}
            k.s.comp(st, b, k.voice(c, reg or st, lo, hi, n, root, tuple(av)), p, v=v, gate=gate, tr=tr, n=N, roll=roll, **o)
    def bl(k, st, b, pat, v=100, gate=.92, lo=None, lay=.006):
        """低音の型。r 根音・3 5 7・6・R 1オクターブ上・O 2オクターブ上・g 弱いゴースト・i 次の根音へ半音で近づく・- のばす・. 休む"""
        s = k.s; R = s.R(st, b, pat); pat = pat.replace(" ", ""); N = len(pat); u = 4 / N; i = 0; nr = k.rt(k.at(b * 4 + 4), lo)
        while i < N:
            L = 1
            while i + L < N and pat[i + L] == "-": L += 1
            c = pat[i]
            if c != ".":
                nm = k.at(b * 4 + i * u + 1e-6); r = k.rt(nm, lo); q = set(pcs(nm)); f = lambda C: next((x for x in C if (r + x) % 12 in q), 12); p = {"r": r, "g": r, "R": r + 12, "O": r + 24, "3": r + f((3, 4)), "5": r + f((7, 6, 8)), "6": r + 9, "7": r + f((10, 11, 9)), "i": nr - 1 if nr - 1 >= (lo or k.low) else nr + 1}[c]
                s.add(st, b * 4 + i * u + R.normal(0, .003) + (lay if (i * u) % 1 > .01 else 0), L * u * (gate if c != "g" else .4), p, (v + (8 if i == 0 else 3 if (i * u) % 1 < .01 else -3) + (4 if c == "R" else 0) if c != "g" else v - 40) + R.normal(0, 2))
            i += L
    # ---- ギターの形 ----
    def shape(k, c, pos=None, strings=(6, 5, 4, 3, 2, 1), need=4):
        """和音の名前 → 押さえ方（"x-7-5-7-7-x"）。pos＝このフレットの近くで"""
        TU = k.TU or GT.TU; key = (c, pos, strings, need)
        if key in k._sh: return k._sh[key]
        r, q, nm, bs = split_(c); ess = {(r + x) % 12 for x in ESS.get(nm, q)} | {bs}; P = {(r + x) % 12 for x in q} | {bs}; best = None
        for base in range(0, 13):
            opt = []
            for st in (6, 5, 4, 3, 2, 1):
                F = [None] + ([f for f in ([0] if base <= 4 else []) + list(range(max(1, base), base + 4)) if (TU[st] + f) % 12 in P] if st in strings else []); opt.append(F)
            for S in itertools.product(*opt):
                on = [(st, f) for st, f in zip((6, 5, 4, 3, 2, 1), S) if f is not None]
                if len(on) < need: continue
                L = sorted(TU[st] + f for st, f in on); lowp = TU[on[0][0]] + on[0][1]
                if lowp % 12 != bs or lowp != L[0]: continue
                got = {p % 12 for p in L}
                if not ess <= got: continue
                iv = [y - x for x, y in zip(L, L[1:])]
                if 1 in iv: continue
                fr = [f for _, f in on if f]; gaps = sum(S[i] is None and any(x is not None for x in S[:i]) and any(x is not None for x in S[i + 1:]) for i in range(6)); fing = len(set(fr)) + sum(fr.count(x) - 1 for x in set(fr) if x != min(fr or [0])) if fr else 0
                if fing > 4: continue
                cost = .5 * (max(fr or [0]) - min(fr or [0])) + 1.2 * gaps + .22 * (abs((np.mean(fr) if fr else 0) - pos) if pos is not None else (np.mean(fr) if fr else 0)) - .8 * len(on) + .8 * sum(i == 2 for i in iv) + 1.5 * (len(L) - len(set(L))) + (.6 if iv and iv[0] < 5 and L[0] < 48 else 0)
                if best is None or cost < best[0]: best = (cost, S)
        assert best, ("ギターの形が見つからない", c, pos); k._sh[key] = "-".join("x" if f is None else str(f) for f in best[1]); return k._sh[key]
    def strum(k, g, b, pat, v=92, pos=None, d=.95, sp=.014, ring=True, strings=(6, 5, 4, 3, 2, 1), need=4):
        """かき鳴らし。小節の中の和音ごとに、形を変える"""
        pat = pat.replace(" ", ""); q = k.cs(b); w = 16 // len(q)
        for i, c in enumerate(q):
            p = "." * (i * w) + pat[i * w:(i + 1) * w]
            if set(p) - {"."}: g.pat(b, k.shape(c, pos, strings, need), p + ("" if i == len(q) - 1 else ""), v, d, sp, ring=ring)
    # ---- 切る・止める ----
    def cut(k, st, a, z):
        """a〜z 拍の音を消し、a より前から続く音は a で止める"""
        s = k.s
        if st in s.g:
            for g in s.g[st]:
                for q in g.S: g.S[q] = [[n[0], min(n[1], max(.05, a - n[0])), *n[2:]] if n[0] < a - .03 and n[0] + n[1] > a else n for n in g.S[q] if not a - .03 <= n[0] < z - .03]
        else: s.ev[st] = [e if isinstance(e[1], str) or not (e[0] < a - .03 and e[0] + e[1] > a) else (e[0], max(.05, a - e[0]), *e[2:]) for e in s.ev[st] if not a - .03 <= e[0] < z - .03]
    def quiet(k, a, z, keep=()): [k.cut(st, a, z) for st in k.s.P if st not in keep]
    def shut(k, n, gap=0.0, keep=()): [k.cut(st, k.FIN(n) - gap, 1e9) for st in k.s.P if st not in keep]
    # ---- 歌 ----
    def sung(k, D):
        """{場面: "A4か0.5 r1 | …"}。長さのうしろの t は、1拍の3分の1"""
        o = []; L_ = lambda x: float(x[:-1]) / 3 if x.endswith("t") else float(x)
        for n, t in D.items():
            q = 0.0; L = t.split("|"); assert len(L) == k.LEN[n], (n, "小節の数", len(L), k.LEN[n])
            for i, bar in enumerate(L):
                for w in bar.split():
                    if w[0] == "r": q += L_(w[1:]); continue
                    if w[0] == "~": x = o[-1]; o[-1] = (x[0], x[1] + L_(w[1:]), *x[2:]); q += L_(w[1:]); continue      # 前の小節の音を、のばす
                    m = re.match(r"([A-G][#b]?\d)([ぁ-ゖー]+)([\d.]+t?)$", w); assert m, (n, i, w); o.append((k.AT[n] * 4 + q, L_(m[3]), n2m(m[1]), m[2])); q += L_(m[3])
                assert abs(q - (i + 1) * 4) < 1e-6, (n, "小節", i, "合計", round(q - i * 4, 3), bar.strip()); q = (i + 1) * 4.0
        return sorted(o)
    def where(k, q):
        for n, _ in k.SC:
            if k.AT[n] * 4 - .01 <= q < k.FIN(n) - .01: return n, q - k.AT[n] * 4
        return k.SC[-1][0], 0.0
    def dyn(k, D):
        """{場面: (はじめ, 終わり)} → 2小節ごとに山のある、歌の強弱"""
        o = []
        for n, (a, z) in D.items():
            for q in range(0, int(k.LEN[n]), 2): st = (k.AT[n] + q) * 4; c = a + (z - a) * q / max(1, k.LEN[n] - 2); o += [[st, c - .05], [st + 3, c + .05], [st + 7.5, c]]
        return sorted(o)
    def vox(k): return songvoc.Vox(k.s, k.SC, k.AT, k.KIND)
    def melodize(k, N, st="mel", tr=12, v=92):
        """歌なしの版で、歌のかわりに鳴らす"""
        for b, d, p, w in N: k.s.add(st, b, d * .97, p + tr, v + (6 if b % 1 < .01 else 0))
def SV_(a, f, c=1.1): return dict(blend={"voice": "teto-soft", "amount": a}, consonant=c, formant=f)      # うしろの声の、やわらかさ
D_ = lambda **k: k; H_ = lambda f: ("hpf", f)
