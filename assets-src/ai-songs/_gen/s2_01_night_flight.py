#!/usr/bin/env python3
# 「Night Flight」（仮）— 重音テト（キュート）。155・ロ短調 → サビは短3度上のニ短調（旭さんの元の曲の調）。144小節・約3分45秒
# 物語: 手をつないでいる間だけ、空を飛べる二人。冷たい手を取ったら、かかとが、ふわりと浮いた。夜の街の上を、朝まで飛ぶ
#   強い風で、手がはなれかけて、二人は しずみはじめる → もう一度つかむ → 朝、屋上に降りる。足がついても、手は、つないだまま
# 芯: 旭さんの 11/30 10:20 の曲（155・ニ短調・ボカロの歌）の、特徴と流れ（音の並びは手元に無いので、写していない）
#   ・歌と太鼓だけで始まる → 8小節あとに鍵盤 → また8小節あとに低音（元の曲の流れ） ・旋律は、5度の音（イ）のまわりから動かない。同じ音の連打
#   ・鍵盤の「4度下がる → 6度上がる → 3度下がる」の形。ここでは左右に跳ばして、羽ばたきにする ・和音は 変ロadd9 → ニm7 → ハsus4 → ヘ
# この曲だけの所:
#   ・はじめは、二人の心臓の音。左と右で、ばらばらに打っている。手をつないだ瞬間に、そろって、そのまま4つ打ちのキックになる
#   ・高く上がるほど、調が上がる（ロ短調 → ニ短調）。風の所では、指が1本はなれるたびに、半音ずつ落ちる。もう一度つかむと、さっきより高い調。さいごに降りる時は、調も、もとに降りてくる
import sys, os, functools; _H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_H, os.path.join(_H, "../../../tools/neo"), os.path.join(_H, "../../../tools/surge")]
from full import *
from trial import t_, osc, nz, saw, S2, LP
import hard_set as HS
V1, V2, PR, CO, HK, VC, VD, PD, CD, SO, WN, SL, FC, LD, END = 2, 10, 18, 26, 42, 50, 58, 66, 74, 90, 98, 106, 110, 134, 144
s = Song(155, END, tail=2.0); F_ = Full(s, "/tmp/s2n"); T = Teto(); t = s.t; q16 = s.b / 4; R = np.random.default_rng(9); P = lambda *a, **k: s.put(*a, **k)
# ==================== 歌 ====================
TR = int(os.environ.get("TR", "-3")); KO = 0; N_ = lambda n: float(n2m(n)) + TR + KO if isinstance(n, str) else float(n)     # ぜんたいを、短3度 下げる（サビの歌を、旭さんの元の曲と同じ ニ短調に。変イの高い声が、とがったため）
L = lambda b, w, p_, k, fl={}, e=2.8: [(a, d, p + TR, x, f) for a, d, p, x, f in LP(s, b, w, p_, k, fl, e, gap=6)]
# 旋律の書き直し（2026-12-29 18時。8分音符ばかりで、山の形が前の曲と似ていた）: 1音ずつ、長さも手で書く（かな/音/16分いくつ分/しるし。R は休み。| は小節の区切り）
#   ・Aメロ: 5度の音（イ）のまわりで、話すように。「ふわり」「ひらりと」「街」だけ、大きく跳ぶ
#   ・サビ: 「ゆび・と ゆび・で」は、短い音から4度上の長い音へ、2回（指と指が、ふれる）。言葉の高い低いに合わせて跳ぶ
from melo import TX
X_ = lambda b, w, up=0: TX(s, b, w, up + TR)
VA1 = X_(V1, "つ/A4/1 め/A4/1 た/A4/2 い/G4/2 R2 き/A4/1 み/A4/1 の/A4/2 R2 て/C5/2 | お/A4/2 R2 と/D5/3 れ/A4/1 ば/F4/4 R4") + X_(V1 + 2, "か/A4/2 か/A4/2 と/A4/1 が/A4/2 R1 ふ/C5/2 わ/F5/4 り/D5/2 | R2 う/Bb4/1 い/A4/1 て/A4/1 い/A4/2 く/D5/6 R3") \
    + X_(V1 + 4, "が/D5/2 い/D5/1 と/D5/1 お/C5/2 が/A4/2 R2 ち/F5/2 い/D5/1 さ/C5/1 く/A4/2 | R2 な/G4/1 る/Bb4/5 R8") + X_(V1 + 6, "R1 だ/A4/1 れ/C5/2 も/C5/2 ま/D5/2 だ/A4/2 R2 き/G4/1 づ/C5/2 い/A4/1 | て/A4/1 R1 い/G4/1 な/A4/1 い/D4/6 R6")
VA2 = X_(V2, "で/A4/1 ん/A4/1 せ/A4/1 ん/A4/1 お/A4/2 R2 ひ/D5/1 ら/F5/4 り/C5/1 と/C5/1 R1 | よ/A4/1 け/D5/3 て/A4/6 R6") + X_(V2 + 2, "ね/G4/2 む/C5/1 る/C5/1 ま/C5/2 ち/F5/2 お/D5/2 R2 み/C5/1 お/D5/1 ろ/D5/2 | し/Bb4/1 て/A4/7 R8") \
    + X_(V2 + 4, "し/D5/1 ん/D5/1 ご/D5/2 お/D5/1 の/D5/1 R1 あ/F5/2 お/C5/2 お/C5/2 つ/A4/1 な/D5/2 | い/D5/1 で/C5/7 R8") + X_(V2 + 6, "ふ/C5/2 た/C5/1 り/C5/1 だ/D5/1 け/F5/3 の/D5/2 R2 み/C5/1 ち/D5/3 | に/C5/1 し/D5/1 た/A4/8 R6")
