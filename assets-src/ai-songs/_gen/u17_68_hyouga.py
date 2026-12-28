#!/usr/bin/env python3
# U17-68「氷河」（仮）— 重音テト（クリア）の、ピアノではじまる大きなバラード。96・変ホ長調 → ニ長調 → 変ニ長調 → ハ長調（ずっと下りていく）。115小節・約4分50秒。
# 2026-12-28 人間「とりあえず、明日の深夜2時まてひたすら曲作って。」（題材・ジャンル・歌詞は、こちらで決めた）。「もっとドラマティックな歌にして欲しい」（12-26）に合わせた物語
# 物語: 「夕方には 帰るからね」と言って、あなたは白い山にのぼり、帰らなかった。学者が地図を指でなぞる。氷は川だ、流れている。ふもとに着くのは、五十年さき。
#   わたしは待つ。となりの子が嫁に行き、あなたの母を見おくり、学者もねむる。五十年めの春の朝、氷が鳴る。氷の中のあなたは二十三のまま、胸の花はまだ青い。わたしは七十三になる。
#   しわだらけの手で、あなたの頬をつつむ。おかえり。長い、長い夕方でした。ごはんが、できていますよ。
#   （氷河に落ちた人が、何十年もたって、ふもとで見つかることは、本当にある。長く待った人の話も、昔からある。歌詞・旋律・場面は、すべて新しく書いた）
# この曲だけのもの:
#   ① 氷河が下りるのと同じに、曲の調が、章ごとに半音ずつ下りる（変ホ → ニ → 変ニ → ハ）。ふつうの曲は、最後に上がる。この曲は、下りて、家（ハ長調）に着く。それでも、旋律のいちばん高い音は、最後がいちばん高い
#   ② 高い光の音が、1小節に16分1つずつ、早くなる（氷は、1日に指の幅だけ動く）。115小節かけて動いて、最後の和音で、はじめて1拍めに着く
#   ③ Aメロの低い音は、ずっと1つ（氷は、動かないように見える）
#   ④ 出だしの約束の節（夕方には 帰るからね）は、伴奏なしの声だけ。最後に、同じ節が、3つ低い調で帰ってくる
# 使わないもの: オーケストラの楽器・クラップ・上がっていく効果音・やまびこ・歌をなぞるリード・ギターのビブラート・ジャズの弾き方
# 使い方: python3 u17_68_hyouga.py sing [voc・dbl1・dbl2・voc2・voc3] | render [パート…] | mix 出力.flac [bgm] | scenes 曲.flac | loo 場面 | clash | json 出力.json
from pk_lib import *
TITLE = "氷河（仮）"; BPM = 96
SC = [("約束", 6), ("坂", 8), ("学者の地図", 8), ("五十年", 14), ("雪の年", 4), ("十年二十年", 8), ("鏡", 8), ("近づく", 10), ("氷が鳴る", 13), ("おかえり", 8), ("長い夕方", 14), ("あふれる", 6), ("日が沈む", 8)]
KIND = {"約束": "intro", "坂": "verse", "学者の地図": "pre", "五十年": "chorus", "雪の年": "solo", "十年二十年": "verse", "鏡": "pre", "近づく": "chorus", "氷が鳴る": "bridge", "おかえり": "bridge", "長い夕方": "chorus", "あふれる": "solo", "日が沈む": "outro"}
k = Kit(BPM, SC, KIND, "/tmp/song68", seed=68, tail=6.0); s = k.s; AT, LEN, CH, FIN, z = k.AT, k.LEN, k.CH, k.FIN, k.z
for n, p in dict(kt=16, k2=20, pc=21, bs=23, b2=29, sub=36, pno=64, ps=63, kb=70, pad=85, air=84, cho=86, og=76, af=56, ac=55, lc=138, am=53, wl=45, wr=135, ld=48, gn=101, bell=83, ice=81, met=104, imp=103, mel=88).items(): s.use(n, p)
s.use("ice", 81, opt=dict(echo=0))
k.chords({"約束": "Ebadd9|Ebadd9|Ebadd9|Abmaj7/Eb|Bb7sus4/Eb|Ebadd9", "坂": "Ebadd9|Abmaj7/Eb|Bb7sus4/Eb|Eb6|Ebmaj7|Fm7/Eb|Ebadd9|Bb7sus4/Eb", "学者の地図": "Cm7|Cm7/Bb|Abmaj7|G7sus4 G7|Cm7|F9|Abmaj7|Bb7sus4 Bb7",
          "五十年": "Abmaj9|Eb/G|Bmaj7|Bb7sus4 Bb7|Gm7|Cm9|Fm9|Abm6|Eb/Bb|Abmaj9|Abmaj9 F9/A|Bb7sus4|Ebadd9|Ebadd9", "雪の年": "Ebadd9|Ebmaj7|A7sus4|A7b9", "十年二十年": "Dadd9|Gmaj7/D|A7sus4/D|D6|Dmaj7|Em7/D|Dadd9|A7sus4/D", "鏡": "Bm7|Bm7/A|Gmaj7|F#7sus4 F#7|Bm7|E9|Gmaj7|A7sus4",
          "近づく": "Gmaj9|D/F#|Bbmaj7|A7sus4 A7|F#m7|Bm9|Em9|Gm6|D/A|Ab7sus4", "氷が鳴る": "Bbm9|Bbm9|Gbmaj7|Gbmaj7|Ebm9|Ebm9|Ab7sus4|Ab7sus4|Dbmaj7|Dbmaj7|G7sus4|G7sus4|Cadd9", "おかえり": "Cadd9|Fmaj7/C|G7sus4/C|Am7|Am7|Fm6/C|C/G|G7sus4 G7",
          "長い夕方": "Fadd9|C/E|Abmaj7|G7sus4 G7|Em7|Am9|Dm9|Fm6|C/G|Fmaj9|D9/F#|G7sus4|Cadd9|Cadd9", "あふれる": "Fmaj9|C/E|Abmaj7|Bbadd9|Cadd9|Cadd9", "日が沈む": "Cadd9|Cadd9|Fmaj7/C|Cadd9|G7sus4/C|G7sus4/C|Cadd9|Cadd9"})
