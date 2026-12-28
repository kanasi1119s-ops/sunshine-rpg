#!/usr/bin/env python3
# 「ハニートラップ」のサビの見本（仮）。140・イ短調。低い音で押す、暗い電子のダンス曲
# 言葉: だますつもりが だまされて / うそのつもりが ほんとになって / さわるつもりは なかったのに / はなれるつもりは もうないの
#       甘い 甘い 罠の中 / 落ちたのは どっち？ わたしのほう / 証拠なら ここにある / 心臓の音 聞いて
from hk_lib import *
g = HK(globals(), 140, [("リフ", 4), ("サビ", 16), ("あと", 4)], {"リフ": "intro", "サビ": "chorus", "あと": "solo"}, "/tmp/hk3", seed=203, parts=dict(kc="club", kt=18, wb="warp", b8=37, sub=36, dk=93, tr=54, ss=79, hy=98, pad=85, st=95))
s.use("hb", "heart"); ch, sus, dr, bass, six, mel = g.ch, g.sus, g.dr, g.bass, g.six, g.mel
LC = "Am|E/G#|Gm6|F#m7b5|Fmaj7|E7|Am|E7"      # 低い音が、半音ずつ下りていく（しのび足）
k.chords({"リフ": "Am|E/G#|Gm6|F#m7b5", "サビ": LC + "|Dm7|Am/E|Fmaj7|E7|Dm7|G7|Cmaj7|E7", "あと": "Am|E/G#|Gm6|F#m7b5"})
TS = lambda a, b, c, z: f"E5{a}.5 E5{b}.5 F5{c}.5 E5つ.5 D#5も.5 E5り.5 C5{z}.5 r.5"      # 「〜つもり」の形。4回とも同じ節で、下の和音だけが変わる
N = g.sing({"サビ": TS("だ", "ま", "す", "が") + " | B4だ.5 E5ま.5 G#5さ.75 E5れ.25 B4て1 r1 | " + TS("う", "そ", "の", "が").replace("C5が", "Bb4が") + " | A4ほ.5 C5ん.5 E5と.5 E5に.5 F#5な.25 r.25 E5て1 r.5 | " + TS("さ", "わ", "る", "わ") + " | B4な.5 E5か.25 r.25 G#5た.5 F5の.5 E5に1 r1 | A4は.25 C5な.25 E5れ.5 F5る.5 E5つ.5 D#5も.5 E5り.5 A5わ.5 r.5 | G#5も.5 G#5お.5 E5な.5 D5い.5 B4の1 r1 | "
    "A4あ.5 D5ま.5 F5い.5 A4あ.5 D5ま.5 F5い.5 E5わ.5 D5な.5 | C5の.5 B4な.5 A4か1 r.5 E5お.5 E5ち.5 E5た.5 | F5の.5 C5わ.5 A5ど.25 r.25 F5ち1 r.5 C5わ.5 C5た.5 | D5し.5 B4の.5 G#4ほ1.5 r1.5 | D5しょ.5 D5お.5 D5こ.5 F5な.5 F5ら.5 r.5 A4こ.5 D5こ.5 | F5に.5 D5あ.5 B4る1 r1 B4し.5 D5ん.5 | E5ぞ.5 E5お.5 G5の.5 r.5 G5お.5 E5と1 r.5 | r.5 G#4き.5 B4い.5 E5て1.5 r1"},
    voice="clear", harm=[("サビ", 8, 15)], dyn={"サビ": (.18, .3)})
SPY = "A4 . . C5 . . E5 . D#5 . . E5 . . C5 ."      # しのび足のような形（和音が変わっても、同じ形で）
RFX = {"Am": SPY, "E/G#": "G#4 . . B4 . . E5 . D#5 . . E5 . . B4 .", "Gm6": "G4 . . Bb4 . . E5 . D#5 . . E5 . . Bb4 .", "F#m7b5": "F#4 . . A4 . . E5 . D#5 . . E5 . . C5 ."}
F4 = "O...O...O...O..."
def half(b, i, v=1.0):
    """半分の速さの、重い太鼓"""
    q = i % 2; dr("kc", b, v, K=("O.....O...O.....", "O..O......O..O..")[q], S="........O......."); dr("kt", b, .9 * v, H=("x.x.x.xxx.x.x.x.", "x.x.xxx.x.x.xxxx")[q])
def stem(b, i): bass("b8", b, ("r-----r---r-----", "r--r------r--r--")[i % 2], 104, 26, gate=.95)
b0 = AT["リフ"]
for i in range(4):
    b = b0 + i; six("dk", b, RFX[k.ch(b)], v=92, d=.24); i >= 2 and (half(b, i), stem(b, i)); i < 2 and s.add("sub", b * 4, 3.8, k.rt(k.ch(b), 28), 90); i == 3 and dr("kc", b, 1.0, S="............O.OO")
