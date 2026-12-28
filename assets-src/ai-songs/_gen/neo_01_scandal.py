#!/usr/bin/env python3
# neo-01「スキャンダル」（仮・一から作り直し）— 重音テト。132・嬰ヘ短調
# 2026-12-29 2:51「現代的な曲調ではないね。全部一から作り直しましょう。多分、既存の物に引っ張られすぎてる。」 2:54「あと、深みが欲しいから、音源20種類ぐらい使うようにして。」
# 物語: 今夜、月が消えた。望遠鏡が、目をこすっている。月は、わたしの部屋にいる。「空は 広くて 寒かった」「ひとりで 光るの 疲れた」と言って、落ちてきた。
#   月が、好きって 好きって 言った。だれにも言わないで、と言われたのに、言っちゃった。世界中が、からっぽの夜を見上げてる。わたしの部屋だけ、明るい
# 作り方: 和音からではなく、言葉のリズムから作る。「すきって｜すきって｜いった」は、話すと 3・3・2 のリズムになる。その形を、歌・低い音・シャッターが分けあう
#   使う音は、全部この曲のために作る（録音した物の音と、テトの声を、切る・のばす・歪ませる）。見本帳の音は使わない
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools/neo"))
from voice import *
BPM = 132; W = "/tmp/neo1"; os.makedirs(W, exist_ok=True); s = Song(BPM, 24); st16 = s.b / 4; T = Teto(); R = np.random.default_rng(1)
K = {}
def sound(f): K[f.__name__] = f(); return f
t_ = lambda sec: np.arange(int(sec * SR)) / SR
def osc(f, wave="sin", ph=0.0): p = 2 * np.pi * np.cumsum(f) / SR + ph; return np.sin(p) if wave == "sin" else (signal.sawtooth(p) if wave == "saw" else (signal.sawtooth(p, .5) if wave == "tri" else np.sign(np.sin(p))))
# ==================== 音を作る ====================
@sound
def kick():      # 1 太鼓（サビ）: 録音の「コッ」という頭だけ＋計算の低い胴を、かたく切る
    t = t_(.27); f = 46.25 + 150 * np.exp(-t / .009) + 46 * np.exp(-t / .042); b = osc(f) * np.exp(-np.maximum(0, t - .06) / .085); b = clip(st(b.astype(F)), 7, .45, asym=.04); h = mixn(eq(cut(smp("bd_tek"), .016, 9), hp(1400)) * .55, eq(cut(smp("elec_tick"), .012, 6), hp(900)) * .35); return fade(clip(mixn(b * .92, h), 2.5, .35), .2, 30)
@sound
def boom():      # 2 長い低音（Aメロの太鼓をかねる）: 枠太鼓の録音を下げて、低い音とつなぐ
    t = t_(.62); f = 46.25 + 95 * np.exp(-t / .013) + 20 * np.exp(-t / .07); b = osc(f) * np.exp(-t / .30); d = eq(cut(semi(smp("HDrumL_HitMuted_v3_rr1"), -5), .16, 60), lp(1500), hp(70)); return fade(clip(mixn(st(b.astype(F)) * .95, d * .5), 5, .7, asym=.08), .3, 60)
@sound
def snare():     # 3 スネア: 乾いた録音の頭＋テトの「か」＋短い雑音。鉄の部屋で、すぐ切る
    a = cut(smp("sn_dolf"), .13, 70); b = cut(semi(smp("elec_hi_snare"), -3), .09, 50); v = T.sing([(.1, .12, "A4", "か", "0")], .5, "clear", mode="whisper"); i = int(np.argmax(np.abs(v)) - .03 * SR); k = cut(st(norm(v[max(0, i):])), .07, 30); t = t_(.09); body = st((osc(188 + 120 * np.exp(-t / .008)) * np.exp(-t / .035)).astype(F)); x = mixn(a * .62, b * .5, k * .5, body * .75); return fade(cut(tin(clip(punch(x, 5, -3), 6, .5), .34, 1.6, .12), .2, 80), .2, 20)
@sound
def rim():       # 4 かたい「カッ」: 鉄床（かなとこ）の頭だけを、声の帯だけ残す
    return fade(cut(tin(eq(cut(semi(smp("Anvil_Hit1_v2"), 5), .03, 18), bp(900, 5200)), .5, 1.1, .1), .11, 60), .2, 10)
TK = [fade(eq(cut(semi(smp(n), p), .022, 14), hp(6200, 4)), .2, 8) for n, p in (("Triangle1_HitM_v1_rr2", 0), ("Triangle1_Hit_v1_rr1", 3), ("Fing_Cymb", -2), ("Triangle3_HitFM_v1_rr1", 1))]
K["tick"] = mixn(TK[0])      # 5 チチチ: トライアングルの頭だけ
@sound
def hat():       # 6 しめたハット: カバサをこすった音を、細く
    return fade(eq(cut(smp("Cabasa1_Hit_rr1"), .05, 28), hp(5200, 4), hs(9000, 4)), .2, 10)
@sound
def ohat():      # 7 開いたハット: 指シンバル＋シェイカー。すぐ閉じる
    return fade(comp(mixn(eq(cut(semi(smp("hat_raw"), -2), .17, 60), hp(4500, 3)) * .8, eq(cut(semi(smp("Fing_Cymb"), 7), .17, 40), hp(5000, 4)) * .35), -20, 4, 1, 40, 4), .5, 25)
