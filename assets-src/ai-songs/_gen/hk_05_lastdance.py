#!/usr/bin/env python3
# 「ラストダンス」のサビの見本（仮）。118・ヘ短調（変イ長調）。16分が細かくはねる、夜の踊れるポップ
# 言葉: さよならの前に もう一曲 / あと三分だけ 恋人でいて / この曲が 終わるまで / 知らないふりして 踊って
#       ほどけた靴ひも 気づかないで / 時計の針も 見ないでいて / 明日のことは 明日泣くから / 今だけ 名前を 呼んで
from hk_lib import *
g = HK(globals(), 118, [("リフ", 2), ("サビ", 16), ("あと", 2)], {"リフ": "intro", "サビ": "chorus", "あと": "solo"}, "/tmp/hk5", seed=205, sw16=.05, parts=dict(kg="garage2", kt=17, bs=24, sub=36, ep=74, cut=44, oct=52, ss=79, gl=81, oj=91, pad=84))
ch, sus, dr, bass, six, mel = g.ch, g.sus, g.dr, g.bass, g.six, g.mel
PRG = "Dbmaj9|Eb/Db|Cm7|F7|Bbm9|Eb9sus4|Abmaj7|C7"
k.chords({"リフ": "Dbmaj9|C7", "サビ": PRG + "|Dbmaj9|Eb/Db|Cm7|Fm9|Bbm9|C7|Fm9|Fm9", "あと": "Dbmaj9|Fm9"})
N = g.sing({"サビ": "Ab4さ.25 Ab4よ.25 F5な.5 F5ら.25 Eb5の.5 C5ま.25 C5え.5 Ab5に.5 r1 | r.5 G5も.25 G5お.25 Eb5い.25 r.25 Bb4きょ.5 Eb5く1 r1 | G4あ.25 G4と.25 Eb5さ.5 Eb5ん.25 C5ぷ.5 C5ん.25 Bb4だ.5 G5け.5 r1 | r.5 F5こ.25 F5い.25 Eb5び.5 C5と.25 A4で.5 C5い.5 F5て1 r.25 | "
    "F5こ.5 F5の.25 Db5きょ.5 Db5く.25 Bb4が.5 r.5 Db5お.25 F5わ.25 Ab5る.5 Ab5ま.5 | F5で1.5 r.5 Db5し.25 Db5ら.25 F5な.5 Db5い.5 r.5 | C5ふ.25 C5り.25 Eb5し.5 Eb5て.5 r.5 C5お.5 Ab5ど.25 r.25 G5て1 | r4 | "
    "Ab4ほ.25 Ab4ど.25 F5け.5 F5た.25 Eb5く.5 C5つ.25 C5ひ.5 Ab5も.5 r1 | r.5 G5き.25 G5づ.25 Eb5か.5 Eb5な.5 Bb4い.5 Eb5で.5 r1 | G4と.25 G4け.25 Eb5い.5 Eb5の.25 C5は.5 C5り.25 G5も.5 r.5 Eb5み.25 Eb5な.25 G5い.5 | F5で.5 Eb5い.25 C5て1 r1.25 C5あ.25 C5し.25 Eb5た.5 | "
    "F5の.5 F5こ.25 Db5と.5 Db5わ.25 Bb4あ.5 Db5し.25 Db5た.25 Ab5な.5 Ab5く.5 F5か.5 | E5ら1 r.5 C5い.25 C5ま.25 G5だ.5 E5け.5 r1 | r.5 C5な.25 C5ま.25 Eb5え.5 G5お.5 r.5 Ab5よ.5 G5ん.5 F5で.5 | ~2 r2"},
    voice="clear", harm=[("サビ", 4, 7), ("サビ", 12, 16)], dyn={"サビ": (.16, .3)})
gt = s.gtr("cut", 2050); go = s.gtr("oct", 2051)
def cutg(b, v=84, pat="..x.D.ux..x.D.uD"): k.strum(gt, b, pat, v, pos=8, d=.45, strings=(4, 3, 2, 1), need=3)
F4, SN = "O...O...O...O...", "....O.......O..."
def groove(b, i, v=1.0, full=True):
    q = i % 2; dr("kg", b, v, K=F4 if full else "O.....o...O.....", S=SN, SS=("......-..-....-.", "......-..-.-..-.")[q], H="x.-xx.-xx.-xx.-x", O="..x...x...x...x." if full else "................", P="-=x=-=x=-=x=-=x=")
BP = ("r..R..r.r-.R.5r.", "r..R..r.r-.R.ri.")
b0 = AT["リフ"]
for i in range(2):
    b = b0 + i; groove(b, i, .95, i > 0); bass("bs", b, BP[i], 102, gate=.8); ch("ep", b, "O..O..O_..O_O_..", 88, 54, 71, gate=.8); cutg(b); mel("gl", b, ("r:.5 C6:.25 Ab5:.25 F5:.5 Eb5:.5 r:.25 F5:.25 Ab5:.5 C6:1", "Bb5:.5 G5:.5 E5:.5 G5:.5 C6:.5 r:1.5")[i], v=90)
    if i == 1: s.ev["kg"] = [e for e in s.ev["kg"] if not b * 4 + 2.9 <= e[0] < b * 4 + 4]; dr("kg", b, 1.0, S="............O.oO")