UE = lambda b: X_(b, "R2 も/D5/2 お/D5/1 す/D5/1 こ/F5/3 し/D5/1 R2 た/G5/3 か/F5/1 | く/D5/8/v R8") + X_(b + 2, "R2 も/E5/2 お/E5/1 す/E5/1 こ/G5/3 し/E5/1 R2 と/A5/3 お/G5/1 | く/E5/8/v R8")
PR1 = UE(PR) + X_(PR + 4, "き/D5/1 み/F5/1 の/F5/2 R1 か/F5/1 み/G5/3 に/D5/2 R1 つ/F5/2 き/G5/2 | が/E5/2 ひ/E5/2 か/G5/2 る/C5/6 R4") + X_(PR + 6, "て/F5/1 の/Ab5/1 ひ/Ab5/3 ら/F5/1 が/Eb5/2 R2 あ/Eb5/1 た/F5/1 た/F5/2 か/Ab5/2 | い/G5/7/v R9")
HNS = [-1, 3, 6, 8, 10, 12]
def te(b, up=0): return [(a, d, p + up, w, f) for a, d, p, w, f in L(b, "て お つ な い で", "C5 C5 C5 Eb5 C5 Bb4", HNS, {0: "!"}, 3.4) + L(b + 1, "て お つ な い で", "C5 C5 C5 F5 Eb5 C5", HNS, {0: "!", 5: "v"}, 3.6)]
YB = "ゆ/Eb5/2 び/Ab5/2 と/Eb5/1 R1 ゆ/Eb5/2 び/Ab5/2 で/F5/2 R2 そ/G5/2 | ら/Eb5/1 お/C5/1 と/Eb5/2 ぶ/C5/6/v R6"; KM = "き/F5/1 み/F5/1 と/F5/2 い/Ab5/2 れ/F5/1 ば/Eb5/3 R2 こ/C5/1 わ/G5/3 | く/Eb5/1 な/F5/1 い/C5/7/v R7"; YR = "よ/G5/3 る/Eb5/1 の/Eb5/2 う/Eb5/1 え/G5/1 お/G5/2 R2 か/G5/2 け/Eb5/1 て/Eb5/1 | R1 ゆ/Eb5/1 こ/G5/3 お/F5/6/v R5"
CH1 = te(CO) + X_(CO + 2, YB) + X_(CO + 4, KM) + X_(CO + 6, YR) + te(CO + 8) + X_(CO + 10, "つ/Eb5/1 き/Ab5/3 も/Eb5/2 R2 ち/G5/2 い/Eb5/1 さ/Eb5/1 く/C5/2 R2 | み/F5/2 え/Eb5/1 て/Eb5/1 く/C5/2 る/Eb5/5/v R5") \
    + X_(CO + 12, "あ/F5/2 さ/Eb5/1 が/C5/1 く/Ab5/2 る/F5/2 ま/Eb5/1 で/Eb5/2 R1 お/Eb5/2 り/G5/2 | な/Bb5/3 い/G5/1 で/Eb5/6/v R6") + X_(CO + 14, "ふ/C5/1 た/F5/1 り/F5/1 の/F5/1 ま/Ab5/2 ま/F5/2 で/Eb5/2 R2 い/Eb5/2 た/G5/2 | い/F5/1 か/Eb5/1 ら/F5/10/v R4")
# ---- 2番: 雲の上 → 夜のはし
VC1 = X_(VC, "く/A4/2 も/A4/1 の/G4/1 う/A4/1 え/A4/1 わ/A4/3 R2 し/D5/2 ず/A4/1 か/A4/2 | だ/G4/2 ね/F4/6 R8") + X_(VC + 2, "き/A4/1 み/A4/1 の/A4/2 い/C5/2 き/A4/2 が/G4/2 R2 き/F4/1 こ/A4/1 え/A4/2 | る/D5/9 R7") \
    + X_(VC + 4, "と/Bb4/1 お/D5/1 い/D5/2 ま/D5/1 ち/F5/3 が/D5/2 R1 ほ/C5/2 し/D5/1 に/D5/2 | な/F5/3 る/A4/6 R7") + X_(VC + 6, "ふ/A4/2 る/C5/1 さ/A4/1 と/A4/1 も/G4/3 R2 あ/C5/1 の/C5/1 へ/D5/1 ん/D5/2 か/C5/1 | な/A4/8 R8")
VD1 = X_(VD, "な/G4/1 が/Bb4/1 れ/D5/2 ぼ/Bb4/1 し/Bb4/1 お/A4/2 R2 お/A4/1 い/C5/1 こ/E5/3 し/C5/1 | て/A4/9 R7") + X_(VD + 2, "よ/F5/3 る/D5/1 の/C5/2 は/C5/1 し/D5/1 が/D5/2 R2 み/E5/2 え/C5/1 て/C5/1 | き/D5/1 た/G5/8 R7") \
    + X_(VD + 4, "あ/D5/1 の/D5/1 さ/D5/1 き/D5/1 ま/D5/1 で/Bb4/3 R2 い/C5/1 け/F5/2 る/F5/1 か/D5/2 | な/C5/8 R8") + X_(VD + 6, "ふ/D5/2 た/D5/2 り/D5/1 な/F5/2 ら/D5/3 R2 い/C5/1 け/G5/3 | る/E5/1 よ/E5/1 ね/C5/7 R7")
PR2 = UE(PD) + X_(PD + 4, "か/D5/1 ぜ/F5/2 の/F5/2 お/F5/1 と/G5/3 が/D5/2 R1 か/D5/1 わ/E5/3 | り/E5/1 だ/G5/3 す/C5/6 R6") + X_(PD + 6, "ゆ/F5/2 び/Ab5/2 さ/Ab5/2 き/F5/1 が/Eb5/2 R1 つ/Eb5/2 め/F5/2 た/Ab5/2 | い/G5/7/v R9")
CH2 = te(CD) + X_(CD + 2, "き/Eb5/1 み/F5/1 の/F5/2 て/Ab5/3 だ/Eb5/1 け/Eb5/2 R2 た/G5/3 よ/Eb5/1 | り/Eb5/1 だ/C5/1 よ/C5/7/v R7") + X_(CD + 4, "つ/Eb5/1 よ/Ab5/2 い/F5/1 か/Eb5/2 ぜ/F5/1 が/F5/3 R2 ふ/Ab5/2 い/F5/1 て/Eb5/1 | き/F5/1 て/C5/8/v R7") \
    + X_(CD + 6, "ま/Eb5/1 ち/Ab5/2 の/F5/2 R1 あ/Eb5/1 か/G5/2 り/G5/2 R1 と/Eb5/1 お/G5/1 く/G5/2 | な/G5/3 る/Eb5/1 よ/F5/6/v R6") + te(CD + 8) + X_(CD + 10, "い/Ab5/2 き/Eb5/1 も/Eb5/1 で/Eb5/1 き/F5/1 な/F5/1 い/Eb5/3 R2 は/Eb5/1 や/G5/3 | さ/Eb5/1 で/C5/1 も/Eb5/7/v R7") \
    + X_(CD + 12, "ひ/Eb5/1 と/F5/2 り/C5/1 に/C5/1 し/F5/2 な/Ab5/2 い/F5/3 R1 や/Eb5/1 く/G5/2 | そ/Bb5/3 く/G5/1 お/Eb5/6/v R6") + X_(CD + 14, "こ/C5/1 の/F5/1 ゆ/F5/1 び/F5/2 に/F5/3 R2 か/Ab5/3 た/F5/1 く/Eb5/2 | む/Eb5/1 す/G5/2 ん/G5/1 だ/F5/9/v R3")
# ---- 風: 指が1本はなれるたびに、半音ずつ落ちる
def tr(N, k): return [(a, d, p + k, w, f) for a, d, p, w, f in N]
WD = X_(WN, "ゆ/C5/1 び/Eb5/2 が/C5/2 R1 ひ/C5/2 と/Eb5/2 つ/Bb4/2 R2 は/C5/2 | な/C5/1 れ/Bb4/2 て/Ab4/6/\\ R7") + X_(WN + 2, "ゆ/C5/1 び/Eb5/2 が/C5/2 R1 ふ/C5/2 た/Eb5/2 つ/Bb4/2 R2 は/C5/2 | な/C5/1 れ/Bb4/2 て/Ab4/6/\\ R7", -1) \
   + X_(WN + 4, "き/C5/1 み/Eb5/2 の/C5/2 R1 こ/C5/2 え/Eb5/2 が/Bb4/2 R2 と/C5/2 | お/C5/1 く/Bb4/2 て/Ab4/6/\\ R7", -2) + X_(WN + 6, "ふ/F4/2 た/A4/2 り/A4/2 し/A4/2 ず/F4/1 か/F4/1 に/E4/3 R1 し/D4/1 ず/F4/1 | ん/F4/1 で/E4/2 く/D4/9/v R4")
