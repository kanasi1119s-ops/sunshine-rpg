#!/usr/bin/env python3
# nd-04「Storm in a Bottle」（仮）— 重音テト（クリア）。186・イ短調（さいごだけ、イ長調＝晴れ）
# 世界: 小さな嵐を、びんの中で飼っている。歌うと、ゴロゴロと、のどを鳴らす。夜を食べて、大きくなる。でも、きみに会う日だけ、言うことをきかない
# 決まり（曲のしくみ）:
#   1. 曲の形は、台風の形そのまま: びんの中 → 風が強くなる → 暴風 → 目（しんと晴れた、まん中） → 吹き返し（風の向きが、逆になる） → 台風のあとの青空
#   2. はじめの楽団は、びんの中にいる（せまい・小さい・低い音がない）。ふたが開くと、同じ嵐が、本当の大きさになる
#   3. 渦（うず）: サビの和音は、短3度ずつ、らせん階段のように上がる（イ短調→ハ短調→変ホ短調→嬰ヘ短調）。同じ「さらって」の節が、1周で1オクターブ分、まき上がる
#   4. 吹き返しでは、らせんが上から下へ、左右の回る向きも、逆になる
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools/neo"))
from voice import *
import neo
BPM = 186; W = "/tmp/nd4"; os.makedirs(W, exist_ok=True); s = Song(BPM, 43, tail=1.5); q16 = s.b / 4; T = Teto(); R = np.random.default_rng(14); TOT = s.n / SR
N_ = lambda n: float(n2m(n) if isinstance(n, str) else n)
t_ = lambda sec: np.arange(int(sec * SR)) / SR
osc = lambda f, ph=0.0: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, np.shape(f))) / SR + ph)
nz = lambda sec, seed=1: np.random.default_rng(seed).standard_normal((int(sec * SR), 2)).astype(F)
# ==================== 歌 ====================
def LP(bar, ws, ps, st_, fl={}, end=3, gap=3.2):
    W_, P_ = ws.split(), ps.split(); assert len(W_) == len(P_) == len(st_), (ws, len(W_), len(P_), len(st_)); return [(s.t(bar, a), min((st_[i + 1] - a) if i + 1 < len(st_) else end, gap if i + 1 < len(st_) else 99) * q16 * .97, N_(p), w, fl.get(i, "")) for i, (w, p, a) in enumerate(zip(W_, P_, st_))]
JAR = LP(0, "ち い さ な あ ら し を かっ て い ま す", "A4 A4 A4 E4 C5 C5 C5 A4 F4 A4 A4 D5 B4", [0, 2, 4, 6, 9, 11, 13, 15, 18, 20, 22, 24, 26], {}, 4) + LP(2, "が ら す の な か で ま る く なっ て", "A4 A4 A4 C5 C5 C5 A4 E5 E5 C5 B4 G#4", [0, 2, 4, 6, 9, 11, 13, 16, 18, 20, 22, 25], {}, 5) \
    + LP(4, "う た う と ご ろ ご ろ の ど を な ら す", "A4 A4 A4 E4 E5 E4 E5 E4 A4 A4 D5 C5 B4 A4", [0, 2, 4, 6, 9, 11, 13, 15, 18, 20, 22, 24, 26, 28], {}, 3) + LP(6, "よ る を た べ て お お き く な る", "C5 A4 C5 D5 D5 A4 F5 E5 D5 C5 B4 E5", [0, 2, 4, 8, 10, 12, 16, 18, 19, 21, 24, 26], {11: "/"}, 5)
WILD = LP(8, "だ け ど きょ お わ き み が く る", "E4 E4 E4 B4 B4 E4 F5 F5 F5 E5 D5", [0, 2, 4, 7, 9, 11, 14, 16, 20, 22, 24], {6: "!"}, 5) + LP(10, "だ め だ め だ め が ら す が わ れ る", "E5 E4 F5 F4 G5 G4 E5 F5 F5 G5 G#5 B5 G#5", [0, 2, 5, 7, 10, 12, 16, 18, 20, 21, 23, 25, 28], {12: "\\"}, 2.6)
S1 = LP(12, "さ らっ て", "E4 A4 C5", [0, 3, 6], {0: "!"}, 8) + LP(13, "さ らっ て", "G4 C5 Eb5", [0, 3, 6], {0: "!"}, 8) + LP(14, "き み ご と", "Bb4 Bb4 Eb5 F#5", [0, 3, 6, 9], {3: "!"}, 5) + LP(15, "さ らっ て", "C#5 F#5 A5", [0, 3, 6], {0: "!", 2: "!"}, 8) \
   + LP(16, "や ね も", "A5 G5 F5", [0, 3, 6], {0: "!"}, 5) + LP(17, "ひ み つ も ぜ ん", "E5 F5 G5 D5 G5 G5", [0, 2, 4, 7, 12, 14], {}, 1.9) + LP(18, "ぶ と ば し て", "A5 E5 A5 G5 E5", [0, 5, 7, 10, 13], {2: "!", 4: "~"}, 12)
