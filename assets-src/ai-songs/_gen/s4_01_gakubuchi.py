#!/usr/bin/env python3
# 「額縁の外へ」（仮）— 重音テト（キュート）。148・変ロ長調で書いて、2つ下げて歌う（変イ長調）
# 物語: 絵の中の女の子が、毎週見に来る男の子に会いたくて、額から飛び出す。百年、ほほえむだけだった。「さわらないでください」の札が、いつも横にある。男の子が「あした、遠くへ行く」と言った日、額のふちに手をかけて、外へ走る。絵の具は、まだ ぬれている
#   （2番から）海の絵・冬の絵・まつりの絵・星の絵の中を、走りぬける。色がこぼれて、鉛筆の線だけになる。男の子は、毎週その絵を写していたから、線だけの彼女に気づく。ふれた所から、色がもどる。さいごは「ふれても いいですか」
# この曲だけの所:
#   ・絵の壁紙の模様＝3つの音（ラ・シ♭・レ）を、決まったリズムで、ずっと回す。2つの和音（変ホ と ト短調）の、どちらにも合うので、動かない
#   ・絵の中は、平ら（まん中だけ・響きなし・せまい高さ）。外へ出た瞬間に、同じ3つの音が、上下のオクターブと左右へ とび散って、生のバンドが、同じ模様をたたく
#   ・歌も、絵の中では4つの音だけ。外では1オクターブ跳ぶ（「はしれ」）
import sys, os, functools; _H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_H, os.path.join(_H, "../../../tools/neo"), os.path.join(_H, "../../../tools/surge")]
from full import *
from trial import t_, osc, nz, saw, S2, LP
import hard_set as HS
from melo import TX, num
VA, PR, BK, CO, IL, END = 8, 24, 32, 33, 49, 57; TR = -2; BAND = "/tmp/s4b/stems"; T0 = 60 / 148      # T0: バンドの音の、1拍めの場所（秒）
s = Song(148, END, tail=2.2); F_ = Full(s, "/tmp/s4a"); T = Teto(); t = s.t; q16 = s.b / 4; R = np.random.default_rng(5); P = lambda *a, **k: s.put(*a, **k); N_ = lambda n: num(n) + TR
X_ = lambda b, w, up=0: TX(s, b, w, up + TR)
# ==================== 歌（かな/音/16分いくつ分/しるし） ====================
SIGN = "R2 さ/Bb4/1 わ/Bb4/1 ら/Bb4/1 な/Bb4/2 い/Bb4/1 で/Bb4/2 R1 く/Bb4/1 だ/Bb4/2 さ/Bb4/2 | い/Bb4/4 R12"      # 札の言葉は、ずっと同じ高さ
IN1 = X_(4, SIGN) + X_(6, SIGN)
V1 = X_(VA, "R2 ひゃ/G4/1 く/A4/1 ね/Bb4/2 ん/A4/1 ま/A4/1 え/A4/1 の/A4/2 R1 あ/G4/1 お/C5/3 | い/Bb4/1 R1 ど/C5/2 れ/A4/1 す/G4/3 R8") + X_(VA + 2, "R1 ま/Bb4/2 ど/G4/1 の/G4/1 な/C5/2 い/A4/1 か/A4/1 べ/Bb4/2 で/A4/2 R1 ほ/G4/1 ほ/Bb4/1 | え/Bb4/2 む/G4/1 だ/A4/1 け/A4/4 R8") \
   + X_(VA + 4, "R2 き/C5/2 ん/A4/1 の/A4/1 し/A4/2 か/Bb4/2 く/A4/1 の/A4/2 う/G4/1 ち/Bb4/2 | が/Bb4/1 わ/Bb4/2 で/A4/4 R9") + X_(VA + 6, "R2 ま/A4/2 ば/C5/2 た/Bb4/1 き/Bb4/1 も/A4/3 R1 で/A4/1 き/Bb4/3 | な/A4/1 い/A4/1 の/G4/5 R9") \
   + X_(VA + 8, "R1 す/A4/1 い/Bb4/1 よ/C5/2 お/A4/1 び/A4/1 に/A4/1 わ/A4/2 R2 き/G4/1 み/Bb4/1 が/Bb4/2 | く/C5/3 る/A4/5 R8") + X_(VA + 10, "い/C5/2 つ/Bb4/1 も/G4/1 の/G4/2 い/G4/1 す/A4/2 で/Bb4/2 R2 え/G4/1 ん/Bb4/1 ぴ/Bb4/1 | つ/A4/1 お/A4/1 だ/C5/2 す/G4/4 R8") \
   + X_(VA + 12, "R2 き/A4/1 み/Bb4/1 の/Bb4/1 め/C5/3 だ/A4/1 け/A4/1 が/A4/2 R2 あ/G4/1 た/Bb4/1 | た/Bb4/2 か/C5/3 い/A4/5 R6") + X_(VA + 14, SIGN)
