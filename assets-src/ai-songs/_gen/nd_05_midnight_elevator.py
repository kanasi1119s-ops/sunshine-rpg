#!/usr/bin/env python3
# nd-05「Midnight Elevator」（仮）— 重音テト（クリア）。126・ヘ短調
# 世界: 夜だけ開く、空まで続くデパート。3階は、きのうの夕やけ。9階は、雲のふとん。27階は、星の量り売り。屋上で、きみが待っている
# 決まり（曲のしくみ）:
#   1. 建物の階＝音の高さ。同じ1つの節（リフ）が、階ごとに、1オクターブずつ上がる（地下はいちばん低い音、27階はいちばん高い音だけでできている）。屋上で、ぜんぶの高さが、いっせいに鳴る
#   2. 戸が開くと、音が、まん中から左右へ広がる。閉まると、まん中の細い音になる。どの階にも、ちがう部屋の響きがある
#   3. エレベーターの動く音（低い拍）だけは、さいしょから屋上まで、一度も止まらない
#   4. リフの頭の4つの音が、館内放送のチャイム
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools/neo"))
from voice import *
import neo
BPM = 126; W = "/tmp/nd5"; os.makedirs(W, exist_ok=True); s = Song(BPM, 29, tail=2.0); q16 = s.b / 4; T = Teto(); R = np.random.default_rng(15); TOT = s.n / SR
N_ = lambda n: float(n2m(n) if isinstance(n, str) else n)
t_ = lambda sec: np.arange(int(sec * SR)) / SR
osc = lambda f, ph=0.0: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, np.shape(f))) / SR + ph)
nz = lambda sec, seed=1: np.random.default_rng(seed).standard_normal((int(sec * SR), 2)).astype(F)
FL = {1: (2, 6), 3: (6, 10), 9: (10, 14), 27: (14, 18)}      # 階 → 小節
# ==================== 歌 ====================
def LP(bar, ws, ps, st_, fl={}, end=3, gap=3.2):
    W_, P_ = ws.split(), ps.split(); assert len(W_) == len(P_) == len(st_), (ws, len(W_), len(P_), len(st_)); return [(s.t(bar, a), min((st_[i + 1] - a) if i + 1 < len(st_) else end, gap if i + 1 < len(st_) else 99) * q16 * .97, N_(p), w, fl.get(i, "")) for i, (w, p, a) in enumerate(zip(W_, P_, st_))]
OPEN = LP(1, "う え に ま い り ま す", "F4 Bb4 C5 F4 Ab4 Bb4 C5 C5", [0, 2, 4, 7, 9, 10, 12, 14], {}, 1.6)
F1_ = LP(2, "ご ぜ ん れ い じ の で ぱ あ と わ", "Ab4 Ab4 Ab4 C5 Bb4 Ab4 F4 Ab4 C5 Bb4 Ab4 F4", [0, 2, 4, 6, 8, 10, 12, 16, 18, 20, 21, 23], {}, 4) + LP(4, "そ ら ま で つ づ く ひ み つ の は こ", "F4 F4 Ab4 Bb4 C5 Bb4 Ab4 F4 Ab4 Bb4 Ab4 C5 F4", [0, 2, 3, 5, 8, 10, 11, 16, 18, 19, 21, 24, 26], {}, 4)
F3_ = LP(6, "さ ん が い ゆ う や け う り ば で す", "C5 C5 C5 Ab4 Eb5 Db5 C5 Ab4 Bb4 Bb4 C5 Bb4 Ab4", [0, 2, 4, 6, 8, 9, 10, 12, 16, 18, 20, 22, 24], {}, 4) + LP(8, "き の お の そ ら が き れ い な ま ま", "C5 C5 Db5 C5 Eb5 C5 Bb4 C5 Eb5 Db5 C5 Ab4 Bb4", [0, 2, 3, 5, 8, 10, 11, 16, 18, 19, 21, 24, 26], {}, 4)
F9_ = LP(10, "きゅ う か い く も の ふ と ん う り ば", "C5 C5 Eb5 Eb5 F5 Eb5 C5 Bb4 C5 Eb5 F5 Eb5 C5", [0, 2, 4, 6, 10, 12, 14, 18, 20, 22, 25, 27, 29], {4: "~"}, 3) + LP(12, "ね こ ろ ぶ ゆ め が や ま の よ お", "Eb5 Eb5 F5 Eb5 G5 F5 Eb5 C5 Eb5 F5 Bb4 C5", [0, 2, 4, 6, 10, 12, 14, 18, 20, 22, 25, 27], {4: "~"}, 4)
F27 = LP(14, "に じゅ う な な か い ほ し の は か り う り", "Eb5 Eb5 Eb5 F5 F5 G5 G5 Ab5 G5 F5 Eb5 F5 G5 Ab5 F5", [0, 2, 3, 5, 7, 9, 11, 14, 16, 18, 20, 22, 24, 26, 28], {7: "/"}, 3) + LP(16, "ひ と つ か み で ね が い ご と", "F5 F5 G5 Ab5 G5 F5 C5 Eb5 F5 G5 Bb5", [0, 2, 3, 5, 6, 8, 12, 14, 16, 19, 22], {10: "/"}, 5)
ROOF = LP(19, "う え に う え に もっ と う え に", "Ab4 C5 C5 C5 F5 F5 G5 F5 Eb5 Ab5 Bb5", [0, 2, 3, 6, 8, 9, 12, 14, 18, 20, 23], {1: "!", 4: "!", 9: "!"}, 7) + LP(21, "き み の まっ て る つ き の と な り ま で", "F5 F5 Eb5 C5 Eb5 F5 Ab5 G5 F5 Eb5 F5 G5 F5 Eb5", [0, 2, 3, 6, 8, 9, 12, 14, 15, 20, 21, 22, 24, 26], {}, 5) \
     + LP(23, "う え に う え に ま だ ま だ う え に", "C5 F5 F5 Eb5 Ab5 Ab5 Bb5 Ab5 Bb5 Ab5 G5 Bb5 Bb5", [0, 2, 3, 6, 8, 9, 12, 14, 16, 18, 20, 22, 24], {1: "!", 4: "!", 11: "!"}, 6) + LP(25, "て ん じょ お な ん て も お い ら な い", "Ab5 Ab5 G5 F5 Eb5 F5 G5 Ab5 Bb5 Ab5 G5 F5 Ab5", [0, 2, 4, 6, 8, 9, 10, 12, 14, 18, 20, 22, 24], {8: "/", 12: "~"}, 7)
