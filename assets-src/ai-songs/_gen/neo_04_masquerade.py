#!/usr/bin/env python3
# neo-04「マスカレード」（仮・一から作り直し）— 重音テト。150・ロ短調
# 2026-12-29 2:51「全部一から作り直しましょう。多分、既存の物に引っ張られすぎてる。」 2:54「深みが欲しいから、音源20種類ぐらい使うようにして。」
# 物語: 森のきつねが、木の葉を頭にのせて、人に化ける。お城の仮面舞踏会へ、こっそり。鈴が鳴ったら、ばれてしまう。どきどきしたら、耳が出てしまう。
#   それでも踊っていたら、手をつないだ相手の後ろで、しっぽがゆれた。きみも、きつね
# 作り方: 「ふたつの顔」から作る。人の顔＝3拍子（お城のワルツ。きれいで、すましている）。きつねの顔＝4拍子（胸の音がそのまま太鼓になった、速い踊り）
#   サビで太鼓が4拍子になっても、歌は3つずつ数えたまま（踊っ・て／回っ・て＝3・3・3・3・4）。仮面の下に、ワルツが残っている
#   鈴＝鳴ってはいけない音。前半は、鳴るたびに、まわりが止まる。相手もきつねだと分かったあとは、ふたつの鈴が、太鼓といっしょに、左右で好きなだけ鳴る
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools/neo"))
from voice import *
import neo
BEATS = [4] * 3 + [3] * 16 + [4] * 12 + [3] * 2 + [4]      # 0-2 きつねの顔／3 化ける／4-11 ワルツ／12-17 鈴よ／18 止まる／19-26 サビ／27-30 ふたつの鈴／31-32 おしまい
CUM = np.concatenate([[0], np.cumsum(BEATS)])
class Ball(Song):
    def t(s, bar, step=0.0): return s.head + (CUM[bar] + step / 4) * s.b
BPM = 150; W = "/tmp/neo4"; os.makedirs(W, exist_ok=True); s = Ball(BPM, 0); s.n = int((s.head + CUM[-1] * s.b + .6) * SR); q16 = s.b / 4; T = Teto(); R = np.random.default_rng(4); TOT = s.n / SR
N_ = lambda n: float(n2m(n) if isinstance(n, str) else n)
t_ = lambda sec: np.arange(int(sec * SR)) / SR
osc = lambda f, ph=0.0: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, np.shape(f))) / SR + ph)
K = {}
def sound(f): K[f.__name__] = f(); return f
@sound
def heart():     # 1 胸の音（低い太鼓）
    t = t_(.3); f = 50 + 95 * np.exp(-t / .011) + 22 * np.exp(-t / .045); b = osc(f) * np.exp(-np.maximum(0, t - .045) / .085); a = eq(cut(smp("BDrumNew_hit_v5_rr1"), .22, 140), lp(420)); c = eq(cut(smp("HDrumL_HitMuted_v3_rr1"), .03, 18), hp(1500)); return fade(clip(mixn(st(b.astype(F)) * .95, a * .35, c * .16), 6, .55), .2, 30)
@sound
def tamb():      # 2 タンバリンと、小さな太鼓の皮（スネアのかわり）
    a = eq(cut(smp("Tamb1_Hit_v2"), .16, 110), hp(2600), pk(8000, 2, .8)); b = eq(cut(semi(smp("HDrumS_HitMuted_v3_rr1"), 2), .13, 80), hp(150)); n = eq(st(R.standard_normal(int(.1 * SR)).astype(F)), bp(900, 7000)) * np.exp(-t_(.1) / .022)[:, None].astype(F); return fade(clip(punch(mixn(a * .42, b * .95, n * .2), 5, -1), 5, .55), .2, 30)
@sound
def heel():      # 3 石の床を打つ、くつのかかと
    return fade(eq(mixn(cut(semi(smp("wood_click_ff"), 5), .04, 26), cut(smp("Claves1_Hit_v3"), .025, 18) * .5), hp(1500, 3)), .2, 12)
HT = [fade(eq(cut(smp(f"HiHat_HitC_v{v}_rr{r}"), .055, 36), hp(6500, 3)), .3, 14) for v, r in ((3, 1), (3, 2), (2, 1), (4, 1))]; K["hat"] = HT[0]      # 4
@sound
def ohat(): return fade(eq(cut(smp("HiHat_HitO_rr1"), .2, 120), hp(5500, 3)), .3, 60)      # 5
def suzu(n, sec=.9, seed=1):      # 6・7 鈴「ちりん」（左と右で、高さがちがう）
    r = np.random.default_rng(seed); u = t_(sec); o = np.zeros(len(u)); f = hz(N_(n))
    for d, g in ((0, 1), (.052, .55), (.093, .75)):
        i = int(d * SR); v = u[:len(u) - i]; o[i:] += g * sum(a * np.sin(2 * np.pi * f * q * v * (1 + r.normal(0, .0006)) + r.uniform(0, 6)) * np.exp(-v / z) for a, q, z in ((.55, 1, .2), (.5, 1.006, .16), (.25, 1.62, .1), (.18, 2.41, .06), (.08, 3.3, .03)))
    return fade(norm(mixn(st(o.astype(F)), eq(cut(smp("sleighbell2_hit_2"), .06, 40), hp(6000)) * .3)), .2, 160)
