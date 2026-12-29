#!/usr/bin/env python3
# 「スペルミス」（仮）— 重音テト（キュート）。180（半分の速さで聞こえる所は90）・ニ長調
# 物語: 好きな人の前でだけ、魔法の言葉を言いまちがえてしまう魔女。相合傘をしたくて「雨」と言うと、「飴」がふってくる（2番は「橋」と言うと「箸」がくる）
# この曲だけの所:
#   ・同じ2つの音（ファ♯ と シ）。下がれば「雨」、上がれば「飴」。前奏のシンセも、低音も、この2つを ひっくり返しながら進む
#   ・サビの頭: 「雨って言ったのに」は、暗い空と かみなりだけ。「飴が」は、伴奏が止まって、声と鈴だけ。「ふる」で、バンドがぜんぶ鳴る
#   ・サビの和音は、前の半分（ロ短・ト・イ・ニ）を、次の4つで逆さまに進む（ニ・イ・ト・ロ短）
#   ・（2番）「時よ止まれ」と唱えると、朱鷺（とき）が肩に止まる。でも目が合った瞬間、ほんとうに曲が止まる
#   ・さいごのサビの「好き」は、下がる声と 上がる声が、同時に歌う（どちらから読んでも まちがえない）
#   ・Aメロの太鼓は、魔女の部屋の道具（ほうき・なべのふた・さじ・ビン・厚い本）。「傘をさかさに」の所は、伴奏も逆さま（逆回し）
import sys, os, functools; _H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_H, os.path.join(_H, "../../../tools/neo"), os.path.join(_H, "../../../tools/surge")]
from full import *
from trial import t_, osc, nz, saw, S2, LP
import hard_set as HS
from melo import TX, num
RF, VA, PR, CH, PO, V2, P2, C2, BR, ST, C3, CO, END = 8, 24, 44, 56, 88, 96, 112, 122, 154, 168, 172, 204, 216; BAND = "/tmp/s5b/stems"; T0 = 60 / 180
s = Song(180, END, tail=2.5); F_ = Full(s, "/tmp/s5a"); T = Teto(); t = s.t; q16 = s.b / 4; BAR = 16 * q16; R = np.random.default_rng(8); P = lambda *a, **k: s.put(*a, **k); N_ = lambda n: num(n)
X_ = lambda b, w, up=0: TX(s, b, w, up)
# ==================== 歌（かな/音/16分いくつ分/しるし） ====================
IN_ = X_(0, "つ/A4/2 き/D5/2 を/D5/2 ひ/D5/2 と/D5/2 さ/F5/2 じ/D5/3 R1 | ほ/D5/2 し/F5/2 を/F5/2 ふ/D5/2 た/D5/2 さ/F5/2 じ/D5/3 R1") + X_(2, "な/D5/2 べ/A4/2 の/A4/2 そ/A4/2 こ/C5/2 か/A4/2 ら/G4/3 R1 | く/D5/2 も/D5/2 を/D5/2 よ/F5/3 ん/F5/1 で/D5/4 R2") + X_(4, "ぐ/D5/2 る/A4/2 ぐ/D5/2 る/A4/2 ぐ/F5/2 る/D5/2 ぐ/F5/2 る/D5/2")
AME = X_(5, "R4 あ/F#5/4 め/B4/8/v")
V1 = X_(VA, "R2 ま/D5/2 ち/F#5/2 で/E5/3 R3 い/D5/2 ち/F#5/2 | ば/F#5/2 ん/F#5/1 の/D5/3 R2 ま/F#5/3 じょ/D5/3 だ/D5/2 | か/C#5/2 ら/B4/7/v R7 | R16") + X_(VA + 4, "R3 そ/D5/2 ら/D5/2 も/D5/2 う/D5/2 み/G5/2 も/D5/3 | R2 わ/D5/2 た/G5/2 て/F5/2 い/D5/2 け/G5/3 る/F5/3 | し/D5/6 R10 | R16") \
   + X_(VA + 8, "R4 ほ/D5/2 し/F#5/2 を/F#5/2 な/D5/2 ら/F#5/2 べ/A5/2 | て/A5/4 R3 な/D5/2 ま/F#5/2 え/F#5/2 も/E5/3 | か/E5/2 け/G#5/4 る/E5/6 R4 | R16") + X_(VA + 12, "な/G5/3 の/D5/3 に/Bb4/3 R1 き/D5/2 み/D5/2 が/D5/2 | R3 と/D5/2 な/D5/2 り/D5/2 に/D5/2 た/G5/3 つ/D5/2 | と/C#5/8/v R8 | R16") \
   + X_(VA + 16, "む/B4/3 ね/D5/2 の/D5/3 R1 な/F#5/3 べ/D5/2 が/D5/2 | R2 あ/D5/2 ふ/D5/2 れ/F#5/3 だ/F#5/3 R4 | す/E5/8/v R8 | R16")
P1 = X_(PR, "R2 あ/G5/3 め/E5/2 を/E5/1 よ/D5/2 ん/E5/1 だ/G5/3 ら/E5/2 | R3 か/D5/1 え/E5/2 れ/G5/3 な/F#5/2 く/E5/2 な/D5/3 | R1 て/F#5/6/v R9 | R16") + X_(PR + 4, "R2 ひ/D5/1 と/G5/3 つ/F#5/2 の/E5/2 か/A5/3 さ/F#5/2 に/D5/1 | R2 は/B4/1 い/D5/2 れ/G5/4 る/F5/2 か/D5/2 な/D5/3 | R16 | R16") + X_(PR + 8, "R4 い/A5/3 き/E5/3 を/C#5/2 す/C#5/2 R2 | て/E5/8/v R8 | R4 せ/E5/4 え/E5/2 の/A5/6 | R16")
C1 = X_(CH, "あ/F#5/4 め/B4/3 R1 て/B4/2 い/D5/2 R2 た/D5/2 | の/E5/2 に/C#5/3 R1 あ/B4/3 め/F#5/4 が/E5/3 | ふ/G5/4 る/D5/9/v R3 | R16") + X_(CH + 4, "R2 き/A4/2 み/E5/2 の/E5/2 ま/F#5/3 え/E5/3 だ/E5/2 | と/C#5/3 R1 こ/C#5/2 と/E5/2 ば/A5/2 が/E5/2 か/C#5/2 ら/E5/2 | ま/F#5/5 る/D5/7/v R4 | R16") \
   + X_(CH + 8, "か/F#5/3 さ/D5/3 を/D5/2 さ/D5/2 か/E5/2 さ/F#5/2 に/F#5/2 | R3 き/E5/3 み/F#5/2 が/F#5/2 わ/E5/2 ら/F#5/3 R1 | て/E5/8/v R8 | R16") + X_(CH + 12, "R2 そ/D5/2 ら/D5/2 も/D5/3 R1 あ/D5/2 め/F#5/2 も/F#5/2 | R3 あ/B4/1 ま/D5/3 く/D5/3 な/G5/4 R2 | る/D5/10/v R6 | R16") \
   + X_(CH + 16, "ち/B4/2 が/D5/2 う/D5/2 の/F#5/5 R1 ち/E5/1 が/A5/3 | う/F#5/2 の/D5/7/v R7 | R2 い/B4/2 ま/G5/3 の/F#5/3 な/G5/4 R2 | し/D5/8/v R8") + X_(CH + 20, "R2 も/A4/1 う/C#5/2 い/E5/2 ち/E5/2 ど/E5/3 だ/F#5/2 け/E5/2 | R2 と/C#5/2 な/E5/2 り/E5/2 に/E5/2 き/A5/5 R1 | て/F#5/10/v R6 | R16") \
   + X_(CH + 24, "ど/G5/3 ん/E5/1 な/E5/2 じゅ/D5/2 も/E5/2 ん/G5/2 も/G5/3 R1 | R3 い/E5/2 え/G5/5 る/F#5/2 の/E5/4 | に/C#5/7/v R9 | R16") + X_(CH + 28, "R4 た/B4/3 R1 た/D5/4 R1 に/F#5/3 | も/G5/3 じ/F#5/3 が/D5/3 R1 い/D5/2 え/G5/4 | な/G5/2 い/F#5/2 の/A5/12/v | R16")
