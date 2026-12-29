#!/usr/bin/env python3
# 特徴のためし 4「ささやき声から、いきなり爆音」（仮・17秒）— 口では「言わない」とささやく。心の中は「すきだよ」と叫んでいる。そして、また小さな声で「なんでもない」。170・ニ長調
# 小さな所: 右の耳と左の耳に、交代でささやく。鳴っているのは、心臓の音と、とても小さな親指ピアノだけ（このピアノが、あとで爆音になる節を、先に小さく弾いている）
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools/neo"))
from trial import *
s = Song(170, 11, tail=1.7); t = s.t; q16 = s.b / 4; T = Teto(); R = np.random.default_rng(4); TOT = (s.n + .5) / SR; P = lambda *a, **k: s.put(*a, **k)
# ---- ささやき（右・左）
WH = [(LP(s, 0, "お し え な い", "C4 C4 C4 C4 C4", [6, 8, 10, 13, 15], {}, 3), -.85), (LP(s, 1, "だ れ に も", "C4 C4 C4 C4", [4, 6, 8, 10], {}, 3), .85), (LP(s, 2, "い え な い よ", "C4 C4 C4 C4 C4", [0, 3, 6, 8, 11], {}, 3), -.85), (LP(s, 3, "ぜっ た い に", "C4 C4 C4 C4", [0, 3, 5, 7], {}, 2.5), .85)]
END = LP(s, 10, "な ん で も な い", "C4 C4 C4 C4 C4 C4", [0, 2, 4, 6, 8, 10], {}, 3)
# ---- 叫び: 同じ低い音から、「だよ」が高い所へ跳んで、毎回1段ずつ下りてくる
K1 = [0, 2, 3, 6, 8, 10, 11, 14]; P1, P2 = "D5 D5 A5 A5 D5 D5 G5 G5", "D5 D5 F#5 F#5 C#5 C#5 E5"
SU = lambda b: LP(s, b, "す き だ よ す き だ よ", P1, K1, {2: "!", 6: "!"}, 2) + LP(s, b + 1, "す き だ よ す き だ", P2, K1[:7], {2: "!", 6: "!"}, 4.6)
DAI = LP(s, 6, "だ い す き だ い す き", "B4 D5 F#5 F#5 B4 D5 G5 A5", [0, 2, 4, 6, 8, 10, 12, 14], {}, 2) + LP(s, 7, "だ よ", "Bb5 A5", [0, 11], {0: "!"}, 4, 10.5)
LAST = LP(s, 8, "す き だ よ す き だ よ", P1, K1, {2: "!", 6: "!"}, 2) + LP(s, 9, "す き だ", "D5 D5 F#5", [0, 2, 3], {2: "!"}, 2.8)
LEAD = SU(4) + DAI + LAST
def voices():
    V = {}; g = lambda N, seed, k="clear", **o: st(T.sing(N, TOT, k, seed=seed, **{"sCons": 2.2, "hCons": 2.6, **o})); V["lead"] = g(LEAD, 2); V["dl"], V["dr"] = g(LEAD, 3, glide=.06), g(LEAD, 4, "cute", glide=.035)
    TH = {"D5": -5, "A5": -3, "G5": -4, "F#5": -4, "C#5": -3, "E5": -6, "B4": -5, "Bb5": -3}; V["hs"] = g([(a, d, p + TH.get(next(n for n in TH if round(N_(n)) == round(p)), -4), w, "") for a, d, p, w, f in LEAD], 5, "cute"); V["low"] = g([(a, d, p - 12, w, "") for a, d, p, w, f in LEAD], 6, "cool")
    w = lambda N, seed: st(T.sing([(a, d, p, l, "0") for a, d, p, l, f in N], TOT, "soft", mode="whisper", seed=seed, sCons=2.0, hCons=2.0)); V["wh"] = sum(pan(w(N, 10 + i), p) for i, (N, p) in enumerate(WH)); V["end"] = pan(w(END, 20), -.5); V["shh"] = pan(w([(t(0) + .02, .42, 60, "し", "0")], 21), .6); return V
