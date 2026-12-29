#!/usr/bin/env python3
# 「Night Flight」（仮）— 重音テト（キュート）。155・ロ短調 → サビは短3度上のニ短調（旭さんの元の曲の調）。いまは1番まで
# 物語: 手をつないでいる間だけ、空を飛べる二人。冷たい手を取ったら、かかとが、ふわりと浮いた。夜の街の上を、朝まで飛ぶ
#   （2番から先の案）強い風で、手がはなれかけて、二人は しずみはじめる → もう一度つかむ → 朝、屋上に降りる。足がついても、手は、つないだまま
# 芯: 旭さんの 11/30 10:20 の曲（155・ニ短調・ボカロの歌）の、特徴と流れ（音の並びは手元に無いので、写していない）
#   ・歌と太鼓だけで始まる → 8小節あとに鍵盤 → また8小節あとに低音（元の曲の流れ） ・旋律は、5度の音（イ）のまわりから動かない。同じ音の連打
#   ・鍵盤の「4度下がる → 6度上がる → 3度下がる」の形。ここでは左右に跳ばして、羽ばたきにする ・和音は 変ロadd9 → ニm7 → ハsus4 → ヘ
# この曲だけの所:
#   ・はじめは、二人の心臓の音。左と右で、ばらばらに打っている。手をつないだ瞬間に、そろって、そのまま4つ打ちのキックになる
#   ・高く上がるほど、調が上がる（ロ短調 → ニ短調）。さいごに降りる時は、調も、もとに降りてくる
import sys, os, functools; _H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_H, os.path.join(_H, "../../../tools/neo"), os.path.join(_H, "../../../tools/surge")]
from full import *
from trial import t_, osc, nz, saw, S2, LP
import hard_set as HS
V1, V2, PR, CO, HK, END = 2, 10, 18, 26, 42, 50
s = Song(155, END, tail=2.0); F_ = Full(s, "/tmp/s2n"); T = Teto(); t = s.t; q16 = s.b / 4; R = np.random.default_rng(9); P = lambda *a, **k: s.put(*a, **k)
# ==================== 歌 ====================
TR = int(os.environ.get("TR", "-3")); N_ = lambda n: float(n2m(n)) + TR if isinstance(n, str) else float(n)      # ぜんたいを、短3度 下げる（サビの歌を、旭さんの元の曲と同じ ニ短調に。変イの高い声が、とがったため）
L = lambda b, w, p_, k, fl={}, e=2.8: [(a, d, p + TR, x, f) for a, d, p, x, f in LP(s, b, w, p_, k, fl, e, gap=6)]
VA1 = L(V1, "つ め た い き み の て お と れ ば", "A4 A4 A4 G4 A4 A4 Bb4 A4 G4 F4 G4 A4", [0, 2, 4, 6, 10, 12, 14, 18, 20, 24, 26, 28]) + L(V1 + 2, "か か と が ふ わ り う い て い く", "A4 A4 A4 G4 A4 C5 Bb4 A4 A4 G4 F4 D4", [0, 2, 4, 6, 10, 12, 14, 18, 20, 22, 24, 26], {}, 5) \
    + L(V1 + 4, "が い と お が ち い さ く な る", "D5 D5 C5 Bb4 A4 G4 A4 Bb4 A4 G4 A4", [0, 2, 4, 6, 8, 12, 14, 16, 18, 22, 24], {}, 6) + L(V1 + 6, "だ れ も ま だ き づ い て い な い", "A4 A4 C5 D5 C5 A4 A4 G4 F4 G4 F4 D4", [0, 2, 4, 8, 10, 14, 16, 18, 20, 22, 24, 26], {}, 5)
VA2 = L(V2, "で ん せ ん お ひ ら り と よ け て", "A4 A4 D5 C5 A4 A4 C5 D5 C5 A4 G4 A4", [0, 2, 4, 6, 8, 12, 14, 16, 18, 22, 24, 26], {}, 5) + L(V2 + 2, "ね む る ま ち お み お ろ し て", "D5 D5 C5 D5 C5 A4 G4 A4 Bb4 A4 G4", [0, 2, 4, 8, 10, 12, 16, 18, 20, 22, 24], {}, 6) \
    + L(V2 + 4, "し ん ご お の あ お お つ な い で", "A4 A4 D5 E5 D5 F5 E5 D5 C5 D5 C5 A4", [0, 2, 4, 6, 8, 12, 14, 16, 20, 22, 24, 26], {}, 5) + L(V2 + 6, "ふ た り だ け の み ち に し た", "G4 G4 A4 C5 A4 G4 D5 C5 A4 G4 A4", [0, 2, 4, 6, 8, 10, 14, 16, 18, 22, 24], {}, 6)
