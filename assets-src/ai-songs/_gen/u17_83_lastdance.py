#!/usr/bin/env python3
# U17-83「ラストダンス」（仮）— 重音テト（クリア）。118・夜の踊れるポップ。Aメロは変ホ短調、サビで1音上がってヘ短調（変イ長調）
# 2026-12-29 0:20「良い」「全部」の5曲のうち、5曲め。サビの見本（hk_05）から作りはじめた
# 物語: 閉店まぎわのフロア。明日には別れるふたりが、最後の1曲を踊る。合鍵はもう返した。友だちに戻る練習は、ぜんぜんうまくできない。十二時を指したら、魔法じゃなくて、終電がくる。
#   「あと三分だけ 恋人でいて」。（後半）音楽が止まっても、ふたりは踊っている
# この曲だけのもの:
#   ① 「あと三分だけ」と歌ってから、ちょうど三分で、曲が終わる（仕上げで合わせる）
#   ② Aメロの旋律は、1オクターブ下から跳び上がる。サビは、1音上の調へ、急に飛ぶ
#   ③ となりの部屋から聞こえるような、こもった音で始まって、ドアが開くと、フロアの音になる
# 使わないもの: 歪んだギター・クラップ・上がっていく効果音・ジャズ・やまびこ・オーケストラの楽器。題名の言葉は、歌詞に出さない
from hk_lib import *
g = HK(globals(), 118, [("ドア", 8), ("フロア", 16), ("終電", 8), ("三分", 16), ("あいま", 4)], {"ドア": "intro", "フロア": "verse", "終電": "pre", "三分": "chorus", "あいま": "solo"}, "/tmp/song83", seed=283, sw16=.05,
       parts=dict(kg="garage2", kt=17, bs=24, sub=36, ep=74, rp=(62, dict(rc=dict(keep=1.1, tail=.05, fade=.007))), cut=44, ss=79, gl=81, oj=91, pad=84, dp=85, vs=93))
