#!/usr/bin/env python3
# 特徴のためし 3「和の音階と、重い低音」（仮・17秒）— 拍子木 →「いよーっ」→ ポン！→ 三味線のような弦と、とても低い音。148（半分の速さで乗る）・ニの、都節の音階（ニ・変ホ・ト・イ・変ロ）
# 物語: 狐の嫁入り（晴れているのに、雨が降る）。ちょうちんの行列に、ついて行ったら、もう帰れない
import sys, os, glob, functools; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools/neo"))
from trial import *
import neo
s = Song(148, 10, tail=1.6); t = s.t; q16 = s.b / 4; T = Teto(); R = np.random.default_rng(3); TOT = s.n / SR; P = lambda *a, **k: s.put(*a, **k)
# ---- 歌
IYO = lambda b, e="ぽ": [(t(b, 0), 1.6 * q16, N_("A4"), "い", "0"), (t(b, 2), 5.6 * q16, N_("A4"), "よ", ""), (t(b, 8), 2.2 * q16, N_("D5"), "お", "~")]
def kobushi(a, w, ns, d=.062, last=.5): return [(a + i * d, d * .98 if i < len(ns.split()) - 1 else last, N_(n), w, "0" if i < len(ns.split()) - 1 else "") for i, n in enumerate(ns.split())]      # こぶし: 音のおしりを、すばやく回す
M1 = LP(s, 5, "ひ ら ひ ら と", "A4 Bb4 D5 Eb5 D5", [0, 2, 4, 6, 8], {}, 3) + kobushi(t(5, 11), "お", "Eb5 D5 Bb4 A4", last=.22) + LP(s, 6, "き つ ね が よ ん で る", "A4 A4 Bb4 A4 D5 D5 Eb5 D5", [0, 2, 4, 6, 8, 10, 11, 13], {}, 2.6)
M2 = LP(s, 7, "つ い て き て わ", "D5 D5 Eb5 G5 Eb5 D5", [0, 2, 4, 8, 10, 12], {3: "!"}, 3) + LP(s, 8, "い け な い よ", "D5 D5 G5 Eb5 D5", [0, 2, 5, 8, 10], {2: "!"}, 2) + kobushi(t(8, 12), "お", "Eb5 D5 Bb4 A4", last=.2)
LEAD = IYO(0) + M1 + M2 + IYO(9)
def voices():
    V = {}; g = lambda N, seed, k="clear", **o: st(T.sing(N, TOT, k, seed=seed, **{"sCons": 1.9, "hCons": 2.7, **o})); V["lead"] = g(LEAD, 2); V["dl"], V["dr"] = g(M2, 3, glide=.06), g(M2, 4, "cute"); V["low"] = g([(a, d, p - 12, w, f) for a, d, p, w, f in M1 + M2], 5, "cool")
    V["crowd"] = sum(pan(g([(a, d, p - x, w, f) for a, d, p, w, f in IYO(0) + IYO(9)], 6 + i, k), q) for i, (x, k, q) in enumerate(((12, "cool", -.6), (12, "soft", .6), (5, "cool", 0)))); return V
# ---- 音
DT = sorted(((f0of(_l), p) for p in glob.glob(SRC + "/vcsl/Chordophones/Zithers/Dan Tranh/Normal/*_ff_1.wav") for _l in [mono(sf.read(p, dtype="float32", always_2d=True)[0])]), key=lambda q: q[0])
@functools.lru_cache(None)
def _str(m): f, p = min(DT, key=lambda q: abs(np.log2(q[0] / hz(m)))); x = sf.read(p, dtype="float32", always_2d=True)[0]; x = st(x.mean(1)); return norm(spd(x[:int(3 * SR)], hz(m) / f))
SLAP = eq(cut(smp("HDrumL_HitMuted_v3_rr1"), .05, 34), hp(240)); TE = eq(cut(smp("tabla_te1"), .03, 20), hp(700))
def shami(n, d=.3, how="d"):      # d＝ばちで たたく・u＝すくう・h＝左手で はじく
    x = dec(_str(N_(n))[:int((d + .25) * SR)], {"d": .15, "u": .11, "h": .1}[how]); b = clip(eq(x, hp(700)), 16, .35); x = mixn(x, eq(b, bp(1400, 7500)) * .3)      # さわり（ビーンという、うなり）
    if how == "d": x = mixn(x, SLAP * .5, TE * .4)
    x = eq(x, hp(170), pk(620, 3, .9), pk(2300, 4, .8), lp(10500)); return fade(norm(clip(x, 5, .7)) * {"d": 1, "u": .55, "h": .5}[how], .2, 60)
