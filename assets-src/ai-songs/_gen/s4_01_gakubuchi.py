#!/usr/bin/env python3
# 「額縁の外へ」（仮）— 重音テト（キュート）。148・変ロ長調で書いて、2つ下げて歌う（変イ長調）
# 物語: 絵の中の女の子が、毎週見に来る男の子に会いたくて、額から飛び出す。百年、ほほえむだけだった。「さわらないでください」の札が、いつも横にある。男の子が「あした、遠くへ行く」と言った日、額のふちに手をかけて、外へ走る。絵の具は、まだ ぬれている
#   （2番）海の絵・冬の絵・まつりの絵・夜の絵の中を、走りぬける（4小節ごとに、曲の世界が まるごと変わる）。色がこぼれて、2回めのサビでは、鳴る音の種類が、4小節ごとに1つずつ消えていく
#   （駅）鉛筆の線だけになった彼女に、毎週その絵を写していた男の子が気づく。「手を つないでも いいですか」は、札の言葉と同じ高さで歌い、さいごの1音だけ上がる
#   （さいごのサビ）「今 行くよ」が「今 いるよ」に変わる。色が1つずつもどり、4枚の絵の音が、ぜんぶ いっしょに鳴る
#   （おわり）美術館。壁の模様から、彼女の音（レ）だけが、ぬけている。札だけが残る。2人の足音が、遠ざかる。レの音が、外から1つ
# この曲だけの所:
#   ・絵の壁紙の模様＝3つの音（ラ・シ♭・レ）を、決まったリズムで、ずっと回す。2つの和音（変ホ と ト短調）の、どちらにも合うので、動かない
#   ・絵の中は、平ら（まん中だけ・響きなし・せまい高さ）。外へ出た瞬間に、同じ3つの音が、上下のオクターブと左右へ とび散って、生のバンドが、同じ模様をたたく
#   ・歌も、絵の中では4つの音だけ。外では1オクターブ跳ぶ（「はしれ」）
import sys, os, functools; _H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_H, os.path.join(_H, "../../../tools/neo"), os.path.join(_H, "../../../tools/surge")]
from full import *
from trial import t_, osc, nz, saw, S2, LP
import hard_set as HS
from melo import TX, num
VA, PR, BK, CO, IL, SEA, WI, FES, STR, PB, C2, LI, C3, EN, END = 8, 24, 32, 33, 49, 57, 61, 65, 69, 73, 81, 97, 109, 133, 142; TR = -2; BAND = "/tmp/s4b/stems"; T0 = 60 / 148      # T0: バンドの音の、1拍めの場所（秒）
s = Song(148, END, tail=2.2); F_ = Full(s, "/tmp/s4a"); T = Teto(); t = s.t; q16 = s.b / 4; R = np.random.default_rng(5); P = lambda *a, **k: s.put(*a, **k); N_ = lambda n: num(n) + TR
X_ = lambda b, w, up=0: TX(s, b, w, up + TR)
# ==================== 歌（かな/音/16分いくつ分/しるし） ====================
SIGN = "R2 さ/Bb4/1 わ/Bb4/1 ら/Bb4/1 な/Bb4/2 い/Bb4/1 で/Bb4/2 R1 く/Bb4/1 だ/Bb4/2 さ/Bb4/2 | い/Bb4/4 R12"      # 札の言葉は、ずっと同じ高さ
IN1 = X_(4, SIGN) + X_(6, SIGN)
V1 = X_(VA, "R2 ひゃ/G4/1 く/A4/1 ね/Bb4/2 ん/A4/1 ま/A4/1 え/A4/1 の/A4/2 R1 あ/G4/1 お/C5/3 | い/Bb4/1 R1 ど/C5/2 れ/A4/1 す/G4/3 R8") + X_(VA + 2, "R1 ま/Bb4/2 ど/G4/1 の/G4/1 な/C5/2 い/A4/1 か/A4/1 べ/Bb4/2 で/A4/2 R1 ほ/G4/1 ほ/Bb4/1 | え/Bb4/2 む/G4/1 だ/A4/1 け/A4/4 R8") \
   + X_(VA + 4, "R2 き/C5/2 ん/A4/1 の/A4/1 し/A4/2 か/Bb4/2 く/A4/1 の/A4/2 う/G4/1 ち/Bb4/2 | が/Bb4/1 わ/Bb4/2 で/A4/4 R9") + X_(VA + 6, "R2 ま/A4/2 ば/C5/2 た/Bb4/1 き/Bb4/1 も/A4/3 R1 で/A4/1 き/Bb4/3 | な/A4/1 い/A4/1 の/G4/5 R9") \
   + X_(VA + 8, "R1 す/A4/1 い/Bb4/1 よ/C5/2 お/A4/1 び/A4/1 に/A4/1 わ/A4/2 R2 き/G4/1 み/Bb4/1 が/Bb4/2 | く/C5/3 る/A4/5 R8") + X_(VA + 10, "い/C5/2 つ/Bb4/1 も/G4/1 の/G4/2 い/G4/1 す/A4/2 で/Bb4/2 R2 え/G4/1 ん/Bb4/1 ぴ/Bb4/1 | つ/A4/1 お/A4/1 だ/C5/2 す/G4/4 R8") \
   + X_(VA + 12, "R2 き/A4/1 み/Bb4/1 の/Bb4/1 め/C5/3 だ/A4/1 け/A4/1 が/A4/2 R2 あ/G4/1 た/Bb4/1 | た/Bb4/2 か/C5/3 い/A4/5 R6") + X_(VA + 14, SIGN)
P1 = X_(PR, "R2 あ/G4/1 し/Bb4/2 た/Bb4/1 と/Bb4/1 お/D5/2 く/D5/1 え/D5/2 R2 ゆ/C5/1 く/D5/1 | ん/D5/1 だ/Eb5/3 と/C5/4 R8") + X_(PR + 2, "き/A4/1 み/D5/1 が/D5/2 は/A4/1 じ/F5/3 め/D5/1 て/C5/2 R1 は/C5/2 な/F5/2 | し/D5/1 か/G5/3 け/F5/1 た/D5/5 R6") \
   + X_(PR + 4, "こ/D5/2 た/G5/1 え/F5/2 た/F5/1 い/D5/1 の/C5/2 に/D5/2 R2 こ/G5/2 え/D5/1 | が/Bb4/1 な/F5/3 い/Eb5/5 R7") + X_(PR + 6, "R2 が/D5/1 く/F5/1 の/F5/2 ふ/D5/2 ち/G5/3 に/F5/2 R1 て/G5/2 | お/F5/1 R1 か/A5/3 け/G5/1 た/F5/6 R4")
C1 = X_(CO, "い/F4/2 ま/F5/3 ゆ/F5/1 く/F5/2 よ/F5/6 い/G4/2 | ま/G5/3 ゆ/G5/1 く/F5/2 よ/D5/7/v R3") + X_(CO + 2, "え/C5/2 の/Eb5/2 ぐ/Eb5/1 の/Eb5/2 ま/C5/2 ま/G5/3 で/Eb5/4/v | R16") + X_(CO + 4, "ぬ/G4/1 れ/Bb4/1 た/D5/2 R1 あ/C5/1 し/D5/2 あ/F5/2 と/D5/2 が/Bb4/4 | R2 あ/G5/3 お/D5/1 く/D5/4 R2 ひ/C5/1 か/F5/3") + X_(CO + 6, "る/F5/10/v R6 | R16") \
   + X_(CO + 8, "い/F4/2 ま/F5/3 ゆ/F5/1 く/F5/2 よ/F5/6 い/A4/2 | ま/A5/3 ゆ/A5/1 く/G5/2 よ/F5/7/v R3") + X_(CO + 10, "ひゃ/D5/2 く/F5/1 ね/G5/2 ん/F5/1 ぶ/D5/2 ん/D5/1 の/D5/5 R2 | R2 か/C5/2 ぜ/Eb5/1 が/F5/2 か/Db5/1 み/Ab5/4 お/F5/4") + X_(CO + 12, "ほ/Eb5/1 ど/Gb5/3 い/Gb5/1 て/Eb5/2 ゆ/Db5/1 く/Eb5/4 R4 | R2 き/C5/1 み/F5/1 の/F5/2 な/C5/1 ま/F5/2 え/F5/2 お/F5/3 R2") \
   + X_(CO + 14, "よ/D5/1 び/F5/2 た/G5/3 い/F5/1 か/D5/1 ら/Bb4/8/v | R16")