ch, sus, dr, bass, six, mel = g.ch, g.sus, g.dr, g.bass, g.six, g.mel
PRG = "Dbmaj9|Eb/Db|Cm7|F7|Bbm9|Eb9sus4|Abmaj7|C7"
k.chords({"ドア": "Dbmaj9|Eb/Db|Cm7|Fm9|Dbmaj9|Eb/Db|Cm7|Bb7sus4", "フロア": "Ebm9|Ebm9|Cbmaj7|Bb7|Ebm9|Ebm9|Cbmaj7|Bb7|Abm9|Bbm7|Cbmaj7|Db9sus4|Abm9|Gbmaj7/Bb|Cbmaj7|Bb7sus4".replace("Cb", "B"), "終電": "Bmaj7|Db/B|Bbm7|Ebm9|Abm9|Bbm7|Bmaj7|C7sus4 C7", "三分": PRG + "|Dbmaj9|Eb/Db|Cm7|Fm9|Bbm9|C7|Fm9|Fm9", "あいま": "Dbmaj9|Eb/Db|Cm7|Fm9"})
N = g.sing({
    "フロア": "Bb3へ.25 Bb3い.25 Gb4て.5 Gb4ん.25 F4ま.25 Eb4ぎ.25 Db4わ.25 Eb4の.5 r.5 Bb4あ.25 Bb4か.25 Ab4い.5 | Gb4しょ.5 Gb4お.25 F4め.25 Eb4い1 r2 | B3ふ.25 B3ろ.25 Gb4あ.5 Gb4に.25 F4の.25 Eb4こっ.5 F4た.5 r.5 Bb4ふ.25 Bb4た.25 Ab4り.5 | F4の.5 D4か.5 F4げ1 r2 | "
        "Bb3こ.25 Bb3れ.25 Gb4で.5 Gb4さ.25 F4い.25 Eb4ご.25 r.25 Db5て.5 r.5 Bb4わ.25 Bb4ら.25 Ab4う.5 | Gb4き.5 Gb4み.25 F4の.75 r1.5 Bb3み.25 Bb3ぎ.25 Bb3て.5 | Gb4が.5 r.25 Gb4ちょ.25 r.25 F4と.75 r.5 Eb4ふ.25 Eb4る.25 Bb4え.5 Ab4て.5 | F4い.5 D4た1.5 r2 | "
        "Eb4あ.25 Eb4い.25 B4か.5 B4ぎ.25 Bb4わ.25 Ab4も.5 Ab4お.5 r.5 Eb4か.25 Eb4え.25 Ab4し.5 | Db5た.5 Bb4か.5 F4ら1 r2 | Eb4ぽ.25 Eb4け.25 r.25 B4と.25 Bb4の.5 Ab4な.25 Gb4か.75 r.5 Gb4す.25 Gb4こ.25 Bb4し.5 | Ab4か.5 F4る.5 Eb4い1 r1.5 Eb4と.25 Eb4も.25 | "
        "B4だ.5 B4ち.25 Bb4に.75 r.5 Ab4も.25 Ab4ど.25 B4る.5 Bb4れ.5 Ab4ん.5 | Bb4しゅ.5 Db5う1 r1.5 Bb4ぜ.25 Bb4ん.25 Bb4ぜ.25 Bb4ん.25 | Eb5う.5 Db5ま.25 Bb4く.75 r.5 Ab4で.25 Ab4き.25 Bb4な.5 Ab4い.5 Gb4ま.5 | Ab4ま1.5 r2.5".replace("Bb7", "Bb7"),
    "終電": "r.5 Eb4と.25 Eb4け.25 Bb4い.5 Bb4が.25 Ab4じゅ.5 Ab4う.25 Gb4に.5 Ab4じ.5 Gb4お.5 | Db5さ.5 Db5し.5 Bb4た.5 Ab4ら1 r1.5 | r.5 Db4ま.25 Db4ほ.25 Bb4お.5 Bb4じゃ.25 Ab4な.5 Gb4く.25 F4て.5 r1 | Bb4しゅ.25 Bb4う.25 Eb5で.5 Eb5ん.25 Db5が.75 r.25 Bb4く.75 Gb4る1 | "
        "r.5 Eb4だ.25 Eb4か.25 B4ら.5 r.5 B4そ.25 B4の.25 Bb4て.5 Ab4お.5 r.5 | Db5も.25 Db5お.25 F5い.5 F5ち.25 Eb5ど.5 Db5だ.25 Bb4け1 r1 | r.5 Bb4つ.5 Eb5な.5 Eb5い.5 F5で.5 Gb5い.5 F5い1 | ~1 r3",
    "三分": "Ab4さ.25 Ab4よ.25 F5な.5 F5ら.25 Eb5の.5 C5ま.25 C5え.5 Ab5に.5 r1 | r.5 Eb5も.5 G5い.25 r.25 Eb5きょ.5 Bb4く1 r.75 r.25 | Bb4あ.25 Bb4と.25 Eb5さ.5 Eb5ん.25 C5ぷ.5 C5ん.25 Eb5だ.5 G5け.5 r1 | r.5 F5こ.25 F5い.25 Eb5び.5 C5と.25 A4で.5 C5い.5 F5て1 r.25 | "
        "F5こ.5 F5の.25 Db5きょ.5 Db5く.25 Bb4が.5 r.5 Db5お.25 F5わ.25 Ab5る.5 Ab5ま.5 | F5で1.5 r.5 Db5し.25 Db5ら.25 F5な.5 Db5い.5 r.5 | C5ふ.25 C5り.25 Eb5し.5 Eb5て.5 r.5 C5お.5 Ab5ど.25 r.25 G5て1 | r4 | "
        "Ab4ほ.25 Ab4ど.25 F5け.5 F5た.25 Eb5く.5 C5つ.25 C5ひ.5 Ab5も.5 r1 | r.5 G5き.25 G5づ.25 Eb5か.5 Eb5な.5 Bb4い.5 Eb5で.5 r1 | G4と.25 G4け.25 Eb5い.5 Eb5の.25 C5は.5 C5り.25 G5も.5 r.5 Eb5み.25 Eb5な.25 G5い.5 | F5で.5 Eb5い.25 C5て1 r1.25 C5あ.25 C5し.25 Eb5た.5 | "
        "F5の.5 F5こ.25 Db5と.5 Db5わ.25 Bb4あ.5 Db5し.25 Db5た.25 Ab5な.5 Ab5く.5 F5か.5 | E5ら1 r.5 C5い.25 C5ま.25 G5だ.5 E5け.5 r1 | r.5 C5な.25 C5ま.25 Eb5え.5 G5お.5 r.5 Ab5よ.5 G5ん.5 F5で.5 | ~2 r2"},
    voice="clear", harm=[("三分", 4, 7), ("三分", 12, 16), ("終電", 5, 8)], dyn={"フロア": (-.16, -.04), "終電": (0, .22), "三分": (.18, .32)}, dbl=[("三分", 0, 16), ("終電", 4, 8)])
