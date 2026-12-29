#!/usr/bin/env python3
# 「額縁の外へ」（仮）の、生のバンド（プロ音源: ドラム・ベース・歪みギター左右・ピアノ・リードギター）。絵の外（サビと合間）だけで鳴る。混ぜるのは s4_01_gakubuchi.py
# 使い方: python3 s4_01_band.py        → /tmp/s4b/stems/*.flac（変えていないパートは、前の音を使う）
import sys, os; _H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(_H, "../../.."); sys.path[:0] = [ROOT + "/tools/prosound", ROOT + "/tools/composer"]
from songkit import *
VA, PR, BK, CO, IL, END = 8, 24, 32, 33, 49, 57; TR = -2      # 楽譜は変ロ長調で書いて、2つ下げて鳴らす（変イ長調）
s = Song(148, END, "/tmp/s4b", pre=1, tail=3.0, seed=401)
s.use("kit", int(os.environ.get("KIT", 20))); s.use("bass", 23); s.use("bsv", 24); s.use("pno", 62, rc=dict(most=.9, bright=3.0)); s.use("pns", 63); s.use("gl", "wallL"); s.use("gr", "wallR"); s.use("ld", "leadR"); s.use("ld2", "leadL")
# ---- この曲の模様（絵の壁紙）: 3つの音を、決まったリズムで、ずっと回す。x.xx.x.xx.xx.xx.
HIT = [0, 2, 3, 5, 7, 8, 10, 11, 13, 14]; LEN = [2, 1, 2, 2, 1, 2, 1, 2, 1, 2]
def riff(k0=0, notes=("A", "Bb", "D")): return [(q, l, notes[(i + k0) % 3]) for i, (q, l) in enumerate(zip(HIT, LEN))]
R1, R2A, R2B = ("A", "Bb", "D"), ("Ab", "Bb", "Eb"), ("Ab", "Bb", "Db")
# ==================== Aメロ・Bメロ（絵の中）: 短く切ったベースだけ ====================
VB = {"Eb": "Eb2:.5. r:.25 Eb2:.25. r:.5 Eb2:.5. r:.5 Bb1:.5. D2:.5. r:.5", "Eb2": "Eb2:.5. r:.25 Eb2:.25. r:.5 F2:.5. r:.5 D2:.5. C2:.5. r:.5", "G": "G1:.5. r:.25 G1:.25. r:.5 G1:.5. r:.5 D2:.5. F2:.5. r:.5", "G2": "G1:.5. r:.25 G1:.25. r:.5 Bb1:.5. r:.5 A1:.5. D2:.5. r:.5"}
for b in range(4, 8): s.mel("bsv", b, VB[("Eb", "Eb2", "G", "G2")[b % 4]], 92, TR)
for b in range(VA, PR): i = b - VA; s.mel("bsv", b, VB[("Eb", "Eb2", "G", "G2")[i % 4]] if i < 15 else "G1:.5. r:3.5", 94 + (i >= 8) * 3, TR)
PB = ["C2:1.5+ C2:.5 G2:.75 C2:.75. Eb2:.5", "C2:1.5+ C2:.5 Bb1:.75 C2:.75. C#2:.5", "D2:1.5+ D2:.5 A2:.75 D2:.75. F2:.5", "D2:1.5+ D2:.5 C2:.75 D2:.75. D2:.5", "Eb2:1+ Eb2:.5 Eb2:.5 Bb2:.5 Eb2:.5+ Eb2:.5 E2:.5", "Eb2:1+ Eb2:.5 Eb2:.5 D3:.5 Bb2:.5+ Eb2:.5 E2:.5", "F2:.5+ F2:.5 F2:.5 F2:.5 F2:.5+ F2:.5 F2:.5 F2:.5", "F2:.5+ F2:.5 F2:.5 F2:.25. r:2.25"]
for i, x in enumerate(PB): s.mel("bass", PR + i, x, 90 + i * 2, TR)
# 男の子が話しかけると、外の音（ほんとうのピアノ）が、遠くから聞こえてくる
for i, (n, v) in enumerate((("C3 G3 Bb3 Eb4 D4 Bb3 G3 Bb3", 62), ("C3 G3 Bb3 Eb4 F4 Eb4 Bb3 G3", 64), ("D3 A3 C4 F4 E4 C4 A3 C4", 68), ("D3 A3 C4 F4 A4 F4 C4 A3", 70), ("Eb3 Bb3 D4 G4 F4 D4 Bb3 D4", 76), ("Eb3 Bb3 D4 G4 Bb4 G4 D4 Bb3", 78), ("F3 C4 G4 Bb4 C5 Bb4 G4 C4", 84))): [s.add("pns", (PR + i) * 4 + k * .5 + s.R("pns", i, k).normal(0, .008), 1.6 if k else 3.8, n2m(x) + TR, v - (0 if k in (0, 4) else 9)) for k, x in enumerate(n.split())]
s.add("pns", (PR + 7) * 4, 1.4, n2m("F2") + TR, 88); [s.add("pns", (PR + 7) * 4 + .01 * k, 1.4, n2m(x) + TR, 82) for k, x in enumerate("F3 C4 A4 C5 F5".split())]
# ==================== サビ（絵の外） ====================
CB = ["Eb2:.75+ Eb2:.25 Eb2:.5 Eb2:.75+ Bb2:.25 Eb3:.5 F2:.5 F#2:.5", "G2:.75+ G2:.25 G2:.5 G2:.75+ D3:.25 F3:.5 D3:.5 G2:.5", "Ab1:.75+ Ab1:.25 Ab2:.5 Ab1:.75+ Eb2:.25 Ab2:.5 Bb2:.5 C3:.5", R1, "Eb2:.5+ Eb2:.25 Eb2:.25 Eb3:.5 D3:.5 Eb2:.5+ Bb2:.5 F2:.5 F#2:.5", "G2:.75+ G2:.25 F2:.5 G2:.5+ Bb2:.5 D3:.5 D2:.5 G2:.5", "Gb2:1.5+ Gb2:.5 Db3:.5+ Gb2:.5 Ab2:.5 Bb2:.5", R2A,
      "Eb2:.75+ Eb2:.25 Eb2:.5 Eb2:.75+ Bb2:.25 Eb3:.5 Eb2:.5 E2:.5", "F2:.75+ F2:.25 F2:.5 F2:.75+ C3:.25 F3:.5 F2:.5 F#2:.5", "G2:.75+ G2:.25 G2:.5 G2:.5+ D3:.5 F3:.5 D3:.5 G2:.5", "Db2:.75+ Db2:.25 Db3:.5 Db2:.75+ Ab2:.25 Db3:.5 Eb3:.5 F3:.5", "Eb2:.75+ Eb2:.25 Eb3:.5 Eb2:.75+ Bb2:.25 Gb2:.5 Eb2:.5 E2:.5", "F2:.5+ F2:.5 F2:.5 F2:.5+ F2:.5 F2:.5+ A2:.5 C3:.5", "Bb1:.75+ Bb1:.25 Bb2:.5 Bb1:.75+ F2:.25 Bb2:.5 A2:.5 G2:.5", R1]
