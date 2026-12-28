#!/usr/bin/env python3
# U17-78「平熱」（へいねつ・仮）— 重音テト（ウィスパー）の、熱が上がるほど速くなる、電子音とギターのロック。138 → 151 → 164 → 177。
# 2026-12-28 23:20 自分で決めた曲。「空砲」「主旋律」の返事を待っているあいだに作った
# 物語: きみがいなくなって、熱が出た。のどの奥で、きみの名前がはれている。からだは、きみを「敵」と決めて、わたしの中から消そうとしている。だから、熱を下げたくない。薬は、舌のうらにかくした。三十九度をこえると、夢の中で、きみのつめたい手に会える。……（つづき: 朝、平熱。枕もとの、知らないコップ。「だれが 置いて いったんだろう」）
# この曲だけのもの:
#   ① 曲の速さが、体温。0.8度上がるたびに、「ピピッ」と鳴って、13ずつ速くなる（三十六度九分 138 → 三十七度七分 151 → 三十八度五分 164 → 三十九度三分 177）。高さも、半音ずつ上がる（ニ短調 → 変ホ短調 → ホ短調 → ヘ短調）
#   ② 速さが変わると、太鼓の種類も変わる（心臓とゆっくりの電子ドラム → まっすぐ踏む → ロック → ブレイクビーツ）
#   ③ くり返しの形は、体温計の「ピピッ」（16分2つ）。1拍に1組ずつ、高さが変わる
#   ④ サビの「さげないで」は、ずっと同じ高さ（ミ）。下の和音だけが、ド → シ → ラ → ソ → ファ♯と、さがっていく。声だけが、さがらない
#   ⑤ 四十度一分（190・嬰ヘ短調）で、「さげないで」は「いかないで」になる。そのあと、はじめて、声がさがる（汗といっしょに、半音ずつ。速さも、いっしょに落ちていく）
#   ⑥ 平熱（三十六度五分・131.5・ニ長調）: 1番と同じ旋律が、明るい和音で鳴る。くり返しの形は、1拍だけ、ぬけている（きみのいた所）
# 使わないもの: ジャズ・はねるリズム・クラップ・上がっていく効果音・やまびこ・歌をなぞるリード・オーケストラの楽器・ギターのビブラート
# 使い方: python3 u17_78_heinetsu.py sing [voc・ann・dbl1・dbl2・voc2] | render [パート…] | mix 出力.flac | scenes 曲.flac | loo 場面 | clash | json 出力.json
from pk_lib import *
import mido, collections
TITLE = "平熱（仮）"; BPM = 150      # 楽譜の上の、ものさし。ほんとうの速さは、下の TEMPO
SC = [("三十六度九分", 8), ("はれた名前", 12), ("三十七度七分", 8), ("さげないで", 16), ("三十九度三分", 8), ("あがれ", 12), ("つめたい手", 8), ("朝になったら", 6), ("白い兵隊", 8), ("四十度一分", 24), ("汗", 8), ("平熱", 24)]
KIND = {"三十六度九分": "intro", "はれた名前": "verse", "三十七度七分": "pre", "さげないで": "chorus", "三十九度三分": "solo", "あがれ": "chorus", "つめたい手": "bridge", "朝になったら": "bridge", "白い兵隊": "solo", "四十度一分": "chorus", "汗": "bridge", "平熱": "outro"}
DEG = {"三十六度九分": 36.9, "はれた名前": 36.9, "三十七度七分": 37.7, "さげないで": 38.5, "三十九度三分": 39.3, "あがれ": 39.3, "白い兵隊": 40.1, "四十度一分": 40.1}; TEMPO = {n: 138 + round((d - 36.9) / .8) * 13 for n, d in DEG.items()} | {"つめたい手": 88.5, "朝になったら": 88.5, "汗": 0, "平熱": 131.5}; FALL = (176, 158, 140, 122, 106, 92, 80, 70)      # 汗: 1小節ごとに、おそくなる
k = Kit(BPM, SC, KIND, "/tmp/song78", seed=178, tail=4.0); s = k.s; AT, LEN, CH, FIN, z = k.AT, k.LEN, k.CH, k.FIN, k.z
_B, _S = [0.0], [s.t0]
for n_, l_ in SC:
    for i_ in range(l_): _B.append(_B[-1] + 4); _S.append(_S[-1] + 240 / (TEMPO[n_] or FALL[i_]))
_B.append(_B[-1] + 64); _S.append(_S[-1] + 64 * 60 / TEMPO[SC[-1][0]])
def sec(x): return float(np.interp(x, _B, _S)) if x >= 0 else s.t0 + x * 60 / TEMPO[SC[0][0]]      # 拍 → 秒（場面ごとに速さがちがう）
s.sec = sec; s.dur = sec(k.BARS * 4) + 4.0; UNW = lambda w: float(np.interp(w * s.b + s.t0, _S, _B))      # 歌の道具が使う「ものさしの拍」→ 楽譜の拍
patches.add("効果音", "beep", "体温計", "ピピッ", "foley")
for n, p in dict(k1=20, k2=18, k3=15, hb=121, sub=36, bs=132, rb=38, mo=74, m2=81, ss=139, li=140, dp=85, pad=84, sn=78, gw=101, hl="wallL", hr=135, mel=88).items(): s.use(n, p, **(dict(opt=dict(echo=0)) if n == "m2" else dict(opt=dict(pump=0)) if n == "ss" else {}))
s.use("bp", "beep", fo=dict(seed=18))
k.chords({"三十六度九分": "Dm|Dm|Dm|Faug/C#|Dm7/C|Bm7b5|Bbmaj7|Gm7 A7", "はれた名前": "Dm|Faug/C#|Dm7/C|Bm7b5|Bbmaj7|Gm7|Dm|Faug/C#|Dm7/C|Bm7b5|Bbmaj7|A7", "三十七度七分": "Ebm|Ebm/Db|Bmaj7|Bb7sus4 Bb7|Abm7|Ebm/Gb|Fm7b5|B7",
          "さげないで": "Cadd9|Bm7|Am7|G D/F#|Em7|F#m7b5|B7sus4|B7|Cadd9|Bm7|Am7|Em/G|F#m7b5|B7|Em|C7", "三十九度三分": "Fm|Dbadd9|Bbm7|C7|Fm|Dbadd9|Gm7b5|C7", "あがれ": "Dbadd9|Eb|Fm|Cm7|Dbadd9|Eb|Fm|Fm/Eb|Dbadd9|Eb|Fm|Fm", "つめたい手": "Abmaj7|Eb/G|Fm7|Dbadd9|Abmaj7|Eb/G|Fm7|Dbadd9", "朝になったら": "Abmaj7|Eb/G|Fm7|Dbadd9|Dbadd9|C#7", "白い兵隊": "F#m|D|Bm7|C#7|F#m|D|G#m7b5|C#7",
          "四十度一分": "Dadd9|C#m7|Bm7|A E/G#|F#m7|G#m7b5|C#7sus4|C#7|Dadd9|C#m7|Bm7|A E/G#|F#m7|G#m7b5|C#7sus4|C#7|Dadd9|A/C#|Bm7|A|Dadd9|C#m7|G#m7b5|C#7", "汗": "F#m|Fm|Em|Ebm|Dm|Dm|D|D",
          "平熱": "D|D|D|A/C#|Bm7|Gadd9|D|D/F#|G|A7sus4|Gadd9|D/F#|Em7|A7sus4|Bm7|Gadd9|D|D|Gadd9|D|D|D|D|D"})
