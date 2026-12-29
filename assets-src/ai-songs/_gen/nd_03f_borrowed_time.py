#!/usr/bin/env python3
# nd-03「Borrowed Time」最後まで（仮）— 重音テト（クリア）。120（1拍＝ちょうど0.5秒）・ハ長調から2度ずつ、12回上がって、時計を2周（24半音＝24時間＝1日）して、ハ長調の朝へ
# 世界: 1日は 86400秒。きみの時計が、今夜止まるという。だから、街じゅうのドアをたたいて、1秒ずつ借りる。きみに、もう1日をつくるために
# 話の流れ:
#   1〜5  … ドアをたたく。パン屋さん・駅長さん・ねこ。「一秒だけ 貸してください」「どうぞ！」
#   6〜9  … 泣いていた子は、泣きやむ一秒を。恋する人は、ときめく一秒を。灯台の人は、光の一秒を。さよならの二人は、ふりむく一秒を。星は、まばたきを
#   10    … はちまん・ろくせん・さんびゃく・きゅうじゅう・きゅう。86399秒
#   11・12… あと ひとつ、足りない。街の灯りが、消えていく。「わたしの うたの 一秒を、きみに あげる」→ ほんとうに 1秒、音がなくなる
#   朝    … 借りた12秒が、まとめて返ってくる（その間、時計の音は鳴らない）。「おはよう」。新しい1日は、どの場面も、もう1秒も欠けない
#   おわり … ドアをたたく音。小さな声が「一秒だけ 貸してください」。きみが「どうぞ」
# 決まり（曲のしくみ）: 見本（nd_03）と同じ。どの場面も1秒（2拍）短い／1秒（second）借りるたびに、長2度（major second）上がる
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools/neo")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from full import *
import nd_03_borrowed_time as Z      # 音の作り方は、見本と同じものを使う
W = "/tmp/nd3f"; os.makedirs(W, exist_ok=True)
CALL, HOOK, SIL, RET, NEW, FIN = 0, 1, 14, 15, 16, 22; sc = lambda i: i + 1      # sc(1)〜sc(12): 借りる場面
SEG = [8, 16] + [14] * 12 + [2, 24] + [16] * 6 + [18]; ST_ = np.concatenate([[0], np.cumsum(SEG)]); KEY = {HOOK: 0, **{sc(i): (2 * (i - 1)) % 12 for i in range(1, 13)}, RET: 0, **{NEW + i: 0 for i in range(4)}, NEW + 4: 2, NEW + 5: 2, FIN: 2}
class Clock(Song):
    def t(s, seg, step=0.0): return s.head + (ST_[int(seg)] + (seg - int(seg)) * SEG[min(int(seg), len(SEG) - 1)] + step / 4) * .5
END = len(SEG); s = Clock(120, 0); s.n = int((s.t(FIN) + 9.4) * SR); FM = Full(s, W); T = Teto(); R = np.random.default_rng(13); TOT = s.n / SR; q16 = .125
N_, t_, osc, nz = Z.N_, Z.t_, Z.osc, Z.nz
# ==================== 歌 ====================
def LP(seg, ws, ps, st_, fl={}, end=3, gap=3.2, up=0):
    W_, P_ = ws.split(), ps.split(); assert len(W_) == len(P_) == len(st_), (ws, len(W_), len(P_), len(st_)); return [(s.t(seg, a), min((st_[i + 1] - a) if i + 1 < len(st_) else end, gap if i + 1 < len(st_) else 99) * q16 * .97, N_(p) + up, w, fl.get(i, "")) for i, (w, p, a) in enumerate(zip(W_, P_, st_))]
CALL0 = LP(CALL, "い ち びょ お だ け", "G4 C5 C5 B4 A4 G4", [2, 4, 6, 8, 9, 10], {}, 5)
S1 = LP(sc(1), "き み の と け い が こ ん や と ま る", "G4 G4 G4 C5 C5 C5 G4 E4 E4 C5 B4 D5 E5", [0, 1, 2, 4, 5, 6, 7, 10, 11, 12, 16, 19, 22], {9: "/", 12: "/"}, 5) + LP(sc(1), "わ た し ま ち じゅ う の ど あ を た た い た", "E4 E4 E4 A4 A4 A4 A4 E4 D4 D4 A4 G4 G4 D5 B4", [28, 29, 30, 32, 33, 34, 35, 36, 40, 41, 42, 46, 47, 48, 50], {13: "/"}, 5)
S2 = LP(sc(2), "ぱ ん や さ ん も え き ちょ お さ ん も", "F#4 F#4 F#4 B4 B4 F#4 F#4 F#4 F#4 C#5 C#5 C#5 A4", [0, 2, 3, 4, 6, 7, 10, 12, 13, 14, 16, 17, 18], {}, 3) + LP(sc(2), "ね む れ な い ね こ も", "B4 B4 B4 F#4 A4 D5 D5 A4", [22, 23, 24, 25, 26, 28, 30, 32], {6: "/"}, 4) + LP(sc(2), "ぽ けっ と の い ち びょ お を", "A4 A4 A4 E4 C#5 C#5 E5 C#5 A4", [38, 39, 41, 42, 44, 45, 46, 48, 50], {}, 5)
def cho_a(sg, up, tail): return LP(sg, "い ち びょ お だ け", "B4 E5 E5 E5 C#5 B4", [0, 2, 4, 6, 7, 8], {1: "!"}, 3, up=up) + LP(sg, "か し て く だ さ い", "E5 E5 C#5 E5 F#5 G#5 E5", [16, 18, 20, 21, 22, 24, 26], {5: "!"}, 2, up=up) + LP(sg, tail[0], tail[1], tail[2], tail[3] if len(tail) > 3 else {}, 3, up=up)
def cho_b(sg, up, w2, tail): return LP(sg, "い ち びょ お だ け", "C#5 F#5 F#5 F#5 D#5 C#5", [0, 2, 4, 6, 7, 8], {1: "!"}, 3, up=up) + LP(sg, w2, "D#5 F#5 A#5 F#5", [16, 18, 21, 24], {2: "!"}, 4, up=up) + LP(sg, tail[0], tail[1], tail[2], tail[3] if len(tail) > 3 else {}, 3, up=up)
S3 = cho_a(sc(3), 0, ("あ つ め て つ な い で あ し た を つ く る", "B4 B4 B4 E5 B4 B4 E5 F#5 E5 G#5 G#5 F#5 E5 E5 D#5", [32, 33, 34, 36, 38, 39, 40, 42, 44, 46, 48, 49, 50, 52, 53]))
S4 = cho_b(sc(4), 0, "ま に あっ て", ("せ か い じゅ お が き み に あ し た を く れ る", "C#5 C#5 C#5 F#5 F#5 C#5 C#5 C#5 F#5 A#5 A#5 A#5 G#5 F#5 F5 G#5", [32, 33, 34, 36, 37, 38, 40, 41, 42, 44, 46, 48, 49, 50, 52, 53], {10: "!"}))
S6 = LP(sc(6), "な い て た あ の こ わ", "Bb4 Bb4 Bb4 D5 F5 F5 D5 C5", [0, 1, 2, 3, 6, 8, 10, 12], {}, 3) + LP(sc(6), "わ らっ た い ち びょ お", "D5 D5 Bb4 G5 G5 F5 D5", [16, 17, 19, 22, 24, 25, 26], {3: "/"}, 4) + LP(sc(6), "こ い す る ひ と わ", "Bb4 Bb4 C5 D5 F5 D5 C5", [32, 33, 34, 35, 38, 40, 42], {}, 2) + LP(sc(6), "と き め く い ち びょ お", "D5 D5 F5 F5 G5 G5 A5 F5", [44, 45, 46, 47, 48, 49, 50, 51], {}, 3)
S7 = LP(sc(7), "と お だ い の ひ と わ", "G4 G4 C5 C5 E5 E5 D5 C5", [0, 1, 2, 3, 4, 6, 8, 10], {}, 4) + LP(sc(7), "ひ か り の い ち びょ お", "E5 E5 E5 C5 A5 A5 G5 E5", [16, 17, 18, 19, 22, 24, 25, 26], {4: "/"}, 3) + LP(sc(7), "さ よ な ら の ふ た り わ", "G4 C5 C5 C5 D5 E5 E5 G5 E5", [28, 29, 30, 31, 32, 34, 36, 38, 40], {}, 3) + LP(sc(7), "ふ り む く い ち びょ お", "E5 E5 D5 D5 E5 G5 G5 E5", [44, 45, 46, 47, 48, 49, 50, 51], {}, 3)
S8 = cho_a(sc(8), -2, ("は り が か さ な る ま え に", "B4 B4 B4 E5 E5 E5 F#5 G#5 G#5 E5", [32, 33, 34, 36, 38, 39, 40, 44, 46, 48], {7: "!"}))
S9 = cho_b(sc(9), -2, "ゆ る し て", ("よ ぞ ら の ほ し も ま ば た き を く れ る", "C#5 C#5 C#5 F#5 F#5 F#5 C#5 F#5 A#5 A#5 A#5 G#5 F#5 F5 G#5", [32, 33, 34, 36, 38, 39, 40, 42, 43, 44, 46, 48, 49, 50, 52], {8: "!"}))
S10 = LP(sc(10), "は ち ま ん ろ く せ ん さ ん びゃ く きゅ う じゅ う きゅ う", "C#5 C#5 C#5 A#4 C#5 C#5 C#5 A#4 C#5 D#5 F#5 D#5 F#5 F#5 D#5 C#5 G#5 G#5", [0, 1, 2, 3, 6, 7, 8, 9, 12, 13, 14, 15, 18, 19, 20, 21, 24, 25], {16: "!"}, 4) \
    + LP(sc(10), "きゅ う じゅ う な な きゅ う じゅ う は ち きゅ う じゅ う きゅ う", "C#5 C#5 C#5 C#5 D#5 D#5 D#5 D#5 D#5 D#5 F#5 F#5 F#5 F#5 F#5 F#5 A#5 A#5", [32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 50], {16: "!"}, 2)