V2_ = X_(V2, "R4 か/D5/2 わ/F#5/2 の/F#5/2 む/F#5/2 こ/F#5/2 う/F#5/2 | に/E5/3 R3 き/E5/3 み/F#5/2 の/F#5/2 い/E5/3 | え/D5/6/v R10 | R16") + X_(V2 + 4, "R4 そ/D5/2 ら/F#5/2 を/F#5/3 R1 と/E5/2 べ/F#5/2 | ば/E5/4 R3 ち/D5/2 か/G5/3 い/D5/2 R2 | の/C5/2 に/D5/6 R8 | R16") \
    + X_(V2 + 8, "R2 き/E5/3 み/F#5/2 の/F#5/2 ま/A5/3 ど/F#5/2 に/E5/2 | R3 あ/D5/2 か/F#5/2 り/F#5/2 が/F#5/3 R1 つ/E5/3 | く/G#5/3 と/E5/6 R7 | R16") + X_(V2 + 12, "な/G5/3 ぜ/D5/2 か/D5/3 R2 ま/G5/3 R1 す/D5/2 | ぐ/D5/3 R3 と/D5/2 べ/D5/2 な/D5/2 い/F5/2 R2 | の/C#5/8/v R8 | R16")
P2_ = X_(P2, "R2 は/D5/2 し/G5/3 を/E5/2 か/E5/2 け/G5/2 た/E5/2 ら/D5/1 | R3 あ/E5/2 る/G5/3 い/E5/2 て/E5/2 R1 い/D5/2 R1 | け/G5/4 る/F#5/6/v R6 | R16") + X_(P2 + 4, "R2 こ/D5/2 ん/D5/2 ど/G5/3 は/E5/3 R2 ぜ/F#5/2 | R1 た/A5/3 い/F#5/3 R1 ま/D5/2 ち/G5/2 が/G5/4 | え/F5/3 な/D5/3 い/D5/7/v R3 | R16") + X_(P2 + 8, "R4 せ/E5/4 え/E5/2 の/A5/6 | R16")
R4L = "ち/B4/2 が/D5/2 う/D5/2 の/F#5/5 R1 ち/E5/1 が/A5/3 | う/F#5/2 の/D5/7/v R7 | R2 い/B4/2 ま/G5/3 の/F#5/3 な/G5/4 R2 | し/D5/8/v R8 | R2 も/A4/1 う/C#5/2 い/E5/2 ち/E5/2 ど/E5/3 だ/F#5/2 け/E5/2 | R2 と/C#5/2 な/E5/2 り/E5/2 に/E5/2 き/A5/5 R1 | て/F#5/10/v R6 | R16 | ど/G5/3 ん/E5/1 な/E5/2 じゅ/D5/2 も/E5/2 ん/G5/2 も/G5/3 R1 | R3 い/E5/2 え/G5/5 る/F#5/2 の/E5/4 | に/C#5/7/v R9 | R16 | R4 た/B4/3 R1 た/D5/4 R1 に/F#5/3 | も/G5/3 じ/F#5/3 が/D5/3 R1 い/D5/2 え/G5/4 | な/G5/2 い/F#5/2 の/A5/12/v | R16"
C2_ = X_(C2, "は/B4/4 し/F#5/3 R1 て/F#5/2 い/E5/2 R2 た/D5/2 | の/E5/2 に/C#5/3 R1 は/F#5/3 し/B4/4 が/D5/3 | く/G5/4 る/D5/9/v R3 | R16") + X_(C2 + 4, "R2 き/A4/2 み/E5/2 の/E5/2 ま/F#5/3 え/E5/3 だ/E5/2 | と/C#5/3 R1 こ/C#5/2 と/E5/2 ば/A5/2 が/E5/2 か/C#5/2 ら/E5/2 | ま/F#5/5 る/D5/7/v R4 | R16") \
    + X_(C2 + 8, "R2 ふ/D5/2 た/F#5/2 り/E5/2 ぶ/A5/3 ん/E5/1 だ/F#5/2 ね/D5/2 | R3 き/E5/3 み/F#5/2 が/F#5/2 わ/E5/2 ら/F#5/3 R1 | て/E5/8/v R8 | R16") + X_(C2 + 12, "か/F#5/3 わ/D5/2 の/D5/2 R1 ま/D5/2 ん/F#5/1 な/F#5/2 か/F#5/2 で/F#5/1 | R3 い/B4/2 た/D5/2 だ/D5/2 き/D5/2 ま/G5/4 R1 | す/D5/10 R6 | R16") + X_(C2 + 16, R4L)
BR_ = X_(BR, "と/G5/4 き/D5/4 よ/D5/4 R2 と/D5/2 | ま/F5/4 れ/G5/4 R2 て/F5/6 | R4 と/D5/2 な/G5/3 え/A5/3 た/F5/4 | ら/D5/8/v R8") + X_(BR + 4, "と/G5/4 き/D5/3 が/D5/5 R2 と/D5/2 | ま/F5/4 R2 た/G5/6 R4 | か/F5/3 た/A5/3 の/G5/3 R2 う/F5/3 え/D5/2 | R16") + X_(BR + 8, "R2 き/E5/3 み/F#5/3 が/F#5/3 わ/E5/2 ら/F#5/3 | R2 て/E5/6 R1 み/E5/2 つ/F#5/2 め/A5/3 | R1 あ/F#5/3 R2 て/A5/8/v R2 | R16") \
    + X_(BR + 12, "ほ/D5/2 ん/G5/2 と/G5/2 に/G5/2 R2 じ/F#5/2 か/A5/2 ん/F#5/2 | が/E5/4 R4 と/D5/2 ま/E5/3 R3 | た/F#5/2 R14")
