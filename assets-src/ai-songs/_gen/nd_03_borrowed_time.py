#!/usr/bin/env python3
# nd-03「Borrowed Time」（仮）— 重音テト（クリア）。120（1拍＝ちょうど0.5秒）・ハ長調から、2度ずつ上がって、1周して、ハ長調へ帰る
# 世界: 1日は 86400秒。きみの時計が、今夜止まるという。だから、街じゅうのドアをたたいて、86400人から、1秒ずつ借りる。きみに、もう1日をつくるために
# 決まり（曲のしくみ）:
#   1. 本物の1秒を、6回借りる。どの場面も、ふつうの4小節より、ちょうど1秒（2拍）短い。次の場面が、1秒早く来る
#   2. 1秒（second）借りるたびに、調が、長2度（major second）上がる。6回で、ちょうど1オクターブ。時計が、ひとまわりする（ハ→ニ→ホ→嬰ヘ→変イ→変ロ→ハ）
#   3. 借りるたびに、音をひとつ、もらう。もらった6つの音は、さいごに、ぜんぶ重なって、夜明けの和音になる（ハ・ト・ホ・ロ・ニ・嬰ヘ）
#   4. さいごに、借りた6秒が、まとめて返ってくる。その間だけ、時計の音は、ひとつも鳴らない。そのあとの言葉は「おはよう」だけ
#   5. 細かい音は、機械の腕時計と同じ速さ（1秒に8回）
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools/neo"))
from voice import *
import neo
W = "/tmp/nd3"; os.makedirs(W, exist_ok=True)
SEG = [8, 14, 14, 14, 14, 14, 14, 12, 8]; ST_ = np.concatenate([[0], np.cumsum(SEG)]); I_, P1, P2, P3, P4, P5, P6, RET, END_ = range(9); KEY = {P1: 0, P2: 2, P3: 4, P4: 6, P5: 8, P6: 10}
class Clock(Song):
    def t(s, seg, step=0.0): return s.head + (ST_[seg] + step / 4) * .5
s = Clock(120, 0); s.n = int((s.t(9) + .3) * SR); T = Teto(); R = np.random.default_rng(13); TOT = s.n / SR; q16 = .125
N_ = lambda n: float(n2m(n) if isinstance(n, str) else n)
t_ = lambda sec: np.arange(int(sec * SR)) / SR
osc = lambda f, ph=0.0: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, np.shape(f))) / SR + ph)
nz = lambda sec, seed=1: np.random.default_rng(seed).standard_normal((int(sec * SR), 2)).astype(F)
# ==================== 歌 ====================
def LP(seg, ws, ps, st_, fl={}, end=3, gap=3.2):      # st_: 16分の番号。長さは次の音まで（長くて gap、さいごは end）
    W_, P_ = ws.split(), ps.split(); assert len(W_) == len(P_) == len(st_), (ws, len(W_), len(P_), len(st_)); return [(s.t(seg, a), min((st_[i + 1] - a) if i + 1 < len(st_) else end, gap if i + 1 < len(st_) else 99) * q16 * .97, N_(p), w, fl.get(i, "")) for i, (w, p, a) in enumerate(zip(W_, P_, st_))]
