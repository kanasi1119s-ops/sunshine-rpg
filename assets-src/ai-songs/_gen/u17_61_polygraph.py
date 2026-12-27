#!/usr/bin/env python3
# U17-61「ポリグラフ」（仮）— 重音テト（クリア）のファンク。4分の4・112（16分がはねる）・ホ短調。142小節・約5分。
# 2026-12-28 人間「とりあえず、明日の深夜2時まてひたすら曲作って。」の1曲め（題材・ジャンル・歌詞は、こちらで決めた）
# 物語: 検査官の「わたし」が、いすの「きみ」に質問を読む。答えは、ぜんぶ「いいえ」。本当のことを聞かれた時だけ、線がはねる（絵・雨の橋の上・ふたり）。
#   最後の質問は「その人は いま この部屋に いますか」。部屋には、ふたりしかいない。きみは、わたしをかばっている。検査が終わって、わたしが聞かれる番。わたしの「いいえ」は、平らな声。うしろで、きみの線が、いちばん大きくはねる。
#   本物の検査では、本当のことを聞かれると、息が止まり、心臓は（速くではなく）おそくなる（日本心理学会『心理学ワールド』107号 大杉）。だから、その所だけ、息のパッドが止まり、太鼓が半分の速さになる。 曲名の言葉も「うそ発見」という言葉も、歌わない。
# この曲だけのもの:
#   ① 「いいえ」は、低いシから、1オクターブ上のシへ（い・い・え。はじめは「シ・シ・上のシ」で書いたが、「イエー」に聞こえたので、話す時の高低に合わせた）。曲の中で40回、高さは一度も変わらない。変わるのは、下の和音だけ（シは、どの和音にも入っている）
#   ② サビの低音が、検査の線。サビ1は半音〜3度、サビ2は大きく、サビ3はいちばん遠い音（シ♭）へ一気に跳んで、半音ずつ下りて帰る（＝人の反応の線の形: 急に上がって、ゆっくりもどる）
#   ③ 聞いている人が、どの質問で線がはねたかを、耳で当てられる
#   ④ 最後のサビの終わりで「いいえ」が、同じ高さの「いいよ」に変わる。そこだけ、ホ長調
#   ⑤ わたしの「いいえ」だけは、跳ばない（シ・レ・レ）
# 使わないもの: クラップ・上がっていく効果音・金管・歌をなぞるリード・「ピ、ピ」と切れるギターの単音・ギターの chorus とビブラート
# 使い方: python3 u17_61_polygraph.py sing [voc・ans・boss・voc2・ans2・ans3] | render [パート…] | mix 出力.flac [bgm] | scenes 曲.flac | loo 場面 | clash | json 出力.json
import sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); sys.path[:0] = [ROOT + "/tools/prosound", ROOT + "/tools/composer"]
from songkit import *; import songrun, songvoc
TITLE = "ポリグラフ（仮）"; BPM = 112; WORK = os.environ.get("WORK", "/tmp/song61")
SC = [("幕開け", 2), ("説明", 8), ("リフ", 4), ("なにを", 12), ("否1", 16), ("どこで", 10), ("否2", 16), ("針", 8), ("だれと", 8), ("この部屋", 8), ("振り切れる", 4), ("椅子", 12), ("否3", 20), ("報告", 10)]
KIND = {"幕開け": "intro", "説明": "verse", "リフ": "solo", "なにを": "verse", "否1": "chorus", "どこで": "verse", "否2": "chorus", "針": "solo", "だれと": "pre", "この部屋": "bridge", "振り切れる": "solo", "椅子": "bridge", "否3": "chorus", "報告": "outro"}
AT = {}; _b = 0
for _n, _l in SC: AT[_n] = _b; _b += _l
BARS = _b; LEN = dict(SC); FIN = lambda n: (AT[n] + LEN[n]) * 4
s = Song(BPM, BARS, WORK, swing=0, pre=1, tail=5.0, seed=61); SW = .075      # 16分の裏を、少しおくらせる（57.5%）
def _sec(x): i = np.floor(x * 2 + 1e-9) / 2; f = (x - i) * 2; w = f * (.5 + SW) / .5 if f < .5 else .5 + SW + (f - .5) * (.5 - SW) / .5; return s.t0 + (i + w / 2) * s.b
s.sec = _sec
for n, p in dict(dr=8, pc=11, br=15, bs=24, bc=22, gl=44, gr=42, gd=60, wu=71, wd=72, org=75, nd=91, sq=97, st=115, air=84, wk=100, gp=81, cp=70, hrt=121, clk=123, mel=88).items(): s.use(n, p)
s.use("chk", "chalk")
CA1 = ["Em9", "Em9 A13", "Fmaj7#11", "Em7 G6", "C#m7b5", "Cmaj7", "Am9", "B7#9"]; CB = ["Cmaj9", "D9", "Em9", "G6", "Cmaj9", "F#m7b5 B7sus4", "Em9", "Em9"]
CA2 = ["Em9", "Em9 D9", "G13", "G13", "C#m7b5", "Cmaj7", "Ab7#9", "G13"]; CA3 = ["Em9", "Em9 A13", "Bb7b9", "Am9", "Ab7#9", "G13", "F#m7b5", "Fmaj7#11"]
RF = ["E7#9", "B7#9", "E7#9", "B7#9"]
for n, c in {"幕開け": RF[:2], "説明": ["Em9"] * 8, "リフ": RF, "なにを": ["Em9", "Em9", "Em9 A13", "Em9 A13", "Em9", "Fmaj7#11", "Fmaj7#11", "Em9 A13", "Em9 A13", "Em9 A13", "Am9", "B7sus4 B7#9"], "否1": CA1 + CB,
             "どこで": ["Em9 A13"] * 4 + ["Em9", "C#m7b5", "C#m7b5", "Em9 A13", "Am9", "B7sus4 B7#9"], "否2": CA2 + CB, "針": ["Em9", "Em9", "Fmaj7#11", "Fmaj7#11", "C#m7b5", "Cmaj7", "Ab7#9", "B7#9"], "だれと": ["Em9", "Fmaj7#11", "G6", "Ab7#9", "Am9", "B7sus4", "Cmaj7", "Em9"],
             "この部屋": ["Em9"] * 8, "振り切れる": ["Ab7#9", "Ab7#9", "Bb7b9", "B7#9"], "椅子": ["Cmaj9", "Bm7", "Am9", "G6", "F#m7b5", "B7sus4", "Cmaj9", "D9", "Bm7", "Em9", "Am9", "B7sus4"], "否3": CA3 + ["Em9", "D9", "Em9", "G6", "Cmaj9", "F#m7b5 B7sus4", "Em9", "Cmaj9", "D9", "Am9 B7sus4", "Emaj9", "Emaj9"], "報告": ["Em9"] * 10}.items(): assert len(c) == LEN[n], (n, len(c)); s.chords(AT[n], c)