TOUR = X_(SEA, "R2 う/D5/3 み/Bb4/3 の/C5/2 え/D5/4 を/Bb4/2 | ぬ/A4/2 け/D5/6 て/F5/8/v") + X_(SEA + 2, "R4 く/G4/2 つ/D5/3 が/C5/1 R2 ぬ/Bb4/2 れ/C5/2 | て/A4/9/v R7") + X_(WI, "ふ/F5/2 ゆ/Bb5/2 の/Ab5/2 え/F5/2 を/Db5/2 R2 ぬ/Db5/2 け/F5/2 | て/Ab5/6 R10") + X_(WI + 2, "み/Gb5/2 み/F5/2 が/Db5/2 R2 つ/Bb4/2 め/Db5/2 た/F5/3 R1 | い/Eb5/6 R10") \
     + X_(FES, "ま/Bb4/1 つ/Db5/2 り/Db5/1 の/Eb5/2 え/F5/2 を/Db5/2 R1 ぬ/Bb4/1 け/Db5/2 て/Eb5/2 | R16") + X_(FES + 2, "た/F5/2 い/F5/1 こ/Eb5/2 が/Db5/1 R2 な/Db5/2 る/Bb4/6 | R16") + X_(STR, "よ/F5/4 る/D5/2 の/D5/2 え/G5/6 を/F5/2 | ぬ/C5/2 け/F5/4 て/A5/8/v R2") + X_(STR + 2, "そ/Bb4/2 ら/F5/4 を/D5/4 R2 と/C5/2 ん/D5/2 | で/Bb5/12/v R4")
P2 = X_(PB, "R2 あ/G5/2 お/Eb5/1 が/C5/1 R1 こ/Bb4/1 ぼ/Eb5/2 れ/D5/1 て/C5/3/V R2 | く/D5/2 つ/F5/2 が/Eb5/2 R1 し/C5/2 ろ/F5/4 い/Eb5/3") + X_(PB + 2, "R2 あ/F5/2 か/D5/2 が/D5/1 R1 こ/C5/1 ぼ/F5/2 れ/Eb5/1 て/D5/3/V R1 | は/F5/2 な/A5/2 が/F5/2 R2 き/D5/2 え/F5/3 る/A5/3") \
   + X_(PB + 4, "R1 あ/D5/1 い/G5/1 た/G5/2 い/F5/1 だ/G5/1 け/F5/1 で/D5/3 R1 わ/D5/1 た/G5/2 し/F5/1 | こ/Eb5/1 ん/Gb5/1 な/Gb5/2 に/Gb5/4 R2 は/Bb5/3 や/Gb5/1 く/F5/2") + X_(PB + 6, "な/A5/3 る/F5/1 ん/F5/1 だ/F5/3 R8 | し/D5/1 ら/F5/2 な/G5/2 か/F5/2 R1 た/F5/2 よ/F5/4 R2")
C2_ = X_(C2, "い/F4/2 ま/F5/3 ゆ/F5/1 く/F5/2 よ/F5/6 い/G4/2 | ま/G5/3 ゆ/G5/1 く/F5/2 よ/D5/7/v R3") + X_(C2 + 2, "い/C5/1 ろ/Eb5/2 が/C5/2 な/C5/1 く/Eb5/2 な/G5/4 る/Eb5/4/v | R16") + X_(C2 + 4, "R2 あ/F5/2 め/D5/1 が/D5/2 R1 わ/Bb4/1 た/D5/2 し/D5/1 を/F5/3 R1 | R2 ほ/D5/1 ど/G5/3 い/F5/1 て/D5/4 R2 ゆ/C5/3") + X_(C2 + 6, "く/F5/10/v R6 | R16") \
    + X_(C2 + 8, "い/F4/2 ま/F5/3 ゆ/F5/1 く/F5/2 よ/F5/6 い/A4/2 | ま/A5/3 ゆ/A5/1 く/G5/2 よ/F5/7/v R3") + X_(C2 + 10, "か/D5/1 ら/F5/2 だ/F5/2 が/F5/1 R2 え/D5/2 ん/F5/2 ぴ/F5/2 つ/F5/2 | の/Db5/2 せ/F5/2 ん/F5/1 だ/F5/1 け/Ab5/3 に/F5/2 R1 な/F5/1 R1 て/F5/2") + X_(C2 + 12, "も/Gb5/6 R10 | R2 き/C5/1 み/F5/1 の/F5/2 な/C5/1 ま/F5/2 え/F5/2 を/F5/3 R2") + X_(C2 + 14, "よ/D5/1 び/F5/2 た/G5/3 い/F5/1 か/D5/1 ら/Bb4/8/v | R16")
LN_ = X_(LI, "R4 ほ/D5/2 お/D5/1 む/Bb4/1 の/Bb4/2 は/G4/1 し/Bb4/2 で/Bb4/3 | R2 き/G4/2 み/Bb4/2 が/A4/2 ふ/G4/1 り/A4/2 む/A4/2 く/G4/3") + X_(LI + 2, "R4 い/G4/1 ろ/Bb4/2 の/Bb4/1 な/D5/2 い/Bb4/6 | わ/G4/1 た/Bb4/2 し/Bb4/1 を/Bb4/2 み/C5/2 て/A4/4 R4") \
    + X_(LI + 4, "ま/Eb5/2 い/Eb5/1 しゅ/Eb5/2 う/D5/2 R1 か/Eb5/2 い/C5/1 て/C5/2 た/C5/3 | せ/Eb5/3 ん/D5/1 だ/D5/2 か/C5/2 ら/Bb4/4 R4") + X_(LI + 6, "す/F5/2 ぐ/D5/1 に/D5/2 R1 わ/D5/2 か/F5/3 る/D5/2 て/D5/2 R1 | き/C5/2 み/D5/2 が/D5/2 R1 な/C5/1 い/D5/2 た/D5/4 R2") + X_(LI + 8, "R2 て/Bb4/2 を/Bb4/1 つ/Bb4/1 な/Bb4/2 い/Bb4/1 で/Bb4/1 も/Bb4/2 R4 | い/Bb4/1 い/Bb4/2 で/Bb4/1 す/Bb4/1 か/D5/6 R5")
C3_ = X_(C3, "い/F4/2 ま/F5/3 い/F5/1 る/F5/2 よ/F5/6 い/G4/2 | ま/G5/3 い/G5/1 る/F5/2 よ/D5/7/v R3") + X_(C3 + 2, "き/C5/1 み/Eb5/2 の/Eb5/2 と/C5/1 な/Eb5/2 り/G5/4 に/Eb5/4/v | R16") + X_(C3 + 4, "R2 つ/D5/1 な/G5/2 い/F5/1 だ/F5/2 R1 ゆ/D5/1 び/F5/2 か/D5/2 ら/Bb4/2 | R2 あ/G5/3 お/D5/1 が/D5/4 R2 も/C5/1 ど/F5/3") + X_(C3 + 6, "る/F5/10/v R6 | R16") \
    + X_(C3 + 8, "い/F4/2 ま/F5/3 い/F5/1 る/F5/2 よ/F5/6 い/A4/2 | ま/A5/3 い/A5/1 る/G5/2 よ/F5/7/v R3") + X_(C3 + 10, "む/F5/2 ね/D5/1 が/D5/2 R2 あ/D5/2 つ/F5/3 い/D5/4 | R2 い/Ab5/3 き/F5/1 が/F5/2 で/Db5/1 き/Ab5/4 る/F5/3") + X_(C3 + 12, "R16 | R2 き/C5/1 み/F5/1 の/F5/2 な/C5/1 ま/F5/2 え/F5/2 を/F5/3 R2") + X_(C3 + 14, "R1 よ/D5/2 べ/F5/3 た/D5/2 よ/Bb5/8/v | R16") \
    + X_(C3 + 16, "ま/D5/2 ば/F5/2 た/F5/2 き/D5/2 R1 ひ/D5/1 と/F5/2 つ/D5/1 で/D5/3 | R2 な/A5/3 み/F5/2 だ/F5/2 が/F5/3 R2 お/C5/2") + X_(C3 + 18, "ち/F5/4 る/Bb5/9/v R3 | R16") + X_(C3 + 20, "は/D5/2 じ/F5/2 め/F5/1 て/F5/3 R1 ほ/F5/1 ん/G5/2 と/G5/2 に/G5/2 | R4 わ/F5/2 ら/A5/4 え/A5/4 R2") + X_(C3 + 22, "た/Bb5/12/v R4 | R16")