SI = X_(SL + 1, "R2 て/A4/2 お/D4/1 R1 の/D4/1 ば/A4/4 し/A4/1 て/F4/4/v") + X_(SL + 3, "も/A4/2 お/A4/2 い/C5/2 ち/F5/3 ど/D5/6/v R1")
# ---- もう一度つかむ: さっきより高い調で
CH3 = te(FC, 2) + X_(FC + 2, YB, 2) + X_(FC + 4, KM, 2) + X_(FC + 6, YR, 2) + te(FC + 8, 2) + X_(FC + 10, "あ/Ab5/3 さ/Eb5/1 の/Eb5/2 ひ/Eb5/1 か/G5/2 り/Eb5/1 え/Eb5/2 R1 か/G5/2 け/Eb5/1 | て/Eb5/1 ゆ/C5/1 く/Eb5/8/v R6", 2) \
    + X_(FC + 12, "か/Eb5/1 ぜ/F5/1 が/F5/2 ふ/Ab5/3 い/F5/1 た/Eb5/1 ら/Eb5/3 R2 て/G5/2 | お/Eb5/1 R1 に/Eb5/1 ぎ/Bb5/3 る/G5/6/v R4", 2) + X_(FC + 14, "ふ/C5/1 た/F5/1 り/F5/1 の/F5/1 ま/Ab5/2 ま/F5/2 で/Eb5/2 R2 お/Eb5/1 り/G5/3 | る/Eb5/1 か/Eb5/1 ら/F5/6/v R8", 2) \
    + te(FC + 16, 2) + X_(FC + 18, "あ/Ab5/3 さ/Eb5/1 が/Eb5/2 き/G5/3 て/Eb5/1 も/C5/3 R2 こ/Eb5/1 | の/F5/1 ま/F5/1 ま/F5/2 で/Eb5/6/v R6", 2) + X_(FC + 20, "や/Eb5/1 ね/Ab5/3 の/Eb5/2 う/Eb5/1 え/F5/1 に/F5/3 R2 お/Eb5/1 り/Ab5/2 | る/F5/1 ま/Eb5/1 で/C5/7/v R7", 2) \
    + X_(FC + 22, "き/F5/1 み/F5/1 の/F5/2 て/Ab5/4 お/Eb5/4 R4 | き/F5/1 み/G5/1 の/G5/2 て/Bb5/4/! お/G5/6/v R2", 2)
LA = X_(LD + 2, "あ/A4/1 し/C5/2 が/A4/2 じ/D5/3 め/A4/1 ん/A4/1 に/A4/3 R1 つ/C5/2 | い/A4/1 て/G4/1 も/F4/7 R7") + X_(LD + 5, "て/C5/3 お/A4/1 つ/F4/1 な/A4/1 い/A4/1 だ/A4/3 R1 ま/G4/1 ま/A4/10/v R10")
if __name__ == "__main__" and "words2" in sys.argv:
    def cut_(N): C = [[N[0]]]; [C[-1].append(b) if b[0] - a[0] - a[1] < .3 else C.append([b]) for a, b in zip(N, N[1:])]; return C
    for N in [N for S_ in (VA1, VA2, PR1, CH1[12:], VC1, VD1, PR2[16:], CH2[12:], WD, SI, CH3[45:], LA) for N in cut_(S_)]: a0 = N[0][0] - .5; x = eq(st(vox(st(T.sing([(a - a0, d, p, w, *f) for a, d, p, w, *f in N], N[-1][0] + N[-1][1] - a0 + .6, "cute", sCons=1.9, hCons=2.9)), 4)), pk(2700, -2, .7), hs(5500, -1.5)); print("".join(e[3] for e in N), "→", words(x), flush=True)
# ==================== 和音 ====================
CH = {"Bb": ("A#1", "F3 A#3 C4 D4 A4"), "Dm": ("D2", "F3 A3 C4 E4 A4"), "Csus": ("C2", "G3 C4 D4 F4 A#4"), "C": ("C2", "G3 C4 D4 E4 A#4"), "F": ("F1", "F3 A3 C4 G4 A4"), "Gm": ("G1", "F3 A#3 D4 A4 A#4"), "Am": ("A1", "G3 C4 E4 G4 B4"), "Db": ("C#2", "F3 G#3 C4 D#4 G#4"), "Ebs": ("D#2", "G#3 A#3 C#4 D#4 G#4"),
      "Fm": ("F1", "G#3 C4 D#4 G4 C5"), "Ab": ("G#1", "G#3 C4 D#4 A#4 C5"), "Cm": ("C2", "G3 A#3 D#4 G4 C5"), "Gb": ("F#1", "F3 A#3 C4 G#4 C#5"), "Eb": ("D#2", "G3 A#3 D#4 F4 A#4")}
CP = {c: {round(N_(n)) % 12 for n in v[1].split()} | {round(N_(v[0])) % 12} for c, v in CH.items()}
SEQ = {**dict(zip(range(V2, PR), "Bb Dm Csus F Bb Dm Csus F".split())), **dict(zip(range(PR, CO), "Gm Gm Am Am Bb C Db Ebs".split())), **dict(zip(range(CO, HK), "Db Fm Ebs Ab Db Fm Ebs Cm Db Fm Ebs Ab Db Eb Fm Fm".split())), **dict(zip(range(HK, VC), "Db Fm Ebs Ab Db Fm Gb Gb".split())),
       **dict(zip(range(VC, VD), "Bb Dm Csus F Bb Dm Csus F".split())), **dict(zip(range(VD, PD), "Gm Am Bb C Gm F Bb C".split())), **dict(zip(range(PD, CD), "Gm Gm Am Am Bb C Db Ebs".split())), **dict(zip(range(CD, SO), "Db Fm Ebs Ab Db Fm Ebs Cm Db Fm Ebs Ab Db Eb Fm Fm".split())), **dict(zip(range(SO, WN), "Db Eb Fm Ab Db Eb Fm Fm".split())),
       **dict(zip(range(WN, SL), "Db Fm Db Fm Db Fm Bb Dm".split())), **dict(zip(range(SL, FC), "Dm Dm Dm F".split())), **dict(zip(range(FC, LD), "Db Fm Ebs Ab Db Fm Ebs Cm Db Fm Ebs Ab Db Eb Fm Eb Db Fm Ebs Ab Db Fm Ebs Ebs".split())), **dict(zip(range(LD, END), "Fm Fm Bb Dm Csus F Bb Dm Bb Dm".split()))}
