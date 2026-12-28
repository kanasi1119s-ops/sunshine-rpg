#!/usr/bin/env python3
# 「マスカレード」のサビの見本（仮）。174・ホ短調。ドラムンベース。歌と和音は3つずつ回り、太鼓は4つずつ進む（踊って回る感じ）
# 言葉: 踊って 回って 触って 逃げて / 笑って 泣いて 揺れて 止まって / 仮面の下の わたしを / 見ないで でも 見つけて
#       迷って 落ちて 歌って 抱いて / 閉じて 開けて 黙って 待って / 十二時の 鐘が 鳴るまで / 名前は 言わないで
from hk_lib import *
g = HK(globals(), 174, [("リフ", 4), ("サビ", 18), ("あと", 4)], {"リフ": "intro", "サビ": "chorus", "あと": "solo"}, "/tmp/hk4", seed=204, parts=dict(kc="club", kt=18, kb=15, rs=38, sub=36, dk=93, ss=79, oj=91, pf=62, pad=84))
ch, sus, dr, bass, six, mel = g.ch, g.sus, g.dr, g.bass, g.six, g.mel
T3 = "Em9|Em9|Am6|B7"      # 3拍ずつ変わる和音は、下で手で書く（ここは、小節ごとの目安）
k.chords({"リフ": "Em|Cmaj7|Am6|B7", "サビ": "Em|Cmaj7|B7|Em|Cmaj7|Am7|D|B7|B7|Em|Cmaj7|B7|Em|Cmaj7|Am7|D|Em|Em", "あと": "Em|Cmaj7|Am6|B7"})
def three(L):
    """3つで1組の言葉を、1拍半ずつ。っ は休み。[(高さ3つ, かな3つ)…] → 小節ごとの楽譜"""
    o = []; q = 0.0
    for P, W in L:
        for p, w in zip(P.split(), W): o.append((q, .25 if w[-1] == "っ" else .5, p, w.rstrip("っ"))); q += .5
    B = []; t = 0.0; cur = []; bar = 0
    for a, d, p, w in o:
        while a >= (bar + 1) * 4 - 1e-6: cur.append(f"r{(bar + 1) * 4 - t:g}") if (bar + 1) * 4 - t > 1e-6 else None; B.append(" ".join(cur)); cur = []; bar += 1; t = bar * 4.0
        if a - t > 1e-6: cur.append(f"r{a - t:g}")
        cur.append(f"{p}{w}{d:g}"); t = a + d
    if (bar + 1) * 4 - t > 1e-6: cur.append(f"r{(bar + 1) * 4 - t:g}")
    B.append(" ".join(cur)); return " | ".join(B)
V1 = [("B4 E5 F#5", ("お", "どっ", "て")), ("G5 F#5 E5", ("ま", "わっ", "て")), ("C5 E5 G5", ("さ", "わっ", "て")), ("A5 G5 E5", ("に", "げ", "て")), ("A4 E5 F#5", ("わ", "らっ", "て")), ("G5 F#5 E5", ("な", "い", "て")), ("B4 D#5 F#5", ("ゆ", "れ", "て")), ("A5 F#5 D#5", ("と", "まっ", "て"))]
V2 = [("B4 E5 F#5", ("ま", "よっ", "て")), ("G5 F#5 E5", ("お", "ち", "て")), ("C5 E5 G5", ("う", "たっ", "て")), ("A5 G5 E5", ("だ", "い", "て")), ("A4 E5 F#5", ("と", "じ", "て")), ("G5 F#5 E5", ("あ", "け", "て")), ("B4 D#5 F#5", ("だ", "まっ", "て")), ("A5 F#5 D#5", ("ま", "っ", "て"))]
V2[7] = ("A5 A5 D#5", ("ま", "あっ", "て"))
N = g.sing({"サビ": three(V1) + " | r.5 G5か.5 G5め.5 G5ん.5 F#5の.5 E5し.5 D5た.5 B4の.5 | C5わ.5 G5た.5 G5し1 E5お1 r1 | C5み.5 C5な.5 E5い.5 A5で1 r.5 F#5で.5 F#5も.5 | A5み1 F#5つ.5 F#5け1 D5て1.5 | r4 | r4 | "
    + three(V2) + " | r.5 G5じゅ.5 G5う.5 G5に.5 F#5じ.5 E5の.5 D5か.5 B4ね.5 | C5が.5 G5な.5 G5る1 E5ま.5 E5で.5 r1 | C5な.5 C5ま.5 E5え.5 A5わ1 r.5 F#5い.5 F#5わ.5 | A5な1 F#5い.5 E5で2.5 | r4 | r4"},
    voice="cute", harm=[("サビ", 3, 7), ("サビ", 12, 16)], dyn={"サビ": (.18, .3)})
