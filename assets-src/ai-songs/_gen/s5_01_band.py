#!/usr/bin/env python3
# 「スペルミス」（仮）の、生のバンドとシンセ（プロ音源）。180・ニ長調。混ぜるのは s5_01_spell.py
# 2026-12-29 23:23 人間「8分音符以外も使ってる？」→ 数えたら、ベースとドラムの8割近くが8分だった。リズムを、ぜんぶ書き直した:
#   16分の先ぶれ・付点・3連符・次の拍への のばしを混ぜる。となりの小節とは、ちがう形にする。数えるのは /tmp/ioi.py と同じ数え方（tools/neo/rhythm.py）
# 使い方: python3 s5_01_band.py [パート…]        → /tmp/s5b/stems/*.flac
import sys, os; _H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(_H, "../../.."); sys.path[:0] = [ROOT + "/tools/prosound", ROOT + "/tools/composer"]
from songkit import *
RF, VA, PR, C1, PO, V2, P2, C2, BR, ST, C3, CO, END = 8, 24, 44, 56, 88, 96, 112, 122, 154, 168, 172, 204, 216
s = Song(180, END, "/tmp/s5b", pre=1, tail=3.0, seed=501)
s.use("kit", int(os.environ.get("KIT", 20))); s.use("bass", 23); s.use("bst", 24); s.use("sub", 36); s.use("pno", 62); s.use("fc", 80); s.use("oj", 91); s.use("pop", 115)
V = dict(Bm="B3,D4,F#4,A4,D5", G="B3,D4,F#4,B4,D5", A="A3,C#4,E4,B4,E5", D="A3,D4,F#4,A4,E5", DF="A3,D4,F#4,A4,D5", Em="B3,E4,G4,B4,D5", FSm="A3,C#4,E4,F#4,C#5", ED="B3,E4,G#4,B4,E5", GmD="Bb3,D4,G4,Bb4,D5", FS7="A#3,E4,F#4,A#4,C#5", E7="B3,D4,G#4,B4,E5", GSd="B3,D4,F4,G#4,D5", Bb="A3,D4,F4,A4,D5", Gm="Bb3,D4,F4,A4,D5", Eb="Bb3,D4,G4,Bb4,D5", F="A3,C4,G4,A4,C5")
# ==================== 低音: 和音ごとの音（1＝根音 3 5 7 8）と、リズムの型（1小節＝4拍。a＝次の根音へ、半音でつなぐ音） ====================
TN = dict(D="D2 F#2 A2 B2 D3", ED="D2 G#2 B2 D3 E3", GmD="D2 Bb2 G2 F2 D3", Bm="B1 D2 F#2 A2 B2", G="G1 B1 D2 F#2 G2", A="A1 C#2 E2 G2 A2", Em="E2 G2 B2 D3 E3", FSm="F#2 A2 C#3 E3 F#3", DF="F#2 A2 D3 E3 F#3", GSd="G#1 B1 D2 F2 G#2", E7="G#1 B1 D2 E2 G#2", FS7="F#1 A#1 C#2 E2 F#2", Gm="G1 Bb1 D2 F2 G2", Bb="Bb1 D2 F2 A2 Bb2", Eb="Eb2 G2 Bb2 D3 Eb3", F="F1 A1 C2 E2 F2")
def line(st, at, chords, tm, v=98, end="D"):
    for i, (c, x) in enumerate(zip(chords, tm)):
        N = dict(zip("13578", TN[c].split())); nx = n2m(TN[chords[i + 1] if i + 1 < len(chords) else end].split()[0]); o = []
        for k in x.split(): n, d = k.split(":"); o.append(("r" if n == "r" else NM(nx - 1 if (i + ord(c[0])) % 2 else nx + 2) if n == "a" else N[n]) + ":" + d)
        s.mel(st, at + i, " ".join(o), v[i] if isinstance(v, (list, tuple)) else v)
