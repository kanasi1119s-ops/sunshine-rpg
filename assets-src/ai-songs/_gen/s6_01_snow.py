#!/usr/bin/env python3
# 「四月のスノーマン」（仮）— 重音テト（クリア）。92・ヘ長調
# 物語: 桜が見たい雪だるま。二月に「きみ」が作ってくれた。三月に とけて、水たまりになって、土にしみて、桜の根に吸われて、四月に、きみの上で花になる
# この曲だけの所:
#   ・雪だるまを作る順に、音がふえる。「生まれた」で心臓、「にんじんの鼻」で3つの音の節、「石ころの目」で カチ・カチ（左右）、「赤い えりまき」で、曲の中でただ1つの本物の楽器（アコギ）
#   ・（2番）とける順に、音がなくなる。えりまき（アコギ）だけが残る → 土の中 → 木をのぼって、本物の楽器が、つぎつぎに咲く
#   ・太鼓のスネアは、雪をふむ音。降る雪は「2拍に3つ」、歌は16分。速さがかみ合わないまま、ずっと降っている
import sys, os, functools; _H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_H, os.path.join(_H, "../../../tools/neo"), os.path.join(_H, "../../../tools/surge")]
from full import *
from trial import t_, osc, nz, saw, S2, LP
import hard_set as HS
from melo import TX, num
A1, PR, C1, IT, V2, P2, C2, BR, C3, OT, END = 6, 14, 18, 30, 34, 42, 46, 58, 66, 82, 88; ONE = bool(os.environ.get("ONE")); END = V2 if ONE else END; BAND = "/tmp/s6b/stems"; T0 = 60 / 92
s = Song(92, END, tail=4.0); F_ = Full(s, "/tmp/s6a"); T = Teto(); t = s.t; q16 = s.b / 4; BAR = 16 * q16; R = np.random.default_rng(6); P = lambda *a, **k: s.put(*a, **k); N_ = lambda n: num(n)
X_ = lambda b, w, up=0: TX(s, b, w, up)
# ==================== 歌（かな/音/16分いくつ分/しるし） ====================
VL = X_(A1, "き/A4/1 み/C5/1 の/C5/2 て/A4/1 ぶ/D5/2 く/C5/1 ろ/A4/3 R5 | R2 ふ/A4/1 た/C5/1 つ/C5/2 ぬ/Bb4/2 ら/C5/2 し/C5/1 て/G4/3 R2") + X_(A1 + 2, "ぼ/D5/2 く/A4/1 は/A4/1 R1 う/A4/1 ま/C5/1 れ/D5/2 た/C5/3 R4 | R2 に/A4/1 が/C5/2 つ/C5/1 の/A4/2 R1 あ/E5/3 さ/C5/4") \
   + X_(A1 + 4, "に/A4/1 ん/C5/1 じ/C5/2 ん/C5/1 の/C5/1 は/C5/2 な/D5/3 R5 | R1 い/A4/1 し/C5/2 こ/D5/2 ろ/C5/2 の/C5/1 め/F5/4 R3") + X_(A1 + 6, "あ/A4/1 か/C5/1 い/D5/2 え/A4/1 り/C5/1 ま/D5/2 き/C5/3 R5 | R2 ま/Bb4/2 い/D5/1 R1 て/D5/1 く/D5/1 れ/E5/2 た/C5/5 R1")
PL = X_(PR, "こ/D5/2 の/F5/2 き/A5/3 わ/G5/1 ね/F5/4 R4 | R2 は/G5/2 る/F5/1 に/D5/1 な/G5/2 R1 た/F5/1 ら/D5/4 R2") + X_(PR + 2, "み/G5/2 ん/G5/1 な/F5/3 R1 さ/D5/2 く/F5/1 ら/G5/2 に/F5/3 R1 | R1 な/F5/3 る/D5/1 ん/D5/1 だ/C5/3 よ/D5/4 R1 み/C5/2")
CL = X_(C1, "た/A5/3 い/G5/2 な/F5/2 R1 み/C5/1 た/Bb5/3 い/A5/2 な/F5/2 | R1 き/F5/2 み/G5/1 と/F5/1 R1 は/G5/3 る/F5/2 を/F5/4 R1") + X_(C1 + 2, "と/F5/1 け/G5/2 て/F5/1 し/D5/1 ま/F5/2 う/F5/2 R1 て/F5/2 R4 | R2 し/C5/1 R1 て/F5/2 い/E5/1 る/F5/1 け/G5/2 ど/E5/4 R2") \
   + X_(C1 + 4, "よ/A5/2 る/G5/1 に/F5/1 な/F5/2 R1 た/D5/1 ら/D5/3 R5 | ひ/D5/1 と/F5/1 り/G5/1 で/F5/1 R1 き/Bb5/2 の/A5/2 し/F5/2 た/G5/2 へ/F5/3") + X_(C1 + 6, "い/D5/1 R1 ぽ/G5/2 ず/F5/1 つ/F5/2 い/D5/1 R1 ぽ/G5/2 ず/F5/1 つ/F5/3 R1 | R2 あ/D5/1 る/A5/2 い/G5/1 て/F5/1 ゆ/F5/2 く/G5/5 R2") \
   + X_(C1 + 8, "つ/C5/1 め/F5/1 た/A5/2 い/G5/2 ぼ/G5/2 く/F5/1 を/F5/2 R5 | R2 す/D5/1 き/Bb5/3 だ/A5/1 と/G5/1 い/F5/1 R1 た/F5/4 R2") + X_(C1 + 10, "き/D5/2 み/F5/1 の/F5/1 と/D5/1 な/G5/2 り/G5/1 で/G5/8 | R1 さ/F5/2 く/G5/1 ら/A5/2 が/A5/1 R1 み/C5/1 た/A5/3 い/F5/4")
V2L = X_(V2, "さ/A4/2 ん/C5/2 が/D5/2 つ/C5/1 の/A4/1 か/A4/2 ぜ/D5/2 が/C5/3 R1 | R1 ぼ/D5/2 く/C5/2 を/A4/1 な/Bb4/2 で/D5/2 R1 て/C5/4 R1") + X_(V2 + 2, "に/A4/1 ん/C5/1 じ/C5/2 ん/C5/1 が/C5/2 お/A4/1 ち/D5/2 て/C5/3 R3 | R1 め/E5/3 も/C5/2 ひ/A4/1 と/D5/2 つ/C5/1 お/A4/1 ち/E5/2 た/C5/3") \
    + X_(V2 + 4, "か/A4/1 ら/C5/1 だ/D5/2 が/C5/1 ち/A4/2 ぢ/C5/2 ん/C5/1 で/D5/3 R3 | き/A4/2 み/C5/1 が/C5/1 お/C5/1 お/D5/1 き/D5/1 く/C5/1 み/F5/2 え/D5/1 て/C5/4 R1") + X_(V2 + 6, "え/D5/1 り/F5/1 ま/F5/2 き/D5/2 だ/C5/1 け/E5/2 が/C5/3 R4 | R2 な/E5/2 が/D5/2 く/C5/2 な/D5/2 R1 た/C5/5")
