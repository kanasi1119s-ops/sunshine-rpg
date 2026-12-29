#!/usr/bin/env python3
# nd-02「Stay Red」（仮）— 重音テト（クリア）。歩く速さ 108 → 走る速さ 162・ト長調（いちばん低い音を、信号機の電気の音と同じ 50ヘルツに合わせる）
# 世界: 交差点の信号機が、毎晩通るきみに恋をした。きみを見ると、赤くなってしまう。だから、きみは、いつも、わたしの前で止まる
# 決まり（曲のしくみ）:
#   1. 太鼓は、ぜんぶ「きみのくつ音」（かかと＝低い太鼓・くつ底＝スネア・かばんの鍵＝細かい音）。きみが止まると、太鼓も止まる
#   2. 和音は、3つだけ。青（広くて明るい）・黄（落ち着かない）・赤（ほおが熱くなる）。どの色でも、ト と ニ の音は同じ。下の色だけが変わる
#   3. 「とまれ」と歌うと、音楽が、ほんとうに止まる。さいごの「すすめ」では、もう止まらない。歩く速さ（1分に108歩）が、走る速さ（ちょうど1.5倍の162歩）になる
#   4. さいごは、自分から青になる。街じゅうの信号が、手前から遠くへ、海まで、じゅんばんに青になる
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools/neo"))
from voice import *
import neo
W = "/tmp/nd2"; os.makedirs(W, exist_ok=True); RUN = 21      # 21小節めから、走る速さ
class Street(Song):
    def t(s, bar, step=0.0): p = bar * 4 + step / 4; r = RUN * 4; return s.head + (min(p, r) * 60 / 108 + max(0, p - r) * 60 / 162)
s = Street(108, 0); s.n = int((s.t(31) + .4) * SR); T = Teto(); R = np.random.default_rng(12); TOT = s.n / SR; q16 = 60 / 108 / 4; qr = 60 / 162 / 4
TUNE = 12 * np.log2(50 / hz(31))      # ト（G1）を、ちょうど 50ヘルツに
N_ = lambda n: float(n2m(n) if isinstance(n, str) else n) + (TUNE if isinstance(n, str) else 0)
t_ = lambda sec: np.arange(int(sec * SR)) / SR
osc = lambda f, ph=0.0: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, np.shape(f))) / SR + ph)
nz = lambda sec, seed=1: np.random.default_rng(seed).standard_normal((int(sec * SR), 2)).astype(F)
# ==================== 歌 ====================
def L(bar, items): return [(s.t(bar, a), (s.t(bar, a + d) - s.t(bar, a)) * .97, N_(p), w, (f[0] if f else "")) for a, d, p, w, *f in items]
VERSE = L(2, [(0, 1.8, "D4", "よ"), (2, 1, "G4", "る"), (3, 2, "G4", "の"), (6, 1, "B4", "ど"), (7, 1, "B4", "ま"), (8, 1.8, "B4", "ん"), (10, 2, "B4", "な"), (12, 3, "G4", "か")]) + L(3, [(0, 2, "D5", "ま"), (2, 1, "D5", "ば"), (3, 1, "D5", "た"), (4, 3, "A4", "き"), (8, 2, "E5", "し", "/"), (10, 2, "B4", "て"), (12, 3, "A4", "る")]) \
      + L(4, [(0, 1.8, "D4", "へっ"), (2, 1, "G4", "ど"), (3, 1, "G4", "ら"), (4, 2, "G4", "い"), (6, 1, "B4", "と"), (7, 2, "B4", "の"), (10, 2, "E5", "か"), (12, 2, "E5", "わ"), (14, 1.8, "D5", "を")]) + L(5, [(0, 2, "B4", "み"), (2, 1, "B4", "お"), (3, 1, "B4", "ろ"), (4, 2, "G4", "し"), (6, 5, "D5", "て", "~")])
YEL = L(6, [(0, 2, "A4", "き"), (2, 2, "D5", "こ"), (4, 2, "D5", "え"), (6, 1.8, "C5", "る"), (8, 2, "A4", "き"), (10, 2, "E5", "こ"), (12, 2, "E5", "え"), (14, 1.8, "D5", "る")]) + L(7, [(0, 2, "D5", "き"), (2, 2, "D5", "み"), (4, 2, "E5", "の"), (6, 2, "F#5", "く"), (8, 2, "F#5", "つ"), (10, 1, "E5", "の"), (11, 1, "F#5", "お"), (12, 2.6, "A5", "と", "\\")])
def tom(b, x, y, w="と ま れ"): a_, b_, c_ = w.split(); return L(b, [(0, 1.5, "G4", a_, "!"), (1.6, 2.4, x, b_, "!"), (4, 1.7, "D5", c_, "!"), (8, 1.5, "G4", a_, "!"), (9.6, 2.4, y, b_, "!"), (12, 1.7, "D5", c_, "!")])
CHO = tom(8, "D5", "Eb5") + L(9, [(0, 2, "B4", "と"), (2, 1, "B4", "け"), (3, 1, "A4", "い"), (4, 2.6, "G4", "も"), (7, 1, "A4", "ほ"), (8, 2, "B4", "し"), (10, 2.6, "D5", "も"), (13, 1, "E5", "ぜ"), (14, 1, "E5", "ん"), (15, .95, "D5", "ぶ")]) \
    + tom(10, "D5", "F5") + L(11, [(0, 2, "B4", "よ"), (2, 2, "D5", "あ"), (4, 1, "D5", "け"), (5, 2.6, "E5", "の"), (8, 2, "G5", "そ", "/"), (10, 2, "F#5", "ら"), (12, 3, "D5", "も", "\\")]) \
    + L(12, [(0, 2, "G5", "あ"), (2, 2, "F5", "か"), (4, 3, "D5", "の"), (8, 2, "Eb5", "ま"), (10, 2, "D5", "ま"), (12, 3.5, "Bb4", "で")]) + L(13, [(0, 2, "D5", "い"), (2, 2, "E5", "さ"), (4, 4, "D5", "せ"), (8, 6, "B4", "て", "~")]) \
    + L(14, [(0, 2, "A4", "あ"), (2, 2, "D5", "と"), (4, 2, "D5", "す"), (6, 2, "E5", "こ"), (8, 4, "D5", "し", "\\")]) + L(15, [(0, 2, "A4", "あ"), (2, 2, "D5", "と"), (4, 2, "E5", "す"), (6, 2, "F#5", "こ"), (8, 2, "G5", "し"), (10, 2, "F#5", "だ"), (12, 3, "A5", "け", "/")])
