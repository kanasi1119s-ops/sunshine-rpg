#!/usr/bin/env python3
# U18-11「satellite」（仮。曲名は人間が決めた）— 重音テト（英語音源）。187・ト長調 →（ふり向いて）→ ト短調 → 変ロ長調
# 2026-12-31 17:49 人間「英語で歌う曲を作りますか。satelliteという曲にしましょう。ゴーストライターみたいな曲調にしましょう。今回は和訳でお願いします。あと部分的にゴスペルチョップスを入れましょう。」／17:51「調声、ミックスダウンも必ず行ってください」
#   ゴーストライターに似せるもの（感じだけ）: 速い生のバンドとピアノ・物語のように進む歌詞・かくした本当の気持ち・場面が変わる時のハイハットの「開いて閉じる」・短3度上への転調
#   同じにしないもの: 旋律・和音・リズムの形・場面の並び・始まりと終わり・しかけ（あちらは、行の頭の文字と、子音のない声）
# ひと言: いつも笑った顔だけを見せて、きみのまわりを回っている。見せたことのない裏側は、きみをかばって受けた石の傷だらけ。はじめて、ふり向く歌
# この曲だけの決まり:
#   ① 187 では、1小節が 1.283 秒。月と地球のあいだ（平均 38万4400km）を、光や電波が渡る時間（1.282 秒）と同じ。歌うと、いつもちょうど1小節おくれて、「遠くのピアノ」が同じ旋律を返す（こだま）。さいごの「Hello?」にだけ、1小節あとに、返事が来る
#   ② どの場面の旋律も、和音も、同じ1つの音（ト長調の3番目＝シ。笑った顔の音）に帰る。和音は、シをのこしたまま、下だけが回る（G・Fmaj7♯11・Em7・Cmaj7・Am9・Bm7・D6）。裏側では、その音だけが半音下がる（シ♭）。さいごは、変ロ長調の3番目（レ）
#      前奏は、その1つの音だけで、モールス信号の「HELLO」を打つ（16分音符を1つの点にすると、49 ＝ ちょうど3小節）
#   ③ 離れていく場面では、低い音が1小節に1歩ずつ、12歩 下りて、旋律のとぶ広さも、1行ごとに広がる（2度 → 3度 → 4度 → 5度 → 6度 → 7度）。「まだ近くにいるうちに」で、同じ音にもどる
#   ④ ゴスペル・チョップスは、前奏の入り・場面が変わる所・石がぶつかる8小節（見せ場）・裏側の「石」のアクセントだけ。間奏の石が何だったのかは、裏側の歌詞で分かる
#   ⑤ 曲名と、「moon」という言葉は、歌詞に出さない
# 使わないもの: 手拍子・ジャズ・上がっていく効果音・フルートの音・ブリッジミュートの刻み・だんだんせまる追いかけっこ（ムーンサルト）・ドロップ
# 使い方: python3 u18_11_satellite.py sing [voc…] | fx | render [パート…] | mix 出力.flac | scenes 曲.flac | loo 場面 | clash。ONLY=場面,場面
from pk_lib import *
TITLE = "satellite（仮）"; BPM = 187; SEED = 1811
SC = [("呼びかけ", 6), ("前奏", 12), ("九時半", 16), ("片側1", 8), ("サビ1", 16), ("間奏", 8), ("波", 16), ("片側2", 8), ("聞こえない", 4), ("サビ2", 12), ("離れる", 12), ("まだ近く", 4), ("石", 8), ("ふり向く", 4), ("裏側", 16), ("見せる", 8), ("サビ3", 8), ("サビ4", 16), ("後奏", 10), ("返事", 6)]
ONLY = os.environ.get("ONLY", ""); SC = [x for x in SC if x[0] in ONLY.split(",")] if ONLY else SC
KIND = {"呼びかけ": "bridge", "前奏": "solo", "九時半": "verse", "片側1": "pre", "サビ1": "chorus", "間奏": "solo", "波": "verse", "片側2": "pre", "聞こえない": "chorus", "サビ2": "chorus", "離れる": "bridge", "まだ近く": "bridge", "石": "solo", "ふり向く": "bridge", "裏側": "drop", "見せる": "bridge", "サビ3": "chorus", "サビ4": "chorus", "後奏": "solo", "返事": "bridge"}
k = Kit(BPM, SC, KIND, os.environ.get("WORK") or "/tmp/song1811" + (f"o{len(ONLY)}" if ONLY else ""), seed=SEED, tail=3.5); s = k.s; AT, LEN, CH, FIN, z = k.AT, k.LEN, k.CH, k.FIN, k.z; nm = songvoc.nm; ON = lambda n: n in AT
# ============ 楽器 ============
PEDAL = []; HP = []      # HP＝遠いピアノの ペダル
for n, p in dict(kt="nakedsteel", gk="gospelsteel", gs="gospelsteel", bs=23, sub=36, sm="strumL", wl="wallL", wr="wallR", cr=42, ct=44, ol=136, ld="leadR", la="leadL", am=53, cs=138, g1=81, g2=81, gl=101, lt=140, oj=91, pad=84, cho=86, mel=88).items(): s.use(n, p, **(dict(opt=dict(echo=0)) if n == "oj" else {}))
s.use("pn", 62, ped=PEDAL); s.use("far", 78, ped=HP); s.use("nr", 67)      # pn＝バンドのピアノ・far＝遠くのピアノ（こだま）・nr＝すぐ近くのピアノ（さいごの返事）
# ============ 和音（どの和音にも、「笑った顔の音」シ が入っている。裏側では シ♭、さいごは レ） ============
R1 = "Gadd9 | Fmaj7#11 | Em7 | Cmaj7"; PRE = "Cmaj9 | D/C | Bm7 | Em7 | Am9 | G/B"
SB = "Gadd9 | Fmaj7#11 | Em7 | Cmaj7 | Am9 | Bm7 | D6 | G/B | Cmaj7 | D/C | Bm7 | Em7 | Am9 | Gmaj7/B | Cmaj7 | D6"
CHD = {"呼びかけ": "Gadd9 | Gadd9 | Gadd9 | Gadd9 | Cmaj9 | D6", "前奏": f"{R1} | {R1} | Am9 | Bm7 | D6 | Gadd9",
       "九時半": "Gadd9 | Gadd9 | Em7 | Em7 | Cmaj7 | Cmaj7 | Am7 | D6 | Gadd9 | Fmaj7#11 | Em7 | Cmaj7 | Am9 | Bm7 | Cmaj9 | D6", "片側1": f"{PRE} | C6 | D7sus4", "サビ1": SB,
       "間奏": "Em7 | Cmaj7 | Gadd9 | Fmaj7#11 | Em7 | Cmaj7 | Am9 | D6", "波": "Cmaj9 | Cmaj9 | Bm7 | Bm7 | Am9 | Am9 | Gmaj7 | Fmaj7#11 | Am9 | Cmaj9 | Bm7 | Em7 | Am9 | Bm7 | Cmaj9 | D6",
       "片側2": f"{PRE} | Cmaj7 | D7sus4", "聞こえない": " | ".join(SB.split(" | ")[:4]), "サビ2": " | ".join(SB.split(" | ")[4:]),
       "離れる": "Gmaj9 | Gmaj9/F# | Em9 | Em7/D | Cmaj7#11 | Cmaj7#11/B | Am9 | Am9/G | Fmaj7#11 | Em7 | Am9/D | Cmaj7", "まだ近く": "Cmaj9 | Gmaj7/B | Am9 | D7sus4",      # 低い音が、1小節に1歩ずつ、12歩 下りる
       "石": "E5 | E5 | F5 | E5 | G5 | F5 | E5 | E5", "ふり向く": "Gadd9 | Gadd9 | Gadd9 | Gm9",
       "裏側": "Gm9 | Ebmaj7 | Cm9 | Gm/Bb | Abmaj9 | Ebmaj7/G | F7sus4 | Bbmaj7 | Ebmaj7 | F7sus4 | Bbmaj7/D | Gm7 | Cm9 | Ebm6 | Bb/F | F7sus4",
       "見せる": "Bbadd9 | Abmaj7#11 | Gm7 | Ebmaj7 | Cm9 | Dm7 | F6 | Bb/D", "サビ3": "Ebmaj7 | F/Eb | Dm7 | Gm7 | Cm9 | Bbmaj7/D | Ebmaj7 | F6",
       "サビ4": "Bbadd9 | Abmaj7#11 | Gm7 | Ebmaj7 | Cm9 | Bb/D | Ebmaj7 | F6 | Gm7 | Abmaj7#11 | Ebmaj7 | Bb/D | Cm9 | F7sus4 | Ebmaj9 | Bbadd9",
       "後奏": "Bbadd9 | Abmaj7#11 | Gm7 | Ebmaj7 | Bbadd9 | Abmaj7#11 | Gm7 | Ebmaj7 | Bbadd9 | Bbadd9", "返事": "Bbadd9 | Bbadd9 | Ebmaj9 | Bbadd9 | Bbadd9 | Bbadd9"}
k.chords({n: c for n, c in CHD.items() if ON(n)})
# ============ 歌（英語）。音名＋音節（読むためだけ）＋拍。発音は、下の WORDS から順番に当てる ============
R8 = lambda n: " | ".join(["r4"] * n)
SING = {
    "呼びかけ": "A4hel.5 E5lo1.5 r2 | r4 | r.5 A4can.5 C#5you.5 B4hear.5 C#5me1.5 r.5 | r4 | r4 | r4",
    "九時半": "r.5 E4at.5 F#4nine1 A4o.5 A4clock1.5 | F#4you.5 A4look1 B4for.5 C#5me1.5 r.5 | r.5 E4im.5 F#4right1 A4on.5 B4time1.5 | A4i.5 B4al1 A4ways.5 C#5am1.5 r.5 | "
              "r.5 F#4a.5 A4lit.5 A4tle.5 C#5light1.5 B4a.5 | C#5cross1 A4your.5 F#4room2 r.5 | r.5 F#4a.5 A4lit.5 B4tle.5 D5more1.5 C#5a.5 | B4cross1 A4your.5 C#5hands2 r.5 | "
              "C#5you.5 E5wave1 C#5at.5 B4me1.5 B4you.5 | C#5say1 B4good.5 C#5night2 r.5 | C#5you.5 E5say1 C#5i.5 B4have1.5 B4the.5 | C#5kin1 C#5dest.5 E5face2 r.5 | "
              "r.5 D5and.5 D5so.5 C#5i.5 B4smile1.5 B4and.5 | C#5so.5 B4i.5 G#4stay2 r1 | r.5 A4the.5 C#5same1 C#5old.5 C#5smile1.5 | A4the.5 C#5same1 C#5old.5 C#5place1.5 r.5",
    "片側1": "r.5 A4but.5 B4you.5 C#5have.5 E5on1 D5ly1 | C#5seen1 B4one.5 C#5side2 r.5 | r.5 G#4i.5 B4nev.5 B4er.5 E5let1 D5you1 | C#5see1 B4the.5 A4rest2 r.5 | "
             "r.5 D5and.5 D5if.5 C#5you.5 F#5knew2 | E5whats1 C#5o.5 B4ver.5 C#5there1.5 r.5 | r.5 D5would.5 C#5you.5 D5still1 D5say1.5 | C#5good.5 B4night2.5 r1",
    "サビ1": "A4hel.5 E5lo1.5 A4hel.5 C#5lo1.5 | r.5 D5im.5 C#5o1 B4ver.5 C#5here1.5 | A4hel.5 E5lo1.5 A4hel.5 C#5lo1.5 | r.5 F#5im.5 E5al1 D5ways.5 C#5near1.5 | "
             "r.5 B4id.5 D5tell1 C#5you1 B4but1 | B4the.5 C#5words1 B4a.5 E5rrive2 | B4a.5 C#5lit.5 B4tle.5 E5la1 D5ter1 C#5ev.5 | B4ery.5 C#5time2.5 r1 | "
             "A4hel.5 F#5lo1.5 A4hel.5 C#5lo1.5 | D5dont1 E5close1 D5your.5 B4eyes1.5 | r.5 C#5theres.5 E5one1 F#5more.5 E5thing1.5 | D5ive.5 C#5nev.5 D5er.5 C#5said2 r.5 | "
             "r.5 B4i.5 D5on1 C#5ly.5 B4ev.5 A4er1 | B4show1 C#5the.5 E5side2 r.5 | r.5 C#5and1 F#5smile1.5 E5at1 | D5you1 B4in.5 C#5stead2 r.5",
    "波": "F#4you.5 A4love1 B4the.5 D5sea2 | C#5you.5 B4al1 A4ways.5 F#4did1.5 r.5 | E4you.5 G#4leave1 B4your.5 C#5shoes1.5 B4up.5 | G#4on.5 F#4the.5 E4sand2 r1 | "
          "F#4and.5 A4when1 B4the.5 D5wa1 C#5ter1 | B4finds1 A4your.5 C#5feet2 r.5 | r.5 A4you.5 C#5nev1 B4er.5 A4know1.5 | G#4its.5 A4on.5 B4ly.5 C#5me2 r.5 | "
          "F#4i.5 B4pulled1 A4the.5 D5whole1 D5wide1 | F#5o1 E5cean.5 D5up2 r.5 | r.5 B4to.5 C#5have1 B4a.5 E5way1.5 | B4to.5 C#5hold1 B4you.5 A4close1.5 r.5 | "
          "r.5 D5and.5 F#5then1 D5you.5 C#5turn1 B4and.5 | C#5run1 B4a.5 G#4way2 r.5 | r.5 A4you.5 D5smile1.5 C#5and.5 C#5say1 | B4the.5 C#5wa.5 B4ters.5 C#5cold2 r.5",
    "片側2": "r.5 A4youve.5 C#5on1 B4ly.5 A4seen1.5 | E5me.5 D5from.5 C#5one1 C#5side1.5 r.5 | r.5 G#4you.5 B4ne.5 B4ver.5 E5ask2 | C#5i.5 C#5ne.5 B4ver.5 A4say2 r.5 | "
             "r.5 D5it.5 F#5is.5 E5nt1 D5pret1 C#5ty.5 | B4o1 A4ver.5 C#5there2 r.5 | r.5 D5you.5 F#5might1 E5just.5 D5look1.5 | C#5a.5 B4way2.5 r1",
    "聞こえない": "A4hel.5 E5lo1.5 A4hel.5 C#5lo1.5 | r.5 D5im.5 C#5o1 B4ver.5 C#5here1.5 | A4hel.5 E5lo1.5 A4hel.5 C#5lo1.5 | F#5you.5 E5can1 D5not1 C#5hear1.5",
    "サビ2": "r.5 B4im.5 D5call1 C#5ing1 B4but1 | B4the.5 C#5words1 B4a.5 E5rrive2 | B4a.5 C#5lit.5 B4tle.5 E5la1 D5ter1 C#5ev.5 | B4ery.5 C#5time2.5 r1 | A4hel.5 F#5lo1.5 A4hel.5 C#5lo1.5 | r.5 D5be.5 E5fore1 D5you.5 B4sleep1.5 | r.5 C#5theres.5 E5one1 F#5more.5 E5thing1.5 | D5to.5 C#5tell1 B4you.5 C#5first1.5 r.5 | r.5 B4i.5 D5kept.5 C#5my.5 D5pro1.5 B4mise.5 | C#5all1 B4this.5 E5time2 r.5 | r.5 C#5and.5 F#5it.5 E5was.5 D5nev1 B4er1 | B4ea1 C#5sy2 r1",
    "離れる": "r1 C#5an.5 B4inch1.5 C#5and.5 B4a.5 | C#5half1 B4a.5 C#5year2 r.5 | r1 C#5youd.5 A4ne.5 C#5ver.5 A4feel1 C#5it.5 | r.5 A4would1 C#5you1.5 r1 | "
              "r1 C#5the.5 G#4way1 C#5your.5 G#4fing1 | C#5er.5 G#4nails1 C#5grow2 r.5 | r1 C#5lit.5 F#4tle.5 C#5by.5 F#4lit.5 C#5tle1 | F#4i1 C#5go2.5 r.5 | "
              "r.5 C#5one.5 E4day1 C#5ill.5 E4be1 C#5a.5 | E4lit.5 C#5tle.5 E4dot2 r1 | C#5youll1 D4ne.5 C#5ver.5 D4know1 C#5that1 | D4it1 C#5was.5 D4me2 r.5",
    "まだ近く": "r1 C#5so.5 C#5to.5 C#5night2 | C#5while.5 C#5im.5 C#5still1 C#5close1.5 r.5 | r1 C#5near1 C#5e.5 D5nough1.5 | C#5to.5 E5see3 r.5",
    "ふり向く": "r1 C#5look1 B4at.5 C#5me1.5 | r4 | r.5 C#5im.5 C#5turn1 C#5ing.5 C#5round.5 C5~1 | C5~1 r3",
    "裏側": "C5this1 B4is.5 A4the.5 E5side1.5 r.5 | D5i.5 C5ne.5 B4ver.5 C5showed2 r.5 | r.5 D5its.5 F5full1 E5of.5 D5holes1.5 | D5its.5 E5full1 D5of.5 C5scars1.5 r.5 | "
            "r.5 D5and.5 F5ev.5 D5ery.5 C5ones1.5 A4a.5 | C5fall1 A4ing.5 C5stone2 r.5 | r.5 C5that1 D5ne.5 C5ver.5 D5got1 C5to.5 | E5where1 D5you.5 C5are2 r.5 | "
            "r.5 C5i.5 F5stopped1 E5them.5 C5all1.5 | C5i.5 G5stopped1 F5them.5 D5all1.5 r.5 | r.5 D5you.5 E5slept1 D5right1 B4through1 | B4you.5 C5ne.5 B4ver.5 A4knew2 r.5 | "
            "r.5 D5and.5 F5ev.5 E5ery.5 D5mark1 C5you1 | D5see1 C5on.5 C5me2 r.5 | r.5 G4is.5 E5one1 D5that.5 E5nev1 D5er.5 | G5fell1 E5on.5 E5you2 r.5",
    "見せる": "C5hel.5 G5lo1.5 C5hel.5 E5lo1.5 | r.5 F5so.5 E5here1 D5i.5 E5am1.5 | r.5 C5with.5 G5all1 E5of.5 C5the.5 E5scars1 | A5i1 G5nev.5 E5er.5 C5showed1.5 r.5 | r.5 D5you.5 F5nev.5 E5er.5 D5screamed2 | D5you.5 E5nev.5 D5er.5 G5ran2 r.5 | r.5 D5you.5 F5raised1.5 E5your.5 D5hand1 | F5and.5 E5you.5 E5waved1 E5back1.5 r.5",
    "サビ3": "C5hel.5 A5lo1.5 C5hel.5 E5lo1.5 | r.5 F5im.5 G5leav1 F5ing.5 D5still1.5 | r.5 E5an.5 G5inch1 E5and.5 D5a.5 E5half1 | D5its.5 C5noth.5 D5ing.5 C5at.5 E5all1.5 r.5 | r.5 D5but.5 F5now1 E5you.5 D5know1.5 | C5that.5 E5one1 D5is.5 G5me1.5 r.5 | r.5 E5youll.5 A5find1.5 G5me1 F5af.5 | D5ter.5 E5all3 r.5",
    "サビ4": "C5hel.5 G5lo1.5 C5hel.5 E5lo1.5 | r.5 D5im.5 F5in1 D5your.5 E5sky1.5 | r.5 C5and.5 E5when.5 D5the.5 G5tide1.5 E5is.5 | D5at.5 C5your.5 E5door2.5 r.5 | "
             "r.5 D5its.5 F5on1 E5ly.5 D5me1 r.5 | D5its.5 G5on1 F5ly.5 E5me1.5 r.5 | r.5 E5im.5 A5reach1 G5ing.5 F5for1 E5the.5 | D5shore3 r1 | "
             "r.5 C5when.5 D5im.5 D5a.5 E5mil1 D5lion1 | C5miles1 D5a.5 E5way2 r.5 | r.5 C5and.5 E5i.5 D5am.5 C5just1.5 A4a.5 | C5point1 D5of.5 E5light2 r.5 | "
             "C5hel.5 A5lo1.5 C5hel.5 G5lo1.5 | r.5 F5ill.5 G5still1 F5be.5 E5here1.5 | r.5 E5ill.5 G5be1 E5here.5 F5ev1 E5ery.5 | E5night3.5 r.5",
    "返事": "C5hel.5 G5lo1.5 r2 | r4 | r4 | r4 | r4 | r4"}