P2L = X_(P2, "ご/D5/2 め/G5/2 ん/F5/3 R1 て/F5/3 R5 | R1 き/D5/2 み/F5/1 が/F5/1 な/D5/2 く/G5/2 か/F5/1 ら/D5/4 R2") + X_(P2 + 2, "な/D5/2 か/A5/3 な/G5/2 い/G5/1 で/F5/4 R4 | R1 も/A5/2 R1 と/G5/1 と/F5/1 け/G5/2 ちゃ/F5/2 う/D5/1 よ/D5/2 R1 み/C5/2")
C2L = X_(C2, "た/A5/3 い/G5/2 な/F5/2 R1 み/C5/1 た/Bb5/3 い/A5/2 な/F5/2 | R1 あ/A5/2 と/F5/1 R1 み/F5/2 R1 か/G5/2 だ/A5/1 け/F5/5") + X_(C2 + 2, "つ/D5/2 ぼ/F5/2 み/F5/1 の/F5/1 し/F5/2 た/G5/2 で/F5/3 R3 | R1 あ/C5/2 し/G5/2 が/F5/1 な/E5/1 く/F5/2 な/G5/2 る/E5/5") + X_(C2 + 4, "ま/D5/1 る/A5/2 い/A5/1 か/F5/1 ら/G5/1 だ/F5/2 が/D5/4 R4 | R1 み/D5/1 ず/F5/2 た/F5/2 ま/F5/2 り/G5/1 に/F5/1 な/A5/3 る/F5/3") \
    + X_(C2 + 6, "さ/D5/1 よ/G5/2 な/G5/1 ら/F5/1 を/F5/1 い/D5/1 う/F5/4 R5 | R2 く/D5/2 ち/F5/1 が/G5/2 と/F5/1 け/A5/2 R1 た/G5/4 R1") + X_(C2 + 8, "そ/A5/2 ら/F5/1 を/F5/1 う/C5/1 つ/A5/2 し/G5/1 た/F5/4 R4 | R1 ぼ/Bb5/2 く/A5/2 の/F5/1 な/G5/3 か/F5/2 で/D5/4 R1") + X_(C2 + 10, "き/D5/2 み/F5/1 の/F5/1 な/G5/3 み/F5/1 だ/D5/1 が/D5/3 R4 | R1 ひ/C5/1 と/G5/2 つ/F5/1 R1 は/E5/2 ね/A5/2 R1 た/F5/5")
BRL = X_(BR, "く/F4/1 ら/A4/1 い/A4/2 つ/F4/1 ち/A4/2 の/G4/1 な/A4/2 か/F4/3 R3 | R2 し/C5/2 ず/A4/1 か/A4/1 に/G4/1 R1 し/F4/2 み/G4/3 て/F4/2 R1") + X_(BR + 2, "さ/F4/2 く/Bb4/1 ら/A4/2 の/A4/1 ね/F4/2 R1 こ/Bb4/2 が/A4/3 R2 | R2 ぼ/D5/2 く/C5/1 を/A4/1 よ/A4/1 ん/C5/2 だ/C5/5 R2") \
    + X_(BR + 4, "の/A4/1 ぼ/C5/3 る/C5/1 よ/C5/2 R1 の/C5/1 ぼ/E5/3 る/E5/1 よ/E5/3 | R1 え/D5/2 だ/F5/2 の/F5/1 さ/E5/2 き/G5/2 ま/G5/2 で/F5/4") + X_(BR + 6, "あ/F5/2 か/A5/2 る/A5/1 い/G5/2 ほ/Bb5/2 う/A5/1 へ/F5/4 R2 | R1 き/F5/2 み/A5/1 の/A5/2 ほ/Bb5/3 う/A5/1 へ/F5/3 R1 さ/C5/2")
C3L = X_(C3, "い/A5/2 R1 た/G5/2 よ/F5/2 R1 さ/C5/1 い/Bb5/2 R1 た/A5/2 よ/F5/2 | R1 き/F5/2 み/G5/1 の/G5/2 う/F5/1 え/A5/4 で/F5/4 R1") + X_(C3 + 2, "み/A5/2 ん/G5/1 な/F5/1 さ/D5/2 く/F5/1 ら/G5/1 R1 て/F5/2 R5 | R1 ほ/C5/2 ん/F5/1 と/G5/3 だ/F5/1 R1 た/E5/2 ね/G5/4 R1") + X_(C3 + 4, "み/D5/1 あ/F5/1 げ/A5/2 る/A5/1 き/F5/2 み/G5/1 の/F5/7 R1 | か/D5/2 み/A5/2 に/F5/1 R1 と/D5/2 ま/F5/3 る/G5/5") \
    + X_(C3 + 6, "ひ/D5/1 と/G5/2 ひ/F5/1 ら/F5/1 の/F5/2 ぼ/G5/2 く/F5/1 に/D5/3 R3 | R1 き/D5/2 づ/F5/2 く/G5/2 か/F5/2 な/G5/4 R1 さ/C5/2") + X_(C3 + 8, "い/A5/2 R1 た/G5/2 よ/F5/2 R1 さ/C5/1 い/Bb5/2 R1 た/A5/2 よ/F5/2 | R1 あ/F5/1 の/G5/1 ひ/G5/1 の/G5/1 き/A5/3 だ/F5/1 よ/F5/5 R2") + X_(C3 + 10, "あ/A4/1 か/C5/1 い/D5/2 え/A4/1 り/C5/1 ま/D5/2 き/C5/3 R5 | R1 ま/C5/2 い/F5/1 R1 た/G5/2 R1 き/E5/2 み/F5/2 が/G5/4") \
    + X_(C3 + 12, "つ/D5/1 め/F5/1 た/A5/2 い/G5/1 R1 て/F5/1 い/D5/1 R1 て/F5/3 R4 | R1 わ/D5/2 ら/Bb5/2 R1 て/A5/2 R1 な/F5/2 い/A5/2 た/G5/2 R1") + X_(C3 + 14, "は/G5/2 る/F5/1 に/F5/1 な/D5/1 れ/Bb5/2 た/A5/2 よ/F5/5 R2 | R1 ぼ/A5/2 く/G5/1 は/F5/2 R1 は/G5/2 る/D5/2 だ/F5/2 よ/F5/9 R10")
