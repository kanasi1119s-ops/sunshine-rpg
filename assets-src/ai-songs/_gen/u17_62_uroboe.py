#!/usr/bin/env python3
# U17-62「うろ覚え」（仮）— ジャズ・カルテット（ピアノ・アーチトップのギター・ウッドベース・ドラム）。歌なし。4分の4・132のスウィング・変イ長調（とちゅうで変ロ長調）。148小節・約4分40秒。
# 2026-12-28 人間「とりあえず、明日の深夜2時まてひたすら曲作って。」の2曲め（題材・ジャンルは、こちらで決めた）
# 物語: 閉店後の店。ピアノの人が、昔だれかの鼻歌で聞いた曲を思い出そうとしている。覚えているのは、はじめの3つの音だけ（ド・シ♭・ミ♭）。
#   ギターの人は「ちがう、レ・ド・ファだ」と、1音高い所で言いはる。ドラムの人は、終わりのリズムだけ覚えている。ベースの人は、まん中の低い旋律だけ。
#   言い合いのあと、順番にならべてみると、ぜんぶ合っていた（ピアノのは1小節め、ギターのは4小節め）。はじめて、曲がまるごと鳴る。でも、最後の1音だけは、だれも覚えていない。
# この曲だけのもの:
#   ① 主題（テーマ）が、最後に出てくる。ふつうのジャズは、テーマ → アドリブ → テーマ。この曲は、かけら → アドリブ → テーマ（1回だけ）
#   ② 4人が、テーマの、ちがう所を持っている（ピアノ＝A の1小節め・ギター＝4小節め・ベース＝B の8小節・ドラム＝終わりの2小節のリズム）
#   ③ ピアノのアドリブは、A のたびに同じ3つの音から始めて、つづきを毎回まちがえる
#   ④ ギターが入ると、曲がまるごと1音高くなる（思いちがいの調）。言い合いでは、2つの調が、だんだん短く入れかわって、最後は同時に鳴る
#   ⑤ 最後の1音の前で、全員が止まる。2小節だまって、ベースが、低いラ♭を1つ弾く
# 使わないもの: シンセ・電子音・管楽器・弦楽器・効果音（人間の決まり: ジャズは、本物の録音の楽器だけ・ベースはウッドベース・ドラムは Naked Drums）
# 使い方: python3 u17_62_uroboe.py render [パート…] | mix 出力.flac | scenes 曲.flac | loo 場面 | clash | json 出力.json
import sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); sys.path[:0] = [ROOT + "/tools/prosound", ROOT + "/tools/composer"]
from songkit import *; import songrun
TITLE = "うろ覚え（仮）"; BPM = 132; WORK = os.environ.get("WORK", "/tmp/song62")
SC = [("三つの音", 8), ("相づち", 8), ("アドリブA", 16), ("アドリブB", 16), ("ギターの記憶", 16), ("言い合い", 16), ("リズムの記憶", 8), ("低い旋律", 8), ("ならべる", 8), ("テーマA", 16), ("テーマB", 16), ("最後の一音", 12)]
KIND = {"三つの音": "intro", "相づち": "verse", "アドリブA": "solo", "アドリブB": "solo", "ギターの記憶": "solo", "言い合い": "bridge", "リズムの記憶": "solo", "低い旋律": "bridge", "ならべる": "pre", "テーマA": "chorus", "テーマB": "chorus", "最後の一音": "outro"}
AT = {}; _b = 0
for _n, _l in SC: AT[_n] = _b; _b += _l
BARS = _b; LEN = dict(SC); FIN = lambda n: (AT[n] + LEN[n]) * 4
s = Song(BPM, BARS, WORK, swing=.14, pre=1, tail=6.0, seed=62)      # 裏の8分は 64%（3連より、少しまっすぐ）
bt = lambda b: b * 4
PED = [(AT["三つの音"] * 4 + a, AT["三つの音"] * 4 + z) for a, z in ((0, 3.8), (4, 7.6), (12, 15.8), (16, 18.9), (20, 23.9), (24, 30.5))] + [(AT["最後の一音"] * 4 + a, AT["最後の一音"] * 4 + z) for a, z in ((8, 11.9), (12, 15.8), (24, 31.9), (32, 47))]
for n, p in dict(rh=66, lh=66, gt=43, rg=57, bs=33, br=5).items(): s.use(n, p)
s.O["rh"]["ped"] = PED; s.O["lh"]["ped"] = PED; s.use("dr", "naked")
A_ = ["Abmaj9", "Gm7b5 C7b9", "Fm9", "Bb13", "Dbmaj7", "Dbm6", "Cm7 F7b9", "Bbm9 Eb13"]; A2_ = A_[:6] + ["Abmaj9 Ab7", "Ab7"]; B_ = ["Dbmaj7", "Gm7b5 C7b9", "Fm9", "Bb7", "Ebm9", "Ab13", "Dm7b5 G7b9", "C7sus C7b9"]; A3_ = A_[:6] + ["Bbm9 Eb13", "Ab69"]
UP = {"Ab": "Bb", "G": "A", "C": "D", "F": "G", "Bb": "C", "Db": "Eb", "Eb": "F"}
def up2(c): return " ".join((lambda m: UP[m[1]] + m[2])(re.match(r"([A-G]b?)(.*)$", x)) for x in c.split())
C_ = {"三つの音": ["Abmaj9"] * 8, "相づち": ["Abmaj9", "F7b9", "Dbmaj7", "Dbm6", "Gbmaj7#11", "B7#11", "Bbm9", "Eb13"], "アドリブA": A_ + A2_, "アドリブB": B_ + A3_[:7] + ["Ab69 F13"], "ギターの記憶": [up2(c) for c in A_] + [up2(c) for c in A_[:6]] + ["Cm9 F13", "Bb69"],
      "言い合い": ["Abmaj9", "Eb13", "Bbmaj9", "F13", "Abmaj9", "Eb13", "Bbmaj9", "F13", "Abmaj9", "Bbmaj9", "Abmaj9", "Bbmaj9", "Abmaj9 Bbmaj9", "Abmaj9 Bbmaj9", "Abmaj9 Bbmaj9", "Eb13"], "リズムの記憶": ["Eb13"] * 8, "低い旋律": B_, "ならべる": A3_[:7] + ["Ab69"], "テーマA": A_ + A2_, "テーマB": B_ + A3_[:7] + ["Ab69"], "最後の一音": ["Ab69"] * 2 + ["Bbm9 Eb13"] + ["Ab69"] * 9}
