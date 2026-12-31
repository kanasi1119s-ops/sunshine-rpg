#!/usr/bin/env python3
# U18-12「Detour」（仮。曲名は、3つの案の1番め）— 重音テト（英語音源）。131・ハ長調 →（右に曲がって）→ 変ホ長調 →（左に1回曲がって）→ ハ長調
# 2027-01-01 2:05 人間「次の英語曲作りましょ。夜明けの窓口を曲調に入れましょう」
#   夜明けの窓口から入れるもの（曲調だけ）: オクターブで跳ぶシンセ（同じ音色 kfbPulseGlide）・細かく動く伴奏・しっぽの低音（kfbTailBass）・電子ドラム・低く話すAメロ・長い音で上がるBメロ・4度で跳ぶサビ・いつも人の頼みを聞く側が、はじめて聞いてもらえるお話
#   同じにしないもの: 旋律・和音の並び・場面の並び・歌詞・お話
# ひと言: きみともっと一緒にいたくて、わざと遠回りを教えてしまう、カーナビの歌
# この曲だけの決まり:
#   ①「Turn left」のたびに、調が短3度ずつ下がる。4回で1オクターブ＝もとの調にもどる（4回左に曲がると、もとの場所）。声も低音もシンセも、下がりながら、1オクターブ上の同じ音が、少しずつ入れかわりに大きくなるので、ずっと下がっているのに、もとの高さにいる（だまし絵の階段）
#   ② 131 では、1小節が 1.832 秒。時速60キロの車が、ちょうど100フィート（30.5m）進む時間。「In four hundred feet」から、ちょうど4小節で曲がる
#   ③ ナビの仕事の言葉（In four hundred feet・Turn left・Recalculating・You have arrived …）は、平らな声。高さは、いつも ド。心の中の言葉は、ゆれる声
#   ④「Turn right」は、曲の中で1回だけ。短3度 上がって、そのあとは、低音がまっすぐ上がりつづける（もう曲がらない）。さいごに「Turn left」を1回だけ言って、はじめの調（家）に帰る
#   ⑤ ウインカーの「チッ・タッ」は、1拍に1つ（1分に65回＝本物の速さ）。左に曲がる所では左の耳、右では右の耳
#   ⑥ さいごの「You have arrived」は「We have arrived」に変わる
# 使わないもの: 曲名の言葉・手拍子・ジャズ・上がっていく効果音・フルートの音・ブリッジミュートの刻み・歌をなぞるリード
# 使い方: python3 u18_12_detour.py sing [voc…] | fx | render [パート…] | mix 出力.flac | scenes 曲.flac | loo 場面 | clash。ONLY=場面,場面
from pk_lib import *
TITLE = "Detour（仮）"; BPM = 131; SEED = 1812
SC = [("起動", 4), ("前奏", 8), ("車の中", 12), ("近道", 6), ("秒読み", 4), ("左折1", 8), ("もう一周", 8), ("描く道", 16), ("サビ1", 16), ("おくれられない", 12), ("右", 4), ("まっすぐ", 12), ("到着", 4), ("ひとり", 8), ("帰り", 8), ("左折2", 8), ("サビ2", 16), ("後奏", 8)]
ONLY = os.environ.get("ONLY", ""); SC = [x for x in SC if x[0] in ONLY.split(",")] if ONLY else SC
KIND = {"起動": "bridge", "前奏": "solo", "車の中": "verse", "近道": "pre", "秒読み": "pre", "左折1": "drop", "もう一周": "drop", "描く道": "verse", "サビ1": "chorus", "おくれられない": "bridge", "右": "bridge", "まっすぐ": "drop", "到着": "bridge", "ひとり": "bridge", "帰り": "bridge", "左折2": "chorus", "サビ2": "chorus", "後奏": "solo"}
k = Kit(BPM, SC, KIND, os.environ.get("WORK") or "/tmp/song1812" + (f"o{len(ONLY)}" if ONLY else ""), seed=SEED, tail=4.0); s = k.s; AT, LEN, CH, FIN, z = k.AT, k.LEN, k.CH, k.FIN, k.z; nm = songvoc.nm; ON = lambda n: n in AT
# ============ 和音 ============
CB1 = "Fmaj7 | G/F | Em7 | Abmaj7 | Dm9 | Em7 | Fmaj7 | G7sus4 | Fmaj7 | G6 | E7/G# | Am7 | Dm9 | G9sus4 | Abmaj9 | Bb69"
CB2 = "Abmaj7 | Bb/Ab | Gm7 | Bmaj7 | Fm9 | Gm7 | Abmaj7 | Bb7sus4 | Abmaj7 | Bb6 | G7/B | Cm7 | Fm9 | Bb9sus4 | Bb9sus4 | Ebadd9"
CHD = {"起動": "C5 | C5 | Cadd9 | G7sus4", "前奏": "Amaj9 | F#maj9 | Ebmaj9 | Cmaj9 | Amaj9 | F#maj9 | Ebmaj9 | Cadd9",
       "車の中": "Cmaj9 | Dm9/C | Cmaj9 | Am9 | Dm9 | G7sus4 | Cmaj9 | Dm9/C | Em7 | Fmaj9 | Fm7 | C/E", "近道": "Dm9 | Em7 | Fmaj7 | F#m7b5 | G7sus4 | G7", "秒読み": "G7sus4 | G7sus4 | G7sus4 | G7sus4 G7sus4 G7 E7",
       "左折1": "Amaj9 | F#maj9 | Ebmaj9 | Cmaj9 | Am9 | Em7 | Fmaj9 | G7sus4 G7sus4 G7 E7", "もう一周": "Amaj9 F#maj9 | Ebmaj9 Cmaj9 | Fmaj9 | Em7 | G7sus4 | C5 | Bbmaj9 | Eb69",
       "描く道": "Abmaj9 | Bb69 | Cadd9 | C/E | Fm9 | Bb13 | Ebmaj9 | G7sus4 | Abmaj9 | Bb69 | C/E | Am9 | Dm9 | Fm6 | Cadd9 | G7sus4", "サビ1": CB1,
       "おくれられない": "Am9 | Fmaj7 | Dm9 | E7sus4 | Am9 | Am7/G | F#m7b5 | Fmaj7 | Dm9 | Em7 | Fmaj7 | G7sus4", "右": "G7sus4 | G7sus4 | G7sus4 | Bb7sus4",
       "まっすぐ": "Ebadd9 | Fm7 | Gm7 | Abmaj7 | Bb | Cm7 | Dbmaj7 | Ebadd9 | Fm7 | Gm7 | Abmaj7 | Bb7sus4", "到着": "Abmaj9 | Abmaj9 | Abmaj9 | Abmaj9", "ひとり": "Cm9 | Abmaj9 | Fm9 | Bb7sus4 | Cm9 | Abmaj9 | Fm9 | Bb7sus4",
       "帰り": "Abmaj9 | Bb69 | Gm7 | Cm7 | Abmaj9 | Bb7sus4 | Ebadd9 | Ebadd9", "左折2": "Cmaj9 | Amaj9 | F#maj9 | Ebmaj9 | Cm9 | Gm7 | Abmaj9 | Bb7sus4", "サビ2": CB2, "後奏": "Ebadd9 | Ebadd9 | Cadd9 | Amaj9 | F#maj9 | Ebmaj9 | Cadd9 | Cadd9"}