SH = {**{WN + 2: -1, WN + 3: -1, WN + 4: -2, WN + 5: -2}, **{b: 2 for b in range(FC, LD)}, LD: 1}      # 小節ごとの、調の上げ下げ（高度）
def chord_at(sec): return SEQ.get(int((sec - s.head) / (16 * q16) + .02), "Dm")
def harm(N, lo=-9, hi=-3): sh = lambda a: SH.get(int((a - s.head) / (16 * q16) + .02), 0); return [(a, d, next((p + k for k in sorted(range(lo, hi + 1), key=lambda k: abs(abs(k) - 4)) if round(p - sh(a) + k) % 12 in CP[chord_at(a)]), p - 5 if hi < 0 else p + 5), w, "") for a, d, p, w, f in N]
def key_(o): global KO; KO = o
# ==================== 音 ====================
def rel(x, d, r): n, m = int(d * SR), int(r * SR); y = x[:n + m].copy(); k = len(y) - n; y[n:] *= (np.cos(np.linspace(0, np.pi / 2, k))[:, None] ** 1.5).astype(F) if k > 0 else 1; return y
@functools.lru_cache(None)
def tone(fn, m, sec=1.6): return norm(getattr(HS, fn)(m, sec).astype(F))
@functools.lru_cache(None)
def _wing(m):      # 羽ばたく鍵盤: 電子ピアノの当たり＋録音のカリンバ
    u = t_(1.6); f = hz(m); md = np.sin(2 * np.pi * f * u) * (1.9 * np.exp(-u / .14) + .35); y = np.sin(2 * np.pi * f * u + md) * np.exp(-u / .42) + .10 * np.sin(2 * np.pi * f * 7.02 * u) * np.exp(-u / .05); y2 = np.sin(2 * np.pi * f * 1.0035 * u + md * .8) * np.exp(-u / .5)
    return norm(mixn(np.stack([y, y2], 1).astype(F) * .7, eq(pad(st(rec("Kalimba", m)), int(1.6 * SR)), hp(400)) * .3))
def wing(m, d, v): return rel(_wing(int(m)), min(1.2, d + .05), .18) * v
def hop(m, d, v): return mixn(rel(tone("pulse_glide", int(m)), d, .12), eq(keys("knight", int(m), .7, d + .2), hp(400), hs(7000, 3)) * .3) * v
def supers(ns, d, a0=8500, a1=2600, a=8, z=60):      # のびる和音: ノコギリ波の鍵盤＋暗くて広い和音（鋭いスーパーソウは、音がにごったので、やめた）
    o = 0; K = ns.split(); m = int((d + .02) * SR)
    for i, n in enumerate(K): o = o + pad(pan(rel(tone("saw_keys", int(N_(n)), 3.2), d, .02), (-.85, .7, -.35, .85, .2)[i % 5]) + pan(rel(tone("dark_wide", int(N_(n)), 4.2), d, .02), (.6, -.6, .3, -.8, 0)[i % 5]) * .5, m)
    u = np.arange(m) / SR; return fade(sweep(eq(o * .3, hp(180)), a1 + (a0 - a1) * np.exp(-u / .5), "lp", .7), a, z)
BA = (float(os.environ.get("BA0", ".5")), float(os.environ.get("BA1", "3")))
ms = lambda x, m, sd=0.0: (lambda c: c * dB(m) + (x - c) * dB(sd))(x.mean(1, keepdims=True))      # まん中と、左右の差の、大きさを変える
@functools.lru_cache(None)
def roll(m, d, br):      # うねる低音: 1音ずつ、開き方がちがう
    u = t_(d); f = hz(m + 5 * np.exp(-u / .006)); y = osc(f) * .85; w = sweep(S2(saw(f) * .5 + saw(f * 1.003, .4) * .5), 240 + br * (.3 + .7 * np.exp(-u / .06)), "lp", .9); return fade(clip(mixn(S2(y), eq(w, hp(95)) * BA[0]), BA[1], .8), 1, 14)
def kik(m): return fade(norm(HS.punch_kick(m).astype(F)), .1, 40)
def heart(v=1.0): u = t_(.3); return fade(mixn(S2(osc(50 + 36 * np.exp(-u / .03)) * np.exp(-u / .085)), eq(cut(smp("Cajon_hit1_fff_rr1"), .2, 120), lp(320)) * .3), 3, 80) * v
def snare(): u = t_(.22); return fade(tin(clip(punch(mixn(S2(osc(205 + 90 * np.exp(-u / .007)) * np.exp(-u / .05)) * .5, eq(cut(smp("sn_generic"), .16, 100), hp(240)) * .6, eq(cut(smp("elec_mid_snare"), .14, 90), hp(1200), hs(7000, 2)) * .5), 5, 0), 4, .7), .1, 1.4, .08)[:int(.24 * SR)], .2, 90)
SN = snare(); RM = fade(mixn(eq(cut(smp("elec_wood"), .08, 55), hp(500)) * .7, eq(cut(smp("perc_snap2"), .08, 50), hp(1500)) * .25), .1, 40)
HH = [fade(eq(cut(smp(n), .045, 30), hp(6500, 3)), .3, 14) for n in ("hat_tap", "hat_zan", "hat_star")]; OP = fade(eq(cut(smp("hat_zild"), .2, 130), hp(6000, 3), lp(13000)), .5, 90); CR = fade(eq(cut(smp("drum_splash_soft"), 1.8, 1200), hp(900)), .3, 900); RD = fade(eq(cut(smp("ride_via"), .5, 300), hp(3000)), .3, 260)
SHK = [fade(eq(cut(smp(n), .07, 40), hp(4500)), 2, 24) for n in ("Mid_ShakerHighFaster_Down_rr2", "Mid_Shaker_Slap_rr1")]
def wind(sec, f0=500, f1=2600, p0=-.8, p1=.8, seed=1):      # 耳もとを、すぎていく風
    u = t_(sec); x = u / sec; e = np.sin(np.pi * np.clip(x, 0, 1)) ** 1.6; y = sweep(nz(sec + .01, seed)[:len(u)], f0 + (f1 - f0) * e, "lp", .7) * e[:, None].astype(F); q = p0 + (p1 - p0) * x; return fade(eq(y, hp(250)) * np.stack([np.cos((q + 1) * np.pi / 4), np.sin((q + 1) * np.pi / 4)], 1).astype(F), 60, 120) * .5