R8 = lambda n: " | ".join(["r4"] * n)
SG = ["r.5 E5さ.75 E5げ.75 E5な.5 E5い.5 E5で1"] * 2
SG2 = ["r.5 F#5さ.75 F#5げ.75 F#5な.5 F#5い.5 F#5で1"] * 2
SING = {
    "三十六度九分": R8(8),
    "はれた名前": "r.5 A4の.5 A4ど.5 A4の.5 r.5 G4お.5 F4く.5 A4で.5 | r.5 A4き.25 A4み.25 A4の.5 r.5 Bb4な.25 A4ま.25 G4え.5 E4が1 | r1 F4あ.5 G4か.5 A4く1 r.5 C5は.5 | B4れ.5 A4て.5 r.5 F4い.5 D4る1.5 r.5 | "
              "r.5 A4か.25 A4ら.25 A4だ.5 A4じゅ.25 A4う.25 C5が.5 r.5 A4き.25 A4み.25 G4の.5 | Bb4こ.5 A4と.5 G4お1.5 r1.5 | r.5 D5て.5 D5き.5 C5だ.25 A4と.75 r.5 A4き.5 C5め.5 | A4た.5 r.5 G4ら.5 A4し.5 E4い1 r1 | "
              "r.5 F4し.5 G4ろ.5 A4い.5 r.5 C5へ.25 C5い.25 D5た.5 C5い.5 | A4が.5 r.5 A4は.5 B4し.5 D5る1 r1 | r.25 D5お.25 D5も.25 D5い.25 C5で.25 D5お.25 r.5 A4ひ.25 A4と.25 C5つ.5 A4ず.25 C5つ.25 r.5 | r.5 E5さ.5 E5が.5 C#5し.5 D5だ.5 E5す1.5",
    "三十七度七分": "r4 | r.5 Bb4く.25 Bb4す.25 Bb4り.25 Bb4お.25 r.25 Eb5の.25 Eb5め.25 Db5ば.5 r.25 Bb4ら.5 Db5く.5 | Eb5に.5 r.25 Db5な.25 Eb5る.5 Gb5よ.5 Eb5と1 r1 | r.5 F5み.5 F5ん.25 Eb5な.25 Db5が.5 r.5 Db5い.25 Eb5う.25 F5け.5 D5ど.5 | "
              "r1 Eb5し.5 Eb5た.5 B4の.5 r.5 Eb5う.5 Gb5ら.5 | Eb5に.5 r.5 Bb4か.5 Eb5く.5 Gb5し.5 Eb5た1.5 | r1 F5し.5 F5ろ.5 Eb5い1 r.5 B4つ.5 | Eb5ぶ.5 r.5 F#5ひ.5 F#5と.5 A5つ2",
    "さげないで": " | ".join(SG) + " | r.5 E5こ.5 G5の.5 G5ね.75 G5つ.75 E5お1 | ~1 r1 D5き.5 D5み.5 D5お.5 D5わ.5 | G5す.5 G5れ.5 F#5る1 r.5 E5た.5 F#5め.5 G5の.5 | G5ね.75 F#5つ.75 E5お1.5 r1 | r4 | r4 | "
             + " | ".join(SG) + " | r.5 E5へ.5 E5い.5 G5ね.5 G5つ.5 A5に1 r.5 | r.5 G5も.5 G5どっ.5 F#5た.5 E5ら1 r1 | r.5 B4わ.5 E5た.5 F#5し.5 G5の.5 A5な.5 A5か.5 G5か.5 | D#5ら1 r1 F#5き.5 F#5み.5 A5が.5 r.5 | G5き1 F#5え1 E5る1.5 r.5 | r4",
    "三十九度三分": R8(8),
    "あがれ": "F5もっ.75 r.25 F5と1 Ab5もっ.75 r.25 Ab5と1 | r.5 Eb5ゆ.5 F5め.5 G5の.5 Ab5な.5 G5か.5 F5ま.5 Eb5で.5 | F5もっ.75 r.25 F5と1 Ab5もっ.75 r.25 Ab5と1 | r.5 Eb5き.25 Eb5み.25 F5に.5 G5あ.5 G5え.5 F5る.5 Eb5と.5 F5こ.5 | "
           "Ab5ろ.5 F5ま.5 F5で2 r1 | r4 | F5もっ.75 r.25 F5と1 Ab5もっ.75 r.25 Ab5と1 | r.5 Eb5あ.5 F5さ.5 G5な.5 Ab5ん.5 G5て.5 F5い.5 Eb5ら.5 | F5な.5 Ab5い2 r1.5 | r4 | r4 | r4",
    "つめたい手": "r.5 Eb5つ.5 Eb5め.5 Eb5た.5 C5い.5 r.5 C5て.5 Bb4が.5 | r.5 Bb4ひ.5 Bb4た.5 C5い.5 Bb4に.5 r.5 G4ふ.5 Bb4れ.5 | Ab4た2 r2 | r4 | r.5 Eb5やっ.5 Eb5と.5 r.5 F5き.5 Eb5た.5 C5ね1 | Bb4と.5 r.5 Bb4き.5 C5み.5 Eb5が1 r1 | Ab4わ.5 C5ら.5 Eb5う2 r1 | r4",
    "朝になったら": "r.5 Eb5あ.5 Eb5さ.5 Eb5に.5 C5なっ.5 C5た.5 Bb4ら1 | r.5 Bb4ぜ.5 Bb4ん.5 C5ぶ.5 Bb4わ.5 G4す.5 Bb4れ.5 G4る.5 | r.5 Ab4そ.5 C5お.5 Eb5いっ.5 Eb5て.5 r.5 F5き.5 Eb5み.5 | C5わ.5 r.5 F5て.5 F5お.5 Ab5は.5 F5な.5 Eb5す1 | r4 | r4",
    "白い兵隊": R8(8),
    "四十度一分": " | ".join(SG2) + " | r.5 F#5き.5 A5み.5 A5お.5 r.5 G#5つ.5 G#5れ1 | F#5て1 r1 E5い.5 E5か.5 A5な.5 A5い.5 | A5で2 r2 | r4 | r4 | r4 | "
               + " | ".join(SG2) + " | r.5 F#5あ.5 F#5せ.5 A5に1 F#5な.5 A5ら.5 G#5な.5 | A5い1 E5で1 r2 | r.5 C#5ま.5 F#5だ.5 r.5 F#5お.5 G#5わ.5 A5ら.5 G#5な.5 | F#5い1 F#5で1.5 r1.5 | r4 | r4 | "
               "A5い.5 A5か.5 A5な.5 A5い.5 A5で1.5 r.5 | A5い.5 A5か.5 A5な.5 A5い.5 A5で1.5 r.5 | F#5い.5 F#5か.5 A5な.5 A5い.5 A5で1.5 r.5 | E5い.5 E5か.5 A5な.5 A5い.5 A5で1.5 r.5 | r4 | r4 | r4 | r4",
    "汗": "r1 F#5さ1 F#5げ1 F#5な1 | F5い1 F5で2 r1 | r4 | r1 Eb5な1 Eb5が1 Eb5れ1 | D5て1 D5く2 r1 | r4 | r4 | r4",
    "平熱": "r4 | r4 | r.5 A4の.5 A4ど.5 A4が.5 r.5 G4か.5 F#4わ.5 A4い.5 | A4て1 r.5 B4め.25 A4が.25 G4さ.5 E4め.5 E4た1 | r1 F#4よ.5 G4く.5 A4ね1 r.5 C#5む.5 | B4れ.5 A4た.5 r.5 F#4き.5 F#4が.5 E4す.5 D4る1 | "
          "r.5 A4ま.25 A4く.25 A4ら.5 A4も.25 A4と.25 D5に.5 r.5 A4し.5 G4ら.5 | B4な.5 A4い.5 r.5 A4こっ.5 F#4ぷ1 r1 | r.5 D5だ.5 D5れ.5 C#5が.5 r.5 A4お.5 B4い.5 D5て.5 | r.5 E5いっ.5 E5た.5 D5ん.5 C#5だ.5 D5ろ.5 E5お1 | "
          "r.5 B4ま.5 B4ど.5 A4お.5 r.5 D5あ.5 C#5け.5 B4た.5 | A4ら.5 r.5 A4か.5 A4ぜ.5 F#4が.5 r.5 B4つ.5 B4め.5 | A4た.5 G4い1.5 r2 | r.5 E4ひ.5 E4た.5 G4い.5 G4に.5 r.5 A4ふ.5 B4れ.5 | B4た1 r.5 D5だ.5 D5れ.5 C#5か.5 B4の.5 r.5 | r.5 A4て.5 B4み.5 D5た.5 D5い2 | "
          "r4 | r.5 A4な.5 A4ん.5 F#4で.5 r.5 G4だ.5 F#4ろ.5 E4お.5 | r1.5 F#4な.5 G4い.5 F#4て.5 D4た1 | r4 | r4 | r4 | r4 | r4"}