gt = s.gtr("cut", 2050)
def cutg(b, v=84, pat="..x.D.ux..x.D.uD", pos=8): k.strum(gt, b, pat, v, pos=pos, d=.45, strings=(4, 3, 2, 1), need=3)
F4, SN = "O...O...O...O...", "....O.......O..."
def groove(b, i, v=1.0, full=True, hats=2):
    q = i % 2; dr("kg", b, v, K=F4 if full else ("O.....o...O.....", "O..o......O..o..")[q], S=SN, SS=("......-..-....-.", "......-..-.-..-.")[q]); hats >= 1 and dr("kg", b, v, H="x.-xx.-xx.-xx.-x"); hats >= 2 and dr("kg", b, v, O="..x...x...x...x.", P="-=x=-=x=-=x=-=x=")
BP = ("r..R..r.r-.R.5r.", "r..R..r.r-.R.ri.")
RF = ("r:.5 C6:.25 Ab5:.25 F5:.5 Eb5:.5 r:.25 F5:.25 Ab5:.5 C6:1", "Bb5:.5 G5:.5 Eb5:.5 G5:.5 r:.25 Bb5:.25 G5:.5 Eb5:1", "r:.5 Bb5:.25 G5:.25 Eb5:.5 C5:.5 r:.25 Eb5:.25 G5:.5 Bb5:1", "Ab5:.5 G5:.5 F5:.5 Eb5:.5 C5:1 r:1")      # 前奏と、あいまの節
# ============ 1. ドア（となりの部屋から聞こえるような、こもった音。5小節めで、ドアが開く） ============
b0 = AT["ドア"]
for i in range(8):
    b = b0 + i; groove(b, i, .96, True, 2 if i >= 4 else 1); bass("bs", b, BP[i % 2], 102, gate=.8); ch("ep", b, "O..O..O_..O_O_..", 88, 54, 71, gate=.8); mel("gl", b, RF[i % 4], v=90); i >= 4 and cutg(b); i >= 4 and ch("rp", b, "..O...O..O....O.", 88, 57, 75, gate=.6); bass("sub", b, "r-----..r-----..", 84)
    if i == 7: s.ev["kg"] = [e for e in s.ev["kg"] if not b * 4 + 1.9 <= e[0] < b * 4 + 4]; [k.cut(st, b * 4 + 2, b * 4 + 4) for st in ("bs", "ep", "cut", "rp", "sub", "gl")]