AN = lambda bar, st, ws, ps, d=.98: [(s.t(bar, st) + i * d * q16, d * q16 * .95, N_(p), w, "0") for i, (w, p) in enumerate(zip(ws.split(), ps.split()))]
ANN = AN(18, 0, "つ ぎ わ お く じょ お で す", "C5 F5 F5 C5 F5 F5 F5 F5 Ab5", 1.45) + AN(27, 2, "ど あ が ひ ら き ま す", "F5 C5 C5 C5 F5 F5 F5 Ab5", 1.6)
CHB = {2: "Fm", 3: "Fm", 4: "Fm", 5: "Fm", 6: "Db", 7: "Cm", 8: "Db", 9: "Eb", 10: "Bbm", 11: "Ebs", 12: "Ab", 13: "Db", 14: "Ab", 15: "Cm", 16: "Fm", 17: "Eb", 18: "Eb", 19: "Db", 20: "Eb", 21: "Fm", 22: "AbC", 23: "Db", 24: "Eb", 25: "Fm", 26: "AbC", 27: "Db", 28: "Db"}
CH = {"Fm": ("F1", ("Ab3", "C4", "Eb4", "G4")), "Db": ("Db1", ("Ab3", "C4", "Eb4", "F4")), "Cm": ("C1", ("Bb3", "C4", "Eb4", "G4")), "Eb": ("Eb1", ("Bb3", "Db4", "F4", "G4")), "Bbm": ("Bb0", ("Ab3", "C4", "Db4", "F4")), "Ebs": ("Eb1", ("Ab3", "C4", "Db4", "F4")), "Ab": ("Ab0", ("G3", "Bb3", "C4", "Eb4")), "AbC": ("C1", ("Ab3", "Bb3", "Eb4", "G4"))}
def under(N):
    o = []
    for a, d, p, w, f in N:
        b = int((a - s.head) / (4 * s.b) + 1e-3); P_ = {round(N_(x)) % 12 for x in CH[CHB[b]][1]} | {5, 8, 0}; q = min((x for x in range(3, 10) if round(p - x) % 12 in P_), key=lambda x: abs(x - 4.4)); o.append((a, d, p - q, w, ""))
    return o
def voices(show=False):
    V = {}; g = lambda N, seed=1, kind=os.environ.get("VK", "clear"), **o: st(T.sing(N, TOT, kind, seed=seed, **o)); FLR = F1_ + F3_ + F9_ + F27
    V["lead"] = g(OPEN + FLR + ROOF, 2); V["dl"] = g(ROOF + F9_, 3, glide=.06); V["dr"] = g(ROOF + F9_, 4, glide=.035); V["hs"] = g(under(ROOF + F9_), 6); V["wh"] = g(F1_ + F3_, 5, "soft", mode="whisper"); V["ann"] = g([(a, d, p, w, "") for a, d, p, w, f in ANN], 7); V["ann2"] = g([(a, d, p, w, "0") for a, d, p, w, f in ANN], 8, "cute", mode="robot")
    if show: b = lambda a, z, k="lead": words(V[k], max(0, s.t(a) - .3), s.t(z)); print("声だけ:", b(1, 2.2), "|", b(2, 6), "|", b(6, 10), "|", b(10, 14), "|", b(14, 18), "|", b(18, 19, "ann"), "|", b(19, 23), "|", b(23, 27), "|", b(27, 28.5, "ann"))
    return V