SS = X_(ST + 2, "す/B4/2 R6 す/D5/2 R6")      # 言いかけて、止まる
C3_ = X_(ST + 3, "す/F#5/4 き/B4/8 R4 | R1 て/B4/3 い/D5/3 R1 た/D5/3 ら/E5/5 | R3 す/B4/4 き/F#5/5 R1 だ/E5/3 | R1 た/D5/9/v R6 | R16") + X_(C3 + 4, "R2 ど/F#5/3 う/E5/2 よ/E5/2 ん/F#5/2 だ/A5/3 R2 | て/E5/3 R2 ま/C#5/2 ち/E5/2 が/E5/2 え/A5/3 な/F#5/2 | い/D5/9/v R7 | R16") + X_(C3 + 8, "あ/A5/3 め/D5/3 も/D5/2 R1 あ/D5/3 め/A5/4 | も/F#5/3 R3 ふ/D5/2 R1 て/F#5/3 き/E5/2 R2 | て/E5/8/v R8 | R16") + X_(C3 + 12, "R2 ひ/D5/1 と/G5/3 つ/F#5/2 の/E5/2 か/A5/3 さ/F#5/2 に/D5/1 | R3 ふ/D5/2 た/G5/3 り/F#5/2 で/D5/2 は/D5/2 い/G5/2 | る/D5/10/v R6 | R16") \
    + X_(C3 + 16, "R2 ち/B4/2 が/D5/2 わ/F#5/3 な/F#5/2 い/E5/2 よ/F#5/3 | R4 い/B4/2 ま/G5/3 の/F#5/3 が/E5/4 | ほ/G5/3 ん/D5/2 と/D5/6 R5 | R16") + X_(C3 + 20, "R2 な/A4/2 ん/C#5/2 ど/E5/3 で/E5/2 も/E5/3 R2 | R2 と/C#5/2 な/E5/2 り/E5/2 で/E5/2 い/A5/3 う/F#5/3 | よ/F#5/10/v R6 | R16") + X_(C3 + 24, "ど/G5/3 ん/E5/1 な/E5/2 じゅ/D5/2 も/E5/2 ん/G5/2 も/G5/3 R1 | R3 か/E5/2 な/G5/3 わ/F#5/2 な/E5/3 R3 | い/C#5/7/v R9 | R16") + X_(C3 + 28, "R4 た/B4/3 R1 た/D5/4 R1 に/F#5/3 | も/G5/3 じ/F#5/3 の/D5/3 R1 ま/D5/2 ほ/G5/4 | う/F#5/2 だ/E5/2 よ/A5/12/v | R16")
SK2 = X_(C3 + 1, "R3 す/F#5/4 き/B4/5 R4")      # 「好き」だけ、逆の向きの声を重ねる
END_ = X_(CO + 8, "R16 | つ/A4/2 き/D5/2 を/D5/2 ひ/D5/2 と/D5/2 さ/F5/2 じ/D5/3 R1 | ほ/D5/2 し/F5/2 を/F5/2 ふ/D5/2 た/D5/2 さ/F5/2 じ/D5/3 R1 | R16") + X_(CO + 11, "R2 す/F#5/4 き/B4/8/v R2"); END2 = X_(CO + 11, "R2 す/B4/4 き/F#5/8/v R2")
def chops(at, a, b): return [e for i in range(0, 8, 2) for e in X_(at + i, f"{a}/F#5/2/0 R1 {b}/B4/2/0 R3 {a}/B4/2/0 R1 {b}/F#5/3/0 R2 | " + (f"{a}/F#5/2/0 {b}/B4/2/0 R2 {a}/B4/2/0 {b}/F#5/4/0 R4" if i < 6 else "R16"))]
CHOP = chops(PO, "あ", "め") + chops(CO, "す", "き")
# ==================== 和音 ====================
CHP = dict(D="D F# A E", ED="E G# B D", GmD="G Bb D", FS7="F# A# C# E", Bm="B D F# A", E7="G# B D E", Em="E G B D", FSm="F# A C# E", G="G B D F#", GSd="G# B D F", A="A C# E B", DF="F# A D E", Dm="D F A C", Bb="Bb D F A", Gm="G Bb D F", Eb="Eb G Bb D", F="F A C E"); CP = {k: {num(x + "4") % 12 for x in v.split()} for k, v in CHP.items()}
SEQ = ["Dm"] * 8 + [c for c in "D ED GmD D Bm G Em A".split() for _ in (0, 1)] + [c for c in "D ED GmD D D ED GmD FS7 Bm E7".split() for _ in (0, 1)] + [c for c in "Em FSm G GSd A A".split() for _ in (0, 1)] + [c for c in "Bm G A D D A G Bm Bm G A DF Em FSm G A".split() for _ in (0, 1)] + [c for c in "D ED GmD A".split() for _ in (0, 1)] + "D D Bm Bm G G GmD GmD D D ED ED GmD GmD FS7 FS7".split() + "Em Em FSm FSm G G GSd GSd A A".split() + [c for c in "Bm G A D D A G Bm Bm G A DF Em FSm G A".split() for _ in (0, 1)] + "Bb Bb Gm Gm Eb Eb F F Bm Bm A A G A".split() + ["D"] * 4 + [c for c in "Bm G A D D A G Bm Bm G A DF Em FSm G A".split() for _ in (0, 1)] + [c for c in "D ED GmD A".split() for _ in (0, 1)] + ["Dm"] * 4; assert len(SEQ) == END, len(SEQ)
WD = dict(D="D3 A3 E4 F#4 A4", ED="E3 B3 E4 G#4 B4", GmD="G3 D4 G4 Bb4 D5", FS7="F#3 C#4 E4 A#4 C#5", Bm="B2 F#3 D4 A4 D5", E7="G#3 D4 E4 B4 E5", Em="E3 B3 G4 D5 F#5", FSm="F#3 C#4 E4 A4 C#5", G="G3 D4 B4 D5 F#5", GSd="G#3 D4 F4 B4 D5", A="A3 E4 B4 C#5 E5", DF="F#3 A3 D4 E4 A4", Dm="D3 A3 D4 F4 A4", Bb="Bb2 F3 D4 A4 D5", Gm="G2 D3 Bb3 F4 A4", Eb="Eb3 Bb3 G4 D5 F5", F="F3 C4 G4 A4 E5"); CHO = dict(Bm="B4 D5 F#5", G="B4 D5 F#5", A="A4 C#5 E5", D="A4 D5 F#5", DF="A4 D5 F#5", Em="B4 D5 G5", FSm="A4 C#5 F#5", Bb="A4 D5 F5", Gm="A4 D5 F5", Eb="Bb4 D5 G5", F="A4 C5 G5")
def chord_at(sec): return SEQ[max(0, min(len(SEQ) - 1, int((sec - s.head) / BAR + .02)))]
def harm(N, lo=-9, hi=-3): return [(a, d, next((p + k for k in sorted(range(lo, hi + 1), key=lambda k: abs(abs(k) - 4)) if round(p + k) % 12 in CP[chord_at(a)]), p - 5 if hi < 0 else p + 5), w, "") for a, d, p, w, f in N]
# ==================== 音 ====================
def rel(x, d, r): n, m = int(d * SR), int(r * SR); y = x[:n + m].copy(); k = len(y) - n; y[n:] *= (np.cos(np.linspace(0, np.pi / 2, k))[:, None] ** 1.5).astype(F) if k > 0 else 1; return y
@functools.lru_cache(None)
def tone(fn, m, sec=1.6): return norm(getattr(HS, fn)(m, sec).astype(F))
MONO = lambda x: pan(x, 0, 0); tn = lambda f, u: np.sin(2 * np.pi * f * u)
def wide(ns, d, v=1.0, fn="saw_keys", a=20, z=260): return fade(sum(pad(pan(rel(tone(fn, N_(n), 4.2), d, .35), (-.8, .6, -.35, .8, .1)[i % 5]), int((d + .4) * SR)) for i, n in enumerate(ns.split())), a, z) * .3 * v
# ---- 魔女の部屋の道具
def broom(up, l=.16, seed=1):      # ほうきで、床をはく
    u = t_(l); f = np.linspace(1500, 3400, len(u)) if up else np.linspace(3200, 1300, len(u)); r = np.random.default_rng(seed); g = np.interp(u, np.linspace(0, l, 40), .5 + .5 * r.random(40)) * np.sin(np.pi * np.clip(u / l, 0, 1)) ** .8; return fade(sweep(eq(nz(l + .01, seed)[:len(u)] * g[:, None].astype(F), hp(700)), f, "bp", .8), 3, 25)
