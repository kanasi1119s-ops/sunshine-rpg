#!/usr/bin/env python3
# 「夜明け泥棒」（仮）— 重音テト（クリア）。136・ニ長調／ロ短調。芯は旭さんの曲1（右手と左手）。152小節・約4分30秒
# 物語: 好きな人とはなれたくなくて、夜明けを盗んでしまう。かばんの中にしまいこんで、ずっと夜の街で、二人で遊ぶ。
#   でも、暗くて、きみの顔が見えない。夜明けがかばんからこぼれだす。空のはしまで走って、「朝が来ても、いなくならないよ」と言われて、夜明けを返す。さいごに「おはよう」を言う
# 形: 前奏8（いきなり全員 → 止まって、時計と歌だけ → もう一度）→ A 16 → B 8 → サビ 16 → 明かりが1つずつ消えるように、楽器がいなくなる 6
#   → A2 16（はずむ → だんだん暗く）→ B2 8 → サビ2 16 → 走る 16 → 立ち止まる 10 → 返す 24（1音上げて、曲1のもとの調。楽器が1つずつ、もどる）→ 朝 8
# この曲だけの所:
#   ・Aメロは、7拍ずつの句（16分で28個）。小節の線から、少しずつずれていく。サビの合いことばは、4拍きっちり「タタタン・タタタン・タタタン」
#   ・夜明けをしまいこむと（A の終わり）、伴奏から、明るい音が消える。B では、かばんのすきまから、小さな光（鈴）だけが、もれる
#   ・止まる所で、時計だけが「チク・タク」と鳴る
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s1_01_core import *
VA, PR, CO, GO, VB, PB, CB, RN, TK, CC3, FN, END = 8, 24, 32, 48, 54, 70, 78, 94, 110, 120, 144, 152
s = Song(136, END, tail=2.2); F_ = Full(s, "/tmp/s1a"); T = Teto(); t = s.t; q16 = s.b / 4; B = Part(s); P, R = B.P, B.R
VC = "C Bm C Bm G F#m Em A C Bm C Bm G Em A A".split(); PC_ = "Em Em F#m F#m G G A A".split(); CC = "G Bm C F#m Em F#m G A G Bm C F#m Em A G D".split()
def riff(b, src, cs, g=0.0, fin=False):      # 合間の鍵盤: 曲1の右手と左手（半小節ごとの和音）
    for i, c in enumerate(cs): a, z = i * 8, i * 8 + (6 if fin and i else 8); B.rh("rh", b, src, c, g=g, a=a, z=z); B.lh("lh", b, src, c, g=g, a=a, z=z); P("pad", wide(CH[c][2], (z - a) * q16, .9, "saw_keys", 8, 60), t(b, a), g)
# ==================== 歌（題材の案1「夜明け泥棒」: 好きな人とはなれたくなくて、夜明けを盗んでしまう） ====================
L = lambda b, w, p_, k, fl={}, e=2.6: LP(s, b, w, p_, k, fl, e, gap=6)
HQ = [-1, 1, 2, 4, 5, 6, 8, 9, 10, 14, 16, 18, 20, 22, 24]
def hook(b, w="あ さ な ん て い ら な い き み が い れ ば"): return L(b, w, "D5 D5 B4 D5 D5 B4 A4 A4 F#4 E4 F#4 A4 B4 B4 D5", HQ, {0: "!", 3: "!", 6: "!", 14: "/v"}, 6)
W7 = lambda k: VA * 16 + k     # Aメロ: 7拍（16分で28個）ずつの句。小節の線とは、ずれていく
def ph(k, w, p_, st_, fl={}, e=3.4): return L(0, w, p_, [W7(k) + x for x in st_], fl, e)
A1 = ph(0, "か え り み ち わ", "B3 B3 D4 B3 E4 D4", [0, 1, 2, 4, 6, 8]) + ph(14, "い つ も み じ か い", "B3 B3 D4 E4 F#4 E4 D4", [0, 1, 2, 4, 6, 8, 10]) \
   + ph(28, "しゃ べ り た り な い", "B3 B3 D4 E4 E4 F#4 E4", [0, 1, 2, 4, 5, 6, 8]) + ph(42, "よ る の お わ り に", "D4 D4 E4 F#4 A4 F#4 E4", [0, 1, 2, 4, 6, 8, 10]) \
   + ph(56, "ひ が し の そ ら が", "F#4 F#4 A4 F#4 A4 B4 A4", [0, 1, 2, 4, 6, 7, 8]) + ph(70, "し ろ く な る こ ろ", "F#4 F#4 A4 F#4 E4 D4 E4", [0, 1, 2, 4, 6, 8, 10]) \
   + ph(84, "き み が く ち び る", "E4 E4 F#4 A4 B4 A4 F#4", [0, 1, 2, 4, 5, 6, 8]) + ph(98, "ひ ら く ま え に", "E4 F#4 A4 B4 D5 B4", [0, 1, 2, 4, 6, 8], {4: "/"}, 7)
A2 = ph(130, "せ の び お し て", "D4 D4 F#4 E4 F#4 A4", [0, 1, 2, 4, 6, 8]) + ph(144, "て お の ば し て", "F#4 F#4 A4 B4 A4 F#4", [0, 1, 2, 4, 6, 8]) \
   + ph(156, "そ ら の は し か ら", "B4 B4 A4 B4 D5 B4 A4", [0, 1, 2, 4, 5, 6, 8]) + ph(170, "つ ま み あ げ て", "F#4 F#4 A4 B4 A4 F#4", [0, 1, 2, 4, 6, 8]) \
   + ph(184, "の ぼ る ま え の", "E4 E4 F#4 A4 F#4 E4", [0, 1, 2, 4, 6, 8]) + ph(198, "ち い さ な あ さ お", "D4 D4 E4 F#4 A4 B4 A4", [0, 1, 2, 4, 6, 7, 8]) \
   + ph(212, "か ば ん の な か に", "B4 B4 D5 B4 A4 F#4 A4", [0, 1, 2, 4, 6, 7, 8]) + ph(226, "し ま い こ ん だ", "A4 B4 B4 C#5 D5 E5", [0, 2, 3, 4, 6, 8], {5: "/"}, 14)
P1 = L(PR, "に わ と り も め お と じ て", "E4 E4 G4 B4 G4 B4 B4 A4 G4 F#4", [0, 2, 3, 4, 6, 10, 11, 12, 14, 16], {}, 7) + L(PR + 2, "し ん ご お も い ろ お わ す れ", "F#4 F#4 A4 C#5 A4 C#5 C#5 B4 A4 A4 B4", [0, 2, 3, 4, 6, 10, 12, 13, 16, 18, 20], {}, 6) \
   + L(PR + 4, "ま ち じゅ お が ね む る あ い だ", "B4 B4 D5 D5 B4 D5 D5 C#5 B4 C#5 D5", [0, 2, 3, 4, 6, 10, 11, 12, 16, 18, 20], {}, 6) + L(PR + 6, "ふ た り だ け お き て い よ お よ", "D5 D5 E5 E5 D5 E5 E5 D5 C#5 D5 E5 E5", [0, 2, 3, 4, 6, 8, 10, 12, 16, 18, 20, 22], {10: "/"}, 6)