P1 = X_(PR, "R2 あ/G4/1 し/Bb4/2 た/Bb4/1 と/Bb4/1 お/D5/2 く/D5/1 え/D5/2 R2 ゆ/C5/1 く/D5/1 | ん/D5/1 だ/Eb5/3 と/C5/4 R8") + X_(PR + 2, "き/A4/1 み/D5/1 が/D5/2 は/A4/1 じ/F5/3 め/D5/1 て/C5/2 R1 は/C5/2 な/F5/2 | し/D5/1 か/G5/3 け/F5/1 た/D5/5 R6") \
   + X_(PR + 4, "こ/D5/2 た/G5/1 え/F5/2 た/F5/1 い/D5/1 の/C5/2 に/D5/2 R2 こ/G5/2 え/D5/1 | が/Bb4/1 な/F5/3 い/Eb5/5 R7") + X_(PR + 6, "R2 が/D5/1 く/F5/1 の/F5/2 ふ/D5/2 ち/G5/3 に/F5/2 R1 て/G5/2 | お/F5/1 R1 か/A5/3 け/G5/1 た/F5/6 R4")
C1 = X_(CO, "い/F4/2 ま/F5/3 ゆ/F5/1 く/F5/2 よ/F5/6 い/G4/2 | ま/G5/3 ゆ/G5/1 く/F5/2 よ/D5/7/v R3") + X_(CO + 2, "え/C5/2 の/Eb5/2 ぐ/Eb5/1 の/Eb5/2 ま/C5/2 ま/G5/3 で/Eb5/4/v | R16") + X_(CO + 4, "ぬ/G4/1 れ/Bb4/1 た/D5/2 R1 あ/C5/1 し/D5/2 あ/F5/2 と/D5/2 が/Bb4/4 | R2 あ/G5/3 お/D5/1 く/D5/4 R2 ひ/C5/1 か/F5/3") + X_(CO + 6, "る/F5/10/v R6 | R16") \
   + X_(CO + 8, "い/F4/2 ま/F5/3 ゆ/F5/1 く/F5/2 よ/F5/6 い/A4/2 | ま/A5/3 ゆ/A5/1 く/G5/2 よ/F5/7/v R3") + X_(CO + 10, "ひゃ/D5/2 く/F5/1 ね/G5/2 ん/F5/1 ぶ/D5/2 ん/D5/1 の/D5/5 R2 | R2 か/C5/2 ぜ/Eb5/1 が/F5/2 か/Db5/1 み/Ab5/4 お/F5/4") + X_(CO + 12, "ほ/Eb5/1 ど/Gb5/3 い/Gb5/1 て/Eb5/2 ゆ/Db5/1 く/Eb5/4 R4 | R2 き/C5/1 み/F5/1 の/F5/2 な/C5/1 ま/F5/2 え/F5/2 お/F5/3 R2") \
   + X_(CO + 14, "よ/D5/1 び/F5/2 た/G5/3 い/F5/1 か/D5/1 ら/Bb4/8/v | R16")
