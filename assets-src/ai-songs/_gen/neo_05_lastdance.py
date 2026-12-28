#!/usr/bin/env python3
# neo-05「ラストダンス」（仮・一から作り直し）— 重音テト。172・変ホ長調
# 2026-12-29 2:51「全部一から作り直しましょう。多分、既存の物に引っ張られすぎてる。」 2:54「深みが欲しいから、音源20種類ぐらい使うようにして。」
# 物語: 落ちてきた流れ星の手を、雲の上で受けとめた。朝が来たら、燃えつきてしまうという。だから、いっしょに落ちていく。願いごとは、しない。もう、かなっているから
# 作り方: 「床のない曲」から作る。雲の上には、地面がない。だから、前半には、低い音が、ひとつもない。足音も、ふわっとした雲の音
#   サビで、ふたりが落ちはじめたとき、はじめて低い音が鳴る。低い音は、16小節かけて、2小節に1段ずつ、ラ♭からラ♭まで、まるまる1オクターブ落ちつづける。上の和音は、ずっと同じ（同じ景色が、下の音のせいで、ちがう色に見える）
#   はじめと終わりは、歌だけの和音（5人のテト）。「つかまえた」で始まり、「もう、かなってる」で、ぜんぶの音が消える
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools/neo"))
from voice import *
import neo
BPM = 172; W = "/tmp/neo5"; os.makedirs(W, exist_ok=True); s = Song(BPM, 38, tail=1.8); q16 = s.b / 4; T = Teto(); R = np.random.default_rng(5); TOT = s.n / SR
N_ = lambda n: float(n2m(n) if isinstance(n, str) else n)
t_ = lambda sec: np.arange(int(sec * SR)) / SR
osc = lambda f, ph=0.0: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, np.shape(f))) / SR + ph)
nz = lambda sec, seed=1: np.random.default_rng(seed).standard_normal((int(sec * SR), 2)).astype(F)
K = {}
def sound(f): K[f.__name__] = f(); return f
@sound
def cloud():     # 1 雲をふむ足（低い所のない「ふわっ」）
    u = t_(.24); n = eq(nz(.24, 3), bp(170, 900)) * (np.exp(-u / .045) * (1 - np.exp(-u / .003)))[:, None].astype(F); b = osc(190 + 80 * np.exp(-u / .02)) * np.exp(-u / .05); return fade(norm(mixn(n * .8, st(b.astype(F)) * .5)), .5, 60)
@sound
def puff():      # 2 息（テトの「ふ」）を短く切った、軽いスネア
    x = st(T.sing([(.1, .22, "C5", "ふ", "")], .6, "soft", mode="whisper", seed=5)); i = int(np.argmax(np.abs(x).max(1) > .2 * np.abs(x).max())); x = eq(x[i:i + int(.13 * SR)], hp(900), pk(3800, 4, .8)); r = eq(cut(smp("sn_generic"), .09, 60), hp(1400)); return fade(norm(mixn(x / np.abs(x).max() * .7, r * .5)), .5, 50)
SH = [fade(eq(cut(smp(n), .075, 48), hp(5000, 3)), .4, 16) for n in ("Mid_ShakerHighFaster_Down_rr1", "Mid_ShakerHighFaster_Up_rr1", "Mid_ShakerHighFaster_Down_rr2", "Mid_ShakerHighFaster_Up_rr2")]; K["dust"] = SH[0]      # 3 星のちり
@sound
def kick():      # 4 落ちはじめてから鳴る、低い太鼓
    u = t_(.22); f = 54 + 150 * np.exp(-u / .007) + 34 * np.exp(-u / .032); b = osc(f) * np.exp(-np.maximum(0, u - .03) / .06); c = eq(cut(smp("bd_tek"), .03, 20), hp(1200)); return fade(clip(mixn(st(b.astype(F)) * .95, c * .22), 6, .55), .2, 25)
@sound
def snare():     # 5 スネア: 皮＋金物＋短い雑音
    u = t_(.2); b = osc(196 + 60 * np.exp(-u / .01)) * np.exp(-u / .045); a = eq(cut(semi(smp("sn_dolf"), 1), .17, 100), hp(250), pk(5200, 2, .8)); n = eq(nz(.2, 6), bp(1800, 11000)) * np.exp(-u / .05)[:, None].astype(F); return fade(clip(punch(mixn(st(b.astype(F)) * .55, a * .7, n * .16), 5, 0), 5, .55), .2, 40)