CALL0 = LP(I_, "い ち びょ お だ け", "G4 C5 C5 B4 A4 G4", [2, 4, 6, 8, 9, 10], {}, 5)
A1 = LP(P1, "き み の と け い が こ ん や と ま る と き い て", "C4 C4 D4 E4 G4 G4 E4 D4 D4 C5 B4 A4 G4 E4 A4 G4 E4", [0, 1, 2, 4, 5, 6, 7, 10, 11, 12, 16, 17, 18, 19, 22, 23, 24], {9: "/"}, 3) + LP(P1, "わ た し ま ち じゅ う の ど あ を た た い た", "C4 D4 E4 G4 G4 A4 G4 E4 D4 E4 A4 G4 G4 C5 B4", [28, 29, 30, 32, 33, 34, 35, 36, 40, 41, 42, 46, 47, 48, 50], {13: "/"}, 5)
A2 = LP(P2, "ぱ ん や さ ん も え き ちょ お さ ん も", "F#4 F#4 A4 B4 B4 A4 F#4 F#4 A4 B4 B4 C#5 A4", [0, 2, 3, 4, 6, 7, 10, 12, 13, 14, 16, 17, 18], {}, 3) + LP(P2, "ね む れ な い ね こ も", "B4 B4 A4 F#4 A4 B4 D5 C#5", [22, 23, 24, 25, 26, 28, 30, 32], {6: "/"}, 4) + LP(P2, "ぽ けっ と の い ち びょ お を", "A4 A4 B4 C#5 D5 D5 E5 C#5 A4", [38, 39, 41, 42, 44, 45, 46, 48, 50], {}, 5)
A3 = LP(P3, "い ち びょ お だ け", "B4 E5 E5 D#5 C#5 B4", [0, 2, 4, 6, 7, 8], {1: "!"}, 3) + LP(P3, "か し て く だ さ い", "C#5 E5 E5 E5 F#5 G#5 E5", [16, 18, 20, 21, 22, 24, 26], {5: "!"}, 2) + LP(P3, "あ つ め て つ な い で き み の あ さ に す る", "B4 B4 C#5 E5 B4 C#5 E5 F#5 E5 E5 D#5 E5 F#5 G#5 F#5 D#5", [32, 33, 34, 36, 38, 39, 40, 42, 44, 45, 46, 48, 49, 50, 52, 53], {}, 3)
A4_ = LP(P4, "い ち びょ お だ け", "C#5 F#5 F#5 F5 D#5 C#5", [0, 2, 4, 6, 7, 8], {1: "!"}, 3) + LP(P4, "た り な い ん だ", "D#5 F#5 F#5 G#5 A#5 F#5", [16, 18, 20, 21, 22, 24], {4: "!"}, 3) + LP(P4, "せ か い じゅ お が き み に あ し た を く れ る", "C#5 C#5 D#5 F#5 F#5 D#5 C#5 D#5 F#5 G#5 A#5 G#5 F#5 D#5 F5 G#5", [32, 33, 34, 36, 37, 38, 40, 41, 42, 44, 46, 48, 49, 50, 52, 53], {10: "!"}, 3)
A6 = LP(P6, "み ん な が く れ た", "F5 F5 G5 F5 D5 F5 Bb5", [0, 2, 4, 6, 8, 10, 12], {6: "/"}, 4) + LP(P6, "あ し た だ よ", "G5 F5 D5 Eb5 C5", [18, 20, 22, 24, 26], {4: "~"}, 5) + LP(P6, "ほ ら め を あ け て", "Bb4 F5 D5 D5 Eb5 C5 A4", [34, 36, 41, 42, 44, 46, 48], {1: "/"}, 9)
MORN = LP(END_, "お は よ お", "G4 E5 E5 D5", [0, 2, 4, 6], {}, 9)
CNT = lambda oct_: LP(P5, "は ち ま ん ろ く せ ん よ ん ひゃ く びょ お", " ".join(p for p in ("Eb5 Eb5 Eb5 C5 Eb5 Eb5 Eb5 C5 Eb5 F5 G5 F5 Eb5 C5").split()), [0, 1, 2, 3, 6, 7, 8, 9, 12, 13, 14, 15, 18, 19], {}, 3) + LP(P5, "は ち ま ん ろ く せ ん よ ん ひゃ く びょ お", "Eb5 Eb5 Eb5 C5 Eb5 Eb5 Eb5 C5 Eb5 F5 G5 F5 Ab5 G5", [32, 33, 34, 35, 38, 39, 40, 41, 44, 45, 46, 47, 50, 51], {}, 4)      # 86400秒
def voices(show=False):
    V = {}; g = lambda N, seed=1, kind=os.environ.get("VK", "clear"), **o: st(T.sing(N, TOT, kind, seed=seed, **o)); CH = A3 + A4_ + A6
    V["lead"] = g(CALL0 + A1 + A2 + A3 + A4_ + CNT(0) + A6 + MORN, 2); V["cn"] = g(CNT(0), 9, glide=.03); V["dl"] = g(CH, 3, glide=.06); V["dr"] = g(CH, 4, glide=.035); V["wh"] = g(A1 + A2, 5, "soft", mode="whisper")
    V["hs"] = g([(a, d, p - (4 if round(p - k) % 12 in (4, 9, 11) else 3), w, "") for a, d, p, w, _ in CH for k in (KEY[[q for q in (P3, P4, P6) if a >= s.t(q) - .01][-1]],)], 8)
    if show: b = lambda a, z, k="lead", x=0, y=0: words(V[k], max(0, s.t(a, x) - .2), s.t(z, y)); print("声だけ:", b(0, 1), "|", b(P1, P1, y=27), "|", b(P1, P2, x=28), "|", b(P2, P2, y=36), "|", b(P2, P3, x=37), "|", b(P3, P3, y=30), "|", b(P3, P4, x=31), "|", b(P4, P4, y=30), "|", b(P4, P5, x=31), "|", b(P5, P6), "|", b(P6, RET), "|", b(END_, 9))
    return V

# ==================== 音 ====================
K = {}
def sound(f): K[f.__name__] = f(); return f
WT = [fade(eq(mixn(cut(semi(smp(n), k), .018, 12) * .8, cut(smp("elec_tick"), .006, 4) * .3), hp(4500, 3)), .1, 8) for n, k in (("hat_tap", 3), ("hat_gem", 5), ("hat_tap", 7), ("hat_star", 2))]; K["watch"] = WT[0]      # 腕時計
WC = [fade(eq(mixn(cut(semi(smp("Claves2_Hit_v2_rr1"), k), .06, 40), cut(smp("wood_click_f_rr1"), .02, 12) * .4), hp(1100, 3)), .2, 20) for k in (2, -1)]; K["wall"] = WC[0]      # 柱時計
@sound
def knock(): return fade(tin(clip(punch(mixn(eq(cut(smp("Cajon_hit3_f_rr1"), .12, 80), hp(190)), eq(cut(semi(smp("wood_click3_vl2"), -2), .04, 26), hp(700)) * .5), 6, -2), 5, .7), .2, 2.4, .14)[:int(.4 * SR)], .2, 160)
@sound
def pend():      # 大きな時計の、ふりこ（低い太鼓）
    u = t_(.27); f = 51 + 125 * np.exp(-u / .009) + 28 * np.exp(-u / .038); b = osc(f) * np.exp(-np.maximum(0, u - .04) / .08); a = eq(cut(semi(smp("HDrumL_Hit_v2_rr1"), -1), .14, 90), lp(1500)); c = eq(cut(smp("BrakeDrum1_YarnM_v2_rr1"), .02, 14), hp(1800)); return fade(clip(mixn(st(b.astype(F)) * .95, a * .3, c * .15), 6, .55), .2, 30)