ANN = {"三十六度九分": "r4 | r.5 D4さ.25 D4ん.25 D4じゅ.25 D4う.25 r.25 D4ろ.25 D4く.25 D4ど.5 r.25 D4く.25 D4ぶ.75 | " + R8(6), "三十七度七分": "r1 Eb4さ.25 Eb4ん.25 Eb4じゅ.25 Eb4う.25 Eb4な.25 Eb4な.25 Eb4ど.5 Eb4な.25 Eb4な.25 Eb4ぶ.5 | " + R8(7), "朝になったら": R8(5) + " | r1 C#4よ.25 C#4ん.25 C#4じゅ.25 C#4う.25 C#4ど.5 C#4い.25 C#4ち.25 C#4ぶ.5 r.5", "平熱": "r4 | r.5 D4さ.25 D4ん.25 D4じゅ.25 D4う.25 r.25 D4ろ.25 D4く.25 D4ど.5 r.25 D4ご.5 D4ぶ.5 | " + R8(22)}      # 体温計の声（1つの高さのまま）
NOTES = k.sung(SING); NA = k.sung(ANN); k.lead(NOTES)
assert {e[2] for e in NOTES if AT["さげないで"] * 4 - .01 <= e[0] < (AT["さげないで"] + 2) * 4 or (AT["さげないで"] + 8) * 4 - .01 <= e[0] < (AT["さげないで"] + 10) * 4} == {n2m("E5")}, "「さげないで」の高さが、さがっている"
# ============ 道具 ============
RG = np.random.default_rng(178)
def ch(st, b, pat, v, lo, hi, n=4, **o): k.comp(st, b, pat, v=v, lo=lo, hi=hi, n=n, **o)
def dr(st, b, v=1.0, **I): s.dr(st, b, v=v, hum=.003, **I)
def bass(st, b, pat, v=100, lo=None, gate=.9): k.bl(st, b, pat, v, gate=gate, lo=lo)
def pip(st, b, T, v=92, tr=0, d=.19, sh=(0, -7)):
    """体温計の「ピピッ」の形: 1拍に1つの高さを、16分で2回"""
    for i, x in enumerate(T.split()):
        if x == ".": continue
        for j in (0, 1): s.add(st, b * 4 + i + j * .25 + RG.normal(0, .002), d, n2m(x) + tr, v + sh[j] + (4 if i == 0 else 0) + RG.normal(0, 2))
MOT = {"Dm": ("D5", "A4", "F5", "E5"), "Faug/C#": ("C#5", "A4", "F5", "E5"), "Dm7/C": ("C5", "A4", "F5", "E5"), "Bm7b5": ("B4", "A4", "F5", "D5"), "Bbmaj7": ("Bb4", "A4", "F5", "D5"), "Gm7 A7": ("G4", "Bb4", "A4", "C#5"), "Gm7": ("G4", "Bb4", "F5", "D5"), "A7": ("A4", "C#5", "G5", "E5")}
TRI = {"Cadd9": "x-x-5-5-5-x", "Bm7": "x-x-7-7-7-x", "Am7": "x-x-5-5-5-x", "G": "x-x-5-4-3-x", "D/F#": "x-x-7-7-7-x", "Em7": "x-x-5-4-5-x", "F#m7b5": "x-x-7-5-5-x", "B7sus4": "x-x-7-4-5-x", "B7": "x-x-7-4-4-x", "Em/G": "x-x-5-4-5-x", "Em": "x-x-5-4-5-x", "C7": "x-x-8-5-5-x",
       "Fm": "x-x-6-5-6-x", "Dbadd9": "x-x-6-6-6-x", "Bbm7": "x-x-8-6-6-x", "Gm7b5": "x-x-8-6-6-x", "Eb": "x-x-8-8-8-x", "Cm7": "x-x-8-8-8-x", "Fm/Eb": "x-x-6-5-6-x"}      # 右のギター: まん中の弦の3つの音だけ（左は、根音と5度）