@functools.lru_cache(None)
def lid(op=0): x = eq(cut(semi(smp("BrakeDrum1_Hammer_v2_rr1"), 5), .5 if op else .13, 350 if op else 90), hp(500), pk(3200, 3, 1)); return fade(mixn(x, eq(nz(.03, 6) * np.exp(-t_(.03) / .006)[:, None].astype(F), bp(1500, 7000)) * .25), .2, 60)      # なべのふた
@functools.lru_cache(None)
def spoon(k=0): return fade(eq(cut(semi(smp("elec_wood"), 5 + k), .09, 60), hp(350), pk(1400, 4, 1.2)), .2, 40)      # さじで、なべのふちをたたく
@functools.lru_cache(None)
def bottle(m): u = t_(1.1); f = hz(m); return fade(mixn(S2((tn(f, u) * np.exp(-u / .22) + .35 * tn(2.32 * f, u) * np.exp(-u / .09) + .18 * tn(4.25 * f, u) * np.exp(-u / .04)) * np.minimum(1, u / .001)) * .8, eq(nz(.012, int(m)) * np.exp(-t_(.012) / .002)[:, None].astype(F), hp(3500)) * .3), .2, 200)      # ビン
@functools.lru_cache(None)
def book(): u = t_(.22); return MONO(fade(mixn(S2(osc(58 + 70 * np.exp(-u / .016)) * np.exp(-u / .075)), eq(cut(smp("Cajon_hit1_fff_rr1"), .16, 100), lp(1800)) * .5), .5, 60))      # 厚い本を、机に置く
@functools.lru_cache(None)
def candy_(m, seed=0):      # 飴が落ちる: ガラスの鈴＋かたい粒が はねる「カラッ」
    u = t_(1.3); f = hz(m); r = np.random.default_rng(seed); x = S2((tn(f, u) * np.exp(-u / .34) + .28 * tn(3.01 * f, u) * np.exp(-u / .1) + .1 * tn(6.2 * f, u) * np.exp(-u / .03)) * np.minimum(1, u / .0012)) * .7; o = x.copy(); p = 0.0; g = .5
    for i in range(3): L = int(.02 * SR); v = np.arange(L) / SR; k = tn(r.uniform(3200, 5200), v) * np.exp(-v / .0028) * g; j = int(p * SR); o[j:j + L] += k[:, None].astype(F); p += .075 * .62 ** i; g *= .6
    return fade(o, .3, 260)
def candies(b, q0, n, ln, g=0.0, seed=0, ns="F#6 A6 B6 D7 E7 F#7"):      # ぱらぱらと、ふってくる
    r = np.random.default_rng(100 + b * 7 + seed); K = [N_(x) for x in ns.split()]
    for j in range(n): P("cd", candy_(int(K[r.integers(len(K))]), int(r.integers(5))), t(b, q0 + ln * (j + r.uniform(0, .7)) / n), g - 4 * r.random() - .1 * j, r.uniform(-.95, .95))
@functools.lru_cache(None)
def rain(sec):
    r = np.random.default_rng(3); n = int(sec * SR); o = eq(nz(sec, 4), hp(1800), lp(8000)) * .06
    for i in range(int(sec * 130)): L = int(.03 * SR); u = np.arange(L) / SR; j = r.integers(n - L); q = r.uniform(-1, 1); y = (r.standard_normal(L) * .5 + tn(r.uniform(1800, 4600), u)) * np.exp(-u / r.uniform(.0015, .005)) * np.minimum(1, u / .0006); o[j:j + L] += (y[:, None] * np.array([np.cos((q + 1) * np.pi / 4), np.sin((q + 1) * np.pi / 4)]) * .35 * r.random() ** 2).astype(F)
    return fade(o, 60, 120)
def thunder(sec=2.6, seed=2):      # かみなり: ひびわれた出だし → 遠くへ ころがる低い音
    u = t_(sec); r = np.random.default_rng(seed); g = np.interp(u, np.linspace(0, sec, 26), r.uniform(.25, 1, 26)) * np.exp(-u / .75); low = eq(nz(sec + .01, seed)[:len(u)] * g[:, None].astype(F), lp(170, 3), hp(35)) * 4.5; ck = eq(nz(.3, seed + 1) * np.exp(-t_(.3) / .05)[:, None].astype(F), bp(400, 5000)) * .55; return fade(mixn(low, ck, eq(cut(smp("BDrumNew_hit_v7_rr1"), 1.2, 800), lp(1200)) * .8), 1, 700)