AW, AK = "よ あ け お か く し た", [0, 2, 4, 6, 10, 12, 13, 14]
def ans(b, w=AW, k=AK, p_="E5 D5 B4 A4 D5 E5 D5 B4", e=8): return L(b, w, p_, k, {0: "/!", len(k) - 1: "v"}, e)      # こたえ（「よあけ」は、8分より速いと聞き取れない）
C1 = hook(CO) + ans(CO + 2) + L(CO + 4, "あ け な い よ る お ひ と つ く だ さ い", "D5 D5 E5 F#5 F#5 G5 F#5 D5 D5 E5 E5 F#5 E5 D5", [0, 2, 4, 6, 10, 12, 14, 32, 34, 36, 40, 42, 44, 48], {3: "/", 6: "v", 13: "v"}, 12) \
   + hook(CO + 8) + ans(CO + 10, "こ の よ る わ わ た さ な い", [0, 1, 2, 4, 6, 10, 12, 13, 14, 16], "D5 D5 E5 D5 B4 D5 D5 E5 D5 B4") + L(CO + 12, "さ よ な ら わ ま だ い わ な い で", "B4 B4 D5 F#5 E5 D5 E5 F#5 F#5 G5 E5 D5", [0, 2, 4, 6, 12, 14, 16, 32, 34, 36, 40, 44], {3: "/", 6: "v", 11: "v"}, 18)
IN = hook(2) + ans(6, p_="E5 D5 B4 A4 D5 E5 D5 B4"); M1 = L(GO + 3, "ほ ら ふ た り き り", "F#4 E4 D4 D4 E4 F#4 D4", [4, 6, 12, 14, 15, 16, 18], {}, 9)
# ---- 2番: 百回めの、おなじ夜。楽しいはずなのに、暗くて、きみの顔が見えない
pb = lambda k, w, p_, st_, fl={}, e=3.4: ph((VB - VA) * 16 + k, w, p_, st_, fl, e)
B1 = pb(0, "ひゃ く か い め の", "B3 B3 D4 B3 E4 D4", [0, 1, 2, 4, 6, 8]) + pb(14, "お な じ よ る お", "B3 D4 E4 F#4 E4 D4", [0, 1, 2, 4, 6, 8]) + pb(28, "う た い な が ら", "B3 D4 E4 E4 F#4 E4", [0, 1, 2, 4, 6, 8]) + pb(42, "あ る い て い く", "D4 E4 F#4 A4 F#4 E4", [0, 1, 2, 4, 6, 8]) \
   + pb(56, "つ き わ あ く び お", "F#4 F#4 A4 F#4 A4 B4 A4", [0, 1, 2, 4, 6, 7, 8]) + pb(70, "か み こ ろ し", "F#4 F#4 A4 F#4 E4", [0, 1, 2, 4, 6]) + pb(84, "ほ し わ つ か れ て", "E4 E4 F#4 A4 B4 A4 F#4", [0, 1, 2, 4, 5, 6, 8]) + pb(98, "お ち て き た", "B4 B4 D5 B4 A4", [0, 2, 4, 6, 8], {4: "v"}, 7)
B2 = pb(130, "は な わ ひ ら く の お", "D4 D4 F#4 E4 F#4 A4 F#4 E4", [0, 1, 2, 4, 5, 6, 8, 10]) + pb(144, "わ す れ", "F#4 A4 F#4", [0, 2, 4], {}, 6) + pb(156, "ぱ ん の に お い が", "B4 B4 A4 B4 D5 B4 A4", [0, 1, 2, 4, 5, 6, 8]) + pb(170, "き え た ま ち で", "F#4 F#4 A4 B4 A4 F#4", [0, 1, 2, 4, 6, 8]) \
   + pb(184, "と な り に い る", "E4 E4 F#4 A4 F#4 E4", [0, 1, 2, 4, 6, 8]) + pb(198, "き み の か お が", "D4 E4 F#4 A4 B4 A4", [0, 2, 4, 6, 8, 10]) + pb(212, "く ら く て", "B4 B4 D5 B4", [0, 2, 4, 6]) + pb(226, "み え な い", "B4 A4 F#4 E4", [0, 4, 6, 8], {3: "v"}, 12)
P2 = L(PB, "か ば ん の そ こ で あ さ が さ わ ぐ", "E4 E4 G4 B4 G4 G4 F#4 B4 B4 A4 G4 F#4 G4", [0, 1, 2, 4, 5, 6, 8, 12, 13, 14, 16, 18, 20], {}, 6) + L(PB + 2, "お お ち に か え る じ か ん だ と", "F#4 F#4 A4 C#5 A4 A4 A4 C#5 C#5 B4 A4 B4", [0, 1, 2, 4, 5, 6, 8, 12, 13, 14, 16, 18], {}, 7) \
   + L(PB + 4, "き こ え な い ふ り お し た の", "B4 B4 D5 D5 B4 D5 D5 C#5 B4 C#5 D5", [0, 2, 3, 4, 6, 10, 11, 12, 16, 18, 20], {}, 6) + L(PB + 6, "も お す こ し だ け も お す こ し", "D5 D5 E5 E5 D5 E5 D5 E5 E5 D5 E5 E5", [0, 2, 3, 4, 6, 8, 10, 14, 16, 18, 20, 22], {11: "/"}, 6)
KB, PBB, KC, PCC = [0, 2, 4, 6, 10, 12, 14, 32, 34, 36, 40, 42, 44, 48], "D5 D5 E5 F#5 F#5 G5 F#5 D5 D5 E5 E5 F#5 E5 D5", [0, 2, 4, 6, 12, 14, 16, 32, 34, 36, 40, 44], "B4 B4 D5 F#5 E5 D5 E5 F#5 F#5 G5 E5 D5"
sb = lambda b, w, e=12: L(b, w, PBB, KB, {3: "/", 6: "v", 13: "v"}, e); sc = lambda b, w, e=18: L(b, w, PCC, KC, {3: "/", 6: "v", 11: "v"}, e)
AK2, AP2 = [0, 1, 2, 4, 6, 10, 12, 13, 14, 16], "D5 D5 E5 D5 B4 D5 D5 E5 D5 B4"
C2 = hook(CB) + ans(CB + 2, "ほ ん と に い ら な い") + L(CB + 4, "い ち ば ん だ い じ な き み が み え な い", "D5 D5 E5 F#5 F#5 F#5 G5 F#5 D5 D5 E5 E5 F#5 E5 D5", [0, 2, 4, 6, 8, 10, 12, 14, 32, 34, 36, 40, 42, 44, 48], {3: "/", 7: "v", 14: "v"}, 12) + hook(CB + 8) + ans(CB + 10, "ご め ん ね う そ お つ い た", [0, 2, 3, 4, 10, 12, 13, 14, 16, 18], "D5 D5 E5 D5 B4 D5 D5 E5 D5 B4") + sc(CB + 12, "か ば ん か ら も お こ ぼ れ て る")
# ---- 走る: 夜明けを、空のはしまで返しにいく
RU = L(RN + 8, "い そ げ い そ げ そ ら の は し ま で", "D5 D5 E5 D5 D5 F#5 E5 E5 F#5 E5 D5 C#5 D5", [0, 2, 4, 8, 10, 12, 16, 17, 18, 20, 22, 24, 26], {2: "!", 5: "!"}, 4) + L(RN + 10, "い き が き れ て も て お ひ い て", "B4 B4 D5 D5 C#5 B4 C#5 D5 D5 F#5 E5 D5", [0, 1, 2, 4, 6, 8, 10, 16, 18, 20, 22, 24], {11: "v"}, 6) \
   + L(RN + 12, "い そ げ い そ げ よ る が お わ る ま え に", "F#5 F#5 E5 F#5 F#5 G5 F#5 F#5 E5 D5 E5 F#5 E5 D5 E5", [0, 2, 4, 8, 10, 12, 16, 17, 18, 20, 21, 22, 24, 26, 28], {2: "!", 5: "!"}, 3) + L(RN + 14, "こ わ さ な い よ お に だ き し め て", "E5 E5 F#5 E5 D5 E5 D5 B4 C#5 C#5 D5 E5 F#5", [0, 1, 2, 4, 5, 6, 8, 10, 16, 18, 20, 22, 24], {12: "v"}, 7)