S11 = LP(sc(11), "あ と ひ と つ", "C5 Eb5 Eb5 Eb5 C5", [0, 2, 4, 6, 8], {}, 5) + LP(sc(11), "あ と ひ と つ", "C5 Eb5 Ab5 G5 Eb5", [16, 18, 20, 22, 24], {2: "/"}, 5) + LP(sc(11), "ま ち じゅ う の あ か り が き え て い く", "Bb4 Bb4 Bb4 Eb5 Eb5 Eb5 Eb5 F5 F5 G5 F5 Eb5 Eb5 Bb4", [30, 31, 32, 33, 34, 36, 37, 38, 39, 42, 43, 44, 45, 46], {9: "/"}, 6)
S12 = LP(sc(12), "わ た し の う た の い ち びょ お を", "D5 D5 D5 Bb4 F5 D5 C5 C5 F5 F5 D5 Bb4", [0, 1, 2, 3, 6, 8, 10, 14, 16, 18, 19, 22], {}, 5) + LP(sc(12), "き み に あ げ る", "D5 D5 F5 G5 F5 D5", [30, 32, 34, 36, 38, 40], {3: "/", 5: "~"}, 9)
DAWN = LP(RET, "み ん な が く れ た", "G4 G4 C5 C5 E5 E5 D5", [0, 2, 4, 6, 8, 10, 12], {}, 10) + LP(RET, "あ し た だ よ", "C5 G5 G5 E5 C5", [28, 30, 32, 34, 36], {1: "/", 4: "~"}, 14) + LP(RET, "ほ ら め を あ け て", "G4 E5 D5 D5 D5 E5 C5", [60, 62, 70, 72, 74, 76, 80], {1: "/", 6: "~"}, 14, 5)
N1 = LP(NEW, "お は よ お", "G4 E5 E5 D5", [0, 2, 4, 6], {1: "!"}, 5) + LP(NEW, "お は よ お", "G4 G5 G5 E5", [16, 18, 20, 22], {1: "!"}, 5) + LP(NEW, "あ た ら し い あ さ が く る", "C5 C5 C5 D5 E5 E5 E5 D5 D5 C5", [32, 33, 34, 35, 36, 40, 41, 42, 44, 46], {}, 7)
N2 = LP(NEW + 1, "ひ と つ ひ と つ の い ち びょ お が", "G4 G4 G4 C5 C5 C5 D5 E5 G5 G5 E5 E5", [0, 1, 2, 4, 5, 6, 7, 10, 12, 14, 15, 16], {8: "!"}, 5) + LP(NEW + 1, "だ れ か の た か ら も の", "E5 E5 E5 D5 E5 E5 G5 E5 C5", [32, 33, 34, 35, 38, 40, 42, 44, 46], {}, 8)
N3 = LP(NEW + 2, "き み が わ ら う", "G4 C5 C5 E5 G5 E5", [0, 1, 2, 4, 6, 8], {}, 5) + LP(NEW + 2, "き み が あ る く", "G4 C5 E5 A5 G5 E5", [16, 17, 18, 20, 22, 24], {3: "/"}, 5) + LP(NEW + 2, "そ の い ち びょ お い ち びょ お を", "C5 C5 C5 C5 E5 E5 D5 D5 G5 G5 E5", [32, 33, 34, 35, 36, 37, 40, 41, 42, 43, 46], {8: "!"}, 8)
N4 = LP(NEW + 3, "ま ち じゅ お が わ らっ て る", "G4 G4 C5 C5 E5 E5 G5 E5 D5", [0, 1, 2, 3, 4, 8, 10, 13, 14], {6: "!"}, 6) + LP(NEW + 3, "ま ち じゅ お が う たっ て る", "G4 G4 C5 C5 E5 E5 A5 G5 G5", [32, 33, 34, 35, 36, 40, 42, 45, 48], {6: "!"}, 12)
N5 = LP(NEW + 4, "お は よ お", "A4 F#5 F#5 E5", [0, 2, 4, 6], {1: "!"}, 5) + LP(NEW + 4, "お は よ お", "A4 A5 A5 F#5", [16, 18, 20, 22], {1: "!"}, 5) + LP(NEW + 4, "と け い が ま わ る", "D5 D5 E5 F#5 A5 A5 F#5", [32, 34, 36, 38, 42, 44, 46], {4: "!"}, 9)
N6 = LP(NEW + 5, "お は よ お", "A4 F#5 F#5 E5", [0, 2, 4, 6], {1: "!"}, 5) + LP(NEW + 5, "お は よ お", "A4 B5 A5 F#5", [16, 18, 20, 22], {1: "!"}, 5) + LP(NEW + 5, "き み の きょ お が は じ ま る", "D5 D5 D5 E5 F#5 F#5 A5 A5 F#5 D5", [32, 33, 34, 36, 38, 40, 44, 46, 48, 50], {6: "!"}, 10)
LAST = LP(FIN, "ど お ぞ", "D5 A5 F#5", [50, 52, 55], {1: "/"}, 7)
SOFT = CALL0 + S1 + S2 + S6 + S7 + S11 + S12; BIG = S3 + S4 + S8 + S9 + N1 + N2 + N3 + N4 + N5 + N6; ALL = SOFT + BIG + S10 + DAWN + LAST
# ==================== 和音: 前の場面の V の和音が、そのまま、次の場面の IV になる ====================
QU = {**Z.QU, "IVm": (5, (3, 7, 9, 14)), "VI": (9, (4, 7, 10, 14))}
PROG = {HOOK: "vi IV I3 V vi IV ii V", sc(1): "IV IV9 iii vi ii I3 V", sc(2): "IV IV9 iii vi ii I3 V", sc(3): "IV IV9 I vi ii I3 V", sc(4): "IV V I vi ii I3 V", sc(5): "vi vi IV IV ii iii V", sc(6): "vi IV vi ii I3 Vs V", sc(7): "I IV vi IV iii vi V", sc(8): "IV V I vi ii I3 Vs", sc(9): "IV V I vi ii I3 V", sc(10): "IV IV9 Vs V iii vi V", sc(11): "IV IV vi iii ii I3 V", sc(12): "IV iii vi ii I3 IV Vs",
        RET: "I I I I IV9 IV9 IV9 IV9 I3 I3 ii Vs", NEW: "IV V iii vi ii I3 IV V", NEW + 1: "IV V iii vi ii I3 IV V", NEW + 2: "IV V iii vi ii V I I", NEW + 3: "IV V iii vi ii V VI VI", NEW + 4: "IV V iii vi ii iii IV V", NEW + 5: "IV V iii vi ii V I I", FIN: "I I I I I I I I I"}
def chords():
    import itertools; o = {}; pv = [57, 60, 64, 67]
    for sg, L_ in PROG.items():
        for h, q in enumerate(L_.split()):
            r, iv = QU[q]; root = KEY[sg] + r; pcs = [(root + i) % 12 for i in iv]; best = None
            for perm in itertools.permutations(pcs):
                v = [min((x for x in range(52, 80) if x % 12 == pc), key=lambda x: abs(x - p)) for pc, p in zip(perm, pv)]
                if len(set(v)) < 4: continue
                c = sum(abs(a - b) for a, b in zip(v, pv)) + .3 * abs(np.mean(v) - 64); best = min(best or (1e9, None), (c, v))
            pv = sorted(best[1]); b = (root + (4 if q == "I3" else 0)) % 12; o[sg, h] = (b + 24 if b >= 4 else b + 36, pv)
    return o