@sound
def shut():      # 8 望遠鏡のシャッター: 小さな機械の音を2つ＋3Dプリンターのモーターの音
    a = eq(cut(smp("elec_twip"), .03, 14), hp(1500)); b = eq(cut(smp("perc_snap2"), .04, 20), hp(1800)); m = eq(cut(semi(smp("loop_3d_printer"), 7), .075, 25, 10, off=1.1), bp(1800, 8000)); o = np.zeros((int(.17 * SR), 2), F)
    for x, q, g in ((a, 0, .8), (b, .004, .7), (norm(m), .022, .34), (a, .088, .55), (b, .092, .6)): i = int(q * SR); o[i:i + len(x)] += x[:len(o) - i] * g
    return fade(clip(tin(o, .3, .8, .07), 4, .6), .2, 20)
@sound
def drop():      # 9 太鼓の「ドン」: 枠太鼓＋鉄床＋落ちる低音
    t = t_(1.5); sub = osc(38 + 62 * np.exp(-t / .16)) * np.exp(-t / .5); a = cut(semi(smp("HDrumL_Hit_v3_rr1"), -7), 1.1, 500); b = eq(cut(semi(smp("Anvil_Hit2_v3"), -12), .7, 400), hp(300)); x = mixn(st(sub.astype(F)) * .9, a * .7, b * .16); return fade(clip(mixn(x, hall(mixn(b * .5, a * .2), 1.6, 6) * .22), 4, .7), .3, 300)
# --- 高さのある音（録音から、いちばん近い高さを選んで、合わせる） ---
def _paths_():
    import neo; return neo._paths()
