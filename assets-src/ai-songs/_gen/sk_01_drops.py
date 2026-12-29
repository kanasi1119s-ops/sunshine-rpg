#!/usr/bin/env python3
# 芯のためし 1（仮・約31秒・インスト）— 旭さんの15曲のくせから作った、両手の鍵盤。128・ロ長調
# 2026-12-29 12:36 人間「これだけ色々やってもオリジナリティは感じないな…夜明けの窓口とかかなり良かったけど…」→ 仕掛けではなく、伴奏そのものを、1音ずつ手で書く
# 旭さんの15曲（別のチャットで楽譜にした、本人の曲）の特徴から取ったもの（音の並びは写していない）:
#   ・11/30 5:10: シンセが、拍の頭をほとんど弾かない（8%）。9小節はシンセだけで、そのあと低音と太鼓が一度に入る  → ここでは、キックと鍵盤が、一度も同時に鳴らない
#   ・11/30 10:22・5:16: 高い所から落ちてくる16分（下りが76%）  → 1拍に3つずつ、しずくのように落ちる。いちばん上の音だけをつなぐと、旋律になる
#   ・#11 の浮いた和音と、2つの和音の行き来（E ↔ G#m）・12/3 16:03 の、半音の寄り道（ロ長調の途中で、ト・ニの和音へ行って、もどる）
#   ・曲をとおして動かない2つの音（ロ と 嬰ヘ）。下と上だけが動く
import sys, os; _H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(_H, "../../../tools/neo"), os.path.join(_H, "../../../tools/surge")]
from trial import *
import functools, hard_set as HS
s = Song(128, 16, tail=2.6); t = s.t; q16 = s.b / 4; R = np.random.default_rng(21); P = lambda *a, **k: s.put(*a, **k)
@functools.lru_cache(None)
def tone(fn, m, sec=1.6): x = getattr(HS, fn)(m, sec).astype(F); return norm(x)
def rel(x, d, r): """d 秒おさえて、離したあと r 秒で消える""" ; n, m = int(d * SR), int(r * SR); y = x[:n + m].copy(); k = len(y) - n; y[n:] *= np.cos(np.linspace(0, np.pi / 2, k))[:, None] ** 1.5 if k > 0 else 1; return y
def key(n, d, v):      # 鍵盤の1音: やわらかいパルス波＋録音のピアノ（当たり）
    m = N_(n); a = rel(tone("pulse_glide", m), d, .3) * v; p = keys("knight", m, min(1, .35 + .6 * v), d + .25) * (.42 if m < 84 else .3); return mixn(a, eq(p, hp(300), pk(2600, 3, .8), hs(7000, 3)))
def pad_(ns, d, v=1.0): return sum(pad(pan(rel(tone("saw_keys", N_(n), 3.0), d, .35), (-.7, .5, -.3, .7, 0)[i % 5]), int((d + .36) * SR)) for i, n in enumerate(ns.split())) * .3 * v
def low(n, d, to=None):
    x = tone("tail_bass", N_(n), 1.2); return fade(x[:int(d * SR)], 1.5, 18)