b0 = AT["サビ"]
for i in range(16):
    b = b0 + i; h = i >= 8
    if i == 7:      # あいま: 太鼓が半分止まって、鍵盤がこたえる
        dr("kg", b, 1.0, K="O.....O.........", S="............O.OO", H="x.-xx.-........."); bass("bs", b, "r-....r-........", 104); ch("ep", b, "O_....O_....O_O_", 92, 54, 72); mel("gl", b, "r:.5 E5:.25 G5:.25 Bb5:.5 C6:.5 r:.5 Bb5:.25 G5:.25 E5:.5 C5:.5", v=92); continue
    if i == 15: dr("kg", b, 1.0, K="O..............."); bass("bs", b, "r-----..........", 104); ch("ep", b, "O_______________", 88, 54, 72); mel("gl", b, "r:.5 C6:.25 Ab5:.25 F5:.5 Eb5:.5 C5:.5 r:1.5", v=88); continue
    groove(b, i, 1.0, True); bass("bs", b, BP[i % 2], 104, gate=.8); bass("sub", b, "r-----..r-----..", 86); ch("ep", b, ("O..O..O_..O_O_..", "O..O..O_..O___..")[i % 2], 86, 54, 71, gate=.8); cutg(b, 82)
    ch("ss", b, ("O__O__O_..O_O_..", "O__O__O_..O_____")[i % 2] if i % 8 >= 4 or h else "O_______________", 84 if h else 74, 54, 70, gate=.85)
    if h and i % 4 != 3: six("oj", b, " ".join({"Dbmaj9": "Ab4 Ab5 F5 F6 C5 C6 Ab4 Ab5", "Eb/Db": "Bb4 Bb5 G5 G6 Eb5 Eb6 Bb4 Bb5", "Cm7": "G4 G5 Eb5 Eb6 C5 C6 G4 G5", "Bbm9": "Ab4 Ab5 F5 F6 Db5 Db6 Ab4 Ab5", "C7": "G4 G5 E5 E6 C5 C6 G4 G5", "Fm9": "Ab4 Ab5 G5 G6 C5 C6 Ab4 Ab5"}[k.ch(b)].split() * 2), v=66, d=.2)
    if i == 11: mel("gl", b, "r:1.75 C6:.25 Ab5:.25 G5:.25 F5:.25 Eb5:.25 r:1", v=88)
for q in (0, 32): s.hit("kt", b0 * 4 + q, "C1", 104)
b0 = AT["あと"]
b = b0; groove(b, 0, 1.0, True); bass("bs", b, BP[0], 104, gate=.8); bass("sub", b, "r-----..r-----..", 86); ch("ep", b, "O..O..O_..O_O_..", 88, 54, 71); cutg(b); ch("ss", b, "O__O__O_..O_O_..", 84, 54, 70); mel("gl", b, "r:.5 C6:.25 Ab5:.25 F5:.5 Eb5:.5 r:.25 F5:.25 Ab5:.5 C6:1", v=92)
b = b0 + 1; dr("kg", b, 1.0, K="O..............."); bass("bs", b, "r-----..........", 106); ch("ep", b, "O_______________", 90, 54, 72); ch("ss", b, "O_______________", 78, 54, 70); mel("gl", b, "Ab5:.5 G5:.5 F5:1 r:2", v=90)
def cfg(d, H, vk):
    return {"kg": d(lv=-16.5, tr=(2.5, -1), peak=15, rm=-26, pl=-30), "kt": d(lv=-24, rm=-26), "bs": d(lv=-17, eq=[H(38), ("pk", 260, -1.5, 1), ("pk", 1300, 2, .8)], comp=(3, 2.6, 10, 110), peak=14, duck=2.5, rm=-30), "sub": d(lv=-22, eq=[H(25), ("lpf", 500)], duck=4), "ep": d(lv=-20, eq=[H(150), ("pk", 330, -2, 1)], w=1.1, rm=-24, pl=-20, hl=-25, duck=1.5, **vk), "cut": d(lv=-23.5, eq=[H(280), ("pk", 420, -2, 1), ("hs", 6000, 2)], pan=.6, rm=-22, pl=-23, **vk), "ss": d(lv=-21, eq=[H(210), ("pk", 400, -2, 1), ("hs", 8000, -3)], w=1.2, duck=4, rm=-28, pl=-20, hl=-24, **vk),
            "gl": d(lv=-20.5, eq=[H(320), ("hs", 9000, -2)], pan=-.2, pl=-16, hl=-18), "oj": d(lv=-26, eq=[H(420), ("hs", 9000, -2)], w=1.15, pan=-.25, duck=1.5, pl=-17, hl=-20, **vk)}
g.mix(cfg, {"リフ": -13, "サビ": -11.5, "あと": -11.5}, 2.4, KICKS=("kg",), BASSES=("bs", "sub"), title="ラストダンス サビの見本（仮）")
g.go()