if ONE: V2L = P2L = C2L = BRL = C3L = []
# ==================== 和音 ====================
CHP = dict(F="F A C E G", Am="A C E G", Bb="Bb D F A", Gm="G Bb D F", Cs="C F G Bb", C="C E G D", Dm="D F A C", FA="A C F G"); CP = {k: {num(x + "4") % 12 for x in v.split()} for k, v in CHP.items()}
BC = ["F F", "Am Am", "Bb Bb", "Am Am", "Gm Gm", "Cs Cs"] + ["F F", "Am Am", "Bb Bb", "Am Am", "F F", "Bb Bb", "Gm Gm", "Cs C"] + ["Dm Dm", "Bb Bb", "Gm Gm", "Cs C"] + ["F Bb", "Dm FA", "Bb Bb", "C C", "Dm Dm", "Bb FA", "Gm Gm", "Cs C", "F F", "Bb Bb", "Gm C", "F F"] + ["F F", "Bb Bb", "Gm Gm", "C C"] \
    + ["Dm Dm", "Bb Bb", "F F", "Am Am", "Dm Dm", "FA FA", "Bb Bb", "C C"] + ["Gm Gm", "Bb Bb", "Dm Dm", "Cs C"] + ["F Bb", "Dm FA", "Bb Bb", "C C", "Dm Dm", "Bb FA", "Gm Gm", "Cs C", "F F", "Bb Bb", "Gm Gm", "C Dm"] + ["Dm Dm", "Bb Bb", "Gm Gm", "Am Am", "F F", "Gm Gm", "FA FA", "Bb Cs"] \
    + ["F Bb", "Dm FA", "Bb Bb", "C C", "Dm Dm", "Bb C", "Gm Gm", "Cs C", "F Bb", "Dm FA", "Bb Bb", "C C", "Dm Dm", "Gm C", "Bb Cs", "Cs F"] + ["F F", "Am Am", "Bb Bb", "Am Am", "Bb Cs", "F F"]; assert len(BC) == 88, len(BC); BC = BC[:END]
WD = dict(F="F3 C4 G4 A4 E5", Am="A2 E3 C4 G4 E5", Bb="Bb2 F3 D4 A4 D5", Gm="G2 D3 Bb3 F4 D5", Cs="C3 G3 Bb3 F4 C5", C="C3 G3 D4 E4 C5", Dm="D3 A3 F4 C5 E5", FA="A2 F3 C4 G4 C5"); CHO = dict(F="A4 C5 E5", Am="G4 C5 E5", Bb="A4 D5 F5", Gm="Bb4 D5 F5", Cs="Bb4 C5 F5", C="G4 C5 E5", Dm="A4 C5 F5", FA="A4 C5 F5")
def chord_at(sec): x = (sec - s.head) / BAR + .01; b = max(0, min(len(BC) - 1, int(x))); return BC[b].split()[int((x - int(x)) * 2)]
def harm(N, lo=-9, hi=-3): return [(a, d, next((p + k for k in sorted(range(lo, hi + 1), key=lambda k: abs(abs(k) - 4)) if round(p + k) % 12 in CP[chord_at(a)]), p - 5 if hi < 0 else p + 5), w, "") for a, d, p, w, f in N]
# ==================== 音 ====================
def rel(x, d, r): n, m = int(d * SR), int(r * SR); y = x[:n + m].copy(); k = len(y) - n; y[n:] *= (np.cos(np.linspace(0, np.pi / 2, k))[:, None] ** 1.5).astype(F) if k > 0 else 1; return y
@functools.lru_cache(None)
def tone(fn, m, sec=1.6): return norm(getattr(HS, fn)(m, sec).astype(F))
MONO = lambda x: pan(x, 0, 0); tn = lambda f, u: np.sin(2 * np.pi * f * u)
def wide(ns, d, v=1.0, fn="saw_keys", a=20, z=260): return fade(sum(pad(pan(rel(tone(fn, N_(n), 6.0), d, .35), (-.8, .6, -.35, .8, .1)[i % 5]), int((d + .4) * SR)) for i, n in enumerate(ns.split())), a, z) * .3 * v
@functools.lru_cache(None)
def ice(m, l=2.2): u = t_(l); f = hz(m); return fade(mixn(S2((tn(f, u) * np.exp(-u / .7) + .3 * tn(2.756 * f, u) * np.exp(-u / .16) + .12 * tn(5.404 * f, u) * np.exp(-u / .05)) * np.minimum(1, u / .002)) * .8, eq(nz(.015, int(m)) * np.exp(-t_(.015) / .003)[:, None].astype(F), hp(3000)) * .12), .4, 500)      # 氷: ガラスの棒をたたいた時の、倍音の並び
def crunch(v=1.0, seed=1, l=.17):      # 雪をふむ音: こまかい粒が、つぎつぎに つぶれる
    r = np.random.default_rng(seed); u = t_(l); g = np.zeros(len(u))
    for k in range(26): a = l * .72 * r.random() ** 1.15; g += (u >= a) * np.exp(-np.maximum(0, u - a) / r.uniform(.002, .007)) * r.uniform(.3, 1) * (1 - .55 * a / l)
    return fade(mixn(eq(nz(l + .01, seed)[:len(u)] * (g / g.max())[:, None].astype(F), hp(500), bp(900, 6200, 1), pk(1500, 4, .9)), S2(osc(150 * np.exp(-u / .06) + 62) * np.exp(-u / .035)) * .35) * v, .5, 25)
