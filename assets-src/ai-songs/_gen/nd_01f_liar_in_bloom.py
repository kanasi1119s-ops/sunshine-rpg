#!/usr/bin/env python3
# nd-01「Liar in Bloom」最後まで（仮）— 重音テト（キュート）。148・ニ長調（ニの和音は、「すき」まで出てこない）。まん中の「うそだ」から、2半音上がって、もどる
# 世界: うそをつくと、花が咲いてしまう街。きみに「きらい」と言うたび、街が花だらけになる
# 話の流れ:
#   サビ1・1番・サビ2 … 見本と同じ。きらい 1回につき、音が1つ咲く
#   2番   … 街の大人は、みんな花の中。市長さんの顔なんて、もう見えない。でも、きみのまわりだけ、いつも冬（うそをつかないから）
#   曲がり角 … 「好きだよ」って きみが言った。花は、一輪も咲かなかった（＝ほんとうだった）
#   サビ3 … 「うそだ うそだ うそだ 信じない」。それも、うそ。花が、とまらない。海も空も雪も、冬のきみまで、花だらけ
#   サビ4 … 花にうもれて、きみが見えない。だから「聞いて 聞いて 聞いて 一度だけ」。1つ言うごとに、花が閉じて、音がへっていく（サビ1の、うらがえし）
#   すき  … 花は咲かない。「ほらね なにも 咲かないでしょ」。だけど、雪の下に、ひとつ つぼみがあった
# 決まり（曲のしくみ）: 見本（nd_01）と同じ。言葉の長さ 3・3・3・5・（休み2）が、そのままリズム
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools/neo")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from full import *
import nd_01_liar_in_bloom as Z      # 音の作り方は、見本と同じものを使う
W = "/tmp/nd1f"; os.makedirs(W, exist_ok=True); BPM = 148; END = 96; s = Song(BPM, END, tail=1.4); FM = Full(s, W); q16 = s.b / 4; T = Teto(); R = np.random.default_rng(11); TOT = s.n / SR
N_, t_, osc, nz, G = Z.N_, Z.t_, Z.osc, Z.nz, Z.G; TRUTH = 82; KEYUP = range(56, 72)      # 「すき」の小節・2半音上がる所
def LP(bar, ws, ps, st_, fl={}, end=3, up=0, gap=3.2):
    W_, P_ = ws.split(), ps.split(); assert len(W_) == len(P_) == len(st_), (ws, len(W_), len(P_), len(st_)); return [(s.t(bar, a), min((st_[i + 1] - a) if i + 1 < len(st_) else end, gap if i + 1 < len(st_) else 99) * q16 * .97, N_(p) + up, w, fl.get(i, "")) for i, (w, p, a) in enumerate(zip(W_, P_, st_))]
PA = ("A4 D5 B4 A4 D5 B4 A4 E5 D5 A5 F#5 E5 D5 B4", "A4 C#5 B4 A4 C#5 B4 A4 E5 C#5 A5 G#5 E5 C#5 B4", "A4 C5 G4 A4 C5 G4 A4 E5 C5 G5 E5 D5 C5 A4", "G4 B4 A4 G4 B4 A4 B4 D5 E5 A4 E5 F#5 A5 G5")
PB = ("A4 D5 B4 A4 D5 B4 A4 E5 D5 A5 F#5 E5 D5 B4", "A4 C#5 B4 C#5 E5 C#5 E5 G#5 E5 A5 A5 G#5 E5 C#5", "A4 C5 G4 C5 E5 C5 E5 G5 E5 E5 A5 G5 E5 C5", "G4 B4 A4 B4 D5 B4 D5 F#5 E5 A4 E5 F#5 A5 A5")
def hook(b, W4, P4, up=0, end=(3, 3, 3, 4)): o = []; [o.extend(LP(b + 2 * i, w, p, g_, {len(w.split()) - 5: "!", len(w.split()) - 1: "\\" if i < 3 else "/"}, end[i], up)) for i, (w, p, g_) in enumerate(zip(W4, P4, (G, G, G, G)))]; return o
W1 = ("き ら い き ら い き ら い だ い き ら い", "ち が う ち が う ち が う す き じゃ な い", "み な い み な い み な い し ら ん ぷ り", "な の に な の に な の に は な だ ら け")
H1, H2 = hook(0, W1, PA), hook(20, W1, PA)
V1 = LP(8, "お は よ おっ て き み が い う か ら", "F#4 F#4 F#4 B4 B4 F#4 F#4 F#4 D5 D5 B4 F#5", [0, 2, 4, 6, 9, 12, 14, 16, 19, 21, 23, 25], {11: "\\"}, 4) + LP(10, "べ つ にっ て いっ た ら あ さ が お", "D5 D5 D5 A4 B4 B4 F#4 E5 E5 B4 D5", [0, 2, 4, 7, 10, 12, 14, 18, 20, 22, 25], {0: "!", 7: "/"}, 4) \
   + LP(12, "ぽ けっ と か ら す み れ く つ の さ き に さ く ら", "F#4 F#4 F#4 E4 F#4 B4 E5 B4 F#4 F#4 F#4 E4 E4 A4 B4 F#5 D5", [0, 2, 4, 5, 6, 8, 10, 12, 16, 17, 18, 20, 21, 22, 24, 26, 28], {}, 3) + LP(14, "か み の う え に ひ ま わ り も お と ま ら な い", "F#4 F#4 F#4 E4 E4 E4 C#5 C#5 F#5 C#5 D5 D5 B4 E5 E5 E5 C#5", [0, 1, 2, 4, 5, 6, 8, 10, 12, 14, 17, 18, 20, 22, 24, 26, 28], {8: "/"}, 3)
PRE1 = LP(16, "し ん ご お も み ち も く る ま も", "B4 B4 B4 E5 B4 B4 E5 B4 C#5 F#5 F#5 C#5", [0, 2, 4, 6, 8, 12, 14, 16, 20, 22, 24, 26], {}, 4) + LP(18, "わ た し の せ い で は る に なっ た", "D5 D5 D5 D5 F#5 F#5 D5 D5 D5 E5 F#5 A5", [0, 2, 4, 6, 8, 10, 12, 16, 18, 20, 22, 25], {11: "/"}, 4)
V2A = LP(36, "ま ち の お と な わ み ん な は な の な か", "D5 D5 D5 D5 D5 B4 A4 B4 B4 D5 A4 E5 D5 D5 B4", [0, 1, 2, 4, 5, 6, 8, 12, 13, 14, 18, 20, 22, 24, 26], {}, 4) + LP(38, "え ら い ひ と の か お な ん て さっ ぱ り み え な い", "C#5 C#5 C#5 C#5 C#5 A4 E5 E5 E5 E5 C#5 E5 A5 G#5 E5 E5 E5 C#5", [0, 1, 2, 3, 4, 5, 8, 9, 10, 11, 12, 16, 18, 19, 22, 23, 24, 26], {}, 5) \
    + LP(40, "う そ つ き ほ ど き れ い な は る の な か", "B4 B4 B4 B4 D5 B4 G5 F#5 D5 B4 E5 G5 F#5 D5 B4", [0, 1, 2, 3, 4, 6, 8, 10, 12, 14, 18, 20, 22, 24, 26], {6: "/"}, 4) + LP(42, "わ た し も お な じ", "A4 B4 D5 E5 E5 D5 B4", [4, 6, 8, 10, 16, 18, 20], {}, 6)