@sound
def door():      # 街のドアが、いっせいに開く「バタン」（スネアのかわり）
    u = t_(.26); b = osc(178 + 70 * np.exp(-u / .01)) * np.exp(-u / .05); a = eq(cut(semi(smp("perc_door"), 4), .16, 100), hp(160)); n = eq(nz(.26, 8), bp(1500, 11000)) * np.exp(-u / .055)[:, None].astype(F); d = eq(cut(smp("sn_generic"), .16, 100), hp(250)); return fade(tin(clip(punch(mixn(st(b.astype(F)) * .5, a * .5, n * .2, d * .5), 5, 0), 5, .55), .14, 1.8, .1)[:int(.34 * SR)], .2, 90)
@sound
def shh(): return fade(eq(cut(smp("HiHat_HitO_rr2"), .15, 90), hp(6000, 3)), .4, 50)
def spring(n, d, v=1.0):      # ぜんまいの低音
    u = t_(d); f = hz(N_(n)); m = np.sin(2 * np.pi * f * 2 * u) * (1.6 * np.exp(-u / .06) + .35); x = np.sin(2 * np.pi * f * u + m) + .5 * np.sin(2 * np.pi * f * u); y = clip(st(x.astype(F)) * .55, 5, .8, asym=.08); return fade(sweep(y, 420 + 2600 * np.exp(-u / .06), "lp", .8), 3, 24) * v
def bead(n, sec=3.0, v=1.0):      # もらった1秒（ひと粒の、光る音）
    u = t_(sec); f = hz(N_(n)); o = np.zeros((len(u), 2)); r = np.random.default_rng(int(N_(n) * 3))
    for k, a, d in ((1, 1, 1.5), (2.005, .3, .8), (3.01, .18, .5), (4.2, .12, .22), (5.43, .08, .14), (8.9, .05, .06)):
        for c in (0, 1): o[:, c] += a * np.sin(2 * np.pi * f * k * (1 + (c - .5) * .0011) * u + r.uniform(0, 6)) * np.exp(-u / d)
    h = cut(rec("Hand Chimes", N_(n), 100, 1300), min(sec, 2.2), 900) if 48 <= N_(n) <= 86 else np.zeros((10, 2), F); return fade(mixn((o / np.abs(o).max()).astype(F) * .7, h * .5), 1, 600) * v
def gear(n, v=1.0): return fade(mixn(eq(cut(rec("Tubular Glockenspiel", N_(n) + 12, 300, 5000), .22, 150), hp(900)) * .5, eq(cut(rec("Psaltery, Bowed and Plucked/Pluck", N_(n), 180, 1200), .16, 110), hp(500)) * .6), .3, 60) * v      # 歯車
def pno(n, v=.5, sec=1.4): return eq(keys("knight", N_(n), v, sec), pk(400, -1.5, .8), hs(6000, 2))
@sound
def boom(): u = t_(1.1); f = 46 + 70 * np.exp(-u / .045); return fade(clip(mixn(st((osc(f) * np.exp(-u / .32)).astype(F)) * .8, eq(cut(semi(smp("BDrumNew_hit_v7_rr1"), -1), .9, 600), lp(800)) * .45), 4, .7), 1, 220)
def saws(ch, sec, a0=8000, a1=2200, tau=.12, bend=0.0):
    u = t_(sec); o = np.zeros((len(u), 2)); r = np.random.default_rng(9); bd = bend * np.exp(-u / .05)
    for n in ch:
        for j in range(6): f = hz(N_(n) + r.uniform(-.1, .1) + bd); p = (np.cumsum(f) / SR + r.random()) % 1; q = r.uniform(-1, 1); w = 2 * p - 1; o[:, 0] += w * np.cos((q + 1) * np.pi / 4); o[:, 1] += w * np.sin((q + 1) * np.pi / 4)
    return sweep(eq((o / (len(ch) * 3.2)).astype(F), lp(14000), hp(170)), a1 + (a0 - a1) * np.exp(-u / tau), "lp", .75)
if __name__ == "__main__" and "kit" in sys.argv: look({**K, "spring": spring("F1", .3), "bead": bead("D5"), "gear": gear("A5"), "pno": pno("C4"), "saws": saws(("A3", "C4", "E4", "G4"), .5)})
# ==================== 和音: 前の場面の V の和音が、そのまま、次の場面の IV になる ====================
QU = {"IV": (5, (4, 7, 11, 14)), "IV9": (5, (4, 7, 9, 14)), "iii": (4, (3, 7, 10, 12)), "vi": (9, (3, 7, 10, 14)), "ii": (2, (3, 7, 10, 14)), "I3": (0, (4, 7, 12, 14)), "V": (7, (4, 7, 12, 14)), "Vs": (7, (5, 7, 12, 14)), "I": (0, (4, 7, 11, 14))}
PROG = {P1: "IV IV9 iii vi ii I3 V", P2: "IV IV9 iii vi ii I3 V", P3: "IV IV9 iii vi ii I3 V", P4: "IV IV9 iii vi ii I3 V", P5: "IV IV9 Vs V iii vi V", P6: "IV IV9 iii vi ii Vs V"}
def chords():
    o = {}; pv = [57, 60, 64, 67]
    for sg, L_ in PROG.items():
        for h, q in enumerate(L_.split()):
            r, iv = QU[q]; root = KEY[sg] + r; pcs = [(root + i) % 12 for i in iv]; best = None
            for perm in __import__("itertools").permutations(pcs):
                v = [min((x for x in range(52, 80) if x % 12 == pc), key=lambda x: abs(x - p)) for pc, p in zip(perm, pv)]
                if len(set(v)) < 4: continue
                c = sum(abs(a - b) for a, b in zip(v, pv)) + .25 * abs(np.mean(v) - 64); best = min(best or (1e9, None), (c, v))
            pv = sorted(best[1]); b = (root + (4 if q == "I3" else 0)) % 12; o[sg, h] = (b + 24 if b >= 4 else b + 36, pv)      # 低音は E1〜D#2
    return o
