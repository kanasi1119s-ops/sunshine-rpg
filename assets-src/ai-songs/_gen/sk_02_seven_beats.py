#!/usr/bin/env python3
# 芯のためし 2（仮・約40秒・インスト）— 旭さんの15曲のくせから作った、クリーンギター2本とバンド。104・ホ長調
# 旭さんの曲（10/11 3:02 の前半など）の特徴から取ったもの（音の並びは写していない）:
#   ・1つの句が、約7拍 → 4拍子の上で、7拍の句をくり返す。同じ節が、毎回ちがう拍に着くので、ずっと落ち着かない（眠れない感じ）
#   ・主音の連打 → 長3度上がって、すぐもどる → 半音下 → 主音（E E E G# E D# E）
#   ・ギターは分散和音。休みが半分 → 左右の2本が、かわりばんこに弾いて、2本で1つの分散和音になる（同時には弾かない）
#   ・ギターだけで始まり、5小節めに、低音と太鼓が一度に入る。♭Ⅲ（ト の和音）への寄り道
# 使い方: python3 sk_02_seven_beats.py 出力.json → stems.mjs で楽器ごとに書き出し → python3 sk_02_seven_beats.py mix 書き出しのフォルダ 出力.flac
import sys, json, random, os
random.seed(2); BPM = 104; BARS = 18; TOTAL = BARS * 4
fmt = lambda b: f"{round(b, 4):g}"
def line(ev, total=TOTAL):
    """[(拍, 長さ, 音, 強さ, 印)] → 1つのパートの文字列"""
    o, t = [], 0.0
    for a, d, n, v, *m in sorted(ev, key=lambda e: e[0]):
        g = a - t
        while g > 1e-6: o.append(f"R:{fmt(min(g, 4))}"); g -= min(g, 4)
        o.append(f"{n}:{fmt(d)}{m[0] if m else ''}%{int(v)}"); t = a + d
    g = total - t
    while g > 1e-6: o.append(f"R:{fmt(min(g, 4))}"); g -= min(g, 4)
    return " ".join(o)
# ---- ギター: 1小節＝16個。L＝左のギター・R＝右のギター・. ＝どちらも弾かない
GT = [
 "LE3 . RB3 LF#4 . RG#4 LB4 . RF#4 . LG#4 RE5 . LD#5 RB4 .",              # 0  前奏は、ギターも7拍の輪。1周目 Eadd9（ここから28個で、ひと回り）
 "LG#4 . RF#4 LB4 . RG#4 . LE4 . RB3 . . LA2 . RE3 LB3",                    # 1  4拍めから、2周目 A△7(#11)。同じ形のまま、頭の場所だけがずれる
 ". RC#4 LD#4 . RG#4 . LB4 RD#5 . LC#5 RB4 . LG#4 . RD#4 LB4",              # 2
 ". RG#4 . LE4 . RC#4 . . LB2 . RF#3 LB3 . RE4 LF#4 RB4",                   # 3  3拍めから Bsus4。太鼓の合図で、やっと拍の頭が分かる
 "LE3 . RB3 LF#4 . RG#4 LB4 . . . RE5 LG#4 . RB4 LF#4 .",                  # 4  Eadd9
 "LA2 . RE3 LB3 . . RD#4 LG#4 . RB4 . LE4 RC#5 . LB4 RG#4",                # 5  A△7(#11)
 "LC#3 . RG#3 . LB3 RE4 . LD#5 . . RB4 LG#4 . RE4 LG#4 .",                 # 6  C#m9
 "LB2 . RF#3 LE4 . RF#4 LB4 . RC#5 . LB4 RF#4 . LE4 RD#4 LF#4",            # 7  Bsus4 → B
 "LG2 . RD3 LB3 . RE4 LG4 . . RB4 LD5 . RE5 . LB4 RG4",                    # 8  G6（寄り道）
 "LA2 . RE3 LC#4 . RG#4 LB4 . . RE5 . LC#5 RB4 . LG#4 RE4",                # 9  A△9
 "LF#2 . RC#3 LA3 . RE4 LG#4 . RA4 . LC#5 RE5 . LG#4 RC#5 .",              # 10 F#m9
 "LB2 . RF#3 LB3 . RE4 LF#4 . RD#4 LB4 . RF#4 LD#5 . . .",                 # 11 Bsus4 → B
 "LA2 RE3 LB3 RD#4 . LG#4 RB4 LE4 RD#5 . LB4 RG#4 LE5 . RD#5 LB4",         # 12 A△7(#11)（いちばん細かい）
 "LB2 RF#3 LC#4 RE4 . LF#4 RB4 LG#4 RC#5 . LB4 RF#4 LD#5 . RB4 LF#4",      # 13 B6
 "LG#2 RD#3 LB3 RF#4 . LG#4 RB4 LD#4 RF#4 . LB4 RD#5 LF#5 . RD#5 LB4",     # 14 G#m7
 "LC#3 RG#3 LB3 RE4 . LG#4 RB4 LD#5 RE5 . . LB4 . RG#4 . LE4",             # 15 C#m9
 "LA2 . RE3 . LB3 . . RD#4 . . LG#4 . . . RB4 .",                          # 16 A△7(#11)（ギターだけにもどる。だんだん間があく）
 ". . . . . . . . . . . . . . . .",
]
GV = {s: [[] for _ in range(4)] for s in "LR"}
def guitars():
    end = {(s, i): 0.0 for s in "LR" for i in range(4)}
    for b, row in enumerate(GT):
        c = row.split(); assert len(c) == 16, (b, len(c))
        for q, x in enumerate(c):
            if x == ".": continue
            s, n = x[0], x[1:]; a = b * 4 + q / 4 + random.uniform(-.006, .012); i = min(range(4), key=lambda k: end[(s, k)]); L = GV[s][i]
            if L and L[-1][0] + L[-1][1] > a: L[-1][1] = a - L[-1][0]      # 同じ弦の、前の音は、次の音で止まる
            d = min(2.2, 18 * 4 - a); v = {0: 104, 6: 96, 11: 98}.get(q, 84) + random.gauss(0, 5) + (4 if b >= 12 else 0) - (8 if b >= 16 else 0); L.append([a, d, n, max(56, min(116, v))]); end[(s, i)] = a + 1.4