S2 = LP(20, "う たっ て", "E4 A4 C5", [0, 3, 6], {0: "!"}, 8) + LP(21, "う たっ て", "G4 C5 Eb5", [0, 3, 6], {0: "!"}, 8) + LP(22, "こ こ ろ の", "Bb4 Eb5 F#5 F5", [0, 2, 4, 7], {}, 6) + LP(23, "ま ん な か で", "C#5 F#5 A5 G#5 F#5", [0, 2, 4, 7, 10], {2: "!"}, 5) \
   + LP(24, "い ち ば ん お お き な", "A5 A5 G5 F5 E5 F5 G5 G5", [0, 2, 4, 6, 9, 11, 13, 15], {}, 1) + LP(25, "こ え で", "G5 A5 B5", [0, 4, 8], {2: "!"}, 7) + LP(26, "なっ て", "A5 E5", [0, 6], {1: "/"}, 17)
EYE = LP(28, "ね え", "E5 C5", [4, 7], {1: "\\"}, 5) + LP(29, "し ず か で しょ お", "E4 E4 G4 A4 B4 A4", [0, 2, 4, 7, 9, 11], {}, 4) + LP(30, "あ ら し の め の な か", "A4 C5 B4 A4 E5 D5 C5 B4", [0, 2, 4, 6, 9, 12, 15, 18], {4: "/"}, 9)
BACK = LP(32, "さ らっ て", "A5 F#5 C#5", [0, 3, 6], {0: "!"}, 8) + LP(33, "さ らっ て", "F#5 Eb5 Bb4", [0, 3, 6], {0: "!"}, 8) + LP(34, "き み ご と", "Eb5 Eb5 C5 G4", [0, 3, 6, 9], {}, 5) + LP(35, "さ らっ て", "C5 E5 A5", [0, 3, 6], {0: "!", 2: "!"}, 8) \
     + LP(36, "が ら す に わ も お", "C5 E5 E5 E5 F5 G5 G5", [0, 2, 4, 6, 8, 11, 13], {}, 2.6) + LP(37, "も ど ら な い", "G5 G5 A5 B5 A5", [0, 2, 4, 7, 16], {3: "!", 4: "v"}, 26, 8.5)
CHB = {12: "Am", 13: "Cm", 14: "Ebm", 15: "F#m", 16: "F", 17: "G", 18: "Am", 19: "E", 20: "Am", 21: "Cm", 22: "Ebm", 23: "F#m", 24: "F", 25: "G", 26: "Am", 27: "E", 32: "F#m", 33: "Ebm", 34: "Cm", 35: "Am", 36: "F", 37: "G", 38: "A", 39: "A"}
TRI = {"Am": ("A4", "C5", "E5"), "Cm": ("G4", "C5", "Eb5"), "Ebm": ("Bb4", "Eb5", "F#5"), "F#m": ("A4", "C#5", "F#5"), "F": ("A4", "C5", "F5"), "G": ("G4", "B4", "D5"), "E": ("G#4", "B4", "E5"), "A": ("A4", "C#5", "E5")}
def under(N):      # 和音の音で、下に重ねる
    o = []
    for a, d, p, w, f in N:
        b = int((a - s.head) / (4 * s.b) + 1e-3); P_ = {round(N_(x)) % 12 for x in TRI[CHB[b]]}; q = min((x for x in range(3, 10) if round(p - x) % 12 in P_), key=lambda x: abs(x - 4.4)); o.append((a, d, p - q, w, ""))
    return o
def voices(show=False):
    V = {}; g = lambda N, seed=1, kind=os.environ.get("VK", "clear"), **o: st(T.sing(N, TOT, kind, seed=seed, **o)); BIG = S1 + S2 + BACK
    V["lead"] = g(JAR + WILD + EYE, 2) + g(BIG, 2, sCons=2.3, hCons=2.4); V["dl"] = g(BIG, 3, glide=.06, sCons=1.8); V["dr"] = g(BIG, 4, glide=.035); V["hs"] = g(under(BIG), 6); V["wh"] = g(JAR + WILD, 5, "soft", mode="whisper")
    low = [(s.t(b, a), d * q16, N_(p) - 24, w, "") for b, w, ns in ((15, "お", "F#4"), (19, "お", "E4"), (23, "お", "F#4"), (27, "お", "E4"), (39, "お", "A4")) for a, d, p in ((0, 15, ns),)]; V["storm"] = g(low, 7, mode="beast", formant=.72)
    if show: b = lambda a, z: words(V["lead"], max(0, s.t(a) - .3), s.t(z)); print("声だけ:", b(0, 4), "|", b(4, 8), "|", b(8, 12), "|", b(12, 16), "|", b(16, 20), "|", b(20, 24), "|", b(24, 28), "|", b(28, 32), "|", b(32, 36), "|", b(36, 40))
    return V