HUSH = L(16, [(1, 2, "Bb4", "ご"), (3, 1, "Bb4", "め"), (4, 1, "Bb4", "ん"), (5, 2.6, "G4", "ね", "\\"), (9, 2, "F4", "ま"), (11, 3.6, "G4", "た")]) + L(17, [(0, 2, "Bb4", "あ"), (2, 2, "D5", "か"), (4, 2, "Eb5", "く"), (6, 2, "F5", "なっ"), (8, 2, "Eb5", "ちゃっ"), (10, 5, "D5", "た", "~")]) \
     + L(18, [(0, 1, "G4", "き"), (1, 1, "G4", "み"), (2, 2, "G4", "が"), (4, 1, "Bb4", "く"), (5, 1, "Bb4", "る"), (6, 1.8, "A4", "と"), (8, 2, "Bb4", "い"), (10, 2, "D5", "つ"), (12, 3, "C5", "も", "\\")]) \
     + L(19, [(0, 2, "D5", "で"), (2, 2, "B4", "も"), (5, 1, "A4", "き"), (6, 1, "A4", "み"), (7, 1, "B4", "が"), (8, 2, "D5", "は"), (10, 1, "D5", "し"), (11, 1, "E5", "る"), (12, 1, "D5", "な"), (13, 2.8, "B4", "ら")])
ANN = "し ん ご お が あ お に な り ま し た".split()      # 信号の声「信号が 青に なりました」
ANNS = L(20, [(i * .92 + (0 if i < 5 else .5) + (0 if i < 8 else .5), .9, ("D4", "G4", "G4", "G4", "G4", "D4", "G4", "G4", "G4", "G4", "B4", "B4", "G4")[i], w, "0") for i, w in enumerate(ANN)])
SUS = L(21, [(0, 4, "G4", "す"), (4, 4, "D5", "す", "!"), (8, 7, "G5", "め", "!")]) + L(22, [(0, 4, "G4", "す"), (4, 4, "D5", "す", "!"), (8, 7, "A5", "め", "!")]) + L(23, [(0, 2, "G5", "う"), (2, 2, "F#5", "み"), (4, 2, "E5", "ま"), (6, 4, "D5", "で"), (12, 2, "E5", "ぜ"), (14, 2, "E5", "ん")]) + L(24, [(0, 7, "G5", "ぶ", "/")]) \
    + L(25, [(0, 4, "A5", "あ"), (4, 4, "G5", "お"), (8, 6, "E5", "に")]) + L(26, [(0, 3, "G5", "す"), (3, 3, "A5", "る"), (6, 2, "G5", "か"), (8, 20, "D5", "ら")])
BYE = L(29, [(4, 3, "D5", "いっ"), (7, 2, "B4", "て"), (9, 2, "A4", "らっ"), (11, 3, "B4", "しゃ"), (14, 14, "G4", "い")])
def voices(show=False):
    V = {}; g = lambda N, seed=1, kind=os.environ.get("VK", "clear"), **o: st(T.sing(N, TOT, kind, seed=seed, **o))
    V["lead"] = g(VERSE + YEL + CHO + HUSH + SUS + BYE, 2); V["dl"] = g(CHO + SUS, 3, glide=.06); V["dr"] = g(CHO + SUS, 4, glide=.035); V["wh"] = g(VERSE + YEL, 5, "soft", mode="whisper"); V["ann"] = g(ANNS, 6, "cute", mode="robot"); V["ann2"] = g([(a, d, p + 7, w, f) for a, d, p, w, f in ANNS], 7, "cute", mode="robot")
    U = {n: N_(n) for n in ("G4", "D5", "Eb5", "F5", "B4", "A4", "E5", "G5", "F#5", "Bb4", "A5")}; lo = {"D5": "B4", "Eb5": "Bb4", "F5": "Bb4", "B4": "G4", "A4": "F#4", "E5": "B4", "G5": "D5", "F#5": "D5", "Bb4": "G4", "A5": "D5", "G4": "D4"}; nm = {round(v, 3): k for k, v in U.items()}
    V["hs"] = g([(a, d, N_(lo[nm[round(p, 3)]]), w, "") for a, d, p, w, _ in CHO + SUS], 8)
    if show: b = lambda a, z, k="lead": words(V[k], max(0, s.t(a) - .25), s.t(z)); print("声だけ:", b(2, 4), "|", b(4, 6), "|", b(6, 8), "|", b(8, 10), "|", b(10, 12), "|", b(12, 14), "|", b(14, 16), "|", b(16, 18), "|", b(18, 20), "|", b(20, 21, "ann"), "|", b(21, 25), "|", b(25, 28), "|", b(29, 31))
    return V

