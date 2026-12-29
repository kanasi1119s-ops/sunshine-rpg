#!/usr/bin/env python3
# 「Foxfire」（仮）— 特徴のためし 3 を、1曲にしたもの。重音テト（クリア）。148・ニの都節（ニ・変ホ・ト・イ・変ロ）
# 特徴（この曲といえば）: 「いよーっ、ポン！」が鳴るたびに、景色が、まるごと変わる。狐に化かされている曲
# 物語: 晴れているのに、雨が降っている。白い顔の行列に、ついて行ってしまう。言葉は「ひとつ ひがさに」から「とおで とびらが」までの、かぞえうた。
#        はじめは「きつねが よんでる・ついてきては いけないよ」。さいごは「わたしが よんでる・ついてきても いいんだよ」（よぶ側に、なってしまった）
# 決まり:
#   1. 1小節の長さは、さいごまで同じ。中の割り方だけが変わる（重い低音＝4つを半分の速さで／祭り＝4つ打ち／行列＝3つ）
#   2. 同じ節が、着物をかえて何度も出る（重い低音の節・祭りの節・さいごは、踊りの節と、同時に歌う）
#   3. 「ポン！」は、毎回ちがう大きさ。1回だけ、鳴らない（「…ポン？」）
import sys, os, glob, functools; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools/neo"))
from full import *
from trial import N_, t_, osc, nz, saw, S2, LP
import neo
s = Song(148, 82, tail=1.6); F_ = Full(s, "/tmp/ffx"); T = Teto(); t = s.t; q16 = s.b / 4; R = np.random.default_rng(3); P = lambda *a, **k: s.put(*a, **k)
RIFF1, HOOK1, PON2, CNT1, PON3, DANCE, HOOK2, PON4, WALTZ, LONG, RIFF2, HOOK3, BOTH, STOP, CNT2, PON7 = 1, 5, 13, 14, 22, 23, 31, 39, 40, 52, 55, 59, 67, 75, 76, 80
# ==================== 歌 ====================
L = lambda b, w, p, k, fl={}, e=2.6: LP(s, b, w, p, k, fl, e)
def kob(a, w, ns, d=.062, last=.2): n = ns.split(); return [(a + i * d, d * .98 if i < len(n) - 1 else last, N_(x), w, "0" if i < len(n) - 1 else "") for i, x in enumerate(n)]      # こぶし
def iyo(b, long=0, p=("A4", "D5")): return [(t(b, 0), 1.6 * q16, N_(p[0]), "い", "0"), (t(b, 2), (5.6 + long) * q16, N_(p[0]), "よ", ""), (t(b, 8 + long), 2.2 * q16, N_(p[1]), "お", "~")]
def hook(b, inv=False):
    who, a3, w4, p4, k4, w6, w8, p8, k8 = ("わ た し が よ ん で る", "つ い て き て も", "い い ん だ よ", "D5 G5 G5 Eb5 D5", [0, 3, 5, 8, 10], "あ か り に な る か ら", "ほ ら き み も", "D5 G5 Eb5 D5 D5", [0, 3, 6, 8, 10]) if inv else ("き つ ね が よ ん で る", "つ い て き て わ", "い け な い よ", "D5 D5 G5 Eb5 D5", [0, 2, 5, 8, 10], "あ か り が な ら ん で", "か え れ な い よ", "Bb4 A4 Bb4 G4 Eb4 D4", [0, 2, 4, 6, 8, 10])
    return L(b, "ひ ら ひ ら と", "A4 Bb4 D5 Eb5 D5", [0, 2, 4, 6, 8], {}, 3) + kob(t(b, 11), "お", "Eb5 D5 Bb4 A4", last=.22) + L(b + 1, who, "A4 A4 Bb4 A4 D5 D5 Eb5 D5", [0, 2, 4, 6, 8, 10, 11, 13]) + L(b + 2, a3, "D5 D5 Eb5 G5 Eb5 D5", [0, 2, 4, 8, 10, 12], {3: "!"}, 3) + L(b + 3, w4, p4, k4, {2: "!"}, 2) + kob(t(b + 3, 12), "お", "Eb5 D5 Bb4 A4") \
         + L(b + 4, "ゆ ら ゆ ら と", "D5 Eb5 D5 Eb5 G5", [0, 2, 4, 6, 8], {}, 3) + kob(t(b + 4, 11), "お", "A5 G5 Eb5 D5", last=.22) + L(b + 5, w6, "D5 D5 Eb5 D5 G5 G5 Eb5 D5", [0, 2, 4, 6, 8, 10, 11, 13]) + L(b + 6, "ふ り む い た ら", "A4 Bb4 D5 G5 Eb5 D5", [0, 2, 4, 8, 10, 12], {3: "!"}, 3) + L(b + 7, w8, p8, k8, {}, 5)