# ==================== 音 ====================
K = {}
def sound(f): K[f.__name__] = f(); return f
def bell(n, sec=1.8, v=1.0):      # 階に着く「チン」・館内放送のチャイム
    u = t_(sec); f = hz(N_(n)); o = np.zeros((len(u), 2)); r = np.random.default_rng(int(N_(n)))
    for k, a, d in ((1, 1, .7), (2.0, .35, .4), (2.76, .3, .28), (5.4, .16, .12), (8.93, .07, .05)):
        for c in (0, 1): o[:, c] += a * np.sin(2 * np.pi * f * k * (1 + (c - .5) * .0009) * u + r.uniform(0, 6)) * np.exp(-u / d)
    return fade((o / np.abs(o).max()).astype(F), .5, 500) * v
@sound
def motor():     # 巻き上げ機: 低い拍（ずっと止まらない）
    u = t_(.24); f = 48 + 85 * np.exp(-u / .011); b = osc(f) * np.exp(-np.maximum(0, u - .04) / .07); a = eq(cut(semi(smp("HDrumL_HitMuted_v2_rr1"), -2), .12, 80), lp(700)); return fade(clip(mixn(st(b.astype(F)) * .9, a * .4), 4, .7), .5, 30)
@sound
def cable(): return fade(eq(semi(smp("Cabasa1_Rub_v1_rr1"), 2), bp(1800, 8000))[:int(.11 * SR)], 25, 60)      # ロープが、すべる音
@sound
def doors():     # 戸が開く「シューッ、コトン」
    u = t_(.85); n = sweep(nz(.85, 5), 900 + 3800 * np.sin(np.pi * (u / .85) ** .7), "bp", 1.0) * (np.sin(np.pi * np.clip(u / .7, 0, 1)) ** 1.5)[:, None].astype(F); th = eq(cut(semi(smp("perc_door"), 2), .2, 140), lp(1400)); o = mixn(n * .8, np.concatenate([np.zeros((int(.6 * SR), 2), F), th * .5])); m = o[:len(n)]; w = np.clip(u / .7, 0, 1)[:, None].astype(F); m2 = m.mean(1, keepdims=True); o[:len(n)] = m2 + (m - m2) * w * 2; return fade(o, 20, 60)
@sound
def kick():
    u = t_(.25); f = 50 + 140 * np.exp(-u / .008) + 30 * np.exp(-u / .036); b = osc(f) * np.exp(-np.maximum(0, u - .035) / .075); a = eq(cut(smp("bd_klub"), .1, 70), lp(2500)); c = eq(cut(smp("bd_tek"), .02, 14), hp(1800)); return fade(clip(mixn(st(b.astype(F)) * .95, a * .3, c * .2), 6, .55), .2, 28)
@sound
def snare():     # 屋上の風を切る音（スネア）
    u = t_(.24); b = osc(188 + 70 * np.exp(-u / .009)) * np.exp(-u / .042); a = eq(cut(smp("sn_dub"), .18, 110), hp(220), pk(5000, 2, .8)); n = eq(nz(.24, 6), bp(1600, 12000)) * np.exp(-u / .05)[:, None].astype(F); return fade(tin(clip(punch(mixn(st(b.astype(F)) * .55, a * .7, n * .14), 5, 0), 5, .55), .12, 1.5, .09)[:int(.3 * SR)], .2, 80)
HT = [fade(eq(cut(smp(n), .055, 36), hp(7000, 3)), .3, 14) for n in ("hat_zild", "hat_tap", "hat_cats", "hat_gem")]; K["hat"] = HT[0]
@sound
def ohat(): return fade(eq(cut(smp("HiHat_HitO_rr1"), .17, 100), hp(6000, 3)), .3, 50)
def low(n, d):   # 地下: いちばん低い音
    u = t_(d); f = hz(N_(n)); x = np.sin(2 * np.pi * f * u) + .4 * np.sin(4 * np.pi * f * u + .5) * np.exp(-u / .15) + .2 * np.sin(6 * np.pi * f * u) * np.exp(-u / .08); y = clip(st(x.astype(F)) * .7, 7, .8, asym=.1); return fade(y * .85 + eq(clip(y, 9, .7), bp(170, 1100)) * .16, 3, 26)
def warmp(n, d): # 3階: 日なたの色の、はじく音
    u = t_(max(d, .3) + .15); f = hz(N_(n)); o = np.zeros((len(u), 2))
    for c in (0, 1): m = 1.8 * np.exp(-u / .07) * np.sin(2 * np.pi * f * u); o[:, c] = np.sin(2 * np.pi * f * (1 + (c - .5) * .002) * u + m) + .4 * np.sin(4 * np.pi * f * u + .5 * m)
    return fade(clip((o * np.exp(-u / .3)[:, None]).astype(F) * .7, 5, .85), 1, 90)
def tine(ch, sec, br=1.0):
    u = t_(sec); o = np.zeros((len(u), 2), F)
    for i, c_ in enumerate(ch): f = hz(N_(c_)); o += pan(st((np.sin(2 * np.pi * f * u + 1.5 * br * np.exp(-u / .2) * np.sin(2 * np.pi * f * u) + .45 * br * np.exp(-u / .03) * np.sin(2 * np.pi * f * 7 * u)) * np.exp(-u / .8)).astype(F)), (-.85, .35, -.35, .85)[i % 4]) * .3
    return fade(o, .8, 60)