assert all({(GT.TU[6 - i] + int(f)) % 12 for i, f in enumerate(v_.split("-")) if f != "x"} <= set(pcs(c_)) for c_, v_ in TRI.items()), "右のギターに、和音にない音がある"
def chug(g, b, pat, root, v=112, d=.92, fifth=True):
    """低い和音の打ちこみ: 16分の型（O 強く・o ふつう・_ のばす）。root＝いちばん低い弦のフレット（ミ＝0）"""
    i = 0
    while i < 16:
        c = pat[i]; j = i + 1
        if c in "Oo":
            while j < 16 and pat[j] == "_": j += 1
            sh = TRI[k.at(b * 4 + i / 4 + .02)] if g is hr else f"{root}-{root + 2}-{root + 2}-x-x-x" if fifth else f"{root}-x-x-x-x-x"; g.strum(b * 4 + i / 4, (j - i) / 4 * d, sh, "D", v * (1.05 if c == "O" else .9) + RG.normal(0, 2), .006)
        i = j
hl, hr = (s.gtr(n, 7800 + i) for i, n in enumerate(("hl", "hr")))
def pw(b, q, d, root5, v=112):
    """和音をのばす: 5弦か6弦の根音から、根音・5度・オクターブ。root5＝高さ"""
    p = root5; sh = f"x-{p - 45}-{p - 43}-{p - 43}-x-x" if p >= 47 else f"{p - 40}-{p - 38}-{p - 38}-x-x-x"
    hl.strum(b * 4 + q, d, sh, "D", v, .008); hr.strum(b * 4 + q, d, TRI[k.at(b * 4 + q + .02)], "D", v - 2, .008)
def beepx(b): [s.add("bp", b * 4 + i + j * .25, .15, 97, 104) for i in range(4) for j in (0, 1)]
R1 = lambda c, lo=40: k.rt(c, lo)
# ============ 1. 三十六度九分（体温計が鳴る。その形のまま、くり返しの形になる。心臓と、低い音は、半音ずつさがっていく） ============
b0 = AT["三十六度九分"]
beepx(b0)
for i in range(8):
    b = b0 + i; i >= 1 and [s.add("hb", b * 4 + q, 1.0, 60, 92 - (q > 0) * 8) for q in (0, 2)]
    if i >= 2: pip("mo", b, " ".join(MOT[" ".join(k.cs(b))]), 84 + i * 2); s.add("sub", b * 4, 3.8 if i < 7 else 1.9, k.rt(k.ch(b), 26), 92); i == 7 and s.add("sub", b * 4 + 2, 1.9, k.rt(k.ch(b, 1), 26), 92); ch("dp", b, "O_______________" if i < 7 else "O_______O_______", 60, 48, 64, gate=1.0)
    if i >= 4: pip("m2", b, " ".join(MOT[" ".join(k.cs(b))]), 70, tr=12)
    if i >= 4: dr("k2", b, .82, H="x.x.x.x.x.x.x.xx" if i % 2 == 0 else "x.x.x.xxx.x.x.x.", S="........O.......")
# ============ 2. はれた名前（ゆっくりの電子ドラム。くり返しの形は、1小節おきに休む） ============
b0 = AT["はれた名前"]
for i in range(12):
    b = b0 + i; c = k.ch(b); s.add("sub", b * 4, 2.4, k.rt(c, 26), 96); i % 2 == 1 and s.add("sub", b * 4 + 2.75, 1.1, k.rt(c, 26), 84); ch("dp", b, "O_______________", 58, 48, 64, gate=1.0)
    dr("k2", b, .86, K=("O.....o.........", "O.........o.....", "O.....o.....o...", "O.........o.o...")[i % 4], S="........O.......", H=("x.x.x.x.x.x.x.x.", "x.x.x.xxx.x.x.x.", "x.x.x.x.x.x.xxxx", "x.x.x.x.x.x.x...")[i % 4]); [s.add("hb", b * 4 + q, 1.0, 60, 76) for q in (0, 2)]
    if i % 2 == 1 or i >= 8: pip("mo", b, " ".join(MOT[c]), 76 + i)
    if i >= 6: ch("gw", b, "O_______........", 56, 70, 86, n=2)
dr("k2", b0 + 11, .9, S="............o.oO")
# ============ 3. 三十七度七分（半音上がって、13速くなる。まっすぐ踏む太鼓。和音が、拍のうらで、熱っぽくふくらむ） ============
b0 = AT["三十七度七分"]
beepx(b0); PM = {"Ebm": "Eb5 Bb4 Gb5 F5", "Ebm/Db": "Db5 Bb4 Gb5 F5", "Bmaj7": "B4 Bb4 Gb5 Eb5", "Bb7sus4 Bb7": "Bb4 Eb5 F5 D5", "Abm7": "B4 Ab4 Gb5 Eb5", "Ebm/Gb": "Bb4 Gb4 Eb5 Db5", "Fm7b5": "B4 Ab4 F5 Eb5", "B7": "B4 F#4 A4 Eb5"}
for i in range(8):
    b = b0 + i; dr("k1", b, .74 + i * .03, K="O...O...O...O..." if i < 7 else "O...O...O.O.OOOO", S="................" if i < 4 else "....O.......O..." if i < 7 else "....O...O.O.OOOO", H="..x...x...x...x." if i < 4 else "x.x.x.x.x.x.x.x."); pip("mo", b, PM[" ".join(k.cs(b))], 84 + i * 2); i >= 4 and pip("m2", b, PM[" ".join(k.cs(b))], 72 + i, tr=12)
    bass("bs", b, "..r-..r-..r-..r-" if i < 4 else "r-r-r-r-r-r-r-r-", 88 + i * 2, gate=.8); s.add("sub", b * 4, 3.8, k.rt(k.ch(b), 26), 84); ch("li", b, "O_______________" if len(k.cs(b)) == 1 else "O_______O_______", 58 + i * 3, 55, 72, gate=1.0)
# ============ 4. さげないで（声は、ずっとミ。和音だけが、さがっていく） ============
b0 = AT["さげないで"]
beepx(b0); RT = {"Cadd9": 48, "Bm7": 47, "Am7": 45, "G": 43, "D/F#": 50, "Em7": 40, "F#m7b5": 42, "B7sus4": 47, "B7": 47, "Em/G": 43, "Em": 40, "C7": 48}
KP = ("O.....o.O.o.....", "O.....o.O.......", "O..o....O.o..o..", "O.o...o.O...o.o."); SP = ("....O.......O...", "....O.......O..o", "....O.......O...", "....O..o....O.oo")
for i in range(16):
    b = b0 + i; cs = k.cs(b); e = i % 4; q = i % 8
    if i not in (6, 7, 14, 15):
        for j, c in enumerate(cs): L = 4 / len(cs); pw(b, j * L, .40 if q < 2 else L * .97, RT[c], 112); q < 2 and pw(b, 1.5, 2.4, RT[c], 108)      # 「さげないで」の「さ」の所は、全員が手を止める
    dr("k1", b, 1.0, K=KP[e], S=SP[e], H="....x.x.x.x.x.x." if q < 2 else "x.x.x.x.x.x.x.x." if q < 6 else "x...x...x...x..."); ch("ss", b, "O_....O_O__O__O_" if q < 2 else "O__O__O_O__O__O_", 92, 57, 74, gate=.8); ch("li", b, "O_______________" if len(cs) == 1 else "O_______O_______", 72, 55, 72, gate=1.0)
    bass("bs", b, ("r--r--r-r--r--r-", "r--r--r-r-r-r-i-")[i % 2], 104); bass("sub", b, "r--r--r-r--r--r-", 90, 26)
    if q >= 2 and i not in (14, 15): pip("mo", b, {"Am7": "A4 E4 G4 C5", "G D/F#": "G4 D4 F#4 A4", "Em7": "E4 B4 G4 D5", "F#m7b5": "A4 E4 C5 F#4", "B7sus4": "B4 E5 F#5 A5", "B7": "B4 D#5 F#5 A5", "Em/G": "G4 E4 B4 D5"}[" ".join(cs)], 90)