def uni(b, N, o, st, v=104, k0=0, tr=TR):
    for q, l, n in riff(k0, N): s.add(st, b * 4 + q / 4 + s.R(st, b, q).normal(0, .003), l / 4 * .8, n2m(n + str(o)) + tr, v + (8 if n == N[2] else 0) - (4 if l == 1 else 0))
def bassline(at, L):
    for i, x in enumerate(L): s.mel("bass", at + i, x, 100, TR) if isinstance(x, str) else uni(at + i, x, 2 if x is R1 else 2, "bass", 108)
bassline(CO, CB)
# ドラム: 歌のある所は、はねるロック。歌のすき間（3・7・15）は、模様のとおりにたたく（低い音＝キック、まん中＝タム、高い音＝スネア）
UN = dict(K="O....O....O...O.", S="...O....O....O..", T2="..o....o...o....", C1="O...............")
DR = [dict(K="O..x..x...x.....", S="....O.......O..-", HC="x.x.x...x.x.x...", O="......x.......x.", C1="O..............."), dict(K="O..x..x...x...x.", S="....O..-....O...", HC="x.x.x.x.x.x.x.x."), dict(K="O.....x.O.x.....", S="....O....-..O..-", HC="x.x.x.x.x.x.x.x."), UN,
      dict(K="O..x..x...x.....", S="....O.......O.-.", HC="x.x.x...x.x.x...", O="......x.......x.", C2="O..............."), dict(K="O..x....O.x...x.", S="....O..-.-..O...", HC="x.x.x.x.x.x.x.x."), dict(K="O.........x.....", S="........O.......", RB="o...o...o...o...", C1="O..............."), UN,
      dict(K="O..x..x.O.x..x..", S="....O.......O...", RD="x.x.x.x.x.x.x.x.", C1="O..............."), dict(K="O..x..x.O.x...x.", S="....O..-....O..-", RD="x.x.x.x.x.x.x.x."), dict(K="O..x..x...x..x..", S="....O....-..O...", RD="x.x.x.x.x.x.x.x."), dict(K="O.....x.O..x..x.", S="....O..-....O.o.", RD="x.x.x.x.x.x.x...", C2="..............x."),
      dict(K="O..x..x...x..x..", S="....O.......O..-", RD="x.x.x.x.x.x.x.x.", C2="O..............."), dict(K="O.x.O.x.x.x.x.x.", S="....O...o.o.O.OO", HC="x.x.x.x........."), dict(K="O..x..x.x...x...", S="....O..-....O...", RD="x.x.x.x.x.x.x.x.", C1="O..............."), UN]