WG = {"Bb": "A#4 F4 D5 A#4", "Dm": "F4 C4 A4 F4", "Csus": "C5 G4 F5 C5", "F": "F4 C4 A4 F4", "Gm": "D5 A#4 F5 D5", "Am": "C5 G4 E5 C5", "C": "C5 G4 E5 C5", "Db": "C#5 G#4 F5 C#5", "Ebs": "D#5 A#4 G#5 D#5", "Fm": "G#4 D#4 C5 G#4", "Ab": "G#4 D#4 C5 G#4", "Cm": "D#5 A#4 G5 D#5", "Eb": "D#5 A#4 G5 D#5", "Gb": "F5 C#5 A#5 F5"}      # 4度下がる → 6度上がる → 3度下がる
@functools.lru_cache(None)
def _uu(): return st(T.sing([(.05, 3.6, "G4", "う", "0")], 3.9, "soft", seed=37))[int(.4 * SR):int(3.4 * SR)]
def air_(ns, sec, a=600, z=900):      # テトの「う」で作る、夜の空気のような和音
    o = 0; n = int(sec * SR)
    for i, x in enumerate(ns.split()): y = semi(_uu(), N_(x) - 67); y = np.tile(np.vstack([y, y[::-1]]), (n // (2 * len(y)) + 1, 1))[:n]; o = o + pan(y, (-.8, .7, -.3, .4)[i % 4])
    return fade(o, a, z) * .5
KT = []
def wings(b, c, g=0.0, up=0, z=16, tr="wg"):      # 羽ばたき: 左・右・左・右
    n = [N_(x) + up for x in WG[c].split()]
    for i, q in enumerate((0, 2, 3, 6, 8, 10, 11, 14)):
        if q < z: P(tr, wing(n[(0, 1, 2, 3, 0, 1, 2, 1)[i]] + (12 if i in (6,) else 0), (1.6, .9, 2.4, 1.6, 1.6, .9, 2.4, 1.6)[i] * q16, (1, .7, .92, .74, .95, .7, 1, .76)[i]), t(b, q) + R.normal(0, .003), g + R.normal(0, .5), (-.75, .75)[i % 2])
def ep(b, c, qs, d=1.5, g=0.0): [P("ep", sum(pad(pan(wing(N_(n), d * q16, .8), (-.4, .3, -.1, .5, 0)[i % 5]), int((d * q16 + .3) * SR)) for i, n in enumerate(CH[c][1].split())) * .4, t(b, q) + R.normal(0, .003), g + R.normal(0, .4)) for q in qs]
def bass(b, c, pat, g=0.0, amp=1.0):      # 16文字: o＝根音・O＝オクターブ上・5＝5度・7＝短7度・.＝休み
    r = N_(CH[c][0]); r = r - 12 if r > 40 else r
    for i, x in enumerate(pat):
        if x == ".": continue
        n = next((j for j in range(i + 1, 16) if pat[j] != "."), 16); sw = .5 + .5 * np.sin(2 * np.pi * ((b % 4) * 16 + i) / 64 - 1.2); P("ba", roll(int(r + {"o": 0, "O": 12, "5": 7, "7": 10, "3": 3, "2": 2, "4": 5}[x]), round(min(n - i, 3) * q16 * .92, 4), round(300 + 2300 * sw * amp, -1)), t(b, i), g + (0 if i % 4 else -1.5))
def dr(b, k="X...X...X...X...", sn="", rm="", h="", op="", sh="", rd="", g=0.0, m=29):
    for i, x in enumerate(k): (P("kick", kik(m), t(b, i), g + {"X": 0, "x": -4, "o": -8}[x]), KT.append(t(b, i)) if x != "o" else None) if x != "." else None
    for pat, tr, xs, p, w in ((sn, "sn", [SN], 0, {"X": 0, "x": -6, "o": -13}), (rm, "rim", [RM], -.3, {"X": 0, "x": -5, "o": -10}), (h, "hat", HH, .35, {"X": 0, "x": -4, "o": -9}), (op, "op", [OP], .2, {"X": 0, "x": -4}), (sh, "sh", SHK, -.45, {"X": 0, "x": -4, "o": -8}), (rd, "rd", [RD], .4, {"X": 0, "x": -4})):
        for i, x in enumerate(pat):
            if x != ".": P(tr, xs[i % len(xs)], t(b, i) + R.normal(0, .0015), g + w[x] + (R.normal(0, .6) if tr != "sn" else 0), p * (1 if tr != "hat" else (-1) ** i))
def voices():
    V = {}; g = F_.sing(T, sCons=1.9, hCons=2.9); V["lead"] = g(VA1 + VA2 + PR1 + CH1 + VC1 + VD1 + PR2 + CH2 + WD + SI + CH3 + LA, 2, "cute"); big = CH1 + PR1[-10:] + CH2 + PR2[-9:] + CH3; V["dl"], V["dr"] = g(big, 3, "cute", glide=.06), g(big, 4, "cute", glide=.035); V["hs"] = g(harm(CH1[12:46] + CH1[58:] + CH2[12:46] + CH2[58:] + CH3[12:46] + CH3[58:93] + CH3[105:]), 5, "cute"); V["hp"] = g(harm(PR1 + VA2[23:], -9, -3) + [(a, d, next(p - k for k in (3, 4, 5) if round(p - TR - k) % 12 in {2, 4, 5, 7, 9, 10, 0}), w, "") for a, d, p, w, f in VA1[24:]] + harm(PR2 + VD1[22:], -9, -3), 6, "cute"); V["far"] = V["lead"] * 1.0; return V
def band():
    KT.clear()
    # 0〜1: 二人の心臓。左と右で、ばらばら → 手をつないだ瞬間（2小節めの頭）に、そろう
    for i, x in enumerate((.35, 2.75, 5.0, 7.0)): P("ht", heart(), t(0) + x * s.b, -3 + i * .8, -.85); P("ht", heart(.7), t(0) + (x + .32) * s.b, -5 + i * .8, -.85)
    for i, x in enumerate((1.45, 3.55, 5.45, 7.0)): P("ht", heart(), t(0) + x * s.b, -3 + i * .8, .85); P("ht", heart(.7), t(0) + (x + .32) * s.b, -5 + i * .8, .85)
    P("wd", wind(3.4, 300, 900, -.6, .6, 3), t(0, 2), -6); P("wd", wind(2.6, 300, 1800, .9, -.9, 4), t(V1) - 1.3, 0)
    # 2〜9: 歌と太鼓だけ
    for i in range(8): dr(V1 + i, sn="", rm=("....X.......X..o", "....X..o....X.o.")[i % 2] if i >= 2 else "", h="..x...x...x...x." if i >= 4 else "", sh=("x.ox.ox.x.ox.ox.", "x.ox.oxox.ox.oxo")[i % 2] if i >= 6 else "", g=-1.5 if i < 4 else -.8); [P("ht", heart(), t(V1 + i, q), -8) for q in (0, 8) if i < 4]
    P("wd", wind(2.2, 400, 2400, -.9, .9, 5), t(V2) - 1.2, 0); P("cr", CR, t(V2), -4, .3)
    P("air", air_("D4 A4", 16 * 4 * q16), t(V1 + 2), -4); P("air", air_("D4 A4 D5", 16 * 4 * q16, 300, 300), t(V1 + 6) - .3, 0)
    # 10〜17: 鍵盤が入る（羽ばたき）
    for i in range(8): b = V2 + i; c = SEQ[b]; wings(b, c, -1.5 if i < 4 else 0); ep(b, c, (2, 6, 10, 14) if i % 4 != 3 else (2, 5, 10, 13), g=-2 + .25 * i); dr(b, sn=("....X.......X...", "....X.......X..o")[i % 2] if i < 7 else "....X..x..X.X.Xx", h=("..x.o.x.o.x.o.x.", "..x.o.x...x.oox.")[i % 2], sh="x.ox.ox.x.ox.ox.", op="" if i < 4 else "..x...x...x...x.", g=-.4)
    P("wd", wind(2.2, 400, 2600, .9, -.9, 6), t(PR) - 1.2, 0); P("cr", CR, t(PR), -3, -.3)
    # 18〜25: 低音が入る。2小節ごとに、高くなる
    PB = ("o.oo.oo.o.oo.oO.", "o.oo.oo.O.oo.o5.", "o.oo.oo.o.oo.oO.", "o.oo.oo.O.oo.7O.", "o.oo.oo.o.oo.oO.", "o.oo.oo.O.oo.oO.", "o.......o.....o.", "o...............")
    CB = ("o.oo.oo.o.oo.oO.", "o.oo.oo.O.oo.5O.", "o.oo.oo.o.oo.oO.", "o.oo.oo.O.o.7.5.")
    def pre_(X):
        for i in range(8):
            b = X + i; c = SEQ[b]; bass(b, c, PB[i], amp=.45 + .08 * i); wings(b, c, -2 if i < 6 else 0, 0, 16 if i < 7 else 4); P("sw", supers(CH[c][1], 16 * q16, 2500 + 900 * i, 900 + 350 * i, 60, 60), t(b), -4 + .5 * i) if i < 7 else P("sw", supers(CH[c][1], 7.4 * q16, 9000, 4000, 5, 40), t(b), 0)
            if i < 6: ep(b, c, (2, 6, 10, 14), g=-1); dr(b, sn="....X.......X..o" if i < 5 else "....X...X.X.XxXx", h="..x.o.x.o.x.o.xo", sh="xxoxxoxoxxoxxoxo", op="..x...x...x...x.")
            elif i == 6: dr(b, k="X.......X.....x.", sn="........X.......", h="x.o.x.o.x.o.x.oo")
            else: dr(b, k="X...............", sn="X.......")
        P("ht", heart(1.2), t(X + 7, 10), 3, 0); P("ht", heart(.8), t(X + 7, 11.6), 2, 0); P("wd", wind(2.0, 400, 3200, -.9, .9, 7), t(X + 8) - 1.15, 1)
    pre_(PR)
    # 26〜41: サビ。調が、短3度 上がる
    def cho_(X, n=16, wd=0.0):
        for i in range(n):
            b = X + i; c = SEQ[b]; hook = i % 8 in (0, 1); bass(b, c, CB[i % 4] if i % 16 < 14 or i >= 16 else ("o.oo.oo.o.oo.oo.", "o..o..o..o..o.o.")[i % 16 - 14], amp=1.0)
            P("sw", supers(CH[c][1], 16 * q16, 9500, 3600), t(b), 0) if not hook else [P("sw", supers(CH[c][1], d * q16, 9500, 4200, 4, 40), t(b, q), 0) for q, d in ((0, 1.7), (14, 1.7))]
            wings(b, c, -3 if not hook else -5, 0); ep(b, c, (2, 6, 10, 14), g=-6) if not hook else None
            dr(b, k=("X...X...X...X...", "X...X...X...X.x.", "X...X...X...X...", "X..xX...X..xX...")[i % 4], sn=("....X.......X...", "....X.......X..o")[i % 2] if i % 8 != 7 else "....X..x..X.XxXx", h="..x.o.x.o.x.o.xo", op="..X...X...X...X.", sh="xxoxxoxoxxoxxoxo", rd="")
            if wd and i >= 4 and i % 2 == 0: P("wd", wind(2.4, 400, 2200 + 120 * i, (-.9, .9)[i // 2 % 2], (.9, -.9)[i // 2 % 2], 20 + i), t(b, 8), wd + .25 * i)
        P("cr", CR, t(X), 0, .3); P("cr", CR, t(X + 8), 0, -.3); P("wd", wind(2.0, 400, 3000, .9, -.9, 8), t(X + 8) - 1.1, 0)
    cho_(CO)
    # 42〜49: 歌の合間。オクターブで跳ぶシンセ
    HP = ("F5 . F5 F4 . F5+C6 . F4 | D#5 . D#6 D#5 C5 . D#5 F5", "G5 . G5 G4 . G5+C6 . G4 | F5 . F6 F5 D#5 . C5 D#5", "G#5 . G#5 G#4 . G#5+D#6 . G5 | F5 . D#5 D#6 . F5 . G5", "C6 . C6 C5 . G#5+C6 . C5 | A#5 . G#5 G5 . D#5 F5 G5", "F5 . F5 F4 . F5+G#5 . F4 | C6 . C5 C6 G#5 . F5 G#5", "G5 . G5 G4 . G5+C6 . G4 | D#6 . C6 A#5 . G#5 . G5", "A#5 . A#5 A#4 . F5+C#6 . A#4 | C6 . C6 C5 . G#5 . F5", "A#5 . F5 . C#6 . A#5 . | F5+C6 . . . . . . .")
    def hops(b, row, g=0.0):
        K = row.replace("|", " ").split()
        for j, x in enumerate(K):
            if x == ".": continue
            d = next((k for k in range(j + 1, 16) if K[k] != "."), 16) - j; [P("hp", hop(N_(n), min(d, 3) * q16 * .9, (1.0, .74, .86, .78)[j % 4] if e == 0 else .6), t(b, j) + R.normal(0, .002), g + R.normal(0, .4), (.18, -.18)[j % 2]) for e, n in enumerate(x.split("+"))]
    for i in range(8):
        b = HK + i; c = SEQ[b]; bass(b, c, CB[i % 4] if i < 6 else ("o..o..o.o..o..o.", "o.......o.......")[i - 6]); P("sw", supers(CH[c][1], 16 * q16, 9500, 3000), t(b), -1); hops(b, HP[i])
        dr(b, k="X...X...X...X..." if i < 7 else "X...............", sn="....X.......X..o" if i < 6 else "....X...X...X.X." if i == 6 else "", h="..x.o.x.o.x.o.xo" if i < 7 else "", op="..X...X...X...X." if i < 7 else "", sh="xxoxxoxoxxoxxoxo" if i < 7 else "", rd="X...X...X...X..." if i < 6 else "")
    P("cr", CR, t(HK), 0, .3); P("cr", CR, t(HK + 7), -3, 0); [P("ht", heart(), t(HK + 7, q), v, 0) for q, v in ((8, 0), (9.6, -3), (16, -2), (17.6, -5))]; P("wd", wind(3.0, 300, 1600, -.7, .7, 9), t(HK + 7), -3)
    # 50〜65: 2番。雲の上は、静か（鍵盤と、声の空気だけ）→ 後ろ半分で、低音と太鼓がもどる
    for i in range(16):
        b = VC + i; c = SEQ[b]; wings(b, c, -4 + .25 * i); ep(b, c, (0, 6, 10) if i < 8 else (2, 6, 10, 14), 2.4 if i < 8 else 1.5, g=-2)
        if i % 4 == 0: P("air", air_(("D4 F4 A4 C5", "D4 A4 C5 F5", "D4 G4 A#4 D5", "F4 A#4 D5 G5")[i // 4], 4 * 16 * q16, 300, 400), t(b), 1 if i < 8 else -1)
        if i < 8: dr(b, k="X.......X......." if i < 4 else "X...X...X...X...", rm="....x.......x..." if i >= 4 else "", sh="x.ox.ox.x.ox.ox." if i >= 2 else "", g=-4 + .3 * i)
        else: bass(b, c, ("o.....o.o.....o.", "o.....o.o..o..5.", "o.oo..o.o.oo..O.", "o.oo.oo.O.oo.oO.")[(i - 8) // 2], g=-1.5, amp=.35 + .06 * (i - 8)); dr(b, sn=("....X.......X...", "....X.......X..o")[i % 2] if i < 15 else "....X..x..X.XxXx", h="..x.o.x.o.x.o.x.", op="..x...x...x...x." if i >= 12 else "", sh="x.ox.ox.x.ox.ox.", g=-.6)
    P("wd", wind(2.4, 300, 1500, .8, -.8, 10), t(VD) - 1.3, -2); P("cr", CR, t(VD), -4, .3)
    pre_(PD); cho_(CD, 16, -2.0)
    # 90〜97: いちばん高い所。オクターブで跳ぶシンセが、のぼっていく
    H2 = ("F4 . F5 F4 G#4 . G#5 G#4 | C5 . C6 C5 G#4 . F4 G#4", "G4 . G5 G4 A#4 . A#5 A#4 | D#5 . D#6 D#5 A#4 . G4 A#4", "G#4 . G#5 G#4 C5 . C6 C5 | F5 . F6 F5 C5 . G#4 C5", "D#5 . D#6 D#5 C5 . C6 C5 | G#5 . G#5+D#6 . G5 . D#5 G5", "F5 . F6 F5 C#5 . C#6 C#5 | G#5 . G#5+C6 . F5 . G#5 F5", "G5 . G5+A#5 . D#5 . D#6 D#5 | A#5 . A#5+D#6 . G5 . A#5 C6", "C6 . C6 C5 . G#5+C6 . C5 | D#6 . C6 A#5 . G#5 . C6", "F6 . . F5 . . G#5 . | C6 . . . . . . .")
    for i in range(8):
        b = SO + i; c = SEQ[b]; bass(b, c, CB[i % 4] if i < 7 else "o..o..o.o......."); P("sw", supers(CH[c][1], 16 * q16, 9500, 3000 + 300 * i), t(b), -1); hops(b, H2[i], .5); wings(b, c, -4) if i < 7 else None
        dr(b, k="X...X...X...X..." if i < 7 else "X...X...X.......", sn=("....X.......X..o", "....X..o....X.o.")[i % 2] if i < 7 else "....X...XxXx....", h="..x.o.x.o.x.o.xo" if i < 7 else "", op="..X...X...X...X." if i < 7 else "", sh="xxoxxoxoxxoxxoxo")
    P("cr", CR, t(SO), 1, .3); P("cr", CR, t(SO + 4), -3, -.3)
    # 98〜105: 強い風。指が1本はなれるたびに、半音ずつ落ちて、楽器がへっていく
    for i in range(8):
        b = WN + i; c = SEQ[b]; key_(SH.get(b, 0)); P("sw", supers(CH[c][1], 16 * q16, 5200 - 550 * i, 2200 - 230 * i, 60, 120), t(b), -2 - .6 * i) if i < 6 else None; wings(b, c, -1 - .5 * i, 0, 16 if i < 6 else 8) if i < 7 else None
        if i < 4: bass(b, c, ("o.oo.oo.o.oo.oo.", "o.oo..o.o.oo..o.", "o.....o.o.....o.", "o.......o.......")[i], g=-1, amp=.5 - .1 * i); dr(b, k=("X...X...X...X...", "X...X...X...X...", "X.......X.......", "X...............")[i], h="..x.o.x.o.x.o.x." if i < 2 else "", g=-1.5 - .8 * i)
        P("wd", wind(2.6, 350, 3400 - 230 * i, (-1, 1)[i % 2], (1, -1)[i % 2], 40 + i), t(b, 2), 5 - .7 * i); P("air", air_(("G#3 C4 D#4", "G#3 C4 D#4", "G#3 C4 D#4", "G#3 C4 D#4", "G#3 C4 D#4", "G#3 C4 D#4", "F3 A#3 D4", "F3 A3 D4")[i], 16.5 * q16, 200, 300), t(b), -1)
    key_(0); [P("ht", heart(), t(WN + 4) + x * s.b, -4 + .3 * k, p_) for k, (x, p_) in enumerate(((0, -.3), (0.1, .3), (2, -.5), (2.25, .5), (4, -.6), (4.5, .6), (6, -.75), (6.7, .75), (8.2, -.85), (9.1, .85), (10.6, -.85), (11.7, .85), (13.2, -.85), (14.5, .85)))]
    # 106〜109: 音がなくなる。はなれた二人の心臓だけ。「手をのばして」「もういちど」
    for k, (x, p_) in enumerate(((.4, -.85), (1.6, .85), (3.1, -.85), (4.6, .85), (6.4, -.85), (7.6, .85), (9.3, -.7), (10.1, .7), (11.7, -.5), (12.1, .5), (13.5, -.25), (13.65, .25))): P("ht", heart(), t(SL) + x * s.b, -3 + .35 * k, p_)
    P("air", air_("D4 A4", 34 * q16, 400, 700), t(SL + 1), 0); P("air", air_("F4 A4 C5 D5", 14 * q16, 200, 60), t(SL + 3), 2); P("wd", wind(2.4, 300, 2600, 0, 0, 60), t(FC) - 1.5, 1)
    # 110〜133: もう一度つかむ。さっきより、もう1音 高い調で
    key_(2); cho_(FC, 24); [hops(FC + 16 + i, HP[i], -7) for i in range(6)]; P("cr", CR, t(FC + 16), 0, .3)
    # 134〜143: 降りる。調も、もとの高さへ。二人の心臓は、そろったまま
    for i in range(10):
        b = LD + i; c = SEQ[b]; key_(SH.get(b, 0)); wings(b, c, -1 - .3 * i, 0, 16 if i < 9 else 4); ep(b, c, (0, 6, 10) if i < 8 else (0,), 2.4 if i < 8 else 9, g=-1 - .2 * i)
        if i < 2: bass(b, c, "o.....o.o.....o." if i == 0 else "o.......o.......", g=-2, amp=.4); P("sw", supers(CH[c][1], 16 * q16, 5000, 2000, 30, 200), t(b), -4 - 2 * i)
        if i < 9: [P("ht", heart(1.1 if q in (0, 8) else .75), t(b, q), (0 if q in (0, 8) else -3) - .25 * i, 0) for q in (0, 1.6, 8, 9.6)]
    key_(0); P("cr", CR, t(LD), -2, 0); P("air", air_("D4 F4 A4 C5", 8 * 16 * q16, 500, 2200), t(LD + 2), 0); P("wd", wind(3.0, 300, 1200, .6, -.6, 61), t(LD + 1), -4)
LV = {"ht": -23, "wd": -33, "kick": -16.5, "rim": -25, "sn": -20.5, "hat": -32, "op": -30.5, "sh": -33, "rd": -34, "cr": -30, "wg": -21, "ep": -23, "ba": -17.5, "sw": -21.5, "hp": -16.5, "air": -29}
VLV = -12.8; MADO = tuple(a + b for a, b in zip(LIKED, (2.6, 1.0, -.3, -1.4, -1.5, -1.4, -2.2, -.9, -1.0)))
def mixdown(V, out, log=print):
    kt = sorted(KT); D_ = lambda x, a=.5, r=.09: s.duck(x, kt, a, .01, r); rv = lambda x, a, sec, **k: x + hall(x, sec, **{"lo": 350, **k})[:s.n] * a
    FX = {"air": lambda x: rv(eq(x, hp(200), lp(7000)), .6, 3.4), "ht": lambda x: rv(x, .12, 1.8, lo=120), "wd": lambda x: rv(x, .2, 2.0), "rim": lambda x: rv(x, .2, 1.8), "sn": lambda x: rv(x, .1, 1.1), "hat": lambda x: rv(x, .05, .6), "op": lambda x: rv(x, .06, .8), "sh": lambda x: rv(x, .05, .6), "rd": lambda x: rv(x, .1, 1.2), "cr": lambda x: rv(x, .12, 1.8), "wg": lambda x: D_(rv(eq(x, hp(220)), .26, 2.4), .3), "ep": lambda x: D_(rv(eq(x, hp(200)), .16, 1.8), .35), "ba": lambda x: D_(body(x, .9), .7, .1), "sw": lambda x: D_(rv(ms(eq(x, pk(700, -3, .8), pk(2600, -2, .8)), float(os.environ.get("SWM", "-4")), 1), .14, 2.0), .7, .13), "hp": lambda x: D_(rv(eq(ott(x, .3), hs(3500, 3)), .15, 1.9), .2)}
    G = F_.tracks(LV, FX, {}, lambda k: {"kick": "dr", "sn": "dr", "rim": "dr", "ba": "lo", "ht": "lo"}.get(k, "mus"))
    veq = lambda x, h=115: eq(st(x), hp(h), pk(2700, -2, .7), hs(5500, -1.5)); fx = lambda k, L_, p=0.0, h=230, d=4: 0 if np.abs(V[k]).max() < 1e-4 else pan(F_.lv("v_" + k, veq(vox(V[k], d, .4), h), L_), p)
    if V is None: vo = G["mus"] * 0; mx = clip(G["dr"], 1.0, .6) + G["lo"] + G["mus"]
    else:
        ld = F_.lv("v_lead", veq(vox(V["lead"], 4)), VLV); vo = ld + fx("dl", -22, -.9) + fx("dr", -22, .9) + fx("hs", -24, .15) + fx("hp", -23, -.2); vo = vo + hall(vo, 1.8, 22, 420, 7500)[:s.n] * .08 + F_.lv("v_far", eq(hall(st(V["far"]), 3.4, 40, 500, 6000)[:s.n], hp(400)), -25) * s.ramp([(0, 2.5), (t(V2) - .1, 2.5), (t(V2), 0), (t(PR), -1), (t(CO) - .05, -1), (t(CO), -6), (t(VC) - .05, -6), (t(VC), 1.5), (t(VD), 0), (t(CD) - .05, -1), (t(CD), -6), (t(WN) - .05, -6), (t(WN + 3), 1), (t(SL), 4), (t(FC) - .1, 4), (t(FC), -5), (t(LD), -4), (t(LD + 2), 3), (s.full, 3)])
        e = np.clip((20 * np.log10(envf(vo, 5, 140) + 1e-6) + 34) / 14, 0, 1); mus = G["mus"]; mid = eq(mus, bp(750, 5200, 1)); mus = mus - mid * (1 - dB(-5.5 * e))[:, None].astype(F); mx = clip(G["dr"], 1.0, .6) + (G["lo"] + mus) * s.ramp([(0, 0), (t(V2) - .1, 0), (t(V2), -1.0), (t(PR) - .1, -1.0), (t(PR), -1.5), (t(CO) - .1, -1.5), (t(CO), -2.0), (t(HK) - .1, -2.0), (t(HK), 0), (t(VD) - .1, 0), (t(VD), -.6), (t(PD) - .1, -.6), (t(PD), -1.4), (t(CD) - .1, -1.4), (t(CD), -2.0), (t(SO) - .1, -2.0), (t(SO), 0), (t(FC) - .1, 0), (t(FC), -2.4), (t(LD) - .1, -2.4), (t(LD), 0)]); F_.loud(vo, mx, ((2, 6), (6, 10), (10, 18), (18, 26), (26, 34), (34, 42), (50, 58), (58, 66), (66, 74), (74, 82), (82, 90), (98, 102), (102, 106), (110, 118), (118, 126), (126, 134), (136, 142)), log)
    y = (mx + vo) * s.ramp([(0, 1), (t(V1), 0), (t(V1) + .1, -2.5), (t(V2), -2.2), (t(PR), -1.6), (t(CO) - .3, -.6), (t(CO) - .05, .6), (t(VC) - .1, .6), (t(VC), -2.4), (t(VD), -1.8), (t(PD), -1.6), (t(CD) - .3, -.6), (t(CD) - .05, .6), (t(WN), .8), (t(WN + 4), -.6), (t(SL), -1.5), (t(FC) - .1, -.8), (t(FC), 1.2), (t(LD), 1.0), (t(LD + 2), -.8), (s.full, -.5)]); q = out.rsplit(".", 1)[0]; sf.write(q + "-mx.wav", mx, SR, subtype="FLOAT"); sf.write(q + "-vo.wav", vo, SR, subtype="FLOAT")
    return F_.finish(y, out, [pk(180, 1.0, .8), pk(320, -1, .9), hs(9000, 1.0)], 900, log, MADO, -7.5), vo
if __name__ == "__main__" and "mix" in sys.argv:
    import time; t0 = time.time(); V = voices() if "inst" not in sys.argv else None; V = V and {k: v * (0 if k in os.environ.get("VSKIP", "").split(",") else 1) for k, v in V.items()}; print("歌", round(time.time() - t0), "秒", flush=True); band(); print("音の種類", len(s.T), round(time.time() - t0), "秒", flush=True); y, vo = mixdown(V, sys.argv[sys.argv.index("mix") + 1]); print("長さ", round(len(y) / SR, 1), "秒", round(time.time() - t0), "秒")
if __name__ == "__main__" and "words" in sys.argv:
    for nm, N in [(f"句{i}", N) for i, N in enumerate((VA1[:12], VA1[12:24], VA1[24:35], VA1[35:], VA2[:12], VA2[12:23], VA2[23:35], VA2[35:], PR1[:8], PR1[8:16], PR1[16:28], PR1[28:], CH1[:12], CH1[12:23], CH1[23:34], CH1[34:46], CH1[58:70], CH1[70:82], CH1[82:]))]:
        a0 = N[0][0] - .5; x = eq(st(vox(st(T.sing([(a - a0, d, p, w, *f) for a, d, p, w, *f in N], N[-1][0] + N[-1][1] - a0 + .6, "cute", sCons=1.9, hCons=2.7)), 4)), pk(2700, -2, .7), hs(5500, -1.5)); print(nm, "".join(e[3] for e in N), "→", words(x), flush=True)