# ---- 主役の節: 7拍ずつ
MEL = [(0.5, .25, "E5"), (.75, .25, "E5"), (1, .5, "E5"), (1.5, .5, "G#5"), (2, .5, "E5"), (2.5, .5, "D#5"), (3, 1.5, "E5"), (4.5, .5, "F#5"), (5, .5, "E5"), (5.5, 1.25, "B4"),
       (7.5, .25, "E5"), (7.75, .25, "E5"), (8, .5, "E5"), (8.5, .5, "G#5"), (9, .5, "F#5"), (9.5, .5, "E5"), (10, 1.5, "F#5"), (11.5, .5, "A5"), (12, .5, "G#5"), (12.5, 1.25, "C#5"),
       (14.5, .25, "F#5"), (14.75, .25, "F#5"), (15, .5, "F#5"), (15.5, .5, "B5"), (16, .5, "A5"), (16.5, .5, "G5"), (17, 1.5, "A5"), (18.5, .5, "B5"), (19, .5, "A5"), (19.5, 1.25, "E5"),
       (21.5, .25, "G#5"), (21.75, .25, "G#5"), (22, .5, "G#5"), (22.5, .5, "C#6"), (23, .5, "B5"), (23.5, .5, "G#5"), (24, 1.5, "A5"), (25.5, .5, "E5"), (26, .5, "F#5"), (26.5, .5, "G#5"), (27, 1.0, "C#5"),
       (28.5, .5, "E5"), (29, 1.0, "F#5"), (30, 1.25, "D#5"),
       (31.5, .25, "G#5"), (31.75, .25, "G#5"), (32, .5, "G#5"), (32.5, .5, "B5"), (33, .5, "D#6"), (33.5, .5, "B5"), (34, 1.5, "G#5"), (35.5, .5, "B5"), (36, .5, "C#6"), (36.5, 1.5, "B5"),
       (38.5, .25, "B5"), (38.75, .25, "B5"), (39, .5, "B5"), (39.5, .5, "E6"), (40, .5, "B5"), (40.5, .5, "F#5"), (41, 1.5, "G#5"), (42.5, .5, "F#5"), (43, .5, "E5"), (43.5, .5, "D#5"), (44, 3.5, "E5")]
def melody(o=0):
    N = "C C# D D# E F F# G G# A A# B".split(); up = lambda n: n if not o else n[:-1] + str(int(n[-1]) + o)
    return [[16 + a + random.uniform(-.004, .01), d * (.94 if d < 1 else 1), up(n), (104 if d >= 1 else 96 if a % 1 == 0 else 84) + (6 if a >= 31 else 0) + random.gauss(0, 3), "~." if d >= 1.25 else ""] for a, d, n in MEL]