E8, EV, TU = [0, 2, 4, 6, 8, 10, 12, 14], [0, 2, 4, 8, 10, 12, 14, 16, 18, 20, 24, 26], [0, 4, 8, 10, 12, 14, 16, 18, 20, 24, 26]; UP = "D5 D5 G5 G5 D5 D5 G5 G5"
def dance(b, o=0): N = L(b, "お ど ろ お お ど ろ お", UP, E8, {}, 2) + L(b + 1, "あ さ が く る ま で", "A5 A5 G5 Eb5 D5 D5 G5", E8[:7], {}, 3) + L(b + 2, "ま わ ろ お ま わ ろ お", UP, E8, {}, 2) + L(b + 3, "な ま え も わ す れ て", "A5 A5 G5 Eb5 D5 D5 Eb5 D5", E8, {}, 2) + L(b + 4, "わ ら お お わ ら お お", UP, E8, {}, 2) + L(b + 5, "な み だ が で る ま で", "A5 A5 G5 Eb5 D5 D5 Eb5 G5", E8, {}, 2) + L(b + 6, "か え ろ お か え ろ お", UP, E8, {}, 2) + L(b + 7, "み ち が も お な い", "A5 A5 G5 Eb5 D5 D5 D5", E8[:7], {}, 3); return [(a, d, p + o, w, f) for a, d, p, w, f in N]
CN1 = L(CNT1, "ひ と つ ひ が さ に あ め が ふ る", "A4 A4 A4 Bb4 A4 G4 A4 D5 D5 Eb5 D5 A4", EV, {}, 4) + L(CNT1 + 2, "ふ た つ ふ り む く し ろ い か お", "A4 A4 A4 Bb4 A4 G4 A4 Bb4 A4 G4 A4 D4", EV, {}, 4) + L(CNT1 + 4, "みっ つ み た こ と な い ま つ り", "D5 D5 Eb5 D5 Bb4 D5 G5 G5 Eb5 D5 Bb4", TU, {}, 4) + L(CNT1 + 6, "よっ つ よ る に わ か え る か ら", "A4 A4 Bb4 D5 Bb4 A4 G4 A4 G4 Eb4 D4", TU, {}, 4)
def three(b, w, p, k, e=2): return L(b, w, p, [x * 16 / 6 for x in k], {}, e * 16 / 6)      # 3拍子の小節（1小節を6つに割る）
W12, W11 = [0, 2, 4, 6, 7, 8, 9, 12, 13, 14, 15, 16], [0, 4, 6, 7, 8, 9, 12, 13, 14, 15, 16]
CN5 = three(WALTZ, "い つ つ い つ ま で つ い て く の", "A4 A4 A4 Bb4 A4 G4 A4 D5 D5 Eb5 D5 A4", W12) + three(WALTZ + 3, "むっ つ む か し の な つ ま つ り", "A4 A4 Bb4 A4 G4 A4 Bb4 A4 G4 A4 D4", W11) + three(WALTZ + 6, "な な つ な ま え お わ す れ て く", "D5 D5 D5 Eb5 D5 Bb4 D5 G5 G5 Eb5 D5 Bb4", W12) + three(WALTZ + 9, "やっ つ やっ ぱ り か え れ な い", "A4 A4 Bb4 D5 Bb4 A4 G4 A4 G4 D4", [0, 4, 6, 8, 9, 12, 13, 14, 15, 16])
CN9 = L(CNT2, "こ こ の つ こ こ か ら つ い て お い で", "A4 A4 Bb4 A4 G4 A4 Bb4 A4 D5 D5 Eb5 D5 Bb4 A4", E8 + [16, 18, 20, 22, 24, 26], {}, 4) + L(CNT2 + 2, "と お で と び ら が し ま り ま す", "D5 D5 D5 Eb5 D5 Bb4 A4 G4 A4 Bb4 A4 D4", EV, {}, 4)
CALLS = iyo(0) + iyo(PON2) + iyo(PON3) + iyo(PON4) + iyo(LONG, 10) + iyo(PON7)
def voices():
    V = {}; g = F_.sing(T, sCons=1.9, hCons=2.7); dn = lambda N, k: [(a, d, p - k, w, f) for a, d, p, w, f in N]; H1, H2, H3, H4 = hook(HOOK1), hook(HOOK2), hook(HOOK3, True), hook(BOTH, True); D1 = dance(DANCE); D2 = dance(BOTH)
    V["lead"] = g(CALLS + H1 + CN1 + H2 + CN5 + H3 + H4 + CN9 + D1, 2); big = H2 + H3 + H4; V["dl"], V["dr"] = g(big + H1[-24:], 3, glide=.06), g(big + H1[-24:], 4, "cute", glide=.035); V["low"] = g(dn(H1 + H3 + H4, 12), 5, "cool"); V["ghost"] = g(dn(CN5, 12), 8, "cool")
    low3 = {"A4": 5, "Bb4": 3, "D5": 4, "Eb5": 5, "G5": 4, "A5": 4, "G4": 5, "Eb4": 5, "D4": 0}; V["hs"] = g([(a, d, p - low3.get(next((n for n in low3 if round(N_(n)) == round(p)), "D4"), 4), w, f) for a, d, p, w, f in H3 + H4], 6, "cute")
    crowd = [(12, "cool", -.75, 11), (12, "soft", .75, 12), (0, "cute", -.4, 13), (0, "soft", .45, 14), (12, "clear", .1, 15)]; V["men"] = sum(pan(g(dn(D1 + D2, k), sd, kd, glide=.03 + .01 * i), p) for i, (k, kd, p, sd) in enumerate(crowd)); V["iyo"] = sum(pan(g(dn(CALLS[:3] + CALLS[6:9] + CALLS[12:15], k), 20 + i, kd), p) for i, (k, kd, p) in enumerate(((12, "cool", -.6), (12, "soft", .6), (5, "cool", 0))))
    sore = [e for b, q in ((DANCE + 1, 14), (DANCE + 3, 14.9), (DANCE + 5, 14.9), (HOOK2, 14), (HOOK2 + 3, 14), (HOOK2 + 4, 14)) for e in ((t(b, q) - .02, .1, N_("D5"), "そ", "0"), (t(b, q) + .1, .14, N_("G4"), "れ", "\\"))]; V["sore"] = pan(g(sore, 31, "cute"), -.7) + pan(g(dn(sore, 12), 32, "cool"), .7); V["ask"] = g([(t(LONG + 2, 0), .16, N_("A4"), "ぽ", "0"), (t(LONG + 2, 0) + .17, .22, N_("D5"), "ん", "/")], 40)
    w = lambda N, sd: g([(a, d, 60, l, "0") for a, d, p, l, f in N], sd, "soft", mode="whisper", sCons=2.0); V["wh"] = pan(w(CN1, 50), -.6) + pan(w(CN5, 51), .6); return V