def NM(m): return ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"][m % 12] + str(m // 12 - 1)
# 低い所で 16分ごとに高さを変えると、にごった（PQ −0.35）。短い音は同じ高さの連打だけにして、高さを変えるのは、付点より長い音で
LA, LB, LC, LD = "1:1.25+ 1:.25 5:.75+ 1:.75 5:.5 a:.5", "1:.75+ 1:.75 8:.75+ 5:.75 3:.5 a:.5", "1:1.75+ 1:.25 5:.75+ 8:.75 a:.5", "r:.25 1:1+ 1:.25 5:.5 8:.75+ 5:.75 a:.5"
LT, LE = "1:4/3+ 5:2/3 8:.75+ 5:.25 3:.5 a:.5", "1:.75+ 1:.25 1:.75 5:.75+ 3:.5 a:1"
HA, HB, HC_, HD = "1:1.75+ 1:.25 5:.75+ 1:.75 a:.5", "1:.75+ 1:.75 5:1+ 8:.75 a:.75", "1:2.25+ 5:.75 8:.5 a:.5", "r:.25 1:1.25+ 5:.5 8:2/3 5:2/3 a:2/3"
RA, RB, RC, RD = "1:.5+ 1:.25 1:.25 1:.5+ 1:.5 1:.75+ 1:.25 8:.5 1:.5", "1:.5+ 1:.25 1:.25 8:.75+ 1:.25 5:.5+ 1:.5 5:.5 a:.5", "1:.75+ 1:.25 1:.5 1:.5 5:.75+ 1:.25 8:.5 a:.5", "1:.5+ 1:.25 1:.25 1:.75+ 1:.25 8:.75+ 5:.25 3:.5 a:.5"
SA, SB, SC, SD = "1:.75. r:.75 5:.5. r:.25 1:.75. r:1", "1:.5. r:.25 1:.5. r:.5 8:.75. r:.25 5:.75. a:.5.", "1:.75. 1:.5. r:.75 5:2/3. 3:2/3. a:2/3.", "1:.5. r:.75 1:.5. r:.25 5:.75. r:.5 1:.25. a:.5."
# ==================== この曲の合図: 2つの音（ファ♯ と シ）を、ひっくり返す。下がれば「雨」、上がれば「飴」。16分の2つ組で、はねる ====================
FN = dict(D="F#5 B4 F#6 B5", ED="G#5 B4 G#6 B5", GmD="G5 Bb4 G6 Bb5", D2="F#5 A4 F#6 A5", Bm="F#5 B4 D6 B5", G="D5 B4 D6 B5", Em="G5 B4 E6 B5", A="E5 A4 E6 C#6", GSd="F5 B4 F6 D6", FSm="E5 A4 E6 C#6")
FP = ("ab..c..db..a..cd", "d..cd.ab....ba.c", "a..b.cd..ba..d.c", ".ba..dc..ab.d..c", "ab.cd...ba..c.d.", "c..d.b.a..ab..cd"); F3 = ("ab.ba.cd.dc.", "a.bc.db.a.dc")      # F3 は3連符（1小節に12）
def flips(b, c, v=92, k=0, one=None):
    N = dict(zip("abcd", FN[c].split()))
    for i in ((0, 1) if one is None else (one,)):
        p = FP[(k * 2 + i) % 6] if (k * 2 + i) % 8 != 7 else F3[k % 2]; s.six("oj", b + (i if one is None else 0), " ".join(N.get(x, ".") for x in p), v, 0, d=.24 if len(p) == 16 else .32, step=4 / len(p)) if len(p) == 12 else s.six("oj", b + (i if one is None else 0), " ".join(N.get(x, ".") for x in p), v, 0, d=.24)
# ==================== 和音のきざみ（6つの型を、順に使う） ====================
WP = ("O____o__o____o__", "O__o____o__o_o__", "O_____o__o___o__", "O__o__o___o__o_o", "O____o___o__o___", "O__o___o__o__o__"); WR = ("O_.o_.O_..o_.oo_", "O_..o.o_O..o_.o_", "O.oo_.o_O_.o..oo", "O_.o_.o.O_o_.oo_")
PB1 = ("...o..o..o..o...", "..o..o..oo...o..", ".o..o...o..o..o.", "...o..o.o..o...o")
def ch(st, b, c, p, v): s.comp(st, b, V[c], p, v)
# ==================== 前奏 ====================
RCH = [c for c in "D ED GmD D2 Bm G Em A".split() for _ in (0, 1)]; line("bass", RF, [{"D2": "D"}.get(c, c) for c in RCH], [LA, LB, LC, LD, LA, LT, LC, LE, LA, LD, LC, LB, LA, LT, LC, "1:.75+ 3:.25 5:.5 8:.5+ r:2"], 98)
KD = [dict(K="O..x..O...O..x..", S="........=..=....", HC="x.x-x.x.x.x-x.x."), dict(K="......O..x....O.", S="O..=......=..=..", HC="x.x.x.x-x.x.x...", O="..............x."), dict(K="O.....Ox..O..x..", S="...=......=.....", HC="x.x-x.x-x.x.x.x."), dict(K="..O..x..O.......", S="O.....=..=..o..o", HC="x.x.x-x.x.......", O="..........x....."), dict(K="O..x...x..O...x.", S="......=.....=...", HC="x-.-x.x.x-.-x.x."), dict(K="...O..O...x..O..", S="O......=..=.....", HC="x.x-.-.-x.x-.-.-")]
FIL = [dict(K="O...............", S="O..o..o.o.oo.ooo"), dict(K="O.......O.......", S="O.....................oo", T1="......ooo...............", T2="............ooo.........", T3="..................ooo...") , dict(K="O.O...O.........", S="O..O..O...oooo.O", C1="......O........."), dict(K="O..O..O...O.....", S="...........o.ooo", T2="..o..o..o.......", T3="........o.o.....")]
def beat(at, L, cr=()):
    for i, d in enumerate(L):
        d = dict(d)
        if i in cr: d["C1"] = "O..............."
        s.dr("kit", at + i, **d)
