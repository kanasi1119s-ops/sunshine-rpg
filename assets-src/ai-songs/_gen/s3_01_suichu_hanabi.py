#!/usr/bin/env python3
# 「水中花火」（仮）— 重音テト（クリア）。128・ロ長調。芯は「芯のためし 1」（sk_01_drops。旭さんの15曲のくせから、1音ずつ手で書いた、しずくのように落ちる鍵盤）。141小節・約4分25秒
# 物語: 海の底の街で暮らす子が、遠い水面に咲く花（花火）に、あこがれる。「さわれないから、わすれなさい」と言われても、こんや、会いに泳いでいく。水面に出て、はじめて、ほんとうの花火を見る
#   花火が終わる。岸で、ひとりで、線香花火のさいごの1本をともしている人がいる。ありがとうと言いたくて、海へもどって、海の中を光らせて、花を咲かせる（＝水中花火）。また来年、おなじ場所で。さいごは、また海の底へ しずんで、音が、あとから、胸に届く
# この曲だけの所:
#   ・光が先に来て、音は、あとから来る。泳いで近づくほど、そのすきまが短くなって、水面に出た瞬間（サビ）に、光と音が、いっしょになる
#   ・はじめに1回だけ、花火の下の、明るい音が鳴って、すぐ海の底へ しずんでいく。水の中では、伴奏がくぐもっている。のぼるほど明るくなって、水面に出た瞬間に、ぜんぶ、はっきり聞こえる
#   ・キックと鍵盤は、同時には鳴らない（しずくは、キックのすきまに落ちる）
import sys, os, functools; _H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_H, os.path.join(_H, "../../../tools/neo"), os.path.join(_H, "../../../tools/surge")]
from full import *
from trial import N_, t_, osc, nz, saw, S2, LP
import sk_01_drops as D
VA, PR, CO, IN, V2, P2, C2, I2, BR, C3, OU, END = 4, 20, 28, 44, 52, 68, 76, 92, 100, 108, 132, 141
s = Song(128, END, tail=2.4); F_ = Full(s, "/tmp/s3w"); T = Teto(); t = s.t; q16 = s.b / 4; R = np.random.default_rng(31); P = lambda *a, **k: s.put(*a, **k)
RV, RP_, RC = [0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 8, 9, 10, 5, 6, 7], [4, 5, 10, 11, 8, 9, 10, 11], [6, 12, 10, 7, 6, 5, 13, 14, 10, 12, 4, 7, 8, 9, 10, 15]
RW = [0, 1, 2, 3] + RV + RP_ + RC + [4, 5, 6, 7, 8, 9, 10, 11] + RV + RP_ + RC + [10, 12, 6, 7, 8, 9, 10, 11] + [0, 1, 2, 3, 10, 5, 6, 7] + RC[:15] + [7] + [6, 12, 10, 7, 6, 7, 10, 15] + [0, 1, 2, 3, 0, 1, 2, 3] + [0]      # 小節 → 芯のためし 1 の、どの小節の弾き方か
SH = lambda b: 1 if C3 <= b < OU else 0      # さいごのサビだけ、半音上げる
nm = lambda p: "C C# D D# E F F# G G# A A# B".split()[int(p) % 12] + str(int(p) // 12 - 1)
# 和音の音（重ねる声のため）
CPC = {0: "E G# B D# A#", 1: "G# B D# F# A#", 2: "E G# B D# A#", 3: "F# B C# E", 4: "E G# B D# A#", 5: "G# B D# F# A#", 6: "E G# B D# F#", 7: "F# C# B A#", 8: "G B D F# C#", 9: "D F# A E", 10: "E G# B D# F#", 11: "F# A# C# E", 12: "G# B D# F# A#", 13: "G B D F# C#", 14: "D F# A E", 15: "E G# B D# F#"}
CP = {k: {n2m(x + "4") % 12 for x in v.split()} for k, v in CPC.items()}
# ==================== 歌 ====================
L = lambda b, w, p_, k, fl={}, e=3: LP(s, b, w, p_, k, fl, e, gap=7)
V1 = L(VA, "う み の そ こ で わ よ る が な が い", "B3 D#4 F#4 G#4 F#4 D#4 F#4 G#4 A#4 G#4 F#4 G#4 D#4", [2, 4, 6, 8, 10, 12, 14, 20, 22, 24, 26, 28, 30], {}, 3.5) \
   + L(VA + 2, "と お い み な も に は な が さ い た", "D#4 D#4 F#4 G#4 B4 A#4 G#4 C#5 C#5 B4 A#4 G#4 F#4", [2, 4, 6, 8, 10, 12, 14, 20, 22, 24, 26, 28, 30], {}, 3.5) \
   + L(VA + 4, "あ か と あ お の ひ か り が ゆ れ て", "B3 D#4 F#4 G#4 F#4 D#4 F#4 G#4 B4 A#4 G#4 F#4 D#4", [2, 4, 6, 8, 10, 12, 16, 18, 20, 22, 24, 26, 28], {}, 5) \
   + L(VA + 6, "お と わ あ と か ら む ね に と ど く", "D#4 E4 F#4 G#4 B4 B4 A#4 C#5 B4 A#4 B4 C#5 C#5", [2, 4, 6, 8, 10, 12, 14, 20, 22, 24, 26, 28, 30], {12: "v"}, 5) \
   + L(VA + 8, "あ れ わ な ん だ ろ お だ れ に き い て も", "F#4 G#4 A#4 B4 B4 A#4 G#4 F#4 D#4 F#4 G#4 A#4 G#4 F#4 D#4", [4, 6, 8, 10, 11, 12, 14, 16, 20, 22, 24, 26, 28, 30, 32], {}, 3) \
   + L(VA + 10, "さ わ れ な い か ら わ す れ な さ い と", "B4 B4 C#5 D5 C#5 B4 F#4 A4 A4 B4 A4 F#4 E4 F#4", [4, 6, 8, 10, 12, 14, 16, 20, 22, 24, 26, 28, 30, 32], {}, 3) \
   + L(VA + 12, "そ れ で も ま ぶ た の う ら で ひ ら く", "G#4 G#4 B4 A#4 G#4 F#4 G#4 B4 D#5 C#5 B4 A#4 B4 G#4", [4, 6, 8, 10, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32], {}, 3) \
   + L(VA + 14, "こ ん や こ そ あ い に ゆ く よ", "G#4 G#4 B4 D#5 C#5 C#5 C#5 D#5 E5 D#5 C#5", [4, 6, 8, 10, 12, 18, 20, 22, 24, 26, 28], {10: "v"}, 3.8)
P1 = L(PR, "ひ と か き ご と に あ か る く な る", "B4 B4 C#5 D#5 D#5 C#5 B4 G#4 B4 C#5 D#5 C#5 B4", [0, 2, 4, 6, 8, 10, 12, 16, 18, 20, 22, 24, 26], {}, 5) + L(PR + 2, "ふ た か き ご と に お と が ち か い", "C#5 C#5 D#5 E5 E5 D#5 C#5 A#4 C#5 D#5 E5 D#5 C#5", [0, 2, 4, 6, 8, 10, 12, 16, 18, 20, 24, 26, 28], {}, 3) \
   + L(PR + 4, "あ わ お お い こ し て", "D5 D5 C#5 B4 D5 E5 F#5 E5", [0, 2, 4, 8, 10, 12, 14, 16], {7: "v"}, 11) + L(PR + 6, "そ ら の ゆ か お た た く", "D#5 D#5 C#5 D#5 E5 F#5 C#5 E5 F#5", [0, 2, 4, 8, 10, 12, 16, 18, 20], {8: "v"}, 7)
HK = lambda b: L(b, "ひ ら け ひ ら け", "F#4 B4 D#5 G#4 B4 F#5", [0, 2, 4, 16, 18, 20], {2: "/v!", 5: "/v!"}, 11) + L(b + 2, "よ る の は な", "G#5 F#5 D#5 E5 C#5", [0, 4, 6, 8, 12], {0: "!", 4: "v"}, 14)
C1 = HK(CO) + L(CO + 4, "い き お わ す れ て み あ げ て る", "D#5 D#5 C#5 B4 C#5 D#5 B4 D#5 F#5 D#5 C#5 B4", [0, 2, 4, 6, 8, 10, 12, 16, 18, 20, 22, 24], {8: "/", 11: "v"}, 6) + L(CO + 6, "ち い さ な わ た し が こ こ に い る", "D5 D5 E5 F#5 D5 C#5 B4 C#5 A4 B4 D5 E5 F#5", [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 24, 26], {12: "v"}, 5) \
   + HK(CO + 8) + L(CO + 12, "み ず の な か え わ も ど れ な い", "B4 D5 D5 E5 F#5 E5 D5 E5 F#5 A5 F#5 E5", [0, 2, 4, 6, 8, 10, 12, 16, 18, 20, 22, 24], {9: "/", 11: "v"}, 6) + L(CO + 14, "き れ い な も の お み た か ら", "D#5 D#5 E5 F#5 G#5 F#5 D#5 C#5 D#5 C#5 B4", [0, 2, 4, 6, 8, 10, 12, 16, 18, 20, 22], {4: "!", 10: "v"}, 14)
# ---- 2番: 花火が終わったあと。岸で、ひとりで、さいごの1本をともしている人
W1 = L(V2, "さ い ご の は な が き え た あ と に", "B3 D#4 F#4 G#4 F#4 D#4 F#4 G#4 A#4 G#4 F#4 G#4 D#4", [2, 4, 6, 8, 10, 12, 14, 20, 22, 24, 26, 28, 30], {}, 3.5) + L(V2 + 2, "け む り の に お い し ず か な う み", "D#4 D#4 F#4 G#4 B4 A#4 G#4 C#5 C#5 B4 A#4 G#4 F#4", [2, 4, 6, 8, 10, 12, 14, 20, 22, 24, 26, 28, 30], {}, 3.5) \
   + L(V2 + 4, "か え り か け た ら き し の ほ お で", "B3 D#4 F#4 G#4 F#4 D#4 F#4 G#4 B4 A#4 G#4 F#4 D#4", [2, 4, 6, 8, 10, 12, 14, 20, 22, 24, 26, 28, 30], {}, 3.5) + L(V2 + 6, "ち い さ な ひ ば な が ゆ れ て い た", "D#4 E4 F#4 G#4 B4 B4 A#4 B4 C#5 B4 A#4 B4 C#5", [2, 4, 6, 8, 10, 11, 12, 14, 20, 22, 24, 26, 28], {12: "v"}, 7) \
   + L(V2 + 8, "だ れ か が ひ と り で か が ん で い た", "F#4 G#4 A#4 B4 B4 A#4 G#4 F#4 D#4 F#4 G#4 A#4 G#4 D#4", [4, 6, 8, 10, 11, 12, 14, 16, 20, 22, 24, 26, 28, 30], {}, 5) + L(V2 + 10, "せ ん こ お は な び の さ い ご の ひ か り", "B4 B4 C#5 D5 D5 C#5 B4 F#4 A4 A4 B4 A4 F#4 E4 F#4", [4, 6, 8, 10, 11, 12, 14, 16, 20, 22, 24, 26, 28, 30, 32], {}, 3) \
   + L(V2 + 12, "お と の し な い ち い さ な は な も", "G#4 G#4 B4 A#4 G#4 F#4 B4 D#5 C#5 B4 A#4 B4 G#4", [4, 6, 8, 12, 14, 16, 20, 22, 24, 26, 28, 30, 32], {}, 3) + L(V2 + 14, "お な じ く ら い き れ い だ ね", "G#4 G#4 B4 D#5 C#5 C#5 D#5 E5 D#5 C#5 C#5", [4, 6, 8, 10, 12, 14, 20, 22, 24, 26, 28], {10: "v"}, 3.8)
Q1 = L(P2, "あ り が と お と い い た く て", "B4 B4 C#5 D#5 C#5 B4 G#4 B4 C#5 D#5 C#5", [0, 2, 4, 6, 8, 10, 16, 18, 20, 22, 24], {}, 6) + L(P2 + 2, "う み の こ と ば で よ ん で み る", "C#5 C#5 D#5 E5 E5 D#5 C#5 A#4 C#5 D#5 E5 C#5", [0, 2, 4, 6, 8, 10, 12, 16, 18, 20, 24, 26], {}, 5) \
   + L(P2 + 4, "と ど か な い か ら", "D5 D5 C#5 B4 D5 E5 F#5", [0, 2, 4, 8, 10, 12, 16], {6: "v"}, 11) + L(P2 + 6, "う み え も ど ろ お", "D#5 D#5 C#5 D#5 E5 F#5 F#5", [0, 2, 4, 8, 10, 12, 16], {6: "\\"}, 7)
hk = lambda b, w, k=(0, 4, 6, 8, 12), p_="G#5 F#5 D#5 E5 C#5": L(b, "ひ ら け ひ ら け", "F#4 B4 D#5 G#4 B4 F#5", [0, 2, 4, 16, 18, 20], {2: "/v!", 5: "/v!"}, 11) + L(b + 2, w, p_, list(k), {0: "!", len(k) - 1: "v"}, 14)
S12, S13 = [0, 2, 4, 6, 8, 10, 12, 16, 18, 20, 22, 24], [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 24, 26]
C1b = hk(C2, "よ る の う み") + L(C2 + 4, "さ か な も か い も ひ か り だ す", "D#5 D#5 C#5 B4 C#5 D#5 B4 D#5 F#5 D#5 C#5 B4", S12, {8: "/", 11: "v"}, 6) + L(C2 + 6, "み な も の う え ま で と ど く か な", "D5 D5 E5 F#5 D5 C#5 B4 C#5 A4 B4 D5 E5 F#5", S13, {12: "v"}, 5) \
   + hk(C2 + 8, "よ る の う み") + L(C2 + 12, "み ず の な か に も は な が さ く", "B4 D5 D5 E5 F#5 E5 D5 E5 F#5 A5 F#5 E5", S12, {9: "/", 11: "v"}, 6) + L(C2 + 14, "き れ い と き み が わ ら う か ら", "D#5 D#5 E5 F#5 G#5 F#5 D#5 C#5 D#5 C#5 B4 B4", S12, {4: "!", 11: "v"}, 12)
BRV = L(BR, "ま た ら い ね ん の な つ の よ る", "F#4 G#4 B4 A#4 G#4 F#4 D#4 D#4 F#4 G#4 A#4 F#4", [2, 4, 6, 8, 10, 12, 14, 20, 22, 24, 26, 30], {11: "v"}, 7) + L(BR + 2, "お な じ ば しょ で あ い ま しょ お", "E4 G#4 B4 B4 A#4 G#4 F#4 G#4 A#4 B4 C#5", [2, 4, 6, 10, 12, 14, 20, 22, 24, 26, 28], {10: "v"}, 7) \
   + L(BR + 4, "や く そ く の か わ り に", "G#4 B4 D#5 C#5 B4 A#4 B4 C#5 F#4", [2, 4, 6, 8, 10, 18, 20, 22, 26], {8: "v"}, 6) + L(BR + 6, "ひ と つ ず つ ひ か ろ お", "B4 B4 C#5 D#5 C#5 C#5 D#5 E5 F#5", [0, 2, 4, 6, 8, 14, 16, 18, 20], {8: "/v"}, 8)
up1 = lambda N: [(a, d, p + 1, w, f) for a, d, p, w, f in N]
C1c = up1(hk(C3, "そ ら と う み") + L(C3 + 4, "ふ た つ の は な が て ら し あ う", "D#5 D#5 C#5 B4 C#5 D#5 B4 D#5 F#5 D#5 C#5 B4", S12, {8: "/", 11: "v"}, 6) + L(C3 + 6, "ち い さ な わ た し と ち い さ な き み", "D5 D5 E5 F#5 D5 C#5 B4 C#5 A4 B4 D5 D5 E5 F#5", [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26], {13: "v"}, 5) \
   + hk(C3 + 8, "そ ら と う み") + L(C3 + 12, "み ず の な か か ら み え る か な", "B4 D5 D5 E5 F#5 E5 D5 E5 F#5 A5 F#5 E5", S12, {9: "/", 11: "v"}, 6) + L(C3 + 14, "き れ い な も の お あ り が と お", "D#5 D#5 E5 F#5 G#5 F#5 D#5 C#5 D#5 E5 D#5 C#5", S12, {4: "!", 11: "v"}, 7) \
   + hk(C3 + 16, "よ る の は な") + L(C3 + 20, "ら い ね ん も こ こ で あ え る よ お に", "D#5 D#5 E5 F#5 D#5 C#5 B4 C#5 C#5 D#5 E5 F#5 E5 C#5", [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26], {13: "v"}, 5) + L(C3 + 22, "ま た あ い に ゆ く よ", "F#5 G#5 F#5 D#5 F#5 E5 D#5 B4", [0, 2, 4, 6, 8, 16, 20, 24], {1: "!", 7: "v"}, 14))
OUV = L(OU + 2, "お と わ あ と か ら む ね に と ど く", "D#4 E4 F#4 G#4 B4 B4 A#4 C#5 B4 A#4 B4 C#5 B4", [2, 4, 6, 8, 10, 12, 14, 20, 22, 24, 26, 28, 30], {12: "v"}, 14)
def row(sec): return RW[max(0, min(len(RW) - 1, int((sec - s.head) / (16 * q16) + .02)))]
def harm(N, lo=-9, hi=-3): sh = lambda a: SH(int((a - s.head) / (16 * q16) + .02)); return [(a, d, next((p + k for k in sorted(range(lo, hi + 1), key=lambda k: abs(abs(k) - 4)) if round(p - sh(a) + k) % 12 in CP[row(a)]), p - 5 if hi < 0 else p + 5), w, "") for a, d, p, w, f in N]
# ==================== 音 ====================
KT = []
def boom(near=1.0):      # 花火の音: 遠いほど、低い所だけになる
    u = t_(1.5); f = 38 + 62 * np.exp(-u / .035) + 12 * np.exp(-u / .2); x = mixn(S2(osc(f) * np.exp(-u / .34)) * .9, eq(cut(smp("perc_impact1"), 1.1, 700), lp(3200)) * .55, eq(cut(smp("BDrumNew_hit_v7_rr1"), .9, 600), lp(2400)) * .5); return fade(eq(clip(x, 4, .75), lp(240 * (3600 / 240) ** near, 3)), 2, 500)
def spark(seed, near=1.0, n=26, ns="F#6 G#6 B6 C#7 D#7 F#7"):      # ひらいた光: 小さな鈴が、ぱらぱらと、こぼれ落ちる
    r = np.random.default_rng(seed); K = [N_(x) for x in ns.split()]; o = np.zeros((int(1.7 * SR), 2), F)
    for i in range(n):
        a = .7 * r.random() ** 1.7; m = K[int(np.clip((1 - a / .75) * len(K) + r.normal(0, 1.2), 0, len(K) - 1))]; u = t_(.5); y = (osc(hz(m) * (1 + r.normal(0, .0006))) * np.exp(-u / (.05 + .11 * r.random())) + .25 * osc(hz(m) * 2.76) * np.exp(-u / .02)) * np.minimum(1, u / .003); q = r.uniform(-1, 1) * (.35 + .65 * a / .7); i0 = int(a * SR); g = (.35 + .65 * r.random()) * (1 - .55 * a)
        o[i0:i0 + len(u)] += (y[:, None] * np.array([np.cos((q + 1) * np.pi / 4), np.sin((q + 1) * np.pi / 4)]) * g).astype(F)[:len(o) - i0]
    c = nz(1.7, seed + 7); u = t_(1.7); g = np.convolve((r.random(len(u) // 60 + 2) ** 9).repeat(60)[:len(u)], np.hanning(90) / np.hanning(90).sum(), "same") * np.exp(-u / .32) * np.minimum(1, u / .01); return fade(mixn(o * .5, eq(c * g[:len(c), None].astype(F), bp(3000, 9000)) * .3 * max(0, near - .6) / .4), 2, 400)      # ぱちぱち は、近い花火だけ（遠い時に入れると、雑音に聞こえる）
@functools.lru_cache(None)
def _uu(k): return st(T.sing([(.05, 3.6, "G4", k, "0")], 3.9, "soft", seed=37))[int(.4 * SR):int(3.4 * SR)]
def choir(ns, sec, k="う", a=300, z=500):
    o = 0; n = int(sec * SR)
    for i, x in enumerate(ns.split()): y = semi(_uu(k), N_(x) - 67); y = np.tile(np.vstack([y, y[::-1]]), (n // (2 * len(y)) + 1, 1))[:n]; o = o + pan(y, (-.85, .75, -.35, .45)[i % 4])
    return fade(o, a, z) * .5
def deep(m, d): u = t_(d); y = osc(hz(m)) * .9 + .25 * osc(hz(m + 12)) * np.exp(-u / .9); return fade(clip(S2(y), 3, .85), 25, 90)      # 水の中の、丸い低音
ROOT = {**D.ROOT, 0: "E2", 1: "G#1", 2: "E2", 3: "F#1"}; PADS = {**D.PAD, 0: D.PAD[4], 1: D.PAD[5], 2: D.PAD[6], 3: D.PAD[7]}
VO5 = {0: "B4 D#5 F#5", 1: "B4 D#5 F#5", 2: "B4 D#5 G#5", 3: "B4 C#5 F#5", 4: "B4 D#5 F#5", 5: "B4 D#5 F#5", 6: "B4 D#5 G#5", 7: "A#4 C#5 F#5", 8: "B4 D5 F#5", 9: "A4 D5 F#5", 10: "B4 D#5 G#5", 11: "A#4 C#5 F#5", 12: "B4 D#5 F#5", 13: "B4 D5 F#5", 14: "A4 D5 F#5", 15: "B4 D#5 F#5"}
# 海の花（わたしが咲かせる花）: 空の花火は「落ちるしずく」、海の花は「のぼる和音」。1小節ごとに、手で書く（16分の番号:和音）。4つ打ちの所には、重ならない
UP = {6: "2:E4+G#4+B4 5:G#4+B4+D#5 7:B4+D#5+F#5 10:D#5+F#5+G#5 13:F#5+G#5+B5 14:G#5+B5+D#6", 12: "1:D#4+G#4+B4 3:G#4+B4+D#5 6:B4+D#5+F#5 9:D#5+F#5+A#5 11:F#5+A#5+B5 14:A#5+D#6",
      10: "1:E4+G#4+B4 5:B4+D#5+F#5 6:D#5+F#5+G#5 10:F#5+G#5+B5 13:G#5+B5+D#6 15:B5+D#6+F#6", 7: "2:F#4+B4+C#5 5:B4+C#5+E5 9:C#5+E5+A#5 11:E5+F#5+A#5 14:F#5+A#5+C#6", 5: "1:B3+D#4+F#4 3:D#4+F#4+A#4 6:F#4+A#4+B4 9:A#4+B4+D#5 11:B4+D#5+F#5 14:D#5+F#5+A#5",
      13: "2:D4+G4+B4 5:G4+B4+D5 7:B4+D5+F#5 10:D5+F#5+B5 13:F#5+B5+C#6 15:B5+D6", 14: "1:F#4+A4+D5 3:A4+D5+E5 6:D5+E5+F#5 9:E5+F#5+A5 11:F#5+A5+D6 14:A5+D6+E6", 4: "2:E4+G#4+B4 5:G#4+B4+D#5 7:B4+D#5+G#5 10:D#5+G#5+A#5 14:G#5+A#5+D#6",
      8: "1:G4+B4+D5 3:B4+D5+F#5 6:D5+F#5+B5 10:F#5+B5+D6 13:B5+D6 14:D6+F#6", 9: "2:D4+F#4+A4 5:F#4+A4+E5 7:A4+E5+F#5 10:E5+F#5+A5 13:F#5+A5+E6 15:A5+D6+F#6", 15: "1:E4+G#4+D#5 3:G#4+B4+D#5 6:B4+D#5+A#5 9:D#5+G#5+A#5 11:G#5+A#5+D#6", 11: "1:F#4+A#4+C#5 3:A#4+C#5+E5 6:C#5+E5+F#5 9:E5+F#5+A#5 10:F#5+A#5+C#6"}
# 合間の「海の返事」: 歌の「ひらけ ひらけ」の節を、和音で（いちばん上の音が、節）
SEA = {1: "2:B3+D#4+F#4 5:D#4+F#4+B4 7:F#4+B4+D#5 14:D#5+F#5+A#5", 3: "2:B3+E4+G#4 5:E4+F#4+B4 7:A#4+C#5+F#5 14:C#5+F#5+A#5", 5: "2:D4+F#4+A4 5:F#4+A4+D5 7:A4+D5+F#5 13:D5+F#5+A5 15:F#5+A5+D6"}
KO = 0; U = lambda n: N_(n) + KO
def key_(o): global KO; KO = o
ups = lambda ns: " ".join(nm(U(x)) for x in ns.split())
def drops(b, k, g=0.0, z=17, thin=False, tr="rh", px=0.0, z0=0):      # 芯のためし 1 の右手（しずく）。thin＝いちばん上の音だけ
    bar = D.RH[k]; ON = [bt * 4 + 1 + i for bt, beat in enumerate(bar.split("|")) for i, c in enumerate(beat.split()) if c != "."]
    for bt, beat in enumerate(bar.split("|")):
        ks = beat.split(); tp = [max(N_(n) for n in c_.split("+")) for c_ in ks if c_ != "."] or [0]; hi, lo_ = max(tp), min(tp)
        for i, c in enumerate(ks):
            q = bt * 4 + 1 + i
            if c == "." or q >= z or q < z0: continue
            d = min(next((x for x in ON if x > q), 17.5) - q, 4.4) * q16; v = (.66 + .34 * ((max(N_(n) for n in c.split("+")) - lo_) / (hi - lo_) if hi > lo_ else 1)) * (1.0, .94, .9)[i] * (1.0, .92, .96, .95)[bt]; cs = c.split("+"); cs = [max(cs, key=N_)] if thin else cs
            for j, n in enumerate(cs): P(tr, D.key(U(n), d, v * (1 if j == 0 else .7)), t(b, q) + R.normal(0, .0025) + j * .003, g + 20 * np.log10(v) * .55 + R.normal(0, .35), (.12, -.05, -.2)[i] + (.25 if N_(n) > 85 else 0) + px)
def left(b, k, g=0.0, tr="lh"):
    for e in D.LH[k].split():
        q, ns = e.split(":"); q = float(q); two = "+" in ns
        for j, n in enumerate(ns.split("+")): P(tr, D.key(U(n), (1.5 if two else 1.1) * q16, .66 if two else .5), t(b, q) + R.normal(0, .003) + j * .004, g + (0 if two else -2) + R.normal(0, .4), -.3 + .2 * j)
def bloom(ns, d, v=1.0):      # 海の花の音: 和音が、ふわっと ひらく（フィルターが、下から開いて、ゆっくり閉じる）
    n = int((d + .2) * SR); y = sum(pad(mixn(pan(rel_(D.tone("saw_keys", N_(m), 3.0), d), (-.75, .6, -.15)[i % 3]), pan(rel_(D.tone("pulse_glide", N_(m)), d), (.5, -.5, .1)[i % 3]) * .6), n) for i, m in enumerate(ns)); u = np.arange(len(y)) / SR
    return fade(sweep(y, 450 + 6800 * (1 - np.exp(-u / .03)) * np.exp(-u / .55), "lp", .85), 3, 60) * .4 * v
rel_ = lambda x, d: D.rel(x, d, .2)
def rises(b, k, g=0.0, tb=None, pn=0.0):
    ev = [(float(e.split(":")[0]), [nm(U(n)) for n in e.split(":")[1].split("+")]) for e in (tb or UP)[k].split()]
    for j, (q, ns) in enumerate(ev): d = min((ev[j + 1][0] if j + 1 < len(ev) else 16.6) - q, 6.5) * q16; P("rise", pan(bloom(ns, d * .96, .78 + .22 * j / max(1, len(ev) - 1)), pn), t(b, q) - .008 + R.normal(0, .002), g + R.normal(0, .3))
def sub_(b, k, g=0.0, m=0):      # 海の低音: 長く、のばす
    for q, d, o in (((1, 6.6, 0), (9, 4.4, 0), (14, 1.8, 12)) if m % 2 == 0 else ((1, 10.4, 0), (13, 2.7, 12))): x = U(ROOT[k]); x = x - 12 if x > 38 else x; P("bass", D.low(nm(x + o), min(1.15, d * q16)), t(b, q), g - (2.5 if o else 0))
def half_(b, k, i, g=0.0):      # 海の拍: 半分の速さ。スネアは、3拍めに1つだけ
    for q in ((0,), (0, 12), (0,), (0, 4))[i % 4]: P("kick", D.kik(U(ROOT[k])), t(b, q), g - (0 if q == 0 else 1.5)); KT.append(t(b, q))
    P("sn", D.SN, t(b, 8), g + 1.0); P("sn2", SNB, t(b, 8), g); [P("sn", D.SN, t(b, q), g - 12) for q in ((), (15,), (6,), (13, 15))[i % 4]]
    for j in range(16):
        if j % 4 and (j % 2 == 0 or (i + j) % 5 == 0): P("hat", D.HH[j % 3], t(b, j), g + (0, -8, -1, -7)[j % 4] + R.normal(0, .8), (-1) ** (j // 2) * .5)
    [P("op", D.OP, t(b, q), g - 1, -.25) for q in ((6,), (14,))[i % 2]]
def kamuro():      # しだれ柳の花火: 金の粒が、ゆっくり、長く、落ちてくる
    r_ = np.random.default_rng(77); o = np.zeros((int(5.2 * SR), 2), F); K = [N_(x) for x in "D#7 B6 G#6 F#6 D#6 B5 G#5 F#5".split()]
    for i in range(64):
        a = 3.9 * r_.random() ** 1.25; m = K[int(np.clip(a / 3.9 * len(K) + r_.normal(0, .9), 0, len(K) - 1))]; u = t_(1.0); y = (osc(hz(m)) + .2 * osc(hz(m) * 2.76) * np.exp(-u / .03)) * np.exp(-u / (.1 + .16 * r_.random())) * np.minimum(1, u / .005); q = r_.uniform(-1, 1) * (.3 + .7 * a / 3.9); i0 = int(a * SR); g = (.3 + .7 * r_.random()) * (1 - .72 * a / 3.9)
        o[i0:i0 + len(u)] += (y[:, None] * np.array([np.cos((q + 1) * np.pi / 4), np.sin((q + 1) * np.pi / 4)]) * g).astype(F)[:len(o) - i0]
    return fade(o * .5, 2, 900)
SNB = fade(tin(mixn(eq(cut(smp("sn_zome"), .3, 220), hp(180)) * .7, eq(nz(.5, 9) * (np.exp(-t_(.5) / .13) * np.minimum(1, t_(.5) / .002))[:, None].astype(F), bp(900, 7000)) * .28), 1.0, 1.8, .2)[:int(.6 * SR)], .3, 260)      # 海の拍の、大きなスネア（響きが長い）
RIM = fade(mixn(eq(cut(smp("elec_wood"), .09, 60), hp(500)) * .6, eq(cut(smp("sn_dub"), .07, 45), hp(900)) * .5), .1, 40); SKK = lambda m: fade(eq(D.kik(m), lp(900, 2)), 2, 60)
def pads(b, k, g=0.0): P("pad", D.pad_(ups(PADS[k]), 6.6 * q16), t(b, 1), g); P("pad", D.pad_(ups(PADS[k]), (5.6 if k != 11 else 2.6) * q16), t(b, 9), g - 1)
def beat(b, k, i, g=0.0, last=False):      # キック・低音・スネア・ハット（芯のためし 1 と同じ。キックのすきまに低音）
    for q in ((0, 4, 8, 12) if not last else (0, 4, 8)): P("kick", D.kik(U(ROOT[k])), t(b, q), g + (0 if q in (0, 8) else -.6)); KT.append(t(b, q))
    for e in D.BS[k].split():
        q, n, d = e.split(":")
        if not (last and float(q) >= 12): P("bass", D.low(U(n), float(d) * q16), t(b, float(q)), g + (0 if float(q) in (1, 2, 6, 10) else -1.5))
    for q in (4, 12) if not last else (4,): P("sn", D.SN, t(b, q), g)
    for q in ((15,), (7,), (13, 15), (10, 13, 14, 15))[i % 4]: P("sn", D.SN, t(b, q), g - 13 + (q > 12) * 4) if not (last and q > 11) else None
    for j in range(16 if not last else 12):
        if j % 4: P("hat", D.HH[j % 3], t(b, j), g + (0, -9, -3, -7)[j % 4] + R.normal(0, .8), (-1) ** j * .4)
    [P("op", D.OP, t(b, q), g, .25) for q in ((2, 10) if i % 2 == 0 else (6, 14)) if not (last and q > 11)]
FW = [(0, 0, 0, 1, -.3), (2, 8, 14, .15, .4), (VA, 0, 12, .15, -.5), (VA + 2, 0, 12, .2, .5), (VA + 4, 0, 10, .27, -.3), (VA + 6, 0, 10, .33, .6), (VA + 8, 0, 8, .4, -.6), (VA + 10, 0, 8, .45, .3), (VA + 12, 0, 6, .52, -.3), (VA + 14, 0, 6, .58, .5), (PR, 0, 4, .66, -.4), (PR + 2, 0, 3, .74, .4), (PR + 4, 0, 2, .82, -.2), (PR + 5, 8, 1, .88, .3),      # (小節, 光の場所, 音がおくれる長さ, 近さ, 左右)
      (CO, 4, 0, 1, -.4), (CO + 1, 4, 0, 1, .4), (CO + 2, 12, 0, 1, 0), (CO + 4, 0, 0, .9, .5), (CO + 6, 0, 0, .8, -.5), (CO + 8, 4, 0, 1, .4), (CO + 9, 4, 0, 1, -.4), (CO + 10, 12, 0, 1, 0), (CO + 12, 0, 0, .9, -.5), (CO + 13, 4, 0, .9, .5), (CO + 14, 8, 0, 1, 0), (IN, 0, 0, 1, -.5), (IN + 2, 0, 0, 1, .5), (IN + 4, 0, 0, 1, 0), (IN + 6, 0, 0, 1, -.4), (IN + 7, 8, 0, 1, .4),
      (C2 + 1, 4, 0, 1, .4), (C2 + 2, 12, 0, 1, 0), (C2 + 4, 0, 0, .9, .5), (C2 + 6, 0, 0, .9, -.5), (C2 + 8, 4, 0, 1, .4), (C2 + 9, 4, 0, 1, -.4), (C2 + 10, 12, 0, 1, 0), (C2 + 12, 0, 0, .9, -.5), (C2 + 13, 4, 0, .9, .5), (C2 + 14, 8, 0, 1, 0), (I2, 0, 0, 1, -.6), (I2 + 1, 0, 0, 1, .6), (I2 + 2, 0, 0, 1, -.3), (I2 + 3, 0, 0, 1, .3), (I2 + 4, 0, 0, 1, -.6), (I2 + 5, 0, 0, 1, .6), (I2 + 6, 0, 0, 1, 0), (BR, 0, 8, .4, .5), (BR + 4, 0, 10, .3, -.5),
      (C3, 4, 0, 1, -.4), (C3 + 1, 4, 0, 1, .4), (C3 + 2, 12, 0, 1, 0), (C3 + 4, 0, 0, .9, .5), (C3 + 6, 0, 0, .9, -.5), (C3 + 8, 4, 0, 1, .4), (C3 + 9, 4, 0, 1, -.4), (C3 + 10, 12, 0, 1, 0), (C3 + 12, 0, 0, .9, -.5), (C3 + 13, 4, 0, .9, .5), (C3 + 14, 8, 0, 1, 0), (C3 + 16, 4, 0, 1, -.6), (C3 + 17, 4, 0, 1, .6), (C3 + 18, 12, 0, 1, 0), (C3 + 20, 0, 0, 1, -.5), (C3 + 21, 0, 0, 1, .5), (C3 + 21, 8, 0, .95, -.6), (C3 + 22, 0, 0, 1, .6), (C3 + 22, 4, 0, .95, -.3), (C3 + 22, 8, 0, 1, .2), (C3 + 22, 12, 0, .95, -.7), (C3 + 23, 0, 0, 1, .7), (C3 + 23, 4, 0, .95, -.5), (C3 + 23, 6, 0, .95, .4), (C3 + 23, 8, 0, 1, -.2), (C3 + 23, 10, 0, .95, .6), (C3 + 23, 12, 0, 1, 0),
      (OU + 2, 0, 8, .45, .4), (OU + 4, 0, 12, .28, -.3), (OU + 6, 0, 18, .14, .2)]
def voices():
    V = {}; g = F_.sing(T, sCons=1.9, hCons=2.9); V["lead"] = g(V1 + P1 + C1 + W1 + Q1 + C1b + BRV + C1c + OUV, 2); big = C1 + P1[-9:] + C1b + Q1[-7:] + C1c; V["dl"], V["dr"] = g(big, 3, glide=.06), g(big, 4, glide=.035); V["hs"] = g(harm(C1 + P1[26:] + C1b + Q1[23:] + BRV[21:] + C1c), 5); V["hi"] = g(harm([e for e in C1c if e[0] >= t(C3 + 16) and e[2] < N_("F#5") + 1], 3, 5), 6, "soft"); return V
def splash_():      # 海へ もぐる: 「どぼん」のあと、音が くぐもる
    u = t_(1.6); n = sweep(nz(1.61, 77)[:len(u)], 300 + 7000 * np.exp(-u / .12), "lp", .7) * (np.minimum(1, u / .006) * np.exp(-u / .3))[:, None].astype(F); return fade(mixn(n * .35, boom(.45) * .9), 2, 500)
def band():
    KT.clear()
    for j, (b, q, dl, near, p) in enumerate(FW):
        cq = any(X <= b < X + 24 for X in (C3,)) or CO <= b < IN or C2 <= b < I2; key_(1 if C3 <= b < OU else 0); P("spark", spark(100 + j, min(near, .6) if C3 + 20 <= b < OU else near, ns=ups("F#6 G#6 B6 C#7 D#7 F#7")), t(b, q), -4.5 * (1 - near) - (5 if cq and q == 0 else 0), p); P("boom", boom(near), t(b, q + dl), -2 - 7 * (1 - near) - (4 if cq and q == 0 else 0) - (2 if PR <= b < CO else 0), p * .4)
        if (C2 <= b < BR or b >= C3) and dl == 0: x = spark(300 + j, .5, 16, ups("F#6 G#6 B6 C#7 D#7 F#7"))[::-1][-int(.62 * SR):]; P("spark", fade(x, 200, 20), t(b, q) - .62, -8, p)      # 海の中から咲く花: 光が、あつまってから、ひらく
    for b in range(END - 1):
        k = RW[b]; key_(SH(b)); X = max(x for x in (0, VA, PR, CO, IN, V2, P2, C2, I2, BR, C3, OU) if x <= b); i = b - X; cho = lambda g, v="う", a=300, z=500: P("cho", choir(ups(VO5[k]), 16.6 * q16, v, a, z), t(b), g)
        if X == 0: drops(b, k, (3.5, 3, 1, 0)[b]); left(b, k, (-1, -1, -3, -3)[b]); pads(b, k, (0, 0, -1, -1)[b]); P("deep", deep(N_(ROOT[k]), 15 * q16), t(b, .5), (-1, -1, -5, -5)[b])
        elif X == VA:
            drops(b, k, -5 + .15 * i, thin=i < 8, z=17 if i % 2 else 13); left(b, k, -5 + .15 * i); pads(b, k, -1 + .1 * i); cho(-4 + .25 * i) if i >= 4 else None
            if i >= 4: P("deep", deep(N_(ROOT[k]), 14.5 * q16), t(b, .5), -3 + .2 * i)
        elif X == V2:      # 花火が終わったあと: 鍵盤は まばらに。線香花火の、小さな火花
            drops(b, k, -5.5 + .15 * i, thin=i < 12, z=(9, 17, 13, 17)[i % 4]); left(b, k, -4.5 + .1 * i) if i >= 2 else None; pads(b, k, -1 + .1 * i); cho(-3 + .15 * i) if i >= 8 else None
            if i >= 6: P("deep", deep(N_(ROOT[k]), 14.5 * q16), t(b, .5), -3 + .15 * i)
            if i >= 8: [(P("kick", SKK(U(ROOT[k])), t(b, q), -10), KT.append(t(b, q))) for q in ((0,), (0, 12))[i % 2]]; P("rim", RIM, t(b, 8), 0, .15); [P("hat", D.HH[(q // 2) % 3], t(b, q), -8 + (q % 8 == 6) * 2, (-1) ** (q // 4) * .4) for q in (2, 6, 10, 14)]
            if 6 <= i < 15: [P("spk", spark(500 + b * 4 + n, .95, int(R.integers(3, 7)), "D#7 F#7 G#7 B7")[:int(.7 * SR)], t(b, q) + R.uniform(0, .05), R.uniform(-5, 0), R.uniform(-.25, .45)) for n, q in enumerate((1, 6, 9, 13)) if R.random() < .85]
        elif X in (PR, P2):
            drops(b, k, -4 + .4 * i, z=17 if i < 7 else 1); left(b, k, -4 + .4 * i) if i < 7 else None; pads(b, k, .2 * i) if i < 7 else None; cho(-1 + .3 * i) if i < 7 else None
            if i < 6: [P("bass", D.low(D.ROOT[k], 1.7 * q16), t(b, q), -2 + .3 * i - (3 if N_(D.ROOT[k]) > 35 else 0)) for q in ((2, 6, 10, 14) if i < 4 else (1, 3, 6, 9, 11, 14))]; [P("kick", D.kik(D.ROOT[k]), t(b, q), -7 + i) for q in ((0, 8) if i < 2 else (0, 4, 8, 12))]; KT.extend(t(b, q) for q in ((0, 8) if i < 2 else (0, 4, 8, 12))); [P("hat", D.HH[j % 3], t(b, j), -6 + i * .6 + (0, -9, -3, -7)[j % 4], (-1) ** j * .4) for j in range(16) if j % 4] if i >= 2 else None
        elif X == BR:      # 約束: 鍵盤と声だけ
            drops(b, k, -3, z0=9, z=10) if i < 6 else drops(b, k, -5 + (i - 6), thin=True, z=17 if i < 7 else 9); left(b, k, -3.5 + .2 * i); pads(b, k, -.5 + .1 * i); cho(-2 + .4 * i); P("deep", deep(N_(ROOT[k]), (14.5 if i < 7 else 11) * q16), t(b, .5), -3 + .3 * i)
        elif X == OU:      # しずんでいく: また、海の底へ
            if i < 8: drops(b, k, -2 - .8 * min(i, 4) - .2 * i, thin=i >= 2, z=(17, 13, 17, 13, 17, 9, 13, 5)[i]); left(b, k, -3 - .3 * i) if i < 7 else None; pads(b, k, -1 - .3 * i); cho(-3 - .3 * i) if i < 7 else None; P("deep", deep(N_(ROOT[k]), 14.5 * q16), t(b, .5), -3.2 - .3 * i)
        else:
            sing = X in (CO, C2, C3); hk = sing and i % 8 < 4; g8 = 1.0 if X == C3 and i >= 16 else 0; Lst = k == 11 or b in (I2 - 1, BR - 1, V2 - 1, OU - 1); cho((0 if X != C3 or i < 16 else 1.5), "あ", 60, 300) if sing else None; pads(b, k, g8)
            if X in (CO, IN): drops(b, k, (-5 if hk else -4) if sing else 1.0); left(b, k, -3 if sing else -2); beat(b, k, i, last=Lst)      # 空の花火: 落ちるしずく・4つ打ち
            elif X == C2 and i == 0: drops(b, k, -5); left(b, k, -3); [P("kick", D.kik(U(ROOT[k])), t(b, q), -3) for q in (0, 8)]; KT.extend(t(b, q) for q in (0, 8))      # まだ、海の中
            elif X == C2 and i < 8: rises(b, k, 0); half_(b, k, i); sub_(b, k, 0, i); drops(b, k, -5, z0=5, px=.2) if i in (3, 7) else None      # 海の花: のぼる和音・半分の速さ
            elif X == C2: rises(b, k, -2.5, pn=-.25); drops(b, k, -5.5, px=.25); beat(b, k, i, last=Lst)
            elif X == I2:      # 空と海が、1小節ずつ、花で話す
                if i in (1, 3, 5): rises(b, i, (0, 3.4, 0, 3.0, 0, -.4)[i], SEA, -.4); half_(b, k, i, (0, .8, 0, .8, 0, -.8)[i]); sub_(b, k, (0, 1.5, 0, 1.0, 0, -3.0)[i], 1)
                elif i < 6: drops(b, k, 1.5, px=.4); left(b, k, -3); beat(b, k, i)
                else: rises(b, k, 0, pn=-.35); drops(b, k, .5, px=.35); beat(b, k, i, last=Lst)
            else:      # さいごのサビ: 落ちるしずくと、のぼる和音が、重なる
                sea = i in (12, 13)      # 「水の中から 見えるかな」だけ、海の中から見る
                rises(b, k, -2.0 - g8 + (.8 if sea else 0), pn=-.3); drops(b, k, (-5 if hk else -4) + g8 - (2 if sea else 0), px=.3)
                if sea: half_(b, k, i); sub_(b, k, 0, i)
                else: beat(b, k, i, last=Lst); [P("sn", D.SN, t(b, q), -5.5, (-1) ** (q // 4) * .2) for q in (2, 6, 10, 14)] if i >= 16 and not Lst and i % 4 != 3 else None
    key_(0)
    # 「空の床を たたく」: コン・コン → しん → 水面に出る
    kn = fade(mixn(eq(cut(smp("elec_wood"), .12, 80), hp(300)) * .6, S2(osc(620 + 300 * np.exp(-t_(.2) / .004)) * np.exp(-t_(.2) / .03)) * .5), .2, 60); [P("knock", kn, t(PR + 7, q), v, 0) for q, v in ((6, 0), (8, 0))]; P("dive", splash_(), t(P2 + 7, 2), 0, 0)
    for X in (CO, C2 + 1, C3): P("cr", D.CR, t(X, 4 if X == C2 + 1 else 0), 0, .3); P("cr", D.CR, t(X + (7 if X == C2 + 1 else 8)), -2, -.3)
    for X in (IN, I2, C3 + 16): P("cr", D.CR, t(X), 0, .3); P("cr", D.CR, t(X + 4), -3, -.3)
    P("cr", D.CR, t(V2), -2, 0); P("boom", boom(1), t(V2), 0, 0); P("spark", spark(99, 1, 34), t(V2), 1, 0); P("cr", D.CR, t(OU), 0, 0); P("boom", boom(1), t(OU), 2, 0); P("kam", kamuro(), t(OU), 0, 0); P("cr", D.CR, t(C3 + 14), 0, .3); P("cr", D.CR, t(C3 + 20), -1, -.3); P("cr", D.CR, t(BR), -3, 0)
    # 終わり: 動かなかった2つの音だけが、のこる
    b = END - 1; [P("rh", D.key(n, 2.2, v), t(b, 1) + j * .012, -4 - j * .5, (-.2, .2, 0, .15)[j]) for j, (n, v) in enumerate((("B3", .7), ("F#4", .7), ("B4", .6), ("F#5", .6)))]; P("deep", deep(N_("B1"), 2.6), t(b, 1), -5)
LV = {"rh": -16.5, "lh": -23.5, "pad": -24, "bass": -17.5, "kick": -17.5, "sn": -21.5, "hat": -33, "op": -33, "cr": -30, "spark": -27, "boom": -19, "cho": -26, "deep": -20.5, "knock": -20, "spk": -33, "dive": -19, "rise": -18.5, "sn2": -24, "rim": -29, "kam": -30}
VLV = -12.8; MADO = tuple(a + b for a, b in zip(LIKED, (2.6, 1.0, -.3, -1.4, -1.5, -1.4, -2.2, -.9, -1.0)))
def mixdown(V, out, log=print):
    kt = sorted(KT); D_ = lambda x, a=.5, r=.09: s.duck(x, kt, a, .01, r); rv = lambda x, a, sec, **k: x + hall(x, sec, **{"lo": 350, **k})[:s.n] * a
    wl = np.interp(np.arange(s.n) / SR + s.o, [0, t(1), t(2, 4), t(VA), t(VA + 8), t(PR), t(PR + 4), t(CO) - .06, t(CO), t(V2) - .1, t(V2) + 1.2, t(V2 + 8), t(P2), t(P2 + 4), t(P2 + 7) + .1, t(P2 + 7, 8), t(C2), t(C2 + 1, 3), t(C2 + 1, 5), t(BR) - .05, t(BR) + .4, t(BR + 6), t(C3) - .05, t(C3), t(C3 + 11, 8), t(C3 + 12), t(C3 + 13, 10), t(C3 + 14) - .03, t(OU), t(OU + 3), t(OU + 6), s.full], np.log([17500, 15000, 1500, 1300, 2000, 3200, 5200, 6800, 17500, 17500, 6000, 7000, 9000, 14000, 16000, 900, 900, 1500, 17500, 17500, 3000, 3200, 9000, 17500, 17500, 3000, 3200, 17500, 17500, 3000, 1300, 1200])); wet = lambda x: sweep(x, np.exp(wl), "lp", .72); un = s.ramp([(0, 1), (t(PR), 1), (t(CO) - .05, .4), (t(CO), 0), (s.full, 0)])      # 水の中: 高い音が、とどかない
    FX = {"rh": lambda x: wet(D_(rv(ott(x, .25), .2, 2.4), .15)), "lh": lambda x: wet(D_(rv(eq(x, lp(7000), pk(700, -3, .9)), .14, 1.8), .25)), "pad": lambda x: wet(D_(rv(eq(x, hp(150), pk(700, -3, .8), lp(9500)), .2, 2.4), .55, .16)), "bass": lambda x: D_(body(x, .9), .2), "deep": lambda x: body(x, 1.0), "sn": lambda x: rv(x, .09, 1.0), "hat": lambda x: wet(rv(x, .05, .6)), "op": lambda x: rv(x, .06, .8), "cr": lambda x: rv(x, .12, 1.8), "spark": lambda x: rv(x, .5, 3.0, lo=1200), "boom": lambda x: rv(x, .35, 3.2, lo=60, hi=3000), "cho": lambda x: wet(D_(rv(eq(x, hp(220), lp(9000)), .4, 3.0), .35, .14)), "knock": lambda x: rv(x, .3, 2.0), "spk": lambda x: rv(x, .3, 2.2, lo=1500), "dive": lambda x: rv(x, .35, 3.0, lo=80, hi=4000), "rise": lambda x: wet(D_(rv(eq(x, hp(180), pk(750, -2, .8)), .22, 2.2), .3, .12)), "sn2": lambda x: rv(x, .12, 1.8), "rim": lambda x: rv(x, .12, 1.2), "kam": lambda x: rv(x, .5, 3.4, lo=900)}
    G = F_.tracks(LV, FX, {}, lambda k: {"kick": "dr", "sn": "dr", "sn2": "dr", "bass": "lo", "deep": "lo", "boom": "lo"}.get(k, "mus")); mus = G["mus"]
    veq = lambda x, h=115: eq(st(x), hp(h), pk(2700, -2, .7), hs(5500, -1.5)); fx = lambda k, L_, p=0.0, h=230, d=4: 0 if np.abs(V[k]).max() < 1e-4 else pan(F_.lv("v_" + k, veq(vox(V[k], d, .4), h), L_), p)
    if V is None: vo = mus * 0; mx = clip(G["dr"], 1.0, .6) + G["lo"] + mus
    else:
        ld = F_.lv("v_lead", veq(vox(V["lead"], 3.5)), VLV); vo = ld + fx("dl", -23, -.9) + fx("dr", -23, .9) + fx("hs", -23, .15) + fx("hi", -27, -.2); vo = vo + hall(vo, 1.9, 22, 420, 7500)[:s.n] * .08 + F_.lv("v_far", eq(hall(st(V["lead"]), 3.6, 50, 450, 5000)[:s.n], hp(350)), -25) * s.ramp([(0, 2.5), (t(PR), 2), (t(CO) - .05, 0), (t(CO), -5), (t(V2) - .05, -5), (t(V2), 2), (t(P2), 0), (t(C2) - .05, 0), (t(C2), 1), (t(C2 + 1, 4), -5), (t(BR) - .05, -5), (t(BR), 2.5), (t(C3) - .05, 1), (t(C3), -5), (t(OU), -3), (t(OU + 1), 4), (s.full, 4)])
        e = np.clip((20 * np.log10(envf(vo, 5, 140) + 1e-6) + 34) / 14, 0, 1); mid = eq(mus, bp(750, 5200, 1)); mus = mus - mid * (1 - dB(-5.0 * e))[:, None].astype(F); mx = clip(G["dr"], 1.0, .6) + (G["lo"] + mus) * s.ramp([(0, 1), (t(VA) - .1, 1), (t(VA), 2.4), (t(PR) - .1, 2.0), (t(PR), .3), (t(CO) - .05, 0), (t(CO), -1.4), (t(IN) - .05, -1.4), (t(IN), 0), (t(V2) - .1, 0), (t(V2) + 1, 1.5), (t(P2) - .1, 1.5), (t(P2), .3), (t(C2) - .05, 0), (t(C2), -1.4), (t(I2) - .05, -1.4), (t(I2), 0), (t(BR) - .05, 0), (t(BR), 1.5), (t(C3) - .05, 1.0), (t(C3), -1.4), (t(C3 + 15, 12), -1.4), (t(C3 + 16), -2.2), (t(OU) - .05, -2.2), (t(OU), .8), (t(OU + 1), 3.6), (s.full, 3.6)]); F_.loud(vo, mx, ((4, 12), (12, 20), (20, 28), (28, 36), (36, 44), (52, 60), (60, 68), (68, 76), (76, 84), (84, 92), (100, 108), (108, 116), (116, 124), (124, 132), (134, 137)), log)
    y = (mx + vo) * s.ramp([(0, .3), (t(1), .3), (t(2, 8), -.8), (t(VA), -2.0), (t(VA + 8), -2.0), (t(PR), -1.6), (t(CO) - .3, -.6), (t(CO) - .05, .6), (t(V2) - .05, .6), (t(V2) + 1.5, -2.2), (t(V2 + 8), -2.0), (t(P2), -1.6), (t(P2 + 7), -.6), (t(C2), -1.0), (t(C2 + 1, 4), .6), (t(BR) - .05, .7), (t(BR) + .3, -2.0), (t(C3) - .3, -1.0), (t(C3) - .05, 1.2), (t(OU) - .05, 1.4), (t(OU + 1), -1.0), (t(OU + 5), 0), (s.full, 1.0)]); q = out.rsplit(".", 1)[0]; sf.write(q + "-mx.wav", mx, SR, subtype="FLOAT"); sf.write(q + "-vo.wav", vo, SR, subtype="FLOAT")
    return F_.finish(y, out, [pk(180, 1.0, .8), pk(320, -1, .9), hs(9000, 1.0)], 900, log, MADO, -7.5), vo
if __name__ == "__main__" and "mix" in sys.argv:
    import time; t0 = time.time(); V = voices() if "inst" not in sys.argv else None; V = V and {k: v * (0 if k in os.environ.get("VSKIP", "").split(",") else 1) for k, v in V.items()}; print("歌", round(time.time() - t0), "秒", flush=True); band(); print("音の種類", len(s.T), round(time.time() - t0), "秒", flush=True); y, vo = mixdown(V, sys.argv[sys.argv.index("mix") + 1]); print("長さ", round(len(y) / SR, 1), "秒", round(time.time() - t0), "秒")
if __name__ == "__main__" and "words" in sys.argv:
    B_ = [V1[i:j] for i, j in ((0, 13), (13, 26), (26, 39), (39, 52), (52, 67), (67, 81), (81, 95), (95, 106))] + [P1[i:j] for i, j in ((0, 13), (13, 26), (26, 34), (34, 43))] + [C1[i:j] for i, j in ((0, 11), (11, 23), (23, 36), (47, 59), (59, 70))]
    for i, N in enumerate(B_): a0 = N[0][0] - .5; x = eq(st(vox(st(T.sing([(a - a0, d, p, w, *f) for a, d, p, w, *f in N], N[-1][0] + N[-1][1] - a0 + .6, "clear", sCons=1.9, hCons=2.9)), 4)), pk(2700, -2, .7), hs(5500, -1.5)); print(i, "".join(e[3] for e in N), "→", words(x), flush=True)
if __name__ == "__main__" and "words2" in sys.argv:
    def cut_(N): C = [[N[0]]]; [C[-1].append(b) if b[0] - a[0] - a[1] < .3 else C.append([b]) for a, b in zip(N, N[1:])]; return C
    for N in [N for S_ in (W1, Q1, C1b, BRV, C1c) for N in cut_(S_)]: a0 = N[0][0] - .5; x = eq(st(vox(st(T.sing([(a - a0, d, p, w, *f) for a, d, p, w, *f in N], N[-1][0] + N[-1][1] - a0 + .6, "clear", sCons=1.9, hCons=2.9)), 4)), pk(2700, -2, .7), hs(5500, -1.5)); print("".join(e[3] for e in N), "→", words(x), flush=True)