HT = [fade(eq(cut(smp(n), .06, 40), hp(7000, 3)), .3, 14) for n in ("hat_zild", "hat_cats", "hat_tap", "hat_snap")]; K["hat"] = HT[0]      # 6
@sound
def ride(): return fade(eq(cut(smp("ride_via"), .5, 340), hp(3500)), .3, 200)      # 7
def tw(n, v=1.0, sec=1.1):      # 8 星（細い筒の鉄琴。録音）
    x = rec("Tubular Glockenspiel", N_(n), 200, 5000); return fade(eq(cut(x, sec, 600), hp(350)), .3, 350) * v
def lite(n, sec=1.3, br=.55, v=1.0):      # 9 光の糸（計算で作った、張った糸をはじく音。倍音ほど早く消える）
    u = t_(sec); f = hz(N_(n)); o = np.zeros((len(u), 2)); r = np.random.default_rng(int(N_(n) * 7))
    for k in range(1, 15):
        fk = f * k * (1 + .00018 * k * k)
        if fk > 16000: break
        a = np.sin(np.pi * k * .19) / k ** (1.35 - br * .7); d = .75 / (1 + .32 * k) * (440 / f) ** .3
        for c in (0, 1): o[:, c] += a * np.sin(2 * np.pi * fk * (1 + (c - .5) * .0009) * u + r.uniform(0, 6)) * np.exp(-u / d)
    c = eq(nz(.012, 2), hp(2500)) * .1; o = o / np.abs(o).max(); return fade(mixn(o.astype(F), c), .3, 300) * v
def reese(n, d, a0=260, a1=620, v=1.0):      # 10 落ちていく低音（うなる、太い音。角は丸く）
    u = t_(d); o = np.zeros((len(u), 2))
    for c in (0, 1):
        for det, ph in ((-.11, 0), (0, 2), (.12, 4)): f = hz(N_(n) + det * (1 if c else -1)); p = (f * u + ph / 6) % 1; o[:, c] += 2 * p - 1
    y = eq((o / 3).astype(F), lp(5000)); y = sweep(y, a0 + (a1 - a0) * (.5 - .5 * np.cos(2 * np.pi * u / d)), "lp", 1.1); return fade(clip(eq(y, hp(70)), 2, .9), 8, 40) * v
def sub(n, d, n1=None): u = t_(d); a, b = N_(n), N_(n1 if n1 is not None else n); f = hz(a + (b - a) * np.clip((u - d + .16) / .14, 0, 1)); x = osc(f) + .2 * osc(2 * f, .5); return fade(clip(st(x.astype(F)) * .85, 4, .85), 5, 26)      # 11
def pno(n, v=.5, sec=1.6): return keys("knight", N_(n), v, sec)      # 12 古いピアノ
@sound
def fall():      # 13 落ちる風（高い所から、低い所へ）
    u = t_(1.5); f = 7000 * (260 / 7000) ** (u / 1.5) ** .8; return fade(sweep(sweep(nz(1.5, 9), f, "bp", 1.6), f * 1.3, "lp", .8) * np.interp(u, [0, .9, 1.35, 1.5], [.1, .8, 1, .2])[:, None].astype(F), 60, 60)
@sound
def drop():      # 14 床がぬける
    u = t_(1.1); f = 34 + 92 * np.exp(-u / .26); return fade(clip(st((osc(f) * np.exp(-u / .5)).astype(F)), 4, .8), 3, 200)
