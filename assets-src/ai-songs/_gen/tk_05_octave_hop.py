#!/usr/bin/env python3
# 特徴のためし 5「オクターブで跳ねるピアノ」（仮・18秒）— ピアノも、低音も、歌も、ぜんぶ1オクターブ跳ぶ。156・イ長調
# 物語: 「たかく たかく つきまで」は、下から上へ跳ぶ。「おちて おちて きみまで」は、上から下へ跳ぶ。月まで跳んで、きみの所に落ちる。さいごは「おちた」（2オクターブ落ちて、止まる）
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools/neo"))
from trial import *
s = Song(156, 11, tail=1.2); t = s.t; q16 = s.b / 4; T = Teto(); R = np.random.default_rng(5); TOT = s.n / SR; P = lambda *a, **k: s.put(*a, **k)
# ---- 歌: 1文字ごとに、オクターブを跳ぶ
H1 = lambda b: LP(s, b, "た か く た か く", "A4 A5 E5 A4 A5 E5", [0, 2, 4, 6, 8, 10], {0: "0", 1: "0", 3: "0", 4: "0"}, 3) + LP(s, b + 1, "つ き ま で", "D5 D5 E5 B5", [0, 2, 4, 6], {3: "0"}, 7)
H2 = lambda b: LP(s, b, "お ち て お ち て", "A5 A4 D5 A5 A4 D5", [0, 2, 4, 6, 8, 10], {0: "0", 1: "0", 3: "0", 4: "0"}, 3) + LP(s, b + 1, "き み ま で", "D5 D5 F5 E5", [0, 2, 4, 6], {}, 7)
END = LP(s, 10, "お ち た", "E5 E4 A3", [0, 3, 6], {}, 4)
LEAD = H1(4) + H2(6) + H1(8) + END
def voices():
    V = {}; g = lambda N, seed, k="clear", **o: st(T.sing(N, TOT, k, seed=seed, **{"glide": .02, "hCons": 2.6, **o})); V["lead"] = g(LEAD, 2, sCons=1.8, hCons=2.8); D = H1(8) + H2(6); V["dl"], V["dr"] = g(D, 3), g(D, 4, "cute"); V["up"] = g([(a, d, p + (4 if round(p) % 12 in (9, 4) else 3) if round(p) < 81 else p - 5, w, f) for a, d, p, w, f in H1(8)], 6, "cute"); return V
# ---- 音
def pno(n, v=.8, sec=.6): return eq(keys("knight", N_(n), v, sec), hp(90), pk(420, -2.5, .8), pk(2600, 3, .8), hs(7000, 4))
def spark(n, sec=.25): u = t_(sec); f = hz(N_(n)); return fade(S2(sum(a * np.sin(2 * np.pi * f * k * u) * np.exp(-u / d) for a, k, d in ((.6, 1, .06), (.35, 2, .05), (.14, 4.02, .02)))), .5, 60)
def kick(): u = t_(.2); f = 54 + 190 * np.exp(-u / .006) + 26 * np.exp(-u / .025); return fade(clip(mixn(S2(osc(f) * np.exp(-np.maximum(0, u - .03) / .05)), eq(cut(smp("bd_klub"), .03, 18), hp(1200)) * .3), 4, .7), .2, 30)
def snare(): u = t_(.2); return fade(clip(punch(mixn(S2(osc(230 + 60 * np.exp(-u / .008)) * np.exp(-u / .035)) * .5, eq(cut(smp("sn_zome"), .13, 80), hp(260), pk(5000, 3, .8)) * .8), 5, 0), 4, .7), .2, 70)
KICK, SNARE = kick(), snare(); SHK = [fade(eq(cut(smp(n), .06, 40), hp(6000, 3)), .3, 18) for n in ("hat_gem", "hat_star", "hat_cats")]; OPEN = fade(eq(cut(smp("drum_cymbal_open"), .2, 120), hp(5500, 3)), .3, 90)
def bass(n, d): u = t_(d); f = hz(N_(n) + .5 * np.exp(-u / .008)); return fade(eq(clip(S2(osc(f) + .3 * osc(2 * f) * np.exp(-u / .12) + .25 * saw(f) * np.exp(-u / .06)) * .8, 5, .8), lp(3200)), 2, 24)
# 跳ねる形: 低い音（16分）→ すぐ1オクターブ上（8分）。これを、3・3・3・3・4 で5回。上る小節は 下→上、落ちる小節は 上→下
HOP = {"A": ("A4 C#5 E5 C#5 B4", 1), "G": ("G4 B4 D5 B4 A4", 1), "D": ("A4 F#4 D4 F#4 E4", -1), "E": ("A4 F4 D4 G#4 B4", -1)}
def hop(bar, ch, v=0.0, sp=True, n5=5):
    ns, up = HOP[ch]
    for i, n in enumerate(ns.split()[:n5]):
        a, b = (N_(n), N_(n) + 12) if up > 0 else (N_(n) + 12, N_(n)); q = 3 * i; ac = 0 if i in (0, 3) else -1.2
        P("piano", pno(a, .7, .16), t(bar, q), v - 3.5 + ac, -.25); P("piano", pno(b, .95, .5 if i < 4 else .7), t(bar, q + 1), v + ac, .25)
        if sp: P("spark", spark(b + 12 if b < 85 else b, .25), t(bar, q + 1), v + ac, (-1) ** i * .5)
