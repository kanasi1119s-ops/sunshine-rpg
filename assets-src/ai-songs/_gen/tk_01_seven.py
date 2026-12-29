#!/usr/bin/env python3
# 特徴のためし 1「7拍子」（仮・16秒）— 「いち に さん し ご ろく なな」と数えると、8 がない。だから、次の「いち」が、いつも1つ早く来る。144・ホ短調・8分の7拍子
# 物語: 8 がいないので、踊りが止まれない。歌の言葉も、ぜんぶ7文字。曲にするときは、さいごに 8 が見つかって、はじめて4拍子になり、踊りが終われる
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools/neo"))
from trial import *
s = Song(144, 10, tail=1.9, beats=3.5); t = s.t; q16 = s.b / 4; T = Teto(); R = np.random.default_rng(1); TOT = s.n / SR; P = lambda *a, **k: s.put(*a, **k)
# ---- 歌: 数える節（1つの数＝8分音符1つ）
CW, CS = "い ち に さ ん し ご ろ く な な", [0, 1, 2, 4, 5, 6, 8, 10, 11, 12, 13]
CP = "E4 E4 B4 Bb4 Bb4 G4 A4 E5 E5 D5 D5"; count = lambda b, up=0, fl={0: "!", 5: "!", 7: "!"}: [(a, d, p + up, w, f) for a, d, p, w, f in LP(s, b, CW, CP, CS, fl, 1)]
MEL = LP(s, 4, "は ち が な い か ら", "B4 B4 D5 G5 E5 D5 B4", [0, 2, 4, 6, 9, 10, 12], {3: "!"}, 2) + LP(s, 5, "と ま れ な い の よ", "E5 E5 D5 G5 A5 G5 E5", [0, 2, 4, 6, 9, 10, 12], {4: "!"}, 2) \
    + LP(s, 6, "お ど り つ づ け て", "C5 E5 E5 D5 C5 A5 G5", [0, 2, 3, 5, 6, 10, 12], {5: "!"}, 2) + LP(s, 7, "よ る が あ け な い", "F#5 F#5 G5 B5 A5 F#5 D#5", [0, 2, 3, 6, 8, 10, 12], {3: "!"}, 2) + LP(s, 9, "は ち は ど こ な の", "E5 D5 B4 G5 E5 F#5 B5", [0, 2, 4, 6, 8, 10, 12], {6: "/"}, 1.8)
CNT = count(0) + count(1) + count(3) + count(8)
def voices():
    V = {}; g = lambda N, seed, k="clear", **o: st(T.sing(N, TOT, k, seed=seed, **o)); V["lead"] = g(CNT + MEL, 2, sCons=1.8, hCons=2.6); M4 = [n for n in MEL if n[0] < t(9) - .1]; V["dl"], V["dr"] = g(M4 + count(8), 3, glide=.06, hCons=2.2), g(M4 + count(8), 4, "cute", glide=.035, hCons=2.2)
    V["fifth"] = g(count(8, 7) + count(3, 7), 5, "cute"); V["low"] = g(count(1, -12) + count(3, -12) + count(8, -12), 6, "cool", mode="robot"); V["koko"] = g([(t(10) + .42 + i * .15, .14 if i < 3 else .34, 64, w, "0") for i, w in enumerate("こ こ だ よ".split())], 7, "soft", mode="whisper", sCons=2); return V
# ---- 音
def kick(): u = t_(.3); f = 49 + 170 * np.exp(-u / .007) + 30 * np.exp(-u / .03); return fade(clip(mixn(S2(osc(f) * np.exp(-np.maximum(0, u - .05) / .07)), eq(cut(smp("bd_haus"), .05, 30), hp(900)) * .35), 6, .6), .2, 40)
def snare(): u = t_(.22); return fade(tin(clip(punch(mixn(S2(osc(205 + 90 * np.exp(-u / .008)) * np.exp(-u / .05)) * .6, eq(cut(smp("drum_snare_hard"), .16, 90), hp(220), pk(3600, 3, .8)) * .8, eq(cut(smp("Slapstick"), .05, 30), hp(900)) * .5), 5, 0), 5, .6), .16, 1.7, .1)[:int(.24 * SR)], .2, 90)
KICK, SNARE = kick(), snare(); TICK = [fade(eq(cut(smp(n), .05, 34), hp(5200, 3)), .3, 16) for n in ("hat_snap", "hat_cab", "hat_tap")]
def riff(n, d, v=.95):      # 重い足音のピアノ: 録音のピアノを2オクターブ重ねて、つぶす
    a = keys("knight", N_(n), v, d + .1); b = keys("knight", N_(n) + 12, v, d + .1); x = mixn(a, b * .8, keys("knight", N_(n) + 24, v * .8, d) * .35); x = punch(x, 5, 0); return fade(clip(eq(x, hp(60), pk(400, -3, .8), pk(2400, 4, .7)), 9, .6), .3, 45)
