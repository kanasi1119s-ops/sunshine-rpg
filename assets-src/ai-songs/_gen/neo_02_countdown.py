#!/usr/bin/env python3
# neo-02「カウントダウン」（仮・一から作り直し）— 重音テト。146・ホ長調→ロ長調・全体の高さを 432Hz に下げてある（夢の中なので、少しだけ低い）
# 2026-12-29 2:51「全部一から作り直しましょう。多分、既存の物に引っ張られすぎてる。」 2:54「深みが欲しいから、音源20種類ぐらい使うようにして。」
# 物語: 目をとじたら、きみがいる。窓がひとりでに開いて、屋根より高く、落ちていく。昼には言えない「二文字」を、夢の中で言うつもりだった。目がさめるまで、あと十。
#   ゼロで「す」まで言って、夢がわれる。夢のつづきで、待ってて。あしたの夜も、飛んでくから
# 作り方: 「数」から作る。10 から 0 まで、数が1つへるたびに、低い音が半音ずつ落ちる（ミ・レ♯・レ・ド♯・ド・シ・ラ♯・ラ・ソ♯・ソ・ファ♯＝ちょうど11個）。歌は、ずっと同じシの音のまま。
#   同じ音なのに、下の世界だけが落ちていくので、数えるたびに色がかわる。ゼロのファ♯は、次の調（ロ長調）の入り口になっている
#   Aメロは、ホとトの2つの長調の和音が、入れかわるだけ（夢の色が、かわる）
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools/neo"))
from voice import *
import neo
BPM = 146; W = "/tmp/neo2"; os.makedirs(W, exist_ok=True); s = Song(BPM, 28, tail=3.0); q16 = s.b / 4; T = Teto(); R = np.random.default_rng(2); TU = 12 * np.log2(432 / 440); TOT = s.n / SR
TR = int(os.environ.get("TR", "-2")); KD = os.environ.get("KD", "cute"); N_ = lambda n: (n2m(n) if isinstance(n, str) else n) + TU + TR
t_ = lambda sec: np.arange(int(sec * SR)) / SR
def osc(f, w="sin", ph=0.0): p = 2 * np.pi * np.cumsum(np.broadcast_to(f, np.shape(f))) / SR + ph; return np.sin(p) if w == "sin" else signal.sawtooth(p)
K = {}
def sound(f): K[f.__name__] = f(); return f
@sound
def kick():      # 1 短くはねる太鼓: カホンの低い打音＋計算の胴
    t = t_(.21); f = 52 + 210 * np.exp(-t / .007) + 60 * np.exp(-t / .03); b = osc(f) * np.exp(-np.maximum(0, t - .045) / .055); h = eq(cut(smp("Cajon_hit1_fff_rr1"), .05, 30), hp(500)); return fade(clip(mixn(st(b.astype(F)) * .95, h * .5), 7, .45), .2, 25)
@sound
def pillow():    # 2 まくらをたたく音: やわらかい「ぼふっ」（スネアのかわり）
    a = eq(cut(semi(smp("Cajon_hit2_f_rr1"), -4), .16, 90), lp(2600)); n = eq(st(R.standard_normal(int(.14 * SR)).astype(F)), bp(700, 7500)) * np.exp(-t_(.14) / .034)[:, None].astype(F); d = cut(smp("HDrumS_HitMuted_v3_rr1"), .12, 70); return fade(clip(punch(mixn(a * .8, n * .34, d * .6), 5, -2), 6, .6), .2, 30)
@sound
def snap():      # 3 ぴしっと鳴るスネア（サビ用）: 録音の頭＋細い雑音＋鉄の部屋
    t = t_(.1); b = osc(205 + 150 * np.exp(-t / .006)) * np.exp(-t / .03); a = cut(semi(smp("sn_zome"), 2), .12, 70); c = cut(smp("perc_snap"), .06, 30); return fade(cut(tin(clip(mixn(st(b.astype(F)) * .7, a * .7, c * .45), 6, .5), .25, 1.4, .1), .17, 60), .2, 20)
def wing(up=0): x = eq(semi(smp(("Cabasa1_Rub_v2_rr1", "Cabasa1_Rub_v2_rr2")[up]), -14 + 3 * up), bp(180, 4200)); n = len(x); e = np.interp(np.arange(int(.2 * SR)) / SR, [0, .05, .09, .2], [0, .5, 1, 0]).astype(F); x = pad(x, len(e))[:len(e)] * e[:, None]; return fade(mixn(norm(x), eq(cut(smp("HDrumL_Hand_rr1"), .12, 80), lp(500)) * .4), 5, 40)      # 4 はばたき
K["wing"] = wing()
HT = [fade(eq(cut(smp(n), .045, 30), hp(6500, 3)), .2, 10) for n in ("Mid_ShakerHighFaster_Down_rr1", "Mid_ShakerHighFaster_Up_rr1", "Mid_ShakerHighFaster_Down_rr2", "Mid_ShakerHighFaster_Up_rr2")]; K["shaker"] = HT[0]      # 5 小さなシェイカー
@sound
def tri(): return fade(eq(cut(semi(smp("Triangle3_HitFM_v2_rr1"), 2), .5, 380), hp(5000, 3)), .3, 60)      # 6 トライアングル
@sound
def bed():       # 7 ベッドのきしみ: テトの「きゅ」を、早く曲げる
    v = T.sing([(.1, .1, "C5", "きゅ", "/"), (.24, .1, "E5", "きゅ", "\\")], .6, "cute", mode="robot", formant=1.25); v = st(norm(v)); i = int(.07 * SR); return fade(clip(eq(v[i:i + int(.3 * SR)], hp(700)), 5, .6), 2, 30)