for n in SC:
    if n[0] not in SING: SING[n[0]] = R8(n[1])
CH1 = """Hello hello I'm over here | Hello hello I'm always near | I'd tell you but the words arrive | A little later every time | Hello hello don't closeV your eyes | There's one more thing I've never said | I only ever show the side | And smile at you instead"""
CH2 = """Hello hello I'm over here | Hello hello you cannot hear"""; CH2B = """I'm calling but the words arrive | A little later every time | Hello hello before you sleep | There's one more thing to tell you first | I kept my promise all this time | And it was never easy"""
WORDS = {
    "呼びかけ": "Hello | Can you hear me",
    "九時半": "At nine oclock you look for me | I'm right on time I always am | A little light across your room | A little more across your hands | You wave at me you say good night | You say I have the kindest face | And so I smile and so I stay | The same old smile the same old place",
    "片側1": "But you have only seen one side | I never let you see the rest | And if you knew what's over there | Would you still say good night", "サビ1": CH1,
    "波": "You love the sea you always did | You leave your shoes up on the sand | And when the water finds your feet | You never know it's only me | I pulled the whole wide ocean up | To have a way to hold you close | And then you turn and run away | You smile and say the water's cold",
    "片側2": "You've only seen me from one side | You never ask I never say | It isn't pretty over there | You might just look away", "聞こえない": CH2, "サビ2": CH2B,
    "離れる": "An inch and a half a year | You'd never feel it would you | The way your fingernails grow | Little by little I go | One day I'll be a little dot | You'll never know that it was me", "まだ近く": "So tonight while I'm still close | Near enough to see",
    "ふり向く": "Look at me | I'm turning round",
    "裏側": "This is the side I never showed | It's full of holes it's full of scars | And every one's a falling stone | That never got to where you are | I stopped them all I stopped them all | You slept right through you never knew | And every mark you see on me | Is one that never fell on you",
    "見せる": "Hello hello so here I am | With all of the scars I never showed | You never screamed you never ran | You raised your hand and you waved back",
    "サビ3": "Hello hello I'm leaving still | An inch and a half it's nothing at all | But now you know that one is me | You'll find me after all",
    "サビ4": "Hello hello I'm in your sky | And when the tide is at your door | It's only me it's only me | I'm reaching for the shore | When I'm a million miles away | And I am just a point of light | Hello hello I'll still be here | I'll be here every night",
    "返事": "Hello"}
PH = {}      # 単語 → 音節ごとの発音（記号は tools/singer/sing_en.py）
for x in """a:@ about:@|b.aU.t across:@|k.r.O.s after:{.f|t.3 all:O.l always:O.l|w.eI.z are:A.r am:{.m an:{.n and:@.n arrive:@|r.aI.v as:{.z ask:{.s.k at:{.t away:@|w.eI back:b.{.k be:b.i before:b.I|f.O.r but:b.V.t by:b.aI calling:k.O|l.I.N can:k.{.n cannot:k.{|n.A.t caught:k.O.t close:k.l.oU.s closev:k.l.oU.z cold:k.oU.l.d crack:k.r.{.k crater:k.r.eI|t.3 curtain:k.3|t.@.n
day:d.eI did:d.I.d didn't:d.I|d.@.n don't:d.oU.n.t door:d.O.r dot:d.A.t drifting:d.r.I.f|t.I.N enough:I|n.V.f ever:E|v.3 every:E.v|r.i eyes:aI.z face:f.eI.s fall:f.O.l falling:f.O|l.I.N fast:f.{.s.t feel:f.i.l feet:f.i.t find:f.aI.n.d finds:f.aI.n.d.z fingernails:f.I.N|g.3|n.eI.l.z first:f.3.s.t for:f.O.r full:f.U.l go:g.oU good:g.U.d got:g.A.t grow:g.r.oU guess:g.E.s
half:h.{.f hand:h.{.n.d hands:h.{.n.d.z has:h.{.z have:h.{.v hello:h.@|l.oU hear:h.I.r here:h.I.r hold:h.oU.l.d holes:h.oU.l.z hurt:h.3.t i:aI i'd:aI.d i'll:aI.l i'm:aI.m i've:aI.v if:I.f inch:I.n.tS instead:I.n|s.t.E.d is:I.z isn't:I|z.@.n it:I.t it's:I.t.s just:dZ.V.s.t keep:k.i.p kept:k.E.p.t kindest:k.aI.n|d.@.s.t knew:n.u know:n.oU
later:l.eI|t.3 laugh:l.{.f leave:l.i.v leaving:l.i|v.I.N light:l.aI.t little:l.I|t.@.l look:l.U.k love:l.V.v mark:m.A.r.k me:m.i more:m.O.r moves:m.u.v.z my:m.aI near:n.I.r never:n.E|v.3 night:n.aI.t nine:n.aI.n now:n.aU ocean:oU|S.@.n of:@.v old:oU.l.d on:A.n one:w.V.n one's:w.V.n.z only:oU.n|l.i other:V|D.3 out:aU.t over:oU|v.3 past:p.{.s.t place:p.l.eI.s point:p.OI.n.t pretty:p.r.I|t.i promise:p.r.A|m.@.s pulled:p.U.l.d
raised:r.eI.z.d reaching:r.i|tS.I.N right:r.aI.t room:r.u.m round:r.aU.n.d run:r.V.n said:s.E.d same:s.eI.m sand:s.{.n.d say:s.eI scars:s.k.A.r.z scream:s.k.r.i.m sea:s.i see:s.i seen:s.i.n shiver:S.I|v.3 shoes:S.u.z shore:S.O.r should:S.U.d show:S.oU showed:S.oU.d side:s.aI.d sight:s.aI.t sleep:s.l.i.p slept:s.l.E.p.t small:s.m.O.l smile:s.m.aI.l smiles:s.m.aI.l.z so:s.oU some:s.V.m something:s.V.m|T.I.N stay:s.t.eI still:s.t.I.l stone:s.t.oU.n
tell:t.E.l that:D.{.t the:D.@ them:D.E.m there:D.E.r there's:D.E.r.z this:D.I.s thousand:T.aU|z.@.n.d through:T.r.u tide:t.aI.d time:t.aI.m to:t.u tonight:t.@|n.aI.t stopped:s.t.A.p.t miles:m.aI.l.z oclock:@|k.l.A.k from:f.r.V.m thing:T.I.N then:D.E.n turn:t.3.n more:m.O.r at2:{.t all2:A.l the2:D.i rest:r.E.s.t let:l.E.t letting:l.E|t.I.N might:m.aI.t was:w.V.z easy:i|z.i fell:f.E.l craters:k.r.eI|d.3.z cracks:k.r.{.k.s screamed:s.k.r.i.m.d ran:r.{.n nothing:n.V|T.I.N in:I.n sky:s.k.aI million:m.I.l|j.@.n slow:s.l.oU turning:t.3|n.I.N up:V.p was:w.V.z water:w.O|t.3 water's:w.O|t.3.z wave:w.eI.v waved:w.eI.v.d way:w.eI what's:w.V.t.s when:w.E.n where:w.E.r which:w.I.tS while:w.aI.l whole:h.oU.l wide:w.aI.d with:w.I.T words:w.3.d.z would:w.U.d year:j.I.r years:j.I.r.z you:j.u you'd:j.u.d you'll:j.u.l you've:j.u.v your:j.O.r""".split():
    a_, b_ = x.split(":", 1); PH[a_] = b_.split("|")
SAY = {      # 行ごとの言い方。いろいろに歌わせて（テイク選び）、バンドの中で、いちばん言葉になったものを選んだ（w＝単語の発音・link 0＝つなげずに言う・con＝子音の長さ・fm＝口の形・dr＝音程の線の深さ・el＝子音の多い所で前の短い音がゆずる量・cl＝はじける音の前に口を閉じる間）
    "呼びかけ": {1: {"con": 0.72}},
    "九時半": {0: {"el": 1.0}, 1: {"w": {"always": "A.l|w.eI.z"}}, 2: {"con": 0.5}, 3: {"el": 1.0}, 4: {"con": 0.72}, 5: {"el": 1.0}, 6: {"w": {"i": "A"}, "el": 1.0}, 7: {"el": 1.4, "cl": 1.5, "link": 0}},
    "片側1": {0: {"con": 0.72}, 2: {"el": 1.0, "dr": 0.4}, 3: {"el": 1.0}},
    "サビ1": {0: {"dr": 0.45}, 1: {"w": {"always": "O.l|w.I.z"}, "el": 1.0}, 2: {"el": 1.0, "dr": 0.4}, 3: {"el": 1.0}, 5: {"w": {"one": "w.A.n"}, "el": 1.0}, 6: {"w": {"the": "D.V", "i": "A"}, "el": 1.0}},
    "波": {0: {"w": {"always": "A.l|w.eI.z"}}, 1: {"w": {"the": "D.V", "on": "O.n"}, "el": 1.0}, 2: {"el": 1.0, "fm": 1.1, "dr": 0.7}, 4: {"link": 0}, 5: {"dr": 0.45}, 6: {"w": {"you": "j.U", "and": "@.n.d"}, "el": 1.0}, 7: {"w": {"the": "D.V"}, "el": 1.0}},
    "片側2": {0: {"w": {"one": "w.A.n"}, "el": 1.0}, 2: {"el": 1.0, "fm": 1.1, "dr": 0.7}},
    "サビ2": {1: {"el": 1.0}, 3: {"w": {"one": "w.A.n"}, "el": 1.0}, 5: {"el": 1.0, "fm": 1.1, "dr": 0.7}},
    "離れる": {0: {"w": {"and": "@.n.d"}, "el": 1.0}, 1: {"el": 1.0, "fm": 1.1, "dr": 0.7}, 2: {"w": {"your": "j.3"}, "el": 1.0}, 3: {"el": 1.0}, 4: {"w": {"i'll": "A.l", "one": "w.A.n"}, "el": 1.0}, 5: {"w": {"that": "D.E.t"}, "el": 1.0}},
    "まだ近く": {0: {"el": 1.0, "dr": 0.4}, 1: {"el": 1.0}},
    "ふり向く": {1: {"fm": 1.0}},
    "裏側": {0: {"w": {"the": "D.V", "i": "A"}, "el": 1.0}, 1: {"el": 1.0, "fm": 1.1, "dr": 0.7}, 2: {"el": 1.0, "fm": 1.1, "dr": 0.7}, 4: {"w": {"them": "D.@.m"}, "el": 1.0}, 5: {"fm": 1.0, "el": 1.0}, 7: {"el": 1.0, "fm": 1.1, "dr": 0.7}},
    "見せる": {1: {"el": 1.0, "fm": 1.1, "dr": 0.7}, 2: {"el": 1.0}, 3: {"el": 1.4, "cl": 1.5, "link": 0}},
    "サビ3": {0: {"el": 1.4, "cl": 1.5, "link": 0}, 1: {"dr": 0.45, "el": 1.0}, 3: {"el": 1.0, "dr": 0.4}},
    "サビ4": {0: {"w": {"i'm": "A.m"}, "el": 1.0}, 1: {"w": {"your": "j.3", "and": "@.n.d"}}, 3: {"con": 0.72, "el": 1.0}, 4: {"w": {"i'm": "A.m"}, "el": 1.0}, 6: {"el": 1.0, "dr": 0.4}}}