def star(n, sec=.9): x = cut(rec("Tubular Glockenspiel", N_(n), 300, 5000), sec, 500); return fade(eq(x, hp(500), hs(8000, 2)), .3, 300)      # 27階: 星
star_ = lambda n, d: star(n, .5)
@sound
def pillow():    # 9階: 雲のふとんに、ぽふっ
    u = t_(.35); n = eq(nz(.35, 7), bp(120, 800)) * (np.exp(-u / .06) * (1 - np.exp(-u / .006)))[:, None].astype(F); b = osc(88 + 40 * np.exp(-u / .03)) * np.exp(-u / .09); return fade(norm(mixn(n * .7, st(b.astype(F)) * .7)), 2, 80)
@sound
def boom(): u = t_(1.2); f = 43.65 + 70 * np.exp(-u / .045); return fade(clip(mixn(st((osc(f) * np.exp(-u / .35)).astype(F)) * .8, eq(cut(semi(smp("BDrumNew_hit_v7_rr2"), -2), 1.0, 650), lp(800)) * .45), 4, .7), 1, 250)
def saws(ch, sec, a0=8000, a1=2000, tau=.09):
    u = t_(sec); o = np.zeros((len(u), 2)); r = np.random.default_rng(9)
    for n in ch:
        for j in range(5): f = hz(N_(n) + r.uniform(-.09, .09)); p_ = (f * u + r.random()) % 1; q = r.uniform(-1, 1); w = 2 * p_ - 1; o[:, 0] += w * np.cos((q + 1) * np.pi / 4); o[:, 1] += w * np.sin((q + 1) * np.pi / 4)
    return sweep(eq((o / (len(ch) * 3)).astype(F), lp(13000), hp(170)), a1 + (a0 - a1) * np.exp(-u / tau), "lp", .75)
def strum(c):
    o = np.zeros((int(.5 * SR), 2), F)
    for i, n in enumerate(c): x = eq(cut(rec("Strumstick/Finger", N_(n), 70, 700), .42, 260), hp(200), pk(3000, 3, .8), hs(6500, 2)); j = int(i * .011 * SR); m = min(len(x), len(o) - j); o[j:j + m] += pan(x, (-.7, .2, .7, -.3)[i % 4])[:m] * .5
    return fade(o, .3, 120)