def pon():      # つづみ: 打ったあと、ひもを しめて、高さが上がる
    u = t_(.55); f = 295 + 95 * (1 - np.exp(-u / .05)) - 25 * u; return fade(mixn(S2((osc(f) + .3 * osc(1.52 * f)) * np.exp(-u / .13)), eq(cut(smp("HDrumS_Hit_v3_rr1") if any("HDrumS_Hit_v3_rr1" in p for p in neo._paths()) else smp("HDrumL_Hit_v3_rr1"), .12, 80), hp(300)) * .5, TE * .5), .2, 200)

PON = pon(); KI = fade(mixn(eq(cut(smp("Claves1_Hit_v3"), .12, 80), hp(900)), eq(cut(smp("Woodblock"), .06, 40), hp(900)) * .5), .2, 60)      # KI＝拍子木
def taiko(): u = t_(.9); f = 52 + 90 * np.exp(-u / .012) + 18 * np.exp(-u / .06); return fade(clip(mixn(S2(osc(f) * np.exp(-u / .2)) * .9, eq(cut(smp("BDrumNew_hit_v7_rr1"), .7, 500), lp(2600)) * .6, eq(cut(smp("HDrumL_Hit_v3_rr1"), .3, 200), hp(120)) * .4), 5, .7), .2, 300)
def rim(): u = t_(.2); return fade(tin(clip(punch(mixn(eq(cut(smp("SlitDrum") if any("SlitDrum" in p for p in neo._paths()) else smp("Woodblock"), .1, 70), hp(400)) * .6, eq(cut(smp("sn_dub"), .16, 90), hp(280), pk(4200, 3, .8)) * .8, S2(osc(210 + 70 * np.exp(-u / .008)) * np.exp(-u / .04)) * .4), 5, 0), 5, .6), .14, 1.5, .09)[:int(.24 * SR)], .2, 90)
TAIKO, RIM = taiko(), rim(); HAT = [fade(eq(cut(smp(n), .045, 30), hp(6500, 3)), .3, 14) for n in ("hat_zap", "hat_noiz", "hat_raw")]; CHIN = fade(eq(cut(smp("FingerCymbal") if any("FingerCymbal" in p for p in neo._paths()) else smp("elec_bell"), .8, 600), hp(1800)), .3, 500)
def deep(n, d, to=None, g=.09):      # とても低い音（すべる）
    u = t_(d); m = np.full(len(u), N_(n))
    if to is not None: m = m + (N_(to) - N_(n)) * np.clip((u - d * .5) / g, 0, 1)
    f = hz(m + 9 * np.exp(-u / .011)); return fade(clip(S2(osc(f) * np.exp(-u / 1.1)) * .95, 7, .85), 2, 40)
def otoshi(tr, x, a, z, v0, v1, p=0.0, d0=.34, k=.8):      # だんだん速く打つ（落とし）
    q = a; d = d0
    while q < z: u = (q - a) / (z - a); P(tr, x, q, v0 + (v1 - v0) * u, p); q += d; d = max(.045, d * k)
KT = []
RIFF = {0: "D4d . D4u Eb4h | . D4d . A3d | Bb3d . A3u G3h | . A3d D4u .", 1: "D5d . Eb5h D5h | . Bb4d . A4d | G4d A4u . G4h | Eb4d . D4d .", 2: "D4d . D4u Eb4h | . D4d . A3d | Bb3d . D4u Eb4h | . G4d A4u .", 3: "Bb4d . A4h G4h | . A4d . G4d | Eb4d . D4d . | D4d D4u D4u D4u"}
def riff(bar, k, v=0.0, up=0):
    for i, c in enumerate(RIFF[k].replace("|", " ").split()):
        if c != ".": P("shami", shami(N_(c[:-1]) + up, .28, c[-1]), t(bar, i) + R.normal(0, .003), v + (0 if i % 8 in (0, 5) else -1.5) + R.normal(0, .5), -.12)
