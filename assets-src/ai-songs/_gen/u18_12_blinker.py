#!/usr/bin/env python3
# U18-12「Blinker」（仮。曲名＝ウインカー。3つの案から、2027-01-01 3:37 に人間が「3」と選んだ）— 重音テト（英語音源）。131・ハ長調 →（右に曲がって）→ 変ホ長調 →（左に1回曲がって）→ ハ長調
# 2027-01-01 2:05 人間「次の英語曲作りましょ。夜明けの窓口を曲調に入れましょう」
#   夜明けの窓口から入れるもの（曲調だけ）: オクターブで跳ぶシンセ（同じ音色 kfbPulseGlide）・細かく動く伴奏・しっぽの低音（kfbTailBass）・電子ドラム・低く話すAメロ・長い音で上がるBメロ・4度で跳ぶサビ・いつも人の頼みを聞く側が、はじめて聞いてもらえるお話
#   同じにしないもの: 旋律・和音の並び・場面の並び・歌詞・お話
# ひと言: きみともっと一緒にいたくて、わざと遠回りを教えてしまう、カーナビの歌
# この曲だけの決まり:
#   ①「Turn left」のたびに、調が短3度ずつ下がる。4回で1オクターブ＝もとの調にもどる（4回左に曲がると、もとの場所）。声も低音もシンセも、下がりながら、1オクターブ上の同じ音が、少しずつ入れかわりに大きくなるので、ずっと下がっているのに、もとの高さにいる（だまし絵の階段）
#   ② 131 では、1小節が 1.832 秒。時速60キロの車が、ちょうど100フィート（30.5m）進む時間。「In four hundred feet」から、ちょうど4小節で曲がる
#   ③ ナビの仕事の言葉（In four hundred feet・Turn left・Recalculating・You have arrived …）は、平らな声。高さは、いつも ド。心の中の言葉は、ゆれる声
#   ④「Turn right」は、曲の中で1回だけ。短3度 上がって、そのあとは、低音がまっすぐ上がりつづける（もう曲がらない）。さいごに「Turn left」を1回だけ言って、はじめの調（家）に帰る
#   ⑤ ウインカーの「チッ・タッ」は、1拍に1つ（1分に65回＝本物の速さ）。左に曲がる所では左の耳、右では右の耳。「Turn left」の所では、和音も、ウインカーのように 1拍ついて、1拍消える（「left」で ついて、「turn」は 消えている間に言う）
#   ⑥ さいごの「You have arrived」は「We have arrived」に変わる
# 使わないもの: 曲名の言葉・手拍子・ジャズ・上がっていく効果音・フルートの音・ブリッジミュートの刻み・歌をなぞるリード
# 使い方: python3 u18_12_blinker.py sing [voc…] | fx | render [パート…] | mix 出力.flac | scenes 曲.flac | loo 場面 | clash。ONLY=場面,場面
from pk_lib import *
TITLE = "Blinker（仮）"; BPM = 131; SEED = 1812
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
    "車の中": "r.5 G3im.5 G3the.25 C4voice1 B3in.25 E4side1 D4your.5 | C4car1 r1.5 C4i.5 E4know.75 E4ev.25 | E4~.25 D4ery.25 G4road1 E4there.5 D4is1 r.5 A3no.5 | "
              "C4one.5 C4says.5 E4thank1 C4you.5 B3to.5 C4a.5 D4voice.5 | D4~1 r1.5 B3but.25 C4you.5 G4al.75 | E4ways.5 r.25 D4do1.25 r2 | "
              "r.5 C4you.25 E4sing.75 D4a.25 G4long1 E4when.5 A4lights.75 | G4are.25 E4red1 r1 E4a.25 E4lit.5 E4tle.25 D4out.5 D4of.25 | G4tune1 E4and.5 B3loud1.25 r1.25 | "
              "r.25 C4and.25 F4ev.5 E4ery.25 A4time.75 G4were.25 F4al.5 E4most.5 C4home.75 | C4~.5 r2 C4i.5 Eb4wish1 | D4that.5 C4we.5 D4were.5 G3not1.5 r1",
    "近道": "r.5 D4theres.5 F4a.25 A4fast.75 F4er.75 G4way1.25 | E4than.5 G4this1.5 r.5 E4ive.5 G4known1 | A4it.25 A4all.75 G4a.5 C5long2 r.5 | "
            "r.5 A4im.5 C5not1 A4a.25 C5llowed1 A4to.25 C5tell.5 | C5~.25 B4a.25 D5lie1.5 r.5 D5so.5 D5i.5 D5just.5 | D5get1 D5it.5 B4wrong2 r.5",
    "秒読み": "r.5 C4in.5 C4four1 C4hun.5 C4dred.5 C4feet1 | C4three1 C4hun.5 C4dred.5 r2 | C4two1 C4hun.5 C4dred.5 r2 | C4one1 C4hun.5 C4dred.5 r1 E4turn1",
    "左折1": "A4left1.5 r1.5 C#4turn1 | F#4left1.5 r1.5 A#3turn1 | D#4left1.5 r1.5 G4turn1 | C5left1.5 r2 G4and.5 | C5here1 C5we.5 A4are1.5 G4a.5 B4gain.5 | B4~1.5 r1 G4the.5 D5same1 | C5old1 E5light1.5 D5is.5 C5red1 | C5~1 r2 E4turn1",
    "もう一周": "A4left.75 r.25 C#4turn1 F#4left.75 r.25 A#3turn1 | D#4left.75 r.25 G4turn1 C5left1.5 r.5 | r4 | r4 | r4 | C4re.5 C4cal.5 G4cu.25 G4la.5 G4ting1.25 r1 | r4 | r4",
    "描く道": "r.5 Eb4i.5 G4drew1 Eb4a.5 C5road1.25 r.25 | Bb4a.5 D5cross1 C5the.5 G4sea1.5 r.5 | r.25 E4the.25 C5whales1 B4came.5 A4up1 E4to.5 G4see.5 | G4the.5 D5lights2 r1.5 | "
              "r.5 Eb4you.5 Ab4said.5 G4hel.5 C5lo1 Bb4to.5 Ab4ev.5 | G4ery.5 F4one1.5 r2 | r.5 Bb3like.5 Eb4we.5 F4had.5 G4all2 | C5night2.5 r1.5 | "
              "r.5 Eb4i.5 G4drew1 Eb4a.5 C5bridge1.5 | Bb4from.5 D5star1 C5to.5 D5star1.5 r.5 | r.5 E4you.5 C5will.5 B4not.5 A4find1 G4it.5 A4on.5 | B4a.5 C5map2 r1.5 | "
              "r.5 F4i.5 A4said1 F4the.5 C5view1 A4is.5 | Ab4bet.5 G4ter.5 F4here2 r1 | r.5 E4and.5 G4you.5 G4just.5 C5had1.5 B4to.5 | D5laugh2 r2",
    "サビ1": "r.5 G4and.25 A4when.75 A4we.25 E5stop1.75 D5you.5 | C5turn1 B4the.5 A4key1.5 r1 | r.5 G4and.25 G4i.25 B4fall1 B4a.25 D5sleep1.75 | C5in.5 C5the.5 Eb5dark2 r1 | "
             "r.5 D4so.25 F4let.75 F4me.25 A4get.5 A4you.5 E5lost1.25 | D5a.5 B4gain2 r1.5 | r.5 C5let.5 C5me.25 C5get1 A4it.5 D5wrong1.25 | D5~1.5 r2.5 | "
             "r.25 C5one.5 C5more.5 E5turn1.25 C5and.5 B4one.5 B4more.5 | D5mile2 r2 | r.25 B4one.5 B4more.5 E5road1.25 D5and.5 D5one.5 D5more.5 | C5song2 r2 | "
             "r.5 A4i.5 C5know1 A4the.25 E5way1.25 D5to.5 | C5ev.5 C5ery.25 D5where2 r1.25 | r.5 C5i.5 C5just.5 Eb5dont1 D5want.5 C5to.5 C5get.5 | D5there2 r2",
    "おくれられない": "r.5 E4please1 C4you.25 D4said1 r.25 C4i.25 E4cant.75 | D4be.5 C4late1 r.75 C4you.25 A4did.5 G4nt.25 E4sing.75 | D4with.5 E4me.75 C4to.25 A3night1.5 r1 | "
                    "r.5 B3both.75 B3of.25 D4your.25 E4hands1 A4shook.75 E4on.5 | C4the.25 B3wheel1.25 r1 E4theres.5 C4some.5 C4one.25 G4wait.25 | G4~.75 E4ing.25 D4for.5 C4a.25 E4train1.5 r.75 | "
                    "r.5 A3i.5 C4went.75 E4through.75 A4ev.5 G4ery.25 F#4road.75 | E4i.5 C4drew1 r1 C4and.25 C4i.25 E4e.25 F4rased.75 | F4~.25 C4them.5 E4one.75 D4by.5 C4one1 r1 | "
                    "r.5 B3all.75 B3i.25 G4ev.5 E4er.25 D4told.75 D4you.25 B3was.75 | C4left1.5 r.75 A3be.25 C4cause.5 E4i.5 A4did.5 | G4nt.25 G4want.75 E4you.25 D4to.25 D4leave2 r.5",
    "右": "r.5 C4in.5 C4four1 C4hun.5 C4dred.5 C4feet1 | r4 | r4 | r3 Bb4turn1",
    "まっすぐ": "Eb5right1.5 r2.5 | r4 | r.5 G4straight1 Bb4on1 r.5 G4straight1 | C5on2 r2 | r.5 Bb4i.5 C5made1 Bb4ev.5 Bb4ery.25 C5light.75 C5go.5 | Eb5green2 r2 | r.5 Ab4youve.5 C5nev.5 C5er.25 Db5gone.75 C5this.5 Eb5fast1 | C5be.5 Bb4fore1.5 r2 | "
                "Ab4im.25 C5not.75 Bb4a.25 Ab4llowed.75 Ab4to.25 Ab4say.5 C5good.5 Eb5luck.75 | r.5 Bb4so.5 Bb4i.25 D5just.75 Bb4say.5 D5straight.75 F5on.75 | r.25 C5and.25 C5if.25 C5you.25 Eb5make.75 C5it.25 Eb5there.75 D5in.25 C5time1 | r.25 Bb4i.25 Eb5dont.75 Eb5mind.75 Bb4the.5 F5dark1.5",
    "到着": "r.5 C4you.5 C4have1 C4a.5 C4rrived1.5 | r4 | r4 | r4",
    "ひとり": "r1 G4you.5 Eb4ran1 D4and.5 Eb4left1 | D4the.5 C4en.75 C4gine.25 G4on1.5 r1 | r.5 C4ive.5 Ab4nev.75 G4er.25 F4seen1 Eb4an.5 G4emp.5 | F4ty.5 Eb4seat2 r1.5 | r.5 Eb4i.5 G4tell1 F4the.5 Eb4whole.75 Eb4world.75 | D4where.5 C4to.5 Bb3go2 r1 | r.5 C4no.25 Ab4bo.5 G4dy.25 Ab4ev.5 G4er.25 F4asks1 Eb4me.75 | F4where3 r1",
    "帰り": "r.5 Eb4the.5 C5sky1 Bb4was.5 G4pink1 Eb4when.5 | F4you.5 G4came1 F4back1.5 r1 | r.5 D4you.5 Bb4had1 F4the.25 Bb4morn.75 G4ing.5 F4in.5 | Eb4your.5 G4hair2 r1.5 | r.5 Eb4you.5 G4said.5 C5thank1 Bb4you1 r.5 | F4then.5 F4you.5 Ab4said1 r2 | r4 | r3 G4turn1",
    "左折2": "C5left1.5 r1.5 E4turn1 | A4left1.5 r1.5 C#5turn1 | F#5left1.5 r1.5 Bb4turn1 | Eb5left1.5 r2 Bb4and.5 | Eb5here1 Eb5we.5 C5are1.5 Bb4a.5 D5gain.5 | D5~1.5 r1 Bb4the.5 F5same1 | Eb5old1 G5light1.5 F5is.5 Eb5green1 | Eb5~2 r2",
    "サビ2": "r.5 Bb4and.25 C5when.75 C5we.25 G5stop1.75 F5youll.5 | Eb5turn1 D5the.5 C5key1.5 r1 | r.5 Bb4and.25 Bb4ill.25 D5fall1 D5a.25 F5sleep1.75 | Eb5in.5 Eb5the.5 F#5dark2 r1 | "
             "r.5 F4and.5 Ab4youll.5 C5come.5 C5back1 C5you.25 G5al.75 | F5ways.5 D5do2 r1.5 | r.5 Eb5so.5 Eb5i.5 Eb5dont1 C5mind1 C5at.5 | F5all2 r2 | "
             "r.25 Eb5one.5 Eb5more.5 G5turn1.25 Eb5and.5 D5one.5 D5more.5 | F5mile2 r2 | r.25 D5one.5 D5more.5 G5road1.25 F5and.5 F5one.5 F5more.5 | Eb5song2 r2 | "
             "r.5 C5i.5 Eb5know1 C5the.25 G5way1.25 F5to.5 | Eb5ev.5 Eb5ery.25 F5where2 r1.25 | r.5 Eb5and.5 Eb5were.5 G5al.5 G5rea1 F5dy1 | Eb5there3 r1",
    "後奏": "r4 | r3 G4turn1 | C5left2 r2 | r4 | r4 | r4 | r.5 C4we.5 E4have1 G4a.5 C5rrived1.5 | C5~2 r2"}