CH = s.CH
def ch(b, k=0): q = CH[min(BARS - 1, max(0, int(b + 1e-6)))].split(); return q[min(k, len(q) - 1)]
two = lambda b: len(CH[b].split()) > 1
SH = {"Em9": "x-7-5-7-7-x", "A13": "5-x-5-6-7-x", "Fmaj7#11": "1-x-2-2-0-x", "G6": "3-x-2-4-3-x", "G13": "3-x-3-4-5-x", "C#m7b5": "x-4-5-4-5-x", "Cmaj7": "x-3-5-4-5-x", "Cmaj9": "x-3-2-4-3-x", "Am9": "x-12-10-12-12-x", "B7#9": "x-2-1-2-3-x", "B7sus4": "x-2-4-2-5-x", "Ab7#9": "x-11-10-11-12-x", "D9": "x-5-4-5-5-x", "Bb7b9": "x-1-0-1-0-x", "F#m7b5": "2-x-2-2-1-x", "Em7": "x-7-9-7-8-x", "E7#9": "x-7-6-7-8-x", "Bm7": "x-2-4-2-3-x", "Emaj9": "x-7-6-8-7-x"}
KV = {"Em9": "G3,B3,D4,F#4", "A13": "G3,C#4,F#4", "Fmaj7#11": "A3,E4,B4", "G6": "G3,B3,E4", "G13": "F3,B3,E4", "C#m7b5": "G3,B3,E4", "Cmaj7": "G3,B3,E4", "Cmaj9": "G3,B3,D4", "Am9": "G3,C4,E4", "B7#9": "A3,D#4,A4", "B7sus4": "A3,E4,F#4", "Ab7#9": "F#3,C4,F#4", "D9": "F#3,C4,E4", "Bb7b9": "G#3,D4,B4", "F#m7b5": "A3,C4,E4", "Em7": "G3,B3,D4", "E7#9": "G#3,D4,G4", "Bm7": "F#3,A3,D4", "Emaj9": "G#3,B3,D#4,F#4"}
ROOT_ = {"C": 36, "D": 38, "E": 28, "F": 29, "G": 31, "A": 33, "B": 35}
def rt(c): m = re.match(r"([A-G])([#b]?)", c); return ROOT_[m[1]] + {"#": 1, "b": -1, "": 0}[m[2]]
QUAL = {"m9": (0, 3, 7, 10, 2), "13": (0, 4, 7, 10, 9, 2), "maj7#11": (0, 4, 7, 11, 6), "6": (0, 4, 7, 9, 2), "m7b5": (0, 3, 6, 10), "maj7": (0, 4, 7, 11), "maj9": (0, 4, 7, 11, 2), "7#9": (0, 4, 7, 10, 3), "7sus4": (0, 5, 7, 10), "9": (0, 4, 7, 10, 2), "7b9": (0, 4, 7, 10, 1), "m7": (0, 3, 7, 10)}
def pcs(c): m = re.match(r"([A-G][#b]?)(.*)$", c); r = rt(m[1]); return [(r + x) % 12 for x in QUAL[m[2] or 'maj7']]
NV = {"Em9": (64, 67, 71, 74), "Em7": (64, 67, 71, 74), "A13": (69, 73, 67, 78), "Fmaj7#11": (65, 69, 71, 76), "G6": (67, 71, 74, 76), "G13": (67, 71, 77, 76), "C#m7b5": (61, 64, 67, 71), "Cmaj7": (60, 64, 67, 71), "Cmaj9": (60, 64, 67, 74), "Am9": (69, 72, 76, 71), "B7#9": (71, 75, 69, 74), "B7sus4": (71, 76, 69, 78), "Ab7#9": (68, 72, 66, 71), "D9": (62, 66, 69, 76), "Bb7b9": (62, 68, 71, 74), "F#m7b5": (66, 69, 72, 76), "E7#9": (64, 68, 74, 79), "Bm7": (71, 74, 66, 69), "Emaj9": (64, 68, 71, 78)}
def nd(b, pat, v=92, st="nd", d=.2, k=None):
    """針: 和音の音を 0〜3 で書く。^ 1オクターブ上・v 下・, で2音・. 休み・_ 長め"""
    R = s.R(st, b, pat); T = pat.split(); u = 4 / len(T)
    for i, q in enumerate(T):
        if q == ".": continue
        c = ch(b, (1 if i * u >= 2 else 0) if k is None else k); L = d * (2.2 if "_" in q else 1); P = [NV[c][int(x[0])] + 12 * x.count("^") - 12 * x.count("v") for x in q.replace("_", "").split(",")]
        for p in P: s.add(st, b * 4 + i * u + R.normal(0, .002), L, p, v + (8 if "^" in q else -8) + (4 if i % 4 == 0 else 0) + R.normal(0, 3))
def comp(st, b, pat, v=92, k=None, V=KV, tr=0, **o):
    """和音を16分の型で。1小節に2つの和音なら、前半と後半で変える"""
    if two(b) and k is None: s.comp(st, b, V[ch(b, 0)], pat[:8], v=v, tr=tr, **o); s.comp(st, b, V[ch(b, 1)], "." * 8 + pat[8:], v=v, tr=tr, **o)
    else: s.comp(st, b, V[ch(b, k or 0)], pat, v=v, tr=tr, **o)
def bl(b, pat, v=100, st="bs", gate=.9):
    """ベース。r 根音・3・5・6・7・R 1オクターブ上・g ゴースト・i 次の根音の半音下・- のばす・. 休む"""
    R = s.R(st, b, pat); pat = pat.replace(" ", ""); i = 0; nr = rt(ch(b + 1))
    while i < len(pat):
        L = 1
        while i + L < len(pat) and pat[i + L] == "-": L += 1
        c = pat[i]
        if c != ".":
            r = rt(ch(b, 1 if i >= 8 else 0)); q = set(pcs(ch(b, 1 if i >= 8 else 0))); f = lambda C: next((x for x in C if (r + x) % 12 in q), 12)
            p = {"r": r, "g": r, "R": r + 12, "3": r + f((3, 4)), "5": r + f((7, 6, 8)), "6": r + 9, "7": r + f((10, 11, 9)), "i": nr - 1 if nr - 1 >= 28 else nr + 11, "o": r + 24}[c]
            s.add(st, b * 4 + i * .25 + R.normal(0, .004) + (.012 if i % 4 else 0), L * .25 * (gate if c != "g" else .35), p, (v + (10 if i == 0 else 4 if c == "R" else 0)) if c != "g" else v - 42)
        i += L
gl, gr, gd = s.gtr("gl", 61), s.gtr("gr", 62), s.gtr("gd", 63)
def cut_(b, pat, v=92, g=gl, sp=.010, d=.30, ring=False):
    c = [ch(b, 0), ch(b, 1)]
    if c[0] == c[1]: g.pat(b, SH[c[0]], pat, v, d, sp, ring=ring)
    else: g.pat(b, SH[c[0]], pat[:8], v, d, sp, ring=ring); g.pat(b, SH[c[1]], "." * 8 + pat[8:], v, d, sp, ring=ring)
def dr(b, v=1.0, st="dr", **k): s.dr(st, b, v=v, **k)
def cut(st, a, z):
    """a〜z 拍の音を消し、a より前から続く音は a で止める"""
    if st in s.g:
        for g in s.g[st]:
            for q in g.S: g.S[q] = [[n[0], min(n[1], max(.05, a - n[0])), *n[2:]] if n[0] < a - .03 and n[0] + n[1] > a else n for n in g.S[q] if not a - .03 <= n[0] < z - .03]
    else: s.ev[st] = [e if isinstance(e[1], str) or not (e[0] < a - .03 and e[0] + e[1] > a) else (e[0], max(.05, a - e[0]), *e[2:]) for e in s.ev[st] if not a - .03 <= e[0] < z - .03]
def quiet(a, z, keep=("hrt", "clk", "chk", "nd", "sq")):
    for st in s.P: st not in keep and cut(st, a, z)
def pen(b, v=62, pat="s.t.s.t.s.t.s.t."):
    """紙の上を走るペン: s＝こする・t＝小さく当たる・l＝長い線"""
    R = s.R("pen", b)
    for i, c in enumerate(pat):
        if c != ".": s.ev["chk"].append((b * 4 + i * .25 + R.normal(0, .004), {"s": "Str", "t": "Tick", "l": "Long", "T": "Tap"}[c], float(v + (0 if c != "t" else -14) + R.normal(0, 5)), *([.11 * s.b * 2] if c == "s" else [.9 * s.b] if c == "l" else [])))
def beat_heart(b, every=2.0, v=88, p=60, n=None, off=0.0):
    for k in range(n or int(4 / every)): s.add("hrt", b * 4 + off + k * every, .5, p, v)
def flat(b, v=58, pat="0 . 0 0 . 0 . 0 0 . 0 0 . 0 . 0"): nd(b, pat, v)      # ふつうの時の線（同じ高さで、小さく）
# ============ リフ（ベース・電子音・鍵盤・ギターが、同じ形で） ============
RA = [(0, 28, 2), (3, 40, 1), (5, 38, 1), (6, 40, 2), (9, 35, 1), (10, 38, 1), (13, 31, 1), (14, 33, 1), (15, 34, 1)]; RB_ = [(0, 35, 3), (6, 40, 1), (7, 43, 2), (9, 40, 1), (10, 38, 2), (13, 35, 1), (14, 33, 1), (15, 31, 1)]; RC = RB_[:5] + [(13, 35, 1), (14, 38, 1), (15, 39, 1)]
def riff(b, L, v=108, stop=16, hits=(0, 6), st="bs", syn=True, up=24):
    for i, p, l in L:
        if i >= stop: continue
        t = b * 4 + i * .25; s.add(st, t, l * .25 * .88, p, v + (8 if i == 0 else 0)); s.add("wd", t, l * .25 * .8, p + 24, v - 22)
        if syn: s.add("nd", t, .2, p + up, v - 8); (l >= 2) and s.add("nd", t + .25, .2, p + up + 12, v - 2)
    for i in hits: c = ch(b); gl.strum(b * 4 + i * .25, .30, SH[c], "D", v, .008); s.comp("st", b, KV[c], "." * i + "O", v=v - 6, gate=1.6); s.comp("org", b, KV[c], "." * i + "O_", v=v - 22)