if __name__ == "__main__" and "kit" in sys.argv: look({**K, "tw": tw("G5"), "lite": lite("Eb5"), "lite4": lite("Bb4"), "reese": reese("Ab1", .8), "sub": sub("Ab1", .8), "pno": pno("G4")})
# ==================== 歌 ====================
def L(bar, items, late=0.0): return [(s.t(bar, a) + late, d * q16 * .97, N_(p), w, (f[0] if f else "")) for a, d, p, w, *f in items]
def LP(bar, ws, ps, R_, fl={}): return L(bar, [(a, d, p, w, fl.get(i, "")) for i, (w, p, (a, d)) in enumerate(zip(ws.split(), ps.split(), R_))])
CAP = [("つ", 0, 2.7, "Bb4 F4 Eb4 Bb3 Ab3"), ("か", 3, 4.7, "C5 G4 Eb4 C4 Ab3"), ("ま", 8, 3.6, "Eb5 Bb4 F4 D4 Bb3"), ("え", 11.5, 4.2, "F5 C5 G4 Eb4 C4"), ("た", 16, 12, "G5 D5 Bb4 F4 Ab3")]
FIN = [("も", 0, 2.8, "Eb5 Bb4 G4 Eb4 Ab3"), ("お", 3, 4.6, "G5 D5 Bb4 F4 Ab3"), ("か", 8, 2.8, "F5 C5 Ab4 Eb4 C4"), ("なっ", 11, 2.8, "Eb5 C5 G4 D4 Bb3"), ("て", 14, 2.8, "D5 Bb4 F4 D4 Bb3"), ("る", 17, 26, "Eb5 Bb4 G4 D4 Ab3")]
A5 = [(0, 4), (4, 2), (6, 2), (8, 3), (11, 5)]; A6 = [(0, 4), (4, 2), (6, 2), (8, 3), (11, 2), (13, 3)]; B5 = [(17, 1), (18, 2), (20, 4), (24, 3), (27, 5)]; B4 = [(16, 3), (19, 3), (22, 4), (26, 6)]
VERSE = LP(6, "お ち て き た", "Bb4 G4 F4 Eb4 F4", A5) + LP(6, "き み の て を", "G4 Bb4 C5 Bb4 G4", B5, {4: "\\"}) + LP(8, "く も の う え で", "Bb4 G4 F4 Eb4 F4 G4", A6) + LP(8, "う け と め た", "Bb4 C5 Eb5 D5 Bb4", B5, {2: "/"}) \
      + LP(10, "く つ を ぬ い で", "C5 Bb4 G4 F4 G4 Bb4", A6) + LP(10, "お ど ろ お か", "C5 Eb5 F5 Eb5 C5", B5, {4: "\\"}) + LP(12, "し た に ま ち が", "C5 Bb4 G4 F4 G4 Bb4", A6) + LP(12, "ひ かっ て る", "Eb5 F5 G5 F5", B4, {2: "/"})
PRE = LP(14, "あ さ が き た ら", "G4 G4 Ab4 Bb4 C5 Bb4", A6) + LP(14, "も え つ き る っ て".replace("る っ", "るっ"), "C5 D5 Eb5 D5 C5 Bb4", [(17, 1), (18, 2), (20, 3), (23, 3), (26, 2), (28, 4)]) \
    + LP(16, "そ ん な か お で", "C5 C5 D5 Eb5 F5 Eb5", A6) + LP(16, "わ ら わ な い で", "G5 F5 Eb5 D5 Eb5 F5", [(17, 1), (18, 2), (20, 3), (23, 2), (25, 1.4), (26.6, 3)], {5: "\\"})
SN = [(0, 1), (1, 3), (4, 1), (5, 3), (8, 1), (9, 3), (12, 1), (13, 3)]      # くる・くる: 短い＋長い（スコットランドのはずみ）
HOOK = LP(18, "く る く る く る く る", "Eb5 G5 Eb5 F5 C5 Eb5 Bb4 C5", SN) + LP(19, "ひ か り の", "Bb4 C5 Eb5 F5", [(0, 3), (3, 3), (6, 2), (8, 6)]) + LP(20, "お を ひ い て", "G5 F5 Eb5 F5 C5", [(0, 2), (2, 2), (4, 3), (7, 3), (10, 12)], {4: "~"}) \
     + LP(22, "き ら き ら き ら き ら", "Eb5 G5 Eb5 F5 D5 Eb5 C5 D5", SN) + LP(23, "こ ぼ れ て", "C5 D5 Eb5 G5", [(0, 3), (3, 3), (6, 2), (8, 6)]) + LP(24, "き え て い く", "Ab5 G5 Eb5 F5 Eb5", [(0, 2), (2, 2), (4, 3), (7, 3), (10, 12)], {0: "/", 4: "\\"}) \
     + LP(26, "お ち て も お ち て も", "G5 Bb5 G5 F5 Eb5 G5 F5 Eb5", [(0, 1), (1, 3), (4, 2), (6, 2), (8, 1), (9, 3), (12, 2), (14, 2)]) + LP(27, "き み と な ら", "C5 Eb5 F5 G5 F5", [(0, 3), (3, 3), (6, 2), (8, 3), (11, 4)]) + LP(28, "こ わ く な い", "Eb5 F5 G5 C5 Bb4", [(0, 2), (2, 2), (4, 3), (7, 3), (10, 12)], {4: "~"}) \
     + LP(30, "ね が い ご と は", "G5 F5 Eb5 F5 G5 Bb5", [(0, 3), (3, 3), (6, 2), (8, 3), (11, 3), (14, 12)], {5: "/"})