def drums(bar, k=(0, 6, 11), roll=(), v=0.0):
    for q in k: P("taiko", TAIKO, t(bar, q), v + (0 if q == 0 else -3)); KT.append(t(bar, q))
    P("rim", RIM, t(bar, 8), v); [P("hat", HAT[i % 3], t(bar, i), v + (0, -7, -3, -6)[i % 4] + R.normal(0, .6), (-1) ** i * .35) for i in range(0, 16) if i not in roll]
    for r in roll: [P("hat", HAT[j % 3], t(bar, r) + j * q16 / 3, v - 6 + j * 1.5, .3 - .2 * j) for j in range(3)]
def low(bar, ev, v=0.0): [P("deep", deep(n, d * q16, *z), t(bar, q), v) for q, d, n, *z in ev]
def play():
    otoshi("ki", KI, t(0), t(0, 10), -10, 0, .1, .36, .78); P("pon", PON, t(0, 12), 0, 0)                                          # 0: 拍子木がだんだん速く、「いよーっ」、しん、ポン！
    L = {1: ((0, 5.5, "D1"), (6, 4, "D1"), (11, 4.8, "D1", "Eb1")), 2: ((0, 5.5, "Eb1"), (6, 4, "D1"), (11, 4.8, "A0", "D1")), 3: ((0, 5.5, "D1"), (6, 4, "D1"), (11, 4.8, "D1", "G1")), 4: ((0, 5.5, "G1"), (6, 4, "Eb1"), (11, 4.8, "D1"))}
    for b in range(1, 5): riff(b, b - 1); drums(b, roll=((14,), (6, 15), (14,), (13, 14, 15))[b - 1]); low(b, L[b])
    P("chin", CHIN, t(1), 0, .3); P("chin", CHIN, t(5), 0, -.3)
    for b in range(5, 9): riff(b, (0, 2, 0, 1)[b - 5], -5); drums(b, roll=((14,), (6,), (14,), (15,))[b - 5], v=-1); low(b, L[b - 4])
    P("taiko", TAIKO, t(9), 0); KT.append(t(9)); low(9, ((0, 7, "D1"),)); otoshi("ki", KI, t(9), t(9, 10), -10, -1, .1, .36, .78); P("pon", PON, t(9, 13), 1, 0)      # 9: もう一度「いよーっ」、ポン！で、おわり
if __name__ == "__main__" and "mix" in sys.argv:
    V = voices(); play(); X = tracks(s); D_ = lambda x, a=.5: s.duck(x, KT, a, .02, .09)
    M = {"taiko": lv(X["taiko"], -16.5), "rim": lv(rv(X["rim"], .1, 1.0, lo=400), -22.5), "hat": lv(rv(X["hat"], .05, .6), -31), "deep": lv(D_(body(X["deep"], 1.1, 60, 260, 110), .6), -16), "shami": lv(rv(ott(X["shami"], .3), .1, 1.2, lo=350), -15.5), "ki": lv(rv(X["ki"], .18, 1.6, lo=500), -23), "pon": lv(rv(X["pon"], .16, 1.8, lo=250), -17), "chin": lv(rv(X["chin"], .3, 2.4, lo=1200), -33)}
    ld = lv(eq(st(vox(V["lead"], 4)), pk(2700, -2, .7), hs(5500, -1.5)), -12.8); sd = lambda k, L_, p, f=230: pan(lv(eq(st(vox(V[k], 4, .4)), hp(f)), L_), p); vo = ld + sd("dl", -22, -.9) + sd("dr", -22, .9) + sd("low", -23, 0, 130) + lv(eq(st(vox(V["crowd"], 4, .4)), hp(110)), -17); vo = vo + hall(vo, 1.7, 22, 420, 7500)[:s.n] * .06
    mus = M["shami"] + M["hat"] + M["chin"] + M["ki"]; e = np.clip((20 * np.log10(envf(vo, 5, 140) + 1e-6) + 34) / 14, 0, 1); mid = eq(mus, bp(750, 5200, 1)); mus = mus - mid * (1 - dB(-4 * e))[:, None].astype(F); mx = clip(M["taiko"] + M["rim"], 1.0, .6) + M["deep"] + M["pon"] + mus
    out(sys.argv[sys.argv.index("mix") + 1], mx, vo, [pk(300, -1, .8), hs(9000, 1.0)])