# ==================== 和音（歌の重ねと、シンセのため） ====================
CHP = dict(Eb="Eb G Bb D F", Gm="G Bb D F A", Cm="C Eb G Bb", Dm="D F A C", Fs="F Bb C G", F="F A C G", Ab="Ab C Eb Bb", Bb="Bb D F C", Gb="Gb Bb Db F Ab", Db="Db F Ab Eb Bb", Ebm="Eb Gb Bb Db Ab"); CP = {k: {(num(x + "4") + TR) % 12 for x in v.split()} for k, v in CHP.items()}
SEQ = ["Eb"] * 2 + ["Eb", "Eb", "Gm", "Gm", "Eb", "Eb"] + ["Eb", "Eb", "Gm", "Gm"] * 4 + "Cm Cm Dm Dm Eb Eb Fs F".split() + ["F"] + "Eb Gm Ab Bb Eb Gm Gb Ab Eb F Gm Db Ebm F Bb Bb".split() + "Eb F Gm Db Eb F Gb Ab".split()
WD = dict(Eb="Eb3 Bb3 D4 G4 F5", Gm="G3 D4 F4 Bb4 D5", Ab="Ab3 Eb4 Bb4 C5 Eb5", Bb="Bb3 F4 C5 D5 F5", Gb="Gb3 Db4 F4 Bb4 F5", F="F3 C4 G4 A4 C5", Db="Db3 Ab3 Eb4 F4 Ab4", Ebm="Eb3 Bb3 Gb4 Db5 F5", Cm="C3 G3 Eb4 Bb4", Dm="D3 A3 F4 C5", Fs="F3 C4 G4 Bb4")
CHO = dict(Eb="Bb4 D5 F5", Gm="Bb4 D5 F5", Ab="Ab4 C5 Eb5", Bb="Bb4 D5 F5", Gb="Bb4 Db5 F5", F="A4 C5 F5", Db="Ab4 Db5 F5", Ebm="Bb4 Db5 Gb5")
def chord_at(sec): return SEQ[max(0, min(len(SEQ) - 1, int((sec - s.head) / (16 * q16) + .02)))]
def harm(N, lo=-9, hi=-3): return [(a, d, next((p + k for k in sorted(range(lo, hi + 1), key=lambda k: abs(abs(k) - 4)) if round(p + k) % 12 in CP[chord_at(a)]), p - 5 if hi < 0 else p + 5), w, "") for a, d, p, w, f in N]
# ==================== 音 ====================
def rel(x, d, r): n, m = int(d * SR), int(r * SR); y = x[:n + m].copy(); k = len(y) - n; y[n:] *= (np.cos(np.linspace(0, np.pi / 2, k))[:, None] ** 1.5).astype(F) if k > 0 else 1; return y
@functools.lru_cache(None)
def tone(fn, m, sec=1.6): return norm(getattr(HS, fn)(m, sec).astype(F))
MONO = lambda x: pan(x, 0, 0)
def flat(m, d, v):      # 絵の中の鍵盤: 平ら（まん中だけ・短い・響きなし）
    a = rel(tone("pulse_glide", m), d * .55, .05) * v; p = keys("knight", m, min(1, .3 + .5 * v), d + .05) * .6; return MONO(eq(mixn(a, p), hp(260), lp(5200), pk(1500, 2, .8)))
def deepj(m, d, v):      # 外の、とび散る模様: 同じ音を、上下のオクターブで。明るいパルス＋鈴のような当たり
    u = t_(.5); b = S2(osc(hz(m + 12)) * np.exp(-u / .07) + .4 * osc(hz(m + 12) * 2.76) * np.exp(-u / .02)) * .22; return mixn(rel(tone("pulse_glide", m), d, .16), b * np.minimum(1, u / .002)[:, None].astype(F)) * v