def stack(P_, bar, j): return L(bar, [(a, d, ps.split()[j], w) for w, a, d, ps in P_])
def voices(show=False):
    V = {}; g = lambda N, seed=1, kind="clear", **o: st(T.sing(N, TOT, kind, seed=seed, **o)); MAIN = VERSE + PRE + HOOK
    V["lead"] = g(stack(CAP, 0, 0) + MAIN + stack(FIN, 32, 0), 2); V["dl"] = g(HOOK, 3, glide=.06); V["dr"] = g(HOOK, 4, glide=.035)
    for j in range(1, 5): V[f"c{j}"] = g(stack(CAP, 0, j) + stack(FIN, 32, j), 10 + j, mode="robot")
    lo = {"Bb5": "G5", "Ab5": "F5", "G5": "Eb5", "F5": "C5", "Eb5": "C5", "D5": "Bb4", "C5": "Ab4", "Bb4": "F4", "G4": "Eb4", "F4": "C4", "Eb4": "Bb3", "Ab4": "F4"}; nm = {v: k for k, v in ((k, N_(k)) for k in lo)}
    V["hs"] = g([(a, d, N_(lo[nm[p]]), w, "") for a, d, p, w, _ in HOOK], 6); V["air"] = g([(a, d, p, w, f) for a, d, p, w, f in VERSE + PRE], 7, "soft", mode="whisper")
    if show: b = lambda a, z: words(V["lead"], max(0, s.t(a) - .3), s.t(z)); print("声だけ:", b(0, 2), "|", b(6, 10), "|", b(10, 14), "|", b(14, 18), "|", b(18, 22), "|", b(22, 26), "|", b(26, 30), "|", b(30, 32), "|", b(32, 35))
    return V