# ==================== 和音（歌の重ねと、シンセのため） ====================
CHP = dict(Eb="Eb G Bb D F", Gm="G Bb D F A", Cm="C Eb G Bb", Dm="D F A C", Fs="F Bb C G", F="F A C G", Ab="Ab C Eb Bb", Bb="Bb D F C", Gb="Gb Bb Db F Ab", Db="Db F Ab Eb Bb", Ebm="Eb Gb Bb Db Ab", Bbm="Bb Db F Ab"); CP = {k: {(num(x + "4") + TR) % 12 for x in v.split()} for k, v in CHP.items()}
SEQ = ["Eb"] * 2 + ["Eb", "Eb", "Gm", "Gm", "Eb", "Eb"] + ["Eb", "Eb", "Gm", "Gm"] * 4 + "Cm Cm Dm Dm Eb Eb Fs F".split() + ["F"] + "Eb Gm Ab Bb Eb Gm Gb Ab Eb F Gm Db Ebm F Bb Bb".split() + "Eb F Gm Db Eb F Gb Ab".split() + "Eb Bb Cm F Gb Db Ebm Ab Bbm Ab Gb Ab Eb F Gm Bb Cm Cm Dm Dm Eb Ebm F F".split() + "Eb Gm Ab Bb Eb Gm Gb Ab Eb F Gm Db Ebm F Bb Bb".split() + "Gm Gm Eb Eb Cm Cm Dm Dm Eb F Eb Eb".split() + "Eb Gm Ab Bb Eb Gm Gb Ab Eb F Gm Db Ebm F Bb Bb Eb F Gm Bb Eb F Gb Ab".split() + ["Bb"] * 2 + "Eb Eb Gm Gm Eb Eb Eb".split(); assert len(SEQ) == END, len(SEQ)
WD = dict(Eb="Eb3 Bb3 D4 G4 F5", Gm="G3 D4 F4 Bb4 D5", Ab="Ab3 Eb4 Bb4 C5 Eb5", Bb="Bb3 F4 C5 D5 F5", Gb="Gb3 Db4 F4 Bb4 F5", F="F3 C4 G4 A4 C5", Db="Db3 Ab3 Eb4 F4 Ab4", Ebm="Eb3 Bb3 Gb4 Db5 F5", Cm="C3 G3 Eb4 Bb4", Dm="D3 A3 F4 C5", Fs="F3 C4 G4 Bb4", Bbm="Bb3 F4 Ab4 Db5 F5")
CHO = dict(Eb="Bb4 D5 F5", Gm="Bb4 D5 F5", Ab="Ab4 C5 Eb5", Bb="Bb4 D5 F5", Gb="Bb4 Db5 F5", F="A4 C5 F5", Db="Ab4 Db5 F5", Ebm="Bb4 Db5 Gb5", Cm="Bb4 C5 Eb5", Dm="A4 D5 F5", Bbm="Bb4 Db5 F5")
def chord_at(sec): return SEQ[max(0, min(len(SEQ) - 1, int((sec - s.head) / (16 * q16) + .02)))]
def harm(N, lo=-9, hi=-3): return [(a, d, next((p + k for k in sorted(range(lo, hi + 1), key=lambda k: abs(abs(k) - 4)) if round(p + k) % 12 in CP[chord_at(a)]), p - 5 if hi < 0 else p + 5), w, "") for a, d, p, w, f in N]
# ==================== 音 ====================
def rel(x, d, r): n, m = int(d * SR), int(r * SR); y = x[:n + m].copy(); k = len(y) - n; y[n:] *= (np.cos(np.linspace(0, np.pi / 2, k))[:, None] ** 1.5).astype(F) if k > 0 else 1; return y
@functools.lru_cache(None)
def tone(fn, m, sec=1.6): return norm(getattr(HS, fn)(m, sec).astype(F))
MONO = lambda x: pan(x, 0, 0)
def flat(m, d, v):      # 絵の中の鍵盤: 平ら（まん中だけ・短い・響きなし）
    a = rel(tone("pulse_glide", m), d * .55, .05) * v; p = keys("knight", m, min(1, .3 + .5 * v), d + .05) * .6; return MONO(eq(mixn(a, p), hp(260), lp(5200), pk(1500, 2, .8)))
def deepj(m, d, v):      # 外の、とび散る模様: 同じ音を、上下のオクターブで。明るいパルス＋鈴のような当たり
    u = t_(.5); b = S2(osc(hz(m + 12)) * np.exp(-u / .07) + .4 * osc(hz(m + 12) * 2.76) * np.exp(-u / .02)) * .22; return mixn(rel(tone("pulse_glide", m), d, .16), b * np.minimum(1, u / .002)[:, None].astype(F)) * v
def wide(ns, d, v=1.0, fn="saw_keys", a=20, z=260): return fade(sum(pad(pan(rel(tone(fn, N_(n), 4.2), d, .35), (-.8, .6, -.35, .8, .1)[i % 5]), int((d + .4) * SR)) for i, n in enumerate(ns.split())), a, z) * .3 * v
def kik(m, l=.26): return fade(norm(HS.sharp_kick(m, l).astype(F)), .1, 40)
RIM = MONO(fade(mixn(eq(cut(smp("elec_wood"), .08, 50), hp(420)) * .7, eq(cut(smp("sn_dub"), .06, 40), hp(900)) * .45), .1, 34))
def pencil(up, l=.085, seed=1):      # 鉛筆で、紙をこする音（上へ・下へ）
    u = t_(l); r = np.random.default_rng(seed); n = nz(l + .01, seed)[:len(u)]; g = np.interp(u, np.linspace(0, l, 24), .55 + .45 * r.random(24)); e = np.sin(np.pi * np.clip(u / l, 0, 1)) ** .7 * g; f = np.linspace(3600, 5600, len(u)) if up else np.linspace(5400, 3300, len(u))
    return MONO(fade(sweep(eq(n * e[:, None].astype(F), hp(1500)), f, "bp", 1.1), 2, 12))
