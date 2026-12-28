#!/usr/bin/env python3
# 「スキャンダル」のサビの見本（仮）。168・嬰ハ短調。速い電子音のロック（ギターは、かわいたカッティングだけ）
# 言葉: 撮って 撮って 撮りまくって / 世界中に ばらまいて / きみを好きな このわたしを / いちばん きれいに 撮って
from hk_lib import *
g = HK(globals(), 168, [("リフ", 2), ("サビ", 16), ("あと", 4)], {"リフ": "intro", "サビ": "chorus", "あと": "solo"}, "/tmp/hk1", seed=201, parts=dict(kt=20, kc="club", bs=132, sub=36, sl=24, cut=44, hy=98, ss=79, pc=65, st=95, oj=91))
s.use("sh", "shutter", fo=dict(seed=7)); ch, sus, dr, bass, six, mel = g.ch, g.sus, g.dr, g.bass, g.six, g.mel
k.chords({"リフ": "C#m7|A B", "サビ": "C#m7|Amaj7|B|G#7|C#m7|A B|C#m7|G#7|C#m7|Amaj7|B|G#7|C#m7|A B|C#m7|C#m7", "あと": "C#m7|A B|C#m7|C#m7"})
A1 = "G#5と.25 r.25 B4て.5 G#5と.25 r.25 B4て.5 C#5と.5 D#5り.5 E5ま.5 F#5く.25 r.25"
N = g.sing({"サビ": A1 + " | G#5て.5 r.5 C#5せ.5 E5か.5 E5い.5 E5じゅ.5 E5う.5 C#5に.5 | D#5ば.5 F#5ら.5 F#5ま.75 E5い.25 D#5て1 r1 | r.5 G#4き.5 C5み.5 C5お.5 D#5す.5 D#5き.5 D#5な.5 C5こ.5 | C#5の.5 C#5わ.5 G#5た.5 G#5し.5 E5お.5 r.5 E5い.5 F#5ち.5 | G#5ば.5 G#5ん.5 A5き.5 G#5れ.5 F#5い.5 D#5に.5 r.5 B4と.25 r.25 | C#5て1.5 r2.5 | r4 | "
    + A1 + " | G#5て.5 C#5き.5 E5え.5 E5な.5 E5い.5 E5よ.5 E5お.5 C#5に.5 | D#5や.5 F#5き.5 F#5つ.5 E5け.5 D#5て1 r1 | r.5 G#4つ.5 C5な.5 C5い.5 D#5だ.5 D#5て.5 D#5が.5 C5う.5 | C#5つ.5 C#5る.5 G#5よ.5 G#5お.5 E5に.5 r.5 E5い.5 F#5ち.5 | G#5ば.5 G#5ん.5 A5ち.5 G#5か.5 F#5く.5 D#5で.5 r.5 B4と.25 r.25 | C#5て3.5 r.5 | r4"}, harm=[("サビ", 8, 15)], dyn={"サビ": (.24, .32)})
RF = "G#5 . B4 . G#5 . B4 . C#5 . D#5 . E5 . F#5 ."      # サビの頭の形を、シンセが先に鳴らす
GC = "D.xuxuDuxuDuxuDu"
def cutg(b, v=88, pat=GC): k.strum(gt, b, pat, v, pos=9, d=.5, strings=(4, 3, 2, 1), need=3)
gt = s.gtr("cut", 2010)
def shut(b, pat, v=100): [s.add("sh", b * 4 + i / 4, .2, 72 if c == "s" else 60, v) for i, c in enumerate(pat) if c != "."]
F4, SN, HO = "O...O...O...O...", "....O.......O...", "..x...x...x...x."
b0 = AT["リフ"]
for i in range(2):
    b = b0 + i; six("hy", b, RF if i == 0 else "G#5 . . E5 . . C#5 . B4 . C#5 . E5 . . .", v=92, d=.24); ch("st", b, "O...O...O.O.O.O." if i == 0 else "O..O..O.O.......", 92, 54, 70, gate=.6); dr("kt", b, 1.0, K="O...O...O.O.O.O." if i == 0 else "O..O..O.O.......", S="................" if i == 0 else "........O...OOOO"); bass("bs", b, "r...r...r.r.r.r." if i == 0 else "r..r..r.r.......", 104); shut(b, "............s.s." if i == 0 else ".........sssssss", 92)