# ==================== 伴奏 ====================
KT = []; ST = []
PADS = {"A": ("Bb3", "Eb4", "F4", "C5"), "B": ("Ab3", "Eb4", "G4", "C5"), "C": ("Bb3", "D4", "G4", "C5"), "D": ("Ab3", "D4", "F4", "Bb4")}
def band(V):
    KT.clear(); ST.clear(); t = s.t; P = lambda *a, **k: s.put(*a, **k)
    A = st(T.sing([(.05, 3.6, "Bb4", "あ", "0")], 3.9, "soft", seed=34))[int(.4 * SR):int(3.4 * SR)]; ra = st(T.sing([(.1, .4, "Bb4", "ら", "0")], .8, "cute", seed=23))[int(.088 * SR):int(.53 * SR)]; ra = ott(norm(ra), .5)
    def choir(ch, sec, a=260, z=600):
        o = 0
        for i, n in enumerate(ch): y = semi(A, N_(n) - 70); L_ = int(sec * SR); y = np.tile(np.vstack([y, y[::-1]]), (L_ // (2 * len(y)) + 1, 1))[:L_]; o = o + pan(y, (-.85, .75, -.3, .4)[i % 4])
        return fade(o, a, z) * .5
    li = lambda b, ev, g=0.0: [P("lite", lite(n), t(b, q) + R.normal(0, .002), g + (v[0] if v else 0), (-.5, .5)[i % 2]) for i, (q, n, *v) in enumerate(ev)]
    twk = lambda b, ev, g=0.0: [P("tw", tw(N_(n) + 12), t(b, q), g + (v[0] if v else 0), (.6, -.6)[i % 2]) for i, (q, n, *v) in enumerate(ev)]
    chop = lambda b, ev, g=0.0: [P("chop", fade(semi(ra, N_(n) - 70)[:int((d * q16 + .05) * SR)], 2, 40), t(b, q), g, (-.45, .45)[i % 2]) for i, (q, n, d) in enumerate(ev)]
    pian = lambda b, ev, g=0.0: [P("piano", pno(n, .42 + .1 * (i == 0), 1.9), t(b, q) + i * .007 + R.normal(0, .003), g + (v[0] if v else 0), -.35 + (N_(n) - 48) / 50) for q, ns, *v in ev for i, n in enumerate(ns.split())]
    PEN = ("Bb5", "C6", "Eb6", "F6", "G6", "Bb6")
    def glit(b0, b1, dens, g=0.0):      # 星くず: 決まった形をくり返さず、五つの音の中で、またたく
        k = 3
        for b in range(b0, b1):
            for q in range(0, 16):
                if R.random() < dens: k = int(np.clip(k + R.choice([-2, -1, 1, 2]), 0, 5)); P("glit", tw(PEN[k], 1, .5), t(b, q), g + R.normal(-3, 2.5), R.uniform(-1, 1))
    def air(b, full=True, g=0.0):      # 床のない、雲の上の拍
        for q, v in ((0, 0), (10, -2)): P("cloud", K["cloud"], t(b, q), v + g)
        for q, v in ((4, 0), (12, 0), *(((15, -9),) if b % 2 else ())): P("puff", K["puff"], t(b, q), v + g, .1)
        [P("dust", SH[i % 4], t(b, i) + (.006 if i % 2 else 0), (-1, -10, -4, -8)[i % 4] + R.normal(0, .9) + g, .55) for i in range(16) if full or i % 2 == 0]
        if full: [P("hat", HT[k], t(b, q), v + g, -.5) for q, k, v in ((2, 0, -4), (6, 1, -5), (7, 2, -10), (14, 0, -4))]
    # ---- 0〜1小節: 歌だけの和音「つかまえた」。はるか遠くに、星がひとつ
    twk(1, ((0, "G5", -4),)); P("far", choir(("Ab3", "D4", "F4", "Bb4"), 5 * s.b), t(1), -4)
    # ---- 2〜5小節: 雲の上。くるくる回る、光の糸
    M1 = [(0, "Eb5", -5), (1, "G5"), (4, "Eb5", -6), (5, "F5"), (8, "C5", -6), (9, "Eb5"), (12, "Bb4", -6), (13, "C5")]; M2 = [(0, "Eb5", -5), (1, "Bb5"), (4, "Eb5", -6), (5, "G5"), (8, "D5", -6), (9, "F5"), (12, "C5", -6), (13, "Eb5")]
    li(2, M1); li(3, ((3, "F5"), (8, "G5", -2), (11, "Bb5"), (14, "G5", -4))); li(4, M2); li(5, ((3, "C6"), (8, "Bb5", -2), (11, "F5"), (14, "G5", -4))); twk(3, ((3, "F5", -3),)); twk(5, ((3, "C6", -5),)); twk(2, ((1, "G5", -6), (9, "Eb5", -7))); twk(4, ((1, "Bb5", -6), (9, "F5", -7)))
    for b in range(2, 6): air(b)
    P("pad", choir(PADS["A"], 8 * s.b), t(2)); P("pad", choir(PADS["B"], 8 * s.b), t(4)); glit(2, 6, .14); chop(3, ((8, "Bb5", 1.6), (10, "G5", 1.6), (14, "F5", 1.8)), -2); chop(5, ((8, "Bb5", 1.6), (10, "C6", 1.6), (14, "G5", 1.8)), -2)
    # ---- 6〜13小節
    for b in range(6, 14): air(b, b >= 10, -1)
    for b, k in ((6, "A"), (8, "B"), (10, "C"), (12, "D")): P("pad", choir(PADS[k], 8 * s.b), t(b), -1)
    li(6, ((3, "Bb4"), (13, "F4", -3))); li(7, ((12, "C5"), (14, "Eb5", -3), (15, "F5", -2))); li(8, ((3, "C5"), (10, "G4", -4))); li(9, ((11.5, "G5"), (13, "Eb5", -3), (14.5, "C5", -3))); li(10, ((2, "G4"), (7, "D5", -3), (13, "Bb4", -3))); li(11, ((12, "Bb5"), (13, "G5", -3), (15, "F5", -3))); li(12, ((3, "F5"), (10, "D5", -3))); li(13, ((8, "Bb4"), (11, "D5", -2), (12, "F5", -2), (14, "Bb5", -1)))
    twk(7, ((13, "Bb5", -4),)); twk(9, ((13, "C6", -5),)); twk(11, ((13, "F6", -6),)); glit(6, 14, .07, -2); chop(11, ((13, "F5", 1), (14, "G5", 1), (15, "Bb5", 1)), -5)
    # ---- 14〜17小節: 朝が来たら。拍が消えて、ピアノが、はじめて人の手の音で鳴る
    pian(14, ((0, "C3 G3 Eb4 Bb4"), (6, "Eb4 G4 D5", -4), (12, "G3 Eb4 Bb4", -5))); pian(15, ((0, "D3 Bb3 F4 Ab4"), (6, "F4 Bb4", -5), (11, "D4 Ab4 C5", -3))); pian(16, ((0, "Eb3 Bb3 G4 D5"), (6, "G4 Bb4", -5), (12, "Bb3 Eb4 G4", -4))); pian(17, ((0, "F3 C4 Eb4 Ab4"), (6, "F3 Bb3 Eb4 Ab4", -1)))
    P("pad", choir(("Bb3", "Eb4", "G4", "D5"), 4 * s.b), t(14)); P("pad", choir(("Bb3", "D4", "Ab4", "F4"), 4 * s.b), t(15)); P("pad", choir(("Bb3", "D4", "G4", "Eb5"), 4 * s.b), t(16), 1); P("pad", choir(("Ab3", "Eb4", "F4", "C5"), 2.6 * s.b), t(17), 2)
    [P("dust", SH[i % 4], t(b, i), (-6, -14, -9, -12)[i % 4], .55) for b in (14, 15, 16) for i in range(16)]; [P("puff", K["puff"], t(b, 12), -5) for b in (14, 15, 16)]; [P("cloud", K["cloud"], t(b, 0), -3) for b in (15, 16)]; glit(14, 17, .05, -3); P("fall", K["fall"], t(18) - 1.42, 0, -.2)
    # ---- 18〜31小節: ふたりで落ちていく。低い音が、2小節に1段ずつ、ずっと下へ
    line = ["Ab2", "G2", "F2", "Eb2", "Db2", "C2", "Bb1", "Ab1"]
    P("drop", K["drop"], t(18), 0)
    for b in range(18, 32):
        i = (b - 18) // 2; r = line[i]; nx = line[i + 1]; last = b % 2 == 1; thin = b == 30
        for q, v in (((0, 0), (10, -1)) if not thin else ((0, 0),)): P("kick", K["kick"], t(b, q), v); KT.append(t(b, q))
        if b % 4 == 3 and b < 30: P("kick", K["kick"], t(b, 7), -3); KT.append(t(b, 7))
        if not thin: [P("snare", K["snare"], t(b, q), v) for q, v in ((4, 0), (12, 0), (7 if b % 4 != 3 else 9, -13), (15, -11))]
        else: P("snare", K["snare"], t(b, 12), -2)
        for q, d, n1 in ((1.2, 8.4, None), (11, 4.8, nx if last else None)): P("sub", sub(r, d * q16, n1), t(b, q)); P("reese", reese(N_(r) + (12 if N_(r) < 36 else 0), d * q16, 240, 640), t(b, q))
        [P("hat", HT[(i_ // 2) % 4], t(b, i_), v + R.normal(0, .7), .35) for i_, v in ((0, -4), (2, -1), (3, -9), (6, -1), (8, -4), (9, -9), (10, -2), (11, -8), (14, -1), (15, -8))]; [P("dust", SH[i_ % 4], t(b, i_), (-2, -9, -4, -8)[i_ % 4], -.6) for i_ in range(16)]
        if b >= 26: [P("ride", K["ride"], t(b, q), v, -.3) for q, v in ((0, 0), (4, -3), (8, -1), (12, -3))]
        if b % 2 == 0: P("pad", choir(PADS["A"], 8 * s.b, 30, 200), t(b), 1); P("high", choir(("Eb5", "F5", "Bb4", "C5"), 8 * s.b, 60, 300), t(b), 0)
        pian(b, ((0, "Eb4 F4 Bb4 C5"), (6, "Bb3 Eb4 F4", -3), (14, "Eb4 F4 C5", -3)) if not last else ((2, "Bb3 F4 C5", -2), (8, "Eb4 F4 Bb4", -1), (11, "F4 C5", -4)))
    glit(18, 32, .22, 0)
    for b, L_ in ((21, M1), (25, M2), (29, M2)): li(b, L_[2:] if b != 21 else L_, 1); twk(b, [(q, n, -4) for q, n, *v in L_ if q % 4 == 1]); chop(b, [(q, n, 2.6 if q % 4 == 1 else 1) for q, n, *v in L_ if q >= 4], 0)
    li(19, ((14, "Bb5"),)); li(23, ((14, "C6"),)); li(27, ((15, "Bb5"),)); chop(31, ((8, "Bb5", 1.6), (10, "G5", 1.6), (12, "F5", 1.4), (14, "Eb5", 1.4)), -1)
    # ---- 32小節から: 音が、ぜんぶ消える。歌だけの和音。星くずが、上へ消えていく
    P("drop", K["drop"], t(32), -4); P("sub", sub("Ab1", 13 * q16), t(32, 1), -2); P("far", choir(("Ab3", "D4", "G4", "Bb4"), 20 * s.b, 500, 2500), t(33), 0); glit(33, 36, .16, -1); glit(36, 37, .08, -5); li(35, ((0, "Eb5", -2), (1, "G5", 0), (6, "Bb5", -3))); twk(36, ((4, "Bb5", -1),)); pian(33, ((1, "Ab3 Eb4 Bb4 D5", -2),)); pian(35, ((8, "Eb4 Bb4 G5", -4),))
def mixdown(V, out, log=print):
    t = s.t; X = {k: pad(st(v), s.n) for k, v in s.T.items() if np.abs(v).max() > 1e-6}
    def lv(x, L_): l = lufs(x); return x * dB(L_ - l) if l > -69 else x
    kt = sorted(KT); KS = sorted(KT + [t(b, q) for b in range(18, 32) for q in (4, 12)]); D_ = lambda x, a=.5, h=.02, r=.12: s.duck(x, kt, a, h, r); rv = lambda x, a, sec, **k: x + hall(x, sec, **k)[:s.n] * a
    LV = dict(cloud=-22, puff=-25, dust=-31, hat=-31, kick=-18, snare=-19.5, ride=-34, tw=-28, lite=-21.5, reese=-27, sub=-19.5, piano=-23.5, fall=-26, drop=-21, pad=-27, high=-31, far=-29, chop=-23.5, glit=-32)
    FX = {"cloud": lambda x: rv(x, .22, 1.6, lo=200), "puff": lambda x: rv(x, .35, 2.4, lo=500), "dust": lambda x: rv(x, .08, 1.2), "snare": lambda x: rv(x, .16, 1.2, lo=350), "ride": lambda x: rv(x, .1, 1.4), "tw": lambda x: rv(x, .5, 3.4, lo=700, hi=12000), "lite": lambda x: D_(rv(x, .34, 2.8, lo=450, hi=11000), .3), "reese": lambda x: s.duck(x, KS, .75, .02, .07), "sub": lambda x: D_(x, .92, .015, .04), "piano": lambda x: D_(rv(ott(warp(x, 5, .4, 1.5, 8), .25) if False else ott(x, .25), .3, 2.6, lo=300), .3), "fall": lambda x: rv(x, .3, 2.0), "pad": lambda x: D_(far(eq(x, hp(190)), .45, 4.0)[:s.n], .55, .02, .16), "high": lambda x: D_(far(eq(x, hp(400)), .5, 3.6)[:s.n], .5, .02, .16), "far": lambda x: shimmer(x, 3.6, 12, .5)[:s.n] * .6 + x * .4, "chop": lambda x: rv(ott(clip(x / (np.abs(x).max() + 1e-9), 3, .9), .3), .4, 2.8, lo=500, pre=25), "glit": lambda x: rv(x, .7, 3.6, lo=1200, hi=13000)}
    M = {k: lv(pad(FX.get(k, lambda x: x)(x), s.n), LV.get(k, -26) + DLV.get(k, 0)) for k, x in X.items()}
    ld = lv(st(vox(V["lead"])), -11.4); sd = {k: lv(eq(st(vox(V[k], 4, .4)), hp(230), hs(5000, 1.5)), -18) for k in ("dl", "dr")}; dbl = pan(sd["dl"], -.92) + pan(sd["dr"], .92); hs_ = lv(eq(st(vox(V["hs"], 2, .3)), hp(230)), -18); airv = lv(eq(st(V["air"]), hp(1800)), -19)
    cs = sum(pan(lv(eq(st(vox(V[f"c{j}"], 3, .35)), hp(110)), -17), (-.7, .7, -.35, .35)[j - 1]) for j in range(1, 5)) * dB(3.5)
    near = s.ramp([(0, 7), (t(2), 6), (t(2, 4), 1), (t(14), 1), (t(14, 4), 4), (t(18) - .02, 4), (t(18), 0), (t(30), 0), (t(32), 7), (s.n / SR, 7)])
    vo = ld + dbl * dB(-6) + hs_ * dB(-6.5) + airv * dB(-13) + cs; vo += hall(ld * .8 + hs_ * .4 + cs * .9, 3.0, 34, 380, 8000)[:s.n] * .08 * near + tin(ld, 1.0, 2.0, .12)[:s.n] * .025
    e = envf(vo, 5, 140); e = np.clip((20 * np.log10(e + 1e-6) + 34) / 14, 0, 1); keep = ("kick", "sub", "snare", "drop", "cloud", "fall", "chop"); mus = sum(M[k] for k in M if k not in keep); mid = eq(mus, bp(750, 5200, 1)); mus = mus - mid * (1 - dB(-4.0 * e))[:, None].astype(F); wd = pan(pad(warp(eq(mus, hp(500)), 5, .31, .6, 11), s.n), 0, 1.5) * np.array([1, -1], F); mus = mus + wd * .22
    lowcut = eq(mus + M["cloud"], hp(150, 3)); mus = mus * 0 + lowcut      # 前半に、低い音を残さない（低い音は、ふたりが落ちはじめてから）
    mx = clip(M["kick"] + M["snare"], 1.5, .5) + M["sub"] + M["drop"] + M["fall"] + M["chop"] + mus
    g = s.ramp([(0, 0), (t(2) - .02, 0), (t(2), 2.5), (t(6) - .02, 2.5), (t(6), 0), (t(17, 10), 0), (t(17, 11), -20), (t(18) - .004, -20), (t(18), 0), (t(31, 15), 0), (t(32) - .004, -40), (t(32), 0), (s.n / SR, 0)]); fl = M["fall"]; mx = (mx - fl) * g + fl
    [log(f"  歌−伴奏 {a_}-{z_}小節 {lufs(vo[int(t(a_) * SR):int(t(z_) * SR)]) - lufs(mx[int(t(a_) * SR):int(t(z_) * SR)]):.1f}dB") for a_, z_ in ((6, 10), (10, 14), (14, 18), (18, 22), (22, 26), (26, 30), (30, 32))]
    y = mx + vo; y = fade(y[:s.n], 1, 1500); y = master(y, -13.5, tone=TONE, log=log); sf.write(out, y, SR, subtype="PCM_24"); return y, M, vo
DLV = {}; TONE = [ls(95, -.5), pk(260, -1.0, .8), hs(9500, 1.0)]
if __name__ == "__main__" and "voice" in sys.argv: voices(True)
if __name__ == "__main__" and ("mix" in sys.argv or "abl" in sys.argv):
    import time; t0 = time.time(); V = voices(); band(V); print("音の種類", len(s.T) + 4, "作るのに", round(time.time() - t0), "秒")
    if "mix" in sys.argv: y, M, vo = mixdown(V, sys.argv[sys.argv.index("mix") + 1]); print("長さ", round(len(y) / SR, 1), "秒", round(time.time() - t0), "秒")
    if "abl" in sys.argv:
        y, M, vo = mixdown(V, W + "/x.flac", log=lambda *k: None)
        for r_ in sys.argv[sys.argv.index("abl") + 1:]: a, z = [int(v) for v in r_.split("-")]; ablate(M, vo, int(s.t(a) * SR), int(s.t(z) * SR), TONE, r_)