def brush(): u = t_(.2); return MONO(fade(eq(nz(.21, 8)[:len(u)] * (np.minimum(1, u / .03) * np.exp(-u / .055))[:, None].astype(F), bp(700, 4200)), 2, 40))      # 絵筆で、布をなでる音
@functools.lru_cache(None)
def _ah(k): return st(T.sing([(.05, 3.6, "G4", k, "0")], 3.9, "soft", seed=37))[int(.4 * SR):int(3.4 * SR)]
def choir(ns, sec, k="あ", a=60, z=300):
    o = 0; n = int(sec * SR)
    for i, x in enumerate(ns.split()): y = semi(_ah(k), N_(x) - 67); y = np.tile(np.vstack([y, y[::-1]]), (n // (2 * len(y)) + 1, 1))[:n]; o = o + pan(y, (-.85, .8, -.3)[i % 3])
    return fade(o, a, z) * .5
def step(v=1.0, seed=1):      # 石の床を歩く、くつの音（かかと → つま先）
    r = np.random.default_rng(seed); h = eq(cut(semi(smp("elec_wood"), -7 + r.normal(0, .5)), .07, 45), hp(180), lp(3400)); n = eq(nz(.05, seed) * np.exp(-t_(.05) / .006)[:, None].astype(F), bp(900, 5200)); to_ = eq(nz(.09, seed + 50) * (np.minimum(1, t_(.09) / .02) * np.exp(-t_(.09) / .02))[:, None].astype(F), bp(500, 3000)) * .16
    return fade(mixn(h * .9, n * .5, np.vstack([np.zeros((int(.075 * SR), 2), F), to_])) * v, .2, 40)
def boom(): u = t_(1.6); f = 34 + 70 * np.exp(-u / .04); return fade(mixn(S2(osc(f) * np.exp(-u / .5)) * .9, eq(cut(smp("perc_impact1"), 1.1, 700), lp(3600)) * .5, eq(cut(smp("BDrumNew_hit_v7_rr1"), .9, 600), lp(2600)) * .45), 2, 500)
CR = fade(eq(cut(smp("drum_splash_hard"), 2.2, 1500), hp(700)), .3, 1200)
def creak(): u = t_(.42); f = 210 + 90 * np.sin(2 * np.pi * 3.1 * u) + 160 * u / .42; g = (np.sin(2 * np.pi * (26 + 40 * u) * u) > .2).astype(float); return MONO(fade(eq(S2(np.sign(osc(f)) * g * .3 * np.minimum(1, u / .05)), bp(300, 2600)), 5, 60))      # 額ぶちが、きしむ
def crack(): u = t_(.5); return MONO(fade(mixn(eq(cut(smp("elec_wood"), .12, 80), hp(300)) * .8, eq(nz(.09, 3) * np.exp(-t_(.09) / .012)[:, None].astype(F), hp(2600)) * .5, S2(sum(osc(f + 0 * u) * np.exp(-u / d) for f, d in ((3130, .09), (4470, .06), (5860, .05), (7420, .03)))) * .12), .1, 200))      # ガラスに、ひびが入る
# ---- 4枚の絵・駅・美術館の音
tn = lambda f, u: np.sin(2 * np.pi * f * u); BAR = 16 * q16
@functools.lru_cache(None)
def sea_():      # 海: 録音の「波の太鼓」（中の粒が転がって、波に聞こえる）。左と右で、かわるがわる 寄せて返す
    d = 4.2 * BAR; n = int(d * SR); u = t_(d); a, b = smp("OceanDrum_Sus_2")[int(2 * SR):][:n], smp("OceanDrum_Sus_3")[int(3 * SR):][:n]; w = lambda p: (.25 + .75 * np.sin(np.pi * (u / (2 * BAR) + p)) ** 2)[:, None].astype(F)
    return fade(pan(eq(a, hp(350), lp(9000)), -.75) * w(0) + pan(eq(b, hp(350), lp(7500)), .75) * w(.5), 150, 700)
@functools.lru_cache(None)
def mbox(m): u = t_(1.9); f = hz(m); return fade(mixn(S2((tn(f, u) * np.exp(-u / .55) + .3 * tn(3.01 * f, u) * np.exp(-u / .16) + .12 * tn(6.2 * f, u) * np.exp(-u / .05)) * np.minimum(1, u / .0015)) * .8, eq(nz(.02, int(m)) * np.exp(-t_(.02) / .004)[:, None].astype(F), bp(2500, 9000)) * .14), .3, 300)      # オルゴール
SLB = fade(eq(cut(smp("Sleighbells_Hit_rr1"), .3, 200), hp(2500)), 1, 120)
@functools.lru_cache(None)
def taiko(hi=0): return fade(eq(cut(semi(smp("BDrumNew_hit_v7_rr1" if not hi else "BDrumNew_hit_v5_rr1"), 1 + 7 * hi), .9 if not hi else .5, 600 if not hi else 300), hp(45), pk(300, -4, .8), pk(1600, 4, .8), lp(6500)), .3, 300)      # まつりの大太鼓: 録音の大太鼓を、そのまま（電子の低い音や雑音を足すと、にごった）
@functools.lru_cache(None)
def kane(op): return fade(cut(eq(semi(smp("Cowbell2_Normal_v3" if op else "Cowbell2_Muted_v3"), 19 if op else 22), hp(1700)), .28 if op else .07, 190 if op else 40), .2, 40)      # 鉦（かね）: 録音のカウベルを、高くして
@functools.lru_cache(None)
def shout():      # まつりの かけ声「はい！」: 6人
    o = 0
    for i in range(6): x = semi(st(T.sing([(.05, .15, "C5", "は", "/"), (.2, .2, "Ab4", "い", "\\")], .9, "cute", seed=60 + i)), (-5, -3, -1.5, 0, 1.2, -7)[i]); o = o + pan(pad(x, int(1.4 * SR)), (-.9, .9, -.5, .5, 0, .2)[i])
    return fade(eq(o, hp(250)), 2, 120) * .3
def sub(m, d): u = t_(d); f = hz(m) * (1 + .7 * np.exp(-u / .018)); return MONO(fade(clip(S2(osc(f) * .9 + .22 * osc(2 * f) * np.exp(-u / .5)), 4, .8), 4, 130))      # 長くのびる低音
@functools.lru_cache(None)
def rain(sec):      # 雨: こまかい粒を、1つずつ
    r = np.random.default_rng(3); n = int(sec * SR); o = eq(nz(sec, 4), hp(2500), lp(9000)) * .035
    for i in range(int(sec * 70)): L = int(.03 * SR); u = np.arange(L) / SR; j = r.integers(n - L); q = r.uniform(-1, 1); y = (r.standard_normal(L) * .5 + tn(r.uniform(2200, 5200), u)) * np.exp(-u / r.uniform(.0015, .005)) * np.minimum(1, u / .0006); o[j:j + L] += (y[:, None] * np.array([np.cos((q + 1) * np.pi / 4), np.sin((q + 1) * np.pi / 4)]) * .35 * r.random() ** 2).astype(F)
    return fade(o, 400, 60)
droop = lambda x, k, c=1.7: glide(x, 1.0, 2 ** (-k / 12), c)      # 絵の具がたれるように、音の高さが下がる
# ==================== 並べる ====================
HIT = [0, 2, 3, 5, 7, 8, 10, 11, 13, 14]; LN = [2, 1, 2, 2, 1, 2, 1, 2, 1, 2]; N1, N2A, N2B = ("A", "Bb", "D"), ("Ab", "Bb", "Eb"), ("Ab", "Bb", "Db")
RN = lambda c: N2A if c == "Ab" else N2B if c in ("Gb", "Db", "Ebm") else N1
OC = [4, 5, 5, 5, 4, 5, 4, 5, 4, 5, 5, 4, 5, 4, 5, 5, 4, 5, 4, 5]; OCD = {"A": 0, "Ab": 0, "Bb": 0, "D": 1, "Eb": 1, "Db": 1}      # 上がる・下がるを、1つずつ
def flats(b, k0, g=0.0, o=0, only=None, v=.8, hole=False, drip=0.0):      # 平らな模様: 1オクターブの中だけで、3つの音が回る
    for i, (q, l) in enumerate(zip(HIT, LN)):
        if only and q not in only: continue
        n = N1[(i + k0) % 3]
        if hole and n == "D": continue      # 彼女の音だけが、ぬけている
        x = flat(N_(n + str(4 + o + (n == "D"))), l * q16 * (1 + .5 * (drip > 0 and n == "D")), v * (1.0 if n == "D" else .82)); P("fl", droop(x, drip) if drip and n == "D" else x, t(b, q) + R.normal(0, .0015), g + (0 if l == 2 else -1.5))
def jumps(b, k0, c, g=0.0):      # とび散る模様: 同じ3つの音を、オクターブと左右へ
    for i, (q, l) in enumerate(zip(HIT, LN)): n = RN(c)[(i + k0) % 3]; o = OC[(i + 10 * (b % 2)) % 20]; m = N_(n + str(o)) + 12 * OCD[n] * (o < 5); P("jp", deepj(m, l * q16 * .9, .9 + .1 * (o == 5)), t(b, q) + R.normal(0, .002), g + (1 if o == 5 else 0), (.75 if o == 5 else -.75) * (1 if i % 2 else .6))
def swell(c, b, z=6, g=0.0, fn="saw_keys"): x = wide(WD[c], (z + 1.4) * q16, 1.0, fn, 5, 30); n = int(z * q16 * SR); P("sk", fade(x[::-1][-n:] * (np.linspace(0, 1, n) ** 2)[:, None].astype(F), 20, 6), t(b) - z * q16, g)      # 和音が、逆むきに ふくらんで入る
def twink(b, c, g=0.0, n=10, seed=0):
    r = np.random.default_rng(900 + b + seed); K = [N_(x + o) for o in "67" for x in CHP[c].split()[:4]]
    for j in range(n): P("tw", mbox(int(K[r.integers(len(K))])), t(b, 16 * j / n + r.uniform(0, .6)), g - 3 * r.random() - .8 * (j % 3), r.uniform(-.95, .95))
def spill(b, q, ns, g=0.0): [P("sp", droop(deepj(N_(n), 2.4 * q16, 1.0), 2 + j, 1.4), t(b, q + .62 * j), g - .6 * j, -.7 + 1.4 * j / 5) for j, n in enumerate(ns.split())]      # 絵の具が こぼれる
def musicbox(b, c, k, g=0.0, low=True):
    for i, q in enumerate(HIT): n = RN(c)[(i + k) % 3]; P("mb", mbox(int(N_(n + ("7" if n in ("D", "Db", "Eb") else "6")))), t(b, q) + R.normal(0, .004), g - (0 if q in (0, 5, 10) else 3.5), (.35, -.35, .1)[i % 3])
    if low: [P("mb", mbox(int(N_(n))), t(b, q), g - 2, 0) for q, n in zip((0, 0, 8, 12), WD[c].split()[1:5])]
KT = []
def second():      # ==================== 2番: 額ぶちを、次々に くぐる ====================
    kt = lambda b, qs: [KT.append(t(b, q)) for q in qs]
    for b, c in ((SEA, "Eb"), (WI, "Gb"), (FES, "Bbm"), (STR, "Eb"), (PB, "Cm")): P("ck", creak(), t(b) - .42, -1); swell(c, b, 5, -3, "dark_wide")
    # ---- 海の絵: 大きくゆれる
    P("oc", sea_(), t(SEA) - .1, 0); P("bm", boom(), t(SEA), -7)
    for i in range(4):
        b = SEA + i; c = SEQ[b]; P("pd", wide(WD[c], BAR * .98, 1.0, "dark_wide", 60, 300), t(b), 3); P("cho", choir(CHO[c], 16.4 * q16, "う", 200, 400), t(b), 0); kt(b, (0, 6))
        for q, n, o in (((0, "A", 5), (6, "Bb", 4), (10, "D", 5), (14, "A", 5)) if i % 2 == 0 else ((4, "Bb", 5), (8, "D", 5), (14, "A", 4))): P("tl", rel(tone("tri_lead", N_(n + str(o + (n == "D"))), 2.4), 4.6 * q16, .35), t(b, q), -2 if q else 0, (-.6, .6)[(q // 2) % 2])
    # ---- 冬の絵: 太鼓が消えて、オルゴールと鈴だけ
    k = 0
    for i in range(4):
        b = WI + i; c = SEQ[b]; musicbox(b, c, k); k += 10; P("cho", choir(CHO[c], 16.4 * q16, "う", 250, 450), t(b), 1); P("sb", sub(N_({"Gb": "Gb2", "Db": "Db2", "Ebm": "Eb2", "Ab": "Ab2"}[c]), BAR * .94), t(b), -5); P("pd", wide(WD[c], BAR * .98, 1.0, "dark_wide", 150, 350), t(b), -1.5)
        for q in range(0, 16, 2): P("sl", SLB, t(b, q) + R.normal(0, .003), (0, -8, -4, -7)[q // 2 % 4] + R.normal(0, .6), .25)
    # ---- まつりの絵: 大太鼓・鉦・かけ声
    TK = ("O..o..O.o.O...o.", "O..o..O.O.......", "O..o..O.o.O...o.", "O..o..O.O.O.O.OO")
    for i in range(4):
        b = FES + i
        for q, x in enumerate(TK[i]): P("tk", taiko(0), t(b, q), 0 if x == "O" else -4) if x != "." else None
        for q in ((4, 12, 13) if i % 2 == 0 else (4, 10, 11, 12)): P("tk", taiko(1), t(b, q), -4, .4)
        for q, x in enumerate("O.ooO.ooO.ooO.oo"): P("kn", kane(x == "O"), t(b, q) + R.normal(0, .003), (0 if q % 8 == 0 else -2.5) if x == "O" else -6 + R.normal(0, .8), -.45) if x != "." else None
        jumps(b, 10 * i, "Gb", -4); P("cho", choir(CHO[SEQ[b]], 16.4 * q16, "お", 40, 200), t(b), 1); kt(b, (0, 6, 8))
    for b, q in ((FES + 1, 12), (FES + 3, 4), (FES + 3, 8), (FES + 3, 12)): P("hy", shout(), t(b, q) - .05, 0 if q == 12 else -2)
    # ---- 夜の絵: 空が、いちばん広い。半分の拍・長い低音・星
    P("bm", boom(), t(STR), -1); P("cr", CR, t(STR), -3, .2)
    for i in range(4):
        b = STR + i; c = SEQ[b]; P("wd", wide(WD[c], BAR * .97, 1.0, "saw_keys", 12, 250), t(b), 2); P("cho", choir(CHO[c], 16.4 * q16), t(b), 0); twink(b, c, 0, 11); P("sb", sub(N_({"Eb": "Eb2", "F": "F2", "Gm": "G1", "Bb": "Bb1"}[c]), BAR * .92), t(b), 0); P("pd", wide(WD[c], BAR * .98, 1.0, "dark_wide", 60, 300), t(b), 1); jumps(b, 10 * i, c, -5)
        kt(b, (0, 10) if i % 2 == 0 else (0, 6, 11))
    # ---- 色が こぼれる: 模様の音が、たれて落ちる
    k = 0; P("rn", rain(14.6 * BAR), t(PB + 4), 0)
    for i in range(8):
        b = PB + i; c = SEQ[b]; flats(b, k, -1 + .2 * i, 0, None, .8, False, 1.5 + .8 * i); k += 10; P("pd", wide(WD[c], BAR * .96, 1.0, "dark_wide", 30, 200), t(b), 0 + .3 * i); kt(b, (0, 4, 8, 12))
    spill(PB, 13, "G6 Eb6 C6 Bb5 G5 Eb5"); spill(PB + 2, 13, "A6 F6 D6 C6 A5 F5"); spill(PB + 6, 7.5, "C7 Bb6 G6 F6 C6 Bb5 G5 F5"); swell("Eb", C2, 6, 0)
    # ==================== 2回めのサビ: 4小節ごとに、音の種類が1つずつ消える（合唱 → 広い和音 → とび散る模様）。かわりに、鉛筆の音が ふえていく ====================
    k = 0; P("bm", boom(), t(C2), -1); P("cr", CR, t(C2), -1, .2); P("cr", CR, t(C2 + 8), -5, -.3)
    for i in range(15):
        b = C2 + i; c = SEQ[b]; gap = i in (3, 7); kt(b, (0, 6, 8))
        if i < 12: jumps(b, 0 if gap else k, c, 1.5 if gap else -3.5 - (1.5 if i >= 8 else 0)); k = 0 if gap else k + 10
        if i < 8 and not gap: P("wd", wide(WD[c], BAR * .97, 1.0, "saw_keys", 15, 200), t(b), -2)
        if i < 4 and not gap: P("cho", choir(CHO[c], 16.4 * q16), t(b), 0)
        if i >= 8:
            for q in range(16):
                if q % 4 or i > 11: P("pn", pencil(q % 2 == 0, .055 if q % 2 else .09, b * 16 + q), t(b, q) - .01, (-1, -5, -1.5, -4)[q % 4] + R.normal(0, 1) - 5 + .8 * (i - 8))
    # ==================== 線だけ: 鉛筆・ピアノの1音ずつ・声。まん中だけ ====================
    PL_ = ("G3 0 4|D4 4 4|Bb3 8 4|A4 12 4", "F4 0 6|D4 6 10", "Eb3 0 4|Bb3 4 4|G4 8 8", "F4 0 4|D4 4 4|Bb3 8 8", "C3 0 4|G3 4 4|Eb4 8 4|Bb4 12 4", "G4 0 6|Eb4 6 10", "D3 0 4|A3 4 4|F4 8 4|C5 12 4", "A4 0 6|F4 6 10", "Eb3 0 16|Bb3 8 8", "F3 0 8|C4 8 8")
    for i, x in enumerate(PL_):
        b = LI + i
        for e in x.split("|"): n, q, d = e.split(); P("pl", MONO(keys("knight", N_(n) - 12, .5 + .012 * i, float(d) * q16 + .25)), t(b, float(q)) + R.normal(0, .006), -1.5 if float(q) % 8 else 0); P("pl", MONO(keys("knight", N_(n) + 24, .35, 1.2)), t(b, float(q)) + .01, -9)      # 歌の高さ（G4〜F5）を よけて、低い所と、とても高い所で
        for j, (q, l) in enumerate(zip(HIT, LN)): P("pn", pencil(j % 2 == 0, .06 if l == 1 else .12, 7000 + b * 16 + q), t(b, q) - .01, (0 if q in (0, 8) else -3) - (3 if i < 8 else 5) + R.normal(0, .8))
        if i >= 4: P("pd", wide(WD[SEQ[b]], BAR * .97, 1.0, "dark_wide", 250, 400), t(b), -7 + .5 * i)      # 男の子の声がすると、すこし あたたかくなる
        if i >= 8: [P("fk", MONO(kik(N_("Eb1"), .18)), t(b, q), g) for q, g in ((0, -3), (2.5, -6), (8, -2), (10.5, -5))]      # どきどき
    for j, (b, q, n) in enumerate(((10, 0, "Bb3"), (10, 6, "D4"), (10, 12, "F4"), (11, 0, "G4"), (11, 3, "Bb4"), (11, 6, "D5"), (11, 8, "F5"), (11, 10, "G5"), (11, 12, "Bb5"), (11, 13, "D6"), (11, 14, "F6"), (11, 15, "G6"))): P("jp", deepj(N_(n), .5, .75 + .03 * j), t(LI + b, q), -1.5 + .4 * j, (-.7 if j % 2 else .7) * j / 11); P("jp", deepj(N_(n), .3, .5), t(LI + b, q + 1.5), -7.5 + .4 * j, (.7 if j % 2 else -.7) * j / 11) if j < 8 else None      # 手をつなぐ。色が、1つずつ もどってくる
    for b in (LI + 10, LI + 11):      # 息をのむ間も、鉛筆と どきどきは 止めない（音が急に消えると、ふしぎに聞こえる）
        for j, (q, l) in enumerate(zip(HIT, LN)): P("pn", pencil(j % 2 == 0, .06 if l == 1 else .12, 7000 + b * 16 + q), t(b, q) - .01, (0 if q in (0, 8) else -3) - 3 + R.normal(0, .8)) if b == LI + 10 or q < 8 else None
        [P("fk", MONO(kik(N_("Eb1"), .18)), t(b, q), g) for q, g in ((0, -1), (2.5, -4), (8, 0), (10.5, -3))]
    swell("Eb", C3, 9, 2)
    # ==================== さいごのサビ: 色が、4小節ごとに もどる（広い和音 → 模様 → 合唱 → 星）。終わりの8小節は、4枚の絵の音が、ぜんぶ いっしょに ====================
    k = 0; P("bm", boom(), t(C3), 0); P("cr", CR, t(C3), 0, -.2); P("bm", boom(), t(C3 + 8), -5); P("cr", CR, t(C3 + 8), -4, .3); P("bm", boom(), t(C3 + 16), -2); P("cr", CR, t(C3 + 16), -1, -.3); P("cr", CR, t(C3 + 22), -3, .3); P("oc", sea_(), t(C3 + 16) - .1, -3); P("oc", sea_(), t(C3 + 20) - .1, -3)
    for i in range(24):
        b = C3 + i; c = SEQ[b]; gap = i in (3, 7); top = i >= 16; kt(b, (0, 6, 8))
        if i >= 3: jumps(b, 0 if gap else k, c, 1.5 if gap else -3 + (1 if top else 0)); k = 0 if gap else k + 10
        if not gap: P("wd", wide(WD[c], BAR * .97, 1.0, "saw_keys", 15, 200), t(b), -1.5 + (1 if top else 0))
        if i >= 8: P("cho", choir(CHO[c], 16.4 * q16), t(b), 0 + (1 if top else 0))
        if i >= 12: twink(b, c, -3 if not top else -1, 8)
        if top:
            musicbox(b, c, k, -6.5, False)
            for q, x in enumerate("O.ooO.ooO.ooO.oo"): P("kn", kane(x == "O"), t(b, q) + R.normal(0, .003), (-6 if q % 8 == 0 else -9) if x == "O" else -13 + R.normal(0, .8), -.55) if x != "." and i in (19, 23) else None
    for q in (8, 12): P("hy", shout(), t(C3 + 19, q) - .05, -2)
    # ==================== 美術館: 壁の模様から、彼女の音（レ）だけが ぬけている ====================
    P("bm", boom(), t(EN), -1); P("cr", CR, t(EN), -1, .2); P("wd", wide(WD["Bb"], 1.7 * BAR, 1.0, "saw_keys", 12, 1200), t(EN), 0); twink(EN, "Bb", -3, 7); k = 0
    for b in range(EN + 2, EN + 8): flats(b, k, 1.5 if b not in (EN + 4, EN + 5) else -3, 0, None, .8, True); k += 10
    for q in (0, 3): P("fl", flat(N_(("A4", "Bb4")[q > 0]), 2 * q16, .7), t(EN + 8, q), 1)
    for j in range(8): v = -5 - 1.1 * j; p_ = .1 + .1 * j; P("st", step(1, 51 + j), t(EN + 6, 4 + 8 * j) if j < 8 else 0, v, p_); P("st", semi(step(1, 71 + j), 4), t(EN + 6, 5.6 + 8 * j), v - 2, p_ + .08)      # 2人の足音が、ならんで 遠ざかる
    P("la", keys("knight", N_("D5"), .55, 2.6), t(EN + 8, 10), 0, .55); P("la", keys("knight", N_("D6"), .4, 2.6), t(EN + 8, 10) + .02, -9, .6)      # 外から、レの音が1つ
def band():
    KT.clear(); k0 = 0
    for j, (q, p_, g) in enumerate(((0, -.75, -5), (8, -.5, -3.2), (16, -.28, -1.6), (24, -.08, 0), (29, 0, -3))): P("st", step(1, 11 + j), t(0, q), g, p_)      # だれかが歩いてきて、絵の前で止まる
    for j, (q, p_, g) in enumerate(((0, .1, -4), (8, .3, -6.5), (16, .55, -9), (24, .8, -12))): P("st", step(1, 21 + j), t(PR + 5, 8 + q), g - 2, p_)      # 遠ざかっていく
    for j in range(9): P("st", step(1, 31 + j), t(BK, 9.5 + j * .75), -6 + j * .8, -.2 + .05 * j) if j < 8 else None      # 走りだす
    for b in range(2, PR):      # ---- 絵の中
        i = b - VA; sing = VA <= b < 23
        flats(b, k0, ((-4.5 if b > 3 else 2.5) if not sing else -6.5 if b == 22 else -5) - (1.5 if sing and i % 2 == 0 else 0), 0 if not sing else -1, None if not sing or i % 2 else (0, 3, 7, 10, 13)); k0 += 10
        if b >= 4:
            for q in ((0, 6, 10) if b % 2 == 0 else (0, 3, 10)): P("fk", MONO(kik(N_("Eb1") if SEQ[b] == "Eb" else N_("G1"), .2)), t(b, q), 0 if q == 0 else -2.5)
            for q in (4, 12): P("rm", RIM, t(b, q), 0); P("br", brush(), t(b, q) - .02, 0)
        if VA + 11 <= b < 23 or b in (6, 7):      # 「鉛筆を出す」から、鉛筆の音がはじまる（前奏にも、すこしだけ）
            for q in range(16):
                if q % 4 != 0 or q == 8: P("pn", pencil(q % 2 == 0, .055 if q % 2 else .095, b * 16 + q), t(b, q) - .01, (0, -5, -1.5, -4)[q % 4] + R.normal(0, 1))
    for b in range(PR, BK):      # ---- 近づく: すこしずつ、奥行きが出る
        i = b - PR; c = SEQ[b]; flats(b, k0, -4 + .5 * i, 0, None if i < 7 else (0, 2, 3, 5)); k0 += 10
        if i < 7:
            P("pd", wide(WD[c], 16 * q16 * .98, 1.0, "dark_wide", 90, 260), t(b), -3 + .7 * i)
            for q in ((0, 6, 8, 14) if i < 4 else (0, 4, 8, 12)): P("fk", MONO(kik(N_({"Cm": "C2", "Dm": "D2", "Eb": "Eb2", "Fs": "F1", "F": "F1"}[c]), .22)), t(b, q), -1 if q % 8 else 0); KT.append(t(b, q))
            for q in (4, 12): P("rm", RIM, t(b, q), 0); P("br", brush(), t(b, q) - .02, 2)
            for q in range(16):
                if q % 4: P("pn", pencil(q % 2 == 0, .055, b * 16 + q), t(b, q) - .01, (0, -5, -1.5, -4)[q % 4] + R.normal(0, 1))
        else: P("pd", wide(WD["F"], 5 * q16, 1.0, "dark_wide", 60, 60), t(b), 2); P("fk", MONO(kik(N_("F1"), .22)), t(b, 0), 0)
    P("ck", creak(), t(BK - 1, 11), 0); P("ck", creak(), t(BK, 2), 2); P("cx", crack(), t(BK, 8), 0)      # きしむ → ひび → 飛び出す
    swell("Eb", CO)
    k1 = 0
    for b in range(CO, SEA):      # ---- 外
        i = b - CO; c = SEQ[b]; gap = i in (3, 7, 15, 23); sing = b < IL; jumps(b, 0 if gap else k1, c, 1.5 if gap else (-3.5 if sing else 0)); k1 = 0 if gap else k1 + 10
        if not gap: P("wd", wide(WD[c], 16 * q16 * .97, 1.0, "saw_keys", 15, 200), t(b), -2 if sing else 0); P("cho", choir(CHO[c], 16.4 * q16), t(b), 0 if sing else -3)
        for q in (0, 6 if i % 2 == 0 else 7, 10): KT.append(t(b, q))
    for b in (CO, CO + 8, IL): P("bm", boom(), t(b), 0 if b == CO else -5)
    P("cr", CR, t(CO), 0, -.2); P("cr", CR, t(CO + 8), -4, .3); P("cr", CR, t(IL), -2, -.3)
    second()
STEM = {"kit": -15.5, "bass": -17.5, "bsv": -17, "pno": -20.5, "gl": -23, "gr": -23, "pns": -21.5, "ld": -18.5, "ld2": -21.5, "tre": -20}
def stems():      # 生のバンドの音を、同じ時刻に合わせて読む
    a = int(round((s.o + T0 - s.head) * SR))
    for k in STEM:
        f = f"{BAND}/{k}.flac"
        if not os.path.exists(f) or "b_" + k in os.environ.get("TSKIP", "").split("+"): continue
        with sf.SoundFile(f) as h:
            i = max(0, a); h.seek(min(i, h.frames)); x = h.read(s.n + min(0, a), dtype="float32", always_2d=True); x = np.vstack([np.zeros((-a, 2), F), x]) if a < 0 else x; s.T["b_" + k] = pad(st(x), s.n)
def voices():
    g = F_.sing(T, sCons=1.9, hCons=2.9); V = {}; sg = {round(e[0], 3) for e in X_(VA + 14, SIGN)}; V1_ = [e for e in V1 if round(e[0], 3) not in sg]; fr = lambda N, b, z=999: [e for e in N if t(b) - .01 <= e[0] < t(z) - .01]
    V["lead"] = g(V1_ + P1 + C1 + TOUR + P2 + C2_ + C3_, 2, "cute"); V["line"] = g(LN_, 2, "cute"); V["sign"] = g(IN1 + X_(VA + 14, SIGN) + X_(EN + 4, SIGN), 2, "cute")
    big = fr(P1, PR + 6) + C1 + fr(TOUR, FES) + fr(P2, PB + 4) + C2_ + C3_; V["dl"], V["dr"] = g(big, 3, "cute", glide=.06), g(big, 4, "cute", glide=.035)
    V["hs"] = g(harm(fr(P1, PR + 4) + C1 + fr(TOUR, STR) + fr(P2, PB + 6) + C2_ + C3_), 5, "cute"); V["hi"] = g(harm(fr(C1, CO + 8, CO + 10) + fr(C1, CO + 12) + fr(C2_, C2 + 8, C2 + 10) + fr(C2_, C2 + 12) + fr(C3_, C3 + 4, C3 + 7) + fr(C3_, C3 + 8, C3 + 10) + fr(C3_, C3 + 12, C3 + 16), 3, 5), 6, "soft"); return V
LV = {"fl": -18, "fk": -18, "rm": -27, "br": -30, "pn": -31, "pd": -23, "ck": -23, "cx": -21, "sk": -21, "st": -18.5, "jp": -20.5, "wd": -24, "cho": -26, "bm": -20, "cr": -29, "oc": -29, "tl": -20, "mb": -18.5, "sl": -30, "sb": -26, "tk": -28, "kn": -27, "hy": -27, "tw": -26, "sp": -21, "rn": -34, "pl": -19, "la": -22, **{"b_" + k: v for k, v in STEM.items()}}
VLV = -12.8; MADO = tuple(a + b for a, b in zip(LIKED, (2.2, 1.0, -.2, -1.0, -1.2, -1.0, -1.6, -.7, -.6)))
def mixdown(V, out, log=print):
    stems(); kt = sorted(KT); D_ = lambda x, a=.4, r=.09: s.duck(x, kt, a, .01, r); rv = lambda x, a, sec, **k: x + hall(x, sec, **{"lo": 350, **k})[:s.n] * a; op = s.ramp([(0, -40), (t(PR), -14), (t(BK) - .05, -6), (t(CO) - .02, -30), (t(CO), 0), (t(LI) - .02, 0), (t(LI) + .3, -40), (t(C3) - .02, -40), (t(C3), 0), (t(EN + 1.6), 0), (t(EN + 2), -40), (s.full, -40)]); rvo = lambda x, a, sec, **k: x + hall(x, sec, **{"lo": 350, **k})[:s.n] * a * op      # 響きは、絵の外でだけ
    FX = {"fl": lambda x: rvo(ott(x, .3), .16, 1.2), "fk": lambda x: x, "rm": lambda x: rvo(x, .1, 1.0), "br": lambda x: x, "pn": lambda x: x, "pd": lambda x: D_(rv(eq(x, hp(150), lp(6500)), .16, 2.0), .45, .14), "ck": lambda x: rv(x, .1, .9), "cx": lambda x: rv(x, .35, 2.2), "sk": lambda x: rv(x, .1, 1.4), "st": lambda x: rv(x, .55, 2.6, lo=200, hi=5200), "b_pns": lambda x: rv(pan(eq(x, hp(170), lp(7500)), .3), .45, 2.8), "jp": lambda x: D_(rv(ott(x, .25), .2, 2.0), .2), "wd": lambda x: D_(rv(eq(x, hp(160), pk(700, -3, .8), lp(9500)), .2, 2.2), .55, .15),
          "cho": lambda x: D_(rv(eq(x, hp(240), lp(9500)), .35, 2.6), .3, .14), "bm": lambda x: rv(x, .25, 2.4, lo=60, hi=3000), "cr": lambda x: rv(x, .12, 1.8), "oc": lambda x: rv(x, .2, 2.4), "tl": lambda x: rv(x, .55, 3.2, lo=400), "mb": lambda x: rv(x, .3, 2.6, lo=500), "sl": lambda x: rv(x, .1, 1.4), "tk": lambda x: rv(comp(x, -20, 3, 6, 90, 1), .22, 1.5, lo=120, hi=5000), "kn": lambda x: rv(x, .14, 1.3), "hy": lambda x: rv(x, .25, 1.4), "tw": lambda x: rv(x, .6, 3.6, lo=700), "sp": lambda x: rv(x, .3, 2.2), "pl": lambda x: x, "la": lambda x: rv(x, .7, 3.4), "b_tre": lambda x: rv(eq(x, hp(140)), .4, 3.0),
          "b_kit": lambda x: rv(comp(x, -22, 3, 8, 90, 2, .5), .05, 1.0, lo=300), "b_bass": lambda x: body(eq(x, hp(32)), .8), "b_bsv": lambda x: MONO(body(eq(x, hp(32), lp(4200)), .8)), "b_pno": lambda x: rv(eq(x, hp(160), pk(420, -2, .9)), .1, 1.4),
          "b_gl": lambda x: pan(eq(x, hp(120), pk(320, -2, .9), pk(2800, 1.5, .8)), -.92), "b_gr": lambda x: pan(eq(x, hp(120), pk(320, -2, .9), pk(3400, 1.5, .8)), .92), "b_ld": lambda x: rv(pan(eq(x, hp(180)), .22), .2, 2.0), "b_ld2": lambda x: rv(pan(eq(x, hp(180)), -.45), .2, 2.0)}
    RP = {"b_bass": [(0, 0), (FES, -5), (STR, -1), (PB, 0)], "b_kit": [(0, 0), (FES, -3), (STR, 0)], "fl": [(0, 0), (PB, -6), (EN, 0)], "b_gl": [(0, 0), (PB, -3.5), (C2, 0)], "b_gr": [(0, 0), (PB, -3.5), (C2, 0)], "b_pno": [(0, 0), (PB, -5), (C2, 0)], "pn": [(0, 0), (LI, -8), (C3, 0)], "pd": [(0, 0), (WI, -4), (FES, 0), (PB, -4), (C2, 0)], "b_ld": [(0, 0), (C3, -2)], "b_ld2": [(0, 0), (C3, -3)]}
    G = F_.tracks(LV, FX, RP, lambda k: {"fk": "dr", "b_kit": "dr", "tk": "dr", "b_bass": "lo", "b_bsv": "lo", "bm": "lo", "sb": "lo", "ck": "fx", "cx": "fx", "st": "fx", "la": "fx"}.get(k, "mus")); mus = G["mus"]; fx_ = G.get("fx", 0); [G.setdefault(k, np.zeros_like(mus)) for k in ("dr", "lo")]
    veq = lambda x, h=115: eq(st(x), hp(h), pk(2700, -2, .7), hs(5500, -1.5)); fx = lambda k, L_, p=0.0, h=230, d=4: 0 if np.abs(V[k]).max() < 1e-4 else pan(F_.lv("v_" + k, veq(vox(V[k], d, .4), h), L_), p)
    SP = F_.steps([(0, 0), (SEA, 5), (WI, -4), (FES, -2), (STR, 6), (PB, -2), (C2, 0)]); QD, QM, QY = F_.steps([(0, 0), (CO, -.6), (IL, 0), (C2, -.6), (LI, 0), (C3, -.6), (EN, 0)]), F_.steps([(0, 0), (PR, -1.2), (CO, -1.6), (IL, 0), (SEA, -.8), (WI, -.5), (FES, -.6), (STR, -1), (PB, -1.4), (C2, -1.6), (LI, 0), (C3, -1.6), (EN, 0)]), F_.steps([(0, -.8), (VA, -1.5), (PR, -1.2), (BK, -.6), (CO, .8), (SEA, 0), (WI, -1), (FES, .2), (STR, .8), (PB, 0), (C2, .8), (LI, -1.5), (C3, 1.0), (EN, .4), (EN + 2, 1.6)])
    if V is None: vo = mus * 0; mx = clip(G["dr"], 1.0, .6) + G["lo"] + mus + fx_
    else:
        on = lambda k: np.abs(V[k]).max() > 1e-4; ld = F_.lv("v_lead", veq(vox(V["lead"], 3.5)), VLV) if on("lead") else mus * 0; sn_ = F_.lv("v_sign", MONO(clip(eq(st(V["sign"]), hp(380, 3), lp(4600, 3), pk(1400, 3, .9)), 2.5, .8)), -13.5) if on("sign") else 0; ln_ = F_.lv('v_line', MONO(veq(vox(V['line'], 4), 150)), -13.5) if on('line') else 0; vo = ld + fx("dl", -23, -.9) + fx("dr", -23, .9) + fx("hs", -23.5, .15) + fx("hi", -27, -.2); vo = vo + (hall(vo, 1.9, 22, 420, 7500)[:s.n] * .09 + F_.lv("v_far", eq(hall(st(V["lead"]), 3.2, 40, 450, 5000)[:s.n], hp(350)), -27) * SP) * op + sn_ + ln_; vo = vo * F_.steps([(0, 0), (FES, 2.5), (STR, .5), (PB, 1.8), (C2, .3), (C3 + 16, 1), (EN, 0)])
        e = np.clip((20 * np.log10(envf(vo, 5, 140) + 1e-6) + 34) / 14, 0, 1); mid = eq(mus, bp(750, 5200, 1)); DK = 20 * np.log10(F_.steps([(0, 4.5), (PB, 8), (C2, 4.5), (LI, 6), (C3, 4.5), (C3 + 16, 6.5), (EN, 4.5)]))[:, 0]; mus = mus - mid * (1 - dB(-DK * e))[:, None].astype(F); mx = clip(G["dr"], 1.0, .6) * QD + (G["lo"] + mus) * QM + fx_; F_.loud(vo, mx, ((8, 16), (16, 22), (24, 32), (33, 41), (41, 48), (57, 61), (61, 65), (65, 68), (69, 73), (73, 81), (81, 89), (89, 96), (97, 106), (109, 117), (117, 124), (125, 132)), log)
    y = (mx + vo) * QY; q = out.rsplit(".", 1)[0]; sf.write(q + "-mx.wav", mx, SR, subtype="FLOAT"); sf.write(q + "-vo.wav", vo, SR, subtype="FLOAT"); return F_.finish(y, out, [pk(180, .5, .8), pk(320, -1, .9), hs(9000, 1.0)], 900, log, MADO, -7.0), vo
if __name__ == "__main__" and "mix" in sys.argv:
    import time; tm = time.time(); V = voices() if "inst" not in sys.argv else None; V = V and {k: v * (0 if k in os.environ.get("VSKIP", "").split(",") else 1) for k, v in V.items()}; print("歌", round(time.time() - tm), "秒", flush=True); band(); print("音の種類", len(s.T), round(time.time() - tm), "秒", flush=True); y, vo = mixdown(V, sys.argv[sys.argv.index("mix") + 1]); print("長さ", round(len(y) / SR, 1), "秒", round(time.time() - tm), "秒")
if __name__ == "__main__" and "words" in sys.argv:      # 言葉のためし: 1句ずつ、声だけを、機械に聞き取らせる
    def cut_(N): C = [[N[0]]]; [C[-1].append(b) if b[0] - a[0] - a[1] < .3 else C.append([b]) for a, b in zip(N, N[1:])]; return C
    for N in [N for S_ in (V1, P1, C1, TOUR, P2, C2_, LN_, C3_) for N in cut_(S_)]: a0 = N[0][0] - .5; x = eq(st(vox(st(T.sing([(a - a0, d, p, w, *f) for a, d, p, w, *f in N], N[-1][0] + N[-1][1] - a0 + .6, "cute", sCons=1.9, hCons=2.9)), 4)), pk(2700, -2, .7), hs(5500, -1.5)); print("".join(e[3] for e in N), "→", words(x), flush=True)