# ---- 低音（16分の番号:音:長さ）
BS = {4: "0:E1:2.6 3:E1:.9 6:E1:2.6 10:B1:.9 11:E2:2.6 14:D#2:.9 15:B1:.9", 5: "0:A1:2.6 3:A1:.9 6:A1:2.6 9:E2:.9 10:A1:2.6 14:B1:.9 15:C2:.9", 6: "0:C#2:3.6 6:C#2:1.7 8:G#1:1.7 10:C#2:2.6 13:B1:.9 14:A#1:1.8", 7: "0:B1:2.6 3:B1:.9 6:F#1:2.6 10:B1:2.6 13:A1:.9 14:G#1:1.8",
      8: "0:G1:4.6 6:G1:1.7 8:D2:1.7 10:G1:2.6 14:G1:.9 15:G#1:.9", 9: "0:A1:2.6 3:A1:.9 6:A1:2.6 10:E2:.9 11:A1:2.6 14:G#1:.9 15:G1:.9", 10: "0:F#1:3.6 5:F#1:.9 6:F#1:2.6 10:C#2:1.7 12:A1:1.7 14:A#1:1.8", 11: "0:B1:2.6 3:B1:.9 6:B1:1.7 8:F#1:1.7 10:B1:1.8",
      12: "0:A1:2.6 3:A1:2.6 6:A1:1.7 8:E2:1.7 10:A1:2.6 13:A1:.9 14:A#1:1.8", 13: "0:B1:2.6 3:B1:2.6 6:B1:1.7 8:F#1:1.7 10:B1:2.6 13:B1:.9 14:A1:1.8", 14: "0:G#1:2.6 3:G#1:2.6 6:G#1:1.7 8:D#2:1.7 10:G#1:2.6 13:B1:.9 14:C2:1.8", 15: "0:C#2:3.6 6:C#2:1.7 8:G#1:3.6"}
def bass(): return [[b * 4 + float(q) / 4 + random.uniform(-.004, .01), float(d) / 4, n, (106 if q == "0" else 92) + random.gauss(0, 4)] for b, r in BS.items() for q, n, d in (e.split(":") for e in r.split())]
# ---- 太鼓（録音の生ドラム）: 小節ごとに手で。k 低い太鼓・s スネア（o はとても小さく）・h ハイハット・r ライド・t タム・c クラッシュ
DR = {
 3: dict(k="........X..x....", s="..........o..xXX"),
 4: dict(k="X.....x...x.....", s="....X..o.o..X..o", h="x.x.x.x.x.x.x.xO", c="X..............."), 5: dict(k="X.....x...X...x.", s="....X..o....X.o.", h="x.xxx.x.x.x.x.x."), 6: dict(k="X..x..x...x.....", s="....X....o..X..o", h="x.x.x.x.x.xxx.x."), 7: dict(k="X.....x...X.....", s="....X..o....X.xx", h="x.x.x.x.x.x.x..."),
 8: dict(k="X.........x.....", s="........X......o", h="x...x...x...x...", c="X..............."), 9: dict(k="X..x......x...x.", s="........X....o..", h="x...x...x...x.x."), 10: dict(k="X.....x...X.....", s="....X..o....X..o", h="x.x.x.x.x.x.x.xO"), 11: dict(k="X.....x...X.....", s="....X...x...XxXX", h="x.x.x.x.x......."),
 12: dict(k="X..x..x...x..x..", s="....X..o....X..o", r="x.x.x.x.x.x.x.x.", c="X..............."), 13: dict(k="X..x..x...x..x..", s="....X..o.o..X.o.", r="x.x.x.x.x.x.x.x."), 14: dict(k="X..x..x...X..x..", s="....X..o....X..o", r="x.x.x.x.x.x.x.x."), 15: dict(k="X.....x.X.......", s="....X...........", r="x.x.x.x.........", c="X..............."), 16: dict(k="X...............", c="o...............")}