if __name__ == "__main__" and "kit" in sys.argv: look({**K, "bell": bell("F6"), "low": low("F1", .4), "warmp": warmp("F3", .3), "star": star("F6"), "saws": saws(("Ab3", "C4", "Eb4"), .4)})
RIFF = [(0, 2.6, 0), (3, 1.6, 0), (6, 1.6, 3), (8, 2.6, 5), (11, 2.6, 7), (14, 1.6, 10), (16, 3.6, 12), (20, 1.6, 10), (22, 1.6, 7), (24, 2.6, 5), (27, 1.8, 3), (30, 1.6, -2)]      # 1オクターブ上がって、下りてくる
# ==================== 伴奏 ====================
KT = []
def band(V):
    KT.clear(); t = s.t; P = lambda *a, **k: s.put(*a, **k)
    Uu = st(T.sing([(.05, 3.6, "Ab4", "う", "0")], 3.9, "soft", seed=40))[int(.4 * SR):int(3.4 * SR)]; Aa = st(T.sing([(.05, 3.6, "C5", "あ", "0")], 3.9, "soft", seed=41))[int(.4 * SR):int(3.4 * SR)]; ru = st(T.sing([(.1, .4, "Ab4", "る", "0")], .8, "cute", seed=42))[int(.088 * SR):int(.53 * SR)]; ru = ott(norm(ru), .4)
    def choir(ch, sec, a=60, z=300, src="u"):
        o = 0; S0, b0 = (Uu, 68) if src == "u" else (Aa, 72)
        for i, n in enumerate(ch): y = semi(S0, N_(n) - b0); L_ = int(sec * SR); y = np.tile(np.vstack([y, y[::-1]]), (L_ // (2 * len(y)) + 1, 1))[:L_]; o = o + pan(y, (-.9, .8, -.35, .45)[i % 4])
        return fade(o, a, z) * .5
    lu = lambda n, d: fade(semi(ru, N_(n) - 68)[:int((d * q16 + .06) * SR)], 3, 50); BR = s.b * 4; rif = lambda b, f, tr, base, v=0.0, pp=(-.2, .2), stop=32: [P(tr, f(N_(base) + k, d * q16), t(b, q), v + (0 if q in (0, 8, 16) else -1.5), pp[i % 2]) for i, (q, d, k) in enumerate(RIFF) if q < stop]
    # ---- 動く音: さいしょから屋上まで、ずっと
    for b in range(0, 27):
        for q in (0, 4, 8, 12):
            if b == 0 and q < 8 or b == 18 and q > 11: continue
            P("motor", K["motor"], t(b, q), -2 if b < 2 else 0); (KT.append(t(b, q)) if b < 10 or b >= 14 else None)
        [P("cable", K["cable"], t(b, q), v, -.3) for q, v in ((2, 0), (6, -2), (10, 0), (14, -2), (15, -7))]
    # ---- 0〜1小節: 館内放送のチャイム（リフの頭の4つの音）。「上に まいります」
    [P("chime", bell(n, 2.4), t(0, q), v, p) for q, n, v, p in ((0, "F5", 0, -.2), (4, "Ab5", 0, 0), (8, "Bb5", 0, .1), (12, "C6", 1, .2))]; P("doors", K["doors"][::-1] * .8, t(1, 13), -2); P("tickf", fade(eq(cut(smp("wood_click3_vl1"), .03, 20), hp(1500)), .3, 14), t(1, 15), 0, .4)
    def arrive(b, n): P("chime", bell(n, 2.0), t(b) - 2 * q16, -1, .15); P("doors", K["doors"], t(b) - .25, 0)      # 着く: 「チン」と、戸の音
    # ---- 地下（2〜5小節）: 低い音だけの、コンクリートの部屋
    arrive(2, "F6"); rif(2, low, "f1_riff", "F1"); rif(4, low, "f1_riff", "F1"); [P("f1_tick", HT[1], t(b, q), v, .3) for b in range(2, 6) for q, v in ((2, -4), (3, -9), (6, -4), (10, -4), (11, -8), (14, -4))]; [P("f1_thud", eq(K["snare"], lp(1500)), t(b, q), 0) for b in range(2, 6) for q in (4, 12)]; [P("f1_drip", star(n, .5), t(b, q), -4, p) for b, q, n, p in ((3, 13, "F6", .6), (5, 14, "C6", -.6))]
    # ---- 3階（6〜9小節）: きのうの夕やけ。日なたの色の音、ゆれるテープ
    arrive(6, "F6"); rif(6, warmp, "f3_riff", "F2"); rif(8, warmp, "f3_riff", "F2")
    for b in range(6, 10): c = CH[CHB[b]][1]; [P("f3_ep", tine(c, d * q16, 1.1), t(b, q), v) for q, d, v in ((0, 5.6, 0), (6, 1.6, -3), (10, 5.4, -1))]; [P("f3_strum", strum(c), t(b, q), v, 0) for q, v in ((3, -2), (7, -4), (11, -1), (14, -3))]; [P("f3_shk", fade(eq(cut(smp(("Mid_ShakerDouble_Down_rr1", "Mid_ShakerDouble_Up_rr1")[i % 2]), .08, 50), hp(4200, 3)), .5, 16), t(b, i) + (.012 if i % 2 else 0), (-2, -9, -4, -7)[i % 4], .5) for i in range(16)]; [P("f3_snr", K["snare"], t(b, q), -2) for q in (4, 12)]; P("f3_bass", low(CH[CHB[b]][0], 5.5 * q16), t(b, .8), -1); P("f3_bass", low(CH[CHB[b]][0], 5 * q16), t(b, 9), -2)
    # ---- 9階（10〜13小節）: 雲のふとん。拍が、やわらかく半分になる
    arrive(10, "F6"); rif(10, lu, "f9_riff", "F4", 0, (-.5, .5)); rif(12, lu, "f9_riff", "F4", 0, (-.5, .5))
    for b in range(10, 14): c = CH[CHB[b]][1]; P("f9_pad", choir(c, BR + .2, 200, 400), t(b), 0); P("f9_pad", choir([N_(c[1]) + 12, N_(c[3]) + 12], BR + .2, 300, 400, "a"), t(b), -5); [P("f9_pil", K["pillow"], t(b, q), v) for q, v in ((0, 0), (8, 2), (11, -5))]; P("f9_ep", tine([N_(x) + 12 for x in c[1:]], 1.8, .5), t(b), -2); P("f9_sub", fade(st((np.sin(2 * np.pi * hz(N_(CH[CHB[b]][0]) + (12 if N_(CH[CHB[b]][0]) < 27 else 0)) * t_(BR))).astype(F)), 120, 200), t(b), 0); [P("f9_feather", star(N_(c[i]) + 24, .9), t(b, q), v, p) for q, i, v, p in ((6, 1, -4, .7), (10, 3, -6, -.7), (13, 2, -5, .5))]
    # ---- 27階（14〜17小節）: 星の量り売り。高い音だけの、広い部屋
    arrive(14, "F6"); rif(14, star_, "f27_riff", "F6", 0, (-.6, .6)); rif(16, star_, "f27_riff", "F6", 0, (-.6, .6)); k = 3; PEN = ("F6", "Ab6", "Bb6", "C7", "Eb7", "F7")
    for b in range(14, 18):
        c = CH[CHB[b]][1]; [P("f27_hat", HT[i % 4], t(b, q), v, .3) for i, (q, v) in enumerate(((0, -3), (2, 0), (3, -6), (5, -4), (6, 0), (8, -4), (10, 0), (11, -5), (13, -3), (14, 0), (15, -7)))]; [P("f27_tick", fade(eq(K["snare"], hp(1800)), .3, 40), t(b, q), v) for q, v in ((4, 0), (12, 0), (15, -9))]; [P("f27_ep", tine([N_(x) + 12 for x in c], d * q16, 1.4), t(b, q), v) for q, d, v in ((0, 2.6, 0), (3, 2.6, -2), (6, 1.6, -3), (10, 4, -1))]; P("f27_pad", choir([N_(x) + 12 for x in c[1:]], BR + .1, 60, 300, "a"), t(b), 0)
        for q in range(16):
            if R.random() < .42: k = int(np.clip(k + R.choice([-2, -1, 1, 2]), 0, 5)); P("f27_glit", star(PEN[k], .4), t(b, q), R.normal(-4, 2), R.uniform(-1, 1))
    # ---- 18小節: 「つぎは 屋上です」
    [P("chime", bell(n, 1.6), t(18, q), -3, 0) for q, n in ((0, "F5"), (4, "Ab5"), (8, "Bb5"), (12, "C6"))]; P("tension", choir(("C4", "Eb4", "G4", "Bb4"), 3.4 * s.b, 400, 60), t(18), 0); [P("f27_hat", HT[i % 4], t(18, i), -12 + i * .5, .3) for i in range(13)]; P("chime", bell("F6", 2.0), t(18, 14), 2, 0)
    # ---- 屋上（19〜26小節）: ぜんぶの高さが、いっせいに
    P("boom", K["boom"], t(19), 2); P("boom", K["boom"], t(23), 0); P("sweepo", eq(smp("BellTree_Stroke_3"), hp(2200))[:int(2.0 * SR)], t(19) - .1, 0, 0); P("sweepo", eq(smp("BellTree_Stroke_6"), hp(2200))[:int(2.0 * SR)], t(23) - .1, -3, 0)
    for b in range(19, 27):
        r, c = CH[CHB[b]]; stop = 16 if b != 26 else 12
        [P("kick", K["kick"], t(b, q), 0) for q in (0, 4, 8, 12) if q < stop]; [P("snare", K["snare"], t(b, q), v) for q, v in ((4, 0), (12, 0), (15, -12), (7, -14)) if q < stop]; [P("ohat", K["ohat"], t(b, q), v, -.3) for q, v in ((2, 0), (6, 0), (10, 0), (14, 0)) if q < stop]; [P("hat", HT[i % 4], t(b, i), (-6, -10, -99, -8)[i % 4], .4) for i in range(stop) if i % 4 != 2]; [P("jing", fade(eq(cut(smp("Tamb1_Hit_v1"), .12, 80), hp(4500, 3)), .3, 40), t(b, q), v, .5) for q, v in ((0, -8), (3, -5), (6, -8), (8, -8), (11, -5), (14, -6)) if q < stop]
        for q, d, k_, v in ((1.2, 1.6, 0, 0), (3, .9, 12, -2), (5.2, 1.6, 0, 0), (7, .9, 12, -2), (9.2, 1.6, 0, 0), (11, .9, 7, -2), (13.2, 1.6, 0, 0), (15, .9, 12, -2)):
            if q < stop: P("bass", low(N_(r) + (12 if N_(r) < 27 else 0) + k_, d * q16), t(b, q), v)
        [P("stab", fade(clip(saws(c, d * q16) * .5 + choir(c, d * q16, 4, 30, "a") * 1.1, 2, .9), 2, 45), t(b, q), v) for q, d, v in ((0, 2.6, 0), (3, 2.6, -1), (6, 1.7, -3), (10, 2.6, -1), (13, 2.4, -2)) if q < stop]; [P("ep", tine([N_(x) + 12 for x in c[1:]], d * q16, 1.2), t(b, q), v) for q, d, v in ((0, 5, 0), (6, 3.6, -2), (10, 5.4, -1)) if q < stop]; P("wide", choir([N_(x) + 12 for x in c[:3]], stop * q16, 20, 100, "a"), t(b), 0)
    for b in (19, 21, 23, 25): sp = 32 if b != 25 else 28; rif(b, warmp, "r_mid", "F3", 0, (-.7, .7), sp); rif(b, lu, "r_voc", "F4", 0, (.4, -.4), sp); rif(b, star_, "r_top", "F6", 0, (-.9, .9), sp)
    k = 2
    for b in range(19, 27):
        for q in range(16 if b < 26 else 12):
            if R.random() < .3: k = int(np.clip(k + R.choice([-2, -1, 1, 2]), 0, 5)); P("glit", star(PEN[k], .4), t(b, q), R.normal(-4, 2), R.uniform(-1, 1))
    # ---- 27〜28小節: 「ドアが 開きます」。外の空気
    P("boom", K["boom"], t(27), 1); KT.append(t(27)); P("open", choir(("Ab3", "C4", "Eb4", "G4"), 2.2 * BR, 40, 2200, "a"), t(27), 0); P("open", choir(("F4", "Bb4", "C5", "Eb5"), 2.2 * BR, 500, 2200), t(27), 0); P("ep", tine(("Db3", "Ab3", "F4", "C5", "G5"), 4.0, .9), t(27), 3); P("last", fade(st((np.sin(2 * np.pi * hz(N_("Db2")) * t_(2 * BR))).astype(F)), 20, 1600), t(27), 0); [P("chime", bell(n, 2.6), t(28, q), v, p) for q, n, v, p in ((0, "F6", 0, .1), (6, "C6", -6, -.5), (8, "G6", -8, .5))]; P("doors", K["doors"], t(28) + .1, 0)
def mixdown(V, out, log=print):
    t = s.t; X = {k: pad(st(v), s.n) for k, v in s.T.items() if np.abs(v).max() > 1e-6}
    def lv(x, L_): l = lufs(x); return x * dB(L_ - l) if l > -69 else x
    kt = sorted(KT); kr = [q for q in kt if q >= t(19) - .01]; D_ = lambda x, a=.5, h=.02, r=.13: s.duck(x, kr, a, h, r); rv = lambda x, a, sec, **k: x + hall(x, sec, **k)[:s.n] * a
    LV = dict(motor=-24, cable=-37, chime=-25, doors=-32, tickf=-34, f1_riff=-18, f1_tick=-31, f1_thud=-27, f1_drip=-31, f3_riff=-22, f3_ep=-22, f3_strum=-26, f3_shk=-34, f3_snr=-25, f3_bass=-21, f9_riff=-25, f9_pad=-24, f9_pil=-22, f9_ep=-26, f9_sub=-23, f9_feather=-30, f27_riff=-25, f27_hat=-32, f27_tick=-27, f27_ep=-24, f27_pad=-29, f27_glit=-31, tension=-26, boom=-24, sweepo=-34, kick=-18, snare=-20.5, ohat=-32, hat=-35, jing=-34, bass=-20.5, stab=-25.5, ep=-24.5, wide=-30, r_mid=-26.5, r_voc=-28, r_top=-29.5, glit=-33, open=-22, last=-24)
    FX = {"motor": lambda x: eq(x, pk(95, 4, .8)), "kick": lambda x: eq(x, pk(95, 4.5, .8)), "cable": lambda x: rv(x, .1, .8), "chime": lambda x: rv(x, .4, 2.6, lo=500, hi=9000), "doors": lambda x: rv(x, .15, 1.0), "f1_riff": lambda x: s.duck(body(x, BODY), kt, .8, .012, .05), "f1_thud": lambda x: rv(x, .35, 1.1, lo=150, hi=3500), "f1_tick": lambda x: rv(x, .3, 1.0, lo=300, hi=5000), "f1_drip": lambda x: rv(x, .6, 2.0), "f3_ep": lambda x: pad(warp(ott(x, .3), 11, .5, 2.5, 3), s.n), "f3_strum": lambda x: rv(x, .14, 1.0), "f3_bass": lambda x: s.duck(body(x, BODY), kt, .85, .012, .06), "f3_snr": lambda x: eq(rv(x, .2, 1.0), lp(7000)), "f9_riff": lambda x: rv(x, .5, 3.6, lo=400), "f9_pad": lambda x: rv(eq(x, hp(180)), .5, 4.2, lo=300), "f9_pil": lambda x: rv(x, .25, 2.4, lo=120), "f9_ep": lambda x: rv(x, .4, 3.4), "f9_sub": lambda x: body(x, .8), "f9_feather": lambda x: rv(x, .7, 4.0, lo=900), "f27_riff": lambda x: rv(x, .4, 3.0, lo=900, hi=13000), "f27_tick": lambda x: rv(x, .3, 2.4, lo=800), "f27_ep": lambda x: rv(ott(x, .25), .3, 2.8, lo=500), "f27_pad": lambda x: rv(eq(x, hp(450)), .5, 3.8, lo=600), "f27_glit": lambda x: rv(x, .6, 3.6, lo=1200, hi=13000), "tension": lambda x: rv(eq(x, hp(200)), .2, 2.0),
          "bass": lambda x: D_(body(x, BODY), .9, .012, .05), "snare": lambda x: rv(x, .1, 1.2, lo=500), "stab": lambda x: D_(rv(ott(x, .3), .1, 1.2, lo=500), .4), "ep": lambda x: D_(rv(ott(x, .25), .14, 1.8, lo=400), .4), "wide": lambda x: D_(far(eq(x, hp(300)), .45, 3.0)[:s.n], .6, .02, .18), "r_mid": lambda x: D_(rv(x, .1, 1.4), .3), "r_voc": lambda x: rv(x, .25, 2.2, lo=500), "r_top": lambda x: rv(x, .35, 2.6, lo=900, hi=13000), "glit": lambda x: rv(x, .5, 3.0, lo=1200, hi=13000), "open": lambda x: rv(eq(x, hp(160)), .4, 4.5, lo=300), "sweepo": lambda x: rv(x, .4, 2.6, hi=13000), "jing": lambda x: rv(x, .12, 1.0)}
    M = {k: lv(pad(FX.get(k, lambda x: x)(x), s.n), LV.get(k, -26) + DLV.get(k, 0)) for k, x in X.items()}
    for f_, (a, z) in FL.items():      # 戸: 開くと、まん中から左右へ。閉まると、細くなる
        i0, i1 = int((t(a) - .02) * SR), int(t(z) * SR); u = np.arange(i1 - i0) / SR; T_ = i1 / SR - i0 / SR; o_ = np.clip(u / .55, 0, 1) ** 1.3 * np.clip((T_ - u) / .34, 0, 1); fq = 260 * (17000 / 260) ** np.clip(o_ * 1.25, 0, 1)
        for k in [k for k in M if k.startswith(f"f{f_}_")]:
            y = M[k][i0:i1].copy(); m = y.mean(1, keepdims=True); y = m + (y - m) * o_[:, None].astype(F); y = sweep(y, fq, "lp", .72); j1 = min(s.n, i1 + SR); tail = M[k][i1:j1] * np.linspace(.5, 0, j1 - i1)[:, None].astype(F) ** 2; w = np.zeros_like(M[k]); w[i0:i1] = y; w[i1:j1] = tail * .3; M[k] = w * dB({27: 3, 9: 1.2}.get(f_, 0))
    M["chime"] = M["chime"] * s.ramp([(0, 4), (t(1, 12), 4), (t(1, 13), 0), (s.n / SR, 0)])
    ld = lv(eq(st(vox(V["lead"])), *VEQ), VLV); sd = {k: lv(eq(st(vox(V[k], 4, .4)), hp(230), hs(5000, 1.5)), -18) for k in ("dl", "dr")}; dbl = pan(sd["dl"], -.92) + pan(sd["dr"], .92); hs_ = lv(eq(st(vox(V["hs"], 2, .3)), hp(230)), -18); wh = lv(eq(st(V["wh"]), hp(1300)), -18)
    an = st(V["ann"]) + st(V["ann2"]) * .35; an = lv(eq(clip(eq(an / np.abs(an).max(), hp(420, 3), lp(4500, 3)), 7, .7), hp(350), lp(5200)), -13); an = an + hall(an, 1.5, 60, 400, 4500)[:s.n] * .13
    near = s.ramp([(0, 0), (t(2), -1), (t(6), 0), (t(10) - .02, 0), (t(10), 4), (t(14) - .02, 4), (t(14), 3.5), (t(18), 3.5), (t(19), 1), (s.n / SR, 1)])
    vo = ld + dbl * dB(-6) + hs_ * dB(-6.5) + wh * dB(-13); vo += hall(ld + hs_ * .4, 2.4, 30, 420, 7500)[:s.n] * .07 * near + tin(ld, 1.0, 2.0, .12)[:s.n] * .03
    e = envf(vo + an * .7, 5, 140); e = np.clip((20 * np.log10(e + 1e-6) + 34) / 14, 0, 1); keep = ("kick", "bass", "snare", "boom", "motor", "f1_riff", "f3_bass", "f9_sub", "chime", "doors", "last"); mus = sum(M[k] for k in M if k not in keep); mid = eq(mus, bp(750, 5200, 1)); mus = mus - mid * (1 - dB(-5.5 * e))[:, None].astype(F); wd = pan(pad(warp(eq(mus, hp(500)), 5, .31, .6, 11), s.n), 0, 1.5) * np.array([1, -1], F); mus = mus + wd * .2 * (np.arange(s.n) / SR > t(19))[:, None]
    mx = clip(M["kick"] + M["snare"], 1.5, .5) + sum(M[k] for k in keep if k not in ("kick", "snare")) + mus
    g = s.ramp([(0, 0), (t(18, 13) - .004, 0), (t(18, 13.3), -30), (t(18, 13.9), -30), (t(18, 14), 0), (t(26, 12) - .004, 0), (t(26, 12.4), -30), (t(27) - .004, -30), (t(27), 0), (s.n / SR, 0)]); mx = mx * g + an
    [log(f"  歌−伴奏 {a_}-{z_}小節 {lufs(vo[int(t(a_) * SR):int(t(z_) * SR)]) - lufs(mx[int(t(a_) * SR):int(t(z_) * SR)]):.1f}dB") for a_, z_ in ((2, 6), (6, 10), (10, 14), (14, 18), (19, 23), (23, 27))]
    y = mx + vo; y = fade(y[:s.n], 1, 1500); y = master(y, -13.5, tone=TONE, log=log, bal=LIKED, wide=-8.0); sf.write(out, y, SR, subtype="PCM_24"); return y, M, vo
BODY = 1.2; VLV = -12.2; VEQ = [pk(2700, -2.0, .7), hs(5500, -1.5)]; DLV = {}; TONE = [ls(95, -.5), pk(260, -1.0, .8), hs(9500, 1.0)]
if __name__ == "__main__" and "voice" in sys.argv: voices(True)
if __name__ == "__main__" and ("mix" in sys.argv or "abl" in sys.argv):
    import time; t0 = time.time(); V = voices(); band(V); print("音の種類", len(s.T) + 5, "作るのに", round(time.time() - t0), "秒")
    if "mix" in sys.argv: y, M, vo = mixdown(V, sys.argv[sys.argv.index("mix") + 1]); print("長さ", round(len(y) / SR, 1), "秒", round(time.time() - t0), "秒")
    if "abl" in sys.argv:
        y, M, vo = mixdown(V, W + "/x.flac", log=lambda *k: None)
        for r_ in sys.argv[sys.argv.index("abl") + 1:]: a, z = [int(v) for v in r_.split("-")]; ablate(M, vo, int(s.t(a) * SR), int(s.t(z) * SR), TONE, r_)