for i, d in enumerate(DR): s.dr("kit", CO + i, **d)
# 歪みギター（左右で別の弾き方）: のばす和音に、くいを入れる。すき間は、模様を低い弦で
SHL = dict(Eb="x466xx", Gm="133xxx", Ab="246xxx", Bb="466xxx", Gb="024xxx", F="x688xx", Db="x246xx", Ebm="x466xx"); SHR = dict(Eb="x4656x", Gm="x8-10-10-9-x" if False else "133111", Ab="244222", Bb="466544", Gb="024100", F="x68886", Db="x24422", Ebm="x46654")
CC = "Eb Gm Ab Bb Eb Gm Gb Ab Eb F Gm Db Ebm F Bb Bb".split(); PL = ["D..d..D...d.D.d.", "D..d..D...d...d.", "D.....D.D.d.....", None, "D..d..D...d.D.d.", "D..d....D.d...d.", "D.........D.....", None, "D..d..D.D.d..d..", "D..d..D.D.d...d.", "D..d..D...d..d..", "D.....D.D..d..d.", "D..d..D...d..d..", "D.d.D.d.D.d.D.d.", "D..d..D.D...D...", None]
PR_ = ["D.......D.......", "D.......D...d...", "D.......D.......", None, "D.......D.......", "D.......D.....d.", "D...............", None, "D...d...D...d...", "D...d...D...d...", "D...d...D...d...", "D.......D.......", "D...d...D...d...", "D.d.D.d.D.d.D.d.", "D.......D.......", None]
gl, gr = s.gtr("gl", 41), s.gtr("gr", 42)
def lowriff(g, b, x, v=108):      # 模様（2つ下げた高さ）: ト・変イ・ハ（6弦3・6弦4・5弦3）／変ト・変イ・変ニ（6弦2・6弦4・5弦4）
    F_ = {"A": (6, 3), "Bb": (6, 4), "D": (5, 3)} if x is R1 else {"Ab": (6, 2), "Bb": (6, 4), "Eb": (5, 4)}
    for q, l, n in riff(0, x): k, f = F_[n]; g.note(b * 4 + q / 4, l / 4 * .82, k, f, v + (6 if n == x[2] else 0)); (g.note(b * 4 + q / 4 + .004, l / 4 * .82, k - 1, f + 2, v - 8) if n == x[2] else None)
def walls(at, C, L, R, U):
    for i, c in enumerate(C):
        if L[i]: gl.pat(at + i, SHL[c], L[i], 104, .97, .012); gr.pat(at + i, SHR[c], R[i], 96, .98, .016)
        else: lowriff(gl, at + i, U[i]); lowriff(gr, at + i, U[i], 102)
walls(CO, CC, PL, PR_, CB)
# ピアノ: はじける和音（余韻まで切る）。すき間は、模様をオクターブで
PV = dict(Eb="Bb3,D4,G4", Gm="Bb3,D4,F4", Ab="Bb3,C4,Eb4", Bb="Bb3,D4,F4", Gb="Bb3,Db4,F4", F="A3,C4,F4", Db="Ab3,Db4,Eb4", Ebm="Bb3,Db4,Gb4"); PP = ["O..o..O...o.o.o.", "O..o..O...o...o.", "..O...o.O.o...o.", None, "O..o..O...o.o.o.", "O..o....O.o.o...", "O___....O___....", None, "O..o..O.O.o..o..", "O..o..O.O.o...o.", "O..o..O...o..o..", "..O...o.O..o..o.", "O..o..O...o..o..", "O.o.O.o.O.o.O.o.", "O..o..O.O...O...", None]
def piano(at, C, P_, U):
    for i, c in enumerate(C):
        if P_[i]: s.comp("pno", at + i, PV[c], P_[i], 92, TR); s.comp("pno", at + i, [n2m(PV[c].split(",")[-1]) + 12, n2m(PV[c].split(",")[1]) + 12], P_[i].replace("o", "-"), 84, TR)
        else: uni(at + i, U[i], 4, "pno", 100); uni(at + i, U[i], 5, "pno", 96)
