#!/usr/bin/env python3
# 「カウントダウン」のサビの見本（仮）。150・ハ長調。明るいバンドとピアノと電子音
# 言葉: 10 9 8 7 うるさい 心臓 / 6 5 4 3 近すぎる 横顔 / 2 1 ゼロになる その前に / す——（花火がドーン）
#       聞こえなかった もう一回？ / 無理 無理 無理 無理 / 十年ためた 二文字なのに / 花火に もっていかれた
from hk_lib import *
g = HK(globals(), 150, [("リフ", 2), ("サビ", 16), ("あと", 3)], {"リフ": "intro", "サビ": "chorus", "あと": "solo"}, "/tmp/hk2", seed=202, parts=dict(kt=1, kc="club", bs=23, sub=36, pf=62, sp=42, pc=115, oj=91, gl=81, ss=79))
s.use("fw", "firework", fo=dict(seed=5)); ch, sus, dr, bass, six, mel = g.ch, g.sus, g.dr, g.bass, g.six, g.mel
k.chords({"リフ": "Fmaj7|G", "サビ": "Fmaj7|G|Dm7|E7|Am7|D7|G7sus4|G7sus4|Fmaj7|G|C/E|A7|Dm7|Fm6|C|C", "あと": "Fmaj7|G|C"})
N = g.sing({"サビ": "A4じゅ.5 A4う.5 G4きゅ.5 G4う.5 F4は.5 F4ち.5 E4な.5 E4な.5 | r.5 C5う.5 C5る.5 E5さ.5 E5い.5 C5し.25 C5ん.25 G5ぞ.5 E5お.5 | A4ろ.5 A4く.5 G4ご.75 r.25 F4よ.5 F4ん.5 E4さ.5 E4ん.5 | E5ち.5 E5か.5 G#5す.5 G#5ぎ.5 E5る.5 B4よ.25 E5こ.25 D5が.5 B4お.5 | "
    "E5に.75 r.25 E5い.5 E5ち.5 r.5 A4ゼ.5 C5ろ.5 E5に.5 | G5な.5 F#5る.5 r.5 A4そ.5 C5の.5 E5ま.5 F#5え.5 E5に.5 | G5す1.4 r2.6 | r4 | "
    "C5き.5 C5こ.5 C5え.5 E5な.5 G5か.25 r.25 E5た.5 r.5 A4も.5 | B4お.5 B4い.25 r.25 D5か.5 G5い.75 r1.75 | E5む.5 C5り.5 E5む.5 C5り.5 G5む.5 E5り.5 G5む.5 E5り.5 | r.5 A4じゅ.5 A4う.5 C#5ね.5 C#5ん.5 E5た.5 E5め.5 G5た.5 | F5に.5 F5も.5 E5じ.5 D5な.5 D5の.5 A4に.5 r1 | r.5 C5は.5 C5な.5 D5び.5 F5に.5 r.5 F5も.25 r.25 F5て.5 | E5い.5 D5か.5 E5れ1 C5た2 | r4".replace("ゼ", "ぜ")},
    voice="cute", harm=[("サビ", 1, 2), ("サビ", 3, 6), ("サビ", 10, 15)], dyn={"サビ": (.2, .3)})