CC = chords()
BEADS = {P1: "D5", P2: "E4", P3: "B4", P4: "F#5", P5: "G3", P6: "C3"}
# ==================== 街の人の声 ====================
VAR = [("clear", .84, -12), ("soft", 1.0, 0), ("cute", 1.32, 0), ("cool", .9, -12), ("cute", 1.18, 12), ("clear", 1.06, 0), ("soft", .93, -12), ("cute", 1.42, 12)]
def crowd(ws, seg, step, base, dly=0.0, n=8, v=0.0, tr="crowd", con=(0, -4, -5, -5)):
    for i, (kd, fm, oc) in enumerate(VAR[:n]):
        r = np.random.default_rng(int(seg * 1000 + step * 10 + i)); b_ = base[i % len(base)] + (12 if base[i % len(base)] < 66 and oc >= 0 else 0) + (oc if oc < 0 else 0); W_ = ws.split(); L_ = [(.1 + k * .135 * r.uniform(.94, 1.06), .13 if k < len(W_) - 1 else .22, b_ + con[min(k, len(con) - 1)] + (r.uniform(-.25, .25)), w, "") for k, w in enumerate(W_)]
        x = st(T.sing(L_, .1 + .15 * len(W_) + .45, kd, seed=70 + i, formant=fm)); d = r.uniform(.05, .55); s.put(tr, pan(far(x, d, 1.4), r.uniform(-1, 1)), s.t(seg, step) - .1 + r.uniform(-.02, .05) + dly, v - 3 * (oc == 12) + r.uniform(-1, 1))