for n, c in C_.items(): assert len(c) == LEN[n], (n, len(c)); s.chords(AT[n], c)
CH = s.CH
def ch(b, k=0): q = CH[min(BARS - 1, max(0, int(b + 1e-6)))].split(); return q[min(k, len(q) - 1)]
two = lambda b: len(CH[b].split()) > 1
QUAL = {"maj9": (0, 4, 7, 11, 2), "m7b5": (0, 3, 6, 10), "7b9": (0, 4, 7, 10, 1), "m9": (0, 3, 7, 10, 2), "13": (0, 4, 7, 10, 2, 9), "maj7": (0, 4, 7, 11, 2), "m6": (0, 3, 7, 9, 2), "m7": (0, 3, 7, 10), "7": (0, 4, 7, 10), "7sus": (0, 5, 7, 10), "69": (0, 4, 7, 9, 2), "maj7#11": (0, 4, 7, 11, 6), "7#11": (0, 4, 7, 10, 6)}
RT = {"C": 36, "Db": 37, "D": 38, "Eb": 39, "E": 28, "F": 29, "Gb": 30, "G": 31, "Ab": 32, "A": 33, "Bb": 34, "B": 35}
def split_(c): m = re.match(r"([A-G]b?)(.*)$", c); return RT[m[1]], QUAL[m[2]]
def pcs(c): r, q = split_(c); return [(r + x) % 12 for x in q]
# 左手の和音（根音はベースにまかせる。3度・5度・7度・9度だけ）
LV = {"Abmaj9": "G3,Bb3,C4,Eb4", "Gm7b5": "F3,Bb3,Db4", "C7b9": "E3,Bb3,Db4", "Fm9": "Eb3,G3,C4", "Bb13": "Ab3,D4,G4", "Dbmaj7": "F3,Ab3,Eb4", "Dbm6": "E3,Bb3,Db4", "Cm7": "Eb3,G3,Bb3,D4", "F7b9": "Eb3,Gb3,A3,C4", "Bbm9": "Db3,F3,Ab3,C4", "Eb13": "Db3,F3,G3,C4", "Ab7": "Gb3,C4,Eb4", "Ebm9": "Gb3,Bb3,Db4,F4", "Ab13": "Gb3,C4,F4", "Bb7": "Ab3,D4,G4", "Dm7b5": "F3,Ab3,C4", "G7b9": "F3,Ab3,B3,E4", "C7sus": "F3,Bb3,D4", "Ab69": "F3,Bb3,C4,Eb4", "Gbmaj7#11": "F3,Bb3,C4", "B7#11": "Eb3,A3,Db4,F4", "F13": "Eb3,G3,A3,D4",
      "Bbmaj9": "A3,C4,D4,F4", "Am7b5": "G3,C4,Eb4", "D7b9": "F#3,C4,Eb4", "Gm9": "F3,Bb3,D4", "C13": "Bb3,E4,A4", "Ebmaj7": "G3,Bb3,F4", "Ebm6": "Gb3,C4,Eb4", "Dm7": "F3,A3,C4,E4", "Cm9": "Eb3,G3,Bb3,D4", "Bb69": "G3,C4,D4,F4"}
LT = {**LV, "Fm9": "Eb3,Ab3,C4", "C7b9": "E3,G3,Bb3", "Ab7": "Gb3,C4,Eb4"}      # テーマの下では、旋律と半音でぶつからない形
# フレディ・グリーンのような、4つ打ちの和音（3つの弦だけ）
RG = {"Abmaj9": "4-x-5-5-x-x", "Gm7b5": "3-x-3-3-x-x", "C7b9": "x-3-2-3-x-x", "Fm9": "1-x-1-1-x-x", "Bb13": "x-1-0-1-x-x", "Dbmaj7": "x-4-3-5-x-x", "Dbm6": "x-4-2-3-x-x", "Cm7": "x-3-1-3-x-x", "F7b9": "1-x-1-2-x-x", "Bbm9": "6-x-6-6-x-x", "Eb13": "x-6-5-6-x-x", "Ab7": "4-x-4-5-x-x", "Ebm9": "x-6-4-6-x-x", "Ab13": "4-x-4-5-x-x", "Bb7": "6-x-6-7-x-x", "Dm7b5": "x-5-3-5-x-x", "G7b9": "3-x-3-4-x-x", "C7sus": "x-3-3-3-x-x", "Ab69": "4-x-3-5-x-x"}
def comp(b, pat, v=62, st="lh", V=None, gate=.9):
    """左手の合いの手。8分の目で8こ。O 強め・o ふつう・- 弱く・_ のばす・. 休む（うしろの半分は、小節の後半の和音）"""
    pat = pat.replace(" ", ""); i = 0; R = s.R(st, b, pat); V = V or (LT if b >= AT["ならべる"] else LV)
    while i < len(pat):
        if pat[i] in "Oo-":
            j = i + 1
            while j < len(pat) and pat[j] == "_": j += 1
            c = ch(b, 1 if i >= 4 else 0); j = min(j, 4) if two(b) and i < 4 else j; q = v + {"O": 10, "o": 0, "-": -12}[pat[i]]; h = R.normal(.012, .006)
            for k, p in enumerate(V[c].split(",")): s.add(st, b * 4 + i * .5 + h + k * .004, max(.12, (j - i) * .5 * gate), n2m(p), q + R.normal(0, 2) - (2 if k in (1, 2) else 0))
            i = j
        else: i += 1
