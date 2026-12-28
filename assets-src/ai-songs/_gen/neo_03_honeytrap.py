#!/usr/bin/env python3
# neo-03「ハニートラップ」（仮・一から作り直し）— 重音テト。106・ト短調（さいごだけ、ト長調）
# 2026-12-29 2:51「全部一から作り直しましょう。多分、既存の物に引っ張られすぎてる。」 2:54「深みが欲しいから、音源20種類ぐらい使うようにして。」
# 物語: 森の奥の、お菓子の家。魔女が、台所でのろいのお菓子を作る。ひとくち食べたら、もう、わたしのもの。なのに、きみは「半分こ」って言って、くれた。断れなくて、食べちゃった。
#   だますつもりが、だまされて。落ちたのは、だあれ。わたしでした
# 作り方: 「罠」から作る。聞く人を、だます編曲。来るはずの1拍めが来ない・急に床がぬける・終わると思ったら、明るい調で「わたしでした」と終わる
#   太鼓は、台所の音（木のさじ・なべ・砂糖つぼ・オーブンの戸・スプーン）で作る。リズムは、3・3・2 の、腰でとるリズム
#   「つもり」の節は、いつも同じ（レ・ド・シ♭・ラ）。その前の言葉だけが、1段ずつ上がっていく（だます→食べる→帰す）
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools/neo"))
from voice import *
import neo
class House(Song):
    """0〜1小節＝家の外、t(1, 16+q)＝戸が開いたあとの1小節、2小節めからは、1小節あとへずらす"""
    def t(s, bar, step=0.0): return super().t(bar + (1 if bar >= 2 else 0), step)
BPM = 106; W = "/tmp/neo3"; os.makedirs(W, exist_ok=True); s = House(BPM, 24, tail=2.6); q16 = s.b / 4; T = Teto(); R = np.random.default_rng(3); TOT = s.n / SR
N_ = lambda n: float(n2m(n) if isinstance(n, str) else n)
t_ = lambda sec: np.arange(int(sec * SR)) / SR
osc = lambda f, ph=0.0: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, np.shape(f))) / SR + ph)
K = {}
def sound(f): K[f.__name__] = f(); return f
@sound
def pot():       # 1 大なべの底（低い太鼓）: 枠太鼓＋計算の低い胴
    t = t_(.34); f = 49 + 105 * np.exp(-t / .012) + 26 * np.exp(-t / .05); b = osc(f) * np.exp(-np.maximum(0, t - .05) / .11); a = eq(cut(semi(smp("HDrumL_HitMuted_v3_rr2"), -3), .14, 80), lp(2400)); h = eq(cut(smp("BrakeDrum1_YarnM_v2_rr1"), .03, 20), hp(900)); return fade(clip(mixn(st(b.astype(F)) * .95, a * .4, h * .12), 6, .55), .2, 35)
@sound
def spoon():     # 2 木のさじで、なべをたたく（スネアのかわり）: 割れ目太鼓＋カホンの皮＋短い雑音
    a = eq(cut(semi(smp("LogDrumHi_MedM_v3"), 7), .07, 45), pk(700, -5, 1)); b = eq(cut(smp("Cajon_hit3_f_rr1"), .11, 70), hp(300)); n = eq(st(R.standard_normal(int(.08 * SR)).astype(F)), bp(1800, 9000)) * np.exp(-t_(.08) / .02)[:, None].astype(F); return fade(cut(tin(clip(punch(mixn(a * .5, b * .9, n * .17), 5, -2), 6, .55), .24, 1.5, .1), .16, 60), .2, 20)
@sound
def click():     # 3 まな板: 拍子木の頭だけ
    return fade(eq(cut(semi(smp("Woodblock"), 7), .05, 30), hp(1300, 3), pk(4200, 3, 1)), .2, 12)
SG = [fade(eq(cut(smp(n), .07, 45), hp(4200, 3)), .3, 14) for n in ("Mid_ShakerDouble_Down_rr1", "Mid_ShakerDouble_Up_rr1", "Mid_ShakerDouble_Down_rr2", "Mid_ShakerDouble_Up_rr2")]; K["sugar"] = SG[0]      # 4 砂糖つぼ
@sound
def glassy():    # 5 スプーンでグラスを「チン」
    t = t_(.5); f = hz(86); g = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / d) for a, r, d in ((.7, 1, .16), (.35, 2.32, .09), (.2, 4.25, .05), (.1, 6.63, .025))); return mixn(st(g.astype(F)) * .8, eq(cut(smp("Fing_Cymb"), .03, 20), hp(5000)) * .14)
@sound
def door():      # 6 オーブンの戸: 重い「ガコン」
    a = cut(semi(smp("perc_door"), -3), .5, 250); b = eq(cut(semi(smp("Anvil_Hit2_v2"), -14), .5, 300), hp(200)); return fade(clip(mixn(a * .9, b * .2), 4, .7), .5, 120)
@sound
def whip():      # 7 泡立て器: シェイカーを、早くこする
    return fade(eq(semi(smp("Cabasa1_Rub_v1_rr1"), 5), hp(3000)), 4, 30)
@sound
def chain():     # 8 鈴のついた鍵
    return fade(eq(cut(semi(smp("sleighbell2_hit_2"), 4), .22, 150), hp(3800, 3)), .5, 40)
def pick(n, v=1.0, sec=.62):      # 9 ストラムスティック（3本弦の、細長いギター）。指ではじいて、すぐ止める
    x = rec("Strumstick/Finger", N_(n), 70, 700); return fade(eq(clip(punch(cut(x, sec, 260), 5), 3, .8), hp(150), pk(500, -2, .8), pk(2800, 3.5, .8), hs(6000, 2.5)), .3, 160) * v