def wide(ns, d, v=1.0, fn="saw_keys", a=20, z=260): return fade(sum(pad(pan(rel(tone(fn, N_(n), 4.2), d, .35), (-.8, .6, -.35, .8, .1)[i % 5]), int((d + .4) * SR)) for i, n in enumerate(ns.split())), a, z) * .3 * v
def kik(m, l=.26): return fade(norm(HS.sharp_kick(m, l).astype(F)), .1, 40)
RIM = MONO(fade(mixn(eq(cut(smp("elec_wood"), .08, 50), hp(420)) * .7, eq(cut(smp("sn_dub"), .06, 40), hp(900)) * .45), .1, 34))
def pencil(up, l=.085, seed=1):      # 鉛筆で、紙をこする音（上へ・下へ）
    u = t_(l); r = np.random.default_rng(seed); n = nz(l + .01, seed)[:len(u)]; g = np.interp(u, np.linspace(0, l, 24), .55 + .45 * r.random(24)); e = np.sin(np.pi * np.clip(u / l, 0, 1)) ** .7 * g; f = np.linspace(3600, 5600, len(u)) if up else np.linspace(5400, 3300, len(u))
    return MONO(fade(sweep(eq(n * e[:, None].astype(F), hp(1500)), f, "bp", 1.1), 2, 12))