b0 = AT["サビ"]
for i in range(8):
    b = b0 + i; half(b, i); stem(b, i); ch("st", b, "O.......O......." if i % 2 == 0 else "O...........O.O.", 88, 53, 69, gate=.4)
    if i % 2 == 1: six("dk", b, {"E/G#": ". . . . . . . . . . . . E5 D#5 E5 B4", "F#m7b5": ". . . . . . . . . . . . E5 D#5 E5 C5", "E7": ". . . . . . . . . . . . E5 D#5 E5 B4"}[k.ch(b)], v=90, d=.2)
    sus("pad", b, 70, 50, 66)
    if i == 7: s.ev["kc"] = [e for e in s.ev["kc"] if not b * 4 + 2.9 <= e[0] < b * 4 + 4]; dr("kc", b, 1.0, S="............OOOO")
for i in range(8, 16):      # 後半: 四つ打ちと、うねる低音。前へ走る
    b = b0 + i; q = i % 2
    if i < 15:
        dr("kc", b, 1.0, K=F4, S="....o.......o..."); dr("kt", b, .9, H="x.x.x.x.x.x.x.x.", O="..x...x...x...x."); bass("wb", b, ("r.r.R.r.r.r.R.r.", "r.r.R.r.r.r.r.i.")[q], 104, 28, gate=.8); bass("sub", b, "r---------------", 88); ch("ss", b, ("O__O__O_..O_O_..", "O__O__O_..O_O___")[q], 90, 54, 70, gate=.8)
        if i in (9, 11, 13): six("dk", b, ". . . . . . . . . . . . E5 D#5 E5 C5" if i != 11 else ". . . . . . . . . . E5 D#5 E5 B4 G#4 E4", v=88, d=.2)
    else: dr("kc", b, 1.0, K="O..............."); s.add("hb", b * 4 + 2.25, 1, 58, 124); s.add("hb", b * 4 + 3.1, 1, 58, 116)      # 「聞いて」のあと、心臓の音だけ
s.hit("kt", (b0 + 8) * 4, "C1", 110)
b0 = AT["あと"]
for i in range(4):
    b = b0 + i; six("hy", b, RFX[k.ch(b)], v=96, d=.24); six("dk", b, RFX[k.ch(b)], v=84, d=.22, tr=12) if False else None
    if i < 3: dr("kc", b, 1.0, K=F4, S="....o.......o..."); dr("kt", b, .9, H="x.x.x.x.x.x.x.x.", O="..x...x...x...x."); bass("wb", b, "r.r.R.r.r.r.R.r.", 106, 28, gate=.8); bass("sub", b, "r---------------", 88); ch("ss", b, "O__O__O_..O_O_..", 88, 54, 70, gate=.8)
    else: dr("kc", b, 1.0, K="O..............."); bass("wb", b, "r---............", 110, 28); ch("ss", b, "O___............", 96, 54, 70)
s.ev["hy"] = [e for e in s.ev["hy"] if e[0] < (b0 + 3) * 4 + .2]; s.hit("kt", b0 * 4, "C2", 110)
def cfg(d, H, vk):
    return {"kc": d(lv=-16, tr=(2, -1), peak=15, rm=-28, pl=-30), "kt": d(lv=-22, tr=(2, -1), rm=-26), "b8": d(lv=-16.5, eq=[H(26), ("pk", 900, 2, .8)], duck=1.5), "wb": d(lv=-18.5, eq=[H(55), ("pk", 260, -2, 1)], w=.7, lo=180, duck=3, rm=-30), "sub": d(lv=-20, eq=[H(25), ("lpf", 600)], duck=4), "dk": d(lv=-20, eq=[H(260), ("hs", 7000, -1)], pan=.25, rm=-22, pl=-19, hl=-23, **vk), "ss": d(lv=-19.5, eq=[H(210), ("pk", 400, -2, 1), ("hs", 8000, -3)], w=1.15, duck=3, rm=-28, pl=-22, hl=-27, **vk),
            "hy": d(lv=-18.5, eq=[H(250), ("hs", 7500, -2)], pan=-.1, duck=1, pl=-18, hl=-23), "pad": d(lv=-24, eq=[H(120)], w=1.2, duck=2, pl=-20, hl=-20, **vk), "st": d(lv=-21, eq=[H(230), ("pk", 420, -2, 1)], w=1.15, pl=-19, hl=-24, **vk), "hb": d(lv=-15, eq=[H(30)], rm=-26, pl=-26)}
g.mix(cfg, {"リフ": -13.5, "サビ": -11, "あと": -11}, 2.2, KICKS=("kc",), BASSES=("wb", "b8", "sub"), title="ハニートラップ サビの見本（仮）", SKIP=("hb",))
g.go()