for q, c in ((0, "C1"), (16, "C2"), (32, "C1"), (48, "C2")): s.hit("k1", b0 * 4 + q, c, 112)
for i in (6, 7): b = b0 + i; [(chug(g, b, "O.O_....O.O_....", 7, 112 - n_ * 2, fifth=True)) for n_, g in enumerate((hl, hr))]; pip("m2", b, "B5 E6 F#6 A6" if i == 6 else "B5 D#6 F#6 A6", 84)      # 「ピピッ」を、ギターも、いっしょに
for i in (14, 15): b = b0 + i; [(chug(g, b, "O.O_....O.O_...." if i == 14 else "O.O_O.O_O.O_O.O_", 0 if i == 14 else 8, 114 - n_ * 2)) for n_, g in enumerate((hl, hr))]
dr("k1", b0 + 15, 1.0, S="........O.o.OoOO", T1="..........o.....", T4="..............O.")
# ============ 5. 三十九度三分（熱で、ものが二重に見える。こわれた太鼓が、駆けまわる。ギターと電子音が「ピピッ」を打つ） ============
b0 = AT["三十九度三分"]
beepx(b0); FR = {"Fm": 1, "Dbadd9": 9, "Bbm7": 6, "C7": 8, "Gm7b5": 3, "Eb": 11, "Cm7": 8, "Fm/Eb": 11}; DM = ("F5 C5 Ab5 G5", "F5 C5 Ab5 Eb5", "F5 Db5 Ab5 Bb5", "E5 C5 G5 Bb5", "F5 C5 Ab5 C6", "Ab5 F5 C5 Eb5", "Db5 F5 G5 Bb5", "E5 G5 Bb5 C6")
DK_ = (("O.........O.....", "....O.......O..."), ("O.O.......O.....", "....O..o.o..O..."), ("O.........O...O.", "....O.......O..o"), ("O.O.......O.....", "....O..o.o.oO.OO"))
def brk(b, i, v=1.0): K_, S_ = DK_[i % 4]; dr("k1", b, v, K=K_, S=S_, H="x.x.x.x.x.x.x.x."); dr("k1", b, v * .62, S=(".......-.-......", "..-.......-..-..", ".......-.-....-.", "..-....-........")[i % 4])      # 弱いスネアを、すき間に
HK = (("F4,Ab4,C5,F5", "Ab4,C5,F5,Ab5"), ("F4,Ab4,Db5,F5", "Ab4,Db5,F5,C6"), ("F4,Bb4,Db5,F5", "Ab4,Db5,F5,Bb5"), ("G4,Bb4,E5,G5", "Bb4,E5,G5,C6"), ("Ab4,C5,F5,Ab5", "C5,F5,Ab5,C6"), ("Ab4,Db5,F5,Ab5", "Ab4,Db5,F5,Bb5"), ("Bb4,Db5,G5,Bb5", "Bb4,Db5,F5,Ab5"), ("G4,C5,E5,G5", "Bb4,E5,G5,Bb5"))      # 「ピッ・ピッ・ジャーン」: 速い所では、体温計の形を、8分2つにのばす。いちばん上の音が旋律
for i in range(8):
    b = b0 + i; c = k.ch(b); K_ = ("O.O.......O.....", "O.O.......O...O.", "O.O.......O.....", "O.O...O...O.O...")[i % 4]; S_ = ("....O.......O...", "....O..-..-.O..-", "....O.......O...", "....O..o..o.O.oO")[i % 4]; dr("k1", b, 1.0, K=K_, S=S_, H="..x.x.x.x.x.x.x."); dr("k1", b, .62, S=(".......-.-......", "..............-.", ".......-.-....-.", "................")[i % 4])
    A_, Z_ = HK[i]; L_ = 2.9 if i != 7 else 1.0; s.mel("ss", b, f"{A_}:.5 {A_}:.5 {Z_}:{L_} r:{3 - L_:g}" if L_ < 3 else "", v=100, gate=.82, metric=False)
    for n_, g in enumerate((hl, hr)): chug(g, b, "O.O.O___________" if i != 7 else "O.O.O___........", FR[c], 112 - n_ * 2, fifth=c != "Gm7b5")
    ch("li", b, "....O___________" if i != 7 else "....O___........", 78, 56, 73, gate=1.0)
    i % 2 == 1 and pip("mo", b, ". . " + " ".join(DM[i].split()[2:]), 84); i % 2 == 1 and pip("m2", b, ". . " + " ".join(DM[i].split()[2:]), 74, tr=0 if i == 7 else 12)
    bass("rb", b, "r-r-r-------r-r-" if i != 7 else "r-r-r---........", 104); bass("sub", b, "r-r-r-------r-r-" if i != 7 else "r-r-r---........", 94, 26)
for q, c in ((0, "C1"), (16, "C2")): s.hit("k1", b0 * 4 + q, c, 116)
dr("k1", b0 + 7, 1.0, S="........O.O.OOOO")
# ============ 6. あがれ（もっと上がれ、夢に着くまで） ============
b0 = AT["あがれ"]
RF = {"Dbadd9": 49, "Eb": 51, "Fm": 41, "Cm7": 48, "Fm/Eb": 51}
for i in range(12):
    b = b0 + i; c = k.ch(b); last = i >= 9
    if i < 10: brk(b, i); pw(b, 0, 1.45, RF[c], 112); pw(b, 1.5, 2.4, RF[c], 108); bass("rb", b, "r-------r---r-r-", 104); bass("sub", b, "r-------r---r-r-", 94, 26); ch("ss", b, "O__O__O_O__O__O_", 94, 58, 75, gate=.8); ch("li", b, "O_______________", 74, 56, 73, gate=1.0); i in (5, 9) and pip("mo", b, "G5 Eb5 Bb5 G5", 98); i in (5, 9) and pip("m2", b, "G5 Eb5 Bb5 G5", 84, tr=12)