# ==================== 音 ====================
K = {}
def sound(f): K[f.__name__] = f(); return f
@sound
def heel():      # きみの、くつのかかと（低い太鼓）
    u = t_(.26); f = 50 + 118 * np.exp(-u / .009) + 26 * np.exp(-u / .036); b = osc(f) * np.exp(-np.maximum(0, u - .04) / .075); a = eq(cut(smp("Cajon_hit1_fff_rr1"), .11, 80), lp(900)); c = eq(cut(semi(smp("wood_click_ff"), 3), .03, 20), hp(1700)); return fade(clip(mixn(st(b.astype(F)) * .95, a * .3, c * .22), 6, .55), .2, 28)
@sound
def sole():      # くつ底が、道をこする「ザッ」（スネアのかわり）
    u = t_(.19); b = osc(184 + 80 * np.exp(-u / .008)) * np.exp(-u / .035); a = eq(cut(smp("Mid_Shaker_Slap_rr1"), .12, 80), hp(700)); n = eq(nz(.19, 4), bp(900, 9000)) * (np.exp(-u / .038) + .5 * np.exp(-((u - .045) / .016) ** 2))[:, None].astype(F); d = eq(cut(smp("sn_dub"), .12, 80), hp(200)); return fade(tin(clip(punch(mixn(st(b.astype(F)) * .5, a * .45, n * .2, d * .55), 4, 0), 5, .55), .12, 1.4, .08)[:int(.26 * SR)], .2, 70)
GR = [fade(eq(cut(smp(n), .06, 38), hp(2500, 3), lp(11000)), .5, 14) for n in ("Mid_ShakerLowFaster_Down_rr1", "Mid_ShakerLowFaster_Up_rr2", "Mid_ShakerHighFaster_Down_rr2")]; K["grit"] = GR[0]      # 小石
KY = [fade(eq(mixn(cut(semi(smp(a), k), .11, 80) * .7, cut(semi(smp("sleighbell2_hit_2"), k), .05, 34) * .3), hp(5000, 3)), .3, 40) for a, k in (("Triangle3_HitM_v1_rr1", 5), ("Triangle6_HitM_v1_rr1", 2), ("Triangle3_HitM_v2_rr2", 7), ("Triangle6_HitM_v2_rr1", 4))]; K["keys"] = KY[0]      # かばんの鍵
@sound
def relay():     # 色が変わる「カチッ」
    a = cut(smp("elec_tick"), .03, 20); b = eq(cut(semi(smp("wood_click3_vl2"), 9), .03, 20), hp(1500)); o = np.zeros((int(.14 * SR), 2), F); o[:len(b)] += b * .9; i = int(.034 * SR); o[i:i + len(a)] += a * .6; u = t_(.05); o[:len(u)] += st((osc(420 + 0 * u) * np.exp(-u / .009)).astype(F)) * .35; return fade(o, .2, 30)
def hum(sec, v=1.0):      # 信号機の、電気の音（50ヘルツ）
    u = t_(sec); o = sum(a * np.sin(2 * np.pi * 50 * k * u + k) for k, a in ((1, .5), (2, 1), (3, .35), (4, .5), (6, .3), (8, .16), (10, .1), (12, .12), (16, .06), (20, .04))); return fade(st((o * (.8 + .2 * np.sin(2 * np.pi * .43 * u))).astype(F)) * .3, 900, 900) * v
def bassn(n, d, n1=None, v=1.0):      # 電気の音から作った低音。はじけて、すぐ丸くなる
    u = t_(d); a, b = N_(n), N_(n1 if n1 is not None else n); f = hz(a + (b - a) * np.clip((u - d * .55) / .05, 0, 1)); ph = np.cumsum(f) / SR; x = np.sin(2 * np.pi * ph) + .55 * np.sin(4 * np.pi * ph + .4) + .35 * np.sin(6 * np.pi * ph) + .2 * np.sin(8 * np.pi * ph + 1) + .15 * np.sin(12 * np.pi * ph); y = sweep(clip(st(x.astype(F)) * .5, 8, .8, asym=.08), 260 + 2400 * np.exp(-u / .05), "lp", 1.0); return fade(y + st((np.sin(2 * np.pi * ph) * .35).astype(F)), 2, 22) * v
def chirp(n, up=False, sec=.3, v=1.0):      # 信号の声「ピヨ」。高すぎない、丸い音
    u = t_(sec); g = 5 * np.exp(-u / .018) * (-1 if up else 1); f = hz(N_(n) + g); x = osc(f) + .18 * osc(2 * f) + .06 * osc(3.01 * f); return fade(st((x * (np.exp(-u / .07) + .15 * np.exp(-u / .2))).astype(F)), 1.5, 80) * .7 * v
def wire(n, sec=.32, v=1.0):      # 電線をはじく音
    u = t_(sec); f = hz(N_(n) + .5 * np.exp(-u / .012)); ph = np.cumsum(f) / SR; o = np.zeros((len(u), 2)); r = np.random.default_rng(int(N_(n) * 9))
    for k in range(1, 13):
        a = np.sin(np.pi * k * .23) / k ** .95; d = .22 / (1 + .3 * k); m = np.sqrt(1 + .0009 * k * k)
        for c in (0, 1): o[:, c] += a * np.sin(2 * np.pi * ph * k * m * (1 + (c - .5) * .0012) + r.uniform(0, 6)) * np.exp(-u / d)
    return fade(clip((o / np.abs(o).max()).astype(F), 4, .85), .3, 60) * v
def car(sec=2.4, p=1, seed=1):      # 車が、目の前を通りすぎる
    u = t_(sec); x = (u / sec - .5) * 2; e = 1 / (1 + (x * 4.5) ** 2); n = nz(sec, seed); y = sweep(n, 500 + 5200 * e, "lp", .7) * e[:, None].astype(F); lo = st((osc(np.where(x < 0, 92, 82) - 4 * np.tanh(x * 6)) * e).astype(F)) * .5; q = np.tanh(x * 3) * p; g = np.stack([np.cos((q + 1) * np.pi / 4), np.sin((q + 1) * np.pi / 4)], 1).astype(F); return fade(eq(y, hp(180)) * .5 * g + lo * .3, 200, 200)