def boom(): u = t_(1.6); f = 37 + 70 * np.exp(-u / .04); return fade(mixn(S2(osc(f) * np.exp(-u / .45)) * .9, eq(cut(smp("perc_impact1"), 1.1, 700), lp(3600)) * .5, eq(cut(smp("BDrumNew_hit_v7_rr1"), .9, 600), lp(2600)) * .45), 2, 500)
CR = fade(eq(cut(smp("drum_splash_hard"), 2.2, 1500), hp(700)), .3, 1200)
@functools.lru_cache(None)
def _ah(k): return st(T.sing([(.05, 3.6, "G4", k, "0")], 3.9, "soft", seed=37))[int(.4 * SR):int(3.4 * SR)]
def choir(ns, sec, k="あ", a=60, z=300):
    o = 0; n = int(sec * SR)
    for i, x in enumerate(ns.split()): y = semi(_ah(k), N_(x) - 67); y = np.tile(np.vstack([y, y[::-1]]), (n // (2 * len(y)) + 1, 1))[:n]; o = o + pan(y, (-.85, .8, -.3)[i % 3])
    return fade(o, a, z) * .5
def swell(c, b, z=6, g=0.0, fn="saw_keys"): x = wide(WD[c], (z + 1.4) * q16, 1.0, fn, 5, 30); n = int(z * q16 * SR); P("sk", fade(x[::-1][-n:] * (np.linspace(0, 1, n) ** 2)[:, None].astype(F), 20, 6), t(b) - z * q16, g)
@functools.lru_cache(None)
def stick(hi=0): return fade(eq(cut(semi(smp("Claves1_Hit_v3_rr1"), 3 + 7 * hi), .09, 60), hp(900)), .1, 40)      # 箸を鳴らす「カチッ」
@functools.lru_cache(None)
def tick(k=0): u = t_(.12); return fade(mixn(eq(cut(semi(smp("wood_click_f_rr1"), 4 - 5 * k), .09, 60), hp(700)) * .8, S2(tn(3900 - 900 * k, u) * np.exp(-u / .012)) * .3), .1, 40)      # 時計の「カチ・コチ」
def rumble(sec=2.6, seed=4):      # 橋ができていく、石の音
    u = t_(sec); r = np.random.default_rng(seed); g = np.minimum(1, u / .5) * (.7 + .3 * np.sin(2 * np.pi * 7.5 * u)); o = eq(nz(sec + .01, seed)[:len(u)] * g[:, None].astype(F), lp(190, 3), hp(40)) * 4
    for i in range(9): k = eq(cut(semi(smp("BrakeDrum1_Hammer_v3_rr1"), -14 + r.normal(0, 1)), .3, 200), lp(1500)) * (.25 + .05 * i); j = int((.15 + .27 * i) * SR); m = min(len(k), len(o) - j); o[j:j + m] += pan(k, .7 * (-1) ** i)[:m] if m > 0 else 0
    return fade(o, 60, 200)
def wing(l=.3, seed=1): u = t_(l); return fade(sweep(eq(nz(l + .01, seed)[:len(u)] * (np.sin(np.pi * u / l) ** 1.6)[:, None].astype(F), hp(150)), np.linspace(420, 950, len(u)), "bp", .7), 5, 40)      # 朱鷺の羽ばたき
# ==================== 並べる ====================
KT = []
def tools(b, i, k=0, fill=False, g=0.0):      # 道具の太鼓。1小節ごとに、手を変える
    for q in ((0, 10) if i % 2 == 0 else (0, 6, 10)): P("bk", book(), t(b, q), g + (0 if q == 0 else -2)); KT.append(t(b, q))
    for q in (4, 12): P("ld", lid(1 if q == 12 and i % 4 == 1 else 0), t(b, q), g + (-1 if q == 4 else 0), .2)
    for q in (2, 6, 10, 14): P("br", broom(q % 4 == 2, .1 if q % 8 == 6 else .15, b * 16 + q), t(b, q) - .012, g + (0 if q in (2, 10) else -3), -.35)
    for q, v in (((0, -2), (3, -4), (6, -1), (11, -5), (14, -3)), ((1, -5), (3, -2), (8, -4), (11, -1), (13, -4)))[i % 2]: P("sp", spoon((0, 3, 7)[(q + i) % 3]), t(b, q), g + v, .5)
    if k: [P("bt", bottle(N_(n)), t(b, q), g + v, p_) for q, n, v, p_ in (((2, "F#6", 0, -.6), (5, "B5", -2, .6), (10, "B5", -1, -.6), (13, "F#6", 0, .6)) if i % 2 == 0 else ((2, "B5", -1, .6), (5, "F#6", 0, -.6), (8, "A6", -3, .3)))]
    if fill:
        for j, q in enumerate((8, 9.33, 10.67, 12, 13, 14, 15)): P("sp", spoon((0, 2, 4, 5, 7, 9, 12)[j]), t(b, q), g - 3 + .5 * j, -.6 + .2 * j)
        P("br", broom(True, .5, b), t(b, 8), g - 1, 0)
def second():
    kt = lambda b, qs: KT.extend([t(b, q) for q in qs])
    # ---- 2番のAメロ: 夜の川。ほうきとビンだけ → 道具がもどる
    for i in range(16):
        b = V2 + i; c = SEQ[b]; P("pd", wide(WD[c], BAR * .98, 1.0, "dark_wide", 120, 260), t(b), -3 + .15 * i)
        if i < 8: [P("br", broom(q % 8 == 0, .3, b * 16 + q), t(b, q) - .02, -2, (-.5, .5)[q % 8 == 0]) for q in (0, 8)]; [P("bt", bottle(N_(n)), t(b, q), -1, p_) for q, n, p_ in (((4, "F#6", -.6), (12, "B5", .6)) if i % 2 == 0 else ((6, "B5", .6), (14, "F#6", -.6)))]; kt(b, (0,))
        else: tools(b, i, 1, False, -3); kt(b, (0, 6, 10))
    candies(V2 + 10, 0, 8, 28, -5, 5, "E6 G#6 B6 E7")      # 窓の明かり
    # ---- 2番のBメロ
    for i in range(10):
        b = P2 + i; P("pd", wide(WD[SEQ[b]], BAR * (.97 if i < 9 else .3), 1.0, "dark_wide", 40, 200), t(b), .3 * i); kt(b, (0, 6, 8, 14) if i < 8 else (0,))
        if i >= 4 and i < 8: P("cho", choir({"G": "B4 D5 F#5", "GSd": "B4 D5 F5"}[SEQ[b]], 16.4 * q16, "う"), t(b), -3)
    [P("sp", spoon(k), t(P2 + 9, q), 1, 0) for k, q in ((0, 0), (0, 4), (5, 8))]
    # ---- 2回めのサビ: 「橋」→ 石の音で、橋ができていく →「箸」がカチッ
    P("rb", rumble(1.4 * BAR), t(C2), 0); P("bm", boom(), t(C2), -2); P("dr_", eq(wide("D2 A2 D3 A3", 1.5 * BAR, 1.0, "dark_wide", 60, 60), lp(1300)), t(C2), -1); [P("bl", stick(h), t(C2 + 1, q), 3, p_) for q, h, p_ in ((6, 1, -.3), (9, 0, .3))]
    P("bm", boom(), t(C2 + 2), 1); P("cr", CR, t(C2 + 2), 1, .2); candies(C2 + 2, 0, 12, 16, -1)
    for i in range(2, 32):
        b = C2 + i; c = SEQ[b]; stop = i in (14, 18, 19, 31); run = i < 8 or i >= 16
        if not stop: P("wd", wide(WD[c], BAR * .97, 1.0, "saw_keys", 12, 180), t(b), 0); P("cho", choir(CHO[c], 16.4 * q16), t(b), 0 if i >= 16 else -2)
        kt(b, (0,) if stop else (0, 6, 8) if run else (0, 6, 10) if i % 2 == 0 else (0, 6))
        if not stop and i < 16: [P("sk_", stick(h), t(b, q), v, p_) for q, h, v, p_ in (((0, 0, 0, -.5), (3, 1, -3, .5), (6, 0, -1, -.5), (10, 1, -3, .5), (12, 0, -2, -.5)) if i % 2 == 0 else ((0, 1, -1, .5), (4, 0, -2, -.5), (6, 1, -2, .5), (9, 0, -3, -.5), (12, 1, 0, .5), (14, 1, -4, .5)))]
        if i in (6, 7, 10, 11, 22, 23, 26, 27): candies(b, 0 if i % 2 else 6, 9 if i % 2 else 5, 15 if i % 2 else 10, -1)
    P("bl", mixn(bottle(N_("D6")), bottle(N_("A6")) * .5), t(C2 + 14, 4), 4, 0)      # 「いただきます」で、手を合わせる「チーン」
    for b in (C2 + 8, C2 + 16, C2 + 24): P("cr", CR, t(b), -7, -.3); P("bm", boom(), t(b), -4)
    # ---- 時よ止まれ: 時計の音 → 朱鷺が とまる → 目が合って、ほんとうに止まる
    for i in range(14):
        b = BR + i; c = SEQ[b]; P("pd", wide(WD[c], BAR * .98, 1.0, "dark_wide", 60, 300), t(b), 1 + .1 * i); [P("tk", tick(q % 8 // 4), t(b, q), 0 if q % 8 == 0 else -3, (-.25, .25)[q % 8 // 4]) for q in (0, 4, 8, 12)]; kt(b, (0,) if i < 8 else (0, 8) if i < 12 else (0, 4, 8, 12))
        if i >= 4: P("cho", choir(CHO[c], 16.4 * q16, "う" if i < 8 else "あ", 120, 300), t(b), -2 + .25 * i)
    P("bm", boom(), t(BR), -3)
    for j, (b, q) in enumerate(((3, 6), (3, 10), (3, 14), (4, 1.5), (4, 5), (4, 9), (5, 0), (5, 3), (5, 5), (6, 0))): P("wg", wing(.32 - .012 * j, 40 + j), t(BR + b, q), -5 + .7 * j if j < 8 else -1 - 3 * (j - 8), .9 - .1 * j)      # 遠くから、肩へ
    P("ht", eq(cut(smp("Cajon_hit1_fff_rr1"), .2, 120), lp(300)), t(ST + 2, 0), 0, 0); [P("ht", eq(cut(smp("Cajon_hit1_fff_rr1"), .2, 120), lp(300)), t(ST + b, q), v, 0) for b, q, v in ((1, 8, -3), (1, 10.5, -7), (2, 4, -1), (2, 6.5, -5), (2, 12, 0), (2, 14.5, -4))]      # どきどき
    # ---- 最後のサビ: 雨も飴も、いっしょに ふる
    [P("ht", eq(cut(smp("Cajon_hit1_fff_rr1"), .2, 120), lp(300)), t(C3, q), v, 0) for q, v in ((0, 0), (2.5, -4), (8, 0), (10.5, -4))]; [P("bl", candy_(int(N_(n)), 1), t(C3 + 1, q), 0, p_) for q, n, p_ in ((3, "B5", -.3), (7, "F#6", .3))]
    P("bm", boom(), t(C3 + 2), 1); P("cr", CR, t(C3 + 2), 1, .2); candies(C3 + 2, 0, 26, 30, 2); P("rn", rain(4 * BAR), t(C3 + 8), -7)
    for i in range(2, 32):
        b = C3 + i; c = SEQ[b]; soft = 16 <= i < 24; end = i == 31
        if not end: P("wd" if not soft else "pd", wide(WD[c], BAR * .97, 1.0, "saw_keys" if not soft else "dark_wide", 12, 180), t(b), 0 + (1 if i >= 24 else 0)); P("cho", choir(CHO[c], 16.4 * q16, "あ" if not soft else "う"), t(b), (-2, 0, -2, 1)[i // 8])
        kt(b, ((0, 6, 10) if i % 2 == 0 else (0, 6)) if i < 8 else (0, 6, 8) if i < 16 or i >= 24 else (0, 8))
        if i in (3, 6, 7, 10, 11, 14, 15, 22, 23, 26, 27): candies(b, 0 if i % 2 else 6, 9 if i % 2 else 5, 15 if i % 2 else 10, -1)
        if i >= 24 and not end: candies(b, 0, 5, 16, -4, 9)
        if 16 <= i < 24: tools(b, i, 1, False, -4)
    for b in (C3 + 8, C3 + 16, C3 + 24): P("cr", CR, t(b), -5, -.3); P("bm", boom(), t(b), -3)
    # ---- おわり
    P("bm", boom(), t(CO), -1); P("cr", CR, t(CO), 0, .2)
    for i in range(8):
        b = CO + i; P("wd", wide(WD[SEQ[b]], BAR * (.97 if i < 7 else .5), 1.0, "saw_keys", 12, 180), t(b), -2); kt(b, (0, 6, 10) if i % 2 == 0 else (0, 6))
        if i % 2: candies(b, 6, 6, 10, -1)
    P("bm", boom(), t(CO + 8), 0); P("cr", CR, t(CO + 8), 0, .2); P("wd", wide(WD["D"], .9 * BAR, 1.0, "saw_keys", 12, 500), t(CO + 8), 0); candies(CO + 8, 0, 12, 16, 0)
    for b in (CO + 9, CO + 10): [P("br", broom(j % 2 == 0, 4 * q16 * 1.15, 700 + b * 8 + j), t(b, j * 4), -3, .8 * np.sin(np.pi / 2 * j)) for j in range(4)]; [P("sp", spoon((0, 3)[b % 2]), t(b, q), -2, .3) for q in (0, 6, 12)]
    P("rn", rain(1.9 * BAR), t(CO + 11, 12), 1); candies(CO + 11, 12, 14, 26, 0, 4)
def band():
    KT.clear()
    # ---- 前奏: なべを まぜながら、呪文をとなえる → 「雨！」→ かみなり → しーん → 飴が、ぱらぱら
    P("dr_", fade(eq(wide("D2 A2 D3 A3", 5.2 * BAR, 1.0, "dark_wide", 600, 300), lp(1400)), 600, 200), t(0), 0)
    for b in range(5):
        for j in range(4 if b < 4 else 8): l = (4 if b < 4 else 2) * q16; P("br", broom(j % 2 == 0, l * 1.15, 900 + b * 8 + j), t(b, j * (4 if b < 4 else 2)), -1 + b * .6, .8 * np.sin(2 * np.pi * (j / 4)))      # ぐるぐる回る（左右に）
        for q, v in ((0, 0), (6, -2), (12, -1)) if b < 4 else ((0, 0), (4, 0), (8, 1), (12, 2)): P("sp", spoon((0, 3, 5)[b % 3]), t(b, q), v, .3); P("bk", book(), t(b, q), v - 1)
        if b < 4: [P("bt", bottle(N_(n)), t(b, q), -3, p_) for q, n, p_ in ((14, ("D6", "F6", "A6", "C7")[b], .6),)]
    P("th", thunder(), t(6) - .02, 0); P("rn", rain(1.15 * BAR), t(5, 12), 0); P("bm", boom(), t(6), -1)
    for q, n, p_, g in ((4, "F#6", -.3, 0), (9, "B6", .5, 0), (11, "D7", -.7, -2), (13, "A6", .2, -1), (14.5, "F#7", .8, -2)): P("cd", candy_(int(N_(n)), int(q)), t(7, q), g + 6, p_)
    # ---- 前奏の本番
    P("bm", boom(), t(RF), 0); P("cr", CR, t(RF), 0, .2); P("cr", CR, t(RF + 8), -3, -.3); candies(RF, 0, 14, 16, 0)
    for i in range(16):
        b = RF + i; c = SEQ[b]; P("wd", wide(WD[c], BAR * .97, 1.0, "saw_keys", 12, 180), t(b), -2)
        if i in (3, 7, 11): candies(b, 8, 8, 12, -1)
        KT.extend([t(b, q) for q in ((0, 6, 10) if i % 2 == 0 else (0, 6))])
    # ---- Aメロ
    for i in range(18): tools(VA + i, i, 1 if i >= 4 else 0, i in (3, 7, 11, 15), 0)
    for b in (VA + 10, VA + 11): candies(b, 0, 7, 16, -4, 3, "B5 E6 G#6 B6 E7")      # 星をならべて、名前を書く
    for i in range(16, 20): P("pd", wide(WD[SEQ[VA + i]], BAR * .97, 1.0, "dark_wide", 60, 200), t(VA + i), -3 + (i - 16))
    # ---- Bメロ
    for i in range(10):
        b = PR + i; P("pd", wide(WD[SEQ[b]], BAR * (.97 if i < 9 else .3), 1.0, "dark_wide", 40, 200), t(b), .3 * i); KT.extend([t(b, q) for q in (0, 4, 8, 12)] if i < 8 else [t(b)])
        if 4 <= i < 8: P("cho", choir({"G": "B4 D5 F#5", "GSd": "B4 D5 F5"}[SEQ[b]], 16.4 * q16, "う"), t(b), -3)
    P("br", broom(True, .55, 5), t(PR + 9, 8), 3, 0); [P("sp", spoon(k), t(PR + 11, q), 1, 0) for k, q in ((0, 0), (0, 4), (5, 8))]
    # ---- サビ: 雨
    P("th", thunder(2.7, 9), t(CH) - .02, 1); P("rn", rain(1.75 * BAR), t(CH, 1), 2); P("bm", boom(), t(CH), -1); P("dr_", eq(wide("B1 F#2 B2 F#3", 1.7 * BAR, 1.0, "dark_wide", 60, 60), lp(1100)), t(CH), -1); [P("bl", candy_(int(N_(n)), 1), t(CH + 1, q), g, p_) for q, n, g, p_ in ((6, "B5", 0, -.3), (9, "F#6", 0, .3))]      # 「飴が」の所は、声と鈴だけ。上がる2つの音を、はっきり聞かせる
    # ---- 飴
    P("bm", boom(), t(CH + 2), 1); P("cr", CR, t(CH + 2), 1, .2); candies(CH + 2, 0, 26, 30, 2)
    for b in (CH + 8, CH + 16, CH + 24): P("cr", CR, t(b), -7, -.3); P("bm", boom(), t(b), -4)
    for i in range(2, 32):
        b = CH + i; c = SEQ[b]; stop = i in (18, 19, 31)
        if not stop: P("wd", wide(WD[c], BAR * .97, 1.0, "saw_keys", 12, 180), t(b), 0); P("cho", choir(CHO[c], 16.4 * q16), t(b), 0 if i >= 16 else -2)
        KT.extend([t(b, q) for q in (((0, 6, 10) if i % 2 == 0 else (0, 6)) if i < 16 else (0, 6, 8) if not stop else (0,))])
        if i in (3, 6, 7, 10, 11, 14, 15, 22, 23, 26, 27): candies(b, 0 if i % 2 else 6, 9 if i % 2 else 5, 15 if i % 2 else 10, -1)
    # ---- サビのあと
    P("bm", boom(), t(PO), -1); P("cr", CR, t(PO), 0, .2)
    for i in range(8):
        b = PO + i; P("wd", wide(WD[SEQ[b]], BAR * (.97 if i < 7 else .5), 1.0, "saw_keys", 12, 180), t(b), -2); KT.extend([t(b, q) for q in ((0, 6, 10) if i % 2 == 0 else (0, 6))])
        if i % 2: candies(b, 6, 6, 10, -1)
    if not os.environ.get("ONE"): second()
    if os.environ.get("ONE"): P("bm", boom(), t(END), 0); P("cr", CR, t(END), 0, .2); P("wd", wide(WD["D"], 1.4 * BAR, 1.0, "saw_keys", 12, 900), t(END), 0); candies(END, 0, 12, 24, 0)
STEM = {"kit": -15.5, "bass": -17.5, "bst": -17, "sub": -18, "pno": -23, "fc": -21, "oj": -18.5, "pop": -21}
def stems():
    a = int(round((s.o + T0 - s.head) * SR))
    for k in STEM:
        f = f"{BAND}/{k}.flac"
        if not os.path.exists(f) or "b_" + k in os.environ.get("TSKIP", "").split("+"): continue
        with sf.SoundFile(f) as h:
            i = max(0, a); h.seek(min(i, h.frames)); x = h.read(s.n + min(0, a), dtype="float32", always_2d=True); x = np.vstack([np.zeros((-a, 2), F), x]) if a < 0 else x; s.T["b_" + k] = pad(st(x), s.n)
def voices():
    g = F_.sing(T, sCons=2.3, hCons=2.9); V = {}; fr = lambda N, b, z=999: [e for e in N if t(b) - .01 <= e[0] < t(z) - .01]; dn = lambda N, k: [(a, d, p + k, w, f) for a, d, p, w, f in N]
    one = bool(os.environ.get("ONE")); L2 = [] if one else V2_ + P2_ + C2_ + BR_ + C3_ + END_; V["lead"] = g(IN_ + AME + V1 + P1 + C1 + L2, 2, "cute"); big = fr(P1, PR + 10) + fr(C1, CH + 2) + ([] if one else fr(P2_, P2 + 8) + fr(C2_, C2 + 2) + fr(BR_, BR + 12) + fr(C3_, C3 + 2)); V["dl"], V["dr"] = g(IN_ + big, 3, "cute", glide=.06), g(IN_ + big, 4, "cute", glide=.035)
    V["hs"] = g(harm(fr(P1, PR + 4, PR + 7) + fr(P1, PR + 10) + fr(C1, CH + 2) + ([] if one else fr(P2_, P2 + 4) + fr(C2_, C2 + 2) + fr(BR_, BR + 4) + fr(C3_, C3 + 2))), 5, "cute"); V["hi"] = g(harm(fr(C1, CH + 12, CH + 16) + fr(C1, CH + 20, CH + 24) + fr(C1, CH + 28) + ([] if one else fr(C2_, C2 + 4, C2 + 8) + fr(C2_, C2 + 20, C2 + 24) + fr(C2_, C2 + 28) + fr(C3_, C3 + 4, C3 + 16) + fr(C3_, C3 + 20)), 3, 5), 6, "soft"); V["low"] = g(dn(IN_ + AME + fr(C1, CH, CH + 2), -12), 7, "cute"); V["cp"] = g(CHOP if not one else fr(CHOP, 0, PO + 9), 8, "cute")
    if not one: V["sk2"] = g(SK2 + END2, 9, "cute"); V["ss"] = g(SS, 10, "cute")
    return V
LV = {"dr_": -21, "br": -29, "sp": -25, "bk": -19, "ld": -26, "bt": -26, "th": -19.5, "rn": -31, "bm": -20, "cr": -29, "cd": -23, "bl": -19, "rb": -19, "sk_": -29, "tk": -27, "wg": -27, "ht": -21, "wd": -26, "cho": -28.5, "pd": -23, "sk": -21, **{"b_" + k: v for k, v in STEM.items()}}
VLV = -12.8; MADO = tuple(a + b for a, b in zip(LIKED, (2.2, 1.0, -.2, -1.0, -1.2, -1.0, -1.4, -.6, -.5)))
def flip_back(G, a, z):      # 「傘を さかさに」: 伴奏も、逆さまに（逆回し）
    i, j = int((t(*a) - s.o) * SR), int((t(*z) - s.o) * SR)
    if 0 <= i and j <= s.n:
        for k in G: G[k][i:j] = fade(G[k][i:j][::-1].copy(), 6, 6)
def tangle(G, b, q, L, n):      # 「言葉が からまる」: 伴奏が、同じ所で つっかえる
    i, l = int((t(b, q) - s.o) * SR), int(L * q16 * SR)
    if 0 <= i and i + n * l <= s.n:
        for k in G: x = fade(G[k][i:i + l].copy(), 2, 5); G[k][i:i + n * l] = np.vstack([semi(x, 0) for _ in range(n)])[:n * l]
def mixdown(V, out, log=print):
    stems(); kt = sorted(KT); D_ = lambda x, a=.4, r=.09: s.duck(x, kt, a, .01, r); rv = lambda x, a, sec, **k: x + hall(x, sec, **{"lo": 350, **k})[:s.n] * a
    FX = {"dr_": lambda x: rv(x, .2, 2.4), "br": lambda x: rv(x, .08, .8), "sp": lambda x: rv(x, .12, .9), "bk": lambda x: x, "ld": lambda x: rv(x, .1, .9), "bt": lambda x: rv(x, .3, 2.0, lo=600), "th": lambda x: rv(x, .4, 3.0, lo=60, hi=3500), "rb": lambda x: rv(x, .3, 2.4, lo=80, hi=3500), "sk_": lambda x: rv(x, .12, 1.0), "tk": lambda x: rv(x, .22, 1.6), "wg": lambda x: rv(x, .35, 2.4), "ht": lambda x: x, "rn": lambda x: rv(x, .2, 1.6), "bm": lambda x: rv(x, .25, 2.4, lo=60, hi=3000), "cr": lambda x: rv(x, .12, 1.8), "cd": lambda x: rv(x, .4, 2.6, lo=700), "bl": lambda x: rv(x, .5, 2.6, lo=700), "wd": lambda x: D_(rv(eq(x, hp(160), pk(700, -3, .8), lp(9500)), .2, 2.2), .6, .17),
          "cho": lambda x: D_(rv(eq(x, hp(240), lp(9500)), .35, 2.6), .35, .15), "pd": lambda x: D_(rv(eq(x, hp(150), lp(6500)), .16, 2.0), .45, .14), "sk": lambda x: rv(x, .1, 1.4), "b_kit": lambda x: rv(comp(x, -22, 3, 8, 90, 2, .5), .05, 1.0, lo=300), "b_bass": lambda x: body(eq(x, hp(32)), .8), "b_bst": lambda x: body(eq(x, hp(32), lp(1700, 2)), .6), "b_sub": lambda x: x, "b_pno": lambda x: rv(eq(x, hp(170), pk(420, -2, .9)), .1, 1.4), "b_fc": lambda x: D_(rv(eq(x, hp(170), pk(700, -2, .8)), .14, 1.9), .55, .16), "b_oj": lambda x: D_(rv(x, .16, 1.8), .2), "b_pop": lambda x: rv(eq(x, hp(200)), .1, 1.2)}
    bus = lambda k: {"b_kit": "dr", "bk": "dr", "sp": "dr", "ld": "dr", "b_bass": "lo", "b_bst": "lo", "b_sub": "lo", "bm": "lo", "th": "fx", "rn": "fx", "rb": "fx", "ht": "fx", "bl": "bell"}.get(k, "mus"); RP = {"b_bass": [(0, 0), (C3 + 8, -2), (C3 + 16, 0)]} if not os.environ.get("ONE") else {}
    G = F_.tracks(LV, FX, RP, bus); [G.setdefault(k, np.zeros((s.n, 2), F)) for k in ("dr", "lo", "mus", "fx", "bell")]; flip_back({k: G[k] for k in ("dr", "lo", "mus")}, (CH + 9, 0), (CH + 9, 8)); [tangle({k: G[k] for k in ("dr", "lo", "mus")}, b + 6, 8, 2, 4) for b in (CH, C2)]; cu = s.ramp([(0, 0)] + [e for b, k in ((CH, 5.6), (C2, 5.6), (C3, 2)) for e in ((t(b + 1, k), 0), (t(b + 1, k + .4), -60), (t(b + 2) - .004, -60), (t(b + 2) - .001, 0))] + [(s.full + 999, 0)]); G = {k: v * (cu if k != "bell" else 1) for k, v in G.items()}; mus, fx_ = G["mus"], G["fx"] + G.pop("bell")
    veq = lambda x, h=115: eq(st(x), hp(h), pk(2700, -2, .7), hs(5500, -1.5)); on = lambda k: np.abs(V[k]).max() > 1e-4; fx = lambda k, L_, p=0.0, h=230, d=4: 0 if not on(k) else pan(F_.lv("v_" + k, veq(vox(V[k], d, .4), h), L_), p)
    QD, QM, QY = F_.steps([(0, 0), (CH + 2, -.6), (PO, 0), (C2 + 2, -.6), (BR, 0), (C3, -.6), (CO, 0)]), F_.steps([(0, 0), (VA, -.6), (PR, -1.2), (CH, 0), (CH + 2, -1.6), (PO, 0), (V2, -.6), (P2, -1.2), (C2, 0), (C2 + 2, -1.6), (BR, -1.2), (C3, -1.6), (CO, 0)]), F_.steps([(0, -1), (RF, .3), (VA, -1), (PR, -.8), (CH, -.6), (CH + 2, .8), (PO, .4), (V2, -1), (P2, -.6), (C2, -.6), (C2 + 2, .8), (BR, -.4), (BR + 8, .2), (ST, .2), (C3, 1.0), (CO, .5), (CO + 9, -.6)])
    if V is None: vo = mus * 0; mx = clip(G["dr"], 1.0, .6) + G["lo"] + mus + fx_
    else:
        ld = F_.lv("v_lead", veq(vox(V["lead"], 3.5)), VLV) if on("lead") else mus * 0; vo = ld + (fx("sk2", -21, .4) + fx("ss", -17, 0) if "sk2" in V else 0) + fx("dl", -25, -.9) + fx("dr", -25, .9) + fx("hs", -25, .15) + fx("hi", -28, -.2) + fx("low", -25, 0, 90); vo = vo + hall(vo, 1.9, 22, 420, 7500)[:s.n] * .09 + (F_.lv("v_far", eq(hall(st(V["lead"]), 3.2, 40, 450, 5000)[:s.n], hp(350)), -27) * F_.steps([(0, 0), (5, 6), (RF, 0), (CH, 3), (CH + 2, 0), (BR, 4), (ST, -30), (C3, 0), (CO + 9, 4)]) if on("lead") else 0); vo = vo * F_.steps([(0, 0), (VA, .8), (CH, 1.5), (CH + 4, .9), (PO, 0), (V2, .5), (C2, 1.5), (C2 + 4, .9), (BR, .6), (C3, 1.2), (C3 + 2, 1.0), (CO, 0)])
        mus = mus + (F_.lv("v_cp", rv(ott(veq(vox(V["cp"], 5), 300), .4), .18, 1.4), -15.5) if on("cp") else 0); e = np.clip((20 * np.log10(envf(vo, 5, 140) + 1e-6) + 34) / 14, 0, 1); mid = eq(mus, bp(800, 6000, 1)); DK = 20 * np.log10(F_.steps([(0, 5), (VA, 9), (CH, 10.5), (PO, 5), (V2, 8), (C2, 10.5), (BR, 8), (C3, 10.5), (CO, 5)]))[:, 0]; mus = mus - mid * (1 - dB(-DK * e))[:, None].astype(F); dm = eq(G['dr'], bp(1400, 9500, 1)); G['dr'] = G['dr'] - dm * (1 - dB(-7 * e))[:, None].astype(F); hi_ = eq(mus, hp(6500, 1)); mus = mus - hi_ * (1 - dB(-8 * e))[:, None].astype(F); mx = clip(G["dr"], 1.0, .6) * QD + (G["lo"] + mus) * QM + fx_; F_.loud(vo, mx, ((0, 4), (24, 30), (32, 42), (44, 54), (56, 58), (58, 64), (64, 72), (72, 80), (80, 87), (V2, V2 + 14), (P2, P2 + 8), (C2 + 2, C2 + 8), (C2 + 8, C2 + 16), (C2 + 16, C2 + 31), (BR, BR + 14), (C3, C3 + 8), (C3 + 8, C3 + 16), (C3 + 16, C3 + 24), (C3 + 24, C3 + 31)), log)
    y = (mx + vo) * QY
    i, j, L = int((t(ST, 1.6) - s.o) * SR), int((t(ST + 2) - s.o) * SR), int(.42 * SR)      # 時間が止まる: 鳴っている音ぜんぶが、ぐにゃっと下がって止まり、しーんとなる
    if 0 <= i and j <= s.n and not os.environ.get("ONE"): z = glide(y[i:i + L].copy(), 1.0, .06, .8); m = min(len(z), L); y[i:j] = 0; y[i:i + m] = fade(z[:m], .1, 60)
    q = out.rsplit(".", 1)[0]; sf.write(q + "-mx.wav", mx, SR, subtype="FLOAT"); sf.write(q + "-vo.wav", vo, SR, subtype="FLOAT"); return F_.finish(y, out, [pk(180, .5, .8), pk(320, -1, .9), hs(9000, 1.0)], 900, log, MADO, -7.0), vo
if __name__ == "__main__" and "mix" in sys.argv:
    import time; tm = time.time(); V = voices() if "inst" not in sys.argv else None; print("歌", round(time.time() - tm), "秒", flush=True); band(); print("音の種類", len(s.T), round(time.time() - tm), "秒", flush=True); y, vo = mixdown(V, sys.argv[sys.argv.index("mix") + 1]); print("長さ", round(len(y) / SR, 1), "秒", round(time.time() - tm), "秒")