def psal(n, v=1.0, sec=.6): return fade(eq(cut(rec("Psaltery, Bowed and Plucked/Pluck", N_(n), 180, 1200), sec, 300), hp(220)), .3, 90) * v      # 10 プサルテリー（鉄の弦の箱）を、はじく
def bow(n, sec): x = rec("Psaltery, Bowed and Plucked/LongBow", N_(n), 180, 1200); L_ = int(sec * SR); o = int(.12 * SR); y = x[o:]; return fade((np.tile(y, (L_ // len(y) + 2, 1)))[:L_], 70, 180)      # 11 プサルテリーを、弓でこする（あやしい声のような音）
def bassn(n0, sec, n1=None, dr=9):      # 12 はちみつの低音: とろっと、すべる
    t = t_(sec); a, b = N_(n0), N_(n1 if n1 is not None else n0); m = a + (b - a) * np.clip((t - sec * .45) / .07, 0, 1); f = hz(m) * (1 + .5 * np.exp(-t / .01)); x = osc(f) + .35 * osc(f * 2, .4) * np.exp(-t / .12); y = clip(st(x.astype(F)) * .8, dr, .8, asym=.12); y = y * .8 + eq(clip(y, 14, .5, asym=.12), bp(180, 1400)) * .22; return fade(y, 3, 22)
def tine(ch, sec, a=.5, z=60, br=1.0):      # 13 あめ細工の鍵盤: 頭だけ光る、やわらかい音
    n = int(sec * SR); u = np.arange(n) / SR; o = np.zeros((n, 2), F)
    for i, c in enumerate(ch): f = hz(N_(c)); y = np.sin(2 * np.pi * f * u + 1.5 * br * np.exp(-u / .2) * np.sin(2 * np.pi * f * u) + .45 * br * np.exp(-u / .03) * np.sin(2 * np.pi * f * 7 * u)) * np.exp(-u / .7); o += pan(st(y.astype(F)), (-.85, .35, -.35, .85)[i % 4]) * .3
    return fade(o, a, z)
def spark(n, sec=.4): t = t_(sec); f = hz(N_(n)); g = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / d) for a, r, d in ((.6, 1, .13), (.25, 2.01, .07), (.14, 3.02, .04), (.08, 5.9, .02))); return st(g.astype(F))      # 14 魔法の光
if __name__ == "__main__" and "kit" in sys.argv: look({**K, "pick": pick("G3"), "psal": psal("D5"), "bow": bow("G4", 1.0), "bass": bassn("G1", .4), "tine": tine(("Bb3", "D4", "F4", "A4"), .5), "spark": spark("G6")})
# ==================== 歌 ====================
def L(bar, items, late=0.0): return [(s.t(bar, a) + late, d * q16 * .97, N_(p), w, (f[0] if f else "")) for a, d, p, w, *f in items]
VERSE = L(2, [(0, 1, "G4", "も"), (1, 1, "G4", "り"), (2, 1, "G4", "の"), (3, 1, "Bb4", "お"), (4, 1, "Bb4", "く"), (5, 2.4, "A4", "の"), (8, 1, "G4", "お"), (9, 1, "G4", "か"), (10, 1, "G4", "し"), (11, 1.8, "A4", "の"), (13, 1, "Bb4", "い"), (14, 1.9, "D5", "え", "\\")]) \
      + L(3, [(0, 1, "D5", "お"), (1, 1, "D5", "さ"), (2, 1, "D5", "と"), (3, 1, "C5", "お"), (4, 1, "C5", "ひ"), (5, 1, "C5", "と"), (6, 1, "C5", "さ"), (7, 1, "Bb4", "じ"), (8, 1, "Bb4", "の"), (9, 1, "Bb4", "ろ"), (10, 1, "Bb4", "い"), (11, 1, "A4", "お"), (12, 1, "A4", "ふ"), (13, 1, "Ab4", "た"), (14, 1.9, "G4", "つ")]) \
      + L(4, [(0, 1, "G4", "こ"), (1, 1, "Bb4", "と"), (2, 1, "G4", "こ"), (3, 1, "Bb4", "と"), (4, 1, "G4", "に"), (5, 1, "G4", "こ"), (6, 1, "A4", "ん"), (7, 2.6, "Bb4", "で"), (11, 1, "D5", "は"), (12, 1.6, "Eb5", "い"), (14, 1, "D5", "ど"), (15, 1, "D5", "お")]) \
      + L(5, [(0, 2, "G5", "ぞ", "\\"), (3, 1, "Bb4", "ひ"), (4, 1, "Bb4", "と"), (5, 1, "Bb4", "く"), (6, 1, "Bb4", "ち"), (7, 1, "A4", "た"), (8, 1, "A4", "べ"), (9, 1, "A4", "た"), (10, 1.8, "A4", "ら"), (12, 1, "G4", "わ"), (13, 1, "G4", "た"), (14, 1, "F#4", "し"), (15, 1, "F#4", "の")]) \
      + L(6, [(0, 1, "G4", "も"), (1, 2, "D4", "の", "\\"), (4, 1, "G4", "な"), (5, 1, "A4", "の"), (6, 1, "Bb4", "に"), (7, 1, "D5", "き"), (8, 1, "D5", "み"), (9, 1.6, "C5", "わ"), (11, 1, "D5", "は"), (12, 1, "D5", "ん"), (13, 1, "Eb5", "ぶ"), (14, 1, "D5", "ん"), (15, 1, "C5", "こっ")]) \
      + L(7, [(0, 2.4, "Bb4", "て", "\\"), (4, 1, "G4", "こ"), (5, 1, "G4", "と"), (6, 1, "A4", "わ"), (7, 1, "A4", "れ"), (8, 1, "Bb4", "な"), (9, 1, "Bb4", "く"), (10, 1.8, "C5", "て"), (12, 1, "D5", "た"), (13, 1, "D5", "べ"), (14, 1.6, "Eb5", "ちゃっ")])
PRE = L(8, [(0, 1.8, "D5", "た", "\\"), (4, 1, "G4", "じゅ"), (5, 1, "G4", "も"), (6, 1, "G4", "ん"), (7, 1, "Bb4", "ま"), (8, 1, "Bb4", "ち"), (9, 1, "Bb4", "が"), (10, 1, "Ab4", "え"), (11, 1.6, "G4", "た"), (13, 1, "Bb4", "ま"), (14, 1, "Bb4", "ほ"), (15, 1, "Bb4", "お")]) \
    + L(9, [(0, 1.4, "D5", "しっ"), (2, 1, "Eb5", "ぱ"), (3, 2.6, "Eb5", "い", "\\"), (8, 1, "D5", "き"), (9, 1, "D5", "み"), (10, 1.8, "Eb5", "が"), (12, 1, "F#5", "ひ"), (13, 1, "G5", "か"), (14, 1.8, "D5", "る", "\\")])
TS = [(6, 1.9, "D5", "つ"), (8, .95, "C5", "も"), (9, 1.9, "Bb4", "り"), (11, 2.2, "A4")]
HOOK = L(10, [(0, 1.9, "G4", "だ"), (2, .95, "A4", "ま"), (3, 2.6, "Bb4", "す"), *TS[:3], (*TS[3], "が"), (14, 1, "D5", "だ"), (15, 1, "D5", "ま")]) \
     + L(11, [(0, 1.9, "C5", "さ"), (2, 2, "A4", "れ"), (4, 5, "G4", "て", "~")]) \
     + L(12, [(0, 1.9, "A4", "た"), (2, .95, "Bb4", "べ"), (3, 2.6, "C5", "る"), *TS[:3], (*TS[3], "が"), (14, 1, "D5", "み"), (15, 1, "D5", "と")]) \
     + L(13, [(0, 1.6, "Eb5", "れ"), (2, 1.6, "D5", "ちゃっ"), (4, 5, "F#5", "て", "/")]) \
     + L(14, [(0, 1.9, "Bb4", "か"), (2, .95, "C5", "え"), (3, 2.6, "D5", "す"), *TS[:3], (*TS[3], "わ"), (14, 1, "F5", "も"), (15, 1, "F5", "お")]) \
     + L(15, [(0, 1.9, "G5", "な", "/"), (2, 1.9, "F5", "い"), (4, 5, "D5", "の", "~")]) \
     + L(16, [(0, 1, "D5", "あ"), (1, 1.9, "G5", "ま"), (3, 1.4, "Eb5", "い", "\\"), (5, 1, "D5", "あ"), (6, 1.9, "G5", "ま"), (8, 1.4, "Eb5", "い", "\\"), (10, 1, "C5", "わ"), (11, 1, "D5", "な"), (12, 1.8, "Eb5", "の"), (14, 1, "D5", "な"), (15, 1, "C5", "か")]) \
     + L(17, [(0, 1, "A4", "お"), (1, 1, "A4", "ち"), (2, 1, "Bb4", "た"), (3, 1, "C5", "の"), (4, 2.4, "D5", "わ"), (8, 1.9, "F#5", "だ"), (10, 1.9, "G5", "あ"), (12, 3, "D5", "れ", "\\")]) \
     + L(18, [(4, 1, "G4", "わ"), (5, 1, "G4", "た"), (6, 2, "B4", "し"), (10, 1, "D5", "で"), (11, 1, "D5", "し"), (12, 2.6, "G5", "た", "\\")])
CB = {10: "G Bb D F A", 11: "D F# A C Eb", 12: "Eb G Bb D", 13: "D F# A C", 14: "C Eb G Bb D", 15: "F A C Eb G", 16: "Eb G Bb D", 17: "D F# A C", 18: "G B D"}
NN_ = lambda c: (neo.NN[c[0]] + {"#": 1, "b": -1}.get(c[1:], 0)) % 12
def under(N):
    o = []; pv = None
    for a, d, p, w, f in N:
        b = int((a - s.head) / (4 * s.b) + 1e-3) - 1; P_ = {NN_(c) for c in CB[b].split()}; q = min((x for x in range(3, 10) if round(p - x) % 12 in P_), key=lambda x: abs(x - 4.5) + (.3 * abs(p - x - pv) if pv else 0)); pv = p - q; o.append((a, d, pv, w, ""))
    return o
def voices(show=False):
    V = {}; g = lambda N, seed=1, kind="clear", **o: st(T.sing(N, TOT, kind, seed=seed, **o)); A = VERSE + PRE + HOOK
    V["lead"] = g(A, 2); V["dl"] = g(HOOK, 3, glide=.06); V["dr"] = g(HOOK, 4, glide=.035); V["wh"] = g(VERSE + PRE, 5, "soft", mode="whisper"); V["hs"] = g(under([n for n in HOOK if n[0] > s.t(12) - .3]), 6)
    V["pot"] = g([(a, d, p - 12, w, "0") for a, d, p, w, _ in PRE[1:-6]], 7, mode="robot", formant=.8)      # 大なべの声
    if show: b = lambda a, z: words(V["lead"], s.t(a) - .3, s.t(z)); print("声だけ:", b(2, 4), "|", b(4, 6.2), "|", b(6.2, 8.2), "|", b(8.2, 10), "|", b(10, 12), "|", b(12, 14), "|", b(14, 16), "|", b(16, 18), "|", b(18, 19.2))
    return V

# ==================== 伴奏 ====================
KT = []      # 大なべが鳴る時刻（はちみつの低音を、よけさせる）
CH = {8: ("Ab3", "C4", "Eb4", "G4"), 9: ("C4", "Eb4", "G4", "Bb4")}
def kick(b, q, g=0.0): s.put("pot", K["pot"], s.t(b, q), g); KT.append(s.t(b, q))
def honey(b, q, d, n0, n1=None, g=0.0, dr=9): s.put("honey", bassn(n0, d * q16, n1, dr), s.t(b, q), g)
def riff(b, notes, g=0.0, both=True):      # ストラムスティックの、降りてくる節。左右で、わずかにちがう弾き方
    for q, n, *v in notes:
        a = v[0] if v else 0; s.put("pick", pick(n), s.t(b, q) + R.normal(0, .003), g + a, -.8)
        if both: s.put("pick", semi(pick(N_(n), 1, .55), .06), s.t(b, q) + .011 + R.normal(0, .003), g + a - 2, .85)
def chop(n, w="あ", d=1.0, v=0.0):      # 歌声を切って、節を弾く楽器にする
    x = CP[w]; y = semi(x, N_(n) - 67); y = fade(y[:int((d * q16 + .03) * SR)], 2, 26); return y * dB(v)
CP = {}
def chops():
    for w in ("だ", "ま", "あ", "れ"): x = st(T.sing([(.1, .42, "G4", w, "0")], .8, "cute", seed=21)); i = int(.1 * SR) - int(.012 * SR); CP[w] = ott(norm(x[i:i + int(.46 * SR)]), .5)
DOWN = [(0, "Bb3"), (3, "A3"), (6, "Ab3"), (8, "G3", -3), (11, "F#3"), (14, "G3", -2)]      # 魔女の足音: 半音ずつ、降りてくる
def band(V):
    KT.clear(); chops(); t = s.t; P = lambda *a, **k: s.put(*a, **k)
    knock = tin(clip(mixn(cut(smp("Cajon_hit1_f_rr1"), .2, 120), eq(cut(semi(smp("Woodblock"), -9), .1, 60), hp(300)) * .5), 4, .7), .25, 3, .2)
    rat = smp("Ratchet2_Slow_rr1"); dbk = [norm(eq(cut(smp(f"Darbuka_{i}_hit_vl{v_}_rr1"), .16, 110), hp(1200, 3), pk(3600, 3, .8))) for i, v_ in ((4, 1), (3, 1), (4, 2), (5, 1))]
    crank = fade(eq(rat, hp(900)), 5, 60); mark = eq(smp("windchimes_slowDesc1"), hp(2500)); cow = eq(cut(semi(smp("Cowbell1_Muted_v2_rr1"), 3), .14, 70), hp(500)); clv = eq(cut(smp("Claves1_Hit_v2_rr1"), .1, 50), hp(900))
    def mb(n, sec=.9):
        u = t_(sec); f = hz(N_(n) + 12); g_ = sum(a_ * np.sin(2 * np.pi * f * r_ * u) * np.exp(-u / d_) for a_, r_, d_ in ((.7, 1, .3), (.3, 2.32, .14), (.16, 4.25, .06), (.08, 6.63, .025))); return fade(mixn(st(g_.astype(F)) * .8, eq(cut(smp("Fing_Cymb"), .02, 14), hp(5000)) * .1), .3, 120)
    gr = {k: smp(n_)[int(2 * SR):int(8.5 * SR)] for k, n_ in ((1181.3, "glass4_D5_Slow_2"), (961.9, "glass3_A#4_Slow_1"))}
    def rim(n, sec, v=0.0): f = hz(N_(n)); k = min(gr, key=lambda q: abs(np.log2(q / f))); return fade(eq(spd(gr[k], f / k)[:int(sec * SR)], hp(300)), 420, 700) * dB(v)
    A = st(T.sing([(.05, 3.2, "G4", "あ", "0")], 3.5, "soft", seed=31))[int(.35 * SR):int(3.0 * SR)]
    def choir(ch, sec, g=-6):      # いちばん奥の、うすい声の重なり
        o = 0
        for i, n in enumerate(ch): y = semi(A, N_(n) - 67); L_ = int(sec * SR); y = np.tile(np.vstack([y, y[::-1]]), (L_ // (2 * len(y)) + 1, 1))[:L_]; o = o + pan(y, (-.8, .7, -.3, .4)[i % 4])
        return fade(o, 160, 420) * dB(g)
    def drop(T_, stop=16, var=0):      # サビの終わりの、声と台所の、いちばんにぎやかな1小節
        on = lambda L_: [e for e in L_ if e[0] < stop]
        for q, in on([(0,), (4,), (8,), (12,)]): P("pot", K["pot"], T_(q)); KT.append(T_(q))
        for q, v in on([(3, -2), (6, 0), (11, -2), (14, 0)]): P("spoon", K["spoon"], T_(q), v); P("clv", clv, T_(q), v - 5, .4); P("cow", cow, T_(q), v - 3, -.35)
        for q, d, n0, n1 in on([(1, 2.8, "G1", None), (5, 2.7, "G1", None), (9, 2.6, "D1" if var else "Bb1", None), (13, 2.8, "G1", "D1")]): P("honey", bassn(n0, d * q16, n1), T_(q))
        [P("sugar", SG[i % 4], T_(i), (-2, -8, -3, -8)[i % 4], .6) for i in range(stop)]; [P("darb", dbk[k], T_(q), v, p) for q, k, v, p in on([(2, 1, -5, -.6), (5, 2, -6, .6), (7, 1, -4, -.6), (10, 3, -5, .6), (13, 1, -7, -.6), (15, 2, -3, .6)])]
        for q, n, *v in on(DOWN if not var else [(0, "G3"), (3, "Bb3"), (6, "D4"), (8, "C4", -3), (10, "F#3")]): P("pick", pick(n), T_(q), -1 + (v[0] if v else 0), -.8); P("pick", semi(pick(N_(n), 1, .55), .06), T_(q) + .011, -2 + (v[0] if v else 0), .85)
        for i, (q, n, w, d) in enumerate(on([(0, "G5", "だ", .8), (1.5, "G5", "だ", .8), (3, "Bb5", "ま", 1), (4.5, "A5", "あ", 1.5), (6, "G5", "れ", 1.4), (8, "F#5", "だ", .8), (9.5, "G5", "あ", 1), (11, "D5", "れ", 2.4)])): P("chop", chop(n, w, d), T_(q), 0, (-.4, .4)[i % 2]); P("chop", chop(N_(n) - 12, w, d), T_(q), -7, (.85, -.85)[i % 2])
        [P("tine", tine(("Bb3", "D4", "F4", "A4"), 1.8 * q16, 1, 40, 1.5), T_(q), v) for q, v in on([(0, 0), (3, -2), (6, -2), (11, -2), (14, -3)])]
    # ---- 前奏（3小節）: 家の外。中から、にぎやかな音が、もれて聞こえる（mixdown で、さいごの1小節の音をこもらせて置く）。コン、コン、コン。「はあい」。戸が開くと、音が前に出る
    for i, q in enumerate((0, 3, 6)): P("knock", knock, t(1, q), (-2, -1, 0)[i], (-.12, 0, .12)[i])
    P("crank", crank[:int(2.4 * q16 * SR)], t(1, 11.5), 0, .3); P("chain", K["chain"], t(1, 13), 0, -.3); P("door", K["door"], t(1, 16), 0); drop(lambda q: t(1, 16 + q), 14); [P("psal", psal(n, 1, .6), t(1, 16 + q), v, p) for q, n, v, p in ((0, "D6", 0, .5), (3, "C#6", -2, -.5), (6, "C6", -1, .5), (11, "Bb5", -2, -.5))]
    # ---- 1番（2〜5小節）: 台所のリズム。すき間だらけ
    for b in range(2, 6):
        for q in ((0, 7) if b % 2 == 0 else (0, 6, 10)): kick(b, q, 0 if q == 0 else -3)
        [P("spoon", K["spoon"], t(b, q), v) for q, v in ((4, -1), (12, 0))]
        [P("click", K["click"], t(b, q), v, p) for q, v, p in ((3, -2, -.5), (6, -5, .5), (11, -2, .45), (14, -4, -.45))]
        [P("sugar", SG[i % 4], t(b, i) + (.014 if i % 2 else 0), (-1, -9, -5, -8)[i % 4] + R.normal(0, .8), .62) for i in range(16)]
        [P("darb", dbk[k], t(b, q), v, p) for q, k, v, p in ((2, 1, -7, -.6), (5, 2, -9, .5), (9, 1, -6, -.5), (10, 3, -10, .6), (15, 2, -5, -.6))]
        for q, d, n0, n1 in ((2, 3.4, "G1", None), (8, 2, "G1", "Ab1"), (10, 1.6, "Ab1", "G1"), (13, 2.6, "F#1", "G1")): honey(b, q, d, n0, n1, 0 if q != 10 else -1)
        riff(b, DOWN if b % 2 == 0 else [(0, "G3"), (3, "Bb3"), (6, "D4"), (8, "C4", -3), (11, "Ab3"), (14, "F#3", -2)], -1.5)
        [P("glassy", K["glassy"], t(b, q), v, p) for q, v, p in (((10, -4, .75),) if b % 2 == 0 else ((2, -5, -.7), (9, -3, .7)))]
        P("choir", choir((("G3", "D4", "Bb4") if b % 2 == 0 else ("Ab3", "D4", "C5")), 4 * s.b), t(b), -3)
    P("psal", psal("G5", 1, .8), t(3, 14), -3, .4); P("whip", K["whip"], t(3, 12), -6, -.6); P("door", K["door"], t(4, 8), -2); [P("cup", mb(n), t(4, q), -2, .3) for q, n in ((0, "G4"), (1, "Bb4"), (2, "G4"), (3, "Bb4"), (4, "G4"), (5, "D5"))]; P("whip", K["whip"], t(5, 12), -5, .6)
    # ---- 6〜7小節: 「半分こ」。台所の音が止まって、あたたかい灯り
    for b, ch in ((6, ("Eb3", "Bb3", "D4", "G4")), (7, ("C3", "Bb3", "Eb4", "G4"))): [P("tine", tine(ch, d * q16, 1, 90, 1.1), t(b, q), v) for q, d, v in ((0, 5.6, 0), (6, 4.6, -2), (11, 4.6, -1))]; [P("sugar", SG[i % 4], t(b, i * 2), -8, .5) for i in range(8)]; [P("cup", mb(n), t(b, q), v, .4) for q, n, v in (((2, "Bb4", -3), (5, "D5", -4), (9, "G5", -3)) if b == 6 else ((3, "Eb5", -3), (6, "G5", -4), (9, "Bb4", -3)))]
    P("tine", tine(("D3", "A3", "C4", "F#4"), 3.8 * q16, 1, 60), t(7, 12), -1); kick(6, 0, -2); kick(7, 0, -2); honey(6, .9, 9, "Eb1", None, -2, 6); honey(7, .9, 9, "C1", None, -2, 6); honey(7, 12, 3.6, "D1", None, -1, 8)
    [P("rim", rim(n, d * s.b, v), t(b, q), 0, p) for b, q, d, n, v, p in ((2, 0, 7.5, "D6", 0, .7), (4, 0, 7.5, "C6", 0, -.7), (6, 0, 4.4, "G5", 2, .7), (6, 0, 4.4, "D6", 0, -.7), (7, 0, 4.2, "Eb6", 0, .7), (8, 0, 5, "D6", 2, -.7), (10, 6, 6, "A5", -2, .8), (12, 6, 6, "G5", -2, -.8), (14, 6, 6, "Bb5", -2, .8), (18, 4, 6, "D6", 0, -.7))]
    P("choir", choir(("Eb4", "G4", "Bb4", "D5"), 4 * s.b), t(6), 0); P("choir", choir(("C4", "Eb4", "G4", "Bb4"), 4 * s.b), t(7), 0); [P("glassy", K["glassy"], t(b, q), v, .7) for b, q, v in ((6, 14, -2), (7, 2, -6))]; P("mark", mark[:int(2.2 * SR)], t(6), -6, .5)
    # ---- 8〜9小節: のろいが、こわれる。つまずく・巻き戻る・急に静か
    kick(8, 0); P("spoon", K["spoon"], t(8, 4), -1); kick(8, 7, -2); [P("spoon", semi(K["spoon"], i * .7), t(8, 8 + i), -7 + i) for i in range(3)]; [P("click", semi(K["click"], i * 1.0), t(8, 11 + i * .5), -8 + i * .8, (-1) ** i * .5) for i in range(8)]
    P("door", K["door"], t(9, 0), 0); kick(9, 0, 0); honey(8, 1, 5, "Ab1", None, -1); honey(8, 8, 3, "Ab1", "D1", -1); honey(9, 1, 5, "C1", "F#0", 0, 12)
    for b in (8, 9): [P("tine", tine(CH[b], .8 * q16, 1, 12, 1.6), t(b, q), v) for q, v in (((0, 0), (3, -1), (6, -2)) if b == 8 else ((0, 0), (2, -3), (3, -1)))]
    for i, n in enumerate(("Ab5", "G5", "Eb5", "C5", "Ab4", "G4", "Eb4", "C4")): P("psal", psal(n, 1, .5), t(8, 8 + i), -3, (-1) ** i * .6)
    P("choir", choir(("Ab3", "D4", "G4", "Bb4"), 5 * s.b), t(8), 1)
    for i, n in enumerate(("D5", "F#5", "A5", "C6", "Eb6", "F#6", "A6", "D7")): P("spark", spark(n, .5), t(9, 8 + i * .75), -8 + i * .7, (-1) ** i * .7)
    # ---- サビ（10〜17小節）: 1拍めが、来ない。「つもり」で、床がぬける
    for b in range(10, 16):
        odd = b % 2; c = CB[b].split(); r1 = {"G": "G1", "D": "D1", "Eb": "Eb1", "C": "C1", "F": "F1"}[c[0]]; up = {"G": "Bb1", "D": "F#1", "Eb": "G1", "C": "Eb1", "F": "A1"}[c[0]]
        for q in ((6, 10, 13) if not odd else (0, 4, 8, 12)): kick(b, q, 0 if q in (0, 6, 8) else -1.5)
        for q, v in (((9, 0), (12, -1), (14, -4)) if not odd else ((3, -2), (6, 0), (11, -2), (14, 0))): P("spoon", K["spoon"], t(b, q), v); P("clv", clv, t(b, q), v - 5, .4)
        P("door", K["door"], t(b, 6 if not odd else 0), -4)
        for q, d, n0, n1 in (((7, 2.7, r1, None), (11, 1.8, r1, up), (14, 1.9, up, r1)) if not odd else ((1, 2.8, r1, None), (5, 2.7, r1, None), (9, 2.6, up, None), (13, 2.8, r1, None))): honey(b, q, d, n0, n1)
        a = 6 if not odd else 0
        [P("sugar", SG[i % 4], t(b, i) + (.012 if i % 2 else 0), (-2, -8, -3, -8)[i % 4] + R.normal(0, .7), .6) for i in range(a, 16)]
        [P("darb", dbk[k], t(b, q), v, p) for q, k, v, p in ((7, 1, -4, -.6), (8, 2, -8, .6), (10, 1, -6, -.6), (11, 3, -5, .6), (13, 1, -7, -.6), (15, 2, -3, .6)) if q >= a]
        [P("cow", cow, t(b, q), v, -.35) for q, v in ((6, -2), (11, -4), (14, -2)) if q >= a]
        ch = {"G": ("Bb3", "D4", "F4", "A4"), "D": ("A3", "C4", "Eb4", "F#4"), "Eb": ("Bb3", "D4", "Eb4", "G4"), "C": ("Bb3", "Eb4", "G4", "D5"), "F": ("A3", "Eb4", "G4", "C5")}[c[0]]
        for q, d, v in (((6, 2.4, 0), (9, 1.8, -3), (12, 1.6, -2), (14, 1.6, -4)) if not odd else ((0, 2.4, 0), (3, 2.4, -2), (6, 1.8, -3), (11, 1.8, -2), (14, 1.6, -3))): P("tine", tine(ch, d * q16, 1, 40, 1.5), t(b, q), v)
        riff(b, [(q, n - 0) for q, n in (((6, N_(ch[0])), (9, N_(ch[1])), (11, N_(ch[0])), (14, N_(ch[2]) - 12)) if not odd else ((0, N_(ch[1])), (3, N_(ch[0])), (6, N_(ch[2]) - 12), (8, N_(ch[1])), (11, N_(ch[0])), (14, N_(ch[1]) - 12)))], -2)
        P("choir", choir(tuple(N_(n) for n in ch[:3]), 4 * s.b), t(b), -1)
    # 歌のすき間で、切った声が答える（だ・ま・あ・れ）
    ANS = {11: ((8.5, "D5", "だ", .8), (10, "F#5", "ま", .8), (11, "Eb5", "あ", 1.6), (13, "C5", "れ", .9)), 13: ((9.5, "A5", "だ", .7), (10.5, "F#5", "だ", .7), (11.5, "D5", "あ", 1.4), (13, "C5", "れ", 1)), 15: ((9, "C5", "だ", .8), (10, "D5", "ま", .8), (11, "F5", "あ", .9), (12, "A5", "あ", 1.4), (14, "G5", "れ", 1.4))}
    for b, L_ in ANS.items():
        for i, (q, n, w, d) in enumerate(L_): P("chop", chop(n, w, d), t(b, q), 0, (-.35, .35)[i % 2]); P("chop", chop(N_(n) - 12, w, d), t(b, q), -7, (.85, -.85)[i % 2])
    [P("spark", spark(n, .35), t(b, q), -5, p) for b, q, n, p in ((10, 6, "D6", .6), (10, 8, "A5", -.6), (12, 6, "D6", -.6), (12, 8, "G5", .6), (14, 6, "G6", .6), (14, 8, "D6", -.6), (13, 4, "F#6", .7), (15, 4, "Eb6", -.7))]
    [P("glassy", K["glassy"], t(b, q), -4, p) for b, q, p in ((11, 6, .8), (13, 7, -.8), (15, 6, .8))]
    P("bow", bow("D5", 9 * q16), t(12, 6), -7, -.6); P("bow", bow("Eb5", 9 * q16), t(14, 6), -7, .6); P("whip", K["whip"], t(11, 12.5), -4, -.6); P("whip", K["whip"], t(15, 12.5), -4, .6)
    # 16〜17小節: あまい、あまい。だんだん、なにも なくなる
    for q in (0, 6, 12): kick(16, q, 0 if q == 0 else -2)
    [P("spoon", K["spoon"], t(16, q), v) for q, v in ((3, -1), (8, 0))]; honey(16, 1, 4.6, "Eb1", None); honey(16, 7, 4.6, "Eb1", "G1"); [P("sugar", SG[i % 4], t(16, i), (-2, -8, -4, -8)[i % 4], .6) for i in range(16)]
    [P("tine", tine(("Bb3", "D4", "Eb4", "G4"), 1.6 * q16, 1, 40, 1.5), t(16, q), v) for q, v in ((1, 0), (3, -3), (6, 0), (8, -3), (12, -2))]; [P("chop", chop(n, "あ", 1.3), t(16, q), -5, p) for q, n, p in ((1, "D6", -.6), (3, "Bb5", .6), (6, "D6", -.6), (8, "Bb5", .6))]; P("choir", choir(("Bb3", "Eb4", "G4"), 4 * s.b), t(16), 0)
    kick(17, 0); P("door", K["door"], t(17, 0), -2); honey(17, 1, 13, "D1", "D1", 0, 10); P("tine", tine(("A3", "C4", "Eb4", "F#4"), 3 * q16, 1, 80, 1.6), t(17, 0)); P("choir", choir(("A3", "C4", "F#4"), 3.6 * s.b), t(17), 1)
    for i, n in enumerate(("F#5", "Eb5", "D5", "C5", "A4", "F#4", "Eb4", "D4")): P("psal", psal(n, 1, .5), t(17, 7 + i), -4, (-1) ** i * .6)
    # ---- さいご: 明るい調で「わたしでした」。戸が閉まって、鍵がかかる
    [P("tine", tine(ch, d * q16, 1, 200, .9), t(18, q), v) for ch, q, d, v in ((("G3", "B3", "D4", "A4"), 4, 5.5, 0), (("D3", "C4", "F#4", "A4"), 10, 2, -1), (("G3", "B3", "D4", "F#4"), 12, 6, 0))]; [P("psal", psal(n, 1, .9), t(18, q), -2, p) for q, n, p in ((4, "G4", -.3), (6, "B4", .3), (8, "D5", -.3), (10, "F#5", .3), (12, "G5", 0))]
    [P("cup", mb(n, 1.0), t(18, q), 0, p) for q, n, p in ((4, "D4", .4), (12, "G4", -.4), (13, "B4", .4), (14, "D5", -.4), (15, "G5", .4))]; P("glassy", K["glassy"], t(18, 12), 0, .5); P("mark", mark[:int(2.6 * SR)], t(18, 12), -5, -.4); P("choir", choir(("B3", "D4", "G4", "A4"), 5 * s.b), t(18, 4), 0)
    drop(lambda q: t(19, q)); drop(lambda q: t(20, q), 11, 1)
    P("door", semi(K["door"], -2), t(20, 12), 5); KT.append(s.t(20, 12)); P("knock", knock, t(20, 12), 2); P("crank", crank[:int(1.1 * SR)], t(21, 1), -4, .3); P("chain", K["chain"], t(21, 6), 0, -.3); P("glassy", K["glassy"], t(21, 8), -5, .3)
def extra(V):
    """歌の外の、小さな声: 戸の向こうの「はあい」・くすくす笑い・高い所の声"""
    P = s.put; t = s.t; P("hai", T.sing([(t(1, 7.5), 1.2 * q16, "D5", "は", "/"), (t(1, 8.7), 1.6 * q16, "D5", "あ", ""), (t(1, 10.3), 2.6 * q16, "G5", "い", "\\")], TOT, "cute", seed=44), 0)
    P("giggle", T.sing([(t(1, 27.4), .8 * q16, "D5", "う", ""), (t(1, 28.4), .8 * q16, "Bb4", "ふ", ""), (t(1, 29.4), .8 * q16, "A4", "ふ", ""), (t(1, 30.4), 1.3 * q16, "G4", "ふ", "")], TOT, "cute", seed=41), 0, 0, .2)
    P("ooh", T.sing([(t(12, 6), 9 * q16, "G5", "あ", "/"), (t(14, 6), 9 * q16, "D5", "あ", "/"), (t(18, 12), 7 * q16, "B4", "ん", "")], TOT, "soft", seed=43), 0, 0, -.45)
def mixdown(V, out, log=print):
    t = s.t; X = {k: pad(st(v), s.n) for k, v in s.T.items()}
    def lv(x, L_): l = lufs(x); return x * dB(L_ - l) if l > -69 else x
    kt = sorted(KT); D_ = lambda x, a=.5, h=.02, r=.14: s.duck(x, kt, a, h, r); rv = lambda x, a, sec, **k: x + hall(x, sec, **k)[:s.n] * a
    LV = dict(pot=-17.5, honey=-18.5, spoon=-19.5, click=-28, sugar=-31, darb=-27, pick=-23, psal=-25, bow=-31, tine=-23.5, choir=-29, chop=-21, knock=-20, crank=-30, chain=-31, glassy=-29, cup=-27.5, rim=-31, door=-24, whip=-36, mark=-37, spark=-29, clv=-33, cow=-31, giggle=-22, ooh=-27, hai=-14.5)
    FX = {"honey": lambda x: D_(x, .9, .02, .05), "spoon": lambda x: rv(x, .08, .8, lo=600), "click": lambda x: rv(x, .12, .7, lo=600), "darb": lambda x: rv(x, .14, .9, lo=300), "pick": lambda x: D_(rv(tin(x, .12, 1.4, .08)[:s.n], .06, 1.2, lo=500), .3), "psal": lambda x: rv(x, .32, 2.6, lo=600, hi=11000), "bow": lambda x: far(eq(x, lp(6500), pk(3200, -5, 1)), .7, 3.6)[:s.n], "tine": lambda x: D_(rv(ott(x, .3), .16, 1.8, lo=400), .45), "choir": lambda x: D_(far(eq(x, hp(240)), .6, 3.4)[:s.n], .45, .02, .2),
          "chop": lambda x: rv(ott(clip(x / (np.abs(x).max() + 1e-9), 4, .8), .35), .16, 1.6, lo=500, pre=25), "knock": lambda x: rv(x, .3, 2.2, lo=200, pre=8), "crank": lambda x: rv(x, .2, 1.4), "chain": lambda x: rv(x, .35, 2.2, hi=12000), "glassy": lambda x: rv(x, .34, 2.4, lo=900, hi=12000), "cup": lambda x: rv(x, .3, 2.4, lo=900, hi=12000), "rim": lambda x: far(x, .55, 3.6)[:s.n], "door": lambda x: rv(x, .2, 1.6, lo=250), "mark": lambda x: rv(x, .5, 3.2, hi=13000), "spark": lambda x: x * .8 + shimmer(x, 2.2, 12, .35)[:s.n] * .28, "hai": lambda x: rv(st(vox(x[:, 0])), .14, 1.6, pre=20), "giggle": lambda x: rv(st(vox(x[:, 0])), .2, 1.8, pre=30), "ooh": lambda x: far(eq(x, hp(300)), .45, 2.8)[:s.n]}
    M = {k: lv(pad(FX.get(k, lambda x: x)(x), s.n), LV.get(k, -26) + DLV.get(k, 0)) for k, x in X.items()}
    for k, a_, z_, g_ in (("psal", 8, 10, -4), ("tine", 18, 19, 3.5), ("psal", 18, 19, 3.5), ("cup", 18, 19, 3), ("choir", 18, 19, -3), ("pick", 10, 18, 0), ("darb", 10, 18, 2), ("choir", 10, 18, 2.5), ("tine", 10, 18, -1)): i, j = int(t(a_) * SR) - 200, int(t(z_) * SR) - 200; M[k][i:j] *= dB(g_)
    ld = lv(st(vox(V["lead"])), -11.4); sd = {k: lv(eq(st(vox(V[k], 4, .4)), hp(230), hs(5000, 1.5)), -18) for k in ("dl", "dr")}; dbl = pan(sd["dl"], -.92) + pan(sd["dr"], .92); hs_ = lv(eq(st(vox(V["hs"], 2, .3)), hp(230)), -18); wh = lv(eq(st(V["wh"]), hp(1300)), -18); pv = lv(eq(clip(st(V["pot"]) / np.abs(V["pot"]).max(), 8, .7), hp(120), lp(5200)), -19)
    near = s.ramp([(0, 0), (t(6) - .05, 0), (t(6), 3), (t(8) - .05, 3), (t(8), 0), (t(9, 8), 0), (t(9, 9), 5), (t(10) - .02, 5), (t(10), 0), (t(17, 6), 0), (t(17, 8), 5), (s.n / SR, 5)])
    vo = ld + dbl * dB(-6.5) + wh * dB(-12) + hs_ * dB(-7) + rv(pan(pv, 0), .14, 1.4, lo=300) * dB(-3); vo += hall(ld + hs_ * .4, 2.0, 30, 420, 7500)[:s.n] * .075 * near + tin(ld, 1.0, 2.0, .12)[:s.n] * .03
    e = envf(vo, 5, 140); e = np.clip((20 * np.log10(e + 1e-6) + 34) / 14, 0, 1); keep = ("pot", "honey", "spoon", "door", "knock", "chop"); mus = sum(M[k] for k in M if k not in keep); mid = eq(mus, bp(750, 5200, 1)); mus = mus - mid * (1 - dB(-4.0 * e))[:, None].astype(F); wd = pan(pad(warp(eq(mus, hp(500)), 5, .31, .6, 11), s.n), 0, 1.5) * np.array([1, -1], F); mus = mus + wd * .2
    mx = clip(M["pot"] + M["spoon"], 1.5, .5) + M["honey"] + M["door"] + M["knock"] + M["chop"] + mus
    L_ = int(4 * s.b * SR); i = int(t(19) * SR); one = (mx + 0)[i:i + L_]; ins = np.concatenate([one, one]); u = np.arange(len(ins)) / SR; op = (t(1, 12) - s.head); f = np.where(u < op, 330 + 60 * np.sin(2 * np.pi * u * .4), 330 * (16000 / 330) ** np.clip((u - op) / (4 * q16), 0, 1) ** 1.6); ins = sweep(sweep(ins, f, "lp", .8), f, "lp", .7); ins = ins * dB(np.interp(u, [0, op, op + 4 * q16], [5.5, 5.5, 0]))[:, None].astype(F); ins = ins + hall(eq(ins, lp(900)), 1.4, 10, 120, 2000)[:len(ins)] * .18; h_ = int(s.head * SR); mx[h_:h_ + len(ins)] += fade(ins, 300, 3)      # 家の外: 中の音楽が、壁ごしに聞こえる。戸が開くと、高い音まで一気に
    i, j = int(t(17, 6) * SR), int(t(18) * SR); mx[i:j] = fade(glide(mx[i:j + 4], 1.0, .35, 1.5)[:j - i], 0, 25)      # わなに、落ちていく
    g = s.ramp([(0, 0), (t(8, 14.9), 0), (t(8, 15), -34), (t(9) - .004, -34), (t(9), 0), (t(9, 5), 0), (t(9, 5.4), -30), (t(9, 7.9), -30), (t(9, 8), 0), (t(9, 14), 0), (t(9, 14.4), -60), (t(10) - .004, -60), (t(10), 0), (t(19) - .02, 0), (t(19), 2.5), (s.n / SR, 2.5)]) * s.ramp([(0, 0), (t(1, 16) - .02, 0), (t(1, 16), 2.5), (t(2) - .02, 2.5), (t(2), 0), (s.n / SR, 0)]); mx = mx * g
    [log(f"  歌−伴奏 {a_}-{z_}小節 {lufs(vo[int(t(a_) * SR):int(t(z_) * SR)]) - lufs(mx[int(t(a_) * SR):int(t(z_) * SR)]):.1f}dB") for a_, z_ in ((0, 1), (2, 6), (6, 8), (8, 10), (10, 14), (14, 18), (18, 19))]
    y = mx + vo; n = int((t(21, 12) + 1.4) * SR); y = fade(y[:n], 1, 900); y = master(y, -13.5, tone=TONE, log=log); sf.write(out, y, SR, subtype="PCM_24"); return y, M, vo
DLV = {}; TONE = [ls(95, -.5), pk(260, -1.0, .8), hs(9500, 1.2)]
if __name__ == "__main__" and "voice" in sys.argv: voices(True)
if __name__ == "__main__" and ("mix" in sys.argv or "abl" in sys.argv):
    import time; t0 = time.time(); V = voices(); band(V); extra(V); print("音の種類", len(s.T) + 4, "作るのに", round(time.time() - t0), "秒")
    if "mix" in sys.argv: y, M, vo = mixdown(V, sys.argv[sys.argv.index("mix") + 1]); print("長さ", round(len(y) / SR, 1), "秒", round(time.time() - t0), "秒")
    if "abl" in sys.argv:
        y, M, vo = mixdown(V, W + "/x.flac", log=lambda *k: None)
        for r_ in sys.argv[sys.argv.index("abl") + 1:]: a, z = [float(v) for v in r_.split("-")]; ablate(M, vo, int(s.t(a) * SR), int(s.t(z) * SR), TONE, r_)