k.chords({n: c for n, c in CHD.items() if ON(n)})
# ============ 歌（英語）。音名＋音節（読むためだけ）＋拍。発音は、下の WORDS から順番に当てる ============
R8 = lambda n: " | ".join(["r4"] * n)
SING = {
    "起動": "r4 | C4hel.5 C5lo1.5 r2 | C4where1 C5to1.5 r1.5 | r4",
    "車の中": "r.5 G3im.5 G3the.25 C4voice1 B3in.25 E4side1 D4your.5 | C4car1 r1.5 C4i.5 E4know.75 E4ev.25 | E4~.25 D4ery.25 G4road1 E4there.5 D4is1 r1 | "
              "A3no.5 C4one.5 C4says.5 E4thank1 C4you.5 B3to.25 C4a.25 D4map.5 | D4~.5 r2 B3but.25 C4you.5 G4al.75 | G4~.25 E4ways.5 D4do1.25 r2 | "
              "r.5 C4you.25 E4sing.75 D4a.25 G4long1 E4when.5 A4lights.75 | G4are.25 E4red1 r1 E4a.25 E4lit.5 E4tle.25 D4out.5 D4of.25 | G4tune1 E4and.5 B3loud1.25 r1.25 | "
              "r.25 C4and.25 F4ev.5 E4ery.25 A4time1 G4were.25 F4near.75 E4ly.25 C4home.5 | C4~.75 r1.75 C4i.5 Eb4wish1 | D4that.5 C4we.5 D4were.5 G3not1.5 r1",
    "近道": "r.5 D4theres.5 F4a.25 A4fast1 F4er.5 G4way1.25 | E4than.5 G4this1.5 r.5 E4ive.5 G4known1 | A4it.25 A4all.75 G4a.5 C5long2 r.5 | "
            "r.5 A4im.5 C5not1 A4a.25 C5llowed1 A4to.25 C5tell.5 | C5~.25 B4a.25 D5lie1.5 r.5 D5so.5 D5i.5 D5just.5 | D5get1 D5it.5 B4wrong2 r.5",
    "秒読み": "r.5 C4in.5 C4four1 C4hun.5 C4dred.5 C4feet1 | C4three1 C4hun.5 C4dred.5 r2 | C4two1 C4hun.5 C4dred.5 r2 | C4one1 C4hun.5 C4dred.5 r1 E4turn1",
    "左折1": "A4left1.5 r1.5 C#4turn1 | F#4left1.5 r1.5 A#3turn1 | D#4left1.5 r1.5 G4turn1 | C5left1.5 r2 G4and.5 | C5here1 C5we.5 A4are1.5 G4a.5 B4gain.5 | B4~1.5 r1 G4the.5 D5same1 | C5old1 E5light1.5 D5is.5 C5red1 | C5~1 r2 E4turn1",
    "もう一周": "A4left.75 r.25 C#4turn1 F#4left.75 r.25 A#3turn1 | D#4left.75 r.25 G4turn1 C5left1.5 r.5 | r4 | r4 | r4 | C4re.5 C4cal.5 G4cu.25 G4la.5 G4ting1.25 r1 | r4 | r4",
    "描く道": "r.5 Eb4i.5 G4drew1 Eb4a.5 C5road1.5 | Bb4a.5 D5cross1 C5the.5 G4sea1.5 r.5 | r.25 E4the.25 C5whales1 B4came.5 A4up1 E4to.5 G4see.5 | G4the.5 D5lights2 r1.5 | "
              "r.5 Eb4you.5 Ab4put.5 G4the.5 C5win1 Bb4dow1 | Ab4down1 F4and.5 D4sang1.5 r1 | r.5 Bb3like.5 Eb4we.5 F4had.5 G4all2 | C5night2.5 r1.5 | "
              "r.5 Eb4i.5 G4drew1 Eb4a.5 C5bridge1.5 | Bb4from.5 D5star1 C5to.5 D5star1.5 r.5 | r.5 E4that.5 C5road1 B4is.5 A4not1 G4on.5 | A4an.5 B4y.5 C5map1.5 r1.5 | "
              "r.5 F4i.5 A4said1 F4the.5 C5view1 A4is.5 | Ab4bet.5 G4ter.5 F4here2 r1 | r.5 E4and.5 G4you.5 G4just.5 C5had1.5 B4to.5 | D5laugh2 r2",
    "サビ1": "r.5 G4and.25 A4when.75 A4we.25 E5stop1.75 D5you.5 | C5turn1 B4the.5 A4key1.5 r1 | r.5 G4and.25 G4i.25 B4fall1 B4a.25 D5sleep1.75 | C5in.5 C5the.5 Eb5dark2 r1 | "
             "r.5 D4so.25 F4let.75 F4me.25 A4get.5 A4you.5 E5lost1.25 | D5a.5 B4gain2 r1.5 | r.5 C5let.5 C5me.25 C5get1 A4it.5 D5wrong1.25 | D5~1.5 r2.5 | "
             "r.5 E5one.5 E5more.25 C5turn1.25 A4and.5 D5one.5 D5more.25 B4mile.25 | B4~2 r2 | r.5 E5one.5 E5more.25 B4road1.25 B4and.5 D5one.5 D5more.25 C5song.25 | C5~2 r2 | "
             "r.5 A4i.5 C5know1 A4the.25 E5way1.25 D5to.5 | C5ev.5 C5ery.25 D5where2 r1.25 | r.5 C5i.5 C5just.5 Eb5dont1 D5want.5 C5to.5 C5get.5 | D5there2 r2",
    "おくれられない": "r.5 E4please1 C4you.25 D4said1 r.25 C4i.25 E4cant.75 | D4be.5 C4late1 r.75 C4you.25 A4did.5 G4nt.25 E4sing.75 | E4~.25 D4with.25 E4me.75 C4to.25 A3night1.5 r1 | "
                    "r.5 B3both.75 B3of.25 D4your.25 E4hands1 A4shook.75 E4on.5 | C4the.25 B3wheel1.25 r1 E4theres.5 C4some.5 C4one.25 G4wait.25 | G4~.75 E4ing.25 D4for.5 C4a.25 E4train1.5 r.75 | "
                    "r.5 A3i.5 C4went.75 E4through.75 A4ev.5 G4ery.25 F#4road.75 | E4i.5 C4drew1 r1 C4and.25 C4i.25 E4e.25 F4rased.75 | F4~.25 C4them.5 E4one.75 D4by.5 C4one1 r1 | "
                    "r.5 B3i.5 G4on.75 E4ly.25 G4ev.5 E4er.25 D4told1 B3you.25 | C4left1.5 r.75 A3be.25 C4cause.5 E4i.5 A4did.5 | G4nt.25 G4want.75 E4you.25 D4to.25 D4leave2 r.5",
    "右": "r.5 C4in.5 C4four1 C4hun.5 C4dred.5 C4feet1 | r4 | r4 | r3 Bb4turn1",
    "まっすぐ": "Eb5right1.5 r2.5 | r4 | r.5 G4straight1 Bb4on1 r.5 G4straight1 | C5on2 r2 | r.5 Bb4ev.5 Bb4ery.5 C5light1 Bb4is.25 D5turn.75 C5ing.5 | Eb5green2 r2 | r.5 Ab4youve.5 C5nev.5 C5er.25 Db5gone.75 C5this.5 Eb5fast1 | C5be.5 Bb4fore1.5 r2 | "
                "Ab4im.25 C5not.75 Bb4a.25 Ab4llowed.75 Ab4to.25 Ab4say.5 C5good.5 Eb5luck.75 | r.5 Bb4so.5 Bb4i.25 D5just.75 Bb4say.5 D5straight.75 F5on.75 | r.25 C5and.25 C5if.25 C5you.25 Eb5make.75 C5it.25 Eb5there.75 D5in.25 C5time1 | r.25 Bb4i.25 Eb5dont.75 Eb5mind.75 Bb4the.5 F5dark1.5",
    "到着": "r.5 C4you.5 C4have1 C4a.5 C4rrived1.5 | r4 | r4 | r4",
    "ひとり": "r1 G4you.5 Eb4ran1 D4and.5 Eb4left1 | D4the.5 C4en.75 C4gine.25 G4on1.5 r1 | r.5 C4ive.5 Ab4nev.75 G4er.25 F4seen1 Eb4an.5 G4emp.5 | F4ty.5 Eb4seat2 r1.5 | r.5 Eb4i.5 G4tell1 F4the.5 Eb4whole.75 Eb4world.75 | D4where.5 C4to.5 Bb3go2 r1 | r.5 C4and.5 Ab4no1 G4one.5 F4asks1 Eb4me.5 | F4where3 r1",
    "帰り": "r.5 Eb4the.5 C5sky1 Bb4was.5 G4pink1 Eb4when.5 | F4you.5 G4came1 F4back1.5 r1 | r.5 D4you.5 Bb4had1 F4the.25 Bb4morn.75 G4ing.5 F4in.5 | Eb4your.5 G4hair2 r1.5 | r.5 Eb4you.5 G4said.5 C5thank1 Bb4you1 r.5 | F4then.5 F4you.5 Ab4said1 r2 | r4 | r3 G4turn1",
    "左折2": "C5left1.5 r1.5 E4turn1 | A4left1.5 r1.5 C#5turn1 | F#5left1.5 r1.5 Bb4turn1 | Eb5left1.5 r2 Bb4and.5 | Eb5here1 Eb5we.5 C5are1.5 Bb4a.5 D5gain.5 | D5~1.5 r1 Bb4the.5 F5same1 | Eb5old1 G5light1.5 F5is.5 Eb5green1 | Eb5~2 r2",
    "サビ2": "r.5 Bb4and.25 C5when.75 C5we.25 G5stop1.75 F5youll.5 | Eb5turn1 D5the.5 C5key1.5 r1 | r.5 Bb4and.25 Bb4ill.25 D5fall1 D5a.25 F5sleep1.75 | Eb5in.5 Eb5the.5 F#5dark2 r1 | "
             "r.5 F4and.5 Ab4youll.5 C5come.5 C5back1 C5you.25 G5al.75 | F5ways.5 D5do2 r1.5 | r.5 Eb5so.5 Eb5i.5 Eb5dont1 C5mind1 C5at.5 | F5all2 r2 | "
             "r.5 G5one.5 G5more.25 Eb5turn1.25 C5and.5 F5one.5 F5more.25 D5mile.25 | D5~2 r2 | r.5 G5one.5 G5more.25 D5road1.25 D5and.5 F5one.5 F5more.25 Eb5song.25 | Eb5~2 r2 | "
             "r.5 C5i.5 Eb5know1 C5the.25 G5way1.25 F5to.5 | Eb5ev.5 Eb5ery.25 F5where2 r1.25 | r.5 Eb5and.5 Eb5were.5 G5al.5 G5rea1 F5dy1 | Eb5there3 r1",
    "後奏": "r4 | r3 G4turn1 | C5left2 r2 | r4 | r4 | r4 | r.5 C4we.5 E4have1 G4a.5 C5rrived1.5 | C5~2 r2"}