def kik(m): return fade(norm(HS.sharp_kick(N_(m), .34).astype(F)), .1, 40)
def snare(): u = t_(.2); return fade(tin(clip(punch(mixn(S2(osc(196 + 80 * np.exp(-u / .008)) * np.exp(-u / .045)) * .5, eq(cut(smp("elec_hi_snare"), .13, 80), hp(300)) * .5, eq(cut(smp("sn_zome"), .14, 90), hp(260), pk(4600, 3, .8)) * .7), 5, 0), 4, .7), .1, 1.6, .09)[:int(.22 * SR)], .2, 80)
SN = snare(); HH = [fade(eq(cut(smp(n), .05, 36), hp(6200, 3)), .3, 18) for n in ("hat_gem", "hat_star", "hat_tap")]; OP = fade(eq(cut(smp("hat_zild"), .22, 150), hp(6000, 3)), .3, 110); CR = fade(eq(cut(smp("drum_splash_soft"), 1.8, 1200), hp(900)), .3, 900)
# ---- 右手: キックの場所（拍の頭）を空ける。| が拍の区切り（1拍に3つまで）。. は休み（前の音を のばす）。+ は同時。小節ごとに、手で書く
#   決まったリズム: 「落ちる3つ ・ オクターブ跳ぶ2つ ・ のばす1つ ・ はずむ2つ」。次の小節が、その返事
RH = [
 "A#5+D#5 F#5 B4 | . B4 B5 | D#6+F#5 . . | A#5 . F#6+A#5",                                # 0  E△7(#11)
 "C#6+F#5 . A#5 | B5 F#5 D#5 | . A#5 F#5 | D#5 F#5 A#5",                                   # 1  G#m9
 "A#5+D#5 F#5 B4 | . B4 B5 | G#6+D#6 . . | F#6+B5 . D#6",                                 # 2  E△7(#11)
 "E6+B5 . B5 | C#6 B5 F#5 | . F#5 C#5 | A#5+E5 . .",                                      # 3  F#sus4 → F#
 "A#5+D#5+A#6 F#5 B4 | . B4 B5+F#5 | D#6+F#5 . . | A#5+F#5 . F#6+A#5",                    # 4  E△7(#11)
 "C#6+F#5 . A#5+D#5 | B5 F#5 D#5 | . A#5+D#5 F#5 | D#5+B4 F#5 A#5",                       # 5  G#m9
 "D#6+G#5 B5 F#5 | . F#5 F#6+B5 | G#6+D#6 . . | F#6+B5 . D#6+G#5",                        # 6  E△9
 "E6+B5 . B5+F#5 | C#6 B5 F#5 | . F#5+C#5 C#6 | A#5+E5 C#6 F#6",                          # 7  F#sus4 → F#
 "F#6+B5 D6 B5 | . B4 B5+D5 | D6+F#5 . . | C#6+G5 . B5+D5",                               # 8  G△7(#11)（寄り道）
 "E6+A5 . D6+F#5 | A5 F#5 E5 | . D6+F#5 A5 | F#5+D5 A5 E6",                               # 9  Dadd9
 "D#6+B5+G#5 B5 F#5 | . F#5 F#6+B5 | G#6+D#6+B5 . . | B6+G#6 . F#6+D#6",                  # 10 E△9（もどって、明るくなる）
 "E6+C#6+F#5 . C#6 | A#5+E5 C#5 F#5 | A#5+E5+A#4 . . | . . .",                            # 11 F#（4拍めは、しん）
 "D#6+B5+F#5 A#5 F#5 | B5+D#5 B4 B5+D#5 | C#6+F#5+A#5 . . | A#5+F#5 C#6 D#6+F#5",         # 12 G#m9
 "D6+B5+F#5 B5 F#5 | C#6+G5 C#5 C#6+G5 | D6+F#5+B5 . . | F#6+D6 . B5+F#5",                # 13 G△7(#11)
 "E6+A5+F#5 D6 A5 | F#6+D6 F#5 F#6+D6 | A6+E6+A5 . . | F#6+D6 E6 D6+F#5",                 # 14 D/F#
 "D#6+A#5+G#5 F#5 B4 | . B4 B5+F#5 | A#5+D#5+F#5 . . | . . .",                            # 15 E△7(#11)
]
# ---- 左手: 動かない2つの音（B3 と F#4）と、そのすき間の音（16分の番号:音）
LH = [
 "2:B3+F#4 5:E3 7:B3 10:F#4 11:B3 14:B3+F#4", "2:B3+F#4 5:G#3 6:D#4 9:B3 11:F#4 14:B3+F#4", "2:B3+F#4 5:E3 7:G#3 10:B3+F#4 13:E4 15:B3", "2:B3+F#4 5:F#3 7:C#4 10:B3+F#4 13:E4 15:F#4",
 "2:B3+F#4 3:E3 6:B3 7:F#4 10:B3+F#4 11:G#3 14:B3+F#4 15:D#4", "2:B3+F#4 3:G#3 5:D#4 7:B3 10:B3+F#4 11:G#3 13:A#3 15:B3", "2:B3+F#4 3:E3 6:G#3 7:B3 10:B3+F#4 11:D#4 14:B3+F#4 15:G#3", "2:B3+F#4 3:F#3 6:C#4 7:E4 10:B3+F#4 11:C#4 13:A#3+E4 15:C#4",
 "2:B3+F#4 3:G3 6:D4 7:B3 10:B3+F#4 11:G3 14:B3+F#4 15:C#4", "2:B3+F#4 3:D3 6:A3 7:E4 10:B3+F#4 11:A3 14:B3+F#4 15:D4", "2:B3+F#4 3:E3 5:G#3 7:B3 9:D#4 10:B3+F#4 11:G#3 13:B3 14:F#4 15:G#4", "2:B3+F#4 3:F#3 6:C#4 7:E4 9:C#4 10:A#3+E4 11:F#3",
 "2:B3+F#4 3:G#3 6:D#4 7:B3 10:B3+F#4 11:G#3 14:B3+F#4 15:A#3", "2:B3+F#4 3:G3 6:D4 7:B3 10:B3+F#4 11:D4 14:B3+F#4 15:G3", "2:B3+F#4 3:F#3 6:A3 7:D4 10:B3+F#4 11:E4 13:A3 15:F#4", "2:B3+F#4 3:E3 6:G#3 7:B3 10:B3+F#4 14:B3+F#4"]