b0 = AT["サビ"]
for i in range(16):
    b = b0 + i; q = i % 8; hi = i >= 8
    if q in (0, 1, 2):
        dr("kt", b, 1.0, K=F4, S=SN, H="x.x.x.x.x.x.x.x.", O=HO); bass("bs", b, ("r.rrR.r.r.rrR.r.", "r.rrR.r.r.rrR.i.")[q % 2], 104, gate=.75); cutg(b); ch("ss", b, "O__O__O_..O_O_.." if q != 2 else "O__O__O_O_______", 92, 54, 71, gate=.8); ch("pc", b, "..O...O...O...O.", 90, 56, 74, gate=.5) if hi else None
    elif q == 3:      # ギターと声だけ。太鼓は、ふちだけ
        dr("kt", b, .9, SS="....x.......x...", K="O..............."); bass("bs", b, "r---------------", 96); ch("st", b, "O...O...O...O...", 86, 54, 70, gate=.4); cutg(b, 80, "D...D...D...DuDu") if hi else None
    elif q == 4: dr("kt", b, 1.0, K="O..O..O.O..O..O.", S=SN, H="x.x.x.x.x.x.x.x."); bass("bs", b, "r..r..r.r..r..r.", 106, gate=.8); ch("ss", b, "O__O__O_O__O__O_", 94, 54, 71, gate=.85); cutg(b)
    elif q == 5: dr("kt", b, 1.0, K="O..O..O.O..O..O.", S="....O.......O.OO", H="x.x.x.x.x.x.x..."); bass("bs", b, "r..r..r.r..r..i.", 106, gate=.8); ch("ss", b, "O__O__O_O__O__..", 96, 54, 71, gate=.85); cutg(b, 90, "D.xuxuDuxuDuD...")
    elif q == 6 and not hi:      # 「撮って！」のあと、全員が止まって、シャッターが2回
        dr("kt", b, 1.05, K="O...............", S="................", C1="O..............."); bass("bs", b, "r-----..........", 108); ch("ss", b, "O_____..........", 100, 54, 71, gate=.9); shut(b, "........s.......", 120); shut(b, "...........ss...", 110)
    elif q == 7 and not hi: six("hy", b, ". . . . G#5 . B4 . C#5 D#5 E5 F#5 G#5 . F#5 G#5", v=94, d=.2); dr("kt", b, 1.0, S="........O.O.OOOO"); bass("bs", b, "........r.r.r.r.", 104, gate=.7)
    elif q == 6: dr("kt", b, 1.0, K=F4, S=SN, H="x.x.x.x.x.x.x.x.", O=HO, C1="O..............."); bass("bs", b, "r.rrR.r.r.rrR.r.", 104, gate=.75); ch("ss", b, "O_______________", 94, 54, 71, gate=1.0); cutg(b)
    else: dr("kt", b, 1.0, K="O..O..O.O.......", S="........O...OOOO"); bass("bs", b, "r..r..r.r.......", 106, gate=.8); ch("ss", b, "O__O__O_O_......", 96, 54, 71, gate=.8); shut(b, ".........sssssss", 96)
    if q in (0, 1, 2, 4, 5): bass("sub", b, "r---------------" if len(k.cs(b)) == 1 else "r-------r-------", 92)
    if hi and q in (0, 1, 4): six("oj", b, " ".join({"C#m7": "C#5 C#6 G#4 G#5 E5 E6 G#4 G#5", "Amaj7": "C#5 C#6 A4 A5 E5 E6 A4 A5"}[k.ch(b)].split() * 2), v=70, d=.18)
for q in (0, 32): s.hit("kt", b0 * 4 + q, "C1" if q == 0 else "C2", 112)
b0 = AT["あと"]
for i in range(4):
    b = b0 + i
    if i < 3: six("hy", b, (RF, "G#5 . . E5 . . C#5 . D#5 . . F#5 . . D#5 .", RF)[i], v=94, d=.24); six("oj", b, (RF, "G#5 . . E5 . . C#5 . D#5 . . F#5 . . D#5 .", RF)[i], v=74, d=.2, tr=12); dr("kt", b, 1.0, K=F4, S=SN, H="x.x.x.x.x.x.x.x.", O=HO); bass("bs", b, "r.rrR.r.r.rrR.r.", 104, gate=.75); bass("sub", b, "r---------------" if i != 1 else "r-------r-------", 92); ch("ss", b, "O__O__O_..O_O_..", 92, 54, 71, gate=.8); cutg(b); shut(b, "............s.s.", 84)
    else: dr("kt", b, 1.0, K="O...............", C1="O..............."); bass("bs", b, "r---............", 108); ch("ss", b, "O___............", 100, 54, 71, gate=.9); six("hy", b, "C#5 . . . . . . . . . . . . . . .", v=100, d=.4); shut(b, "......s.........", 118)
s.hit("kt", b0 * 4, "C2", 110)
def cfg(d, H, vk):
    return {"kt": d(lv=-16, eq=[("pk", 380, -2, 1)], tr=(2.5, -1), peak=15, rm=-24, pl=-30), "bs": d(lv=-17.5, eq=[H(38), ("pk", 260, -2, 1), ("pk", 1100, 2, .8)], comp=(3, 2.3, 12, 120), peak=14, duck=2, rm=-30), "sub": d(lv=-23, eq=[H(25), ("lpf", 500)], duck=3), "cut": d(lv=-23, eq=[H(260), ("pk", 420, -2, 1), ("hs", 6000, 2)], pan=.55, rm=-22, pl=-24, **vk), "hy": d(lv=-19.5, eq=[H(260), ("hs", 7500, -2)], w=1.0, pan=-.1, duck=1, pl=-19, hl=-24), "oj": d(lv=-25, eq=[H(420), ("hs", 9000, -2)], w=1.1, pan=.2, duck=1.5, pl=-18, hl=-22, **vk),
            "ss": d(lv=-19, eq=[H(200), ("pk", 400, -2, 1), ("hs", 8000, -3)], w=1.15, duck=2.5, rm=-28, pl=-22, hl=-27, **vk), "st": d(lv=-20, eq=[H(210), ("pk", 420, -2, 1)], w=1.1, duck=1, pl=-21, hl=-26, **vk), "pc": d(lv=-22.5, eq=[H(240), ("pk", 420, -2, 1), ("hs", 5000, 2)], pan=-.45, rm=-24, pl=-22, **vk), "sh": d(lv=-24, eq=[H(400)], peak=15, rm=-20, pl=-26)}
g.mix(cfg, {"リフ": -11.5, "サビ": -10.8, "あと": -10.8}, 1.8, KICKS=("kt",), BASSES=("bs", "sub"), title="スキャンダル サビの見本（仮）", SKIP=("sh",))
g.go()