def low(n0, n1, sec, gl=.12, dr=8):      # 8 長い低音（すべる）
    t = t_(sec); a, b = N_(n0), N_(n1); m = a + (b - a) * np.clip((t - sec * .5) / gl, 0, 1); f = hz(m) * (1 + 1.6 * np.exp(-t / .012)); x = osc(f) * np.exp(-np.maximum(0, t - sec * .7) / (sec * .5)); y = clip(st(x.astype(F)), dr, .8, asym=.1); return fade(y * .8 + eq(clip(y, 14, .5, asym=.12), bp(170, 1300)) * .2, 2, 25)
def toy(n, v=1.0, sec=1.6):      # 9 子守うたの鐘: 管の鉄琴を、テープでゆらす
    x = rec("Tubular Glockenspiel", N_(n), 200, 4000); return fade(eq(cut(x, sec, 700), lp(7000), pk(900, 2, .8)), .5, 200) * v
def star(n, sec=.42):      # 10 星: 指シンバルの頭＋倍音のずれた高い音
    t = t_(sec); f = hz(N_(n)); g = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / d) for a, r, d in ((.6, 1, .12), (.3, 2.76, .06), (.16, 5.4, .03), (.1, 8.9, .015))); return mixn(st(g.astype(F)) * .8, eq(cut(smp("Fing_Cymb"), .05, 35), hp(6000)) * .1)
def whale(n0, n1, sec):      # 11 クジラ: 車のブレーキの鉄を弓でこすった音を、ゆっくり曲げる
    x = rec("BrakeDrum1_Bowed", N_(n0), 80, 1500); x = np.tile(x, (int(sec * SR * 2.2 / len(x)) + 1, 1)); r = 2 ** ((n2m(n1) - n2m(n0)) / 12); y = glide(x[:int(sec * SR * max(1, r) * 1.02)], 1.0, r, .7)[:int(sec * SR)]; return fade(eq(y, lp(1800), hp(90)), 120, 400)
def bowl(n, sec): return fade(rec("Vibraphone/Bowed", N_(n))[:int(sec * SR)], 80, 350)      # 12 弓の鉄琴
def _saw(f, n, ph):      # 折り返しの雑音が出ない、のこぎり波（2倍の細かさ）
    dt = f / SR / 2; p = (f * np.arange(n * 2) / SR / 2 + ph) % 1; y = 2 * p - 1; k = p < dt; y[k] -= -(p[k] / dt - 1) ** 2; k = p > 1 - dt; y[k] -= ((p[k] - 1) / dt + 1) ** 2; return y