PAD = {4: "E3 G#3 D#4 A#4", 5: "G#3 D#4 F#4 A#4", 6: "E3 G#3 D#4 F#4", 7: "F#3 C#4 E4 F#4", 8: "G3 D4 F#4 C#5", 9: "D3 A3 E4 F#4", 10: "E3 G#3 D#4 G#4", 11: "F#3 C#4 E4 A#4", 12: "G#3 D#4 F#4 A#4", 13: "G3 D4 F#4 C#5", 14: "F#3 A3 E4 A4", 15: "E3 G#3 D#4 A#4"}
# ---- 低音: キックのすき間だけ（16分の番号:音:長さ）
BS = {4: "2:E1:1.8 6:E1:1.7 9:B1:.9 10:E2:1.7 13:D#2:.9 14:B1:1.8", 5: "1:G#1:2.7 6:G#1:1.7 10:G#1:1.7 13:D#2:.9 14:F#1:1.8", 6: "2:E1:1.8 5:E1:.9 6:E1:1.7 10:B1:1.7 13:E1:.9 14:F#1:.9 15:G#1:.9", 7: "1:F#1:2.7 6:F#1:1.7 9:C#2:.9 10:F#1:1.7 14:F#1:.9 15:F#1:.9",
      8: "2:G1:1.8 6:G1:1.7 9:D2:.9 10:G1:1.7 13:F#1:.9 14:E1:1.8", 9: "1:D1:2.7 6:D1:1.7 10:A1:1.7 13:D2:.9 14:D1:1.8", 10: "2:E1:1.8 5:E1:.9 6:E1:1.7 9:G#1:.9 10:B1:1.7 13:D#2:.9 14:E2:1.8", 11: "1:F#1:2.7 6:F#1:1.7 9:F#1:.9 10:C#2:.9 11:F#1:.9",
      12: "0:G#1:2.6 3:G#1:2.6 6:G#1:2.6 9:D#2:2.6 12:G#1:1.7 14:F#1:1.8", 13: "0:G1:2.6 3:G1:2.6 6:G1:2.6 9:D2:2.6 12:G1:1.7 14:F#1:1.8", 14: "0:F#1:2.6 3:F#1:2.6 6:A1:2.6 9:D2:2.6 12:C#2:1.7 14:A1:1.8", 15: "1:E1:2.7 6:E1:1.7 9:B1:.9 10:E2:1.7"}