@sound
def tick(): return fade(eq(cut(smp("hat_tap"), .03, 20), hp(3000)), .2, 10)
@sound
def boom(): u = t_(1.2); f = 50 + 70 * np.exp(-u / .04); return fade(clip(mixn(st((osc(f) * np.exp(-u / .35)).astype(F)) * .8, eq(cut(semi(smp("BDrumNew_hit_v7_rr2"), -2), 1.0, 700), lp(800)) * .45), 4, .7), 1, 250)
COL = {"青": ("G1", ("G3", "B3", "D4", "A4")), "赤": ("Eb2", ("G3", "Bb3", "D4", "F4")), "黄": ("D2", ("A3", "D4", "G4", "C5"))}
if __name__ == "__main__" and "kit" in sys.argv: look({**K, "hum": hum(2.0), "bass": bassn("G1", .3), "bass2": bassn("G2", .3), "chirp": chirp("D6"), "wire": wire("D5"), "wire3": wire("G3"), "car": car()})
# ==================== 伴奏 ====================
KT = []
def band(V):
    KT.clear(); t = s.t; P = lambda *a, **k: s.put(*a, **k)
    A = st(T.sing([(.05, 3.6, "G4", "あ", "0")], 3.9, "soft", seed=36))[int(.4 * SR):int(3.4 * SR)]; Uu = st(T.sing([(.05, 3.6, "G4", "う", "0")], 3.9, "soft", seed=37))[int(.4 * SR):int(3.4 * SR)]
    def choir(ch, sec, src=None, a=60, z=300):
        o = 0; S0 = Uu if src is None else src
        for i, n in enumerate(ch): y = semi(S0, N_(n) - 67); L_ = int(sec * SR); y = np.tile(np.vstack([y, y[::-1]]), (L_ // (2 * len(y)) + 1, 1))[:L_]; o = o + pan(y, (-.85, .75, -.3, .4)[i % 4])
        return fade(o, a, z) * .5
    def saw(ch, sec, a0=7000, a1=1200):
        u = t_(sec); o = np.zeros((len(u), 2)); r = np.random.default_rng(7)
        for n in ch:
            for j in range(5): f = hz(N_(n) + r.uniform(-.08, .08)); p = (f * u + r.random()) % 1; q = r.uniform(-1, 1); w = 2 * p - 1; o[:, 0] += w * np.cos((q + 1) * np.pi / 4); o[:, 1] += w * np.sin((q + 1) * np.pi / 4)
        return sweep(eq((o / (len(ch) * 3)).astype(F), lp(13000), hp(170)), a1 + (a0 - a1) * np.exp(-u / .07), "lp", .8)
    stabs = lambda c, sec: fade(clip(saw(COL[c][1], sec) * .5 + choir(COL[c][1], sec, A, 4, 30) * 1.1, 3, .85), 2, 45)
    def heel_(b, q, v=0.0): P("heel", K["heel"], t(b, q), v); KT.append(t(b, q))
    sole_ = lambda b, q, v=0.0: P("sole", K["sole"], t(b, q), v)
    def small(b, ks=((2, 0), (6, -2), (10, 0), (14, -1), (7, -8), (15, -7)), gs=((1, -9), (3, -5), (5, -10), (9, -8), (11, -4), (13, -9), (15, -6)), lo=0, hi=16): [P("keys", KY[int(R.integers(4))], t(b, q) + R.normal(0, .003), v + R.normal(0, .8), .5) for q, v in ks if lo <= q < hi]; [P("grit", GR[int(R.integers(3))], t(b, q) + R.normal(0, .003), v + R.normal(0, .8), -.45) for q, v in gs if lo <= q < hi]
    bs = lambda b, ev, g=0.0: [P("bass", bassn(n, (t(b, q + d) - t(b, q)) * .98, n1), t(b, q), g + v) for q, d, n, n1, v in ev]
    RB = ((2, 1, "G1", None, 0), (3, 1.2, "G2", None, -2), (6, 1, "D2", None, -1), (7, 1.6, "F2", "G2", -2), (10, 1, "G1", None, 0), (11, 1.2, "G2", None, -2), (13, 1, "Bb1", None, -1), (14, 1.8, "B1", None, 0))
    kak = lambda b, q, c, v=0.0, p=.0: (P("chirp", chirp("B5" if c != "赤" else "Bb5"), t(b, q), v, p), P("chirp", chirp("G5", sec=.45), t(b, q + 2), v - 1, p))      # 横断歩道の、ふたつの音（青では長3度、赤では短3度）
    # ---- 0〜1小節: 夜の交差点。電気の音。遠くから、くつ音が近づいてくる
    P("hum", hum(t(6) - .1), 0, 0); P("relay", K["relay"], t(0, 0), 0, -.2); P("car", car(2.6, 1, 1), t(0, 2), 0); P("car", car(2.0, -1, 2), t(1, 10), -3)
    for i in range(8): d = 1 - i / 8; x = K["heel"] if i % 2 == 0 else K["sole"]; P("steps", far(eq(x, hp(60 + 120 * d)), .75 * d + .02, 1.6), t(0, i * 4), -13 * d ** .8 - 1, -.8 * d); (KT.append(t(0, i * 4)) if i % 2 == 0 and i > 3 else None)
    [P("keys", KY[i % 4], t(1, 2 + 4 * i), -9 + 2 * i, .4) for i in range(4)]; kak(0, 6, "青", 0, .35); kak(1, 6, "青", 0, .35); P("chirp", chirp("D6", True), t(1, 12), -2, -.4); P("chirp", chirp("D6", True), t(1, 13), -2, -.4); P("wire", wire("G3"), t(1, 14), 0, -.4); P("wire", wire("G4"), t(1, 15), 0, .4)
    # ---- 2〜5小節（青）: 歩く速さ。きみのくつ音が、そのまま太鼓
    for b in range(2, 6):
        heel_(b, 0); heel_(b, 8, -1); sole_(b, 4); sole_(b, 12); small(b); (heel_(b, 7, -5) if b % 2 else None); bs(b, RB if b != 5 else RB[:5]); [P("stab", stabs("青", d * q16), t(b, q), v) for q, d, v in ((3, 1.2, -4), (11, 1, -5))]
        kak(b, 14 if b % 2 == 0 else 9, "青", -3, .4)
        [P("wire", wire(n), t(b, q), v, p) for q, n, v, p in (((1, "G4", -4, -.5), (5, "D4", -5, .5), (9, "B4", -4, -.5), (13, "G4", -6, .5)) if b % 2 == 0 else ((5, "D5", -3, .5), (7, "G4", -5, -.5), (13, "A4", -4, .5), (15, "G5", -5, -.5)))]; P("glow", choir(COL["青"][1], 4 * s.b), t(b), -3)
    P("car", car(2.8, -1, 3), t(3, 4), -2); P("car", car(2.2, 1, 4), t(5, 2), -2)
    # ---- 6〜7小節（黄）: 足音で、わかる。落ち着かない
    P("relay", K["relay"], t(6), 2, 0); [P("glow", choir(COL["黄"][1], 4 * s.b), t(b), 1 + b - 6) for b in (6, 7)]
    for b in (6, 7):
        for q in ((0, 4, 8, 12) if b == 6 else (0, 4, 8, 10, 12)): heel_(b, q, -1)
        [P("tick", K["tick"], t(b, i), (-3, -9, -5, -8)[i % 4] + (b - 6) * 2, (-1) ** i * .5) for i in range(16)]; [sole_(b, q, v) for q, v in (((4, -4), (12, -3)) if b == 6 else ((4, -3), (8, -4), (12, -2)))]; small(b, gs=())
        bs(b, [(q, 1.6, "D2" if q % 8 < 4 else "A1", None, 0) for q in (2, 6, 10, 14)] if b == 6 else [(2, 1.6, "D2", None, 0), (6, 1.6, "A1", None, 0), (11, .9, "C2", None, 0), (13, 1.6, "D2", None, 0)])
        [P("wire", wire(n), t(b, q), v + (b - 6) * 1.5, p) for q, n, v, p in ((1, "D5", -4, -.6), (3, "A4", -5, .6), (5, "D5", -4, -.6), (7, "C5", -5, .6), (9, "E5", -4, -.6), (11, "A4", -5, .6), (13, "E5", -3, -.6), (15, "D5", -4, .6))]
    # ---- 8〜15小節（赤）: 「とまれ」で、ほんとうに止まる
    def red(b, bar4=False):      # 止まっている間: ほおが熱くなる和音と、「カチッ」だけ
        for a, z in ((4, 8), (12, 16)): P("relay", K["relay"], t(b, a), 0, (-.3 if a == 4 else .3)); P("blush", choir(COL["赤"][1], t(b, z) - t(b, a) - .01, None, 90, 60), t(b, a), 0); P("blush", st((np.sin(2 * np.pi * hz(N_("Eb3")) * t_(t(b, z) - t(b, a) - .01))).astype(F)) * .25 * fade(np.ones(int((t(b, z) - t(b, a) - .01) * SR), F), 120, 60)[:, None], t(b, a), 0)
        for o in (0, 8): heel_(b, o); bs(b, [(o + 1.2, 1.4, "G1", None, 0), (o + 2.7, 1.2, "D2", "Eb2", 0)]); [P("stab", stabs("青", 1.2 * q16), t(b, o + q), v) for q, v in ((-2, -2), (0, -4)) if b * 16 + o + q > 8 * 16]; small(b, ((3, -4),), ((3, -4),), 0, 4) if o == 0 else small(b, ((11, -4),), ((11, -4),), 8, 12)
    def go(b, c="青", g=0.0):      # 走る小節
        [heel_(b, q, v) for q, v in ((0, 0), (6, -2), (8, -1), (11, -3))]; [sole_(b, q, v) for q, v in ((4, 0), (12, 0), (15, -8))]; small(b)
        [P("stab", stabs(c, d * q16), t(b, q), v + g) for q, d, v in ((0, 1.6, 0), (3, 1.6, -1), (6, 1.2, -3), (10, 1.6, -1), (13, 1.2, -3))]; [P("wire", wire(n), t(b, q), v, p) for q, n, v, p in ((1, "G4", -5, -.7), (3, "G5", -3, .7), (5, "D5", -5, -.7), (7, "D4", -4, .7), (9, "B4", -5, -.7), (11, "B5", -3, .7), (13, "A4", -5, -.7), (14, "D5", -3, .7), (15, "G5", -4, -.7))]; P("glow", choir(COL[c][1], 4 * s.b, A), t(b), 0)
    red(8); go(9); bs(9, RB); red(10); go(11); bs(11, RB[:6]); bs(11, ((13, 1, "D2", None, 0), (14, 1.8, "Eb2", None, 0))); P("boom", K["boom"], t(9), -2); P("boom", K["boom"], t(11), -2); P("boom", K["boom"], t(12), -4)
    for b, c in ((12, "赤"), (13, "青"), (14, "黄"), (15, "黄")):
        P("relay", K["relay"], t(b), -2, (-.3, .3)[b % 2]) if b < 15 else None; P("glow", choir(COL[c][1], 4 * s.b if b < 15 else 15 * q16, A), t(b), 2.5); r = COL[c][0]
        if b < 14: [heel_(b, q, v) for q, v in ((0, 0), (7, -3), (10, -1))]; sole_(b, 8, 1); sole_(b, 15, -8); small(b); bs(b, ((1.2, 5.5, r, None, 0), (8.2, 1.6, r, None, -1), (11.2, 2, r, None, 0), (13.6, 2.2, "D2", None, 0))); [P("stab", stabs(c, d * q16), t(b, q), v - (4 if b == 12 and q == 0 else 0)) for q, d, v in ((0, 5, 0), (6, 1.5, -3), (10, 3, -1), (14, 1.5, -3))]
        else: [heel_(b, q, -1) for q in ((0, 4, 8, 12) if b == 14 else (0, 2, 4, 6, 8, 10, 12, 13, 14))]; [sole_(b, q, v) for q, v in (((4, -2), (12, -1)) if b == 14 else ((4, -2), (8, -2), (12, 0)))]; [P("tick", K["tick"], t(b, i), (-3, -8, -5, -7)[i % 4] + (b - 14) * 2.5, (-1) ** i * .5) for i in range(15)]; bs(b, [(q, 1.5, "D2", None, 0) for q in (2, 6, 10, 14) if q < 15 or b == 14] if b == 14 else [(q + .9, .9, "D2" if q < 8 else "A1", None, 0) for q in (0, 2, 4, 6, 8, 10, 12)]); [P("stab", stabs(c, 1.4 * q16), t(b, q), v + (b - 14) * 2) for q, v in ((3, -3), (7, -3), (11, -2), (14, -1)) if q < 15]
        [P("wire", wire(n), t(b, q), v, p) for q, n, v, p in {12: ((1, "G4", -4, -.7), (3, "D5", -4, .7), (6, "F5", -4, -.7), (10, "Bb4", -4, .7), (13, "D5", -4, -.7)), 13: ((1, "G4", -4, -.7), (3, "D5", -4, .7), (6, "B4", -4, -.7), (10, "A4", -4, .7), (13, "G5", -3, -.7), (15, "D5", -5, .7)), 14: tuple((q, ("D5", "A4", "E5", "A4")[(q // 2) % 4], -4, (-1) ** (q // 2) * .7) for q in range(1, 16, 2)), 15: tuple((q, ("D5", "G5", "E5", "A5")[q % 4], -5 + q * .2, (-1) ** q * .7) for q in range(0, 15))}[b]]
    # ---- 16〜19小節: 止まったまま。ふたりだけの、時間
    P("hum", hum(t(20) - t(15, 15)), t(15, 15.5), 1); P("blush", choir(COL["赤"][1], 12 * s.b, None, 200, 900), t(16), 1); P("blush", st((np.sin(2 * np.pi * hz(N_("Eb3")) * t_(12 * s.b))).astype(F)) * .22 * fade(np.ones(int(12 * s.b * SR), F), 300, 900)[:, None], t(16), 0); P("glow", choir(COL["黄"][1], 4 * s.b), t(19), -1)
    [P("wire", wire(n, 1.1), t(b, q), v, p) for b, q, n, v, p in ((16, 0, "Eb4", 0, -.4), (16, 8, "Bb4", -2, .4), (16, 14, "D5", -3, -.2), (17, 6, "G4", -2, .4), (17, 14, "F5", -3, -.4), (18, 0, "Eb4", 0, -.4), (18, 7, "Bb4", -3, .4), (18, 14, "G4", -3, 0), (19, 0, "D4", 0, -.4), (19, 4, "A4", -3, .4), (19, 14, "D5", -2, 0))]
    [P("keys", KY[int(R.integers(4))], t(b, q), v, .55) for b, q, v in ((16, 7, -3), (16, 7.7, -6), (17, 3, -8), (18, 5, -5), (18, 5.6, -7), (18, 6.4, -9))]; [P("heel", K["heel"], t(b, q), v) for b, q, v in ((19, 0, -6), (19, 8, -5))]; KT.extend([t(19, 0), t(19, 8)]); kak(18, 14, "赤", -5, .4); P("car", car(3.0, 1, 5), t(17, 2), -7)
    # ---- 20小節: 「信号が、青になりました」。走ってくる足音（3つで2拍 → そのまま、次の速さの1拍になる）
    tq = 4 * qr
    for i in range(6): d = 1 - i / 6; x = K["heel"] if i % 2 == 0 else K["sole"]; P("steps", far(eq(x, hp(60 + 100 * d)), .6 * d + .02, 1.4), t(20) + i * tq, -9 * d - 1, -.8 * d); P("tick", K["tick"], t(20) + i * tq, -2, .3); P("tick", K["tick"], t(20) + (i + .5) * tq, -7, -.3); P("keys", KY[i % 4], t(20) + (i + .5) * tq, -6 + i, .5)
    P("glow", choir(COL["黄"][1], 4 * s.b), t(20), -1); P("relay", K["relay"], t(20, 15.2), 5, 0)
    # ---- 21〜28小節（青・走る速さ）
    P("boom", K["boom"], t(21), 2); P("flash", eq(smp("windchimes_fastAsc1"), hp(2200))[:int(2.4 * SR)], t(21) - .25, 0, 0)
    prog = {21: "青", 22: "青", 23: "黄", 24: "青", 25: "黄", 26: "黄", 27: "青", 28: "青"}      # 25 は、はじめ赤だった（歌の ホ の音と、和音の 変ホ がぶつかっていた）
    for b, c in prog.items():
        r, ch = COL[c]; last = b == 28; n16 = 16 if not last else 8
        [heel_(b, q, 0) for q in (0, 4, 8, 12) if q < n16]; [sole_(b, q, v) for q, v in ((4, 0), (12, 0), (7, -9), (15, -8)) if q < n16]; [P("keys", KY[int(R.integers(4))], t(b, q), v + R.normal(0, .7), .5) for q, v in ((2, 0), (6, 0), (10, 0), (14, 0), (0, -6), (4, -6), (8, -6), (12, -6)) if q < n16]; [P("grit", GR[int(R.integers(3))], t(b, q), v + R.normal(0, .7), -.5) for q, v in ((1, -7), (3, -5), (5, -7), (7, -5), (9, -7), (11, -5), (13, -7), (15, -5)) if q < n16]; [P("jing", fade(eq(cut(smp("Tamb1_Hit_v1"), .12, 80), hp(4500, 3)), .3, 40), t(b, q), v, -.3) for q, v in ((4, 0), (12, 0), (2, -8), (6, -6), (10, -8), (14, -5)) if q < n16]
        bs(b, [(q, 1.7, k, None, 0) for q, k in ((2, r), (6, r), (10, r), (14, {"青": "D2", "赤": "F2", "黄": "A1"}[c])) if q < n16], 0)
        [P("stab", stabs(c, d * qr), t(b, q), v) for q, d, v in ((0, 3, 0), (6, 2.4, -1), (12, 2.6, -1)) if q < n16]; P("glow", choir(ch, (16 if not last else 8) * qr, A), t(b), 2)
        [P("wire", wire(n, .24), t(b, q), v, (-1) ** (q // 2) * .75) for q, n, v in [(q, {"青": ("G4", "D5", "G5", "B4", "D5", "A5", "B4", "G5"), "赤": ("G4", "D5", "F5", "Bb4", "D5", "G5", "Bb4", "F5"), "黄": ("A4", "D5", "G5", "C5", "D5", "A5", "C5", "G5")}[c][q // 2], -3 - 2 * (q % 4 == 0)) for q in range(0, n16, 2)]]
    for b, L_ in ((21, ((11, "D6"), (14, "B5"))), (22, ((12, "E6"), (14, "D6"))), (24, ((4, "D6"), (6, "B5"), (8, "G5"), (10, "A5"), (12, "B5"), (14, "D6"))), (25, ((14, "A5"),)), (26, ((8, "D6"), (12, "E6"))), (27, ((0, "D6"), (4, "B5"), (6, "D6"), (12, "B5"), (14, "G5")))): [P("chirp", chirp(n, sec=.35), t(b, q), 1, .3) for q, n in L_]
    # 街じゅうの信号が、手前から遠くへ、じゅんばんに青になる
    x = t(26, 8); g_ = .46
    for i in range(15): d = i / 14; P("line", far(mixn(K["relay"] * 1.0, np.concatenate([np.zeros((int(.03 * SR), 2), F), chirp(("G5", "B5", "D6")[i % 3], sec=.4) * .8])), .05 + .9 * d, 2.4), x, -1 - 7 * d, (-1) ** i * (.9 - .75 * d)); x += g_; g_ *= .87
    P("boom", K["boom"], t(28, 8), 0); KT.append(t(28, 8)); P("bass", bassn("G1", 1.2), t(28, 8), -1)
    # ---- 29〜30小節: いってらっしゃい。足音が、右のほうへ、遠ざかる
    P("hum", hum(t(31) - t(28, 8)), t(28, 8), 0); P("blush", choir(("G3", "B3", "D4", "G4"), 9 * tq, None, 300, 1500), t(28, 10), 0)
    for i in range(14): d = i / 13; P("steps", far(eq(K["heel"] if i % 2 == 0 else K["sole"], hp(70 + 200 * d)), .25 + .72 * d, 2.0), t(28, 12) + i * tq * .5, -7 - 15 * d, .3 + .6 * d)
    [P("wire", wire(n, 1.2), t(b, q), v, p) for b, q, n, v, p in ((29, 0, "G4", -2, -.3), (29, 14, "D5", -3, .3), (30, 6, "G5", -4, 0))]; P("relay", K["relay"], t(30, 14), 1, -.2)
def mixdown(V, out, log=print):
    t = s.t; X = {k: pad(st(v), s.n) for k, v in s.T.items() if np.abs(v).max() > 1e-6}
    def lv(x, L_): l = lufs(x); return x * dB(L_ - l) if l > -69 else x
    kt = sorted(KT); D_ = lambda x, a=.5, h=.02, r=.12: s.duck(x, kt, a, h, r); rv = lambda x, a, sec, **k: x + hall(x, sec, **k)[:s.n] * a
    LV = dict(heel=-17.5, sole=-19.5, grit=-35, keys=-31, relay=-29, hum=-37, bass=-18.5, chirp=-27.5, wire=-25.5, car=-34, glow=-28, blush=-23.5, stab=-24, tick=-33, boom=-24, steps=-22, flash=-32, jing=-33, line=-27)
    FX = {"bass": lambda x: D_(body(x, BODY), .9, .015, .05), "heel": lambda x: eq(x, pk(95, 4.5, .8)), "sole": lambda x: rv(x, .07, .8, lo=600), "keys": lambda x: rv(x, .16, 1.4), "relay": lambda x: rv(x, .25, 1.6, lo=500), "chirp": lambda x: rv(x, .3, 2.2, lo=600, hi=9000), "wire": lambda x: D_(rv(x, .16, 1.8, lo=500), .3), "car": lambda x: rv(x, .2, 1.8, lo=200), "glow": lambda x: D_(far(eq(x, hp(200)), .5, 3.4)[:s.n], .55, .02, .16), "blush": lambda x: rv(eq(x, hp(120)), .3, 2.6, lo=250), "stab": lambda x: D_(rv(ott(x, .3), .1, 1.1, lo=500), .4), "tick": lambda x: rv(x, .08, .8), "steps": lambda x: x, "flash": lambda x: rv(x, .5, 3.2, hi=13000), "jing": lambda x: rv(x, .12, 1.0), "line": lambda x: x}
    mp = lambda P_: s.ramp([(0, P_[0][1])] + [q for (a, v), (z, _) in zip(P_, P_[1:] + [(31, 0)]) for q in ((t(a) + (.002 if a else 0), v), (t(z) - .002, v))])
    M = {k: lv(pad(FX.get(k, lambda x: x)(x), s.n), LV.get(k, -26) + DLV.get(k, 0)) for k, x in X.items()}
    for k, P_ in {"blush": [(0, 0), (8, -7), (16, 4), (20, 0), (28, 4)], "bass": [(0, 0), (21, -4)], "stab": [(0, 0), (21, -1.5)], "wire": [(0, 0), (16, 4), (20, 0)], "keys": [(0, 0), (16, 4), (20, 0)], "hum": [(0, 7), (2, 0), (16, 3), (20, 0), (28, 3)], "steps": [(0, 8), (2, 0), (28, 5)], "car": [(0, 11), (2, 0)], "chirp": [(0, 8), (2, 0)], "relay": [(0, 3), (2, 0)], "heel": [(0, 0), (21, -1)], "sole": [(0, 0), (21, -1)], "glow": [(0, 0), (21, 1)]}.items(): M[k] = M[k] * mp(P_)
    ld = lv(eq(st(vox(V["lead"])), *VEQ), VLV); sd = {k: lv(eq(st(vox(V[k], 4, .4)), hp(230), hs(5000, 1.5)), -18) for k in ("dl", "dr")}; dbl = pan(sd["dl"], -.92) + pan(sd["dr"], .92); hs_ = lv(eq(st(vox(V["hs"], 2, .3)), hp(230)), -18); wh = lv(eq(st(V["wh"]), hp(1300)), -18)
    an = st(V["ann"]) + st(V["ann2"]) * .5; an = lv(eq(clip(eq(an / np.abs(an).max(), hp(480, 3), lp(3800, 3)), 9, .6), hp(400), lp(4600)), -13.5); an = an + hall(an, 1.7, 90, 400, 4000)[:s.n] * .16      # 街の、小さなスピーカー
    near = s.ramp([(0, 0), (t(16) - .05, 0), (t(16, 1), 3), (t(20), 3), (t(21), 0), (t(28), 0), (t(29), 5), (s.n / SR, 5)])
    vo = ld + dbl * dB(-6) + hs_ * dB(-6.5) + wh * dB(-13); vo += hall(ld + hs_ * .4, 2.0, 30, 420, 7500)[:s.n] * .07 * near + tin(ld, 1.0, 2.0, .12)[:s.n] * .03
    e = envf(vo, 5, 140); e = np.clip((20 * np.log10(e + 1e-6) + 34) / 14, 0, 1); keep = ("heel", "bass", "sole", "boom", "steps", "line", "relay", "blush", "hum"); mus = sum(M[k] for k in M if k not in keep); mid = eq(mus, bp(750, 5200, 1)); mus = mus - mid * (1 - dB(-4.0 * e))[:, None].astype(F); wd = pan(pad(warp(eq(mus, hp(500)), 5, .31, .6, 11), s.n), 0, 1.5) * np.array([1, -1], F); mus = mus + wd * .22
    mx = clip(M["heel"] + M["sole"], 1.5, .5) + M["bass"] + M["boom"] + mus
    pts = [(0, 0)]      # 「とまれ」＝ほんとうに止まる
    for b in (8, 10):
        for a, z in ((4, 8), (12, 16)): pts += [(t(b, a) - .004, 0), (t(b, a) + .012, -70), (t(b, z) - .004, -70), (t(b, z), 0)]
    pts += [(t(15, 15) - .004, 0), (t(15, 15) + .012, -60), (t(16) - .05, -60), (t(16), 0), (t(20, 15.3), 0), (t(20, 15.6), -40), (t(21) - .003, -40), (t(21), 0), (s.n / SR, 0)]; mx = mx * s.ramp(pts) + M["steps"] + M["line"] + M["relay"] + M["blush"] + M["hum"] + an
    [log(f"  歌−伴奏 {a_}-{z_}小節 {lufs(vo[int(t(a_) * SR):int(t(z_) * SR)]) - lufs(mx[int(t(a_) * SR):int(t(z_) * SR)]):.1f}dB") for a_, z_ in ((2, 6), (6, 8), (8, 12), (12, 16), (16, 20), (21, 25), (25, 28), (29, 31))]
    y = mx + vo; y = fade(y[:s.n], 1, 900); y = master(y, -13.5, tone=TONE, log=log, bal=LIKED, wide=-8.0); sf.write(out, y, SR, subtype="PCM_24"); return y, M, vo
BODY = 1.2; VLV = -12.2; VEQ = [pk(2700, -2.0, .7), hs(5500, -1.5)]; DLV = {}; TONE = [ls(95, -.5), pk(260, -1.0, .8), hs(9500, 1.0)]
if __name__ == "__main__" and "voice" in sys.argv: voices(True)
if __name__ == "__main__" and ("mix" in sys.argv or "abl" in sys.argv):
    import time; t0 = time.time(); V = voices(); band(V); print("音の種類", len(s.T) + 5, "作るのに", round(time.time() - t0), "秒")
    if "mix" in sys.argv: y, M, vo = mixdown(V, sys.argv[sys.argv.index("mix") + 1]); print("長さ", round(len(y) / SR, 1), "秒", round(time.time() - t0), "秒")
    if "abl" in sys.argv:
        y, M, vo = mixdown(V, W + "/x.flac", log=lambda *k: None)
        for r_ in sys.argv[sys.argv.index("abl") + 1:]: a, z = [int(v) for v in r_.split("-")]; ablate(M, vo, int(s.t(a) * SR), int(s.t(z) * SR), TONE, r_)