YOU = {"もう一周": "r4 | r4 | r.5 G3have.5 A3nt.5 C4we.5 C4been1 E4here1 | D4be.5 C4fore1.5 r2 | r4 | r4 | r4 | r4", "帰り": "r4 | r4 | r4 | r4 | r4 | r4 | r.5 Bb3where1 C4do.5 Eb4you1 F4want1 | Eb4to.5 G4go1.5 r2"}      # きみの声
for n in SC:
    if n[0] not in SING: SING[n[0]] = R8(n[1])
WORDS = {"起動": "Hello | Where to",
    "車の中": "I'm the voice inside your car | I know every road there is | No one says thank you to a map | But you always do | You sing along when lights are red | A little out of tune and loud | And every time we're nearly home | I wish that we were not",
    "近道": "There's a faster way than this | I've known it all along | I'm not allowed to tell a lie | So I just get it wrong", "秒読み": "In four hundred feet | Three hundred | Two hundred | One hundred turn",
    "左折1": "left turn left turn left turn left | And here we are again | The same old light is red | turn", "もう一周": "left turn left turn left turn left | Recalculating",
    "描く道": "I drew a road across the sea | The whales came up to see the lights | You put the window down and sang | Like we had all night | I drew a bridge from star to star | That road is not on any map | I said the view is better here | And you just had to laugh",
    "サビ1": "And when we stop you turn the key | And I fall asleep in the dark | So let me get you lost again | Let me get it wrong | One more turn and one more mile | One more road and one more song | I know the way to everywhere | I just don't want to get there",
    "おくれられない": "Please you said I can't be late | You didn't sing with me tonight | Both of your hands shook on the wheel | There's someone waiting for a train | I went through every road I drew | And I erased them one by one | I only ever told you left | Because I didn't want you to leave",
    "右": "In four hundred feet | turn", "まっすぐ": "right | Straight on straight on | Every light is turning green | You've never gone this fast before | I'm not allowed to say good luck | So I just say straight on | And if you make it there in time | I don't mind the dark",
    "到着": "You have arrived", "ひとり": "You ran and left the engine on | I've never seen an empty seat | I tell the whole world where to go | And no one asks me where",
    "帰り": "The sky was pink when you came back | You had the morning in your hair | You said thank you then you said | turn", "左折2": "left turn left turn left turn left | And here we are again | The same old light is green",
    "サビ2": "And when we stop you'll turn the key | And I'll fall asleep in the dark | And you'll come back you always do | So I don't mind at all | One more turn and one more mile | One more road and one more song | I know the way to everywhere | And we're already there",
    "後奏": "Turn left | We have arrived"}