YOU = {"もう一周": "r4 | r4 | r.5 G3have.5 A3nt.5 C4we.5 C4been1 E4here1 | D4be.5 C4fore1.5 r2 | r4 | r4 | r4 | r4", "帰り": "r4 | r4 | r4 | r4 | r4 | r4 | r.5 Bb3where1 C4do.5 Eb4you1 F4want1 | Eb4to.5 G4go1.5 r2"}      # きみの声
for n in SC:
    if n[0] not in SING: SING[n[0]] = R8(n[1])
WORDS = {"起動": "Hello | Where to",
    "車の中": "I'm the voice inside your car | I know every road there is | No one says thank you to a voice | But you always do | You sing along when lights are red | A little out of tune and loud | And every time we're almost home | I wish that we were not",
    "近道": "There's a faster way than this | I've known it all along | I'm not allowed to tell a lie | So I just get it wrong", "秒読み": "In four hundred feet | Three hundred | Two hundred | One hundred turn",
    "左折1": "left turn left turn left turn left | And here we are again | The same old light is red | turn", "もう一周": "left turn left turn left turn left | Recalculating",
    "描く道": "I drew a road across the sea | The whales came up to see the lights | You said hello to every one | Like we had all night | I drew a bridge from star to star | You will not find it on a map | I said the view is better here | And you just had to laugh",
    "サビ1": "And when we stop you turn the key | And I fall asleep in the dark | So let me get you lost again | Let me get it wrong | One more turn and one more mile | One more road and one more song | I know the way to everywhere | I just don't want to get there",
    "おくれられない": "Please you said I can't be late | You didn't sing with me tonight | Both of your hands shook on the wheel | There's someone waiting for a train | I went through every road I drew | And I erased them one by one | All I ever told you was left | Because I didn't want you to leave",
    "右": "In four hundred feet | turn", "まっすぐ": "right | Straight on straight on | I made every light go green | You've never gone this fast before | I'm not allowed to say good luck | So I just say straight on | And if you make it there in time | I don't mind the dark",
    "到着": "You have arrived", "ひとり": "You ran and left the engine on | I've never seen an empty seat | I tell the whole world where to go | Nobody ever asks me where",
    "帰り": "The sky was pink when you came back | You had the morning in your hair | You said thank you then you said | turn", "左折2": "left turn left turn left turn left | And here we are again | The same old light is green",
    "サビ2": "And when we stop you'll turn the key | And I'll fall asleep in the dark | And you'll come back you always do | So I don't mind at all | One more turn and one more mile | One more road and one more song | I know the way to everywhere | And we're already there",
    "後奏": "Turn left | We have arrived"}
YWORDS = {"もう一周": "Haven't we been here before", "帰り": "Where do you want to go"}
PH = {}      # 単語 → 音節ごとの発音（記号は tools/singer/sing_en.py）。turn は「t.h」＝息をまぜた t、left は、口を大きくあける母音にすると、はっきり聞こえた
for x in """a:@ across:@|k.r.O.s again:@|g.E.n all:O.l allowed:@|l.aU.d almost:O.l|m.oU.s.t along:@|l.O.N already:O.l|r.E|d.i always:O.l|w.eI.z an:{.n and:{.n are:A.r arrived:@|r.aI.v.d asks:{.s.k.s asleep:@|s.l.i.p at:{.t back:b.{.k be:b.i because:b.I|k.O.z been:b.I.n before:b.I|f.O.r better:b.E|t.3 both:b.oU.T bridge:b.r.I.dZ but:b.V.t by:b.aI came:k.eI.m can't:k.{.n.t car:k.A.r come:k.V.m dark:d.A.r.k didn't:d.I|d.@.n do:d.u don't:d.oU.n.t down:d.aU.n drew:d.r.u empty:E.m.p|t.i engine:E.n|dZ.I.n erased:i|r.eI.s.t ever:E|v.3 every:E.v|r.i everywhere:E.v|r.i|w.E.r fall:f.O.l fast:f.{.s.t faster:f.{.s|t.3 feet:f.i.t find:f.aI.n.d for:f.O.r four:f.O.r from:f.r.V.m get:g.E.t go:g.oU gone:g.O.n good:g.U.d green:g.r.i.n had:h.{.d hair:h.E.r hands:h.{.n.d.z have:h.{.v haven't:h.{.v|@.n.t hello:h.@|l.oU here:h.I.r home:h.oU.m hundred:h.V.n|d.r.@.d i:aI i'll:aI.l i'm:aI.m i've:aI.v if:I.f in:I.n inside:I.n|s.aI.d is:I.z it:I.t just:dZ.V.s.t key:k.i know:n.oU known:n.oU.n late:l.eI.t laugh:l.{.f leave:l.i.v left:l.{.f.t let:l.E.t lie:l.aI light:l.aI.t lights:l.aI.t.s like:l.aI.k little:l.I|t.@.l lost:l.O.s.t loud:l.aU.d luck:l.V.k made:m.eI.d make:m.eI.k map:m.{.p me:m.i mile:m.aI.l mind:m.aI.n.d more:m.O.r morning:m.O.r|n.I.N never:n.E|v.3 night:n.aI.t no:n.oU nobody:n.oU|b.A|d.i not:n.A.t of:@.v old:oU.l.d on:A.n one:w.V.n out:aU.t pink:p.I.N.k please:p.l.i.z put:p.U.t ran:r.{.n recalculating:r.i|k.{.l|k.j.U|l.eI|t.I.N red:r.E.d right:r.aI.t road:r.oU.d said:s.E.d same:s.eI.m sang:s.{.N say:s.eI says:s.E.z sea:s.i seat:s.i.t see:s.i seen:s.i.n shook:S.U.k sing:s.I.N sky:s.k.aI so:s.oU someone:s.V.m|w.V.n song:s.O.N star:s.t.A.r stop:s.t.A.p straight:s.t.r.eI.t tell:t.E.l than:D.{.n thank:T.{.N.k that:D.{.t the:D.@ them:D.E.m then:D.E.n there:D.E.r there's:D.E.r.z this:D.I.s three:T.r.i through:T.r.u time:t.aI.m to:t.u told:t.oU.l.d tonight:t.@|n.aI.t train:t.r.eI.n tune:t.u.n turn:t.h.3.n two:t.u up:V.p view:v.j.u voice:v.OI.s waiting:w.eI|t.I.N want:w.A.n.t was:w.V.z way:w.eI we:w.i we're:w.I.r went:w.E.n.t were:w.3 whales:w.eI.l.z wheel:w.i.l when:w.E.n where:w.E.r whole:h.oU.l will:w.I.l window:w.I.n|d.oU wish:w.I.S with:w.I.T world:w.3.l.d wrong:r.O.N you:j.u you'll:j.u.l you've:j.u.v your:j.O.r""".split():
    a_, b_ = x.split(":", 1); PH[a_] = b_.split("|")
SAY = {"車の中": {0: dict(el=1.0), 3: dict(con=.72), 4: dict(el=1.0), 6: dict(fm=1.1), 7: dict(fm=1.1)}, "近道": {0: dict(el=1.0), 2: dict(el=1.0), 3: dict(fm=1.1)}, "秒読み": {1: dict(w=dict(three="s.r.i"))},
       "サビ1": {0: dict(w=dict(key="k.h.i", turn="tS.3.n")), 4: dict(w=dict(turn="t.3.n", one="w.A.n"), fm=1.1), 5: dict(w=dict(one="w.A.n"), fm=1.0)}, "おくれられない": {3: dict(el=1.0), 4: dict(link=0), 5: dict(link=0, con=.72), 7: dict(link=0)},
       "まっすぐ": {2: dict(fm=1.1), 3: dict(con=.72), 5: dict(link=0, el=1.0), 7: dict(el=1.0)}, "ひとり": {2: dict(el=1.0)}, "帰り": {1: dict(con=.72), 2: dict(fm=1.0)},
       "サビ2": {0: dict(el=1.0), 1: dict(fm=1.1), 2: dict(fm=1.0), 4: dict(w=dict(turn="t.3.n", one="w.A.n"), fm=1.0), 5: dict(w=dict(one="w.A.n"), fm=1.0), 7: dict(con=.72)}}      # 行ごとの言い方（テイク選びの結果）。w＝単語の発音・link 0＝つなげずに言う・con＝子音の長さ・fm＝口の形・dr＝音程の線の深さ・el＝子音の多い所で前の短い音がゆずる量・cl＝はじける音の前に口を閉じる間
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
# <<伴奏
# ============ 楽器（「夜明けの窓口」と同じ音色: sf:kfb-…。ほかは tools/prosound の音） ============
PEDAL = []
for n, p in dict(sy="sf:kfb-pulse-glide", sl="sf:kfb-pulse-glide", pk="sf:kfb-pulse-pluck", tb="sf:kfb-tail-bass", tb2="sf:kfb-tail-bass", sk="sf:kfb-saw-keys", hk="sf:kfb-sharp-kick", sub=36, oj=91, ss=79, sh=79, pc=115, fc=80, gp=81, be=83, gl=101, pad=84, dp=85, cho=86, ep=74, ln=89, fl=116, kt=19, kh=17, st="steelsnare", mel=88).items(): s.use(n, p, **(dict(opt=dict(echo=0)) if n == "oj" else dict(opt=dict(pump=0)) if n in ("ss", "sh", "fc") else {}))
s.use("fp", 67, ped=PEDAL); s.use("rd", 117); s.use("ht", 121)
for n_ in ("sm", "cr", "wl", "wr", "ol", "ld", "gk", "gs"): s.ev.setdefault(n_, [])
exec(compile(open(os.path.dirname(os.path.abspath(__file__)) + "/pk_parts.py").read(), "pk_parts.py", "exec")); [s.g.pop(n_, None) for n_ in ("sm", "cr", "wl", "wr", "ol", "ld")]; [s.ev.pop(n_, None) for n_ in ("sm", "cr", "wl", "wr", "ol", "ld", "gk", "gs")]
# ============ この曲の道具 ============
KC = [0, 2, 4, 5, 7, 9, 11]; KE = [(x + 3) % 12 for x in KC]; MA = (("maj7#11", "maj7"), ("9sus4", "7sus4"), ("13", "9"), ("69", "6"))
def S1N(c):      # 曲1の弾き方を写す道具（song1_expr）が読める、和音の名前に
    for a, b in MA: c = c.replace(a, b)
    return re.sub(r"^([A-G][#b]?)5$", r"\1", c)