KT = []
def band(V):
    KT.clear(); t = s.t; P = lambda *a, **k: s.put(*a, **k)
    Aa = st(T.sing([(.05, 3.6, "C5", "あ", "0")], 3.9, "soft", seed=38))[int(.4 * SR):int(3.4 * SR)]; Uu = st(T.sing([(.05, 3.6, "G4", "う", "0")], 3.9, "soft", seed=37))[int(.4 * SR):int(3.4 * SR)]
    def choir(ch, sec, a=60, z=300, src="u"):
        o = 0; S0, b0 = (Uu, 67) if src == "u" else (Aa, 72)
        for i, n in enumerate(ch): y = semi(S0, N_(n) - b0); L_ = int(sec * SR); y = np.tile(np.vstack([y, y[::-1]]), (L_ // (2 * len(y)) + 1, 1))[:L_]; o = o + pan(y, (-.9, .8, -.35, .45)[i % 4])
        return fade(o, a, z) * .5
    def kick(sg, q, v=0.0): P("pend", K["pend"], t(sg, q), v); KT.append(t(sg, q))
    watch = lambda sg, a, z, v=0.0, step=1: [P("watch", WT[i % 4], t(sg, i), v + (0, -5, -2, -6)[i % 4] + R.normal(0, .5), (.35, .5)[i % 2]) for i in range(a, z, step)]
    wall = lambda sg, a, z, v=0.0: [P("wall", WC[(i // 4) % 2], t(sg, i), v, -.4) for i in range(a, z, 4)]
    def piano(sg, a, z, pat, v=0.0, lh=True):      # 左手: 低い2音、右手: 和音のまん中
        for h in range(a, z):
            b, c = CC[sg, h]; q0 = h * 8
            if lh: P("piano", pno(b + 12, .55), t(sg, q0), v, -.35); P("piano", pno(b + 24 if b + 24 < c[0] else b + 19, .4), t(sg, q0 + 2), v - 5, -.25)
            for q, ns, vv in pat[h % len(pat)]: [P("piano", pno(c[i] + (12 if i == 0 and len(ns) > 2 else 0), .45), t(sg, q0 + q) + j * .009 + R.normal(0, .003), v + vv, (-.1, .15, .3, .45)[i]) for j, i in enumerate(ns)]
    def give(sg, words_, st_=51.5):      # 1秒を、わたす
        P("bead", bead(BEADS[sg]), t(sg, 52), 0, {P1: .5, P2: -.5, P3: .3, P4: -.3, P5: .6, P6: -.6}[sg]); r = bead(BEADS[sg], 1.0)[::-1]; P("rev", fade(r[-int(.42 * SR):], 200, 4), t(sg, 52) - .42, -3); [crowd(w, sg, st_, CC[sg, 6][1], .11 * i, n=(4, 4)[i % 2]) for i, w in enumerate(words_)]
    # ---- はじめ: 「一秒だけ」「どうぞ」。時計だけの街
    watch(I_, 0, 32, 0); wall(I_, 0, 32); P("murmur", grain(st(T.sing([(.02 + i * .16, .15, 62 + i % 5, w, "0") for i, w in enumerate("さわしくかすねたひそ")], 1.8, "soft", mode="whisper", seed=9)), 4.2, .11, 24, (-3, 0, 2, 4), 1.0, 7, .15), 0.0, 0); crowd("ど お ぞ", I_, 17, (64, 67, 72), n=8); P("bead", bead("G4"), t(I_, 17), -6, 0); P("wind", fade(eq(smp("Ratchet1_Slow_rr1"), hp(700)), 5, 80)[:int(1.25 * SR)], t(I_, 21), 0, -.3)
    [P("piano", pno(n, .4, 2.0), t(I_, q), v, p) for q, n, v, p in ((0, "F3", 0, -.3), (0, "A4", -4, .3), (12, "C4", -3, 0), (16, "E4", -2, .2), (16, "G4", -4, .4))]
    # ---- 1（ハ長調）: 街じゅうのドアを、たたく
    watch(P1, 0, 54, -1); wall(P1, 0, 54, -1); piano(P1, 0, 7, (((3, (1, 2), -3), (6, (2, 3), -5)), ((2, (1, 2), -4), (5, (3,), -5), (6, (0, 1, 2), -3)))); [P("knock", K["knock"], t(P1, q), v, p) for q, v, p in ((13, -3, -.6), (14.5, -1, -.6), (38, -2, .6), (39.5, 0, .6), (44, -3, -.2), (45.5, -1, -.2), (52, -2, .7), (53.5, 0, .7))]; [P("spring", spring(CC[P1, h][0], 6.6 * q16), t(P1, h * 8 + .3), -3) for h in range(2, 7)]; [P("pad", choir(CC[P1, h][1], 1.0, 200, 300), t(P1, h * 8), -4) for h in range(7)]; [kick(P1, q, -4) for q in (32, 40, 48)]
    give(P1, ("は い", "ど お ぞ"))
    # ---- 2（ニ長調）: パン屋さんも、駅長さんも、ねこも
    P("boom", K["boom"], t(P2), -3); watch(P2, 0, 54); piano(P2, 0, 7, (((3, (1, 2), -3), (6, (2, 3), -4)), ((1, (2,), -5), (3, (1, 3), -3), (6, (0, 1, 2), -3))), -1.5); [kick(P2, q, -2) for q in range(0, 53, 4)]; [P("shh", K["shh"], t(P2, q), -4 + q * .06, -.35) for q in range(2, 54, 4)]
    for h in range(7): b, c = CC[P2, h]; [P("spring", spring(b, d * q16), t(P2, h * 8 + q), -1) for q, d in ((1.2, 2.4), (5.2, 2.4))]; P("pad", choir(c, 1.0, 80, 200), t(P2, h * 8), -1); [P("gear", gear(c[i] + 12), t(P2, h * 8 + q), v, (-1) ** q * .75) for q, i, v in ((0, 0, -3), (1, 2, -7), (3, 3, -4), (4, 1, -6), (6, 2, -3), (7, 3, -7))]
    P("ding", fade(cut(semi(smp("Triangle1_Hit_v1_rr1"), -5), 1.2, 800), .5, 500), t(P2, 8), 0, .6); P("cat", st(T.sing([(.1, .1, "F#5", "に", "/"), (.2, .2, "B4", "や", "\\")], .7, "cute", seed=80, formant=1.5)), t(P2, 35) - .1, 0, -.6); [P("door", K["door"], t(P2, q), -8 + (q - 36) * .25) for q in (36, 44, 48, 50, 51, 52, 53)]; give(P2, ("ほ ら", "い い よ"))
    # ---- 3・4（ホ長調 → 嬰ヘ長調）: 「一秒だけ」「どうぞ！」
    for sg in (P3, P4):
        big = sg == P4; P("boom", K["boom"], t(sg), 0); watch(sg, 0, 54, 1); [kick(sg, q, 0 if q % 8 == 0 else -1) for q in range(0, 53, 4)]; [P("door", K["door"], t(sg, q), 0) for q in range(4, 53, 8)]; [P("door", K["door"], t(sg, q), -11) for q in (15, 31, 47)]; [P("shh", K["shh"], t(sg, q), 0, -.35) for q in range(2, 54, 4)]
        for h in range(7):
            b, c = CC[sg, h]; q0 = h * 8; [P("spring", spring(b + o, d * q16), t(sg, q0 + q), v) for q, d, o, v in ((1.2, 1.6, 0, 0), (3, .9, 12, -2), (5.2, 1.6, 0, 0), (7, .9, 12 if h % 2 else 7, -2))]
            [P("saws", fade(saws(c + ([c[1] + 12] if big else []), d * q16, 8000, 2600), 2, 40), t(sg, q0 + q), v) for q, d, v in (((0, 2.6, 0), (3, 2.6, -1), (6, 1.7, -2)) if h % 2 == 0 else ((0, 2.6, 0), (3, 1.4, -3), (5, 2.6, -1)))]; P("pad", choir(c, 1.0, 20, 120), t(sg, q0), 2)
            [P("gear", gear(c[i] + 12), t(sg, q0 + q), v, (-1) ** q * .8) for q, i, v in ((0, 3, -4), (2, 1, -5), (3, 2, -4), (5, 0, -5), (6, 3, -3), (7, 1, -7))]; [P("piano", pno(n + 12, .55, .9), t(sg, q0 + q) + j * .006, v, .1 + .2 * j) for q, ns, v in ((0, c[1:], 0), (6, c[2:], -3)) for j, n in enumerate(ns)]
            if big: P("high", choir([c[2] + 12, c[3] + 12], 1.0, 20, 120, "a"), t(sg, q0), 0)
        crowd("ど お ぞ", sg, 10.4, CC[sg, 1][1], v=2); crowd("い い よ" if not big else "ほ ら", sg, 27.2, CC[sg, 3][1], v=2, con=(0, -4, -5)); give(sg, ("ど お ぞ", "は い") if not big else ("い い よ", "ど お ぞ"))
        if big: [P("bead", bead(n, 1.6), t(sg, q), -7, p) for q, n, p in ((14, "C#6", .7), (30, "A#5", -.7), (39, "F#5", .7))]
    # ---- 5（変イ長調）: はちまん・ろくせん・よんひゃく・びょう
    P("boom", K["boom"], t(P5), 3); [kick(P5, q, v) for q, v in ((0, 0), (6, -2), (10, -1), (16, 0), (22, -3), (26, -2), (32, 0), (38, -2), (42, -1), (48, 0))]; [P("door", K["door"], t(P5, q), 2) for q in (8, 24, 40)]; [P("door", K["door"], t(P5, q), v) for q, v in ((50, -3), (52, -1))]; watch(P5, 0, 54, 2); [P("shh", K["shh"], t(P5, q), -2, -.35) for q in (4, 12, 20, 28, 36, 44)]
    for i, (kd, fm, oc) in enumerate([VAR[k_] for k_ in (1, 2, 5, 7, 3, 6)]): r = np.random.default_rng(90 + i); x = st(T.sing([(a + r.uniform(-.012, .012), d, p + (oc if oc < 0 else 0) + (-5, 0, 0, 0, 0, 7)[i], w, "") for a, d, p, w, f in CNT(0)], TOT, kd, seed=90 + i, formant=fm)); P("chant", x, 0, (0, 0, -1, -3, -4, -3)[i], (-.8, .8, -.45, .45, -.95, .95)[i])
    for h in range(7):
        b, c = CC[P5, h]; q0 = h * 8; P("spring", spring(b, 7.2 * q16), t(P5, q0 + .4), 1); P("sub", fade(clip(st((osc(np.full(int(7.4 * q16 * SR), hz(b)))).astype(F)) * .8, 3, .85), 6, 30), t(P5, q0 + .4), 0); P("high", choir([c[1] + 12, c[2] + 12, c[3] + 12], 1.0, 10, 100, "a"), t(P5, q0), 1)
        [P("saws", fade(saws(c + [c[2] + 12], d * q16, 7000, 2300, .14, -.5 if q == 0 else 0), 3, 45), t(P5, q0 + q), v) for q, d, v in (((0, 3.6, 0), (4, 1.6, -2), (6, 1.8, -1)) if h % 2 == 0 else ((0, 1.7, 0), (2, 1.7, -2), (4, 3.7, 0)))]; [P("gear", gear(c[i] + 12), t(P5, q0 + q), v, (-1) ** q * .8) for q, i, v in ((1, 3, -4), (3, 1, -4), (5, 2, -4), (7, 0, -4))]
    def tine(ch, sec):
        u = t_(sec); o = np.zeros((len(u), 2), F)
        for i, c_ in enumerate(ch): f = hz(c_); o += pan(st((np.sin(2 * np.pi * f * u + 1.5 * np.exp(-u / .2) * np.sin(2 * np.pi * f * u) + .45 * np.exp(-u / .03) * np.sin(2 * np.pi * f * 7 * u)) * np.exp(-u / .7)).astype(F)), (-.85, .35, -.35, .85)[i % 4]) * .3
        return fade(o, .8, 60)
    [P("tine", tine(CC[P5, h][1], d * q16), t(P5, h * 8 + q), v) for h in range(7) for q, d, v in (((0, 3.8, 0), (4, 1.8, -2), (6, 2, -1)) if h % 2 == 0 else ((0, 1.9, 0), (2, 1.9, -2), (4, 4, 0)))]; [P("tine", tine(CC[sg, h][1], 1.0), t(sg, h * 8), -3) for sg in (P3, P4, P6) for h in range(7)]
    chp = st(T.sing([(.1, .4, "C5", "あ", "0")], .8, "cute", seed=26)); i0 = int(.088 * SR); chp = ott(norm(chp[i0:i0 + int(.45 * SR)]), .5); [P("chop", fade(semi(chp, N_(n) - 72)[:int((d * q16 + .04) * SR)], 2, 36), t(P5, q), v, p) for q, n, d, v, p in ((20, "Eb6", 1.4, 0, -.4), (21.5, "C6", 1.4, 0, .4), (23, "Bb5", 1, 0, -.4), (24, "C6", 2.4, 0, .4), (27, "Ab5", 1.6, 0, -.4), (29, "G5", 2.6, 0, .3), (36, "Eb6", 1.4, 0, -.4), (37, "C6", .9, 0, .4))]; give(P5, ("ど お ぞ", "い い よ", "は い"))
    # ---- 6（変ロ長調）: みんなが くれた 明日だよ。時計が、だんだん、おそくなって、止まる
    P("boom", K["boom"], t(P6), 1); piano(P6, 0, 7, (((2, (1, 2), -3), (4, (0, 1, 3), -1), (6, (2, 3), -4)), ((2, (1, 3), -3), (4, (0, 1, 2), -1), (7, (3,), -5))), 2); [kick(P6, q, v) for q, v in ((0, 0), (8, -2), (16, -1), (24, -3), (32, -2), (40, -4))]
    for h in range(7): b, c = CC[P6, h]; P("spring", spring(b, 7 * q16), t(P6, h * 8 + .4), -2); P("pad", choir(c, 1.02, 60, 120), t(P6, h * 8), 3); P("high", choir([c[1] + 12, c[3] + 12], 1.02, 60, 120, "a"), t(P6, h * 8), -2 + h * .5)
    q = 0.0; k = 0; d = 1.0
    while q < 50: P("watch", WT[k % 4], t(P6, q), 1 - (q / 50) * 2, (.35, .5)[k % 2]); d = 1.0 if q < 24 else d * 1.13; q += d; k += 1
    [P("wall", WC[k_ % 2], t(P6, q_), 1, -.4) for k_, q_ in enumerate((0, 8, 16, 24, 32.6, 42.4))]; [P("gear", gear(n), t(P6, q_), -2, p) for q_, n, p in ((16, "Bb5", -.6), (17, "F5", .6), (30, "D6", .6), (31, "Bb5", -.6), (39, "F6", .6))]; give(P6, ("ど お ぞ",), 50.5)
    # ---- 借りた6秒が、まとめて返ってくる: 時計の音は、ひとつも鳴らない
    for i, n in enumerate(("C3", "G3", "E4", "B4", "D5", "F#5")): P("dawn", bead(n, 7.0) * np.exp(-t_(7.0)[:, None] / 5.5).astype(F), t(RET) + i * .13, (2, 0, -1, -2, -2, -4)[i], (0, -.4, .4, -.6, .6, 0)[i])
    P("dawnpad", choir(("C4", "G4", "B4", "E5"), 6.8, 1200, 1800), t(RET), 0); P("dawnpad", choir(("D5", "F#5", "G5", "B5"), 6.0, 2200, 1800, "a"), t(RET, 5), -6); u = t_(6.6); P("sub", fade(st((np.sin(2 * np.pi * hz(36) * u) * .7 + .3 * np.sin(2 * np.pi * hz(48) * u)).astype(F)), 500, 1800), t(RET), -4); [P("theme", bead(n, 2.6), t(RET, q_), v, p) for q_, n, v, p in ((10, "G5", 0, -.4), (14, "C6", 0, .4), (18, "C6", -2, .2), (22, "B5", -1, -.2), (24, "A5", -2, .3), (26, "G5", -1, -.4), (32, "E6", 0, .4), (36, "D6", -1, -.3), (42, "B5", -2, 0))]; [P("gear", gear(n), t(RET, q_), v, p) for q_, n, v, p in ((12, "E6", -4, .7), (16, "G6", -6, -.7), (20, "B5", -5, .5), (28, "D6", -4, -.5), (30, "F#6", -6, .6), (34, "G6", -5, .7), (38, "D6", -6, -.7))]
    [P("piano", pno(n, .35, 3.0), t(RET, q_), v, p) for q_, n, v, p in ((0, "C3", 0, -.3), (16, "G4", -3, .2), (20, "B4", -3, .3), (24, "D5", -2, .4), (40, "E4", -4, 0))]
    # ---- 「おはよう」。時計が、また動きだす
    [P("piano", pno(n, .4, 3.0), t(END_, 8) + i * .02, -1 - i, (-.3, 0, .2, .4)[i]) for i, n in enumerate(("C3", "G3", "E4", "D5"))]; [P("wall", WC[k_ % 2], t(END_, q_), 1, -.4) for k_, q_ in enumerate((20, 24, 28))]
def mixdown(V, out, log=print):
    t = s.t; X = {k: pad(st(v), s.n) for k, v in s.T.items() if np.abs(v).max() > 1e-6}
    def lv(x, L_): l = lufs(x); return x * dB(L_ - l) if l > -69 else x
    kt = sorted(KT); D_ = lambda x, a=.5, h=.02, r=.13: s.duck(x, kt, a, h, r); rv = lambda x, a, sec, **k: x + hall(x, sec, **k)[:s.n] * a
    LV = dict(watch=-34, wall=-32, murmur=-40, crowd=-19.5, bead=-23, wind=-32, piano=-21.5, knock=-23, spring=-20.5, pad=-28, rev=-33, pend=-18, boom=-25, shh=-33, gear=-28.5, ding=-31, cat=-27, door=-20, saws=-22, high=-30, chant=-20.5, sub=-27, chop=-23, dawn=-19, dawnpad=-27, theme=-23, tine=-24, soft=-26)
    FX = {"spring": lambda x: D_(body(x, BODY), .88, .015, .06), "pend": lambda x: eq(x, pk(95, 4.5, .8)), "sub": lambda x: D_(x, .9, .015, .06), "crowd": lambda x: ott(eq(x, hp(180)), .35), "bead": lambda x: rv(x, .4, 3.2, lo=400, hi=11000), "wall": lambda x: rv(x, .3, 1.8, lo=600), "watch": lambda x: rv(x, .06, .8), "wind": lambda x: rv(x, .15, 1.2), "piano": lambda x: D_(rv(ott(x, .22), .14, 2.0, lo=300), .3), "knock": lambda x: rv(x, .25, 1.6, lo=250), "pad": lambda x: D_(far(eq(x, hp(200)), .5, 3.4)[:s.n], .6, .02, .18), "high": lambda x: D_(far(eq(x, hp(400)), .4, 3.0)[:s.n], .5, .02, .18), "gear": lambda x: rv(x, .28, 2.2, lo=700, hi=12000), "ding": lambda x: rv(x, .4, 2.4), "cat": lambda x: rv(x, .25, 1.6), "door": lambda x: rv(x, .12, 1.2, lo=400), "saws": lambda x: D_(rv(ott(x, .35), .12, 1.6, lo=450), .72, .02, .2),
          "chant": lambda x: rv(ott(eq(x, hp(200)), .3), .14, 1.3, lo=500), "chop": lambda x: rv(ott(clip(x / (np.abs(x).max() + 1e-9), 3, .9), .3), .25, 2.2, lo=500, pre=25), "dawn": lambda x: rv(x, .5, 4.5, lo=250, hi=11000), "theme": lambda x: rv(x, .5, 4.0, lo=400, hi=11000), "tine": lambda x: D_(rv(ott(x, .3), .14, 1.8, lo=400), .45), "dawnpad": lambda x: rv(x, .5, 4.0, lo=250), "murmur": lambda x: far(eq(x, hp(500)), .5, 2.4)[:s.n]}
    M = {k: lv(pad(FX.get(k, lambda x: x)(x), s.n), LV.get(k, -26) + DLV.get(k, 0)) for k, x in X.items()}
    mp = lambda P_: s.ramp([(0, P_[0][1])] + [q for (a, v), (z, _) in zip(P_, P_[1:] + [(9, 0)]) for q in ((t(a) + .002, v), (t(z) - .002, v))])
    for k, P_ in SHAPE.items(): M[k] = M[k] * mp(P_)
    ld = lv(eq(st(vox(V["lead"])), *VEQ), VLV); sd = {k: lv(eq(st(vox(V[k], 4, .4)), hp(230), hs(5000, 1.5)), -18) for k in ("dl", "dr")}; dbl = pan(sd["dl"], -.92) + pan(sd["dr"], .92); hs_ = lv(eq(st(vox(V["hs"], 2, .3)), hp(230)), -18); wh = lv(eq(st(V["wh"]), hp(1300)), -18)
    near = s.ramp([(0, 2), (t(P1), 0), (t(P3), 0), (t(P6) - .02, 0), (t(P6), 4), (t(RET), 8), (t(RET, 40), 8), (t(END_) - .05, -40), (s.n / SR, -40)])
    vo = ld + dbl * dB(-6) + hs_ * dB(-6.5) + wh * dB(-13) + lv(eq(st(vox(V["cn"], 4, .4)), hp(200)), -18) * dB(-5); vo += hall(ld + hs_ * .4, 2.4, 30, 420, 7500)[:s.n] * .07 * near + tin(ld, 1.0, 2.0, .12)[:s.n] * .03 * np.minimum(near, 1)
    e = envf(vo, 5, 140); e = np.clip((20 * np.log10(e + 1e-6) + 34) / 14, 0, 1); keep = ("pend", "spring", "sub", "door", "boom", "crowd", "chant", "bead", "dawn", "chop"); mus = sum(M[k] for k in M if k not in keep); mid = eq(mus, bp(750, 5200, 1)); mus = mus - mid * (1 - dB(-4.0 * e))[:, None].astype(F); wd = pan(pad(warp(eq(mus, hp(500)), 5, .31, .6, 11), s.n), 0, 1.5) * np.array([1, -1], F); mus = mus + wd * .22
    mx = clip(M["pend"] + M["door"], 1.5, .5) + sum(M[k] for k in keep if k not in ("pend", "door")) + mus
    pts = [(0, 0)]      # 1秒を借りる所: ほんの一瞬、時間が切り取られる
    for sg in (P1, P2, P3, P4, P5): pts += [(t(sg, 55.2) - .004, 0), (t(sg, 55.2) + .006, -26), (t(sg + 1) - .003, -26), (t(sg + 1), 0)]
    mx = mx * s.ramp(pts + [(s.n / SR, 0)])
    [log(f"  歌−伴奏 {n_} {lufs(vo[int(t(a_) * SR):int(t(a_ + 1) * SR)]) - lufs(mx[int(t(a_) * SR):int(t(a_ + 1) * SR)]):.1f}dB") for n_, a_ in (("1", P1), ("2", P2), ("3", P3), ("4", P4), ("6", P6))]
    y = mx + vo; y = fade(y[:s.n], 1, 500); y = master(y, -13.5, tone=TONE, log=log, bal=LIKED, wide=-8.0); sf.write(out, y, SR, subtype="PCM_24"); return y, M, vo
BODY = 1.2; VLV = -12.2; VEQ = [pk(2700, -2.0, .7), hs(5500, -1.5)]; DLV = {}; SHAPE = {"dawn": [(0, 3)], "dawnpad": [(0, 2)], "piano": [(0, 0), (P1, 2), (P2, 0), (P3, -1.5), (P5, 0), (RET, 4)], "gear": [(0, 0), (RET, 5)], "bead": [(0, 0), (RET, 0)], "saws": [(0, -1), (P5, -1.5), (P6, 0)], "pad": [(0, 0), (P3, -2), (P5, 0)], "tine": [(0, -1.5), (P5, 0), (P6, -1.5)], "crowd": [(0, 1.5), (P3, -.5), (P5, -1)], "sub": [(0, 0), (RET, 2)]}; TONE = [ls(95, -.5), pk(260, -1.0, .8), hs(9500, 1.0)]
if __name__ == "__main__" and "voice" in sys.argv: voices(True)
if __name__ == "__main__" and ("mix" in sys.argv or "abl" in sys.argv):
    import time; t0 = time.time(); V = voices(); band(V); print("音の種類", len(s.T) + 4, "作るのに", round(time.time() - t0), "秒")
    if "mix" in sys.argv: y, M, vo = mixdown(V, sys.argv[sys.argv.index("mix") + 1]); print("長さ", round(len(y) / SR, 1), "秒", round(time.time() - t0), "秒")
    if "abl" in sys.argv:
        y, M, vo = mixdown(V, W + "/x.flac", log=lambda *k: None)
        for r_ in sys.argv[sys.argv.index("abl") + 1:]: a, z = [int(v) for v in r_.split("-")]; ablate(M, vo, int(s.t(a) * SR), int(s.t(z) * SR), TONE, r_)