YWORDS = {"もう一周": "Haven't we been here before", "帰り": "Where do you want to go"}
PH = {}      # 単語 → 音節ごとの発音（記号は tools/singer/sing_en.py）。turn は「t.h」＝息をまぜた t、left は、口を大きくあける母音にすると、はっきり聞こえた
for x in """a:@ across:@|k.r.O.s again:@|g.E.n all:O.l allowed:@|l.aU.d along:@|l.O.N already:O.l|r.E|d.i always:O.l|w.eI.z an:{.n and:{.n any:E|n.i are:A.r arrived:@|r.aI.v.d asks:{.s.k.s asleep:@|s.l.i.p at:{.t back:b.{.k be:b.i because:b.I|k.O.z been:b.I.n before:b.I|f.O.r better:b.E|t.3 both:b.oU.T bridge:b.r.I.dZ but:b.V.t by:b.aI came:k.eI.m can't:k.{.n.t car:k.A.r come:k.V.m dark:d.A.r.k didn't:d.I|d.@.n do:d.u don't:d.oU.n.t down:d.aU.n drew:d.r.u empty:E.m.p|t.i engine:E.n|dZ.I.n erased:i|r.eI.s.t ever:E|v.3 every:E.v|r.i everywhere:E.v|r.i|w.E.r fall:f.O.l fast:f.{.s.t faster:f.{.s|t.3 feet:f.i.t for:f.O.r four:f.O.r from:f.r.V.m get:g.E.t go:g.oU gone:g.O.n good:g.U.d green:g.r.i.n had:h.{.d hair:h.E.r hands:h.{.n.d.z have:h.{.v haven't:h.{.v|@.n.t hello:h.@|l.oU here:h.I.r home:h.oU.m hundred:h.V.n|d.r.@.d i:aI i'll:aI.l i'm:aI.m i've:aI.v if:I.f in:I.n inside:I.n|s.aI.d is:I.z it:I.t just:dZ.V.s.t key:k.i know:n.oU known:n.oU.n late:l.eI.t laugh:l.{.f leave:l.i.v left:l.{.f.t let:l.E.t lie:l.aI light:l.aI.t lights:l.aI.t.s like:l.aI.k little:l.I|t.@.l lost:l.O.s.t loud:l.aU.d luck:l.V.k make:m.eI.k map:m.{.p me:m.i mile:m.aI.l mind:m.aI.n.d more:m.O.r morning:m.O.r|n.I.N nearly:n.I.r|l.i never:n.E|v.3 night:n.aI.t no:n.oU not:n.A.t of:@.v old:oU.l.d on:A.n one:w.V.n only:oU.n|l.i out:aU.t pink:p.I.N.k please:p.l.i.z put:p.U.t ran:r.{.n recalculating:r.i|k.{.l|k.j.U|l.eI|t.I.N red:r.E.d right:r.aI.t road:r.oU.d said:s.E.d same:s.eI.m sang:s.{.N say:s.eI says:s.E.z sea:s.i seat:s.i.t see:s.i seen:s.i.n shook:S.U.k sing:s.I.N sky:s.k.aI so:s.oU someone:s.V.m|w.V.n song:s.O.N star:s.t.A.r stop:s.t.A.p straight:s.t.r.eI.t tell:t.E.l than:D.{.n thank:T.{.N.k that:D.{.t the:D.@ them:D.E.m then:D.E.n there:D.E.r there's:D.E.r.z this:D.I.s three:T.r.i through:T.r.u time:t.aI.m to:t.u told:t.oU.l.d tonight:t.@|n.aI.t train:t.r.eI.n tune:t.u.n turn:t.h.3.n turning:t.h.3|n.I.N two:t.u up:V.p view:v.j.u voice:v.OI.s waiting:w.eI|t.I.N want:w.A.n.t was:w.V.z way:w.eI we:w.i we're:w.I.r went:w.E.n.t were:w.3 whales:w.eI.l.z wheel:w.i.l when:w.E.n where:w.E.r whole:h.oU.l window:w.I.n|d.oU wish:w.I.S with:w.I.T world:w.3.l.d wrong:r.O.N you:j.u you'll:j.u.l you've:j.u.v your:j.O.r""".split():
    a_, b_ = x.split(":", 1); PH[a_] = b_.split("|")