# ============ 歌（「~」＝前の小節の音をのばす。助詞の は・へ は わ・え） ============
SING = {
    "約束": "r.5 G4ゆ.5 G4う.5 Ab4が.5 Bb4た1 Bb4に.5 G4わ.5 | r.5 C5か.5 C5え.5 Bb4る.5 G4か.5 F4ら.5 G4ね1 | r4 | r4 | r4 | r4",
    "坂": "Bb4わ.5 Bb4ら.5 Bb4い.5 C5な.5 Bb4が.5 G4ら1 r.5 | r.5 Ab4さ.5 Bb4か.5 C5を1 Bb4の.5 G4ぼ.5 F4る.5 | ~1 r.5 F4し.5 G4ろ.5 Ab4い.5 Bb4や.5 D5ま.5 | C5が1 r.5 Bb4あ.5 Bb4な.5 C5た.5 Bb4を1 | G4の.5 G4む1.5 r1 G4ま.5 Bb4ど.5 | C5の.5 C5あ.5 Eb5か1 D5り.5 C5と.5 Bb4も.5 C5し.5 | "
         "Bb4た.5 G4ま.5 G4ま1 r.5 Eb4よ.5 F4る.5 G4が.5 | Bb4き.5 Bb4て.5 Ab4も.5 r.5 G4だ.5 F4れ.5 Eb4も.5 F4こ.5",
    "学者の地図": "G4な.5 G4い1 r.5 C5が.5 C5く.5 D5しゃ.5 Eb5わ.5 | r.5 D5ち.5 D5ず.5 C5を.5 Bb4ゆ.5 Bb4び.5 C5で1 | Ab4な.5 G4ぞ.5 Ab4り1 r.5 C5こ.5 C5お.5 C5り.5 | D5わ1 r.5 D5か.5 F5わ.5 D5だ1 r.5 | r.5 Eb5な.5 Eb5が.5 D5れ.5 C5て.5 D5い.5 Eb5る1 | r1 C5ふ.5 C5も.5 D5と.5 Eb5に1 C5つ.5 | "
           "Eb5く.5 Eb5の.5 C5わ1 r.5 Eb5ご.5 Eb5じゅ.5 F5う.5 | G5ね1 F5ん.5 r.5 D5さ.5 F5き1 Bb4な.5",
    "五十年": "G5が1 F5れ.5 Eb5て.5 r.5 Bb4な.5 F5が1 | Eb5れ.5 Bb4て1 r.5 C5こ.5 D5お.5 Eb5り.5 F5の.5 | Eb5か1 Eb5わ.5 Bb4よ1 r.5 Bb4い.5 Bb4ち.5 | Eb5に.5 Eb5ち.5 F5ゆ.5 Eb5び.5 r.5 Bb4ひ.5 C5と.5 D5つ.5 | F5の.5 D5は.5 D5ば.5 Bb4で1 r.5 Bb4わ.5 C5た.5 | Eb5し.5 Eb5の.5 G5か1 F5み.5 Eb5が.5 r.5 C5し.5 | "
         "C5ろ.5 Eb5く.5 G5な.5 F5る.5 Eb5こ.5 C5ろ1 C5あ.5 | Eb5な.5 Eb5た.5 F5わ1 r.5 Eb5に.5 Eb5じゅ.5 F5う.5 | G5さ1 F5ん.5 Eb5の.5 Eb5ま.5 Eb5ま1.5 | r3.5 Bb4か.5 | G5え1 F5し.5 Eb5て.5 r.5 Bb4か.5 F5え1 | Eb5し.5 Eb5て1 r.5 Eb5ゆ.5 Eb5う.5 F5が.5 G5た.5 | F5ま.5 Eb5で1 Eb5に2.5 | r4",
    "雪の年": "r4 | r4 | r4 | r4",
    "十年二十年": "A4じゅ.5 A4う.5 A4ね.5 A4ん1 r.5 A4と.5 B4な.5 | A4り.5 G4の.5 A4こ.5 B4が.5 r.5 B4よ.5 A4め.5 G4に.5 | F#4ゆ.5 E4く1 r.5 E4に.5 F#4じゅ.5 G4う.5 A4ね.5 | A4ん1 r.5 D5あ.5 D5な.5 D5た.5 C#5の.5 A4は.5 | B4は.5 A4を.5 r.5 F#4み.5 A4お.5 B4く.5 A4る1 | "
           "r.5 B4さ.5 B4ん.5 B4じゅ.5 D5う.5 D5ね1 D5ん.5 | r.5 A4か.5 A4が.5 A4み.5 F#4の.5 F#4な.5 A4か.5 B4の.5 | A4わ.5 A4た.5 G4し.5 E4に1 r.5 D5あ.5 D5な.5",
    "鏡": "D5た1 D5わ.5 r.5 C#5き.5 C#5づ.5 B4い.5 A4て.5 | r.5 B4く.5 C#5れ.5 D5る.5 C#5だ.5 B4ろ.5 A4お.5 B4か.5 | ~1.5 r.5 B4よ.5 B4ん.5 B4じゅ.5 C#5う.5 | C#5ね1 C#5ん.5 r.5 C#5こ.5 E5お.5 E5り.5 C#5の.5 | D5し.5 C#5た.5 B4が1 r.5 B4む.5 D5ぎ.5 D5の.5 | D5は.5 B4た.5 B4け.5 B4に.5 r.5 E5ふ.5 E5れ.5 F#5る.5 | "
        "~1 r.5 D5ご.5 D5じゅ.5 E5う.5 F#5ね1 | E5ん1.5 r2 A4な.5",
    "近づく": "F#5が1 E5れ.5 D5て.5 r.5 A4な.5 E5が1 | D5れ.5 A4て1 r.5 B4こ.5 C#5お.5 D5り.5 E5の.5 | D5か1 D5わ.5 A4よ1 r.5 A4わ.5 A4た.5 | D5し.5 D5の.5 E5し.5 D5わ.5 C#5を.5 r.5 B4か.5 C#5ぞ.5 | E5え.5 C#5る.5 C#5よ.5 A4お.5 A4に1 A4あ.5 B4な.5 | D5た.5 D5の.5 F#5ゆ1 E5め.5 D5を.5 r.5 B4み.5 | "
         "B4る.5 D5た.5 F#5び.5 E5い.5 D5つ.5 B4も1 B4わ.5 | D5た.5 D5し.5 E5だ1 D5け.5 D5が.5 r.5 D5と.5 | F#5し1 E5を.5 D5と.5 D5る2 | r4",
    "氷が鳴る": "r.5 F4ご.5 F4じゅ.5 F4う.5 Ab4ね.5 Ab4ん.5 Bb4め.5 C5の.5 | Db5は.5 C5る.5 Bb4の.5 F4あ.5 Bb4さ1 r1 | r.5 Db5こ.5 Db5お.5 Db5り.5 Db5が.5 F5な.5 F5る1 | r.5 Db5ま.5 Db5ど.5 C5が.5 Bb4ふ.5 C5る.5 Db5え.5 Bb4る.5 | r.5 Bb4だ.5 Db5れ.5 Eb5か.5 Eb5が.5 F5は.5 Gb5し.5 F5る.5 | r.5 Eb5な.5 Eb5ま.5 F5え.5 Eb5を.5 Db5よ.5 Bb4ぶ1 | "
          "r.5 Ab4わ.5 Ab4た.5 Bb4し.5 Db5わ1 Db5く.5 Eb5つ.5 | Eb5も.5 r.5 Db5は.5 Eb5か.5 F5な.5 Eb5い1 Eb5で.5 | r.5 C5こ.5 C5お.5 C5り.5 C5の.5 F5な.5 F5か.5 Ab5に.5 | G5ね.5 F5む1 F5る.5 r.5 C5ひ.5 F5と1 | F5の1 r1 D5む.5 D5ね.5 F5の.5 G5は.5 | G5な1 G5わ1 r2 | r1 G4ま.5 A4だ.5 C5あ.5 D5お.5 E5い1",
    "おかえり": "~1 r.5 G4あ.5 G4な.5 G4た.5 A4わ.5 G4わ.5 | G4か.5 A4い1 r.5 F4わ.5 A4か.5 C5い.5 C5ま.5 | C5ま1.5 r.5 D4わ.5 E4た.5 F4し.5 G4わ.5 | A4な.5 A4な.5 G4じゅ.5 G4う.5 A4さ.5 G4ん.5 E4に.5 D4な.5 | E4る1 r.5 E4し.5 G4わ.5 A4だ.5 A4ら.5 C5け.5 | C5の.5 C5こ.5 D5の1 C5て.5 Ab4の.5 Ab4ひ.5 C5ら.5 | C5で.5 r.5 C5あ.5 D5な.5 E5た.5 E5の.5 D5ほ.5 C5お.5 | D5を.5 D5つ.5 D5つ1 D5む1 r.5 G4お.5",
    "長い夕方": "G5か1 F5え.5 E5り.5 r.5 G4お.5 F5か1 | E5え.5 C5り1 r.5 C5な.5 D5が.5 E5い1 | G5な1 G5が.5 Eb5い1 r.5 C5ゆ.5 C5う.5 | F5が.5 F5た.5 G5で1 D5し.5 D5た1 r.5 | r.5 B4わ.5 D5た.5 E5し.5 E5の.5 G5か.5 G5み.5 E5も.5 | r.5 C5し.5 E5ろ.5 E5く.5 G5な1 E5り.5 D5ま.5 | "
          "C5し.5 D5た1 r.5 A4あ.5 C5な.5 F5た.5 F5の.5 | F5は.5 D5な.5 D5わ1 r.5 C5あ.5 D5お.5 F5い.5 | E5ま1 C5ま2 r.5 G4お.5 | G5か1 F5え.5 E5り.5 r.5 G4お.5 A5か1 | F#5え.5 E5り1 r.5 D5ご.5 D5は.5 E5ん.5 F#5が.5 | G5で1 F5き.5 D5て1 r.5 C5い.5 D5ま.5 | E5す1 E5よ3 | ~1 r3",
    "あふれる": " | ".join(["r4"] * 6),
    "日が沈む": "r4 | r.5 E4ゆ.5 E4う.5 F4が.5 G4た1 G4に.5 E4わ.5 | r.5 A4か.5 A4え.5 G4る.5 E4か.5 D4ら.5 E4ね1 | r4 | r1 G4い.5 G4ま.5 A4ひ.5 G4が1 r.5 | r.5 E4し.5 D4ず1 C4む2 | r4 | r4"}