def cemb(n, sec=.5, v=1.0, z=90): return fade(eq(punch(cut(rec("Harpsichord, Italian", N_(n), 50, 1500), sec, z), 3), hp(120), pk(320, -2, .8), hs(7000, 1.5)), .2, z) * v      # 8 チェンバロ（お城の鍵盤）
def koto(n, sec=.9, v=1.0): return fade(eq(clip(punch(cut(rec("Dan Tranh/Normal", N_(n), 60, 1200), sec, 380), 5), 2, .9), hp(140), pk(3200, 2.5, .8)), .2, 200) * v      # 9 十六弦の琴
def chime(n, sec=1.6, v=1.0): return fade(cut(rec("Hand Chimes", N_(n), 100, 1300), sec, 700), 1, 400) * v      # 10 手に持つ、やわらかい鐘
def growl(n, d, v=1.0, w=.5):      # 11 きつねの、のどの音（低音）: 琴の低い弦を、つぶして、口の形でふるいにかける
    x = rec("Dan Tranh/Normal", N_(n) + 12, 60, 1200); x = semi(x, -12); L_ = int(d * SR); x = pad(x, L_)[:L_]; u = np.linspace(0, 1, L_); y = clip(x, 11, .8, asym=.1); y = sweep(y, 380 + 900 * np.exp(-((u - w * .45) / .2) ** 2) + 300 * u, "bp", 2.2) * 1.4 + eq(y, lp(300)) * .35; return fade(clip(y, 2, .9), 3, 26) * v
def sub(n, d, n1=None): u = t_(d); a, b = N_(n), N_(n1 if n1 is not None else n); f = hz(a + (b - a) * np.clip((u - d * .5) / .06, 0, 1)); x = osc(f) + .22 * osc(2 * f, .5); return fade(clip(st(x.astype(F)) * .85, 5, .8), 4, 24)      # 12
@sound
def poof():      # 13 「ドロン」: けむり
    n = eq(st(np.random.default_rng(8).standard_normal((int(.7 * SR), 2)).astype(F)), bp(180, 2600)); u = t_(.7); n = sweep(n * (np.exp(-u / .13) * (1 - np.exp(-u / .004)))[:, None].astype(F), 2600 * np.exp(-u / .2) + 200, "lp", .8); d = cut(semi(smp("HDrumL_Hit_v3_rr1"), -5), .6, 400); return norm(mixn(n * .9, d * .7))
@sound
def cloth(): return fade(eq(semi(smp("Cabasa1_Rub_v1_rr1"), -5), bp(1500, 9000)), 30, 140)      # 14 ドレスの、すそ
def clink(n): u = t_(.7); f = hz(N_(n)); g = sum(a * np.sin(2 * np.pi * f * r * u) * np.exp(-u / d) for a, r, d in ((.6, 1, .2), (.35, 2.32, .1), (.2, 4.25, .05), (.1, 6.63, .025))); return st(g.astype(F))      # 15 乾杯のグラス
if __name__ == "__main__" and "kit" in sys.argv: look({**K, "suzuL": suzu("F#7"), "suzuR": suzu("B7", seed=2), "cemb": cemb("B4"), "cembL": cemb("B2"), "koto": koto("F#5"), "kotoL": koto("B3"), "chime": chime("B4"), "growl": growl("B1", .4), "sub": sub("B1", .4), "clink": clink("F#6")})
# ==================== 歌 ====================
def L(bar, items, late=0.0): return [(s.t(bar, a) + late, d * q16 * .97, N_(p), w, (f[0] if f else "")) for a, d, p, w, *f in items]
def E8(bar, ws, ps, last=None, fl={}):      # 8分音符で、2小節ぶん
    W_ = ws.split(); P_ = ps.split(); return [(s.t(bar) + 2 * i * q16, (2 if i < len(W_) - 1 or last is None else last) * q16 * .97, N_(p), w, fl.get(i, "")) for i, (w, p) in enumerate(zip(W_, P_))]
VERSE = L(4, [(0, 2, "B4", "こ"), (2, 2, "A#4", "の"), (4, 2, "B4", "は"), (6, 2, "C#5", "を"), (8, 2, "D5", "い"), (10, 2, "C#5", "ち")]) + L(5, [(0, 2, "B4", "ま"), (2, 5, "F#4", "い", "\\")]) \
      + L(6, [(0, 2, "G4", "お"), (2, 2, "F#4", "で"), (4, 2, "G4", "こ"), (6, 2, "A4", "に"), (8, 2, "B4", "の"), (10, 2, "A4", "せ")]) + L(7, [(0, 6.5, "F#4", "て")]) \
      + L(8, [(0, 2, "B4", "く"), (2, 2, "C#5", "る"), (4, 2, "D5", "り"), (6, 2, "E5", "と"), (8, 2, "F#5", "ま"), (10, 2, "E5", "わ")]) + L(9, [(0, 2, "D5", "れ"), (2, 4.5, "C#5", "ば", "\\"), (8, 2, "B4", "ひ"), (10, 2, "C#5", "と")]) + L(10, [(0, 2, "D5", "の"), (2, 2, "C#5", "か"), (4, 7, "F#4", "お")])
ASIDE = L(11, [(0, 2, "B4", "しっ"), (2, 2, "B4", "ぽ"), (4, 2, "B4", "は"), (6, 2, "C#5", "な"), (8, 2, "D5", "い"), (10, 2.6, "D5", "しょ")])
PRE = L(12, [(0, 3.9, "B4", "す"), (4, 3.9, "D5", "ず"), (8, 3.9, "F#5", "よ")]) + L(13, [(0, 3.9, "A4", "す"), (4, 3.9, "C#5", "ず"), (8, 3.9, "E5", "よ")]) + L(14, [(0, 3.9, "F#4", "な"), (4, 3.9, "A4", "ら"), (8, 3.9, "C#5", "な")]) + L(15, [(0, 4, "D5", "い"), (4, 7, "B4", "で", "~")]) \
    + L(16, [(0, 2, "G4", "ど"), (2, 2, "G4", "き"), (4, 2, "A4", "ど"), (6, 2, "A4", "き"), (8, 2, "B4", "し"), (10, 2, "C#5", "た")]) + L(17, [(0, 2, "D5", "ら"), (2, 2, "E5", "み"), (4, 2, "E5", "み"), (6, 2, "F#5", "が"), (8, 2, "G5", "で"), (10, 2, "G5", "ちゃ")]) + L(18, [(0, 1.8, "A#5", "う", "/")])