# ---- 話す: 朝が来ても、いなくならないよ
TA = L(TK, "あ さ が き て も", "B3 D4 F#4 A4 F#4 E4", [4, 6, 8, 12, 14, 16], {}, 8) + L(TK + 2, "い な く な ら な い よ", "E4 G4 F#4 E4 F#4 A4 F#4 D4", [2, 4, 6, 8, 10, 12, 14, 18], {}, 8) + L(TK + 4, "そ の ひ と こ と が", "D4 E4 F#4 A4 B4 A4 F#4", [4, 6, 8, 10, 12, 14, 18], {}, 6) \
   + L(TK + 6, "ほ し く て よ る お", "E4 G4 B4 A4 B4 D5 B4", [2, 4, 6, 8, 12, 14, 18], {}, 8) + L(TK + 8, "と め て い た ん だ", "A4 B4 D5 E5 D5 E5 F#5", [2, 4, 6, 10, 12, 14, 16], {6: "v"}, 9)
# ---- 返す: 1音上げて、曲1の、もとの調（ホ長調）で
up2 = lambda N: [(a, d, p + 2, w, f) for a, d, p, w, f in N]; HQ2 = "あ さ が き て も そ ば に き み が い れ ば"
C3 = up2(hook(CC3, HQ2) + ans(CC3 + 2, "よ あ け お か え す よ") + sb(CC3 + 4, "ひ か り の な か で き み が み え る よ") + hook(CC3 + 8, HQ2) + ans(CC3 + 10, "こ の ま ち お お こ そ お よ", AK2, AP2) + sc(CC3 + 12, "さ よ な ら わ も お こ わ く な い") + hook(CC3 + 16, HQ2) + ans(CC3 + 18, "よ あ け お か え す よ") + sb(CC3 + 20, "は じ め て い う ね お は よ お き み に", 14))
FI = L(FN + 3, "お は よ お", "G#4 B4 B4 G#4", [0, 2, 4, 6], {0: "/", 3: "v"}, 9)
if __name__ == "__main__" and "words" in sys.argv:
    def cut_(N): C = [[N[0]]]; [C[-1].append(b) if b[0] - a[0] - a[1] < .3 else C.append([b]) for a, b in zip(N, N[1:])]; return C
    W = [N for S_ in (B1, B2, P2, C2, RU, TA, C3, FI) for N in cut_(S_)]
    for N in W: a0 = N[0][0] - .5; x = eq(st(vox(st(T.sing([(a - a0, d, p, w, *f) for a, d, p, w, *f in N], N[-1][0] + N[-1][1] - a0 + .6, "clear", sCons=1.9, hCons=2.7)), 4)), pk(2700, -2, .7), hs(5500, -1.5)); print("".join(e[3] for e in N), "→", words(x), flush=True)