@functools.lru_cache(None)
def _va(n, kd, form, sd): x = T.sing([(.05, 1.3, N_(n), "あ", "0")], 1.6, kd, seed=sd, formant=form, glide=.02); i = int(.05 * SR); return norm(x[i:i + int(1.25 * SR)])      # 「あ」の1音
def vch(ch, sec, a=4, z=50):      # 13 声の和音: テトの「あ」を1音ずつ歌わせて、和音にして、短く切る
    n = int(sec * SR); o = np.zeros((n, 2), F)
    for i, c in enumerate(ch):
        for k, (kd, fo) in enumerate((("clear", 1.0), ("soft", 1.14))): x = _va(c, kd, fo, 60 + i * 2 + k); x = np.tile(x, n // len(x) + 1)[:n] if n > len(x) else x[:n]; o += pan(x, ((-.8, -.3, .3, .8)[i % 4]) * (1 - 1.6 * k), 1) * .3
    return fade(eq(o, hp(150), pk(1000, -2, 1), hs(6000, -2)), a, z)
def soft(ch, sec, a=4, z=50, seed=1, cut0=1500, cut1=5200):      # 14 やわらかいのこぎり: 左右で、ずらし方をかえる。はじくたびに、少し明るくなって、閉じる
    n = int(sec * SR); o = np.zeros((n * 2, 2)); r = np.random.default_rng(seed)
    for c in ch: f = hz(N_(c)); [o.__setitem__((slice(None), q), o[:, q] + _saw(f * 2 ** (d / 1200), n, r.uniform()) * g) for q, D_ in enumerate((((-7, .8), (3, .8), (0, .5)), ((7, .8), (-3, .8), (0, .5)))) for d, g in D_]
    x = signal.resample_poly(o, 1, 2, axis=0)[:n].astype(F) / (len(ch) * 1.6); u = np.arange(n) / SR; x = sweep(x, cut0 + (cut1 - cut0) * np.exp(-u / .14), "lp", .8); return fade(eq(x, hp(140)), a, z)
def tine(ch, sec, a=.5, z=60):      # 15 はじく鍵盤（倍音が、頭だけ光る）
    n = int(sec * SR); u = np.arange(n) / SR; o = np.zeros((n, 2), F)
    for i, c in enumerate(ch): f = hz(N_(c)); y = np.sin(2 * np.pi * f * u + 1.3 * np.exp(-u / .25) * np.sin(2 * np.pi * f * u) + .5 * np.exp(-u / .03) * np.sin(2 * np.pi * f * 9 * u)) * np.exp(-u / .9); o += pan(st(y.astype(F)), (-.5, .2, -.2, .5)[i % 4]) * .3
    return fade(o, a, z)
def vsaw(ch, sec, a=4, z=50, seed=1, bright=1.0):      # サビの和音: いまの組み合わせ
    m = os.environ.get("CS", "S+T"); L_ = []
    if "S" in m: L_.append(soft(ch, sec, a, z, seed, 1200 + 700 * bright, 3600 + 2200 * bright) * .8)
    if "V" in m: L_.append(vch(ch, sec, a, z) * .9)
    if "T" in m: L_.append(tine(ch, sec) * .9)
    return mixn(*L_)
if __name__ == "__main__" and "kit" in sys.argv: look({**K, "low": low("E2", "D#2", .8), "toy": toy("B5"), "star": star("F#6"), "whale": whale("B2", "F#3", 2.0), "bowl": bowl("B4", 1.5), "vsaw": vsaw(("D#4", "F#4", "A#4", "C#5"), .4)})
# ==================== 歌 ====================
def L(bar, items, late=0.0): return [(s.t(bar, a) + late, d * q16 * .97, N_(p), w, (f[0] if f else "")) for a, d, p, w, *f in items]
SLEEP = L(0, [(2, 2, "E4", "お"), (4, 2, "G#4", "や"), (6, 2, "B4", "す"), (8, 5, "D#5", "み", "\\")])
VERSE = L(2, [(0, 2, "B4", "め"), (2, 2, "B4", "お"), (4, 1.6, "B4", "と"), (6, 3, "F#5", "じ", "/"), (9, 1.6, "E5", "た"), (10.6, 2.6, "D#5", "ら"), (14, 2, "B4", "き")]) \
      + L(3, [(0, 2, "D#5", "み"), (2, 2, "E5", "が"), (4, 3, "F#5", "い"), (7, 6, "B4", "て", "v")]) \
      + L(4, [(0, 2, "B4", "ま"), (2, 2, "B4", "ど"), (4, 1.6, "B4", "が"), (6, 1, "F#5", "ひ"), (7, 2, "F#5", "と"), (9, 1.6, "E5", "り"), (10.6, 1.4, "D5", "で"), (12, 1.8, "D5", "に"), (14, 2, "B4", "ひ")]) \
      + L(5, [(0, 2, "F#5", "ら", "/"), (2, 7, "A5", "く", "v")]) \
      + L(6, [(0, 2, "B4", "く"), (2, 2, "B4", "つ"), (4, 1.6, "B4", "お"), (6, 3, "F#5", "ぬ", "/"), (9, 1.6, "E5", "い"), (10.6, 2.4, "D#5", "で"), (13, 1, "B4", "て"), (14, 2, "D#5", "お")]) \
      + L(7, [(0, 2, "E5", "つ"), (2, 2, "F#5", "な"), (4, 3, "G#5", "い"), (7, 6, "F#5", "で", "v")]) \
      + L(8, [(0, 2, "B4", "や"), (2, 1, "D5", "ね"), (3, 2, "D5", "よ"), (5, 1.8, "E5", "り"), (7, 2, "F#5", "た", "/"), (9, 2, "A5", "か"), (11, 2.6, "F#5", "く"), (14, 1, "E5", "お"), (15, 1, "D5", "ち")]) \
      + L(9, [(0, 2.6, "C#5", "て"), (3, 2.6, "B4", "い"), (6, 7, "A4", "く", "V")])
PRE = L(10, [(0, 1.9, "E5", "ゆ"), (2, 1.9, "E5", "め"), (4, 1.9, "E5", "な"), (6, 1.9, "C#5", "ら"), (8, 1.9, "E5", "い"), (10, 1.9, "G#5", "え"), (12, 3, "F#5", "る")]) \
    + L(11, [(0, 1.9, "F#5", "す"), (2, 1.5, "F#5", "きっ"), (4, 1.9, "G#5", "て"), (6, 1.9, "A5", "い"), (8, 1.9, "G#5", "え"), (10, 2.6, "F#5", "る")])
# 数は、ずっとシの音。あいだの言葉だけが動く
CNT = L(12, [(0, 1.9, "B4", "じゅ", "0!"), (2, 1.7, "B4", "う", "0"), (4, 1.9, "E5", "く"), (6, 1.9, "E5", "も"), (8, 1.9, "G#5", "の"), (10, 1.9, "F#5", "う"), (12, 3.4, "E5", "え")]) \
    + L(13, [(0, 1.9, "B4", "きゅ", "0!"), (2, 1.7, "B4", "う", "0"), (4, 1.9, "F#5", "ほ"), (6, 1.9, "F#5", "し"), (8, 1.9, "A#5", "の"), (10, 1.9, "F#5", "か"), (12, 3.4, "D#5", "げ")]) \
    + L(14, [(0, 1.9, "B4", "は", "0!"), (2, 1.7, "B4", "ち", "0"), (4, 1.9, "D5", "く"), (6, 1.9, "D5", "じ"), (8, 1.9, "G5", "ら"), (10, 1.9, "F#5", "の"), (12, 1.9, "D5", "う"), (14, 1.8, "D5", "た")]) \
    + L(15, [(0, 1.9, "B4", "な", "0!"), (2, 1.7, "B4", "な", "0"), (4, 1.9, "E5", "き"), (6, 1.9, "E5", "み"), (8, 1.9, "E5", "の"), (10, 5, "A5", "て", "/v")]) \
    + L(16, [(0, 1, "B4", "ろ", "0!"), (1, 1.9, "B4", "く", "0"), (4, 1.6, "E5", "まっ"), (6, 1.8, "G5", "て", "\\"), (8, 1, "B4", "ご", "0!"), (9, 1.9, "B4", "お", "0"), (12, 1.6, "D5", "まっ"), (14, 1.8, "F#5", "て", "\\")]) \
    + L(17, [(0, 1, "B4", "よ", "0!"), (1, 1.9, "B4", "ん", "0"), (4, 1.9, "F#5", "ま"), (6, 1.8, "A#5", "だ", "\\"), (8, 1, "B4", "さ", "0!"), (9, 1.9, "B4", "ん", "0"), (12, 1.9, "E5", "ま"), (14, 1.8, "A5", "だ", "\\")]) \
    + L(18, [(0, 2.6, "B4", "に", "0!"), (4, 1.6, "B4", "い", "0!"), (6, 1.4, "B4", "ち", "0"), (9, 20, "B4", "す", "0?")])
SOAR = L(20, [(0, 1.9, "F#5", "ゆ"), (2, .95, "F#5", "め"), (3, 2.8, "D#5", "の"), (6, 1.9, "D#5", "つ"), (8, 1.9, "F#5", "づ"), (10, .95, "F#5", "き"), (11, 4.6, "B5", "で", "/")]) \
     + L(21, [(0, 2, "A5", "まっ"), (3, 2.8, "F#5", "て"), (6, 6, "A5", "て", "v"), (13, 1, "F#5", "い"), (14, 1.9, "F#5", "ち")]) \
     + L(22, [(0, 1.9, "F#5", "ば"), (2, .95, "F#5", "ん"), (3, 2.8, "B5", "た", "/"), (6, 1.9, "A5", "か"), (8, 1.9, "F#5", "い"), (10, .95, "D5", "く"), (11, 2.8, "D5", "も"), (14, 1.9, "E5", "の")]) \
     + L(23, [(0, 1.9, "E5", "う"), (2, 9, "F#5", "え", "v")]) \
     + L(24, [(0, 1.9, "F#5", "あ"), (2, .95, "F#5", "と"), (3, 2.8, "D#5", "ふ"), (6, 1.9, "D#5", "た"), (8, 1.9, "F#5", "も"), (10, .95, "F#5", "じ"), (11, 4.6, "B5", "が", "/")]) \
     + L(25, [(0, 1.9, "A5", "い"), (2, .95, "F#5", "え"), (3, 2.8, "F#5", "な"), (6, 1.6, "F#5", "かっ"), (8, 7, "A5", "た", "v")]) \
     + L(26, [(0, 1.9, "E5", "あ"), (2, .95, "E5", "し"), (3, 2.8, "E5", "た"), (6, 1.9, "G5", "の"), (8, 2.8, "B5", "よ", "/"), (11, 1.9, "A5", "る"), (13, 2.8, "G5", "も")]) \
     + L(27, [(0, .95, "F#5", "と"), (1, .95, "F#5", "ん"), (2, .95, "F#5", "で"), (3, 2.8, "A#5", "い"), (6, 1.9, "B5", "く"), (8, 1.9, "C#6", "か"), (10, 6, "B5", "ら", "v")])
CH = {2: "E G# B D# F#", 4: "G B D F# A", 6: "E G# B D# F#", 8: "G B D F# A", 10: "A C# E G#", 11: "B E F# A", 20: "B D# F# A# C#", 21: "D F# A C# E", 22: "G B D F# A", 23: "F# B C# E", 24: "B D# F# A# C#", 25: "D F# A C# E", 26: "E G B D F#", 27: "F# B C# E"}      # 小節の和音（広がる所だけ）
def chord(b): return CH[max(k for k in CH if k <= b)].split()
def under(N, bars):      # 和音の音で、3〜9半音下に重ねる
    o = []; pv = None
    for a, d, p, w, f in N:
        b = int((a - s.head) / (4 * s.b) + 1e-3)
        if b not in bars: continue
        P_ = {NN_(c) for c in chord(b)}; q = min((x for x in range(3, 10) if round(p - TU - TR - x) % 12 in P_), key=lambda x: abs(x - 4.5) + (.3 * abs(p - x - pv) if pv else 0)); pv = p - q; o.append((a, d, pv, w, ""))
    return o
NN_ = lambda c: (neo.NN[c[0]] + {"#": 1, "b": -1}.get(c[1:], 0)) % 12
HS = under(SOAR + PRE, set(range(20, 28)) | {11})
NUM = [n for n in CNT if abs(n[2] - N_("B4")) < .01 and "0" in n[4]]
def voices(show=False):
    V = {}; g = lambda N, seed=1, kind=KD, **o: st(T.sing(N, TOT, kind, seed=seed, **o)); A = VERSE + PRE + CNT + SOAR
    V["lead"] = g(A, 2); V["dl"] = g(CNT + SOAR, 3, glide=.06); V["dr"] = g(CNT + SOAR, 4, glide=.035); V["wh"] = g(SLEEP + VERSE, 5, "soft", mode="whisper"); V["hs"] = g(HS, 6)
    # 数を数える、大勢の声（1オクターブ下・上、口の大きさのちがう声）
    V["gang"] = sum(pan(g([(a + .008 * k, d, p + o, w, "0") for a, d, p, w, _ in NUM], 10 + k, ("clear", "cute", "cool")[k % 3], formant=f), q) * dB(v) for k, (o, f, q, v) in enumerate(((-12, .9, -.6, 0), (-12, 1.02, .6, 0), (0, 1.2, -.9, -2), (0, .96, .9, -2), (12, 1.1, -.3, -8), (12, 1.0, .3, -8))))
    if show: b = lambda a, z: words(V["lead"], s.t(a) - .3, s.t(z)); print("声だけ:", b(2, 6), "|", b(6, 10), "|", b(10, 12), "|", b(12, 16), "|", b(16, 20), "|", b(20, 24), "|", b(24, 28.6))
    return V
if __name__ == "__main__" and "voice" in sys.argv: voices(True)

# ==================== 並べる ====================
KT = []
CD = [("E2", "E4 G#4 B4"), ("D#2", "D#4 F#4 B4"), ("D2", "D4 G4 B4"), ("C#2", "C#4 E4 A4 B4"), ("C2", "C4 E4 G4 B4"), ("B1", "D4 F#4 A4 B4"), ("A#1", "D#4 F#4 B4"), ("A1", "C#4 E4 A4 B4"), ("G#1", "B3 E4 G#4 B4"), ("G1", "B3 D4 F#4 B4"), ("F#1", "B3 C#4 E4 B4")]      # 10 → 0。低い音が半音ずつ落ちる。いちばん上は、ずっとシ
def band(V):
    P = s.put; t = s.t
    def ki(b, *A, g=0): [(P("kick", K["kick"], t(b, a), g), KT.append(t(b, a))) for a in A]
    def lo(b, a, n, d, n1=None, g=0): P("low", low(n, n1 or n, d * q16), t(b, a), g)
    def sh(b, pat, g=0): L_ = len(pat); [P("shaker", HT[(i + b) % 4] * dB({"O": 0, "o": -5, "-": -10}[c]), t(b, i * 16 / L_) + R.normal(0, .001), g, .35) for i, c in enumerate(pat) if c != "."]
    def wg(b, *A, g=0): [P("wing", wing(j % 2), t(b, a) - .06, g, (-.5, .5)[j % 2]) for j, a in enumerate(A)]
    def tw(b, seq, g=0): [P("toy", toy(n), t(b, a), g, p) for a, n, p in seq]
    # ---- 0〜1: おやすみ（子守うたの鐘。テープが、すこしずつ止まる） ----
    tw(0, [(0, "B5", -.2), (3, "F#5", .2), (6, "G#5", -.1), (9, "E5", .3), (12, "D#5", -.3), (14, "F#5", .1)]); tw(1, [(0, "G#5", .2), (3, "B5", -.2), (6, "D#6", .3), (9, "F#6", 0)]); P("bowl", bowl("E4", 3.0), t(0), 0, -.4); P("bowl", bowl("B4", 3.0), t(0, 4), -2, .4); P("bed", K["bed"], t(1, 9), -6, .4)
    # ---- 2〜9: 夢の色が、かわる（ホの和音と、トの和音だけ。半分の速さの太鼓。まくらと、はばたき） ----
    for b in range(2, 10):
        g_ = (b // 2) % 2 == 0; r_ = "G1" if g_ else "E2"; up = ("B3 D4 F#4 A4" if g_ else "B3 D#4 F#4 G#4").split(); odd = b % 2
        if b < 9: ki(b, *((0, 7, 10) if not odd else (0, 3, 10, 13))); lo(b, 0, r_, 6.5 if not odd else 2.8); lo(b, 7 if not odd else 3, r_, 2.8 if not odd else 6.5, ("D2" if g_ else "B1") if not odd else None, -1); lo(b, 10, r_, 5.6 if not odd else 2.8, None if not odd else ("A1" if g_ else "G#1")); P("pillow", K["pillow"], t(b, 8), 0); sh(b, "O-o-O-ooO-o-O-oo" if not odd else "O.-o.-O.-o.-O--o--OooooO")
        else: ki(b, 0); lo(b, 0, "G1", 9, "D1"); P("pillow", K["pillow"], t(b, 8), -2)
        wg(b, 4, 12) if b >= 4 else None; [P("bowl", bowl(n, 4 * s.b + .3), t(b) - .05, -3 * j, (-.7, .7, -.3)[j]) for j, n in enumerate(up[1:])]
        if b >= 6: P("vsaw", eq(vsaw(up, 4 * s.b, 60, 120, seed=b), lp(1500 + 500 * (b - 6))), t(b), -7)
        if odd: tw(b, [(8, "F#6", .4), (10, "B5", -.4), (11, "D6" if g_ else "D#6", .2), (14, "F#6", -.2)], -3)
        else: P("tri", K["tri"], t(b, 0), -4, .5)
        [P("star", star(n), t(b, a), -4, p) for a, n, p in ((13, "B6", .6), (14, "F#6", -.6), (15, "A6" if g_ else "G#6", .3))] if b in (3, 5, 7) else None
    P("bed", K["bed"], t(7, 13), -8, -.4)
    # ---- 10〜11: 夢なら 言える（和音が、8分で息をする） ----
    for b, ch, r_ in ((10, "C#4 E4 G#4 A4", "A1"), (11, "B3 E4 F#4 A4", "B1")):
        n = 8 if b == 10 else 6; [P("vsaw", vsaw(ch.split(), q16 * 1.7, 3, 30, seed=i, bright=.4 + .08 * i), t(b, i * 2), -3 + i * .35) for i in range(n)]; lo(b, 0, r_, 7.5); b == 10 and lo(b, 8, r_, 7.5, "B1")
        ki(b, *((0, 8) if b == 10 else (0, 4, 8, 10, 11, 12))); sh(b, "O.o.O.o.O.o.O.o." if b == 10 else "OooOooOoOoOO...."); [P("star", star(x), t(b, i), -7, .7 * np.sin(i * 1.9)) for i, x in enumerate(("E6 A5 C#6 E6 G#6 E6 C#6 A6 " * 2).split() if b == 10 else "F#6 B5 E6 F#6 A6 F#6 E6 B6 F#6 B6 E6 B6 F#6".split())]
    # ---- 12〜18: 十から ゼロまで ----
    def hit(b, a, k, d, big=True):
        r_, ch = CD[k]; P("vsaw", vsaw(ch.split(), d * q16, 2, 40, seed=k), t(b, a), 0); lo(b, a, r_, d * .98, g=1); ki(b, a, g=1)
        if big: P("tri", K["tri"], t(b, a), 0, .3); P("snap", K["snap"], t(b, a), -3)
    for k in range(4):
        b = 12 + k; r_, ch = CD[k]; hit(b, 0, k, 3.4); ki(b, 4, 8, 11, 14); P("snap", K["snap"], t(b, 4), 0); P("snap", K["snap"], t(b, 12), 0); sh(b, "O.oOo.oOO.oOo.oO"); wg(b, 2, 6, 10, 14, g=-3); [P("bed", K["bed"], t(b, a), -5, p) for a, p in ((6, -.6), (14, .6))]
        for a, d in ((4, 1.6), (6, 1.6), (8, 2.7), (11, 2.7), (14, 1.8)): lo(b, a, r_, d); P("vsaw", vsaw(ch.split(), d * q16 * .8, 2, 25, seed=int(a)), t(b, a), -5)
        [P("star", star(x + str(5 + (i % 3 == 0) + (i % 5 == 0))), t(b, i), -5, .7 * np.sin(i * 2.3)) for i, x in enumerate((" ".join(c[:-1] for c in ch.split()) + " ").split() * 6) if i < 16]
    P("whale", norm(whale("B2", "F#3", 2.1)), t(14, 4), 0, -.5); P("whale", norm(whale("F#3", "D3", 1.6)), t(15, 8), -4, .5)
    for j, (b, a) in enumerate(((16, 0), (16, 8), (17, 0), (17, 8))):
        hit(b, a, 4 + j, 3.4); r_, ch = CD[4 + j]; ki(b, a + 4, a + 6); lo(b, a + 4, r_, 1.7); lo(b, a + 6, r_, 1.8); P("snap", K["snap"], t(b, a + 4), 0); P("vsaw", vsaw(ch.split(), 1.5 * q16, 2, 25, seed=j), t(b, a + 4), -3); P("vsaw", vsaw(ch.split(), 1.5 * q16, 2, 25, seed=j + 9), t(b, a + 6), -3)
        [P("tom", low("E3", "E2", .16, .03, 5), t(b, a + x), -6 + j + x * .3, (-.5, .5)[int(x) % 2]) for x in ((6, 7) if j < 2 else (2, 3, 5, 6, 7))]
    hit(18, 0, 8, 3.2); hit(18, 4, 9, 3.2); [P("snap", K["snap"], t(18, x), -4) for x in (2, 3, 6, 6.5, 7, 7.5)]
    lo(18, 8, "F#1", 14, "B0", -2); P("heart", low("B1", "A1", .16, .05, 3), t(18, 14), 0); P("heart", low("B1", "A1", .2, .05, 3), t(18, 15.6), -4); P("heart", low("B1", "A1", .16, .05, 3), t(19, 6), 0); P("heart", low("B1", "A1", .2, .05, 3), t(19, 7.6), -4)
    # ---- 20〜27: 夢の つづきで（夢がわれて、広い空へ） ----
    r2 = np.random.default_rng(7); [P("glass", star(("F#6", "A#6", "C#7", "B6", "D#7", "F#7")[r2.integers(6)], .3), t(20) + r2.exponential(.18), -2 - 8 * r2.random(), r2.uniform(-1, 1)) for _ in range(70)]
    SO = {20: ("B1", "A#3 D#4 F#4 C#5"), 21: ("D2", "A3 C#4 F#4 E5"), 22: ("G1", "A3 D4 F#4 B4"), 23: ("F#1", "B3 E4 F#4 C#5"), 24: ("B1", "A#3 D#4 F#4 C#5"), 25: ("D2", "A3 C#4 F#4 E5"), 26: ("E2", "G3 D4 F#4 B4"), 27: ("F#1", "B3 E4 F#4 C#5")}
    for b, (r_, ch) in SO.items():
        C = ch.split(); end = b == 27; ki(b, *((0, 4, 8, 11, 14) if not end else (0, 3, 6, 8)))
        for a, d in (((0, 2.8), (3, 2.8), (6, 1.8), (8, 2.8), (11, 2.8), (14, 1.9)) if not end else ((0, 2.8), (3, 2.8), (6, 1.8), (8, 1.8), (10, 6))): P("vsaw", vsaw(C, d * q16 * .96, 3, 40, seed=int(a) + b), t(b, a), 0); lo(b, a, r_, d * .95)
        if not end: P("snap", K["snap"], t(b, 4), 1); P("snap", K["snap"], t(b, 12), 1); [P("snap", K["snap"], t(b, a), -11) for a in (7, 9, 15)]; sh(b, "OooOooOoOooOooOo"); wg(b, 6, 14, g=-2)
        else: P("snap", K["snap"], t(b, 4), 0); [P("snap", K["snap"], t(b, a), g) for a, g in ((8, -3), (9, -1))]
        A = [x[:-1] + str(int(x[-1]) + 1) for x in C]; [P("star", star(A[(i * 3) % 4] if i % 4 else A[3]), t(b, i), -3 - 3 * (i % 3 > 0), .8 * np.sin(i * 2.6 + b)) for i in range(16 if not end else 10)]
        [P("bowl", bowl(n, 4 * s.b + .3), t(b) - .05, 0, (-.8, .8)[j]) for j, n in enumerate(C[1:3])]; tw(b, [(8, C[3][:-1] + "6", .5), (11, C[2][:-1] + "6", -.5), (14, C[1][:-1] + "6", .2)] if b % 2 == 0 else [(6, "F#6", -.4), (8, "C#6", .4), (11, "F#6", 0)], -2)
    P("tri", K["tri"], t(20), 2, .3); P("tri", K["tri"], t(24), 1, -.3); P("whale", norm(whale("F#3", "B3", 2.4)), t(23, 2), -2, .5); tw(27, [(12, "B5", -.2), (14, "F#6", .3)], 0); P("toy", toy("B6"), t(28, 0), -3)
def extra(V):
    P = s.put; t = s.t
    # 声の雲（あ・う）。同じ「あ」を、口の大きさを変えて8人分
    CV = {b: ("B3 D#4 F#4 G#4" if (b // 2) % 2 else "B3 D4 F#4 A4") for b in range(4, 10)}; CV.update({b: c for b, c in ((20, "A#3 D#4 F#4 C#5"), (21, "A3 C#4 F#4 E5"), (22, "A3 D4 F#4 B4"), (23, "B3 E4 F#4 C#5"), (24, "A#3 D#4 F#4 C#5"), (25, "A3 C#4 F#4 E5"), (26, "G3 D4 F#4 B4"), (27, "B3 E4 F#4 C#5"))})
    for v in range(4):
        N = [(t(b) + .015 * v, s.b * 4 * .99, N_(q.split()[v]), "う" if b < 12 else "あ", "0") for b, q in CV.items()]
        for k in (0, 1): s.T["choir"] = s.T.get("choir", 0) + pan(T.sing(N, TOT, "soft", seed=40 + v * 2 + k, glide=.09, formant=(.97, 1.12)[k])[:s.n], (-.9, -.35, .35, .9)[v] * (1 - .25 * k), 1)
    # 「す——」を粒にして、空中で止める
    x = V["lead"]; i = int(t(18, 10.5) * SR); m = grain(x[i:i + int(.8 * SR)], 2.6, .14, 90, (0, 0, 12, -12), 1, 4, .4); P("freeze", m * np.interp(np.arange(len(m)) / SR, [0, .6, 2.2, 2.6], [0, 1, 1, 0])[:, None].astype(F), t(18, 9), 0)
    # ゼロ: 楽器が全部消えて、大勢の「す」が、和音になってひらく
    for v, n in enumerate(("F#4", "B4", "C#5", "E5", "F#5")):
        for k in (0, 1): s.T["zero"] = s.T.get("zero", 0) + pan(T.sing([(t(18, 9.2 + v * .9), 19 * q16 - v * .9 * q16, N_(n), "す", "0?")], TOT, "soft", seed=80 + v * 2 + k, glide=.09, formant=(.98, 1.1)[k])[:s.n], (-.85, .85, -.4, .4, 0)[v] * (1 - .3 * k), 1)
    P("breath", st(S.breath_in(SR, .42, seed=5).astype(F)), t(11, 13.2), 0); P("breath", st(S.breath_in(SR, .5, seed=8).astype(F)), t(19, 11), 0)
    a = semi(smp("OceanDrum_Sus_2_Mid"), -5); a = np.tile(a, (int(s.n / len(a)) + 2, 1))[:s.n]; f = 700 + 900 * (1 + np.sin(2 * np.pi * np.arange(s.n) / SR / 5.3)) / 2; s.T["wind"] = sweep(a, f, "lp", 1.1) * .5
    h = eq(np.tile(cut(smp("vinyl_hiss"), 7.5, 60), (8, 1))[:s.n], bp(300, 5000)); s.T["tape"] = pad(h, s.n)
# ==================== 混ぜる ====================
TONE = (ls(70, -1.6), pk(260, 1.0, .8), hs(3600, 1.6), hs(9500, 2.4))
DLV = {}
def mixdown(V, out, log=print):
    t = s.t; X = {k: pad(st(v), s.n) for k, v in s.T.items()}
    def lv(x, L_): l = lufs(x); return x * dB(L_ - l) if l > -69 else x
    kt = sorted(KT); KB = [q for q in kt if q > t(10) - .01]
    LV = dict(kick=-18, low=-18.5, pillow=-20.5, snap=-20.5, shaker=-31, wing=-27, tri=-31, bed=-30, toy=-24.5, star=-26.5, whale=-25, bowl=-30, vsaw=-19, choir=-27.5, glass=-23, heart=-20, freeze=-27, zero=-17, tom=-23, breath=-25, wind=-37, tape=-43)
    rv = lambda x, a, sec, **k: x + hall(x, sec, **k)[:s.n] * a
    FX = {"low": lambda x: s.duck(x, kt, .9, .02, .06), "pillow": lambda x: rv(x, .1, 1.0, lo=500), "snap": lambda x: rv(x, .1, .8, lo=600), "wing": lambda x: rv(x, .18, 1.4, lo=400), "tri": lambda x: rv(x, .3, 2.4, lo=900, hi=12000), "bed": lambda x: tin(x, .2, 1.5, .1)[:s.n], "toy": lambda x: rv(eq(warp(clip(x / (np.abs(x).max() + 1e-9), 3, .9), 13, .45, 3.5, 5), lp(8000)), .32, 2.6, pre=30), "star": lambda x: x * .8 + shimmer(x, 2.2, 12, .4)[:s.n] * .26, "whale": lambda x: far(x, .55, 3.4)[:s.n], "bowl": lambda x: s.duck(far(warp(x, 8, .33, 1.5), .5, 3.0)[:s.n], KB, .5, .02, .2),
          "vsaw": lambda x: s.duck(rv(x, .1, 1.3, lo=400), KB, .62, .025, .13, 1.6), "choir": lambda x: s.duck(far(eq(x, hp(230)), .5, 3.0)[:s.n], KB, .5, .02, .2), "glass": lambda x: rv(x, .3, 2.0, lo=900, hi=12000), "freeze": lambda x: rv(eq(x, hp(300)), .8, 3.0), "zero": lambda x: rv(eq(x, hp(200), pk(3000, -5, .8), hs(6500, -3)), .6, 3.4, pre=20), "tom": lambda x: rv(x, .15, 1.0, lo=300), "wind": lambda x: s.duck(x, KB, .6, .02, .2), "breath": lambda x: rv(x, .15, 1.2)}
    M = {k: lv(pad(FX.get(k, lambda x: x)(x), s.n), LV.get(k, -26) + DLV.get(k, 0)) for k, x in X.items()}
    ld = lv(st(vox(V["lead"])), -11.2); sd = {k: lv(eq(st(vox(V[k], 4, .4)), hp(230), hs(5000, 1.5)), -18) for k in ("dl", "dr")}; dbl = pan(sd["dl"], -.92) + pan(sd["dr"], .92); hs_ = lv(eq(st(vox(V["hs"], 2, .3)), hp(230)), -18); wh = lv(eq(V["wh"], hp(1300)), -18); gg = lv(eq(ott(clip(V["gang"] / np.abs(V["gang"]).max(), 6, .7), .4), hp(140)), -15.5)
    a = s.ramp([(0, -60), (t(12) - .02, -60), (t(12), 0), (t(20) - .02, 0), (t(20), 1.5), (s.n / SR, 1.5)]); dream = s.ramp([(0, 0), (t(10) - .1, 0), (t(10), -5), (t(18, 8), -5), (t(18, 10), 3), (t(20) - .01, 3), (t(20), -2), (s.n / SR, -2)])
    vo = ld + dbl * dB(-9 + float(os.environ.get("DB", "0"))) * a + wh * dB(-10) * s.ramp([(0, 5), (t(1, 8), 5), (t(2), -1), (s.n / SR, -1)]) + hs_ * dB(-8) + rv(gg, .08, .9, lo=500) * dB(float(os.environ.get("GG", "0")))
    vo += hall(ld + hs_ * .4, 2.3, 34, 380, 7500)[:s.n] * .085 * dream + tin(ld, 1.0, 2.0, .12)[:s.n] * .03
    e = envf(vo, 5, 140); e = np.clip((20 * np.log10(e + 1e-6) + 34) / 14, 0, 1); keep = ("kick", "low", "pillow", "snap", "heart", "tom", "zero"); mus = sum(M[k] for k in M if k not in keep); mid = eq(mus, bp(750, 5200, 1)); mus = mus - mid * (1 - dB(-4.5 * e))[:, None].astype(F)
    wd = pan(pad(warp(eq(mus, hp(500)), 5, .31, .6, 11), s.n), 0, 1.5) * np.array([1, -1], F); mus = mus + wd * .22
    mx = clip(M["kick"] + M["pillow"] + M["snap"], 1.5, .5) + M["low"] + M["heart"] + M["tom"] + M["zero"] + mus
    i, j = int(t(9, 8) * SR), int(t(10) * SR); mx[i:j] = fade(glide(mx[i:j + 4], 1.0, .42, 1.4)[:j - i], 0, 20)[:j - i] if True else 0      # 落ちていく
    g = s.ramp([(0, 0), (t(11, 13) - .003, 0), (t(11, 13) + .01, -50), (t(12) - .003, -50), (t(12), 0), (t(19, 12), 0), (t(19, 13), -40), (t(20) - .003, -40), (t(20), 0), (s.n / SR, 0)]); mx = mx * g
    [log(f"  歌−伴奏 {a_}-{z_}小節 {lufs(vo[int(t(a_) * SR):int(t(z_) * SR)]) - lufs(mx[int(t(a_) * SR):int(t(z_) * SR)]):.1f}dB") for a_, z_ in ((2, 9), (10, 12), (12, 16), (16, 18), (20, 27))]
    y = mx + vo; n = int((t(28) + 1.8) * SR); y = fade(y[:n], 1, 700); y = master(y, -13.5, tone=TONE, log=log); sf.write(out, y, SR, subtype="PCM_24"); return y, M, vo
if __name__ == "__main__" and ("mix" in sys.argv or "abl" in sys.argv):
    import time; t0 = time.time(); V = voices(); band(V); extra(V); print("音の種類", len(s.T) + 5, "作るのに", round(time.time() - t0), "秒")
    if "mix" in sys.argv: y, M, vo = mixdown(V, sys.argv[sys.argv.index("mix") + 1]); print("長さ", round(len(y) / SR, 1), "秒", round(time.time() - t0), "秒")
    if "abl" in sys.argv:
        y, M, vo = mixdown(V, W + "/x.flac", log=lambda *k: None)
        for r_ in sys.argv[sys.argv.index("abl") + 1:]: a, z = [float(v) for v in r_.split("-")]; ablate(M, vo, int(s.t(a) * SR), int(s.t(z) * SR), TONE, r_)
if __name__ == "__main__" and "try" in sys.argv:      # 混ぜ方の試し: 場面の点だけを見る
    sys.path.insert(0, "/home/claude/wt-mix/tools/prosound"); from score import score; V = voices(); band(V); extra(V)
    for nm, e_ in (("そのまま", {}), ("連打なし", {"OPT": "f"}), ("大勢 -6", {"GG": "-6"}), ("重ね -6", {"DB": "-6"}), ("全部", {"OPT": "f", "GG": "-5", "DB": "-4"})):
        os.environ.update({"OPT": "", "GG": "0", "DB": "0"} | e_); s.T.clear(); KT.clear(); band(V); extra(V); y, M, vo = mixdown(V, W + "/x.flac", log=lambda *k: None); print(f"{nm:<8}", " ".join(f"{a}-{z}: {d['PQ']:.2f}/{d['CE']:.2f}" for a, z in ((10, 12), (12, 16), (16, 18), (18, 20), (20, 24), (24, 28)) for d in [score(y[int(s.t(a) * SR):int(s.t(z) * SR)], SR)]), flush=True)
    i, j = int(s.t(16) * SR), int(s.t(18) * SR); print("声だけ", {k: score(v[i:j], SR)["PQ"] for k, v in V.items()}); i, j = int(s.t(10) * SR), int(s.t(12) * SR); ablate(M, vo, i, j, TONE, "10-12"); print("歌だけ", score(vo[i:j], SR))