sys.path.append(ROOT + "/tools/singer"); import sing_en
KEY = -2; EMAP = []; DRM = []      # 譜面はイ長調で書いて、2つ下げて、ト長調で歌う（低いほうが、言葉がよく聞こえた: 58 → 63 %）
def sung_en(D, Wd):
    o = []
    for n, t in D.items():
        if not ON(n): continue
        P = []; LN_ = [q.split() for q in Wd.get(n, "").split("|")]
        for j_, W_ in enumerate(LN_): a = SAY.get(n, {}).get(j_, {}).get("w", {}); P += [(("_" if i == 0 else "") + p, j_) for w in W_ for i, p in enumerate(a[w.lower()].split("|") if w.lower() in a else PH[w.lower()])]
        L = t.split("|"); q = 0.0; j = 0; assert len(L) == k.LEN[n], (n, "小節の数", len(L), k.LEN[n]); G = {}
        for i, bar in enumerate(L):
            for w in bar.split():
                if w[0] == "r": q += float(w[1:]); continue
                m = re.match(r"([A-G][#b]?\d)([a-z']*|~)([\d.]+)$", w); assert m, (n, i, w)
                if m[2] == "~": G[P[j - 1][1]].append((AT[n] * 4 + q, float(m[3]), n2m(m[1]) + KEY, "ー"))
                else: assert j < len(P), (n, i, w, "ことばが足りない"); G.setdefault(P[j][1], []).append((AT[n] * 4 + q, float(m[3]), n2m(m[1]) + KEY, P[j][0])); j += 1
                q += float(m[3])
            assert abs(q - (i + 1) * 4) < 1e-6, (n, "小節", i, "合計", round(q - i * 4, 3), bar.strip()); q = (i + 1) * 4.0
        assert j == len(P), (n, "ことばが あまった", j, len(P), P[j:j + 4])
        for j_, N in G.items():
            y = SAY.get(n, {}).get(j_, {}); o += sing_en.link(N) if y.get("link", 1) else N; a_, z_ = N[0][0], N[-1][0] + N[-1][1]; e = {b_: y[c_] for c_, b_ in (("con", "enCons"), ("fm", "formant"), ("el", "enElastic"), ("cl", "enClose")) if c_ in y}; e and EMAP.append([a_, z_, e]); "dr" in y and DRM.append((a_, z_, y["dr"]))
    return sorted(o)
NOTES = sung_en(SING, WORDS); EMAP.sort()
k.lead([e for e in NOTES])
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "notes": print(len(NOTES), "長さ", round(k.BARS * 4 * 60 / BPM, 1), "いちばん高い", songvoc.nm(max(e[2] for e in NOTES)), "低い", songvoc.nm(min(e[2] for e in NOTES))); sys.exit()
exec(compile(open(os.path.dirname(os.path.abspath(__file__)) + "/pk_parts.py").read(), "pk_parts.py", "exec"))
gA, gT, gM, gZ = (s.gtr(n, 80 + i) for i, n in enumerate(("la", "ct", "am", "cs")))
# ============ この曲の道具 ============
def SHU(c):      # かき鳴らしと、右の壁の形: ♯11 の和音は、上の短三和音だけ（低い根音と、となりでぶつからないように）。6 は、ふつうの三和音に（6度は、鐘と遠いピアノが鳴らす）
    r0 = split_(c)[0]; return {5: "x-x-x-4-5-3", 8: "x-x-x-5-4-3"}[r0] if "#11" in c else SH(re.sub(r"6(?=$|/)", "", c))
def PWU(c): return {5: "1-x-3-x-x-x", 8: "4-x-6-x-x-x"}[split_(c)[0]] if "#11" in c else PW(c)      # 左の壁: ♯11 の和音は、根音のオクターブだけ
def avr_(b):      # 右左のギターが根音を鳴らしている所の、のばす和音: 長7度をぬく。♯11 の和音では、根音と ♯11 をぬく
    o = []
    for c in k.cs(b): r0 = split_(c)[0]; o += [(r0 + 11) % 12, (r0 + 7) % 12] if "#11" in c else [r0] if "maj" in c else [(r0 + 3) % 12] if re.search(r"m9$", c) else []
    return tuple(o)
VN = sorted(NOTES); IM = []; ORB0 = AT.get("呼びかけ", 0); SMILE = lambda b: "Bb5" if k.where(b * 4 + .1)[0] == "裏側" else "D6" if k.where(b * 4 + .1)[0] in ("見せる", "サビ3", "サビ4", "後奏", "返事") else "B5"
def crash(b, q=0, c="C1", v=108): s.hit("gk" if c in ("CH", "SP") else "kt", b * 4 + q, c, v)
def ping(b, v=72, n=None, q=0.0, d=3.0):      # 笑った顔の音: 1小節に1回。左 → うしろ → 右 → 前と、8小節で1周する（きみのまわりを、回っている）
    th = 2 * np.pi * ((b - ORB0) % 8) / 8; x = np.sin(th); f = .86 + .14 * np.cos(th); L_, R_ = np.cos((x + 1) * np.pi / 4), np.sin((x + 1) * np.pi / 4); m = n2m(n or SMILE(b)); [s.add(st, b * 4 + q, d, m, v * f * g_) for st, g_ in (("g1", L_ ** .5), ("g2", R_ ** .5)) if g_ > .2]
def echo(n, a, z_, v=62, tr=12, st="far", d=4.0, vs=None):      # こだま: 歌の旋律が、ちょうど1小節おくれて、遠くから返ってくる。いまの和音や、いま歌っている音と半音でぶつかる音は、とどかない（とちゅうで消えた音）
    A, Z = (AT[n] + a) * 4, (AT[n] + z_) * 4; c = 0
    for q, L, p, w in VN:
        if not A - .01 <= q < Z - .01 or w == "ー": continue
        t = q + d; m = p + tr; C = pcs(k.at(min(k.BARS * 4 - .1, t + .01))); now = [y for x, l, y, _ in VN if min(x + l, t + L) - max(x, t) > .2]
        if (m % 12 not in C and any((m - x) % 12 == 1 for x in C)) or any((m - y) % 12 in (1, 11) for y in now): c += 1; continue
        s.add(st, t, L * 1.1, m, (vs(q) if vs else v) + (5 if t % 1 < .01 else 0) + RG.normal(0, 2.5))
    return c
MIR = {0: 9, 2: 7, 4: 6, 6: 4, 7: 2, 9: 0, 11: 11, 5: 5}      # 裏側のかげ: 歌の旋律を、シを鏡にして、上下さかさまに（同じ動きの、見えない側）
def mirror(n, a, z_, st, v=70, base=71, tr=0, g=None, d=.98):
    for q, L, p, w in VN:
        if not (AT[n] + a) * 4 - .01 <= q < (AT[n] + z_) * 4 - .01 or w == "ー": continue
        up = p - base; m0 = MIR.get(p % 12, p % 12); m = min((x for x in range(base - 14, base + 15) if x % 12 == m0), key=lambda x: abs(x - (base - up))) + tr
        C = pcs(k.at(q + .01))
        if m % 12 not in C and any((m - x) % 12 in (1, 11) for x in C): m = next(m + e for e in (-2, 2, -1, 1, -3, 3) if (m + e) % 12 in C)
        if g: S_ = 1 if m >= 71 else 2 if m >= 66 else 3 if m >= 60 else 4 if m >= 54 else 5; g.note(q, L * d, S_, m - TUNE[S_], v)
        else: s.add(st, q, L * d, m, v + RG.normal(0, 2))
def LN(g, b, spec, v=90, tr=0, beat=0.0, d=.97):      # ギターの単音。「/」＝下からすべって入る・「*」＝次の音まで はじいてつなぐ
    for q, L, n in spec_(spec):
        sl = n[0] == "/"; m = n2m(n.strip("/")) + tr; S_ = 1 if m >= 73 else 2 if m >= 67 else 3 if m >= 61 else 4 if m >= 55 else 5 if m >= 48 else 6; f = m - TUNE[S_]
        while f < 0: S_ += 1; f = m - TUNE[S_]
        x = b * 4 + beat + q; g.note(x, L * d, S_, f, v + (7 if x % 1 < .01 else 3 if x % .5 < .01 else -4) + RG.normal(0, 2), -2 if sl else 0, .06 if sl else 0.0)
def lead1(b, spec, v=90, beat=0.0, tr=0, g=None):
    for q, d, n in spec_(spec): m = n2m(n.strip("/")) + tr; S_ = 1 if m >= 74 else 2 if m >= 67 else 3 if m >= 62 else 4 if m >= 55 else 5; (g or gO).note(b * 4 + beat + q, d * .98, S_, m - TUNE[S_], v, -2 if n[0] == "/" else 0, .09 if n[0] == "/" else 0.0)
def stab(b, pat, v=92, g=None, strings=(4, 3, 2), sh=None):      # 短く切った和音
    N_ = len(pat); P = list(pat.replace("O", "D")); w = 2 if N_ == 16 else 1; [P.__setitem__(i + w, "-") for i, c in enumerate(pat) if c == "O" and i + w < N_ and all(P[i + 1 + x] == "." for x in range(w))]; seq(g or gC, b, ("".join(P),), v, sh or SHU, .006, .97, strings=strings)
LTX = {AT[n] + i: v for n, i, v in (("サビ1", 13, (6,)), ("サビ2", 9, (6,)), ("サビ3", 5, (9,)), ("サビ3", 6, (2,))) if ON(n)}      # うしろの光の和音: ハモリの声と、半音でぶつからないように
# モールス信号の「HELLO」: 16分音符を1つの点にすると、49 ＝ ちょうど3小節（と、16分1つ）。（はじまり, 長さ）
MORSE = [(0, 1), (2, 1), (4, 1), (6, 1), (10, 1), (14, 1), (16, 3), (20, 1), (22, 1), (26, 1), (28, 3), (32, 1), (34, 1), (38, 3), (42, 3), (46, 3)]
def hello(b, fn, a=0, z_=49): [fn(b * 4 + i / 4, l / 4, l > 1) for i, l in MORSE if a <= i < z_]
MK_ = lambda j: "".join("O" if any(i == j * 16 + x for i, _ in MORSE) else "." for x in range(16))      # 小節 j の、打つ所
RF = dict(a="B4:.5 D5:.5 B4:.5 A4:.25 G4:.25 B4:1 r:.5 G4:.25 A4:.25", b="B4:.75 E5:.75 D5:.5 B4:1 A4:.5 G4:.5", c="B4:.5 D5:.5 B4:.5 A4:.25 F#4:.25 E4:1 F#4:.5 A4:.5", d="B4:1.5 A4:.5 G4:1 r:1",
          e="C5:.75 B4:.75 A4:.5 E4:1 G4:.5 A4:.5", f="B4:.5 D5:.5 F#5:.5 D5:.5 B4:1 A4:.5 B4:.5", g="D5:.5 E5:.25 D5:.25 B4:.5 F#4:.5 B4:1 A4:.5 B4:.5", h="B4:3 r:1")      # 前奏のリフ。どの行も シ から出て、シ に帰る。1小節おくれの、追いかけっこの形で書いてある
def far(b, spec, v=72, tr=12, st="far"): PN(b, spec, v, tr=tr, st=st, g=1.05)
def bs1(b, spec, v=100, g=.94): PN(b, spec, v, st="bs", g=g)
def two(b, lh, rh, v=80): PN(b, lh, v - 4); PN(b, rh, v)      # ピアノ: 左手と右手
# ============ 1. 呼びかけ（声だけ → 1小節たつと、遠くのピアノが、同じ音で返す。月まで、光で1.28秒） ============
if ON("呼びかけ"):
    b0 = AT["呼びかけ"]; echo("呼びかけ", 0, 4, 74); [ping(b0 + i, 66) for i in (1, 2, 3, 4)]
    [ch("pad", b0 + i, "O_______________", 54 + 4 * i, 55, 72, 4, 1.0, avoid=av_(b0 + i)) for i in range(1, 6)]
    PN(b0 + 4, "C3,G3:4", 58); PN(b0 + 4, "r:1 D5:.5 B4:.5 G4:.5 D5:1.5", 62); PN(b0 + 5, "D3,A3:2", 66); b = b0 + 5
    gchop(b * 4 + 1.5, 4, "gsgs1ss!S1k", -26, 8); s.dr("kt", b, v=.8, O="....x...........", H="......x.........")
# ============ 2. 前奏（1つの音だけの「HELLO」。和音のほうが、下で回る → ゴスペル・チョップスが返事をする → 追いかけるリフ） ============
if ON("前奏"):
    b0 = AT["前奏"]
    hello(b0, lambda q, L, da: (gA.note(q, L * (1.0 if da else .8), 2, 12, 112 if da else 104, -2 if da else 0, .05 if da else 0), gL.note(q, L * (1.0 if da else .8), 1, 19, 104 if da else 97, -2 if da else 0, .05 if da else 0), s.add("pn", q, L * (1.15 if da else .9), 71, 98 if da else 90), s.add("pn", q, L * (1.15 if da else .9), 83, 104 if da else 95)))
    WL = ("D.........D...D.", "..........D.....", "......D...D...D.")
    for j in range(3):
        b = b0 + j; dr(b, 1.1, K=MK_(j), S=("....O.......O...", "....O.......O...", "....O...O...O.o.")[j], O=("x...x...x...x...", "x...x...x...x...", "x...x...x...x...")[j]); wall(b, (WL[j],), 104); seq(gS, b, (WL[j],), 92, SHU)
        r = k.rt(k.at(b * 4), 28); hello(b0, lambda q, L, da: s.add("bs", q, L * (1.0 if da else .85), k.rt(k.at(q + .01), 28) + (12 if da and q % 4 > 2 else 0), 108 if da else 101), j * 16, j * 16 + 16)
    b = b0 + 3; wall(b, ("D...-...........",), 104); seq(gS, b, ("D...-...........",), 92, SHU); bs1(b, "C2:1 r:3", 108); dr(b, 1.1, K="O...............", C2="O..............."); gchop(b * 4 + 1, 4, "!S1k2k!S3k4k5k", 2, 10, 0, "gs")
    [crash(b0 + i, 0, c, v) for i, c, v in ((0, "C1", 122), (1, "C2", 104), (2, "C1", 108), (4, "C1", 122), (6, "C2", 106), (8, "C1", 114), (10, "C2", 110))]; [ping(b0 + i, 84) for i in range(12) if i != 9]; IM.append((b0 * 4, 31, -5))
    P8 = "abcdefgh"; BL = ("G2:1 r:.25 G2:.25 D3:.5 G2:.5 r:.5 B2:.5 A2:.5", "F2:1 r:.25 F2:.25 C3:.5 F2:.5 r:.5 A2:.5 G2:.5", "E2:1 r:.25 E2:.25 B2:.5 E2:.5 r:.5 G2:.5 D2:.5", "C2:1 r:.25 C2:.25 G2:.5 C3:.5 B2:.5 G2:.5 E2:.5",
                          "A1:1 r:.25 A1:.25 E2:.5 A2:.5 r:.5 G2:.5 A2:.5", "B1:1 r:.25 B1:.25 F#2:.5 B2:.5 r:.5 A2:.5 F#2:.5", "D2:.75 D2:.75 F#2:.5 A2:.5 D3:.5 C3:.5 A2:.5", "G2:1.5 r:.5 G2:.75 r:1.25")
    for i, x in enumerate(P8):
        b = b0 + 4 + i; octg(gO, b, RF[x], 90, -12 if x == "e" else 0); LN(gA, b, RF[x], 100); PN(b, RF[x], 84, tr=0); i and far(b, RF[P8[i - 1]], 86); bs1(b, BL[i], 104)
        wall(b, (("D.....D.D...D...", "D.....D.D...D.D.")[i % 2],) if i < 6 else ("D..D..D...D.D.D.",) if i == 6 else ("D.......D..-....",), 98); seq(gS, b, (("D..uD.u.D.uD.uDu", "D.uDu.D.uD.uD.D.")[i % 2],) if i < 7 else ("D.......D..-....",), 88, SHU)
        if i < 7: dr(b, 1.06, K=("O..O....O..O....", "O..O..O...O.....", "O..O....O..O..O.", "O..O..O...O.O...")[i % 4], S=("....O.......O...", "....O..-....O...", "....O.......O..-", "....O..-....O.-O")[i % 4] if i != 6 else "....O...O.O.O.OO", RD="O.x.o.x.O.x.o.x." if i != 6 else "O.x.o.x.........", T4="." if i != 3 else "..............O.")
    b = b0 + 11; hhf(b, "ラスト", 1.1)