ROOT = {4: "E2", 5: "G#1", 6: "E2", 7: "F#1", 8: "G1", 9: "D2", 10: "E2", 11: "F#1", 12: "G#1", 13: "G1", 14: "F#1", 15: "E2"}
KT = []
def play():
    for b, bar in enumerate(RH):
        up = (0, .5, 1, 1.5, 0, .3, .6, 0, 0, .4, 1.2, .5, .6, .8, 1.2, .4)[b]
        ON = [bt * 4 + 1 + i for bt, beat in enumerate(bar.split("|")) for i, c in enumerate(beat.split()) if c != "."]
        for bt, beat in enumerate(bar.split("|")):
            ks = beat.split()
            for i, c in enumerate(ks):
                if c == ".": continue
                q = bt * 4 + 1 + i; d = min(next((x for x in ON if x > q), 17.5) - q, 4.4) * q16
                tp = [max(N_(n) for n in c_.split("+")) for c_ in ks if c_ != "."]; hi, lo_ = max(tp), min(tp); v = (.66 + .34 * ((max(N_(n) for n in c.split("+")) - lo_) / (hi - lo_) if hi > lo_ else 1)) * (1.0, .94, .9)[i] * (1.0, .92, .96, .95)[bt]
                for j, n in enumerate(c.split("+")): P("rh", key(n, d, v * (1 if j == 0 else .7)), t(b, q) + R.normal(0, .0025) + j * .003, 20 * np.log10(v) * .55 + up + R.normal(0, .35), (.12, -.05, -.2)[i] + (.25 if N_(n) > 85 else 0))
        for e in LH[b].split():
            q, ns = e.split(":"); q = float(q); two = "+" in ns
            for j, n in enumerate(ns.split("+")): P("lh", key(n, (1.5 if two else 1.1) * q16, .66 if two else .5), t(b, q) + R.normal(0, .003) + j * .004, (-5 if two else -7) + up * .6 + R.normal(0, .4), -.3 + .2 * j)
    for b, ns in PAD.items(): P("pad", pad_(ns, 6.6 * q16), t(b, 1), 0); P("pad", pad_(ns, (5.6 if b != 11 else 2.6) * q16), t(b, 9), -1)
    for b in range(4, 16):
        for q in ((0, 4, 8, 12) if b not in (11, 15) else ((0, 4, 8, 12) if b == 11 else (0, 4, 8))): P("kick", kik(ROOT[b]), t(b, q), 0 if q in (0, 8) else -.6); KT.append(t(b, q))
        for e in BS[b].split(): q, n, d = e.split(":"); P("bass", low(n, float(d) * q16), t(b, float(q)), 0 if float(q) in (1, 2, 6, 10) else -1.5)
        for q in (4, 12) if b != 11 else (4,): P("sn", SN, t(b, q), 0)
        for q in {5: (15,), 7: (10, 13, 14, 15), 9: (7,), 10: (13, 15), 13: (15,), 14: (7, 13, 14, 15)}.get(b, ()): P("sn", SN, t(b, q), -13 + (q > 12) * 4)
        for i in range(16 if b not in (11, 15) else 12):
            if i % 4: P("hat", HH[i % 3], t(b, i), (0, -9, -3, -7)[i % 4] + R.normal(0, .8), (-1) ** i * .4)
        [P("op", OP, t(b, q), 0, .25) for q in ((2, 10) if b % 2 == 0 else (6, 14)) if b not in (11, 15)]
    P("cr", CR, t(4), 0, .3); P("cr", CR, t(8), -3, -.3); P("cr", CR, t(12), 0, .3)
    # 終わり: 動かなかった2つの音だけが、のこる
    P("kick", kik("B1"), t(16), 0); KT.append(t(16)); [P("rh", key(n, 1.5, v), t(16, 1) + j * .012, -2 - j * .5, (-.2, .2, 0, .15)[j]) for j, (n, v) in enumerate((("B3", .7), ("F#4", .7), ("B4", .6), ("F#5", .6)))]; P("bass", low("B1", .9), t(16, 1), -1); P("cr", CR, t(16), -3, 0)
if __name__ == "__main__" and "mix" in sys.argv:
    play(); X = tracks(s); D_ = lambda x, a=.5, r=.09: s.duck(x, KT, a, .01, r); rm = lambda x, a, sec=1.6: rv(x, a, sec, lo=350)
    M = {"rh": lv(D_(rm(ott(X["rh"], .25), .14, 2.0), .15), -13.5), "lh": lv(D_(rm(eq(X["lh"], lp(7000), pk(700, -3, .9)), .1), .25), -20.5), "pad": lv(D_(rm(eq(X["pad"], hp(180), pk(700, -4, .8), lp(9000)), .1), .6, .16), -23), "bass": lv(body(X["bass"], .9), -17), "kick": lv(X["kick"], -17.5), "sn": lv(rm(X["sn"], .08, .9), -21), "hat": lv(rm(X["hat"], .05, .6), -33), "op": lv(rm(X["op"], .06, .8), -33), "cr": lv(rm(X["cr"], .1), -30)}
    mx = clip(M["kick"] + M["sn"], 1.0, .6) + M["bass"] + M["rh"] + M["lh"] + M["pad"] + M["hat"] + M["op"] + M["cr"]
    out(sys.argv[sys.argv.index("mix") + 1], mx, mx * 0, [pk(300, -1, .8), hs(9000, 1.0)], z=900)