def S1(st, b, src, part, v=1.0, add=0, key=KC, lo=None, hi=None): src = [src] if isinstance(src, int) else src; s.s1(st, b, src, [" ".join(S1N(c) for c in k.cs(b + i)) for i in range(len(src))], key, part, v, add, lo, hi)      # 旭さんの曲1の弾き方（リズム・強さ・和音の中の役わり）だけを、この曲の和音に写す
BK = []; CHM = []; IM = []; DOOR = []; ENG = []
def tick(b, n, side=-1, v=1.0, beat=0.0): [BK.append((b * 4 + beat + i, side, v, i % 2)) for i in range(int(n))]      # ウインカー: 1拍ごとに チッ・タッ
def chime(beat, root, v=1.0): CHM.append((beat, root, v))      # ナビの「ピンポン」: 4度上がる2つの音（＝「Turn left」の節と同じ形）
def SN(b, pat, v=1.0, body="kt"): dr(b, v, body, S=pat); dr(b, v * .92, "st", S=pat)      # スネア: 電子の音に、鉄の胴のスネアを重ねる
def tb(b, spec, v=100, g=.95, hi=0): PN(b, spec, v, st="tb", g=g); hi and PN(b, spec, hi, st="tb2", tr=12, g=g)
def sb(b, spec, v=92): PN(b, spec, v, st="sub", g=.97)
ROOT = {"A": 81, "F": 78, "E": 75, "C": 84}      # だまし絵の階段: ラ → ファ♯ → ミ♭ → ド（下がりつづけて、さいごは、はじめより高い）
def riff(b, r, var=0, v=98, st="sy", tr=0):      # 曲の顔になる、跳ぶシンセ。1拍めは「left」（根音のオクターブ）、4拍めは「turn」（次の調の5番目の音＝いまの和音の3番目の音）
    r += tr; P = r - 8; A = {0: (v + 14, r, r - 12), 2: (v - 14, r - 24), 3: (v, r - 12), 4: (v + 6, r - 1), 5: (v - 14, r - 24), 6: (v + 6, r - 5), 8: (v + 4, r - 8), 9: (v - 16, r - 17), 10: (v + 2, r - 10), 11: (v - 8, r - 8), 12: (v + 8, P), 13: (v + 13, P + 12), 14: (v - 14, P - 12), 15: (v, P)}
    if var == 1: A.update({1: (v - 12, r - 12), 4: (v + 6, r - 1, r - 8), 7: (v - 8, r - 5), 8: (v + 6, r - 8, r - 12), 15: (v + 6, P + 12)})
    if var == 2: A = {0: (v + 14, r, r - 12), 1: (v - 14, r - 24), 3: (v + 4, r), 5: (v - 6, r - 12), 6: (v + 6, r - 1), 8: (v + 4, r - 5, r - 8), 9: (v - 14, r - 24), 11: (v + 4, r - 5), 12: (v + 8, P + 12), 13: (v - 8, P), 14: (v + 6, P + 12), 15: (v - 14, P - 12)}
    for i, (q, *N) in A.items(): [s.add(st, b * 4 + i / 4 + RG.normal(0, .003), .235 if i % 2 else .27, m, q + RG.normal(0, 3) - 3 * (m != N[0])) for m in N]
def lamp(b, turn, beats=(0, 2), v=100, n=4, low=True, cut=()):      # ウインカーのように、1拍ついて、1拍消える和音。turn＝何回めの曲がり角か（0〜3）: 下の声部は だんだん小さく、1オクターブ上は だんだん大きく（だまし絵の階段）
    L_, H_ = (v, v - 5, v - 12, v - 3)[turn], (v - 34, v - 22, v - 10, v - 1)[turn]; pat = "".join(("O__." if q in cut else "O___") if q in beats else "...." for q in range(4)); g_ = lambda q: .7 if q in cut else .96
    ch("ss", b, pat, L_, 57, 75, n, .97); ch("sh", b, pat, H_, 70, 87, 3, .97); ch("pc", b, pat.replace("_", "."), v, 60, 78, 4, .9)
    for q in beats: r = k.rt(k.at(b * 4 + q), 26); low and (s.add("tb", b * 4 + q, g_(q), r + 12 if r < 30 else r, (106, 102, 98, 106)[turn]), s.add("tb2", b * 4 + q, g_(q), r + 24 if r < 30 else r + 12, (60, 74, 88, 100)[turn]), s.add("sub", b * 4 + q, g_(q), r, 98))
def jump(b, q, form, v=92, lo=62, top=96, st="sy", d=.23):      # 16分の、オクターブで跳ぶ合いの手（q 拍めから）。和音の役わりと「+」（オクターブ）で書く
    for i, w in enumerate(form.split()):
        if w == ".": continue
        c = k.at(b * 4 + q + i / 4 + 1e-6)
        for y in w.split(","): m = tone_(c, y, lo); m -= 12 * (m > top); s.add(st, b * 4 + q + i / 4 + RG.normal(0, .003), d * (1.15 if i % 2 == 0 else 1), m, v + (9 if y.count("+") else -9) + (4 if i % 4 == 0 else 0) + RG.normal(0, 3))
def glow(st, b, v, lo=55, hi=74, n=4, pat="O_______________", **o): ch(st, b, pat, v, lo, hi, n, 1.0, avoid=av_(b), **o)      # のばす和音（根音は低音にまかせる）
def oc(b, form, v=1.0): hhf(b, form, v, body=False) if False else (dr(b, v, "kh", O=HF[form][0], H=HF[form][1]), dr(b, v * .95, "kt", K=HF[form][2]), SN(b, HF[form][2], v * .9))      # 場面の変わり目: ハイハットが、開いて → 閉じる
# ============ 1. 起動（ナビの「ピンポン」→ 平らな声 → ウインカーが、左の耳で つきはじめる → シンセが、1拍で かけ上がる） ============
if ON("起動"):
    b0 = AT["起動"]; ENG.append((b0 * 4, (b0 + 4) * 4, 1.0)); chime(b0 * 4 + .5, 84); [s.add("dp", b0 * 4, 15.6, m, 58) for m in (48, 55, 60)]; [s.add("pad", (b0 + 1) * 4, 11.5, m, 54) for m in (60, 67, 72)]; tick(b0 + 2, 8, -1, .8)
    jump(b0 + 1, 2.0, "5+ . 1++ . . . 5+ .", 60, st="pk"); PN(b0 + 3, "r:2 C4:.25 C5:.25 G4:.25 G5:.25 E4:.25 E5:.25 E6:.25 E5:.25", 88, st="sy"); PN(b0 + 3, "r:3 E5:.25 r:.25 E6:.25 r:.25", 74, st="oj"); s.dr("kh", b0 + 3, v=.8, H="........x.x.xxxx")
# ============ 2. 前奏（1小節に1つずつ、左へ曲がる: ラ → ファ♯ → ミ♭ → ド。はじめの4小節は、シンセとウインカーだけ → 低音・太鼓・点滅する和音が、いっせいに入る） ============
TBX = {"A": "A1:.75 A1:.75 C#2:.5 E2:.5 A1:.5 G1:.5 G1:.5", "F": "F#1:.75 F#1:.75 A#1:.5 C#2:.5 F#1:.5 F1:.5 E1:.5", "E": "Eb1:.75 Eb2:.75 G1:.5 Bb1:.5 Eb2:.5 D2:.5 Db2:.5", "C": "C2:.75 C2:.75 G1:.5 C2:.5 E2:.5 B1:.5 Bb1:.5"}
if ON("前奏"):
    b0 = AT["前奏"]; tick(b0, 32, -1, .9); IM.append(((b0 + 4) * 4, 33, -4))
    for i, x in enumerate("AFECAFEC"):
        b = b0 + i; riff(b, ROOT[x], (0, 0, 0, 0, 1, 1, 1, 1)[i], 98); s.ev["oj"] += [(t, d, p, v_ - 16) for t, d, p, v_ in s.ev["sy"] if b * 4 - .02 <= t < b * 4 + 3.98 and p >= 66]
        if i < 4: glow("sk", b, 60 + 4 * i, 52, 70, 4); s.dr("kh", b, v=.7 + .05 * i, H="..x...x...x...x." if i < 2 else "x.x.x.x.x.x.x.xx", K="." if i < 2 else "O.......O......."); i > 1 and tb(b, f"{('Eb2', 'C2')[i - 2]}:3.6 r:.4", 84)
        else:
            lamp(b, i % 4, v=94, low=False); tb(b, TBX[x], 104, hi=(50, 62, 74, 84)[i % 4]); sb(b, " ".join(w for w in TBX[x].split()), 84); glow("cho", b, 58, 60, 78, 3)
            dr(b, 1.0, "kt", K=("O.....O.O.......", "O.....O.O..O....", "O.....O.O.......", "O.....O.O.O.....")[i % 4]); SN(b, ("....O.......O...", "....O.......O..-", "....O.......O...", "....O.......O.oo")[i % 4]); s.dr("kh", b, v=.92, O="..o...o...o...o.", H="x...x...x...x..." if i != 7 else "x...x...x.......")
    s.hit("kt", (b0 + 4) * 4, "C1", 108); s.dr("kh", b0 + 3, v=.95, H="........x.x.xxxx"); dr(b0 + 3, .9, "kt", S="............o.oO")
# ============ 3. 車の中（低く話す。曲1の弾き方の左手。低音はずっと ド＝エンジン。3小節で1組） ============
if ON("車の中"):
    b0 = AT["車の中"]; ENG.append((b0 * 4, (b0 + 2) * 4, .6)); LS = (2, 4, 8, 5, 6, 8, 10, 11, 14, 13, 5, 6); RS = (5, 6, 7, 8, 5, 6, 9, 10, 11, 12, 5, 6)
    TB = ("C2:2.5 r:.5 C2:.5 G1:.5", "C2:1.5 C2:1 r:.5 B1:.5 Bb1:.5", "C2:2.5 r:.5 G1:.5 Ab1:.5", "A1:.75 A1:.75 E2:.5 r:.5 C2:.5 E2:.5 C#2:.5", "D2:.75 D2:.75 A1:.5 r:.5 F1:.5 F#1:.5 G1:.5", "G1:.75 G1:.75 D2:.5 r:.5 G1:.5 A1:.5 B1:.5",
          "C2:.75 C2:.25 C3:.5 r:.5 G1:.5 C2:.5 r:.5 C2:.5", "C2:.75 C2:.25 C3:.5 r:.5 A1:.5 C2:.5 D2:.5 D#2:.5", "E2:.75 E2:.25 B1:.5 r:.5 E2:.5 G2:.5 E2:.5 Eb2:.5", "F2:.75 F1:.75 C2:.5 r:.5 A1:.5 C2:.5 F2:.5", "F1:3.5 r:.5", "E2:2.5 r:.5 D#2:.5 r:.5")
    for i in range(12):
        b = b0 + i; S1("sl", b, LS[i], "L", .82, -6 if i < 3 else 0); tb(b, TB[i], 88 + (0 if i < 3 else 6 if i < 6 else 10)); i in (6, 7, 8, 9) and sb(b, TB[i], 78)
        if i >= 3 and i != 10: S1("sy", b, RS[i], "R", (.62, .62, .62, .68, .68, .7, .72, 0, .6)[i - 3], -4)      # 右手は、歌の下で小さく
        if i < 3: s.dr("kh", b, v=.72, H="....x.......x..." if i < 2 else "....x...x...x.x.", SS="." if i < 2 else "............x...")
        elif i < 6: s.dr("kh", b, v=.86, K=("O.........O.....", "O.....O...O.....", "O.........O..O..")[i - 3], SS="....O.......O...", H=("x..-x.x-x..-x.x.", "x.-.x.x.x.-.x.xx", "x..-x.x-x..-x...")[i - 3])
        elif i < 10: s.dr("kh", b, v=.92, K=("O.....O...O.....", "O..O......O..O..", "O.....O...O.....", "O..O......O.....")[i - 6], H="x.-xx.-xx.-xx.-x", O="..............o." if i % 2 else "."); SN(b, ("....O.......O...", "....O..-....O...", "....O.......O..-", "....O.......O.O.")[i - 6], .84)
        i in (9, 10, 11) and glow("sk", b, 70, 53, 71, 4)
    s.dr("kh", b0 + 10, v=.8, K="O..............."); s.dr("kh", b0 + 11, v=.85, K="O.......O.......", H="........x...x.x."); glow("pad", b0 + 10, 66, 58, 75, 4); glow("pad", b0 + 11, 62, 58, 75, 4)
    jump(b0 + 2, 3.0, "5+ 1+ 5+ 1++", 62, st="pk"); jump(b0 + 8, 3.25, "3+ 5+ 1++", 66, st="pk")