PR1 = L(PR, "も お す こ し た か く", "D5 D5 D5 E5 F5 E5 D5 E5", [0, 2, 6, 8, 10, 14, 16, 18], {7: "v"}, 9) + L(PR + 2, "も お す こ し と お く", "E5 E5 E5 F5 G5 F5 E5 F5", [0, 2, 6, 8, 10, 14, 16, 18], {7: "v"}, 9) \
    + L(PR + 4, "き み の か み に つ き が ひ か る", "F5 F5 E5 D5 F5 E5 C5 E5 F5 F5 G5 G5", [0, 2, 4, 8, 10, 12, 16, 18, 20, 24, 26, 28]) + L(PR + 6, "て の ひ ら が あ た た か い", "F5 F5 Eb5 C5 Eb5 C5 Eb5 F5 Eb5 G5", [0, 2, 4, 6, 8, 12, 14, 16, 20, 24], {9: "/v"}, 7)
HNS = [-1, 3, 6, 8, 10, 12]
def hana(b, a, z): return L(b, "は な さ な い で", a, HNS, {0: "!"}, 3.4) + L(b + 1, "は な さ な い で", z, HNS, {0: "!", 5: "v"}, 3.6)
CH1 = hana(CO, "C5 C5 C5 Eb5 C5 Bb4", "C5 C5 C5 F5 Eb5 C5") + L(CO + 2, "ゆ び と ゆ び で そ ら お と ぶ", "Ab4 Bb4 C5 Eb5 F5 Eb5 C5 Bb4 C5 Eb5 C5", [0, 2, 4, 8, 10, 12, 16, 18, 20, 24, 26], {10: "v"}, 5) \
    + L(CO + 4, "き み と い れ ば こ わ く な い", "F5 F5 Eb5 C5 Eb5 F5 Eb5 F5 G5 Eb5 F5", [0, 2, 4, 8, 10, 12, 16, 18, 20, 22, 24], {6: "/", 10: "v"}, 6) + L(CO + 6, "よ る の う え お か け て ゆ こ お", "F5 F5 Eb5 F5 G5 Ab5 G5 F5 Eb5 C5 Eb5 F5", [0, 2, 4, 8, 10, 12, 16, 18, 20, 24, 26, 28], {5: "/", 11: "v"}, 3.6) \
    + hana(CO + 8, "C5 C5 C5 Eb5 C5 Bb4", "C5 C5 C5 F5 Eb5 C5") + L(CO + 10, "つ き も ち い さ く み え て く る", "Ab4 Bb4 C5 Eb5 F5 Eb5 C5 Eb5 F5 F5 G5 F5", [0, 2, 4, 8, 10, 12, 14, 18, 20, 22, 24, 26], {11: "v"}, 5) \
    + L(CO + 12, "あ さ が く る ま で お り な い で", "F5 F5 Eb5 C5 Eb5 F5 Ab5 G5 F5 Eb5 G5 F5", [0, 2, 4, 6, 8, 10, 14, 16, 18, 22, 24, 26], {6: "/!", 11: "v"}, 5) + L(CO + 14, "ふ た り の ま ま で い た い か ら", "C5 Eb5 F5 Eb5 F5 G5 Ab5 G5 F5 Eb5 C5 F5", [0, 2, 4, 6, 8, 10, 12, 16, 18, 20, 22, 24], {6: "/", 11: "v"}, 14)
# ==================== 和音 ====================
CH = {"Bb": ("A#1", "F3 A#3 C4 D4 A4"), "Dm": ("D2", "F3 A3 C4 E4 A4"), "Csus": ("C2", "G3 C4 D4 F4 A#4"), "C": ("C2", "G3 C4 D4 E4 A#4"), "F": ("F1", "F3 A3 C4 G4 A4"), "Gm": ("G1", "F3 A#3 D4 A4 A#4"), "Am": ("A1", "G3 C4 E4 G4 B4"), "Db": ("C#2", "F3 G#3 C4 D#4 G#4"), "Ebs": ("D#2", "G#3 A#3 C#4 D#4 G#4"),
      "Fm": ("F1", "G#3 C4 D#4 G4 C5"), "Ab": ("G#1", "G#3 C4 D#4 A#4 C5"), "Cm": ("C2", "G3 A#3 D#4 G4 C5"), "Gb": ("F#1", "F3 A#3 C4 G#4 C#5"), "Eb": ("D#2", "G3 A#3 D#4 F4 A#4")}