NOTES = k.sung(SING); k.lead(NOTES)
KEYS = {"約束": 3, "坂": 3, "学者の地図": 3, "五十年": 3, "雪の年": 3, "十年二十年": 2, "鏡": 2, "近づく": 2, "氷が鳴る": 1, "おかえり": 0, "長い夕方": 0, "あふれる": 0, "日が沈む": 0}      # 変ホ → ニ → 変ニ → ハ
def key(b): r = KEYS[k.where(b * 4 + .01)[0]]; return {(r + x) % 12 for x in (0, 2, 4, 5, 7, 9, 11)}
# ============ 道具 ============
RG = np.random.default_rng(68)
def dr(st, b, v=1.0, **K): s.dr(st, b, v=v, **K)
HOLD = "O_______________"
def H2(b): return HOLD if len(k.cs(b)) == 1 else "O_______O_______"
def ch(st, b, pat, v, n=4, lo=57, hi=76, gate=.95, **o): k.comp(st, b, pat, v=v, reg=o.pop("reg", "ss"), n=n, lo=lo, hi=hi, gate=gate, **o)
def ped(st, b, pat, v, lo=26):
    """左手: 型の文字は、r 根音・R 1オクターブ上・5 5度・t 10度（3度の1オクターブ上）"""
    for i, x in enumerate(pat):
        if x in ".-": continue
        L = 1
        while i + L < 16 and pat[i + L] == "-": L += 1
        c = k.at(b * 4 + i / 4 + 1e-6); r = k.rt(c, lo); q = set(pcs(c)); f = lambda C: next((y for y in C if (r + y) % 12 in q), 12); p = {"r": r, "R": r + 12, "5": r + f((7, 6, 8)), "t": r + 12 + f((4, 3, 5, 2))}[x]; s.add(st, b * 4 + i / 4, L / 4 * .98, p, v + (5 if i == 0 else -3) + RG.normal(0, 2))
def brk(st, b, order, v, lo=60, hi=79, n=4, step=.5, L=1.6):
    """くずした和音。数字は、下から何番目の音か（順番になぞらない）"""
    w = len(order) // len(k.cs(b))
    for i, x in enumerate(order):
        if x == ".": continue
        V = sorted(k.voice(k.at(b * 4 + i * step + 1e-6), "brk" + st, lo, hi, n)); p = V[int(x) % len(V)] + (12 if int(x) >= len(V) else 0); s.add(st, b * 4 + i * step + RG.normal(0, .006), min(L, 4 - i * step), p, v + (7 if i % 4 == 0 else 0) - (4 if i % 2 else 0) + RG.normal(0, 3))
def notes(st, b, t, v, oct=0, roll=0.0):
    q = b * 4.0
    for w in t.split():
        n, d = w.split(":"); d = float(d)
        if n != "r": [s.add(st, q + j * roll, d * .97, n2m(x) + oct, v + (6 if q % 1 < .01 else 0) + RG.normal(0, 2)) for j, x in enumerate(n.split(","))]
        q += d
Q7 = lambda c: {"Ebadd9": "Eb", "Eb6": "Eb", "Fm7/Eb": "Fm7", "Abmaj7/Eb": "Abmaj7", "Bb7sus4/Eb": "Bb7sus4", "Cm7/Bb": "Cm7", "G7": "G7", "Eb/G": "Eb", "Eb/Bb": "Eb", "F9/A": "F7", "F9": "F7", "Abm6": "Abm6", "Dadd9": "D", "D6": "D", "Gmaj7/D": "Gmaj7", "A7sus4/D": "A7sus4", "Em7/D": "Em7", "Bm7/A": "Bm7", "E9": "E7", "D/F#": "D", "D/A": "D", "Cadd9": "C", "Fmaj7/C": "Fmaj7", "G7sus4/C": "G7sus4", "Fm6/C": "Fm6", "C/G": "C", "C/E": "C", "Fadd9": "F", "D9/F#": "D7", "A7b9": "A7", "Bbadd9": "Bb"}.get(c, c.replace("maj9", "maj7").replace("m9", "m7"))
def me(st, b, src, v, lo=57, hi=81, bars=1, half=False):
    """旭さんの曲1の弾き方（右手）"""
    s.s1(st, b, src, [" ".join(Q7(x) for x in k.cs(b + e)) for e in range(bars)], key(b), "R", v, 0, lo, hi, half=half)