def parts():
    guitars(); P = []; NM = {"L": "左のギター", "R": "右のギター"}; g = lambda s: {"instrument": "guitar", "volume": .085, "pan": -.95 if s == "L" else .95, "amp": "crystal", "chorus": 0, "reverb": .22, "humanPitch": 0, "sustain": 2.2, "release": .6, "noRestrike": True, "fx": [{"type": "filter", "kind": "highpass", "freq": 120, "q": .7}]}
    for s in "LR": P += [dict(role=f"{NM[s]} {i + 1}", notes=line(v), **g(s)) for i, v in enumerate(GV[s]) if v]
    lead = lambda patch, vol, lp: dict(instrument="lead", patch=patch, volume=vol, pan=0, reverb=.24, noRestrike=True, humanPitch=0, fx=[{"type": "filter", "kind": "lowpass", "freq": lp, "q": .6}])
    P += [dict(role="主役（丸いパルス）", notes=line(melody()), **lead("surgeFormantPulse", .09, 5200)), dict(role="主役の重ね（ガラスの電子ピアノ）", notes=line(melody()), **lead("kfbGlassEp", .06, 9000))]
    P.append(dict(role="ベース", instrument="bass", notes=line(bass()), volume=.2, pan=0, amp="bassSplit", ampDrive=.15, noRestrike=True))
    G = {k: ["."] * (BARS * 16) for k in "kshrc"}
    for b, d in DR.items():
        for k, r in d.items(): assert len(r) == 16, (b, k); G[k][b * 16:(b + 1) * 16] = list(r)
    P += [dict(role=n, instrument=i, notes="g:" + "".join(G[k]), volume=v, pan=0) for k, n, i, v in (("k", "キック", "kick", .2), ("s", "スネア", "snare", .16), ("h", "ハット", "hihat", .1))]
    ride = [[i / 4, .5, "D2", 92 if i % 4 == 0 else 74] for i, c in enumerate(G["r"]) if c != "."]; cr = [[i / 4, 3.5, "C2", 104 if c == "X" else 70] for i, c in enumerate(G["c"]) if c != "."]
    P += [dict(role="ライド", instrument="crash", notes=line(ride), volume=.1, pan=.2), dict(role="クラッシュ", instrument="crash", notes=line(cr), volume=.11, pan=-.2)]
    return P
if __name__ == "__main__" and sys.argv[1] != "mix":
    CH = "Eadd9 Amaj7 C#m7 Bsus4 Eadd9 Amaj7 C#m9 Bsus4 G6 Amaj9 F#m9 Bsus4 Amaj7 B6 G#m7 C#m9 Amaj7 Amaj7"
    json.dump(dict(title="芯のためし 2（仮）", description="仮: 7拍の句・かわりばんこのギター（インスト）", bpm=BPM, beats=4, barsPerChord=1, repeats=1, autoAccompaniment=False, instrumentCheck=False, autoScoop=False, guitarWobble=False, fills=False, chords=CH, parts=parts()), open(sys.argv[1], "w"), ensure_ascii=False, indent=1); print("○ 書いた", sys.argv[1])
if __name__ == "__main__" and sys.argv[1] == "mix":
    D, out_ = sys.argv[2], sys.argv[3]; sys.argv = ["x"]; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools/neo"))
    import glob; from trial import *
    st_ = {k["key"]: k for k in json.load(open(glob.glob(D + "/*.stems.json")[0]))["stems"]}; X = {}
    for k, q in st_.items(): f = q.get("file") or q.get("wav") or glob.glob(D + f"/*-stem-{k}.*")[0]; f = f if os.path.exists(f) else os.path.join(D, os.path.basename(f)); x, sr = sf.read(f, dtype="float32", always_2d=True); assert sr == SR; X[k] = st(x)
    n = max(len(x) for x in X.values()); X = {k: pad(x, n) for k, x in X.items()}; print("ステム", {k: round(lufs(x), 1) for k, x in X.items()})
    L = {"drums": -17.5, "bass": -18, "guitar": -17.5}; FX = {"guitar": lambda x: rv(comp(eq(x, hp(105), pk(210, -3, .8), pk(2600, 4, .7), hs(4200, 6), lp(7300, 3)), -30, 2.5, 8, 120, 3), .1, 1.8, lo=350), "drums": lambda x: rv(eq(x, pk(350, -2, .8), hs(6500, 4)), .05, 1.1, lo=300), "bass": lambda x: x}; M = {k: lv(FX.get(k, lambda x: rv(x, .1, 1.8, lo=350))(x), L.get(k, -16.5 if "Formant" in k else -20)) for k, x in X.items()}
    if "bass" in M: M["bass"] = lv(body(M["bass"], .5), -18)
    q = 60 / BPM * 4; auto = lambda P: np.interp(np.arange(n) / SR, [a * q for a, _ in P], [dB(g) for _, g in P])[:, None].astype(np.float32); M["guitar"] = M["guitar"] * auto([(0, 3.5), (3.9, 3.5), (4.05, 0), (12, 0), (12.1, .8), (15.6, .8), (16, 3), (18, 3)])
    mx = sum(M.values()); out(out_, mx, mx * 0, [pk(300, -1, .8), hs(9000, 1.0)], z=1500)
