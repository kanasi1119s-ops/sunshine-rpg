#!/usr/bin/env python3
# nd-01「Liar in Bloom」（仮・コンセプトから作り直し。はじめの仮の名前は「ダウト」）— 重音テト（キュート）。148・ニ長調（ただし、ニの和音は、いちばんさいごまで出てこない）
# 2026-12-29 5:06「1からってのはコンセプトから作り直して。」 → 題名も物語も捨てて、「どこにもない決まりで動く世界」から作る
# 世界: うそをつくと、花が咲いてしまう街。きみに「きらい」と言うたび、街が花だらけになる
# 決まり（曲のしくみ）:
#   1. 「きらい」1回につき、音が1つ咲く。咲いた音は、そのまま鳴りつづける。歌だけで始まって、サビの終わりには、20種類をこえる
#   2. 言葉の長さが、そのままリズム。きらい・きらい・きらい・だいきらい＝ 3・3・3・5・（休み2）。低い太鼓も、同じ 3・3・3・5・2
#   3. うその間は、帰る家の和音（ニ長調の主和音）を、一度も鳴らさない。「すき」で、はじめて鳴る
#   4. 「すき」の2つの音は、「きらい」の頭の2つ（き・ら）と、同じ音。3つめで、そっぽを向くのをやめただけ
#   5. ほんとうのことを言うと、花は、ぜんぶ散る。1輪めだけが、残る
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools/neo"))
from voice import *
import neo
BPM = 148; W = "/tmp/nd1"; os.makedirs(W, exist_ok=True); s = Song(BPM, 35, tail=1.9); q16 = s.b / 4; T = Teto(); R = np.random.default_rng(11); TOT = s.n / SR
N_ = lambda n: float(n2m(n) if isinstance(n, str) else n)
t_ = lambda sec: np.arange(int(sec * SR)) / SR
osc = lambda f, ph=0.0: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, np.shape(f))) / SR + ph)
nz = lambda sec, seed=1: np.random.default_rng(seed).standard_normal((int(sec * SR), 2)).astype(F)
# ==================== 歌 ====================
def L(bar, items, late=0.0): return [(s.t(bar, a) + late, d * q16 * .97, N_(p), w, (f[0] if f else "")) for a, d, p, w, *f in items]
def LP(bar, ws, ps, st_, fl={}, end=3):      # st_: 16分の番号。長さは、次の音まで（さいごは end）
    W_, P_ = ws.split(), ps.split(); assert len(W_) == len(P_) == len(st_), (ws, len(W_), len(P_), len(st_)); return L(bar, [(a, min((st_[i + 1] - a) if i + 1 < len(st_) else end, 3.2 if i + 1 < len(st_) else 99), p, w, fl.get(i, "")) for i, (w, p, a) in enumerate(zip(W_, P_, st_))])
G = [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26]      # 3・3・3・5
def hook(b): return LP(b, "き ら い き ら い き ら い だ い き ら い", "A4 D5 B4 A4 D5 B4 A4 E5 D5 A5 F#5 E5 D5 B4", G, {9: "!", 13: "\\"}, 3) + LP(b + 2, "ち が う ち が う ち が う す き じゃ な い", "A4 C#5 B4 A4 C#5 B4 A4 E5 C#5 A5 G#5 E5 C#5 B4", G, {9: "!", 13: "\\"}, 3) \
      + LP(b + 4, "み な い み な い み な い し ら ん ぷ り", "A4 C5 G4 A4 C5 G4 A4 E5 C5 G5 E5 D5 C5 A4", G, {9: "!", 13: "\\"}, 3) + LP(b + 6, "な の に な の に な の に は な だ ら け", "G4 B4 A4 G4 B4 A4 B4 D5 E5 A4 E5 F#5 A5 G5", G, {13: "/"}, 4)
VERSE = LP(8, "お は よ おっ て き み が い う か ら", "F#4 F#4 F#4 B4 A4 F#4 F#4 E4 F#4 A4 B4 D5", [0, 2, 4, 6, 9, 12, 14, 16, 19, 21, 23, 25], {11: "\\"}, 4) + LP(10, "べ つ にっ て いっ た ら ちゅ う りっ ぷ", "D5 A4 B4 A4 F#4 A4 B4 E5 D5 B4 D5", [0, 2, 4, 7, 10, 12, 14, 18, 20, 22, 25], {0: "!", 7: "/"}, 4) \
      + LP(12, "ぽ けっ と か ら す み れ く つ の さ き に み も ざ", "F#4 F#4 E4 E4 F#4 A4 D5 B4 F#4 F#4 E4 E4 E4 F#4 B4 E5 D5", [0, 2, 4, 5, 6, 8, 10, 12, 16, 17, 18, 20, 21, 22, 24, 26, 28], {}, 3) + LP(14, "か み の う え に で い じ い も お ま え が み え な い", "F#4 F#4 E4 E4 E4 F#4 C#5 C#5 F#5 E5 D5 D5 B4 B4 A4 B4 D5 E5 C#5", [0, 1, 2, 4, 5, 6, 8, 10, 12, 14, 17, 18, 20, 21, 22, 24, 25, 26, 28], {8: "/"}, 3)