V2B = LP(44, "き み の ま わ り だ け い つ も ふ ゆ", "F#4 F#4 F#4 B4 B4 A4 F#4 F#4 D5 D5 C#5 A4 B4", [0, 2, 4, 6, 8, 10, 12, 14, 20, 22, 24, 26, 29], {12: "~"}, 6) + LP(46, "て ぶ く ろ を か し て く れ た", "B4 B4 B4 D5 B4 D5 D5 D5 F#5 E5 D5", [4, 5, 6, 7, 8, 12, 13, 14, 16, 18, 20], {8: "/"}, 6) + LP(48, "そ の て が あ た た か い", "B4 B4 E5 D5 B4 D5 F#5 G5 F#5", [0, 2, 4, 6, 12, 14, 16, 18, 20], {8: "~"}, 8)
P2 = LP(52, "き み が いっ た", "D5 D5 E5 F#5 D5", [0, 2, 4, 6, 9], {}, 5) + LP(52, "す き だ よ", "D5 F#5 E5 D5", [20, 21.7, 24, 26], {1: "!"}, 5) + LP(54, "は な わ ひ と つ も ひ ら か な かっ た", "A4 D5 A4 B4 B4 B4 A4 D5 D5 E5 C#5 B4 A4", [8, 10, 11, 13, 14, 15, 16, 20, 21, 22, 24, 26, 28], {12: "\\"}, 3)
H3 = LP(56, "う そ だ う そ だ う そ だ ぜっ た い う そ", PA[0], G, {9: "!", 13: "\\"}, 3, 2) + LP(58, "まっ て まっ て まっ て み な い で よ", "A4 B4 A4 B4 A4 C#5 A5 G#5 E5 C#5 B4", [0, 4, 6, 10, 12, 16, 18, 20, 22, 24, 26], {6: "!", 10: "\\"}, 3, 2) + LP(60, "あ つ い あ つ い あ つ い か お の い ろ", PA[2], G, {9: "!", 13: "\\"}, 3, 2) + LP(62, "な の に な の に な の に う れ し く て", PA[3], G, {13: "/"}, 4, 2)
H3B = hook(64, ("き ら い き ら い き ら い だ い き ら い", "ち が う ち が う ち が う と ま ら な い", "う み も そ ら も ゆ き も は る の い ろ", "ふ ゆ の ふ ゆ の き み も は な だ ら け"), PB, 2)
BRK = LP(72, "は な に う も れ て き み が み え な い", "B4 B4 B4 D5 D5 E5 F#5 D5 D5 E5 F#5 E5 D5 B4", [0, 2, 4, 6, 8, 10, 12, 20, 22, 24, 26, 28, 30, 32], {6: "/"}, 8)
H4 = LP(76, "き い て き い て き い て い ち ど だ け", "A4 D5 B4 A4 D5 B4 A4 E5 D5 F#5 E5 D5 B4 A4", G, {13: "\\"}, 3) + LP(78, "う そ わ う そ わ う そ わ も お つ か な い", "A4 C#5 B4 A4 C#5 B4 A4 E5 C#5 E5 E5 C#5 B4 A4 F#4", [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 19, 20, 22, 24, 26], {}, 4) + LP(80, "ほ ん と ほ ん と ほ ん と い う か ら ね", "G4 B4 A4 G4 B4 A4 B4 D5 E5 A4 B4 D5 D5 E5", G, {13: "~"}, 4)
SUKI = [(s.t(TRUTH, 7), .115, N_("A4"), "す", ""), (s.t(TRUTH, 7) + .225, .95, N_("D5"), "き", "!")]
CODA = LP(85, "ほ ら ね", "A4 D5 D5", [0, 2, 4], {2: "~"}, 6) + LP(86, "な に も さ か な い で しょ お", "F#4 F#4 F#4 B4 B4 A4 F#4 E4 F#4 A4", [0, 1, 2, 4, 6, 8, 10, 12, 14, 16], {}, 8) + LP(88, "だ け ど ゆ き の し た に", "D5 D5 D5 F#5 E5 D5 B4 D5 A4", [0, 2, 4, 8, 10, 12, 14, 16, 18], {3: "/"}, 7) + LP(90, "ひ と つ つ ぼ み が あっ た", "E5 E5 F#5 F#5 E5 D5 B4 D5 D5", [0, 2, 4, 8, 10, 12, 14, 16, 19], {2: "/", 8: "~"}, 12)
ALL = H1 + V1 + PRE1 + H2 + V2A + V2B + P2 + H3 + H3B + BRK + H4 + CODA; BIG = H2 + PRE1 + H3 + H3B
CH = {k: (N_(a), [N_(x) for x in c]) for k, (a, c) in {**Z.CH, "D": ("D2", ("A3", "D4", "F#4", "E4"))}.items()}; XY = {k: (N_(a), N_(b)) for k, (a, b) in {**Z.XY, "D": ("D5", "A5")}.items()}
PRG = {0: "G", 2: "F#", 4: "F", 6: "EA", 8: "B", 10: "B", 12: "G", 14: "F#", 16: "EF#", 18: "GA", 20: "G", 22: "F#", 24: "F", 26: "EA", 28: "G", 30: "FA", 32: "GF#", 34: "FA", 36: "G", 38: "F#", 40: "E", 42: "A", 44: "B", 46: "G", 48: "E", 50: "A", 52: "GA", 54: "A", 56: "G", 58: "F#", 60: "F", 62: "EA", 64: "G", 66: "F#", 68: "F", 70: "EA", 72: "E", 74: "A", 76: "G", 78: "F#", 80: "EA", 82: "D", 84: "D", 86: "D", 88: "G", 90: "AD", 92: "D", 94: "D"}
def names(b):      # 2小節の、前と後ろの和音の名前
    q = PRG[b - b % 2]; L_ = [x for x in __import__("re").findall(r"[A-G]#?", q)]; return L_ if len(L_) == 2 else L_ * 2
def ch_at(sec):
    b = 0
    while s.t(b + 1) <= sec + 2e-3: b += 1
    st_ = (sec - s.t(b)) / q16 + 16 * (b % 2); nm = names(min(b, END - 1)); return nm[0 if st_ < 15.5 else 1], (2 if b in KEYUP else 0)
def lower(N):
    o = []
    for a, d, p, w, f in N: c, up = ch_at(a); P_ = {round(x + up) % 12 for x in CH[c][1]} | {round(CH[c][0] + up) % 12}; k = [x for x in range(3, 10) if round(p - x) % 12 in P_]; o.append((a, d, p - min(k, key=lambda x: abs(x - 4)), w, ""))
    return o
def voices(show=False):
    V = {}; g = FM.sing(T); K_ = dict(kind="cute", hCons=3.0, sCons=1.8)
    V["lead"] = g([(a, d - (.034 if w == "に" and p == N_("E5") else 0), p, w, f) for a, d, p, w, f in ALL], 2, **K_) + g(SUKI, 2, kind="cute") * 1.05; V["dl"] = g(BIG, 3, glide=.06, **K_); V["dr"] = g(BIG, 4, glide=.035, **K_); V["hs"] = g(lower(H2 + H3 + H3B), 6, kind="cute"); V["wh"] = g(V1 + V2A + V2B + BRK, 5, "soft", mode="whisper")
    HN = [n for H_ in (H1, H2, H3B) for n in H_[-5:]]; V["hn"] = g(HN, 8, "soft", mode="whisper", hCons=2.6)
    return V