# ---- 音
def heart(): u = t_(.16); return fade(S2(osc(46 + 40 * np.exp(-u / .02)) * np.exp(-u / .05)), 3, 50)
def kal(n, sec=1.2): x = rec("Kalimba", N_(n)); return fade(x[:int(sec * SR)], .3, 500)
def kick(): u = t_(.2); f = 56 + 180 * np.exp(-u / .006) + 26 * np.exp(-u / .025); return fade(clip(mixn(S2(osc(f) * np.exp(-np.maximum(0, u - .03) / .045)), eq(cut(smp("drum_heavy_kick"), .06, 40), hp(700)) * .4), 6, .6), .2, 30)
def snare(): u = t_(.2); return fade(tin(clip(punch(mixn(S2(osc(200 + 80 * np.exp(-u / .008)) * np.exp(-u / .04)) * .55, eq(cut(smp("sn_generic"), .14, 80), hp(230), pk(4200, 3, .8)) * .9), 5, 0), 6, .6), .12, 1.8, .1)[:int(.22 * SR)], .2, 70)
KICK, SNARE = kick(), snare(); CR = fade(eq(cut(smp("drum_splash_hard"), 1.9, 1200), hp(700)), .3, 900); HH = [fade(eq(cut(smp(n), .07, 45), hp(5200, 3)), .3, 20) for n in ("hat_zild", "hat_metal")]
def wall(ns, d, seed=4):      # とても広い、明るい和音のかべ（1つの音を7本に分けて、左右に散らす）
    u = t_(d); o = np.zeros((len(u), 2)); r = np.random.default_rng(seed)
    for n in ns:
        for k in range(7): f = hz(N_(n) + (k - 3) * .075); p = (k - 3) / 3 * (1 if k % 2 else -1) * .95; y = 2 * ((f * u + r.random()) % 1) - 1; o += (y[:, None] * np.array([np.cos((p + 1) * np.pi / 4), np.sin((p + 1) * np.pi / 4)]))
    o = o / (len(ns) * 3.2); y = clip(eq(o.astype(F), hp(150)), 10, .6); return fade(eq(y, pk(650, -4, .8), pk(2400, 1.5, .7), lp(11000)), 2, 28) * (.75 + .25 * np.exp(-u / .12))[:, None].astype(F)
def bass(n, d): u = t_(d); f = hz(N_(n) + .7 * np.exp(-u / .01)); y = clip(S2(osc(f) + .3 * osc(2 * f) + .35 * saw(f)) * .8, 9, .7); return fade(eq(y, lp(1100)) + eq(y, bp(1100, 4000)) * .22, 2, 24)
CH = {"D": ("D2", "A3 D4 F#4 A4"), "F#7": ("C#2", "A#3 C#4 F#4 E4"), "Bm": ("B1", "B3 D4 F#4 A4"), "Gm": ("Bb1", "Bb3 D4 G4 Bb4"), "D/A": ("A1", "A3 D4 F#4 A4"), "A7": ("A1", "G3 C#4 E4 A4")}
KT = []
def blast(bar, hits, v=0.0):      # hits: (16分, 長さ, 和音)
    for q, d, c in hits: r, ns = CH[c]; P("wall", wall(ns.split(), d * q16 * .97, 4 + q % 3), t(bar, q), v); P("bass", bass(r, d * q16 * .95), t(bar, q), v)