for q, c in ((0, "C1"), (8, "C2"), (24, "C1"), (32, "C2")): s.hit("k1", b0 * 4 + q, c, 114)
b = b0 + 10      # 熱の、いちばん上。全員が「ピピッ」だけを打って、とぎれる
for i, T in enumerate(("F5 F5 Ab5 Ab5", "C6 C6 . .")):
    pip("mo", b + i, T, 104); pip("m2", b + i, T, 90, tr=12 if i == 0 else 0); [chug(g, b + i, "O.O_O.O_O.O_O.O_" if i == 0 else "O.O_O.O_........", 1, 114 - n_ * 2) for n_, g in enumerate((hl, hr))]; pt = "O.O.O.O.O.O.O.O." if i == 0 else "O.O.O.O........."; dr("k1", b + i, 1.0, K=pt, S=pt); bass("rb", b + i, "r-r-r-r-r-r-r-r-" if i == 0 else "r-r-r-r-........", 106)
# ============ 7. つめたい手（夢の中。速さが半分になる。太鼓はない。ひびきの長いピアノと、うすい和音） ============
b0 = AT["つめたい手"]
for i in range(8):
    b = b0 + i; ch("pad", b, "O_______________", 66, 56, 72, gate=1.02); ch("sn", b, ("O_______........", "O___....O___....")[i % 2], 74, 51, 68, gate=1.2); s.add("sub", b * 4, 3.8, k.rt(k.ch(b), 26), 74); [s.add("hb", b * 4 + q, 1.0, 58, 70) for q in (0, 2)]
for b, T in ((2, "r:2.5 Eb6:.5 C6:1"), (3, "Ab5:2 r:2"), (7, "r:1 C6:.5 Eb6:.5 Ab5:2")): s.mel("gw", b0 + b, T, v=76); s.mel("sn", b0 + b, T, v=62, tr=-12)
# ============ 8. 朝になったら（きみが、手をはなす。心臓だけが残って、体温計が、また鳴る） ============
b0 = AT["朝になったら"]
for i in range(4): b = b0 + i; ch("pad", b, "O_______________", 64, 56, 72, gate=1.02); ch("sn", b, ("O_______........", "O___....O___....")[i % 2], 72, 51, 68, gate=1.2); s.add("sub", b * 4, 3.8, k.rt(k.ch(b), 26), 72)
s.mel("gw", b0 + 3, "r:2 Ab5:.5 F5:.5 Eb5:1", v=72); [s.add("hb", b0 * 4 + q, 1.0, 58 if q < 16 else 60, 70 + q) for q in range(0, 24, 2)]
ch("pad", b0 + 4, "O_______________", 58, 56, 72, gate=1.0); [s.add("bp", (b0 + 5) * 4 + i / 2 + j * .125, .15, 98, 106) for i in range(8) for j in (0, 1)]; dr("k1", b0 + 5, .9, S="............oOOO", T4="..........o.....")
# ============ 9. 白い兵隊（からだの中の兵隊が、行進してくる。ギターが「ピッ・ピッ・ジャーン」を打つ。電子音は、休み） ============
def _gmd(f):
    m = mido.MidiFile(os.environ.get("GMD", "/tmp/vp25/gmd/groove") + "/" + f); o = []
    for tr in m.tracks:
        q = 0
        for x in tr:
            q += x.time
            if x.type == "note_on" and x.velocity > 0 and x.note in (38, 40): o.append((q / m.ticks_per_beat, x.velocity))
    return sorted(o)
MARCH = _gmd("drummer5/session2/22_latin-brazilian-frevo_133_beat_4-4.mid")      # 行進の小太鼓（本物の演奏・Groove MIDI Dataset・CC BY 4.0）
def march(b, src, v): [s.hit("k1", b * 4 + q - src * 4, "S", float(np.clip(w * v, 12, 120))) for q, w in MARCH if -.1 <= q - src * 4 < 3.9]
b0 = AT["白い兵隊"]; FR |= {"F#m": 2, "D": 10, "Bm7": 7, "C#7": 9, "G#m7b5": 4}
TRI |= {"F#m": "x-x-7-6-7-x", "D": "x-x-7-7-7-x", "Dadd9": "x-x-7-7-7-x", "Bm7": "x-x-4-4-3-x", "C#7": "x-x-6-6-6-x", "C#7sus4": "x-x-6-6-7-x", "G#m7b5": "x-x-6-7-7-x", "C#m7": "x-x-6-6-5-x", "A": "x-x-7-6-5-x", "A/C#": "x-x-7-6-5-x", "E/G#": "x-x-6-4-5-x", "F#m7": "x-x-7-6-7-x"}
assert all({(GT.TU[6 - i] + int(f)) % 12 for i, f in enumerate(v_.split("-")) if f != "x"} <= set(pcs(c_)) for c_, v_ in TRI.items()), "右のギターに、和音にない音がある"
for i in range(8):
    b = b0 + i; c = k.ch(b); march(b, 8 + i, .66 + i * .02); dr("k1", b, 1.0, K="O...O...O...O..." if i % 4 != 3 else "O...O...O.O.O.O.", S="....O.......O..." if i % 4 != 3 else "....O...O.O.OOOO")
    for n_, g in enumerate((hl, hr)): chug(g, b, ("O.O.O_____O.O_..", "O.O.O___O___O_..", "O.O.O_____O.O_..", "O.O.O_O_O_O_O_O_")[i % 4], FR[c], 114 - n_ * 2, fifth=c != "G#m7b5")
    bass("bs", b, ("r-r-r-----r-r-..", "r-r-r---r---r-..", "r-r-r-----r-r-..", "r-r-r-r-r-r-r-r-")[i % 4], 106); bass("sub", b, "r-r-r-----r-r-..", 92, 26); ch("li", b, "....O___________", 70, 57, 74, gate=1.0)