# ==================== 音（見本の音に、雪・氷・鼓動・閉じる花を足す） ====================
K, PO, DR, puff, first, root, bouquet, hop, bee, strum, mimosa = Z.K, Z.PO, Z.DR, Z.puff, Z.first, Z.root, Z.bouquet, Z.hop, Z.bee, Z.strum, Z.mimosa
def crunch(seed=1): r = np.random.default_rng(seed); u = t_(.2); e = np.convolve(r.random(len(u)) ** 14, np.exp(-np.arange(160) / 40), "same"); e = e / e.max() * (np.exp(-((u - .04) / .03) ** 2) + .8 * np.exp(-((u - .11) / .035) ** 2)); return fade(eq(nz(.2, seed + 3), bp(1500, 7500)) * e[:, None].astype(F), 2, 40) * 1.4      # 雪をふむ
def heart(v=1.0): u = t_(.3); return fade(mixn(st((osc(48 + 34 * np.exp(-u / .03)) * np.exp(-u / .09)).astype(F)), eq(cut(smp("Cajon_hit1_f_rr1"), .2, 120), lp(300)) * .3), 3, 80) * v
def cold(sec, seed=4): u = t_(sec); f = 700 + 380 * np.sin(2 * np.pi * .11 * u + 1) + 160 * np.sin(2 * np.pi * .37 * u); n = nz(sec, seed); return fade(sweep(sweep(n, f, "lp", 1.0), f * .75, "hp", .8) * (.6 + .4 * np.sin(2 * np.pi * .17 * u))[:, None].astype(F), 900, 900) * .5      # 冬の風
def cym(sec=3.4): x = pad(st(smp("drum_cymbal_soft")), int(sec * SR)); return fade(eq(x, hp(1500), hs(9000, 1.5)), .5, 900)
JB = fade(eq(cut(smp("sleighbell2_hit_2"), .4, 300), hp(2500, 3)), .3, 120)