s.hit("kt", (b0 + 4) * 4, "C1", 100)
# ============ 2. フロア（かわいた太鼓と、短いベースと、声。歌の休む所で、鍵盤と、ギターが、こたえる） ============
b0 = AT["フロア"]
VB = ("r.......r..r....", "r.......r..r.ri.")
for i in range(16):
    b = b0 + i; q = i % 4; dr("kg", b, .92, K=("O.........O.....", "O..o......O.....")[i % 2], S=SN, SS=("......-..-....-.", "......-..-.-..-.")[i % 2], H="................" if i < 4 else "x.-xx.-xx.-xx.-x"); bass("bs", b, VB[i % 2] if i < 8 else BP[i % 2], 98, gate=.8)
    if i % 2 == 1: ch("rp", b, "........O..O..O." if i < 8 else "........O.OO.OO.", 88, 54, 72, gate=.55)      # こたえ
    if i >= 4 and i % 2 == 0: ch("ep", b, "O_______________", 66, 50, 68, gate=1.0)
    if i >= 8: cutg(b, 78, "..x.D.ux..x.D.ux", 6); bass("sub", b, "r-----..r-----..", 80)
    if i in (3, 11): mel("gl", b, "r:2 F5:.25 Bb5:.25 D6:.5 Bb5:.5 F5:.5" if i == 3 else "r:2 Eb5:.25 Ab5:.25 B5:.5 Ab5:.5 Eb5:.5", v=84)
    if i == 15: s.ev["kg"] = [e for e in s.ev["kg"] if not b * 4 + 2.9 <= e[0] < b * 4 + 4]; dr("kg", b, .95, S="............o.oO")
# ============ 3. 終電（太鼓が、時計のように刻む。4小節ずつ、音がふえる。「つないで いい？」で、全員が止まる） ============
b0 = AT["終電"]
for i in range(8):
    b = b0 + i; ch("pad", b, "O_______________" if len(k.cs(b)) == 1 else "O_______O_______", 74, 54, 72, gate=1.0)
    if i < 4: dr("kg", b, .9, K="O.......O.......", SS="..x...x...x...x.", H="x...x...x...x..."); bass("bs", b, "r-------r-------", 96, gate=.95); ch("rp", b, "O...O...O...O...", 84, 54, 72, gate=.6)
    elif i < 7: dr("kg", b, .96, K=F4, S="....o.......o...", H="x.x.x.x.x.x.x.x."); bass("bs", b, "r.r.r.r.r.r.r.r.", 98, gate=.7); ch("rp", b, "O.O.O.O.O.O.O.O.", 88, 54, 72, gate=.6); ch("ss", b, "O_______________", 72 + (i - 4) * 6, 54, 70, gate=1.0); bass("sub", b, "r---------------", 84)
    else: bass("bs", b, "r...............", 100); dr("kg", b, 1.0, K="O..............."); ch("rp", b, "O...............", 92, 54, 72, gate=.6)
k.cut("pad", (b0 + 7) * 4 + 1.0, (b0 + 8) * 4)
# ============ 4. 三分（サビ。1音上の調へ、急に飛ぶ） ============
b0 = AT["三分"]
OJ = {"Dbmaj9": "Ab4 Ab5 F5 F6 C5 C6 Ab4 Ab5", "Eb/Db": "Bb4 Bb5 G5 G6 Eb5 Eb6 Bb4 Bb5", "Cm7": "G4 G5 Eb5 Eb6 C5 C6 G4 G5", "Bbm9": "Ab4 Ab5 F5 F6 Db5 Db6 Ab4 Ab5", "C7": "G4 G5 E5 E6 C5 C6 G4 G5", "Fm9": "Ab4 Ab5 G5 G6 C5 C6 Ab4 Ab5"}
for i in range(16):
    b = b0 + i; h = i >= 8
    if i == 7: dr("kg", b, 1.0, K="O.....O.........", S="............O.OO", H="x.-xx.-........."); bass("bs", b, "r-....r-........", 104); ch("ep", b, "O_....O_....O_O_", 92, 54, 72); ch("rp", b, "........O.OO.OO.", 94, 57, 75, gate=.55); mel("gl", b, "r:.5 E5:.25 G5:.25 Bb5:.5 C6:.5 r:2", v=92); continue
    if i == 15: dr("kg", b, 1.0, K="O.....O...O.....", S="....O.......O.oO", H="x.-xx.-xx.-xx..."); bass("bs", b, "r..R..r.r-......", 104, gate=.8); ch("ep", b, "O_______________", 88, 54, 72); mel("gl", b, "r:2 C5:.25 Eb5:.25 F5:.25 Ab5:.25 C6:.5 r:.5", v=90); continue
    groove(b, i, 1.0, True); bass("bs", b, BP[i % 2], 104, gate=.8); bass("sub", b, "r-----..r-----..", 86); ch("ep", b, ("O..O..O_..O_O_..", "O..O..O_..O___..")[i % 2], 84, 54, 71, gate=.8); cutg(b, 82); ch("rp", b, "..O...O..O....O." if i % 2 == 0 else "..O...O...O.O.O.", 88, 57, 75, gate=.55)
    ch("ss", b, ("O__O__O_..O_O_..", "O__O__O_..O_____")[i % 2] if i % 8 >= 4 or h else "O_______________", 84 if h else 76, 54, 70, gate=.85)
    if h and i % 4 != 3: six("oj", b, " ".join(OJ[k.ch(b)].split() * 2), v=66, d=.2)
    if i == 11: mel("gl", b, "r:1.75 C6:.25 Ab5:.25 G5:.25 F5:.25 Eb5:.25 r:1", v=88)
