#!/usr/bin/env python3
# U17-54「予鈴」（仮）Yorei — カワイイ・フューチャーベースのインスト。4分の4・154・158小節・4分11秒
# 2026-12-27 人間「新しい音源使ってkawaiiフューチャーベースの曲作りましょう。インストで新しい学園生活が始まるみたいにしてください。」
# 音: 見本帳の新しい音（tools/prosound）だけ。この曲のために5つ足した: 111 黒板のチョーク・112 教室の引き戸・113 放送のチャイム・114 ガラスのリード・115 はじける和音。
# お話: 坂の下で予鈴が鳴る → 走る → 桜並木 → 下駄箱 → 廊下（ドアの向こうから、教室の音楽がこもって聞こえる）→ ドアの前（心臓）→ 教室（ドアが開く）
#   → 窓ぎわの席（黒板のチョークの音だけが返事をする）→「ここ、あいてる？」→ おしゃべり → 着席 → 本鈴 → 一時間目（チョークの「トン」）
# この曲だけのしかけ
#   1. 鐘の4つの音（B4 G#5 F#5 C#5。学校のチャイムの本物の旋律は使わない、自作）は、はじめと終わりで、まったく同じ高さ。まわりの調だけがちがう。
#      「教室」の旋律の頭は、この4つの音と同じ形（変ニ長調）。最後の「本鈴」でホ長調になって、はじめて鐘と同じ高さで重なる。
#   2. 旋律のうしろ半分（7・8小節め）は「空席」。教室では、だれも歌わない。窓ぎわでは、チョークだけが答える。「ここ、あいてる？」で友だちの旋律がすわり、本鈴で2人が重なる。
#      友だちの旋律（3度・1度・7度・1度）は、鐘の4つの音と、同時に鳴らしても合うように作った（6度・3度・3度・3度）。
#   3. 廊下のおわりの8小節は、教室の8小節そのものを、ドアの向こうの音にしたもの。8小節が終わって頭にもどる所で、ドアが開く。
#   4. 調は3度ずつ動く: 変ニ → ホ（嬰ハ短調）→ 変ニ → イ → ハ → ホ
# 形の骨組み: くじ（tools/vt3/form_dice.py 540 300 144 --skeleton）の、始まり方（最後の旋律を別の楽器で先に聞かせる）・はじめの4場面・終わり方をもとに、あとはお話に合わせて書いた
# 使わないもの: クラップ・上がっていく効果音・やまびこ（パートの音に入っているうすいものだけ）・オーケストラの楽器
# 使い方: python3 assets-src/ai-songs/_gen/u17_54_yorei.py render [パート…] | mix 出力.flac | json 出力.json | count（置き場は環境変数 WORK、書かなければ /tmp/song54）
import sys, os, numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); sys.path[:0] = [ROOT + "/tools/prosound", ROOT + "/tools/composer"]
from songkit import *
from song1_expr import Song1
BPM = 154; WORK = os.environ.get("WORK", "/tmp/song54")
SC = [("予鈴", 8), ("坂道", 8), ("桜並木", 12), ("下駄箱", 16), ("廊下", 12), ("ドア", 2), ("教室", 16), ("窓ぎわ", 12), ("あいてる", 16), ("おしゃべり", 16), ("着席", 4), ("鐘", 4), ("本鈴", 16), ("全部", 8), ("一時間目", 8)]
AT = {}; _b = 0
for _n, _l in SC: AT[_n] = _b; _b += _l
BARS = _b
s = Song(BPM, BARS, WORK, swing=.018, pre=1, tail=4.5)
for n, p in dict(bell=113, dream=78, fc=80, pop=115, saw=115, stab=95, oct=91, glass=81, soft=82, silk=114, sawl=90, voice=88, chop=87, chopb=87, choir=86, air=84, deep=85, grain=96,
                 felt=68, grand=62, gsoft=63, rhodes=74, pianet=73, ac=55, spark=42, jb=22, neck=29, fmb=39, ana=40, sub=36, growl=41,
                 fut=19, pic=11, funk=8, chill=21, house=17, hyb=20, chalk="chalk").items(): s.use(n, p)
CH = {}                                                                                       # 小節 → 和音の名前（たしかめ用）
def chords(b, names):
    for i, c in enumerate(names): CH[b + i] = c
B = AT["予鈴"]
# ============ 1. 予鈴 ============
chords(0, ["Amaj9", "Dmaj9", "C#m9", "F#13sus4", "G#m7(11)", "F#6/9", "G#13sus4", "Ab13"])
for b in (0, 4):
    s.mel("bell", b, "B4:2+ G#5:2 | F#5:2 C#5:2", v=106, gate=1.9, metric=False); s.mel("bell", b, "B5:2- G#6:2- | F#6:2- C#6:2-", v=62, gate=1.5, metric=False); s.mel("dream", b, "B3:2 G#4:2 | F#4:2 C#4:2", v=78, gate=1.0, metric=False)
s.comp("fc", 0, "A3,E4,G#4,B4,C#5,E5", "O______.O__o__o_", v=100); s.comp("fc", 1, "A3,E4,F#4,C#5", "O______.", v=98)
for i in range(6):
    for p in ("A3", "E4", "F#4", "C#5"): s.add("fc", 6 + i / 3, .27, n2m(p), 74 + 7 * i)
s.comp("fc", 2, "G#3,B3,E4,G#4,D#5", "O__o__o.o__o_.o_", v=98); s.comp("fc", 3, "F#3,E4,G#4,B4,C#5,D#5", "O__o__o.O___....", v=100)
s.comp("fc", 4, "B3,D#4,F#4,C#5", "O______.o_o_o_o_", v=98); s.comp("fc", 5, "A#3,C#4,G#4,C#5", "O______.ooO.ooO.", v=98); s.comp("fc", 6, "F#3,A#3,C#4,F#4,A#4", "O__o__o.o__o__O_", v=102); s.comp("fc", 7, "Gb3,C4,F4,Bb4", "O_o.O...........", v=106)
s.comp("saw", 0, "E4,G#4,C#5,E5", "O_______________", v=96); s.comp("saw", 6, "F#4,A#4,C#5,F5,A#5", "O__o__o.o__o__O_", v=88); s.comp("saw", 7, "C5,F5,Bb5", "O_o.O...........", v=96)
s.mel("choir", 4, "B3,F#4,D#5:4~ | C#4,G#4,A#4,C#5:4~ | F#3,C#4,A#4,F5:4~ | C4,F4,Bb4:1.4 r:2.6", v=80)
s.six("oct", 2, ". G#4 G#5+ . D#5 D#6+ . B4 B5 . G#4 D#5 . G#5+ B5 .", v=88); s.six("oct", 3, "C#5 C#6+ . G#4 G#5+ . D#5 D#6+ B4 B5 . . . . . .", v=90)
s.six("oct", 6, "C#5 . C#6+ F5 . F4 A#4 A#5+ . C#5 F5 . F#5 A#5 C#6+ .", v=88); s.six("oct", 7, "F5 . C6+ . A#5 F5 C5+ . . . . . . . . .", v=94)
s.mel("sub", 0, "A1:3.7+ r:.3 | D2:3.7 r:.3 | C#2:1.4+ C#2:.5 C#2:1.6 G#1:.5 | F#1:1.4+ F#1:.5 F#1:1.1 r:1 | G#1:3.7+ r:.3 | F#1:3.7 r:.3 | G#1:1.4+ G#1:.5 D#2:.5 G#1:1.1 G#1:.5 | G#1:.9+ G#1:.6 r:2.5", v=100, metric=False)
s.dr("fut", 0, C1="o..............."); s.dr("fut", 2, K="o.....o...x.....", S="........o.......", H="x.x.x.x.x.x-x.x."); s.dr("fut", 3, K="o.....o.O.......", S="........o.......", H="x.x-x.x.........", O="........x.......")
s.dr("fut", 4, C1="o...............", K="x.-.....x.-....."); s.dr("fut", 5, K="x.-.....x.-.x.-."); s.dr("fut", 6, K="o...o...o...o.o.", S="........o.......", H="x.x-x.x-x.x-x.x-", O="..............x."); s.dr("fut", 7, K="o.o.O...........", H="x.x.x...........")
s.dr("pic", 7, S="........-oo..x..", T1="...........o....", T2="............o...", T4="..............oo", K=".........o...o..", v=1.0)
# ============ 2. 坂道 ============
B = AT["坂道"]; chords(B, ["Dbadd9", "Db/F", "Eadd9", "E/G#", "Gbmaj9", "Ebm9", "Ab13sus4", "Ab13sus4"])
for i, t in enumerate(("F5 Ab4 Ab4 Eb5 Ab4 Db4 Bb4+ Ab4 . Ab3 Db5 Ab4 F4 Eb5 Ab4 F4", "Ab5 F4 F4 F5 F4 . Eb5 F4 Bb4+ F4 . Ab4 Db5 F4 Eb5 F4", "G#5 B4 B4 F#5 B4 E4 C#5+ B4 . B3 E5 B4 G#4 F#5 B4 G#4", "B5 G#4 G#4 G#5 G#4 . F#5 G#4 C#5+ G#4 . B4 E5 G#4 F#5 G#4",
                       "Bb5 Db5 Db5 Ab5 Db5 Gb4 F5 Db5 . Db4 Ab5 Db5 Bb4 F5 Db5 Ab4", "Gb5 Bb4 Bb4 F5 Bb4 . Db5 Bb4 Eb5 Bb4 . Gb4 F5 Bb4 Gb5 Bb4", "F5 Ab4 Gb5 Ab4 . Ab5 Ab4 Bb5 Ab4 . Db5 Ab4 Eb5 F5 Gb5 Ab5", "Bb5+ Ab4 Ab4 Bb5 Ab4 Ab4 Ab5+ Ab4 F5+ . . . . . . .")): s.six("oct", B + i, t, v=100, hi=n2m("Bb4"))