CC = chords()
def seg_at(sec): b = (sec - s.head) / .5 + 1e-6; i = int(np.searchsorted(ST_, b, "right") - 1); return i, (b - ST_[i]) * 4
def pcs_at(sec): g, q = seg_at(sec + .02); b, c = CC.get((g, int(q // 8)), CC[HOOK, 0]); return {x % 12 for x in c} | {b % 12}
def lower(N):      # 3度〜6度下の、和音の音
    o = []
    for a, d, p, w, f in N: P_ = pcs_at(a); k = [x for x in range(3, 10) if round(p - x) % 12 in P_]; o.append((a, d, p - min(k, key=lambda x: abs(x - 4)), w, ""))
    return o
def voices(show=False):
    V = {}; g = FM.sing(T, sCons=2.2, hCons=2.8)
    V["lead"] = g(ALL, 2); V["dl"] = g(BIG, 3, glide=.06); V["dr"] = g(BIG, 4, glide=.035); V["cn"] = g(S10, 9, glide=.03); V["wh"] = g(S1 + S2 + S6 + S7 + S11, 5, "soft", mode="whisper"); V["hs"] = g(lower(BIG), 8); V["dawnv"] = g(lower(DAWN), 11, "soft") + g([(a, d, p - 12, w, f) for a, d, p, w, f in DAWN], 12, "soft")
    V["kid"] = g(LP(FIN, "い ち びょ お だ け", "A4 D5 D5 D5 B4 A4", [16, 18, 20, 22, 23, 24], {}, 4) + LP(FIN, "か し て く だ さ い", "D5 D5 B4 D5 E5 F#5 D5", [32, 34, 36, 37, 38, 40, 42], {}, 4), 13, "cute", formant=1.34)
    return V
# ==================== 街の人の声 ====================
VAR = Z.VAR; K, WT, WC, spring, bead, gear, pno, saws = Z.K, Z.WT, Z.WC, Z.spring, Z.bead, Z.gear, Z.pno, Z.saws
def crowd(ws, seg, step, base, dly=0.0, n=8, v=0.0, tr="crowd", con=(0, -4, -5, -5), pace=.135, last=.22):
    if s.t(seg, step) - s.o < -2 or s.t(seg, step) - s.o > FM.tot: return
    for i, (kd, fm, oc) in enumerate(VAR[:n]):
        r = np.random.default_rng(int(seg * 1000 + step * 10 + i)); b_ = base[i % len(base)] + (12 if base[i % len(base)] < 66 and oc >= 0 else 0) + (oc if oc < 0 else 0); W_ = ws.split(); L_ = [(.1 + k * pace * r.uniform(.94, 1.06), pace - .005 if k < len(W_) - 1 else last, b_ + con[min(k, len(con) - 1)] + (r.uniform(-.25, .25)), w, "") for k, w in enumerate(W_)]
        x = st(T.sing(L_, .1 + (pace + .015) * len(W_) + last + .23, kd, seed=70 + i, formant=fm)); d = r.uniform(.05, .55); s.put(tr, pan(far(x, d, 1.4), r.uniform(-1, 1)), s.t(seg, step) - .1 + r.uniform(-.02, .05) + dly, v - 3 * (oc == 12) + r.uniform(-1, 1))
KT = []; BEADS = dict(zip([sc(i) for i in range(1, 12)], ("D5", "E4", "B4", "F#5", "G3", "A4", "G5", "E5", "B5", "F#4", "G4")))      # もらった音。12こめ（ハ）は、わたしの一秒
def horn(n, sec): u = t_(sec); f = hz(N_(n)); y = sum(np.sin(2 * np.pi * f * k * u + k) * a for k, a in ((1, 1), (2, .6), (3, .45), (4, .2), (5, .12))); return fade(sweep(st((y * .4).astype(F)), 300 + 700 * np.sin(np.pi * u / sec) ** 2, "lp", .7), 260, 500)      # 灯台の、遠い汽笛
def beam(sec, p0, p1): u = t_(sec); e = np.sin(np.pi * u / sec) ** 3; n = eq(nz(sec, 21), bp(1200, 6000)) * e[:, None].astype(F); q = np.linspace(p0, p1, len(u)); return fade(n * np.stack([np.cos((q + 1) * np.pi / 4), np.sin((q + 1) * np.pi / 4)], 1).astype(F), 60, 60) * .5      # 灯台の、まわる光
def heart(): u = t_(.3); return fade(mixn(st((osc(48 + 34 * np.exp(-u / .03)) * np.exp(-u / .09)).astype(F)), eq(cut(smp("Cajon_hit1_fff_rr1"), .2, 120), lp(300)) * .3), 3, 80)
def cym(sec=3.4): x = pad(st(smp("drum_cymbal_soft")), int(sec * SR)); return fade(eq(x, hp(1500), hs(9000, 1.5)), .5, 900)
def tine(ch, sec):
    u = t_(sec); o = np.zeros((len(u), 2), F)
    for i, c_ in enumerate(ch): f = hz(N_(c_)); o += pan(st((np.sin(2 * np.pi * f * u + 1.5 * np.exp(-u / .2) * np.sin(2 * np.pi * f * u) + .45 * np.exp(-u / .03) * np.sin(2 * np.pi * f * 7 * u)) * np.exp(-u / .7)).astype(F)), (-.85, .35, -.35, .85)[i % 4]) * .3
    return fade(o, .8, 60)

# ==================== 伴奏 ====================
def band(V):
    KT.clear(); t = s.t; P = lambda *a, **k: s.put(*a, **k)
    Aa = st(T.sing([(.05, 3.6, "C5", "あ", "0")], 3.9, "soft", seed=38))[int(.4 * SR):int(3.4 * SR)]; Uu = st(T.sing([(.05, 3.6, "G4", "う", "0")], 3.9, "soft", seed=37))[int(.4 * SR):int(3.4 * SR)]
    def choir(ch, sec, a=60, z=300, src="u"):
        o = 0; S0, b0 = (Uu, 67) if src == "u" else (Aa, 72)
        for i, n in enumerate(ch): y = semi(S0, N_(n) - b0); L_ = int(sec * SR); y = np.tile(np.vstack([y, y[::-1]]), (L_ // (2 * len(y)) + 1, 1))[:L_]; o = o + pan(y, (-.9, .8, -.35, .45)[i % 4])
        return fade(o, a, z) * .5
    chp = st(T.sing([(.1, .4, "C5", "あ", "0")], .8, "cute", seed=26)); i0 = int(.088 * SR); chp = ott(norm(chp[i0:i0 + int(.45 * SR)]), .5)
    def chop(sg, q, n, d, v=0.0, p=0.0): P("chop", fade(semi(chp, N_(n) - 72)[:int((d * q16 + .04) * SR)], 2, 36), t(sg, q), v, p); P("chop", fade(eq(semi(chp, N_(n) - 84)[:int((d * q16 + .04) * SR)], hp(170)), 2, 36), t(sg, q), v - 5, -p)      # 1オクターブ下を重ねて、太くする
    def kick(sg, q, v=0.0): P("pend", K["pend"], t(sg, q), v); KT.append(t(sg, q))
    door = lambda sg, q, v=0.0: P("door", K["door"], t(sg, q), v); shh = lambda sg, q, v=0.0: P("shh", K["shh"], t(sg, q), v, -.35)
    watch = lambda sg, a, z, v=0.0, step=1: [P("watch", WT[i % 4], t(sg, i), v + (0, -5, -2, -6)[i % 4] + R.normal(0, .5), (.35, .5)[i % 2]) for i in range(a, z, step)]
    wall = lambda sg, a, z, v=0.0: [P("wall", WC[(i // 4) % 2], t(sg, i), v, -.4) for i in range(a, z, 4)]
    def piano(sg, a, z, pat, v=0.0, lh=True, sec=1.4):
        for h in range(a, z):
            b, c = CC[sg, h]; q0 = h * 8
            if lh: P("piano", pno(b + 12, .55, sec), t(sg, q0), v, -.35); P("piano", pno(b + 24 if b + 24 < c[0] else b + 19, .4, sec), t(sg, q0 + 2), v - 5, -.25)
            for q, ns, vv in pat[h % len(pat)]: [P("piano", pno(c[i] + (12 if i == 0 and len(ns) > 2 else 0), .45, sec), t(sg, q0 + q) + j * .009 + R.normal(0, .003), v + vv, (-.1, .15, .3, .45)[i]) for j, i in enumerate(ns)]
    def give(sg, words_, st_=51.5):      # 1秒を、わたす
        p = (.5, -.5, .3, -.3, .6, -.6, .4, -.4, .2, -.2, .5)[sg - sc(1)]; P("bead", bead(BEADS[sg]), t(sg, 52), 0, p); r = bead(BEADS[sg], 1.0)[::-1]; P("rev", fade(r[-int(.42 * SR):], 200, 4), t(sg, 52) - .42, -3); [crowd(w, sg, st_, CC[sg, 6][1], .11 * i, n=4) for i, w in enumerate(words_)]
    springs = lambda sg, h, ev, g=0.0: [P("spring", spring(CC[sg, h][0] + o, d * q16), t(sg, h * 8 + q), v + g) for q, d, o, v in ev]
    pads = lambda sg, h, g=0.0, a=60, z=200, sec=1.0: P("pad", choir(CC[sg, h][1], sec, a, z), t(sg, h * 8), g)
    gears = lambda sg, h, ev, g=0.0: [P("gear", gear(CC[sg, h][1][i] + 12), t(sg, h * 8 + q), v + g, (-1) ** q * .78) for q, i, v in ev]
    G1, G2, G3 = ((0, 0, -3), (1, 2, -7), (3, 3, -4), (4, 1, -6), (6, 2, -3), (7, 3, -7)), ((0, 3, -4), (2, 1, -5), (3, 2, -4), (5, 0, -5), (6, 3, -3), (7, 1, -7)), ((1, 3, -4), (3, 1, -4), (5, 2, -4), (7, 0, -4))
    stab = lambda sg, h, ev, g=0.0, top=(), a0=8000, a1=2600: [P("saws", fade(saws(CC[sg, h][1] + [CC[sg, h][1][i] + 12 for i in top], d * q16, a0, a1), 2, 40), t(sg, h * 8 + q), v + g) for q, d, v in ev]
    high = lambda sg, h, ix=(2, 3), g=0.0, sec=1.0: P("high", choir([CC[sg, h][1][i] + 12 for i in ix], sec, 20, 120, "a"), t(sg, h * 8), g)
    tines = lambda sg, h, ev, g=0.0: [P("tine", tine(CC[sg, h][1], d * q16), t(sg, h * 8 + q), v + g) for q, d, v in ev]
    keysr = lambda sg, h, ev: [P("piano", pno(n + 12, .55, .9), t(sg, h * 8 + q) + j * .006, v, .1 + .2 * j) for q, ns, v in ev for j, n in enumerate(CC[sg, h][1][ns:])]
    H1 = lambda h: (((0, 2.6, 0), (3, 2.6, -1), (6, 1.7, -2)) if h % 2 == 0 else ((0, 2.6, 0), (3, 1.4, -3), (5, 2.6, -1)))
    # ---- はじめ: 「一秒だけ」「どうぞ」。時計だけの街
    watch(CALL, 0, 32, 0); wall(CALL, 0, 32); P("murmur", grain(st(T.sing([(.02 + i * .16, .15, 62 + i % 5, w, "0") for i, w in enumerate("さわしくかすねたひそ")], 1.8, "soft", mode="whisper", seed=9)), 4.2, .11, 24, (-3, 0, 2, 4), 1.0, 7, .15), 0.0, 0); crowd("ど お ぞ", CALL, 17, (64, 67, 72), n=8); P("bead", bead("G4"), t(CALL, 17), -6, 0); P("wind", fade(eq(smp("Ratchet1_Slow_rr1"), hp(700)), 5, 80)[:int(1.25 * SR)], t(CALL, 21), 0, -.3)
    [P("piano", pno(n, .4, 2.0), t(CALL, q), v, p) for q, n, v, p in ((0, "F3", 0, -.3), (0, "A4", -4, .3), (12, "C4", -3, 0), (16, "E4", -2, .2), (16, "G4", -4, .4))]
    # ---- 前奏のフレーズ（ハ長調・8秒）。街じゅうの時計が、おどる
    RIFF = ((0, "E6", 1.4, 0, -.4), (1.5, "C6", 1.4, 0, .4), (3, "B5", 1, 0, -.4), (4, "C6", 2.4, 0, .4), (7, "A5", 1.6, 0, -.4), (9, "G5", 2.6, 0, .3), (16, "E6", 1.4, 0, -.4), (17.5, "D6", 1.4, 0, .4), (19, "C6", 1, 0, -.4), (20, "D6", 2.4, 0, .4), (23, "G5", 1.6, 0, -.4), (25, "B5", 3.4, 0, .3), (32, "E6", 1.4, 0, -.4), (33.5, "C6", 1.4, 0, .4), (35, "B5", 1, 0, -.4), (36, "C6", 2.4, 0, .4), (39, "A5", 1, -2, -.4), (40, "C6", 1, 0, .4), (41, "E6", 2.4, 0, -.3))
    def hook(sg, up=0, riff=RIFF, n=8, stop=None, big=False):
        P("boom", K["boom"], t(sg), 1); P("cym", cym(), t(sg), -2, .2); lim = stop or n * 8
        [kick(sg, q, v) for h in range(n) for q, v in ((h * 8, 0), (h * 8 + (3 if h % 2 else 6), -2)) if q < lim]; [door(sg, h * 8 + 4, 1) for h in range(n) if h * 8 + 4 < lim]; [door(sg, q, -9) for q in (15, 31, 47) if q < lim]; watch(sg, 0, lim, 1); [shh(sg, q, -1) for q in range(2, lim, 4)]
        for h in range(n):
            if h * 8 >= lim: break
            ok = lambda ev: [e for e in ev if h * 8 + e[0] < lim]; springs(sg, h, ok(((1.2, 1.6, 0, 0), (4.2, .9, 12, -2), (5.2, 1.6, 0, 0), (7, .9, 7, -2)))); pads(sg, h, 1, 20, 120); gears(sg, h, ok(G3)); stab(sg, h, ok(((0, 1.7, -1), (3, 1.4, -2), (6, 1.7, -2))), 0, (2,) if big else ()); tines(sg, h, ok(((0, 1.9, -2), (3, 1.9, -3), (6, 1.9, -3))))
        [chop(sg, q, N_(n_) + up, d, v, p) for q, n_, d, v, p in riff if q < lim]
    hook(HOOK, 0, RIFF, 8, 48); crowd("ど お ぞ", HOOK, 52, CC[HOOK, 6][1], v=1); [P("knock", K["knock"], t(HOOK, q), v, p) for q, v, p in ((58, -1, -.4), (59.5, 1, -.4))]; P("bead", bead("G5"), t(HOOK, 48), -2, .4)
    # ---- 1（ハ長調）: 街じゅうのドアを、たたく
    g = sc(1); watch(g, 0, 54, -1); wall(g, 0, 54, -1); piano(g, 0, 7, (((3, (1, 2), -3), (6, (2, 3), -5)), ((2, (1, 2), -4), (5, (3,), -5), (6, (0, 1, 2), -3)))); [P("knock", K["knock"], t(g, q), v, p) for q, v, p in ((25, -4, .5), (26.5, -2, .5), (38, -2, .6), (39.5, 0, .6), (44, -3, -.2), (45.5, -1, -.2), (52, -2, .7), (53.5, 0, .7))]; [springs(g, h, ((.3, 6.6, 0, -3),)) for h in range(2, 7)]; [pads(g, h, -4, 200, 300) for h in range(7)]; [kick(g, q, -4) for q in (32, 40, 48)]; give(g, ("は い", "ど お ぞ"))
    # ---- 2（ニ長調）: パン屋さんも、駅長さんも、ねこも
    g = sc(2); P("boom", K["boom"], t(g), -3); watch(g, 0, 54); piano(g, 0, 7, (((3, (1, 2), -3), (6, (2, 3), -4)), ((1, (2,), -5), (3, (1, 3), -3), (6, (0, 1, 2), -3))), -1.5); [kick(g, q, -2) for q in range(0, 53, 4)]; [shh(g, q, -4 + q * .06) for q in range(2, 54, 4)]
    for h in range(7): springs(g, h, ((1.2, 2.4, 0, -1), (5.2, 2.4, 0, -1))); pads(g, h, -1, 80); gears(g, h, G1)
    P("ding", fade(cut(semi(smp("Triangle1_Hit_v1_rr1"), -5), 1.2, 800), .5, 500), t(g, 8), 0, .6); P("cat", st(T.sing([(.1, .1, "F#5", "に", "/"), (.2, .2, "B4", "や", "\\")], .7, "cute", seed=80, formant=1.5)), t(g, 35) - .1, 0, -.6); [door(g, q, -8 + (q - 36) * .25) for q in (36, 44, 48, 50, 51, 52, 53)]; give(g, ("ほ ら", "い い よ"))
    # ---- 3・4・8・9: 「一秒だけ」「どうぞ！」
    def cho(sg, big, two=False):
        P("boom", K["boom"], t(sg), 0); P("cym", cym(), t(sg), -3 if not two else -1, -.2); watch(sg, 0, 54, 1); [shh(sg, q, 0) for q in range(2, 54, 4)]
        if not two: [kick(sg, q, 0 if q % 8 == 0 else -1) for q in range(0, 53, 4)]; [door(sg, q, 0) for q in range(4, 53, 8)]; [door(sg, q, -11) for q in (15, 31, 47)]
        else: [kick(sg, q, v) for h in range(7) for q, v in (((h * 8, 0), (h * 8 + 6, -2)) if h % 2 == 0 else ((h * 8 + 2, -2), (h * 8 + 5, -1))) if q < 53]; [door(sg, q, 0.5) for q in range(4, 53, 8)]; [door(sg, q, v) for q, v in ((15, -8), (23, -12), (31, -8), (39, -12), (47, -8), (50, -6), (51, -3))]
        for h in range(7):
            springs(sg, h, ((1.2, 1.6, 0, 0), (3, .9, 12, -2), (5.2, 1.6, 0, 0), (7, .9, 12 if h % 2 else 7, -2)) if not two else ((1.2, 1.2, 0, 0), (2.6, 1.0, 12, -2), (4, 1.4, 0, 0), (5.6, 1.0, 7, -2), (7, .9, 12, -2))); stab(sg, h, H1(h) if not two else (((0, 1.6, 0), (2, 1.2, -3), (3.5, 2.2, 0), (6, 1.7, -1)) if h % 2 == 0 else ((0, 2.6, 0), (3, 1.2, -2), (4.5, 1.2, -2), (6, 1.7, 0))), 0, (1,) if big else ()); pads(sg, h, 2, 20, 120); gears(sg, h, G2 if not two else G1); keysr(sg, h, ((0, 1, 0), (6, 2, -3)) if not two else ((0, 1, 0), (3, 2, -2), (6, 2, -2))); tines(sg, h, ((0, 7.5, -3),) if not two else ((0, 3.4, -2), (4, 3.4, -3)))
            if big or two: high(sg, h, (2, 3) if not two else ((2, 3) if h % 2 == 0 else (1, 3)), 0 if not two else 1)
    cho(sc(3), False); crowd("ど お ぞ", sc(3), 10.4, CC[sc(3), 1][1], v=2); crowd("い い よ", sc(3), 27.2, CC[sc(3), 3][1], v=2, con=(0, -4, -5)); give(sc(3), ("ど お ぞ", "は い"))
    cho(sc(4), True); crowd("ど お ぞ", sc(4), 10.4, CC[sc(4), 1][1], v=2); crowd("ほ ら", sc(4), 27.2, CC[sc(4), 3][1], v=2, con=(0, -4, -5)); give(sc(4), ("い い よ", "ど お ぞ")); [P("bead", bead(n, 1.6), t(sc(4), q), -7, p) for q, n, p in ((14, "C#6", .7), (30, "A#5", -.7), (39, "F#5", .7))]
    # ---- 5（変イ長調）: 前奏のフレーズが、高くなって、もどってくる。あつまった秒を、数える声
    g = sc(5); hook(g, 8 - 12, tuple(e for e in RIFF if e[0] < 48), 7, None, True); [crowd(w, g, q, CC[g, int(q // 8)][1], n=5, v=2 + i * .5, con=(0, 0, 0)) for i, (w, q) in enumerate((("ひゃ く", 12), ("せ ん", 28), ("い ち ま ん", 43.5)))]; [kick(g, q, -2) for q in (50, 52, 53)]; [door(g, q, v) for q, v in ((48, -4), (50, -3), (51, -5), (53, 0))]; give(g, ("ど お ぞ", "ど お ぞ"))
    # ---- 6（変ロ長調）: 泣いていた子の、笑った一秒。恋する人の、ときめく一秒（鼓動）
    g = sc(6); P("boom", K["boom"], t(g), -2); watch(g, 0, 54, -1); piano(g, 0, 7, (((0, (2, 3), -4), (3, (1, 2), -3), (5, (3,), -5)), ((1, (1, 3), -4), (4, (0, 1, 2), -3), (6, (2,), -6))), 0, True, 1.8)
    for h in range(7): springs(g, h, ((0.2, 3.2, 0, -2), (6, 1.4, 7, -4))); pads(g, h, -2, 120, 260); tines(g, h, ((0, 3.6, -5), (4, 3.6, -7)))
    [shh(g, q, -5) for q in range(2, 54, 4)]; [kick(g, q, v) for q, v in ((0, -2), (16, -2), (32, -3))]; [P("heart", heart(), t(g, q), v) for q, v in ((36, -4), (37.4, -7), (40, -2), (41.4, -5), (44, 0), (45.4, -3), (48, 1), (49.4, -2))]; KT.extend([t(g, q) for q in (44, 48)])
    P("kidlaugh", st(T.sing([(.05, .1, "F5", "ふ", ""), (.18, .1, "D5", "ふ", ""), (.31, .2, "G5", "ふ", "\\")], .8, "cute", seed=81, formant=1.4)), t(g, 28), 0, -.6); [door(g, q, v) for q, v in ((52, -8), (53, -5))]; give(g, ("は い", "ど お ぞ"))
    # ---- 7（ハ長調）: 灯台の人の、光の一秒。さよならの二人の、ふりむく一秒
    g = sc(7); watch(g, 0, 54, 0); P("horn", horn("C3", 2.3), t(g), 0, -.5); P("horn", horn("G2", 2.0), t(g, 2), -4, .5); [P("beam", beam(1.9, a, z), t(g, q), v) for q, a, z, v in ((8, -1, 1, 0), (20, 1, -1, 0), (36, -1, 1, -3))]; piano(g, 0, 7, (((2, (1, 2), -4), (4, (3,), -5), (6, (1, 2), -4)), ((0, (2, 3), -4), (3, (1, 2), -4), (6, (0, 1, 2), -3))), -.5)
    for h in range(7): springs(g, h, ((1.2, 2.4, 0, -1), (5.2, 2.4, 0, -1)) if h > 1 else ((0.2, 7, 0, -2),)); pads(g, h, 1, 100, 260); gears(g, h, G1, -1 if h > 1 else -4); (high(g, h, (2, 3), -4 + h) if h > 3 else None)
    [kick(g, q, -2) for q in range(16, 53, 4)]; [shh(g, q, -4 + q * .06) for q in range(18, 54, 4)]; [P("steps", eq(cut(semi(smp("Cajon_hit3_f_rr1"), 2), .09, 60), hp(250)), t(g, q), v, .5) for q, v in ((30, -3), (32, -4), (34, -5), (36, -6), (38, -7))]; [door(g, q, -8 + (q - 36) * .4) for q in (36, 44, 48, 50, 51, 52, 53)]; give(g, ("い い よ", "ほ ら"))
    cho(sc(8), False, True); crowd("ど お ぞ", sc(8), 10.4, CC[sc(8), 1][1], v=2); crowd("い い よ", sc(8), 27.2, CC[sc(8), 3][1], v=2, con=(0, -4, -5)); give(sc(8), ("ど お ぞ", "い い よ"))
    cho(sc(9), True, True); crowd("ど お ぞ", sc(9), 10.4, CC[sc(9), 1][1], v=2); crowd("い い よ", sc(9), 27.2, CC[sc(9), 3][1], v=2, con=(0, -4, -5)); give(sc(9), ("ど お ぞ", "ど お ぞ")); [P("star", bead(n, 1.4), t(sc(9), q), v, p) for q, n, v, p in ((33, "E6", 0, -.8), (36, "B5", -2, .7), (39, "G#6", 0, .8), (42.5, "E6", 0, -.6), (44, "B6", -1, .5), (45, "G#6", -3, -.3))]
    # ---- 10（嬰ヘ長調）: はちまん・ろくせん・さんびゃく・きゅうじゅう・きゅう
    g = sc(10); P("boom", K["boom"], t(g), 3); P("cym", cym(), t(g), 0, .2); [kick(g, q, v) for q, v in ((0, 0), (6, -2), (10, -1), (16, 0), (22, -3), (26, -2), (32, 0), (36, -2), (38, -1), (42, -2), (44, -1), (46, -2), (48, 0))]; [door(g, q, 2) for q in (8, 24, 36, 42)]; [door(g, q, v) for q, v in ((47, -4), (48, 1), (50, 2))]; watch(g, 0, 52, 2); [shh(g, q, -2) for q in (4, 12, 20, 28, 34, 40, 46)]
    for i, (kd, fm, oc) in enumerate([VAR[k_] for k_ in (1, 2, 5, 7, 3, 6)]):
        r = np.random.default_rng(90 + i); N = [(a - t(g) + .1 + r.uniform(-.012, .012), d, p + (oc if oc < 0 else 0) + (-5, 0, 0, 0, 0, 7)[i], w, "") for a, d, p, w, f in S10]; P("chant", st(T.sing(N, 7.6, kd, seed=90 + i, formant=fm)), t(g) - .1, (0, 0, -1, -3, -4, -3)[i], (-.8, .8, -.45, .45, -.95, .95)[i])
    for h in range(7): b, c = CC[g, h]; springs(g, h, ((.4, 7.2 if h < 6 else 3.2, 0, 1),)); P("sub", fade(clip(st((osc(np.full(int((7.4 if h < 6 else 3.2) * q16 * SR), hz(b)))).astype(F)) * .8, 3, .85), 6, 30), t(g, h * 8 + .4), 0); P("high", choir([c[1] + 12, c[2] + 12, c[3] + 12], 1.0 if h < 6 else .5, 10, 100, "a"), t(g, h * 8), 1); stab(g, h, ((0, 3.6, 0), (4, 1.6, -2), (6, 1.8, -1)) if h % 2 == 0 and h < 6 else (((0, 1.7, 0), (2, 1.7, 0)) if h == 6 else ((0, 1.7, 0), (2, 1.7, -2), (4, 3.7, 0))), 0, (2,), 7000, 2300); gears(g, h, G3 if h < 6 else ()); tines(g, h, ((0, 3.8, 0), (4, 1.8, -2), (6, 2, -1)) if h % 2 == 0 and h < 6 else ((0, 1.9, 0), (2, 1.9, -1)))
    P("bead", bead("F#4", 4.0), t(g, 52), 0, 0); P("boom", K["boom"], t(g, 50), 0)
    # ---- 11（変イ長調）: あと ひとつ、足りない。灯りが、消えていく。時計が、だんだん、おそくなる
    g = sc(11); wall(g, 0, 30, 1); q, k, d = 0.0, 0, 1.0
    while q < 56: P("watch", WT[k % 4], t(g, q), 2 - (q / 56) * 2, (.35, .5)[k % 2]); d = 1.0 if q < 16 else min(4, d * 1.06); q += d; k += 1
    [P("wall", WC[k_ % 2], t(g, q_), 1, -.4) for k_, q_ in enumerate((32, 37, 42.6, 49))]; [pads(g, h, -1 - h * .4, 200, 400, 1.1) for h in range(7)]
    for q_, ns, v in ((0, "Db3 Ab3 C4", 0), (12, "F4", -4), (16, "F3 C4 Ab4", 0), (28, "G4", -4), (32, "Bb2 F3 Db4", -1), (40, "C3 Ab3 Eb4", -1), (48, "Eb3 Bb3 F4", -2), (52, "G4", -5)): [P("piano", pno(n, .36, 2.8), t(g, q_) + j * .012, v - j * .7, (-.3, 0, .25)[j % 3]) for j, n in enumerate(ns.split())]
    for i, q_ in enumerate((33, 36, 38.5, 42, 45, 48, 51)): P("light", bead(("F6", "Eb6", "C6", "Bb5", "Ab5", "F5", "Eb5")[i], .5)[: int(.16 * SR)] * np.linspace(1, 0, int(.16 * SR))[:, None].astype(F), t(g, q_), -i * .8, (-.8, .7, -.5, .8, -.3, .5, 0)[i])      # 灯りが、ひとつずつ消える
    # ---- 12（変ロ長調）: わたしの うたの 一秒を、きみに あげる
    g = sc(12)
    for q_, ns, v in ((0, "Eb3 Bb3 G4", 0), (6, "D4", -5), (8, "D3 A3 F4", -1), (14, "C4", -5), (16, "G2 D3 Bb3 F4", 0), (22, "D4", -5), (24, "C3 G3 Eb4", -1), (30, "G4", -5), (32, "D3 Bb3 F4", 0), (38, "Bb4", -5), (40, "Eb3 G3 Bb3 F4", 0), (46, "Bb4", -5), (48, "F2 C3 G3 Bb3", 0)): [P("piano", pno(n, .4, 2.6), t(g, q_) + j * .014, v - j * .6, (-.35, -.1, .15, .35)[j % 4]) for j, n in enumerate(ns.split())]
    [P("watch", WT[k_ % 4], t(g, q_), 0 - k_ * .4, (.35, .5)[k_ % 2]) for k_, q_ in enumerate((3, 7.5, 12.5, 18, 24, 30.5, 37.5, 45, 52))]; [pads(g, h, 0, 260, 420, 1.1) for h in range(6)]
    # ---- 朝（ハ長調・12秒）: 借りた12秒が、まとめて返ってくる。時計の音は、ひとつも鳴らない。はじめの ハ の音が、わたしの一秒
    P("dawn", bead("C3", 9.0) * np.exp(-t_(9.0)[:, None] / 5.5).astype(F), t(RET), 3, 0); P("dawn", bead("C4", 7.0), t(RET), -4, 0)
    for i, n in enumerate(("G3", "E4", "G4", "A4", "B4", "D5", "E5", "F#5", "G5", "B5")): P("dawn", bead(n, 6.5) * np.exp(-t_(6.5)[:, None] / 5.0).astype(F), t(RET) + .5 + i * .17, (0, -1, -2, -4, -2, -2, -4, -5, -5, -7)[i], (-.4, .4, -.6, .6, -.2, .7, -.7, .3, -.5, .8)[i])
    P("dawnpad", choir(("C4", "G4", "B4", "E5"), 4.6, 900, 700), t(RET), 0); P("dawnpad", choir(("C4", "F4", "A4", "D5"), 4.3, 500, 600), t(RET, 32), 1); P("dawnpad", choir(("E4", "G4", "C5", "D5"), 2.4, 300, 300, "a"), t(RET, 64), 2); P("dawnpad", choir(("D4", "F4", "A4", "C5"), 1.1, 150, 150, "a"), t(RET, 80), 3); P("dawnpad", choir(("D4", "G4", "C5", "D5"), .98, 100, 60, "a"), t(RET, 88), 4)
    u = t_(4.4); [P("sub", fade(st((np.sin(2 * np.pi * hz(N_(n)) * u) * .7 + .3 * np.sin(2 * np.pi * hz(N_(n) + 12) * u)).astype(F))[:int(d * SR)], 400, 500), t(RET, q_), v) for n, q_, d, v in (("C2", 0, 4.2, -4), ("F1", 32, 4.2, -3), ("E1", 64, 2.0, -2), ("D2", 80, 1.0, -2), ("G1", 88, .95, -1))]
    [P("theme", bead(n, 2.6), t(RET, q_), v, p) for q_, n, v, p in ((16, "C6", 0, .4), (20, "B5", -1, -.2), (22, "G5", -2, .3), (24, "A5", 0, -.4), (40, "E6", 0, .4), (44, "D6", -1, -.3), (48, "C6", 0, .2), (52, "A5", -1, -.4), (56, "G5", -1, .3))]; [P("gear", gear(n), t(RET, q_), v, p) for q_, n, v, p in ((18, "E6", -4, .7), (26, "G6", -6, -.7), (42, "B5", -5, .5), (46, "D6", -4, -.5), (50, "F#6", -6, .6), (54, "G6", -5, .7), (66, "G5", -4, -.7), (68, "C6", -3, .7), (70, "D6", -3, -.5), (72, "E6", -2, .5), (76, "G6", -2, -.7))]
    [P("piano", pno(n, .4, 3.0), t(RET, q_) + j * .012, v - j * .5, (-.3, 0, .25, .4)[j % 4]) for q_, ns, v in ((0, "C3 G3", 0), (32, "F2 C3 A3 D4", 0), (48, "F3 C4", -3), (64, "E3 G3 C4 D4", 1), (72, "G4 C5", -2), (80, "D3 A3 C4 F4", 1), (88, "G2 D3 C4 D4", 2), (92, "G4 D5", 0)) for j, n in enumerate(ns.split())]
    [door(RET, q_, v) for q_, v in ((80, -14), (84, -11), (86, -10), (88, -7), (90, -6), (91, -7), (92, -3), (93, -5), (94, -1), (95, -2))]; [kick(RET, q_, v) for q_, v in ((80, -6), (84, -5), (88, -3), (90, -4), (92, -2), (94, -1))]
    # ---- 新しい1日（場面は、もう1秒も欠けない）: 「おはよう」に、街じゅうが「おはよう」と返す
    def small(sg):      # 「きみが 笑う」「きみが 歩く」: 街の音がひいて、きみだけを見る → うしろの半分で、いっせいにもどってくる
        P("boom", K["boom"], t(sg), -2); watch(sg, 0, 60, 1); wall(sg, 0, 30, 1)
        for h in range(4): b, c = CC[sg, h]; springs(sg, h, ((.2, 7, 0, -3),)); pads(sg, h, 3, 120, 260); gears(sg, h, G1, 1); high(sg, h, (2, 3), -3); [P("piano", pno(n, .45, 2.2), t(sg, h * 8 + (0 if h % 2 == 0 else 2)) + j * .012, 4 - j * .5, (-.35, -.1, .15, .4, .3)[j]) for j, n in enumerate([b + 12] + c)]
        [kick(sg, q, -3) for q in (0, 16)]; [kick(sg, q, v) for q, v in ((32, -1), (36, -2), (40, -1), (44, -2), (48, 0), (50, -3), (52, -1), (54, -3), (56, 0), (57, -4), (58, -2), (59, -4), (60, 0), (61, -3), (62, -1))]; [door(sg, q, v) for q, v in ((36, -5), (44, -4), (48, -7), (50, -8), (52, -4), (54, -6), (56, -4), (57, -8), (58, -3), (59, -6), (60, -1), (61, -3), (62, 0), (63, 1))]; [shh(sg, q, -4 + (q - 32) * .12) for q in range(34, 60, 4)]
        for h in range(4, 8): springs(sg, h, ((.4, 1.4, 0, -1), (2.4, 1.4, 0, -2), (4.4, 1.4, 0, -1), (6.4, 1.4, 7 if h % 2 else 0, -2))); stab(sg, h, ((0, 1.5, -4), (2, 1.5, -5), (4, 1.5, -4), (6, 1.5, -5)), (h - 4) * 1.4, (2,), 3000 + 1700 * (h - 4), 900 + 500 * (h - 4)); pads(sg, h, 2, 20, 120); gears(sg, h, G3); high(sg, h, (2, 3) if h % 2 == 0 else (1, 3), -2 + (h - 4))
    def day(sg, k, last=False):
        if k == 2: return small(sg)
        P("boom", K["boom"], t(sg), 2 if k in (0, 4) else 0); P("cym", cym(), t(sg), 0 if k % 2 == 0 else -4, .25 * (-1) ** k); n16 = 64; watch(sg, 0, n16, 1)
        [kick(sg, q, 0 if q % 8 == 0 else -1) for q in range(0, n16, 4)] if k != 2 else [kick(sg, q, v) for q, v in ((0, 0), (6, -2), (10, -1), (16, 0), (22, -2), (26, -1), (32, 0), (38, -2), (42, -1), (48, 0), (52, -1), (56, 0), (58, -2), (60, 0), (62, -1))]
        [door(sg, q, .5) for q in range(4, n16, 8)] if k != 2 else [door(sg, q, 1) for q in (8, 24, 40, 56)]; [door(sg, q, v) for q, v in ({0: ((31, -9), (62, -4), (63, -2)), 1: ((15, -10), (47, -10), (58, -5), (59, -7), (61, -4), (62, -3), (63, 0)), 2: ((30, -8), (60, -3), (62, -2), (63, -5)), 3: ((23, -10), (54, -6), (56, 0), (58, -2), (59, -5), (61, -1), (62, -3), (63, 0)), 4: ((31, -9), (47, -10), (62, -4), (63, -2)), 5: ((15, -10), (46, -6), (47, -4))}[k])]; [shh(sg, q, 0) for q in range(2, n16, 4)]
        for h in range(8):
            springs(sg, h, ((1.2, 1.6, 0, 0), (3, .9, 12, -2), (5.2, 1.6, 0, 0), (7, .9, 12 if h % 2 else 7, -2)) if k % 2 == 0 else ((1.2, 1.2, 0, 0), (2.6, 1.0, 12, -2), (4, 1.4, 0, 0), (5.6, 1.0, 7, -2), (7, .9, 12, -2))); stab(sg, h, H1(h) if k not in (2, 5) else (((0, 3.6, 0), (4, 1.6, -2), (6, 1.8, -1)) if h % 2 == 0 else ((0, 1.7, 0), (2, 1.7, -2), (4, 3.7, 0))), 0, ((1,), (2,), (1, 2), (2,), (1, 2), (1, 2))[k]); pads(sg, h, 2, 20, 120); gears(sg, h, (G2, G1, G3)[k % 3]); keysr(sg, h, ((0, 1, 0), (3, 2, -3), (6, 2, -2))); tines(sg, h, ((0, 3.4, -1), (4, 3.4, -2))); high(sg, h, (2, 3) if h % 2 == 0 else (1, 3), 0 if k < 4 else 2)
    for k in range(6): day(NEW + k, k)
    OH = lambda sg, q, h, v=2: crowd("お は よ お", sg, q, CC[sg, h][1], n=8, v=v, con=(-5, 0, 0, -2), pace=.125, last=.4)
    for sg in (NEW, NEW + 4, NEW + 5): OH(sg, 8.6, 1); OH(sg, 24.6, 3)
    crowd("ど お ぞ", NEW + 1, 18.6, CC[NEW + 1, 2][1], v=1); crowd("は い", NEW + 1, 56.6, CC[NEW + 1, 7][1], v=1); crowd("ほ ら", NEW + 2, 10.6, CC[NEW + 2, 1][1], v=1, con=(0, -4)); crowd("ほ ら", NEW + 2, 26.6, CC[NEW + 2, 3][1], v=1, con=(0, -4)); crowd("お は よ お", NEW + 3, 18, CC[NEW + 3, 2][1], v=1, con=(-5, 0, 0, -2), pace=.125, last=.4)
    [chop(NEW + 2, q, N_(n), d, 1, p) for q, n, d, _, p in RIFF if 9.5 < q < 15 or 25 < q < 31.5]; [chop(NEW + 5, q, N_(n) + 2, d, 0, p) for q, n, d, _, p in tuple((q + 48, n, d, v, p) for q, n, d, v, p in RIFF if q < 12)]
    [P("bell", bead(n, 3.4), t(NEW + 4, q), v, p) for q, n, v, p in ((0, "D5", 0, -.4), (4, "A5", -1, .4), (8, "E5", -1, -.6), (12, "C#6", -2, .6), (16, "A5", 0, -.3), (24, "F#5", -1, .5), (32, "D6", 0, -.5), (40, "A5", -1, .3), (48, "B5", 0, -.4), (56, "E6", -1, .5))]; [P("bell", bead(n, 3.4), t(NEW + 5, q), v, p) for q, n, v, p in ((0, "G5", 0, .4), (8, "A5", -1, -.4), (16, "C#6", 0, .6), (24, "B5", -1, -.6), (32, "E6", 0, .3), (40, "C#6", -1, -.5), (48, "D6", 1, .5), (52, "A5", -1, -.3), (56, "F#6", 0, .4))]
    # ---- おわり: ドアをたたく音。小さな声。きみが「どうぞ」
    P("boom", K["boom"], t(FIN), 2); kick(FIN, 0, 0); door(FIN, 0, 1); stab(FIN, 0, ((0, 1.7, 1),), 0, (1, 2)); springs(FIN, 0, ((0, 1.7, 0, 0),)); watch(FIN, 4, 50, 1); wall(FIN, 4, 50, 0); [P("knock", K["knock"], t(FIN, q), v, .5) for q, v in ((8, 0), (9.5, 2), (12, 0), (13.5, 2))]; P("pad", choir(("D4", "F#4", "A4", "E5"), 5.0, 300, 900), t(FIN, 14), -1)
    [P("piano", pno(n, .36, 2.4), t(FIN, q_), v, p) for q_, n, v, p in ((16, "D3", 0, -.3), (16, "A3", -2, 0), (24, "F#4", -3, .3), (32, "G3", 0, -.2), (32, "B3", -2, .1), (40, "D4", -3, .2), (44, "E4", -4, .3), (50, "A2", 0, -.3))]
    P("boom", K["boom"], t(FIN, 55), 1); kick(FIN, 55, 0); door(FIN, 55, 0); [P("piano", pno(n, .5, 3.2), t(FIN, 55) + j * .01, 2 - j * .4, (-.4, -.2, .1, .3, .45)[j]) for j, n in enumerate(("D2", "A3", "F#4", "D5", "A5"))]; P("bead", bead("D6", 3.0), t(FIN, 55), 1, .3); P("bead", bead("A5", 3.0), t(FIN, 55), -1, -.3); P("spring", spring("D2", .5), t(FIN, 55), 0); [P("watch", WT[i % 4], t(FIN, 60 + 2 * i), -i * 1.5, .4) for i in range(6)]
def mixdown(V, out, log=print):
    t = s.t; lv = lambda x, L_, k: FM.lv(k, x, L_); kt = sorted(set(KT)); D_ = lambda x, a=.5, h=.02, r=.13: s.duck(x, kt, a, h, r); rv = lambda x, a, sec, **k: x + hall(x, sec, **k)[:s.n] * a
    LV = dict(watch=-34, wall=-32, murmur=-40, crowd=-19.5, bead=-23, wind=-32, piano=-21.5, knock=-23, spring=-20.5, pad=-28, rev=-33, pend=-18, boom=-25, shh=-33, gear=-28.5, ding=-31, cat=-27, door=-20, saws=-22, high=-30, chant=-20.5, sub=-27, chop=-20.5, dawn=-19, dawnpad=-25, theme=-23, tine=-24, horn=-27, beam=-31, heart=-22, kidlaugh=-26, steps=-27, star=-27, light=-27, bell=-25, cym=-29)
    FX = {"spring": lambda x: D_(body(x, BODY), .88, .015, .06), "pend": lambda x: eq(x, pk(95, 4.5, .8)), "sub": lambda x: D_(x, .9, .015, .06), "crowd": lambda x: ott(eq(x, hp(180)), .35), "bead": lambda x: rv(x, .4, 3.2, lo=400, hi=11000), "star": lambda x: rv(x, .4, 3.0, lo=600), "light": lambda x: rv(x, .5, 2.4, lo=600), "bell": lambda x: rv(x, .3, 2.6, lo=500), "wall": lambda x: rv(x, .3, 1.8, lo=600), "watch": lambda x: rv(x, .06, .8), "wind": lambda x: rv(x, .15, 1.2), "piano": lambda x: D_(rv(ott(x, .22), .14, 2.0, lo=300), .3), "knock": lambda x: rv(x, .25, 1.6, lo=250), "pad": lambda x: D_(far(eq(x, hp(200)), .5, 3.4)[:s.n], .6, .02, .18), "high": lambda x: D_(far(eq(x, hp(400)), .4, 3.0)[:s.n], .5, .02, .18), "gear": lambda x: rv(x, .28, 2.2, lo=700, hi=12000), "ding": lambda x: rv(x, .4, 2.4), "cat": lambda x: rv(x, .25, 1.6), "kidlaugh": lambda x: rv(eq(st(x), hp(250)), .25, 1.6), "door": lambda x: rv(x, .12, 1.2, lo=400), "saws": lambda x: D_(rv(ott(x, .35), .12, 1.6, lo=450), .72, .02, .2), "horn": lambda x: rv(x, .5, 4.0, lo=150), "beam": lambda x: rv(x, .3, 2.6), "steps": lambda x: rv(x, .25, 1.6, lo=300), "cym": lambda x: rv(x, .1, 2.0, lo=900),
          "chant": lambda x: rv(ott(eq(x, hp(200)), .3), .14, 1.3, lo=500), "chop": lambda x: rv(ott(clip(x * neo.mem("chop_pk", lambda: 1 / (np.abs(x).max() + 1e-9)), 3, .9), .3), .25, 2.2, lo=500, pre=25), "dawn": lambda x: rv(x, .5, 4.5, lo=250, hi=11000), "theme": lambda x: rv(x, .5, 4.0, lo=400, hi=11000), "tine": lambda x: D_(rv(ott(x, .3), .14, 1.8, lo=400), .45), "dawnpad": lambda x: rv(x, .5, 4.0, lo=250), "murmur": lambda x: far(eq(x, hp(500)), .5, 2.4)[:s.n]}
    RP = {"piano": [(0, 0), (sc(1), 2), (sc(2), 0), (sc(3), -1.5), (sc(6), 1), (sc(8), -1.5), (sc(11), 3), (SIL, 3), (NEW, -1.5), (FIN, 3)], "saws": [(0, -1), (sc(5), -1.5), (NEW, 0)], "pad": [(0, 0), (sc(3), -2), (sc(5), 0), (sc(8), -2), (sc(10), 0), (NEW, -1)], "tine": [(0, -1.5), (sc(5), -1), (sc(10), 0), (sc(11), -1.5)], "crowd": [(0, 1.5), (sc(3), -.5), (sc(5), -1), (NEW, 0)], "watch": [(0, 0), (sc(11), 6), (SIL, 0), (FIN, 4)], "wall": [(0, 0), (sc(11), 4), (SIL, 0), (FIN, 3)], "gear": [(0, 0), (RET, 5), (NEW, 0)]}
    keep = ("pend", "spring", "sub", "door", "boom", "crowd", "chant", "bead", "dawn", "chop", "heart"); G = FM.tracks(LV, FX, RP, lambda k: "drum" if k in ("pend", "door") else ("free" if k in keep else "mus"), DLV)
    ld = lv(eq(st(vox(V["lead"])), *VEQ), VLV, "lead"); sd = {k: lv(eq(st(vox(V[k], 4, .4)), hp(230), hs(5000, 1.5)), -18, k) for k in ("dl", "dr")}; dbl = pan(sd["dl"], -.92) + pan(sd["dr"], .92); hs_ = lv(eq(st(vox(V["hs"], 2, .3)), hp(230)), -18, "hs"); wh = lv(eq(st(V["wh"]), hp(1300)), -18, "wh"); dv = lv(eq(st(vox(V["dawnv"], 2, .3)), hp(200)), -18, "dawnv"); kid = lv(eq(st(vox(V["kid"], 3, .3)), hp(300), pk(1500, 2, .8)), -15, "kid"); kid = pan(kid, .35) + hall(kid, 1.8, 30, 400, 6000)[:s.n] * .12
    near = s.ramp([(0, 2), (t(HOOK), 0), (t(sc(11)) - .05, 0), (t(sc(11)), 4), (t(sc(12)), 6), (t(RET), 8), (t(RET, 88), 8), (t(NEW), 0), (t(FIN), 0), (t(FIN, 48), 6), (s.full, 6)]); vr = s.ramp([(0, 0), (t(sc(11)) - .05, 0), (t(sc(11)), -.8), (t(SIL), -.8), (t(RET), 0), (t(NEW) - .1, 0), (t(NEW), .5), (t(FIN), .5), (s.full, 0)]); ld = ld * vr
    vo = ld + dbl * dB(-6) + hs_ * dB(-6.5) + wh * dB(-13) + dv * dB(-5) + kid + lv(eq(st(vox(V["cn"], 4, .4)), hp(200)), -18, "cn") * dB(-5); vo += hall(ld + hs_ * .4, 2.4, 30, 420, 7500)[:s.n] * .07 * near + tin(ld, 1.0, 2.0, .12)[:s.n] * .03
    e = envf(vo, 5, 140); e = np.clip((20 * np.log10(e + 1e-6) + 34) / 14, 0, 1); mus = G.pop("mus"); mid = eq(mus, bp(750, 5200, 1)); mus = mus - mid * (1 - dB(-4.5 * e))[:, None].astype(F); del mid; wd = pan(pad(warp(eq(mus, hp(500)), 5, .31, .6, 11), s.n), 0, 1.5) * np.array([1, -1], F); mus = mus + wd * .22; del wd
    mx = clip(G.pop("drum"), 1.5, .5) + G.pop("free", 0) + mus; pts = [(0, 0)]      # 1秒を借りる所: ほんの一瞬、時間が切り取られる
    for i in range(1, 11): pts += [(t(sc(i), 55.2) - .004, 0), (t(sc(i), 55.2) + .006, -26), (t(sc(i) + 1) - .003, -26), (t(sc(i) + 1), 0)]
    pts += [(t(NEW + 2, 63.6), 0), (t(NEW + 2, 63.7), -30), (t(NEW + 3) - .003, -30), (t(NEW + 3), 0)]
    hush = [(t(SIL) - .03, 0), (t(SIL) + .004, -120), (t(RET) - .004, -120), (t(RET), 0)]; mx = mx * s.ramp(sorted(pts + hush + [(s.full, 0)])); vo = vo * s.ramp([(0, 0)] + hush + [(s.full, 0)])      # わたしの一秒: ほんとうに、なにも鳴らない
    FM.loud(vo, mx, [(sc(i), sc(i) + 1) for i in range(1, 13) if i != 5] + [(RET, NEW)] + [(NEW + i, NEW + i + 1) for i in range(6)], log)
    return FM.finish(mx + vo, out, TONE, 700), vo
BODY = 1.2; VLV = -12.2; VEQ = [pk(2700, -2.0, .7), hs(5500, -1.5)]; DLV = {}; TONE = [ls(95, -.5), pk(260, -1.0, .8), hs(9500, 1.0)]
if __name__ == "__main__" and "mix" in sys.argv:
    t0 = time.time(); V = voices(); print("歌", round(time.time() - t0), "秒", flush=True); band(V); print("音の種類", len(s.T) + 6, "作るのに", round(time.time() - t0), "秒", flush=True); y, vo = mixdown(V, sys.argv[sys.argv.index("mix") + 1]); print("長さ", round(len(y) / SR, 1), "秒", round(time.time() - t0), "秒")
if __name__ == "__main__" and "words" in sys.argv:
    x = st(T.sing(ALL, TOT, "clear", seed=2, sCons=2.2, hCons=2.8)); q = vox(x); q = q / np.abs(q).max()
    for nm, a, z in (("はじめ", CALL, HOOK), ("1", sc(1), sc(2)), ("2", sc(2), sc(3)), ("3", sc(3), sc(4)), ("4", sc(4), sc(5)), ("6", sc(6), sc(7)), ("7", sc(7), sc(8)), ("8", sc(8), sc(9)), ("9", sc(9), sc(10)), ("10", sc(10), sc(11)), ("11", sc(11), sc(12)), ("12", sc(12), SIL), ("朝", RET, NEW), ("新1", NEW, NEW + 1), ("新2", NEW + 1, NEW + 2), ("新3", NEW + 2, NEW + 3), ("新4", NEW + 3, NEW + 4), ("新5", NEW + 4, NEW + 5), ("新6", NEW + 5, FIN), ("おわり", FIN, END - .01)): print(f"{nm:<5}: {words(q, max(0, s.t(a) - .2), s.t(z))}", flush=True)
    print("長さ", round(TOT, 1))