PRE = LP(16, "し ん ご お も び る も で ん しゃ も", "B4 B4 D5 B4 A4 B4 D5 B4 C#5 C#5 E5 C#5", [0, 2, 4, 6, 8, 12, 14, 16, 20, 22, 24, 26], {}, 4) + LP(18, "わ た し の せ い で は る に なっ た", "D5 D5 E5 D5 F#5 E5 D5 G5 F#5 E5 F#5 A5", [0, 2, 4, 6, 8, 10, 12, 16, 18, 20, 22, 25], {11: "/"}, 4)
SUKI = [(s.t(32, 7), .115, N_("A4"), "す", ""), (s.t(32, 7) + .225, .95, N_("D5"), "き", "!")]      # すきまをあけて、ひびきなしで（機械にも「好き」と聞こえる歌い方）
def voices(show=False):
    V = {}; g = lambda N, seed=1, kind=os.environ.get("VK", "cute"), **o: st(T.sing(N, TOT, kind, seed=seed, **o)); H1, H2 = hook(0), hook(20)
    V["lead"] = g([(a, d - (.034 if w == "に" and p == N_("E5") else 0), p, w, f) for a, d, p, w, f in H1 + VERSE + PRE + H2], 2, hCons=3.0); V["lead"] = V["lead"] + g(SUKI, 2) * 1.05; V["dl"] = g(H2 + PRE, 3, glide=.06); V["dr"] = g(H2 + PRE, 4, glide=.035)
    lo = {"A4": "F#4", "D5": "B4", "B4": "F#4", "E5": "B4", "A5": "D5", "F#5": "D5", "C#5": "A4", "G#5": "C#5", "C5": "G4", "G4": "E4", "G5": "D5"}; nm = {N_(k): k for k in lo}
    V["hs"] = g([(a, d, N_(lo[nm[p]]), w, "") for a, d, p, w, _ in H2], 6); V["wh"] = g(VERSE, 5, "soft", mode="whisper"); HN = [n for H_ in (H1, H2) for n in H_[-5:]]; V["hn"] = g(HN, 8, "soft", mode="whisper", hCons=2.6)
    if show: b = lambda a, z: words(V["lead"], max(0, s.t(a) - .3), s.t(z)); print("声だけ:", b(0, 2), "|", b(2, 4), "|", b(4, 6), "|", b(6, 8), "|", b(8, 10), "|", b(10, 12), "|", b(12, 14), "|", b(14, 16), "|", b(16, 18), "|", b(18, 20), "|", b(20, 28), "|", b(32, 35))
    return V

# ==================== 花（音） ====================
K = {}
def sound(f): K[f.__name__] = f(); return f
@sound
def soil():      # 土: 低い太鼓
    u = t_(.26); f = 49 + 130 * np.exp(-u / .009) + 26 * np.exp(-u / .04); b = osc(f) * np.exp(-np.maximum(0, u - .035) / .075); a = eq(cut(semi(smp("HDrumL_HitMuted_v3_rr2"), -2), .12, 80), lp(1800)); c = eq(cut(smp("Cajon_hit1_f_rr1"), .025, 16), hp(1400)); return fade(clip(mixn(st(b.astype(F)) * .95, a * .3, c * .2), 6, .55), .2, 28)
@sound
def stem():      # 茎の折れる音（スネアのかわり）
    u = t_(.17); b = osc(212 + 70 * np.exp(-u / .008)) * np.exp(-u / .032); a = eq(cut(smp("sn_zome"), .13, 80), hp(300), pk(4500, 2, .8)); c = eq(cut(semi(smp("Ratchet1_Crank_rr1"), 3), .05, 30), hp(1800)); return fade(tin(clip(punch(mixn(st(b.astype(F)) * .55, a * .7, c * .3), 5, -1), 5, .55), .14, 1.3, .08)[:int(.24 * SR)], .2, 60)
PO = [fade(eq(cut(smp(n), .07, 44), hp(5200, 3)), .4, 14) for n in ("Mid_ShakerLowFaster_Down_rr1", "Mid_ShakerLowFaster_Up_rr1", "Mid_ShakerLowFaster_Down_rr2", "Mid_ShakerLowFaster_Up_rr2")]; K["pollen"] = PO[0]      # 花粉
DR = [fade(eq(cut(smp(n), .05, 34), hp(7500, 3)), .3, 12) for n in ("hat_gem", "hat_tap", "hat_star")]; K["drop"] = DR[0]      # しずく
@sound
def leaf(): return fade(eq(cut(smp("hat_noiz"), .16, 100), hp(6000, 3)), .3, 50)      # 葉のすれる音
@sound
def jing(): return fade(eq(cut(smp("Tamb1_Hit_v1"), .2, 140), hp(4200, 3)), .3, 60)      # 朝つゆ
@sound
def boom(): u = t_(1.0); f = 41 + 60 * np.exp(-u / .05); return fade(clip(mixn(st((osc(f) * np.exp(-u / .28)).astype(F)) * .8, eq(cut(semi(smp("BDrumNew_hit_v7_rr1"), -3), .9, 600), lp(700)) * .5), 4, .7), 1, 200)
def puff(k=0):     # 花が、ひらく瞬間「ぱっ」
    x = st(T.sing([(.1, .16, "E5", "ぱ", "")], .5, "soft", mode="whisper", seed=60 + k)); i = int(np.argmax(np.abs(x).max(1) > .15 * np.abs(x).max())); x = eq(x[max(0, i - 80):i + int(.12 * SR)], hp(1200)); r = eq(nz(.09, 5 + k), bp(2500, 12000)) * (np.linspace(0, 1, int(.09 * SR)) ** 3)[:, None].astype(F); o = np.zeros((int(.09 * SR) + len(x), 2), F); o[:len(r)] += r * .25; o[-len(x):] += norm(x, .8); return fade(o, 1, 40)