C3 = [("E2", "E3,G3,B3,E4"), ("C3", "E3,G3,B3,E4"), ("A2", "E3,G3,C4,E4"), ("B2", "D#3,F#3,A3,B3")]      # 3拍ずつの和音
def wheel(b0, v=88, sv=90, oj=False):
    """3小節（12拍）を、3拍×4つの和音で回す"""
    for j, (r_, c) in enumerate(C3):
        q = b0 * 4 + j * 3; [s.add("ss", q + a, d, n2m(p), v + x) for a, d, x in ((0, 1.35, 6), (1.5, 1.35, 0)) for p in c.split(",")]; s.add("rs", q, 1.4, n2m(r_), 104); s.add("rs", q + 1.5, 1.4, n2m(r_), 98); s.add("sub", q, 2.8, n2m(r_) - (12 if n2m(r_) > 40 else 0) + (0 if n2m(r_) > 40 else 0), sv)
        for n_, p in enumerate((c.split(",") * 2)[:6]): s.add("dk", q + n_ * .5, .4, n2m(p) + 24 if n2m(p) < 60 else n2m(p) + 12, 84 + (8 if n_ % 3 == 0 else 0))
        oj and [s.add("oj", q + n_ * .25, .2, n2m(p), 74) for n_, p in enumerate((" ".join(c.split(",")[1:]).split() * 4)[:12]) for p in [nm_(n2m(p) + (24 if n_ % 2 else 12))]]
nm_ = songvoc.nm
BK = ("O.........O.....", "O..-......O..o..")
def dnb(b, i, v=1.0, ride=False):
    """ドラムンベース: キックは1拍めと3拍めのうら、スネアは2と4。あいだに、くだいた太鼓"""
    q = i % 2; dr("kc", b, v, K=BK[q], S="....O.......O..."); dr("kt", b, .9 * v, H="x.x.x.x.x.x.x.x." if not ride else "x.xxx.xxx.xxx.xx", O="..............x." if q else "................"); dr("kb", b, .62 * v, K="..o.......-..o..", S=".......-.-.....-", H="xxx.xxx.xxx.xxx.")