DR = [dict(K="o.x..x..o.x..x..", S="....O.-.-...O..-", H="x-x-x-x-x-x-x-x-"), dict(K="o.x...o..ox...o.", S="....O..-.-..O-..", H="x-x-x-x-x-x.x-x-", O="..............-."), dict(K="o.x..x..o.x..x.o", S="....O.-.-...O..-", H="x-x-x-x-x-x-x-x-"), dict(K="o.x...o.........", S="....O..-..o.o.oo", H="x-x-x-x-x-......", T3="...........o.o..")]
# ============ 1. 幕開け（いきなり全員 → 止まる） ============
B = AT["幕開け"]; riff(B, RA, 112); riff(B + 1, RB_, 112, stop=10, hits=(0, 7)); dr(B, C1="o...............", **DR[0]); dr(B + 1, K="o.x...oo........", S="....O..O........", H="x-x-x-..........")
nd(B + 1, ". . . . . . . . . . 0 0^ 2^ 0^^ 2^ 0^", 104, k=0); nd(B + 1, ". . . . . . . . . . . . . . . .", 1)
# ============ 2. 説明（紙・ペン・心臓だけの部屋） ============
B = AT["説明"]
for i in range(8):
    b = B + i; pen(b, 58 + i, ("s.t.s.t.s.t.s.t.", "s.t.s.tts.t.l...")[i % 2]); beat_heart(b, 2.0, 92); flat(b, 46 + i * 2, ("0 . 0 . 0 0 . 0 . 0 . 0 0 . 0 .", "0 . 0 0 . 0 . 0 0 . 0 . 0 0 . 1")[i % 2]); s.comp("air", b, "E3,B3,F#4", ("O_______", "........-_______")[0] + "-_______" if i < 7 else "O_______", v=60 + i * 2)      # 吸って、はいて
    if i >= 3: dr(b, v=.62 + i * .03, H="x-..x-..x-..x-.." if i < 5 else "x-x-x-x-x-x-x-x-", SS="............o..." if i in (4, 6) else "................")
    if i in (4, 6): bl(b, "..........r.R..." if i == 4 else "r-......5.7.R...", 84)
    if i in (2, 5): comp("wu", b, "..........-.o___", v=70)
quiet((B + 7) * 4 + 2, FIN("説明"), keep=("hrt",)); s.add("hrt", FIN("説明") - 2, .5, 60, 100)
# ============ 3. リフ ============
B = AT["リフ"]
for i, L in enumerate((RA, RB_, RA, RC)): riff(B + i, L, 110 + i, hits=((0, 6), (0, 7), (0, 3, 6), (0, 7, 10))[i]); dr(B + i, **{**DR[i], **({"C1": "o..............."} if i == 0 else {})}); pen(B + i, 60)
# ============ 4・6・9. 質問 ============
VK = ("o.x.....o.x.....", "o.x.......x..x..", "o.x....x..x.....", "o.x.....o.x..x..")
def ask(b, i, v=1.0, full=False):
    """質問の小節: 前の2拍は聞く。うしろの「え」（4拍目の裏）を、全員で打つ"""
    dr(b, v=.80 * v, K=VK[i % 4], SS="....o.......o..." if not full else "................", S=("..........-....." if not full else "....x..-.-..x..."), H=("x-x-x-x-x-x-x-..", "x-x-x-x.x-x-x-..")[i % 2], O="..............x."); bl(b, ("r-....g.r.7.R.r.", "r-..g...r-5.7.R.", "r-....g.7-..r.R.", "r-..R...g.7.5.r.")[i % 4], 94 * v ** .3)
    cut_(b, ("x..ux..u.x.u..D.", "..xu..x..x.u..D.", "x..u.x.u..xu..D.", "..xux..u.x....D.")[i % 4], 80); comp("wu", b, ("....-.....-...O.", "..........-...O.", "....-...-.....O.", "......-...-...O.")[i % 4], v=78); flat(b, 56, ("0 . 0 0 . 0 . 0 0 . 0 0 . 0 1 .", "0 . 0 0 . 0 . 0 0 . 0 . 0 0 2 .")[i % 2]); pen(b, 54); ch(b) == "Em9" and s.comp("air", b, "E3,B3,F#4", "O_______-_______", v=56)
def crit(b, notes, size=1.0):
    """本当のことを聞かれた所（3小節）: 息が止まる → 「いいえ」→ 線がはねて、心臓がおそくなる"""
    quiet(b * 4, (b + 3) * 4, keep=()); s.ev["hrt"] = [e for e in s.ev["hrt"] if not b * 4 - .1 <= e[0] < (b + 3) * 4 - .1]; pen(b, 50, "s.t.s.t.s......."); flat(b, 58, "0 . 0 0 . 0 . 0 0 . . . . . . ."); beat_heart(b, 4, 104); beat_heart(b + 1, 4, 112, off=.5)      # 心臓は、4拍に1回まで、おそくなる
    q = (b + 2) * 4; c = ch(b + 2); gr.strum(q, 7.0, SH[c], "D", 96, .03); s.comp("cp", b + 2, KV[c], "O_______________", v=92); s.add("bc", q, 3.8, rt(c), 104); s.add("bc", q + 3, .9, rt(c) + 12, 70); [s.hit("dr", q + t, i, v) for t, i, v in ((0, "K", 116), (.5, "K", 88), (0, "C2", 96), (2, "S", 108), (3, "K", 84), (3.5, "SS", 70))]; s.hit("pc", q + 2, "S", 100); beat_heart(b + 2, 2, 100)
    s.six("nd", b + 2, notes, v=98 * size ** .3); pen(b + 2, 78, "l.s.l.s.l.ss.t.s"); s.comp("wk", b + 2, KV[c], "O_______________", v=84)
B = AT["なにを"]
for i in (0, 1): dr(B + i, v=.78, K=VK[i], SS="....o.......o...", H="x-x-x-x-x-x-x-x-"); bl(B + i, ("r-..R...r.7.5.r.", "r-..R..7r-..5.7.")[i], 94); cut_(B + i, ("x..u..xu.x.u..x.", "..xu..x..D.u..xu")[i], 78); flat(B + i, 54); pen(B + i, 54); comp("wu", B + i, ("......-...-.....", "..........-.o___")[i], v=74); s.comp("air", B + i, "E3,B3,F#4", "O_______-_______", v=56)
for i, k in ((2, 0), (3, 1), (7, 2), (8, 3), (9, 0)): ask(B + k * 0 + i, k)
crit(B + 4, "B4 B5 E6+ B5 . E6 B5 A5 . B5 F5 . B4 . F5- B4-")
for i in (10, 11):
    b = B + i; dr(b, v=.9 + .05 * (i - 10), K=("o.x...o..ox.....", "o.x...o.o.o.....")[i - 10], S=("....O..-.-..O...", "....O..-O-O.....")[i - 10], H="x-x-x-x-x-x-x-x-" if i == 10 else "x-x-x-x-x.x....."); bl(b, ("r-..R..r5.7.R.r.", "r-..R.r-r-.R....")[i - 10], 100); cut_(b, ("D..u.xDu..xuD..u", "D..uD..uD.D.....")[i - 10], 92); comp("wu", b, ("O___..o.O___..o.", "O___..o.O_......")[i - 10], v=88); nd(b, ("0 0^ . 1 . 2 . 0^ 0 . 2 . 1^ . 2 .", "0 . 0^ 0 . 0^ 0 0^ 0 0^ 1^ 2^ . . . .")[i - 10], 84)