af, ac, lc, am, wl, wr, ld = (s.gtr(n, 6800 + i) for i, n in enumerate(("af", "ac", "lc", "am", "wl", "wr", "ld")))
# ギターの形は、手で書く（自動だと、長7の音と根音が、上の方で半音ちがいにぶつかる）。6弦 → 1弦
GS = {"Fadd9": "x-x-3-2-1-3", "Ebadd9": "x-6-8-8-6-6", "Abmaj7/Eb": "x-6-6-5-4-x", "Bb7sus4/Eb": "x-6-6-8-6-6", "Eb6": "x-6-5-5-4-x", "Ebmaj7": "x-6-8-7-8-6", "Fm7/Eb": "x-6-6-5-6-x", "Cm7": "x-3-5-3-4-3", "Cm7/Bb": "x-1-5-3-4-3", "Abmaj7": "4-x-5-5-4-x", "Abmaj9": "4-x-5-3-4-3", "G7sus4": "3-5-3-5-3-3", "G7": "3-5-3-4-3-3", "F9": "1-x-1-2-1-3", "F9/A": "x-0-1-2-1-3",
      "Bb7sus4": "x-1-3-1-4-1", "Bb7": "x-1-3-1-3-1", "Eb/G": "3-x-1-3-4-3", "Bmaj7": "x-2-4-3-4-2", "Gm7": "3-5-3-3-3-3", "Cm9": "x-3-5-3-4-3", "Fm9": "1-3-1-1-1-1", "Abm6": "4-x-3-4-4-4", "Eb/Bb": "x-1-1-3-4-3", "A7sus4": "x-0-2-0-3-0", "A7b9": "x-0-2-3-2-3", "Dadd9": "x-5-4-2-3-0", "Gmaj7/D": "x-5-5-4-3-2", "A7sus4/D": "x-x-0-2-3-3", "D6": "x-x-0-2-0-2", "Dmaj7": "x-x-0-2-2-2", "Em7/D": "x-5-5-4-5-x",
      "Bm7": "x-2-4-2-3-2", "Bm7/A": "x-0-4-4-3-2", "Gmaj7": "3-2-0-0-0-2", "F#7sus4": "2-4-2-4-2-2", "F#7": "2-4-2-3-2-2", "E9": "0-2-0-1-0-2", "Gmaj9": "3-x-0-2-0-2", "D/F#": "2-0-0-2-3-2", "Bbmaj7": "x-1-3-2-3-1", "A7": "x-0-2-0-2-0", "F#m7": "2-4-2-2-2-2", "Bm9": "x-2-4-2-3-2", "Em9": "0-2-0-0-0-0", "Gm6": "3-x-2-3-3-x", "D/A": "x-0-0-2-3-2", "Ab7sus4": "4-6-4-6-4-4", "Bbm9": "x-1-3-1-2-1", "Gbmaj7": "2-x-3-3-2-x",
      "Ebm9": "x-6-8-6-7-6", "Dbmaj7": "x-4-6-5-6-4", "Cadd9": "x-3-2-0-3-0", "Fmaj7/C": "x-3-3-2-1-0", "G7sus4/C": "x-3-3-0-3-3", "Am7": "x-0-2-0-1-0", "Fm6/C": "x-3-3-1-3-1", "C/G": "3-3-2-0-1-0", "Fmaj9": "1-0-3-0-1-0", "C/E": "0-3-2-0-1-0", "Em7": "0-2-0-0-3-0", "Am9": "x-0-2-0-1-0", "Dm9": "x-5-7-5-6-5", "Fm6": "1-3-x-1-3-1", "D9/F#": "2-x-0-2-1-0", "Bbadd9": "x-1-3-3-1-1"}
for c_ in {c for v in CH.values() for c in v.split()}: assert {(GT.TU[6 - i] + int(f)) % 12 for i, f in enumerate(GS[c_].split("-")) if f != "x"} <= set(pcs(c_)), (c_, GS[c_])
def gsh(c, pos=None): return GS[c]
_vo = k.voice
def voice_(c, reg="mid", lo=55, hi=74, n=4, root=False, avoid=()):
    """鍵盤とパッド: 長7の和音では根音を、短9の和音では9度を、上の方で鳴らさない（ほかのパートの7度・3度と、半音でぶつかるから）"""
    r, q, nm, bs = split_(c); return _vo(c, reg, lo, hi, n, root, tuple(avoid) + tuple((r + x) % 12 for x in {"maj7": (11,), "maj9": (11,), "m9": (3,)}.get(nm, ())))
k.voice = voice_
def strum(g, b, pat, v, pos=None, sp=.011):
    """かき鳴らし。1回ごとに、鳴らす弦の数と強さを変える"""
    q = k.cs(b); w = 16 // len(q)
    for i, c in enumerate(q):
        sh = gsh(c, pos); L = sorted(g.fr(sh), reverse=True); p = "." * (i * w) + pat[i * w:(i + 1) * w]; I = [j for j, x in enumerate(p) if x != "."]
        for n, j in enumerate(I):
            x = p[j]; nx = I[n + 1] if n + 1 < len(I) else (i + 1) * w; only = L if x == "D" else L[:4] if x == "d" and RG.random() < .5 else L[-4:]; g.strum(b * 4 + j / 4, (nx - j) / 4 * .98, sh, "D" if x in "Dd" else "U", v * {"D": 1.08, "d": .86, "u": .74}[x] + RG.normal(0, 2), sp, only=only)