# ============ 4. 近道（長い音で、半音ずつ上がる低音。「get it wrong」で、伴奏が わざとまちがえる） ============
if ON("近道"):
    b0 = AT["近道"]; TB = ("D2:3 A1:.5 D2:.5", "E2:3 B1:.5 E2:.5", "F2:3 C2:.5 F2:.5", "F#2:3 F#2:.5 F#2:.5", "G2:1.5 G1:1.5 G2:.5 G1:.5", "G1:2 r:2")
    for i in range(6):
        b = b0 + i; tb(b, TB[i], 98 + i); sb(b, TB[i], 82); glow("sk", b, 74 + 3 * i, 54 + i, 73 + i, 4); glow("pad", b, 64 + 2 * i, 60, 77, 4)
        if i < 5: dr(b, .95, "kt", K=("O.........O.....", "O......O..O.....")[i % 2]); SN(b, "........O......." if i < 4 else "........O...o.oO", .95); s.dr("kh", b, v=.9, H=("x.x.x.x.x.x.x.x.", "x.x.x.xxx.x.x.x.")[i % 2]); jump(b, 0, ("1 . 5 . 1+ . 5 . 3+ . 1+ . 5+ . 3+ .", "5 . 1+ . 3+ . 1+ . 5+ . 3+ . 1++ . 5+ .")[i % 2], 58 + 3 * i, 57, 93, "gp", .4)
    b = b0 + 5; dr(b, 1.0, "kt", K="O......."  + "." * 8); s.ev["sk"] = [e for e in s.ev["sk"] if not (b + .5) * 4 - .1 <= e[0] < (b + 1) * 4]; PN(b, "r:2 Bb4,Db5,F5:.4 r:.1 B4,D5,F5:.5 r:1", 92, st="pk"); PN(b, "r:2 Bb3,Db4,F4:.4 r:.1 B3,D4,F4:.9 r:.6", 84, st="sk"); s.dr("kh", b, v=.8, H="............x.x.")
# ============ 5. 秒読み（ちょうど4小節＝400フィート。1つ数が減るたびに、鳴る点も 4 → 3 → 2 → 1。さいごの1拍は、だまって「turn」） ============
if ON("秒読み"):
    b0 = AT["秒読み"]; tick(b0, 16, -1, 1.0)
    for i in range(4):
        b = b0 + i; g4 = "G1:.9 r:.1 " * (4 if i < 3 else 2) + ("" if i < 3 else "E1:.9 r:1.1"); tb(b, g4.strip(), 96 + 3 * i, hi=50 + 10 * i); sb(b, g4.strip(), 84 + 3 * i)
        s.dr("kh", b, v=.95 + .03 * i, K="O...O...O...O..." if i < 3 else "O...O...O.......", H=("....x.......x...", "..x...x...x...x.", "x.xxx.xxx.xxx.xx", "x.x.x.x.........")[i])
        glow("sk", b, 66 + 6 * i, 53, 72, 4, pat=("O_______________", "O_____..O_____..", "O__.O__.O__.O__.", "O_._O_..O___....")[i]); glow("pad", b, 60 + 5 * i, 60, 78, 4, pat="O_______________" if i < 3 else "O___________....")
        i == 2 and SN(b, "........O...O.O.", .85); i == 3 and SN(b, "........Oo......", .95)
    PING = lambda b, qs, v=96: [(s.add("be", b * 4 + q, .5, 84, v), s.add("pk", b * 4 + q, .22, 84, v), s.add("pk", b * 4 + q, .22, 72, v - 12)) for q in qs]
    PING(b0, (3.0, 3.25, 3.5, 3.75), 84); PING(b0 + 1, (2.0, 2.5, 3.0), 90); PING(b0 + 2, (2.0, 3.0), 94); PING(b0 + 3, (2.0,), 98)
# ============ 6. 左折1（「left」で和音がついて、「turn」は 消えている間に言う。4回で、もとの場所） ============
CB = {"Am9": "A1:.5 A2:.5 A1:.5 A2:.5 A1:.5 E2:.5 A1:.5 G1:.5", "Em7": "E1:.5 E2:.5 E1:.5 E2:.5 G1:.5 E2:.5 D2:.5 E2:.5", "Fmaj9": "F1:.5 F2:.5 F1:.5 F2:.5 A1:.5 F2:.5 C2:.5 F#1:.5", "Cm9": "C2:.5 C3:.5 C2:.5 C3:.5 C2:.5 G2:.5 C2:.5 Bb1:.5", "Gm7": "G1:.5 G2:.5 G1:.5 G2:.5 Bb1:.5 G2:.5 F2:.5 G2:.5", "Abmaj9": "Ab1:.5 Ab2:.5 Ab1:.5 Ab2:.5 C2:.5 Ab2:.5 Eb2:.5 A1:.5"}
def turns(b0, i, v=100, fill=True, side=-1):      # 1つの曲がり角（1小節）
    b = b0 + i; lamp(b, i, v=v, cut=(2,) if i < 3 else ()); dr(b, 1.08, "kt", K=("O..O....O.......", "O..O....O.O.....", "O.OO....O.......", "O..O....O.......")[i]); SN(b, ("....O.........O.", "....O.........O.", "....O..-......O-", "....O.......O...")[i], 1.02); s.dr("kh", b, v=.9, H=("....x.xx......x.", "....xxx.......x.", "....x.xx......x.", "....xxxx........")[i], O="O......." + "........")
    fill and jump(b, 1.0, ("5+ 1++ 9+ 5+", "1+ 5+ 1++ 5+", "5+ 1++ 5++ 1++", "1++ 5+ 3+ 5+")[i], v - 6, 62, 99); fill and i == 3 and jump(b, 2.5, "9+ 3+ 5+ 1++ . .", v - 8, 62, 99)
def go(b, i, v=1.0, cr=None):      # 走る4小節の、太鼓
    dr(b, 1.05 * v, "kt", K=("O...O...O...O...", "O...O..OO...O...", "O...O...O...O...", "O...O...O.......")[i % 4]); SN(b, ("....O.......O...", "....O.......O..-", "....O.......O...", "....O...oO......")[i % 4], v); s.dr("kh", b, v=.95 * v, O="..O...O...O...O." if i % 4 != 3 else "..O...O.........", H="x..-x..-x..-x..-" if i % 4 != 3 else "x..-x..-........"); cr and s.hit("kt", b * 4, cr, 108 * v)
if ON("左折1"):
    b0 = AT["左折1"]; tick(b0, 16, -1, 1.0); [turns(b0, i) for i in range(4)]; IM.append((b0 * 4, 33, -3)); s.hit("kt", b0 * 4, "C1", 112); chime((b0 + 3) * 4, 84, .8)
    for i in range(4, 8):
        b = b0 + i; go(b, i, 1.0, "C2" if i == 4 else None); c = k.cs(b)[0]; tb(b, CB.get(c, "G1:.5 G2:.5 G1:.5 G2:.5 G1:1 r:1"), 104, hi=52); sb(b, CB.get(c, "G1:2 G1:1 r:1") if c != "G7sus4" else "G1:2 G1:1 r:1", 84)
        pt = ("O__O__O_..O_O___", "O__O__O_..O_O_O_", "O__O__O_..O_O___", "O__O__O_O___....")[i - 4]; ch("ss", b, pt, 92, 57, 75, 4, .9); ch("fc", b, "O_______O_______" if i != 7 else "O___________....", 78, 60, 78, 4, .98); ch("pc", b, pt.replace("_", "."), 88, 60, 78, 4, .8)
    jump(b0 + 5, 1.5, "5+ . 1++ 5+ 3+ 1+ . 5+", 86, 62, 96); jump(b0 + 7, 1.0, "1++ 5+ 9+ 5+ 1+ 5+ 1++ .", 90, 62, 99)
# ============ 7. もう一周（曲がり角が、半分の長さで4つ → 「ここ、さっき通らなかった？」 → 全員だまって、ウインカーだけ → さがし直す） ============
if ON("もう一周"):
    b0 = AT["もう一周"]; tick(b0, 8, -1, 1.0); s.hit("kt", b0 * 4, "C2", 108)
    for i in range(4):
        b = b0 + i // 2; q = (i % 2) * 2; pat = "O__." if i < 3 else "O___"; gt = .7 if i < 3 else .96; P_ = ("." * 4 * q + pat + "." * 12)[:16]; r = k.rt(k.at(b * 4 + q + .01), 26); w = (0, 1, 2, 3)[i]
        ch("ss", b, P_, (100, 94, 88, 98)[w], 57, 75, 4, .97); ch("sh", b, P_, (66, 78, 90, 100)[w], 70, 87, 3, .97); ch("pc", b, P_.replace("_", "."), 100, 60, 78, 4, .9)
        s.add("tb", b * 4 + q, gt, r + 12 if r < 30 else r, 106); s.add("tb2", b * 4 + q, gt, r + 24 if r < 30 else r + 12, (60, 74, 88, 100)[w]); s.add("sub", b * 4 + q, gt, r, 98); jump(b, q + 1.5, ("1++ 5+", "5++ 1++", "1++ 5+", "5+ 1++")[i], 88, 62, 99)
    for i in range(2): b = b0 + i; dr(b, 1.1, "kt", K="O.......O......." if i == 0 else "O.......O..O...."); SN(b, "......O.......O." if i == 0 else "......O.....o.oO", 1.04); s.dr("kh", b, v=.95, H="x.x..xxxx.x..xxx" if i == 0 else "x.x..xxxx.xxx.xx")
    for i in (2, 3): b = b0 + i; tb(b, ("F1:.75 F2:.75 C2:.5 r:.5 A1:.5 C2:.5 F1:.5", "E1:.75 E2:.75 B1:.5 r:.5 G1:.5 A1:.5 B1:.5")[i - 2], 98); sb(b, ("F1:1.5 r:1 F1:1.5", "E1:1.5 r:1 E1:1.5")[i - 2], 82); s.dr("kh", b, v=.9, K="O.....O...O.....", SS="....O.......O...", H="x.xxx.xxx.xxx.xx"); ch("pc", b, "..O...O...O..O..", 76, 60, 78, 3, .7); S1("sy", b, (9, 10)[i - 2], "R", .66, -4)
    b = b0 + 4; dr(b, 1.1, "kt", K="O..............."); SN(b, "O...............", 1.05); ch("ss", b, "O_..............", 100, 57, 75, 4, .9); ch("pc", b, "O...............", 100, 60, 78, 4, .9); s.add("tb", b * 4, .45, 43, 106); s.add("tb2", b * 4, .45, 55, 80); s.add("sub", b * 4, .45, 31, 96); tick(b, 3, -1, 1.25, 1.0)
    b = b0 + 5; s.six("pk", b, "C5 . D6 . . G4 . D5 . . C5 . D5 C6 G6 E5", 56, d=.12, hi=62); s.six("gp", b, "C4 . . C5 . . C4 . G5 . . C5 . G4 D5 .", 50, d=.2); s.dr("kh", b, v=.8, H="x.xx.xx.x.xx.xxx"); s.add("tb", b * 4, 3.4, 36, 84); PN(b, "r:3 C6:.125 D6:.125 E6:.125 G6:.125 A6:.125 G6:.125 E6:.125 D6:.125", 80, st="pk")
    for i in (6, 7):      # 地図に、新しい道が出てくる
        b = b0 + i; tb(b, ("Bb1:2 F2:1 Bb2:1", "Eb2:2 Bb1:1 G1:1")[i - 6], 94); sb(b, ("Bb1:2 Bb1:2", "Eb1:2 Eb1:2")[i - 6], 80); glow("sk", b, 74, 55, 74, 4); glow("pad", b, 66, 60, 79, 4); glow("cho", b, 62, 60, 77, 3); s.dr("kh", b, v=.9, K="O...O...O...O..." if i == 6 else "O...O...O.......", O="..o...o...o...o." if i == 6 else "..o...o.........", SS="....O.......O..." if i == 6 else "....O..........."); jump(b, 0, ("1 . 5 1+ . 3+ 5+ . 7+ . 1++ . 5+ . 9+ .", "1+ . 5+ . 9+ 1++ . 5+ . 7+ 1++ . . . . .")[i - 6], 82, 58, 96)