# ==================== 伴奏 ====================
KT = []
def band(V):
    KT.clear(); t = s.t; P = lambda *a, **k: s.put(*a, **k)
    A = st(T.sing([(.05, 3.4, "A4", "う", "0")], 3.7, "soft", seed=35))[int(.4 * SR):int(3.2 * SR)]; Aa = st(T.sing([(.05, 3.4, "A4", "あ", "0")], 3.7, "soft", seed=36))[int(.4 * SR):int(3.2 * SR)]
    def choir(ch, sec, a=60, z=300, src=None):
        o = 0; S0 = A if src is None else src
        for i, n in enumerate(ch): y = semi(S0, N_(n) - 69); L_ = int(sec * SR); y = np.tile(np.vstack([y, y[::-1]]), (L_ // (2 * len(y)) + 1, 1))[:L_]; o = o + pan(y, (-.85, .75, -.3, .4)[i % 4])
        return fade(o, a, z) * .5
    TI = st(T.sing([(.1, .115, "D5", "ら", "0"), (.215, .15, "B4", "い", "0")], .7, "cute", seed=24, formant=1.36)); i0 = int(.092 * SR); TI = ott(norm(TI[i0:i0 + int(.29 * SR)]), .4)
    tiny = lambda b, q, dn=0.0, v=0.0, p=0.0: P("tiny", semi(TI, dn), t(b, q), v, p)
    def soil(b, q, v=0.0, side=True): P("soil", K["soil"], t(b, q), v); KT.append(t(b, q)) if side else None
    stem = lambda b, q, v=0.0: P("stem", K["stem"], t(b, q), v); swirl = [eq(smp(n), hp(1800)) for n in ("BellTree_Stroke_1", "BellTree_Stroke_3", "BellTree_Stroke_6")]; PF = [puff(k) for k in range(3)]; nb = [0]
    def open_(b, q, big=False, v=0.0):      # 花が、ひらく
        k = nb[0]; nb[0] += 1; P("puff", PF[k % 3], t(b, q) - .09, v + (0 if not big else 2), (-.5, .5, 0)[k % 3])
        if big: P("swirl", swirl[k % 3][:int(1.4 * SR)], t(b, q), v, (.4, -.4)[k % 2]); P("boom", K["boom"], t(b, q), v)
    def close_(b, q): k = nb[0]; nb[0] += 1; P("puff", PF[k % 3][::-1], t(b, q) - .02, -1, (-.5, .5, 0)[k % 3])      # 花が、閉じる
    memo = {}
    def bq(ch, d): k = (tuple(round(x, 2) for x in ch), round(d, 3)); memo[k] = memo[k] if k in memo else bouquet(ch, d); return memo[k]
    def block(b, on, stop=32, off={}, dense=False):
        """2小節ぶん。on＝{音の名前: いつから（16分の番号）}・off＝いつまで"""
        g_ = lambda k, q: k in on and on[k] <= q < min(stop, off.get(k, 99)); n1, n2 = names(b); up = 2 if b in KEYUP else 0; nm = lambda q: n1 if q < 16 else n2; rq = lambda q: CH[nm(q)][0] + up; cq = lambda q: [x + up for x in CH[nm(q)][1]]; X, Y = [v + up for v in XY[n1]]; X2, Y2 = [v + up for v in XY[n2]]; dn0 = {"G": 0, "F#": -1, "F": -2, "E": -3, "A": 0, "B": 0, "D": 0}
        for q, v in ((0, 0), (6, -1), (12, -1), (18, 0), (28, -1)) + (((22, -4), (30, -3)) if dense else ()):
            if g_("soil", q): soil(b, q, v)
        for q, v in ((8, 0), (24, 0), (15, -11), (31, -9)) + (((20, -9), (27, -7)) if dense else ()):
            if g_("stem", q): stem(b, q, v)
        for q, d in ((1.3, 4.2), (7.3, 4.2), (13.3, 4.2), (19.3, 4.4), (24.6, 3.0), (29.3, 2.4)):
            if g_("root", q): P("root", root(rq(q), min(d, off.get("root", 99) - q) * q16), t(b, q))
        for q, n, v in ((6, Y, 0), (12, X + 12, -1), (18, Y + (7 if n1 != "F" else 5), -1), (28, X2 + 12, 0), (30, Y2, -2)):
            if g_("first", q): P("first", first(n), t(b, q), v, .25)
        for q, d, v in ((5, 1.0, -3), (11, 1.0, -3), (17, 1.0, -4), (22, 1.6, -5), (28, 1.6, 0), (30, 1.9, -1)) if not dense else ((0, 2.4, 0), (5, 1.0, -3), (6, 2.0, -1), (11, 1.0, -3), (12, 2.4, 0), (17, 1.0, -3), (18, 3.4, 0), (24, 1.6, -3), (28, 1.6, 0), (30, 1.9, -1)):
            if g_("bouquet", q): P("bouquet", bq(cq(q), d * q16), t(b, q), v)
        if "pollen" in on: [P("pollen", PO[i % 4], t(b, i) + (.012 if i % 2 else 0), (-2, -9, -4, -7)[i % 4] + R.normal(0, .8), R.uniform(-.9, .9)) for i in range(32) if g_("pollen", i)]
        for q, dn, v, p in ((5, 0, 0, -.7), (11, 0, -1, .7), (17, 2, 0, -.7), (27, -2, -1, .7)):
            if g_("tiny", q) and not (n1 == "E" and q == 17): tiny(b, q, dn + dn0[nm(q)] + up, v, p)
        for q, n, v in ((3, X + 12, -7), (9, X + 12, -7), (15, Y, -6), (19, X2, -5), (21, X2 + 12, -4), (23, X2, -6), (25, X2 + 12, -5), (28, X2, 0), (29, X2 + 12, 0), (30, Y2, -1), (31, Y2 + 12, 0)):
            if g_("hop", q): P("hop", hop(n), t(b, q), v, (-.5, .5)[int(q) % 2]); P("hop", hop(n + (7 if q in (29, 31) else 0), .1), t(b, q), v - 6, (.8, -.8)[int(q) % 2])
        for i, k, v in ((2, 0, -3), (5, 1, -8), (10, 0, -3), (13, 1, -8), (14, 2, -5), (18, 0, -3), (21, 1, -8), (22, 2, -6), (26, 0, -3), (29, 1, -6), (30, 0, -4), (31, 1, -8)):
            if g_("drop", i): P("drop", DR[k], t(b, i), v, .4)
        [P("leaf", K["leaf"], t(b, q), -1, -.4) for q in (4, 12, 20, 28) if g_("leaf", q)]
        if "choir" in on:
            z_ = min(stop, off.get("choir", 99)); a_ = on["choir"]
            if a_ < min(16, z_): P("choir", choir(cq(0), (min(16, z_) - a_) * q16 + .001), t(b, a_))
            if z_ > 16: P("choir", choir(cq(16), (z_ - max(16, a_)) * q16), t(b, max(16, a_)))
        [P("jing", K["jing"], t(b, q), v, .3) for q, v in ((8, 0), (24, 0), (20, -7), (28, -5), (12, -8)) if g_("jing", q)]
        for q, v, u_ in ((0, 0, 0), (6, -2, 0), (10, -5, 1), (12, -1, 0), (18, 0, 0), (22, -4, 1), (26, -5, 0), (28, -1, 0), (30, -3, 1)):
            if g_("strum", q): c = cq(q); P("strum", strum((rq(q) + 24, c[1], c[2], c[3]), 1, .8, bool(u_)), t(b, q), v, 0)
        if g_("bee", 18): P("bee", bee(X2 - 12, Y2 - 12, 12 * q16, -.9, .9), t(b, 19), 0)
    KEYS = ("first", "root", "soil", "bouquet", "pollen", "stem", "tiny", "hop", "drop", "leaf", "choir", "jing", "strum", "bee"); ALLK = {k: 0 for k in KEYS}
    # ---- サビ1（0〜7小節）: 歌だけで始まって、うそのたびに、1輪ずつ
    on = {}
    for b, new in ((0, (("first", 6), ("root", 12), ("soil", 18), ("bouquet", 28))), (2, (("pollen", 6), ("stem", 12), ("tiny", 17), ("hop", 28))), (4, (("drop", 6), ("leaf", 12), ("choir", 18), (None, 28))), (6, (("jing", 6), ("strum", 12), ("bee", 18), (None, 28)))):
        now = {k: 0 for k in on}
        for k, q in new:
            open_(b, q + (1.4 if b == 6 and q == 18 else 0), q == 28)
            if k: now[k] = q; on[k] = 1
        block(b, now, 32 if b < 6 else 29)
    # ---- 1番（8〜15小節）: つま先で歩くような低い音。花の名前が出るたびに、その花の音
    for b, rt, ev in ((8, "B1", ((0, 2, 0), (3, 1.4, 0), (11, 1.4, 3), (14, 1.6, 5), (19, 2, 0), (27, 1.4, 3), (29, 2, 5))), (10, "B1", ((0, 2, 0), (3, 1.4, 0), (9, 1.4, 3), (14, 2.4, -2), (19, 2, -2), (27, 3, -2))), (12, "G1", ((0, 2, 0), (3, 1.4, 0), (14, 1.6, 7), (19, 2, 0), (23, 1.4, 7), (30, 1.8, 2))), (14, "F#1", ((0, 2, 0), (3, 1.4, 0), (11, 1.4, 7), (15, 1.6, 10), (19, 2, 0), (23, 1.4, 4), (27, 1.4, 7), (30, 1.8, 0)))):
        [P("root", root(N_(rt) + k, d * q16), t(b, q), -1) for q, d, k in ev]; [P("pollen", PO[i % 4], t(b, i) + (.012 if i % 2 else 0), (-3, -99, -6, -9)[i % 4] + R.normal(0, .8), R.uniform(-.9, .9)) for i in range(32) if i % 4 != 1]; [stem(b, q, -3) for q in (8, 24)]; [soil(b, q, v) for q, v in (((0, -1), (18, -2)) if b < 12 else ((0, -1), (6, -4), (18, -1), (22, -4)))]; [P("drop", DR[k], t(b, i), v, .4) for i, k, v in ((6, 0, -4), (14, 2, -6), (22, 0, -4), (30, 1, -5))]
    [P("first", first(n), t(b, q), v, .25) for b, q, n, v in ((8, 29, "F#6", -3), (8, 31, "D6", -5), (10, 9, "A5", -5), (10, 30, "E6", -4), (12, 14, "B5", -4), (14, 16, "C#6", -4), (14, 31, "F#6", -3))]; [P("bouquet", bq(CH[c][1], d * q16), t(b, q), v) for b, q, c, d, v in ((8, 11, "B", 1, -5), (8, 28, "B", 1.4, -4), (10, 13, "B", 1, -5), (12, 15, "G", 1, -5), (14, 15, "F#", 1, -5))]
    tu = st(T.sing([(.1, .34, "B4", "わ", "/")], .8, "cute", seed=25, formant=1.2))[int(.09 * SR):int(.46 * SR)]; tul = lambda b, q, base=0, v=0.0: [P("tulip", fade(semi(tu, k + base), 2, 60), t(b, q) + d, v + g, p) for k, d, g, p in ((5, 0, 0, 0), (0, .008, -4, -.7), (12, .02, -5, .7))]; tul(11, 2); [open_(b, q) for b, q in ((11, 2), (12, 8), (13, 8), (14, 8))]
    vi = lambda n: far(first(n, 1, 1.6), .25, 2.2); [P("sumire", vi(n), t(12, 8) + i * .05, -i, (-.6, .6, 0)[i]) for i, n in enumerate(("D6", "A6", "E6"))]; P("mimosa", mimosa(1), t(13, 8), 0); P("mimosa", mimosa(2), t(13, 13), -5); P("daisy", strum(("F#4", "C#5", "E5", "A5"), 1, 1.4), t(14, 8), 0); P("daisy", strum(("A4", "C#5", "F#5"), 1, 1.0, True), t(14, 13), -4)
    for b, q, dn, v, p in ((9, 13, 0, -4, .7), (11, 14, 2, -3, -.7), (13, 13, 0, -4, .7), (15, 14, 2, -3, -.7)): tiny(b, q, dn, v, p)
    # ---- 16〜19小節: 信号も、道も、車も。街ぜんぶが、春になっていく
    for b, c in ((16, "E"), (17, "F#"), (18, "G"), (19, "A")):
        rt = CH[c][0]; stop = 16 if b < 19 else 13; [soil(b, q, v) for q, v in ((0, 0), (4, -3), (8, -1), (12, -3)) if q < stop]; [P("root", root(rt, d * q16), t(b, q)) for q, d in ((1.3, 2.4), (5.3, 2.4), (9.3, 2.4), (13.3, 2.4)) if q < stop]; [stem(b, q, v) for q, v in (((4, -4), (12, -2)) if b < 18 else ((4, -2), (8, -4), (10, -6), (12, -1))) if q < stop]
        [P("pollen", PO[i % 4], t(b, i), (-2, -9, -4, -7)[i % 4] + (b - 16), R.uniform(-.9, .9)) for i in range(stop)]; P("choir", choir(CH[c][1], stop * q16), t(b), -1 + (b - 16) * .7); [P("strum", strum((rt + 24, *CH[c][1][1:]), 1, .8, bool(u_)), t(b, q), v) for q, v, u_ in ((0, -2, 0), (6, -4, 1), (8, -3, 0), (14, -5, 1)) if q < stop]
        X, Y = XY[c]; [P("hop", hop(n), t(b, q), v + (b - 16), p) for q, n, v, p in ((2, X, -8, -.5), (3, X + 12, -8, .5), (7, Y, -8, -.5), (10, X, -7, .5), (11, X + 12, -7, -.5), (15, Y + 12, -8, .5)) if q < stop]
    open_(16, 8); open_(17, 0); open_(17, 12); open_(19, 13, False); P("first", first("A6"), t(19, 13), 0, .25); P("bee", bee("B3", "E4", 1.5, .9, -.9), t(18, 8), 0)
    # ---- サビ2（20〜27小節）: 満開
    TU = {"G": 5, "F#": 4, "F": 3, "E": 2}
    for b in (20, 22, 24, 26): open_(b, 0, True); block(b, ALLK); open_(b, 28, b % 4 == 2); P("mimosa", mimosa(b), t(b, 28), -3); P("tulip", fade(semi(tu, TU[names(b)[0]] + 5), 2, 60), t(b, 29.5), -2, -.5); P("sumire", vi(XY[names(b)[0]][1] + 12), t(b, 6), -5, .7)
    P("cym", cym(), t(20), 0, .2)
    # ---- 28〜35小節: 花が、まねをする（小さな声の合唱が、「きらい」の節を返す）。うしろの4小節は、太鼓が半分の速さ
    FW = "き ら い き ら い き ら い だ い き ら い".split(); FL = {28: PA[0], 30: PA[2], 32: PA[0], 34: PA[2]}
    for k, (dn, sd_, v, p) in enumerate(((0, 51, 0, 0), (12, 52, -6, -.7), (-5, 53, -5, .7))):
        N = [(t(b, q), 1.9 * q16, N_(n) + dn - ((1 if b in (28, 32) else 0) if q >= 16 else 0), w, "0") for b, pp in FL.items() for q, w, n in zip(G, FW, pp.split()) if not (b >= 32 and q in (12, 14, 16))]; N = [(a - t(28) + .1, *e) for a, *e in N]; P("flowers", st(T.sing(N, 14.0, "cute", seed=sd_, formant=1.36)), t(28) - .1, v, p)
    open_(28, 0, True); block(28, ALLK); open_(30, 0, True); block(30, ALLK, 28); P("bee", bee("D4", "G4", 1.3, -.9, .9), t(29, 8), 2)
    for b in (32, 34):
        n1, n2 = names(b); open_(b, 0, True); block(b, {k: 0 for k in ("pollen", "hop", "drop", "leaf", "choir", "jing", "strum", "tiny")}, 32 if b == 32 else 26); [soil(b, q, v) for q, v in ((0, 1), (10, -2), (16, 0), (22, -2)) if b == 32 or q < 26]; [stem(b, q, 2) for q in (8, 24)]; [P("root", root(CH[c][0], d * q16), t(b, q), 1) for q, d, c in ((1.3, 8, n1), (11, 4.4, n1), (17.3, 6, n2), (23.3, 6 if b == 32 else 2.6, n2))]; [P("bouquet", bq(CH[c][1], d * q16), t(b, q), v) for q, d, c, v in ((0, 5.4, n1, 1), (6, 1.4, n1, -2), (10, 4.4, n1, 0), (16, 5.4, n2, 1), (22, 2.6, n2, -1))]; P("mimosa", mimosa(b), t(b, 12), 0)
    [tul(b, q, k, 0) for b, q, k in ((32, 12, 0), (32, 14, 3), (33, 0, 7), (34, 12, -2), (34, 14, 1), (35, 0, 5))]; [stem(35, q, v) for q, v in ((4, -4), (5, -7), (6, -2), (8, 0))]; close_(35, 11)
    # ---- 2番a（36〜43）: えらそうな足どりの低い音。うわさ話のみつばち
    for b, ev in ((36, ((0, 2.4, 0), (4, 1.4, 12), (8, 2.4, 7), (12, 1.4, 12), (16, 2.4, 0), (20, 1.4, 12), (24, 1.6, 7), (28, 2.4, 11))), (38, ((0, 2.4, 0), (4, 1.4, 12), (8, 2.4, 7), (12, 1.4, 10), (16, 2.4, 0), (20, 1.4, 12), (24, 1.6, 7), (28, 2.4, 3))), (40, ((0, 2.4, 0), (4, 1.4, 12), (8, 2.4, 7), (12, 1.4, 12), (16, 2.4, 0), (20, 1.4, 10), (24, 1.6, 7), (28, 2.4, 5))), (42, ((0, 2.4, 0), (4, 1.4, 12), (8, 2.4, 7), (12, 1.4, 12), (16, 3, 0), (24, 1.4, 12), (28, 1.4, 7)))):
        rt, c = CH[names(b)[0]]; [P("root", root(rt + k, d * q16), t(b, q), -.5) for q, d, k in ev]; [soil(b, q, v) for q, v in ((0, 0), (14, -4), (16, -1), (26, -3))]; [stem(b, q, v) for q, v in ((8, -1), (24, -1), (31, -8))]; [P("strum", strum((c[1], c[2], c[3]), 1, .5, i % 2 == 1), t(b, q), v, .2) for i, (q, v) in enumerate(((2, -2), (6, -3), (10, -2), (14, -3), (18, -2), (22, -3), (26, -2), (30, -3)))]
        [P("pollen", PO[i % 4], t(b, i) + (.012 if i % 2 else 0), (-3, -10, -4, -8)[i % 4] + R.normal(0, .8), R.uniform(-.9, .9)) for i in range(32)]; X, Y = XY[names(b)[0]]; [P("hop", hop(n), t(b, q), v, p) for q, n, v, p in ((9, Y, -5, .5), (10, X + 12, -4, -.5), (28, X, -3, .5), (29, Y, -3, -.5), (30, X + 12, -2, .5))]; [P("bouquet", bq(c, .8 * q16), t(b, q), -5) for q in (7, 23)]
    [P("bee", bee(a, z, d, p, -p), t(b, q), v) for b, q, a, z, d, p, v in ((37, 10, "D4", "F#4", .7, -.9, 0), (39, 12, "C#4", "E4", .5, .9, 0), (41, 12, "B3", "G4", .6, -.9, 0), (42, 0, "E4", "B3", 1.2, .9, -2))]; [open_(b, q, False, -1) for b, q in ((37, 2), (38, 8), (40, 8), (41, 4))]; tul(39, 10, -1, -3); P("mimosa", mimosa(41), t(41, 10), -2); [close_(43, q) for q in (8, 11, 13, 15)]
    # ---- 2番b（44〜51）: きみのまわりだけ、いつも冬。花の音は、ひとつもない。雪をふむ足音と、氷の音
    P("cold", cold(t(54) - t(43, 12)), t(43, 12), 0); [P("crunch", crunch(k), t(b, q) + R.normal(0, .008), -k % 2 * 2, (-.15, .15)[k % 2]) for k, (b, q) in enumerate((b, q) for b in range(44, 52) for q in (0, 8) if (b, q) not in ((51, 8),))]
    [P("choir", choir(CH[c][1], 2 * s.b * 4, 300, 700), t(b), -1) for b, c in ((44, "B"), (46, "G"), (48, "E"))]; P("choir", choir(CH["A"][1], 2 * s.b * 4 + .1, 300, 300), t(50), 0); [P("root", root(n, 7.2 * s.b, None, 3), t(b, .5), -6) for b, n in ((44, "B1"), (46, "G1"), (48, "E1"), (50, "A1"))]
    [P("ice", far(first(n, 1, 2.2), .4, 3.0), t(b, q), v, p) for b, q, n, v, p in ((44, 0, "F#6", 0, -.6), (45, 0, "C#7", -4, .6), (45, 14, "D6", -3, 0), (46, 0, "A6", -1, -.6), (47, 8, "F#6", -2, .5), (47, 14, "B6", -5, -.4), (48, 8, "G6", -2, .6), (49, 10, "D7", -5, -.6), (50, 0, "E6", -1, .4), (50, 6, "B6", -3, -.5), (50, 12, "A6", -2, .6), (51, 2, "C#7", -4, -.3), (51, 8, "D7", -3, .3))]; [P("jb", JB, t(b, q), v, .4) for b, q, v in ((44, 4, -4), (45, 4, -4), (46, 4, -3), (47, 4, -3), (48, 4, -3), (49, 4, -2), (50, 4, -2), (51, 4, -1))]
    [P("heart", heart(), t(b, q), v) for b, q, v in ((49, 8, -8), (49, 10, -12), (50, 0, -6), (50, 2, -10), (50, 8, -4), (50, 10, -8), (51, 0, -3), (51, 2, -7), (51, 6, -2), (51, 8, -6), (51, 12, -1), (51, 14, -5))]
    # ---- 52〜55小節: 「好きだよ」。……花は、ひとつも、ひらかなかった
    P("choir", choir(CH["G"][1], 4 * s.b, 60, 300), t(52), 1); P("choir", choir(CH["A"][1], 4 * s.b, 200, 20), t(53), 2); P("root", root("G1", 3.6 * s.b, None, 3), t(52), -3); P("root", root("A1", 3.7 * s.b, None, 3), t(53), -2); [P("ice", far(first(n, 1, 2.2), .4, 3.0), t(b, q), v, p) for b, q, n, v, p in ((52, 0, "A6", 0, -.5), (52, 10, "D6", -2, .5), (53, 10, "E6", 0, 0))]; P("puff", eq(nz(.5, 7), bp(2500, 12000)) * (np.linspace(0, 1, int(.5 * SR)) ** 3)[:, None].astype(F) * .5, t(54) - .5, 2, 0)      # ひらく前の、すう息だけ
    [P("heart", heart(), t(b, q), v) for b, q, v in ((54, 12, -2), (54, 14, -6), (55, 2, 0), (55, 4, -4), (55, 8, 1), (55, 10, -3), (55, 13, 3))]
    # ---- サビ3（56〜71・2半音上）: 「うそだ」。それも、うそ。花が、とまらない
    for b in (56, 58, 60, 62): open_(b, 0, True); block(b, ALLK, dense=b >= 60); [open_(b, q) for q in (6, 12)]; open_(b, 18, True, -3); open_(b, 28, b % 4 == 2); P("mimosa", mimosa(b), t(b, 28), -3); P("tulip", fade(semi(tu, TU[names(b)[0]] + 7), 2, 60), t(b, 29.5), -2, -.5); P("sumire", vi(XY[names(b)[0]][1] + 14), t(b, 6), -5, .7)
    for b in (64, 66, 68, 70):
        open_(b, 0, True); block(b, ALLK, dense=True); [open_(b, q, False, 1) for q in (6, 12)]; open_(b, 18, True, -2); open_(b, 28, True, -2); P("mimosa", mimosa(b), t(b, 12), -1); P("mimosa", mimosa(b + 1), t(b, 28), -2); n1, n2 = names(b); [P("ice", first(x + 26, 1, 1.4), t(b, q), v, p) for q, x, v, p in ((0, CH[n1][1][2], -2, -.7), (6, CH[n1][1][3], -3, .7), (12, CH[n1][1][1], -3, -.7), (18, CH[n2][1][3], -2, .7), (24, CH[n2][1][2], -3, -.5))]; P("choir", choir([x + 14 for x in CH[n1][1][1:]], 16 * q16, 20, 120, Aa), t(b), 0); P("choir", choir([x + 14 for x in CH[n2][1][1:]], 16 * q16, 20, 120, Aa), t(b, 16), 0); [P("jb", JB, t(b, q), v, .4) for q, v in ((0, -1), (4, -5), (8, 0), (12, -5), (16, -1), (20, -5), (24, 0), (28, -5))]
    P("cym", cym(), t(56), 1, .2); P("cym", cym(), t(64), 2, -.2); P("cym", cym(), t(68), 0, .2)
    for k, (dn, sd_, v, p) in enumerate(((12, 54, -4, .6), (-5, 55, -4, -.6))):
        N = [(t(b, q), 1.9 * q16, N_(n) + dn + 2, w, "0") for b, pp in ((64, PA[0]), (68, PA[2])) for q, w, n in zip(G, FW, pp.split()) if q >= 18]; N = [(a - t(64) + .1, *e) for a, *e in N]; P("flowers", st(T.sing(N, 10.0, "cute", seed=sd_, formant=1.36)), t(64) - .1, v, p)
    # ---- 72〜75小節: 花にうもれて、きみが見えない（満開の音が、花の向こうへ、こもる）
    for b in (72, 74): block(b, {k: 0 for k in ("root", "soil", "bouquet", "pollen", "choir", "strum", "hop", "first", "tiny")}, 32 if b == 72 else 30, dense=True)
    [P("heart", heart(), t(b, q), v) for b in (72, 73, 74, 75) for q, v in ((0, 0), (2, -4), (8, -1), (10, -5))]
    # ---- サビ4（76〜81）: 「聞いて 聞いて 聞いて」。1つ言うごとに、花が閉じる（サビ1の、うらがえし）
    left = dict(ALLK)
    for b, cl in ((76, (("bee", 0), ("jing", 6), ("leaf", 6), ("strum", 12), ("choir", 18))), (78, (("drop", 0), ("hop", 6), ("tiny", 12), ("stem", 18), ("pollen", 18))), (80, (("bouquet", 6), ("soil", 12), ("root", 18)))):
        block(b, dict(left), 32 if b < 80 else 28, dict(cl))
        for k, q in cl: left.pop(k, None)
        [close_(b, q) for q in sorted({q for _, q in cl} - {0})]
    # ---- すき（82〜）: はじめて、帰る家の和音。花は、咲かない。花びらが散って、1輪めだけが残る
    P("home", pad(sum(pan(st((np.sin(2 * np.pi * hz(N_(n)) * t_(3.2) + .8 * np.exp(-t_(3.2) / .3) * np.sin(2 * np.pi * hz(N_(n)) * t_(3.2))) * np.exp(-t_(3.2) / 1.1)).astype(F)), p) * .3 for n, p in (("D3", 0), ("A3", -.4), ("D4", .4), ("F#4", -.6), ("A4", .6))), int(3.2 * SR)), t(TRUTH, 9.8)); P("choir", choir(("D4", "F#4", "A4", "D5"), t(88) - t(82, 9), 400, 900), t(TRUTH, 9), 1); P("choir", choir(("D4", "G4", "B4", "D5"), 8 * s.b, 500, 600), t(88), 1); P("choir", choir(("C#4", "E4", "A4", "D5"), 4 * s.b, 400, 300), t(90), 1); P("choir", choir(("D4", "F#4", "A4", "E5"), t(95, 8) - t(91), 400, 2200), t(91), 1)
    [P("root", root(n, d * s.b, None, 3), t(b), -5) for b, n, d in ((85, "D2", 11), (88, "G1", 7.6), (90, "A1", 3.8), (91, "D2", 12))]
    [P("first", first(n, 1, 2.0), t(b, q), v, .25) for b, q, n, v in ((83, 3, "A5", -2), (83, 9, "D6", -1), (83, 15, "F#6", -2), (84, 5, "E6", -3), (84, 11, "D6", 0), (87, 4, "A5", -3), (87, 9, "F#6", -2), (89, 8, "B5", -3), (89, 12, "D6", -2), (92, 0, "D6", 0), (92, 9, "A5", -3), (93, 2, "F#6", -2), (93, 11, "E6", -3), (94, 4, "D6", -1))]
    [P("strum", strum(c, 1, 1.6), t(b, q), v, -.1) for b, q, c, v in ((85, 0, ("D3", "A3", "D4", "F#4"), 0), (86, 0, ("D3", "A3", "E4", "F#4"), -2), (87, 0, ("D3", "A3", "D4", "F#4"), -2), (88, 0, ("G3", "B3", "D4", "G4"), 0), (89, 0, ("G3", "B3", "D4", "A4"), -2), (90, 0, ("A3", "C#4", "E4", "B4"), 0), (91, 0, ("D3", "A3", "D4", "F#4"), 0), (92, 8, ("D3", "A3", "E4", "A4"), -4))]
    [P("crunch", crunch(k + 30), t(b, q), -4, p) for k, (b, q, p) in enumerate(((88, 0, -.1), (88, 8, .1), (89, 0, 0)))]; P("puff", PF[0], t(93, 0) - .09, 0, 0); P("sumire", vi("A6"), t(93, 0), -2, .4); P("sumire", vi("D7"), t(93, 0) + .06, -5, -.4)      # 雪の下の、ほんものの1輪
def petals(x, src):      # 花びら: 満開の音を小さく切って、上から下へ、左右にゆれながら落とす
    r = np.random.default_rng(3); o = np.zeros((s.n, 2), F); t0 = s.t(TRUTH, 11) - s.o
    for k in range(190):
        u = (k / 190) ** 1.5; L_ = int(r.uniform(.05, .16) * SR); a = r.integers(len(src) - L_ * 2); g = src[a:a + int(L_ * 1.6)]; g = semi(g, 5 - 14 * u + r.uniform(-1.5, 1.5)); L2 = len(g); g = g * np.hanning(L2)[:, None].astype(F); q = int((t0 + u * 5.2 + r.uniform(0, .1)) * SR); p = np.sin(k * .55) * .9
        if 0 <= q and q + L2 < s.n: o[q:q + L2] += pan(g, p) * (1 - u) ** 1.3
    return o
def mixdown(V, out, log=print):
    t = s.t; lv = lambda x, L_, k: FM.lv(k, x, L_); I = lambda sec: int((sec - s.o) * SR); has = lambda a, z: I(t(a)) >= 0 and I(t(z)) <= s.n
    kt = sorted(set(KT)); D_ = lambda x, a=.5, h=.02, r=.12: s.duck(x, kt, a, h, r); rv = lambda x, a, sec, **k: x + hall(x, sec, **k)[:s.n] * a
    LV = dict(soil=-17.5, stem=-20, root=-19.5, first=-24.5, bouquet=-23, pollen=-32, tiny=-26, hop=-26, drop=-32, leaf=-33, choir=-29, jing=-33, strum=-27, bee=-31, puff=-31, swirl=-34, boom=-25, tulip=-27, sumire=-30, mimosa=-32, daisy=-25, flowers=-18, home=-22, crunch=-27, ice=-25, cold=-33, jb=-34, heart=-21, cym=-29)
    FX = {"root": lambda x: D_(body(x, BODY), .92, .015, .045), "soil": lambda x: eq(x, pk(95, 5, .8)), "stem": lambda x: rv(x, .08, .8, lo=600), "first": lambda x: rv(x, .4, 2.8, lo=600, hi=12000), "bouquet": lambda x: D_(rv(ott(x, .3), .12, 1.4, lo=500), .5), "pollen": lambda x: rv(x, .1, 1.0), "tiny": lambda x: rv(ott(eq(x, hp(400)), .3), .2, 1.6, lo=700, pre=25), "hop": lambda x: rv(x, .2, 1.6, lo=700), "drop": lambda x: rv(x, .1, .8), "leaf": lambda x: rv(x, .12, 1.0), "choir": lambda x: D_(far(eq(x, hp(220)), .5, 3.2)[:s.n], .55, .02, .16), "jing": lambda x: rv(x, .18, 1.4), "strum": lambda x: D_(rv(x, .14, 1.4, lo=400), .35), "bee": lambda x: rv(x, .18, 1.6, lo=400), "puff": lambda x: rv(x, .25, 1.6), "swirl": lambda x: rv(x, .5, 3.0, hi=13000), "tulip": lambda x: rv(x, .22, 1.8), "sumire": lambda x: rv(x, .3, 2.8), "mimosa": lambda x: rv(x, .45, 3.0, lo=1200, hi=13000), "daisy": lambda x: rv(x, .25, 2.2), "home": lambda x: rv(x, .35, 3.4, lo=250), "ice": lambda x: rv(x, .3, 3.6, lo=700, hi=13000), "crunch": lambda x: rv(x, .12, 1.4, lo=500), "jb": lambda x: rv(x, .3, 2.4, lo=1500, hi=13000), "cym": lambda x: rv(x, .1, 2.0, lo=900),
          "flowers": lambda x: rv(ott(clip(eq(x, hp(300)) * neo.mem("fl_pk", lambda: 1 / (np.abs(x).max() + 1e-9)), 4, .8), .35), .1, 1.2, lo=700, pre=18)}
    RP = {"choir": [(0, 0), (44, 4), (56, 0), (82, 5)], "first": [(0, 0), (82, 3)], "strum": [(0, 0), (36, 2), (44, 0), (82, 5)], "root": [(0, 0), (56, 0)], "puff": [(0, 0), (54, 0), (76, 3)], "ice": [(0, 2), (56, -5)]}
    G_ = FM.tracks(LV, FX, RP, lambda k: "drum" if k in ("soil", "stem") else ("free" if k in ("root", "boom", "flowers", "home", "heart") else "mus"), DLV)
    ld = lv(eq(st(vox(V["lead"])), *VEQ), VLV, "lead"); sd = {k: lv(eq(st(vox(V[k], 4, .4)), hp(230), hs(5000, 1.5)), -18, k) for k in ("dl", "dr")}; dbl = pan(sd["dl"], -.92) + pan(sd["dr"], .92); hs_ = lv(eq(st(vox(V["hs"], 2, .3)), hp(230)), -18, "hs"); wh = lv(eq(st(V["wh"]), hp(1300)), -18, "wh")
    near = s.ramp([(0, -2), (t(8), 0), (t(16), 2), (t(20) - .02, 2), (t(20), 0), (t(24), 3), (t(26), 0), (t(44), 0), (t(45), 6), (t(53, 8), 6), (t(53, 15), -50), (t(54, 6), -50), (t(54, 7.9), 3), (t(56) - .02, 3), (t(56), 0), (t(72), 3), (t(76), 0), (t(81, 14), 0), (t(82, 4), -50), (t(83, 12), -50), (t(84), 7), (s.full, 7)])      # 「すき」だけは、響きのない、耳もとの声
    vr = s.ramp([(0, 0), (t(44), 0), (t(45), -.8), (t(55), 0), (t(56) - .05, 0), (t(56), .4), (t(72) - .05, .4), (t(72), 1), (t(76), 0), (t(82), 0), (t(82, 4), 1.5), (t(84), 1), (t(85), -.5), (s.full, -.5)]); ld = ld * vr
    vo = ld + dbl * dB(-6) + hs_ * dB(-6.5) + wh * dB(-12) + lv(eq(st(V["hn"]), hp(1500)), -18, "hn") * dB(-3.5); vo += hall(ld + hs_ * .4, 2.0, 30, 420, 7500)[:s.n] * .07 * near + tin(ld, 1.0, 2.0, .12)[:s.n] * .03 * np.minimum(near, 1)
    e = envf(vo, 5, 140); e = np.clip((20 * np.log10(e + 1e-6) + 34) / 14, 0, 1); mus = G_.pop("mus"); mid = eq(mus, bp(750, 5200, 1)); mus = mus - mid * (1 - dB(-4.5 * e))[:, None].astype(F); del mid; wd = pan(pad(warp(eq(mus, hp(500)), 5, .31, .6, 11), s.n), 0, 1.5) * np.array([1, -1], F); mus = mus + wd * .2; del wd
    mx = clip(G_.pop("drum", 0), 1.5, .5) + G_.pop("free", 0) + mus; q2 = int(q16 * SR / 2)
    for b in (22, 58, 66):      # 「ちがう」「まって」のたびに、音楽が、つまずく
        if has(b, b + 2):
            for q in (4.5, 10.5, 16.5): i = I(t(b, q)); c = fade(mx[i - q2:i], 1.5, 1.5); mx[i:i + 3 * q2] = np.concatenate([c, c, c * .8])
    def shut(a, z, F0, U0, g):      # 音楽を、まぶたの向こう・花の向こうへ
        if has(a, z): i, j = I(t(a)), I(t(z)); u = np.arange(j - i) / SR; f = np.interp(u, U0, F0); mx[i:j] = sweep(sweep(mx[i:j], f, "lp", .75), f, "lp", .7) * dB(g)
    shut(24, 26, [15000, 420, 420, 700], [0, .05, t(25, 11) - t(24), t(26) - t(24) - .01], 1.5); shut(72, 76, [15000, 520, 380, 420, 900], [0, .08, 2.0, t(75) - t(72), t(76) - t(72) - .01], 0)
    src = eq(mx[I(t(64)):I(t(68))], hp(700, 3)) if has(64, 68) else None
    g = s.ramp([(0, 1), (t(2), 0), (t(6), -1.2), (t(8) - .02, -1.2), (t(8), 2.2), (t(16) - .02, 2.2), (t(16), 0), (t(19, 13.2), 0), (t(19, 14), -40), (t(20) - .004, -40), (t(20), 0), (t(28) - .02, 0), (t(28), 2), (t(35, 10.5), 2), (t(35, 11), -16), (t(36) - .004, -16), (t(36), 1.5), (t(43, 15), 1.5), (t(44), 3), (t(54) - .01, 3), (t(54) + .006, -110), (t(54, 7.6), -110), (t(54, 8), 0), (t(55, 14), 0), (t(55, 14.4), -60), (t(56) - .004, -60), (t(56), 0), (t(75, 14), 0), (t(75, 14.4), -30), (t(76) - .004, -30), (t(76), .5), (t(81, 13), 1), (t(82, 0), -60), (t(82, 7.5), -60), (t(82, 8.5), 0), (t(84), 2), (s.full, 2)]); mx = mx * g
    if src is not None: mx = mx + lv(rv(petals(mx, src), .5, 3.0, lo=700), -27, "petals")
    FM.loud(vo, mx, ((0, 2), (2, 4), (4, 6), (6, 8), (8, 12), (12, 16), (16, 20), (20, 24), (24, 28), (36, 40), (40, 43), (44, 48), (48, 50), (52, 54), (56, 60), (60, 64), (64, 68), (68, 72), (72, 75), (76, 78), (78, 80), (80, 82), (85, 88), (88, 92)), log)
    return FM.finish(mx + vo, out, TONE, 1500), vo
BODY = 1.3; VLV = -12.2; VEQ = [pk(2700, -2.0, .7), hs(5500, -1.5)]; DLV = {}; TONE = [ls(95, -.5), pk(260, -1.0, .8), hs(9500, 1.0)]
if __name__ == "__main__" and "mix" in sys.argv:
    t0 = time.time(); V = voices(); print("歌", round(time.time() - t0), "秒", flush=True); band(V); print("音の種類", len(s.T) + 5, "作るのに", round(time.time() - t0), "秒", flush=True); y, vo = mixdown(V, sys.argv[sys.argv.index("mix") + 1]); print("長さ", round(len(y) / SR, 1), "秒", round(time.time() - t0), "秒")
if __name__ == "__main__" and "words" in sys.argv:
    x = st(T.sing(ALL + SUKI, TOT, "cute", seed=2, hCons=3.0, sCons=1.8)); q = vox(x); q = q / np.abs(q).max()
    for a, z in ((0, 4), (4, 8), (8, 12), (12, 16), (16, 20), (36, 38), (38, 40), (40, 42), (42, 44), (44, 46), (46, 48), (48, 50), (52, 54), (54, 56), (56, 58), (58, 60), (60, 62), (62, 64), (64, 66), (66, 68), (68, 70), (70, 72), (72, 75), (76, 78), (78, 80), (80, 82), (82, 84), (85, 88), (88, 90), (90, 93)): print(f"{a}-{z}: {words(q, max(0, s.t(a) - .25), s.t(z))}", flush=True)
    print("長さ", round(TOT, 1))