def arp(g, b, order, v, pos=None, step=.5):
    q = k.cs(b); w = len(order) // len(q)
    for i, x in enumerate(order):
        if x == ".": continue
        f = g.fr(gsh(q[min(len(q) - 1, i // w)], pos)); on = sorted(f, reverse=True); up = on[-4:]; st = on[0] if x == "0" else up[(int(x) - 1) % len(up)]; g.note(b * 4 + i * step, min(2.6, (i // w + 1) * w * step - i * step), st, f[st], v + (8 if i % 4 == 0 else 0) + RG.normal(0, 3))
def lick(g, b, t, v=92, lo=1, hi=3, near=9):
    """音:長さ。^ 全音チョーキング（上げたまま）、/ 下からすべって入る"""
    q = b * 4.0
    for w in t.split():
        n, d = w.split(":"); d = float(d); m = n.rstrip("^/")
        if m != "r":
            p = n2m(m); st, f = min(((x, p - GT.TU[x]) for x in range(lo, hi + 1) if 0 <= p - GT.TU[x] <= 22), key=lambda y: abs(y[1] - near)); near = .6 * near + .4 * f; a = v + (6 if q % 1 < .01 else 0) + RG.normal(0, 2)
            if "/" in n: g.note(q, .1, st, f - 2, v - 14); g.note(q + .1, d * .98 - .1, st, f, a)
            elif "^" in n: g.note(q, d * .98, st, f - 2, v + 3, 2, .14)
            else: g.note(q, d * .98, st, f, a)
        q += d
def crack(beat, v=100, big=False):
    """氷が割れる音: かたい音 ＋ ガラスの粒 ＋ 低い地鳴り"""
    s.add("met", beat, 1.2, 48, v - 22); [s.add("ice", beat + .02 + j * .06 * (1 + .3 * RG.random()), .5, p, v - 14 - j * 5) for j, p in enumerate(sorted({x + 24 for x in k.voice(k.at(beat + .01), "ice", 60, 72, 4)}, reverse=True))]; big and s.add("imp", beat, 2.6, 36, v)
# ---- 光の粒: 1小節に16分1つずつ、早くなる。最後の和音の1拍めに着く ----
END_B = AT["日が沈む"] + 6
for b in range(AT["坂"], END_B + 1):
    if k.where(b * 4 + .01)[0] == "氷が鳴る" and b - AT["氷が鳴る"] >= 11: continue
    p = (END_B - b) % 16; s.add("gn", b * 4 + p / 4, 1.6, max(k.voice(k.at(b * 4 + p / 4 + 1e-6), "gn", 82, 96, 2)), 84 if b < END_B else 100)
# ============ 1. 約束（声だけ → ピアノが、サビの節を、1回だけ弾く） ============
B = AT["約束"]
notes("ps", B + 2, "Bb4:.5 Eb5,G5:1 D5,F5:.5 G4,Eb5:1 Bb4:.5 Eb5:.5", 74, roll=.012); notes("ps", B + 3, "C5,F5:1 Ab4:.5 C5,Eb5:1 Ab4,D5:.5 C5:1", 70, roll=.012); notes("ps", B + 4, "Ab4,Eb5:1.5 C5:.5 F4,Bb4:1 Ab4:.5 F4:.5", 66, roll=.012); notes("ps", B + 5, "Bb3,F4,G4:2.5 r:1.5", 62, roll=.03)
for i in range(2, 6): ped("ps", B + i, ("r-----t---5-----", "r-----R---5-----", "r-----R---5-----", "r---------5-----")[i - 2], 62)
ch("air", B + 2, HOLD, 46, 3, 60, 77); [ch("air", B + i, HOLD, 48, 3, 60, 77) for i in (3, 4, 5)]
# ============ 2. 坂（低い音は、ずっと変ホ） ============
B = AT["坂"]; BO = ("02132031", "0213.231")
for i in range(8):
    b = B + i; ped("ps", b, ("r-------R---5---", "r-------R-----5-")[i % 2], 66 + i); brk("ps", b, BO[i % 2] if i != 7 else "0213....", 60 + i, 58, 75); ch("pad", b, H2(b), 44 + i * 2, 3, 55, 72)
    if i >= 4: arp(af, b, ("0.324.23", "03.4.232")[i % 2], 72 + i, 3); s.add("sub", b * 4, 3.8, 27, 62 + i * 2)
# ============ 3・7. 学者の地図・鏡（1歩ずつ、数える） ============
def count(B, two=False):
    for i in range(8):
        b = B + i; w = i * 2 + (6 if two else 0); last = i == 7
        ch("pno", b, "O___O___O___O___" if not last else "O___O___O_______", 70 + w, 4, 57, 76, .9); ped("pno", b, ("r-------R-------", "r-------5---R---")[i % 2] if not last else "r-------r-------", 74 + w)
        k.bl("b2" if not two else "bs", b, (("r-------r---5---", "r-------r-----i-") if not two else ("r-r-r-r-r-r-R-r-", "r-r-r-r-r-r-5-i-"))[i % 2] if not last else "r-------r---....", 84 + w, gate=.96)
        dr("kt", b, K=("O.......O.......", "O.......O.....o.")[i % 2] if not two else ("O.....o.O.......", "O.....o.O.....o.")[i % 2], SS="....x.......x..." if not two else "................", S="................" if not two else "....o.......o...", H="x...x...x...x..." if not two else "x.x.x.x.x.x.x.x.", v=.66 + i * .03 + (.1 if two else 0)) if not last else dr("kt", b, K="O.......O.......", T2="....o...........", T3="......o.o.......", T4="..........o.....", S="...........o....", v=.92)
        arp(lc, b, ("0.32.423", "0.34.232")[i % 2] if not last else "0.32....", 78 + w, 3); ch("og", b, H2(b), 50 + w * 1.5, 3, 55, 72); two and ch("cho", b, H2(b), 48 + w, 3, 57, 74); i >= 4 and strum(ac, b, ("D...d.d.D...d.du", "D...d.d.D.d.d.du")[i % 2] if not last else "D...D...D.......", 74 + w)
    b = B + 7; k.quiet(b * 4 + 3.25, b * 4 + 4, keep=("gn",))
count(AT["学者の地図"])
# ============ 4・8・11. サビ（2小節で1まわり） ============
CK, CS = ("O.....O.O.......", "O.....O.O.....O."), ("....O.......O...", "....O.......O..-"); AP = ("D...D.du..duD.du", "D...D.du..duD.d."); WP = ("D.......D.d.D...", "D.......D...D.d."); BP = ("r-----r-r---5---", "r-----r-r-5-R-i-"); PP = ("O___O_O___O_O___", "O___O_O_O___O_O_")
def chorus(b0, n, lv=0, s1src=(), crash=(0, 8), thin=(), stop=()):
    """thin＝音の種類をへらす小節（ピアノとパッドだけ）、stop＝1拍めだけ打って、止まる小節"""
    for i in range(n):
        b = b0 + i; j = i % 2; v = lv * 3; two = len(k.cs(b)) == 2
        if i in thin: ch("pno", b, "O_______O_______", 74, 4, 57, 76); ped("pno", b, "r-------R-------", 76); ch("pad", b, HOLD, 60, 3, 55, 72); continue
        if i in stop:
            [s.hit("kt", b * 4, x, q) for x, q in (("K", 118), ("S", 104), ("C1", 110))]; s.hit("k2", b * 4, "K", 100); [strum(g, b, "D...............", 96 + v) for g in (wl, wr, ac)]; ch("pno", b, HOLD, 92 + v); ped("pno", b, "r---------------", 94); k.bl("bs", b, "r---------------", 104 + v); s.add("sub", b * 4, 3.6, k.rt(k.ch(b), 26), 86); ch("og", b, HOLD, 74 + v); ch("cho", b, HOLD, 66 + v); continue
        dr("kt", b, K=CK[j], S=CS[j], H="x.x.x.x.x.x.x.x." if lv == 0 else "................", RD="................" if lv == 0 else ("x...x.x.x...x.x.", "x...x.x.x.x.x.x.")[j], v=.98 + lv * .02); dr("k2", b, K=CK[j], S=CS[j].replace("-", "."), v=.72 + lv * .06)
        k.bl("bs", b, BP[j], 102 + v, gate=.97); s.add("sub", b * 4, 1.9 if two else 3.8, k.rt(k.ch(b), 26), 84); two and s.add("sub", b * 4 + 2, 1.8, k.rt(k.ch(b, 1), 26), 82)
        strum(ac, b, AP[j], 78 + v); strum(wl, b, WP[j] if lv else "D.......D.......", 90 + v); strum(wr, b, ("D.......D.......", "D...........D...")[j] if not two else "D.......D.......", 92 + v)
        ch("pno", b, PP[j], 88 + v, 4, 57, 76, .92); ped("pno", b, ("r-----r-R---5---", "r-----r-R-------")[j], 90 + v); ch("og", b, H2(b), 68 + v); ch("cho", b, H2(b), 60 + v * 2, 4, 57, 76); ch("pad", b, H2(b), 58, 3, 55, 72)
        arp(lc, b, ("0.32.423", "0.34.232")[j], 82 + v, 5); j == 0 and s.mel("bell", b, "%s:4" % songvoc.nm(max(k.voice(k.ch(b), "bell", 82, 94, 2))), v=70, metric=False)
    for i, x in enumerate(s1src):
        if i not in thin and i not in stop and x: me("kb", b0 + i, x, .8, 60, 82)
    for i in crash: s.hit("kt", (b0 + i) * 4, "C1" if i % 8 == 0 else "C2", 108 + lv * 3)
B = AT["五十年"]; chorus(B, 13, 0, (13, 14, 15, 16, 17, 18, 19, 20, 13, 14, 15, 18, 0), crash=(0, 4, 8, 10)); s.dr("kt", B + 3, T3="............o.o.", T4=".............o.o", v=.8); s.dr("kt", B + 7, T2="........o.......", T3="..........o.o...", T4="..............oo", v=.86); s.dr("kt", B + 9, T3="........o.o.....", T4="............o.oo", v=.9); s.dr("kt", B + 12, T4="..........o.o...", S="..............oo", v=.8)
lick(ld, B + 9, "Eb5/:1 G5:.5 Bb5:1 G5:.5 F5:1", 100)
b = B + 13; ch("pno", b, "O_______O_______", 72); ped("pno", b, "r-------R-------", 74); ch("pad", b, HOLD, 60, 3, 55, 72); arp(lc, b, "0.32.423", 78, 5); k.bl("bs", b, "r---------------", 92); dr("kt", b, K="O.......O.......", SS="....x.......x...", RD="x...x...x...x...", v=.7)
# ============ 5. 雪の年（ふくらむギター。半音下の調へ、下りる） ============
B = AT["雪の年"]
for i, t in enumerate(("G5:1.5 F5:.5 Eb5:1 D5:1", "G5:1 Bb5:1 F5:2", "E5:1.5 D5:.5 G5:2", "C#5:1 E5:1 G5:1 E5:1")): lick(am, B + i, t, 100, near=11)
for i in range(4): b = B + i; brk("pno", b, ("02132031", "0213.231")[i % 2], 74 - i * 2, 60, 77); ped("pno", b, "r-------R-------", 76 - i * 2); ch("pad", b, HOLD, 58, 3, 55, 72); k.bl("bs", b, "r-------r---5---" if i < 3 else "r---------------", 90 - i * 2); dr("kt", b, K=("O.......O.......", "O.......O.....o.")[i % 2], SS="....x.......x...", RD="x...x...x...x...", v=.68) if i < 3 else s.hit("kt", b * 4, "RD", 78); ch("air", b, HOLD, 50, 3, 60, 77)
# ============ 6. 十年、二十年（十年ごとに、鳴る物が1つずつふえる。低い音は、ずっとニ） ============
B = AT["十年二十年"]
for i in range(8):
    b = B + i; ped("ps", b, ("r-------R---5---", "r-------R-----5-")[i % 2], 68 + i); brk("ps", b, BO[i % 2] if i != 7 else "0213....", 62 + i, 58, 75); ch("pad", b, HOLD, 46 + i * 2, 3, 55, 72)
    if i >= 2: dr("pc", b, K="o.......o.......", H=("x.x.x.x.x.x.x.x.", "x.x.x.xxx.x.x.x.")[i % 2], SS="....x.......x..." if i >= 3 else "................", v=.7 + i * .02); arp(af, b, ("0.324.23", "03.4.232")[i % 2], 74 + i, 2)      # 二十年
    if i >= 5: k.bl("b2", b, ("r-----r-r---r---", "r-----r-r---r-r-")[i % 2], 84 + i, gate=.96); strum(ac, b, ("D...d.d.D...d.du", "D...d.d.D.d.d.du")[i % 2], 72 + i); ch("og", b, HOLD, 52 + i * 2, 3, 55, 72)      # 三十年
s.dr("kt", B + 7, T3="............o...", T4="..............oo", v=.8)
count(AT["鏡"], True)
# ============ 8. 近づく ============
B = AT["近づく"]; chorus(B, 9, 1, (16, 17, 18, 13, 14, 15, 20, 19, 13), crash=(0, 4, 8)); s.dr("kt", B + 3, T3="............o.o.", T4=".............o.o", v=.84); s.dr("kt", B + 7, T2="........o.......", T3="..........o.o...", T4="..............oo", v=.9)
for i, t in ((1, "r:1 A5:1 F#5:.5 E5:.5 D5:1"), (3, "r:1 E5:.5 G5:.5 E5:.5 C#5:1.5"), (5, "r:3 F#5:.5 A5:.5"), (6, "B5:1 G5:.5 F#5:2.5"), (8, "r:2 A5:.5 F#5:.5 D5:1")): lick(lc, B + i, t, 84, near=10)
b = B + 9; [strum(g, b, "D...............", 92) for g in (wl, wr, ac)]; ch("pno", b, HOLD, 86); ped("pno", b, "r---------------", 90); k.bl("bs", b, "r-------....r-i-", 100); ch("cho", b, HOLD, 70); s.hit("kt", b * 4, "C1", 104); s.hit("kt", b * 4, "K", 112); s.dr("kt", b, T3="........o.o.....", T4="............oo..", v=.8); k.quiet(b * 4 + 3.5, b * 4 + 4, keep=("gn", "cho"))
# ============ 9. 氷が鳴る（低い8分・割れる音・走る足） ============
B = AT["氷が鳴る"]
for i in range(12):
    b = B + i; w = i * 3; c = k.ch(b)
    if i == 11: continue
    ped("pno", b, "r-r-r-r-r-r-r-r-", 70 + w); ped("pno", b, "R---R---R---R---" if i >= 4 else "................", 64 + w); ch("pno", b, ("..O...O...O...O.", "..O...O...O.O.O.")[i % 2], 62 + w, 3, 57, 74, .6); s.add("sub", b * 4, 3.9, k.rt(c, 26), 70 + i * 2); ch("cho", b, HOLD, 46 + w, 3, 57, 74)
    if i >= 2: k.bl("bs", b, "r-r-r-r-r-r-r-r-", 84 + i * 2, gate=.9); arp(lc, b, ("0.32.423", "0.34.232")[i % 2], 74 + w * .8, 3)
    if i >= 4: dr("kt", b, K="o...o...o...o..." if i < 8 else "O...O...O...O...", T3=("......o.......o.", "......o...o...o.")[i % 2], T4=("...o.......o....", "...o.......o..o.")[i % 2], S="................" if i < 8 else ("....o.......o...", "....o...o...o.o.", "o.o.o.o.o.o.oooo")[i - 8], v=.62 + i * .035); strum(ac, b, "D.d.d.d.D.d.d.du", 70 + w * .8)
    if i >= 6: ch("og", b, HOLD, 50 + w); strum(wl, b, "D.......D......." if i < 8 else "D.D.D.D.D.D.D.D.", 74 + w * .8); i >= 8 and strum(wr, b, "D.......D...D...", 84 + w * .6)
for q, v, g in ((0, 96, True), (8.0, 100, True), (10.5, 84, False), (13.5, 88, False), (20.0, 92, False), (23.5, 90, False), (28.0, 100, True), (30.5, 92, False), (33.0, 94, False), (35.5, 96, False), (38.0, 98, False)): crack(B * 4 + q, v, g)
b = B + 11; [strum(g, b, "D...D...........", 100) for g in (wl, wr, ac)]; ch("pno", b, "O___O___........", 96); ped("pno", b, "r---r---........", 100); k.bl("bs", b, "r---r---........", 110); s.add("sub", b * 4, 1.9, k.rt("G", 26), 88); ch("og", b, "O_______........", 80); ch("cho", b, "O_______........", 76); [s.hit("kt", b * 4 + t, x, v) for t in (0, 1) for x, v in (("K", 118), ("S", 110))]; s.hit("kt", b * 4 + 1, "C1", 112); crack(b * 4 + 1, 112, True)
for st in s.P: k.cut(st, b * 4 + 2.0, (B + 13) * 4) if st not in ("mel", "met", "ice", "imp") else None
# ============ 10. おかえり（ピアノと声。低い音は、ずっとハ） ============
B = AT["おかえり"]
for i in range(8):
    b = B + i; last = i == 7; ped("ps", b, ("r-------R---5---", "r-------R-----5-")[i % 2] if not last else "r-------r-------", 62 + i); brk("ps", b, BO[i % 2] if not last else "0213....", 56 + i, 57, 74); ch("air", b, H2(b), 44 + i * 2, 3, 60, 77)
    if i >= 4: ch("pad", b, H2(b), 44 + i * 2, 3, 55, 72); arp(af, b, ("0.324.23", "03.4.232")[i % 2] if not last else "0.32....", 70 + i, 0); k.bl("b2", b, "r-------r---5---" if not last else "r-------r-------", 78 + i, gate=.96)
b = B + 7; s.dr("kt", b, K="....o...o...o...", T2="........o.......", T3="..........o.o...", T4=".............o.o", S="..............oo", v=.9); ch("cho", b, H2(b), 60)
# ============ 11. 長い夕方 ============
B = AT["長い夕方"]; chorus(B, 11, 2, (13, 18, 15, 20, 14, 17, 16, 19, 0, 13, 0), crash=(0, 4, 9), stop=(8,)); s.dr("kt", B + 3, T3="............o.o.", T4=".............o.o", v=.86); s.dr("kt", B + 7, T2="........o.......", T3="..........o.o...", T4="..............oo", S="............o.o.", v=.94); s.dr("kt", B + 8, T3="......o.o.......", T4="..........o.oo.o", S="..............oo", v=.96)
b = B + 10      # 「ごはんが」で、全員が引いて、ピアノと声だけになる
for st in s.P: k.cut(st, b * 4 + 1.75, (B + 14) * 4) if st not in ("mel", "gn") else None
for i, (t, L, v) in enumerate((("r:2 A4,D5:1 F#4,C5:1", "........r-------", 66), ("G4,C5:2 F4,B4:1 F4:1", "r-------5-------", 62), ("E4,G4,D5:2.5 r:.5 G4:.5 C5:.5", "r-----t---5-----", 60), ("E5:1 D5:.5 C5:.5 G4:1 r:1", "r-------5-------", 58))): notes("ps", b + i, t, v, roll=.014); ped("ps", b + i, L, v)
s.dr("kt", B + 13, T2="........o.......", T3="..........o.o...", T4=".............o.o", S="..............oo", K="........o...o...", v=.96)
# ============ 12. あふれる（ギターが、サビの節を、大きく歌う） ============
B = AT["あふれる"]; chorus(B, 5, 2, (14, 15, 13, 18, 0), crash=(0, 2, 4))
for i, t in enumerate(("G4:.5 G5:1.5 F5:.5 E5:1 G4:.5", "E5:1.5 C5:1 D5:.5 E5:1", "G5:1.5 Eb5:.5 G5:.5 Bb5:.5 C6:1", "D6:1.5 C6:.5 Bb5:.5 F5:.5 G5^:1", "G5:1 E5:.5 D5:.5 C5:2")): lick(ld, B + i, t, 108, near=11)
b = B + 5; [strum(g, b, "D...............", 90) for g in (wl, wr, ac)]; ch("pno", b, HOLD, 84); ped("pno", b, "r---------------", 88); k.bl("bs", b, "r---------------", 98); s.add("sub", b * 4, 3.6, 36, 78); ch("cho", b, HOLD, 66); [s.hit("kt", b * 4, x, v) for x, v in (("K", 108), ("C2", 98))]; lick(ld, b, "G4:4", 84)
# ============ 13. 日が沈む（約束の節が、家の調で、帰ってくる） ============
B = AT["日が沈む"]
for i in range(6): b = B + i; ped("ps", b, ("r-------R---5---", "r---------------", "r---------------", "r-------R---5---", "r-------R-------", "r---------------")[i], 60 - i); ch("air", b, HOLD, 48 - i * 2, 3, 60, 77)
notes("ps", B, "E5:1 G5:1 D5:1 C5:1", 60, roll=.02); notes("ps", B + 1, "E4,G4:4", 50, roll=.03); notes("ps", B + 2, "A4,C5:4", 50, roll=.03); notes("ps", B + 3, "r:1 G4:.5 C5:.5 E5:1 D5:1", 58); notes("ps", B + 4, "F4,C5:2 F4,D5:2", 52, roll=.02); notes("ps", B + 5, "F4,G4,C5:3", 50, roll=.03)
q = END_B * 4; [s.add("ps", q + j * .035, 7.6, n2m(p), v) for j, (p, v) in enumerate((("C2", 66), ("G2", 58), ("E3", 56), ("C4", 54), ("D4", 54), ("G4", 58)))]; ch("air", END_B, HOLD, 44, 3, 60, 77)
# ============ 調声 ============
def tune(x):
    n, q = k.where(x["bar"] * 4 + x["pos"]); K = KIND.get(n, "verse"); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]; mk = ""
    if K == "chorus" or (K == "pre" and q >= 16) or (n == "氷が鳴る" and q >= 32):
        if L >= .95 or x["head"]: mk += "!"
        if up and x["midi"] >= x["prev"] + 5 and L >= .9: mk += "/"
        return mk + ("~" if L >= 1.4 else "")
    if n in ("約束", "おかえり", "日が沈む"): return ("?" if L <= .5 and not x["head"] else "") + ("/" if up and x["midi"] >= x["prev"] + 3 and L >= .9 else "") + ("~" if L >= 1.0 else "")
    return ("!" if x["head"] else "?" if L <= .5 and q % 1 > .01 else "") + ("/" if up and x["midi"] >= x["prev"] + 3 and L >= .9 else "") + ("~" if L >= 1.4 else "")
VX = k.vox(); VX.N["voc"] = NOTES; PCS = lambda b, d=0: [x for x in pcs(k.at(b)) if not (k.at(b).split("/")[0].endswith(("9", "maj7")) and x == split_(k.at(b))[0] and d >= 1)] or pcs(k.at(b)); UPT = ((3, 0), (4, 0), (5, .8), (7, 2), (8, 1.2), (9, 1.2))
CHO3 = ("五十年", "近づく", "長い夕方"); CN = [e for e in NOTES if k.where(e[0] + .6)[0] in CHO3 and not AT["長い夕方"] * 4 + 41.9 <= e[0]]; VX.N["dbl1"] = CN; VX.N["dbl2"] = CN
VX.N["voc2"] = sorted(sum((VX.under(NOTES, PCS, AT[n] * 4 - .6, FIN(n) if n != "長い夕方" else AT[n] * 4 + 41.9) for n in CHO3), []) + VX.under(NOTES, PCS, AT["学者の地図"] * 4 + 16, FIN("学者の地図") - 1) + VX.under(NOTES, PCS, AT["鏡"] * 4 + 24, FIN("鏡") - 1))
VX.N["voc3"] = sorted(VX.under(NOTES, PCS, (AT["五十年"] + 9) * 4, FIN("五十年"), up=True, table=UPT) + VX.under(NOTES, PCS, (AT["近づく"] + 4) * 4 + 3, FIN("近づく"), up=True, table=UPT) + VX.under(NOTES, PCS, AT["長い夕方"] * 4 - .6, AT["長い夕方"] * 4 + 41.9, up=True, table=UPT))
def held(N):
    """ハモリの長い音は、和音が変わる所で、その音が次の和音にない時だけ、先に終わる"""
    o = []
    for b, d, p, w in N:
        e = b + d
        for c in range(int(b // 2) + 1, int((e - .05) // 2) + 1):
            if p % 12 not in pcs(k.at(c * 2)): e = c * 2; break
        o.append((b, e - b, p, w))
    return o
VX.N["voc2"], VX.N["voc3"] = held(VX.N["voc2"]), held(VX.N["voc3"])
def sing(only=()):
    W = lambda n: not only or n in only; DY = k.dyn({"約束": (-.32, -.3), "坂": (-.24, -.1), "学者の地図": (-.12, .1), "五十年": (.14, .26), "十年二十年": (-.18, 0), "鏡": (-.02, .16), "近づく": (.2, .3), "氷が鳴る": (-.04, .3), "おかえり": (-.34, -.2), "長い夕方": (.24, .3), "日が沈む": (-.3, -.36)})
    DY = sorted([e for e in DY if not AT["長い夕方"] * 4 + 40 <= e[0] < FIN("長い夕方")] + [[AT["長い夕方"] * 4 + 40, .3], [AT["長い夕方"] * 4 + 42, -.12], [AT["長い夕方"] * 4 + 48, -.26]])      # 「ごはんが できて いますよ」だけ、小さく話すように
    if W("voc"): VX.sing("voc", NOTES, "clear", tune, {"intro": 12, "verse": 10, "pre": 11, "chorus": 16, "bridge": 13, "outro": 13}, DY, more=dict(human=.2))
    if W("dbl1"): VX.sing("dbl1", CN, "clear", tune, {"chorus": 10}, [], human=.42, more=SV_(.2, .985))
    if W("dbl2"): VX.sing("dbl2", CN, "clear", tune, {"chorus": 10}, [], human=.42, more=SV_(.2, 1.02))
    if W("voc2"): VX.sing("voc2", VX.N["voc2"], "clear", lambda x: "", {"chorus": 9}, [], human=.3, more=SV_(.45, .97))
    if W("voc3"): VX.sing("voc3", VX.N["voc3"], "clear", lambda x: "", {"chorus": 9}, [], human=.35, more=SV_(.5, 1.05))
k.melodize(NOTES)
# ============ 混ぜる ============
LOUD = {"約束": -18.5, "坂": -18, "学者の地図": -15.4, "五十年": -12.5, "雪の年": -14.6, "十年二十年": -16.6, "鏡": -14.2, "近づく": -12.1, "氷が鳴る": -13.4, "おかえり": -18, "長い夕方": -12, "あふれる": -11.8, "日が沈む": -19}
KTGT = [-7, 0, -1, -2.4, -3.2, -4.6, -7, -10.5, -16]; TOP = 0.0; MONO = 130; KICKS = ("kt",); BASSES = ("bs", "b2", "sub"); LEADS = {"*": ["ld"], "約束": ["ps"], "雪の年": ["am"]}; SKIP = ("mel", "gn", "bell", "ice", "met", "imp"); FADE = 3.5; RAMP = .03; LUFS = -13.5; DESC = "仮（重音テトの大きなバラード。氷河が、五十年かけて、あなたを返しに来る）"
def cfg(vocal=True):
    d, H = D_, H_; vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}
    return {"kt": d(lv=-16.5, tr=(2, 0), peak=13.5, rm=-18, pl=-22), "k2": d(lv=-23, rm=-28, pl=-28), "pc": d(lv=-24, rm=-24, pl=-24, w=1.1), "bs": d(lv=-16.5, eq=[H(36), ("pk", 230, -1.5, 1), ("pk", 850, 2, .8)], comp=(3, 2.3, 16, 140), peak=14, duck=1, rm=-28, au={"長い夕方": -1.5}), "b2": d(lv=-18.5, eq=[H(34), ("pk", 230, -1.5, 1)], comp=(3, 2.2, 16, 140), peak=14, duck=1, rm=-26), "sub": d(lv=-25, eq=[H(25), ("lpf", 900)], duck=2, au={"長い夕方": -2}),
        "pno": d(lv=-20.5, eq=[H(40), ("pk", 300, -2, 1), ("pk", 3200, 1, 1)], comp=(4, 2, 14, 140), w=.95, duck=.6, rm=-23, pl=-22, hl=-24, **vk(2100, 3)), "ps": d(lv=-18.5, eq=[H(38), ("pk", 280, -1.5, 1), ("hs", 6000, 1.5)], w=1.0, rm=-22, pl=-18, hl=-19, **vk(2100, 1.5)), "kb": d(lv=-26, eq=[H(200), ("pk", 400, -2, 1)], pan=.35, w=.9, rm=-24, pl=-21, hl=-25, duck=1, **vk(2300, 3)),
        "pad": d(lv=-28, eq=[H(130), ("pk", 300, -1.5, 1)], w=1.2, hl=-18, duck=1, **vk(1800, 2)), "air": d(lv=-28.5, eq=[H(260)], w=1.3, hl=-15), "cho": d(lv=-27.5, eq=[H(220)], w=1.25, hl=-17, duck=1, au={"氷が鳴る": 1}, **vk(2000, 3)), "og": d(lv=-27, eq=[H(170), ("pk", 340, -2, 1)], w=1.2, rm=-26, hl=-22, duck=1, **vk(1800, 3)),
        "af": d(lv=-22, eq=[H(100), ("pk", 220, -2, 1)], w=1.0, pan=.25, rm=-22, pl=-19, hl=-22, **vk(2500, 2)), "ac": d(lv=-25, eq=[H(180), ("pk", 230, -2.5, 1), ("hs", 7500, -1)], w=1.2, rm=-25, pl=-25, **vk(2700, 3)), "lc": d(lv=-23.5, eq=[H(160), ("hs", 7500, -1)], w=.9, pan=-.4, rm=-23, pl=-18, hl=-20, au={"学者の地図": 1.5, "鏡": 1, "氷が鳴る": 1.5}, **vk(2500, 3)), "am": d(lv=-18.5, eq=[H(180)], w=1.1, pl=-17, hl=-17), "wl": d(lv=-22.5, eq=[H(120), ("pk", 260, -2, 1)], w=.45, pan=-.8, rm=-24, pl=-24, au={"あふれる": 1}, **vk(2500, 5)), "wr": d(lv=-23, eq=[H(100), ("pk", 300, -2, 1), ("pk", 3200, -1.5, 1), ("hs", 9000, -1.5)], w=.45, pan=.8, rm=-25, pl=-25, au={"あふれる": 1}, **vk(2500, 5)), "ld": d(lv=-17.5, eq=[H(180), ("pk", 3000, -1.5, 1), ("hs", 7000, -2)], pan=.08, w=.8, rm=-24, pl=-16, hl=-18),
        "gn": d(lv=-28, eq=[H(500)], w=1.2, pan=.3, pl=-13, hl=-12, au={"五十年": 1, "近づく": 1, "長い夕方": 1, "日が沈む": 2}), "bell": d(lv=-28.5, eq=[H(400)], pl=-15, hl=-16), "ice": d(lv=-25, eq=[H(700)], w=1.2, pl=-14, hl=-13), "met": d(lv=-24, eq=[H(200), ("hs", 6000, -3)], w=1.2, pl=-16, hl=-14), "imp": d(lv=-19, w=1.1, hl=-16), "_verbduck": dict(pl=1.5, hl=1.5, rm=.5)} | ({} if vocal else {"mel": d(lv=-18, pl=-16, hl=-19)})
VOX = dict(vx=VX, main="voc", duo=[("dbl1", -10.5, -.85, .2), ("dbl2", -10.5, .85, .2)], hold=2.5, bright=0, air=-17, back=[("voc2", 7.5, .75), ("voc3", 9, .85)], target={"*": 1.4, "約束": 2, "坂": 2.2, "学者の地図": 2.0, "十年二十年": 2.0, "鏡": 1.8, "氷が鳴る": 1.8, "おかえり": 2.4, "長い夕方": 2.0, "日が沈む": 2.0}, plate={"*": -18, "約束": -13, "坂": -15, "おかえり": -14, "日が沈む": -14}, hall={"*": -23, "約束": -13, "坂": -18, "十年二十年": -20, "おかえり": -16, "日が沈む": -16})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
songrun.main(globals())