def low(n, d): u = t_(d); f = hz(N_(n) + .6 * np.exp(-u / .01)); x = osc(f) + .35 * osc(2 * f) + .25 * np.tanh(3 * saw(f)); y = clip(S2(x) * .7, 8, .7); return fade(eq(y, lp(900, 2)) + eq(y, bp(900, 3200)) * .18, 2, 22)
# 数える節と同じ形のリフ（どの小節も、はじめの「いち」から、5度上がって、半音ずつ下りて、オクターブへ跳ぶ）
RF = {"Em": "E B Bb G A E' D'", "C": "C G F# E G C' B", "Am": "A E' Eb' C' D' A' G'", "B7": "B F#' F' D#' E' B' A'"}
def line(ch, o):
    r = []
    for x in RF[ch].split(): k = x.count("'"); n = x.replace("'", ""); r.append(N_(n + str(o + k)))
    return r
def play(bar, ch, vp=0.0, vl=0.0, steps=range(7), ln=1.75):
    for i, n in enumerate(line(ch, 2)):
        if i not in steps: continue
        a = 0 if i in (0, 3, 5) else -2.5; q = 2 * i
        if vp is not None: P("riff", riff(n, ln * q16), t(bar, q), vp + a)
        if vl is not None: P("low", low(n - 12 if n > 45 else n, 1.8 * q16), t(bar, q), vl + a * .5)
def drums(bar, k=(0, 10), sn=(6, 12), h=True, gh=(), v=0.0):
    [P("kick", KICK, t(bar, q), v + (0 if q in (0, 10) else -4)) for q in k]; KT.extend(t(bar, q) for q in k); [P("snare", SNARE, t(bar, q), v + (0 if q == 6 else -1)) for q in sn]; [P("snare", SNARE, t(bar, q), v - 13) for q in gh]
    if h: [P("tick", TICK[i % 3], t(bar, i), v + (0 if i in (0, 6, 10) else (-5 if i % 2 == 0 else -10)) + R.normal(0, .6), (-1) ** i * .45) for i in range(14)]
KT = []
def band():
    [P("kick", KICK, t(0, q), 0) for q in (0, 6, 10)]; KT.extend(t(0, q) for q in (0, 6, 10))                       # 0: 声と、足音だけ。1・4・6番目を、ふみ鳴らす
    [P("kick", KICK, t(1, q), 0) for q in (0, 6, 10)]; KT.extend(t(1, q) for q in (0, 6, 10)); play(1, "Em", -1, None); [P("snare", SNARE, t(1, q), v) for q, v in ((12, -3), (13, 0))]
    drums(2, (0, 3, 10)); play(2, "Em"); drums(3, (0, 3, 10), gh=(9,)); play(3, "Em")                                       # 2〜3: いちばん大きいリフ
    for b, c in ((4, "Em"), (5, "C"), (6, "Am"), (7, "B7")): drums(b, (0, 10) if b % 2 == 0 else (0, 3, 10), gh=(9,) if b % 2 else ()); play(b, c, -9, 0)
    [P("snare", SNARE, t(7, q), v) for q, v in ((8, -6), (13, -3))]
    drums(8, (0, 3, 10)); play(8, "Em"); # 9: 楽器が、ぜんぶ止まる。声だけで「はちは どこなの」
    P("pno", keys("knight", N_("E3"), .35, 1.5), t(10) + .42, 0, -.2); P("pno", keys("knight", N_("B3"), .3, 1.5), t(10) + .43, -2, .2); P("ting", fade(eq(cut(smp("Triangle"), 1.6, 900), hp(1500)), .5, 700), t(10) + .42, 0, .5)
if __name__ == "__main__" and "mix" in sys.argv:
    V = voices(); band(); X = tracks(s); D_ = lambda x, a=.5: s.duck(x, KT, a, .02, .08); E = {}
    M = {"kick": lv(X["kick"], -17), "snare": lv(rv(X["snare"], .07, .8, lo=500), -20), "tick": lv(rv(X["tick"], .06, .7), -32), "riff": lv(D_(rv(ott(X["riff"], .3), .07, 1.0, lo=400), .3), -17), "low": lv(D_(body(X["low"], .8), .8), -17.5), "ting": lv(rv(X["ting"], .4, 2.4, lo=900), -33), "pno": lv(rv(X["pno"], .3, 2.2, lo=250), -25)}
    ld = lv(eq(st(vox(V["lead"], 4)), pk(2700, -2, .7), hs(5500, -1.5)), -12.5); sd = lambda k, L_, p, f=230: pan(lv(eq(st(vox(V[k], 4, .4)), hp(f)), L_), p); vo = ld + sd("dl", -21, -.9) + sd("dr", -21, .9) + sd("fifth", -20, .0) + sd("low", -21, 0, 120)
    vo = vo + hall(vo, 1.3, 18, 420, 7500)[:s.n] * .045 + lv(eq(st(V["koko"]), hp(300)), -19) * np.array([.5, 1.3], F)
    mus = M["riff"] + M["tick"]; e = np.clip((20 * np.log10(envf(vo, 5, 140) + 1e-6) + 34) / 14, 0, 1); mid = eq(mus, bp(750, 5200, 1)); mus = mus - mid * (1 - dB(-5 * e))[:, None].astype(F); mx = clip(M["kick"] + M["snare"], 1.5, .5) + M["low"] + M["ting"] + M["pno"] + mus
    out(sys.argv[sys.argv.index("mix") + 1], mx, vo, [pk(300, -1, .8), hs(9000, 1.0)])