for q, c in ((0, "C1"), (16, "C2")): s.hit("k1", b0 * 4 + q, c, 114)
# ============ 10. 四十度一分（いちばん速い。「さげないで」→「いかないで」） ============
b0 = AT["四十度一分"]
RT |= {"Dadd9": 50, "C#m7": 49, "A": 45, "E/G#": 52, "F#m7": 42, "G#m7b5": 44, "C#7sus4": 49, "C#7": 49, "A/C#": 45, "D": 50, "F#m": 42}
M3 = {"Bm7": "B4 F#4 A4 D5", "A E/G#": "A4 E4 G#4 B4", "F#m7": "F#4 C#5 A4 E5", "G#m7b5": "B4 F#4 D5 G#4", "C#7sus4": "C#5 F#5 G#5 B5", "C#7": "C#5 F5 G#5 B5"}
for i in range(24):
    b = b0 + i; cs = k.cs(b); q = i % 8; last = i >= 16
    if last and i < 20: pw(b, 0, 2.9, RT[cs[0]], 114); pw(b, 3.0, .9, RT[cs[0]], 108)
    elif q in (6, 7) or i in (22, 23): [chug(g, b, "O.O_....O.O_...." if i != 23 else "O.O.O.O.O.O.O.O.", 4 if i == 22 else 9, 114 - n_ * 2, fifth=i != 22) for n_, g in enumerate((hl, hr))]
    else:
        for j, c in enumerate(cs): L = 4 / len(cs); pw(b, j * L, .40 if q < 2 and not last else L * .97, RT[c], 112); q < 2 and not last and pw(b, 1.5, 2.4, RT[c], 110)
    K_ = "O.....O.O.....O." if q < 2 and not last else ("O.O...O.O.O...O.", "O.O...O.O.....O.")[i % 2] if not last else "O.O.O.O.O.O.O.O."; S_ = "....O.......O..." if q != 7 else "....O...o.o.OoOO"
    dr("k1", b, 1.0, K=K_, S=S_, H="....x...x...x..." if q < 2 and not last else "x...x...x...x..." if not last else "................", RD="................" if not last else "O...O...O...O..."); ch("ss", b, "O_....O_O__O__O_" if q < 2 and not last else "O__O__O_O__O__O_", 94, 57, 75, gate=.8); ch("li", b, "O_______________" if len(cs) == 1 else "O_______O_______", 74, 55, 73, gate=1.0)
    bass("bs", b, ("r--r--r-r--r--r-", "r--r--r-r-r-r-i-")[i % 2], 106); bass("sub", b, "r--r--r-r--r--r-", 92, 26)
    if q in (4, 5, 6, 7) and i < 16: pip("mo", b, M3[" ".join(cs)], 92, tr=12 if q < 6 else 0); q >= 6 and pip("m2", b, M3[" ".join(cs)], 84, tr=12)