RB16 = [KD[0], KD[1], KD[2], KD[3], KD[4], KD[5], KD[0], FIL[1], {**KD[2], "HC": "................", "RB": "o..o..o.o..o..o."}, {**KD[5], "HC": "................", "RB": "o..o..o.o..o..o."}, {**KD[4], "HC": "................", "RB": "o.o..o..o.o..o.."}, {**KD[1], "HC": "................", "RB": "o..o..o.o..o..o."}, {**KD[0], "HC": "................", "RB": "o.o..o..o.o..o.."}, {**KD[3], "HC": "................", "RB": "o..o..o.o......."}, dict(K="O..x..O..x..O...", S="....=..=....=.=.", T3="..x..x..x..x..x."), FIL[2]]
beat(RF, RB16, (0, 8))
for i, c in enumerate(RCH):
    k = {"D2": "D"}.get(c, c)
    if i % 2 == 0: flips(RF + i, c, 96, i // 2)
    ch("fc", RF + i, k, WP[i % 6] if i < 15 else "O_.o_.O_........", 90); ch("pno", RF + i, k, PB1[i % 4] if i < 15 else "O..o..O.........", 86)
# ==================== Aメロ: 魔女の部屋の道具（混ぜる方で作る）と、短く切ったベース。歌のすき間で、ピアノが答える ====================
VCH = [c for c in "D ED GmD D D ED GmD FS7 Bm E7".split() for _ in (0, 1)]; line("bst", VA, VCH, [SA, SB, SD, SC, SA, SD, SB, SC, SD, SB, SA, SC, SB, SD, "1:1.75+ 5:.25 8:.75. 5:.25. 3:.5 r:.5", SC, LA, LB, "1:.5+ 1:.25 1:.25 1:.75+ 1:.25 1:.5+ 1:.25 1:.25 1:.75+ 3:.25", "1:1/3+ 1:1/3 1:1/3 3:1/3+ 3:1/3 3:1/3 5:.25+ 5:.25 5:.25 5:.25 8:.25+ 8:.25 a:.25 a:.25"], 96, "Em")
for b, x in ((VA + 3, "r:1.25 G#5:.25 B5:.75+ E6:.25 D#6:.5+ B5:1/3 G#5:1/3 E5:1/3"), (VA + 7, "r:.75 Bb4:.25 D5:.25 G5:.75+ Bb5:.25 A5:.75+ G5:.25 F#5:.75"), (VA + 11, "r:.5 B5:1/3+ E6:1/3 G#6:1/3 F#6:.75+ E6:.25 B5:.75 G#5:.75"), (VA + 15, "r:.25 F#5:.25 A#5:.25 C#6:.25 E6:1.25+ D6:.25 C#6:.5 A#5:.25 C#6:.25 F#6:.5")): s.mel("pno", b, x, 86)
for i, (c, p) in enumerate(zip(VCH, ("....x..x....x...", "....x.....x..x..", "....x..x....x...", "....x..x........", "....x.....x.x...", "....x..x.....x..", "....x..x....x...", "....x..x........", "..x..x....x.x..x", "....x..x....xx..", "..x..x....x..x..", "....xx.x........", "..x..x....x.x..x", "....x..x....x...", "O______o___o____", "................", "O__o..o_..o_..o_", "O__o..o_.o_.o.oo", "O.oo.oo.O.oo.oo.", "O..o..o.O.O.oooo"))): ch("pop", VA + i, c, p, 84 + (i > 15) * 6)
s.dr("kit", VA + 18, K="O..x..O..x..O...", T4="..x..x..x..x..x."); s.dr("kit", VA + 19, K="O...............O.......", T3="o.o.o...................", T2="........o.o.o...........", S="................oooooooo")
# ==================== Bメロ: 低音が、1歩ずつ上がる。「せーの」で、みんな止まる ====================
PC_ = ("Em", "Em", "FSm", "FSm", "G", "G", "GSd", "GSd", "A", "A")
def pre(at, two=False):
    line("bass", at, PC_[:8], [LC, LB, LC, LT, LA, LD, RC, RD] if not two else [LA, LT, LC, LB, RA, RD, RC, RB], [90 + 1.5 * i + 4 * two for i in range(8)], "A"); s.mel("bass", at + 8, "A1:4", 104); s.mel("bass", at + 9, "A1:.75. r:3.25", 100)
    for i in range(8):
        ch("pno", at + i, PC_[i], ("O..o..oo.o..o.o.", "O.oo..o.O..o..oo", "O..oo..o.o..oo..", "O..o..o.oo.o..o.")[(i + two) % 4], 80 + i * 2.2)
        s.dr("kit", at + i, K=("O..x..O...O..x..", "O.....Ox.O......")[i % 2] if i < 7 else "O...O...O...O...", SS=("....o..-....o...", "....o..-.-..o..-")[i % 2] if i < 4 and not two else "................", S="................" if i < 4 and not two else (("....O..-.-..O...", "....O..-....O.-o")[i % 2] if i < 7 else "....O..oO.oooooo"), HC=("x.x-x.x.x.x-x.x.", "x.x.xxx.x.xx.x.x")[i % 2] if i < 7 and not two else "................", T3=("..x..x..x..x..x.", "..x..x.x........")[i % 2] if two else "................", T4="............x.xx" if i % 2 and i < 7 else "................")
        if two: ch("fc", at + i, PC_[i], "O_______________" if i < 4 else "O_____o__o______", 82 + 2 * i)
    ch("pno", at + 8, "A", "O_______________", 92); s.dr("kit", at + 8, C1="O...............", K="O...............")
pre(PR)
# ==================== サビ: 「雨って言ったのに」は、暗い空と かみなりだけ。「ふる」で、ぜんぶ鳴る ====================
CC = "Bm G A D D A G Bm Bm G A DF Em FSm G A".split(); C32 = [c for c in CC for _ in (0, 1)]      # 後ろの半分は、前の半分の 逆さまから始まる（ロ短・ト・イ・ニ → ニ・イ・ト・ロ短）
HT = [KD[0], {**KD[1], "O": "..x...x...x...x."}, KD[4], KD[3], KD[2], dict(K="O.....O.................", S="O.....................oo", T1="........o.o.............", T2="............o.o.........", T3="................o.o.....")]
HBL = [{**KD[(i * 5 + 2) % 6], "HC": "................", "RB": ("o..o..o.o..o..o.", "o.o..o..o.o..o..")[i % 2]} for i in range(0)] + [{**KD[a], "HC": "................", "RB": r} for a, r in ((0, "o..o..o.o..o..o."), (1, "o.o..o..o.o..o.."), (4, "o..o..o.o..o..o."), (3, "o..o..o.o..o...."), (2, "o.o..o..o.o..o.."), (5, "o..o..o.o..o..o."), (0, "o..o..o.o..o..o."))] + [FIL[3]]
RUN = [dict(K="O..x..x.O..x..x.", S="....O..=.=..O..=", O="..x...x...x...x."), dict(K="O.....xxO..x....", S="....O..=....O.=o", O="..x...x...x...x."), dict(K="O..O..O.O.......", S="O..O..O.O......."), dict(K="O...............", S="O..o.o..o.o.oooo"), dict(K="O..x..x...x..x..", S="....O..=.=..O...", O="..x...x...x...x."), dict(K="O.x...x.O..x..x.", S="....O.=.....O.=o", O="..x...x...x...x."), dict(K="O..x..O...x..x..", S="....O..=.=..O..=", O="..x...x...x...x."), dict(K="O..x..O.O.......", S="....O..o.oO.oooo", O="..x...x.........")]
FU = [dict(K="O..x..x.O.x..x..", S="....O..=.=..O..=", RD="x.x-x.x-x.x-x.x-"), dict(K="O.x...xxO..x..x.", S="....O.=.....O.=o", RD="x.x-x.x.x.x-x.x."), dict(K="O..x..x...x..xx.", S="....O..=.=..O..=", RD="x.x-x.x-x.x-x.x-"), dict(K="O.x..x..O.x..x..", S="....O..=....O.oo", RD="x.x-x.x.x......."), dict(K="O.....Ox..O..x..", S="...=....=..=..=.", RB="o..o..o.o..o..o."), dict(K="O..O..O...O..O..", S="......=....o.ooo", T3="..x..x..x......."), dict(K="O..O..O..O..O.O.", S="O..O..O..O..O.O."), dict(K="O...............", S="O...............", C1="O...............")]
HL, RL = [HA, HB, HC_, HD], [RA, RB, RC, RD]
def chorus(at, D, lo, pf, stops=(), cr=(), skip=2):      # D: 3小節めからの太鼓・lo: 低音の型（4小節ごと。h＝ゆったり r＝走る l＝のばす）・pf: 和音の型
    T_ = [(HL if lo[i // 8] == "h" else RL if lo[i // 8] == "r" else ["1:3+ 5:1", "1:1.75+ 5:.75 8:.75 a:.75"] * 2)[(i + i // 8) % 4] for i in range(32)]; T_[30], T_[31] = "1:.75+ 1:.75+ 1:.75+ 1:.75+ 1:.5+ 1:.5+", "1:1. r:3"
    for i in stops: T_[i] = "1:.75. 1:.75. 1:.5. r:2" if i == 18 else "1:.5. r:3.5"
    line("bass", at + skip, C32[skip:], T_[skip:], 100)
    for i in range(skip, 32):
        d = dict(D[i - skip]); d.update(C1="O...............") if i in cr else None; s.dr("kit", at + i, **d); c = C32[i]; k = pf[i // 8]; p = {"w": WP[(i + i // 8) % 6], "r": WR[(i + i // 8) % 4], "l": ("O_______________", "O______o___o____")[i % 2]}[k]; p = {18: "O__O__O_O_......", 19: "O..............."}[i] if i in stops and i in (18, 19) else "O..............." if i in stops else {30: "O__O__O__O__O_O_", 31: "O..............."}.get(i, p)
        ch("fc", at + i, c, p, 98 if k != "l" else 84); ch("pno", at + i, c, p.replace("_", ".") if k != "l" else p, 88)
s.comp("pno", C1, "B2,F#3,B3,D4", "O_______________", 74); s.mel("sub", C1, "B1:4", 92); s.mel("sub", C1 + 1, "B1:1.5 r:2.5", 92)
chorus(C1, HT + HBL + RUN + FU, "hhrr", "wwrw", (18, 19), (2, 8, 16, 24))
ANS = "F#5 . B5 F#6 . . B5 F#6 . B6 . F#6 B6 . . ."      # 「ふる」のあと、上がる2つの音で 答える
s.six("oj", C1 + 3, ANS, 100, 0, d=.26)
for b, c, k in ((C1 + 7, "D", 1), (C1 + 11, "A", 2), (C1 + 15, "Bm", 0), (C1 + 23, "D", 4), (C1 + 27, "D2", 2)): flips(b, c, 96, k, 1)
# ==================== サビのあと: 「あめ？ あめ！」 ====================
def post(at, end):
    L = [c for c in "D ED GmD A".split() for _ in (0, 1)]; line("bass", at, L, [LA, LD, LC, LT, LA, LB, LC, "1:.75+ 3:.25 5:.5 8:.5+ r:2"], 100); beat(at, [KD[0], KD[5], KD[4], KD[3], KD[2], KD[1], dict(K="O..x..O..x..O...", S="....=..=....=.=.", T3="..x..x..x..x..x."), FIL[2]], (0,))
    for i, c in enumerate(L): flips(at + i, c, 98, i // 2 + 1) if i % 2 == 0 else None; ch("fc", at + i, c, WP[(i + 1) % 6] if i < 7 else "O_.o_.O_........", 95); ch("pno", at + i, c, PB1[(i + 2) % 4] if i < 7 else "O..o..O.........", 86)
post(PO, False)
# ==================== 2番: 夜の川。ピアノの粒と、のびる低音。後ろの半分から、ドラムが入る ====================
AR = dict(D="D3 A3 D4 F#4 E4 D4 A3 F#3", Bm="B2 F#3 B3 D4 C#4 B3 F#3 D3", G="G2 D3 B3 D4 F#4 D4 B3 G3", GmD="D3 G3 Bb3 D4 G4 D4 Bb3 G3", ED="D3 B3 E4 G#4 B4 G#4 E4 B3", FS7="F#2 C#3 A#3 C#4 E4 C#4 A#3 F#3")
VC = "D D Bm Bm G G GmD GmD D D ED ED GmD GmD FS7 FS7".split(); PT = ("0..12..3.4..5.67", "0.1..23..4.5..6.", "0..1..2.34..5..6", "012.345.6.7.")      # 最後の1つは、3連符
for i, c in enumerate(VC): N = AR[c].split(); p = PT[i % 4]; s.six("pno", V2 + i, " ".join("." if x == "." else N[int(x)] for x in p), 72 + i * 1.2, 12, d=.7, step=4 / len(p)) if len(p) == 12 else s.six("pno", V2 + i, " ".join("." if x == "." else N[int(x)] for x in p), 72 + i * 1.2, 12, d=.7)
line("bass", V2, VC, ["1:2.75+ 5:.25 1:1", "1:1.75+ 5:.75 3:.75 a:.75", "1:2.5+ 5:.75 8:.75", "1:1.75 3:.25 5:1.25 a:.75", "1:2.75+ 5:.25 8:1", "1:1.5+ 7:.75 5:.75 a:1", "1:2.5+ 5:.75 3:.75", "1:1.25 8:.25 7:.5 5:2/3 3:2/3 a:2/3", HA, HB, HC_, HD, HA, HB, "1:1.75+ 5:.25 8:1.25 5:.75", LE], [84 + i for i in range(16)], "Em")
for i in range(8, 16): s.dr("kit", V2 + i, **[dict(K="O..x..O...O..x..", SS="....o..=.=..o...", RD="x..-..x.x..-..x."), dict(K="..O..x..O.......", SS="....o..=....o.=.", RD="x.x..-..x.x..-..")][i % 2] if i < 14 else [dict(K="O...............", C1="O..............."), dict(K="O.....O.....O.....O.....", S="............oooooooooooo", T4="..o.o.o.o.o.............")][i - 14])
pre(P2, True)
# ==================== 2回めのサビ: 1回めと、走る所・ゆったりの所を 入れかえる ====================
s.comp("pno", C2, "D3,A3,D4,F#4", "O______o__o___o_", 70); s.comp("pno", C2 + 1, "D3,A3,D4,F#4", "O__o__..........", 78); s.mel("sub", C2, "D2:4", 92); s.mel("sub", C2 + 1, "D2:1.5 r:2.5", 92)
chorus(C2, [RUN[0], RUN[1], RUN[4], RUN[5], RUN[6], RUN[7]] + HBL[:6] + [dict(K="O...............", S="O..............."), dict(S="............oooooooooooo", T2="......o.o.o.............")] + RUN + FU, "rhrr", "rwrw", (14, 18, 19), (2, 8, 14, 16, 24))
s.six("oj", C2 + 3, "F#6 . B5 F#5 . . F#6 B5 . F#5 . B5 B4 . . .", 98, 0, d=.26)
for b, c, k in ((C2 + 7, "D", 2), (C2 + 11, "A", 4), (C2 + 23, "D", 0), (C2 + 27, "D2", 1)): flips(b, c, 98, k, 1)
# ==================== 時よ止まれ: 変ロ長調へ。時計は4分、ピアノは「2拍に3つ」。かみ合わない2つの速さ ====================
BC = "Bb Bb Gm Gm Eb Eb F F Bm Bm A A G A".split()
BA_ = dict(Bb="Bb2 F3 D4 A4 F4 D4", Gm="G2 D3 Bb3 F4 D4 Bb3", Eb="Eb2 Bb2 G3 D4 Bb3 G3", F="F2 C3 A3 G4 C4 A3", Bm="B2 F#3 D4 A4 F#4 D4", A="A2 E3 C#4 B4 E4 C#4", G="G2 D3 B3 F#4 D4 B3")
for i, c in enumerate(BC):
    b = BR + i; s.six("pno", b, BA_[c] if i < 8 or i % 2 == 0 else " ".join(x for y in zip(BA_[c].split(), BA_[c].split()[::-1]) for x in y), 76 + i * 2, 0, d=1.1 if i < 8 or i % 2 == 0 else .6, step=2 / 3 if i < 8 or i % 2 == 0 else 1 / 3); ch("pno", b, c, ("O_______________", "......O____o____")[i % 2] if i < 8 else ("O_____O____O____", "O__O__O__O__O_O_")[i % 2] if i < 12 else "O__O__O__O__O_O_", 76 + 2 * i)
line("bass", BR, BC, ["1:4", "1:2.75 5:1.25", "1:4", "1:2.5 5:.75 a:.75", "1:4", "1:2.75 3:.5 5:.75", "1:3.25 1:.75", "1:1.75 5:.75 8:.75 a:.75", "1:1.75+ 1:.25 1:2", "1:1.75+ 1:.25 5:.75 1:.75 a:.5", "1:1.5+ 1:.5 8:1.25 1:.75", "1:.75+ 1:.75 1:.5 3:.75 5:.75 8:.5", "1:.75+ 1:.25 1:.75+ 1:.25 1:.75+ 1:.25 1:.75+ 1:.25", "1:1/3+ 1:1/3 1:1/3 1:1/3+ 1:1/3 1:1/3 5:1/3+ 5:1/3 5:1/3 8:1/3+ 8:1/3 8:1/3"], [82 + 1.8 * i for i in range(14)], "D")
for i, d in enumerate((dict(T4="O.......x..x....", C2="O..............."), dict(T4="O.......x..x..xx"), dict(K="O.......O..x....", T4="O...x..xO...x..x"), dict(K="O.......O..x....", T4="O..x..x.O..x.xxx"), dict(K="O..x..O..x..O...", T3="x.xxx.xxx.xxx.xx", S="....o..=.=..o..o"), dict(K="O.....O.....O.....O.....", S="OooOooOooOooOooOoooooooo"))): s.dr("kit", BR + 8 + i, **d)
s.hit("kit", ST * 4, "K", 110); s.hit("kit", ST * 4, "S", 104); s.add("bass", ST * 4, .4, n2m("D2"), 104); [s.add("pno", ST * 4, .4, n2m(x), 96) for x in "D3 F#4 A4 D5 F#5".split()]
# ==================== 最後のサビ。「好きって言ったら」は、ピアノ1つだけ。「好きだった」の「た」で、ぜんぶ鳴る ====================
s.comp("pno", C3, "B2,F#3,B3,D4", "O_______________", 70)
SOFT = [dict(K="O.......O..x....", RD="x..-..x.x..-..x.") if i % 2 == 0 else dict(K="O......x..O..x..", SS="........o..=..=.", RD="x.x..-..x.x..-..") for i in range(6)] + [dict(K="O..x..O..x..O...", T4="x.xxx.xxx.xxx.xx", RD="x..-..x.x..-..x."), dict(K="O.....O.....O.....O.....", S="O..ooO..ooO.oooooooooooo")]
chorus(C3, HT + [RUN[0], RUN[1], RUN[4], RUN[5], RUN[6], RUN[5], RUN[4], RUN[7]] + SOFT + [FU[0], FU[1], FU[2], FU[3], RUN[4], RUN[5], FU[6], FU[7]], "hrlr", "wrlr", (), (2, 8, 16, 24))
s.six("oj", C3 + 3, ANS, 104, 0, d=.26)
for b, c, k in ((C3 + 7, "D", 1), (C3 + 11, "A", 2), (C3 + 15, "Bm", 4), (C3 + 27, "D2", 0)): flips(b, c, 98, k, 1)
for i, c, k in ((24, "Em", 0), (28, "G", 2)): flips(C3 + i, c, 84, k)
# ==================== おわり: 「すき？ すき！」 ====================
post(CO, True)
e = CO + 8; s.hit("kit", e * 4, "K", 120); s.hit("kit", e * 4, "C1", 112); s.add("bass", e * 4, 3.0, n2m("D2"), 108); s.add("pno", e * 4, 3.5, n2m("D3"), 90); [s.add("pno", e * 4 + .01 * i, 3.5, n2m(x), 92) for i, x in enumerate("A3 D4 F#4 A4 E5".split())]; [s.add("fc", e * 4, 2.5, n2m(x), 92) for x in V["D"].split(",")]
if __name__ == "__main__": s.render(sys.argv[1:] or None); print("長さ", round(s.dur, 2))