HOOK = E8(19, "お どっ て お どっ て あ さ が く る ま で", "F#5 E5 D5 F#5 G5 D5 C#5 D5 C#5 B4 C#5 A#4 C#5", 6, {12: "\\"}) \
     + E8(21, "ば け て ば け て ば れ な い よ お に", "D5 C#5 B4 D5 E5 B4 A4 B4 C#5 D5 E5 F#5 G#5", 6, {12: "/"}) \
     + E8(23, "ま わっ て ま わっ て こ の て を は な さ な い で", "F#5 E5 D5 F#5 G5 D5 E5 F#5 G5 A5 G5 E5 C#5 E5 G5 E5")
TWIST = E8(25, "あ れ れ き み の う し ろ に しっ ぽ が ゆ れ た", "F#5 D5 F#5 E5 D5 B4 A4 B4 D5 E5 D5 E5 F#5 E5 D5 B4", 3.4, {0: "/", 15: "\\"})
END = L(31, [(0, 2, "D5", "き"), (2, 2, "C#5", "み"), (4, 2, "B4", "も"), (6, 2, "A4", "き"), (8, 2, "B4", "つ"), (10, 6, "F#5", "ね", "/")])
CB = {4: "B D F#", 5: "A B D F#", 6: "G B D F#", 7: "F# A# C#", 8: "B D F#", 9: "G# B D E", 10: "G B D E", 11: "F# A# C# E", 12: "E G B D", 13: "A C# E G", 14: "D F# A C#", 15: "G B D F#", 16: "C# E G B", 17: "F# A# C# E", 18: "F# A# C# E", 19: "G B D F#", 20: "F# A# C# E", 21: "B D F# A", 22: "E G# B D", 23: "G B D F#", 24: "A C# E G", 25: "B D F#", 26: "G B D E"}
NN_ = lambda c: (neo.NN[c[0]] + {"#": 1, "b": -1}.get(c[1:], 0)) % 12
bar_of = lambda a: int(np.searchsorted(CUM, (a - s.head) / s.b + 1e-3, "right") - 1)
def side(N, lo=3, hi=9, d=-1):      # 和音の音で、下（d=-1）か上（d=1）に重ねる
    o = []; pv = None
    for a, l, p, w, f in N:
        P_ = {NN_(c) for c in CB[bar_of(a)].split()}; c_ = [x for x in range(lo, hi + 1) if round(p + d * x) % 12 in P_] or [lo + 2]; q = min(c_, key=lambda x: abs(x - (lo + 1.5)) + (.3 * abs(p + d * x - pv) if pv else 0)); pv = p + d * q; o.append((a, l, pv, w, ""))
    return o
def voices(show=False):
    V = {}; g = lambda N, seed=1, kind="clear", **o: st(T.sing(N, TOT, kind, seed=seed, **o)); A = VERSE + PRE + HOOK + TWIST + END
    V["lead"] = g(A, 2); V["dl"] = g(HOOK, 3, glide=.06); V["dr"] = g(HOOK, 4, glide=.035); V["hs"] = g(side(HOOK), 6); V["wh"] = g(VERSE + PRE[:-13], 5, "soft", mode="whisper"); V["as"] = g(ASIDE, 7, "soft", mode="whisper"); V["as2"] = g([(a, l, p - 12, w, "") for a, l, p, w, _ in ASIDE], 8, "soft")
    if show: b = lambda a, z: words(V["lead"], s.t(a) - .3, s.t(z)); print("声だけ:", b(4, 8), "|", b(8, 11), "|", b(12, 16), "|", b(16, 19), "|", b(19, 21), "|", b(21, 23), "|", b(23, 25), "|", b(25, 27), "|", b(31, 33))
    return V

# ==================== 伴奏 ====================
KT = []; CP = {}
def chops():
    for w in ("ら", "や", "は", "り"): x = st(T.sing([(.1, .4, "B4", w, "0")], .8, "cute", seed=22)); i = int(.1 * SR) - int(.012 * SR); CP[w] = ott(norm(x[i:i + int(.44 * SR)]), .5)