def brush(): u = t_(.2); return MONO(fade(eq(nz(.21, 8)[:len(u)] * (np.minimum(1, u / .03) * np.exp(-u / .055))[:, None].astype(F), bp(700, 4200)), 2, 40))      # 絵筆で、布をなでる音
@functools.lru_cache(None)
def _ah(k): return st(T.sing([(.05, 3.6, "G4", k, "0")], 3.9, "soft", seed=37))[int(.4 * SR):int(3.4 * SR)]
def choir(ns, sec, k="あ", a=60, z=300):
    o = 0; n = int(sec * SR)
    for i, x in enumerate(ns.split()): y = semi(_ah(k), N_(x) - 67); y = np.tile(np.vstack([y, y[::-1]]), (n // (2 * len(y)) + 1, 1))[:n]; o = o + pan(y, (-.85, .8, -.3)[i % 3])
    return fade(o, a, z) * .5
def step(v=1.0, seed=1):      # 石の床を歩く、くつの音（かかと → つま先）
    r = np.random.default_rng(seed); h = eq(cut(semi(smp("elec_wood"), -7 + r.normal(0, .5)), .07, 45), hp(180), lp(3400)); n = eq(nz(.05, seed) * np.exp(-t_(.05) / .006)[:, None].astype(F), bp(900, 5200)); to_ = eq(nz(.09, seed + 50) * (np.minimum(1, t_(.09) / .02) * np.exp(-t_(.09) / .02))[:, None].astype(F), bp(500, 3000)) * .16
    return fade(mixn(h * .9, n * .5, np.vstack([np.zeros((int(.075 * SR), 2), F), to_])) * v, .2, 40)
def boom(): u = t_(1.6); f = 34 + 70 * np.exp(-u / .04); return fade(mixn(S2(osc(f) * np.exp(-u / .5)) * .9, eq(cut(smp("perc_impact1"), 1.1, 700), lp(3600)) * .5, eq(cut(smp("BDrumNew_hit_v7_rr1"), .9, 600), lp(2600)) * .45), 2, 500)
CR = fade(eq(cut(smp("drum_splash_hard"), 2.2, 1500), hp(700)), .3, 1200)
def creak(): u = t_(.42); f = 210 + 90 * np.sin(2 * np.pi * 3.1 * u) + 160 * u / .42; g = (np.sin(2 * np.pi * (26 + 40 * u) * u) > .2).astype(float); return MONO(fade(eq(S2(np.sign(osc(f)) * g * .3 * np.minimum(1, u / .05)), bp(300, 2600)), 5, 60))      # 額ぶちが、きしむ
def crack(): u = t_(.5); return MONO(fade(mixn(eq(cut(smp("elec_wood"), .12, 80), hp(300)) * .8, eq(nz(.09, 3) * np.exp(-t_(.09) / .012)[:, None].astype(F), hp(2600)) * .5, S2(sum(osc(f) * np.exp(-u / d) for f, d in ((3130, .09), (4470, .06), (5860, .05), (7420, .03)))) * .12), .1, 200))      # ガラスに、ひびが入る
# ==================== 並べる ====================
HIT = [0, 2, 3, 5, 7, 8, 10, 11, 13, 14]; LN = [2, 1, 2, 2, 1, 2, 1, 2, 1, 2]; N1, N2A, N2B = ("A", "Bb", "D"), ("Ab", "Bb", "Eb"), ("Ab", "Bb", "Db")
RN = lambda c: N2A if c == "Ab" else N2B if c in ("Gb", "Db", "Ebm") else N1
OC = [4, 5, 5, 5, 4, 5, 4, 5, 4, 5, 5, 4, 5, 4, 5, 5, 4, 5, 4, 5]; OCD = {"A": 0, "Ab": 0, "Bb": 0, "D": 1, "Eb": 1, "Db": 1}      # 上がる・下がるを、1つずつ
def flats(b, k0, g=0.0, o=0, only=None, v=.8):      # 平らな模様: 1オクターブの中だけで、3つの音が回る
    for i, (q, l) in enumerate(zip(HIT, LN)):
        if only and q not in only: continue
        n = N1[(i + k0) % 3]; P("fl", flat(N_(n + str(4 + o + (n == "D"))), l * q16, v * (1.0 if n == "D" else .82)), t(b, q) + R.normal(0, .0015), g + (0 if l == 2 else -1.5))
def jumps(b, k0, c, g=0.0):      # とび散る模様: 同じ3つの音を、オクターブと左右へ
    for i, (q, l) in enumerate(zip(HIT, LN)): n = RN(c)[(i + k0) % 3]; o = OC[(i + 10 * (b % 2)) % 20]; m = N_(n + str(o)) + 12 * OCD[n] * (o < 5); P("jp", deepj(m, l * q16 * .9, .9 + .1 * (o == 5)), t(b, q) + R.normal(0, .002), g + (1 if o == 5 else 0), (.75 if o == 5 else -.75) * (1 if i % 2 else .6))
KT = []
def band():
    KT.clear(); k0 = 0
    for j, (q, p_, g) in enumerate(((0, -.75, -5), (8, -.5, -3.2), (16, -.28, -1.6), (24, -.08, 0), (29, 0, -3))): P("st", step(1, 11 + j), t(0, q), g, p_)      # だれかが歩いてきて、絵の前で止まる
    for j, (q, p_, g) in enumerate(((0, .1, -4), (8, .3, -6.5), (16, .55, -9), (24, .8, -12))): P("st", step(1, 21 + j), t(PR + 5, 8 + q), g - 2, p_)      # 遠ざかっていく
    for j in range(9): P("st", step(1, 31 + j), t(BK, 9.5 + j * .75), -6 + j * .8, -.2 + .05 * j) if j < 8 else None      # 走りだす
    for b in range(2, PR):      # ---- 絵の中
        i = b - VA; sing = VA <= b < 23
        flats(b, k0, ((0 if b > 3 else 2.5) if not sing else -5) - (1.5 if sing and i % 2 == 0 else 0), 0 if not sing else -1, None if not sing or i % 2 else (0, 3, 7, 10, 13)); k0 += 10
        if b >= 4:
            for q in ((0, 6, 10) if b % 2 == 0 else (0, 3, 10)): P("fk", MONO(kik(N_("Eb1") if SEQ[b] == "Eb" else N_("G1"), .2)), t(b, q), 0 if q == 0 else -2.5)
            for q in (4, 12): P("rm", RIM, t(b, q), 0); P("br", brush(), t(b, q) - .02, 0)
        if VA + 11 <= b < 23 or b in (6, 7):      # 「鉛筆を出す」から、鉛筆の音がはじまる（前奏にも、すこしだけ）
            for q in range(16):
                if q % 4 != 0 or q == 8: P("pn", pencil(q % 2 == 0, .055 if q % 2 else .095, b * 16 + q), t(b, q) - .01, (0, -5, -1.5, -4)[q % 4] + R.normal(0, 1))
    for b in range(PR, BK):      # ---- 近づく: すこしずつ、奥行きが出る
        i = b - PR; c = SEQ[b]; flats(b, k0, -4 + .5 * i, 0, None if i < 7 else (0, 2, 3, 5)); k0 += 10
        if i < 7:
            P("pd", wide(WD[c], 16 * q16 * .98, 1.0, "dark_wide", 90, 260), t(b), -3 + .7 * i)
            for q in ((0, 6, 8, 14) if i < 4 else (0, 4, 8, 12)): P("fk", MONO(kik(N_({"Cm": "C2", "Dm": "D2", "Eb": "Eb2", "Fs": "F1", "F": "F1"}[c]), .22)), t(b, q), -1 if q % 8 else 0); KT.append(t(b, q))
            for q in (4, 12): P("rm", RIM, t(b, q), 0); P("br", brush(), t(b, q) - .02, 2)
            for q in range(16):
                if q % 4: P("pn", pencil(q % 2 == 0, .055, b * 16 + q), t(b, q) - .01, (0, -5, -1.5, -4)[q % 4] + R.normal(0, 1))
        else: P("pd", wide(WD["F"], 5 * q16, 1.0, "dark_wide", 60, 60), t(b), 2); P("fk", MONO(kik(N_("F1"), .22)), t(b, 0), 0)
    P("ck", creak(), t(BK - 1, 11), 0); P("ck", creak(), t(BK, 2), 2); P("cx", crack(), t(BK, 8), 0)      # きしむ → ひび → 飛び出す
    x = wide(WD["Eb"], 7.4 * q16, 1.0, "saw_keys", 5, 30); P("sk", fade(x[::-1][-int(6 * q16 * SR):] * (np.linspace(0, 1, int(6 * q16 * SR)) ** 2)[:, None].astype(F), 20, 6), t(CO) - 6 * q16, 0)
    k1 = 0
    for b in range(CO, END):      # ---- 外
        i = b - CO; c = SEQ[b]; gap = i in (3, 7, 15, 23); sing = b < IL; jumps(b, 0 if gap else k1, c, 1.5 if gap else (-3.5 if sing else 0)); k1 = 0 if gap else k1 + 10
        if not gap: P("wd", wide(WD[c], 16 * q16 * .97, 1.0, "saw_keys", 15, 200), t(b), -2 if sing else 0); P("cho", choir(CHO[c], 16.4 * q16), t(b), 0 if sing else -3)
        for q in (0, 6 if i % 2 == 0 else 7, 10): KT.append(t(b, q))
    for b in (CO, CO + 8, IL): P("bm", boom(), t(b), 0 if b == CO else -5)
    P("cr", CR, t(CO), 0, -.2); P("cr", CR, t(CO + 8), -4, .3); P("cr", CR, t(IL), -2, -.3)
STEM = {"kit": -15.5, "bass": -17.5, "bsv": -17, "pno": -20.5, "gl": -23, "gr": -23, "pns": -21.5, "ld": -18.5, "ld2": -21.5}
def stems():      # 生のバンドの音を、同じ時刻に合わせて読む
    a = int(round((s.o + T0 - s.head) * SR))
    for k in STEM:
        f = f"{BAND}/{k}.flac"
        if not os.path.exists(f) or "b_" + k in os.environ.get("TSKIP", "").split("+"): continue
        with sf.SoundFile(f) as h:
            i = max(0, a); h.seek(min(i, h.frames)); x = h.read(s.n + min(0, a), dtype="float32", always_2d=True); x = np.vstack([np.zeros((-a, 2), F), x]) if a < 0 else x; s.T["b_" + k] = pad(st(x), s.n)
def voices():
    g = F_.sing(T, sCons=1.9, hCons=2.9); V = {}; sg = {round(e[0], 3) for e in X_(VA + 14, SIGN)}; V1_ = [e for e in V1 if round(e[0], 3) not in sg]
    V["lead"] = g(V1_ + P1 + C1, 2, "cute"); V["sign"] = g(IN1 + X_(VA + 14, SIGN), 2, "cute"); big = [e for e in P1 if e[0] >= t(PR + 6) - .01] + C1; V["dl"], V["dr"] = g(big, 3, "cute", glide=.06), g(big, 4, "cute", glide=.035); V["hs"] = g(harm([e for e in P1 if e[0] >= t(PR + 4) - .01] + C1), 5, "cute"); V["hi"] = g(harm([e for e in C1 if t(CO + 8) - .01 <= e[0] < t(CO + 10) - .01 or e[0] >= t(CO + 12) - .01], 3, 5), 6, "soft"); return V
LV = {"fl": -18, "fk": -18, "rm": -27, "br": -30, "pn": -31, "pd": -23, "ck": -23, "cx": -21, "sk": -21, "st": -18.5, "jp": -20.5, "wd": -24, "cho": -26, "bm": -20, "cr": -29, **{"b_" + k: v for k, v in STEM.items()}}
VLV = -12.8; MADO = tuple(a + b for a, b in zip(LIKED, (2.2, 1.0, -.2, -1.0, -1.2, -1.0, -1.6, -.7, -.6)))
def mixdown(V, out, log=print):
    stems(); kt = sorted(KT); D_ = lambda x, a=.4, r=.09: s.duck(x, kt, a, .01, r); rv = lambda x, a, sec, **k: x + hall(x, sec, **{"lo": 350, **k})[:s.n] * a; op = s.ramp([(0, -40), (t(PR), -14), (t(BK) - .05, -6), (t(CO) - .02, -30), (t(CO), 0), (s.full, 0)]); rvo = lambda x, a, sec, **k: x + hall(x, sec, **{"lo": 350, **k})[:s.n] * a * op      # 響きは、絵の外でだけ
    FX = {"fl": lambda x: rvo(ott(x, .3), .16, 1.2), "fk": lambda x: x, "rm": lambda x: rvo(x, .1, 1.0), "br": lambda x: x, "pn": lambda x: x, "pd": lambda x: D_(rv(eq(x, hp(150), lp(6500)), .16, 2.0), .45, .14), "ck": lambda x: rv(x, .1, .9), "cx": lambda x: rv(x, .35, 2.2), "sk": lambda x: rv(x, .1, 1.4), "st": lambda x: rv(x, .55, 2.6, lo=200, hi=5200), "b_pns": lambda x: rv(pan(eq(x, hp(170), lp(7500)), .3), .45, 2.8), "jp": lambda x: D_(rv(ott(x, .25), .2, 2.0), .2), "wd": lambda x: D_(rv(eq(x, hp(160), pk(700, -3, .8), lp(9500)), .2, 2.2), .55, .15),
          "cho": lambda x: D_(rv(eq(x, hp(240), lp(9500)), .35, 2.6), .3, .14), "bm": lambda x: rv(x, .25, 2.4, lo=60, hi=3000), "cr": lambda x: rv(x, .12, 1.8), "b_kit": lambda x: rv(comp(x, -22, 3, 8, 90, 2, .5), .05, 1.0, lo=300), "b_bass": lambda x: body(eq(x, hp(32)), .8), "b_bsv": lambda x: MONO(body(eq(x, hp(32), lp(4200)), .8)), "b_pno": lambda x: rv(eq(x, hp(160), pk(420, -2, .9)), .1, 1.4),
          "b_gl": lambda x: pan(eq(x, hp(120), pk(320, -2, .9), pk(2800, 1.5, .8)), -.92), "b_gr": lambda x: pan(eq(x, hp(120), pk(320, -2, .9), pk(3400, 1.5, .8)), .92), "b_ld": lambda x: rv(pan(eq(x, hp(180)), .22), .2, 2.0), "b_ld2": lambda x: rv(pan(eq(x, hp(180)), -.45), .2, 2.0)}
    G = F_.tracks(LV, FX, {}, lambda k: {"fk": "dr", "b_kit": "dr", "b_bass": "lo", "b_bsv": "lo", "bm": "lo", "ck": "fx", "cx": "fx", "st": "fx"}.get(k, "mus")); mus = G["mus"]; fx_ = G.get("fx", 0)
    veq = lambda x, h=115: eq(st(x), hp(h), pk(2700, -2, .7), hs(5500, -1.5)); fx = lambda k, L_, p=0.0, h=230, d=4: 0 if np.abs(V[k]).max() < 1e-4 else pan(F_.lv("v_" + k, veq(vox(V[k], d, .4), h), L_), p)
    if V is None: vo = mus * 0; mx = clip(G["dr"], 1.0, .6) + G["lo"] + mus + fx_
    else:
        ld = F_.lv("v_lead", veq(vox(V["lead"], 3.5)), VLV); sn_ = F_.lv("v_sign", MONO(clip(eq(st(V["sign"]), hp(420, 3), lp(3400, 3), pk(1300, 4, .9)), 5, .7)), -17.5); vo = ld + fx("dl", -23, -.9) + fx("dr", -23, .9) + fx("hs", -23.5, .15) + fx("hi", -27, -.2); vo = vo + (hall(vo, 1.9, 22, 420, 7500)[:s.n] * .09 + F_.lv("v_far", eq(hall(st(V["lead"]), 3.2, 40, 450, 5000)[:s.n], hp(350)), -27)) * op + sn_
        e = np.clip((20 * np.log10(envf(vo, 5, 140) + 1e-6) + 34) / 14, 0, 1); mid = eq(mus, bp(750, 5200, 1)); mus = mus - mid * (1 - dB(-4.5 * e))[:, None].astype(F); mx = clip(G["dr"], 1.0, .6) * s.ramp([(0, 0), (t(CO) - .02, 0), (t(CO), -.6), (t(IL) - .02, -.6), (t(IL), 0)]) + (G["lo"] + mus) * s.ramp([(0, 0), (t(PR) - .1, 0), (t(PR), -1.2), (t(CO) - .02, -1.2), (t(CO), -1.6), (t(IL) - .02, -1.6), (t(IL), 0)]) + fx_; F_.loud(vo, mx, ((8, 16), (16, 22), (24, 32), (33, 41), (41, 48)), log)
    y = (mx + vo) * s.ramp([(0, -.5), (t(VA), -1.5), (t(PR), -1.2), (t(BK) - .02, -.6), (t(CO), .8), (s.full, .8)]); q = out.rsplit(".", 1)[0]; sf.write(q + "-mx.wav", mx, SR, subtype="FLOAT"); sf.write(q + "-vo.wav", vo, SR, subtype="FLOAT"); return F_.finish(y, out, [pk(180, .5, .8), pk(320, -1, .9), hs(9000, 1.0)], 900, log, MADO, -7.0), vo
if __name__ == "__main__" and "mix" in sys.argv:
    import time; tm = time.time(); V = voices() if "inst" not in sys.argv else None; V = V and {k: v * (0 if k in os.environ.get("VSKIP", "").split(",") else 1) for k, v in V.items()}; print("歌", round(time.time() - tm), "秒", flush=True); band(); print("音の種類", len(s.T), round(time.time() - tm), "秒", flush=True); y, vo = mixdown(V, sys.argv[sys.argv.index("mix") + 1]); print("長さ", round(len(y) / SR, 1), "秒", round(time.time() - tm), "秒")
if __name__ == "__main__" and "words" in sys.argv:      # 言葉のためし: 1句ずつ、声だけを、機械に聞き取らせる
    def cut_(N): C = [[N[0]]]; [C[-1].append(b) if b[0] - a[0] - a[1] < .3 else C.append([b]) for a, b in zip(N, N[1:])]; return C
    for N in [N for S_ in (V1, P1, C1) for N in cut_(S_)]: a0 = N[0][0] - .5; x = eq(st(vox(st(T.sing([(a - a0, d, p, w, *f) for a, d, p, w, *f in N], N[-1][0] + N[-1][1] - a0 + .6, "cute", sCons=1.9, hCons=2.9)), 4)), pk(2700, -2, .7), hs(5500, -1.5)); print("".join(e[3] for e in N), "→", words(x), flush=True)