def walk(a, z, lo=29, hi=50, seed=1, v=88, last=None):
    """歩くベース: 1拍めは根音、つぎの和音へは半音か1音で近づく。同じ形を続けず、4〜8小節で山と谷を作る（たくさん書いて、いちばん歌う線を選ぶ）"""
    seg = []      # 和音ごと (はじめの拍, 拍の数, 名前)
    for b in range(a, z): c = CH[b].split(); seg += [(b * 4 + k * (4 / len(c)), int(4 / len(c)), x) for k, x in enumerate(c)]
    R = np.random.default_rng(seed * 1000 + a); best = None
    for _ in range(900):
        o = []; pv = None; cost = 0; shapes = []; dirn = 1
        for i, (t, n, c) in enumerate(seg):
            r, q = split_(c); P = [x for x in range(lo, hi + 1) if (x - r) % 12 == 0]; T = [x for x in range(lo, hi + 1) if (x - r) % 12 in q[:4]]; S = [x for x in range(lo, hi + 1) if (x - r) % 12 in q or (x - r) % 12 in (2, 9)]
            p0 = min(P, key=lambda x: abs(x - (pv or (lo + hi) // 2)) + R.random() * 6); bar = [p0]
            nr = split_(seg[i + 1][2])[0] if i + 1 < len(seg) else (last if last is not None else r)
            if n == 4: a1 = R.choice([x for x in S if 0 < abs(x - p0) <= 7] or T); a2 = R.choice([x for x in T if 0 < abs(x - a1) <= 7 and x != p0] or T); bar += [int(a1), int(a2)]
            tgt = min([x for x in range(lo - 1, hi + 2) if (x - nr) % 12 == 0], key=lambda x: abs(x - bar[-1]) + R.random() * 3); ap = [x for x in (tgt - 1, tgt + 1, tgt - 2, tgt + 2, tgt + 7, tgt - 5) if lo - 1 <= x <= hi and x != bar[-1]]; bar.append(int(ap[0] if R.random() < .5 else ap[int(R.integers(0, min(4, len(ap))))]))
            for x, y in zip(([pv] if pv else []) + bar, bar if pv else bar[1:]): d = abs(x - y); cost += (0 if d <= 4 else 1.2 if d <= 7 else 3) + (3 if d == 0 else 0)
            shapes.append(tuple(y - x for x, y in zip(bar, bar[1:]))); pv = bar[-1]; o += [(t + k, x) for k, x in enumerate(bar)]
        cost += 2.5 * sum(x == y for x, y in zip(shapes, shapes[1:])); L = [p for _, p in o]; w = [np.mean(L[i:i + 8]) for i in range(0, len(L), 8)]; cost -= .5 * np.std(w) * len(w) / 2; mv = [np.sign(y - x) for x, y in zip(L, L[1:])]; run = 0
        for x, y in zip(mv, mv[1:]): run = run + 1 if x == y else 0; cost += 1.5 * (run >= 5)
        if best is None or cost < best[0]: best = (cost, o)
    Q = s.R("walk", a, seed)
    for t, p in best[1]:
        s.add("bs", t + Q.normal(-.004, .006), .90, p, v + (3 if t % 4 in (1, 3) else 0) + Q.normal(0, 3))
        if Q.random() < .10 and t % 4 != 3: s.add("bs", t + .5 + Q.normal(0, .006), .16, p, v - 34)      # 弱い、つまずきの音
gt, gr = s.gtr("gt", 621), s.gtr("rg", 622)
def fret(p, st=None):
    """高さ → (弦, フレット)。5フレットの近くの、まん中の弦を選ぶ"""
    C = [(k, p - {6: 40, 5: 45, 4: 50, 3: 55, 2: 59, 1: 64}[k]) for k in range(1, 7)]; C = [(k, f) for k, f in C if 1 <= f <= 15 and (st is None or k == st)]; return min(C, key=lambda x: abs(x[1] - 6) + (.5 if x[0] in (1, 6) else 0))
def gl(b, txt, v=92, octv=False, lay=.02):
    """ギターの単音（octv＝1オクターブ下を重ねる、親指の弾き方）。/n＝n半音下からすべる"""
    t = 0.0; R = s.R("gt", b, txt)
    for k in txt.replace("|", " ").split():
        n, L = k.rsplit(":", 1); mk = ""; L = L.rstrip("+-") if not L.endswith(("+", "-")) else (mk := L[-1], L[:-1])[1]; d = eval(L) if "/" in L else float(L); q = n.split("/")
        if n != "r":
            p = n2m(q[0]); sl = float(q[1]) if len(q) > 1 else 0; w = v + {"+": 9, "-": -12, "": 0}[mk]; h = lay * (1 if (t % 1) < .01 else .4) + R.normal(0, .006)
            if octv: st = 1 if p >= 72 else 2; f = p - {1: 64, 2: 59}[st]; lo = st + 2; gt.note(b * 4 + t + h, d * .9, st, f, w, sl, .07 if sl else 0); gt.note(b * 4 + t + h + .006, d * .9, lo, p - 12 - {3: 55, 4: 50}[lo], w - 5, sl, .07 if sl else 0)
            else: st, f = fret(p); gt.note(b * 4 + t + h, d * .95, st, f, w, sl, .06 if sl else 0)
        t += d
    assert abs(t / 4 - round(t / 4)) < 1e-6, (b, t, txt)
def green(b, v=58):
    """4つ打ちの和音: 1・3拍は長め、2・4拍は短く少し強く"""
    for k in range(4): c = ch(b, 1 if k >= 2 else 0); c in RG and gr.strum(b * 4 + k + .004, .62 if k % 2 == 0 else .38, RG[c], "D", v + (5 if k % 2 else 0), .008)
def ride(b, v=1.0, st="dr", skip=(1, 3), feather=True, ped=True, acc=0):
    """ライド: 4分 ＋ スキップ（2拍・4拍の裏、3連の3つめ）。足のハットは2・4拍、キックは聞こえるかどうかの小ささ"""
    R = s.R("ride", b, v)
    for k in range(4):
        s.hit(st, b * 4 + k + R.normal(0, .005), "RD", (78 + (5 if k in (1, 3) else 0)) * v + R.normal(0, 3)); k in skip and s.hit(st, b * 4 + k + .5 + R.normal(.01, .006), "RD", 56 * v + R.normal(0, 3)); ped and k in (1, 3) and s.hit(st, b * 4 + k + R.normal(0, .004), "P", 70 * v); feather and s.hit(st, b * 4 + k + R.normal(0, .005), "K", 30 * v + R.normal(0, 2))
def cmp_(b, L, st="dr", v=1.0): [s.hit(st, b * 4 + t + (.012 if k == "S" else 0), k, q * v) for t, k, q in L]
def brush(b, v=1.0, two_=True):
    R = s.R("brush", b)
    for k in range(4): s.hit("br", b * 4 + k + R.normal(0, .006), "S", (52 if k % 2 == 0 else 74) * v + R.normal(0, 3)); k in (1, 3) and s.hit("br", b * 4 + k + .5, "S", 40 * v); k in (1, 3) and s.hit("br", b * 4 + k, "P", 66 * v)
    two_ and [s.hit("br", b * 4 + k, "K", 46 * v) for k in (0, 2)]
K3 = [n2m(x) for x in ("C5", "Bb4", "Eb5")]      # 覚えている3つの音
# ============ 1. 三つの音（ピアノひとり。思い出しては、まちがえる） ============
B = AT["三つの音"] * 4
def free(L, st="rh"): [s.add(st, B + t, d, n2m(p), v) for t, d, p, v in L]
free([(0, 1.1, "C5", 70), (1.05, 1.1, "Bb4", 64), (2.15, 3.4, "Eb5", 74)])                                                    # 1回め: 3つだけ
free([(5.5, .9, "C5", 66), (6.3, .9, "Bb4", 62), (7.2, 1.5, "Eb5", 72), (8.6, .55, "F5", 66), (9.15, .55, "Eb5", 62), (9.75, .5, "Db5", 58), (10.3, .9, "C5", 54)])      # 2回め: ありがちな続き。ちがう、と止まる
free([(7.2, 3.2, "G3", 52), (7.24, 3.2, "Bb3", 50), (7.28, 3.2, "Eb4", 54)], "lh")
free([(13, .9, "C5", 74), (13.85, .85, "Bb4", 68), (14.7, 2.0, "Eb5", 80), (16.6, .45, "Db5", 66), (17.05, .45, "C5", 62), (17.5, .22, "A4", 66), (17.72, 1.6, "Bb4", 60)])      # 3回め: 近い。でも、指がすべる（ラ → シ♭）
free([(13, 1.6, "Ab2", 56), (14.7, 2.4, "G3", 56), (14.74, 2.4, "C4", 54), (16.6, 2.6, "E3", 54), (16.64, 2.6, "Bb3", 50)], "lh")
free([(21.2, 1.0, "C4", 60), (22.1, 1.05, "Bb3", 56), (23.1, 3.0, "Eb4", 64)]); free([(23.1, 3.0, "Db3", 50), (23.14, 3.0, "Ab3", 48)], "lh")      # 4回め: 1オクターブ下で、ひとりごと
free([(27.3, .8, "C5", 58), (28.1, .8, "Bb4", 54), (29.0, 2.6, "Eb5", 62)])
s.add("bs", B + 30, 1.9, 32, 74)                                                                                              # ベースの人が、低いラ♭で返事をする
# ============ 2. 相づち（同じ3つの音に、和音を変えて当ててみる） ============
B = AT["相づち"]
for i in range(8):
    b = B + i; c = ch(b); r, q = split_(c); brush(b, .82 + i * .02); s.add("bs", b * 4, 1.85, r if r >= 32 else r, 84); nx = split_(ch(b + 1))[0]; s.add("bs", b * 4 + 2, 1.0 if i % 2 else 1.85, r + (7 if r + 7 <= 44 else -5), 80); i % 2 and s.add("bs", b * 4 + 3, .9, min((nx - 1, nx + 1, nx + 11), key=lambda x: abs(x - r)), 78)
    comp(b, ("O______.", "..o__.-_", "O______.", "...o____", "O______.", "..o__.o_", "O__o____", ".o__O___")[i], 58)
for i, t in enumerate(("C5:1 Bb4:1 Eb5:1.5 r:.5 | r:4", "C5:1 Bb4:1 Eb5:1 r:.5 F5:.5- | Eb5:1.5 Db5:.5- Bb4:1 r:1", "C5:1+ Bb4:1 Eb5:2 | r:2.5 C5:.5- A4:.5 F4:.5-", "r:.5 C5:.5 C5:1 Bb4:.5 Eb5:1.5 | r:.5 F5:.5 Eb5:.5 C5:.5 G4:.5 Bb4:.5 C5:.5 Db5:.5")): s.mel("rh", B + i * 2, t, v=74 + i * 3, hum=.008, metric=False)
s.hit("br", (B + 7) * 4 + 3, "S", 84); s.hit("br", (B + 7) * 4 + 3.5, "S", 70)
# ============ 3. アドリブ（ピアノ。A のたびに、同じ3つの音から） ============
SOLO_A = ["C5:1 Bb4:1 Eb5:2~", "r:1 F5:.5 Db5:.5 Bb4:.5- G4:.5 E4:.5- Db5:.5", "C5:.5+ Ab4:.5- F4:.5 G4:.5- Ab4:1.5 r:.5", "r:1 C5:.5 D5:.5 F5:1+ D5:.5 C5:.5-", "Eb5:.5 F5:.5 Ab5:1+ r:.5 F5:.5 Eb5:.5- C5:.5", "Bb4:1/3 Ab4:1/3- E4:1/3 Ab4:1 r:2", "r:.5 G4:.5 Bb4:.5- D5:.5 Eb5:.5+ C5:.5- A4:.5 Gb4:.5-", "F4:1.5 Ab4:.5- C5:1 r:1",
          "C5:1 Bb4:1 Eb5:1.5 Eb5:.5+", "Db5:.5- Eb5:.5 Db5:.5- Bb4:.5 C5:1 r:1", "r:.5 C5:.5 Eb5:.5- G5:.5+ F5:.5 Eb5:.5- C5:.5 Ab4:.5-", "Bb4:.5 D5:.5+ C5:.5 Ab4:.5- G4:1 r:1", "r:1 Ab4:1/3- C5:1/3 Eb5:1/3 F5:1+ Eb5:1", "E5:.5+ Db5:.5- Bb4:.5 Ab4:.5- G4:.5 E4:.5- r:1", "Eb4:.5 G4:.5- C5:.5 Eb5:.5 D5:1+ C5:1", "Bb4:1 Gb4:2~ r:1"]
SOLO_B = ["r:.5 Ab5:.5+ F5:.5 C5:.5- Eb5:1.5 r:.5", "Db5:.5 F5:.5- E5:.5 G5:.5 Bb5:1+ r:1", "Ab5:1 G5:.5 Eb5:.5- C5:1 r:1", "r:1 D5,Ab5:1+ r:.5 D5,G5:.5 r:1", "Gb5:.5+ F5:.5- Db5:.5 Bb4:.5- F5:1 Eb5:1", "C5:.5 Db5:.5- D5:.5 Eb5:.5- F5:1+ r:1", "r:.5 F5:.5 Ab5:.5+ F5:.5- Eb5:.5 B4:.5- Ab4:.5 F4:.5-", "E4:1 G4:.5 Bb4:.5- Db5:1+ r:1",
          "Eb4,G4,Bb4,C5:1+ D4,F4,Ab4,Bb4:1 G4,Bb4,C5,Eb5:2~", "r:.5 Db5:.5 Db5:.5 C5:.5- Bb4:1 r:1", "Ab4:.5- C5:.5 F5:.5 G5:.5- Ab5:1+ r:1", "F5:.5+ D5:.5- C5:.5 Ab4:.5- G4:.5 Bb4:.5- D5:1", "r:.5 F5:.5 Eb5:.5- Db5:.5 C5:.5- Ab4:.5 F4:1", "E4:.5- Ab4:.5 Bb4:.5- Db5:.5 E5:2+", "Eb5:.5 Db5:.5- C5:.5 Ab4:.5- G4:.5 Bb4:.5- C5:.5 Db5:.5-", "C5:1.5 r:2.5"]
CA = ("..o__.-_", "O__o____", ".o__.o_.", "...o__-.", "O__o____", "..o_..o_", ".O_..o_.", "O__..-_.", "...o____", "O_..o_..", ".o__o___", "..o_...o", "O__o__..", "...o_.o_", ".o___.o_", "O_..o___")
CM = {1: ((2.5, "S", 46),), 3: ((1.5, "S", 52), (3, "K", 58)), 4: ((3.5, "S", 40),), 6: ((.5, "K", 54), (2, "S", 58)), 7: ((2.5, "S", 62), (3, "S", 48), (3.5, "S", 70)), 10: ((1.5, "S", 50), (2.5, "K", 56)), 12: ((3.5, "S", 44),), 13: ((2, "S", 60), (2.5, "K", 52)), 15: ((1, "S", 66), (1.5, "S", 46), (2.5, "S", 74), (3, "T2", 70), (3.5, "T3", 76))}
for n, L in (("アドリブA", SOLO_A), ("アドリブB", SOLO_B)):
    B = AT[n]
    for i in range(16):
        b = B + i; s.mel("rh", b, L[i], v=84 + (i // 4) * 1.5 + (4 if n == "アドリブB" else 0), hum=.008, metric=False, gate=.97); comp(b, CA[(i + (5 if n == "アドリブB" else 0)) % 16], 60); ride(b, .92 + (.05 if n == "アドリブB" else 0)); cmp_(b, CM.get(i, ()), v=1.0 if n == "アドリブA" else 1.08)
        (n == "アドリブB" or i >= 8) and green(b, 56 if n == "アドリブA" else 60)
    s.hit("dr", B * 4, "C2" if n == "アドリブB" else "RB", 66 if n == "アドリブB" else 84)
walk(AT["アドリブA"], AT["アドリブA"] + 16, seed=3, last=37); walk(AT["アドリブB"], AT["アドリブB"] + 16, seed=5, last=34, v=91)
# ============ 4. ギターの記憶（まるごと1音高い調。後半は、親指のオクターブ） ============
B = AT["ギターの記憶"]
GS = ["D5:1+ C5:1 F5/1:2", "r:1 Eb5:.5 C5:.5- D5:.5 F#4:.5- A4:1", "D5:.5+ C5:.5- Bb4:1.5 G4:.5- r:1", "r:.5 E4:.5- G4:.5 Bb4:.5- A4:1 G4:1", "r:1 G5/2:.5+ F5:.5- D5:1 Bb4:1", "C5:1.5 Bb4:.5- Gb4:1 r:1", "F4:.5 A4:.5- C5:.5 F5:.5+ D5:.5 B4:.5- Ab4:.5 F4:.5-", "Eb4:1 G4:.5- Bb4:.5 D5:1+ r:1"]
GO = ["D5:1+ C5:1 F5:1+ r:1", "r:.5 Eb5:.5 Eb5:1+ D5:.5 C5:.5- A4:1", "Bb4:1.5 D5:.5 G4:1 r:1", "r:1 C5:.5 D5:.5- E5:1 G5/2:1+", "F5:1 D5:.5 Bb4:.5- r:.5 G5:.5+ F5:1", "Gb5/1:1.5+ Eb5:.5- C5:1 r:1", "D5:.5 C5:.5- r:.5 A4:.5 G4:1 A4:1", "Bb4:1+ r:.5 D5:.5 C5:.5 F5:1.5+"]
for i in range(16):
    b = B + i; gl(b, (GS + GO)[i], v=94 + i * .5, octv=i >= 8); comp(b, ("...o____", "O_......", "..o__...", "O___..o_", "...o__..", ".o__o___", "O_......", "..o_.o__", "O__o____", "...o_...", ".o__..o_", "O__.....", "...o__o_", "O__o____", "..o_o___", "O___....")[i], 58); ride(b, .98); cmp_(b, CM.get((i + 3) % 16, ()), v=.95)
s.hit("dr", B * 4, "C2", 62); s.hit("dr", (B + 8) * 4, "RB", 88); walk(B, B + 16, seed=9, v=92, last=32)
# ============ 5. 言い合い（ラ♭の調と シ♭の調。だんだん短く） ============
B = AT["言い合い"]
def pn(b, t, v=92, up=0, blk=True): 
    for k, (p, d) in enumerate(zip(K3, (1, 1, 1.6))): [s.add("rh", b * 4 + t + k, d * .92, p + o + up, v + (6 if k == 2 else 0) - (0 if o == 0 else 8)) for o in ((0, -12) if blk else (0,))]
def gn(b, t, v=98): 
    for k, (p, d) in enumerate(zip(K3, (1, 1, 1.6))): st, f = fret(p + 2); gt.note(b * 4 + t + k + .015, d * .92, st, f, v + (6 if k == 2 else 0), 1 if k == 2 else 0, .05 if k == 2 else 0); lo = st + 2; gt.note(b * 4 + t + k + .02, d * .92, lo, p + 2 - 12 - {3: 55, 4: 50}[lo], v - 6)
pn(B, 0); s.mel("rh", B + 1, "r:.5 F5:.5 Eb5:.5 C5:.5- G4:1 r:1", v=84, metric=False); gn(B + 2, 0); gl(B + 3, "r:.5 G5:.5 F5:.5 D5:.5- A4:1 r:1", 92)
pn(B + 4, 0, 98); s.mel("rh", B + 5, "Eb5:.5+ Eb5:.5+ r:.5 Eb5:.5+ r:2", v=92, metric=False); gn(B + 6, 0, 102); gl(B + 7, "F5:.5+ F5:.5+ r:.5 F5:.5+ r:2", 98)
pn(B + 8, 0, 102); gn(B + 9, 0, 104); pn(B + 10, 0, 104); gn(B + 11, 0, 106)
for i in range(3):      # 半小節ずつ → 同時に
    b = B + 12 + i; p3 = [(k * .5, p, .45 if k < 2 else .9) for k, p in enumerate(K3)]
    for t, p, d in p3: [s.add("rh", b * 4 + t, d, p + o, 100 + i * 3 - (8 if o else 0)) for o in (0, -12)]; st, f = fret(p + 2); gt.note(b * 4 + 2 + t + .01, d, st, f, 104 + i * 3)
    if i == 2: [s.add("rh", b * 4 + 2 + t, d, p + 12, 104) for t, p, d in p3]; [gt.note(b * 4 + t + .01, d, *fret(p + 2), 104) for t, p, d in p3]
q = (B + 15) * 4; s.comp("rh", B + 15, "G4,Bb4,C5,Eb5", "O_", v=108, n=8); gt.strum(q, .45, "x-x-7-7-6-8", "D", 112, .01); s.add("bs", q, .5, 39, 108); [s.hit("dr", q, k, v) for k, v in (("K", 96), ("S", 100), ("C2", 92))]
for i in range(15):
    b = B + i; ride(b, .98 + i * .008, feather=i < 12); i < 12 and comp(b, ("O__o____", "..o__...", "O__o____", "..o__...")[i % 4], 60); cmp_(b, ((3, "S", 60),) if i % 2 == 0 else ((1.5, "S", 56), (2.5, "K", 60), (3.5, "S", 66)), v=1 + i * .012)
walk(B, B + 12, seed=11, v=94, last=32)
for i in range(12, 15): [s.add("bs", (B + i) * 4 + k, .9, p, 98 + i) for k, p in enumerate(((32, 34, 32, 34), (44, 46, 44, 46), (32, 46, 44, 34))[i - 12])]
s.dr("dr", B + 14, S="..o...o...o.o.oo", v=.8)
# ============ 6. リズムの記憶（ドラム。テーマの終わりの2小節のリズムを、4回） ============
B = AT["リズムの記憶"]; RY = [.5, 1, 1.5, 2, 3, 3.5]      # ・タタタ ターン タタ｜（最後の1つは、ない）
KIT = [("S", "S", "S", "S", "S", "S"), ("T1", "S", "T1", "T2", "S", "T2"), ("S", "T1", "T2", "S", "T1", "T3"), ("S", "T1", "S", "T2", "S", "T3")]
for i in range(4):
    b = B + i * 2; [s.hit("dr", b * 4 + t, KIT[i][k], (88, 80, 92, 108, 84, 98)[k] + i * 3) for k, t in enumerate(RY)]; s.hit("dr", b * 4 + 2, "K", 72); s.hit("dr", b * 4 + 3.5, "K", 64); [s.hit("dr", b * 4 + t, "RD", v) for t, v in ((0, 70), (1, 56), (2, 74), (4, 62), (5, 54))]
    for t in range(8): t % 2 and s.hit("dr", b * 4 + t, "P", 78)
    [s.hit("dr", b * 4 + 4 + t, k, v) for t, k, v in (((2, "RD", 60), (3, "RD", 66), (3.5, "S", 38)), ((1.5, "S", 40), (2, "S", 48), (2 + 1 / 3, "S", 44), (2 + 2 / 3, "S", 52), (3, "T3", 78), (3.5, "K", 62)), ((1, "K", 58), (1.5, "T3", 74), (2, "S", 46), (2.5, "T2", 76), (3, "S", 58), (3.5, "T1", 80)), ((2, "S", 34), (2.5, "S", 40), (3, "S", 48), (3.5, "S", 58)))[i]]
    s.add("bs", b * 4, .5, 39, 64); i % 2 == 0 and s.add("bs", b * 4 + 7, .8, 38, 70)
# ============ 7. 低い旋律（ベースの人だけが覚えている、まん中の8小節） ============
B = AT["低い旋律"]
BM = ["F3:1.5 Eb3:.5 Db3:1 Ab2:1", "Bb2:2 r:.5 Db3:.5 C3:1", "Ab2:3 r:1", "r:1 D3:1 F3:1 Ab3:1", "Gb3:1.5 F3:.5 Eb3:1 Db3:1", "C3:2 r:.5 Eb3:.5 Db3:1", "D3:1 F3:1 Ab3:1 B3:1", "C4:2.5 r:1.5"]
def bmel(B, v=104, tr=0): [s.mel("bs", B + i, t, v=v + i * .8, tr=tr, hum=.008, metric=False, gate=.97) for i, t in enumerate(BM)]
bmel(B, 104)
for i in range(8): b = B + i; brush(b, .74 + i * .02); comp(b, ("O______.", "O___O__.", "O______.", "O______.", "O______.", "O______.", "O___O__.", "O___O_..")[i], 50 + i); i >= 4 and gr.strum(b * 4, 3.4, RG[ch(b)], "D", 50, .02)
# ============ 8. ならべる（順番に。あいだは、だまる） ============
B = AT["ならべる"]; pn(B, 0, 88, blk=False); comp(B, "O_______", 60)
s.mel("bs", B + 1, "G2:1.95 C3:1.95 r:.1".replace("1.95", "2").replace(" r:.1", ""), v=100, metric=False); s.mel("bs", B + 2, "F2:3 r:1", v=100, metric=False); s.mel("rh", B + 1, "r:.5 Db5:.5 C5:1 G4:1 Bb4:1", v=80, metric=False); s.mel("rh", B + 2, "Ab4:3 r:1", v=78, metric=False); comp(B + 1, "O___O___", 54); comp(B + 2, "O_____..", 54)
gn(B + 3, 0, 98); comp(B + 3, "O_______", 60); s.add("bs", (B + 3) * 4, 3.6, 34, 96)
for i, t in ((4, "r:.5 Eb5:.5 Db5:1 Ab4:1 C5:1"), (5, "Bb4:2.5 Ab4:.5 E4:1")): s.mel("rh", B + i, t, v=84, metric=False); gl(B + i, t, 86); comp(B + i, "O_______", 60); s.add("bs", (B + i) * 4, 3.7, 37, 98)
[s.hit("dr", (B + 6) * 4 + t, k, v) for t, k, v in zip(RY, ("S", "S", "T1", "T2", "S", "T4"), (92, 84, 96, 112, 88, 104))]; s.hit("dr", (B + 6) * 4 + 2, "K", 96); [s.hit("dr", (B + i) * 4, "RB", 74) for i in (0, 3, 4, 5)]; [s.hit("dr", (B + i) * 4, "K", 70) for i in (0, 3, 4, 5)]
[s.hit("dr", (B + 7) * 4 + t, k, v) for t, k, v in ((2, "S", 66), (2.5, "S", 56), (3, "S", 82), (3 + 1 / 3, "T2", 78), (3 + 2 / 3, "T4", 92))]      # 顔を見合わせて、カウント
# ============ 9. テーマ（はじめて、まるごと） ============
TH_A = ["C5:1 Bb4:1 Eb5:2~", "r:.5 Db5:.5 C5:1 G4:1 Bb4:1", "Ab4:3~ r:.5 C5:.5", "D5:1 C5:1 F5:2~", "r:.5 Eb5:.5 Db5:1 Ab4:1 C5:1", "Bb4:2.5 Ab4:.5 E4:1", "Eb4:.5 G4:.5 Bb4:1 A4:.5 Gb4:.5 Eb4:1", "F4:1 Ab4:.5 C5:.5 Bb4:2~"]
TH_A2 = TH_A[:6] + ["C5:1 Bb4:1 Gb4:2~", "r:4"]; TH_A3 = TH_A[:6] + ["r:.5 C5:.5 Eb5:.5 C5:.5 Bb4:1 Ab4:.5 G4:.5", "r:4"]
def octs(b, t, v): s.mel("rh", b, t, v=v, hum=.006, metric=False, gate=.97); s.mel("rh", b, t, v=v - 9, tr=-12, hum=.006, metric=False, gate=.97)
B = AT["テーマA"]
for i in range(16):
    b = B + i; t = (TH_A + TH_A2)[i]
    if i < 8: gl(b, t.replace("~", ""), 100, octv=True); comp(b, CA[i], 64)
    elif i < 15: octs(b, t, 96); comp(b, CA[i % 16], 60); gl(b, {8: "r:4", 9: "r:4", 10: "r:1 Eb5:.5 C5:.5- Ab4:1 r:1", 11: "D5:1 C5:1 F5:2", 12: "r:4", 13: "r:1 E5:.5 Db5:.5- Bb4:1 r:1", 14: "r:4"}[i], 88)
    if i == 15: s.mel("rh", b, "r:1 Bb4,Eb5:.5+ r:.5 Bb4,Eb5:.5+ C5,F5:.5 r:1", v=88, metric=False); comp(b, "..O_O_..", 66)
    ride(b, 1.03); green(b, 62); cmp_(b, {3: ((2, "K", 78), (2, "C2", 70)), 7: ((2, "S", 74), (2.5, "K", 70), (3, "S", 60), (3.5, "T2", 80)), 11: ((2, "K", 80), (2, "C1", 72)), 14: ((2, "K", 74), (2, "S", 60)), 15: ((1, "S", 82), (1, "K", 76), (2, "S", 84), (2.5, "K", 80), (3, "T2", 84), (3.5, "T3", 90))}.get(i, CM.get(i, ())))
s.hit("dr", B * 4, "C1", 84); walk(B, B + 16, seed=17, v=96, last=37)
B = AT["テーマB"]; bmel(B, 108)
for i in range(8): b = B + i; comp(b, ("O___..o_", "O___O___", "..o___o_", "O____...", "O___..o_", "O__o____", "O___O___", "O_O_O_..")[i], 66); s.mel("rh", b, ("r:2 Ab5:.5 F5:.5- Eb5:1", "r:4", "r:1 G5:.5- Eb5:.5 C5:1 r:1", "r:4", "r:2 Bb5:.5 Gb5:.5- F5:1", "r:4", "r:4", "r:4")[i], v=76, metric=False); ride(b, .94 + i * .012, feather=False); green(b, 58); [s.hit("dr", b * 4 + t, k, v) for t, k, v in ((0, "T3", 46 + i * 3), (2, "T4", 44 + i * 3))]
s.dr("dr", B + 7, S="....o..oo.o.....", T2=".............o..", T4="...............o", v=.8)
for i in range(8):
    b = B + 8 + i; t = TH_A3[i]
    if i < 6: octs(b, t, 102); gl(b, t.replace("~", "") if i != 3 else "D5:1+ C5:1 F5/1:2+", 102, octv=True); comp(b, ("O__o____", "O___O___", "..o__.o_", "O__O____", "O__o____", "..O_..o_")[i], 68); ride(b, 1.08); green(b, 66); cmp_(b, {0: ((2, "K", 82),), 1: ((1, "S", 70), (3, "S", 74)), 3: ((2, "K", 88), (2, "C1", 80)), 5: ((2.5, "S", 78), (3, "S", 66), (3.5, "T2", 84))}.get(i, CM.get(i, ())))
s.hit("dr", (B + 8) * 4, "C1", 92); walk(B + 8, B + 14, seed=23, v=98, last=34)
b = B + 14; t = TH_A3[6]; octs(b, t, 108); gl(b, t, 106, octv=True); [s.add("bs", b * 4 + x, .45 if x in (.5, 1, 1.5, 3, 3.5) else .9, p, 104) for x, p in ((.5, 34), (1, 37), (1.5, 41), (2, 39), (3, 43), (3.5, 38))]; [s.hit("dr", b * 4 + t_, k, v) for t_, k, v in zip(RY, ("S", "S", "T1", "T2", "S", "T4"), (104, 96, 108, 122, 100, 116))]; [s.hit("dr", b * 4 + x, "K", v) for x, v in ((2, 104), (3.5, 98))]; comp(b, ".O_.O__O", 74)
# （B+15 小節め: 最後の1音は、だれも弾かない）
# ============ 10. 最後の一音 ============
B = AT["最後の一音"]
s.mel("rh", B + 2, "r:.5 C5:.5 Eb5:.5 C5:.5 Bb4:1 Ab4:.5 G4:.5", v=60, metric=False, hum=.012, gate=1.0); comp(B + 2, "O___O___", 44)      # もう1回だけ、小さく。やっぱり、最後が出てこない
s.add("bs", (B + 5) * 4 + 2, 6.5, 32, 100)                                                                                        # ベースの人が、低いラ♭を1つ
q = (B + 6) * 4; s.mel("lh", B + 6, "Ab2,Eb3:7.6~ r:.4", v=58, metric=False, roll=.05); s.mel("rh", B + 6, "C4,F4,Bb4,Eb5:7.6~ r:.4", v=62, metric=False, roll=.07); gt.strum(q + .3, 7.2, "x-x-6-5-6-6", "D", 70, .06); [s.hit("br", q + t, "RD", v) for t, v in ((.1, 50), (2, 44), (3, 48), (4, 42))]
free_ = lambda L: [s.add("rh", (B + 8) * 4 + t, d, n2m(p), v) for t, d, p, v in L]
free_([(.4, 1.1, "C6", 56), (1.5, 1.1, "Bb5", 50), (2.7, 7.0, "Eb6", 58)]); s.add("bs", (B + 8) * 4 + 2.7, 7.0, 44, 60)
# ============ 混ぜる ============
END = 271.0; LOUD = {"三つの音": -20.5, "相づち": -18, "アドリブA": -16, "アドリブB": -15.2, "ギターの記憶": -15.2, "言い合い": -14.8, "リズムの記憶": -15.6, "低い旋律": -18, "ならべる": -17, "テーマA": -14.2, "テーマB": -13.8, "最後の一音": -21}
KTGT = [-7, 0, -1, -4, -6.5, -10, -13.5, -18, -24]; KICKS = (); BASSES = ("bs",); LEADS = {"*": ["rh"]}; SKIP = ("rg",); FADE = 3.0; RAMP = .06; LUFS = -15.5; TOP = -1.0; DESC = "仮（ジャズ・カルテット。思い出せない曲を、弾きながら思い出していく。テーマは、最後に1回だけ）"
def cfg(vocal=False):
    d = lambda **k: k; H = lambda f: ("hpf", f)
    return {
        "rh": d(lv=-18, eq=[H(80), ("pk", 420, -1.5, .9)], comp=(4, 2, 8, 140), w=.9, pan=-.12, rm=-22, pl=-24, hl=-24, au={"三つの音": 1, "最後の一音": 1}), "lh": d(lv=-22.5, eq=[H(90), ("pk", 380, -2, .9)], comp=(4, 2, 8, 140), w=.9, pan=-.18, rm=-22, pl=-25, hl=-25),
        "gt": d(lv=-18.5, eq=[H(95), ("pk", 260, -1.5, 1), ("pk", 1800, 1, .9)], pan=.32, rm=-20, pl=-23, hl=-25), "rg": d(lv=-28, eq=[H(140)], pan=.42, rm=-18, pl=-26),
        "bs": d(lv=-18, eq=[H(38), ("pk", 160, -1.5, .9), ("pk", 850, 1.5, .8), ("pk", 4200, 1.5, .8)], comp=(4, 2, 12, 140), pan=.05, rm=-22, hl=-30, au={"低い旋律": 1.5, "テーマB": .5}),
        "dr": d(lv=-21, eq=[("hs", 9000, -1)], peak=17, rm=-19, pl=-27, hl=-26, au={"リズムの記憶": 3, "ならべる": 1}), "br": d(lv=-25, rm=-18, pl=-26, hl=-26), "_verbduck": dict(pl=.5, hl=.5, rm=0)}
songrun.main(globals())