def chop(n, w="ら", d=1.0): y = semi(CP[w], N_(n) - 71); return fade(y[:int((d * q16 + .04) * SR)], 2, 28)
def band(V):
    KT.clear(); chops(); t = s.t; P = lambda *a, **k: s.put(*a, **k); hit = lambda k: K[k]
    A = st(T.sing([(.05, 3.4, "B4", "う", "0")], 3.7, "soft", seed=32))[int(.4 * SR):int(3.2 * SR)]; Aa = st(T.sing([(.05, 3.4, "B4", "あ", "0")], 3.7, "soft", seed=33))[int(.4 * SR):int(3.2 * SR)]
    def choir(ch, sec, src=None, a=140, z=380):
        o = 0; S0 = A if src is None else src
        for i, n in enumerate(ch): y = semi(S0, N_(n) - 71); L_ = int(sec * SR); y = np.tile(np.vstack([y, y[::-1]]), (L_ // (2 * len(y)) + 1, 1))[:L_]; o = o + pan(y, (-.85, .75, -.3, .4)[i % 4])
        return fade(o, a, z) * .5
    bv = {k: smp(n) for k, n in ()}; bow = lambda n, sec: fade(cut(rec("Vibraphone/Bowed", N_(n), 150, 1300), sec, 700, 260), 260, 700)
    ws = st(T.sing([(.02 + i * .16, .15, 62 + i % 5, w, "0") for i, w in enumerate("さわしくかすねたひそ")], 1.8, "soft", mode="whisper", seed=9)); murmur = lambda sec, d=26: grain(ws, sec, .11, d, (-3, 0, 2, 4), 1.0, 7, .15)
    trem = lambda n, sec: fade(cut(rec("Dan Tranh/Tremolo", N_(n), 80, 900), sec, 300, 200), 200, 300); swirl = smp("BellTree_Stroke_4"); big = lambda v=0: clip(cut(semi(smp("HDrumL_Hit_v3_rr1"), -3), .9, 600), 4, .7) * dB(v); soft = eq(cut(smp("tabla_ghe2"), .55, 350), lp(900)); gong = eq(smp("gong_p"), hp(90))
    def heart(b, q, v=0.0): P("heart", hit("heart"), t(b, q), v); KT.append(t(b, q))
    def cem(b, ev, g=0.0):      # チェンバロ: 和音は、ごくわずかに下から順に
        for q, ns, *v in ev:
            for i, n in enumerate(ns.split()): P("cemb", cemb(n, .62 if N_(n) > 52 else 1.0), t(b, q) + i * .016 + R.normal(0, .002), g + (v[0] if v else 0), -.45 + .3 * (i % 3))
    def kot(b, ev, g=0.0, p=.45): [P("koto", koto(n), t(b, q) + R.normal(0, .003), g + (v[0] if v else 0), p) for q, n, *v in ev]
    def fox(b, root, n1=None, stop=16, bell=False, g=0.0):      # きつねの踊りの、1小節（胸の音がはねる）
        on = lambda L_: [e for e in L_ if e[0] < stop]
        for q, v in on([(0, 0), (4, -1), (8, 0), (11, -1.5), (14, -1)]): heart(b, q, v)
        for q, v in on([(4, 0), (12, 0), (15, -9)]): P("tamb", hit("tamb"), t(b, q), v)
        r = N_(root); r2 = N_(n1) if n1 else r
        for q, d, n in on([(1, 2.7, r), (5, 2.7, r), (9, 1.8, r2), (12, 1.8, r2), (15, .9, r2)]): P("sub", sub(n, d * q16), t(b, q), g)
        for q, d, n, w in on([(2, 1.8, r, .3), (6, 1.9, r + 12, .6), (12, 1.8, r2, .4)]): P("growl", growl(n, d * q16, 1, w), t(b, q), g + (-2 if q == 2 else 0), .1)
        if not bell:
            [P("hat", HT[i % 4], t(b, i) + (.010 if i % 2 else 0), (-3, -11, -99, -8)[i % 4] + R.normal(0, .8), .4) for i in range(stop) if i % 4 != 2]
            [P("ohat", hit("ohat"), t(b, q), v, -.3) for q, v in on([(2, -2), (6, -1), (10, -2), (14, -1)])]
    heel = lambda b, ev: [P("heel", hit("heel"), t(b, q), v, p) for q, v, p in ev]
    RIFF = [(0, "B5", "や", 1.6), (4, "F#5", "ら", 1.6), (6, "B5", "や", 1.6), (10, "F#5", "ら", 1.6), (12, "A5", "は", 1.5), (14, "F#5", "り", 1.4), (18, "E5", "ら", 1.6), (20, "F#5", "ら", 1.6), (24, "D5", "や", 2.4), (28, "E5", "ら", 1.4), (30, "F#5", "り", 1.4)]
    RIF2 = [(0, "B5", "や", 1.6), (4, "C#6", "ら", 1.6), (6, "D6", "や", 1.6), (10, "B5", "ら", 1.6), (12, "A5", "は", 1.5), (14, "B5", "り", 1.4), (18, "F#5", "ら", 1.6), (20, "G5", "ら", 1.6), (24, "F#5", "や", 2.4), (28, "D5", "ら", 1.4), (30, "E5", "り", 1.4)]
    def riff(b, L_, stop=32, g=0.0):
        for i, (q, n, w, d) in enumerate(L_):
            if q >= stop: continue
            P("chop", chop(n, w, d), t(b, 0) + q * q16, g, (-.3, .3)[i % 2]); P("chop", chop(N_(n) - 12, w, d), t(b, 0) + q * q16 + .008, g - 7, (.85, -.85)[i % 2]); P("koto", koto(N_(n) - 12), t(b, 0) + q * q16, g - 1, (.6, -.6)[i % 2])
    # ---- 前奏（0〜2小節）: きつねの顔
    fox(0, "G1", "F#1"); fox(1, "B1", "E1"); fox(2, "G1", None, 8); riff(0, RIFF); riff(2, RIFF, 8); [heel(b, [(q, v, p) for q, v, p in L_]) for b, L_ in ((0, ((0, 0, -.5), (6, -2, .5), (12, 0, -.5))), (1, ((2, -2, .5), (8, 0, -.5))), (2, ((0, 0, .5), (6, -2, -.5))))]
    P("taiko", big(), t(0)); [cem(b, ev, -2) for b, ev in ((0, ((0, "B3 D4 F#4"), (6, "B3 D4 F#4", -3), (12, "A#3 C#4 E4"))), (1, ((2, "D4 F#4 A4", -2), (8, "D4 E4 G#4"), (14, "D4 E4 G#4", -3))), (2, ((0, "B3 D4 F#4"), (6, "B3 D4 F#4", -3))))]
    P("swirl", swirl[:int(2.2 * SR)], t(2, 8), -3, .3); P("cloth", hit("cloth"), t(2, 8), 0, -.4); [P("koto", koto(n, .7), t(2, 8) + i * .062, -2, -.6 + .12 * i) for i, n in enumerate(("F#5", "E5", "D5", "B4", "A4", "F#4", "E4", "D4", "B3", "A3"))]; P("poof", hit("poof"), t(3) - .1, 0)
    # ---- 3小節: 人の顔。すまして、おじぎ
    [P("chime", chime(n), t(3, q), v, p) for q, n, v, p in ((0, "B4", 0, -.4), (4, "F#4", -4, .4), (6, "D5", -2, -.2), (8, "C#5", -3, .3))]; cem(3, ((0, "B2"), (4, "F#3 B3 D4", -4), (8, "F#3 B3 D4", -5)))
    # ---- ワルツ（4〜11小節）
    roots = {4: "B1", 5: "A1", 6: "G1", 7: "F#1", 8: "B1", 9: "G#1", 10: "G1", 11: "F#1"}
    for b in range(4, 12):
        P("soft", soft, t(b, 0), 0); KT.append(t(b, 0)); P("sub", sub(roots[b], (8.5 if b not in (7, 11) else 6) * q16), t(b, 1), -1.5); P("tamb", hit("tamb"), t(b, 8), -7); heel(b, ((4, -1, -.5), (8, -3, .5)) if b % 2 == 0 else ((4, -1, -.5), (7, -6, .5), (8, -2, .5)))
        [P("hat", HT[int(i) % 4], t(b, i), v, .45) for i, v in ((0, -5), (2, -10), (4, -6), (6, -10), (8, -5), (10, -9), *(((9, -14), (10.5, -12), (11, -10), (11.5, -9)) if b in (5, 9) else ()))]
    cem(4, ((0, "B2"), (3, "F#4", -5), (4, "B3 D4", -2), (7, "C#5", -5), (8, "F#3 B3", -3), (11, "A#4", -5))); cem(5, ((0, "A2"), (4, "F#3 D4", -2), (6, "D5", -2), (7, "E5", -3), (8, "D5", -2), (9.5, "C#5", -4), (10, "D5", -3), (11, "B4", -3))); cem(6, ((0, "G2"), (3, "D4", -5), (4, "B3 F#4", -2), (8, "B3 D4", -3), (11, "A4", -5)))
    cem(7, ((0, "F#2"), (2, "C#4", -4), (4, "A#3 C#4", -2), (6, "A#4", -3), (7, "C#5", -2))); cem(8, ((0, "B2"), (3, "F#4", -5), (4, "D4 F#4", -2), (8, "B3 F#4", -3), (11, "G#4", -5))); cem(9, ((0, "G#2"), (4, "D4 E4", -2), (6, "B4", -4), (7, "D5", -3), (8, "E4 G#4", -3))); cem(10, ((0, "G2"), (4, "B3 E4", -2), (8, "B3 D4", -4))); cem(11, ((0, "F#2"), (4, "A#3 E4", -2), (8, "A#3 C#4", -3), (10, "E4", -5), (11, "A#4", -4)))
    kot(10, ((5, "F#5", -2), (6, "E5", -2), (7, "D5", -3), (8, "E5", -1), (10, "B4", -3), (11, "D5", -4))); kot(7, ((4, "F#5", -4), (5, "C#5", -5)))
    [P("chime", chime(n), t(b, q), v, p) for b, q, n, v, p in ((5, 6, "F#5", -3, -.4), (7, 0, "C#5", -4, .4), (8, 8, "F#5", -4, -.4), (9, 2, "E5", -4, .4), (10, 4, "D5", -4, -.4))]; [P("clink", clink(n), t(b, q), v, p) for b, q, n, v, p in ((5, 8, "F#6", -2, .75), (5, 8.5, "A6", -4, .7), (9, 6, "E6", -3, -.75), (9, 6.6, "B6", -5, -.7))]; P("cloth", hit("cloth"), t(8, 0), -3, .5)
    P("suzu", suzu("F#7"), t(7, 9), -5, -.6); P("suzu", suzu("F#7"), t(11, 10), -9, -.6); P("murmur", murmur((t(12) - t(3))), t(3), 0)
    [P("choir", choir(ch, 6 * s.b), t(b), 0) for b, ch in ((4, ("F#3", "B3", "D4")), (6, ("D3", "B3", "F#4")), (8, ("F#3", "D4", "E4")), (10, ("E3", "B3", "D4")))]; [P("bow", bow(n, 3.0), t(b), v, p) for b, n, v, p in ((4, "F#4", 0, .6), (6, "F#4", 0, -.6), (8, "B4", -1, .6), (10, "E4", 0, -.6))]
    # ---- 鈴よ（12〜17小節）: 太鼓が消えて、胸の音だけ。だんだん速くなる
    for b, L_ in ((12, ((0, 0), (2, -5))), (13, ((0, 0), (2, -5), (6, -1), (8, -6))), (14, ((0, 0), (2, -5), (6, -1), (8, -6))), (15, ((0, 0), (2, -5), (6, 0), (8, -5))), (16, ((0, 0), (3, -3), (6, 0), (9, -3))), (17, ((0, 0), (2, -3), (4, -1), (6, -2), (8, 0), (10, -1)))): [heart(b, q, v) for q, v in L_]
    for b, ch, r, bn in ((12, ("G3", "D4", "F#4"), "E1", "B4"), (13, ("G3", "C#4", "E4"), "A1", "C#5"), (14, ("F#3", "C#4", "A4"), "D1", "A4"), (15, ("D4", "F#4", "B4"), "G1", "D5"), (16, ("E3", "G3", "B3"), "C#1", "G4"), (17, ("E3", "A#3", "C#4"), "F#1", "E4")):
        P("choir", choir(ch, 3.3 * s.b), t(b), -1 if b < 16 else 0); [P("sub", sub(r, 10.4 * q16), t(b, 1), -3) for _ in (0,) if b >= 15]; P("trem", trem(bn, 3 * s.b), t(b), (-3, -2, -1, 0, 2, 4)[b - 12], (-.6, .6)[b % 2]); P("bow", bow(bn, 1.9), t(b), 0, (.6, -.6)[b % 2])
    [P("chime", chime(n), t(b, q), -4, p) for b, q, n, p in ((12, 0, "B4", -.4), (12, 4, "D5", 0), (12, 8, "F#5", .4), (13, 0, "A4", -.4), (13, 4, "C#5", 0), (13, 8, "E5", .4), (14, 0, "F#4", -.4), (14, 4, "A4", 0), (14, 8, "C#5", .4), (15, 0, "D5", 0), (15, 4, "B4", -.4))]
    [P("hat", HT[i % 4], t(16, i), -16 + i * .4, .45) for i in range(12)]; [P("hat", HT[i % 4], t(17, i), -11 + i * .7, .45) for i in range(12)]; cem(16, ((0, "C#3 G3"), (4, "E4 G4", -3), (8, "B3 E4", -3))); cem(17, ((0, "F#2 C#3"), (4, "E4 A#4", -2), (8, "C#4 E4 A#4", 0)))
    # ---- 18小節: 鳴ってしまった。みんなが、こっちを見る
    P("suzu", suzu("F#7", 1.1), t(18, 3), 4, -.25); P("murmur", murmur(.5, 60) * 2.2, t(18, 6.5), 0); heel(18, ((10, 2, .2),)); P("sub", sub("F#1", 1.4 * q16, "G1"), t(18, 10.4), -1)
    # ---- サビ（19〜24小節）: 太鼓は4拍子、歌とチェンバロは3つずつ
    H = {19: ("G1", None, "B3 D4 F#4"), 20: ("F#1", None, "A#3 C#4 E4"), 21: ("B1", "A1", "B3 D4 F#4"), 22: ("E1", None, "B3 D4 G#4"), 23: ("G1", None, "B3 D4 F#4"), 24: ("A1", "A#1", "C#4 E4 G4")}
    for b, (r, r2, ch) in H.items():
        fox(b, r, r2); o = b % 2 == 1; cem(b, [(q, ch, v) for q, v in (((0, 0), (6, -2), (12, -1)) if o else ((2, -1), (8, 0)))], -1); heel(b, [(q, v, p) for q, v, p in (((0, 0, -.5), (6, -2, .5), (12, 0, -.5)) if o else ((2, -2, .5), (8, 0, -.5)))])
        P("cchop", choir(tuple(ch.split()), 4 * s.b, Aa, 5, 60) * np.interp(np.arange(int(4 * s.b * SR)) / SR / q16 % 2, [0, .12, 1.3, 1.75, 2], [0, 1, .8, .05, 0])[:, None].astype(F), t(b), 0)
        if o: P("taiko", big(), t(b), 0 if b == 19 else -3)
    kot(20, ((9, "F#5"), (10, "E5"), (11, "C#5", -2), (12, "E5"), (14, "A#4", -1), (15, "C#5", -2))); kot(22, ((9, "B5"), (10, "G#5"), (11, "F#5", -2), (12, "E5"), (14, "D5", -1), (15, "E5", -2))); kot(24, ((0, "E5", -4), (3, "G5", -4)), 0, -.45); [P("chop", chop(n, w, 1.4), t(b, q), -3, p) for b, q, n, w, p in ((20, 10, "F#5", "や", -.6), (20, 13, "C#6", "ら", .6), (22, 10, "B5", "や", .6), (22, 13, "G#5", "ら", -.6))]
    P("cloth", hit("cloth"), t(21, 0), -3, -.6); P("cloth", hit("cloth"), t(23, 0), -2, .6); P("swirl", swirl[:int(1.6 * SR)], t(23, 0), -8, -.4); [P("clink", clink(n), t(b, q), -5, p) for b, q, n, p in ((19, 6, "F#6", .8), (21, 6, "B6", -.8), (23, 6, "D7", .8))]
    # ---- 25〜26小節: あれれ。音が引いて、ワルツが、下から出てくる。右のほうから、もうひとつの鈴
    heart(25, 0); P("taiko", big(), t(25), -2); P("gong", gong[:int(4 * SR)], t(25), 0, .2)
    for i, (n, v) in enumerate((("B4", 0), ("F#4", -4), ("D5", -3), ("G4", 0), ("D5", -4), ("F#5", -3), ("E5", -2), ("B4", -4))): P("chime", chime(n), t(25) + i * 4 * q16, v + 1, (-.4, .4, 0)[i % 3])
    cem(25, ((0, "B2"), (6, "F#3 D4", -2), (12, "F#3 B3", -3)), 1); cem(26, ((2, "G2"), (8, "D4 E4", -2), (12, "B3 E4", -2)), 1); P("choir", choir(("F#3", "B3", "D4"), 4 * s.b), t(25), 2); P("choir", choir(("E3", "B3", "D4"), 3.2 * s.b), t(26), 2); P("bow", bow("B4", 3.0), t(25), 1, .5); heel(25, ((0, 0, -.5), (6, -3, .5), (12, -1, -.5))); heel(26, ((2, -3, .5), (8, -1, -.5)))
    P("suzu", suzu("B7", 1.2, 2), t(26, 1), 2, .7); P("suzu", suzu("B7", 1.0, 2), t(26, 9), -2, .7); P("sub", sub("B1", 14 * q16), t(25, 1), -3); P("sub", sub("G1", 12 * q16), t(26, 0), -3)
    # ---- ふたつの鈴（27〜30小節）: もう、かくさなくていい
    for b, r, r2, ch in ((27, "G1", "F#1", ("B4", "D5", "F#5")), (28, "B1", "E1", ("B4", "D5", "F#5")), (29, "G1", "A1", ("B4", "D5", "G5")), (30, "A#1", "B1", ("A#4", "C#5", "E5"))):
        fox(b, r, r2, 16 if b < 30 else 13, True); P("choir", choir(ch, 4 * s.b, Aa), t(b), 1); o = b % 2 == 1
        for i in range(16 if b < 30 else 13): P("hat", HT[i % 4], t(b, i), (-4, -11, -6, -9)[i % 4], .4)
        for q, v in ((0, 0), (3, -4), (6, -1), (10, -3), (13, -4)): P("bells", suzu("F#7", .5), t(b, q), v, -.75)
        for q, v in ((2, -4), (5, -3), (8, 0), (11, -3), (14, -1)):
            if b < 30 or q < 12: P("bells", suzu("B7", .5, 2), t(b, q), v, .75)
        cem(b, [(q, " ".join(x[:-1] + str(int(x[-1]) - 1) for x in ch), v) for q, v in (((0, 0), (6, -2), (12, -1)) if o else ((2, -1), (8, 0)))], -1); heel(b, [(q, v, p) for q, v, p in (((0, 0, -.5), (6, -2, .5), (12, 0, -.5)) if o else ((2, -2, .5), (8, 0, -.5)))])
    riff(27, RIFF); riff(29, RIF2, 26); P("taiko", big(), t(27)); P("taiko", big(), t(29), -3); P("taiko", big(), t(30, 12), 1); heart(30, 12); P("swirl", swirl[:int(1.8 * SR)], t(29), -6, .4)
    # ---- おしまい（31〜32小節）: ワルツのおじぎ。左の鈴、右の鈴
    [P("chime", chime(n, 2.2), t(b, q), v, p) for b, q, n, v, p in ((31, 0, "D5", 0, -.4), (31, 4, "B4", -2, .4), (31, 8, "D5", -2, -.2), (32, 0, "F#5", 0, .3), (32, 4, "B4", -3, -.4), (32, 8, "D5", -3, .4), (33, 0, "B5", -3, 0))]; cem(31, ((0, "B2"), (4, "F#3 D4", -3), (8, "G3 D4", -3)), 1); cem(32, ((0, "B2 F#3"), (4, "B3 D4", -3)), 1); P("choir", choir(("F#3", "B3", "D4"), 7 * s.b), t(31), 1); P("bow", bow("F#4", 3.4), t(31), 0, .5)
    P("suzu", suzu("F#7", 1.2), t(32, 6), 2, -.75); P("suzu", suzu("B7", 1.4, 2), t(33, 0), 2, .75)
def extra(V):
    P = s.put; t = s.t; P("gasp", T.sing([(t(18, 6.5), 1.6 * q16, "D5", "はっ", "/")], TOT, "soft", mode="whisper", seed=45), 0, 0, -.5); P("gasp", T.sing([(t(18, 6.8), 1.6 * q16, "A4", "はっ", "/")], TOT, "soft", mode="whisper", seed=46), 0, 0, .55)
    P("ooh", T.sing([(t(19), 14 * q16, "D5", "あ", ""), (t(20), 12 * q16, "E5", "あ", ""), (t(21), 14 * q16, "F#5", "あ", ""), (t(22), 12 * q16, "G#5", "あ", ""), (t(23), 14 * q16, "F#5", "あ", ""), (t(24), 14 * q16, "G5", "あ", "")], TOT, "soft", seed=43), 0, 0, .5)
def mixdown(V, out, log=print):
    t = s.t; X = {k: pad(st(v), s.n) for k, v in s.T.items()}
    def lv(x, L_): l = lufs(x); return x * dB(L_ - l) if l > -69 else x
    kt = sorted(KT); D_ = lambda x, a=.5, h=.02, r=.12: s.duck(x, kt, a, h, r); rv = lambda x, a, sec, **k: x + hall(x, sec, **k)[:s.n] * a
    LV = dict(heart=-17.5, tamb=-20.5, heel=-28, hat=-31, ohat=-31, sub=-21.5, growl=-28, cemb=-23, koto=-23, chime=-25, chop=-19.5, choir=-29, cchop=-28, bow=-33, trem=-30, soft=-24, taiko=-25.5, swirl=-34, cloth=-37, poof=-25, clink=-32, suzu=-27, bells=-32.5, murmur=-39, gong=-34, gasp=-29, ooh=-30)
    FX = {"sub": lambda x: D_(x, .92, .02, .05), "growl": lambda x: D_(rv(x, .06, .9, lo=500), .6, .02, .08), "tamb": lambda x: rv(x, .1, .9, lo=700), "heel": lambda x: rv(x, .22, 1.4, lo=900), "cemb": lambda x: D_(rv(tin(x, .1, 1.3, .07)[:s.n], .14, 1.6, lo=500), .3), "koto": lambda x: rv(x, .2, 2.0, lo=500), "chime": lambda x: rv(x, .35, 2.8, lo=400, hi=9000), "chop": lambda x: rv(ott(clip(x / (np.abs(x).max() + 1e-9), 4, .8), .35), .15, 1.6, lo=500, pre=25), "choir": lambda x: D_(far(eq(x, hp(200)), .55, 3.4)[:s.n], .4, .02, .18), "cchop": lambda x: D_(rv(eq(x, hp(280)), .25, 1.8), .4), "bow": lambda x: far(x, .7, 3.8)[:s.n], "trem": lambda x: far(eq(x, hp(200)), .55, 3.0)[:s.n],
          "soft": lambda x: rv(x, .1, 1.2, lo=200), "taiko": lambda x: rv(x, .22, 2.4, lo=90, hi=5000), "swirl": lambda x: rv(x, .5, 3.0, hi=13000), "cloth": lambda x: rv(x, .2, 1.5), "poof": lambda x: rv(x, .25, 1.8), "clink": lambda x: rv(x, .4, 2.6, lo=900, hi=12000), "suzu": lambda x: rv(x, .3, 2.6, lo=1500, hi=13000), "bells": lambda x: rv(x, .14, 1.4, lo=1500, hi=13000), "murmur": lambda x: far(eq(x, hp(500)), .5, 2.4)[:s.n], "gong": lambda x: far(x, .6, 3.6)[:s.n], "gasp": lambda x: rv(x, .2, 1.4), "ooh": lambda x: far(eq(x, hp(300)), .5, 2.8)[:s.n]}
    M = {k: lv(pad(FX.get(k, lambda x: x)(x), s.n), LV.get(k, -26) + DLV.get(k, 0)) for k, x in X.items()}
    ld = lv(st(vox(V["lead"])), -11.4); sd = {k: lv(eq(st(vox(V[k], 4, .4)), hp(230), hs(5000, 1.5)), -18) for k in ("dl", "dr")}; dbl = pan(sd["dl"], -.92) + pan(sd["dr"], .92); hs_ = lv(eq(st(vox(V["hs"], 2, .3)), hp(230)), -18); wh = lv(eq(st(V["wh"]), hp(1300)), -18); as_ = lv(eq(st(V["as"]), hp(600), hs(5000, 1)), -18.5) + lv(eq(st(vox(V["as2"])), hp(200)), -22)
    near = s.ramp([(0, 2), (t(12) - .05, 2), (t(12), 5), (t(16), 4), (t(19) - .02, 4), (t(19), 0), (t(25) - .02, 0), (t(25), 4), (t(27) - .02, 4), (t(27), 0), (t(31) - .02, 0), (t(31), 5), (s.n / SR, 5)])
    vo = ld + dbl * dB(-6.5) + wh * dB(-12) + hs_ * dB(-7) + as_; vo += hall(ld + hs_ * .4 + as_ * .5, 2.2, 30, 420, 7500)[:s.n] * .075 * near + tin(ld, 1.0, 2.0, .12)[:s.n] * .03
    e = envf(vo, 5, 140); e = np.clip((20 * np.log10(e + 1e-6) + 34) / 14, 0, 1); keep = ("heart", "sub", "tamb", "taiko", "chop", "suzu", "bells"); mus = sum(M[k] for k in M if k not in keep); mid = eq(mus, bp(750, 5200, 1)); mus = mus - mid * (1 - dB(-4.0 * e))[:, None].astype(F); wd = pan(pad(warp(eq(mus, hp(500)), 5, .31, .6, 11), s.n), 0, 1.5) * np.array([1, -1], F); mus = mus + wd * .2
    mx = clip(M["heart"] + M["tamb"], 1.5, .5) + M["sub"] + M["taiko"] + M["chop"] + M["suzu"] + M["bells"] + mus
    g = s.ramp([(0, 2.5), (t(3) - .1, 2.5), (t(3), 1.5), (t(12) - .05, 1.5), (t(12), 0), (t(18, 2), 0), (t(18, 2.6), -14), (t(18, 9), -14), (t(18, 9.6), 0), (t(25) - .02, 0), (t(25), 2), (t(26, 13), 2), (t(26, 13.6), -45), (t(27) - .004, -45), (t(27), 2.5), (t(30, 15), 2.5), (t(31), 2), (s.n / SR, 2)]); mx = mx * g + M["suzu"] * (1 - g) * (np.arange(s.n) > t(18) * SR)[:, None] * (np.arange(s.n) < t(19) * SR)[:, None]
    [log(f"  歌−伴奏 {a_}-{z_}小節 {lufs(vo[int(t(a_) * SR):int(t(z_) * SR)]) - lufs(mx[int(t(a_) * SR):int(t(z_) * SR)]):.1f}dB") for a_, z_ in ((4, 8), (8, 12), (12, 16), (16, 18), (19, 22), (22, 25), (25, 27), (31, 33))]
    y = mx + vo; y = fade(y[:s.n], 1, 900); y = master(y, -13.5, tone=TONE, log=log); sf.write(out, y, SR, subtype="PCM_24"); return y, M, vo
DLV = {}; TONE = [ls(95, -.5), pk(260, -1.0, .8), hs(9500, 1.0)]
if __name__ == "__main__" and "voice" in sys.argv: voices(True)
if __name__ == "__main__" and ("mix" in sys.argv or "abl" in sys.argv):
    import time; t0 = time.time(); V = voices(); band(V); extra(V); print("音の種類", len(s.T) + 4, "作るのに", round(time.time() - t0), "秒")
    if "mix" in sys.argv: y, M, vo = mixdown(V, sys.argv[sys.argv.index("mix") + 1]); print("長さ", round(len(y) / SR, 1), "秒", round(time.time() - t0), "秒")
    if "abl" in sys.argv:
        y, M, vo = mixdown(V, W + "/x.flac", log=lambda *k: None)
        for r_ in sys.argv[sys.argv.index("abl") + 1:]: a, z = [int(v) for v in r_.split("-")]; ablate(M, vo, int(s.t(a) * SR), int(s.t(z) * SR), TONE, r_)