def first(n, v=1.0, sec=1.2):      # 1輪め: ガラスの糸。曲のさいごまで残る花
    u = t_(sec); f = hz(N_(n)); o = np.zeros((len(u), 2)); r = np.random.default_rng(int(N_(n) * 5))
    for k, a, d in ((1, 1, .5), (2, .42, .3), (3, .3, .2), (4, .1, .16), (5, .16, .12), (6.02, .1, .08), (9.1, .06, .05)):
        for c in (0, 1): o[:, c] += a * np.sin(2 * np.pi * f * k * (1 + (c - .5) * .0008) * u + r.uniform(0, 6)) * np.exp(-u / d)
    o = o / np.abs(o).max(); return fade(mixn(o.astype(F), eq(cut(rec("Psaltery, Bowed and Plucked/Pluck", N_(n), 180, 1200), .25, 200), hp(1500)) * .25), .4, 300) * v
def root(n, d, n1=None, dr=7):      # 根: 低い音
    u = t_(d); a, b = N_(n), N_(n1 if n1 is not None else n); f = hz(a + (b - a) * np.clip((u - d + .07) / .06, 0, 1)); x = osc(f) + .3 * osc(2 * f, .5) * np.exp(-u / .2); y = clip(st(x.astype(F)) * .85, dr, .8, asym=.1); return fade(y * .85 + eq(clip(y, 10, .7), bp(180, 1100)) * .18, 4, 22)
def buzz_(ch, sec, a0=6000, a1=900):      # 花束: 和音を1回だけ、ぎゅっと（のこぎりの波を、7本ずつ重ねて、閉じるふるいを通す）
    u = t_(sec); o = np.zeros((len(u), 2)); r = np.random.default_rng(7)
    for i, n in enumerate(ch):
        for j in range(6): f = hz(N_(n) + r.uniform(-.09, .09)); p = (f * u + r.random()) % 1; pn = r.uniform(-1, 1); w = 2 * p - 1; o[:, 0] += w * np.cos((pn + 1) * np.pi / 4); o[:, 1] += w * np.sin((pn + 1) * np.pi / 4)
    y = eq((o / (len(ch) * 3.2)).astype(F), lp(13000), hp(160)); return fade(sweep(y, a1 + (a0 - a1) * np.exp(-u / .06), "lp", .8), 2, 40)
def bouquet(ch, sec, g=1.0):
    n = int(sec * SR); u = np.arange(n) / SR; o = buzz_(ch, sec) * .55
    for i, c in enumerate(ch): f = hz(N_(c)); y = np.sin(2 * np.pi * f * u + 1.3 * np.exp(-u / .15) * np.sin(2 * np.pi * f * u) + .5 * np.exp(-u / .03) * np.sin(2 * np.pi * f * 5 * u)) * np.exp(-u / .5); o = o + pan(st(y.astype(F)), (-.8, .4, -.4, .8)[i % 4]) * .28
    return fade(clip(o, 2, .9), 1.5, 45) * g
def hop(n, sec=.12, v=1.0):      # とびはねる花: 角の丸い波。音の頭だけ明るい
    u = t_(sec); o = np.zeros((len(u), 2)); 
    for c in (0, 1):
        f = hz(N_(n) + (c - .5) * .07); p = (f * u) % 1; w = np.where(p < .32, 1.0, -1.0) + .36; o[:, c] = w
    y = signal.resample_poly(np.repeat(o, 1, axis=0), 1, 1, axis=0); y = eq(y.astype(F), lp(9000), hp(220)); return fade(sweep(y, 900 + 5200 * np.exp(-u / .028), "lp", 1.0), 1, 30) * np.exp(-u / .1)[:, None].astype(F) * v
def bee(n0, n1, sec, p0=-.9, p1=.9):      # みつばち: 羽のふるえ（細かい強弱）＋ふらふら
    u = t_(sec); m = N_(n0) + (N_(n1) - N_(n0)) * (.5 - .5 * np.cos(np.pi * u / sec)) + .35 * np.sin(2 * np.pi * 5.1 * u) + .2 * np.sin(2 * np.pi * 1.7 * u); ph = np.cumsum(hz(m)) / SR; w = 2 * (ph % 1) - 1 + .5 * (2 * ((ph * 1.004) % 1) - 1); w = w * (.72 + .28 * np.sin(2 * np.pi * 31 * u)); y = eq(st(w.astype(F)) * .5, hp(180), pk(1500, 5, .9), lp(5200)); y = clip(y, 5, .8); q = np.linspace(p0, p1, len(u)); g_ = np.stack([np.cos((q + 1) * np.pi / 4), np.sin((q + 1) * np.pi / 4)], 1); return fade(y * g_.astype(F), 40, 60)
def strum(ch, v=1.0, sec=.9, up=False):      # 草の弦（3本弦の、小さなギター）
    o = 0; q = list(ch)[::-1] if up else list(ch)
    for i, n in enumerate(q): x = rec("Strumstick/Finger", N_(n), 70, 700); x = eq(cut(x, sec, 350), hp(180), pk(3000, 3, .8), hs(6500, 2)); z = np.zeros((int(i * .013 * SR), 2), F); o = mixn(o if i else np.zeros((10, 2), F), np.concatenate([z, pan(x, (-.6, .1, .6, -.2)[i % 4])]))
    return fade(o, .3, 200) * .5 * v