F4, SN, HO = "O...O...O...O...", "....O.......O...", "..x...x...x...x."
AR = {"Fmaj7": ". A4 C5 E5 . A4 C5 E5 . A4 C5 E5 . A4 C5 E5", "G": ". B4 D5 G5 . B4 D5 G5 . B4 D5 G5 . B4 D5 G5", "C/E": ". G4 C5 E5 . G4 C5 E5 . G4 C5 E5 . G4 C5 E5", "A7": ". A4 C#5 E5 . A4 C#5 E5 . A4 C#5 G5 . A4 C#5 G5", "Dm7": ". A4 C5 F5 . A4 C5 F5 . A4 C5 F5 . A4 C5 F5", "Fm6": ". G#4 C5 F5 . G#4 C5 F5 . G#4 D5 F5 . G#4 D5 F5", "C": ". G4 C5 E5 . G4 C5 E5 . G4 C5 E5 . G4 C5 G5", "E7": ". B4 D5 E5 . B4 D5 E5 . G#4 D5 E5 . G#4 B4 E5", "D7": ". A4 C5 F#5 . A4 C5 F#5 . A4 D5 F#5 . A4 D5 F#5", "Am7": ". A4 C5 E5 . A4 C5 E5 . A4 C5 G5 . A4 C5 G5"}
PF = "O.O.O.O.O.O.O.O."
def full(b, v=1.0, arp=True, oj=None):
    dr("kt", b, v, S=SN, H="x.x.x.x.x.x.x.x.", O=HO); dr("kc", b, v, K=F4); bass("bs", b, "r.r.R.r.r.r.R.r." if len(k.cs(b)) == 1 else "r.r.r.r.r.r.r.r.", 102, gate=.8); bass("sub", b, "r---------------", 90); ch("pf", b, PF, 88, 57, 74, gate=.8); ch("ss", b, "O__O__O_..O_O_..", 88, 54, 71, gate=.8); arp and six("sp", b, AR[k.ch(b)], v=84, d=.5); oj and six("oj", b, oj, v=74, d=.18)
def count(b):
    """数える所: 1拍ずつ、全員で打つ。間は、しんとする"""
    dr("kt", b, 1.0, S="................", H="..............x."); dr("kc", b, 1.0, K=F4); bass("bs", b, "O...O...O...O...".replace("O", "r"), 104, gate=.6); s.mel("pf", b, ("A3,C4,E4:1 G3,C4,E4:1 F3,A3,C4:1 E3,G3,C4:1"), v=94, gate=.4); s.mel("pc", b, "A4,C5,E5:1 G4,C5,E5:1 F4,A4,C5:1 E4,G4,C5:1", v=86, gate=.35)
b0 = AT["リフ"]
for i in range(2):
    b = b0 + i; full(b, 1.0, True); s.mel("gl", b, ("E5:.5 G5:.5 C6:.5 G5:.5 E5:.5 G5:.5 A5:.5 G5:.5", "D5:.5 G5:.5 B5:.5 G5:.5 D5:.5 r:1.5")[i], v=94)
b0 = AT["サビ"]
for i in range(16):
    b = b0 + i
    if i in (0, 2): count(b)
    elif i in (1, 3): full(b, 1.0, True)
    elif i == 4: dr("kc", b, 1.0, K="O...O.O.........", ); dr("kt", b, 1.0, H="........x.x.x.x."); bass("bs", b, "r...r.r.r.r.r.r.", 100, gate=.7); six("sp", b, AR["Am7"], v=80, d=.5); ch("pf", b, "O...O.O.O_______", 90, 57, 74); bass("sub", b, "r---------------", 86)
    elif i == 5: dr("kc", b, 1.0, K="O.O.O.O.O.O.O.O."); dr("kt", b, .95, S="..............OO", H="x.x.x.x.x.x.x..."); bass("bs", b, "r.r.r.r.r.r.r.r.", 104, gate=.7); six("sp", b, AR["D7"], v=84, d=.5); ch("pf", b, PF, 92, 57, 74, gate=.7); ch("ss", b, "O_______________", 82, 54, 71, gate=.95); bass("sub", b, "r---------------", 90)
    elif i == 7: s.mel("gl", b, "r:1.5 C6:.25 B5:.25 A5:.25 G5:.25 E5:.25 D5:.25 C5:.25 D5:.25 E5:.25 G5:.25", v=92); dr("kt", b, 1.0, S="........O.O.OOOO", T1="...........O....")
    elif 8 <= i < 15:
        full(b, 1.0, True, {"C/E": "E5 E6 C5 C6 E5 E6 C5 C6 G5 G6 E5 E6 G5 G6 E5 E6", "Fmaj7": None, "G": None}.get(k.ch(b)) if i in (10,) else None)
        if i == 9: s.mel("gl", b, "r:2.25 G5:.25 A5:.25 B5:.25 D6:.5 B5:.5", v=92)      # 「もう一回？」に、うしろがこたえる
    elif i == 15: full(b, 1.0, True); s.mel("gl", b, "G5:.5 C6:.5 E6:.5 C6:.5 G5:.5 E5:.5 D5:.5 E5:.5", v=92)