CP = {c: {round(N_(n)) % 12 for n in v[1].split()} | {round(N_(v[0])) % 12} for c, v in CH.items()}
SEQ = {**dict(zip(range(V2, PR), "Bb Dm Csus F Bb Dm Csus F".split())), **dict(zip(range(PR, CO), "Gm Gm Am Am Bb C Db Ebs".split())), **dict(zip(range(CO, HK), "Db Fm Ebs Ab Db Fm Ebs Cm Db Fm Ebs Ab Db Eb Fm Fm".split())), **dict(zip(range(HK, END), "Db Fm Ebs Ab Db Fm Gb Gb".split()))}
def chord_at(sec): return SEQ.get(int((sec - s.head) / (16 * q16) + .02), "Dm")
def harm(N, lo=-9, hi=-3): return [(a, d, next((p + k for k in sorted(range(lo, hi + 1), key=lambda k: abs(abs(k) - 4)) if round(p + k) % 12 in CP[chord_at(a)]), p - 5 if hi < 0 else p + 5), w, "") for a, d, p, w, f in N]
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
    V = {}; g = F_.sing(T, sCons=1.9, hCons=2.9); V["lead"] = g(VA1 + VA2 + PR1 + CH1, 2, "cute"); V["dl"], V["dr"] = g(CH1 + PR1[-8:], 3, "cute", glide=.06), g(CH1 + PR1[-8:], 4, "cute", glide=.035); V["hs"] = g(harm(CH1), 5, "cute"); V["hp"] = g(harm(PR1 + VA2[23:], -9, -3) + [(a, d, p - 5 if round(p - TR) % 12 in (9, 2, 7) else p - 4, w, "") for a, d, p, w, f in VA1[24:]], 6, "cute"); V["far"] = V["lead"] * 1.0; V["low"] = g([(a, d, p - 12, w, f) for a, d, p, w, f in CH1[:12] + CH1[46:58]], 8, "cool"); return V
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
    for i in range(8):
        b = PR + i; c = SEQ[b]; bass(b, c, PB[i], amp=.45 + .08 * i); wings(b, c, -2 if i < 6 else 0, 0, 16 if i < 7 else 4); P("sw", supers(CH[c][1], 16 * q16, 2500 + 900 * i, 900 + 350 * i, 60, 60), t(b), -4 + .5 * i) if i < 7 else P("sw", supers(CH[c][1], 7.4 * q16, 9000, 4000, 5, 40), t(b), 0)
        if i < 6: ep(b, c, (2, 6, 10, 14), g=-1); dr(b, sn="....X.......X..o" if i < 5 else "....X...X.X.XxXx", h="..x.o.x.o.x.o.xo", sh="xxoxxoxoxxoxxoxo", op="..x...x...x...x.")
        elif i == 6: dr(b, k="X.......X.....x.", sn="........X.......", h="x.o.x.o.x.o.x.oo")
        else: dr(b, k="X...............", sn="X.......")
    P("ht", heart(1.2), t(PR + 7, 10), 3, 0); P("ht", heart(.8), t(PR + 7, 11.6), 2, 0); P("wd", wind(2.0, 400, 3200, -.9, .9, 7), t(CO) - 1.15, 1)
    # 26〜41: サビ。調が、短3度 上がる
    CB = ("o.oo.oo.o.oo.oO.", "o.oo.oo.O.oo.5O.", "o.oo.oo.o.oo.oO.", "o.oo.oo.O.o.7.5.")
    for i in range(16):
        b = CO + i; c = SEQ[b]; hook = i % 8 in (0, 1); bass(b, c, CB[i % 4] if i < 14 else ("o.oo.oo.o.oo.oo.", "o..o..o..o..o.o.")[i - 14], amp=1.0)
        P("sw", supers(CH[c][1], 16 * q16, 9500, 3600), t(b), 0) if not hook else [P("sw", supers(CH[c][1], d * q16, 9500, 4200, 4, 40), t(b, q), 0) for q, d in ((0, 2.6), (3, 2.6), (6, 1.7), (8, 1.7), (10, 1.7), (12, 3.4))]
        wings(b, c, -3 if not hook else -5, 12 if i >= 8 else 0); ep(b, c, (2, 6, 10, 14), g=-6) if not hook else None
        dr(b, k=("X...X...X...X...", "X...X...X...X.x.", "X...X...X...X...", "X..xX...X..xX...")[i % 4], sn=("....X.......X...", "....X.......X..o")[i % 2] if i % 8 != 7 else "....X..x..X.XxXx", h="..x.o.x.o.x.o.xo", op="..X...X...X...X.", sh="xxoxxoxoxxoxxoxo", rd="" if i < 8 else "X...X...X...X...")
    P("cr", CR, t(CO), 0, .3); P("cr", CR, t(CO + 8), 0, -.3); P("wd", wind(2.0, 400, 3000, .9, -.9, 8), t(CO + 8) - 1.1, 0)
    # 42〜49: 歌の合間。オクターブで跳ぶシンセ
    HP = ("F5 . F5 F4 . F5+C6 . F4 | D#5 . D#6 D#5 C5 . D#5 F5", "G5 . G5 G4 . G5+C6 . G4 | F5 . F6 F5 D#5 . C5 D#5", "G#5 . G#5 G#4 . G#5+D#6 . G5 | F5 . D#5 D#6 . F5 . G5", "C6 . C6 C5 . G#5+C6 . C5 | A#5 . G#5 G5 . D#5 F5 G5", "F5 . F5 F4 . F5+G#5 . F4 | C6 . C5 C6 G#5 . F5 G#5", "G5 . G5 G4 . G5+C6 . G4 | D#6 . C6 A#5 . G#5 . G5", "A#5 . A#5 A#4 . F5+C#6 . A#4 | C6 . C6 C5 . G#5 . F5", "A#5 . F5 . C#6 . A#5 . | F5+C6 . . . . . . .")
    for i in range(8):
        b = HK + i; c = SEQ[b]; bass(b, c, CB[i % 4] if i < 6 else ("o..o..o.o..o..o.", "o.......o.......")[i - 6]); P("sw", supers(CH[c][1], 16 * q16, 9500, 3000), t(b), -1); K = HP[i].replace("|", " ").split()
        for j, x in enumerate(K):
            if x == ".": continue
            d = next((k for k in range(j + 1, 16) if K[k] != "."), 16) - j; [P("hp", hop(N_(n), min(d, 3) * q16 * .9, (1.0, .74, .86, .78)[j % 4] if e == 0 else .6), t(b, j) + R.normal(0, .002), R.normal(0, .4), (.18, -.18)[j % 2]) for e, n in enumerate(x.split("+"))]
        dr(b, k="X...X...X...X..." if i < 7 else "X...............", sn="....X.......X..o" if i < 6 else "....X...X...X.X." if i == 6 else "", h="..x.o.x.o.x.o.xo" if i < 7 else "", op="..X...X...X...X." if i < 7 else "", sh="xxoxxoxoxxoxxoxo" if i < 7 else "", rd="X...X...X...X..." if i < 6 else "")
    P("cr", CR, t(HK), 0, .3); P("cr", CR, t(HK + 7), -3, 0); [P("ht", heart(), t(HK + 7, q), v, 0) for q, v in ((8, 0), (9.6, -3), (16, -2), (17.6, -5))]; P("wd", wind(3.0, 300, 1600, -.7, .7, 9), t(HK + 7), -3)