piano(CO, CC, PP, CB)
# ==================== 合間: 走る。歌の「はしれ」（1オクターブ跳ぶ形）を、リードギターが 引きつぐ ====================
IC = "Eb F Gm Db Eb F Gb Ab".split()
IB = ["Eb2:.75+ Eb2:.25 Eb2:.5 Eb2:.75+ Bb2:.25 Eb3:.5 Eb2:.5 E2:.5", "F2:.75+ F2:.25 F2:.5 F2:.75+ C3:.25 F3:.5 F2:.5 F#2:.5", "G2:.75+ G2:.25 G2:.5 G2:.5+ D3:.5 F3:.5 D3:.5 G2:.5", "Db2:.75+ Db2:.25 Db3:.5 Db2:.75+ Ab2:.25 Db3:.5 C3:.5 Ab2:.5", "Eb2:.5+ Eb3:.5 Eb2:.5 Eb3:.5 Eb2:.5+ D3:.5 Bb2:.5 E2:.5", "F2:.5+ F3:.5 F2:.5 F3:.5 F2:.5+ C3:.5 A2:.5 F2:.5", "Gb2:1.5+ Gb2:.5 Db3:.5+ Bb2:.5 Ab2:.5 Gb2:.5", R2A]
bassline(IL, IB)
ID = [DR[8], DR[9], DR[10], DR[11], dict(K="O.x...x.O.x...x.", S="....O.......O...", O="..x...x...x...x.", C1="O..............."), dict(K="O.x...x.O.x...x.", S="....O..-....O.oo", O="..x...x...x....."), dict(K="O.........x.....", S="........O..-....", RB="o...o...o...o...", C2="O..............."), UN]
for i, d in enumerate(ID): s.dr("kit", IL + i, **d)
walls(IL, IC, ["D..d..D.D.d..d..", "D..d..D.D.d...d.", "D..d..D...d..d..", "D.....D.D..d..d.", "D.d.D.d.D.d.D.d.", "D.d.D.d.D.d.D.d.", "D.........D.....", None], ["D...d...D...d...", "D...d...D...d...", "D...d...D...d...", "D.......D.......", "D...d...D...d...", "D...d...D...d...", "D...............", None], IB)
piano(IL, IC, ["O..o..O.O.o..o..", "O..o..O.O.o...o.", "O..o..O...o..o..", "..O...o.O..o..o.", "O.o.O.o.O.o.O.o.", "O.o.O.o.O.o.O.o.", "O___....O___....", None], IB)
LEAD = "F4:.5 F5:.75+ D5:.75 r:.25 G4:.5 G5:1.25+ | F5:.5 C5:.5 D5:.5 F5:.5 A5:1+ G5:.5 F5:.5 | D5:.75+ Bb4:.25 D5:.5 F5:.5 G5:1.25+ r:.25 Bb4:.25 D5:.25 | Eb5:.75+ Db5:.75 Ab4:.5 Eb5:.75+ Db5:.75 F5:.5 | G5:.5+ G4:.5 G5:.5 F5:.5 D5:.5 Bb4:.5 F5:1 | A5:.5+ A4:.5 A5:.5 G5:.5 F5:.5 C5:.5 G5:1 | Bb5:1.5+ Ab5:.5 F5:.5 Db5:.5 Bb4:.5 Db5:.5 | r:4"
def lead(st, at, txt, v=100, tr=TR, seed=7):      # 弦は、高さから選ぶ（1〜3弦）。跳ぶ所は、すべらせない。長い音の頭だけ、下から2フレット すべって入る
    g = s.gtr(st, seed); t = at * 4.0
    for k in txt.replace("|", " ").split():
        n, d = k.split(":"); a = "+" in d; d = float(d.rstrip("+"))
        if n != "r": p = n2m(n) + tr; q = next((i for i in (3, 2, 1) if 5 <= p - G().TU[i] <= 14), 1); g.note(t, d * .97, q, p - G().TU[q], v + (8 if a else 0), 2 if a and d >= 1 else 0, .09 if a and d >= 1 else 0)
        t += d
lead("ld", IL, LEAD); lead("ld2", IL, LEAD, 92, TR - 12 if False else TR, 9)
if os.environ.get("ONE"):      # 1番だけの版の、終わりの一打
    s.hit("kit", END * 4, "K", 124); s.hit("kit", END * 4, "C1", 118); s.hit("kit", END * 4, "S", 100); s.add("bass", END * 4, 5.0, n2m("Eb2") + TR, 112); [s.add("pns", END * 4 + .01 * i, 5.0, n2m(x) + TR, 92) for i, x in enumerate("Eb3 Bb3 D4 G4 A4 D5".split())]; gl.strum(END * 4, 5.0, "x466xx", "D", 104, .012); gr.strum(END * 4, 5.0, "x4656x", "D", 96, .016)
if __name__ == "__main__": s.render(sys.argv[1:] or None); print("頭", round(s.t0, 4), "長さ", round(s.dur, 2))