# ==================== 音 ====================
K = {}
def sound(f): K[f.__name__] = f(); return f
def glass(f0, sec=.3, thunk=0.0, seed=1):      # びんを、つめの先でたたく
    u = t_(sec); r = np.random.default_rng(seed); o = sum(a * np.sin(2 * np.pi * f0 * k * u + r.uniform(0, 6)) * np.exp(-u / d) for a, k, d in ((.6, 1, .05), (.4, 2.39, .035), (.25, 4.32, .02), (.12, 6.7, .012))); return fade(mixn(st(o.astype(F)), st((osc(185 + 60 * np.exp(-u / .01)) * np.exp(-u / .03)).astype(F)) * thunk, eq(cut(smp("Claves1_Hit_v3"), .01, 7), hp(3000)) * .2), .2, 60)
@sound
def cork():      # 栓がぬける
    u = t_(.12); f = 340 + 900 * (u / .035).clip(0, 1); a = osc(f) * np.exp(-((u - .018) / .013) ** 2); return fade(mixn(st(a.astype(F)), eq(nz(.05, 2), bp(700, 5000)) * np.exp(-t_(.05) / .008)[:, None].astype(F) * .5), .3, 30)
def purr(n=2, f0=26, lo=150, hi=900, sec=.5, seed=1):      # ゴロゴロ（雷も、ねこも、同じ音）
    u = t_(sec); x = eq(nz(sec, seed), bp(lo, hi)); a = (np.maximum(0, np.sin(2 * np.pi * f0 * u)) ** 1.5) * np.interp(u % (sec / n), [0, .03, sec / n * .7, sec / n], [0, 1, .5, 0]); return fade(x * a[:, None].astype(F), 5, 40)
@sound
def kick():
    u = t_(.24); f = 55 + 150 * np.exp(-u / .008) + 32 * np.exp(-u / .034); b = osc(f) * np.exp(-np.maximum(0, u - .032) / .062); a = eq(cut(smp("BDrumNew_hit_v7_rr2"), .1, 70), lp(1800)); c = eq(cut(smp("bd_tek"), .025, 16), hp(1500)); return fade(clip(mixn(st(b.astype(F)) * .95, a * .3, c * .22), 7, .55), .2, 26)
@sound
def bolt():      # いなずま（スネア）
    u = t_(.24); b = osc(192 + 90 * np.exp(-u / .008)) * np.exp(-u / .045); a = eq(cut(smp("sn_dolf"), .18, 110), hp(230), pk(4800, 2, .8)); n = eq(nz(.24, 6), bp(1600, 12000)) * (np.exp(-u / .045))[:, None].astype(F); return fade(tin(clip(punch(mixn(st(b.astype(F)) * .6, a * .7, n * .13), 5, -1), 5, .6), .1, 1.4, .08)[:int(.26 * SR)], .2, 80)
def thunder(sec=2.4, seed=1):
    u = t_(sec); r = np.random.default_rng(seed); g = np.interp(u, np.linspace(0, sec, 40), np.r_[1, r.uniform(.25, 1, 39)]) * np.exp(-u / .8); lo = eq(nz(sec, seed + 5), lp(190, 3), hp(32)) * 3.2 * g[:, None].astype(F); cr = eq(nz(sec, seed), bp(700, 9000)) * (np.exp(-u / .09) * (.5 + .5 * (np.interp(u, np.linspace(0, sec, 700), r.random(700)) > .45)))[:, None].astype(F); return fade(clip(lo * .8 + cr * .8, 3, .8), .5, 500)
RN = [fade(eq(cut(smp(n), .055, 36), hp(6000, 3)), .3, 14) for n in ("hat_zild", "hat_cats", "hat_hier", "hat_len")]; K["rain"] = RN[0]
def gale(n, d, n1=None):      # 風のうなり（低音）: 音の高さのある風＋まっすぐな低い音
    u = t_(d); a, b = N_(n), N_(n1 if n1 is not None else n); m = a + (b - a) * np.clip((u - d + .05) / .045, 0, 1); f = hz(m); ph = np.cumsum(f) / SR; x = np.sin(2 * np.pi * ph) + .3 * np.sin(4 * np.pi * ph + .5); w = eq(nz(d, 31), lp(6000)); o = 0
    for k, g_ in ((3, 1), (4, .8), (6, .5)): o = o + sweep(w, f * k, "bp", 14) * g_
    y = clip(st(x.astype(F)) * .8, 5, .8, asym=.08); return fade(y * .85 + eq(clip(y, 11, .7), bp(200, 1300)) * .2 + o * .12, 4, 24)