# ============ 3. 九時半（夜の部屋。低い音が、部屋の中を ゆっくり回る。うたうと、1小節あとに、遠くから返ってくる） ============
if ON("九時半"):
    b0 = AT["九時半"]; far(b0, "B4:3 r:1", 74); echo("九時半", 0, 15, 60); [ping(b0 + i, 70 if i < 8 else 76) for i in range(16)]
    B1 = ("G2:1.5 r:.5 D2:.5 G2:1 B2:.5", "r:.5 D3:1 B2:.5 A2:.5 G2:1 F#2:.5", "E2:1.5 r:.5 B2:.5 E2:1 G2:.5", "r:.5 B2:1 G2:.5 F#2:.5 E2:1 D2:.5", "C2:1.5 r:.5 G2:.5 C3:1 B2:.5", "r:.5 G2:1 E2:.5 D2:.5 C2:1 B1:.5", "A1:1.5 r:.5 E2:.5 A2:.5 G2:.5 E2:.5", "D2:1 r:.5 F#2:.5 A2:.5 D3:.25 D3:.25 C3:.5 A2:.5",
          "G2:.75 G2:.75 D3:.5 r:.5 B2:.5 D3:.5 G2:.5", "F2:.75 F2:.75 C3:.5 r:.5 A2:.5 C3:.5 F2:.5", "E2:.75 E2:.75 B2:.5 r:.5 G2:.5 B2:.5 E2:.5", "C2:.75 C2:.75 G2:.5 r:.5 E2:.5 G2:.5 B1:.5", "A1:.75 A1:.75 E2:.5 r:.5 C2:.5 E2:.5 A2:.5", "B1:.75 B1:.75 F#2:.5 r:.5 D2:.5 F#2:.5 B2:.5", "C2:.5 E2:.5 G2:.5 B2:.5 C3:1 G2:.5 E2:.5", "D2:.5 F#2:.5 A2:.5 B2:.5 D3:.5 r:1.5")
    for i in range(16):
        b = b0 + i; bs1(b, B1[i], 96 if i < 8 else 102)
        if i < 8:      # リムと、足のハット。手で小さく はねる音
            s.dr("kt", b, v=.86, K=("O.........O.....", "..O.......O...x.")[i % 2] if i != 7 else "O.....O...O.....", SS=("....O.......O...", "....O.......O..x")[i % 2], H=("x...-.x.x...-.x.", "x.-.x...x.-.x.-.")[i % 2], O="." if i % 4 != 3 else "..............o.")
            stab(b, ("..........O..O..", "......O.........", "..........O.....", "......O.......O.")[i % 4], 74, gC, (3, 2, 1))
        elif i < 15:      # スネアが入る。ギターは、間をあけて かき鳴らす
            dr(b, .97, K="O..O..O...O....." if i % 2 == 0 else "O..O..O...O...x.", S=("....O..-....O...", "....O..-.-..O..-")[i % 2], HH="x...o...x...o..." if i < 12 else "o...o...o...o...", H="..x...x...x...x."); seq(gS, b, (("D..D..u.D.uDu.D.", "D..D..u.D..uD.u.")[i % 2],), 78 + (i - 8) * 1.2, SHU)
            ch("pn", b, ("......O_..O_....", "..O_......O___..")[i % 2], 72 + i * .6, 62, 79, 3, .9)
    b = b0 + 15; dr(b, 1.05, K="O.O.O.O.O.......", S="....O...O......."); seq(gS, b, ("D.D.D.D.D-......",), 92, SHU); wall(b, ("D.D.D.D.D-......",), 96); hhf(b, "三つ", 1.05, body=False); crash(b0 + 8, 0, "C2", 96)
# ============ 4. 片側1（ピアノが、歌の旋律を 上下さかさまに弾く＝見えない側。太鼓は、3つずつ数えて進む） ============
def kata(b0, n, soft):
    mirror(n, 0, 7, "pn", 72, tr=0); mirror(n, 0, 7, "pn", 60, tr=-12); [ping(b0 + i, 80) for i in range(8)]
if ON("片側1"):
    b0 = AT["片側1"]; kata(b0, "片側1", 0); far(b0, "D5:.5 B4:.5 A4:.5 G4:.5 B4:2", 58)
    A8 = ("4 2 1 3 2 1 4 2", "4 3 1 2 3 1 2 1", "5 3 2 1 3 2 1 3", "5 3 1 2 4 3 2 1")
    for i in range(7):
        b = b0 + i; bs1(b, ("C2:1.5 G2:1.5 C3:1", "C2:1.5 A2:1.5 C3:1", "B1:1.5 F#2:1.5 B2:1", "E2:1.5 B2:1.5 D3:1", "A1:1.5 E2:1.5 A2:1", "B1:1.5 G2:1.5 B2:1", "C2:1.5 G2:1 C3:.5 B2:.5 G2:.5")[i], 98 + i); arp(b, A8[i % 4], 78 + 2 * i); ch("pad", b, "O_______________", 64, 57, 74, 4, 1.0, avoid=av_(b))
        s.dr("kt", b, v=.84 + .03 * i, K="O...O...O...O...", T4="O..x..O..x..O.x." if i < 4 else "x..-..x..-......", P="....x.......x...")
        if i >= 4: s.dr("kt", b, v=.95, S=("..-...-...-.O...", "..-.-.-...-.O..-", "..x.-.x.-.x.O.xO")[i - 4]); wall(b, ("D...............",), 84 + 5 * (i - 4)); seq(gS, b, ("D.....D.....D.D.",), 76 + 4 * (i - 4), SHU)
        else: stab(b, ("....O.....O.....", "......O.....O...")[i % 2], 74, gT, (4, 3, 2))
    b = b0 + 7; bs1(b, "D2:1.5 r:2.5", 104); s.dr("kt", b, K="O...............", S="O..............."); crash(b, 0, "C2", 104); wall(b, ("D.....-.........",), 98); seq(gS, b, ("D.....-.........",), 88, SHU); s.add("pn", b * 4, 1.4, 38, 92); s.add("pn", b * 4, 1.4, 50, 92); gchop(b * 4 + 3, 4, "!S1k3", 2, 10, 0, "gs")
# ============ 5. サビ1（「a little later」の所は、みんなの打つ所が、16分音符1つずつ おくれていく（0・5・10・15）。着くのは、次の小節の2拍め） ============
CBL = {"G": ("G2:.75 G2:.25 D3:.5 G2:.5 B2:.5 G2:.5 G3:.5 F#2:.5", "G2:.5 G3:.25 G2:.25 D3:.5 B2:.5 G2:.5 A2:.5 B2:.5 F#2:.5"), "F": ("F2:.75 F2:.25 C3:.5 F2:.5 A2:.5 F2:.5 F3:.5 F2:.5",), "E": ("E2:.75 E2:.25 B2:.5 E2:.5 G2:.5 E2:.5 E3:.5 D2:.5", "E2:.5 E3:.25 E2:.25 B2:.5 G2:.5 E2:.5 F#2:.5 G2:.5 G#2:.5"),
       "C": ("C2:.75 C2:.25 G2:.5 C2:.5 E2:.5 G2:.5 C3:.5 B2:.5", "C2:.75 C3:.25 G2:.5 E2:.5 C2:.5 D2:.5 E2:.5 G2:.5"), "A": ("A2:.75 A2:.25 E2:.5 A2:.5 C3:.5 A2:.5 G2:.5 A2:.5", "A1:.75 A2:.25 E2:.5 C2:.5 A1:.5 B1:.5 C2:.5 A1:.5"), "B": ("B1:.75 B1:.25 F#2:.5 B1:.5 D2:.5 F#2:.5 B2:.5 A2:.5", "B1:.75 B2:.25 F#2:.5 D2:.5 B1:.5 B1:.5 D2:.5 B1:.5"), "D": ("D2:.75 D2:.25 A2:.5 D2:.5 F#2:.5 A2:.5 D3:.5 F#2:.5",)}
def cbl(b, j=0, v=106): r = {7: "G", 5: "F", 4: "E", 0: "C", 9: "A", 11: "B", 2: "D"}[split_(k.cs(b)[0])[3]]; L = CBL[r]; bs1(b, L[j % len(L)], v)
CK = ("O.....O.O..O....", "O..O..O...O.....", "O.....O.O.O.....", "O..O..O.O...O.O.", "O.O...O...O..O..", "O..O....O.O.....")
CS = ("....O.......O...", "....O..-....O...", "....O.......O..-", "....O..-.-..O...")
CG = ("D.uD.uD..uD.DU.u", "D..uD.u.D.uD.uD.", "D.D.uDu.D..uD.D.", "D..D..D.uDuD.uD.", "D.u.D.uDu.D.u.DU", "D.uDuD..D.uD.uD.")
CW = ("D.....D...D.....", "D.....D.....D.D.", "D..D....D...D...", "D.....D.D...D.D.")
def later(b, v=1.08):      # 「a little later」: 5つずつ おくれる一撃（0・5・10・15、次の小節の 4）
    P = "O....O....O....O"; dr(b, v * .92, K=P, S=".....O.........O"); seq(gS, b, (P.replace("O", "D"),), 80, SHU);      # 壁とシンバルは休み: 軽く、つまずくように（言葉を前に）
    r = k.rt(k.at(b * 4), 31); r2 = k.rt(k.at(b * 4 + 4), 31); [s.add("bs", b * 4 + j * 1.25, 1.1, r + (12 if j == 2 else 0), 110) for j in range(4)]; s.add("bs", b * 4 + 5, .9, r2, 112)
    [ch("pn", b, "." * j + "O" + "_" * min(2, 15 - j), 80, 60, 74, 3, .9) for j in (0, 5, 10, 15)]; ch("pn", b + 1, "....O___........", 100, 62, 81, 4, .95)
    s.dr("kt", b + 1, v=v, K="....O...........", S="....O..........."); crash(b + 1, 1, "C2", 116); wall(b + 1, ("....D.......D...",), 110); seq(gS, b + 1, ("....D..u.uD.uDu.",), 94, SHU)