@functools.lru_cache(None)
def _ld(p): x, sr = sf.read(p, dtype="float32", always_2d=True); x = x[:, :2] if x.shape[1] > 1 else x.repeat(2, 1); x = signal.resample_poly(x, SR, sr, axis=0).astype(F) if sr != SR else x; return norm(x)
@functools.lru_cache(None)
def _f0(p): return f0of(_ld(p), 60, 2200)
def best(key, m): q = min([p for p in _paths_() if key in p], key=lambda p: abs(np.log2(_f0(p) / hz(m)))); return _ld(q), _f0(q)
N_ = lambda n: n2m(n) if isinstance(n, str) else n
@functools.lru_cache(None)
def _tuned(key, m): y, f = best(key, m); return to(y, m, f)
def glass(note, sec):      # 10 ワイングラスをこする音（月の光）
    y = _tuned("Wine Glasses/Sustains/Slow", N_(note)); L = int(sec * SR); o = int(1.2 * SR); return fade(y[o:o + L] if len(y) > o + L else np.tile(y, (L // len(y) + 2, 1))[:L], 160, 320)
def bowed(note, sec): return fade(_tuned("Vibraphone/Bowed", N_(note))[:int(sec * SR)], 60, 260)      # 11 弓でこすったビブラフォン（うすい雲）
def moon(note, v=1.0, sec=.7):      # 12 月のしずく: カリンバの頭＋ガラスのような高い倍音
    m = N_(note); a = dec(cut(_tuned("Kalimba, Kenya", m), sec, 120), .16); t = t_(sec); f = hz(m); g = np.sin(2 * np.pi * f * 2 * t + 1.6 * np.exp(-t / .05) * np.sin(2 * np.pi * f * 7 * t)) * np.exp(-t / .13) * .34 + np.sin(2 * np.pi * f * 5.02 * t) * np.exp(-t / .05) * .12; return mixn(a * .8, st(g.astype(F)) * .8) * v
_PN = None
def upr(note, v=.6, sec=1.6):      # 13 古いアップライトピアノ（テープでゆらす）
    global _PN; import json; D = "/home/claude/pro/notes/knight"
    if _PN is None: _PN = (json.load(open(D + ".json"))["reg"], sf.read(D + "-reg.flac", dtype="float32", always_2d=True)[0])
    q, x = _PN; m = N_(note); k = len(q["layers"]); l = min(k - 1, int(v * k)); I = [i for i in q["items"] if i[1] == l] or q["items"]; i = min(I, key=lambda i: abs(i[0] - m)); y = x[i[3]:i[3] + i[4]]; return fade(norm(st(spd(y[:int(sec * 2 * SR)], 2 ** ((m - i[0] - i[7] / 100) / 12))))[:int(sec * SR)], .3, 260) * v
def stab(chord, sec=.16):      # 14 鉄の和音: ダン・チャイン（ベトナムの琴）を重ねて、つぶして、短く切る
    x = mixn(*[cut(_tuned("Dan Tranh/Normal", N_(c)), .5, 80) for c in chord]); x = ott(clip(norm(x), 16, .5), .7); x = eq(x, hp(210), pk(1500, 3, .8), lp(9000)); return fade(cut(tin(x, .35, 1.3, .1), sec, 30), .3, 20)
def subb(m0, sec, m1=None, gl=.05):      # 15 いちばん低い音（すべる）
    t = t_(sec); a, b = N_(m0), N_(m1 if m1 is not None else m0); m = a + (b - a) * np.clip((t - sec * .35) / max(gl, 1e-3), 0, 1); x = osc(hz(m)); x = clip(st((x + .22 * osc(hz(m) * 2, ph=.6)).astype(F) * .8), 5, .8, asym=.12); return fade(x, 4, 14)
if __name__ == "__main__" and "kit" in sys.argv:
    J = dict(K); J.update(glass=glass("F#5", 1.5), bowed=bowed("A4", 1.5), moon=moon("C#6"), upr=upr("A4"), stab=stab(("F#3", "C#4", "E4", "B4")), sub=subb("F#1", .4))
    for n, x in J.items():
        X = np.abs(np.fft.rfft(mono(x), 1 << 17)) ** 2; f = np.fft.rfftfreq(1 << 17, 1 / SR); e = [10 * np.log10(X[(f >= a) & (f < b)].sum() + 1e-9) for a, b in ((25, 60), (60, 120), (120, 300), (300, 900), (900, 3000), (3000, 8000), (8000, 18000))]; m = max(e); print(f"{n:7s} {len(x) / SR * 1000:5.0f}ms 山{np.abs(x).max():.2f} " + " ".join(f"{v - m:5.0f}" for v in e), f"{f[X.argmax()]:.1f}Hz")
# ==================== 歌（小節, [(16分の番号, 長さ, 高さ, かな, 印)…]） ====================
def L(bar, items, late=0.0, tr=0): return [(s.t(bar, a) + late, d * st16 * .97, N_(p) + tr, w, (f[0] if f else "")) for a, d, p, w, *f in items]
def T3(beat, k): return beat * 4 + k * 4 / 3      # 3連
D3 = 4 / 3
RADIO = L(0, [(0, 1, "F#4", "そ"), (1, 1, "A4", "く"), (2, 1, "A4", "ほ"), (3, 1, "A4", "お"), (4, 1, "A4", "で"), (5, 1.6, "F#4", "す"), (8, 1, "A4", "こ"), (9, 1, "A4", "ん"), (10, 1.6, "F#4", "や"), (12, 1, "F#4", "つ"), (13, 1, "A4", "き"), (14, 1.6, "F#4", "が"), (16, 1, "F#4", "き"), (17, 1, "A4", "え"), (18, 1, "A4", "ま"), (19, 1, "A4", "し"), (20, 2.2, "F#4", "た", "\\")])
VERSE = L(2, [(0, 1, "F#4", "て"), (1, 1, "F#4", "ん"), (2, 1, "A4", "も"), (3, 1, "A4", "ん"), (4, 1.9, "B4", "だ"), (6, 1, "A4", "い"), (7, 3, "F#4", "が"), (12, 1.9, "C#5", "め", "/"), (14, 1.9, "B4", "お")]) \
      + L(3, [(0, 1.9, "A4", "こ"), (2, 1.6, "A4", "すっ"), (4, 1.8, "B4", "て"), (6, 3, "F#4", "る", "\\")]) \
      + L(4, [(0, 1.95, "C#5", "か"), (2, 1, "C#5", "て"), (3, 1, "B4", "ん"), (4, 1.8, "A4", "の"), (6, 1, "B4", "す"), (7, 1, "C#5", "き"), (8, 1.8, "B4", "ま"), (10, 1, "A4", "か"), (11, 2, "F#4", "ら"), (14, 1, "C#5", "ひ"), (15, 1, "E5", "か")]) \
      + L(5, [(0, 1.7, "E5", "り"), (2, 1.9, "E5", "が"), (4, 1.9, "D5", "も"), (6, 1.9, "C#5", "れ"), (8, 4, "A4", "て", "~")]) \
      + L(7, [(0, 1.9, "F#4", "み"), (2, 1.9, "A4", "つ"), (4, 1.6, "A4", "かっ"), (6, 1.4, "C#5", "ちゃ"), (7.5, 3, "A4", "う", "\\")])
PRE = L(8, [(0, 2, "A4", "そ"), (2, 2, "C#5", "ら"), (4, 1.9, "D5", "わ"), (6, 2, "E5", "ひ"), (8, 2, "E5", "ろ"), (10, 2, "D5", "く"), (12, 3.6, "C#5", "て")]) \
    + L(9, [(0, 2, "E5", "さ"), (2, 2, "F#5", "む"), (4, 2.4, "E5", "かっ"), (7, 2.4, "C#5", "たっ"), (10, 5.4, "E5", "て", "v")]) \
    + L(10, [(0, 2, "A4", "ひ"), (2, 2, "C#5", "と"), (4, 2, "D5", "り"), (6, 1.9, "E5", "で"), (8, 2, "F#5", "ひ"), (10, 2, "F#5", "か"), (12, 2, "E5", "る"), (14, 2, "D5", "の")]) \
    + L(11, [(0, 1.5, "F#5", "つ"), (1.5, 1.5, "G#5", "か"), (3, 1.5, "A5", "れ"), (4.5, 1.4, "F#5", "たっ"), (6, 2, "C#6", "て", "/")])
HOOK = L(11, [(9, 1.9, "A4", "つ"), (11, 1.4, "A4", "き"), (13, 2.3, "B4", "が")]) \
     + L(12, [(0, 1, "C#5", "す"), (1, 1.5, "C#5", "きっ"), (3, 2.4, "B4", "て"), (6, 1, "C#5", "す"), (7, 1.5, "C#5", "きっ"), (9, 2.4, "E5", "て"), (12, 1.6, "F#5", "いっ", "!"), (14, 2.6, "E5", "た", "\\")]) \
     + L(13, [(8, 1.9, "C#5", "だ"), (10, 1.9, "C#5", "れ"), (12, 1.9, "D5", "に"), (14, 1.9, "C#5", "も")]) \
     + L(14, [(0, 1, "E5", "い"), (1, 1, "E5", "わ"), (2, 1, "E5", "な"), (3, 1, "D5", "い"), (4, 1.7, "C#5", "で"), (6, 1, "E5", "い"), (7, 1, "E5", "わ"), (8, 1, "E5", "な"), (9, 1, "D5", "い"), (10, 2.6, "B4", "で", "\\")]) \
     + L(15, [(2, 1.6, "C#5", "いっ"), (4, 1.6, "E5", "ちゃっ"), (6, 3.4, "F#5", "た", "V")])
BLOOM = L(16, [(0, 2, "C#5", "せ"), (2, 1.9, "E5", "か"), (4, 1, "E5", "い"), (5, 1.9, "F#5", "じゅ"), (7, 1, "F#5", "う"), (8, 2.6, "E5", "が"), (12, 1, "C#5", "か"), (13, 1.6, "F#5", "らっ"), (15, 1, "G#5", "ぽ")]) \
      + L(17, [(0, 1.9, "F#5", "の"), (2, 3, "A5", "よ"), (5, 1.8, "G#5", "る"), (7, 2.8, "F#5", "お"), (10, 1, "E5", "み"), (11, 1, "F#5", "あ"), (12, 1.9, "G#5", "げ"), (14, 1, "F#5", "て"), (15, 4, "E5", "る", "v")]) \
      + L(18, [(4, 1, "B4", "わ"), (5, 1, "C#5", "た"), (6, 1.9, "E5", "し"), (8, 1.9, "E5", "の"), (10, 1.9, "F#5", "へ"), (12, 1.9, "G#5", "や"), (14, 1.9, "F#5", "だ")]) \
      + L(19, [(0, 2.6, "E5", "け"), (4, 1.9, "F#5", "あ"), (6, 2.9, "B5", "か", "/"), (9, 1.9, "F#5", "る"), (11, 6, "D#5", "い", "v")])
def harm(N, table):      # ハモリ: 1音ずつ、手で決めた高さ
    assert len(N) == len(table.split()), (len(N), len(table.split())); return [(a, d, N_(p), w, "") for (a, d, _, w, _), p in zip(N, table.split()) if p != "."]
HB = harm(BLOOM, "A4 C#5 C#5 D5 D5 C#5 A4 D5 E5 D5 E5 E5 D5 B4 D5 E5 D5 B4 G#4 A4 C#5 C#5 D5 E5 D5 B4 D#5 F#5 D#5 B4")
HP_ = harm(PRE, ". . . . . . . C#5 D5 C#5 A4 C#5 . . . . D5 D5 C#5 B4 D5 E5 F#5 D5 A5")
TOT = s.n / SR
def voices(show=False):
    V = {}; g = lambda N, seed=1, **o: st(T.sing(N, TOT, "clear", seed=seed, **o))
    V["radio"] = g(RADIO, 1, mode="robot"); V["lead"] = g(VERSE + PRE + HOOK + BLOOM, 2); V["dl"] = g(PRE[-5:] + HOOK + BLOOM, 3, glide=.06); V["dr"] = g(PRE[-5:] + HOOK + BLOOM, 4, glide=.035)
    V["low"] = g([(a, d, p - 12, w, "0") for a, d, p, w, _ in HOOK], 5, mode="robot", formant=.86); V["wh"] = st(T.sing(VERSE[-5:] + HOOK + L(6, [(1, 7, "A4", "し")]), TOT, "soft", mode="whisper", seed=6)); V["hb"] = g(HB + HP_, 7)
    if show: print("声だけ:", words(V["radio"], 0, 5), "|", words(V["lead"], 3.4, 11.5), "|", words(V["lead"], 11.3, 14.9), "|", words(V["lead"], 14.4, 22), "|", words(V["lead"], 21.3, 29.4), "|", words(V["lead"], 29, 38))
    return V
if __name__ == "__main__" and "voice" in sys.argv: voices(True)
# ==================== 並べる ====================
KT = []      # 低い太鼓の時刻（ほかの音をへこませるため）
def band(V):
    P = s.put; t = s.t
    BM = lambda n, sec=.62: fade(cut(semi(K["boom"], n), sec, 50), .2, 30)
    def bo(b, *N):
        for a, n, g in N: P("boom", BM(n), t(b, a), g); KT.append(t(b, a))
    def tick(b, pat, g=0): 
        for i, c in enumerate(pat):
            if c != ".": P("tick", TK[(b * 7 + i * 3) % 4] * dB({"O": 0, "o": -5, "-": -11}[c]), t(b, i) + R.normal(0, .0015), g, .55 * (-1) ** i)
    def shutter(b, *S_):
        for j, a in enumerate(S_): P("shut", cut(K["shut"], .19, 40), t(b, a), 0, (-.45, .5, .1)[j % 3])
    # ---- 0〜1: 速報（ラジオの声と、チチチと、低い音が2つだけ） ----
    tick(0, "O.-.o.-.O.-.o.-."); tick(1, "O.-.o..."  + "........"); bo(0, (0, 0, -2)); bo(1, (0, 1, -2)); shutter(1, 7, 10, 13)
    P("rev", fade(moon("C#6", 1, 1.2)[::-1], 200, 3), t(2, 0) - 1.2, -8)
    # ---- 2〜7: Aメロ（半分の速さの重い低音。言葉のすき間に、カッ・シャッター） ----
    for b, N in ((2, ((0, 0, 0), (3, 0, -7), (10, 3, -1), (13, 1, -3))), (3, ((0, 0, 0), (6, 1, -2), (11, 0, -1))), (4, ((0, 0, 0), (3, 0, -7), (6, -2, -3), (10, 3, -1), (13, 1, -3))), (5, ((0, 0, 0), (4, 5, -3), (7, 3, -4)))): bo(b, *N)
    for b in (2, 3, 4, 5): P("snare", K["snare"], t(b, 8), 0); tick(b, "O.-o.-O.o-.o-.o." if b % 2 == 0 else "O.-o.-O.o-.oO-oO"); [P("hat", K["hat"], t(b, a) + R.normal(0, .002), -3 - 6 * (a % 4 != 2), -.2) for a in range(0, 16, 2)]
    for b, a in ((2, 11), (2, 15), (3, 5), (3, 10), (3, 13), (4, 5), (4, 13), (5, 3), (5, 11)): P("rim", K["rim"], t(b, a), -2, .3)
    shutter(3, 12, 14); shutter(5, 12, 13.5, 15)
    for b, a, n in ((4, 15, "C#6"), (5, 0, "E6"), (5, 2, "A5"), (5, 5, "F#6"), (5, 9, "C#6"), (5, 11, "E6")): P("moon", moon(n), t(b, a), -2 if a else 0, (-.5, .6, -.2)[a % 3])      # 光がもれる
    P("glass", glass("A4", 2.0), t(4, 12), -6, -.3); P("glass", glass("E5", 1.9), t(5, 0), -6, .4)
    bo(6, (0, 0, 0)); [P("rim", eq(cut(semi(smp("LogDrumHi_MedM_v2"), 3 if j % 2 else 0), .09, 40), hp(300)) * .8, t(6, a), -5 + j * .6, (-.35, .35)[j % 2]) for j, a in enumerate((8, 10, 11, 13, 14.5))]; P("snare", K["snare"], t(7, 12), -3); P("snare", K["snare"], t(7, 13.5), -6); P("rim", K["rim"], t(7, 14), 0, .3); tick(7, "O.....O.....O.OO")
    # ---- 8〜11: 空は広くて（太鼓がない。3連の、ゆれるピアノと、グラスと、雲） ----
    CH = {8: ("D3", "F#4 A4 C#5 E5"), 9: ("C#3", "E4 G#4 B4 E5"), 10: ("B2", "F#4 A4 D5 E5"), 11: ("C#3", "F#4 G#4 B4 E5")}
    for b, (lo, up) in CH.items():
        U = up.split(); last = b == 11; bl = 2 if last else 4; P("upr", upr(lo, .5, 1.9), t(b), -1, -.25)
        for k in range(bl * 3 - (0 if not last else 1)): n = U[(0, 2, 1, 3, 2, 1)[k % 6]]; P("upr", upr(n, .42 + .16 * (k % 3 == 0) + .02 * (b - 8), 1.0), t(b, T3(0, k)) + R.normal(0, .006), -3 if k % 3 else 0, .25 * (-1) ** k)
        sec = bl * s.b; [P("glass", glass(n, sec + .25), t(b) - .06, -4 - 2 * j, (-.7, .7, -.35, .35)[j]) for j, n in enumerate(U)]; [P("bow", bowed(n, sec + .2), t(b) - .04, -3, p) for n, p in ((U[0], -.5), (U[2], .5))]
        P("sub", subb(n2m(lo) - 12, sec * .96), t(b), -4)
    [P("moon", moon(n), t(11, T3(0, k)), -3 + k * .5, .5 * (-1) ** k) for k, n in enumerate("F#5 G#5 B5 E6 F#6 G#6".split())]
    # ---- 12〜15: 月が すきって（まっすぐの太鼓。低い音は、太鼓と同時に鳴らない。3・3・2 を、みんなで分ける） ----
    def straight(b, full=True, stop=16):
        for a in (0, 4, 8, 12):
            if a < stop: P("kick", K["kick"], t(b, a)); KT.append(t(b, a))
        for a in (4, 12):
            if a < stop: P("snare", K["snare"], t(b, a), -1)
        for a in (2, 6, 10, 14):
            if a < stop: P("ohat", K["ohat"], t(b, a), -1, .15)
        for a in range(16):
            if a < stop and a % 4 and not (b in (12, 14) and a in (1, 3, 7, 9)): P("hat", K["hat"], t(b, a) + R.normal(0, .0015), (-9, -2, -7)[a % 4 - 1], -.35 if a % 2 else .3)
    ST = {12: ("F#3", "C#4", "E4", "B4"), 13: ("F#3", "A3", "E4", "G#4"), 14: ("G3", "B3", "D4", "F#4"), 15: ("G3", "B3", "D4", "A4")}
    for b in (12, 13, 14, 15):
        straight(b, stop=16 if b != 15 else 2); root = 0 if b < 14 else 1
        if b != 15:
            for a, d, n in (((2, 1.6, 0), (6, 1.6, 0), (10, 1.6, 12), (14, 1.6, 0)) if b != 13 else ((2, 1.4, 0), (5, 1, 12), (6.5, 1.2, 0), (10, 1.6, 3), (14, 1.6, 1))): P("sub", subb(30 + root + n % 12 if n != 12 else 30 + root, d * st16), t(b, a), 0)
            for a in ((4, 5, 10, 11) if b in (12, 14) else (0, 3, 6)): P("stab", stab(ST[b]), t(b, a), 0 if a in (4, 10, 0, 3) else -5, 0, 1.3)
        tick(b, {12: "....oO....oO....", 13: "O..O..O.O.o.o.o.", 14: "....o.......oOoO", 15: "O.......O.O.OOOO"}[b], 1)
    shutter(12, 5, 11); shutter(13, 0, 3, 6); shutter(14, 12, 13.5, 15); P("drop", K["drop"], t(12), -2); shutter(15, 11, 12, 13)
    P("snare", K["snare"], t(15, 12), -4); P("snare", K["snare"], t(15, 14), -2); P("snare", K["snare"], t(15, 15), 0); [P("rim", K["rim"], t(15, a), -2, .4) for a in (10, 11, 13)]
    # ---- 16〜19: 世界中が からっぽの 夜を（広い和音。月のしずくが、3つずつ回る。最後だけ、長調になって、明るい） ----
    WD = {16: ("D2", "A3 E4 F#4 C#5", "F#5 C#6 E6 A5 C#6 F#6"), 17: ("E2", "G#3 E4 F#4 B4", "G#5 B5 E6 F#5 B5 G#6"), 18: ("C#2", "G#3 E4 G#4 B4", "E5 B5 G#5 C#6 E6 B5"), 19: ("B1", "F#3 D#4 F#4 C#5", "F#5 C#6 D#6 B5 F#6 D#6")}
    for b, (lo, up, ar) in WD.items():
        straight(b); A = ar.split(); m = n2m(lo) - (12 if n2m(lo) > 40 else 0)
        for a, d in ((2, 1.7), (6, 1.7), (9, 2.7), (14, 1.7)): P("sub", subb(m, d * st16), t(b, a), 0)
        [P("glass", glass(n, 4 * s.b + .2), t(b) - .05, -5 if j else -3, (-.8, .8, -.4, .4)[j]) for j, n in enumerate(up.split())]; [P("bow", bowed(n, 4 * s.b), t(b), -3, p) for n, p in zip(up.split()[1:3], (-.6, .6))]
        for i in range(16): P("moon", moon(A[i % 6], 1, .5), t(b, i), (-1 if i % 3 == 0 else -6), .7 * np.sin(i * 2.1))
        for a in ((0, 3, 6, 10, 13) if b % 2 == 0 else (0, 3, 6, 9, 12)): P("stab", stab(tuple(up.split()), .2), t(b, a), -4, 0, 1.4)
        for a in (0, 6, 12): P("upr", upr(lo, .8, .8), t(b, a), -4, -.2); [P("upr", upr(n, .75, .7), t(b, a) + .004 * j, -5, .1 * j) for j, n in enumerate(up.split()[1:])]
    P("drop", K["drop"], t(16), 0)
    # ---- 20〜23: あと（声のかけらが、旋律になる） ----
    for b in (20, 21, 22, 23):
        straight(b, stop=16 if b != 23 else 5)
        if b < 23:
            root = 0 if b != 21 else 1
            for a, d, n in ((2, 1.6, 0), (6, 1.6, 0), (10, 1.6, 0), (14, 1.6, 0)): P("sub", subb(30 + root, d * st16), t(b, a), 0)
            for a in (0, 6, 12): P("stab", stab(ST[12 + (b - 20)]), t(b, a), -1, 0, 1.3)
            tick(b, "O..O..O.O..O..O.", 1)
    P("drop", K["drop"], t(20), -1); shutter(23, 6, 7.5, 9); shutter(21, 5, 11); shutter(22, 5, 11)
def extra(V):
    """声から作る音: 怪物の低音・声のかけら・声の雲・ざわめき・夜の空気"""
    P = s.put; t = s.t
    # 16 怪物の低音: テトの「よい」を、いちばん低い声で歌わせて、つぶす（口の形が動くので、うなる）
    B = L(3, [(10, 1.8, "F#2", "よ"), (12, 1.4, "F#2", "い"), (13.5, 2.2, "G2", "や")]) + L(5, [(12, 1.4, "F#2", "よ"), (13.5, 2.4, "A2", "い")]) + L(13, [(1, 1, "F#2", "よ"), (2, 1.8, "F#2", "い"), (5, 1.4, "F#2", "や"), (6.5, 1.3, "A2", "い")])
    for b in (12, 14): B += L(b, [(a, 1.6, "F#2" if b == 12 else "G2", k) for a, k in ((2, "お"), (6, "お"), (10, "わ"), (14, "い"))])
    B += L(13, [(10, 1.6, "A2", "お"), (14, 1.6, "G2", "い")])
    for b, n in ((16, "D2"), (17, "E2"), (18, "C#2"), (19, "B1")): B += L(b, [(2, 1.7, n, "お"), (6, 1.7, n, "お"), (9, 2.7, n, "わ"), (14, 1.7, n, "お")])
    for b, r in ((20, 0), (21, 1), (22, 0)): B += L(b, [(a, d, 42 + r + q, k) for a, d, q, k in ((1, 1, 0, "よ"), (2, 1.6, 0, "い"), (5, 1, 0, "や"), (6, 1.6, 0, "い"), (9, 1, 0, "よ"), (10, 1.6, 3, "い"), (13, 1, 0, "や"), (14, 1.6, 0, "い"))])
    x = T.sing(B, TOT, "cool", mode="beast", seed=8, formant=.92, eq=[], air=0.0); x = st(eq(x, hp(60))); x = ott(clip(x / np.abs(x).max(), 10, .8, asym=.08), .45, t=-20); x = eq(x, hp(82, 3), pk(320, 2, .8), pk(900, 2, .9), pk(2600, -4, .8), lp(3600)); y = tin(x, .12, 2.4, .1); s.T["beast"] = pad(mixn(x * .8, pan(y * .4, 0, 1.6)), s.n)
    # 17 声のかけら: 「つきが すきって」を、1オクターブ上で、短く切る
    C = []
    for b, N in ((20, "C#6 C#6 B5 C#6 C#6 E6 F#6 E6"), (21, "D6 D6 C#6 B5 B5 D6 E6 D6"), (22, "C#6 C#6 B5 C#6 C#6 E6 F#6 G#6")): C += L(b, [(a, d, p, k) for (a, d, k), p in zip(((0, .8, "す"), (1, 1.2, "き"), (3, 1.6, "て"), (6, .8, "す"), (7, 1.2, "き"), (9, 1.6, "て"), (12, 1.2, "い"), (14, 1.3, "た")), N.split())])
    C += L(23, [(0, .8, "C#6", "す"), (1, 1.2, "C#6", "き"), (3, 2, "F#5", "た")]); x = T.sing(C, TOT, "clear", seed=9, formant=1.2, glide=.02); g = np.zeros(s.n, F)
    for a, d, *_ in C: i, j = int((a - .012) * SR), int((a + d * .86) * SR); g[i:j] = 1
    g = signal.sosfiltfilt(signal.butter(1, 130, "lp", fs=SR, output="sos"), g).astype(F); x = st(x[:s.n] * g); s.T["chop"] = pad(mixn(ott(clip(x / np.abs(x).max(), 6, .7), .5), pan(shift(x, -12), 0, 1) * .35), s.n)
    # 18 声の雲: 4つの高さを、別々に歌わせて、広げて、遠くへ
    CV = {8: "F#4 A4 C#5 E5", 9: "E4 G#4 B4 E5", 10: "F#4 A4 D5 E5", 11: "F#4 G#4 B4 E5", 16: "F#4 A4 C#5 E5", 17: "E4 G#4 B4 F#5", 18: "E4 G#4 B4 E5", 19: "F#4 B4 D#5 F#5"}
    for v in range(4):
        N = [(t(b) + .02 * v, (s.b * 4 if b != 11 else s.b * 2) * .98, q.split()[v], "う" if b < 12 else "あ", "0") for b, q in CV.items()]
        for k in (0, 1): s.T["choir"] = s.T.get("choir", 0) + pan(T.sing(N, TOT, "soft", seed=20 + v * 2 + k, glide=.09, formant=(1.0, 1.1)[k])[:s.n], (-.9, -.35, .35, .9)[v] * (1 - .25 * k), 1)
    # 19 ざわめき: 歌を粒にして、街の人の声にする。「えー!?」
    v = V["lead"]; m = grain(v[int(4 * SR):int(20 * SR)], 4.4, .16, 60, (-7, -4, -2, 0, 3), 1, 3, .5); P("crowd", eq(m, bp(280, 3400)) * np.interp(np.arange(len(m)) / SR, [0, .3, 3.2, 4.3], [0, 1, .8, 0])[:, None].astype(F), t(0) - .05, -4)
    for k, (p, q) in enumerate((("A4", -.8), ("C#5", .8), ("E5", -.4), ("F#4", .4), ("B4", 0), ("G4", .6))): P("crowd", pan(T.sing([(.1, .42, p, "え", "/U")], .8, ("clear", "cute", "cool")[k % 3], seed=30 + k, formant=1.0 + .05 * (k - 2)), q), t(15, 10) - .1 + .012 * k, 6)
    # 20 夜の空気（海の太鼓を、ゆっくり）  21 ラジオの雑音
    a = semi(smp("OceanDrum_Sus_1_Mid"), -9); a = np.tile(a, (int(s.n / len(a)) + 2, 1))[:s.n]; s.T["air"] = eq(a, hp(180), lp(3800)) * .5; h = eq(cut(smp("vinyl_hiss"), 3.6, 60), bp(500, 4200)); P("hiss", h, t(0), 0)
# ==================== 混ぜる（手前・まん中・奥） ====================
def mixdown(V, out, log=print):
    t = s.t; Z = np.zeros((s.n, 2), F); X = {k: pad(st(v), s.n) for k, v in s.T.items()}; X.update({k: pad(st(v), s.n) for k, v in V.items()})
    def lv(x, L_): l = lufs(x); return x * dB(L_ - l) if l > -69 else x
    kt = sorted(KT); K4 = [q for q in kt if q > t(12) - .01]
    LV = dict(kick=-18.5, boom=-18, snare=-20.5, rim=-27, tick=-30, hat=-32, ohat=-28.5, shut=-26.5, drop=-19, sub=-21, beast=-25, stab=-24.5, glass=-29, bow=-31, moon=-26, upr=-22.5, choir=-28.5, chop=-18.5, crowd=-28, air=-40, hiss=-33, rev=-27)
    FX = {"kick": lambda x: x, "boom": lambda x: clip(x, 3, .7) + eq(clip(x, 20, .5, asym=.1), bp(170, 1300)) * .16, "snare": lambda x: x, "rim": lambda x: tin(x, .25, 1.6, .1)[:s.n], "shut": lambda x: x + hall(x, .7, 4, 700, 9000)[:s.n] * .12, "sub": lambda x: s.duck(eq(x, lp(420)) + eq(clip(x, 18, .5, asym=.12), bp(160, 1100)) * .13, kt, .96, .035, .075), "beast": lambda x: s.duck(x, kt, .85, .03, .09),
          "stab": lambda x: s.duck(x, K4, .35, .02, .1), "glass": lambda x: s.duck(far(warp(x, 7, .4, 1), .55, 2.8)[:s.n], K4, .55, .02, .2), "bow": lambda x: s.duck(far(x, .75, 3.2, 8)[:s.n], K4, .6, .02, .22), "moon": lambda x: x * .8 + shimmer(x, 2.4, 12, .5, pre=12)[:s.n] * .3, "upr": lambda x: (lambda y: y * .8 + hall(y, 1.6, 14, 260, 5200)[:s.n] * .3)(eq(clip(warp(x, 9, .55, 2.4), 4, .9), hp(150), lp(6200))),
          "choir": lambda x: s.duck(far(eq(x, hp(240)), .6, 3.0)[:s.n], K4, .5, .02, .2), "chop": lambda x: s.duck(x, K4, .25, .01, .08) + hall(x, 1.2, 10, 500)[:s.n] * .16, "crowd": lambda x: far(x, .35, 1.2)[:s.n], "air": lambda x: s.duck(x, K4, .7, .02, .25), "rev": lambda x: far(x, .3, 1.6)[:s.n], "tick": lambda x: x + tin(x, .4, 1, .08)[:s.n] * .3}
    M = {}
    for k, x in X.items():
        if k in V: continue
        y = FX.get(k, lambda x: x)(x); M[k] = lv(pad(y, s.n), LV.get(k, -26))
    # 歌
    a, z = t(12) - .5 * s.b * 1.2, t(15, 12); inhook = s.ramp([(0, -60), (a - .02, -60), (a, 0), (z, 0), (z + .05, -60)]); bl = s.ramp([(0, -60), (t(16) - .1, -60), (t(16), 0), (t(20), 0), (t(20) + .1, -60)])
    ld = lv(st(vox(V["lead"])), -12.3); rd = lv(ott(clip(crush(eq(V["radio"], bp(420, 3300, 3)), 9, 14700), 9, .5), .5), -16)
    sd = {k: lv(eq(st(vox(V[k], 4, .4)), hp(220), hs(5000, 1.5)), -18) for k in ("dl", "dr")}; dbl = pan(sd["dl"], -.92) + pan(sd["dr"], .92); lo_ = lv(eq(ott(clip(V["low"], 8, .6), .5), hp(110), lp(3600)), -18); wh = lv(eq(V["wh"], hp(1400)), -18); hb = lv(eq(st(vox(V["hb"], 2, .3)), hp(230)), -18)
    vo = ld + rd + dbl * dB(-9) * (inhook + bl * .8) + dbl * dB(-17) + lo_ * dB(-9.5) * inhook + wh * dB(-11) + pan(hb, 0, 1) * dB(-8.5)
    vo += hall(ld + hb * .4, 1.5, 28, 350, 7500)[:s.n] * (.045 + .05 * bl + .05 * s.ramp([(0, -60), (t(8), 0), (t(11, 8), 0), (t(11, 8) + .02, -60)])) + tin(ld, 1.0, 2.0, .12)[:s.n] * .035
    # 歌が鳴っている間だけ、言葉の帯を、ほかの音がゆずる
    e = envf(vo, 5, 140); e = np.clip((20 * np.log10(e + 1e-6) + 34) / 14, 0, 1); mus = sum(M[k] for k in M if k not in ("kick", "boom", "snare", "sub", "drop")); mid = eq(mus, bp(750, 5200, 1)); mus = mus - mid * (1 - dB(-4.5 * e))[:, None].astype(F)
    drm = clip(M["kick"] + M["snare"] * 1.0 + M["boom"], 1.5, .5); low = M["sub"]; wd = eq(mus, hp(500)); wd = pan(warp(wd, 5, .31, .6, 11)[:s.n] if False else pad(warp(wd, 5, .31, .6, 11), s.n), 0, 1.5) * np.array([1, -1], F); mus = mus + wd * .28; mx = drm + low + M["drop"] + mus
    # 切って編集: 11小節めの後ろは声だけ・15小節めの「言っちゃった」・23小節めで、テープが止まる
    g = s.ramp([(0, 0), (t(11, 8) - .003, 0), (t(11, 8) + .012, -70), (t(12) - .004, -70), (t(12) - .001, 0), (s.n / SR, 0)]); mx = mx * g
    i, j = int(t(23, 9.2) * SR), int(t(23, 15) * SR); q = glide(mx[i - int(.35 * SR):i], 1.0, .12, .8); mx[i:] *= 0; q = fade(q, .5, 60); mx[i:i + len(q)] += q[:s.n - i] * .8; P_ = cut(K["shut"], .19, 40); i = int(t(23, 14) * SR); mx[i:i + len(P_)] += lv(P_, -20)[:s.n - i]
    [log(f"  歌−伴奏 {a}-{z}小節 {lufs(vo[int(t(a) * SR):int(t(z) * SR)]) - lufs(mx[int(t(a) * SR):int(t(z) * SR)]):.1f}dB") for a, z in ((0, 2), (2, 6), (8, 11), (12, 15), (16, 20))]
    mx = mx * s.ramp([(0, 0), (t(20) - .01, 0), (t(20), 2.4), (t(24), 2.4)])
    y = mx + vo; n = int((t(24) + .9) * SR); y = fade(y[:n], 1, 200); y = master(y, -13.5, tone=(ls(70, -1.6), pk(260, 1.2, .8), hs(3600, 1.8), hs(9500, 2.4)), log=log); sf.write(out, y, SR, subtype="PCM_24"); return y, M, vo
if __name__ == "__main__" and "mix" in sys.argv:
    import time; t0 = time.time(); V = voices(); band(V); extra(V); print("音の種類", len(s.T) + 5, "作るのに", round(time.time() - t0), "秒"); o = sys.argv[sys.argv.index("mix") + 1]; y, M, vo = mixdown(V, o); print("長さ", round(len(y) / SR, 1), "秒", round(time.time() - t0), "秒")
    np.save(W + "/lev.npy", {k: lufs(v) for k, v in M.items()}, allow_pickle=True)
def ablate(M, vo, a, z, names=None):
    """1つずつ抜いて、点の変わり方を見る（場面 a〜z 小節）"""
    sys.path.insert(0, "/home/claude/wt-mix/tools/prosound"); from score import score
    i, j = int(s.t(a) * SR), int(s.t(z) * SR); S_ = sum(M[k][i:j] for k in M) + vo[i:j]; f = lambda y: score(master(y, log=lambda *k: None, tone=(ls(70, -1.6), pk(260, 1.2, .8), hs(3600, 1.8), hs(9500, 2.4))), SR); b = f(S_); print(f"{a}-{z} そのまま PQ {b['PQ']:.2f} CE {b['CE']:.2f}")
    for k in names or M:
        if lufs(M[k][i:j]) < -50: continue
        d = f(S_ - M[k][i:j]); print(f"  {k:6s}なし PQ {d['PQ'] - b['PQ']:+.2f} CE {d['CE'] - b['CE']:+.2f}")
if __name__ == "__main__" and "abl" in sys.argv:
    V = voices(); band(V); extra(V); y, M, vo = mixdown(V, "/tmp/neo1/x.flac", log=lambda *k: None); q = sys.argv[sys.argv.index("abl") + 1:]
    for r_ in q: a, z = [float(v) for v in r_.split("-")]; ablate(M, vo, a, z)