def drums(bar, end=16):
    for q in range(0, end, 4): P("kick", KICK, t(bar, q), 0); KT.append(t(bar, q)); P("snare", SNARE, t(bar, q + 2), -1.5 if q % 8 == 0 else 0)
    P("kick", KICK, t(bar, 7), -3); KT.append(t(bar, 7)); [P("hh", HH[i % 2], t(bar, 2 * i), (0, -4)[i % 2], (-1) ** i * .3) for i in range(end // 2)]
def play():
    for b in range(4): [P("heart", heart(), t(b, q), v) for q, v in (((0, 0), (3, -4), (8, 0), (11, -4)) if b < 3 else ((0, 0), (3, -4), (6, 1), (8, 0)))]
    for b, q, n in ((1, 12, "D5"), (1, 14, "D5"), (1, 15, "A5"), (2, 2, "A5"), (3, 9, "D5"), (3, 11, "D5"), (3, 12, "G5"), (3, 15, "G5")): P("kal", kal(n), t(b, q), 0, .15)      # 「すきだよ」の節を、先に小さく弾く
    A3 = lambda c, d: ((0, 6, c), (6, 2, c), (8, 6, d), (14, 2, d))
    P("crash", CR, t(4), 0, .3); blast(4, A3("D", "D")); blast(5, ((0, 6, "D"), (6, 2, "F#7"), (8, 8, "F#7"))); blast(6, ((0, 8, "Bm"), (8, 4, "Bm"), (12, 4, "Bm"))); blast(7, ((0, 6, "Gm"), (6, 6, "Gm"), (12, 4, "Gm"))); P("crash", CR, t(8), -1, -.3); blast(8, A3("D/A", "D/A")); blast(9, ((0, 6, "A7"),))
    for b in (4, 5, 6, 7, 8): drums(b)
    [P("snare", SNARE, t(7, q), a) for q, a in ((12, -2), (13, -5), (15, -1))]; P("kick", KICK, t(9), 0); KT.append(t(9)); P("snare", SNARE, t(9), 0); P("snare", SNARE, t(9, 4), 1); P("kick", KICK, t(9, 4), 1)
    for b in (4, 8): [P("bell", kal(n, .5), t(b, q), 0, (-1) ** i * .5) for i, (q, n) in enumerate(((4, "A5"), (10, "G5"), (16, "F#5")))]
    [P("heart", heart(), t(9, q), v) for q, v in ((10, 0), (13, -4))]; [P("heart", heart(), t(10, q), v) for q, v in ((2, 0), (5, -4), (12, 0), (15, -5))]; [P("kal", kal(n), t(10, q), 1, .15) for q, n in ((12, "D5"), (14, "D5"), (15, "A5"), (18, "A5"))]
if __name__ == "__main__" and "mix" in sys.argv:
    V = voices(); play(); X = tracks(s); D_ = lambda x, a=.5: s.duck(x, KT, a, .015, .07)
    M = {"heart": lv(X["heart"], -27), "kal": lv(rv(X["kal"], .3, 2.2, lo=400), -31), "kick": lv(X["kick"], -17), "snare": lv(rv(X["snare"], .07, .8, lo=500), -19.5), "hh": lv(X["hh"], -30), "crash": lv(rv(X["crash"], .1, 1.6), -28), "wall": lv(D_(rv(ott(X["wall"], .3), .08, 1.4, lo=400), .4), -16.5), "bass": lv(D_(body(X["bass"], .8), .8), -17), "bell": lv(rv(X["bell"], .3, 1.8, lo=900), -28)}
    ld = lv(eq(st(vox(V["lead"], 4)), pk(2700, -2, .7), hs(5500, -1)), -11.6); sd = lambda k, L_, p, f=230: pan(lv(eq(st(vox(V[k], 4, .4)), hp(f)), L_), p); vo = ld + sd("dl", -20.5, -.95) + sd("dr", -20.5, .95) + sd("hs", -21.5, .15) + sd("low", -23, 0, 130); vo = vo + hall(vo, 1.8, 20, 420, 7500)[:s.n] * .07
    wh = lv(eq(comp(V["wh"] + V["shh"] * .8, -30, 3, 3, 80, 6), hp(140), ls(260, 3), hs(7000, -2)), -22) + lv(eq(comp(V["end"], -30, 3, 3, 80, 6), hp(140), ls(260, 3), hs(7000, -2)), -20.5)
    mus = M["wall"] + M["hh"] + M["crash"] + M["bell"]; e = np.clip((20 * np.log10(envf(vo, 5, 140) + 1e-6) + 34) / 14, 0, 1); mid = eq(mus, bp(750, 5200, 1)); mus = mus - mid * (1 - dB(-5 * e))[:, None].astype(F)
    g = s.ramp([(0, 0), (t(9, 6) - .004, 0), (t(9, 6.4), -60), (s.n / SR, -60)]); mx = (clip(M["kick"] + M["snare"], 1.5, .5) + M["bass"] + mus) * g + M["heart"] + M["kal"]; vo = vo * s.ramp([(0, 0), (t(9, 6) - .004, 0), (t(9, 7), -60), (s.n / SR, -60)]) + wh      # 爆音は、ぷつんと止まる
    out(sys.argv[sys.argv.index("mix") + 1], mx, vo, [pk(300, -1, .8), hs(9000, 1.0)], loud=-14.0)