g = s.gtr("ac", 3); SHP = dict(Db="x-4-3-1-4-1", DbF="1-4-3-1-4-1", E="0-2-2-1-0-2", EG="4-2-2-1-0-2", Gb="2-x-3-3-2-4", Ebm="x-6-4-6-6-6", Ab="4-x-4-6-6-4")
for i, (sh, p) in enumerate((("Db", "D...d.u.u.D.d.u."), ("DbF", "D..ud.u...u.d.uD"), ("E", "D...d.u.u.D.d.u."), ("EG", "D..ud.u...uDu.D."), ("Gb", "D...d.u.u.D.d.u."), ("Ebm", "D..ud.u...u.d.u."), ("Ab", "D.d.D.d.D.d.DuDu"), ("Ab", "D.d.D.u.D......."))): g.pat(B + i, SHP[sh], p, 98, .98, .016)
s.mel("jb", B, "Db2:.75+ Db2:.25- r:.5 Ab1:.5 Db2:1 Eb2:.5 E2:.5 | F2:.75+ F2:.25- r:.5 C2:.5 F2:1 Eb2:.5 F2:.5 | E2:.75+ E2:.25- r:.5 B1:.5 E2:1 F#2:.5 G2:.5 | G#2:.75+ G#2:.25- r:.5 E2:.5 B1:.5 A1:.5 G#1:.5 G1:.5", v=100, gate=.97)
s.mel("jb", B + 4, "Gb1:1+ r:.25 Gb2:.25 F2:.5 Db2:1 Eb2:.5 F2:.5 | Eb2:.75+ Eb2:.25- r:.5 Bb1:.5 Db2:.5 Eb2:.5 F2:.5 Gb2:.5 | Ab1:.75+ Ab1:.25- r:.5 Eb2:.5 Ab1:.5 Bb1:.5 B1:.5 C2:.5 | Ab1:.75+ Ab1:.25 Ab1:1.2 r:1.8", v=102, gate=.97)
s.dr("pic", B, C1="O...............", K="o.....x.o..x....", S="....o..-....o..-", HC="..x.x.x.x.x.x.x."); s.dr("pic", B + 1, K="o.....x...x.x...", S="....o....-..o...", HC="x.x.x.x.x.x.x...", O="..............x."); s.dr("pic", B + 2, K="o.....x.o..x....", S="....o..-....o.-.", HC="x.x-x.x.x.x-x.x."); s.dr("pic", B + 3, K="o.....x...x.....", S="....o...-..xo.oo", HC="x.x.x.x.x.x.....", T1=".............o..", T2="..............o.")
s.dr("pic", B + 4, C2="O...............", K="o.....x.o..x....", S="....o..-....o..-", RD="o.x.x.x.x.x.x.x.", RB="......x.....x..."); s.dr("pic", B + 5, K="o.....x...x.x...", S="....o....-..o..-", RD="x.x.x.x.x.x.x.x.", RB="....x.....x....."); s.dr("pic", B + 6, K="o...o...o...o...", S="..x.o.x...x.o.xo", RD="x.x.x.x.x.x.x...", O="..............x."); s.dr("pic", B + 7, K="o.o.o....o...o..", S="....o.....oo....", C1="o...............", T1="............o...", T2="..............o.", T4="...............o")
s.mel("silk", B + 4, "r:1 Bb4:.5_ Db5:.5_ Ab5:1.5_ F5:.5 | Gb5:1_ F5:.5_ Db5:1.5 r:.5 Bb4:.5 | Db5:1_ Eb5:.5_ F5:1_ Gb5:.5_ Ab5:1 | Bb5:1.6+ r:2.4", v=98)
s.mel("bell", B + 2, "B4:1 G#5:1 F#5:1 C#5:1", v=66, gate=2.2, metric=False)                       # 走っている間も、鐘のつづきが遠くで鳴っている
s.comp("saw", B + 4, "Gb3,Db4,F4,Ab4,Bb4", "O_____..o_______", v=78); s.comp("saw", B + 5, "Gb3,Bb3,Db4,Eb4,Bb4", "O_____..o_______", v=80); s.comp("saw", B + 6, "Gb3,Bb3,Db4,Eb4,Ab4", "O_____..o_____o_", v=86); s.comp("saw", B + 7, "Gb3,Bb3,Db4,F4,Bb4", "O_o.O...........", v=92)
# ============ 3. 桜並木 ============
B = AT["桜並木"]; chords(B, ["Gbmaj9", "Ab/Gb", "Fm9", "Ebm9", "F7sus4 F7", "Bbm9", "Gbmaj9", "Gbm6", "Db/F Emaj7", "Ebm9", "Ab13sus4", "Amaj9 B13sus4"])
s.mel("silk", B, "r:1 Ab4:.5_ Bb4:.5_ F5:2.5_ Eb5:1_ Db5:.5_ Eb5:1_ C5:1 Ab4:2.5 r:.5 C5:.5_ Db5:.5_", v=96); s.mel("silk", B + 3, "Eb5:1_ F5:.5_ Gb5:2.5+ F5:1_ Eb5:.5_ C5:1_ A4:1.5 Bb4:2.5 r:.5 Db5:.5_ Eb5:.5_", v=98)
s.mel("silk", B + 6, "F5:1_ Ab5:3+_ Gb5:.75_ Eb5:.75_ Db5:.5_ Eb5:2 F5:1_ Db5:1 B4:2", v=102); s.mel("silk", B + 9, "r:.5 Bb4:.5_ Db5:.5_ F5:.5_ Eb5:1.5_ Db5:.5 Bb4:1_ Db5:.5_ Eb5:1.5_ F5:1_ E5:1_ C#5:1 B4:1_ C#5:1", v=96, dyn=(0, -12))
for i, cp in enumerate((("Gb3,Db4,F4,Ab4,Db5", "O______.o_______"), ("Gb3,C4,Eb4,Ab4,C5", "O__o__.oo_______"), ("F3,Ab3,C4,Eb4,C5", "O___________...."), ("Eb3,Gb3,Bb3,Db4,Bb4", "O______.o_______"), None, ("F3,Ab3,Db4,F4,Ab4", "O__o__.oo___...."), ("Gb3,Bb3,Db4,F4,Ab4,Db5", "O______.o__o__o_"), ("Gb3,A3,Db4,Eb4,A4", "O__o__.oo_______"), None, ("Eb3,Gb3,Bb3,Db4,F4", "O______.o_______"), ("Gb3,Bb3,Db4,F4,Bb4", "O__o__.oo_______"), None)):
    cp and s.comp("fc", B + i, cp[0], cp[1], v=92)
s.comp("fc", B + 4, "F3,Bb3,C4,Eb4,Bb4", "O______.", v=92); s.comp("fc", B + 4, "F3,A3,C4,Eb4,A4", "........O_______", v=94); s.comp("fc", B + 8, "F3,Ab3,Db4,F4,Ab4", "O______.", v=94); s.comp("fc", B + 8, "E3,G#3,B3,D#4,G#4", "........O_______", v=94); s.comp("fc", B + 11, "A3,C#4,E4,G#4,B4", "O______.", v=90, ); s.comp("fc", B + 11, "A3,C#4,E4,F#4,B4", "........o____...", v=84)
s.mel("sub", B, "Gb1:1.9+ r:.6 Gb1:1.5 | Gb1:1 Gb1:1 r:.5 Gb1:1.5 | F1:3+ r:1 | Eb1:1.9+ r:.6 Eb1:1.5 | F1:2+ F1:1.8 r:.2 | Bb1:1.5+ Bb1:.5 r:.5 Ab1:1.5 | Gb1:1.9+ r:.6 Gb1:1.5 | Gb1:1.5 Gb1:.5 r:.5 Gb1:1.5 | F1:2+ E1:1.8 r:.2 | Eb1:1.9+ r:.6 Eb1:1.5 | Ab1:1.5+ Ab1:.5 r:.5 Ab1:1.5 | A1:2 B1:1.5 r:.5", v=100, metric=False)
KP = (("o.....x...o.....", "x.x.x.x.x.x-x.x."), ("o.......x.o.....", "x.x-x.x.x.x.xxx-"), ("o.....x.........", "x.x.x...x......."), ("o.....x...o...x.", "x.x.x.x-x.x.x.x."), ("o..x....x.o.....", "x.x-x.x.x.xxx.x."), ("o.....x.........", "x.x.x.x.........") , ("o.....x...o.....", "x-x.x.x-x.x.x.x."), ("o.......x.o..x..", "x.x-x.x.x.x-xxxx"), ("o.....x...x.....", "x.x.x.x.x.x....."), ("o.....x...o.....", "x.x.x.x-x.x.x.x-"), ("o.......x.o.....", "x.x-x.x.x.x.x..."), ("o.....x.........", "x.x.x...x......."))
for i, (k, h) in enumerate(KP): s.dr("fut", B + i, K=k, S="........o......." if i not in (4, 10) else "........o.....-x", H=h, **({"C1": "o..............."} if i in (0, 6) else {}), **({"O": "..............x."} if i in (1, 9) else {}))
s.dr("pic", B + 5, T1="..........oo....", T2="............o...", T4=".............o.."); s.dr("pic", B + 8, T2="...........o....", T4="............o.o."); s.dr("pic", B + 0, C2="x..............."); s.dr("pic", B + 6, RD="x...x...x...x..."); s.dr("pic", B + 7, RD="x...x...x...x..."); s.dr("pic", B + 9, RD="x...x...x..x..x."); s.dr("pic", B + 10, RD="x...x...x......."); s.dr("pic", B + 11, SS="........x.....x.", T1="............-...")
s.mel("choir", B + 6, "Bb3,F4,Ab4,Db5:4~ | A3,Eb4,Gb4,Db5:4~ | Ab3,F4,Ab4,Db5:2~ G#3,D#4,F#4,B4:2~ | Bb3,Db4,Bb4,F5:4~ | Bb3,Db4,Bb4,Eb5:4~", v=84)
s.mel("grain", B, "Db5,F5,Ab5:4~ | C5,Eb5,Ab5:4~ | C5,Eb5,Ab5:4~ | Bb4,Db5,Eb5:4~ | Bb4,Eb5:2~ A4,Eb5:2~ | Ab4,Db5,F5:4~ | Bb4,Db5,F5:4~ | A4,Db5,Eb5:4~ | Ab4,Db5:2~ G#4,B4,D#5:2~ | Bb4,Db5,F5:4~ | Bb4,Db5,F5:4~ | B4,C#5,E5:4~", v=80)
for b, t in ((2, ". . . . G5 . Eb5 . C5 . . Ab5 . G5 . ."), (5, ". . . . . . . . Ab5 . F5 . Db5 . C5 ."), (7, ". . . . . . A5 . . Eb5 . Db5 . Gb5 . Eb5"), (10, ". . . . . . Db6 . Bb5 . Gb5 . F5 . Db5 .")): s.six("glass", B + b, t, v=78, d=.4)
# ============ 4. 下駄箱 ============
B = AT["下駄箱"]; KEY_E = [4, 6, 8, 9, 11, 1, 3]
GE = ["Emaj9", "D#m7b5 G#7", "C#m9", "Bm9 E9", "Amaj9", "Am6", "G#m7 C#7", "F#m9 B7sus4", "Emaj9", "Gmaj7", "F#m9", "Fmaj7", "Emaj7/G#", "Amaj9", "A#m7b5 D#7", "G#7sus4 G#7"]; chords(B, GE)
S1 = Song1()
def s1(st, bar, src, chs, key, part="R", v=1.0, add=0, lo=None, hi=None, maxn=99):
    """旭さんの曲1の弾き方を、2倍の長さ（半分の速さの感じ）で写す: 元の1小節 → 2小節。和音は小節ごと（または半分ごと）"""
    seg = []
    for i, c in enumerate(chs):
        q = c.split(); L = 4 / len(q); seg += [(i * 4 + k * L, L, x) for k, x in enumerate(q)]
    for a, L, c in seg:
        for t, d, p, vv in S1.part(part, src, c.replace("maj7/G#", "maj7"), key, 0, lo=lo, hi=hi):
            if a <= t * 2 < a + L - 1e-6: s.add(st, bar * 4 + t * 2 + s.R(st, bar, t, p).normal(0, .004), min(d * 2 * .97, a + L - t * 2), p, vv * v + add)
for i, src in enumerate((2, 6, 5, 2, 23, 6, 5, 23)): s1("rhodes", B + i * 2, src, GE[i * 2:i * 2 + 2], KEY_E, "R", .84, 6, 55, 74); s1("rhodes", B + i * 2, src, GE[i * 2:i * 2 + 2], KEY_E, "L", .78, 4, 47, 62)
MA = ("r:1.5 G#4:.5 B4:.75+ C#5:.25 E5:.5. r:.5", "r:.5 D#5:.5. C#5:.5 A4:.5. r:.5 G#4:.25 F#4:.25 C5:1+", "r:.5 E5:.75+ D#5:.25 B4:.5. r:.5 G#4:.5 B4:.5. r:.5", "r:.5 A4:.5 B4:.5 D5:.5+ C#5:.75 B4:.25 G#4:.5. r:.5",
      "r:1.5 C#5:.5 E5:.75+ F#5:.25 G#5:.5. r:.5", "r:.5 F#5:.5. E5:.5 C5:.5. r:.5 B4:.25 A4:.25 F#4:1", "r:.5 B4:.75+ D#5:.25 F#5:.5. F5:.5+ D#5:.25 C#5:.25 G#4:.5. r:.5", "A4:.5 C#5:.5 E5:1+ r:.5 C#5:.25 B4:.25 F#4:1",
      "r:1.5 G#4:.5 B4:.75+ C#5:.25 E5:.5. B5:.5.", "r:.5 B5:.5+ A5:.25 G5:.25 D5:.5. r:.5 B4:.25 D5:.25 F#5:1+", "r:.5 E5:.75+ C#5:.25 A4:.5. r:.5 G#4:.5 A4:.5. r:.5", "r:.5 A4:.5 C5:.5 E5:.5+ D5:.75 C5:.25 A4:.5. r:.5",
      "B4:.5 E5:.5 G#5:1+ F#5:.5. E5:.25 F#5:.25 B4:.5. r:.5", "C#5:.5 E5:.5 B5:1+ G#5:.5. F#5:.25 G#5:.25 E5:.5. r:.5", "r:.5 E5:.5 C#5:.5 G#4:.5 G4:.75+ A#4:.25 C#5:.5 E5:.5", "D#5:1.5 C#5:.5 C5:1.5- r:.5")
for i, t in enumerate(MA):
    s.mel("pianet", B + i, t, v=98)
    if i >= 8: s.mel("glass", B + i, t, v=74, tr=12 if i not in (13,) else 0)