SAY = {}      # 行ごとの言い方（テイク選びの結果）。w＝単語の発音・link 0＝つなげずに言う・con＝子音の長さ・fm＝口の形・dr＝音程の線の深さ・el＝子音の多い所で前の短い音がゆずる量・cl＝はじける音の前に口を閉じる間
NAV = {"起動": (0, 1), "秒読み": (0, 1, 2, 3), "左折1": (0, 3), "もう一周": (0, 1), "右": (0, 1), "まっすぐ": (0,), "到着": (0,), "帰り": (3,)}      # 仕事の声（平ら）で言う行
sys.path.append(ROOT + "/tools/singer"); import sing_en
KEY = 0; EMAP = []; DRM = []; LINE = []
def sung_en(D, Wd, main=True):
    o = []
    for n, t in D.items():
        if not ON(n): continue
        P = []; LN_ = [q.split() for q in Wd.get(n, "").split("|")]; SY = SAY.get(n, {}) if main else {}
        for j_, W_ in enumerate(LN_): a = SY.get(j_, {}).get("w", {}); P += [(("_" if i == 0 else "") + p, j_) for w in W_ for i, p in enumerate(a[w.lower()].split("|") if w.lower() in a else PH[w.lower()])]
        L = t.split("|"); q = 0.0; j = 0; assert len(L) == k.LEN[n], (n, "小節の数", len(L), k.LEN[n]); G = {}
        for i, bar in enumerate(L):
            for w in bar.split():
                if w[0] == "r": q += float(w[1:]); continue
                m = re.match(r"([A-G][#b]?\d)([a-z']*|~)([\d.]+)$", w); assert m, (n, i, w)
                if m[2] == "~":      # 前の小節から、同じ高さでのばす（高さが変わる時は、すべる）
                    L_ = G[P[j - 1][1]]; e = L_[-1]; same = e[2] == n2m(m[1]) + KEY and abs(e[0] + e[1] - (AT[n] * 4 + q)) < 1e-6
                    if same: L_[-1] = (e[0], e[1] + float(m[3]), *e[2:])
                    else: L_.append((AT[n] * 4 + q, float(m[3]), n2m(m[1]) + KEY, "ー"))
                else: assert j < len(P), (n, i, w, "ことばが足りない"); G.setdefault(P[j][1], []).append((AT[n] * 4 + q, float(m[3]), n2m(m[1]) + KEY, P[j][0])); j += 1
                q += float(m[3])
            assert abs(q - (i + 1) * 4) < 1e-6, (n, "小節", i, "合計", round(q - i * 4, 3), bar.strip()); q = (i + 1) * 4.0
        assert j == len(P), (n, "ことばが あまった", j, len(P), P[j:j + 4])
        for j_, N in G.items():
            y = SY.get(j_, {}); o += sing_en.link(N) if y.get("link", 1) else N; a_, z_ = N[0][0], N[-1][0] + N[-1][1]; LINE.append((a_, z_, n, j_, main)); e = {b_: y[c_] for c_, b_ in (("con", "enCons"), ("fm", "formant"), ("el", "enElastic"), ("cl", "enClose")) if c_ in y}; e and EMAP.append([a_, z_, e]); "dr" in y and DRM.append((a_, z_, y["dr"]))
    return sorted(o)