def mimosa(seed=1):      # ミモザ: 小さな粒が、ぱらぱらとはじける
    r = np.random.default_rng(seed); o = np.zeros((int(1.1 * SR), 2), F)
    for k in range(11): x = cut(rec("Tubular Glockenspiel", N_(("B6", "D7", "E7", "F#7", "A7")[r.integers(5)]), 300, 5000), .4, 250); i = int((k * .017 + r.uniform(0, .01)) * SR); o[i:i + len(x)] += pan(x, r.uniform(-1, 1)) * r.uniform(.3, .8)
    return o * .6
if __name__ == "__main__" and "kit" in sys.argv: look({**K, "puff": puff(), "first": first("D6"), "root": root("G1", .4), "bouquet": bouquet(("B3", "D4", "F#4", "A4"), .3), "hop": hop("D5"), "hop6": hop("D6"), "bee": bee("D4", "A4", 1.0), "strum": strum(("G3", "D4", "B4")), "mimosa": mimosa()})
# ==================== 伴奏 ====================
KT = []
CH = {"G": ("G1", ("B3", "D4", "F#4", "A4")), "F#": ("F#1", ("A3", "C#4", "E4", "G#4")), "F": ("F1", ("A3", "C4", "E4", "G4")), "E": ("E1", ("G3", "B3", "D4", "F#4")), "A": ("A1", ("G3", "B3", "D4", "E4")), "B": ("B1", ("A3", "D4", "F#4", "C#5"))}
XY = {"G": ("D5", "A5"), "F#": ("C#5", "G#5"), "F": ("C5", "G5"), "E": ("B4", "F#5"), "A": ("B4", "E5"), "B": ("D5", "A5")}
def band(V):
    KT.clear(); t = s.t; P = lambda *a, **k: s.put(*a, **k)
    A = st(T.sing([(.05, 3.4, "A4", "う", "0")], 3.7, "soft", seed=35))[int(.4 * SR):int(3.2 * SR)]
    def choir(ch, sec, a=60, z=300):
        o = 0
        for i, n in enumerate(ch): y = semi(A, N_(n) - 69); L_ = int(sec * SR); y = np.tile(np.vstack([y, y[::-1]]), (L_ // (2 * len(y)) + 1, 1))[:L_]; o = o + pan(y, (-.85, .75, -.3, .4)[i % 4])
        return fade(o, a, z) * .5
    TI = st(T.sing([(.1, .115, "D5", "ら", "0"), (.215, .15, "B4", "い", "0")], .7, "cute", seed=24, formant=1.36)); i0 = int(.092 * SR); TI = ott(norm(TI[i0:i0 + int(.29 * SR)]), .4)
    tiny = lambda b, q, dn=0.0, v=0.0, p=0.0: P("tiny", semi(TI, dn), t(b, q), v, p)
    def soil(b, q, v=0.0): P("soil", K["soil"], t(b, q), v); KT.append(t(b, q))
    swirl = [eq(smp(n), hp(1800)) for n in ("BellTree_Stroke_1", "BellTree_Stroke_3", "BellTree_Stroke_6")]; PF = [puff(k) for k in range(3)]; nb = [0]
    def open_(b, q, big=False):      # 花が、ひらく
        k = nb[0]; nb[0] += 1; P("puff", PF[k % 3], t(b, q) - .09, 0 if not big else 2, (-.5, .5, 0)[k % 3])
        if big: P("swirl", swirl[k % 3][:int(1.4 * SR)], t(b, q), 0, (.4, -.4)[k % 2]); P("boom", K["boom"], t(b, q), 0)
    def block(b, name, on, name2=None, stop=32, full=0.0):
        """2小節ぶん。on＝{音の名前: いつから（16分の番号）}"""
        g_ = lambda k, q: k in on and on[k] <= q < stop; r, ch = CH[name]; X, Y = XY[name]; r2, ch2 = CH[name2] if name2 else (r, ch); cq = lambda q: ch if q < 16 else ch2; rq = lambda q: r if q < 16 else r2; X2, Y2 = XY[name2] if name2 else (X, Y)
        for q, v in ((0, 0), (6, -1), (12, -1), (18, 0), (28, -1)):
            if g_("soil", q): soil(b, q, v)
        for q, v in ((8, 0), (24, 0), (15, -11), (31, -9)):
            if g_("stem", q): P("stem", K["stem"], t(b, q), v)
        for q, d in ((1.3, 4.2), (7.3, 4.2), (13.3, 4.2), (19.3, 4.4), (24.6, 3.0), (29.3, 2.4)):
            if g_("root", q): P("root", root(rq(q), d * q16), t(b, q))
        for q, n, v in ((6, Y, 0), (12, N_(X) + 12, -1), (18, N_(Y) + 7 if name != "F" else N_(Y) + 5, -1), (28, N_(X2) + 12, 0), (30, Y2, -2)):
            if g_("first", q): P("first", first(n), t(b, q), v, .25)
        for q, d, v in ((5, 1.0, -3), (11, 1.0, -3), (17, 1.0, -4), (22, 1.6, -5), (28, 1.6, 0), (30, 1.9, -1)):
            if g_("bouquet", q): P("bouquet", bouquet(cq(q), d * q16), t(b, q), v)
        if "pollen" in on: [P("pollen", PO[i % 4], t(b, i) + (.012 if i % 2 else 0), (-2, -9, -4, -7)[i % 4] + R.normal(0, .8), R.uniform(-.9, .9)) for i in range(32) if g_("pollen", i)]
        for q, dn, v, p in ((5, 0, 0, -.7), (11, 0, -1, .7), (17, 2, 0, -.7), (27, -2, -1, .7)):
            if g_("tiny", q) and not (name == "E" and q == 17): tiny(b, q, dn + {"G": 0, "F#": -1, "F": -2, "E": -3, "A": 0, "B": 0}[name if q < 16 or not name2 else name2], v, p)
        for q, n, v in ((3, N_(X) + 12, -7), (9, N_(X) + 12, -7), (15, N_(Y) + 0, -6), (19, X2, -5), (21, N_(X2) + 12, -4), (23, X2, -6), (25, N_(X2) + 12, -5), (28, X2, 0), (29, N_(X2) + 12, 0), (30, Y2, -1), (31, N_(Y2) + 12, 0)):
            if g_("hop", q): P("hop", hop(n), t(b, q), v, (-.5, .5)[int(q) % 2]); P("hop", hop(N_(n) + (7 if q in (29, 31) else 0), .1), t(b, q), v - 6, (.8, -.8)[int(q) % 2])
        for i, k, v in ((2, 0, -3), (5, 1, -8), (10, 0, -3), (13, 1, -8), (14, 2, -5), (18, 0, -3), (21, 1, -8), (22, 2, -6), (26, 0, -3), (29, 1, -6), (30, 0, -4), (31, 1, -8)):
            if g_("drop", i): P("drop", DR[k], t(b, i), v, .4)
        for q in (4, 12, 20, 28):
            if g_("leaf", q): P("leaf", K["leaf"], t(b, q), -1, -.4)
        if "choir" in on: P("choir", choir(ch, (min(16, stop) - on["choir"] if on["choir"] < 16 else 0) * q16 + .001) if on["choir"] < 16 else np.zeros((4, 2), F), t(b, on["choir"])); P("choir", choir(ch2, (stop - max(16, on["choir"])) * q16), t(b, max(16, on["choir"])))
        for q, v in ((8, 0), (24, 0), (20, -7), (28, -5), (12, -8)):
            if g_("jing", q): P("jing", K["jing"], t(b, q), v, .3)
        for q, v, u_ in ((0, 0, 0), (6, -2, 0), (10, -5, 1), (12, -1, 0), (18, 0, 0), (22, -4, 1), (26, -5, 0), (28, -1, 0), (30, -3, 1)):
            if g_("strum", q): c = cq(q); P("strum", strum((N_(rq(q)) + 24, c[1], c[2], c[3]), 1, .8, bool(u_)), t(b, q), v, 0)
        if g_("bee", 18): P("bee", bee(N_(X2) - 12, N_(Y2) - 12, 12 * q16, -.9, .9), t(b, 19), 0)
    # ---- サビ1（0〜7小節）: 歌だけで始まって、うそのたびに、1輪ずつ
    on = {}
    for i, (b, nm, n2, new) in enumerate(((0, "G", None, (("first", 6), ("root", 12), ("soil", 18), ("bouquet", 28))), (2, "F#", None, (("pollen", 6), ("stem", 12), ("tiny", 17), ("hop", 28))), (4, "F", None, (("drop", 6), ("leaf", 12), ("choir", 18), (None, 28))), (6, "E", "A", (("jing", 6), ("strum", 12), ("bee", 18), (None, 28))))):
        now = {k: 0 for k in on}
        for k, q in new:
            open_(b, q + (1.4 if b == 6 and q == 18 else 0), q == 28)
            if k: now[k] = q; on[k] = 1
        block(b, nm, now, n2, 32 if b < 6 else 29)
    # ---- 1番（8〜15小節）: つま先で歩くような低い音。花の名前が出るたびに、その花の音
    tip = [(8, "B1", ((0, 2, 0), (3, 1.4, 0), (11, 1.4, 3), (14, 1.6, 5), (19, 2, 0), (27, 1.4, 3), (29, 2, 5))), (10, "B1", ((0, 2, 0), (3, 1.4, 0), (9, 1.4, 3), (14, 2.4, -2), (19, 2, -2), (27, 3, -2))), (12, "G1", ((0, 2, 0), (3, 1.4, 0), (14, 1.6, 7), (19, 2, 0), (23, 1.4, 7), (30, 1.8, 2))), (14, "F#1", ((0, 2, 0), (3, 1.4, 0), (11, 1.4, 7), (15, 1.6, 10), (19, 2, 0), (23, 1.4, 4), (27, 1.4, 7), (30, 1.8, 0)))]
    for b, r, ev in tip:
        for q, d, k in ev: P("root", root(N_(r) + k, d * q16), t(b, q), -1)
        [P("pollen", PO[i % 4], t(b, i) + (.012 if i % 2 else 0), (-3, -99, -6, -9)[i % 4] + R.normal(0, .8), R.uniform(-.9, .9)) for i in range(32) if i % 4 != 1]; [P("stem", K["stem"], t(b, q), v) for q, v in ((8, -3), (24, -3))]; [soil(b, q, v) for q, v in (((0, -1), (18, -2)) if b < 12 else ((0, -1), (6, -4), (18, -1), (22, -4)))]
        [P("drop", DR[k], t(b, i), v, .4) for i, k, v in ((6, 0, -4), (14, 2, -6), (22, 0, -4), (30, 1, -5))]
    [P("first", first(n), t(b, q), v, .25) for b, q, n, v in ((8, 29, "F#6", -3), (8, 31, "D6", -5), (10, 9, "A5", -5), (10, 30, "E6", -4), (12, 14, "B5", -4), (14, 16, "C#6", -4), (14, 31, "F#6", -3))]; [P("bouquet", bouquet(CH[c][1], d * q16), t(b, q), v) for b, q, c, d, v in ((8, 11, "B", 1, -5), (8, 28, "B", 1.4, -4), (10, 13, "B", 1, -5), (12, 15, "G", 1, -5), (14, 15, "F#", 1, -5))]
    tu = st(T.sing([(.1, .34, "B4", "わ", "/")], .8, "cute", seed=25, formant=1.2))[int(.09 * SR):int(.46 * SR)]; [P("tulip", fade(semi(tu, k), 2, 60), t(11, 2) + d, v, p) for k, d, v, p in ((5, 0, 0, 0), (0, .008, -4, -.7), (12, .02, -5, .7))]; [open_(b, q) for b, q in ((11, 2), (12, 8), (13, 8), (14, 8))]      # チューリップ
    vi = lambda n: far(first(n, 1, 1.6), .25, 2.2); [P("sumire", vi(n), t(12, 8) + i * .05, -i, (-.6, .6, 0)[i]) for i, n in enumerate(("D6", "A6", "E6"))]; P("mimosa", mimosa(1), t(13, 8), 0); P("mimosa", mimosa(2), t(13, 13), -5); [P("daisy", strum(("F#4", "C#5", "E5", "A5"), 1, 1.4), t(14, 8), 0), P("daisy", strum(("A4", "C#5", "F#5"), 1, 1.0, True), t(14, 13), -4)]
    tiny(9, 13, 0, -4, .7); tiny(11, 14, 2, -3, -.7); tiny(13, 13, 0, -4, .7); tiny(15, 14, 2, -3, -.7)
    # ---- 16〜19小節: 信号も、ビルも、電車も。街ぜんぶが、春になっていく
    for b, c, r in ((16, "E", "E1"), (17, "F#", "F#1"), (18, "G", "G1"), (19, "A", "A1")):
        stop = 16 if b < 19 else 13; [soil(b, q, v) for q, v in ((0, 0), (4, -3), (8, -1), (12, -3)) if q < stop]; [P("root", root(r, d * q16), t(b, q)) for q, d in ((1.3, 2.4), (5.3, 2.4), (9.3, 2.4), (13.3, 2.4)) if q < stop]; [P("stem", K["stem"], t(b, q), v) for q, v in (((4, -4), (12, -2)) if b < 18 else ((4, -2), (8, -4), (10, -6), (12, -1))) if q < stop]
        [P("pollen", PO[i % 4], t(b, i), (-2, -9, -4, -7)[i % 4] + (b - 16), R.uniform(-.9, .9)) for i in range(stop)]; P("choir", choir(CH[c][1], stop * q16), t(b), -1 + (b - 16) * .7); [P("strum", strum((N_(r) + 24, *CH[c][1][1:]), 1, .8, bool(u_)), t(b, q), v) for q, v, u_ in ((0, -2, 0), (6, -4, 1), (8, -3, 0), (14, -5, 1)) if q < stop]
        X, Y = XY[c]; [P("hop", hop(n), t(b, q), v + (b - 16), p) for q, n, v, p in ((2, X, -8, -.5), (3, N_(X) + 12, -8, .5), (7, Y, -8, -.5), (10, X, -7, .5), (11, N_(X) + 12, -7, -.5), (15, N_(Y) + 12, -8, .5)) if q < stop]
    open_(16, 8); open_(17, 0); open_(17, 12); open_(19, 13, False); P("first", first("A6"), t(19, 13), 0, .25); P("bee", bee("B3", "E4", 1.5, .9, -.9), t(18, 8), 0)
    # ---- サビ2（20〜27小節）: 満開
    ALL = {k: 0 for k in ("first", "root", "soil", "bouquet", "pollen", "stem", "tiny", "hop", "drop", "leaf", "choir", "jing", "strum", "bee")}
    for b, nm, n2 in ((20, "G", None), (22, "F#", None), (24, "F", None), (26, "E", "A")): open_(b, 0, True); block(b, nm, ALL, n2); open_(b, 28, b % 4 == 2); P("mimosa", mimosa(b), t(b, 28), -3); P("tulip", fade(semi(tu, {"G": 5, "F#": 4, "F": 3, "E": 2}[nm] + 5), 2, 60), t(b, 29.5), -2, -.5); P("sumire", vi(N_(XY[nm][1]) + 12), t(b, 6), -5, .7)
    # ---- 28〜31小節: 花が、まねをする（小さな声の合唱が、「きらい」の節を返す）
    fl = [(q, w, p) for q, w, p in zip(G, "き ら い き ら い き ら い だ い き ら い".split(), "A4 D5 B4 A4 D5 B4 A4 E5 D5 A5 F#5 E5 D5 B4".split())]; fl2 = [(q, w, p) for q, w, p in zip(G, "き ら い き ら い き ら い だ い き ら い".split(), "A4 C5 G4 A4 C5 G4 A4 E5 C5 G5 E5 D5 C5 A4".split())]
    for k, (dn, sd_, v, p) in enumerate(((0, 51, 0, 0), (12, 52, -6, -.7), (-5, 53, -5, .7))): N = [(t(b, q), 1.9 * q16, N_(n) + dn - (0 if q < 16 else (1 if b == 28 else 0)), w, "0") for b, F_ in ((28, fl), (30, fl2)) for q, w, n in F_]; P("flowers", st(T.sing(N, TOT, "cute", seed=sd_, formant=1.36)), 0, v, p)
    open_(28, 0, True); block(28, "G", ALL, "F#"); open_(30, 0, True); block(30, "F", ALL, "A", 28); P("bee", bee("D4", "G4", 1.3, -.9, .9), t(29, 8), 2)
    # ---- 32〜35小節: しずか。「すき」。はじめて、帰る家の和音。花びらが散って、1輪めだけが残る
    P("home", bouquet(("D3", "A3", "D4", "F#4", "A4"), 3.2) * 0 + pad(sum(pan(st((np.sin(2 * np.pi * hz(N_(n)) * t_(3.2) + .8 * np.exp(-t_(3.2) / .3) * np.sin(2 * np.pi * hz(N_(n)) * t_(3.2))) * np.exp(-t_(3.2) / 1.1)).astype(F)), p) * .3 for n, p in (("D3", 0), ("A3", -.4), ("D4", .4), ("F#4", -.6), ("A4", .6))), int(3.2 * SR)), t(32, 9.8)); P("choir", choir(("D4", "F#4", "A4", "D5"), 7 * s.b, 400, 1500), t(32, 9), 0)
    [P("first", first(n, 1, 2.0), t(b, q), v, .25 if i < 5 else 0) for i, (b, q, n, v) in enumerate(((33, 3, "A5", -2), (33, 9, "D6", -1), (33, 15, "F#6", -2), (34, 5, "E6", -3), (34, 11, "D6", 0)))]
def petals(x):      # 花びら: 満開の音を小さく切って、上から下へ、左右にゆれながら落とす
    i, j = int(s.t(24) * SR), int(s.t(28) * SR); src = eq(x[i:j], hp(700, 3)); r = np.random.default_rng(3); o = np.zeros((s.n, 2), F); t0 = s.t(32, 11)
    for k in range(150):
        u = (k / 150) ** 1.5; L_ = int(r.uniform(.05, .16) * SR); a = r.integers(len(src) - L_ * 2); g = src[a:a + int(L_ * 1.6)]; g = semi(g, 5 - 14 * u + r.uniform(-1.5, 1.5)); L2 = len(g); g = g * np.hanning(L2)[:, None].astype(F); q = int((t0 + u * 3.6 + r.uniform(0, .1)) * SR); p = np.sin(k * .55) * .9
        if q + L2 < s.n: o[q:q + L2] += pan(g, p) * (1 - u) ** 1.3
    return o
def mixdown(V, out, log=print):
    t = s.t; X = {k: pad(st(v), s.n) for k, v in s.T.items() if np.abs(v).max() > 1e-6}
    def lv(x, L_): l = lufs(x); return x * dB(L_ - l) if l > -69 else x
    kt = sorted(KT); D_ = lambda x, a=.5, h=.02, r=.12: s.duck(x, kt, a, h, r); rv = lambda x, a, sec, **k: x + hall(x, sec, **k)[:s.n] * a
    LV = dict(soil=-17.5, stem=-20, root=-19.5, first=-24.5, bouquet=-23, pollen=-32, tiny=-26, hop=-26, drop=-32, leaf=-33, choir=-29, jing=-33, strum=-27, bee=-32, puff=-31, swirl=-34, boom=-25, tulip=-27, sumire=-30, mimosa=-32, daisy=-25, flowers=-17.5, home=-22)
    FX = {"root": lambda x: D_(body(x, BODY), .92, .015, .045), "soil": lambda x: eq(x, pk(95, 5, .8)), "stem": lambda x: rv(x, .08, .8, lo=600), "first": lambda x: rv(x, .4, 2.8, lo=600, hi=12000), "bouquet": lambda x: D_(rv(ott(x, .3), .12, 1.4, lo=500), .5), "pollen": lambda x: rv(x, .1, 1.0), "tiny": lambda x: rv(ott(eq(x, hp(400)), .3), .2, 1.6, lo=700, pre=25), "hop": lambda x: rv(x, .2, 1.6, lo=700), "drop": lambda x: rv(x, .1, .8), "leaf": lambda x: rv(x, .12, 1.0), "choir": lambda x: D_(far(eq(x, hp(220)), .5, 3.2)[:s.n], .55, .02, .16), "jing": lambda x: rv(x, .18, 1.4), "strum": lambda x: D_(rv(x, .14, 1.4, lo=400), .35), "bee": lambda x: rv(x, .18, 1.6, lo=400), "puff": lambda x: rv(x, .25, 1.6), "swirl": lambda x: rv(x, .5, 3.0, hi=13000), "tulip": lambda x: rv(x, .22, 1.8), "sumire": lambda x: rv(x, .3, 2.8), "mimosa": lambda x: rv(x, .45, 3.0, lo=1200, hi=13000), "daisy": lambda x: rv(x, .25, 2.2), "home": lambda x: rv(x, .35, 3.4, lo=250),
          "flowers": lambda x: rv(ott(clip(eq(x, hp(300)) / (np.abs(x).max() + 1e-9), 4, .8), .35), .1, 1.2, lo=700, pre=18)}
    M = {k: lv(pad(FX.get(k, lambda x: x)(x), s.n), LV.get(k, -26) + DLV.get(k, 0)) for k, x in X.items()}
    ld = lv(eq(st(vox(V["lead"])), *VEQ), VLV); sd = {k: lv(eq(st(vox(V[k], 4, .4)), hp(230), hs(5000, 1.5)), -18) for k in ("dl", "dr")}; dbl = pan(sd["dl"], -.92) + pan(sd["dr"], .92); hs_ = lv(eq(st(vox(V["hs"], 2, .3)), hp(230)), -18); wh = lv(eq(st(V["wh"]), hp(1300)), -18)
    near = s.ramp([(0, -2), (t(8), 0), (t(16), 2), (t(20) - .02, 2), (t(20), 0), (t(24), 3), (t(26), 0), (t(32), 0), (t(32, 4), -50), (s.n / SR, -50)])      # 「すき」だけは、響きのない、耳もとの声
    vo = ld * s.ramp([(0, 0), (t(32), 0), (t(32, 4), 1.5), (s.n / SR, 1.5)]) + dbl * dB(-6) + hs_ * dB(-6.5) + wh * dB(-12) + lv(eq(st(V["hn"]), hp(1500)), -18) * dB(-3.5); vo += hall(ld + hs_ * .4, 2.0, 30, 420, 7500)[:s.n] * .07 * near + tin(ld, 1.0, 2.0, .12)[:s.n] * .03 * np.minimum(near, 1)
    e = envf(vo, 5, 140); e = np.clip((20 * np.log10(e + 1e-6) + 34) / 14, 0, 1); keep = ("soil", "root", "stem", "boom", "flowers", "home"); mus = sum(M[k] for k in M if k not in keep); mid = eq(mus, bp(750, 5200, 1)); mus = mus - mid * (1 - dB(-4.0 * e))[:, None].astype(F); wd = pan(pad(warp(eq(mus, hp(500)), 5, .31, .6, 11), s.n), 0, 1.5) * np.array([1, -1], F); mus = mus + wd * .2
    mx = clip(M["soil"] + M["stem"], 1.5, .5) + M["root"] + M["boom"] + M["flowers"] + mus
    q2 = int(q16 * SR / 2)
    for q in (4.5, 10.5, 16.5):      # 「ちがう」のたびに、音楽が、つまずく
        i = int(t(22, q) * SR); c = fade(mx[i - q2:i], 1.5, 1.5); mx[i:i + 3 * q2] = np.concatenate([c, c, c * .8])
    i, j = int(t(24) * SR), int(t(26) * SR); u = np.arange(j - i) / SR; f = np.interp(u, [0, .05, t(25, 11) - t(24), t(26) - t(24) - .01], [15000, 420, 420, 700]); mu = mx[i:j]; lo = sweep(sweep(mu, f, "lp", .75), f, "lp", .7); mx[i:j] = lo * dB(1.5)      # 「みない」＝目をつぶる。音楽が、まぶたの向こうへ
    g = s.ramp([(0, 1), (t(2), 0), (t(6), -1.2), (t(8) - .02, -1.2), (t(8), 2.2), (t(16) - .02, 2.2), (t(16), 0), (t(19, 13.2), 0), (t(19, 14), -40), (t(20) - .004, -40), (t(20), 0), (t(28) - .02, 0), (t(28), 2), (t(31, 12), 2), (t(31, 12.5), -14), (t(32, 3), -60), (t(32, 7.5), -60), (t(32, 8.5), 0), (s.n / SR, 0)]); mx = mx * g
    pt = lv(rv(petals(mx + vo * 0), .5, 3.0, lo=700), -27 + DLV.get("petals", 0)); M["petals"] = pt; mx = mx + pt
    [log(f"  歌−伴奏 {a_}-{z_}小節 {lufs(vo[int(t(a_) * SR):int(t(z_) * SR)]) - lufs(mx[int(t(a_) * SR):int(t(z_) * SR)]):.1f}dB") for a_, z_ in ((0, 2), (2, 4), (4, 6), (6, 8), (8, 12), (12, 16), (16, 20), (20, 24), (24, 28))]
    y = mx + vo; y = fade(y[:s.n], 1, 1200); y = master(y, -13.5, tone=TONE, log=log, bal=LIKED, wide=-8.0); sf.write(out, y, SR, subtype="PCM_24"); return y, M, vo
BODY = 1.3; VLV = -12.2; VEQ = [pk(2700, -2.0, .7), hs(5500, -1.5)]; DLV = {}; TONE = [ls(95, -.5), pk(260, -1.0, .8), hs(9500, 1.0)]
if __name__ == "__main__" and "voice" in sys.argv: voices(True)
if __name__ == "__main__" and ("mix" in sys.argv or "abl" in sys.argv):
    import time; t0 = time.time(); V = voices(); band(V); print("音の種類", len(s.T) + 5, "作るのに", round(time.time() - t0), "秒")
    if "mix" in sys.argv: y, M, vo = mixdown(V, sys.argv[sys.argv.index("mix") + 1]); print("長さ", round(len(y) / SR, 1), "秒", round(time.time() - t0), "秒")
    if "abl" in sys.argv:
        y, M, vo = mixdown(V, W + "/x.flac", log=lambda *k: None)
        for r_ in sys.argv[sys.argv.index("abl") + 1:]: a, z = [int(v) for v in r_.split("-")]; ablate(M, vo, int(s.t(a) * SR), int(s.t(z) * SR), TONE, r_)