s.mel("neck", B, "E2:1.25+ r:.25 E2:.25- r:.25 B1:1 C#2:.5 D2:.5 | D#2:1 A1:1 G#1:1.25+ r:.25 D#2:.25 C2:.25 | C#2:1.25+ r:.25 C#2:.25- r:.25 G#1:1 E2:.5 C2:.5 | B1:1+ F#1:1 E1:1.25+ r:.25 G#1:.25 B1:.25", v=98, gate=.97)
s.mel("neck", B + 4, "A1:1.25+ r:.25 A1:.25- r:.25 E2:1 C#2:.5 B1:.5 | A1:1.25+ r:.25 A1:.25- r:.25 E2:1 F#2:.5 A1:.5 | G#1:1+ D#2:1 C#2:1.25+ r:.25 F2:.25 G2:.25 | F#2:1+ C#2:1 B1:1.5+ D#2:.5", v=98, gate=.97)
s.mel("neck", B + 8, "E2:1.25+ r:.25 B1:.25- r:.25 E2:1 F#2:.5 F#1:.5 | G1:1.25+ r:.25 G1:.25- r:.25 D2:1 B1:.5 G1:.5 | F#1:1.25+ r:.25 F#1:.25- r:.25 C#2:1 A1:.5 F#1:.5 | F1:1.25+ r:.25 F1:.25- r:.25 C2:1 A1:.5 G1:.5", v=100, gate=.97)
s.mel("neck", B + 12, "G#1:1.25+ r:.25 B1:.25- r:.25 E2:1 D#2:.5 B1:.5 | A1:1.25+ r:.25 A1:.25- r:.25 E2:1 C#2:.5 B1:.5 | A#1:1+ E2:1 D#2:1.25+ r:.25 C#2:.25 A#1:.25 | G#1:2+ G#1:1.4 r:.6", v=100, gate=.97)
KF = ("o......x..x.....", "o.....x...x..x..", "o......x..x...-.", "o..x..x...x.....")
HF = ("x-x.x-x.x-x.x.x-", "x.x-x.x-x.x-x-x.", "x-x.x.x-x-x.xxx-", "x.x-x-x.x.x.x...")
for i in range(16):
    j = i % 4; first = i < 8; end = i in (7, 15)
    s.dr("funk", B + i, K=KF[(i * 3 + i // 4) % 4] if not end else "o.....x.........", H=HF[(i + i // 4) % 4] if not end else "x-x.x-x.x.......", lag=.012, **({"SS": "........o......-"} if first else {"S": ("....-..-o..-.-..", "....-...o..-..-.", "..-.-..-o....-.-", "....-..-o.-..-..")[j] if i != 15 else "....-..-o......."}), **({"O": "..............x."} if j == 3 and not end else {}))
s.dr("funk", B + 7, S="..........-x.xo.", T1="..............o.", T2="...............o"); s.dr("funk", B + 11, T1="............x...", T2=".............x.x"); s.dr("funk", B + 8, C1="x..............."); 
for b, t in ((2, "r:2 E4,B4:.5 G#4:.5 D#5:1"), (3, "r:.5 F#4,D5:1.5 G#4,B4:1.5 r:.5"), (6, "r:.5 F#4,B4:1.5 F4,B4:1.5 r:.5"), (7, "r:2 E4,A4:.5 F#4:.5 C#5:1"), (10, "E4:.5 C#5:.5 A4:.5 E5:1 C#5:.5 A4:1"), (11, "E4:.5 A4:.5 C5:.5 E5:1 C5:.5 A4:1"), (12, "E4:.5 B4:.5 G#4:.5 D#5:1 B4:.5 G#4:1"), (13, "E4:.5 B4:.5 A4:.5 C#5:1 B4:.5 G#4:1"), (14, "E4,G#4:1.5 r:.5 C#4,G4:1.5 r:.5")): s.mel("spark", B + b, t, v=84, gate=1.2, tr=0)
def tidy(st, a, b):
    """同じパートの中で、半音（と、その1オクターブ上）でぶつかって長く重なる音は、弱い方を抜く"""
    N = [e for e in s.ev[st] if a * 4 - .05 <= e[0] < b * 4 - .05]; bad = set(); M = [e for q in ("silk", "voice", "pianet", "felt") for e in s.ev[q] if a * 4 - .05 <= e[0] < b * 4 and e[1] > .4]
    for i, x in enumerate(N):
        for j in range(i + 1, len(N)):
            y = N[j]
            if i in bad or j in bad or abs(x[2] - y[2]) not in (1, 13): continue
            if min(x[0] + x[1], y[0] + y[1]) - max(x[0], y[0]) > .2: bad.add(i if x[3] < y[3] else j)
        if any(abs(x[2] - y[2]) in (1, 13) and min(x[0] + x[1], y[0] + y[1]) - max(x[0], y[0]) > .4 for y in M): bad.add(i)
    k = {id(N[i]) for i in bad}; s.ev[st] = [e for e in s.ev[st] if id(e) not in k]; return len(bad)
tidy("rhodes", B, B + 16)
# ============ 5. 廊下 ・ 6. ドア ============
B = AT["廊下"]; chords(B, ["C#m", "C#m A/C#", "A/C#", "A/C#", "F#m9", "F#m9"])
s.mel("gsoft", B, "r:1 G#4:1 E5:2.5+ D#5:1 A4:2.5 | r:1 A4:1 F#5:2.5+ E5:1 B4:2.5 | r:1 C#5:1 A5:2+ G#5:.5 F#5:.5 E5:3-", v=74, gate=1.05, dyn=(0, -4)); s.mel("gsoft", B, "C#3,G#3:5.5 C#3,A3:10.5 C#3,F#3:8", v=52, gate=1.0, roll=.05, metric=False)
s.mel("deep", B, "C#3,G#3,C#4,E4:5.5~ C#3,A3,E4:10.5~ C#3,F#3,A3,E4:8~", v=80, metric=False); s.mel("air", B, "G#4,C#5:5.5~ A4,E5:10.5~ A4,C#5:7~ r:1", v=74, metric=False)
for b in range(10):                                                                            # 足音（かかと・つま先）
    for q in (0, 2):
        if b == 9 and q == 2: continue
        v = 62 if b < 6 else 54; s.hit("chill", (B + b) * 4 + q, "K", v); s.hit("chill", (B + b) * 4 + q + .13, "SS", v * .62)
for b in range(10, 13):                                                                        # 心臓
    for q in (0, 2):
        if b == 12 + 1: continue
        s.hit("chill", (B + b) * 4 + q, "K", 84 + 6 * (b - 10)); s.hit("chill", (B + b) * 4 + q + .5, "K", 66 + 6 * (b - 10))
s.hit("chill", (B + 13) * 4, "K", 104); s.hit("chill", (B + 13) * 4 + .5, "K", 84)
# ============ 7. 教室 ・ 12. 本鈴（同じ旋律。2回めは、友だちの旋律がすわる） ============
H1 = ("Ab4:.5 F5:1.5+ Eb5:.5 Bb4:.5 r:1", "r:.5 Db5:.25 Db5:.25 Eb5:.5 Db5:.5 A4:1.5+_ Ab4:.5_", "F5:1.5+ Eb5:.5 Bb4:1 r:.25 Bb4:.25 C5:.5", "Eb5:.5 Bb4:.25 Bb4:.25 B4:.5 Bb4:.5 Gb4:1.5 r:.5", "Ab4:.5 F5:1.5+ Eb5:.5 Bb4:.5 r:.5 Db5:.5", "Db5:.5 Ab4:.25 Ab4:.25 A4:.5 Ab4:.5 Db5:.5_ Gb5:1+ r:.5", "r:4", "r:3.5 Ab4:.5_")
H2 = ("F5:1+ Eb5:.5 Bb4:.5 F5:.75+ Gb5:.25_ Eb5:.5 Bb4:.5", "r:.5 Db5:.25 Db5:.25 Eb5:.5 Db5:.5 A4:1+ r:.25 Ab4:.25 Ab4:.5_", "F5:1+ Eb5:.5 C5:.5_ Ab5:1+_ F5:.5 Eb5:.5", "Eb5:.75 Db5:.25 Bb4:.5 B4:.5 Bb4:.5 Gb4:1_ Ab4:.5_", "F5:.75+ Gb5:.25_ F5:.5 Eb5:.5_ Bb5:1.5!_ Ab5:.5_", "Gb5:.5 Ab4:.25 Ab4:.25 A4:.5 Db5:.5_ Ab5:1+_ Gb5:1", "r:4", "r:4")
CD = ["Gbmaj9", "Gbm6", "Fm11", "Emaj7#11", "Ebm9", "Dmaj7#11", "Dbmaj9", "Abm9 Db13"]
VO = {"Gbmaj9": "Gb3,Db4,F4,Ab4,Bb4,Db5", "Gbm6": "Gb3,Db4,Eb4,A4,Db5", "Fm11": "F3,C4,Eb4,Ab4,Bb4,C5", "Emaj7#11": "E3,B3,Eb4,Gb4,Ab4,Eb5", "Ebm9": "Eb3,Gb3,Db4,F4,Bb4,Db5", "Dmaj7#11": "D3,A3,Db4,Gb4,Db5", "Dbmaj9": "Db3,Ab3,C4,F4,Ab4,Eb5", "Abm9": "Ab3,Eb4,Gb4,B4,Bb4,Eb5", "Db13": "Db3,B3,F4,Bb4,Eb5", "Db6/9": "Db3,Ab3,Eb4,F4,Bb4,Eb5"}
VO["Abm9"] = "Ab3,Eb4,Gb4,B4,Eb5"
VO["E69"] = "Db3,Ab3,Eb4,F4,Bb4,Eb5"      # 友だちの旋律が主音で終わる所は、長7度のかわりに 6・9 の音
RT = {"E69": 25, "Gbmaj9": 30, "Gbm6": 30, "Fm11": 29, "Emaj7#11": 28, "Ebm9": 27, "Dmaj7#11": 26, "Dbmaj9": 25, "Abm9": 32, "Db13": 25, "Db6/9": 25}
PA = {0: "O_____o__.O_o__.", 1: "O__.o_o_O_____..", 2: "O_____o__.O_o__.", 3: "O__.o_..O___....", 4: "O_____o__.O_o__.", 5: "O__.o_o_O____...", 6: "O__o__o.O__o__o.", 7: "O__o__..O__.o_o_"}
PB = {8: "O__o__o__.O_o__.", 9: "O__.o_o_O___o_..", 10: "O_____o__.O_o_o.", 11: "O__.o_..O__o__..", 12: "O_____o__oO_o__.", 13: "O__.o_o_O_o_O_.."}
def names(n, tr): return ",".join(str(q) for q in (n2m(x) + tr for x in VO[n].split(",")))
def comp2(st, bar, ch, pat, v, tr, drop_low=0): P = [n2m(x) + tr for x in VO[ch].split(",")][drop_low:]; s.comp(st, bar, P, pat, v=v)
def drop(B, tr, fin):
    ch16 = CD + CD[:6] + (["Db6/9", "Db6/9"] if not fin else ["E69", "Abm9 Db13"])
    if fin: ch16[6] = "E69"
    chords(B, [("+" if tr else "") + c for c in ch16])
    for i in range(16):
        p = {**PA, **PB}.get(i); cs = ch16[i].split()
        if i in (14, 15) and not fin: continue
        if i in (14, 15): p = PA[i - 8]
        for k, c in enumerate(cs):
            q = p if len(cs) == 1 else (p[:8] + "." * 8 if k == 0 else "." * 8 + p[8:])
            comp2("saw", B + i, c, q, 96 if i < 8 else 100, tr); long_ = "".join(q); comp2("fc", B + i, c, long_, 90, tr)
            if fin or i >= 8: comp2("stab", B + i, c, "".join(x if x in "Oo" else "." for x in q), 88, tr, 1)
            r = RT[c] + tr; j = 0
            while j < 16:                                                                     # 低い音は、和音と同じ型で。のばす所は長く
                if q[j] in "Oo":
                    e = j + 1
                    while e < 16 and q[e] == "_": e += 1
                    up = 12 if (r < 26 and i in (6, 14) and j >= 8) else 0; s.add("sub", (B + i) * 4 + j / 4, (e - j) / 4 * .96, r + up, 112 if q[j] == "O" else 98); j = e
                else: j += 1
    for i, t in enumerate(H1): s.mel("silk", B + i, t, v=102, tr=tr); s.mel("sawl", B + i, t, v=88, tr=tr)
    for i, t in enumerate(H2): s.mel("silk", B + 8 + i, t, v=106, tr=tr); s.mel("sawl", B + 8 + i, t, v=94, tr=tr)
    for i in (0, 2, 4): s.mel("bell", B + i, ("Ab4:.5 F5:1.5 Eb5:.5 Bb4:1.5", None, "F5:1.5 Eb5:.5 Bb4:2", None, "Ab4:.5 F5:1.5 Eb5:.5 Bb4:1.5")[i], v=84, tr=tr, gate=.8, metric=False)
    for i in (8, 10, 12): s.mel("bell", B + i, {8: "F5:1 Eb5:.5 Bb4:.5 F5:1 Eb5:.5 Bb4:.5", 10: "F5:1 Eb5:.5 C5:.5 Ab5:2", 12: "F5:1.5 Eb5:.5 Bb5:2"}[i], v=80, tr=tr, gate=.8, metric=False)
drop(AT["教室"], 0, False); drop(AT["本鈴"], 3, True); B = AT["教室"]
s.comp("saw", B + 14, VO["Db6/9"], "O..O..O_........", v=112); s.comp("fc", B + 14, VO["Db6/9"], "O..O..O_........", v=104); s.comp("stab", B + 14, VO["Db6/9"], "O..O..O.........", v=104)
for t, d in ((0, .6), (.75, .6), (1.5, .9)): s.add("sub", (B + 14) * 4 + t, d, 25 if t < 1 else 37, 116)
s.mel("chop", B, "r:3 Eb5:.25 F5:.25 Ab5:.5+", v=96); s.mel("chop", B + 1, "r:3 Eb5:.25 r:.25 Db5:.5", v=88); s.mel("chop", B + 3, "r:2.5 B4:.25 Eb5:.25 Gb5:.5+ r:.5", v=92); s.mel("chop", B + 4, "r:3 F5:.25 Ab5:.25 r:.5", v=92); s.mel("chop", B + 9, "r:2.75 Eb5:.25 F5:.25 Eb5:.25 Db5:.5", v=92); s.mel("chop", B + 11, "r:2.5 Eb5:.25 Gb5:.25 B5:.5+ r:.5", v=94)
s.mel("growl", B + 6, "Db2:.75+ Db2:.75 Db3:.4 r:.1 Db2:.5 Ab1:.75 B1:.5 r:.25 | Ab1:.75+ Ab1:.75 Ab2:.4 r:.1 Db2:.75+ F2:.25 Ab2:.5 r:.5", v=108, metric=False)
for i, (k, sn, h, x) in enumerate((("o.....x...x.....", "........o.......", "x.x.x.x.x.x.x.x-", dict(C1="O...............")), ("o..x..x......x..", "........o......-", "x.xxx.x.x.x.x-..", dict(O="..............x.")), ("o.....x...x.x...", "........o..-....", "x.x-x.x.x.x.x.x.", {}), ("o.....x.o.......", "........o.....xo", "x.x.x...x.......", {}),
    ("o.....x...x....x", "........o.......", "x.x.x.x-x.x.xxx.", dict(C2="x...............")), ("o..x..x.........", "........o....-.o", "x.x.x.x.x.x-....", dict(O="............x...")), ("o..o..o...o..o..", "....-...o..-.-..", "x.x.x.x.x.x.x.x.", {}), ("o..o..o...o.....", "....-...o..x.xoo", "x.x.x.x.x.......", {}),
    ("o.....x...x.....", "........o......-", "x.x.x.x.x.x.x.x.", dict(C1="O...............")), ("o..x..x....x.x..", "........o.......", "x.xxx.x-x.x.x...", dict(O="..............x.")), ("o.....x...x..x..", "........o..-..-.", "x.x-x.x.x.xxx.x.", {}), ("o..x....o..x....", "........o......x", "x.x.x...x..x....", {}),
    ("o.....x...x...x.", "........o.......", "xxx.x.x.xxx.x.x.", dict(C2="o...............")), ("o..x..x.o.......", "........o.x.xoxo", "x.x.x.x.........", {}))): s.dr("fut", B + i, K=k, S=sn, H=h, **x)
for b, n, t in ((1, 6, 3.0), (6, 6, 3.0), (10, 6, 1.0)): s.rollh("fut", (B + b) * 4 + t, n, 1.0, "H", 60, 96)      # 3連の刻み
s.dr("fut", B + 14, K="o..o..o.........", S="o..o..o.........", C1="O..............."); s.dr("pic", B + 7, T1="............o...", T2=".............o..", T4="..............oo"); s.dr("pic", B + 13, T1="...........o....", T2=".............o..", T4="...............o"); s.dr("pic", B + 14, C2="O.....O.........", T4="o..o..o.........")
for i in range(8, 14): s.dr("pic", B + i, RD="x...x...x...x..." if i % 2 == 0 else "x...x...x..x..x.")
s.mel("choir", B + 8, "Bb3,F4,Ab4,Db5:4~ | A3,Eb4,Gb4,Db5:4~ | Ab3,Eb4,Ab4,C5:4~ | Ab3,Eb4,Gb4:4~ | Gb3,Bb3,F4,Db5:4~ | A3,E4,Gb4:4~", v=92)
for b, t in ((8, ". . Ab5 . F5 . Db5 . . Bb4 . Db5 . F5 . Ab5"), (9, "Gb5 . Eb5 . . A4 . Db5 . . Eb5 . Gb5 . A5 ."), (10, ". . Ab5 . Eb5 . C5 . . Ab4 . C5 . Eb5 . G5"), (11, "B5 . Ab5 . . Eb5 . B4 . . Eb5 . . . . ."), (12, ". . Bb5 . F5 . Db5 . . Bb4 . Db5 . F5 . Bb5"), (13, "A5 . Gb5 . . Db5 . A4 . . Db5 . E5 . . .")): s.six("glass", B + b, t, v=80, d=.3)
# ============ 8. 窓ぎわの席 ============
B = AT["窓ぎわ"]; chords(B, ["Dmaj9", "Dmaj9", "C#m7", "F#m9", "Bm9", "E9sus4", "Dmaj9", "Dm6", "A/C#", "F#7sus4 F#7", "Bm9", "E9sus4"])
s.mel("felt", B, "r:1.5 E4:.5 C#5:2.5+ B4:1 F#4:2.5 | r:1.5 E4:.5 C#5:1.5 D5:.5 B4:1 G#4:1 r:2 | r:.5 F#4:.5 D5:1.5+ C#5:.5 B4:1 E5:1.5 r:2.5", v=84, gate=1.08); s.mel("felt", B + 6, "r:1 E4:.5 C#5:1 E5:.5 F#5:1+ F5:1.5 D5:.5 B4:1 r:1 | C#5:1.5 B4:.5 A4:1 r:1 B4:1 C#5:1 A#4:1.5 r:.5 | r:.5 F#4:.5 D5:1 F#5:1+ E5:1 r:4", v=88, gate=1.08, dyn=(0, -6))
def roll(st, bar, notes, v, step=.5, L=4.0, t0=0.0):
    for i, n in enumerate(notes.split()):
        for p in n.split(","): s.add(st, bar * 4 + t0 + i * step + s.R(st, bar, i, p).normal(0, .006), max(.4, L - i * step) * 1.02, n2m(p), v - (0 if i == 0 else 8) + s.R(p, bar, i).normal(0, 2.5))
for i, t in enumerate(("D3 A3 C#4 F#4", "D3 A3 E4", "C#3 G#3 B3 E4", "F#2 C#3 A3 C#4", "B2 F#3 A3 D4", "E3 B3 D4 F#4", "D3 A3 C#4 E4", "D3 A3 B3 F4", "C#3 A3 E4", None, "B2 F#3 A3 D4", "E3 A3 D4 F#4")): t and roll("felt", B + i, t, 62)
roll("felt", B + 9, "F#2 C#3 B3", 62, L=2.0); roll("felt", B + 9, "F#2 E3 A#3", 60, L=2.0, t0=2.0)
s.mel("air", B, "C#4,F#4,A4:8~ | B3,E4,G#4:4~ A3,E4,G#4:4~ | A3,D4,F#4:4~ A3,B3,F#4:4~ | A3,C#4,F#4:4~ A3,B3,F4:4~ | A3,C#4,E4:4~ C#4,E4,F#4:4~ | A3,D4,F#4:4~ A3,D4,F#4:4~", v=70, metric=False)
def ck(b, *L):
    for t, k, v, *l in L: s.ev["chalk"].append((float(b * 4 + t + s.R("ck", b, t).normal(0, .006)), k, float(v), *[x * s.b for x in l]))
ck(B + 1, (2, "Tap", 96), (2.75, "Tick", 74), (3, "Str", 92, .22)); ck(B + 3, (2, "Tap", 98), (2.5, "Tick", 76), (2.75, "Tick", 66), (3.25, "Long", 96, .62)); ck(B + 5, (1.5, "Tap", 100), (2, "Str", 88, .25), (2.5, "Tap", 94), (2.75, "Tick", 72), (3, "Str", 92, .3), (3.5, "Tick", 78))
for i in range(6, 12):
    u = 78 + i * 1.5
    ck(B + i, (0, "Str", u, .24), (.75, "Tick", u - 22), (1.5, "Tick", u - 12), (2, "Tap", u + 14), (2.75, "Tick", u - 24), (3, "Str", u - 4, .2), *(((3.5, "Tick", u - 14),) if i % 2 else ((3.25, "Tick", u - 26), (3.75, "Tick", u - 20))))
# ============ 9. 「ここ、あいてる？」 ============
B = AT["あいてる"]; KEY_A = [9, 11, 1, 2, 4, 6, 8]; GA = ["Dmaj9", "C#m7 F#m9", "Bm9", "E7sus4 Aadd9", "Dmaj9", "Dmaj9", "C#m7", "F#m9", "Bm9", "C#m7", "Dmaj9", "D#m7b5 Dm6", "Aadd9/C#", "F#m9", "Bm9", "G9"]; chords(B, GA)
s.mel("voice", B, "E4:.5_ A4:1 r:.5 F#4:.5_ B4:.5 B4:.5 C#5:.25_ E5:.75 r:3.5", v=98); s.mel("felt", B + 1, "r:2 C#5:.5 A4:1.5", v=86)      # 友だち「ここ、あいてる？」 わたし「うん」
ME = {2: "E4:.5_ C#5:1.5+_ B4:.5_ F#4:1.5", 4: "r:.5 E4:.5_ C#5:1+_ D5:.25_ C#5:.25_ B4:.5_ F#4:1", 7: "C#5:1_ A4:1_ G#4:1_ A4:1", 8: "E4:.5_ C#5:1.5+_ B4:.5_ F#4:1.5", 9: "r:.5 G#4:.5_ B4:.5_ C#5:.5_ E5:1.5_ C#5:.5", 10: "E4:.5_ C#5:1.5+_ B4:.5_ F#4:1.5", 11: "r:.5 A4:.5_ C#5:.5_ F#5:.5_ F5:1+_ D5:.5_ B4:.5", 12: "E5:1+_ C#5:.5_ A4:.5_ B4:.5_ C#5:1.5", 13: "r:.5 E5:.5_ F#5:.5_ G#5:.5_ A5:1.5+_ G#5:.5", 14: "F#5:1_ D5:1_ E5:.5_ F#5:.5_ D5:1", 15: "E5:1.9+ r:2.1"}
YOU = {3: "C#5:1_ A4:1_ G#4:1_ A4:1", 5: "r:.5 C#5:.5_ E5:1+_ A4:.5_ G#4:.5_ A4:1", 6: "E4:.5_ C#5:1.5+_ B4:.5_ F#4:1.5", 8: "C#5:1_ A4:1_ G#4:.5_ A4:1.5", 9: "r:1 E4:1_ G#4:1_ B4:1", 10: "C#5:1_ A4:1_ G#4:.5_ A4:1.5", 11: "A4:2_ B4:1_ A4:1", 12: "C#5:1_ A4:.5_ E4:.5_ G#4:.5_ A4:1.5", 13: "r:.5 C#5:.5_ D5:.5_ E5:.5_ F#5:1.5_ E5:.5", 14: "D5:1_ B4:1_ C#5:.5_ D5:.5_ B4:1", 15: "B4:1.9 r:2.1"}
for i, t in ME.items(): s.mel("silk", B + i, t, v=88 + i, tr=0); (i < 8) and s.mel("felt", B + i, t.replace("_", ""), v=84, gate=1.1)
for i, t in YOU.items(): s.mel("voice", B + i, t, v=92 + i // 2)
for i, src in enumerate((5, 2, 21, 6, 2, 5, 23, 6)): s1("rhodes", B + i * 2, src, [c.replace("add9/C#", "add9") for c in GA[i * 2:i * 2 + 2]], KEY_A, "R", .80, 4, 52, 71); s1("rhodes", B + i * 2, src, [c.replace("add9/C#", "add9") for c in GA[i * 2:i * 2 + 2]], KEY_A, "L", .76, 4, 45, 60)
tidy("rhodes", B, B + 16)
s.mel("neck", B, "D2:1.5+ r:.5 A1:1 D2:.5 D2:.5- | C#2:1.75+ r:.25 F#1:1.5 A1:.5 | B1:1.5+ r:.5 F#1:1 B1:.5 D2:.5 | E2:1.75+ r:.25 A1:1.5 C#2:.5 | D2:1.5+ r:.5 A1:1 D2:1 | D2:1.5 r:.5 A1:1 D2:.5 C2:.5 | C#2:1.5+ r:.5 G#1:1 C#2:.5 G1:.5 | F#1:1.5+ r:.5 C#2:1 A1:.5 F#1:.5", v=94, gate=.97)
s.mel("neck", B + 8, "B1:1.25+ r:.25 B1:.5- F#1:1 B1:.5 C2:.5 | C#2:1.25+ r:.25 C#2:.5- G#1:1 B1:.5 C#2:.5 | D2:1.25+ r:.25 D2:.5- A1:1 C#2:.5 D2:.5 | D#2:1.5+ A1:.5 D2:1.5+ A1:.5 | C#2:1.25+ r:.25 C#2:.5- A1:1 E2:.5 G2:.5 | F#2:1.25+ r:.25 F#1:.5- C#2:1 A1:.5 G#1:.5 | B1:1.25+ r:.25 B1:.5- F#1:1 A1:.5 F#1:.5 | G1:1.9+ r:2.1", v=98, gate=.97)
KC = ("o.........x.....", "o.....x...x.....", "o.........x..x..", "o.....-...x.....", "o......x..x.....", "o.....x...x..x..", "o......x..x...-.", "o.....x.........")
for i in range(16):
    if i < 2: s.dr("chill", B + i, K="x...............", SS="........-......."); continue
    s.dr("chill", B + i, K=KC[i % 8] if i != 15 else "o.....x.........", S=("........o.......", "....-..-o....-..", "........o..-..-.")[i % 3] if i >= 4 else "................", SS="........x......." if i < 4 else "................", H=("x.x-x.x-x.x-x.x-", "x-x.x.x-x.x.x-x.")[i % 2] if i >= 4 and i != 15 else "x...x...x...x..." if i < 4 else "x.x.x...........", lag=.015, **({"O": "..............x."} if i % 4 == 3 and i < 15 else {}))
for i in range(0, 14): u = 74 if i < 8 else 62; ck(B + i, (0, "Str", u, .22), (.75, "Tick", u - 20), (1.5, "Tick", u - 10), (2.75, "Tick", u - 22), (3, "Str", u - 6, .18), (3.5, "Tick", u - 14))
s.mel("air", B + 4, "F#4,A4,C#5:8~ | B3,E4,G#4:4~ A3,E4,C#5:4~ | A3,D4,F#4:4~ B3,E4,G#4:4~ | A3,F#4,C#5:4~ A3,C#4,F#4:2~ A3,D4,F4:2~ | C#4,E4,B4:4~ A3,E4,C#5:4~ | D4,F#4,A4:4~ D4,F4,A4:4~", v=74, metric=False)
for i, cp in enumerate((("B3,D4,F#4,A4", "O______.o_______"), ("B3,C#4,E4,G#4,B4", "O______.o_______"), ("A3,C#4,F#4,A4", "O__o__.oo_______"), None, ("A3,C#4,E4,B4", "O__o__.oo_______"), ("A3,C#4,E4,A4", "O__o__.oo__o__o_"), ("A3,B3,D4,F#4,A4", "O__o__o.o__o__o_"), ("G3,B3,F4,A4,D5", "O__o__o_........"))):
    cp and s.comp("fc", B + 8 + i, cp[0], cp[1], v=70 + i * 4)
s.comp("fc", B + 11, "A3,C#4,F#4,A4", "O______.", v=80); s.comp("fc", B + 11, "A3,B3,F4,A4", "........O_______", v=82)
for b, t in ((4, "r:.5 F#4:.5 A4:.5 C#5:1 A4:.5 E5:1"), (5, "r:.5 F#4:.5 A4:.5 E5:1 C#5:.5 A4:1"), (6, "r:.5 E4:.5 G#4:.5 B4:1 G#4:.5 E5:1"), (7, "r:.5 E4:.5 A4:.5 C#5:1 G#4:.5 A4:1"), (8, "r:.5 F#4:.5 A4:.5 D5:1 C#5:.5 A4:1"), (9, "r:.5 E4:.5 G#4:.5 B4:1 E5:.5 B4:1"), (10, "r:.5 F#4:.5 A4:.5 C#5:1 E5:.5 C#5:1"), (12, "r:.5 E4:.5 A4:.5 C#5:1 E5:.5 B4:1"), (13, "r:.5 E4:.5 A4:.5 C#5:1 F#4:.5 E5:1"), (14, "r:.5 F#4:.5 A4:.5 D5:1 F#5:.5 D5:1")): s.mel("spark", B + b, t, v=82, gate=1.25)
s.dr("pic", B + 15, S="..........-oxo.o", T1="...........-o...", T2=".............o..", K="..........o...o.")
# ============ 10. おしゃべり ============
B = AT["おしゃべり"]; GC = ["Fmaj9", "Em7 A7b9", "Dm9", "G13sus4 G13", "Em7", "Ebmaj7", "Dm9", "Dbmaj7 Cadd9", "Fmaj9", "Em7 Am7", "Dm9", "G13", "C/E", "Ebmaj7", "Dm9 G7", "Abmaj7 Bb6"]; chords(B, GC)
s.mel("chop", B, "r:.5 G4:.25 G4:.25 A4:.5. C5:.25 C5:.25 A4:.25 C5:.25 D5:.5. r:.5 E5:.5+", v=104); s.mel("glass", B + 1, "r:.25 E5:.25 D5:.25 B4:.25 D5:.5. B4:.25 G4:.25 C#5:.25 C#5:.25 E5:.25 G5:.25 Bb5:.5+ r:.5", v=104)
s.mel("chop", B + 2, "A4:.25 C5:.25 E5:.5. D5:.25 C5:.25 A4:.5. r:.5 F4:.25 A4:.25 C5:.5. E5:.5", v=104); s.mel("glass", B + 3, "r:.5 F5:.25 E5:.25 D5:.5. C5:.25 A4:.25 B4:.25 D5:.25 E5:.5+ r:1", v=104)
s.mel("chop", B + 4, "G4:.25 B4:.25 D5:.5. B4:.25 D5:.25 E5:.5+ r:2", v=104); s.mel("glass", B + 4, "r:2 B4:.25 D5:.25 G5:.5. E5:.25 D5:.25 B4:.5.", v=104); s.mel("chop", B + 5, "G4:.25 Bb4:.25 D5:.5. r:1 F5:.25 D5:.25 Bb4:.5. r:1", v=104); s.mel("glass", B + 5, "r:1 Bb4:.25 D5:.25 F5:.5. r:1 G5:.25 F5:.25 D5:.5.", v=104)
s.mel("chop", B + 6, "F4:.25 A4:.25 r:.5 C5:.25 E5:.25 r:.5 D5:.25 C5:.25 r:.5 A4:.25 C5:.25 r:.5", v=104); s.mel("glass", B + 6, "r:.5 A4:.25 C5:.25 r:.5 E5:.25 F5:.25 r:.5 A5:.25 F5:.25 r:.5 E5:.25 D5:.25", v=104)
s.mel("chop", B + 7, "Ab4:1/3+ Ab4:1/3 Ab4:1/3 F4:1/3+ F4:1/3 F4:1/3 G4:1/3+ G4:1/3 G4:1/3 E4:1/3+ E4:1/3 E4:1/3", v=100, gate=.6, metric=False); s.mel("glass", B + 7, "C5:1/3+ C5:1/3 C5:1/3 Ab4:1/3+ Ab4:1/3 Ab4:1/3 B4:1/3+ B4:1/3 B4:1/3 G4:1/3+ G4:1/3 G4:1/3", v=100, tr=12, gate=.6, metric=False)      # いっしょに笑う
HM = ("G4:.5 E5:1+ D5:.5 A4:.5 r:.5 A4:.25 C5:.25 D5:.5", "r:4", "G4:.5 E5:1+ D5:.5 A4:.5 r:.5 A4:.25 C5:.25 E5:.5", "r:4", "G4:.5 E5:1+ D5:.5 A4:1 G5:1+", "F5:.5 D5:.5 Bb4:.5 G5:1+ F5:.5 D5:.5 Bb4:.5", "E5:.75 F5:.25 E5:.5 C5:.5 D5:.5 B4:.5 G5:1+", "Eb5:.5 Eb5:.25 C5:.75_ Eb5:.5 F5:.5 D5:.5 G5:.75+ r:.25")
HY = ("r:4", "r:.5 E5:1+_ C5:.5 B4:.5 C5:1.5", "r:4", "r:.5 E5:1+_ D5:.5_ B4:.5 D5:.5_ E5:1", "r:.5 E5:1_ C5:.5 E5:1 C5:1", "D5:.5 Bb4:.5 G4:.5 Bb4:1+ D5:.5 Bb4:.5 G4:.5", "C5:.75 D5:.25 C5:.5 A4:.5 B4:.5 G4:.5 B4:1+", "C5:.5 C5:.25 Ab4:.75_ C5:.5 D5:.5 Bb4:.5 D5:.75+ r:.25")
for i in range(8): s.mel("silk", B + 8 + i, HM[i], v=102); s.mel("sawl", B + 8 + i, HM[i], v=84); s.mel("voice", B + 8 + i, HY[i], v=102)
for i in (0, 2, 4): s.mel("bell", B + 8 + i, "G4:.5 E5:1 D5:.5 A4:2", v=74, gate=.7, metric=False)
HV = {"Fmaj9": "A3,C4,E4,G4", "Em7": "G3,B3,D4,E4", "A7b9": "G3,Bb3,C#4,E4", "Dm9": "F3,A3,C4,E4", "G13sus4": "F3,A3,C4,E4", "G13": "F3,A3,B3,E4", "Ebmaj7": "G3,Bb3,D4,F4", "Dbmaj7": "Ab3,C4,F4", "Cadd9": "G3,C4,D4,E4", "Am7": "G3,A3,C4,E4", "C/E": "G3,C4,D4,E4", "G7": "F3,B3,D4,G4", "Abmaj7": "Eb3,Ab3,C4,G4", "Bb6": "G3,D4,F4,Bb4"}
HP = ("..o..o..o..o..o.", "..o..o....o..o..", "..o..o..o..o..o.", "..o..o....o.o...")
for i, c in enumerate(GC):
    q = c.split(); p = HP[i % 4] if i not in (7, 15) else ("O.....o.O.....o." if i == 7 else "O.o..O..O.o..O..")
    for k, n in enumerate(q): m = p if len(q) == 1 else (p[:8] + "." * 8 if k == 0 else "." * 8 + p[8:]); s.comp("stab", B + i, HV[n], m.replace("o.", "o_").replace("O.", "O_"), v=92 if i < 8 else 98); (i >= 8) and s.comp("grand", B + i, HV[n] + "," + HV[n].split(",")[-1][:-1] + str(int(HV[n].split(",")[-1][-1]) + 1), m.replace("o..", "o__").replace("O..", "O__"), v=92, roll=.006)
RB = {"Fmaj9": 29, "Em7": 28, "A7b9": 33, "Dm9": 26, "G13sus4": 31, "G13": 31, "Ebmaj7": 27, "Dbmaj7": 25, "Cadd9": 36, "Am7": 33, "C/E": 28, "G7": 31, "Abmaj7": 32, "Bb6": 34}
for i, c in enumerate(GC):
    q = c.split(); L = 4 / len(q)
    for k, n in enumerate(q):
        r = RB[n] + (12 if RB[n] < 28 else 0); a = (B + i) * 4 + k * L
        for t, d, iv, v in ((0, .4, 0, 104), (.75, .2, 12, 84), (1.5, .4, 0, 98), (2.5, .4, 0, 100), (3, .2, 12, 84), (3.5, .4, 7, 90)) if L == 4 else ((0, .4, 0, 106), (.75, .2, 12, 84), (1.5, .4, 0, 96)): s.add("fmb", a + t, d, r + iv, v)
        s.add("ana", a, L * .55, r, 92)
for i in range(16):
    s.dr("house", B + i, K="o...o...o...o..." if i not in (7, 15) else ("o...o...o...o.x." if i == 7 else "o.o..o..o.o..o.."), S="....x.......x..." if i not in (7, 15) else ("....x.......x.xx" if i == 7 else "o.o..o..o.o..o.."), H=("x-.-x-.-x-.-x-.-", "x-.xx-.-x-.xx-.-")[i % 2], O="..o...o...o...o." if i != 15 else "................", SS=("...-......-..-..", ".......-..-.....", "...-..-......-..", "......-..-....-.")[i % 4], hum=.003, **({"C1": "o..............."} if i in (0, 8) else {}))
for i in range(8, 15): s.dr("pic", B + i, RD="x.x.x.x.x.x.x.x.", RB="..x...x...x...x.")
s.dr("pic", B + 7, T1="............x...", T2=".............x..", T4="..............xx"); s.dr("pic", B + 11, T1="..............x.", T2="...............x")
s.mel("choir", B + 8, "A3,E4,G4,C5:4~ | G3,D4,G4:2~ G3,E4,A4:2~ | F3,A3,E4,C5:4~ | F3,B3,E4,A4:4~ | G3,E4,G4,C5:4~ | G3,D4,F4,Bb4:4~ | F3,C4,E4,A4:2~ F3,B3,D4,G4:2~", v=80)
# ============ 11. 着席 ============
B = AT["着席"]; chords(B, ["B7sus4", "B7sus4", "B7sus4", "B7sus4"])
s.comp("saw", B, "B3,E4,F#4,A4,C#5", "O_o.............", v=104); s.comp("fc", B, "B3,E4,F#4,A4,C#5", "O_o.............", v=96); s.add("sub", B * 4, .9, 35, 110); s.mel("sub", B + 2, "B1:3.6 r:.4", v=72, metric=False)
s.dr("pic", B, C1="O...............", K="o.o.............", T4="....x.-.x.-.x.-.", T2="......-...-...-."); s.dr("pic", B + 1, T4="x.-.x.-.x...x...", T1="..........x-....", R=".....-...-...x..", SS="..x....x.x....-x"); s.dr("pic", B + 2, T4="x.......x.......", SS="....-......-....")
s.six("glass", B, ". . . . F#6 E6 C#6 B5 . A5 F#5 . E5 . C#5 B4", v=84, d=.3); s.six("glass", B + 1, "A4 . F#4 . . E4 . . . . . . . . . .", v=72, d=.4); s.six("chop", B + 1, ". . . . . . . . A4 A4 . B4 . . . .", v=78)
s.mel("silk", B + 2, "F#4:.5_ C#5:1_ B4:.5_ F#4:1 r:1", v=74, dyn=(0, -10)); s.mel("voice", B + 2, "r:2.5 C#5:.5_ B4:1", v=74); s.mel("air", B + 2, "A3,E4,F#4:6~ r:2", v=70, metric=False)
ck(B + 3, (1, "Dot", 104))
# ============ 12. 鐘 → 本鈴 → 全部 ============
B = AT["鐘"]; chords(B, ["Aadd9 E/G#", "F#m9 E", "C#m9 Amaj9", "B7 Eadd9"])
s.mel("bell", B, "B4:2+ G#5:2 | F#5:2 C#5:2 | G#5:2+ r:2", v=112, gate=1.9, metric=False); s.mel("bell", B + 2, "r:2 E5:1.9 r:.1", v=112, gate=1.0, metric=False); s.mel("bell", B + 3, "D#5:1.7 r:.3 E5:2", v=112, gate=1.0, metric=False); s.mel("bell", B, "B5:2 G#6:2 | F#6:2 C#6:2 | G#6:2 E6:2 | D#6:1.5 r:.5 E6:2", v=70, gate=1.0, metric=False)
BL = ("A3,E4,B4,C#5", "G#3,E4,B4,E5", "F#3,C#4,A4,E5", "E3,B3,G#4,C#5", "C#3,G#3,E4,G#4,C#5", "A3,E4,G#4,C#5", "A3,B3,D#4,F#4,B4", "E3,B3,F#4,G#4,B4")
for i, c in enumerate(BL):
    s.comp("saw", B + i // 2, c, ("O______." + "." * 8) if i % 2 == 0 else ("." * 8 + ("O______." if i < 7 else "O_o_O_..")), v=106 + i); s.comp("fc", B + i // 2, c, ("O______." + "." * 8) if i % 2 == 0 else ("." * 8 + ("O______." if i < 7 else "O_o_O_..")), v=98)
    s.comp("grand", B + i // 2, c + "," + c.split(",")[-1][:-1] + str(int(c.split(",")[-1][-1]) + 1), ("O______." + "." * 8) if i % 2 == 0 else ("." * 8 + ("O______." if i < 7 else "O_o_O_..")), v=108, roll=.008)
s.mel("sub", B, "A1:1.8+ G#1:1.8 r:.4 | F#1:1.8+ E1:1.8 r:.4 | C#2:1.8+ A1:1.8 r:.4 | B1:1.8+ E1:.45 E1:.45 E1:.9 r:.4", v=112, metric=False)
for i in range(4): s.dr("hyb", B + i, K="O.......o......." if i < 3 else "O.......O.O.O...", T4="........x......." if i < 3 else "................", S="................" if i < 2 else ("........-.-.-.-." if i == 2 else "x.x.x.x.oxoxo..."), **({"C1": "O..............."} if i == 0 else {"C2": "x..............."} if i == 2 else {}))
s.mel("choir", B, "A3,E4,B4:2~ G#3,E4,B4:2~ | A3,F#4,C#5:2~ G#3,E4,B4:2~ | G#3,E4,C#5:2~ A3,E4,C#5:2~ | A3,D#4,F#4,B4:2~ G#3,E4,F#4,B4:1.5~ r:.5", v=94)
B = AT["本鈴"]
# 友だちの旋律（空席にすわる）。1〜6小節めは、合いの手だけ。7・8小節めで答える。9小節めからは、いっしょに歌う
s.mel("voice", B, "r:3 F#5:.5_ G#5:.5 | r:4 | r:4 | r:3 E5:.25 F#5:.25 r:.5 | r:4 | r:3.5 F#5:.5_", v=98); s.mel("voice", B + 6, "G#5:1.5+_ E5:.5_ D#5:.5_ E5:1.5 | r:.5 B4:.25 C#5:.25 E5:.5_ F#5:.5_ G#5:1+_ F#5:.5_ E5:.5", v=108)
s.mel("voice", B + 8, "r:.5 G#5:1_ E5:.5_ D#5:.5_ E5:1.5 | r:1 E5:.5_ F#5:.5_ E5:1_ C5:.5_ A4:.5 | r:.5 D#5:.5_ G#5:1_ F#5:.5_ D#5:1.5 | r:.5 B4:.5_ D5:.5_ F#5:.5_ B4:1 r:1 | r:.5 G#5:1_ E5:.5_ F#5:1.5_ E5:.5 | r:1 C5:.5_ E5:.5_ F5?:0 r:2".replace(" F5?:0", ""), v=102)
s.mel("voice", B + 14, "G#5:1.5+_ E5:.5_ D#5:.5_ E5:1.5 | r:.5 F#5:.5_ E5:.5_ D5:.5_ E5:1_ F#5:1", v=110); s.mel("silk", B + 14, "E5:1.5+_ C#5:.5_ B4:.5_ B4:1.5 | r:.5 D5:.5_ C#5:.5_ B4:.5_ B4:1_ C#5:1", v=106)
s.mel("growl", B + 6, "E2:.75+ E2:.75 E3:.4 r:.1 E2:.5 B1:.75 D2:.5 r:.25 | B1:.75+ B1:.75 B2:.4 r:.1 E2:.75+ G#2:.25 B2:.5 r:.5", v=100, metric=False)
s.mel("chop", B + 1, "r:3 F#5:.25 r:.25 E5:.5", v=90); s.mel("chop", B + 4, "r:3 G#5:.25 B5:.25 r:.5", v=94); s.mel("chop", B + 11, "r:2.5 F#5:.25 A5:.25 D6:.5+ r:.5", v=92)
DF = (("o.....x...x.....", "........o.......", "x.x.x.x.x.x.x.x-", dict(C1="O...............")), ("o..x..x....x.x..", "........o......-", "x.xxx.x.x.x.x-..", dict(O="..............x.")), ("o.....x...x.x...", "........o..-..-.", "x.x-x.x.x.x.x.x.", {}), ("o..x....o....x..", "....-...o..-..x.", "x.x.x...x..x....", {}),
      ("o.....x...x....x", "........o.......", "xxx.x.x-x.x.xxx.", dict(C2="o...............")), ("o..x..x...x.....", "........o....-.o", "x.x.x.x.x.x-....", dict(O="............x...")), ("o.....x...x..o..", "........o..-....", "x.x.x.x.x.x.x.x.", dict(C1="o...............")), ("o..x..x...o.....", "....-...o..x.oxo", "x.x.x.x.x.......", {}),
      ("o...o...o...o...", "....o.......o...", "x.x.x.x.x.x.x.x.", dict(C1="O...............")), ("o...o...o..xo...", "....o.......o..-", "x.xxx.x-x.x.x...", dict(O="..............x.")), ("o...o...o...o.x.", "....o.......o...", "x.x-x.x.x.xxx.x.", dict(C2="o...............")), ("o...o...o...o...", "....o..-....o.xx", "x.x.x...x..x....", {}),
      ("o...o...o...o...", "....o.......o..-", "xxx.x.x.xxx.x.x.", dict(C1="o...............")), ("o...o...o.x.o...", "....o...x.x.oxxo", "x.x.x.x.........", {}), ("o.....x...x.....", "........o.......", "x.x.x.x.x.x.x.x.", dict(C1="O...............")), ("o..x..x...o.o...", "........oxxoxooo", "x.x.x.x.........", {}))
for i, (k, sn, h, x) in enumerate(DF): s.dr("fut", B + i, K=k, S=sn, H=h, **x)
for i in range(8, 15): s.dr("pic", B + i, RD="x.x.x.x.x.x.x.x." if i < 14 else "x...x...x...x...", RB="..x...x...x...x." if i < 14 else "................")
s.dr("pic", B + 7, T1="............o...", T2=".............o..", T4="..............oo"); s.dr("pic", B + 13, T1="...........o....", T2=".............o..", T4="...............o"); s.dr("pic", B + 15, T1="............o...", T2=".............oo.", T4="...............o")
s.mel("choir", B + 6, "G#3,B3,F#4,C#5:4~ | F#3,D4,A4,B4:2~ G#3,D4,G#4,C#5:2~ | C#4,G#4,B4:4~ | C4,F#4,A4:4~ | B3,F#4,B4,D#5:4~ | B3,F#4,A4:4~ | A3,C#4,G#4,E5:4~ | A3,E4,A4:4~ | G#3,B3,F#4,C#5:4~ | F#3,D4,A4,B4:2~ G#3,D4,G#4,C#5:2~", v=94)
for i, (sh, p) in enumerate((("5-x-6-6-5-x", "D...d.u.u.D.d.u."), ("5-x-4-5-5-x", "D..ud.u...u.d.uD"), ("4-6-4-4-4-4", "D...d.u.u.D.d.u."), ("3-x-4-4-3-x", "D..ud.u...uDu.D."), ("2-4-2-2-2-4", "D...d.u.u.D.d.u."), ("1-3-3-2-1-0", "D..ud.u...u.d.u."), ("0-2-2-1-0-2", "D...d.u.u.D.d.u."), ("7-x-7-7-x-x", "D..ud.u.........")) ): g.pat(B + 8 + i, sh, p, 94, .98, .016) if i != 7 else (g.pat(B + 15, "2-0-0-2-3-2", "D..ud.u.........", 94, .98, .016), g.pat(B + 15, "0-2-0-1-0-4", "........D.duD.du", 96, .98, .016))
for b, t in ((8, ". . B5 . G#5 . E5 . . C#5 . E5 . G#5 . B5"), (9, "A5 . F#5 . . C5 . E5 . . F#5 . A5 . C6 ."), (10, ". . B5 . F#5 . D#5 . . B4 . D#5 . F#5 . B5"), (11, "D6 . B5 . . F#5 . D5 . . F#5 . . . . ."), (12, ". . C#6 . G#5 . E5 . . C#5 . E5 . G#5 . C#6"), (13, "C6 . A5 . . E5 . C5 . . E5 . G5 . . .")): s.six("glass", B + b, t, v=80, d=.3)
B = AT["全部"]; GZ = ["Amaj9", "B/A", "C#m7", "B/D# E", "F#m9", "G#m7", "Amaj9 Am6", "B13sus4"]; chords(B, GZ)
MZ = "r:1 B4:.5_ C#5:.5_ G#5:2.5+_ F#5:1_ E5:.5_ F#5:1_ D#5:1 B4:2.5 r:.5 D#5:.5_ E5:.5_ F#5:1_ G#5:.5_ B5:2.5+"; s.mel("silk", B, MZ, v=108); s.mel("sawl", B, MZ, v=100); s.mel("voice", B, MZ, v=100, tr=-12)
MY = "A5:1_ G#5:.5_ F#5:.5_ E5:2 | r:.5 B4:.5_ D#5:.5_ G#5:.5_ B5:1_ C#6:1!_ | B5:1.5_ G#5:.5_ F#5:1_ E5:1_ | F#5:1_ G#5:1.4+ r:1.6"; s.mel("silk", B + 4, MY, v=112); s.mel("sawl", B + 4, MY, v=104); s.mel("voice", B + 4, "C#5:1_ B4:.5_ A4:.5_ A4:2 | r:.5 G#4:.5_ B4:.5_ B4:.5_ D#5:1_ F#5:1_ | E5:1.5_ C#5:.5_ C5:1_ A4:1_ | C#5:1_ E5:1.4+ r:1.6", v=106)
s.mel("bell", B, "B4:2+ G#5:2 | F#5:2 C#5:2 | G#5:2+ E5:2 | D#5:1.7 r:.3 E5:2", v=96, gate=1.0, metric=False)
OZ = ("G#5 B4 B4 F#5 B4 E4 C#5+ B4 . B3 G#5 B4 F#5 B4 C#5 B4", "F#5 B4 B4 D#5 B4 F#4 C#5+ B4 . B3 F#5 B4 D#5 B4 C#5 B4", "G#5 E4 E4 D#5 E4 . B5 E4 E5+ E4 . G#4 D#5 E4 B4 E4", "B5 G#4 G#4 G#5 G#4 . F#5 G#4 D#5+ G#4 . B4 E5 G#4 G#5 G#4", "A5 C#5 C#5 G#5 C#5 A4 E5 C#5 . C#4 G#5 C#5 A4 E5 C#5 F#4", "B5 D#5 D#5 F#5 D#5 . G#5 D#5 B4+ D#5 . F#4 G#5 D#5 B5 D#5", "C#6 E5 E5 B5 E5 . G#5 E5 A5 E5 C5 F#5 E5 C5 F#5 E5", "B5+ A4 A4 G#5 A4 A4 F#5+ A4 E5+ . . . . . . .")
for i, t in enumerate(OZ): s.six("oct", B + i, t, v=100, hi=n2m("C#5"))
for i, (sh, p) in enumerate((("x-0-2-1-2-0", "D...d.u.u.D.d.u."), ("x-0-4-4-4-x", "D..ud.u...u.d.uD"), ("x-4-2-4-4-x", "D...d.u.u.D.d.u."), ("x-6-4-4-4-x", "D..ud.u."), ("2-4-2-2-2-4", "D...d.u.u.D.d.u."), ("4-6-4-4-4-4", "D..ud.u...u.d.u."), ("x-0-2-1-2-0", "D.d.D.u."), ("x-2-4-2-5-4", "D.d.D.u.D......."))): g.pat(B + i, sh, p, 100, .98, .016)
g.pat(B + 6, "x-0-2-2-1-2", "........D.d.DuDu", 100, .98, .016); g.pat(B + 3, "0-2-2-1-0-0", "........D.uDu.D.", 100, .98, .016)
ZV = ("A3,C#4,E4,G#4,B4", "A3,D#4,F#4,B4,D#5", "G#3,C#4,E4,G#4,B4", None, "A3,C#4,E4,A4,C#5", "G#3,B3,D#4,F#4,B4", None, "A3,C#4,E4,G#4,C#5")
for i, c in enumerate(ZV):
    if c: p = ("O_____..o_____o_", "O__o__o_o_____..", "O_____..o_____o_", "O__o__o_o__o__o_")[i % 4] if i < 7 else "O_o_O_o_O......."; s.comp("saw", B + i, c, p, v=100); s.comp("fc", B + i, c, p, v=88); s.comp("grand", B + i, c + "," + c.split(",")[-1][:-1] + str(int(c.split(",")[-1][-1]) + 1), p, v=100, roll=.006)
for st, v in (("saw", 102), ("fc", 90), ("grand", 102)): s.comp(st, B + 6, "A3,C#4,E4,G#4,B4", "O_____..", v=v); s.comp(st, B + 6, "A3,C4,E4,F#4,C5", "........O__o__o_", v=v); s.comp(st, B + 3, "B3,D#4,F#4,B4", "O_____..", v=v); s.comp(st, B + 3, "B3,E4,G#4,B4", "........O__o__o_", v=v)
s.mel("jb", B, "A1:.75+ A1:.25- r:.5 E2:.5 A1:1 B1:.5 C#2:.5 | A1:.75+ A1:.25- r:.5 F#2:.5 B1:1 A1:.5 B1:.5 | C#2:.75+ C#2:.25- r:.5 G#1:.5 C#2:1 B1:.5 A1:.5 | D#2:.75+ D#2:.25- r:.5 B1:.5 E2:1 D#2:.5 E2:.5 | F#1:.75+ F#1:.25- r:.5 C#2:.5 F#2:1 E2:.5 G2:.5 | G#2:.75+ G#2:.25- r:.5 D#2:.5 G#1:.5 B1:.5 D#2:.5 G#1:.5 | A1:1+ E2:.5 A1:.5 A1:1+ E2:.5 A#1:.5 | B1:.75+ B1:.25 B1:1.2 r:1.8", v=104, gate=.97)
s.mel("sub", B, "A1:3.8 r:.2 | A1:3.8 r:.2 | C#2:3.8 r:.2 | D#1:1.9 r:.1 E1:1.9 r:.1 | F#1:3.8 r:.2 | G#1:3.8 r:.2 | A1:3.8 r:.2 | B1:2.2 r:1.8", v=96, metric=False)
for i in range(8):
    s.dr("hyb", B + i, K=("o.....x.o..x....", "o.....x...x.x...", "o.....x.o..x..x.", "o..x..x...x.x...")[i % 4] if i < 6 else ("o...o...o...o..." if i == 6 else "o.o.o....o...o.."), S="....o..-....o..-" if i < 6 else ("..x.o.x...x.o.xo" if i == 6 else "....o.....oo...."), RD="x.x.x.x.x.x.x.x." if i < 7 else "x.x.x...........", RB="..x...x...x...x." if i < 7 else "................", **({"C1": "O..............."} if i in (0, 4) else {"C2": "o..............."} if i in (2, 6, 7) else {}))
s.dr("hyb", B + 3, T1="............x...", T2=".............xx.", T4="...............x"); s.dr("hyb", B + 7, T1="............o...", T2=".............o..", T4="..............oo")
s.mel("choir", B, "A3,E4,B4:4~ | A3,F#4,B4:4~ | G#3,E4,B4:4~ | B3,F#4,B4:2~ B3,E4,B4:2~ | A3,E4,C#5:4~ | G#3,F#4,B4:4~ | A3,E4,C#5:2~ A3,F#4,C5:2~ | A3,E4,C#5:2.2~ r:1.8", v=92)
s.ev["pop"] = [e for e in s.ev["fc"] if e[0] < AT["下駄箱"] * 4 or AT["あいてる"] * 4 - .1 <= e[0] < AT["おしゃべり"] * 4]      # 静かめの場面の和音: ふくらむ和音に、はじける和音を重ねる
# ============ 13. 一時間目 ============
B = AT["一時間目"]; chords(B, ["Eadd9", "Eadd9", "Aadd9 E/G#", "F#m9", "C#m Amaj9", "B7 Eadd9", "Eadd9", "Eadd9"])
s.comp("saw", B, "E3,B3,F#4,G#4,B4,E5", "O_______________", v=108); s.comp("fc", B, "E3,B3,F#4,G#4,B4,E5", "O_______________", v=96); s.mel("grand", B, "E2,B2,E4,G#4,B4,E5:7.6 r:.4", v=104, roll=.01, gate=1.0); s.mel("sub", B, "E1:5+ r:3", v=108, metric=False); s.mel("silk", B, "E5:3 r:1", v=100); s.mel("voice", B, "G#4:3 r:1", v=98); s.mel("choir", B, "G#3,E4,F#4,B4:6~ r:2", v=88)
s.dr("hyb", B, K="O...............", C1="O...............", C2="o...............")
s.mel("gsoft", B + 2, "B4:2 G#5:2 | F#5:2 C#5:2 | G#5:2 E5:2 | D#5:2 E5:5 r:1".replace("E5:5 r:1", "E5:6"), v=78, gate=1.05, metric=False, dyn=(0, -10)); s.mel("bell", B + 2, "B4:2 G#5:2 | F#5:2 C#5:2 | G#5:2 E5:2 | D#5:1.6 r:.4 E5:6", v=60, gate=1.0, metric=False)
for i, t in ((2, "A2 E3 C#4"), (3, "F#2 C#3 A3 G#4"), (4, "C#3 G#3 E4"), (5, "B2 F#3 A3")): roll("gsoft", B + i, t, 56, L=4.0 if i == 3 else 2.0)
roll("gsoft", B + 2, "G#2 E3 B3", 54, L=2.0, t0=2.0); roll("gsoft", B + 4, "A2 E3 C#4", 54, L=2.0, t0=2.0); roll("gsoft", B + 5, "E2 B2 F#3 G#3 B3", 56, L=8.0, t0=2.0)
s.mel("voice", B + 4, "G#4:2_ E4:2_ | D#4:2_ E4:4 r:2", v=76); s.mel("air", B + 2, "B3,E4,G#4:4~ A3,E4,G#4:4~ | G#3,E4,B4:4~ A3,D#4,F#4:2~ G#3,E4,F#4,B4:6~", v=66, metric=False)
ck(B + 6, (1, "Tap", 92), (1.75, "Tick", 74), (2, "Long", 92, .8), (3.25, "Tick", 76)); ck(B + 7, (0, "Str", 86, .3), (.75, "Tick", 72), (2, "Dot", 116))
s.O["felt"]["ped"] = [(b * 4 + .05, b * 4 + 3.92) for b in range(AT["窓ぎわ"], AT["窓ぎわ"] + 12)]; s.O["gsoft"]["ped"] = [(b * 4 + .05, b * 4 + 3.92) for b in range(AT["廊下"], AT["廊下"] + 6)] + [((AT["一時間目"] + 2) * 4 + k * 2 + .05, (AT["一時間目"] + 2) * 4 + k * 2 + 1.95) for k in range(7)] + [((AT["一時間目"] + 5) * 4 + 2.05, (AT["一時間目"] + 7) * 4 + 3.5)]
# ============ 混ぜる ============
def fx():
    """場面のかわり目の音（見本帳の 102・103・108・110・112）。上がっていく音は使わない"""
    import sfx; import foley; o = np.zeros((int(s.dur * SR), 2), np.float32)
    def put(x, beat, lv, at=0.0):
        i = int((s.sec(beat) - at) * SR); j = max(0, -i); i = max(0, i); m = min(len(x) - j, len(o) - i); o[i:i + m] += x[j:j + m] * 10 ** (lv / 20)
    im = sfx.make("impact", 6.5, BPM); sd = sfx.make("subdrop", 3.4, BPM); sp = sfx.make("sparkle_fall", 6.0, BPM); ar = sfx.make("air", 12 * 4 * s.b, BPM)
    for n, a, b in (("予鈴", -9, -11), ("教室", -6, -8), ("鐘", -11, -12), ("本鈴", -13, -9), ("全部", -11, -99), ("一時間目", -9, -10)): put(im, AT[n] * 4, a); put(sd, AT[n] * 4, b)
    put(sp, AT["桜並木"] * 4, -19); put(sp, AT["一時間目"] * 4, -20); put(ar, AT["窓ぎわ"] * 4, -31); return o
LOUD = dict(予鈴=-14, 坂道=-13, 桜並木=-14, 下駄箱=-16, 廊下=-20, ドア=-18.5, 教室=-12.2, 窓ぎわ=-18.5, あいてる=-15.5, おしゃべり=-13, 着席=-18, 鐘=-12.4, 本鈴=-11.8, 全部=-11.4, 一時間目=-17.5)      # 場面ごとの大きさ（LUFS）。曲を決める表の「強さ」から
KTGT = [-4, 0, -4, -7, -7, -9, -11, -15.5, -20.5]      # 明るさの手本（30-60, 60-120, 120-250, 250-500, 500-1k, 1-2k, 2-4k, 4-8k, 8-16k Hz）
def cfg():
    d = lambda **k: k; H = lambda f: ("hpf", f)
    return {
        "fut": d(lv=-13.7, eq=[("hs", 8500, -3.5)], rm=-24, pl=-28, au=dict(予鈴=-1.5, 桜並木=-1.5)), "pic": d(lv=-16.5, eq=[H(35), ("hs", 9000, -2)], rm=-18, pl=-25, au=dict(予鈴=-3, 桜並木=-6, 教室=-9, 本鈴=-8, おしゃべり=-7, 着席=-3, あいてる=-3)), "funk": d(lv=-19, eq=[H(35)], rm=-17, pl=-26), "chill": d(lv=-19.5, rm=-15, pl=-20, au=dict(廊下=-2, ドア=-2)), "house": d(lv=-15.5, eq=[("hs", 8500, -3)], rm=-24, pl=-28), "hyb": d(lv=-14, eq=[("hs", 9000, -2)], rm=-20, pl=-24, au=dict(鐘=-3)),
        "sub": d(lv=-21.5, eq=[H(26), ("lpf", 1800)], duck=6, au=dict(桜並木=-1, 全部=-3, 着席=-4)), "jb": d(lv=-19, eq=[H(38), ("pk", 250, -2, 1)], comp=(3, 3, 12, 110), duck=3, rm=-26, au=dict(全部=-1)), "neck": d(lv=-19.5, eq=[H(36), ("pk", 230, -2, 1), ("pk", 900, 2, .8)], comp=(3, 2.5, 15, 130), duck=2, rm=-24), "fmb": d(lv=-19, eq=[H(34)], duck=4), "ana": d(lv=-24, eq=[H(34)], duck=5), "growl": d(lv=-20, eq=[H(60)], duck=2, pl=-26),
        "saw": d(lv=-17, eq=[H(150)], w=1.1, lo=220, duck=5, dyn=("silk+voice", 1900, 1.4, 3), rm=-30, pl=-24, au=dict(坂道=-5, 予鈴=-3, 一時間目=-1, 鐘=.5, 着席=-2)), "fc": d(lv=-31, eq=[H(140), ("pk", 350, -2, .8), ("hs", 4500, -2.5)], w=1.15, lo=220, duck=6.5, dyn=("silk+voice", 1700, 1.4, 3), pl=-22, hl=-26, au=dict(予鈴=6, 桜並木=1, あいてる=-2, 鐘=4, 一時間目=4), open=[(b, 1.5) for b in (0, 2, 4, 6, 16, 18, 20, 22)]), "pop": d(lv=-20, eq=[H(150)], w=1.1, lo=220, duck=4, dyn=("silk+voice", 1900, 1.4, 2.5), pl=-24, hl=-28, au=dict(予鈴=0, 桜並木=3.5, あいてる=-5), open=[(b, 1.5) for b in (0, 2, 4, 6, 16, 18, 20, 22)]), "stab": d(lv=-27, eq=[H(180)], duck=2, pl=-24, au=dict(おしゃべり=6.5)),
        "silk": d(lv=-17, eq=[H(170), ("pk", 2800, -1, 1), ("hs", 8000, 1)], comp=(4, 2.2, 12, 140), duck=1, pl=-19, hl=-25, au=dict(坂道=-3, 着席=-6, あいてる=-4.5, おしゃべり=-1.5)), "sawl": d(lv=-23, eq=[H(220), ("pk", 3000, -2, 1), ("hs", 7000, -2)], duck=1.5, pl=-24), "voice": d(lv=-19, eq=[H(180), ("pk", 2600, 1.5, 1), ("hs", 9000, 1)], comp=(4, 2.2, 12, 140), pan=.16, duck=1, pl=-19, hl=-24, au=dict(あいてる=1, 着席=-4, 一時間目=-3), pt=[(0, 0), ((AT["本鈴"] + 6) * 4 - 1, 0), ((AT["本鈴"] + 6) * 4, 3.5), ((AT["本鈴"] + 8) * 4, 3.5), ((AT["本鈴"] + 8) * 4 + 1, 1), ((AT["本鈴"] + 14) * 4 - 1, 1), ((AT["本鈴"] + 14) * 4, 3), ((AT["本鈴"] + 16) * 4, 3), (AT["全部"] * 4 + 1, 0)]),
        "chop": d(lv=-23.5, eq=[H(200)], pan=-.42, pl=-21, au=dict(おしゃべり=5)), "glass": d(lv=-27, eq=[H(260), ("pk", 3800, -1.5, 1)], pan=.38, pl=-20, hl=-24, au=dict(おしゃべり=7.5, 下駄箱=1.5, 桜並木=2, 着席=2)), "oct": d(lv=-19, eq=[H(190), ("pk", 3500, -1.5, 1)], w=1.1, duck=1.5, pl=-24, au=dict(予鈴=-4, 全部=-4)), "bell": d(lv=-20.5, eq=[H(260), ("pk", 3400, -1, 1)], pl=-22, hl=-17, au=dict(予鈴=1, 坂道=-2, 教室=-4, 本鈴=-4, おしゃべり=-5, 鐘=1, 一時間目=-3)), "dream": d(lv=-23, eq=[H(120)], hl=-16),
        "choir": d(lv=-26, eq=[H(220), ("pk", 2500, -2, .8)], w=1.2, duck=4, hl=-20, au=dict(鐘=4)), "deep": d(lv=-27, eq=[H(80)], w=.7, hl=-16), "air": d(lv=-32, eq=[H(260)], w=.9, hl=-18, au=dict(窓ぎわ=-3, 廊下=2)), "grain": d(lv=-30, eq=[H(400)], w=1.2, duck=3, hl=-16),
        "felt": d(lv=-19, eq=[H(60), ("pk", 260, -2, 1)], w=.65, rm=-20, hl=-19, au=dict(あいてる=-4)), "gsoft": d(lv=-19.5, w=.65, eq=[H(70), ("pk", 280, -2, 1), ("pk", 2600, 1.5, .9)], rm=-20, hl=-12), "grand": d(lv=-22, eq=[H(140), ("pk", 350, -2.5, .9), ("pk", 3000, 1.5, .8)], comp=(4, 2.5, 10, 120), duck=1.5, rm=-20, pl=-25), "rhodes": d(lv=-22.5, eq=[H(120), ("pk", 300, -2, 1), ("pk", 1500, 1, .8)], pan=-.18, duck=1, rm=-20, pl=-25, dyn=("pianet+voice+silk", 1500, 1.4, 2.5)), "pianet": d(lv=-18.5, eq=[H(160), ("pk", 1400, 1.5, 1)], comp=(4, 2, 12, 120), pan=.06, rm=-18, pl=-22),
        "ac": d(lv=-21, eq=[H(150), ("pk", 230, -3, 1), ("hs", 6000, 1.5)], w=1.15, duck=1, rm=-22, au=dict(本鈴=-3)), "spark": d(lv=-25, eq=[H(160), ("pk", 2500, 1, 1)], pan=.4, rm=-20, pl=-20, au=dict(あいてる=-1)), "chalk": d(lv=-26, peak=10, eq=[H(260), ("pk", 420, -3, 1), ("hs", 7000, -2)], pan=.22, rm=-13, pl=-24, au=dict(窓ぎわ=1, あいてる=-1, 着席=2, 一時間目=3)), "fx": d(lv=-22, rm=-30), "gate": d(lv=-17.5, rm=-22), "_verbduck": dict(pl=3, hl=3, rm=1)}
SEND = ("fut", "pic", "sub", "growl", "saw", "fc", "silk", "sawl", "bell", "chop", "choir")
TONE = [-0.9, 2.2, 1.0, -1.2, -2.5, -0.1, 2.2, 0.1, -2.2]      # 仕上げの明るさの直し（全部を混ぜて決めた値。ためし用）
def part_mix(a, z, C=None, only=None, ref=-13.3):
    """a〜z 小節だけを、速く混ぜる（ためし用）"""
    from songmix import Mixer, glue, FN; from songmix import BANDS as BD
    ks = [(s.sec(max(0, q)), v) for d in ("fut", "house", "hyb", "pic") for q, i, v in s.ev[d] if i == "Kick" and v > 60]; pre = max(0, a - 1); M = Mixer(s, AT, SC, C or cfg(), ks, log=lambda *k: None, seg=(pre * 4, min(BARS, z + 1) * 4)); x = glue(M.run(only)); c = [(p * q) ** .5 for p, q in BD]
    x = eq(x, ls(c[0] * 1.35, TONE[0], .7), *[pk(c[i], TONE[i], .9) for i in range(1, 8)], hs(c[8] * .72, TONE[8], .7)); i, j = M.smp(a * 4), M.smp(z * 4); return x[i:j]
def mix(only=None, log=print):
    from songmix import Mixer, glue, tone, finish, plate
    if not os.path.exists(s.path("fx")) or os.environ.get("FX"): sf.write(s.path("fx"), fx(), SR, subtype="PCM_24")
    if not os.path.exists(s.path("gate")): import foley; q = foley.door(1.4, .40); o = np.zeros((int(s.dur * SR), 2), np.float32); i = int((s.sec(AT["教室"] * 4) - .40) * SR); o[i:i + len(q)] = q; sf.write(s.path("gate"), o, SR, subtype="PCM_24")
    ks = [(s.sec(max(0, q)), v) for d in ("fut", "house", "hyb", "pic") for q, i, v in s.ev[d] if i == "Kick" and v > 60]; C = cfg(); M = Mixer(s, AT, SC, C, ks, log=log)
    a, z = M.smp(AT["教室"] * 4), M.smp((AT["教室"] + 8) * 4); door = np.zeros((z - a, 2), np.float32)
    def tap(st, x): door[:] += x[a:z] * (.42 if st in ("fut", "pic") else 1) if st in SEND else 0
    M.hook["part"] = [tap]; M.hook["buf"] = [door]; S = M.run(only)
    # ---- ドアの向こうの音楽: 教室の8小節を、こもらせて、まん中に寄せて、廊下のおわりの8小節に置く。だんだん近づいて、戸が開く
    o, e = M.smp((AT["廊下"] + 6) * 4), M.smp(AT["教室"] * 4); n = min(e - o, len(door)); d = door[:n]; mo = d.mean(1, keepdims=True) * np.ones(2, np.float32); F = [eq(mo, hpf(70), hpf(70), lpf(f), lpf(f)) for f in (360, 560, 820)]; q = 4 * s.b * SR; T = np.arange(n) / q
    w = np.stack([np.clip(1 - (T - 1.5) / 2, 0, 1), np.clip(np.minimum((T + .5) / 2, 1 - (T - 4.5) / 2), 0, 1), np.clip((T - 4) / 2, 0, 1)], 1); w /= w.sum(1, keepdims=True); y = sum(f * w[:, i:i + 1].astype(np.float32) for i, f in enumerate(F)); lvl = np.interp(T, [0, .25, 1, 3, 5.6, 6.2, 7.45, 7.5, 8], [-16, -7, -5, -4, -1.5, -6, -6, -60, -60]); y = y * (10 ** (lvl / 20))[:, None].astype(np.float32); y = y + plate(y, 1.9, 25, 130, 1500, 77) * .35
    S[o:o + n] += y
    x = glue(S)
    # ---- 場面の大きさ: 決めた強さ（曲を決める表）に合わせて、場面ごとに少しだけ上げ下げする
    L = [master.lufs(x[M.smp(AT[n] * 4):M.smp((AT[n] + l) * 4)]) for n, l in SC]; T_ = [LOUD[n] for n, _ in SC]; W_ = [l for _, l in SC]; off = np.average([q - w for q, w in zip(L, T_)], weights=W_); g = {n: float(np.clip(w + off - q, -4, 4)) for (n, _), q, w in zip(SC, L, T_)}; log("場面の上げ下げ", {k: round(v, 1) for k, v in g.items()}); x = x * M.auto(g, ramp=.06)[:, None]
    x, dt = tone(x, KTGT, 3.2, .8); x = eq(x, hs(9000, -2.5)); log("明るさの直し", np.round(dt, 1)); x, g = finish(x, -13.3, -1.0); M.table(x); log("いちばん下げた量", round(g, 1)); f = int(2.2 * SR); x[-f:] *= (np.cos(np.linspace(0, np.pi / 2, f)) ** 2)[:, None].astype(np.float32); return x[int((s.t0 - .12) * SR):], M
def to_json(path):
    """似た曲さがし・記録用に、作曲ソフトの形の楽譜へ（音はこの台本が鳴らす）"""
    NN = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
    def tr(c):
        if c[0] != "+": return c
        m = re.match(r"([A-G][b#]?)(.*)", c[1:]); return NN[(PC[m[1][0]] + {"b": -1, "#": 1}.get(m[1][1:], 0) + 3) % 12] + m[2]
    ch = []
    for b in range(BARS): c = CH.get(b) or ch[-1].split("|")[-1]; k = "+" if c[0] == "+" else ""; ch.append("|".join(tr(k + x.lstrip("+")) for x in c.split()).replace("E69", "E6/9").replace("G69", "E6/9"))
    t = Song(BPM, BARS, WORK); t.use("m", 89); t.use("b", 36); L = dict(下駄箱=["pianet"], 廊下=["gsoft"], 窓ぎわ=["felt"], 予鈴=["bell"], 坂道=["oct"], 一時間目=["gsoft"], 鐘=["bell"])
    for i, (n, l) in enumerate(SC):
        a, z = AT[n] * 4 - .05, (AT[n] + l) * 4 - .05; src = L.get(n, ["silk"]) + (["chop", "glass"] if n == "おしゃべり" else []); E = [e for q in src for e in s.ev[q] if a <= e[0] < z and e[2] >= 62]
        t.ev["m"] += E; t.ev["b"] += [e for q in ("jb", "neck", "fmb") for e in s.ev[q] if a <= e[0] < z] or [e for e in s.ev["sub"] if a <= e[0] < z]
    K = ["." * 16] * BARS
    for d in ("fut", "pic", "funk", "chill", "house", "hyb"):
        for q, i, v in s.ev[d]:
            if i == "Kick" and v > 60 and 0 <= q < BARS * 4: b = int(q + .06) // 4; j = int(round((q - b * 4) * 4)) % 16; K[b] = K[b][:j] + "x" + K[b][j + 1:]
    J = dict(title="予鈴（仮）", bpm=BPM, beats=4, key="Db-E-A-C-E", chords=" ".join(ch), sections=[dict(name=n, bars=l, kind=n) for n, l in SC], parts=[dict(role="主旋律", instrument="lead", patch="prosound89", notes=t.to_notes("m")), dict(role="ベース", instrument="bass", patch="prosound36", notes=t.to_notes("b")), dict(role="キック", instrument="kick", notes=" ".join(K))] + [dict(role=n, instrument="synth", patch=f"prosound{p}", notes="") for n, p in s.P.items() if n not in ("fut", "pic", "funk", "chill", "house", "hyb", "chalk") and (s.ev[n] or n in s.g)], description="プロ音源（tools/prosound）だけで鳴らすインスト。音はこの台本が直接つくる（この JSON は記録と似た曲さがし用）")
    json.dump(J, open(path, "w"), ensure_ascii=False, indent=1); return J
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "count"
    if a == "render": s.render(set(sys.argv[2:]) or None)
    elif a == "mix":
        x, M = mix(); out = sys.argv[2] if len(sys.argv) > 2 else WORK + "/mix.flac"; sf.write(out, x, SR, subtype="PCM_24"); L = ltas(x); print("明るさ", " ".join(f"{v:.0f}" for v in L - L.max()), "大きさ", round(master.lufs(x), 1), "山", round(20 * np.log10(np.abs(x).max()), 2), "長さ", round(len(x) / SR, 1), out)
    elif a == "json": to_json(sys.argv[2]); print("書いた", sys.argv[2])
    elif a == "count":
        for n in s.P: print(n, len(s.ev[n]) if n not in s.g else sum(len(v) for v in s.events(n).values()))
        print("長さ", s.dur, "秒 / 小節", BARS)