@functools.lru_cache(None)
def stone(k): return fade(eq(cut(semi(smp("Claves1_Hit_v3_rr1"), 2 + 4 * k), .08, 55), hp(800)), .1, 40)      # 石ころの目「カチッ」
def nose(m, d=.22, v=1.0): return mixn(rel(tone("pulse_pluck", m), d, .18), ice(m + 12, 1.2) * .22) * v      # にんじんの鼻の、小さな節
def kik(l=.24): return fade(norm(HS.punch_kick(29).astype(F)), .1, 40)[:int(l * SR)]
def sub(m, d): u = t_(d); f = hz(m) * (1 + .5 * np.exp(-u / .018)); return MONO(fade(clip(S2(osc(f) * .9 + .25 * osc(2 * f) * np.exp(-u / .6)), 4, .8), 5, 140))
@functools.lru_cache(None)
def wind(sec): u = t_(sec); f = 520 + 260 * np.sin(2 * np.pi * u / 7.3) + 140 * np.sin(2 * np.pi * u / 2.9 + 1); return fade(sweep(eq(nz(sec + .01, 12)[:len(u)] * (.55 + .45 * np.sin(2 * np.pi * u / 5.2 - 1))[:, None].astype(F), hp(250)), f, "bp", .9), 900, 1200)
@functools.lru_cache(None)
def _ah(k): return st(T.sing([(.05, 3.6, "G4", k, "0")], 3.9, "soft", seed=37))[int(.4 * SR):int(3.4 * SR)]
def choir(ns, sec, k="う", a=200, z=400):
    o = 0; n = int(sec * SR)
    for i, x in enumerate(ns.split()): y = semi(_ah(k), N_(x) - 67); y = np.tile(np.vstack([y, y[::-1]]), (n // (2 * len(y)) + 1, 1))[:n]; o = o + pan(y, (-.85, .8, -.3)[i % 3])
    return fade(o, a, z) * .5
def boom(): u = t_(1.6); f = 41 + 60 * np.exp(-u / .04); return fade(mixn(S2(osc(f) * np.exp(-u / .5)) * .9, eq(cut(smp("BDrumNew_hit_v7_rr1"), .9, 600), lp(2200)) * .5), 2, 500)
@functools.lru_cache(None)
def drip(m, l=.6): u = t_(l); f = hz(m); return fade(S2(osc(f * (1 + .85 * (1 - np.exp(-u / .028)))) * np.exp(-u / .05) * np.minimum(1, u / .003) + .35 * tn(f * 1.85, u) * np.exp(-u / .16) * np.minimum(1, u / .02)), .3, 80)      # 水のしずく: 落ちた あわの音は、音の高さが、すっと上がる
def splash(seed=1, v=1.0): u = t_(.32); return mixn(fade(eq(nz(.33, 700 + seed)[:len(u)] * (np.minimum(1, u / .004) * np.exp(-u / .055))[:, None].astype(F), hp(700), lp(5200)), .5, 40) * .55 * v, drip(62 + seed % 3 * 3) * .9)      # ぴちゃ（2番のサビの、スネアの代わり）
def fall(x, lo=-9, l=.5): n = len(x); return x[np.minimum(n - 1, np.cumsum(2 ** (np.linspace(0, lo, int(l * SR)) / 12)).astype(int))] * np.linspace(1, .6, int(l * SR))[:, None].astype(F)      # 落ちていく
def thud(v=1.0): u = t_(.3); return fade(mixn(S2(osc(92 * np.exp(-u / .05) + 55) * np.exp(-u / .06)), crunch(.5, 9, .12)) * v, .5, 40)
def melt(ns, d, st_=-3.0):      # 和音が、とけて、下がっていく
    x = wide(ns, d + .5, 1.0, "saw_keys", 30, 100); n = int(d * SR); u = np.linspace(0, 1, n); i = np.cumsum(2 ** (st_ * u ** 2 / 12)); j = np.minimum(i.astype(int), len(x) - 2); w = (i - i.astype(int))[:, None]; return fade((x[j] * (1 - w) + x[j + 1] * w).astype(F), 5, 700)
CR = fade(eq(cut(smp("drum_splash_soft"), 2.2, 1500), hp(800)), .3, 1200)
def swell(c, b, z=6, g=0.0, fn="dark_wide"): x = wide(WD[c], (z + 1.4) * q16, 1.0, fn, 5, 30); n = int(z * q16 * SR); P("sk", fade(x[::-1][-n:] * (np.linspace(0, 1, n) ** 2)[:, None].astype(F), 20, 6), t(b) - z * q16, g)
# ==================== 並べる ====================
KT = []
def snowfall(b, n=5, g=0.0, up=0, seed=0):      # 降る雪: 1小節を12に分けた場所（2拍に3つ）へ、上から下へ落ちる音を置く
    r = np.random.default_rng(1000 + b * 7 + seed); c = BC[b].split()[0]; K = sorted({N_(x + o) for o in "567" for x in CHP[c].split()[:4] if 79 + up <= N_(x + o) <= 98 + up}, reverse=True); pos = sorted(r.choice(12, n, replace=False)); i = int(r.integers(0, 3))
    for q in pos: P("gl", ice(int(K[min(i, len(K) - 1)])), t(b, q * 4 / 3) + R.normal(0, .004), g - 5 * r.random(), r.uniform(-.9, .9)); i += int(r.integers(1, 3)); i = i if i < len(K) else int(r.integers(0, 2))
def nose_(b, x, g=0.0): [P("ns", nose(N_(n), float(l) * q16 * .8), t(b, float(q)), g, (.3, .45, .2)[i % 3]) for i, (q, n, l) in enumerate(e.split() for e in x.split("|"))]
def band():
    KT.clear(); P("wn", wind((PR + 1) * BAR), t(0), 0)
    for b in range(0, C1): P("pd", wide(WD[BC[b].split()[0]], BAR * .99, 1.0, "dark_wide", 300, 500), t(b), (-1 if b < A1 else -3) + (2 if b >= PR else 0)) if len(set(BC[b].split())) == 1 else [P("pd", wide(WD[c], BAR * .49, 1.0, "dark_wide", 200, 300), t(b, 8 * i), -1) for i, c in enumerate(BC[b].split())]
    # ---- 前奏: 雪がふる → だれかが来て、雪をころがして、体を作る
    for b in range(A1): snowfall(b, (4, 5, 5, 6, 5, 4)[b], 0)
    for j, (b, q, p_, g) in enumerate(((2, 8, -.9, -9), (2, 14, -.75, -7.5), (3, 4, -.6, -6), (3, 10, -.45, -4.5), (4, 0, -.3, -3), (4, 6, -.2, -2))): P("cn", crunch(1, 20 + j), t(b, q), g, p_)
    for j, (b, q) in enumerate(((4, 11), (4, 13), (4, 14), (5, 0), (5, 2), (5, 3), (5, 5.33), (5, 6.67), (5, 8), (5, 10), (5, 11))): P("cn", crunch(1, 40 + j, .11 + .02 * (j % 3)), t(b, q), -1.5 - 2 * (j % 2), .25 * (-1) ** j)      # ぽん、ぽんと、雪を固める
    # ---- Aメロ: 体ができる順に、音がふえる
    for b in range(A1, C1): snowfall(b, 3 if b < PR else 4, -3)
    for b in range(A1 + 2, C1):      # 「生まれた」: 心臓
        for q, g in ((0, 0), (3, -4), (8, -1), (11, -5)) if b < PR else ((0, 0), (3, -4), (7, -3), (10, 0), (14, -3)): P("kk", kik(), t(b, q), g); KT.append(t(b, q)) if q in (0, 8, 10) else None
        P("sb", sub(N_({"Am": "A1", "Bb": "Bb1", "F": "F1", "Gm": "G1", "Cs": "C2", "C": "C2", "Dm": "D2"}[BC[b].split()[0]]), BAR * .8), t(b), -2)
    nose_(A1 + 4, "12 A5 1|13 C6 1|14 D6 2")      # 「にんじんの鼻」
    for q, k, p_ in ((12, 0, -.7), (14, 1, .7)): P("st", stone(k), t(A1 + 5, q), 2, p_)      # 「石ころの目」カチ・カチ
    for b in range(A1 + 6, C1): [P("st", stone(k), t(b, q), g, p_) for q, k, g, p_ in (((2, 0, -4, -.7), (5, 1, -6, .7), (10, 0, -5, -.7), (12, 1, -3, .7)) if b % 2 == 0 else ((2, 1, -4, .7), (7, 0, -6, -.7), (10, 1, -5, .7), (13, 0, -4, -.7), (15, 1, -7, .7)))]
    nose_(A1 + 6, "11 C6 1|12 D6 1.5|14 F6 1"); nose_(PR, "12 A5 1|13 C6 1|15 D6 1"); nose_(PR + 2, "14.67 C6 1|15.33 D6 1")
    for j, q in enumerate((8, 9.33, 10.67, 12, 13, 14, 15)): P("cn", crunch(1, 60 + j, .1), t(C1 - 1, q), -7 + j, .5 * (-1) ** j)
    swell("F", C1, 7, 0)
    # ==================== サビ ====================
    P("bm", boom(), t(C1), 0); P("cr", CR, t(C1), 0, .2); P("bm", boom(), t(C1 + 8), -3); P("cr", CR, t(C1 + 8), -3, -.3); P("cr", CR, t(C1 + 4), -7, .3)
    KP = ((0, 7, 10), (0, 3, 10, 13), (0, 6, 7, 11), (0, 5, 10)); HP = ("O.o.oo.o.o.oo.o.", "o.oo.o.oO.o.o.oo", "O.o.o.oo.oo.o.o.", "oo.o.o.oo.o.")      # 最後の型は3連符
    for i in range(12):
        b = C1 + i; last = i == 11; C_ = BC[b].split()
        for q in (KP[i % 4] if not last else (0, 13)): P("kk", kik(.3), t(b, q), 2 if q == 0 else 0); KT.append(t(b, q))
        if not last:
            P("sn", mixn(crunch(1, 80 + i, .2), crunch(.7, 180 + i, .13)), t(b, 8), 0, 0); [P("cn", crunch(1, 300 + i * 4 + j, .09), t(b, q), -9 - j, (-.4, .4)[j % 2]) for j, q in enumerate(((15,), (6, 14.67, 15.33), (15,), (11, 13))[i % 4])]
            p = HP[i % 4]; [P("st", stone((j + i) % 2), t(b, j * 16 / len(p)) + R.normal(0, .002), (0 if x == "O" else -4) - 3, (-.6, .6)[j % 2]) for j, x in enumerate(p) if x != "."]
        for j, c in enumerate(C_ if C_[0] != C_[1] else C_[:1]): L = 16 // (2 if C_[0] != C_[1] else 1); P("wd", wide(WD[c], L * q16 * (.98 if not last else .08), 1.0, "saw_keys", 15, 220 if not last else 60), t(b, 8 * j), 0); P("cho", choir(CHO[c], L * q16 * 1.03, "う" if i < 8 else "あ", 60, 250), t(b, 8 * j), (-3 if i < 4 else -1) + (1.5 if i >= 8 else 0)) if not last else P("wd", wide(WD[c], 5 * q16, 1.0, "saw_keys", 15, 500), t(b, 13), 0); P("sb", sub(N_({"F": "F1", "Bb": "Bb1", "Dm": "D2", "Am": "A1", "C": "C2", "FA": "A1", "Gm": "G1", "Cs": "C2"}[c]), L * q16 * (.8 if not last else .1)), t(b, 8 * j), -1)
        if not last: snowfall(b, 6, -1)
    for b, x in ((1, "14 C6 1|15 D6 1"), (3, "13 G5 1|14 A5 1|15 C6 1"), (4, "11 A5 1|12 C6 1.5|14 D6 1"), (6, "15 F6 1"), (7, "13.33 D6 1|14.67 C6 1"), (8, "11.5 C6 1|13 D6 1|14.5 F6 1"), (10, "11 D6 1|12 E6 1|13 G6 1.5")): nose_(C1 + b, x, 0)
    # ==================== 夜の道: ざっ、ざっ、と歩く ====================
    P("wn", wind(4.5 * BAR), t(IT - 1), 1)
    for i in range(4):
        b = IT + i; snowfall(b, 5, 0); P("pd", wide(WD[BC[b].split()[0]], BAR * .99, 1.0, "dark_wide", 200, 500), t(b), -1)
        for j, q in enumerate(((0, 6, 8, 14), (4, 6, 12, 14))[i % 2]): P("cn", crunch(1, 500 + i * 5 + j, .19), t(b, q), 0 if j % 2 == 0 else -3, (-.35, .35)[j % 2] if i < 3 else .2 * j)
        for q in ((2, 10), (7, 15))[i % 2]: P("st", stone(q % 2), t(b, q), -4, (-.7, .7)[q % 2])
    nose_(IT, "2 C6 1|3 D6 1.5|5 F6 2|10 D6 1|11 C6 3"); nose_(IT + 1, "4 A5 1|5 C6 1|6.67 D6 1|8 A5 4"); nose_(IT + 2, "2 Bb5 1|3 D6 1.5|5 F6 2|10 G6 1|11 F6 3"); nose_(IT + 3, "4 E6 1|5 D6 1|6.67 C6 1|8 G5 6")
    if os.environ.get("ONE"): P("bm", boom(), t(END), -4); P("pd", wide(WD["F"], BAR, 1.0, "dark_wide", 60, 1500), t(END), 1); [P("gl", ice(int(N_(n))), t(END, i * 1.5), -i, p_) for i, (n, p_) in enumerate((("A6", -.5), ("G6", .5), ("E6", -.2), ("C6", .3)))]
def band2():
    HB = ((0, 0), (3, -4), (8, -1), (11, -5))
    # ==================== 2番: あたたかい風。体の部品が、1つずつ なくなる ====================
    P("wn", eq(wind(9.5 * BAR), hs(2500, 4)), t(V2 - .3), -2)
    for b in range(V2, V2 + 7):
        c = BC[b].split()[0]; x = wide(" ".join(WD[c].split()[2:] if b >= V2 + 4 else WD[c].split()), BAR * .99, 1.0, "dark_wide", 300, 500); P("pd", x, t(b), (-2, -2, -3, -3, -5, -6, -9)[b - V2])
        if b < V2 + 6: [P("kk", kik(.2), t(b, q), g - 1.4 * (b - V2)) for q, g in HB]; P("sb", sub(N_({"Am": "A1", "Bb": "Bb1", "F": "F1", "Dm": "D2", "FA": "A1"}[c]), BAR * .75), t(b), -3 - 1.5 * (b - V2))
    for b in range(V2, V2 + 3): [P("st", stone(k), t(b, q), g, p_) for q, k, g, p_ in (((2, 0, -4, -.7), (5, 1, -6, .7), (10, 0, -5, -.7), (12, 1, -3, .7)) if b % 2 == 0 else ((3, 1, -4, .7), (7, 0, -6, -.7), (11, 1, -5, .7), (14, 0, -4, -.7)))]
    nose_(V2, "14 D6 1|15 C6 1"); nose_(V2 + 1, "13 A5 1|14 C6 1|15 D6 1")
    for i, (q, n) in enumerate(((13, "D6"), (14, "C6"), (15, "A5"))): P("ft", fall(nose(N_(n), .3), -5 - 3 * i, .3), t(V2 + 2, q), -i, .2)      # 「にんじんが 落ちて」
    P("cn", thud(), t(V2 + 3, 0), 3, .2)
    for i, q in enumerate((13, 14.4, 15.3, 15.9, 16.3)): P("st", fall(np.vstack([stone(1), np.zeros((4000, 2), F)]), -3, .07), t(V2 + 3, q), 2 - 2.6 * i, .6 + .07 * i)      # 「目も ひとつ 落ちた」: 右の石が、はねて、止まる
    for b in range(V2 + 4, P2 + 3): P("st", stone(0), t(b, (3, 10, 6, 12, 4, 11, 7)[b - V2 - 4]), -3, -.7)      # 左の石だけが残る
    r = np.random.default_rng(61)
    def drops(b, n, g, grid=16, lo=74, hi=94):
        K = [m for m in range(lo, hi) if m % 12 in CP[BC[b].split()[0]]]
        for q in sorted(r.choice(grid, n, replace=False)): c = BC[b].split()[0 if q < grid / 2 else -1]; K = [m for m in range(lo, hi) if m % 12 in CP[c]]; P("dp", drip(int(r.choice(K))), t(b, q * 16 / grid) + R.normal(0, .006), g - 5 * r.random(), r.uniform(-.9, .9))
    for i, b in enumerate(range(V2, P2)): drops(b, (1, 2, 2, 3, 3, 3, 2, 3)[i], -2, 12 if i % 2 else 16)
    drops(P2, 1, -2); P("dp", drip(81), t(P2 + 1, 12), 3, -.2); P("dp", drip(77), t(P2 + 1, 15), 1, .3); drops(P2 + 2, 2, -2); drops(P2 + 3, 3, -2, 12)      # 「泣くから」: なみだが 2つ
    [P("kk", kik(.2), t(b, q), -9) for b in range(P2, C2) for q in (0, 3)]
    P("pd", wide("F4 A4 C5", 2 * BAR, 1.0, "dark_wide", 1500, 300), t(P2 + 2), -9)
    # ==================== 2番のサビ: 同じ歌が、水になっていく（音のふたが、だんだん しまる） ====================
    KP = ((0, 7, 10), (0, 10, 13), (0, 6, 11), (0, 10))
    for i in range(12):
        b = C2 + i; C_ = BC[b].split(); wet = i < 8
        if wet:
            for q in KP[i % 4]: P("kk", kik(.24), t(b, q), (1 if q == 0 else -1.5) - .5 * i); KT.append(t(b, q))
            P("sn", splash(i), t(b, 8), 0, 0); drops(b, 5, 1, 12 if i % 4 == 3 else 16); [P("st", stone(0), t(b, q), -5, -.7) for q in ((4, 11), (3, 12), (6, 13), (4, 14))[i % 4]]
            for j, c in enumerate(C_ if C_[0] != C_[1] else C_[:1]):
                L = 16 // (2 if C_[0] != C_[1] else 1)
                if (i, j) == (7, 1): P("ml", melt(WD[c], 1.5 * BAR), t(b, 8), 1); break
                P("wd", wide(WD[c], L * q16 * .98, 1.0, "saw_keys", 25, 260), t(b, 8 * j), .5); P("cho", choir(CHO[c], L * q16 * 1.03, "う", 80, 250), t(b, 8 * j), -1); P("sb", sub(N_({"F": "F1", "Bb": "Bb1", "Dm": "D2", "Am": "A1", "C": "C2", "FA": "A1", "Gm": "G1", "Cs": "C2"}[c]), L * q16 * .85), t(b, 8 * j), -1 - .3 * i)
        else:      # 水たまり: 空がうつる
            P("pd", wide(WD[C_[0]] if i < 11 else "C4 E4 G4", (BAR if i < 11 else 5 * q16), 1.0, "dark_wide", 400, 700 if i < 11 else 200), t(b), -3); drops(b, (2, 2, 1)[i - 8], -1, 12) if i < 11 else None
    P("bm", boom(), t(C2), -3); P("cr", CR, t(C2), -5, .2)
    for i, (n, q, p_) in enumerate((("A5", 7, 0), ("F6", 9.33, -.5), ("C6", 10.67, .5), ("A6", 12, -.7), ("F6", 14, .7), ("C7", 17, 0))): P("dp", drip(N_(n)), t(C2 + 11, q), 6 - 2.6 * i, p_)      # 「ひとつ 跳ねた」
    # ==================== 土の中 → 木をのぼる ====================
    u = t_(4.6 * BAR); P("er", fade(eq(nz(4.6 * BAR + .01, 55)[:len(u)] * (.7 + .3 * np.sin(2 * np.pi * u / 6))[:, None].astype(F), hp(40), lp(260)), 900, 2500), t(BR - .3), 0)
    for b in range(BR, BR + 4): [P("hb", kik(.2), t(b, q), g) for q, g in ((0, 0), (3, -4))]; P("lw", wide(" ".join(WD[BC[b].split()[0]].split()[:3]), BAR * 1.02, 1.0, "dark_wide", 300, 500), t(b), 0); P("sb", sub(N_({"Dm": "D2", "Bb": "Bb1", "Gm": "G1", "Am": "A1"}[BC[b].split()[0]]), BAR * .9), t(b), -5)
    UP = [m for m in range(N_("F3"), N_("G6") + 1)]; k = 0; prev = N_("E3")
    for i in range(4):      # 根から吸い上げられて、上へ、上へ（16分で、のぼるだけ。小節ごとに、のぼる早さが変わる）
        b = BR + 4 + i; Q = ((0, 3, 6, 8, 11, 14), (0, 2, 3, 6, 8, 10, 11, 14), (0, 1, 3, 4, 6, 8, 9, 11, 12, 14), (0, 1, 2, 3, 4, 5, 6, 7, 8))[i]
        for j, q in enumerate(Q): c = CP[BC[b].split()[0 if q < 8 else 1]]; tgt = N_("F3") + 38 * (i + q / 16) / 3.6; prev = min((m for m in UP if m % 12 in c and m >= min(prev - (3 if j % 3 == 2 else -1), N_("G6") - 7)), key=lambda m: abs(m - tgt)); P("up", nose(prev, 1.6 * q16), t(b, q), -4 + 1.1 * i, .5 * (-1) ** j)
        for q in ((0, 6, 8), (0, 4, 8, 11), (0, 3, 4, 8, 11, 12), (0, 2, 4, 6))[i]: P("kk", kik(.24), t(b, q), -7 + 2 * i); KT.append(t(b, q))
        for j, c in enumerate(BC[b].split()[:2 if i == 3 else 1]): P("pd", wide(WD[c], (BAR if i < 3 else (BAR / 2 if j == 0 else 1.5 * q16)) * .99, 1.0, "dark_wide", 120, 300 if i < 3 else 60), t(b, 8 * j), -4 + 1.3 * i)
    # ==================== さいごのサビ: 花（本物の楽器は s6_01_band.py） ====================
    for i in range(16):
        b = C3 + i; C_ = BC[b].split(); petal = i not in (12, 15)
        if petal: snowfall(b, 5 if i < 8 else 6, 0, 0, 5)
        if i in (12, 15): continue
        for j, c in enumerate(C_ if C_[0] != C_[1] else C_[:1]):
            L = 16 // (2 if C_[0] != C_[1] else 1); P("wd", wide(WD[c], L * q16 * .98, 1.0, "saw_keys", 15, 220), t(b, 8 * j), -3.5 + (i >= 8) * 1.5 - (i == 13) * 3); P("cho", choir(CHO[c], L * q16 * 1.03, "あ", 60, 250), t(b, 8 * j), (0 if i < 8 else 1.5) - (i == 13) * 3); P("sb", sub(N_({"F": "F1", "Bb": "Bb1", "Dm": "D2", "Am": "A1", "C": "C2", "FA": "A1", "Gm": "G1", "Cs": "C2"}[c]), L * q16 * .85), t(b, 8 * j), -4)
    for b, g in ((C3, 1), (C3 + 8, 0), (C3 + 14, 0)): P("bm", boom(), t(b), g)
    # 「冷たい」: 何もかも止まって、冬の氷の音が、ひとつだけ
    for i, (n, q, p_) in enumerate((("A6", 6, 0), ("F6", 7.33, -.5), ("C6", 8.67, .5), ("A5", 10, -.2))): P("gl", ice(N_(n)), t(C3 + 12, q), 5 - 1.5 * i, p_)
    P("wd", wide(WD["Cs"], 4.6 * q16, 1.0, "saw_keys", 15, 60), t(C3 + 15), -2); P("wd", wide(WD["F"], BAR * 1.3, 1.0, "saw_keys", 15, 1100), t(OT), -1); P("cho", choir(CHO["F"], BAR * 1.3, "あ", 60, 1100), t(OT), 1); P("cho", choir(CHO["Cs"], 4.8 * q16, "あ", 60, 80), t(C3 + 15), 1); P("bm", boom(), t(OT), 0); P("sb", sub(29, BAR * .9), t(OT), -4)
    # ==================== 終わり: 花びらが、ゆっくり落ちる。最後に、カチ・カチ ====================
    for i in range(5): snowfall(OT + i, (5, 5, 4, 4, 3)[i], -1, 0, 9); P("pd", wide(WD[BC[OT + i].split()[0]], BAR * (.99 if i < 4 else .5), 1.0, "dark_wide", 300, 500), t(OT + i), -3 - i); [P("hb", kik(.2), t(OT + i, q), g - 1.5 * i) for q, g in ((0, 3), (3, -1))]
    P("pd", wide(WD["Cs"], BAR * .5, 1.0, "dark_wide", 200, 400), t(OT + 4, 8), -7); P("pd", wide(WD["F"], BAR * 1.3, 1.0, "dark_wide", 250, 1600), t(OT + 5), -5)
    for i, (n, q, p_) in enumerate((("C6", 2, .3), ("A5", 5.33, -.3))): P("gl", ice(N_(n)), t(OT + 5, q), -2 - 2 * i, p_)
    P("st", stone(0), t(OT + 5, 11), 4, -.7); P("st", stone(1), t(OT + 5, 14), 4, .7)
STEM = {"pno": -21, "kit": -15.5, "acf": -19, "aco": -20.5, "pns": -21, "bass": -18}
def stems():
    a = int(round((s.o + T0 - s.head) * SR))
    for k in STEM:
        f = f"{BAND}/{k}.flac"
        if not os.path.exists(f) or "b_" + k in os.environ.get("TSKIP", "").split("+"): continue
        with sf.SoundFile(f) as h:
            i = max(0, a); h.seek(min(i, h.frames)); x = h.read(s.n + min(0, a), dtype="float32", always_2d=True); x = np.vstack([np.zeros((-a, 2), F), x]) if a < 0 else x; s.T["b_" + k] = pad(st(x), s.n)
def voices():
    g = F_.sing(T, sCons=1.9, hCons=1.6); L2 = V2L + P2L + C2L + BRL + C3L; V = {}; fr = lambda N, b, z=999: [e for e in N if t(b) - .01 <= e[0] < t(z) - .01]
    BIG = CL + C2L + fr(BRL, BR + 4) + C3L; V["lead"] = g(VL + PL + CL + L2, 2, "clear"); V["dl"], V["dr"] = g(BIG, 3, "clear", glide=.06), g(BIG, 4, "clear", glide=.035); V["hs"] = g(harm(PL + P2L + BIG), 5, "clear"); V["hi"] = g(harm(fr(CL, C1 + 4, C1 + 6) + fr(CL, C1 + 8) + fr(C2L, C2 + 2, C2 + 6) + fr(C3L, C3 + 2, C3 + 4) + fr(C3L, C3 + 8), 3, 5), 6, "soft"); return V
LV = {"dp": -26, "ft": -25, "ml": -24, "hb": -22, "er": -34, "lw": -23, "up": -24, "wn": -38, "pd": -23, "gl": -23, "cn": -25, "kk": -20, "sb": -20, "ns": -23, "st": -31, "bm": -21, "cr": -31, "sn": -22, "wd": -25, "cho": -27, "sk": -23, **{"b_" + k: v for k, v in STEM.items()}}
VLV = -12.8; MADO = tuple(a + b for a, b in zip(LIKED, (1.2, .8, 0, -.4, -.6, -.6, -1.0, -.6, -.5)))
def mixdown(V, out, log=print):
    stems(); kt = sorted(KT); D_ = lambda x, a=.4, r=.12: s.duck(x, kt, a, .01, r); rv = lambda x, a, sec, **k: x + hall(x, sec, **{"lo": 350, **k})[:s.n] * a
    FX = {"wn": lambda x: rv(x, .3, 2.6), "pd": lambda x: D_(rv(eq(x, hp(130), lp(6500)), .25, 2.8), .3), "gl": lambda x: rv(x, .5, 3.4, lo=700), "cn": lambda x: rv(x, .1, 1.2), "kk": lambda x: x, "sb": lambda x: x, "ns": lambda x: rv(x, .28, 2.2, lo=500), "st": lambda x: rv(x, .18, 1.4), "bm": lambda x: rv(x, .3, 2.6, lo=60, hi=3000), "cr": lambda x: rv(x, .2, 2.2), "sn": lambda x: rv(comp(x, -18, 3, 3, 80, 2), .22, 1.7, lo=300, hi=6000), "wd": lambda x: D_(rv(eq(x, hp(160), pk(700, -3, .8), lp(9000)), .22, 2.4), .5, .16), "cho": lambda x: D_(rv(eq(x, hp(240), lp(9500)), .4, 3.0), .3, .15), "sk": lambda x: rv(x, .1, 1.4),
          "b_acf": lambda x: rv(eq(x, hp(90), pk(230, -2, 1)), .18, 2.0), "b_aco": lambda x: rv(eq(x, hp(170), pk(230, -2.5, 1), hs(7500, -1)), .12, 1.6), "b_pns": lambda x: rv(eq(x, hp(80), pk(300, -2, 1)), .25, 2.4), "b_bass": lambda x: body(eq(x, hp(32), lp(3200)), .8)}
    bus = lambda k: {"kk": "dr", "sn": "dr", "cn": "dr", "st": "dr", "b_bass": "lo", "sb": "lo", "bm": "lo", "b_kit": "dr", "hb": "lo", "er": "lo"}.get(k, "mus"); RP = {"wn": [(0, -2.5), (IT, 0)], "pd": [(0, 1.5), (A1, 0)], "cn": [(0, -2), (A1, 0), (C1, -2), (IT, 2)], "gl": [(0, 2), (A1, 0), (C1, -2), (IT, 1)], "sb": [(0, 0), (C1, -3), (V2, 0), (C2, -1), (C3, -3)], "b_acf": [(0, 0), (V2, 2.2), (C2, 1.5), (BR, 0), (OT, 2)], "b_kit": [(0, -4), (C3, 0)], "up": [(0, -1)], "kk": [(0, 0), (C2, 1.5), (BR, 0)], "dp": [(0, 0)]}
    RP = {k: [e for e in v if e[0] < END] for k, v in RP.items()}
    def lid(x):      # 2番のサビ: 音のふたが、だんだん しまる（水の中に入っていくように）
        i, j = int((t(C2) - s.o) * SR), int((t(C2 + 8) - s.o) * SR)
        if ONE or j <= 0 or i >= s.n: return x
        f = np.geomspace(9500, 750, j - i); a, z = max(0, i), min(s.n, j); y = x.copy(); y[a:z] = sweep(x[a:z], f[a - i:z - i], "lp", .7); return y
    fw, fc = FX["wd"], FX["cho"]; FX["wd"] = lambda x: lid(fw(x)); FX["cho"] = lambda x: lid(fc(x))
    FX.update({"dp": lambda x: rv(x, .5, 3.4, lo=450), "ft": lambda x: rv(x, .25, 1.8), "ml": lambda x: rv(eq(x, hp(150), lp(2600)), .35, 3.2), "hb": lambda x: rv(eq(x, lp(900)), .2, 2.0, lo=60), "er": lambda x: x, "lw": lambda x: rv(eq(x, hp(60), lp(620)), .3, 3.0, lo=150), "up": lambda x: rv(x, .3, 2.4, lo=400), "b_pno": lambda x: D_(rv(eq(x, hp(120), pk(320, -2, 1), hs(6000, 1)), .2, 2.2), .25), "b_kit": lambda x: rv(comp(x, -16, 2.5, 8, 120, 1), .1, 1.6, lo=250)})
    G = F_.tracks(LV, FX, RP, bus); [G.setdefault(k, np.zeros((s.n, 2), F)) for k in ("dr", "lo", "mus")]; mus = G["mus"]
    veq = lambda x, h=115: eq(st(x), hp(h), pk(2700, -2, .7), hs(5500, -1.5)); on = lambda k: np.abs(V[k]).max() > 1e-4; fx = lambda k, L_, p=0.0, h=230, d=4: 0 if not on(k) else pan(F_.lv("v_" + k, veq(vox(V[k], d, .4), h), L_), p)
    QD, QM, QY = (F_.steps([e for e in S_ if e[0] < END]) for S_ in ([(0, 0), (C1, -.5), (IT, 0), (C2, -.5), (BR, 0)], [(0, 0), (A1, -.8), (PR, -1), (C1, -1.4), (IT, 0), (V2, -.8), (P2, -.5), (C2, -1.2), (BR, -.7), (BR + 4, -1.2), (C3, -1.6), (OT, 0)], [(0, -.5), (A1, -1.6), (PR, -1), (C1, .8), (IT, -1), (V2, -1.6), (P2, -2), (C2, .3), (C2 + 8, -1), (BR, -1.6), (BR + 4, -.6), (C3, 1.1), (OT, -1)]))
    if V is None: vo = mus * 0; mx = clip(G["dr"], 1.0, .6) + G["lo"] + mus
    else:
        ld = F_.lv("v_lead", veq(vox(V["lead"], 3.5)), VLV) if on("lead") else mus * 0; vo = ld + fx("dl", -25, -.9) + fx("dr", -25, .9) + fx("hs", -25, .15) + fx("hi", -28, -.2); vo = vo + hall(vo, 2.2, 24, 420, 7500)[:s.n] * .11 + (F_.lv("v_far", eq(hall(st(V["lead"]), 3.6, 44, 450, 5000)[:s.n], hp(350)), -27) if on("lead") else 0)
        e = np.clip((20 * np.log10(envf(vo, 5, 140) + 1e-6) + 34) / 14, 0, 1); mid = eq(mus, bp(800, 6000, 1)); hi_ = eq(mus, hp(6500, 1)); mus = mus - mid * (1 - dB(-8 * e))[:, None].astype(F) - hi_ * (1 - dB(-5 * e))[:, None].astype(F); dm = eq(G["dr"], bp(1400, 9500, 1)); dr = G["dr"] - dm * (1 - dB(-5 * e))[:, None].astype(F); mx = clip(dr, 1.0, .6) * QD + (G["lo"] + mus) * QM; F_.loud(vo, mx, ((6, 10), (10, 14), (14, 18), (18, 24), (24, 30)) + (() if ONE else ((34, 38), (38, 42), (42, 46), (46, 50), (50, 54), (54, 58), (58, 62), (62, 66), (66, 74), (74, 78), (78, 82))), log)
    y = (mx + vo) * QY; q = out.rsplit(".", 1)[0]; sf.write(q + "-mx.wav", mx, SR, subtype="FLOAT"); sf.write(q + "-vo.wav", vo, SR, subtype="FLOAT"); return F_.finish(y, out, [pk(180, .5, .8), pk(320, -1, .9), hs(9000, 1.0)], 1800, log, MADO, -7.0), vo
if __name__ == "__main__" and "mix" in sys.argv:
    import time; tm = time.time(); V = voices() if "inst" not in sys.argv else None; print("歌", round(time.time() - tm), "秒", flush=True); band(); None if ONE else band2(); print("音の種類", len(s.T), round(time.time() - tm), "秒", flush=True); y, vo = mixdown(V, sys.argv[sys.argv.index("mix") + 1]); print("長さ", round(len(y) / SR, 1), "秒", round(time.time() - tm), "秒")