def pno(n, v=.7, sec=.9): return eq(keys("knight", N_(n), v, sec), pk(350, -2, .8), pk(2800, 2, .8), hs(6500, 3))
def spark(n, sec=.2): u = t_(sec); f = hz(N_(n)); o = sum(a * np.sin(2 * np.pi * f * k * u) * np.exp(-u / d) for a, k, d in ((.6, 1, .07), (.3, 2, .04), (.2, 3.01, .025), (.1, 5.02, .012))); return fade(mixn(st(o.astype(F)), eq(nz(.012, 3), hp(3500)) * .12), .4, 50)
def wall(ns, d):      # 嵐のかべ（低い和音を、左右で別々に歪ませる）
    u = t_(d); o = np.zeros((len(u), 2)); r = np.random.default_rng(4)
    for c in (0, 1):
        x = 0
        for n in ns: f = hz(N_(n) + r.uniform(-.06, .06)); x = x + 2 * ((f * u + r.random()) % 1) - 1
        o[:, c] = x / len(ns)
    y = clip(eq(o.astype(F), hp(120)), 16, .5); return fade(eq(y, lp(4300, 3), pk(1500, 3, .8), pk(500, -3, .8), hp(130)) * .5, 3, 24)
if __name__ == "__main__" and "kit" in sys.argv: look({**K, "glassL": glass(620, thunk=1), "glassH": glass(1900), "purr": purr(), "thunder": thunder(), "gale": gale("A1", .5), "pno": pno("A3"), "spark": spark("A5"), "wall": wall(("A2", "E3"), .4)})
def spin(x, turns, g=.9):      # 音を、頭のまわりで回す（turns＝何回まわったか、の線）
    a = 2 * np.pi * turns; m = mono(x); p = np.sin(a) * g; b = (1 - np.cos(a)) / 2; lo = eq(m, lp(1800)); y = m * (1 - b * .8) + lo * b * .8; return np.stack([y * np.cos((p + 1) * np.pi / 4), y * np.sin((p + 1) * np.pi / 4)], 1).astype(F) * 1.3