# ============ 8. 描く道（足もとの太鼓が消える。上へすべる音が、海の上に線を引く → くじらの声 → 後半から、星の上を走る） ============
def wave(b, n, src, v=.5, a=-8, key=KC): [S1("sy", b + i, src[i % len(src)], "R", v, a, key) for i in range(n)]
if ON("描く道"):
    b0 = AT["描く道"]; KA = {0: [0, 2, 3, 5, 7, 8, 10], 1: [0, 2, 3, 5, 7, 8, 10], 4: [0, 2, 3, 5, 7, 8, 10], 5: [0, 2, 3, 5, 7, 8, 10], 6: [0, 2, 3, 5, 7, 8, 10], 8: [0, 2, 3, 5, 7, 8, 10], 9: [0, 2, 3, 5, 7, 8, 10], 13: [0, 2, 3, 5, 7, 8, 10]}
    BB = ("Ab1:4", "Bb1:4", "C2:4", "E2:3 D2:.5 Eb2:.5", "F2:4", "Bb1:4", "Eb2:3 D2:1", "G1:3.5 r:.5", "Ab1:.75 Ab1:.75 Eb2:.5 r:.5 Ab1:.5 C2:.5 Eb2:.5", "Bb1:.75 Bb1:.75 F2:.5 r:.5 Bb1:.5 D2:.5 F2:.5", "E2:.75 E2:.75 C2:.5 r:.5 E2:.5 G2:.5 E2:.5", "A1:.75 A1:.75 E2:.5 r:.5 A1:.5 C2:.5 C#2:.5",
          "D2:.75 D2:.75 A1:.5 r:.5 D2:.5 F2:.5 A2:.5", "F2:.75 F2:.75 C2:.5 r:.5 F1:.5 Ab1:.5 B1:.5", "C2:.75 C2:.75 G1:.5 C2:.5 C2:.5 D2:.5 E2:.5", "G1:1 r:3")
    for i in range(16):
        b = b0 + i; u = i / 15; tb(b, BB[i], 78 if i < 8 else 98); sb(b, BB[i] if i < 8 else BB[i], 74 if i < 8 else 82)
        if i < 15: glow("pad", b, 74 - 6 * (i > 7), 57, 76, 4); glow("cho", b, 60 + 6 * u, 60, 77, 3)
        if i < 8: S1("sy", b, (5, 6, 7, 8, 5, 6, 7, 8)[i], "R", .55, -6, KA.get(i, KC)); s.dr("kh", b, v=.6, RD="." if i < 4 else "o...x...o...x...")
        elif i < 15:
            S1("sy", b, (9, 10, 11, 12, 13, 14, 15)[i - 8], "R", .62, -5, KA.get(i, KC)); s.dr("kh", b, v=.92, K="O...O...O...O...", O="..o...o...o...o.", H="x..-x..-x..-x..-"); (SN(b, "....O.......O...", .74 + .03 * (i - 8)) if i >= 12 else s.dr("kh", b, v=.9, SS="....O.......O..."))
            ch("pc", b, ("O..O..O...O.O...", "O..O..O...O..O..")[i % 2], 72 + 2 * (i - 8), 60, 78, 4, .7); jump(b, 0, ". . 1++ . . 5+ . . 3++ . . 1++ . . 5+ .", 64, 64, 99, "be", .6)
    def line(b, spec, v=78): PN(b, spec, v, st="ln", g=1.12)      # 線を引く音（上へ、すべりつづける）
    line(b0, "r:3.5 Eb4:.5", 70); line(b0 + 1, "r:3.5 F4:.25 G4:.25", 72); line(b0 + 3, "r:2.5 G4:.25 A4:.25 C5:.25 D5:.25 E5:.5", 78); line(b0 + 7, "r:2.5 G4:.25 Bb4:.25 C5:.25 Eb5:.25 F5:.5", 80); line(b0 + 11, "r:2.5 E5:.25 G5:.25 A5:.5 C6:.5", 76)
    WH = lambda b, spec, v=84: PN(b, spec, v, st="fl", g=1.2)      # くじら: 低い所で、ゆっくり すべる
    WH(b0 + 2, "r:2.5 G3:.75 C4:.75", 78); WH(b0 + 3, "G3:1.5 r:2.5", 74); WH(b0 + 5, "r:3 F3:.5 Bb3:.5", 80); WH(b0 + 6, "Eb4:1.25 Bb3:.75 r:2", 78)
    [s.add("gl", (b0 + i) * 4 + q, 1.6, m, 62) for i, q, m in ((0, 2, 91), (1, 2.5, 86), (2, 3, 88), (4, 2.5, 87), (6, 2, 91), (7, 1.5, 84), (8, 1, 87), (9, 2.5, 89), (10, 3, 88), (11, 2, 91), (13, 2.5, 89))]
    b = b0 + 15; dr(b, 1.05, "kt", K="O..............."); SN(b, "O.........o.o.oO", 1.0); s.dr("kh", b, v=.95, O="........O.......", H="............x..."); ch("ss", b, "O___............", 96, 57, 75, 4, .95); ch("pc", b, "O...............", 98, 60, 78, 4, .9); jump(b, 1.0, "5+ 1++ 9+ 5+ 1+ 5+ 1++ 5++", 88, 62, 99); PN(b, "r:3 G1:.5 A1:.25 B1:.25", 100, st="tb")
# ============ 9. サビ（和音は、歌の大事な言葉と いっしょに、16分1つ 早く入る。家の和音（ハ）には、一度も着かない） ============
HOOK = (8, 10)      # 「One more turn」「One more road」の小節: 2拍めは だれも鳴らさず、言葉（2拍めの裏の前）と いっしょに、全員がもどる
PU = ("O......O__O.O__.", "O_....O__.O.O__.", "O......O__O...O.", "O_....O.O_____..")      # 歌の「stop」「lost」と同じ所で押す
def sabi(b, i, tr, last=False, key=KC):
    c = k.cs(b); r = lambda q, lo=26: k.rt(k.at(b * 4 + q + .01), lo); sr = [9, 14, 11, 12, 13, 10, 15, 16, 13, 18, 17, 12, 19, 14, 15, 16][i]
    S1("tb", b, sr, "B", 1.0, 8, key, 31, 50); [s.add("tb2", t, d, p + 12, v_ - 34) for t, d, p, v_ in list(s.ev["tb"]) if b * 4 - .02 <= t < b * 4 + 3.98]; [s.add("sub", b * 4 + q, l, r(q), 90) for q, l in ((0, 1.6), (2, 1.8))]
    P_ = {8: "O....O____O.O__.", 9: "..O___O__.O.O__.", 10: "O....O____O...O.", 11: "..O___O.O_____.."}[i] if 8 <= i <= 11 else PU[i % 4] if i not in (7, 15) else ("O......O________" if i == 7 else "O_______________"); ch("ss", b, P_, 98 if not last else 104, 57 + tr, 75 + tr, 4, .93); ch("pc", b, P_.replace("_", "."), 94, 60 + tr, 78 + tr, 4, .8); ch("fc", b, "O....O____O_____" if i in HOOK else "O_______O_______" if i != 15 else "O_______________", 82, 60 + tr, 79 + tr, 4, .99); glow("cho", b, 60, 62, 80, 3, pat="O....O__________" if i in HOOK else "O_______________")
    if i in HOOK:      # 「One more」の間は、低音も止まる → 「turn」で、いっしょに もどる
        for st in ("tb", "tb2", "sub"): s.ev[st] = [(t, min(d, b * 4 + .5 - t), *x) if b * 4 - .02 <= t < b * 4 + .3 else (t, d, *x) for t, d, *x in s.ev[st] if not b * 4 + .3 <= t < b * 4 + 1.24]
        low = r(1.25); s.add("tb", b * 4 + 1.25, .7, low + 12 if low < 31 else low, 106); s.add("tb2", b * 4 + 1.25, .7, low + 24 if low < 31 else low + 12, 74); s.add("sub", b * 4 + 1.25, .7, low, 92)
    if i == 15: return
    hk_ = i in HOOK
    if last and hk_: s.dr("kh", b, v=1.04, K="O....O..O...O...", O="......O...O...O.", H="x......xx.-xx.-x"); [s.add("hk", b * 4 + q, .9, r(q, 36), 104) for q in (0, 1.25, 2, 3)]
    elif last: s.dr("kh", b, v=1.04, K="O...O...O...O..." if i != 7 else "O...O...O.......", O="..O...O...O...O." if i != 7 else "..O...O.........", H="x.-xx.-xx.-xx.-x" if i != 7 else "x.-xx.-x........"); [s.add("hk", b * 4 + q, .9, r(q, 36), 104) for q in range(4 if i != 7 else 2)]
    elif hk_: dr(b, 1.05, "kt", K="O....O....O....."); s.dr("kh", b, v=.95, O="......o...o...o.", H="x......xx.xxx.xx")
    else: dr(b, 1.05, "kt", K=("O.....O.O..O....", "O..O..O...O.....", "O.....O.O.O.....", "O..O..O.O.......")[i % 4]); s.dr("kh", b, v=.95, O=("..o...o...o...o." if i else "..o...o...o.....") if i % 4 != 3 else "..o...o.........", H=("x.xxx.xxx.xxx.xx" if i else "x.xxx.xxx.xxx.x.") if i % 4 != 3 else "x.xxx.xxx.......")
    if hk_: SN(b, ".....O......O..." if last else "........O.......", 1.04); return
    SN(b, ("....O.......O...", "....O..-....O...", "....O.......O..-", "....O.......O.oo")[i % 4] if i != 7 else "....O...O.oOOoOO", 1.02 if not last else 1.06)
def hole(b0):      # 「One more」の間は、跳ぶシンセも だまる
    for i in HOOK:
        a = (b0 + i) * 4
        for st in ("sy", "be"): s.ev[st] = [e for e in s.ev[st] if not a - .02 <= e[0] < a + 1.24]
def sabi_fill(b0, tr, last):      # 歌のすき間で、シンセが返事をする
    F = lambda i, q, form, v=90: jump(b0 + i, q, form, v, 60 + tr, 99)
    F(1, 3.0, "5+ 1++ 5+ 9+"); F(3, 3.0, "1++ 5+ 3+ 5+"); F(5, 2.5, "1+ 5+ 1++ 5+ 9+ 5+"); F(7, 1.5, "5+ . 1++ 5+ . 9+ 1++ . 5++ 1++", 94); F(9, 2.0, "1++ 5+ . 1++ 5+ 3+ . 5+"); F(11, 2.0, "5+ 1+ 5+ 1++ . 5+ 3+ 1+"); F(13, 2.75, "1+ 5+ 1++ 5+ 9+")