# ==================== 音 ====================
def _set(k): return sorted(((f0of(mono(sf.read(p, dtype="float32", always_2d=True)[0])), p) for p in glob.glob(SRC + f"/vcsl/Chordophones/Zithers/Dan Tranh/Normal/*_{k}_1.wav")), key=lambda q: q[0])
DTF, DTM = _set("ff"), _set("mf")
@functools.lru_cache(None)
def _str(m, soft=False): f, p = min(DTM if soft else DTF, key=lambda q: abs(np.log2(q[0] / hz(m)))); x = sf.read(p, dtype="float32", always_2d=True)[0]; return norm(spd(st(x.mean(1))[:int(4 * SR)], hz(m) / f))
SLAP = eq(cut(smp("HDrumL_HitMuted_v3_rr1"), .05, 34), hp(240)); TE = eq(cut(smp("tabla_te1"), .03, 20), hp(700)); TE2 = eq(cut(smp("tabla_te2"), .03, 20), hp(700))
def shami(n, d=.3, how="d"):
    x = dec(_str(N_(n))[:int((d + .25) * SR)], {"d": .15, "u": .11, "h": .1}[how]); b = clip(eq(x, hp(700)), 16, .35); x = mixn(x, eq(b, bp(1400, 7500)) * .3)
    if how == "d": x = mixn(x, SLAP * .5, TE * .4)
    x = eq(x, hp(170), pk(620, 3, .9), pk(2300, 4, .8), lp(10500)); return fade(norm(clip(x, 5, .7)) * {"d": 1, "u": .55, "h": .5}[how], .2, 60)
def koto(n, sec=2.6): x = _str(N_(n), True)[:int(sec * SR)]; return fade(eq(x, hp(110), pk(2600, -2, .8), lp(8500)), .3, 900) * .8
def biwa(n, d, sd=0):      # ばちで かき鳴らす、歪んだ太い弦（5度の重ね。左右で別の音を使う）
    o = [mixn(dec(_str(N_(n) + k + dt, sd ^ j)[:int((d + .1) * SR)], .5), SLAP * .6) for j, (k, dt) in enumerate(((0, -.04), (7, .05), (12, .02)))]; x = clip(eq(mixn(*o), hp(110), pk(700, 3, .8)), 20, .55); return fade(eq(x, hp(120), pk(450, -3, .8), pk(1800, 3, .8), lp(6200, 3)) * .6, .4, 60)