NOTES = sung_en(SING, WORDS); EMAP.sort(); YN = sung_en(YOU, YWORDS, False)
k.lead([e for e in NOTES])
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "notes":
    import collections; D_c = collections.Counter(round(e[1], 2) for e in NOTES); print(len(NOTES), "長さ", round(k.BARS * 4 * 60 / BPM, 1), "いちばん高い", nm(max(e[2] for e in NOTES)), "低い", nm(min(e[2] for e in NOTES)), "長さの種類", dict(D_c.most_common(9)))
    for q, L, p, w in NOTES:      # 和音の外の音で、長くのびるもの
        for c, a, z_ in [(k.at(x + .01), x, min(q + L, np.floor(x / 2 + 1e-6) * 2 + 2)) for x in np.arange(np.floor(q / 2) * 2, q + L - .01, 2)]:
            ov = min(q + L, z_) - max(q, a); C = pcs(c); bad = p % 12 not in C and any((p - x) % 12 in (1, 11) for x in C)
            if ov >= .74 and (p % 12 not in C): print("  ", int(q // 4), k.where(q + .01)[0], w, nm(p), c, round(ov, 2), "半音でぶつかる" if bad else "")
    sys.exit()
# @@伴奏@@
# ============ 調声（1音ずつの音程の線。tuning.py）。仕事の声は平ら、心の声はゆれる ============
import tuning as TN
def line_at(b): return next(((n, j, m_) for a, z_, n, j, m_ in LINE if a - .01 <= b < z_ - .01), ("", -1, True))
def is_nav(b): n, j, m_ = line_at(b); return m_ and j in NAV.get(n, ())
FLAT = dict(dip=.12, head="なし", late=0, vib=0, tail="なし", talk=0, leap=.2)
def how(N, b, i):
    n, q = k.where(b); L = N[i][1]; h = ("下", "なし", "下", "上", "なし", "下", "なし")[i * 5 % 7]
    if is_nav(b): return FLAT
    if n == "車の中": return dict(dip=.9, head=h, late=.15, vib=.2, tail="落", talk=.4)      # 話すように
    if n == "近道": return dict(dip=.85, head="下", late=.4, vib=.35, tail="抜", talk=.2)
    if n in ("左折1", "もう一周"): return dict(dip=.9, head=h, late=.2, vib=.35, tail="落", talk=.15)
    if n == "描く道": return dict(dip=.7, head="下", late=.55, vib=.5, tail="抜", talk=.1, leap=1.1)
    if n == "おくれられない": return dict(dip=.8, head="下", late=.35, vib=.3, tail="抜", talk=.3)
    if n == "右": return dict(dip=.3, head="なし", late=.2, vib=.25, tail="なし", talk=0)
    if n == "まっすぐ": return dict(dip=1.0, head="上" if i % 3 == 0 else "下", late=.15, vib=.35, tail="落" if L < 1.5 else "抜", leap=1.1, talk=.1)
    if n in ("ひとり", "帰り"): return dict(dip=.6, head="なし" if n == "ひとり" else "下", late=.6, vib=.45, tail="抜", talk=.15, leap=.8)
    return dict(dip=.95, head=h, late=.35, vib=.55, tail="抜" if L >= 1.5 else "落", leap=1.15, talk=.12)      # サビ・さいごの「Turn left」
def tune(x):
    b = x["bar"] * 4 + x["pos"]; n, q = k.where(b); L = x["len"]
    if is_nav(b): return ""
    if KIND[n] in ("chorus", "drop"): return ("!" if L >= 1 or x["head"] else "") + ("~" if L >= 1.5 else "")
    return ("?" if L <= .5 and not x["head"] and q % 1 > .01 else "") + ("~" if L >= 1.5 else "")
def DR(N, sd, am=1.0):
    N = sorted(N); D = TN.draw(N, s.sec, lambda b, i: how(N, b, i), sd, am, {})
    for q, d_ in D:      # 行ごとの、線の深さ
        f = next((f for a, z_, f in DRM if a - .01 <= q < z_ - .01), 1.0)
        if f != 1: d_["p"] = [[[x, y, round(v * f, 3)] for x, y, v in ln] for ln in d_["p"]]
    return D
VX = k.vox(); VX.N["voc"] = NOTES; VX.N["you"] = YN; PCS = lambda b, d=0: pcs(k.at(b)); VO = "clear"
EN = dict(voice="teto-en", blend=None, formant=1.05, enMap=EMAP, deess=20.0, air=0.0, eq=[["peak", 5200, 0.9, -4.5], ["hshelf", 8500, 0.7, -5.0]], sCons=0.0, debreath=0.0, declick=0.0, declick2=1.0, enLevel=2.0)      # 「satellite」のノイズ直しで決めた設定
def sing(only=()):
    W = lambda n: not only or n in only; DY = k.dyn({n: v for n, v in {"起動": (-.3, -.3), "車の中": (-.25, -.05), "近道": (-.1, .15), "秒読み": (-.1, .1), "左折1": (.2, .3), "もう一周": (.25, .2), "描く道": (-.15, .2), "サビ1": (.25, .4), "おくれられない": (-.3, -.1), "右": (-.35, -.2), "まっすぐ": (.35, .5), "到着": (-.3, -.35), "ひとり": (-.45, -.35), "帰り": (-.35, -.05), "左折2": (-.2, .35), "サビ2": (.4, .55), "後奏": (.1, .1)}.items() if ON(n)})
    VB = {"drop": 9, "verse": 6, "pre": 9, "chorus": 12, "bridge": 8, "solo": 8}
    if W("voc") and NOTES: VX.sing("voc", NOTES, VO, tune, VB, DY, more=dict(human=.18, draw=DR(NOTES, 1)) | EN)
    if W("you") and YN: VX.sing("you", YN, VO, lambda x: "", {"drop": 6, "bridge": 6}, [], human=.2, more=dict(draw=DR(YN, 5, .8)) | EN | dict(formant=.88, enMap=None))      # きみの声: 口の形を大きく（低く聞こえる）
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