for q in (0, 32): s.hit("kt", b0 * 4 + q, "C1", 104)
# ============ 5. あいま ============
b0 = AT["あいま"]
for i in range(4):
    b = b0 + i; groove(b, i, 1.0, True); bass("bs", b, BP[i % 2], 104, gate=.8); bass("sub", b, "r-----..r-----..", 86); ch("ep", b, "O..O..O_..O_O_..", 86, 54, 71); cutg(b); ch("rp", b, "..O...O..O....O.", 90, 57, 75, gate=.55); ch("ss", b, "O__O__O_..O_O_..", 82, 54, 70); mel("gl", b, RF[i], v=94)
    if i == 3: s.ev["kg"] = [e for e in s.ev["kg"] if not b * 4 + 1.9 <= e[0] < b * 4 + 4]; [k.cut(st, b * 4 + 2, b * 4 + 4) for st in ("bs", "ep", "cut", "rp", "sub", "gl", "ss")]
s.hit("kt", b0 * 4, "C2", 104)
EDIT = [(0, 15.9, "lpf", 480, 620)]; BLINK = [((AT["終電"] + 7) * 4 + 2.0, 1.98)]
def cfg(d, H, vk):
    return {"kg": d(lv=-16.5, tr=(2.5, -1), peak=15, rm=-26, pl=-30), "kt": d(lv=-25, rm=-26), "bs": d(lv=-17, eq=[H(38), ("pk", 260, -1.5, 1), ("pk", 1300, 2, .8)], comp=(3, 2.6, 10, 110), peak=14, duck=2.5, rm=-30), "sub": d(lv=-22, eq=[H(25), ("lpf", 500)], duck=4), "ep": d(lv=-20.5, eq=[H(150), ("pk", 330, -2, 1)], w=1.1, rm=-24, pl=-20, hl=-25, duck=1.5, **vk), "rp": d(lv=-21, eq=[H(180)], pan=-.3, w=.9, rm=-24, pl=-25, **vk), "cut": d(lv=-23.5, eq=[H(280), ("pk", 420, -2, 1), ("hs", 6000, 2)], pan=.6, rm=-22, pl=-23, **vk), "ss": d(lv=-21, eq=[H(210), ("pk", 400, -2, 1), ("hs", 8000, -3)], w=1.2, duck=4, rm=-28, pl=-20, hl=-24, **vk),
            "gl": d(lv=-20.5, eq=[H(320), ("hs", 9000, -2)], pan=-.2, pl=-16, hl=-18), "oj": d(lv=-26, eq=[H(420), ("hs", 9000, -2)], w=1.15, pan=-.25, duck=1.5, pl=-17, hl=-20, **vk), "pad": d(lv=-24, eq=[H(200)], w=1.25, duck=2, pl=-19, hl=-19, **vk)}
g.mix(cfg, {"ドア": -14, "フロア": -14, "終電": -13, "三分": -11.2, "あいま": -11.6}, {"*": 4.4, "フロア": 4.8, "三分": 4.6}, KICKS=("kg",), BASSES=("bs", "sub"), title="ラストダンス（仮）", EDIT=EDIT, BLINK=BLINK)
g.go()