def pon(big=1.0): u = t_(.55); f = 295 + 95 * (1 - np.exp(-u / .05)) - 25 * u; x = mixn(S2((osc(f) + .3 * osc(1.52 * f)) * np.exp(-u / .13)), eq(cut(smp("HDrumS_Hit_v3_rr1"), .12, 80), hp(300)) * .5, TE * .5); return fade(x * big, .2, 200)
KI = fade(mixn(eq(cut(smp("Claves1_Hit_v3"), .12, 80), hp(900)), eq(cut(smp("Woodblock"), .06, 40), hp(900)) * .5), .2, 60)
def taiko(): u = t_(.9); f = 52 + 90 * np.exp(-u / .012) + 18 * np.exp(-u / .06); return fade(clip(mixn(S2(osc(f) * np.exp(-u / .2)) * .9, eq(cut(smp("BDrumNew_hit_v7_rr1"), .7, 500), lp(2600)) * .6, eq(cut(smp("HDrumL_Hit_v3_rr1"), .3, 200), hp(120)) * .4), 5, .7), .2, 300)
def rim(): u = t_(.2); return fade(tin(clip(punch(mixn(eq(cut(smp("Woodblock"), .1, 70), hp(400)) * .6, eq(cut(smp("sn_dub"), .16, 90), hp(280), pk(4200, 3, .8)) * .8, S2(osc(210 + 70 * np.exp(-u / .008)) * np.exp(-u / .04)) * .4), 5, 0), 5, .6), .14, 1.5, .09)[:int(.24 * SR)], .2, 90)
def kick(): u = t_(.2); f = 54 + 170 * np.exp(-u / .006) + 26 * np.exp(-u / .025); return fade(clip(mixn(S2(osc(f) * np.exp(-np.maximum(0, u - .03) / .055)), eq(cut(smp("bd_tek"), .03, 18), hp(1200)) * .3), 5, .65), .2, 30)
def shime(k=0): x = semi(eq(cut(smp("HDrumS_Hit_v3_rr1" if k == 0 else "HDrumS_HitMuted_v3_rr1"), .13, 80), hp(260)), 7); return fade(clip(mixn(x, TE2 * .6), 4, .7), .2, 50)
TAIKO, RIM, KICK, SH0, SH1 = taiko(), rim(), kick(), shime(0), shime(1); HAT = [fade(eq(cut(smp(n), .045, 30), hp(6500, 3)), .3, 14) for n in ("hat_zap", "hat_noiz", "hat_raw")]; CHIN = fade(eq(cut(smp("elec_bell"), .8, 600), hp(1800)), .3, 500); CR = fade(eq(cut(smp("drum_splash_hard"), 1.9, 1200), hp(600)), .3, 900)
_k = smp("BrakeDrum1_YarnM_v2_rr1"); KON = fade(eq(cut(spd(_k, hz(N_("D6")) / f0of(_k, 200, 3000)), .3, 220), hp(700)), .2, 160); _k = smp("Triangle1_HitFM_v1_rr1"); CHI = fade(eq(cut(_k, .09, 60), hp(1800)), .2, 50)
SUZU = fade(eq(cut(smp("SleighBell") if any("SleighBell" in p for p in neo._paths()) else smp("Tamb1_Hit_v2"), .5, 350), hp(2200)), 1, 300)
def deep(n, d, to=None, g=.09):
    u = t_(d); m = np.full(len(u), N_(n))
    if to is not None: m = m + (N_(to) - N_(n)) * np.clip((u - d * .5) / g, 0, 1)
    return fade(clip(S2(osc(hz(m + 9 * np.exp(-u / .011))) * np.exp(-u / 1.1)) * .95, 7, .85), 2, 40)