quiet(FIN("なにを") - 1, FIN("なにを"), keep=())
# ============ 5・7・13. サビ（「え」が、小節の頭に落ちる。奇数の小節は、うすく） ============
NE = ("0 0^ . 0 2,3 . 0 0^ . 3 . 0 2^ . 3 2", "0 . 0^ 0 . 2^ 0 . 1^,2^ . 0 3 . 0^ 2 3", "0 0^ 0 . 2^ . 3 0^ . 0 2^,3^ . 0 . 0^ 2", "0^ 0 . 2^ 0^ . 1 . 3^ 2^ . 0^ . 2 0 0^")
def chorusA(B, lv=0, needle=NE, big=False):
    for i in range(8):
        b = B + i; e = i % 2 == 0; v = lv * 4
        if e:
            dr(b, v=1 + lv * .02, K=("o.x..x..o.x..x..", "o.x...o.o.x...o.")[i // 2 % 2], S=("....O.-.-...O..-", "....O..-.-..O.-.")[i // 2 % 2], H="x-x-x-x-x-x-x-x-", **({"C1": "o..............."} if i in (0, 4) else {"C2": "x..............."})); bl(b, ("r--.R..57.R.r.7.", "r--R..r.5.7.R.R.", "r--.R.g.r.R.7.5.", "r--R.R..5-7.R...")[i // 2], 106 + v, st="bc"); nd(b, needle[i // 2], 98 + v)
            cut_(b, ("D..uD.xu.uD.x.D.", "D.xu.uD..uD.xuD.", "D..uD..uxuD..uD.", "D.xuD.xu.uDu.xD.")[i // 2], 98 + v); comp("wd", b, ("O___..o..o..O_..", "O__...o.O_...o..", "O___..o..oO_..o.", "O__..o..O___..o.")[i // 2], v=84 + v); s.comp("st", b, KV[ch(b)], "O_", v=96 + v, gate=1.5)
            if big: comp("org", b, "O_______o_____o_", v=84 + v)
        else:
            dr(b, v=.94 + lv * .02, K=("o.x....x..x..x..", "o.x.....o.x...o.")[i // 2 % 2], S=("....O..-.-..O...", "....O..-..-.O..-")[i // 2 % 2], H="x-x-x-x-x-x-x-x-"); bl(b, ("r-..r.R...5.7.i.", "r-..R..7r-..5.i.", "r-.r..R.5...7.i.", "r-..r.R.7.5.R.i.")[i // 2], 100 + v, st="bc"); cut_(b, ("D.....xu..xuD...", "D..x....x.uD..x.", "D.....xu.x.uD...", "D..u..x...uDu...")[i // 2], 86 + v); comp("wd", b, "O_____..O_____..", v=74 + v); nd(b, ("0 . . . 0 . . . 0 . . . 0 . 0^ .", "0 . . 0 . . 0 . . 0 . . 0 . 0^ .")[i // 2 % 2], 66 + v)
            if big: comp("org", b, "O_______________" if not two(b) else "O_______O_______", v=76 + v)
        pen(b, 58)
BB = ["C2:.5 r:.25 C3:.25 B2:.5 G2:.5 E2:.5 G2:.25 A2:.25 B2:.5 C#3:.5", "D3:.5 r:.25 D2:.25 F#2:.5 A2:.5 C3:.5 A2:.25 F#2:.25 A2:.5 D#2:.5", "E2:.5 r:.25 E3:.25 D3:.5 B2:.5 G2:.5 A2:.5 B2:.25 D3:.25 E3:.5", "G2:.5 r:.25 G2:.25 B2:.5 D3:.5 E3:.5 D3:.5 B2:.5 B1:.5", "C2:.5 r:.25 C3:.25 B2:.5 C3:.5 G2:.5 E2:.5 G2:.5 F2:.5", "F#2:.75 F#2:.25 A2:.5 C3:.5 B2:.75 B1:.25 E2:.5 F#2:.5", "E2:.5 r:.5 E2:.25 r:.25 E2:.5 r:.25 E2:.25 E3:.5 D3:.25 B2:.25 G2:.25 F#2:.25"]
BB3 = ["E3:.5 r:.25 E2:.25 G2:.5 B2:.5 D3:.5 B2:.25 A2:.25 G2:.5 E2:.5"] + BB[1:]
def chorusB(B, n, lv=0, big=False, L=BB):
    """うしろの8小節: 和音をのばして、ベースが歌う"""
    for i in range(n):
        b = B + i; v = lv * 4; s.mel("bc", b, L[i], v=102 + v, gate=.9); dr(b, v=1 + lv * .02, K=("o.x...o...x..x..", "o.x..x..o.x.....")[i % 2], S=("....O..-.-..O..-", "....O.-..-..O.-.")[i % 2], RD=("x.-.x.-.x.-.x.-.", "x.-.x.--x.-.x.-.")[i % 2], **({"C1": "o..............."} if i == 0 else {}))
        comp("wd", b, "O_____o_______o_" if not two(b) else "O_______O_______", v=78 + v); comp("wk", b, "O_______________" if not two(b) else "O_______O_______", v=80 + v); cut_(b, ("D...x..uD...x.u.", "D..x...uD..x..u.")[i % 2], 88 + v, d=.9, ring=True)
        nd(b, ("0^_ . . . 2 . . 0^ . . 3 . . . 2^ .", ". . 0 0^ . . 3 . . 1^ . . 2 . . 0^", "0 . 0^ . . 2^ . . 0 . 3 . . 0^ . 2")[i % 3], 78 + v); pen(b, 56)
        if big: comp("org", b, "O_______________" if not two(b) else "O_______O_______", v=80 + v)
def quick(b, v=0):
    """「いいえ いいえ」を、全員で打つ"""
    for t in (1, 3): c = ch(b); gl.strum(b * 4 + t, .5, SH[c], "D", 108 + v, .008); s.comp("st", b, KV[c], "." * int(t * 4) + "O_", v=104 + v, gate=1.5); s.hit("dr", b * 4 + t, "K", 116); s.hit("dr", b * 4 + t, "S", 112); s.hit("dr", b * 4 + t, "C2" if t == 1 else "C1", 98)
B = AT["否1"]; chorusA(B); chorusB(B + 8, 7); quick(B + 14)
q = (B + 15) * 4; quiet(q, q + 4, keep=("nd", "chk", "hrt")); s.hit("dr", q, "K", 112); s.hit("dr", q, "C2", 84); s.add("bc", q, 1.4, 28, 106); gl.strum(q, .4, SH["Em9"], "D", 98, .01); s.comp("cp", B + 15, KV["Em9"], "O_______", v=80); cut("nd", q, q + 4); flat(B + 15, 54, "0 . . . 0 . . 0 . . 0 . 0 0 . 0"); s.dr("dr", B + 15, S="...........-.oOO", v=.9)
# ============ 6. どこで ============
B = AT["どこで"]
for i, k in ((0, 1), (1, 2), (2, 3), (3, 0), (7, 1)): ask(B + i, k, 1.06, full=True)
crit(B + 4, "E5 B5 E6+ . G5 E6 B5 . C#6 G5 . B5 E5 . G5- E5-", 1.1)
for i in (8, 9):
    b = B + i; dr(b, v=.96, K=("o.x..x..o.x..x..", "o.x...o.o.x.....")[i - 8], S=("....O..-.-..O..-", "....O.-O.O.O....")[i - 8], H="x-x-x-x-x-x-x-x-" if i == 8 else "x-x-x-x-........"); bl(b, ("r-.R..r-5.7.R.g.", "r-.R..r-r.R.....")[i - 8], 104); cut_(b, ("D..uD.xu.uDu.xDu", "D..uDu.uD.D.....")[i - 8], 96); comp("wd", b, ("O___..o.O___..o.", "O___..o.O_......")[i - 8], v=82); nd(b, ("0 0^ 1 . 1^ . 2 2^ . 3 . 3^ 2 . 1^ .", "0 0^ . 0 1 1^ . 1 2 2^ 0^ 2^ . . . .")[i - 8], 90)
quiet(FIN("どこで") - 1, FIN("どこで"), keep=())
# ============ 7. サビ2 ============
B = AT["否2"]; chorusA(B, 1, (NE[1], NE[3], NE[0], NE[2])); chorusB(B + 8, 7, 1); quick(B + 14, 2)
for i in range(16): s.dr("pc", B + i, S="....O.......O..." if i != 14 else "................", v=.86)
b = B + 15; [cut(st, b * 4, b * 4 + 4) for st in s.P if st not in ("chk", "hrt")]; riff(b, RB_, 112, stop=11, hits=(0, 7)); s.dr("dr", b, K="o.x...oo..o.....", S="....O..O..O.o.OO", H="x-x-x-..........", T2="............o...", T4="...............o")
# ============ 8. 針（電子音のソロ。ベースと、ギターが答える） ============
B = AT["針"]
ND = ["E4 E5 E6 . B5 E5 . G5 . E5 A5 B5 . E6 B5 .", "D6 . B5 E5 . G5,B5 . E5 E4 E5 . D5 E5 G5 A5 B5", "F5 F4 . E6 . B5 A5 . E5 . F5 E6 . C6 B5 A5", ". B5 . E5 A5,E6 . F5 . E5 F5 A5 B5 . E6 . .", "C#5 G5 . C#6 B5 . E5 G5 . C#6 . E6 B5 . G5 E5", "C5 G5 . C6 B5 . E5 G5 . C6 . E6 D6 B5 G5 .", "Ab4 Ab5 . C6 . B5 F#5 . C5 F#5 B5 . Eb6 . C6 B5", "B4 B5 D6 . A5 . D#5 F#5 . B5 A5 B5 D6 D#6 . ."]
for i in range(8):
    b = B + i; s.six("nd", b, ND[i], v=104, d=.21, hi=79); dr(b, st="br", v=.94, K=("o.x..x..o.x..x..", "o..x..o..ox...o.")[i % 2], S=("....O..-.-..O..-", "....O.-..-.-O.-O")[i % 2], H="x-x-x-x-x-x-x-x-"); dr(b, v=.9, K=("o.x..x..o.x..x..", "o..x..o..ox...o.")[i % 2], RB="o...o...o...o...", **({"C1": "o..............."} if i in (0, 4) else {}))
    bl(b, ("r-.R..7R.r.5.7R.", "r-R..57.R.r-.7.i", "r-.R.r5.7.R.g.R.", "r-R..R5.7.r.R.i.")[i % 4], 108, st="bc"); cut_(b, ("D..u..xu.uD...x.", "..xuD..u..xuD.u.")[i % 2], 92); comp("wd", b, ("O_..o_....O_..o.", "..O_..o.O_....o.")[i % 2], v=84); comp("wk", b, "O_______________", v=72); pen(b, 66, "s.tss.t.s.tss.ts")
for b0, L in ((1, ((2.5, .22, 2, 8, 96, 0), (2.75, .22, 1, 7, 92, 0), (3, .45, 1, 10, 104, 2), (3.5, .45, 1, 7, 92, 0))), (3, ((2.25, .22, 2, 10, 94, 0), (2.5, .45, 1, 7, 100, 2), (3, .22, 2, 10, 90, 0), (3.25, .7, 2, 8, 100, 0))), (5, ((2.5, .22, 3, 9, 92, 0), (2.75, .45, 2, 8, 100, 1), (3.25, .22, 1, 7, 92, 0), (3.5, .48, 1, 10, 104, 2)))): [gd.note((B + b0) * 4 + t, d, st, f, v, sl, .07 if sl else 0) for t, d, st, f, v, sl in L]
dr(B + 7, S="........o.o.oOOO", T3="..........o....."); cut("nd", FIN("針") - .5, FIN("針"))
# ============ 9. だれと（低音が、1小節ごとに上がっていく） ============
B = AT["だれと"]
for i in range(6):
    b = B + i; ask(b, i, 1.05 + i * .015, full=True); [cut(st, b * 4, b * 4 + 4) for st in ("bs", "nd")]; bl(b, ("r-.r..r.r-.r.rr.", "r-.r..rrr-.r.rR.")[i % 2], 100 + i * 2); comp("wd", b, "O_______O_____O.", v=70 + i * 3); dr(b, v=.8 + i * .03, RD="x.x.x.x.x.x.x.x." if i >= 3 else "................")
    if i == 0: flat(b, 62)
    else: nd(b, ("", "0 . 0 0 . 0 . 0 0 . 0 . 0^ 2^ 0^^ 2^", "0 . 0 0 . 0^ . 0 2 . 0^ . 2^ 0^^ 2^ 0^", "0 . 0^ 0 . 2^ . 0 0^ . 2^ . 0^^ 2^ 1^^ 2^", "0 0^ . 0 2^ . 0^ 0 . 2^ 0^ . 2^ 1^^ 2^ 0^^", "0 0^ 0 0^ 2^ 0^ 0 2^ 0^ 0 2^ 0^ 1^^ 0^^ 2^ 3^^")[i], 74 + i * 5)
b = B + 6; dr(b, K="o.x.o.x.o.o.o.o.", S="..o...o...o.o.oo", C1="o...............", RD="o.o.o.o.o.o.o.o."); bl(b, "r.r.r.r.r.r.rrrr", 110); cut_(b, "D.D.D.D.D.D.DDDD", 104); comp("wd", b, "O_O_O_O_O_O_OOOO", v=96); nd(b, "0 0^ 2 2^ 0^ 1^ 2^ 3^ 0^ 2^ 1^ 3^ 2^ 0^^ 1^^ 2^^", 104); s.comp("st", b, KV["Cmaj7"], "O___O___O_O_OOOO", v=98)
b = B + 7; q = b * 4; [s.hit("dr", q, k, 122) for k in ("K", "S", "C1")]; s.add("bs", q, .4, 28, 116); gl.strum(q, .3, SH["E7#9"], "D", 116, .006); s.comp("st", b, KV["E7#9"], "O", v=112, gate=1.5); pen(b, 60, "....s...t...s..."); beat_heart(b, 4, 110, off=1.5)
# ============ 10. この部屋（時計と心臓だけ） ============
B = AT["この部屋"]
for i in range(8):
    b = B + i
    for k in range(4): (i, k) not in ((5, 3), (6, 0), (6, 1), (6, 2), (6, 3), (7, 0)) and s.add("clk", b * 4 + k, .2, 36 + k % 2, 64 if i < 5 else 54)
    i < 6 and beat_heart(b, 4, 104 - i * 3, off=0 if i % 2 == 0 else .5 + i * .1); i in (1, 3, 4) and flat(b, 40, "0 . . . 0 . . . 0 . . . 0 . . ."); i in (0, 2) and s.comp("air", b, "E3,B3,F#4", "O_______________", v=54); i in (0, 1, 2) and pen(b, 44, "s.......t.......")
s.comp("cp", B + 3, "E3,B3,F#4", "O_______________", v=60); s.comp("cp", B + 5, "F3,A3,B3", "O_______________", v=64)
# ============ 11. 振り切れる ============
B = AT["振り切れる"]
ST_ = ["B3 B4 B5 F#6 . C6 F#5 B5 F#6 . C6 B5 F#5 . B5 C6", "Eb6 . B5 F#5 C6 . F#6 B5 . C6 F#5 . B5 F#6 C6 B5", "B5 D6 F6 . Ab5 D6 . B5 F6 . D6 Ab5 . B5 D6 F6", "D#6 . B5 A5 . D#6 F#6 . B5 D6 A5 . F#5 D#5 B4 A4"]
for i in range(4):
    b = B + i; c = ch(b); s.six("nd", b, ST_[i], v=110, d=.21, hi=80); r = rt(c)
    for k, (t, d) in enumerate(((0, .45), (.75, .22), (1.5, .45), (2.25, .22), (2.5, .45), (3.25, .22), (3.5, .45))): s.add("bc", b * 4 + t, d * .95, r + (12 if k in (1, 3, 5) else 0), 112); k % 2 == 0 and gl.strum(b * 4 + t, .3, SH[c], "D", 112, .007); s.hit("dr", b * 4 + t, "K", 116 if k % 2 == 0 else 98)
    dr(b, S=("....O..-.-..O..-", "....O..-.-..O.oo", "....O..-.-..O..-", "....O...O...O.OO")[i], RB="o...o...o...o...", **({"C1": "o..............."} if i % 2 == 0 else {})); s.dr("pc", b, S="....O.......O..."); comp("st", b, "O.....O...O...O.", v=104, gate=1.4); comp("org", b, "O_______________", v=92); comp("wd", b, "O__O__O__O__O__O"[:16], v=90); pen(b, 84, "l.s.l.ssl.s.l.ss"); comp("wk", b, "O_______________", v=84)
quiet(FIN("振り切れる") - .5, FIN("振り切れる"), keep=())
# ============ 12. 椅子（電気のピアノ・指のベース・雨の粒） ============
B = AT["椅子"]
RAIN = {"Cmaj9": "B5 . G5 . D5 . . E5 . B4 . G5 . . D5 .", "Bm7": "A5 . F#5 . . D5 . B4 . A5 . . F#5 . D5 .", "Am9": "B5 . . G5 . E5 . C5 . . G5 . E5 . . B4", "G6": "D6 . B5 . . G5 . E5 . B5 . . D5 . G5 .", "F#m7b5": "A5 . E5 . . C5 . A4 . E5 . . A5 . C5 .", "B7sus4": "B5 . . A5 . E5 . F#5 . . B4 . E5 . A5 .", "D9": "C6 . A5 . . E5 . F#5 . C5 . . A5 . E5 .", "Em9": "B5 . F#5 . . D5 . G5 . . B4 . D5 . G5 ."}
RV = {"Cmaj9": ("C2,G2", "E3 B3 D4 G4"), "Bm7": ("B1,F#2", "D3 A3 D4 F#4"), "Am9": ("A1,E2", "C3 G3 C4 E4"), "G6": ("G1,D2", "B2 G3 B3 E4"), "F#m7b5": ("F#1,C2", "E3 A3 C4 E4"), "B7sus4": ("B1,F#2", "E3 A3 B3 E4"), "D9": ("D2,A2", "F#3 C4 E4 A4"), "Em9": ("E1,B1", "G3 B3 D4 F#4")}
for i in range(12):
    b = B + i; c = ch(b); lo, up = RV[c]; up = up.split(); s.comp("cp", b, lo, "O_______________", v=70 + i); [s.add("cp", b * 4 + t, 3.9 - t, n2m(up[k]), 74 + i * 1.4 + w) for t, k, w in ((0, 3, 6), (.5, 0, -4), (1.25, 1, 0), (2, 2, 4), (2.75, 1, -4), (3.25, 3, 0))]
    s.six("gp", b, RAIN[c], v=66 + i * 1.5); s.comp("wk", b, KV[c], "O_______________", v=58 + i * 2); i < 10 and beat_heart(b, 4, 74)
    if i >= 2: s.add("bc", b * 4, 2.8, rt(c) + (12 if rt(c) < 31 else 0), 82 + i); s.add("bc", b * 4 + 3, .9, rt(c) + (12 if rt(c) < 31 else 0) + 7 if c not in ("F#m7b5",) else rt(c) + 6, 72 + i)
    if i >= 4: dr(b, v=.62 + i * .025, K=("o.........o.....", "o.....x...o.....")[i % 2], SS="........o......." if i < 8 else "....o.......o...", H="x...x...x...x..." if i < 8 else "x.-.x.-.x.-.x.-.")
    if i >= 8: gr.strum(b * 4, 3.6, SH[c], "D", 78 + i, .03)
s.dr("dr", B + 11, S="........-.-oxoO.", T3="..........x.....", v=.95); quiet(FIN("椅子") - 1, FIN("椅子"), keep=())
# ============ 13. サビ3 ============
B = AT["否3"]; chorusA(B, 2, (NE[2], NE[1], NE[3], NE[0]), big=True); chorusB(B + 8, 7, 2, big=True, L=BB3); quick(B + 14, 4)
for i in range(18): i not in (14,) and s.dr("pc", B + i, S="....O.......O...", v=.92)
BT = ["C2:.5 r:.25 C3:.25 E3:.5 B2:.5 G2:.5 C3:.25 E3:.25 D3:.5 C3:.5", "D3:.5 r:.25 D2:.25 F#2:.5 A2:.5 C3:.5 E3:.5 D3:.5 B2:.5", "A2:.5 r:.25 A2:.25 C3:.5 E3:.5 B1:.5 F#2:.25 B2:.25 r:1"]
for i in range(3):
    b = B + 15 + i; s.mel("bc", b, BT[i], v=110); dr(b, v=1.04, K=("o.x..x..o.x..x..", "o.x...o.o.x...o.", "o.x..x..o.o.....")[i], S=("....O..-.-..O..-", "....O.-..-.-O.-.", "....O..-O.oO....")[i], RD="x.x.x.x.x.x.x.x." if i < 2 else "x.x.x.x.........", **({"C1": "o..............."} if i == 0 else {})); comp("org", b, "O_______________" if not two(b) else "O_______O___....", v=92); comp("wk", b, "O_______________" if not two(b) else "O_______O___....", v=88); comp("wd", b, ("O_____o_____o___", "O___o_____o___o_", "O_____o_O___....")[i], v=88); cut_(b, ("D...x.uDu.D.x.u.", "D..uDu..D..uD.u.", "D..uDu..D.......")[i], 98, d=.9, ring=True); nd(b, ("0 . 2^ 0^ . 3 . 2^ . 0^ . 3 2^ . 0^ .", "0^ . 3 . 2^ . 0 0^ . 2^ . 3 . 0^ 2^ .", "0 0^ . 2^ 0^ . 3 . 0 . 0^ 2^ . . . .")[i], 90)
q = (B + 18) * 4; c = "Emaj9"; [s.hit("dr", q, k, v) for k, v in (("K", 120), ("C1", 118), ("C2", 110))]; gl.strum(q, 7.5, SH[c], "D", 108, .014); gr.strum(q, 7.5, "0-7-6-8-7-7", "D", 100, .03); [s.add(st, q, d, p, v) for st, d, p, v in (("bc", 7.0, 28, 112), ("bc", 7.0, 40, 84))]
for st, v in (("org", 92), ("wk", 92), ("cp", 100), ("st", 104), ("wd", 84)): s.comp(st, B + 18, KV[c], "O_______________", v=v, gate=1.9)
nd(B + 18, "0 1 2 3 0^ 1^ 2^ 3^ 0^^ . 3^ . 2^ . 1^ .", 92); nd(B + 19, "0^ . . 3 . . 2 . . 1 . . 0 . . .", 74); s.dr("dr", B + 18, RB="o...o...o...o...", v=.8); s.dr("dr", B + 19, RB="o...o...x.......", v=.66)
# ============ 14. 報告（また、紙とペンと心臓だけ） ============
B = AT["報告"]
for i in range(10):
    b = B + i
    if i < 6: pen(b, 54, ("s.t.s.t.s.t.s.t.", "s.t.s.tts.t.l...")[i % 2]); beat_heart(b, 2.0, 88); flat(b, 46, ("0 . 0 . 0 0 . 0 . 0 . 0 0 . 0 .", "0 . 0 0 . 0 . 0 0 . 0 . 0 0 . 1")[i % 2]); s.comp("air", b, "E3,B3,F#4", "O_______-_______", v=54)
    elif i == 6: beat_heart(b, 4, 96); pen(b, 48, "s.t.....")
    elif i == 7: beat_heart(b, 4, 100, off=.25)
q = (B + 8) * 4; s.six("nd", B + 8, ". . . . B3 B4 B5 E6+ . B5 G5 E6 . D6 B5 .", v=106); s.six("nd", B + 9, "G5 . E5 . B4 . . E4 . . E4 . . . E4 .", v=78); pen(B + 8, 86, "....l.s.l.ss.t.s"); pen(B + 9, 60, "s...t....."); beat_heart(B + 8, 4, 108, off=1.0); beat_heart(B + 9, 4, 84, off=.5); s.comp("cp", B + 8, "E3,B3,F#4", "....O___________", v=78, gate=1.8); s.add("clk", (B + 9) * 4 + 3.5, .2, 36, 70)
# ============ 歌（助詞の「は」は「わ」と歌う） ============
IYE = "B3い0.5 B4い0.5 B4え0.5"; Q6 = lambda w: f"E4{w[0]}0.5 D4{w[1]}0.25 E4{w[2]}0.25 B3{w[3]}0.25 B3{w[4]}0.25 E4{w[5]}0.5 r2"; Q8 = lambda w: "E4{}0.25 E4{}0.25 D4{}0.25 E4{}0.25 G4{}0.25 E4{}0.25 B3{}0.25 E4{}0.5 r1.75".format(*w); Q9 = lambda w: "E4{}0.25 E4{}0.25 D4{}0.25 E4{}0.25 G4{}0.25 E4{}0.25 B3{}0.25 B3{}0.25 E4{}0.5 r1.5".format(*w)
KIMI = "r0.5 E4き0.5 G4み0.25 E4わ0.25 D4い0.5 E4う1 r1"; N9 = lambda w: "r0.25 E4{}0.25 E4{}0.25 G4{}0.25 E4{}0.25 D4{}0.25 E4{}0.5 E4{}0.25 D4{}0.25 B3{}0.5 r1".format(*w); M9 = lambda w: "r0.25 G4{}0.25 G4{}0.25 G4{}0.25 A4{}0.25 G4{}0.25 E4{}0.5 G4{}0.25 E4{}0.25 D4{}0.5 r1".format(*w); O8 = lambda w: "r0.25 A4{}0.25 A4{}0.25 B4{}0.25 A4{}0.25 G4{}0.25 r0.5 A4{}0.5 B4{}0.5 D5{}1".format(*w)
SING = {
    "説明": "r4 | r0.5 E4こ0.25 E4れ0.25 D4か0.5 E4ら0.5 r0.5 E4い0.5 E4く0.25 D4つ0.25 E4か0.5 | B3き0.5 B3き0.5 D4ま0.5 E4す1 r1.5 | r0.5 E4こ0.25 E4た0.25 D4え0.5 E4わ0.5 r0.5 G4ぜ0.5 G4ん0.25 E4ぶ0.75 | E4お0.5 D4な0.25 D4じ0.25 B3で0.5 B3い0.5 D4い0.5 r1.5 | r0.5 E4ま0.25 E4え0.25 D4だ0.5 E4け0.5 r0.5 E4み0.5 D4て1 | B3い0.5 B3き0.5 D4を0.5 E4し0.5 E4て1 r1 | r4",
    "なにを": f"r0.5 E4あ0.25 E4の0.25 G4よ0.5 E4る1 r0.5 E4き0.25 E4え0.25 D4た0.5 | B3の0.5 D4わ1 r2.5 | {Q6('ゆびわですか')} | {Q6('とけいですか')} | E4か0.25 E4べ0.25 D4の0.25 E4え0.25 B3で0.25 B3す0.25 F4か0.75 r1.75 | r4 | r4 | E4ぎ0.25 E4ん0.25 D4の0.25 E4な0.25 G4い0.25 E4ふ0.25 B3で0.25 B3す0.25 E4か0.5 r1.5 | {Q8('かぎのたばですか')} | {Q6('てがみですか')} | r0.5 G4ゆ0.5 G4び0.25 E4さ0.25 G4き0.5 A4が1 r1 | B4しゃ0.5 A4べ0.5 G4り0.25 A4だ0.25 B4す1 r1.5",
    "否1": f"r4 | {KIMI} | r4 | {N9('まばたきもしないで')} | r4 | {M9('みずみたいなこえで')} | r4 | {O8('いきだけがとまる')} | D5く0.5 D5ち0.5 B4わ0.5 r0.5 A4ひ0.5 B4と0.5 G4つ1 | r0.5 A4こ0.25 A4と0.25 B4ば0.5 D5も0.5 B4ひ0.5 A4と0.5 B4つ1 | r0.5 D5な0.5 E5の0.5 D5に1 r0.5 B4む0.25 B4ね0.25 A4の0.5 | B4そ0.5 D5こ0.25 B4の0.25 r0.5 A4な0.5 B4み0.5 G4が1 r0.5 | r0.5 D5か0.25 D5み0.25 E5の0.5 r0.5 D5う0.5 B4え0.5 A4で1 | B4よ0.5 D5る0.5 E5を1 r0.5 D5え0.25 B4が0.25 E5く0.75 r0.25 | r4 | r0.5 G4だ0.5 G4れ0.25 E4を0.25 r0.5 D4か0.5 E4ば0.25 D4う0.25 E4の1",
    "どこで": f"r0.5 E4ど0.25 E4こ0.25 D4に0.5 r0.5 E4い0.25 E4た0.25 D4の0.25 D4で0.25 B3す0.5 E4か0.5 | {Q8('えきのうらですか')} | E4み0.25 E4な0.25 D4と0.25 E4の0.25 G4そ0.25 G4う0.25 E4こ0.25 B3で0.25 B3す0.25 E4か0.25 r1.5 | {Q8('ふるいとうですか')} | E4あ0.25 E4め0.25 D4の0.5 r0.25 E4は0.25 E4し0.25 D4の0.25 G4う0.25 E4え0.25 B3で0.25 B3す0.25 F4か0.75 r0.25 | r4 | r4 | {Q8('ふゆのうみですか')} | r0.5 G4い0.25 G4き0.25 E4を0.5 r0.5 G4と0.5 A4め0.5 G4た1 | B4そ0.25 B4の0.25 A4い0.25 G4ち0.25 A4びょ0.5 B4う0.5 r2",
    "否2": f"r4 | {KIMI} | r4 | {N9('わらうようにみえた')} | r4 | {M9('あらしのまえのうみ')} | r4 | {O8('せんだけがはねる')} | D5こ0.5 D5え0.5 B4わ0.5 r0.5 A4し0.5 B4ず0.5 G4か1 | r0.5 A4せ0.25 A4な0.25 B4か0.5 D5も0.5 B4し0.5 A4ず0.5 B4か1 | r0.5 D5な0.5 E5の0.5 D5に1 r0.5 B4ひ0.25 B4え0.25 A4た0.5 | B4ゆ0.5 D5び0.25 B4が0.25 r0.5 A4な0.5 B4に0.5 G4を1 r0.5 | r0.5 D5だ0.25 D5れ0.25 E5の0.5 r0.5 D5な0.25 D5ま0.25 B4え0.5 A4を1 | B4の0.5 D5み0.5 E5こ0.5 D5ん0.5 B4だ0.5 E5の1.25 r0.25 | r4 | r4",
    "だれと": f"{Q6('ひとりですか')} | {Q6('ふたりですか')} | {Q8('かさわあおですか')} | {Q9('かさわひとつですか')} | {Q9('あめわやみましたか')} | {Q9('こえをききましたか')} | r4 | r4",
    "この部屋": "r4 | r1 E4さ0.5 E4い0.5 D4ご0.5 E4の0.5 r1 | E4し0.5 E4つ0.5 D4も0.5 D4ん0.5 B3で0.5 B3す1 r0.5 | r1 E4そ0.5 E4の0.5 G4ひ0.5 E4と0.5 D4わ1 | r0.5 E4い0.5 G4ま1 r0.5 E4こ0.5 D4の1 | E4へ0.5 D4や0.5 B3に0.5 r0.5 D4い0.5 E4ま0.25 D4す0.25 F4か1 | r4 | r4",
    "椅子": "r0.5 B3へ0.5 E4や0.5 G4に0.5 G4わ1 r0.5 E4い0.5 | F#4す0.5 D4が0.5 r0.5 E4ふ0.5 F#4た0.5 D4つ1 r0.5 | r0.5 C4ほ0.5 E4か0.5 G4に0.5 r0.5 B4だ0.5 A4れ0.5 G4も0.5 | E4い0.5 D4な0.5 B3い1.5 r1.5 | r0.5 E4あ0.5 E4の0.5 A4よ0.5 F#4る1 r1 | B4ひ0.5 A4と0.5 F#4つ0.5 E4の0.5 r0.5 F#4か0.5 A4さ0.5 B4で0.5 | r0.5 B4ぬ0.25 B4れ0.25 D5て0.5 B4い0.5 G4た0.5 r0.5 B4か0.5 D5た0.5 | D5を0.5 r0.5 A4お0.5 D5ぼ0.5 C5え0.5 A4て0.5 F#4る0.5 r0.5 | r0.5 F#4き0.5 A4み0.5 B4わ0.5 r0.5 D5い0.25 D5ち0.25 B4ど0.5 A4も0.5 | G4ふ0.5 A4り0.5 B4む0.5 D5か0.5 E5な0.5 D5い0.5 r1 | r0.5 C5せ0.5 C5な0.25 B4か0.25 A4で0.5 r0.5 G4い0.5 A4う0.25 B4ん0.25 C5だ0.5 | r0.25 B4に0.25 E5げ0.5 E5て1.25 r0.25 D5と0.5 r1",
    "否3": f"r4 | {KIMI} | r4 | {N9('わたしをみないまま')} | r4 | {M9('やさしいうそのまま')} | r4 | {O8('あのあめがふるよ')} | D5き0.5 D5く0.5 B4ひ0.5 A4と0.5 B4も1 r1 | r0.5 A4き0.25 A4か0.25 B4れ0.5 D5る0.5 B4ひ0.5 A4と0.5 B4も1 | r0.5 D5お0.5 E5な0.5 D5じ1 r0.5 B4あ0.25 B4め0.25 A4に0.5 | B4ぬ0.5 D5れ0.5 B4て0.5 A4い0.5 B4た1.5 r0.5 | r0.5 D5な0.25 D5み0.25 E5よ0.5 r0.5 D5ど0.5 B4う0.5 A4か1 | B4い0.5 D5ま0.5 E5わ1 r0.5 D5ね0.25 B4む0.25 E5れ0.75 r0.25 | r4 | r0.5 D5も0.5 E5う0.5 r0.5 D5な0.5 B4に0.5 D5も1 | A4き0.5 D5か0.5 E5な1 D5い0.5 A4か0.5 A4ら0.75 r0.25 | C5い0.5 C5わ0.5 C5な0.5 A4く0.5 B4て0.75 r1.25 | r4 | r4",
    "報告": "r4 | r4 | r1 E4ど0.25 E4あ0.25 D4が0.5 r0.5 E4あ0.25 E4い0.25 D4て1 | r0.5 E4だ0.25 E4れ0.25 D4か0.25 D4が0.25 r0.5 E4き0.5 D4い0.5 B3た1 | r4 | r4 | r4 | r1 B3い0.75 D4い0.75 D4え1.25 r0.25 | r4 | r4"}
UP = "r3 B3い0.5 B4い0.5"; HOOK = "B4え2.5 r1.5"; ANS = {}      # 返事
def answers(n, L): ANS[n] = " | ".join(L.get(i, "r4") for i in range(LEN[n]))
short = f"r2.5 {IYE}"
answers("説明", {7: UP}); answers("リフ", {0: "B4え3 r1"}); answers("なにを", {2: short, 3: short, 5: UP, 6: HOOK, 7: short, 8: short, 9: short, 11: UP}); answers("どこで", {1: short, 2: short, 3: short, 5: UP, 6: HOOK, 7: short, 9: UP}); answers("だれと", {0: short, 1: short, 2: short, 3: short, 4: short, 5: short, 6: "B3い0.5 B4い0.5 B4え1 B3い0.5 B4い0.5 B4え1"})
answers("この部屋", {7: "r1.5 B3い0.75 B4い0.75 B4え1"}); answers("椅子", {11: UP}); A8 = {0: HOOK, 1: UP, 2: HOOK, 3: UP, 4: HOOK, 5: UP, 6: HOOK, 14: "B3い0.5 B4い0.5 B4え1 B3い0.5 B4い0.5 B4え1"}
answers("否1", A8); answers("否2", A8); answers("否3", {**A8, 17: UP, 18: "B4よ3.5 r0.5"})
BOSS = {"報告": "r4 | r4 | r4 | r4 | r1 G4は0.5 G4ん0.25 G4の0.25 E4う0.5 D4わ1 r0.5 | E4あ0.5 E4り0.25 D4ま0.25 E4し0.25 D4た0.25 F4か1 r1.5 | r4 | r4 | r4 | r4"}
def sung(D):
    o = []
    for n, t in D.items():
        q = 0.0; L = t.split("|"); assert len(L) == LEN[n], (n, len(L))
        for i, bar in enumerate(L):
            for k in bar.split():
                if k[0] == "r": q += float(k[1:]); continue
                m = re.match(r"([A-G]#?\d)([ぁ-ゖー]+)([\d.]+)$", k); assert m, k; o.append((AT[n] * 4 + q, float(m[3]), n2m(m[1]), m[2])); q += float(m[3])
            assert abs(q - (i + 1) * 4) < 1e-6, (n, i + 1, q - i * 4, bar); q = (i + 1) * 4.0
    return sorted(o)
NOTES, AN, BO = sung(SING), sung(ANS), sung(BOSS)
def where(q):
    for n, _ in SC:
        if AT[n] * 4 - .01 <= q < FIN(n) - .01: return n, q - AT[n] * 4
    return SC[-1][0], 0.0
def tune(x):
    """検査官の声: ふだんは、話すように平ら。質問の「か」だけ、少し持ち上げる。サビの答えの句は、だんだん熱く"""
    n, q = where(x["bar"] * 4 + x["pos"]); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]; mk = ""
    if n in ("否1", "否2", "否3"):
        if x["head"] or L >= .75: mk += "!"
        if up and x["midi"] >= x["prev"] + 4 and L >= .5: mk += "/"
        return mk + ("~" if L >= 1 else "")
    if n == "椅子": return ("!" if x["head"] else "?" if L <= .25 else "") + ("/" if up and x["midi"] >= x["prev"] + 5 else "") + ("~" if L >= 1 else "")
    if n == "報告": return "?" if L <= .5 else ""
    return "!" if x["head"] else "?" if L <= .25 and q % 1 > .01 else ""
def atune(x): return "?" if x["midi"] < 65 else "!/~" if x["len"] >= 1 else "!"      # 返事: 低い2つは、そっと。跳んだ音は、下からすくって、強く
def dynamics(D):
    o = []
    for n, (a, z) in D.items():
        for q in range(0, LEN[n], 2): st = (AT[n] + q) * 4; c = a + (z - a) * q / max(1, LEN[n] - 2); o += [[st, c - .04], [st + 3, c + .05], [st + 7.5, c]]
    return sorted(o)
DYN = {"説明": (-.2, -.12), "なにを": (-.1, .06), "否1": (.06, .18), "どこで": (-.04, .1), "否2": (.12, .22), "だれと": (0, .16), "この部屋": (-.26, -.16), "椅子": (-.22, .14), "否3": (.18, .32), "報告": (-.28, -.24)}; VIB = {"verse": 5, "chorus": 16, "pre": 4, "bridge": 14, "solo": 14, "outro": 3, "intro": 5}
VX = songvoc.Vox(s, SC, AT, KIND); VX.N["voc"] = NOTES; VX.N["ans"] = AN; VX.N["boss"] = BO; z_ = lambda n, a=0, z=None: ((AT[n] + a) * 4, (AT[n] + (LEN[n] if z is None else z)) * 4)
VPC = {"Em9": [4, 11, 2, 6], "Am9": [9, 0, 4, 7], "Fmaj7#11": [9, 4, 11]}      # うしろの声が、伴奏の音と半音でとなりにならないように
def PCS(b, d=0): c = ch(b // 4, 1 if b % 4 >= 2 else 0); return VPC.get(c) or pcs(c)
UPT = ((3, 0), (4, 0), (5, .8), (7, 2), (8, 1.2), (9, 1.2))
VX.N["voc2"] = sorted(VX.under(NOTES, PCS, *z_("否2", 8, 14)) + VX.under(NOTES, PCS, *z_("否3", 7, 18)) + VX.under(NOTES, PCS, *z_("椅子", 8)))
VX.N["ans2"] = sorted(VX.under(AN, PCS, *z_("否2")) + VX.under(AN, PCS, *z_("否3"))); VX.N["ans3"] = sorted(VX.under(AN, PCS, *z_("否3"), up=True, table=UPT))      # サビ2で2人、サビ3で3人の「いいえ」
def sing(only=()):
    W = lambda k: not only or k in only; soft = lambda a, f, c=1.1: dict(blend={"voice": "teto-soft", "amount": a}, consonant=c, formant=f)
    if W("voc"): VX.sing("voc", NOTES, "clear", tune, VIB, dynamics(DYN), more=dict(consonant=2.0))
    if W("ans"): VX.sing("ans", AN, "clear", atune, {**VIB, "verse": 9}, [], more=soft(.25, 1.05, 1.4))
    if W("boss"): VX.sing("boss", BO, "clear", lambda x: "!" if x["head"] else "", {}, [], more=dict(consonant=1.8, formant=.88))
    if W("voc2"): VX.sing("voc2", VX.N["voc2"], "clear", lambda x: "", {"chorus": 8, "bridge": 6}, [], human=.3, more=soft(.45, 1.04))
    if W("ans2"): VX.sing("ans2", VX.N["ans2"], "clear", lambda x: "~" if x["len"] >= 2 else "", {"chorus": 10}, [], human=.35, more=soft(.45, .97))
    if W("ans3"): VX.sing("ans3", VX.N["ans3"], "clear", lambda x: "~" if x["len"] >= 2 else "", {"chorus": 10}, [], human=.4, more=soft(.5, 1.07))
for n in SING:                    # 歌なしの版だけ: 声のリードが歌う
    for b, d, p, k in NOTES + AN + BO:
        if AT[n] * 4 <= b < FIN(n): s.add("mel", b, d * .97, p + 12, 92 + (6 if b % 1 == 0 else 0))
# ============ 混ぜる ============
LOUD = {"幕開け": -12.2, "説明": -20, "リフ": -12.4, "なにを": -15.4, "否1": -12.9, "どこで": -14.8, "否2": -12.4, "針": -12, "だれと": -13.2, "この部屋": -21, "振り切れる": -12.2, "椅子": -16.6, "否3": -11.6, "報告": -20.5}
KTGT = [-5, 0, -2.8, -6.5, -7, -8.2, -9.5, -13.2, -18.5]; KICKS = ("dr", "br"); BASSES = ("bc", "bs"); LEADS = {"*": ["nd"]}; SKIP = ("mel", "nd", "gp", "clk", "hrt", "sq"); FADE = 1.6; RAMP = .03; LUFS = -13.3; DESC = "仮（重音テトのファンク。質問の答えは、ぜんぶ「いいえ」。本当のことを聞かれた時だけ、線がはねる）"
def cfg(vocal=True):
    d = lambda **k: k; H = lambda f: ("hpf", f); vk = lambda f=2300, a=3: dict(dyn=("voc+ans", f, 1.5, a)) if vocal else {}
    C = {
        "dr": d(lv=-16, peak=14.5, rm=-24, pl=-30), "pc": d(lv=-23, rm=-22, pl=-26), "br": d(lv=-19, rm=-24, pl=-30), "hrt": d(lv=-22, eq=[H(34)], rm=-30, au={"説明": 1, "報告": 1, "この部屋": 2, "椅子": -5}), "clk": d(lv=-27, pan=-.55, rm=-20, hl=-22), "chk": d(lv=-31, eq=[H(420), ("hs", 7500, -3)], pan=.22, rm=-22, au={"説明": 4, "報告": 4, "この部屋": 4, "否1": -3, "否2": -3, "否3": -4, "針": -2, "振り切れる": -6}),
        "bs": d(lv=-17.5, eq=[H(32), ("pk", 230, -1.5, 1), ("pk", 900, 2, .8)], comp=(3, 2.4, 14, 120), peak=14, duck=1.5, rm=-28), "bc": d(lv=-17.2, eq=[H(32), ("pk", 230, -1.5, 1), ("pk", 900, 1.5, .8)], comp=(3, 2.4, 16, 140), peak=14, duck=1.8, rm=-28, au={"椅子": -1.5}),
        "gl": d(lv=-21, eq=[H(150), ("pk", 260, -2, 1)], w=.5, pan=-.6, rm=-20, pl=-26, **vk(2600, 2)), "gr": d(lv=-21, eq=[H(110), ("pk", 260, -2, 1)], w=.7, pan=.45, rm=-20, pl=-20, hl=-22), "gd": d(lv=-21, eq=[H(160)], pan=.35, rm=-22, pl=-20, hl=-24),
        "wu": d(lv=-22, eq=[H(110), ("pk", 300, -2, 1)], w=.9, pan=.4, rm=-20, pl=-24, **vk(1900, 2)), "wd": d(lv=-22, eq=[H(120), ("pk", 320, -2, 1)], w=1.0, pan=.35, rm=-20, pl=-24, duck=1, au={"振り切れる": -2}, **vk(1900, 3)), "org": d(lv=-24.5, eq=[H(130), ("pk", 340, -2, 1)], w=1.1, rm=-24, pl=-24, duck=1.5, **vk(1900, 3.5)),
        "nd": d(lv=-20.5, eq=[H(200), ("pk", 3300, -1.5, 1), ("hs", 8000, -1.5)], w=1.0, rm=-24, pl=-20, hl=-25, duck=1, au={"なにを": -1, "説明": -1, "否1": -1, "針": 1.5, "振り切れる": 1, "報告": 2}, **vk(2600, 3)), "st": d(lv=-22.5, eq=[H(180)], w=1.15, rm=-24, pl=-20, duck=1, **vk(2300, 3)),
        "air": d(lv=-28, eq=[H(240)], w=1.15, hl=-18, au={"説明": 1, "報告": 1}), "wk": d(lv=-25, eq=[H(170), ("pk", 380, -2, 1)], w=1.15, pl=-22, hl=-20, duck=2, **vk(1700, 3)), "gp": d(lv=-25, eq=[H(260), ("hs", 7000, -2)], w=1.05, pl=-19, hl=-17), "cp": d(lv=-20.5, eq=[H(55), ("pk", 280, -2, 1)], w=.9, rm=-22, hl=-19, **vk(1900, 2)),
        "fx": d(lv=-24, rm=-28), "_verbduck": dict(pl=2, hl=2, rm=.5)}
    if not vocal: C["mel"] = d(lv=-18, eq=[H(180), ("pk", 2600, 1, 1)], comp=(4, 2.2, 12, 140), duck=.5, pl=-18, hl=-24)
    return C
VOX = dict(vx=VX, main="voc", duo=[("ans", 0.0, .22, .3), ("boss", -1.0, -.45, .1)], hold=2.0, bright=-.5, back=[("voc2", 8, .75), ("ans2", 6, .8), ("ans3", 7, .85)], target={"*": -2.0, "説明": 2.0, "リフ": -3, "なにを": -.6, "否1": -1.9, "どこで": -.8, "否2": -1.9, "だれと": -1.4, "この部屋": 4.0, "椅子": .4, "否3": -2.2, "報告": 2.5}, lift=[((AT["否3"] + 15) * 4, (AT["否3"] + 18) * 4 + 3.5, 1.5)], plate={"*": -18, "説明": -24, "なにを": -22, "どこで": -22, "この部屋": -20, "椅子": -15.5, "報告": -24}, hall={"*": -25, "説明": -30, "なにを": -30, "どこで": -30, "この部屋": -22, "椅子": -19, "報告": -30})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
songrun.main(globals())