for c in "G Bm C F#m Em A D".split(): CH["^" + c] = ({(x + 2) % 12 for x in CH[c][0]}, {(x + 2) % 12 for x in CH[c][1]}, " ".join(nm(N_(x) + 2) for x in CH[c][2].split()), nm(N_(CH[c][3]) + 2))      # 1音上げた和音（＝曲1の、もとの調）
CPC = {c: CH[c][1] for c in CH}
V2C = [("G", "A"), ("Bm", "F#m"), ("G", "A"), ("Bm", "D"), ("G", "A"), ("Bm", "F#m"), ("Em", "F#m"), ("G", "A"), ("Em",), ("Bm",), ("C",), ("G",), ("Em",), ("F#m",), ("G",), ("A",)]
RNC = [("Bm",), ("G",), ("Em",), ("A",), ("Bm",), ("G",), ("C",), ("F#7",), ("G", "A"), ("F#m", "Bm"), ("Em", "F#7"), ("Bm",), ("G", "A"), ("D", "Bm"), ("C",), ("F#7",)]
TKC = ["G", "F#m", "Em", "D", "C", "Bm", "Em", "A", "A", "^A"]; C3C = ["^" + c for c in CC + CC[:8]]; FNC = ["^Bm", "^G", "^Bm", "^D", "^G", "^A", "^D", "^D"]
SEQ = {**{VA + i: (c,) for i, c in enumerate(VC)}, **{PR + i: (c,) for i, c in enumerate(PC_)}, **{CO + i: (c,) for i, c in enumerate(CC)}, **{VB + i: c for i, c in enumerate(V2C)}, **{PB + i: (c,) for i, c in enumerate(PC_)}, **{CB + i: (c,) for i, c in enumerate(CC)}, **{RN + i: c for i, c in enumerate(RNC)}, **{TK + i: (c,) for i, c in enumerate(TKC)}, **{CC3 + i: (c,) for i, c in enumerate(C3C)}, **{FN + i: (c,) for i, c in enumerate(FNC)}}
def chord_at(sec): q = (sec - s.head) / q16 + .3; b = int(q // 16); c = SEQ.get(b, ("G",)); return c[int((q % 16) // (16 / len(c)))]
def harm(N, lo=-9, hi=-3): return [(a, d, next((p + k for k in sorted(range(lo, hi + 1), key=lambda k: abs(abs(k) - 4)) if round(p + k) % 12 in CPC[chord_at(a)]), p - 5 if hi < 0 else p + 5), w, "") for a, d, p, w, f in N]
def voices():
    V = {}; g = F_.sing(T, sCons=1.9, hCons=2.7); V["lead"] = g(IN + A1 + A2 + P1 + C1 + M1 + B1 + B2 + P2 + C2 + RU + TA + C3 + FI, 2); big = C1 + C2 + RU + C3; V["dl"], V["dr"] = g(big, 3, glide=.06), g(big, 4, glide=.035); ho = {round(e[0], 3) for b in (CO, CO + 8, CB, CB + 8, CC3, CC3 + 8, CC3 + 16) for e in hook(b)}; V["hs"] = g(harm([e for e in big if round(e[0], 3) not in ho]), 5); V["pd"] = g(harm(P1[21:] + P2[24:], 3, 8), 6)
    V["low"] = g([(a, d, p - 12, w, f) for a, d, p, w, f in hook(2) + hook(CO) + hook(CO + 8) + hook(CB) + hook(CB + 8) + up2(hook(CC3 + 8, HQ2) + hook(CC3 + 16, HQ2))], 8, "cool"); V["hi"] = g(harm(up2(sb(CC3 + 20, "は じ め て い う ね お は よ お き み に", 14)) + up2(sc(CC3 + 12, "さ よ な ら わ も お こ わ く な い")), 3, 5), 9, "soft"); w = [(a, d, 60, l, "0") for a, d, p, l, f in A1 + A2 + TA]; V["wh"] = g(w, 7, "soft", mode="whisper", sCons=2.0); return V
def choir(c, sec, a=90, z=400):      # テトの「あ」で作る、うすい和音
    A = st(T.sing([(.05, 3.6, "G4", "あ", "0")], 3.9, "soft", seed=36))[int(.4 * SR):int(3.4 * SR)]; o = 0; n = int(sec * SR)
    for i, x in enumerate(CH[c][2].split()[1:]): y = semi(A, N_(x) + (12 if N_(x) < 60 else 0) - 67); y = np.tile(np.vstack([y, y[::-1]]), (n // (2 * len(y)) + 1, 1))[:n]; o = o + pan(y, (-.85, .75, -.35, .45)[i % 4])
    return fade(o, a, z) * .5
JK = ("X...X...X..X..x.", "X...X...X..X..x.", "X...X...X..X..x.", "X...X...X.x.X.x.")      # とびはねるキック
HT = ("x.oxx.oxx.oxx.ox", "xoo.xoo.xoxoxoo.", "x.oxx.oxxxoxx.ox", "xoo.xoxoxoo.xxxx")
def band():
    B.KT.clear()
    # ---- 0〜7: いきなり合間の鍵盤 → 止まって、時計だけ → もう一度 → 止まる
    BR = (("G A", "0:0:1.7 2:12:.9 3:0:1.7 6:7:1.7 8:2:1.7 10:9:.9 11:14:1.7 14:2:.9 15:4:.9"), ("Bm F#m", "0:0:1.7 3:0:1.7 5:12:.9 6:10:1.7 8:7:1.7 11:7:.9 12:3:1.7 14:2:1.8"), ("G A", "0:0:1.7 2:12:.9 3:0:1.7 6:7:.9 7:9:.9 8:2:1.7 11:2:1.7 13:14:.9 14:9:1.8"), ("Bm D", "0:0:1.7 3:0:.9 4:12:1.7 6:10:1.7 8:3:1.7 11:3:.9 12:7:1.7 14:10:1.8"))
    for i, b in enumerate((0, 1, 4, 5)):
        cs, bl = BR[i]; cs = cs.split(); f_ = i % 2; riff(b, 13 + i, cs, fin=f_); B.bass("gr", b, cs[0], bl if not f_ else " ".join(e for e in bl.split() if float(e.split(":")[0]) < 14), snd=growl); B.dr(b, cs[0], k=JK[i] if not f_ else JK[i][:13] + "...", sn="....X.......X..o" if not f_ else "....X..o....XX..", h=HT[i] if not f_ else HT[i][:14] + "..", op="..x...x...x...x." if not f_ else "..x...x...x.....")
        [P("stab", stab(CH[cs[q // 8]][2], (1.0 if q % 4 < 2 else 1.7) * q16, 1.0), t(b, q), 0) for q in ((0, 1, 2, 6) if i % 2 == 0 else (0, 1, 2, 11))]
    P("cr", CR, t(0), 0, .3); P("cr", CR, t(4), 0, -.3); [P("tick", TICK[i % 2], t(b, 4 * i), 0 if i % 2 == 0 else -2, (-.3, .3)[i % 2]) for b in (2, 3, 6, 7) for i in range(4)]
    P("pad", suck(CH["A"][2], 8 * q16), t(3, 8), 0); P("pad", suck(CH["C"][2], 12 * q16), t(7, 4), 0); P("kick", kik(43), t(2), 0); P("gr", growl(43, 1.8 * q16), t(2), 0); P("kick", kik(47), t(6), 0); P("gr", growl(47, 1.8 * q16), t(6), 0)
    # ---- Aメロ: 半分の速さ。低音だけが半音で動く
    BL = ("0:0:9.5 10:0:5.6:-1", "0:0:7.5 8:7:1.8 10:0:5.6:1", "0:0:9.5 10:7:2 12:0:3.8:-1", "0:0:6 6:3:1.8 8:0:3.5 12:-4:3.8", "0:0:9.5 10:7:5.6", "0:0:7.5 8:3:3.5 12:0:3.8:-2", "0:0:9.5 10:12:1.8 12:7:3.8", "0:0:5.5 6:0:1.8 8:5:3.5 12:3:3.8")
    KP = ("X.........x.....", "X......x..x.....", "X.........x..x..", "X..x......x.....", "X.........x.....", "X......x..x.....", "X.........x..x..", "X..x...x..x.x..."); RP_ = ("........X.......", "........X.....o.", "........X..o....", "........X......o", "........X.......", "........X.o...o.", "........X..o....", "........X...x.xx")
    for i, c in enumerate(VC):
        b = VA + i; k = i % 8; src = 9 + k; hi = i >= 8
        B.rh("hz", b, src, c, snd=hazy, thin=1 if not hi else 2, tp=-2, dmin=2.2); B.lh("hl", b, src, c, snd=hazy)
        if i % 2 == 0: P("dw", wide(CH[c][2], 16 * q16, 1.0), t(b), 0); P("dw", wide(CH[VC[i + 1]][2], 16 * q16, 1.0), t(b + 1), 0)
        B.bass("lo", b, c, BL[k]); B.dr(b, c, k=KP[k], rm=RP_[k], h=("x.o.x.oox.o.x.o.", "x.oox.o.x.o.xoo.")[i % 2] if not hi else ("xoo.x.oox.ooxoo.", "x.ooxoo.xoo.x.xo")[i % 2], op="......x........." if k in (3, 7) else "", g=-2)
        if hi: [P("bl", BEL(fit(N_(n), CH[c][1])), t(b, q), v, p) for q, n, v, p in (((6, "D6", 0, .5), (14, "B5", -4, -.5)) if i % 2 == 0 else ((3, "F#6", -2, -.4), (10, "A5", -4, .4)))]
    P("air", air((VC.__len__()) * 4 * s.b), t(VA), 0); P("cr", CR, t(VA), -6, .3)
    # ---- Bメロ: 1歩ずつ近づく。2小節ごとに、和音が1つ上がる
    def pre_(X, leak=0.0, more=()):
        for i, c in enumerate(PC_):
            b = X + i; B.rh("rp", b, 5 + i % 4, c, snd=key, thin=2, g=-2 + .5 * i, tp=-2); B.pad("dw", b, c, 1, .3 * i)
            B.bass("lo", b, c, ("0:0:2.6 3:0:.9 6:0:1.7 8:0:2.6 11:7:.9 14:0:1.8", "0:0:2.6 3:0:.9 6:7:1.7 8:0:1.7 10:12:1.7 12:10:1.7 14:7:1.8")[i % 2]); B.dr(b, c, k=("X...x...X...x...", "X...x...X..xx...")[i % 2] if i < 7 else "X...x...X.......", rm=("....X.......X...", "....X..o....X.o.")[i % 2] if i < 6 else ("....X.x.x.x.x.x.", "XxXxXxXx........")[i - 6], h=("..x...x...x...x.", ".ox..ox..ox..oxx")[i > 3] if i < 7 else "", g=-1)
            if i >= 4: [P("stab", stab(CH[c][2], .9 * q16, .8), t(b, q), -4 + i * .5) for q in ((0, 1, 2) if i < 6 else (0, 1, 2, 4, 5, 6) if i == 6 else (0, 1, 2, 4, 5, 6, 8))]
        [P("bl", BEL(N_(n)), t(X + b, q), v + leak, p) for b, q, n, v, p in ((0, 14, "F#6", 0, .6), (1, 9, "D6", -2, -.5), (2, 13, "A6", 0, -.6), (3, 6, "E6", -2, .5), (3, 13, "F#6", -1, -.3), (4, 7, "D6", 0, .6), (4, 14, "B6", 0, -.5), (5, 5, "F#6", -1, .3), (5, 11, "A6", 0, .6), (5, 14, "D6", -2, -.6)) + tuple(more)]
        P("pad", suck(CH["G"][2], 7 * q16), t(X + 7, 8), 0)
    pre_(PR)
    # ---- サビ: 「タタタン・タタタン・タタタン」。低音・和音・歌が、いっしょに刻む。すきまに、曲1の右手
    def cho_(X, u="", a0=0, n=16, tail=(7, 15), rg=0.0, lead4=False):
        tp = 0 if u else -2
        for i in range(a0, n):
            c = u + CC[i % 16]; b = X + i; k = i % 8; hook = k in (0, 2)
            if hook: [(P("stab", stab(CH[c][2], (.9 if q % 4 < 2 else 1.8) * q16), t(b, q), 0 if q % 4 == 2 else -1.5), P("gr", growl(N_(CH[c][3]), (.85 if q % 4 < 2 else 1.7) * q16), t(b, q), 0 if q % 4 == 2 else -1.5)) for q in (2, 6, 10)]; B.bass("gr", b, c, "0:0:.8 4:0:.8 8:0:.8 11:7:.9 12:10:.9 13:12:.9" if k == 0 else "0:0:.8 4:0:.8 8:0:.8 11:0:.9 12:12:.9", -3, snd=growl)
            elif k in (1, 3): B.bass("gr", b, c, ("0:0:1.7 3:0:1.7 6:7:1.7 8:12:1.7 11:10:.9 12:7:1.7 14:3:1.8", "0:0:1.7 3:0:.9 4:12:1.7 7:10:.9 8:7:1.7 11:3:.9 12:5:1.7 14:7:1.8")[k == 3], snd=growl); [P("stab", stab(CH[c][2], 1.4 * q16), t(b, q), -2) for q in ((13, 14) if k == 1 else (6, 9, 11))]
            else: B.bass("gr", b, c, {4: "0:0:2.7 3:0:2.7 6:12:1.7 8:7:1.7 10:10:1.7 12:12:1.7 14:3:1.8", 5: "0:0:2.7 3:0:2.7 6:7:1.7 8:12:1.7 10:10:.9 11:7:.9 12:3:1.7 14:0:1.8", 6: "0:0:2.7 3:0:.9 4:7:1.7 6:12:1.7 8:14:1.7 10:12:1.7 12:7:1.7 14:4:1.8", 7: "0:0:2.7 3:0:2.7 6:5:1.7 8:7:1.7 10:9:.9 11:10:.9 12:12:1.7 14:7:.9 15:10:.9"}[k], snd=growl); P("pad", wide(CH[c][2], 16 * q16, 1.0, "saw_keys", 8, 120), t(b), 0)
            if k >= 4 or i >= 16: P("cho", choir(c, 16.5 * q16), t(b), 0 if k >= 4 else -3)
            if k < 4: B.rh("rh", b, 13 + k, c, thin=2 if k != 3 else 0, a=4 if k == 3 else 0, g=(0 if k == 3 else -7 if hook else -4) + rg, tp=tp); [B.lh("lh", b, 13 + k, c, g=-2, tp=tp) for _ in (0,) if k in (1, 3)]
            else: B.rh("rh", b, 13 + k, c, thin=2, a=0, z=8, g=(-6 if k in (4, 6) else -3) + rg, tp=tp); B.rh("rh", b, 13 + k, c, thin=0, a=8, z=16, g=(-1 if k != 7 else -4) + rg, tp=tp); B.lh("lh", b, 13 + k, c, g=-3, tp=tp); B.pad("dw", b, c, 1, 0)
            B.dr(b, c, k="X...X...X..x...." if hook else JK[i % 4] if k < 4 else ("X...X...X...X...", "X...X...X...X.x.")[k % 2], sn=("....X.......X..o", "....X..o....X...", "....X.......X.o.", "....X..o....X.xx")[i % 4] if i not in tail else "....X..o..X.Xx.." if i % 16 == 7 else "....X...X.X.XxXx", h=HT[i % 4], op="..x...x...x...x." if not hook else "..........x...x.")
        [P("cr", CR, t(X + q), v, p) for q, v, p in ((0, 0, .3), (8, 0, -.3), (4, -5, .2), (12, -5, -.2), (16, 0, .3), (20, -4, -.3)) if a0 <= q < n]
    cho_(CO)
    # ---- 48〜53: 明かりが1つずつ消えるように、楽器が1つずつ、いなくなる
    OFF = dict(hat=(GO, 8), gr=(GO + 1, 0), stab=(GO + 1, 8), kick=(GO + 2, 0), rh=(GO + 2, 8), pad=(GO + 3, 0)); on = lambda tr, b, q: (b * 16 + q) < OFF[tr][0] * 16 + OFF[tr][1]
    for i, cs in enumerate((("G", "A"), ("Bm", "F#m"), ("G", "A"))):
        b = GO + i
        for h, c in enumerate(cs):
            a = 8 * h
            if on("rh", b, a): B.rh("rh", b, 17 + i, c, a=a, z=a + 8)
            B.lh("lh", b, 17 + i, c, a=a, z=a + 8)
            if on("pad", b, a): P("pad", wide(CH[c][2], 8 * q16, .9, "saw_keys", 8, 90), t(b, a), 0)
            if on("stab", b, a): [P("stab", stab(CH[c][2], (1.0 if q < 2 else 1.7) * q16), t(b, a + q), 0) for q in (0, 1, 2)]
            if on("gr", b, a): B.bass("gr", b, c, " ".join(f"{a + q}:{o}:1.7" for q, o in ((0, 0), (3, 0), (6, 7))), snd=growl)
        if on("kick", b, 0): B.dr(b, cs[0], k=JK[i], sn="....X.......X...", h=HT[i] if on("hat", b, 8) else HT[i][:8] + "........" if on("hat", b, 0) else "")
    for i, (src, c) in enumerate(((2, "Bm"), (3, "G"), (4, "C"))): [P("ft", felt(fit(p - 2, CH[c][1]) , max(1.5, d) * q16, AC[round(q) % 16] * .8), t(GO + 3 + i, q) + R.normal(0, .006), 0, (n_ := (p - 62) / 40) and .4 * n_) for q, d, p in bar1(src, "L") + bar1(src, "R")]
    [P("tick", TICK[i % 2], t(GO + 3 + i // 4, 4 * (i % 4)), -2 if i % 2 else 0, (-.3, .3)[i % 2]) for i in range(12)]
    # ==================== 2番 ====================
    # ---- 54〜69: 百回めの夜。時計は、もう鳴らない。曲1の右手と左手で、はずむ。後ろ半分で、だんだん楽器がへって、「暗くて、見えない」で声だけになる
    BV = ("0:0:1.7 3:0:.9 4:12:1.7 7:0:.9 8:2:1.7 11:2:.9 12:14:1.7 15:9:.9", "0:0:1.7 3:0:.9 4:12:1.7 6:10:1.7 8:7:1.7 11:7:.9 12:-5:1.7 14:-2:1.8", "0:0:1.7 3:0:.9 6:7:1.7 8:2:1.7 10:9:.9 12:14:.9 13:12:.9 14:9:1.8", "0:0:1.7 3:0:.9 4:12:1.7 7:10:.9 8:3:1.7 11:3:.9 12:15:1.7 14:10:1.8")
    KV = ("X.....x...X.....", "X..x......X..x..", "X.....x...X.....", "X..x..x...X...x.")
    for i, cs in enumerate(V2C):
        b = VB + i; n = len(cs)
        for h, c in enumerate(cs): a, z = h * 16 // n, (h + 1) * 16 // n; B.rh("rv", b, (5, 6, 7, 8, 17, 18, 19, 20)[i % 8], c, thin=2 if i < 8 else 1, g=0 if i < 8 else -1.5 - .4 * (i - 8), a=a, z=z); B.lh("lh", b, 5 + i % 8, c, g=-1 if i < 8 else -3, a=a, z=z) if i < 14 else None; P("dw", wide(CH[c][2], (z - a) * q16, 1.0), t(b, a), -1 if i < 8 else 0) if i != 15 else None
        if i < 8: B.bass("gr", b, cs[0], BV[i % 4], -2, snd=growl); B.dr(b, cs[0], k=KV[i % 4], sn=("....X.......X...", "....X..o....X.o.", "....X.......X..o", "....X..o..o.X.xx")[i % 4] if i != 7 else "....X..o....Xxxx", h=HT[i % 4], op="......x........." if i % 2 else "", g=-1.5)
        elif i < 14: B.bass("lo", b, cs[0], ("0:0:7.5 8:7:3.5 12:12:3.8", "0:0:9.5 10:3:5.6")[i % 2], -1); B.dr(b, cs[0], k="X.........x....." if i < 12 else "X...............", rm="........X......." if i < 13 else "", h="x.o.x.oox.o.x.o." if i < 11 else "", g=-2.5 - .5 * (i - 8))
        if i in (1, 3, 5): [P("bl", BEL(fit(N_(n_), CH[cs[-1]][1])), t(b, q), -2, p_) for q, n_, p_ in ((8, "A5", .5), (10, "D6", -.4), (11, "F#6", .3), (14, "B5", -.5))]
    P("cr", CR, t(VB), -2, .3); [P("bl", BEL(N_(n)), t(VB + 15, q), v, p) for q, n, v, p in ((8, "A6", 2, -.5), (13, "F#6", 0, .5))]      # かばんの中で、朝が鳴く
    pre_(PB, 2.0, ((0, 5, "A6", 0, -.3), (1, 3, "B6", -1, .4), (2, 6, "D6", 0, .2), (3, 10, "A6", 0, -.6), (5, 8, "B6", 1, 0), (6, 3, "D6", 1, -.5), (6, 7, "F#6", 1, .5), (6, 11, "A6", 2, -.4), (6, 13, "B6", 2, .4)))
    # ---- 78〜93: サビ2。さいごの4小節は、かばんから光がこぼれて、鈴がふえていく
    cho_(CB); sc_ = "D6 F#6 A6 B6 D7".split(); [P("bl", BEL(fit(N_(sc_[(j * 3 + j // 5) % 5]), CH[CC[12 + j // 8]][1])), t(CB + 12, j * 2 + 1), -3 + j * .12, (-.7, .7)[j % 2]) for j in range(30)]
    # ---- 94〜109: 走る。倍の速さの太鼓。曲1のいちばん細かい右手（17〜20小節）が主役
    RB = ("0:0:.9 2:0:.9 3:12:.9 5:0:.9 6:0:.9 8:7:.9 10:7:.9 11:12:.9 13:10:.9 14:7:1.7", "0:0:.9 2:0:.9 3:12:.9 5:0:.9 6:3:.9 8:5:.9 10:7:.9 11:7:.9 13:10:.9 14:12:1.7")
    for i, cs in enumerate(RNC):
        b = RN + i; n = len(cs); vo_ = i >= 8
        for h, c in enumerate(cs):
            a, z = h * 16 // n, (h + 1) * 16 // n; B.rh("rh", b, 17 + i % 4, c, g=-4.5 if vo_ else 1.0, a=a, z=z, thin=2 if vo_ else 0); B.lh("lh", b, 17 + i % 4, c, g=-1, a=a, z=z); P("pad", wide(CH[c][2], (z - a) * q16, 1.0, "saw_keys", 8, 90), t(b, a), -1)
            r0 = [e for e in RB[i % 2].split() if a <= float(e.split(":")[0]) < z]; B.bass("gr", b, c, " ".join(r0), snd=growl)
        B.dr(b, cs[0], k=("X..x....X..x....", "X..x....X.xx....")[i % 2] if i < 15 else "X..x....X.......", sn=("..x...X...x...X.", "..x...X..ox...Xo")[i % 2] if i not in (7, 15) else "..x...X.xoxoXoXx" if i == 7 else "..x...X.xxXX....", h="x.x.x.x.x.x.x.x." if i < 15 else "x.x.x.x.........", op="....x.......x..." if i < 15 else "", g=.3)
        # （とがったリードは、点が下がり、曲1の右手をかくすので、入れない）
    P("cr", CR, t(RN), 1, .3); P("cr", CR, t(RN + 4), -2, -.3); P("cr", CR, t(RN + 8), 0, .3); P("cr", CR, t(RN + 12), -2, -.3)
    # ---- 110〜119: 立ち止まる。ピアノと、声だけ。「朝が来ても、いなくならないよ」
    P("kick", kik(43), t(TK), 0); P("cr", CR, t(TK), -4, 0); P("gr", growl(31, 7.5 * q16), t(TK), 0)
    for i, c in enumerate(TKC):
        b = TK + i; src = (2, 3, 4, 3, 2, 3, 4, 3, 2, 4)[i]; up = 0 if c[0] == "^" else -2
        if i < 9: [P("ft", felt(fit(p + up, CH[c][1]), max(1.6, d) * q16 * 1.4, AC[round(q) % 16] * (.62 + .035 * i)), t(b, q) + R.normal(0, .009), 0, .4 * (p - 62) / 40) for q, d, p in (bar1(src, "L") + bar1(src, "R")) if i < 7 or q < 14]
        P("dw", wide(CH[c][2], (16 if i < 9 else 11) * q16, 1.0, "dark_wide", 200, 200), t(b), -4 + .5 * i); P("cho", choir(c, (16.5 if i < 9 else 11) * q16, 300, 200), t(b), -8 + .7 * i) if i >= 2 else None; B.bass("lo", b, c, "0:0:15" if i < 9 else "0:0:10.5", -5 + .45 * i) if i >= 4 else None
    # ---- 120〜143: 夜明けを返す。1音上がって、曲1の、もとの調。「朝が来ても、そばに、君がいれば」と歌うたびに、楽器が1つずつ、もどってくる
    X = CC3; NT = ("^G", "^Bm", "^C", "^F#m"); q0 = 0
    for i, c in enumerate(NT):
        b = X + i; g0 = CH[c][3]; [P("kick", kik(N_(g0)), t(b, q), -1 + .3 * i) for q in ((0, 8), (0, 8), (0, 4, 8, 12), (0, 4, 8, 11, 14))[i]]; B.KT.extend(t(b, q) for q in ((0, 8), (0, 8), (0, 4, 8, 12), (0, 4, 8, 11, 14))[i])      # 太鼓（はじめから）
        if i >= 1: B.lh("lh", b, 13 + i, c, tp=0, g=1); P("dw", wide(CH[c][2], 16 * q16, 1.0), t(b), 2)      # 左手
        if i >= 1: B.bass("gr", b, c, ("", "8:0:1.7 10:0:.9 11:7:1.7 14:3:1.8", "0:0:1.7 3:0:.9 6:7:1.7 8:12:1.7 11:7:.9 12:10:1.7 14:7:1.8", "0:0:1.7 3:0:.9 4:12:1.7 7:10:.9 8:7:1.7 11:3:.9 12:5:1.7 14:7:1.8")[i], -1, snd=growl)      # 低音
        if i >= 2: [P("hat", HH[j % 3], t(b, j), (0, -9, -3, -7)[j % 4] - 1, (-1) ** j * .4) for j in range(16)]; [P("stab", stab(CH[c][2], 1.8 * q16), t(b, q), -1) for q in ((2, 6, 10) if i == 2 else (6, 9, 11))]      # 和音と、ハット
        if i == 3: B.rh("rh", b, 16, c, tp=0, thin=0, a=2, g=1.5); [P("sn", SN, t(b, q), v) for q, v in ((4, -4), (10, -8), (12, -2), (13, -6), (14, -3), (15, 0))]      # さいごに、曲1の右手と、スネア
    cho_(X, "^", 4, 24, (7, 15, 23), .8); P("cr", CR, t(X + 4), 1, -.3)
    [P("bl", BEL(fit(N_(sc_[(j * 2 + j // 5) % 5]) + 2, CH[C3C[16 + j // 8]][1])), t(X + 16, j * 2 + 1), -2.5 + .8 * (j % 4 == 0), (-.7, .7)[j % 2]) for j in range(62)]      # 朝の光
    # ---- 144〜151: 朝。時計が、また動きだす。曲1の終わり（21〜24小節）を、ピアノで。「おはよう」
    P("kick", kik(40), t(FN), 0); P("cr", CR, t(FN), -1, 0); P("gr", growl(28, 6 * q16), t(FN), 0); P("pad", wide(CH["^Bm"][2], 9 * q16, 1.0, "saw_keys", 8, 700), t(FN), 0)
    for i in range(6): [P("ft", felt(fit(p, CH[FNC[i]][1]) if i != 3 else p, max(1.6, d) * q16 * 1.5, AC[round(q) % 16] * .78), t(FN + i, q) + R.normal(0, .008), 0, .4 * (p - 64) / 40) for q, d, p in bar1((21, 22, 23, 24, 21, 22)[i], "L") + bar1((21, 22, 23, 24, 21, 22)[i], "R") if p < 92]; P("dw", wide(CH[FNC[i]][2], 16 * q16, 1.0, "dark_wide", 200, 200), t(FN + i), -5)
    [P("tick", TICK[i % 2], t(FN + 1 + i // 4, 4 * (i % 4)), -2 if i % 2 else 0, (-.3, .3)[i % 2]) for i in range(21)]; [P("ft", felt(N_(n), 3.2, v), t(FN + 6) + j * .035, 0, (j - 2) * .15) for j, (n, v) in enumerate((("E2", .6), ("B2", .5), ("G#3", .5), ("F#4", .55), ("B4", .6), ("E5", .62)))]; P("dw", wide("B3 E4 F#4 G#4 B4", 26 * q16, 1.0, "dark_wide", 200, 1500), t(FN + 6), -4)
VLV = -12.8
MADO = tuple(a + b for a, b in zip(LIKED, (3.2, 1.0, -.4, -1.8, -1.9, -1.8, -2.8, -1.4, -1.6)))      # 高さのつりあい: 「夜明けの窓口」に寄せる（とても低い所が豊かで、まん中が すっきり。2026-12-29 に測った）
LV = {"rh": -17.5, "lh": -24, "rp": -21, "hz": -23, "hl": -26, "dw": -26, "pad": -24, "stab": -19.5, "gr": -17.5, "lo": -18, "kick": -17.5, "sn": -20.5, "rim": -26, "hat": -32, "op": -32.5, "cr": -30, "bl": -33, "tick": -30, "air": -42, "ft": -21, "cho": -25, "rv": -19}
def mixdown(V, out, log=print):
    kt = sorted(B.KT); D_ = lambda x, a=.5, r=.09: s.duck(x, kt, a, .01, r); rv = lambda x, a, sec, **k: x + hall(x, sec, **{"lo": 350, **k})[:s.n] * a
    FX = {"rh": lambda x: D_(rv(ott(x, .25), .14, 2.0), .2), "lh": lambda x: D_(rv(eq(x, lp(7000), pk(700, -3, .9)), .1, 1.6), .3), "rp": lambda x: rv(eq(x, lp(6500)), .16, 1.8), "hz": lambda x: rv(eq(x, hp(300), lp(9000)), .42, 3.0), "hl": lambda x: rv(eq(x, lp(4500)), .3, 2.6), "dw": lambda x: D_(rv(eq(x, hp(170), pk(700, -3, .8), lp(8000)), .25, 2.6), .45, .16), "pad": lambda x: D_(rv(eq(x, hp(180), pk(700, -4, .8), lp(9500)), .12, 1.6), .55, .14), "stab": lambda x: D_(rv(eq(x, hp(190)), .12, 1.3), .25), "gr": lambda x: D_(body(x, .8), .55, .08), "lo": lambda x: D_(body(x, 1.0), .5, .1), "sn": lambda x: rv(x, .09, 1.0), "rim": lambda x: rv(x, .22, 1.8), "hat": lambda x: rv(x, .05, .6), "op": lambda x: rv(x, .06, .8), "cr": lambda x: rv(x, .12, 1.8), "bl": lambda x: rv(eq(x, lp(8500)), .5, 3.2, lo=900), "tick": lambda x: rv(x, .16, 1.4), "air": lambda x: x, "ft": lambda x: rv(x, .18, 1.8), "cho": lambda x: D_(rv(eq(x, hp(220), lp(9000)), .35, 2.6), .4, .14), "rv": lambda x: D_(rv(ott(x, .25), .16, 2.0), .2)}
    dark = lambda x, top=9000: sweep(x, np.interp(np.arange(s.n) / SR + s.o, [0, t(PR - 2), t(PR - 1, 8), t(PR + 2), t(CO - 1), t(CO - 1) + .2, t(VB + 8), t(VB + 12), t(VB + 15), t(PB + 2), t(CB - 1), t(CB - 1) + .2], [16000, 16000, 1100, 1300, 6500, 16000, 16000, 6000, 1100, 1300, 6500, 16000]), "lp", .7); fx0 = dict(FX)
    for k in ("hz", "hl", "dw", "rp", "hat", "rim", "op", "rv"): FX[k] = (lambda f: lambda x: dark(f(x)))(fx0[k])
    G = F_.tracks(LV, FX, {}, lambda k: {"kick": "dr", "sn": "dr", "rim": "dr", "gr": "lo", "lo": "lo"}.get(k, "mus")); mx = clip(G["dr"], 1.0, .6) + G["lo"] + G["mus"]
    if V is None: vo = mx * 0
    else:
        veq = lambda x, h=115: eq(st(x), hp(h), pk(2700, -2, .7), hs(5500, -1.5)); fx = lambda k, L_, p=0.0, h=230, d=4: 0 if np.abs(V[k]).max() < 1e-4 else pan(F_.lv("v_" + k, veq(vox(V[k], d, .4), h), L_), p)
        ld = F_.lv("v_lead", veq(vox(V["lead"], 4)), VLV); vo = ld + fx("dl", -22, -.9) + fx("dr", -22, .9) + fx("hs", -21, .15) + fx("pd", -23, -.3) + fx("low", -26, 0, 130) + fx("hi", -26, -.2) + F_.lv("v_wh", eq(st(V["wh"]), hp(500)), -29); vo = vo + hall(vo, 1.8, 22, 420, 7500)[:s.n] * .07 + F_.lv("v_far", eq(hall(st(V["lead"]), 3.2, 40, 500, 6000)[:s.n], hp(400)), -27) * s.ramp([(0, 0), (t(VA) - .05, 0), (t(VA), 1.5), (t(PR), 0), (t(CO) - .05, -1), (t(CO), -5), (t(GO), -5), (t(GO + 3), 3), (t(VB) - .05, 3), (t(VB), 0), (t(VB + 13), 0), (t(VB + 15), 3), (t(PB), 0), (t(CB) - .05, -1), (t(CB), -5), (t(TK) - .05, -5), (t(TK) + .3, 2.5), (t(CC3) - .05, 2.5), (t(CC3), 0), (t(CC3 + 2), -5), (t(FN), -4), (t(FN + 2), 3), (s.full, 3)])
        e = np.clip((20 * np.log10(envf(vo, 5, 140) + 1e-6) + 34) / 14, 0, 1); mus = G["mus"]; mid = eq(mus, bp(750, 5200, 1)); mus = mus - mid * (1 - dB(-4.5 * e))[:, None].astype(F); mx = clip(G["dr"], 1.0, .6) + (G["lo"] + mus) * s.ramp([(0, 0), (t(CO) - .02, 0), (t(CO), -1.2), (t(GO) - .02, -1.2), (t(GO), 0), (t(VB) - .02, 0), (t(VB), -1.6), (t(VB + 8), -1.0), (t(VB + 12), 0), (t(CB) - .02, 0), (t(CB), -1.2), (t(RN) - .02, -1.2), (t(RN), 0), (t(RN + 8) - .02, 0), (t(RN + 8), -1.4), (t(TK) - .02, -1.4), (t(TK), 0), (t(CC3 + 2) - .02, 0), (t(CC3 + 2), -1.0), (t(FN) - .02, -1.0), (t(FN), 0)]); F_.loud(vo, mx, ((2, 4), (6, 8), (8, 16), (16, 24), (24, 32), (32, 40), (40, 48), (51, 54), (54, 62), (62, 66), (66, 70), (70, 78), (78, 86), (86, 94), (102, 110), (110, 116), (116, 120), (120, 124), (124, 136), (136, 144)), log)
    sf.write(out.rsplit(".", 1)[0] + "-mx.wav", mx, SR, subtype="FLOAT"); sf.write(out.rsplit(".", 1)[0] + "-vo.wav", vo, SR, subtype="FLOAT"); y = (mx + vo) * s.ramp([(0, 0), (t(VA) - .1, 0), (t(VA), -2.4), (t(VA + 8), -2.0), (t(PR), -2.0), (t(PR + 4), -1.4), (t(CO) - .3, -.4), (t(CO) - .05, .8), (t(GO), .8), (t(GO + 3), .5), (t(VB) - .1, .5), (t(VB), -1.6), (t(VB + 8), -1.6), (t(VB + 14), -2.2), (t(PB), -2.0), (t(PB + 4), -1.4), (t(CB) - .3, -.4), (t(CB) - .05, .8), (t(TK) - .1, 1.0), (t(TK) + .1, 0), (t(TK + 4), -1.0), (t(CC3) - .1, -.4), (t(CC3), -1.4), (t(CC3 + 2), -.8), (t(CC3 + 4) - .1, 0), (t(CC3 + 4), 1.1), (t(CC3 + 16), 1.4), (t(FN) - .1, 1.4), (t(FN) + .4, 2.4), (s.full, 2.4)])      # 場面ごとの大きさ: 夜は静かに、サビで大きく
    y = F_.finish(y, out, [pk(180, 1.4, .8), pk(320, -1, .9), pk(1500, -1.1, .8), hs(9000, 1.0)], 900, log, MADO, -7.5); return y, vo
if __name__ == "__main__" and "mix" in sys.argv:
    import time; t0 = time.time(); V = voices() if "inst" not in sys.argv else None; V = V and {k: v * (0 if k in os.environ.get("VSKIP", "").split(",") else 1) for k, v in V.items()}; print("歌", round(time.time() - t0), "秒", flush=True); band(); [s.T.pop(k_, None) for k_ in os.environ.get("TSKIP", "").split(",")]; print("音の種類", len(s.T), round(time.time() - t0), "秒", flush=True); y, vo = mixdown(V, sys.argv[sys.argv.index("mix") + 1]); print("長さ", round(len(y) / SR, 1), "秒", round(time.time() - t0), "秒")