LV = {"ht": -23, "wd": -33, "kick": -16.5, "rim": -25, "sn": -20.5, "hat": -32, "op": -30.5, "sh": -33, "rd": -34, "cr": -30, "wg": -21, "ep": -23, "ba": -17.5, "sw": -21.5, "hp": -16.5, "air": -29}
VLV = -12.8; MADO = tuple(a + b for a, b in zip(LIKED, (2.6, 1.0, -.3, -1.4, -1.5, -1.4, -2.2, -.9, -1.0)))
def mixdown(V, out, log=print):
    kt = sorted(KT); D_ = lambda x, a=.5, r=.09: s.duck(x, kt, a, .01, r); rv = lambda x, a, sec, **k: x + hall(x, sec, **{"lo": 350, **k})[:s.n] * a
    FX = {"air": lambda x: rv(eq(x, hp(200), lp(7000)), .6, 3.4), "ht": lambda x: rv(x, .12, 1.8, lo=120), "wd": lambda x: rv(x, .2, 2.0), "rim": lambda x: rv(x, .2, 1.8), "sn": lambda x: rv(x, .1, 1.1), "hat": lambda x: rv(x, .05, .6), "op": lambda x: rv(x, .06, .8), "sh": lambda x: rv(x, .05, .6), "rd": lambda x: rv(x, .1, 1.2), "cr": lambda x: rv(x, .12, 1.8), "wg": lambda x: D_(rv(eq(x, hp(220)), .26, 2.4), .3), "ep": lambda x: D_(rv(eq(x, hp(200)), .16, 1.8), .35), "ba": lambda x: D_(body(x, .9), .7, .1), "sw": lambda x: D_(rv(ms(eq(x, pk(700, -3, .8), pk(2600, -2, .8)), float(os.environ.get("SWM", "-4")), 1), .14, 2.0), .7, .13), "hp": lambda x: D_(rv(eq(ott(x, .3), hs(3500, 3)), .15, 1.9), .2)}
    G = F_.tracks(LV, FX, {}, lambda k: {"kick": "dr", "sn": "dr", "rim": "dr", "ba": "lo", "ht": "lo"}.get(k, "mus"))
    veq = lambda x, h=115: eq(st(x), hp(h), pk(2700, -2, .7), hs(5500, -1.5)); fx = lambda k, L_, p=0.0, h=230, d=4: pan(F_.lv("v_" + k, veq(vox(V[k], d, .4), h), L_), p)
    if V is None: vo = G["mus"] * 0; mx = clip(G["dr"], 1.0, .6) + G["lo"] + G["mus"]
    else:
        ld = F_.lv("v_lead", veq(vox(V["lead"], 4)), VLV); vo = ld + fx("dl", -22, -.9) + fx("dr", -22, .9) + fx("hs", -21, .15) + fx("hp", -23, -.2) + fx("low", -25, 0, 130); vo = vo + hall(vo, 1.8, 22, 420, 7500)[:s.n] * .08 + F_.lv("v_far", eq(hall(st(V["far"]), 3.4, 40, 500, 6000)[:s.n], hp(400)), -25) * s.ramp([(0, 2.5), (t(V2) - .1, 2.5), (t(V2), 0), (t(PR), -1), (t(CO) - .05, -1), (t(CO), -6), (s.full, -6)])
        e = np.clip((20 * np.log10(envf(vo, 5, 140) + 1e-6) + 34) / 14, 0, 1); mus = G["mus"]; mid = eq(mus, bp(750, 5200, 1)); mus = mus - mid * (1 - dB(-5.5 * e))[:, None].astype(F); mx = clip(G["dr"], 1.0, .6) + (G["lo"] + mus) * s.ramp([(0, 0), (t(PR) - .1, 0), (t(PR), -.8), (t(CO) - .1, -.8), (t(CO), -2.0), (t(HK) - .1, -2.0), (t(HK), 0)]); F_.loud(vo, mx, ((2, 6), (6, 10), (10, 18), (18, 26), (26, 34), (34, 42)), log)
    y = (mx + vo) * s.ramp([(0, 1), (t(V1), 0), (t(V1) + .1, -2.5), (t(V2), -2.2), (t(PR), -1.6), (t(CO) - .3, -.6), (t(CO) - .05, .6), (s.full, .6)]); q = out.rsplit(".", 1)[0]; sf.write(q + "-mx.wav", mx, SR, subtype="FLOAT"); sf.write(q + "-vo.wav", vo, SR, subtype="FLOAT")
    return F_.finish(y, out, [pk(180, 1.0, .8), pk(320, -1, .9), hs(9000, 1.0)], 900, log, MADO, -7.5), vo