s.add("fw", (b0 + 6) * 4 + 1.5, 1, 36, 124); s.add("fw", (b0 + 6) * 4 + 1.7, 1, 60, 110); s.add("fw", (b0 + 7) * 4, 1, 41, 100)
for q, c in ((32, "C1"), (4, "C2"), (12, "C1"), (60, "C2")): s.hit("kt", b0 * 4 + q, c, 108)
b0 = AT["あと"]
for i in range(3):
    b = b0 + i
    if i < 2: full(b, 1.0, True); s.mel("gl", b, ("E5:.5 G5:.5 C6:.5 G5:.5 E5:.5 G5:.5 A5:.5 G5:.5", "D5:.5 G5:.5 B5:.5 G5:.5 D6:.5 B5:.5 G5:1")[i], v=94); s.add("fw", b * 4, 1, 36, 104)
    else: dr("kc", b, 1.0, K="O..............."); s.hit("kt", b * 4, "C1", 112); bass("bs", b, "r---............", 106); ch("pf", b, "O_______........", 98, 57, 76); ch("ss", b, "O___............", 94, 54, 71); s.mel("gl", b, "C6:1 r:3", v=96); s.add("fw", b * 4, 1, 36, 116); s.add("fw", b * 4 + .3, 1, 60, 104)
s.hit("kt", b0 * 4, "C2", 108)
def cfg(d, H, vk):
    return {"kt": d(lv=-17.5, eq=[("pk", 380, -2, 1)], tr=(2.5, -1), peak=15, rm=-22, pl=-28), "kc": d(lv=-18, tr=(2, -1), peak=14, rm=-30), "bs": d(lv=-18, eq=[H(38), ("pk", 260, -2, 1), ("pk", 900, 2, .8)], comp=(3, 2.3, 12, 120), peak=14, duck=2, rm=-30), "sub": d(lv=-22, eq=[H(25), ("lpf", 500)], duck=3), "pf": d(lv=-20, eq=[H(150), ("pk", 320, -2.5, 1), ("hs", 5000, 2)], w=1.0, rm=-24, pl=-22, hl=-27, duck=1, **vk), "sp": d(lv=-22, eq=[H(200), ("pk", 420, -1.5, 1), ("hs", 7000, 1)], pan=-.5, rm=-22, pl=-19, hl=-23, **vk), "pc": d(lv=-21, eq=[H(200)], w=1.1, pan=.3, pl=-20, hl=-25, **vk),
            "ss": d(lv=-20.5, eq=[H(210), ("pk", 400, -2, 1), ("hs", 8000, -3)], w=1.2, duck=2.5, rm=-28, pl=-21, hl=-26, **vk), "oj": d(lv=-23, eq=[H(420), ("hs", 9000, -2)], w=1.1, pan=.35, duck=1.5, pl=-18, hl=-21, **vk), "gl": d(lv=-19, eq=[H(300), ("hs", 9000, -2)], w=1.05, pan=.12, pl=-17, hl=-20), "fw": d(lv=-15.5, eq=[H(34)], peak=14, w=1.1, rm=-24, pl=-18, hl=-15)}
C0 = AT["サビ"] * 4
g.mix(cfg, {"リフ": -11.5, "サビ": -11, "あと": -11}, 1.8, KICKS=("kc",), BASSES=("bs", "sub"), title="カウントダウン サビの見本（仮）", SKIP=("fw",))
VOX["duo"] = [("dbl1", [(C0, -4), (C0 + 3.6, -4), (C0 + 4.2, -12), (C0 + 7.6, -12), (C0 + 8, -4), (C0 + 11.6, -4), (C0 + 12, -12), (C0 + 200, -12)], -.85, .2), ("dbl2", [(C0, -4), (C0 + 3.6, -4), (C0 + 4.2, -12), (C0 + 7.6, -12), (C0 + 8, -4), (C0 + 11.6, -4), (C0 + 12, -12), (C0 + 200, -12)], .85, .2)]
g.go()