# ==================== 伴奏 ====================
KT = []
def band(V):
    KT.clear(); t = s.t; P = lambda *a, **k: s.put(*a, **k)
    A = st(T.sing([(.05, 3.6, "A4", "あ", "0")], 3.9, "soft", seed=39))[int(.4 * SR):int(3.4 * SR)]
    def choir(ch, sec, a=20, z=160):
        o = 0
        for i, n in enumerate(ch): y = semi(A, N_(n) - 69); L_ = int(sec * SR); y = np.tile(np.vstack([y, y[::-1]]), (L_ // (2 * len(y)) + 1, 1))[:L_]; o = o + pan(y, (-.9, .8, -.35, .45)[i % 4])
        return fade(o, a, z) * .5
    BR = s.b * 4
    # ---- 0〜7小節: びんの中の、小さな楽団
    gl = [glass(659.3, .3, 1.0, 1), glass(1760, .25, 0, 2), glass(2637, .2, 0, 3), glass(3520, .15, 0, 4)]      # びんをたたく音を、曲の調（ホ と イ の音）に合わせる
    prog = ("Am", "Am", "Am", "E", "Am", "F", "F", "E"); rt = {"Am": "A2", "E": "E2", "F": "F2"}
    for b in range(8):
        for q in ((0, 6, 10) if b % 2 == 0 else (0, 8, 11)): P("b_kick", gl[0], t(b, q), 0 if q == 0 else -3)
        for q, k, v in ((4, 1, 0), (12, 1, 0), (7, 2, -7), (15, 3, -8)): P("b_snare", gl[k], t(b, q), v, .2)
        [P("b_rain", RN[i % 4], t(b, i), (-3, -10, -6, -9)[i % 4] + R.normal(0, 1), R.uniform(-.7, .7)) for i in range(16)]
        c = prog[b]; [P("b_bass", bassn_(N_(rt[c]) + k, d * q16), t(b, q), v) for q, d, k, v in ((0, 2.6, 0, 0), (3, 1.6, 12, -3), (6, 1.8, 7, -2), (10, 2.4, 0, -1), (13, 2, 12, -4))]
        [P("b_piano", pno(N_(n) + 12, .5, .3), t(b, q) + j * .004, v, (-.4, 0, .4)[j]) for q, v in ((3, 0), (6, -3), (11, -1), (14, -4)) for j, n in enumerate(TRI[c])]
        [P("b_spark", spark(N_(TRI[c][i]) + 12), t(b, q), v, (-1) ** q * .7) for q, i, v in ((1, 0, -4), (5, 2, -3), (8, 1, -6), (9, 2, -4), (13, 0, -4))]
    [P("purr", purr(2, 26, 160, 1000, .52, k), t(b, q), v, p) for k, (b, q, v, p) in enumerate(((3, 10, -2, -.3), (4, 9, 2, .3), (5, 0, 0, -.3), (7, 10, -1, .3)))]; P("cork", K["cork"], t(0, 0), -8, 0)
    # ---- 8〜11小節: 風が、強くなる。ふたが、がたがた鳴る
    for b in range(8, 12):
        k = b - 8
        for q in ((0, 6, 10) if b < 10 else (0, 4, 8, 12)): P("b_kick", gl[0], t(b, q), k); (P("kick", K["kick"], t(b, q), -9 + 3 * k), KT.append(t(b, q))) if b >= 9 else None
        for q in (4, 12): P("b_snare", gl[1], t(b, q), k, .2); P("bolt", K["bolt"], t(b, q), -10 + 3 * k)
        [P("b_rain", RN[i % 4], t(b, i), (-3, -10, -6, -9)[i % 4] + k * 1.5, R.uniform(-.7, .7)) for i in range(16)]; [P("rain", RN[i % 4], t(b, i), (-6, -12, -8, -11)[i % 4] + k * 2 - 3, R.uniform(-1, 1)) for i in range(16)]
        c = ("Am", "F", "F", "E")[k]; [P("b_bass", bassn_(N_(rt[c]) + o, d * q16), t(b, q), v) for q, d, o, v in ((0, 2.6, 0, 0), (3, 1.6, 12, -3), (6, 1.8, 7, -2), (10, 2.4, 0, -1), (13, 2, 12, -4))]; [P("b_piano", pno(N_(n) + 12, .6, .3), t(b, q) + j * .004, v + k, (-.4, 0, .4)[j]) for q, v in ((3, 0), (6, -3), (11, -1), (14, -4)) for j, n in enumerate(TRI[c])]
        [P("lid", glass(1500 + 90 * i % 400, .08, .3, i + 10), t(b, q), -6 + 2.5 * k + R.normal(0, 1), R.uniform(-.3, .3)) for i, q in enumerate(((7, 7.6, 15, 15.5), (3, 3.5, 7, 7.5, 11, 14, 14.5), (2, 3, 6, 6.5, 7, 10, 11, 14, 14.5, 15), tuple(np.arange(0, 12, .75)))[k])]
    P("gust", choir(("F4", "A4", "C5"), 2 * BR), t(8), -8); P("gust", choir(("E4", "G#4", "B4", "D5"), 1.8 * BR), t(10), -3); P("purr", purr(8, 26, 110, 700, 2.4, 9), t(10), 3, 0); P("cork", K["cork"], t(11, 14.8), 6, 0)
    # ---- 12〜27小節・32〜39小節: 本当の大きさの、嵐
    LOW = {"Am": "A1", "Cm": "C2", "Ebm": "Eb2", "F#m": "F#1", "F": "F1", "G": "G1", "E": "E1", "A": "A1"}
    def storm(b, back=False):
        c = CHB[b]; r = LOW[c]; nx = LOW[CHB[b + 1]] if b + 1 in CHB else r; end = b in (19, 27); n16 = 16 if b != 27 else 8; odd = b % 2; tr = TRI[c]
        kk = ((0, 0), (6, -2), (10, -1)) if not odd else ((0, 0), (2, -4), (10, -1), (14, -3)); on = lambda L_: [e for e in L_ if e[0] < n16]
        for q, v in on(kk): P("kick", K["kick"], t(b, q), v); KT.append(t(b, q))
        [P("bolt", K["bolt"], t(b, q), v) for q, v in on(((4, 0), (12, 0), (7, -13), (15, -10)))]
        if end: [P("bolt", K["bolt"], t(b, q), v) for q, v in on(((8, -5), (11, -4), (14, -1)))]
        [P("rain", RN[i % 4], t(b, i), (0, -7, -3, -6)[i % 4] + R.normal(0, .8), R.uniform(-1, 1)) for i in range(n16)]
        [P("gale", gale(r, d * q16, nx if q == 11 else None), t(b, q), 0) for q, d in on(((1, 4.8), (7, 2.8), (11, 4.6) if not odd else (11, 2.8)))]
        [P("wall", wall((N_(r) + 12, N_(r) + 19, N_(r) + 24), d * q16), t(b, q), v) for q, d, v in on(((0, 2.8, 0 if b not in (12, 13, 15, 32, 33, 35) else -6), (3, 2.8, -1), (6, 1.8, -2), (8, 2.8, 0), (11, 2.8, -1), (14, 1.8, -2)))]
        for q, v in on(((0, 0 if b not in (12, 13, 15, 32, 33, 35) else -5), (3, -1), (6, 0), (8, -2), (11, -1), (14, -1))): [P("piano", pno(N_(n) + (12 if j == 0 else 0), .8, .7), t(b, q) + j * .003, v - 1.5 * j, .15 + .15 * j) for j, n in enumerate(tr)]; P("piano", pno(N_(r) + 24, .8, .6), t(b, q), v - 1, -.4); P("piano", pno(N_(r) + 12, .8, .6), t(b, q), v - 2, -.5)
        P("gust", choir(tr, n16 * q16), t(b), 0); P("gust", choir([N_(x) + 12 for x in tr[:2]], n16 * q16), t(b), -5)
        five = [tr[0], tr[2], N_(tr[1]) + 12, tr[2], N_(tr[0]) + 12]; five = five[::-1] if back else five; [P("spiral", spark(N_(five[(i + b * 16) % 5]) + 12, .22), t(b, i), -3 * (i % 4 != 0)) for i in range(n16)]
    for b in list(range(12, 28)) + list(range(32, 38)): storm(b, b >= 32)
    TH = [thunder(2.6, k) for k in (1, 2, 3)]
    for b, k, v, p in ((12, 0, 2, 0), (16, 1, -2, -.4), (20, 2, 0, .4), (24, 1, -1, -.3), (32, 0, 3, 0), (36, 2, 0, .3)): P("thunder", TH[k], t(b), v, p); P("shard", sum(pad(np.concatenate([np.zeros((int(j * .03 * SR), 2), F), pan(spark(n, .5), (-1) ** j * .8)]), int(.9 * SR)) for j, n in enumerate(("E7", "A6", "C7", "E6", "B6", "D7", "A7"))), t(b), v, 0)
    # 飛ばされていく物（屋根・夜・秘密）
    fly = [cut(semi(smp(n), k), .5, 350) for n, k in (("Cowbell2_Normal_v2_rr1", 2), ("wood_click_ff", -7), ("BrakeDrum1_YarnM_v2_rr1", 5), ("Tamb1_Hit_v2", 0), ("Anvil_Hit2_v2", 3))]
    for i, (b, q) in enumerate(((16, 5), (16, 13), (17, 8), (18, 13), (21, 13), (22, 13), (24, 8), (25, 13), (34, 13), (36, 5))): x = eq(fly[i % 5], hp(500)); n = 5; [P("fly", semi(x, 2 - k * 1.1), t(b, q) + k * .055, -abs(k - 1.5) * 3 - 2, (-1) ** i * (.95 - .45 * k)) for k in range(n)]
    # ---- 28〜31小節: 目。しんと、晴れている。まわりの遠くで、風だけが回る
    P("eyepad", choir(("A4", "C5", "E5", "B5"), 3.9 * BR, 700, 900), t(28), 0); [P("eyepno", pno(n, .3, 2.6), t(b, q) + j * .02, v, (-.3, .1, .3, .4)[j]) for b, q, ns, v in ((28, 0, "F3 C4 A4 E5", 0), (29, 0, "D4 A4", -3), (30, 0, "F3 C4 G4 B4", -1), (31, 0, "E3 B3 G#4", -1)) for j, n in enumerate(ns.split())]; [P("eyetw", spark(n, .5), t(b, q), v, p) for b, q, n, v, p in ((28, 9, "E7", -3, .6), (29, 15, "B6", -4, -.6), (31, 4, "D7", -5, .5))]
    P("purr", purr(3, 26, 110, 700, .9, 12), t(31, 7), -2, 0)
    # ---- 38〜42小節: 青空（イ長調）。小さくなった嵐が、そばで、のどを鳴らす
    P("thunder", TH[1], t(38), -3, .2); P("kick", K["kick"], t(38), 0); KT.append(t(38)); P("bolt", K["bolt"], t(38), -2); P("gale", gale("A1", 1.9 * BR), t(38, 1), -2); P("sky", choir(("A4", "C#5", "E5", "B5"), 4.2 * BR, 60, 1500), t(38), 0); P("sky", choir(("A3", "E4", "A4", "C#5"), 4.2 * BR, 60, 1500), t(38), 0)
    [P("piano", pno(n, .7, 3.0), t(38) + j * .012, -j * .6, (-.5, -.3, 0, .2, .4)[j]) for j, n in enumerate(("A1", "E3", "C#4", "A4", "E5"))]; [P("eyepno", pno(n, .4, 2.6), t(b, q), v, p) for b, q, n, v, p in ((39, 4, "B5", 0, .3), (39, 12, "E5", -2, -.2), (40, 4, "C#5", 0, .2), (40, 12, "A5", -1, .4), (41, 8, "E5", -2, 0))]; [P("eyetw", spark(n, .5), t(b, q), v, p) for b, q, n, v, p in ((39, 0, "C#7", 0, .6), (39, 8, "E7", -2, -.6), (40, 0, "A6", -1, .6), (40, 8, "B6", -3, -.6), (41, 4, "E7", -4, .4))]; P("purr", purr(2, 26, 160, 1000, .52, 3), t(41, 12), 3, -.3); P("purr", purr(2, 26, 160, 1000, .5, 4), t(42, 6), 1, -.3)
def bassn_(n, d): u = t_(d); f = hz(N_(n) + .8 * np.exp(-u / .012)); x = osc(f) + .4 * osc(2 * f, .3) * np.exp(-u / .08) + .2 * osc(3 * f) * np.exp(-u / .05); return fade(clip(st(x.astype(F)) * .7, 4, .9) * np.exp(-u / .16)[:, None].astype(F), 2, 20)
def bottle(x):      # びんの中: ガラスの響き・せまい・低い音がない
    y = eq(x, hp(330, 3), pk(720, 6, 2.2), pk(1650, 4, 3), pk(2900, 3, 4), lp(6500)); y = tin(y, .55, .94, .13, 9)[:len(x)]; m = mono(y); return np.stack([m, m], 1) * .8 + y * .2
def mixdown(V, out, log=print):
    t = s.t; X = {k: pad(st(v), s.n) for k, v in s.T.items() if np.abs(v).max() > 1e-6}
    def lv(x, L_): l = lufs(x); return x * dB(L_ - l) if l > -69 else x
    kt = sorted(KT); D_ = lambda x, a=.5, h=.02, r=.1: s.duck(x, kt, a, h, r); rv = lambda x, a, sec, **k: x + hall(x, sec, **k)[:s.n] * a
    u = np.arange(s.n) / SR; rate = np.interp(u, [0, t(8), t(12) - .01, t(12), t(28), t(28) + .3, t(32) - .01, t(32), t(40), t(43)], [.15, .25, 1.3, .775, .775, .25, .25, -.775, -.775, -.1]); trn = np.cumsum(rate) / SR
    LV = dict(b_kick=-24, b_snare=-26, b_rain=-37, b_bass=-24, b_piano=-25, b_spark=-29, purr=-29, cork=-24, lid=-30, kick=-17.5, bolt=-20.5, rain=-31, gale=-21, wall=-25.5, piano=-20.5, gust=-28.5, spiral=-28.5, thunder=-24, shard=-32, fly=-31, eyepad=-24.5, eyepno=-19.5, eyetw=-32, sky=-23)
    FX = {"purr": lambda x: rv(x, .1, .8), "cork": lambda x: rv(x, .2, 1.0), "lid": lambda x: rv(x, .1, .6), "bolt": lambda x: rv(x, .1, 1.0, lo=500), "rain": lambda x: rv(x, .1, 1.0), "gale": lambda x: D_(body(x, BODY), .9, .012, .045), "kick": lambda x: eq(x, pk(95, 4.5, .8)), "wall": lambda x: D_(x, .4), "piano": lambda x: D_(rv(ott(x, .3), .1, 1.4, lo=400), .25), "gust": lambda x: D_(rv(eq(x, hp(250)), .3, 2.6, lo=400), .5, .02, .12), "spiral": lambda x: rv(spin(x, trn), .22, 1.8, lo=700), "thunder": lambda x: rv(x, .3, 3.0, lo=60, hi=6000), "shard": lambda x: rv(x, .4, 2.4, lo=1200, hi=13000), "fly": lambda x: rv(x, .2, 1.4), "eyepad": lambda x: far(eq(x, hp(300)), .45, 4.0)[:s.n], "eyepno": lambda x: rv(x, .35, 3.2, lo=300), "eyetw": lambda x: rv(x, .5, 3.4, lo=1500, hi=13000), "sky": lambda x: rv(x, .3, 3.4, lo=250)}
    M = {k: lv(pad(FX.get(k, lambda x: x)(x), s.n), LV.get(k, -26) + DLV.get(k, 0)) for k, x in X.items()}
    jar = sum(M.pop(k) for k in list(M) if k.startswith("b_")); jb = lv(bottle(jar), -15); op = np.interp(u, [0, t(8), t(12) - .02, t(12)], [0, 0, .75, 1])[:, None].astype(F); M["jar"] = (jb * (1 - op) + lv(jar, -16) * op) * s.ramp([(0, 0), (t(12) - .01, 0), (t(12), -60), (s.n / SR, -60)]) + DLV.get("jar", 0) * 0
    wd_ = spin(eq(nz(s.n / SR + .1, 77)[:s.n], bp(250, 2600)) * (.55 + .45 * np.sin(2 * np.pi * .21 * u))[:, None].astype(F), trn, 1.0); M["wind"] = lv(wd_, -34) * s.ramp([(0, -60), (t(7), -40), (t(8), -10), (t(12) - .05, 3), (t(12), 0), (t(28) - .02, 0), (t(28, 4), -3), (t(32) - .02, -2), (t(32), 2), (t(38), 0), (t(39), -18), (t(40), -60), (s.n / SR, -60)])
    M["jar"] = M["jar"] * s.ramp([(0, 0), (t(8) - .1, 0), (t(8), -3.5), (t(12), -3), (s.n / SR, 0)]); M["bolt"] = M["bolt"] * s.ramp([(0, -5), (t(12) - .05, -4), (t(12) - .01, 0), (s.n / SR, 0)])      # ふたが割れる前の言葉を、聞こえるように
    ld = lv(eq(st(vox(V["lead"], 4)), *VEQ), VLV); sd = {k: lv(eq(st(vox(V[k], 4, .4)), hp(230), hs(5000, 1.5)), -18) for k in ("dl", "dr")}; dbl = pan(sd["dl"], -.92) + pan(sd["dr"], .92); hs_ = lv(eq(st(vox(V["hs"], 2, .3)), hp(230)), -18); wh = lv(eq(st(V["wh"]), hp(1300)), -18); bs = V["storm"]; bs = lv(eq(clip(bs / (np.abs(bs).max() + 1e-9), 8, .7), hp(60), lp(2600)), -21)
    near = s.ramp([(0, -4), (t(12) - .01, -2), (t(12), 1), (t(26), 1), (t(28), 6), (t(31), 6), (t(32), 1), (t(38), 5), (s.n / SR, 5)])
    vr = s.ramp([(0, 0), (t(8) - .1, 0), (t(8), 2.0), (t(12) - .1, 2.0), (t(12), .7), (t(36) - .1, .7), (t(36), 1.8), (t(38), 1.8), (t(38, 2), 0), (s.n / SR, 0)]); ld = ld * vr; vo = ld + dbl * dB(-5.5) + hs_ * dB(-6) + wh * dB(-13); vo += hall(ld + hs_ * .4, 2.4, 30, 420, 7500)[:s.n] * .075 * near + tin(ld, 1.0, 2.0, .12)[:s.n] * .03
    e = envf(vo, 5, 140); e = np.clip((20 * np.log10(e + 1e-6) + 34) / 14, 0, 1); keep = ("kick", "gale", "bolt", "thunder", "cork", "purr"); mus = sum(M[k] for k in M if k not in keep); mid = eq(mus, bp(750, 5200, 1)); mus = mus - mid * (1 - dB(-6 * e))[:, None].astype(F); wd = pan(pad(warp(eq(mus, hp(500)), 5, .31, .6, 11), s.n), 0, 1.5) * np.array([1, -1], F); mus = mus + wd * .2 * (u > t(12))[:, None]
    i, j = int(t(32) * SR), int(t(40) * SR); mus[i:j] = mus[i:j, ::-1]      # 吹き返し: 右と左が、入れかわる
    mx = clip(M["kick"] + M["bolt"], 1.5, .5) + M["gale"] + M["thunder"] + M["cork"] + M["purr"] + bs + mus
    g = s.ramp([(0, 0), (t(11, 12) - .004, 0), (t(11, 12.3), -24), (t(11, 14.6), -24), (t(11, 14.8), 0), (t(27, 8) - .004, 0), (t(27, 8.5), -12), (t(28), -30), (t(28, .2), 0), (t(31, 10), 0), (t(31, 12), -20), (t(32) - .004, -20), (t(32), 0), (s.n / SR, 0)]); mx = mx * g
    [log(f"  歌−伴奏 {a_}-{z_}小節 {lufs(vo[int(t(a_) * SR):int(t(z_) * SR)]) - lufs(mx[int(t(a_) * SR):int(t(z_) * SR)]):.1f}dB") for a_, z_ in ((0, 4), (4, 8), (8, 12), (12, 16), (16, 20), (20, 24), (24, 27), (28, 32), (32, 36), (36, 40))]
    y = mx + vo; y = fade(y[:s.n], 1, 900); y = master(y, -13.5, tone=TONE, log=log, bal=LIKED, wide=-8.0); sf.write(out, y, SR, subtype="PCM_24"); return y, M, vo
BODY = 1.2; VLV = -12.2; VEQ = [pk(2700, -2.0, .7), hs(5500, -1.5)]; DLV = {}; TONE = [ls(95, -.5), pk(260, -1.0, .8), hs(9500, 1.0)]
if __name__ == "__main__" and "voice" in sys.argv: voices(True)
if __name__ == "__main__" and ("mix" in sys.argv or "abl" in sys.argv):
    import time; t0 = time.time(); V = voices(); band(V); print("音の種類", len(s.T) + 5, "作るのに", round(time.time() - t0), "秒")
    if "mix" in sys.argv: y, M, vo = mixdown(V, sys.argv[sys.argv.index("mix") + 1]); print("長さ", round(len(y) / SR, 1), "秒", round(time.time() - t0), "秒")
    if "abl" in sys.argv:
        y, M, vo = mixdown(V, W + "/x.flac", log=lambda *k: None)
        for r_ in sys.argv[sys.argv.index("abl") + 1:]: a, z = [int(v) for v in r_.split("-")]; ablate(M, vo, int(s.t(a) * SR), int(s.t(z) * SR), TONE, r_)