if ON("サビ1"):
    b0 = AT["サビ1"]; [sabi(b0 + i, i, 0) for i in range(16)]; sabi_fill(b0, 0, False); IM.append((b0 * 4, 29, -4)); [s.hit("kt", (b0 + i) * 4, c, v) for i, c, v in ((0, "C1", 114), (4, "C2", 98), (8 + 1.25 / 4, "C1", 106), (12, "C2", 100))]
    for i in range(15): i % 2 == 0 and S1("sy", b0 + i, (13, 13, 15, 15, 17, 17, 19)[i // 2 % 7], "R", .52, -8)
    hole(b0)
    b = b0 + 15; dr(b, 1.05, "kt", K="O..............."); SN(b, "O...............", 1.0); s.hit("kt", b * 4, "C1", 104); s.add("tb", b * 4, 3.4, 34, 100); s.add("sub", b * 4, 3.4, 34, 92); jump(b, 2.0, "5+ . 3+ . 1+ . 5 .", 66, 58, 90, "gp", .5)
# ============ 10. おくれられない（雨とワイパー。雨は、調に合った高さの しずく（rd）、ワイパーは、2拍ごとに 左右へ行き来するピアノ（ep）。雑音の雨と「ザッ」という音は、声の息の雑音のように聞こえるので、使わない。楽器が、どんどん いなくなる。「ひとつずつ消していった」で、描いた線（シンセの音）が、1つずつ へっていく） ============
if ON("おくれられない"):
    b0 = AT["おくれられない"]; EP = ("A2,E3:2 C4:1 E4:1", "F2,C3:2 A3:1 E4:1", "D2,A2:2 F3:1 C4:1", "E2,B2:2 D4:1 E4:1", "A2,E3:2 B3:1 E4:1", "G2,E3:2 C4:1 E4:1", "F#2,C3:2 A3:1 E4:1", "F2,C3:2 A3:1 C4:1", "D2,A2:2 F3:1 E4:1", "E2,B2:2 G3:1 D4:1", "F2,C3:2 A3:1 C4:1", "G2,D3:3.6 r:.4")
    for i in range(12):
        b = b0 + i; PN(b, EP[i], 66 if i < 8 else 62, st="ep"); i < 11 and glow("pad", b, 60 - 2 * (i > 7), 57, 74, 4); sb(b, ("A1:3 r:1", "F1:3 r:1", "D2:3 r:1", "E2:3 r:1", "A1:3 r:1", "G1:3 r:1", "F#1:3 r:1", "F1:3 r:1", "D2:3 r:1", "E2:3 r:1", "F1:3 r:1", "G1:3 r:1")[i], 66)
        if i < 6: s.dr("kh", b, v=.6, K="O.......x.......", SS="......" + "..x......x"[:10])
        c_ = [m for m in range(72, 92) if m % 12 in pcs(k.cs(b)[0])]; [s.add("rd", b * 4 + q, .3, c_[(i * 3 + j * 2) % len(c_)], 56 + 6 * (j % 2)) for j, q in enumerate(((.5, 1.25, 2.75, 3.5), (.75, 1.5, 2.5, 3.75))[i % 2]) if i < 10]
    N_ = (8, 7, 6, 5, 4, 3, 2, 1)      # 6〜9小節め: 半小節ごとに、鳴る音が 8つ → 1つ
    for j, n in enumerate(N_):
        b = b0 + 6 + j // 2; q0 = (j % 2) * 2; [jump(b, q0 + i / 4, w, 72, 60, 91, "sy") for i, w in enumerate("1 5 1+ 3+ 5+ 3+ 1+ 5".split()) if i < n]
# ============ 11. 右（ウインカーが、右の耳へ移る。止まったまま、心臓だけ。さいごの1拍で「turn」） ============
if ON("右"):
    b0 = AT["右"]; tick(b0, 15, 1, 1.15); [s.add("dp", b0 * 4, 11.5, m, 60) for m in (43, 50, 60)]; [s.add("ht", (b0 + i) * 4 + q, .9, 60, 84 + 6 * i) for i in range(3) for q in (0, 2)]; [s.add("dp", (b0 + 3) * 4, 2.8, m, 66) for m in (46, 53, 63)]; [s.add("pad", (b0 + 3) * 4, 2.9, m, 60) for m in (58, 63, 68, 70)]; s.add("sub", (b0 + 3) * 4, 2.8, 34, 76)
# ============ 12. まっすぐ（低音が、1小節に1つずつ、上がりつづける。シンセは、もう跳ばない。信号が 1つずつ青になる＝鐘が 1つずつ、左右を通りすぎる） ============
if ON("まっすぐ"):
    b0 = AT["まっすぐ"]; IM.append((b0 * 4, 27, -2)); LOW = (27, 29, 31, 32, 34, 36, 37, 39, 41, 43, 44, 46); PED = (70, 72, 70, 72, 74, 75, 77, 75, 77, 79, 80, 82); tick(b0, 4, 1, .9); chime(b0 * 4, 87, 1.0)
    for i in range(12):
        b = b0 + i; r = LOW[i]; u = i / 11
        for j in range(8 if i < 11 else 6): s.add("tb", b * 4 + j / 2, .44, r if r >= 31 else r + 12, 104 + 4 * (j % 2 == 0)); s.add("tb2", b * 4 + j / 2, .44, (r if r >= 31 else r + 12) + 12, 66 + 10 * u + 6 * (j % 2)); s.add("sub", b * 4 + j / 2, .42, r, 88)
        s.dr("kh", b, v=1.02, K="O...O...O...O..." if i != 11 else "O...O...O.......", O="..O...O...O...O." if i != 11 else "..O...O.........", H="xxxxxxxxxxxxxxxx" if i != 11 else "xxxxxxxxxx......"); SN(b, ("....O.......O...", "....O.......O..-", "....O.......O...", "....O.......O.oo")[i % 4] if i < 10 else ("....O...o.oOO.oO" if i == 10 else "O.O.O.O.O......."), 1.0 + .06 * u)
        ch("ss", b, "O_______O_______" if i < 6 else "O___O___O___O___" if i < 11 else "O___O___O_......", 84 + 14 * u, 58, 76, 4, .97); glow("fc", b, 74 + 10 * u, 62, 80, 4, pat="O_______________" if i != 11 else "O_________......"); i >= 6 and glow("cho", b, 62 + 8 * u, 62, 80, 3, pat="O_______________" if i != 11 else "O_________......")
        for j in range(16 if i < 11 else 10): s.add("sy", b * 4 + j / 4, .22, PED[i], (88 if j % 4 == 0 else 72 if j % 2 == 0 else 60) + 8 * u); j % 4 == 2 and s.add("oj", b * 4 + j / 4, .2, PED[i] + 12, 62 + 8 * u)      # まっすぐ: 同じ高さの16分
        [s.add("be", b * 4 + q, 1.2, m, 78 + 8 * u) for q, m in ((0, PED[i]), (.5, PED[i] + 12))]
    [s.hit("kt", (b0 + i) * 4, c, v) for i, c, v in ((0, "C1", 118), (4, "C2", 102), (8, "C1", 110))]
# ============ 13. 到着（ぴたっと止まる。「ピンポン」。ドアの音。ハザードが、両方の耳で点滅する） ============
if ON("到着"):
    b0 = AT["到着"]; [s.add("ep", b0 * 4, 7.5, m, 62) for m in (44, 51, 60, 67, 70)]; glow("pad", b0, 62, 57, 75, 4); glow("pad", b0 + 1, 58, 57, 75, 4); glow("pad", b0 + 2, 50, 57, 75, 4); s.add("sub", b0 * 4, 5.0, 32, 70); chime((b0 + 1) * 4 + 1, 80, .9); DOOR += [((b0 + 2) * 4, 0), ((b0 + 2) * 4 + 1.5, 1)]; tick(b0 + 1, 12, 0, .9); ENG.append((b0 * 4, (b0 + 4) * 4, 1.0)); s.dr("kt", b0, v=.7, K="O...............")
# ============ 14. ひとり（エンジンと、ハザードと、フェルトのピアノだけ。跳ぶシンセは、窓の外で、1つずつ光る） ============
if ON("ひとり"):
    b0 = AT["ひとり"]; tick(b0, 32, 0, .62); ENG.append((b0 * 4, (b0 + 8) * 4, .9)); LH = ("C3,G3:4", "Ab2,Eb3:4", "F2,C3:4", "Bb2,F3:4", "C3,G3:4", "Ab2,Eb3:4", "F2,C3:4", "Bb2,F3:3.5 r:.5"); RH = ("r:2 D4:.5 Eb4:1.5", "r:2.5 C4:.5 G4:1", "r:2 Ab3:.5 G4:1.5", "r:2.5 Ab3:.5 Eb4:1", "r:3 D4:.5 G4:.5", "r:3 Bb3:.5 G4:.5", "r:2 Ab3:.5 C4:1.5", "r:3 F4:1")
    for i in range(8): b = b0 + i; PN(b, LH[i], 58, st="fp"); PN(b, RH[i], 54, st="fp"); ped(b); glow("dp", b, 44, 46, 62, 3); i in (1, 3, 5, 7) and jump(b, 3.0, "5+ . 1++ .", 44, 64, 92, "sy", .5)
# ============ 15. 帰り（空が明るくなる。高い光が 1つずつ → ありがとう → 何も鳴らない中で「どこに行きたい？」） ============
if ON("帰り"):
    b0 = AT["帰り"]; tick(b0, 8, 0, .4); BB = ("Ab1:4", "Bb1:4", "G1:4", "C2:4", "Ab1:4", "Bb1:3.5 r:.5")
    for i in range(6):
        b = b0 + i; glow("pad", b, 60 + 4 * i, 57, 77, 4); glow("cho", b, 46 + 5 * i, 60, 79, 3); sb(b, BB[i], 66 + 3 * i); PN(b, ("Ab2,Eb3:2 C4:1 G4:1", "Bb2,F3:2 C4:1 G4:1", "G2,D3:2 Bb3:1 F4:1", "C3,G3:2 Bb3:1 Eb4:1", "Ab2,Eb3:2 C4:1 Bb4:1", "Bb2,F3:2 Ab3:1 Eb4:.9 r:.1")[i], 62 + i, st="ep"); jump(b, 0, ("1+ . . 5+ . . 1++ . . 5+ . . 3++ . . .", "5+ . . 1++ . . 3+ . . 5+ . . 1++ . . .")[i % 2], 52 + 5 * i, 62, 98, "be", .8)
        i >= 2 and s.dr("kh", b, v=.55 + .08 * i, K="O.......O......." if i < 5 else "O.......", H="....x.......x..." if i < 5 else "....x..."); i >= 3 and tb(b, BB[i], 66 + 6 * (i - 3))
    [s.add("pad", (b0 + 6) * 4, 7.0, m, 50) for m in (58, 63, 70)]
# ============ 16. 左折2（こんどは、心の声で。「left」のたびに、1拍だけ明かりがついて、朝になっていく） ============
if ON("左折2"):
    b0 = AT["左折2"]; tick(b0, 16, -1, 1.0); chime((b0 + 3) * 4, 87, .9)
    for i in range(4):
        b = b0 + i; ch("ss", b, "O_______........" if i < 2 else ("O___....O__....." if i == 2 else "O___....O___...."), (72, 80, 90, 102)[i], 57, 75, 4, .97); ch("sh", b, "O_______........" if i < 2 else ("O___....O__....." if i == 2 else "O___....O___...."), (50, 62, 80, 98)[i], 70, 87, 3, .97); ch("pc", b, "O..............." if i < 2 else "O.......O.......", (76, 84, 94, 102)[i], 60, 78, 4, .9); r = k.rt(k.at(b * 4), 26); s.add("sub", b * 4, 1.9 if i < 2 else .95, r, 80 + 5 * i); s.add("tb", b * 4, 1.9 if i < 2 else .95, r + 12 if r < 30 else r, 80 + 8 * i); gt = .7 if i == 2 else .95; i >= 2 and (s.add("sub", b * 4 + 2, gt, r, 92), s.add("tb", b * 4 + 2, gt, r + 12 if r < 30 else r, 100), s.add("tb2", b * 4 + 2, gt, r + 24 if r < 30 else r + 12, 84))
        jump(b, 2.0 if i < 2 else 1.0, ("5+ . 1++ .", "5+ 1++ 5+ .", "5+ 1++ 9+ 5+", "1++ 5++ 1++ 5+")[i], (56, 66, 82, 94)[i], 62, 99, ("be", "pk", "sy", "sy")[i], .3)
        i == 1 and s.dr("kh", b, v=.7, K="O.......", H="....x.x....."); i >= 2 and (dr(b, .9 + .1 * (i - 2), "kt", K="O..O....O......."), SN(b, "....O.........O." if i == 2 else "....O.......O...", .84 + .14 * (i - 2)), s.dr("kh", b, v=.9, H="....x.xx......x." if i == 2 else "....x.xx....x.x."))
    for i in range(4, 8):
        b = b0 + i; go(b, i, 1.0, "C1" if i == 4 else None); c = k.cs(b)[0]; tb(b, CB.get(c, "Bb1:.5 Bb2:.5 Bb1:.5 Bb2:.5 Bb1:1 r:1"), 104, hi=56); sb(b, CB.get(c, "Bb1:2 Bb1:1 r:1") if c != "Bb7sus4" else "Bb1:2 Bb1:1 r:1", 86); pt = ("O__O__O_..O_O___", "O__O__O_..O_O_O_", "O__O__O_..O_O___", "O__O__O_O___....")[i - 4]; ch("ss", b, pt, 96, 58, 76, 4, .9); ch("fc", b, "O_______O_______" if i != 7 else "O___________....", 80, 60, 79, 4, .98); ch("pc", b, pt.replace("_", "."), 90, 60, 79, 4, .8); glow("cho", b, 62, 62, 80, 3)
    jump(b0 + 5, 1.5, "5+ . 1++ 5+ 3+ 1+ . 5+", 88, 63, 99); jump(b0 + 7, 2.0, "1++ 5+ 9+ 5+ . . . .", 92, 63, 99); PN(b0 + 7, "r:3 Bb1:.5 G1:.5", 104, st="tb")
# ============ 17. サビ2（変ホ長調。四つ打ちと、音程のあるキック。いちばん最後の行で、はじめて、家の和音に着く） ============
if ON("サビ2"):
    b0 = AT["サビ2"]; [sabi(b0 + i, i, 1, True, KE) for i in range(16)]; sabi_fill(b0, 3, True); IM += [(b0 * 4, 32, -2), ((b0 + 15) * 4, 27, -3)]; [s.hit("kt", (b0 + i) * 4, c, v) for i, c, v in ((0, "C1", 120), (4, "C2", 104), (8 + 1.25 / 4, "C1", 112), (12, "C2", 106), (15, "C1", 114))]
    for i in range(15): i % 2 == 0 and S1("sy", b0 + i, (13, 15, 17, 19, 13, 15, 17, 19)[i // 2], "R", .58, -6, KE); i not in (7,) and jump(b0 + i, 0, ("1+ . 5+ . . 1++ . 5+ . . 3+ . 5+ . . .", ". 5+ . 1++ . . 5+ . 3++ . . 5+ . 1++ . .")[i % 2], 62, 64, 99, "be", .5)
    hole(b0); b = b0 + 15; s.dr("kh", b, v=1.0, K="O...O...O...O...", O="..O...O...O...O."); SN(b, "O.......", 1.0); s.add("tb", b * 4, 3.6, 39, 106); s.add("tb2", b * 4, 3.6, 51, 80); s.add("sub", b * 4, 3.6, 39, 94); riff(b, 87, 1, 92)
# ============ 18. 後奏（「Turn left」を1回だけ → はじめの調＝家。前奏の節を、もう1周 → We have arrived → エンジンを切る） ============
if ON("後奏"):
    b0 = AT["後奏"]; ENG.append(((b0 + 5) * 4, (b0 + 7) * 4 + 1, .8)); tick(b0 + 1, 4, -1, 1.1)
    for i in range(2):
        b = b0 + i; riff(b, 87, 1, 96); lamp(b, 3, v=94) if i == 0 else lamp(b, 3, (0,), 94); s.dr("kh", b, v=1.0, K="O...O...O...O..." if i == 0 else "O...O...", O="..O...O...O...O." if i == 0 else "..O...O.", H="x.-xx.-xx.-xx.-x" if i == 0 else "x.-xx.-x"); SN(b, "....O.......O..." if i == 0 else "....O...", 1.0)
    s.ev["sy"] = [e for e in s.ev["sy"] if not (b0 + 1) * 4 + 1.95 <= e[0] < (b0 + 2) * 4 - .1]
    for i, x in enumerate("CAFE"):
        b = b0 + 2 + i; riff(b, ROOT[x], 1 if i < 2 else 0, 98 - 6 * i); s.ev["oj"] += [(t, d, p, v_ - 16) for t, d, p, v_ in s.ev["sy"] if b * 4 - .02 <= t < b * 4 + 3.98 and p >= 66]; tb(b, TBX[x], 102 - 6 * i, hi=(80, 50, 60, 72)[i]); sb(b, TBX[x], 84); lamp(b, (3, 0, 1, 2)[i], v=94 - 4 * i, low=False); glow("cho", b, 60, 60, 78, 3)
        i < 3 and (dr(b, 1.0 - .06 * i, "kt", K="O.....O.O......."), SN(b, "....O.......O...", 1.0 - .06 * i)); s.dr("kh", b, v=.9 - .1 * i, O="..o...o...o...o." if i < 3 else ".", H="x...x...x...x...")
    IM.append(((b0 + 2) * 4, 36, -3)); s.hit("kt", (b0 + 2) * 4, "C1", 116); b = b0 + 6; [s.add("dp", b * 4, 7.6, m, 58) for m in (48, 55, 60)]; [s.add("pad", b * 4, 7.6, m, 62) for m in (60, 64, 67, 74)]; [s.add("ep", b * 4, 4.0, m, 64) for m in (36, 48, 55, 64)]; s.add("sub", b * 4, 6.0, 36, 74); chime((b0 + 7) * 4 + 1, 84, 1.0); tick(b0 + 6, 5, -1, .8); riff(b, 84, 0, 60, "be") if False else jump(b, 0, "1+ . 5+ . 1++ . 3++ . 5++ . . . . . . .", 62, 60, 99, "be", 1.0)
# 伴奏>>
# ============ 効果音（ぜんぶ計算で作る。拍と調に合わせて置く） ============
def boom(root, sec=1.8):      # 低い一撃。高い所から、根音（28〜40）まで、すっと落ちて、のびる
    t = np.arange(int(sec * SR)) / SR; f0 = 440 * 2 ** ((root - 69) / 12); f = f0 * (1 + 3.0 * np.exp(-t / .036) + .5 * np.exp(-t / .16)); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-np.maximum(t - .1, 0) / .5) * np.minimum(1, t / .002); y = np.tanh(y * 2.2) * .9; y[-4000:] *= np.linspace(1, 0, 4000); return y.astype(np.float32)
def custom(only=()):
    import sfx; N = int(s.dur * SR); W = lambda n: not only or n in only; sv = lambda n, o: sf.write(s.path(n), (o * (.9 / max(1e-6, float(np.abs(o).max())))).astype(np.float32), SR, subtype="PCM_24"); R = np.random.default_rng(1812)
    def put(o, t, y, L=1.0, R_=1.0):
        i = int(t * SR); j = max(0, -i); n = min(len(y) - j, N - max(0, i))
        if n > 0: y = y[j:j + n]; o[max(0, i):max(0, i) + n] += (np.stack([y * L, y * R_], 1) if y.ndim < 2 else y * np.array([[L, R_]]))
    if W("im") and IM:
        o = np.zeros((N, 2), np.float32)
        for q, r_, g_ in IM: x = sfx.make("impact", 3.6, BPM, 3, r_) * .45; y = boom(r_, 1.8); x[:len(y)] += y[:len(x), None] * .8; put(o, s.sec(q), x * 10 ** (g_ / 20))
        sv("im", o)
    if W("bk") and BK:      # ウインカー: 「カッ」「コッ」。金属だけの短い「チッ」にすると、音のキズ（プチッ）に聞こえるので、木をたたくような、高さのある音（ソ・レ）にした
        t = np.arange(int(.15 * SR)) / SR
        def rel(F, A, D, th): y = sum(a * np.sin(2 * np.pi * f * t + i) * np.exp(-t / d) for i, (f, a, d) in enumerate(zip(F, A, D))); y += eq((R.standard_normal(len(t)) * np.exp(-t / .0016)).astype(np.float32)[:, None].repeat(2, 1), hpf(2600))[:, 0] * .3; y += th * np.sin(2 * np.pi * 210 * t) * np.exp(-t / .011); return (y * np.minimum(1, t / .0003) * np.clip((.15 - t) / .05, 0, 1)).astype(np.float32)
        K = (rel((1568, 2634, 4180), (1, .5, .25), (.017, .010, .005), .35), rel((1175, 1974, 3130), (1, .5, .25), (.021, .012, .006), .5)); o = np.zeros((N, 2), np.float32)
        for q, sd, v, p in BK: g = v * R.uniform(.94, 1.04); put(o, s.sec(q), K[p] * g, 1.0 if sd <= 0 else .16, 1.0 if sd >= 0 else .16)
        sv("bk", o)
    if W("chm") and CHM:      # ナビの「ピンポン」: 4度上がる2つの音
        o = np.zeros((N, 2), np.float32)
        for q, root, v in CHM:
            for q_, m, a in ((q - .5, root - 5, .8), (q, root, 1.0)):
                t = np.arange(int(1.6 * SR)) / SR; f = 440 * 2 ** ((m - 69) / 12); y = sum(g * np.sin(2 * np.pi * f * h * t) * np.exp(-t / d) for h, g, d in ((1, 1, .42), (2, .42, .24), (3, .16, .13), (4.02, .10, .08), (6.1, .05, .04))) * np.minimum(1, t / .003); put(o, s.sec(max(0, q_)), (y * a * v).astype(np.float32), .96, 1.0)
        sv("chm", o)
    if W("en") and ENG:      # エンジンの低い音: いまの調の根音で鳴る
        o = np.zeros((N, 2), np.float32); E0 = AT.get("まっすぐ", 1e9) * 4; E1 = (AT["後奏"] + 2) * 4 if ON("後奏") else 1e9
        for a, b_, v in ENG:
            i, j = int(max(0, s.sec(a)) * SR), min(N, int(s.sec(b_) * SR)); n = j - i; t = np.arange(n) / SR; m = 39 if E0 <= a < E1 - 1 else 36; f = 440 * 2 ** ((m - 69) / 12) * (1 + .0025 * np.sin(2 * np.pi * .23 * t)); ph = 2 * np.pi * np.cumsum(f) / SR; y = sum(np.sin(ph * h + h) / h ** 1.15 for h in range(1, 7)) * (.80 + .20 * np.sin(ph * .25)); x = eq(np.stack([y, np.roll(y, 90)], 1).astype(np.float32), lpf(330), hpf(45)); r_ = eq(R.standard_normal((n, 2)).astype(np.float32), hpf(70), lpf(260), lpf(260)) * .5; f_ = min(int(.8 * SR), n // 3); w = np.ones(n, np.float32); w[:f_] = np.linspace(0, 1, f_); w[-f_:] = np.linspace(1, 0, f_); o[i:j] += (x + r_) * w[:, None] * v
        sv("en", o)
    if W("dor") and DOOR:      # ドア: 「カチャ」→「バタン」
        o = np.zeros((N, 2), np.float32); t = np.arange(int(.5 * SR)) / SR
        for q, k_ in DOOR:
            x = eq((R.standard_normal(len(t)) * np.exp(-t / (.006 if k_ == 0 else .035))).astype(np.float32)[:, None].repeat(2, 1), hpf(900 if k_ == 0 else 120), lpf(6000 if k_ == 0 else 1400))[:, 0] * (.5 if k_ == 0 else .7); y = x + (np.sin(2 * np.pi * (2100 if k_ == 0 else 74) * t) * np.exp(-t / (.004 if k_ == 0 else .07)) * (.3 if k_ == 0 else 1.0)); put(o, s.sec(q), y.astype(np.float32), .5, 1.0)
        sv("dor", o)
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
SOFT = dict(enLevel=-14.0)      # 重ねる声（左右の写し・ハモリ）は、子音をほとんど鳴らさない。子音が何人ぶんも重なると、言葉がにじむ（「I'm not allowed …」が、重ねないと 100%・重ねると 0%だった）
EN = dict(voice="teto-en", blend=None, formant=1.05, enMap=EMAP, deess=20.0, air=0.0, eq=[["peak", 5200, 0.9, -4.5], ["hshelf", 8500, 0.7, -5.0]], sCons=0.0, debreath=0.0, declick=0.0, declick2=1.0, enLevel=2.0)      # 「satellite」のノイズ直しで決めた設定
# だまし絵の階段の、もう1つの声: 3回めは1オクターブ上（だんだん大きく）、4回めは1オクターブ下（だんだん小さく）
T_, L_ = "_" + PH["turn"][0], "_" + PH["left"][0]
def stair(n, step, lead, tr=0): b = AT[n] * 4; return [(b + 2 * step - lead, lead * .98, n2m("A#4") + tr, T_), (b + 2 * step, 1.0, n2m("D#5") + tr, L_), (b + 3 * step - lead, lead * .98, n2m("G3") + tr, T_), (b + 3 * step, 1.0, n2m("C4") + tr, L_)]
SHP = (stair("左折1", 4, 1.0) if ON("左折1") else []) + (stair("もう一周", 2, .75) if ON("もう一周") else [])
CK = []      # 声のかけら: 「left」のこだま（和音がついている2回めの拍で）・「re-re-re」
if ON("左折1"): CK += [((AT["左折1"] + i) * 4 + 2 + q, .34, m + 12 if m < 68 else m, L_) for i, m in enumerate((69, 66, 63, 72)) for q in ((0, .25) if i < 3 else (0, .5))]
if ON("もう一周"): CK += [((AT["もう一周"] + 4) * 4 + 3 + j * .25, .2, 60, "_r.i") for j in range(4)]
if ON("サビ2"): CK += [((AT["サビ2"] + i) * 4 + q, .34, m, L_) for i, m in ((1, 75), (3, 78), (9, 77), (11, 75)) for q in (2.75, 3.25)]
CN = [e for e in NOTES if k.where(e[0])[0] in ("左折1", "もう一周", "サビ1", "まっすぐ", "左折2", "サビ2") and not (k.where(e[0])[0] == "左折2" and k.where(e[0])[1] < 7)]; VX.N["dbl1"] = CN; VX.N["dbl2"] = CN; VX.N["shp"] = SHP
UN = [(n, a, z_) for n, a, z_ in (("左折1", 3, 8), ("サビ1", 8, 16), ("まっすぐ", 2, 6), ("左折2", 3, 8), ("サビ2", 0, 16)) if ON(n)]; VX.N["cbk"] = CK; VX.N["voc2"] = sorted(sum((VX.under(NOTES, PCS, (AT[n] + a) * 4 - .1, (AT[n] + z_) * 4 - .1) for n, a, z_ in UN), []))      # ハモリ（下）
def sing(only=()):
    W = lambda n: not only or n in only; DY = k.dyn({n: v for n, v in {"起動": (-.3, -.3), "車の中": (-.25, -.05), "近道": (-.1, .15), "秒読み": (-.1, .1), "左折1": (.2, .3), "もう一周": (.25, .2), "描く道": (-.15, .2), "サビ1": (.25, .4), "おくれられない": (-.3, -.1), "右": (-.35, -.2), "まっすぐ": (.35, .5), "到着": (-.3, -.35), "ひとり": (-.45, -.35), "帰り": (-.35, -.05), "左折2": (-.2, .35), "サビ2": (.4, .55), "後奏": (.1, .1)}.items() if ON(n)})
    VB = {"drop": 9, "verse": 6, "pre": 9, "chorus": 12, "bridge": 8, "solo": 8}
    if W("voc") and NOTES: VX.sing("voc", NOTES, VO, tune, VB, DY, more=dict(human=.18, draw=DR(NOTES, 1)) | EN)
    if W("shp") and SHP: VX.sing("shp", SHP, VO, lambda x: "", {}, [], human=.2, more=dict(draw=[]) | EN | dict(formant=1.02, enMap=None))
    if W("voc2") and VX.N["voc2"]: VX.sing("voc2", VX.N["voc2"], VO, lambda x: "", {"chorus": 10, "drop": 7}, [], human=.3, more=dict(draw=DR(VX.N["voc2"], 4, .6)) | EN | SOFT | dict(formant=1.02))
    if W("dbl1") and CN: VX.sing("dbl1", CN, VO, tune, {"chorus": 10, "drop": 8}, [], human=.4, more=dict(draw=DR(CN, 2, .8)) | EN | SOFT | dict(formant=1.03))
    if W("dbl2") and CN: VX.sing("dbl2", CN, VO, tune, {"chorus": 10, "drop": 8}, [], human=.4, more=dict(draw=DR(CN, 3, .8)) | EN | SOFT | dict(formant=1.08))
    if W("cbk") and CK: VX.chops("cbk", CK, gate=.34, voice=VO, tune=lambda x: "", vib={}, dyn=[], human=.1, more=dict(draw=[]) | EN | dict(formant=1.16, enMap=None))
    if W("you") and YN: VX.sing("you", YN, VO, lambda x: "", {"drop": 6, "bridge": 6}, [], human=.2, more=dict(draw=DR(YN, 5, .8)) | EN | dict(formant=.88, enMap=None))      # きみの声: 口の形を大きく（低く聞こえる）
# ============ 混ぜる（左右・高さ・手前と奥の場所） ============
LOUD = {"起動": -17.5, "前奏": -12.2, "車の中": -12.9, "近道": -13.0, "秒読み": -12.6, "左折1": -10.6, "もう一周": -11.0, "描く道": -13.2, "サビ1": -10.5, "おくれられない": -16.0, "右": -18.0, "まっすぐ": -10.3, "到着": -17.5, "ひとり": -17.8, "帰り": -16.0, "左折2": -12.6, "サビ2": -9.8, "後奏": -12.0}
SHP_ = lambda n, a, z_, v: [((AT[n] + a) * 4 - .3, 0), ((AT[n] + a) * 4, v), ((AT[n] + z_) * 4 - .3, v), ((AT[n] + z_) * 4, 0)] if ON(n) else []
SHAPE = [(0, 0)] + SHP_("前奏", 0, 2, 3.0) + SHP_("到着", 2, 4, 4.0) + SHP_("帰り", 6, 8, 6.0)      # 小さすぎる所だけ、手で上げる
KTGT = [-1.5, 0, -4.0, -7.0, -7.0, -8.0, -11.5, -12.5, -16]; TOP = 0.0; MONO = 130; KICKS = ("kt", "kh"); BASSES = ("tb", "sub"); LEADS = {"前奏": ["sy"], "後奏": ["sy"], "*": []}; SKIP = ("mel",); FADE = 1.6; RAMP = .02; LUFS = -13.5; DESC = "仮（重音テト・英語。きみともっと一緒にいたくて、わざと遠回りを教えてしまう、カーナビの歌）"
def cfg(vocal=True):
    d, H = D_, H_; vk = lambda f=2300, a=3: dict(dyn=("voc", 1500, .8, a + 2)) if vocal else {}
    WIPE = [((AT["おくれられない"]) * 4 - .5, 0.0)] + [(AT["おくれられない"] * 4 + 2 * i_, -.6 if i_ % 2 == 0 else .6) for i_ in range(23)] + [((AT["おくれられない"] + 12) * 4, 0.0)] if ON("おくれられない") else [(0, 0)]      # ワイパー
    ROT = [((AT["左折1"] + i) * 4 + q, x) for i, x in enumerate((-.8, -.25, .8, 0.0)) for q in (0, 3.9)] if ON("左折1") else [(0, 0)]      # 曲がるたびに、和音の頭が 左 → うしろ → 右 → 前へ
    C = {"kt": d(lv=-17.6, tr=(2.5, 0), peak=16, rm=-26, pl=-29), "kh": d(lv=-19.0, w=.6, tr=(2, 0), peak=16, rm=-26, pl=-29), "st": d(lv=-21.5, eq=[H(170), ("hs", 7000, 1)], tr=(2, 0), peak=16, rm=-23, pl=-24), "hk": d(lv=-24, eq=[H(34)], peak=14),
         "tb": d(lv=-18.2, eq=[H(36), ("pk", 190, -2.0, .9), ("pk", 900, 1.0, .8)], comp=(-3, 3, 8, 90), w=.5, lo=140, duck=2.2), "tb2": d(lv=-25, eq=[H(150), ("pk", 420, -1, .9), ("pk", 1700, 1.5, .8)], w=1.5, duck=2.0, pl=-26, **vk(1500, 1)), "sub": d(lv=-21.5, eq=[H(25), ("lpf", 180)], duck=3.5, w=0),
         "sy": d(lv=-20.8, eq=[H(190), ("pk", 420, -1.5, 1), ("pk", 3200, 1.0, .8)], w=1.5, duck=1.0, rm=-24, pl=-15, hl=-24, **vk(2300, 4)), "sl": d(lv=-22.5, eq=[H(120), ("pk", 350, -1.5, 1)], pan=-.12, duck=1.0, rm=-22, pl=-17, **vk(1600, 2)), "oj": d(lv=-26.5, eq=[H(420), ("hs", 9000, -1)], w=1.5, duck=1.0, pl=-14, hl=-18, **vk(2500, 3)),
         "pk": d(lv=-25, eq=[H(300)], pan=.28, pl=-14, hl=-18, **vk(2500, 3)), "gp": d(lv=-26, eq=[H(350)], pan=-.3, w=1.6, pl=-13, hl=-15, **vk(2500, 2)), "be": d(lv=-26.5, eq=[H(450), ("pk", 3400, -1.5, 1), ("hs", 9000, -1.5)], w=1.4, pl=-13, hl=-13), "gl": d(lv=-28, eq=[H(450), ("hs", 9000, -2)], w=1.3, pl=-12, hl=-9), "rd": d(lv=-27, eq=[H(400)], w=1.4, pl=-13, hl=-12),
         "ss": d(lv=-20.5, eq=[H(210), ("pk", 420, -2.5, .9), ("pk", 3000, -1.0, .9), ("hs", 9000, -1)], w=1.75, duck=3.0, rm=-24, pl=-19, hl=-25, **vk(2300, 5)), "sh": d(lv=-23.5, eq=[H(380), ("pk", 3200, -1.5, .9), ("hs", 9000, -1.5)], w=1.8, duck=3.0, pl=-17, hl=-22, **vk(2500, 5)), "pc": d(lv=-22.5, eq=[H(260), ("pk", 500, -1.5, 1)], w=1.3, pm=ROT, duck=1.5, rm=-22, pl=-18, hl=-24, **vk(2300, 4)),
         "fc": d(lv=-23.5, eq=[H(260), ("pk", 420, -2, .9), ("pk", 3000, -1.5, .9)], w=1.85, duck=4.0, pl=-18, hl=-22, **vk(2300, 5)), "sk": d(lv=-23, eq=[H(200), ("pk", 420, -2, .9)], w=1.7, duck=1.5, pl=-18, hl=-20, **vk(2200, 4)), "pad": d(lv=-25, eq=[H(200), ("pk", 350, -2, 1)], w=1.6, duck=1.2, pl=-16, hl=-14, **vk(2300, 3)), "dp": d(lv=-25, eq=[H(90), ("pk", 300, -1.5, 1)], w=1.1, pl=-18, hl=-16), "cho": d(lv=-26.5, eq=[H(260), ("pk", 500, -2, 1)], w=1.8, duck=1.5, pl=-16, hl=-15, **vk(2000, 4)),
         "ep": d(lv=-21.5, eq=[H(90), ("pk", 320, -1.5, 1), ("hs", 7000, 1.5)], w=1.0, pm=WIPE, rm=-22, pl=-20, hl=-22, **vk(2000, 2)), "fp": d(lv=-20.5, eq=[H(65), ("pk", 330, -1.5, 1), ("hs", 6000, 2.5)], w=.7, rm=-24, pl=-22, hl=-24, **vk(2000, 2)), "ln": d(lv=-24, eq=[H(260)], pan=.2, pl=-13, hl=-13, **vk(2300, 2)), "fl": d(lv=-23, eq=[H(110), ("pk", 260, -1, 1)], pan=-.3, pl=-13, hl=-10), "ht": d(lv=-22, eq=[H(30)]),
         "bk": d(lv=-32, peak=20, rm=-24, pl=-30), "chm": d(lv=-25, eq=[("hs", 6000, -2)], pl=-16, hl=-18), "en": d(lv=-30, eq=[H(40)]), "dor": d(lv=-27, rm=-20, pl=-22), "im": d(lv=-21, eq=[H(28), ("hs", 6000, -4)], w=.8, hl=-26), "_verbduck": dict(pl=2.5, hl=2.5, rm=.5)}
    for n, D in {"前奏": dict(sy=3.0, oj=3.0, bk=2.0), "後奏": dict(sy=2.0, oj=2.0), "まっすぐ": dict(sy=-1.5), "おくれられない": dict(pad=-2.0)}.items():
        for q_, g_ in D.items(): C[q_].setdefault("au", {})[n] = g_
    if not vocal: C["mel"] = d(lv=-18)
    return C
DB_ = [(0, -12.5)] + ([(AT["まっすぐ"] * 4 - 4, -12.5), (AT["まっすぐ"] * 4, -17.5), ((AT["まっすぐ"] + 12) * 4, -17.5), ((AT["まっすぐ"] + 12) * 4 + 4, -12.5)] if ON("まっすぐ") else [])      # 左右の写し。言葉の速い「まっすぐ」では、うすく
VOX = dict(vx=VX, main="voc", space=18.0, lift=[], duo=[("you", 1.0, .42, .1), ("shp", [((AT["左折1"]) * 4, -4.0), ((AT["左折1"] + 2.6) * 4, -2.5), ((AT["左折1"] + 2.8) * 4, -10.0), ((AT["左折1"] + 4) * 4, -10.0), ((AT["もう一周"]) * 4, -4.0), ((AT["もう一周"] + 1.3) * 4, -2.5), ((AT["もう一周"] + 1.4) * 4, -10.0)] if ON("左折1") and ON("もう一周") else -5.0, 0.0, .5), ("cbk", -11.0, -.3, .5), ("dbl1", DB_, -.85, .2), ("dbl2", DB_, .85, .2)], hold=2.0, bright=0, ds=0, back=[("voc2", 11.0, .75)],
           target={"*": 5.2, "起動": 9.0, "車の中": 7.0, "近道": 6.4, "秒読み": 7.5, "左折1": 5.4, "もう一周": 5.6, "描く道": 6.6, "サビ1": 5.0, "おくれられない": 8.5, "右": 10.0, "まっすぐ": 5.2, "到着": 9.5, "ひとり": 9.0, "帰り": 8.0, "左折2": 6.4, "サビ2": 5.0, "後奏": 6.5}, wetduck=6.0, plate={"*": -24, "起動": -20, "車の中": -33, "描く道": -22, "おくれられない": -28, "まっすぐ": -27, "右": -22, "到着": -20, "ひとり": -25, "帰り": -24, "左折2": -23}, hall={"*": -33, "起動": -28, "車の中": -44, "描く道": -27, "おくれられない": -37, "まっすぐ": -36, "右": -28, "到着": -26, "ひとり": -34, "帰り": -30, "左折2": -29, "後奏": -26})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "fx": custom(sys.argv[2:]); sys.exit()
songrun.main(globals())