b0 = AT["リフ"]
six("dk", b0, "E5 . . B4 . . F#5 . . G5 . . F#5 . E5 .", v=92, d=.3); six("dk", b0 + 1, "E5 . . B4 . . G5 . . B5 . . G5 . E5 .", v=92, d=.3); six("dk", b0 + 2, "F#5 . . C5 . . G5 . . F#5 . . E5 . C5 .", v=94, d=.3); six("dk", b0 + 3, "F#5 . . D#5 . . A5 . . F#5 . . . . . .", v=96, d=.3)
for i in range(4): sus("pad", b0 + i, 70, 54, 72); i >= 2 and dnb(b0 + i, i, .9); i >= 2 and s.add("sub", (b0 + i) * 4, 3.8, k.rt(k.ch(b0 + i), 28), 92)
s.ev["kc"] = [e for e in s.ev["kc"] if e[0] < (b0 + 3) * 4 + 2.9]; dr("kc", b0 + 3, 1.0, S="............OOOO")
b0 = AT["サビ"]
for h in (0, 9):
    wheel(b0 + h, oj=h > 0); [dnb(b0 + h + i, i, 1.0, ride=h > 0) for i in range(3)]
    for i in range(3, 7):
        b = b0 + h + i; dnb(b, i, 1.0, ride=h > 0); bass("rs", b, "r-----r-r-r-----" if i % 2 else "r-----r-..r-r-i-", 104, 28); bass("sub", b, "r---------------", 94, 28); ch("ss", b, "O_______________" if i in (4,) else "O__O__O___O_____", 90, 52, 70, gate=.95, avoid=(72,) if i == 4 else ()); ch("pf", b, "O.O.O.O.O.O.O.O.", 84, 57, 74, gate=.6)
        h and six("oj", b, " ".join({"Em": "E5 E6 B4 B5 G5 G6 B4 B5", "Cmaj7": "E5 E6 C5 C6 G5 G6 E5 E6", "Am7": "E5 E6 C5 C6 A4 A5 E5 E6", "D": "D5 D6 A4 A5 F#5 F#6 A4 A5"}[k.ch(b)].split() * 2), v=70, d=.18)
    for i in (7, 8):
        b = b0 + h + i; last = h == 0
        if last:      # あいまの2小節: 太鼓が止まって、鍵盤が回る
            six("dk", b, "F#5 . . D#5 . . A5 . . F#5 . . D#5 . B4 ." if i == 7 else "B5 . . A5 . . F#5 . . D#5 . . B4 . . .", v=94, d=.3); i == 7 and dr("kc", b, 1.0, K="O..............."); bass("sub", b, "r-----..........", 94, 28); i == 8 and dr("kc", b, 1.0, S="........O.O.OOOO")
        else: dnb(b, i, 1.0); bass("rs", b, "r-----r-r-r-----", 104, 28); bass("sub", b, "r---------------", 94, 28); ch("ss", b, "O__O__O___O_____", 90, 52, 70); six("dk", b, "E5 . . B4 . . F#5 . . G5 . . F#5 . E5 ." if i == 7 else "E5 . . B4 . . G5 . . B5 . . . . . .", v=94, d=.3); i == 8 and dr("kc", b, 1.0, S="............OOOO")
for q in (0, 36): s.hit("kt", b0 * 4 + q, "C1", 112)
b0 = AT["あと"]; wheel(b0, 92, oj=True); [dnb(b0 + i, i, 1.0, ride=True) for i in range(3)]; six("dk", b0 + 3, "E5 . . . . . . . . . . . . . . .", v=96, d=.8); s.hit("kc", (b0 + 3) * 4, "K", 120); s.hit("kt", (b0 + 3) * 4, "C2", 112); s.hit("kt", b0 * 4, "C2", 110); s.add("sub", (b0 + 3) * 4, 1.5, n2m("E1") + 0, 100) if False else s.add("sub", (b0 + 3) * 4, 1.5, n2m("E2") - 12 + 12, 100); [s.add("ss", (b0 + 3) * 4, 1.4, n2m(p), 98) for p in ("E3", "G3", "B3", "E4")]
def cfg(d, H, vk):
    return {"kc": d(lv=-16.5, tr=(2, -1), peak=15, rm=-26, pl=-28), "kt": d(lv=-22, tr=(2, -1), rm=-26), "kb": d(lv=-25, eq=[H(180)], w=1.2, rm=-24), "rs": d(lv=-18, eq=[H(55), ("pk", 260, -2, 1), ("pk", 1000, 2, .8)], w=.8, lo=180, duck=2.5), "sub": d(lv=-19, eq=[H(25), ("lpf", 600)], duck=3.5), "dk": d(lv=-20.5, eq=[H(260), ("hs", 7000, -1)], pan=.2, rm=-22, pl=-19, hl=-22, **vk), "ss": d(lv=-19.5, eq=[H(200), ("pk", 400, -2, 1), ("hs", 8000, -3)], w=1.2, duck=2.5, rm=-28, pl=-21, hl=-26, **vk), "oj": d(lv=-25, eq=[H(420), ("hs", 9000, -2)], w=1.15, pan=-.2, duck=1.5, pl=-18, hl=-21, **vk),
            "pf": d(lv=-22.5, eq=[H(200), ("pk", 320, -2.5, 1), ("hs", 5000, 2)], pan=-.35, rm=-24, pl=-21, **vk), "pad": d(lv=-22, eq=[H(180)], w=1.25, pl=-18, hl=-18)}
g.mix(cfg, {"リフ": -13.5, "サビ": -11, "あと": -11}, 2.2, KICKS=("kc",), BASSES=("rs", "sub"), title="マスカレード サビの見本（仮）")
g.go()