LEFT = {"A": ("A2", "E3", "A3"), "G": ("G2", "D3", "B3"), "D": ("F#2", "D3", "A3"), "E": ("F2", "D3", "A3")}
def left(bar, ch, v=0.0):
    r, f, h = LEFT[ch]; [P("left", pno(n, .75, .55), t(bar, q), v + a) for q, n, a in ((0, r, 0), (2, N_(r) + 12, -3), (4, f, -4), (4, h, -4), (8, r, -1), (10, N_(r) + 12, -3), (12, f if ch != "E" else "E3", -4), (12, h if ch != "E" else "G#3", -4))]
def band(bar, ch, full=True, v=0.0, fill=False):
    r = N_({"A": "A1", "G": "G1", "D": "F#1", "E": "F1"}[ch])
    for i in range(8):
        n = r + (12 if i % 2 else 0)
        if ch == "E" and i >= 4: n = N_("E1") + (12 if i % 2 else 0)
        P("bass", bass(n, 1.7 * q16), t(bar, 2 * i), v - (0 if i % 2 == 0 else 1))
    for q in (0, 4, 8, 12): P("kick", KICK, t(bar, q), v); KT.append(t(bar, q))
    [P("snare", SNARE, t(bar, q), v) for q in (4, 12)]; [P("shk", SHK[i % 3], t(bar, i), v + (-3, -10, 0, -8)[i % 4] + R.normal(0, .6), (-1) ** i * .4) for i in range(16)]; [P("open", OPEN, t(bar, q), v - 2, .2) for q in (2, 6, 10, 14)]
    if fill: [P("snare", SNARE, t(bar, q), v + a) for q, a in ((10, -7), (13, -4), (14, -2), (15, 0))]
KT = []
def play():
    hop(0, "A", 1); left(0, "A"); hop(1, "G", 1); left(1, "G"); [P("snare", SNARE, t(1, q), a) for q, a in ((12, -5), (14, -2), (15, 0))]
    for b, c in ((2, "A"), (3, "G")): hop(b, c, 1); band(b, c, fill=b == 3)
    for b, c in ((4, "A"), (5, "G"), (6, "D"), (7, "E")): hop(b, c, -3.5 if b % 2 == 0 else -1.5); band(b, c, fill=b == 7, v=-.5)
    for b, c in ((8, "A"), (9, "G")): hop(b, c, -1); band(b, c); left(b, c, -4)
    # さいご: 「お・ち・た」と、4オクターブ落ちて、止まる
    for q, ns in ((0, ("A5", "A6")), (3, ("A4", "A5")), (6, ("A3", "A4"))): [P("piano", pno(n, .95, .3), t(10, q), 2) for n in ns]
    P("kick", KICK, t(10), 0); KT.append(t(10)); [P("piano", pno(n, .9, 1.6), t(10, 9), 1) for n in ("A1", "A2")]; P("bass", bass("A1", .5), t(10, 9), 1); P("kick", KICK, t(10, 9), 1); P("snare", SNARE, t(10, 9), -4)
if __name__ == "__main__" and "mix" in sys.argv:
    V = voices(); play(); X = tracks(s); D_ = lambda x, a=.5: s.duck(x, KT, a, .015, .08)
    M = {"kick": lv(X["kick"], -18), "snare": lv(rv(X["snare"], .08, .9, lo=500), -21.5), "shk": lv(rv(X["shk"], .06, .7), -32), "open": lv(rv(X["open"], .06, .8), -31), "bass": lv(D_(body(X["bass"], .9), .75), -18), "piano": lv(D_(rv(ott(X["piano"], .35), .1, 1.4, lo=400), .15), -14.5), "left": lv(rv(X["left"], .08, 1.4, lo=300), -22), "spark": lv(rv(X["spark"], .3, 2.0, lo=900), -29)}
    ld = lv(eq(st(vox(V["lead"], 4)), pk(2700, -2, .7), hs(5500, -1.5)), -12.8); sd = lambda k, L_, p, f=230: pan(lv(eq(st(vox(V[k], 4, .4)), hp(f)), L_), p); vo = ld + sd("dl", -21, -.9) + sd("dr", -21, .9) + sd("up", -20, .15); vo = vo + hall(vo, 1.6, 20, 420, 7500)[:s.n] * .06
    mus = M["piano"] + M["left"] + M["spark"] + M["shk"] + M["open"]; e = np.clip((20 * np.log10(envf(vo, 5, 140) + 1e-6) + 34) / 14, 0, 1); mid = eq(mus, bp(750, 5200, 1)); mus = mus - mid * (1 - dB(-4 * e))[:, None].astype(F); mx = clip(M["kick"] + M["snare"], 1.0, .6) + M["bass"] + mus
    out(sys.argv[sys.argv.index("mix") + 1], mx, vo, [pk(300, -1, .8), hs(9000, 1.0)])