def drive(n, d): u = t_(d); f = hz(N_(n) + .5 * np.exp(-u / .01)); y = clip(S2(osc(f) + .3 * osc(2 * f) + .3 * saw(f)) * .8, 8, .7); return fade(eq(y, lp(1300)) + eq(y, bp(1300, 4200)) * .2, 2, 22)
def sho(ns, d):      # 笙のような、うすい光（ワイングラスの、ふちをなでた音）
    o = 0
    for i, n in enumerate(ns.split()): x = rec("Wine Glasses/Sustains", N_(n)); m = int(d * SR); x = np.tile(np.vstack([x[int(.4 * SR):int(2.4 * SR)], x[int(.4 * SR):int(2.4 * SR)][::-1]]), (m // int(4 * SR) + 1, 1))[:m]; o = o + pan(x, (-.8, .7, -.3, .4, .9, -.6)[i % 6]) * .4
    return fade(eq(o, hp(300)), 500, 700)
def otoshi(tr, x, a, z, v0, v1, p=0.0, d0=.36, k=.78):
    q, d = a, d0
    while q < z: u = (q - a) / (z - a); P(tr, x, q, v0 + (v1 - v0) * u, p); q += d; d = max(.045, d * k)
KT, KF = [], []
RF = {0: "D4d . D4u Eb4h | . D4d . A3d | Bb3d . A3u G3h | . A3d D4u .", 1: "D5d . Eb5h D5h | . Bb4d . A4d | G4d A4u . G4h | Eb4d . D4d .", 2: "D4d . D4u Eb4h | . D4d . A3d | Bb3d . D4u Eb4h | . G4d A4u .", 3: "Bb4d . A4h G4h | . A4d . G4d | Eb4d . D4d . | D4d D4u D4u D4u",
      4: "D5d D5u Eb5h D5h | A4d . D5d . | Bb4d A4h G4h . | A4d . D4d .", 5: "G4d G4u A4h G4h | Eb4d . D4d . | G4d . Bb4d A4h | G4d Eb4h D4d .", 6: "D5d . D5u Eb5h | D5d Bb4h A4d . | G5d . Eb5h D5h | Bb4d A4h D5d .", 7: "A4d A4u Bb4h A4h | G4d . Eb4d . | D4d D4u Eb4d D4u | G4d A4u Bb4d D5u"}
def riff(tr, bar, k, v=0.0, p=-.12, up=0):
    for i, c in enumerate(RF[k].replace("|", " ").split()):
        if c != ".": P(tr, shami(N_(c[:-1]) + up, .28, c[-1]), t(bar, i) + R.normal(0, .003), v + (0 if i % 8 in (0, 5) else -1.5) + R.normal(0, .5), p)
def trap(bar, k=(0, 6, 11), roll=(), v=0.0, h=True):
    for q in k: P("taiko", TAIKO, t(bar, q), v + (0 if q == 0 else -3)); KT.append(t(bar, q))
    P("rim", RIM, t(bar, 8), v)
    if h: [P("hat", HAT[i % 3], t(bar, i), v + (0, -7, -3, -6)[i % 4] + R.normal(0, .6), (-1) ** i * .35) for i in range(16) if i not in roll]
    for r in roll: [P("hat", HAT[j % 3], t(bar, r) + j * q16 / 3, v - 6 + j * 1.5, .3 - .2 * j) for j in range(3)]
def low(bar, ev, v=0.0, tr="deep"): [P(tr, deep(n, d * q16, *z), t(bar, q), v) for q, d, n, *z in ev]
BS = {1: ((0, 5.5, "D1"), (6, 4, "D1"), (11, 4.8, "D1", "Eb1")), 2: ((0, 5.5, "Eb1"), (6, 4, "D1"), (11, 4.8, "A0", "D1")), 3: ((0, 5.5, "D1"), (6, 4, "D1"), (11, 4.8, "D1", "G1")), 4: ((0, 5.5, "G1"), (6, 4, "Eb1"), (11, 4.8, "D1")), 5: ((0, 5.5, "Eb1"), (6, 4, "Eb1"), (11, 4.8, "Eb1", "G1")), 6: ((0, 5.5, "C1"), (6, 4, "C1"), (11, 4.8, "Eb1"))}
HB = (3, 1, 5, 4, 4, 5, 6, 3)      # 節の8小節の、低い音（ニ・ニ・変ホ・ト→ニ・ト・変ホ・ハ・ニ）
def fest(bar, n, k, v=0.0, last=False, kane=True):      # 祭り: 4つ打ち・締太鼓・鉦（コンチキチン）
    for q in (0, 4, 8, 12): P("kick", KICK, t(bar, q), v); KF.append(t(bar, q))
    [P("taiko2", TAIKO, t(bar, q), v + a) for q, a in (((0, 0), (3, -4), (6, -2), (10, -3)) if k % 2 == 0 else ((0, 0), (6, -3), (8, -2), (11, -4), (14, -2)))]; [P("rim2", RIM, t(bar, q), v + a) for q, a in ((4, 0), (12, 0))]
    [P("shime", SH0 if c == "X" else SH1, t(bar, i), v + {"X": 0, "x": -6, "o": -10}[c] + R.normal(0, .7), .3) for i, c in enumerate(("X.xoX.xoXoxoX.xo", "XoxoX.xoX.XoXoxX")[k % 2] if not last else "X.X.X.X.XXXXXXXX") if c != "."]
    if kane: [P("kane", KON if c == "K" else CHI, t(bar, i), v + (0 if c == "K" else -4) + R.normal(0, .6), -.35) for i, c in enumerate("K..kk.K.K..kk.k." if k % 2 == 0 else "K..kk.K.K.kkk.K.") if c != "."]
    [P("hat2", HAT[i % 3], t(bar, 2 + 4 * i), v, .25) for i in range(4)]; r = N_(n); [P("drive", drive(r + o, 1.75 * q16), t(bar, 2 * i), v + a) for i, (o, a) in enumerate(((0, 0), (0, -2), (12, -1), (0, -2), (0, 0), (0, -2), (12, -1), (10 if n != "G1" else 7, -1)))]
def rain(a, z, dens, v=0.0):      # 日傘に当たる雨
    n = int((t(z) - t(a)) * dens); [P("rain", semi(SH1, R.uniform(-3, 9)) * .7 if R.random() < .5 else TE2, R.uniform(t(a), t(z)), v + R.uniform(-14, 0), R.uniform(-.95, .95)) for _ in range(n)]
def arp(tr, bar, ns, qs, v=0.0): [P(tr, koto(n), t(bar, q) + R.normal(0, .004), v - .5 * (i % 3) + R.normal(0, .5), (-.35, 0, .35, .15)[i % 4]) for i, (n, q) in enumerate(zip(ns.split(), qs))]
def band():
    KT.clear(); KF.clear()
    # 0: 拍子木 →「いよーっ」→ ポン！ → 1〜4: 重い低音
    otoshi("ki", KI, t(0), t(0, 10), -10, 0, .1); P("pon", pon(), t(0, 12), 0, 0); P("chin", CHIN, t(1), 0, .3)
    for i in range(4): riff("sh_a", 1 + i, i); trap(1 + i, roll=((14,), (6, 15), (14,), (13, 14, 15))[i]); low(1 + i, BS[i + 1])
    # 5〜12: 節（重い低音の着物）
    P("chin", CHIN, t(HOOK1), 0, -.3); P("sho", sho("A4 D5 G5 A5 D6", 4 * 4 * s.b), t(HOOK1 + 4), -3)
    for i in range(8): b = HOOK1 + i; riff("sh_b", b, (0, 2, 0, 1, 5, 2, 0, 3)[i], 0 if i != 7 else 1); trap(b, k=((0, 6, 11), (0, 6, 10, 13))[i % 2] if i != 7 else (0, 6), roll=((14,), (6,), (14,), (15,), (6,), (14,), (7, 15), (13, 14, 15))[i]); low(b, BS[HB[i]])
    # 13: 遠くの「いよーっ」→ 小さなポン → 14〜21: 雨と、琴だけ。かぞえうた 1〜4
    otoshi("ki_s", KI, t(PON2, 1), t(PON2, 10), -12, -3, -.4, .4, .8); P("pon_s", pon(), t(PON2, 12), 0, .3); rain(PON2 + .75, CNT1 + 8, 15); rain(CNT1 + 4, CNT1 + 8, 12, -1)
    A8 = [0, 4, 6, 8, 12, 14]; [arp("koto", CNT1 + i, ns, A8 if i % 2 == 0 else [0, 3, 6, 10, 14], 0) for i, ns in enumerate(("D3 A3 D4 G4 A4 D5", "G3 D4 Bb4 A4 D5", "D3 A3 D4 Eb4 G4 A4", "Eb3 Bb3 G4 A4 D4", "G3 D4 G4 A4 Bb4 D5", "Eb3 Bb3 G4 Bb4 D5", "C3 G3 Eb4 G4 D5 Eb5", "D3 A3 D4 G4 A4"))]
    [P("heart", TAIKO, t(CNT1 + i, q), v) for i in range(8) for q, v in ((0, 0), (10, -5))]; [P("sho_s", sho(c, 4 * 4 * s.b), t(CNT1 + 4 * i), v) for i, (c, v) in enumerate((("D5 G5 A5 D6", -2), ("D5 G5 A5 Bb5 D6", 0)))]; [low(CNT1 + 4 + i, ((0, 14, n),), -2, "deep_s") for i, n in enumerate(("G1", "Eb1", "C1", "D1"))]; [P("chin_s", CHIN, t(CNT1 + i, 8), v, p) for i, v, p in ((1, 0, .5), (3, -2, -.5), (5, 0, .5), (7, 0, -.5))]
    # 22: 大ぜいの「いよーっ」→ 大きなポン → 23〜30: 踊り ／ 31〜38: 節（祭りの着物）
    otoshi("ki", KI, t(PON3), t(PON3, 10), -8, 1, .1, .3); [P("taiko2", TAIKO, t(PON3, q), v) for q, v in ((0, -8), (4, -6), (7, -4), (9, -3))]; P("pon", pon(1.3), t(PON3, 12), 1, 0); P("crash", CR, t(DANCE), 0, .3)
    for i in range(8): b = DANCE + i; fest(b, ("D1", "G1", "D1", "Eb1", "D1", "G1", "Eb1", "D1")[i], i, last=i == 7); riff("sh_c", b, (4, 5, 4, 7, 4, 5, 6, 7)[i], 0, -.15)
    P("crash", CR, t(HOOK2), -1, -.3)
    for i in range(8): b = HOOK2 + i; fest(b, ("D1", "D1", "Eb1", "G1", "G1", "Eb1", "C1", "D1")[i], i + 1, last=i == 7); riff("sh_d", b, (4, 0, 5, 1, 6, 5, 4, 7)[i], 0, -.15)
    # 39: ひくい「いよーっ」→ ポン → 40〜51: 行列（3つで歩く）。かぞえうた 5〜8
    otoshi("ki_s", KI, t(PON4, 1), t(PON4, 10), -12, -2, .4, .4, .8); P("pon_s", pon(), t(PON4, 12), 1, -.3); u3 = 16 / 3
    for i in range(12):
        b = WALTZ + i; P("heart", TAIKO, t(b), 1); [P("suzu", SUZU, t(b, u3 * k), -3 * (k == 2), (-.3, .4)[k - 1]) for k in (1, 2)]; P("heart", TAIKO, t(b, u3 * 2.5), -7) if i % 3 == 2 else None
        n = ("D1", "D1", "D1", "G1", "G1", "Eb1", "Bb0", "Eb1", "Eb1", "G1", "C1", "D1")[i]; low(b, ((0, 14, n),), 0, "deep_s"); arp("koto_w", b, {"D1": "D4 A4 D5 Eb5 D5 A4", "G1": "D4 G4 Bb4 D5 Bb4 G4", "Eb1": "Eb4 G4 Bb4 D5 Bb4 G4", "Bb0": "D4 F4 Bb4 D5 Bb4 F4", "C1": "Eb4 G4 C5 D5 C5 G4"}[n], [u3 * k / 2 for k in range(6)], 0)
    [P("sho_s", sho(c, 4 * 4 * s.b), t(WALTZ + 4 * i), 2) for i, c in enumerate(("A4 D5 G5 A5", "G4 D5 Eb5 G5 Bb5", "G4 C5 D5 G5 Bb5"))]; rain(WALTZ, WALTZ + 12, 6, -3)
    # 52〜54: とても長い「いよーーーっ」→ しん。「…ぽん？」→ しん → いちばん大きなポン！
    otoshi("ki", KI, t(LONG), t(LONG, 18), -10, 2, .1, .42, .84); [P("taiko2", TAIKO, t(LONG, q), v) for q, v in ((0, -9), (4, -8), (8, -6), (11, -5), (13, -4), (15, -3), (16.5, -2), (17.5, -1))]; P("pon", pon(1.6), t(LONG + 2, 12), 3, 0)
    # 55〜58: 重い低音＋祭り ／ 59〜66: 節（よぶ側に、かわる） ／ 67〜74: 節と踊りを、同時に
    P("crash", CR, t(RIFF2), 1, 0)
    for i in range(4): b = RIFF2 + i; riff("sh_a", b, i, 1, -.5); riff("sh_a2", b, i, 0, .55, 12); trap(b, roll=((14,), (6, 15), (14,), (13, 14, 15))[i]); low(b, BS[i + 1]); fest(b, "D1", i, -3) if False else None; [P("biwa", biwa(n, d * q16, k), t(b, q), 0, (-.8, .8)[k]) for q, d, n in ((0, 5.5, ("D2", "Eb2", "D2", "G2")[i]), (6, 4.5, ("D2", "D2", "D2", "Eb2")[i]), (11, 4.5, "D2")) for k in (0, 1)]; [P("kane", KON if c == "K" else CHI, t(b, j), -1 if c == "K" else -5, -.35) for j, c in enumerate("K..kk.K.K..kk.k.") if c != "."]
    for i in range(16):
        b = HOOK3 + i; k = i % 8; n = ("D1", "D1", "Eb1", "G1", "G1", "Eb1", "C1", "D1")[k]
        if i == 8: P("crash", CR, t(b), 0, .3)
        if i < 8: trap(b, k=((0, 6, 11), (0, 6, 10, 13))[i % 2], roll=((14,), (6,), (14,), (15,), (6,), (14,), (7, 15), (13, 14, 15))[k]); low(b, BS[HB[k]]); [P("shime", SH0 if c == "X" else SH1, t(b, j), {"X": -2, "x": -8, "o": -12}[c], .3) for j, c in enumerate("X.xoX.xoXoxoX.xo") if c != "."]
        else: fest(b, n, i, last=i == 15)
        riff("sh_e", b, (0, 2, 5, 1, 6, 5, 4, 7)[k], 0, -.45); [P("biwa", biwa(n[:-1] + str(int(n[-1]) + 1), 7.5 * q16, j), t(b, q), -2, (-.8, .8)[j]) for q in (0, 8) for j in (0, 1)]
        if k % 4 == 0: P("sho", sho(("A4 D5 G5 A5 D6", "G4 D5 G5 Bb5 D6")[k // 4], 4 * 4 * s.b), t(b), 0)
    # 75: ぜんぶ止まる → 76〜79: 雨の中で、かぞえうた 9・10 → 80: いよーっ → ポン
    P("taiko", TAIKO, t(STOP), 1); P("crash", CR, t(STOP), 0, 0); low(STOP, ((0, 12, "D1"),)); riff_end = [P("biwa", biwa("D2", 12 * q16, j), t(STOP), 0, (-.8, .8)[j]) for j in (0, 1)]; rain(STOP + .3, PON7 + 1.2, 13, 0); [arp("koto", CNT2 + i, ns, [0, 4, 8, 14], 0) for i, ns in enumerate(("D3 A3 D4 A4", "G3 D4 A4 Bb4", "Eb3 Bb3 G4 A4", "D3 A3 D4 D5"))]
    otoshi("ki_s", KI, t(PON7, 1), t(PON7, 10), -12, -2, -.3, .4, .8); P("pon", pon(), t(PON7 + 1, 0), -1, 0)
# ==================== まぜる ====================
VLV = -12.8; DLV = {}; TONE = [pk(300, -1, .8), hs(9000, 1.0)]
rv = lambda x, a, sec, **k: x + hall(x, sec, **k)[:s.n] * a
LV = {"taiko": -17, "rim": -22.5, "hat": -31.5, "deep": -16.5, "sh_a": -15.5, "sh_a2": -20, "sh_b": -20, "ki": -23, "ki_s": -29, "pon": -16.5, "pon_s": -23, "chin": -33, "chin_s": -33, "sho": -29, "sho_s": -29, "koto": -20.5, "koto_w": -21.5, "rain": -34, "heart": -23, "deep_s": -21.5, "kick": -18, "taiko2": -21.5, "rim2": -23, "shime": -24, "kane": -28.5, "hat2": -33, "drive": -18, "sh_c": -17.5, "sh_d": -19.5, "sh_e": -20, "suzu": -31, "crash": -28, "biwa": -20.5}
SH = lambda x: rv(ott(x, .3), .1, 1.2, lo=350)
def mixdown(V, out, log=print):
    kt, kf = sorted(KT), sorted(KF); D_ = lambda x, a=.5, k=None: s.duck(x, sorted(kt + kf) if k is None else k, a, .02, .09)
    FX = {"rim": lambda x: rv(x, .1, 1.0, lo=400), "rim2": lambda x: rv(x, .12, 1.2, lo=400), "hat": lambda x: rv(x, .05, .6), "deep": lambda x: D_(body(x, 1.1, 60, 260, 110), .6, kt), "deep_s": lambda x: body(x, 1.0, 60, 240, 110), "drive": lambda x: D_(body(x, .9), .8, kf), "ki": lambda x: rv(x, .18, 1.6, lo=500), "ki_s": lambda x: far(x, .55, 2.4)[:s.n], "pon": lambda x: rv(x, .16, 1.8, lo=250), "pon_s": lambda x: rv(x, .35, 2.4, lo=250), "chin": lambda x: rv(x, .3, 2.4, lo=1200), "chin_s": lambda x: rv(x, .4, 2.8, lo=1200), "sho": lambda x: D_(rv(x, .4, 3.0, lo=400), .4), "sho_s": lambda x: rv(x, .5, 3.4, lo=400), "koto": lambda x: rv(x, .2, 2.4, lo=260), "koto_w": lambda x: rv(x, .24, 2.6, lo=260), "rain": lambda x: rv(eq(x, hp(700), lp(7000)), .25, 1.8, lo=700), "heart": lambda x: rv(eq(x, lp(900)), .1, 2.0, lo=120), "taiko2": lambda x: rv(x, .1, 1.4, lo=150), "shime": lambda x: rv(x, .1, 1.0, lo=500), "kane": lambda x: rv(x, .14, 1.4, lo=900), "suzu": lambda x: rv(x, .3, 2.4, lo=1500), "crash": lambda x: rv(x, .15, 1.8), "biwa": lambda x: D_(rv(x, .06, 1.0, lo=350), .45), **{k: SH for k in ("sh_a", "sh_a2", "sh_b", "sh_c", "sh_d", "sh_e")}}
    KEEP = {"taiko": "dr", "rim": "dr", "kick": "dr", "rim2": "dr", "taiko2": "dr", "deep": "lo", "drive": "lo", "deep_s": "lo", "pon": "pn", "pon_s": "pn", "heart": "lo"}; G = F_.tracks(LV, FX, {}, lambda k: KEEP.get(k, "mus"), DLV)
    veq = lambda x, h=115: eq(st(x), hp(h), pk(2700, -2, .7), hs(5500, -1.5)); fx = lambda k, L_, p=0.0, h=230, d=4: pan(F_.lv("v_" + k, veq(vox(V[k], d, .4), h), L_), p)
    ld = F_.lv("v_lead", veq(vox(V["lead"], 4)), VLV); vo = ld + fx("dl", -22, -.9) + fx("dr", -22, .9) + fx("low", -23, 0, 130) + fx("ghost", -21, 0, 110) + fx("hs", -22, .2) + fx("men", -18, 0, 130) + fx("iyo", -17, 0, 110) + fx("sore", -21, 0, 150) + fx("ask", -17, 0, 120) + F_.lv("v_wh", eq(st(V["wh"]), hp(500)), -27); near = s.ramp([(0, 0), (t(PON2), 0), (t(CNT1), 3), (t(PON3) - .05, 3), (t(PON3), 0), (t(PON4), 2), (t(WALTZ), 5), (t(LONG) - .05, 5), (t(LONG), 0), (t(CNT2) - .05, 0), (t(CNT2), 3), (s.full, 3)]); vo = vo + hall(vo, 1.7, 22, 420, 7500)[:s.n] * .06 * near
    e = np.clip((20 * np.log10(envf(vo, 5, 140) + 1e-6) + 34) / 14, 0, 1); mus = G["mus"]; mid = eq(mus, bp(750, 5200, 1)); mus = mus - mid * (1 - dB(-4.5 * e))[:, None].astype(F); mx = clip(G["dr"], 1.0, .6) + G["lo"] + G["pn"] + mus
    F_.loud(vo, mx, ((5, 9), (9, 13), (14, 18), (18, 22), (23, 31), (31, 39), (40, 46), (46, 52), (59, 67), (67, 75), (76, 80)), log); y = F_.finish(mx + vo, out, TONE, 900, log); return y, vo
if __name__ == "__main__" and "mix" in sys.argv:
    import time; t0 = time.time(); V = voices(); print("歌", round(time.time() - t0), "秒", flush=True); band(); print("音の種類", len(s.T), round(time.time() - t0), "秒", flush=True); y, vo = mixdown(V, sys.argv[sys.argv.index("mix") + 1]); print("長さ", round(len(y) / SR, 1), "秒", round(time.time() - t0), "秒")