if __name__ == "__main__" and "mix" in sys.argv:
    import time; t0 = time.time(); V = voices() if "inst" not in sys.argv else None; V = V and {k: v * (0 if k in os.environ.get("VSKIP", "").split(",") else 1) for k, v in V.items()}; print("歌", round(time.time() - t0), "秒", flush=True); band(); print("音の種類", len(s.T), round(time.time() - t0), "秒", flush=True); y, vo = mixdown(V, sys.argv[sys.argv.index("mix") + 1]); print("長さ", round(len(y) / SR, 1), "秒", round(time.time() - t0), "秒")
if __name__ == "__main__" and "words" in sys.argv:
    for nm, N in [(f"句{i}", N) for i, N in enumerate((VA1[:12], VA1[12:24], VA1[24:35], VA1[35:], VA2[:12], VA2[12:23], VA2[23:35], VA2[35:], PR1[:8], PR1[8:16], PR1[16:28], PR1[28:], CH1[:12], CH1[12:23], CH1[23:34], CH1[34:46], CH1[58:70], CH1[70:82], CH1[82:]))]:
        a0 = N[0][0] - .5; x = eq(st(vox(st(T.sing([(a - a0, d, p, w, *f) for a, d, p, w, *f in N], N[-1][0] + N[-1][1] - a0 + .6, "cute", sCons=1.9, hCons=2.7)), 4)), pk(2700, -2, .7), hs(5500, -1.5)); print(nm, "".join(e[3] for e in N), "→", words(x), flush=True)