if ON("サビ1"):
    b0 = AT["サビ1"]; [echo("サビ1", a, a + 1, 84) for a in (0, 2, 8)]; IM.append((b0 * 4, 31, -5)); [ping(b0 + i, 88) for i in range(16)]
    for i in range(16):
        b = b0 + i
        if i == 6: later(b); s.dr("kt", b, v=.9, RD="o.o.o.o.o.o.o.o."); ch("lt", b, "O_______________", 72, 60, 79, 3, 1.0, avoid=avr_(b) + LTX.get(b, ())); continue
        if i == 7: s.dr("kt", b, v=1.0, K="..........O...O.", S="............O.O.", RD="....O.o.O.o.O.o."); bs1(b, "r:2 D2:.5 G2:.5 A2:.5 B2:.5", 106); lead1(b, "r:2 /D5:.5 G5:.5 F#5:.5 D5:.5", 92); ch("lt", b, "O_______________", 72, 60, 79, 3, 1.0, avoid=avr_(b) + LTX.get(b, ())); continue
        cbl(b, i // 4); wall(b, (CW[(i + i // 4) % 4] if i != 15 else "D.....D...-.....",), 102 + i * .3); seq(gS, b, (CG[(i * 5 + i // 8) % 6] if i != 15 else "D..uD.uD..-.....",), 88 + i * .3, SHU); ch("lt", b, "O_______________", 72, 60, 79, 3, 1.0, avoid=avr_(b) + LTX.get(b, ()))
        K_, S_ = CK[(i * 5 + 1) % 6], CS[i % 4]
        if i == 3: S_ = "....O.......O.OO"
        if i == 11: K_, S_ = "O..O..O.........", "....O...O.O.O.OO"
        if i == 15: K_, S_ = "O..O............", "....O..........."
        dr(b, 1.08, K=K_, S=S_, **(dict(RD="O.o.O.o.O.o.O.o.") if i < 8 else dict(O="..o...o...o...o." if i not in (11, 15) else "..o...o.........", H="x...x...x...x..." if i not in (11, 15) else "x...x...........")), T1="." if i != 11 else ".........O......", T4="." if i != 11 else "...........O....")
        if i < 8: ch("pn", b, ("O..O..O.O..O..O.", "O..O..O...O.O...")[i % 2], 80, 62, 81, 3, .88); FORM("pn", b, "b,b+ . . . b,b+ . . .", 84, 31, 70)
        else: octv("pn", b, ("1 1+ . 5+ 3 . 5 5+ . 1+ 5 . 3 3+ 5 .", "5 5+ . 3+ 1 . 3 3+ . 5+ 1+ . 5 5+ 3 .")[i % 2], 74, 60, 93); ch("cr", b, ".." + "O..O..O..O..O." , 66, 62, 78, 3, .8) if False else None
    [crash(b0 + i, 0, c, v) for i, c, v in ((0, "C1", 122), (2, "C2", 100), (4, "C1", 106), (8, "C1", 118), (10, "C2", 104), (12, "C1", 108), (14, "C2", 104))]
    lead1(b0 + 3, "r:2.5 /G5:.5 F#5:.25 E5:.25 D5:.5", 90); lead1(b0 + 11, "r:2.5 /B4:.5 D5:.5 F#5:.5", 92); lead1(b0 + 13, "r:2.5 /F#5:.5 G5:.5 A5:.5", 94); hhf(b0 + 15, "ふたつ", 1.1)
# ============ 6. 間奏（リフを、3人で追いかける。左のギター → 1小節あとに 右のギター → 2小節あとに 遠いピアノ。はじめは半分の速さに感じるドラム → 太鼓の返事 → 全員で、低く） ============
if ON("間奏"):
    b0 = AT["間奏"]; Q8 = "acbgecga"; BI = ("E2:2 r:.5 D2:.5 E2:.5 G2:.5", "C2:2 r:.5 B1:.5 C2:.5 E2:.5", "G2:2 r:.5 F#2:.5 G2:.5 B2:.5", "F2:2.5 r:1.5")
    [ping(b0 + i, 88) for i in range(8) if i != 6]
    for i, x in enumerate(Q8):
        b = b0 + i; LN(gA, b, RF[x], 102); i and LN(gL, b, RF[Q8[i - 1]], 96); i > 1 and far(b, RF[Q8[i - 2]], 84)
        if i < 4: bs1(b, BI[i], 106); wall(b, ("D.........D.D...", "D...........D.D.", "D.........D.D...", "D.........-.....")[i:i + 1], 104); dr(b, 1.1, K=("O.........O.O...", "O.........O...O.", "O..O......O.O...", "O.........")[i] if i < 3 else "O...............", S="........O......." if i < 3 else "........O.......", C2="." if i else ".", RB="O...o...O...o..." if i < 3 else "O...o...O.......")
        elif i < 7: octg(gO, b, RF[x], 94, -12 if x == "e" else 0); PN(b, RF[x], 108, tr=-24, st="bs", g=.93); wall(b, (("D.D...D.D.D...D.", "D..D..D.D...D.D.", "D.D..D..D.D.D.D.")[i - 4],), 106); seq(gS, b, (("D.D.u.D.D.D.u.D.", "D..D..D.D.u.D.D.", "D.D.uD..D.D.D.D.")[i - 4],), 92, SHU); dr(b, 1.1, K=("O.O...O.O.O.....", "O..O..O.O.......", "O.O..O..O.......")[i - 4], S=("....O.......O...", "....O.......O..-", "....O...O.O.O.O.")[i - 4], O="x...x...x...x..." if i < 6 else "x...x...........")
        else: bs1(b, "D2:.75 D2:.75 D2:.5 r:2", 108); wall(b, ("D..D..D.-.......",), 108); seq(gS, b, ("D..D..D.-.......",), 94, SHU); dr(b, 1.1, K="O..O..O.........", S="O..O..O.........")
    gchop((b0 + 3) * 4 + 2.5, 6, "!S12k!3k4k5", 2, 9, 0, "gs"); gchop((b0 + 7) * 4 + 2, 4, "sS1k2k3k", 0, 6, 0, "gs"); [crash(b0 + i, 0, c, v) for i, c, v in ((0, "C1", 120), (2, "C2", 104), (4, "C1", 116), (6, "C2", 108))]; IM.append((b0 * 4, 28, -6))
# ============ 7. 波（海。ピアノが、寄せて、引く。半分の速さに感じる太鼓と、ふくらむシンバル → ふるえて、逃げる → 水が冷たい） ============
if ON("波"):
    b0 = AT["波"]; [ping(b0 + i, 72) for i in range(16)]; far(b0, RF["g"], 66); far(b0 + 1, "B4:3 r:1", 60)
    UP = "b 5 1+ 3+ 5+ 9+ 1++ 3++ 5++ 3++ 9+ 5+"; DN = "1+ 5+ 3+ 1+ 5 3+ 1+ 5 3 5 1+ 5"
    BW = ("C2:3 G2:.5 C3:.5", "r:1 B2:1 G2:.5 E2:.5 D2:1", "B1:3 F#2:.5 B2:.5", "r:1 A2:1 F#2:.5 D2:.5 B1:1", "A1:3 E2:.5 A2:.5", "r:1 G2:1 E2:.5 C2:.5 A1:1", "G1:3 D2:.5 G2:.5", "F2:2 C3:1 A2:.5 F2:.5",
          "A2:2.5 E2:.5 A2:.5 B2:.5", "C3:2.5 G2:.5 E2:.5 C2:.5", "B1:2.5 F#2:.5 A2:.5 B2:.5", "E2:2.5 B2:.5 G2:.5 E2:.5", "A1:.5 A2:.5 r:.5 A1:.5 A2:.5 r:.5 A1:.5 A2:.5", "B1:.5 B2:.5 r:.5 B1:.5 B2:.5 F#2:.5 D2:.5 B1:.5", "C2:1.5 r:.5 G2:.5 C3:.5 r:1", "D2:.5 r:.5 D2:.5 r:.5 D3:.5 r:1.5")
    for i in range(16):
        b = b0 + i; w_ = (0, 6, 2, 8)[i % 4]; bs1(b, BW[i], 94 + w_ * .5)
        if i < 12: FORM("pn", b, (UP, DN)[i % 2], 62 + w_ + i * .7, 36, 84, 1.6); HP.append((b * 4 + .05, b * 4 + 3.9)); PEDAL.append((b * 4 + .05, b * 4 + 3.92)); ch("pad", b, "O_______________", 64, 55, 72, 4, 1.0, avoid=av_(b))
        if i < 8: s.dr("kt", b, v=.86, RD="O.....x.o.....x.", SS="........O......." if i % 2 == 0 else "........O.....x.", K="O.........O....." if i % 2 == 0 else "O.....x.........", P="....x.......x..."); LN(gM, b, ("G4:4", "E4:2 D4:2", "F#4:4", "D4:2 A4:2", "E4:4", "E5:2 A4:2", "D4:4", "A4:4")[i], 82)
        elif i < 12: dr(b, .98, RD="O.x.o.x.O.x.o.x.", S="........O......." if i % 2 == 0 else "........O...-...", K="O.....O...O....." if i % 2 == 0 else "O..O......O...x.", T4="." if i != 11 else "..........x.x.O."); wall(b, ("D...............",), 84 + 3 * (i - 8)); LN(gM, b, ("E5:4", "G5:2 E5:2", "F#5:4", "D5:4")[i - 8], 88); seq(gS, b, ("D.......D...u...",), 78 + 3 * (i - 8), SHU)
    [s.rollh("kt", (b0 + j) * 4 - 2, 12, 2, "C2", 22, 62) for j in (4, 8, 12)]; [crash(b0 + j, 0, "C1", 88 + 3 * n) for n, j in enumerate((0, 4, 8, 12))]
    for i in (12, 13):      # ふるえて、逃げる
        b = b0 + i; dr(b, .95, H="x-x-x-x-x-x-x-x-" if i == 12 else "O-x-O-x-O-x.....", K="O.....O.....O..." if i == 12 else "O.O...O.O.O.....", S="....O.......O..." if i == 12 else "....O.......OOOO"); stab(b, ("O...O..O..O...O.", "O..O..O..O..O.O.")[i - 12], 84, gT, (4, 3, 2)); octv("pn", b, "1+ . 5+ . 3+ . 1++ . 5+ . 3+ . 1+ . 5 .", 70, 60, 91, .16); octv("oj", b, "1 1+ 5 5+ 3 3+ 5 5+ 1+ 1++ 5+ 5 3+ 3 5 5+", 60, 60, 91)
    b = b0 + 14; dr(b, 1.0, K="O.....O...O.....", S="....O.......O..-", O="O...............", H="....x...x...x..."); stab(b, "O.....O...O...O.", 88, gT, (4, 3, 2)); stab(b, "O.....O...O...O.", 80, gC, (3, 2, 1)); PN(b, "E5,G5,B5:.4 r:1.1 E5,G5,B5:.4 r:.6 E5,G5,D6:.4 r:.6 D6:.3 r:.2", 84)
    b = b0 + 15; dr(b, 1.0, K="O...O...O.......", S="....O..........."); stab(b, "O...O...O.......", 88, gT, (4, 3, 2)); PN(b, "F#5,A5,D6:.4 r:.6 F#5,A5,D6:.4 r:.6 F#5,B5,D6:.4 r:1.6", 86); hhf(b, "おそい", 1.05, body=False)
# ============ 8. 片側2（軽く。ギターが、歌のさかさまを弾く。太鼓は リムだけ → 「look away」で、みんな よそを向いて、止まる） ============
if ON("片側2"):
    b0 = AT["片側2"]; mirror("片側2", 0, 7, "la", 86, g=gA); mirror("片側2", 0, 7, "pn", 66, tr=0); [ping(b0 + i, 80) for i in range(8)]
    BK = ("C2:.5 r:1 C2:.5 r:1 G2:.5 C3:.5", "C2:.5 r:1 C2:.5 r:1 D3:.5 C3:.5", "B1:.5 r:1 B1:.5 r:1 F#2:.5 B2:.5", "E2:.5 r:1 E2:.5 r:1 B2:.5 E2:.5", "A1:1.5 A1:.5 r:.5 E2:.5 A2:.5 B2:.5", "B1:1.5 B1:.5 r:.5 D2:.5 G2:.5 B2:.5", "C2:1.5 C2:.5 r:.5 G2:.5 C3:1", "D2:1 r:3")
    for i in range(7):
        b = b0 + i; bs1(b, BK[i], 100); s.dr("kt", b, v=.92, K="O.....O.....x..." if i < 4 else "O..O..O...O.....", SS="...x....O..x...." if i < 4 else ".", S="." if i < 4 else ("........O.......", "........O...-...", "........O.O.O.O.")[i - 4], H="..x...x...x...x.", P="x.......x......."); ch("pn", b, "O..O..O..O..O.O." if i % 2 else "O..O..O...O.O...", 66 + i, 60, 76, 3, .5)
        if i >= 4: wall(b, ("D.......D.......",), 88 + 4 * (i - 4)); seq(gS, b, ("D.....u.D..uD.u.",), 80 + 3 * (i - 4), SHU)
    b = b0 + 7; hits(b, "O...............", 1.0, "C2", stop=4); s.add("pn", b * 4, .9, 38, 96); s.add("pn", b * 4, .9, 50, 96); ch("pn", b, "O___............", 92, 62, 81, 4, .9)
    gchop(b * 4 + 2.5, 4, "s1!S2k3", -4, 8, 0, "gs")
# ============ 9. サビ2（はじめの4小節は、音が とどかない場所。声と、遠くのピアノと、心臓みたいなキックだけ → 太鼓の返事で、全員） ============
if ON("聞こえない"):
    b0 = AT["聞こえない"]; echo("聞こえない", 0, 4, 80); [ping(b0 + i, 86) for i in range(4)]
    for i in range(4): b = b0 + i; ch("pad", b, "O_______________", 72, 57, 74, 4, 1.0, avoid=av_(b)); FORM("pn", b, "b,b+", 74, 31, 60); ped(b); s.dr("kt", b, v=.86, K="O..x............" if i < 3 else "O..x....O..x....") ; LN(gZ, b, ("r:1 B4:.5 D5:1.5 A4:1", "r:1.5 B4:.5 A4:2", "r:1 D5:.5 G5:1.5 D5:1", "r:1 B4:.5 E5:1.5 r:1")[i], 74)
    gchop((b0 + 3) * 4 + 2.5, 4, "s1S2k3", -6, 9, 0, "gs"); IM.append((b0 * 4, 31, -9))
if ON("サビ2"):
    b0 = AT["サビ2"]; echo("サビ2", 4, 5, 84); [ping(b0 + i, 88) for i in range(12)]
    G2 = ("D..uD.D.u.D.uDu.", "D.uDu.uD..D.uD.D", "D..D.uD.D..uD.u.", "D.D.u.D.uDuD..D.")
    for i in range(12):
        b = b0 + i; ch("lt", b, "O_______________", 74, 60, 79, 3, 1.0, avoid=avr_(b) + LTX.get(b, ()))
        if i == 2: later(b, 1.1); s.dr("kt", b, v=.9, RB="o...o...o...o..."); continue
        if i == 3: s.dr("kt", b, v=1.0, K="........O..O..O.", S="............O.OO", O="....x...x...x..."); bs1(b, "r:2 D3:.5 B2:.5 A2:.5 G2:.5", 106); lead1(b, "r:2 /B5:.5 A5:.5 G5:.5 D5:.5", 92); continue
        if i in (8, 9):      # 「約束を守ってきた」: 太鼓と低い音だけにして、言葉を前へ
            bs1(b, ("A1:1.5 A2:.5 r:.5 E2:.5 C3:1", "B1:1.5 B2:.5 r:.5 F#2:.5 D3:1")[i - 8], 104); dr(b, 1.02, K="O.....O.O.......", S="....O.......O.o.", H="x...x...x...x..."); stab(b, "..O...O...O...O.", 78, gT, (4, 3, 2)); FORM("pn", b, "b,b+ . . . . . . .", 84, 31, 70); continue
        if i == 10: hits(b, "O.......O...O...", 1.06, "C1"); bs1(b, "C2:2 C2:1 C2:1", 108); ch("pn", b, "O_______O___O___", 94, 62, 81, 4, .95); continue
        if i == 11: hits(b, "O...............", 1.06, "C2"); bs1(b, "D2:3.6 r:.4", 108); ch("pn", b, "O_______________", 90, 62, 81, 4, 1.0); PEDAL.append((b * 4 + .05, b * 4 + 4.4)); s.dr("kt", b, v=.8, T4="......-...-...-."); continue
        cbl(b, 1 + i // 3, 107); wall(b, (CW[(i * 3 + 1) % 4],), 104); seq(gS, b, (G2[(i + i // 4) % 4],), 90, SHU); K_ = ("O..O..O.O...O...", "O...O..OO...O.O.", "O..OO...O..O....", "O...O...O...O...")[(i + 1) % 4]; S_ = ("....O.......O..-", "....O..-.-..O...", "....O.......O...", "....O.......O.OO")[i % 4]
        dr(b, 1.09, K=K_, S=S_, RD="O.o.O.o.O.o.O.o." if i < 2 else ".", O="..o...o...o...o." if i >= 4 else ".", RB="O...o.o.O...o.o." if i >= 4 else ".")
        octv("pn", b, ("5+ . 3+ 5+ . 1++ 5+ . 3+ . 5+ 1++ . 5+ 3+ .", "1++ . 5+ 3+ . 5+ 1+ . 5+ . 3+ 5+ . 3+ 1+ .")[i % 2], 76, 60, 93); FORM("pn", b, "b,b+ . . b,b+ . . b,b+ .", 80, 31, 66)
    [crash(b0 + i, 0, c, v) for i, c, v in ((0, "C1", 122), (4, "C1", 118), (6, "C2", 104))]; lead1(b0 + 1, "r:2.5 /A5:.5 F#5:.5 D5:.5", 90); lead1(b0 + 7, "r:2.5 /B4:.5 D5:.5 E5:.5", 92); IM.append((b0 * 4, 31, -5))
# ============ 10. 離れる（一年に3.8センチ。低い音が、1小節に1歩ずつ、12歩 下りていく。笑った顔の音は、そのまま。だんだん、間が広がる） ============
if ON("離れる"):
    b0 = AT["離れる"]; LH = ("G3", "F#3", "E3", "D3", "C3", "B2", "A2", "G2", "F2", "E2", "D2", "C2"); echo("離れる", 0, 11, 60)
    IN = ("r:1.5 A3:.5 D4:2", "r:1.5 A3:.5 D4:2", "r:1.5 G3:.5 D4:2", "r:1.5 G3:.5 B3:2", "r:1.5 G3:.5 E4:2", "r:1.5 G3:.5 E4:2", "r:1.5 E3:.5 C4:2", "r:1.5 E3:.5 B3:2", "r:1.5 C3:.5 A3:2", "r:1.5 B2:.5 G3:2", "r:1.5 A2:.5 G3:2", "r:1.5 G2:.5 E3:2")
    for i in range(12):
        b = b0 + i; u = i / 11; s.add("pn", b * 4, 4.1, n2m(LH[i]), 70 - 8 * u); PN(b, IN[i], 56 - 6 * u); PEDAL.append((b * 4 + .06, b * 4 + 3.95)); ch("pad", b, "O_______________", 66 + 6 * u, 55, 72, 4, 1.0, avoid=av_(b))
        ping(b, 82 - 44 * u); s.add("gl", b * 4, 3.5, 83, 26 + 44 * u)      # 同じ音が、だんだん遠くなる（近い音 → ひびきの中の音）
        if i % 2: LN(gZ, b, ("r:2.5 D5:.5 A4:1", "r:2.5 F#5:.5 B4:1", "r:2.5 G4:.5 E5:1", "r:2.5 C5:.5 G4:1", "r:2.5 D5:.5 G4:1", "r:2.5 E5:.5 G4:1")[i // 2], 70 - 6 * u)
        i >= 8 and s.dr("kt", b, v=.5, K="O...............")
if ON("まだ近く"):
    b0 = AT["まだ近く"]; NR = (("C3,G3:4", "r:.5 E4:.5 G4:.5 D5:1 G4:1.5"), ("B2,G3:4", "r:.5 D4:.5 G4:.5 D5:1 F#4:1.5"), ("A2,E3:4", "r:.5 C4:.5 E4:.5 G4:1 E4:1.5"), ("D3,A3:4", "r:.5 G4:.5 A4:.5 D5:2.5"))
    for i in range(4): b = b0 + i; PN(b, NR[i][0], 66 + 3 * i, st="nr"); PN(b, NR[i][1], 62 + 3 * i, st="nr"); ping(b, 84); ch("pad", b, "O_______________", 62, 55, 72, 4, 1.0, avoid=av_(b))
    b = b0 + 3; gchop(b * 4 + 2, 6, "gsgs1s2s3s!4k", -22, 10); PN(b, "r:2 D1:.5 E1:.5 F1:.5 F#1:.5", 92, st="bs")
# ============ 11. 石（ゴスペル・チョップスの見せ場。石が、ばらばらの間で ぶつかる。それでも、笑った顔の音は、1小節に1回、同じ顔で鳴りつづける） ============
if ON("石"):
    b0 = AT["石"]; B = lambda i: (b0 + i) * 4; [ping(b0 + i, 96) for i in range(8)]
    ST = ("O.....O.........", "....O.....O.....", "O..O............", "..O...O...O.....", "O.....O...O.....", "....O..O..O.....", "O...............", "O...............")
    LO = ("E2", "E2", "F2", "E2", "G2", "F2", "E2", "E1")
    for i in (0, 2, 4, 6): L_ = 7.8 if i < 6 else 4.2; gO.note((b0 + i) * 4, L_, 2, 12, 92); gO.note((b0 + i) * 4 + .01, L_, 1, 19, 86); gA.note((b0 + i) * 4, L_, 3, 16, 84)      # 石の中で、同じ1つの音だけが、ずっと のびている（つらくても、顔は変えない）
    for i in range(7): [s.add("cho", (b0 + i) * 4, 4.0, m, 70) for m in ((59, 64, 71) if i not in (2, 5) else (60, 65, 71))]; s.add("pad", (b0 + i) * 4, 4.0, 64 if i not in (2, 5) else 65, 70); s.add("pad", (b0 + i) * 4, 4.0, 71, 72)
    for i in range(8):
        b = b0 + i; P = ST[i]; on = [j for j, c in enumerate(P) if c == "O"]; w_ = list("." * 16)
        for a_, j in enumerate(on): w_[j] = "D"; e_ = min(j + (3 if i < 6 else 4), 15); (e_ not in on) and w_.__setitem__(e_, "-")
        wall(b, ("".join(w_),), 112); seq(gS, b, ("".join(w_),), 94, SHU); [(s.hit("gk", b * 4 + j / 4, "K", 122), s.hit("gk", b * 4 + j / 4, ("C1", "C2")[i % 2] if a_ == 0 else "SP" if a_ == 1 else "ST", 108 if a_ == 0 else 96)) for a_, j in enumerate(on)]      # 太鼓は、1人だけ（ふだんのドラムは休む）
        for a_, j in enumerate(on): m = n2m(LO[i]); s.add("bs", b * 4 + j / 4, .7, m - 12 if m >= 40 else m, 114); s.add("sub", b * 4 + j / 4, .6, m - 12 if m >= 40 else m, 96); s.add("pn", b * 4 + j / 4, .6, m - 12 if m >= 40 else m, 108); s.add("pn", b * 4 + j / 4, .6, m, 108)
        i in (0, 4, 7) and IM.append((b * 4 + on[0] / 4, 28 if i != 4 else 31, -5))
    gchop(B(0) + .75, 4, "sk", -4); gchop(B(0) + 2, 4, "!S1k2S3k4", 0, 6); gchop(B(1), 4, "sSk1", -2, 2); gchop(B(1) + 1.75, 4, "k2k", 0); gchop(B(1) + 3, 6, "S12k34", 2, 8)
    gchop(B(2) + 1.25, 4, "sS1k2kS3k4k", 0, 8); gchop(B(3), 4, "Sk", 2); gchop(B(3) + 1, 4, "1k", 0); gchop(B(3) + 2, 4, "2k", 2); gchop(B(3) + 3, 4, "!S3k5", 4, 9)
    gchop(B(4) + .5, 6, "S12k34", 0, 6); gchop(B(4) + 2, 4, "sk", 2); gchop(B(4) + 3, 4, "!Q1k2", 4, 8); gchop(B(5), 4, "3kS1", 2, 4); gchop(B(5) + 1.25, 4, "2k", 3); gchop(B(5) + 2, 4, "4k", 4); gchop(B(5) + 3, 6, "!S1k!S2k", 5, 10)
    gchop(B(6) + .25, 4, "S1k!S2k3k!S4k5kk", 2, 8); gchop(B(6) + 3.25, 6, "!S5k", 6, 10)
# ============ 12. ふり向く（何も鳴らない中で「look」→「round」の、のばした声だけが、半音さがる。その1音で、世界が 短調に変わる → 1小節の、しずけさ） ============
if ON("ふり向く"):
    b0 = AT["ふり向く"]; ping(b0, 70); ping(b0 + 1, 74); [s.add("pad", (b0 + 1) * 4 + 2, 9.5, x, 56) for x in (55, 62, 67)]; s.add("nr", (b0 + 2) * 4, 5.0, 43, 64); s.add("nr", (b0 + 2) * 4, 5.0, 50, 60)
    ping(b0 + 3, 92, "Bb5", 1.0, 2.0); s.add("gl", (b0 + 3) * 4 + 1, 2.6, 82, 74)
# ============ 13. 裏側（半分の速さで、大きく。「stone」で、また石 →「眠っていて」で、ふっと静かに。遠いピアノが、前奏のリフを 上下さかさまにして、子守歌みたいに弾く＝きみの知らなかった側の旋律 → 立ちなおる） ============
MF = dict(a="Bb4:.5 G4:.5 Bb4:.5 C5:.25 D5:.25 Bb4:1 r:.5 D5:.25 C5:.25", b="Bb4:.75 F4:.75 G4:.5 Bb4:1 C5:.5 D5:.5", c="Bb4:.5 G4:.5 Bb4:.5 C5:.25 D5:.25 F5:1 D5:.5 C5:.5", d="Bb4:1.5 C5:.5 D5:1 r:1", e="Ab4:.75 Bb4:.75 C5:.5 F5:1 D5:.5 C5:.5", f="Bb4:.5 G4:.5 Eb4:.5 G4:.5 Bb4:1 C5:.5 Bb4:.5", g="G4:.5 F4:.25 G4:.25 Bb4:.5 C5:.5 Bb4:1 D5:.5 C5:.5")
if ON("裏側"):
    b0 = AT["裏側"]; B = lambda i: (b0 + i) * 4; [ping(b0 + i, 92) for i in range(16)]; IM += [(b0 * 4, 31, -1), (B(12), 24, -7)]
    HB = ("G1:2.5 r:.5 G1:.5 A1:.5", "Eb2:2.5 r:.5 D2:.5 Eb2:.5", "C2:2.5 r:.5 C2:.5 D2:.5", "Bb1:2.5 r:.5 A1:.5 Bb1:.5", "Ab1:2.5 r:.5 Ab1:.5 Bb1:.5", "G1:2 r:2", "F1:2.5 r:.5 F1:.5 A1:.5", "Bb1:2.5 r:.5 F1:.5 A1:.5", "Eb2:1 Eb2:1.5 Eb2:1.5", "F1:.5 F1:1.5 F1:2", "D2:4", "G2:4", "C2:1.5 C2:.5 r:.5 C2:.5 D2:1", "Eb2:1.5 Eb2:.5 r:.5 Eb2:.5 Eb2:.5 E2:.5", "F2:1 F2:1 F2:.5 F2:.5 G2:.5 A2:.5", "F1:1 F2:1 F1:1.5 r:.5")
    for i in range(16):
        b = b0 + i; bs1(b, HB[i], 108 if i not in (10, 11) else 84); c0 = k.cs(b)[0]; ch("cho", b, "O_______________", 74 if i not in (10, 11) else 58, 58, 77, 3, 1.0, avoid=avr_(b))
        if i in (10, 11): ch("pad", b, "O_______________", 68, 55, 72, 4, 1.0, avoid=(10,)); PN(b, ("D3,A3:2 F4:1 C4:1", "G2,D3:2 Bb3:1 F4:1")[i - 10], 64); ped(b); s.dr("kt", b, v=.7, P="....x.......x..."); far(b, MF["ab"[i - 10]], 70); continue
        s.add("sub", b * 4, 2.4 if i not in (5, 8, 9) else .9, k.rt(c0, 26), 92); FORM("pn", b, "b,b+ . . . b,b+ . . .", 96, 24, 56)
        if i < 8:
            wall(b, (("D.........D.D...", "D.......D.....D.", "D.........D...D.", "D.....D...D.....")[i % 4] if i != 5 else "D.......-.......",), 110); seq(gS, b, (("D.....D...D.D.u.", "D...D...D..uD.D.", "D.....D...D...D.", "D...D.D...D.D.u.")[i % 4] if i != 5 else "D.......-.......",), 94, SHU)
            dr(b, 1.13, K=("O.........O.O...", "O.....O...O.....", "O..O......O.O...", "O.....O...O...O.")[i % 4] if i != 5 else "O...............", S="........O......." if i != 5 else ".", **(dict(C2="O...o...o...o...") if i < 4 else dict(RB="O...O...O...O...") if i != 5 else {}))
            if i in (1, 3, 7): LN(gA, b, "r:2 " + {1: "D5:.5 C5:.5 Bb4:.5 G4:.5", 3: "F5:.5 D5:.5 C5:.5 Bb4:.5", 7: "F5:.5 G5:.5 F5:.5 D5:.5"}[i], 100); LN(gL, b, "r:2 " + {1: "Bb4:.5 G4:.5 F4:.5 D4:.5", 3: "D5:.5 Bb4:.5 G4:.5 F4:.5", 7: "D5:.5 D5:.5 D5:.5 Bb4:.5"}[i], 92)
        elif i < 10: P = ("....O.....O.....", "..O.....O.......")[i - 8]; hits(b, P, 1.12, "C1" if i == 8 else "C2"); [ch("pn", b, "." * j + "O__", 100, 62, 81, 4, .9) for j, c in enumerate(P) if c == "O"]
        else:
            wall(b, (("D.....D...D.....", "D.....D...D...D.", "D...D...D.D.D.D.", "D...D...D.......")[i - 12],), 104 + 2 * (i - 12)); seq(gS, b, (("D..uD.D..uD.D.u.", "D..uD.D..uD.D.D.", "D.D.D.D.D.D.DUDU", "D.D.D.D.D.......")[i - 12],), 92, SHU); octv("pn", b, "1+ . 5+ . 3+ . 5+ . 1++ . 5+ . 3+ . 5+ .", 76, 58, 90)
            dr(b, 1.08, K=("O.....O.O.......", "O.....O.O.O.....", "O...O...O...O...", "O...O...O.......")[i - 12], S=("....O.......O...", "....O.......O.O.", "....O...O.O.OOOO", "O...O...O.......")[i - 12], T4=("O..x..O..x..O.x.", "O..x..O..x..O.x.", ".", ".")[i - 12], C1="O...............")
    LN(gA, b0 + 12, MF["c"], 88); LN(gA, b0 + 13, "Bb4:1.5 C5:.5 Bb4:1 r:1", 90)
    gchop(B(5) + 2, 4, "!Sk1k2kS3", 2, 9, 0, "gs"); gchop(B(8) + 3, 4, "S1k2", 2, 6); gchop(B(9) + 2.75, 4, "!S1k3k", 4, 9, 0, "gs"); [crash(b0 + i, 0, c, v) for i, c, v in ((0, "C1", 124), (0, "CH", 104), (4, "C1", 116), (6, "C2", 110))]
    LN(gA, b0 + 4, "r:2.5 /F5:.5 Eb5:.5 C5:.5", 98); LN(gA, b0 + 9, "r:2.75 F5:.25 Eb5:.25 D5:.25 C5:.5", 96) if False else None; hhf(b0 + 15, "のび", 1.08, body=False) if False else None; gchop(B(15) + 3, 4, "!S1k3", 3, 9, 0, "gs")
# ============ 14. サビ3（変ロ長調。全員が息をひそめて、近くのピアノと声だけで「これが、わたし」→ きみは、逃げなかった → 手を、ふりかえしてくれた → 全員が、よろこんで入ってくる） ============
UPM = 3      # 前奏のリフを、3つ上げて、変ロ長調で
if ON("見せる"):
    b0 = AT["見せる"]; [ping(b0 + i, 78) for i in range(8)]
    NL = ("Bb2,F3:2 D3:1 F3:1", "Ab2,Eb3:2 C3:1 Eb3:1", "G2,D3:2 Bb2:1 D3:1", "Eb2,Bb2:2 G2:1 Bb2:1", "C3,G3:2 Eb3:1 G3:1", "D3,A3:2 F3:1 A3:1", "F2,C3:2 A2:1 C3:1", "D2,D3:1 F3:1 r:2")
    NH = ("r:1 F4:.5 Bb4:.5 C5:1 Bb4:.5 F4:.5", "r:1 Eb4:.5 G4:.5 C5:1 G4:1", "r:.5 F4:.5 Bb4:1 F4:.5 D4:1.5", "r:.5 G4:.5 Bb4:.5 F5:1 Bb4:1.5", "r:.5 G4:.5 Bb4:.5 Eb5:1 Bb4:1.5", "r:.5 A4:.5 C5:.5 F5:1 C5:1.5", "r:.5 A4:.5 C5:.5 F5:1 C5:1.5", "F4,Bb4,D5:1 F4,Bb4,F5:1 r:2")
    for i in range(8):
        b = b0 + i; PN(b, NL[i], 68 + 2 * i, st="nr"); PN(b, NH[i], 62 + 2.2 * i, st="nr"); ch("pad", b, "O_______________", 58 + i, 55, 72, 4, 1.0, avoid=av_(b))
        if 2 <= i < 7: LN(gZ, b, ("r:2 D5:.5 Bb4:1.5", "r:2.5 G5:.5 F5:1", "r:2 C5:.5 G4:1.5", "r:2.5 D5:.5 F5:1", "r:2 C5:.5 F5:1.5")[i - 2], 70 + i)
        if 4 <= i < 7: s.dr("kt", b, v=.72 + .06 * (i - 4), K="O.......O.......", P="....x.......x...", SS="." if i < 6 else "............x...", H="..x...x...x...x." if i > 4 else "."); bs1(b, ("C2:3 G2:1", "D2:3 A2:1", "F2:2 C3:1 A2:1")[i - 4], 84 + 4 * (i - 4))
    b = b0 + 7; bs1(b, "D2:1 F2:1 A2:.5 Bb2:.5 C3:.5 D3:.5", 98); s.dr("kt", b, v=1.0, K="O...O...........", S="....O..........."); gchop(b * 4 + 2, 4, "sS1k2S3k", -2, 9, 0, "gs"); LN(gA, b, "r:2 F4:.25 G4:.25 Bb4:.25 C5:.25 D5:.25 F5:.25 G5:.25 Bb5:.25", 96)
TB = {"Bb": ("Bb1:.75 Bb1:.25 F2:.5 Bb1:.5 D2:.5 F2:.5 Bb2:.5 A2:.5", "Bb1:.5 Bb2:.25 Bb1:.25 F2:.5 D2:.5 Bb1:.5 C2:.5 D2:.5 F2:.5"), "Ab": ("Ab1:.75 Ab1:.25 Eb2:.5 Ab1:.5 C2:.5 Eb2:.5 Ab2:.5 Ab1:.5", "Ab1:.5 Ab2:.25 Ab1:.25 Eb2:.5 C2:.5 Ab1:.5 C2:.5 Eb2:.5 F#2:.5"), "G": ("G1:.75 G1:.25 D2:.5 G1:.5 Bb1:.5 D2:.5 G2:.5 F2:.5", "G1:.5 G2:.25 G1:.25 D2:.5 Bb1:.5 G1:.5 A1:.5 Bb1:.5 D2:.5"),
      "Eb": ("Eb2:.75 Eb2:.25 Bb2:.5 Eb2:.5 G2:.5 Bb2:.5 Eb3:.5 D3:.5", "Eb2:.75 Eb3:.25 Bb2:.5 G2:.5 Eb2:.5 F2:.5 G2:.5 Bb2:.5"), "C": ("C2:.75 C2:.25 G2:.5 C2:.5 Eb2:.5 G2:.5 C3:.5 Bb2:.5", "C2:.5 C3:.25 C2:.25 G2:.5 Eb2:.5 C2:.5 D2:.5 Eb2:.5 G2:.5"), "D": ("D2:.75 D2:.25 A2:.5 D2:.5 F2:.5 A2:.5 D3:.5 C3:.5", "D2:.5 D3:.25 D2:.25 Bb2:.5 F2:.5 D2:.5 D2:.5 F2:.5 A2:.5"), "F": ("F2:.75 F2:.25 C3:.5 F2:.5 A2:.5 C3:.5 F3:.5 F2:.5", "F2:.5 F3:.25 F2:.25 C3:.5 A2:.5 F2:.5 G2:.5 A2:.5 C3:.5")}
def tbl(b, j=0, v=108): r = {10: "Bb", 8: "Ab", 7: "G", 3: "Eb", 0: "C", 2: "D", 5: "F"}[split_(k.cs(b)[0])[3]]; L = TB[r]; bs1(b, L[j % len(L)], v)
TG = ("D.uD.uDuD.uD.DU.", "D..uDuD..uD.uDu.", "D.D.uDuD..D.uDuD", "D.uDuD..D.uD.u.D", "D..D..D.uDuDuDU.", "D.u.DuD.uD..uDuD")
if ON("サビ3"):
    b0 = AT["サビ3"]; [ping(b0 + i, 90) for i in range(8)]; IM.append((b0 * 4, 34, -5)); echo("サビ3", 0, 1, 84)
    for i in range(8):
        b = b0 + i; tbl(b, i // 2); ch("lt", b, "O_______________", 76, 60, 79, 3, 1.0, avoid=avr_(b) + LTX.get(b, ())); wall(b, (CW[(i * 3 + 2) % 4] if i != 7 else "D.....D...D.D.D.",), 104 + i * .4); seq(gS, b, (TG[i % 6],), 90, SHU)
        dr(b, 1.1, K=("O.....O.O..O....", "O..O..O...O.....", "O...O...O...O...", "O...O...O.O.O.O.")[i % 4] if i != 5 else "O.....O.O.......", S=("....O.......O...", "....O..-....O..-", "....O.......O...", "....O..-..O.O.OO")[i % 4] if i != 5 else "....O.......O.O.", O="..o...o...o...o." if i != 7 else "..o...o.........", H="x...x...x...x..." if i != 7 else "x...x...........")
        octv("pn", b, ("1 1+ . 5+ 3+ . 5 1+ . 5+ 3+ . 1++ . 5+ 3+", "5+ . 1++ 3+ . 5+ 1+ . 3+ 5+ . 1++ . 5+ 3+ 1+")[i % 2], 76, 58, 92); FORM("pn", b, "b,b+ . . b,b+ . . b,b+ .", 82, 31, 66)
    [crash(b0 + i, 0, c, v) for i, c, v in ((0, "C1", 124), (2, "C2", 104), (4, "C1", 114), (6, "C2", 108))]; lead1(b0 + 1, "r:2.5 /A5:.5 C6:.5 Bb5:.5", 92); lead1(b0 + 3, "r:2.5 /F5:.5 G5:.5 Bb5:.5", 94); lead1(b0 + 5, "r:2.5 /F5:.5 A5:.5 C6:.5", 95); gchop((b0 + 7) * 4 + 2, 6, "S1k!S2k3k!S4k5", 0, 8, 0, "gs")
# ============ 15. サビ4（いちばん大きく。前奏のリフが、歌といっしょに鳴る。はじめから、この歌のためのリフだった） ============
if ON("サビ4"):
    b0 = AT["サビ4"]; [ping(b0 + i, 94) for i in range(16) if i != 13]; IM.append((b0 * 4, 34, -3)); IM.append(((b0 + 8) * 4, 31, -6)); echo("サビ4", 0, 1, 86); echo("サビ4", 12, 13, 88)
    RQ = {0: "a", 1: "b", 2: "c", 3: "d", 12: "e", 13: "g"}
    for i in range(16):
        b = b0 + i; i != 12 and ch("lt", b, "O_______________", 78, 60, 79, 3, 1.0, avoid=avr_(b) + LTX.get(b, ())); ch("cho", b, "O_______________", 66, 60, 77, 3, 1.0, avoid=avr_(b))
        if i in (8, 9):      # 「もし、千年がすぎて」: ふっと、うすくする
            bs1(b, ("G1:3.6 r:.4", "Ab1:3 Bb1:1")[i - 8], 100); s.dr("kt", b, v=.95, K="O.......O.......", RB="O...o...O...o...", S="." if i == 8 else "........-.-.x.O."); wall(b, ("D...............",), 96); seq(gS, b, ("D.......D...D.u.",), 84, SHU); octv("pn", b, "1++ . . 5+ . . 3+ . . 5+ . . 1++ . 5+ .", 74, 60, 92); continue
        if i == 15: hits(b, "O...............", 1.14, "C1"); bs1(b, "Bb1:4", 112); s.add("pn", b * 4, 4.2, 34, 104); s.add("pn", b * 4, 4.2, 46, 104); ch("pn", b, "O_______________", 100, 62, 84, 4, 1.0); PEDAL.append((b * 4 + .05, b * 4 + 4.0)); gchop(b * 4 + 2, 4, "!S1k2S3k", 0, 8, 0, "gs"); continue
        tbl(b, i // 3 + i, 109); wall(b, (CW[(i + i // 4) % 4] if i != 14 else "D...D...D.D.D.D.",), 107 + i * .2); seq(gS, b, (TG[(i * 5 + 2) % 6] if i != 14 else "D.D.D.D.DUDUDUDU",), 93, SHU)
        K_ = ("O..OO...O..O....", "O.O...O.O.O.....", "O..O..O.O...O...", "O...O..OO...O.O.")[i % 4]; S_ = ("....O.......O..-", "....O..-....O...", "....O.......O...", "....O..-.-..O.OO")[i % 4]
        if i == 7: K_, S_ = "O..O..O.........", "....O...O.O.O.OO"
        if i == 14: K_, S_ = "O...O...O...O...", "....O...O.O.OOOO"
        dr(b, 1.12, K=K_, S=S_, RD="O.o.O.o.O.o.O.o." if i < 4 or i in (12, 13) else ".", O="..o...o...o...o." if 4 <= i < 12 and i != 7 else "..o...o........." if i in (7, 14) else ".", RB="O...o...O...o..." if 4 <= i < 12 and i != 7 else ".", T1="." if i != 7 else ".........O......", T4="." if i != 7 else "...........O....")
        if i in RQ: LN(gA, b, RF[RQ[i]], 96, UPM); i in (1, 2, 3, 13) and far(b, RF[RQ[i - 1]], 82, 12 + UPM)
        octv("pn", b, ("1+ 1++ . 5+ 3+ 3++ . 5+ 1+ 1++ . 5+ 3+ . 5+ 1++", "5+ . 3+ 1++ . 5+ 3+ . 1+ 5+ . 3+ 1++ . 5+ 3+")[i % 2], 80, 60, 94); FORM("pn", b, "b,b+ . . b,b+ . . b,b+ .", 86, 29, 66)
        if i >= 4: octv("oj", b, "1 1+ 5 5+ 3 3+ 5 5+ 1+ 1++ 5+ 5 3+ 3 5 5+", 66, 60, 91)
    [crash(b0 + i, 0, c, v) for i, c, v in ((0, "C1", 126), (4, "C1", 118), (6, "C2", 110), (10, "C1", 114), (12, "C1", 122), (14, "C2", 112))]
    lead1(b0 + 5, "r:2.5 /F5:.5 G5:.5 Bb5:.5", 96); lead1(b0 + 7, "r:3 /G5:.25 A5:.25 Bb5:.25 C6:.25", 96); lead1(b0 + 11, "r:2.5 /Bb5:.5 C6:.5 D6:.5", 98); gchop((b0 + 7) * 4 + 2, 4, "1k2k3k5k", 0, 6) if False else None
# ============ 16. 後奏（もう一度、「HELLO」。こんどは、全員で → リフが、ひとりずつ、離れていく。それでも、あの1つの音は、残る） ============
if ON("後奏"):
    b0 = AT["後奏"]; WL = ("D.........D...D.", "..........D.....", "......D...D...D."); [ping(b0 + i, 96 - 4 * max(0, i - 4)) for i in range(10)]; IM.append((b0 * 4, 34, -3))
    hello(b0, lambda q, L, da: (gA.note(q, L * (1.0 if da else .8), 1, 10, 112 if da else 104, -2 if da else 0, .05 if da else 0), gL.note(q, L * (1.0 if da else .8), 1, 22, 104 if da else 97, -2 if da else 0, .05 if da else 0), s.add("pn", q, L * (1.15 if da else .9), 74, 100 if da else 92), s.add("pn", q, L * (1.15 if da else .9), 86, 106 if da else 97), s.add("bs", q, L * (1.0 if da else .85), k.rt(k.at(q + .01), 31) + (12 if da and q % 4 > 2 else 0), 110 if da else 103)))
    for j in range(3): b = b0 + j; dr(b, 1.13, K=MK_(j), S=("....O.......O...", "....O.......O...", "....O...O...O.o.")[j], O="x...x...x...x..."); wall(b, (WL[j],), 108); seq(gS, b, (WL[j],), 94, SHU); ch("lt", b, "O_______________", 78, 60, 79, 3, 1.0, avoid=avr_(b) + LTX.get(b, ())); crash(b, 0, ("C1", "C2", "C1")[j], 118)
    b = b0 + 3; wall(b, ("D...-...........",), 106); seq(gS, b, ("D...-...........",), 92, SHU); bs1(b, "Eb2:1 r:3", 110); dr(b, 1.12, K="O...............", C2="O..............."); gchop(b * 4 + 1, 6, "!S12k!S34k!S1k2k3k!4k5k", 2, 10, 0, "gs")
    for i, x in enumerate("abcd"):      # 太鼓とギターの壁 → かき鳴らし → 低い音 の順に、いなくなる
        b = b0 + 4 + i; LN(gA, b, RF[x], 100 - 4 * i, UPM); i and far(b, RF["abcd"[i - 1]], 84, 12 + UPM); PN(b, RF[x], 80 - 4 * i, tr=UPM); tbl(b, i, 106 - 4 * i) if i < 3 else bs1(b, "Eb2:4", 90)
        if i < 2: dr(b, 1.08 - .06 * i, K="O..O....O..O....", S="....O.......O..-", RD="O.x.o.x.O.x.o.x."); wall(b, ("D.....D.D...D...",), 100 - 6 * i)
        elif i == 2: dr(b, .92, K="O.......O.......", S="....O.......O...", RD="O...o...O...o...")
        else: s.dr("kt", b, v=.8, K="O...............", RD="O...............")
        i < 3 and seq(gS, b, ("D..uD.u.D.uD.uD.",), 86 - 5 * i, SHU)
    crash(b0 + 4, 0, "C1", 118); far(b0 + 8, RF["d"], 78, 12 + UPM); PN(b0 + 8, "Bb1,Bb2,F3:7.6", 66); PN(b0 + 8, "C4,F4:7.6", 56); PEDAL.append(((b0 + 8) * 4 + .05, (b0 + 10) * 4 - .1)); ch("pad", b0 + 8, "O_______________", 66, 55, 74, 4, 1.0); ch("pad", b0 + 9, "O_______________", 60, 55, 74, 4, 1.0)
# ============ 17. 返事（「Hello?」→ ちょうど1小節たって、こだまではなく、返事が来る） ============
if ON("返事"):
    b0 = AT["返事"]; ping(b0, 60); ping(b0 + 1, 40); [ping(b0 + i, 70 - 6 * i) for i in (2, 3, 4)]
    PN(b0 + 2, "Eb3,Bb3:4", 66, st="nr"); PN(b0 + 2, "r:.5 G4:.5 Bb4:.5 F5:2.5", 62, st="nr"); PN(b0 + 3, "Bb2,F3:8", 64, st="nr"); PN(b0 + 3, "r:.5 Bb3:.5 C4:.5 F4:.5 Bb4:6", 58, st="nr"); s.add("nr", (b0 + 4) * 4, 7, 74, 60); s.add("gl", (b0 + 4) * 4, 5, 86, 66)
    ch("pad", b0 + 2, "O_______________", 54, 55, 74, 4, 1.0); ch("pad", b0 + 3, "O_______________", 52, 55, 74, 4, 1.0)
# ============ 計算で作る音（場面の頭の、低い一撃。石が ぶつかる音） ============
def boom(root, sec=2.2):      # 調に合わせた、低い一撃（はじめだけ高くて、すぐ落ちる）
    t = np.arange(int(sec * SR)) / SR; f0 = 440 * 2 ** ((root - 69) / 12); f = f0 * (1 + 3.0 * np.exp(-t / .036) + .5 * np.exp(-t / .16)); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-np.maximum(t - .1, 0) / .5) * np.minimum(1, t / .002); y = np.tanh(y * 2.2) * .9; y[-4000:] *= np.linspace(1, 0, 4000); return y.astype(np.float32)
def custom(only=()):
    import sfx; N = int(s.dur * SR); W = lambda n: not only or n in only; sv = lambda n, o: sf.write(s.path(n), (o * (.9 / max(1e-6, float(np.abs(o).max())))).astype(np.float32), SR, subtype="PCM_24")
    if W("im"):
        o = np.zeros((N, 2), np.float32)
        for q, r_, g_ in IM: x = sfx.make("impact", 3.6, BPM, 3, r_) * .45; y = boom(r_, 1.8); x[:len(y)] += y[:len(x), None] * .8; i = int(s.sec(q) * SR); n = min(len(x), N - i); o[i:i + n] += x[:n] * 10 ** (g_ / 20)
        sv("im", o)
# ============ 調声（1音ずつの音程の線。tuning.py） ============
import tuning as TN
def how(N, b, i):
    n, q = k.where(b); L = N[i][1]; h = ("下", "なし", "下", "上", "なし", "下", "なし")[i * 5 % 7]
    if n in ("呼びかけ", "返事"): return dict(dip=.6, head="下", late=.5, vib=.35, tail="上" if q < 4 else "抜", talk=.2, leap=1.2)      # 呼びかけは、語尾を上げる
    if n == "九時半": return dict(dip=.9, head=h, late=.15, vib=.2, tail="落", talk=.4)      # 話すように
    if n in ("片側1", "片側2"): return dict(dip=.85, head="下", late=.4, vib=.35, tail="抜", talk=.25)
    if n == "波": return dict(dip=.7, head="下", late=.55, vib=.45, tail="抜", talk=.15)      # 波のように、ためて、引く
    if n in ("離れる", "まだ近く"): return dict(dip=.6, head="なし" if q < 48 else "下", late=.6, vib=.4, tail="抜", talk=.1, leap=.8)
    if n == "ふり向く": return dict(dip=.5, head="下", late=.7, vib=.5, tail="抜", talk=0)
    if n == "裏側": return dict(dip=1.0, head="上" if i % 3 == 0 else "下", late=.35, vib=.6, tail="落" if L < 1.5 else "抜", leap=1.2, talk=.1)
    return dict(dip=.95, head=h, late=.3, vib=.5, tail="抜" if L >= 1.5 else "落", leap=1.15, talk=.12)      # サビ
def tune(x):
    n, q = k.where(x["bar"] * 4 + x["pos"]); L = x["len"]
    if KIND[n] in ("chorus", "drop"): return ("!" if L >= 1 or x["head"] else "") + ("~" if L >= 1.5 else "")
    return ("?" if L <= .5 and not x["head"] and q % 1 > .01 else "") + ("~" if L >= 1.5 else "")
def DR(N, sd, am=1.0):
    N = sorted(N); H_ = {i: [[[0, -.02, 0], [0, .0, 1.0], [0, .10, .97], [0, .32, .5], [0, .56, 0]]] for i, e in enumerate(N) if e[3] == "ー" and k.where(e[0])[0] == "ふり向く" and N[i - 1][3] != "ー"}      # 「round」: 半音を、ゆっくり すべり落ちる（手で描いた線）
    D = TN.draw(N, s.sec, lambda b, i: how(N, b, i), sd, am, H_)
    for q, d_ in D:      # 行ごとの、線の深さ
        f = next((f for a, z_, f in DRM if a - .01 <= q < z_ - .01), 1.0)
        if f != 1: d_["p"] = [[[x, y, round(v * f, 3)] for x, y, v in ln] for ln in d_["p"]]
    return D
VX = k.vox(); VX.N["voc"] = NOTES; PCS = lambda b, d=0: pcs(k.at(b)); VO = os.environ.get("VO1", "clear")
CN = [e for e in NOTES if k.where(e[0])[0] in ("サビ1", "サビ2", "裏側", "サビ3", "サビ4")]; VX.N["dbl1"] = CN; VX.N["dbl2"] = CN
UN = [(n, a, z_) for n, a, z_ in (("サビ1", 8, 16), ("サビ2", 0, 4), ("サビ2", 8, 12), ("裏側", 8, 10), ("見せる", 6, 8), ("サビ3", 0, 8), ("サビ4", 0, 8), ("サビ4", 12, 16)) if ON(n)]; VX.N["voc2"] = sorted(sum((VX.under(NOTES, PCS, (AT[n] + a) * 4 - .1, (AT[n] + z_) * 4 - .1) for n, a, z_ in UN), []))      # ハモリ（下）
AN = [((AT["返事"] + 1) * 4, .5, n2m("F4"), "_h.@"), ((AT["返事"] + 1) * 4 + .5, 2.5, n2m("D4"), "l.oU")] if ON("返事") else []; VX.N["ans"] = AN      # 返事をする、きみの声（低くて、すぐ近く。着く音は、笑った顔の音）
EN = dict(voice="teto-en", blend=None, formant=1.05, enMap=EMAP, deess=20.0, air=0.0, eq=[["peak", 5200, 0.9, -4.5], ["hshelf", 8500, 0.7, -5.0]], sCons=0.0, debreath=0.0, declick=0.0, declick2=1.0, enLevel=float(os.environ.get("LVL", 2.0)))      # 英語の音源の決めごと。2027-01-01 2:30 人間「satellite歌にノイズない？」「結構な頻度であるよね」→ 直した: ① デクリックが、声の振動の頭まで削って「チリチリ」を足していた（1秒に6回 → 1回）→ 新しい declick2 ② 息の音を +14dB 足していたので、母音より 8〜13dB 大きい「ジッ」が 28 か所あった → 1つずつ測って、そばの母音より 7〜15dB 小さくそろえる（enLevel）
def sing(only=()):
    W = lambda n: not only or n in only; DY = k.dyn({n: v for n, v in {"呼びかけ": (-.3, -.3), "九時半": (-.2, .05), "片側1": (-.1, .2), "サビ1": (.25, .4), "波": (-.15, .15), "片側2": (0, .25), "聞こえない": (-.05, .1), "サビ2": (.32, .42), "離れる": (-.4, -.3), "まだ近く": (-.35, -.1), "ふり向く": (-.4, -.3), "裏側": (.35, .55), "見せる": (-.25, .15), "サビ3": (.4, .5), "サビ4": (.45, .6), "返事": (-.35, -.35)}.items() if ON(n)})
    VB = {"drop": 12, "verse": 6, "pre": 9, "chorus": 12, "bridge": 9, "solo": 8}; AL_ = {"chorus": 10, "drop": 9, "solo": 6}
    if W("voc") and NOTES: VX.sing("voc", NOTES, VO, tune, VB, DY, more=dict(human=.18, draw=DR(NOTES, 1)) | EN)
    if W("voc2") and VX.N["voc2"]: VX.sing("voc2", VX.N["voc2"], VO, lambda x: "", AL_, [], human=.3, more=dict(draw=DR(VX.N["voc2"], 4, .6)) | EN | dict(formant=1.02))
    if W("ans") and AN: VX.sing("ans", AN, VO, lambda x: "", AL_, [], human=.2, more=dict(draw=DR(AN, 5, .5)) | EN | dict(formant=.95, breathy=.25))
    if W("dbl1") and CN: VX.sing("dbl1", CN, VO, tune, AL_, [], human=.4, more=dict(draw=DR(CN, 2, .8)) | EN | dict(formant=1.03))
    if W("dbl2") and CN: VX.sing("dbl2", CN, VO, tune, AL_, [], human=.4, more=dict(draw=DR(CN, 3, .8)) | EN | dict(formant=1.08))
k.melodize(NOTES)
# ============ 混ぜる（左右・高さ・手前と奥の場所。遠いピアノは いちばん奥・さいごの返事のピアノは いちばん手前） ============
LOUD = {"呼びかけ": -20, "前奏": -9.6, "九時半": -14.4, "片側1": -13.2, "サビ1": -10.7, "間奏": -9.4, "波": -13.6, "片側2": -13.4, "聞こえない": -15.5, "サビ2": -10.6, "離れる": -18.5, "まだ近く": -17.0, "石": -10.0, "ふり向く": -21, "裏側": -10.5, "見せる": -15.5, "サビ3": -10.6, "サビ4": -10.0, "後奏": -11.0, "返事": -20}
KTGT = [-4, 0, -2, -3, -3.4, -4.4, -6.2, -8.6, -13]; TOP = 0.0; MONO = 130; KICKS = ("kt", "gk", "gs"); BASSES = ("bs", "sub"); LEADS = {"前奏": ["la", "pn"], "間奏": ["la"], "後奏": ["la"], "*": []}; SKIP = ("mel",); FADE = 1.2; RAMP = .02; LUFS = -13.5; DESC = "仮（重音テト・英語。いつも笑った顔だけを見せて、きみのまわりを回っている歌。はじめて、裏側を見せる）"
def cfg(vocal=True):
    d, H = D_, H_; vk = lambda f=2300, a=3: dict(dyn=("voc", 1500, .8, a + 2)) if vocal else {}      # 歌っている間、伴奏の 1〜2kHz（母音の高さ）を、少しへこませる
    C = {"kt": d(lv=-18.0, tr=(3.5, 0), peak=17, rm=-22, pl=-27, hl=-34), "gk": d(lv=-18.4, eq=[("hs", 7000, 1)], tr=(1, 0), peak=14, rm=-24, pl=-28), "gs": d(lv=-15.8, eq=[("hs", 7000, 1)], tr=(1, 0), peak=14, rm=-22, pl=-25), "bs": d(lv=-18.2, eq=[H(38), ("pk", 75, 1.5, .8), ("pk", 180, -3.0, .9), ("pk", 420, -1.2, .9), ("pk", 1400, 1.0, .8), ("lpf", 7000)], comp=(-3, 3, 8, 90), w=.4, lo=150, duck=1.2), "sub": d(lv=-23, eq=[H(25), ("lpf", 400)], duck=2, w=0),
        "pn": d(lv=-22, eq=[H(110), ("pk", 280, -2.5, 1), ("pk", 3000, 1, .9), ("hs", 8000, 1)], w=.9, pan=-.12, rm=-20, pl=-20, hl=-23, **vk(2300, 3)), "far": d(lv=-24, eq=[H(330), ("pk", 1200, 1, .8), ("lpf", 8000)], w=1.3, pan=.15, rm=-16, pl=-9, hl=-7, **vk(2400, 2)), "nr": d(lv=-19, eq=[H(60), ("pk", 350, -1.0, 1), ("hs", 6000, 2)], w=.5, pan=.06, rm=-26, pl=-25, hl=-30, **vk(2300, 2)),
        "wl": d(lv=-22.5, eq=[H(130), ("pk", 260, -3, 1), ("pk", 3200, -1.0, 1), ("hs", 9000, -1.5)], pan=-.9, rm=-24, pl=-26, **vk(2500, 4)), "wr": d(lv=-22.5, eq=[H(140), ("pk", 260, -3, 1), ("pk", 3200, -1.0, 1), ("hs", 9000, -1.5)], pan=.9, rm=-24, pl=-26, **vk(2500, 4)), "sm": d(lv=-23, eq=[H(150), ("pk", 420, -1.5, 1)], pan=-.46, rm=-22, pl=-24, **vk(2500, 3)),
        "cr": d(lv=-23, eq=[H(150), ("pk", 420, -1.5, 1)], pan=.42, w=.7, rm=-20, pl=-20, hl=-25, **vk(2400, 2)), "ct": d(lv=-23, eq=[H(150), ("pk", 420, -1.0, 1), ("hs", 7500, 1)], pan=.5, w=.6, rm=-21, pl=-22, **vk(2400, 2)), "la": d(lv=-20.5, eq=[H(170), ("pk", 420, -1.0, 1), ("pk", 2600, .8, .9)], comp=(-3, 3, 5, 70), pan=-.55, w=.5, rm=-21, pl=-22, hl=-27, **vk(2500, 3)), "ld": d(lv=-21, eq=[H(170), ("pk", 420, -1.0, 1), ("pk", 3000, .8, .9)], comp=(-3, 3, 5, 70), pan=.55, w=.5, rm=-21, pl=-22, hl=-27, **vk(2500, 3)),
        "ol": d(lv=-23, eq=[H(160), ("pk", 420, -1.5, 1), ("hs", 7000, -1)], comp=(-3, 3, 6, 80), pan=.22, rm=-22, pl=-18, hl=-21, **vk(2500, 3)), "am": d(lv=-24, eq=[H(180), ("pk", 420, -1.5, 1)], pan=-.3, w=1.2, pl=-15, hl=-15, **vk(2300, 2)), "cs": d(lv=-23.5, eq=[H(200), ("pk", 420, -1, 1)], pan=.36, w=1.0, pl=-15, hl=-13, **vk(2300, 2)),
        "g1": d(lv=-25, eq=[H(400), ("pk", 3400, -1, 1)], pan=-.88, w=.4, rm=-22, pl=-15, hl=-15), "g2": d(lv=-25, eq=[H(400), ("pk", 3400, -1, 1)], pan=.88, w=.4, rm=-22, pl=-15, hl=-15), "gl": d(lv=-27, eq=[H(450), ("hs", 9000, -2)], w=1.3, duck=.6, pl=-12, hl=-9), "lt": d(lv=-27, eq=[H(260), ("pk", 3000, -1, 1)], w=1.3, duck=1.5, pl=-18, hl=-20, **vk(2500, 4)),
        "oj": d(lv=-26, eq=[H(300), ("pk", 3400, -1.5, 1), ("hs", 9000, -2)], w=1.1, pan=-.15, duck=.8, pl=-15, hl=-18, **vk(2500, 4)), "pad": d(lv=-25, eq=[H(200), ("pk", 350, -2, 1)], w=1.25, pl=-16, hl=-15, duck=1, **vk(2300, 3)), "cho": d(lv=-25, eq=[H(220), ("pk", 400, -2, 1)], w=1.2, pl=-18, hl=-19, **vk(2000, 3)), "im": d(lv=-22, eq=[H(28), ("hs", 6000, -4)], w=.8, hl=-24), "_verbduck": dict(pl=2, hl=2, rm=.5)}
    E3 = [("pk", 700, 3.0, .8), ("pk", 1600, 4.0, .7), ("pk", 3200, 1.0, .8), ("hs", 6500, 6.5)]; E4 = [("pk", 1200, 6.0, .7), ("pk", 3000, 4.0, .8), ("hs", 6500, 9.0)]; EQ_ = {"前奏": E3, "間奏": E3, "石": E4, "後奏": E3, "片側1": (2.0, 3.0), "裏側": (2.0, 1.5)}      # 歌の少ない場面は、歌がうめていた 1〜4kHz があくので、伴奏を明るく
    for q_ in ("la", "ld", "ol", "sm", "wl", "wr", "kt", "gk", "gs", "pn"): C[q_]["eqs"] = {n: v if isinstance(v, list) else [("pk", 2000, v[0], .6), ("hs", 6000, v[1])] for n, v in EQ_.items()}
    for n, D in {"石": dict(bs=-1.5, sub=-2.0, im=-2.5, cho=2.5, pad=3.5, ol=3.5, la=3.5, sm=3.0, gk=1.5, wl=1.5, wr=1.5, pn=1.5, g1=1.5, g2=1.5), "前奏": dict(la=5.0, pn=2.0, far=2.0, bs=-3.0, kt=-1.0, wl=-3.0, wr=-3.0, sm=2.0, ol=-6.0), "間奏": dict(la=2.5, ld=2.5, far=2.5, bs=0.0, kt=1.0, sm=0.0, gs=1.0, ol=-3.0), "離れる": dict(gl=-4.0, pad=-7.0), "まだ近く": dict(pad=-24.0, nr=1.5)}.items():
        for q_, g_ in D.items(): C[q_].setdefault("au", {})[n] = g_
    if not vocal: C["mel"] = d(lv=-18)
    return C
# 英語は、日本語より ひびきに弱い: ひびき（plate・hall）をへらし、高い所のきらめき（air）を足さない。それだけで、九時半の言葉が 41 → 57 %
VOX = dict(vx=VX, main="voc", space=14.0, lift=[(AT[n] * 4 + a, AT[n] * 4 + z_, d_) for n, a, z_, d_ in (("呼びかけ", 0, 2.4, 4.0), ("九時半", 40, 55.5, 1.5), ("片側1", 16, 30.5, 1.5), ("サビ1", 16, 23.4, 1.5), ("サビ1", 23.5, 30.5, 2.5), ("サビ1", 48, 55.5, 1.5), ("波", 8, 15.5, 1.5), ("波", 32, 39.5, 1.5), ("波", 56, 63, 1.5), ("サビ2", 0, 7.4, 1.0), ("サビ2", 7.5, 14.5, 2.5), ("サビ2", 24, 39.5, 1.5), ("裏側", 0, 7.5, 1.5), ("裏側", 16, 23.5, 2.0), ("裏側", 32, 39.5, 1.0), ("裏側", 48, 63.5, 2.0),
                ("見せる", 24, 31.5, 1.0), ("サビ3", 8, 15.5, 1.5), ("サビ3", 24, 31.5, 1.5), ("サビ4", 0, 15.5, 1.5), ("サビ4", 32, 47.5, 1.5)) if ON(n)], duo=[("dbl1", -15.0, -.85, .2), ("dbl2", -15.0, .85, .2)] + ([("ans", 2.5, .1, 0.0)] if AN else []), hold=2.0, bright=0, ds=0, back=[("voc2", 12.0, .75)],
           target={"*": 5.6, "呼びかけ": 9.0, "九時半": 7.4, "片側1": 6.6, "波": 7.2, "片側2": 6.8, "聞こえない": 7.0, "離れる": 9.0, "まだ近く": 9.0, "ふり向く": 11.0, "見せる": 7.5, "返事": 9.0}, plate={"*": -28, "呼びかけ": -16, "九時半": -30, "片側1": -25, "波": -25, "片側2": -26, "聞こえない": -20, "離れる": -28, "まだ近く": -24, "ふり向く": -24, "見せる": -28, "返事": -17}, hall={"*": -37, "呼びかけ": -17, "九時半": -40, "片側1": -37, "波": -33, "片側2": -37, "聞こえない": -22, "離れる": -31, "まだ近く": -33, "ふり向く": -30, "見せる": -37, "返事": -18})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "fx": custom(sys.argv[2:]); sys.exit()
songrun.main(globals())