for q in (0, 16, 32, 48, 64, 72, 80): s.hit("k1", b0 * 4 + q, "C1" if (q // 16) % 2 == 0 else "C2", 112)
march(b0 + 20, 20, .7); march(b0 + 21, 21, .8); march(b0 + 22, 22, .9)
# ============ 11. 汗（速さも、高さも、落ちていく。1小節ごとに、だれかが止まる） ============
b0 = AT["汗"]
FL = {"F#m": 2, "Fm": 1, "Em": 0}; MF = {"F#m": "F#5 C#5 A5 G#5", "Fm": "F5 C5 Ab5 G5", "Em": "E5 B4 G5 F#5", "Ebm": "Eb5 Bb4 Gb5 F5", "Dm": "D5 A4 F5 E5", "D": "D5 A4 F#5 E5"}
for i in range(8):
    b = b0 + i; c = k.ch(b)
    if i < 2: hl.strum(b * 4, 3.9, f"{FL[c]}-{FL[c] + 2}-{FL[c] + 2}-x-x-x", "D", 108 - i * 10, .012); hr.strum(b * 4, 3.9, "x-x-7-6-7-x" if i == 0 else "x-x-6-5-6-x", "D", 104 - i * 10, .012); dr("k1", b, 1.0 - i * .2, K="O.......O.......", S="....O.......O...", RD="O...O...O...O...")
    elif i == 2: hl.strum(b * 4, 3.9, "0-2-2-x-x-x", "D", 82, .02); dr("k1", b, .7, K="O...............", S="........O.......")
    if i < 5: s.add("sub", b * 4, 3.9, k.rt(c, 26), 96 - i * 6); pip("mo", b, MF[c], 92 - i * 6, tr=0)
    elif i == 5: pip("mo", b, "D5 A4 . .", 62)
    ch("pad", b, "O_______________", 74 - i * 3, 55, 71, gate=1.02); [s.add("hb", b * 4 + q, 1.0, 60 - min(4, i // 2), 88 - i * 4) for q in (0, 2)]
s.hit("k1", b0 * 4, "C1", 114)
# ============ 12. 平熱（1番と同じ旋律。明るい和音。くり返しの形は、3つめの1拍だけ、ぬけている） ============
b0 = AT["平熱"]
MO = {"D": "D5 A4 . E5", "A/C#": "C#5 A4 . E5", "Bm7": "B4 A4 . D5", "Gadd9": "B4 A4 . D5", "D/F#": "F#4 A4 . D5", "G": "G4 B4 . D5", "A7sus4": "A4 D5 . E5", "Em7": "G4 B4 . D5"}
[s.add("bp", b0 * 4 + i + j * .25, .15, 97, 96) for i in range(4) for j in (0, 1)]
for i in range(24):
    b = b0 + i; c = k.ch(b)
    if 2 <= i < 19: pip("mo", b, MO[c], 78 if i < 16 else 70); ch("dp", b, "O_______________", 54, 49, 64, gate=1.0); s.add("sub", b * 4, 2.6 if i < 16 else 3.8, k.rt(c, 26), 86 if i < 16 else 74)
    if 2 <= i < 16: dr("k2", b, .74, K=("O.....o.........", "O.........o.....")[i % 2], S="........O.......", H=("x...x...x...x...", "x...x...x...x.x.")[i % 2])
    if 8 <= i < 16: ch("sn", b, "O_______........", 60, 54, 71, gate=1.1)
pip("mo", b0 + 19, "D5 A4 . .", 62); pip("mo", b0 + 20, "D5 . . .", 56); s.mel("sn", b0 + 20, "r:2 F#5:2", v=54); ch("sn", b0 + 21, "O_______________", 52, 54, 71, gate=1.2)
# ============ 調声 ============
def tune(x):
    q = UNW(x["bar"] * 4 + x["pos"]); n, _ = k.where(q); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]
    if n in ("さげないで", "あがれ", "四十度一分"): return ("!" if x["head"] or L >= .9 else "") + ("/" if up and x["midi"] >= x["prev"] + 3 and L >= .8 else "") + ("~" if L >= 1.4 else "")
    return ("?" if L <= .3 and not x["head"] else "") + ("~" if L >= 1.4 else "")
VX = k.vox(); VX.N["voc"] = NOTES; VX.N["ann"] = NA; PCS = lambda b, d=0: pcs(k.at(b))
CN = [e for e in NOTES if AT["さげないで"] * 4 - .1 <= e[0] < FIN("さげないで") or AT["あがれ"] * 4 - .1 <= e[0] < FIN("あがれ") or AT["四十度一分"] * 4 - .1 <= e[0] < FIN("四十度一分")]; VX.N["dbl1"] = CN; VX.N["dbl2"] = CN; VX.N["voc2"] = sorted(VX.under(NOTES, PCS, (AT["さげないで"] + 8) * 4 - .1, FIN("さげないで")) + VX.under(NOTES, PCS, AT["あがれ"] * 4 - .1, FIN("あがれ")) + VX.under(NOTES, PCS, AT["四十度一分"] * 4 - .1, FIN("四十度一分")))
def sing(only=()):
    W = lambda n: not only or n in only; DY = sorted([VX.w(b), v] for b, v in k.dyn({"はれた名前": (-.3, -.12), "三十七度七分": (-.08, .16), "さげないで": (.2, .3), "あがれ": (.32, .38), "つめたい手": (-.36, -.3), "朝になったら": (-.34, -.38), "四十度一分": (.32, .42), "汗": (.1, -.3), "平熱": (-.3, -.42)})); CL = dict(hCons=2.0, zCons=2.4, sCons=1.7, consMain=1, burst=1.1)
    if W("voc"): VX.sing("voc", NOTES, "whisper", tune, {"verse": 7, "pre": 9, "chorus": 12, "bridge": 7}, DY, more=dict(human=.18) | CL); VX.resib("voc")
    if W("ann"): VX.sing("ann", NA, "whisper", lambda x: "", {}, [], human=0.0, more=dict(consonant=1.2) | CL)
    if W("dbl1"): VX.sing("dbl1", CN, "whisper", tune, {"chorus": 9}, [], human=.42, more=SV_(.4, .985) | dict(zCons=1.2))
    if W("dbl2"): VX.sing("dbl2", CN, "whisper", tune, {"chorus": 9}, [], human=.42, more=SV_(.4, 1.02) | dict(zCons=1.2))
    if W("voc2"): VX.sing("voc2", VX.N["voc2"], "whisper", lambda x: "", {"chorus": 8}, [], human=.3, more=SV_(.4, .97) | dict(zCons=1.2))
k.melodize(NOTES)
# ============ 混ぜる ============
LOUD = {"三十六度九分": -16.5, "はれた名前": -15.4, "三十七度七分": -13.2, "さげないで": -11.0, "三十九度三分": -10.8, "あがれ": -10.6, "つめたい手": -17.5, "朝になったら": -18.5, "白い兵隊": -11, "四十度一分": -10.5, "汗": -15.5, "平熱": -17}
KTGT = [-3, 0, -2.2, -4, -4.6, -5.4, -6.6, -9.5, -14.5]; TOP = 0.0; MONO = 130; KICKS = ("k1", "k2"); BASSES = ("bs", "rb", "sub"); LEADS = {"三十六度九分": ["mo"], "三十九度三分": ["mo"], "*": []}; SKIP = ("mel", "bp", "hb"); FADE = 1.6; RAMP = .02; LUFS = -13.5; DESC = "仮（重音テトの、熱が上がるほど速くなるロック。くり返しの形は、体温計のピピッ）"
def cfg(vocal=True):
    d, H = D_, H_; vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}
    return {"k1": d(lv=-17.2, eq=[("pk", 380, -2, 1)], tr=(2, 0), peak=13, rm=-20, pl=-25), "k2": d(lv=-19.5, tr=(2, 0), peak=14, rm=-26, pl=-25), "k3": d(lv=-24, eq=[H(160)], tr=(1, -1), rm=-26), "hb": d(lv=-22, eq=[H(34)], rm=-28), "sub": d(lv=-21, eq=[H(25), ("lpf", 900)], duck=2), "bs": d(lv=-19, eq=[H(40), ("pk", 260, -1.5, 1)], w=.7, lo=150, comp=(3, 2.3, 16, 140), peak=12, duck=2), "rb": d(lv=-19.5, eq=[H(45), ("pk", 260, -1.5, 1)], w=.8, lo=150, duck=2.5),
        "mo": d(lv=-19, eq=[H(240), ("pk", 3400, -1.5, 1), ("hs", 9000, -2)], w=1.05, pan=-.1, duck=.6, pl=-18, hl=-20, au={"はれた名前": -3, "三十七度七分": -1.5, "さげないで": -1.5}, **vk(2500, 3)), "m2": d(lv=-24, eq=[H(400), ("hs", 9000, -2)], w=1.1, pan=.2, pl=-16, hl=-16, **vk(2500, 2)),
        "ss": d(lv=-22.5, eq=[H(200), ("pk", 400, -2, 1), ("hs", 9000, -1)], w=1.2, duck=2, pl=-22, hl=-25, au={"三十九度三分": 3}, **vk(2400, 4)), "li": d(lv=-24, eq=[H(220), ("pk", 400, -2, 1)], w=1.25, duck=1.5, pl=-18, hl=-18, au={"三十九度三分": 4}, **vk(2200, 3)), "dp": d(lv=-23, eq=[H(80), ("pk", 250, -2, 1)], w=1.15, pl=-19, hl=-18, **vk(1500, 2)), "pad": d(lv=-21, eq=[H(160), ("pk", 350, -2, 1)], w=1.2, pl=-16, hl=-14, **vk(1800, 2)),
        "sn": d(lv=-19, eq=[H(100), ("pk", 300, -2, 1)], w=1.15, pl=-14, hl=-13, **vk(2200, 2)), "gw": d(lv=-25, eq=[H(400), ("hs", 7000, -3)], w=1.2, pl=-13, hl=-11), "bp": d(lv=-27, pan=.35, rm=-26, au={"三十九度三分": 2}),
        "hl": d(lv=-20.5, eq=[H(80), ("pk", 270, -2, 1), ("pk", 1800, 1.5, .8), ("pk", 3400, -1, 1), ("hs", 9000, -1.5)], pan=-.88, rm=-23, pl=-25, hl=-28, **vk(2500, 4)), "hr": d(lv=-20.5, eq=[H(80), ("pk", 270, -2, 1), ("pk", 1800, 1.5, .8), ("pk", 3400, -1, 1), ("hs", 9000, -1.5)], pan=.88, rm=-23, pl=-25, hl=-28, au={"三十九度三分": 2}, **vk(2500, 4)), "_verbduck": dict(pl=1.5, hl=1.5, rm=.5)} | ({} if vocal else {"mel": d(lv=-18)})
VOX = dict(vx=VX, main="voc", duo=[("ann", 2, .4, 0), ("dbl1", -12.5, -.85, .2), ("dbl2", -12.5, .85, .2)], deq={"ann": [("hpf", 500), ("lpf", 3800), ("pk", 1600, 4, .8)]}, hold=2.0, bright=0, air=-19, back=[("voc2", 8.5, .75)], target={"*": 2.4, "はれた名前": 2.8, "三十七度七分": 2.2, "さげないで": 2.6, "あがれ": 2.4, "つめたい手": 4.0, "朝になったら": 4.2, "四十度一分": 2.4, "汗": 3.4, "平熱": 3.6}, plate={"*": -18, "さげないで": -19, "あがれ": -20, "つめたい手": -14, "朝になったら": -14, "四十度一分": -20, "汗": -15, "平熱": -19}, hall={"*": -24, "さげないで": -25, "あがれ": -27, "つめたい手": -15, "朝になったら": -15, "四十度一分": -27, "汗": -17, "平熱": -26})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
songrun.main(globals())
